# systemd · x86_64 · PASS · 311–370

Only program outcomes were recorded.

<a id="on-747"></a>

## 747. test-specifier · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-specifier
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_specifiers_missing_data_ok */
/* test_specifiers_assorted */
%a → ffffffff-ffff-ffff-ffff-ffffffffffff
%b → 18446744073709551615
/* test_specifiers */
%a → x86-64
%A → 
%b → d60907a836d94e449faeeaed5de1f5cf
%B → 
%H → 62019125f9ee
%l → 62019125f9ee
%q → 62019125f9ee
%m → 0123456789abcdef0123456789abcdef
%M → 
%o → openruyi
%v → 7.3.6-200.fc44.x86_64
%w → Creek
%W → 
%g → root
%G → 0
%u → root
%U → 0
%h → /tmp/tester
%T → /tmp
%V → /var/tmp
/* test_specifier_real_path_missing_file */
/* test_specifier_real_path */
/* test_specifier_printf */
/* test_specifier_escape_strv */
/* test_specifier_escape */
xxx a=AAAA b=BBBB e= yyy
boot=d60907a836d94e449faeeaed5de1f5cf, host=62019125f9ee, pretty=62019125f9ee, version=7.3.6-200.fc44.x86_64, arch=x86-64, empty=
os=openruyi, os-version=Creek, build=, variant=, empty=
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

<a id="on-748"></a>

## 748. test-stat-util · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-stat-util
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_fd_verify_linked */
/* test_anonymous_inode */
/* test_inode_type_from_string */
/* test_dir_is_empty */
/* test_path_is_read_only_fs */
path_is_read_only_fs("/"): 0, no
path_is_read_only_fs("/run"): 0, no
path_is_read_only_fs("/sys"): 1, yes
path_is_read_only_fs("/sys/"): 1, yes
path_is_read_only_fs("/proc"): 0, no
path_is_read_only_fs("/i-dont-exist"): -2, ENOENT
path_is_read_only_fs("/var"): 0, no
path_is_read_only_fs("/var/lib"): 0, no
/* test_path_is_temporary_fs */
path_is_temporary_fs("/"): 0, no
path_is_temporary_fs("/run"): 1, yes
path_is_temporary_fs("/sys"): 0, no
path_is_temporary_fs("/sys/"): 0, no
path_is_temporary_fs("/proc"): 0, no
path_is_temporary_fs("/i-dont-exist"): -2, ENOENT
path_is_temporary_fs("/var"): 0, no
path_is_temporary_fs("/var/lib"): 0, no
/* test_path_is_fs_type */
/* test_is_symlink */
/* test_inode_same */
Failed to mount /tmp/test-files_same.PNjkeB (type n/a) on /tmp/.#0c88338b6691bf6b (MS_BIND ""): Operation not permitted
/* test_null_or_empty_path_with_root_symlinks */
/* test_null_or_empty_path_with_root */
/* test_null_or_empty_path */
/* test_statx_definitions */
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

<a id="on-749"></a>

## 749. test-static-destruct · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-static-destruct
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_static_destruct */
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

<a id="on-750"></a>

## 750. test-stdio · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-stdio
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_read_only */
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

<a id="on-751"></a>

## 751. test-strbuf · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-strbuf
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_strbuf */
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

<a id="on-752"></a>

## 752. test-string-util · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-string-util
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_strverscmp_improved_rpm */
'1.0' == '1.0'
'1.0' < '2.0'
'2.0' > '1.0'
'2.0.1' == '2.0.1'
'2.0' < '2.0.1'
'2.0.1' > '2.0'
'2.0.1a' == '2.0.1a'
'2.0.1a' > '2.0.1'
'2.0.1' < '2.0.1a'
'5.5p1' == '5.5p1'
'5.5p1' < '5.5p2'
'5.5p2' > '5.5p1'
'5.5p10' == '5.5p10'
'5.5p1' < '5.5p10'
'5.5p10' > '5.5p1'
'10xyz' > '10.1xyz'
'10.1xyz' < '10xyz'
'xyz10' == 'xyz10'
'xyz10' < 'xyz10.1'
'xyz10.1' > 'xyz10'
'xyz.4' == 'xyz.4'
'xyz.4' < '8'
'8' > 'xyz.4'
'xyz.4' < '2'
'2' > 'xyz.4'
'5.5p2' < '5.6p1'
'5.6p1' > '5.5p2'
'5.6p1' < '6.5p1'
'6.5p1' > '5.6p1'
'6.0.rc1' > '6.0'
'6.0' < '6.0.rc1'
'10b2' > '10a1'
'10a2' < '10b2'
'1.0aa' == '1.0aa'
'1.0a' < '1.0aa'
'1.0aa' > '1.0a'
'10.0001' == '10.0001'
'10.0001' == '10.1'
'10.1' == '10.0001'
'10.0001' < '10.0039'
'10.0039' > '10.0001'
'4.999.9' < '5.0'
'5.0' > '4.999.9'
'20101121' == '20101121'
'20101121' < '20101122'
'20101122' > '20101121'
'2_0' == '2_0'
'2.0' < '2_0'
'2_0' > '2.0'
'a' == 'a'
'a+' == 'a+'
'a+' == 'a_'
'a_' == 'a+'
'+a' == '+a'
'+a' == '_a'
'_a' == '+a'
'+_' == '+_'
'_+' == '+_'
'_+' == '_+'
'+' == '_'
'_' == '+'
'1.0~rc1' == '1.0~rc1'
'1.0~rc1' < '1.0'
'1.0' > '1.0~rc1'
'1.0~rc1' < '1.0~rc2'
'1.0~rc2' > '1.0~rc1'
'1.0~rc1~git123' == '1.0~rc1~git123'
'1.0~rc1~git123' < '1.0~rc1'
'1.0~rc1' > '1.0~rc1~git123'
'1.0^' == '1.0^'
'1.0^' > '1.0'
'1.0' < '1.0^'
'1.0^git1' == '1.0^git1'
'1.0^git1' > '1.0'
'1.0' < '1.0^git1'
'1.0^git1' < '1.0^git2'
'1.0^git2' > '1.0^git1'
'1.0^git1' < '1.01'
'1.01' > '1.0^git1'
'1.0^20160101' == '1.0^20160101'
'1.0^20160101' < '1.0.1'
'1.0.1' > '1.0^20160101'
'1.0^20160101^git1' == '1.0^20160101^git1'
'1.0^20160102' > '1.0^20160101^git1'
'1.0^20160101^git1' < '1.0^20160102'
'1.0~rc1^git1' == '1.0~rc1^git1'
'1.0~rc1^git1' > '1.0~rc1'
'1.0~rc1' < '1.0~rc1^git1'
'1.0^git1~pre' == '1.0^git1~pre'
'1.0^git1' > '1.0^git1~pre'
'1.0^git1~pre' < '1.0^git1'
/* RPM version comparison oddities */
'1b.fc17' == '1b.fc17'
'1b.fc17' > '1.fc17'
'1.fc17' < '1b.fc17'
'1g.fc17' == '1g.fc17'
'1g.fc17' > '1.fc17'
'1.fc17' < '1g.fc17'
'1.1.α' == '1.1.α'
'1.1.α' == '1.1.β'
'1.1.β' == '1.1.α'
'1.1.αα' == '1.1.α'
'1.1.α' == '1.1.ββ'
'1.1.ββ' == '1.1.αα'
/* test_strverscmp_improved */
'~1' < ''
'~1' < 'ab'
'~1' < 'abb'
'~1' < 'abc'
'~1' < '0001'
'~1' < '002'
'~1' < '12'
'~1' < '122'
'~1' < '122.9'
'~1' < '123~rc1'
'~1' < '123'
'~1' < '123-a'
'~1' < '123-a.1'
'~1' < '123-a1'
'~1' < '123-a1.1'
'~1' < '123-3'
'~1' < '123-3.1'
'~1' < '123^patch1'
'~1' < '123^1'
'~1' < '123.a-1'
'~1' < '123.1-1'
'~1' < '123a-1'
'~1' < '124'
'' < 'ab'
'' < 'abb'
'' < 'abc'
'' < '0001'
'' < '002'
'' < '12'
'' < '122'
'' < '122.9'
'' < '123~rc1'
'' < '123'
'' < '123-a'
'' < '123-a.1'
'' < '123-a1'
'' < '123-a1.1'
'' < '123-3'
'' < '123-3.1'
'' < '123^patch1'
'' < '123^1'
'' < '123.a-1'
'' < '123.1-1'
'' < '123a-1'
'' < '124'
'ab' < 'abb'
'ab' < 'abc'
'ab' < '0001'
'ab' < '002'
'ab' < '12'
'ab' < '122'
'ab' < '122.9'
'ab' < '123~rc1'
'ab' < '123'
'ab' < '123-a'
'ab' < '123-a.1'
'ab' < '123-a1'
'ab' < '123-a1.1'
'ab' < '123-3'
'ab' < '123-3.1'
'ab' < '123^patch1'
'ab' < '123^1'
'ab' < '123.a-1'
'ab' < '123.1-1'
'ab' < '123a-1'
'ab' < '124'
'abb' < 'abc'
'abb' < '0001'
'abb' < '002'
'abb' < '12'
'abb' < '122'
'abb' < '122.9'
'abb' < '123~rc1'
'abb' < '123'
'abb' < '123-a'
'abb' < '123-a.1'
'abb' < '123-a1'
'abb' < '123-a1.1'
'abb' < '123-3'
'abb' < '123-3.1'
'abb' < '123^patch1'
'abb' < '123^1'
'abb' < '123.a-1'
'abb' < '123.1-1'
'abb' < '123a-1'
'abb' < '124'
'abc' < '0001'
'abc' < '002'
'abc' < '12'
'abc' < '122'
'abc' < '122.9'
'abc' < '123~rc1'
'abc' < '123'
'abc' < '123-a'
'abc' < '123-a.1'
'abc' < '123-a1'
'abc' < '123-a1.1'
'abc' < '123-3'
'abc' < '123-3.1'
'abc' < '123^patch1'
'abc' < '123^1'
'abc' < '123.a-1'
'abc' < '123.1-1'
'abc' < '123a-1'
'abc' < '124'
'0001' < '002'
'0001' < '12'
'0001' < '122'
'0001' < '122.9'
'0001' < '123~rc1'
'0001' < '123'
'0001' < '123-a'
'0001' < '123-a.1'
'0001' < '123-a1'
'0001' < '123-a1.1'
'0001' < '123-3'
'0001' < '123-3.1'
'0001' < '123^patch1'
'0001' < '123^1'
'0001' < '123.a-1'
'0001' < '123.1-1'
'0001' < '123a-1'
'0001' < '124'
'002' < '12'
'002' < '122'
'002' < '122.9'
'002' < '123~rc1'
'002' < '123'
'002' < '123-a'
'002' < '123-a.1'
'002' < '123-a1'
'002' < '123-a1.1'
'002' < '123-3'
'002' < '123-3.1'
'002' < '123^patch1'
'002' < '123^1'
'002' < '123.a-1'
'002' < '123.1-1'
'002' < '123a-1'
'002' < '124'
'12' < '122'
'12' < '122.9'
'12' < '123~rc1'
'12' < '123'
'12' < '123-a'
'12' < '123-a.1'
'12' < '123-a1'
'12' < '123-a1.1'
'12' < '123-3'
'12' < '123-3.1'
'12' < '123^patch1'
'12' < '123^1'
'12' < '123.a-1'
'12' < '123.1-1'
'12' < '123a-1'
'12' < '124'
'122' < '122.9'
'122' < '123~rc1'
'122' < '123'
'122' < '123-a'
'122' < '123-a.1'
'122' < '123-a1'
'122' < '123-a1.1'
'122' < '123-3'
'122' < '123-3.1'
'122' < '123^patch1'
'122' < '123^1'
'122' < '123.a-1'
'122' < '123.1-1'
'122' < '123a-1'
'122' < '124'
'122.9' < '123~rc1'
'122.9' < '123'
'122.9' < '123-a'
'122.9' < '123-a.1'
'122.9' < '123-a1'
'122.9' < '123-a1.1'
'122.9' < '123-3'
'122.9' < '123-3.1'
'122.9' < '123^patch1'
'122.9' < '123^1'
'122.9' < '123.a-1'
'122.9' < '123.1-1'
'122.9' < '123a-1'
'122.9' < '124'
'123~rc1' < '123'
'123~rc1' < '123-a'
'123~rc1' < '123-a.1'
'123~rc1' < '123-a1'
'123~rc1' < '123-a1.1'
'123~rc1' < '123-3'
'123~rc1' < '123-3.1'
'123~rc1' < '123^patch1'
'123~rc1' < '123^1'
'123~rc1' < '123.a-1'
'123~rc1' < '123.1-1'
'123~rc1' < '123a-1'
'123~rc1' < '124'
'123' < '123-a'
'123' < '123-a.1'
'123' < '123-a1'
'123' < '123-a1.1'
'123' < '123-3'
'123' < '123-3.1'
'123' < '123^patch1'
'123' < '123^1'
'123' < '123.a-1'
'123' < '123.1-1'
'123' < '123a-1'
'123' < '124'
'123-a' < '123-a.1'
'123-a' < '123-a1'
'123-a' < '123-a1.1'
'123-a' < '123-3'
'123-a' < '123-3.1'
'123-a' < '123^patch1'
'123-a' < '123^1'
'123-a' < '123.a-1'
'123-a' < '123.1-1'
'123-a' < '123a-1'
'123-a' < '124'
'123-a.1' < '123-a1'
'123-a.1' < '123-a1.1'
'123-a.1' < '123-3'
'123-a.1' < '123-3.1'
'123-a.1' < '123^patch1'
'123-a.1' < '123^1'
'123-a.1' < '123.a-1'
'123-a.1' < '123.1-1'
'123-a.1' < '123a-1'
'123-a.1' < '124'
'123-a1' < '123-a1.1'
'123-a1' < '123-3'
'123-a1' < '123-3.1'
'123-a1' < '123^patch1'
'123-a1' < '123^1'
'123-a1' < '123.a-1'
'123-a1' < '123.1-1'
'123-a1' < '123a-1'
'123-a1' < '124'
'123-a1.1' < '123-3'
'123-a1.1' < '123-3.1'
'123-a1.1' < '123^patch1'
'123-a1.1' < '123^1'
'123-a1.1' < '123.a-1'
'123-a1.1' < '123.1-1'
'123-a1.1' < '123a-1'
'123-a1.1' < '124'
'123-3' < '123-3.1'
'123-3' < '123^patch1'
'123-3' < '123^1'
'123-3' < '123.a-1'
'123-3' < '123.1-1'
'123-3' < '123a-1'
'123-3' < '124'
'123-3.1' < '123^patch1'
'123-3.1' < '123^1'
'123-3.1' < '123.a-1'
'123-3.1' < '123.1-1'
'123-3.1' < '123a-1'
'123-3.1' < '124'
'123^patch1' < '123^1'
'123^patch1' < '123.a-1'
'123^patch1' < '123.1-1'
'123^patch1' < '123a-1'
'123^patch1' < '124'
'123^1' < '123.a-1'
'123^1' < '123.1-1'
'123^1' < '123a-1'
'123^1' < '124'
'123.a-1' < '123.1-1'
'123.a-1' < '123a-1'
'123.a-1' < '124'
'123.1-1' < '123a-1'
'123.1-1' < '124'
'123a-1' < '124'
'123.45-67.88' < '123.45-67.89'
'123.45-67.89' < '123.45-67.89a'
'123.45-67.ab' < '123.45-67.89'
'123.45-67.9' < '123.45-67.89'
'123.45-67' < '123.45-67.89'
'123.45-66.89' < '123.45-67.89'
'123.45-9.99' < '123.45-67.89'
'123.42-99.99' < '123.45-67.89'
'123-99.99' < '123.45-67.89'
'123~rc1-99.99' < '123.45-67.89'
'123~rc1-99.99' < '123-45.67.89'
'123~rc1-99.99' < '123~rc2-67.89'
'123~rc1-99.99' < '123^aa2-67.89'
'123~rc1-99.99' < '123aa2-67.89'
'123-99.99' < '123.45-67.89'
'123-99.99' < '123^aa2-67.89'
'123-99.99' < '123aa2-67.89'
'123^45-67.89' < '123.45-67.89'
'123^aa1-99.99' < '123^aa2-67.89'
'123^aa2-67.89' < '123aa2-67.89'
'123.aa2-67.89' < '123aa2-67.89'
'123.aa2-67.89' < '123.ab2-67.89'
/* test_string_contains_word */
/* test_string_contains_word_strv */
/* test_string_extract_line */
/* test_string_truncate_lines */
/* test_memory_startswith_no_case */
/* test_memory_startswith */
/* test_strlen_ptr */
/* test_first_word */
/* test_empty_to_null */
/* test_split_pair */
Assertion '!isempty(sep)' failed at src/basic/string-util.c:1056, function split_pair(). Aborting.
Assertion '!isempty(sep)' failed at src/basic/string-util.c:1056, function split_pair(). Aborting.
Assertion '!isempty(sep)' failed at src/basic/string-util.c:1056, function split_pair(). Aborting.
Assertion 's' failed at src/basic/string-util.c:1055, function split_pair(). Aborting.
/* test_in_charset */
/* test_skip_leading_chars */
/* test_delete_trailing_slashes */
/* test_delete_trailing_chars */
/* test_delete_chars */
/* test_strrstr_no_case */
/* test_endswith_no_case */
/* test_endswith */
/* test_foreach_word_quoted */
/* test_foreach_word */
/* test_strcmp_ptr */
/* test_strjoin */
/* test_strjoina */
/* test_strshorten */
/* test_ascii_strlower */
/* test_string_has_cc */
/* test_strrep */
/* test_strextend_with_separator */
/* test_strextend */
/* test_strstrip */
/* test_streq_ptr */
/* test_cellescape */
/* test_ascii_strcasecmp_nn */
/* test_ascii_strcasecmp_n */
/* test_strdup_to */
/* test_strdup_to_full */
/* test_free_and_strndup */
test_free_and_strndup_one: "(null)", "abc", 0 (expect "", yes)
test_free_and_strndup_one: "", "abc", 0 (expect "", no)
test_free_and_strndup_one: "", "abc", 1 (expect "a", yes)
test_free_and_strndup_one: "a", "abc", 2 (expect "ab", yes)
test_free_and_strndup_one: "ab", "abc", 3 (expect "abc", yes)
test_free_and_strndup_one: "abc", "abc", 4 (expect "abc", no)
test_free_and_strndup_one: "abc", "abc", 5 (expect "abc", no)
test_free_and_strndup_one: "abc", "abc", 5 (expect "abc", no)
test_free_and_strndup_one: "abc", "abc", 4 (expect "abc", no)
test_free_and_strndup_one: "abc", "abc", 3 (expect "abc", no)
test_free_and_strndup_one: "abc", "abc", 2 (expect "ab", yes)
test_free_and_strndup_one: "ab", "abc", 1 (expect "a", yes)
test_free_and_strndup_one: "a", "abc", 0 (expect "", yes)
test_free_and_strndup_one: "", "", 0 (expect "", no)
test_free_and_strndup_one: "", "", 1 (expect "", no)
test_free_and_strndup_one: "", "", 2 (expect "", no)
test_free_and_strndup_one: "", "", 0 (expect "", no)
test_free_and_strndup_one: "", "", 1 (expect "", no)
test_free_and_strndup_one: "", "", 2 (expect "", no)
test_free_and_strndup_one: "", "", 2 (expect "", no)
test_free_and_strndup_one: "", "", 1 (expect "", no)
test_free_and_strndup_one: "", "", 0 (expect "", no)
test_free_and_strndup_one: "", "(null)", 0 (expect "(null)", yes)
test_free_and_strndup_one: "(null)", "foo", 3 (expect "foo", yes)
test_free_and_strndup_one: "foo", "foobar", 6 (expect "foobar", yes)
/* test_string_erase */
/* test_xsprintf */
Assertion 'xsprintf: buffer too small' failed at src/test/test-string-util.c:76, function test_xsprintf(). Aborting.
Assertion 'xsprintf: buffer too small' failed at src/test/test-string-util.c:77, function test_xsprintf(). Aborting.
Assertion 'xsprintf: buffer too small' failed at src/test/test-string-util.c:78, function test_xsprintf(). Aborting.
/* test_ellipsize_mem_tab */
/* test_ellipsize_mem_ansi_short */
/* test_string_is_safe */
/* test_str_common_prefix */
/* test_strrstr */
/* test_strlevenshtein */
/* test_strprepend */
/* test_strextendn */
/* test_version_is_valid */
/* test_strstrafter */
/* test_find_line_startswith */
/* test_make_cstring */
/* test_streq_skip_trailing_chars */
/* test_strnspn */
/* test_strspn_from_end */
/* test_string_replace_char */
/* test_strextendf */
<<<test a b c 'd' e '' '' hhh '' '' "a b c">>>
<test>
<a>
<b>
<c>
<d>
<e>
<>
<>
<hhh>
<>
<>
<a b c>
<<<test "xxx>>>
<test>
<<<test\>>>
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

<a id="on-753"></a>

## 753. test-strip-tab-ansi · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-strip-tab-ansi
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_strip_tab_ansi */
<        Foobar        bar        waldo        >
<Hello world!>
<something i am a fabulous link something-else>
<something i am a fabulous link something-else>
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

<a id="on-754"></a>

## 754. test-strv · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-strv
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_strv_find_closest */
/* test_strv_rebreak_lines */
/* test_strv_extend_many */
/* test_endswith_strv */
/* test_strv_find_first_field */
/* test_strv_copy_n */
/* test_strv_extend_join */
/* test_strv_fnmatch */
/* test_foreach_string */
/* test_strv_extend_n */
/* test_strv_skip */
/* test_strv_shell_escape */
/* test_strv_reverse */
/* test_strv_is_uniq */
/* test_strv_compare */
/* test_strv_push */
/* test_strv_push_with_size */
/* test_strv_push_prepend */
/* test_strv_insert */
/* test_strv_foreach_pair */
/* test_strv_foreach_backwards */
/* test_strv_foreach */
/* test_strv_extend_joined_with_size */
/* test_strv_extend_joined */
/* test_strv_extendf_with_size */
/* test_strv_extendf */
/* test_strv_extend */
/* test_strv_extend_with_size */
/* test_strv_extend_strv_consume */
/* test_strv_extend_strv */
/* test_strv_extend_strv_concat */
/* test_strv_extend_strv_biconcat */
/* test_strv_sort_uniq */
/* test_strv_sort */
/* test_strv_remove_strv */
/* test_strv_overlap */
/* test_strv_split_newlines_full */
/* test_strv_split_newlines */
/* test_strv_split_colon_pairs */
/* test_strv_split_and_extend_full */
/* test_strv_split_full */
/* test_strv_split_empty */
/* test_strv_split */
/* test_invalid_unquote */
/* test_invalid_unquote_one */
/* test_invalid_unquote_one */
/* test_invalid_unquote_one */
/* test_invalid_unquote_one */
/* test_invalid_unquote_one */
/* test_invalid_unquote_one */
/* test_invalid_unquote_one */
/* test_strv_unquote */
/* test_strv_unquote_one */
/* test_strv_unquote_one */
/* test_strv_unquote_one */
/* test_strv_unquote_one */
/* test_strv_unquote_one */
/* test_strv_unquote_one */
/* test_strv_unquote_one */
/* test_strv_unquote_one */
/* test_strv_unquote_one */
/* test_strv_unquote_one */
/* test_strv_unquote_one */
/* test_strv_unquote_one */
/* test_strv_unquote_one */
/* test_strv_join_full */
/* test_strv_join */
/* test_strv_find_startswith */
/* test_strv_find_prefix */
/* test_strv_find */
/* test_startswith_set */
/* test_strptr_in_set */
/* test_str_in_set */
/* test_strv_filter_prefix */
/* test_strv_equal_ignore_order */
foo=bar | waldo | zzz



x
x
x
x
x
x"
x'
a | --b=c "d e"
x\
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

<a id="on-755"></a>

## 755. test-strxcpyx · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-strxcpyx
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_sd_event_code_migration */
/* test_strscpyl */
/* test_strscpy */
/* test_strpcpyl */
/* test_strpcpyf */
/* test_strpcpy */
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

<a id="on-756"></a>

## 756. test-sysctl-util · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-sysctl-util
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_sysctl_read_int */
/* test_sysctl_read */
/* test_sysctl_normalize */
"a.b.c" → "a/b/c", expected "a/b/c"
"a/b/c" → "a/b/c", expected "a/b/c"
"a/b.c/d" → "a/b.c/d", expected "a/b.c/d"
"a.b/c.d" → "a/b.c/d", expected "a/b.c/d"
"net.ipv4.conf.enp3s0/200.forwarding" → "net/ipv4/conf/enp3s0.200/forwarding", expected "net/ipv4/conf/enp3s0.200/forwarding"
"net/ipv4/conf/enp3s0.200/forwarding" → "net/ipv4/conf/enp3s0.200/forwarding", expected "net/ipv4/conf/enp3s0.200/forwarding"
"a...b...c" → "a/b/c", expected "a/b/c"
"a///b///c" → "a/b/c", expected "a/b/c"
".a...b...c" → "a/b/c", expected "a/b/c"
"/a///b///c" → "a/b/c", expected "a/b/c"
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

<a id="on-757"></a>

## 757. test-sysupdate-util · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-sysupdate-util
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_component_name_valid */
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

<a id="on-758"></a>

## 758. test-sysusers.sh · PASS

```sh
sh /usr/lib/systemd/tests/unit-tests/test-sysusers.sh
```

<details>
<summary>Command output · exit 0</summary>

```text
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-00-basic.input
Creating group 'root' with GID 0.
Creating group 'nobody' with GID 65534.
Creating group 'adm' with GID 999.
Creating group 'wheel' with GID 998.
Creating group 'utmp' with GID 997.
Creating group 'audio' with GID 996.
Creating group 'cdrom' with GID 995.
Creating group 'dialout' with GID 994.
Creating group 'disk' with GID 993.
Creating group 'input' with GID 992.
Creating group 'kmem' with GID 991.
Creating group 'kvm' with GID 990.
Creating group 'lp' with GID 989.
Creating group 'render' with GID 988.
Creating group 'sgx' with GID 987.
Creating group 'tape' with GID 986.
Creating group 'tty' with GID 5.
Creating group 'video' with GID 985.
Creating group 'users' with GID 984.
Creating user 'root' (Super User) with UID 0 and GID 0.
Creating user 'nobody' (Kernel Overflow User) with UID 65534 and GID 65534.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-1.input
Creating group 'g1' with GID 111.
Creating group 'u1' with GID 222.
Creating user 'u1' (n/a) with UID 222 and GID 222.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-2.input
Creating group 'u1' with GID 999.
Creating user 'u1' (some gecos) with UID 999 and GID 999.
Creating group 'u2' with GID 777.
Creating user 'u2' (some gecos) with UID 777 and GID 777.
Creating group 'u3' with GID 778.
Creating user 'u3' (n/a) with UID 778 and GID 778.
Creating group 'u4' with GID 779.
Creating user 'u4' (n/a) with UID 779 and GID 779.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-3.input
Creating group 'hoge' with GID 300.
Creating group 'baz' with GID 302.
Creating group 'foo' with GID 301.
Creating user 'foo' (n/a) with UID 301 and GID 301.
Creating user 'aaa' (n/a) with UID 303 and GID 302.
Creating user 'bbb' (n/a) with UID 304 and GID 302.
Creating group 'ccc' with GID 305.
Creating user 'ccc' (n/a) with UID 305 and GID 305.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-4.input
Creating group 'xxx' with GID 310.
Creating user 'yyy' (n/a) with UID 311 and GID 310.
Creating user 'xxx' (n/a) with UID 312 and GID 310.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-5.input
Creating group 'adm' with GID 4.
Creating group 'tty' with GID 5.
Creating group 'disk' with GID 6.
Creating group 'man' with GID 12.
Creating group 'kmem' with GID 15.
Creating group 'dialout' with GID 20.
Creating group 'fax' with GID 21.
Creating group 'voice' with GID 22.
Creating group 'cdrom' with GID 24.
Creating group 'floppy' with GID 25.
Creating group 'tape' with GID 26.
Creating group 'sudo' with GID 27.
Creating group 'audio' with GID 29.
Creating group 'dip' with GID 30.
Creating group 'operator' with GID 37.
Creating group 'src' with GID 40.
Creating group 'shadow' with GID 42.
Creating group 'utmp' with GID 43.
Creating group 'video' with GID 44.
Creating group 'sasl' with GID 45.
Creating group 'plugdev' with GID 46.
Creating group 'staff' with GID 50.
Creating group 'games' with GID 60.
Creating group 'users' with GID 100.
Creating group 'nogroup' with GID 65534.
Creating group 'root' with GID 0.
Creating user 'root' (n/a) with UID 0 and GID 0.
Creating group 'daemon' with GID 1.
Creating user 'daemon' (n/a) with UID 1 and GID 1.
Creating group 'bin' with GID 2.
Creating user 'bin' (n/a) with UID 2 and GID 2.
Creating group 'sys' with GID 3.
Creating user 'sys' (n/a) with UID 3 and GID 3.
Creating user 'sync' (n/a) with UID 4 and GID 65534.
Creating user 'games' (n/a) with UID 5 and GID 60.
Creating user 'man' (n/a) with UID 6 and GID 12.
Creating group 'lp' with GID 7.
Creating user 'lp' (n/a) with UID 7 and GID 7.
Creating group 'mail' with GID 8.
Creating user 'mail' (n/a) with UID 8 and GID 8.
Creating group 'news' with GID 9.
Creating user 'news' (n/a) with UID 9 and GID 9.
Creating group 'uucp' with GID 10.
Creating user 'uucp' (n/a) with UID 10 and GID 10.
Creating group 'proxy' with GID 13.
Creating user 'proxy' (n/a) with UID 13 and GID 13.
Creating group 'www-data' with GID 33.
Creating user 'www-data' (n/a) with UID 33 and GID 33.
Creating group 'backup' with GID 34.
Creating user 'backup' (n/a) with UID 34 and GID 34.
Creating group 'list' with GID 38.
Creating user 'list' (n/a) with UID 38 and GID 38.
Creating group 'irc' with GID 39.
Creating user 'irc' (n/a) with UID 39 and GID 39.
Creating group 'gnats' with GID 41.
Creating user 'gnats' (n/a) with UID 41 and GID 41.
Creating user 'nobody' (n/a) with UID 65534 and GID 65534.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-6.input
Creating group 'g1' with GID 111.
Creating group 'u1' with GID 999.
Suggested user ID 111 for u1 already used.
Creating user 'u1' (n/a) with UID 999 and GID 999.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-7.input
Creating group 'sys' with GID 3.
Creating group 'mem' with GID 8.
Creating group 'ftp' with GID 11.
Creating group 'mail' with GID 12.
Creating group 'log' with GID 19.
Creating group 'smmsp' with GID 25.
Creating group 'proc' with GID 26.
Creating group 'games' with GID 50.
Creating group 'lock' with GID 54.
Creating group 'network' with GID 90.
Creating group 'floppy' with GID 94.
Creating group 'scanner' with GID 96.
Creating group 'power' with GID 98.
Creating group 'bin' with GID 1.
Creating user 'bin' (n/a) with UID 1 and GID 1.
Creating group 'daemon' with GID 2.
Creating user 'daemon' (n/a) with UID 2 and GID 2.
Creating user 'mail' (n/a) with UID 8 and GID 12.
Creating user 'ftp' (n/a) with UID 14 and GID 11.
Creating group 'http' with GID 33.
Creating user 'http' (n/a) with UID 33 and GID 33.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-8.input
Creating group 'groupname' with GID 300.
Creating user 'username' (n/a) with UID 999 and GID 300.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-9.input
Creating group 'user1' with GID 300.
Creating user 'user1' (n/a) with UID 300 and GID 300.
Creating user 'user2' (n/a) with UID 999 and GID 300.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-10.input
Creating group 'u1' with GID 300.
Creating user 'u1' (n/a) with UID 300 and GID 300.
Creating group 'u2' with GID 999.
Creating user 'u2' (n/a) with UID 999 and GID 999.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-11.input
Creating group 'g1' with GID 111.
Creating group 'u1' with GID 222.
Creating user 'u1' (n/a) with UID 222 and GID 222.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-12.input
Creating group 'systemd-coredump' with GID 1.
Creating user 'systemd-coredump' (systemd Core Dumper) with UID 1 and GID 1.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-13.input
Creating group 'hoge' with GID 300.
Creating group 'baz' with GID 302.
Creating group 'yyy' with GID 999.
Creating group 'foo' with GID 301.
Creating user 'foo' (n/a) with UID 301 and GID 301.
Creating user 'aaa' (n/a) with UID 303 and GID 302.
Creating user 'bbb' (n/a) with UID 304 and GID 302.
Creating group 'ccc' with GID 305.
Creating user 'ccc' (n/a) with UID 305 and GID 305.
Creating user 'zzz' (n/a) with UID 306 and GID 999.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-14.input
Creating user 'aaa' (n/a) with UID 999 and GID 987.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-15.input
Creating group 'root' with GID 0.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-16.input
Creating group 'foo' with GID 999.
Creating user 'foo' (n/a) with UID 999 and GID 999.
Creating user 'bar' (n/a) with UID 300 and GID 999.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-17.input
Creating group 'testgroup' with GID 333.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-18.input
Creating group 'testuser' with GID 444.
Creating user 'testuser' (Test User) with UID 444 and GID 444.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-00-basic.input on stdin
Creating group 'root' with GID 0.
Creating group 'nobody' with GID 65534.
Creating group 'adm' with GID 999.
Creating group 'wheel' with GID 998.
Creating group 'utmp' with GID 997.
Creating group 'audio' with GID 996.
Creating group 'cdrom' with GID 995.
Creating group 'dialout' with GID 994.
Creating group 'disk' with GID 993.
Creating group 'input' with GID 992.
Creating group 'kmem' with GID 991.
Creating group 'kvm' with GID 990.
Creating group 'lp' with GID 989.
Creating group 'render' with GID 988.
Creating group 'sgx' with GID 987.
Creating group 'tape' with GID 986.
Creating group 'tty' with GID 5.
Creating group 'video' with GID 985.
Creating group 'users' with GID 984.
Creating user 'root' (Super User) with UID 0 and GID 0.
Creating user 'nobody' (Kernel Overflow User) with UID 65534 and GID 65534.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-1.input on stdin
Creating group 'g1' with GID 111.
Creating group 'u1' with GID 222.
Creating user 'u1' (n/a) with UID 222 and GID 222.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-2.input on stdin
Creating group 'u1' with GID 999.
Creating user 'u1' (some gecos) with UID 999 and GID 999.
Creating group 'u2' with GID 777.
Creating user 'u2' (some gecos) with UID 777 and GID 777.
Creating group 'u3' with GID 778.
Creating user 'u3' (n/a) with UID 778 and GID 778.
Creating group 'u4' with GID 779.
Creating user 'u4' (n/a) with UID 779 and GID 779.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-3.input on stdin
Creating group 'hoge' with GID 300.
Creating group 'baz' with GID 302.
Creating group 'foo' with GID 301.
Creating user 'foo' (n/a) with UID 301 and GID 301.
Creating user 'aaa' (n/a) with UID 303 and GID 302.
Creating user 'bbb' (n/a) with UID 304 and GID 302.
Creating group 'ccc' with GID 305.
Creating user 'ccc' (n/a) with UID 305 and GID 305.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-4.input on stdin
Creating group 'xxx' with GID 310.
Creating user 'yyy' (n/a) with UID 311 and GID 310.
Creating user 'xxx' (n/a) with UID 312 and GID 310.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-5.input on stdin
Creating group 'adm' with GID 4.
Creating group 'tty' with GID 5.
Creating group 'disk' with GID 6.
Creating group 'man' with GID 12.
Creating group 'kmem' with GID 15.
Creating group 'dialout' with GID 20.
Creating group 'fax' with GID 21.
Creating group 'voice' with GID 22.
Creating group 'cdrom' with GID 24.
Creating group 'floppy' with GID 25.
Creating group 'tape' with GID 26.
Creating group 'sudo' with GID 27.
Creating group 'audio' with GID 29.
Creating group 'dip' with GID 30.
Creating group 'operator' with GID 37.
Creating group 'src' with GID 40.
Creating group 'shadow' with GID 42.
Creating group 'utmp' with GID 43.
Creating group 'video' with GID 44.
Creating group 'sasl' with GID 45.
Creating group 'plugdev' with GID 46.
Creating group 'staff' with GID 50.
Creating group 'games' with GID 60.
Creating group 'users' with GID 100.
Creating group 'nogroup' with GID 65534.
Creating group 'root' with GID 0.
Creating user 'root' (n/a) with UID 0 and GID 0.
Creating group 'daemon' with GID 1.
Creating user 'daemon' (n/a) with UID 1 and GID 1.
Creating group 'bin' with GID 2.
Creating user 'bin' (n/a) with UID 2 and GID 2.
Creating group 'sys' with GID 3.
Creating user 'sys' (n/a) with UID 3 and GID 3.
Creating user 'sync' (n/a) with UID 4 and GID 65534.
Creating user 'games' (n/a) with UID 5 and GID 60.
Creating user 'man' (n/a) with UID 6 and GID 12.
Creating group 'lp' with GID 7.
Creating user 'lp' (n/a) with UID 7 and GID 7.
Creating group 'mail' with GID 8.
Creating user 'mail' (n/a) with UID 8 and GID 8.
Creating group 'news' with GID 9.
Creating user 'news' (n/a) with UID 9 and GID 9.
Creating group 'uucp' with GID 10.
Creating user 'uucp' (n/a) with UID 10 and GID 10.
Creating group 'proxy' with GID 13.
Creating user 'proxy' (n/a) with UID 13 and GID 13.
Creating group 'www-data' with GID 33.
Creating user 'www-data' (n/a) with UID 33 and GID 33.
Creating group 'backup' with GID 34.
Creating user 'backup' (n/a) with UID 34 and GID 34.
Creating group 'list' with GID 38.
Creating user 'list' (n/a) with UID 38 and GID 38.
Creating group 'irc' with GID 39.
Creating user 'irc' (n/a) with UID 39 and GID 39.
Creating group 'gnats' with GID 41.
Creating user 'gnats' (n/a) with UID 41 and GID 41.
Creating user 'nobody' (n/a) with UID 65534 and GID 65534.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-6.input on stdin
Creating group 'g1' with GID 111.
Creating group 'u1' with GID 999.
Suggested user ID 111 for u1 already used.
Creating user 'u1' (n/a) with UID 999 and GID 999.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-7.input on stdin
Creating group 'sys' with GID 3.
Creating group 'mem' with GID 8.
Creating group 'ftp' with GID 11.
Creating group 'mail' with GID 12.
Creating group 'log' with GID 19.
Creating group 'smmsp' with GID 25.
Creating group 'proc' with GID 26.
Creating group 'games' with GID 50.
Creating group 'lock' with GID 54.
Creating group 'network' with GID 90.
Creating group 'floppy' with GID 94.
Creating group 'scanner' with GID 96.
Creating group 'power' with GID 98.
Creating group 'bin' with GID 1.
Creating user 'bin' (n/a) with UID 1 and GID 1.
Creating group 'daemon' with GID 2.
Creating user 'daemon' (n/a) with UID 2 and GID 2.
Creating user 'mail' (n/a) with UID 8 and GID 12.
Creating user 'ftp' (n/a) with UID 14 and GID 11.
Creating group 'http' with GID 33.
Creating user 'http' (n/a) with UID 33 and GID 33.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-8.input on stdin
Creating group 'groupname' with GID 300.
Creating user 'username' (n/a) with UID 999 and GID 300.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-9.input on stdin
Creating group 'user1' with GID 300.
Creating user 'user1' (n/a) with UID 300 and GID 300.
Creating user 'user2' (n/a) with UID 999 and GID 300.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-10.input on stdin
Creating group 'u1' with GID 300.
Creating user 'u1' (n/a) with UID 300 and GID 300.
Creating group 'u2' with GID 999.
Creating user 'u2' (n/a) with UID 999 and GID 999.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-11.input on stdin
Creating group 'g1' with GID 111.
Creating group 'u1' with GID 222.
Creating user 'u1' (n/a) with UID 222 and GID 222.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-12.input on stdin
Creating group 'systemd-coredump' with GID 1.
Creating user 'systemd-coredump' (systemd Core Dumper) with UID 1 and GID 1.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-13.input on stdin
Creating group 'hoge' with GID 300.
Creating group 'baz' with GID 302.
Creating group 'yyy' with GID 999.
Creating group 'foo' with GID 301.
Creating user 'foo' (n/a) with UID 301 and GID 301.
Creating user 'aaa' (n/a) with UID 303 and GID 302.
Creating user 'bbb' (n/a) with UID 304 and GID 302.
Creating group 'ccc' with GID 305.
Creating user 'ccc' (n/a) with UID 305 and GID 305.
Creating user 'zzz' (n/a) with UID 306 and GID 999.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-14.input on stdin
Creating user 'aaa' (n/a) with UID 999 and GID 987.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-15.input on stdin
Creating group 'root' with GID 0.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-16.input on stdin
Creating group 'foo' with GID 999.
Creating user 'foo' (n/a) with UID 999 and GID 999.
Creating user 'bar' (n/a) with UID 300 and GID 999.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-17.input on stdin
Creating group 'testgroup' with GID 333.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-18.input on stdin
Creating group 'testuser' with GID 444.
Creating user 'testuser' (Test User) with UID 444 and GID 444.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-00-basic.input on stdin with --replace
Creating group 'root' with GID 0.
Creating group 'nobody' with GID 65534.
Creating group 'adm' with GID 999.
Creating group 'wheel' with GID 998.
Creating group 'utmp' with GID 997.
Creating group 'audio' with GID 996.
Creating group 'cdrom' with GID 995.
Creating group 'dialout' with GID 994.
Creating group 'disk' with GID 993.
Creating group 'input' with GID 992.
Creating group 'kmem' with GID 991.
Creating group 'kvm' with GID 990.
Creating group 'lp' with GID 989.
Creating group 'render' with GID 988.
Creating group 'sgx' with GID 987.
Creating group 'tape' with GID 986.
Creating group 'tty' with GID 5.
Creating group 'video' with GID 985.
Creating group 'users' with GID 984.
Creating user 'root' (Super User) with UID 0 and GID 0.
Creating user 'nobody' (Kernel Overflow User) with UID 65534 and GID 65534.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-1.input on stdin with --replace
Creating group 'g1' with GID 111.
Creating group 'u1' with GID 222.
Creating user 'u1' (n/a) with UID 222 and GID 222.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-2.input on stdin with --replace
Creating group 'u1' with GID 999.
Creating user 'u1' (some gecos) with UID 999 and GID 999.
Creating group 'u2' with GID 777.
Creating user 'u2' (some gecos) with UID 777 and GID 777.
Creating group 'u3' with GID 778.
Creating user 'u3' (n/a) with UID 778 and GID 778.
Creating group 'u4' with GID 779.
Creating user 'u4' (n/a) with UID 779 and GID 779.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-3.input on stdin with --replace
Creating group 'hoge' with GID 300.
Creating group 'baz' with GID 302.
Creating group 'foo' with GID 301.
Creating user 'foo' (n/a) with UID 301 and GID 301.
Creating user 'aaa' (n/a) with UID 303 and GID 302.
Creating user 'bbb' (n/a) with UID 304 and GID 302.
Creating group 'ccc' with GID 305.
Creating user 'ccc' (n/a) with UID 305 and GID 305.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-4.input on stdin with --replace
Creating group 'xxx' with GID 310.
Creating user 'yyy' (n/a) with UID 311 and GID 310.
Creating user 'xxx' (n/a) with UID 312 and GID 310.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-5.input on stdin with --replace
Creating group 'adm' with GID 4.
Creating group 'tty' with GID 5.
Creating group 'disk' with GID 6.
Creating group 'man' with GID 12.
Creating group 'kmem' with GID 15.
Creating group 'dialout' with GID 20.
Creating group 'fax' with GID 21.
Creating group 'voice' with GID 22.
Creating group 'cdrom' with GID 24.
Creating group 'floppy' with GID 25.
Creating group 'tape' with GID 26.
Creating group 'sudo' with GID 27.
Creating group 'audio' with GID 29.
Creating group 'dip' with GID 30.
Creating group 'operator' with GID 37.
Creating group 'src' with GID 40.
Creating group 'shadow' with GID 42.
Creating group 'utmp' with GID 43.
Creating group 'video' with GID 44.
Creating group 'sasl' with GID 45.
Creating group 'plugdev' with GID 46.
Creating group 'staff' with GID 50.
Creating group 'games' with GID 60.
Creating group 'users' with GID 100.
Creating group 'nogroup' with GID 65534.
Creating group 'root' with GID 0.
Creating user 'root' (n/a) with UID 0 and GID 0.
Creating group 'daemon' with GID 1.
Creating user 'daemon' (n/a) with UID 1 and GID 1.
Creating group 'bin' with GID 2.
Creating user 'bin' (n/a) with UID 2 and GID 2.
Creating group 'sys' with GID 3.
Creating user 'sys' (n/a) with UID 3 and GID 3.
Creating user 'sync' (n/a) with UID 4 and GID 65534.
Creating user 'games' (n/a) with UID 5 and GID 60.
Creating user 'man' (n/a) with UID 6 and GID 12.
Creating group 'lp' with GID 7.
Creating user 'lp' (n/a) with UID 7 and GID 7.
Creating group 'mail' with GID 8.
Creating user 'mail' (n/a) with UID 8 and GID 8.
Creating group 'news' with GID 9.
Creating user 'news' (n/a) with UID 9 and GID 9.
Creating group 'uucp' with GID 10.
Creating user 'uucp' (n/a) with UID 10 and GID 10.
Creating group 'proxy' with GID 13.
Creating user 'proxy' (n/a) with UID 13 and GID 13.
Creating group 'www-data' with GID 33.
Creating user 'www-data' (n/a) with UID 33 and GID 33.
Creating group 'backup' with GID 34.
Creating user 'backup' (n/a) with UID 34 and GID 34.
Creating group 'list' with GID 38.
Creating user 'list' (n/a) with UID 38 and GID 38.
Creating group 'irc' with GID 39.
Creating user 'irc' (n/a) with UID 39 and GID 39.
Creating group 'gnats' with GID 41.
Creating user 'gnats' (n/a) with UID 41 and GID 41.
Creating user 'nobody' (n/a) with UID 65534 and GID 65534.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-6.input on stdin with --replace
Creating group 'g1' with GID 111.
Creating group 'u1' with GID 999.
Suggested user ID 111 for u1 already used.
Creating user 'u1' (n/a) with UID 999 and GID 999.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-7.input on stdin with --replace
Creating group 'sys' with GID 3.
Creating group 'mem' with GID 8.
Creating group 'ftp' with GID 11.
Creating group 'mail' with GID 12.
Creating group 'log' with GID 19.
Creating group 'smmsp' with GID 25.
Creating group 'proc' with GID 26.
Creating group 'games' with GID 50.
Creating group 'lock' with GID 54.
Creating group 'network' with GID 90.
Creating group 'floppy' with GID 94.
Creating group 'scanner' with GID 96.
Creating group 'power' with GID 98.
Creating group 'bin' with GID 1.
Creating user 'bin' (n/a) with UID 1 and GID 1.
Creating group 'daemon' with GID 2.
Creating user 'daemon' (n/a) with UID 2 and GID 2.
Creating user 'mail' (n/a) with UID 8 and GID 12.
Creating user 'ftp' (n/a) with UID 14 and GID 11.
Creating group 'http' with GID 33.
Creating user 'http' (n/a) with UID 33 and GID 33.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-8.input on stdin with --replace
Creating group 'groupname' with GID 300.
Creating user 'username' (n/a) with UID 999 and GID 300.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-9.input on stdin with --replace
Creating group 'user1' with GID 300.
Creating user 'user1' (n/a) with UID 300 and GID 300.
Creating user 'user2' (n/a) with UID 999 and GID 300.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-10.input on stdin with --replace
Creating group 'u1' with GID 300.
Creating user 'u1' (n/a) with UID 300 and GID 300.
Creating group 'u2' with GID 999.
Creating user 'u2' (n/a) with UID 999 and GID 999.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-11.input on stdin with --replace
Creating group 'g1' with GID 111.
Creating group 'u1' with GID 222.
Creating user 'u1' (n/a) with UID 222 and GID 222.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-12.input on stdin with --replace
Creating group 'systemd-coredump' with GID 1.
Creating user 'systemd-coredump' (systemd Core Dumper) with UID 1 and GID 1.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-13.input on stdin with --replace
Creating group 'hoge' with GID 300.
Creating group 'baz' with GID 302.
Creating group 'yyy' with GID 999.
Creating group 'foo' with GID 301.
Creating user 'foo' (n/a) with UID 301 and GID 301.
Creating user 'aaa' (n/a) with UID 303 and GID 302.
Creating user 'bbb' (n/a) with UID 304 and GID 302.
Creating group 'ccc' with GID 305.
Creating user 'ccc' (n/a) with UID 305 and GID 305.
Creating user 'zzz' (n/a) with UID 306 and GID 999.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-14.input on stdin with --replace
Creating user 'aaa' (n/a) with UID 999 and GID 987.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-15.input on stdin with --replace
Creating group 'root' with GID 0.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-16.input on stdin with --replace
Creating group 'foo' with GID 999.
Creating user 'foo' (n/a) with UID 999 and GID 999.
Creating user 'bar' (n/a) with UID 300 and GID 999.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-17.input on stdin with --replace
Creating group 'testgroup' with GID 333.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-18.input on stdin with --replace
Creating group 'testuser' with GID 444.
Creating user 'testuser' (Test User) with UID 444 and GID 444.
*** Testing --inline
Creating group 'g1' with GID 111.
Creating group 'u1' with GID 222.
Creating user 'u1' (n/a) with UID 222 and GID 222.
*** Testing --inline with --replace
Creating group 'g1' with GID 111.
Creating group 'u1' with GID 222.
Creating user 'u1' (n/a) with UID 222 and GID 222.
*** Testing --inline with no /etc
Creating group 'g1' with GID 111.
Creating group 'u1' with GID 222.
Creating user 'u1' (n/a) with UID 222 and GID 222.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-00-basic.input (with login.defs)
Creating group 'root' with GID 0.
Creating group 'nobody' with GID 65534.
Creating group 'adm' with GID 999.
Creating group 'wheel' with GID 998.
Creating group 'utmp' with GID 997.
Creating group 'audio' with GID 996.
Creating group 'cdrom' with GID 995.
Creating group 'dialout' with GID 994.
Creating group 'disk' with GID 993.
Creating group 'input' with GID 992.
Creating group 'kmem' with GID 991.
Creating group 'kvm' with GID 990.
Creating group 'lp' with GID 989.
Creating group 'render' with GID 988.
Creating group 'sgx' with GID 987.
Creating group 'tape' with GID 986.
Creating group 'tty' with GID 5.
Creating group 'video' with GID 985.
Creating group 'users' with GID 984.
Creating user 'root' (Super User) with UID 0 and GID 0.
Creating user 'nobody' (Kernel Overflow User) with UID 65534 and GID 65534.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-1.input (with login.defs)
Creating group 'g1' with GID 111.
Creating group 'u1' with GID 222.
Creating user 'u1' (n/a) with UID 222 and GID 222.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-2.input (with login.defs)
Creating group 'u1' with GID 999.
Creating user 'u1' (some gecos) with UID 999 and GID 999.
Creating group 'u2' with GID 777.
Creating user 'u2' (some gecos) with UID 777 and GID 777.
Creating group 'u3' with GID 778.
Creating user 'u3' (n/a) with UID 778 and GID 778.
Creating group 'u4' with GID 779.
Creating user 'u4' (n/a) with UID 779 and GID 779.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-3.input (with login.defs)
Creating group 'hoge' with GID 300.
Creating group 'baz' with GID 302.
Creating group 'foo' with GID 301.
Creating user 'foo' (n/a) with UID 301 and GID 301.
Creating user 'aaa' (n/a) with UID 303 and GID 302.
Creating user 'bbb' (n/a) with UID 304 and GID 302.
Creating group 'ccc' with GID 305.
Creating user 'ccc' (n/a) with UID 305 and GID 305.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-4.input (with login.defs)
Creating group 'xxx' with GID 310.
Creating user 'yyy' (n/a) with UID 311 and GID 310.
Creating user 'xxx' (n/a) with UID 312 and GID 310.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-5.input (with login.defs)
Creating group 'adm' with GID 4.
Creating group 'tty' with GID 5.
Creating group 'disk' with GID 6.
Creating group 'man' with GID 12.
Creating group 'kmem' with GID 15.
Creating group 'dialout' with GID 20.
Creating group 'fax' with GID 21.
Creating group 'voice' with GID 22.
Creating group 'cdrom' with GID 24.
Creating group 'floppy' with GID 25.
Creating group 'tape' with GID 26.
Creating group 'sudo' with GID 27.
Creating group 'audio' with GID 29.
Creating group 'dip' with GID 30.
Creating group 'operator' with GID 37.
Creating group 'src' with GID 40.
Creating group 'shadow' with GID 42.
Creating group 'utmp' with GID 43.
Creating group 'video' with GID 44.
Creating group 'sasl' with GID 45.
Creating group 'plugdev' with GID 46.
Creating group 'staff' with GID 50.
Creating group 'games' with GID 60.
Creating group 'users' with GID 100.
Creating group 'nogroup' with GID 65534.
Creating group 'root' with GID 0.
Creating user 'root' (n/a) with UID 0 and GID 0.
Creating group 'daemon' with GID 1.
Creating user 'daemon' (n/a) with UID 1 and GID 1.
Creating group 'bin' with GID 2.
Creating user 'bin' (n/a) with UID 2 and GID 2.
Creating group 'sys' with GID 3.
Creating user 'sys' (n/a) with UID 3 and GID 3.
Creating user 'sync' (n/a) with UID 4 and GID 65534.
Creating user 'games' (n/a) with UID 5 and GID 60.
Creating user 'man' (n/a) with UID 6 and GID 12.
Creating group 'lp' with GID 7.
Creating user 'lp' (n/a) with UID 7 and GID 7.
Creating group 'mail' with GID 8.
Creating user 'mail' (n/a) with UID 8 and GID 8.
Creating group 'news' with GID 9.
Creating user 'news' (n/a) with UID 9 and GID 9.
Creating group 'uucp' with GID 10.
Creating user 'uucp' (n/a) with UID 10 and GID 10.
Creating group 'proxy' with GID 13.
Creating user 'proxy' (n/a) with UID 13 and GID 13.
Creating group 'www-data' with GID 33.
Creating user 'www-data' (n/a) with UID 33 and GID 33.
Creating group 'backup' with GID 34.
Creating user 'backup' (n/a) with UID 34 and GID 34.
Creating group 'list' with GID 38.
Creating user 'list' (n/a) with UID 38 and GID 38.
Creating group 'irc' with GID 39.
Creating user 'irc' (n/a) with UID 39 and GID 39.
Creating group 'gnats' with GID 41.
Creating user 'gnats' (n/a) with UID 41 and GID 41.
Creating user 'nobody' (n/a) with UID 65534 and GID 65534.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-6.input (with login.defs)
Creating group 'g1' with GID 111.
Creating group 'u1' with GID 999.
Suggested user ID 111 for u1 already used.
Creating user 'u1' (n/a) with UID 999 and GID 999.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-7.input (with login.defs)
Creating group 'sys' with GID 3.
Creating group 'mem' with GID 8.
Creating group 'ftp' with GID 11.
Creating group 'mail' with GID 12.
Creating group 'log' with GID 19.
Creating group 'smmsp' with GID 25.
Creating group 'proc' with GID 26.
Creating group 'games' with GID 50.
Creating group 'lock' with GID 54.
Creating group 'network' with GID 90.
Creating group 'floppy' with GID 94.
Creating group 'scanner' with GID 96.
Creating group 'power' with GID 98.
Creating group 'bin' with GID 1.
Creating user 'bin' (n/a) with UID 1 and GID 1.
Creating group 'daemon' with GID 2.
Creating user 'daemon' (n/a) with UID 2 and GID 2.
Creating user 'mail' (n/a) with UID 8 and GID 12.
Creating user 'ftp' (n/a) with UID 14 and GID 11.
Creating group 'http' with GID 33.
Creating user 'http' (n/a) with UID 33 and GID 33.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-8.input (with login.defs)
Creating group 'groupname' with GID 300.
Creating user 'username' (n/a) with UID 999 and GID 300.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-9.input (with login.defs)
Creating group 'user1' with GID 300.
Creating user 'user1' (n/a) with UID 300 and GID 300.
Creating user 'user2' (n/a) with UID 999 and GID 300.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-10.input (with login.defs)
Creating group 'u1' with GID 300.
Creating user 'u1' (n/a) with UID 300 and GID 300.
Creating group 'u2' with GID 999.
Creating user 'u2' (n/a) with UID 999 and GID 999.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-11.input (with login.defs)
Creating group 'g1' with GID 111.
Creating group 'u1' with GID 222.
Creating user 'u1' (n/a) with UID 222 and GID 222.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-12.input (with login.defs)
Creating group 'systemd-coredump' with GID 1.
Creating user 'systemd-coredump' (systemd Core Dumper) with UID 1 and GID 1.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-13.input (with login.defs)
Creating group 'hoge' with GID 300.
Creating group 'baz' with GID 302.
Creating group 'yyy' with GID 999.
Creating group 'foo' with GID 301.
Creating user 'foo' (n/a) with UID 301 and GID 301.
Creating user 'aaa' (n/a) with UID 303 and GID 302.
Creating user 'bbb' (n/a) with UID 304 and GID 302.
Creating group 'ccc' with GID 305.
Creating user 'ccc' (n/a) with UID 305 and GID 305.
Creating user 'zzz' (n/a) with UID 306 and GID 999.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-14.input (with login.defs)
Creating user 'aaa' (n/a) with UID 999 and GID 987.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-15.input (with login.defs)
Creating group 'root' with GID 0.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-16.input (with login.defs)
Creating group 'foo' with GID 999.
Creating user 'foo' (n/a) with UID 999 and GID 999.
Creating user 'bar' (n/a) with UID 300 and GID 999.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-17.input (with login.defs)
Creating group 'testgroup' with GID 333.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-18.input (with login.defs)
Creating group 'testuser' with GID 444.
Creating user 'testuser' (Test User) with UID 444 and GID 444.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-00-basic.input (with login.defs symlinked)
Creating group 'root' with GID 0.
Creating group 'nobody' with GID 65534.
Creating group 'adm' with GID 999.
Creating group 'wheel' with GID 998.
Creating group 'utmp' with GID 997.
Creating group 'audio' with GID 996.
Creating group 'cdrom' with GID 995.
Creating group 'dialout' with GID 994.
Creating group 'disk' with GID 993.
Creating group 'input' with GID 992.
Creating group 'kmem' with GID 991.
Creating group 'kvm' with GID 990.
Creating group 'lp' with GID 989.
Creating group 'render' with GID 988.
Creating group 'sgx' with GID 987.
Creating group 'tape' with GID 986.
Creating group 'tty' with GID 5.
Creating group 'video' with GID 985.
Creating group 'users' with GID 984.
Creating user 'root' (Super User) with UID 0 and GID 0.
Creating user 'nobody' (Kernel Overflow User) with UID 65534 and GID 65534.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-1.input (with login.defs symlinked)
Creating group 'g1' with GID 111.
Creating group 'u1' with GID 222.
Creating user 'u1' (n/a) with UID 222 and GID 222.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-2.input (with login.defs symlinked)
Creating group 'u1' with GID 999.
Creating user 'u1' (some gecos) with UID 999 and GID 999.
Creating group 'u2' with GID 777.
Creating user 'u2' (some gecos) with UID 777 and GID 777.
Creating group 'u3' with GID 778.
Creating user 'u3' (n/a) with UID 778 and GID 778.
Creating group 'u4' with GID 779.
Creating user 'u4' (n/a) with UID 779 and GID 779.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-3.input (with login.defs symlinked)
Creating group 'hoge' with GID 300.
Creating group 'baz' with GID 302.
Creating group 'foo' with GID 301.
Creating user 'foo' (n/a) with UID 301 and GID 301.
Creating user 'aaa' (n/a) with UID 303 and GID 302.
Creating user 'bbb' (n/a) with UID 304 and GID 302.
Creating group 'ccc' with GID 305.
Creating user 'ccc' (n/a) with UID 305 and GID 305.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-4.input (with login.defs symlinked)
Creating group 'xxx' with GID 310.
Creating user 'yyy' (n/a) with UID 311 and GID 310.
Creating user 'xxx' (n/a) with UID 312 and GID 310.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-5.input (with login.defs symlinked)
Creating group 'adm' with GID 4.
Creating group 'tty' with GID 5.
Creating group 'disk' with GID 6.
Creating group 'man' with GID 12.
Creating group 'kmem' with GID 15.
Creating group 'dialout' with GID 20.
Creating group 'fax' with GID 21.
Creating group 'voice' with GID 22.
Creating group 'cdrom' with GID 24.
Creating group 'floppy' with GID 25.
Creating group 'tape' with GID 26.
Creating group 'sudo' with GID 27.
Creating group 'audio' with GID 29.
Creating group 'dip' with GID 30.
Creating group 'operator' with GID 37.
Creating group 'src' with GID 40.
Creating group 'shadow' with GID 42.
Creating group 'utmp' with GID 43.
Creating group 'video' with GID 44.
Creating group 'sasl' with GID 45.
Creating group 'plugdev' with GID 46.
Creating group 'staff' with GID 50.
Creating group 'games' with GID 60.
Creating group 'users' with GID 100.
Creating group 'nogroup' with GID 65534.
Creating group 'root' with GID 0.
Creating user 'root' (n/a) with UID 0 and GID 0.
Creating group 'daemon' with GID 1.
Creating user 'daemon' (n/a) with UID 1 and GID 1.
Creating group 'bin' with GID 2.
Creating user 'bin' (n/a) with UID 2 and GID 2.
Creating group 'sys' with GID 3.
Creating user 'sys' (n/a) with UID 3 and GID 3.
Creating user 'sync' (n/a) with UID 4 and GID 65534.
Creating user 'games' (n/a) with UID 5 and GID 60.
Creating user 'man' (n/a) with UID 6 and GID 12.
Creating group 'lp' with GID 7.
Creating user 'lp' (n/a) with UID 7 and GID 7.
Creating group 'mail' with GID 8.
Creating user 'mail' (n/a) with UID 8 and GID 8.
Creating group 'news' with GID 9.
Creating user 'news' (n/a) with UID 9 and GID 9.
Creating group 'uucp' with GID 10.
Creating user 'uucp' (n/a) with UID 10 and GID 10.
Creating group 'proxy' with GID 13.
Creating user 'proxy' (n/a) with UID 13 and GID 13.
Creating group 'www-data' with GID 33.
Creating user 'www-data' (n/a) with UID 33 and GID 33.
Creating group 'backup' with GID 34.
Creating user 'backup' (n/a) with UID 34 and GID 34.
Creating group 'list' with GID 38.
Creating user 'list' (n/a) with UID 38 and GID 38.
Creating group 'irc' with GID 39.
Creating user 'irc' (n/a) with UID 39 and GID 39.
Creating group 'gnats' with GID 41.
Creating user 'gnats' (n/a) with UID 41 and GID 41.
Creating user 'nobody' (n/a) with UID 65534 and GID 65534.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-6.input (with login.defs symlinked)
Creating group 'g1' with GID 111.
Creating group 'u1' with GID 999.
Suggested user ID 111 for u1 already used.
Creating user 'u1' (n/a) with UID 999 and GID 999.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-7.input (with login.defs symlinked)
Creating group 'sys' with GID 3.
Creating group 'mem' with GID 8.
Creating group 'ftp' with GID 11.
Creating group 'mail' with GID 12.
Creating group 'log' with GID 19.
Creating group 'smmsp' with GID 25.
Creating group 'proc' with GID 26.
Creating group 'games' with GID 50.
Creating group 'lock' with GID 54.
Creating group 'network' with GID 90.
Creating group 'floppy' with GID 94.
Creating group 'scanner' with GID 96.
Creating group 'power' with GID 98.
Creating group 'bin' with GID 1.
Creating user 'bin' (n/a) with UID 1 and GID 1.
Creating group 'daemon' with GID 2.
Creating user 'daemon' (n/a) with UID 2 and GID 2.
Creating user 'mail' (n/a) with UID 8 and GID 12.
Creating user 'ftp' (n/a) with UID 14 and GID 11.
Creating group 'http' with GID 33.
Creating user 'http' (n/a) with UID 33 and GID 33.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-8.input (with login.defs symlinked)
Creating group 'groupname' with GID 300.
Creating user 'username' (n/a) with UID 999 and GID 300.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-9.input (with login.defs symlinked)
Creating group 'user1' with GID 300.
Creating user 'user1' (n/a) with UID 300 and GID 300.
Creating user 'user2' (n/a) with UID 999 and GID 300.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-10.input (with login.defs symlinked)
Creating group 'u1' with GID 300.
Creating user 'u1' (n/a) with UID 300 and GID 300.
Creating group 'u2' with GID 999.
Creating user 'u2' (n/a) with UID 999 and GID 999.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-11.input (with login.defs symlinked)
Creating group 'g1' with GID 111.
Creating group 'u1' with GID 222.
Creating user 'u1' (n/a) with UID 222 and GID 222.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-12.input (with login.defs symlinked)
Creating group 'systemd-coredump' with GID 1.
Creating user 'systemd-coredump' (systemd Core Dumper) with UID 1 and GID 1.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-13.input (with login.defs symlinked)
Creating group 'hoge' with GID 300.
Creating group 'baz' with GID 302.
Creating group 'yyy' with GID 999.
Creating group 'foo' with GID 301.
Creating user 'foo' (n/a) with UID 301 and GID 301.
Creating user 'aaa' (n/a) with UID 303 and GID 302.
Creating user 'bbb' (n/a) with UID 304 and GID 302.
Creating group 'ccc' with GID 305.
Creating user 'ccc' (n/a) with UID 305 and GID 305.
Creating user 'zzz' (n/a) with UID 306 and GID 999.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-14.input (with login.defs symlinked)
Creating user 'aaa' (n/a) with UID 999 and GID 987.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-15.input (with login.defs symlinked)
Creating group 'root' with GID 0.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-16.input (with login.defs symlinked)
Creating group 'foo' with GID 999.
Creating user 'foo' (n/a) with UID 999 and GID 999.
Creating user 'bar' (n/a) with UID 300 and GID 999.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-17.input (with login.defs symlinked)
Creating group 'testgroup' with GID 333.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-18.input (with login.defs symlinked)
Creating group 'testuser' with GID 444.
Creating user 'testuser' (Test User) with UID 444 and GID 444.
*** Running test /usr/lib/systemd/tests/testdata/test-sysusers/unhappy-1.input
*** Running test /usr/lib/systemd/tests/testdata/test-sysusers/unhappy-2.input
*** Running test /usr/lib/systemd/tests/testdata/test-sysusers/unhappy-3.input
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

<a id="on-759"></a>

## 759. test-tables · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-tables
```

<details>
<summary>Command output · exit 0 · excerpt</summary>

[Full output (.gz)](../output/x86_64-on-759.log.gz)

```text
architecture: -22 → (null) → -22
architecture: -21 → (null) → -22
architecture: -20 → (null) → -22
architecture: -19 → (null) → -22
architecture: -18 → (null) → -22
architecture: -17 → (null) → -22
architecture: -16 → (null) → -22
architecture: -15 → (null) → -22
architecture: -14 → (null) → -22
architecture: -13 → (null) → -22
architecture: -12 → (null) → -22
architecture: -11 → (null) → -22
architecture: -10 → (null) → -22
architecture: -9 → (null) → -22
architecture: -8 → (null) → -22
architecture: -7 → (null) → -22
architecture: -6 → (null) → -22
architecture: -5 → (null) → -22
architecture: -4 → (null) → -22
architecture: -3 → (null) → -22
architecture: -2 → (null) → -22
architecture: -1 → (null) → -22
architecture: 0 → alpha → 0
architecture: 1 → arc → 1
architecture: 2 → arc-be → 2
architecture: 3 → arm → 3
architecture: 4 → arm64 → 4
architecture: 5 → arm64-be → 5
architecture: 6 → arm-be → 6
architecture: 7 → cris → 7
architecture: 8 → ia64 → 8
architecture: 9 → loongarch64 → 9
architecture: 10 → m68k → 10
architecture: 11 → mips → 11
architecture: 12 → mips64 → 12
architecture: 13 → mips64-le → 13
architecture: 14 → mips-le → 14
architecture: 15 → nios2 → 15
architecture: 16 → parisc → 16
architecture: 17 → parisc64 → 17
architecture: 18 → ppc → 18
architecture: 19 → ppc64 → 19
architecture: 20 → ppc64-le → 20
architecture: 21 → ppc-le → 21
architecture: 22 → riscv32 → 22
architecture: 23 → riscv64 → 23
architecture: 24 → s390 → 24
architecture: 25 → s390x → 25
architecture: 26 → sh → 26
architecture: 27 → sh64 → 27
architecture: 28 → sparc → 28
architecture: 29 → sparc64 → 29
architecture: 30 → tilegx → 30
architecture: 31 → x86 → 31
architecture: 32 → x86-64 → 32
architecture: 33 → (null) → -22
assert_type: -22 → (null) → -22
assert_type: -21 → (null) → -22
assert_type: -20 → (null) → -22
assert_type: -19 → (null) → -22
assert_type: -18 → (null) → -22
assert_type: -17 → (null) → -22
assert_type: -16 → (null) → -22
assert_type: -15 → (null) → -22
assert_type: -14 → (null) → -22
assert_type: -13 → (null) → -22
assert_type: -12 → (null) → -22
assert_type: -11 → (null) → -22
assert_type: -10 → (null) → -22
assert_type: -9 → (null) → -22
assert_type: -8 → (null) → -22
assert_type: -7 → (null) → -22
assert_type: -6 → (null) → -22
assert_type: -5 → (null) → -22
assert_type: -4 → (null) → -22
assert_type: -3 → (null) → -22
assert_type: -2 → (null) → -22
assert_type: -1 → (null) → -22
assert_type: 0 → AssertArchitecture → 0
assert_type: 1 → AssertFirmware → 1
assert_type: 2 → AssertVirtualization → 2
assert_type: 3 → AssertHost → 3
assert_type: 4 → AssertFraction → 4
assert_type: 5 → AssertKernelCommandLine → 5
assert_type: 6 → AssertVersion → 6
assert_type: 7 → AssertCredential → 7
assert_type: 8 → AssertSecurity → 8
assert_type: 9 → AssertCapability → 9
assert_type: 10 → AssertACPower → 10
assert_type: 11 → AssertMemory → 11
assert_type: 12 → AssertCPUs → 12
assert_type: 13 → AssertEnvironment → 13
assert_type: 14 → AssertCPUFeature → 14

[... output omitted ...]

unit_type: 0 → service → 0
unit_type: 1 → mount → 1
unit_type: 2 → swap → 2
unit_type: 3 → socket → 3
unit_type: 4 → target → 4
unit_type: 5 → device → 5
unit_type: 6 → automount → 6
unit_type: 7 → timer → 7
unit_type: 8 → path → 8
unit_type: 9 → slice → 9
unit_type: 10 → scope → 10
unit_type: 11 → (null) → -22
virtualization: -22 → (null) → -22
virtualization: -21 → (null) → -22
virtualization: -20 → (null) → -22
virtualization: -19 → (null) → -22
virtualization: -18 → (null) → -22
virtualization: -17 → (null) → -22
virtualization: -16 → (null) → -22
virtualization: -15 → (null) → -22
virtualization: -14 → (null) → -22
virtualization: -13 → (null) → -22
virtualization: -12 → (null) → -22
virtualization: -11 → (null) → -22
virtualization: -10 → (null) → -22
virtualization: -9 → (null) → -22
virtualization: -8 → (null) → -22
virtualization: -7 → (null) → -22
virtualization: -6 → (null) → -22
virtualization: -5 → (null) → -22
virtualization: -4 → (null) → -22
virtualization: -3 → (null) → -22
virtualization: -2 → (null) → -22
virtualization: -1 → (null) → -22
virtualization: 0 → none → 0
virtualization: 1 → kvm → 1
virtualization: 2 → amazon → 2
virtualization: 3 → qemu → 3
virtualization: 4 → bochs → 4
virtualization: 5 → xen → 5
virtualization: 6 → uml → 6
virtualization: 7 → vmware → 7
virtualization: 8 → oracle → 8
virtualization: 9 → microsoft → 9
virtualization: 10 → zvm → 10
virtualization: 11 → parallels → 11
virtualization: 12 → bhyve → 12
virtualization: 13 → qnx → 13
virtualization: 14 → acrn → 14
virtualization: 15 → powervm → 15
virtualization: 16 → apple → 16
virtualization: 17 → sre → 17
virtualization: 18 → google → 18
virtualization: 19 → vm-other → 19
virtualization: 20 → systemd-nspawn → 20
virtualization: 21 → lxc-libvirt → 21
virtualization: 22 → lxc → 22
virtualization: 23 → openvz → 23
virtualization: 24 → docker → 24
virtualization: 25 → podman → 25
virtualization: 26 → rkt → 26
virtualization: 27 → wsl → 27
virtualization: 28 → proot → 28
virtualization: 29 → pouch → 29
virtualization: 30 → container-other → 30
virtualization: 31 → (null) → -22
compression: -22 → (null) → -22
compression: -21 → (null) → -22
compression: -20 → (null) → -22
compression: -19 → (null) → -22
compression: -18 → (null) → -22
compression: -17 → (null) → -22
compression: -16 → (null) → -22
compression: -15 → (null) → -22
compression: -14 → (null) → -22
compression: -13 → (null) → -22
compression: -12 → (null) → -22
compression: -11 → (null) → -22
compression: -10 → (null) → -22
compression: -9 → (null) → -22
compression: -8 → (null) → -22
compression: -7 → (null) → -22
compression: -6 → (null) → -22
compression: -5 → (null) → -22
compression: -4 → (null) → -22
compression: -3 → (null) → -22
compression: -2 → (null) → -22
compression: -1 → (null) → -22
compression: 0 → uncompressed → 0
compression: 1 → xz → 1
compression: 2 → lz4 → 2
compression: 3 → zstd → 3
compression: 4 → gzip → 4
compression: 5 → bzip2 → 5
compression: 6 → (null) → -22
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

<a id="on-760"></a>

## 760. test-taint · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-taint
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_taint_string */
taint string: ''
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

<a id="on-761"></a>

## 761. test-terminal-util · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-terminal-util
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_show_menu */
=== show_menu(n_columns=3, column_width=18446744073709551615, grey_prefix=(null), with_numbers=yes, COLUMNS=200) ===
=== show_menu(n_columns=3, column_width=18446744073709551615, grey_prefix=(null), with_numbers=yes, COLUMNS=80) ===
=== show_menu(n_columns=3, column_width=18446744073709551615, grey_prefix=(null), with_numbers=yes, COLUMNS=10) ===
=== show_menu(n_columns=3, column_width=18446744073709551615, grey_prefix=(null), with_numbers=yes, COLUMNS=1) ===
=== show_menu(n_columns=3, column_width=18446744073709551615, grey_prefix=(null), with_numbers=no, COLUMNS=80) ===
=== show_menu(n_columns=3, column_width=18446744073709551615, grey_prefix=(null), with_numbers=yes, COLUMNS=200) ===
   1) alpha        4) delta        7) golf      
   2) bravo        5) echo      
   3) charlie      6) foxtrot   
=== show_menu(n_columns=3, column_width=18446744073709551615, grey_prefix=(null), with_numbers=yes, COLUMNS=80) ===
   1) alpha        4) delta        7) golf      
   2) bravo        5) echo      
   3) charlie      6) foxtrot   
=== show_menu(n_columns=3, column_width=18446744073709551615, grey_prefix=(null), with_numbers=yes, COLUMNS=40) ===
   1) alpha        4) delta        7) golf      
   2) bravo        5) echo      
   3) charlie      6) foxtrot   
=== show_menu(n_columns=3, column_width=18446744073709551615, grey_prefix=(null), with_numbers=yes, COLUMNS=20) ===
   1) alpha        4) delta        7) golf      
   2) bravo        5) echo      
   3) charlie      6) foxtrot   
=== show_menu(n_columns=3, column_width=18446744073709551615, grey_prefix=(null), with_numbers=yes, COLUMNS=10) ===
   1) alpha        4) delta        7) golf      
   2) bravo        5) echo      
   3) charlie      6) foxtrot   
=== show_menu(n_columns=3, column_width=18446744073709551615, grey_prefix=(null), with_numbers=yes, COLUMNS=5) ===
   1) alpha        4) delta        7) golf      
   2) bravo        5) echo      
   3) charlie      6) foxtrot   
=== show_menu(n_columns=3, column_width=18446744073709551615, grey_prefix=(null), with_numbers=yes, COLUMNS=1) ===
   1) alpha        4) delta        7) golf      
   2) bravo        5) echo      
   3) charlie      6) foxtrot   
=== show_menu(n_columns=3, column_width=18446744073709551615, grey_prefix=(null), with_numbers=yes, COLUMNS=(null)) ===
   1) alpha        4) delta        7) golf      
   2) bravo        5) echo      
   3) charlie      6) foxtrot   
=== show_menu(n_columns=1, column_width=18446744073709551615, grey_prefix=(null), with_numbers=no, COLUMNS=200) ===
alpha     
bravo     
charlie   
delta     
echo      
foxtrot   
golf      
=== show_menu(n_columns=3, column_width=18446744073709551615, grey_prefix=(null), with_numbers=yes, COLUMNS=200) ===
   1) fourteen-chars    2) short             3) two            
=== show_menu(n_columns=3, column_width=18446744073709551615, grey_prefix=(null), with_numbers=yes, COLUMNS=30) ===
   1) fourteen-chars 
   2) short          
   3) two            
=== show_menu(n_columns=2, column_width=20, grey_prefix=net., with_numbers=yes, COLUMNS=200) ===
   1) net.foo                3) other               
   2) net.bar                4) net.baz             
/* test_terminal_new_session */
/* test_pty_open_peer */
/* test_terminal_reset_defensive */
Failed to reset terminal: Inappropriate ioctl for device
/* test_get_color_mode */
get_color_mode(default): off
get_color_mode($SYSTEMD_COLORS=0): off
get_color_mode($SYSTEMD_COLORS=no): off
get_color_mode($SYSTEMD_COLORS=16): 16
get_color_mode($SYSTEMD_COLORS=256): 256
get_color_mode($SYSTEMD_COLORS=24bit): 24bit
get_color_mode($SYSTEMD_COLORS=auto-16): off
get_color_mode($SYSTEMD_COLORS=auto-256): off
get_color_mode($SYSTEMD_COLORS=auto-24bit): off
get_color_mode($SYSTEMD_COLORS=1): 24bit
get_color_mode($SYSTEMD_COLORS=yes): 24bit
get_color_mode($SYSTEMD_COLORS=true): 256
get_color_mode($SYSTEMD_COLORS=true): 256
get_color_mode($SYSTEMD_COLORS=auto-16): off
get_color_mode($SYSTEMD_COLORS=auto-256): off
get_color_mode($SYSTEMD_COLORS=auto-24bit): off
get_color_mode($SYSTEMD_COLORS=42): off
get_color_mode($SYSTEMD_COLORS=invalid): off
get_color_mode($COLORTERM=truecolor): off
get_color_mode($COLORTERM=24bit): off
get_color_mode($COLORTERM=invalid): off
get_color_mode($COLORTERM=42): off
/* test_terminal_is_pty_fd */
/* test_query_term_for_tty */
query_term_for_tty: /dev/console → No such file or directory/(null)
query_term_for_tty: /dev/stdin → Inappropriate ioctl for device/(null)
query_term_for_tty: /dev/stdout → Inappropriate ioctl for device/(null)
/* test_have_terminfo_file */
have_terminfo_file: linux → yes
have_terminfo_file: xterm → yes
have_terminfo_file: vt220 → yes
have_terminfo_file: xterm-256color → yes
have_terminfo_file: nosuchfile → no
/* test_terminal_get_terminfo_by_dcs */
terminal_get_terminfo_by_dcs took 4us
Can't get terminal terminfo via DCS: Inappropriate ioctl for device
/* test_terminal_fix_size */
terminal_fix_size took 829us
Failed to fix terminal size: Inappropriate ioctl for device
/* test_terminal_fix_size_vc */
Can't open /dev/tty1, skipping: No such file or directory
/* test_terminal_get_size_dsr */
terminal_get_size_dsr took 54us
Can't get screen dimensions via DSR: Operation not supported
/* test_terminal_get_size_csi18 */
terminal_get_size_csi18 took 0
Can't get screen dimensions via CSI 18: Operation not supported
/* test_get_default_background_color */
get_default_background_color took 1us
Can't get terminal default background color: Operation not supported
/* test_get_ctty */
Apparently called without a controlling TTY, cutting get_ctty() test short: No such device or address
/* test_text */

Testing color normal, this text should be readable
Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum.

Testing color highlight, this text should be readable
Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum.

Testing color black
Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum.

Testing color red, this text should be readable
Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum.

Testing color green, this text should be readable
Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum.

Testing color yellow, this text should be readable
Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum.

Testing color blue, this text should be readable
Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum.

Testing color magenta, this text should be readable
Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum.

Testing color cyan, this text should be readable
Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum.

Testing color white
Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum.

Testing color grey, this text should be readable
Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum.

Testing color bright-black
Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum.

Testing color bright-red, this text should be readable
Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum.

Testing color bright-green, this text should be readable
Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum.

Testing color bright-yellow, this text should be readable
Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum.

Testing color bright-blue, this text should be readable
Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum.

Testing color bright-magenta, this text should be readable
Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum.

Testing color bright-cyan, this text should be readable
Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum.

Testing color bright-white
Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum.

Testing color highlight-black
Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum.

Testing color highlight-red, this text should be readable
Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum.

Testing color highlight-green, this text should be readable
Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum.

Testing color highlight-yellow (original), this text should be readable
Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum.

Testing color highlight-yellow (replacement), this text should be readable
Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum.

Testing color highlight-blue, this text should be readable
Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugia/* test_colors */
/* test_getttyname_malloc */
ttyname = pts/ptmx
/* test_read_one_char */
/* test_colors_enabled */
colors_enabled: no
t nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum.

Testing color highlight-magenta, this text should be readable
Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum.

Testing color highlight-cyan, this text should be readable
Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum.

Testing color highlight-white
Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum.

Testing color highlight-grey, this text should be readable
Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum.
<normal>
<highlight>
<black>
<red>
<green>
<yellow>
<blue>
<magenta>
<cyan>
<white>
<grey>
<bright-black>
<bright-red>
<bright-green>
<bright-yellow>
<bright-blue>
<bright-magenta>
<bright-cyan>
<bright-white>
<highlight-black>
<highlight-red>
<highlight-green>
<highlight-yellow (original)>
<highlight-yellow (replacement)>
<highlight-blue>
<highlight-magenta>
<highlight-cyan>
<highlight-white>
<highlight-grey>
<underline>
<highlight-underline>
<highlight-red-underline>
<highlight-green-underline>
<highlight-yellow-underline>
<highlight-blue-underline>
<highlight-magenta-underline>
<highlight-grey-underline>
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

<a id="on-762"></a>

## 762. test-tests · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-tests
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_ASSERT_SIGNAL_basic */
src/test/test-tests.c:217: Assertion failed: "raise(15)" died with signal TERM, but ABRT was expected
src/test/test-tests.c:218: Assertion failed: "raise(9)" died with signal KILL, but TERM was expected
/* test_ASSERT_SIGNAL_exit_vs_child_process */
src/test/test-tests.c:205: Assertion failed: "_exit(0)" died with signal 0, but ABRT was expected
/* test_ASSERT_SIGNAL_exit_code_vs_signal */
src/test/test-tests.c:166: Assertion failed: "_exit(6)" died with signal 0, but ABRT was expected
src/test/test-tests.c:167: Assertion failed: "_exit(9)" died with signal 0, but KILL was expected
src/test/test-tests.c:168: Assertion failed: "_exit(11)" died with signal 0, but SEGV was expected
src/test/test-tests.c:169: Assertion failed: "_exit(15)" died with signal 0, but TERM was expected
src/test/test-tests.c:172: Assertion failed: "_exit(0)" died with signal 0, but ABRT was expected
/* test_ASSERT_OK_OR */
src/test/test-tests.c:143: Assertion failed: "-1" failed with unexpected error: -1/EPERM
/* test_ASSERT */
src/test/test-tests.c:17: Assertion failed: Expected "-1" to succeed, but got error: -1/EPERM
src/test/test-tests.c:18: Assertion failed: Expected "-ENOANO" to succeed, but got error: -55/ENOANO
src/test/test-tests.c:22: Assertion failed: Expected "0" to be positive, but it is zero.
src/test/test-tests.c:23: Assertion failed: Expected "-1" to succeed, but got error: -1/EPERM
src/test/test-tests.c:24: Assertion failed: Expected "-ENOANO" to succeed, but got error: -55/ENOANO
src/test/test-tests.c:27: Assertion failed: Expected "1" to be zero, but it is 1.
src/test/test-tests.c:28: Assertion failed: Expected "255" to be zero, but it is 255.
src/test/test-tests.c:29: Assertion failed: Expected "-1" to succeed, but got error: -1/EPERM
src/test/test-tests.c:30: Assertion failed: Expected "-ENOANO" to succeed, but got error: -55/ENOANO
src/test/test-tests.c:33: Assertion failed: Expected "1 == 0", got 1 != 0
src/test/test-tests.c:34: Assertion failed: Expected "255 == 5", got 255 != 5
src/test/test-tests.c:35: Assertion failed: Expected "-1" to succeed, but got error: -1/EPERM
src/test/test-tests.c:36: Assertion failed: Expected "-ENOANO" to succeed, but got error: -55/ENOANO
src/test/test-tests.c:41: Assertion failed: Expected "-1" to succeed, but got errno: 0/0
src/test/test-tests.c:42: Assertion failed: Expected "-ENOANO" to succeed, but got errno: 0/0
src/test/test-tests.c:45: Assertion failed: Expected "1" to be zero, but it is 1.
src/test/test-tests.c:46: Assertion failed: Expected "255" to be zero, but it is 255.
src/test/test-tests.c:47: Assertion failed: Expected "-1" to succeed, but got errno: 0/0
src/test/test-tests.c:48: Assertion failed: Expected "-ENOANO" to succeed, but got errno: 0/0
src/test/test-tests.c:51: Assertion failed: Expected "1 == 0", but 1 != 0
src/test/test-tests.c:52: Assertion failed: Expected "255 == 5", but 255 != 5
src/test/test-tests.c:53: Assertion failed: Expected "-1" to succeed, but got errno: 0/0
src/test/test-tests.c:54: Assertion failed: Expected "-ENOANO" to succeed, but got errno: 0/0
src/test/test-tests.c:58: Assertion failed: Expected "0" to fail, but it succeeded.
src/test/test-tests.c:59: Assertion failed: Expected "255" to fail, but it succeeded.
src/test/test-tests.c:63: Assertion failed: Expected "0" to fail with error -2/ENOENT, but it succeeded
src/test/test-tests.c:64: Assertion failed: Expected "RET_NERRNO(mkdir("/i/will/fail/with/enoent", 666))" to fail with error -55/ENOANO, but got -2/ENOENT
src/test/test-tests.c:70: Assertion failed: Expected "0" to fail with errno 2/ENOENT, but it succeeded
src/test/test-tests.c:72: Assertion failed: Expected "mkdir("/i/will/fail/with/enoent", 666)" to fail with errno 55/ENOANO, but got 2/ENOENT
src/test/test-tests.c:77: Assertion failed: Expected "1 == 0" to be true
src/test/test-tests.c:81: Assertion failed: Expected "1 > 0" to be false
src/test/test-tests.c:84: Assertion failed: Expected "signal_to_string(SIGINT)" to be NULL, got "0x7fa821eaa9dd" != NULL
src/test/test-tests.c:87: Assertion failed: Expected "NULL" to be not NULL
src/test/test-tests.c:91: Assertion failed: Expected "null == "bar"", got "(null) != bar"
src/test/test-tests.c:92: Assertion failed: Expected ""foo" == "bar"", got "foo != bar"
src/test/test-tests.c:96: Assertion failed: Expected ""foo" != "foo"", got "foo == foo"
src/test/test-tests.c:97: Assertion failed: Expected "NULL != NULL", got "(null) == (null)"
src/test/test-tests.c:101: Assertion failed: Expected "255 == -1", but 255 != -1
src/test/test-tests.c:105: Assertion failed: Expected "-1 >= 1", but -1 < 1
src/test/test-tests.c:109: Assertion failed: Expected "1 <= -1", but 1 > -1
src/test/test-tests.c:113: Assertion failed: Expected "0 != 0", but 0 == 0
src/test/test-tests.c:114: Assertion failed: Expected "-1 != -1", but -1 == -1
src/test/test-tests.c:118: Assertion failed: Expected "0 > 0", but 0 <= 0
src/test/test-tests.c:119: Assertion failed: Expected "-1 > 1", but -1 <= 1
src/test/test-tests.c:123: Assertion failed: Expected "0 < 0", but 0 >= 0
src/test/test-tests.c:124: Assertion failed: Expected "1 < -1", but 1 >= -1
src/test/test-tests.c:130: Assertion failed: "SD_ID128_MAKE(51,df,0b,4b,c3,b0,4c,97,80,e2,99,b9,8c,a3,73,b8) == SD_ID128_MAKE(f0,3d,aa,eb,1c,33,4b,43,a7,32,17,29,44,bf,77,2e)", but 51df0b4bc3b04c9780e299b98ca373b8 != f03daaeb1c334b43a732172944bf772e
src/test/test-tests.c:133: Assertion failed: "SD_ID128_NULL != SD_ID128_NULL", but 00000000000000000000000000000000 == 00000000000000000000000000000000
Hello world
Hello world
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

<a id="on-763"></a>

## 763. test-time-util · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-time-util
```

<details>
<summary>Command output · exit 0</summary>

```text
realtime=1798269698468195
monotonic=2042427403924
boottime=2042427403924
/* test_parse_birth_date */
/* test_parse_calendar_date */
/* test_mktime_or_timegm_usec */
/* test_timezone_offset_change */
TZ=Africa/Casablanca, tzname[0]=+00, tzname[1]=+00
TZ=Asia/Atyrau, tzname[0]=+05, tzname[1]=+05
TZ=Chile/EasterIsland, tzname[0]=-06, tzname[1]=-05
/* test_map_clock_usec */
/* test_in_utc_timezone */
/* test_usec_shift_clock */
/* test_deserialize_dual_timestamp */
/* test_parse_timestamp_with_tz */
TZ=UTC, tzname[0]=UTC, tzname[1]=UTC
test-time-util: slow tests are disabled, skipping tests.
/* test_parse_timestamp */
/* test_parse_gmtoff */
/* test_format_timestamp_range */
/* test_format_timestamp_relative */
/* test_format_timestamp_relative_full */
/* test_FORMAT_TIMESTAMP_with_tz */
TZ=UTC, tzname[0]=UTC, tzname[1]=UTC
test-time-util: slow tests are disabled, skipping tests.
/* test_FORMAT_TIMESTAMP */
/* test_format_timestamp */
/* test_usec_sub_signed */
/* test_usec_sub_unsigned */
/* test_usec_add */
/* test_get_timezones */
/* test_timezone_is_valid */
/* test_verify_timezone */
/* test_format_timespan */
/* test_format_timespan_accuracy accuracy=1 */
/* test_format_timespan_accuracy accuracy=1000 */
/* test_format_timespan_accuracy accuracy=1000000 */
/* test_parse_nsec */
/* test_parse_time */
/* test_parse_sec_def_infinity */
/* test_parse_sec_fix_0 */
/* test_parse_sec */
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

<a id="on-764"></a>

## 764. test-timesync · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-timesync
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_manager_parse_string */
Failed to allocate memory pressure event source, ignoring: Read-only file system
Added new fallback server 0.pool.ntp.org.
Added new fallback server 1.pool.ntp.org.
Added new fallback server 2.pool.ntp.org.
Added new fallback server 3.pool.ntp.org.
Added new system server time1.foobar.com.
Added new system server time2.foobar.com.
Invalid NTP server name or address, ignoring: axrfav.,avf..ra
Invalid NTP server name or address, ignoring: 12345..123
Added new fallback server time1.foobar.com.
Added new fallback server time2.foobar.com.
Invalid NTP server name or address, ignoring: axrfav.,avf..ra
Invalid NTP server name or address, ignoring: 12345..123
Invalid NTP server name or address, ignoring: axrfav.,avf..ra
Invalid NTP server name or address, ignoring: 12345..123
Removed server time1.foobar.com.
Removed server time2.foobar.com.
Removed server 0.pool.ntp.org.
Removed server 1.pool.ntp.org.
Removed server 2.pool.ntp.org.
Removed server 3.pool.ntp.org.
Removed server time1.foobar.com.
Removed server time2.foobar.com.
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

<a id="on-765"></a>

## 765. test-tlv-util · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-tlv-util
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_tlv */
/* test_tlv_constant */
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

<a id="on-766"></a>

## 766. test-tmpfile-util · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-tmpfile-util
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_link_tmpfile */
lrwx------ 1 root root 64 Dec 26 07:21 /proc/3226/fd/3 -> /tmp/#3600617 (deleted)
link1: /tmp/#3600617 (deleted)
lrwx------ 1 root root 64 Dec 26 07:21 /proc/3226/fd/4 -> /tmp/systemd-test-pgxBS6 (deleted)
link2: /tmp/systemd-test-pgxBS6 (deleted)
/* test_tempfn_random_child */
+n/a → .#db7e75fe8780589f vs. .# (0/Success vs. 0/Success)
.+n/a → .#2a6f3ee11520dc71 vs. .# (0/Success vs. 0/Success)
..+n/a → ../.#6ae08f28a62a76c2 vs. ../.# (0/Success vs. 0/Success)
/+n/a → /.#e8837245c3730796 vs. /.# (0/Success vs. 0/Success)
foo+hoge/aaa → n/a vs. n/a (-22/Invalid argument vs. -22/Invalid argument)
foo+n/a → foo/.#cb8788eaa2047d1f vs. foo/.# (0/Success vs. 0/Success)
foo+bar → foo/.#bar232fa1ed9b38026b vs. foo/.#bar (0/Success vs. 0/Success)
/tmp/foo+n/a → /tmp/foo/.#c174c122e6535f29 vs. /tmp/foo/.# (0/Success vs. 0/Success)
/tmp/foo+bar → /tmp/foo/.#bar005cdf95edc24254 vs. /tmp/foo/.#bar (0/Success vs. 0/Success)
./foo+n/a → foo/.#24760da96866904c vs. foo/.# (0/Success vs. 0/Success)
./foo+bar → foo/.#barf74c53de4f0ca39e vs. foo/.#bar (0/Success vs. 0/Success)
../foo+n/a → ../foo/.#46bbcea5e146067d vs. ../foo/.# (0/Success vs. 0/Success)
../foo+bar → ../foo/.#bar936c65e8f2a173bb vs. ../foo/.#bar (0/Success vs. 0/Success)
foo/+n/a → foo/.#376002b81165ade9 vs. foo/.# (0/Success vs. 0/Success)
foo/+bar → foo/.#bar1179b8ba77ed443c vs. foo/.#bar (0/Success vs. 0/Success)
/tmp/foo/+n/a → /tmp/foo/.#3550d82ba60f432d vs. /tmp/foo/.# (0/Success vs. 0/Success)
/tmp/foo/+bar → /tmp/foo/.#barcb0b700b69fd8892 vs. /tmp/foo/.#bar (0/Success vs. 0/Success)
./foo/+n/a → foo/.#1fb5e281bb93bb8b vs. foo/.# (0/Success vs. 0/Success)
./foo/+bar → foo/.#barda42c2b1ec5cb033 vs. foo/.#bar (0/Success vs. 0/Success)
../foo/+n/a → ../foo/.#e4c9588da2e71b0c vs. ../foo/.# (0/Success vs. 0/Success)
../foo/+bar → ../foo/.#bar7956fd157d1ba091 vs. ../foo/.#bar (0/Success vs. 0/Success)
/xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx/xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx/xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx/xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx/xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx/xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx/xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx/xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
/xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx/xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx/xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx/xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx/xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx/xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx/xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx/xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx+n/a → xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx/.#64e318063cebdebd vs. xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx/.# (0/Success vs. 0/Success)
xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx+hoge → xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx/.#hogea7c090b6f6d580f7 vs. xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx/.#hoge (0/Success vs. 0/Success)
/* test_tempfn_xxxxxx */
+n/a → n/a vs. n/a (-22/Invalid argument vs. -22/Invalid argument)
.+n/a → n/a vs. n/a (-99/Cannot assign requested address vs. -99/Cannot assign requested address)
..+n/a → n/a vs. n/a (-22/Invalid argument vs. -22/Invalid argument)
/+n/a → n/a vs. n/a (-99/Cannot assign requested address vs. -99/Cannot assign requested address)
foo+hoge/aaa → n/a vs. n/a (-22/Invalid argument vs. -22/Invalid argument)
foo+n/a → .#fooXXXXXX vs. .#foo (0/Success vs. 0/Success)
foo+bar → .#barfooXXXXXX vs. .#barfoo (0/Success vs. 0/Success)
/tmp/foo+n/a → /tmp/.#fooXXXXXX vs. /tmp/.#foo (0/Success vs. 0/Success)
/tmp/foo+bar → /tmp/.#barfooXXXXXX vs. /tmp/.#barfoo (0/Success vs. 0/Success)
./foo+n/a → .#fooXXXXXX vs. .#foo (0/Success vs. 0/Success)
./foo+bar → .#barfooXXXXXX vs. .#barfoo (0/Success vs. 0/Success)
../foo+n/a → ../.#fooXXXXXX vs. ../.#foo (0/Success vs. 0/Success)
../foo+bar → ../.#barfooXXXXXX vs. ../.#barfoo (0/Success vs. 0/Success)
foo/+n/a → .#fooXXXXXX vs. .#foo (0/Success vs. 0/Success)
foo/+bar → .#barfooXXXXXX vs. .#barfoo (0/Success vs. 0/Success)
/tmp/foo/+n/a → /tmp/.#fooXXXXXX vs. /tmp/.#foo (0/Success vs. 0/Success)
/tmp/foo/+bar → /tmp/.#barfooXXXXXX vs. /tmp/.#barfoo (0/Success vs. 0/Success)
./foo/+n/a → .#fooXXXXXX vs. .#foo (0/Success vs. 0/Success)
./foo/+bar → .#barfooXXXXXX vs. .#barfoo (0/Success vs. 0/Success)
../foo/+n/a → ../.#fooXXXXXX vs. ../.#foo (0/Success vs. 0/Success)
../foo/+bar → ../.#barfooXXXXXX vs. ../.#barfoo (0/Success vs. 0/Success)
/xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx/xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx/xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx/xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx/xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx/xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx/xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx/xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
/xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx/xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx/xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx/xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx/xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx/xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx/xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx/xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx+n/a → .#xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxXXXXXX vs. .#xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx (0/Success vs. 0/Success)
xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx+hoge → .#hogexxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxXXXXXX vs. .#hogexxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx (0/Success vs. 0/Success)
/* test_tempfn_random */
+n/a → n/a vs. n/a (-22/Invalid argument vs. -22/Invalid argument)
.+n/a → n/a vs. n/a (-99/Cannot assign requested address vs. -99/Cannot assign requested address)
..+n/a → n/a vs. n/a (-22/Invalid argument vs. -22/Invalid argument)
/+n/a → n/a vs. n/a (-99/Cannot assign requested address vs. -99/Cannot assign requested address)
foo+hoge/aaa → n/a vs. n/a (-22/Invalid argument vs. -22/Invalid argument)
foo+n/a → .#fooa242a35db5c0ee3d vs. .#foo (0/Success vs. 0/Success)
foo+bar → .#barfooc272f706e6f58a0f vs. .#barfoo (0/Success vs. 0/Success)
/tmp/foo+n/a → /tmp/.#foo826acde26e202543 vs. /tmp/.#foo (0/Success vs. 0/Success)
/tmp/foo+bar → /tmp/.#barfoo906718af5bc22fbe vs. /tmp/.#barfoo (0/Success vs. 0/Success)
./foo+n/a → .#fooe62547f3e7951aba vs. .#foo (0/Success vs. 0/Success)
./foo+bar → .#barfoo33f71d6b2a363c2d vs. .#barfoo (0/Success vs. 0/Success)
../foo+n/a → ../.#fooa65e86e320554dff vs. ../.#foo (0/Success vs. 0/Success)
../foo+bar → ../.#barfooa70699d8592d0093 vs. ../.#barfoo (0/Success vs. 0/Success)
foo/+n/a → .#foo29fb427c207eac87 vs. .#foo (0/Success vs. 0/Success)
foo/+bar → .#barfoo27d5ec173427f3a7 vs. .#barfoo (0/Success vs. 0/Success)
/tmp/foo/+n/a → /tmp/.#foo9cf6e21ae48d6c46 vs. /tmp/.#foo (0/Success vs. 0/Success)
/tmp/foo/+bar → /tmp/.#barfoo98f5ee91cf53ff98 vs. /tmp/.#barfoo (0/Success vs. 0/Success)
./foo/+n/a → .#foo582cde3f9322d41e vs. .#foo (0/Success vs. 0/Success)
./foo/+bar → .#barfoo31ab100bf00cd845 vs. .#barfoo (0/Success vs. 0/Success)
../foo/+n/a → ../.#fooad05e94f20688d8f vs. ../.#foo (0/Success vs. 0/Success)
../foo/+bar → ../.#barfoo886017fc25254844 vs. ../.#barfoo (0/Success vs. 0/Success)
/xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx/xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx/xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx/xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx/xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx/xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx/xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx/xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
/xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx/xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx/xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx/xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx/xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx/xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx/xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx/xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx+n/a → .#xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx9c919237f508fed4 vs. .#xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx (0/Success vs. 0/Success)
xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx+hoge → .#hogexxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxb7156371a51c88c6 vs. .#hogexxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx (0/Success vs. 0/Success)
/* test_tempfn */
/* test_writing_tmpfile */
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

<a id="on-767"></a>

## 767. test-tpm2 · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-tpm2
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_tpm2_util_pbkdf2_hmac_sha256 */
/* test_tpm2_pcr_bank_from_efi_active_legacy */
/* test_tpm2_pcr_bank_from_efi_active */
/* test_tpm2_pcr_index_from_string */
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

<a id="on-768"></a>

## 768. test-udev-builtin · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-udev-builtin
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_udev_builtin_cmd_to_ptr */
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

<a id="on-769"></a>

## 769. test-udev-device-thread · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-udev-device-thread
```

<details>
<summary>Command output · exit 0</summary>

```text
DEVPATH=/devices/virtual/net/lo
IFINDEX=1
INTERFACE=lo
SUBSYSTEM=net
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

<a id="on-770"></a>

## 770. test-udev-format · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-udev-format
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_udev_event_apply_format_links */
/* test_udev_resolve_subsys_kernel */
"hoge" → expect: "(null)", -22, actual: "", -22
"[hoge" → expect: "(null)", -22, actual: "", -22
"[hoge/foo" → expect: "(null)", -22, actual: "", -22
"[hoge/]" → expect: "(null)", -22, actual: "", -22
path '[net/lo]' is '/sys/devices/virtual/net/lo'
"[net/lo]" → expect: "/sys/devices/virtual/net/lo", 0, actual: "/sys/devices/virtual/net/lo", 0
path '[net/lo]' is '/sys/devices/virtual/net/lo'
"[net/lo]/" → expect: "/sys/devices/virtual/net/lo", 0, actual: "/sys/devices/virtual/net/lo", 0
path '[net/lo]hoge' is '/sys/devices/virtual/net/lo/hoge'
"[net/lo]hoge" → expect: "/sys/devices/virtual/net/lo/hoge", 0, actual: "/sys/devices/virtual/net/lo/hoge", 0
path '[net/lo]hoge' is '/sys/devices/virtual/net/lo/hoge'
"[net/lo]/hoge" → expect: "/sys/devices/virtual/net/lo/hoge", 0, actual: "/sys/devices/virtual/net/lo/hoge", 0
"[net/lo]" → expect: "(null)", -22, actual: "", -22
"[net/lo]/" → expect: "(null)", -22, actual: "", -22
value '[net/lo]hoge' is ''
"[net/lo]hoge" → expect: "", 0, actual: "", 0
value '[net/lo]hoge' is ''
"[net/lo]/hoge" → expect: "", 0, actual: "", 0
value '[net/lo]address' is '00:00:00:00:00:00'
"[net/lo]address" → expect: "00:00:00:00:00:00", 0, actual: "00:00:00:00:00:00", 0
value '[net/lo]address' is '00:00:00:00:00:00'
"[net/lo]/address" → expect: "00:00:00:00:00:00", 0, actual: "00:00:00:00:00:00", 0
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

<a id="on-771"></a>

## 771. test-udev-manager · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-udev-manager
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_manager_load_merges_children_max */
Found container virtualization podman.
Unloaded hardware database.
Unloaded link configuration context.
/* test_worker_free_detaches_event */
/* test_devpath_conflict */
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

<a id="on-772"></a>

## 772. test-udev-node · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-udev-node
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_udev_node_escape_path */
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

<a id="on-773"></a>

## 773. test-udev-rules · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-udev-rules
```

<details>
<summary>Command output · exit 0 · escaped or normalized</summary>

[Full output (.gz)](../output/x86_64-on-773.log.gz)

```text
/* test_udev_rule_parse_value */
/* test_udev_rule_parse_value_one ("valid operand", valid operand, 0) */
/* test_udev_rule_parse_value_one ("va'l\'id\"op\"erand", va'l\'id"op"erand, 0) */
/* test_udev_rule_parse_value_one (no quotes, (null), -22) */
/* test_udev_rule_parse_value_one ("\\a\b\x\y", \\a\b\x\y, 0) */
/* test_udev_rule_parse_value_one ("reject, (null), -22) */
/* test_udev_rule_parse_value_one (e"", , 0) */
/* test_udev_rule_parse_value_one (e"1234", 1234, 0) */
/* test_udev_rule_parse_value_one (e"\"", ", 0) */
/* test_udev_rule_parse_value_one (e"\, (null), -22) */
/* test_udev_rule_parse_value_one (e"\", (null), -22) */
/* test_udev_rule_parse_value_one (e"\\", \, 0) */
/* test_udev_rule_parse_value_one (e"\\\", (null), -22) */
/* test_udev_rule_parse_value_one (e"\\\"", \", 0) */
/* test_udev_rule_parse_value_one (e"\\\\", \\, 0) */
/* test_udev_rule_parse_value_one (e"operand with newline\n", operand with newline
, 0) */
/* test_udev_rule_parse_value_one (e"single\rcharacter\t\aescape\bsequence", single
character	\x07escape\x08sequence, 0) */
/* test_udev_rule_parse_value_one (e"reject\invalid escape sequence, (null), -22) */
/* test_udev_rule_parse_value_one (e"\, (null), -22) */
/* test_udev_rule_parse_value_one (e"s\u1d1c\u1d04\u029c \u1d1c\u0274\u026a\u1d04\u1d0f\u1d05\u1d07 \U0001d568\U0001d560\U0001d568", sᴜᴄʜ ᴜɴɪᴄᴏᴅᴇ 𝕨𝕠𝕨, 0) */
/* test_udev_rule_parse_value_one (i"ABCD1234", ABCD1234, 0) */
/* test_udev_rule_parse_value_one (e"ABCD1234", ABCD1234, 0) */
/* test_udev_rule_parse_value_one (ei"\\ABCD1234", \ABCD1234, 0) */
/* test_udev_rule_parse_value_one (ie"\\ABCD1234", \ABCD1234, 0) */
/* test_udev_rule_parse_value_one (i, (null), -22) */
/* test_udev_rule_parse_value_one (ee"", (null), -22) */
/* test_udev_rule_parse_value_one (iei"", (null), -22) */
/* test_udev_rule_parse_value_one (a"", (null), -22) */
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

<a id="on-774"></a>

## 774. test-udev-spawn · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-udev-spawn
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_event_spawn_cat(yes) */
lo: Found callout binary: "/usr/sbin/cat".
lo: Starting '/usr/sbin/cat /sys/class/net/lo/uevent'
Skipping PR_SET_MM, as we don't have privileges.
Successfully forked off '(spawn)' as PID 3238.
lo: '/usr/sbin/cat /sys/class/net/lo/uevent'(out) 'INTERFACE=lo'
lo: '/usr/sbin/cat /sys/class/net/lo/uevent'(out) 'IFINDEX=1'
lo: Process '/usr/sbin/cat /sys/class/net/lo/uevent' succeeded.
/* test_event_spawn_cat(no) */
lo: Found callout binary: "/usr/sbin/cat".
lo: Starting '/usr/sbin/cat /sys/class/net/lo/uevent'
Successfully forked off '(spawn)' as PID 3239.
Skipping PR_SET_MM, as we don't have privileges.
lo: '/usr/sbin/cat /sys/class/net/lo/uevent'(out) 'INTERFACE=lo'
lo: '/usr/sbin/cat /sys/class/net/lo/uevent'(out) 'IFINDEX=1'
lo: Process '/usr/sbin/cat /sys/class/net/lo/uevent' succeeded.
/* test_event_spawn_cat(yes) */
lo: Found callout binary: "/usr/sbin/cat".
lo: Starting '/usr/sbin/cat /sys/class/net/lo/uevent'
Successfully forked off '(spawn)' as PID 3240.
Skipping PR_SET_MM, as we don't have privileges.
lo: Truncating stdout of '/usr/sbin/cat /sys/class/net/lo/uevent' up to 4 byte.
lo: '/usr/sbin/cat /sys/class/net/lo/uevent'(out) 'INTE'
lo: '/usr/sbin/cat /sys/class/net/lo/uevent'(out) 'FACE=lo'
lo: '/usr/sbin/cat /sys/class/net/lo/uevent'(out) 'IFINDEX=1'
lo: Process '/usr/sbin/cat /sys/class/net/lo/uevent' succeeded.
/* test_event_spawn_cat(no) */
lo: Found callout binary: "/usr/sbin/cat".
lo: Starting '/usr/sbin/cat /sys/class/net/lo/uevent'
Successfully forked off '(spawn)' as PID 3241.
Skipping PR_SET_MM, as we don't have privileges.
lo: Truncating stdout of '/usr/sbin/cat /sys/class/net/lo/uevent' up to 4 byte.
lo: '/usr/sbin/cat /sys/class/net/lo/uevent'(out) 'INTE'
lo: '/usr/sbin/cat /sys/class/net/lo/uevent'(out) 'FACE=lo'
lo: '/usr/sbin/cat /sys/class/net/lo/uevent'(out) 'IFINDEX=1'
lo: Process '/usr/sbin/cat /sys/class/net/lo/uevent' succeeded.
/* test_event_spawn_self(test1, yes) */
lo: Found callout binary: "/usr/lib/systemd/tests/unit-tests/test-udev-spawn".
lo: Starting ''/usr/lib/systemd/tests/unit-tests/test-udev-spawn' test1'
Successfully forked off '(spawn)' as PID 3242.
Skipping PR_SET_MM, as we don't have privileges.
lo: ''/usr/lib/systemd/tests/unit-tests/test-udev-spawn' test1'(err) 'ccc'
lo: ''/usr/lib/systemd/tests/unit-tests/test-udev-spawn' test1'(err) 'ddd'
lo: ''/usr/lib/systemd/tests/unit-tests/test-udev-spawn' test1'(out) 'aaa'
lo: ''/usr/lib/systemd/tests/unit-tests/test-udev-spawn' test1'(out) 'bbb'
lo: Process ''/usr/lib/systemd/tests/unit-tests/test-udev-spawn' test1' succeeded.
/* test_event_spawn_self(test1, no) */
lo: Found callout binary: "/usr/lib/systemd/tests/unit-tests/test-udev-spawn".
lo: Starting ''/usr/lib/systemd/tests/unit-tests/test-udev-spawn' test1'
Successfully forked off '(spawn)' as PID 3243.
Skipping PR_SET_MM, as we don't have privileges.
lo: ''/usr/lib/systemd/tests/unit-tests/test-udev-spawn' test1'(err) 'ccc'
lo: ''/usr/lib/systemd/tests/unit-tests/test-udev-spawn' test1'(err) 'ddd'
lo: ''/usr/lib/systemd/tests/unit-tests/test-udev-spawn' test1'(out) 'aaa'
lo: ''/usr/lib/systemd/tests/unit-tests/test-udev-spawn' test1'(out) 'bbb'
lo: Process ''/usr/lib/systemd/tests/unit-tests/test-udev-spawn' test1' succeeded.
/* test_event_spawn_self(test2, yes) */
lo: Found callout binary: "/usr/lib/systemd/tests/unit-tests/test-udev-spawn".
lo: Starting ''/usr/lib/systemd/tests/unit-tests/test-udev-spawn' test2'
Successfully forked off '(spawn)' as PID 3244.
Skipping PR_SET_MM, as we don't have privileges.
lo: ''/usr/lib/systemd/tests/unit-tests/test-udev-spawn' test2'(err) 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
lo: ''/usr/lib/systemd/tests/unit-tests/test-udev-spawn' test2'(out) 'aaa'
lo: ''/usr/lib/systemd/tests/unit-tests/test-udev-spawn' test2'(out) 'bbb'
lo: ''/usr/lib/systemd/tests/unit-tests/test-udev-spawn' test2'(err) 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
lo: ''/usr/lib/systemd/tests/unit-tests/test-udev-spawn' test2'(err) 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
lo: ''/usr/lib/systemd/tests/unit-tests/test-udev-spawn' test2'(err) 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
lo: ''/usr/lib/systemd/tests/unit-tests/test-udev-spawn' test2'(err) 'aaa'
lo: Process ''/usr/lib/systemd/tests/unit-tests/test-udev-spawn' test2' succeeded.
/* test_event_spawn_self(test2, no) */
lo: Found callout binary: "/usr/lib/systemd/tests/unit-tests/test-udev-spawn".
lo: Starting ''/usr/lib/systemd/tests/unit-tests/test-udev-spawn' test2'
Successfully forked off '(spawn)' as PID 3245.
Skipping PR_SET_MM, as we don't have privileges.
lo: ''/usr/lib/systemd/tests/unit-tests/test-udev-spawn' test2'(err) 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
lo: ''/usr/lib/systemd/tests/unit-tests/test-udev-spawn' test2'(err) 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
lo: ''/usr/lib/systemd/tests/unit-tests/test-udev-spawn' test2'(err) 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
lo: ''/usr/lib/systemd/tests/unit-tests/test-udev-spawn' test2'(err) 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
lo: ''/usr/lib/systemd/tests/unit-tests/test-udev-spawn' test2'(err) 'aaa'
lo: ''/usr/lib/systemd/tests/unit-tests/test-udev-spawn' test2'(out) 'aaa'
lo: ''/usr/lib/systemd/tests/unit-tests/test-udev-spawn' test2'(out) 'bbb'
lo: Process ''/usr/lib/systemd/tests/unit-tests/test-udev-spawn' test2' succeeded.
INTERFACE=lo
IFINDEX=1
INTERFACE=lo
IFINDEX=1
INTE
INTE
aaa
bbb
aaa
bbb
aaa
bbb
aaa
bbb
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

<a id="on-775"></a>

## 775. test-udev-util · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-udev-util
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_udev_replace_whitespace_not_nul_terminated */
/* test_udev_replace_whitespace */
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

<a id="on-777"></a>

## 777. test-uid-classification · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-uid-classification
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_gid_is_system */
gid_is_system(0) = yes
gid_is_system(999) = yes
gid_is_system(0) = yes
/* test_uid_is_system */
uid_is_system(0) = yes
uid_is_system(999) = yes
uid_is_system(0) = yes
/* test_acquire_ugid_allocation_range */
system_alloc_uid_min=1
system_uid_max=999
system_alloc_gid_min=1
system_gid_max=999
/* test_read_login_defs */
/* test_read_login_defs_one("/dev/null") */
system_alloc_uid_min=1
system_uid_max=999
system_alloc_gid_min=1
system_gid_max=999
/* test_read_login_defs_one("/etc/login.defs") */
system_alloc_uid_min=1
system_uid_max=999
system_alloc_gid_min=1
system_gid_max=999
/* test_read_login_defs_one("<custom>") */
system_alloc_uid_min=1
system_uid_max=999
system_alloc_gid_min=1
system_gid_max=999
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

<a id="on-778"></a>

## 778. test-uid-range · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-uid-range
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_uid_range_translate */
/* test_uid_range_remove */
/* test_uid_range_copy */
/* test_uid_range_partition */
/* test_uid_range_clip */
/* test_uid_range_coalesce */
/* test_load_userns */
/* test_uid_range */
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

<a id="on-779"></a>

## 779. test-umask-util · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-umask-util
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

<a id="on-780"></a>

## 780. test-umount · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-umount
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_swap_list */
/* test_swap_list_one("/proc/swaps") */
Loaded shared library 'libmount.so.1' via dlopen().
path=/dev/zram0
/* test_swap_list_one("/test-umount/example.swaps") */
Reading /usr/lib/systemd/tests/unit-tests/systemd-runtest.env failed, ignoring: No such file or directory
path=/some/swapfile
path=/dev/dm-2
/* test_mount_points_list */
/* test_mount_points_list_one("/proc/self/mountinfo") */
Found container virtualization podman.
path=/ o= f=0x0 try-ro=no
path=/etc/hostname o= f=0x0 try-ro=no
path=/run/secrets o= f=0x0 try-ro=no
path=/run/.containerenv o= f=0x0 try-ro=no
path=/etc/hosts o= f=0x0 try-ro=no
path=/etc/resolv.conf o= f=0x0 try-ro=no
path=/run/podman-init o= f=0x0 try-ro=no
path=/bundle o= f=0x0 try-ro=no
path=/evidence o= f=0x0 try-ro=no
/* test_mount_points_list_one("/test-umount/empty.mountinfo") */
/* test_mount_points_list_one("/test-umount/garbled.mountinfo") */
path=/one-good-entry o= f=0x0 try-ro=no
/* test_mount_points_list_one("/test-umount/rhbug-1554943.mountinfo") */
path=/run/user/0 o= f=0x0 try-ro=no
path=/run/user/4500 o= f=0x0 try-ro=no
path=/run/user/4503 o= f=0x0 try-ro=no
path=/run/user/5000 o= f=0x0 try-ro=no
path=/run/user/48 o= f=0x0 try-ro=no
path=/mnt/raid10 o= f=0x0 try-ro=no
path=/Volumes/dune/builduser/rpmbuild/PHP-PGO/logs o= f=0x0 try-ro=no
path=/home/builduser/rpmbuild/PHP-PGO/logs o= f=0x0 try-ro=no
path=/boot o= f=0x0 try-ro=no
path=/usr/local/sftp-homes/flow/cms o= f=0x0 try-ro=no
path=/Volumes/dune/www-servers/cms/cms/logs o= f=0x0 try-ro=no
path=/tmp o= f=0x0 try-ro=no
path=/Volumes/dune/www-servers/autotest o= f=0x0 try-ro=no
path=/Volumes/dune/www-servers/cms/cms/temp o= f=0x0 try-ro=no
path=/var/tmp o= f=0x0 try-ro=no
path=/Volumes/dune/mysql_data/autotest o= f=0x0 try-ro=no
path=/home/builduser o= f=0x0 try-ro=no
path=/Volumes/dune o= f=0x0 try-ro=no
path=/usr/share/mysql-test/var o= f=0x0 try-ro=no
path=/var/www/sessiondata o= f=0x0 try-ro=no
path=/ o= f=0x0 try-ro=no
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

<a id="on-781"></a>

## 781. test-unaligned · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-unaligned
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_ne */
/* test_le */
/* test_be */
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

<a id="on-782"></a>

## 782. test-unit-file · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-unit-file
```

<details>
<summary>Command output · exit 0 · excerpt</summary>

[Full output (.gz)](../output/x86_64-on-782.log.gz)

```text
/* test_runlevel_to_target */
/* test_unit_file_remove_from_name_map */
/* test_unit_file_remove_from_name_map_trail(trial=0) */
unit_file_build_name_map: normal unit file: /usr/lib/systemd/system/rpmconfigcheck.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/system/dnf5-automatic.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/system/dnf5-automatic.timer
unit_file_build_name_map: normal unit file: /usr/lib/systemd/system/dnf5-makecache.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/system/dnf5-makecache.timer
unit_file_build_name_map: normal unit file: /usr/lib/systemd/system/dnf5-offline-transaction-cleanup.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/system/dnf5-offline-transaction.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/system/systemd-sysusers.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/system/audit-rules.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/system/auditd.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/system/dbus-broker.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/system/pam_namespace.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/system/lastlog2-import.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/system/basic.target
unit_file_build_name_map: normal unit file: /usr/lib/systemd/system/blockdev@.target
unit_file_build_name_map: normal unit file: /usr/lib/systemd/system/bluetooth.target
unit_file_build_name_map: normal unit file: /usr/lib/systemd/system/boot-complete.target
unit_file_build_name_map: normal unit file: /usr/lib/systemd/system/breakpoint-pre-basic.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/system/breakpoint-pre-mount.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/system/breakpoint-pre-switch-root.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/system/breakpoint-pre-udev.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/system/capsule.slice
unit_file_build_name_map: normal unit file: /usr/lib/systemd/system/capsule@.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/system/clonesetup.target
unit_file_build_name_map: normal unit file: /usr/lib/systemd/system/console-getty.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/system/container-getty@.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/system/cryptsetup-pre.target
unit_file_build_name_map: normal unit file: /usr/lib/systemd/system/cryptsetup.target
unit_file_build_name_map: normal unit file: /usr/lib/systemd/system/debug-shell.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/system/dev-hugepages.mount
unit_file_build_name_map: normal unit file: /usr/lib/systemd/system/dev-mqueue.mount
unit_file_build_name_map: normal unit file: /usr/lib/systemd/system/emergency.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/system/emergency.target
unit_file_build_name_map: normal unit file: /usr/lib/systemd/system/exit.target
unit_file_build_name_map: normal unit file: /usr/lib/systemd/system/factory-reset-now.target
unit_file_build_name_map: normal unit file: /usr/lib/systemd/system/factory-reset.target

[... output omitted ...]

aliases: pam_namespace.service ← pam_namespace.service
aliases: console-getty.service ← console-getty.service
aliases: remote-veritysetup.target ← remote-veritysetup.target
aliases: systemd-ask-password@.service ← systemd-ask-password@.service
aliases: systemd-storage-block@.service ← systemd-storage-block@.service
aliases: audit-rules.service ← audit-rules.service
aliases: systemd-rfkill.socket ← systemd-rfkill.socket
aliases: systemd-portabled.service ← dbus-org.freedesktop.portable1.service, systemd-portabled.service
aliases: systemd-binfmt.service ← systemd-binfmt.service
aliases: systemd-sysext@.service ← systemd-sysext@.service
aliases: imports-pre.target ← imports-pre.target
aliases: systemd-cryptenroll.socket ← systemd-cryptenroll.socket
aliases: systemd-report-basic@.service ← systemd-report-basic@.service
aliases: systemd-user-sessions.service ← systemd-user-sessions.service
aliases: systemd-sysupdate.socket ← systemd-sysupdate.socket
aliases: systemd-kexec.service ← systemd-kexec.service
aliases: systemd-mountfsd.socket ← systemd-mountfsd.socket
aliases: systemd-imds-early-network.service ← systemd-imds-early-network.service
aliases: breakpoint-pre-basic.service ← breakpoint-pre-basic.service
aliases: systemd-hostnamed.socket ← systemd-hostnamed.socket
aliases: network-online.target ← network-online.target
aliases: systemd-vmspawn@.service ← systemd-vmspawn@.service
aliases: usb-gadget.target ← usb-gadget.target
aliases: debug-shell.service ← debug-shell.service
aliases: user@.service ← user@.service
aliases: systemd-fsck@.service ← systemd-fsck@.service
aliases: systemd-report-sign-plain@.service ← systemd-report-sign-plain@.service
aliases: factory-reset-now.target ← factory-reset-now.target
aliases: dev-hugepages.mount ← dev-hugepages.mount
aliases: systemd-tmpfiles-setup-dev.service ← systemd-tmpfiles-setup-dev.service
aliases: systemd-networkd.service ← dbus-org.freedesktop.network1.service, systemd-networkd.service
aliases: systemd-sysupdate-reboot.timer ← systemd-sysupdate-reboot.timer
aliases: systemd-rfkill.service ← systemd-rfkill.service
aliases: systemd-journal-flush.service ← systemd-journal-flush.service
aliases: poweroff.target ← runlevel0.target, poweroff.target
aliases: systemd-coredump-register.service ← systemd-coredump-register.service
Last modification time: --- XXXX-XX-XX XX:XX:XX
Cache rebuild skipped based on mtime.
/* test_unit_validate_alias_symlink_and_warn */
/path/a.service: symlink target "b.socket" has incompatible suffix, rejecting.
/path/a.service points to "b.foobar" which is not a valid unit name: Invalid cross-device link
/path/a@.service: symlink target "b@.socket" has incompatible suffix, rejecting.
/path/a@XXX.service: unit symlink target "b@YYY.service" instance name doesn't match, rejecting.
/path/a@XXX.service: unit symlink target "b@YYY.socket" instance name doesn't match, rejecting.
/path/a@.service: symlink target name type "b@YYY.service" does not match source, rejecting.
/path/a@.service: symlink target name type "b.service" does not match source, rejecting.
/path/a.service: symlink target name type "b@.service" does not match source, rejecting.
/path/a@.slice: symlinks are not allowed for units of this type, rejecting.
/path/a.slice: symlinks are not allowed for units of this type, rejecting.
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

<a id="on-784"></a>

## 784. test-unit-serialize · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-unit-serialize
```

<details>
<summary>Command output · exit 0</summary>

```text
Bus n/a: changing state UNSET → OPENING
sd-bus: starting bus by connecting to /tmp/tester/private-system-bus...
Bus n/a: changing state OPENING → AUTHENTICATING
Bus n/a: changing state AUTHENTICATING → HELLO
Sent message type=method_call sender=n/a destination=org.freedesktop.DBus path=/org/freedesktop/DBus interface=org.freedesktop.DBus member=Hello cookie=1 reply_cookie=0 signature=n/a error-name=n/a error-message=n/a
Sent message type=method_call sender=n/a destination=org.freedesktop.DBus path=/org/freedesktop/DBus interface=org.freedesktop.DBus member=AddMatch cookie=2 reply_cookie=0 signature=s error-name=n/a error-message=n/a
Got message type=method_return sender=org.freedesktop.DBus destination=:1.18 path=n/a interface=n/a member=n/a  cookie=1 reply_cookie=1 signature=s error-name=n/a error-message=n/a
Bus n/a: changing state HELLO → RUNNING
Sent message type=method_call sender=n/a destination=org.freedesktop.systemd1 path=/org/freedesktop/systemd1 interface=org.freedesktop.systemd1.Manager member=StartTransientUnit cookie=3 reply_cookie=0 signature=ssa(sv)a(sa(sv)) error-name=n/a error-message=n/a
Got message type=error sender=org.freedesktop.DBus destination=:1.18 path=n/a interface=n/a member=n/a  cookie=4 reply_cookie=3 signature=s error-name=org.freedesktop.DBus.Error.Spawn.PermissionsInvalid error-message=The permission of the setuid helper is not correct
Failed to start transient scope unit: The permission of the setuid helper is not correct
Bus n/a: changing state RUNNING → CLOSED
Couldn't allocate a scope unit for this test, proceeding without.
/* test_deserialize_exec_command */
Using systemd-executor binary /usr/lib/systemd/systemd-executor.
test.service: Current command vanished from the unit file, execution of the command list won't be resumed.
[ExecStart 0 /bin/sh "sh" "-e" "-x" "-c" "systemctl --state=failed --no-legend --no-pager >/failed ; systemctl daemon-reload ; echo OK >/testok"] → 0 (expected: 0)
test.service: Current command vanished from the unit file, execution of the command list won't be resumed.
[ExecStart 0 sh "sh" "-e" "-x" "-c" "systemctl --state=failed --no-legend --no-pager >/failed ; systemctl daemon-reload ; echo OK >/testok"] → 0 (expected: 0)
test.service: Current command vanished from the unit file, execution of the command list won't be resumed.
[ExecStart 0 /bin/sh "sh" "-e" "-x" "-c" "systemctl --state=failed --no-legend --no-pager >/failed ; systemctl daemon-reload ; echo OK >/testok"] → 0 (expected: 0)
test.service: Current command vanished from the unit file, execution of the command list won't be resumed.
[ExecStart 0 sh "sh" "-e" "-x" "-c" "systemctl --state=failed --no-legend --no-pager >/failed ; systemctl daemon-reload ; echo OK >/testok"] → 0 (expected: 0)
test.service: Current command vanished from the unit file, execution of the command list won't be resumed.
[ExecStart 0 /bin/sh "sh"] → 0 (expected: 0)
[ExecStart 0 /no/command ] → -22 (expected: -22)
[ExecStart 0 /bad/quote "] → -22 (expected: -22)
[ExecStart s /bad/id x y z] → -22 (expected: -22)
[ExecStart 11] → -22 (expected: -22)
[ExecWhat 11 /a/b c d e] → -22 (expected: -22)
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

<a id="on-785"></a>

## 785. test-user-record · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-user-record
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_self_changes */
/* test_shell_validation */
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

<a id="on-786"></a>

## 786. test-user-record-nss · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-user-record-nss
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_nss_user_alias_fuzzy_match */
/* test_nss_user_null_alias_noop */
/* test_nss_user_alias_same_as_canonical_noop */
/* test_nss_user_alias_realm */
/* test_nss_user_invalid_alias */
/* test_nss_user_alias */
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

<a id="on-787"></a>

## 787. test-user-util · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-user-util
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_lookup_groups_in_files */
/* test_lookup_grent_in_files */
/* test_lookup_pwent_in_files */
/* test_mangle_gecos */
/* test_parse_uid_range */
/* test_gid_lists_ops */
/* test_in_gid */
/* test_get_group_creds */
/* test_get_group_creds_one("root", "root", 0) */
→ "root", 0: Success
/* test_get_group_creds_one("0", "root", 0) */
→ "root", 0: Success
/* test_get_group_creds_one("nobody", "nobody", 65534) */
→ "nobody", 65534: Success
/* test_get_group_creds_one("65534", "nobody", 65534) */
→ "nobody", 65534: Success
/* test_get_user_creds */
/* test_get_user_creds_one("root", "root", 0, 0, "/root", "/bin/bash") */
got "root", 0, 0, "/root", "/bin/bash": Success
/* test_get_user_creds_one("0", "root", 0, 0, "/root", "/bin/bash") */
got "root", 0, 0, "/root", "/bin/bash": Success
/* test_get_user_creds_one("nobody", "nobody", 65534, 65534, "/", "/usr/bin/nologin") */
got "nobody", 65534, 65534, "/", "/usr/bin/nologin": Success
/* test_get_user_creds_one("65534", "nobody", 65534, 65534, "/", "/usr/bin/nologin") */
got "nobody", 65534, 65534, "/", "/usr/bin/nologin": Success
/* test_valid_shell */
/* test_valid_home */
/* test_valid_gecos */
/* test_valid_user_group_name_or_numeric */
/* test_valid_user_group_name_or_numeric_relaxed */
/* test_valid_user_group_name */
/* test_valid_user_group_name_relaxed */
/* test_uid_ptr */
/* test_parse_uid */
/* test_gid_to_name */
/* test_gid_to_name_one(0, "root") */
/* test_gid_to_name_one(65534, "nobody") */
/* test_gid_to_name_one(65535, "65535") */
/* test_gid_to_name_one(4294967295, "4294967295") */
/* test_uid_to_name */
/* test_uid_to_name_one(0, "root") */
/* test_uid_to_name_one(65534, "nobody") */
/* test_uid_to_name_one(65535, "65535") */
/* test_uid_to_name_one(4294967295, "4294967295") */
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

<a id="on-788"></a>

## 788. test-utf8 · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-utf8
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_utf8_last_length */
/* test_utf8_to_utf16 */
/* test_utf8_console_width */
/* test_utf8_char_console_width */
/* test_utf8_n_codepoints */
/* test_utf16_to_utf8 */
/* test_utf8_escape_non_printable_full_ellipsis */
/* test_utf8_escape_non_printable_full */
/* test_utf8_escape_non_printable */
/* test_utf8_escape_invalid */
/* test_utf8_encoded_valid_unichar */
/* test_utf8_to_ascii */
/* test_ascii_is_valid_n */
/* test_ascii_is_valid */
/* test_utf8_is_valid */
/* test_utf8_n_is_valid */
/* test_utf8_is_printable */
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

<a id="on-789"></a>

## 789. test-utmp · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-utmp
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_dump_run_utmp */
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

<a id="on-790"></a>

## 790. test-varlink · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-varlink
```

<details>
<summary>Command output · exit 0 · excerpt</summary>

[Full output (.gz)](../output/x86_64-on-790.log.gz)

```text
/* test_upgrade_pipelining */
upgrade-pipelining-client: Scheduling fiber
upgrade-pipelining-client: Fiber suspended execution
upgrade-pipelining-server: New incoming connection.
upgrade-pipelining-server-7-7: Setting state idle-server
upgrade-pipelining-server-7-7: Received message: {"method":"io.test.Upgrade","upgrade":true}
upgrade-pipelining-server-7-7: Changing state idle-server → processing-method-upgrade
upgrade-pipelining-server-7-7: No interface description defined for method 'io.test.Upgrade', not validating.
upgrade-pipelining-server-7-7: Changing state processing-method-upgrade → pending-method-upgrade
io.test.Upgrade: Scheduling fiber
io.test.Upgrade: upgrade-pipelining-server-7-7: Sending message: {}
io.test.Upgrade: upgrade-pipelining-server-7-7: Changing state pending-method-upgrade → upgrading
io.test.Upgrade: upgrade-pipelining-server-7-7: Changing state upgrading → disconnected
io.test.Upgrade: Fiber finished executing
upgrade-pipelining-client: Scheduling fiber
upgrade-pipelining-client: Fiber finished executing
/* test_upgrade */
upgrade-client: Scheduling fiber
upgrade-client: varlink: Setting state idle-client
upgrade-client: upgrade-client: Sending message: {"method":"io.test.Upgrade","upgrade":true}
upgrade-client: upgrade-client: Changing state idle-client → calling
upgrade-client: Fiber suspended execution
upgrade-server: New incoming connection.
upgrade-server-8-8: Setting state idle-server
upgrade-server-8-8: Received message: {"method":"io.test.Upgrade","upgrade":true}
upgrade-server-8-8: Changing state idle-server → processing-method-upgrade
upgrade-server-8-8: No interface description defined for method 'io.test.Upgrade', not validating.
upgrade-server-8-8: Changing state processing-method-upgrade → pending-method-upgrade
io.test.Upgrade: Scheduling fiber
io.test.Upgrade: upgrade-server-8-8: Sending message: {}
io.test.Upgrade: upgrade-server-8-8: Changing state pending-method-upgrade → upgrading
io.test.Upgrade: upgrade-server-8-8: Changing state upgrading → disconnected
io.test.Upgrade: Fiber suspended execution
upgrade-client: Scheduling fiber
upgrade-client: upgrade-client: Received message: {}
upgrade-client: upgrade-client: Changing state calling → called
upgrade-client: upgrade-client: Changing state called → disconnected
upgrade-client: Fiber suspended execution
io.test.Upgrade: Scheduling fiber
io.test.Upgrade: Fiber finished executing
upgrade-client: Scheduling fiber
upgrade-client: varlink: Setting state idle-client
upgrade-client: no-upgrade-client: Sending message: {"method":"io.test.UpgradeWithoutFlag"}
upgrade-client: no-upgrade-client: Changing state idle-client → calling
upgrade-client: Fiber suspended execution
upgrade-server: New incoming connection.
upgrade-server-10-10: Setting state idle-server
upgrade-server-10-10: Received message: {"method":"io.test.UpgradeWithoutFlag"}
upgrade-server-10-10: Changing state idle-server → processing-method
upgrade-server-10-10: No interface description defined for method 'io.test.UpgradeWithoutFlag', not validating.
upgrade-server-10-10: Method call did not request a protocol upgrade.
upgrade-server-10-10: Sending message: {}
upgrade-server-10-10: Changing state processing-method → processed-method
upgrade-server-10-10: Changing state processed-method → idle-server
upgrade-client: Scheduling fiber

[... output omitted ...]

varlink-17-17: Changing state processed-method → idle-server
execute-dir-client: Scheduling fiber
execute-dir-client: /tmp/varlink-execdir-2v8bUB/alpha: Received message: {"parameters":{"name":"alpha"}}
execute-dir-client: /tmp/varlink-execdir-2v8bUB/gamma: Received message: {"parameters":{"name":"gamma"}}
execute-dir-client: /tmp/varlink-execdir-2v8bUB/beta: Received message: {"parameters":{"name":"beta"}}
execute-dir-client: /tmp/varlink-execdir-2v8bUB/alpha: Changing state awaiting-reply → processing-reply
execute-dir-client: /tmp/varlink-execdir-2v8bUB/alpha: Changing state processing-reply → idle-client
execute-dir-client: /tmp/varlink-execdir-2v8bUB/alpha: Changing state idle-client → disconnected
execute-dir-client: /tmp/varlink-execdir-2v8bUB/gamma: Changing state awaiting-reply → processing-reply
execute-dir-client: /tmp/varlink-execdir-2v8bUB/gamma: Changing state processing-reply → idle-client
execute-dir-client: /tmp/varlink-execdir-2v8bUB/gamma: Changing state idle-client → disconnected
execute-dir-client: /tmp/varlink-execdir-2v8bUB/beta: Changing state awaiting-reply → processing-reply
execute-dir-client: /tmp/varlink-execdir-2v8bUB/beta: Changing state processing-reply → idle-client
execute-dir-client: /tmp/varlink-execdir-2v8bUB/beta: Changing state idle-client → disconnected
execute-dir-client: Failed to open '/tmp/varlink-execdir-2v8bUB/does-not-exist': No such file or directory
execute-dir-client: Fiber finished executing
varlink-14-14: Changing state idle-server → disconnected
varlink-17-17: Changing state idle-server → disconnected
varlink-16-16: Changing state idle-server → disconnected
/* test_respond_upgrade */
respond-upgrade-client: Scheduling fiber
respond-upgrade-client: varlink: Setting state idle-client
respond-upgrade-client: respond-upgrade-client: Sending message: {"method":"io.test.RespondUpgrade","upgrade":true}
respond-upgrade-client: respond-upgrade-client: Changing state idle-client → calling
respond-upgrade-client: Fiber suspended execution
respond-upgrade-server: New incoming connection.
respond-upgrade-server-8-8: Setting state idle-server
respond-upgrade-server-8-8: Received message: {"method":"io.test.RespondUpgrade","upgrade":true}
respond-upgrade-server-8-8: Changing state idle-server → processing-method-upgrade
respond-upgrade-server-8-8: No interface description defined for method 'io.test.RespondUpgrade', not validating.
respond-upgrade-server-8-8: Sending message: {"parameters":{"greeting":"aloha"}}
respond-upgrade-server-8-8: Changing state processing-method-upgrade → processed-method-upgrade
respond-upgrade-server-8-8: Changing state processed-method-upgrade → upgrading
respond-upgrade-server-8-8: Changing state upgrading → disconnected
respond-upgrade-client: Scheduling fiber
respond-upgrade-client: respond-upgrade-client: Received message: {"parameters":{"greeting":"aloha"}}
respond-upgrade-client: respond-upgrade-client: Changing state calling → called
respond-upgrade-client: respond-upgrade-client: Changing state called → disconnected
respond-upgrade-client: Fiber suspended execution
respond-upgrade-io: Scheduling fiber
respond-upgrade-io: Fiber finished executing
respond-upgrade-client: Scheduling fiber
respond-upgrade-client: respond-upgrade-client: Not connected.
respond-upgrade-client: Fiber finished executing
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

<a id="on-791"></a>

## 791. test-varlink-idl · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-varlink-idl
```

<details>
<summary>Command output · exit 0 · excerpt · escaped or normalized</summary>

[Full output (.gz)](../output/x86_64-on-791.log.gz)

```text
/* test_reply_continues_without_more_flag */
/* test_reply_continues_with_more_flag */
/* test_null_map_element */
Varlink-IDL: Field 'm' element is null, refusing.
/* test_null_array_element */
Varlink-IDL: Field 'arr' element is null, refusing.
/* test_any */
Varlink-IDL: Mandatory field 'foo3' is null or missing on object, refusing.
/* test_enums_idl */
'type1' found in 'BootEntryType': yes
'type2' found in 'BootEntryType': yes
'loader' found in 'BootEntryType': yes
'auto' found in 'BootEntryType': yes
'type1' of 'BootEntryType' translates: yes
'type2' of 'BootEntryType' translates: yes
'loader' of 'BootEntryType' translates: yes
'auto' of 'BootEntryType' translates: yes
'esp' found in 'BootEntrySource': yes
'xbootldr' found in 'BootEntrySource': yes
'root' found in 'PartitionDesignator': yes
'usr' found in 'PartitionDesignator': yes
'home' found in 'PartitionDesignator': yes
'srv' found in 'PartitionDesignator': yes
'esp' found in 'PartitionDesignator': yes
'xbootldr' found in 'PartitionDesignator': yes
'swap' found in 'PartitionDesignator': yes
'root_verity' found in 'PartitionDesignator': yes
'usr_verity' found in 'PartitionDesignator': yes
'root_verity_sig' found in 'PartitionDesignator': yes
'usr_verity_sig' found in 'PartitionDesignator': yes
'tmp' found in 'PartitionDesignator': yes
'var' found in 'PartitionDesignator': yes
'root' of 'PartitionDesignator' translates: yes
'usr' of 'PartitionDesignator' translates: yes
'home' of 'PartitionDesignator' translates: yes
'srv' of 'PartitionDesignator' translates: yes
'esp' of 'PartitionDesignator' translates: yes
'xbootldr' of 'PartitionDesignator' translates: yes
'swap' of 'PartitionDesignator' translates: yes
'root_verity' of 'PartitionDesignator' translates: yes
'usr_verity' of 'PartitionDesignator' translates: yes
'root_verity_sig' of 'PartitionDesignator' translates: yes
'usr_verity_sig' of 'PartitionDesignator' translates: yes
'tmp' of 'PartitionDesignator' translates: yes
'var' of 'PartitionDesignator' translates: yes
'off' found in 'LinkAddressState': yes
'degraded' found in 'LinkAddressState': yes
'routable' found in 'LinkAddressState': yes
'off' of 'LinkAddressState' translates: yes
'degraded' of 'LinkAddressState' translates: yes
'routable' of 'LinkAddressState' translates: yes
'off' found in 'LinkAddressState': yes
'degraded' found in 'LinkAddressState': yes
'routable' found in 'LinkAddressState': yes
'offline' found in 'LinkOnlineState': yes
'partial' found in 'LinkOnlineState': yes
'online' found in 'LinkOnlineState': yes
'offline' of 'LinkOnlineState' translates: yes
'partial' of 'LinkOnlineState' translates: yes
'online' of 'LinkOnlineState' translates: yes
'offline' found in 'LinkOnlineState': yes
'partial' found in 'LinkOnlineState': yes
'online' found in 'LinkOnlineState': yes
'any' found in 'LinkRequiredAddressFamily': yes
'ipv4' found in 'LinkRequiredAddressFamily': yes
'ipv6' found in 'LinkRequiredAddressFamily': yes
'both' found in 'LinkRequiredAddressFamily': yes
'any' of 'LinkRequiredAddressFamily' translates: yes
'ipv4' of 'LinkRequiredAddressFamily' translates: yes
'ipv6' of 'LinkRequiredAddressFamily' translates: yes
'both' of 'LinkRequiredAddressFamily' translates: yes
'any' found in 'LinkRequiredAddressFamily': yes
'ipv4' found in 'LinkRequiredAddressFamily': yes
'ipv6' found in 'LinkRequiredAddressFamily': yes

[... output omitted ...]

	\x1b[0;38:5:245m# miepf\x1b[0m
	\x1b[0mx\x1b[0m: \x1b[0;1;34mint\x1b[0m
)

\x1b[0;1;32mtype \x1b[0mStructTest\x1b[0m(
	\x1b[0mbbb\x1b[0m: \x1b[0;1;34mbool\x1b[0m,
	\x1b[0mbbbn\x1b[0m: \x1b[0;1;35m?\x1b[0m\x1b[0;1;34mbool\x1b[0m,
	\x1b[0mbbba\x1b[0m: \x1b[0;1;35m[]\x1b[0m\x1b[0;1;34mbool\x1b[0m,
	\x1b[0mbbbna\x1b[0m: \x1b[0;1;35m?\x1b[0m\x1b[0;1;35m[]\x1b[0m\x1b[0;1;34mbool\x1b[0m,
	\x1b[0mbbbm\x1b[0m: \x1b[0;1;35m[\x1b[0;1;34mstring\x1b[0;1;35m]\x1b[0m\x1b[0;1;34mbool\x1b[0m,
	\x1b[0mbbbnm\x1b[0m: \x1b[0;1;35m?\x1b[0m\x1b[0;1;35m[\x1b[0;1;34mstring\x1b[0;1;35m]\x1b[0m\x1b[0;1;34mbool\x1b[0m,
	\x1b[0;38:5:245m# more from here\x1b[0m
	\x1b[0miii\x1b[0m: \x1b[0;1;34mint\x1b[0m,
	\x1b[0miiin\x1b[0m: \x1b[0;1;35m?\x1b[0m\x1b[0;1;34mint\x1b[0m,
	\x1b[0miiia\x1b[0m: \x1b[0;1;35m[]\x1b[0m\x1b[0;1;34mint\x1b[0m,
	\x1b[0miiina\x1b[0m: \x1b[0;1;35m?\x1b[0m\x1b[0;1;35m[]\x1b[0m\x1b[0;1;34mint\x1b[0m,
	\x1b[0miiim\x1b[0m: \x1b[0;1;35m[\x1b[0;1;34mstring\x1b[0;1;35m]\x1b[0m\x1b[0;1;34mint\x1b[0m,
	\x1b[0miiinm\x1b[0m: \x1b[0;1;35m?\x1b[0m\x1b[0;1;35m[\x1b[0;1;34mstring\x1b[0;1;35m]\x1b[0m\x1b[0;1;34mint\x1b[0m,
	\x1b[0mfff\x1b[0m: \x1b[0;1;34mfloat\x1b[0m,
	\x1b[0mfffn\x1b[0m: \x1b[0;1;35m?\x1b[0m\x1b[0;1;34mfloat\x1b[0m,
	\x1b[0mfffa\x1b[0m: \x1b[0;1;35m[]\x1b[0m\x1b[0;1;34mfloat\x1b[0m,
	\x1b[0mfffna\x1b[0m: \x1b[0;1;35m?\x1b[0m\x1b[0;1;35m[]\x1b[0m\x1b[0;1;34mfloat\x1b[0m,
	\x1b[0mfffm\x1b[0m: \x1b[0;1;35m[\x1b[0;1;34mstring\x1b[0;1;35m]\x1b[0m\x1b[0;1;34mfloat\x1b[0m,
	\x1b[0mfffnm\x1b[0m: \x1b[0;1;35m?\x1b[0m\x1b[0;1;35m[\x1b[0;1;34mstring\x1b[0;1;35m]\x1b[0m\x1b[0;1;34mfloat\x1b[0m,
	\x1b[0msss\x1b[0m: \x1b[0;1;34mstring\x1b[0m,
	\x1b[0msssn\x1b[0m: \x1b[0;1;35m?\x1b[0m\x1b[0;1;34mstring\x1b[0m,
	\x1b[0msssa\x1b[0m: \x1b[0;1;35m[]\x1b[0m\x1b[0;1;34mstring\x1b[0m,
	\x1b[0msssna\x1b[0m: \x1b[0;1;35m?\x1b[0m\x1b[0;1;35m[]\x1b[0m\x1b[0;1;34mstring\x1b[0m,
	\x1b[0msssm\x1b[0m: \x1b[0;1;35m[\x1b[0;1;34mstring\x1b[0;1;35m]\x1b[0m\x1b[0;1;34mstring\x1b[0m,
	\x1b[0msssnm\x1b[0m: \x1b[0;1;35m?\x1b[0m\x1b[0;1;35m[\x1b[0;1;34mstring\x1b[0;1;35m]\x1b[0m\x1b[0;1;34mstring\x1b[0m,
	\x1b[0mooo\x1b[0m: \x1b[0;1;34mobject\x1b[0m,
	\x1b[0mooon\x1b[0m: \x1b[0;1;35m?\x1b[0m\x1b[0;1;34mobject\x1b[0m,
	\x1b[0moooa\x1b[0m: \x1b[0;1;35m[]\x1b[0m\x1b[0;1;34mobject\x1b[0m,
	\x1b[0mooona\x1b[0m: \x1b[0;1;35m?\x1b[0m\x1b[0;1;35m[]\x1b[0m\x1b[0;1;34mobject\x1b[0m,
	\x1b[0mooom\x1b[0m: \x1b[0;1;35m[\x1b[0;1;34mstring\x1b[0;1;35m]\x1b[0m\x1b[0;1;34mobject\x1b[0m,
	\x1b[0mooonm\x1b[0m: \x1b[0;1;35m?\x1b[0m\x1b[0;1;35m[\x1b[0;1;34mstring\x1b[0;1;35m]\x1b[0m\x1b[0;1;34mobject\x1b[0m,
	\x1b[0maaa\x1b[0m: \x1b[0;1;34many\x1b[0m,
	\x1b[0maaan\x1b[0m: \x1b[0;1;35m?\x1b[0m\x1b[0;1;34many\x1b[0m,
	\x1b[0maaaa\x1b[0m: \x1b[0;1;35m[]\x1b[0m\x1b[0;1;34many\x1b[0m,
	\x1b[0maaana\x1b[0m: \x1b[0;1;35m?\x1b[0m\x1b[0;1;35m[]\x1b[0m\x1b[0;1;34many\x1b[0m,
	\x1b[0maaam\x1b[0m: \x1b[0;1;35m[\x1b[0;1;34mstring\x1b[0;1;35m]\x1b[0m\x1b[0;1;34many\x1b[0m,
	\x1b[0maaanm\x1b[0m: \x1b[0;1;35m?\x1b[0m\x1b[0;1;35m[\x1b[0;1;34mstring\x1b[0;1;35m]\x1b[0m\x1b[0;1;34many\x1b[0m,
	\x1b[0meee\x1b[0m: \x1b[0mEnumTest\x1b[0m,
	\x1b[0meeen\x1b[0m: \x1b[0;1;35m?\x1b[0m\x1b[0mEnumTest\x1b[0m,
	\x1b[0meeea\x1b[0m: \x1b[0;1;35m[]\x1b[0m\x1b[0mEnumTest\x1b[0m,
	\x1b[0meeena\x1b[0m: \x1b[0;1;35m?\x1b[0m\x1b[0;1;35m[]\x1b[0m\x1b[0mEnumTest\x1b[0m,
	\x1b[0meeem\x1b[0m: \x1b[0;1;35m[\x1b[0;1;34mstring\x1b[0;1;35m]\x1b[0m\x1b[0mEnumTest\x1b[0m,
	\x1b[0meeenm\x1b[0m: \x1b[0;1;35m?\x1b[0m\x1b[0;1;35m[\x1b[0;1;34mstring\x1b[0;1;35m]\x1b[0m\x1b[0mEnumTest\x1b[0m,
	\x1b[0mnnn\x1b[0m: \x1b[0mNestedStructTest\x1b[0m,
	\x1b[0mnnnn\x1b[0m: \x1b[0;1;35m?\x1b[0m\x1b[0mNestedStructTest\x1b[0m,
	\x1b[0mnnna\x1b[0m: \x1b[0;1;35m[]\x1b[0m\x1b[0mNestedStructTest\x1b[0m,
	\x1b[0mnnnna\x1b[0m: \x1b[0;1;35m?\x1b[0m\x1b[0;1;35m[]\x1b[0m\x1b[0mNestedStructTest\x1b[0m,
	\x1b[0mnnnm\x1b[0m: \x1b[0;1;35m[\x1b[0;1;34mstring\x1b[0;1;35m]\x1b[0m\x1b[0mNestedStructTest\x1b[0m,
	\x1b[0mnnnnm\x1b[0m: \x1b[0;1;35m?\x1b[0m\x1b[0;1;35m[\x1b[0;1;34mstring\x1b[0;1;35m]\x1b[0m\x1b[0mNestedStructTest\x1b[0m
)

\x1b[0;1;32mmethod \x1b[0mMethodTest\x1b[0m(
	\x1b[0mx\x1b[0m: \x1b[0;1;34mbool\x1b[0m,
	\x1b[0my\x1b[0m: \x1b[0mEnumTest\x1b[0m,
	\x1b[0mz\x1b[0m: \x1b[0mStructTest\x1b[0m
)\x1b[0;1;35m -> \x1b[0m(
	\x1b[0mx\x1b[0m: \x1b[0;1;34mbool\x1b[0m,
	\x1b[0my\x1b[0m: \x1b[0mEnumTest\x1b[0m,
	\x1b[0mz\x1b[0m: \x1b[0mStructTest\x1b[0m
)

\x1b[0;1;32merror \x1b[0mErrorTest\x1b[0m(
	\x1b[0mx\x1b[0m: \x1b[0;1;34mbool\x1b[0m,
	\x1b[0my\x1b[0m: \x1b[0mEnumTest\x1b[0m,
	\x1b[0mz\x1b[0m: \x1b[0mStructTest\x1b[0m
)
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

<a id="on-792"></a>

## 792. test-varlink-idl-job · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-varlink-idl-job
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_job_enums_idl */
'start' found in 'JobType': yes
'verify_active' found in 'JobType': yes
'stop' found in 'JobType': yes
'reload' found in 'JobType': yes
'restart' found in 'JobType': yes
'nop' found in 'JobType': yes
'try_restart' found in 'JobType': yes
'try_reload' found in 'JobType': yes
'reload_or_start' found in 'JobType': yes
'start' of 'JobType' translates: yes
'verify_active' of 'JobType' translates: yes
'stop' of 'JobType' translates: yes
'reload' of 'JobType' translates: yes
'reload_or_start' of 'JobType' translates: yes
'restart' of 'JobType' translates: yes
'try_restart' of 'JobType' translates: yes
'try_reload' of 'JobType' translates: yes
'nop' of 'JobType' translates: yes
'waiting' found in 'JobState': yes
'running' found in 'JobState': yes
'finished' found in 'JobState': yes
'waiting' of 'JobState' translates: yes
'running' of 'JobState' translates: yes
'finished' of 'JobState' translates: yes
'done' found in 'JobResult': yes
'canceled' found in 'JobResult': yes
'timeout' found in 'JobResult': yes
'failed' found in 'JobResult': yes
'dependency' found in 'JobResult': yes
'skipped' found in 'JobResult': yes
'invalid' found in 'JobResult': yes
'assert' found in 'JobResult': yes
'unsupported' found in 'JobResult': yes
'collected' found in 'JobResult': yes
'once' found in 'JobResult': yes
'frozen' found in 'JobResult': yes
'concurrency' found in 'JobResult': yes
'done' of 'JobResult' translates: yes
'canceled' of 'JobResult' translates: yes
'timeout' of 'JobResult' translates: yes
'failed' of 'JobResult' translates: yes
'dependency' of 'JobResult' translates: yes
'skipped' of 'JobResult' translates: yes
'invalid' of 'JobResult' translates: yes
'assert' of 'JobResult' translates: yes
'unsupported' of 'JobResult' translates: yes
'collected' of 'JobResult' translates: yes
'once' of 'JobResult' translates: yes
'frozen' of 'JobResult' translates: yes
'concurrency' of 'JobResult' translates: yes
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

<a id="on-793"></a>

## 793. test-varlink-idl-login · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-varlink-idl-login
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_login_enums_idl */
'unspecified' found in 'SessionType': yes
'tty' found in 'SessionType': yes
'x11' found in 'SessionType': yes
'wayland' found in 'SessionType': yes
'mir' found in 'SessionType': yes
'web' found in 'SessionType': yes
'unspecified' of 'SessionType' translates: yes
'tty' of 'SessionType' translates: yes
'x11' of 'SessionType' translates: yes
'wayland' of 'SessionType' translates: yes
'mir' of 'SessionType' translates: yes
'web' of 'SessionType' translates: yes
'user' of 'SessionClass' translates: yes
'user_early' of 'SessionClass' translates: yes
'user_incomplete' of 'SessionClass' translates: yes
'user_light' of 'SessionClass' translates: yes
'user_early_light' of 'SessionClass' translates: yes
'greeter' of 'SessionClass' translates: yes
'lock_screen' of 'SessionClass' translates: yes
'background' of 'SessionClass' translates: yes
'background_light' of 'SessionClass' translates: yes
'manager' of 'SessionClass' translates: yes
'manager_early' of 'SessionClass' translates: yes
'block' found in 'InhibitMode': yes
'block_weak' found in 'InhibitMode': yes
'delay' found in 'InhibitMode': yes
'block' of 'InhibitMode' translates: yes
'block_weak' of 'InhibitMode' translates: yes
'delay' of 'InhibitMode' translates: yes
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

<a id="on-794"></a>

## 794. test-varlink-idl-machine · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-varlink-idl-machine
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_machine_enums_idl */
'container' found in 'MachineClass': yes
'vm' found in 'MachineClass': yes
'host' found in 'MachineClass': yes
'container' of 'MachineClass' translates: yes
'vm' of 'MachineClass' translates: yes
'host' of 'MachineClass' translates: yes
'leader' found in 'KillWhom': yes
'supervisor' found in 'KillWhom': yes
'all' found in 'KillWhom': yes
'leader' of 'KillWhom' translates: yes
'supervisor' of 'KillWhom' translates: yes
'all' of 'KillWhom' translates: yes
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

<a id="on-795"></a>

## 795. test-varlink-idl-manager · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-varlink-idl-manager
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_manager_enums_idl */
'console' found in 'LogTarget': yes
'kmsg' found in 'LogTarget': yes
'journal' found in 'LogTarget': yes
'syslog' found in 'LogTarget': yes
'console_prefixed' found in 'LogTarget': yes
'journal_or_kmsg' found in 'LogTarget': yes
'syslog_or_kmsg' found in 'LogTarget': yes
'auto' found in 'LogTarget': yes
'null' found in 'LogTarget': yes
'console' of 'LogTarget' translates: yes
'kmsg' of 'LogTarget' translates: yes
'journal' of 'LogTarget' translates: yes
'syslog' of 'LogTarget' translates: yes
'console_prefixed' of 'LogTarget' translates: yes
'journal_or_kmsg' of 'LogTarget' translates: yes
'syslog_or_kmsg' of 'LogTarget' translates: yes
'auto' of 'LogTarget' translates: yes
'null' of 'LogTarget' translates: yes
'continue' found in 'OOMPolicy': yes
'stop' found in 'OOMPolicy': yes
'kill' found in 'OOMPolicy': yes
'continue' of 'OOMPolicy' translates: yes
'stop' of 'OOMPolicy' translates: yes
'kill' of 'OOMPolicy' translates: yes
'inherit' found in 'ExecOutputType': yes
'null' found in 'ExecOutputType': yes
'tty' found in 'ExecOutputType': yes
'kmsg' found in 'ExecOutputType': yes
'kmsg_console' found in 'ExecOutputType': yes
'journal' found in 'ExecOutputType': yes
'journal_console' found in 'ExecOutputType': yes
'socket' found in 'ExecOutputType': yes
'fd' found in 'ExecOutputType': yes
'file' found in 'ExecOutputType': yes
'append' found in 'ExecOutputType': yes
'truncate' found in 'ExecOutputType': yes
'no' found in 'CGroupPressureWatch': yes
'yes' found in 'CGroupPressureWatch': yes
'auto' found in 'CGroupPressureWatch': yes
'skip' found in 'CGroupPressureWatch': yes
'no' of 'CGroupPressureWatch' translates: yes
'yes' of 'CGroupPressureWatch' translates: yes
'auto' of 'CGroupPressureWatch' translates: yes
'skip' of 'CGroupPressureWatch' translates: yes
'none' found in 'EmergencyAction': yes
'exit' found in 'EmergencyAction': yes
'exit_force' found in 'EmergencyAction': yes
'reboot' found in 'EmergencyAction': yes
'reboot_force' found in 'EmergencyAction': yes
'reboot_immediate' found in 'EmergencyAction': yes
'poweroff' found in 'EmergencyAction': yes
'poweroff_force' found in 'EmergencyAction': yes
'poweroff_immediate' found in 'EmergencyAction': yes
'soft_reboot' found in 'EmergencyAction': yes
'soft_reboot_force' found in 'EmergencyAction': yes
'kexec' found in 'EmergencyAction': yes
'kexec_force' found in 'EmergencyAction': yes
'halt' found in 'EmergencyAction': yes
'halt_force' found in 'EmergencyAction': yes
'halt_immediate' found in 'EmergencyAction': yes
'none' of 'EmergencyAction' translates: yes
'exit' of 'EmergencyAction' translates: yes
'exit_force' of 'EmergencyAction' translates: yes
'reboot' of 'EmergencyAction' translates: yes
'reboot_force' of 'EmergencyAction' translates: yes
'reboot_immediate' of 'EmergencyAction' translates: yes
'poweroff' of 'EmergencyAction' translates: yes
'poweroff_force' of 'EmergencyAction' translates: yes
'poweroff_immediate' of 'EmergencyAction' translates: yes
'soft_reboot' of 'EmergencyAction' translates: yes
'soft_reboot_force' of 'EmergencyAction' translates: yes
'kexec' of 'EmergencyAction' translates: yes
'kexec_force' of 'EmergencyAction' translates: yes
'halt' of 'EmergencyAction' translates: yes
'halt_force' of 'EmergencyAction' translates: yes
'halt_immediate' of 'EmergencyAction' translates: yes
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

<a id="on-796"></a>

## 796. test-varlink-idl-unit · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-varlink-idl-unit
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_unit_enums_idl */
'null' found in 'ExecInputType': yes
'tty' found in 'ExecInputType': yes
'tty_force' found in 'ExecInputType': yes
'tty_fail' found in 'ExecInputType': yes
'socket' found in 'ExecInputType': yes
'fd' found in 'ExecInputType': yes
'data' found in 'ExecInputType': yes
'file' found in 'ExecInputType': yes
'null' of 'ExecInputType' translates: yes
'tty' of 'ExecInputType' translates: yes
'tty_force' of 'ExecInputType' translates: yes
'tty_fail' of 'ExecInputType' translates: yes
'socket' of 'ExecInputType' translates: yes
'fd' of 'ExecInputType' translates: yes
'data' of 'ExecInputType' translates: yes
'file' of 'ExecInputType' translates: yes
'inherit' found in 'ExecOutputType': yes
'null' found in 'ExecOutputType': yes
'tty' found in 'ExecOutputType': yes
'kmsg' found in 'ExecOutputType': yes
'kmsg_console' found in 'ExecOutputType': yes
'journal' found in 'ExecOutputType': yes
'journal_console' found in 'ExecOutputType': yes
'socket' found in 'ExecOutputType': yes
'fd' found in 'ExecOutputType': yes
'file' found in 'ExecOutputType': yes
'append' found in 'ExecOutputType': yes
'truncate' found in 'ExecOutputType': yes
'init' found in 'ExecUtmpMode': yes
'login' found in 'ExecUtmpMode': yes
'user' found in 'ExecUtmpMode': yes
'init' of 'ExecUtmpMode' translates: yes
'login' of 'ExecUtmpMode' translates: yes
'user' of 'ExecUtmpMode' translates: yes
'no' found in 'ExecPreserveMode': yes
'yes' found in 'ExecPreserveMode': yes
'restart' found in 'ExecPreserveMode': yes
'on_success' found in 'ExecPreserveMode': yes
'no' of 'ExecPreserveMode' translates: yes
'yes' of 'ExecPreserveMode' translates: yes
'restart' of 'ExecPreserveMode' translates: yes
'on_success' of 'ExecPreserveMode' translates: yes
'inherit' found in 'ExecKeyringMode': yes
'private' found in 'ExecKeyringMode': yes
'shared' found in 'ExecKeyringMode': yes
'inherit' of 'ExecKeyringMode' translates: yes
'private' of 'ExecKeyringMode' translates: yes
'shared' of 'ExecKeyringMode' translates: yes
'inherit' found in 'MemoryTHP': yes
'disable' found in 'MemoryTHP': yes
'madvise' found in 'MemoryTHP': yes
'system' found in 'MemoryTHP': yes
'inherit' of 'MemoryTHP' translates: yes
'disable' of 'MemoryTHP' translates: yes
'madvise' of 'MemoryTHP' translates: yes
'system' of 'MemoryTHP' translates: yes
'default' found in 'ProtectProc': yes
'noaccess' found in 'ProtectProc': yes
'invisible' found in 'ProtectProc': yes
'ptraceable' found in 'ProtectProc': yes
'default' of 'ProtectProc' translates: yes
'noaccess' of 'ProtectProc' translates: yes
'invisible' of 'ProtectProc' translates: yes
'ptraceable' of 'ProtectProc' translates: yes
'all' found in 'ProcSubset': yes
'pid' found in 'ProcSubset': yes
'all' of 'ProcSubset' translates: yes
'pid' of 'ProcSubset' translates: yes
'no' found in 'ProtectSystem': yes
'yes' found in 'ProtectSystem': yes
'full' found in 'ProtectSystem': yes
'strict' found in 'ProtectSystem': yes
'no' of 'ProtectSystem' translates: yes
'yes' of 'ProtectSystem' translates: yes
'full' of 'ProtectSystem' translates: yes
'strict' of 'ProtectSystem' translates: yes
'no' found in 'ProtectHome': yes
'yes' found in 'ProtectHome': yes
'read_only' found in 'ProtectHome': yes
'tmpfs' found in 'ProtectHome': yes
'no' of 'ProtectHome' translates: yes
'yes' of 'ProtectHome' translates: yes
'read_only' of 'ProtectHome' translates: yes
'tmpfs' of 'ProtectHome' translates: yes
'no' found in 'PrivateTmp': yes
'connected' found in 'PrivateTmp': yes
'disconnected' found in 'PrivateTmp': yes
'no' of 'PrivateTmp' translates: yes
'connected' of 'PrivateTmp' translates: yes
'disconnected' of 'PrivateTmp' translates: yes
'no' found in 'PrivateUsers': yes
'self' found in 'PrivateUsers': yes
'identity' found in 'PrivateUsers': yes
'full' found in 'PrivateUsers': yes
'managed' found in 'PrivateUsers': yes
'no' of 'PrivateUsers' translates: yes
'self' of 'PrivateUsers' translates: yes
'identity' of 'PrivateUsers' translates: yes
'full' of 'PrivateUsers' translates: yes
'managed' of 'PrivateUsers' translates: yes
'no' found in 'ProtectHostname': yes
'yes' found in 'ProtectHostname': yes
'private' found in 'ProtectHostname': yes
'no' of 'ProtectHostname' translates: yes
'yes' of 'ProtectHostname' translates: yes
'private' of 'ProtectHostname' translates: yes
'no' found in 'ProtectControlGroups': yes
'yes' found in 'ProtectControlGroups': yes
'private' found in 'ProtectControlGroups': yes
'strict' found in 'ProtectControlGroups': yes
'no' of 'ProtectControlGroups' translates: yes
'yes' of 'ProtectControlGroups' translates: yes
'private' of 'ProtectControlGroups' translates: yes
'strict' of 'ProtectControlGroups' translates: yes
'no' found in 'PrivatePIDs': yes
'yes' found in 'PrivatePIDs': yes
'no' of 'PrivatePIDs' translates: yes
'yes' of 'PrivatePIDs' translates: yes
'no' found in 'PrivateBPF': yes
'yes' found in 'PrivateBPF': yes
'no' of 'PrivateBPF' translates: yes
'yes' of 'PrivateBPF' translates: yes
'other' of 'CPUSchedulingPolicy' translates: yes
'batch' of 'CPUSchedulingPolicy' translates: yes
'idle' of 'CPUSchedulingPolicy' translates: yes
'fifo' of 'CPUSchedulingPolicy' translates: yes
'ext' of 'CPUSchedulingPolicy' translates: yes
'rr' of 'CPUSchedulingPolicy' translates: yes
'none' of 'IOSchedulingClass' translates: yes
'realtime' of 'IOSchedulingClass' translates: yes
'best_effort' of 'IOSchedulingClass' translates: yes
'idle' of 'IOSchedulingClass' translates: yes
'default' found in 'NUMAPolicy': yes
'preferred' found in 'NUMAPolicy': yes
'bind' found in 'NUMAPolicy': yes
'interleave' found in 'NUMAPolicy': yes
'local' found in 'NUMAPolicy': yes
'preferred_many' found in 'NUMAPolicy': yes
'weighted_interleave' found in 'NUMAPolicy': yes
'default' of 'NUMAPolicy' translates: yes
'preferred' of 'NUMAPolicy' translates: yes
'bind' of 'NUMAPolicy' translates: yes
'interleave' of 'NUMAPolicy' translates: yes
'local' of 'NUMAPolicy' translates: yes
'preferred_many' of 'NUMAPolicy' translates: yes
'weighted_interleave' of 'NUMAPolicy' translates: yes
'shared' found in 'MountPropagationFlag': yes
'slave' found in 'MountPropagationFlag': yes
'private' found in 'MountPropagationFlag': yes
'control_group' found in 'KillMode': yes
'process' found in 'KillMode': yes
'mixed' found in 'KillMode': yes
'none' found in 'KillMode': yes
'control_group' of 'KillMode' translates: yes
'process' of 'KillMode' translates: yes
'mixed' of 'KillMode' translates: yes
'none' of 'KillMode' translates: yes
'auto' found in 'CGroupDevicePolicy': yes
'closed' found in 'CGroupDevicePolicy': yes
'strict' found in 'CGroupDevicePolicy': yes
'auto' of 'CGroupDevicePolicy' translates: yes
'closed' of 'CGroupDevicePolicy' translates: yes
'strict' of 'CGroupDevicePolicy' translates: yes
'auto' found in 'ManagedOOMMode': yes
'kill' found in 'ManagedOOMMode': yes
'auto' of 'ManagedOOMMode' translates: yes
'kill' of 'ManagedOOMMode' translates: yes
'none' found in 'ManagedOOMPreference': yes
'avoid' found in 'ManagedOOMPreference': yes
'omit' found in 'ManagedOOMPreference': yes
'none' of 'ManagedOOMPreference' translates: yes
'avoid' of 'ManagedOOMPreference' translates: yes
'omit' of 'ManagedOOMPreference' translates: yes
'no' found in 'CGroupPressureWatch': yes
'yes' found in 'CGroupPressureWatch': yes
'auto' found in 'CGroupPressureWatch': yes
'skip' found in 'CGroupPressureWatch': yes
'no' of 'CGroupPressureWatch' translates: yes
'yes' of 'CGroupPressureWatch' translates: yes
'auto' of 'CGroupPressureWatch' translates: yes
'skip' of 'CGroupPressureWatch' translates: yes
'cpu' found in 'CGroupController': yes
'cpuacct' found in 'CGroupController': yes
'cpuset' found in 'CGroupController': yes
'io' found in 'CGroupController': yes
'blkio' found in 'CGroupController': yes
'memory' found in 'CGroupController': yes
'devices' found in 'CGroupController': yes
'pids' found in 'CGroupController': yes
'bpf_firewall' found in 'CGroupController': yes
'bpf_devices' found in 'CGroupController': yes
'bpf_foreign' found in 'CGroupController': yes
'bpf_socket_bind' found in 'CGroupController': yes
'bpf_restrict_network_interfaces' found in 'CGroupController': yes
'bpf_bind_network_interface' found in 'CGroupController': yes
'cpu' of 'CGroupController' translates: yes
'cpuacct' of 'CGroupController' translates: yes
'cpuset' of 'CGroupController' translates: yes
'io' of 'CGroupController' translates: yes
'blkio' of 'CGroupController' translates: yes
'memory' of 'CGroupController' translates: yes
'devices' of 'CGroupController' translates: yes
'pids' of 'CGroupController' translates: yes
'bpf_firewall' of 'CGroupController' translates: yes
'bpf_devices' of 'CGroupController' translates: yes
'bpf_foreign' of 'CGroupController' translates: yes
'bpf_socket_bind' of 'CGroupController' translates: yes
'bpf_restrict_network_interfaces' of 'CGroupController' translates: yes
'bpf_bind_network_interface' of 'CGroupController' translates: yes
'success' found in 'AutomountResult': yes
'resources' found in 'AutomountResult': yes
'unmounted' found in 'AutomountResult': yes
'start_limit_hit' found in 'AutomountResult': yes
'mount_start_limit_hit' found in 'AutomountResult': yes
'success' of 'AutomountResult' translates: yes
'resources' of 'AutomountResult' translates: yes
'start_limit_hit' of 'AutomountResult' translates: yes
'mount_start_limit_hit' of 'AutomountResult' translates: yes
'unmounted' of 'AutomountResult' translates: yes
'success' found in 'MountResult': yes
'resources' found in 'MountResult': yes
'timeout' found in 'MountResult': yes
'exit_code' found in 'MountResult': yes
'signal' found in 'MountResult': yes
'core_dump' found in 'MountResult': yes
'start_limit_hit' found in 'MountResult': yes
'protocol' found in 'MountResult': yes
'success' of 'MountResult' translates: yes
'resources' of 'MountResult' translates: yes
'timeout' of 'MountResult' translates: yes
'exit_code' of 'MountResult' translates: yes
'signal' of 'MountResult' translates: yes
'core_dump' of 'MountResult' translates: yes
'start_limit_hit' of 'MountResult' translates: yes
'protocol' of 'MountResult' translates: yes
'simple' found in 'ServiceType': yes
'forking' found in 'ServiceType': yes
'oneshot' found in 'ServiceType': yes
'dbus' found in 'ServiceType': yes
'notify' found in 'ServiceType': yes
'notify_reload' found in 'ServiceType': yes
'idle' found in 'ServiceType': yes
'exec' found in 'ServiceType': yes
'simple' of 'ServiceType' translates: yes
'exec' of 'ServiceType' translates: yes
'forking' of 'ServiceType' translates: yes
'oneshot' of 'ServiceType' translates: yes
'dbus' of 'ServiceType' translates: yes
'notify' of 'ServiceType' translates: yes
'notify_reload' of 'ServiceType' translates: yes
'idle' of 'ServiceType' translates: yes
'main' found in 'ServiceExitType': yes
'cgroup' found in 'ServiceExitType': yes
'main' of 'ServiceExitType' translates: yes
'cgroup' of 'ServiceExitType' translates: yes
'no' found in 'ServiceRestart': yes
'on_success' found in 'ServiceRestart': yes
'on_failure' found in 'ServiceRestart': yes
'on_abnormal' found in 'ServiceRestart': yes
'on_watchdog' found in 'ServiceRestart': yes
'on_abort' found in 'ServiceRestart': yes
'always' found in 'ServiceRestart': yes
'no' of 'ServiceRestart' translates: yes
'on_success' of 'ServiceRestart' translates: yes
'on_failure' of 'ServiceRestart' translates: yes
'on_abnormal' of 'ServiceRestart' translates: yes
'on_watchdog' of 'ServiceRestart' translates: yes
'on_abort' of 'ServiceRestart' translates: yes
'always' of 'ServiceRestart' translates: yes
'normal' found in 'ServiceRestartMode': yes
'direct' found in 'ServiceRestartMode': yes
'debug' found in 'ServiceRestartMode': yes
'normal' of 'ServiceRestartMode' translates: yes
'direct' of 'ServiceRestartMode' translates: yes
'debug' of 'ServiceRestartMode' translates: yes
'terminate' found in 'ServiceTimeoutFailureMode': yes
'abort' found in 'ServiceTimeoutFailureMode': yes
'kill' found in 'ServiceTimeoutFailureMode': yes
'terminate' of 'ServiceTimeoutFailureMode' translates: yes
'abort' of 'ServiceTimeoutFailureMode' translates: yes
'kill' of 'ServiceTimeoutFailureMode' translates: yes
'none' found in 'NotifyAccess': yes
'all' found in 'NotifyAccess': yes
'main' found in 'NotifyAccess': yes
'exec' found in 'NotifyAccess': yes
'none' of 'NotifyAccess' translates: yes
'all' of 'NotifyAccess' translates: yes
'exec' of 'NotifyAccess' translates: yes
'main' of 'NotifyAccess' translates: yes
'success' found in 'ServiceResult': yes
'resources' found in 'ServiceResult': yes
'protocol' found in 'ServiceResult': yes
'timeout' found in 'ServiceResult': yes
'exit_code' found in 'ServiceResult': yes
'signal' found in 'ServiceResult': yes
'core_dump' found in 'ServiceResult': yes
'watchdog' found in 'ServiceResult': yes
'start_limit_hit' found in 'ServiceResult': yes
'oom_kill' found in 'ServiceResult': yes
'exec_condition' found in 'ServiceResult': yes
'success' of 'ServiceResult' translates: yes
'resources' of 'ServiceResult' translates: yes
'protocol' of 'ServiceResult' translates: yes
'timeout' of 'ServiceResult' translates: yes
'exit_code' of 'ServiceResult' translates: yes
'signal' of 'ServiceResult' translates: yes
'core_dump' of 'ServiceResult' translates: yes
'watchdog' of 'ServiceResult' translates: yes
'start_limit_hit' of 'ServiceResult' translates: yes
'oom_kill' of 'ServiceResult' translates: yes
'exec_condition' of 'ServiceResult' translates: yes
'PathExists' found in 'PathType': yes
'PathExistsGlob' found in 'PathType': yes
'DirectoryNotEmpty' found in 'PathType': yes
'PathChanged' found in 'PathType': yes
'PathModified' found in 'PathType': yes
'PathExists' of 'PathType' translates: yes
'PathExistsGlob' of 'PathType' translates: yes
'DirectoryNotEmpty' of 'PathType' translates: yes
'PathChanged' of 'PathType' translates: yes
'PathModified' of 'PathType' translates: yes
'success' found in 'PathResult': yes
'resources' found in 'PathResult': yes
'start_limit_hit' found in 'PathResult': yes
'unit_start_limit_hit' found in 'PathResult': yes
'trigger_limit_hit' found in 'PathResult': yes
'success' of 'PathResult' translates: yes
'resources' of 'PathResult' translates: yes
'start_limit_hit' of 'PathResult' translates: yes
'unit_start_limit_hit' of 'PathResult' translates: yes
'trigger_limit_hit' of 'PathResult' translates: yes
'success' found in 'ScopeResult': yes
'resources' found in 'ScopeResult': yes
'timeout' found in 'ScopeResult': yes
'oom_kill' found in 'ScopeResult': yes
'success' of 'ScopeResult' translates: yes
'resources' of 'ScopeResult' translates: yes
'timeout' of 'ScopeResult' translates: yes
'oom_kill' of 'ScopeResult' translates: yes
'default' found in 'SocketBindIPv6Only': yes
'both' found in 'SocketBindIPv6Only': yes
'ipv6_only' found in 'SocketBindIPv6Only': yes
'default' of 'SocketBindIPv6Only' translates: yes
'both' of 'SocketBindIPv6Only' translates: yes
'ipv6_only' of 'SocketBindIPv6Only' translates: yes
'off' found in 'SocketTimestamping': yes
'us' found in 'SocketTimestamping': yes
'ns' found in 'SocketTimestamping': yes
'off' of 'SocketTimestamping' translates: yes
'us' of 'SocketTimestamping' translates: yes
'ns' of 'SocketTimestamping' translates: yes
'no' found in 'SocketDeferTrigger': yes
'yes' found in 'SocketDeferTrigger': yes
'patient' found in 'SocketDeferTrigger': yes
'no' of 'SocketDeferTrigger' translates: yes
'yes' of 'SocketDeferTrigger' translates: yes
'patient' of 'SocketDeferTrigger' translates: yes
'success' found in 'SocketResult': yes
'resources' found in 'SocketResult': yes
'timeout' found in 'SocketResult': yes
'exit_code' found in 'SocketResult': yes
'signal' found in 'SocketResult': yes
'core_dump' found in 'SocketResult': yes
'start_limit_hit' found in 'SocketResult': yes
'trigger_limit_hit' found in 'SocketResult': yes
'service_start_limit_hit' found in 'SocketResult': yes
'success' of 'SocketResult' translates: yes
'resources' of 'SocketResult' translates: yes
'timeout' of 'SocketResult' translates: yes
'exit_code' of 'SocketResult' translates: yes
'signal' of 'SocketResult' translates: yes
'core_dump' of 'SocketResult' translates: yes
'start_limit_hit' of 'SocketResult' translates: yes
'trigger_limit_hit' of 'SocketResult' translates: yes
'service_start_limit_hit' of 'SocketResult' translates: yes
'success' found in 'SwapResult': yes
'resources' found in 'SwapResult': yes
'timeout' found in 'SwapResult': yes
'exit_code' found in 'SwapResult': yes
'signal' found in 'SwapResult': yes
'core_dump' found in 'SwapResult': yes
'start_limit_hit' found in 'SwapResult': yes
'success' of 'SwapResult' translates: yes
'resources' of 'SwapResult' translates: yes
'timeout' of 'SwapResult' translates: yes
'exit_code' of 'SwapResult' translates: yes
'signal' of 'SwapResult' translates: yes
'core_dump' of 'SwapResult' translates: yes
'start_limit_hit' of 'SwapResult' translates: yes
'OnActiveUSec' found in 'TimerBase': yes
'OnBootUSec' found in 'TimerBase': yes
'OnStartupUSec' found in 'TimerBase': yes
'OnUnitActiveUSec' found in 'TimerBase': yes
'OnUnitInactiveUSec' found in 'TimerBase': yes
'OnCalendar' found in 'TimerBase': yes
'success' found in 'TimerResult': yes
'resources' found in 'TimerResult': yes
'start_limit_hit' found in 'TimerResult': yes
'success' of 'TimerResult' translates: yes
'resources' of 'TimerResult' translates: yes
'start_limit_hit' of 'TimerResult' translates: yes
'inactive' found in 'CollectMode': yes
'inactive_or_failed' found in 'CollectMode': yes
'inactive' of 'CollectMode' translates: yes
'inactive_or_failed' of 'CollectMode' translates: yes
'none' found in 'EmergencyAction': yes
'exit' found in 'EmergencyAction': yes
'exit_force' found in 'EmergencyAction': yes
'reboot' found in 'EmergencyAction': yes
'reboot_force' found in 'EmergencyAction': yes
'reboot_immediate' found in 'EmergencyAction': yes
'poweroff' found in 'EmergencyAction': yes
'poweroff_force' found in 'EmergencyAction': yes
'poweroff_immediate' found in 'EmergencyAction': yes
'soft_reboot' found in 'EmergencyAction': yes
'soft_reboot_force' found in 'EmergencyAction': yes
'kexec' found in 'EmergencyAction': yes
'kexec_force' found in 'EmergencyAction': yes
'halt' found in 'EmergencyAction': yes
'halt_force' found in 'EmergencyAction': yes
'halt_immediate' found in 'EmergencyAction': yes
'none' of 'EmergencyAction' translates: yes
'exit' of 'EmergencyAction' translates: yes
'exit_force' of 'EmergencyAction' translates: yes
'reboot' of 'EmergencyAction' translates: yes
'reboot_force' of 'EmergencyAction' translates: yes
'reboot_immediate' of 'EmergencyAction' translates: yes
'poweroff' of 'EmergencyAction' translates: yes
'poweroff_force' of 'EmergencyAction' translates: yes
'poweroff_immediate' of 'EmergencyAction' translates: yes
'soft_reboot' of 'EmergencyAction' translates: yes
'soft_reboot_force' of 'EmergencyAction' translates: yes
'kexec' of 'EmergencyAction' translates: yes
'kexec_force' of 'EmergencyAction' translates: yes
'halt' of 'EmergencyAction' translates: yes
'halt_force' of 'EmergencyAction' translates: yes
'halt_immediate' of 'EmergencyAction' translates: yes
'fail' found in 'JobMode': yes
'lenient' found in 'JobMode': yes
'replace' found in 'JobMode': yes
'replace_irreversibly' found in 'JobMode': yes
'isolate' found in 'JobMode': yes
'flush' found in 'JobMode': yes
'ignore_dependencies' found in 'JobMode': yes
'ignore_requirements' found in 'JobMode': yes
'triggering' found in 'JobMode': yes
'restart_dependencies' found in 'JobMode': yes
'fail' of 'JobMode' translates: yes
'lenient' of 'JobMode' translates: yes
'replace' of 'JobMode' translates: yes
'replace_irreversibly' of 'JobMode' translates: yes
'isolate' of 'JobMode' translates: yes
'flush' of 'JobMode' translates: yes
'ignore_dependencies' of 'JobMode' translates: yes
'ignore_requirements' of 'JobMode' translates: yes
'triggering' of 'JobMode' translates: yes
'restart_dependencies' of 'JobMode' translates: yes
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

<a id="on-797"></a>

## 797. test-verbs · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-verbs
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_command_print_verb_help */
/* test_introspect_cli_verb_options */
/* test_verbs_no_default_many */
Command verb required (one of help, list-images, list, status, show, terminate, login, copy-to).
Unknown command verb 'hel', did you mean 'help'?
Unknown command verb 'helpp', did you mean 'help'?
Unknown command verb 'hgrejgoraoiosafso'.
Unknown command verb 'Specials'.
/* test_verbs_no_default */
Command verb 'help' required.
Unknown command verb 'hel', did you mean 'help'?
Unknown command verb 'helpp', did you mean 'help'?
Unknown command verb 'hgrejgoraoiosafso'.
/* test_verbs */
Unknown command verb 'command-not-found'.
Too few arguments.
Too many arguments.
Unknown command verb 'Group2', did you mean 'help'?
Unknown command verb 'Group3', did you mean 'help'?
> test-verbs [OPTION…] alpha [OPTION…] FORM1
> test-verbs [OPTION…] alpha [OPTION…] FORM2…

Alpha verb.

Options:
  -x --example=ARG An example option

See the systemd(1) man page for details.
> test-verbs [OPTION…] beta

Beta verb.

See the systemd(1) man page for details.
> test-verbs [OPTION…] gamma OPTION…

Gamma verb.

Gamma footer

See the systemd(1) man page for details.
{"mediaType":"application/vnd.io.systemd.cli-introspection-0","commands":[{"names":["test-verbs"],"project":"systemd","version":"262.2","features":["+PAM","+AUDIT","-SELINUX","-APPARMOR","+IMA","+IPE","-SMACK","+SECCOMP","+GNUTLS","+OPENSSL","+ACL","+BLKID","+CURL","+ELFUTILS","-FIDO2","+IDN2","+KMOD","+LIBCRYPTSETUP","+LIBCRYPTSETUP_PLUGINS","+LIBFDISK","+PCRE2","+PWQUALITY","+P11KIT","-QRENCODE","-TPM2","+BZIP2","+LZ4","+XZ","+ZLIB","+ZSTD","-BPF_FRAMEWORK","-BTF","-XKBCOMMON","+UTMP","+LIBARCHIVE"],"abstract":["Test the verb machinery."],"verbs":[{"names":["alpha"],"abstract":["Alpha verb"],"options":[{"names":["-x","--example"],"argument":"required_argument","metavar":"ARG","help":"An example option"}]},{"names":["beta"],"abstract":["Beta verb"]},{"names":["gamma"],"abstract":["Gamma verb"],"postscript":["Gamma footer"],"isDeprecated":true}]}]}
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

<a id="on-798"></a>

## 798. test-verify · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-verify
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_verify_set_unit_path */
/* test_verify_nonexistent */
Command /non/existent is not executable: No such file or directory
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

<a id="on-799"></a>

## 799. test-vmspawn-mount · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-vmspawn-mount
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_runtime_mount_parse */
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

<a id="on-800"></a>

## 800. test-vmspawn-qemu-config · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-vmspawn-qemu-config
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_qemu_config_section_id_rejects_structure */
QEMU config section id 'i"d' is not a valid identifier.
QEMU config section id 'i
d' is not a valid identifier.
QEMU config section id 'i]d' is not a valid identifier.
QEMU config section id 'i\d' is not a valid identifier.
QEMU config section id '' is not a valid identifier.
/* test_qemu_config_section_type_rejects_structure */
QEMU config section type 'drive]' is not a valid identifier.
QEMU config section type 'dr
ive' is not a valid identifier.
QEMU config section type 'dr ive' is not a valid identifier.
QEMU config section type 'dr"ive' is not a valid identifier.
QEMU config section type '' is not a valid identifier.
/* test_qemu_config_section_valid */
/* test_qemu_config_key_name_rejects_structure */
QEMU config key 'fo=o' is not a valid identifier.
QEMU config key 'fo
o' is not a valid identifier.
QEMU config key 'fo"o' is not a valid identifier.
QEMU config key 'fo o' is not a valid identifier.
QEMU config key 'foo]' is not a valid identifier.
QEMU config key '/foo' is not a valid identifier.
QEMU config key '' is not a valid identifier.
/* test_qemu_config_value_rejects_quote_and_newline */
QEMU config value 'ab"cd' contains unsafe characters.
QEMU config value 'ab
cd' contains unsafe characters.
/* test_qemu_config_value_permits_path_bytes */
/* test_qemu_config_key_valid */
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

<a id="on-801"></a>

## 801. test-vmspawn-util · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-vmspawn-util
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_find_ovmf_config */
/* test_escape_qemu_value */
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

<a id="on-802"></a>

## 802. test-vpick · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-vpick
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_pick_result_compare */
/* test_path_pick_resolve */
Inode '//tmp/f8n7kE/resolve.v/resolve_2.raw' has wrong type, found 'reg'.
Found entry '/tmp/f8n7kE/resolve.v/resolve_1' but previously found entry '/tmp/f8n7kE/resolve.v/resolve_2.raw' matches better, hence skipping entry.
Inode '//tmp/f8n7kE/target_file.raw' has wrong type, found 'reg'.
Found entry '/tmp/f8n7kE/target_dir' but previously found entry '/tmp/f8n7kE/target_file.raw' matches better, hence skipping entry.
Inode '//tmp/f8n7kE/resolve.v/resolve_2.raw' has wrong type, found 'reg'.
Inode '//tmp/f8n7kE/target_file.raw' has wrong type, found 'reg'.
/* test_pick_filter_image_any */
Inode '//tmp/1Yjt2h/test.v/test_1.raw' has wrong type, found 'reg'.
Inode '//tmp/1Yjt2h/test.v/test_2.raw' has wrong type, found 'reg'.
Inode '//tmp/1Yjt2h/test.v/test_3.raw' has wrong type, found 'reg'.
Inode '//tmp/1Yjt2h/test.v/test_10.txt' has wrong type, found 'reg'.
Inode '//tmp/1Yjt2h/test.v/test_11.img' has wrong type, found 'reg'.
Inode '//tmp/1Yjt2h/test.v/test_12' has wrong type, found 'reg'.
Inode '//tmp/1Yjt2h/test.v/test_1.raw' has wrong type, found 'reg'.
Inode '//tmp/1Yjt2h/test.v/test_2.raw' has wrong type, found 'reg'.
Inode '//tmp/1Yjt2h/test.v/test_3.raw' has wrong type, found 'reg'.
Inode '//tmp/1Yjt2h/test.v/test_10.txt' has wrong type, found 'reg'.
Inode '//tmp/1Yjt2h/test.v/test_11.img' has wrong type, found 'reg'.
Inode '//tmp/1Yjt2h/test.v/test_12' has wrong type, found 'reg'.
Inode '//tmp/1Yjt2h/test.v/test_10.txt' has wrong type, found 'reg'.
Inode '//tmp/1Yjt2h/test.v/test_11.img' has wrong type, found 'reg'.
Inode '//tmp/1Yjt2h/test.v/test_12' has wrong type, found 'reg'.
Inode '//tmp/1Yjt2h/test.v/test_10.txt' has wrong type, found 'reg'.
Inode '//tmp/1Yjt2h/test.v/test_11.img' has wrong type, found 'reg'.
Inode '//tmp/1Yjt2h/test.v/test_12' has wrong type, found 'reg'.
/* test_path_uses_vpick */
/* test_path_pick */
Found entry '/tmp/myDTCm/foo.v/foo_5.raw' but previously found entry '/tmp/myDTCm/foo.v/foo_55.raw' matches better, hence skipping entry.
Found entry with architecture 'ia64' which is not what we are looking for, ignoring entry.
Found entry '/tmp/myDTCm/foo.v/foo_7.raw' but previously found entry '/tmp/myDTCm/foo.v/foo_55.raw' matches better, hence skipping entry.
Found entry '/tmp/myDTCm/foo.v/foo_7_x86-64.raw' but previously found entry '/tmp/myDTCm/foo.v/foo_55.raw' matches better, hence skipping entry.
Found entry '/tmp/myDTCm/foo.v/foo_55_x86.raw' but previously found entry '/tmp/myDTCm/foo.v/foo_55_x86-64.raw' matches better, hence skipping entry.
Found entry with architecture 'sparc' which is not what we are looking for, ignoring entry.
Found entry with architecture 'any' which is not what we are looking for, ignoring entry.
Found entry with architecture 'any' which is not what we are looking for, ignoring entry.
Found entry with architecture 'any' which is not what we are looking for, ignoring entry.
Found entry with architecture 'ia64' which is not what we are looking for, ignoring entry.
Found entry with architecture 'any' which is not what we are looking for, ignoring entry.
Found entry with architecture 'x86' which is not what we are looking for, ignoring entry.
Found entry with architecture 'x86' which is not what we are looking for, ignoring entry.
Found entry with architecture 'sparc' which is not what we are looking for, ignoring entry.
Found entry with architecture 'any' which is not what we are looking for, ignoring entry.
Found entry with architecture 'any' which is not what we are looking for, ignoring entry.
Found entry with architecture 'any' which is not what we are looking for, ignoring entry.
Found entry with architecture 'any' which is not what we are looking for, ignoring entry.
Found entry with architecture 'x86-64' which is not what we are looking for, ignoring entry.
Found entry with architecture 'x86-64' which is not what we are looking for, ignoring entry.
Found entry with architecture 'x86' which is not what we are looking for, ignoring entry.
Found entry with architecture 'x86' which is not what we are looking for, ignoring entry.
Found entry with architecture 'sparc' which is not what we are looking for, ignoring entry.
Found entry with version string '5.5', but was looking for '5', ignoring entry.
Found entry with version string '55', but was looking for '5', ignoring entry.
Found entry with architecture 'ia64' which is not what we are looking for, ignoring entry.
Found entry with version string '7', but was looking for '5', ignoring entry.
Found entry with version string '7', but was looking for '5', ignoring entry.
Found entry with version string '55', but was looking for '5', ignoring entry.
Found entry with version string '55', but was looking for '5', ignoring entry.
Found entry with version string '99', but was looking for '5', ignoring entry.
Found entry with architecture 'sparc' which is not what we are looking for, ignoring entry.
Found entry with architecture 'any' which is not what we are looking for, ignoring entry.
Found entry with architecture 'any' which is not what we are looking for, ignoring entry.
Found entry with architecture 'any' which is not what we are looking for, ignoring entry.
Found entry with architecture 'any' which is not what we are looking for, ignoring entry.
Found entry with architecture 'x86-64' which is not what we are looking for, ignoring entry.
Found entry with architecture 'x86-64' which is not what we are looking for, ignoring entry.
Found entry with architecture 'x86' which is not what we are looking for, ignoring entry.
Found entry with architecture 'x86' which is not what we are looking for, ignoring entry.
Found entry with architecture 'sparc' which is not what we are looking for, ignoring entry.
Found entry with architecture 'any' which is not what we are looking for, ignoring entry.
Found entry with architecture 'any' which is not what we are looking for, ignoring entry.
Found entry with architecture 'any' which is not what we are looking for, ignoring entry.
Found entry with architecture 'ia64' which is not what we are looking for, ignoring entry.
Found entry with architecture 'any' which is not what we are looking for, ignoring entry.
Found entry with architecture 'x86-64' which is not what we are looking for, ignoring entry.
Found entry with architecture 'x86-64' which is not what we are looking for, ignoring entry.
Found entry with architecture 'x86' which is not what we are looking for, ignoring entry.
Found entry with architecture 'x86' which is not what we are looking for, ignoring entry.
Found entry with architecture 'sparc' which is not what we are looking for, ignoring entry.
Found entry '/tmp/myDTCm/foo.v/foo_5.raw' but previously found entry '/tmp/myDTCm/foo.v/foo_55.raw' matches better, hence skipping entry.
Found entry with architecture 'ia64' which is not what we are looking for, ignoring entry.
Found entry '/tmp/myDTCm/foo.v/foo_7.raw' but previously found entry '/tmp/myDTCm/foo.v/foo_55.raw' matches better, hence skipping entry.
Found entry '/tmp/myDTCm/foo.v/foo_7_x86-64.raw' but previously found entry '/tmp/myDTCm/foo.v/foo_55.raw' matches better, hence skipping entry.
Found entry '/tmp/myDTCm/foo.v/foo_55_x86.raw' but previously found entry '/tmp/myDTCm/foo.v/foo_55_x86-64.raw' matches better, hence skipping entry.
Found entry with architecture 'sparc' which is not what we are looking for, ignoring entry.
Found entry '/tmp/myDTCm/foo.v/foo_5.raw' but previously found entry '/tmp/myDTCm/foo.v/foo_55.raw' matches better, hence skipping entry.
Found entry with architecture 'ia64' which is not what we are looking for, ignoring entry.
Found entry '/tmp/myDTCm/foo.v/foo_7.raw' but previously found entry '/tmp/myDTCm/foo.v/foo_55.raw' matches better, hence skipping entry.
Found entry '/tmp/myDTCm/foo.v/foo_7_x86-64.raw' but previously found entry '/tmp/myDTCm/foo.v/foo_55.raw' matches better, hence skipping entry.
Found entry '/tmp/myDTCm/foo.v/foo_55_x86.raw' but previously found entry '/tmp/myDTCm/foo.v/foo_55_x86-64.raw' matches better, hence skipping entry.
Found entry with architecture 'sparc' which is not what we are looking for, ignoring entry.
Inode '//tmp/myDTCm/foo.v/foo_5.raw' has wrong type, found 'reg'.
Found entry '/tmp/myDTCm/foo.v/quux_3_s390+0-10.raw' but previously found entry '/tmp/myDTCm/foo.v/quux_2_s390+4-6.raw' matches better, hence skipping entry.
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

<a id="on-804"></a>

## 804. test-web-util · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-web-util
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_is_valid_documentation_url */
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

<a id="on-805"></a>

## 805. test-xattr-util · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-xattr-util
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_xsetxattr */
test-xattr-util: Unable to set trusted.* xattr, skipping tests: Operation not permitted
/* test_getcrtime */
btime: Sat 2026-12-26 07:21:56 UTC
/* test_getxattr_at_malloc */
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

<a id="on-806"></a>

## 806. test-xdg-autostart · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-xdg-autostart
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_xdg_desktop_parse */
== test_xdg_desktop_parse_one[0] ==
== test_xdg_desktop_parse_one[1] ==
/tmp/test-xdg-autostart-parser.QurR5y:3: Key Exec was defined multiple times, ignoring.
== test_xdg_desktop_parse_one[2] ==
== test_xdg_desktop_parse_one[3] ==
/* test_xdg_format_exec_start */
In: '/bin/sleep 100', out: '/bin/sleep 100', expected: '/bin/sleep 100'
In: '/bin/sleep %f "%F" %u %U %d %D	%n %N %i %c %k %v %m', out: '/bin/sleep', expected: '/bin/sleep'
In: '/bin/sleep %X "%Y"', out: '/bin/sleep %%X %%Y', expected: '/bin/sleep %%X %%Y'
In: '/bin/sleep ";\""', out: '/bin/sleep ";\""', expected: '/bin/sleep ";\""'
In: '/bin/ls ~', out: '/bin/ls /tmp/tester', expected: '/bin/ls /tmp/tester'
In: '/bin/ls "~/foo"', out: '/bin/ls /tmp/tester/foo', expected: '/bin/ls /tmp/tester/foo'
In: '/bin/ls ~foo', out: '/bin/ls ~foo', expected: '/bin/ls ~foo'
In: '/bin/ls foo~', out: '/bin/ls foo~', expected: '/bin/ls foo~'
/* test_translate_name */
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

<a id="on-807"></a>

## 807. test-xml · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-xml
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

<a id="on-809"></a>

## 809. test-ipcrm · PASS

```sh
/usr/lib/systemd/tests/unit-tests/unsafe/test-ipcrm
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

<a id="on-810"></a>

## 810. test-watchdog · PASS

```sh
/usr/lib/systemd/tests/unit-tests/unsafe/test-watchdog
```

<details>
<summary>Command output · exit 0</summary>

```text
Initializing watchdog with timeout of 2s
Failed to open any watchdog device.
Failed to open watchdog: No such file or directory
Sleeping 1s…
Pinging...
Failed to open any watchdog device.
Failed to ping watchdog: No such file or directory
Sleeping 1s…
Pinging...
Failed to open any watchdog device.
Failed to ping watchdog: No such file or directory
Sleeping 1s…
Pinging...
Failed to open any watchdog device.
Failed to ping watchdog: No such file or directory
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>
