# systemd · x86_64 · FAIL · 1–2

Only program outcomes were recorded.

<a id="on-423"></a>

## 423. test-shift-uid · FAIL

```sh
python3 -c 'import os,pathlib,stat,subprocess,sys
root=pathlib.Path('"'"'/tmp/tester/uid-shift-fixture'"'"');root.mkdir();payload=root/'"'"'payload'"'"';payload.write_bytes(b'"'"'private uid fixture\n'"'"');os.chown(payload,1,2);payload.chmod(0o6751)
directory=root/'"'"'nested'"'"';directory.mkdir();os.chown(directory,3,4)
link=root/'"'"'link'"'"';link.symlink_to('"'"'payload'"'"');os.lchown(link,5,6)
paths=[root,payload,directory,link];before={str(p):(p.lstat().st_uid,p.lstat().st_gid,stat.S_IMODE(p.lstat().st_mode)) for p in paths}
for shift in [65536,0]:
 subprocess.run([sys.argv[1],str(root),str(shift),'"'"'65536'"'"'],check=True)
 for p in paths:
  st=p.lstat();uid,gid,mode=before[str(p)];assert (st.st_uid,st.st_gid)==(uid+shift,gid+shift);assert stat.S_IMODE(st.st_mode)==mode
 assert payload.read_bytes()==b'"'"'private uid fixture\n'"'"' and os.readlink(link)=='"'"'payload'"'"'
 print('"'"'verified ownership, modes, payload and symlink'"'"',shift,flush=True)
' /usr/lib/systemd/tests/unit-tests/manual/test-shift-uid
```

<details>
<summary>Command output · exit 1</summary>

```text
Failed to mark '/tmp/tester/uid-shift-fixture' as busy, ignoring: Invalid argument
Failed to recursively patch UID/GID of '/tmp/tester/uid-shift-fixture': Invalid argument
Failed to patch directory tree: Invalid argument
Traceback (most recent call last):
  File "<string>", line 7, in <module>
    subprocess.run([sys.argv[1],str(root),str(shift),'65536'],check=True)
    ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.15/subprocess.py", line 692, in run
    raise CalledProcessError(retcode, process.args,
                             output=stdout, stderr=stderr)
subprocess.CalledProcessError: Command ['/usr/lib/systemd/tests/unit-tests/manual/test-shift-uid', '/tmp/tester/uid-shift-fixture', '65536', '65536'] returned non-zero exit status 1.
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

The recursive UID/GID change returned Invalid argument.

<a id="on-580"></a>

## 580. test-hostname-setup · FAIL

```sh
/usr/lib/systemd/tests/unit-tests/test-hostname-setup
```

<details>
<summary>Command output · exit -6</summary>

```text
/* test_pidref_gethostname_full */
Skipping PR_SET_MM, as we don't have privileges.
src/test/test-hostname-setup.c:293: Assertion failed: Expected "unshare(CLONE_NEWUTS)" to succeed, but got errno: 1/EPERM
Successfully forked off '(test-pidref-gethostname)' as PID 1119.
src/test/test-hostname-setup.c:303: Assertion failed: Expected "read(fds[0], &x, 1) == 1", but 0 != 1
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

The child process failed to create a namespace. The subsequent pipe assertion also failed.
