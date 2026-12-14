# Manual interaction required — riscv64 / tests ON

[All results](tests.md) · [Profile overview](README.md)

| Test / suite | Attempt | Command / parameters | Exit | Result / reason |
|---|---|---|---|---|
| [<code>/usr/libexec/installed-tests/dbus/manual-authz</code>](#entry-1) | Not executed | <code>/usr/libexec/installed-tests/dbus/manual-authz</code> | — | Upstream manual D-Bus integration diagnostic requires the upstream infinite authorization server has no finite self-check; clients with selected distinct UIDs, an authorization-policy scenario and an external allow/deny oracle are required. |

---

<a id="entry-1"></a>

## manual-authz

- File / descriptor: <code>/usr/libexec/installed-tests/dbus/manual-authz</code>
- Final result: **Manual interaction required**
- Attempt: Not executed
- Recorded exit code: not applicable

Upstream manual D-Bus integration diagnostic requires the upstream infinite authorization server has no finite self-check; clients with selected distinct UIDs, an authorization-policy scenario and an external allow/deny oracle are required.

Prerequisites / supplied fixture requirements:

- the upstream infinite authorization server has no finite self-check; clients with selected distinct UIDs, an authorization-policy scenario and an external allow/deny oracle are required
- the ordinary session regression descriptors run separately with their own fixtures

Recorded candidate command (not executed for this result):

```sh
/usr/libexec/installed-tests/dbus/manual-authz
```

No process output exists for this entry because the required scenario was not executed.
