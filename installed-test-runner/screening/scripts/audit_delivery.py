#!/usr/bin/env python3
# SPDX-License-Identifier: MulanPSL-2.0
"""Check the delivered code, documents, package lists and optional ZIP."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import zipfile

HOME = Path(__file__).resolve().parents[1]


def delivery_files():
    for path in sorted(HOME.rglob('*')):
        if not path.is_file() or any(part in {'__pycache__', '.git', 'cache'} for part in path.parts):
            continue
        if path.name == '.DS_Store' or path.suffix in {'.pyc', '.partial', '.sqlite3'}:
            continue
        yield path


def audit(archive=None):
    load = lambda name: json.loads((HOME / name).read_text())
    scope = load('data/scope.json')
    reviews = load('data/reviews.json')['packages']
    report = load('results/replay/report.json')
    sizes = {'initial_candidates_243': 243, 'reviewed_capability_36': 36,
             'final_candidates_29': 29, 'modified_recipe_candidates_26': 26,
             'validation_only_3': 3, 'deferred_4': 4,
             'static_support_exclusions_2': 2, 'build_reproduction_exclusions_1': 1}
    for key, count in sizes.items():
        names = scope[key]
        assert len(names) == len(set(names)) == count, key
        assert load('curated/' + key + '.json') == {'packages': names, 'count': count}, key
        assert (HOME / ('curated/' + key + '.txt')).read_text().strip().split('、') == names, key
    assert set(reviews) == set(scope['initial_candidates_243'])
    assert all(reviews[name]['capability_qualified'] == (name in scope['reviewed_capability_36']) for name in reviews)
    assert all(reviews[name]['selected_final_scope'] == (name in scope['final_candidates_29']) for name in reviews)
    assert set(scope['final_candidates_29']) == (set(scope['reviewed_capability_36']) -
        set(scope['deferred_4']) - set(scope['static_support_exclusions_2']) - set(scope['build_reproduction_exclusions_1']))
    assert set(scope['final_candidates_29']) == set(scope['modified_recipe_candidates_26']) | set(scope['validation_only_3'])
    mappings = {'initial_candidates_243': [r['package'] for r in report['candidates']],
                'reviewed_capability_36': report['scope_qualified_matching_saved_review'],
                'final_candidates_29': report['final_candidates_matching_saved_review'],
                'modified_recipe_candidates_26': report['modified_recipe_candidates'],
                'validation_only_3': report['original_spec_validation_candidates']}
    for key, names in mappings.items():
        assert set(names) == set(scope[key]), key
    assert report['funnel'] == {'source_packages': 6688, 'initial_candidates': 243,
        'reviewed_capability': 36, 'static_support_excluded': 2, 'deferred': 4,
        'build_reproduction_excluded': 1, 'final_candidates': 29}
    assert report['source_signal_candidates'] == 243
    assert not report['unresolved_packages'] and not report['unreviewed_candidates']
    assert (HOME / 'CANDIDATES.md').read_bytes() == (HOME / 'results/replay/CANDIDATES.md').read_bytes()
    files = {p.relative_to(HOME).as_posix(): p for p in delivery_files()}
    assert set(p.name for p in (HOME / 'scanner').glob('*.py')) == {'__init__.py', 'core.py', 'cli.py', 'presentation.py', 'storage.py'}
    assert set(p.name for p in (HOME / 'scripts').glob('*.py')) == {'export_reviews.py', 'make_snapshot.py', 'pack_snapshot.py', 'audit_delivery.py'}
    allowed_counts = {1, 2, 3, 4, 26, 29, 36, 243, 6688}
    for name, path in files.items():
        if path.suffix not in {'.md', '.json', '.txt', '.py'}:
            continue
        text = path.read_text()
        if path.suffix == '.md':
            for number in re.findall(r'(?<![\d.,])([\d,]+)\s*(?:个)?(?:源码)?包', text):
                assert int(number.replace(',', '')) in allowed_counts, (name, number)
        if path.suffix == '.json':
            def keys(value):
                if isinstance(value, dict):
                    for key, item in value.items():
                        match = re.fullmatch(r'.*(?:candidates|capability|selection)_(\d+)', key)
                        if match:
                            assert key in sizes, (name, key)
                        keys(item)
                elif isinstance(value, list):
                    for item in value:
                        keys(item)
            keys(json.loads(text))
    checksums = {}
    for line in (HOME / 'SHA256SUMS').read_text().splitlines():
        sha, name = line.split('  ', 1)
        assert hashlib.sha256(files[name].read_bytes()).hexdigest() == sha, name
        checksums[name] = sha
    assert set(checksums) == set(files) - {'SHA256SUMS'}
    if archive:
        with zipfile.ZipFile(archive) as bundle:
            prefix = 'screening-toolkit/'
            assert set(bundle.namelist()) == {prefix + name for name in files}
            for name, path in files.items():
                assert hashlib.sha256(bundle.read(prefix + name)).digest() == hashlib.sha256(path.read_bytes()).digest(), name
    return {'funnel': report['funnel'], 'delivery_files': len(files), 'checksums': 'ok',
            'lists_and_documents': 'ok', 'archive': 'ok' if archive else 'not-requested'}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--archive', type=Path)
    print(json.dumps(audit(parser.parse_args().archive), ensure_ascii=False))
