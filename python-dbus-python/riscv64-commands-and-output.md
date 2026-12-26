# python-dbus-python 1.5.1 · riscv64

[Package](README.md) · [Scripts and logs](appendix.md) · [OBS](https://build.openruyi.cn/package/show/home:berial:installed-tests-20261126/python-dbus-python)

Check Python D-Bus client and server calls, signals, exceptions and main loop integration.

Test environment · openRuyi Creek container on a SpacemiT K3 Pico-ITX running openRuyi Creek. OBS RPMs with openRuyi Base dependencies.

| Tests | Build | Install | Conditional files | Smoke | Installed tests |
|---|---|---|---|---|---|
| [OFF](#riscv64-off) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/riscv64/riscv64/python-dbus-python/_log?nostream=1) | PASS | absent | PASS | No conditional tests |
| [ON](#riscv64-on) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/riscv64-tests-on/riscv64/python-dbus-python/_log?nostream=1) | PASS | present | PASS | 8 entries (8 passed) · 12 cases (11 passed, 1 skipped) |

The repeated-import TAP check is skipped upstream. Several TAP records each cover a group of Python unittest methods.

<a id="riscv64-off"></a>

## Tests OFF

[Build log](evidence/riscv64-off-build.log.gz) · [Run archive](evidence/riscv64-off-run.tar.gz) · [install.log](evidence/riscv64-off-install.log.gz) · [container.log](evidence/riscv64-off-container.log.gz)


<details>
<summary>Installation, verification and smoke commands</summary>

**official-sources** · exit 0

```sh
dnf repolist
```

**install** · exit 0

```sh
dnf -y --repo=Base --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/python-dbus-python-1.5.1-2.1.nor.it20261201off.riscv64.rpm
```

**installed-nevra** · exit 0

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' python-dbus-python
```

**dependency-check** · exit 0

```sh
dnf check
```

**smoke-0** · exit 0

```sh
python3 -c 'import dbus; print(dbus.__version__)'
```

</details>

<a id="riscv64-on"></a>

## Tests ON

[Build log](evidence/riscv64-on-build.log.gz) · [Run archive](evidence/riscv64-on-run.tar.gz) · [install.log](evidence/riscv64-on-install.log.gz) · [container.log](evidence/riscv64-on-container.log.gz)

### Installed tests · ON

8 of 8 entries invoked. Case totals use individually reported results.

| Test item | Entry result | Cases | Case outcomes | Purpose |
|---|---|---:|---|---|
| [<code>run-test.sh.test</code>](#on-1) | PASS | 5 | 5 passed | Run the installed Python D-Bus test driver |
| [<code>test-client.py.test</code>](#on-2) | PASS | 1 | 1 passed | Call D-Bus services from a Python client |
| [<code>test-exception-py3.py.test</code>](#on-3) | PASS | 1 | 1 passed | Check Python 3 D-Bus exceptions |
| [<code>test-import-repeatedly.test</code>](#on-4) | PASS | 1 | 1 skipped | Import the bindings repeatedly |
| [<code>test-p2p.py.test</code>](#on-5) | PASS | 1 | 1 passed | Use a peer-to-peer connection |
| [<code>test-signals.py.test</code>](#on-6) | PASS | 1 | 1 passed | Send and receive D-Bus signals |
| [<code>test-standalone.py.test</code>](#on-7) | PASS | 1 | 1 passed | Exercise standalone bindings |
| [<code>test-unusable-main-loop.py.test</code>](#on-8) | PASS | 1 | 1 passed | Handle an unusable event loop |

Cases share the command and process exit shown above them unless listed individually.

<a id="on-1"></a>

### 1. run-test.sh.test

**PASS** · exit 0 · 5 TAP results · 5 passed · UID 2000 · <code>entry-00000.log</code>

```sh
env PYTHON=/usr/bin/python3 DBUS_TOP_SRCDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests DBUS_TOP_BUILDDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests /bin/dbus-run-session --config-file=/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/tmp-session-bus.conf -- /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/run-test.sh
```


| Case | Result |
|---|---|
| <code>cross-test-client produced some output</code> | PASS |
| <code>cross-test-server produced some output</code> | PASS |
| <code>cross-test client reported no failures</code> | PASS |
| <code>cross-test server reported no untested functions</code> | PASS |
| <code>cross-test server: exit status 0</code> | PASS |

<a id="on-2"></a>

### 2. test-client.py.test

**PASS** · exit 0 · 1 TAP results · 1 passed · UID 2000 · <code>entry-00001.log</code>

```sh
env PYTHON=/usr/bin/python3 DBUS_TOP_SRCDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests DBUS_TOP_BUILDDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests /bin/dbus-run-session --config-file=/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/tmp-session-bus.conf -- /usr/bin/python3 /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-client.py
```

The TAP record groups Python unittest checks. The runner did not emit a separate TAP result per method.


| Case | Result |
|---|---|
| <code>&lt;unittest.runner.TextTestResult run=39 errors=0 failures=0&gt; (tap module not available)</code> | PASS |

<a id="on-3"></a>

### 3. test-exception-py3.py.test

**PASS** · exit 0 · 1 TAP results · 1 passed · UID 2000 · <code>entry-00002.log</code>

```sh
env PYTHON=/usr/bin/python3 DBUS_TOP_SRCDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests DBUS_TOP_BUILDDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests /bin/dbus-run-session --config-file=/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/tmp-session-bus.conf -- /usr/bin/python3 /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-exception-py3.py
```

The TAP record groups Python unittest checks. The runner did not emit a separate TAP result per method.


| Case | Result |
|---|---|
| <code>&lt;unittest.runner.TextTestResult run=2 errors=0 failures=0&gt; (tap module not available)</code> | PASS |

<a id="on-4"></a>

### 4. test-import-repeatedly.test

**PASS** · exit 0 · 1 TAP results · 1 skipped · UID 2000 · <code>entry-00003.log</code>

```sh
env PYTHON=/usr/bin/python3 DBUS_TOP_SRCDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests DBUS_TOP_BUILDDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests /bin/dbus-run-session --config-file=/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/tmp-session-bus.conf -- /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-import-repeatedly-3.15
```

The upstream test refers to dbus-python issue 55 and skips the repeated import.


| Case | Result |
|---|---|
| <code>TAP 1</code> | SKIP |

<a id="on-5"></a>

### 5. test-p2p.py.test

**PASS** · exit 0 · 1 TAP results · 1 passed · UID 2000 · <code>entry-00004.log</code>

```sh
env PYTHON=/usr/bin/python3 DBUS_TOP_SRCDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests DBUS_TOP_BUILDDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests /bin/dbus-run-session --config-file=/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/tmp-session-bus.conf -- /usr/bin/python3 /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-p2p.py
```

The TAP record groups Python unittest checks. The runner did not emit a separate TAP result per method.


| Case | Result |
|---|---|
| <code>&lt;unittest.runner.TextTestResult run=4 errors=0 failures=0&gt; (tap module not available)</code> | PASS |

<a id="on-6"></a>

### 6. test-signals.py.test

**PASS** · exit 0 · 1 TAP results · 1 passed · UID 2000 · <code>entry-00005.log</code>

```sh
env PYTHON=/usr/bin/python3 DBUS_TOP_SRCDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests DBUS_TOP_BUILDDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests /bin/dbus-run-session --config-file=/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/tmp-session-bus.conf -- /usr/bin/python3 /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-signals.py
```

The TAP record groups Python unittest checks. The runner did not emit a separate TAP result per method.


| Case | Result |
|---|---|
| <code>&lt;unittest.runner.TextTestResult run=10 errors=0 failures=0&gt; (tap module not available)</code> | PASS |

<a id="on-7"></a>

### 7. test-standalone.py.test

**PASS** · exit 0 · 1 TAP results · 1 passed · UID 2000 · <code>entry-00006.log</code>

```sh
env PYTHON=/usr/bin/python3 DBUS_TOP_SRCDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests DBUS_TOP_BUILDDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests /bin/dbus-run-session --config-file=/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/tmp-session-bus.conf -- /usr/bin/python3 /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-standalone.py
```

The TAP record groups Python unittest checks. The runner did not emit a separate TAP result per method.


| Case | Result |
|---|---|
| <code>&lt;unittest.runner.TextTestResult run=52 errors=0 failures=0&gt; (tap module not available)</code> | PASS |

<a id="on-8"></a>

### 8. test-unusable-main-loop.py.test

**PASS** · exit 0 · 1 TAP results · 1 passed · UID 2000 · <code>entry-00007.log</code>

```sh
env PYTHON=/usr/bin/python3 DBUS_TOP_SRCDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests DBUS_TOP_BUILDDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests /bin/dbus-run-session --config-file=/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/tmp-session-bus.conf -- /usr/bin/python3 /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-unusable-main-loop.py
```

The TAP record groups Python unittest checks. The runner did not emit a separate TAP result per method.


| Case | Result |
|---|---|
| <code>&lt;unittest.runner.TextTestResult run=1 errors=0 failures=0&gt; (tap module not available)</code> | PASS |


<details>
<summary>Installation, verification and smoke commands</summary>

**official-sources** · exit 0

```sh
dnf repolist
```

**install** · exit 0

```sh
dnf -y --repo=Base --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/python-dbus-python-1.5.1-2.1.nor.it20261201on.riscv64.rpm
```

**installed-nevra** · exit 0

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' python-dbus-python
```

**dependency-check** · exit 0

```sh
dnf check
```

**rpm-verify** · exit 0

```sh
rpm -V python-dbus-python
```

**smoke-0** · exit 0

```sh
python3 -c 'import dbus; print(dbus.__version__)'
```

</details>
