# gcab · riscv64 · Record some test commands and actual outputs

**Installed tests** · With `-Dinstalled_tests=true`, `gcab` installs `gcab-self-test`, its test descriptor and sample cabinet archives.

| Arch | `%bcond tests` | Entries | Cases | Passed | Skipped | Failed |
|---|---|---:|---:|---:|---:|---:|
| x86_64 | 0 (off) | 0 | – | – | – | – |
| x86_64 | 1 (on) | 1 | 13 | 13 | 0 | 0 |
| riscv64 | 0 (off) | 0 | – | – | – | – |
| riscv64 | 1 (on) | 1 | 13 | 13 | 0 | 0 |

The self-test passed all checks for cabinet creation, extraction, compression and error handling.

<a id="riscv64-off"></a>

<a id="riscv64-on"></a>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "G_TEST_SRCDIR": "/usr/libexec/installed-tests/libgcab-1.0",
    "G_TEST_BUILDDIR": "/usr/libexec/installed-tests/libgcab-1.0"
  }
}
```

</details>

<a id="on-1"></a>

## 1. gcab-self-test.test · 13 passed

```sh
/usr/libexec/installed-tests/libgcab-1.0/gcab-self-test --tap
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02Se94e7178029eccd65e1d764e6e84e5df
1..13
# Start of GCab tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
ok 1 /GCab/file
ok 2 /GCab/folder
ok 3 /GCab/folder{path}
ok 4 /GCab/cabinet
ok 5 /GCab/cabinet{error-not-seekable}
ok 6 /GCab/cabinet{error-not-loaded}
ok 7 /GCab/cabinet{error-no-folders}
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
# CVE-2014-9556.cab... 
# CVE-2014-9732.cab... 
# CVE-2015-4470.cab... 
# CVE-2015-4471.cab... 
# GLib-DEBUG: unsetenv() is not thread-safe and should not be used after threads are created
# GLib-DEBUG: unsetenv() is not thread-safe and should not be used after threads are created
ok 8 /GCab/cabinet{error-cves}
# test-none.cab... 
# test-mszip.cab... 
# test-signed.cab... 
ok 9 /GCab/cabinet{load}
# test-none.cab... 
# test-mszip.cab... 
ok 10 /GCab/cabinet{write}
ok 11 /GCab/cabinet{blob}
ok 12 /GCab/cabinet{signature}
ok 13 /GCab/cabinet{allowed-compression}
# End of GCab tests
```

</details>

| Case | Purpose | Result |
|---|---|---|
| `/GCab/file` | Check the cabinet file object | PASS |
| `/GCab/folder` | Check folder creation in an archive | PASS |
| `/GCab/folder{path}` | Check folder path handling | PASS |
| `/GCab/cabinet` | Check basic cabinet operations | PASS |
| `/GCab/cabinet{error-not-seekable}` | Check rejection of non-seekable input | PASS |
| `/GCab/cabinet{error-not-loaded}` | Check operations before loading an archive | PASS |
| `/GCab/cabinet{error-no-folders}` | Check the missing-folder error | PASS |
| `/GCab/cabinet{error-cves}` | Check the supplied malformed CAB regression files | PASS |
| `/GCab/cabinet{load}` | Load cabinet fixtures with different compression settings | PASS |
| `/GCab/cabinet{write}` | Write cabinet fixtures and check the output | PASS |
| `/GCab/cabinet{blob}` | Read cabinet data from memory | PASS |
| `/GCab/cabinet{signature}` | Inspect the signed cabinet fixture | PASS |
| `/GCab/cabinet{allowed-compression}` | Check allowed compression methods | PASS |
