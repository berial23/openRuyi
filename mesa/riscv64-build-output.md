# riscv64 tests ON · Mesa build verification

[Return to the reviewer report](README.md#riscv64-on)

Backport the first commit (`924b0c27`) from [Mesa !46048](https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/46048) as `Patch3`. It corrects the `lp_test_arit` expectation for the generic rounding path. On riscv64, `round.v1` and `round.v4` round ±0.5 to ±1 where the test expected signed zero. The patch leaves runtime rounding and the `%check` invocation unchanged.

## Recorded RPM build invocation

PASS (native openRuyi container rpmbuild).

```sh
rpmbuild \
  -ba \
  --define \
  'autorelease 1%{?dist}' \
  --define \
  'autochangelog %{nil}' \
  --define \
  'dist .nor.it20261221on' \
  --define \
  'bcond_override_default_tests 1' \
  --define \
  '_topdir /tmp/rpmbuild' \
  --define \
  '_sourcedir /bundle/mesa' \
  --define \
  '_smp_build_ncpus 6' \
  /bundle/mesa/mesa.spec
```

Exit: **0**.

Build-time checks: <code>{&quot;Ok&quot;: 106, &quot;Fail&quot;: 0, &quot;Skipped&quot;: 1}</code>.

## Meson output

```sh
/usr/bin/meson test -C riscv64-openruyi-linux -j6 --print-errorlogs
```

```text
 79/107 nouveau - mesa:nvk_rs                                 SKIP             0.01s
 98/107 llvmpipe - mesa:lp_test_arit                          OK               0.49s
Ok:                106
Fail:              0
Skipped:           1
```

[Complete build logs](https://github.com/berial23/openRuyi/blob/286367fcaa2c7f963178a0fb87ffd4a7107d0270/artifacts/mesa/native-b8ca34ab3f84/riscv64/ON/build-logs.tar.gz) · [Installation and smoke checks](README.md#riscv64-on)
