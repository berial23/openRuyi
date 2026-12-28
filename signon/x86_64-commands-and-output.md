# signon · x86_64 · Record some test commands, actual outputs and results

**Installed tests** · With `CONFIG+=install_tests`, SignOn builds and installs eight tests for the Qt client, password plug-in and sign-on service.

| Arch | `%bcond tests` | Entries | Cases | Passed | Skipped | Failed |
|---|---|---:|---:|---:|---:|---:|
| x86_64 | 0 (off) | 0 | – | – | – | – |
| x86_64 | 1 (on) | 8 | 112 | 106 | 6 | 0 |
| riscv64 | 0 (off) | 0 | – | – | – | – |
| riscv64 | 1 (on) | 8 | 112 | 106 | 6 | 0 |

All eight programs passed on both architectures. The Qt client suite skipped five checks and the plug-in proxy skipped one that requires root.

<a id="x86_64-off"></a>

<a id="x86_64-on"></a>

<a id="on-1"></a>

## 1. libsignon-qt-tests · 44 cases · 39 passed, 5 skipped

Exercise Qt clients and authentication sessions.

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

<details>
<summary>Command output · exit 0</summary>

```text
********* Start testing of SsoTestClient *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
QDEBUG : SsoTestClient::initTestCase() Reply from SIGNON DAEMON--------------------------------- cleared
QWARN  : SsoTestClient::initTestCase() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.AuthService" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QDEBUG : SsoTestClient::initTestCase() Reply from SIGNON DAEMON--------------------------------- cleared
QWARN  : SsoTestClient::initTestCase() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.AuthService" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QDEBUG : SsoTestClient::initTestCase() Reply from SIGNON DAEMON--------------------------------- credentialsStored
QDEBUG : SsoTestClient::initTestCase() Reply from SIGNON DAEMON--------------------------------- credentialsStored
QDEBUG : SsoTestClient::initTestCase() Reply from SIGNON DAEMON--------------------------------- credentialsStored
QDEBUG : SsoTestClient::initTestCase() Reply from SIGNON DAEMON--------------------------------- credentialsStored
QDEBUG : SsoTestClient::initTestCase() Reply from SIGNON DAEMON--------------------------------- credentialsStored
PASS   : SsoTestClient::initTestCase()
QDEBUG : SsoTestClient::queryIdentities() 



 ----------------- queryIdentities ----------------


QDEBUG : SsoTestClient::queryIdentities() Reply from SIGNON DAEMON--------------------------------- identities
QDEBUG : SsoTestClient::queryIdentities() Identity record:  id: 1  username:  "TEST_USERNAME_0"  caption:  "TEST_CAPTION_0"  methods:
QDEBUG : SsoTestClient::queryIdentities() std::pair("method1", QList("mech1", "mech2"))
QDEBUG : SsoTestClient::queryIdentities() std::pair("method2", QList("mech1", "mech2", "mech3"))
QDEBUG : SsoTestClient::queryIdentities() Identity record:  id: 2  username:  "TEST_USERNAME_1"  caption:  "TEST_CAPTION_1"  methods:
QDEBUG : SsoTestClient::queryIdentities() std::pair("method1", QList("mech1", "mech2"))
QDEBUG : SsoTestClient::queryIdentities() std::pair("method2", QList("mech1", "mech2", "mech3"))
QDEBUG : SsoTestClient::queryIdentities() Identity record:  id: 3  username:  "TEST_USERNAME_2"  caption:  "TEST_CAPTION_2"  methods:
QDEBUG : SsoTestClient::queryIdentities() std::pair("method1", QList("mech1", "mech2"))
QDEBUG : SsoTestClient::queryIdentities() std::pair("method2", QList("mech1", "mech2", "mech3"))
QDEBUG : SsoTestClient::queryIdentities() Identity record:  id: 4  username:  "TEST_USERNAME_3"  caption:  "TEST_CAPTION_3"  methods:
QDEBUG : SsoTestClient::queryIdentities() std::pair("method1", QList("mech1", "mech2"))
QDEBUG : SsoTestClient::queryIdentities() std::pair("method2", QList("mech1", "mech2", "mech3"))
QDEBUG : SsoTestClient::queryIdentities() Identity record:  id: 5  username:  "TEST_USERNAME_4"  caption:  "TEST_CAPTION_4"  methods:
QDEBUG : SsoTestClient::queryIdentities() std::pair("method1", QList("mech1", "mech2"))
QDEBUG : SsoTestClient::queryIdentities() std::pair("method2", QList("mech1", "mech2", "mech3"))
QDEBUG : SsoTestClient::queryIdentities() 

 ----------------- queryIdentities PASS ----------------


PASS   : SsoTestClient::queryIdentities()
QDEBUG : SsoTestClient::queryMethods() 



 ----------------- queryMethods ----------------


QDEBUG : SsoTestClient::queryMethods() Reply from SIGNON DAEMON--------------------------------- methodsAvailable
QDEBUG : SsoTestClient::queryMethods() 

 ----------------- queryMethods PASS ----------------


PASS   : SsoTestClient::queryMethods()
QDEBUG : SsoTestClient::queryMechanisms() 



 ----------------- queryMechanisms ----------------


QDEBUG : SsoTestClient::queryMechanisms() Reply from SIGNON DAEMON--------------------------------- mechanismsAvailable
QDEBUG : SsoTestClient::queryMechanisms() "ssotest"
QDEBUG : SsoTestClient::queryMechanisms() "ssotest"
QDEBUG : SsoTestClient::queryMechanisms() QList("mech1", "mech2", "mech3", "BLOB")
QDEBUG : SsoTestClient::queryMechanisms() QList("mech1", "mech2", "mech3", "BLOB")
QDEBUG : SsoTestClient::queryMechanisms() 

 ----------------- queryMechanisms PASS ----------------


PASS   : SsoTestClient::queryMechanisms()
SKIP   : SsoTestClient::clear() Skipping until secure storage gets stabilized.
   Loc: [ssotestclient.cpp(1514)]
QDEBUG : SsoTestClient::queryAvailableMetods() 



 ----------------- queryAvailableMetods ----------------


QDEBUG : SsoTestClient::queryAvailableMetods() Reply from SIGNON DAEMON--------------------------------- credentialsStored
QDEBUG : SsoTestClient::queryAvailableMetods() Reply from SIGNON DAEMON--------------------------------- methodsAvailable
QDEBUG : SsoTestClient::queryAvailableMetods() Remote: QList("method1", "method2")
QDEBUG : SsoTestClient::queryAvailableMetods() Local: QList("method1", "method2")
QDEBUG : SsoTestClient::queryAvailableMetods() 

 ----------------- queryAvailableMetods PASS ----------------


PASS   : SsoTestClient::queryAvailableMetods()
QDEBUG : SsoTestClient::storeCredentials(with methods) 



 ----------------- storeCredentials ----------------


QWARN  : SsoTestClient::storeCredentials(with methods) qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.Identity" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QDEBUG : SsoTestClient::storeCredentials(with methods) Reply from SIGNON DAEMON--------------------------------- credentialsStored
QWARN  : SsoTestClient::storeCredentials(with methods) qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.Identity" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QDEBUG : SsoTestClient::storeCredentials(with methods) Reply from SIGNON DAEMON--------------------------------- info
QDEBUG : SsoTestClient::storeCredentials(with methods) "Comparing identities 7 & 0."
QDEBUG : SsoTestClient::storeCredentials(with methods)
QDEBUG : SsoTestClient::storeCredentials(with methods) Reply from SIGNON DAEMON--------------------------------- credentialsStored
QDEBUG : SsoTestClient::storeCredentials(with methods) Reply from SIGNON DAEMON--------------------------------- info
QDEBUG : SsoTestClient::storeCredentials(with methods) ID: 7
QDEBUG : SsoTestClient::storeCredentials(with methods) 

 ----------------- storeCredentials PASS ----------------


PASS   : SsoTestClient::storeCredentials(with methods)
QDEBUG : SsoTestClient::storeCredentials(without methods) 



 ----------------- storeCredentials ----------------


QWARN  : SsoTestClient::storeCredentials(without methods) qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.Identity" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QWARN  : SsoTestClient::storeCredentials(without methods) qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.Identity" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QWARN  : SsoTestClient::storeCredentials(without methods) qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.Identity" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QDEBUG : SsoTestClient::storeCredentials(without methods) Reply from SIGNON DAEMON--------------------------------- credentialsStored
QWARN  : SsoTestClient::storeCredentials(without methods) qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.Identity" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QDEBUG : SsoTestClient::storeCredentials(without methods) Reply from SIGNON DAEMON--------------------------------- info
QDEBUG : SsoTestClient::storeCredentials(without methods) "Comparing identities 8 & 0."
QDEBUG : SsoTestClient::storeCredentials(without methods)
QDEBUG : SsoTestClient::storeCredentials(without methods) Reply from SIGNON DAEMON--------------------------------- credentialsStored
QDEBUG : SsoTestClient::storeCredentials(without methods) Reply from SIGNON DAEMON--------------------------------- info
QDEBUG : SsoTestClient::storeCredentials(without methods) ID: 8
QDEBUG : SsoTestClient::storeCredentials(without methods) 

 ----------------- storeCredentials PASS ----------------


PASS   : SsoTestClient::storeCredentials(without methods)
QDEBUG : SsoTestClient::requestCredentialsUpdate() 



 ----------------- requestCredentialsUpdate ----------------


QWARN  : SsoTestClient::requestCredentialsUpdate() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.Identity" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QWARN  : SsoTestClient::requestCredentialsUpdate() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.Identity" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QDEBUG : SsoTestClient::requestCredentialsUpdate() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("Caption", QVariant(QString, "TEST_CAPTION_1"))("QueryMessage", QVariant(QString, ""))("QueryPassword", QVariant(bool, true))("UserName", QVariant(QString, "TEST_USERNAME_1")))
QDEBUG : SsoTestClient::requestCredentialsUpdate() Reply from SIGNON DAEMON--------------------------------- credentialsStored
QDEBUG : SsoTestClient::requestCredentialsUpdate() QMap(("Caption", QVariant(QString, "TEST_CAPTION_1"))("QueryMessage", QVariant(QString, ""))("QueryPassword", QVariant(bool, true))("UserName", QVariant(QString, "TEST_USERNAME_1")))
QWARN  : SsoTestClient::requestCredentialsUpdate() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.Identity" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QDEBUG : SsoTestClient::requestCredentialsUpdate() Reply from SIGNON DAEMON--------------------------------- secretVerified
QDEBUG : SsoTestClient::requestCredentialsUpdate() 

 ----------------- requestCredentialsUpdate PASS ----------------


PASS   : SsoTestClient::requestCredentialsUpdate()
QDEBUG : SsoTestClient::queryInfo() 



 ----------------- queryInfo ----------------


QWARN  : SsoTestClient::queryInfo() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.Identity" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QDEBUG : SsoTestClient::queryInfo() Reply from SIGNON DAEMON--------------------------------- credentialsStored
QDEBUG : SsoTestClient::queryInfo() Reply from SIGNON DAEMON--------------------------------- info
QDEBUG : SsoTestClient::queryInfo() "Comparing identities 0 & 9."
QDEBUG : SsoTestClient::queryInfo() 

 ----------------- queryInfo PASS ----------------


PASS   : SsoTestClient::queryInfo()
QDEBUG : SsoTestClient::addReference() 



 ----------------- addReference ----------------


QWARN  : SsoTestClient::addReference() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.Identity" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QDEBUG : SsoTestClient::addReference() Reply from SIGNON DAEMON--------------------------------- credentialsStored
QDEBUG : SsoTestClient::addReference() Reply from SIGNON DAEMON--------------------------------- referenceAdded
QDEBUG : SsoTestClient::addReference() 

 ----------------- addReference PASS ----------------


PASS   : SsoTestClient::addReference()
QWARN  : SsoTestClient::removeReference() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.Identity" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QDEBUG : SsoTestClient::removeReference() Reply from SIGNON DAEMON--------------------------------- credentialsStored
QDEBUG : SsoTestClient::removeReference() Reply from SIGNON DAEMON--------------------------------- referenceRemoved
QDEBUG : SsoTestClient::removeReference() 

 ----------------- removeReference PASS ----------------


PASS   : SsoTestClient::removeReference()
QDEBUG : SsoTestClient::verifyUser() 



 ----------------- verifyUser ----------------


QWARN  : SsoTestClient::verifyUser() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.Identity" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QWARN  : SsoTestClient::verifyUser() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.Identity" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QDEBUG : SsoTestClient::verifyUser() Reply from SIGNON DAEMON--------------------------------- credentialsStored
QDEBUG : SsoTestClient::verifyUser() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("Caption", QVariant(QString, "TEST_CAPTION_1"))("QueryMessage", QVariant(QString, "message"))("QueryPassword", QVariant(bool, true))("UserName", QVariant(QString, "TEST_USERNAME_1")))
QDEBUG : SsoTestClient::verifyUser() Reply from SIGNON DAEMON--------------------------------- userVerified
QDEBUG : SsoTestClient::verifyUser() 

 ----------------- verifyUser PASS ----------------


PASS   : SsoTestClient::verifyUser()
QDEBUG : SsoTestClient::verifySecret() 



 ----------------- verifySecret ----------------


QWARN  : SsoTestClient::verifySecret() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.Identity" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QDEBUG : SsoTestClient::verifySecret() Reply from SIGNON DAEMON--------------------------------- credentialsStored
QDEBUG : SsoTestClient::verifySecret() Reply from SIGNON DAEMON--------------------------------- secretVerified
QDEBUG : SsoTestClient::verifySecret() 

 ----------------- verifySecret PASS ----------------


PASS   : SsoTestClient::verifySecret()
QDEBUG : SsoTestClient::signOut() 



 ----------------- signOut ----------------


QWARN  : SsoTestClient::signOut() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.Identity" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QDEBUG : SsoTestClient::signOut() Reply from SIGNON DAEMON--------------------------------- credentialsStored
QWARN  : SsoTestClient::signOut() qt.dbus.integration: QDBusConnection: couldn't handle call to removeIdentityData, no slot matched
QWARN  : SsoTestClient::signOut() qt.dbus.integration: QDBusConnection: couldn't handle call to removeIdentityData, no slot matched
QWARN  : SsoTestClient::signOut() qt.dbus.integration: Could not find slot SignOnUI::removeIdentityData
QDEBUG : SsoTestClient::signOut() Reply from SIGNON DAEMON--------------------------------- signedOut
QDEBUG : SsoTestClient::signOut() Reply from SIGNON DAEMON--------------------------------- signedOut
QDEBUG : SsoTestClient::signOut() Reply from SIGNON DAEMON--------------------------------- signedOut
QDEBUG : SsoTestClient::signOut() Reply from SIGNON DAEMON--------------------------------- signedOut
QWARN  : SsoTestClient::signOut() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.Identity" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QDEBUG : SsoTestClient::signOut() 

 ----------------- signOut PASS ----------------


PASS   : SsoTestClient::signOut()
SKIP   : SsoTestClient::remove() Skipping until secure storage gets stabilized.
   Loc: [ssotestclient.cpp(402)]
QDEBUG : SsoTestClient::sessionTest() 



 ----------------- sessionTest ----------------


QWARN  : SsoTestClient::sessionTest() "Authentication session for method `mtd1` already requested."
QDEBUG : SsoTestClient::sessionTest() 

 ----------------- sessionTest PASS ----------------


PASS   : SsoTestClient::sessionTest()
SKIP   : SsoTestClient::multipleRemove() Skipping until secure storage gets stabilized.
   Loc: [ssotestclient.cpp(628)]
SKIP   : SsoTestClient::removeStoreRemove() Skipping until secure storage gets stabilized.
   Loc: [ssotestclient.cpp(498)]
QDEBUG : SsoTestClient::queryAuthPluginACL() 



 ----------------- queryAuthPluginACL ----------------


QWARN  : SsoTestClient::queryAuthPluginACL() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.AuthService" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QWARN  : SsoTestClient::queryAuthPluginACL() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.AuthService" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QWARN  : SsoTestClient::queryAuthPluginACL() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.AuthService" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QWARN  : SsoTestClient::queryAuthPluginACL() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.AuthService" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QDEBUG : SsoTestClient::queryAuthPluginACL() Reply from SIGNON DAEMON--------------------------------- credentialsStored
QWARN  : SsoTestClient::queryAuthPluginACL() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.Identity" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QDEBUG : SsoTestClient::queryAuthPluginACL() 

 ----------------- queryAuthPluginACL PASS ----------------


PASS   : SsoTestClient::queryAuthPluginACL()
QDEBUG : SsoTestClient::emptyPasswordRegression() 



 ----------------- emptyPasswordRegression ----------------


QWARN  : SsoTestClient::emptyPasswordRegression() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.AuthSession" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QWARN  : SsoTestClient::emptyPasswordRegression() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.Identity" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QDEBUG : SsoTestClient::emptyPasswordRegression() Reply from SIGNON DAEMON--------------------------------- info
QDEBUG : SsoTestClient::emptyPasswordRegression() 

 ----------------- emptyPasswordRegression PASS ----------------


PASS   : SsoTestClient::emptyPasswordRegression()
QDEBUG : SsoTestClient::cleanupTestCase() Reply from SIGNON DAEMON--------------------------------- cleared
PASS   : SsoTestClient::cleanupTestCase()
Totals: 18 passed, 0 failed, 4 skipped, 0 blacklisted, 4169ms
********* Finished testing of SsoTestClient *********
********* Start testing of TestAuthSession *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
QDEBUG : TestAuthSession::initTestCase() HI!
PASS   : TestAuthSession::initTestCase()
PASS   : TestAuthSession::sessionData()
QWARN  : TestAuthSession::queryMechanisms_existing_method() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.AuthService" to "destroyed(QObject*)" : Pointers are not supported: QObject*
PASS   : TestAuthSession::queryMechanisms_existing_method()
QWARN  : TestAuthSession::queryMechanisms_nonexisting_method() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.AuthSession" to "destroyed(QObject*)" : Pointers are not supported: QObject*
PASS   : TestAuthSession::queryMechanisms_nonexisting_method()
PASS   : TestAuthSession::process_with_new_identity()
QWARN  : TestAuthSession::process_with_existing_identity() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.AuthSession" to "destroyed(QObject*)" : Pointers are not supported: QObject*
PASS   : TestAuthSession::process_with_existing_identity()
QWARN  : TestAuthSession::process_with_nonexisting_type() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.AuthSession" to "destroyed(QObject*)" : Pointers are not supported: QObject*
PASS   : TestAuthSession::process_with_nonexisting_type()
PASS   : TestAuthSession::process_with_nonexisting_method()
QWARN  : TestAuthSession::process_with_unauthorized_method() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.AuthSession" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QWARN  : TestAuthSession::process_with_unauthorized_method() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.Identity" to "destroyed(QObject*)" : Pointers are not supported: QObject*
PASS   : TestAuthSession::process_with_unauthorized_method()
QWARN  : TestAuthSession::process_many_times_after_auth() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.AuthSession" to "destroyed(QObject*)" : Pointers are not supported: QObject*
PASS   : TestAuthSession::process_many_times_after_auth()
QWARN  : TestAuthSession::process_many_times_before_auth() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.AuthSession" to "destroyed(QObject*)" : Pointers are not supported: QObject*
PASS   : TestAuthSession::process_many_times_before_auth()
QWARN  : TestAuthSession::process_after_timeout() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.AuthSession" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QWARN  : TestAuthSession::process_after_timeout() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.AuthSession" to "destroyed(QObject*)" : Pointers are not supported: QObject*
PASS   : TestAuthSession::process_after_timeout()
QWARN  : TestAuthSession::cancel_immediately() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.AuthSession" to "destroyed(QObject*)" : Pointers are not supported: QObject*
PASS   : TestAuthSession::cancel_immediately()
PASS   : TestAuthSession::cancel_with_delay()
QWARN  : TestAuthSession::cancel_without_process() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.AuthSession" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QWARN  : TestAuthSession::cancel_without_process() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.AuthSession" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QWARN  : TestAuthSession::cancel_without_process() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.AuthSession" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QWARN  : TestAuthSession::cancel_without_process() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.AuthSession" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QWARN  : TestAuthSession::cancel_without_process() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.AuthSession" to "destroyed(QObject*)" : Pointers are not supported: QObject*
PASS   : TestAuthSession::cancel_without_process()
SKIP   : TestAuthSession::handle_destroyed_signal() testing in sb
   Loc: [testauthsession.cpp(712)]
QWARN  : TestAuthSession::multi_thread_test() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.AuthService" to "destroyed(QObject*)" : Pointers are not supported: QObject*
PASS   : TestAuthSession::multi_thread_test()
QWARN  : TestAuthSession::processUi_with_existing_identity() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.AuthSession" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("OpenUrl", QVariant(QString, "www.yahoo.com"))("Pid", QVariant(int, 172))("StoredIdentity", QVariant(bool, false))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "accept")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("Pid", QVariant(int, 172))("QueryMessageId", QVariant(int, 0))("QueryPassword", QVariant(bool, true))("QueryUserName", QVariant(bool, true))("Secret", QVariant(QString, "testSecret"))("StoredIdentity", QVariant(bool, false))("UserName", QVariant(QString, "testUsername"))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "accept")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("CaptchaImage", QVariant(QByteArray, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("Pid", QVariant(int, 172))("QueryMessageId", QVariant(int, 0))("StoredIdentity", QVariant(bool, false))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "reject")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("CaptchaImage", QVariant(QByteArray, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("Pid", QVariant(int, 172))("QueryMessageId", QVariant(int, 0))("QueryPassword", QVariant(bool, true))("QueryUserName", QVariant(bool, true))("Secret", QVariant(QString, "testSecret"))("StoredIdentity", QVariant(bool, false))("UserName", QVariant(QString, "testUsername"))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "reject")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("OpenUrl", QVariant(QString, "www.google.com"))("Pid", QVariant(int, 172))("StoredIdentity", QVariant(bool, false))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "accept")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("Pid", QVariant(int, 172))("QueryMessageId", QVariant(int, 0))("QueryPassword", QVariant(bool, true))("QueryUserName", QVariant(bool, true))("Secret", QVariant(QString, "testSecret"))("StoredIdentity", QVariant(bool, false))("UserName", QVariant(QString, "testUsername"))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "accept")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("CaptchaImage", QVariant(QByteArray, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("Pid", QVariant(int, 172))("QueryMessageId", QVariant(int, 0))("StoredIdentity", QVariant(bool, false))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "reject")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("CaptchaImage", QVariant(QByteArray, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("Pid", QVariant(int, 172))("QueryMessageId", QVariant(int, 0))("QueryPassword", QVariant(bool, true))("QueryUserName", QVariant(bool, true))("Secret", QVariant(QString, "testSecret"))("StoredIdentity", QVariant(bool, false))("UserName", QVariant(QString, "testUsername"))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "reject")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("OpenUrl", QVariant(QString, "www.yahoo.com"))("Pid", QVariant(int, 172))("StoredIdentity", QVariant(bool, false))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "accept")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("Pid", QVariant(int, 172))("QueryMessageId", QVariant(int, 0))("QueryPassword", QVariant(bool, true))("QueryUserName", QVariant(bool, true))("Secret", QVariant(QString, "testSecret"))("StoredIdentity", QVariant(bool, false))("UserName", QVariant(QString, "testUsername"))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "accept")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("CaptchaImage", QVariant(QByteArray, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("Pid", QVariant(int, 172))("QueryMessageId", QVariant(int, 0))("StoredIdentity", QVariant(bool, false))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "reject")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("CaptchaImage", QVariant(QByteArray, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("Pid", QVariant(int, 172))("QueryMessageId", QVariant(int, 0))("QueryPassword", QVariant(bool, true))("QueryUserName", QVariant(bool, true))("Secret", QVariant(QString, "testSecret"))("StoredIdentity", QVariant(bool, false))("UserName", QVariant(QString, "testUsername"))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "reject")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("OpenUrl", QVariant(QString, "www.google.com"))("Pid", QVariant(int, 172))("StoredIdentity", QVariant(bool, false))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "accept")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("Pid", QVariant(int, 172))("QueryMessageId", QVariant(int, 0))("QueryPassword", QVariant(bool, true))("QueryUserName", QVariant(bool, true))("Secret", QVariant(QString, "testSecret"))("StoredIdentity", QVariant(bool, false))("UserName", QVariant(QString, "testUsername"))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "accept")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("CaptchaImage", QVariant(QByteArray, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("Pid", QVariant(int, 172))("QueryMessageId", QVariant(int, 0))("StoredIdentity", QVariant(bool, false))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "reject")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("CaptchaImage", QVariant(QByteArray, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("Pid", QVariant(int, 172))("QueryMessageId", QVariant(int, 0))("QueryPassword", QVariant(bool, true))("QueryUserName", QVariant(bool, true))("Secret", QVariant(QString, "testSecret"))("StoredIdentity", QVariant(bool, false))("UserName", QVariant(QString, "testUsername"))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "reject")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() void SignOnUI::cancelUiRequest(const QString&) "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"
PASS   : TestAuthSession::processUi_with_existing_identity()
QWARN  : TestAuthSession::processUi_and_cancel() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.AuthSession" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QDEBUG : TestAuthSession::processUi_and_cancel() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("OpenUrl", QVariant(QString, "www.yahoo.com"))("Pid", QVariant(int, 172))("StoredIdentity", QVariant(bool, false))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_10"))("watchdog", QVariant(QString, "accept")))
QDEBUG : TestAuthSession::processUi_and_cancel() void SignOnUI::cancelUiRequest(const QString&) "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_10"
PASS   : TestAuthSession::processUi_and_cancel()
QWARN  : TestAuthSession::windowId() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.AuthSession" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QDEBUG : TestAuthSession::windowId() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("OpenUrl", QVariant(QString, "www.yahoo.com"))("Pid", QVariant(int, 172))("StoredIdentity", QVariant(bool, false))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_11"))("watchdog", QVariant(QString, "accept")))
QDEBUG : TestAuthSession::windowId() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("OpenUrl", QVariant(QString, "www.google.com"))("Pid", QVariant(int, 172))("StoredIdentity", QVariant(bool, false))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_11"))("watchdog", QVariant(QString, "accept")))
QDEBUG : TestAuthSession::windowId() void SignOnUI::cancelUiRequest(const QString&) "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_11"
PASS   : TestAuthSession::windowId()
PASS   : TestAuthSession::cancel()
QDEBUG : TestAuthSession::cleanupTestCase() BYE!
PASS   : TestAuthSession::cleanupTestCase()
Totals: 21 passed, 0 failed, 1 skipped, 0 blacklisted, 43796ms
********* Finished testing of TestAuthSession *********
```

</details>

Four secure storage checks and one session signal check were skipped by the Qt tests.

| Case | Result |
|---|---|
| `SsoTestClient::initTestCase()` | PASS |
| `SsoTestClient::queryIdentities()` | PASS |
| `SsoTestClient::queryMethods()` | PASS |
| `SsoTestClient::queryMechanisms()` | PASS |
| `SsoTestClient::clear() Skipping until secure storage gets stabilized.` | SKIP |
| `SsoTestClient::queryAvailableMetods()` | PASS |
| `SsoTestClient::storeCredentials(with methods)` | PASS |
| `SsoTestClient::storeCredentials(without methods)` | PASS |
| `SsoTestClient::requestCredentialsUpdate()` | PASS |
| `SsoTestClient::queryInfo()` | PASS |
| `SsoTestClient::addReference()` | PASS |
| `SsoTestClient::removeReference()` | PASS |
| `SsoTestClient::verifyUser()` | PASS |
| `SsoTestClient::verifySecret()` | PASS |
| `SsoTestClient::signOut()` | PASS |
| `SsoTestClient::remove() Skipping until secure storage gets stabilized.` | SKIP |
| `SsoTestClient::sessionTest()` | PASS |
| `SsoTestClient::multipleRemove() Skipping until secure storage gets stabilized.` | SKIP |
| `SsoTestClient::removeStoreRemove() Skipping until secure storage gets stabilized.` | SKIP |
| `SsoTestClient::queryAuthPluginACL()` | PASS |
| `SsoTestClient::emptyPasswordRegression()` | PASS |
| `SsoTestClient::cleanupTestCase()` | PASS |
| `TestAuthSession::initTestCase()` | PASS |
| `TestAuthSession::sessionData()` | PASS |
| `TestAuthSession::queryMechanisms_existing_method()` | PASS |
| `TestAuthSession::queryMechanisms_nonexisting_method()` | PASS |
| `TestAuthSession::process_with_new_identity()` | PASS |
| `TestAuthSession::process_with_existing_identity()` | PASS |
| `TestAuthSession::process_with_nonexisting_type()` | PASS |
| `TestAuthSession::process_with_nonexisting_method()` | PASS |
| `TestAuthSession::process_with_unauthorized_method()` | PASS |
| `TestAuthSession::process_many_times_after_auth()` | PASS |
| `TestAuthSession::process_many_times_before_auth()` | PASS |
| `TestAuthSession::process_after_timeout()` | PASS |
| `TestAuthSession::cancel_immediately()` | PASS |
| `TestAuthSession::cancel_with_delay()` | PASS |
| `TestAuthSession::cancel_without_process()` | PASS |
| `TestAuthSession::handle_destroyed_signal() testing in sb` | SKIP |
| `TestAuthSession::multi_thread_test()` | PASS |
| `TestAuthSession::processUi_with_existing_identity()` | PASS |
| `TestAuthSession::processUi_and_cancel()` | PASS |
| `TestAuthSession::windowId()` | PASS |
| `TestAuthSession::cancel()` | PASS |
| `TestAuthSession::cleanupTestCase()` | PASS |

<a id="on-2"></a>

## 2. signon-passwordplugin-tests · 9 passed

Check password authentication.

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

<details>
<summary>Command output · exit 0</summary>

```text
********* Start testing of PasswordPluginTest *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
QDEBUG : PasswordPluginTest::initTestCase() 



 ----------------- initTestCase ----------------


QDEBUG : PasswordPluginTest::initTestCase() 

 ----------------- initTestCase DONE ----------------


PASS   : PasswordPluginTest::initTestCase()
QDEBUG : PasswordPluginTest::testPlugin() ../../src/plugins/password/passwordplugin.cpp 34 PasswordPlugin
QDEBUG : PasswordPluginTest::testPlugin() 



 ----------------- testPlugin ----------------


QDEBUG : PasswordPluginTest::testPlugin() Checking plugin integrity.
QDEBUG : PasswordPluginTest::testPlugin() 

 ----------------- testPlugin DONE ----------------


QDEBUG : PasswordPluginTest::testPlugin() ../../src/plugins/password/passwordplugin.cpp 39 ~PasswordPlugin
PASS   : PasswordPluginTest::testPlugin()
QDEBUG : PasswordPluginTest::testPluginType() ../../src/plugins/password/passwordplugin.cpp 34 PasswordPlugin
QDEBUG : PasswordPluginTest::testPluginType() 



 ----------------- testPluginType ----------------


QDEBUG : PasswordPluginTest::testPluginType() Checking plugin type.
QDEBUG : PasswordPluginTest::testPluginType() 

 ----------------- testPluginType DONE ----------------


QDEBUG : PasswordPluginTest::testPluginType() ../../src/plugins/password/passwordplugin.cpp 39 ~PasswordPlugin
PASS   : PasswordPluginTest::testPluginType()
QDEBUG : PasswordPluginTest::testPluginMechanisms() ../../src/plugins/password/passwordplugin.cpp 34 PasswordPlugin
QDEBUG : PasswordPluginTest::testPluginMechanisms() 



 ----------------- testPluginMechanisms ----------------


QDEBUG : PasswordPluginTest::testPluginMechanisms() Checking plugin mechanisms.
QDEBUG : PasswordPluginTest::testPluginMechanisms() QList("password")
QDEBUG : PasswordPluginTest::testPluginMechanisms() 

 ----------------- testPluginMechanisms DONE ----------------


QDEBUG : PasswordPluginTest::testPluginMechanisms() ../../src/plugins/password/passwordplugin.cpp 39 ~PasswordPlugin
PASS   : PasswordPluginTest::testPluginMechanisms()
QDEBUG : PasswordPluginTest::testPluginCancel() ../../src/plugins/password/passwordplugin.cpp 34 PasswordPlugin
QDEBUG : PasswordPluginTest::testPluginCancel() 



 ----------------- testPluginCancel ----------------


QDEBUG : PasswordPluginTest::testPluginCancel() 

 ----------------- testPluginCancel DONE ----------------


QDEBUG : PasswordPluginTest::testPluginCancel() ../../src/plugins/password/passwordplugin.cpp 39 ~PasswordPlugin
PASS   : PasswordPluginTest::testPluginCancel()
QDEBUG : PasswordPluginTest::testPluginProcess() ../../src/plugins/password/passwordplugin.cpp 34 PasswordPlugin
QDEBUG : PasswordPluginTest::testPluginProcess() 



 ----------------- testPluginProcess ----------------


QDEBUG : PasswordPluginTest::testPluginProcess() ../../src/plugins/password/passwordplugin.cpp 65 process
QDEBUG : PasswordPluginTest::testPluginProcess() got result
QDEBUG : PasswordPluginTest::testPluginProcess() ../../src/plugins/password/passwordplugin.cpp 65 process
QDEBUG : PasswordPluginTest::testPluginProcess() got result
QDEBUG : PasswordPluginTest::testPluginProcess() ../../src/plugins/password/passwordplugin.cpp 65 process
QDEBUG : PasswordPluginTest::testPluginProcess() got ui request
QDEBUG : PasswordPluginTest::testPluginProcess() ../../src/plugins/password/passwordplugin.cpp 65 process
QDEBUG : PasswordPluginTest::testPluginProcess() got ui request
QDEBUG : PasswordPluginTest::testPluginProcess() 

 ----------------- testPluginProcess DONE ----------------


QDEBUG : PasswordPluginTest::testPluginProcess() ../../src/plugins/password/passwordplugin.cpp 39 ~PasswordPlugin
PASS   : PasswordPluginTest::testPluginProcess()
QDEBUG : PasswordPluginTest::testPluginUserActionFinished() ../../src/plugins/password/passwordplugin.cpp 34 PasswordPlugin
QDEBUG : PasswordPluginTest::testPluginUserActionFinished() 



 ----------------- testPluginUserActionFinished ----------------


QDEBUG : PasswordPluginTest::testPluginUserActionFinished() ../../src/plugins/password/passwordplugin.cpp 93 userActionFinished
QDEBUG : PasswordPluginTest::testPluginUserActionFinished() got result
QDEBUG : PasswordPluginTest::testPluginUserActionFinished() ../../src/plugins/password/passwordplugin.cpp 93 userActionFinished
QDEBUG : PasswordPluginTest::testPluginUserActionFinished() got result
QDEBUG : PasswordPluginTest::testPluginUserActionFinished() ../../src/plugins/password/passwordplugin.cpp 93 userActionFinished
QDEBUG : PasswordPluginTest::testPluginUserActionFinished() got error 311 :  ""
QDEBUG : PasswordPluginTest::testPluginUserActionFinished() ../../src/plugins/password/passwordplugin.cpp 93 userActionFinished
QDEBUG : PasswordPluginTest::testPluginUserActionFinished() got error 313 :  "userActionFinished error: 1"
QDEBUG : PasswordPluginTest::testPluginUserActionFinished() 

 ----------------- testPluginUserActionFinished DONE ----------------


QDEBUG : PasswordPluginTest::testPluginUserActionFinished() ../../src/plugins/password/passwordplugin.cpp 39 ~PasswordPlugin
PASS   : PasswordPluginTest::testPluginUserActionFinished()
QDEBUG : PasswordPluginTest::testPluginRefresh() ../../src/plugins/password/passwordplugin.cpp 34 PasswordPlugin
QDEBUG : PasswordPluginTest::testPluginRefresh() 



 ----------------- testPluginRefresh ----------------


QDEBUG : PasswordPluginTest::testPluginRefresh() got ui request
QDEBUG : PasswordPluginTest::testPluginRefresh() 

 ----------------- testPluginRefresh DONE ----------------


QDEBUG : PasswordPluginTest::testPluginRefresh() ../../src/plugins/password/passwordplugin.cpp 39 ~PasswordPlugin
PASS   : PasswordPluginTest::testPluginRefresh()
QDEBUG : PasswordPluginTest::cleanupTestCase() 



 ----------------- cleanupTestCase ----------------


QDEBUG : PasswordPluginTest::cleanupTestCase() 

 ----------------- cleanupTestCase DONE ----------------


PASS   : PasswordPluginTest::cleanupTestCase()
Totals: 9 passed, 0 failed, 0 skipped, 0 blacklisted, 2ms
********* Finished testing of PasswordPluginTest *********
```

</details>

| Case | Result |
|---|---|
| `PasswordPluginTest::initTestCase()` | PASS |
| `PasswordPluginTest::testPlugin()` | PASS |
| `PasswordPluginTest::testPluginType()` | PASS |
| `PasswordPluginTest::testPluginMechanisms()` | PASS |
| `PasswordPluginTest::testPluginCancel()` | PASS |
| `PasswordPluginTest::testPluginProcess()` | PASS |
| `PasswordPluginTest::testPluginUserActionFinished()` | PASS |
| `PasswordPluginTest::testPluginRefresh()` | PASS |
| `PasswordPluginTest::cleanupTestCase()` | PASS |

<a id="on-3"></a>

## 3. tst_access_control · 8 passed

Check access decisions.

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

<details>
<summary>Command output · exit 0</summary>

```text
********* Start testing of SignOnTests::AccessControlTest *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : SignOnTests::AccessControlTest::initTestCase()
QDEBUG : SignOnTests::AccessControlTest::testOwner() Owner: "/usr/lib64/signon/tst_access_control"
PASS   : SignOnTests::AccessControlTest::testOwner()
QDEBUG : SignOnTests::AccessControlTest::testAccessDenied() Identity was created: 2
PASS   : SignOnTests::AccessControlTest::testAccessDenied()
QDEBUG : SignOnTests::AccessControlTest::testAccessDeniedSession() Identity was created: 3
PASS   : SignOnTests::AccessControlTest::testAccessDeniedSession()
QDEBUG : SignOnTests::AccessControlTest::testAccessAllowed() Identity was created: 4
PASS   : SignOnTests::AccessControlTest::testAccessAllowed()
QDEBUG : SignOnTests::AccessControlTest::testAccessRequestAllowed() Identity was created: 5
PASS   : SignOnTests::AccessControlTest::testAccessRequestAllowed()
QDEBUG : SignOnTests::AccessControlTest::testAccessRequestAllowedSession() Identity was created: 6
PASS   : SignOnTests::AccessControlTest::testAccessRequestAllowedSession()
PASS   : SignOnTests::AccessControlTest::cleanupTestCase()
Totals: 8 passed, 0 failed, 0 skipped, 0 blacklisted, 294ms
********* Finished testing of SignOnTests::AccessControlTest *********
```

</details>

| Case | Result |
|---|---|
| `SignOnTests::AccessControlTest::initTestCase()` | PASS |
| `SignOnTests::AccessControlTest::testOwner()` | PASS |
| `SignOnTests::AccessControlTest::testAccessDenied()` | PASS |
| `SignOnTests::AccessControlTest::testAccessDeniedSession()` | PASS |
| `SignOnTests::AccessControlTest::testAccessAllowed()` | PASS |
| `SignOnTests::AccessControlTest::testAccessRequestAllowed()` | PASS |
| `SignOnTests::AccessControlTest::testAccessRequestAllowedSession()` | PASS |
| `SignOnTests::AccessControlTest::cleanupTestCase()` | PASS |

<a id="on-4"></a>

## 4. tst_access_control_manager · 4 passed

Exercise the access manager.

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

<details>
<summary>Command output · exit 0</summary>

```text
********* Start testing of AccessControlManagerTest *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : AccessControlManagerTest::initTestCase()
PASS   : AccessControlManagerTest::test_abstract()
PASS   : AccessControlManagerTest::test_abstractRequest()
PASS   : AccessControlManagerTest::cleanupTestCase()
Totals: 4 passed, 0 failed, 0 skipped, 0 blacklisted, 12ms
********* Finished testing of AccessControlManagerTest *********
```

</details>

| Case | Result |
|---|---|
| `AccessControlManagerTest::initTestCase()` | PASS |
| `AccessControlManagerTest::test_abstract()` | PASS |
| `AccessControlManagerTest::test_abstractRequest()` | PASS |
| `AccessControlManagerTest::cleanupTestCase()` | PASS |

<a id="on-5"></a>

## 5. tst_access_control_manager_helper · 15 passed

Test the access manager helper.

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

<details>
<summary>Command output · exit 0</summary>

```text
********* Start testing of AccessControlManagerHelperTest *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : AccessControlManagerHelperTest::initTestCase()
PASS   : AccessControlManagerHelperTest::testOwnership(DB error)
PASS   : AccessControlManagerHelperTest::testOwnership(empty)
PASS   : AccessControlManagerHelperTest::testOwnership(is only owner)
PASS   : AccessControlManagerHelperTest::testOwnership(is co-owner)
PASS   : AccessControlManagerHelperTest::testIdentityAccess(DB error)
PASS   : AccessControlManagerHelperTest::testIdentityAccess(is owner, ACL empty)
PASS   : AccessControlManagerHelperTest::testIdentityAccess(is owner, not in ACL)
PASS   : AccessControlManagerHelperTest::testIdentityAccess(is owner, in ACL)
PASS   : AccessControlManagerHelperTest::testIdentityAccess(is owner, ACL=*)
QCRITICAL: AccessControlManagerHelperTest::testIdentityAccess(not owner, ACL empty) ../../src/signond/accesscontrolmanagerhelper.cpp 154 peerHasOneOfAccesses given peer does not have needed permissions
PASS   : AccessControlManagerHelperTest::testIdentityAccess(not owner, ACL empty)
QCRITICAL: AccessControlManagerHelperTest::testIdentityAccess(not owner, not in ACL) ../../src/signond/accesscontrolmanagerhelper.cpp 154 peerHasOneOfAccesses given peer does not have needed permissions
QCRITICAL: AccessControlManagerHelperTest::testIdentityAccess(not owner, not in ACL) ../../src/signond/accesscontrolmanagerhelper.cpp 154 peerHasOneOfAccesses given peer does not have needed permissions
PASS   : AccessControlManagerHelperTest::testIdentityAccess(not owner, not in ACL)
QCRITICAL: AccessControlManagerHelperTest::testIdentityAccess(not owner, in ACL) ../../src/signond/accesscontrolmanagerhelper.cpp 154 peerHasOneOfAccesses given peer does not have needed permissions
PASS   : AccessControlManagerHelperTest::testIdentityAccess(not owner, in ACL)
QCRITICAL: AccessControlManagerHelperTest::testIdentityAccess(not owner, ACL=*) ../../src/signond/accesscontrolmanagerhelper.cpp 154 peerHasOneOfAccesses given peer does not have needed permissions
PASS   : AccessControlManagerHelperTest::testIdentityAccess(not owner, ACL=*)
PASS   : AccessControlManagerHelperTest::cleanupTestCase()
Totals: 15 passed, 0 failed, 0 skipped, 0 blacklisted, 2ms
********* Finished testing of AccessControlManagerHelperTest *********
```

</details>

| Case | Result |
|---|---|
| `AccessControlManagerHelperTest::initTestCase()` | PASS |
| `AccessControlManagerHelperTest::testOwnership(DB error)` | PASS |
| `AccessControlManagerHelperTest::testOwnership(empty)` | PASS |
| `AccessControlManagerHelperTest::testOwnership(is only owner)` | PASS |
| `AccessControlManagerHelperTest::testOwnership(is co-owner)` | PASS |
| `AccessControlManagerHelperTest::testIdentityAccess(DB error)` | PASS |
| `AccessControlManagerHelperTest::testIdentityAccess(is owner, ACL empty)` | PASS |
| `AccessControlManagerHelperTest::testIdentityAccess(is owner, not in ACL)` | PASS |
| `AccessControlManagerHelperTest::testIdentityAccess(is owner, in ACL)` | PASS |
| `AccessControlManagerHelperTest::testIdentityAccess(is owner, ACL=*)` | PASS |
| `AccessControlManagerHelperTest::testIdentityAccess(not owner, ACL empty)` | PASS |
| `AccessControlManagerHelperTest::testIdentityAccess(not owner, not in ACL)` | PASS |
| `AccessControlManagerHelperTest::testIdentityAccess(not owner, in ACL)` | PASS |
| `AccessControlManagerHelperTest::testIdentityAccess(not owner, ACL=*)` | PASS |
| `AccessControlManagerHelperTest::cleanupTestCase()` | PASS |

<a id="on-6"></a>

## 6. tst_database · 17 passed

Store and retrieve sign-on data.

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

<details>
<summary>Command output · exit 0</summary>

```text
********* Start testing of TestDatabase *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestDatabase::initTestCase()
PASS   : TestDatabase::createTableStructureTest()
PASS   : TestDatabase::queryListTest()
QDEBUG : TestDatabase::insertMethodsTest() QList("Test", "Test2")
QDEBUG : TestDatabase::insertMethodsTest() QList("M1", "M2")
PASS   : TestDatabase::insertMethodsTest()
PASS   : TestDatabase::methodsTest()
PASS   : TestDatabase::checkPasswordTest()
QDEBUG : TestDatabase::credentialsTest() 3 "Caption"
QDEBUG : TestDatabase::credentialsTest() 4 "Caption"
PASS   : TestDatabase::credentialsTest()
PASS   : TestDatabase::insertCredentialsTest()
PASS   : TestDatabase::updateCredentialsTest()
PASS   : TestDatabase::removeCredentialsTest()
PASS   : TestDatabase::clearTest()
QDEBUG : TestDatabase::dataTest() QMap(("token", QVariant(QString, "tokenval")))
QDEBUG : TestDatabase::dataTest() QMap(("token", QVariant(Invalid))("token2", QVariant(Invalid)))
QDEBUG : TestDatabase::dataTest() QMap(("token", QVariant(Invalid))("token2", QVariant(Invalid)))
QCRITICAL: TestDatabase::dataTest() ../../src/signond/default-secrets-storage.cpp 210 storeData storing data max size exceeded
PASS   : TestDatabase::dataTest()
QDEBUG : TestDatabase::referenceTest() QList("ref1")
QDEBUG : TestDatabase::referenceTest() QList()
QDEBUG : TestDatabase::referenceTest() QList("ref1")
QDEBUG : TestDatabase::referenceTest() QList()
PASS   : TestDatabase::referenceTest()
PASS   : TestDatabase::cacheTest()
QDEBUG : TestDatabase::accessControlListTest() QList("AID::12345678", "AID::87654321", "test::property")
PASS   : TestDatabase::accessControlListTest()
PASS   : TestDatabase::credentialsOwnerSecurityTokenTest()
PASS   : TestDatabase::cleanupTestCase()
Totals: 17 passed, 0 failed, 0 skipped, 0 blacklisted, 939ms
********* Finished testing of TestDatabase *********
```

</details>

| Case | Result |
|---|---|
| `TestDatabase::initTestCase()` | PASS |
| `TestDatabase::createTableStructureTest()` | PASS |
| `TestDatabase::queryListTest()` | PASS |
| `TestDatabase::insertMethodsTest()` | PASS |
| `TestDatabase::methodsTest()` | PASS |
| `TestDatabase::checkPasswordTest()` | PASS |
| `TestDatabase::credentialsTest()` | PASS |
| `TestDatabase::insertCredentialsTest()` | PASS |
| `TestDatabase::updateCredentialsTest()` | PASS |
| `TestDatabase::removeCredentialsTest()` | PASS |
| `TestDatabase::clearTest()` | PASS |
| `TestDatabase::dataTest()` | PASS |
| `TestDatabase::referenceTest()` | PASS |
| `TestDatabase::cacheTest()` | PASS |
| `TestDatabase::accessControlListTest()` | PASS |
| `TestDatabase::credentialsOwnerSecurityTokenTest()` | PASS |
| `TestDatabase::cleanupTestCase()` | PASS |

<a id="on-7"></a>

## 7. tst_pluginproxy · 11 cases · 10 passed, 1 skipped

Check communication with plug-ins.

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

<details>
<summary>Command output · exit 0</summary>

```text
********* Start testing of TestPluginProxy *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestPluginProxy::initTestCase()
QDEBUG : TestPluginProxy::create_nonexisting() ../../src/signond/pluginproxy.cpp 76 PluginProxy
QDEBUG : TestPluginProxy::create_nonexisting() ../../src/signond/pluginproxy.cpp 454 onExit Plugin process exit with code  1  :  QProcess::NormalExit
QDEBUG : TestPluginProxy::create_nonexisting() ../../src/signond/pluginproxy.cpp 156 createNewPluginProxy The process cannot load plugin
PASS   : TestPluginProxy::create_nonexisting()
QDEBUG : TestPluginProxy::create_dummy() ../../src/signond/pluginproxy.cpp 76 PluginProxy
QDEBUG : TestPluginProxy::create_dummy() ../../src/signond/pluginproxy.cpp 498 queryMechanisms
QDEBUG : TestPluginProxy::create_dummy() ../../src/signond/pluginproxy.cpp 521 queryMechanisms QList("mech1", "mech2", "mech3", "BLOB")
QDEBUG : TestPluginProxy::create_dummy() ../../src/signond/pluginproxy.cpp 174 createNewPluginProxy The process is started
PASS   : TestPluginProxy::create_dummy()
PASS   : TestPluginProxy::type_for_dummy()
PASS   : TestPluginProxy::mechanisms_for_dummy()
QDEBUG : TestPluginProxy::process_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 4
QDEBUG : TestPluginProxy::process_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 4
QDEBUG : TestPluginProxy::process_for_dummy() ../../src/signond/pluginproxy.cpp 426 handlePluginResponse PLUGIN_RESPONSE_SIGNAL
QDEBUG : TestPluginProxy::process_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 4
QDEBUG : TestPluginProxy::process_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 4
QDEBUG : TestPluginProxy::process_for_dummy() ../../src/signond/pluginproxy.cpp 426 handlePluginResponse PLUGIN_RESPONSE_SIGNAL
QDEBUG : TestPluginProxy::process_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 4
QDEBUG : TestPluginProxy::process_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 4
QDEBUG : TestPluginProxy::process_for_dummy() ../../src/signond/pluginproxy.cpp 426 handlePluginResponse PLUGIN_RESPONSE_SIGNAL
QDEBUG : TestPluginProxy::process_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 4
QDEBUG : TestPluginProxy::process_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 4
QDEBUG : TestPluginProxy::process_for_dummy() ../../src/signond/pluginproxy.cpp 426 handlePluginResponse PLUGIN_RESPONSE_SIGNAL
QDEBUG : TestPluginProxy::process_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 4
QDEBUG : TestPluginProxy::process_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 4
QDEBUG : TestPluginProxy::process_for_dummy() ../../src/signond/pluginproxy.cpp 426 handlePluginResponse PLUGIN_RESPONSE_SIGNAL
QDEBUG : TestPluginProxy::process_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 4
QDEBUG : TestPluginProxy::process_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 4
QDEBUG : TestPluginProxy::process_for_dummy() ../../src/signond/pluginproxy.cpp 426 handlePluginResponse PLUGIN_RESPONSE_SIGNAL
QDEBUG : TestPluginProxy::process_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 4
QDEBUG : TestPluginProxy::process_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 4
QDEBUG : TestPluginProxy::process_for_dummy() ../../src/signond/pluginproxy.cpp 426 handlePluginResponse PLUGIN_RESPONSE_SIGNAL
QDEBUG : TestPluginProxy::process_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 4
QDEBUG : TestPluginProxy::process_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 4
QDEBUG : TestPluginProxy::process_for_dummy() ../../src/signond/pluginproxy.cpp 426 handlePluginResponse PLUGIN_RESPONSE_SIGNAL
QDEBUG : TestPluginProxy::process_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 4
QDEBUG : TestPluginProxy::process_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 4
QDEBUG : TestPluginProxy::process_for_dummy() ../../src/signond/pluginproxy.cpp 426 handlePluginResponse PLUGIN_RESPONSE_SIGNAL
QDEBUG : TestPluginProxy::process_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 4
QDEBUG : TestPluginProxy::process_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 4
QDEBUG : TestPluginProxy::process_for_dummy() ../../src/signond/pluginproxy.cpp 426 handlePluginResponse PLUGIN_RESPONSE_SIGNAL
QDEBUG : TestPluginProxy::process_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 1
QDEBUG : TestPluginProxy::process_for_dummy() ../../src/signond/pluginproxy.cpp 329 onReadStandardOutput PROXY EXPECTED DATA SIZE: 253
QDEBUG : TestPluginProxy::process_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 1
QDEBUG : TestPluginProxy::process_for_dummy() ../../src/signond/pluginproxy.cpp 348 handlePluginResponse PLUGIN_RESPONSE_RESULT
QDEBUG : TestPluginProxy::process_for_dummy() QMap(("ProvidedTokens", QVariant(QVariantMap, QMap(("AccessToken", QVariant(QString, "12345"))("RefreshToken", QVariant(QString, "abcde")))))("Realm", QVariant(QString, "testRealm_after_test"))("UserName", QVariant(QString, "testUsername")))
PASS   : TestPluginProxy::process_for_dummy()
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 426 handlePluginResponse PLUGIN_RESPONSE_SIGNAL
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 426 handlePluginResponse PLUGIN_RESPONSE_SIGNAL
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 426 handlePluginResponse PLUGIN_RESPONSE_SIGNAL
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 426 handlePluginResponse PLUGIN_RESPONSE_SIGNAL
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 426 handlePluginResponse PLUGIN_RESPONSE_SIGNAL
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 426 handlePluginResponse PLUGIN_RESPONSE_SIGNAL
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 426 handlePluginResponse PLUGIN_RESPONSE_SIGNAL
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 426 handlePluginResponse PLUGIN_RESPONSE_SIGNAL
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 426 handlePluginResponse PLUGIN_RESPONSE_SIGNAL
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 426 handlePluginResponse PLUGIN_RESPONSE_SIGNAL
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 442 handlePluginResponse plugin has more to read after handling a response
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 5
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 329 onReadStandardOutput PROXY EXPECTED DATA SIZE: 40
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 5
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 367 handlePluginResponse PLUGIN_RESPONSE_UI
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 390 handlePluginResponse ui policy prevented ui launch
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 200 processUi
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 3
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 3
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 410 handlePluginResponse PLUGIN_RESPONSE_ERROR
QDEBUG : TestPluginProxy::processUi_for_dummy() 304
QDEBUG : TestPluginProxy::processUi_for_dummy() "userActionFinished forbidden "
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 426 handlePluginResponse PLUGIN_RESPONSE_SIGNAL
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 426 handlePluginResponse PLUGIN_RESPONSE_SIGNAL
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 426 handlePluginResponse PLUGIN_RESPONSE_SIGNAL
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 426 handlePluginResponse PLUGIN_RESPONSE_SIGNAL
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 426 handlePluginResponse PLUGIN_RESPONSE_SIGNAL
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 426 handlePluginResponse PLUGIN_RESPONSE_SIGNAL
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 426 handlePluginResponse PLUGIN_RESPONSE_SIGNAL
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 426 handlePluginResponse PLUGIN_RESPONSE_SIGNAL
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 426 handlePluginResponse PLUGIN_RESPONSE_SIGNAL
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 426 handlePluginResponse PLUGIN_RESPONSE_SIGNAL
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 442 handlePluginResponse plugin has more to read after handling a response
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 5
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 329 onReadStandardOutput PROXY EXPECTED DATA SIZE: 40
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 5
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 367 handlePluginResponse PLUGIN_RESPONSE_UI
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 396 handlePluginResponse open ui
PASS   : TestPluginProxy::processUi_for_dummy()
QDEBUG : TestPluginProxy::process_wrong_mech_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 3
QDEBUG : TestPluginProxy::process_wrong_mech_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 3
QDEBUG : TestPluginProxy::process_wrong_mech_for_dummy() ../../src/signond/pluginproxy.cpp 410 handlePluginResponse PLUGIN_RESPONSE_ERROR
QDEBUG : TestPluginProxy::process_wrong_mech_for_dummy() 301   "The given mechanism is unavailable"
PASS   : TestPluginProxy::process_wrong_mech_for_dummy()
QDEBUG : TestPluginProxy::process_and_cancel_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 4
QDEBUG : TestPluginProxy::process_and_cancel_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 4
QDEBUG : TestPluginProxy::process_and_cancel_for_dummy() ../../src/signond/pluginproxy.cpp 426 handlePluginResponse PLUGIN_RESPONSE_SIGNAL
QDEBUG : TestPluginProxy::process_and_cancel_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 4
QDEBUG : TestPluginProxy::process_and_cancel_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 4
QDEBUG : TestPluginProxy::process_and_cancel_for_dummy() ../../src/signond/pluginproxy.cpp 426 handlePluginResponse PLUGIN_RESPONSE_SIGNAL
QDEBUG : TestPluginProxy::process_and_cancel_for_dummy() ../../src/signond/pluginproxy.cpp 236 cancel
QDEBUG : TestPluginProxy::process_and_cancel_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 3
QDEBUG : TestPluginProxy::process_and_cancel_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 3
QDEBUG : TestPluginProxy::process_and_cancel_for_dummy() ../../src/signond/pluginproxy.cpp 410 handlePluginResponse PLUGIN_RESPONSE_ERROR
QDEBUG : TestPluginProxy::process_and_cancel_for_dummy() 311
QDEBUG : TestPluginProxy::process_and_cancel_for_dummy() "The operation is canceled"
PASS   : TestPluginProxy::process_and_cancel_for_dummy()
SKIP   : TestPluginProxy::wrong_user_for_dummy() This test need to be run as root
   Loc: [testpluginproxy.cpp(300)]
QDEBUG : TestPluginProxy::cleanupTestCase() ../../src/signond/pluginproxy.cpp 243 stop
QDEBUG : TestPluginProxy::cleanupTestCase() ../../src/signond/pluginproxy.cpp 454 onExit Plugin process exit with code  0  :  QProcess::NormalExit
PASS   : TestPluginProxy::cleanupTestCase()
Totals: 10 passed, 0 failed, 1 skipped, 0 blacklisted, 3212ms
********* Finished testing of TestPluginProxy *********
```

</details>

The wrong-user check requires root and was skipped under the test account.

| Case | Result |
|---|---|
| `TestPluginProxy::initTestCase()` | PASS |
| `TestPluginProxy::create_nonexisting()` | PASS |
| `TestPluginProxy::create_dummy()` | PASS |
| `TestPluginProxy::type_for_dummy()` | PASS |
| `TestPluginProxy::mechanisms_for_dummy()` | PASS |
| `TestPluginProxy::process_for_dummy()` | PASS |
| `TestPluginProxy::processUi_for_dummy()` | PASS |
| `TestPluginProxy::process_wrong_mech_for_dummy()` | PASS |
| `TestPluginProxy::process_and_cancel_for_dummy()` | PASS |
| `TestPluginProxy::wrong_user_for_dummy() This test need to be run as root` | SKIP |
| `TestPluginProxy::cleanupTestCase()` | PASS |

<a id="on-8"></a>

## 8. tst_timeouts · 4 passed

Exercise timeout handling.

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

<details>
<summary>Command output · exit 0</summary>

```text
********* Start testing of TimeoutsTest *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TimeoutsTest::initTestCase()
QDEBUG : TimeoutsTest::identityTimeout() Got path "/com/google/code/AccountsSSO/SingleSignOn/Identity_0"
PASS   : TimeoutsTest::identityTimeout()
QWARN  : TimeoutsTest::identityRegisterTwice() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.Identity" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QDEBUG : TimeoutsTest::identityRegisterTwice() Got path "/com/google/code/AccountsSSO/SingleSignOn/Identity_4"
QDEBUG : TimeoutsTest::identityRegisterTwice() Got path "/com/google/code/AccountsSSO/SingleSignOn/Identity_4"
PASS   : TimeoutsTest::identityRegisterTwice()
PASS   : TimeoutsTest::cleanupTestCase()
Totals: 4 passed, 0 failed, 0 skipped, 0 blacklisted, 12265ms
********* Finished testing of TimeoutsTest *********
```

</details>

| Case | Result |
|---|---|
| `TimeoutsTest::initTestCase()` | PASS |
| `TimeoutsTest::identityTimeout()` | PASS |
| `TimeoutsTest::identityRegisterTwice()` | PASS |
| `TimeoutsTest::cleanupTestCase()` | PASS |
