# SPDX-License-Identifier: MulanPSL-2.0
import gzip
import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scanner.storage import restore_snapshot


class StorageTests(unittest.TestCase):
    def fixture(self, folder):
        data = b'SQLite configuration input' * 100
        compressed = gzip.compress(data)
        parts = []
        for number, block in enumerate([compressed[:20], compressed[20:]]):
            name = 'part-' + str(number)
            (folder / name).write_bytes(block)
            parts.append({'file': name, 'bytes': len(block), 'sha256': hashlib.sha256(block).hexdigest()})
        manifest = {'file': 'snapshot.sqlite3', 'encoding': 'gzip-parts', 'parts': parts,
                    'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest()}
        (folder / 'manifest.json').write_text(json.dumps(manifest))
        return folder / manifest['file'], data, manifest

    def test_restores_verified_parts_and_reuses_existing_snapshot(self):
        with tempfile.TemporaryDirectory() as directory:
            folder = Path(directory)
            path, data, _ = self.fixture(folder)
            self.assertEqual(restore_snapshot(path).read_bytes(), data)
            (folder / 'part-0').unlink()
            self.assertEqual(restore_snapshot(path).read_bytes(), data)

    def test_bad_part_never_publishes_database(self):
        with tempfile.TemporaryDirectory() as directory:
            folder = Path(directory)
            path, _, _ = self.fixture(folder)
            (folder / 'part-1').write_bytes(b'corrupt')
            with self.assertRaisesRegex(ValueError, 'part checksum'):
                restore_snapshot(path)
            self.assertFalse(path.exists())
            self.assertFalse(list(folder.glob('*.partial')))

    def test_bad_complete_hash_removes_partial_output(self):
        with tempfile.TemporaryDirectory() as directory:
            folder = Path(directory)
            path, _, manifest = self.fixture(folder)
            manifest['sha256'] = '0' * 64
            (folder / 'manifest.json').write_text(json.dumps(manifest))
            with self.assertRaisesRegex(ValueError, 'Restored snapshot checksum'):
                restore_snapshot(path)
            self.assertFalse(path.exists())
            self.assertFalse(list(folder.glob('*.partial')))

    def test_invalid_part_path_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            folder = Path(directory)
            path, _, manifest = self.fixture(folder)
            manifest['parts'][0]['file'] = '../outside'
            (folder / 'manifest.json').write_text(json.dumps(manifest))
            with self.assertRaisesRegex(ValueError, 'Invalid snapshot part'):
                restore_snapshot(path)
            self.assertFalse(path.exists())
