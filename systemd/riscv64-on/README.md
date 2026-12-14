# systemd 262.2 — riscv64 / tests ON

[Package result overview](../README.md)

## Result at a glance

| Build | Installation | Test file check | Smoke | Installed test results |
|---|---|---|---|---|
| PASS | PASS | PASS | PASS | 399 environment prerequisites missing; 16 manual interaction required; 356 passed; 1 hardware prerequisites missing; 19 skipped by upstream; 19 passed with upstream skips |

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

| Not-executed / prerequisite group | Entries | Why |
|---|---:|---|
| Environment prerequisites missing | 397 | This installed integration entry must run in a disposable booted systemd test image; this private container does not boot systemd as PID 1 and has no delegated system cgroup/device namespace. |
| Manual interaction required | 1 | Upstream manual-test entry: network interface name and IPv4 address in an isolated address-conflict scenario. |
| Manual interaction required | 4 | Upstream manual-test entry: booted logind/homed session, an interactive terminal and operator responses. |
| Manual interaction required | 1 | Upstream manual-test entry: BPF LSM-capable kernel, privileged isolated policy and an attach/check/mmap target path. |
| Environment prerequisites missing | 1 | Required fixture/environment: quota-enabled disposable filesystem, a selected user and known quota limits; this container overlay has no quota test filesystem. |
| Environment prerequisites missing | 1 | Required fixture/environment: a booted systemd-resolved service with DNSSEC enabled on system D-Bus and reachable upstream public DNSSEC test domains. |
| Manual interaction required | 1 | Upstream manual-test entry: a supervising systemd service with NOTIFY_SOCKET and a store/check/listen/exit scenario. |
| Manual interaction required | 1 | Upstream manual-test entry: a booted homed service on system D-Bus and disposable home/credential setup. |
| Manual interaction required | 3 | Upstream manual-test entry: isolated network interface/peer and explicit network address or packet scenario. |
| Manual interaction required | 1 | Upstream manual-test entry: a booted disposable live-update environment and store/check mode. |
| Manual interaction required | 1 | Upstream manual-test entry: an isolated nftables namespace, family/table/set and all six command arguments. |
| Manual interaction required | 1 | Upstream manual-test entry: disposable chroot/project trees and namespace privileges. |
| Manual interaction required | 1 | Upstream manual-test entry: input QCOW2 and reference raw image paths. |
| Hardware prerequisites missing | 1 | Required fixture/environment: a disposable partitioned block device and permission to issue BLKRRPART; no disposable block device is exposed. |
| Manual interaction required | 1 | Upstream manual-test entry: a selected device/syspath and corresponding udev rules. |

Named entries, candidate commands and exact prerequisites are in [the complete result lists](tests.md).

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

Installation: **PASS**. Test files: **PASS**. Smoke: **PASS**.

### install

```sh
dnf \
  -y \
  --setopt=install_weak_deps=False \
  --setopt=localpkg_gpgcheck=False \
  --setopt=optional_metadata_types=filelists \
  --refresh \
  install \
  /bundle/rpms/systemd-262.2-2.1.nor.it20261201on.riscv64.rpm \
  /bundle/rpms/systemd-libs-262.2-2.1.nor.it20261201on.riscv64.rpm \
  /bundle/rpms/systemd-networkd-262.2-2.1.nor.it20261201on.riscv64.rpm \
  /bundle/rpms/systemd-pam-262.2-2.1.nor.it20261201on.riscv64.rpm \
  /bundle/rpms/systemd-resolved-262.2-2.1.nor.it20261201on.riscv64.rpm \
  /bundle/rpms/systemd-rpm-macros-262.2-2.1.nor.it20261201on.noarch.rpm \
  /bundle/rpms/systemd-shared-262.2-2.1.nor.it20261201on.riscv64.rpm \
  /bundle/rpms/systemd-sysusers-262.2-2.1.nor.it20261201on.riscv64.rpm \
  /bundle/rpms/systemd-udev-262.2-2.1.nor.it20261201on.riscv64.rpm \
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
 openruyi Base                          100% |  16.6 MiB/s |  23.7 MiB |  00m01s
Repositories loaded.
Package "libarchive-3.8.9-9.4.or.riscv64" is already installed.

Package                       Arch    Version                      Repository        Size
Upgrading:
 libarchive                   riscv64 0:3.8.9-9.5.or               Base         845.7 KiB
[50/53] Removing libuuid-0:2.42.4-17.2. 100% | 352.0   B/s |   6.0   B |  00m00s
[51/53] Removing systemd-libs-0:261.1-2 100% | 842.0   B/s |  16.0   B |  00m00s
[52/53] Removing libsmartcols-0:2.42.4- 100% | 200.0   B/s |   4.0   B |  00m00s
[53/53] Removing libarchive-0:3.8.9-9.4 100% |   2.0   B/s |   9.0   B |  00m04s
>>> Running %triggerin scriptlet: systemd-0:262.2-2.1.nor.it20261201on.riscv64
>>> Finished %triggerin scriptlet: systemd-0:262.2-2.1.nor.it20261201on.riscv64
>>> Scriptlet output:
>>> Creating group 'systemd-network' with GID 993.
>>> Creating user 'systemd-network' (systemd Network Management) with UID 993 and GID 993.
>>> Creating group 'systemd-resolve' with GID 992.
>>> Creating user 'systemd-resolve' (systemd Resolver) with UID 992 and GID 992.
>>> 
Warning: skipped OpenPGP checks for 9 packages from repository: @commandline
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

399 environment prerequisites missing; 16 manual interaction required; 356 passed; 1 hardware prerequisites missing; 19 skipped by upstream; 19 passed with upstream skips. [Every command, parameter, output and explanation](tests.md).

<a id="files"></a>

## Installed test files

2439 recorded installed test-related paths in this profile. [Complete grouped file inventory](files.md).

<a id="scripts-and-files"></a>

## Execution scripts and file guide

These are the actual saved execution files. The report above explains their commands and outcomes without requiring the reader to run them.

| File | Purpose | View |
|---|---|---|
| <code>base-harness.py</code> | Shared RPM installation, ownership checks and process execution functions. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/systemd/riscv64-on/scripts/base-harness.py) |
| <code>command.json</code> | Recorded container invocation, image, permissions and mounts. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/systemd/riscv64-on/scripts/command.json) |
| <code>complete-fixtures/base-harness.py</code> | Shared RPM installation, ownership checks and process execution functions. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/systemd/riscv64-on/scripts/complete-fixtures/base-harness.py) |
| <code>complete-fixtures/command.json</code> | Recorded container invocation, image, permissions and mounts. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/systemd/riscv64-on/scripts/complete-fixtures/command.json) |
| <code>complete-fixtures/config.json</code> | Exact RPM names/hashes, expected test payload, dependencies and fixture settings. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/systemd/riscv64-on/scripts/complete-fixtures/config.json) |
| <code>complete-fixtures/harness.py</code> | Performs this profile’s installation, file checks, smoke commands and installed-test execution. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/systemd/riscv64-on/scripts/complete-fixtures/harness.py) |
| <code>complete-fixtures/request.json</code> | Selects the private fixture scenario and installed entries used by this execution. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/systemd/riscv64-on/scripts/complete-fixtures/request.json) |
| <code>config.json</code> | Exact RPM names/hashes, expected test payload, dependencies and fixture settings. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/systemd/riscv64-on/scripts/config.json) |
| <code>harness.py</code> | Performs this profile’s installation, file checks, smoke commands and installed-test execution. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/systemd/riscv64-on/scripts/harness.py) |
| <code>test-prerequisites/base-harness.py</code> | Shared RPM installation, ownership checks and process execution functions. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/systemd/riscv64-on/scripts/test-prerequisites/base-harness.py) |
| <code>test-prerequisites/command.json</code> | Recorded container invocation, image, permissions and mounts. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/systemd/riscv64-on/scripts/test-prerequisites/command.json) |
| <code>test-prerequisites/config.json</code> | Exact RPM names/hashes, expected test payload, dependencies and fixture settings. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/systemd/riscv64-on/scripts/test-prerequisites/config.json) |
| <code>test-prerequisites/harness.py</code> | Performs this profile’s installation, file checks, smoke commands and installed-test execution. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/systemd/riscv64-on/scripts/test-prerequisites/harness.py) |
| <code>test-prerequisites/request.json</code> | Selects the private fixture scenario and installed entries used by this execution. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/systemd/riscv64-on/scripts/test-prerequisites/request.json) |

[Guide to every original archive member](artifact-guide.md).

## Source and RPM identity

- Tested source commit: <code>606b92e605d4868493a6a378dcd8622df666c194</code>
- SPEC SHA256: <code>cd32eb759a6f5dcf70beb55700b542371896258240cb16bda58f3ac051cac0ff</code>
- PR: [https://github.com/openRuyi-Project/openRuyi/pull/2003](https://github.com/openRuyi-Project/openRuyi/pull/2003)
- PR head checked for this documentation: <code>ae67239371cdd010bb151537708911c22328df61</code>
- Complete PR package files match the tested inputs: **yes**.

| Installed RPM | SHA256 |
|---|---|
| <code>systemd-262.2-2.1.nor.it20261201on.riscv64</code> | <code>a84bdabd9ef3f2978f8d33630941ceca9e5ecb538b57d8f4d199782e1b3b9994</code> |
| <code>systemd-libs-262.2-2.1.nor.it20261201on.riscv64</code> | <code>5d071cbb5723a3970bed42f9d1c41fa597a974172996775acfd5d5f5562acc65</code> |
| <code>systemd-networkd-262.2-2.1.nor.it20261201on.riscv64</code> | <code>07b178c6583f0e633a2943822b8945e74c3e61d0d18fd69e9b86484f883480d3</code> |
| <code>systemd-pam-262.2-2.1.nor.it20261201on.riscv64</code> | <code>d2f98952e2df761020d8cc7367f9e7788bd2444bb4740d558298adcdf53e8cb6</code> |
| <code>systemd-resolved-262.2-2.1.nor.it20261201on.riscv64</code> | <code>53ac7877e5531f32e6bbef791362a71df693b4bfda4f18d762e2c2c4854c573b</code> |
| <code>systemd-rpm-macros-262.2-2.1.nor.it20261201on.noarch</code> | <code>34ed44d45f54325461465b82608f09397b8e53c7645c0be22cb7417340992599</code> |
| <code>systemd-shared-262.2-2.1.nor.it20261201on.riscv64</code> | <code>2a3af6b5919dc11525778505144c344a9242aa3cea8f0533b5fce4b4a8c1dfcf</code> |
| <code>systemd-sysusers-262.2-2.1.nor.it20261201on.riscv64</code> | <code>a08bd6ee5c86a1f630875660252b7d6a05d123086856a002d259a9756684be29</code> |
| <code>systemd-udev-262.2-2.1.nor.it20261201on.riscv64</code> | <code>5f975eec01bde8eda155be94b22c214db7da6bb51e50006867c49f129f61c7b4</code> |

## Optional original artifacts

The results, commands and explanations above can be read directly in the browser. These original artifacts are retained for deeper inspection:

- [Full original execution archive](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/systemd/riscv64-on/logs.tar.gz)
- [Original build output archive](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/systemd/riscv64-on/build-logs.tar.gz)
- [Original installation output](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/systemd/riscv64-on/installation.log)
- [Original machine-readable result](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/systemd/riscv64-on/results.json)
