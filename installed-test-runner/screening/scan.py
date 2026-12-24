#!/usr/bin/env python3
# SPDX-License-Identifier: MulanPSL-2.0
"""Run from any directory; all bundled paths resolve against this package."""
from scanner.cli import main

if __name__ == '__main__':
    raise SystemExit(main())
