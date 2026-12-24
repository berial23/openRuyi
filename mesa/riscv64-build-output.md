# Mesa 26.3.2 — riscv64 ON build

[Validation report](README.md#riscv64-on) · [Build output](appendix.md#riscv64-on)

Keep the four Mesa 26.3.2 patches and backport [Mesa !46048, commit `924b0c27`](https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/46048) as `Patch5`. It corrects the expected result for fallback rounding in `lp_test_arit` without changing runtime rounding or the `%check` command.

## Recorded RPM build invocation

```sh
rpmbuild -ba --define 'autorelease 1%{?dist}' --define 'autochangelog %{nil}' --define 'dist .nor.it20261223on' --define 'bcond_override_default_tests 1' --define '_topdir /tmp/rpmbuild' --define '_sourcedir /bundle/mesa' --define '_smp_build_ncpus 6' /bundle/mesa/mesa.spec
```

```sh
/usr/bin/meson test -C riscv64-openruyi-linux -j6 --print-errorlogs
```

```text
 79/107 nouveau - mesa:nvk_rs                                 SKIP             0.02s
 98/107 llvmpipe - mesa:lp_test_arit                          OK               0.49s
Ok:                106
Fail:              0
Skipped:           1
```

[Build-time skip and installed program output](riscv64-commands-and-output.md#riscv64-on)
