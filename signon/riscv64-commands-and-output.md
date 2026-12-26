# signon 8.61 · riscv64

[Package](README.md) · [Scripts and logs](appendix.md) · [OBS](https://build.openruyi.cn/package/show/home:berial:installed-tests-20261126/signon)

Test Qt client calls, password handling and single sign-on access controls.

Test environment · openRuyi Creek container on a SpacemiT K3 Pico-ITX running openRuyi Creek. OBS RPMs with openRuyi Base dependencies.

| Tests | Build | Install | Conditional files | Smoke | Installed tests |
|---|---|---|---|---|---|
| [OFF](#riscv64-off) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/riscv64/riscv64/signon/_log?nostream=1) | PASS | absent | PASS | No conditional tests |
| [ON](#riscv64-on) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/riscv64-tests-on/riscv64/signon/_log?nostream=1) | PASS | present | PASS | 8 entries (8 passed) · 112 cases (106 passed, 6 skipped) |

The Qt suite skipped five client checks and one root-only proxy check per architecture.

<a id="riscv64-off"></a>

## Tests OFF

[Build log](evidence/riscv64-off-build.log.gz) · [Run scripts and logs](https://github.com/berial23/openRuyi/blob/55c8171fdb8f3a6b4a1a2d717c1652b0764bf41f/signon/appendix.md)


<details>
<summary>Installation, verification and smoke commands</summary>

**install** · exit 0

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/signon-8.61-3.1.nor.it20261201off.riscv64.rpm dbus-tools
```

**installed-nevra** · exit 0

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' signon
```

**dependency-check** · exit 0

```sh
dnf check
```

**smoke-0** · exit 0

```sh
python3 -c 'import ctypes; ctypes.CDLL("libsignon-qt6.so.1"); print("signon Qt6 library load OK")'
```

</details>

<a id="riscv64-on"></a>

## Tests ON

[Build log](evidence/riscv64-on-build.log.gz) · [Run scripts and logs](https://github.com/berial23/openRuyi/blob/55c8171fdb8f3a6b4a1a2d717c1652b0764bf41f/signon/appendix.md)

### Installed tests · ON

8 of 8 entries invoked. Case totals use individually reported results.

| Test item | Entry result | Cases | Case outcomes | Purpose |
|---|---|---:|---|---|
| [<code>libsignon-qt-tests</code>](#on-1) | PASS | 44 | 39 passed, 5 skipped | Exercise Qt clients and authentication sessions |
| [<code>signon-passwordplugin-tests</code>](#on-2) | PASS | 9 | 9 passed | Check password authentication |
| [<code>tst_access_control</code>](#on-3) | PASS | 8 | 8 passed | Check access decisions |
| [<code>tst_access_control_manager</code>](#on-4) | PASS | 4 | 4 passed | Exercise the access manager |
| [<code>tst_access_control_manager_helper</code>](#on-5) | PASS | 15 | 15 passed | Test the access manager helper |
| [<code>tst_database</code>](#on-6) | PASS | 17 | 17 passed | Store and retrieve sign-on data |
| [<code>tst_pluginproxy</code>](#on-7) | PASS | 11 | 10 passed, 1 skipped | Check communication with plug-ins |
| [<code>tst_timeouts</code>](#on-8) | PASS | 4 | 4 passed | Exercise timeout handling |

Cases share the command and process exit shown above them unless listed individually.

<a id="on-1"></a>

### 1. libsignon-qt-tests

**PASS** · exit 0 · 44 Qt Test results · 39 passed, 5 skipped · UID 2000 · <code>entry-00000.log</code>

```sh
dbus-run-session -- sh -c 'set -eu
export HOME=$(mktemp -d /tmp/signon-acceptance-XXXXXX)
export XDG_RUNTIME_DIR="$HOME/runtime" SSO_STORAGE_PATH="$HOME" SSO_LOGGING_LEVEL=2 SSO_LOGGING_OUTPUT=stdout SSO_DAEMON_TIMEOUT=5 SSO_IDENTITY_TIMEOUT=5 SSO_AUTHSESSION_TIMEOUT=5 QT_QPA_PLATFORM=offscreen
umask 077
mkdir -p "$XDG_RUNTIME_DIR" "$HOME/empty-extensions"
chmod 0700 "$XDG_RUNTIME_DIR"
export SSO_EXTENSIONS_DIR="$HOME/empty-extensions"
signond > "$HOME/daemon.log" 2>&1 & daemon=$!
trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/daemon.log"'"'"' EXIT
sleep 1
"$@"
' sh /usr/lib64/signon/libsignon-qt-tests
```

Four secure storage checks and one session signal check were skipped by the Qt tests.

Qt includes setup and cleanup checks in its totals.


| Case | Result |
|---|---|
| <code>SsoTestClient::initTestCase()</code> | PASS |
| <code>SsoTestClient::queryIdentities()</code> | PASS |
| <code>SsoTestClient::queryMethods()</code> | PASS |
| <code>SsoTestClient::queryMechanisms()</code> | PASS |
| <code>SsoTestClient::clear() Skipping until secure storage gets stabilized.</code> | SKIP |
| <code>SsoTestClient::queryAvailableMetods()</code> | PASS |
| <code>SsoTestClient::storeCredentials(with methods)</code> | PASS |
| <code>SsoTestClient::storeCredentials(without methods)</code> | PASS |
| <code>SsoTestClient::requestCredentialsUpdate()</code> | PASS |
| <code>SsoTestClient::queryInfo()</code> | PASS |
| <code>SsoTestClient::addReference()</code> | PASS |
| <code>SsoTestClient::removeReference()</code> | PASS |
| <code>SsoTestClient::verifyUser()</code> | PASS |
| <code>SsoTestClient::verifySecret()</code> | PASS |
| <code>SsoTestClient::signOut()</code> | PASS |
| <code>SsoTestClient::remove() Skipping until secure storage gets stabilized.</code> | SKIP |
| <code>SsoTestClient::sessionTest()</code> | PASS |
| <code>SsoTestClient::multipleRemove() Skipping until secure storage gets stabilized.</code> | SKIP |
| <code>SsoTestClient::removeStoreRemove() Skipping until secure storage gets stabilized.</code> | SKIP |
| <code>SsoTestClient::queryAuthPluginACL()</code> | PASS |
| <code>SsoTestClient::emptyPasswordRegression()</code> | PASS |
| <code>SsoTestClient::cleanupTestCase()</code> | PASS |
| <code>TestAuthSession::initTestCase()</code> | PASS |
| <code>TestAuthSession::sessionData()</code> | PASS |
| <code>TestAuthSession::queryMechanisms_existing_method()</code> | PASS |
| <code>TestAuthSession::queryMechanisms_nonexisting_method()</code> | PASS |
| <code>TestAuthSession::process_with_new_identity()</code> | PASS |
| <code>TestAuthSession::process_with_existing_identity()</code> | PASS |
| <code>TestAuthSession::process_with_nonexisting_type()</code> | PASS |
| <code>TestAuthSession::process_with_nonexisting_method()</code> | PASS |
| <code>TestAuthSession::process_with_unauthorized_method()</code> | PASS |
| <code>TestAuthSession::process_many_times_after_auth()</code> | PASS |
| <code>TestAuthSession::process_many_times_before_auth()</code> | PASS |
| <code>TestAuthSession::process_after_timeout()</code> | PASS |
| <code>TestAuthSession::cancel_immediately()</code> | PASS |
| <code>TestAuthSession::cancel_with_delay()</code> | PASS |
| <code>TestAuthSession::cancel_without_process()</code> | PASS |
| <code>TestAuthSession::handle_destroyed_signal() testing in sb</code> | SKIP |
| <code>TestAuthSession::multi_thread_test()</code> | PASS |
| <code>TestAuthSession::processUi_with_existing_identity()</code> | PASS |
| <code>TestAuthSession::processUi_and_cancel()</code> | PASS |
| <code>TestAuthSession::windowId()</code> | PASS |
| <code>TestAuthSession::cancel()</code> | PASS |
| <code>TestAuthSession::cleanupTestCase()</code> | PASS |

<a id="on-2"></a>

### 2. signon-passwordplugin-tests

**PASS** · exit 0 · 9 Qt Test results · 9 passed · UID 2000 · <code>entry-00001.log</code>

```sh
dbus-run-session -- sh -c 'set -eu
export HOME=$(mktemp -d /tmp/signon-acceptance-XXXXXX)
export XDG_RUNTIME_DIR="$HOME/runtime" SSO_STORAGE_PATH="$HOME" SSO_LOGGING_LEVEL=2 SSO_LOGGING_OUTPUT=stdout SSO_DAEMON_TIMEOUT=5 SSO_IDENTITY_TIMEOUT=5 SSO_AUTHSESSION_TIMEOUT=5 QT_QPA_PLATFORM=offscreen
umask 077
mkdir -p "$XDG_RUNTIME_DIR" "$HOME/empty-extensions"
chmod 0700 "$XDG_RUNTIME_DIR"
export SSO_EXTENSIONS_DIR="$HOME/empty-extensions"
signond > "$HOME/daemon.log" 2>&1 & daemon=$!
trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/daemon.log"'"'"' EXIT
sleep 1
"$@"
' sh /usr/lib64/signon/signon-passwordplugin-tests
```

Qt includes setup and cleanup checks in its totals.


| Case | Result |
|---|---|
| <code>PasswordPluginTest::initTestCase()</code> | PASS |
| <code>PasswordPluginTest::testPlugin()</code> | PASS |
| <code>PasswordPluginTest::testPluginType()</code> | PASS |
| <code>PasswordPluginTest::testPluginMechanisms()</code> | PASS |
| <code>PasswordPluginTest::testPluginCancel()</code> | PASS |
| <code>PasswordPluginTest::testPluginProcess()</code> | PASS |
| <code>PasswordPluginTest::testPluginUserActionFinished()</code> | PASS |
| <code>PasswordPluginTest::testPluginRefresh()</code> | PASS |
| <code>PasswordPluginTest::cleanupTestCase()</code> | PASS |

<a id="on-3"></a>

### 3. tst_access_control

**PASS** · exit 0 · 8 Qt Test results · 8 passed · UID 2000 · <code>entry-00002.log</code>

```sh
dbus-run-session -- sh -c 'set -eu
export HOME=$(mktemp -d /tmp/signon-acceptance-XXXXXX)
export XDG_RUNTIME_DIR="$HOME/runtime" SSO_STORAGE_PATH="$HOME" SSO_LOGGING_LEVEL=2 SSO_LOGGING_OUTPUT=stdout SSO_DAEMON_TIMEOUT=5 SSO_IDENTITY_TIMEOUT=5 SSO_AUTHSESSION_TIMEOUT=5 QT_QPA_PLATFORM=offscreen
umask 077
mkdir -p "$XDG_RUNTIME_DIR" "$HOME/empty-extensions"
chmod 0700 "$XDG_RUNTIME_DIR"
export SSO_EXTENSIONS_DIR=/tmp/signon-test-fixture/extensions SSO_CONFIG_FILE_DIR=/tmp/signon-test-fixture/config SSO_PLUGINS_DIR=/usr/lib64/signon
cd /tmp/signon-test-fixture
signond > "$HOME/daemon.log" 2>&1 & daemon=$!
trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/daemon.log"'"'"' EXIT
sleep 1
"$@"
' sh /usr/lib64/signon/tst_access_control
```

Qt includes setup and cleanup checks in its totals.


| Case | Result |
|---|---|
| <code>SignOnTests::AccessControlTest::initTestCase()</code> | PASS |
| <code>SignOnTests::AccessControlTest::testOwner()</code> | PASS |
| <code>SignOnTests::AccessControlTest::testAccessDenied()</code> | PASS |
| <code>SignOnTests::AccessControlTest::testAccessDeniedSession()</code> | PASS |
| <code>SignOnTests::AccessControlTest::testAccessAllowed()</code> | PASS |
| <code>SignOnTests::AccessControlTest::testAccessRequestAllowed()</code> | PASS |
| <code>SignOnTests::AccessControlTest::testAccessRequestAllowedSession()</code> | PASS |
| <code>SignOnTests::AccessControlTest::cleanupTestCase()</code> | PASS |

<a id="on-4"></a>

### 4. tst_access_control_manager

**PASS** · exit 0 · 4 Qt Test results · 4 passed · UID 2000 · <code>entry-00003.log</code>

```sh
dbus-run-session -- sh -c 'set -eu
export HOME=$(mktemp -d /tmp/signon-acceptance-XXXXXX)
export XDG_RUNTIME_DIR="$HOME/runtime" SSO_STORAGE_PATH="$HOME" SSO_LOGGING_LEVEL=2 SSO_LOGGING_OUTPUT=stdout SSO_DAEMON_TIMEOUT=5 SSO_IDENTITY_TIMEOUT=5 SSO_AUTHSESSION_TIMEOUT=5 QT_QPA_PLATFORM=offscreen
umask 077
mkdir -p "$XDG_RUNTIME_DIR" "$HOME/empty-extensions"
chmod 0700 "$XDG_RUNTIME_DIR"
export SSO_EXTENSIONS_DIR="$HOME/empty-extensions"
signond > "$HOME/daemon.log" 2>&1 & daemon=$!
trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/daemon.log"'"'"' EXIT
sleep 1
"$@"
' sh /usr/lib64/signon/tst_access_control_manager
```

Qt includes setup and cleanup checks in its totals.


| Case | Result |
|---|---|
| <code>AccessControlManagerTest::initTestCase()</code> | PASS |
| <code>AccessControlManagerTest::test_abstract()</code> | PASS |
| <code>AccessControlManagerTest::test_abstractRequest()</code> | PASS |
| <code>AccessControlManagerTest::cleanupTestCase()</code> | PASS |

<a id="on-5"></a>

### 5. tst_access_control_manager_helper

**PASS** · exit 0 · 15 Qt Test results · 15 passed · UID 2000 · <code>entry-00004.log</code>

```sh
dbus-run-session -- sh -c 'set -eu
export HOME=$(mktemp -d /tmp/signon-acceptance-XXXXXX)
export XDG_RUNTIME_DIR="$HOME/runtime" SSO_STORAGE_PATH="$HOME" SSO_LOGGING_LEVEL=2 SSO_LOGGING_OUTPUT=stdout SSO_DAEMON_TIMEOUT=5 SSO_IDENTITY_TIMEOUT=5 SSO_AUTHSESSION_TIMEOUT=5 QT_QPA_PLATFORM=offscreen
umask 077
mkdir -p "$XDG_RUNTIME_DIR" "$HOME/empty-extensions"
chmod 0700 "$XDG_RUNTIME_DIR"
export SSO_EXTENSIONS_DIR="$HOME/empty-extensions"
signond > "$HOME/daemon.log" 2>&1 & daemon=$!
trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/daemon.log"'"'"' EXIT
sleep 1
"$@"
' sh /usr/lib64/signon/tst_access_control_manager_helper
```

Qt includes setup and cleanup checks in its totals.


| Case | Result |
|---|---|
| <code>AccessControlManagerHelperTest::initTestCase()</code> | PASS |
| <code>AccessControlManagerHelperTest::testOwnership(DB error)</code> | PASS |
| <code>AccessControlManagerHelperTest::testOwnership(empty)</code> | PASS |
| <code>AccessControlManagerHelperTest::testOwnership(is only owner)</code> | PASS |
| <code>AccessControlManagerHelperTest::testOwnership(is co-owner)</code> | PASS |
| <code>AccessControlManagerHelperTest::testIdentityAccess(DB error)</code> | PASS |
| <code>AccessControlManagerHelperTest::testIdentityAccess(is owner, ACL empty)</code> | PASS |
| <code>AccessControlManagerHelperTest::testIdentityAccess(is owner, not in ACL)</code> | PASS |
| <code>AccessControlManagerHelperTest::testIdentityAccess(is owner, in ACL)</code> | PASS |
| <code>AccessControlManagerHelperTest::testIdentityAccess(is owner, ACL=*)</code> | PASS |
| <code>AccessControlManagerHelperTest::testIdentityAccess(not owner, ACL empty)</code> | PASS |
| <code>AccessControlManagerHelperTest::testIdentityAccess(not owner, not in ACL)</code> | PASS |
| <code>AccessControlManagerHelperTest::testIdentityAccess(not owner, in ACL)</code> | PASS |
| <code>AccessControlManagerHelperTest::testIdentityAccess(not owner, ACL=*)</code> | PASS |
| <code>AccessControlManagerHelperTest::cleanupTestCase()</code> | PASS |

<a id="on-6"></a>

### 6. tst_database

**PASS** · exit 0 · 17 Qt Test results · 17 passed · UID 2000 · <code>entry-00005.log</code>

```sh
dbus-run-session -- sh -c 'set -eu
export HOME=$(mktemp -d /tmp/signon-acceptance-XXXXXX)
export XDG_RUNTIME_DIR="$HOME/runtime" SSO_STORAGE_PATH="$HOME" SSO_LOGGING_LEVEL=2 SSO_LOGGING_OUTPUT=stdout SSO_DAEMON_TIMEOUT=5 SSO_IDENTITY_TIMEOUT=5 SSO_AUTHSESSION_TIMEOUT=5 QT_QPA_PLATFORM=offscreen
umask 077
mkdir -p "$XDG_RUNTIME_DIR" "$HOME/empty-extensions"
chmod 0700 "$XDG_RUNTIME_DIR"
export SSO_EXTENSIONS_DIR="$HOME/empty-extensions"
signond > "$HOME/daemon.log" 2>&1 & daemon=$!
trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/daemon.log"'"'"' EXIT
sleep 1
"$@"
' sh /usr/lib64/signon/tst_database
```

Qt includes setup and cleanup checks in its totals.


| Case | Result |
|---|---|
| <code>TestDatabase::initTestCase()</code> | PASS |
| <code>TestDatabase::createTableStructureTest()</code> | PASS |
| <code>TestDatabase::queryListTest()</code> | PASS |
| <code>TestDatabase::insertMethodsTest()</code> | PASS |
| <code>TestDatabase::methodsTest()</code> | PASS |
| <code>TestDatabase::checkPasswordTest()</code> | PASS |
| <code>TestDatabase::credentialsTest()</code> | PASS |
| <code>TestDatabase::insertCredentialsTest()</code> | PASS |
| <code>TestDatabase::updateCredentialsTest()</code> | PASS |
| <code>TestDatabase::removeCredentialsTest()</code> | PASS |
| <code>TestDatabase::clearTest()</code> | PASS |
| <code>TestDatabase::dataTest()</code> | PASS |
| <code>TestDatabase::referenceTest()</code> | PASS |
| <code>TestDatabase::cacheTest()</code> | PASS |
| <code>TestDatabase::accessControlListTest()</code> | PASS |
| <code>TestDatabase::credentialsOwnerSecurityTokenTest()</code> | PASS |
| <code>TestDatabase::cleanupTestCase()</code> | PASS |

<a id="on-7"></a>

### 7. tst_pluginproxy

**PASS** · exit 0 · 11 Qt Test results · 10 passed, 1 skipped · UID 2000 · <code>entry-00006.log</code>

```sh
dbus-run-session -- sh -c 'set -eu
export HOME=$(mktemp -d /tmp/signon-acceptance-XXXXXX)
export XDG_RUNTIME_DIR="$HOME/runtime" SSO_STORAGE_PATH="$HOME" SSO_LOGGING_LEVEL=2 SSO_LOGGING_OUTPUT=stdout SSO_DAEMON_TIMEOUT=5 SSO_IDENTITY_TIMEOUT=5 SSO_AUTHSESSION_TIMEOUT=5 QT_QPA_PLATFORM=offscreen
umask 077
mkdir -p "$XDG_RUNTIME_DIR" "$HOME/empty-extensions"
chmod 0700 "$XDG_RUNTIME_DIR"
export SSO_EXTENSIONS_DIR="$HOME/empty-extensions"
signond > "$HOME/daemon.log" 2>&1 & daemon=$!
trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/daemon.log"'"'"' EXIT
sleep 1
"$@"
' sh /usr/lib64/signon/tst_pluginproxy
```

The wrong-user check requires root and was skipped under the test account.

Qt includes setup and cleanup checks in its totals.


| Case | Result |
|---|---|
| <code>TestPluginProxy::initTestCase()</code> | PASS |
| <code>TestPluginProxy::create_nonexisting()</code> | PASS |
| <code>TestPluginProxy::create_dummy()</code> | PASS |
| <code>TestPluginProxy::type_for_dummy()</code> | PASS |
| <code>TestPluginProxy::mechanisms_for_dummy()</code> | PASS |
| <code>TestPluginProxy::process_for_dummy()</code> | PASS |
| <code>TestPluginProxy::processUi_for_dummy()</code> | PASS |
| <code>TestPluginProxy::process_wrong_mech_for_dummy()</code> | PASS |
| <code>TestPluginProxy::process_and_cancel_for_dummy()</code> | PASS |
| <code>TestPluginProxy::wrong_user_for_dummy() This test need to be run as root</code> | SKIP |
| <code>TestPluginProxy::cleanupTestCase()</code> | PASS |

<a id="on-8"></a>

### 8. tst_timeouts

**PASS** · exit 0 · 4 Qt Test results · 4 passed · UID 2000 · <code>entry-00007.log</code>

```sh
dbus-run-session -- sh -c 'set -eu
export HOME=$(mktemp -d /tmp/signon-acceptance-XXXXXX)
export XDG_RUNTIME_DIR="$HOME/runtime" SSO_STORAGE_PATH="$HOME" SSO_LOGGING_LEVEL=2 SSO_LOGGING_OUTPUT=stdout SSO_DAEMON_TIMEOUT=5 SSO_IDENTITY_TIMEOUT=5 SSO_AUTHSESSION_TIMEOUT=5 QT_QPA_PLATFORM=offscreen
umask 077
mkdir -p "$XDG_RUNTIME_DIR" "$HOME/empty-extensions"
chmod 0700 "$XDG_RUNTIME_DIR"
export SSO_EXTENSIONS_DIR="$HOME/empty-extensions"
signond > "$HOME/daemon.log" 2>&1 & daemon=$!
trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/daemon.log"'"'"' EXIT
sleep 1
"$@"
' sh /usr/lib64/signon/tst_timeouts
```

Qt includes setup and cleanup checks in its totals.


| Case | Result |
|---|---|
| <code>TimeoutsTest::initTestCase()</code> | PASS |
| <code>TimeoutsTest::identityTimeout()</code> | PASS |
| <code>TimeoutsTest::identityRegisterTwice()</code> | PASS |
| <code>TimeoutsTest::cleanupTestCase()</code> | PASS |


<details>
<summary>Installation, verification and smoke commands</summary>

**install** · exit 0

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/signon-8.61-3.1.nor.it20261201on.riscv64.rpm /bundle/rpms/signon-devel-8.61-3.1.nor.it20261201on.riscv64.rpm dbus-tools gcc-c++ make qt6-qtbase-devel pkgconf-pkg-config
```

**installed-nevra** · exit 0

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' signon signon-devel
```

**dependency-check** · exit 0

```sh
dnf check
```

**rpm-verify** · exit 0

```sh
rpm -V signon signon-devel
```

**smoke-0** · exit 0

```sh
python3 -c 'import ctypes; ctypes.CDLL("libsignon-qt6.so.1"); print("signon Qt6 library load OK")'
```

</details>
