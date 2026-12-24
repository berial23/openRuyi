#!/usr/bin/env python3
# SPDX-License-Identifier: MulanPSL-2.0
"""Build the source-configuration snapshot."""
import argparse
import hashlib
import json
from pathlib import Path
import sqlite3
import subprocess
import sys
import zlib

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scanner.core import RULE_VERSION


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--workspace', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    workspace = args.workspace.resolve()
    source = workspace / 'scan/full-source-20261203'
    inventory = json.loads((source / 'repository-inventory.json').read_text())
    repo = workspace / 'review/installed-tests-review-20261203'
    listing = subprocess.check_output(['git', '-C', str(repo), 'ls-tree', '-r', '-z', inventory['commit'], '--', 'SPECS'])
    objects = {}
    for row in listing.split(b'\0'):
        if row:
            header, path = row.split(b'\t', 1)
            objects[path.decode()] = header.split()[2].decode()
    process = subprocess.Popen(['git', '-C', str(repo), 'cat-file', '--batch'], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    def git_file(path):
        if path not in objects:
            raise ValueError('Missing baseline Git file: ' + path)
        process.stdin.write((objects[path] + '\n').encode())
        process.stdin.flush()
        header = process.stdout.readline().split()
        assert len(header) == 3 and header[1] == b'blob', header
        data = process.stdout.read(int(header[2]))
        assert process.stdout.read(1) == b'\n'
        return data
    args.output.parent.mkdir(parents=True, exist_ok=True)
    partial = args.output.with_name(args.output.name + '.partial')
    partial.unlink(missing_ok=True)
    db = sqlite3.connect(partial)
    db.executescript('''PRAGMA journal_mode=OFF; PRAGMA synchronous=OFF;
        CREATE TABLE meta(key TEXT PRIMARY KEY,value TEXT NOT NULL);
        CREATE TABLE packages(name TEXT PRIMARY KEY,record TEXT NOT NULL);
        CREATE TABLE blobs(sha256 TEXT PRIMARY KEY,compressed BLOB NOT NULL,bytes INTEGER NOT NULL);
        CREATE TABLE files(package TEXT NOT NULL,source_no INTEGER NOT NULL,path TEXT NOT NULL,
            sha256 TEXT NOT NULL,kind TEXT NOT NULL);
        CREATE INDEX files_package ON files(package);
    ''')
    seen, file_count, byte_count = set(), 0, 0
    def blob(data, expected=None):
        sha = hashlib.sha256(data).hexdigest()
        if expected and sha != expected:
            raise ValueError('Input checksum mismatch: ' + expected)
        if sha not in seen:
            db.execute('INSERT INTO blobs VALUES(?,?,?)', (sha, zlib.compress(data, 6), len(data)))
            seen.add(sha)
        return sha
    try:
        for i, row in enumerate(inventory['packages'], 1):
            name = row['package']
            record = json.loads((source / 'packages' / (name + '.json')).read_text())
            assert row['spec_sha256'] == record['spec_sha256']
            spec_data = git_file(row['spec_path'])
            blob(spec_data, row['spec_sha256'])
            refs, sources = [], []
            for source_index, item in enumerate(record['source_results']):
                number = item.get('source', {}).get('number', source_index)
                sources.append({k: item[k] for k in ['status', 'source', 'source_sha256', 'sha256',
                    'primary', 'integrity', 'acquisition', 'limitation', 'archive_content_reviewed', 'reason'] if k in item})
                for entry in item.get('configuration_files', []):
                    expected = entry['sha256']
                    if expected not in seen:
                        path = Path(entry['local_path'])
                        if not path.is_absolute():
                            path = workspace / path
                        blob(path.read_bytes(), expected)
                    refs.append((name, number, entry['path'], expected, 'configuration'))
                    file_count += 1
                if item['status'] == 'local-input-reviewed':
                    member = 'SPECS/' + name + '/' + item['source']['url']
                    data = git_file(member)
                    expected = item.get('sha256')
                    sha = blob(data, expected)
                    refs.append((name, number, member, sha, 'local-input'))
                    file_count += 1
                if item.get('status') == 'cached-configuration-reviewed':
                    prior = workspace / 'scan/source-status' / (name + '.json')
                    if prior.exists():
                        old = json.loads(prior.read_text())
                        sources[-1]['configuration_extraction'] = {k: old[k] for k in [
                            'archive_size', 'status', 'recovery_method'] if k in old}
            db.executemany('INSERT INTO files VALUES(?,?,?,?,?)', refs)
            package = {k: row[k] for k in ['package', 'version', 'spec_path', 'spec_sha256', 'build_system', 'sources']}
            package.update(status=record['status'], scope_decision=record['scope_decision'],
                evidence_sources=sources, spec_blob=row['spec_sha256'])
            db.execute('INSERT INTO packages VALUES(?,?)', (name, json.dumps(package, ensure_ascii=False, separators=(',', ':'))))
            if i % 500 == 0:
                db.commit()
                print(json.dumps({'packages': i, 'file_references': file_count, 'unique_blobs': len(seen)}), flush=True)
        values = {'schema': 1, 'rule_version': RULE_VERSION, 'repository': inventory['repository'],
            'upstream_commit': inventory['commit'], 'package_count': len(inventory['packages']),
            'source_declarations': sum(len(r['sources']) for r in inventory['packages']),
            'file_references': file_count, 'unique_blobs': len(seen),
            'scope_exclusions_without_complete_archives': ['dotnet10.0-bin', 'texlive-texmf'],
            'all_archive_contents_read': False,
            'method': 'SHA256-indexed build configuration, local Source files and SPEC inputs.'}
        db.executemany('INSERT INTO meta VALUES(?,?)', [(k, json.dumps(v, ensure_ascii=False)) for k, v in values.items()])
        db.commit()
        assert db.execute('PRAGMA quick_check').fetchone()[0] == 'ok'
        db.close()
        partial.replace(args.output)
        print(json.dumps({**values, 'database_bytes': args.output.stat().st_size}), flush=True)
    finally:
        process.stdin.close()
        process.stdout.close()
        process.wait()


if __name__ == '__main__':
    main()
