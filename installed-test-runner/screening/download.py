#!/usr/bin/env python3
# SPDX-License-Identifier: MulanPSL-2.0
"""Download the complete screening tool and verify its SHA256 file manifest."""
import argparse
import hashlib
from pathlib import Path, PurePosixPath
import tempfile
import urllib.parse
import urllib.request

BASE = 'https://raw.githubusercontent.com/berial23/openRuyi/test-reports/installed-tests-reviewer-guide-20261214/installed-test-runner/screening/'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--destination', type=Path, default=Path('screening'))
    args = parser.parse_args()
    args.destination.mkdir(parents=True, exist_ok=True)
    with urllib.request.urlopen(BASE + 'SHA256SUMS', timeout=120) as response:
        checksums = response.read()
    rows = checksums.decode().splitlines()
    for index, row in enumerate(rows, 1):
        digest, relative = row.split('  ', 1)
        name = PurePosixPath(relative)
        if name.is_absolute() or '..' in name.parts or len(digest) != 64:
            raise ValueError('Invalid download manifest entry')
        target = args.destination / name
        if target.exists() and hashlib.sha256(target.read_bytes()).hexdigest() == digest:
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        temporary = None
        try:
            sha = hashlib.sha256()
            with tempfile.NamedTemporaryFile(dir=target.parent, suffix='.partial', delete=False) as output:
                temporary = Path(output.name)
                with urllib.request.urlopen(BASE + urllib.parse.quote(relative), timeout=120) as response:
                    for block in iter(lambda: response.read(1024 * 1024), b''):
                        sha.update(block)
                        output.write(block)
            if sha.hexdigest() != digest:
                raise ValueError('Download checksum mismatch: ' + relative)
            temporary.replace(target)
        finally:
            if temporary is not None:
                temporary.unlink(missing_ok=True)
        print(str(index) + '/' + str(len(rows)) + ' ' + relative, flush=True)
    (args.destination / 'SHA256SUMS').write_bytes(checksums)
    print('Ready: ' + str(args.destination.resolve()))


if __name__ == '__main__':
    main()
