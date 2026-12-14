# systemd 262.2 — x86_64 / tests ON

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
| Architecture | x86_64 |
| Test container | openRuyi Creek |
| Host | Fedora Linux 44 (Workstation Edition) |
| Platform | VMware20,1 |
| Kernel | Linux fedora 7.3.6-200.fc44.x86_64 #1 SMP PREEMPT_DYNAMIC Mon Nov 23 20:01:19 UTC 2026 x86_64 GNU/Linux |
| Podman | 5.8.9 |
| Firmware | VMW201.00V.21805430.B64.2305221830 |

The exact container image, mounts, capabilities and isolation options are recorded in [the execution configuration](#scripts-and-files).
<a id="build"></a>

## Build

**PASS** — native openRuyi container rpmbuild. [Command, checks and output](build.md).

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
  /bundle/rpms/systemd-262.2-1.nor.it20261211on.x86_64.rpm \
  /bundle/rpms/systemd-libs-262.2-1.nor.it20261211on.x86_64.rpm \
  /bundle/rpms/systemd-networkd-262.2-1.nor.it20261211on.x86_64.rpm \
  /bundle/rpms/systemd-pam-262.2-1.nor.it20261211on.x86_64.rpm \
  /bundle/rpms/systemd-resolved-262.2-1.nor.it20261211on.x86_64.rpm \
  /bundle/rpms/systemd-rpm-macros-262.2-1.nor.it20261211on.noarch.rpm \
  /bundle/rpms/systemd-shared-262.2-1.nor.it20261211on.x86_64.rpm \
  /bundle/rpms/systemd-sysusers-262.2-1.nor.it20261211on.x86_64.rpm \
  /bundle/rpms/systemd-udev-262.2-1.nor.it20261211on.x86_64.rpm \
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
  kbd \
  libcap-progs \
  python-pytest
```

Exit: **0**.

```text
Updating and loading repositories:
 openruyi Base                          100% |  14.0 KiB/s |   1.6 KiB |  00m00s
Repositories loaded.
Package "libarchive-3.8.9-9.4.or.x86_64" is already installed.

Package                       Arch   Version                    Repository              Size
Downgrading:
 systemd-libs                 x86_64 0:262.2-1.nor.it20261211on @commandline         2.4 MiB
[58/61] Removing systemd-libs-0:262.2-2 100% |   1.7 KiB/s |  14.0   B |  00m00s
[59/61] Removing libsmartcols-0:2.42.4- 100% | 800.0   B/s |   4.0   B |  00m00s
[60/61] Removing libcap-0:2.76-5.123.or 100% |   1.7 KiB/s |  14.0   B |  00m00s
[61/61] Removing libarchive-0:3.8.9-9.4 100% |   8.0   B/s |   9.0   B |  00m01s
>>> Running %triggerin scriptlet: systemd-0:262.2-1.nor.it20261211on.x86_64
>>> Finished %triggerin scriptlet: systemd-0:262.2-1.nor.it20261211on.x86_64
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
| <code>base-harness.py</code> | Shared RPM installation, ownership checks and process execution functions. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/systemd/x86_64-on/scripts/base-harness.py) |
| <code>command.json</code> | Recorded container invocation, image, permissions and mounts. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/systemd/x86_64-on/scripts/command.json) |
| <code>config.json</code> | Exact RPM names/hashes, expected test payload, dependencies and fixture settings. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/systemd/x86_64-on/scripts/config.json) |
| <code>corrected-native-host-driver.py</code> | Execution helper/configuration for the recorded private fixture scenario. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/systemd/x86_64-on/scripts/corrected-native-host-driver.py) |
| <code>harness.py</code> | Performs this profile’s installation, file checks, smoke commands and installed-test execution. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/systemd/x86_64-on/scripts/harness.py) |
| <code>native-build-corrected.py</code> | Execution helper/configuration for the recorded private fixture scenario. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/systemd/x86_64-on/scripts/native-build-corrected.py) |

[Guide to every original archive member](artifact-guide.md).

## Source and RPM identity

- Tested source commit: <code>606b92e605d4868493a6a378dcd8622df666c194</code>
- SPEC SHA256: <code>cd32eb759a6f5dcf70beb55700b542371896258240cb16bda58f3ac051cac0ff</code>
- PR: [https://github.com/openRuyi-Project/openRuyi/pull/2003](https://github.com/openRuyi-Project/openRuyi/pull/2003)
- PR head checked for this documentation: <code>ae67239371cdd010bb151537708911c22328df61</code>
- Complete PR package files match the tested inputs: **yes**.

| Installed RPM | SHA256 |
|---|---|
| <code>systemd-262.2-1.nor.it20261211on.x86_64</code> | <code>b0ff4b60cd6c44a723e191575ea496d68feef2ffeec975821be2c63a684cdad2</code> |
| <code>systemd-libs-262.2-1.nor.it20261211on.x86_64</code> | <code>2397cc2ef1fccdaa471654831eaac0f300b056197298ca0d2c2e92f311f1d702</code> |
| <code>systemd-networkd-262.2-1.nor.it20261211on.x86_64</code> | <code>dc566ea642e2b4403ea610293f20b5f80be047ffc40adefb0b0c97a1c27d6291</code> |
| <code>systemd-pam-262.2-1.nor.it20261211on.x86_64</code> | <code>69b9f69ed9b2086af8c892c59323ddc60fb8940d296222d20ee4296228ef527f</code> |
| <code>systemd-resolved-262.2-1.nor.it20261211on.x86_64</code> | <code>f464319075cc58a5f09a8ee9496b690ed74765a2e19fe4f50653a71e0c758474</code> |
| <code>systemd-rpm-macros-262.2-1.nor.it20261211on.noarch</code> | <code>d1113526b0c5e1fdf5166ed4cad37aaa4ad074055f0004d5c85737f2999421d2</code> |
| <code>systemd-shared-262.2-1.nor.it20261211on.x86_64</code> | <code>7c71f1ffe21180ce68899765c9cac69dd4d00bba8f53cff313fa0fcea4ce0866</code> |
| <code>systemd-sysusers-262.2-1.nor.it20261211on.x86_64</code> | <code>c70390dab62b41b69b02b657b2709959a199722a0cc0f30a0edf463a17ae1e3e</code> |
| <code>systemd-udev-262.2-1.nor.it20261211on.x86_64</code> | <code>3eccf791a250002504f20e0fc764d6fad140881228f5c43611307100b90083fc</code> |

## Optional original artifacts

The results, commands and explanations above can be read directly in the browser. These original artifacts are retained for deeper inspection:

- [Full original execution archive](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/systemd/x86_64-on/logs.tar.gz)
- [Original build output archive](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/systemd/x86_64-on/build-logs.tar.gz)
- [Original installation output](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/systemd/x86_64-on/installation.log)
- [Original machine-readable result](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/systemd/x86_64-on/results.json)
