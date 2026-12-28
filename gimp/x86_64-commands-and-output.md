# gimp · x86_64 · Record some test commands, actual outputs and results

**Installed tests** · Enabling `-Dfile-plug-ins-test=true` adds three file plug-in tests alongside the Clipboard and Sphere tests installed with either setting.

| Arch | `%bcond tests` | Entries | Cases | Passed | Skipped | Failed |
|---|---|---:|---:|---:|---:|---:|
| x86_64 | 0 (off) | 2 | 9 | 9 | 0 | 0 |
| x86_64 | 1 (on) | 5 | 1,588 | 1,466 | 0 | 122 |
| riscv64 | 0 (off) | 2 | 4 | 4 | 0 | 0 |
| riscv64 | 1 (on) | 5 | 1,578 | 1,458 | 0 | 120 |

With tests enabled, 2 entries passed and 3 failed on x86_64. On riscv64, 1 passed, 2 failed and 2 required a GUI.

The importer reported 120 failures despite exiting with code 0. The exporter rejected `num-drawables`. On riscv64, all three scripted Sphere scenes passed and both file procedures failed.

<a id="x86_64-off"></a>

# Tests OFF

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "DISPLAY": ":99"
  }
}
```

</details>

<a id="off-1"></a>

## 1. gimp-test-clipboard-3.2 · 6 passed

Transfer image data via the clipboard.

```sh
python3 -c 'import subprocess,sys,pathlib,time
p=sys.argv[1];root=pathlib.Path('"'"'/tmp/tester/clipboard-check'"'"');root.mkdir(exist_ok=True)
for selection in ['"'"'primary'"'"','"'"'secondary'"'"','"'"'clipboard'"'"']:
 for target,data in [('"'"'UTF8_STRING'"'"','"'"'clipboard UTF-8 验收\n'"'"'.encode()),('"'"'application/octet-stream'"'"',bytes(range(256)))]:
  src=root/'"'"'input'"'"';dst=root/'"'"'output'"'"';src.write_bytes(data)
  if dst.exists():dst.unlink()
  owner=subprocess.Popen([p,'"'"'-s'"'"',selection,'"'"'-t'"'"',target,'"'"'-c'"'"',str(src)],stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
  try:
   ready=False
   for attempt in range(50):
    listing=subprocess.run([p,'"'"'-s'"'"',selection,'"'"'-l'"'"'],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
    if target in listing.stdout:ready=True;break
    time.sleep(.1)
   assert ready,listing.stdout
   r=subprocess.run([p,'"'"'-s'"'"',selection,'"'"'-t'"'"',target,'"'"'-p'"'"',str(dst)]);assert r.returncode==0 and dst.exists() and dst.read_bytes()==data
   print('"'"'PASS'"'"',selection,target,len(data),'"'"'bytes matched'"'"',flush=True)
  finally:
   owner.terminate();out=owner.communicate(timeout=5)[0];sys.stdout.buffer.write(out);sys.stdout.flush()
' /usr/bin/gimp-test-clipboard-3.2
```

<details>
<summary>Command output · exit 0</summary>

```text

(process:121): Gtk-WARNING **: 17:06:11.568: Locale not supported by C library.
	Using the fallback 'C' locale.
PASS primary UTF8_STRING 23 bytes matched

(process:117): Gtk-WARNING **: 17:06:11.492: Locale not supported by C library.
	Using the fallback 'C' locale.
test_clipboard_copy_callback: data transfer in progress, hit <ctrl>+c when pasted...
(process:128): Gtk-WARNING **: 17:06:11.696: Locale not supported by C library.
	Using the fallback 'C' locale.
PASS primary application/octet-stream 256 bytes matched

(process:123): Gtk-WARNING **: 17:06:11.625: Locale not supported by C library.
	Using the fallback 'C' locale.
test_clipboard_copy_callback: data transfer in progress, hit <ctrl>+c when pasted...
(process:135): Gtk-WARNING **: 17:06:11.838: Locale not supported by C library.
	Using the fallback 'C' locale.
PASS secondary UTF8_STRING 23 bytes matched

(process:130): Gtk-WARNING **: 17:06:11.762: Locale not supported by C library.
	Using the fallback 'C' locale.
test_clipboard_copy_callback: data transfer in progress, hit <ctrl>+c when pasted...
(process:144): Gtk-WARNING **: 17:06:12.152: Locale not supported by C library.
	Using the fallback 'C' locale.
PASS secondary application/octet-stream 256 bytes matched

(process:137): Gtk-WARNING **: 17:06:11.899: Locale not supported by C library.
	Using the fallback 'C' locale.
test_clipboard_copy_callback: data transfer in progress, hit <ctrl>+c when pasted...
(process:151): Gtk-WARNING **: 17:06:12.326: Locale not supported by C library.
	Using the fallback 'C' locale.
PASS clipboard UTF8_STRING 23 bytes matched

(process:146): Gtk-WARNING **: 17:06:12.249: Locale not supported by C library.
	Using the fallback 'C' locale.
test_clipboard_copy_callback: data transfer in progress, hit <ctrl>+c when pasted...
(process:158): Gtk-WARNING **: 17:06:12.466: Locale not supported by C library.
	Using the fallback 'C' locale.
PASS clipboard application/octet-stream 256 bytes matched

(process:153): Gtk-WARNING **: 17:06:12.386: Locale not supported by C library.
	Using the fallback 'C' locale.
test_clipboard_copy_callback: data transfer in progress, hit <ctrl>+c when pasted...
```

</details>

| Case | Result |
|---|---|
| `primary UTF8_STRING 23 bytes matched` | PASS |
| `primary application/octet-stream 256 bytes matched` | PASS |
| `secondary UTF8_STRING 23 bytes matched` | PASS |
| `secondary application/octet-stream 256 bytes matched` | PASS |
| `clipboard UTF8_STRING 23 bytes matched` | PASS |
| `clipboard application/octet-stream 256 bytes matched` | PASS |

<a id="off-2"></a>

## 2. test-sphere-v3.scm · 3 passed

Render a sphere using Script-Fu.

```sh
/usr/sbin/gimp-3.2 --no-splash --new-instance --batch-interpreter=python-fu-eval --batch 'import os;from pathlib import Path
code=Path('"'"'/bundle/gimp-api-case.py'"'"').read_text()
for case in ['"'"'sphere-default'"'"','"'"'sphere-horizontal'"'"','"'"'sphere-vertical'"'"']:
 os.environ['"'"'GIMP_CASE'"'"']=case;os.environ['"'"'GIMP_CASE_RESULT'"'"']='"'"'/tmp/tester/gimp-acceptance-images/'"'"'+case+'"'"'.json'"'"';exec(compile(code,'"'"'/bundle/gimp-api-case.py'"'"','"'"'exec'"'"'))' --quit
```

<details>
<summary>Command output · exit 0</summary>

```text

(gimp:112): Gtk-WARNING **: 03:42:08.172: Locale not supported by C library.
	Using the fallback 'C' locale.

(gimp:112): GLib-CRITICAL **: 03:42:08.625: g_file_test: assertion 'filename != NULL' failed

(gimp:112): GLib-CRITICAL **: 03:42:08.625: g_file_test: assertion 'filename != NULL' failed
Could not access portal: Error spawning command line “dbus-launch --autolaunch=bc6c3da7d52848fdae8b7568e35655fd --binary-syntax --close-stderr”: Child process exited with code 1Warning: Unknown input_id: -1 for input: surfacemap_x
Warning: Unknown input_id: -1 for input: surfacemap_x
Warning: Unknown input_id: -1 for input: surfacemap_x
Warning: Unknown input_id: -1 for input: surfacemap_x
Warning: Unknown input_id: -1 for input: surfacemap_x
Warning: Unknown input_id: -1 for input: surfacemap_x
Warning: Unknown input_id: -1 for input: surfacemap_x
Warning: Unknown input_id: -1 for input: surfacemap_x
Warning: Unknown input_id: -1 for input: surfacemap_x
Warning: Unknown input_id: -1 for input: surfacemap_x
Warning: Unknown input_id: -1 for input: surfacemap_x
Warning: Unknown input_id: -1 for input: surfacemap_x

(spyro-plus.py:133): Gtk-WARNING **: 03:42:11.636: Locale not supported by C library.
	Using the fallback 'C' locale.

(python-console.py:145): Gtk-WARNING **: 03:42:13.260: Locale not supported by C library.
	Using the fallback 'C' locale.

(histogram-export.py:171): Gtk-WARNING **: 03:42:17.013: Locale not supported by C library.
	Using the fallback 'C' locale.
env: 'gjs': No such file or directory
/usr/sbin/gimp-3.2: LibGimpBase-WARNING: gimp: gimp_wire_read(): unexpected EOF

(goat-exercise-py3.py:272): Gtk-WARNING **: 03:42:28.669: Locale not supported by C library.
	Using the fallback 'C' locale.
gui_dbus_name_lost: connection to the bus cannot be established.

(file-png:305): LibGimp-WARNING **: 03:42:39.694: file-png: gimp_flush(): error: Broken pipe
GIMP_ACCEPTANCE_JSON {"case": "sphere-default", "parameters": {"adjustment": 100, "adjustment-2": 45.0, "toggle": true, "option": 0, "background": "white", "sphere-color": "red", "font": "DejaVu Sans Book"}, "images": [{"file": "/tmp/tester/gimp-acceptance-images/sphere-default-0.png", "width": 375, "height": 250, "export_status": "3", "procedure_succeeded": true}], "procedure": "script-fu-test-sphere-v3", "available_font_names": ["Monospace", "Monospace Bold", "Monospace Bold Italic", "Monospace Italic", "Sans-serif", "Sans-serif Bold", "Sans-serif Bold Italic", "Sans-serif Italic", "Serif", "Serif Bold", "Serif Bold Italic", "Serif Italic", "DejaVu Math TeX Gyre Regular", "DejaVu Sans Bold", "DejaVu Sans Bold Oblique", "DejaVu Sans Book", "DejaVu Sans Condensed", "DejaVu Sans Condensed Bold", "DejaVu Sans Condensed Bold Oblique", "DejaVu Sans Condensed Oblique", "DejaVu Sans ExtraLight", "DejaVu Sans Mono Bold", "DejaVu Sans Mono Bold Oblique", "DejaVu Sans Mono Book", "DejaVu Sans Mono Oblique", "DejaVu Sans Oblique", "DejaVu Serif Bold", "DejaVu Serif Bold Italic", "DejaVu Serif Book", "DejaVu Serif Condensed", "DejaVu Serif Condensed Bold", "DejaVu Serif Condensed Bold Italic", "DejaVu Serif Condensed Italic", "DejaVu Serif Italic"], "pdb_status": "3", "expected_dimensions": [375, 250], "status": "PASS"}
GIMP_ACCEPTANCE_JSON {"case": "sphere-horizontal", "parameters": {"adjustment": 100, "adjustment-2": 0.0, "toggle": false, "option": 0, "background": "white", "sphere-color": "red", "font": "DejaVu Sans Book"}, "images": [{"file": "/tmp/tester/gimp-acceptance-images/sphere-horizontal-0.png", "width": 375, "height": 250, "export_status": "3", "procedure_succeeded": true}], "procedure": "script-fu-test-sphere-v3", "available_font_names": ["Monospace", "Monospace Bold", "Monospace Bold Italic", "Monospace Italic", "Sans-serif", "Sans-serif Bold", "Sans-serif Bold Italic", "Sans-serif Italic", "Serif", "Serif Bold", "Serif Bold Italic", "Serif Italic", "DejaVu Math TeX Gyre Regular", "DejaVu Sans Bold", "DejaVu Sans Bold Oblique", "DejaVu Sans Book", "DejaVu Sans Condensed", "DejaVu Sans Condensed Bold", "DejaVu Sans Condensed Bold Oblique", "DejaVu Sans Condensed Oblique", "DejaVu Sans ExtraLight", "DejaVu Sans Mono Bold", "DejaVu Sans Mono Bold Oblique", "DejaVu Sans Mono Book", "DejaVu Sans Mono Oblique", "DejaVu Sans Oblique", "DejaVu Serif Bold", "DejaVu Serif Bold Italic", "DejaVu Serif Book", "DejaVu Serif Condensed", "DejaVu Serif Condensed Bold", "DejaVu Serif Condensed Bold Italic", "DejaVu Serif Condensed Italic", "DejaVu Serif Italic"], "pdb_status": "3", "expected_dimensions": [375, 250], "status": "PASS"}
GIMP_ACCEPTANCE_JSON {"case": "sphere-vertical", "parameters": {"adjustment": 100, "adjustment-2": 180.0, "toggle": false, "option": 1, "background": "white", "sphere-color": "red", "font": "DejaVu Sans Book"}, "images": [{"file": "/tmp/tester/gimp-acceptance-images/sphere-vertical-0.png", "width": 250, "height": 375, "export_status": "3", "procedure_succeeded": true}], "procedure": "script-fu-test-sphere-v3", "available_font_names": ["Monospace", "Monospace Bold", "Monospace Bold Italic", "Monospace Italic", "Sans-serif", "Sans-serif Bold", "Sans-serif Bold Italic", "Sans-serif Italic", "Serif", "Serif Bold", "Serif Bold Italic", "Serif Italic", "DejaVu Math TeX Gyre Regular", "DejaVu Sans Bold", "DejaVu Sans Bold Oblique", "DejaVu Sans Book", "DejaVu Sans Condensed", "DejaVu Sans Condensed Bold", "DejaVu Sans Condensed Bold Oblique", "DejaVu Sans Condensed Oblique", "DejaVu Sans ExtraLight", "DejaVu Sans Mono Bold", "DejaVu Sans Mono Bold Oblique", "DejaVu Sans Mono Book", "DejaVu Sans Mono Oblique", "DejaVu Sans Oblique", "DejaVu Serif Bold", "DejaVu Serif Bold Italic", "DejaVu Serif Book", "DejaVu Serif Condensed", "DejaVu Serif Condensed Bold", "DejaVu Serif Condensed Bold Italic", "DejaVu Serif Condensed Italic", "DejaVu Serif Italic"], "pdb_status": "3", "expected_dimensions": [250, 375], "status": "PASS"}
batch command executed successfully
/usr/sbin/gimp-3.2: Gimp-Widgets-CRITICAL: gimp_device_info_save_tool: assertion 'GIMP_IS_DEVICE_INFO (info)' failed
INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"
(gimp:112): Gimp-Core-WARNING **: 03:42:41.988: gimp_finalize: list of contexts not empty upon exit (4 contexts left)

stale context: (null) (of type GimpStrokeOptions)
stale context: (null) (of type GimpFillOptions)
stale context: (null) (of type GimpStrokeOptions)
stale context: (null) (of type GimpFillOptions)
```

</details>

| Case | Result |
|---|---|
| `sphere-default` | PASS |
| `sphere-horizontal` | PASS |
| `sphere-vertical` | PASS |

<a id="x86_64-on"></a>

# Tests ON

<a id="on-1"></a>

## 1. gimp-test-clipboard-3.2 · 6 passed

Transfer image data via the clipboard.

```sh
python3 -c 'import subprocess,sys,pathlib,time
p=sys.argv[1];root=pathlib.Path('"'"'/tmp/tester/clipboard-check'"'"');root.mkdir(exist_ok=True)
for selection in ['"'"'primary'"'"','"'"'secondary'"'"','"'"'clipboard'"'"']:
 for target,data in [('"'"'UTF8_STRING'"'"','"'"'clipboard UTF-8 验收\n'"'"'.encode()),('"'"'application/octet-stream'"'"',bytes(range(256)))]:
  src=root/'"'"'input'"'"';dst=root/'"'"'output'"'"';src.write_bytes(data)
  if dst.exists():dst.unlink()
  owner=subprocess.Popen([p,'"'"'-s'"'"',selection,'"'"'-t'"'"',target,'"'"'-c'"'"',str(src)],stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
  try:
   ready=False
   for attempt in range(50):
    listing=subprocess.run([p,'"'"'-s'"'"',selection,'"'"'-l'"'"'],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
    if target in listing.stdout:ready=True;break
    time.sleep(.1)
   assert ready,listing.stdout
   r=subprocess.run([p,'"'"'-s'"'"',selection,'"'"'-t'"'"',target,'"'"'-p'"'"',str(dst)]);assert r.returncode==0 and dst.exists() and dst.read_bytes()==data
   print('"'"'PASS'"'"',selection,target,len(data),'"'"'bytes matched'"'"',flush=True)
  finally:
   owner.terminate();out=owner.communicate(timeout=5)[0];sys.stdout.buffer.write(out);sys.stdout.flush()
' /usr/bin/gimp-test-clipboard-3.2
```

<details>
<summary>Command output · exit 0</summary>

```text

(process:123): Gtk-WARNING **: 17:08:39.006: Locale not supported by C library.
	Using the fallback 'C' locale.
PASS primary UTF8_STRING 23 bytes matched

(process:117): Gtk-WARNING **: 17:08:38.731: Locale not supported by C library.
	Using the fallback 'C' locale.
test_clipboard_copy_callback: data transfer in progress, hit <ctrl>+c when pasted...
(process:130): Gtk-WARNING **: 17:08:39.229: Locale not supported by C library.
	Using the fallback 'C' locale.
PASS primary application/octet-stream 256 bytes matched

(process:125): Gtk-WARNING **: 17:08:39.094: Locale not supported by C library.
	Using the fallback 'C' locale.
test_clipboard_copy_callback: data transfer in progress, hit <ctrl>+c when pasted...
(process:139): Gtk-WARNING **: 17:08:39.605: Locale not supported by C library.
	Using the fallback 'C' locale.
PASS secondary UTF8_STRING 23 bytes matched

(process:132): Gtk-WARNING **: 17:08:39.315: Locale not supported by C library.
	Using the fallback 'C' locale.
test_clipboard_copy_callback: data transfer in progress, hit <ctrl>+c when pasted...
(process:146): Gtk-WARNING **: 17:08:39.790: Locale not supported by C library.
	Using the fallback 'C' locale.
PASS secondary application/octet-stream 256 bytes matched

(process:141): Gtk-WARNING **: 17:08:39.700: Locale not supported by C library.
	Using the fallback 'C' locale.
test_clipboard_copy_callback: data transfer in progress, hit <ctrl>+c when pasted...
(process:155): Gtk-WARNING **: 17:08:40.144: Locale not supported by C library.
	Using the fallback 'C' locale.
PASS clipboard UTF8_STRING 23 bytes matched

(process:148): Gtk-WARNING **: 17:08:39.857: Locale not supported by C library.
	Using the fallback 'C' locale.
test_clipboard_copy_callback: data transfer in progress, hit <ctrl>+c when pasted...
(process:164): Gtk-WARNING **: 17:08:40.474: Locale not supported by C library.
	Using the fallback 'C' locale.
PASS clipboard application/octet-stream 256 bytes matched

(process:157): Gtk-WARNING **: 17:08:40.227: Locale not supported by C library.
	Using the fallback 'C' locale.
test_clipboard_copy_callback: data transfer in progress, hit <ctrl>+c when pasted...
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "DISPLAY": ":99"
  }
}
```

</details>

| Case | Result |
|---|---|
| `primary UTF8_STRING 23 bytes matched` | PASS |
| `primary application/octet-stream 256 bytes matched` | PASS |
| `secondary UTF8_STRING 23 bytes matched` | PASS |
| `secondary application/octet-stream 256 bytes matched` | PASS |
| `clipboard UTF8_STRING 23 bytes matched` | PASS |
| `clipboard application/octet-stream 256 bytes matched` | PASS |

<a id="on-2"></a>

## 2. batch-export-tests.py · FAIL

Export test images through file plug-ins.

```sh
/usr/sbin/gimp-console-3.2 --no-interface --no-data --no-splash --new-instance --batch-interpreter=python-fu-eval --batch 'import sys;sys.path.insert(0,'"'"'/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins'"'"');exec(compile(open('"'"'/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/batch-export-tests.py'"'"').read(),'"'"'/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/batch-export-tests.py'"'"',"exec"))' --quit
```

<details>
<summary>Command output · exit 64</summary>

```text
env: 'gjs': No such file or directory
/usr/sbin/gimp-console-3.2: LibGimpBase-WARNING: gimp: gimp_wire_read(): unexpected EOF

(script-fu:14466): scriptfu-WARNING **: 17:29:48.867: script_fu_add_resource_arg declared resource name is invalid Default

(script-fu:14466): scriptfu-WARNING **: 17:29:48.878: script_fu_add_resource_arg declared resource name is invalid Incandescent

(script-fu:14466): scriptfu-WARNING **: 17:29:48.888: script_fu_add_resource_arg declared resource name is invalid Coffee
GIMP-Warning: Welcome to GIMP 3.2.0!


GIMP file plug-in tests version 0.5

--- Starting export test run ---
--------------------------------
Running tests for bmp
    1. Using 1bpp indexed BMP...
batch command experienced a calling error:
Traceback (most recent call last):
  File "/usr/lib64/gimp/3.0/plug-ins/python-eval/python-eval.py", line 42, in code_eval
    exec(code, globals())
    ~~~~^^^^^^^^^^^^^^^^^
  File "<string>", line 1, in <module>
  File "/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/batch-export-tests.py", line 54, in <module>
    runner.run_tests()
    ~~~~~~~~~~~~~~~~^^
  File "/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/gimptestframework.py", line 622, in run_tests
    test.execute(test_config, self.test_cfg.data_folder)
    ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/gimptestframework.py", line 578, in execute
    self.run_test(group_config)
    ~~~~~~~~~~~~~^^^^^^^^^^^^^^
  File "/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/gimpexporttests.py", line 137, in run_test
    self.bmp_1bpp_indexed('test1-exp1.bmp',   "    1. Using 1bpp indexed BMP...")
    ~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/gimpexporttests.py", line 89, in bmp_1bpp_indexed
    self.export_bmp(img, "1bpp-norle-nospace.bmp", 0, 0, 0)
    ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/gimpexporttests.py", line 62, in export_bmp
    pdb_config.set_property('num-drawables', 1)
    ~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^
TypeError: object of type `GimpProcedureConfig-file-bmp-export' does not have property `num-drawables'

Stopping at failing batch command [0]: import sys;sys.path.insert(0,'/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins');exec(compile(open('/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/batch-export-tests.py').read(),'/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/batch-export-tests.py',"exec"))
INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"
(gimp:14443): Gimp-Core-WARNING **: 17:29:51.285: gimp_finalize: list of contexts not empty upon exit (2 contexts left)

stale context: (null) (of type GimpStrokeOptions)
stale context: PDB Context (of type GimpPDBContext)
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "DISPLAY": ":99",
    "GIMP_CASE": "batch-export",
    "GIMP_CASE_RESULT": "/tmp/tester/gimp-acceptance-images/batch-export.json",
    "GIMP_TESTS_CONFIG_FILE": "/tmp/tester/gimp-acceptance-config/batch-config.ini",
    "GIMP_TESTS_DATA_FOLDER": "/tmp/tester/gimp-full-data/",
    "GIMP_TESTS_LOG_FILE": "/tmp/tester/gimp-acceptance-images/batch-export-framework.log",
    "PYTHONPATH": "/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins"
  }
}
```

</details>

The export procedure rejected the `num-drawables` property and returned exit code 64.

<a id="on-3"></a>

## 3. batch-import-tests.py · 1,577 cases · 1,457 passed, 120 failed

```sh
/usr/sbin/gimp-console-3.2 --no-interface --no-data --no-splash --new-instance --batch-interpreter=python-fu-eval --batch 'import sys;sys.path.insert(0,'"'"'/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins'"'"');exec(compile(open('"'"'/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/batch-import-tests.py'"'"').read(),'"'"'/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/batch-import-tests.py'"'"',"exec"))' --quit
```

<details>
<summary>Command output · exit 0 · excerpt</summary>

[Full output (.gz)](output/x86_64-on-3.log.gz)

```text
env: 'gjs': No such file or directory
/usr/sbin/gimp-console-3.2: LibGimpBase-WARNING: gimp: gimp_wire_read(): unexpected EOF

(script-fu:7680): scriptfu-WARNING **: 17:21:07.596: script_fu_add_resource_arg declared resource name is invalid Default

(script-fu:7680): scriptfu-WARNING **: 17:21:07.606: script_fu_add_resource_arg declared resource name is invalid Incandescent

(script-fu:7680): scriptfu-WARNING **: 17:21:07.614: script_fu_add_resource_arg declared resource name is invalid Coffee
GIMP-Warning: Welcome to GIMP 3.2.0!

GIMP-Error: Calling error for procedure 'file-bmp-load':
'/tmp/tester/gimp-full-data/bmp/bmpsuite/q/rgb24jpeg.bmp' is not a valid BMP file

GIMP-Error: Calling error for procedure 'file-bmp-load':
'/tmp/tester/gimp-full-data/bmp/bmpsuite/q/rgb24png.bmp' is not a valid BMP file

GIMP-Error: Calling error for procedure 'file-bmp-load':
'/tmp/tester/gimp-full-data/bmp/bmpsuite/b/badbitcount.bmp' is not a valid BMP file

GIMP-Error: Calling error for procedure 'file-bmp-load':
'/tmp/tester/gimp-full-data/bmp/bmpsuite/b/badplanes.bmp' is not a valid BMP file

GIMP-Error: Calling error for procedure 'file-bmp-load':
Unsupported or invalid image width: -127

GIMP-Error: Calling error for procedure 'file-bmp-load':
Unsupported or invalid image width: 3000000

ZSoft DCX image-Warning: Resolution out of bounds in XCX header, using 72x72

ZSoft DCX image-Warning: Resolution out of bounds in XCX header, using 72x72

ZSoft DCX image-Warning: Resolution out of bounds in XCX header, using 72x72

Warning: DDSD_PITCH is incorrectly not set for an uncompressed texture! (recovered)
Unexpected pitch (0) set to 199
Warning: DDSD_PITCH is incorrectly not set for an uncompressed texture! (recovered)
Unexpected pitch (0) set to 1600
Warning: DDSD_PITCH is incorrectly not set for an uncompressed texture! (recovered)
Unexpected pitch (0) set to 1600
Warning: DDSD_PITCH is incorrectly not set for an uncompressed texture! (recovered)
Unexpected pitch (0) set to 400
Warning: DDSD_PITCH is incorrectly not set for an uncompressed texture! (recovered)
Unexpected pitch (0) set to 800
Warning: DDSD_PITCH is incorrectly not set for an uncompressed texture! (recovered)
Unexpected pitch (0) set to 800
Warning: DDSD_PITCH is incorrectly not set for an uncompressed texture! (recovered)
Unexpected pitch (0) set to 800
Warning: DDSD_PITCH is incorrectly not set for an uncompressed texture! (recovered)
Unexpected pitch (0) set to 3200
Warning: DDSD_PITCH is incorrectly not set for an uncompressed texture! (recovered)
Unexpected pitch (0) set to 200
Warning: DDSD_PITCH is incorrectly not set for an uncompressed texture! (recovered)
Unexpected pitch (0) set to 400
Warning: DDSD_PITCH is incorrectly not set for an uncompressed texture! (recovered)
Unexpected pitch (0) set to 200
Warning: DDSD_PITCH is incorrectly not set for an uncompressed texture! (recovered)
Unexpected pitch (0) set to 800
Warning: DDSD_PITCH is incorrectly not set for an uncompressed texture! (recovered)
Unexpected pitch (0) set to 400
Warning: DDSD_PITCH is incorrectly not set for an uncompressed texture! (recovered)
Unexpected pitch (0) set to 800
Warning: DDSD_PITCH is incorrectly not set for an uncompressed texture! (recovered)
Unexpected pitch (0) set to 400
Warning: DDSD_PITCH is incorrectly not set for an uncompressed texture! (recovered)
Unexpected pitch (0) set to 800

[... output omitted ...]

"[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "DISPLAY": ":99",
    "GIMP_CASE": "batch-import",
    "GIMP_CASE_RESULT": "/tmp/tester/gimp-acceptance-images/batch-import.json",
    "GIMP_TESTS_CONFIG_FILE": "/tmp/tester/gimp-acceptance-config/batch-config.ini",
    "GIMP_TESTS_DATA_FOLDER": "/tmp/tester/gimp-full-data/",
    "GIMP_TESTS_LOG_FILE": "/tmp/tester/gimp-acceptance-images/batch-import-framework.log",
    "PYTHONPATH": "/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins"
  }
}
```

</details>

The import report identified 120 failures among 1,577 images. The process returned 0, so the case report determines the result.

Case results · [1–1100 (115 failed)](details/x86_64-on-3-cases-1.md) · [1101–1577 (5 failed)](details/x86_64-on-3-cases-2.md)

<a id="on-4"></a>

## 4. test-file-plug-ins.py · 2 failed

Test plug-in import and export.

**plugin-import · FAIL**

```sh
/usr/sbin/gimp-console-3.2 --no-interface --no-data --no-splash --new-instance --batch-interpreter=python-fu-eval --batch 'exec(compile(open('"'"'/bundle/gimp-api-case.py'"'"').read(),'"'"'/bundle/gimp-api-case.py'"'"','"'"'exec'"'"'))' --quit
```

<details>
<summary>Command output · exit 0 · excerpt</summary>

[Full output (.gz)](output/x86_64-on-4-0.log.gz)

```text

(test-sphere-v3.scm:696): scriptfu-WARNING **: 17:11:57.330: script_fu_add_resource_arg declared resource name is invalid 2. Hardness 100

(test-sphere-v3.scm:696): scriptfu-WARNING **: 17:11:57.330: script_fu_add_resource_arg declared resource name is invalid Maple Leaves

(test-sphere-v3.scm:696): scriptfu-WARNING **: 17:11:57.330: script_fu_add_resource_arg declared resource name is invalid Deep Sea

(test-sphere-v3.scm:696): scriptfu-WARNING **: 17:11:57.331: script_fu_add_resource_arg declared resource name is invalid Default

(spyro-plus.py:699): Gtk-WARNING **: 17:11:57.844: Locale not supported by C library.
	Using the fallback 'C' locale.

(python-console.py:712): Gtk-WARNING **: 17:11:58.677: Locale not supported by C library.
	Using the fallback 'C' locale.

(histogram-export.py:739): Gtk-WARNING **: 17:12:00.394: Locale not supported by C library.
	Using the fallback 'C' locale.
env: 'gjs': No such file or directory
/usr/sbin/gimp-console-3.2: LibGimpBase-WARNING: gimp: gimp_wire_read(): unexpected EOF

(goat-exercise-py3.py:841): Gtk-WARNING **: 17:12:04.853: Locale not supported by C library.
	Using the fallback 'C' locale.

(script-fu:855): scriptfu-WARNING **: 17:12:05.296: script_fu_add_resource_arg declared resource name is invalid Default

(script-fu:855): scriptfu-WARNING **: 17:12:05.307: script_fu_add_resource_arg declared resource name is invalid Incandescent

(script-fu:855): scriptfu-WARNING **: 17:12:05.316: script_fu_add_resource_arg declared resource name is invalid Coffee
GIMP-Warning: Welcome to GIMP 3.2.0!

Test file import plug-ins-Warning: 
GIMP file plug-in tests version 0.5

--- Starting import test run ---
--------------------------------

Test file import plug-ins-Warning: 
----- Test result totals -----
Total avif tests: 21
Tests failed: 0
Tests todo: 0

GIMP-Error: Calling error for procedure 'file-bmp-load':
'/tmp/tester/gimp-full-data/bmp/bmpsuite/q/rgb24jpeg.bmp' is not a valid BMP file

GIMP-Error: Calling error for procedure 'file-bmp-load':
'/tmp/tester/gimp-full-data/bmp/bmpsuite/q/rgb24png.bmp' is not a valid BMP file


(file-bmp:1242): LibGimp-WARNING **: 17:12:21.209: file-bmp: gimp_flush(): error: Broken pipe
GIMP-Error: Calling error for procedure 'file-bmp-load':
'/tmp/tester/gimp-full-data/bmp/bmpsuite/b/badbitcount.bmp' is not a valid BMP file

GIMP-Error: Calling error for procedure 'file-bmp-load':
'/tmp/tester/gimp-full-data/bmp/bmpsuite/b/badplanes.bmp' is not a valid BMP file

GIMP-Error: Calling error for procedure 'file-bmp-load':
Unsupported or invalid image width: -127

GIMP-Error: Calling error for procedure 'file-bmp-load':
Unsupported or invalid image width: 3000000

Test file import plug-ins-Warning: 
----- Test result totals -----
Total bmp tests: 91
Tests failed: 0
Tests todo: 0

ZSoft DCX image-Warning: Resolution out of bounds in XCX header, using 72x72

ZSoft DCX image-Warning: Resolution out of bounds in XCX header, using 72x72

ZSoft DCX image-Warning: Resolution out of bounds in XCX header, using 72x72

Test file import plug-ins-Warning: 
----- Test result totals -----
Total dcx tests: 5
Tests failed: 0
Tests todo: 0

Warning: DDSD_PITCH is incorrectly not set for an uncompressed texture! (recovered)
Unexpected pitch (0) set to 199
Warning: DDSD_PITCH is incorrectly not set for an uncompressed texture! (recovered)
Unexpected pitch (0) set to 1600

[... output omitted ...]

"[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "DISPLAY": ":99",
    "GIMP_CASE": "plugin-import",
    "GIMP_CASE_RESULT": "/tmp/tester/gimp-acceptance-images/plugin-import.json",
    "GIMP_TESTS_CONFIG_FILE": "/tmp/tester/gimp-acceptance-config/batch-config.ini",
    "GIMP_TESTS_DATA_FOLDER": "/tmp/tester/gimp-full-data/",
    "GIMP_TESTS_LOG_FILE": "/tmp/tester/gimp-acceptance-images/plugin-import-framework.log",
    "PYTHONPATH": "/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins"
  }
}
```

</details>

**plugin-export · FAIL**

```sh
/usr/sbin/gimp-console-3.2 --no-interface --no-data --no-splash --new-instance --batch-interpreter=python-fu-eval --batch 'exec(compile(open('"'"'/bundle/gimp-api-case.py'"'"').read(),'"'"'/bundle/gimp-api-case.py'"'"','"'"'exec'"'"'))' --quit
```

<details>
<summary>Command output · exit 0</summary>

```text
env: 'gjs': No such file or directory
/usr/sbin/gimp-console-3.2: LibGimpBase-WARNING: gimp: gimp_wire_read(): unexpected EOF

(script-fu:7646): scriptfu-WARNING **: 17:21:04.496: script_fu_add_resource_arg declared resource name is invalid Default

(script-fu:7646): scriptfu-WARNING **: 17:21:04.506: script_fu_add_resource_arg declared resource name is invalid Incandescent

(script-fu:7646): scriptfu-WARNING **: 17:21:04.515: script_fu_add_resource_arg declared resource name is invalid Coffee
GIMP-Warning: Welcome to GIMP 3.2.0!

Test file export plug-ins-Warning: 
GIMP file plug-in tests version 0.5

--- Starting export test run ---
--------------------------------

Test file export plug-ins-Warning: Running tests for bmp

Traceback (most recent call last):
  File "/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/test-file-plug-ins.py", line 127, in run_export_tests
    runner.run_tests()
    ~~~~~~~~~~~~~~~~^^
  File "/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/gimptestframework.py", line 622, in run_tests
    test.execute(test_config, self.test_cfg.data_folder)
    ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/gimptestframework.py", line 578, in execute
    self.run_test(group_config)
    ~~~~~~~~~~~~~^^^^^^^^^^^^^^
  File "/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/gimpexporttests.py", line 137, in run_test
    self.bmp_1bpp_indexed('test1-exp1.bmp',   "    1. Using 1bpp indexed BMP...")
    ~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/gimpexporttests.py", line 89, in bmp_1bpp_indexed
    self.export_bmp(img, "1bpp-norle-nospace.bmp", 0, 0, 0)
    ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/gimpexporttests.py", line 62, in export_bmp
    pdb_config.set_property('num-drawables', 1)
    ~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^
TypeError: object of type `GimpProcedureConfig-file-bmp-export' does not have property `num-drawables'

(test-file-plug-ins.py:7652): LibGimp-WARNING **: 17:21:06.822: _gimp_procedure_run_array: no return values, shouldn't happen
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/test-file-plug-ins.py:131: Warning: g_error_new: assertion 'domain != 0' failed
  Gimp.main(PythonTest.__gtype__, sys.argv)

GIMP file plug-in tests version 0.5

--- Starting export test run ---
--------------------------------
Running tests for bmp
    1. Using 1bpp indexed BMP...
GIMP_ACCEPTANCE_JSON {"case": "plugin-export", "parameters": {}, "images": [], "procedure": "test-export-plug-ins", "pdb_status": "0", "status": "FAIL"}
batch command executed successfully
INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"
(gimp:7623): Gimp-Core-WARNING **: 17:21:06.858: gimp_finalize: list of contexts not empty upon exit (2 contexts left)

stale context: (null) (of type GimpStrokeOptions)
stale context: PDB Context (of type GimpPDBContext)
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "DISPLAY": ":99",
    "GIMP_CASE": "plugin-export",
    "GIMP_CASE_RESULT": "/tmp/tester/gimp-acceptance-images/plugin-export.json",
    "GIMP_TESTS_CONFIG_FILE": "/tmp/tester/gimp-acceptance-config/batch-config.ini",
    "GIMP_TESTS_DATA_FOLDER": "/tmp/tester/gimp-full-data/",
    "GIMP_TESTS_LOG_FILE": "/tmp/tester/gimp-acceptance-images/plugin-export-framework.log",
    "PYTHONPATH": "/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins"
  }
}
```

</details>

The file procedures reported errors even though both processes returned 0.

<a id="on-5"></a>

## 5. test-sphere-v3.scm · 3 passed

Render a sphere using Script-Fu.

```sh
/usr/sbin/gimp-3.2 --no-splash --new-instance --batch-interpreter=python-fu-eval --batch 'import os;from pathlib import Path
code=Path('"'"'/bundle/gimp-api-case.py'"'"').read_text()
for case in ['"'"'sphere-default'"'"','"'"'sphere-horizontal'"'"','"'"'sphere-vertical'"'"']:
 os.environ['"'"'GIMP_CASE'"'"']=case;os.environ['"'"'GIMP_CASE_RESULT'"'"']='"'"'/tmp/tester/gimp-acceptance-images/'"'"'+case+'"'"'.json'"'"';exec(compile(code,'"'"'/bundle/gimp-api-case.py'"'"','"'"'exec'"'"'))' --quit
```

<details>
<summary>Command output · exit 0</summary>

```text

(gimp:114): Gtk-WARNING **: 03:44:52.556: Locale not supported by C library.
	Using the fallback 'C' locale.

(gimp:114): GLib-CRITICAL **: 03:44:52.835: g_file_test: assertion 'filename != NULL' failed

(gimp:114): GLib-CRITICAL **: 03:44:52.835: g_file_test: assertion 'filename != NULL' failed
Could not access portal: Error spawning command line “dbus-launch --autolaunch=1e023ed90ea648f2b1a6005560a403d6 --binary-syntax --close-stderr”: Child process exited with code 1Warning: Unknown input_id: -1 for input: surfacemap_x
Warning: Unknown input_id: -1 for input: surfacemap_x
Warning: Unknown input_id: -1 for input: surfacemap_x
Warning: Unknown input_id: -1 for input: surfacemap_x
Warning: Unknown input_id: -1 for input: surfacemap_x
Warning: Unknown input_id: -1 for input: surfacemap_x
Warning: Unknown input_id: -1 for input: surfacemap_x
Warning: Unknown input_id: -1 for input: surfacemap_x
Warning: Unknown input_id: -1 for input: surfacemap_x
Warning: Unknown input_id: -1 for input: surfacemap_x
Warning: Unknown input_id: -1 for input: surfacemap_x
Warning: Unknown input_id: -1 for input: surfacemap_x

(spyro-plus.py:136): Gtk-WARNING **: 03:44:55.848: Locale not supported by C library.
	Using the fallback 'C' locale.

(python-console.py:148): Gtk-WARNING **: 03:44:57.233: Locale not supported by C library.
	Using the fallback 'C' locale.

(histogram-export.py:174): Gtk-WARNING **: 03:45:02.037: Locale not supported by C library.
	Using the fallback 'C' locale.
env: 'gjs': No such file or directory
/usr/sbin/gimp-3.2: LibGimpBase-WARNING: gimp: gimp_wire_read(): unexpected EOF

(goat-exercise-py3.py:275): Gtk-WARNING **: 03:45:10.243: Locale not supported by C library.
	Using the fallback 'C' locale.
gui_dbus_name_lost: connection to the bus cannot be established.
GIMP_ACCEPTANCE_JSON {"case": "sphere-default", "parameters": {"adjustment": 100, "adjustment-2": 45.0, "toggle": true, "option": 0, "background": "white", "sphere-color": "red", "font": "DejaVu Sans Book"}, "images": [{"file": "/tmp/tester/gimp-acceptance-images/sphere-default-0.png", "width": 375, "height": 250, "export_status": "3", "procedure_succeeded": true}], "procedure": "script-fu-test-sphere-v3", "available_font_names": ["Monospace", "Monospace Bold", "Monospace Bold Italic", "Monospace Italic", "Sans-serif", "Sans-serif Bold", "Sans-serif Bold Italic", "Sans-serif Italic", "Serif", "Serif Bold", "Serif Bold Italic", "Serif Italic", "DejaVu Math TeX Gyre Regular", "DejaVu Sans Bold", "DejaVu Sans Bold Oblique", "DejaVu Sans Book", "DejaVu Sans Condensed", "DejaVu Sans Condensed Bold", "DejaVu Sans Condensed Bold Oblique", "DejaVu Sans Condensed Oblique", "DejaVu Sans ExtraLight", "DejaVu Sans Mono Bold", "DejaVu Sans Mono Bold Oblique", "DejaVu Sans Mono Book", "DejaVu Sans Mono Oblique", "DejaVu Sans Oblique", "DejaVu Serif Bold", "DejaVu Serif Bold Italic", "DejaVu Serif Book", "DejaVu Serif Condensed", "DejaVu Serif Condensed Bold", "DejaVu Serif Condensed Bold Italic", "DejaVu Serif Condensed Italic", "DejaVu Serif Italic"], "pdb_status": "3", "expected_dimensions": [375, 250], "status": "PASS"}

(file-png:323): LibGimp-WARNING **: 03:45:21.170: file-png: gimp_flush(): error: Broken pipe
GIMP_ACCEPTANCE_JSON {"case": "sphere-horizontal", "parameters": {"adjustment": 100, "adjustment-2": 0.0, "toggle": false, "option": 0, "background": "white", "sphere-color": "red", "font": "DejaVu Sans Book"}, "images": [{"file": "/tmp/tester/gimp-acceptance-images/sphere-horizontal-0.png", "width": 375, "height": 250, "export_status": "3", "procedure_succeeded": true}], "procedure": "script-fu-test-sphere-v3", "available_font_names": ["Monospace", "Monospace Bold", "Monospace Bold Italic", "Monospace Italic", "Sans-serif", "Sans-serif Bold", "Sans-serif Bold Italic", "Sans-serif Italic", "Serif", "Serif Bold", "Serif Bold Italic", "Serif Italic", "DejaVu Math TeX Gyre Regular", "DejaVu Sans Bold", "DejaVu Sans Bold Oblique", "DejaVu Sans Book", "DejaVu Sans Condensed", "DejaVu Sans Condensed Bold", "DejaVu Sans Condensed Bold Oblique", "DejaVu Sans Condensed Oblique", "DejaVu Sans ExtraLight", "DejaVu Sans Mono Bold", "DejaVu Sans Mono Bold Oblique", "DejaVu Sans Mono Book", "DejaVu Sans Mono Oblique", "DejaVu Sans Oblique", "DejaVu Serif Bold", "DejaVu Serif Bold Italic", "DejaVu Serif Book", "DejaVu Serif Condensed", "DejaVu Serif Condensed Bold", "DejaVu Serif Condensed Bold Italic", "DejaVu Serif Condensed Italic", "DejaVu Serif Italic"], "pdb_status": "3", "expected_dimensions": [375, 250], "status": "PASS"}
GIMP_ACCEPTANCE_JSON {"case": "sphere-vertical", "parameters": {"adjustment": 100, "adjustment-2": 180.0, "toggle": false, "option": 1, "background": "white", "sphere-color": "red", "font": "DejaVu Sans Book"}, "images": [{"file": "/tmp/tester/gimp-acceptance-images/sphere-vertical-0.png", "width": 250, "height": 375, "export_status": "3", "procedure_succeeded": true}], "procedure": "script-fu-test-sphere-v3", "available_font_names": ["Monospace", "Monospace Bold", "Monospace Bold Italic", "Monospace Italic", "Sans-serif", "Sans-serif Bold", "Sans-serif Bold Italic", "Sans-serif Italic", "Serif", "Serif Bold", "Serif Bold Italic", "Serif Italic", "DejaVu Math TeX Gyre Regular", "DejaVu Sans Bold", "DejaVu Sans Bold Oblique", "DejaVu Sans Book", "DejaVu Sans Condensed", "DejaVu Sans Condensed Bold", "DejaVu Sans Condensed Bold Oblique", "DejaVu Sans Condensed Oblique", "DejaVu Sans ExtraLight", "DejaVu Sans Mono Bold", "DejaVu Sans Mono Bold Oblique", "DejaVu Sans Mono Book", "DejaVu Sans Mono Oblique", "DejaVu Sans Oblique", "DejaVu Serif Bold", "DejaVu Serif Bold Italic", "DejaVu Serif Book", "DejaVu Serif Condensed", "DejaVu Serif Condensed Bold", "DejaVu Serif Condensed Bold Italic", "DejaVu Serif Condensed Italic", "DejaVu Serif Italic"], "pdb_status": "3", "expected_dimensions": [250, 375], "status": "PASS"}
batch command executed successfully
/usr/sbin/gimp-3.2: Gimp-Widgets-CRITICAL: gimp_device_info_save_tool: assertion 'GIMP_IS_DEVICE_INFO (info)' failed
INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"
(gimp:114): Gimp-Core-WARNING **: 03:45:22.520: gimp_finalize: list of contexts not empty upon exit (4 contexts left)

stale context: (null) (of type GimpStrokeOptions)
stale context: (null) (of type GimpFillOptions)
stale context: (null) (of type GimpStrokeOptions)
stale context: (null) (of type GimpFillOptions)
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "DISPLAY": ":99"
  }
}
```

</details>

| Case | Result |
|---|---|
| `sphere-default` | PASS |
| `sphere-horizontal` | PASS |
| `sphere-vertical` | PASS |
