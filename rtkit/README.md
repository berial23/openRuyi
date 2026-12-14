# rtkit 0.14 — installation validation

Add `%bcond tests 0` to make upstream test installation optional for rtkit 0.14, disabled by default. The macro controls `-Dinstalled_tests=true/false` and the test-program file list in the existing main package.

This page shows conclusions, environments, file names and every command/result. The individual-command documents retain the original detailed output excerpts, one document per architecture. Long lists expand in place; no archive download is needed.

[Results](#results) · [Findings](#findings) · [Environment](#environment) · [Installed files](#installed-files) · [Commands and results](#test-results)

<a id="results"></a>

## Final results

| Architecture | Tests | Build | Install / file check / smoke | Installed test outcome |
|---|---|---|---|---|
| x86_64 | OFF | PASS (native openRuyi container rpmbuild) | PASS / PASS_ABSENT / PASS | Optional test payload absent, verified |
| x86_64 | ON | PASS (native openRuyi container rpmbuild) | PASS / PASS / PASS | 1 passed |
| riscv64 | OFF | PASS (OBS) | PASS / PASS_ABSENT / PASS | Optional test payload absent, verified |
| riscv64 | ON | PASS (OBS) | PASS / PASS / PASS | 1 passed |

<a id="findings"></a>

## Findings and limits

All four builds and installations passed. The installed `rtkit-test` passed on both architectures: it obtained **nice -10** and **SCHED_RR priority 10** through the private D-Bus/rtkit setup.

<a id="environment"></a>

## Environment

Fresh native openRuyi Creek containers were used for installation and runtime tests. Host package inventories were unchanged and the test containers were removed.

| Environment | x86_64 | riscv64 |
|---|---|---|
| Test container | openRuyi Creek | openRuyi Creek |
| Host | Fedora Linux 44 (Workstation Edition) | openRuyi Creek |
| Platform | VMware20,1 | SpacemiT K3 Pico-ITX |
| Kernel | 7.3.6-200.fc44.x86_64 | 7.3.4-2.0_561.1.or |
| Podman | 5.8.9 | 5.8.2 |
| Firmware | VMW201.00V.21805430.B64.2305221830 | 2022.10-g1f3cd97b |

Both tests modes were built and installed on x86_64 and riscv64. The riscv64 RPMs were built by OBS. The x86_64 RPMs were built with `rpmbuild -ba` in native openRuyi containers using the unchanged SPEC and source verified by checksum: OBS could not resolve Meson's Python ABI 3.14 requirement against Python 3.15 in its x86_64 repository. Other build options and existing build-time checks are preserved.

<a id="installed-files"></a>

## Installed test files

| Installed file group | x86_64 ON paths | riscv64 ON paths | Purpose |
|---|---:|---:|---|
| Test program or descriptor | 1 | 1 | Independent test programs / installed test entries |

Helpers, data, descriptors and their executables are not counted as extra successful tests.

<details>
<summary>Both architectures: identical installed path lists — every installed file name</summary>

### Test program or descriptor (1)

```text
/usr/libexec/installed-tests/rtkit/rtkit-test
```

</details>

<a id="build"></a>
<a id="installation"></a>

## Build, installation and smoke commands

The exact commands and exit codes are retained below. OFF profiles verify the optional test payload is absent; ON profiles verify its complete file list, ownership and permissions.

<a id="x86_64-off"></a>

<details>
<summary>x86_64 / tests OFF — build, install and smoke commands</summary>

**Build:** PASS (native openRuyi container rpmbuild).

```sh
rpmbuild \
  -ba \
  --define \
  'autorelease 1%{?dist}' \
  --define \
  'autochangelog %{nil}' \
  --define \
  'dist .nor.it20261212off' \
  --define \
  'bcond_override_default_tests 0' \
  --define \
  '_topdir /tmp/rpmbuild' \
  --define \
  '_sourcedir /bundle/rtkit' \
  --define \
  '_smp_build_ncpus 2' \
  /bundle/rtkit/rtkit.spec
```

Exit: **0**.

### install

```sh
dnf \
  -y \
  --setopt=install_weak_deps=False \
  --setopt=localpkg_gpgcheck=False \
  --setopt=optional_metadata_types=filelists \
  --refresh \
  install \
  /bundle/rpms/rtkit-0.14-1.nor.it20261212off.x86_64.rpm \
  dbus-tools
```

Exit: **0**.

### smoke-0

```sh
/usr/bin/rtkitctl --version
```

Exit: **0**.

</details>

<a id="x86_64-on"></a>

<details>
<summary>x86_64 / tests ON — build, install and smoke commands</summary>

**Build:** PASS (native openRuyi container rpmbuild).

```sh
rpmbuild \
  -ba \
  --define \
  'autorelease 1%{?dist}' \
  --define \
  'autochangelog %{nil}' \
  --define \
  'dist .nor.it20261212on' \
  --define \
  'bcond_override_default_tests 1' \
  --define \
  '_topdir /tmp/rpmbuild' \
  --define \
  '_sourcedir /bundle/rtkit' \
  --define \
  '_smp_build_ncpus 2' \
  /bundle/rtkit/rtkit.spec
```

Exit: **0**.

### install

```sh
dnf \
  -y \
  --setopt=install_weak_deps=False \
  --setopt=localpkg_gpgcheck=False \
  --setopt=optional_metadata_types=filelists \
  --refresh \
  install \
  /bundle/rpms/rtkit-0.14-1.nor.it20261212on.x86_64.rpm \
  dbus-tools
```

Exit: **0**.

### smoke-0

```sh
/usr/bin/rtkitctl --version
```

Exit: **0**.

</details>

<a id="riscv64-off"></a>

<details>
<summary>riscv64 / tests OFF — build, install and smoke commands</summary>

**Build:** PASS (OBS).

OBS ran the submitted source on its architecture-matched worker; no synthetic manual invocation is substituted.

### install

```sh
dnf \
  -y \
  --setopt=install_weak_deps=False \
  --setopt=localpkg_gpgcheck=False \
  --setopt=optional_metadata_types=filelists \
  --refresh \
  install \
  /bundle/rpms/rtkit-0.14-3.1.nor.it20261201off.riscv64.rpm \
  dbus-tools
```

Exit: **0**.

### smoke-0

```sh
/usr/bin/rtkitctl --version
```

Exit: **0**.

</details>

<a id="riscv64-on"></a>

<details>
<summary>riscv64 / tests ON — build, install and smoke commands</summary>

**Build:** PASS (OBS).

OBS ran the submitted source on its architecture-matched worker; no synthetic manual invocation is substituted.

### install

```sh
dnf \
  -y \
  --setopt=install_weak_deps=False \
  --setopt=localpkg_gpgcheck=False \
  --setopt=optional_metadata_types=filelists \
  --refresh \
  install \
  /bundle/rpms/rtkit-0.14-3.1.nor.it20261201on.riscv64.rpm \
  dbus-tools
```

Exit: **0**.

### smoke-0

```sh
/usr/bin/rtkitctl --version
```

Exit: **0**.

</details>

<a id="test-results"></a>

## Installed-test commands and results

The complete command/result comparison remains below. **Individual command records, with all original output excerpts:** [x86_64: every command, argument and output](x86_64-commands-and-output.md) · [riscv64: every command, argument and output](riscv64-commands-and-output.md). These architecture logs include skipped and failed command/output records, attempted prerequisite-limited probes, and every unexecuted candidate command with its reason and explicit output status.

<details>
<summary>x86_64 — failure output and explicit output checks</summary>

### rtkit-test

```sh
/usr/libexec/installed-tests/rtkit/rtkit-test
```

PASS (exit 0). 

```text
Max realtime priority is: 20
Min nice level is: -15
Rttime limit is: 200000 ns
before:
	SCHED_RESET_ON_FORK: no
	SCHED_OTHER with nice level: 0
Successfully became high priority.
after high priority:
	SCHED_RESET_ON_FORK: yes
	SCHED_OTHER with nice level: -10
Successfully became realtime.
after realtime:
	SCHED_RR with priority 10
```

</details>

<details>
<summary>riscv64 — failure output and explicit output checks</summary>

### rtkit-test

```sh
/usr/libexec/installed-tests/rtkit/rtkit-test
```

PASS (exit 0). 

```text
Max realtime priority is: 20
Min nice level is: -15
Rttime limit is: 200000 ns
before:
	SCHED_RESET_ON_FORK: no
	SCHED_OTHER with nice level: 0
Successfully became high priority.
after high priority:
	SCHED_RESET_ON_FORK: yes
	SCHED_OTHER with nice level: -10
Successfully became realtime.
after realtime:
	SCHED_RR with priority 10
```

</details>

The columns below contain the **actual recorded commands and arguments**, including per-command environment overrides. Commands under **not executed** are candidates, not executed tests. Exit 0 means command completion; the separate upstream-skip labels are preserved.

### PASS — 1 named entries

| Installed test file / descriptor | Recorded command and parameters | x86_64 | riscv64 | Result explanation / key output |
|---|---|---|---|---|
| <code>/usr/libexec/installed-tests/rtkit/rtkit-test</code> | <code>/usr/libexec/installed-tests/rtkit/rtkit-test</code> | PASS (exit 0) | PASS (exit 0) | Completed successfully. |

<a id="scripts-and-files"></a>

## Saved scripts and logs

| Saved file | Contents |
|---|---|
| `harness.py` | Installs the RPMs, checks file ownership/presence, and runs smoke/tests. |
| `config.json` | Exact RPM identities/hashes, dependencies, payload expectations and fixtures. |
| `command.json` | Container invocation, image, mounts and permissions. |
| Installation / test logs | Command stdout/stderr and process exits. The archive guide maps numbered logs to named tests. |

The [optional script and log appendix](appendix.md) provides the actual saved files, complete output, ownership details and checksums. It is not needed to read the validation conclusions above.

<a id="source-and-artifacts"></a>

## Source binding

- Existing PR: [2101](https://github.com/openRuyi-Project/openRuyi/pull/2101).
- Checked PR head: `b9c1785805d4fbdcf828088584d350690d6f94a4`. Its package directory matches the tested inputs.
- Tested commit(s): `6aa0dc14de399866805b9841617a1cea6998689c`.

[All six package reports](../README.md).
