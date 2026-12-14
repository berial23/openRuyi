# Installation, file checks, smoke and fixture commands

[Profile overview](README.md) · [Installed test commands/results](tests.md) · [File inventory](files.md)

These commands were executed inside the isolated profile container. `/bundle` holds the staged matching RPMs or helpers; `/evidence` holds the captured output. Test program commands are listed separately under [test results](tests.md).

| Step | Command / parameters | Exit | Output |
|---|---|---:|---|
| [architecture](#step-1) | <code>rpm --eval &#x27;%{_arch}&#x27;</code> | 0 | <code>runtime/architecture.log</code> |
| [baseline-rpms](#step-2) | <code>rpm -qa --qf &#x27;%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}
&#x27;</code> | 0 | <code>runtime/baseline-rpms.log</code> |
| [install](#step-3) | <code>dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/rtkit-0.14-3.1.nor.it20261201on.riscv64.rpm dbus-tools</code> | 0 | <code>runtime/install.log</code> |
| [installed-nevra](#step-4) | <code>rpm -q --qf &#x27;%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
&#x27; rtkit</code> | 0 | <code>runtime/installed-nevra.log</code> |
| [dependency-check](#step-5) | <code>dnf check</code> | 0 | <code>runtime/dependency-check.log</code> |
| [installed-rpms](#step-6) | <code>rpm -qa --qf &#x27;%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}
&#x27;</code> | 0 | <code>runtime/installed-rpms.log</code> |
| [owners-000](#step-7) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/libexec/installed-tests/rtkit/rtkit-test</code> | 0 | <code>runtime/owners-000.log</code> |
| [rpm-verify](#step-8) | <code>rpm -V rtkit</code> | 0 | <code>runtime/rpm-verify.log</code> |
| [smoke-0](#step-9) | <code>/usr/bin/rtkitctl --version</code> | 0 | <code>runtime/smoke-0.log</code> |
| [inventory-owners-000](#step-10) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/libexec/installed-tests/rtkit/rtkit-test</code> | 0 | <code>runtime/inventory-owners-000.log</code> |
| [inventory-rpm-integrity](#step-11) | <code>rpm -V rtkit</code> | 0 | <code>runtime/inventory-rpm-integrity.log</code> |
| [private-system-bus](#step-12) | <code>sh -c &#x27;mkdir -p /run/dbus; dbus-daemon --system --fork --nopidfile&#x27;</code> | 0 | <code>runtime/private-system-bus.log</code> |
| [polkit-package-files](#step-13) | <code>rpm -ql polkit</code> | 0 | <code>runtime/polkit-package-files.log</code> |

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
  /bundle/rpms/rtkit-0.14-3.1.nor.it20261201on.riscv64.rpm \
  dbus-tools
```

Key output:

```text
Updating and loading repositories:
 openruyi Base                          100% |  16.4 MiB/s |  23.6 MiB |  00m01s
Repositories loaded.
Package                       Arch    Version                     Repository        Size
Upgrading:
 systemd-libs                 riscv64 0:262.2-29.2.or             Base           2.1 MiB
   replacing systemd-libs     riscv64 0:261.1-25.2.or             Base           2.0 MiB
Installing:
>>> Creating group 'polkitd' with GID 993.
>>> Creating user 'polkitd' (User for polkitd) with UID 993 and GID 993.
>>> 
[25/27] Installing polkit-0:126-8.1.or. 100% | 520.7 KiB/s | 457.7 KiB |  00m01s
>>> Running %pre scriptlet: rtkit-0:0.14-3.1.nor.it20261201on.riscv64
>>> Finished %pre scriptlet: rtkit-0:0.14-3.1.nor.it20261201on.riscv64
>>> Scriptlet output:
>>> Creating group 'rtkit' with GID 992.
>>> Creating user 'rtkit' (RealtimeKit) with UID 992 and GID 992.
[26/27] Installing rtkit-0:0.14-3.1.nor 100% |   1.2 MiB/s | 176.4 KiB |  00m00s
[27/27] Removing systemd-libs-0:261.1-2 100% |  19.0   B/s |  16.0   B |  00m01s
Warning: skipped OpenPGP checks for 1 package from repository: @commandline
Complete!
```

---

<a id="step-4"></a>

## installed-nevra

Exit: **0**. Execution UID: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' rtkit
```

Key output:

```text
rtkit-0.14-3.1.nor.it20261201on.riscv64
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
libcap-ng 0:0.8.5-4.26.or.riscv64
libpwquality 0:1.4.5-10.11.or.riscv64
openruyi-authselect-profiles 0:1.6.1-13.6.or.noarch
duktape 0:2.7.0-6.4.or.riscv64
update-alternatives 0:1.33-12.10.or.riscv64
dbus-tools 0:1.16.2-18.1.or.riscv64
dbus-common 0:1.16.2-18.1.or.noarch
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

## owners-000

Exit: **0**. Execution UID: 0.

```sh
rpm -qf --qf '%{NAME}
' /usr/libexec/installed-tests/rtkit/rtkit-test
```

Key output:

```text
rtkit
```

---

<a id="step-8"></a>

## rpm-verify

Exit: **0**. Execution UID: 0.

```sh
rpm -V rtkit
```

Key output:

```text

```

---

<a id="step-9"></a>

## smoke-0

Exit: **0**. Execution UID: 2000.

```sh
/usr/bin/rtkitctl --version
```

Key output:

```text
rtkitctl 0.14
```

---

<a id="step-10"></a>

## inventory-owners-000

Exit: **0**. Execution UID: 0.

```sh
rpm -qf --qf '%{NAME}
' /usr/libexec/installed-tests/rtkit/rtkit-test
```

Key output:

```text
rtkit
```

---

<a id="step-11"></a>

## inventory-rpm-integrity

Exit: **0**. Execution UID: 0.

```sh
rpm -V rtkit
```

Key output:

```text

```

---

<a id="step-12"></a>

## private-system-bus

Exit: **0**. Execution UID: 0.

```sh
sh -c 'mkdir -p /run/dbus; dbus-daemon --system --fork --nopidfile'
```

Key output:

```text

```

---

<a id="step-13"></a>

## polkit-package-files

Exit: **0**. Execution UID: 0.

```sh
rpm -ql polkit
```

Key output:

```text
/etc/polkit-1
/etc/polkit-1/actions
/etc/polkit-1/rules.d
/usr/bin/pkaction
/usr/bin/pkcheck
/usr/bin/pkexec
/usr/bin/pkttyagent
/usr/lib/.build-id
/usr/share/doc/polkit
/usr/share/doc/polkit/NEWS.md
/usr/share/doc/polkit/README.md
/usr/share/gettext/its/polkit.its
/usr/share/gettext/its/polkit.loc
/usr/share/licenses/polkit
/usr/share/licenses/polkit/COPYING
/usr/share/polkit-1
/usr/share/polkit-1/actions
/usr/share/polkit-1/actions/org.freedesktop.policykit.policy
/usr/share/polkit-1/policyconfig-1.dtd
/usr/share/polkit-1/rules.d
/usr/share/polkit-1/rules.d/50-default.rules
/var/lib/polkit
```

---

## Private fixture services

### private-polkit-daemon

```sh
/usr/lib/polkit-1/polkitd --no-debug
```
### private-rtkit-daemon

```sh
/usr/libexec/rtkit-daemon --no-chroot --stderr
```
