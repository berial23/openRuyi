# glib 2.90.2 — installation validation

This report covers the unchanged openRuyi SPEC with `%bcond tests 1`. Each architecture was tested in fresh openRuyi Creek containers with optional test installation disabled and enabled.

<a id="results"></a>

## Final results

| Architecture | Tests | Build | Install / file check / smoke | Installed test outcome |
|---|---|---|---|---|
| x86_64 | OFF | PASS (OBS) | PASS / PASS_ABSENT / PASS | Macro-controlled test payload absent, verified |
| x86_64 | ON | PASS (OBS) | PASS / PASS / PASS | 310 passed; 32 passed with upstream skips; 1 skipped by upstream |
| riscv64 | OFF | PASS (OBS) | PASS / PASS_ABSENT / PASS | Macro-controlled test payload absent, verified |
| riscv64 | ON | PASS (OBS) | PASS / PASS / PASS | 311 passed; 31 passed with upstream skips; 1 skipped by upstream |

## Findings and limits

All four primary builds passed. On each architecture, 342 of the 343 installed entries passed, including those with individual subtests skipped. Upstream skipped `static-link.test` with exit code 77.

The separate `glib:bootstrap` build failed only on x86_64 with tests enabled. The `/write-env-null` check in `memory-monitor-psi-env-set` expected a warning level of −1 but received 50. The bootstrap flavor was checked at build time only.

## Installed test results

The tables list the upstream test entries and process exit codes for builds with tests enabled. A passing entry can include skipped subtests.

<a id="x86_64-off"></a>

### x86_64 with tests disabled

Installation and smoke checks passed. The optional test files were absent.

<a id="x86_64-on"></a>

### x86_64 with tests enabled

| Test entry | Result | Exit code |
|---|---|---:|
| `assert-msg-test.py.test` | Passed with upstream skips | 0 |
| `callable-info.test` | Passed with upstream skips | 0 |
| `cancellable.test` | Passed with upstream skips | 0 |
| `collate.test` | Passed with upstream skips | 0 |
| `contenttype.test` | Passed with upstream skips | 0 |
| `date.test` | Passed with upstream skips | 0 |
| `defaultvalue.test` | Passed with upstream skips | 0 |
| `environment.test` | Passed with upstream skips | 0 |
| `error.test` | Passed with upstream skips | 0 |
| `file.test` | Passed with upstream skips | 0 |
| `fileutils.test` | Passed with upstream skips | 0 |
| `g-file-info-filesystem-readonly.test` | Passed with upstream skips | 0 |
| `gdatetime.test` | Passed with upstream skips | 0 |
| `gdbus-export.test` | Passed with upstream skips | 0 |
| `gdbus-server-auth.test` | Passed with upstream skips | 0 |
| `gdbus-tool.py.test` | Passed with upstream skips | 0 |
| `gio-tool.py.test` | Passed with upstream skips | 0 |
| `mainloop.test` | Passed with upstream skips | 0 |
| `memory-monitor-dbus.test` | Passed with upstream skips | 0 |
| `memory-monitor-portal.test` | Passed with upstream skips | 0 |
| `object.test` | Passed with upstream skips | 0 |
| `param.test` | Passed with upstream skips | 0 |
| `power-profile-monitor-dbus.test` | Passed with upstream skips | 0 |
| `power-profile-monitor-portal.test` | Passed with upstream skips | 0 |
| `print.test` | Passed with upstream skips | 0 |
| `search-utils.test` | Passed with upstream skips | 0 |
| `socket.test` | Passed with upstream skips | 0 |
| `static-link.test` | Skipped by upstream | 77 |
| `strfuncs.test` | Passed with upstream skips | 0 |
| `task.test` | Passed with upstream skips | 0 |
| `trash.test` | Passed with upstream skips | 0 |
| `unicode-normalize.test` | Passed with upstream skips | 0 |
| `unicode.test` | Passed with upstream skips | 0 |
| `1bit-mutex.test` | Passed | 0 |
| `642026-ec.test` | Passed | 0 |
| `642026.test` | Passed | 0 |
| `accumulator.test` | Passed | 0 |
| `actions.test` | Passed | 0 |
| `application-command-line.test` | Passed | 0 |
| `appmonitor.test` | Passed | 0 |
| `array-test.test` | Passed | 0 |
| `async-close-output-stream.test` | Passed | 0 |
| `async-splice-output-stream.test` | Passed | 0 |
| `asyncqueue.test` | Passed | 0 |
| `atomic-c-11.test` | Passed | 0 |
| `atomic-c-17.test` | Passed | 0 |
| `atomic-c-23.test` | Passed | 0 |
| `atomic-c-89.test` | Passed | 0 |
| `atomic-c-99.test` | Passed | 0 |
| `atomic.test` | Passed | 0 |
| `autoptr-gio.test` | Passed | 0 |
| `autoptr-girepository.test` | Passed | 0 |
| `autoptr.test` | Passed | 0 |
| `base64.test` | Passed | 0 |
| `basic-signals.test` | Passed | 0 |
| `basics-gobject.test` | Passed | 0 |
| `binding.test` | Passed | 0 |
| `bindinggroup.test` | Passed | 0 |
| `bitlock.test` | Passed | 0 |
| `bookmarkfile.test` | Passed | 0 |
| `boxed.test` | Passed | 0 |
| `buffered-input-stream.test` | Passed | 0 |
| `buffered-output-stream.test` | Passed | 0 |
| `bytes.test` | Passed | 0 |
| `cache.test` | Passed | 0 |
| `charset.test` | Passed | 0 |
| `checksum.test` | Passed | 0 |
| `closure-refcount.test` | Passed | 0 |
| `closure.test` | Passed | 0 |
| `cmph-bdz.test` | Passed | 0 |
| `codegen.py.test` | Passed | 0 |
| `completion.test` | Passed | 0 |
| `cond.test` | Passed | 0 |
| `contexts.test` | Passed | 0 |
| `convert.test` | Passed | 0 |
| `converter-stream.test` | Passed | 0 |
| `converter.test` | Passed | 0 |
| `credentials.test` | Passed | 0 |
| `custom-dispatch.test` | Passed | 0 |
| `cxx-03.test` | Passed | 0 |
| `cxx-11.test` | Passed | 0 |
| `cxx-14.test` | Passed | 0 |
| `cxx-17.test` | Passed | 0 |
| `cxx-20.test` | Passed | 0 |
| `cxx-23.test` | Passed | 0 |
| `cxx-2c.test` | Passed | 0 |
| `cxx-98.test` | Passed | 0 |
| `cxx.test` | Passed | 0 |
| `data-input-stream.test` | Passed | 0 |
| `data-output-stream.test` | Passed | 0 |
| `dataset.test` | Passed | 0 |
| `dbus-appinfo.test` | Passed | 0 |
| `debugcontroller.test` | Passed | 0 |
| `defaultiface.test` | Passed | 0 |
| `deftype.test` | Passed | 0 |
| `deprecated-properties.test` | Passed | 0 |
| `dir.test` | Passed | 0 |
| `documentportal.test` | Passed | 0 |
| `dump.test` | Passed | 0 |
| `dynamictests.test` | Passed | 0 |
| `dynamictype.test` | Passed | 0 |
| `enums.test` | Passed | 0 |
| `fdo-notification-backend.test` | Passed | 0 |
| `field-info.test` | Passed | 0 |
| `file-enumerator.test` | Passed | 0 |
| `file-thumbnail.test` | Passed | 0 |
| `fileattributematcher.test` | Passed | 0 |
| `filenamecompleter.test` | Passed | 0 |
| `filter-streams.test` | Passed | 0 |
| `flags.test` | Passed | 0 |
| `function-info.test` | Passed | 0 |
| `g-file-info.test` | Passed | 0 |
| `g-file.test` | Passed | 0 |
| `g-icon.test` | Passed | 0 |
| `gapplication.test` | Passed | 0 |
| `gdbus-address-get-session.test` | Passed | 0 |
| `gdbus-addresses.test` | Passed | 0 |
| `gdbus-auth-mechanism-sha1.test` | Passed | 0 |
| `gdbus-auth.test` | Passed | 0 |
| `gdbus-bz627724.test` | Passed | 0 |
| `gdbus-close-pending.test` | Passed | 0 |
| `gdbus-connection-flush.test` | Passed | 0 |
| `gdbus-connection-loss.test` | Passed | 0 |
| `gdbus-connection-slow.test` | Passed | 0 |
| `gdbus-connection.test` | Passed | 0 |
| `gdbus-error.test` | Passed | 0 |
| `gdbus-exit-on-close.test` | Passed | 0 |
| `gdbus-introspection.test` | Passed | 0 |
| `gdbus-message.test` | Passed | 0 |
| `gdbus-method-invocation.test` | Passed | 0 |
| `gdbus-names.test` | Passed | 0 |
| `gdbus-non-socket.test` | Passed | 0 |
| `gdbus-peer-object-manager.test` | Passed | 0 |
| `gdbus-peer.test` | Passed | 0 |
| `gdbus-proxy-threads.test` | Passed | 0 |
| `gdbus-proxy-unique-name.test` | Passed | 0 |
| `gdbus-proxy-well-known-name.test` | Passed | 0 |
| `gdbus-proxy.test` | Passed | 0 |
| `gdbus-sasl.test` | Passed | 0 |
| `gdbus-subscribe.test` | Passed | 0 |
| `gdbus-test-codegen-min-required-2-64.test` | Passed | 0 |
| `gdbus-test-codegen-old.test` | Passed | 0 |
| `gdbus-test-codegen.test` | Passed | 0 |
| `gdbus-threading.test` | Passed | 0 |
| `genmarshal.py.test` | Passed | 0 |
| `gi-compile-repository.py.test` | Passed | 0 |
| `gi-inspect-typelib.py.test` | Passed | 0 |
| `giomodule.test` | Passed | 0 |
| `glistmodel.test` | Passed | 0 |
| `gmenumodel.test` | Passed | 0 |
| `gnotification.test` | Passed | 0 |
| `gobject-private.test` | Passed | 0 |
| `gobject-query.py.test` | Passed | 0 |
| `gsocketclient-slow.test` | Passed | 0 |
| `gsubprocess.test` | Passed | 0 |
| `gthash.test` | Passed | 0 |
| `gutils-user-database.test` | Passed | 0 |
| `guuid.test` | Passed | 0 |
| `gvariant.test` | Passed | 0 |
| `hash.test` | Passed | 0 |
| `hmac.test` | Passed | 0 |
| `hook.test` | Passed | 0 |
| `hostutils.test` | Passed | 0 |
| `ifaceproperties.test` | Passed | 0 |
| `include.test` | Passed | 0 |
| `inet-address.test` | Passed | 0 |
| `init.test` | Passed | 0 |
| `io-channel-basic.test` | Passed | 0 |
| `io-channel.test` | Passed | 0 |
| `io-stream.test` | Passed | 0 |
| `iptosmessage.test` | Passed | 0 |
| `ir-parser.test` | Passed | 0 |
| `keyfile.test` | Passed | 0 |
| `list.test` | Passed | 0 |
| `live-g-file.test` | Passed | 0 |
| `logging.test` | Passed | 0 |
| `macros-c-11.test` | Passed | 0 |
| `macros-c-17.test` | Passed | 0 |
| `macros-c-23.test` | Passed | 0 |
| `macros-c-89.test` | Passed | 0 |
| `macros-c-99.test` | Passed | 0 |
| `macros.test` | Passed | 0 |
| `mappedfile.test` | Passed | 0 |
| `mapping.test` | Passed | 0 |
| `markup-collect.test` | Passed | 0 |
| `markup-escape.test` | Passed | 0 |
| `markup-parse.test` | Passed | 0 |
| `markup-subparser.test` | Passed | 0 |
| `markup.test` | Passed | 0 |
| `mem-overflow.test` | Passed | 0 |
| `memchunk.test` | Passed | 0 |
| `memory-input-stream.test` | Passed | 0 |
| `memory-monitor-poll.test` | Passed | 0 |
| `memory-monitor-psi-env-set.test` | Passed | 0 |
| `memory-monitor-psi.test` | Passed | 0 |
| `memory-monitor.test` | Passed | 0 |
| `memory-output-stream.test` | Passed | 0 |
| `memory-settings-backend.test` | Passed | 0 |
| `messages-low-memory.py.test` | Passed | 0 |
| `mimeapps.test` | Passed | 0 |
| `mkenums.py.test` | Passed | 0 |
| `module-test-library.test` | Passed | 0 |
| `module-test-plugin.test` | Passed | 0 |
| `monotonic-time.test` | Passed | 0 |
| `mount-operation.test` | Passed | 0 |
| `mutex.test` | Passed | 0 |
| `network-address.test` | Passed | 0 |
| `network-monitor-race.test` | Passed | 0 |
| `network-monitor.test` | Passed | 0 |
| `node.test` | Passed | 0 |
| `notify-init.test` | Passed | 0 |
| `notify-init2.test` | Passed | 0 |
| `null-settings-backend.test` | Passed | 0 |
| `object-info.test` | Passed | 0 |
| `objects-refcount1.test` | Passed | 0 |
| `objects-refcount2.test` | Passed | 0 |
| `once.test` | Passed | 0 |
| `onceinit.test` | Passed | 0 |
| `option-argv0.test` | Passed | 0 |
| `option-context.test` | Passed | 0 |
| `overflow-fallback.test` | Passed | 0 |
| `overflow.test` | Passed | 0 |
| `override.test` | Passed | 0 |
| `pathbuf.test` | Passed | 0 |
| `pattern.test` | Passed | 0 |
| `performance-threaded.test` | Passed | 0 |
| `performance.test` | Passed | 0 |
| `permission.test` | Passed | 0 |
| `poll-fdset.test` | Passed | 0 |
| `pollable.test` | Passed | 0 |
| `portal-support-env-var.test` | Passed | 0 |
| `portal-support-flatpak-full.test` | Passed | 0 |
| `portal-support-flatpak-gsettings-only.test` | Passed | 0 |
| `portal-support-flatpak-network-only.test` | Passed | 0 |
| `portal-support-flatpak-none.test` | Passed | 0 |
| `portal-support-none.test` | Passed | 0 |
| `portal-support-snap-classic.test` | Passed | 0 |
| `portal-support-snap.test` | Passed | 0 |
| `power-profile-monitor.test` | Passed | 0 |
| `private.test` | Passed | 0 |
| `properties-introspection.test` | Passed | 0 |
| `properties-refcount1.test` | Passed | 0 |
| `properties-refcount2.test` | Passed | 0 |
| `properties-refcount3.test` | Passed | 0 |
| `properties-refcount4.test` | Passed | 0 |
| `properties.test` | Passed | 0 |
| `protocol.test` | Passed | 0 |
| `proxy-test.test` | Passed | 0 |
| `qdata.test` | Passed | 0 |
| `queue.test` | Passed | 0 |
| `rand.test` | Passed | 0 |
| `rcbox.test` | Passed | 0 |
| `readwrite.test` | Passed | 0 |
| `rec-mutex.test` | Passed | 0 |
| `refcount-macro.test` | Passed | 0 |
| `refcount.test` | Passed | 0 |
| `reference.test` | Passed | 0 |
| `references.test` | Passed | 0 |
| `refstring.test` | Passed | 0 |
| `regex.test` | Passed | 0 |
| `registered-type-info.test` | Passed | 0 |
| `relation.test` | Passed | 0 |
| `repository-search-paths.test` | Passed | 0 |
| `repository.test` | Passed | 0 |
| `resolver-parsing.test` | Passed | 0 |
| `resources.test` | Passed | 0 |
| `rwlock.test` | Passed | 0 |
| `sandbox.test` | Passed | 0 |
| `scannerapi.test` | Passed | 0 |
| `sequence.test` | Passed | 0 |
| `shell.test` | Passed | 0 |
| `signal-handler.test` | Passed | 0 |
| `signalgroup.test` | Passed | 0 |
| `signals-refcount1.test` | Passed | 0 |
| `signals-refcount2.test` | Passed | 0 |
| `signals-refcount3.test` | Passed | 0 |
| `signals-refcount4.test` | Passed | 0 |
| `signals.test` | Passed | 0 |
| `simple-async-result.test` | Passed | 0 |
| `simple-proxy.test` | Passed | 0 |
| `singleton.test` | Passed | 0 |
| `sleepy-stream.test` | Passed | 0 |
| `slice.test` | Passed | 0 |
| `slist.test` | Passed | 0 |
| `socket-address.test` | Passed | 0 |
| `socket-listener.test` | Passed | 0 |
| `socket-service.test` | Passed | 0 |
| `sort.test` | Passed | 0 |
| `spawn-multithreaded.test` | Passed | 0 |
| `spawn-path-search.test` | Passed | 0 |
| `spawn-singlethread.test` | Passed | 0 |
| `spawn-test.test` | Passed | 0 |
| `srvtarget.test` | Passed | 0 |
| `stream-rw_all.test` | Passed | 0 |
| `string.test` | Passed | 0 |
| `struct-info.test` | Passed | 0 |
| `strvbuilder.test` | Passed | 0 |
| `test-printf.test` | Passed | 0 |
| `testfilemonitor.test` | Passed | 0 |
| `testing-nonfatal.test` | Passed | 0 |
| `testing.test` | Passed | 0 |
| `thread-deprecated.test` | Passed | 0 |
| `thread-pool-slow.test` | Passed | 0 |
| `thread-pool.test` | Passed | 0 |
| `thread.test` | Passed | 0 |
| `threadtests.test` | Passed | 0 |
| `throws.test` | Passed | 0 |
| `thumbnail-verification.test` | Passed | 0 |
| `timeout.test` | Passed | 0 |
| `timer.test` | Passed | 0 |
| `tls-bindings.test` | Passed | 0 |
| `tls-certificate.test` | Passed | 0 |
| `tls-database.test` | Passed | 0 |
| `tls-interaction.test` | Passed | 0 |
| `tree.test` | Passed | 0 |
| `type-flags.test` | Passed | 0 |
| `type.test` | Passed | 0 |
| `types.test` | Passed | 0 |
| `unicode-encoding.test` | Passed | 0 |
| `union-info.test` | Passed | 0 |
| `unix-fd.test` | Passed | 0 |
| `unix-mounts.test` | Passed | 0 |
| `unix-streams.test` | Passed | 0 |
| `unix.test` | Passed | 0 |
| `uri.test` | Passed | 0 |
| `utf8-misc.test` | Passed | 0 |
| `utf8-performance.test` | Passed | 0 |
| `utf8-pointer.test` | Passed | 0 |
| `utf8-private.test` | Passed | 0 |
| `utf8-validate.test` | Passed | 0 |
| `utils-c-11.test` | Passed | 0 |
| `utils-c-17.test` | Passed | 0 |
| `utils-c-23.test` | Passed | 0 |
| `utils-c-89.test` | Passed | 0 |
| `utils-c-99.test` | Passed | 0 |
| `utils-isolated.test` | Passed | 0 |
| `utils-unisolated.test` | Passed | 0 |
| `utils.test` | Passed | 0 |
| `value.test` | Passed | 0 |
| `vfs.test` | Passed | 0 |
| `volumemonitor.test` | Passed | 0 |
| `win32-appinfo.test` | Passed | 0 |
| `gdbus-overflow` | Passed | 0 |

<a id="riscv64-off"></a>

### riscv64 with tests disabled

Installation and smoke checks passed. The optional test files were absent.

<a id="riscv64-on"></a>

### riscv64 with tests enabled

| Test entry | Result | Exit code |
|---|---|---:|
| `assert-msg-test.py.test` | Passed with upstream skips | 0 |
| `callable-info.test` | Passed with upstream skips | 0 |
| `cancellable.test` | Passed with upstream skips | 0 |
| `collate.test` | Passed with upstream skips | 0 |
| `contenttype.test` | Passed with upstream skips | 0 |
| `date.test` | Passed with upstream skips | 0 |
| `defaultvalue.test` | Passed with upstream skips | 0 |
| `environment.test` | Passed with upstream skips | 0 |
| `error.test` | Passed with upstream skips | 0 |
| `file.test` | Passed with upstream skips | 0 |
| `fileutils.test` | Passed with upstream skips | 0 |
| `g-file-info-filesystem-readonly.test` | Passed with upstream skips | 0 |
| `gdatetime.test` | Passed with upstream skips | 0 |
| `gdbus-export.test` | Passed with upstream skips | 0 |
| `gdbus-server-auth.test` | Passed with upstream skips | 0 |
| `gio-tool.py.test` | Passed with upstream skips | 0 |
| `mainloop.test` | Passed with upstream skips | 0 |
| `memory-monitor-dbus.test` | Passed with upstream skips | 0 |
| `memory-monitor-portal.test` | Passed with upstream skips | 0 |
| `object.test` | Passed with upstream skips | 0 |
| `param.test` | Passed with upstream skips | 0 |
| `power-profile-monitor-dbus.test` | Passed with upstream skips | 0 |
| `power-profile-monitor-portal.test` | Passed with upstream skips | 0 |
| `print.test` | Passed with upstream skips | 0 |
| `search-utils.test` | Passed with upstream skips | 0 |
| `socket.test` | Passed with upstream skips | 0 |
| `static-link.test` | Skipped by upstream | 77 |
| `strfuncs.test` | Passed with upstream skips | 0 |
| `task.test` | Passed with upstream skips | 0 |
| `trash.test` | Passed with upstream skips | 0 |
| `unicode-normalize.test` | Passed with upstream skips | 0 |
| `unicode.test` | Passed with upstream skips | 0 |
| `1bit-mutex.test` | Passed | 0 |
| `642026-ec.test` | Passed | 0 |
| `642026.test` | Passed | 0 |
| `accumulator.test` | Passed | 0 |
| `actions.test` | Passed | 0 |
| `application-command-line.test` | Passed | 0 |
| `appmonitor.test` | Passed | 0 |
| `array-test.test` | Passed | 0 |
| `async-close-output-stream.test` | Passed | 0 |
| `async-splice-output-stream.test` | Passed | 0 |
| `asyncqueue.test` | Passed | 0 |
| `atomic-c-11.test` | Passed | 0 |
| `atomic-c-17.test` | Passed | 0 |
| `atomic-c-23.test` | Passed | 0 |
| `atomic-c-89.test` | Passed | 0 |
| `atomic-c-99.test` | Passed | 0 |
| `atomic.test` | Passed | 0 |
| `autoptr-gio.test` | Passed | 0 |
| `autoptr-girepository.test` | Passed | 0 |
| `autoptr.test` | Passed | 0 |
| `base64.test` | Passed | 0 |
| `basic-signals.test` | Passed | 0 |
| `basics-gobject.test` | Passed | 0 |
| `binding.test` | Passed | 0 |
| `bindinggroup.test` | Passed | 0 |
| `bitlock.test` | Passed | 0 |
| `bookmarkfile.test` | Passed | 0 |
| `boxed.test` | Passed | 0 |
| `buffered-input-stream.test` | Passed | 0 |
| `buffered-output-stream.test` | Passed | 0 |
| `bytes.test` | Passed | 0 |
| `cache.test` | Passed | 0 |
| `charset.test` | Passed | 0 |
| `checksum.test` | Passed | 0 |
| `closure-refcount.test` | Passed | 0 |
| `closure.test` | Passed | 0 |
| `cmph-bdz.test` | Passed | 0 |
| `codegen.py.test` | Passed | 0 |
| `completion.test` | Passed | 0 |
| `cond.test` | Passed | 0 |
| `contexts.test` | Passed | 0 |
| `convert.test` | Passed | 0 |
| `converter-stream.test` | Passed | 0 |
| `converter.test` | Passed | 0 |
| `credentials.test` | Passed | 0 |
| `custom-dispatch.test` | Passed | 0 |
| `cxx-03.test` | Passed | 0 |
| `cxx-11.test` | Passed | 0 |
| `cxx-14.test` | Passed | 0 |
| `cxx-17.test` | Passed | 0 |
| `cxx-20.test` | Passed | 0 |
| `cxx-23.test` | Passed | 0 |
| `cxx-2c.test` | Passed | 0 |
| `cxx-98.test` | Passed | 0 |
| `cxx.test` | Passed | 0 |
| `data-input-stream.test` | Passed | 0 |
| `data-output-stream.test` | Passed | 0 |
| `dataset.test` | Passed | 0 |
| `dbus-appinfo.test` | Passed | 0 |
| `debugcontroller.test` | Passed | 0 |
| `defaultiface.test` | Passed | 0 |
| `deftype.test` | Passed | 0 |
| `deprecated-properties.test` | Passed | 0 |
| `dir.test` | Passed | 0 |
| `documentportal.test` | Passed | 0 |
| `dump.test` | Passed | 0 |
| `dynamictests.test` | Passed | 0 |
| `dynamictype.test` | Passed | 0 |
| `enums.test` | Passed | 0 |
| `fdo-notification-backend.test` | Passed | 0 |
| `field-info.test` | Passed | 0 |
| `file-enumerator.test` | Passed | 0 |
| `file-thumbnail.test` | Passed | 0 |
| `fileattributematcher.test` | Passed | 0 |
| `filenamecompleter.test` | Passed | 0 |
| `filter-streams.test` | Passed | 0 |
| `flags.test` | Passed | 0 |
| `function-info.test` | Passed | 0 |
| `g-file-info.test` | Passed | 0 |
| `g-file.test` | Passed | 0 |
| `g-icon.test` | Passed | 0 |
| `gapplication.test` | Passed | 0 |
| `gdbus-address-get-session.test` | Passed | 0 |
| `gdbus-addresses.test` | Passed | 0 |
| `gdbus-auth-mechanism-sha1.test` | Passed | 0 |
| `gdbus-auth.test` | Passed | 0 |
| `gdbus-bz627724.test` | Passed | 0 |
| `gdbus-close-pending.test` | Passed | 0 |
| `gdbus-connection-flush.test` | Passed | 0 |
| `gdbus-connection-loss.test` | Passed | 0 |
| `gdbus-connection-slow.test` | Passed | 0 |
| `gdbus-connection.test` | Passed | 0 |
| `gdbus-error.test` | Passed | 0 |
| `gdbus-exit-on-close.test` | Passed | 0 |
| `gdbus-introspection.test` | Passed | 0 |
| `gdbus-message.test` | Passed | 0 |
| `gdbus-method-invocation.test` | Passed | 0 |
| `gdbus-names.test` | Passed | 0 |
| `gdbus-non-socket.test` | Passed | 0 |
| `gdbus-peer-object-manager.test` | Passed | 0 |
| `gdbus-peer.test` | Passed | 0 |
| `gdbus-proxy-threads.test` | Passed | 0 |
| `gdbus-proxy-unique-name.test` | Passed | 0 |
| `gdbus-proxy-well-known-name.test` | Passed | 0 |
| `gdbus-proxy.test` | Passed | 0 |
| `gdbus-sasl.test` | Passed | 0 |
| `gdbus-subscribe.test` | Passed | 0 |
| `gdbus-test-codegen-min-required-2-64.test` | Passed | 0 |
| `gdbus-test-codegen-old.test` | Passed | 0 |
| `gdbus-test-codegen.test` | Passed | 0 |
| `gdbus-threading.test` | Passed | 0 |
| `gdbus-tool.py.test` | Passed | 0 |
| `genmarshal.py.test` | Passed | 0 |
| `gi-compile-repository.py.test` | Passed | 0 |
| `gi-inspect-typelib.py.test` | Passed | 0 |
| `giomodule.test` | Passed | 0 |
| `glistmodel.test` | Passed | 0 |
| `gmenumodel.test` | Passed | 0 |
| `gnotification.test` | Passed | 0 |
| `gobject-private.test` | Passed | 0 |
| `gobject-query.py.test` | Passed | 0 |
| `gsocketclient-slow.test` | Passed | 0 |
| `gsubprocess.test` | Passed | 0 |
| `gthash.test` | Passed | 0 |
| `gutils-user-database.test` | Passed | 0 |
| `guuid.test` | Passed | 0 |
| `gvariant.test` | Passed | 0 |
| `hash.test` | Passed | 0 |
| `hmac.test` | Passed | 0 |
| `hook.test` | Passed | 0 |
| `hostutils.test` | Passed | 0 |
| `ifaceproperties.test` | Passed | 0 |
| `include.test` | Passed | 0 |
| `inet-address.test` | Passed | 0 |
| `init.test` | Passed | 0 |
| `io-channel-basic.test` | Passed | 0 |
| `io-channel.test` | Passed | 0 |
| `io-stream.test` | Passed | 0 |
| `iptosmessage.test` | Passed | 0 |
| `ir-parser.test` | Passed | 0 |
| `keyfile.test` | Passed | 0 |
| `list.test` | Passed | 0 |
| `live-g-file.test` | Passed | 0 |
| `logging.test` | Passed | 0 |
| `macros-c-11.test` | Passed | 0 |
| `macros-c-17.test` | Passed | 0 |
| `macros-c-23.test` | Passed | 0 |
| `macros-c-89.test` | Passed | 0 |
| `macros-c-99.test` | Passed | 0 |
| `macros.test` | Passed | 0 |
| `mappedfile.test` | Passed | 0 |
| `mapping.test` | Passed | 0 |
| `markup-collect.test` | Passed | 0 |
| `markup-escape.test` | Passed | 0 |
| `markup-parse.test` | Passed | 0 |
| `markup-subparser.test` | Passed | 0 |
| `markup.test` | Passed | 0 |
| `mem-overflow.test` | Passed | 0 |
| `memchunk.test` | Passed | 0 |
| `memory-input-stream.test` | Passed | 0 |
| `memory-monitor-poll.test` | Passed | 0 |
| `memory-monitor-psi-env-set.test` | Passed | 0 |
| `memory-monitor-psi.test` | Passed | 0 |
| `memory-monitor.test` | Passed | 0 |
| `memory-output-stream.test` | Passed | 0 |
| `memory-settings-backend.test` | Passed | 0 |
| `messages-low-memory.py.test` | Passed | 0 |
| `mimeapps.test` | Passed | 0 |
| `mkenums.py.test` | Passed | 0 |
| `module-test-library.test` | Passed | 0 |
| `module-test-plugin.test` | Passed | 0 |
| `monotonic-time.test` | Passed | 0 |
| `mount-operation.test` | Passed | 0 |
| `mutex.test` | Passed | 0 |
| `network-address.test` | Passed | 0 |
| `network-monitor-race.test` | Passed | 0 |
| `network-monitor.test` | Passed | 0 |
| `node.test` | Passed | 0 |
| `notify-init.test` | Passed | 0 |
| `notify-init2.test` | Passed | 0 |
| `null-settings-backend.test` | Passed | 0 |
| `object-info.test` | Passed | 0 |
| `objects-refcount1.test` | Passed | 0 |
| `objects-refcount2.test` | Passed | 0 |
| `once.test` | Passed | 0 |
| `onceinit.test` | Passed | 0 |
| `option-argv0.test` | Passed | 0 |
| `option-context.test` | Passed | 0 |
| `overflow-fallback.test` | Passed | 0 |
| `overflow.test` | Passed | 0 |
| `override.test` | Passed | 0 |
| `pathbuf.test` | Passed | 0 |
| `pattern.test` | Passed | 0 |
| `performance-threaded.test` | Passed | 0 |
| `performance.test` | Passed | 0 |
| `permission.test` | Passed | 0 |
| `poll-fdset.test` | Passed | 0 |
| `pollable.test` | Passed | 0 |
| `portal-support-env-var.test` | Passed | 0 |
| `portal-support-flatpak-full.test` | Passed | 0 |
| `portal-support-flatpak-gsettings-only.test` | Passed | 0 |
| `portal-support-flatpak-network-only.test` | Passed | 0 |
| `portal-support-flatpak-none.test` | Passed | 0 |
| `portal-support-none.test` | Passed | 0 |
| `portal-support-snap-classic.test` | Passed | 0 |
| `portal-support-snap.test` | Passed | 0 |
| `power-profile-monitor.test` | Passed | 0 |
| `private.test` | Passed | 0 |
| `properties-introspection.test` | Passed | 0 |
| `properties-refcount1.test` | Passed | 0 |
| `properties-refcount2.test` | Passed | 0 |
| `properties-refcount3.test` | Passed | 0 |
| `properties-refcount4.test` | Passed | 0 |
| `properties.test` | Passed | 0 |
| `protocol.test` | Passed | 0 |
| `proxy-test.test` | Passed | 0 |
| `qdata.test` | Passed | 0 |
| `queue.test` | Passed | 0 |
| `rand.test` | Passed | 0 |
| `rcbox.test` | Passed | 0 |
| `readwrite.test` | Passed | 0 |
| `rec-mutex.test` | Passed | 0 |
| `refcount-macro.test` | Passed | 0 |
| `refcount.test` | Passed | 0 |
| `reference.test` | Passed | 0 |
| `references.test` | Passed | 0 |
| `refstring.test` | Passed | 0 |
| `regex.test` | Passed | 0 |
| `registered-type-info.test` | Passed | 0 |
| `relation.test` | Passed | 0 |
| `repository-search-paths.test` | Passed | 0 |
| `repository.test` | Passed | 0 |
| `resolver-parsing.test` | Passed | 0 |
| `resources.test` | Passed | 0 |
| `rwlock.test` | Passed | 0 |
| `sandbox.test` | Passed | 0 |
| `scannerapi.test` | Passed | 0 |
| `sequence.test` | Passed | 0 |
| `shell.test` | Passed | 0 |
| `signal-handler.test` | Passed | 0 |
| `signalgroup.test` | Passed | 0 |
| `signals-refcount1.test` | Passed | 0 |
| `signals-refcount2.test` | Passed | 0 |
| `signals-refcount3.test` | Passed | 0 |
| `signals-refcount4.test` | Passed | 0 |
| `signals.test` | Passed | 0 |
| `simple-async-result.test` | Passed | 0 |
| `simple-proxy.test` | Passed | 0 |
| `singleton.test` | Passed | 0 |
| `sleepy-stream.test` | Passed | 0 |
| `slice.test` | Passed | 0 |
| `slist.test` | Passed | 0 |
| `socket-address.test` | Passed | 0 |
| `socket-listener.test` | Passed | 0 |
| `socket-service.test` | Passed | 0 |
| `sort.test` | Passed | 0 |
| `spawn-multithreaded.test` | Passed | 0 |
| `spawn-path-search.test` | Passed | 0 |
| `spawn-singlethread.test` | Passed | 0 |
| `spawn-test.test` | Passed | 0 |
| `srvtarget.test` | Passed | 0 |
| `stream-rw_all.test` | Passed | 0 |
| `string.test` | Passed | 0 |
| `struct-info.test` | Passed | 0 |
| `strvbuilder.test` | Passed | 0 |
| `test-printf.test` | Passed | 0 |
| `testfilemonitor.test` | Passed | 0 |
| `testing-nonfatal.test` | Passed | 0 |
| `testing.test` | Passed | 0 |
| `thread-deprecated.test` | Passed | 0 |
| `thread-pool-slow.test` | Passed | 0 |
| `thread-pool.test` | Passed | 0 |
| `thread.test` | Passed | 0 |
| `threadtests.test` | Passed | 0 |
| `throws.test` | Passed | 0 |
| `thumbnail-verification.test` | Passed | 0 |
| `timeout.test` | Passed | 0 |
| `timer.test` | Passed | 0 |
| `tls-bindings.test` | Passed | 0 |
| `tls-certificate.test` | Passed | 0 |
| `tls-database.test` | Passed | 0 |
| `tls-interaction.test` | Passed | 0 |
| `tree.test` | Passed | 0 |
| `type-flags.test` | Passed | 0 |
| `type.test` | Passed | 0 |
| `types.test` | Passed | 0 |
| `unicode-encoding.test` | Passed | 0 |
| `union-info.test` | Passed | 0 |
| `unix-fd.test` | Passed | 0 |
| `unix-mounts.test` | Passed | 0 |
| `unix-streams.test` | Passed | 0 |
| `unix.test` | Passed | 0 |
| `uri.test` | Passed | 0 |
| `utf8-misc.test` | Passed | 0 |
| `utf8-performance.test` | Passed | 0 |
| `utf8-pointer.test` | Passed | 0 |
| `utf8-private.test` | Passed | 0 |
| `utf8-validate.test` | Passed | 0 |
| `utils-c-11.test` | Passed | 0 |
| `utils-c-17.test` | Passed | 0 |
| `utils-c-23.test` | Passed | 0 |
| `utils-c-89.test` | Passed | 0 |
| `utils-c-99.test` | Passed | 0 |
| `utils-isolated.test` | Passed | 0 |
| `utils-unisolated.test` | Passed | 0 |
| `utils.test` | Passed | 0 |
| `value.test` | Passed | 0 |
| `vfs.test` | Passed | 0 |
| `volumemonitor.test` | Passed | 0 |
| `win32-appinfo.test` | Passed | 0 |
| `gdbus-overflow` | Passed | 0 |

## Source revision

Upstream commit [`1adeed772015`](https://github.com/openRuyi-Project/openRuyi/commit/1adeed772015c2d82090029aa5163dc5a6797a99) · SPEC SHA-256 `12da504bb3833b072b80e8c88dfcb8bf6fe82245818fc82950ee79a3dcbe65d4`
