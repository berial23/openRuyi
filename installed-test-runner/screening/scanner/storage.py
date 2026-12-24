# SPDX-License-Identifier: MulanPSL-2.0
"""Restore the source snapshot from checksum-verified distribution parts."""
import gzip
import hashlib
import json
from pathlib import Path
import tempfile


def restore_snapshot(path):
    path = Path(path)
    if path.exists():
        return path
    manifest = json.loads((path.parent / 'manifest.json').read_text())
    if manifest['file'] != path.name or manifest['encoding'] != 'gzip-parts':
        raise ValueError('Unsupported snapshot manifest')
    temporary = None
    try:
        with tempfile.TemporaryFile() as compressed:
            for part in manifest['parts']:
                name = Path(part['file'])
                if name.is_absolute() or '..' in name.parts:
                    raise ValueError('Invalid snapshot part path')
                source = path.parent / name
                digest = hashlib.sha256()
                size = 0
                with source.open('rb') as stream:
                    for block in iter(lambda: stream.read(1024 * 1024), b''):
                        digest.update(block)
                        size += len(block)
                        compressed.write(block)
                if size != part['bytes'] or digest.hexdigest() != part['sha256']:
                    raise ValueError('Snapshot part checksum mismatch: ' + str(name))
            compressed.seek(0)
            digest = hashlib.sha256()
            size = 0
            with tempfile.NamedTemporaryFile(dir=path.parent, suffix='.partial', delete=False) as output:
                temporary = Path(output.name)
                with gzip.GzipFile(fileobj=compressed, mode='rb') as stream:
                    for block in iter(lambda: stream.read(1024 * 1024), b''):
                        size += len(block)
                        if size > manifest['bytes']:
                            raise ValueError('Snapshot exceeds expected size')
                        digest.update(block)
                        output.write(block)
            if size != manifest['bytes'] or digest.hexdigest() != manifest['sha256']:
                raise ValueError('Restored snapshot checksum mismatch')
            temporary.replace(path)
        return path
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)
