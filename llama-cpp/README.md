# llama-cpp 0.4.1 — installation validation

Add `%bcond tests 0` to make upstream test installation optional for llama-cpp 0.4.1, disabled by default. The macro controls `-DLLAMA_TESTS_INSTALL` and the installed-test file lists. Existing package layout and build-time check commands are preserved.

<a id="results"></a>

## Final results

| Architecture | Tests | Build | Install / file check / smoke | Installed test outcome |
|---|---|---|---|---|
| x86_64 | OFF | PASS (OBS) | PASS / PASS_ABSENT / PASS | Macro-controlled test payload absent, verified |
| x86_64 | ON | PASS (OBS) | PASS / PASS / PASS | 35 passed; 3 blocked data; 2 failed |
| riscv64 | OFF | PASS (native) | PASS / PASS_ABSENT / PASS | Macro-controlled test payload absent, verified |
| riscv64 | ON | PASS (native) | PASS / PASS / PASS | 35 passed; 3 blocked data; 2 failed |

<a id="findings"></a>

## Findings and limits

The riscv64 CPU builds used native rpmbuild. For the additional ROCm flavor, both x86_64 builds and installations passed with the same entry counts as the CPU flavor. On riscv64, unavailable Python 3.14 dependencies for libomp blocked both ROCm builds.

The architecture-model generator loads no dynamic backends; `test-tokenizer-1-bpe` fails token round-trip checks. Three data-dependent entries lack a trusted fusion baseline or models that the generator did not produce.

<a id="environment"></a>

## Environment

| Environment | x86_64 | riscv64 |
|---|---|---|
| Test container | openRuyi Creek | openRuyi Creek |
| Host | Fedora Linux 44 (Workstation Edition) | openRuyi Creek |
| Platform | VMware VM | SpacemiT K3 Pico-ITX |

<a id="installed-files"></a>

## Installed test files

| File role | x86_64 | riscv64 |
|---|---:|---:|
| test-entry | 40 | 40 |

<details>
<summary>x86_64 — every installed test/support file name and role</summary>

```text
/usr/bin/test-alloc — test-entry — owner llama-cpp
/usr/bin/test-arg-parser — test-entry — owner llama-cpp
/usr/bin/test-autorelease — test-entry — owner llama-cpp
/usr/bin/test-backend-ops — test-entry — owner llama-cpp
/usr/bin/test-backend-sampler — test-entry — owner llama-cpp
/usr/bin/test-batch-alloc — test-entry — owner llama-cpp
/usr/bin/test-chat — test-entry — owner llama-cpp
/usr/bin/test-chat-analysis — test-entry — owner llama-cpp
/usr/bin/test-chat-auto-parser — test-entry — owner llama-cpp
/usr/bin/test-chat-peg-parser — test-entry — owner llama-cpp
/usr/bin/test-chat-template — test-entry — owner llama-cpp
/usr/bin/test-export-graph-ops — test-entry — owner llama-cpp
/usr/bin/test-fusion — test-entry — owner llama-cpp
/usr/bin/test-gbnf-validator — test-entry — owner llama-cpp
/usr/bin/test-gguf — test-entry — owner llama-cpp
/usr/bin/test-grammar-integration — test-entry — owner llama-cpp
/usr/bin/test-grammar-parser — test-entry — owner llama-cpp
/usr/bin/test-jinja — test-entry — owner llama-cpp
/usr/bin/test-json-schema — test-entry — owner llama-cpp
/usr/bin/test-json-schema-to-grammar — test-entry — owner llama-cpp
/usr/bin/test-llama-archs — test-entry — owner llama-cpp
/usr/bin/test-llama-grammar — test-entry — owner llama-cpp
/usr/bin/test-log — test-entry — owner llama-cpp
/usr/bin/test-model-load-cancel — test-entry — owner llama-cpp
/usr/bin/test-model-resolution — test-entry — owner llama-cpp
/usr/bin/test-mtmd-c-api — test-entry — owner llama-cpp
/usr/bin/test-mtmd-impl — test-entry — owner llama-cpp
/usr/bin/test-opt — test-entry — owner llama-cpp
/usr/bin/test-peg-parser — test-entry — owner llama-cpp
/usr/bin/test-quant-type-selection — test-entry — owner llama-cpp
/usr/bin/test-reasoning-budget — test-entry — owner llama-cpp
/usr/bin/test-recurrent-state-rollback — test-entry — owner llama-cpp
/usr/bin/test-sampling — test-entry — owner llama-cpp
/usr/bin/test-save-load-state — test-entry — owner llama-cpp
/usr/bin/test-state-restore-fragmented — test-entry — owner llama-cpp
/usr/bin/test-thread-safety — test-entry — owner llama-cpp
/usr/bin/test-tokenizer-0 — test-entry — owner llama-cpp
/usr/bin/test-tokenizer-1-bpe — test-entry — owner llama-cpp
/usr/bin/test-tokenizer-1-spm — test-entry — owner llama-cpp
/usr/bin/test-unicode — test-entry — owner llama-cpp
```

</details>

<details>
<summary>riscv64 — every installed test/support file name and role</summary>

```text
/usr/bin/test-alloc — test-entry — owner llama-cpp
/usr/bin/test-arg-parser — test-entry — owner llama-cpp
/usr/bin/test-autorelease — test-entry — owner llama-cpp
/usr/bin/test-backend-ops — test-entry — owner llama-cpp
/usr/bin/test-backend-sampler — test-entry — owner llama-cpp
/usr/bin/test-batch-alloc — test-entry — owner llama-cpp
/usr/bin/test-chat — test-entry — owner llama-cpp
/usr/bin/test-chat-analysis — test-entry — owner llama-cpp
/usr/bin/test-chat-auto-parser — test-entry — owner llama-cpp
/usr/bin/test-chat-peg-parser — test-entry — owner llama-cpp
/usr/bin/test-chat-template — test-entry — owner llama-cpp
/usr/bin/test-export-graph-ops — test-entry — owner llama-cpp
/usr/bin/test-fusion — test-entry — owner llama-cpp
/usr/bin/test-gbnf-validator — test-entry — owner llama-cpp
/usr/bin/test-gguf — test-entry — owner llama-cpp
/usr/bin/test-grammar-integration — test-entry — owner llama-cpp
/usr/bin/test-grammar-parser — test-entry — owner llama-cpp
/usr/bin/test-jinja — test-entry — owner llama-cpp
/usr/bin/test-json-schema — test-entry — owner llama-cpp
/usr/bin/test-json-schema-to-grammar — test-entry — owner llama-cpp
/usr/bin/test-llama-archs — test-entry — owner llama-cpp
/usr/bin/test-llama-grammar — test-entry — owner llama-cpp
/usr/bin/test-log — test-entry — owner llama-cpp
/usr/bin/test-model-load-cancel — test-entry — owner llama-cpp
/usr/bin/test-model-resolution — test-entry — owner llama-cpp
/usr/bin/test-mtmd-c-api — test-entry — owner llama-cpp
/usr/bin/test-mtmd-impl — test-entry — owner llama-cpp
/usr/bin/test-opt — test-entry — owner llama-cpp
/usr/bin/test-peg-parser — test-entry — owner llama-cpp
/usr/bin/test-quant-type-selection — test-entry — owner llama-cpp
/usr/bin/test-reasoning-budget — test-entry — owner llama-cpp
/usr/bin/test-recurrent-state-rollback — test-entry — owner llama-cpp
/usr/bin/test-sampling — test-entry — owner llama-cpp
/usr/bin/test-save-load-state — test-entry — owner llama-cpp
/usr/bin/test-state-restore-fragmented — test-entry — owner llama-cpp
/usr/bin/test-thread-safety — test-entry — owner llama-cpp
/usr/bin/test-tokenizer-0 — test-entry — owner llama-cpp
/usr/bin/test-tokenizer-1-bpe — test-entry — owner llama-cpp
/usr/bin/test-tokenizer-1-spm — test-entry — owner llama-cpp
/usr/bin/test-unicode — test-entry — owner llama-cpp
```

</details>

<a id="build"></a>
<a id="installation"></a>

## Build, installation and smoke commands

<details>
<summary>Recorded installation and smoke commands for all four configurations</summary>

<a id="x86_64-off"></a>

### x86_64 tests OFF

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/llama-cpp-0.4.1-3.1.nor.it20261201off.x86_64.rpm
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' llama-cpp
```

Exit: 0.

```sh
dnf check
```

Exit: 0.

```sh
rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}
'
```

Exit: 0.

```sh
/usr/bin/llama-cli --version
```

Exit: 0.

<a id="x86_64-on"></a>

### x86_64 tests ON

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/llama-cpp-0.4.1-3.1.nor.it20261201on.x86_64.rpm
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' llama-cpp
```

Exit: 0.

```sh
dnf check
```

Exit: 0.

```sh
rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}
'
```

Exit: 0.

```sh
/usr/bin/llama-cli --version
```

Exit: 0.

<a id="riscv64-off"></a>

### riscv64 tests OFF

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/llama-cpp-0.4.1-1.nor.it20261217nativeoff.riscv64.rpm
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' llama-cpp
```

Exit: 0.

```sh
dnf check
```

Exit: 0.

```sh
rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}
'
```

Exit: 0.

```sh
/usr/bin/llama-cli --version
```

Exit: 0.

<a id="riscv64-on"></a>

### riscv64 tests ON

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/llama-cpp-0.4.1-1.nor.it20261217nativeon.riscv64.rpm
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' llama-cpp
```

Exit: 0.

```sh
dnf check
```

Exit: 0.

```sh
rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}
'
```

Exit: 0.

```sh
/usr/bin/llama-cli --version
```

Exit: 0.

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

[PR #2179](https://github.com/openRuyi-Project/openRuyi/pull/2179) · [Package source](https://github.com/berial23/openRuyi/tree/292f48777d2849efa40d63e45f610b8ce3fd9a4e/SPECS/llama-cpp) · [Source identity](../artifacts/llama-cpp/source.json)
