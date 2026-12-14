# Installation, file checks, smoke and fixture commands

[Profile overview](README.md) · [Installed test commands/results](tests.md) · [File inventory](files.md)

These commands were executed inside the isolated profile container. `/bundle` holds the staged matching RPMs or helpers; `/evidence` holds the captured output. Test program commands are listed separately under [test results](tests.md).

| Step | Command / parameters | Exit | Output |
|---|---|---:|---|
| [architecture](#step-1) | <code>rpm --eval &#x27;%{_arch}&#x27;</code> | 0 | <code>runtime/architecture.log</code> |
| [baseline-rpms](#step-2) | <code>rpm -qa --qf &#x27;%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}
&#x27;</code> | 0 | <code>runtime/baseline-rpms.log</code> |
| [install](#step-3) | <code>dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/systemd-262.2-2.1.nor.it20261201on.riscv64.rpm /bundle/rpms/systemd-libs-262.2-2.1. … (full arguments below)</code> | 0 | <code>runtime/install.log</code> |
| [installed-nevra](#step-4) | <code>rpm -q --qf &#x27;%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
&#x27; systemd systemd-libs systemd-networkd systemd-pam systemd-resolved systemd-rpm-macros systemd-shared systemd-sysusers systemd-udev</code> | 0 | <code>runtime/installed-nevra.log</code> |
| [dependency-check](#step-5) | <code>dnf check</code> | 0 | <code>runtime/dependency-check.log</code> |
| [installed-rpms](#step-6) | <code>rpm -qa --qf &#x27;%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}
&#x27;</code> | 0 | <code>runtime/installed-rpms.log</code> |
| [owners-000](#step-7) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/lib/systemd/tests/integration-tests/README.md /usr/lib/systemd/tests/integration-tests/TEST-01-BASIC/meson.build /usr/lib/systemd/tests/integration-tests/TEST-02-UNITTESTS/meson.build /usr/lib/systemd/ … (full arguments below)</code> | 0 | <code>runtime/owners-000.log</code> |
| [owners-001](#step-8) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-retry-fail.service /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TES … (full arguments below)</code> | 0 | <code>runtime/owners-001.log</code> |
| [owners-002](#step-9) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/lib/systemd/tests/integration-tests/TEST-80-NOTIFYACCESS/TEST-80-NOTIFYACCESS.units/notify-reload-well-behaved.service /usr/lib/systemd/tests/integration-tests/TEST-80-NOTIFYACCESS/TEST-80-NOTIFYACCESS … (full arguments below)</code> | 0 | <code>runtime/owners-002.log</code> |
| [owners-003](#step-10) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/lib/systemd/tests/mkosi/mkosi.extra/usr/lib/systemd/system/systemd-pcrfs@.service.d/exit-on-failure.conf /usr/lib/systemd/tests/mkosi/mkosi.extra/usr/lib/systemd/system/systemd-pcrphase-sysinit.service … (full arguments below)</code> | 0 | <code>runtime/owners-003.log</code> |
| [owners-004](#step-11) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/lib/systemd/tests/mkosi/mkosi.sync /usr/lib/systemd/tests/mkosi/mkosi.tools.conf/mkosi.conf /usr/lib/systemd/tests/mkosi/mkosi.tools.conf/mkosi.conf.d/arch.conf /usr/lib/systemd/tests/mkosi/mkosi.tools … (full arguments below)</code> | 0 | <code>runtime/owners-004.log</code> |
| [owners-005](#step-12) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-specifier-j-depends-wants.service /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-specifier-j-wants.servic … (full arguments below)</code> | 0 | <code>runtime/owners-005.log</code> |
| [owners-006](#step-13) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/lib/systemd/tests/testdata/test-engine/e.service /usr/lib/systemd/tests/testdata/test-engine/f.service /usr/lib/systemd/tests/testdata/test-engine/g.service /usr/lib/systemd/tests/testdata/test-engine/ … (full arguments below)</code> | 0 | <code>runtime/owners-006.log</code> |
| [owners-007](#step-14) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/lib/systemd/tests/testdata/test-execute/exec-privatetmp-disconnected-defaultdependencies-no.service /usr/lib/systemd/tests/testdata/test-execute/exec-privatetmp-disconnected-nodefaultdeps-nor-sandboxin … (full arguments below)</code> | 0 | <code>runtime/owners-007.log</code> |
| [owners-008](#step-15) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/lib/systemd/tests/testdata/test-fstab-generator/test-08-implicit-nfs.input /usr/lib/systemd/tests/testdata/test-fstab-generator/test-09-cifs.expected/initrd-usr-fs.target.requires/sysroot.mount /usr/li … (full arguments below)</code> | 0 | <code>runtime/owners-008.log</code> |
| [owners-009](#step-16) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/local-fs.target.requires/mnt-before.mount /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expec … (full arguments below)</code> | 0 | <code>runtime/owners-009.log</code> |
| [owners-010](#step-17) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/lib/systemd/tests/testdata/test-journals/no-rtc/system.journal.zst &#x27;/usr/lib/systemd/tests/testdata/test-journals/no-rtc/system@0005ebbfd42fc981-39a8842ec948769a.journal~.zst&#x27; &#x27;/usr/lib/systemd/tests/t … (full arguments below)</code> | 0 | <code>runtime/owners-010.log</code> |
| [owners-011](#step-18) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/lib/systemd/tests/testdata/test-network/conf/25-agent-client-peer.network /usr/lib/systemd/tests/testdata/test-network/conf/25-agent-client.network /usr/lib/systemd/tests/testdata/test-network/conf/25- … (full arguments below)</code> | 0 | <code>runtime/owners-011.log</code> |
| [owners-012](#step-19) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/lib/systemd/tests/testdata/test-network/conf/25-gateway-next-static.network /usr/lib/systemd/tests/testdata/test-network/conf/25-gateway-static.network /usr/lib/systemd/tests/testdata/test-network/conf … (full arguments below)</code> | 0 | <code>runtime/owners-012.log</code> |
| [owners-013](#step-20) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-gred.network /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-hhf.network /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-htb- … (full arguments below)</code> | 0 | <code>runtime/owners-013.log</code> |
| [owners-014](#step-21) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/lib/systemd/tests/testdata/test-network/conf/25-vxlan-independent.netdev /usr/lib/systemd/tests/testdata/test-network/conf/25-vxlan-ipv6.netdev /usr/lib/systemd/tests/testdata/test-network/conf/25-vxla … (full arguments below)</code> | 0 | <code>runtime/owners-014.log</code> |
| [owners-015](#step-22) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/lib/systemd/tests/testdata/test-resolve/sw1a1aa-sw1a2aa-sw1a2ab-sw1a2ac.find.me.uk.pkts /usr/lib/systemd/tests/testdata/test-resolve/teamits.com.pkts &#x27;/usr/lib/systemd/tests/testdata/test-resolve/vdwaa … (full arguments below)</code> | 0 | <code>runtime/owners-015.log</code> |
| [owners-016](#step-23) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.fss.sh /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.invocation.sh /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.journal-append.sh /usr/ … (full arguments below)</code> | 0 | <code>runtime/owners-016.log</code> |
| [owners-017](#step-24) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.IMPORT.sh /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.SYSTEMD_ALIAS.sh /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.SYSTEMD_WANTS-escape.sh /u … (full arguments below)</code> | 0 | <code>runtime/owners-017.log</code> |
| [owners-018](#step-25) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/lib/systemd/tests/testdata/units/TEST-30-ONCLOCKCHANGE.service /usr/lib/systemd/tests/testdata/units/TEST-30-ONCLOCKCHANGE.sh /usr/lib/systemd/tests/testdata/units/TEST-31-DEVICE-ENUMERATION.service /u … (full arguments below)</code> | 0 | <code>runtime/owners-018.log</code> |
| [owners-019](#step-26) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.delta.sh /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.detect-virt.sh /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.escape.sh /usr … (full arguments below)</code> | 0 | <code>runtime/owners-019.log</code> |
| [owners-020](#step-27) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/lib/systemd/tests/testdata/units/TEST-90-RESTRICT-FSACCESS.config.sh /usr/lib/systemd/tests/testdata/units/TEST-90-RESTRICT-FSACCESS.dm-verity-keyring.sh /usr/lib/systemd/tests/testdata/units/TEST-90-R … (full arguments below)</code> | 0 | <code>runtime/owners-020.log</code> |
| [owners-021](#step-28) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/lib/systemd/tests/unit-tests/test-bus-watch-bind /usr/lib/systemd/tests/unit-tests/test-busctl-introspect /usr/lib/systemd/tests/unit-tests/test-calendarspec /usr/lib/systemd/tests/unit-tests/test-capa … (full arguments below)</code> | 0 | <code>runtime/owners-021.log</code> |
| [owners-022](#step-29) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/lib/systemd/tests/unit-tests/test-gpt /usr/lib/systemd/tests/unit-tests/test-group-record-nss /usr/lib/systemd/tests/unit-tests/test-gunicode /usr/lib/systemd/tests/unit-tests/test-hash-funcs /usr/lib/ … (full arguments below)</code> | 0 | <code>runtime/owners-022.log</code> |
| [owners-023](#step-30) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/lib/systemd/tests/unit-tests/test-nss-hosts /usr/lib/systemd/tests/unit-tests/test-nss-users /usr/lib/systemd/tests/unit-tests/test-nulstr-util /usr/lib/systemd/tests/unit-tests/test-oci-util /usr/lib/ … (full arguments below)</code> | 0 | <code>runtime/owners-023.log</code> |
| [owners-024](#step-31) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/lib/systemd/tests/unit-tests/test-udev-rules /usr/lib/systemd/tests/unit-tests/test-udev-spawn /usr/lib/systemd/tests/unit-tests/test-udev-util /usr/lib/systemd/tests/unit-tests/test-udev.py /usr/lib/s … (full arguments below)</code> | 0 | <code>runtime/owners-024.log</code> |
| [rpm-verify](#step-32) | <code>rpm -V systemd systemd-libs systemd-networkd systemd-pam systemd-resolved systemd-rpm-macros systemd-shared systemd-sysusers systemd-udev</code> | 3 | <code>runtime/rpm-verify.log</code> |
| [smoke-0](#step-33) | <code>/usr/bin/systemctl --version</code> | 0 | <code>runtime/smoke-0.log</code> |
| [smoke-1](#step-34) | <code>/usr/bin/systemd-analyze --version</code> | 0 | <code>runtime/smoke-1.log</code> |
| [inventory-owners-000](#step-35) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/lib/systemd/tests/integration-tests/README.md /usr/lib/systemd/tests/integration-tests/TEST-01-BASIC/meson.build /usr/lib/systemd/tests/integration-tests/TEST-02-UNITTESTS/meson.build /usr/lib/systemd/ … (full arguments below)</code> | 0 | <code>runtime/inventory-owners-000.log</code> |
| [inventory-owners-001](#step-36) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-retry-fail.service /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TES … (full arguments below)</code> | 0 | <code>runtime/inventory-owners-001.log</code> |
| [inventory-owners-002](#step-37) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/lib/systemd/tests/integration-tests/TEST-80-NOTIFYACCESS/TEST-80-NOTIFYACCESS.units/notify-reload-well-behaved.service /usr/lib/systemd/tests/integration-tests/TEST-80-NOTIFYACCESS/TEST-80-NOTIFYACCESS … (full arguments below)</code> | 0 | <code>runtime/inventory-owners-002.log</code> |
| [inventory-owners-003](#step-38) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/lib/systemd/tests/mkosi/mkosi.extra/usr/lib/systemd/system/systemd-pcrfs@.service.d/exit-on-failure.conf /usr/lib/systemd/tests/mkosi/mkosi.extra/usr/lib/systemd/system/systemd-pcrphase-sysinit.service … (full arguments below)</code> | 0 | <code>runtime/inventory-owners-003.log</code> |
| [inventory-owners-004](#step-39) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/lib/systemd/tests/mkosi/mkosi.sync /usr/lib/systemd/tests/mkosi/mkosi.tools.conf/mkosi.conf /usr/lib/systemd/tests/mkosi/mkosi.tools.conf/mkosi.conf.d/arch.conf /usr/lib/systemd/tests/mkosi/mkosi.tools … (full arguments below)</code> | 0 | <code>runtime/inventory-owners-004.log</code> |
| [inventory-owners-005](#step-40) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-specifier-j-depends-wants.service /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-specifier-j-wants.servic … (full arguments below)</code> | 0 | <code>runtime/inventory-owners-005.log</code> |
| [inventory-owners-006](#step-41) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/lib/systemd/tests/testdata/test-engine/e.service /usr/lib/systemd/tests/testdata/test-engine/f.service /usr/lib/systemd/tests/testdata/test-engine/g.service /usr/lib/systemd/tests/testdata/test-engine/ … (full arguments below)</code> | 0 | <code>runtime/inventory-owners-006.log</code> |
| [inventory-owners-007](#step-42) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/lib/systemd/tests/testdata/test-execute/exec-privatetmp-disconnected-defaultdependencies-no.service /usr/lib/systemd/tests/testdata/test-execute/exec-privatetmp-disconnected-nodefaultdeps-nor-sandboxin … (full arguments below)</code> | 0 | <code>runtime/inventory-owners-007.log</code> |
| [inventory-owners-008](#step-43) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/lib/systemd/tests/testdata/test-fstab-generator/test-08-implicit-nfs.input /usr/lib/systemd/tests/testdata/test-fstab-generator/test-09-cifs.expected/initrd-usr-fs.target.requires/sysroot.mount /usr/li … (full arguments below)</code> | 0 | <code>runtime/inventory-owners-008.log</code> |
| [inventory-owners-009](#step-44) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/local-fs.target.requires/mnt-before.mount /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expec … (full arguments below)</code> | 0 | <code>runtime/inventory-owners-009.log</code> |
| [inventory-owners-010](#step-45) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/lib/systemd/tests/testdata/test-journals/no-rtc/system.journal.zst &#x27;/usr/lib/systemd/tests/testdata/test-journals/no-rtc/system@0005ebbfd42fc981-39a8842ec948769a.journal~.zst&#x27; &#x27;/usr/lib/systemd/tests/t … (full arguments below)</code> | 0 | <code>runtime/inventory-owners-010.log</code> |
| [inventory-owners-011](#step-46) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/lib/systemd/tests/testdata/test-network/conf/25-agent-client-peer.network /usr/lib/systemd/tests/testdata/test-network/conf/25-agent-client.network /usr/lib/systemd/tests/testdata/test-network/conf/25- … (full arguments below)</code> | 0 | <code>runtime/inventory-owners-011.log</code> |
| [inventory-owners-012](#step-47) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/lib/systemd/tests/testdata/test-network/conf/25-gateway-next-static.network /usr/lib/systemd/tests/testdata/test-network/conf/25-gateway-static.network /usr/lib/systemd/tests/testdata/test-network/conf … (full arguments below)</code> | 0 | <code>runtime/inventory-owners-012.log</code> |
| [inventory-owners-013](#step-48) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-gred.network /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-hhf.network /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-htb- … (full arguments below)</code> | 0 | <code>runtime/inventory-owners-013.log</code> |
| [inventory-owners-014](#step-49) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/lib/systemd/tests/testdata/test-network/conf/25-vxlan-independent.netdev /usr/lib/systemd/tests/testdata/test-network/conf/25-vxlan-ipv6.netdev /usr/lib/systemd/tests/testdata/test-network/conf/25-vxla … (full arguments below)</code> | 0 | <code>runtime/inventory-owners-014.log</code> |
| [inventory-owners-015](#step-50) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/lib/systemd/tests/testdata/test-resolve/sw1a1aa-sw1a2aa-sw1a2ab-sw1a2ac.find.me.uk.pkts /usr/lib/systemd/tests/testdata/test-resolve/teamits.com.pkts &#x27;/usr/lib/systemd/tests/testdata/test-resolve/vdwaa … (full arguments below)</code> | 0 | <code>runtime/inventory-owners-015.log</code> |
| [inventory-owners-016](#step-51) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.fss.sh /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.invocation.sh /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.journal-append.sh /usr/ … (full arguments below)</code> | 0 | <code>runtime/inventory-owners-016.log</code> |
| [inventory-owners-017](#step-52) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.IMPORT.sh /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.SYSTEMD_ALIAS.sh /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.SYSTEMD_WANTS-escape.sh /u … (full arguments below)</code> | 0 | <code>runtime/inventory-owners-017.log</code> |
| [inventory-owners-018](#step-53) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/lib/systemd/tests/testdata/units/TEST-30-ONCLOCKCHANGE.service /usr/lib/systemd/tests/testdata/units/TEST-30-ONCLOCKCHANGE.sh /usr/lib/systemd/tests/testdata/units/TEST-31-DEVICE-ENUMERATION.service /u … (full arguments below)</code> | 0 | <code>runtime/inventory-owners-018.log</code> |
| [inventory-owners-019](#step-54) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.delta.sh /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.detect-virt.sh /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.escape.sh /usr … (full arguments below)</code> | 0 | <code>runtime/inventory-owners-019.log</code> |
| [inventory-owners-020](#step-55) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/lib/systemd/tests/testdata/units/TEST-90-RESTRICT-FSACCESS.config.sh /usr/lib/systemd/tests/testdata/units/TEST-90-RESTRICT-FSACCESS.dm-verity-keyring.sh /usr/lib/systemd/tests/testdata/units/TEST-90-R … (full arguments below)</code> | 0 | <code>runtime/inventory-owners-020.log</code> |
| [inventory-owners-021](#step-56) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/lib/systemd/tests/unit-tests/test-bus-watch-bind /usr/lib/systemd/tests/unit-tests/test-busctl-introspect /usr/lib/systemd/tests/unit-tests/test-calendarspec /usr/lib/systemd/tests/unit-tests/test-capa … (full arguments below)</code> | 0 | <code>runtime/inventory-owners-021.log</code> |
| [inventory-owners-022](#step-57) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/lib/systemd/tests/unit-tests/test-gpt /usr/lib/systemd/tests/unit-tests/test-group-record-nss /usr/lib/systemd/tests/unit-tests/test-gunicode /usr/lib/systemd/tests/unit-tests/test-hash-funcs /usr/lib/ … (full arguments below)</code> | 0 | <code>runtime/inventory-owners-022.log</code> |
| [inventory-owners-023](#step-58) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/lib/systemd/tests/unit-tests/test-nss-hosts /usr/lib/systemd/tests/unit-tests/test-nss-users /usr/lib/systemd/tests/unit-tests/test-nulstr-util /usr/lib/systemd/tests/unit-tests/test-oci-util /usr/lib/ … (full arguments below)</code> | 0 | <code>runtime/inventory-owners-023.log</code> |
| [inventory-owners-024](#step-59) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/lib/systemd/tests/unit-tests/test-udev-rules /usr/lib/systemd/tests/unit-tests/test-udev-spawn /usr/lib/systemd/tests/unit-tests/test-udev-util /usr/lib/systemd/tests/unit-tests/test-udev.py /usr/lib/s … (full arguments below)</code> | 0 | <code>runtime/inventory-owners-024.log</code> |
| [inventory-rpm-integrity](#step-60) | <code>rpm -V systemd systemd-libs systemd-networkd systemd-pam systemd-resolved systemd-rpm-macros systemd-shared systemd-sysusers systemd-udev</code> | 3 | <code>runtime/inventory-rpm-integrity.log</code> |
| [fixture-journal-generator](#step-61) | <code>/usr/lib/systemd/tests/unit-tests/test-journal keep</code> | 0 | <code>runtime/fixture-journal-generator.log</code> |
| [fixture-journal-verify-000](#step-62) | <code>journalctl --file=/var/tmp/journal-2iEDMO/test.journal --verify</code> | 0 | <code>runtime/fixture-journal-verify-000.log</code> |
| [fixture-journal-verify-000](#step-63) | <code>journalctl --file=/var/tmp/journal-2YDZfJ/test.journal --verify</code> | 0 | <code>runtime/complete-fixtures/fixture-journal-verify-000.log</code> |
| [install](#step-64) | <code>dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/systemd-262.2-2.1.nor.it20261201on.riscv64.rpm /bundle/rpms/systemd-libs-262.2-2.1. … (full arguments below)</code> | 0 | <code>runtime/test-prerequisites/install.log</code> |
| [fixture-journal-verify-000](#step-65) | <code>journalctl --file=/var/tmp/journal-213vAy/test.journal --verify</code> | 1 | <code>runtime/test-prerequisites/fixture-journal-verify-000.log</code> |
| [fixture-journal-verify-001](#step-66) | <code>journalctl --file=/var/tmp/journal-21K19A/test.journal --verify</code> | 1 | <code>runtime/test-prerequisites/fixture-journal-verify-001.log</code> |
| [fixture-journal-verify-002](#step-67) | <code>journalctl --file=/var/tmp/journal-2d8533/test.journal --verify</code> | 0 | <code>runtime/test-prerequisites/fixture-journal-verify-002.log</code> |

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
  /bundle/rpms/systemd-262.2-2.1.nor.it20261201on.riscv64.rpm \
  /bundle/rpms/systemd-libs-262.2-2.1.nor.it20261201on.riscv64.rpm \
  /bundle/rpms/systemd-networkd-262.2-2.1.nor.it20261201on.riscv64.rpm \
  /bundle/rpms/systemd-pam-262.2-2.1.nor.it20261201on.riscv64.rpm \
  /bundle/rpms/systemd-resolved-262.2-2.1.nor.it20261201on.riscv64.rpm \
  /bundle/rpms/systemd-rpm-macros-262.2-2.1.nor.it20261201on.noarch.rpm \
  /bundle/rpms/systemd-shared-262.2-2.1.nor.it20261201on.riscv64.rpm \
  /bundle/rpms/systemd-sysusers-262.2-2.1.nor.it20261201on.riscv64.rpm \
  /bundle/rpms/systemd-udev-262.2-2.1.nor.it20261201on.riscv64.rpm \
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
 openruyi Base                          100% |  16.6 MiB/s |  23.7 MiB |  00m01s
Repositories loaded.
Package "libarchive-3.8.9-9.4.or.riscv64" is already installed.

Package                       Arch    Version                      Repository        Size
Upgrading:
 libarchive                   riscv64 0:3.8.9-9.5.or               Base         845.7 KiB
[50/53] Removing libuuid-0:2.42.4-17.2. 100% | 352.0   B/s |   6.0   B |  00m00s
[51/53] Removing systemd-libs-0:261.1-2 100% | 842.0   B/s |  16.0   B |  00m00s
[52/53] Removing libsmartcols-0:2.42.4- 100% | 200.0   B/s |   4.0   B |  00m00s
[53/53] Removing libarchive-0:3.8.9-9.4 100% |   2.0   B/s |   9.0   B |  00m04s
>>> Running %triggerin scriptlet: systemd-0:262.2-2.1.nor.it20261201on.riscv64
>>> Finished %triggerin scriptlet: systemd-0:262.2-2.1.nor.it20261201on.riscv64
>>> Scriptlet output:
>>> Creating group 'systemd-network' with GID 993.
>>> Creating user 'systemd-network' (systemd Network Management) with UID 993 and GID 993.
>>> Creating group 'systemd-resolve' with GID 992.
>>> Creating user 'systemd-resolve' (systemd Resolver) with UID 992 and GID 992.
>>> 
Warning: skipped OpenPGP checks for 9 packages from repository: @commandline
Complete!
```

---

<a id="step-4"></a>

## installed-nevra

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -q \
  --qf \
  '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' \
  systemd \
  systemd-libs \
  systemd-networkd \
  systemd-pam \
  systemd-resolved \
  systemd-rpm-macros \
  systemd-shared \
  systemd-sysusers \
  systemd-udev
```

Key output:

```text
systemd-262.2-2.1.nor.it20261201on.riscv64
systemd-libs-262.2-2.1.nor.it20261201on.riscv64
systemd-networkd-262.2-2.1.nor.it20261201on.riscv64
systemd-pam-262.2-2.1.nor.it20261201on.riscv64
systemd-resolved-262.2-2.1.nor.it20261201on.riscv64
systemd-rpm-macros-262.2-2.1.nor.it20261201on.noarch
systemd-shared-262.2-2.1.nor.it20261201on.riscv64
systemd-sysusers-262.2-2.1.nor.it20261201on.riscv64
systemd-udev-262.2-2.1.nor.it20261201on.riscv64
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
kbd 0:2.9.0-8.11.or.riscv64
systemd 0:262.2-2.1.nor.it20261201on.riscv64
systemd-udev 0:262.2-2.1.nor.it20261201on.riscv64
dbus 0:1.16.2-18.1.or.riscv64
libxml2 0:2.14.5-8.14.or.riscv64
libselinux 0:3.10-8.14.or.riscv64
python3-libs 0:3.14.9-14.2.or.riscv64
authselect 0:1.6.1-13.6.or.riscv64
cracklib 0:2.10.3-5.2.or.riscv64
libpwquality 0:1.4.5-10.11.or.riscv64
openruyi-authselect-profiles 0:1.6.1-13.6.or.noarch
pam 0:1.7.1-11.12.or.riscv64
filesystem 0:3.18-16.10.or.riscv64
coreutils 0:9.11-13.10.or.riscv64
grep 0:3.12-3.21.or.riscv64
ca-certificates 0:20251015-3.34.or.riscv64
ca-certificates-mozilla 0:2.92-6.2.or.riscv64
util-linux 0:2.42.4-17.5.or.riscv64
```

---

<a id="step-7"></a>

## owners-000

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/lib/systemd/tests/integration-tests/README.md \
  /usr/lib/systemd/tests/integration-tests/TEST-01-BASIC/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-02-UNITTESTS/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-03-JOBS/TEST-03-JOBS.units/always-activating.service \
  /usr/lib/systemd/tests/integration-tests/TEST-03-JOBS/TEST-03-JOBS.units/always-activating.socket \
  /usr/lib/systemd/tests/integration-tests/TEST-03-JOBS/TEST-03-JOBS.units/counter.service \
  /usr/lib/systemd/tests/integration-tests/TEST-03-JOBS/TEST-03-JOBS.units/counter.sh \
  /usr/lib/systemd/tests/integration-tests/TEST-03-JOBS/TEST-03-JOBS.units/fails-on-restart-restartdirect.service \
  /usr/lib/systemd/tests/integration-tests/TEST-03-JOBS/TEST-03-JOBS.units/fails-on-restart-restartdirect.target \
  /usr/lib/systemd/tests/integration-tests/TEST-03-JOBS/TEST-03-JOBS.units/fails-on-restart.service \
  /usr/lib/systemd/tests/integration-tests/TEST-03-JOBS/TEST-03-JOBS.units/fails-on-restart.target \
  /usr/lib/systemd/tests/integration-tests/TEST-03-JOBS/TEST-03-JOBS.units/hello-after-sleep.target \
  /usr/lib/systemd/tests/integration-tests/TEST-03-JOBS/TEST-03-JOBS.units/hello.service \
  /usr/lib/systemd/tests/integration-tests/TEST-03-JOBS/TEST-03-JOBS.units/propagatestopto-and-pullin.target \
  /usr/lib/systemd/tests/integration-tests/TEST-03-JOBS/TEST-03-JOBS.units/propagatestopto-indirect.target \
  /usr/lib/systemd/tests/integration-tests/TEST-03-JOBS/TEST-03-JOBS.units/propagatestopto-only.target \
  /usr/lib/systemd/tests/integration-tests/TEST-03-JOBS/TEST-03-JOBS.units/restart-on-failure.service \
  /usr/lib/systemd/tests/integration-tests/TEST-03-JOBS/TEST-03-JOBS.units/sleep-infinity-restart-direct.service \
  /usr/lib/systemd/tests/integration-tests/TEST-03-JOBS/TEST-03-JOBS.units/sleep-infinity-restart-normal.service \
  /usr/lib/systemd/tests/integration-tests/TEST-03-JOBS/TEST-03-JOBS.units/sleep-infinity-simple.service \
  /usr/lib/systemd/tests/integration-tests/TEST-03-JOBS/TEST-03-JOBS.units/sleep.service \
  /usr/lib/systemd/tests/integration-tests/TEST-03-JOBS/TEST-03-JOBS.units/succeeds-on-restart-restartdirect.service \
  /usr/lib/systemd/tests/integration-tests/TEST-03-JOBS/TEST-03-JOBS.units/succeeds-on-restart-restartdirect.target \
  /usr/lib/systemd/tests/integration-tests/TEST-03-JOBS/TEST-03-JOBS.units/succeeds-on-restart.service \
  /usr/lib/systemd/tests/integration-tests/TEST-03-JOBS/TEST-03-JOBS.units/succeeds-on-restart.sh \
  /usr/lib/systemd/tests/integration-tests/TEST-03-JOBS/TEST-03-JOBS.units/succeeds-on-restart.target \
  /usr/lib/systemd/tests/integration-tests/TEST-03-JOBS/TEST-03-JOBS.units/unstoppable.service \
  /usr/lib/systemd/tests/integration-tests/TEST-03-JOBS/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-04-JOURNAL/TEST-04-JOURNAL.units/delegated-cgroup-filtering.service \
  /usr/lib/systemd/tests/integration-tests/TEST-04-JOURNAL/TEST-04-JOURNAL.units/delegated_cgroup_filtering_payload.sh \
  /usr/lib/systemd/tests/integration-tests/TEST-04-JOURNAL/TEST-04-JOURNAL.units/delegated_cgroup_filtering_payload_child.sh \
  /usr/lib/systemd/tests/integration-tests/TEST-04-JOURNAL/TEST-04-JOURNAL.units/forever-print-hola.service \
  /usr/lib/systemd/tests/integration-tests/TEST-04-JOURNAL/TEST-04-JOURNAL.units/logs-filtering-syslog.py \
  /usr/lib/systemd/tests/integration-tests/TEST-04-JOURNAL/TEST-04-JOURNAL.units/logs-filtering-syslog.service \
  /usr/lib/systemd/tests/integration-tests/TEST-04-JOURNAL/TEST-04-JOURNAL.units/logs-filtering.service \
  /usr/lib/systemd/tests/integration-tests/TEST-04-JOURNAL/TEST-04-JOURNAL.units/silent-success.service \
  /usr/lib/systemd/tests/integration-tests/TEST-04-JOURNAL/TEST-04-JOURNAL.units/verbose-success.service \
  /usr/lib/systemd/tests/integration-tests/TEST-04-JOURNAL/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-05-RLIMITS/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-06-SELINUX/TEST-06-SELINUX.units/hola.service \
  /usr/lib/systemd/tests/integration-tests/TEST-06-SELINUX/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-07-PID1/TEST-07-PID1.units/defer-reactivation.service \
  /usr/lib/systemd/tests/integration-tests/TEST-07-PID1/TEST-07-PID1.units/defer-reactivation.timer \
  /usr/lib/systemd/tests/integration-tests/TEST-07-PID1/TEST-07-PID1.units/issue14566-repro.service \
  /usr/lib/systemd/tests/integration-tests/TEST-07-PID1/TEST-07-PID1.units/issue14566-repro.sh \
  /usr/lib/systemd/tests/integration-tests/TEST-07-PID1/TEST-07-PID1.units/issue16115-repro-1.service \
  /usr/lib/systemd/tests/integration-tests/TEST-07-PID1/TEST-07-PID1.units/issue16115-repro-2.service \
  /usr/lib/systemd/tests/integration-tests/TEST-07-PID1/TEST-07-PID1.units/issue16115-repro-3.service \
  /usr/lib/systemd/tests/integration-tests/TEST-07-PID1/TEST-07-PID1.units/issue2467.service \
  /usr/lib/systemd/tests/integration-tests/TEST-07-PID1/TEST-07-PID1.units/issue2467.socket \
  /usr/lib/systemd/tests/integration-tests/TEST-07-PID1/TEST-07-PID1.units/issue2730-alias.mount \
  /usr/lib/systemd/tests/integration-tests/TEST-07-PID1/TEST-07-PID1.units/issue2730.mount \
  /usr/lib/systemd/tests/integration-tests/TEST-07-PID1/TEST-07-PID1.units/issue27953.service \
  /usr/lib/systemd/tests/integration-tests/TEST-07-PID1/TEST-07-PID1.units/issue3166-fail-on-restart.service \
  /usr/lib/systemd/tests/integration-tests/TEST-07-PID1/TEST-07-PID1.units/local-fs.target.wants/issue2730.mount \
  /usr/lib/systemd/tests/integration-tests/TEST-07-PID1/TEST-07-PID1.units/pass-fds-to-exec-no.socket \
  /usr/lib/systemd/tests/integration-tests/TEST-07-PID1/TEST-07-PID1.units/pass-fds-to-exec-yes.socket \
  /usr/lib/systemd/tests/integration-tests/TEST-07-PID1/TEST-07-PID1.units/prefix-shell.service \
  /usr/lib/systemd/tests/integration-tests/TEST-07-PID1/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-08-INITRD/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-09-REBOOT/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-10-MOUNT/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-13-NSPAWN/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-15-DROPIN/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-16-EXTEND-TIMEOUT/TEST-16-EXTEND-TIMEOUT.units/extend-timeout.sh \
  /usr/lib/systemd/tests/integration-tests/TEST-16-EXTEND-TIMEOUT/TEST-16-EXTEND-TIMEOUT.units/fail-runtime.service \
  /usr/lib/systemd/tests/integration-tests/TEST-16-EXTEND-TIMEOUT/TEST-16-EXTEND-TIMEOUT.units/fail-start.service \
  /usr/lib/systemd/tests/integration-tests/TEST-16-EXTEND-TIMEOUT/TEST-16-EXTEND-TIMEOUT.units/fail-stop.service \
  /usr/lib/systemd/tests/integration-tests/TEST-16-EXTEND-TIMEOUT/TEST-16-EXTEND-TIMEOUT.units/success-all.service \
  /usr/lib/systemd/tests/integration-tests/TEST-16-EXTEND-TIMEOUT/TEST-16-EXTEND-TIMEOUT.units/success-runtime.service \
  /usr/lib/systemd/tests/integration-tests/TEST-16-EXTEND-TIMEOUT/TEST-16-EXTEND-TIMEOUT.units/success-start.service \
  /usr/lib/systemd/tests/integration-tests/TEST-16-EXTEND-TIMEOUT/TEST-16-EXTEND-TIMEOUT.units/success-stop.service \
  /usr/lib/systemd/tests/integration-tests/TEST-16-EXTEND-TIMEOUT/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-17-UDEV/deny-list-ubuntu-ci-ppc64el \
  /usr/lib/systemd/tests/integration-tests/TEST-17-UDEV/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-18-FAILUREACTION/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-19-CGROUP/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-21-DFUZZER/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-22-TMPFILES/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-ExtraFileDescriptors-child.sh \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-binds-to.service \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-bound-by.service \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-fail.service \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-joins-namespace-of-1.service \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-joins-namespace-of-2.service \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-joins-namespace-of-3.service \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-joins-namespace-of-4.service \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-joins-namespace-of-5.service \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-joins-namespace-of-6.service \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-joins-namespace-of-7.service \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-joins-namespace-of-8.service \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-joins-namespace-of-9.service \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-namespaced.service \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-non-namespaced.service \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-oneshot-restartforce.sh \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-openfile-child.sh \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-openfile-server.socket \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-openfile-server@.service \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-prop-stop-one.service \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-prop-stop-two.service
```

Key output:

```text
systemd
```

---

<a id="step-8"></a>

## owners-001

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-retry-fail.service \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-retry-upheld.service \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-retry-uphold.service \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-short-lived.service \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-short-lived.sh \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-specifier-j-depends-wants.service \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-specifier-j-wants.service \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-success.service \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-upheldby-install.service \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-uphold.service \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/success-failure-test-failure.service \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/success-failure-test-success.service \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/success-failure-test.service \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-24-CRYPTSETUP/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-25-IMPORT/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-26-SYSTEMCTL/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-29-PORTABLE/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-30-ONCLOCKCHANGE/TEST-30-ONCLOCKCHANGE.units/systemd-timedated.service.d/watchdog.conf \
  /usr/lib/systemd/tests/integration-tests/TEST-30-ONCLOCKCHANGE/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-31-DEVICE-ENUMERATION/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-32-OOMPOLICY/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-34-DYNAMICUSERMIGRATE/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-35-LOGIN/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-36-NUMAPOLICY/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-38-FREEZER/TEST-38-FREEZER.units/TEST-38-FREEZER-sleep.service \
  /usr/lib/systemd/tests/integration-tests/TEST-38-FREEZER/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-43-PRIVATEUSER-UNPRIV/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-44-LOG-NAMESPACE/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-45-TIMEDATE/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-46-HOMED/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-50-DISSECT/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-52-HONORFIRSTSHUTDOWN/TEST-52-HONORFIRSTSHUTDOWN.units/test-honor-first-shutdown.service \
  /usr/lib/systemd/tests/integration-tests/TEST-52-HONORFIRSTSHUTDOWN/TEST-52-HONORFIRSTSHUTDOWN.units/test-honor-first-shutdown.sh \
  /usr/lib/systemd/tests/integration-tests/TEST-52-HONORFIRSTSHUTDOWN/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-53-TIMER/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-54-CREDS/TEST-54-CREDS.units/refresh.sh \
  /usr/lib/systemd/tests/integration-tests/TEST-54-CREDS/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-54-CREDS/systemd.extra-unit.my-service.service \
  /usr/lib/systemd/tests/integration-tests/TEST-54-CREDS/systemd.unit-dropin.my-service.service \
  '/usr/lib/systemd/tests/integration-tests/TEST-54-CREDS/systemd.unit-dropin.my-service.service~30-named.service' \
  /usr/lib/systemd/tests/integration-tests/TEST-55-OOMD/TEST-55-OOMD.units/TEST-55-OOMD-testbloat.service \
  /usr/lib/systemd/tests/integration-tests/TEST-55-OOMD/TEST-55-OOMD.units/TEST-55-OOMD-testchill.service \
  /usr/lib/systemd/tests/integration-tests/TEST-55-OOMD/TEST-55-OOMD.units/TEST-55-OOMD-testmunch.service \
  /usr/lib/systemd/tests/integration-tests/TEST-55-OOMD/TEST-55-OOMD.units/TEST-55-OOMD-workload.slice \
  /usr/lib/systemd/tests/integration-tests/TEST-55-OOMD/TEST-55-OOMD.units/TEST-55-OOMD-workload.slice.d/99-oom.conf \
  /usr/lib/systemd/tests/integration-tests/TEST-55-OOMD/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-55-OOMD/systemd.unit-dropin.init.scope \
  /usr/lib/systemd/tests/integration-tests/TEST-58-REPART/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-59-RELOADING-RESTART/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-60-MOUNT-RATELIMIT/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-62-RESTRICT-IFACES/TEST-62-RESTRICT-IFACES.units/TEST-62-RESTRICT-IFACES-1.service \
  /usr/lib/systemd/tests/integration-tests/TEST-62-RESTRICT-IFACES/TEST-62-RESTRICT-IFACES.units/TEST-62-RESTRICT-IFACES-2.service \
  /usr/lib/systemd/tests/integration-tests/TEST-62-RESTRICT-IFACES/TEST-62-RESTRICT-IFACES.units/TEST-62-RESTRICT-IFACES-3.service \
  /usr/lib/systemd/tests/integration-tests/TEST-62-RESTRICT-IFACES/TEST-62-RESTRICT-IFACES.units/TEST-62-RESTRICT-IFACES-4.service \
  /usr/lib/systemd/tests/integration-tests/TEST-62-RESTRICT-IFACES/TEST-62-RESTRICT-IFACES.units/TEST-62-RESTRICT-IFACES-5.service \
  /usr/lib/systemd/tests/integration-tests/TEST-62-RESTRICT-IFACES/TEST-62-RESTRICT-IFACES.units/TEST-62-RESTRICT-IFACES-6.service \
  /usr/lib/systemd/tests/integration-tests/TEST-62-RESTRICT-IFACES/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-63-PATH/TEST-63-PATH.units/test63-glob.path \
  /usr/lib/systemd/tests/integration-tests/TEST-63-PATH/TEST-63-PATH.units/test63-glob.service \
  /usr/lib/systemd/tests/integration-tests/TEST-63-PATH/TEST-63-PATH.units/test63-issue-24577-dep.service \
  /usr/lib/systemd/tests/integration-tests/TEST-63-PATH/TEST-63-PATH.units/test63-issue-24577.path \
  /usr/lib/systemd/tests/integration-tests/TEST-63-PATH/TEST-63-PATH.units/test63-issue-24577.service \
  /usr/lib/systemd/tests/integration-tests/TEST-63-PATH/TEST-63-PATH.units/test63-pr-30768.path \
  /usr/lib/systemd/tests/integration-tests/TEST-63-PATH/TEST-63-PATH.units/test63-pr-30768.service \
  /usr/lib/systemd/tests/integration-tests/TEST-63-PATH/TEST-63-PATH.units/test63.path \
  /usr/lib/systemd/tests/integration-tests/TEST-63-PATH/TEST-63-PATH.units/test63.service \
  /usr/lib/systemd/tests/integration-tests/TEST-63-PATH/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-64-UDEV-STORAGE/deny-list-ubuntu-ci \
  /usr/lib/systemd/tests/integration-tests/TEST-64-UDEV-STORAGE/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-65-ANALYZE/TEST-65-ANALYZE.units/loopy.service \
  /usr/lib/systemd/tests/integration-tests/TEST-65-ANALYZE/TEST-65-ANALYZE.units/loopy.service.d/compat.conf \
  /usr/lib/systemd/tests/integration-tests/TEST-65-ANALYZE/TEST-65-ANALYZE.units/loopy2.service \
  /usr/lib/systemd/tests/integration-tests/TEST-65-ANALYZE/TEST-65-ANALYZE.units/loopy3.service \
  /usr/lib/systemd/tests/integration-tests/TEST-65-ANALYZE/TEST-65-ANALYZE.units/loopy4.service \
  /usr/lib/systemd/tests/integration-tests/TEST-65-ANALYZE/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-66-DEVICE-ISOLATION/TEST-66-DEVICE-ISOLATION.units/TEST-66-DEVICE-ISOLATION-device-isolation.service \
  /usr/lib/systemd/tests/integration-tests/TEST-66-DEVICE-ISOLATION/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-67-INTEGRITY/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-68-PROPAGATE-EXIT-STATUS/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-69-SHUTDOWN/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-70-TPM2/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-71-HOSTNAME/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-72-SYSUPDATE/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-73-LOCALE/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-74-AUX-UTILS/TEST-74-AUX-UTILS.units/fake-imds.py \
  /usr/lib/systemd/tests/integration-tests/TEST-74-AUX-UTILS/TEST-74-AUX-UTILS.units/fake-report-server.py \
  /usr/lib/systemd/tests/integration-tests/TEST-74-AUX-UTILS/TEST-74-AUX-UTILS.units/proxy-echo.py \
  /usr/lib/systemd/tests/integration-tests/TEST-74-AUX-UTILS/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-75-RESOLVED/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-78-SIGQUEUE/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-79-PRESSURE/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-80-NOTIFYACCESS/TEST-80-NOTIFYACCESS.units/fdstore-nopin.service \
  /usr/lib/systemd/tests/integration-tests/TEST-80-NOTIFYACCESS/TEST-80-NOTIFYACCESS.units/fdstore-pin.service \
  /usr/lib/systemd/tests/integration-tests/TEST-80-NOTIFYACCESS/TEST-80-NOTIFYACCESS.units/fdstore-pin.sh \
  /usr/lib/systemd/tests/integration-tests/TEST-80-NOTIFYACCESS/TEST-80-NOTIFYACCESS.units/fdstore-pin.target \
  /usr/lib/systemd/tests/integration-tests/TEST-80-NOTIFYACCESS/TEST-80-NOTIFYACCESS.units/notify-reload-harness.sh \
  /usr/lib/systemd/tests/integration-tests/TEST-80-NOTIFYACCESS/TEST-80-NOTIFYACCESS.units/notify-reload-no-handler.service \
  /usr/lib/systemd/tests/integration-tests/TEST-80-NOTIFYACCESS/TEST-80-NOTIFYACCESS.units/notify-reload-sigstop.service \
  /usr/lib/systemd/tests/integration-tests/TEST-80-NOTIFYACCESS/TEST-80-NOTIFYACCESS.units/notify-reload-toggle-handler.service
```

Key output:

```text
systemd
```

---

<a id="step-9"></a>

## owners-002

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/lib/systemd/tests/integration-tests/TEST-80-NOTIFYACCESS/TEST-80-NOTIFYACCESS.units/notify-reload-well-behaved.service \
  /usr/lib/systemd/tests/integration-tests/TEST-80-NOTIFYACCESS/TEST-80-NOTIFYACCESS.units/notify.service \
  /usr/lib/systemd/tests/integration-tests/TEST-80-NOTIFYACCESS/TEST-80-NOTIFYACCESS.units/reload-timeout.service \
  /usr/lib/systemd/tests/integration-tests/TEST-80-NOTIFYACCESS/TEST-80-NOTIFYACCESS.units/reload-timeout.sh \
  /usr/lib/systemd/tests/integration-tests/TEST-80-NOTIFYACCESS/TEST-80-NOTIFYACCESS.units/test.sh \
  /usr/lib/systemd/tests/integration-tests/TEST-80-NOTIFYACCESS/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-81-GENERATORS/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-82-SOFTREBOOT/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-84-STORAGETM/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-85-NETWORK/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-86-MULTI-PROFILE-UKI/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-87-AUX-UTILS-VM/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-88-UPGRADE/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-89-RESOLVED-MDNS/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-90-RESTRICT-FSACCESS/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-91-LIVEUPDATE/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-92-TPM2-SWTPM/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-93-CLONESETUP/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-94-COCO/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-95-DBUS-RECONNECT/meson.build \
  /usr/lib/systemd/tests/integration-tests/integration-test-wrapper.py \
  /usr/lib/systemd/tests/integration-tests/meson.build \
  /usr/lib/systemd/tests/integration-tests/standalone/integration-tests \
  /usr/lib/systemd/tests/integration-tests/standalone/meson.build \
  /usr/lib/systemd/tests/mkosi/keydev.repart/00-root.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.clangd \
  /usr/lib/systemd/tests/mkosi/mkosi.clean \
  /usr/lib/systemd/tests/mkosi/mkosi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/arch/mkosi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/arch/mkosi.conf.d/debug.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/arch/systemd.prepare \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/build.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/centos-fedora/mkosi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/centos-fedora/mkosi.conf.d/debug.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/centos-fedora/mkosi.conf.d/efi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/centos-fedora/mkosi.conf.d/selinux.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/centos-fedora/mkosi.prepare \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/centos-fedora/systemd.prepare \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/centos/mkosi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/debian-ubuntu/mkosi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/debian-ubuntu/mkosi.conf.d/bpftool.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/debian-ubuntu/mkosi.conf.d/debug.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/debian-ubuntu/mkosi.conf.d/efi-debug.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/debian-ubuntu/mkosi.conf.d/efi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/debian-ubuntu/mkosi.conf.d/isc-dhcp.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/debian-ubuntu/mkosi.conf.d/knot.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/debian-ubuntu/mkosi.conf.d/linux-tools-generic.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/debian-ubuntu/mkosi.conf.d/network.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/debian-ubuntu/mkosi.conf.d/qemu-arm64.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/debian-ubuntu/mkosi.conf.d/qemu-x86-64.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/debian-ubuntu/mkosi.prepare \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/debian-ubuntu/systemd.prepare \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/debian/mkosi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/debian/mkosi.conf.d/arm64.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/debian/mkosi.conf.d/x86-64.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/extra-search-path.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/fedora/mkosi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/fedora/mkosi.conf.d/knot.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/none.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/nura/mkosi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/nura/mkosi.conf.d/debug.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/nura/mkosi.conf.d/efi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/nura/mkosi.extra/usr/lib/systemd/resolved.conf.d/disable-dnsovertls.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/nura/mkosi.extra/usr/lib/systemd/resolved.conf.d/disable-mdns.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/nura/mkosi.extra/usr/lib/sysusers.d/10-testuser.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/nura/mkosi.extra/usr/lib/tmpfiles.d/10-testuser.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/nura/mkosi.extra/usr/lib/udev/udev.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/opensuse/macros.db_backend \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/opensuse/mkosi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/opensuse/mkosi.conf.d/debug.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/opensuse/mkosi.conf.d/efi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/opensuse/systemd.prepare \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/ubuntu/mkosi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/ubuntu/mkosi.conf.d/coreutils-gnu.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/ubuntu/mkosi.conf.d/coreutils.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/ubuntu/mkosi.conf.d/non-x86.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/ubuntu/mkosi.conf.d/x86.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/ubuntu/noble-backports-ports.sources \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/ubuntu/noble-backports.sources \
  /usr/lib/systemd/tests/mkosi/mkosi.coverage/mkosi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.coverage/mkosi.postinst \
  /usr/lib/systemd/tests/mkosi/mkosi.credentials/keyfile \
  /usr/lib/systemd/tests/mkosi/mkosi.credentials/userdb.group.testuser \
  /usr/lib/systemd/tests/mkosi/mkosi.credentials/userdb.user.testuser \
  /usr/lib/systemd/tests/mkosi/mkosi.extra.common/etc/issue \
  /usr/lib/systemd/tests/mkosi/mkosi.extra.common/usr/lib/systemd/coredump.conf.d/10-coredump-journal-storage.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.extra.common/usr/lib/systemd/coverage-forwarder \
  /usr/lib/systemd/tests/mkosi/mkosi.extra.common/usr/lib/systemd/journald.conf.d/ratelimit.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.extra.common/usr/lib/systemd/system-preset/00-mkosi.preset \
  /usr/lib/systemd/tests/mkosi/mkosi.extra.common/usr/lib/systemd/system-preset/99-mkosi.preset \
  /usr/lib/systemd/tests/mkosi/mkosi.extra.common/usr/lib/systemd/system/coverage-forwarder.service \
  /usr/lib/systemd/tests/mkosi/mkosi.extra.common/usr/lib/systemd/system/systemd-pcrphase-factory-reset.service.d/exit-on-failure.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.extra.common/usr/lib/systemd/system/systemd-storagetm.service.d/exit-on-failure.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.extra.common/usr/lib/systemd/system/systemd-validatefs@.service.d/exit-on-failure.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.extra/etc/iscsi/iscsid.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.extra/root/.gdbinit \
  /usr/lib/systemd/tests/mkosi/mkosi.extra/usr/lib/modules-load.d/mdadm-workaround.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.extra/usr/lib/sysctl.d/99-apparmor-unpriv-userns.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.extra/usr/lib/systemd/system/systemd-nspawn@.service.d/fdstore.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.extra/usr/lib/systemd/system/systemd-pcrfs-root.service.d/exit-on-failure.conf
```

Key output:

```text
systemd
```

---

<a id="step-10"></a>

## owners-003

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/lib/systemd/tests/mkosi/mkosi.extra/usr/lib/systemd/system/systemd-pcrfs@.service.d/exit-on-failure.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.extra/usr/lib/systemd/system/systemd-pcrphase-sysinit.service.d/exit-on-failure.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.extra/usr/lib/systemd/system/systemd-pcrphase.service.d/exit-on-failure.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.extra/usr/lib/systemd/system/user@.service.d/99-SYSTEMD_UNIT_PATH.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.extra/usr/lib/systemd/system/user@.service.d/fdstore.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.extra/usr/lib/tmpfiles.d/snapshot.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.extra/usr/share/dbus-1/system.d/systemd.test.DBusReconnect.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.extra/usr/share/dbus-1/system.d/systemd.test.ExecStopPost.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.finalize \
  /usr/lib/systemd/tests/mkosi/mkosi.functions \
  /usr/lib/systemd/tests/mkosi/mkosi.images/build/mkosi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.images/build/mkosi.conf.d/arch/mkosi.build.chroot \
  /usr/lib/systemd/tests/mkosi/mkosi.images/build/mkosi.conf.d/arch/mkosi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.images/build/mkosi.conf.d/arch/mkosi.prepare \
  /usr/lib/systemd/tests/mkosi/mkosi.images/build/mkosi.conf.d/centos-fedora/mkosi.build.chroot \
  /usr/lib/systemd/tests/mkosi/mkosi.images/build/mkosi.conf.d/centos-fedora/mkosi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.images/build/mkosi.conf.d/centos-fedora/mkosi.prepare \
  /usr/lib/systemd/tests/mkosi/mkosi.images/build/mkosi.conf.d/centos/mkosi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.images/build/mkosi.conf.d/centos/mkosi.conf.d/erofs-utils.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.images/build/mkosi.conf.d/centos/mkosi.conf.d/rpmautospec-rpm-macros.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.images/build/mkosi.conf.d/debian-ubuntu/mkosi.build.chroot \
  /usr/lib/systemd/tests/mkosi/mkosi.images/build/mkosi.conf.d/debian-ubuntu/mkosi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.images/build/mkosi.conf.d/debian-ubuntu/mkosi.conf.d/bpftool.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.images/build/mkosi.conf.d/debian-ubuntu/mkosi.conf.d/linux-tools-generic.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.images/build/mkosi.conf.d/debian-ubuntu/mkosi.prepare \
  /usr/lib/systemd/tests/mkosi/mkosi.images/build/mkosi.conf.d/fedora/mkosi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.images/build/mkosi.conf.d/nura/mkosi.build.chroot \
  /usr/lib/systemd/tests/mkosi/mkosi.images/build/mkosi.conf.d/nura/mkosi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.images/build/mkosi.conf.d/nura/mkosi.prepare \
  /usr/lib/systemd/tests/mkosi/mkosi.images/build/mkosi.conf.d/opensuse/mkosi.build.chroot \
  /usr/lib/systemd/tests/mkosi/mkosi.images/build/mkosi.conf.d/opensuse/mkosi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.images/build/mkosi.conf.d/opensuse/mkosi.prepare \
  /usr/lib/systemd/tests/mkosi/mkosi.images/minimal-0/mkosi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.images/minimal-0/mkosi.extra/opt/some_file \
  /usr/lib/systemd/tests/mkosi/mkosi.images/minimal-0/mkosi.extra/usr/lib/systemd/system/minimal-app0.service \
  /usr/lib/systemd/tests/mkosi/mkosi.images/minimal-0/mkosi.extra/usr/lib/systemd/user/minimal-app0.service \
  /usr/lib/systemd/tests/mkosi/mkosi.images/minimal-0/mkosi.postinst \
  /usr/lib/systemd/tests/mkosi/mkosi.images/minimal-1/mkosi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.images/minimal-1/mkosi.extra/opt/some_file \
  /usr/lib/systemd/tests/mkosi/mkosi.images/minimal-1/mkosi.extra/usr/lib/systemd/system/minimal-app0.service \
  /usr/lib/systemd/tests/mkosi/mkosi.images/minimal-1/mkosi.extra/usr/lib/systemd/user/minimal-app0.service \
  /usr/lib/systemd/tests/mkosi/mkosi.images/minimal-1/mkosi.postinst \
  /usr/lib/systemd/tests/mkosi/mkosi.images/minimal-base/mkosi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.images/minimal-base/mkosi.conf.d/arch.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.images/minimal-base/mkosi.conf.d/build.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.images/minimal-base/mkosi.conf.d/centos-fedora.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.images/minimal-base/mkosi.conf.d/debian-ubuntu.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.images/minimal-base/mkosi.conf.d/debian.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.images/minimal-base/mkosi.conf.d/nura.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.images/minimal-base/mkosi.conf.d/opensuse.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.images/minimal-base/mkosi.conf.d/ubuntu/mkosi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.images/minimal-base/mkosi.conf.d/ubuntu/mkosi.conf.d/coreutils-gnu.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.images/minimal-base/mkosi.conf.d/ubuntu/mkosi.conf.d/coreutils.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.images/minimal-base/mkosi.extra/etc/resolv.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.images/minimal-base/mkosi.postinst \
  /usr/lib/systemd/tests/mkosi/mkosi.initrd.conf/mkosi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.initrd.conf/mkosi.conf.d/arch.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.initrd.conf/mkosi.conf.d/build.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.initrd.conf/mkosi.conf.d/centos-fedora.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.initrd.conf/mkosi.conf.d/debian-ubuntu.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.initrd.conf/mkosi.conf.d/debian.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.initrd.conf/mkosi.conf.d/fedora.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.initrd.conf/mkosi.conf.d/nura.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.initrd.conf/mkosi.conf.d/opensuse.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.initrd.conf/mkosi.conf.d/ubuntu/mkosi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.initrd.conf/mkosi.conf.d/ubuntu/mkosi.conf.d/coreutils-gnu.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.initrd.conf/mkosi.conf.d/ubuntu/mkosi.conf.d/coreutils.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.initrd.conf/mkosi.extra/shutdown \
  /usr/lib/systemd/tests/mkosi/mkosi.initrd.conf/mkosi.extra/usr/lib/encrypted-var.repart.d/00-root.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.initrd.conf/mkosi.extra/usr/lib/systemd/system/encrypted-var.service \
  /usr/lib/systemd/tests/mkosi/mkosi.initrd.conf/mkosi.extra/usr/lib/systemd/system/initrd-run-initramfs.service \
  /usr/lib/systemd/tests/mkosi/mkosi.initrd.conf/mkosi.extra/usr/lib/systemd/system/initrd-run-mount.service \
  /usr/lib/systemd/tests/mkosi/mkosi.initrd.conf/mkosi.extra/usr/lib/systemd/system/initrd-selinux-relabel.service \
  /usr/lib/systemd/tests/mkosi/mkosi.initrd.conf/mkosi.extra/usr/lib/systemd/system/initrdcred.service \
  /usr/lib/systemd/tests/mkosi/mkosi.initrd.conf/mkosi.extra/usr/lib/systemd/system/systemd-nspawn@.service.d/fdstore.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.initrd.conf/mkosi.extra/usr/lib/systemd/system/systemd-pcrphase-initrd.service.d/exit-on-failure.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.initrd.conf/mkosi.extra/usr/lib/systemd/system/systemd-pcrphase-storage-target-mode.service.d/exit-on-failure.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.initrd.conf/mkosi.extra/usr/lib/systemd/system/user@.service.d/fdstore.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.pkgenv/mkosi.conf.d/arch.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.pkgenv/mkosi.conf.d/centos-fedora.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.pkgenv/mkosi.conf.d/debian-ubuntu.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.pkgenv/mkosi.conf.d/hyperscale.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.pkgenv/mkosi.conf.d/nura.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.pkgenv/mkosi.conf.d/opensuse.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.postinst.chroot \
  /usr/lib/systemd/tests/mkosi/mkosi.profiles/hyperscale/mkosi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.repart/00-esp.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.repart/10-disk.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.repart/20-root.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.sanitizers/mkosi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.sanitizers/mkosi.conf.d/arch.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.sanitizers/mkosi.conf.d/debian-ubuntu.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.sanitizers/mkosi.conf.d/opensuse.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.sanitizers/mkosi.extra/usr/lib/systemd/leak-sanitizer-suppressions \
  /usr/lib/systemd/tests/mkosi/mkosi.sanitizers/mkosi.extra/usr/lib/systemd/system.conf.d/10-sanitizers.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.sanitizers/mkosi.extra/usr/lib/systemd/system/iscsi-init.service.d/10-asan.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.sanitizers/mkosi.extra/usr/lib/systemd/system/service.d/10-timeout-abort.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.sanitizers/mkosi.extra/usr/lib/systemd/system/systemd-coredump@.service.d/10-asan.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.sanitizers/mkosi.extra/usr/lib/systemd/system/systemd-journald.service.d/10-stdout-tty.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.sanitizers/mkosi.postinst
```

Key output:

```text
systemd
```

---

<a id="step-11"></a>

## owners-004

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/lib/systemd/tests/mkosi/mkosi.sync \
  /usr/lib/systemd/tests/mkosi/mkosi.tools.conf/mkosi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.tools.conf/mkosi.conf.d/arch.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.tools.conf/mkosi.conf.d/centos-fedora.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.tools.conf/mkosi.conf.d/debian-ubuntu.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.tools.conf/mkosi.conf.d/fedora.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.tools.conf/mkosi.conf.d/nura.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.tools.conf/mkosi.conf.d/opensuse.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.tools.conf/mkosi.conf.d/ubuntu/mkosi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.tools.conf/mkosi.conf.d/ubuntu/mkosi.conf.d/non-x86.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.tools.conf/mkosi.conf.d/ubuntu/mkosi.conf.d/x86.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.uki-profiles/profile1.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.uki-profiles/profile2.conf \
  /usr/lib/systemd/tests/mkosi/template.cfg \
  /usr/lib/systemd/tests/run-unit-tests.py \
  /usr/lib/systemd/tests/testdata/TEST-03-JOBS.units/always-activating.service \
  /usr/lib/systemd/tests/testdata/TEST-03-JOBS.units/always-activating.socket \
  /usr/lib/systemd/tests/testdata/TEST-03-JOBS.units/counter.service \
  /usr/lib/systemd/tests/testdata/TEST-03-JOBS.units/counter.sh \
  /usr/lib/systemd/tests/testdata/TEST-03-JOBS.units/fails-on-restart-restartdirect.service \
  /usr/lib/systemd/tests/testdata/TEST-03-JOBS.units/fails-on-restart-restartdirect.target \
  /usr/lib/systemd/tests/testdata/TEST-03-JOBS.units/fails-on-restart.service \
  /usr/lib/systemd/tests/testdata/TEST-03-JOBS.units/fails-on-restart.target \
  /usr/lib/systemd/tests/testdata/TEST-03-JOBS.units/hello-after-sleep.target \
  /usr/lib/systemd/tests/testdata/TEST-03-JOBS.units/hello.service \
  /usr/lib/systemd/tests/testdata/TEST-03-JOBS.units/propagatestopto-and-pullin.target \
  /usr/lib/systemd/tests/testdata/TEST-03-JOBS.units/propagatestopto-indirect.target \
  /usr/lib/systemd/tests/testdata/TEST-03-JOBS.units/propagatestopto-only.target \
  /usr/lib/systemd/tests/testdata/TEST-03-JOBS.units/restart-on-failure.service \
  /usr/lib/systemd/tests/testdata/TEST-03-JOBS.units/sleep-infinity-restart-direct.service \
  /usr/lib/systemd/tests/testdata/TEST-03-JOBS.units/sleep-infinity-restart-normal.service \
  /usr/lib/systemd/tests/testdata/TEST-03-JOBS.units/sleep-infinity-simple.service \
  /usr/lib/systemd/tests/testdata/TEST-03-JOBS.units/sleep.service \
  /usr/lib/systemd/tests/testdata/TEST-03-JOBS.units/succeeds-on-restart-restartdirect.service \
  /usr/lib/systemd/tests/testdata/TEST-03-JOBS.units/succeeds-on-restart-restartdirect.target \
  /usr/lib/systemd/tests/testdata/TEST-03-JOBS.units/succeeds-on-restart.service \
  /usr/lib/systemd/tests/testdata/TEST-03-JOBS.units/succeeds-on-restart.sh \
  /usr/lib/systemd/tests/testdata/TEST-03-JOBS.units/succeeds-on-restart.target \
  /usr/lib/systemd/tests/testdata/TEST-03-JOBS.units/unstoppable.service \
  /usr/lib/systemd/tests/testdata/TEST-04-JOURNAL.units/delegated-cgroup-filtering.service \
  /usr/lib/systemd/tests/testdata/TEST-04-JOURNAL.units/delegated_cgroup_filtering_payload.sh \
  /usr/lib/systemd/tests/testdata/TEST-04-JOURNAL.units/delegated_cgroup_filtering_payload_child.sh \
  /usr/lib/systemd/tests/testdata/TEST-04-JOURNAL.units/forever-print-hola.service \
  /usr/lib/systemd/tests/testdata/TEST-04-JOURNAL.units/logs-filtering-syslog.py \
  /usr/lib/systemd/tests/testdata/TEST-04-JOURNAL.units/logs-filtering-syslog.service \
  /usr/lib/systemd/tests/testdata/TEST-04-JOURNAL.units/logs-filtering.service \
  /usr/lib/systemd/tests/testdata/TEST-04-JOURNAL.units/silent-success.service \
  /usr/lib/systemd/tests/testdata/TEST-04-JOURNAL.units/verbose-success.service \
  /usr/lib/systemd/tests/testdata/TEST-06-SELINUX.units/hola.service \
  /usr/lib/systemd/tests/testdata/TEST-07-PID1.units/defer-reactivation.service \
  /usr/lib/systemd/tests/testdata/TEST-07-PID1.units/defer-reactivation.timer \
  /usr/lib/systemd/tests/testdata/TEST-07-PID1.units/issue14566-repro.service \
  /usr/lib/systemd/tests/testdata/TEST-07-PID1.units/issue14566-repro.sh \
  /usr/lib/systemd/tests/testdata/TEST-07-PID1.units/issue16115-repro-1.service \
  /usr/lib/systemd/tests/testdata/TEST-07-PID1.units/issue16115-repro-2.service \
  /usr/lib/systemd/tests/testdata/TEST-07-PID1.units/issue16115-repro-3.service \
  /usr/lib/systemd/tests/testdata/TEST-07-PID1.units/issue2467.service \
  /usr/lib/systemd/tests/testdata/TEST-07-PID1.units/issue2467.socket \
  /usr/lib/systemd/tests/testdata/TEST-07-PID1.units/issue2730-alias.mount \
  /usr/lib/systemd/tests/testdata/TEST-07-PID1.units/issue2730.mount \
  /usr/lib/systemd/tests/testdata/TEST-07-PID1.units/issue27953.service \
  /usr/lib/systemd/tests/testdata/TEST-07-PID1.units/issue3166-fail-on-restart.service \
  /usr/lib/systemd/tests/testdata/TEST-07-PID1.units/local-fs.target.wants/issue2730.mount \
  /usr/lib/systemd/tests/testdata/TEST-07-PID1.units/pass-fds-to-exec-no.socket \
  /usr/lib/systemd/tests/testdata/TEST-07-PID1.units/pass-fds-to-exec-yes.socket \
  /usr/lib/systemd/tests/testdata/TEST-07-PID1.units/prefix-shell.service \
  /usr/lib/systemd/tests/testdata/TEST-16-EXTEND-TIMEOUT.units/extend-timeout.sh \
  /usr/lib/systemd/tests/testdata/TEST-16-EXTEND-TIMEOUT.units/fail-runtime.service \
  /usr/lib/systemd/tests/testdata/TEST-16-EXTEND-TIMEOUT.units/fail-start.service \
  /usr/lib/systemd/tests/testdata/TEST-16-EXTEND-TIMEOUT.units/fail-stop.service \
  /usr/lib/systemd/tests/testdata/TEST-16-EXTEND-TIMEOUT.units/success-all.service \
  /usr/lib/systemd/tests/testdata/TEST-16-EXTEND-TIMEOUT.units/success-runtime.service \
  /usr/lib/systemd/tests/testdata/TEST-16-EXTEND-TIMEOUT.units/success-start.service \
  /usr/lib/systemd/tests/testdata/TEST-16-EXTEND-TIMEOUT.units/success-stop.service \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-ExtraFileDescriptors-child.sh \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-binds-to.service \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-bound-by.service \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-fail.service \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-joins-namespace-of-1.service \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-joins-namespace-of-2.service \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-joins-namespace-of-3.service \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-joins-namespace-of-4.service \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-joins-namespace-of-5.service \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-joins-namespace-of-6.service \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-joins-namespace-of-7.service \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-joins-namespace-of-8.service \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-joins-namespace-of-9.service \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-namespaced.service \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-non-namespaced.service \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-oneshot-restartforce.sh \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-openfile-child.sh \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-openfile-server.socket \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-openfile-server@.service \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-prop-stop-one.service \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-prop-stop-two.service \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-retry-fail.service \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-retry-upheld.service \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-retry-uphold.service \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-short-lived.service \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-short-lived.sh
```

Key output:

```text
systemd
```

---

<a id="step-12"></a>

## owners-005

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-specifier-j-depends-wants.service \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-specifier-j-wants.service \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-success.service \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-upheldby-install.service \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-uphold.service \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/success-failure-test-failure.service \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/success-failure-test-success.service \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/success-failure-test.service \
  /usr/lib/systemd/tests/testdata/TEST-30-ONCLOCKCHANGE.units/systemd-timedated.service.d/watchdog.conf \
  /usr/lib/systemd/tests/testdata/TEST-38-FREEZER.units/TEST-38-FREEZER-sleep.service \
  /usr/lib/systemd/tests/testdata/TEST-52-HONORFIRSTSHUTDOWN.units/test-honor-first-shutdown.service \
  /usr/lib/systemd/tests/testdata/TEST-52-HONORFIRSTSHUTDOWN.units/test-honor-first-shutdown.sh \
  /usr/lib/systemd/tests/testdata/TEST-54-CREDS.units/refresh.sh \
  /usr/lib/systemd/tests/testdata/TEST-55-OOMD.units/TEST-55-OOMD-testbloat.service \
  /usr/lib/systemd/tests/testdata/TEST-55-OOMD.units/TEST-55-OOMD-testchill.service \
  /usr/lib/systemd/tests/testdata/TEST-55-OOMD.units/TEST-55-OOMD-testmunch.service \
  /usr/lib/systemd/tests/testdata/TEST-55-OOMD.units/TEST-55-OOMD-workload.slice \
  /usr/lib/systemd/tests/testdata/TEST-55-OOMD.units/TEST-55-OOMD-workload.slice.d/99-oom.conf \
  /usr/lib/systemd/tests/testdata/TEST-62-RESTRICT-IFACES.units/TEST-62-RESTRICT-IFACES-1.service \
  /usr/lib/systemd/tests/testdata/TEST-62-RESTRICT-IFACES.units/TEST-62-RESTRICT-IFACES-2.service \
  /usr/lib/systemd/tests/testdata/TEST-62-RESTRICT-IFACES.units/TEST-62-RESTRICT-IFACES-3.service \
  /usr/lib/systemd/tests/testdata/TEST-62-RESTRICT-IFACES.units/TEST-62-RESTRICT-IFACES-4.service \
  /usr/lib/systemd/tests/testdata/TEST-62-RESTRICT-IFACES.units/TEST-62-RESTRICT-IFACES-5.service \
  /usr/lib/systemd/tests/testdata/TEST-62-RESTRICT-IFACES.units/TEST-62-RESTRICT-IFACES-6.service \
  /usr/lib/systemd/tests/testdata/TEST-63-PATH.units/test63-glob.path \
  /usr/lib/systemd/tests/testdata/TEST-63-PATH.units/test63-glob.service \
  /usr/lib/systemd/tests/testdata/TEST-63-PATH.units/test63-issue-24577-dep.service \
  /usr/lib/systemd/tests/testdata/TEST-63-PATH.units/test63-issue-24577.path \
  /usr/lib/systemd/tests/testdata/TEST-63-PATH.units/test63-issue-24577.service \
  /usr/lib/systemd/tests/testdata/TEST-63-PATH.units/test63-pr-30768.path \
  /usr/lib/systemd/tests/testdata/TEST-63-PATH.units/test63-pr-30768.service \
  /usr/lib/systemd/tests/testdata/TEST-63-PATH.units/test63.path \
  /usr/lib/systemd/tests/testdata/TEST-63-PATH.units/test63.service \
  /usr/lib/systemd/tests/testdata/TEST-65-ANALYZE.units/loopy.service \
  /usr/lib/systemd/tests/testdata/TEST-65-ANALYZE.units/loopy.service.d/compat.conf \
  /usr/lib/systemd/tests/testdata/TEST-65-ANALYZE.units/loopy2.service \
  /usr/lib/systemd/tests/testdata/TEST-65-ANALYZE.units/loopy3.service \
  /usr/lib/systemd/tests/testdata/TEST-65-ANALYZE.units/loopy4.service \
  /usr/lib/systemd/tests/testdata/TEST-66-DEVICE-ISOLATION.units/TEST-66-DEVICE-ISOLATION-device-isolation.service \
  /usr/lib/systemd/tests/testdata/TEST-74-AUX-UTILS.units/fake-imds.py \
  /usr/lib/systemd/tests/testdata/TEST-74-AUX-UTILS.units/fake-report-server.py \
  /usr/lib/systemd/tests/testdata/TEST-74-AUX-UTILS.units/proxy-echo.py \
  /usr/lib/systemd/tests/testdata/TEST-80-NOTIFYACCESS.units/fdstore-nopin.service \
  /usr/lib/systemd/tests/testdata/TEST-80-NOTIFYACCESS.units/fdstore-pin.service \
  /usr/lib/systemd/tests/testdata/TEST-80-NOTIFYACCESS.units/fdstore-pin.sh \
  /usr/lib/systemd/tests/testdata/TEST-80-NOTIFYACCESS.units/fdstore-pin.target \
  /usr/lib/systemd/tests/testdata/TEST-80-NOTIFYACCESS.units/notify-reload-harness.sh \
  /usr/lib/systemd/tests/testdata/TEST-80-NOTIFYACCESS.units/notify-reload-no-handler.service \
  /usr/lib/systemd/tests/testdata/TEST-80-NOTIFYACCESS.units/notify-reload-sigstop.service \
  /usr/lib/systemd/tests/testdata/TEST-80-NOTIFYACCESS.units/notify-reload-toggle-handler.service \
  /usr/lib/systemd/tests/testdata/TEST-80-NOTIFYACCESS.units/notify-reload-well-behaved.service \
  /usr/lib/systemd/tests/testdata/TEST-80-NOTIFYACCESS.units/notify.service \
  /usr/lib/systemd/tests/testdata/TEST-80-NOTIFYACCESS.units/reload-timeout.service \
  /usr/lib/systemd/tests/testdata/TEST-80-NOTIFYACCESS.units/reload-timeout.sh \
  /usr/lib/systemd/tests/testdata/TEST-80-NOTIFYACCESS.units/test.sh \
  /usr/lib/systemd/tests/testdata/auxv/bash.riscv64 \
  /usr/lib/systemd/tests/testdata/auxv/cat.s390x \
  /usr/lib/systemd/tests/testdata/auxv/dbus-broker-launch.aarch64 \
  /usr/lib/systemd/tests/testdata/auxv/dbus-broker-launch.amd64 \
  /usr/lib/systemd/tests/testdata/auxv/polkitd.aarch64 \
  /usr/lib/systemd/tests/testdata/auxv/resolved.arm32 \
  /usr/lib/systemd/tests/testdata/auxv/sleep.i686 \
  /usr/lib/systemd/tests/testdata/auxv/sleep32.i686 \
  /usr/lib/systemd/tests/testdata/auxv/sleep64.amd64 \
  /usr/lib/systemd/tests/testdata/auxv/sudo.aarch64 \
  /usr/lib/systemd/tests/testdata/auxv/sudo.amd64 \
  /usr/lib/systemd/tests/testdata/installed-unit-files.txt \
  /usr/lib/systemd/tests/testdata/integration-test-setup.sh \
  /usr/lib/systemd/tests/testdata/journal-data/journal-1.txt \
  /usr/lib/systemd/tests/testdata/journal-data/journal-2.txt \
  /usr/lib/systemd/tests/testdata/knot-data/knot.conf \
  /usr/lib/systemd/tests/testdata/knot-data/zones/onlinesign.test.zone \
  /usr/lib/systemd/tests/testdata/knot-data/zones/root.zone \
  /usr/lib/systemd/tests/testdata/knot-data/zones/signed.test.zone \
  /usr/lib/systemd/tests/testdata/knot-data/zones/test.zone \
  /usr/lib/systemd/tests/testdata/knot-data/zones/unsigned.test.zone \
  /usr/lib/systemd/tests/testdata/knot-data/zones/untrusted.test.zone \
  /usr/lib/systemd/tests/testdata/test-bcd/corrupt.bcd.zst \
  /usr/lib/systemd/tests/testdata/test-bcd/description-bad-type.bcd.zst \
  /usr/lib/systemd/tests/testdata/test-bcd/description-empty.bcd.zst \
  /usr/lib/systemd/tests/testdata/test-bcd/description-missing.bcd.zst \
  /usr/lib/systemd/tests/testdata/test-bcd/description-too-small.bcd.zst \
  /usr/lib/systemd/tests/testdata/test-bcd/displayorder-bad-name.bcd.zst \
  /usr/lib/systemd/tests/testdata/test-bcd/displayorder-bad-size.bcd.zst \
  /usr/lib/systemd/tests/testdata/test-bcd/displayorder-bad-type.bcd.zst \
  /usr/lib/systemd/tests/testdata/test-bcd/empty.bcd.zst \
  /usr/lib/systemd/tests/testdata/test-bcd/win10.bcd.zst \
  /usr/lib/systemd/tests/testdata/test-cgroup-mask/daughter.service \
  /usr/lib/systemd/tests/testdata/test-cgroup-mask/grandchild.service \
  /usr/lib/systemd/tests/testdata/test-cgroup-mask/nomem.slice \
  /usr/lib/systemd/tests/testdata/test-cgroup-mask/nomemleaf.service \
  /usr/lib/systemd/tests/testdata/test-cgroup-mask/parent-deep.slice \
  /usr/lib/systemd/tests/testdata/test-cgroup-mask/parent.slice \
  /usr/lib/systemd/tests/testdata/test-cgroup-mask/son.service \
  /usr/lib/systemd/tests/testdata/test-engine/a-conj.service \
  /usr/lib/systemd/tests/testdata/test-engine/a.service \
  /usr/lib/systemd/tests/testdata/test-engine/b.service \
  /usr/lib/systemd/tests/testdata/test-engine/basic.target \
  /usr/lib/systemd/tests/testdata/test-engine/c.service \
  /usr/lib/systemd/tests/testdata/test-engine/d.service
```

Key output:

```text
systemd
```

---

<a id="step-13"></a>

## owners-006

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/lib/systemd/tests/testdata/test-engine/e.service \
  /usr/lib/systemd/tests/testdata/test-engine/f.service \
  /usr/lib/systemd/tests/testdata/test-engine/g.service \
  /usr/lib/systemd/tests/testdata/test-engine/h.service \
  /usr/lib/systemd/tests/testdata/test-engine/i.service \
  /usr/lib/systemd/tests/testdata/test-engine/sysinit.target \
  /usr/lib/systemd/tests/testdata/test-engine/unit-.service.d/10-override.conf \
  /usr/lib/systemd/tests/testdata/test-engine/unit-with-.service.d/20-override.conf \
  /usr/lib/systemd/tests/testdata/test-engine/unit-with-multiple-.service.d/20-override.conf \
  /usr/lib/systemd/tests/testdata/test-engine/unit-with-multiple-.service.d/30-override.conf \
  /usr/lib/systemd/tests/testdata/test-engine/unit-with-multiple-dashes.service \
  /usr/lib/systemd/tests/testdata/test-engine/unit-with-multiple-dashes.service.d/10-override.conf \
  /usr/lib/systemd/tests/testdata/test-execute/exec-ambientcapabilities-dynuser.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-ambientcapabilities-merge-nfsnobody.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-ambientcapabilities-merge-nobody.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-ambientcapabilities-merge.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-ambientcapabilities-nfsnobody.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-ambientcapabilities-nobody.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-ambientcapabilities.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-basic.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-bindpaths.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-capabilityboundingset-invert.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-capabilityboundingset-merge.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-capabilityboundingset-reset.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-capabilityboundingset-simple.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-condition-failed.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-condition-skip.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-cpuaffinity1.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-cpuaffinity2.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-cpuaffinity3.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-credentials-dir-specifier.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-dynamicuser-fixeduser-adm.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-dynamicuser-fixeduser-games.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-dynamicuser-fixeduser-one-supplementarygroup.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-dynamicuser-fixeduser.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-dynamicuser-runtimedirectory1.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-dynamicuser-runtimedirectory2.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-dynamicuser-runtimedirectory3.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-dynamicuser-statedir-migrate-step1.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-dynamicuser-statedir-migrate-step2.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-dynamicuser-statedir.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-dynamicuser-supplementarygroups.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-environment-empty.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-environment-multiple.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-environment-no-substitute.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-environment.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-environmentfile.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-execsearchpath-environment-path-set.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-execsearchpath-environment.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-execsearchpath-environmentfile-set.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-execsearchpath-environmentfile.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-execsearchpath-passenvironment-set.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-execsearchpath-passenvironment.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-execsearchpath-unit-specifier.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-execsearchpath.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-group-nfsnobody.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-group-nobody.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-group-nogroup.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-group.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-ignoresigpipe-no.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-ignoresigpipe-yes.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-inaccessiblepaths-mount-propagation.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-inaccessiblepaths-sys.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-ioschedulingclass-best-effort.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-ioschedulingclass-idle.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-ioschedulingclass-none.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-ioschedulingclass-realtime.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-load-credential.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-mount-apivfs-no.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-networknamespacepath-privatemounts-no.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-networknamespacepath-privatemounts-yes.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-noexecpaths-simple.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-oomscoreadjust-negative.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-oomscoreadjust-positive.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-passenvironment-absent.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-passenvironment-empty.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-passenvironment-repeated.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-passenvironment.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-personality-aarch64.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-personality-loongarch64.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-personality-ppc64.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-personality-ppc64le.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-personality-s390.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-personality-s390x.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-personality-x86-64.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-personality-x86.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-privatedevices-bind.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-privatedevices-disabled-by-prefix.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-privatedevices-no-capability-mknod.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-privatedevices-no-capability-sys-rawio.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-privatedevices-no.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-privatedevices-yes-capability-mknod.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-privatedevices-yes-capability-sys-rawio.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-privatedevices-yes-with-group.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-privatedevices-yes.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-privatenetwork-yes-privatemounts-no.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-privatenetwork-yes-privatemounts-yes.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-privatetmp-disabled-by-prefix.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-privatetmp-disconnected-after-and-requires-for-var.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-privatetmp-disconnected-after-and-wants-for-var.service
```

Key output:

```text
systemd
```

---

<a id="step-14"></a>

## owners-007

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/lib/systemd/tests/testdata/test-execute/exec-privatetmp-disconnected-defaultdependencies-no.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-privatetmp-disconnected-nodefaultdeps-nor-sandboxing.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-privatetmp-disconnected-requires-mounts-for-var.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-privatetmp-disconnected-wants-mounts-for-var.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-privatetmp-disconnected.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-privatetmp-no.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-privatetmp-yes.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-protecthome-tmpfs-vs-protectsystem-strict.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-protectkernellogs-no-capabilities.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-protectkernellogs-yes-capabilities.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-protectkernelmodules-no-capabilities.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-protectkernelmodules-yes-capabilities.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-protectkernelmodules-yes-mount-propagation.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-readonlypaths-mount-propagation.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-readonlypaths-simple.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-readonlypaths-with-bindpaths.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-readonlypaths.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-readwritepaths-mount-propagation.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-restrictnamespaces-merge-all.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-restrictnamespaces-merge-and.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-restrictnamespaces-merge-or.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-restrictnamespaces-mnt-deny-list.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-restrictnamespaces-mnt.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-restrictnamespaces-no.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-restrictnamespaces-yes.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-runtimedirectory-mode.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-runtimedirectory-owner-nfsnobody.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-runtimedirectory-owner-nobody.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-runtimedirectory-owner-nogroup.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-runtimedirectory-owner.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-runtimedirectory.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-runtimedirectory@.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-set-credential.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-specifier-interpolation.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-specifier-system.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-specifier-user.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-specifier.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-specifier@.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-standardinput-data.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-standardinput-file-cat.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-standardinput-file.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-standardoutput-append.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-standardoutput-file.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-standardoutput-truncate.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-supplementarygroups-multiple-groups-default-group-user.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-supplementarygroups-multiple-groups-withgid.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-supplementarygroups-multiple-groups-withuid.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-supplementarygroups-single-group-user.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-supplementarygroups-single-group.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-supplementarygroups.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-systemcallerrornumber-name.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-systemcallerrornumber-number.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-systemcallfilter-failing.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-systemcallfilter-failing2.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-systemcallfilter-failing3.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-systemcallfilter-nonewprivileges-bounding1.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-systemcallfilter-nonewprivileges-bounding2.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-systemcallfilter-nonewprivileges-protectclock.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-systemcallfilter-nonewprivileges.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-systemcallfilter-not-failing.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-systemcallfilter-not-failing2.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-systemcallfilter-not-failing3.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-systemcallfilter-override-error-action.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-systemcallfilter-override-error-action2.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-systemcallfilter-system-user-nfsnobody.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-systemcallfilter-system-user-nobody.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-systemcallfilter-system-user.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-systemcallfilter-with-errno-in-allow-list.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-systemcallfilter-with-errno-multi.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-systemcallfilter-with-errno-name.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-systemcallfilter-with-errno-number.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-systemcallfilter-writing-handoff-timestamp.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-temporaryfilesystem-options.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-temporaryfilesystem-ro.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-temporaryfilesystem-rw.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-temporaryfilesystem-usr.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-umask-0177.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-umask-default.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-umask-namespace.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-unsetenvironment.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-user-nfsnobody.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-user-nobody.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-user.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-workingdirectory-trailing-dot.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-workingdirectory.service \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-01-dev-nfs.expected/initrd-usr-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-01-dev-nfs.input \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-02-dhcp.expected/initrd-usr-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-02-dhcp.input \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-03-dhcp6.expected/initrd-usr-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-03-dhcp6.input \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-04-nfs.expected/initrd-usr-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-04-nfs.input \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-05-nfs4.expected/initrd-usr-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-05-nfs4.input \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-06-ipv4.expected/initrd-usr-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-06-ipv4.input \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-07-ipv6.expected/initrd-usr-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-07-ipv6.input \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-08-implicit-nfs.expected/initrd-usr-fs.target.requires/sysroot.mount
```

Key output:

```text
systemd
```

---

<a id="step-15"></a>

## owners-008

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-08-implicit-nfs.input \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-09-cifs.expected/initrd-usr-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-09-cifs.input \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-10-iscsi.expected/initrd-usr-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-10-iscsi.input \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-11-live.expected/initrd-usr-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-11-live.input \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-12-dev-sdx.expected/initrd-root-device.target.d/50-root-device.conf \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-12-dev-sdx.expected/initrd-root-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-12-dev-sdx.expected/initrd-usr-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-12-dev-sdx.expected/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-12-dev-sdx.expected/systemd-fsck-root.service \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-12-dev-sdx.input \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-13-label.expected/initrd-root-device.target.d/50-root-device.conf \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-13-label.expected/initrd-root-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-13-label.expected/initrd-usr-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-13-label.expected/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-13-label.expected/systemd-fsck-root.service \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-13-label.input \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-14-uuid.expected/initrd-root-device.target.d/50-root-device.conf \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-14-uuid.expected/initrd-root-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-14-uuid.expected/initrd-usr-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-14-uuid.expected/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-14-uuid.expected/systemd-fsck-root.service \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-14-uuid.input \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-15-partuuid.expected/initrd-root-device.target.d/50-root-device.conf \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-15-partuuid.expected/initrd-root-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-15-partuuid.expected/initrd-usr-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-15-partuuid.expected/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-15-partuuid.expected/systemd-fsck-root.service \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-15-partuuid.input \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-16-tmpfs.expected/initrd-root-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-16-tmpfs.expected/initrd-usr-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-16-tmpfs.expected/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-16-tmpfs.input \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-17-initrd-sysroot.fstab.expected.sysroot/local-fs.target.requires/sysroot-usr.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-17-initrd-sysroot.fstab.expected.sysroot/local-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-17-initrd-sysroot.fstab.expected.sysroot/local-fs.target.wants/systemd-remount-fs.service \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-17-initrd-sysroot.fstab.expected.sysroot/sysroot-usr.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-17-initrd-sysroot.fstab.expected.sysroot/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-17-initrd-sysroot.fstab.expected/initrd-fs.target.requires/sysroot-usr.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-17-initrd-sysroot.fstab.expected/initrd-root-device.target.d/50-root-device.conf \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-17-initrd-sysroot.fstab.expected/initrd-root-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-17-initrd-sysroot.fstab.expected/initrd-usr-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-17-initrd-sysroot.fstab.expected/initrd-usr-fs.target.requires/sysusr-usr.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-17-initrd-sysroot.fstab.expected/sysroot-usr.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-17-initrd-sysroot.fstab.expected/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-17-initrd-sysroot.fstab.expected/systemd-fsck-root.service \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-17-initrd-sysroot.fstab.expected/sysusr-usr.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-17-initrd-sysroot.fstab.input \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/foo.service.requires/mnt-requiredby.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/foo.service.wants/mnt-wantedby.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/foo.service.wants/mnt-wantedbyx2dautomount.automount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/local-fs.target.d/50-order-systemd-growfs@mnt-growfs.service.conf \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/local-fs.target.requires/mnt-after.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/local-fs.target.requires/mnt-automount1.automount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/local-fs.target.requires/mnt-before.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/local-fs.target.requires/mnt-growfs.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/local-fs.target.requires/mnt-mkfs.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/local-fs.target.requires/mnt-pcrfs.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/local-fs.target.requires/mnt-reqmounts.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/local-fs.target.requires/mnt-requires.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/local-fs.target.requires/mnt-rwonly.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/local-fs.target.requires/mnt-timeout.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/local-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/local-fs.target.wants/mnt-automount2.automount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/local-fs.target.wants/mnt-nofail.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/local-fs.target.wants/systemd-remount-fs.service \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/mnt-after.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/mnt-automount1.automount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/mnt-automount1.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/mnt-automount2.automount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/mnt-automount2.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/mnt-before.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/mnt-growfs.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/mnt-growfs.mount.wants/systemd-growfs@mnt-growfs.service \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/mnt-mkfs.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/mnt-mkfs.mount.requires/systemd-makefs@dev-sdx12.service \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/mnt-noauto.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/mnt-nofail.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/mnt-pcrfs.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/mnt-reqmounts.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/mnt-requiredby.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/mnt-requires.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/mnt-rwonly.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/mnt-timeout.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/mnt-wantedby.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/mnt-wantedbyx2dautomount.automount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/mnt-wantedbyx2dautomount.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/systemd-makefs@dev-sdx12.service \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/foo.service.requires/mnt-requiredby.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/foo.service.wants/mnt-wantedby.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/foo.service.wants/mnt-wantedbyx2dautomount.automount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/initrd-root-device.target.d/50-root-device.conf \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/initrd-root-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/initrd-usr-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/local-fs.target.d/50-order-systemd-growfs@mnt-growfs.service.conf \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/local-fs.target.requires/mnt-after.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/local-fs.target.requires/mnt-automount1.automount
```

Key output:

```text
systemd
```

---

<a id="step-16"></a>

## owners-009

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/local-fs.target.requires/mnt-before.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/local-fs.target.requires/mnt-growfs.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/local-fs.target.requires/mnt-mkfs.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/local-fs.target.requires/mnt-pcrfs.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/local-fs.target.requires/mnt-reqmounts.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/local-fs.target.requires/mnt-requires.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/local-fs.target.requires/mnt-rwonly.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/local-fs.target.requires/mnt-timeout.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/local-fs.target.wants/mnt-automount2.automount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/local-fs.target.wants/mnt-nofail.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/mnt-after.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/mnt-automount1.automount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/mnt-automount1.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/mnt-automount2.automount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/mnt-automount2.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/mnt-before.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/mnt-growfs.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/mnt-growfs.mount.wants/systemd-growfs@mnt-growfs.service \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/mnt-mkfs.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/mnt-mkfs.mount.requires/systemd-makefs@dev-sdx12.service \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/mnt-noauto.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/mnt-nofail.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/mnt-pcrfs.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/mnt-reqmounts.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/mnt-requiredby.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/mnt-requires.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/mnt-rwonly.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/mnt-timeout.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/mnt-wantedby.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/mnt-wantedbyx2dautomount.automount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/mnt-wantedbyx2dautomount.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/systemd-fsck-root.service \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/systemd-makefs@dev-sdx12.service \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.input \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-19-mounts-from-cmdline.expected.sysroot/foo-also_in_initrd.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-19-mounts-from-cmdline.expected.sysroot/foo-not_in_initrd.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-19-mounts-from-cmdline.expected.sysroot/local-fs.target.requires/foo-also_in_initrd.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-19-mounts-from-cmdline.expected.sysroot/local-fs.target.requires/foo-not_in_initrd.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-19-mounts-from-cmdline.expected.sysroot/local-fs.target.requires/usr.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-19-mounts-from-cmdline.expected.sysroot/usr.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-19-mounts-from-cmdline.expected/hoge-without_fstype.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-19-mounts-from-cmdline.expected/hoge-without_options.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-19-mounts-from-cmdline.expected/hoge-withx20space.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-19-mounts-from-cmdline.expected/initrd-fs.target.requires/sysroot-foo-also_in_initrd.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-19-mounts-from-cmdline.expected/initrd-fs.target.requires/sysroot-usr.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-19-mounts-from-cmdline.expected/initrd-root-device.target.d/50-root-device.conf \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-19-mounts-from-cmdline.expected/initrd-root-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-19-mounts-from-cmdline.expected/initrd-usr-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-19-mounts-from-cmdline.expected/initrd-usr-fs.target.requires/sysusr-usr.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-19-mounts-from-cmdline.expected/local-fs.target.requires/hoge-without_fstype.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-19-mounts-from-cmdline.expected/local-fs.target.requires/hoge-without_options.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-19-mounts-from-cmdline.expected/remote-fs.target.requires/hoge-withx20space.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-19-mounts-from-cmdline.expected/sysroot-foo-also_in_initrd.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-19-mounts-from-cmdline.expected/sysroot-usr.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-19-mounts-from-cmdline.expected/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-19-mounts-from-cmdline.expected/systemd-fsck-root.service \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-19-mounts-from-cmdline.expected/systemd-fsck-usr.service \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-19-mounts-from-cmdline.expected/sysusr-usr.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-19-mounts-from-cmdline.input \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-20-swap-from-cmdline.expected.container/initrd-usr-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-20-swap-from-cmdline.expected.sysroot/dev-sdy5.swap \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-20-swap-from-cmdline.expected.sysroot/dev-sdy6.swap \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-20-swap-from-cmdline.expected.sysroot/swap.target.requires/dev-sdy5.swap \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-20-swap-from-cmdline.expected.sysroot/swap.target.requires/dev-sdy6.swap \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-20-swap-from-cmdline.expected/dev-sdy1.swap \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-20-swap-from-cmdline.expected/dev-sdy2.swap \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-20-swap-from-cmdline.expected/dev-sdy2.swap.requires/systemd-mkswap@dev-sdy2.service \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-20-swap-from-cmdline.expected/dev-sdy3.swap \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-20-swap-from-cmdline.expected/dev-sdy3.swap.requires/systemd-mkswap@dev-sdy3.service \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-20-swap-from-cmdline.expected/dev-sdy4.swap \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-20-swap-from-cmdline.expected/dev-sdy5.swap \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-20-swap-from-cmdline.expected/initrd-usr-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-20-swap-from-cmdline.expected/swap.target.requires/dev-sdy1.swap \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-20-swap-from-cmdline.expected/swap.target.requires/dev-sdy2.swap \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-20-swap-from-cmdline.expected/swap.target.requires/dev-sdy4.swap \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-20-swap-from-cmdline.expected/swap.target.requires/dev-sdy5.swap \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-20-swap-from-cmdline.expected/swap.target.wants/dev-sdy3.swap \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-20-swap-from-cmdline.expected/systemd-mkswap@dev-sdy2.service \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-20-swap-from-cmdline.expected/systemd-mkswap@dev-sdy3.service \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-20-swap-from-cmdline.input \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-21-swap-netdev.fstab.expected.container.sysroot/local-fs.target.wants/systemd-remount-fs.service \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-21-swap-netdev.fstab.expected.container/initrd-usr-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-21-swap-netdev.fstab.expected.sysroot/dev-sdx1.device.d/50-netdev-dependencies.conf \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-21-swap-netdev.fstab.expected.sysroot/dev-sdx1.swap \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-21-swap-netdev.fstab.expected.sysroot/local-fs.target.wants/systemd-remount-fs.service \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-21-swap-netdev.fstab.expected.sysroot/remote-fs.target.requires/dev-sdx1.swap \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-21-swap-netdev.fstab.expected/dev-sdx1.device.d/50-netdev-dependencies.conf \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-21-swap-netdev.fstab.expected/dev-sdx1.swap \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-21-swap-netdev.fstab.expected/initrd-usr-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-21-swap-netdev.fstab.expected/remote-fs.target.requires/dev-sdx1.swap \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-21-swap-netdev.fstab.input \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-22-bind.expected/initrd-root-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-22-bind.expected/initrd-usr-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-22-bind.expected/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-22-bind.input \
  /usr/lib/systemd/tests/testdata/test-journals/afl-corrupted-journals.tar.zst \
  /usr/lib/systemd/tests/testdata/test-journals/corrupted/id:000000,sig:06,src:000711,time:110015157,execs:33104794,op:MOpt_havoc,rep:2.zst \
  /usr/lib/systemd/tests/testdata/test-journals/corrupted/id:000000,src:000031,time:210669947,execs:34191940,op:havoc,rep:32.zst \
  /usr/lib/systemd/tests/testdata/test-journals/corrupted/zstd-truncated-frame.zst
```

Key output:

```text
systemd
```

---

<a id="step-17"></a>

## owners-010

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/lib/systemd/tests/testdata/test-journals/no-rtc/system.journal.zst \
  '/usr/lib/systemd/tests/testdata/test-journals/no-rtc/system@0005ebbfd42fc981-39a8842ec948769a.journal~.zst' \
  '/usr/lib/systemd/tests/testdata/test-journals/no-rtc/system@0005ebbfd4346b9f-43185b46162d9fa5.journal~.zst' \
  '/usr/lib/systemd/tests/testdata/test-journals/no-rtc/system@0005ebbfd4385848-2e5dff5354ab9bcf.journal~.zst' \
  /usr/lib/systemd/tests/testdata/test-journals/no-rtc/user-1000.journal.zst \
  '/usr/lib/systemd/tests/testdata/test-journals/no-rtc/user-1000@0005ebbfd660bcbe-dbef2eee11f4b575.journal~.zst' \
  '/usr/lib/systemd/tests/testdata/test-journals/no-rtc/user-1000@0005ebbfe89faec4-a5e890e7b00bedd1.journal~.zst' \
  /usr/lib/systemd/tests/testdata/test-keymap-util/kbd-model-map \
  /usr/lib/systemd/tests/testdata/test-network-generator-conversion/test-01-dhcp.expected/71-default.network \
  /usr/lib/systemd/tests/testdata/test-network-generator-conversion/test-01-dhcp.input \
  /usr/lib/systemd/tests/testdata/test-network-generator-conversion/test-02-bridge.expected/70-bridge99.netdev \
  /usr/lib/systemd/tests/testdata/test-network-generator-conversion/test-02-bridge.expected/70-bridge99.network \
  /usr/lib/systemd/tests/testdata/test-network-generator-conversion/test-02-bridge.expected/70-eth0.network \
  /usr/lib/systemd/tests/testdata/test-network-generator-conversion/test-02-bridge.expected/70-eth1.network \
  /usr/lib/systemd/tests/testdata/test-network-generator-conversion/test-02-bridge.input \
  /usr/lib/systemd/tests/testdata/test-network-generator-conversion/test-03-issue-14319.expected/70-enp3s0.network \
  /usr/lib/systemd/tests/testdata/test-network-generator-conversion/test-03-issue-14319.input \
  /usr/lib/systemd/tests/testdata/test-network/conf/00-debug-net.rules \
  /usr/lib/systemd/tests/testdata/test-network/conf/10-dhcp-client-id-duid.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/10-dhcp-client-id-mac.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/10-dropin-test.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/10-dropin-test.netdev.d/mac.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/10-dropin-test.netdev.d/name.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/11-dummy-mtu.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/11-dummy-unmanaged.link \
  /usr/lib/systemd/tests/testdata/test-network/conf/11-dummy.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/11-dummy.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/11-test-unit-file.link \
  /usr/lib/systemd/tests/testdata/test-network/conf/11-test-unit-file.link.d/dropin.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/11-test-unit-file.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/11-test-unit-file.netdev.d/dropin.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/11-test-unit-file.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/11-test-unit-file.network.d/dropin.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/12-dummy-altname.link \
  /usr/lib/systemd/tests/testdata/test-network/conf/12-dummy-mac.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/12-dummy-match-altname.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/12-dummy-match-mac-01.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/12-dummy-match-mac-02.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/12-dummy-match-renamed.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/12-dummy-mtu.link \
  /usr/lib/systemd/tests/testdata/test-network/conf/12-dummy-mtu.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/12-dummy-no-address.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/12-dummy-rename-to-altname.link \
  /usr/lib/systemd/tests/testdata/test-network/conf/12-dummy.link \
  /usr/lib/systemd/tests/testdata/test-network/conf/12-dummy.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/12-dummy.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/12-dummy.network.d/ipv6-mtu-1400.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/12-dummy.network.d/ipv6-mtu-1550.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/12-dummy.network.d/mtu.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/13-dummy.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/13-not-match-udev-property.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/14-dummy.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/14-match-udev-property.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/15-name-conflict-test.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/21-bond-802.3ad.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/21-bond-802.3ad.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/21-dummy-bond-slave.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/21-macvlan.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/21-macvtap.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/21-vlan-on-bond.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/21-vlan-on-bond.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/21-vlan-test1.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/21-vlan-test1.network.d/override.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/21-vlan.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/21-vlan.netdev.d/override.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/21-vlan.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/23-active-slave.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/23-bond199.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/23-emit-lldp.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/23-keep-master.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/23-primary-slave.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/24-keep-configuration-static.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/24-keep-configuration-yes.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/24-lldp.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/24-rps-cpu-disable.link \
  /usr/lib/systemd/tests/testdata/test-network/conf/24-rps-cpu-empty.link \
  /usr/lib/systemd/tests/testdata/test-network/conf/24-rps-cpu-invalid.link \
  /usr/lib/systemd/tests/testdata/test-network/conf/24-search-domain.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-6rd-tunnel.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-6rd.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-activation-policy.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-activation-policy.network.d/always-down.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-activation-policy.network.d/always-up.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-activation-policy.network.d/bound.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-activation-policy.network.d/down.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-activation-policy.network.d/manual.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-activation-policy.network.d/required-no.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-activation-policy.network.d/required-yes.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-activation-policy.network.d/up.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-address-ipv4acd-veth99.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-address-ipv4acd-veth99.network.d/conflict-address.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-address-link-section.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-address-peer-ipv4.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-address-static.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-address-static.network.d/10-many-address.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-address-static.network.d/10-override.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-address-static.network.d/20-clear-addresses.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-agent-bridge-port.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-agent-bridge.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-agent-bridge.network
```

Key output:

```text
systemd
```

---

<a id="step-18"></a>

## owners-011

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-agent-client-peer.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-agent-client.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-agent-server-peer.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-agent-veth-client.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-bareudp.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-batadv.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-bind-carrier.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-bond-active-backup-slave.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-bond-balanced-tlb.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-bond-fail-over-mac.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-bond-fail-over-mac.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-bond-property.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-bond-slave.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-bond.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-bond99.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-bootp-client.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-bridge-configure-without-carrier.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-bridge.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-bridge.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-bridge99-ignore-carrier-loss.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-bridge99.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-default.link \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client-allow-list.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client-allow-list.network.d/00-allow-list.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client-allow-list.network.d/10-deny-list.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client-anonymize.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client-fqdn-hostname.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client-gateway-onlink-implicit.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client-ipv4-only.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client-ipv4-use-routes-use-gateway.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client-ipv4-use-routes-use-gateway.network.d/use-dns-and-ntp-routes-False.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client-ipv4-use-routes-use-gateway.network.d/use-dns-and-ntp-routes-True.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client-ipv4-use-routes-use-gateway.network.d/use-gateway-False.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client-ipv4-use-routes-use-gateway.network.d/use-gateway-True.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client-ipv4-use-routes-use-gateway.network.d/use-routes-False.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client-ipv4-use-routes-use-gateway.network.d/use-routes-True.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client-ipv6-only-custom-client-identifier.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client-ipv6-only-mode.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client-ipv6-only.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client-keep-configuration-dynamic-on-stop.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client-keep-configuration-dynamic.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client-resolve-hook.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client-simple-hostname.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client-simple.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client-static-lease.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client-timezone-router.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client-use-dns-ipv4-and-ra.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client-use-dns-ipv4.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client-use-dns-no.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client-use-dns-yes.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client-vrf.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client-with-ipv4ll.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-pd-downstream-dummy97.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-pd-downstream-dummy98.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-pd-downstream-dummy99.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-pd-downstream-test1.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-pd-downstream-veth97-peer.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-pd-downstream-veth97.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-pd-downstream-veth98-peer.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-pd-downstream-veth98.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-relay-downstream.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-relay-upstream.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-relay.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-server-downstream.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-server-ipv6-only-mode.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-server-null-server-address.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-server-resolve-hook.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-server-static-hostname.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-server-static-lease.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-server-timezone-router.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-server-uplink.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-server-veth-peer.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-server.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp4-6rd-server.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp4-6rd-upstream.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp6pd-server.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp6pd-upstream-no-address.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp6pd-upstream-no-assign.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp6pd-upstream.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dummy.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dummy.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-erspan.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-erspan0-tunnel-local-any.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-erspan0-tunnel.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-erspan1-tunnel-local-any.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-erspan1-tunnel.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-erspan2-tunnel-local-any.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-erspan2-tunnel.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-fibrule-invert.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-fibrule-l3mdev.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-fibrule-port-range.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-fibrule-uidrange.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-fou-gre.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-fou-gretap.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-fou-ipip.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-fou-ipproto-gre.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-fou-ipproto-ipip.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-fou-sit.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-gateway-clear-routes.network
```

Key output:

```text
systemd
```

---

<a id="step-19"></a>

## owners-012

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-gateway-next-static.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-gateway-static.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-geneve.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-global-ipv6-privacy-extensions.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-gre-tunnel-any-any.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-gre-tunnel-local-any.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-gre-tunnel-remote-any.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-gre-tunnel.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-gretap-tunnel-local-any.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-gretap-tunnel.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-gretap.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-gretun.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-hsr.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-hsr.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ifb.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ip6gre-tunnel-any-any.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ip6gre-tunnel-local-any.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ip6gre-tunnel-remote-any.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ip6gre-tunnel.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ip6gretap-tunnel-local-any.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ip6gretap-tunnel.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ip6gretap.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ip6gretun.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ip6tnl-slaac.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ip6tnl-tunnel-external.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ip6tnl-tunnel-local-any.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ip6tnl-tunnel-local-slaac.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ip6tnl-tunnel-local-slaac.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ip6tnl-tunnel-remote-any.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ip6tnl-tunnel.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ip6tnl.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipip-tunnel-any-any.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipip-tunnel-independent-loopback.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipip-tunnel-independent.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipip-tunnel-local-any.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipip-tunnel-remote-any.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipip-tunnel.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipip.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipv4-proxy-arp-disabled.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipv4-proxy-arp.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipv6-address-label-section.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipv6-neigh-retrans-time-0s.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipv6-neigh-retrans-time-3s.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipv6-neigh-retrans-time-4s.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipv6-neigh-retrans-time-infinity.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipv6-neigh-retrans-time-invalid.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipv6-neigh-retrans-time-toobig.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipv6-prefix-veth-static-route.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipv6-prefix-veth-token-prefixstable-without-address.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipv6-prefix-veth-token-prefixstable.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipv6-prefix-veth-token-static.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipv6-prefix-veth.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipv6-prefix.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipv6-proxy-ndp.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipv6ra-prefix-client-deny-list.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipv6ra-prefix-client.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipv6ra-prefix.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipv6ra-uplink.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipvlan.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipvlan.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipvtap.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipvtap.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-isatap-tunnel.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-isatap.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-l2tp-dummy.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-l2tp-ip.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-l2tp-udp.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-l2tp.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-link-local-addressing-no.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-link-local-addressing-yes.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-link-section-unmanaged.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-macsec.key \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-macsec.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-macsec.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-macvlan.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-macvtap.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-neighbor-dummy.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-neighbor-dummy.network.d/10-step1.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-neighbor-dummy.network.d/10-step2.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-neighbor-dummy.network.d/10-step3.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-neighbor-ip.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-neighbor-ipv6.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-netdevsim.link \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-nexthop-1.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-nexthop-2.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-nexthop-dummy-1.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-nexthop-dummy-2.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-nexthop-nothing.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-nexthop-test1.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-nlmon.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-prefix-route-with-vrf.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-prefix-route-without-vrf.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-cake.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-clsact.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-codel.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-drr.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-ets.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-fq.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-fq_codel.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-fq_pie.network
```

Key output:

```text
systemd
```

---

<a id="step-20"></a>

## owners-013

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-gred.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-hhf.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-htb-fifo.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-ingress.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-mq.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-multiq.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-netem-compat.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-netem.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-pie.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-qfq.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-sfb.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-sfq.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-tbf.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-teql.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-route-congctl.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-route-ipv6-src.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-route-preferred-source.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-route-static-issue-35047.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-route-static-issue-35047.network.d/step1.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-route-static-issue-35047.network.d/step2.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-route-static-issue-37714.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-route-static-issue-40106-dummy.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-route-static-issue-40106-vlan.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-route-static-issue-40106-vlan.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-route-static-test1.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-route-static.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-route-via-ipv6.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-route-vrf.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-routing-policy-rule-dummy98.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-routing-policy-rule-manual.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-routing-policy-rule-reconfigure1.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-routing-policy-rule-reconfigure2.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-routing-policy-rule-test1.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-rps-cpu-0-1.link \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-rps-cpu-0-empty.link \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-rps-cpu-0-invalid.link \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-rps-cpu-0.link \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-rps-cpu-1.link \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-rps-cpu-all.link \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-rps-cpu-multi.link \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-sit-dhcp4.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-sit-dhcp4.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-sit-tunnel-any-any.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-sit-tunnel-local-any.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-sit-tunnel-remote-any.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-sit-tunnel.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-sit.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-sriov-udev.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-sriov.link \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-sriov.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-state-file-tests.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-sysctl-disable-ipv6.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-sysctl-mpls.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-sysctl.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-sysctl.network.d/25-ipv6-privacy-extensions.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-tap.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-test1.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-test1.network.d/configure-without-carrier.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-test1.network.d/ignore-carrier-loss-no.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-tun.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-tunnel-any-any.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-tunnel-local-any.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-tunnel-remote-any.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-tunnel.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-vcan.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-vcan98.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-vcan98.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-veth-bridge-captive.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-veth-bridge.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-veth-client-captive.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-veth-client.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-veth-client.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-veth-downstream-veth97.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-veth-downstream-veth98.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-veth-mtu.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-veth-peer-no-address.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-veth-peer.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-veth-router-captive.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-veth-router-captive.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-veth-router-high.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-veth-router-high.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-veth-router-hop-limit.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-veth-router-low.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-veth-router-low.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-veth-router.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-veth.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-vrf.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-vrf.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-vti-tunnel-any-any.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-vti-tunnel-local-any.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-vti-tunnel-remote-any.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-vti-tunnel.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-vti.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-vti6-tunnel-local-any.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-vti6-tunnel-remote-any.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-vti6-tunnel.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-vti6.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-vxcan.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-vxlan-external.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-vxlan-external.network
```

Key output:

```text
systemd
```

---

<a id="step-21"></a>

## owners-014

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-vxlan-independent.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-vxlan-ipv6.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-vxlan-ipv6.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-vxlan-local-slaac.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-vxlan-local-slaac.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-vxlan-test1.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-vxlan-veth99.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-vxlan.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-vxlan.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-wireguard-23-peers.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-wireguard-23-peers.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-wireguard-endpoint-peer0-cred.txt \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-wireguard-no-peer-private-key-cred.txt \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-wireguard-no-peer.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-wireguard-no-peer.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-wireguard-preshared-key-peer2-cred.txt \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-wireguard-preshared-key.txt \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-wireguard-private-key.txt \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-wireguard-public-key.txt \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-wireguard.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-wireguard.netdev.d/peer.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-wireguard.netdev.d/peer1.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-wireguard.netdev.d/peer2.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-wireguard.netdev.d/private-key.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-wireguard.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-wwan-ipv4v6.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-xfrm-independent.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-xfrm.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-xfrm.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/26-bridge-configure-without-carrier.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/26-bridge-issue-20373.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/26-bridge-mac-master.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/26-bridge-mac-slave.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/26-bridge-mac.link \
  /usr/lib/systemd/tests/testdata/test-network/conf/26-bridge-mac.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/26-bridge-mdb-master.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/26-bridge-mdb-slave.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/26-bridge-slave-interface-1.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/26-bridge-slave-interface-2.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/26-bridge-vlan-master-issue-20373.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/26-bridge-vlan-master.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/26-bridge-vlan-master.network.d/10-override.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/26-bridge-vlan-master.network.d/20-override.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/26-bridge-vlan-master.network.d/30-override.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/26-bridge-vlan-slave-issue-20373.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/26-bridge-vlan-slave.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/26-bridge-vlan-slave.network.d/10-override.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/26-bridge-vlan-slave.network.d/20-override.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/26-bridge-vlan-slave.network.d/30-override.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/26-bridge-vlan-tunnel.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/26-bridge.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/26-link-local-addressing-ipv6.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/26-macsec.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/26-netdev-link-local-addressing-yes.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/80-6rd-tunnel.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/85-static-ipv6.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/85-unmanaged.link \
  /usr/lib/systemd/tests/testdata/test-network/conf/isc-dhcpd-dhcp6pd-no-range.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/isc-dhcpd-dhcp6pd.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/mock-modem-manager.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/networkd-address-label.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/networkd-manage-foreign-nexthops-no.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/networkd-manage-foreign-routes-no.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/networkd-manage-foreign-rules-no.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/persist-leases-no.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/persist-leases-runtime.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/radvd/captive-portal.conf \
  /usr/lib/systemd/tests/testdata/test-network/systemd-networkd-tests.py \
  /usr/lib/systemd/tests/testdata/test-path-util/script.sh \
  /usr/lib/systemd/tests/testdata/test-path/basic.target \
  /usr/lib/systemd/tests/testdata/test-path/path-changed.path \
  /usr/lib/systemd/tests/testdata/test-path/path-changed.service \
  /usr/lib/systemd/tests/testdata/test-path/path-directorynotempty.path \
  /usr/lib/systemd/tests/testdata/test-path/path-directorynotempty.service \
  /usr/lib/systemd/tests/testdata/test-path/path-exists.path \
  /usr/lib/systemd/tests/testdata/test-path/path-exists.service \
  /usr/lib/systemd/tests/testdata/test-path/path-existsglob.path \
  /usr/lib/systemd/tests/testdata/test-path/path-existsglob.service \
  /usr/lib/systemd/tests/testdata/test-path/path-makedirectory.path \
  /usr/lib/systemd/tests/testdata/test-path/path-makedirectory.service \
  /usr/lib/systemd/tests/testdata/test-path/path-modified.path \
  /usr/lib/systemd/tests/testdata/test-path/path-modified.service \
  /usr/lib/systemd/tests/testdata/test-path/path-mycustomunit.service \
  /usr/lib/systemd/tests/testdata/test-path/path-unit.path \
  /usr/lib/systemd/tests/testdata/test-path/paths.target \
  /usr/lib/systemd/tests/testdata/test-path/sysinit.target \
  /usr/lib/systemd/tests/testdata/test-resolve/_443._tcp.fedoraproject.org.pkts \
  /usr/lib/systemd/tests/testdata/test-resolve/_openpgpkey.fedoraproject.org.pkts \
  '/usr/lib/systemd/tests/testdata/test-resolve/com~20200417.pkts' \
  /usr/lib/systemd/tests/testdata/test-resolve/fake-caa.pkts \
  /usr/lib/systemd/tests/testdata/test-resolve/fedoraproject.org.pkts \
  /usr/lib/systemd/tests/testdata/test-resolve/gandi.net.pkts \
  '/usr/lib/systemd/tests/testdata/test-resolve/google.com~20160131.pkts' \
  '/usr/lib/systemd/tests/testdata/test-resolve/google.com~20200417.pkts' \
  /usr/lib/systemd/tests/testdata/test-resolve/kyhwana.org.pkts \
  '/usr/lib/systemd/tests/testdata/test-resolve/michigan.gov~20200417.pkts' \
  '/usr/lib/systemd/tests/testdata/test-resolve/org~20200417.pkts' \
  /usr/lib/systemd/tests/testdata/test-resolve/root.pkts \
  /usr/lib/systemd/tests/testdata/test-resolve/selfsigned.cert \
  /usr/lib/systemd/tests/testdata/test-resolve/selfsigned.key
```

Key output:

```text
systemd
```

---

<a id="step-22"></a>

## owners-015

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/lib/systemd/tests/testdata/test-resolve/sw1a1aa-sw1a2aa-sw1a2ab-sw1a2ac.find.me.uk.pkts \
  /usr/lib/systemd/tests/testdata/test-resolve/teamits.com.pkts \
  '/usr/lib/systemd/tests/testdata/test-resolve/vdwaa.nl~20200417.pkts' \
  /usr/lib/systemd/tests/testdata/test-resolve/zbyszek@fedoraproject.org.pkts \
  /usr/lib/systemd/tests/testdata/test-sched-prio/sched_ext_ok.service \
  /usr/lib/systemd/tests/testdata/test-sched-prio/sched_idle_bad.service \
  /usr/lib/systemd/tests/testdata/test-sched-prio/sched_idle_ok.service \
  /usr/lib/systemd/tests/testdata/test-sched-prio/sched_rr_bad.service \
  /usr/lib/systemd/tests/testdata/test-sched-prio/sched_rr_change.service \
  /usr/lib/systemd/tests/testdata/test-sched-prio/sched_rr_ok.service \
  /usr/lib/systemd/tests/testdata/test-sysusers/inline.expected-group \
  /usr/lib/systemd/tests/testdata/test-sysusers/inline.expected-passwd \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-00-basic.expected-group \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-00-basic.expected-passwd \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-00-basic.input \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-1.expected-group \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-1.expected-passwd \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-1.input \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-10.expected-group \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-10.expected-passwd \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-10.input \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-11.expected-group \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-11.expected-passwd \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-11.initial-group \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-11.initial-passwd \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-11.input \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-12.expected-group \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-12.expected-passwd \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-12.initial-group \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-12.initial-passwd \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-12.input \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-13.expected-group \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-13.expected-passwd \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-13.input \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-14.expected-group \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-14.expected-passwd \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-14.initial-group \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-14.input \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-15.expected-group \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-15.expected-passwd \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-15.initial-passwd \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-15.input \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-16.expected-group \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-16.expected-passwd \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-16.input \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-17.expected-group \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-17.expected-passwd \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-17.initial-group \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-17.initial-gshadow \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-17.initial-passwd \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-17.input \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-18.expected-group \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-18.expected-passwd \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-18.initial-shadow \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-18.input \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-2.expected-group \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-2.expected-passwd \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-2.input \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-3.expected-group \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-3.expected-passwd \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-3.input \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-4.expected-group \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-4.expected-passwd \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-4.input \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-5.expected-group \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-5.expected-passwd \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-5.input \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-6.expected-group \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-6.expected-passwd \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-6.input \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-7.expected-group \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-7.expected-passwd \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-7.input \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-8.expected-group \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-8.expected-passwd \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-8.input \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-9.expected-group \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-9.expected-passwd \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-9.input \
  /usr/lib/systemd/tests/testdata/test-sysusers/unhappy-1.expected-err \
  /usr/lib/systemd/tests/testdata/test-sysusers/unhappy-1.input \
  /usr/lib/systemd/tests/testdata/test-sysusers/unhappy-2.expected-err \
  /usr/lib/systemd/tests/testdata/test-sysusers/unhappy-2.input \
  /usr/lib/systemd/tests/testdata/test-sysusers/unhappy-3.expected-err \
  /usr/lib/systemd/tests/testdata/test-sysusers/unhappy-3.input \
  /usr/lib/systemd/tests/testdata/test-umount/empty.mountinfo \
  /usr/lib/systemd/tests/testdata/test-umount/example.swaps \
  /usr/lib/systemd/tests/testdata/test-umount/garbled.mountinfo \
  /usr/lib/systemd/tests/testdata/test-umount/rhbug-1554943.mountinfo \
  /usr/lib/systemd/tests/testdata/units/TEST-01-BASIC.service \
  /usr/lib/systemd/tests/testdata/units/TEST-01-BASIC.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-02-UNITTESTS.service \
  /usr/lib/systemd/tests/testdata/units/TEST-02-UNITTESTS.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-03-JOBS.service \
  /usr/lib/systemd/tests/testdata/units/TEST-03-JOBS.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.LogFilterPatterns.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.SYSTEMD_JOURNAL_COMPRESS.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.bsod.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.cat.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.corrupted-journals.sh
```

Key output:

```text
systemd
```

---

<a id="step-23"></a>

## owners-016

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.fss.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.invocation.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.journal-append.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.journal-corrupt.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.journal-gatewayd.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.journal-remote.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.journal.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.journalctl-metrics.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.journalctl-varlink.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.reload.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.service \
  /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.stopped-socket-activation.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.stream-restore.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-05-RLIMITS.effective-limit.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-05-RLIMITS.rlimit.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-05-RLIMITS.service \
  /usr/lib/systemd/tests/testdata/units/TEST-05-RLIMITS.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-06-SELINUX.service \
  /usr/lib/systemd/tests/testdata/units/TEST-06-SELINUX.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.DeferReactivation.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.alias-corruption.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.alias-rename.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.attach_processes.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.concurrency.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.delegate-namespaces.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.exec-context.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.exec-deserialization.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.exec-timestamps.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.issue-14566.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.issue-16115.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.issue-1981.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.issue-2467.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.issue-27953.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.issue-30412.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.issue-3166.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.issue-3171.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.issue-31752.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.issue-33672.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.issue-34104.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.issue-35882.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.issue-38320.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.issue-40916.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.issue-43645.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.issue-43700.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.main-PID-change.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.mask.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.mount-invalid-chars.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.mqueue-ownership.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.multi-units-transaction.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.nft.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.poll-limit.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.pr-31351.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.prefix-shell.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.private-bpf.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.private-network.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.private-pids.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.private-users.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.protect-control-groups.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.protect-hostname.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.quota.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.reload-count.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.reloading-signal.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.service \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.socket-defer.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.socket-final-sigterm.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.socket-max-connection.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.socket-on-failure.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.socket-pass-fds.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.start-limit.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.startv.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.subgroup-kill.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.thp-disable.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.transaction-collect-garbage.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.transient-unit-container.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.transient.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.type-exec-parallel.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.user-namespace-path.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.working-directory.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-08-INITRD.service \
  /usr/lib/systemd/tests/testdata/units/TEST-08-INITRD.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-09-REBOOT.journal.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-09-REBOOT.service \
  /usr/lib/systemd/tests/testdata/units/TEST-09-REBOOT.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-10-MOUNT.service \
  /usr/lib/systemd/tests/testdata/units/TEST-10-MOUNT.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-13-NSPAWN.importctl.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-13-NSPAWN.machined.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-13-NSPAWN.nspawn-oci.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-13-NSPAWN.nspawn.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-13-NSPAWN.nss-mymachines.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-13-NSPAWN.pull-oci.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-13-NSPAWN.service \
  /usr/lib/systemd/tests/testdata/units/TEST-13-NSPAWN.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-13-NSPAWN.unpriv.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-15-DROPIN.service \
  /usr/lib/systemd/tests/testdata/units/TEST-15-DROPIN.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-16-EXTEND-TIMEOUT.service \
  /usr/lib/systemd/tests/testdata/units/TEST-16-EXTEND-TIMEOUT.sh
```

Key output:

```text
systemd
```

---

<a id="step-24"></a>

## owners-017

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.IMPORT.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.SYSTEMD_ALIAS.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.SYSTEMD_WANTS-escape.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.SYSTEMD_WANTS.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.SYSTEMD_WANTS_vs_StopWhenUnneeded.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.TAG.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.buffer-size.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.credentials.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.database.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.diskseq.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.failed-event.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.global-property.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.hwdb.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.irq-affinity.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.issue-43442.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.link-property.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.loop-own.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.netif-INTERFACE-property.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.netif-altname.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.owner-and-mode.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.queued-events-serialization.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.rename-netif.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.sanity-check.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.service \
  /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.symlink-query.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.verify.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.watch.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-18-FAILUREACTION.service \
  /usr/lib/systemd/tests/testdata/units/TEST-18-FAILUREACTION.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-19-CGROUP.ExitType-cgroup.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-19-CGROUP.IPAddressAllow-Deny.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-19-CGROUP.SocketBindAllow-Deny.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-19-CGROUP.abort-on-cgroup-creation-failure.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-19-CGROUP.cleanup-slice.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-19-CGROUP.delegate.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-19-CGROUP.keyed-properties.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-19-CGROUP.service \
  /usr/lib/systemd/tests/testdata/units/TEST-19-CGROUP.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-19-CGROUP.tasks-max-scale.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-21-DFUZZER.service \
  /usr/lib/systemd/tests/testdata/units/TEST-21-DFUZZER.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.01.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.02.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.03.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.04.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.05.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.06.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.07.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.08.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.09.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.10.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.11.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.12.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.13.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.14.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.15.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.16.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.17.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.18.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.19.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.20.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.21.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.22.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.23.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.service \
  /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.ExecReload.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.ExecStopPost.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.ExtraFileDescriptors.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.JoinsNamespaceOf.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.RuntimeDirectory.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.StandardOutput.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.Upholds.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.clean-unit.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.exec-command-ex.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.oneshot-restart.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.openfile.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.percentj-wantedby.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.runtime-bind-paths.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.service \
  /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.start-stop-no-reload.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.statedir.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.success-failure.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.type-exec.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.utmp.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.verify-unit-files.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.whoami.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-24-CRYPTSETUP.service \
  /usr/lib/systemd/tests/testdata/units/TEST-24-CRYPTSETUP.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-25-IMPORT.service \
  /usr/lib/systemd/tests/testdata/units/TEST-25-IMPORT.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-26-SYSTEMCTL.service \
  /usr/lib/systemd/tests/testdata/units/TEST-26-SYSTEMCTL.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-29-PORTABLE.directory.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-29-PORTABLE.image.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-29-PORTABLE.service \
  /usr/lib/systemd/tests/testdata/units/TEST-29-PORTABLE.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-29-PORTABLE.user.sh
```

Key output:

```text
systemd
```

---

<a id="step-25"></a>

## owners-018

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/lib/systemd/tests/testdata/units/TEST-30-ONCLOCKCHANGE.service \
  /usr/lib/systemd/tests/testdata/units/TEST-30-ONCLOCKCHANGE.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-31-DEVICE-ENUMERATION.service \
  /usr/lib/systemd/tests/testdata/units/TEST-31-DEVICE-ENUMERATION.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-32-OOMPOLICY.service \
  /usr/lib/systemd/tests/testdata/units/TEST-32-OOMPOLICY.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-34-DYNAMICUSERMIGRATE.service \
  /usr/lib/systemd/tests/testdata/units/TEST-34-DYNAMICUSERMIGRATE.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-35-LOGIN.service \
  /usr/lib/systemd/tests/testdata/units/TEST-35-LOGIN.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-36-NUMAPOLICY.service \
  /usr/lib/systemd/tests/testdata/units/TEST-36-NUMAPOLICY.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-38-FREEZER.service \
  /usr/lib/systemd/tests/testdata/units/TEST-38-FREEZER.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-43-PRIVATEUSER-UNPRIV.service \
  /usr/lib/systemd/tests/testdata/units/TEST-43-PRIVATEUSER-UNPRIV.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-44-LOG-NAMESPACE.service \
  /usr/lib/systemd/tests/testdata/units/TEST-44-LOG-NAMESPACE.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-45-TIMEDATE.service \
  /usr/lib/systemd/tests/testdata/units/TEST-45-TIMEDATE.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-46-HOMED.service \
  /usr/lib/systemd/tests/testdata/units/TEST-46-HOMED.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-50-DISSECT.DDI.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-50-DISSECT.dissect.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-50-DISSECT.encrypted.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-50-DISSECT.mountfsd.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-50-DISSECT.service \
  /usr/lib/systemd/tests/testdata/units/TEST-50-DISSECT.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-50-DISSECT.sysext.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-50-DISSECT.usr-gpt-auto-generator.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-52-HONORFIRSTSHUTDOWN.service \
  /usr/lib/systemd/tests/testdata/units/TEST-52-HONORFIRSTSHUTDOWN.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-53-TIMER.RandomizedDelaySec-persistent.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-53-TIMER.RandomizedDelaySec-reload.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-53-TIMER.clock-change.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-53-TIMER.issue-16347.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-53-TIMER.restart-trigger.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-53-TIMER.service \
  /usr/lib/systemd/tests/testdata/units/TEST-53-TIMER.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-54-CREDS.service \
  /usr/lib/systemd/tests/testdata/units/TEST-54-CREDS.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-55-OOMD.service \
  /usr/lib/systemd/tests/testdata/units/TEST-55-OOMD.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-58-REPART.service \
  /usr/lib/systemd/tests/testdata/units/TEST-58-REPART.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-59-RELOADING-RESTART.service \
  /usr/lib/systemd/tests/testdata/units/TEST-59-RELOADING-RESTART.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-60-MOUNT-RATELIMIT.service \
  /usr/lib/systemd/tests/testdata/units/TEST-60-MOUNT-RATELIMIT.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-62-RESTRICT-IFACES.service \
  /usr/lib/systemd/tests/testdata/units/TEST-62-RESTRICT-IFACES.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-63-PATH.service \
  /usr/lib/systemd/tests/testdata/units/TEST-63-PATH.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-64-UDEV-STORAGE-btrfs_basic.service \
  /usr/lib/systemd/tests/testdata/units/TEST-64-UDEV-STORAGE-iscsi_lvm.service \
  /usr/lib/systemd/tests/testdata/units/TEST-64-UDEV-STORAGE-long_sysfs_path.service \
  /usr/lib/systemd/tests/testdata/units/TEST-64-UDEV-STORAGE-lvm_basic.service \
  /usr/lib/systemd/tests/testdata/units/TEST-64-UDEV-STORAGE-mdadm_basic.service \
  /usr/lib/systemd/tests/testdata/units/TEST-64-UDEV-STORAGE-mdadm_lvm.service \
  /usr/lib/systemd/tests/testdata/units/TEST-64-UDEV-STORAGE-multipath_basic_failover.service \
  /usr/lib/systemd/tests/testdata/units/TEST-64-UDEV-STORAGE-nvme_basic.service \
  /usr/lib/systemd/tests/testdata/units/TEST-64-UDEV-STORAGE-nvme_subsystem.service \
  /usr/lib/systemd/tests/testdata/units/TEST-64-UDEV-STORAGE-simultaneous_events.service \
  /usr/lib/systemd/tests/testdata/units/TEST-64-UDEV-STORAGE-virtio_scsi_basic.service \
  /usr/lib/systemd/tests/testdata/units/TEST-64-UDEV-STORAGE-virtio_scsi_identically_named_partitions.service \
  /usr/lib/systemd/tests/testdata/units/TEST-64-UDEV-STORAGE.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-65-ANALYZE.service \
  /usr/lib/systemd/tests/testdata/units/TEST-65-ANALYZE.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-66-DEVICE-ISOLATION.service \
  /usr/lib/systemd/tests/testdata/units/TEST-66-DEVICE-ISOLATION.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-67-INTEGRITY.service \
  /usr/lib/systemd/tests/testdata/units/TEST-67-INTEGRITY.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-68-PROPAGATE-EXIT-STATUS.service \
  /usr/lib/systemd/tests/testdata/units/TEST-68-PROPAGATE-EXIT-STATUS.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-69-SHUTDOWN.py \
  /usr/lib/systemd/tests/testdata/units/TEST-69-SHUTDOWN.service \
  /usr/lib/systemd/tests/testdata/units/TEST-70-TPM2.creds.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-70-TPM2.cryptenroll.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-70-TPM2.cryptsetup-measure.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-70-TPM2.cryptsetup.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-70-TPM2.measure.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-70-TPM2.nvpcr.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-70-TPM2.pcrextend.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-70-TPM2.pcrlock.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-70-TPM2.report-sign.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-70-TPM2.service \
  /usr/lib/systemd/tests/testdata/units/TEST-70-TPM2.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-70-TPM2.tpm2-setup.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-71-HOSTNAME.service \
  /usr/lib/systemd/tests/testdata/units/TEST-71-HOSTNAME.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-72-SYSUPDATE.service \
  /usr/lib/systemd/tests/testdata/units/TEST-72-SYSUPDATE.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-73-LOCALE.service \
  /usr/lib/systemd/tests/testdata/units/TEST-73-LOCALE.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.ask-password.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.battery-check.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.busctl.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.capsule.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.cgls.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.cgtop.sh
```

Key output:

```text
systemd
```

---

<a id="step-26"></a>

## owners-019

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.delta.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.detect-virt.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.escape.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.firstboot.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.id128.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.imds.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.introspect-cli.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.keyutil.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.machine-id-setup.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.machine-tags.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.mount.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.mute-console.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.network-generator.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.networkctl.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.path.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.pty-forward.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.report.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.run.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.sbsign.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.service \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.socket-activate.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.socket-proxyd.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.socket-xattr.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.ssh.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.sysusers.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.userdbctl.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.varlinkctl-job.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.varlinkctl-list-sockets.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.varlinkctl-metrics.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.varlinkctl-network.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.varlinkctl-unit.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.varlinkctl.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.vpick.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-75-RESOLVED.service \
  /usr/lib/systemd/tests/testdata/units/TEST-75-RESOLVED.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-78-SIGQUEUE.service \
  /usr/lib/systemd/tests/testdata/units/TEST-78-SIGQUEUE.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-79-PRESSURE.service \
  /usr/lib/systemd/tests/testdata/units/TEST-79-PRESSURE.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-80-NOTIFYACCESS.service \
  /usr/lib/systemd/tests/testdata/units/TEST-80-NOTIFYACCESS.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-81-GENERATORS.debug-generator.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-81-GENERATORS.environment-d-generator.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-81-GENERATORS.fstab-generator.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-81-GENERATORS.getty-generator.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-81-GENERATORS.run-generator.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-81-GENERATORS.service \
  /usr/lib/systemd/tests/testdata/units/TEST-81-GENERATORS.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-81-GENERATORS.system-update-generator.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-82-SOFTREBOOT.service \
  /usr/lib/systemd/tests/testdata/units/TEST-82-SOFTREBOOT.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-84-STORAGETM.service \
  /usr/lib/systemd/tests/testdata/units/TEST-84-STORAGETM.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-NetworkctlTests.service \
  /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-NetworkdBondTests.service \
  /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-NetworkdBridgeTests.service \
  /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-NetworkdDHCPClientTests.service \
  /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-NetworkdDHCPPDTests.service \
  /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-NetworkdDHCPServerRelayAgentTests.service \
  /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-NetworkdDHCPServerTests.service \
  /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-NetworkdIPv6PrefixTests.service \
  /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-NetworkdL2TPTests.service \
  /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-NetworkdLLDPTests.service \
  /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-NetworkdMTUTests.service \
  /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-NetworkdMatchTests.service \
  /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-NetworkdNetDevTests.service \
  /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-NetworkdNetworkTests.service \
  /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-NetworkdRATests.service \
  /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-NetworkdSRIOVTests.service \
  /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-NetworkdStateFileTests.service \
  /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-NetworkdSysctlTest.service \
  /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-NetworkdTCTests.service \
  /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-NetworkdWWANTests.service \
  /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-WaitOnlineTests.service \
  /usr/lib/systemd/tests/testdata/units/TEST-86-MULTI-PROFILE-UKI.service \
  /usr/lib/systemd/tests/testdata/units/TEST-86-MULTI-PROFILE-UKI.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-87-AUX-UTILS-VM.bind-volume.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-87-AUX-UTILS-VM.bootctl.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-87-AUX-UTILS-VM.coredump.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-87-AUX-UTILS-VM.detect-virt.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-87-AUX-UTILS-VM.modules-load.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-87-AUX-UTILS-VM.mount.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-87-AUX-UTILS-VM.pstore.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-87-AUX-UTILS-VM.replace-storage.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-87-AUX-UTILS-VM.service \
  /usr/lib/systemd/tests/testdata/units/TEST-87-AUX-UTILS-VM.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-87-AUX-UTILS-VM.storagectl.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-87-AUX-UTILS-VM.sysctl.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-87-AUX-UTILS-VM.sysinstall.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-87-AUX-UTILS-VM.validatefs.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-87-AUX-UTILS-VM.vmspawn-drives.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-87-AUX-UTILS-VM.vmspawn-nvram.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-87-AUX-UTILS-VM.vmspawn.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-88-UPGRADE.service \
  /usr/lib/systemd/tests/testdata/units/TEST-88-UPGRADE.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-89-RESOLVED-MDNS.service \
  /usr/lib/systemd/tests/testdata/units/TEST-89-RESOLVED-MDNS.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-90-RESTRICT-FSACCESS-dm-verity-keyring.service \
  /usr/lib/systemd/tests/testdata/units/TEST-90-RESTRICT-FSACCESS-enforce.service
```

Key output:

```text
systemd
```

---

<a id="step-27"></a>

## owners-020

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/lib/systemd/tests/testdata/units/TEST-90-RESTRICT-FSACCESS.config.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-90-RESTRICT-FSACCESS.dm-verity-keyring.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-90-RESTRICT-FSACCESS.enforce.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-90-RESTRICT-FSACCESS.service \
  /usr/lib/systemd/tests/testdata/units/TEST-90-RESTRICT-FSACCESS.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-91-LIVEUPDATE.service \
  /usr/lib/systemd/tests/testdata/units/TEST-91-LIVEUPDATE.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-92-TPM2-SWTPM.service \
  /usr/lib/systemd/tests/testdata/units/TEST-92-TPM2-SWTPM.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-93-CLONESETUP.service \
  /usr/lib/systemd/tests/testdata/units/TEST-93-CLONESETUP.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-94-COCO.service \
  /usr/lib/systemd/tests/testdata/units/TEST-94-COCO.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-95-DBUS-RECONNECT.service \
  /usr/lib/systemd/tests/testdata/units/TEST-95-DBUS-RECONNECT.sh \
  /usr/lib/systemd/tests/testdata/units/autorelabel.service \
  /usr/lib/systemd/tests/testdata/units/generator-utils.sh \
  /usr/lib/systemd/tests/testdata/units/post.sh \
  /usr/lib/systemd/tests/testdata/units/test-control.sh \
  /usr/lib/systemd/tests/testdata/units/util.sh \
  /usr/lib/systemd/tests/unit-tests/manual/test-acd \
  /usr/lib/systemd/tests/unit-tests/manual/test-ask-password-api \
  /usr/lib/systemd/tests/unit-tests/manual/test-bpf-restrict-fsaccess \
  /usr/lib/systemd/tests/unit-tests/manual/test-bus-benchmark \
  /usr/lib/systemd/tests/unit-tests/manual/test-chase-manual \
  /usr/lib/systemd/tests/unit-tests/manual/test-coredump-stacktrace \
  /usr/lib/systemd/tests/unit-tests/manual/test-coredump-vacuum \
  /usr/lib/systemd/tests/unit-tests/manual/test-dbus-name-holder \
  /usr/lib/systemd/tests/unit-tests/manual/test-display-quota \
  /usr/lib/systemd/tests/unit-tests/manual/test-dnssec-complex \
  /usr/lib/systemd/tests/unit-tests/manual/test-fdstore \
  /usr/lib/systemd/tests/unit-tests/manual/test-homectl-prompts \
  /usr/lib/systemd/tests/unit-tests/manual/test-homed-regression-31896 \
  /usr/lib/systemd/tests/unit-tests/manual/test-hostname-pick-word \
  /usr/lib/systemd/tests/unit-tests/manual/test-inhibit \
  /usr/lib/systemd/tests/unit-tests/manual/test-install \
  /usr/lib/systemd/tests/unit-tests/manual/test-ipv4ll-manual \
  /usr/lib/systemd/tests/unit-tests/manual/test-journal-append \
  /usr/lib/systemd/tests/unit-tests/manual/test-journal-dump \
  /usr/lib/systemd/tests/unit-tests/manual/test-luo \
  /usr/lib/systemd/tests/unit-tests/manual/test-modem-manager-mock \
  /usr/lib/systemd/tests/unit-tests/manual/test-ndisc-send \
  /usr/lib/systemd/tests/unit-tests/manual/test-netlink-manual \
  /usr/lib/systemd/tests/unit-tests/manual/test-nft-set \
  /usr/lib/systemd/tests/unit-tests/manual/test-ns \
  /usr/lib/systemd/tests/unit-tests/manual/test-qcow2 \
  /usr/lib/systemd/tests/unit-tests/manual/test-reread-partition-table-manual \
  /usr/lib/systemd/tests/unit-tests/manual/test-resolved-dummy-server \
  /usr/lib/systemd/tests/unit-tests/manual/test-session-properties \
  /usr/lib/systemd/tests/unit-tests/manual/test-shift-uid \
  /usr/lib/systemd/tests/unit-tests/manual/test-sleep \
  /usr/lib/systemd/tests/unit-tests/manual/test-tar \
  /usr/lib/systemd/tests/unit-tests/manual/test-thp \
  /usr/lib/systemd/tests/unit-tests/manual/test-udev-rule-runner \
  /usr/lib/systemd/tests/unit-tests/sys-script.py \
  /usr/lib/systemd/tests/unit-tests/test-acl-util \
  /usr/lib/systemd/tests/unit-tests/test-af-list \
  /usr/lib/systemd/tests/unit-tests/test-alloc-util \
  /usr/lib/systemd/tests/unit-tests/test-architecture \
  /usr/lib/systemd/tests/unit-tests/test-argv-util \
  /usr/lib/systemd/tests/unit-tests/test-arphrd-util \
  /usr/lib/systemd/tests/unit-tests/test-ask-password-agent \
  /usr/lib/systemd/tests/unit-tests/test-async \
  /usr/lib/systemd/tests/unit-tests/test-audit-type \
  /usr/lib/systemd/tests/unit-tests/test-audit-util \
  /usr/lib/systemd/tests/unit-tests/test-barrier \
  /usr/lib/systemd/tests/unit-tests/test-battery-capacity \
  /usr/lib/systemd/tests/unit-tests/test-bcd \
  /usr/lib/systemd/tests/unit-tests/test-binfmt-util \
  /usr/lib/systemd/tests/unit-tests/test-bitfield \
  /usr/lib/systemd/tests/unit-tests/test-bitmap \
  /usr/lib/systemd/tests/unit-tests/test-blockdev-util \
  /usr/lib/systemd/tests/unit-tests/test-boot-timestamps \
  /usr/lib/systemd/tests/unit-tests/test-bootspec \
  /usr/lib/systemd/tests/unit-tests/test-bootspec-util \
  /usr/lib/systemd/tests/unit-tests/test-bpf-devices \
  /usr/lib/systemd/tests/unit-tests/test-bpf-firewall \
  /usr/lib/systemd/tests/unit-tests/test-bpf-foreign-programs \
  /usr/lib/systemd/tests/unit-tests/test-bpf-restrict-fs \
  /usr/lib/systemd/tests/unit-tests/test-btrfs \
  /usr/lib/systemd/tests/unit-tests/test-build-path \
  /usr/lib/systemd/tests/unit-tests/test-bus-address \
  /usr/lib/systemd/tests/unit-tests/test-bus-chat \
  /usr/lib/systemd/tests/unit-tests/test-bus-cleanup \
  /usr/lib/systemd/tests/unit-tests/test-bus-creds \
  /usr/lib/systemd/tests/unit-tests/test-bus-error \
  /usr/lib/systemd/tests/unit-tests/test-bus-fiber \
  /usr/lib/systemd/tests/unit-tests/test-bus-introspect \
  /usr/lib/systemd/tests/unit-tests/test-bus-marshal \
  /usr/lib/systemd/tests/unit-tests/test-bus-match \
  /usr/lib/systemd/tests/unit-tests/test-bus-objects \
  /usr/lib/systemd/tests/unit-tests/test-bus-peersockaddr \
  /usr/lib/systemd/tests/unit-tests/test-bus-queue-ref-cycle \
  /usr/lib/systemd/tests/unit-tests/test-bus-server \
  /usr/lib/systemd/tests/unit-tests/test-bus-signature \
  /usr/lib/systemd/tests/unit-tests/test-bus-track \
  /usr/lib/systemd/tests/unit-tests/test-bus-unit-util \
  /usr/lib/systemd/tests/unit-tests/test-bus-util \
  /usr/lib/systemd/tests/unit-tests/test-bus-vtable \
  /usr/lib/systemd/tests/unit-tests/test-bus-vtable-cc
```

Key output:

```text
systemd
```

---

<a id="step-28"></a>

## owners-021

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/lib/systemd/tests/unit-tests/test-bus-watch-bind \
  /usr/lib/systemd/tests/unit-tests/test-busctl-introspect \
  /usr/lib/systemd/tests/unit-tests/test-calendarspec \
  /usr/lib/systemd/tests/unit-tests/test-capability-list \
  /usr/lib/systemd/tests/unit-tests/test-capability-util \
  /usr/lib/systemd/tests/unit-tests/test-catalog \
  /usr/lib/systemd/tests/unit-tests/test-cgroup-cpu \
  /usr/lib/systemd/tests/unit-tests/test-cgroup-mask \
  /usr/lib/systemd/tests/unit-tests/test-cgroup-setup \
  /usr/lib/systemd/tests/unit-tests/test-cgroup-util \
  /usr/lib/systemd/tests/unit-tests/test-chase \
  /usr/lib/systemd/tests/unit-tests/test-chid \
  /usr/lib/systemd/tests/unit-tests/test-chid-match \
  /usr/lib/systemd/tests/unit-tests/test-chown-rec \
  /usr/lib/systemd/tests/unit-tests/test-clock \
  /usr/lib/systemd/tests/unit-tests/test-color-util \
  /usr/lib/systemd/tests/unit-tests/test-compare-operator \
  /usr/lib/systemd/tests/unit-tests/test-compare-versions.sh \
  /usr/lib/systemd/tests/unit-tests/test-compress \
  /usr/lib/systemd/tests/unit-tests/test-compress-benchmark \
  /usr/lib/systemd/tests/unit-tests/test-condition \
  /usr/lib/systemd/tests/unit-tests/test-conf-files \
  /usr/lib/systemd/tests/unit-tests/test-conf-parser \
  /usr/lib/systemd/tests/unit-tests/test-copy \
  /usr/lib/systemd/tests/unit-tests/test-core-unit \
  /usr/lib/systemd/tests/unit-tests/test-coredump-util \
  /usr/lib/systemd/tests/unit-tests/test-cpu-set-util \
  /usr/lib/systemd/tests/unit-tests/test-creds \
  /usr/lib/systemd/tests/unit-tests/test-crypto-util \
  /usr/lib/systemd/tests/unit-tests/test-curl-util \
  /usr/lib/systemd/tests/unit-tests/test-daemon \
  /usr/lib/systemd/tests/unit-tests/test-data-fd-util \
  /usr/lib/systemd/tests/unit-tests/test-date \
  /usr/lib/systemd/tests/unit-tests/test-dev-setup \
  /usr/lib/systemd/tests/unit-tests/test-device-nodes \
  /usr/lib/systemd/tests/unit-tests/test-device-util \
  /usr/lib/systemd/tests/unit-tests/test-devnum-util \
  /usr/lib/systemd/tests/unit-tests/test-dhcp-client \
  /usr/lib/systemd/tests/unit-tests/test-dhcp-client-id \
  /usr/lib/systemd/tests/unit-tests/test-dhcp-duid \
  /usr/lib/systemd/tests/unit-tests/test-dhcp-message \
  /usr/lib/systemd/tests/unit-tests/test-dhcp-relay \
  /usr/lib/systemd/tests/unit-tests/test-dhcp-server \
  /usr/lib/systemd/tests/unit-tests/test-dhcp6-client \
  /usr/lib/systemd/tests/unit-tests/test-dirent-util \
  /usr/lib/systemd/tests/unit-tests/test-dlopen-so \
  /usr/lib/systemd/tests/unit-tests/test-dns-answer \
  /usr/lib/systemd/tests/unit-tests/test-dns-browse-services \
  /usr/lib/systemd/tests/unit-tests/test-dns-cache \
  /usr/lib/systemd/tests/unit-tests/test-dns-domain \
  /usr/lib/systemd/tests/unit-tests/test-dns-packet \
  /usr/lib/systemd/tests/unit-tests/test-dns-packet-append \
  /usr/lib/systemd/tests/unit-tests/test-dns-packet-extract \
  /usr/lib/systemd/tests/unit-tests/test-dns-query \
  /usr/lib/systemd/tests/unit-tests/test-dns-question \
  /usr/lib/systemd/tests/unit-tests/test-dns-rr \
  /usr/lib/systemd/tests/unit-tests/test-dns-scope \
  /usr/lib/systemd/tests/unit-tests/test-dns-search-domain \
  /usr/lib/systemd/tests/unit-tests/test-dns-server \
  /usr/lib/systemd/tests/unit-tests/test-dns-stub \
  /usr/lib/systemd/tests/unit-tests/test-dns-synthesize \
  /usr/lib/systemd/tests/unit-tests/test-dns-transaction \
  /usr/lib/systemd/tests/unit-tests/test-dns-zone \
  /usr/lib/systemd/tests/unit-tests/test-dnssec \
  /usr/lib/systemd/tests/unit-tests/test-dnssec-crypto \
  /usr/lib/systemd/tests/unit-tests/test-efi-string \
  /usr/lib/systemd/tests/unit-tests/test-ellipsize \
  /usr/lib/systemd/tests/unit-tests/test-emergency-action \
  /usr/lib/systemd/tests/unit-tests/test-engine \
  /usr/lib/systemd/tests/unit-tests/test-env-file \
  /usr/lib/systemd/tests/unit-tests/test-env-util \
  /usr/lib/systemd/tests/unit-tests/test-errno-list \
  /usr/lib/systemd/tests/unit-tests/test-errno-util \
  /usr/lib/systemd/tests/unit-tests/test-escape \
  /usr/lib/systemd/tests/unit-tests/test-ether-addr-util \
  /usr/lib/systemd/tests/unit-tests/test-event \
  /usr/lib/systemd/tests/unit-tests/test-event-future \
  /usr/lib/systemd/tests/unit-tests/test-exec-directory \
  /usr/lib/systemd/tests/unit-tests/test-exec-util \
  /usr/lib/systemd/tests/unit-tests/test-execute \
  /usr/lib/systemd/tests/unit-tests/test-execve \
  /usr/lib/systemd/tests/unit-tests/test-exit-status \
  /usr/lib/systemd/tests/unit-tests/test-extract-word \
  /usr/lib/systemd/tests/unit-tests/test-fd-util \
  /usr/lib/systemd/tests/unit-tests/test-fdset \
  /usr/lib/systemd/tests/unit-tests/test-fiber \
  /usr/lib/systemd/tests/unit-tests/test-fiber-io \
  /usr/lib/systemd/tests/unit-tests/test-fiber-ops \
  /usr/lib/systemd/tests/unit-tests/test-fido-id-desc \
  /usr/lib/systemd/tests/unit-tests/test-fiemap \
  /usr/lib/systemd/tests/unit-tests/test-fileio \
  /usr/lib/systemd/tests/unit-tests/test-firewall-util \
  /usr/lib/systemd/tests/unit-tests/test-firstboot-util \
  /usr/lib/systemd/tests/unit-tests/test-format-table \
  /usr/lib/systemd/tests/unit-tests/test-format-util \
  /usr/lib/systemd/tests/unit-tests/test-fs-util \
  /usr/lib/systemd/tests/unit-tests/test-fsprg \
  /usr/lib/systemd/tests/unit-tests/test-fstab-generator.sh \
  /usr/lib/systemd/tests/unit-tests/test-fstab-util \
  /usr/lib/systemd/tests/unit-tests/test-glob-util
```

Key output:

```text
systemd
```

---

<a id="step-29"></a>

## owners-022

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/lib/systemd/tests/unit-tests/test-gpt \
  /usr/lib/systemd/tests/unit-tests/test-group-record-nss \
  /usr/lib/systemd/tests/unit-tests/test-gunicode \
  /usr/lib/systemd/tests/unit-tests/test-hash-funcs \
  /usr/lib/systemd/tests/unit-tests/test-hashmap \
  /usr/lib/systemd/tests/unit-tests/test-hexdecoct \
  /usr/lib/systemd/tests/unit-tests/test-hmac \
  /usr/lib/systemd/tests/unit-tests/test-hostname-setup \
  /usr/lib/systemd/tests/unit-tests/test-hostname-util \
  /usr/lib/systemd/tests/unit-tests/test-id128 \
  /usr/lib/systemd/tests/unit-tests/test-image-filter \
  /usr/lib/systemd/tests/unit-tests/test-image-policy \
  /usr/lib/systemd/tests/unit-tests/test-import-util \
  /usr/lib/systemd/tests/unit-tests/test-in-addr-prefix-util \
  /usr/lib/systemd/tests/unit-tests/test-in-addr-util \
  /usr/lib/systemd/tests/unit-tests/test-initrd-cpio \
  /usr/lib/systemd/tests/unit-tests/test-install-file \
  /usr/lib/systemd/tests/unit-tests/test-install-root \
  /usr/lib/systemd/tests/unit-tests/test-io-util \
  /usr/lib/systemd/tests/unit-tests/test-iovec-util \
  /usr/lib/systemd/tests/unit-tests/test-iovec-wrapper \
  /usr/lib/systemd/tests/unit-tests/test-ip-protocol-list \
  /usr/lib/systemd/tests/unit-tests/test-ip-util \
  /usr/lib/systemd/tests/unit-tests/test-ipv4ll \
  /usr/lib/systemd/tests/unit-tests/test-job-type \
  /usr/lib/systemd/tests/unit-tests/test-journal \
  /usr/lib/systemd/tests/unit-tests/test-journal-enum \
  /usr/lib/systemd/tests/unit-tests/test-journal-file \
  /usr/lib/systemd/tests/unit-tests/test-journal-flush \
  /usr/lib/systemd/tests/unit-tests/test-journal-header-util \
  /usr/lib/systemd/tests/unit-tests/test-journal-importer \
  /usr/lib/systemd/tests/unit-tests/test-journal-init \
  /usr/lib/systemd/tests/unit-tests/test-journal-interleaving \
  /usr/lib/systemd/tests/unit-tests/test-journal-match \
  /usr/lib/systemd/tests/unit-tests/test-journal-send \
  /usr/lib/systemd/tests/unit-tests/test-journal-stream \
  /usr/lib/systemd/tests/unit-tests/test-journal-verify \
  /usr/lib/systemd/tests/unit-tests/test-journald-config \
  /usr/lib/systemd/tests/unit-tests/test-journald-rate-limit \
  /usr/lib/systemd/tests/unit-tests/test-journald-syslog \
  /usr/lib/systemd/tests/unit-tests/test-journald-tables \
  /usr/lib/systemd/tests/unit-tests/test-json \
  /usr/lib/systemd/tests/unit-tests/test-kbd-util \
  /usr/lib/systemd/tests/unit-tests/test-kexec \
  /usr/lib/systemd/tests/unit-tests/test-label \
  /usr/lib/systemd/tests/unit-tests/test-libcrypt-util \
  /usr/lib/systemd/tests/unit-tests/test-libmount \
  /usr/lib/systemd/tests/unit-tests/test-libsystemd-sym \
  /usr/lib/systemd/tests/unit-tests/test-libudev \
  /usr/lib/systemd/tests/unit-tests/test-libudev-sym \
  /usr/lib/systemd/tests/unit-tests/test-limits-util \
  /usr/lib/systemd/tests/unit-tests/test-link \
  /usr/lib/systemd/tests/unit-tests/test-list \
  /usr/lib/systemd/tests/unit-tests/test-lldp-rx \
  /usr/lib/systemd/tests/unit-tests/test-load-fragment \
  /usr/lib/systemd/tests/unit-tests/test-local-addresses \
  /usr/lib/systemd/tests/unit-tests/test-locale-util \
  /usr/lib/systemd/tests/unit-tests/test-localed-util \
  /usr/lib/systemd/tests/unit-tests/test-lock-util \
  /usr/lib/systemd/tests/unit-tests/test-log \
  /usr/lib/systemd/tests/unit-tests/test-logarithm \
  /usr/lib/systemd/tests/unit-tests/test-login \
  /usr/lib/systemd/tests/unit-tests/test-login-shared \
  /usr/lib/systemd/tests/unit-tests/test-login-tables \
  /usr/lib/systemd/tests/unit-tests/test-login-util \
  /usr/lib/systemd/tests/unit-tests/test-loop-util \
  /usr/lib/systemd/tests/unit-tests/test-loopback \
  /usr/lib/systemd/tests/unit-tests/test-machine-tables \
  /usr/lib/systemd/tests/unit-tests/test-machine-util \
  /usr/lib/systemd/tests/unit-tests/test-macro \
  /usr/lib/systemd/tests/unit-tests/test-main-func \
  /usr/lib/systemd/tests/unit-tests/test-main-func-fiber \
  /usr/lib/systemd/tests/unit-tests/test-math-util \
  /usr/lib/systemd/tests/unit-tests/test-memfd-util \
  /usr/lib/systemd/tests/unit-tests/test-memory-util \
  /usr/lib/systemd/tests/unit-tests/test-mempool \
  /usr/lib/systemd/tests/unit-tests/test-memstream-util \
  /usr/lib/systemd/tests/unit-tests/test-mkdir \
  /usr/lib/systemd/tests/unit-tests/test-mmap-cache \
  /usr/lib/systemd/tests/unit-tests/test-modhex \
  /usr/lib/systemd/tests/unit-tests/test-mount-util \
  /usr/lib/systemd/tests/unit-tests/test-mountpoint-util \
  /usr/lib/systemd/tests/unit-tests/test-mstack \
  /usr/lib/systemd/tests/unit-tests/test-namespace \
  /usr/lib/systemd/tests/unit-tests/test-namespace-util \
  /usr/lib/systemd/tests/unit-tests/test-ndisc-option \
  /usr/lib/systemd/tests/unit-tests/test-ndisc-ra \
  /usr/lib/systemd/tests/unit-tests/test-ndisc-rs \
  /usr/lib/systemd/tests/unit-tests/test-net-naming-scheme \
  /usr/lib/systemd/tests/unit-tests/test-netlink \
  /usr/lib/systemd/tests/unit-tests/test-network \
  /usr/lib/systemd/tests/unit-tests/test-network-generator \
  /usr/lib/systemd/tests/unit-tests/test-network-generator-conversion.sh \
  /usr/lib/systemd/tests/unit-tests/test-network-tables \
  /usr/lib/systemd/tests/unit-tests/test-networkd-address \
  /usr/lib/systemd/tests/unit-tests/test-networkd-conf \
  /usr/lib/systemd/tests/unit-tests/test-networkd-util \
  /usr/lib/systemd/tests/unit-tests/test-notify-recv \
  /usr/lib/systemd/tests/unit-tests/test-nspawn-tables \
  /usr/lib/systemd/tests/unit-tests/test-nsresource
```

Key output:

```text
systemd
```

---

<a id="step-30"></a>

## owners-023

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/lib/systemd/tests/unit-tests/test-nss-hosts \
  /usr/lib/systemd/tests/unit-tests/test-nss-users \
  /usr/lib/systemd/tests/unit-tests/test-nulstr-util \
  /usr/lib/systemd/tests/unit-tests/test-oci-util \
  /usr/lib/systemd/tests/unit-tests/test-offline-passwd \
  /usr/lib/systemd/tests/unit-tests/test-oomd-util \
  /usr/lib/systemd/tests/unit-tests/test-open-file \
  /usr/lib/systemd/tests/unit-tests/test-options \
  /usr/lib/systemd/tests/unit-tests/test-ordered-set \
  /usr/lib/systemd/tests/unit-tests/test-os-util \
  /usr/lib/systemd/tests/unit-tests/test-osc-context \
  /usr/lib/systemd/tests/unit-tests/test-parse-argument \
  /usr/lib/systemd/tests/unit-tests/test-parse-helpers \
  /usr/lib/systemd/tests/unit-tests/test-parse-util \
  /usr/lib/systemd/tests/unit-tests/test-path \
  /usr/lib/systemd/tests/unit-tests/test-path-lookup \
  /usr/lib/systemd/tests/unit-tests/test-path-util \
  /usr/lib/systemd/tests/unit-tests/test-pe-binary \
  /usr/lib/systemd/tests/unit-tests/test-percent-util \
  /usr/lib/systemd/tests/unit-tests/test-pidfd-util \
  /usr/lib/systemd/tests/unit-tests/test-pidref \
  /usr/lib/systemd/tests/unit-tests/test-pkcs7-util \
  /usr/lib/systemd/tests/unit-tests/test-plymouth-util \
  /usr/lib/systemd/tests/unit-tests/test-pressure \
  /usr/lib/systemd/tests/unit-tests/test-pretty-print \
  /usr/lib/systemd/tests/unit-tests/test-printf \
  /usr/lib/systemd/tests/unit-tests/test-prioq \
  /usr/lib/systemd/tests/unit-tests/test-proc-cmdline \
  /usr/lib/systemd/tests/unit-tests/test-process-util \
  /usr/lib/systemd/tests/unit-tests/test-procfs-util \
  /usr/lib/systemd/tests/unit-tests/test-progress-bar \
  /usr/lib/systemd/tests/unit-tests/test-psi-util \
  /usr/lib/systemd/tests/unit-tests/test-qmp-client \
  /usr/lib/systemd/tests/unit-tests/test-qmp-client-qemu \
  /usr/lib/systemd/tests/unit-tests/test-qrcode-util \
  /usr/lib/systemd/tests/unit-tests/test-random-util \
  /usr/lib/systemd/tests/unit-tests/test-ratelimit \
  /usr/lib/systemd/tests/unit-tests/test-raw-clone \
  /usr/lib/systemd/tests/unit-tests/test-recovery-key \
  /usr/lib/systemd/tests/unit-tests/test-recurse-dir \
  /usr/lib/systemd/tests/unit-tests/test-replace-var \
  /usr/lib/systemd/tests/unit-tests/test-reread-partition-table \
  /usr/lib/systemd/tests/unit-tests/test-resolve \
  /usr/lib/systemd/tests/unit-tests/test-resolve-tables \
  /usr/lib/systemd/tests/unit-tests/test-resolved-etc-hosts \
  /usr/lib/systemd/tests/unit-tests/test-resolved-link \
  /usr/lib/systemd/tests/unit-tests/test-resolved-manager \
  /usr/lib/systemd/tests/unit-tests/test-resolved-packet \
  /usr/lib/systemd/tests/unit-tests/test-resolved-stream \
  /usr/lib/systemd/tests/unit-tests/test-rlimit-util \
  /usr/lib/systemd/tests/unit-tests/test-rm-rf \
  /usr/lib/systemd/tests/unit-tests/test-sbat \
  /usr/lib/systemd/tests/unit-tests/test-sched-prio \
  /usr/lib/systemd/tests/unit-tests/test-sd-device \
  /usr/lib/systemd/tests/unit-tests/test-sd-device-monitor \
  /usr/lib/systemd/tests/unit-tests/test-sd-device-thread \
  /usr/lib/systemd/tests/unit-tests/test-sd-hwdb \
  /usr/lib/systemd/tests/unit-tests/test-sd-login \
  /usr/lib/systemd/tests/unit-tests/test-sd-path \
  /usr/lib/systemd/tests/unit-tests/test-seccomp \
  /usr/lib/systemd/tests/unit-tests/test-secure-bits \
  /usr/lib/systemd/tests/unit-tests/test-selinux \
  /usr/lib/systemd/tests/unit-tests/test-serialize \
  /usr/lib/systemd/tests/unit-tests/test-set \
  /usr/lib/systemd/tests/unit-tests/test-set-disable-mempool \
  /usr/lib/systemd/tests/unit-tests/test-sha1 \
  /usr/lib/systemd/tests/unit-tests/test-sha256 \
  /usr/lib/systemd/tests/unit-tests/test-sigbus \
  /usr/lib/systemd/tests/unit-tests/test-signal-util \
  /usr/lib/systemd/tests/unit-tests/test-siphash24 \
  /usr/lib/systemd/tests/unit-tests/test-sizeof \
  /usr/lib/systemd/tests/unit-tests/test-sleep-config \
  /usr/lib/systemd/tests/unit-tests/test-socket-netlink \
  /usr/lib/systemd/tests/unit-tests/test-socket-util \
  /usr/lib/systemd/tests/unit-tests/test-specifier \
  /usr/lib/systemd/tests/unit-tests/test-stat-util \
  /usr/lib/systemd/tests/unit-tests/test-static-destruct \
  /usr/lib/systemd/tests/unit-tests/test-stdio \
  /usr/lib/systemd/tests/unit-tests/test-strbuf \
  /usr/lib/systemd/tests/unit-tests/test-string-util \
  /usr/lib/systemd/tests/unit-tests/test-strip-tab-ansi \
  /usr/lib/systemd/tests/unit-tests/test-strv \
  /usr/lib/systemd/tests/unit-tests/test-strxcpyx \
  /usr/lib/systemd/tests/unit-tests/test-sysctl-util \
  /usr/lib/systemd/tests/unit-tests/test-sysupdate-util \
  /usr/lib/systemd/tests/unit-tests/test-sysusers.sh \
  /usr/lib/systemd/tests/unit-tests/test-tables \
  /usr/lib/systemd/tests/unit-tests/test-taint \
  /usr/lib/systemd/tests/unit-tests/test-terminal-util \
  /usr/lib/systemd/tests/unit-tests/test-tests \
  /usr/lib/systemd/tests/unit-tests/test-time-util \
  /usr/lib/systemd/tests/unit-tests/test-timesync \
  /usr/lib/systemd/tests/unit-tests/test-tlv-util \
  /usr/lib/systemd/tests/unit-tests/test-tmpfile-util \
  /usr/lib/systemd/tests/unit-tests/test-tpm2 \
  /usr/lib/systemd/tests/unit-tests/test-udev-builtin \
  /usr/lib/systemd/tests/unit-tests/test-udev-device-thread \
  /usr/lib/systemd/tests/unit-tests/test-udev-format \
  /usr/lib/systemd/tests/unit-tests/test-udev-manager \
  /usr/lib/systemd/tests/unit-tests/test-udev-node
```

Key output:

```text
systemd
```

---

<a id="step-31"></a>

## owners-024

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/lib/systemd/tests/unit-tests/test-udev-rules \
  /usr/lib/systemd/tests/unit-tests/test-udev-spawn \
  /usr/lib/systemd/tests/unit-tests/test-udev-util \
  /usr/lib/systemd/tests/unit-tests/test-udev.py \
  /usr/lib/systemd/tests/unit-tests/test-uid-classification \
  /usr/lib/systemd/tests/unit-tests/test-uid-range \
  /usr/lib/systemd/tests/unit-tests/test-umask-util \
  /usr/lib/systemd/tests/unit-tests/test-umount \
  /usr/lib/systemd/tests/unit-tests/test-unaligned \
  /usr/lib/systemd/tests/unit-tests/test-unit-file \
  /usr/lib/systemd/tests/unit-tests/test-unit-name \
  /usr/lib/systemd/tests/unit-tests/test-unit-serialize \
  /usr/lib/systemd/tests/unit-tests/test-user-record \
  /usr/lib/systemd/tests/unit-tests/test-user-record-nss \
  /usr/lib/systemd/tests/unit-tests/test-user-util \
  /usr/lib/systemd/tests/unit-tests/test-utf8 \
  /usr/lib/systemd/tests/unit-tests/test-utmp \
  /usr/lib/systemd/tests/unit-tests/test-varlink \
  /usr/lib/systemd/tests/unit-tests/test-varlink-idl \
  /usr/lib/systemd/tests/unit-tests/test-varlink-idl-job \
  /usr/lib/systemd/tests/unit-tests/test-varlink-idl-login \
  /usr/lib/systemd/tests/unit-tests/test-varlink-idl-machine \
  /usr/lib/systemd/tests/unit-tests/test-varlink-idl-manager \
  /usr/lib/systemd/tests/unit-tests/test-varlink-idl-unit \
  /usr/lib/systemd/tests/unit-tests/test-verbs \
  /usr/lib/systemd/tests/unit-tests/test-verify \
  /usr/lib/systemd/tests/unit-tests/test-vmspawn-mount \
  /usr/lib/systemd/tests/unit-tests/test-vmspawn-qemu-config \
  /usr/lib/systemd/tests/unit-tests/test-vmspawn-util \
  /usr/lib/systemd/tests/unit-tests/test-vpick \
  /usr/lib/systemd/tests/unit-tests/test-watch-pid \
  /usr/lib/systemd/tests/unit-tests/test-web-util \
  /usr/lib/systemd/tests/unit-tests/test-xattr-util \
  /usr/lib/systemd/tests/unit-tests/test-xdg-autostart \
  /usr/lib/systemd/tests/unit-tests/test-xml \
  /usr/lib/systemd/tests/unit-tests/testdata \
  /usr/lib/systemd/tests/unit-tests/unsafe/test-console-stdio \
  /usr/lib/systemd/tests/unit-tests/unsafe/test-ipcrm \
  /usr/lib/systemd/tests/unit-tests/unsafe/test-watchdog
```

Key output:

```text
systemd
```

---

<a id="step-32"></a>

## rpm-verify

Exit: **3**. Execution UID: 0.

```sh
rpm -V systemd systemd-libs systemd-networkd systemd-pam systemd-resolved systemd-rpm-macros systemd-shared systemd-sysusers systemd-udev
```

Key output:

```text
.M.......  g /etc/machine-id
S.5....T.    /var/lib/systemd/catalog/database
.M....G..    /var/log/btmp
......G..    /var/log/lastlog
.M....G..    /var/log/wtmp
.M.......  g /etc/resolv.conf
.M.......  g /etc/udev/hwdb.bin
SM5....T.    /var/lib/systemd/random-seed
```

---

<a id="step-33"></a>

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

<a id="step-34"></a>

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

---

<a id="step-35"></a>

## inventory-owners-000

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/lib/systemd/tests/integration-tests/README.md \
  /usr/lib/systemd/tests/integration-tests/TEST-01-BASIC/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-02-UNITTESTS/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-03-JOBS/TEST-03-JOBS.units/always-activating.service \
  /usr/lib/systemd/tests/integration-tests/TEST-03-JOBS/TEST-03-JOBS.units/always-activating.socket \
  /usr/lib/systemd/tests/integration-tests/TEST-03-JOBS/TEST-03-JOBS.units/counter.service \
  /usr/lib/systemd/tests/integration-tests/TEST-03-JOBS/TEST-03-JOBS.units/counter.sh \
  /usr/lib/systemd/tests/integration-tests/TEST-03-JOBS/TEST-03-JOBS.units/fails-on-restart-restartdirect.service \
  /usr/lib/systemd/tests/integration-tests/TEST-03-JOBS/TEST-03-JOBS.units/fails-on-restart-restartdirect.target \
  /usr/lib/systemd/tests/integration-tests/TEST-03-JOBS/TEST-03-JOBS.units/fails-on-restart.service \
  /usr/lib/systemd/tests/integration-tests/TEST-03-JOBS/TEST-03-JOBS.units/fails-on-restart.target \
  /usr/lib/systemd/tests/integration-tests/TEST-03-JOBS/TEST-03-JOBS.units/hello-after-sleep.target \
  /usr/lib/systemd/tests/integration-tests/TEST-03-JOBS/TEST-03-JOBS.units/hello.service \
  /usr/lib/systemd/tests/integration-tests/TEST-03-JOBS/TEST-03-JOBS.units/propagatestopto-and-pullin.target \
  /usr/lib/systemd/tests/integration-tests/TEST-03-JOBS/TEST-03-JOBS.units/propagatestopto-indirect.target \
  /usr/lib/systemd/tests/integration-tests/TEST-03-JOBS/TEST-03-JOBS.units/propagatestopto-only.target \
  /usr/lib/systemd/tests/integration-tests/TEST-03-JOBS/TEST-03-JOBS.units/restart-on-failure.service \
  /usr/lib/systemd/tests/integration-tests/TEST-03-JOBS/TEST-03-JOBS.units/sleep-infinity-restart-direct.service \
  /usr/lib/systemd/tests/integration-tests/TEST-03-JOBS/TEST-03-JOBS.units/sleep-infinity-restart-normal.service \
  /usr/lib/systemd/tests/integration-tests/TEST-03-JOBS/TEST-03-JOBS.units/sleep-infinity-simple.service \
  /usr/lib/systemd/tests/integration-tests/TEST-03-JOBS/TEST-03-JOBS.units/sleep.service \
  /usr/lib/systemd/tests/integration-tests/TEST-03-JOBS/TEST-03-JOBS.units/succeeds-on-restart-restartdirect.service \
  /usr/lib/systemd/tests/integration-tests/TEST-03-JOBS/TEST-03-JOBS.units/succeeds-on-restart-restartdirect.target \
  /usr/lib/systemd/tests/integration-tests/TEST-03-JOBS/TEST-03-JOBS.units/succeeds-on-restart.service \
  /usr/lib/systemd/tests/integration-tests/TEST-03-JOBS/TEST-03-JOBS.units/succeeds-on-restart.sh \
  /usr/lib/systemd/tests/integration-tests/TEST-03-JOBS/TEST-03-JOBS.units/succeeds-on-restart.target \
  /usr/lib/systemd/tests/integration-tests/TEST-03-JOBS/TEST-03-JOBS.units/unstoppable.service \
  /usr/lib/systemd/tests/integration-tests/TEST-03-JOBS/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-04-JOURNAL/TEST-04-JOURNAL.units/delegated-cgroup-filtering.service \
  /usr/lib/systemd/tests/integration-tests/TEST-04-JOURNAL/TEST-04-JOURNAL.units/delegated_cgroup_filtering_payload.sh \
  /usr/lib/systemd/tests/integration-tests/TEST-04-JOURNAL/TEST-04-JOURNAL.units/delegated_cgroup_filtering_payload_child.sh \
  /usr/lib/systemd/tests/integration-tests/TEST-04-JOURNAL/TEST-04-JOURNAL.units/forever-print-hola.service \
  /usr/lib/systemd/tests/integration-tests/TEST-04-JOURNAL/TEST-04-JOURNAL.units/logs-filtering-syslog.py \
  /usr/lib/systemd/tests/integration-tests/TEST-04-JOURNAL/TEST-04-JOURNAL.units/logs-filtering-syslog.service \
  /usr/lib/systemd/tests/integration-tests/TEST-04-JOURNAL/TEST-04-JOURNAL.units/logs-filtering.service \
  /usr/lib/systemd/tests/integration-tests/TEST-04-JOURNAL/TEST-04-JOURNAL.units/silent-success.service \
  /usr/lib/systemd/tests/integration-tests/TEST-04-JOURNAL/TEST-04-JOURNAL.units/verbose-success.service \
  /usr/lib/systemd/tests/integration-tests/TEST-04-JOURNAL/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-05-RLIMITS/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-06-SELINUX/TEST-06-SELINUX.units/hola.service \
  /usr/lib/systemd/tests/integration-tests/TEST-06-SELINUX/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-07-PID1/TEST-07-PID1.units/defer-reactivation.service \
  /usr/lib/systemd/tests/integration-tests/TEST-07-PID1/TEST-07-PID1.units/defer-reactivation.timer \
  /usr/lib/systemd/tests/integration-tests/TEST-07-PID1/TEST-07-PID1.units/issue14566-repro.service \
  /usr/lib/systemd/tests/integration-tests/TEST-07-PID1/TEST-07-PID1.units/issue14566-repro.sh \
  /usr/lib/systemd/tests/integration-tests/TEST-07-PID1/TEST-07-PID1.units/issue16115-repro-1.service \
  /usr/lib/systemd/tests/integration-tests/TEST-07-PID1/TEST-07-PID1.units/issue16115-repro-2.service \
  /usr/lib/systemd/tests/integration-tests/TEST-07-PID1/TEST-07-PID1.units/issue16115-repro-3.service \
  /usr/lib/systemd/tests/integration-tests/TEST-07-PID1/TEST-07-PID1.units/issue2467.service \
  /usr/lib/systemd/tests/integration-tests/TEST-07-PID1/TEST-07-PID1.units/issue2467.socket \
  /usr/lib/systemd/tests/integration-tests/TEST-07-PID1/TEST-07-PID1.units/issue2730-alias.mount \
  /usr/lib/systemd/tests/integration-tests/TEST-07-PID1/TEST-07-PID1.units/issue2730.mount \
  /usr/lib/systemd/tests/integration-tests/TEST-07-PID1/TEST-07-PID1.units/issue27953.service \
  /usr/lib/systemd/tests/integration-tests/TEST-07-PID1/TEST-07-PID1.units/issue3166-fail-on-restart.service \
  /usr/lib/systemd/tests/integration-tests/TEST-07-PID1/TEST-07-PID1.units/local-fs.target.wants/issue2730.mount \
  /usr/lib/systemd/tests/integration-tests/TEST-07-PID1/TEST-07-PID1.units/pass-fds-to-exec-no.socket \
  /usr/lib/systemd/tests/integration-tests/TEST-07-PID1/TEST-07-PID1.units/pass-fds-to-exec-yes.socket \
  /usr/lib/systemd/tests/integration-tests/TEST-07-PID1/TEST-07-PID1.units/prefix-shell.service \
  /usr/lib/systemd/tests/integration-tests/TEST-07-PID1/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-08-INITRD/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-09-REBOOT/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-10-MOUNT/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-13-NSPAWN/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-15-DROPIN/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-16-EXTEND-TIMEOUT/TEST-16-EXTEND-TIMEOUT.units/extend-timeout.sh \
  /usr/lib/systemd/tests/integration-tests/TEST-16-EXTEND-TIMEOUT/TEST-16-EXTEND-TIMEOUT.units/fail-runtime.service \
  /usr/lib/systemd/tests/integration-tests/TEST-16-EXTEND-TIMEOUT/TEST-16-EXTEND-TIMEOUT.units/fail-start.service \
  /usr/lib/systemd/tests/integration-tests/TEST-16-EXTEND-TIMEOUT/TEST-16-EXTEND-TIMEOUT.units/fail-stop.service \
  /usr/lib/systemd/tests/integration-tests/TEST-16-EXTEND-TIMEOUT/TEST-16-EXTEND-TIMEOUT.units/success-all.service \
  /usr/lib/systemd/tests/integration-tests/TEST-16-EXTEND-TIMEOUT/TEST-16-EXTEND-TIMEOUT.units/success-runtime.service \
  /usr/lib/systemd/tests/integration-tests/TEST-16-EXTEND-TIMEOUT/TEST-16-EXTEND-TIMEOUT.units/success-start.service \
  /usr/lib/systemd/tests/integration-tests/TEST-16-EXTEND-TIMEOUT/TEST-16-EXTEND-TIMEOUT.units/success-stop.service \
  /usr/lib/systemd/tests/integration-tests/TEST-16-EXTEND-TIMEOUT/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-17-UDEV/deny-list-ubuntu-ci-ppc64el \
  /usr/lib/systemd/tests/integration-tests/TEST-17-UDEV/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-18-FAILUREACTION/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-19-CGROUP/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-21-DFUZZER/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-22-TMPFILES/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-ExtraFileDescriptors-child.sh \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-binds-to.service \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-bound-by.service \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-fail.service \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-joins-namespace-of-1.service \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-joins-namespace-of-2.service \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-joins-namespace-of-3.service \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-joins-namespace-of-4.service \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-joins-namespace-of-5.service \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-joins-namespace-of-6.service \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-joins-namespace-of-7.service \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-joins-namespace-of-8.service \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-joins-namespace-of-9.service \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-namespaced.service \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-non-namespaced.service \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-oneshot-restartforce.sh \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-openfile-child.sh \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-openfile-server.socket \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-openfile-server@.service \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-prop-stop-one.service \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-prop-stop-two.service
```

Key output:

```text
systemd
```

---

<a id="step-36"></a>

## inventory-owners-001

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-retry-fail.service \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-retry-upheld.service \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-retry-uphold.service \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-short-lived.service \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-short-lived.sh \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-specifier-j-depends-wants.service \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-specifier-j-wants.service \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-success.service \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-upheldby-install.service \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-uphold.service \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/success-failure-test-failure.service \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/success-failure-test-success.service \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/success-failure-test.service \
  /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-24-CRYPTSETUP/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-25-IMPORT/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-26-SYSTEMCTL/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-29-PORTABLE/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-30-ONCLOCKCHANGE/TEST-30-ONCLOCKCHANGE.units/systemd-timedated.service.d/watchdog.conf \
  /usr/lib/systemd/tests/integration-tests/TEST-30-ONCLOCKCHANGE/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-31-DEVICE-ENUMERATION/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-32-OOMPOLICY/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-34-DYNAMICUSERMIGRATE/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-35-LOGIN/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-36-NUMAPOLICY/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-38-FREEZER/TEST-38-FREEZER.units/TEST-38-FREEZER-sleep.service \
  /usr/lib/systemd/tests/integration-tests/TEST-38-FREEZER/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-43-PRIVATEUSER-UNPRIV/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-44-LOG-NAMESPACE/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-45-TIMEDATE/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-46-HOMED/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-50-DISSECT/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-52-HONORFIRSTSHUTDOWN/TEST-52-HONORFIRSTSHUTDOWN.units/test-honor-first-shutdown.service \
  /usr/lib/systemd/tests/integration-tests/TEST-52-HONORFIRSTSHUTDOWN/TEST-52-HONORFIRSTSHUTDOWN.units/test-honor-first-shutdown.sh \
  /usr/lib/systemd/tests/integration-tests/TEST-52-HONORFIRSTSHUTDOWN/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-53-TIMER/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-54-CREDS/TEST-54-CREDS.units/refresh.sh \
  /usr/lib/systemd/tests/integration-tests/TEST-54-CREDS/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-54-CREDS/systemd.extra-unit.my-service.service \
  /usr/lib/systemd/tests/integration-tests/TEST-54-CREDS/systemd.unit-dropin.my-service.service \
  '/usr/lib/systemd/tests/integration-tests/TEST-54-CREDS/systemd.unit-dropin.my-service.service~30-named.service' \
  /usr/lib/systemd/tests/integration-tests/TEST-55-OOMD/TEST-55-OOMD.units/TEST-55-OOMD-testbloat.service \
  /usr/lib/systemd/tests/integration-tests/TEST-55-OOMD/TEST-55-OOMD.units/TEST-55-OOMD-testchill.service \
  /usr/lib/systemd/tests/integration-tests/TEST-55-OOMD/TEST-55-OOMD.units/TEST-55-OOMD-testmunch.service \
  /usr/lib/systemd/tests/integration-tests/TEST-55-OOMD/TEST-55-OOMD.units/TEST-55-OOMD-workload.slice \
  /usr/lib/systemd/tests/integration-tests/TEST-55-OOMD/TEST-55-OOMD.units/TEST-55-OOMD-workload.slice.d/99-oom.conf \
  /usr/lib/systemd/tests/integration-tests/TEST-55-OOMD/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-55-OOMD/systemd.unit-dropin.init.scope \
  /usr/lib/systemd/tests/integration-tests/TEST-58-REPART/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-59-RELOADING-RESTART/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-60-MOUNT-RATELIMIT/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-62-RESTRICT-IFACES/TEST-62-RESTRICT-IFACES.units/TEST-62-RESTRICT-IFACES-1.service \
  /usr/lib/systemd/tests/integration-tests/TEST-62-RESTRICT-IFACES/TEST-62-RESTRICT-IFACES.units/TEST-62-RESTRICT-IFACES-2.service \
  /usr/lib/systemd/tests/integration-tests/TEST-62-RESTRICT-IFACES/TEST-62-RESTRICT-IFACES.units/TEST-62-RESTRICT-IFACES-3.service \
  /usr/lib/systemd/tests/integration-tests/TEST-62-RESTRICT-IFACES/TEST-62-RESTRICT-IFACES.units/TEST-62-RESTRICT-IFACES-4.service \
  /usr/lib/systemd/tests/integration-tests/TEST-62-RESTRICT-IFACES/TEST-62-RESTRICT-IFACES.units/TEST-62-RESTRICT-IFACES-5.service \
  /usr/lib/systemd/tests/integration-tests/TEST-62-RESTRICT-IFACES/TEST-62-RESTRICT-IFACES.units/TEST-62-RESTRICT-IFACES-6.service \
  /usr/lib/systemd/tests/integration-tests/TEST-62-RESTRICT-IFACES/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-63-PATH/TEST-63-PATH.units/test63-glob.path \
  /usr/lib/systemd/tests/integration-tests/TEST-63-PATH/TEST-63-PATH.units/test63-glob.service \
  /usr/lib/systemd/tests/integration-tests/TEST-63-PATH/TEST-63-PATH.units/test63-issue-24577-dep.service \
  /usr/lib/systemd/tests/integration-tests/TEST-63-PATH/TEST-63-PATH.units/test63-issue-24577.path \
  /usr/lib/systemd/tests/integration-tests/TEST-63-PATH/TEST-63-PATH.units/test63-issue-24577.service \
  /usr/lib/systemd/tests/integration-tests/TEST-63-PATH/TEST-63-PATH.units/test63-pr-30768.path \
  /usr/lib/systemd/tests/integration-tests/TEST-63-PATH/TEST-63-PATH.units/test63-pr-30768.service \
  /usr/lib/systemd/tests/integration-tests/TEST-63-PATH/TEST-63-PATH.units/test63.path \
  /usr/lib/systemd/tests/integration-tests/TEST-63-PATH/TEST-63-PATH.units/test63.service \
  /usr/lib/systemd/tests/integration-tests/TEST-63-PATH/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-64-UDEV-STORAGE/deny-list-ubuntu-ci \
  /usr/lib/systemd/tests/integration-tests/TEST-64-UDEV-STORAGE/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-65-ANALYZE/TEST-65-ANALYZE.units/loopy.service \
  /usr/lib/systemd/tests/integration-tests/TEST-65-ANALYZE/TEST-65-ANALYZE.units/loopy.service.d/compat.conf \
  /usr/lib/systemd/tests/integration-tests/TEST-65-ANALYZE/TEST-65-ANALYZE.units/loopy2.service \
  /usr/lib/systemd/tests/integration-tests/TEST-65-ANALYZE/TEST-65-ANALYZE.units/loopy3.service \
  /usr/lib/systemd/tests/integration-tests/TEST-65-ANALYZE/TEST-65-ANALYZE.units/loopy4.service \
  /usr/lib/systemd/tests/integration-tests/TEST-65-ANALYZE/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-66-DEVICE-ISOLATION/TEST-66-DEVICE-ISOLATION.units/TEST-66-DEVICE-ISOLATION-device-isolation.service \
  /usr/lib/systemd/tests/integration-tests/TEST-66-DEVICE-ISOLATION/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-67-INTEGRITY/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-68-PROPAGATE-EXIT-STATUS/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-69-SHUTDOWN/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-70-TPM2/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-71-HOSTNAME/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-72-SYSUPDATE/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-73-LOCALE/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-74-AUX-UTILS/TEST-74-AUX-UTILS.units/fake-imds.py \
  /usr/lib/systemd/tests/integration-tests/TEST-74-AUX-UTILS/TEST-74-AUX-UTILS.units/fake-report-server.py \
  /usr/lib/systemd/tests/integration-tests/TEST-74-AUX-UTILS/TEST-74-AUX-UTILS.units/proxy-echo.py \
  /usr/lib/systemd/tests/integration-tests/TEST-74-AUX-UTILS/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-75-RESOLVED/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-78-SIGQUEUE/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-79-PRESSURE/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-80-NOTIFYACCESS/TEST-80-NOTIFYACCESS.units/fdstore-nopin.service \
  /usr/lib/systemd/tests/integration-tests/TEST-80-NOTIFYACCESS/TEST-80-NOTIFYACCESS.units/fdstore-pin.service \
  /usr/lib/systemd/tests/integration-tests/TEST-80-NOTIFYACCESS/TEST-80-NOTIFYACCESS.units/fdstore-pin.sh \
  /usr/lib/systemd/tests/integration-tests/TEST-80-NOTIFYACCESS/TEST-80-NOTIFYACCESS.units/fdstore-pin.target \
  /usr/lib/systemd/tests/integration-tests/TEST-80-NOTIFYACCESS/TEST-80-NOTIFYACCESS.units/notify-reload-harness.sh \
  /usr/lib/systemd/tests/integration-tests/TEST-80-NOTIFYACCESS/TEST-80-NOTIFYACCESS.units/notify-reload-no-handler.service \
  /usr/lib/systemd/tests/integration-tests/TEST-80-NOTIFYACCESS/TEST-80-NOTIFYACCESS.units/notify-reload-sigstop.service \
  /usr/lib/systemd/tests/integration-tests/TEST-80-NOTIFYACCESS/TEST-80-NOTIFYACCESS.units/notify-reload-toggle-handler.service
```

Key output:

```text
systemd
```

---

<a id="step-37"></a>

## inventory-owners-002

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/lib/systemd/tests/integration-tests/TEST-80-NOTIFYACCESS/TEST-80-NOTIFYACCESS.units/notify-reload-well-behaved.service \
  /usr/lib/systemd/tests/integration-tests/TEST-80-NOTIFYACCESS/TEST-80-NOTIFYACCESS.units/notify.service \
  /usr/lib/systemd/tests/integration-tests/TEST-80-NOTIFYACCESS/TEST-80-NOTIFYACCESS.units/reload-timeout.service \
  /usr/lib/systemd/tests/integration-tests/TEST-80-NOTIFYACCESS/TEST-80-NOTIFYACCESS.units/reload-timeout.sh \
  /usr/lib/systemd/tests/integration-tests/TEST-80-NOTIFYACCESS/TEST-80-NOTIFYACCESS.units/test.sh \
  /usr/lib/systemd/tests/integration-tests/TEST-80-NOTIFYACCESS/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-81-GENERATORS/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-82-SOFTREBOOT/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-84-STORAGETM/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-85-NETWORK/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-86-MULTI-PROFILE-UKI/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-87-AUX-UTILS-VM/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-88-UPGRADE/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-89-RESOLVED-MDNS/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-90-RESTRICT-FSACCESS/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-91-LIVEUPDATE/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-92-TPM2-SWTPM/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-93-CLONESETUP/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-94-COCO/meson.build \
  /usr/lib/systemd/tests/integration-tests/TEST-95-DBUS-RECONNECT/meson.build \
  /usr/lib/systemd/tests/integration-tests/integration-test-wrapper.py \
  /usr/lib/systemd/tests/integration-tests/meson.build \
  /usr/lib/systemd/tests/integration-tests/standalone/integration-tests \
  /usr/lib/systemd/tests/integration-tests/standalone/meson.build \
  /usr/lib/systemd/tests/mkosi/keydev.repart/00-root.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.clangd \
  /usr/lib/systemd/tests/mkosi/mkosi.clean \
  /usr/lib/systemd/tests/mkosi/mkosi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/arch/mkosi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/arch/mkosi.conf.d/debug.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/arch/systemd.prepare \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/build.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/centos-fedora/mkosi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/centos-fedora/mkosi.conf.d/debug.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/centos-fedora/mkosi.conf.d/efi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/centos-fedora/mkosi.conf.d/selinux.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/centos-fedora/mkosi.prepare \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/centos-fedora/systemd.prepare \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/centos/mkosi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/debian-ubuntu/mkosi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/debian-ubuntu/mkosi.conf.d/bpftool.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/debian-ubuntu/mkosi.conf.d/debug.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/debian-ubuntu/mkosi.conf.d/efi-debug.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/debian-ubuntu/mkosi.conf.d/efi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/debian-ubuntu/mkosi.conf.d/isc-dhcp.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/debian-ubuntu/mkosi.conf.d/knot.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/debian-ubuntu/mkosi.conf.d/linux-tools-generic.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/debian-ubuntu/mkosi.conf.d/network.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/debian-ubuntu/mkosi.conf.d/qemu-arm64.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/debian-ubuntu/mkosi.conf.d/qemu-x86-64.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/debian-ubuntu/mkosi.prepare \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/debian-ubuntu/systemd.prepare \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/debian/mkosi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/debian/mkosi.conf.d/arm64.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/debian/mkosi.conf.d/x86-64.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/extra-search-path.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/fedora/mkosi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/fedora/mkosi.conf.d/knot.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/none.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/nura/mkosi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/nura/mkosi.conf.d/debug.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/nura/mkosi.conf.d/efi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/nura/mkosi.extra/usr/lib/systemd/resolved.conf.d/disable-dnsovertls.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/nura/mkosi.extra/usr/lib/systemd/resolved.conf.d/disable-mdns.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/nura/mkosi.extra/usr/lib/sysusers.d/10-testuser.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/nura/mkosi.extra/usr/lib/tmpfiles.d/10-testuser.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/nura/mkosi.extra/usr/lib/udev/udev.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/opensuse/macros.db_backend \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/opensuse/mkosi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/opensuse/mkosi.conf.d/debug.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/opensuse/mkosi.conf.d/efi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/opensuse/systemd.prepare \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/ubuntu/mkosi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/ubuntu/mkosi.conf.d/coreutils-gnu.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/ubuntu/mkosi.conf.d/coreutils.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/ubuntu/mkosi.conf.d/non-x86.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/ubuntu/mkosi.conf.d/x86.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/ubuntu/noble-backports-ports.sources \
  /usr/lib/systemd/tests/mkosi/mkosi.conf.d/ubuntu/noble-backports.sources \
  /usr/lib/systemd/tests/mkosi/mkosi.coverage/mkosi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.coverage/mkosi.postinst \
  /usr/lib/systemd/tests/mkosi/mkosi.credentials/keyfile \
  /usr/lib/systemd/tests/mkosi/mkosi.credentials/userdb.group.testuser \
  /usr/lib/systemd/tests/mkosi/mkosi.credentials/userdb.user.testuser \
  /usr/lib/systemd/tests/mkosi/mkosi.extra.common/etc/issue \
  /usr/lib/systemd/tests/mkosi/mkosi.extra.common/usr/lib/systemd/coredump.conf.d/10-coredump-journal-storage.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.extra.common/usr/lib/systemd/coverage-forwarder \
  /usr/lib/systemd/tests/mkosi/mkosi.extra.common/usr/lib/systemd/journald.conf.d/ratelimit.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.extra.common/usr/lib/systemd/system-preset/00-mkosi.preset \
  /usr/lib/systemd/tests/mkosi/mkosi.extra.common/usr/lib/systemd/system-preset/99-mkosi.preset \
  /usr/lib/systemd/tests/mkosi/mkosi.extra.common/usr/lib/systemd/system/coverage-forwarder.service \
  /usr/lib/systemd/tests/mkosi/mkosi.extra.common/usr/lib/systemd/system/systemd-pcrphase-factory-reset.service.d/exit-on-failure.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.extra.common/usr/lib/systemd/system/systemd-storagetm.service.d/exit-on-failure.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.extra.common/usr/lib/systemd/system/systemd-validatefs@.service.d/exit-on-failure.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.extra/etc/iscsi/iscsid.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.extra/root/.gdbinit \
  /usr/lib/systemd/tests/mkosi/mkosi.extra/usr/lib/modules-load.d/mdadm-workaround.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.extra/usr/lib/sysctl.d/99-apparmor-unpriv-userns.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.extra/usr/lib/systemd/system/systemd-nspawn@.service.d/fdstore.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.extra/usr/lib/systemd/system/systemd-pcrfs-root.service.d/exit-on-failure.conf
```

Key output:

```text
systemd
```

---

<a id="step-38"></a>

## inventory-owners-003

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/lib/systemd/tests/mkosi/mkosi.extra/usr/lib/systemd/system/systemd-pcrfs@.service.d/exit-on-failure.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.extra/usr/lib/systemd/system/systemd-pcrphase-sysinit.service.d/exit-on-failure.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.extra/usr/lib/systemd/system/systemd-pcrphase.service.d/exit-on-failure.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.extra/usr/lib/systemd/system/user@.service.d/99-SYSTEMD_UNIT_PATH.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.extra/usr/lib/systemd/system/user@.service.d/fdstore.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.extra/usr/lib/tmpfiles.d/snapshot.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.extra/usr/share/dbus-1/system.d/systemd.test.DBusReconnect.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.extra/usr/share/dbus-1/system.d/systemd.test.ExecStopPost.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.finalize \
  /usr/lib/systemd/tests/mkosi/mkosi.functions \
  /usr/lib/systemd/tests/mkosi/mkosi.images/build/mkosi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.images/build/mkosi.conf.d/arch/mkosi.build.chroot \
  /usr/lib/systemd/tests/mkosi/mkosi.images/build/mkosi.conf.d/arch/mkosi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.images/build/mkosi.conf.d/arch/mkosi.prepare \
  /usr/lib/systemd/tests/mkosi/mkosi.images/build/mkosi.conf.d/centos-fedora/mkosi.build.chroot \
  /usr/lib/systemd/tests/mkosi/mkosi.images/build/mkosi.conf.d/centos-fedora/mkosi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.images/build/mkosi.conf.d/centos-fedora/mkosi.prepare \
  /usr/lib/systemd/tests/mkosi/mkosi.images/build/mkosi.conf.d/centos/mkosi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.images/build/mkosi.conf.d/centos/mkosi.conf.d/erofs-utils.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.images/build/mkosi.conf.d/centos/mkosi.conf.d/rpmautospec-rpm-macros.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.images/build/mkosi.conf.d/debian-ubuntu/mkosi.build.chroot \
  /usr/lib/systemd/tests/mkosi/mkosi.images/build/mkosi.conf.d/debian-ubuntu/mkosi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.images/build/mkosi.conf.d/debian-ubuntu/mkosi.conf.d/bpftool.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.images/build/mkosi.conf.d/debian-ubuntu/mkosi.conf.d/linux-tools-generic.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.images/build/mkosi.conf.d/debian-ubuntu/mkosi.prepare \
  /usr/lib/systemd/tests/mkosi/mkosi.images/build/mkosi.conf.d/fedora/mkosi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.images/build/mkosi.conf.d/nura/mkosi.build.chroot \
  /usr/lib/systemd/tests/mkosi/mkosi.images/build/mkosi.conf.d/nura/mkosi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.images/build/mkosi.conf.d/nura/mkosi.prepare \
  /usr/lib/systemd/tests/mkosi/mkosi.images/build/mkosi.conf.d/opensuse/mkosi.build.chroot \
  /usr/lib/systemd/tests/mkosi/mkosi.images/build/mkosi.conf.d/opensuse/mkosi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.images/build/mkosi.conf.d/opensuse/mkosi.prepare \
  /usr/lib/systemd/tests/mkosi/mkosi.images/minimal-0/mkosi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.images/minimal-0/mkosi.extra/opt/some_file \
  /usr/lib/systemd/tests/mkosi/mkosi.images/minimal-0/mkosi.extra/usr/lib/systemd/system/minimal-app0.service \
  /usr/lib/systemd/tests/mkosi/mkosi.images/minimal-0/mkosi.extra/usr/lib/systemd/user/minimal-app0.service \
  /usr/lib/systemd/tests/mkosi/mkosi.images/minimal-0/mkosi.postinst \
  /usr/lib/systemd/tests/mkosi/mkosi.images/minimal-1/mkosi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.images/minimal-1/mkosi.extra/opt/some_file \
  /usr/lib/systemd/tests/mkosi/mkosi.images/minimal-1/mkosi.extra/usr/lib/systemd/system/minimal-app0.service \
  /usr/lib/systemd/tests/mkosi/mkosi.images/minimal-1/mkosi.extra/usr/lib/systemd/user/minimal-app0.service \
  /usr/lib/systemd/tests/mkosi/mkosi.images/minimal-1/mkosi.postinst \
  /usr/lib/systemd/tests/mkosi/mkosi.images/minimal-base/mkosi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.images/minimal-base/mkosi.conf.d/arch.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.images/minimal-base/mkosi.conf.d/build.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.images/minimal-base/mkosi.conf.d/centos-fedora.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.images/minimal-base/mkosi.conf.d/debian-ubuntu.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.images/minimal-base/mkosi.conf.d/debian.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.images/minimal-base/mkosi.conf.d/nura.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.images/minimal-base/mkosi.conf.d/opensuse.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.images/minimal-base/mkosi.conf.d/ubuntu/mkosi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.images/minimal-base/mkosi.conf.d/ubuntu/mkosi.conf.d/coreutils-gnu.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.images/minimal-base/mkosi.conf.d/ubuntu/mkosi.conf.d/coreutils.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.images/minimal-base/mkosi.extra/etc/resolv.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.images/minimal-base/mkosi.postinst \
  /usr/lib/systemd/tests/mkosi/mkosi.initrd.conf/mkosi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.initrd.conf/mkosi.conf.d/arch.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.initrd.conf/mkosi.conf.d/build.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.initrd.conf/mkosi.conf.d/centos-fedora.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.initrd.conf/mkosi.conf.d/debian-ubuntu.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.initrd.conf/mkosi.conf.d/debian.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.initrd.conf/mkosi.conf.d/fedora.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.initrd.conf/mkosi.conf.d/nura.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.initrd.conf/mkosi.conf.d/opensuse.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.initrd.conf/mkosi.conf.d/ubuntu/mkosi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.initrd.conf/mkosi.conf.d/ubuntu/mkosi.conf.d/coreutils-gnu.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.initrd.conf/mkosi.conf.d/ubuntu/mkosi.conf.d/coreutils.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.initrd.conf/mkosi.extra/shutdown \
  /usr/lib/systemd/tests/mkosi/mkosi.initrd.conf/mkosi.extra/usr/lib/encrypted-var.repart.d/00-root.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.initrd.conf/mkosi.extra/usr/lib/systemd/system/encrypted-var.service \
  /usr/lib/systemd/tests/mkosi/mkosi.initrd.conf/mkosi.extra/usr/lib/systemd/system/initrd-run-initramfs.service \
  /usr/lib/systemd/tests/mkosi/mkosi.initrd.conf/mkosi.extra/usr/lib/systemd/system/initrd-run-mount.service \
  /usr/lib/systemd/tests/mkosi/mkosi.initrd.conf/mkosi.extra/usr/lib/systemd/system/initrd-selinux-relabel.service \
  /usr/lib/systemd/tests/mkosi/mkosi.initrd.conf/mkosi.extra/usr/lib/systemd/system/initrdcred.service \
  /usr/lib/systemd/tests/mkosi/mkosi.initrd.conf/mkosi.extra/usr/lib/systemd/system/systemd-nspawn@.service.d/fdstore.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.initrd.conf/mkosi.extra/usr/lib/systemd/system/systemd-pcrphase-initrd.service.d/exit-on-failure.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.initrd.conf/mkosi.extra/usr/lib/systemd/system/systemd-pcrphase-storage-target-mode.service.d/exit-on-failure.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.initrd.conf/mkosi.extra/usr/lib/systemd/system/user@.service.d/fdstore.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.pkgenv/mkosi.conf.d/arch.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.pkgenv/mkosi.conf.d/centos-fedora.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.pkgenv/mkosi.conf.d/debian-ubuntu.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.pkgenv/mkosi.conf.d/hyperscale.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.pkgenv/mkosi.conf.d/nura.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.pkgenv/mkosi.conf.d/opensuse.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.postinst.chroot \
  /usr/lib/systemd/tests/mkosi/mkosi.profiles/hyperscale/mkosi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.repart/00-esp.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.repart/10-disk.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.repart/20-root.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.sanitizers/mkosi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.sanitizers/mkosi.conf.d/arch.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.sanitizers/mkosi.conf.d/debian-ubuntu.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.sanitizers/mkosi.conf.d/opensuse.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.sanitizers/mkosi.extra/usr/lib/systemd/leak-sanitizer-suppressions \
  /usr/lib/systemd/tests/mkosi/mkosi.sanitizers/mkosi.extra/usr/lib/systemd/system.conf.d/10-sanitizers.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.sanitizers/mkosi.extra/usr/lib/systemd/system/iscsi-init.service.d/10-asan.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.sanitizers/mkosi.extra/usr/lib/systemd/system/service.d/10-timeout-abort.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.sanitizers/mkosi.extra/usr/lib/systemd/system/systemd-coredump@.service.d/10-asan.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.sanitizers/mkosi.extra/usr/lib/systemd/system/systemd-journald.service.d/10-stdout-tty.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.sanitizers/mkosi.postinst
```

Key output:

```text
systemd
```

---

<a id="step-39"></a>

## inventory-owners-004

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/lib/systemd/tests/mkosi/mkosi.sync \
  /usr/lib/systemd/tests/mkosi/mkosi.tools.conf/mkosi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.tools.conf/mkosi.conf.d/arch.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.tools.conf/mkosi.conf.d/centos-fedora.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.tools.conf/mkosi.conf.d/debian-ubuntu.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.tools.conf/mkosi.conf.d/fedora.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.tools.conf/mkosi.conf.d/nura.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.tools.conf/mkosi.conf.d/opensuse.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.tools.conf/mkosi.conf.d/ubuntu/mkosi.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.tools.conf/mkosi.conf.d/ubuntu/mkosi.conf.d/non-x86.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.tools.conf/mkosi.conf.d/ubuntu/mkosi.conf.d/x86.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.uki-profiles/profile1.conf \
  /usr/lib/systemd/tests/mkosi/mkosi.uki-profiles/profile2.conf \
  /usr/lib/systemd/tests/mkosi/template.cfg \
  /usr/lib/systemd/tests/run-unit-tests.py \
  /usr/lib/systemd/tests/testdata/TEST-03-JOBS.units/always-activating.service \
  /usr/lib/systemd/tests/testdata/TEST-03-JOBS.units/always-activating.socket \
  /usr/lib/systemd/tests/testdata/TEST-03-JOBS.units/counter.service \
  /usr/lib/systemd/tests/testdata/TEST-03-JOBS.units/counter.sh \
  /usr/lib/systemd/tests/testdata/TEST-03-JOBS.units/fails-on-restart-restartdirect.service \
  /usr/lib/systemd/tests/testdata/TEST-03-JOBS.units/fails-on-restart-restartdirect.target \
  /usr/lib/systemd/tests/testdata/TEST-03-JOBS.units/fails-on-restart.service \
  /usr/lib/systemd/tests/testdata/TEST-03-JOBS.units/fails-on-restart.target \
  /usr/lib/systemd/tests/testdata/TEST-03-JOBS.units/hello-after-sleep.target \
  /usr/lib/systemd/tests/testdata/TEST-03-JOBS.units/hello.service \
  /usr/lib/systemd/tests/testdata/TEST-03-JOBS.units/propagatestopto-and-pullin.target \
  /usr/lib/systemd/tests/testdata/TEST-03-JOBS.units/propagatestopto-indirect.target \
  /usr/lib/systemd/tests/testdata/TEST-03-JOBS.units/propagatestopto-only.target \
  /usr/lib/systemd/tests/testdata/TEST-03-JOBS.units/restart-on-failure.service \
  /usr/lib/systemd/tests/testdata/TEST-03-JOBS.units/sleep-infinity-restart-direct.service \
  /usr/lib/systemd/tests/testdata/TEST-03-JOBS.units/sleep-infinity-restart-normal.service \
  /usr/lib/systemd/tests/testdata/TEST-03-JOBS.units/sleep-infinity-simple.service \
  /usr/lib/systemd/tests/testdata/TEST-03-JOBS.units/sleep.service \
  /usr/lib/systemd/tests/testdata/TEST-03-JOBS.units/succeeds-on-restart-restartdirect.service \
  /usr/lib/systemd/tests/testdata/TEST-03-JOBS.units/succeeds-on-restart-restartdirect.target \
  /usr/lib/systemd/tests/testdata/TEST-03-JOBS.units/succeeds-on-restart.service \
  /usr/lib/systemd/tests/testdata/TEST-03-JOBS.units/succeeds-on-restart.sh \
  /usr/lib/systemd/tests/testdata/TEST-03-JOBS.units/succeeds-on-restart.target \
  /usr/lib/systemd/tests/testdata/TEST-03-JOBS.units/unstoppable.service \
  /usr/lib/systemd/tests/testdata/TEST-04-JOURNAL.units/delegated-cgroup-filtering.service \
  /usr/lib/systemd/tests/testdata/TEST-04-JOURNAL.units/delegated_cgroup_filtering_payload.sh \
  /usr/lib/systemd/tests/testdata/TEST-04-JOURNAL.units/delegated_cgroup_filtering_payload_child.sh \
  /usr/lib/systemd/tests/testdata/TEST-04-JOURNAL.units/forever-print-hola.service \
  /usr/lib/systemd/tests/testdata/TEST-04-JOURNAL.units/logs-filtering-syslog.py \
  /usr/lib/systemd/tests/testdata/TEST-04-JOURNAL.units/logs-filtering-syslog.service \
  /usr/lib/systemd/tests/testdata/TEST-04-JOURNAL.units/logs-filtering.service \
  /usr/lib/systemd/tests/testdata/TEST-04-JOURNAL.units/silent-success.service \
  /usr/lib/systemd/tests/testdata/TEST-04-JOURNAL.units/verbose-success.service \
  /usr/lib/systemd/tests/testdata/TEST-06-SELINUX.units/hola.service \
  /usr/lib/systemd/tests/testdata/TEST-07-PID1.units/defer-reactivation.service \
  /usr/lib/systemd/tests/testdata/TEST-07-PID1.units/defer-reactivation.timer \
  /usr/lib/systemd/tests/testdata/TEST-07-PID1.units/issue14566-repro.service \
  /usr/lib/systemd/tests/testdata/TEST-07-PID1.units/issue14566-repro.sh \
  /usr/lib/systemd/tests/testdata/TEST-07-PID1.units/issue16115-repro-1.service \
  /usr/lib/systemd/tests/testdata/TEST-07-PID1.units/issue16115-repro-2.service \
  /usr/lib/systemd/tests/testdata/TEST-07-PID1.units/issue16115-repro-3.service \
  /usr/lib/systemd/tests/testdata/TEST-07-PID1.units/issue2467.service \
  /usr/lib/systemd/tests/testdata/TEST-07-PID1.units/issue2467.socket \
  /usr/lib/systemd/tests/testdata/TEST-07-PID1.units/issue2730-alias.mount \
  /usr/lib/systemd/tests/testdata/TEST-07-PID1.units/issue2730.mount \
  /usr/lib/systemd/tests/testdata/TEST-07-PID1.units/issue27953.service \
  /usr/lib/systemd/tests/testdata/TEST-07-PID1.units/issue3166-fail-on-restart.service \
  /usr/lib/systemd/tests/testdata/TEST-07-PID1.units/local-fs.target.wants/issue2730.mount \
  /usr/lib/systemd/tests/testdata/TEST-07-PID1.units/pass-fds-to-exec-no.socket \
  /usr/lib/systemd/tests/testdata/TEST-07-PID1.units/pass-fds-to-exec-yes.socket \
  /usr/lib/systemd/tests/testdata/TEST-07-PID1.units/prefix-shell.service \
  /usr/lib/systemd/tests/testdata/TEST-16-EXTEND-TIMEOUT.units/extend-timeout.sh \
  /usr/lib/systemd/tests/testdata/TEST-16-EXTEND-TIMEOUT.units/fail-runtime.service \
  /usr/lib/systemd/tests/testdata/TEST-16-EXTEND-TIMEOUT.units/fail-start.service \
  /usr/lib/systemd/tests/testdata/TEST-16-EXTEND-TIMEOUT.units/fail-stop.service \
  /usr/lib/systemd/tests/testdata/TEST-16-EXTEND-TIMEOUT.units/success-all.service \
  /usr/lib/systemd/tests/testdata/TEST-16-EXTEND-TIMEOUT.units/success-runtime.service \
  /usr/lib/systemd/tests/testdata/TEST-16-EXTEND-TIMEOUT.units/success-start.service \
  /usr/lib/systemd/tests/testdata/TEST-16-EXTEND-TIMEOUT.units/success-stop.service \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-ExtraFileDescriptors-child.sh \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-binds-to.service \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-bound-by.service \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-fail.service \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-joins-namespace-of-1.service \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-joins-namespace-of-2.service \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-joins-namespace-of-3.service \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-joins-namespace-of-4.service \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-joins-namespace-of-5.service \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-joins-namespace-of-6.service \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-joins-namespace-of-7.service \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-joins-namespace-of-8.service \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-joins-namespace-of-9.service \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-namespaced.service \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-non-namespaced.service \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-oneshot-restartforce.sh \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-openfile-child.sh \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-openfile-server.socket \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-openfile-server@.service \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-prop-stop-one.service \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-prop-stop-two.service \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-retry-fail.service \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-retry-upheld.service \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-retry-uphold.service \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-short-lived.service \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-short-lived.sh
```

Key output:

```text
systemd
```

---

<a id="step-40"></a>

## inventory-owners-005

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-specifier-j-depends-wants.service \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-specifier-j-wants.service \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-success.service \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-upheldby-install.service \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-uphold.service \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/success-failure-test-failure.service \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/success-failure-test-success.service \
  /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/success-failure-test.service \
  /usr/lib/systemd/tests/testdata/TEST-30-ONCLOCKCHANGE.units/systemd-timedated.service.d/watchdog.conf \
  /usr/lib/systemd/tests/testdata/TEST-38-FREEZER.units/TEST-38-FREEZER-sleep.service \
  /usr/lib/systemd/tests/testdata/TEST-52-HONORFIRSTSHUTDOWN.units/test-honor-first-shutdown.service \
  /usr/lib/systemd/tests/testdata/TEST-52-HONORFIRSTSHUTDOWN.units/test-honor-first-shutdown.sh \
  /usr/lib/systemd/tests/testdata/TEST-54-CREDS.units/refresh.sh \
  /usr/lib/systemd/tests/testdata/TEST-55-OOMD.units/TEST-55-OOMD-testbloat.service \
  /usr/lib/systemd/tests/testdata/TEST-55-OOMD.units/TEST-55-OOMD-testchill.service \
  /usr/lib/systemd/tests/testdata/TEST-55-OOMD.units/TEST-55-OOMD-testmunch.service \
  /usr/lib/systemd/tests/testdata/TEST-55-OOMD.units/TEST-55-OOMD-workload.slice \
  /usr/lib/systemd/tests/testdata/TEST-55-OOMD.units/TEST-55-OOMD-workload.slice.d/99-oom.conf \
  /usr/lib/systemd/tests/testdata/TEST-62-RESTRICT-IFACES.units/TEST-62-RESTRICT-IFACES-1.service \
  /usr/lib/systemd/tests/testdata/TEST-62-RESTRICT-IFACES.units/TEST-62-RESTRICT-IFACES-2.service \
  /usr/lib/systemd/tests/testdata/TEST-62-RESTRICT-IFACES.units/TEST-62-RESTRICT-IFACES-3.service \
  /usr/lib/systemd/tests/testdata/TEST-62-RESTRICT-IFACES.units/TEST-62-RESTRICT-IFACES-4.service \
  /usr/lib/systemd/tests/testdata/TEST-62-RESTRICT-IFACES.units/TEST-62-RESTRICT-IFACES-5.service \
  /usr/lib/systemd/tests/testdata/TEST-62-RESTRICT-IFACES.units/TEST-62-RESTRICT-IFACES-6.service \
  /usr/lib/systemd/tests/testdata/TEST-63-PATH.units/test63-glob.path \
  /usr/lib/systemd/tests/testdata/TEST-63-PATH.units/test63-glob.service \
  /usr/lib/systemd/tests/testdata/TEST-63-PATH.units/test63-issue-24577-dep.service \
  /usr/lib/systemd/tests/testdata/TEST-63-PATH.units/test63-issue-24577.path \
  /usr/lib/systemd/tests/testdata/TEST-63-PATH.units/test63-issue-24577.service \
  /usr/lib/systemd/tests/testdata/TEST-63-PATH.units/test63-pr-30768.path \
  /usr/lib/systemd/tests/testdata/TEST-63-PATH.units/test63-pr-30768.service \
  /usr/lib/systemd/tests/testdata/TEST-63-PATH.units/test63.path \
  /usr/lib/systemd/tests/testdata/TEST-63-PATH.units/test63.service \
  /usr/lib/systemd/tests/testdata/TEST-65-ANALYZE.units/loopy.service \
  /usr/lib/systemd/tests/testdata/TEST-65-ANALYZE.units/loopy.service.d/compat.conf \
  /usr/lib/systemd/tests/testdata/TEST-65-ANALYZE.units/loopy2.service \
  /usr/lib/systemd/tests/testdata/TEST-65-ANALYZE.units/loopy3.service \
  /usr/lib/systemd/tests/testdata/TEST-65-ANALYZE.units/loopy4.service \
  /usr/lib/systemd/tests/testdata/TEST-66-DEVICE-ISOLATION.units/TEST-66-DEVICE-ISOLATION-device-isolation.service \
  /usr/lib/systemd/tests/testdata/TEST-74-AUX-UTILS.units/fake-imds.py \
  /usr/lib/systemd/tests/testdata/TEST-74-AUX-UTILS.units/fake-report-server.py \
  /usr/lib/systemd/tests/testdata/TEST-74-AUX-UTILS.units/proxy-echo.py \
  /usr/lib/systemd/tests/testdata/TEST-80-NOTIFYACCESS.units/fdstore-nopin.service \
  /usr/lib/systemd/tests/testdata/TEST-80-NOTIFYACCESS.units/fdstore-pin.service \
  /usr/lib/systemd/tests/testdata/TEST-80-NOTIFYACCESS.units/fdstore-pin.sh \
  /usr/lib/systemd/tests/testdata/TEST-80-NOTIFYACCESS.units/fdstore-pin.target \
  /usr/lib/systemd/tests/testdata/TEST-80-NOTIFYACCESS.units/notify-reload-harness.sh \
  /usr/lib/systemd/tests/testdata/TEST-80-NOTIFYACCESS.units/notify-reload-no-handler.service \
  /usr/lib/systemd/tests/testdata/TEST-80-NOTIFYACCESS.units/notify-reload-sigstop.service \
  /usr/lib/systemd/tests/testdata/TEST-80-NOTIFYACCESS.units/notify-reload-toggle-handler.service \
  /usr/lib/systemd/tests/testdata/TEST-80-NOTIFYACCESS.units/notify-reload-well-behaved.service \
  /usr/lib/systemd/tests/testdata/TEST-80-NOTIFYACCESS.units/notify.service \
  /usr/lib/systemd/tests/testdata/TEST-80-NOTIFYACCESS.units/reload-timeout.service \
  /usr/lib/systemd/tests/testdata/TEST-80-NOTIFYACCESS.units/reload-timeout.sh \
  /usr/lib/systemd/tests/testdata/TEST-80-NOTIFYACCESS.units/test.sh \
  /usr/lib/systemd/tests/testdata/auxv/bash.riscv64 \
  /usr/lib/systemd/tests/testdata/auxv/cat.s390x \
  /usr/lib/systemd/tests/testdata/auxv/dbus-broker-launch.aarch64 \
  /usr/lib/systemd/tests/testdata/auxv/dbus-broker-launch.amd64 \
  /usr/lib/systemd/tests/testdata/auxv/polkitd.aarch64 \
  /usr/lib/systemd/tests/testdata/auxv/resolved.arm32 \
  /usr/lib/systemd/tests/testdata/auxv/sleep.i686 \
  /usr/lib/systemd/tests/testdata/auxv/sleep32.i686 \
  /usr/lib/systemd/tests/testdata/auxv/sleep64.amd64 \
  /usr/lib/systemd/tests/testdata/auxv/sudo.aarch64 \
  /usr/lib/systemd/tests/testdata/auxv/sudo.amd64 \
  /usr/lib/systemd/tests/testdata/installed-unit-files.txt \
  /usr/lib/systemd/tests/testdata/integration-test-setup.sh \
  /usr/lib/systemd/tests/testdata/journal-data/journal-1.txt \
  /usr/lib/systemd/tests/testdata/journal-data/journal-2.txt \
  /usr/lib/systemd/tests/testdata/knot-data/knot.conf \
  /usr/lib/systemd/tests/testdata/knot-data/zones/onlinesign.test.zone \
  /usr/lib/systemd/tests/testdata/knot-data/zones/root.zone \
  /usr/lib/systemd/tests/testdata/knot-data/zones/signed.test.zone \
  /usr/lib/systemd/tests/testdata/knot-data/zones/test.zone \
  /usr/lib/systemd/tests/testdata/knot-data/zones/unsigned.test.zone \
  /usr/lib/systemd/tests/testdata/knot-data/zones/untrusted.test.zone \
  /usr/lib/systemd/tests/testdata/test-bcd/corrupt.bcd.zst \
  /usr/lib/systemd/tests/testdata/test-bcd/description-bad-type.bcd.zst \
  /usr/lib/systemd/tests/testdata/test-bcd/description-empty.bcd.zst \
  /usr/lib/systemd/tests/testdata/test-bcd/description-missing.bcd.zst \
  /usr/lib/systemd/tests/testdata/test-bcd/description-too-small.bcd.zst \
  /usr/lib/systemd/tests/testdata/test-bcd/displayorder-bad-name.bcd.zst \
  /usr/lib/systemd/tests/testdata/test-bcd/displayorder-bad-size.bcd.zst \
  /usr/lib/systemd/tests/testdata/test-bcd/displayorder-bad-type.bcd.zst \
  /usr/lib/systemd/tests/testdata/test-bcd/empty.bcd.zst \
  /usr/lib/systemd/tests/testdata/test-bcd/win10.bcd.zst \
  /usr/lib/systemd/tests/testdata/test-cgroup-mask/daughter.service \
  /usr/lib/systemd/tests/testdata/test-cgroup-mask/grandchild.service \
  /usr/lib/systemd/tests/testdata/test-cgroup-mask/nomem.slice \
  /usr/lib/systemd/tests/testdata/test-cgroup-mask/nomemleaf.service \
  /usr/lib/systemd/tests/testdata/test-cgroup-mask/parent-deep.slice \
  /usr/lib/systemd/tests/testdata/test-cgroup-mask/parent.slice \
  /usr/lib/systemd/tests/testdata/test-cgroup-mask/son.service \
  /usr/lib/systemd/tests/testdata/test-engine/a-conj.service \
  /usr/lib/systemd/tests/testdata/test-engine/a.service \
  /usr/lib/systemd/tests/testdata/test-engine/b.service \
  /usr/lib/systemd/tests/testdata/test-engine/basic.target \
  /usr/lib/systemd/tests/testdata/test-engine/c.service \
  /usr/lib/systemd/tests/testdata/test-engine/d.service
```

Key output:

```text
systemd
```

---

<a id="step-41"></a>

## inventory-owners-006

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/lib/systemd/tests/testdata/test-engine/e.service \
  /usr/lib/systemd/tests/testdata/test-engine/f.service \
  /usr/lib/systemd/tests/testdata/test-engine/g.service \
  /usr/lib/systemd/tests/testdata/test-engine/h.service \
  /usr/lib/systemd/tests/testdata/test-engine/i.service \
  /usr/lib/systemd/tests/testdata/test-engine/sysinit.target \
  /usr/lib/systemd/tests/testdata/test-engine/unit-.service.d/10-override.conf \
  /usr/lib/systemd/tests/testdata/test-engine/unit-with-.service.d/20-override.conf \
  /usr/lib/systemd/tests/testdata/test-engine/unit-with-multiple-.service.d/20-override.conf \
  /usr/lib/systemd/tests/testdata/test-engine/unit-with-multiple-.service.d/30-override.conf \
  /usr/lib/systemd/tests/testdata/test-engine/unit-with-multiple-dashes.service \
  /usr/lib/systemd/tests/testdata/test-engine/unit-with-multiple-dashes.service.d/10-override.conf \
  /usr/lib/systemd/tests/testdata/test-execute/exec-ambientcapabilities-dynuser.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-ambientcapabilities-merge-nfsnobody.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-ambientcapabilities-merge-nobody.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-ambientcapabilities-merge.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-ambientcapabilities-nfsnobody.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-ambientcapabilities-nobody.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-ambientcapabilities.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-basic.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-bindpaths.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-capabilityboundingset-invert.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-capabilityboundingset-merge.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-capabilityboundingset-reset.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-capabilityboundingset-simple.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-condition-failed.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-condition-skip.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-cpuaffinity1.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-cpuaffinity2.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-cpuaffinity3.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-credentials-dir-specifier.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-dynamicuser-fixeduser-adm.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-dynamicuser-fixeduser-games.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-dynamicuser-fixeduser-one-supplementarygroup.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-dynamicuser-fixeduser.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-dynamicuser-runtimedirectory1.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-dynamicuser-runtimedirectory2.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-dynamicuser-runtimedirectory3.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-dynamicuser-statedir-migrate-step1.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-dynamicuser-statedir-migrate-step2.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-dynamicuser-statedir.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-dynamicuser-supplementarygroups.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-environment-empty.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-environment-multiple.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-environment-no-substitute.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-environment.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-environmentfile.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-execsearchpath-environment-path-set.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-execsearchpath-environment.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-execsearchpath-environmentfile-set.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-execsearchpath-environmentfile.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-execsearchpath-passenvironment-set.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-execsearchpath-passenvironment.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-execsearchpath-unit-specifier.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-execsearchpath.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-group-nfsnobody.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-group-nobody.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-group-nogroup.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-group.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-ignoresigpipe-no.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-ignoresigpipe-yes.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-inaccessiblepaths-mount-propagation.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-inaccessiblepaths-sys.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-ioschedulingclass-best-effort.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-ioschedulingclass-idle.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-ioschedulingclass-none.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-ioschedulingclass-realtime.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-load-credential.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-mount-apivfs-no.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-networknamespacepath-privatemounts-no.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-networknamespacepath-privatemounts-yes.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-noexecpaths-simple.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-oomscoreadjust-negative.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-oomscoreadjust-positive.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-passenvironment-absent.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-passenvironment-empty.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-passenvironment-repeated.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-passenvironment.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-personality-aarch64.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-personality-loongarch64.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-personality-ppc64.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-personality-ppc64le.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-personality-s390.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-personality-s390x.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-personality-x86-64.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-personality-x86.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-privatedevices-bind.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-privatedevices-disabled-by-prefix.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-privatedevices-no-capability-mknod.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-privatedevices-no-capability-sys-rawio.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-privatedevices-no.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-privatedevices-yes-capability-mknod.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-privatedevices-yes-capability-sys-rawio.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-privatedevices-yes-with-group.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-privatedevices-yes.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-privatenetwork-yes-privatemounts-no.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-privatenetwork-yes-privatemounts-yes.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-privatetmp-disabled-by-prefix.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-privatetmp-disconnected-after-and-requires-for-var.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-privatetmp-disconnected-after-and-wants-for-var.service
```

Key output:

```text
systemd
```

---

<a id="step-42"></a>

## inventory-owners-007

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/lib/systemd/tests/testdata/test-execute/exec-privatetmp-disconnected-defaultdependencies-no.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-privatetmp-disconnected-nodefaultdeps-nor-sandboxing.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-privatetmp-disconnected-requires-mounts-for-var.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-privatetmp-disconnected-wants-mounts-for-var.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-privatetmp-disconnected.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-privatetmp-no.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-privatetmp-yes.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-protecthome-tmpfs-vs-protectsystem-strict.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-protectkernellogs-no-capabilities.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-protectkernellogs-yes-capabilities.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-protectkernelmodules-no-capabilities.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-protectkernelmodules-yes-capabilities.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-protectkernelmodules-yes-mount-propagation.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-readonlypaths-mount-propagation.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-readonlypaths-simple.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-readonlypaths-with-bindpaths.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-readonlypaths.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-readwritepaths-mount-propagation.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-restrictnamespaces-merge-all.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-restrictnamespaces-merge-and.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-restrictnamespaces-merge-or.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-restrictnamespaces-mnt-deny-list.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-restrictnamespaces-mnt.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-restrictnamespaces-no.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-restrictnamespaces-yes.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-runtimedirectory-mode.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-runtimedirectory-owner-nfsnobody.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-runtimedirectory-owner-nobody.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-runtimedirectory-owner-nogroup.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-runtimedirectory-owner.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-runtimedirectory.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-runtimedirectory@.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-set-credential.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-specifier-interpolation.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-specifier-system.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-specifier-user.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-specifier.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-specifier@.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-standardinput-data.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-standardinput-file-cat.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-standardinput-file.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-standardoutput-append.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-standardoutput-file.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-standardoutput-truncate.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-supplementarygroups-multiple-groups-default-group-user.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-supplementarygroups-multiple-groups-withgid.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-supplementarygroups-multiple-groups-withuid.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-supplementarygroups-single-group-user.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-supplementarygroups-single-group.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-supplementarygroups.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-systemcallerrornumber-name.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-systemcallerrornumber-number.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-systemcallfilter-failing.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-systemcallfilter-failing2.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-systemcallfilter-failing3.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-systemcallfilter-nonewprivileges-bounding1.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-systemcallfilter-nonewprivileges-bounding2.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-systemcallfilter-nonewprivileges-protectclock.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-systemcallfilter-nonewprivileges.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-systemcallfilter-not-failing.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-systemcallfilter-not-failing2.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-systemcallfilter-not-failing3.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-systemcallfilter-override-error-action.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-systemcallfilter-override-error-action2.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-systemcallfilter-system-user-nfsnobody.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-systemcallfilter-system-user-nobody.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-systemcallfilter-system-user.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-systemcallfilter-with-errno-in-allow-list.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-systemcallfilter-with-errno-multi.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-systemcallfilter-with-errno-name.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-systemcallfilter-with-errno-number.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-systemcallfilter-writing-handoff-timestamp.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-temporaryfilesystem-options.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-temporaryfilesystem-ro.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-temporaryfilesystem-rw.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-temporaryfilesystem-usr.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-umask-0177.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-umask-default.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-umask-namespace.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-unsetenvironment.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-user-nfsnobody.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-user-nobody.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-user.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-workingdirectory-trailing-dot.service \
  /usr/lib/systemd/tests/testdata/test-execute/exec-workingdirectory.service \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-01-dev-nfs.expected/initrd-usr-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-01-dev-nfs.input \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-02-dhcp.expected/initrd-usr-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-02-dhcp.input \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-03-dhcp6.expected/initrd-usr-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-03-dhcp6.input \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-04-nfs.expected/initrd-usr-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-04-nfs.input \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-05-nfs4.expected/initrd-usr-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-05-nfs4.input \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-06-ipv4.expected/initrd-usr-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-06-ipv4.input \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-07-ipv6.expected/initrd-usr-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-07-ipv6.input \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-08-implicit-nfs.expected/initrd-usr-fs.target.requires/sysroot.mount
```

Key output:

```text
systemd
```

---

<a id="step-43"></a>

## inventory-owners-008

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-08-implicit-nfs.input \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-09-cifs.expected/initrd-usr-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-09-cifs.input \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-10-iscsi.expected/initrd-usr-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-10-iscsi.input \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-11-live.expected/initrd-usr-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-11-live.input \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-12-dev-sdx.expected/initrd-root-device.target.d/50-root-device.conf \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-12-dev-sdx.expected/initrd-root-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-12-dev-sdx.expected/initrd-usr-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-12-dev-sdx.expected/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-12-dev-sdx.expected/systemd-fsck-root.service \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-12-dev-sdx.input \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-13-label.expected/initrd-root-device.target.d/50-root-device.conf \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-13-label.expected/initrd-root-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-13-label.expected/initrd-usr-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-13-label.expected/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-13-label.expected/systemd-fsck-root.service \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-13-label.input \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-14-uuid.expected/initrd-root-device.target.d/50-root-device.conf \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-14-uuid.expected/initrd-root-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-14-uuid.expected/initrd-usr-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-14-uuid.expected/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-14-uuid.expected/systemd-fsck-root.service \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-14-uuid.input \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-15-partuuid.expected/initrd-root-device.target.d/50-root-device.conf \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-15-partuuid.expected/initrd-root-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-15-partuuid.expected/initrd-usr-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-15-partuuid.expected/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-15-partuuid.expected/systemd-fsck-root.service \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-15-partuuid.input \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-16-tmpfs.expected/initrd-root-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-16-tmpfs.expected/initrd-usr-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-16-tmpfs.expected/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-16-tmpfs.input \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-17-initrd-sysroot.fstab.expected.sysroot/local-fs.target.requires/sysroot-usr.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-17-initrd-sysroot.fstab.expected.sysroot/local-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-17-initrd-sysroot.fstab.expected.sysroot/local-fs.target.wants/systemd-remount-fs.service \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-17-initrd-sysroot.fstab.expected.sysroot/sysroot-usr.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-17-initrd-sysroot.fstab.expected.sysroot/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-17-initrd-sysroot.fstab.expected/initrd-fs.target.requires/sysroot-usr.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-17-initrd-sysroot.fstab.expected/initrd-root-device.target.d/50-root-device.conf \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-17-initrd-sysroot.fstab.expected/initrd-root-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-17-initrd-sysroot.fstab.expected/initrd-usr-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-17-initrd-sysroot.fstab.expected/initrd-usr-fs.target.requires/sysusr-usr.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-17-initrd-sysroot.fstab.expected/sysroot-usr.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-17-initrd-sysroot.fstab.expected/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-17-initrd-sysroot.fstab.expected/systemd-fsck-root.service \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-17-initrd-sysroot.fstab.expected/sysusr-usr.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-17-initrd-sysroot.fstab.input \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/foo.service.requires/mnt-requiredby.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/foo.service.wants/mnt-wantedby.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/foo.service.wants/mnt-wantedbyx2dautomount.automount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/local-fs.target.d/50-order-systemd-growfs@mnt-growfs.service.conf \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/local-fs.target.requires/mnt-after.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/local-fs.target.requires/mnt-automount1.automount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/local-fs.target.requires/mnt-before.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/local-fs.target.requires/mnt-growfs.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/local-fs.target.requires/mnt-mkfs.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/local-fs.target.requires/mnt-pcrfs.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/local-fs.target.requires/mnt-reqmounts.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/local-fs.target.requires/mnt-requires.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/local-fs.target.requires/mnt-rwonly.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/local-fs.target.requires/mnt-timeout.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/local-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/local-fs.target.wants/mnt-automount2.automount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/local-fs.target.wants/mnt-nofail.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/local-fs.target.wants/systemd-remount-fs.service \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/mnt-after.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/mnt-automount1.automount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/mnt-automount1.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/mnt-automount2.automount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/mnt-automount2.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/mnt-before.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/mnt-growfs.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/mnt-growfs.mount.wants/systemd-growfs@mnt-growfs.service \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/mnt-mkfs.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/mnt-mkfs.mount.requires/systemd-makefs@dev-sdx12.service \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/mnt-noauto.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/mnt-nofail.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/mnt-pcrfs.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/mnt-reqmounts.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/mnt-requiredby.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/mnt-requires.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/mnt-rwonly.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/mnt-timeout.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/mnt-wantedby.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/mnt-wantedbyx2dautomount.automount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/mnt-wantedbyx2dautomount.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected.sysroot/systemd-makefs@dev-sdx12.service \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/foo.service.requires/mnt-requiredby.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/foo.service.wants/mnt-wantedby.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/foo.service.wants/mnt-wantedbyx2dautomount.automount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/initrd-root-device.target.d/50-root-device.conf \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/initrd-root-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/initrd-usr-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/local-fs.target.d/50-order-systemd-growfs@mnt-growfs.service.conf \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/local-fs.target.requires/mnt-after.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/local-fs.target.requires/mnt-automount1.automount
```

Key output:

```text
systemd
```

---

<a id="step-44"></a>

## inventory-owners-009

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/local-fs.target.requires/mnt-before.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/local-fs.target.requires/mnt-growfs.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/local-fs.target.requires/mnt-mkfs.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/local-fs.target.requires/mnt-pcrfs.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/local-fs.target.requires/mnt-reqmounts.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/local-fs.target.requires/mnt-requires.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/local-fs.target.requires/mnt-rwonly.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/local-fs.target.requires/mnt-timeout.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/local-fs.target.wants/mnt-automount2.automount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/local-fs.target.wants/mnt-nofail.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/mnt-after.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/mnt-automount1.automount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/mnt-automount1.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/mnt-automount2.automount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/mnt-automount2.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/mnt-before.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/mnt-growfs.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/mnt-growfs.mount.wants/systemd-growfs@mnt-growfs.service \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/mnt-mkfs.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/mnt-mkfs.mount.requires/systemd-makefs@dev-sdx12.service \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/mnt-noauto.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/mnt-nofail.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/mnt-pcrfs.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/mnt-reqmounts.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/mnt-requiredby.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/mnt-requires.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/mnt-rwonly.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/mnt-timeout.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/mnt-wantedby.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/mnt-wantedbyx2dautomount.automount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/mnt-wantedbyx2dautomount.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/systemd-fsck-root.service \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/systemd-makefs@dev-sdx12.service \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.input \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-19-mounts-from-cmdline.expected.sysroot/foo-also_in_initrd.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-19-mounts-from-cmdline.expected.sysroot/foo-not_in_initrd.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-19-mounts-from-cmdline.expected.sysroot/local-fs.target.requires/foo-also_in_initrd.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-19-mounts-from-cmdline.expected.sysroot/local-fs.target.requires/foo-not_in_initrd.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-19-mounts-from-cmdline.expected.sysroot/local-fs.target.requires/usr.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-19-mounts-from-cmdline.expected.sysroot/usr.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-19-mounts-from-cmdline.expected/hoge-without_fstype.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-19-mounts-from-cmdline.expected/hoge-without_options.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-19-mounts-from-cmdline.expected/hoge-withx20space.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-19-mounts-from-cmdline.expected/initrd-fs.target.requires/sysroot-foo-also_in_initrd.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-19-mounts-from-cmdline.expected/initrd-fs.target.requires/sysroot-usr.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-19-mounts-from-cmdline.expected/initrd-root-device.target.d/50-root-device.conf \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-19-mounts-from-cmdline.expected/initrd-root-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-19-mounts-from-cmdline.expected/initrd-usr-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-19-mounts-from-cmdline.expected/initrd-usr-fs.target.requires/sysusr-usr.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-19-mounts-from-cmdline.expected/local-fs.target.requires/hoge-without_fstype.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-19-mounts-from-cmdline.expected/local-fs.target.requires/hoge-without_options.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-19-mounts-from-cmdline.expected/remote-fs.target.requires/hoge-withx20space.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-19-mounts-from-cmdline.expected/sysroot-foo-also_in_initrd.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-19-mounts-from-cmdline.expected/sysroot-usr.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-19-mounts-from-cmdline.expected/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-19-mounts-from-cmdline.expected/systemd-fsck-root.service \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-19-mounts-from-cmdline.expected/systemd-fsck-usr.service \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-19-mounts-from-cmdline.expected/sysusr-usr.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-19-mounts-from-cmdline.input \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-20-swap-from-cmdline.expected.container/initrd-usr-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-20-swap-from-cmdline.expected.sysroot/dev-sdy5.swap \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-20-swap-from-cmdline.expected.sysroot/dev-sdy6.swap \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-20-swap-from-cmdline.expected.sysroot/swap.target.requires/dev-sdy5.swap \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-20-swap-from-cmdline.expected.sysroot/swap.target.requires/dev-sdy6.swap \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-20-swap-from-cmdline.expected/dev-sdy1.swap \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-20-swap-from-cmdline.expected/dev-sdy2.swap \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-20-swap-from-cmdline.expected/dev-sdy2.swap.requires/systemd-mkswap@dev-sdy2.service \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-20-swap-from-cmdline.expected/dev-sdy3.swap \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-20-swap-from-cmdline.expected/dev-sdy3.swap.requires/systemd-mkswap@dev-sdy3.service \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-20-swap-from-cmdline.expected/dev-sdy4.swap \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-20-swap-from-cmdline.expected/dev-sdy5.swap \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-20-swap-from-cmdline.expected/initrd-usr-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-20-swap-from-cmdline.expected/swap.target.requires/dev-sdy1.swap \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-20-swap-from-cmdline.expected/swap.target.requires/dev-sdy2.swap \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-20-swap-from-cmdline.expected/swap.target.requires/dev-sdy4.swap \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-20-swap-from-cmdline.expected/swap.target.requires/dev-sdy5.swap \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-20-swap-from-cmdline.expected/swap.target.wants/dev-sdy3.swap \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-20-swap-from-cmdline.expected/systemd-mkswap@dev-sdy2.service \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-20-swap-from-cmdline.expected/systemd-mkswap@dev-sdy3.service \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-20-swap-from-cmdline.input \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-21-swap-netdev.fstab.expected.container.sysroot/local-fs.target.wants/systemd-remount-fs.service \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-21-swap-netdev.fstab.expected.container/initrd-usr-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-21-swap-netdev.fstab.expected.sysroot/dev-sdx1.device.d/50-netdev-dependencies.conf \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-21-swap-netdev.fstab.expected.sysroot/dev-sdx1.swap \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-21-swap-netdev.fstab.expected.sysroot/local-fs.target.wants/systemd-remount-fs.service \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-21-swap-netdev.fstab.expected.sysroot/remote-fs.target.requires/dev-sdx1.swap \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-21-swap-netdev.fstab.expected/dev-sdx1.device.d/50-netdev-dependencies.conf \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-21-swap-netdev.fstab.expected/dev-sdx1.swap \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-21-swap-netdev.fstab.expected/initrd-usr-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-21-swap-netdev.fstab.expected/remote-fs.target.requires/dev-sdx1.swap \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-21-swap-netdev.fstab.input \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-22-bind.expected/initrd-root-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-22-bind.expected/initrd-usr-fs.target.requires/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-22-bind.expected/sysroot.mount \
  /usr/lib/systemd/tests/testdata/test-fstab-generator/test-22-bind.input \
  /usr/lib/systemd/tests/testdata/test-journals/afl-corrupted-journals.tar.zst \
  /usr/lib/systemd/tests/testdata/test-journals/corrupted/id:000000,sig:06,src:000711,time:110015157,execs:33104794,op:MOpt_havoc,rep:2.zst \
  /usr/lib/systemd/tests/testdata/test-journals/corrupted/id:000000,src:000031,time:210669947,execs:34191940,op:havoc,rep:32.zst \
  /usr/lib/systemd/tests/testdata/test-journals/corrupted/zstd-truncated-frame.zst
```

Key output:

```text
systemd
```

---

<a id="step-45"></a>

## inventory-owners-010

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/lib/systemd/tests/testdata/test-journals/no-rtc/system.journal.zst \
  '/usr/lib/systemd/tests/testdata/test-journals/no-rtc/system@0005ebbfd42fc981-39a8842ec948769a.journal~.zst' \
  '/usr/lib/systemd/tests/testdata/test-journals/no-rtc/system@0005ebbfd4346b9f-43185b46162d9fa5.journal~.zst' \
  '/usr/lib/systemd/tests/testdata/test-journals/no-rtc/system@0005ebbfd4385848-2e5dff5354ab9bcf.journal~.zst' \
  /usr/lib/systemd/tests/testdata/test-journals/no-rtc/user-1000.journal.zst \
  '/usr/lib/systemd/tests/testdata/test-journals/no-rtc/user-1000@0005ebbfd660bcbe-dbef2eee11f4b575.journal~.zst' \
  '/usr/lib/systemd/tests/testdata/test-journals/no-rtc/user-1000@0005ebbfe89faec4-a5e890e7b00bedd1.journal~.zst' \
  /usr/lib/systemd/tests/testdata/test-keymap-util/kbd-model-map \
  /usr/lib/systemd/tests/testdata/test-network-generator-conversion/test-01-dhcp.expected/71-default.network \
  /usr/lib/systemd/tests/testdata/test-network-generator-conversion/test-01-dhcp.input \
  /usr/lib/systemd/tests/testdata/test-network-generator-conversion/test-02-bridge.expected/70-bridge99.netdev \
  /usr/lib/systemd/tests/testdata/test-network-generator-conversion/test-02-bridge.expected/70-bridge99.network \
  /usr/lib/systemd/tests/testdata/test-network-generator-conversion/test-02-bridge.expected/70-eth0.network \
  /usr/lib/systemd/tests/testdata/test-network-generator-conversion/test-02-bridge.expected/70-eth1.network \
  /usr/lib/systemd/tests/testdata/test-network-generator-conversion/test-02-bridge.input \
  /usr/lib/systemd/tests/testdata/test-network-generator-conversion/test-03-issue-14319.expected/70-enp3s0.network \
  /usr/lib/systemd/tests/testdata/test-network-generator-conversion/test-03-issue-14319.input \
  /usr/lib/systemd/tests/testdata/test-network/conf/00-debug-net.rules \
  /usr/lib/systemd/tests/testdata/test-network/conf/10-dhcp-client-id-duid.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/10-dhcp-client-id-mac.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/10-dropin-test.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/10-dropin-test.netdev.d/mac.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/10-dropin-test.netdev.d/name.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/11-dummy-mtu.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/11-dummy-unmanaged.link \
  /usr/lib/systemd/tests/testdata/test-network/conf/11-dummy.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/11-dummy.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/11-test-unit-file.link \
  /usr/lib/systemd/tests/testdata/test-network/conf/11-test-unit-file.link.d/dropin.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/11-test-unit-file.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/11-test-unit-file.netdev.d/dropin.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/11-test-unit-file.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/11-test-unit-file.network.d/dropin.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/12-dummy-altname.link \
  /usr/lib/systemd/tests/testdata/test-network/conf/12-dummy-mac.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/12-dummy-match-altname.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/12-dummy-match-mac-01.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/12-dummy-match-mac-02.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/12-dummy-match-renamed.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/12-dummy-mtu.link \
  /usr/lib/systemd/tests/testdata/test-network/conf/12-dummy-mtu.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/12-dummy-no-address.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/12-dummy-rename-to-altname.link \
  /usr/lib/systemd/tests/testdata/test-network/conf/12-dummy.link \
  /usr/lib/systemd/tests/testdata/test-network/conf/12-dummy.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/12-dummy.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/12-dummy.network.d/ipv6-mtu-1400.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/12-dummy.network.d/ipv6-mtu-1550.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/12-dummy.network.d/mtu.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/13-dummy.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/13-not-match-udev-property.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/14-dummy.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/14-match-udev-property.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/15-name-conflict-test.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/21-bond-802.3ad.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/21-bond-802.3ad.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/21-dummy-bond-slave.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/21-macvlan.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/21-macvtap.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/21-vlan-on-bond.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/21-vlan-on-bond.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/21-vlan-test1.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/21-vlan-test1.network.d/override.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/21-vlan.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/21-vlan.netdev.d/override.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/21-vlan.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/23-active-slave.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/23-bond199.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/23-emit-lldp.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/23-keep-master.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/23-primary-slave.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/24-keep-configuration-static.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/24-keep-configuration-yes.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/24-lldp.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/24-rps-cpu-disable.link \
  /usr/lib/systemd/tests/testdata/test-network/conf/24-rps-cpu-empty.link \
  /usr/lib/systemd/tests/testdata/test-network/conf/24-rps-cpu-invalid.link \
  /usr/lib/systemd/tests/testdata/test-network/conf/24-search-domain.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-6rd-tunnel.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-6rd.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-activation-policy.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-activation-policy.network.d/always-down.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-activation-policy.network.d/always-up.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-activation-policy.network.d/bound.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-activation-policy.network.d/down.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-activation-policy.network.d/manual.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-activation-policy.network.d/required-no.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-activation-policy.network.d/required-yes.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-activation-policy.network.d/up.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-address-ipv4acd-veth99.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-address-ipv4acd-veth99.network.d/conflict-address.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-address-link-section.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-address-peer-ipv4.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-address-static.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-address-static.network.d/10-many-address.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-address-static.network.d/10-override.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-address-static.network.d/20-clear-addresses.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-agent-bridge-port.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-agent-bridge.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-agent-bridge.network
```

Key output:

```text
systemd
```

---

<a id="step-46"></a>

## inventory-owners-011

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-agent-client-peer.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-agent-client.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-agent-server-peer.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-agent-veth-client.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-bareudp.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-batadv.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-bind-carrier.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-bond-active-backup-slave.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-bond-balanced-tlb.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-bond-fail-over-mac.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-bond-fail-over-mac.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-bond-property.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-bond-slave.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-bond.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-bond99.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-bootp-client.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-bridge-configure-without-carrier.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-bridge.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-bridge.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-bridge99-ignore-carrier-loss.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-bridge99.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-default.link \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client-allow-list.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client-allow-list.network.d/00-allow-list.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client-allow-list.network.d/10-deny-list.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client-anonymize.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client-fqdn-hostname.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client-gateway-onlink-implicit.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client-ipv4-only.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client-ipv4-use-routes-use-gateway.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client-ipv4-use-routes-use-gateway.network.d/use-dns-and-ntp-routes-False.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client-ipv4-use-routes-use-gateway.network.d/use-dns-and-ntp-routes-True.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client-ipv4-use-routes-use-gateway.network.d/use-gateway-False.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client-ipv4-use-routes-use-gateway.network.d/use-gateway-True.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client-ipv4-use-routes-use-gateway.network.d/use-routes-False.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client-ipv4-use-routes-use-gateway.network.d/use-routes-True.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client-ipv6-only-custom-client-identifier.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client-ipv6-only-mode.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client-ipv6-only.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client-keep-configuration-dynamic-on-stop.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client-keep-configuration-dynamic.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client-resolve-hook.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client-simple-hostname.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client-simple.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client-static-lease.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client-timezone-router.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client-use-dns-ipv4-and-ra.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client-use-dns-ipv4.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client-use-dns-no.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client-use-dns-yes.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client-vrf.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client-with-ipv4ll.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-client.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-pd-downstream-dummy97.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-pd-downstream-dummy98.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-pd-downstream-dummy99.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-pd-downstream-test1.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-pd-downstream-veth97-peer.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-pd-downstream-veth97.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-pd-downstream-veth98-peer.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-pd-downstream-veth98.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-relay-downstream.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-relay-upstream.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-relay.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-server-downstream.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-server-ipv6-only-mode.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-server-null-server-address.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-server-resolve-hook.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-server-static-hostname.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-server-static-lease.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-server-timezone-router.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-server-uplink.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-server-veth-peer.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp-server.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp4-6rd-server.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp4-6rd-upstream.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp6pd-server.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp6pd-upstream-no-address.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp6pd-upstream-no-assign.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dhcp6pd-upstream.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dummy.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-dummy.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-erspan.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-erspan0-tunnel-local-any.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-erspan0-tunnel.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-erspan1-tunnel-local-any.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-erspan1-tunnel.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-erspan2-tunnel-local-any.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-erspan2-tunnel.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-fibrule-invert.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-fibrule-l3mdev.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-fibrule-port-range.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-fibrule-uidrange.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-fou-gre.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-fou-gretap.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-fou-ipip.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-fou-ipproto-gre.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-fou-ipproto-ipip.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-fou-sit.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-gateway-clear-routes.network
```

Key output:

```text
systemd
```

---

<a id="step-47"></a>

## inventory-owners-012

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-gateway-next-static.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-gateway-static.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-geneve.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-global-ipv6-privacy-extensions.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-gre-tunnel-any-any.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-gre-tunnel-local-any.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-gre-tunnel-remote-any.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-gre-tunnel.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-gretap-tunnel-local-any.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-gretap-tunnel.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-gretap.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-gretun.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-hsr.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-hsr.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ifb.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ip6gre-tunnel-any-any.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ip6gre-tunnel-local-any.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ip6gre-tunnel-remote-any.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ip6gre-tunnel.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ip6gretap-tunnel-local-any.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ip6gretap-tunnel.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ip6gretap.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ip6gretun.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ip6tnl-slaac.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ip6tnl-tunnel-external.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ip6tnl-tunnel-local-any.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ip6tnl-tunnel-local-slaac.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ip6tnl-tunnel-local-slaac.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ip6tnl-tunnel-remote-any.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ip6tnl-tunnel.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ip6tnl.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipip-tunnel-any-any.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipip-tunnel-independent-loopback.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipip-tunnel-independent.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipip-tunnel-local-any.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipip-tunnel-remote-any.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipip-tunnel.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipip.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipv4-proxy-arp-disabled.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipv4-proxy-arp.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipv6-address-label-section.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipv6-neigh-retrans-time-0s.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipv6-neigh-retrans-time-3s.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipv6-neigh-retrans-time-4s.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipv6-neigh-retrans-time-infinity.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipv6-neigh-retrans-time-invalid.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipv6-neigh-retrans-time-toobig.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipv6-prefix-veth-static-route.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipv6-prefix-veth-token-prefixstable-without-address.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipv6-prefix-veth-token-prefixstable.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipv6-prefix-veth-token-static.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipv6-prefix-veth.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipv6-prefix.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipv6-proxy-ndp.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipv6ra-prefix-client-deny-list.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipv6ra-prefix-client.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipv6ra-prefix.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipv6ra-uplink.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipvlan.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipvlan.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipvtap.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-ipvtap.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-isatap-tunnel.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-isatap.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-l2tp-dummy.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-l2tp-ip.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-l2tp-udp.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-l2tp.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-link-local-addressing-no.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-link-local-addressing-yes.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-link-section-unmanaged.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-macsec.key \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-macsec.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-macsec.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-macvlan.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-macvtap.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-neighbor-dummy.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-neighbor-dummy.network.d/10-step1.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-neighbor-dummy.network.d/10-step2.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-neighbor-dummy.network.d/10-step3.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-neighbor-ip.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-neighbor-ipv6.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-netdevsim.link \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-nexthop-1.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-nexthop-2.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-nexthop-dummy-1.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-nexthop-dummy-2.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-nexthop-nothing.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-nexthop-test1.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-nlmon.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-prefix-route-with-vrf.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-prefix-route-without-vrf.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-cake.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-clsact.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-codel.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-drr.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-ets.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-fq.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-fq_codel.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-fq_pie.network
```

Key output:

```text
systemd
```

---

<a id="step-48"></a>

## inventory-owners-013

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-gred.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-hhf.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-htb-fifo.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-ingress.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-mq.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-multiq.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-netem-compat.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-netem.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-pie.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-qfq.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-sfb.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-sfq.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-tbf.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-teql.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-route-congctl.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-route-ipv6-src.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-route-preferred-source.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-route-static-issue-35047.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-route-static-issue-35047.network.d/step1.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-route-static-issue-35047.network.d/step2.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-route-static-issue-37714.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-route-static-issue-40106-dummy.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-route-static-issue-40106-vlan.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-route-static-issue-40106-vlan.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-route-static-test1.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-route-static.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-route-via-ipv6.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-route-vrf.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-routing-policy-rule-dummy98.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-routing-policy-rule-manual.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-routing-policy-rule-reconfigure1.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-routing-policy-rule-reconfigure2.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-routing-policy-rule-test1.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-rps-cpu-0-1.link \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-rps-cpu-0-empty.link \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-rps-cpu-0-invalid.link \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-rps-cpu-0.link \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-rps-cpu-1.link \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-rps-cpu-all.link \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-rps-cpu-multi.link \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-sit-dhcp4.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-sit-dhcp4.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-sit-tunnel-any-any.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-sit-tunnel-local-any.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-sit-tunnel-remote-any.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-sit-tunnel.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-sit.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-sriov-udev.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-sriov.link \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-sriov.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-state-file-tests.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-sysctl-disable-ipv6.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-sysctl-mpls.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-sysctl.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-sysctl.network.d/25-ipv6-privacy-extensions.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-tap.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-test1.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-test1.network.d/configure-without-carrier.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-test1.network.d/ignore-carrier-loss-no.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-tun.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-tunnel-any-any.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-tunnel-local-any.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-tunnel-remote-any.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-tunnel.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-vcan.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-vcan98.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-vcan98.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-veth-bridge-captive.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-veth-bridge.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-veth-client-captive.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-veth-client.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-veth-client.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-veth-downstream-veth97.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-veth-downstream-veth98.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-veth-mtu.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-veth-peer-no-address.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-veth-peer.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-veth-router-captive.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-veth-router-captive.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-veth-router-high.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-veth-router-high.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-veth-router-hop-limit.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-veth-router-low.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-veth-router-low.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-veth-router.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-veth.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-vrf.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-vrf.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-vti-tunnel-any-any.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-vti-tunnel-local-any.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-vti-tunnel-remote-any.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-vti-tunnel.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-vti.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-vti6-tunnel-local-any.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-vti6-tunnel-remote-any.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-vti6-tunnel.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-vti6.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-vxcan.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-vxlan-external.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-vxlan-external.network
```

Key output:

```text
systemd
```

---

<a id="step-49"></a>

## inventory-owners-014

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-vxlan-independent.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-vxlan-ipv6.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-vxlan-ipv6.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-vxlan-local-slaac.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-vxlan-local-slaac.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-vxlan-test1.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-vxlan-veth99.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-vxlan.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-vxlan.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-wireguard-23-peers.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-wireguard-23-peers.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-wireguard-endpoint-peer0-cred.txt \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-wireguard-no-peer-private-key-cred.txt \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-wireguard-no-peer.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-wireguard-no-peer.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-wireguard-preshared-key-peer2-cred.txt \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-wireguard-preshared-key.txt \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-wireguard-private-key.txt \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-wireguard-public-key.txt \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-wireguard.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-wireguard.netdev.d/peer.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-wireguard.netdev.d/peer1.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-wireguard.netdev.d/peer2.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-wireguard.netdev.d/private-key.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-wireguard.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-wwan-ipv4v6.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-xfrm-independent.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-xfrm.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/25-xfrm.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/26-bridge-configure-without-carrier.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/26-bridge-issue-20373.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/26-bridge-mac-master.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/26-bridge-mac-slave.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/26-bridge-mac.link \
  /usr/lib/systemd/tests/testdata/test-network/conf/26-bridge-mac.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/26-bridge-mdb-master.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/26-bridge-mdb-slave.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/26-bridge-slave-interface-1.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/26-bridge-slave-interface-2.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/26-bridge-vlan-master-issue-20373.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/26-bridge-vlan-master.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/26-bridge-vlan-master.network.d/10-override.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/26-bridge-vlan-master.network.d/20-override.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/26-bridge-vlan-master.network.d/30-override.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/26-bridge-vlan-slave-issue-20373.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/26-bridge-vlan-slave.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/26-bridge-vlan-slave.network.d/10-override.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/26-bridge-vlan-slave.network.d/20-override.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/26-bridge-vlan-slave.network.d/30-override.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/26-bridge-vlan-tunnel.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/26-bridge.netdev \
  /usr/lib/systemd/tests/testdata/test-network/conf/26-link-local-addressing-ipv6.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/26-macsec.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/26-netdev-link-local-addressing-yes.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/80-6rd-tunnel.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/85-static-ipv6.network \
  /usr/lib/systemd/tests/testdata/test-network/conf/85-unmanaged.link \
  /usr/lib/systemd/tests/testdata/test-network/conf/isc-dhcpd-dhcp6pd-no-range.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/isc-dhcpd-dhcp6pd.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/mock-modem-manager.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/networkd-address-label.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/networkd-manage-foreign-nexthops-no.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/networkd-manage-foreign-routes-no.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/networkd-manage-foreign-rules-no.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/persist-leases-no.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/persist-leases-runtime.conf \
  /usr/lib/systemd/tests/testdata/test-network/conf/radvd/captive-portal.conf \
  /usr/lib/systemd/tests/testdata/test-network/systemd-networkd-tests.py \
  /usr/lib/systemd/tests/testdata/test-path-util/script.sh \
  /usr/lib/systemd/tests/testdata/test-path/basic.target \
  /usr/lib/systemd/tests/testdata/test-path/path-changed.path \
  /usr/lib/systemd/tests/testdata/test-path/path-changed.service \
  /usr/lib/systemd/tests/testdata/test-path/path-directorynotempty.path \
  /usr/lib/systemd/tests/testdata/test-path/path-directorynotempty.service \
  /usr/lib/systemd/tests/testdata/test-path/path-exists.path \
  /usr/lib/systemd/tests/testdata/test-path/path-exists.service \
  /usr/lib/systemd/tests/testdata/test-path/path-existsglob.path \
  /usr/lib/systemd/tests/testdata/test-path/path-existsglob.service \
  /usr/lib/systemd/tests/testdata/test-path/path-makedirectory.path \
  /usr/lib/systemd/tests/testdata/test-path/path-makedirectory.service \
  /usr/lib/systemd/tests/testdata/test-path/path-modified.path \
  /usr/lib/systemd/tests/testdata/test-path/path-modified.service \
  /usr/lib/systemd/tests/testdata/test-path/path-mycustomunit.service \
  /usr/lib/systemd/tests/testdata/test-path/path-unit.path \
  /usr/lib/systemd/tests/testdata/test-path/paths.target \
  /usr/lib/systemd/tests/testdata/test-path/sysinit.target \
  /usr/lib/systemd/tests/testdata/test-resolve/_443._tcp.fedoraproject.org.pkts \
  /usr/lib/systemd/tests/testdata/test-resolve/_openpgpkey.fedoraproject.org.pkts \
  '/usr/lib/systemd/tests/testdata/test-resolve/com~20200417.pkts' \
  /usr/lib/systemd/tests/testdata/test-resolve/fake-caa.pkts \
  /usr/lib/systemd/tests/testdata/test-resolve/fedoraproject.org.pkts \
  /usr/lib/systemd/tests/testdata/test-resolve/gandi.net.pkts \
  '/usr/lib/systemd/tests/testdata/test-resolve/google.com~20160131.pkts' \
  '/usr/lib/systemd/tests/testdata/test-resolve/google.com~20200417.pkts' \
  /usr/lib/systemd/tests/testdata/test-resolve/kyhwana.org.pkts \
  '/usr/lib/systemd/tests/testdata/test-resolve/michigan.gov~20200417.pkts' \
  '/usr/lib/systemd/tests/testdata/test-resolve/org~20200417.pkts' \
  /usr/lib/systemd/tests/testdata/test-resolve/root.pkts \
  /usr/lib/systemd/tests/testdata/test-resolve/selfsigned.cert \
  /usr/lib/systemd/tests/testdata/test-resolve/selfsigned.key
```

Key output:

```text
systemd
```

---

<a id="step-50"></a>

## inventory-owners-015

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/lib/systemd/tests/testdata/test-resolve/sw1a1aa-sw1a2aa-sw1a2ab-sw1a2ac.find.me.uk.pkts \
  /usr/lib/systemd/tests/testdata/test-resolve/teamits.com.pkts \
  '/usr/lib/systemd/tests/testdata/test-resolve/vdwaa.nl~20200417.pkts' \
  /usr/lib/systemd/tests/testdata/test-resolve/zbyszek@fedoraproject.org.pkts \
  /usr/lib/systemd/tests/testdata/test-sched-prio/sched_ext_ok.service \
  /usr/lib/systemd/tests/testdata/test-sched-prio/sched_idle_bad.service \
  /usr/lib/systemd/tests/testdata/test-sched-prio/sched_idle_ok.service \
  /usr/lib/systemd/tests/testdata/test-sched-prio/sched_rr_bad.service \
  /usr/lib/systemd/tests/testdata/test-sched-prio/sched_rr_change.service \
  /usr/lib/systemd/tests/testdata/test-sched-prio/sched_rr_ok.service \
  /usr/lib/systemd/tests/testdata/test-sysusers/inline.expected-group \
  /usr/lib/systemd/tests/testdata/test-sysusers/inline.expected-passwd \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-00-basic.expected-group \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-00-basic.expected-passwd \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-00-basic.input \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-1.expected-group \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-1.expected-passwd \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-1.input \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-10.expected-group \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-10.expected-passwd \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-10.input \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-11.expected-group \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-11.expected-passwd \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-11.initial-group \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-11.initial-passwd \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-11.input \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-12.expected-group \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-12.expected-passwd \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-12.initial-group \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-12.initial-passwd \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-12.input \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-13.expected-group \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-13.expected-passwd \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-13.input \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-14.expected-group \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-14.expected-passwd \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-14.initial-group \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-14.input \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-15.expected-group \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-15.expected-passwd \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-15.initial-passwd \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-15.input \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-16.expected-group \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-16.expected-passwd \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-16.input \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-17.expected-group \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-17.expected-passwd \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-17.initial-group \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-17.initial-gshadow \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-17.initial-passwd \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-17.input \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-18.expected-group \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-18.expected-passwd \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-18.initial-shadow \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-18.input \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-2.expected-group \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-2.expected-passwd \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-2.input \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-3.expected-group \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-3.expected-passwd \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-3.input \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-4.expected-group \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-4.expected-passwd \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-4.input \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-5.expected-group \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-5.expected-passwd \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-5.input \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-6.expected-group \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-6.expected-passwd \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-6.input \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-7.expected-group \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-7.expected-passwd \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-7.input \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-8.expected-group \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-8.expected-passwd \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-8.input \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-9.expected-group \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-9.expected-passwd \
  /usr/lib/systemd/tests/testdata/test-sysusers/test-9.input \
  /usr/lib/systemd/tests/testdata/test-sysusers/unhappy-1.expected-err \
  /usr/lib/systemd/tests/testdata/test-sysusers/unhappy-1.input \
  /usr/lib/systemd/tests/testdata/test-sysusers/unhappy-2.expected-err \
  /usr/lib/systemd/tests/testdata/test-sysusers/unhappy-2.input \
  /usr/lib/systemd/tests/testdata/test-sysusers/unhappy-3.expected-err \
  /usr/lib/systemd/tests/testdata/test-sysusers/unhappy-3.input \
  /usr/lib/systemd/tests/testdata/test-umount/empty.mountinfo \
  /usr/lib/systemd/tests/testdata/test-umount/example.swaps \
  /usr/lib/systemd/tests/testdata/test-umount/garbled.mountinfo \
  /usr/lib/systemd/tests/testdata/test-umount/rhbug-1554943.mountinfo \
  /usr/lib/systemd/tests/testdata/units/TEST-01-BASIC.service \
  /usr/lib/systemd/tests/testdata/units/TEST-01-BASIC.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-02-UNITTESTS.service \
  /usr/lib/systemd/tests/testdata/units/TEST-02-UNITTESTS.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-03-JOBS.service \
  /usr/lib/systemd/tests/testdata/units/TEST-03-JOBS.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.LogFilterPatterns.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.SYSTEMD_JOURNAL_COMPRESS.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.bsod.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.cat.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.corrupted-journals.sh
```

Key output:

```text
systemd
```

---

<a id="step-51"></a>

## inventory-owners-016

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.fss.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.invocation.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.journal-append.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.journal-corrupt.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.journal-gatewayd.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.journal-remote.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.journal.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.journalctl-metrics.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.journalctl-varlink.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.reload.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.service \
  /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.stopped-socket-activation.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.stream-restore.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-05-RLIMITS.effective-limit.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-05-RLIMITS.rlimit.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-05-RLIMITS.service \
  /usr/lib/systemd/tests/testdata/units/TEST-05-RLIMITS.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-06-SELINUX.service \
  /usr/lib/systemd/tests/testdata/units/TEST-06-SELINUX.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.DeferReactivation.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.alias-corruption.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.alias-rename.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.attach_processes.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.concurrency.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.delegate-namespaces.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.exec-context.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.exec-deserialization.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.exec-timestamps.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.issue-14566.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.issue-16115.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.issue-1981.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.issue-2467.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.issue-27953.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.issue-30412.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.issue-3166.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.issue-3171.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.issue-31752.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.issue-33672.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.issue-34104.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.issue-35882.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.issue-38320.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.issue-40916.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.issue-43645.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.issue-43700.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.main-PID-change.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.mask.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.mount-invalid-chars.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.mqueue-ownership.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.multi-units-transaction.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.nft.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.poll-limit.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.pr-31351.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.prefix-shell.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.private-bpf.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.private-network.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.private-pids.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.private-users.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.protect-control-groups.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.protect-hostname.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.quota.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.reload-count.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.reloading-signal.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.service \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.socket-defer.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.socket-final-sigterm.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.socket-max-connection.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.socket-on-failure.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.socket-pass-fds.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.start-limit.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.startv.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.subgroup-kill.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.thp-disable.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.transaction-collect-garbage.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.transient-unit-container.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.transient.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.type-exec-parallel.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.user-namespace-path.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.working-directory.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-08-INITRD.service \
  /usr/lib/systemd/tests/testdata/units/TEST-08-INITRD.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-09-REBOOT.journal.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-09-REBOOT.service \
  /usr/lib/systemd/tests/testdata/units/TEST-09-REBOOT.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-10-MOUNT.service \
  /usr/lib/systemd/tests/testdata/units/TEST-10-MOUNT.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-13-NSPAWN.importctl.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-13-NSPAWN.machined.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-13-NSPAWN.nspawn-oci.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-13-NSPAWN.nspawn.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-13-NSPAWN.nss-mymachines.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-13-NSPAWN.pull-oci.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-13-NSPAWN.service \
  /usr/lib/systemd/tests/testdata/units/TEST-13-NSPAWN.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-13-NSPAWN.unpriv.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-15-DROPIN.service \
  /usr/lib/systemd/tests/testdata/units/TEST-15-DROPIN.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-16-EXTEND-TIMEOUT.service \
  /usr/lib/systemd/tests/testdata/units/TEST-16-EXTEND-TIMEOUT.sh
```

Key output:

```text
systemd
```

---

<a id="step-52"></a>

## inventory-owners-017

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.IMPORT.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.SYSTEMD_ALIAS.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.SYSTEMD_WANTS-escape.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.SYSTEMD_WANTS.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.SYSTEMD_WANTS_vs_StopWhenUnneeded.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.TAG.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.buffer-size.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.credentials.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.database.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.diskseq.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.failed-event.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.global-property.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.hwdb.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.irq-affinity.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.issue-43442.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.link-property.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.loop-own.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.netif-INTERFACE-property.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.netif-altname.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.owner-and-mode.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.queued-events-serialization.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.rename-netif.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.sanity-check.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.service \
  /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.symlink-query.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.verify.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.watch.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-18-FAILUREACTION.service \
  /usr/lib/systemd/tests/testdata/units/TEST-18-FAILUREACTION.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-19-CGROUP.ExitType-cgroup.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-19-CGROUP.IPAddressAllow-Deny.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-19-CGROUP.SocketBindAllow-Deny.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-19-CGROUP.abort-on-cgroup-creation-failure.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-19-CGROUP.cleanup-slice.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-19-CGROUP.delegate.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-19-CGROUP.keyed-properties.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-19-CGROUP.service \
  /usr/lib/systemd/tests/testdata/units/TEST-19-CGROUP.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-19-CGROUP.tasks-max-scale.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-21-DFUZZER.service \
  /usr/lib/systemd/tests/testdata/units/TEST-21-DFUZZER.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.01.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.02.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.03.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.04.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.05.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.06.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.07.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.08.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.09.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.10.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.11.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.12.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.13.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.14.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.15.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.16.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.17.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.18.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.19.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.20.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.21.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.22.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.23.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.service \
  /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.ExecReload.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.ExecStopPost.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.ExtraFileDescriptors.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.JoinsNamespaceOf.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.RuntimeDirectory.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.StandardOutput.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.Upholds.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.clean-unit.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.exec-command-ex.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.oneshot-restart.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.openfile.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.percentj-wantedby.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.runtime-bind-paths.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.service \
  /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.start-stop-no-reload.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.statedir.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.success-failure.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.type-exec.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.utmp.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.verify-unit-files.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.whoami.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-24-CRYPTSETUP.service \
  /usr/lib/systemd/tests/testdata/units/TEST-24-CRYPTSETUP.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-25-IMPORT.service \
  /usr/lib/systemd/tests/testdata/units/TEST-25-IMPORT.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-26-SYSTEMCTL.service \
  /usr/lib/systemd/tests/testdata/units/TEST-26-SYSTEMCTL.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-29-PORTABLE.directory.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-29-PORTABLE.image.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-29-PORTABLE.service \
  /usr/lib/systemd/tests/testdata/units/TEST-29-PORTABLE.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-29-PORTABLE.user.sh
```

Key output:

```text
systemd
```

---

<a id="step-53"></a>

## inventory-owners-018

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/lib/systemd/tests/testdata/units/TEST-30-ONCLOCKCHANGE.service \
  /usr/lib/systemd/tests/testdata/units/TEST-30-ONCLOCKCHANGE.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-31-DEVICE-ENUMERATION.service \
  /usr/lib/systemd/tests/testdata/units/TEST-31-DEVICE-ENUMERATION.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-32-OOMPOLICY.service \
  /usr/lib/systemd/tests/testdata/units/TEST-32-OOMPOLICY.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-34-DYNAMICUSERMIGRATE.service \
  /usr/lib/systemd/tests/testdata/units/TEST-34-DYNAMICUSERMIGRATE.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-35-LOGIN.service \
  /usr/lib/systemd/tests/testdata/units/TEST-35-LOGIN.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-36-NUMAPOLICY.service \
  /usr/lib/systemd/tests/testdata/units/TEST-36-NUMAPOLICY.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-38-FREEZER.service \
  /usr/lib/systemd/tests/testdata/units/TEST-38-FREEZER.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-43-PRIVATEUSER-UNPRIV.service \
  /usr/lib/systemd/tests/testdata/units/TEST-43-PRIVATEUSER-UNPRIV.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-44-LOG-NAMESPACE.service \
  /usr/lib/systemd/tests/testdata/units/TEST-44-LOG-NAMESPACE.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-45-TIMEDATE.service \
  /usr/lib/systemd/tests/testdata/units/TEST-45-TIMEDATE.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-46-HOMED.service \
  /usr/lib/systemd/tests/testdata/units/TEST-46-HOMED.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-50-DISSECT.DDI.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-50-DISSECT.dissect.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-50-DISSECT.encrypted.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-50-DISSECT.mountfsd.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-50-DISSECT.service \
  /usr/lib/systemd/tests/testdata/units/TEST-50-DISSECT.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-50-DISSECT.sysext.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-50-DISSECT.usr-gpt-auto-generator.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-52-HONORFIRSTSHUTDOWN.service \
  /usr/lib/systemd/tests/testdata/units/TEST-52-HONORFIRSTSHUTDOWN.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-53-TIMER.RandomizedDelaySec-persistent.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-53-TIMER.RandomizedDelaySec-reload.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-53-TIMER.clock-change.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-53-TIMER.issue-16347.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-53-TIMER.restart-trigger.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-53-TIMER.service \
  /usr/lib/systemd/tests/testdata/units/TEST-53-TIMER.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-54-CREDS.service \
  /usr/lib/systemd/tests/testdata/units/TEST-54-CREDS.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-55-OOMD.service \
  /usr/lib/systemd/tests/testdata/units/TEST-55-OOMD.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-58-REPART.service \
  /usr/lib/systemd/tests/testdata/units/TEST-58-REPART.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-59-RELOADING-RESTART.service \
  /usr/lib/systemd/tests/testdata/units/TEST-59-RELOADING-RESTART.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-60-MOUNT-RATELIMIT.service \
  /usr/lib/systemd/tests/testdata/units/TEST-60-MOUNT-RATELIMIT.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-62-RESTRICT-IFACES.service \
  /usr/lib/systemd/tests/testdata/units/TEST-62-RESTRICT-IFACES.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-63-PATH.service \
  /usr/lib/systemd/tests/testdata/units/TEST-63-PATH.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-64-UDEV-STORAGE-btrfs_basic.service \
  /usr/lib/systemd/tests/testdata/units/TEST-64-UDEV-STORAGE-iscsi_lvm.service \
  /usr/lib/systemd/tests/testdata/units/TEST-64-UDEV-STORAGE-long_sysfs_path.service \
  /usr/lib/systemd/tests/testdata/units/TEST-64-UDEV-STORAGE-lvm_basic.service \
  /usr/lib/systemd/tests/testdata/units/TEST-64-UDEV-STORAGE-mdadm_basic.service \
  /usr/lib/systemd/tests/testdata/units/TEST-64-UDEV-STORAGE-mdadm_lvm.service \
  /usr/lib/systemd/tests/testdata/units/TEST-64-UDEV-STORAGE-multipath_basic_failover.service \
  /usr/lib/systemd/tests/testdata/units/TEST-64-UDEV-STORAGE-nvme_basic.service \
  /usr/lib/systemd/tests/testdata/units/TEST-64-UDEV-STORAGE-nvme_subsystem.service \
  /usr/lib/systemd/tests/testdata/units/TEST-64-UDEV-STORAGE-simultaneous_events.service \
  /usr/lib/systemd/tests/testdata/units/TEST-64-UDEV-STORAGE-virtio_scsi_basic.service \
  /usr/lib/systemd/tests/testdata/units/TEST-64-UDEV-STORAGE-virtio_scsi_identically_named_partitions.service \
  /usr/lib/systemd/tests/testdata/units/TEST-64-UDEV-STORAGE.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-65-ANALYZE.service \
  /usr/lib/systemd/tests/testdata/units/TEST-65-ANALYZE.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-66-DEVICE-ISOLATION.service \
  /usr/lib/systemd/tests/testdata/units/TEST-66-DEVICE-ISOLATION.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-67-INTEGRITY.service \
  /usr/lib/systemd/tests/testdata/units/TEST-67-INTEGRITY.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-68-PROPAGATE-EXIT-STATUS.service \
  /usr/lib/systemd/tests/testdata/units/TEST-68-PROPAGATE-EXIT-STATUS.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-69-SHUTDOWN.py \
  /usr/lib/systemd/tests/testdata/units/TEST-69-SHUTDOWN.service \
  /usr/lib/systemd/tests/testdata/units/TEST-70-TPM2.creds.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-70-TPM2.cryptenroll.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-70-TPM2.cryptsetup-measure.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-70-TPM2.cryptsetup.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-70-TPM2.measure.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-70-TPM2.nvpcr.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-70-TPM2.pcrextend.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-70-TPM2.pcrlock.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-70-TPM2.report-sign.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-70-TPM2.service \
  /usr/lib/systemd/tests/testdata/units/TEST-70-TPM2.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-70-TPM2.tpm2-setup.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-71-HOSTNAME.service \
  /usr/lib/systemd/tests/testdata/units/TEST-71-HOSTNAME.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-72-SYSUPDATE.service \
  /usr/lib/systemd/tests/testdata/units/TEST-72-SYSUPDATE.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-73-LOCALE.service \
  /usr/lib/systemd/tests/testdata/units/TEST-73-LOCALE.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.ask-password.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.battery-check.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.busctl.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.capsule.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.cgls.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.cgtop.sh
```

Key output:

```text
systemd
```

---

<a id="step-54"></a>

## inventory-owners-019

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.delta.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.detect-virt.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.escape.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.firstboot.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.id128.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.imds.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.introspect-cli.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.keyutil.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.machine-id-setup.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.machine-tags.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.mount.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.mute-console.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.network-generator.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.networkctl.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.path.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.pty-forward.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.report.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.run.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.sbsign.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.service \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.socket-activate.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.socket-proxyd.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.socket-xattr.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.ssh.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.sysusers.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.userdbctl.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.varlinkctl-job.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.varlinkctl-list-sockets.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.varlinkctl-metrics.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.varlinkctl-network.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.varlinkctl-unit.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.varlinkctl.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.vpick.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-75-RESOLVED.service \
  /usr/lib/systemd/tests/testdata/units/TEST-75-RESOLVED.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-78-SIGQUEUE.service \
  /usr/lib/systemd/tests/testdata/units/TEST-78-SIGQUEUE.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-79-PRESSURE.service \
  /usr/lib/systemd/tests/testdata/units/TEST-79-PRESSURE.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-80-NOTIFYACCESS.service \
  /usr/lib/systemd/tests/testdata/units/TEST-80-NOTIFYACCESS.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-81-GENERATORS.debug-generator.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-81-GENERATORS.environment-d-generator.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-81-GENERATORS.fstab-generator.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-81-GENERATORS.getty-generator.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-81-GENERATORS.run-generator.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-81-GENERATORS.service \
  /usr/lib/systemd/tests/testdata/units/TEST-81-GENERATORS.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-81-GENERATORS.system-update-generator.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-82-SOFTREBOOT.service \
  /usr/lib/systemd/tests/testdata/units/TEST-82-SOFTREBOOT.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-84-STORAGETM.service \
  /usr/lib/systemd/tests/testdata/units/TEST-84-STORAGETM.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-NetworkctlTests.service \
  /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-NetworkdBondTests.service \
  /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-NetworkdBridgeTests.service \
  /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-NetworkdDHCPClientTests.service \
  /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-NetworkdDHCPPDTests.service \
  /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-NetworkdDHCPServerRelayAgentTests.service \
  /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-NetworkdDHCPServerTests.service \
  /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-NetworkdIPv6PrefixTests.service \
  /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-NetworkdL2TPTests.service \
  /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-NetworkdLLDPTests.service \
  /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-NetworkdMTUTests.service \
  /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-NetworkdMatchTests.service \
  /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-NetworkdNetDevTests.service \
  /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-NetworkdNetworkTests.service \
  /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-NetworkdRATests.service \
  /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-NetworkdSRIOVTests.service \
  /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-NetworkdStateFileTests.service \
  /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-NetworkdSysctlTest.service \
  /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-NetworkdTCTests.service \
  /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-NetworkdWWANTests.service \
  /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-WaitOnlineTests.service \
  /usr/lib/systemd/tests/testdata/units/TEST-86-MULTI-PROFILE-UKI.service \
  /usr/lib/systemd/tests/testdata/units/TEST-86-MULTI-PROFILE-UKI.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-87-AUX-UTILS-VM.bind-volume.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-87-AUX-UTILS-VM.bootctl.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-87-AUX-UTILS-VM.coredump.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-87-AUX-UTILS-VM.detect-virt.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-87-AUX-UTILS-VM.modules-load.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-87-AUX-UTILS-VM.mount.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-87-AUX-UTILS-VM.pstore.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-87-AUX-UTILS-VM.replace-storage.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-87-AUX-UTILS-VM.service \
  /usr/lib/systemd/tests/testdata/units/TEST-87-AUX-UTILS-VM.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-87-AUX-UTILS-VM.storagectl.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-87-AUX-UTILS-VM.sysctl.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-87-AUX-UTILS-VM.sysinstall.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-87-AUX-UTILS-VM.validatefs.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-87-AUX-UTILS-VM.vmspawn-drives.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-87-AUX-UTILS-VM.vmspawn-nvram.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-87-AUX-UTILS-VM.vmspawn.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-88-UPGRADE.service \
  /usr/lib/systemd/tests/testdata/units/TEST-88-UPGRADE.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-89-RESOLVED-MDNS.service \
  /usr/lib/systemd/tests/testdata/units/TEST-89-RESOLVED-MDNS.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-90-RESTRICT-FSACCESS-dm-verity-keyring.service \
  /usr/lib/systemd/tests/testdata/units/TEST-90-RESTRICT-FSACCESS-enforce.service
```

Key output:

```text
systemd
```

---

<a id="step-55"></a>

## inventory-owners-020

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/lib/systemd/tests/testdata/units/TEST-90-RESTRICT-FSACCESS.config.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-90-RESTRICT-FSACCESS.dm-verity-keyring.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-90-RESTRICT-FSACCESS.enforce.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-90-RESTRICT-FSACCESS.service \
  /usr/lib/systemd/tests/testdata/units/TEST-90-RESTRICT-FSACCESS.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-91-LIVEUPDATE.service \
  /usr/lib/systemd/tests/testdata/units/TEST-91-LIVEUPDATE.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-92-TPM2-SWTPM.service \
  /usr/lib/systemd/tests/testdata/units/TEST-92-TPM2-SWTPM.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-93-CLONESETUP.service \
  /usr/lib/systemd/tests/testdata/units/TEST-93-CLONESETUP.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-94-COCO.service \
  /usr/lib/systemd/tests/testdata/units/TEST-94-COCO.sh \
  /usr/lib/systemd/tests/testdata/units/TEST-95-DBUS-RECONNECT.service \
  /usr/lib/systemd/tests/testdata/units/TEST-95-DBUS-RECONNECT.sh \
  /usr/lib/systemd/tests/testdata/units/autorelabel.service \
  /usr/lib/systemd/tests/testdata/units/generator-utils.sh \
  /usr/lib/systemd/tests/testdata/units/post.sh \
  /usr/lib/systemd/tests/testdata/units/test-control.sh \
  /usr/lib/systemd/tests/testdata/units/util.sh \
  /usr/lib/systemd/tests/unit-tests/manual/test-acd \
  /usr/lib/systemd/tests/unit-tests/manual/test-ask-password-api \
  /usr/lib/systemd/tests/unit-tests/manual/test-bpf-restrict-fsaccess \
  /usr/lib/systemd/tests/unit-tests/manual/test-bus-benchmark \
  /usr/lib/systemd/tests/unit-tests/manual/test-chase-manual \
  /usr/lib/systemd/tests/unit-tests/manual/test-coredump-stacktrace \
  /usr/lib/systemd/tests/unit-tests/manual/test-coredump-vacuum \
  /usr/lib/systemd/tests/unit-tests/manual/test-dbus-name-holder \
  /usr/lib/systemd/tests/unit-tests/manual/test-display-quota \
  /usr/lib/systemd/tests/unit-tests/manual/test-dnssec-complex \
  /usr/lib/systemd/tests/unit-tests/manual/test-fdstore \
  /usr/lib/systemd/tests/unit-tests/manual/test-homectl-prompts \
  /usr/lib/systemd/tests/unit-tests/manual/test-homed-regression-31896 \
  /usr/lib/systemd/tests/unit-tests/manual/test-hostname-pick-word \
  /usr/lib/systemd/tests/unit-tests/manual/test-inhibit \
  /usr/lib/systemd/tests/unit-tests/manual/test-install \
  /usr/lib/systemd/tests/unit-tests/manual/test-ipv4ll-manual \
  /usr/lib/systemd/tests/unit-tests/manual/test-journal-append \
  /usr/lib/systemd/tests/unit-tests/manual/test-journal-dump \
  /usr/lib/systemd/tests/unit-tests/manual/test-luo \
  /usr/lib/systemd/tests/unit-tests/manual/test-modem-manager-mock \
  /usr/lib/systemd/tests/unit-tests/manual/test-ndisc-send \
  /usr/lib/systemd/tests/unit-tests/manual/test-netlink-manual \
  /usr/lib/systemd/tests/unit-tests/manual/test-nft-set \
  /usr/lib/systemd/tests/unit-tests/manual/test-ns \
  /usr/lib/systemd/tests/unit-tests/manual/test-qcow2 \
  /usr/lib/systemd/tests/unit-tests/manual/test-reread-partition-table-manual \
  /usr/lib/systemd/tests/unit-tests/manual/test-resolved-dummy-server \
  /usr/lib/systemd/tests/unit-tests/manual/test-session-properties \
  /usr/lib/systemd/tests/unit-tests/manual/test-shift-uid \
  /usr/lib/systemd/tests/unit-tests/manual/test-sleep \
  /usr/lib/systemd/tests/unit-tests/manual/test-tar \
  /usr/lib/systemd/tests/unit-tests/manual/test-thp \
  /usr/lib/systemd/tests/unit-tests/manual/test-udev-rule-runner \
  /usr/lib/systemd/tests/unit-tests/sys-script.py \
  /usr/lib/systemd/tests/unit-tests/test-acl-util \
  /usr/lib/systemd/tests/unit-tests/test-af-list \
  /usr/lib/systemd/tests/unit-tests/test-alloc-util \
  /usr/lib/systemd/tests/unit-tests/test-architecture \
  /usr/lib/systemd/tests/unit-tests/test-argv-util \
  /usr/lib/systemd/tests/unit-tests/test-arphrd-util \
  /usr/lib/systemd/tests/unit-tests/test-ask-password-agent \
  /usr/lib/systemd/tests/unit-tests/test-async \
  /usr/lib/systemd/tests/unit-tests/test-audit-type \
  /usr/lib/systemd/tests/unit-tests/test-audit-util \
  /usr/lib/systemd/tests/unit-tests/test-barrier \
  /usr/lib/systemd/tests/unit-tests/test-battery-capacity \
  /usr/lib/systemd/tests/unit-tests/test-bcd \
  /usr/lib/systemd/tests/unit-tests/test-binfmt-util \
  /usr/lib/systemd/tests/unit-tests/test-bitfield \
  /usr/lib/systemd/tests/unit-tests/test-bitmap \
  /usr/lib/systemd/tests/unit-tests/test-blockdev-util \
  /usr/lib/systemd/tests/unit-tests/test-boot-timestamps \
  /usr/lib/systemd/tests/unit-tests/test-bootspec \
  /usr/lib/systemd/tests/unit-tests/test-bootspec-util \
  /usr/lib/systemd/tests/unit-tests/test-bpf-devices \
  /usr/lib/systemd/tests/unit-tests/test-bpf-firewall \
  /usr/lib/systemd/tests/unit-tests/test-bpf-foreign-programs \
  /usr/lib/systemd/tests/unit-tests/test-bpf-restrict-fs \
  /usr/lib/systemd/tests/unit-tests/test-btrfs \
  /usr/lib/systemd/tests/unit-tests/test-build-path \
  /usr/lib/systemd/tests/unit-tests/test-bus-address \
  /usr/lib/systemd/tests/unit-tests/test-bus-chat \
  /usr/lib/systemd/tests/unit-tests/test-bus-cleanup \
  /usr/lib/systemd/tests/unit-tests/test-bus-creds \
  /usr/lib/systemd/tests/unit-tests/test-bus-error \
  /usr/lib/systemd/tests/unit-tests/test-bus-fiber \
  /usr/lib/systemd/tests/unit-tests/test-bus-introspect \
  /usr/lib/systemd/tests/unit-tests/test-bus-marshal \
  /usr/lib/systemd/tests/unit-tests/test-bus-match \
  /usr/lib/systemd/tests/unit-tests/test-bus-objects \
  /usr/lib/systemd/tests/unit-tests/test-bus-peersockaddr \
  /usr/lib/systemd/tests/unit-tests/test-bus-queue-ref-cycle \
  /usr/lib/systemd/tests/unit-tests/test-bus-server \
  /usr/lib/systemd/tests/unit-tests/test-bus-signature \
  /usr/lib/systemd/tests/unit-tests/test-bus-track \
  /usr/lib/systemd/tests/unit-tests/test-bus-unit-util \
  /usr/lib/systemd/tests/unit-tests/test-bus-util \
  /usr/lib/systemd/tests/unit-tests/test-bus-vtable \
  /usr/lib/systemd/tests/unit-tests/test-bus-vtable-cc
```

Key output:

```text
systemd
```

---

<a id="step-56"></a>

## inventory-owners-021

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/lib/systemd/tests/unit-tests/test-bus-watch-bind \
  /usr/lib/systemd/tests/unit-tests/test-busctl-introspect \
  /usr/lib/systemd/tests/unit-tests/test-calendarspec \
  /usr/lib/systemd/tests/unit-tests/test-capability-list \
  /usr/lib/systemd/tests/unit-tests/test-capability-util \
  /usr/lib/systemd/tests/unit-tests/test-catalog \
  /usr/lib/systemd/tests/unit-tests/test-cgroup-cpu \
  /usr/lib/systemd/tests/unit-tests/test-cgroup-mask \
  /usr/lib/systemd/tests/unit-tests/test-cgroup-setup \
  /usr/lib/systemd/tests/unit-tests/test-cgroup-util \
  /usr/lib/systemd/tests/unit-tests/test-chase \
  /usr/lib/systemd/tests/unit-tests/test-chid \
  /usr/lib/systemd/tests/unit-tests/test-chid-match \
  /usr/lib/systemd/tests/unit-tests/test-chown-rec \
  /usr/lib/systemd/tests/unit-tests/test-clock \
  /usr/lib/systemd/tests/unit-tests/test-color-util \
  /usr/lib/systemd/tests/unit-tests/test-compare-operator \
  /usr/lib/systemd/tests/unit-tests/test-compare-versions.sh \
  /usr/lib/systemd/tests/unit-tests/test-compress \
  /usr/lib/systemd/tests/unit-tests/test-compress-benchmark \
  /usr/lib/systemd/tests/unit-tests/test-condition \
  /usr/lib/systemd/tests/unit-tests/test-conf-files \
  /usr/lib/systemd/tests/unit-tests/test-conf-parser \
  /usr/lib/systemd/tests/unit-tests/test-copy \
  /usr/lib/systemd/tests/unit-tests/test-core-unit \
  /usr/lib/systemd/tests/unit-tests/test-coredump-util \
  /usr/lib/systemd/tests/unit-tests/test-cpu-set-util \
  /usr/lib/systemd/tests/unit-tests/test-creds \
  /usr/lib/systemd/tests/unit-tests/test-crypto-util \
  /usr/lib/systemd/tests/unit-tests/test-curl-util \
  /usr/lib/systemd/tests/unit-tests/test-daemon \
  /usr/lib/systemd/tests/unit-tests/test-data-fd-util \
  /usr/lib/systemd/tests/unit-tests/test-date \
  /usr/lib/systemd/tests/unit-tests/test-dev-setup \
  /usr/lib/systemd/tests/unit-tests/test-device-nodes \
  /usr/lib/systemd/tests/unit-tests/test-device-util \
  /usr/lib/systemd/tests/unit-tests/test-devnum-util \
  /usr/lib/systemd/tests/unit-tests/test-dhcp-client \
  /usr/lib/systemd/tests/unit-tests/test-dhcp-client-id \
  /usr/lib/systemd/tests/unit-tests/test-dhcp-duid \
  /usr/lib/systemd/tests/unit-tests/test-dhcp-message \
  /usr/lib/systemd/tests/unit-tests/test-dhcp-relay \
  /usr/lib/systemd/tests/unit-tests/test-dhcp-server \
  /usr/lib/systemd/tests/unit-tests/test-dhcp6-client \
  /usr/lib/systemd/tests/unit-tests/test-dirent-util \
  /usr/lib/systemd/tests/unit-tests/test-dlopen-so \
  /usr/lib/systemd/tests/unit-tests/test-dns-answer \
  /usr/lib/systemd/tests/unit-tests/test-dns-browse-services \
  /usr/lib/systemd/tests/unit-tests/test-dns-cache \
  /usr/lib/systemd/tests/unit-tests/test-dns-domain \
  /usr/lib/systemd/tests/unit-tests/test-dns-packet \
  /usr/lib/systemd/tests/unit-tests/test-dns-packet-append \
  /usr/lib/systemd/tests/unit-tests/test-dns-packet-extract \
  /usr/lib/systemd/tests/unit-tests/test-dns-query \
  /usr/lib/systemd/tests/unit-tests/test-dns-question \
  /usr/lib/systemd/tests/unit-tests/test-dns-rr \
  /usr/lib/systemd/tests/unit-tests/test-dns-scope \
  /usr/lib/systemd/tests/unit-tests/test-dns-search-domain \
  /usr/lib/systemd/tests/unit-tests/test-dns-server \
  /usr/lib/systemd/tests/unit-tests/test-dns-stub \
  /usr/lib/systemd/tests/unit-tests/test-dns-synthesize \
  /usr/lib/systemd/tests/unit-tests/test-dns-transaction \
  /usr/lib/systemd/tests/unit-tests/test-dns-zone \
  /usr/lib/systemd/tests/unit-tests/test-dnssec \
  /usr/lib/systemd/tests/unit-tests/test-dnssec-crypto \
  /usr/lib/systemd/tests/unit-tests/test-efi-string \
  /usr/lib/systemd/tests/unit-tests/test-ellipsize \
  /usr/lib/systemd/tests/unit-tests/test-emergency-action \
  /usr/lib/systemd/tests/unit-tests/test-engine \
  /usr/lib/systemd/tests/unit-tests/test-env-file \
  /usr/lib/systemd/tests/unit-tests/test-env-util \
  /usr/lib/systemd/tests/unit-tests/test-errno-list \
  /usr/lib/systemd/tests/unit-tests/test-errno-util \
  /usr/lib/systemd/tests/unit-tests/test-escape \
  /usr/lib/systemd/tests/unit-tests/test-ether-addr-util \
  /usr/lib/systemd/tests/unit-tests/test-event \
  /usr/lib/systemd/tests/unit-tests/test-event-future \
  /usr/lib/systemd/tests/unit-tests/test-exec-directory \
  /usr/lib/systemd/tests/unit-tests/test-exec-util \
  /usr/lib/systemd/tests/unit-tests/test-execute \
  /usr/lib/systemd/tests/unit-tests/test-execve \
  /usr/lib/systemd/tests/unit-tests/test-exit-status \
  /usr/lib/systemd/tests/unit-tests/test-extract-word \
  /usr/lib/systemd/tests/unit-tests/test-fd-util \
  /usr/lib/systemd/tests/unit-tests/test-fdset \
  /usr/lib/systemd/tests/unit-tests/test-fiber \
  /usr/lib/systemd/tests/unit-tests/test-fiber-io \
  /usr/lib/systemd/tests/unit-tests/test-fiber-ops \
  /usr/lib/systemd/tests/unit-tests/test-fido-id-desc \
  /usr/lib/systemd/tests/unit-tests/test-fiemap \
  /usr/lib/systemd/tests/unit-tests/test-fileio \
  /usr/lib/systemd/tests/unit-tests/test-firewall-util \
  /usr/lib/systemd/tests/unit-tests/test-firstboot-util \
  /usr/lib/systemd/tests/unit-tests/test-format-table \
  /usr/lib/systemd/tests/unit-tests/test-format-util \
  /usr/lib/systemd/tests/unit-tests/test-fs-util \
  /usr/lib/systemd/tests/unit-tests/test-fsprg \
  /usr/lib/systemd/tests/unit-tests/test-fstab-generator.sh \
  /usr/lib/systemd/tests/unit-tests/test-fstab-util \
  /usr/lib/systemd/tests/unit-tests/test-glob-util
```

Key output:

```text
systemd
```

---

<a id="step-57"></a>

## inventory-owners-022

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/lib/systemd/tests/unit-tests/test-gpt \
  /usr/lib/systemd/tests/unit-tests/test-group-record-nss \
  /usr/lib/systemd/tests/unit-tests/test-gunicode \
  /usr/lib/systemd/tests/unit-tests/test-hash-funcs \
  /usr/lib/systemd/tests/unit-tests/test-hashmap \
  /usr/lib/systemd/tests/unit-tests/test-hexdecoct \
  /usr/lib/systemd/tests/unit-tests/test-hmac \
  /usr/lib/systemd/tests/unit-tests/test-hostname-setup \
  /usr/lib/systemd/tests/unit-tests/test-hostname-util \
  /usr/lib/systemd/tests/unit-tests/test-id128 \
  /usr/lib/systemd/tests/unit-tests/test-image-filter \
  /usr/lib/systemd/tests/unit-tests/test-image-policy \
  /usr/lib/systemd/tests/unit-tests/test-import-util \
  /usr/lib/systemd/tests/unit-tests/test-in-addr-prefix-util \
  /usr/lib/systemd/tests/unit-tests/test-in-addr-util \
  /usr/lib/systemd/tests/unit-tests/test-initrd-cpio \
  /usr/lib/systemd/tests/unit-tests/test-install-file \
  /usr/lib/systemd/tests/unit-tests/test-install-root \
  /usr/lib/systemd/tests/unit-tests/test-io-util \
  /usr/lib/systemd/tests/unit-tests/test-iovec-util \
  /usr/lib/systemd/tests/unit-tests/test-iovec-wrapper \
  /usr/lib/systemd/tests/unit-tests/test-ip-protocol-list \
  /usr/lib/systemd/tests/unit-tests/test-ip-util \
  /usr/lib/systemd/tests/unit-tests/test-ipv4ll \
  /usr/lib/systemd/tests/unit-tests/test-job-type \
  /usr/lib/systemd/tests/unit-tests/test-journal \
  /usr/lib/systemd/tests/unit-tests/test-journal-enum \
  /usr/lib/systemd/tests/unit-tests/test-journal-file \
  /usr/lib/systemd/tests/unit-tests/test-journal-flush \
  /usr/lib/systemd/tests/unit-tests/test-journal-header-util \
  /usr/lib/systemd/tests/unit-tests/test-journal-importer \
  /usr/lib/systemd/tests/unit-tests/test-journal-init \
  /usr/lib/systemd/tests/unit-tests/test-journal-interleaving \
  /usr/lib/systemd/tests/unit-tests/test-journal-match \
  /usr/lib/systemd/tests/unit-tests/test-journal-send \
  /usr/lib/systemd/tests/unit-tests/test-journal-stream \
  /usr/lib/systemd/tests/unit-tests/test-journal-verify \
  /usr/lib/systemd/tests/unit-tests/test-journald-config \
  /usr/lib/systemd/tests/unit-tests/test-journald-rate-limit \
  /usr/lib/systemd/tests/unit-tests/test-journald-syslog \
  /usr/lib/systemd/tests/unit-tests/test-journald-tables \
  /usr/lib/systemd/tests/unit-tests/test-json \
  /usr/lib/systemd/tests/unit-tests/test-kbd-util \
  /usr/lib/systemd/tests/unit-tests/test-kexec \
  /usr/lib/systemd/tests/unit-tests/test-label \
  /usr/lib/systemd/tests/unit-tests/test-libcrypt-util \
  /usr/lib/systemd/tests/unit-tests/test-libmount \
  /usr/lib/systemd/tests/unit-tests/test-libsystemd-sym \
  /usr/lib/systemd/tests/unit-tests/test-libudev \
  /usr/lib/systemd/tests/unit-tests/test-libudev-sym \
  /usr/lib/systemd/tests/unit-tests/test-limits-util \
  /usr/lib/systemd/tests/unit-tests/test-link \
  /usr/lib/systemd/tests/unit-tests/test-list \
  /usr/lib/systemd/tests/unit-tests/test-lldp-rx \
  /usr/lib/systemd/tests/unit-tests/test-load-fragment \
  /usr/lib/systemd/tests/unit-tests/test-local-addresses \
  /usr/lib/systemd/tests/unit-tests/test-locale-util \
  /usr/lib/systemd/tests/unit-tests/test-localed-util \
  /usr/lib/systemd/tests/unit-tests/test-lock-util \
  /usr/lib/systemd/tests/unit-tests/test-log \
  /usr/lib/systemd/tests/unit-tests/test-logarithm \
  /usr/lib/systemd/tests/unit-tests/test-login \
  /usr/lib/systemd/tests/unit-tests/test-login-shared \
  /usr/lib/systemd/tests/unit-tests/test-login-tables \
  /usr/lib/systemd/tests/unit-tests/test-login-util \
  /usr/lib/systemd/tests/unit-tests/test-loop-util \
  /usr/lib/systemd/tests/unit-tests/test-loopback \
  /usr/lib/systemd/tests/unit-tests/test-machine-tables \
  /usr/lib/systemd/tests/unit-tests/test-machine-util \
  /usr/lib/systemd/tests/unit-tests/test-macro \
  /usr/lib/systemd/tests/unit-tests/test-main-func \
  /usr/lib/systemd/tests/unit-tests/test-main-func-fiber \
  /usr/lib/systemd/tests/unit-tests/test-math-util \
  /usr/lib/systemd/tests/unit-tests/test-memfd-util \
  /usr/lib/systemd/tests/unit-tests/test-memory-util \
  /usr/lib/systemd/tests/unit-tests/test-mempool \
  /usr/lib/systemd/tests/unit-tests/test-memstream-util \
  /usr/lib/systemd/tests/unit-tests/test-mkdir \
  /usr/lib/systemd/tests/unit-tests/test-mmap-cache \
  /usr/lib/systemd/tests/unit-tests/test-modhex \
  /usr/lib/systemd/tests/unit-tests/test-mount-util \
  /usr/lib/systemd/tests/unit-tests/test-mountpoint-util \
  /usr/lib/systemd/tests/unit-tests/test-mstack \
  /usr/lib/systemd/tests/unit-tests/test-namespace \
  /usr/lib/systemd/tests/unit-tests/test-namespace-util \
  /usr/lib/systemd/tests/unit-tests/test-ndisc-option \
  /usr/lib/systemd/tests/unit-tests/test-ndisc-ra \
  /usr/lib/systemd/tests/unit-tests/test-ndisc-rs \
  /usr/lib/systemd/tests/unit-tests/test-net-naming-scheme \
  /usr/lib/systemd/tests/unit-tests/test-netlink \
  /usr/lib/systemd/tests/unit-tests/test-network \
  /usr/lib/systemd/tests/unit-tests/test-network-generator \
  /usr/lib/systemd/tests/unit-tests/test-network-generator-conversion.sh \
  /usr/lib/systemd/tests/unit-tests/test-network-tables \
  /usr/lib/systemd/tests/unit-tests/test-networkd-address \
  /usr/lib/systemd/tests/unit-tests/test-networkd-conf \
  /usr/lib/systemd/tests/unit-tests/test-networkd-util \
  /usr/lib/systemd/tests/unit-tests/test-notify-recv \
  /usr/lib/systemd/tests/unit-tests/test-nspawn-tables \
  /usr/lib/systemd/tests/unit-tests/test-nsresource
```

Key output:

```text
systemd
```

---

<a id="step-58"></a>

## inventory-owners-023

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/lib/systemd/tests/unit-tests/test-nss-hosts \
  /usr/lib/systemd/tests/unit-tests/test-nss-users \
  /usr/lib/systemd/tests/unit-tests/test-nulstr-util \
  /usr/lib/systemd/tests/unit-tests/test-oci-util \
  /usr/lib/systemd/tests/unit-tests/test-offline-passwd \
  /usr/lib/systemd/tests/unit-tests/test-oomd-util \
  /usr/lib/systemd/tests/unit-tests/test-open-file \
  /usr/lib/systemd/tests/unit-tests/test-options \
  /usr/lib/systemd/tests/unit-tests/test-ordered-set \
  /usr/lib/systemd/tests/unit-tests/test-os-util \
  /usr/lib/systemd/tests/unit-tests/test-osc-context \
  /usr/lib/systemd/tests/unit-tests/test-parse-argument \
  /usr/lib/systemd/tests/unit-tests/test-parse-helpers \
  /usr/lib/systemd/tests/unit-tests/test-parse-util \
  /usr/lib/systemd/tests/unit-tests/test-path \
  /usr/lib/systemd/tests/unit-tests/test-path-lookup \
  /usr/lib/systemd/tests/unit-tests/test-path-util \
  /usr/lib/systemd/tests/unit-tests/test-pe-binary \
  /usr/lib/systemd/tests/unit-tests/test-percent-util \
  /usr/lib/systemd/tests/unit-tests/test-pidfd-util \
  /usr/lib/systemd/tests/unit-tests/test-pidref \
  /usr/lib/systemd/tests/unit-tests/test-pkcs7-util \
  /usr/lib/systemd/tests/unit-tests/test-plymouth-util \
  /usr/lib/systemd/tests/unit-tests/test-pressure \
  /usr/lib/systemd/tests/unit-tests/test-pretty-print \
  /usr/lib/systemd/tests/unit-tests/test-printf \
  /usr/lib/systemd/tests/unit-tests/test-prioq \
  /usr/lib/systemd/tests/unit-tests/test-proc-cmdline \
  /usr/lib/systemd/tests/unit-tests/test-process-util \
  /usr/lib/systemd/tests/unit-tests/test-procfs-util \
  /usr/lib/systemd/tests/unit-tests/test-progress-bar \
  /usr/lib/systemd/tests/unit-tests/test-psi-util \
  /usr/lib/systemd/tests/unit-tests/test-qmp-client \
  /usr/lib/systemd/tests/unit-tests/test-qmp-client-qemu \
  /usr/lib/systemd/tests/unit-tests/test-qrcode-util \
  /usr/lib/systemd/tests/unit-tests/test-random-util \
  /usr/lib/systemd/tests/unit-tests/test-ratelimit \
  /usr/lib/systemd/tests/unit-tests/test-raw-clone \
  /usr/lib/systemd/tests/unit-tests/test-recovery-key \
  /usr/lib/systemd/tests/unit-tests/test-recurse-dir \
  /usr/lib/systemd/tests/unit-tests/test-replace-var \
  /usr/lib/systemd/tests/unit-tests/test-reread-partition-table \
  /usr/lib/systemd/tests/unit-tests/test-resolve \
  /usr/lib/systemd/tests/unit-tests/test-resolve-tables \
  /usr/lib/systemd/tests/unit-tests/test-resolved-etc-hosts \
  /usr/lib/systemd/tests/unit-tests/test-resolved-link \
  /usr/lib/systemd/tests/unit-tests/test-resolved-manager \
  /usr/lib/systemd/tests/unit-tests/test-resolved-packet \
  /usr/lib/systemd/tests/unit-tests/test-resolved-stream \
  /usr/lib/systemd/tests/unit-tests/test-rlimit-util \
  /usr/lib/systemd/tests/unit-tests/test-rm-rf \
  /usr/lib/systemd/tests/unit-tests/test-sbat \
  /usr/lib/systemd/tests/unit-tests/test-sched-prio \
  /usr/lib/systemd/tests/unit-tests/test-sd-device \
  /usr/lib/systemd/tests/unit-tests/test-sd-device-monitor \
  /usr/lib/systemd/tests/unit-tests/test-sd-device-thread \
  /usr/lib/systemd/tests/unit-tests/test-sd-hwdb \
  /usr/lib/systemd/tests/unit-tests/test-sd-login \
  /usr/lib/systemd/tests/unit-tests/test-sd-path \
  /usr/lib/systemd/tests/unit-tests/test-seccomp \
  /usr/lib/systemd/tests/unit-tests/test-secure-bits \
  /usr/lib/systemd/tests/unit-tests/test-selinux \
  /usr/lib/systemd/tests/unit-tests/test-serialize \
  /usr/lib/systemd/tests/unit-tests/test-set \
  /usr/lib/systemd/tests/unit-tests/test-set-disable-mempool \
  /usr/lib/systemd/tests/unit-tests/test-sha1 \
  /usr/lib/systemd/tests/unit-tests/test-sha256 \
  /usr/lib/systemd/tests/unit-tests/test-sigbus \
  /usr/lib/systemd/tests/unit-tests/test-signal-util \
  /usr/lib/systemd/tests/unit-tests/test-siphash24 \
  /usr/lib/systemd/tests/unit-tests/test-sizeof \
  /usr/lib/systemd/tests/unit-tests/test-sleep-config \
  /usr/lib/systemd/tests/unit-tests/test-socket-netlink \
  /usr/lib/systemd/tests/unit-tests/test-socket-util \
  /usr/lib/systemd/tests/unit-tests/test-specifier \
  /usr/lib/systemd/tests/unit-tests/test-stat-util \
  /usr/lib/systemd/tests/unit-tests/test-static-destruct \
  /usr/lib/systemd/tests/unit-tests/test-stdio \
  /usr/lib/systemd/tests/unit-tests/test-strbuf \
  /usr/lib/systemd/tests/unit-tests/test-string-util \
  /usr/lib/systemd/tests/unit-tests/test-strip-tab-ansi \
  /usr/lib/systemd/tests/unit-tests/test-strv \
  /usr/lib/systemd/tests/unit-tests/test-strxcpyx \
  /usr/lib/systemd/tests/unit-tests/test-sysctl-util \
  /usr/lib/systemd/tests/unit-tests/test-sysupdate-util \
  /usr/lib/systemd/tests/unit-tests/test-sysusers.sh \
  /usr/lib/systemd/tests/unit-tests/test-tables \
  /usr/lib/systemd/tests/unit-tests/test-taint \
  /usr/lib/systemd/tests/unit-tests/test-terminal-util \
  /usr/lib/systemd/tests/unit-tests/test-tests \
  /usr/lib/systemd/tests/unit-tests/test-time-util \
  /usr/lib/systemd/tests/unit-tests/test-timesync \
  /usr/lib/systemd/tests/unit-tests/test-tlv-util \
  /usr/lib/systemd/tests/unit-tests/test-tmpfile-util \
  /usr/lib/systemd/tests/unit-tests/test-tpm2 \
  /usr/lib/systemd/tests/unit-tests/test-udev-builtin \
  /usr/lib/systemd/tests/unit-tests/test-udev-device-thread \
  /usr/lib/systemd/tests/unit-tests/test-udev-format \
  /usr/lib/systemd/tests/unit-tests/test-udev-manager \
  /usr/lib/systemd/tests/unit-tests/test-udev-node
```

Key output:

```text
systemd
```

---

<a id="step-59"></a>

## inventory-owners-024

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/lib/systemd/tests/unit-tests/test-udev-rules \
  /usr/lib/systemd/tests/unit-tests/test-udev-spawn \
  /usr/lib/systemd/tests/unit-tests/test-udev-util \
  /usr/lib/systemd/tests/unit-tests/test-udev.py \
  /usr/lib/systemd/tests/unit-tests/test-uid-classification \
  /usr/lib/systemd/tests/unit-tests/test-uid-range \
  /usr/lib/systemd/tests/unit-tests/test-umask-util \
  /usr/lib/systemd/tests/unit-tests/test-umount \
  /usr/lib/systemd/tests/unit-tests/test-unaligned \
  /usr/lib/systemd/tests/unit-tests/test-unit-file \
  /usr/lib/systemd/tests/unit-tests/test-unit-name \
  /usr/lib/systemd/tests/unit-tests/test-unit-serialize \
  /usr/lib/systemd/tests/unit-tests/test-user-record \
  /usr/lib/systemd/tests/unit-tests/test-user-record-nss \
  /usr/lib/systemd/tests/unit-tests/test-user-util \
  /usr/lib/systemd/tests/unit-tests/test-utf8 \
  /usr/lib/systemd/tests/unit-tests/test-utmp \
  /usr/lib/systemd/tests/unit-tests/test-varlink \
  /usr/lib/systemd/tests/unit-tests/test-varlink-idl \
  /usr/lib/systemd/tests/unit-tests/test-varlink-idl-job \
  /usr/lib/systemd/tests/unit-tests/test-varlink-idl-login \
  /usr/lib/systemd/tests/unit-tests/test-varlink-idl-machine \
  /usr/lib/systemd/tests/unit-tests/test-varlink-idl-manager \
  /usr/lib/systemd/tests/unit-tests/test-varlink-idl-unit \
  /usr/lib/systemd/tests/unit-tests/test-verbs \
  /usr/lib/systemd/tests/unit-tests/test-verify \
  /usr/lib/systemd/tests/unit-tests/test-vmspawn-mount \
  /usr/lib/systemd/tests/unit-tests/test-vmspawn-qemu-config \
  /usr/lib/systemd/tests/unit-tests/test-vmspawn-util \
  /usr/lib/systemd/tests/unit-tests/test-vpick \
  /usr/lib/systemd/tests/unit-tests/test-watch-pid \
  /usr/lib/systemd/tests/unit-tests/test-web-util \
  /usr/lib/systemd/tests/unit-tests/test-xattr-util \
  /usr/lib/systemd/tests/unit-tests/test-xdg-autostart \
  /usr/lib/systemd/tests/unit-tests/test-xml \
  /usr/lib/systemd/tests/unit-tests/testdata \
  /usr/lib/systemd/tests/unit-tests/unsafe/test-console-stdio \
  /usr/lib/systemd/tests/unit-tests/unsafe/test-ipcrm \
  /usr/lib/systemd/tests/unit-tests/unsafe/test-watchdog
```

Key output:

```text
systemd
```

---

<a id="step-60"></a>

## inventory-rpm-integrity

Exit: **3**. Execution UID: 0.

```sh
rpm -V systemd systemd-libs systemd-networkd systemd-pam systemd-resolved systemd-rpm-macros systemd-shared systemd-sysusers systemd-udev
```

Key output:

```text
.M.......  g /etc/machine-id
S.5....T.    /var/lib/systemd/catalog/database
.M....G..    /var/log/btmp
......G..    /var/log/lastlog
.M....G..    /var/log/wtmp
.M.......  g /etc/resolv.conf
.M.......  g /etc/udev/hwdb.bin
SM5....T.    /var/lib/systemd/random-seed
```

---

<a id="step-61"></a>

## fixture-journal-generator

Exit: **0**. Execution UID: 0.

```sh
/usr/lib/systemd/tests/unit-tests/test-journal keep
```

Key output:

```text
/* test_enumerate_unique_field_list_cycle */
Reserving 1023 entries in field hash table.
Reserving 2047 entries in data hash table.
Journal effective settings seal=no keyed_hash=yes compress=zstd compress_threshold_bytes=512B
Journal file /var/tmp/journal-iJYs8N/test.journal is synchronously transitioning to offline.
Starting new synchronous offlining operation for journal file /var/tmp/journal-iJYs8N/test.journal.
Considering root directory '/var/tmp/journal-iJYs8N'.
Root directory /var/tmp/journal-iJYs8N added.
Tail realtime timestamp: Fri 2026-12-11 04:37:18 UTC (662543f44e2c9)
Tail monotonic timestamp: 2w 1d 17h 21min 35.952s (13c4cab2cd3)
Objects: 11
Entry objects: 3
Data objects: 2
Data hash table fill: 0.1%
Field objects: 2
Field hash table fill: 0.2%
Tag objects: 0
Entry array objects: 2
Deepest field hash chain: 0
Deepest data hash chain: 0
Disk usage: 8M
------------------------------------------------------------
```

---

<a id="step-62"></a>

## fixture-journal-verify-000

Exit: **0**. Execution UID: 0.

```sh
journalctl --file=/var/tmp/journal-2iEDMO/test.journal --verify
```

Key output:

```text
PASS: /var/tmp/journal-2iEDMO/test.journal
```

---

<a id="step-63"></a>

## fixture-journal-verify-000

Exit: **0**. Execution UID: 0.

```sh
journalctl --file=/var/tmp/journal-2YDZfJ/test.journal --verify
```

Key output:

```text
PASS: /var/tmp/journal-2YDZfJ/test.journal
```

---

<a id="step-64"></a>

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
  /bundle/rpms/systemd-262.2-2.1.nor.it20261201on.riscv64.rpm \
  /bundle/rpms/systemd-libs-262.2-2.1.nor.it20261201on.riscv64.rpm \
  /bundle/rpms/systemd-networkd-262.2-2.1.nor.it20261201on.riscv64.rpm \
  /bundle/rpms/systemd-pam-262.2-2.1.nor.it20261201on.riscv64.rpm \
  /bundle/rpms/systemd-resolved-262.2-2.1.nor.it20261201on.riscv64.rpm \
  /bundle/rpms/systemd-rpm-macros-262.2-2.1.nor.it20261201on.noarch.rpm \
  /bundle/rpms/systemd-shared-262.2-2.1.nor.it20261201on.riscv64.rpm \
  /bundle/rpms/systemd-sysusers-262.2-2.1.nor.it20261201on.riscv64.rpm \
  /bundle/rpms/systemd-udev-262.2-2.1.nor.it20261201on.riscv64.rpm \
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
 openruyi Base                          100% |  15.4 MiB/s |  23.4 MiB |  00m02s
Repositories loaded.
Package "libarchive-3.8.9-9.4.or.riscv64" is already installed.

Package                       Arch    Version                      Repository        Size
Upgrading:
 libarchive                   riscv64 0:3.8.9-9.5.or               Base         845.7 KiB
[58/61] Removing systemd-libs-0:261.1-2 100% |   1.7 KiB/s |  16.0   B |  00m00s
[59/61] Removing libsmartcols-0:2.42.4- 100% | 500.0   B/s |   4.0   B |  00m00s
[60/61] Removing libcap-0:2.76-5.29.or. 100% |   1.5 KiB/s |  14.0   B |  00m00s
[61/61] Removing libarchive-0:3.8.9-9.4 100% |   2.0   B/s |   9.0   B |  00m04s
>>> Running %triggerin scriptlet: systemd-0:262.2-2.1.nor.it20261201on.riscv64
>>> Finished %triggerin scriptlet: systemd-0:262.2-2.1.nor.it20261201on.riscv64
>>> Scriptlet output:
>>> Creating group 'systemd-network' with GID 993.
>>> Creating user 'systemd-network' (systemd Network Management) with UID 993 and GID 993.
>>> Creating group 'systemd-resolve' with GID 992.
>>> Creating user 'systemd-resolve' (systemd Resolver) with UID 992 and GID 992.
>>> 
Warning: skipped OpenPGP checks for 9 packages from repository: @commandline
Complete!
```

---

<a id="step-65"></a>

## fixture-journal-verify-000

Exit: **1**. Execution UID: 0.

```sh
journalctl --file=/var/tmp/journal-213vAy/test.journal --verify
```

Key output:

```text
00c218: Invalid object: Cannot assign requested address
File corruption detected at /var/tmp/journal-213vAy/test.journal:49688 (of 49688 bytes, 100%).
FAIL: /var/tmp/journal-213vAy/test.journal: Cannot assign requested address
```

---

<a id="step-66"></a>

## fixture-journal-verify-001

Exit: **1**. Execution UID: 0.

```sh
journalctl --file=/var/tmp/journal-21K19A/test.journal --verify
```

Key output:

```text
00c218: Invalid object: Cannot assign requested address
File corruption detected at /var/tmp/journal-21K19A/test.journal:49688 (of 49688 bytes, 100%).
FAIL: /var/tmp/journal-21K19A/test.journal: Cannot assign requested address
```

---

<a id="step-67"></a>

## fixture-journal-verify-002

Exit: **0**. Execution UID: 0.

```sh
journalctl --file=/var/tmp/journal-2d8533/test.journal --verify
```

Key output:

```text
PASS: /var/tmp/journal-2d8533/test.journal
```
