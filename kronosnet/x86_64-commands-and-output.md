# kronosnet 1.33 · x86_64

[Package](README.md) · [Scripts and logs](appendix.md) · [OBS](https://build.openruyi.cn/package/show/home:berial:installed-tests-20261126/kronosnet)

Check network handles, host and link APIs, data transfer, compression and encryption.

Test environment · openRuyi Creek container on a Fedora 44 VMware VM. OBS RPMs with openRuyi Base dependencies.

| Tests | Build | Install | Conditional files | Smoke | Installed tests |
|---|---|---|---|---|---|
| [OFF](#x86_64-off) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/x86_64/x86_64/kronosnet/_log?nostream=1) | PASS | absent | PASS | No conditional tests |
| [ON](#x86_64-on) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/x86_64-tests-on/x86_64/kronosnet/_log?nostream=1) | PASS | present | PASS | 79 entries (78 passed, 1 limited) |

The x86_64 handle-limit scenario exceeds the VM’s memory and thread budget.

<a id="x86_64-off"></a>

## Tests OFF

[Build log](evidence/x86_64-off-build.log.gz) · [Run scripts and logs](https://github.com/berial23/openRuyi/blob/55c8171fdb8f3a6b4a1a2d717c1652b0764bf41f/kronosnet/appendix.md)


<details>
<summary>Installation, verification and smoke commands</summary>

**install** · exit 0

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/kronosnet-1.33-3.1.nor.it20261201off.x86_64.rpm
```

**installed-nevra** · exit 0

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' kronosnet
```

**dependency-check** · exit 0

```sh
dnf check
```

**smoke-0** · exit 0

```sh
python3 -c 'import ctypes; ctypes.CDLL("libknet.so.1"); print("libknet load OK")'
```

</details>

<a id="x86_64-on"></a>

## Tests ON

[Build log](evidence/x86_64-on-build.log.gz) · [Run scripts and logs](https://github.com/berial23/openRuyi/blob/55c8171fdb8f3a6b4a1a2d717c1652b0764bf41f/kronosnet/appendix.md)

### Installed tests · ON

78 of 79 entries invoked. Only entry results were reported.

| Test item | Entry result | Cases | Case outcomes |
|---|---|---:|---|
| [<code>api_knet_addrtostr_test</code>](#on-1) | PASS | — | — |
| [<code>api_knet_get_compress_list_test</code>](#on-2) | PASS | — | — |
| [<code>api_knet_get_crypto_list_test</code>](#on-3) | PASS | — | — |
| [<code>api_knet_get_transport_id_by_name_test</code>](#on-4) | PASS | — | — |
| [<code>api_knet_get_transport_list_test</code>](#on-5) | PASS | — | — |
| [<code>api_knet_get_transport_name_by_id_test</code>](#on-6) | PASS | — | — |
| [<code>api_knet_handle_add_datafd_test</code>](#on-7) | PASS | — | — |
| [<code>api_knet_handle_clear_stats_test</code>](#on-8) | PASS | — | — |
| [<code>api_knet_handle_compress_test</code>](#on-9) | PASS | — | — |
| [<code>api_knet_handle_crypto_rx_clear_traffic_test</code>](#on-10) | PASS | — | — |
| [<code>api_knet_handle_crypto_set_config_test</code>](#on-11) | PASS | — | — |
| [<code>api_knet_handle_crypto_test</code>](#on-12) | PASS | — | — |
| [<code>api_knet_handle_crypto_use_config_test</code>](#on-13) | PASS | — | — |
| [<code>api_knet_handle_enable_access_lists_test</code>](#on-14) | PASS | — | — |
| [<code>api_knet_handle_enable_filter_test</code>](#on-15) | PASS | — | — |
| [<code>api_knet_handle_enable_pmtud_notify_test</code>](#on-16) | PASS | — | — |
| [<code>api_knet_handle_enable_sock_notify_test</code>](#on-17) | PASS | — | — |
| [<code>api_knet_handle_free_test</code>](#on-18) | PASS | — | — |
| [<code>api_knet_handle_get_channel_test</code>](#on-19) | PASS | — | — |
| [<code>api_knet_handle_get_datafd_test</code>](#on-20) | PASS | — | — |
| [<code>api_knet_handle_get_stats_test</code>](#on-21) | PASS | — | — |
| [<code>api_knet_handle_get_transport_reconnect_interval_test</code>](#on-22) | PASS | — | — |
| [<code>api_knet_handle_new_limit_test</code>](#on-23) | BLOCKED | — | — |
| [<code>api_knet_handle_new_test</code>](#on-24) | PASS | — | — |
| [<code>api_knet_handle_pmtud_get_test</code>](#on-25) | PASS | — | — |
| [<code>api_knet_handle_pmtud_getfreq_test</code>](#on-26) | PASS | — | — |
| [<code>api_knet_handle_pmtud_set_test</code>](#on-27) | PASS | — | — |
| [<code>api_knet_handle_pmtud_setfreq_test</code>](#on-28) | PASS | — | — |
| [<code>api_knet_handle_remove_datafd_test</code>](#on-29) | PASS | — | — |
| [<code>api_knet_handle_set_transport_reconnect_interval_test</code>](#on-30) | PASS | — | — |
| [<code>api_knet_handle_setfwd_test</code>](#on-31) | PASS | — | — |
| [<code>api_knet_handle_setprio_dscp_test</code>](#on-32) | PASS | — | — |
| [<code>api_knet_host_add_test</code>](#on-33) | PASS | — | — |
| [<code>api_knet_host_enable_status_change_notify_test</code>](#on-34) | PASS | — | — |
| [<code>api_knet_host_get_host_list_test</code>](#on-35) | PASS | — | — |
| [<code>api_knet_host_get_id_by_host_name_test</code>](#on-36) | PASS | — | — |
| [<code>api_knet_host_get_name_by_host_id_test</code>](#on-37) | PASS | — | — |
| [<code>api_knet_host_get_policy_test</code>](#on-38) | PASS | — | — |
| [<code>api_knet_host_get_status_test</code>](#on-39) | PASS | — | — |
| [<code>api_knet_host_remove_test</code>](#on-40) | PASS | — | — |
| [<code>api_knet_host_set_name_test</code>](#on-41) | PASS | — | — |
| [<code>api_knet_host_set_policy_test</code>](#on-42) | PASS | — | — |
| [<code>api_knet_link_add_acl_test</code>](#on-43) | PASS | — | — |
| [<code>api_knet_link_clear_acl_test</code>](#on-44) | PASS | — | — |
| [<code>api_knet_link_clear_config_test</code>](#on-45) | PASS | — | — |
| [<code>api_knet_link_get_config_test</code>](#on-46) | PASS | — | — |
| [<code>api_knet_link_get_enable_test</code>](#on-47) | PASS | — | — |
| [<code>api_knet_link_get_link_list_test</code>](#on-48) | PASS | — | — |
| [<code>api_knet_link_get_ping_timers_test</code>](#on-49) | PASS | — | — |
| [<code>api_knet_link_get_pong_count_test</code>](#on-50) | PASS | — | — |
| [<code>api_knet_link_get_priority_test</code>](#on-51) | PASS | — | — |
| [<code>api_knet_link_get_status_test</code>](#on-52) | PASS | — | — |
| [<code>api_knet_link_insert_acl_test</code>](#on-53) | PASS | — | — |
| [<code>api_knet_link_rm_acl_test</code>](#on-54) | PASS | — | — |
| [<code>api_knet_link_set_config_test</code>](#on-55) | PASS | — | — |
| [<code>api_knet_link_set_enable_test</code>](#on-56) | PASS | — | — |
| [<code>api_knet_link_set_ping_timers_test</code>](#on-57) | PASS | — | — |
| [<code>api_knet_link_set_pong_count_test</code>](#on-58) | PASS | — | — |
| [<code>api_knet_link_set_priority_test</code>](#on-59) | PASS | — | — |
| [<code>api_knet_log_get_loglevel_id_test</code>](#on-60) | PASS | — | — |
| [<code>api_knet_log_get_loglevel_name_test</code>](#on-61) | PASS | — | — |
| [<code>api_knet_log_get_loglevel_test</code>](#on-62) | PASS | — | — |
| [<code>api_knet_log_get_subsystem_id_test</code>](#on-63) | PASS | — | — |
| [<code>api_knet_log_get_subsystem_name_test</code>](#on-64) | PASS | — | — |
| [<code>api_knet_log_set_loglevel_test</code>](#on-65) | PASS | — | — |
| [<code>api_knet_recv_test</code>](#on-66) | PASS | — | — |
| [<code>api_knet_send_compress_test</code>](#on-67) | PASS | — | — |
| [<code>api_knet_send_crypto_test</code>](#on-68) | PASS | — | — |
| [<code>api_knet_send_loopback_test</code>](#on-69) | PASS | — | — |
| [<code>api_knet_send_sync_test</code>](#on-70) | PASS | — | — |
| [<code>api_knet_send_test</code>](#on-71) | PASS | — | — |
| [<code>api_knet_strtoaddr_test</code>](#on-72) | PASS | — | — |
| [<code>fun_acl_check_test</code>](#on-73) | PASS | — | — |
| [<code>fun_config_crypto_test</code>](#on-74) | PASS | — | — |
| [<code>fun_pmtud_crypto_test</code>](#on-75) | PASS | — | — |
| [<code>int_links_acl_ip_test</code>](#on-76) | PASS | — | — |
| [<code>int_timediff_test</code>](#on-77) | PASS | — | — |
| [<code>knet_bench_test</code>](#on-78) | PASS | — | — |
| [<code>pckt_test</code>](#on-79) | PASS | — | — |

<a id="on-1"></a>

### 1. api_knet_addrtostr_test

**PASS** · exit 0 · UID 0 · <code>entry-00000.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_addrtostr_test
```

<a id="on-2"></a>

### 2. api_knet_get_compress_list_test

**PASS** · exit 0 · UID 0 · <code>entry-00001.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_get_compress_list_test
```

<a id="on-3"></a>

### 3. api_knet_get_crypto_list_test

**PASS** · exit 0 · UID 0 · <code>entry-00002.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_get_crypto_list_test
```

<a id="on-4"></a>

### 4. api_knet_get_transport_id_by_name_test

**PASS** · exit 0 · UID 0 · <code>entry-00003.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_get_transport_id_by_name_test
```

<a id="on-5"></a>

### 5. api_knet_get_transport_list_test

**PASS** · exit 0 · UID 0 · <code>entry-00004.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_get_transport_list_test
```

<a id="on-6"></a>

### 6. api_knet_get_transport_name_by_id_test

**PASS** · exit 0 · UID 0 · <code>entry-00005.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_get_transport_name_by_id_test
```

<a id="on-7"></a>

### 7. api_knet_handle_add_datafd_test

**PASS** · exit 0 · UID 0 · <code>entry-00006.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_add_datafd_test
```

<a id="on-8"></a>

### 8. api_knet_handle_clear_stats_test

**PASS** · exit 0 · UID 0 · <code>entry-00007.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_clear_stats_test
```

<a id="on-9"></a>

### 9. api_knet_handle_compress_test

**PASS** · exit 0 · UID 0 · <code>entry-00008.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_compress_test
```

<a id="on-10"></a>

### 10. api_knet_handle_crypto_rx_clear_traffic_test

**PASS** · exit 0 · UID 0 · <code>entry-00009.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_crypto_rx_clear_traffic_test
```

<a id="on-11"></a>

### 11. api_knet_handle_crypto_set_config_test

**PASS** · exit 0 · UID 0 · <code>entry-00010.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_crypto_set_config_test
```

<a id="on-12"></a>

### 12. api_knet_handle_crypto_test

**PASS** · exit 0 · UID 0 · <code>entry-00011.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_crypto_test
```

<a id="on-13"></a>

### 13. api_knet_handle_crypto_use_config_test

**PASS** · exit 0 · UID 0 · <code>entry-00012.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_crypto_use_config_test
```

<a id="on-14"></a>

### 14. api_knet_handle_enable_access_lists_test

**PASS** · exit 0 · UID 0 · <code>entry-00013.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_enable_access_lists_test
```

<a id="on-15"></a>

### 15. api_knet_handle_enable_filter_test

**PASS** · exit 0 · UID 0 · <code>entry-00014.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_enable_filter_test
```

<a id="on-16"></a>

### 16. api_knet_handle_enable_pmtud_notify_test

**PASS** · exit 0 · UID 0 · <code>entry-00015.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_enable_pmtud_notify_test
```

<a id="on-17"></a>

### 17. api_knet_handle_enable_sock_notify_test

**PASS** · exit 0 · UID 0 · <code>entry-00016.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_enable_sock_notify_test
```

<a id="on-18"></a>

### 18. api_knet_handle_free_test

**PASS** · exit 0 · UID 0 · <code>entry-00017.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_free_test
```

<a id="on-19"></a>

### 19. api_knet_handle_get_channel_test

**PASS** · exit 0 · UID 0 · <code>entry-00018.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_get_channel_test
```

<a id="on-20"></a>

### 20. api_knet_handle_get_datafd_test

**PASS** · exit 0 · UID 0 · <code>entry-00019.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_get_datafd_test
```

<a id="on-21"></a>

### 21. api_knet_handle_get_stats_test

**PASS** · exit 0 · UID 0 · <code>entry-00020.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_get_stats_test
```

<a id="on-22"></a>

### 22. api_knet_handle_get_transport_reconnect_interval_test

**PASS** · exit 0 · UID 0 · <code>entry-00021.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_get_transport_reconnect_interval_test
```

<a id="on-23"></a>

### 23. api_knet_handle_new_limit_test

**BLOCKED** · not run

Installed path · <code>/usr/lib64/kronosnet/tests/api_knet_handle_new_limit_test</code>

Upstream allocates 255 simultaneous handles (about 1785 worker threads). The initial 4 GiB run was killed near handle 48; this VM cannot provision the larger 24 GiB reference run.

<a id="on-24"></a>

### 24. api_knet_handle_new_test

**PASS** · exit 0 · UID 0 · <code>entry-00023.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_new_test
```

<a id="on-25"></a>

### 25. api_knet_handle_pmtud_get_test

**PASS** · exit 0 · UID 0 · <code>entry-00024.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_pmtud_get_test
```

<a id="on-26"></a>

### 26. api_knet_handle_pmtud_getfreq_test

**PASS** · exit 0 · UID 0 · <code>entry-00025.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_pmtud_getfreq_test
```

<a id="on-27"></a>

### 27. api_knet_handle_pmtud_set_test

**PASS** · exit 0 · UID 0 · <code>entry-00026.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_pmtud_set_test
```

<a id="on-28"></a>

### 28. api_knet_handle_pmtud_setfreq_test

**PASS** · exit 0 · UID 0 · <code>entry-00027.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_pmtud_setfreq_test
```

<a id="on-29"></a>

### 29. api_knet_handle_remove_datafd_test

**PASS** · exit 0 · UID 0 · <code>entry-00028.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_remove_datafd_test
```

<a id="on-30"></a>

### 30. api_knet_handle_set_transport_reconnect_interval_test

**PASS** · exit 0 · UID 0 · <code>entry-00029.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_set_transport_reconnect_interval_test
```

<a id="on-31"></a>

### 31. api_knet_handle_setfwd_test

**PASS** · exit 0 · UID 0 · <code>entry-00030.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_setfwd_test
```

<a id="on-32"></a>

### 32. api_knet_handle_setprio_dscp_test

**PASS** · exit 0 · UID 0 · <code>entry-00031.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_setprio_dscp_test
```

<a id="on-33"></a>

### 33. api_knet_host_add_test

**PASS** · exit 0 · UID 0 · <code>entry-00032.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_host_add_test
```

<a id="on-34"></a>

### 34. api_knet_host_enable_status_change_notify_test

**PASS** · exit 0 · UID 0 · <code>entry-00033.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_host_enable_status_change_notify_test
```

<a id="on-35"></a>

### 35. api_knet_host_get_host_list_test

**PASS** · exit 0 · UID 0 · <code>entry-00034.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_host_get_host_list_test
```

<a id="on-36"></a>

### 36. api_knet_host_get_id_by_host_name_test

**PASS** · exit 0 · UID 0 · <code>entry-00035.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_host_get_id_by_host_name_test
```

<a id="on-37"></a>

### 37. api_knet_host_get_name_by_host_id_test

**PASS** · exit 0 · UID 0 · <code>entry-00036.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_host_get_name_by_host_id_test
```

<a id="on-38"></a>

### 38. api_knet_host_get_policy_test

**PASS** · exit 0 · UID 0 · <code>entry-00037.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_host_get_policy_test
```

<a id="on-39"></a>

### 39. api_knet_host_get_status_test

**PASS** · exit 0 · UID 0 · <code>entry-00038.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_host_get_status_test
```

<a id="on-40"></a>

### 40. api_knet_host_remove_test

**PASS** · exit 0 · UID 0 · <code>entry-00039.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_host_remove_test
```

<a id="on-41"></a>

### 41. api_knet_host_set_name_test

**PASS** · exit 0 · UID 0 · <code>entry-00040.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_host_set_name_test
```

<a id="on-42"></a>

### 42. api_knet_host_set_policy_test

**PASS** · exit 0 · UID 0 · <code>entry-00041.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_host_set_policy_test
```

<a id="on-43"></a>

### 43. api_knet_link_add_acl_test

**PASS** · exit 0 · UID 0 · <code>entry-00042.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_link_add_acl_test
```

<a id="on-44"></a>

### 44. api_knet_link_clear_acl_test

**PASS** · exit 0 · UID 0 · <code>entry-00043.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_link_clear_acl_test
```

<a id="on-45"></a>

### 45. api_knet_link_clear_config_test

**PASS** · exit 0 · UID 0 · <code>entry-00044.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_link_clear_config_test
```

<a id="on-46"></a>

### 46. api_knet_link_get_config_test

**PASS** · exit 0 · UID 0 · <code>entry-00045.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_link_get_config_test
```

<a id="on-47"></a>

### 47. api_knet_link_get_enable_test

**PASS** · exit 0 · UID 0 · <code>entry-00046.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_link_get_enable_test
```

<a id="on-48"></a>

### 48. api_knet_link_get_link_list_test

**PASS** · exit 0 · UID 0 · <code>entry-00047.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_link_get_link_list_test
```

<a id="on-49"></a>

### 49. api_knet_link_get_ping_timers_test

**PASS** · exit 0 · UID 0 · <code>entry-00048.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_link_get_ping_timers_test
```

<a id="on-50"></a>

### 50. api_knet_link_get_pong_count_test

**PASS** · exit 0 · UID 0 · <code>entry-00049.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_link_get_pong_count_test
```

<a id="on-51"></a>

### 51. api_knet_link_get_priority_test

**PASS** · exit 0 · UID 0 · <code>entry-00050.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_link_get_priority_test
```

<a id="on-52"></a>

### 52. api_knet_link_get_status_test

**PASS** · exit 0 · UID 0 · <code>entry-00051.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_link_get_status_test
```

<a id="on-53"></a>

### 53. api_knet_link_insert_acl_test

**PASS** · exit 0 · UID 0 · <code>entry-00052.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_link_insert_acl_test
```

<a id="on-54"></a>

### 54. api_knet_link_rm_acl_test

**PASS** · exit 0 · UID 0 · <code>entry-00053.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_link_rm_acl_test
```

<a id="on-55"></a>

### 55. api_knet_link_set_config_test

**PASS** · exit 0 · UID 0 · <code>entry-00054.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_link_set_config_test
```

<a id="on-56"></a>

### 56. api_knet_link_set_enable_test

**PASS** · exit 0 · UID 0 · <code>entry-00055.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_link_set_enable_test
```

<a id="on-57"></a>

### 57. api_knet_link_set_ping_timers_test

**PASS** · exit 0 · UID 0 · <code>entry-00056.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_link_set_ping_timers_test
```

<a id="on-58"></a>

### 58. api_knet_link_set_pong_count_test

**PASS** · exit 0 · UID 0 · <code>entry-00057.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_link_set_pong_count_test
```

<a id="on-59"></a>

### 59. api_knet_link_set_priority_test

**PASS** · exit 0 · UID 0 · <code>entry-00058.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_link_set_priority_test
```

<a id="on-60"></a>

### 60. api_knet_log_get_loglevel_id_test

**PASS** · exit 0 · UID 0 · <code>entry-00059.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_log_get_loglevel_id_test
```

<a id="on-61"></a>

### 61. api_knet_log_get_loglevel_name_test

**PASS** · exit 0 · UID 0 · <code>entry-00060.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_log_get_loglevel_name_test
```

<a id="on-62"></a>

### 62. api_knet_log_get_loglevel_test

**PASS** · exit 0 · UID 0 · <code>entry-00061.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_log_get_loglevel_test
```

<a id="on-63"></a>

### 63. api_knet_log_get_subsystem_id_test

**PASS** · exit 0 · UID 0 · <code>entry-00062.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_log_get_subsystem_id_test
```

<a id="on-64"></a>

### 64. api_knet_log_get_subsystem_name_test

**PASS** · exit 0 · UID 0 · <code>entry-00063.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_log_get_subsystem_name_test
```

<a id="on-65"></a>

### 65. api_knet_log_set_loglevel_test

**PASS** · exit 0 · UID 0 · <code>entry-00064.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_log_set_loglevel_test
```

<a id="on-66"></a>

### 66. api_knet_recv_test

**PASS** · exit 0 · UID 0 · <code>entry-00065.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_recv_test
```

<a id="on-67"></a>

### 67. api_knet_send_compress_test

**PASS** · exit 0 · UID 0 · <code>entry-00066.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_send_compress_test
```

<a id="on-68"></a>

### 68. api_knet_send_crypto_test

**PASS** · exit 0 · UID 0 · <code>entry-00067.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_send_crypto_test
```

<a id="on-69"></a>

### 69. api_knet_send_loopback_test

**PASS** · exit 0 · UID 0 · <code>entry-00068.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_send_loopback_test
```

<a id="on-70"></a>

### 70. api_knet_send_sync_test

**PASS** · exit 0 · UID 0 · <code>entry-00069.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_send_sync_test
```

<a id="on-71"></a>

### 71. api_knet_send_test

**PASS** · exit 0 · UID 0 · <code>entry-00070.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_send_test
```

<a id="on-72"></a>

### 72. api_knet_strtoaddr_test

**PASS** · exit 0 · UID 0 · <code>entry-00071.log</code>

```sh
/usr/lib64/kronosnet/tests/api_knet_strtoaddr_test
```

<a id="on-73"></a>

### 73. fun_acl_check_test

**PASS** · exit 0 · UID 0 · <code>entry-00072.log</code>

```sh
/usr/lib64/kronosnet/tests/fun_acl_check_test
```

<a id="on-74"></a>

### 74. fun_config_crypto_test

**PASS** · exit 0 · UID 0 · <code>entry-00073.log</code>

```sh
/usr/lib64/kronosnet/tests/fun_config_crypto_test
```

<a id="on-75"></a>

### 75. fun_pmtud_crypto_test

**PASS** · exit 0 · <code>supplements/extended-sweep/full-sweep.log</code>

```sh
/usr/lib64/kronosnet/tests/fun_pmtud_crypto_test
```

<a id="on-76"></a>

### 76. int_links_acl_ip_test

**PASS** · exit 0 · UID 0 · <code>entry-00075.log</code>

```sh
/usr/lib64/kronosnet/tests/int_links_acl_ip_test
```

<a id="on-77"></a>

### 77. int_timediff_test

**PASS** · exit 0 · UID 0 · <code>entry-00076.log</code>

```sh
/usr/lib64/kronosnet/tests/int_timediff_test
```

<a id="on-78"></a>

### 78. knet_bench_test

**PASS** · exit 0 · UID 0 · <code>entry-00077.log</code>

```sh
python3 -c 'import subprocess,sys
p=sys.argv[1];common=['"'"'-n'"'"','"'"'1,UDP/127.0.0.1'"'"','"'"'-n'"'"','"'"'2,UDP/127.0.0.2'"'"','"'"'-b'"'"','"'"'55200'"'"','"'"'-T'"'"','"'"'perf-by-time'"'"','"'"'-s'"'"','"'"'1'"'"','"'"'-S'"'"','"'"'1'"'"','"'"'-x'"'"','"'"'128'"'"','"'"'-v'"'"','"'"'-a'"'"']
children=[subprocess.Popen([p,'"'"'-t'"'"',str(i)]+common,stdout=subprocess.PIPE,stderr=subprocess.STDOUT) for i in [1,2]]
ok=True
for i,c in enumerate(children,1):
 try:out=c.communicate(timeout=90)[0]
 except subprocess.TimeoutExpired:c.kill();out=c.communicate()[0];ok=False
 print('"'"'NODE'"'"',i,'"'"'EXIT'"'"',c.returncode,flush=True);sys.stdout.buffer.write(out);sys.stdout.flush();ok=ok and c.returncode==0
sys.exit(0 if ok else 1)
' /usr/lib64/kronosnet/tests/knet_bench_test
```

<a id="on-79"></a>

### 79. pckt_test

**PASS** · exit 0 · UID 0 · <code>entry-00078.log</code>

```sh
/usr/lib64/kronosnet/tests/pckt_test
```


<details>
<summary>Installation, verification and smoke commands</summary>

**install** · exit 0

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/kronosnet-1.33-3.1.nor.it20261201on.x86_64.rpm
```

**installed-nevra** · exit 0

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' kronosnet
```

**dependency-check** · exit 0

```sh
dnf check
```

**rpm-verify** · exit 0

```sh
rpm -V kronosnet
```

**smoke-0** · exit 0

```sh
python3 -c 'import ctypes; ctypes.CDLL("libknet.so.1"); print("libknet load OK")'
```

</details>
