# systemd 262.2 · x86_64

[Package](README.md) · [Scripts and logs](appendix.md) · [OBS](https://build.openruyi.cn/package/show/home:berial:installed-tests-20261126/systemd)

Exercise installed system and service manager tests, including unit handling and device helpers.

> **Rebased candidate · OBS revision 7.** These results cover the local candidate `608192a683`. The PR still points to `5547d33a8b`. [Earlier report](https://github.com/berial23/openRuyi/blob/55c8171fdb8f3a6b4a1a2d717c1652b0764bf41f/systemd/README.md)

Test environment · openRuyi Creek container on a Fedora 44 VMware VM. OBS RPMs with openRuyi Base dependencies.

| Tests | Build | Install | Conditional files | Smoke | Installed tests |
|---|---|---|---|---|---|
| [OFF](#x86_64-off) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/x86_64/x86_64/systemd/_log?nostream=1) | PASS | absent | PASS | No conditional tests |
| [ON](#x86_64-on) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/x86_64-tests-on/x86_64/systemd/_log?nostream=1) | PASS | present | PASS | 810 entries (370 passed, 2 failed, 21 skipped, 1 timed out, 416 limited) |

The journal append test timed out. UID shifting and host name setup failed. Integration tests require a booted system.

<a id="x86_64-off"></a>

## Tests OFF

Build-time checks · ok 1916, fail 0, skipped 36.

[Build log](evidence/x86_64-off-build.log.gz) · [Run archive](evidence/x86_64-off-run.tar.gz) · [install.log](evidence/x86_64-off-install.log.gz) · [container.log](evidence/x86_64-off-container.log.gz)


<details>
<summary>Installation, verification and smoke commands</summary>

**official-sources** · exit 0

```sh
dnf repolist
```

**install** · exit 0

```sh
dnf -y --repo=Base --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/systemd-262.2-3.1.nor.it20261201off.x86_64.rpm /bundle/rpms/systemd-libs-262.2-3.1.nor.it20261201off.x86_64.rpm /bundle/rpms/systemd-networkd-262.2-3.1.nor.it20261201off.x86_64.rpm /bundle/rpms/systemd-pam-262.2-3.1.nor.it20261201off.x86_64.rpm /bundle/rpms/systemd-resolved-262.2-3.1.nor.it20261201off.x86_64.rpm /bundle/rpms/systemd-rpm-macros-262.2-3.1.nor.it20261201off.noarch.rpm /bundle/rpms/systemd-shared-262.2-3.1.nor.it20261201off.x86_64.rpm /bundle/rpms/systemd-sysusers-262.2-3.1.nor.it20261201off.x86_64.rpm /bundle/rpms/systemd-udev-262.2-3.1.nor.it20261201off.x86_64.rpm dbus-tools diffutils cryptsetup-libs elfutils libarchive libpwquality libmicrohttpd kmod-libs libseccomp cpio kbd libcap-progs python-pytest
```

**installed-nevra** · exit 0

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' systemd systemd-libs systemd-networkd systemd-pam systemd-resolved systemd-rpm-macros systemd-shared systemd-sysusers systemd-udev
```

**dependency-check** · exit 0

```sh
dnf check
```

**smoke-0** · exit 0

```sh
/usr/bin/systemctl --version
```

**smoke-1** · exit 0

```sh
/usr/bin/systemd-analyze --version
```

</details>

<a id="x86_64-on"></a>

## Tests ON

Build-time checks · ok 1916, fail 0, skipped 36.

[Build log](evidence/x86_64-on-build.log.gz) · [Run archive](evidence/x86_64-on-run.tar.gz) · [install.log](evidence/x86_64-on-install.log.gz) · [container.log](evidence/x86_64-on-container.log.gz)

### Installed tests · ON

394 of 810 entries invoked. Only entry results were reported.

| Entry result | Entries | Commands, results and reasons |
|---|---:|---|
| BLOCKED | 416 | [1–85](x86_64-on-blocked-1.md) · [86–170](x86_64-on-blocked-2.md) · [171–255](x86_64-on-blocked-3.md) · [256–340](x86_64-on-blocked-4.md) · [341–416](x86_64-on-blocked-5.md) |
| FAIL | 2 | [1–2](x86_64-on-fail-1.md) |
| SKIP | 21 | [1–21](x86_64-on-skip-1.md) |
| TIMEOUT | 1 | [1–1](x86_64-on-timeout-1.md) |
| PASS | 370 | [1–85](x86_64-on-pass-1.md) · [86–170](x86_64-on-pass-2.md) · [171–255](x86_64-on-pass-3.md) · [256–340](x86_64-on-pass-4.md) · [341–370](x86_64-on-pass-5.md) |


<details>
<summary>Environment variables per invocation</summary>

E1

```json
{
  "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
  "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
  "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
  "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
}
```

E2

```json
{
  "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
  "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
  "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
  "SYSTEMD_LOG_LEVEL": "info",
  "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
}
```

</details>


<details>
<summary>Installation, verification and smoke commands</summary>

**official-sources** · exit 0

```sh
dnf repolist
```

**install** · exit 0

```sh
dnf -y --repo=Base --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/systemd-262.2-3.1.nor.it20261201on.x86_64.rpm /bundle/rpms/systemd-libs-262.2-3.1.nor.it20261201on.x86_64.rpm /bundle/rpms/systemd-networkd-262.2-3.1.nor.it20261201on.x86_64.rpm /bundle/rpms/systemd-pam-262.2-3.1.nor.it20261201on.x86_64.rpm /bundle/rpms/systemd-resolved-262.2-3.1.nor.it20261201on.x86_64.rpm /bundle/rpms/systemd-rpm-macros-262.2-3.1.nor.it20261201on.noarch.rpm /bundle/rpms/systemd-shared-262.2-3.1.nor.it20261201on.x86_64.rpm /bundle/rpms/systemd-sysusers-262.2-3.1.nor.it20261201on.x86_64.rpm /bundle/rpms/systemd-udev-262.2-3.1.nor.it20261201on.x86_64.rpm dbus-tools diffutils cryptsetup-libs elfutils libarchive libpwquality libmicrohttpd kmod-libs libseccomp cpio kbd libcap-progs python-pytest
```

**installed-nevra** · exit 0

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' systemd systemd-libs systemd-networkd systemd-pam systemd-resolved systemd-rpm-macros systemd-shared systemd-sysusers systemd-udev
```

**dependency-check** · exit 0

```sh
dnf check
```

**rpm-verify** · exit 3

```sh
rpm -V systemd systemd-libs systemd-networkd systemd-pam systemd-resolved systemd-rpm-macros systemd-shared systemd-sysusers systemd-udev
```

**smoke-0** · exit 0

```sh
/usr/bin/systemctl --version
```

**smoke-1** · exit 0

```sh
/usr/bin/systemd-analyze --version
```

</details>


<a id="command-1"></a><a id="command-10"></a><a id="command-100"></a><a id="command-101"></a><a id="command-102"></a><a id="command-103"></a><a id="command-104"></a><a id="command-105"></a><a id="command-106"></a><a id="command-107"></a><a id="command-108"></a><a id="command-109"></a><a id="command-11"></a><a id="command-110"></a><a id="command-111"></a><a id="command-112"></a><a id="command-113"></a><a id="command-114"></a><a id="command-115"></a><a id="command-116"></a><a id="command-117"></a><a id="command-118"></a><a id="command-119"></a><a id="command-12"></a><a id="command-120"></a><a id="command-121"></a><a id="command-122"></a><a id="command-123"></a><a id="command-124"></a><a id="command-125"></a><a id="command-126"></a><a id="command-127"></a><a id="command-128"></a><a id="command-129"></a><a id="command-13"></a><a id="command-130"></a><a id="command-131"></a><a id="command-132"></a><a id="command-133"></a><a id="command-134"></a><a id="command-135"></a><a id="command-136"></a><a id="command-137"></a><a id="command-138"></a><a id="command-139"></a><a id="command-14"></a><a id="command-140"></a><a id="command-141"></a><a id="command-142"></a><a id="command-143"></a><a id="command-144"></a><a id="command-145"></a><a id="command-146"></a><a id="command-147"></a><a id="command-148"></a><a id="command-149"></a><a id="command-15"></a><a id="command-150"></a><a id="command-151"></a><a id="command-152"></a><a id="command-153"></a><a id="command-154"></a><a id="command-155"></a><a id="command-156"></a><a id="command-157"></a><a id="command-158"></a><a id="command-159"></a><a id="command-16"></a><a id="command-160"></a><a id="command-161"></a><a id="command-162"></a><a id="command-163"></a><a id="command-164"></a><a id="command-165"></a><a id="command-166"></a><a id="command-167"></a><a id="command-168"></a><a id="command-169"></a><a id="command-17"></a><a id="command-170"></a><a id="command-171"></a><a id="command-172"></a><a id="command-173"></a><a id="command-174"></a><a id="command-175"></a><a id="command-176"></a><a id="command-177"></a><a id="command-178"></a><a id="command-179"></a><a id="command-18"></a><a id="command-180"></a><a id="command-181"></a><a id="command-182"></a><a id="command-183"></a><a id="command-184"></a><a id="command-185"></a><a id="command-186"></a><a id="command-187"></a><a id="command-188"></a><a id="command-189"></a><a id="command-19"></a><a id="command-190"></a><a id="command-191"></a><a id="command-192"></a><a id="command-193"></a><a id="command-194"></a><a id="command-195"></a><a id="command-196"></a><a id="command-197"></a><a id="command-198"></a><a id="command-199"></a><a id="command-2"></a><a id="command-20"></a><a id="command-200"></a><a id="command-201"></a><a id="command-202"></a><a id="command-203"></a><a id="command-204"></a><a id="command-205"></a><a id="command-206"></a><a id="command-207"></a><a id="command-208"></a><a id="command-209"></a><a id="command-21"></a><a id="command-210"></a><a id="command-211"></a><a id="command-212"></a><a id="command-213"></a><a id="command-214"></a><a id="command-215"></a><a id="command-216"></a><a id="command-217"></a><a id="command-218"></a><a id="command-219"></a><a id="command-22"></a><a id="command-220"></a><a id="command-221"></a><a id="command-222"></a><a id="command-223"></a><a id="command-224"></a><a id="command-225"></a><a id="command-226"></a><a id="command-227"></a><a id="command-228"></a><a id="command-229"></a><a id="command-23"></a><a id="command-230"></a><a id="command-231"></a><a id="command-232"></a><a id="command-233"></a><a id="command-234"></a><a id="command-235"></a><a id="command-236"></a><a id="command-237"></a><a id="command-238"></a><a id="command-239"></a><a id="command-24"></a><a id="command-240"></a><a id="command-241"></a><a id="command-242"></a><a id="command-243"></a><a id="command-244"></a><a id="command-245"></a><a id="command-246"></a><a id="command-247"></a><a id="command-248"></a><a id="command-249"></a><a id="command-25"></a><a id="command-250"></a><a id="command-251"></a><a id="command-252"></a><a id="command-253"></a><a id="command-254"></a><a id="command-255"></a><a id="command-256"></a><a id="command-257"></a><a id="command-258"></a><a id="command-259"></a><a id="command-26"></a><a id="command-260"></a><a id="command-261"></a><a id="command-262"></a><a id="command-263"></a><a id="command-264"></a><a id="command-265"></a><a id="command-266"></a><a id="command-267"></a><a id="command-268"></a><a id="command-269"></a><a id="command-27"></a><a id="command-270"></a><a id="command-271"></a><a id="command-272"></a><a id="command-273"></a><a id="command-274"></a><a id="command-275"></a><a id="command-276"></a><a id="command-277"></a><a id="command-278"></a><a id="command-279"></a><a id="command-28"></a><a id="command-280"></a><a id="command-281"></a><a id="command-282"></a><a id="command-283"></a><a id="command-284"></a><a id="command-285"></a><a id="command-286"></a><a id="command-287"></a><a id="command-288"></a><a id="command-289"></a><a id="command-29"></a><a id="command-290"></a><a id="command-291"></a><a id="command-292"></a><a id="command-293"></a><a id="command-294"></a><a id="command-295"></a><a id="command-296"></a><a id="command-297"></a><a id="command-298"></a><a id="command-299"></a><a id="command-3"></a><a id="command-30"></a><a id="command-300"></a><a id="command-301"></a><a id="command-302"></a><a id="command-303"></a><a id="command-304"></a><a id="command-305"></a><a id="command-306"></a><a id="command-307"></a><a id="command-308"></a><a id="command-309"></a><a id="command-31"></a><a id="command-310"></a><a id="command-311"></a><a id="command-312"></a><a id="command-313"></a><a id="command-314"></a><a id="command-315"></a><a id="command-316"></a><a id="command-317"></a><a id="command-318"></a><a id="command-319"></a><a id="command-32"></a><a id="command-320"></a><a id="command-321"></a><a id="command-322"></a><a id="command-323"></a><a id="command-324"></a><a id="command-325"></a><a id="command-326"></a><a id="command-327"></a><a id="command-328"></a><a id="command-329"></a><a id="command-33"></a><a id="command-330"></a><a id="command-331"></a><a id="command-332"></a><a id="command-333"></a><a id="command-334"></a><a id="command-335"></a><a id="command-336"></a><a id="command-337"></a><a id="command-338"></a><a id="command-339"></a><a id="command-34"></a><a id="command-340"></a><a id="command-341"></a><a id="command-342"></a><a id="command-343"></a><a id="command-344"></a><a id="command-345"></a><a id="command-346"></a><a id="command-347"></a><a id="command-348"></a><a id="command-349"></a><a id="command-35"></a><a id="command-350"></a><a id="command-351"></a><a id="command-352"></a><a id="command-353"></a><a id="command-354"></a><a id="command-355"></a><a id="command-356"></a><a id="command-357"></a><a id="command-358"></a><a id="command-359"></a><a id="command-36"></a><a id="command-360"></a><a id="command-361"></a><a id="command-362"></a><a id="command-363"></a><a id="command-364"></a><a id="command-365"></a><a id="command-366"></a><a id="command-367"></a><a id="command-368"></a><a id="command-369"></a><a id="command-37"></a><a id="command-370"></a><a id="command-371"></a><a id="command-372"></a><a id="command-373"></a><a id="command-374"></a><a id="command-375"></a><a id="command-376"></a><a id="command-377"></a><a id="command-378"></a><a id="command-379"></a><a id="command-38"></a><a id="command-380"></a><a id="command-381"></a><a id="command-382"></a><a id="command-383"></a><a id="command-384"></a><a id="command-385"></a><a id="command-386"></a><a id="command-387"></a><a id="command-388"></a><a id="command-389"></a><a id="command-39"></a><a id="command-390"></a><a id="command-391"></a><a id="command-392"></a><a id="command-393"></a><a id="command-394"></a><a id="command-4"></a><a id="command-40"></a><a id="command-41"></a><a id="command-42"></a><a id="command-43"></a><a id="command-44"></a><a id="command-45"></a><a id="command-46"></a><a id="command-47"></a><a id="command-48"></a><a id="command-49"></a><a id="command-5"></a><a id="command-50"></a><a id="command-51"></a><a id="command-52"></a><a id="command-53"></a><a id="command-54"></a><a id="command-55"></a><a id="command-56"></a><a id="command-57"></a><a id="command-58"></a><a id="command-59"></a><a id="command-6"></a><a id="command-60"></a><a id="command-61"></a><a id="command-62"></a><a id="command-63"></a><a id="command-64"></a><a id="command-65"></a><a id="command-66"></a><a id="command-67"></a><a id="command-68"></a><a id="command-69"></a><a id="command-7"></a><a id="command-70"></a><a id="command-71"></a><a id="command-72"></a><a id="command-73"></a><a id="command-74"></a><a id="command-75"></a><a id="command-76"></a><a id="command-77"></a><a id="command-78"></a><a id="command-79"></a><a id="command-8"></a><a id="command-80"></a><a id="command-81"></a><a id="command-82"></a><a id="command-83"></a><a id="command-84"></a><a id="command-85"></a><a id="command-86"></a><a id="command-87"></a><a id="command-88"></a><a id="command-89"></a><a id="command-9"></a><a id="command-90"></a><a id="command-91"></a><a id="command-92"></a><a id="command-93"></a><a id="command-94"></a><a id="command-95"></a><a id="command-96"></a><a id="command-97"></a><a id="command-98"></a><a id="command-99"></a>

[Earlier command references](https://github.com/berial23/openRuyi/blob/55c8171fdb8f3a6b4a1a2d717c1652b0764bf41f/systemd/x86_64-commands-and-output.md). These historical records are excluded from the current counts.
