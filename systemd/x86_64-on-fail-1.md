# systemd · x86_64 · ON · FAIL

[Return to the architecture report](x86_64-commands-and-output.md) · [Scripts and logs](appendix.md)

| Test item | Cases | Outcomes |
|---|---:|---|
| [<code>test-shift-uid</code>](#on-423) | — | — |
| [<code>test-hostname-setup</code>](#on-580) | — | — |

<a id="on-423"></a>

### 423. test-shift-uid

**FAIL** · exit 1 · E1 · UID 0 · <code>entry-00422.log</code>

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

Required fixture/environment: a disposable file tree and user namespace mapping covering both original and shifted UID/GID ranges; this rootless namespace cannot chown to an additional shifted range.

<a id="on-580"></a>

### 580. test-hostname-setup

**FAIL** · exit -6 · E1 · UID 0 · <code>entry-00579.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-hostname-setup
```

The process did not complete successfully. See the diagnostic output.
