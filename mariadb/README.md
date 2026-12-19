# mariadb 11.8.6 — installation validation

Add `%bcond tests 0` to make upstream test installation optional for mariadb 11.8.6, disabled by default. The macro controls `-DINSTALL_MYSQLTESTDIR`, conditional test dependencies and the installed-test file lists. Existing package layout and build-time checks are preserved.

<a id="results"></a>

## Final results

| Architecture | Tests | Build | Install / file check / smoke | Installed test outcome |
|---|---|---|---|---|
| x86_64 | OFF | FAILED | NOT RUN | NOT RUN — All four current profiles compile and reach CTest: 94/96 pass; aes and mf_iocache fail. The AES CBC padding/encrypt/decrypt/MD5 assertions and encrypted I/O-cache assertions fail with OpenSSL 4.1.0. |
| x86_64 | ON | FAILED | NOT RUN | NOT RUN — All four current profiles compile and reach CTest: 94/96 pass; aes and mf_iocache fail. The AES CBC padding/encrypt/decrypt/MD5 assertions and encrypted I/O-cache assertions fail with OpenSSL 4.1.0. |
| riscv64 | OFF | FAILED | NOT RUN | NOT RUN — All four current profiles compile and reach CTest: 94/96 pass; aes and mf_iocache fail. The AES CBC padding/encrypt/decrypt/MD5 assertions and encrypted I/O-cache assertions fail with OpenSSL 4.1.0. |
| riscv64 | ON | FAILED | NOT RUN | NOT RUN — All four current profiles compile and reach CTest: 94/96 pass; aes and mf_iocache fail. The AES CBC padding/encrypt/decrypt/MD5 assertions and encrypted I/O-cache assertions fail with OpenSSL 4.1.0. |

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
<summary>Recorded installation and smoke commands for all four configurations</summary>

<a id="x86_64-off"></a>

### x86_64 tests OFF

No installation command was executed for this profile. NOT RUN — All four current profiles compile and reach CTest: 94/96 pass; aes and mf_iocache fail. The AES CBC padding/encrypt/decrypt/MD5 assertions and encrypted I/O-cache assertions fail with OpenSSL 4.1.0.

<a id="x86_64-on"></a>

### x86_64 tests ON

No installation command was executed for this profile. NOT RUN — All four current profiles compile and reach CTest: 94/96 pass; aes and mf_iocache fail. The AES CBC padding/encrypt/decrypt/MD5 assertions and encrypted I/O-cache assertions fail with OpenSSL 4.1.0.

<a id="riscv64-off"></a>

### riscv64 tests OFF

No installation command was executed for this profile. NOT RUN — All four current profiles compile and reach CTest: 94/96 pass; aes and mf_iocache fail. The AES CBC padding/encrypt/decrypt/MD5 assertions and encrypted I/O-cache assertions fail with OpenSSL 4.1.0.

<a id="riscv64-on"></a>

### riscv64 tests ON

No installation command was executed for this profile. NOT RUN — All four current profiles compile and reach CTest: 94/96 pass; aes and mf_iocache fail. The AES CBC padding/encrypt/decrypt/MD5 assertions and encrypted I/O-cache assertions fail with OpenSSL 4.1.0.

</details>

<a id="test-results"></a>

## Installed-test commands and results

- **x86_64:** [every command, argument and output](x86_64-commands-and-output.md).
- **riscv64:** [every command, argument and output](riscv64-commands-and-output.md).

The per-entry prerequisites and skip output are retained in the linked logs.

## Saved scripts and logs

[Actual scripts, configuration, complete original logs and input identities](appendix.md).

<a id="source-and-artifacts"></a>

## Source binding

```json
{
  "currentbase": "68cefa7f59840545a2415866c66c2ff55e86046d",
  "currenthead": "c9bf19465587043c6c251b1404ddef9bdd703203",
  "currenttree": "0dc3102eb0b21d7a7c83c3c71255b70610dd7da1",
  "testedhead": "22ea4bb76f3784e689a143894d75f47f931c98c0",
  "testedtree": "0dc3102eb0b21d7a7c83c3c71255b70610dd7da1",
  "spec_sha256": "c6ee9d3de8e2641d3fbe414b096ada1ec25a371a70751fff1b365aaa93a0fd0c",
  "input_equivalent": true
}
```

