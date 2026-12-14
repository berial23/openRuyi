# systemd 262.2 — riscv64 / tests OFF

[Package result overview](../README.md)

## Result at a glance

| Build | Installation | Test file check | Smoke | Installed test results |
|---|---|---|---|---|
| PASS | PASS | PASS_ABSENT | PASS | Tests OFF: optional files absent |

| Read this section | What it shows |
|---|---|
| [Build details](build.md) | Actual build command/method, outcome, check output and build failure if any |
| [Installation / smoke commands](commands.md) | Exact installation, ownership, dependency, fixture and smoke commands with exit status and key output |
| [Every installed test file](files.md) | Complete named file lists, ownership, permissions, roles, and test-entry links |
| [Every test command and result](tests.md) | Commands, arguments, execution status, output, and failure/skip/prerequisite reasons |
| [Archive file guide](artifact-guide.md) | Meaning of every file in the retained original archive; downloading is optional |

<a id="failure-explanations"></a>

## Failure and prerequisite explanations

No failed installed-test entry was recorded for this profile.

## Test environment

| Item | Recorded value |
|---|---|
| Architecture | riscv64 |
| Test container | openRuyi Creek |
| Host | openRuyi Creek |
| Platform | SpacemiT K3 Pico-ITX |
| Kernel | Linux openruyi 7.3.4-2.0_561.1.or #1 SMP PREEMPT_DYNAMIC Wed Nov 11 12:08:11 UTC 2026 riscv64 GNU/Linux |
| Podman | 5.8.2 |
| Firmware | 2022.10-g1f3cd97b |

The exact container image, mounts, capabilities and isolation options are recorded in [the execution configuration](#scripts-and-files).
<a id="build"></a>

## Build

**PASS** — OBS. [Command, checks and output](build.md).

<a id="installation"></a>

## Installation, file checks and smoke

Installation: **PASS**. Test files: **PASS_ABSENT**. Smoke: **PASS**.

### install

```sh
dnf \
  -y \
  --setopt=install_weak_deps=False \
  --setopt=localpkg_gpgcheck=False \
  --setopt=optional_metadata_types=filelists \
  --refresh \
  install \
  /bundle/rpms/systemd-262.2-2.1.nor.it20261201off.riscv64.rpm \
  /bundle/rpms/systemd-libs-262.2-2.1.nor.it20261201off.riscv64.rpm \
  /bundle/rpms/systemd-networkd-262.2-2.1.nor.it20261201off.riscv64.rpm \
  /bundle/rpms/systemd-pam-262.2-2.1.nor.it20261201off.riscv64.rpm \
  /bundle/rpms/systemd-resolved-262.2-2.1.nor.it20261201off.riscv64.rpm \
  /bundle/rpms/systemd-rpm-macros-262.2-2.1.nor.it20261201off.noarch.rpm \
  /bundle/rpms/systemd-shared-262.2-2.1.nor.it20261201off.riscv64.rpm \
  /bundle/rpms/systemd-sysusers-262.2-2.1.nor.it20261201off.riscv64.rpm \
  dbus-tools \
  diffutils \
  cryptsetup-libs \
  elfutils \
  libarchive \
  libpwquality \
  libmicrohttpd \
  kmod-libs \
  libseccomp \
  cpio \
  kbd
```

Exit: **0**.

```text
Updating and loading repositories:
 openruyi Base                          100% |  16.4 MiB/s |  23.6 MiB |  00m01s
Repositories loaded.
Package "libarchive-3.8.9-9.4.or.riscv64" is already installed.

Package                       Arch    Version                       Repository        Size
Upgrading:
 libarchive                   riscv64 0:3.8.9-9.5.or                Base         845.7 KiB
[50/53] Removing libuuid-0:2.42.4-17.2. 100% | 750.0   B/s |   6.0   B |  00m00s
[51/53] Removing systemd-libs-0:261.1-2 100% |   1.7 KiB/s |  16.0   B |  00m00s
[52/53] Removing libsmartcols-0:2.42.4- 100% | 500.0   B/s |   4.0   B |  00m00s
[53/53] Removing libarchive-0:3.8.9-9.4 100% |  17.0   B/s |   9.0   B |  00m01s
>>> Running %triggerin scriptlet: systemd-0:262.2-2.1.nor.it20261201off.riscv64
>>> Finished %triggerin scriptlet: systemd-0:262.2-2.1.nor.it20261201off.riscv64
>>> Scriptlet output:
>>> Creating group 'systemd-network' with GID 993.
>>> Creating user 'systemd-network' (systemd Network Management) with UID 993 and GID 993.
>>> Creating group 'systemd-resolve' with GID 992.
>>> Creating user 'systemd-resolve' (systemd Resolver) with UID 992 and GID 992.
>>> 
Warning: skipped OpenPGP checks for 8 packages from repository: @commandline
Complete!
```
### smoke-0

```sh
/usr/bin/systemctl --version
```

Exit: **0**.

```text
systemd 262 (262.2)
+PAM +AUDIT -SELINUX -APPARMOR +IMA +IPE -SMACK +SECCOMP +GNUTLS +OPENSSL +ACL +BLKID +CURL +ELFUTILS -FIDO2 +IDN2 +KMOD +LIBCRYPTSETUP +LIBCRYPTSETUP_PLUGINS +LIBFDISK +PCRE2 +PWQUALITY +P11KIT -QRENCODE -TPM2 +BZIP2 +LZ4 +XZ +ZLIB +ZSTD -BPF_FRAMEWORK -BTF -XKBCOMMON +UTMP +LIBARCHIVE
```
### smoke-1

```sh
/usr/bin/systemd-analyze --version
```

Exit: **0**.

```text
systemd 262 (262.2)
+PAM +AUDIT -SELINUX -APPARMOR +IMA +IPE -SMACK +SECCOMP +GNUTLS +OPENSSL +ACL +BLKID +CURL +ELFUTILS -FIDO2 +IDN2 +KMOD +LIBCRYPTSETUP +LIBCRYPTSETUP_PLUGINS +LIBFDISK +PCRE2 +PWQUALITY +P11KIT -QRENCODE -TPM2 +BZIP2 +LZ4 +XZ +ZLIB +ZSTD -BPF_FRAMEWORK -BTF -XKBCOMMON +UTMP +LIBARCHIVE
```

[Complete installation, dependency, ownership and fixture command ledger](commands.md).
<a id="test-results"></a>

## Installed test results

No installed test entries recorded. [Every command, parameter, output and explanation](tests.md).

<a id="files"></a>

## Installed test files

0 recorded installed test-related paths in this profile. [Complete grouped file inventory](files.md).

<a id="scripts-and-files"></a>

## Execution scripts and file guide

These are the actual saved execution files. The report above explains their commands and outcomes without requiring the reader to run them.

| File | Purpose | View |
|---|---|---|
| <code>base-harness.py</code> | Shared RPM installation, ownership checks and process execution functions. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/systemd/riscv64-off/scripts/base-harness.py) |
| <code>command.json</code> | Recorded container invocation, image, permissions and mounts. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/systemd/riscv64-off/scripts/command.json) |
| <code>config.json</code> | Exact RPM names/hashes, expected test payload, dependencies and fixture settings. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/systemd/riscv64-off/scripts/config.json) |
| <code>harness.py</code> | Performs this profile’s installation, file checks, smoke commands and installed-test execution. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/systemd/riscv64-off/scripts/harness.py) |

[Guide to every original archive member](artifact-guide.md).

## Source and RPM identity

- Tested source commit: <code>606b92e605d4868493a6a378dcd8622df666c194</code>
- SPEC SHA256: <code>cd32eb759a6f5dcf70beb55700b542371896258240cb16bda58f3ac051cac0ff</code>
- PR: [https://github.com/openRuyi-Project/openRuyi/pull/2003](https://github.com/openRuyi-Project/openRuyi/pull/2003)
- PR head checked for this documentation: <code>ae67239371cdd010bb151537708911c22328df61</code>
- Complete PR package files match the tested inputs: **yes**.

| Installed RPM | SHA256 |
|---|---|
| <code>systemd-262.2-2.1.nor.it20261201off.riscv64</code> | <code>8badd18ae3b141a3c5319bfbb857e0e5aae7ddb94e24c02452b130e9d3c68112</code> |
| <code>systemd-libs-262.2-2.1.nor.it20261201off.riscv64</code> | <code>d1ecc751ea17c86f98235e70744a46f1b0e4a8c68fbda051d5daf22797a2c792</code> |
| <code>systemd-networkd-262.2-2.1.nor.it20261201off.riscv64</code> | <code>cf6004085a7c188edb80c072be52d648090cd1f9c4b19716d288d16886fc4f01</code> |
| <code>systemd-pam-262.2-2.1.nor.it20261201off.riscv64</code> | <code>ff620fa2ddff92e783bbafb7062f517f5e70c0fc362ff2485b5828587bb58f19</code> |
| <code>systemd-resolved-262.2-2.1.nor.it20261201off.riscv64</code> | <code>9460dcc24901295df0886e1b49c36057aafe3929ce49567056338be285b8a422</code> |
| <code>systemd-rpm-macros-262.2-2.1.nor.it20261201off.noarch</code> | <code>386b83d8226fe24647ac0f3bf2a4f341a98e05bf45f1153b8d8e8499b2e1acf5</code> |
| <code>systemd-shared-262.2-2.1.nor.it20261201off.riscv64</code> | <code>7f102a7eddfa5b99e347162816f640bc0cc0b82e6bb21a50d915a66e260fec12</code> |
| <code>systemd-sysusers-262.2-2.1.nor.it20261201off.riscv64</code> | <code>ff6aca1b961d7361d25f74ebcc69618081b9541bc02d99e51349856c239ef081</code> |

## Optional original artifacts

The results, commands and explanations above can be read directly in the browser. These original artifacts are retained for deeper inspection:

- [Full original execution archive](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/systemd/riscv64-off/logs.tar.gz)
- [Original build output archive](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/systemd/riscv64-off/build-logs.tar.gz)
- [Original installation output](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/systemd/riscv64-off/installation.log)
- [Original machine-readable result](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/systemd/riscv64-off/results.json)
