# Installation, file checks, smoke and fixture commands

[Profile overview](README.md) · [Installed test commands/results](tests.md) · [File inventory](files.md)

These commands were executed inside the isolated profile container. `/bundle` holds the staged matching RPMs or helpers; `/evidence` holds the captured output. Test program commands are listed separately under [test results](tests.md).

| Step | Command / parameters | Exit | Output |
|---|---|---:|---|
| [architecture](#step-1) | <code>rpm --eval &#x27;%{_arch}&#x27;</code> | 0 | <code>runtime/architecture.log</code> |
| [baseline-rpms](#step-2) | <code>rpm -qa --qf &#x27;%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}
&#x27;</code> | 0 | <code>runtime/baseline-rpms.log</code> |
| [install](#step-3) | <code>dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/dbus-1.16.6-1.1.nor.it20261201off.riscv64.rpm /bundle/rpms/dbus-common-1.16.6-1.1.n … (full arguments below)</code> | 0 | <code>runtime/install.log</code> |
| [installed-nevra](#step-4) | <code>rpm -q --qf &#x27;%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
&#x27; dbus dbus-common dbus-tools</code> | 0 | <code>runtime/installed-nevra.log</code> |
| [dependency-check](#step-5) | <code>dnf check</code> | 0 | <code>runtime/dependency-check.log</code> |
| [installed-rpms](#step-6) | <code>rpm -qa --qf &#x27;%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}
&#x27;</code> | 0 | <code>runtime/installed-rpms.log</code> |
| [smoke-0](#step-7) | <code>/usr/bin/dbus-run-session -- /usr/bin/dbus-send --session --print-reply --dest=org.freedesktop.DBus /org/freedesktop/DBus org.freedesktop.DBus.ListNames</code> | 0 | <code>runtime/smoke-0.log</code> |

---

<a id="step-1"></a>

## architecture

Exit: **0**. Execution UID: 0.

```sh
rpm --eval '%{_arch}'
```

Key output:

```text
riscv64
```

---

<a id="step-2"></a>

## baseline-rpms

Exit: **0**. Execution UID: 0.

```sh
rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}
'
```

Key output:

```text
python-unversioned-command 0:3.14.9-14.2.or.noarch
gpgme 0:2.3.1-8.1.or.riscv64
openssl 0:4.1.0-22.1.or.riscv64
jitterentropy 0:3.6.3-3.31.or.riscv64
libgomp 0:16.2.0-16.3.or.riscv64
npth 0:1.8-5.2.or.riscv64
libarchive 0:3.8.9-9.4.or.riscv64
publicsuffix-list 0:20260701-6.9.or.riscv64
ncurses 0:6.5-9.5.or.riscv64
readline 0:8.3-5.6.or.riscv64
libxml2 0:2.14.5-8.14.or.riscv64
libselinux 0:3.10-8.14.or.riscv64
python3-libs 0:3.14.9-14.2.or.riscv64
filesystem 0:3.18-16.10.or.riscv64
coreutils 0:9.11-13.10.or.riscv64
grep 0:3.12-3.21.or.riscv64
ca-certificates 0:20251015-3.34.or.riscv64
ca-certificates-mozilla 0:2.92-6.2.or.riscv64
lua 0:5.4.8-6.12.or.riscv64
pinentry 0:1.3.2-5.10.or.riscv64
gdbm-libs 0:1.26-4.30.or.riscv64
libksba 0:1.8.1-6.2.or.riscv64
```

---

<a id="step-3"></a>

## install

Exit: **0**. Execution UID: 0.

```sh
dnf \
  -y \
  --setopt=install_weak_deps=False \
  --setopt=localpkg_gpgcheck=False \
  --setopt=optional_metadata_types=filelists \
  --refresh \
  install \
  /bundle/rpms/dbus-1.16.6-1.1.nor.it20261201off.riscv64.rpm \
  /bundle/rpms/dbus-common-1.16.6-1.1.nor.it20261201off.noarch.rpm \
  /bundle/rpms/dbus-tools-1.16.6-1.1.nor.it20261201off.riscv64.rpm
```

Key output:

```text
Updating and loading repositories:
 openruyi Base                          100% |  15.7 MiB/s |  25.0 MiB |  00m02s
Repositories loaded.
Package                   Arch    Version                        Repository        Size
Upgrading:
 systemd-libs             riscv64 0:262.2-29.2.or                Base           2.1 MiB
   replacing systemd-libs riscv64 0:261.1-25.2.or                Base           2.0 MiB
Installing:
[ 6/17] Installing systemd-sysusers-0:2 100% |   4.0 MiB/s |  65.5 KiB |  00m00s
[ 7/17] Installing mpfr-0:4.2.2-3.25.or 100% |  28.8 MiB/s | 501.0 KiB |  00m00s
[ 8/17] Installing gawk-0:5.4.0-7.9.or. 100% |  48.9 MiB/s |   3.0 MiB |  00m00s
[ 9/17] Installing audit-0:4.2.1-9.2.or 100% |  12.1 MiB/s | 941.4 KiB |  00m00s
[10/17] Installing dbus-broker-0:37-7.2 100% |  17.1 MiB/s | 209.6 KiB |  00m00s
[11/17] Installing systemd-pam-0:262.2- 100% |  69.0 MiB/s |   1.1 MiB |  00m00s
[12/17] Installing update-alternatives- 100% |   4.3 MiB/s |  57.9 KiB |  00m00s
[13/17] Installing systemd-0:262.2-29.2 100% |  13.9 MiB/s |  10.5 MiB |  00m01s
[14/17] Installing dbus-tools-0:1.16.6- 100% |  26.9 MiB/s | 385.6 KiB |  00m00s
[15/17] Installing dbus-0:1.16.6-1.1.no 100% |  16.1 MiB/s | 642.6 KiB |  00m00s
[16/17] Installing dbus-common-0:1.16.6 100% | 477.2 KiB/s |  19.6 KiB |  00m00s
[17/17] Removing systemd-libs-0:261.1-2 100% |  12.0   B/s |  16.0   B |  00m01s
Warning: skipped OpenPGP checks for 3 packages from repository: @commandline
Complete!
```

---

<a id="step-4"></a>

## installed-nevra

Exit: **0**. Execution UID: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' dbus dbus-common dbus-tools
```

Key output:

```text
dbus-1.16.6-1.1.nor.it20261201off.riscv64
dbus-common-1.16.6-1.1.nor.it20261201off.noarch
dbus-tools-1.16.6-1.1.nor.it20261201off.riscv64
```

---

<a id="step-5"></a>

## dependency-check

Exit: **0**. Execution UID: 0.

```sh
dnf check
```

Key output:

```text

```

---

<a id="step-6"></a>

## installed-rpms

Exit: **0**. Execution UID: 0.

```sh
rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}
'
```

Key output:

```text
python-unversioned-command 0:3.14.9-14.2.or.noarch
gpgme 0:2.3.1-8.1.or.riscv64
openssl 0:4.1.0-22.1.or.riscv64
jitterentropy 0:3.6.3-3.31.or.riscv64
systemd 0:262.2-29.2.or.riscv64
libgomp 0:16.2.0-16.3.or.riscv64
systemd-shared 0:262.2-29.2.or.riscv64
systemd-sysusers 0:262.2-29.2.or.riscv64
lz4 0:1.10.0-8.8.or.riscv64
ncurses 0:6.5-9.5.or.riscv64
readline 0:8.3-5.6.or.riscv64
libxml2 0:2.14.5-8.14.or.riscv64
libselinux 0:3.10-8.14.or.riscv64
python3-libs 0:3.14.9-14.2.or.riscv64
filesystem 0:3.18-16.10.or.riscv64
coreutils 0:9.11-13.10.or.riscv64
grep 0:3.12-3.21.or.riscv64
ca-certificates 0:20251015-3.34.or.riscv64
ca-certificates-mozilla 0:2.92-6.2.or.riscv64
lua 0:5.4.8-6.12.or.riscv64
pinentry 0:1.3.2-5.10.or.riscv64
gdbm-libs 0:1.26-4.30.or.riscv64
```

---

<a id="step-7"></a>

## smoke-0

Exit: **0**. Execution UID: 2000.

```sh
/usr/bin/dbus-run-session -- /usr/bin/dbus-send --session --print-reply --dest=org.freedesktop.DBus /org/freedesktop/DBus org.freedesktop.DBus.ListNames
```

Key output:

```text
method return time=1796963775.818456 sender=org.freedesktop.DBus -> destination=:1.0 serial=3 reply_serial=2
   array [
      string "org.freedesktop.DBus"
      string ":1.0"
   ]
```
