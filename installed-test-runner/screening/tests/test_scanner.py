# SPDX-License-Identifier: MulanPSL-2.0
import argparse
import hashlib
import io
import json
from pathlib import Path
import random
import sqlite3
import subprocess
import sys
import tarfile
import tempfile
import unittest
from unittest.mock import patch
import zipfile
import zlib

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scanner.core import (IDENTIFIER, SIGNAL, Snapshot, analyze, acquire, expand,
                          parse_spec, read_archive, safe_member, source_urls)
from scanner.cli import review_binding, write_report

HOME = Path(__file__).resolve().parents[1]


def tar_bytes(files):
    output = io.BytesIO()
    with tarfile.open(fileobj=output, mode='w:gz') as archive:
        for name, data in files.items():
            item = tarfile.TarInfo(name)
            item.size = len(data)
            archive.addfile(item, io.BytesIO(data))
    return output.getvalue()


class SignalTests(unittest.TestCase):
    def test_original_rule_examples(self):
        data = b"option('installed_tests', type: 'boolean')\nCONFIG += install_tests\nset(HDF5_TEST_API_INSTALL ON)\noption('file-plug-ins-test')\n--enable-ptest\noption(BUILD_TESTS ON)\n"
        self.assertEqual([h['line'] for h in analyze(data, 'meson.build')], [1, 2, 3, 4, 5])

    def test_prefilter_preserves_original_rules(self):
        random.seed(17)
        tokens = ['INSTALL', 'TEST', '_', '-', ' ', 'installed', 'tests', 'file-plug-ins-test',
                  '--enable-ptest', '--disable-ptest', 'Build', 'cmake', 'data', '.', 'foo', '#']
        lines = [''.join(random.choices(tokens, k=12)) for _ in range(3000)]
        expected = [i+1 for i, line in enumerate(lines) if SIGNAL.search(line) or IDENTIFIER.search(line)]
        self.assertEqual([h['line'] for h in analyze('\n'.join(lines).encode(), 'x')], expected)

    def test_unicode_ignorecase_equivalence(self):
        lines = ['İNSTALL_TESTS', 'install_teſts', 'file-plug-ıns-test', '中文 installed_tests']
        expected = [i+1 for i, line in enumerate(lines) if SIGNAL.search(line) or IDENTIFIER.search(line)]
        self.assertEqual([h['line'] for h in analyze('\n'.join(lines).encode(), 'x')], expected)

    def test_candidate_pool_uses_only_source_hits(self):
        rows = [{'package': 'demo', 'version': '1', 'spec_sha256': 'abc', 'status': 'reviewed',
                 'hits': [{'path': 'CMakeLists.txt', 'line': 1, 'text': 'INSTALL_TESTS'}]},
                {'package': 'rccl', 'version': '1', 'spec_sha256': 'def', 'status': 'reviewed',
                 'hits': []}]
        with tempfile.TemporaryDirectory() as temporary, patch('sys.stdout', new=io.StringIO()):
            report = write_report(rows, {}, temporary, HOME / 'data/reviews.json')
        self.assertEqual([r['package'] for r in report['candidates']], ['demo'])

    def test_final_scope_matches_report_guide_minus_failed_mariadb(self):
        scope = json.loads((HOME / 'data/scope.json').read_text())
        guide = json.loads((HOME / 'provenance/reviewer-guide-source/report-index.json').read_text())
        self.assertEqual(set(scope['final_candidates_29']), {r['package'] for r in guide['packages']} - {'mariadb'})
        self.assertEqual(set(scope['final_candidates_29']), set(scope['modified_recipe_candidates_26']) | set(scope['validation_only_3']))
        self.assertEqual(len(scope['reviewed_capability_36']) - len(scope['static_support_exclusions_2']) -
                         len(scope['deferred_4']) - len(scope['build_reproduction_exclusions_1']), 29)

    def test_changed_input_does_not_inherit_manual_acceptance(self):
        review = {'baseline_spec_sha256': 'abc', 'capability_qualified': True, 'reason': 'reviewed'}
        self.assertIsNone(review_binding({'spec_sha256': 'different'}, review))
        self.assertTrue(review_binding({'spec_sha256': 'abc'}, review)['scope_qualified'])

    def test_same_spec_with_changed_unpinned_source_needs_review(self):
        review = {'baseline_spec_sha256': 'abc', 'baseline_source_sha256': {'0': 'old'},
                  'capability_qualified': True, 'reason': 'reviewed'}
        row = {'spec_sha256': 'abc', 'sources': [{'source': {'number': 0}, 'source_sha256': 'changed'}]}
        self.assertIsNone(review_binding(row, review))


class InputTests(unittest.TestCase):
    def test_static_macros_no_execution(self):
        data = b'%global version_source %(touch /tmp/should-never-run)\nName: foo\nVersion: %{version_source}\nSource0: https://example.invalid/foo-%{version}.tar.gz\n'
        row = parse_spec(data, 'SPECS/foo/foo.spec')
        self.assertIn('%{version_source}', row['version'])
        self.assertEqual(source_urls(row['sources'][0]), [])
        self.assertEqual(expand('%{version}', {'version': '3.2'}), '3.2')

    def test_vcs_snapshot_resolution(self):
        source = {'url': 'foo.tar.gz', 'vcs_source': 'https://github.com/example/foo.git#v1'}
        self.assertEqual(source_urls(source), ['https://codeload.github.com/example/foo/tar.gz/v1'])

    def test_archive_traversal_and_symlinks_are_not_read(self):
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / 'source.tar.gz'
            path.write_bytes(tar_bytes({'foo/meson.options': b'installed_tests', '../meson.build': b'bad',
                                       '/absolute/CMakeLists.txt': b'bad', 'foo/test.c': b'not configuration'}))
            self.assertEqual(list(read_archive(path)), [('foo/meson.options', b'installed_tests')])
            zip_path = Path(temporary) / 'source.zip'
            with zipfile.ZipFile(zip_path, 'w') as archive:
                item = zipfile.ZipInfo('link/meson.build')
                item.external_attr = 0o120777 << 16
                archive.writestr(item, 'outside')
                archive.writestr('foo/CMakeLists.txt', 'INSTALL_TESTS')
            self.assertEqual(list(read_archive(zip_path)), [('foo/CMakeLists.txt', b'INSTALL_TESTS')])
        self.assertFalse(safe_member('C:\\outside\\meson.build'))

    def test_checksum_mismatch_never_rewrites_expected_hash(self):
        source = {'number': 0, 'url': 'https://example.invalid/foo.tar.gz', 'sha256': 'a'*64}
        with tempfile.TemporaryDirectory() as temporary, patch('urllib.request.urlopen', return_value=io.BytesIO(b'wrong')):
            with self.assertRaisesRegex(ValueError, 'SHA256 differs'):
                acquire('foo', source, temporary, '', False, 1, 0)
            self.assertEqual(source['sha256'], 'a'*64)
            self.assertFalse((Path(temporary) / 'foo/Source0.archive').exists())

    def test_public_cache_download_identity_and_offline_reuse(self):
        payload = tar_bytes({'foo/CMakeLists.txt': b'option(INSTALL_TESTS OFF)'})
        sha = hashlib.sha256(payload).hexdigest()
        md5 = hashlib.md5(payload).hexdigest()
        source = {'number': 0, 'url': 'https://upstream.invalid/foo.tar.gz', 'sha256': sha}
        xml = ('<directory srcmd5="revision"><entry name="_service:download_assets:foo.tar.gz" md5="' + md5 + '"/></directory>').encode()
        with tempfile.TemporaryDirectory() as temporary, patch('urllib.request.urlopen', side_effect=[io.BytesIO(xml), io.BytesIO(payload)]):
            path, info = acquire('foo', source, temporary, 'https://cache.invalid/public/source/project', False, 1, 0)
            self.assertEqual(info['source_sha256'], sha)
            self.assertIn('?rev=revision', info['location']['url'])
            self.assertEqual(path.read_bytes(), payload)
            reused, cached = acquire('foo', source, temporary, '', True, 1, 0)
            self.assertEqual(reused, path)
            self.assertEqual(cached['acquisition'], 'verified-cache')

    def test_snapshot_rejects_tampered_content(self):
        with tempfile.TemporaryDirectory() as temporary:
            p = Path(temporary) / 'x.sqlite3'
            db = sqlite3.connect(p)
            db.execute('CREATE TABLE blobs(sha256 TEXT,compressed BLOB)')
            db.execute('INSERT INTO blobs VALUES(?,?)', ('expected', zlib.compress(b'actual')))
            db.commit()
            db.close()
            snapshot = Snapshot(p)
            with self.assertRaisesRegex(ValueError, 'checksum mismatch'):
                snapshot.blob('expected')
            snapshot.close()

    def test_complete_offline_scan_and_integrity_gap(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source = tar_bytes({'demo/CMakeLists.txt': b'option(INSTALL_TESTS "Install tests" OFF)\n'})
            sha = hashlib.sha256(source).hexdigest()
            pkg = root / 'repo/SPECS/demo'
            pkg.mkdir(parents=True)
            (pkg / 'demo.spec').write_text('Name: demo\nVersion: 1\n#!RemoteAsset: sha256:' + sha + '\nSource0: https://example.invalid/demo.tar.gz\nBuildSystem: cmake\n')
            cache = root / 'cache/demo'
            cache.mkdir(parents=True)
            (cache / 'Source0.archive').write_bytes(source)
            command = [sys.executable, str(HOME / 'scan.py'), 'scan', '--repo', str(root / 'repo'),
                '--output', str(root / 'result'), '--cache', str(root / 'cache'), '--offline', '--no-public-source-cache']
            process = subprocess.run(command, capture_output=True, text=True, cwd=temporary)
            self.assertEqual(process.returncode, 0, process.stderr)
            report = json.loads((root / 'result/report.json').read_text())
            self.assertEqual(report['candidate_count'], 1)
            self.assertEqual(report['unreviewed_candidates'], ['demo'])
            self.assertEqual(report['scope_qualified_matching_saved_review'], [])
            (cache / 'Source0.archive').write_bytes(b'corrupt')
            process = subprocess.run(command, capture_output=True, text=True, cwd=temporary)
            self.assertEqual(process.returncode, 2, process.stderr)
            report = json.loads((root / 'result/report.json').read_text())
            self.assertEqual(report['unresolved_packages'], ['demo'])


if __name__ == '__main__':
    unittest.main()
