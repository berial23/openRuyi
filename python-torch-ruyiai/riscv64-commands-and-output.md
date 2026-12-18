# python-torch-ruyiai — riscv64 commands and output

[Return to the reviewer report](README.md#test-results).

## Result coverage

| Final result | Entries | Recorded process output | Not executed |
|---|---:|---:|---:|
| Not yet executed / no current successful build | 0 | 0 | 0 |

## Build, installation and verification commands

<a id="riscv64-off"></a>

### tests OFF

**Recorded OBS unresolvable:** Current RISC-V jobs are unresolvable: python-networkx requires python(abi)=3.14 while configured python3 provides 3.15, and libomp23-devel also requires unavailable libpython3.14.so.1.0()(64bit).

```text
nothing provides python(abi) = 3.14 needed by python-networkx, (got version 3.15 provided by python3), (got version 3.15 provided by python3), (got version 3.15 provided by python3-bootstrap), nothing provides libpython3.14.so.1.0()(64bit) needed by libomp23-devel
```

[Current build metadata and diagnosis](https://github.com/berial23/openRuyi/blob/672ebd92633154b399432a714269d5a0ed00c782/artifacts/pr-ready-remaining-20261218/build-failures/python-torch-ruyiai/riscv64/OFF/diagnosis.json).

<a id="riscv64-on"></a>

### tests ON

**Recorded OBS unresolvable:** Current RISC-V jobs are unresolvable: python-networkx requires python(abi)=3.14 while configured python3 provides 3.15, and libomp23-devel also requires unavailable libpython3.14.so.1.0()(64bit).

```text
nothing provides python(abi) = 3.14 needed by python-networkx, (got version 3.15 provided by python3), (got version 3.15 provided by python3), (got version 3.15 provided by python3-bootstrap), nothing provides libpython3.14.so.1.0()(64bit) needed by libomp23-devel
```

[Current build metadata and diagnosis](https://github.com/berial23/openRuyi/blob/672ebd92633154b399432a714269d5a0ed00c782/artifacts/pr-ready-remaining-20261218/build-failures/python-torch-ruyiai/riscv64/ON/diagnosis.json).

