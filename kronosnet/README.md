# kronosnet 1.33 — installation validation

Add `%bcond tests 0` to make upstream test installation optional for kronosnet 1.33, disabled by default. The macro controls `--enable-install-tests` / `--disable-install-tests` and the installed-test file lists. Existing package layout and build-time check commands are preserved.

<a id="results"></a>

## Final results

| Architecture | Tests | Build | Install / file check / smoke | Installed test outcome |
|---|---|---|---|---|
| x86_64 | OFF | PASS (OBS) | PASS / PASS_ABSENT / PASS | Macro-controlled test payload absent, verified |
| x86_64 | ON | PASS (OBS) | PASS / PASS / PASS | 78 passed; 1 blocked resource |
| riscv64 | OFF | PASS (OBS) | PASS / PASS_ABSENT / PASS | Macro-controlled test payload absent, verified |
| riscv64 | ON | PASS (OBS) | PASS / PASS / PASS | 79 passed |

<a id="findings"></a>

## Findings and limits

The x86_64 handle-limit scenario exceeds the VM's memory/thread capacity (255 handles, approximately 1,785 threads). The complete finite encryption/MTU sweep passed on both architectures.

<a id="environment"></a>

## Environment

| Environment | x86_64 | riscv64 |
|---|---|---|
| Test container | openRuyi Creek | openRuyi Creek |
| Host | Fedora Linux 44 (Workstation Edition) | openRuyi Creek |
| Platform | VMware VM | SpacemiT K3 Pico-ITX |

<a id="installed-files"></a>

## Installed test files

| File role | x86_64 | riscv64 |
|---|---:|---:|
| test-entry | 79 | 79 |

<details>
<summary>x86_64 — every installed test/support file name and role</summary>

```text
/usr/lib64/kronosnet/tests/api_knet_addrtostr_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_get_compress_list_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_get_crypto_list_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_get_transport_id_by_name_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_get_transport_list_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_get_transport_name_by_id_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_handle_add_datafd_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_handle_clear_stats_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_handle_compress_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_handle_crypto_rx_clear_traffic_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_handle_crypto_set_config_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_handle_crypto_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_handle_crypto_use_config_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_handle_enable_access_lists_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_handle_enable_filter_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_handle_enable_pmtud_notify_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_handle_enable_sock_notify_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_handle_free_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_handle_get_channel_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_handle_get_datafd_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_handle_get_stats_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_handle_get_transport_reconnect_interval_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_handle_new_limit_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_handle_new_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_handle_pmtud_get_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_handle_pmtud_getfreq_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_handle_pmtud_set_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_handle_pmtud_setfreq_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_handle_remove_datafd_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_handle_set_transport_reconnect_interval_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_handle_setfwd_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_handle_setprio_dscp_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_host_add_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_host_enable_status_change_notify_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_host_get_host_list_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_host_get_id_by_host_name_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_host_get_name_by_host_id_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_host_get_policy_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_host_get_status_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_host_remove_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_host_set_name_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_host_set_policy_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_link_add_acl_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_link_clear_acl_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_link_clear_config_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_link_get_config_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_link_get_enable_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_link_get_link_list_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_link_get_ping_timers_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_link_get_pong_count_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_link_get_priority_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_link_get_status_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_link_insert_acl_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_link_rm_acl_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_link_set_config_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_link_set_enable_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_link_set_ping_timers_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_link_set_pong_count_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_link_set_priority_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_log_get_loglevel_id_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_log_get_loglevel_name_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_log_get_loglevel_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_log_get_subsystem_id_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_log_get_subsystem_name_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_log_set_loglevel_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_recv_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_send_compress_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_send_crypto_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_send_loopback_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_send_sync_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_send_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_strtoaddr_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/fun_acl_check_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/fun_config_crypto_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/fun_pmtud_crypto_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/int_links_acl_ip_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/int_timediff_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/knet_bench_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/pckt_test — test-entry — owner kronosnet
```

</details>

<details>
<summary>riscv64 — every installed test/support file name and role</summary>

```text
/usr/lib64/kronosnet/tests/api_knet_addrtostr_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_get_compress_list_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_get_crypto_list_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_get_transport_id_by_name_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_get_transport_list_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_get_transport_name_by_id_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_handle_add_datafd_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_handle_clear_stats_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_handle_compress_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_handle_crypto_rx_clear_traffic_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_handle_crypto_set_config_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_handle_crypto_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_handle_crypto_use_config_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_handle_enable_access_lists_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_handle_enable_filter_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_handle_enable_pmtud_notify_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_handle_enable_sock_notify_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_handle_free_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_handle_get_channel_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_handle_get_datafd_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_handle_get_stats_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_handle_get_transport_reconnect_interval_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_handle_new_limit_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_handle_new_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_handle_pmtud_get_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_handle_pmtud_getfreq_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_handle_pmtud_set_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_handle_pmtud_setfreq_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_handle_remove_datafd_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_handle_set_transport_reconnect_interval_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_handle_setfwd_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_handle_setprio_dscp_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_host_add_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_host_enable_status_change_notify_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_host_get_host_list_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_host_get_id_by_host_name_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_host_get_name_by_host_id_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_host_get_policy_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_host_get_status_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_host_remove_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_host_set_name_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_host_set_policy_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_link_add_acl_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_link_clear_acl_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_link_clear_config_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_link_get_config_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_link_get_enable_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_link_get_link_list_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_link_get_ping_timers_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_link_get_pong_count_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_link_get_priority_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_link_get_status_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_link_insert_acl_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_link_rm_acl_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_link_set_config_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_link_set_enable_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_link_set_ping_timers_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_link_set_pong_count_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_link_set_priority_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_log_get_loglevel_id_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_log_get_loglevel_name_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_log_get_loglevel_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_log_get_subsystem_id_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_log_get_subsystem_name_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_log_set_loglevel_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_recv_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_send_compress_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_send_crypto_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_send_loopback_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_send_sync_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_send_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/api_knet_strtoaddr_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/fun_acl_check_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/fun_config_crypto_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/fun_pmtud_crypto_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/int_links_acl_ip_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/int_timediff_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/knet_bench_test — test-entry — owner kronosnet
/usr/lib64/kronosnet/tests/pckt_test — test-entry — owner kronosnet
```

</details>

<a id="build"></a>
<a id="installation"></a>

## Build, installation and smoke commands

<details>
<summary>Recorded installation and smoke commands for all four configurations</summary>

<a id="x86_64-off"></a>

### x86_64 tests OFF

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/kronosnet-1.33-3.1.nor.it20261201off.x86_64.rpm
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' kronosnet
```

Exit: 0.

```sh
dnf check
```

Exit: 0.

```sh
rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}
'
```

Exit: 0.

```sh
python3 -c 'import ctypes; ctypes.CDLL("libknet.so.1"); print("libknet load OK")'
```

Exit: 0.

<a id="x86_64-on"></a>

### x86_64 tests ON

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/kronosnet-1.33-3.1.nor.it20261201on.x86_64.rpm
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' kronosnet
```

Exit: 0.

```sh
dnf check
```

Exit: 0.

```sh
rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}
'
```

Exit: 0.

```sh
python3 -c 'import ctypes; ctypes.CDLL("libknet.so.1"); print("libknet load OK")'
```

Exit: 0.

<a id="riscv64-off"></a>

### riscv64 tests OFF

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/kronosnet-1.33-3.1.nor.it20261201off.riscv64.rpm
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' kronosnet
```

Exit: 0.

```sh
dnf check
```

Exit: 0.

```sh
rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}
'
```

Exit: 0.

```sh
python3 -c 'import ctypes; ctypes.CDLL("libknet.so.1"); print("libknet load OK")'
```

Exit: 0.

<a id="riscv64-on"></a>

### riscv64 tests ON

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/kronosnet-1.33-3.1.nor.it20261201on.riscv64.rpm
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' kronosnet
```

Exit: 0.

```sh
dnf check
```

Exit: 0.

```sh
rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}
'
```

Exit: 0.

```sh
python3 -c 'import ctypes; ctypes.CDLL("libknet.so.1"); print("libknet load OK")'
```

Exit: 0.

</details>

<a id="test-results"></a>

## Installed-test commands and results

- **x86_64:** [every command, argument and output](x86_64-commands-and-output.md).
- **riscv64:** [every command, argument and output](riscv64-commands-and-output.md).

The per-entry prerequisites and skip output are retained in the linked logs.

## Saved scripts and logs

[Actual scripts, configuration, complete original logs and input identities](appendix.md).

<a id="source-and-artifacts"></a>

## Source binding

```json
{
  "currentbase": "68cefa7f59840545a2415866c66c2ff55e86046d",
  "currenthead": "73298129bd412cba22ccdaf20b68777f45537749",
  "currenttree": "bd0cee8bbb8ece7b09012be0f7cd1e7e1e823180",
  "testedhead": "ae6e1deac76ed812f3098c1304a5eeec216c3274",
  "testedtree": "bd0cee8bbb8ece7b09012be0f7cd1e7e1e823180",
  "spec_sha256": "ff04f54bbdfb6eeb440b9b6a08d4acaa1f73271a19ca47b67c3bbcddf2e09574",
  "input_equivalent": true
}
```

