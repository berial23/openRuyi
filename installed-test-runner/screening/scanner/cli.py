# SPDX-License-Identifier: MulanPSL-2.0
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from collections import Counter
import hashlib
import json
from pathlib import Path
import sqlite3
import sys
import urllib.parse
import zlib

from .core import (ARCHIVE, RULE_VERSION, Snapshot, acquire, analyze, file_sha256,
                   inventory, is_configuration, json_save, read_archive, source_urls)
from .presentation import input_description

HOME = Path(__file__).resolve().parents[1]


def load(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def review_binding(row, review):
    if not review:
        return None
    observed = {str(s['source']['number']): s.get('source_sha256', s.get('sha256'))
        for s in row.get('evidence_sources', row.get('sources', []))
        if s.get('source') and (s.get('source_sha256') or s.get('sha256'))}
    expected = review.get('baseline_source_sha256', {})
    if (row['spec_sha256'] == review.get('baseline_spec_sha256') and
            all(observed.get(number) == sha for number, sha in expected.items()) and row.get('status') != 'unresolved'):
        return {'kind': 'scan-input-match', 'scope_qualified': review['capability_qualified'],
            'reason': review['reason']}
    latest = review.get('scope_review', {})
    if (row['spec_sha256'] == latest.get('spec_sha256') and row.get('status') != 'unresolved' and
            (not latest.get('primary_source_sha256') or observed.get('0') == latest['primary_source_sha256'])):
        return {'kind': 'scope-input-match', 'scope_qualified': latest.get('scope_qualified', True),
            'reason': latest['reason']}
    return None


def write_report(records, metadata, output, reviews_path):
    output = Path(output)
    reviews = load(reviews_path)
    decisions = reviews['packages']
    candidates = []
    unresolved = []
    for row in sorted(records, key=lambda r: r['package']):
        if row['status'] == 'unresolved':
            unresolved.append(row['package'])
        if not row.get('hits'):
            continue
        known = decisions.get(row['package'])
        binding = review_binding(row, known)
        entry = {'package': row['package'], 'version': row['version'],
            'spec_sha256': row['spec_sha256'], 'scan_status': row['status'],
            'candidate_basis': 'source-signal',
            'signal_count': len(row.get('hits', [])),
            'level': known['level'] if binding else 'U',
            'priority': known['priority'] if binding else 'P0',
            'review_binding': binding,
            'capability_qualified': bool(binding and binding['scope_qualified']),
            'reason': binding['reason'] if binding else '待复核上游测试安装配置、安装规则及 SPEC 构建入口。',
            'enable': known.get('enable', []) if binding else [],
            'processing_status': known.get('processing_status') if binding else '待复核',
            'scope_review': known.get('scope_review') if binding else None,
            'final_scope_role': known.get('final_scope_role') if binding else 'unreviewed',
            'selected_final_scope': bool(binding and binding['scope_qualified'] and known.get('selected_final_scope')),
            'exclusion_evidence': known.get('exclusion_evidence') if binding else None,
            'evidence': row.get('hits', []),
            'source_evidence': input_description(row.get('evidence_sources', row.get('sources', [])))}
        candidates.append(entry)
    scope = load(HOME / 'data/scope.json')
    selected = set(scope['final_candidates_29'])
    result = {'metadata': input_description(metadata), 'packages_screened': len(records),
        'candidate_count': len(candidates), 'source_signal_candidates': sum(bool(r.get('hits')) for r in records),
        'unresolved_packages': unresolved, 'unreviewed_candidates': [r['package'] for r in candidates if not r['review_binding']],
        'scope_qualified_matching_saved_review': [r['package'] for r in candidates if r['capability_qualified']],
        'final_candidates_matching_saved_review': [r['package'] for r in candidates
            if r['capability_qualified'] and r['scan_status'] != 'unresolved' and r['package'] in selected],
        'modified_recipe_candidates': [r['package'] for r in candidates if r['selected_final_scope'] and r['final_scope_role'] == 'modified-recipe'],
        'original_spec_validation_candidates': [r['package'] for r in candidates if r['selected_final_scope'] and r['final_scope_role'] == 'original-spec-validation'],
        'deferred_packages': [r['package'] for r in candidates if r['capability_qualified'] and r['final_scope_role'] == 'deferred'],
        'static_support_exclusions': [r['package'] for r in candidates if r['capability_qualified'] and r['final_scope_role'] == 'static-support-excluded'],
        'build_reproduction_exclusions': [r['package'] for r in candidates if r['capability_qualified'] and r['final_scope_role'] == 'build-reproduction-excluded'],
        'final_scope_reference': {'url': scope['reviewer_guide_url'], 'commit': scope['reviewer_guide_commit']},
        'levels': dict(Counter(r['level'] for r in candidates)),
        'priorities': dict(Counter(r['priority'] for r in candidates)), 'candidates': candidates}
    result['funnel'] = {'source_packages': len(records), 'initial_candidates': len(candidates),
        'reviewed_capability': len(result['scope_qualified_matching_saved_review']),
        'static_support_excluded': len(result['static_support_exclusions']),
        'deferred': len(result['deferred_packages']),
        'build_reproduction_excluded': len(result['build_reproduction_exclusions']),
        'final_candidates': len(result['final_candidates_matching_saved_review'])}
    output.mkdir(parents=True, exist_ok=True)
    json_save(output / 'report.json', result)
    (output / 'candidates.txt').write_text('、'.join(r['package'] for r in candidates) + '\n', encoding='utf-8')
    (output / 'qualified-matching-review.txt').write_text('、'.join(result['scope_qualified_matching_saved_review']) + '\n', encoding='utf-8')
    (output / 'final-candidates-matching-review.txt').write_text('、'.join(result['final_candidates_matching_saved_review']) + '\n', encoding='utf-8')
    (output / 'modified-recipes-matching-review.txt').write_text('、'.join(result['modified_recipe_candidates']) + '\n', encoding='utf-8')
    (output / 'original-spec-validation-matching-review.txt').write_text('、'.join(result['original_spec_validation_candidates']) + '\n', encoding='utf-8')
    funnel = result['funnel']
    lines = ['# 源码包筛选候选清单', '',
        f"**全量输入 {funnel['source_packages']} 包 → 初筛 {funnel['initial_candidates']} 包 → 复核通过 {funnel['reviewed_capability']} 包 → 最终纳入 {funnel['final_candidates']} 包。**", '',
        '初筛识别构建配置中的测试安装选项；复核确认专门安装配置、实际安装规则和 SPEC 构建入口；结合静态支持库用途、构建检查宏和双架构构建结果确定范围。', '',
        f"复核通过名单中：排除静态支持库 {funnel['static_support_excluded']} 包、暂缓 {funnel['deferred']} 包、排除构建失败 {funnel['build_reproduction_excluded']} 包。最终范围包括宏修改 {len(result['modified_recipe_candidates'])} 包和原 SPEC 验证 {len(result['original_spec_validation_candidates'])} 包。", '',
        '分级：A 为明确安装配置，B 为组合开关，C 为安装目标或路径，D 为框架、夹具及其他相关命中，U 为待复核。', '',
        '处理顺序：P0 补充复核，P1 宏修改，P2 暂缓，P3 原 SPEC 验证，P4 排除。', '',
        '| 包 | 输入版本 | 分级 | 优先级 | 处理方式 | 配置/信号 | 源码位置 | 筛选依据 |',
        '|---|---|---|---|---|---|---|---|']
    for row in sorted(candidates, key=lambda r: (r['priority'], r['package'])):
        reason = row['reason'].replace('|', '\\|').replace('\n', ' ')
        first = next(iter(row['evidence']), {})
        signal = ', '.join(row['enable']) or ', '.join(first.get('identifiers', [])) or first.get('text', '')[:160]
        evidence = (first.get('path', '') + ':' + str(first['line'])) if first else ''
        escape = lambda s: s.replace('|', '\\|').replace('\n', ' ')
        lines.append('| ' + ' | '.join([row['package'], row['version'], row['level'], row['priority'],
            row['processing_status'] or '', escape(signal), escape(evidence), reason]) + ' |')
    (output / 'CANDIDATES.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')
    print(json.dumps({k: v for k, v in result.items() if k not in ['candidates', 'metadata', 'scope_qualified_matching_saved_review']}, ensure_ascii=False))
    return result


def replay(args):
    snapshot = Snapshot(args.snapshot)
    metadata = snapshot.metadata()
    cache, records = {}, []
    files = 0
    try:
        for name, package in snapshot.packages():
            # Verify the fixed SPEC input as well as all configuration content.
            snapshot.blob(package['spec_sha256'])
            hits = []
            for number, member, sha, kind in snapshot.files(name):
                if sha not in cache:
                    cache[sha] = analyze(snapshot.blob(sha), '')
                hits.extend({**h, 'path': member, 'source_number': number,
                             'file_sha256': sha, 'input_kind': kind} for h in cache[sha])
                files += 1
            records.append({**package, 'hits': hits})
            if len(records) % 1000 == 0:
                print(json.dumps({'replayed_packages': len(records), 'file_references': files}), flush=True)
    finally:
        snapshot.close()
    metadata.update(mode='offline-snapshot-scan', rule_version=RULE_VERSION,
        file_references_replayed=files, unique_configurations_recomputed=len(cache), candidate_basis='source-signals-only')
    if len(records) != metadata['package_count']:
        raise ValueError('Snapshot package count mismatch')
    result = write_report(records, metadata, args.output, args.reviews)
    if args.expect_candidates is not None and result['candidate_count'] != args.expect_candidates:
        raise ValueError('Candidate count differs from --expect-candidates; inspect the report')


def cached_record_inputs_match(previous, row, args, scope_decisions):
    if previous['status'] == 'package-scope-reviewed':
        return previous.get('scope_decision') == scope_decisions.get(row['package'])
    repo = Path(args.repo).resolve()
    for item in previous.get('sources', []):
        source = item.get('source', {})
        if item['status'] == 'archive-reviewed':
            path = Path(args.cache) / row['package'] / ('Source' + str(source['number']) + '.archive')
            if not path.is_file() or file_sha256(path) != item.get('source_sha256'):
                return False
        elif item['status'] == 'local-input-reviewed':
            path = (repo / 'SPECS' / row['package'] / source['url']).resolve()
            parent = (repo / 'SPECS' / row['package']).resolve()
            if parent not in path.parents or not path.is_file() or file_sha256(path) != item.get('sha256'):
                return False
    return True


def scan_package(row, args, scope_decisions):
    output = Path(args.output) / 'packages' / (row['package'] + '.json')
    if output.exists() and not args.refresh:
        previous = load(output)
        if (previous.get('spec_sha256') == row['spec_sha256'] and previous.get('rule_version') == RULE_VERSION
                and previous['status'] != 'unresolved' and cached_record_inputs_match(previous, row, args, scope_decisions)):
            return {**previous, 'result_reused_after_input_hash_check': True}
    known_scope = scope_decisions.get(row['package'])
    if known_scope and known_scope['spec_sha256'] == row['spec_sha256']:
        record = {**row, 'status': 'package-scope-reviewed', 'rule_version': RULE_VERSION,
            'hits': [], 'sources': [], 'scope_decision': known_scope,
            'archive_content_reviewed': False, 'source_code_executed': False}
        json_save(output, record)
        return record
    repo = Path(args.repo).resolve()
    results, hits, gap = [], [], False
    for source in row['sources']:
        try:
            remote = source['url'].startswith(('https://', 'http://')) or source.get('vcs_source')
            if not remote:
                local = (repo / 'SPECS' / row['package'] / source['url']).resolve()
                parent = (repo / 'SPECS' / row['package']).resolve()
                if parent not in local.parents or not local.is_file():
                    raise ValueError('Local input missing or unresolved macro/path')
                data = local.read_bytes()
                found = analyze(data, local.relative_to(repo).as_posix())
                results.append({'source': source, 'status': 'local-input-reviewed',
                    'sha256': hashlib.sha256(data).hexdigest(), 'hits': found})
                hits.extend({**h, 'source_number': source['number']} for h in found)
                continue
            filename = Path(urllib.parse.urlsplit(source['url']).path).name
            if source['number'] != 0 and not (ARCHIVE.search(source['url']) or source.get('vcs_source') or is_configuration(filename)):
                results.append({'source': source, 'status': 'auxiliary-nonarchive-input', 'hits': []})
                continue
            path, integrity = acquire(row['package'], source, args.cache,
                '' if args.no_public_source_cache else args.public_source_cache,
                args.offline, args.timeout, int(args.max_download_mib * 1024 * 1024))
            found, configs = [], []
            try:
                for member, data in read_archive(path):
                    sha = hashlib.sha256(data).hexdigest()
                    configs.append({'path': member, 'sha256': sha, 'bytes': len(data)})
                    found.extend({**h, 'file_sha256': sha} for h in analyze(data, member))
            except (ValueError, OSError) as error:
                if ARCHIVE.search(source['url']) or source.get('vcs_source'):
                    raise
                data = path.read_bytes()
                found = analyze(data, source['url'])
                configs = [{'path': source['url'], 'sha256': integrity['source_sha256'], 'bytes': len(data)}]
            results.append({'source': source, **integrity, 'status': 'archive-reviewed',
                'configuration_files': configs, 'hits': found})
            hits.extend({**h, 'source_number': source['number']} for h in found)
        except Exception as error:
            gap = True
            results.append({'source': source, 'status': 'unresolved', 'error_type': type(error).__name__, 'error': str(error)})
    record = {**row, 'status': 'unresolved' if gap else 'reviewed', 'rule_version': RULE_VERSION,
        'hits': hits, 'sources': results, 'source_code_executed': False}
    json_save(output, record)
    return record


def scan(args):
    inv = inventory(args.repo)
    if args.package:
        inv['packages'] = [r for r in inv['packages'] if r['package'] in args.package]
        if {r['package'] for r in inv['packages']} != set(args.package):
            raise ValueError('One or more requested packages are not in the repository')
    json_save(Path(args.output) / 'inventory.json', inv)
    decisions = load(args.scope_decisions)['packages'] if args.scope_decisions else {}
    records = []
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        futures = [pool.submit(scan_package, r, args, decisions) for r in inv['packages']]
        for future in as_completed(futures):
            records.append(future.result())
            if len(records) % 100 == 0 or len(records) == len(futures):
                print(json.dumps({'packages': len(records), 'total': len(futures),
                    'unresolved': sum(r['status'] == 'unresolved' for r in records)}), flush=True)
    result = write_report(records, {'mode': 'fresh-source-scan', 'commit': inv['commit'],
        'rule_version': RULE_VERSION, 'candidate_basis': 'source-signals-only',
        'working_tree_SPEC_hashes_are_authoritative': True}, args.output, args.reviews)
    return 2 if result['unresolved_packages'] else 0


def verify(args):
    snapshot = Snapshot(args.snapshot)
    try:
        check = snapshot.db.execute('PRAGMA integrity_check').fetchone()[0]
        if check != 'ok':
            raise ValueError(check)
        manifest_path = HOME / 'snapshots/manifest.json'
        manifest = load(manifest_path)
        if file_sha256(args.snapshot) != manifest['sha256']:
            raise ValueError('Snapshot database differs from its manifest')
        count = 0
        if args.deep:
            for sha, in snapshot.db.execute('SELECT sha256 FROM blobs'):
                snapshot.blob(sha)
                count += 1
                if count % 25000 == 0:
                    print(json.dumps({'blobs_verified': count}), flush=True)
        print(json.dumps({'snapshot_integrity': 'ok', 'sha256': manifest['sha256'],
            'deep_blobs_verified': count, 'metadata': input_description(snapshot.metadata())}, ensure_ascii=False))
    finally:
        snapshot.close()


def evidence(args):
    snapshot = Snapshot(args.snapshot)
    try:
        found = False
        for number, member, sha, kind in snapshot.files(args.package):
            if args.member:
                if member == args.member:
                    found = True
                    sys.stdout.write(snapshot.blob(sha).decode('utf-8', errors='replace'))
            else:
                found = True
                print(json.dumps({'source': number, 'member': member, 'sha256': sha, 'kind': kind}, ensure_ascii=False))
        if not found:
            raise ValueError('Package or member not found')
    finally:
        snapshot.close()


def main():
    parser = argparse.ArgumentParser(description='全量源码包 installed-tests 初筛、复核与范围筛选')
    commands = parser.add_subparsers(dest='command', required=True)
    snapshot_path = HOME / 'snapshots/source-configurations.sqlite3'
    reviews = HOME / 'data/reviews.json'
    p = commands.add_parser('replay', help='从配置快照复现全量筛选结果')
    p.add_argument('--snapshot', type=Path, default=snapshot_path)
    p.add_argument('--output', type=Path, default=HOME / 'results/replay')
    p.add_argument('--reviews', type=Path, default=reviews)
    p.add_argument('--expect-candidates', type=int)
    p.set_defaults(run=replay)
    p = commands.add_parser('scan', help='枚举指定仓库的全部源码包并生成候选清单')
    p.add_argument('--repo', type=Path, required=True)
    p.add_argument('--output', type=Path, required=True)
    p.add_argument('--cache', type=Path, default=HOME / 'cache')
    p.add_argument('--reviews', type=Path, default=reviews)
    p.add_argument('--scope-decisions', type=Path, default=HOME / 'data/nonbuilding-scopes.json')
    p.add_argument('--public-source-cache', default='https://build.openruyi.cn/public/source/openruyi')
    p.add_argument('--no-public-source-cache', action='store_true')
    p.add_argument('--workers', type=int, default=6)
    p.add_argument('--timeout', type=float, default=60)
    p.add_argument('--max-download-mib', type=float, default=0, help='0 表示不限制；达到限制仍记为未解决')
    p.add_argument('--offline', action='store_true')
    p.add_argument('--refresh', action='store_true')
    p.add_argument('--package', action='append', help='仅用于调试子集；省略才是全量扫描')
    p.set_defaults(run=scan)
    p = commands.add_parser('verify', help='验证随包快照的数据库及 SHA256')
    p.add_argument('--snapshot', type=Path, default=snapshot_path)
    p.add_argument('--deep', action='store_true')
    p.set_defaults(run=verify)
    p = commands.add_parser('evidence', help='列出快照内文件，或读取某个原始配置文件')
    p.add_argument('--snapshot', type=Path, default=snapshot_path)
    p.add_argument('--package', required=True)
    p.add_argument('--member')
    p.set_defaults(run=evidence)
    args = parser.parse_args()
    if getattr(args, 'workers', 1) < 1 or getattr(args, 'max_download_mib', 0) < 0:
        parser.error('workers must be positive and max-download-mib nonnegative')
    try:
        return args.run(args) or 0
    except (ValueError, OSError, sqlite3.DatabaseError) as error:
        print('ERROR: ' + str(error), file=sys.stderr)
        return 1
