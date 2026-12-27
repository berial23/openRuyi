# systemd · x86_64 · TIMEOUT · 1–1

Only program outcomes were recorded.

<a id="on-413"></a>

## 413. test-journal-append · TIMEOUT

```sh
/usr/lib/systemd/tests/unit-tests/manual/test-journal-append
```

<details>
<summary>Command output · exit -9</summary>

```text
Iteration #0, step: 1
Start offset: 5652023, corrupt-step: 31
Failed to write to the journal: Cannot assign requested address
Iteration #1, step: 1
Start offset: 3002112, corrupt-step: 31
Failed to write to the journal: Cannot assign requested address
Iteration #2, step: 1
Start offset: 7794143, corrupt-step: 31
Iteration #3, step: 1
Start offset: 5258862, corrupt-step: 31
Failed to write to the journal: Bad message
Iteration #4, step: 1
Start offset: 1410216, corrupt-step: 31
Failed to write to the journal: Bad message
Iteration #5, step: 1
Start offset: 1201756, corrupt-step: 31
Failed to write to the journal: Cannot assign requested address
Iteration #6, step: 1
Start offset: 4871572, corrupt-step: 31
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
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata",
    "SYSTEMD_LOG_LEVEL": "info"
  }
}
```

</details>

The process reached its time limit before completing the suite.
