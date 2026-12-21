# mariadb 11.8.6 — installation validation

Add `%bcond tests 0` to make upstream test installation optional for mariadb 11.8.6, disabled by default. The macro controls `-DINSTALL_MYSQLTESTDIR`, conditional test dependencies and the installed-test file lists. Existing package layout and build-time checks are preserved.

<a id="results"></a>

## Final results

| Architecture | Tests | Build | Install / file check / smoke | Installed test outcome |
|---|---|---|---|---|
| x86_64 | OFF | FAILED | NOT RUN | NOT RUN |
| x86_64 | ON | FAILED | NOT RUN | NOT RUN |
| riscv64 | OFF | FAILED | NOT RUN | NOT RUN |
| riscv64 | ON | FAILED | NOT RUN | NOT RUN |

<a id="findings"></a>

## Findings and limits

The official full x86_64 build of the unmodified repository SPEC also passes 94/96 checks and fails `aes` and `mf_iocache` with OpenSSL 4.1.0. This is an existing issue. The four personal-project builds fail in the same checks; no matching RPMs were available for installation.

<a id="environment"></a>

## Environment

| Environment | x86_64 | riscv64 |
|---|---|---|
| Test container | openRuyi Creek | openRuyi Creek |
| Host | Fedora Linux 44 (Workstation Edition) | openRuyi Creek |
| Platform | VMware VM | SpacemiT K3 Pico-ITX |

<a id="installed-files"></a>

## Installed test files

No matching RPMs were produced; installed-file checks were not run on either architecture.

<a id="build"></a>
<a id="installation"></a>

## Build, installation and smoke commands

<details>
<summary>Build and installation status by configuration</summary>

<a id="x86_64-off"></a>

### x86_64 tests OFF

The build failed during CTest. Installation and smoke checks did not run.

<a id="x86_64-on"></a>

### x86_64 tests ON

The build failed during CTest. Installation and smoke checks did not run.

<a id="riscv64-off"></a>

### riscv64 tests OFF

The build failed during CTest. Installation and smoke checks did not run.

<a id="riscv64-on"></a>

### riscv64 tests ON

The build failed during CTest. Installation and smoke checks did not run.

</details>

<a id="test-results"></a>

## Installed-test commands and results

- **x86_64:** [CTest output and build diagnostics](x86_64-commands-and-output.md).
- **riscv64:** [CTest output and build diagnostics](riscv64-commands-and-output.md).

## Saved scripts and logs

[Build logs, input identities and upstream SPEC comparison](appendix.md).

<a id="source-and-artifacts"></a>

## Source binding

[PR #2183](https://github.com/openRuyi-Project/openRuyi/pull/2183) · [Package source](https://github.com/berial23/openRuyi/tree/c9bf19465587043c6c251b1404ddef9bdd703203/SPECS/mariadb) · [Source identity](../artifacts/mariadb/source.json)
