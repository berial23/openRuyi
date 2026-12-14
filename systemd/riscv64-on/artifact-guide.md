# What every archive file contains

[Profile overview](README.md) · [Test commands/results](tests.md)

Every numbered log below is mapped to its test or actual command and exit status. These original files are optional; the profile report already shows the result, arguments and key output.

| Archive member | Bytes | Meaning / command |
|---|---:|---|
| <code>build/binaries-after.xml</code> | 2693 | Complete list of produced binary RPM files |
| <code>build/binaries-before.xml</code> | 2693 | Complete list of produced binary RPM files |
| <code>build/build.log</code> | 7529325 | Complete RPM build output, including build-time checks |
| <code>build/buildenv.txt</code> | 36855 | Supporting file retained by the recorded build/test scenario |
| <code>build/buildinfo.xml</code> | 36776 | OBS build inputs, dependencies and target configuration |
| <code>build/history.xml</code> | 153 | OBS source revision and performed build identity |
| <code>build/manifest.json</code> | 755438 | Build/source identity and RPM header/file manifest |
| <code>build/statistics.xml</code> | 743 | OBS job identity and worker/build statistics |
| <code>runtime/architecture.log</code> | 8 | Command output: rpm --eval '%{_arch}'; exit 0; step architecture |
| <code>runtime/base-harness.py</code> | 27841 | Shared RPM installation, ownership checks and process execution functions. |
| <code>runtime/baseline-rpms.log</code> | 2904 | Command output: rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}<br>'; exit 0; step baseline-rpms |
| <code>runtime/command.json</code> | 970 | Recorded container invocation, image, permissions and mounts. |
| <code>runtime/complete-fixtures/architecture.log</code> | 8 | Command output: rpm --eval '%{_arch}'; exit 0; step architecture |
| <code>runtime/complete-fixtures/base-harness.py</code> | 27841 | Shared RPM installation, ownership checks and process execution functions. |
| <code>runtime/complete-fixtures/baseline-rpms.log</code> | 2904 | Command output: rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}<br>'; exit 0; step baseline-rpms |
| <code>runtime/complete-fixtures/cleanup.log</code> | 51 | Container removal result |
| <code>runtime/complete-fixtures/command.json</code> | 1299 | Recorded container invocation, image, permissions and mounts. |
| <code>runtime/complete-fixtures/config.json</code> | 1022090 | Exact RPM names/hashes, expected test payload, dependencies and fixture settings. |
| <code>runtime/complete-fixtures/container-isolation.json</code> | 1079 | Image identity, permissions, mounts/isolation and final container state |
| <code>runtime/complete-fixtures/container.log</code> | 1276 | Private fixture/configuration used by the recorded test scenario |
| <code>runtime/complete-fixtures/dependency-check.log</code> | 0 | Command output: dnf check; exit 0; step dependency-check |
| <code>runtime/complete-fixtures/entry-00412.log</code> | 10693 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/manual/test-journal-append |
| <code>runtime/complete-fixtures/entry-00422.log</code> | 228 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/manual/test-shift-uid |
| <code>runtime/complete-fixtures/fixture-journal-generator.log</code> | 52688 | Command output: /usr/lib/systemd/tests/unit-tests/test-journal keep; exit 0; step fixture-journal-generator |
| <code>runtime/complete-fixtures/fixture-journal-verify-000.log</code> | 43 | Command output: journalctl --file=/var/tmp/journal-2YDZfJ/test.journal --verify; exit 0; step fixture-journal-verify-000 |
| <code>runtime/complete-fixtures/harness.py</code> | 55823 | Performs this profile’s installation, file checks, smoke commands and installed-test execution. |
| <code>runtime/complete-fixtures/hostname-wordlist/1</code> | 58 | Private fixture/configuration used by the recorded test scenario |
| <code>runtime/complete-fixtures/install.log</code> | 16488 | Command output: dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/systemd-262.2-2.1.nor.it20261201on.riscv64.rpm /bundle/rpms/systemd-libs-262.2-2.1. … (full arguments below); exit 0; step install |
| <code>runtime/complete-fixtures/installed-nevra.log</code> | 445 | Command output: rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}<br>' systemd systemd-libs systemd-networkd systemd-pam systemd-resolved systemd-rpm-macros systemd-shared systemd-sysusers systemd-udev; exit 0; step installed-nevra |
| <code>runtime/complete-fixtures/installed-rpms.log</code> | 4396 | Command output: rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}<br>'; exit 0; step installed-rpms |
| <code>runtime/complete-fixtures/installed-test-inventory.json</code> | 1283810 | Complete installed-test files, roles, hashes and entry mapping |
| <code>runtime/complete-fixtures/inventory-owners-000.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/integration-tests/README.md /usr/lib/systemd/tests/integration-tests/TEST-01-BASIC/meson.build /usr/lib/systemd/tests/integration-tests/TEST-02-UNITTESTS/meson.build /usr/lib/systemd/ … (full arguments below); exit 0; step inventory-owners-000 |
| <code>runtime/complete-fixtures/inventory-owners-001.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-retry-fail.service /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TES … (full arguments below); exit 0; step inventory-owners-001 |
| <code>runtime/complete-fixtures/inventory-owners-002.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/integration-tests/TEST-80-NOTIFYACCESS/TEST-80-NOTIFYACCESS.units/notify-reload-well-behaved.service /usr/lib/systemd/tests/integration-tests/TEST-80-NOTIFYACCESS/TEST-80-NOTIFYACCESS … (full arguments below); exit 0; step inventory-owners-002 |
| <code>runtime/complete-fixtures/inventory-owners-003.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/mkosi/mkosi.extra/usr/lib/systemd/system/systemd-pcrfs@.service.d/exit-on-failure.conf /usr/lib/systemd/tests/mkosi/mkosi.extra/usr/lib/systemd/system/systemd-pcrphase-sysinit.service … (full arguments below); exit 0; step inventory-owners-003 |
| <code>runtime/complete-fixtures/inventory-owners-004.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/mkosi/mkosi.sync /usr/lib/systemd/tests/mkosi/mkosi.tools.conf/mkosi.conf /usr/lib/systemd/tests/mkosi/mkosi.tools.conf/mkosi.conf.d/arch.conf /usr/lib/systemd/tests/mkosi/mkosi.tools … (full arguments below); exit 0; step inventory-owners-004 |
| <code>runtime/complete-fixtures/inventory-owners-005.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-specifier-j-depends-wants.service /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-specifier-j-wants.servic … (full arguments below); exit 0; step inventory-owners-005 |
| <code>runtime/complete-fixtures/inventory-owners-006.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/test-engine/e.service /usr/lib/systemd/tests/testdata/test-engine/f.service /usr/lib/systemd/tests/testdata/test-engine/g.service /usr/lib/systemd/tests/testdata/test-engine/ … (full arguments below); exit 0; step inventory-owners-006 |
| <code>runtime/complete-fixtures/inventory-owners-007.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/test-execute/exec-privatetmp-disconnected-defaultdependencies-no.service /usr/lib/systemd/tests/testdata/test-execute/exec-privatetmp-disconnected-nodefaultdeps-nor-sandboxin … (full arguments below); exit 0; step inventory-owners-007 |
| <code>runtime/complete-fixtures/inventory-owners-008.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/test-fstab-generator/test-08-implicit-nfs.input /usr/lib/systemd/tests/testdata/test-fstab-generator/test-09-cifs.expected/initrd-usr-fs.target.requires/sysroot.mount /usr/li … (full arguments below); exit 0; step inventory-owners-008 |
| <code>runtime/complete-fixtures/inventory-owners-009.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/local-fs.target.requires/mnt-before.mount /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expec … (full arguments below); exit 0; step inventory-owners-009 |
| <code>runtime/complete-fixtures/inventory-owners-010.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/test-journals/no-rtc/system.journal.zst '/usr/lib/systemd/tests/testdata/test-journals/no-rtc/system@0005ebbfd42fc981-39a8842ec948769a.journal~.zst' '/usr/lib/systemd/tests/t … (full arguments below); exit 0; step inventory-owners-010 |
| <code>runtime/complete-fixtures/inventory-owners-011.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/test-network/conf/25-agent-client-peer.network /usr/lib/systemd/tests/testdata/test-network/conf/25-agent-client.network /usr/lib/systemd/tests/testdata/test-network/conf/25- … (full arguments below); exit 0; step inventory-owners-011 |
| <code>runtime/complete-fixtures/inventory-owners-012.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/test-network/conf/25-gateway-next-static.network /usr/lib/systemd/tests/testdata/test-network/conf/25-gateway-static.network /usr/lib/systemd/tests/testdata/test-network/conf … (full arguments below); exit 0; step inventory-owners-012 |
| <code>runtime/complete-fixtures/inventory-owners-013.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-gred.network /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-hhf.network /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-htb- … (full arguments below); exit 0; step inventory-owners-013 |
| <code>runtime/complete-fixtures/inventory-owners-014.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/test-network/conf/25-vxlan-independent.netdev /usr/lib/systemd/tests/testdata/test-network/conf/25-vxlan-ipv6.netdev /usr/lib/systemd/tests/testdata/test-network/conf/25-vxla … (full arguments below); exit 0; step inventory-owners-014 |
| <code>runtime/complete-fixtures/inventory-owners-015.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/test-resolve/sw1a1aa-sw1a2aa-sw1a2ab-sw1a2ac.find.me.uk.pkts /usr/lib/systemd/tests/testdata/test-resolve/teamits.com.pkts '/usr/lib/systemd/tests/testdata/test-resolve/vdwaa … (full arguments below); exit 0; step inventory-owners-015 |
| <code>runtime/complete-fixtures/inventory-owners-016.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.fss.sh /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.invocation.sh /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.journal-append.sh /usr/ … (full arguments below); exit 0; step inventory-owners-016 |
| <code>runtime/complete-fixtures/inventory-owners-017.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.IMPORT.sh /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.SYSTEMD_ALIAS.sh /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.SYSTEMD_WANTS-escape.sh /u … (full arguments below); exit 0; step inventory-owners-017 |
| <code>runtime/complete-fixtures/inventory-owners-018.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/units/TEST-30-ONCLOCKCHANGE.service /usr/lib/systemd/tests/testdata/units/TEST-30-ONCLOCKCHANGE.sh /usr/lib/systemd/tests/testdata/units/TEST-31-DEVICE-ENUMERATION.service /u … (full arguments below); exit 0; step inventory-owners-018 |
| <code>runtime/complete-fixtures/inventory-owners-019.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.delta.sh /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.detect-virt.sh /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.escape.sh /usr … (full arguments below); exit 0; step inventory-owners-019 |
| <code>runtime/complete-fixtures/inventory-owners-020.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/units/TEST-90-RESTRICT-FSACCESS.config.sh /usr/lib/systemd/tests/testdata/units/TEST-90-RESTRICT-FSACCESS.dm-verity-keyring.sh /usr/lib/systemd/tests/testdata/units/TEST-90-R … (full arguments below); exit 0; step inventory-owners-020 |
| <code>runtime/complete-fixtures/inventory-owners-021.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/unit-tests/test-bus-watch-bind /usr/lib/systemd/tests/unit-tests/test-busctl-introspect /usr/lib/systemd/tests/unit-tests/test-calendarspec /usr/lib/systemd/tests/unit-tests/test-capa … (full arguments below); exit 0; step inventory-owners-021 |
| <code>runtime/complete-fixtures/inventory-owners-022.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/unit-tests/test-gpt /usr/lib/systemd/tests/unit-tests/test-group-record-nss /usr/lib/systemd/tests/unit-tests/test-gunicode /usr/lib/systemd/tests/unit-tests/test-hash-funcs /usr/lib/ … (full arguments below); exit 0; step inventory-owners-022 |
| <code>runtime/complete-fixtures/inventory-owners-023.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/unit-tests/test-nss-hosts /usr/lib/systemd/tests/unit-tests/test-nss-users /usr/lib/systemd/tests/unit-tests/test-nulstr-util /usr/lib/systemd/tests/unit-tests/test-oci-util /usr/lib/ … (full arguments below); exit 0; step inventory-owners-023 |
| <code>runtime/complete-fixtures/inventory-owners-024.log</code> | 312 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/unit-tests/test-udev-rules /usr/lib/systemd/tests/unit-tests/test-udev-spawn /usr/lib/systemd/tests/unit-tests/test-udev-util /usr/lib/systemd/tests/unit-tests/test-udev.py /usr/lib/s … (full arguments below); exit 0; step inventory-owners-024 |
| <code>runtime/complete-fixtures/inventory-rpm-integrity.log</code> | 264 | Command output: rpm -V systemd systemd-libs systemd-networkd systemd-pam systemd-resolved systemd-rpm-macros systemd-shared systemd-sysusers systemd-udev; exit 3; step inventory-rpm-integrity |
| <code>runtime/complete-fixtures/owners-000.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/integration-tests/README.md /usr/lib/systemd/tests/integration-tests/TEST-01-BASIC/meson.build /usr/lib/systemd/tests/integration-tests/TEST-02-UNITTESTS/meson.build /usr/lib/systemd/ … (full arguments below); exit 0; step owners-000 |
| <code>runtime/complete-fixtures/owners-001.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-retry-fail.service /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TES … (full arguments below); exit 0; step owners-001 |
| <code>runtime/complete-fixtures/owners-002.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/integration-tests/TEST-80-NOTIFYACCESS/TEST-80-NOTIFYACCESS.units/notify-reload-well-behaved.service /usr/lib/systemd/tests/integration-tests/TEST-80-NOTIFYACCESS/TEST-80-NOTIFYACCESS … (full arguments below); exit 0; step owners-002 |
| <code>runtime/complete-fixtures/owners-003.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/mkosi/mkosi.extra/usr/lib/systemd/system/systemd-pcrfs@.service.d/exit-on-failure.conf /usr/lib/systemd/tests/mkosi/mkosi.extra/usr/lib/systemd/system/systemd-pcrphase-sysinit.service … (full arguments below); exit 0; step owners-003 |
| <code>runtime/complete-fixtures/owners-004.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/mkosi/mkosi.sync /usr/lib/systemd/tests/mkosi/mkosi.tools.conf/mkosi.conf /usr/lib/systemd/tests/mkosi/mkosi.tools.conf/mkosi.conf.d/arch.conf /usr/lib/systemd/tests/mkosi/mkosi.tools … (full arguments below); exit 0; step owners-004 |
| <code>runtime/complete-fixtures/owners-005.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-specifier-j-depends-wants.service /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-specifier-j-wants.servic … (full arguments below); exit 0; step owners-005 |
| <code>runtime/complete-fixtures/owners-006.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/test-engine/e.service /usr/lib/systemd/tests/testdata/test-engine/f.service /usr/lib/systemd/tests/testdata/test-engine/g.service /usr/lib/systemd/tests/testdata/test-engine/ … (full arguments below); exit 0; step owners-006 |
| <code>runtime/complete-fixtures/owners-007.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/test-execute/exec-privatetmp-disconnected-defaultdependencies-no.service /usr/lib/systemd/tests/testdata/test-execute/exec-privatetmp-disconnected-nodefaultdeps-nor-sandboxin … (full arguments below); exit 0; step owners-007 |
| <code>runtime/complete-fixtures/owners-008.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/test-fstab-generator/test-08-implicit-nfs.input /usr/lib/systemd/tests/testdata/test-fstab-generator/test-09-cifs.expected/initrd-usr-fs.target.requires/sysroot.mount /usr/li … (full arguments below); exit 0; step owners-008 |
| <code>runtime/complete-fixtures/owners-009.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/local-fs.target.requires/mnt-before.mount /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expec … (full arguments below); exit 0; step owners-009 |
| <code>runtime/complete-fixtures/owners-010.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/test-journals/no-rtc/system.journal.zst '/usr/lib/systemd/tests/testdata/test-journals/no-rtc/system@0005ebbfd42fc981-39a8842ec948769a.journal~.zst' '/usr/lib/systemd/tests/t … (full arguments below); exit 0; step owners-010 |
| <code>runtime/complete-fixtures/owners-011.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/test-network/conf/25-agent-client-peer.network /usr/lib/systemd/tests/testdata/test-network/conf/25-agent-client.network /usr/lib/systemd/tests/testdata/test-network/conf/25- … (full arguments below); exit 0; step owners-011 |
| <code>runtime/complete-fixtures/owners-012.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/test-network/conf/25-gateway-next-static.network /usr/lib/systemd/tests/testdata/test-network/conf/25-gateway-static.network /usr/lib/systemd/tests/testdata/test-network/conf … (full arguments below); exit 0; step owners-012 |
| <code>runtime/complete-fixtures/owners-013.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-gred.network /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-hhf.network /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-htb- … (full arguments below); exit 0; step owners-013 |
| <code>runtime/complete-fixtures/owners-014.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/test-network/conf/25-vxlan-independent.netdev /usr/lib/systemd/tests/testdata/test-network/conf/25-vxlan-ipv6.netdev /usr/lib/systemd/tests/testdata/test-network/conf/25-vxla … (full arguments below); exit 0; step owners-014 |
| <code>runtime/complete-fixtures/owners-015.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/test-resolve/sw1a1aa-sw1a2aa-sw1a2ab-sw1a2ac.find.me.uk.pkts /usr/lib/systemd/tests/testdata/test-resolve/teamits.com.pkts '/usr/lib/systemd/tests/testdata/test-resolve/vdwaa … (full arguments below); exit 0; step owners-015 |
| <code>runtime/complete-fixtures/owners-016.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.fss.sh /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.invocation.sh /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.journal-append.sh /usr/ … (full arguments below); exit 0; step owners-016 |
| <code>runtime/complete-fixtures/owners-017.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.IMPORT.sh /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.SYSTEMD_ALIAS.sh /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.SYSTEMD_WANTS-escape.sh /u … (full arguments below); exit 0; step owners-017 |
| <code>runtime/complete-fixtures/owners-018.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/units/TEST-30-ONCLOCKCHANGE.service /usr/lib/systemd/tests/testdata/units/TEST-30-ONCLOCKCHANGE.sh /usr/lib/systemd/tests/testdata/units/TEST-31-DEVICE-ENUMERATION.service /u … (full arguments below); exit 0; step owners-018 |
| <code>runtime/complete-fixtures/owners-019.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.delta.sh /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.detect-virt.sh /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.escape.sh /usr … (full arguments below); exit 0; step owners-019 |
| <code>runtime/complete-fixtures/owners-020.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/units/TEST-90-RESTRICT-FSACCESS.config.sh /usr/lib/systemd/tests/testdata/units/TEST-90-RESTRICT-FSACCESS.dm-verity-keyring.sh /usr/lib/systemd/tests/testdata/units/TEST-90-R … (full arguments below); exit 0; step owners-020 |
| <code>runtime/complete-fixtures/owners-021.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/unit-tests/test-bus-watch-bind /usr/lib/systemd/tests/unit-tests/test-busctl-introspect /usr/lib/systemd/tests/unit-tests/test-calendarspec /usr/lib/systemd/tests/unit-tests/test-capa … (full arguments below); exit 0; step owners-021 |
| <code>runtime/complete-fixtures/owners-022.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/unit-tests/test-gpt /usr/lib/systemd/tests/unit-tests/test-group-record-nss /usr/lib/systemd/tests/unit-tests/test-gunicode /usr/lib/systemd/tests/unit-tests/test-hash-funcs /usr/lib/ … (full arguments below); exit 0; step owners-022 |
| <code>runtime/complete-fixtures/owners-023.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/unit-tests/test-nss-hosts /usr/lib/systemd/tests/unit-tests/test-nss-users /usr/lib/systemd/tests/unit-tests/test-nulstr-util /usr/lib/systemd/tests/unit-tests/test-oci-util /usr/lib/ … (full arguments below); exit 0; step owners-023 |
| <code>runtime/complete-fixtures/owners-024.log</code> | 312 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/unit-tests/test-udev-rules /usr/lib/systemd/tests/unit-tests/test-udev-spawn /usr/lib/systemd/tests/unit-tests/test-udev-util /usr/lib/systemd/tests/unit-tests/test-udev.py /usr/lib/s … (full arguments below); exit 0; step owners-024 |
| <code>runtime/complete-fixtures/private-session-bus.log</code> | 0 | Private fixture/configuration used by the recorded test scenario |
| <code>runtime/complete-fixtures/private-system-bus.log</code> | 0 | Private fixture/configuration used by the recorded test scenario |
| <code>runtime/complete-fixtures/request.json</code> | 196 | Selects the private fixture scenario and installed entries used by this execution. |
| <code>runtime/complete-fixtures/result.json</code> | 1279833 | Structured installation/test outcome, phase commands and file inventory |
| <code>runtime/complete-fixtures/rpm-verify.log</code> | 264 | Command output: rpm -V systemd systemd-libs systemd-networkd systemd-pam systemd-resolved systemd-rpm-macros systemd-shared systemd-sysusers systemd-udev; exit 3; step rpm-verify |
| <code>runtime/complete-fixtures/smoke-0.log</code> | 308 | Command output: /usr/bin/systemctl --version; exit 0; step smoke-0 |
| <code>runtime/complete-fixtures/smoke-1.log</code> | 308 | Command output: /usr/bin/systemd-analyze --version; exit 0; step smoke-1 |
| <code>runtime/complete-fixtures/test-prerequisites-nevra.log</code> | 352 | Command output: rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}<br>' dbus-tools diffutils cryptsetup-libs elfutils libarchive libpwquality libmicrohttpd kmod-libs libseccomp cpio kbd; exit 0; step test-prerequisites-nevra |
| <code>runtime/config.json</code> | 1022090 | Exact RPM names/hashes, expected test payload, dependencies and fixture settings. |
| <code>runtime/container-cleanup.log</code> | 37 | Container removal result |
| <code>runtime/container-isolation.json</code> | 1106 | Image identity, permissions, mounts/isolation and final container state |
| <code>runtime/container.log</code> | 19407 | Supporting private fixture/scenario output; final verdict uses the mapped test output above |
| <code>runtime/dependency-check.log</code> | 0 | Command output: dnf check; exit 0; step dependency-check |
| <code>runtime/entry-00400.log</code> | 225939 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/manual/test-bus-benchmark |
| <code>runtime/entry-00401.log</code> | 200 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/manual/test-chase-manual |
| <code>runtime/entry-00402.log</code> | 494 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/manual/test-coredump-vacuum |
| <code>runtime/entry-00408.log</code> | 583 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/manual/test-hostname-pick-word |
| <code>runtime/entry-00410.log</code> | 89656 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/manual/test-install |
| <code>runtime/entry-00412.log</code> | 96796035 | Command output: /usr/lib/systemd/tests/unit-tests/manual/test-journal-append; exit -9; step entry-00412 |
| <code>runtime/entry-00413.log</code> | 930 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/manual/test-journal-dump |
| <code>runtime/entry-00422.log</code> | 334 | Command output: python3 -c [recorded program below] /usr/lib/systemd/tests/unit-tests/manual/test-shift-uid; exit 1; step entry-00422 |
| <code>runtime/entry-00423.log</code> | 0 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/manual/test-sleep |
| <code>runtime/entry-00424.log</code> | 274 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/manual/test-tar |
| <code>runtime/entry-00425.log</code> | 48 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/manual/test-thp |
| <code>runtime/entry-00427.log</code> | 288 | Command output: /usr/lib/systemd/tests/unit-tests/test-acl-util; exit 77; step entry-00427 |
| <code>runtime/entry-00428.log</code> | 19 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-af-list |
| <code>runtime/entry-00429.log</code> | 4089 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-alloc-util |
| <code>runtime/entry-00430.log</code> | 1573 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-architecture |
| <code>runtime/entry-00431.log</code> | 988 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-argv-util |
| <code>runtime/entry-00432.log</code> | 807 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-arphrd-util |
| <code>runtime/entry-00433.log</code> | 34 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-ask-password-agent |
| <code>runtime/entry-00434.log</code> | 592 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-async |
| <code>runtime/entry-00435.log</code> | 59903 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-audit-type |
| <code>runtime/entry-00436.log</code> | 35 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-audit-util |
| <code>runtime/entry-00437.log</code> | 55 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-barrier |
| <code>runtime/entry-00438.log</code> | 202 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-battery-capacity |
| <code>runtime/entry-00439.log</code> | 694 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-bcd |
| <code>runtime/entry-00440.log</code> | 39 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-binfmt-util |
| <code>runtime/entry-00441.log</code> | 16 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-bitfield |
| <code>runtime/entry-00442.log</code> | 0 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-bitmap |
| <code>runtime/entry-00443.log</code> | 802 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-blockdev-util |
| <code>runtime/entry-00444.log</code> | 278 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-boot-timestamps |
| <code>runtime/entry-00445.log</code> | 102 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-bootspec |
| <code>runtime/entry-00446.log</code> | 38 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-bootspec-util |
| <code>runtime/entry-00447.log</code> | 1686 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-bpf-devices |
| <code>runtime/entry-00448.log</code> | 180 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-bpf-firewall |
| <code>runtime/entry-00449.log</code> | 179 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-bpf-foreign-programs |
| <code>runtime/entry-00450.log</code> | 20015 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-bpf-restrict-fs |
| <code>runtime/entry-00451.log</code> | 54 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-btrfs |
| <code>runtime/entry-00452.log</code> | 24 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-build-path |
| <code>runtime/entry-00453.log</code> | 868 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-bus-address |
| <code>runtime/entry-00454.log</code> | 2053 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-bus-chat |
| <code>runtime/entry-00455.log</code> | 0 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-bus-cleanup |
| <code>runtime/entry-00456.log</code> | 3869 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-bus-creds |
| <code>runtime/entry-00457.log</code> | 9988 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-bus-error |
| <code>runtime/entry-00458.log</code> | 5890 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-bus-fiber |
| <code>runtime/entry-00459.log</code> | 11222 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-bus-introspect |
| <code>runtime/entry-00460.log</code> | 10906 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-bus-marshal |
| <code>runtime/entry-00461.log</code> | 2869 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-bus-match |
| <code>runtime/entry-00462.log</code> | 130895 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-bus-objects |
| <code>runtime/entry-00463.log</code> | 116 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-bus-peersockaddr |
| <code>runtime/entry-00464.log</code> | 0 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-bus-queue-ref-cycle |
| <code>runtime/entry-00465.log</code> | 11450 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-bus-server |
| <code>runtime/entry-00466.log</code> | 26 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-bus-signature |
| <code>runtime/entry-00467.log</code> | 22 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-bus-track |
| <code>runtime/entry-00468.log</code> | 75563 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-bus-unit-util |
| <code>runtime/entry-00469.log</code> | 1521 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-bus-util |
| <code>runtime/entry-00470.log</code> | 11866 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-bus-vtable |
| <code>runtime/entry-00471.log</code> | 0 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-bus-vtable-cc |
| <code>runtime/entry-00472.log</code> | 18948 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-bus-watch-bind |
| <code>runtime/entry-00473.log</code> | 1720 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-busctl-introspect |
| <code>runtime/entry-00474.log</code> | 9352 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-calendarspec |
| <code>runtime/entry-00475.log</code> | 65291 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-capability-list |
| <code>runtime/entry-00476.log</code> | 1314 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-capability-util |
| <code>runtime/entry-00477.log</code> | 60086 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-catalog |
| <code>runtime/entry-00478.log</code> | 35 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-cgroup-cpu |
| <code>runtime/entry-00479.log</code> | 118 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-cgroup-mask |
| <code>runtime/entry-00480.log</code> | 269 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-cgroup-setup |
| <code>runtime/entry-00481.log</code> | 9599 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-cgroup-util |
| <code>runtime/entry-00482.log</code> | 233 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-chase |
| <code>runtime/entry-00483.log</code> | 16 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-chid |
| <code>runtime/entry-00484.log</code> | 22 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-chid-match |
| <code>runtime/entry-00485.log</code> | 27 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-chown-rec |
| <code>runtime/entry-00486.log</code> | 509 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-clock |
| <code>runtime/entry-00487.log</code> | 44 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-color-util |
| <code>runtime/entry-00488.log</code> | 94 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-compare-operator |
| <code>runtime/entry-00489.log</code> | 19 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-compare-versions.sh |
| <code>runtime/entry-00490.log</code> | 51064 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-compress |
| <code>runtime/entry-00491.log</code> | 1783 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-compress-benchmark |
| <code>runtime/entry-00492.log</code> | 9043 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-condition |
| <code>runtime/entry-00493.log</code> | 32713 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-conf-files |
| <code>runtime/entry-00494.log</code> | 3826 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-conf-parser |
| <code>runtime/entry-00495.log</code> | 1084 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-copy |
| <code>runtime/entry-00496.log</code> | 2413 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-core-unit |
| <code>runtime/entry-00497.log</code> | 552 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-coredump-util |
| <code>runtime/entry-00498.log</code> | 5753 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-cpu-set-util |
| <code>runtime/entry-00499.log</code> | 4322 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-creds |
| <code>runtime/entry-00500.log</code> | 645 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-crypto-util |
| <code>runtime/entry-00501.log</code> | 584 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-curl-util |
| <code>runtime/entry-00502.log</code> | 0 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-daemon |
| <code>runtime/entry-00503.log</code> | 121 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-data-fd-util |
| <code>runtime/entry-00504.log</code> | 5334 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-date |
| <code>runtime/entry-00505.log</code> | 0 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-dev-setup |
| <code>runtime/entry-00506.log</code> | 161 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-device-nodes |
| <code>runtime/entry-00507.log</code> | 693 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-device-util |
| <code>runtime/entry-00508.log</code> | 462 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-devnum-util |
| <code>runtime/entry-00509.log</code> | 14817 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-dhcp-client |
| <code>runtime/entry-00510.log</code> | 52 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-dhcp-client-id |
| <code>runtime/entry-00511.log</code> | 36 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-dhcp-duid |
| <code>runtime/entry-00512.log</code> | 6420 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-dhcp-message |
| <code>runtime/entry-00513.log</code> | 1549 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-dhcp-relay |
| <code>runtime/entry-00514.log</code> | 4938 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-dhcp-server |
| <code>runtime/entry-00515.log</code> | 3306 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-dhcp6-client |
| <code>runtime/entry-00516.log</code> | 109 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-dirent-util |
| <code>runtime/entry-00517.log</code> | 1824 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-dlopen-so |
| <code>runtime/entry-00518.log</code> | 558 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-dns-answer |
| <code>runtime/entry-00519.log</code> | 254 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-dns-browse-services |
| <code>runtime/entry-00520.log</code> | 8902 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-dns-cache |
| <code>runtime/entry-00521.log</code> | 10367 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-dns-domain |
| <code>runtime/entry-00522.log</code> | 44633 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-dns-packet |
| <code>runtime/entry-00523.log</code> | 2063 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-dns-packet-append |
| <code>runtime/entry-00524.log</code> | 6585 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-dns-packet-extract |
| <code>runtime/entry-00525.log</code> | 87227 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-dns-query |
| <code>runtime/entry-00526.log</code> | 673 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-dns-question |
| <code>runtime/entry-00527.log</code> | 8586 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-dns-rr |
| <code>runtime/entry-00528.log</code> | 809 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-dns-scope |
| <code>runtime/entry-00529.log</code> | 417 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-dns-search-domain |
| <code>runtime/entry-00530.log</code> | 780 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-dns-server |
| <code>runtime/entry-00531.log</code> | 2228 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-dns-stub |
| <code>runtime/entry-00532.log</code> | 549 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-dns-synthesize |
| <code>runtime/entry-00533.log</code> | 6375 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-dns-transaction |
| <code>runtime/entry-00534.log</code> | 2645 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-dns-zone |
| <code>runtime/entry-00535.log</code> | 6770 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-dnssec |
| <code>runtime/entry-00536.log</code> | 6166 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-dnssec-crypto |
| <code>runtime/entry-00537.log</code> | 9155 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-efi-string |
| <code>runtime/entry-00538.log</code> | 244296 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-ellipsize |
| <code>runtime/entry-00539.log</code> | 34 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-emergency-action |
| <code>runtime/entry-00540.log</code> | 1108934 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-engine |
| <code>runtime/entry-00541.log</code> | 1017 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-env-file |
| <code>runtime/entry-00542.log</code> | 1476 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-env-util |
| <code>runtime/entry-00543.log</code> | 88 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-errno-list |
| <code>runtime/entry-00544.log</code> | 722 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-errno-util |
| <code>runtime/entry-00545.log</code> | 10931 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-escape |
| <code>runtime/entry-00546.log</code> | 558 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-ether-addr-util |
| <code>runtime/entry-00547.log</code> | 3560 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-event |
| <code>runtime/entry-00548.log</code> | 1603 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-event-future |
| <code>runtime/entry-00549.log</code> | 40 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-exec-directory |
| <code>runtime/entry-00550.log</code> | 8023 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-exec-util |
| <code>runtime/entry-00551.log</code> | 1653 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-execute |
| <code>runtime/entry-00552.log</code> | 0 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-execve |
| <code>runtime/entry-00553.log</code> | 2938 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-exit-status |
| <code>runtime/entry-00554.log</code> | 586 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-extract-word |
| <code>runtime/entry-00555.log</code> | 1985 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-fd-util |
| <code>runtime/entry-00556.log</code> | 236 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-fdset |
| <code>runtime/entry-00557.log</code> | 11747 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-fiber |
| <code>runtime/entry-00558.log</code> | 4756 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-fiber-io |
| <code>runtime/entry-00559.log</code> | 3631 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-fiber-ops |
| <code>runtime/entry-00560.log</code> | 142 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-fido-id-desc |
| <code>runtime/entry-00561.log</code> | 234 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-fiemap |
| <code>runtime/entry-00562.log</code> | 3737 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-fileio |
| <code>runtime/entry-00563.log</code> | 28 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-firewall-util |
| <code>runtime/entry-00564.log</code> | 38 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-firstboot-util |
| <code>runtime/entry-00565.log</code> | 6648 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-format-table |
| <code>runtime/entry-00566.log</code> | 24 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-format-util |
| <code>runtime/entry-00567.log</code> | 671 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-fs-util |
| <code>runtime/entry-00568.log</code> | 121 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-fsprg |
| <code>runtime/entry-00569.log</code> | 188206 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-fstab-generator.sh |
| <code>runtime/entry-00570.log</code> | 9589 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-fstab-util |
| <code>runtime/entry-00571.log</code> | 91 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-glob-util |
| <code>runtime/entry-00572.log</code> | 4479 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-gpt |
| <code>runtime/entry-00573.log</code> | 221 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-group-record-nss |
| <code>runtime/entry-00574.log</code> | 26 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-gunicode |
| <code>runtime/entry-00575.log</code> | 25 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-hash-funcs |
| <code>runtime/entry-00576.log</code> | 3275 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-hashmap |
| <code>runtime/entry-00577.log</code> | 1917 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-hexdecoct |
| <code>runtime/entry-00578.log</code> | 16 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-hmac |
| <code>runtime/entry-00579.log</code> | 1874 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-hostname-setup |
| <code>runtime/entry-00580.log</code> | 192 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-hostname-util |
| <code>runtime/entry-00581.log</code> | 719 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-id128 |
| <code>runtime/entry-00582.log</code> | 149 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-image-filter |
| <code>runtime/entry-00583.log</code> | 23101 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-image-policy |
| <code>runtime/entry-00584.log</code> | 73 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-import-util |
| <code>runtime/entry-00585.log</code> | 938 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-in-addr-prefix-util |
| <code>runtime/entry-00586.log</code> | 14182 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-in-addr-util |
| <code>runtime/entry-00587.log</code> | 148 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-initrd-cpio |
| <code>runtime/entry-00588.log</code> | 24 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-install-file |
| <code>runtime/entry-00589.log</code> | 13362 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-install-root |
| <code>runtime/entry-00590.log</code> | 71 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-io-util |
| <code>runtime/entry-00591.log</code> | 302 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-iovec-util |
| <code>runtime/entry-00592.log</code> | 521 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-iovec-wrapper |
| <code>runtime/entry-00593.log</code> | 100 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-ip-protocol-list |
| <code>runtime/entry-00594.log</code> | 1030 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-ip-util |
| <code>runtime/entry-00595.log</code> | 3284 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-ipv4ll |
| <code>runtime/entry-00596.log</code> | 6767 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-job-type |
| <code>runtime/entry-00597.log</code> | 52668 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-journal |
| <code>runtime/entry-00598.log</code> | 275 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-journal-enum |
| <code>runtime/entry-00599.log</code> | 296 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-journal-file |
| <code>runtime/entry-00600.log</code> | 178 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-journal-flush |
| <code>runtime/entry-00601.log</code> | 65 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-journal-header-util |
| <code>runtime/entry-00602.log</code> | 200 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-journal-importer |
| <code>runtime/entry-00603.log</code> | 119618 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-journal-init |
| <code>runtime/entry-00604.log</code> | 2713767 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-journal-interleaving |
| <code>runtime/entry-00605.log</code> | 591 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-journal-match |
| <code>runtime/entry-00606.log</code> | 78 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-journal-send |
| <code>runtime/entry-00607.log</code> | 169524 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-journal-stream |
| <code>runtime/entry-00608.log</code> | 2310337 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-journal-verify |
| <code>runtime/entry-00609.log</code> | 2994 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-journald-config |
| <code>runtime/entry-00610.log</code> | 34 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-journald-rate-limit |
| <code>runtime/entry-00611.log</code> | 124 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-journald-syslog |
| <code>runtime/entry-00612.log</code> | 1720 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-journald-tables |
| <code>runtime/entry-00613.log</code> | 26980 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-json |
| <code>runtime/entry-00614.log</code> | 5938 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-kbd-util |
| <code>runtime/entry-00615.log</code> | 580 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-kexec |
| <code>runtime/entry-00616.log</code> | 393 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-label |
| <code>runtime/entry-00617.log</code> | 1144 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-libcrypt-util |
| <code>runtime/entry-00618.log</code> | 1394 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-libmount |
| <code>runtime/entry-00619.log</code> | 105277 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-libsystemd-sym |
| <code>runtime/entry-00620.log</code> | 151640 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-libudev |
| <code>runtime/entry-00621.log</code> | 11356 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-libudev-sym |
| <code>runtime/entry-00622.log</code> | 271 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-limits-util |
| <code>runtime/entry-00623.log</code> | 4145 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-link |
| <code>runtime/entry-00624.log</code> | 0 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-list |
| <code>runtime/entry-00625.log</code> | 1320 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-lldp-rx |
| <code>runtime/entry-00626.log</code> | 65184 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-load-fragment |
| <code>runtime/entry-00627.log</code> | 8137 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-local-addresses |
| <code>runtime/entry-00628.log</code> | 3872 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-locale-util |
| <code>runtime/entry-00629.log</code> | 2026 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-localed-util |
| <code>runtime/entry-00630.log</code> | 63 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-lock-util |
| <code>runtime/entry-00631.log</code> | 354862 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-log |
| <code>runtime/entry-00632.log</code> | 145 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-logarithm |
| <code>runtime/entry-00633.log</code> | 1058 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-login |
| <code>runtime/entry-00634.log</code> | 28 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-login-shared |
| <code>runtime/entry-00635.log</code> | 7511 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-login-tables |
| <code>runtime/entry-00636.log</code> | 28 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-login-util |
| <code>runtime/entry-00637.log</code> | 5992 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-loop-util |
| <code>runtime/entry-00638.log</code> | 212 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-loopback |
| <code>runtime/entry-00639.log</code> | 2792 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-machine-tables |
| <code>runtime/entry-00640.log</code> | 268 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-machine-util |
| <code>runtime/entry-00641.log</code> | 552 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-macro |
| <code>runtime/entry-00642.log</code> | 1223 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-main-func |
| <code>runtime/entry-00643.log</code> | 0 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-main-func-fiber |
| <code>runtime/entry-00644.log</code> | 62 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-math-util |
| <code>runtime/entry-00645.log</code> | 28 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-memfd-util |
| <code>runtime/entry-00646.log</code> | 65 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-memory-util |
| <code>runtime/entry-00647.log</code> | 406 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-mempool |
| <code>runtime/entry-00648.log</code> | 113 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-memstream-util |
| <code>runtime/entry-00649.log</code> | 305 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-mkdir |
| <code>runtime/entry-00650.log</code> | 0 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-mmap-cache |
| <code>runtime/entry-00651.log</code> | 38 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-modhex |
| <code>runtime/entry-00652.log</code> | 11550 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-mount-util |
| <code>runtime/entry-00653.log</code> | 3036 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-mountpoint-util |
| <code>runtime/entry-00654.log</code> | 18 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-mstack |
| <code>runtime/entry-00655.log</code> | 853 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-namespace |
| <code>runtime/entry-00656.log</code> | 3017 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-namespace-util |
| <code>runtime/entry-00657.log</code> | 275 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-ndisc-option |
| <code>runtime/entry-00658.log</code> | 5544 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-ndisc-ra |
| <code>runtime/entry-00659.log</code> | 14627 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-ndisc-rs |
| <code>runtime/entry-00660.log</code> | 107 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-net-naming-scheme |
| <code>runtime/entry-00661.log</code> | 1409 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-netlink |
| <code>runtime/entry-00662.log</code> | 1355 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-network |
| <code>runtime/entry-00663.log</code> | 4314 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-network-generator |
| <code>runtime/entry-00664.log</code> | 111720 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-network-generator-conversion.sh |
| <code>runtime/entry-00665.log</code> | 30192 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-network-tables |
| <code>runtime/entry-00666.log</code> | 216 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-networkd-address |
| <code>runtime/entry-00667.log</code> | 11567 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-networkd-conf |
| <code>runtime/entry-00668.log</code> | 194 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-networkd-util |
| <code>runtime/entry-00669.log</code> | 445 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-notify-recv |
| <code>runtime/entry-00670.log</code> | 2612 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-nspawn-tables |
| <code>runtime/entry-00671.log</code> | 404 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-nsresource |
| <code>runtime/entry-00672.log</code> | 105697 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-nss-hosts |
| <code>runtime/entry-00673.log</code> | 4408 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-nss-users |
| <code>runtime/entry-00674.log</code> | 313 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-nulstr-util |
| <code>runtime/entry-00675.log</code> | 79 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-oci-util |
| <code>runtime/entry-00676.log</code> | 279 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-offline-passwd |
| <code>runtime/entry-00677.log</code> | 4273 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-oomd-util |
| <code>runtime/entry-00678.log</code> | 58 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-open-file |
| <code>runtime/entry-00679.log</code> | 8671 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-options |
| <code>runtime/entry-00680.log</code> | 155 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-ordered-set |
| <code>runtime/entry-00681.log</code> | 769 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-os-util |
| <code>runtime/entry-00682.log</code> | 11196 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-osc-context |
| <code>runtime/entry-00683.log</code> | 1798 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-parse-argument |
| <code>runtime/entry-00684.log</code> | 2246 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-parse-helpers |
| <code>runtime/entry-00685.log</code> | 630 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-parse-util |
| <code>runtime/entry-00686.log</code> | 6367 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-path |
| <code>runtime/entry-00687.log</code> | 3457 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-path-lookup |
| <code>runtime/entry-00688.log</code> | 44435 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-path-util |
| <code>runtime/entry-00689.log</code> | 2047 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-pe-binary |
| <code>runtime/entry-00690.log</code> | 380650 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-percent-util |
| <code>runtime/entry-00691.log</code> | 412 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-pidfd-util |
| <code>runtime/entry-00692.log</code> | 1059 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-pidref |
| <code>runtime/entry-00693.log</code> | 33 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-pkcs7-util |
| <code>runtime/entry-00694.log</code> | 33 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-plymouth-util |
| <code>runtime/entry-00695.log</code> | 5074 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-pressure |
| <code>runtime/entry-00696.log</code> | 433 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-pretty-print |
| <code>runtime/entry-00697.log</code> | 7474 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-printf |
| <code>runtime/entry-00698.log</code> | 38 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-prioq |
| <code>runtime/entry-00699.log</code> | 1220 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-proc-cmdline |
| <code>runtime/entry-00700.log</code> | 4506 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-process-util |
| <code>runtime/entry-00701.log</code> | 415 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-procfs-util |
| <code>runtime/entry-00702.log</code> | 48 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-progress-bar |
| <code>runtime/entry-00703.log</code> | 29 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-psi-util |
| <code>runtime/entry-00704.log</code> | 10248 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-qmp-client |
| <code>runtime/entry-00705.log</code> | 284 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-qmp-client-qemu |
| <code>runtime/entry-00706.log</code> | 62 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-qrcode-util |
| <code>runtime/entry-00707.log</code> | 23912 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-random-util |
| <code>runtime/entry-00708.log</code> | 60 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-ratelimit |
| <code>runtime/entry-00709.log</code> | 144 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-raw-clone |
| <code>runtime/entry-00710.log</code> | 93 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-recovery-key |
| <code>runtime/entry-00711.log</code> | 124 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-recurse-dir |
| <code>runtime/entry-00712.log</code> | 125 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-replace-var |
| <code>runtime/entry-00713.log</code> | 137 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-reread-partition-table |
| <code>runtime/entry-00714.log</code> | 241 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-resolve |
| <code>runtime/entry-00715.log</code> | 13763 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-resolve-tables |
| <code>runtime/entry-00716.log</code> | 581 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-resolved-etc-hosts |
| <code>runtime/entry-00717.log</code> | 1087 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-resolved-link |
| <code>runtime/entry-00718.log</code> | 40 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-resolved-manager |
| <code>runtime/entry-00719.log</code> | 16204 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-resolved-packet |
| <code>runtime/entry-00720.log</code> | 826 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-resolved-stream |
| <code>runtime/entry-00721.log</code> | 345 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-rlimit-util |
| <code>runtime/entry-00722.log</code> | 182 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-rm-rf |
| <code>runtime/entry-00723.log</code> | 716 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-sbat |
| <code>runtime/entry-00724.log</code> | 408 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-sched-prio |
| <code>runtime/entry-00725.log</code> | 92483 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-sd-device |
| <code>runtime/entry-00726.log</code> | 62 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-sd-device-monitor |
| <code>runtime/entry-00727.log</code> | 69 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-sd-device-thread |
| <code>runtime/entry-00728.log</code> | 5725 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-sd-hwdb |
| <code>runtime/entry-00729.log</code> | 332 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-sd-login |
| <code>runtime/entry-00730.log</code> | 18367 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-sd-path |
| <code>runtime/entry-00731.log</code> | 59783 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-seccomp |
| <code>runtime/entry-00732.log</code> | 1334 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-secure-bits |
| <code>runtime/entry-00733.log</code> | 697 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-selinux |
| <code>runtime/entry-00734.log</code> | 9194 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-serialize |
| <code>runtime/entry-00735.log</code> | 703 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-set |
| <code>runtime/entry-00736.log</code> | 89 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-set-disable-mempool |
| <code>runtime/entry-00737.log</code> | 16 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-sha1 |
| <code>runtime/entry-00738.log</code> | 18 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-sha256 |
| <code>runtime/entry-00739.log</code> | 0 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-sigbus |
| <code>runtime/entry-00740.log</code> | 256 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-signal-util |
| <code>runtime/entry-00741.log</code> | 45 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-siphash24 |
| <code>runtime/entry-00742.log</code> | 1997 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-sizeof |
| <code>runtime/entry-00743.log</code> | 1581 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-sleep-config |
| <code>runtime/entry-00744.log</code> | 4932 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-socket-netlink |
| <code>runtime/entry-00745.log</code> | 2213 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-socket-util |
| <code>runtime/entry-00746.log</code> | 867 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-specifier |
| <code>runtime/entry-00747.log</code> | 1009 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-stat-util |
| <code>runtime/entry-00748.log</code> | 27 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-static-destruct |
| <code>runtime/entry-00749.log</code> | 21 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-stdio |
| <code>runtime/entry-00750.log</code> | 18 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-strbuf |
| <code>runtime/entry-00751.log</code> | 11497 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-string-util |
| <code>runtime/entry-00752.log</code> | 186 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-strip-tab-ansi |
| <code>runtime/entry-00753.log</code> | 2177 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-strv |
| <code>runtime/entry-00754.log</code> | 133 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-strxcpyx |
| <code>runtime/entry-00755.log</code> | 668 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-sysctl-util |
| <code>runtime/entry-00756.log</code> | 32 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-sysupdate-util |
| <code>runtime/entry-00757.log</code> | 41596 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-sysusers.sh |
| <code>runtime/entry-00758.log</code> | 101454 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-tables |
| <code>runtime/entry-00759.log</code> | 41 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-taint |
| <code>runtime/entry-00760.log</code> | 20853 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-terminal-util |
| <code>runtime/entry-00761.log</code> | 5589 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-tests |
| <code>runtime/entry-00762.log</code> | 1405 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-time-util |
| <code>runtime/entry-00763.log</code> | 1068 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-timesync |
| <code>runtime/entry-00764.log</code> | 39 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-tlv-util |
| <code>runtime/entry-00765.log</code> | 22408 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-tmpfile-util |
| <code>runtime/entry-00766.log</code> | 167 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-tpm2 |
| <code>runtime/entry-00767.log</code> | 35 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-udev-builtin |
| <code>runtime/entry-00768.log</code> | 69 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-udev-device-thread |
| <code>runtime/entry-00769.log</code> | 1449 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-udev-format |
| <code>runtime/entry-00770.log</code> | 214 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-udev-manager |
| <code>runtime/entry-00771.log</code> | 33 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-udev-node |
| <code>runtime/entry-00772.log</code> | 1884 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-udev-rules |
| <code>runtime/entry-00773.log</code> | 20962 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-udev-spawn |
| <code>runtime/entry-00774.log</code> | 89 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-udev-util |
| <code>runtime/entry-00775.log</code> | 25 | Command output: python3 /usr/lib/systemd/tests/unit-tests/test-udev.py; exit 77; step entry-00775 |
| <code>runtime/entry-00776.log</code> | 733 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-uid-classification |
| <code>runtime/entry-00777.log</code> | 216 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-uid-range |
| <code>runtime/entry-00778.log</code> | 0 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-umask-util |
| <code>runtime/entry-00779.log</code> | 1945 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-umount |
| <code>runtime/entry-00780.log</code> | 42 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-unaligned |
| <code>runtime/entry-00781.log</code> | 158635 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-unit-file |
| <code>runtime/entry-00782.log</code> | 4622 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-unit-name |
| <code>runtime/entry-00783.log</code> | 3177 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-unit-serialize |
| <code>runtime/entry-00784.log</code> | 52 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-user-record |
| <code>runtime/entry-00785.log</code> | 215 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-user-record-nss |
| <code>runtime/entry-00786.log</code> | 1783 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-user-util |
| <code>runtime/entry-00787.log</code> | 531 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-utf8 |
| <code>runtime/entry-00788.log</code> | 25 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-utmp |
| <code>runtime/entry-00789.log</code> | 265857 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-varlink |
| <code>runtime/entry-00790.log</code> | 1006287 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-varlink-idl |
| <code>runtime/entry-00791.log</code> | 1942 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-varlink-idl-job |
| <code>runtime/entry-00792.log</code> | 1256 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-varlink-idl-login |
| <code>runtime/entry-00793.log</code> | 487 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-varlink-idl-machine |
| <code>runtime/entry-00794.log</code> | 3343 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-varlink-idl-manager |
| <code>runtime/entry-00795.log</code> | 19902 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-varlink-idl-unit |
| <code>runtime/entry-00796.log</code> | 2039 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-verbs |
| <code>runtime/entry-00797.log</code> | 129 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-verify |
| <code>runtime/entry-00798.log</code> | 31 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-vmspawn-mount |
| <code>runtime/entry-00799.log</code> | 1359 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-vmspawn-qemu-config |
| <code>runtime/entry-00800.log</code> | 57 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-vmspawn-util |
| <code>runtime/entry-00801.log</code> | 7761 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-vpick |
| <code>runtime/entry-00802.log</code> | 1676 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-watch-pid |
| <code>runtime/entry-00803.log</code> | 38 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-web-util |
| <code>runtime/entry-00804.log</code> | 107 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-xattr-util |
| <code>runtime/entry-00805.log</code> | 955 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-xdg-autostart |
| <code>runtime/entry-00806.log</code> | 0 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-xml |
| <code>runtime/entry-00807.log</code> | 122 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/unsafe/test-console-stdio |
| <code>runtime/entry-00808.log</code> | 0 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/unsafe/test-ipcrm |
| <code>runtime/entry-00809.log</code> | 467 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/unsafe/test-watchdog |
| <code>runtime/fixture-journal-generator.log</code> | 52704 | Command output: /usr/lib/systemd/tests/unit-tests/test-journal keep; exit 0; step fixture-journal-generator |
| <code>runtime/fixture-journal-verify-000.log</code> | 43 | Command output: journalctl --file=/var/tmp/journal-2iEDMO/test.journal --verify; exit 0; step fixture-journal-verify-000 |
| <code>runtime/harness.py</code> | 55352 | Performs this profile’s installation, file checks, smoke commands and installed-test execution. |
| <code>runtime/hostname-wordlist/1</code> | 58 | Private fixture/configuration used by the recorded test scenario |
| <code>runtime/install.log</code> | 16488 | Command output: dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/systemd-262.2-2.1.nor.it20261201on.riscv64.rpm /bundle/rpms/systemd-libs-262.2-2.1. … (full arguments below); exit 0; step install |
| <code>runtime/installed-nevra.log</code> | 445 | Command output: rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}<br>' systemd systemd-libs systemd-networkd systemd-pam systemd-resolved systemd-rpm-macros systemd-shared systemd-sysusers systemd-udev; exit 0; step installed-nevra |
| <code>runtime/installed-rpms.log</code> | 4396 | Command output: rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}<br>'; exit 0; step installed-rpms |
| <code>runtime/installed-test-inventory-final.json</code> | 1598265 | Complete installed-test files, roles, hashes and entry mapping |
| <code>runtime/installed-test-inventory.json</code> | 1283810 | Complete installed-test files, roles, hashes and entry mapping |
| <code>runtime/inventory-owners-000.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/integration-tests/README.md /usr/lib/systemd/tests/integration-tests/TEST-01-BASIC/meson.build /usr/lib/systemd/tests/integration-tests/TEST-02-UNITTESTS/meson.build /usr/lib/systemd/ … (full arguments below); exit 0; step inventory-owners-000 |
| <code>runtime/inventory-owners-001.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-retry-fail.service /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TES … (full arguments below); exit 0; step inventory-owners-001 |
| <code>runtime/inventory-owners-002.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/integration-tests/TEST-80-NOTIFYACCESS/TEST-80-NOTIFYACCESS.units/notify-reload-well-behaved.service /usr/lib/systemd/tests/integration-tests/TEST-80-NOTIFYACCESS/TEST-80-NOTIFYACCESS … (full arguments below); exit 0; step inventory-owners-002 |
| <code>runtime/inventory-owners-003.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/mkosi/mkosi.extra/usr/lib/systemd/system/systemd-pcrfs@.service.d/exit-on-failure.conf /usr/lib/systemd/tests/mkosi/mkosi.extra/usr/lib/systemd/system/systemd-pcrphase-sysinit.service … (full arguments below); exit 0; step inventory-owners-003 |
| <code>runtime/inventory-owners-004.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/mkosi/mkosi.sync /usr/lib/systemd/tests/mkosi/mkosi.tools.conf/mkosi.conf /usr/lib/systemd/tests/mkosi/mkosi.tools.conf/mkosi.conf.d/arch.conf /usr/lib/systemd/tests/mkosi/mkosi.tools … (full arguments below); exit 0; step inventory-owners-004 |
| <code>runtime/inventory-owners-005.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-specifier-j-depends-wants.service /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-specifier-j-wants.servic … (full arguments below); exit 0; step inventory-owners-005 |
| <code>runtime/inventory-owners-006.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/test-engine/e.service /usr/lib/systemd/tests/testdata/test-engine/f.service /usr/lib/systemd/tests/testdata/test-engine/g.service /usr/lib/systemd/tests/testdata/test-engine/ … (full arguments below); exit 0; step inventory-owners-006 |
| <code>runtime/inventory-owners-007.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/test-execute/exec-privatetmp-disconnected-defaultdependencies-no.service /usr/lib/systemd/tests/testdata/test-execute/exec-privatetmp-disconnected-nodefaultdeps-nor-sandboxin … (full arguments below); exit 0; step inventory-owners-007 |
| <code>runtime/inventory-owners-008.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/test-fstab-generator/test-08-implicit-nfs.input /usr/lib/systemd/tests/testdata/test-fstab-generator/test-09-cifs.expected/initrd-usr-fs.target.requires/sysroot.mount /usr/li … (full arguments below); exit 0; step inventory-owners-008 |
| <code>runtime/inventory-owners-009.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/local-fs.target.requires/mnt-before.mount /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expec … (full arguments below); exit 0; step inventory-owners-009 |
| <code>runtime/inventory-owners-010.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/test-journals/no-rtc/system.journal.zst '/usr/lib/systemd/tests/testdata/test-journals/no-rtc/system@0005ebbfd42fc981-39a8842ec948769a.journal~.zst' '/usr/lib/systemd/tests/t … (full arguments below); exit 0; step inventory-owners-010 |
| <code>runtime/inventory-owners-011.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/test-network/conf/25-agent-client-peer.network /usr/lib/systemd/tests/testdata/test-network/conf/25-agent-client.network /usr/lib/systemd/tests/testdata/test-network/conf/25- … (full arguments below); exit 0; step inventory-owners-011 |
| <code>runtime/inventory-owners-012.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/test-network/conf/25-gateway-next-static.network /usr/lib/systemd/tests/testdata/test-network/conf/25-gateway-static.network /usr/lib/systemd/tests/testdata/test-network/conf … (full arguments below); exit 0; step inventory-owners-012 |
| <code>runtime/inventory-owners-013.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-gred.network /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-hhf.network /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-htb- … (full arguments below); exit 0; step inventory-owners-013 |
| <code>runtime/inventory-owners-014.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/test-network/conf/25-vxlan-independent.netdev /usr/lib/systemd/tests/testdata/test-network/conf/25-vxlan-ipv6.netdev /usr/lib/systemd/tests/testdata/test-network/conf/25-vxla … (full arguments below); exit 0; step inventory-owners-014 |
| <code>runtime/inventory-owners-015.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/test-resolve/sw1a1aa-sw1a2aa-sw1a2ab-sw1a2ac.find.me.uk.pkts /usr/lib/systemd/tests/testdata/test-resolve/teamits.com.pkts '/usr/lib/systemd/tests/testdata/test-resolve/vdwaa … (full arguments below); exit 0; step inventory-owners-015 |
| <code>runtime/inventory-owners-016.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.fss.sh /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.invocation.sh /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.journal-append.sh /usr/ … (full arguments below); exit 0; step inventory-owners-016 |
| <code>runtime/inventory-owners-017.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.IMPORT.sh /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.SYSTEMD_ALIAS.sh /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.SYSTEMD_WANTS-escape.sh /u … (full arguments below); exit 0; step inventory-owners-017 |
| <code>runtime/inventory-owners-018.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/units/TEST-30-ONCLOCKCHANGE.service /usr/lib/systemd/tests/testdata/units/TEST-30-ONCLOCKCHANGE.sh /usr/lib/systemd/tests/testdata/units/TEST-31-DEVICE-ENUMERATION.service /u … (full arguments below); exit 0; step inventory-owners-018 |
| <code>runtime/inventory-owners-019.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.delta.sh /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.detect-virt.sh /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.escape.sh /usr … (full arguments below); exit 0; step inventory-owners-019 |
| <code>runtime/inventory-owners-020.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/units/TEST-90-RESTRICT-FSACCESS.config.sh /usr/lib/systemd/tests/testdata/units/TEST-90-RESTRICT-FSACCESS.dm-verity-keyring.sh /usr/lib/systemd/tests/testdata/units/TEST-90-R … (full arguments below); exit 0; step inventory-owners-020 |
| <code>runtime/inventory-owners-021.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/unit-tests/test-bus-watch-bind /usr/lib/systemd/tests/unit-tests/test-busctl-introspect /usr/lib/systemd/tests/unit-tests/test-calendarspec /usr/lib/systemd/tests/unit-tests/test-capa … (full arguments below); exit 0; step inventory-owners-021 |
| <code>runtime/inventory-owners-022.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/unit-tests/test-gpt /usr/lib/systemd/tests/unit-tests/test-group-record-nss /usr/lib/systemd/tests/unit-tests/test-gunicode /usr/lib/systemd/tests/unit-tests/test-hash-funcs /usr/lib/ … (full arguments below); exit 0; step inventory-owners-022 |
| <code>runtime/inventory-owners-023.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/unit-tests/test-nss-hosts /usr/lib/systemd/tests/unit-tests/test-nss-users /usr/lib/systemd/tests/unit-tests/test-nulstr-util /usr/lib/systemd/tests/unit-tests/test-oci-util /usr/lib/ … (full arguments below); exit 0; step inventory-owners-023 |
| <code>runtime/inventory-owners-024.log</code> | 312 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/unit-tests/test-udev-rules /usr/lib/systemd/tests/unit-tests/test-udev-spawn /usr/lib/systemd/tests/unit-tests/test-udev-util /usr/lib/systemd/tests/unit-tests/test-udev.py /usr/lib/s … (full arguments below); exit 0; step inventory-owners-024 |
| <code>runtime/inventory-rpm-integrity.log</code> | 264 | Command output: rpm -V systemd systemd-libs systemd-networkd systemd-pam systemd-resolved systemd-rpm-macros systemd-shared systemd-sysusers systemd-udev; exit 3; step inventory-rpm-integrity |
| <code>runtime/owners-000.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/integration-tests/README.md /usr/lib/systemd/tests/integration-tests/TEST-01-BASIC/meson.build /usr/lib/systemd/tests/integration-tests/TEST-02-UNITTESTS/meson.build /usr/lib/systemd/ … (full arguments below); exit 0; step owners-000 |
| <code>runtime/owners-001.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-retry-fail.service /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TES … (full arguments below); exit 0; step owners-001 |
| <code>runtime/owners-002.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/integration-tests/TEST-80-NOTIFYACCESS/TEST-80-NOTIFYACCESS.units/notify-reload-well-behaved.service /usr/lib/systemd/tests/integration-tests/TEST-80-NOTIFYACCESS/TEST-80-NOTIFYACCESS … (full arguments below); exit 0; step owners-002 |
| <code>runtime/owners-003.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/mkosi/mkosi.extra/usr/lib/systemd/system/systemd-pcrfs@.service.d/exit-on-failure.conf /usr/lib/systemd/tests/mkosi/mkosi.extra/usr/lib/systemd/system/systemd-pcrphase-sysinit.service … (full arguments below); exit 0; step owners-003 |
| <code>runtime/owners-004.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/mkosi/mkosi.sync /usr/lib/systemd/tests/mkosi/mkosi.tools.conf/mkosi.conf /usr/lib/systemd/tests/mkosi/mkosi.tools.conf/mkosi.conf.d/arch.conf /usr/lib/systemd/tests/mkosi/mkosi.tools … (full arguments below); exit 0; step owners-004 |
| <code>runtime/owners-005.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-specifier-j-depends-wants.service /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-specifier-j-wants.servic … (full arguments below); exit 0; step owners-005 |
| <code>runtime/owners-006.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/test-engine/e.service /usr/lib/systemd/tests/testdata/test-engine/f.service /usr/lib/systemd/tests/testdata/test-engine/g.service /usr/lib/systemd/tests/testdata/test-engine/ … (full arguments below); exit 0; step owners-006 |
| <code>runtime/owners-007.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/test-execute/exec-privatetmp-disconnected-defaultdependencies-no.service /usr/lib/systemd/tests/testdata/test-execute/exec-privatetmp-disconnected-nodefaultdeps-nor-sandboxin … (full arguments below); exit 0; step owners-007 |
| <code>runtime/owners-008.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/test-fstab-generator/test-08-implicit-nfs.input /usr/lib/systemd/tests/testdata/test-fstab-generator/test-09-cifs.expected/initrd-usr-fs.target.requires/sysroot.mount /usr/li … (full arguments below); exit 0; step owners-008 |
| <code>runtime/owners-009.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/local-fs.target.requires/mnt-before.mount /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expec … (full arguments below); exit 0; step owners-009 |
| <code>runtime/owners-010.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/test-journals/no-rtc/system.journal.zst '/usr/lib/systemd/tests/testdata/test-journals/no-rtc/system@0005ebbfd42fc981-39a8842ec948769a.journal~.zst' '/usr/lib/systemd/tests/t … (full arguments below); exit 0; step owners-010 |
| <code>runtime/owners-011.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/test-network/conf/25-agent-client-peer.network /usr/lib/systemd/tests/testdata/test-network/conf/25-agent-client.network /usr/lib/systemd/tests/testdata/test-network/conf/25- … (full arguments below); exit 0; step owners-011 |
| <code>runtime/owners-012.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/test-network/conf/25-gateway-next-static.network /usr/lib/systemd/tests/testdata/test-network/conf/25-gateway-static.network /usr/lib/systemd/tests/testdata/test-network/conf … (full arguments below); exit 0; step owners-012 |
| <code>runtime/owners-013.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-gred.network /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-hhf.network /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-htb- … (full arguments below); exit 0; step owners-013 |
| <code>runtime/owners-014.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/test-network/conf/25-vxlan-independent.netdev /usr/lib/systemd/tests/testdata/test-network/conf/25-vxlan-ipv6.netdev /usr/lib/systemd/tests/testdata/test-network/conf/25-vxla … (full arguments below); exit 0; step owners-014 |
| <code>runtime/owners-015.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/test-resolve/sw1a1aa-sw1a2aa-sw1a2ab-sw1a2ac.find.me.uk.pkts /usr/lib/systemd/tests/testdata/test-resolve/teamits.com.pkts '/usr/lib/systemd/tests/testdata/test-resolve/vdwaa … (full arguments below); exit 0; step owners-015 |
| <code>runtime/owners-016.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.fss.sh /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.invocation.sh /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.journal-append.sh /usr/ … (full arguments below); exit 0; step owners-016 |
| <code>runtime/owners-017.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.IMPORT.sh /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.SYSTEMD_ALIAS.sh /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.SYSTEMD_WANTS-escape.sh /u … (full arguments below); exit 0; step owners-017 |
| <code>runtime/owners-018.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/units/TEST-30-ONCLOCKCHANGE.service /usr/lib/systemd/tests/testdata/units/TEST-30-ONCLOCKCHANGE.sh /usr/lib/systemd/tests/testdata/units/TEST-31-DEVICE-ENUMERATION.service /u … (full arguments below); exit 0; step owners-018 |
| <code>runtime/owners-019.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.delta.sh /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.detect-virt.sh /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.escape.sh /usr … (full arguments below); exit 0; step owners-019 |
| <code>runtime/owners-020.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/units/TEST-90-RESTRICT-FSACCESS.config.sh /usr/lib/systemd/tests/testdata/units/TEST-90-RESTRICT-FSACCESS.dm-verity-keyring.sh /usr/lib/systemd/tests/testdata/units/TEST-90-R … (full arguments below); exit 0; step owners-020 |
| <code>runtime/owners-021.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/unit-tests/test-bus-watch-bind /usr/lib/systemd/tests/unit-tests/test-busctl-introspect /usr/lib/systemd/tests/unit-tests/test-calendarspec /usr/lib/systemd/tests/unit-tests/test-capa … (full arguments below); exit 0; step owners-021 |
| <code>runtime/owners-022.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/unit-tests/test-gpt /usr/lib/systemd/tests/unit-tests/test-group-record-nss /usr/lib/systemd/tests/unit-tests/test-gunicode /usr/lib/systemd/tests/unit-tests/test-hash-funcs /usr/lib/ … (full arguments below); exit 0; step owners-022 |
| <code>runtime/owners-023.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/unit-tests/test-nss-hosts /usr/lib/systemd/tests/unit-tests/test-nss-users /usr/lib/systemd/tests/unit-tests/test-nulstr-util /usr/lib/systemd/tests/unit-tests/test-oci-util /usr/lib/ … (full arguments below); exit 0; step owners-023 |
| <code>runtime/owners-024.log</code> | 312 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/unit-tests/test-udev-rules /usr/lib/systemd/tests/unit-tests/test-udev-spawn /usr/lib/systemd/tests/unit-tests/test-udev-util /usr/lib/systemd/tests/unit-tests/test-udev.py /usr/lib/s … (full arguments below); exit 0; step owners-024 |
| <code>runtime/private-session-bus.log</code> | 0 | Supporting private fixture/scenario output; final verdict uses the mapped test output above |
| <code>runtime/private-system-bus.log</code> | 6754 | Supporting private fixture/scenario output; final verdict uses the mapped test output above |
| <code>runtime/result.json</code> | 2936388 | Structured installation/test outcome, phase commands and file inventory |
| <code>runtime/rpm-verify.log</code> | 264 | Command output: rpm -V systemd systemd-libs systemd-networkd systemd-pam systemd-resolved systemd-rpm-macros systemd-shared systemd-sysusers systemd-udev; exit 3; step rpm-verify |
| <code>runtime/smoke-0.log</code> | 308 | Command output: /usr/bin/systemctl --version; exit 0; step smoke-0 |
| <code>runtime/smoke-1.log</code> | 308 | Command output: /usr/bin/systemd-analyze --version; exit 0; step smoke-1 |
| <code>runtime/test-prerequisites-nevra.log</code> | 352 | Command output: rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}<br>' dbus-tools diffutils cryptsetup-libs elfutils libarchive libpwquality libmicrohttpd kmod-libs libseccomp cpio kbd; exit 0; step test-prerequisites-nevra |
| <code>runtime/test-prerequisites/architecture.log</code> | 8 | Command output: rpm --eval '%{_arch}'; exit 0; step architecture |
| <code>runtime/test-prerequisites/base-harness.py</code> | 27841 | Shared RPM installation, ownership checks and process execution functions. |
| <code>runtime/test-prerequisites/baseline-rpms.log</code> | 2904 | Command output: rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}<br>'; exit 0; step baseline-rpms |
| <code>runtime/test-prerequisites/cleanup.log</code> | 52 | Container removal result |
| <code>runtime/test-prerequisites/command.json</code> | 1303 | Recorded container invocation, image, permissions and mounts. |
| <code>runtime/test-prerequisites/config.json</code> | 1022090 | Exact RPM names/hashes, expected test payload, dependencies and fixture settings. |
| <code>runtime/test-prerequisites/container-isolation.json</code> | 1079 | Image identity, permissions, mounts/isolation and final container state |
| <code>runtime/test-prerequisites/container.log</code> | 1356 | Supporting private fixture/scenario output; final verdict uses the mapped test output above |
| <code>runtime/test-prerequisites/dependency-check.log</code> | 0 | Command output: dnf check; exit 0; step dependency-check |
| <code>runtime/test-prerequisites/entry-00427.log</code> | 2744 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-acl-util |
| <code>runtime/test-prerequisites/entry-00775.log</code> | 42 | Output selected for final test result: /usr/lib/systemd/tests/unit-tests/test-udev.py |
| <code>runtime/test-prerequisites/fixture-journal-generator.log</code> | 52688 | Command output: /usr/lib/systemd/tests/unit-tests/test-journal keep; exit 0; step fixture-journal-generator |
| <code>runtime/test-prerequisites/fixture-journal-verify-000.log</code> | 227 | Command output: journalctl --file=/var/tmp/journal-213vAy/test.journal --verify; exit 1; step fixture-journal-verify-000 |
| <code>runtime/test-prerequisites/fixture-journal-verify-001.log</code> | 227 | Command output: journalctl --file=/var/tmp/journal-21K19A/test.journal --verify; exit 1; step fixture-journal-verify-001 |
| <code>runtime/test-prerequisites/fixture-journal-verify-002.log</code> | 43 | Command output: journalctl --file=/var/tmp/journal-2d8533/test.journal --verify; exit 0; step fixture-journal-verify-002 |
| <code>runtime/test-prerequisites/harness.py</code> | 55910 | Performs this profile’s installation, file checks, smoke commands and installed-test execution. |
| <code>runtime/test-prerequisites/hostname-wordlist/1</code> | 58 | Private fixture/configuration used by the recorded test scenario |
| <code>runtime/test-prerequisites/install.log</code> | 18423 | Command output: dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/systemd-262.2-2.1.nor.it20261201on.riscv64.rpm /bundle/rpms/systemd-libs-262.2-2.1. … (full arguments below); exit 0; step install |
| <code>runtime/test-prerequisites/installed-nevra.log</code> | 445 | Command output: rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}<br>' systemd systemd-libs systemd-networkd systemd-pam systemd-resolved systemd-rpm-macros systemd-shared systemd-sysusers systemd-udev; exit 0; step installed-nevra |
| <code>runtime/test-prerequisites/installed-rpms.log</code> | 4622 | Command output: rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}<br>'; exit 0; step installed-rpms |
| <code>runtime/test-prerequisites/installed-test-inventory.json</code> | 1283810 | Complete installed-test files, roles, hashes and entry mapping |
| <code>runtime/test-prerequisites/inventory-owners-000.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/integration-tests/README.md /usr/lib/systemd/tests/integration-tests/TEST-01-BASIC/meson.build /usr/lib/systemd/tests/integration-tests/TEST-02-UNITTESTS/meson.build /usr/lib/systemd/ … (full arguments below); exit 0; step inventory-owners-000 |
| <code>runtime/test-prerequisites/inventory-owners-001.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-retry-fail.service /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TES … (full arguments below); exit 0; step inventory-owners-001 |
| <code>runtime/test-prerequisites/inventory-owners-002.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/integration-tests/TEST-80-NOTIFYACCESS/TEST-80-NOTIFYACCESS.units/notify-reload-well-behaved.service /usr/lib/systemd/tests/integration-tests/TEST-80-NOTIFYACCESS/TEST-80-NOTIFYACCESS … (full arguments below); exit 0; step inventory-owners-002 |
| <code>runtime/test-prerequisites/inventory-owners-003.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/mkosi/mkosi.extra/usr/lib/systemd/system/systemd-pcrfs@.service.d/exit-on-failure.conf /usr/lib/systemd/tests/mkosi/mkosi.extra/usr/lib/systemd/system/systemd-pcrphase-sysinit.service … (full arguments below); exit 0; step inventory-owners-003 |
| <code>runtime/test-prerequisites/inventory-owners-004.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/mkosi/mkosi.sync /usr/lib/systemd/tests/mkosi/mkosi.tools.conf/mkosi.conf /usr/lib/systemd/tests/mkosi/mkosi.tools.conf/mkosi.conf.d/arch.conf /usr/lib/systemd/tests/mkosi/mkosi.tools … (full arguments below); exit 0; step inventory-owners-004 |
| <code>runtime/test-prerequisites/inventory-owners-005.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-specifier-j-depends-wants.service /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-specifier-j-wants.servic … (full arguments below); exit 0; step inventory-owners-005 |
| <code>runtime/test-prerequisites/inventory-owners-006.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/test-engine/e.service /usr/lib/systemd/tests/testdata/test-engine/f.service /usr/lib/systemd/tests/testdata/test-engine/g.service /usr/lib/systemd/tests/testdata/test-engine/ … (full arguments below); exit 0; step inventory-owners-006 |
| <code>runtime/test-prerequisites/inventory-owners-007.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/test-execute/exec-privatetmp-disconnected-defaultdependencies-no.service /usr/lib/systemd/tests/testdata/test-execute/exec-privatetmp-disconnected-nodefaultdeps-nor-sandboxin … (full arguments below); exit 0; step inventory-owners-007 |
| <code>runtime/test-prerequisites/inventory-owners-008.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/test-fstab-generator/test-08-implicit-nfs.input /usr/lib/systemd/tests/testdata/test-fstab-generator/test-09-cifs.expected/initrd-usr-fs.target.requires/sysroot.mount /usr/li … (full arguments below); exit 0; step inventory-owners-008 |
| <code>runtime/test-prerequisites/inventory-owners-009.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/local-fs.target.requires/mnt-before.mount /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expec … (full arguments below); exit 0; step inventory-owners-009 |
| <code>runtime/test-prerequisites/inventory-owners-010.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/test-journals/no-rtc/system.journal.zst '/usr/lib/systemd/tests/testdata/test-journals/no-rtc/system@0005ebbfd42fc981-39a8842ec948769a.journal~.zst' '/usr/lib/systemd/tests/t … (full arguments below); exit 0; step inventory-owners-010 |
| <code>runtime/test-prerequisites/inventory-owners-011.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/test-network/conf/25-agent-client-peer.network /usr/lib/systemd/tests/testdata/test-network/conf/25-agent-client.network /usr/lib/systemd/tests/testdata/test-network/conf/25- … (full arguments below); exit 0; step inventory-owners-011 |
| <code>runtime/test-prerequisites/inventory-owners-012.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/test-network/conf/25-gateway-next-static.network /usr/lib/systemd/tests/testdata/test-network/conf/25-gateway-static.network /usr/lib/systemd/tests/testdata/test-network/conf … (full arguments below); exit 0; step inventory-owners-012 |
| <code>runtime/test-prerequisites/inventory-owners-013.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-gred.network /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-hhf.network /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-htb- … (full arguments below); exit 0; step inventory-owners-013 |
| <code>runtime/test-prerequisites/inventory-owners-014.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/test-network/conf/25-vxlan-independent.netdev /usr/lib/systemd/tests/testdata/test-network/conf/25-vxlan-ipv6.netdev /usr/lib/systemd/tests/testdata/test-network/conf/25-vxla … (full arguments below); exit 0; step inventory-owners-014 |
| <code>runtime/test-prerequisites/inventory-owners-015.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/test-resolve/sw1a1aa-sw1a2aa-sw1a2ab-sw1a2ac.find.me.uk.pkts /usr/lib/systemd/tests/testdata/test-resolve/teamits.com.pkts '/usr/lib/systemd/tests/testdata/test-resolve/vdwaa … (full arguments below); exit 0; step inventory-owners-015 |
| <code>runtime/test-prerequisites/inventory-owners-016.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.fss.sh /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.invocation.sh /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.journal-append.sh /usr/ … (full arguments below); exit 0; step inventory-owners-016 |
| <code>runtime/test-prerequisites/inventory-owners-017.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.IMPORT.sh /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.SYSTEMD_ALIAS.sh /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.SYSTEMD_WANTS-escape.sh /u … (full arguments below); exit 0; step inventory-owners-017 |
| <code>runtime/test-prerequisites/inventory-owners-018.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/units/TEST-30-ONCLOCKCHANGE.service /usr/lib/systemd/tests/testdata/units/TEST-30-ONCLOCKCHANGE.sh /usr/lib/systemd/tests/testdata/units/TEST-31-DEVICE-ENUMERATION.service /u … (full arguments below); exit 0; step inventory-owners-018 |
| <code>runtime/test-prerequisites/inventory-owners-019.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.delta.sh /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.detect-virt.sh /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.escape.sh /usr … (full arguments below); exit 0; step inventory-owners-019 |
| <code>runtime/test-prerequisites/inventory-owners-020.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/units/TEST-90-RESTRICT-FSACCESS.config.sh /usr/lib/systemd/tests/testdata/units/TEST-90-RESTRICT-FSACCESS.dm-verity-keyring.sh /usr/lib/systemd/tests/testdata/units/TEST-90-R … (full arguments below); exit 0; step inventory-owners-020 |
| <code>runtime/test-prerequisites/inventory-owners-021.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/unit-tests/test-bus-watch-bind /usr/lib/systemd/tests/unit-tests/test-busctl-introspect /usr/lib/systemd/tests/unit-tests/test-calendarspec /usr/lib/systemd/tests/unit-tests/test-capa … (full arguments below); exit 0; step inventory-owners-021 |
| <code>runtime/test-prerequisites/inventory-owners-022.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/unit-tests/test-gpt /usr/lib/systemd/tests/unit-tests/test-group-record-nss /usr/lib/systemd/tests/unit-tests/test-gunicode /usr/lib/systemd/tests/unit-tests/test-hash-funcs /usr/lib/ … (full arguments below); exit 0; step inventory-owners-022 |
| <code>runtime/test-prerequisites/inventory-owners-023.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/unit-tests/test-nss-hosts /usr/lib/systemd/tests/unit-tests/test-nss-users /usr/lib/systemd/tests/unit-tests/test-nulstr-util /usr/lib/systemd/tests/unit-tests/test-oci-util /usr/lib/ … (full arguments below); exit 0; step inventory-owners-023 |
| <code>runtime/test-prerequisites/inventory-owners-024.log</code> | 312 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/unit-tests/test-udev-rules /usr/lib/systemd/tests/unit-tests/test-udev-spawn /usr/lib/systemd/tests/unit-tests/test-udev-util /usr/lib/systemd/tests/unit-tests/test-udev.py /usr/lib/s … (full arguments below); exit 0; step inventory-owners-024 |
| <code>runtime/test-prerequisites/inventory-rpm-integrity.log</code> | 264 | Command output: rpm -V systemd systemd-libs systemd-networkd systemd-pam systemd-resolved systemd-rpm-macros systemd-shared systemd-sysusers systemd-udev; exit 3; step inventory-rpm-integrity |
| <code>runtime/test-prerequisites/owners-000.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/integration-tests/README.md /usr/lib/systemd/tests/integration-tests/TEST-01-BASIC/meson.build /usr/lib/systemd/tests/integration-tests/TEST-02-UNITTESTS/meson.build /usr/lib/systemd/ … (full arguments below); exit 0; step owners-000 |
| <code>runtime/test-prerequisites/owners-001.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-retry-fail.service /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TES … (full arguments below); exit 0; step owners-001 |
| <code>runtime/test-prerequisites/owners-002.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/integration-tests/TEST-80-NOTIFYACCESS/TEST-80-NOTIFYACCESS.units/notify-reload-well-behaved.service /usr/lib/systemd/tests/integration-tests/TEST-80-NOTIFYACCESS/TEST-80-NOTIFYACCESS … (full arguments below); exit 0; step owners-002 |
| <code>runtime/test-prerequisites/owners-003.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/mkosi/mkosi.extra/usr/lib/systemd/system/systemd-pcrfs@.service.d/exit-on-failure.conf /usr/lib/systemd/tests/mkosi/mkosi.extra/usr/lib/systemd/system/systemd-pcrphase-sysinit.service … (full arguments below); exit 0; step owners-003 |
| <code>runtime/test-prerequisites/owners-004.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/mkosi/mkosi.sync /usr/lib/systemd/tests/mkosi/mkosi.tools.conf/mkosi.conf /usr/lib/systemd/tests/mkosi/mkosi.tools.conf/mkosi.conf.d/arch.conf /usr/lib/systemd/tests/mkosi/mkosi.tools … (full arguments below); exit 0; step owners-004 |
| <code>runtime/test-prerequisites/owners-005.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-specifier-j-depends-wants.service /usr/lib/systemd/tests/testdata/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-specifier-j-wants.servic … (full arguments below); exit 0; step owners-005 |
| <code>runtime/test-prerequisites/owners-006.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/test-engine/e.service /usr/lib/systemd/tests/testdata/test-engine/f.service /usr/lib/systemd/tests/testdata/test-engine/g.service /usr/lib/systemd/tests/testdata/test-engine/ … (full arguments below); exit 0; step owners-006 |
| <code>runtime/test-prerequisites/owners-007.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/test-execute/exec-privatetmp-disconnected-defaultdependencies-no.service /usr/lib/systemd/tests/testdata/test-execute/exec-privatetmp-disconnected-nodefaultdeps-nor-sandboxin … (full arguments below); exit 0; step owners-007 |
| <code>runtime/test-prerequisites/owners-008.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/test-fstab-generator/test-08-implicit-nfs.input /usr/lib/systemd/tests/testdata/test-fstab-generator/test-09-cifs.expected/initrd-usr-fs.target.requires/sysroot.mount /usr/li … (full arguments below); exit 0; step owners-008 |
| <code>runtime/test-prerequisites/owners-009.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expected/local-fs.target.requires/mnt-before.mount /usr/lib/systemd/tests/testdata/test-fstab-generator/test-18-options.fstab.expec … (full arguments below); exit 0; step owners-009 |
| <code>runtime/test-prerequisites/owners-010.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/test-journals/no-rtc/system.journal.zst '/usr/lib/systemd/tests/testdata/test-journals/no-rtc/system@0005ebbfd42fc981-39a8842ec948769a.journal~.zst' '/usr/lib/systemd/tests/t … (full arguments below); exit 0; step owners-010 |
| <code>runtime/test-prerequisites/owners-011.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/test-network/conf/25-agent-client-peer.network /usr/lib/systemd/tests/testdata/test-network/conf/25-agent-client.network /usr/lib/systemd/tests/testdata/test-network/conf/25- … (full arguments below); exit 0; step owners-011 |
| <code>runtime/test-prerequisites/owners-012.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/test-network/conf/25-gateway-next-static.network /usr/lib/systemd/tests/testdata/test-network/conf/25-gateway-static.network /usr/lib/systemd/tests/testdata/test-network/conf … (full arguments below); exit 0; step owners-012 |
| <code>runtime/test-prerequisites/owners-013.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-gred.network /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-hhf.network /usr/lib/systemd/tests/testdata/test-network/conf/25-qdisc-htb- … (full arguments below); exit 0; step owners-013 |
| <code>runtime/test-prerequisites/owners-014.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/test-network/conf/25-vxlan-independent.netdev /usr/lib/systemd/tests/testdata/test-network/conf/25-vxlan-ipv6.netdev /usr/lib/systemd/tests/testdata/test-network/conf/25-vxla … (full arguments below); exit 0; step owners-014 |
| <code>runtime/test-prerequisites/owners-015.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/test-resolve/sw1a1aa-sw1a2aa-sw1a2ab-sw1a2ac.find.me.uk.pkts /usr/lib/systemd/tests/testdata/test-resolve/teamits.com.pkts '/usr/lib/systemd/tests/testdata/test-resolve/vdwaa … (full arguments below); exit 0; step owners-015 |
| <code>runtime/test-prerequisites/owners-016.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.fss.sh /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.invocation.sh /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.journal-append.sh /usr/ … (full arguments below); exit 0; step owners-016 |
| <code>runtime/test-prerequisites/owners-017.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.IMPORT.sh /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.SYSTEMD_ALIAS.sh /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.SYSTEMD_WANTS-escape.sh /u … (full arguments below); exit 0; step owners-017 |
| <code>runtime/test-prerequisites/owners-018.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/units/TEST-30-ONCLOCKCHANGE.service /usr/lib/systemd/tests/testdata/units/TEST-30-ONCLOCKCHANGE.sh /usr/lib/systemd/tests/testdata/units/TEST-31-DEVICE-ENUMERATION.service /u … (full arguments below); exit 0; step owners-018 |
| <code>runtime/test-prerequisites/owners-019.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.delta.sh /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.detect-virt.sh /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.escape.sh /usr … (full arguments below); exit 0; step owners-019 |
| <code>runtime/test-prerequisites/owners-020.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/testdata/units/TEST-90-RESTRICT-FSACCESS.config.sh /usr/lib/systemd/tests/testdata/units/TEST-90-RESTRICT-FSACCESS.dm-verity-keyring.sh /usr/lib/systemd/tests/testdata/units/TEST-90-R … (full arguments below); exit 0; step owners-020 |
| <code>runtime/test-prerequisites/owners-021.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/unit-tests/test-bus-watch-bind /usr/lib/systemd/tests/unit-tests/test-busctl-introspect /usr/lib/systemd/tests/unit-tests/test-calendarspec /usr/lib/systemd/tests/unit-tests/test-capa … (full arguments below); exit 0; step owners-021 |
| <code>runtime/test-prerequisites/owners-022.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/unit-tests/test-gpt /usr/lib/systemd/tests/unit-tests/test-group-record-nss /usr/lib/systemd/tests/unit-tests/test-gunicode /usr/lib/systemd/tests/unit-tests/test-hash-funcs /usr/lib/ … (full arguments below); exit 0; step owners-022 |
| <code>runtime/test-prerequisites/owners-023.log</code> | 800 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/unit-tests/test-nss-hosts /usr/lib/systemd/tests/unit-tests/test-nss-users /usr/lib/systemd/tests/unit-tests/test-nulstr-util /usr/lib/systemd/tests/unit-tests/test-oci-util /usr/lib/ … (full arguments below); exit 0; step owners-023 |
| <code>runtime/test-prerequisites/owners-024.log</code> | 312 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib/systemd/tests/unit-tests/test-udev-rules /usr/lib/systemd/tests/unit-tests/test-udev-spawn /usr/lib/systemd/tests/unit-tests/test-udev-util /usr/lib/systemd/tests/unit-tests/test-udev.py /usr/lib/s … (full arguments below); exit 0; step owners-024 |
| <code>runtime/test-prerequisites/private-session-bus.log</code> | 0 | Supporting private fixture/scenario output; final verdict uses the mapped test output above |
| <code>runtime/test-prerequisites/private-system-bus.log</code> | 0 | Supporting private fixture/scenario output; final verdict uses the mapped test output above |
| <code>runtime/test-prerequisites/request.json</code> | 255 | Selects the private fixture scenario and installed entries used by this execution. |
| <code>runtime/test-prerequisites/result.json</code> | 1276547 | Structured installation/test outcome, phase commands and file inventory |
| <code>runtime/test-prerequisites/rpm-verify.log</code> | 264 | Command output: rpm -V systemd systemd-libs systemd-networkd systemd-pam systemd-resolved systemd-rpm-macros systemd-shared systemd-sysusers systemd-udev; exit 3; step rpm-verify |
| <code>runtime/test-prerequisites/smoke-0.log</code> | 308 | Command output: /usr/bin/systemctl --version; exit 0; step smoke-0 |
| <code>runtime/test-prerequisites/smoke-1.log</code> | 308 | Command output: /usr/bin/systemd-analyze --version; exit 0; step smoke-1 |
| <code>runtime/test-prerequisites/test-prerequisites-nevra.log</code> | 420 | Command output: rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}<br>' dbus-tools diffutils cryptsetup-libs elfutils libarchive libpwquality libmicrohttpd kmod-libs libseccomp cpio kbd libcap-progs python-pytest; exit 0; step test-prerequisites-nevra |
