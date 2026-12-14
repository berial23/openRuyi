# Failed — riscv64 / tests ON

[All results](tests.md) · [Profile overview](README.md)

| Test / suite | Attempt | Command / parameters | Exit | Result / reason |
|---|---|---|---|---|
| [<code>/usr/share/installed-tests/pipewire-0.3/spa-benchmark-aec.test</code>](#entry-1) | Executed | <code>/usr/libexec/installed-tests/pipewire-0.3/spa-benchmark-aec</code> | 254 | The benchmark hardcodes the WebRTC AEC plugin, which the unchanged SPEC disables; the plugin is absent from the RPM. Its installed descriptor also omits the required audio-file arguments. |

---

<a id="entry-1"></a>

## spa-benchmark-aec.test

- File / descriptor: <code>/usr/share/installed-tests/pipewire-0.3/spa-benchmark-aec.test</code>
- Final result: **Failed**
- Attempt: Executed
- Recorded exit code: 254
- Execution UID: 2000

The benchmark hardcodes the WebRTC AEC plugin, which the unchanged SPEC disables; the plugin is absent from the RPM. Its installed descriptor also omits the required audio-file arguments.

Recorded command and arguments:

```sh
/usr/libexec/installed-tests/pipewire-0.3/spa-benchmark-aec
```

Installed descriptor fields:

```json
{
  "type": "session",
  "exec": "/usr/libexec/installed-tests/pipewire-0.3/spa-benchmark-aec"
}
```

Key recorded output (1 total output lines):

```text
can't load /usr/lib64/spa-0.2/aec/libspa-aec-webrtc.so: /usr/lib64/spa-0.2/aec/libspa-aec-webrtc.so: cannot open shared object file: No such file or directory
```

Original output member: <code>runtime/entry-00020.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.
