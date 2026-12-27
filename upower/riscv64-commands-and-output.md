# upower · riscv64

**Installation blocked**

OFF installed successfully. ON could not install because Base lacks umockdev-wrapper, the UMockdev typelib and python-dbusmock. No integration test ran.

<a id="riscv64-off"></a>

<a id="riscv64-on"></a>

## Installation · ON

```sh
dnf -y --repo=Base --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/upower-1.91.5-1.1.nor.it20261201on.riscv64.rpm umockdev python-dbusmock python-dbus-python python-pygobject systemd-udev
```

<details>
<summary>Command output · exit 1</summary>

```text
Updating and loading repositories:
 openruyi Base                          100% |  17.7 MiB/s |  24.5 MiB |  00m01s
Repositories loaded.
Failed to resolve the transaction:
No match for argument: umockdev
No match for argument: python-dbusmock
Problem: conflicting requests
  - nothing provides /usr/bin/umockdev-wrapper needed by upower-1.91.5-1.1.nor.it20261201on.riscv64 from @commandline
  - nothing provides /usr/lib64/girepository-1.0/UMockdev-1.0.typelib needed by upower-1.91.5-1.1.nor.it20261201on.riscv64 from @commandline
  - nothing provides python3dist(python-dbusmock) needed by upower-1.91.5-1.1.nor.it20261201on.riscv64 from @commandline
You can try to add to command line:
  --skip-unavailable to skip unavailable packages
  --skip-broken to skip uninstallable packages
```

</details>
