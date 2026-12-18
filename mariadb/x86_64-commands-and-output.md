# mariadb — x86_64 commands and output

[Return to the reviewer report](README.md#test-results).

## Result coverage

| Final result | Entries | Recorded process output | Not executed |
|---|---:|---:|---:|
| Not yet executed / no current successful build | 0 | 0 | 0 |

## Build, installation and verification commands

<a id="x86_64-off"></a>

### tests OFF

**Recorded OBS failed:** All four current profiles compile and reach CTest: 94/96 pass; aes and mf_iocache fail. The AES CBC padding/encrypt/decrypt/MD5 assertions and encrypted I/O-cache assertions fail with OpenSSL 4.1.0.

```sh
[   78s] + /usr/bin/cmake --build x86_64-openruyi-linux -j4 --verbose
```

```sh
[ 3277s] + /usr/bin/ctest --test-dir x86_64-openruyi-linux --output-on-failure --force-new-ctest-process -j4 -E test-connect
```

```text
[ 3492s] 
[ 3492s] Total Test time (real) = 214.62 sec
[ 3492s] 
[ 3492s] The following tests FAILED:
[ 3492s] 	 25 - aes (Failed)
[ 3492s] 	 32 - mf_iocache (Failed)
[ 3492s] Errors while running CTest
[ 3492s] error: Bad exit status from /var/tmp/rpm-tmp.djfWJT (%check)
[ 3492s] 
[ 3492s] RPM build errors:
```

[Current build metadata and diagnosis](https://github.com/berial23/openRuyi/blob/672ebd92633154b399432a714269d5a0ed00c782/artifacts/pr-ready-remaining-20261218/build-failures/mariadb/x86_64/OFF/diagnosis.json).

<a id="x86_64-on"></a>

### tests ON

**Recorded OBS failed:** All four current profiles compile and reach CTest: 94/96 pass; aes and mf_iocache fail. The AES CBC padding/encrypt/decrypt/MD5 assertions and encrypted I/O-cache assertions fail with OpenSSL 4.1.0.

```sh
[   77s] + /usr/bin/cmake --build x86_64-openruyi-linux -j4 --verbose
```

```sh
[ 3306s] + /usr/bin/ctest --test-dir x86_64-openruyi-linux --output-on-failure --force-new-ctest-process -j4 -E test-connect
```

```text
[ 3522s] 
[ 3522s] Total Test time (real) = 215.55 sec
[ 3522s] 
[ 3522s] The following tests FAILED:
[ 3522s] 	 25 - aes (Failed)
[ 3522s] 	 32 - mf_iocache (Failed)
[ 3522s] Errors while running CTest
[ 3522s] error: Bad exit status from /var/tmp/rpm-tmp.5vJscC (%check)
[ 3522s] 
[ 3522s] RPM build errors:
```

[Current build metadata and diagnosis](https://github.com/berial23/openRuyi/blob/672ebd92633154b399432a714269d5a0ed00c782/artifacts/pr-ready-remaining-20261218/build-failures/mariadb/x86_64/ON/diagnosis.json).

