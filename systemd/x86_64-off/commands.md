# Installation, file checks, smoke and fixture commands

[Profile overview](README.md) · [Installed test commands/results](tests.md) · [File inventory](files.md)

These commands were executed inside the isolated profile container. `/bundle` holds the staged matching RPMs or helpers; `/evidence` holds the captured output. Test program commands are listed separately under [test results](tests.md).

| Step | Command / parameters | Exit | Output |
|---|---|---:|---|
| [architecture](#step-1) | <code>rpm --eval &#x27;%{_arch}&#x27;</code> | 0 | <code>runtime/architecture.log</code> |
| [baseline-rpms](#step-2) | <code>rpm -qa --qf &#x27;%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}
&#x27;</code> | 0 | <code>runtime/baseline-rpms.log</code> |
| [install](#step-3) | <code>dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/systemd-262.2-1.nor.it20261211off.x86_64.rpm /bundle/rpms/systemd-libs-262.2-1.nor. … (full arguments below)</code> | 0 | <code>runtime/install.log</code> |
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
  /bundle/rpms/systemd-262.2-1.nor.it20261211off.x86_64.rpm \
  /bundle/rpms/systemd-libs-262.2-1.nor.it20261211off.x86_64.rpm \
  /bundle/rpms/systemd-networkd-262.2-1.nor.it20261211off.x86_64.rpm \
  /bundle/rpms/systemd-pam-262.2-1.nor.it20261211off.x86_64.rpm \
  /bundle/rpms/systemd-resolved-262.2-1.nor.it20261211off.x86_64.rpm \
  /bundle/rpms/systemd-rpm-macros-262.2-1.nor.it20261211off.noarch.rpm \
  /bundle/rpms/systemd-shared-262.2-1.nor.it20261211off.x86_64.rpm \
  /bundle/rpms/systemd-sysusers-262.2-1.nor.it20261211off.x86_64.rpm \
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

Key output:

```text
Updating and loading repositories:
 openruyi Base                          100% |  14.0 KiB/s |   1.6 KiB |  00m00s
Repositories loaded.
Package "libarchive-3.8.9-9.4.or.x86_64" is already installed.

Package                       Arch   Version                     Repository              Size
Downgrading:
 systemd-libs                 x86_64 0:262.2-1.nor.it20261211off @commandline         2.4 MiB
[58/61] Removing systemd-libs-0:262.2-2 100% |   1.0 KiB/s |  14.0   B |  00m00s
[59/61] Removing libsmartcols-0:2.42.4- 100% | 400.0   B/s |   4.0   B |  00m00s
[60/61] Removing libcap-0:2.76-5.123.or 100% |   1.0 KiB/s |  14.0   B |  00m00s
[61/61] Removing libarchive-0:3.8.9-9.4 100% |  21.0   B/s |   9.0   B |  00m00s
>>> Running %triggerin scriptlet: systemd-0:262.2-1.nor.it20261211off.x86_64
>>> Finished %triggerin scriptlet: systemd-0:262.2-1.nor.it20261211off.x86_64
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
systemd-262.2-1.nor.it20261211off.x86_64
systemd-libs-262.2-1.nor.it20261211off.x86_64
systemd-networkd-262.2-1.nor.it20261211off.x86_64
systemd-pam-262.2-1.nor.it20261211off.x86_64
systemd-resolved-262.2-1.nor.it20261211off.x86_64
systemd-rpm-macros-262.2-1.nor.it20261211off.noarch
systemd-shared-262.2-1.nor.it20261211off.x86_64
systemd-sysusers-262.2-1.nor.it20261211off.x86_64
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
python-pygments 0:2.20.0-6.109.or.noarch
python-pluggy 0:1.6.0-4.116.or.noarch
python-packaging 0:25.0-5.4.or.noarch
python-iniconfig 0:2.3.0-5.110.or.noarch
libelf 0:0.196-18.40.or.x86_64
elfutils 0:0.196-18.40.or.x86_64
python-pytest 0:9.0.3-1.115.or.noarch
cryptsetup-libs 0:2.8.6-7.89.or.x86_64
systemd-networkd 0:262.2-1.nor.it20261211off.x86_64
systemd-resolved 0:262.2-1.nor.it20261211off.x86_64
kbd 0:2.9.0-8.20.or.x86_64
libcap-progs 0:2.78-9.1.or.x86_64
libarchive 0:3.8.9-9.5.or.x86_64
systemd-rpm-macros 0:262.2-1.nor.it20261211off.noarch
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
