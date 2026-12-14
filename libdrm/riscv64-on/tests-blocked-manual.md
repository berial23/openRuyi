# Manual interaction required — riscv64 / tests ON

[All results](tests.md) · [Profile overview](README.md)

| Test / suite | Attempt | Command / parameters | Exit | Result / reason |
|---|---|---|---|---|
| [<code>/usr/bin/proptest</code>](#entry-1) | Not executed | <code>/usr/bin/proptest</code> | — | Property mutation test needs an operator-selected DRM object/property/value and an exclusive disposable display configuration. |

---

<a id="entry-1"></a>

## proptest

- File / descriptor: <code>/usr/bin/proptest</code>
- Final result: **Manual interaction required**
- Attempt: Not executed
- Recorded exit code: not applicable

Property mutation test needs an operator-selected DRM object/property/value and an exclusive disposable display configuration.

Prerequisites / supplied fixture requirements:

- DRM object ID, property ID and valid property value for the selected connector/CRTC
- exclusive display access and observation of the requested change

Recorded candidate command (not executed for this result):

```sh
/usr/bin/proptest
```

No process output exists for this entry because the required scenario was not executed.
