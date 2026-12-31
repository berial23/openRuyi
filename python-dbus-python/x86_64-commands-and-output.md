# python-dbus-python · x86_64 · Record some test commands, actual outputs and results

**Installed tests** · With the switch on, `BuildOption(conf)` passes `-Dtests=enabled` and `-Dinstalled_tests=true` to Meson, which installs the Python D-Bus tests.

| Arch | `%bcond tests` | Entries | Cases | Passed | Skipped | Failed |
|---|---|---:|---:|---:|---:|---:|
| x86_64 | 0 (off) | 0 | – | – | – | – |
| x86_64 | 1 (on) | 8 | 12 | 11 | 1 | 0 |
| riscv64 | 0 (off) | 0 | – | – | – | – |
| riscv64 | 1 (on) | 8 | 12 | 11 | 1 | 0 |

All eight entries passed on both architectures. Upstream skips the repeated-import test because of [dbus-python issue 55](https://gitlab.freedesktop.org/dbus/dbus-python/-/issues/55).

[Build and installation logs](appendix.md)

<a id="x86_64-off"></a>

<a id="x86_64-on"></a>

<a id="on-1"></a>

## 1. run-test.sh.test · 5 passed

Run the installed Python D-Bus test driver.

```sh
env PYTHON=/usr/bin/python3 DBUS_TOP_SRCDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests DBUS_TOP_BUILDDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests /bin/dbus-run-session --config-file=/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/tmp-session-bus.conf -- /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/run-test.sh
```

<details>
<summary>Command output · exit 0</summary>

```text
# DBUS_TOP_SRCDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests
# DBUS_TOP_BUILDDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests
# PYTHONPATH=
# PYTHON=/usr/bin/python3
# running cross-test (for better diagnostics use mjj29's dbus-test)
dbus-daemon[61]: [session uid=2000 pid=61 pidfd=5] Connection :1.0 (uid=2000 pid=65 comm="dbus-monitor" label="unconfined_u:unconfined_r:spc_t:s0") became a monitor.
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/cross-test-server.py:35: DeprecationWarning: Importing dbus.glib to use the GLib main loop with dbus-python is deprecated.
Instead, use this sequence:

    from dbus.mainloop.glib import DBusGMainLoop

    DBusGMainLoop(set_as_default=True)

  import dbus.glib
INFO:cross-test-server:running...
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/cross-test-client.py:38: DeprecationWarning: Importing dbus.glib to use the GLib main loop with dbus-python is deprecated.
Instead, use this sequence:

    from dbus.mainloop.glib import DBusGMainLoop

    DBusGMainLoop(set_as_default=True)

  import dbus.glib
INFO:cross-test-client:running...
INFO:cross-test-server:Sum of dbus.Array([dbus.Byte(1), dbus.Byte(2), dbus.Byte(3)], signature=dbus.Signature('y')) is 6
INFO:cross-test-server:Sum of dbus.Array([dbus.Byte(1), dbus.Byte(2), dbus.Byte(3)], signature=dbus.Signature('y')) is 6
INFO:cross-test-server:Sum of dbus.Array([dbus.Byte(1), dbus.Byte(2), dbus.Byte(3)], signature=dbus.Signature('y')) is 6
INFO:cross-test-server:Sum of dbus.Array([dbus.Byte(1), dbus.Byte(2), dbus.Byte(3)], signature=dbus.Signature('y')) is 6
INFO:cross-test-server:Sum of dbus.Array([dbus.Int32(1), dbus.Int32(2), dbus.Int32(3)], signature=dbus.Signature('i')) is 6
INFO:cross-test-server:Sum of dbus.Array([dbus.Int32(1), dbus.Int32(2), dbus.Int32(3)], signature=dbus.Signature('i')) is 6
INFO:cross-test-client:Binding signal handler for Triggered
INFO:cross-test-client:method/signal: Triggering signal
INFO:cross-test-server:method/signal: client wants me to emit Triggered(dbus.UInt64(42)) from dbus.String('/Where/Ever')
INFO:cross-test-server:method/signal: Emitting Triggered(dbus.UInt64(42)) from dbus.String('/Where/Ever')
INFO:cross-test-server:method/signal: Emitted Triggered
INFO:cross-test-server:method/signal: Sent reply for Tests.Trigger()
INFO:cross-test-client:method/signal: Triggered(dbus.UInt64(42)) by dbus.ObjectPath('/Where/Ever')
INFO:cross-test-client:method/signal: Trigger() returned
INFO:cross-test-client:signal/callback: Emitting signal to trigger callback
INFO:cross-test-client:signal/callback: Emitting signal returned
INFO:cross-test-server:signal/callback: Triggered by client (:1.3:/Test): (dbus.UInt16(42),dbus.Double(23.0))
INFO:cross-test-client:signal/callback: Response received (dbus.UInt16(42),dbus.Double(23.0))
INFO:cross-test-client:asking server to Exit
INFO:cross-test-server:signal/callback: Sent Response
INFO:cross-test-server:client wants me to Exit
INFO:cross-test-server:will quit when idle
INFO:cross-test-client:server says it will exit
INFO:cross-test-server:main loop exited.
INFO:cross-test-client:main loop exited.
# test-client exit status: 0
ok 1 - cross-test-client produced some output
ok 2 - cross-test-server produced some output
ok 3 - cross-test client reported no failures
ok 4 - cross-test server reported no untested functions
# waiting for cross-test server to exit
ok 5 - cross-test server: exit status 0
# ==== client log ====
#    org.freedesktop.DBus.Binding.SingleTests.Sum pass
#    org.freedesktop.DBus.Binding.SingleTests.Sum pass
#    org.freedesktop.DBus.Binding.SingleTests.Sum pass
#    org.freedesktop.DBus.Binding.SingleTests.Sum pass
#    org.freedesktop.DBus.Binding.Tests.Identity pass
#    org.freedesktop.DBus.Binding.Tests.Identity pass
#    org.freedesktop.DBus.Binding.Tests.Identity pass
#    org.freedesktop.DBus.Binding.Tests.Identity pass
#    org.freedesktop.DBus.Binding.Tests.Identity pass
#    org.freedesktop.DBus.Binding.Tests.Identity pass
#    org.freedesktop.DBus.Binding.Tests.Identity pass
#    org.freedesktop.DBus.Binding.Tests.Identity pass
#    org.freedesktop.DBus.Binding.Tests.Identity pass
#    org.freedesktop.DBus.Binding.Tests.IdentityByte pass
#    org.freedesktop.DBus.Binding.Tests.IdentityByte pass
#    org.freedesktop.DBus.Binding.Tests.IdentityByte pass
#    org.freedesktop.DBus.Binding.Tests.IdentityBool pass
#    org.freedesktop.DBus.Binding.Tests.IdentityBool pass
#    org.freedesktop.DBus.Binding.Tests.IdentityInt16 pass
#    org.freedesktop.DBus.Binding.Tests.IdentityInt16 pass
#    org.freedesktop.DBus.Binding.Tests.IdentityInt16 pass
#    org.freedesktop.DBus.Binding.Tests.IdentityInt16 pass
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt16 pass
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt16 pass
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt16 pass
#    org.freedesktop.DBus.Binding.Tests.IdentityInt32 pass
#    org.freedesktop.DBus.Binding.Tests.IdentityInt32 pass
#    org.freedesktop.DBus.Binding.Tests.IdentityInt32 pass
#    org.freedesktop.DBus.Binding.Tests.IdentityInt32 pass
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt32 pass
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt32 pass
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt32 pass
#    org.freedesktop.DBus.Binding.Tests.IdentityInt64 pass
#    org.freedesktop.DBus.Binding.Tests.IdentityInt64 pass
#    org.freedesktop.DBus.Binding.Tests.IdentityInt64 pass
#    org.freedesktop.DBus.Binding.Tests.IdentityInt64 pass
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt64 pass
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt64 pass
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt64 pass
#    org.freedesktop.DBus.Binding.Tests.IdentityDouble pass
#    org.freedesktop.DBus.Binding.Tests.IdentityString pass
#    org.freedesktop.DBus.Binding.Tests.IdentityString pass
#    org.freedesktop.DBus.Binding.Tests.IdentityString pass
#    org.freedesktop.DBus.Binding.Tests.IdentityString pass
#    org.freedesktop.DBus.Binding.Tests.IdentityByte pass
#    org.freedesktop.DBus.Binding.Tests.IdentityBool pass
#    org.freedesktop.DBus.Binding.Tests.IdentityInt16 pass
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt16 pass
#    org.freedesktop.DBus.Binding.Tests.IdentityInt32 pass
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt32 pass
#    org.freedesktop.DBus.Binding.Tests.IdentityInt64 pass
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt64 pass
#    org.freedesktop.DBus.Binding.Tests.IdentityDouble pass
#    org.freedesktop.DBus.Binding.Tests.IdentityArray pass
#    org.freedesktop.DBus.Binding.Tests.IdentityArray pass
#    org.freedesktop.DBus.Binding.Tests.IdentityArray pass
#    org.freedesktop.DBus.Binding.Tests.IdentityArray pass
#    org.freedesktop.DBus.Binding.Tests.IdentityArray pass
#    org.freedesktop.DBus.Binding.Tests.IdentityArray pass
#    org.freedesktop.DBus.Binding.Tests.IdentityByteArray pass
#    org.freedesktop.DBus.Binding.Tests.IdentityByteArray pass
#    org.freedesktop.DBus.Binding.Tests.IdentityBoolArray pass
#    org.freedesktop.DBus.Binding.Tests.IdentityBoolArray pass
#    org.freedesktop.DBus.Binding.Tests.IdentityInt16Array pass
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt16Array pass
#    org.freedesktop.DBus.Binding.Tests.IdentityInt32Array pass
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt32Array pass
#    org.freedesktop.DBus.Binding.Tests.IdentityInt64Array pass
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt64Array pass
#    org.freedesktop.DBus.Binding.Tests.IdentityInt16Array pass
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt16Array pass
#    org.freedesktop.DBus.Binding.Tests.IdentityInt32Array pass
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt32Array pass
#    org.freedesktop.DBus.Binding.Tests.IdentityInt64Array pass
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt64Array pass
#    org.freedesktop.DBus.Binding.Tests.IdentityDoubleArray pass
#    org.freedesktop.DBus.Binding.Tests.IdentityDoubleArray pass
#    org.freedesktop.DBus.Binding.Tests.IdentityStringArray pass
#    org.freedesktop.DBus.Binding.Tests.Sum pass
#    org.freedesktop.DBus.Binding.Tests.Sum pass
#    org.freedesktop.DBus.Binding.Tests.InvertMapping pass
#    org.freedesktop.DBus.Binding.Tests.DeStruct pass
#    org.freedesktop.DBus.Binding.Tests.Primitize pass
#    org.freedesktop.DBus.Binding.Tests.Primitize pass
#    org.freedesktop.DBus.Binding.Tests.Primitize pass
#    org.freedesktop.DBus.Binding.Tests.Primitize pass
#    org.freedesktop.DBus.Binding.Tests.Invert pass
#    org.freedesktop.DBus.Binding.Tests.Invert pass
#    org.freedesktop.DBus.Binding.Tests.Invert pass
#    org.freedesktop.DBus.Binding.Tests.Invert pass
#    org.freedesktop.DBus.Binding.Tests.Trigger pass
#    org.freedesktop.DBus.Binding.TestSignals.Trigger pass
# ==== end ====
# ==== server log ====
#    org.freedesktop.DBus.Binding.SingleTests.Sum ok
#    org.freedesktop.DBus.Binding.SingleTests.Sum ok
#    org.freedesktop.DBus.Binding.SingleTests.Sum ok
#    org.freedesktop.DBus.Binding.SingleTests.Sum ok
#    org.freedesktop.DBus.Binding.Tests.Identity ok
#    org.freedesktop.DBus.Binding.Tests.Identity ok
#    org.freedesktop.DBus.Binding.Tests.Identity ok
#    org.freedesktop.DBus.Binding.Tests.Identity ok
#    org.freedesktop.DBus.Binding.Tests.Identity ok
#    org.freedesktop.DBus.Binding.Tests.Identity ok
#    org.freedesktop.DBus.Binding.Tests.Identity ok
#    org.freedesktop.DBus.Binding.Tests.Identity ok
#    org.freedesktop.DBus.Binding.Tests.Identity ok
#    org.freedesktop.DBus.Binding.Tests.IdentityByte ok
#    org.freedesktop.DBus.Binding.Tests.IdentityByte ok
#    org.freedesktop.DBus.Binding.Tests.IdentityByte ok
#    org.freedesktop.DBus.Binding.Tests.IdentityBool ok
#    org.freedesktop.DBus.Binding.Tests.IdentityBool ok
#    org.freedesktop.DBus.Binding.Tests.IdentityInt16 ok
#    org.freedesktop.DBus.Binding.Tests.IdentityInt16 ok
#    org.freedesktop.DBus.Binding.Tests.IdentityInt16 ok
#    org.freedesktop.DBus.Binding.Tests.IdentityInt16 ok
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt16 ok
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt16 ok
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt16 ok
#    org.freedesktop.DBus.Binding.Tests.IdentityInt32 ok
#    org.freedesktop.DBus.Binding.Tests.IdentityInt32 ok
#    org.freedesktop.DBus.Binding.Tests.IdentityInt32 ok
#    org.freedesktop.DBus.Binding.Tests.IdentityInt32 ok
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt32 ok
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt32 ok
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt32 ok
#    org.freedesktop.DBus.Binding.Tests.IdentityInt64 ok
#    org.freedesktop.DBus.Binding.Tests.IdentityInt64 ok
#    org.freedesktop.DBus.Binding.Tests.IdentityInt64 ok
#    org.freedesktop.DBus.Binding.Tests.IdentityInt64 ok
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt64 ok
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt64 ok
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt64 ok
#    org.freedesktop.DBus.Binding.Tests.IdentityDouble ok
#    org.freedesktop.DBus.Binding.Tests.IdentityString ok
#    org.freedesktop.DBus.Binding.Tests.IdentityString ok
#    org.freedesktop.DBus.Binding.Tests.IdentityString ok
#    org.freedesktop.DBus.Binding.Tests.IdentityString ok
#    org.freedesktop.DBus.Binding.Tests.IdentityByte ok
#    org.freedesktop.DBus.Binding.Tests.IdentityBool ok
#    org.freedesktop.DBus.Binding.Tests.IdentityInt16 ok
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt16 ok
#    org.freedesktop.DBus.Binding.Tests.IdentityInt32 ok
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt32 ok
#    org.freedesktop.DBus.Binding.Tests.IdentityInt64 ok
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt64 ok
#    org.freedesktop.DBus.Binding.Tests.IdentityDouble ok
#    org.freedesktop.DBus.Binding.Tests.IdentityArray ok
#    org.freedesktop.DBus.Binding.Tests.IdentityArray ok
#    org.freedesktop.DBus.Binding.Tests.IdentityArray ok
#    org.freedesktop.DBus.Binding.Tests.IdentityArray ok
#    org.freedesktop.DBus.Binding.Tests.IdentityArray ok
#    org.freedesktop.DBus.Binding.Tests.IdentityArray ok
#    org.freedesktop.DBus.Binding.Tests.IdentityByteArray ok
#    org.freedesktop.DBus.Binding.Tests.IdentityByteArray ok
#    org.freedesktop.DBus.Binding.Tests.IdentityBoolArray ok
#    org.freedesktop.DBus.Binding.Tests.IdentityBoolArray ok
#    org.freedesktop.DBus.Binding.Tests.IdentityInt16Array ok
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt16Array ok
#    org.freedesktop.DBus.Binding.Tests.IdentityInt32Array ok
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt32Array ok
#    org.freedesktop.DBus.Binding.Tests.IdentityInt64Array ok
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt64Array ok
#    org.freedesktop.DBus.Binding.Tests.IdentityInt16Array ok
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt16Array ok
#    org.freedesktop.DBus.Binding.Tests.IdentityInt32Array ok
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt32Array ok
#    org.freedesktop.DBus.Binding.Tests.IdentityInt64Array ok
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt64Array ok
#    org.freedesktop.DBus.Binding.Tests.IdentityDoubleArray ok
#    org.freedesktop.DBus.Binding.Tests.IdentityDoubleArray ok
#    org.freedesktop.DBus.Binding.Tests.IdentityStringArray ok
#    org.freedesktop.DBus.Binding.Tests.Sum ok
#    org.freedesktop.DBus.Binding.Tests.Sum ok
#    org.freedesktop.DBus.Binding.Tests.InvertMapping ok
#    org.freedesktop.DBus.Binding.Tests.DeStruct ok
#    org.freedesktop.DBus.Binding.Tests.Primitize ok
#    org.freedesktop.DBus.Binding.Tests.Primitize ok
#    org.freedesktop.DBus.Binding.Tests.Primitize ok
#    org.freedesktop.DBus.Binding.Tests.Primitize ok
#    org.freedesktop.DBus.Binding.Tests.Invert ok
#    org.freedesktop.DBus.Binding.Tests.Invert ok
#    org.freedesktop.DBus.Binding.Tests.Invert ok
#    org.freedesktop.DBus.Binding.Tests.Invert ok
#    org.freedesktop.DBus.Binding.Tests.Trigger ok
#    org.freedesktop.DBus.Binding.TestSignals.Trigger ok
#    org.freedesktop.DBus.Binding.Tests.Exit ok
# ==== end ====
1..5
```

</details>

| Case | Result |
|---|---|
| `cross-test-client produced some output` | PASS |
| `cross-test-server produced some output` | PASS |
| `cross-test client reported no failures` | PASS |
| `cross-test server reported no untested functions` | PASS |
| `cross-test server: exit status 0` | PASS |

<a id="on-2"></a>

## 2. test-client.py.test · 1 passed

Call D-Bus services from a Python client.

```sh
env PYTHON=/usr/bin/python3 DBUS_TOP_SRCDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests DBUS_TOP_BUILDDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests /bin/dbus-run-session --config-file=/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/tmp-session-bus.conf -- /usr/bin/python3 /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-client.py
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-client.py:38: DeprecationWarning: Importing dbus.glib to use the GLib main loop with dbus-python is deprecated.
Instead, use this sequence:

    from dbus.mainloop.glib import DBusGMainLoop

    DBusGMainLoop(set_as_default=True)

  import dbus.glib
dbus-daemon[82]: [session uid=2000 pid=82 pidfd=5] Activating service name='org.freedesktop.DBus.TestSuitePythonService' requested by ':1.0' (uid=2000 pid=83 comm="/usr/bin/python3 /usr/lib64/python3.15/site-packag" label="unconfined_u:unconfined_r:spc_t:s0")
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-service.py:50: DeprecationWarning: Importing dbus.glib to use the GLib main loop with dbus-python is deprecated.
Instead, use this sequence:

    from dbus.mainloop.glib import DBusGMainLoop

    DBusGMainLoop(set_as_default=True)

  import dbus.glib
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-service.py:116: DeprecationWarning: dbus.service.signal::path_keyword has been deprecated since dbus-python 0.82.0, and will not work on objects that support multiple object paths
  @dbus.service.signal(IFACE, signature='ss', path_keyword='path')
INFO:test-service:entering main
INFO:test-service:getting session bus
INFO:test-service:getting bus name org.freedesktop.DBus.TestSuitePythonService
dbus-daemon[82]: [session uid=2000 pid=82 pidfd=5] Successfully activated service 'org.freedesktop.DBus.TestSuitePythonService'
INFO:test-service:making TestObject
INFO:test-service:making TestGObject
INFO:test-service:making Fallback
INFO:test-service:creating mainloop
INFO:test-service:running
./usr/lib64/python3.15/site-packages/gi/events.py:803: DeprecationWarning: 'asyncio.AbstractEventLoopPolicy' is deprecated and slated for removal in Python 3.16
  AbstractEventLoopPolicy = getattr(asyncio, "AbstractEventLoopPolicy", object)
/usr/lib64/python3.15/site-packages/gi/events.py:890: DeprecationWarning: 'asyncio.get_event_loop_policy' is deprecated and slated for removal in Python 3.16
  if not isinstance(_get_event_loop_policy(), GLibEventLoopPolicy):
........................./usr/lib64/python3.15/site-packages/gi/events.py:890: DeprecationWarning: 'asyncio.get_event_loop_policy' is deprecated and slated for removal in Python 3.16
  if not isinstance(_get_event_loop_policy(), GLibEventLoopPolicy):
....ERROR:dbus.service:Unable to append (('', ''),) to message with signature s: <class 'TypeError'>: Expected a string or unicode object
ERROR:dbus.service:Unable to append (('', '', ''),) to message with signature s: <class 'TypeError'>: Expected a string or unicode object
ERROR:dbus.service:Unable to append ([],) to message with signature s: <class 'TypeError'>: Expected a string or unicode object
ERROR:dbus.service:Unable to append ({},) to message with signature s: <class 'TypeError'>: Expected a string or unicode object
ERROR:dbus.service:Unable to append (['', ''],) to message with signature s: <class 'TypeError'>: Expected a string or unicode object
ERROR:dbus.service:Unable to append (['', '', ''],) to message with signature s: <class 'TypeError'>: Expected a string or unicode object
INFO:test-service:Emitting SignalOneString with ('',)
INFO:test-service:SignalOneString('')
INFO:test-service:Emitting SignalOneString with (('', ''),)
INFO:test-service:SignalOneString(('', ''))
INFO:test-service:Emitting SignalOneString with (('', '', ''),)
INFO:test-service:SignalOneString(('', '', ''))
INFO:test-service:Emitting SignalOneString with ([],)
INFO:test-service:SignalOneString([])
INFO:test-service:Emitting SignalOneString with ({},)
INFO:test-service:SignalOneString({})
INFO:test-service:Emitting SignalOneString with (['', ''],)
INFO:test-service:SignalOneString(['', ''])
INFO:test-service:Emitting SignalOneString with (['', '', ''],)
INFO:test-service:SignalOneString(['', '', ''])
ERROR:dbus.service:Unable to append () to message with signature ss: <class 'TypeError'>: More items found in D-Bus signature than in Python arguments
ERROR:dbus.service:Unable to append ('', '', '') to message with signature ss: <class 'TypeError'>: Fewer items found in D-Bus signature than in Python arguments
ERROR:dbus.service:Unable to append () to message with signature ss: <class 'TypeError'>: More items found in D-Bus signature than in Python arguments
ERROR:dbus.service:Unable to append ('', '', '') to message with signature ss: <class 'TypeError'>: Fewer items found in D-Bus signature than in Python arguments
INFO:test-service:Emitting SignalTwoStrings with ('',)
INFO:test-service:Emitting SignalTwoStrings with ('', '')
INFO:test-service:SignalTwoStrings('', '')
INFO:test-service:Emitting SignalTwoStrings with (('', '', ''),)
INFO:test-service:Emitting SignalTwoStrings with ([],)
INFO:test-service:Emitting SignalTwoStrings with ({},)
INFO:test-service:Emitting SignalTwoStrings with ('', '')
INFO:test-service:SignalTwoStrings('', '')
INFO:test-service:Emitting SignalTwoStrings with (['', '', ''],)
INFO:test-service:ReturnStruct(dbus.UInt32(0)) -> ''
ERROR:dbus.service:Unable to append ('',) to message with signature (ss): <class 'TypeError'>: More items found in struct's D-Bus signature than in Python arguments 
INFO:test-service:ReturnStruct(dbus.UInt32(1)) -> ('', '')
INFO:test-service:ReturnStruct(dbus.UInt32(2)) -> ('', '', '')
ERROR:dbus.service:Unable to append (('', '', ''),) to message with signature (ss): <class 'TypeError'>: Fewer items found in struct's D-Bus signature than in Python arguments 
INFO:test-service:ReturnStruct(dbus.UInt32(3)) -> []
ERROR:dbus.service:Unable to append ([],) to message with signature (ss): <class 'TypeError'>: More items found in struct's D-Bus signature than in Python arguments 
INFO:test-service:ReturnStruct(dbus.UInt32(4)) -> {}
ERROR:dbus.service:Unable to append ({},) to message with signature (ss): <class 'TypeError'>: More items found in struct's D-Bus signature than in Python arguments 
INFO:test-service:ReturnStruct(dbus.UInt32(5)) -> ['', '']
INFO:test-service:ReturnStruct(dbus.UInt32(6)) -> ['', '', '']
ERROR:dbus.service:Unable to append (['', '', ''],) to message with signature (ss): <class 'TypeError'>: Fewer items found in struct's D-Bus signature than in Python arguments 
INFO:test-service:Emitting SignalStruct with ('',)
INFO:test-service:SignalStruct('')
INFO:test-service:Emitting SignalStruct with (('', ''),)
INFO:test-service:SignalStruct(('', ''))
INFO:test-service:Emitting SignalStruct with (('', '', ''),)
INFO:test-service:SignalStruct(('', '', ''))
INFO:test-service:Emitting SignalStruct with ([],)
INFO:test-service:SignalStruct([])
INFO:test-service:Emitting SignalStruct with ({},)
INFO:test-service:SignalStruct({})
INFO:test-service:Emitting SignalStruct with (['', ''],)
INFO:test-service:SignalStruct(['', ''])
INFO:test-service:Emitting SignalStruct with (['', '', ''],)
INFO:test-service:SignalStruct(['', '', ''])
INFO:test-service:Emitting SignalArray with ('',)
INFO:test-service:Emitting SignalArray with (('', ''),)
INFO:test-service:Emitting SignalArray with (('', '', ''),)
INFO:test-service:Emitting SignalArray with ([],)
INFO:test-service:Emitting SignalArray with ({},)
INFO:test-service:Emitting SignalArray with (['', ''],)
INFO:test-service:Emitting SignalArray with (['', '', ''],)
ERROR:dbus.service:Unable to append (('', ''),) to message with signature a{ss}: <class 'TypeError'>: tuple indices must be integers or slices, not str
ERROR:dbus.service:Unable to append (('', '', ''),) to message with signature a{ss}: <class 'TypeError'>: tuple indices must be integers or slices, not str
ERROR:dbus.service:Unable to append (['', ''],) to message with signature a{ss}: <class 'TypeError'>: list indices must be integers or slices, not str
ERROR:dbus.service:Unable to append (['', '', ''],) to message with signature a{ss}: <class 'TypeError'>: list indices must be integers or slices, not str
INFO:test-service:Emitting SignalDict with ('',)
INFO:test-service:Emitting SignalDict with (('', ''),)
INFO:test-service:Emitting SignalDict with (('', '', ''),)
INFO:test-service:Emitting SignalDict with ([],)
INFO:test-service:Emitting SignalDict with ({},)
INFO:test-service:Emitting SignalDict with (['', ''],)
INFO:test-service:Emitting SignalDict with (['', '', ''],)
./usr/lib64/python3.15/site-packages/gi/events.py:890: DeprecationWarning: 'asyncio.get_event_loop_policy' is deprecated and slated for removal in Python 3.16
  if not isinstance(_get_event_loop_policy(), GLibEventLoopPolicy):
........
----------------------------------------------------------------------
Ran 39 tests in 4.828s

OK
1..1

********* Testing Async Calls ***********
Testing 1
Testing 12323231
Testing 3.14159265
Testing 99999999.99
Testing dude
Testing 123
Testing What is all the fuss about?
Testing gob@gob.com
Testing \u310c\u310e\u3114
Testing \u0413\u0414\u0415
Testing \u2200software \u2203crack
Testing \xf4\xe5\xe8
Testing [1, 2, 3]
Testing ['how', 'are', 'you']
Testing [1.23, 2.3]
Testing [1]
Testing ['Hello']
Testing (1, 2, 3)
Testing (1,)
Testing (1, '2', 3)
Testing ('2', 'what')
Testing ('you', 1.2)
Testing {1: 'a', 2: 'b'}
Testing {'a': 1, 'b': 2}
Testing {1: 1.1, 2: 2.2}
Testing [[1, 2, 3], [2, 3, 4]]
Testing [['a', 'b'], ['c', 'd']]
Testing True
Testing False
Testing -10
Testing 10
Testing SENTINEL

********* Testing asynchronous method implementation *******
calling AsynchronousMethod with True True ('a', 1, False, [1, 2], {1: 2})
Expected failure: <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.RuntimeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-service.py", line 298, in AsynchronousMethod
    raise RuntimeError
RuntimeError

calling AsynchronousMethod with True False ('a', 1, False, [1, 2], {1: 2})
calling AsynchronousMethod with False True ('a', 1, False, [1, 2], {1: 2})
Expected failure: <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.RuntimeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-service.py", line 298, in AsynchronousMethod
    raise RuntimeError
RuntimeError

calling AsynchronousMethod with False False ('a', 1, False, [1, 2], {1: 2})

********* Benchmark Introspect ************
1798692416.2251594
dbus.Array([dbus.Struct((dbus.UInt32(59), dbus.UInt32(34), dbus.String('85')), signature=None), dbus.Struct((dbus.UInt32(18), dbus.UInt32(98), dbus.String('90')), signature=None), dbus.Struct((dbus.UInt32(35), dbus.UInt32(100), dbus.String('55')), signature=None), dbus.Struct((dbus.UInt32(12), dbus.UInt32(79), dbus.String('44')), signature=None), dbus.Struct((dbus.UInt32(35), dbus.UInt32(22), dbus.String('16')), signature=None), dbus.Struct((dbus.UInt32(6), dbus.UInt32(2), dbus.String('9')), signature=None), dbus.Struct((dbus.UInt32(56), dbus.UInt32(68), dbus.String('81')), signature=None), dbus.Struct((dbus.UInt32(4), dbus.UInt32(43), dbus.String('14')), signature=None), dbus.Struct((dbus.UInt32(53), dbus.UInt32(24), dbus.String('70')), signature=None), dbus.Struct((dbus.UInt32(30), dbus.UInt32(8), dbus.String('68')), signature=None), dbus.Struct((dbus.UInt32(73), dbus.UInt32(57), dbus.String('4')), signature=None), dbus.Struct((dbus.UInt32(11), dbus.UInt32(36), dbus.String('2')), signature=None), dbus.Struct((dbus.UInt32(35), dbus.UInt32(9), dbus.String('32')), signature=None), dbus.Struct((dbus.UInt32(9), dbus.UInt32(55), dbus.String('70')), signature=None), dbus.Struct((dbus.UInt32(75), dbus.UInt32(40), dbus.String('41')), signature=None), dbus.Struct((dbus.UInt32(21), dbus.UInt32(18), dbus.String('10')), signature=None), dbus.Struct((dbus.UInt32(72), dbus.UInt32(19), dbus.String('2')), signature=None), dbus.Struct((dbus.UInt32(30), dbus.UInt32(61), dbus.String('7')), signature=None), dbus.Struct((dbus.UInt32(50), dbus.UInt32(97), dbus.String('51')), signature=None), dbus.Struct((dbus.UInt32(1), dbus.UInt32(58), dbus.String('17')), signature=None), dbus.Struct((dbus.UInt32(17), dbus.UInt32(7), dbus.String('45')), signature=None), dbus.Struct((dbus.UInt32(28), dbus.UInt32(20), dbus.String('42')), signature=None), dbus.Struct((dbus.UInt32(9), dbus.UInt32(56), dbus.String('73')), signature=None), dbus.Struct((dbus.UInt32(83), dbus.UInt32(44), dbus.String('82')), signature=None), dbus.Struct((dbus.UInt32(86), dbus.UInt32(90), dbus.String('15')), signature=None), dbus.Struct((dbus.UInt32(99), dbus.UInt32(71), dbus.String('23')), signature=None), dbus.Struct((dbus.UInt32(5), dbus.UInt32(28), dbus.String('0')), signature=None), dbus.Struct((dbus.UInt32(37), dbus.UInt32(46), dbus.String('53')), signature=None), dbus.Struct((dbus.UInt32(60), dbus.UInt32(91), dbus.String('81')), signature=None), dbus.Struct((dbus.UInt32(32), dbus.UInt32(63), dbus.String('51')), signature=None), dbus.Struct((dbus.UInt32(9), dbus.UInt32(52), dbus.String('51')), signature=None), dbus.Struct((dbus.UInt32(91), dbus.UInt32(94), dbus.String('7')), signature=None), dbus.Struct((dbus.UInt32(94), dbus.UInt32(98), dbus.String('98')), signature=None), dbus.Struct((dbus.UInt32(43), dbus.UInt32(96), dbus.String('78')), signature=None), dbus.Struct((dbus.UInt32(47), dbus.UInt32(22), dbus.String('95')), signature=None), dbus.Struct((dbus.UInt32(71), dbus.UInt32(72), dbus.String('73')), signature=None), dbus.Struct((dbus.UInt32(91), dbus.UInt32(55), dbus.String('46')), signature=None), dbus.Struct((dbus.UInt32(36), dbus.UInt32(27), dbus.String('70')), signature=None), dbus.Struct((dbus.UInt32(55), dbus.UInt32(86), dbus.String('12')), signature=None), dbus.Struct((dbus.UInt32(97), dbus.UInt32(23), dbus.String('1')), signature=None), dbus.Struct((dbus.UInt32(3), dbus.UInt32(3), dbus.String('91')), signature=None), dbus.Struct((dbus.UInt32(84), dbus.UInt32(39), dbus.String('77')), signature=None), dbus.Struct((dbus.UInt32(5), dbus.UInt32(85), dbus.String('45')), signature=None), dbus.Struct((dbus.UInt32(36), dbus.UInt32(40), dbus.String('34')), signature=None), dbus.Struct((dbus.UInt32(97), dbus.UInt32(74), dbus.String('30')), signature=None), dbus.Struct((dbus.UInt32(73), dbus.UInt32(78), dbus.String('3')), signature=None), dbus.Struct((dbus.UInt32(57), dbus.UInt32(12), dbus.String('55')), signature=None), dbus.Struct((dbus.UInt32(39), dbus.UInt32(78), dbus.String('14')), signature=None), dbus.Struct((dbus.UInt32(30), dbus.UInt32(84), dbus.String('86')), signature=None), dbus.Struct((dbus.UInt32(29), dbus.UInt32(61), dbus.String('30')), signature=None), dbus.Struct((dbus.UInt32(40), dbus.UInt32(46), dbus.String('29')), signature=None), dbus.Struct((dbus.UInt32(35), dbus.UInt32(86), dbus.String('84')), signature=None), dbus.Struct((dbus.UInt32(19), dbus.UInt32(30), dbus.String('19')), signature=None), dbus.Struct((dbus.UInt32(75), dbus.UInt32(94), dbus.String('33')), signature=None), dbus.Struct((dbus.UInt32(17), dbus.UInt32(50), dbus.String('24')), signature=None), dbus.Struct((dbus.UInt32(39), dbus.UInt32(4), dbus.String('82')), signature=None), dbus.Struct((dbus.UInt32(63), dbus.UInt32(30), dbus.String('52')), signature=None), dbus.Struct((dbus.UInt32(83), dbus.UInt32(90), dbus.String('55')), signature=None), dbus.Struct((dbus.UInt32(90), dbus.UInt32(19), dbus.String('79')), signature=None), dbus.Struct((dbus.UInt32(56), dbus.UInt32(33), dbus.String('47')), signature=None), dbus.Struct((dbus.UInt32(38), dbus.UInt32(58), dbus.String('74')), signature=None), dbus.Struct((dbus.UInt32(13), dbus.UInt32(97), dbus.String('61')), signature=None), dbus.Struct((dbus.UInt32(90), dbus.UInt32(89), dbus.String('39')), signature=None), dbus.Struct((dbus.UInt32(97), dbus.UInt32(1), dbus.String('54')), signature=None), dbus.Struct((dbus.UInt32(82), dbus.UInt32(84), dbus.String('70')), signature=None), dbus.Struct((dbus.UInt32(26), dbus.UInt32(29), dbus.String('23')), signature=None), dbus.Struct((dbus.UInt32(41), dbus.UInt32(95), dbus.String('34')), signature=None), dbus.Struct((dbus.UInt32(52), dbus.UInt32(6), dbus.String('14')), signature=None), dbus.Struct((dbus.UInt32(74), dbus.UInt32(26), dbus.String('5')), signature=None), dbus.Struct((dbus.UInt32(15), dbus.UInt32(91), dbus.String('76')), signature=None), dbus.Struct((dbus.UInt32(54), dbus.UInt32(82), dbus.String('17')), signature=None), dbus.Struct((dbus.UInt32(0), dbus.UInt32(71), dbus.String('94')), signature=None), dbus.Struct((dbus.UInt32(14), dbus.UInt32(88), dbus.String('67')), signature=None), dbus.Struct((dbus.UInt32(41), dbus.UInt32(52), dbus.String('17')), signature=None), dbus.Struct((dbus.UInt32(63), dbus.UInt32(65), dbus.String('14')), signature=None), dbus.Struct((dbus.UInt32(13), dbus.UInt32(21), dbus.String('4')), signature=None), dbus.Struct((dbus.UInt32(73), dbus.UInt32(12), dbus.String('95')), signature=None), dbus.Struct((dbus.UInt32(95), dbus.UInt32(97), dbus.String('74')), signature=None), dbus.Struct((dbus.UInt32(41), dbus.UInt32(63), dbus.String('28')), signature=None), dbus.Struct((dbus.UInt32(18), dbus.UInt32(59), dbus.String('77')), signature=None), dbus.Struct((dbus.UInt32(35), dbus.UInt32(3), dbus.String('31')), signature=None), dbus.Struct((dbus.UInt32(30), dbus.UInt32(47), dbus.String('50')), signature=None), dbus.Struct((dbus.UInt32(1), dbus.UInt32(45), dbus.String('43')), signature=None), dbus.Struct((dbus.UInt32(53), dbus.UInt32(68), dbus.String('22')), signature=None), dbus.Struct((dbus.UInt32(18), dbus.UInt32(53), dbus.String('77')), signature=None), dbus.Struct((dbus.UInt32(50), dbus.UInt32(2), dbus.String('15')), signature=None), dbus.Struct((dbus.UInt32(37), dbus.UInt32(98), dbus.String('11')), signature=None), dbus.Struct((dbus.UInt32(14), dbus.UInt32(90), dbus.String('48')), signature=None), dbus.Struct((dbus.UInt32(30), dbus.UInt32(82), dbus.String('49')), signature=None), dbus.Struct((dbus.UInt32(71), dbus.UInt32(45), dbus.String('67')), signature=None), dbus.Struct((dbus.UInt32(10), dbus.UInt32(43), dbus.String('78')), signature=None), dbus.Struct((dbus.UInt32(47), dbus.UInt32(86), dbus.String('68')), signature=None), dbus.Struct((dbus.UInt32(100), dbus.UInt32(45), dbus.String('41')), signature=None), dbus.Struct((dbus.UInt32(53), dbus.UInt32(52), dbus.String('9')), signature=None), dbus.Struct((dbus.UInt32(15), dbus.UInt32(1), dbus.String('98')), signature=None), dbus.Struct((dbus.UInt32(84), dbus.UInt32(33), dbus.String('93')), signature=None), dbus.Struct((dbus.UInt32(15), dbus.UInt32(7), dbus.String('39')), signature=None), dbus.Struct((dbus.UInt32(47), dbus.UInt32(16), dbus.String('91')), signature=None), dbus.Struct((dbus.UInt32(1), dbus.UInt32(16), dbus.String('64')), signature=None), dbus.Struct((dbus.UInt32(42), dbus.UInt32(1), dbus.String('9')), signature=None)], signature=dbus.Signature('(uus)'))
1798692416.228902
Delta: 0.003743

********* Testing dbus.Bus instance sharing *********

Testing SessionBus:
 - checking shared instances are the same...
 - checking private instances are distinct from the shared instance...
 - checking private instances are distinct from each other...

Testing StarterBus:
 - checking shared instances are the same...
 - checking private instances are distinct from the shared instance...
 - checking private instances are distinct from each other...

******** Testing BusName creation ********
requesting org.freedesktop.DBus.Python.TestName
<dbus.service.BusName org.freedesktop.DBus.Python.TestName on <dbus._dbus.SessionBus (session) at 0x7f3b7001dd10> at 0x7f3b70008590>

requesting org.freedesktop.DBus.Python.TestName
<dbus.service.BusName org.freedesktop.DBus.Python.TestName on <dbus._dbus.SessionBus (session) at 0x7f3b7001dd10> at 0x7f3b70008590>
instance of org.freedesktop.DBus.Python.TestName re-used, good!

requesting org.freedesktop.DBus.Python.InvalidName&^*%$
<class 'ValueError'>:
Invalid bus name 'org.freedesktop.DBus.Python.InvalidName&^*%$': contains invalid character '&'

Testing ExportedGObject... introspection, method call, ... OK

********* Testing inheritance from dbus.method.Interface ***********
CheckInheritance returned 1
dbus_interface on Proxy test Passed
dbus_interface on Interface test Passed

********* Introspection Test ************
<!DOCTYPE node PUBLIC "-//freedesktop//DTD D-BUS Object Introspection 1.0//EN"
"http://www.freedesktop.org/standards/dbus/1.0/introspect.dtd">
<node name="/org/freedesktop/DBus/TestSuitePythonObject">
  <interface name="org.freedesktop.DBus.Introspectable">
    <method name="Introspect">
      <arg direction="out" type="s" />
    </method>
  </interface>
  <interface name="org.freedesktop.DBus.TestSuiteInterface">
    <method name="CheckInheritance">
      <arg direction="out" type="b" />
    </method>
    <method name="Echo">
      <arg direction="in"  type="v" name="arg" />
    </method>
    <method name="EchoVariant">
      <arg direction="in"  type="v" name="arg" />
      <arg direction="out" type="v" />
    </method>
    <method name="EchoFd">
      <arg direction="in"  type="h" name="arg" />
      <arg direction="out" type="h" />
    </method>
    <method name="AcceptUnicodeString">
      <arg direction="in"  type="s" name="foo" />
      <arg direction="out" type="s" />
    </method>
    <method name="AcceptUTF8String">
      <arg direction="in"  type="s" name="foo" />
      <arg direction="out" type="s" />
    </method>
    <method name="MethodExtraInfoKeywords">
      <arg direction="out" type="s" />
      <arg direction="out" type="o" />
      <arg direction="out" type="s" />
      <arg direction="out" type="s" />
    </method>
    <method name="AcceptListOfByte">
      <arg direction="in"  type="ay" name="foo" />
      <arg direction="out" type="ay" />
    </method>
    <method name="AcceptByteArray">
      <arg direction="in"  type="ay" name="foo" />
      <arg direction="out" type="ay" />
    </method>
    <method name="GetComplexArray">
    </method>
    <method name="ReturnOneString">
      <arg direction="in"  type="u" name="test" />
      <arg direction="out" type="s" />
    </method>
    <method name="ReturnTwoStrings">
      <arg direction="in"  type="u" name="test" />
      <arg direction="out" type="s" />
      <arg direction="out" type="s" />
    </method>
    <method name="ReturnStruct">
      <arg direction="in"  type="u" name="test" />
      <arg direction="out" type="(ss)" />
    </method>
    <method name="ReturnArray">
      <arg direction="in"  type="u" name="test" />
      <arg direction="out" type="as" />
    </method>
    <method name="ReturnDict">
      <arg direction="in"  type="u" name="test" />
      <arg direction="out" type="a{ss}" />
    </method>
    <signal name="SignalOneString">
      <arg type="s" name="test" />
    </signal>
    <signal name="SignalTwoStrings">
      <arg type="s" name="test" />
      <arg type="s" name="test2" />
    </signal>
    <signal name="SignalStruct">
      <arg type="(ss)" name="test" />
    </signal>
    <signal name="SignalArray">
      <arg type="as" name="test" />
    </signal>
    <signal name="SignalDict">
      <arg type="a{ss}" name="test" />
    </signal>
    <method name="EmitSignal">
      <arg direction="in"  type="s" name="signal" />
      <arg direction="in"  type="u" name="value" />
    </method>
    <method name="TestListExportedChildObjects">
      <arg direction="out" type="b" />
    </method>
    <method name="AsynchronousMethod">
      <arg direction="in"  type="b" name="async_" />
      <arg direction="in"  type="b" name="fail" />
      <arg direction="in"  type="v" name="variant" />
      <arg direction="out" type="v" />
    </method>
    <method name="WhoAmI">
      <arg direction="out" type="s" />
    </method>
    <method name="AddRemovableObject">
      <arg direction="out" type="b" />
    </method>
    <method name="HasRemovableObject">
      <arg direction="out" type="b" />
    </method>
    <method name="MultipleReturnWithoutSignature">
    </method>
    <method name="BlockFor500ms">
    </method>
    <method name="AsyncWait500ms">
    </method>
    <method name="RaiseValueError">
    </method>
    <method name="TestNoReply">
      <arg direction="in"  type="b" name="succeed" />
      <arg direction="in"  type="b" name="report" />
      <arg direction="out" type="s" />
      <arg direction="out" type="i" />
      <arg direction="out" type="i" />
    </method>
    <method name="RaiseDBusExceptionNoTraceback">
    </method>
    <method name="RaiseDBusExceptionWithTraceback">
    </method>
    <method name="AsyncRaise">
    </method>
  </interface>
  <node name="Fallback"/>
  <node name="GObject"/>
  <node name="Multi1"/>
  <node name="Multi2"/>
</node>

Introspection test passed
Testing MethodExtraInfoKeywords...
Message filter received message: <dbus.lowlevel.SignalMessage path: /org/freedesktop/DBus, iface: org.freedesktop.DBus, member: NameAcquired, dest: :1.0>, [dbus.String('org.freedesktop.DBus.Python.TestName')]
Message filter received message: <dbus.lowlevel.SignalMessage path: /org/freedesktop/DBus, iface: org.freedesktop.DBus, member: NameLost, dest: :1.0>, [dbus.String('org.freedesktop.DBus.Python.TestName')]
Message filter received message: <dbus.lowlevel.MethodReturnMessage object at 0x7f3b70041590>, [dbus.String('TestNoReply report'), dbus.Int32(1), dbus.Int32(1)]

********* Testing Python Types ***********
Testing 1
Testing 12323231
Testing 3.14159265
Testing 99999999.99
Testing dude
Testing 123
Testing What is all the fuss about?
Testing gob@gob.com
Testing \u310c\u310e\u3114
Testing \u0413\u0414\u0415
Testing \u2200software \u2203crack
Testing \xf4\xe5\xe8
Testing [1, 2, 3]
Testing ['how', 'are', 'you']
Testing [1.23, 2.3]
Testing [1]
Testing ['Hello']
Testing (1, 2, 3)
Testing (1,)
Testing (1, '2', 3)
Testing ('2', 'what')
Testing ('you', 1.2)
Testing {1: 'a', 2: 'b'}
Testing {'a': 1, 'b': 2}
Testing {1: 1.1, 2: 2.2}
Testing [[1, 2, 3], [2, 3, 4]]
Testing [['a', 'b'], ['c', 'd']]
Testing True
Testing False
Testing -10
Testing 10
Testing SENTINEL

******** Testing sender name keyword ********
I am :1.0

********* Testing strict return & signal marshalling ***********

Trying correct behaviour of ReturnOneString
ReturnOneString('') returned dbus.String('')
ReturnOneString(('', '')) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
    _method_reply_return(connection, message, method_name, signature, *retval)
    ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 257, in _method_reply_return
    reply.append(signature=signature, *retval)
    ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
TypeError: Expected a string or unicode object

ReturnOneString(('', '', '')) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
    _method_reply_return(connection, message, method_name, signature, *retval)
    ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 257, in _method_reply_return
    reply.append(signature=signature, *retval)
    ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
TypeError: Expected a string or unicode object

ReturnOneString([]) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
    _method_reply_return(connection, message, method_name, signature, *retval)
    ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 257, in _method_reply_return
    reply.append(signature=signature, *retval)
    ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
TypeError: Expected a string or unicode object

ReturnOneString({}) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
    _method_reply_return(connection, message, method_name, signature, *retval)
    ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 257, in _method_reply_return
    reply.append(signature=signature, *retval)
    ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
TypeError: Expected a string or unicode object

ReturnOneString(['', '']) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
    _method_reply_return(connection, message, method_name, signature, *retval)
    ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 257, in _method_reply_return
    reply.append(signature=signature, *retval)
    ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
TypeError: Expected a string or unicode object

ReturnOneString(['', '', '']) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
    _method_reply_return(connection, message, method_name, signature, *retval)
    ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 257, in _method_reply_return
    reply.append(signature=signature, *retval)
    ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
TypeError: Expected a string or unicode object


Trying correct emission of SignalOneString
EmitSignal(SignalOneString, '') appeared to succeed
EmitSignal(SignalOneString, ('', '')) raised <class 'dbus.exceptions.DBusException'>
EmitSignal(SignalOneString, ('', '', '')) raised <class 'dbus.exceptions.DBusException'>
EmitSignal(SignalOneString, []) raised <class 'dbus.exceptions.DBusException'>
EmitSignal(SignalOneString, {}) raised <class 'dbus.exceptions.DBusException'>
EmitSignal(SignalOneString, ['', '']) raised <class 'dbus.exceptions.DBusException'>
EmitSignal(SignalOneString, ['', '', '']) raised <class 'dbus.exceptions.DBusException'>

Trying correct behaviour of ReturnTwoStrings
ReturnTwoStrings('') raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
    _method_reply_return(connection, message, method_name, signature, *retval)
    ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 257, in _method_reply_return
    reply.append(signature=signature, *retval)
    ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
TypeError: More items found in D-Bus signature than in Python arguments

ReturnTwoStrings(('', '')) returned (dbus.String(''), dbus.String(''))
ReturnTwoStrings(('', '', '')) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
    _method_reply_return(connection, message, method_name, signature, *retval)
    ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 257, in _method_reply_return
    reply.append(signature=signature, *retval)
    ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
TypeError: Fewer items found in D-Bus signature than in Python arguments

ReturnTwoStrings([]) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
    _method_reply_return(connection, message, method_name, signature, *retval)
    ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 257, in _method_reply_return
    reply.append(signature=signature, *retval)
    ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
TypeError: More items found in D-Bus signature than in Python arguments

ReturnTwoStrings({}) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 740, in _message_cb
    raise TypeError('%s has multiple output values in signature %s but did not return a sequence' %
        (method_name, signature))
TypeError: ReturnTwoStrings has multiple output values in signature ss but did not return a sequence

ReturnTwoStrings(['', '']) returned (dbus.String(''), dbus.String(''))
ReturnTwoStrings(['', '', '']) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
    _method_reply_return(connection, message, method_name, signature, *retval)
    ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 257, in _method_reply_return
    reply.append(signature=signature, *retval)
    ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
TypeError: Fewer items found in D-Bus signature than in Python arguments


Trying correct emission of SignalTwoStrings
EmitSignal(SignalTwoStrings, '') raised <class 'dbus.exceptions.DBusException'>
EmitSignal(SignalTwoStrings, ('', '')) appeared to succeed
EmitSignal(SignalTwoStrings, ('', '', '')) raised <class 'dbus.exceptions.DBusException'>
EmitSignal(SignalTwoStrings, []) raised <class 'dbus.exceptions.DBusException'>
EmitSignal(SignalTwoStrings, {}) raised <class 'dbus.exceptions.DBusException'>
EmitSignal(SignalTwoStrings, ['', '']) appeared to succeed
EmitSignal(SignalTwoStrings, ['', '', '']) raised <class 'dbus.exceptions.DBusException'>

Trying correct behaviour of ReturnStruct
ReturnStruct('') raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
    _method_reply_return(connection, message, method_name, signature, *retval)
    ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 257, in _method_reply_return
    reply.append(signature=signature, *retval)
    ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
TypeError: More items found in struct's D-Bus signature than in Python arguments 

ReturnStruct(('', '')) returned dbus.Struct((dbus.String(''), dbus.String('')), signature=None)
ReturnStruct(('', '', '')) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
    _method_reply_return(connection, message, method_name, signature, *retval)
    ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 257, in _method_reply_return
    reply.append(signature=signature, *retval)
    ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
TypeError: Fewer items found in struct's D-Bus signature than in Python arguments 

ReturnStruct([]) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
    _method_reply_return(connection, message, method_name, signature, *retval)
    ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 257, in _method_reply_return
    reply.append(signature=signature, *retval)
    ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
TypeError: More items found in struct's D-Bus signature than in Python arguments 

ReturnStruct({}) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
    _method_reply_return(connection, message, method_name, signature, *retval)
    ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 257, in _method_reply_return
    reply.append(signature=signature, *retval)
    ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
TypeError: More items found in struct's D-Bus signature than in Python arguments 

ReturnStruct(['', '']) returned dbus.Struct((dbus.String(''), dbus.String('')), signature=None)
ReturnStruct(['', '', '']) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
    _method_reply_return(connection, message, method_name, signature, *retval)
    ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 257, in _method_reply_return
    reply.append(signature=signature, *retval)
    ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
TypeError: Fewer items found in struct's D-Bus signature than in Python arguments 


Trying correct emission of SignalStruct
EmitSignal(SignalStruct, '') raised <class 'dbus.exceptions.DBusException'>
EmitSignal(SignalStruct, ('', '')) appeared to succeed
EmitSignal(SignalStruct, ('', '', '')) raised <class 'dbus.exceptions.DBusException'>
EmitSignal(SignalStruct, []) raised <class 'dbus.exceptions.DBusException'>
EmitSignal(SignalStruct, {}) raised <class 'dbus.exceptions.DBusException'>
EmitSignal(SignalStruct, ['', '']) appeared to succeed
EmitSignal(SignalStruct, ['', '', '']) raised <class 'dbus.exceptions.DBusException'>

Trying correct behaviour of ReturnArray
ReturnArray('') returned dbus.Array([], signature=dbus.Signature('s'))
ReturnArray(('', '')) returned dbus.Array([dbus.String(''), dbus.String('')], signature=dbus.Signature('s'))
ReturnArray(('', '', '')) returned dbus.Array([dbus.String(''), dbus.String(''), dbus.String('')], signature=dbus.Signature('s'))
ReturnArray([]) returned dbus.Array([], signature=dbus.Signature('s'))
ReturnArray({}) returned dbus.Array([], signature=dbus.Signature('s'))
ReturnArray(['', '']) returned dbus.Array([dbus.String(''), dbus.String('')], signature=dbus.Signature('s'))
ReturnArray(['', '', '']) returned dbus.Array([dbus.String(''), dbus.String(''), dbus.String('')], signature=dbus.Signature('s'))

Trying correct emission of SignalArray
EmitSignal(SignalArray, '') appeared to succeed
EmitSignal(SignalArray, ('', '')) appeared to succeed
EmitSignal(SignalArray, ('', '', '')) appeared to succeed
EmitSignal(SignalArray, []) appeared to succeed
EmitSignal(SignalArray, {}) appeared to succeed
EmitSignal(SignalArray, ['', '']) appeared to succeed
EmitSignal(SignalArray, ['', '', '']) appeared to succeed

Trying correct behaviour of ReturnDict
ReturnDict('') returned dbus.Dictionary({}, signature=dbus.Signature('ss'))
ReturnDict(('', '')) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
    _method_reply_return(connection, message, method_name, signature, *retval)
    ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 257, in _method_reply_return
    reply.append(signature=signature, *retval)
    ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
TypeError: tuple indices must be integers or slices, not str

ReturnDict(('', '', '')) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
    _method_reply_return(connection, message, method_name, signature, *retval)
    ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 257, in _method_reply_return
    reply.append(signature=signature, *retval)
    ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
TypeError: tuple indices must be integers or slices, not str

ReturnDict([]) returned dbus.Dictionary({}, signature=dbus.Signature('ss'))
ReturnDict({}) returned dbus.Dictionary({}, signature=dbus.Signature('ss'))
ReturnDict(['', '']) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
    _method_reply_return(connection, message, method_name, signature, *retval)
    ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 257, in _method_reply_return
    reply.append(signature=signature, *retval)
    ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
TypeError: list indices must be integers or slices, not str

ReturnDict(['', '', '']) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
    _method_reply_return(connection, message, method_name, signature, *retval)
    ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 257, in _method_reply_return
    reply.append(signature=signature, *retval)
    ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
TypeError: list indices must be integers or slices, not str


Trying correct emission of SignalDict
EmitSignal(SignalDict, '') appeared to succeed
EmitSignal(SignalDict, ('', '')) raised <class 'dbus.exceptions.DBusException'>
EmitSignal(SignalDict, ('', '', '')) raised <class 'dbus.exceptions.DBusException'>
EmitSignal(SignalDict, []) appeared to succeed
EmitSignal(SignalDict, {}) appeared to succeed
EmitSignal(SignalDict, ['', '']) raised <class 'dbus.exceptions.DBusException'>
EmitSignal(SignalDict, ['', '', '']) raised <class 'dbus.exceptions.DBusException'>

ok 1 - <unittest.runner.TextTestResult run=39 errors=0 failures=0> (tap module not available)
```

</details>

| Case | Result |
|---|---|
| `<unittest.runner.TextTestResult run=39 errors=0 failures=0> (tap module not available)` | PASS |

<a id="on-3"></a>

## 3. test-exception-py3.py.test · 1 passed

Check Python 3 D-Bus exceptions.

```sh
env PYTHON=/usr/bin/python3 DBUS_TOP_SRCDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests DBUS_TOP_BUILDDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests /bin/dbus-run-session --config-file=/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/tmp-session-bus.conf -- /usr/bin/python3 /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-exception-py3.py
```

<details>
<summary>Command output · exit 0</summary>

```text
..
----------------------------------------------------------------------
Ran 2 tests in 0.000s

OK
1..1
ok 1 - <unittest.runner.TextTestResult run=2 errors=0 failures=0> (tap module not available)
```

</details>

| Case | Result |
|---|---|
| `<unittest.runner.TextTestResult run=2 errors=0 failures=0> (tap module not available)` | PASS |

<a id="on-4"></a>

## 4. test-import-repeatedly.test · 1 skipped

Import the bindings repeatedly.

```sh
env PYTHON=/usr/bin/python3 DBUS_TOP_SRCDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests DBUS_TOP_BUILDDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests /bin/dbus-run-session --config-file=/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/tmp-session-bus.conf -- /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-import-repeatedly-3.15
```

<details>
<summary>Command output · exit 0</summary>

```text
1..1
ok 1 # SKIP https://gitlab.freedesktop.org/dbus/dbus-python/-/issues/55
```

</details>

The upstream test refers to dbus-python issue 55 and skips the repeated import.

| Case | Result |
|---|---|
| `TAP 1` | SKIP · dbus-python issue 55 |

<a id="on-5"></a>

## 5. test-p2p.py.test · 1 passed

Use a peer-to-peer connection.

```sh
env PYTHON=/usr/bin/python3 DBUS_TOP_SRCDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests DBUS_TOP_BUILDDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests /bin/dbus-run-session --config-file=/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/tmp-session-bus.conf -- /usr/bin/python3 /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-p2p.py
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-p2p.py:35: DeprecationWarning: Importing dbus.glib to use the GLib main loop with dbus-python is deprecated.
Instead, use this sequence:

    from dbus.mainloop.glib import DBusGMainLoop

    DBusGMainLoop(set_as_default=True)

  import dbus.glib
dbus-daemon[96]: [session uid=2000 pid=96 pidfd=5] Activating service name='org.freedesktop.DBus.TestSuitePythonService' requested by ':1.0' (uid=2000 pid=97 comm="/usr/bin/python3 /usr/lib64/python3.15/site-packag" label="unconfined_u:unconfined_r:spc_t:s0")
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-service.py:50: DeprecationWarning: Importing dbus.glib to use the GLib main loop with dbus-python is deprecated.
Instead, use this sequence:

    from dbus.mainloop.glib import DBusGMainLoop

    DBusGMainLoop(set_as_default=True)

  import dbus.glib
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-service.py:116: DeprecationWarning: dbus.service.signal::path_keyword has been deprecated since dbus-python 0.82.0, and will not work on objects that support multiple object paths
  @dbus.service.signal(IFACE, signature='ss', path_keyword='path')
INFO:test-service:entering main
INFO:test-service:getting session bus
INFO:test-service:getting bus name org.freedesktop.DBus.TestSuitePythonService
dbus-daemon[96]: [session uid=2000 pid=96 pidfd=5] Successfully activated service 'org.freedesktop.DBus.TestSuitePythonService'
INFO:test-service:making TestObject
INFO:test-service:making TestGObject
INFO:test-service:making Fallback
INFO:test-service:creating mainloop
INFO:test-service:running
....
----------------------------------------------------------------------
Ran 4 tests in 1.260s

OK
1..1
ok 1 - <unittest.runner.TextTestResult run=4 errors=0 failures=0> (tap module not available)
```

</details>

| Case | Result |
|---|---|
| `<unittest.runner.TextTestResult run=4 errors=0 failures=0> (tap module not available)` | PASS |

<a id="on-6"></a>

## 6. test-signals.py.test · 1 passed

Send and receive D-Bus signals.

```sh
env PYTHON=/usr/bin/python3 DBUS_TOP_SRCDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests DBUS_TOP_BUILDDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests /bin/dbus-run-session --config-file=/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/tmp-session-bus.conf -- /usr/bin/python3 /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-signals.py
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-signals.py:36: DeprecationWarning: Importing dbus.glib to use the GLib main loop with dbus-python is deprecated.
Instead, use this sequence:

    from dbus.mainloop.glib import DBusGMainLoop

    DBusGMainLoop(set_as_default=True)

  import dbus.glib
INFO:test-signals:dbus found at '/usr/lib64/python3.15/site-packages/dbus/__init__.py'
INFO:test-signals:_dbus_bindings found at '/usr/lib64/python3.15/site-packages/_dbus_bindings.cpython-315-x86_64-linux-gnu.so'
INFO:test-signals:Starting unit test
INFO:test-signals:setUp()
dbus-daemon[101]: [session uid=2000 pid=101 pidfd=5] Activating service name='org.freedesktop.DBus.TestSuitePythonService' requested by ':1.0' (uid=2000 pid=102 comm="/usr/bin/python3 /usr/lib64/python3.15/site-packag" label="unconfined_u:unconfined_r:spc_t:s0")
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-service.py:50: DeprecationWarning: Importing dbus.glib to use the GLib main loop with dbus-python is deprecated.
Instead, use this sequence:

    from dbus.mainloop.glib import DBusGMainLoop

    DBusGMainLoop(set_as_default=True)

  import dbus.glib
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-service.py:116: DeprecationWarning: dbus.service.signal::path_keyword has been deprecated since dbus-python 0.82.0, and will not work on objects that support multiple object paths
  @dbus.service.signal(IFACE, signature='ss', path_keyword='path')
INFO:test-service:entering main
INFO:test-service:getting session bus
INFO:test-service:getting bus name org.freedesktop.DBus.TestSuitePythonService
dbus-daemon[101]: [session uid=2000 pid=101 pidfd=5] Successfully activated service 'org.freedesktop.DBus.TestSuitePythonService'
INFO:test-service:making TestObject
INFO:test-service:making TestGObject
INFO:test-service:making Fallback
INFO:test-service:creating mainloop
INFO:test-service:running
INFO:test-signals:Testing Fallback
INFO:test-signals:Waiting for signal...
INFO:test-service:Emitting SignalOneString from rel '/Badger'
INFO:test-service:SignalOneString('I am a fallback') @ None
/usr/lib64/python3.15/site-packages/gi/events.py:803: DeprecationWarning: 'asyncio.AbstractEventLoopPolicy' is deprecated and slated for removal in Python 3.16
  AbstractEventLoopPolicy = getattr(asyncio, "AbstractEventLoopPolicy", object)
/usr/lib64/python3.15/site-packages/gi/events.py:890: DeprecationWarning: 'asyncio.get_event_loop_policy' is deprecated and slated for removal in Python 3.16
  if not isinstance(_get_event_loop_policy(), GLibEventLoopPolicy):
DEBUG:test-signals:_signal_handler for Fallback: current state Fallback
INFO:test-signals:Received signal from :1.1:/org/freedesktop/DBus/TestSuitePythonObject/Fallback/Badger, argument is dbus.String('I am a fallback')
DEBUG:test-signals:Removing match
.INFO:test-signals:setUp()
INFO:test-signals:Testing FallbackTrivial
INFO:test-signals:Waiting for signal...
INFO:test-service:Emitting SignalOneString from rel '/'
INFO:test-service:SignalOneString('I am a fallback') @ None
/usr/lib64/python3.15/site-packages/gi/events.py:890: DeprecationWarning: 'asyncio.get_event_loop_policy' is deprecated and slated for removal in Python 3.16
  if not isinstance(_get_event_loop_policy(), GLibEventLoopPolicy):
DEBUG:test-signals:_signal_handler for FallbackTrivial: current state FallbackTrivial
INFO:test-signals:Received signal from :1.1:/org/freedesktop/DBus/TestSuitePythonObject/Fallback, argument is dbus.String('I am a fallback')
DEBUG:test-signals:Removing match
.INFO:test-signals:setUp()
INFO:test-signals:Testing Removal
INFO:test-signals:Waiting for signal...
INFO:test-service:Emitting SignalOneString with ('',)
INFO:test-service:SignalOneString('')
/usr/lib64/python3.15/site-packages/gi/events.py:890: DeprecationWarning: 'asyncio.get_event_loop_policy' is deprecated and slated for removal in Python 3.16
  if not isinstance(_get_event_loop_policy(), GLibEventLoopPolicy):
DEBUG:test-signals:_signal_handler for Removal: current state Removal
INFO:test-signals:Received signal from :1.1:/org/freedesktop/DBus/TestSuitePythonObject, argument is dbus.String('')
DEBUG:test-signals:Removing match
INFO:test-signals:Testing Removal
INFO:test-service:Emitting SignalOneString with ('',)
INFO:test-service:SignalOneString('')
/usr/lib64/python3.15/site-packages/gi/events.py:890: DeprecationWarning: 'asyncio.get_event_loop_policy' is deprecated and slated for removal in Python 3.16
  if not isinstance(_get_event_loop_policy(), GLibEventLoopPolicy):
DEBUG:test-signals:_timeout_handler for Removal: current state Removal+removed
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-signals.py:133: Warning: Source ID 45 was not found when attempting to remove it
  GLib.source_remove(source_id)
.INFO:test-signals:setUp()
INFO:test-signals:Testing RemovalAgain
INFO:test-signals:Waiting for signal...
INFO:test-service:Emitting SignalOneString with ('',)
INFO:test-service:SignalOneString('')
/usr/lib64/python3.15/site-packages/gi/events.py:890: DeprecationWarning: 'asyncio.get_event_loop_policy' is deprecated and slated for removal in Python 3.16
  if not isinstance(_get_event_loop_policy(), GLibEventLoopPolicy):
DEBUG:test-signals:_signal_handler for RemovalAgain: current state RemovalAgain
INFO:test-signals:Received signal from :1.1:/org/freedesktop/DBus/TestSuitePythonObject, argument is dbus.String('')
DEBUG:test-signals:Removing match
INFO:test-signals:Testing RemovalAgain
INFO:test-service:Emitting SignalOneString with ('',)
INFO:test-service:SignalOneString('')
/usr/lib64/python3.15/site-packages/gi/events.py:890: DeprecationWarning: 'asyncio.get_event_loop_policy' is deprecated and slated for removal in Python 3.16
  if not isinstance(_get_event_loop_policy(), GLibEventLoopPolicy):
DEBUG:test-signals:_timeout_handler for RemovalAgain: current state RemovalAgain+removed
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-signals.py:133: Warning: Source ID 61 was not found when attempting to remove it
  GLib.source_remove(source_id)
.INFO:test-signals:setUp()
INFO:test-signals:Testing RemovalAgain
INFO:test-signals:Waiting for signal...
INFO:test-service:Emitting SignalOneString with ('',)
INFO:test-service:SignalOneString('')
/usr/lib64/python3.15/site-packages/gi/events.py:890: DeprecationWarning: 'asyncio.get_event_loop_policy' is deprecated and slated for removal in Python 3.16
  if not isinstance(_get_event_loop_policy(), GLibEventLoopPolicy):
DEBUG:test-signals:_signal_handler for RemovalAgain: current state RemovalAgain
INFO:test-signals:Received signal from :1.1:/org/freedesktop/DBus/TestSuitePythonObject, argument is dbus.String('')
DEBUG:test-signals:Removing match
INFO:test-signals:Testing RemovalAgain
INFO:test-service:Emitting SignalOneString with ('',)
INFO:test-service:SignalOneString('')
/usr/lib64/python3.15/site-packages/gi/events.py:890: DeprecationWarning: 'asyncio.get_event_loop_policy' is deprecated and slated for removal in Python 3.16
  if not isinstance(_get_event_loop_policy(), GLibEventLoopPolicy):
DEBUG:test-signals:_timeout_handler for RemovalAgain: current state RemovalAgain+removed
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-signals.py:133: Warning: Source ID 77 was not found when attempting to remove it
  GLib.source_remove(source_id)
.INFO:test-signals:setUp()
INFO:test-signals:Testing Removal
INFO:test-signals:Waiting for signal...
INFO:test-service:Emitting SignalOneString with ('',)
INFO:test-service:SignalOneString('')
/usr/lib64/python3.15/site-packages/gi/events.py:890: DeprecationWarning: 'asyncio.get_event_loop_policy' is deprecated and slated for removal in Python 3.16
  if not isinstance(_get_event_loop_policy(), GLibEventLoopPolicy):
DEBUG:test-signals:_signal_handler for Removal: current state Removal
INFO:test-signals:Received signal from :1.1:/org/freedesktop/DBus/TestSuitePythonObject, argument is dbus.String('')
DEBUG:test-signals:Removing match
INFO:test-signals:Testing Removal
INFO:test-service:Emitting SignalOneString with ('',)
INFO:test-service:SignalOneString('')
/usr/lib64/python3.15/site-packages/gi/events.py:890: DeprecationWarning: 'asyncio.get_event_loop_policy' is deprecated and slated for removal in Python 3.16
  if not isinstance(_get_event_loop_policy(), GLibEventLoopPolicy):
DEBUG:test-signals:_timeout_handler for Removal: current state Removal+removed
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-signals.py:133: Warning: Source ID 93 was not found when attempting to remove it
  GLib.source_remove(source_id)
.INFO:test-signals:setUp()
INFO:test-signals:Testing Signal
INFO:test-signals:Waiting for signal...
INFO:test-service:Emitting SignalOneString with ('',)
INFO:test-service:SignalOneString('')
/usr/lib64/python3.15/site-packages/gi/events.py:890: DeprecationWarning: 'asyncio.get_event_loop_policy' is deprecated and slated for removal in Python 3.16
  if not isinstance(_get_event_loop_policy(), GLibEventLoopPolicy):
DEBUG:test-signals:_signal_handler for Signal: current state Signal
INFO:test-signals:Received signal from :1.1:/org/freedesktop/DBus/TestSuitePythonObject, argument is dbus.String('')
DEBUG:test-signals:Removing match
.INFO:test-signals:setUp()
INFO:test-signals:Testing SignalAgain
INFO:test-signals:Waiting for signal...
INFO:test-service:Emitting SignalOneString with ('',)
INFO:test-service:SignalOneString('')
/usr/lib64/python3.15/site-packages/gi/events.py:890: DeprecationWarning: 'asyncio.get_event_loop_policy' is deprecated and slated for removal in Python 3.16
  if not isinstance(_get_event_loop_policy(), GLibEventLoopPolicy):
DEBUG:test-signals:_signal_handler for SignalAgain: current state SignalAgain
INFO:test-signals:Received signal from :1.1:/org/freedesktop/DBus/TestSuitePythonObject, argument is dbus.String('')
DEBUG:test-signals:Removing match
.INFO:test-signals:setUp()
INFO:test-signals:Testing SignalAgain
INFO:test-signals:Waiting for signal...
INFO:test-service:Emitting SignalOneString with ('',)
INFO:test-service:SignalOneString('')
/usr/lib64/python3.15/site-packages/gi/events.py:890: DeprecationWarning: 'asyncio.get_event_loop_policy' is deprecated and slated for removal in Python 3.16
  if not isinstance(_get_event_loop_policy(), GLibEventLoopPolicy):
DEBUG:test-signals:_signal_handler for SignalAgain: current state SignalAgain
INFO:test-signals:Received signal from :1.1:/org/freedesktop/DBus/TestSuitePythonObject, argument is dbus.String('')
DEBUG:test-signals:Removing match
.INFO:test-signals:setUp()
INFO:test-signals:Testing Signal
INFO:test-signals:Waiting for signal...
INFO:test-service:Emitting SignalOneString with ('',)
INFO:test-service:SignalOneString('')
/usr/lib64/python3.15/site-packages/gi/events.py:890: DeprecationWarning: 'asyncio.get_event_loop_policy' is deprecated and slated for removal in Python 3.16
  if not isinstance(_get_event_loop_policy(), GLibEventLoopPolicy):
DEBUG:test-signals:_signal_handler for Signal: current state Signal
INFO:test-signals:Received signal from :1.1:/org/freedesktop/DBus/TestSuitePythonObject, argument is dbus.String('')
DEBUG:test-signals:Removing match
.
----------------------------------------------------------------------
Ran 10 tests in 5.167s

OK
1..1
ok 1 - <unittest.runner.TextTestResult run=10 errors=0 failures=0> (tap module not available)
```

</details>

| Case | Result |
|---|---|
| `<unittest.runner.TextTestResult run=10 errors=0 failures=0> (tap module not available)` | PASS |

<a id="on-7"></a>

## 7. test-standalone.py.test · 1 passed

Exercise standalone bindings.

```sh
env PYTHON=/usr/bin/python3 DBUS_TOP_SRCDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests DBUS_TOP_BUILDDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests /bin/dbus-run-session --config-file=/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/tmp-session-bus.conf -- /usr/bin/python3 /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-standalone.py
```

<details>
<summary>Command output · exit 0</summary>

```text
INFO:test-standalone:dbus found at '/usr/lib64/python3.15/site-packages/dbus/__init__.py'
INFO:test-standalone:_dbus_bindings found at '/usr/lib64/python3.15/site-packages/_dbus_bindings.cpython-315-x86_64-linux-gnu.so'
....................................................
----------------------------------------------------------------------
Ran 52 tests in 0.011s

OK
1..1
ok 1 - <unittest.runner.TextTestResult run=52 errors=0 failures=0> (tap module not available)
```

</details>

| Case | Result |
|---|---|
| `<unittest.runner.TextTestResult run=52 errors=0 failures=0> (tap module not available)` | PASS |

<a id="on-8"></a>

## 8. test-unusable-main-loop.py.test · 1 passed

Handle an unusable event loop.

```sh
env PYTHON=/usr/bin/python3 DBUS_TOP_SRCDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests DBUS_TOP_BUILDDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests /bin/dbus-run-session --config-file=/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/tmp-session-bus.conf -- /usr/bin/python3 /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-unusable-main-loop.py
```

<details>
<summary>Command output · exit 0</summary>

```text
.
----------------------------------------------------------------------
Ran 1 test in 0.004s

OK
1..1
ok 1 - <unittest.runner.TextTestResult run=1 errors=0 failures=0> (tap module not available)
```

</details>

| Case | Result |
|---|---|
| `<unittest.runner.TextTestResult run=1 errors=0 failures=0> (tap module not available)` | PASS |
