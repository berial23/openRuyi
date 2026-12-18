# ibus 1.5.35 — installation validation

Add `%bcond tests 0` to make upstream test installation optional for ibus 1.5.35, disabled by default. The macro controls `--enable-install-tests` / `--disable-install-tests`, conditional test dependencies and the installed-test file lists. Existing package layout and build-time check commands are preserved.

<a id="results"></a>

## Final results

| Architecture | Tests | Build | Install / file check / smoke | Installed test outcome |
|---|---|---|---|---|
| x86_64 | OFF | PASS (OBS) | PASS / PASS_ABSENT / PASS | Macro-controlled test payload absent, verified |
| x86_64 | ON | PASS (OBS) | PASS / PASS / PASS | 13 passed; 1 skipped by upstream; 1 manual interaction required; 1 passed with upstream skips |
| riscv64 | OFF | PASS (OBS) | PASS / PASS_ABSENT / PASS | Macro-controlled test payload absent, verified |
| riscv64 | ON | PASS (OBS) | PASS / PASS / PASS | 12 passed; 2 passed with upstream skips; 1 skipped by upstream; 1 manual interaction required |

<a id="findings"></a>

## Findings and limits

The XKB layout case is skipped because setxkbmap is unavailable. The desktop/autostart integration runner requires a real desktop session.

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
| data-or-configuration | 16 | 16 |
| descriptor | 14 | 14 |
| descriptor-program | 14 | 14 |
| helper | 3 | 3 |
| test-entry | 2 | 2 |

<details>
<summary>x86_64 — every installed test/support file name and role</summary>

```text
/etc/dconf/db/ibus.d/00-upstream-settings — data-or-configuration — owner ibus
/etc/dconf/profile/ibus — data-or-configuration — owner ibus
/usr/bin/ibus-desktop-testing-runner — test-entry — owner ibus
/usr/libexec/ibus-dconf — helper — owner ibus
/usr/libexec/ibus-desktop-testing-autostart — helper — owner ibus
/usr/libexec/ibus-desktop-testing-module — helper — owner ibus
/usr/libexec/installed-tests/ibus/ibus-bus — descriptor-program — owner ibus
/usr/libexec/installed-tests/ibus/ibus-compose — test-entry — owner ibus
/usr/libexec/installed-tests/ibus/ibus-compose-locales — descriptor-program — owner ibus
/usr/libexec/installed-tests/ibus/ibus-config — descriptor-program — owner ibus
/usr/libexec/installed-tests/ibus/ibus-configservice — descriptor-program — owner ibus
/usr/libexec/installed-tests/ibus/ibus-engine-switch — descriptor-program — owner ibus
/usr/libexec/installed-tests/ibus/ibus-factory — descriptor-program — owner ibus
/usr/libexec/installed-tests/ibus/ibus-inputcontext — descriptor-program — owner ibus
/usr/libexec/installed-tests/ibus/ibus-inputcontext-create — descriptor-program — owner ibus
/usr/libexec/installed-tests/ibus/ibus-keynames — descriptor-program — owner ibus
/usr/libexec/installed-tests/ibus/ibus-registry — descriptor-program — owner ibus
/usr/libexec/installed-tests/ibus/ibus-serializable — descriptor-program — owner ibus
/usr/libexec/installed-tests/ibus/ibus-share — descriptor-program — owner ibus
/usr/libexec/installed-tests/ibus/ibus-util — descriptor-program — owner ibus
/usr/libexec/installed-tests/ibus/xkb-latin-layouts — descriptor-program — owner ibus
/usr/share/GConf/gsettings/ibus.convert — data-or-configuration — owner ibus
/usr/share/glib-2.0/schemas/org.freedesktop.ibus.gschema.xml — data-or-configuration — owner ibus
/usr/share/ibus/component/dconf.xml — data-or-configuration — owner ibus
/usr/share/ibus/tests/100-ibus-ci.rules — data-or-configuration — owner ibus
/usr/share/ibus/tests/org.freedesktop.IBus.Desktop.Testing.desktop — data-or-configuration — owner ibus
/usr/share/installed-tests/ibus/ibus-bus.test — descriptor — owner ibus
/usr/share/installed-tests/ibus/ibus-compose-locales.test — descriptor — owner ibus
/usr/share/installed-tests/ibus/ibus-compose.basic — data-or-configuration — owner ibus
/usr/share/installed-tests/ibus/ibus-compose.basic2 — data-or-configuration — owner ibus
/usr/share/installed-tests/ibus/ibus-compose.emoji — data-or-configuration — owner ibus
/usr/share/installed-tests/ibus/ibus-compose.env — data-or-configuration — owner ibus
/usr/share/installed-tests/ibus/ibus-compose.usmin — data-or-configuration — owner ibus
/usr/share/installed-tests/ibus/ibus-compose.usmin2 — data-or-configuration — owner ibus
/usr/share/installed-tests/ibus/ibus-config.test — descriptor — owner ibus
/usr/share/installed-tests/ibus/ibus-configservice.test — descriptor — owner ibus
/usr/share/installed-tests/ibus/ibus-engine-switch.test — descriptor — owner ibus
/usr/share/installed-tests/ibus/ibus-factory.test — descriptor — owner ibus
/usr/share/installed-tests/ibus/ibus-inputcontext-create.test — descriptor — owner ibus
/usr/share/installed-tests/ibus/ibus-inputcontext.test — descriptor — owner ibus
/usr/share/installed-tests/ibus/ibus-keynames.test — descriptor — owner ibus
/usr/share/installed-tests/ibus/ibus-registry.test — descriptor — owner ibus
/usr/share/installed-tests/ibus/ibus-serializable.test — descriptor — owner ibus
/usr/share/installed-tests/ibus/ibus-share.test — descriptor — owner ibus
/usr/share/installed-tests/ibus/ibus-util.test — descriptor — owner ibus
/usr/share/installed-tests/ibus/libinput-test.yml — data-or-configuration — owner ibus
/usr/share/installed-tests/ibus/xkb-latin-layouts.test — descriptor — owner ibus
/usr/share/man/man5/00-upstream-settings.5.gz — data-or-configuration — owner ibus
/usr/share/man/man5/ibus.5.gz — data-or-configuration — owner ibus
```

</details>

<details>
<summary>riscv64 — every installed test/support file name and role</summary>

```text
/etc/dconf/db/ibus.d/00-upstream-settings — data-or-configuration — owner ibus
/etc/dconf/profile/ibus — data-or-configuration — owner ibus
/usr/bin/ibus-desktop-testing-runner — test-entry — owner ibus
/usr/libexec/ibus-dconf — helper — owner ibus
/usr/libexec/ibus-desktop-testing-autostart — helper — owner ibus
/usr/libexec/ibus-desktop-testing-module — helper — owner ibus
/usr/libexec/installed-tests/ibus/ibus-bus — descriptor-program — owner ibus
/usr/libexec/installed-tests/ibus/ibus-compose — test-entry — owner ibus
/usr/libexec/installed-tests/ibus/ibus-compose-locales — descriptor-program — owner ibus
/usr/libexec/installed-tests/ibus/ibus-config — descriptor-program — owner ibus
/usr/libexec/installed-tests/ibus/ibus-configservice — descriptor-program — owner ibus
/usr/libexec/installed-tests/ibus/ibus-engine-switch — descriptor-program — owner ibus
/usr/libexec/installed-tests/ibus/ibus-factory — descriptor-program — owner ibus
/usr/libexec/installed-tests/ibus/ibus-inputcontext — descriptor-program — owner ibus
/usr/libexec/installed-tests/ibus/ibus-inputcontext-create — descriptor-program — owner ibus
/usr/libexec/installed-tests/ibus/ibus-keynames — descriptor-program — owner ibus
/usr/libexec/installed-tests/ibus/ibus-registry — descriptor-program — owner ibus
/usr/libexec/installed-tests/ibus/ibus-serializable — descriptor-program — owner ibus
/usr/libexec/installed-tests/ibus/ibus-share — descriptor-program — owner ibus
/usr/libexec/installed-tests/ibus/ibus-util — descriptor-program — owner ibus
/usr/libexec/installed-tests/ibus/xkb-latin-layouts — descriptor-program — owner ibus
/usr/share/GConf/gsettings/ibus.convert — data-or-configuration — owner ibus
/usr/share/glib-2.0/schemas/org.freedesktop.ibus.gschema.xml — data-or-configuration — owner ibus
/usr/share/ibus/component/dconf.xml — data-or-configuration — owner ibus
/usr/share/ibus/tests/100-ibus-ci.rules — data-or-configuration — owner ibus
/usr/share/ibus/tests/org.freedesktop.IBus.Desktop.Testing.desktop — data-or-configuration — owner ibus
/usr/share/installed-tests/ibus/ibus-bus.test — descriptor — owner ibus
/usr/share/installed-tests/ibus/ibus-compose-locales.test — descriptor — owner ibus
/usr/share/installed-tests/ibus/ibus-compose.basic — data-or-configuration — owner ibus
/usr/share/installed-tests/ibus/ibus-compose.basic2 — data-or-configuration — owner ibus
/usr/share/installed-tests/ibus/ibus-compose.emoji — data-or-configuration — owner ibus
/usr/share/installed-tests/ibus/ibus-compose.env — data-or-configuration — owner ibus
/usr/share/installed-tests/ibus/ibus-compose.usmin — data-or-configuration — owner ibus
/usr/share/installed-tests/ibus/ibus-compose.usmin2 — data-or-configuration — owner ibus
/usr/share/installed-tests/ibus/ibus-config.test — descriptor — owner ibus
/usr/share/installed-tests/ibus/ibus-configservice.test — descriptor — owner ibus
/usr/share/installed-tests/ibus/ibus-engine-switch.test — descriptor — owner ibus
/usr/share/installed-tests/ibus/ibus-factory.test — descriptor — owner ibus
/usr/share/installed-tests/ibus/ibus-inputcontext-create.test — descriptor — owner ibus
/usr/share/installed-tests/ibus/ibus-inputcontext.test — descriptor — owner ibus
/usr/share/installed-tests/ibus/ibus-keynames.test — descriptor — owner ibus
/usr/share/installed-tests/ibus/ibus-registry.test — descriptor — owner ibus
/usr/share/installed-tests/ibus/ibus-serializable.test — descriptor — owner ibus
/usr/share/installed-tests/ibus/ibus-share.test — descriptor — owner ibus
/usr/share/installed-tests/ibus/ibus-util.test — descriptor — owner ibus
/usr/share/installed-tests/ibus/libinput-test.yml — data-or-configuration — owner ibus
/usr/share/installed-tests/ibus/xkb-latin-layouts.test — descriptor — owner ibus
/usr/share/man/man5/00-upstream-settings.5.gz — data-or-configuration — owner ibus
/usr/share/man/man5/ibus.5.gz — data-or-configuration — owner ibus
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
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/ibus-1.5.35-1.1.nor.it20261201off.x86_64.rpm xorg-server-xvfb which dbus-tools glibc-locale glibc-locale-base
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' ibus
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
ibus version
```

Exit: 0.

<a id="x86_64-on"></a>

### x86_64 tests ON

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/ibus-1.5.35-1.1.nor.it20261201on.x86_64.rpm /bundle/rpms/ibus-devel-1.5.35-1.1.nor.it20261201on.x86_64.rpm xorg-server-xvfb which dbus-tools glibc-locale glibc-locale-base
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' ibus ibus-devel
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
ibus version
```

Exit: 0.

<a id="riscv64-off"></a>

### riscv64 tests OFF

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/ibus-1.5.35-1.1.nor.it20261201off.riscv64.rpm xorg-server-xvfb which dbus-tools glibc-locale glibc-locale-base
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' ibus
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
ibus version
```

Exit: 0.

<a id="riscv64-on"></a>

### riscv64 tests ON

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/ibus-1.5.35-1.1.nor.it20261201on.riscv64.rpm /bundle/rpms/ibus-devel-1.5.35-1.1.nor.it20261201on.riscv64.rpm xorg-server-xvfb which dbus-tools glibc-locale glibc-locale-base
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' ibus ibus-devel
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
ibus version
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

```json
{
  "currentbase": "68cefa7f59840545a2415866c66c2ff55e86046d",
  "currenthead": "d25864e0d23b5de9f3cf5823a38ab8fa085750a5",
  "currenttree": "9526a8484e15a42f7ddf767c6cfb94e26dece942",
  "testedhead": "ac9a442e9e168d400eac299e397997a1acec9fb9",
  "testedtree": "9526a8484e15a42f7ddf767c6cfb94e26dece942",
  "spec_sha256": "7d77209948daef0d78b0f594bac4b2c2cbbfc7b440f378bf0fb0b95e19d586f5",
  "input_equivalent": true
}
```

