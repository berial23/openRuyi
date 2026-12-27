# dbus · riscv64

**OFF and ON · Installation blocked**

*Scope · Proposed changes outside the current PR.*

Both builds succeeded. Base lacks /usr/bin/dbus-broker-launch, so neither installation completed and no tests ran.

<a id="riscv64-off"></a>

## Installation · OFF

```sh
dnf -y --repo=Base --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/dbus-1.16.6-2.1.nor.it20261201off.riscv64.rpm /bundle/rpms/dbus-common-1.16.6-2.1.nor.it20261201off.noarch.rpm /bundle/rpms/dbus-tools-1.16.6-2.1.nor.it20261201off.riscv64.rpm
```

<details>
<summary>Command output · exit 1</summary>

```text
Updating and loading repositories:
 openruyi Base                          100% |  17.0 MiB/s |  24.5 MiB |  00m01s
Repositories loaded.
Failed to resolve the transaction:
Problem 1: conflicting requests
  - nothing provides /usr/bin/dbus-broker-launch needed by dbus-common-1.16.6-2.1.nor.it20261201off.noarch from @commandline
 Problem 2: package dbus-common-1.16.6-20.3.or.noarch from Base requires dbus = 1.16.6-20.3.or, but none of the providers can be installed
  - package dbus-1.16.6-2.1.nor.it20261201off.riscv64 from @commandline requires dbus-common, but none of the providers can be installed
  - cannot install both dbus-1.16.6-2.1.nor.it20261201off.riscv64 from @commandline and dbus-1.16.6-20.3.or.riscv64 from Base
  - conflicting requests
  - nothing provides /usr/bin/dbus-broker-launch needed by dbus-common-1.16.6-2.1.nor.it20261201off.noarch from @commandline
 Problem 3: package dbus-common-1.16.6-20.3.or.noarch from Base requires dbus = 1.16.6-20.3.or, but none of the providers can be installed
  - package dbus-1.16.6-2.1.nor.it20261201off.riscv64 from @commandline requires dbus-common, but none of the providers can be installed
  - cannot install both dbus-1.16.6-2.1.nor.it20261201off.riscv64 from @commandline and dbus-1.16.6-20.3.or.riscv64 from Base
  - package dbus-tools-1.16.6-2.1.nor.it20261201off.riscv64 from @commandline requires dbus(riscv-64) = 1.16.6-2.1.nor.it20261201off, but none of the providers can be installed
  - conflicting requests
  - nothing provides /usr/bin/dbus-broker-launch needed by dbus-common-1.16.6-2.1.nor.it20261201off.noarch from @commandline
You can try to add to command line:
  --skip-broken to skip uninstallable packages
```

</details>

<a id="riscv64-on"></a>

## Installation · ON

```sh
dnf -y --repo=Base --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/dbus-1.16.6-2.1.nor.it20261201on.riscv64.rpm /bundle/rpms/dbus-common-1.16.6-2.1.nor.it20261201on.noarch.rpm /bundle/rpms/dbus-tools-1.16.6-2.1.nor.it20261201on.riscv64.rpm
```

<details>
<summary>Command output · exit 1</summary>

```text
Updating and loading repositories:
 openruyi Base                          100% |  16.9 MiB/s |  24.6 MiB |  00m01s
Repositories loaded.
Failed to resolve the transaction:
Problem 1: conflicting requests
  - nothing provides /usr/bin/dbus-broker-launch needed by dbus-common-1.16.6-2.1.nor.it20261201on.noarch from @commandline
 Problem 2: package dbus-common-1.16.6-20.3.or.noarch from Base requires dbus = 1.16.6-20.3.or, but none of the providers can be installed
  - package dbus-1.16.6-2.1.nor.it20261201on.riscv64 from @commandline requires dbus-common, but none of the providers can be installed
  - cannot install both dbus-1.16.6-2.1.nor.it20261201on.riscv64 from @commandline and dbus-1.16.6-20.3.or.riscv64 from Base
  - conflicting requests
  - nothing provides /usr/bin/dbus-broker-launch needed by dbus-common-1.16.6-2.1.nor.it20261201on.noarch from @commandline
 Problem 3: package dbus-common-1.16.6-20.3.or.noarch from Base requires dbus = 1.16.6-20.3.or, but none of the providers can be installed
  - package dbus-1.16.6-2.1.nor.it20261201on.riscv64 from @commandline requires dbus-common, but none of the providers can be installed
  - cannot install both dbus-1.16.6-2.1.nor.it20261201on.riscv64 from @commandline and dbus-1.16.6-20.3.or.riscv64 from Base
  - package dbus-tools-1.16.6-2.1.nor.it20261201on.riscv64 from @commandline requires dbus(riscv-64) = 1.16.6-2.1.nor.it20261201on, but none of the providers can be installed
  - conflicting requests
  - nothing provides /usr/bin/dbus-broker-launch needed by dbus-common-1.16.6-2.1.nor.it20261201on.noarch from @commandline
You can try to add to command line:
  --skip-broken to skip uninstallable packages
```

</details>

<a id="command-1"></a><a id="command-10"></a><a id="command-11"></a><a id="command-12"></a><a id="command-13"></a><a id="command-14"></a><a id="command-15"></a><a id="command-16"></a><a id="command-17"></a><a id="command-18"></a><a id="command-19"></a><a id="command-2"></a><a id="command-20"></a><a id="command-21"></a><a id="command-22"></a><a id="command-23"></a><a id="command-24"></a><a id="command-25"></a><a id="command-26"></a><a id="command-27"></a><a id="command-28"></a><a id="command-29"></a><a id="command-3"></a><a id="command-30"></a><a id="command-31"></a><a id="command-32"></a><a id="command-33"></a><a id="command-34"></a><a id="command-35"></a><a id="command-36"></a><a id="command-37"></a><a id="command-38"></a><a id="command-39"></a><a id="command-4"></a><a id="command-40"></a><a id="command-41"></a><a id="command-42"></a><a id="command-43"></a><a id="command-44"></a><a id="command-45"></a><a id="command-46"></a><a id="command-47"></a><a id="command-48"></a><a id="command-49"></a><a id="command-5"></a><a id="command-50"></a><a id="command-51"></a><a id="command-52"></a><a id="command-53"></a><a id="command-54"></a><a id="command-55"></a><a id="command-56"></a><a id="command-57"></a><a id="command-58"></a><a id="command-59"></a><a id="command-6"></a><a id="command-60"></a><a id="command-61"></a><a id="command-62"></a><a id="command-63"></a><a id="command-64"></a><a id="command-7"></a><a id="command-8"></a><a id="command-9"></a>
