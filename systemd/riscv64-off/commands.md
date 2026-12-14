# Installation, file checks, smoke and fixture commands

[Profile overview](README.md) · [Installed test commands/results](tests.md) · [File inventory](files.md)

These commands were executed inside the isolated profile container. `/bundle` holds the staged matching RPMs or helpers; `/evidence` holds the captured output. Test program commands are listed separately under [test results](tests.md).

| Step | Command / parameters | Exit | Output |
|---|---|---:|---|
| [architecture](#step-1) | <code>rpm --eval &#x27;%{_arch}&#x27;</code> | 0 | <code>runtime/architecture.log</code> |
| [baseline-rpms](#step-2) | <code>rpm -qa --qf &#x27;%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}
&#x27;</code> | 0 | <code>runtime/baseline-rpms.log</code> |
| [install](#step-3) | <code>dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/systemd-262.2-2.1.nor.it20261201off.riscv64.rpm /bundle/rpms/systemd-libs-262.2-2.1 … (full arguments below)</code> | 0 | <code>runtime/install.log</code> |
| [installed-nevra](#step-4) | <code>rpm -q --qf &#x27;%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
&#x27; systemd systemd-libs systemd-networkd systemd-pam systemd-resolved systemd-rpm-macros systemd-shared systemd-sysusers</code> | 0 | <code>runtime/installed-nevra.log</code> |
| [dependency-check](#step-5) | <code>dnf check</code> | 0 | <code>runtime/dependency-check.log</code> |
| [installed-rpms](#step-6) | <code>rpm -qa --qf &#x27;%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}
&#x27;</code> | 0 | <code>runtime/installed-rpms.log</code> |
| [smoke-0](#step-7) | <code>/usr/bin/systemctl --version</code> | 0 | <code>runtime/smoke-0.log</code> |
| [smoke-1](#step-8) | <code>/usr/bin/systemd-analyze --version</code> | 0 | <code>runtime/smoke-1.log</code> |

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

Key output:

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

---

<a id="step-4"></a>

## installed-nevra

Exit: **0**. Execution UID: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' systemd systemd-libs systemd-networkd systemd-pam systemd-resolved systemd-rpm-macros systemd-shared systemd-sysusers
```

Key output:

```text
systemd-262.2-2.1.nor.it20261201off.riscv64
systemd-libs-262.2-2.1.nor.it20261201off.riscv64
systemd-networkd-262.2-2.1.nor.it20261201off.riscv64
systemd-pam-262.2-2.1.nor.it20261201off.riscv64
systemd-resolved-262.2-2.1.nor.it20261201off.riscv64
systemd-rpm-macros-262.2-2.1.nor.it20261201off.noarch
systemd-shared-262.2-2.1.nor.it20261201off.riscv64
systemd-sysusers-262.2-2.1.nor.it20261201off.riscv64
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
util-linux 0:2.42.4-17.5.or.riscv64
systemd 0:262.2-2.1.nor.it20261201off.riscv64
kbd 0:2.9.0-8.11.or.riscv64
libarchive 0:3.8.9-9.5.or.riscv64
python3-libs 0:3.14.9-14.2.or.riscv64
authselect 0:1.6.1-13.6.or.riscv64
gzip 0:1.14-4.25.or.riscv64
cracklib 0:2.10.3-5.2.or.riscv64
libpwquality 0:1.4.5-10.11.or.riscv64
openruyi-authselect-profiles 0:1.6.1-13.6.or.noarch
liblastlog2 0:2.42.4-17.5.or.riscv64
update-alternatives 0:1.33-12.10.or.riscv64
dbus-tools 0:1.16.2-18.1.or.riscv64
dbus 0:1.16.2-18.1.or.riscv64
filesystem 0:3.18-16.10.or.riscv64
coreutils 0:9.11-13.10.or.riscv64
grep 0:3.12-3.21.or.riscv64
ca-certificates-mozilla 0:2.92-6.2.or.riscv64
```

---

<a id="step-7"></a>

## smoke-0

Exit: **0**. Execution UID: 2000.

```sh
/usr/bin/systemctl --version
```

Key output:

```text
systemd 262 (262.2)
+PAM +AUDIT -SELINUX -APPARMOR +IMA +IPE -SMACK +SECCOMP +GNUTLS +OPENSSL +ACL +BLKID +CURL +ELFUTILS -FIDO2 +IDN2 +KMOD +LIBCRYPTSETUP +LIBCRYPTSETUP_PLUGINS +LIBFDISK +PCRE2 +PWQUALITY +P11KIT -QRENCODE -TPM2 +BZIP2 +LZ4 +XZ +ZLIB +ZSTD -BPF_FRAMEWORK -BTF -XKBCOMMON +UTMP +LIBARCHIVE
```

---

<a id="step-8"></a>

## smoke-1

Exit: **0**. Execution UID: 2000.

```sh
/usr/bin/systemd-analyze --version
```

Key output:

```text
systemd 262 (262.2)
+PAM +AUDIT -SELINUX -APPARMOR +IMA +IPE -SMACK +SECCOMP +GNUTLS +OPENSSL +ACL +BLKID +CURL +ELFUTILS -FIDO2 +IDN2 +KMOD +LIBCRYPTSETUP +LIBCRYPTSETUP_PLUGINS +LIBFDISK +PCRE2 +PWQUALITY +P11KIT -QRENCODE -TPM2 +BZIP2 +LZ4 +XZ +ZLIB +ZSTD -BPF_FRAMEWORK -BTF -XKBCOMMON +UTMP +LIBARCHIVE
```
