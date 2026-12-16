# systemd — saved scripts and full logs

[Return to the reviewer report](README.md). These are the original saved files, retained without changes. The report and individual-command documents show the results directly; downloading archives is optional.

| Profile | Saved run scripts/configuration | Complete installation log | Complete test logs | Complete build logs |
|---|---|---|---|---|
| x86_64 / OFF | [Scripts / configuration](https://github.com/berial23/openRuyi/tree/9981ca465418b7e910e64939b695d5631baaed55/systemd/x86_64-off/scripts) | [Installation log](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/systemd/x86_64-off/installation.log) | [Full test logs](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/systemd/x86_64-off/logs.tar.gz) | [Full build logs](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/systemd/x86_64-off/build-logs.tar.gz) |
| x86_64 / ON | [Scripts / configuration](https://github.com/berial23/openRuyi/tree/9981ca465418b7e910e64939b695d5631baaed55/systemd/x86_64-on/scripts) | [Installation log](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/systemd/x86_64-on/installation.log) | [Full test logs](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/systemd/x86_64-on/logs.tar.gz) | [Full build logs](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/systemd/x86_64-on/build-logs.tar.gz) |
| riscv64 / OFF | [Scripts / configuration](https://github.com/berial23/openRuyi/tree/9981ca465418b7e910e64939b695d5631baaed55/systemd/riscv64-off/scripts) | [Installation log](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/systemd/riscv64-off/installation.log) | [Full test logs](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/systemd/riscv64-off/logs.tar.gz) | [Full build logs](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/systemd/riscv64-off/build-logs.tar.gz) |
| riscv64 / ON | [Scripts / configuration](https://github.com/berial23/openRuyi/tree/9981ca465418b7e910e64939b695d5631baaed55/systemd/riscv64-on/scripts) | [Installation log](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/systemd/riscv64-on/installation.log) | [Full test logs](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/systemd/riscv64-on/logs.tar.gz) | [Full build logs](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/systemd/riscv64-on/build-logs.tar.gz) |

`harness.py` runs installation/file/smoke/test checks; `config.json` records RPM identities and fixtures; `command.json` records the container invocation. Logs retain complete stdout/stderr and exits.

[Archive filename guide and supporting command ledgers](https://github.com/berial23/openRuyi/blob/c5a2c6d66958e9de94feb408bdab8f83b4dd77eb/systemd/README.md) · [Original checksums](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/SHA256SUMS).

## Tested source identity

- Tested source commit(s): `606b92e605d4868493a6a378dcd8622df666c194`.
- Recorded PR head: `ae67239371cdd010bb151537708911c22328df61`. The package directory was verified against the tested input files.
