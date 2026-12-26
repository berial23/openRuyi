# dbus 1.16.6 · riscv64

[Package](README.md) · [Scripts and logs](appendix.md) · [OBS](https://build.openruyi.cn/package/show/home:berial:installed-tests-20261126/dbus)

Check message delivery, service activation, bus policies and connection handling.

> **Rebased candidate · OBS revision 4.** These results cover the local candidate `07cf9328e2`. The PR still points to `2b99b031ea`. [Earlier report](https://github.com/berial23/openRuyi/blob/55c8171fdb8f3a6b4a1a2d717c1652b0764bf41f/dbus/README.md)

Test environment · openRuyi Creek container on a SpacemiT K3 Pico-ITX running openRuyi Creek. OBS RPMs with openRuyi Base dependencies.

| Tests | Build | Install | Conditional files | Smoke | Installed tests |
|---|---|---|---|---|---|
| [OFF](#riscv64-off) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/riscv64/riscv64/dbus/_log?nostream=1) | FAILED | — | — | NOT RUN |
| [ON](#riscv64-on) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/riscv64-tests-on/riscv64/dbus/_log?nostream=1) | FAILED | — | — | NOT RUN |

The RISC-V Base repository lacks the required dbus-broker-launch path.

<a id="riscv64-off"></a>

## Tests OFF

Build-time checks · ok 6, fail 0.

**install failed; see install.log**

[Build log](evidence/riscv64-off-build.log.gz) · [Run archive](evidence/riscv64-off-run.tar.gz) · [install.log](evidence/riscv64-off-install.log.gz) · [container.log](evidence/riscv64-off-container.log.gz)


<details>
<summary>Installation, verification and smoke commands</summary>

**official-sources** · exit 0

```sh
dnf repolist
```

**install** · exit 1

```sh
dnf -y --repo=Base --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/dbus-1.16.6-2.1.nor.it20261201off.riscv64.rpm /bundle/rpms/dbus-common-1.16.6-2.1.nor.it20261201off.noarch.rpm /bundle/rpms/dbus-tools-1.16.6-2.1.nor.it20261201off.riscv64.rpm
```

</details>

<a id="riscv64-on"></a>

## Tests ON

Build-time checks · ok 26, fail 0, skipped 2.

**install failed; see install.log**

[Build log](evidence/riscv64-on-build.log.gz) · [Run archive](evidence/riscv64-on-run.tar.gz) · [install.log](evidence/riscv64-on-install.log.gz) · [container.log](evidence/riscv64-on-container.log.gz)


<details>
<summary>Installation, verification and smoke commands</summary>

**official-sources** · exit 0

```sh
dnf repolist
```

**install** · exit 1

```sh
dnf -y --repo=Base --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/dbus-1.16.6-2.1.nor.it20261201on.riscv64.rpm /bundle/rpms/dbus-common-1.16.6-2.1.nor.it20261201on.noarch.rpm /bundle/rpms/dbus-tools-1.16.6-2.1.nor.it20261201on.riscv64.rpm
```

</details>


<a id="command-1"></a><a id="command-10"></a><a id="command-11"></a><a id="command-12"></a><a id="command-13"></a><a id="command-14"></a><a id="command-15"></a><a id="command-16"></a><a id="command-17"></a><a id="command-18"></a><a id="command-19"></a><a id="command-2"></a><a id="command-20"></a><a id="command-21"></a><a id="command-22"></a><a id="command-23"></a><a id="command-24"></a><a id="command-25"></a><a id="command-26"></a><a id="command-27"></a><a id="command-28"></a><a id="command-29"></a><a id="command-3"></a><a id="command-30"></a><a id="command-31"></a><a id="command-32"></a><a id="command-33"></a><a id="command-34"></a><a id="command-35"></a><a id="command-36"></a><a id="command-37"></a><a id="command-38"></a><a id="command-39"></a><a id="command-4"></a><a id="command-40"></a><a id="command-41"></a><a id="command-42"></a><a id="command-43"></a><a id="command-44"></a><a id="command-45"></a><a id="command-46"></a><a id="command-47"></a><a id="command-48"></a><a id="command-49"></a><a id="command-5"></a><a id="command-50"></a><a id="command-51"></a><a id="command-52"></a><a id="command-53"></a><a id="command-54"></a><a id="command-55"></a><a id="command-56"></a><a id="command-57"></a><a id="command-58"></a><a id="command-59"></a><a id="command-6"></a><a id="command-60"></a><a id="command-61"></a><a id="command-62"></a><a id="command-63"></a><a id="command-64"></a><a id="command-7"></a><a id="command-8"></a><a id="command-9"></a>

[Earlier command references](https://github.com/berial23/openRuyi/blob/55c8171fdb8f3a6b4a1a2d717c1652b0764bf41f/dbus/riscv64-commands-and-output.md). These historical records are excluded from the current counts.
