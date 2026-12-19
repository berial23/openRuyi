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

[Current build metadata and diagnosis](https://github.com/berial23/openRuyi/blob/5b20157b6c7c1c10057587fa58de015986274bf7/artifacts/mariadb-pyside6-validation/build-failures/mariadb/x86_64/OFF/diagnosis.json).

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

[Current build metadata and diagnosis](https://github.com/berial23/openRuyi/blob/5b20157b6c7c1c10057587fa58de015986274bf7/artifacts/mariadb-pyside6-validation/build-failures/mariadb/x86_64/ON/diagnosis.json).

## Original SPEC build comparison

The official full x86_64 RPM build uses a SPEC byte-identical to the unmodified repository SPEC. It also passes 94/96 checks and fails aes and mf_iocache with OpenSSL 4.1.0. The performed source and job identity match the captured original inputs. This is an existing failure.

```sh
/usr/bin/ctest --test-dir x86_64-openruyi-linux --output-on-failure --force-new-ctest-process -j4 -E test-connect
```

```text
 #24: my_vsnprintf .....................   Passed    0.00 sec
[ 2386s]       Start 25: aes
[ 2386s] 22/96 Test #25: aes ..............................***Failed    0.00 sec
[ 2386s] 1..122
[ 2386s] ok 1 - encrypt MY_AES_ECB 200 pad
[ 2386s] ok 2 - my_aes_get_size
[ 2386s] ok 3 - md5 len
[ 2386s] ok 4 - md5
[ 2386s] ok 5 - decrypt MY_AES_ECB 208
[ 2386s] ok 6 - memcmp
[ 2386s] ok 7 - encrypt MY_AES_ECB 128 pad
[ 2386s] ok 8 - my_aes_get_size
[ 2386s] ok 9 - md5 len
[ 2386s] ok 10 - md5
[ 2386s] ok 11 - decrypt MY_AES_ECB 144
[ 2386s] ok 12 - memcmp
[ 2386s] not ok 13 - encrypt MY_AES_CBC 159 pad
[ 2386s] ok 14 - my_aes_get_size
[ 2386s] not ok 15 - md5 len
[ 2386s] not ok 16 - md5
[ 2386s] not ok 17 - decrypt MY_AES_CBC 144
[ 2386s] not ok 18
xplain_filename .................   Passed    0.01 sec
[ 2387s]       Start 32: mf_iocache
[ 2387s] 29/96 Test #32: mf_iocache .......................***Failed    0.01 sec
[ 2387s] 1..277
[ 2387s] # temp io_cache with encryption
[ 2387s] ok 1 - open_cached_file, pos_in_file = 0, pos_in_mem = 0
[ 2387s] ok 2 - small write, pos_in_file = 0, pos_in_mem = 100
[ 2387s] not ok 3 - large write, pos_in_file = 0, pos_in_mem = 16384
[ 2387s] ok 4 - reinit with rewind, pos_in_file = 0, pos_in_mem = 250
[ 2387s] not ok 5 - large write, pos_in_file = 0, pos_in_mem = 16384
[ 2387s] not ok 6 - flush, pos_in_file = 0, pos_in_mem = 16384
[ 2387s] ok 7 - reinit READ_CACHE, pos_in_file = 0, pos_in_mem = 0
[ 2387s] not ok 8 - file must be unreadable
[ 2387s] o
[ 2593s] 98% tests passed, 2 tests failed out of 96
[ 2593s] The following tests FAILED:
[ 2593s] 	 25 - aes (Failed)
[ 2593s] 	 32 - mf_iocache (Failed)
[ 2593s] error: Bad exit status from /var/tmp/rpm-tmp.YjmWhk (%check)
[ 2593s]     Bad exit status from /var/tmp/rpm-tmp.YjmWhk (%check)
```

[Original SPEC](https://github.com/berial23/openRuyi/blob/5b20157b6c7c1c10057587fa58de015986274bf7/artifacts/mariadb-pyside6-validation/resumes/original-spec-controls-13/official-stock/mariadb/expanded-stock.spec) · [Performed source/job identity](https://github.com/berial23/openRuyi/blob/5b20157b6c7c1c10057587fa58de015986274bf7/artifacts/mariadb-pyside6-validation/resumes/original-spec-controls-13/official-stock/mariadb/performed-build-control.json) · [Complete original build stdout/stderr](https://github.com/berial23/openRuyi/blob/5b20157b6c7c1c10057587fa58de015986274bf7/artifacts/mariadb-pyside6-validation/resumes/original-spec-controls-13/official-stock/mariadb/build.log.gz)

