# Installation, file checks, smoke and fixture commands

[Profile overview](README.md) · [Installed test commands/results](tests.md) · [File inventory](files.md)

These commands were executed inside the isolated profile container. `/bundle` holds the staged matching RPMs or helpers; `/evidence` holds the captured output. Test program commands are listed separately under [test results](tests.md).

| Step | Command / parameters | Exit | Output |
|---|---|---:|---|
| [architecture](#step-1) | <code>rpm --eval &#x27;%{_arch}&#x27;</code> | 0 | <code>runtime/architecture.log</code> |
| [baseline-rpms](#step-2) | <code>rpm -qa --qf &#x27;%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}
&#x27;</code> | 0 | <code>runtime/baseline-rpms.log</code> |
| [install](#step-3) | <code>dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/dbus-1.16.6-1.nor.it20261211off.x86_64.rpm /bundle/rpms/dbus-common-1.16.6-1.nor.it … (full arguments below)</code> | 0 | <code>runtime/install.log</code> |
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
x86_64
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
gpg-pubkey 0:51101b1408f35f75be9c12807447da4c8d2e5d3a-6a5041a5.(none)
gpg-pubkey 0:0ecf7bb14ffa0e0f280c91833db57260939a6f60-6a59e7fe.(none)
publicsuffix-list 0:20260701-6.9.or.x86_64
openruyi-release 0:2-11.9.or.x86_64
setup 0:2.15-11.30.or.noarch
filesystem 0:3.18-16.18.or.x86_64
glibc 0:2.44+git20261107.c5c6fc6f449d-26.3.or.x86_64
zlib-ng-compat 0:2.3.3-10.57.or.x86_64
libarchive 0:3.8.9-9.4.or.x86_64
rpm 0:6.0.1-22.1.or.x86_64
rpm-config-openruyi 0:20251216-41.1.or.noarch
libsolv 0:0.7.37-10.29.or.x86_64
python3-libs 0:3.14.9-16.1.or.x86_64
nghttp2 0:1.69.0-8.75.or.x86_64
curl 0:8.23.0-14.1.or.x86_64
zchunk 0:1.5.3-5.62.or.x86_64
librepo 0:1.21.1-7.4.or.x86_64
libdnf5 0:5.4.2.0-13.1.or.x86_64
libdnf5-cli 0:5.4.2.0-13.1.or.x86_64
dnf5 0:5.4.2.0-13.1.or.x86_64
python3 0:3.14.9-16.1.or.x86_64
openruyi-repos 0:4-6.2.or.x86_64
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
  /bundle/rpms/dbus-1.16.6-1.nor.it20261211off.x86_64.rpm \
  /bundle/rpms/dbus-common-1.16.6-1.nor.it20261211off.noarch.rpm \
  /bundle/rpms/dbus-tools-1.16.6-1.nor.it20261211off.x86_64.rpm
```

Key output:

```text
Updating and loading repositories:
 openruyi Base                          100% |  14.3 KiB/s |   1.6 KiB |  00m00s
Repositories loaded.
Package                   Arch   Version                      Repository              Size
Upgrading:
 systemd-libs             x86_64 0:262.2-29.5.or              Base                 2.4 MiB
   replacing systemd-libs x86_64 0:262.2-29.1.or              openruyi-bootstrap   2.4 MiB
Installing:
>>> Creating group 'systemd-journal' with GID 997.
>>> Creating group 'systemd-coredump' with GID 996.
>>> Creating user 'systemd-coredump' (systemd Core Dumper) with UID 996 and GID 996.
>>> Creating group 'systemd-imds' with GID 995.
>>> Creating user 'systemd-imds' (systemd Instance Metadata) with UID 995 and GID 995.
>>> Creating group 'systemd-oom' with GID 994.
>>> Creating user 'systemd-oom' (systemd Userspace OOM Killer) with UID 994 and GID 994.
>>> 
[14/17] Installing dbus-tools-0:1.16.6- 100% |  10.1 MiB/s | 361.7 KiB |  00m00s
[15/17] Installing dbus-0:1.16.6-1.nor. 100% |  13.3 MiB/s | 626.4 KiB |  00m00s
[16/17] Installing dbus-common-0:1.16.6 100% | 444.8 KiB/s |  19.6 KiB |  00m00s
[17/17] Removing systemd-libs-0:262.2-2 100% |  39.0   B/s |  14.0   B |  00m00s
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
dbus-1.16.6-1.nor.it20261211off.x86_64
dbus-common-1.16.6-1.nor.it20261211off.noarch
dbus-tools-1.16.6-1.nor.it20261211off.x86_64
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
gpg-pubkey 0:51101b1408f35f75be9c12807447da4c8d2e5d3a-6a5041a5.(none)
gpg-pubkey 0:0ecf7bb14ffa0e0f280c91833db57260939a6f60-6a59e7fe.(none)
publicsuffix-list 0:20260701-6.9.or.x86_64
openruyi-release 0:2-11.9.or.x86_64
setup 0:2.15-11.30.or.noarch
filesystem 0:3.18-16.18.or.x86_64
glibc 0:2.44+git20261107.c5c6fc6f449d-26.3.or.x86_64
zlib-ng-compat 0:2.3.3-10.57.or.x86_64
systemd-libs 0:262.2-29.5.or.x86_64
systemd-shared 0:262.2-29.5.or.x86_64
libcap-ng 0:0.8.5-4.110.or.x86_64
systemd-sysusers 0:262.2-29.5.or.x86_64
mpfr 0:4.2.2-3.97.or.x86_64
gawk 0:5.4.0-7.71.or.x86_64
audit 0:4.2.1-9.2.or.x86_64
dbus-broker 0:37-7.2.or.x86_64
systemd-pam 0:262.2-29.5.or.x86_64
update-alternatives 0:1.33-12.17.or.x86_64
systemd 0:262.2-29.5.or.x86_64
dbus-tools 0:1.16.6-1.nor.it20261211off.x86_64
dbus 0:1.16.6-1.nor.it20261211off.x86_64
dbus-common 0:1.16.6-1.nor.it20261211off.noarch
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
method return time=1796963874.462432 sender=org.freedesktop.DBus -> destination=:1.0 serial=3 reply_serial=2
   array [
      string "org.freedesktop.DBus"
      string ":1.0"
   ]
```
