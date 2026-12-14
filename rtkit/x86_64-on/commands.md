# Installation, file checks, smoke and fixture commands

[Profile overview](README.md) · [Installed test commands/results](tests.md) · [File inventory](files.md)

These commands were executed inside the isolated profile container. `/bundle` holds the staged matching RPMs or helpers; `/evidence` holds the captured output. Test program commands are listed separately under [test results](tests.md).

| Step | Command / parameters | Exit | Output |
|---|---|---:|---|
| [architecture](#step-1) | <code>rpm --eval &#x27;%{_arch}&#x27;</code> | 0 | <code>runtime/architecture.log</code> |
| [baseline-rpms](#step-2) | <code>rpm -qa --qf &#x27;%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}
&#x27;</code> | 0 | <code>runtime/baseline-rpms.log</code> |
| [install](#step-3) | <code>dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/rtkit-0.14-1.nor.it20261212on.x86_64.rpm dbus-tools</code> | 0 | <code>runtime/install.log</code> |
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
  /bundle/rpms/rtkit-0.14-1.nor.it20261212on.x86_64.rpm \
  dbus-tools
```

Key output:

```text
Updating and loading repositories:
 openruyi Base                          100% |  15.7 KiB/s |   1.6 KiB |  00m00s
Repositories loaded.
Package                       Arch   Version                   Repository              Size
Upgrading:
 systemd-libs                 x86_64 0:262.2-29.5.or           Base                 2.4 MiB
   replacing systemd-libs     x86_64 0:262.2-29.1.or           openruyi-bootstrap   2.4 MiB
Installing:
>>> Creating group 'polkitd' with GID 993.
>>> Creating user 'polkitd' (User for polkitd) with UID 993 and GID 993.
>>> 
[25/27] Installing polkit-0:126-8.1.or. 100% |   6.1 MiB/s | 511.7 KiB |  00m00s
>>> Running %pre scriptlet: rtkit-0:0.14-1.nor.it20261212on.x86_64
>>> Finished %pre scriptlet: rtkit-0:0.14-1.nor.it20261212on.x86_64
>>> Scriptlet output:
>>> Creating group 'rtkit' with GID 992.
>>> Creating user 'rtkit' (RealtimeKit) with UID 992 and GID 992.
[26/27] Installing rtkit-0:0.14-1.nor.i 100% |   4.3 MiB/s | 165.6 KiB |  00m00s
[27/27] Removing systemd-libs-0:262.2-2 100% |  24.0   B/s |  14.0   B |  00m01s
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
rtkit-0.14-1.nor.it20261212on.x86_64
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
gawk 0:5.4.0-7.71.or.x86_64
audit 0:4.2.1-9.2.or.x86_64
dbus-broker 0:37-7.2.or.x86_64
authselect 0:1.6.1-13.11.or.x86_64
pam 0:1.7.1-11.88.or.x86_64
libpwquality 0:1.4.5-10.83.or.x86_64
openruyi-authselect-profiles 0:1.6.1-13.11.or.noarch
duktape 0:2.7.0-6.2.or.x86_64
update-alternatives 0:1.33-12.17.or.x86_64
dbus-tools 0:1.16.2-18.1.or.x86_64
systemd 0:262.2-29.5.or.x86_64
dbus 0:1.16.2-18.1.or.x86_64
dbus-common 0:1.16.2-18.1.or.noarch
polkit 0:126-8.1.or.x86_64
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
