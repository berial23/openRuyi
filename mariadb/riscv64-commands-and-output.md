# mariadb — riscv64 commands and output

[Return to the reviewer report](README.md#test-results).

## Result coverage

| Final result | Entries | Recorded process output | Not executed |
|---|---:|---:|---:|
| Not yet executed / no current successful build | 0 | 0 | 0 |

## Build, installation and verification commands

<a id="riscv64-off"></a>

### tests OFF

**Recorded OBS failed:** All four current profiles compile and reach CTest: 94/96 pass; aes and mf_iocache fail. The AES CBC padding/encrypt/decrypt/MD5 assertions and encrypted I/O-cache assertions fail with OpenSSL 4.1.0.

```sh
[  857s] + /usr/bin/cmake --build riscv64-openruyi-linux -j4 --verbose
```

```sh
[11235s] + /usr/bin/ctest --test-dir riscv64-openruyi-linux --output-on-failure --force-new-ctest-process --timeout 6000 -j4 -E test-connect
```

```text
[11434s] 
[11434s] Total Test time (real) = 198.32 sec
[11434s] 
[11434s] The following tests FAILED:
[11434s] 	 25 - aes (Failed)
[11434s] 	 32 - mf_iocache (Failed)
[11434s] Errors while running CTest
[11434s] error: Bad exit status from /var/tmp/rpm-tmp.lCSXfb (%check)
[11434s] 
[11434s] RPM build errors:
```

[Current build metadata and diagnosis](https://github.com/berial23/openRuyi/blob/672ebd92633154b399432a714269d5a0ed00c782/artifacts/pr-ready-remaining-20261218/build-failures/mariadb/riscv64/OFF/diagnosis.json).

<a id="riscv64-on"></a>

### tests ON

**Recorded OBS failed:** All four current profiles compile and reach CTest: 94/96 pass; aes and mf_iocache fail. The AES CBC padding/encrypt/decrypt/MD5 assertions and encrypted I/O-cache assertions fail with OpenSSL 4.1.0.

```sh
[  768s] + /usr/bin/cmake --build riscv64-openruyi-linux -j4 --verbose
```

```sh
[10770s] + /usr/bin/ctest --test-dir riscv64-openruyi-linux --output-on-failure --force-new-ctest-process --timeout 6000 -j4 -E test-connect
```

```text
[10982s] 
[10982s] Total Test time (real) = 211.87 sec
[10982s] 
[10982s] The following tests FAILED:
[10982s] 	 25 - aes (Failed)
[10982s] 	 32 - mf_iocache (Failed)
[10982s] Errors while running CTest
[10982s] error: Bad exit status from /var/tmp/rpm-tmp.Wk0Pq0 (%check)
[10982s] 
[10982s] RPM build errors:
```

[Current build metadata and diagnosis](https://github.com/berial23/openRuyi/blob/672ebd92633154b399432a714269d5a0ed00c782/artifacts/pr-ready-remaining-20261218/build-failures/mariadb/riscv64/ON/diagnosis.json).

