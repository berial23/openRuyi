# python-pyside6 — riscv64 commands and output

[Return to the reviewer report](README.md#test-results).

## Result coverage

| Configuration | Build | Installation / runtime |
|---|---|---|
| OFF | FAILED before compilation | NOT RUN |
| ON | FAILED before compilation | NOT RUN |

No installed-test entries were enumerated because neither configuration produced RPMs.

## Build, installation and verification commands

<a id="riscv64-off"></a>

### tests OFF

**Recorded OBS failed:** Both RISC-V OBS jobs failed before package compilation while installing clang23-static: libclangCodeGen.a could not be unpacked (cpio write failed: No such file or directory). Installation tests could not run.

[Current build metadata and diagnosis](https://github.com/berial23/openRuyi/blob/5b20157b6c7c1c10057587fa58de015986274bf7/artifacts/mariadb-pyside6-validation/resumes/two-06/python-pyside6/archive/builds/python-pyside6/riscv64/diagnosis.json).

[Build/source/RPM identity manifest](https://github.com/berial23/openRuyi/blob/5b20157b6c7c1c10057587fa58de015986274bf7/artifacts/mariadb-pyside6-validation/resumes/two-06/python-pyside6/archive/builds/python-pyside6/riscv64/manifest.json).

OBS failed during dependency installation, before any SPEC build or test commands ran. The exact internal RPM invocation was not retained; the recorded runner output is:

```text
[  592s] [405/465] installing clang23-static-23.1.5-10.1.or
[  789s] error: unpacking of archive failed on file /usr/lib64/llvm23/lib/libclangCodeGen.a;6b249685: cpio: write failed - No such file or directory
[  789s] error: clang23-static-23.1.5-10.1.or.riscv64: install failed
[  789s] exit ...
```

[Complete original build log](https://github.com/berial23/openRuyi/blob/5b20157b6c7c1c10057587fa58de015986274bf7/artifacts/mariadb-pyside6-validation/resumes/two-06/python-pyside6/archive/builds/python-pyside6/riscv64/build.log.gz). No installation or runtime command was executed.

<a id="riscv64-on"></a>

### tests ON

**Recorded OBS failed:** Both RISC-V OBS jobs failed before package compilation while installing clang23-static: libclangCodeGen.a could not be unpacked (cpio write failed: No such file or directory). Installation tests could not run.

[Current build metadata and diagnosis](https://github.com/berial23/openRuyi/blob/5b20157b6c7c1c10057587fa58de015986274bf7/artifacts/mariadb-pyside6-validation/resumes/two-06/python-pyside6/archive/builds/python-pyside6/riscv64-tests-on/diagnosis.json).

[Build/source/RPM identity manifest](https://github.com/berial23/openRuyi/blob/5b20157b6c7c1c10057587fa58de015986274bf7/artifacts/mariadb-pyside6-validation/resumes/two-06/python-pyside6/archive/builds/python-pyside6/riscv64-tests-on/manifest.json).

OBS failed during dependency installation, before any SPEC build or test commands ran. The exact internal RPM invocation was not retained; the recorded runner output is:

```text
[  585s] [405/465] installing clang23-static-23.1.5-10.1.or
[  871s] error: unpacking of archive failed on file /usr/lib64/llvm23/lib/libclangCodeGen.a;6b2496cb: cpio: write failed - No such file or directory
[  871s] error: clang23-static-23.1.5-10.1.or.riscv64: install failed
[  871s] exit ...
```

[Complete original build log](https://github.com/berial23/openRuyi/blob/5b20157b6c7c1c10057587fa58de015986274bf7/artifacts/mariadb-pyside6-validation/resumes/two-06/python-pyside6/archive/builds/python-pyside6/riscv64-tests-on/build.log.gz). No installation or runtime command was executed.

## Official and personal OBS scope

The recorded official status disabled RISC-V builds. The personal project additionally attempted both RISC-V configurations for dual-architecture validation; they failed while unpacking clang23-static before package compilation, so installation was not run. The current official riscv64 status reports a successful build. These official and personal results are separate.

[Recorded official disabled status](https://github.com/berial23/openRuyi/blob/5b20157b6c7c1c10057587fa58de015986274bf7/artifacts/mariadb-pyside6-validation/resumes/original-spec-controls-13/official-stock/python-pyside6/status.xml) · [Current official status](https://github.com/berial23/openRuyi/blob/5b20157b6c7c1c10057587fa58de015986274bf7/artifacts/mariadb-pyside6-validation/resumes/mariadb-pyside-pr-14/official-pyside-status.xml)

