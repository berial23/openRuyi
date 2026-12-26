# date-test.test · 1–87

[Back to the test item](../riscv64-commands-and-output.md#on-7)

One invocation produced these results. Its exit status was <code>0</code>.

```sh
/usr/libexec/installed-tests/libsoup-3.0/date-test --tap
```

87 passed.

| Case | Result |
|---|---|
| <code>/date/good/Sat, 06 Nov 2004 08:09:07 GMT</code> | PASS |
| <code>/date/good/Sat, 06-Nov-2004 08:09:07 GMT</code> | PASS |
| <code>/date/ok/Sat, 06 Nov 2004 08:09:07 GMT</code> | PASS |
| <code>/date/ok/Sat, 6 Nov 2004 08:09:07 GMT</code> | PASS |
| <code>/date/ok/Sat,  6 Nov 2004 08:09:07 GMT</code> | PASS |
| <code>/date/ok/Sat, 06 Nov 2004 08:09:07</code> | PASS |
| <code>/date/ok/06 Nov 2004 08:09:07 GMT</code> | PASS |
| <code>/date/ok/SAT, 06 NOV 2004 08:09:07 +1000</code> | PASS |
| <code>/date/ok/Sat, 06-Nov-2004 08:09:07 -10000</code> | PASS |
| <code>/date/ok/Sat, 06-Nov-2004 08:09:07 +01:30</code> | PASS |
| <code>/date/ok/Sat, 06-Nov-2004 08:09:07 +0:180</code> | PASS |
| <code>/date/ok/Sat, 06-Nov-2004 08:09:07 +100:100</code> | PASS |
| <code>/date/ok/Sat, 06-Nov-2004 08:09:07 Z</code> | PASS |
| <code>/date/ok/Saturday, 06-Nov-04 08:09:07 GMT</code> | PASS |
| <code>/date/ok/Saturday, 6-Nov-04 08:09:07 GMT</code> | PASS |
| <code>/date/ok/Saturday,  6-Nov-04 08:09:07 GMT</code> | PASS |
| <code>/date/ok/Saturday, 06-Nov-104 08:09:07 GMT</code> | PASS |
| <code>/date/ok/Saturday, 06-Nov-2004 08:09:07 GMT</code> | PASS |
| <code>/date/ok/Saturday, 6-Nov-2004 08:09:07 GMT</code> | PASS |
| <code>/date/ok/Saturday,  6-Nov-2004 08:09:07 GMT</code> | PASS |
| <code>/date/ok/Saturday, 06-Nov-04 08:09:07</code> | PASS |
| <code>/date/ok/06-Nov-04 08:09:07 GMT</code> | PASS |
| <code>/date/ok/Sat Nov  6 08:09:07 2004</code> | PASS |
| <code>/date/ok/Sat Nov 06 08:09:07 2004</code> | PASS |
| <code>/date/ok/Sat Nov 6 08:09:07 2004</code> | PASS |
| <code>/date/ok/Sat Nov  6 08:09:07 2004 GMT</code> | PASS |
| <code>/date/ok/Sat Nov 6 08:09:07 2004 NoZone</code> | PASS |
| <code>/date/ok/Sat Nov 6 08:09:07 2004 UTC</code> | PASS |
| <code>/date/ok/Sat, 06-Nov-2004 08:09:07 GMT</code> | PASS |
| <code>/date/ok/Sat, 6-Nov-2004 08:09:07 GMT</code> | PASS |
| <code>/date/ok/Sat,  6-Nov-2004 08:09:07 GMT</code> | PASS |
| <code>/date/ok/Sat, 06-Nov-2004 08:09:07</code> | PASS |
| <code>/date/ok/Sat, 06-Nov-04 08:09:07 GMT</code> | PASS |
| <code>/date/ok/Sat, 6-Nov-04 08:09:07 GMT</code> | PASS |
| <code>/date/ok/Sat,  6-Nov-04 08:09:07 GMT</code> | PASS |
| <code>/date/ok/Sat, 06-Nov-104 08:09:07 GMT</code> | PASS |
| <code>/date/ok/Sat, 06-Nov-04 08:09:07</code> | PASS |
| <code>/date/ok/Sat 06-Nov-2004  08:9:07</code> | PASS |
| <code>/date/ok/Saturday, 06-Nov-04 8:9:07 GMT</code> | PASS |
| <code>/date/ok/Sat, 06 Nov 2004 08:09:7 GMT</code> | PASS |
| <code>/date/bad/, 06 Nov 2004 08:09:07 GMT</code> | PASS |
| <code>/date/bad/Sat, Nov 2004 08:09:07 GMT</code> | PASS |
| <code>/date/bad/Sat, 06 2004 08:09:07 GMT</code> | PASS |
| <code>/date/bad/Sat, 06 Nov 08:09:07 GMT</code> | PASS |
| <code>/date/bad/Sat, 06 Nov 2004 :09:07 GMT</code> | PASS |
| <code>/date/bad/Sat, 06 Nov 2004 09:07 GMT</code> | PASS |
| <code>/date/bad/Sat, 06 Nov 2004 08::07 GMT</code> | PASS |
| <code>/date/bad/Sat, 06 Nov 2004 08:09: GMT</code> | PASS |
| <code>/date/bad/, 06-Nov-04 08:09:07 GMT</code> | PASS |
| <code>/date/bad/Saturday, -Nov-04 08:09:07 GMT</code> | PASS |
| <code>/date/bad/Saturday, Nov-04 08:09:07 GMT</code> | PASS |
| <code>/date/bad/Saturday, 06-04 08:09:07 GMT</code> | PASS |
| <code>/date/bad/Saturday, 06--04 08:09:07 GMT</code> | PASS |
| <code>/date/bad/Saturday, 06-Nov- 08:09:07 GMT</code> | PASS |
| <code>/date/bad/Saturday, 06-Nov 08:09:07 GMT</code> | PASS |
| <code>/date/bad/Saturday, 06-Nov-04 :09:07 GMT</code> | PASS |
| <code>/date/bad/Saturday, 06-Nov-04 09:07 GMT</code> | PASS |
| <code>/date/bad/Saturday, 06-Nov-04 08::07 GMT</code> | PASS |
| <code>/date/bad/Saturday, 06-Nov-04 08:09: GMT</code> | PASS |
| <code>/date/bad/Nov  6 08:09:07 2004</code> | PASS |
| <code>/date/bad/Sat  6 08:09:07 2004</code> | PASS |
| <code>/date/bad/Sat Nov 08:09:07 2004</code> | PASS |
| <code>/date/bad/Sat Nov  6 :09:07 2004</code> | PASS |
| <code>/date/bad/Sat Nov  6 09:07 2004</code> | PASS |
| <code>/date/bad/Sat Nov  6 08::07 2004</code> | PASS |
| <code>/date/bad/Sat Nov  6 08:09: 2004</code> | PASS |
| <code>/date/bad/Sat Nov  6 08:09:07</code> | PASS |
| <code>/date/bad/Sat Nov  6 08:09:07 GMT 2004</code> | PASS |
| <code>/date/bad/Sat, 00-Nov-2004 08:09:07 GMT</code> | PASS |
| <code>/date/bad/Sat, 32-Nov-2004 08:09:07 GMT</code> | PASS |
| <code>/date/bad/Sat, 06-Nov-0 08:09:07 GMT</code> | PASS |
| <code>/date/bad/Sat, 06-Nov-9999 08:09:07 GMT</code> | PASS |
| <code>/date/bad/Sat, 06-Nov-2004 0-1:09:07 GMT</code> | PASS |
| <code>/date/bad/(Sat), Nov  6 -1:09:07 2004</code> | PASS |
| <code>/date/bad/Sat, 06-Nov-2004 24:09:07 GMT</code> | PASS |
| <code>/date/bad/Sat, 06-Nov-2004 08:-1:07 GMT</code> | PASS |
| <code>/date/bad/Sat, 06-Nov-2004 08:60:07 GMT</code> | PASS |
| <code>/date/bad/Sat, 06-Nov-2004 08:09:-10 GMT</code> | PASS |
| <code>/date/bad/Sat, 06-Nov-2004 08:09:60 GMT</code> | PASS |
| <code>/date/bad/Sat, 06-Nov-71 08:09:99 UTC</code> | PASS |
| <code>/date/bad/Sat, 31-Feb-2004 08:09:07 UTC</code> | PASS |
| <code>/date/bad/2004-11-06T08:09:07Z</code> | PASS |
| <code>/date/conversions/Sat, 06 Nov 2004 08:09:07 GMT</code> | PASS |
| <code>/date/conversions/Sat, 6 Nov 2004 08:09:07 +0000</code> | PASS |
| <code>/date/conversions/Sat, 6 Nov 2004 08:09:07 +0430</code> | PASS |
| <code>/date/conversions/Sat, 6 Nov 2004 08:09:07 -0430</code> | PASS |
| <code>/date/conversions/Sat, 6 Nov 2004 08:09:07 -0000</code> | PASS |
