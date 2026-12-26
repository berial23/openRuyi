# rtkit 0.14 · x86_64

[Package](README.md) · [Scripts and logs](appendix.md) · [OBS](https://build.openruyi.cn/package/show/home:berial:installed-tests-20261126/rtkit)

Request a higher scheduling priority over a private D-Bus connection and verify the actual policy.

Test environment · openRuyi Creek container on a Fedora 44 VMware VM. OBS RPMs with openRuyi Base dependencies.

| Tests | Build | Install | Conditional files | Smoke | Installed tests |
|---|---|---|---|---|---|
| [OFF](#x86_64-off) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/x86_64/x86_64/rtkit/_log?nostream=1) | PASS | absent | PASS | No conditional tests |
| [ON](#x86_64-on) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/x86_64-tests-on/x86_64/rtkit/_log?nostream=1) | PASS | present | PASS | 1 entry (1 failed) |

Scheduling changes were denied in the x86_64 container. The test process returned zero despite reporting both denials.

<a id="x86_64-off"></a>

## Tests OFF

[Build log](evidence/x86_64-off-build.log.gz) · [Run archive](evidence/x86_64-off-run.tar.gz) · [install.log](evidence/x86_64-off-install.log.gz) · [container.log](evidence/x86_64-off-container.log.gz)


<details>
<summary>Installation, verification and smoke commands</summary>

**official-sources** · exit 0

```sh
dnf repolist
```

**install** · exit 0

```sh
dnf -y --repo=Base --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/rtkit-0.14-3.1.nor.it20261201off.x86_64.rpm dbus-tools
```

**installed-nevra** · exit 0

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' rtkit
```

**dependency-check** · exit 0

```sh
dnf check
```

**smoke-0** · exit 0

```sh
/usr/bin/rtkitctl --version
```

</details>

<a id="x86_64-on"></a>

## Tests ON

[Build log](evidence/x86_64-on-build.log.gz) · [Run archive](evidence/x86_64-on-run.tar.gz) · [install.log](evidence/x86_64-on-install.log.gz) · [container.log](evidence/x86_64-on-container.log.gz)

### Installed tests · ON

1 of 1 entry invoked. Only entry results were reported.

| Test item | Entry result | Cases | Case outcomes |
|---|---|---:|---|
| [<code>rtkit-test</code>](#on-1) | FAIL | — | — |

<a id="on-1"></a>

### 1. rtkit-test

**FAIL** · exit 0 · <code>test-0000.log</code>

```sh
/usr/libexec/installed-tests/rtkit/rtkit-test
```

The daemon could not raise priority. Exit 0 does not establish success.


<details>
<summary>Installation, verification and smoke commands</summary>

**official-sources** · exit 0

```sh
dnf repolist
```

**install** · exit 0

```sh
dnf -y --repo=Base --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/rtkit-0.14-3.1.nor.it20261201on.x86_64.rpm dbus-tools
```

**installed-nevra** · exit 0

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' rtkit
```

**dependency-check** · exit 0

```sh
dnf check
```

**rpm-verify** · exit 0

```sh
rpm -V rtkit
```

**smoke-0** · exit 0

```sh
/usr/bin/rtkitctl --version
```

</details>


<a id="command-1"></a>

[Earlier command references](https://github.com/berial23/openRuyi/blob/55c8171fdb8f3a6b4a1a2d717c1652b0764bf41f/rtkit/x86_64-commands-and-output.md). These historical records are excluded from the current counts.
