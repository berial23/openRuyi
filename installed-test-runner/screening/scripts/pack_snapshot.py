#!/usr/bin/env python3
# SPDX-License-Identifier: MulanPSL-2.0
"""Package the configuration snapshot into portable gzip parts."""
import gzip
import hashlib
import json
from pathlib import Path
import shutil
import tempfile


def main():
    folder = Path(__file__).resolve().parents[1] / 'snapshots'
    manifest_path = folder / 'manifest.json'
    manifest = json.loads(manifest_path.read_text())
    source = folder / manifest['file']
    assert source.stat().st_size == manifest['bytes']
    assert hashlib.sha256(source.read_bytes()).hexdigest() == manifest['sha256']
    parts = []
    (folder / 'parts').mkdir(exist_ok=True)
    with tempfile.TemporaryFile() as compressed:
        with source.open('rb') as stream, gzip.GzipFile(fileobj=compressed, mode='wb', mtime=0, filename='') as output:
            shutil.copyfileobj(stream, output)
        compressed.seek(0)
        index = 0
        for data in iter(lambda: compressed.read(32 * 1024 * 1024), b''):
            name = 'parts/source-configurations.gz.' + str(index).zfill(3)
            (folder / name).write_bytes(data)
            parts.append({'file': name, 'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest()})
            index += 1
    manifest.update(encoding='gzip-parts', parts=parts)
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({'snapshot_parts': len(parts), 'compressed_bytes': sum(p['bytes'] for p in parts)}))


if __name__ == '__main__':
    main()
