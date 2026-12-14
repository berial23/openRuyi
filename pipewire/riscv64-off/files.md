# Installed test files — riscv64 / tests OFF

[Profile overview](README.md) · [Commands and results](tests.md)

**No macro-controlled installed test payload was present.** The recorded absence check passed.

The 83 paths used for the OFF absence check are listed in the [same-architecture ON file inventory](../riscv64-on/files.md).

Additional SPEC-based negative checks:

```text
/usr/libexec/installed-tests/pipewire-*/*
/usr/share/installed-tests/pipewire-*/*
```

The exact absence check is implemented in the recorded [execution harness](README.md#scripts-and-files); installation and smoke commands are shown in [the command ledger](commands.md).
