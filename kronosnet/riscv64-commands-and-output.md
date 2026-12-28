# kronosnet · riscv64 · Record some test commands, actual outputs and results

**Installed tests** · With `--enable-install-tests`, Kronosnet installs 79 API and functional tests for network links, transports and packet delivery.

| Arch | `%bcond tests` | Entries | Passed | Skipped | Failed | Blocked |
|---|---|---:|---:|---:|---:|---:|
| x86_64 | 0 (off) | 0 | – | – | – | – |
| x86_64 | 1 (on) | 79 | 78 | 0 | 0 | 1 |
| riscv64 | 0 (off) | 0 | – | – | – | – |
| riscv64 | 1 (on) | 79 | 79 | 0 | 0 | 0 |

The x86_64 VM lacked the resources to create the 255 simultaneous handles required by `api_knet_handle_new_limit_test`.

<a id="riscv64-off"></a>

<a id="riscv64-on"></a>

<a id="on-1"></a>

## 1. api_knet_addrtostr_test · PASS

Format a network address as text.

```sh
/usr/lib64/kronosnet/tests/api_knet_addrtostr_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Checking knet_addrtostr with invalid ss
Checking knet_addrtostr with invalid sslen
Checking knet_addrtostr with invalid addr_str
Checking knet_addrtostr with invalid port_str
Checking knet_addrtostr with valid data (192.168.0.1:50000)
Checking knet_addrtostr with valid data ([fd00::1]:50000)
```

</details>

<a id="on-2"></a>

## 2. api_knet_get_compress_list_test · PASS

List available compression algorithms.

```sh
/usr/lib64/kronosnet/tests/api_knet_get_compress_list_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Test knet_get_compress_list with no entries_list
Test knet_get_compress_list with no compress_list (get number of entries)
Test knet_get_compress_list with valid data
Detected compress: zlib
Detected compress: lz4
Detected compress: lz4hc
Detected compress: lzo2
Detected compress: lzma
Detected compress: bzip2
Detected compress: zstd
```

</details>

<a id="on-3"></a>

## 3. api_knet_get_crypto_list_test · PASS

List available cryptographic providers.

```sh
/usr/lib64/kronosnet/tests/api_knet_get_crypto_list_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Test knet_handle_get_crypto_list with no entries_list
Test knet_get_crypto_list with no crypto_list (get number of entries)
Test knet_get_crypto_list with valid data
Detected crypto: nss
Detected crypto: openssl
```

</details>

<a id="on-4"></a>

## 4. api_knet_get_transport_id_by_name_test · PASS

Look up a transport ID by name.

```sh
/usr/lib64/kronosnet/tests/api_knet_get_transport_id_by_name_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Test knet_get_transport_id_by_name with no name
Test knet_get_transport_id_by_name with incorrect name
Test knet_get_transport_id_by_name with correct values
```

</details>

<a id="on-5"></a>

## 5. api_knet_get_transport_list_test · PASS

List supported transports.

```sh
/usr/lib64/kronosnet/tests/api_knet_get_transport_list_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Test knet_get_transport_list with no entries_list
Test knet_get_transport_list with no transport_list (get number of entries)
Test knet_get_transport_list with valid data
Detected transport: LOOPBACK id: 0 properties: 0
Detected transport: UDP id: 1 properties: 0
Detected transport: SCTP id: 2 properties: 0
```

</details>

<a id="on-6"></a>

## 6. api_knet_get_transport_name_by_id_test · PASS

Look up a transport name by ID.

```sh
/usr/lib64/kronosnet/tests/api_knet_get_transport_name_by_id_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Test knet_get_transport_name_by_id with incorrect transport
Test knet_get_transport_name_by_id with correct values
```

</details>

<a id="on-7"></a>

## 7. api_knet_handle_add_datafd_test · PASS

Attach a data file descriptor to a handle.

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_add_datafd_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Test knet_handle_add_datafd incorrect knet_h
knet_handle_new at 0x3f93f76010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_handle_add_datafd with no datafd
FOS: knet_handle_add_datafd(knet_h1, NULL, &channel)
Test knet_handle_add_datafd with no channel
FOS: knet_handle_add_datafd(knet_h1, &datafd, NULL)
Test knet_handle_add_datafd with invalid channel
FOS: knet_handle_add_datafd(knet_h1, &datafd, &channel)
Test knet_handle_add_datafd with no socknotify
FOS: knet_handle_add_datafd(knet_h1, &datafd, &channel)
[knet]: [ERROR] handle: Adding datafd requires sock notify callback enabled!
Test knet_handle_add_datafd with automatic config values
FOE: knet_handle_enable_sock_notify(knet_h1, &private_data, sock_notify)
[knet]: [debug] handle: sock_notify_fn enabled
FOE: knet_handle_add_datafd(knet_h1, &datafd, &channel)
got datafd: 16 channel: 0
Test knet_handle_add_datafd with duplicated datafd
FOS: knet_handle_add_datafd(knet_h1, &datafd, &channel)
[knet]: [ERROR] handle: requested datafd: 16 already exist in index: 0
Test knet_handle_add_datafd with busy channel
FOS: knet_handle_add_datafd(knet_h1, &datafd, &channel)
FOE: knet_handle_remove_datafd(knet_h1, datafd)
Test knet_handle_add_datafd with no available channels
FOE: knet_handle_add_datafd(knet_h1, &datafdmax[i], &channels[i])
FOE: knet_handle_add_datafd(knet_h1, &datafdmax[i], &channels[i])
FOE: knet_handle_add_datafd(knet_h1, &datafdmax[i], &channels[i])
FOE: knet_handle_add_datafd(knet_h1, &datafdmax[i], &channels[i])
FOE: knet_handle_add_datafd(knet_h1, &datafdmax[i], &channels[i])
FOE: knet_handle_add_datafd(knet_h1, &datafdmax[i], &channels[i])
FOE: knet_handle_add_datafd(knet_h1, &datafdmax[i], &channels[i])
FOE: knet_handle_add_datafd(knet_h1, &datafdmax[i], &channels[i])
FOE: knet_handle_add_datafd(knet_h1, &datafdmax[i], &channels[i])
FOE: knet_handle_add_datafd(knet_h1, &datafdmax[i], &channels[i])
FOE: knet_handle_add_datafd(knet_h1, &datafdmax[i], &channels[i])
FOE: knet_handle_add_datafd(knet_h1, &datafdmax[i], &channels[i])
FOE: knet_handle_add_datafd(knet_h1, &datafdmax[i], &channels[i])
FOE: knet_handle_add_datafd(knet_h1, &datafdmax[i], &channels[i])
FOE: knet_handle_add_datafd(knet_h1, &datafdmax[i], &channels[i])
FOE: knet_handle_add_datafd(knet_h1, &datafdmax[i], &channels[i])
FOE: knet_handle_add_datafd(knet_h1, &datafdmax[i], &channels[i])
FOE: knet_handle_add_datafd(knet_h1, &datafdmax[i], &channels[i])
FOE: knet_handle_add_datafd(knet_h1, &datafdmax[i], &channels[i])
FOE: knet_handle_add_datafd(knet_h1, &datafdmax[i], &channels[i])
FOE: knet_handle_add_datafd(knet_h1, &datafdmax[i], &channels[i])
FOE: knet_handle_add_datafd(knet_h1, &datafdmax[i], &channels[i])
FOE: knet_handle_add_datafd(knet_h1, &datafdmax[i], &channels[i])
FOE: knet_handle_add_datafd(knet_h1, &datafdmax[i], &channels[i])
FOE: knet_handle_add_datafd(knet_h1, &datafdmax[i], &channels[i])
FOE: knet_handle_add_datafd(knet_h1, &datafdmax[i], &channels[i])
FOE: knet_handle_add_datafd(knet_h1, &datafdmax[i], &channels[i])
FOE: knet_handle_add_datafd(knet_h1, &datafdmax[i], &channels[i])
FOE: knet_handle_add_datafd(knet_h1, &datafdmax[i], &channels[i])
FOE: knet_handle_add_datafd(knet_h1, &datafdmax[i], &channels[i])
FOE: knet_handle_add_datafd(knet_h1, &datafdmax[i], &channels[i])
FOE: knet_handle_add_datafd(knet_h1, &datafdmax[i], &channels[i])
FOS: knet_handle_add_datafd(knet_h1, &datafd, &channel)
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

</details>

<a id="on-8"></a>

## 8. api_knet_handle_clear_stats_test · PASS

Reset handle statistics.

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_clear_stats_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Test knet_handle_clear_stats incorrect knet_h
knet_handle_new at 0x3f92da2010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_send with valid data
FOE: knet_handle_enable_sock_notify(knet_h1, &private_data, sock_notify)
[knet]: [debug] handle: sock_notify_fn enabled
FOE: knet_handle_add_datafd(knet_h1, &datafd, &channel)
FOE: knet_host_add(knet_h1, 1)
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 0, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 18
[knet]: [debug] transport: PMTUDISC enabled on socket: 18
[knet]: [debug] udp: IP_RECVERR enabled on socket: 18
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 18
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 18
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_set_enable(knet_h1, 1, 0, 1)
FOE: knet_handle_setfwd(knet_h1, 1)
[knet]: [debug] handle: Data forwarding is enabled
FOE: wait_for_host(knet_h1, 1, 10, logfds[0], stdout)
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [debug] rx: host: 1 link: 0 received pong: 1
[knet]: [debug] rx: host: 1 link: 0 received pong: 2
[knet]: [debug] rx: host: 1 link: 0 received pong: 3
[knet]: [debug] rx: host: 1 link: 0 received pong: 4
[knet]: [debug] rx: host: 1 link: 0 received pong: 5
[knet]: [info] rx: host: 1 link: 0 is up
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [debug] host: host_status_change_notify_fn disabled
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] pmtud: Starting PMTUD for host: 1 link: 0
[knet]: [info] pmtud: PMTUD link change for host: 1 link: 0 from 522 to 65481
[knet]: [debug] pmtud: PMTUD completed for host: 1 link: 0 current link mtu: 65481
[knet]: [info] pmtud: Global data MTU changed to: 65481
FOE: wait_for_packet(knet_h1, 10, datafd, logfds[0], stdout)
FOE: knet_link_get_status(knet_h1, 1, 0, &link_status, sizeof(link_status))
Test knet_clear_stats (link)
FOE: knet_handle_clear_stats(knet_h1, KNET_CLEARSTATS_HANDLE_AND_LINK)
FOE: knet_link_get_status(knet_h1, 1, 0, &link_status, sizeof(link_status))
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [debug] link: host: 1 link: 0 is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] dstcache: Unable to find host: 1
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

</details>

<a id="on-9"></a>

## 9. api_knet_handle_compress_test · PASS

Configure data compression.

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_compress_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Test knet_handle_compress incorrect knet_h
knet_handle_new at 0x3f96c23010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_handle_compress with invalid cfg
FOS: knet_handle_compress(knet_h1, NULL)
Test knet_handle_compress with un-initialized cfg
FOS: knet_handle_compress(knet_h1, &knet_handle_compress_cfg)
[knet]: [ERROR] compress: compress model  not supported
Test knet_handle_compress with none compress model (disable compress)
FOE: knet_handle_compress(knet_h1, &knet_handle_compress_cfg)
[knet]: [debug] compress: Initializing compress module [none/0/0]
Test knet_handle_compress with bzip2 (no default) with negative level (-3)
FOS: knet_handle_compress(knet_h1, &knet_handle_compress_cfg)
[knet]: [debug] compress: Initializing compress module [bzip2/-3/0]
[knet]: [debug] compress: resetting compression threshold to default (100)
[knet]: [info] common: compress_bzip2.so has been loaded from /usr/lib64/kronosnet/compress_bzip2.so
[knet]: [ERROR] bzip2comp: bzip2 compress unknown error -2
[knet]: [ERROR] compress: Unable to compress test buffer. Please check your compression settings: Invalid argument
Test knet_handle_compress with zlib compress and not effective compression level (0)
FOE: knet_handle_compress(knet_h1, &knet_handle_compress_cfg)
[knet]: [debug] compress: Initializing compress module [zlib/0/0]
[knet]: [debug] compress: resetting compression threshold to default (100)
[knet]: [info] common: compress_zlib.so has been loaded from /usr/lib64/kronosnet/compress_zlib.so
[knet]: [WARNING] compress: Requested compression level (0) did not generate any compressed data (source: 65562 destination: 65578)
[knet]: [WARNING] compress: Requested compression level (0) did not work, switching to default (-1)
Test knet_handle_compress with zlib compress and negative level (-2)
FOS: knet_handle_compress(knet_h1, &knet_handle_compress_cfg)
[knet]: [debug] compress: Initializing compress module [zlib/-2/0]
[knet]: [debug] compress: resetting compression threshold to default (100)
[knet]: [ERROR] zlibcomp: zlib compress stream error
[knet]: [ERROR] compress: Unable to compress test buffer. Please check your compression settings: Invalid argument
Test knet_handle_compress with zlib compress and excessive compress level
FOS: knet_handle_compress(knet_h1, &knet_handle_compress_cfg)
[knet]: [debug] compress: Initializing compress module [zlib/10/0]
[knet]: [debug] compress: resetting compression threshold to default (100)
[knet]: [ERROR] zlibcomp: zlib compress stream error
[knet]: [ERROR] compress: Unable to compress test buffer. Please check your compression settings: Invalid argument
Test knet_handle_compress with zlib compress and excessive compress threshold
FOS: knet_handle_compress(knet_h1, &knet_handle_compress_cfg)
[knet]: [debug] compress: Initializing compress module [zlib/1/65537]
[knet]: [ERROR] compress: compress threshold cannot be higher than KNET_MAX_PACKET_SIZE (65536).
Test knet_handle_compress with zlib compress model normal compress level and threshold
FOE: knet_handle_compress(knet_h1, &knet_handle_compress_cfg)
[knet]: [debug] compress: Initializing compress module [zlib/1/64]
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

</details>

<a id="on-10"></a>

## 10. api_knet_handle_crypto_rx_clear_traffic_test · PASS

Check how the receiver handles unencrypted traffic.

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_crypto_rx_clear_traffic_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Test knet_handle_crypto_rx_clear_traffic incorrect knet_h
knet_handle_new at 0x3f983b6010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_handle_crypto_rx_clear_traffic with invalid value
FOS: knet_handle_crypto_rx_clear_traffic(knet_h1, 2)
Test knet_handle_crypto_rx_clear_traffic with valid value KNET_CRYPTO_RX_ALLOW_CLEAR_TRAFFIC
FOE: knet_handle_crypto_rx_clear_traffic(knet_h1, KNET_CRYPTO_RX_ALLOW_CLEAR_TRAFFIC)
[knet]: [debug] crypto: Both crypto and clear traffic allowed for RX
Test knet_handle_crypto_rx_clear_traffic with valid value KNET_CRYPTO_RX_DISALLOW_CLEAR_TRAFFIC
FOE: knet_handle_crypto_rx_clear_traffic(knet_h1, KNET_CRYPTO_RX_DISALLOW_CLEAR_TRAFFIC)
[knet]: [debug] crypto: Only crypto traffic allowed for RX
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

</details>

<a id="on-11"></a>

## 11. api_knet_handle_crypto_set_config_test · PASS

Set the cryptographic configuration.

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_crypto_set_config_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Test knet_handle_crypto_set_config incorrect knet_h
knet_handle_new at 0x3facc53010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_handle_crypto_set_config with invalid cfg
FOS: knet_handle_crypto_set_config(knet_h1, NULL, 1)
Test knet_handle_crypto_set_config with invalid config num
FOS: knet_handle_crypto_set_config(knet_h1, NULL, KNET_MAX_CRYPTO_INSTANCES + 1)
Test knet_handle_crypto_set_config with un-initialized cfg
FOS: knet_handle_crypto_set_config(knet_h1, &knet_handle_crypto_cfg, 1)
[knet]: [debug] crypto: private key len too short for config 1 (min 128): 0
Test knet_handle_crypto_set_config with none crypto model (disable crypto)
FOE: knet_handle_crypto_set_config(knet_h1, &knet_handle_crypto_cfg, 1)
[knet]: [debug] crypto: crypto config 1 is not enabled
Test knet_handle_crypto_set_config with none crypto cipher and hash (disable crypto)
FOE: knet_handle_crypto_set_config(knet_h1, &knet_handle_crypto_cfg, 1)
[knet]: [debug] crypto: crypto config 1 is not enabled
Test knet_handle_crypto_set_config with nss/aes128/sha1 and too short key
FOS: knet_handle_crypto_set_config(knet_h1, &knet_handle_crypto_cfg, 1)
[knet]: [debug] crypto: private key len too short for config 1 (min 128): 10
Test knet_handle_crypto_set_config with nss/aes128/sha1 and too long key
FOS: knet_handle_crypto_set_config(knet_h1, &knet_handle_crypto_cfg, 1)
[knet]: [debug] crypto: private key len too long for config 1 (max 4096): 10000
Test knet_handle_crypto_set_config with nss/aes128/sha1 and normal key
FOE: knet_handle_crypto_set_config(knet_h1, &knet_handle_crypto_cfg, 1)
[knet]: [info] common: crypto_nss.so has been loaded from /usr/lib64/kronosnet/crypto_nss.so
[knet]: [debug] crypto: Initializing crypto module [nss/aes128/sha1]
[knet]: [debug] nsscrypto: Initializing nss crypto module [aes128/sha1]
[knet]: [debug] crypto: Testing if model crypt and decrypt works
Test knet_handle_crypto_set_config reconfig with nss/aes128/sha1 and normal key
FOE: knet_handle_crypto_set_config(knet_h1, &knet_handle_crypto_cfg, 1)
[knet]: [debug] crypto: Initializing crypto module [nss/aes128/sha1]
[knet]: [debug] nsscrypto: Initializing nss crypto module [aes128/sha1]
[knet]: [debug] crypto: Testing if model crypt and decrypt works
Test knet_handle_crypto_set_config reconfig with nss/aes128/sha1 and normal key
FOE: knet_handle_crypto_set_config(knet_h1, &knet_handle_crypto_cfg, 1)
[knet]: [debug] crypto: Initializing crypto module [nss/aes128/sha1]
[knet]: [debug] nsscrypto: Initializing nss crypto module [aes128/sha1]
[knet]: [debug] crypto: Testing if model crypt and decrypt works
Test knet_handle_crypto_set_config reconfig with nss/aes129/sha1 and normal key
FOEO: knet_handle_crypto_set_config(knet_h1, &knet_handle_crypto_cfg, 1)
[knet]: [debug] crypto: Initializing crypto module [nss/aes129/sha1]
[knet]: [debug] nsscrypto: Initializing nss crypto module [aes129/sha1]
[knet]: [ERROR] nsscrypto: unknown crypto cipher type requested
Test knet_handle_crypto_set_config with nss/aes128/none and normal key
FOS: knet_handle_crypto_set_config(knet_h1, &knet_handle_crypto_cfg, 1)
[knet]: [debug] crypto: Initializing crypto module [nss/aes128/none]
[knet]: [debug] nsscrypto: Initializing nss crypto module [aes128/none]
[knet]: [ERROR] nsscrypto: crypto communication requires hash specified
Test knet_handle_crypto_set_config with nss/aes128/sha1 and key where (key_len % wrap_key_block_size != 0)
FOE: knet_handle_crypto_set_config(knet_h1, &knet_handle_crypto_cfg, 1)
[knet]: [debug] crypto: Initializing crypto module [nss/aes128/sha1]
[knet]: [debug] nsscrypto: Initializing nss crypto module [aes128/sha1]
[knet]: [debug] crypto: Testing if model crypt and decrypt works
Test knet_handle_crypto_set_config second with nss/aes128/sha1 and normal key
FOE: knet_handle_crypto_set_config(knet_h1, &knet_handle_crypto_cfg, 2)
[knet]: [debug] crypto: Initializing crypto module [nss/aes128/sha1]
[knet]: [debug] nsscrypto: Initializing nss crypto module [aes128/sha1]
[knet]: [debug] crypto: Testing if model crypt and decrypt works
Test knet_handle_crypto_set_config second config BUSY test
FOE: knet_handle_crypto_use_config(knet_h1, 2)
[knet]: [debug] crypto: PMTUd has been reset to default
[knet]: [debug] crypto: Notifying PMTUd to rerun
FOS: knet_handle_crypto_set_config(knet_h1, &knet_handle_crypto_cfg, 2)
FOE: knet_handle_crypto_use_config(knet_h1, 0)
[knet]: [debug] crypto: PMTUd has been reset to default
Shutdown crypto
FOE: knet_handle_crypto_set_config(knet_h1, &knet_handle_crypto_cfg, 1)
[knet]: [debug] crypto: crypto config 1 is not enabled
FOE: knet_handle_crypto_set_config(knet_h1, &knet_handle_crypto_cfg, 2)
[knet]: [debug] crypto: crypto config 2 is not enabled
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
Test knet_handle_crypto_set_config incorrect knet_h
knet_handle_new at 0x3facc53010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_handle_crypto_set_config with invalid cfg
FOS: knet_handle_crypto_set_config(knet_h1, NULL, 1)
Test knet_handle_crypto_set_config with invalid config num
FOS: knet_handle_crypto_set_config(knet_h1, NULL, KNET_MAX_CRYPTO_INSTANCES + 1)
Test knet_handle_crypto_set_config with un-initialized cfg
FOS: knet_handle_crypto_set_config(knet_h1, &knet_handle_crypto_cfg, 1)
[knet]: [debug] crypto: private key len too short for config 1 (min 128): 0
Test knet_handle_crypto_set_config with none crypto model (disable crypto)
FOE: knet_handle_crypto_set_config(knet_h1, &knet_handle_crypto_cfg, 1)
[knet]: [debug] crypto: crypto config 1 is not enabled
Test knet_handle_crypto_set_config with none crypto cipher and hash (disable crypto)
FOE: knet_handle_crypto_set_config(knet_h1, &knet_handle_crypto_cfg, 1)
[knet]: [debug] crypto: crypto config 1 is not enabled
Test knet_handle_crypto_set_config with openssl/aes128/sha1 and too short key
FOS: knet_handle_crypto_set_config(knet_h1, &knet_handle_crypto_cfg, 1)
[knet]: [debug] crypto: private key len too short for config 1 (min 128): 10
Test knet_handle_crypto_set_config with openssl/aes128/sha1 and too long key
FOS: knet_handle_crypto_set_config(knet_h1, &knet_handle_crypto_cfg, 1)
[knet]: [debug] crypto: private key len too long for config 1 (max 4096): 10000
Test knet_handle_crypto_set_config with openssl/aes128/sha1 and normal key
FOE: knet_handle_crypto_set_config(knet_h1, &knet_handle_crypto_cfg, 1)
[knet]: [info] common: crypto_openssl.so has been loaded from /usr/lib64/kronosnet/crypto_openssl.so
[knet]: [debug] crypto: Initializing crypto module [openssl/aes128/sha1]
[knet]: [debug] opensslcrypto: Initializing openssl crypto module [aes128/sha1]
[knet]: [debug] crypto: Testing if model crypt and decrypt works
Test knet_handle_crypto_set_config reconfig with nss/aes128/sha1 and normal key
FOE: knet_handle_crypto_set_config(knet_h1, &knet_handle_crypto_cfg, 1)
[knet]: [debug] crypto: Initializing crypto module [openssl/aes128/sha1]
[knet]: [debug] opensslcrypto: Initializing openssl crypto module [aes128/sha1]
[knet]: [debug] crypto: Testing if model crypt and decrypt works
Test knet_handle_crypto_set_config reconfig with openssl/aes128/sha1 and normal key
FOE: knet_handle_crypto_set_config(knet_h1, &knet_handle_crypto_cfg, 1)
[knet]: [debug] crypto: Initializing crypto module [openssl/aes128/sha1]
[knet]: [debug] opensslcrypto: Initializing openssl crypto module [aes128/sha1]
[knet]: [debug] crypto: Testing if model crypt and decrypt works
Test knet_handle_crypto_set_config reconfig with openssl/aes129/sha1 and normal key
FOEO: knet_handle_crypto_set_config(knet_h1, &knet_handle_crypto_cfg, 1)
[knet]: [debug] crypto: Initializing crypto module [openssl/aes129/sha1]
[knet]: [debug] opensslcrypto: Initializing openssl crypto module [aes129/sha1]
[knet]: [ERROR] opensslcrypto: unknown crypto cipher type requested
Test knet_handle_crypto_set_config with openssl/aes128/none and normal key
FOS: knet_handle_crypto_set_config(knet_h1, &knet_handle_crypto_cfg, 1)
[knet]: [debug] crypto: Initializing crypto module [openssl/aes128/none]
[knet]: [debug] opensslcrypto: Initializing openssl crypto module [aes128/none]
[knet]: [ERROR] opensslcrypto: crypto communication requires hash specified
Test knet_handle_crypto_set_config with openssl/aes128/sha1 and key where (key_len % wrap_key_block_size != 0)
FOE: knet_handle_crypto_set_config(knet_h1, &knet_handle_crypto_cfg, 1)
[knet]: [debug] crypto: Initializing crypto module [openssl/aes128/sha1]
[knet]: [debug] opensslcrypto: Initializing openssl crypto module [aes128/sha1]
[knet]: [debug] crypto: Testing if model crypt and decrypt works
Test knet_handle_crypto_set_config second with openssl/aes128/sha1 and normal key
FOE: knet_handle_crypto_set_config(knet_h1, &knet_handle_crypto_cfg, 2)
[knet]: [debug] crypto: Initializing crypto module [openssl/aes128/sha1]
[knet]: [debug] opensslcrypto: Initializing openssl crypto module [aes128/sha1]
[knet]: [debug] crypto: Testing if model crypt and decrypt works
Test knet_handle_crypto_set_config second config BUSY test
FOE: knet_handle_crypto_use_config(knet_h1, 2)
[knet]: [debug] crypto: PMTUd has been reset to default
[knet]: [debug] crypto: Notifying PMTUd to rerun
FOS: knet_handle_crypto_set_config(knet_h1, &knet_handle_crypto_cfg, 2)
FOE: knet_handle_crypto_use_config(knet_h1, 0)
[knet]: [debug] crypto: PMTUd has been reset to default
Shutdown crypto
FOE: knet_handle_crypto_set_config(knet_h1, &knet_handle_crypto_cfg, 1)
[knet]: [debug] crypto: crypto config 1 is not enabled
FOE: knet_handle_crypto_set_config(knet_h1, &knet_handle_crypto_cfg, 2)
[knet]: [debug] crypto: crypto config 2 is not enabled
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

</details>

<a id="on-12"></a>

## 12. api_knet_handle_crypto_test · PASS

Configure encryption on a handle.

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_crypto_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Test knet_handle_crypto incorrect knet_h
knet_handle_new at 0x3f856fd010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_handle_crypto with invalid cfg
FOS: knet_handle_crypto(knet_h1, NULL)
Test knet_handle_crypto with un-initialized cfg
FOS: knet_handle_crypto(knet_h1, &knet_handle_crypto_cfg)
[knet]: [debug] crypto: private key len too short for config 1 (min 128): 0
Test knet_handle_crypto with none crypto model (disable crypto)
FOE: knet_handle_crypto(knet_h1, &knet_handle_crypto_cfg)
[knet]: [debug] crypto: crypto config 1 is not enabled
[knet]: [debug] crypto: Both crypto and clear traffic allowed for RX
[knet]: [debug] crypto: PMTUd has been reset to default
[knet]: [debug] crypto: Notifying PMTUd to rerun
Test knet_handle_crypto with none crypto cipher and hash (disable crypto)
FOE: knet_handle_crypto(knet_h1, &knet_handle_crypto_cfg)
[knet]: [debug] crypto: crypto config 1 is not enabled
[knet]: [debug] crypto: Both crypto and clear traffic allowed for RX
[knet]: [debug] crypto: PMTUd has been reset to default
Test knet_handle_crypto with nss/aes128/sha1 and too short key
FOS: knet_handle_crypto(knet_h1, &knet_handle_crypto_cfg)
[knet]: [debug] crypto: private key len too short for config 1 (min 128): 10
Test knet_handle_crypto with nss/aes128/sha1 and too long key
FOS: knet_handle_crypto(knet_h1, &knet_handle_crypto_cfg)
[knet]: [debug] crypto: private key len too long for config 1 (max 4096): 10000
Test knet_handle_crypto with nss/aes128/sha1 and normal key
FOE: knet_handle_crypto(knet_h1, &knet_handle_crypto_cfg)
[knet]: [info] common: crypto_nss.so has been loaded from /usr/lib64/kronosnet/crypto_nss.so
[knet]: [debug] crypto: Initializing crypto module [nss/aes128/sha1]
[knet]: [debug] nsscrypto: Initializing nss crypto module [aes128/sha1]
[knet]: [debug] crypto: Testing if model crypt and decrypt works
[knet]: [debug] crypto: Only crypto traffic allowed for RX
[knet]: [debug] crypto: PMTUd has been reset to default
Test knet_handle_crypto reconfig with nss/aes128/sha1 and normal key
FOE: knet_handle_crypto(knet_h1, &knet_handle_crypto_cfg)
[knet]: [debug] crypto: Initializing crypto module [nss/aes128/sha1]
[knet]: [debug] nsscrypto: Initializing nss crypto module [aes128/sha1]
[knet]: [debug] crypto: Testing if model crypt and decrypt works
[knet]: [debug] crypto: PMTUd has been reset to default
[knet]: [debug] crypto: Only crypto traffic allowed for RX
[knet]: [debug] crypto: PMTUd has been reset to default
Test knet_handle_crypto reconfig with nss/aes128/sha1 and normal key
FOE: knet_handle_crypto(knet_h1, &knet_handle_crypto_cfg)
[knet]: [debug] crypto: Initializing crypto module [nss/aes128/sha1]
[knet]: [debug] nsscrypto: Initializing nss crypto module [aes128/sha1]
[knet]: [debug] crypto: Testing if model crypt and decrypt works
[knet]: [debug] crypto: PMTUd has been reset to default
[knet]: [debug] crypto: Only crypto traffic allowed for RX
[knet]: [debug] crypto: PMTUd has been reset to default
Test knet_handle_crypto reconfig with nss/aes129/sha1 and normal key
FOS: knet_handle_crypto(knet_h1, &knet_handle_crypto_cfg)
[knet]: [debug] crypto: Initializing crypto module [nss/aes129/sha1]
[knet]: [debug] nsscrypto: Initializing nss crypto module [aes129/sha1]
[knet]: [ERROR] nsscrypto: unknown crypto cipher type requested
Test knet_handle_crypto with nss/aes128/none and normal key
FOS: knet_handle_crypto(knet_h1, &knet_handle_crypto_cfg)
[knet]: [debug] crypto: Initializing crypto module [nss/aes128/none]
[knet]: [debug] nsscrypto: Initializing nss crypto module [aes128/none]
[knet]: [ERROR] nsscrypto: crypto communication requires hash specified
Test knet_handle_crypto with nss/aes128/sha1 and key where (key_len % wrap_key_block_size != 0)
FOE: knet_handle_crypto(knet_h1, &knet_handle_crypto_cfg)
[knet]: [debug] crypto: Initializing crypto module [nss/aes128/sha1]
[knet]: [debug] nsscrypto: Initializing nss crypto module [aes128/sha1]
[knet]: [debug] crypto: Testing if model crypt and decrypt works
[knet]: [debug] crypto: PMTUd has been reset to default
[knet]: [debug] crypto: Only crypto traffic allowed for RX
[knet]: [debug] crypto: PMTUd has been reset to default
Shutdown crypto
FOE: knet_handle_crypto(knet_h1, &knet_handle_crypto_cfg)
[knet]: [debug] crypto: crypto config 1 is not enabled
[knet]: [debug] crypto: Both crypto and clear traffic allowed for RX
[knet]: [debug] crypto: PMTUd has been reset to default
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
Test knet_handle_crypto incorrect knet_h
knet_handle_new at 0x3f856fd010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_handle_crypto with invalid cfg
FOS: knet_handle_crypto(knet_h1, NULL)
Test knet_handle_crypto with un-initialized cfg
FOS: knet_handle_crypto(knet_h1, &knet_handle_crypto_cfg)
[knet]: [debug] crypto: private key len too short for config 1 (min 128): 0
Test knet_handle_crypto with none crypto model (disable crypto)
FOE: knet_handle_crypto(knet_h1, &knet_handle_crypto_cfg)
[knet]: [debug] crypto: crypto config 1 is not enabled
[knet]: [debug] crypto: Both crypto and clear traffic allowed for RX
[knet]: [debug] crypto: PMTUd has been reset to default
[knet]: [debug] crypto: Notifying PMTUd to rerun
Test knet_handle_crypto with none crypto cipher and hash (disable crypto)
FOE: knet_handle_crypto(knet_h1, &knet_handle_crypto_cfg)
[knet]: [debug] crypto: crypto config 1 is not enabled
[knet]: [debug] crypto: Both crypto and clear traffic allowed for RX
[knet]: [debug] crypto: PMTUd has been reset to default
Test knet_handle_crypto with openssl/aes128/sha1 and too short key
FOS: knet_handle_crypto(knet_h1, &knet_handle_crypto_cfg)
[knet]: [debug] crypto: private key len too short for config 1 (min 128): 10
Test knet_handle_crypto with openssl/aes128/sha1 and too long key
FOS: knet_handle_crypto(knet_h1, &knet_handle_crypto_cfg)
[knet]: [debug] crypto: private key len too long for config 1 (max 4096): 10000
Test knet_handle_crypto with openssl/aes128/sha1 and normal key
FOE: knet_handle_crypto(knet_h1, &knet_handle_crypto_cfg)
[knet]: [info] common: crypto_openssl.so has been loaded from /usr/lib64/kronosnet/crypto_openssl.so
[knet]: [debug] crypto: Initializing crypto module [openssl/aes128/sha1]
[knet]: [debug] opensslcrypto: Initializing openssl crypto module [aes128/sha1]
[knet]: [debug] crypto: Testing if model crypt and decrypt works
[knet]: [debug] crypto: Only crypto traffic allowed for RX
[knet]: [debug] crypto: PMTUd has been reset to default
Test knet_handle_crypto reconfig with nss/aes128/sha1 and normal key
FOE: knet_handle_crypto(knet_h1, &knet_handle_crypto_cfg)
[knet]: [debug] crypto: Initializing crypto module [openssl/aes128/sha1]
[knet]: [debug] opensslcrypto: Initializing openssl crypto module [aes128/sha1]
[knet]: [debug] crypto: Testing if model crypt and decrypt works
[knet]: [debug] crypto: PMTUd has been reset to default
[knet]: [debug] crypto: Only crypto traffic allowed for RX
[knet]: [debug] crypto: PMTUd has been reset to default
Test knet_handle_crypto reconfig with openssl/aes128/sha1 and normal key
FOE: knet_handle_crypto(knet_h1, &knet_handle_crypto_cfg)
[knet]: [debug] crypto: Initializing crypto module [openssl/aes128/sha1]
[knet]: [debug] opensslcrypto: Initializing openssl crypto module [aes128/sha1]
[knet]: [debug] crypto: Testing if model crypt and decrypt works
[knet]: [debug] crypto: PMTUd has been reset to default
[knet]: [debug] crypto: Only crypto traffic allowed for RX
[knet]: [debug] crypto: PMTUd has been reset to default
Test knet_handle_crypto reconfig with openssl/aes129/sha1 and normal key
FOS: knet_handle_crypto(knet_h1, &knet_handle_crypto_cfg)
[knet]: [debug] crypto: Initializing crypto module [openssl/aes129/sha1]
[knet]: [debug] opensslcrypto: Initializing openssl crypto module [aes129/sha1]
[knet]: [ERROR] opensslcrypto: unknown crypto cipher type requested
Test knet_handle_crypto with openssl/aes128/none and normal key
FOS: knet_handle_crypto(knet_h1, &knet_handle_crypto_cfg)
[knet]: [debug] crypto: Initializing crypto module [openssl/aes128/none]
[knet]: [debug] opensslcrypto: Initializing openssl crypto module [aes128/none]
[knet]: [ERROR] opensslcrypto: crypto communication requires hash specified
Test knet_handle_crypto with openssl/aes128/sha1 and key where (key_len % wrap_key_block_size != 0)
FOE: knet_handle_crypto(knet_h1, &knet_handle_crypto_cfg)
[knet]: [debug] crypto: Initializing crypto module [openssl/aes128/sha1]
[knet]: [debug] opensslcrypto: Initializing openssl crypto module [aes128/sha1]
[knet]: [debug] crypto: Testing if model crypt and decrypt works
[knet]: [debug] crypto: PMTUd has been reset to default
[knet]: [debug] crypto: Only crypto traffic allowed for RX
[knet]: [debug] crypto: PMTUd has been reset to default
Shutdown crypto
FOE: knet_handle_crypto(knet_h1, &knet_handle_crypto_cfg)
[knet]: [debug] crypto: crypto config 1 is not enabled
[knet]: [debug] crypto: Both crypto and clear traffic allowed for RX
[knet]: [debug] crypto: PMTUd has been reset to default
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

</details>

<a id="on-13"></a>

## 13. api_knet_handle_crypto_use_config_test · PASS

Select a cryptographic configuration.

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_crypto_use_config_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Test knet_handle_crypto_use_config incorrect knet_h
knet_handle_new at 0x3f95ac6010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_handle_crypto_use_config with invalid config num
FOS: knet_handle_crypto_use_config(knet_h1, KNET_MAX_CRYPTO_INSTANCES + 1)
Test knet_handle_crypto_use_config with un-initialized cfg
FOS: knet_handle_crypto_use_config(knet_h1, 1)
FOS: knet_handle_crypto_use_config(knet_h1, 2)
Test knet_handle_crypto_set_config with nss/aes128/sha1 and normal key
FOE: knet_handle_crypto_set_config(knet_h1, &knet_handle_crypto_cfg, 1)
[knet]: [info] common: crypto_nss.so has been loaded from /usr/lib64/kronosnet/crypto_nss.so
[knet]: [debug] crypto: Initializing crypto module [nss/aes128/sha1]
[knet]: [debug] nsscrypto: Initializing nss crypto module [aes128/sha1]
[knet]: [debug] crypto: Testing if model crypt and decrypt works
Test knet_handle_crypto_use_config with un-initialized cfg (part 2)
FOS: knet_handle_crypto_use_config(knet_h1, 2)
FOE: knet_handle_crypto_use_config(knet_h1, 1)
[knet]: [debug] crypto: PMTUd has been reset to default
[knet]: [debug] crypto: Notifying PMTUd to rerun
Test knet_handle_crypto_set_config for second config with nss/aes128/sha1 and normal key
FOE: knet_handle_crypto_set_config(knet_h1, &knet_handle_crypto_cfg, 2)
[knet]: [debug] crypto: Initializing crypto module [nss/aes128/sha1]
[knet]: [debug] nsscrypto: Initializing nss crypto module [aes128/sha1]
[knet]: [debug] crypto: Testing if model crypt and decrypt works
Test knet_handle_crypto_use_config with valid data
FOE: knet_handle_crypto_use_config(knet_h1, 2)
[knet]: [debug] crypto: PMTUd has been reset to default
Shutdown crypto
Test knet_handle_crypto_use_config with valid data
FOE: knet_handle_crypto_use_config(knet_h1, 0)
[knet]: [debug] crypto: PMTUd has been reset to default
FOE: knet_handle_crypto_set_config(knet_h1, &knet_handle_crypto_cfg, 1)
[knet]: [debug] crypto: crypto config 1 is not enabled
FOE: knet_handle_crypto_set_config(knet_h1, &knet_handle_crypto_cfg, 2)
[knet]: [debug] crypto: crypto config 2 is not enabled
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
Test knet_handle_crypto_use_config incorrect knet_h
knet_handle_new at 0x3f95ac6010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_handle_crypto_use_config with invalid config num
FOS: knet_handle_crypto_use_config(knet_h1, KNET_MAX_CRYPTO_INSTANCES + 1)
Test knet_handle_crypto_use_config with un-initialized cfg
FOS: knet_handle_crypto_use_config(knet_h1, 1)
FOS: knet_handle_crypto_use_config(knet_h1, 2)
Test knet_handle_crypto_set_config with openssl/aes128/sha1 and normal key
FOE: knet_handle_crypto_set_config(knet_h1, &knet_handle_crypto_cfg, 1)
[knet]: [info] common: crypto_openssl.so has been loaded from /usr/lib64/kronosnet/crypto_openssl.so
[knet]: [debug] crypto: Initializing crypto module [openssl/aes128/sha1]
[knet]: [debug] opensslcrypto: Initializing openssl crypto module [aes128/sha1]
[knet]: [debug] crypto: Testing if model crypt and decrypt works
Test knet_handle_crypto_use_config with un-initialized cfg (part 2)
FOS: knet_handle_crypto_use_config(knet_h1, 2)
FOE: knet_handle_crypto_use_config(knet_h1, 1)
[knet]: [debug] crypto: PMTUd has been reset to default
[knet]: [debug] crypto: Notifying PMTUd to rerun
Test knet_handle_crypto_set_config for second config with openssl/aes128/sha1 and normal key
FOE: knet_handle_crypto_set_config(knet_h1, &knet_handle_crypto_cfg, 2)
[knet]: [debug] crypto: Initializing crypto module [openssl/aes128/sha1]
[knet]: [debug] opensslcrypto: Initializing openssl crypto module [aes128/sha1]
[knet]: [debug] crypto: Testing if model crypt and decrypt works
Test knet_handle_crypto_use_config with valid data
FOE: knet_handle_crypto_use_config(knet_h1, 2)
[knet]: [debug] crypto: PMTUd has been reset to default
Shutdown crypto
Test knet_handle_crypto_use_config with valid data
FOE: knet_handle_crypto_use_config(knet_h1, 0)
[knet]: [debug] crypto: PMTUd has been reset to default
FOE: knet_handle_crypto_set_config(knet_h1, &knet_handle_crypto_cfg, 1)
[knet]: [debug] crypto: crypto config 1 is not enabled
FOE: knet_handle_crypto_set_config(knet_h1, &knet_handle_crypto_cfg, 2)
[knet]: [debug] crypto: crypto config 2 is not enabled
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

</details>

<a id="on-14"></a>

## 14. api_knet_handle_enable_access_lists_test · PASS

Enable access control lists.

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_enable_access_lists_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Test knet_handle_enable_access_lists with invalid knet_h
Test knet_handle_enable_access_lists with invalid param (2) 
knet_handle_new at 0x3f7c8f0010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
FOS: knet_handle_enable_access_lists(knet_h1, 2)
Test knet_handle_enable_access_lists with valid param (1) 
FOE: knet_handle_enable_access_lists(knet_h1, 1)
[knet]: [debug] handle: Links access lists are enabled
Test knet_handle_enable_access_lists with valid param (0) 
FOE: knet_handle_enable_access_lists(knet_h1, 0)
[knet]: [debug] handle: Links access lists are disabled
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

</details>

<a id="on-15"></a>

## 15. api_knet_handle_enable_filter_test · PASS

Register a packet filter.

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_enable_filter_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Test knet_handle_enable_filter incorrect knet_h
knet_handle_new at 0x3fb8c91010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_handle_enable_filter with no private_data
FOE: knet_handle_enable_filter(knet_h1, NULL, dhost_filter)
[knet]: [debug] handle: dst_host_filter_fn enabled
Test knet_handle_enable_filter with private_data
FOE: knet_handle_enable_filter(knet_h1, &private_data, NULL)
[knet]: [debug] handle: dst_host_filter_fn disabled
Test knet_handle_enable_filter with no dhost_filter fn
FOE: knet_handle_enable_filter(knet_h1, NULL, NULL)
[knet]: [debug] handle: dst_host_filter_fn disabled
Test knet_handle_enable_filter with dhost_filter fn
FOE: knet_handle_enable_filter(knet_h1, NULL, dhost_filter)
[knet]: [debug] handle: dst_host_filter_fn enabled
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

</details>

<a id="on-16"></a>

## 16. api_knet_handle_enable_pmtud_notify_test · PASS

Register a callback for path MTU changes.

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_enable_pmtud_notify_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Test knet_handle_enable_pmtud_notify incorrect knet_h
knet_handle_new at 0x3fac8ae010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_handle_enable_pmtud_notify with no private_data
FOE: knet_handle_enable_pmtud_notify(knet_h1, NULL, pmtud_notify)
[knet]: [debug] handle: pmtud_notify_fn enabled
Test knet_handle_enable_pmtud_notify with private_data
FOE: knet_handle_enable_pmtud_notify(knet_h1, &private_data, NULL)
[knet]: [debug] handle: pmtud_notify_fn disabled
Test knet_handle_enable_pmtud_notify with no pmtud_notify fn
FOE: knet_handle_enable_pmtud_notify(knet_h1, NULL, NULL)
[knet]: [debug] handle: pmtud_notify_fn disabled
Test knet_handle_enable_pmtud_notify with pmtud_notify fn
FOE: knet_handle_enable_pmtud_notify(knet_h1, NULL, pmtud_notify)
[knet]: [debug] handle: pmtud_notify_fn enabled
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

</details>

<a id="on-17"></a>

## 17. api_knet_handle_enable_sock_notify_test · PASS

Register a socket notification callback.

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_enable_sock_notify_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Test knet_handle_enable_sock_notify incorrect knet_h
knet_handle_new at 0x3fa98b5010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_handle_enable_sock_notify with no private_data
FOE: knet_handle_enable_sock_notify(knet_h1, NULL, sock_notify)
[knet]: [debug] handle: sock_notify_fn enabled
Test knet_handle_enable_sock_notify with private_data
FOE: knet_handle_enable_sock_notify(knet_h1, &private_data, sock_notify)
[knet]: [debug] handle: sock_notify_fn enabled
Test knet_handle_enable_sock_notify with no sock_notify fn
FOS: knet_handle_enable_sock_notify(knet_h1, NULL, NULL)
Test knet_handle_enable_sock_notify with sock_notify fn
FOE: knet_handle_enable_sock_notify(knet_h1, NULL, sock_notify)
[knet]: [debug] handle: sock_notify_fn enabled
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

</details>

<a id="on-18"></a>

## 18. api_knet_handle_free_test · PASS

Release a network handle.

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_free_test
```

<details>
<summary>Command output · exit 0</summary>

```text
knet_handle_setfwd failed: Invalid argument
Cannot get knet node list for shutdown: Invalid argument
Test knet_handle_free with invalid knet_h (part 1)
knet_handle_new at 0x3f989c6010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_handle_free with one host configured
FOE: knet_host_add(knet_h1, 1)
FOE: knet_host_remove(knet_h1, 1)
[knet]: [ERROR] handle: Unable to free handle: host(s) or listener(s) are still active: Device or resource busy
Test knet_handle_free with invalid knet_h (part 2)
FOS: knet_handle_free(knet_h1 + 1)
FOE: knet_handle_free(knet_h1)
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

</details>

<a id="on-19"></a>

## 19. api_knet_handle_get_channel_test · PASS

Look up the channel for a data file descriptor.

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_get_channel_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Test knet_handle_get_channel incorrect knet_h
knet_handle_new at 0x3f89d84010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_handle_get_channel with invalid datafd
FOS: knet_handle_get_channel(knet_h1, datafd, &channel)
Test knet_handle_get_channel with invalid channel
FOS: knet_handle_get_channel(knet_h1, datafd, NULL)
Test knet_handle_get_channel with unconfigured datafd/channel
FOS: knet_handle_get_channel(knet_h1, datafd, &channel)
Test knet_handle_get_channel with valid datafd
FOE: knet_handle_enable_sock_notify(knet_h1, &private_data, sock_notify)
[knet]: [debug] handle: sock_notify_fn enabled
FOE: knet_handle_add_datafd(knet_h1, &datafd, &old_channel)
FOE: knet_handle_get_channel(knet_h1, datafd, &channel)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

</details>

<a id="on-20"></a>

## 20. api_knet_handle_get_datafd_test · PASS

Look up the data file descriptor for a channel.

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_get_datafd_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Test knet_handle_get_datafd incorrect knet_h
knet_handle_new at 0x3fb8d3f010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_handle_get_datafd with invalid channel (< 0)
FOS: knet_handle_get_datafd(knet_h1, channel, &datafd)
Test knet_handle_get_datafd with invalid channel (KNET_DATAFD_MAX)
FOS: knet_handle_get_datafd(knet_h1, channel, &datafd)
Test knet_handle_get_datafd with unconfigured datafd/channel
FOS: knet_handle_get_datafd(knet_h1, channel, &datafd)
Test knet_handle_get_datafd with valid datafd
FOE: knet_handle_enable_sock_notify(knet_h1, &private_data, sock_notify)
[knet]: [debug] handle: sock_notify_fn enabled
FOE: knet_handle_add_datafd(knet_h1, &old_datafd, &channel)
FOE: knet_handle_get_datafd(knet_h1, channel, &datafd)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

</details>

<a id="on-21"></a>

## 21. api_knet_handle_get_stats_test · PASS

Read handle statistics.

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_get_stats_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Test knet_handle_get_stats incorrect knet_h
knet_handle_new at 0x3f9a21d010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_handle_get_stats with NULL structure pointer
FOS: knet_handle_get_stats(knet_h1, NULL, 0)
Test knet_handle_get_stats with small structure size
FOE: knet_handle_get_stats(knet_h1, (struct knet_handle_stats *)test_byte_array, sizeof(size_t))
Test knet_handle_get_stats with valid input
FOE: knet_handle_get_stats(knet_h1, &stats, sizeof(struct knet_handle_stats))
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

</details>

<a id="on-22"></a>

## 22. api_knet_handle_get_transport_reconnect_interval_test · PASS

Read the transport reconnection interval.

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_get_transport_reconnect_interval_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Test knet_handle_get_transport_reconnect_interval with incorrect knet_h
knet_handle_new at 0x3f80ac8010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_handle_get_transport_reconnect_interval with incorrect msecs
FOS: knet_handle_get_transport_reconnect_interval(knet_h1, NULL)
Test knet_handle_get_transport_reconnect_interval with correct values
FOE: knet_handle_get_transport_reconnect_interval(knet_h1, &msecs)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

</details>

<a id="on-23"></a>

## 23. api_knet_handle_new_limit_test · PASS

Check the limit on simultaneous handles.

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_new_limit_test
```

<details>
<summary>Command output · exit 0 · excerpt</summary>

[Full output (.gz)](output/riscv64-on-23.log.gz)

```text
Allocating 0
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Allocating 1
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Allocating 2
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered

[... output omitted ...]

[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
Freeing 252
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
Freeing 253
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
Freeing 254
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

</details>

<a id="on-24"></a>

## 24. api_knet_handle_new_test · PASS

Create a network handle.

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_new_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Test knet_handle_new hostid 1, no logging
Test knet_handle_new hostid -1, no logging
Test knet_handle_new hostid 1, incorrect log_fd (-1)
Test knet_handle_new hostid 1, incorrect log_fd (max_fd + 1)
Test knet_handle_new hostid 1, proper log_fd, invalid log level (DEBUG + 1)
Test knet_handle_new hostid 1, proper log_fd, proper log level (DEBUG)
knet_handle_new at 0x3fb7d2a010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

</details>

<a id="on-25"></a>

## 25. api_knet_handle_pmtud_get_test · PASS

Read the discovered path MTU.

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_pmtud_get_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Test knet_handle_pmtud_get incorrect knet_h
knet_handle_new at 0x3f7f11b010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_handle_pmtud_get with no data_mtu
FOS: knet_handle_pmtud_get(knet_h1, NULL)
FOE: knet_handle_pmtud_get(knet_h1, &data_mtu)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

</details>

<a id="on-26"></a>

## 26. api_knet_handle_pmtud_getfreq_test · PASS

Read the path MTU discovery interval.

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_pmtud_getfreq_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Test knet_handle_pmtud_getfreq incorrect knet_h
knet_handle_new at 0x3f92c1f010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_handle_pmtud_getfreq with no interval
FOS: knet_handle_pmtud_getfreq(knet_h1, NULL)
FOE: knet_handle_pmtud_getfreq(knet_h1, &interval)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

</details>

<a id="on-27"></a>

## 27. api_knet_handle_pmtud_set_test · PASS

Set the path MTU.

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_pmtud_set_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Test knet_handle_pmtud_set incorrect knet_h
knet_handle_new at 0x3fb6bfc010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_handle_pmtud_set with wrong iface_mtu
FOS: knet_handle_pmtud_set(knet_h1, iface_mtu)
FOE: knet_handle_enable_sock_notify(knet_h1, &private_data, sock_notify)
[knet]: [debug] handle: sock_notify_fn enabled
FOE: knet_handle_add_datafd(knet_h1, &datafd, &channel)
FOE: knet_host_add(knet_h1, 1)
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 0, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 18
[knet]: [debug] transport: PMTUDISC enabled on socket: 18
[knet]: [debug] udp: IP_RECVERR enabled on socket: 18
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 18
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 18
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_set_pong_count(knet_h1, 1, 0, 1)
[knet]: [debug] link: host: 1 link: 0 pong count update: 1
FOE: knet_link_set_enable(knet_h1, 1, 0, 1)
FOE: wait_for_host(knet_h1, 1, 4, logfds[0], stdout)
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [debug] rx: host: 1 link: 0 received pong: 1
[knet]: [info] rx: host: 1 link: 0 is up
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [debug] host: host_status_change_notify_fn disabled
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] pmtud: Starting PMTUD for host: 1 link: 0
[knet]: [info] pmtud: PMTUD link change for host: 1 link: 0 from 522 to 65481
[knet]: [debug] pmtud: PMTUD completed for host: 1 link: 0 current link mtu: 65481
[knet]: [info] pmtud: Global data MTU changed to: 65481
FOE: knet_handle_pmtud_get(knet_h1, &data_mtu)
Test knet_handle_pmtud_set with iface_mtu 65471
FOE: knet_handle_pmtud_set(knet_h1, iface_mtu)
[knet]: [info] pmtud: MTU manually set to: 65471
[knet]: [debug] pmtud: Notifying PMTUd to rerun
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [info] pmtud: Global data MTU changed to: 65417
Test knet_handle_pmtud_set with iface_mtu 0
FOE: knet_handle_pmtud_set(knet_h1, 0)
[knet]: [info] pmtud: MTU manually set to: 0
[knet]: [debug] pmtud: Notifying PMTUd to rerun
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] pmtud: Starting PMTUD for host: 1 link: 0
[knet]: [info] pmtud: PMTUD link change for host: 1 link: 0 from 65417 to 65481
[knet]: [debug] pmtud: PMTUD completed for host: 1 link: 0 current link mtu: 65481
[knet]: [info] pmtud: Global data MTU changed to: 65481
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [debug] link: host: 1 link: 0 is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] dstcache: Unable to find host: 1
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

</details>

<a id="on-28"></a>

## 28. api_knet_handle_pmtud_setfreq_test · PASS

Set the path MTU discovery interval.

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_pmtud_setfreq_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Test knet_handle_pmtud_setfreq incorrect knet_h
knet_handle_new at 0x3fb62df010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_handle_pmtud_setfreq with 0 (incorrect)
FOS: knet_handle_pmtud_setfreq(knet_h1, 0)
Test knet_handle_pmtud_setfreq with 86401 (incorrect)
FOS: knet_handle_pmtud_setfreq(knet_h1, 86401)
Test knet_handle_pmtud_setfreq with 1 (correct)
FOE: knet_handle_pmtud_setfreq(knet_h1, 1)
[knet]: [debug] handle: PMTUd interval set to: 1 seconds
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

</details>

<a id="on-29"></a>

## 29. api_knet_handle_remove_datafd_test · PASS

Detach a data file descriptor.

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_remove_datafd_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Test knet_handle_remove_datafd incorrect knet_h
knet_handle_new at 0x3fbbd6f010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_handle_remove_datafd with no datafd
FOS: knet_handle_remove_datafd(knet_h1, datafd)
Test knet_handle_remove_datafd with invalid datafd
FOS: knet_handle_remove_datafd(knet_h1, datafd)
Test knet_handle_remove_datafd with valid datafd
FOE: knet_handle_enable_sock_notify(knet_h1, &private_data, sock_notify)
[knet]: [debug] handle: sock_notify_fn enabled
FOE: knet_handle_add_datafd(knet_h1, &datafd, &channel)
FOE: knet_handle_remove_datafd(knet_h1, datafd)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

</details>

<a id="on-30"></a>

## 30. api_knet_handle_set_transport_reconnect_interval_test · PASS

Set the transport reconnection interval.

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_set_transport_reconnect_interval_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Test knet_handle_set_transport_reconnect_interval with incorrect knet_h
knet_handle_new at 0x3fb7a23010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_handle_set_transport_reconnect_interval with incorrect msecs
FOS: knet_handle_set_transport_reconnect_interval(knet_h1, 0)
Test knet_handle_set_transport_reconnect_interval with correct values
FOE: knet_handle_set_transport_reconnect_interval(knet_h1, 2000)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

</details>

<a id="on-31"></a>

## 31. api_knet_handle_setfwd_test · PASS

Configure packet forwarding.

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_setfwd_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Test knet_handle_setfwd with invalid knet_h
Test knet_handle_setfwd with invalid param (2) 
knet_handle_new at 0x3f7e792010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
FOS: knet_handle_setfwd(knet_h1, 2)
Test knet_handle_setfwd with valid param (1) 
FOE: knet_handle_setfwd(knet_h1, 1)
[knet]: [debug] handle: Data forwarding is enabled
Test knet_handle_setfwd with valid param (0) 
FOE: knet_handle_setfwd(knet_h1, 0)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

</details>

<a id="on-32"></a>

## 32. api_knet_handle_setprio_dscp_test · PASS

Set the packet priority and DSCP value.

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_setprio_dscp_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Test knet_handle_setprio_dscp incorrect knet_h
knet_handle_new at 0x3f94a70010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_handle_setprio_dscp with 100 (incorrect)
FOS: knet_handle_setprio_dscp(knet_h1, 100)
Test knet_handle_setprio_dscp with 40 (correct)
FOE: knet_handle_setprio_dscp(knet_h1, 40)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

</details>

<a id="on-33"></a>

## 33. api_knet_host_add_test · PASS

Add a host.

```sh
/usr/lib64/kronosnet/tests/api_knet_host_add_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Test knet_host_add incorrect knet_h
knet_handle_new at 0x3f8d90c010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_host_add with hostid 1
FOE: knet_host_add(knet_h1, 1)
Test verify host_id 1 is in the host list
FOE: knet_host_get_host_list(knet_h1, host_ids, &host_ids_entries)
Test knet_host_add adding host 1 again
FOS: knet_host_add(knet_h1, 1)
[knet]: [ERROR] host: Unable to add host 1: File exists
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

</details>

<a id="on-34"></a>

## 34. api_knet_host_enable_status_change_notify_test · PASS

Register a callback for host status changes.

```sh
/usr/lib64/kronosnet/tests/api_knet_host_enable_status_change_notify_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Test knet_host_enable_status_change_notify incorrect knet_h
knet_handle_new at 0x3f8daf8010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_host_enable_status_change_notify with no private_data
FOE: knet_host_enable_status_change_notify(knet_h1, NULL, host_notify)
[knet]: [debug] host: host_status_change_notify_fn enabled
Test knet_host_enable_status_change_notify with private_data
FOE: knet_host_enable_status_change_notify(knet_h1, &private_data, NULL)
[knet]: [debug] host: host_status_change_notify_fn disabled
Test knet_host_enable_status_change_notify with no host_notify fn
FOE: knet_host_enable_status_change_notify(knet_h1, NULL, NULL)
[knet]: [debug] host: host_status_change_notify_fn disabled
Test knet_host_enable_status_change_notify with host_notify fn
FOE: knet_host_enable_status_change_notify(knet_h1, NULL, host_notify)
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

</details>

<a id="on-35"></a>

## 35. api_knet_host_get_host_list_test · PASS

List configured hosts.

```sh
/usr/lib64/kronosnet/tests/api_knet_host_get_host_list_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Test knet_host_get_host_list incorrect knet_h
knet_handle_new at 0x3f81859010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_host_get_host_list incorrect host_ids
FOS: knet_host_get_host_list(knet_h1, NULL, &host_ids_entries)
Test knet_host_get_host_list incorrect host_ids_entries
FOS: knet_host_get_host_list(knet_h1, host_ids, NULL)
Test knet_host_get_host_list with one host
FOE: knet_host_add(knet_h1, 1)
FOE: knet_host_get_host_list(knet_h1, host_ids, &host_ids_entries)
Test knet_host_get_host_list with zero hosts
FOE: knet_host_remove(knet_h1, 1)
FOE: knet_host_get_host_list(knet_h1, host_ids, &host_ids_entries)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

</details>

<a id="on-36"></a>

## 36. api_knet_host_get_id_by_host_name_test · PASS

Resolve a host name to an ID.

```sh
/usr/lib64/kronosnet/tests/api_knet_host_get_id_by_host_name_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Test knet_host_get_id_by_host_name incorrect knet_h
knet_handle_new at 0x3f9c8ae010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_host_get_id_by_host_name with incorrect name 1
FOS: knet_host_get_id_by_host_name(knet_h1, NULL, &host_id)
Test knet_host_get_id_by_host_name with incorrect host_id
FOS: knet_host_get_id_by_host_name(knet_h1, "1", NULL)
Test knet_host_get_id_by_host_name with incorrect values for name
FOE: knet_host_add(knet_h1, 1)
FOS: knet_host_get_id_by_host_name(knet_h1, "test", &host_id)
Test knet_host_get_id_by_host_name with correct values
FOE: knet_host_get_id_by_host_name(knet_h1, "1", &host_id)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Checking thread: TX status: started req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

</details>

<a id="on-37"></a>

## 37. api_knet_host_get_name_by_host_id_test · PASS

Resolve a host ID to a name.

```sh
/usr/lib64/kronosnet/tests/api_knet_host_get_name_by_host_id_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Test knet_host_get_name_by_host_id incorrect knet_h
knet_handle_new at 0x3fb40cf010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_host_get_name_by_host_id with incorrect hostid 1
FOS: knet_host_get_name_by_host_id(knet_h1, 1, name)
[knet]: [debug] host: Host 1 not found
Test knet_host_get_name_by_host_id with incorrect name
FOS: knet_host_get_name_by_host_id(knet_h1, 1, NULL)
Test knet_host_get_name_by_host_id with correct values for hostid 1: FOE: knet_host_add(knet_h1, 1)
FOE: knet_host_get_name_by_host_id(knet_h1, 1, name)
1
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

</details>

<a id="on-38"></a>

## 38. api_knet_host_get_policy_test · PASS

Read the link selection policy.

```sh
/usr/lib64/kronosnet/tests/api_knet_host_get_policy_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Test knet_host_get_policy incorrect knet_h
knet_handle_new at 0x3f7f86f010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_host_get_policy incorrect host_id
FOS: knet_host_get_policy(knet_h1, 1, &policy)
[knet]: [ERROR] host: Unable to get name for host 1: Invalid argument
Test knet_host_get_policy incorrect policy
FOS: knet_host_get_policy(knet_h1, 1, NULL)
Test knet_host_get_policy correct policy
FOE: knet_host_add(knet_h1, 1)
FOE: knet_host_set_policy(knet_h1, 1, KNET_LINK_POLICY_RR)
[knet]: [debug] host: Host 1 has new switching policy: 2
FOE: knet_host_get_policy(knet_h1, 1, &policy)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [info] host: host: 1 has 0 active links
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: started req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

</details>

<a id="on-39"></a>

## 39. api_knet_host_get_status_test · PASS

Query host status.

```sh
/usr/lib64/kronosnet/tests/api_knet_host_get_status_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Test knet_host_get_status incorrect knet_h
knet_handle_new at 0x3f88e83010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_host_get_status with unconfigured host_id
FOS: knet_host_get_status(knet_h1, 1, &status)
[knet]: [ERROR] host: Unable to find host 1: Invalid argument
Test knet_host_get_status with incorrect status
FOE: knet_host_add(knet_h1, 1)
FOS: knet_host_get_status(knet_h1, 1, NULL)
Test knet_host_get_status with correct values
FOE: knet_host_get_status(knet_h1, 1, &status)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

</details>

<a id="on-40"></a>

## 40. api_knet_host_remove_test · PASS

Remove a host.

```sh
/usr/lib64/kronosnet/tests/api_knet_host_remove_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Test knet_host_add incorrect knet_h
knet_handle_new at 0x3f9042f010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_host_remove with unconfigured host_id
FOS: knet_host_remove(knet_h1, 1)
[knet]: [ERROR] host: Unable to remove host 1: Invalid argument
FOE: knet_host_add(knet_h1, 1)
Test knet_host_remove with configured host_id and links
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 1, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_set_enable(knet_h1, 1, 0, 1)
FOE: knet_link_set_enable(knet_h1, 1, 0, 0)
[knet]: [ERROR] host: Unable to remove host 1, links are still configured: Device or resource busy
[knet]: [debug] link: host: 1 link: 0 is disabled
FOE: knet_link_clear_config(knet_h1, 1, 0)
[knet]: [debug] link: host: 1 link: 0 config has been wiped
Test knet_host_remove with configured host_id (no links)
FOE: knet_host_remove(knet_h1, 1)
FOE: knet_host_get_host_list(knet_h1, host_ids, &host_ids_entries)
[knet]: [debug] dstcache: Unable to find host: 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] dstcache: Unable to find host: 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Checking thread: TX status: started req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

</details>

<a id="on-41"></a>

## 41. api_knet_host_set_name_test · PASS

Assign a host name.

```sh
/usr/lib64/kronosnet/tests/api_knet_host_set_name_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Test knet_host_set_name incorrect knet_h
knet_handle_new at 0x3f9a9d3010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_host_set_name with incorrect hostid 1
FOS: knet_host_set_name(knet_h1, 2, "test")
[knet]: [ERROR] host: Unable to find host 2 to set name: Invalid argument
Test knet_host_set_name with correct values
FOE: knet_host_add(knet_h1, 1)
FOE: knet_host_set_name(knet_h1, 1, "test")
Test knet_host_set_name with correct values (name change)
FOE: knet_host_set_name(knet_h1, 1, "tes")
Test knet_host_set_name with NULL name
FOS: knet_host_set_name(knet_h1, 1, NULL)
[knet]: [ERROR] host: Unable to set name for host 1: Invalid argument
Test knet_host_set_name with duplicate name
FOE: knet_host_add(knet_h1, 2)
[knet]: [ERROR] host: Duplicated name found on host_id 1
Test knet_host_set_name with (too) long name
[knet]: [ERROR] host: Requested name for host 1 is too long: Invalid argument
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

</details>

<a id="on-42"></a>

## 42. api_knet_host_set_policy_test · PASS

Set the link selection policy.

```sh
/usr/lib64/kronosnet/tests/api_knet_host_set_policy_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Test knet_host_set_policy incorrect knet_h
knet_handle_new at 0x3fac3b7010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_host_set_policy incorrect host_id
FOS: knet_host_set_policy(knet_h1, 1, KNET_LINK_POLICY_PASSIVE)
[knet]: [ERROR] host: Unable to set name for host 1: Invalid argument
Test knet_host_set_policy incorrect policy
FOS: knet_host_set_policy(knet_h1, 1, KNET_LINK_POLICY_RR + 1)
Test knet_host_set_policy correct policy
FOE: knet_host_add(knet_h1, 1)
FOE: knet_host_set_policy(knet_h1, 1, KNET_LINK_POLICY_RR)
[knet]: [debug] host: Host 1 has new switching policy: 2
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [info] host: host: 1 has 0 active links
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Checking thread: TX status: started req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

</details>

<a id="on-43"></a>

## 43. api_knet_link_add_acl_test · PASS

Add an access rule to a link.

```sh
/usr/lib64/kronosnet/tests/api_knet_link_add_acl_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Using port 3167
Using port 3167
Test knet_link_add_acl incorrect knet_h
knet_handle_new at 0x3f91a1c010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_link_add_acl with unconfigured host
FOS: knet_link_add_acl(knet_h1, 1, 0, &lo, &lo, CHECK_TYPE_ADDRESS, CHECK_ACCEPT)
[knet]: [ERROR] link: Unable to find host 1: Invalid argument
Test knet_link_add_acl with unconfigured link
FOE: knet_host_add(knet_h1, 1)
FOS: knet_link_add_acl(knet_h1, 1, 0, &lo, &lo, CHECK_TYPE_ADDRESS, CHECK_ACCEPT)
[knet]: [ERROR] link: host 1 link 0 is not configured: Invalid argument
Test knet_link_add_acl with invalid link
FOS: knet_link_add_acl(knet_h1, 1, KNET_MAX_LINK, &lo, &lo, CHECK_TYPE_ADDRESS, CHECK_ACCEPT)
Test knet_link_add_acl with invalid ss1
FOS: knet_link_add_acl(knet_h1, 1, 0, NULL, &lo, CHECK_TYPE_ADDRESS, CHECK_ACCEPT)
Test knet_link_add_acl with invalid ss2
FOS: knet_link_add_acl(knet_h1, 1, 0, &lo, NULL, CHECK_TYPE_RANGE, CHECK_ACCEPT)
Test knet_link_add_acl with non matching families
FOS: knet_link_add_acl(knet_h1, 1, 0, &lo, &lo6, CHECK_TYPE_RANGE, CHECK_ACCEPT)
Test knet_link_add_acl with wrong check_type
FOS: knet_link_add_acl(knet_h1, 1, 0, &lo, &lo, CHECK_TYPE_RANGE + CHECK_TYPE_MASK + CHECK_TYPE_ADDRESS + 1, CHECK_ACCEPT)
Test knet_link_add_acl with wrong acceptreject
FOS: knet_link_add_acl(knet_h1, 1, 0, &lo, &lo, CHECK_TYPE_ADDRESS, CHECK_ACCEPT + CHECK_REJECT + 1)
Test knet_link_add_acl with point to point link
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 0, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOS: knet_link_add_acl(knet_h1, 1, 0, &lo, &lo, CHECK_TYPE_ADDRESS, CHECK_ACCEPT)
[knet]: [ERROR] link: host 1 link 0 is a point to point connection: Invalid argument
FOE: knet_link_clear_config(knet_h1, 1, 0)
[knet]: [debug] link: host: 1 link: 0 config has been wiped
Test knet_link_add_acl with dynamic link
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 1, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_add_acl(knet_h1, 1, 0, &lo, &lo, CHECK_TYPE_ADDRESS, CHECK_ACCEPT)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Checking thread: TX status: started req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

</details>

<a id="on-44"></a>

## 44. api_knet_link_clear_acl_test · PASS

Clear a link’s access rules.

```sh
/usr/lib64/kronosnet/tests/api_knet_link_clear_acl_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Test knet_link_clear_acl incorrect knet_h
knet_handle_new at 0x3f83c4e010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_link_clear_acl with unconfigured host
FOS: knet_link_clear_acl(knet_h1, 1, 0)
[knet]: [ERROR] link: Unable to find host 1: Invalid argument
Test knet_link_clear_acl with unconfigured link
FOE: knet_host_add(knet_h1, 1)
FOS: knet_link_clear_acl(knet_h1, 1, 0)
[knet]: [ERROR] link: host 1 link 0 is not configured: Invalid argument
Test knet_link_clear_acl with invalid link
FOS: knet_link_clear_acl(knet_h1, 1, KNET_MAX_LINK)
Test knet_link_clear_acl with point to point link
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 0, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOS: knet_link_clear_acl(knet_h1, 1, 0)
[knet]: [ERROR] link: host 1 link 0 is a point to point connection: Invalid argument
FOE: knet_link_clear_config(knet_h1, 1, 0)
[knet]: [debug] link: host: 1 link: 0 config has been wiped
Test knet_link_clear_acl with dynamic link
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 1, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_add_acl(knet_h1, 1, 0, &lo, &lo, CHECK_TYPE_ADDRESS, CHECK_ACCEPT)
FOE: knet_link_clear_acl(knet_h1, 1, 0)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Checking thread: TX status: started req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

</details>

<a id="on-45"></a>

## 45. api_knet_link_clear_config_test · PASS

Remove a link configuration.

```sh
/usr/lib64/kronosnet/tests/api_knet_link_clear_config_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Test knet_link_clear_config incorrect knet_h
knet_handle_new at 0x3f9ee58010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_link_clear_config with unconfigured host_id
FOS: knet_link_clear_config(knet_h1, 1, 0)
[knet]: [ERROR] link: Unable to find host 1: Invalid argument
Test knet_link_clear_config with incorrect linkid
FOE: knet_host_add(knet_h1, 1)
FOS: knet_link_clear_config(knet_h1, 1, KNET_MAX_LINK)
Test knet_link_clear_config with unconfigured linkid
FOS: knet_link_clear_config(knet_h1, 1, 0)
[knet]: [ERROR] link: Host 1 link 0 is not configured: Invalid argument
Test knet_link_clear_config with enabled linkid
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 0, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_set_enable(knet_h1, 1, 0, 1)
FOS: knet_link_clear_config(knet_h1, 1, 0)
[knet]: [ERROR] link: Host 1 link 0 is currently in use: Device or resource busy
Test knet_link_clear_config with correct data
FOE: knet_link_set_enable(knet_h1, 1, 0, 0)
[knet]: [debug] link: host: 1 link: 0 is disabled
FOE: knet_link_clear_config(knet_h1, 1, 0)
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

</details>

<a id="on-46"></a>

## 46. api_knet_link_get_config_test · PASS

Read a link configuration.

```sh
/usr/lib64/kronosnet/tests/api_knet_link_get_config_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Test knet_link_get_config incorrect knet_h
knet_handle_new at 0x3fb0413010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_link_get_config with unconfigured host_id
FOS: knet_link_get_config(knet_h1, 1, 0, &transport, &get_src, &get_dst, &dynamic, &flags)
[knet]: [ERROR] link: Unable to find host 1: Invalid argument
Test knet_link_get_config with incorrect linkid
FOE: knet_host_add(knet_h1, 1)
FOS: knet_link_get_config(knet_h1, 1, KNET_MAX_LINK, &transport, &get_src, &get_dst, &dynamic, &flags)
Test knet_link_get_config with incorrect src_addr
FOS: knet_link_get_config(knet_h1, 1, 0, &transport, NULL, &get_dst, &dynamic, &flags)
Test knet_link_get_config with incorrect dynamic
FOS: knet_link_get_config(knet_h1, 1, 0, &transport, &get_src, &get_dst, NULL, &flags)
Test knet_link_get_config with unconfigured link
FOS: knet_link_get_config(knet_h1, 1, 0, &transport, &get_src, &get_dst, &dynamic, &flags)
[knet]: [ERROR] link: host 1 link 0 is not configured: Invalid argument
Test knet_link_get_config with incorrect dst_addr
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 0, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOS: knet_link_get_config(knet_h1, 1, 0, &transport, &get_src, NULL, &dynamic, &flags)
Test knet_link_get_config with correct parameters for static link
FOE: knet_link_get_config(knet_h1, 1, 0, &transport, &get_src, &get_dst, &dynamic, &flags)
Test knet_link_get_config with correct parameters for dynamic link
FOE: knet_link_clear_config(knet_h1, 1, 0)
[knet]: [debug] link: host: 1 link: 0 config has been wiped
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 1, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_get_config(knet_h1, 1, 0, &transport, &get_src, &get_dst, &dynamic, &flags)
Test knet_link_get_config NULL transport ptr
FOS: knet_link_get_config(knet_h1, 1, 0, NULL, &get_src, &get_dst, &dynamic, &flags)
Test knet_link_get_config with flags
FOE: knet_link_clear_config(knet_h1, 1, 0)
[knet]: [debug] link: host: 1 link: 0 config has been wiped
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, KNET_LINK_FLAG_TRAFFICHIPRIO, AF_INET, 1, &lo)
Using port 1025
[knet]: [debug] transport: TC_PRIO_INTERACTIVE enabled on socket: 16
[knet]: [debug] transport: IPTOS_LOWDELAY enabled on socket: 16
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_get_config(knet_h1, 1, 0, &transport, &get_src, &get_dst, &dynamic, &flags)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

</details>

<a id="on-47"></a>

## 47. api_knet_link_get_enable_test · PASS

Check whether a link is enabled.

```sh
/usr/lib64/kronosnet/tests/api_knet_link_get_enable_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Test knet_link_get_enable incorrect knet_h
knet_handle_new at 0x3fab035010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_link_get_enable with unconfigured host_id
FOS: knet_link_get_enable(knet_h1, 1, 0, &enabled)
[knet]: [ERROR] link: Unable to find host 1: Invalid argument
Test knet_link_get_enable with incorrect linkid
FOE: knet_host_add(knet_h1, 1)
FOS: knet_link_get_enable(knet_h1, 1, KNET_MAX_LINK, &enabled)
Test knet_link_get_enable with unconfigured link
FOS: knet_link_get_enable(knet_h1, 1, 0, &enabled)
[knet]: [ERROR] link: host 1 link 0 is not configured: Invalid argument
Test knet_link_get_enable without enabled
FOS: knet_link_get_enable(knet_h1, 1, 0, NULL)
Test knet_link_get_enable with disabled link
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 0, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_get_enable(knet_h1, 1, 0, &enabled)
Test knet_link_get_enable with enabled link
FOE: knet_link_set_enable(knet_h1, 1, 0, 1)
FOE: knet_link_get_enable(knet_h1, 1, 0, &enabled)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] rx: host: 1 link: 0 received pong: 1
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] link: host: 1 link: 0 is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] dstcache: Unable to find host: 1
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

</details>

<a id="on-48"></a>

## 48. api_knet_link_get_link_list_test · PASS

List the links for a host.

```sh
/usr/lib64/kronosnet/tests/api_knet_link_get_link_list_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Test knet_link_get_link_list incorrect knet_h
knet_handle_new at 0x3f7d903010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_link_get_link_list with unconfigured host_id
FOS: knet_link_get_link_list(knet_h1, 1, link_ids, &link_ids_entries)
[knet]: [ERROR] link: Unable to find host 1: Invalid argument
Test knet_link_get_link_list with incorrect link_id
FOE: knet_host_add(knet_h1, 1)
FOS: knet_link_get_link_list(knet_h1, 1, NULL, &link_ids_entries)
Test knet_link_get_link_list with incorrect link_ids_entries
FOS: knet_link_get_link_list(knet_h1, 1, link_ids, NULL)
Test knet_link_get_link_list with no links
FOE: knet_link_get_link_list(knet_h1, 1, link_ids, &link_ids_entries)
Test knet_link_get_link_list with 1 link
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 0, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_get_link_list(knet_h1, 1, link_ids, &link_ids_entries)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Checking thread: TX status: started req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

</details>

<a id="on-49"></a>

## 49. api_knet_link_get_ping_timers_test · PASS

Read link ping timers.

```sh
/usr/lib64/kronosnet/tests/api_knet_link_get_ping_timers_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Test knet_link_get_ping_timers incorrect knet_h
knet_handle_new at 0x3f9b7e4010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_link_get_ping_timers with unconfigured host_id
FOS: knet_link_get_ping_timers(knet_h1, 1, 0, &interval, &timeout, &precision)
[knet]: [ERROR] link: Unable to find host 1: Invalid argument
Test knet_link_get_ping_timers with incorrect linkid
FOE: knet_host_add(knet_h1, 1)
FOS: knet_link_get_ping_timers(knet_h1, 1, KNET_MAX_LINK, &interval, &timeout, &precision)
Test knet_link_get_ping_timers with incorrect interval
FOS: knet_link_get_ping_timers(knet_h1, 1, 0, NULL, &timeout, &precision)
Test knet_link_get_ping_timers with incorrect timeout
FOS: knet_link_get_ping_timers(knet_h1, 1, 0, &interval, NULL, &precision)
Test knet_link_get_ping_timers with incorrect interval
FOS: knet_link_get_ping_timers(knet_h1, 1, 0, &interval, &timeout, NULL)
Test knet_link_get_ping_timers with unconfigured link
FOS: knet_link_get_ping_timers(knet_h1, 1, 0, &interval, &timeout, &precision)
[knet]: [ERROR] link: host 1 link 0 is not configured: Invalid argument
Test knet_link_get_ping_timers with correct values
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 0, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_get_ping_timers(knet_h1, 1, 0, &interval, &timeout, &precision)
DEFAULT: int: 1000 timeout: 2000 prec: 2048
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

</details>

<a id="on-50"></a>

## 50. api_knet_link_get_pong_count_test · PASS

Read the required number of ping replies.

```sh
/usr/lib64/kronosnet/tests/api_knet_link_get_pong_count_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Test knet_link_get_pong_count incorrect knet_h
knet_handle_new at 0x3faa1aa010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_link_get_pong_count with unconfigured host_id
FOS: knet_link_get_pong_count(knet_h1, 1, 0, &pong_count)
[knet]: [ERROR] link: Unable to find host 1: Invalid argument
Test knet_link_get_pong_count with incorrect linkid
FOE: knet_host_add(knet_h1, 1)
FOS: knet_link_get_pong_count(knet_h1, 1, KNET_MAX_LINK, &pong_count)
Test knet_link_get_pong_count with incorrect pong count
FOS: knet_link_get_pong_count(knet_h1, 1, 0, NULL)
Test knet_link_get_pong_count with unconfigured link
FOS: knet_link_get_pong_count(knet_h1, 1, 0, &pong_count)
[knet]: [ERROR] link: host 1 link 0 is not configured: Invalid argument
Test knet_link_get_pong_count with correct values
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 0, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_set_pong_count(knet_h1, 1, 0, 3)
[knet]: [debug] link: host: 1 link: 0 pong count update: 3
FOE: knet_link_get_pong_count(knet_h1, 1, 0, &pong_count)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Checking thread: TX status: started req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

</details>

<a id="on-51"></a>

## 51. api_knet_link_get_priority_test · PASS

Read link priority.

```sh
/usr/lib64/kronosnet/tests/api_knet_link_get_priority_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Test knet_link_get_priority incorrect knet_h
knet_handle_new at 0x3fb9214010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_link_get_priority with unconfigured host_id
FOS: knet_link_get_priority(knet_h1, 1, 0, &priority)
[knet]: [ERROR] link: Unable to find host 1: Invalid argument
Test knet_link_get_priority with incorrect linkid
FOE: knet_host_add(knet_h1, 1)
FOS: knet_link_get_priority(knet_h1, 1, KNET_MAX_LINK, &priority)
Test knet_link_get_priority with unconfigured link
FOS: knet_link_get_priority(knet_h1, 1, 0, &priority)
[knet]: [ERROR] link: host 1 link 0 is not configured: Invalid argument
Test knet_link_get_priority with incorrect priority
FOS: knet_link_get_priority(knet_h1, 1, 0, NULL)
Test knet_link_get_priority with correct values
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 0, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_set_priority(knet_h1, 1, 0, 1)
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 1)
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [debug] link: host: 1 link: 0 priority set to: 1
FOE: knet_link_get_priority(knet_h1, 1, 0, &priority)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: started req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

</details>

<a id="on-52"></a>

## 52. api_knet_link_get_status_test · PASS

Query link status.

```sh
/usr/lib64/kronosnet/tests/api_knet_link_get_status_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Test knet_link_get_status incorrect knet_h
knet_handle_new at 0x3fae1e9010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_link_get_status with unconfigured host_id
FOS: knet_link_get_status(knet_h1, 1, 0, &status, sizeof(struct knet_link_status))
[knet]: [ERROR] link: Unable to find host 1: Invalid argument
Test knet_link_get_status with incorrect linkid
FOE: knet_host_add(knet_h1, 1)
FOS: knet_link_get_status(knet_h1, 1, KNET_MAX_LINK, &status, sizeof(struct knet_link_status))
Test knet_link_get_status with incorrect status
FOS: knet_link_get_status(knet_h1, 1, 0, NULL, 0)
Test knet_link_get_status with unconfigured link
FOS: knet_link_get_status(knet_h1, 1, 0, &status, sizeof(struct knet_link_status))
[knet]: [ERROR] link: host 1 link 0 is not configured: Invalid argument
Test knet_link_get_status with correct values
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 0, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_get_status(knet_h1, 1, 0, &status, sizeof(struct knet_link_status))
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Checking thread: TX status: started req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

</details>

<a id="on-53"></a>

## 53. api_knet_link_insert_acl_test · PASS

Insert a rule into a link’s access list.

```sh
/usr/lib64/kronosnet/tests/api_knet_link_insert_acl_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Using port 3247
Using port 3247
Test knet_link_insert_acl incorrect knet_h
knet_handle_new at 0x3fa0c83010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_link_insert_acl with unconfigured host
FOS: knet_link_insert_acl(knet_h1, 1, 0, 0, &lo, &lo, CHECK_TYPE_ADDRESS, CHECK_ACCEPT)
[knet]: [ERROR] link: Unable to find host 1: Invalid argument
Test knet_link_insert_acl with unconfigured link
FOE: knet_host_add(knet_h1, 1)
FOS: knet_link_insert_acl(knet_h1, 1, 0, 0, &lo, &lo, CHECK_TYPE_ADDRESS, CHECK_ACCEPT)
[knet]: [ERROR] link: host 1 link 0 is not configured: Invalid argument
Test knet_link_insert_acl with invalid link
FOS: knet_link_insert_acl(knet_h1, 1, KNET_MAX_LINK, 0, &lo, &lo, CHECK_TYPE_ADDRESS, CHECK_ACCEPT)
Test knet_link_insert_acl with invalid ss1
FOS: knet_link_insert_acl(knet_h1, 1, 0, 0, NULL, &lo, CHECK_TYPE_ADDRESS, CHECK_ACCEPT)
Test knet_link_insert_acl with invalid ss2
FOS: knet_link_insert_acl(knet_h1, 1, 0, 0, &lo, NULL, CHECK_TYPE_RANGE, CHECK_ACCEPT)
Test knet_link_insert_acl with non matching families
FOS: knet_link_insert_acl(knet_h1, 1, 0, 0, &lo, &lo6, CHECK_TYPE_RANGE, CHECK_ACCEPT)
Test knet_link_insert_acl with wrong check_type
FOS: knet_link_insert_acl(knet_h1, 1, 0, 0, &lo, &lo, CHECK_TYPE_RANGE + CHECK_TYPE_MASK + CHECK_TYPE_ADDRESS + 1, CHECK_ACCEPT)
Test knet_link_insert_acl with wrong acceptreject
FOS: knet_link_insert_acl(knet_h1, 1, 0, 0, &lo, &lo, CHECK_TYPE_ADDRESS, CHECK_ACCEPT + CHECK_REJECT + 1)
Test knet_link_insert_acl with point to point link
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 0, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOS: knet_link_insert_acl(knet_h1, 1, 0, 0, &lo, &lo, CHECK_TYPE_ADDRESS, CHECK_ACCEPT)
[knet]: [ERROR] link: host 1 link 0 is a point to point connection: Invalid argument
FOE: knet_link_clear_config(knet_h1, 1, 0)
[knet]: [debug] link: host: 1 link: 0 config has been wiped
Test knet_link_insert_acl with dynamic link
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 1, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_insert_acl(knet_h1, 1, 0, 0, &lo, &lo, CHECK_TYPE_ADDRESS, CHECK_ACCEPT)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

</details>

<a id="on-54"></a>

## 54. api_knet_link_rm_acl_test · PASS

Remove a link access rule.

```sh
/usr/lib64/kronosnet/tests/api_knet_link_rm_acl_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Using port 3255
Using port 3255
Test knet_link_rm_acl incorrect knet_h
knet_handle_new at 0x3f8b260010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_link_rm_acl with unconfigured host
FOS: knet_link_rm_acl(knet_h1, 1, 0, &lo, &lo, CHECK_TYPE_ADDRESS, CHECK_ACCEPT)
[knet]: [ERROR] link: Unable to find host 1: Invalid argument
Test knet_link_rm_acl with unconfigured link
FOE: knet_host_add(knet_h1, 1)
FOS: knet_link_rm_acl(knet_h1, 1, 0, &lo, &lo, CHECK_TYPE_ADDRESS, CHECK_ACCEPT)
[knet]: [ERROR] link: host 1 link 0 is not configured: Invalid argument
Test knet_link_rm_acl with invalid link
FOS: knet_link_rm_acl(knet_h1, 1, KNET_MAX_LINK, &lo, &lo, CHECK_TYPE_ADDRESS, CHECK_ACCEPT)
Test knet_link_rm_acl with invalid ss1
FOS: knet_link_rm_acl(knet_h1, 1, 0, NULL, &lo, CHECK_TYPE_ADDRESS, CHECK_ACCEPT)
Test knet_link_rm_acl with invalid ss2
FOS: knet_link_rm_acl(knet_h1, 1, 0, &lo, NULL, CHECK_TYPE_RANGE, CHECK_ACCEPT)
Test knet_link_rm_acl with non matching families
FOS: knet_link_rm_acl(knet_h1, 1, 0, &lo, &lo6, CHECK_TYPE_RANGE, CHECK_ACCEPT)
Test knet_link_rm_acl with wrong check_type
FOS: knet_link_rm_acl(knet_h1, 1, 0, &lo, &lo, CHECK_TYPE_RANGE + CHECK_TYPE_MASK + CHECK_TYPE_ADDRESS + 1, CHECK_ACCEPT)
Test knet_link_rm_acl with wrong acceptreject
FOS: knet_link_rm_acl(knet_h1, 1, 0, &lo, &lo, CHECK_TYPE_ADDRESS, CHECK_ACCEPT + CHECK_REJECT + 1)
Test knet_link_rm_acl with point to point link
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 0, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOS: knet_link_rm_acl(knet_h1, 1, 0, &lo, &lo, CHECK_TYPE_ADDRESS, CHECK_ACCEPT)
[knet]: [ERROR] link: host 1 link 0 is a point to point connection: Invalid argument
FOE: knet_link_clear_config(knet_h1, 1, 0)
[knet]: [debug] link: host: 1 link: 0 config has been wiped
Test knet_link_rm_acl with dynamic link
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 1, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_add_acl(knet_h1, 1, 0, &lo, &lo, CHECK_TYPE_ADDRESS, CHECK_ACCEPT)
FOE: knet_link_rm_acl(knet_h1, 1, 0, &lo, &lo, CHECK_TYPE_ADDRESS, CHECK_ACCEPT)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

</details>

<a id="on-55"></a>

## 55. api_knet_link_set_config_test · PASS

Configure a network link.

```sh
/usr/lib64/kronosnet/tests/api_knet_link_set_config_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Using port 0
Test knet_link_set_config incorrect knet_h
knet_handle_new at 0x3fadf4c010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_link_set_config with unconfigured host_id
FOS: knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, &lo, &lo, 0)
[knet]: [ERROR] link: Unable to find host 1: Invalid argument
Test knet_link_set_config with bad transport type
FOS: knet_link_set_config(knet_h1, 1, 0, KNET_MAX_TRANSPORTS, &lo, &lo, 0)
Test knet_link_set_config with incorrect linkid
FOE: knet_host_add(knet_h1, 1)
FOS: knet_link_set_config(knet_h1, 1, KNET_MAX_LINK, KNET_TRANSPORT_UDP, &lo, &lo, 0)
Test knet_link_set_config with incorrect src_addr
FOS: knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, NULL, &lo, 0)
Test knet_link_set_config with conflicting address families
FOE: make_local_sockaddr6(&lo6, -1)
Using port 0
FOS: knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, &lo, &lo6, 0)
[knet]: [ERROR] link: Source address family does not match destination address family
Test knet_link_set_config with dynamic dst_addr
FOE: knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, &lo, NULL, 0)
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_get_status(knet_h1, 1, 0, &link_status, sizeof(struct knet_link_status))
Test knet_link_set_config with dynamic link (0) and static link (1)
FOS: knet_link_set_config(knet_h1, 1, 1, KNET_TRANSPORT_UDP, &lo, &lo, 0)
[knet]: [ERROR] link: Failed to configure host 1 link 1 dyn 0. Conflicts with host 1 link 0 dyn 1: Invalid argument
Test knet_link_set_config with already configured link
FOS: knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, &lo, NULL, 0)
[knet]: [ERROR] link: Host 1 link 0 is currently configured: Device or resource busy
Test knet_link_set_config with link enabled
FOE: knet_link_set_enable(knet_h1, 1, 0, 1)
FOE: knet_link_get_status(knet_h1, 1, 0, &link_status, sizeof(struct knet_link_status))
FOS: knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, &lo, NULL, 0)
[knet]: [ERROR] link: Host 1 link 0 is currently configured: Device or resource busy
FOE: knet_link_set_enable(knet_h1, 1, 0, 0)
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [debug] link: host: 1 link: 0 is disabled
FOE: knet_link_clear_config(knet_h1, 1, 0)
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [debug] link: host: 1 link: 0 config has been wiped
Test knet_link_set_config with static dst_addr
FOE: knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, &lo, &lo, 0)
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_get_status(knet_h1, 1, 0, &link_status, sizeof(struct knet_link_status))
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

</details>

<a id="on-56"></a>

## 56. api_knet_link_set_enable_test · PASS

Enable or disable a link.

```sh
/usr/lib64/kronosnet/tests/api_knet_link_set_enable_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Testing with UDP
Using port 3271
Using port 3272
Test knet_link_set_enable incorrect knet_h
knet_handle_new at 0x3fba8e1010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_link_set_enable with unconfigured host_id
FOS: knet_link_set_enable(knet_h1, 1, 0, 1)
[knet]: [ERROR] link: Unable to find host 1: Invalid argument
Test knet_link_set_enable with incorrect linkid
FOE: knet_host_add(knet_h1, 1)
FOS: knet_link_set_enable(knet_h1, 1, KNET_MAX_LINK, 1)
Test knet_link_set_enable with unconfigured link
FOS: knet_link_set_enable(knet_h1, 1, 0, 1)
[knet]: [ERROR] link: host 1 link 0 is not configured: Invalid argument
Test knet_link_set_enable with incorrect values
FOE: knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, &src, &dst, 0)
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOS: knet_link_set_enable(knet_h1, 1, 0, 2)
Test knet_link_set_enable with correct values (1)
FOE: knet_link_set_enable(knet_h1, 1, 0, 1)
Test knet_link_set_enable with correct values (0)
FOE: knet_link_set_enable(knet_h1, 1, 0, 0)
[knet]: [debug] link: host: 1 link: 0 is disabled
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
Testing with SCTP
Using port 3271
Using port 3272
Test knet_link_set_enable incorrect knet_h
knet_handle_new at 0x3fba8e1010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_link_set_enable with unconfigured host_id
FOS: knet_link_set_enable(knet_h1, 1, 0, 1)
[knet]: [ERROR] link: Unable to find host 1: Invalid argument
Test knet_link_set_enable with incorrect linkid
FOE: knet_host_add(knet_h1, 1)
FOS: knet_link_set_enable(knet_h1, 1, KNET_MAX_LINK, 1)
Test knet_link_set_enable with unconfigured link
FOS: knet_link_set_enable(knet_h1, 1, 0, 1)
[knet]: [ERROR] link: host 1 link 0 is not configured: Invalid argument
Test knet_link_set_enable with incorrect values
FOS: knet_link_set_enable(knet_h1, 1, 0, 2)
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] sctp: Listening on fd 16 for 127.0.0.1:3271
[knet]: [debug] transport: FREEBIND enabled on socket: 17
[knet]: [debug] transport: PMTUDISC enabled on socket: 17
[knet]: [debug] sctp: SCTP socket 17 received error: Operation now in progress
[knet]: [debug] link: host: 1 link: 0 is configured
Test knet_link_set_enable with correct values (1)
FOE: knet_link_set_enable(knet_h1, 1, 0, 1)
[knet]: [debug] sctp: [event] sctp assoc change socket 17: cant str assoc
[knet]: [debug] sctp: Notifying connect thread that sockfd 17 received an error
[knet]: [debug] sctp: Notifying connect thread that sockfd 17 received a link down event
Wait 2 seconds for sockets to connect
Test knet_link_set_enable with correct values (0)
FOE: knet_link_set_enable(knet_h1, 1, 0, 0)
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [debug] sctp: Received notification from rx_error for connected socket
[knet]: [debug] sctp: Processing connected error on socket: 17
[knet]: [debug] transport: FREEBIND enabled on socket: 17
[knet]: [debug] transport: PMTUDISC enabled on socket: 17
[knet]: [debug] sctp: SCTP socket 17 received error: Operation now in progress
[knet]: [debug] sctp: SCTP socket 17 received error: Operation now in progress
[knet]: [info] sctp: SCTP connect on 17 to 127.0.0.1 port 3272 failed: Connection refused
[knet]: [debug] rx: Transport is processing sock OOB data, continue
[knet]: [debug] sctp: [event] sctp assoc change socket 17: cant str assoc
[knet]: [debug] sctp: Notifying connect thread that sockfd 17 received an error
[knet]: [debug] rx: Transport is processing sock OOB data, continue
[knet]: [debug] sctp: [event] sctp assoc change socket 17: cant str assoc
[knet]: [debug] sctp: Notifying connect thread that sockfd 17 received an error
[knet]: [debug] rx: Transport is processing sock OOB data, continue
[knet]: [debug] sctp: Received notification from rx_error for connected socket
[knet]: [debug] sctp: Processing connected error on socket: 17
[knet]: [debug] sctp: SCTP socket 17 received error: Operation now in progress
[knet]: [info] sctp: SCTP connect on 17 to 127.0.0.1 port 3272 failed: Connection refused
[knet]: [debug] sctp: [event] sctp assoc change socket 17: cant str assoc
[knet]: [debug] sctp: Notifying connect thread that sockfd 17 received an error
[knet]: [debug] rx: Transport is processing sock OOB data, continue
[knet]: [debug] sctp: Notifying connect thread that sockfd 17 received a link down event
[knet]: [debug] link: host: 1 link: 0 is disabled
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] sctp: Received notification from rx_error for connected socket
[knet]: [debug] sctp: Processing connected error on socket: 17
[knet]: [debug] transport: FREEBIND enabled on socket: 17
[knet]: [debug] transport: PMTUDISC enabled on socket: 17
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] sctp: SCTP socket 17 received error: Operation now in progress
[knet]: [debug] sctp: SCTP socket 17 received error: Operation now in progress
[knet]: [info] sctp: SCTP connect on 17 to 127.0.0.1 port 3272 failed: Connection refused
[knet]: [debug] sctp: [event] sctp assoc change socket 17: cant str assoc
[knet]: [debug] sctp: Notifying connect thread that sockfd 17 received an error
[knet]: [debug] rx: Transport is processing sock OOB data, continue
[knet]: [debug] sctp: [event] sctp assoc change socket 17: cant str assoc
[knet]: [debug] sctp: Notifying connect thread that sockfd 17 received an error
[knet]: [debug] rx: Transport is processing sock OOB data, continue
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

</details>

<a id="on-57"></a>

## 57. api_knet_link_set_ping_timers_test · PASS

Configure link ping timers.

```sh
/usr/lib64/kronosnet/tests/api_knet_link_set_ping_timers_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Using port 3286
Using port 3287
Test knet_link_set_ping_timers incorrect knet_h
knet_handle_new at 0x3f8ed22010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_link_set_ping_timers with unconfigured host_id
FOS: knet_link_set_ping_timers(knet_h1, 1, 0, 1000, 2000, 2048)
[knet]: [ERROR] link: Unable to find host 1: Invalid argument
Test knet_link_set_ping_timers with incorrect linkid
FOE: knet_host_add(knet_h1, 1)
FOS: knet_link_set_ping_timers(knet_h1, 1, KNET_MAX_LINK, 1000, 2000, 2048)
Test knet_link_set_ping_timers with incorrect interval
FOS: knet_link_set_ping_timers(knet_h1, 1, 0, 0, 2000, 2048)
Test knet_link_set_ping_timers with 0 timeout
FOS: knet_link_set_ping_timers(knet_h1, 1, 0, 1000, 0, 2048)
Test knet_link_set_ping_timers with incorrect interval
FOS: knet_link_set_ping_timers(knet_h1, 1, 0, 1000, 2000, 0)
Test knet_link_set_ping_timers with unconfigured link
FOS: knet_link_set_ping_timers(knet_h1, 1, 0, 1000, 2000, 2048)
[knet]: [ERROR] link: host 1 link 0 is not configured: Invalid argument
Configure linkFOE: knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, &src, &dst, 0)
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
Test knet_link_set_ping_timers with too small timeout
FOS: knet_link_set_ping_timers(knet_h1, 1, 0, 1000, (KNET_THREADS_TIMERES / 2000), 2048)
[knet]: [ERROR] link: host: 1 link: 0 pong timeout: 100 too small (Invalid argument). timeout cannot be less than thread_timer_res (200 ms)
Test knet_link_set_ping_timers with correct values
FOE: knet_link_set_ping_timers(knet_h1, 1, 0, 1000, 2000, 2048)
[knet]: [debug] link: host: 1 link: 0 timeout update - interval: 1000000 timeout: 2000000 precision: 2048
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

</details>

<a id="on-58"></a>

## 58. api_knet_link_set_pong_count_test · PASS

Set the required number of ping replies.

```sh
/usr/lib64/kronosnet/tests/api_knet_link_set_pong_count_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Using port 3294
Using port 3295
Test knet_link_set_pong_count incorrect knet_h
knet_handle_new at 0x3fa2873010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_link_set_pong_count with unconfigured host_id
FOS: knet_link_set_pong_count(knet_h1, 1, 0, 2)
[knet]: [ERROR] link: Unable to find host 1: Invalid argument
Test knet_link_set_pong_count with incorrect linkid
FOE: knet_host_add(knet_h1, 1)
FOS: knet_link_set_pong_count(knet_h1, 1, KNET_MAX_LINK, 2)
Test knet_link_set_pong_count with incorrect pong count
FOS: knet_link_set_pong_count(knet_h1, 1, 0, 0)
Test knet_link_set_pong_count with unconfigured link
FOS: knet_link_set_pong_count(knet_h1, 1, 0, 2)
[knet]: [ERROR] link: host 1 link 0 is not configured: Invalid argument
Test knet_link_set_pong_count with correct values
FOE: knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, &src, &dst, 0)
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_set_pong_count(knet_h1, 1, 0, 3)
[knet]: [debug] link: host: 1 link: 0 pong count update: 3
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Checking thread: TX status: started req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

</details>

<a id="on-59"></a>

## 59. api_knet_link_set_priority_test · PASS

Set link priority.

```sh
/usr/lib64/kronosnet/tests/api_knet_link_set_priority_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Using port 3302
Using port 3303
Test knet_link_set_priority incorrect knet_h
knet_handle_new at 0x3f9554b010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_link_set_priority with unconfigured host_id
FOS: knet_link_set_priority(knet_h1, 1, 0, 1)
[knet]: [ERROR] link: Unable to find host 1: Invalid argument
Test knet_link_set_priority with incorrect linkid
FOE: knet_host_add(knet_h1, 1)
FOS: knet_link_set_priority(knet_h1, 1, KNET_MAX_LINK, 2)
Test knet_link_set_priority with unconfigured link
FOS: knet_link_set_priority(knet_h1, 1, 0, 1)
[knet]: [ERROR] link: host 1 link 0 is not configured: Invalid argument
Test knet_link_set_priority with correct values
FOE: knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, &src, &dst, 0)
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_set_priority(knet_h1, 1, 0, 3)
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 3)
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [debug] link: host: 1 link: 0 priority set to: 3
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: started req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

</details>

<a id="on-60"></a>

## 60. api_knet_log_get_loglevel_id_test · PASS

Look up a log level ID by name.

```sh
/usr/lib64/kronosnet/tests/api_knet_log_get_loglevel_id_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Testing knet_log_get_loglevel_id normal lookup
Testing knet_log_get_loglevel_id bad lookup
```

</details>

<a id="on-61"></a>

## 61. api_knet_log_get_loglevel_name_test · PASS

Look up a log level name by ID.

```sh
/usr/lib64/kronosnet/tests/api_knet_log_get_loglevel_name_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Testing knet_log_get_loglevel_name normal lookup
Testing knet_log_get_loglevel_name bad lookup
```

</details>

<a id="on-62"></a>

## 62. api_knet_log_get_loglevel_test · PASS

Read the logging level.

```sh
/usr/lib64/kronosnet/tests/api_knet_log_get_loglevel_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Test knet_log_get_loglevel incorrect knet_h
knet_handle_new at 0x3fb0b7b010
Test knet_log_get_loglevel incorrect subsystem
FOS: knet_log_get_loglevel(knet_h1, KNET_SUB_UNKNOWN - 1, &level)
Test knet_log_get_loglevel incorrect log level
FOS: knet_log_get_loglevel(knet_h1, KNET_SUB_UNKNOWN, NULL)
Test knet_log_get_loglevel with valid parameters
FOE: knet_log_get_loglevel(knet_h1, KNET_SUB_UNKNOWN, &level)
```

</details>

<a id="on-63"></a>

## 63. api_knet_log_get_subsystem_id_test · PASS

Look up a logging subsystem ID.

```sh
/usr/lib64/kronosnet/tests/api_knet_log_get_subsystem_id_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Testing knet_log_get_subsystem_id normal lookup
Testing knet_log_get_subsystem_id bad lookup
```

</details>

<a id="on-64"></a>

## 64. api_knet_log_get_subsystem_name_test · PASS

Look up a logging subsystem name.

```sh
/usr/lib64/kronosnet/tests/api_knet_log_get_subsystem_name_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Testing knet_log_get_subsystem_name normal lookup
Testing knet_log_get_subsystem_name bad lookup (within boundaries)
Testing knet_log_get_subsystem_name bad lookup (outside boundaries)
```

</details>

<a id="on-65"></a>

## 65. api_knet_log_set_loglevel_test · PASS

Set the logging level.

```sh
/usr/lib64/kronosnet/tests/api_knet_log_set_loglevel_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Test knet_log_set_loglevel incorrect knet_h
knet_handle_new at 0x3f82dbc010
Test knet_log_set_loglevel incorrect subsystem
FOS: knet_log_set_loglevel(knet_h1, KNET_SUB_UNKNOWN - 1, KNET_LOG_DEBUG)
Test knet_log_set_loglevel incorrect log level
FOS: knet_log_set_loglevel(knet_h1, KNET_SUB_UNKNOWN, KNET_LOG_TRACE + 1)
Test knet_log_set_loglevel with valid parameters
FOE: knet_log_set_loglevel(knet_h1, KNET_SUB_UNKNOWN, KNET_LOG_DEBUG)
FOE: knet_log_set_loglevel(knet_h1, KNET_SUB_UNKNOWN, KNET_LOG_TRACE)
```

</details>

<a id="on-66"></a>

## 66. api_knet_recv_test · PASS

Receive data through a network handle.

```sh
/usr/lib64/kronosnet/tests/api_knet_recv_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Test knet_recv incorrect knet_h
knet_handle_new at 0x3f907c7010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_recv with no recv_buff
FOS: knet_recv(knet_h1, NULL, KNET_MAX_PACKET_SIZE, channel)
Test knet_recv with invalid recv_buff len (0)
FOS: knet_recv(knet_h1, recv_buff, 0, channel)
Test knet_recv with invalid recv_buff len (> KNET_MAX_PACKET_SIZE)
FOS: knet_recv(knet_h1, recv_buff, KNET_MAX_PACKET_SIZE + 1, channel)
Test knet_recv with invalid channel (-1)
FOS: knet_recv(knet_h1, recv_buff, KNET_MAX_PACKET_SIZE, channel)
Test knet_recv with invalid channel (KNET_DATAFD_MAX)
FOS: knet_recv(knet_h1, recv_buff, KNET_MAX_PACKET_SIZE, channel)
Test knet_recv with unconfigured channel
FOS: knet_recv(knet_h1, recv_buff, KNET_MAX_PACKET_SIZE, channel)
Test knet_recv with valid data
FOE: knet_handle_enable_sock_notify(knet_h1, &private_data, sock_notify)
[knet]: [debug] handle: sock_notify_fn enabled
FOE: knet_handle_add_datafd(knet_h1, &datafd, &channel)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

</details>

<a id="on-67"></a>

## 67. api_knet_send_compress_test · PASS

Send compressed data.

```sh
/usr/lib64/kronosnet/tests/api_knet_send_compress_test
```

<details>
<summary>Command output · exit 0</summary>

```text
knet_handle_new at 0x3f947cb010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_send with none and valid data
FOE: knet_handle_compress(knet_h1, &knet_handle_compress_cfg)
[knet]: [debug] compress: Initializing compress module [none/4/0]
FOE: knet_handle_enable_sock_notify(knet_h1, &private_data, sock_notify)
[knet]: [debug] handle: sock_notify_fn enabled
FOE: knet_handle_add_datafd(knet_h1, &datafd, &channel)
FOE: knet_host_add(knet_h1, 1)
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 0, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 18
[knet]: [debug] transport: PMTUDISC enabled on socket: 18
[knet]: [debug] udp: IP_RECVERR enabled on socket: 18
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 18
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 18
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_set_enable(knet_h1, 1, 0, 1)
FOE: knet_handle_setfwd(knet_h1, 1)
[knet]: [debug] handle: Data forwarding is enabled
FOE: wait_for_host(knet_h1, 1, 10, logfds[0], stdout)
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [debug] rx: host: 1 link: 0 received pong: 1
[knet]: [debug] rx: host: 1 link: 0 received pong: 2
[knet]: [debug] rx: host: 1 link: 0 received pong: 3
[knet]: [debug] rx: host: 1 link: 0 received pong: 4
[knet]: [debug] rx: host: 1 link: 0 received pong: 5
[knet]: [info] rx: host: 1 link: 0 is up
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [debug] host: host_status_change_notify_fn disabled
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] pmtud: Starting PMTUD for host: 1 link: 0
[knet]: [info] pmtud: PMTUD link change for host: 1 link: 0 from 522 to 65481
[knet]: [debug] pmtud: PMTUD completed for host: 1 link: 0 current link mtu: 65481
[knet]: [info] pmtud: Global data MTU changed to: 65481
FOE: knet_handle_setfwd(knet_h1, 0)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
FOE: wait_for_packet(knet_h1, 10, datafd, logfds[0], stdout)
FOE: knet_handle_get_stats(knet_h1, &stats, sizeof(stats))
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [debug] link: host: 1 link: 0 is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] dstcache: Unable to find host: 1
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
knet_handle_new at 0x3f947cb010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_send with zlib and valid data
FOE: knet_handle_compress(knet_h1, &knet_handle_compress_cfg)
[knet]: [debug] compress: Initializing compress module [zlib/4/0]
[knet]: [debug] compress: resetting compression threshold to default (100)
[knet]: [info] common: compress_zlib.so has been loaded from /usr/lib64/kronosnet/compress_zlib.so
FOE: knet_handle_enable_sock_notify(knet_h1, &private_data, sock_notify)
[knet]: [debug] handle: sock_notify_fn enabled
FOE: knet_handle_add_datafd(knet_h1, &datafd, &channel)
FOE: knet_host_add(knet_h1, 1)
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 0, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 18
[knet]: [debug] transport: PMTUDISC enabled on socket: 18
[knet]: [debug] udp: IP_RECVERR enabled on socket: 18
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 18
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 18
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_set_enable(knet_h1, 1, 0, 1)
FOE: knet_handle_setfwd(knet_h1, 1)
[knet]: [debug] handle: Data forwarding is enabled
FOE: wait_for_host(knet_h1, 1, 10, logfds[0], stdout)
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [debug] rx: host: 1 link: 0 received pong: 1
[knet]: [debug] rx: host: 1 link: 0 received pong: 2
[knet]: [debug] rx: host: 1 link: 0 received pong: 3
[knet]: [debug] rx: host: 1 link: 0 received pong: 4
[knet]: [debug] rx: host: 1 link: 0 received pong: 5
[knet]: [info] rx: host: 1 link: 0 is up
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [debug] host: host_status_change_notify_fn disabled
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] pmtud: Starting PMTUD for host: 1 link: 0
[knet]: [info] pmtud: PMTUD link change for host: 1 link: 0 from 522 to 65481
[knet]: [debug] pmtud: PMTUD completed for host: 1 link: 0 current link mtu: 65481
[knet]: [info] pmtud: Global data MTU changed to: 65481
FOE: knet_handle_setfwd(knet_h1, 0)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
FOE: wait_for_packet(knet_h1, 10, datafd, logfds[0], stdout)
FOE: knet_handle_get_stats(knet_h1, &stats, sizeof(stats))
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [debug] link: host: 1 link: 0 is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] dstcache: Unable to find host: 1
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: started req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
knet_handle_new at 0x3f947cb010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_send with lz4 and valid data
FOE: knet_handle_compress(knet_h1, &knet_handle_compress_cfg)
[knet]: [debug] compress: Initializing compress module [lz4/4/0]
[knet]: [debug] compress: resetting compression threshold to default (100)
[knet]: [info] common: compress_lz4.so has been loaded from /usr/lib64/kronosnet/compress_lz4.so
FOE: knet_handle_enable_sock_notify(knet_h1, &private_data, sock_notify)
[knet]: [debug] handle: sock_notify_fn enabled
FOE: knet_handle_add_datafd(knet_h1, &datafd, &channel)
FOE: knet_host_add(knet_h1, 1)
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 0, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 18
[knet]: [debug] transport: PMTUDISC enabled on socket: 18
[knet]: [debug] udp: IP_RECVERR enabled on socket: 18
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 18
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 18
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_set_enable(knet_h1, 1, 0, 1)
FOE: knet_handle_setfwd(knet_h1, 1)
[knet]: [debug] handle: Data forwarding is enabled
FOE: wait_for_host(knet_h1, 1, 10, logfds[0], stdout)
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [debug] rx: host: 1 link: 0 received pong: 1
[knet]: [debug] rx: host: 1 link: 0 received pong: 2
[knet]: [debug] rx: host: 1 link: 0 received pong: 3
[knet]: [debug] rx: host: 1 link: 0 received pong: 4
[knet]: [debug] rx: host: 1 link: 0 received pong: 5
[knet]: [info] rx: host: 1 link: 0 is up
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [debug] host: host_status_change_notify_fn disabled
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] pmtud: Starting PMTUD for host: 1 link: 0
[knet]: [info] pmtud: PMTUD link change for host: 1 link: 0 from 522 to 65481
[knet]: [debug] pmtud: PMTUD completed for host: 1 link: 0 current link mtu: 65481
[knet]: [info] pmtud: Global data MTU changed to: 65481
FOE: knet_handle_setfwd(knet_h1, 0)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
FOE: wait_for_packet(knet_h1, 10, datafd, logfds[0], stdout)
FOE: knet_handle_get_stats(knet_h1, &stats, sizeof(stats))
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [debug] link: host: 1 link: 0 is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] dstcache: Unable to find host: 1
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: started req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
knet_handle_new at 0x3f947cb010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_send with lz4hc and valid data
FOE: knet_handle_compress(knet_h1, &knet_handle_compress_cfg)
[knet]: [debug] compress: Initializing compress module [lz4hc/4/0]
[knet]: [debug] compress: resetting compression threshold to default (100)
[knet]: [info] common: compress_lz4hc.so has been loaded from /usr/lib64/kronosnet/compress_lz4hc.so
FOE: knet_handle_enable_sock_notify(knet_h1, &private_data, sock_notify)
[knet]: [debug] handle: sock_notify_fn enabled
FOE: knet_handle_add_datafd(knet_h1, &datafd, &channel)
FOE: knet_host_add(knet_h1, 1)
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 0, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 18
[knet]: [debug] transport: PMTUDISC enabled on socket: 18
[knet]: [debug] udp: IP_RECVERR enabled on socket: 18
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 18
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 18
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_set_enable(knet_h1, 1, 0, 1)
FOE: knet_handle_setfwd(knet_h1, 1)
[knet]: [debug] handle: Data forwarding is enabled
FOE: wait_for_host(knet_h1, 1, 10, logfds[0], stdout)
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [debug] rx: host: 1 link: 0 received pong: 1
[knet]: [debug] rx: host: 1 link: 0 received pong: 2
[knet]: [debug] rx: host: 1 link: 0 received pong: 3
[knet]: [debug] rx: host: 1 link: 0 received pong: 4
[knet]: [debug] rx: host: 1 link: 0 received pong: 5
[knet]: [info] rx: host: 1 link: 0 is up
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [debug] host: host_status_change_notify_fn disabled
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] pmtud: Starting PMTUD for host: 1 link: 0
[knet]: [info] pmtud: PMTUD link change for host: 1 link: 0 from 522 to 65481
[knet]: [debug] pmtud: PMTUD completed for host: 1 link: 0 current link mtu: 65481
[knet]: [info] pmtud: Global data MTU changed to: 65481
FOE: knet_handle_setfwd(knet_h1, 0)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
FOE: wait_for_packet(knet_h1, 10, datafd, logfds[0], stdout)
FOE: knet_handle_get_stats(knet_h1, &stats, sizeof(stats))
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [debug] link: host: 1 link: 0 is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] dstcache: Unable to find host: 1
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: started req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
knet_handle_new at 0x3f947cb010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_send with lzo2 and valid data
FOE: knet_handle_compress(knet_h1, &knet_handle_compress_cfg)
[knet]: [debug] compress: Initializing compress module [lzo2/4/0]
[knet]: [debug] compress: resetting compression threshold to default (100)
[knet]: [info] common: compress_lzo2.so has been loaded from /usr/lib64/kronosnet/compress_lzo2.so
[knet]: [WARNING] lzo2comp: Unknown lzo2 internal compress method. lzo1x_1_compress will be used as default fallback
FOE: knet_handle_enable_sock_notify(knet_h1, &private_data, sock_notify)
[knet]: [debug] handle: sock_notify_fn enabled
FOE: knet_handle_add_datafd(knet_h1, &datafd, &channel)
FOE: knet_host_add(knet_h1, 1)
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 0, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 18
[knet]: [debug] transport: PMTUDISC enabled on socket: 18
[knet]: [debug] udp: IP_RECVERR enabled on socket: 18
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 18
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 18
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_set_enable(knet_h1, 1, 0, 1)
FOE: knet_handle_setfwd(knet_h1, 1)
[knet]: [debug] handle: Data forwarding is enabled
FOE: wait_for_host(knet_h1, 1, 10, logfds[0], stdout)
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [debug] rx: host: 1 link: 0 received pong: 1
[knet]: [debug] rx: host: 1 link: 0 received pong: 2
[knet]: [debug] rx: host: 1 link: 0 received pong: 3
[knet]: [debug] rx: host: 1 link: 0 received pong: 4
[knet]: [debug] rx: host: 1 link: 0 received pong: 5
[knet]: [info] rx: host: 1 link: 0 is up
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [debug] host: host_status_change_notify_fn disabled
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] pmtud: Starting PMTUD for host: 1 link: 0
[knet]: [info] pmtud: PMTUD link change for host: 1 link: 0 from 522 to 65481
[knet]: [debug] pmtud: PMTUD completed for host: 1 link: 0 current link mtu: 65481
[knet]: [info] pmtud: Global data MTU changed to: 65481
FOE: knet_handle_setfwd(knet_h1, 0)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
FOE: wait_for_packet(knet_h1, 10, datafd, logfds[0], stdout)
FOE: knet_handle_get_stats(knet_h1, &stats, sizeof(stats))
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [debug] link: host: 1 link: 0 is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] dstcache: Unable to find host: 1
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: started req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
knet_handle_new at 0x3f947cb010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_send with lzma and valid data
FOE: knet_handle_compress(knet_h1, &knet_handle_compress_cfg)
[knet]: [debug] compress: Initializing compress module [lzma/4/0]
[knet]: [debug] compress: resetting compression threshold to default (100)
[knet]: [info] common: compress_lzma.so has been loaded from /usr/lib64/kronosnet/compress_lzma.so
FOE: knet_handle_enable_sock_notify(knet_h1, &private_data, sock_notify)
[knet]: [debug] handle: sock_notify_fn enabled
FOE: knet_handle_add_datafd(knet_h1, &datafd, &channel)
FOE: knet_host_add(knet_h1, 1)
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 0, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 18
[knet]: [debug] transport: PMTUDISC enabled on socket: 18
[knet]: [debug] udp: IP_RECVERR enabled on socket: 18
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 18
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 18
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_set_enable(knet_h1, 1, 0, 1)
FOE: knet_handle_setfwd(knet_h1, 1)
[knet]: [debug] handle: Data forwarding is enabled
FOE: wait_for_host(knet_h1, 1, 10, logfds[0], stdout)
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [debug] rx: host: 1 link: 0 received pong: 1
[knet]: [debug] rx: host: 1 link: 0 received pong: 2
[knet]: [debug] rx: host: 1 link: 0 received pong: 3
[knet]: [debug] rx: host: 1 link: 0 received pong: 4
[knet]: [debug] rx: host: 1 link: 0 received pong: 5
[knet]: [info] rx: host: 1 link: 0 is up
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [debug] host: host_status_change_notify_fn disabled
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] pmtud: Starting PMTUD for host: 1 link: 0
[knet]: [info] pmtud: PMTUD link change for host: 1 link: 0 from 522 to 65481
[knet]: [debug] pmtud: PMTUD completed for host: 1 link: 0 current link mtu: 65481
[knet]: [info] pmtud: Global data MTU changed to: 65481
FOE: knet_handle_setfwd(knet_h1, 0)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
FOE: wait_for_packet(knet_h1, 10, datafd, logfds[0], stdout)
FOE: knet_handle_get_stats(knet_h1, &stats, sizeof(stats))
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [debug] link: host: 1 link: 0 is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] dstcache: Unable to find host: 1
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
knet_handle_new at 0x3f947cb010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_send with bzip2 and valid data
FOE: knet_handle_compress(knet_h1, &knet_handle_compress_cfg)
[knet]: [debug] compress: Initializing compress module [bzip2/4/0]
[knet]: [debug] compress: resetting compression threshold to default (100)
[knet]: [info] common: compress_bzip2.so has been loaded from /usr/lib64/kronosnet/compress_bzip2.so
FOE: knet_handle_enable_sock_notify(knet_h1, &private_data, sock_notify)
[knet]: [debug] handle: sock_notify_fn enabled
FOE: knet_handle_add_datafd(knet_h1, &datafd, &channel)
FOE: knet_host_add(knet_h1, 1)
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 0, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 18
[knet]: [debug] transport: PMTUDISC enabled on socket: 18
[knet]: [debug] udp: IP_RECVERR enabled on socket: 18
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 18
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 18
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_set_enable(knet_h1, 1, 0, 1)
FOE: knet_handle_setfwd(knet_h1, 1)
[knet]: [debug] handle: Data forwarding is enabled
FOE: wait_for_host(knet_h1, 1, 10, logfds[0], stdout)
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [debug] rx: host: 1 link: 0 received pong: 1
[knet]: [debug] rx: host: 1 link: 0 received pong: 2
[knet]: [debug] rx: host: 1 link: 0 received pong: 3
[knet]: [debug] rx: host: 1 link: 0 received pong: 4
[knet]: [debug] rx: host: 1 link: 0 received pong: 5
[knet]: [info] rx: host: 1 link: 0 is up
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [debug] host: host_status_change_notify_fn disabled
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] pmtud: Starting PMTUD for host: 1 link: 0
[knet]: [info] pmtud: PMTUD link change for host: 1 link: 0 from 522 to 65481
[knet]: [debug] pmtud: PMTUD completed for host: 1 link: 0 current link mtu: 65481
[knet]: [info] pmtud: Global data MTU changed to: 65481
FOE: knet_handle_setfwd(knet_h1, 0)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
FOE: wait_for_packet(knet_h1, 10, datafd, logfds[0], stdout)
FOE: knet_handle_get_stats(knet_h1, &stats, sizeof(stats))
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [debug] link: host: 1 link: 0 is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] dstcache: Unable to find host: 1
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
knet_handle_new at 0x3f947cb010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_send with zstd and valid data
FOE: knet_handle_compress(knet_h1, &knet_handle_compress_cfg)
[knet]: [debug] compress: Initializing compress module [zstd/4/0]
[knet]: [debug] compress: resetting compression threshold to default (100)
[knet]: [info] common: compress_zstd.so has been loaded from /usr/lib64/kronosnet/compress_zstd.so
FOE: knet_handle_enable_sock_notify(knet_h1, &private_data, sock_notify)
[knet]: [debug] handle: sock_notify_fn enabled
FOE: knet_handle_add_datafd(knet_h1, &datafd, &channel)
FOE: knet_host_add(knet_h1, 1)
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 0, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 18
[knet]: [debug] transport: PMTUDISC enabled on socket: 18
[knet]: [debug] udp: IP_RECVERR enabled on socket: 18
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 18
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 18
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_set_enable(knet_h1, 1, 0, 1)
FOE: knet_handle_setfwd(knet_h1, 1)
[knet]: [debug] handle: Data forwarding is enabled
FOE: wait_for_host(knet_h1, 1, 10, logfds[0], stdout)
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [debug] rx: host: 1 link: 0 received pong: 1
[knet]: [debug] rx: host: 1 link: 0 received pong: 2
[knet]: [debug] rx: host: 1 link: 0 received pong: 3
[knet]: [debug] rx: host: 1 link: 0 received pong: 4
[knet]: [debug] rx: host: 1 link: 0 received pong: 5
[knet]: [info] rx: host: 1 link: 0 is up
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [debug] host: host_status_change_notify_fn disabled
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] pmtud: Starting PMTUD for host: 1 link: 0
[knet]: [info] pmtud: PMTUD link change for host: 1 link: 0 from 522 to 65481
[knet]: [debug] pmtud: PMTUD completed for host: 1 link: 0 current link mtu: 65481
[knet]: [info] pmtud: Global data MTU changed to: 65481
FOE: knet_handle_setfwd(knet_h1, 0)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
FOE: wait_for_packet(knet_h1, 10, datafd, logfds[0], stdout)
FOE: knet_handle_get_stats(knet_h1, &stats, sizeof(stats))
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [debug] link: host: 1 link: 0 is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] dstcache: Unable to find host: 1
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

</details>

<a id="on-68"></a>

## 68. api_knet_send_crypto_test · PASS

Send encrypted data.

```sh
/usr/lib64/kronosnet/tests/api_knet_send_crypto_test
```

<details>
<summary>Command output · exit 0</summary>

```text
knet_handle_new at 0x3f96412010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_send with nss and valid data
FOE: knet_handle_crypto(knet_h1, &knet_handle_crypto_cfg)
[knet]: [info] common: crypto_nss.so has been loaded from /usr/lib64/kronosnet/crypto_nss.so
[knet]: [debug] crypto: Initializing crypto module [nss/aes128/sha256]
[knet]: [debug] nsscrypto: Initializing nss crypto module [aes128/sha256]
[knet]: [debug] crypto: Testing if model crypt and decrypt works
[knet]: [debug] crypto: Only crypto traffic allowed for RX
[knet]: [debug] crypto: PMTUd has been reset to default
[knet]: [debug] crypto: Notifying PMTUd to rerun
FOE: knet_handle_enable_sock_notify(knet_h1, &private_data, sock_notify)
[knet]: [debug] handle: sock_notify_fn enabled
FOE: knet_handle_add_datafd(knet_h1, &datafd, &channel)
FOE: knet_host_add(knet_h1, 1)
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 0, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 18
[knet]: [debug] transport: PMTUDISC enabled on socket: 18
[knet]: [debug] udp: IP_RECVERR enabled on socket: 18
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 18
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 18
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_set_enable(knet_h1, 1, 0, 1)
FOE: knet_handle_setfwd(knet_h1, 1)
[knet]: [debug] handle: Data forwarding is enabled
FOE: wait_for_host(knet_h1, 1, 10, logfds[0], stdout)
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] rx: host: 1 link: 0 received pong: 1
[knet]: [debug] rx: host: 1 link: 0 received pong: 2
[knet]: [debug] rx: host: 1 link: 0 received pong: 3
[knet]: [debug] rx: host: 1 link: 0 received pong: 4
[knet]: [debug] rx: host: 1 link: 0 received pong: 5
[knet]: [info] rx: host: 1 link: 0 is up
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [debug] host: host_status_change_notify_fn disabled
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] pmtud: Starting PMTUD for host: 1 link: 0
[knet]: [info] pmtud: PMTUD link change for host: 1 link: 0 from 469 to 65429
[knet]: [debug] pmtud: PMTUD completed for host: 1 link: 0 current link mtu: 65429
[knet]: [info] pmtud: Global data MTU changed to: 65429
FOE: knet_handle_setfwd(knet_h1, 0)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
FOE: wait_for_packet(knet_h1, 10, datafd, logfds[0], stdout)
stats look wrong: tx_packets: 18, rx_packets: 2
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [debug] link: host: 1 link: 0 is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] dstcache: Unable to find host: 1
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
knet_handle_new at 0x3f96412010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_send with openssl and valid data
FOE: knet_handle_crypto(knet_h1, &knet_handle_crypto_cfg)
[knet]: [info] common: crypto_openssl.so has been loaded from /usr/lib64/kronosnet/crypto_openssl.so
[knet]: [debug] crypto: Initializing crypto module [openssl/aes128/sha256]
[knet]: [debug] opensslcrypto: Initializing openssl crypto module [aes128/sha256]
[knet]: [debug] crypto: Testing if model crypt and decrypt works
[knet]: [debug] crypto: Only crypto traffic allowed for RX
[knet]: [debug] crypto: PMTUd has been reset to default
[knet]: [debug] crypto: Notifying PMTUd to rerun
FOE: knet_handle_enable_sock_notify(knet_h1, &private_data, sock_notify)
[knet]: [debug] handle: sock_notify_fn enabled
FOE: knet_handle_add_datafd(knet_h1, &datafd, &channel)
FOE: knet_host_add(knet_h1, 1)
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 0, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 18
[knet]: [debug] transport: PMTUDISC enabled on socket: 18
[knet]: [debug] udp: IP_RECVERR enabled on socket: 18
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 18
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 18
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_set_enable(knet_h1, 1, 0, 1)
FOE: knet_handle_setfwd(knet_h1, 1)
[knet]: [debug] handle: Data forwarding is enabled
FOE: wait_for_host(knet_h1, 1, 10, logfds[0], stdout)
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] rx: host: 1 link: 0 received pong: 1
[knet]: [debug] rx: host: 1 link: 0 received pong: 2
[knet]: [debug] rx: host: 1 link: 0 received pong: 3
[knet]: [debug] rx: host: 1 link: 0 received pong: 4
[knet]: [debug] rx: host: 1 link: 0 received pong: 5
[knet]: [info] rx: host: 1 link: 0 is up
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [debug] host: host_status_change_notify_fn disabled
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] pmtud: Starting PMTUD for host: 1 link: 0
[knet]: [info] pmtud: PMTUD link change for host: 1 link: 0 from 469 to 65429
[knet]: [debug] pmtud: PMTUD completed for host: 1 link: 0 current link mtu: 65429
[knet]: [info] pmtud: Global data MTU changed to: 65429
FOE: knet_handle_setfwd(knet_h1, 0)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
FOE: wait_for_packet(knet_h1, 10, datafd, logfds[0], stdout)
stats look wrong: tx_packets: 18, rx_packets: 2
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [debug] link: host: 1 link: 0 is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] dstcache: Unable to find host: 1
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: started req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

</details>

<a id="on-69"></a>

## 69. api_knet_send_loopback_test · PASS

Send data through the loopback transport.

```sh
/usr/lib64/kronosnet/tests/api_knet_send_loopback_test
```

<details>
<summary>Command output · exit 0</summary>

```text
knet_handle_new at 0x3fab3c5010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test configuring multiple links with loopback
FOE: knet_handle_enable_sock_notify(knet_h1, &private_data, sock_notify)
[knet]: [debug] handle: sock_notify_fn enabled
FOE: knet_handle_add_datafd(knet_h1, &datafd, &channel)
FOE: knet_host_add(knet_h1, 1)
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_LOOPBACK, 0, AF_INET, 0, &lo)
Using port 1025
[knet]: [debug] link: host: 1 link: 0 is configured
Unable to configure link: Invalid argument
Test configuring UDP link after loopback
Unable to configure link: Invalid argument
Test configuring UDP link before loopback
FOE: knet_link_clear_config(knet_h1, 1, 0)
[knet]: [ERROR] link: Cannot create more than 1 link when loopback is active
[knet]: [ERROR] link: Cannot create more than 1 link when loopback is active
[knet]: [debug] link: host: 1 link: 0 config has been wiped
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 0, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 18
[knet]: [debug] transport: PMTUDISC enabled on socket: 18
[knet]: [debug] udp: IP_RECVERR enabled on socket: 18
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 18
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 18
[knet]: [debug] link: host: 1 link: 0 is configured
Unable to configure link: Invalid argument
Test knet_send with valid data
FOE: knet_handle_enable_access_lists(knet_h1, 1)
[knet]: [ERROR] link: Cannot add loopback link when other links are already configured.
[knet]: [debug] handle: Links access lists are enabled
FOE: knet_link_clear_config(knet_h1, 1, 0)
[knet]: [debug] link: host: 1 link: 0 config has been wiped
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_LOOPBACK, 0, AF_INET, 0, &lo)
Using port 1025
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_set_enable(knet_h1, 1, 0, 1)
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
FOE: knet_handle_setfwd(knet_h1, 1)
[knet]: [debug] handle: Data forwarding is enabled
FOE: wait_for_host(knet_h1, 1, 10, logfds[0], stdout)
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [debug] host: host_status_change_notify_fn disabled
FOE: knet_handle_setfwd(knet_h1, 0)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
FOE: wait_for_packet(knet_h1, 10, datafd, logfds[0], stdout)
FOE: knet_link_get_status(knet_h1, 1, 0, &link_status, sizeof(link_status))
Test knet_send with only localhost
FOE: knet_handle_setfwd(knet_h1, 1)
[knet]: [debug] handle: Data forwarding is enabled
FOE: knet_handle_enable_filter(knet_h1, NULL, dhost_filter)
[knet]: [debug] handle: dst_host_filter_fn enabled
FOE: knet_handle_setfwd(knet_h1, 0)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
FOE: wait_for_packet(knet_h1, 10, datafd, logfds[0], stdout)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [debug] link: host: 1 link: 0 is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] dstcache: Unable to find host: 1
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

</details>

<a id="on-70"></a>

## 70. api_knet_send_sync_test · PASS

Send data synchronously.

```sh
/usr/lib64/kronosnet/tests/api_knet_send_sync_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Test knet_send_sync incorrect knet_h
knet_handle_new at 0x3f922cd010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_send_sync with no send_buff
FOS: knet_send_sync(knet_h1, NULL, KNET_MAX_PACKET_SIZE, channel)
Test knet_send_sync with invalid send_buff len (0)
FOS: knet_send_sync(knet_h1, send_buff, 0, channel)
Test knet_send_sync with invalid send_buff len (> KNET_MAX_PACKET_SIZE)
FOS: knet_send_sync(knet_h1, send_buff, KNET_MAX_PACKET_SIZE + 1, channel)
Test knet_send_sync with invalid channel (-1)
FOS: knet_send_sync(knet_h1, send_buff, KNET_MAX_PACKET_SIZE, channel)
Test knet_send_sync with invalid channel (KNET_DATAFD_MAX)
FOS: knet_send_sync(knet_h1, send_buff, KNET_MAX_PACKET_SIZE, channel)
Test knet_send_sync with no filter configured
FOS: knet_send_sync(knet_h1, send_buff, KNET_MAX_PACKET_SIZE, channel)
FOE: knet_handle_enable_filter(knet_h1, NULL, dhost_filter)
[knet]: [debug] handle: dst_host_filter_fn enabled
Test knet_send_sync with unconfigured channel
FOS: knet_send_sync(knet_h1, send_buff, KNET_MAX_PACKET_SIZE, channel)
Test knet_send_sync with data forwarding disabled
FOE: knet_handle_enable_sock_notify(knet_h1, &private_data, sock_notify)
[knet]: [debug] handle: sock_notify_fn enabled
FOE: knet_handle_add_datafd(knet_h1, &datafd, &channel)
Test knet_send_sync with broken dst_host_filter
FOE: knet_handle_setfwd(knet_h1, 1)
[knet]: [debug] tx: Received data packet but forwarding is disabled
[knet]: [debug] handle: Data forwarding is enabled
Test knet_send_sync with dst_host_filter returning no host_ids_entries
Test knet_send_sync with host down
Test knet_send_sync with dst_host_filter returning too many host_ids_entries
FOE: knet_host_add(knet_h1, 1)
[knet]: [debug] tx: Error from dst_host_filter_fn: -1
[knet]: [debug] tx: Message is unicast but no dst_host_ids_entries
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 0, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 18
[knet]: [debug] transport: PMTUDISC enabled on socket: 18
[knet]: [debug] udp: IP_RECVERR enabled on socket: 18
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 18
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 18
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_set_enable(knet_h1, 1, 0, 1)
FOE: wait_for_host(knet_h1, 1, 10, logfds[0], stdout)
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [debug] rx: host: 1 link: 0 received pong: 1
[knet]: [debug] rx: host: 1 link: 0 received pong: 2
[knet]: [debug] rx: host: 1 link: 0 received pong: 3
[knet]: [debug] rx: host: 1 link: 0 received pong: 4
[knet]: [debug] rx: host: 1 link: 0 received pong: 5
[knet]: [info] rx: host: 1 link: 0 is up
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [debug] host: host_status_change_notify_fn disabled
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] pmtud: Starting PMTUD for host: 1 link: 0
[knet]: [info] pmtud: PMTUD link change for host: 1 link: 0 from 522 to 65481
[knet]: [debug] pmtud: PMTUD completed for host: 1 link: 0 current link mtu: 65481
[knet]: [info] pmtud: Global data MTU changed to: 65481
Test knet_send_sync with dst_host_filter returning mcast packets
Test knet_send_sync with valid data
FOE: knet_send_sync(knet_h1, send_buff, KNET_MAX_PACKET_SIZE, channel)
[knet]: [debug] tx: knet_send_sync is only supported with unicast packets for one destination
[knet]: [debug] tx: knet_send_sync is only supported with unicast packets for one destination
FOE: knet_handle_setfwd(knet_h1, 0)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [debug] link: host: 1 link: 0 is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] dstcache: Unable to find host: 1
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

</details>

<a id="on-71"></a>

## 71. api_knet_send_test · PASS

Send data through a network handle.

```sh
/usr/lib64/kronosnet/tests/api_knet_send_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Testing with UDP
Test knet_send incorrect knet_h
knet_handle_new at 0x3f976a2010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
FOE: knet_handle_enable_access_lists(knet_h1, 1)
[knet]: [debug] handle: Links access lists are enabled
Test knet_send with no send_buff
FOS: knet_send(knet_h1, NULL, KNET_MAX_PACKET_SIZE, channel)
Test knet_send with invalid send_buff len (0)
FOS: knet_send(knet_h1, send_buff, 0, channel)
Test knet_send with invalid send_buff len (> KNET_MAX_PACKET_SIZE)
FOS: knet_send(knet_h1, send_buff, KNET_MAX_PACKET_SIZE + 1, channel)
Test knet_send with invalid channel (-1)
FOS: knet_send(knet_h1, send_buff, KNET_MAX_PACKET_SIZE, channel)
Test knet_send with invalid channel (KNET_DATAFD_MAX)
FOS: knet_send(knet_h1, send_buff, KNET_MAX_PACKET_SIZE, channel)
Test knet_send with unconfigured channel
FOS: knet_send(knet_h1, send_buff, KNET_MAX_PACKET_SIZE, channel)
Test knet_send with valid data
FOE: knet_handle_enable_access_lists(knet_h1, 1)
[knet]: [debug] handle: Links access lists are enabled
FOE: knet_handle_enable_sock_notify(knet_h1, &private_data, sock_notify)
[knet]: [debug] handle: sock_notify_fn enabled
FOE: knet_handle_add_datafd(knet_h1, &datafd, &channel)
FOE: knet_host_add(knet_h1, 1)
Using port 1025
FOE: knet_link_set_enable(knet_h1, 1, 0, 1)
[knet]: [debug] transport: FREEBIND enabled on socket: 18
[knet]: [debug] transport: PMTUDISC enabled on socket: 18
[knet]: [debug] udp: IP_RECVERR enabled on socket: 18
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 18
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 18
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_handle_setfwd(knet_h1, 1)
[knet]: [debug] handle: Data forwarding is enabled
FOE: wait_for_host(knet_h1, 1, 10, logfds[0], stdout)
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [debug] rx: host: 1 link: 0 received pong: 1
[knet]: [debug] rx: host: 1 link: 0 received pong: 2
[knet]: [debug] rx: host: 1 link: 0 received pong: 3
[knet]: [debug] rx: host: 1 link: 0 received pong: 4
[knet]: [debug] rx: host: 1 link: 0 received pong: 5
[knet]: [info] rx: host: 1 link: 0 is up
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [debug] host: host_status_change_notify_fn disabled
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] pmtud: Starting PMTUD for host: 1 link: 0
[knet]: [info] pmtud: PMTUD link change for host: 1 link: 0 from 522 to 65481
[knet]: [debug] pmtud: PMTUD completed for host: 1 link: 0 current link mtu: 65481
[knet]: [info] pmtud: Global data MTU changed to: 65481
FOE: knet_handle_setfwd(knet_h1, 0)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
FOE: wait_for_packet(knet_h1, 10, datafd, logfds[0], stdout)
FOE: knet_link_get_status(knet_h1, 1, 0, &link_status, sizeof(link_status))
FOE: knet_handle_setfwd(knet_h1, 1)
[knet]: [debug] handle: Data forwarding is enabled
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [debug] link: host: 1 link: 0 is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] dstcache: Unable to find host: 1
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
Testing with SCTP
Test knet_send incorrect knet_h
knet_handle_new at 0x3f976a2010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
FOE: knet_handle_enable_access_lists(knet_h1, 1)
[knet]: [debug] handle: Links access lists are enabled
Test knet_send with no send_buff
FOS: knet_send(knet_h1, NULL, KNET_MAX_PACKET_SIZE, channel)
Test knet_send with invalid send_buff len (0)
FOS: knet_send(knet_h1, send_buff, 0, channel)
Test knet_send with invalid send_buff len (> KNET_MAX_PACKET_SIZE)
FOS: knet_send(knet_h1, send_buff, KNET_MAX_PACKET_SIZE + 1, channel)
Test knet_send with invalid channel (-1)
FOS: knet_send(knet_h1, send_buff, KNET_MAX_PACKET_SIZE, channel)
Test knet_send with invalid channel (KNET_DATAFD_MAX)
FOS: knet_send(knet_h1, send_buff, KNET_MAX_PACKET_SIZE, channel)
Test knet_send with unconfigured channel
FOS: knet_send(knet_h1, send_buff, KNET_MAX_PACKET_SIZE, channel)
Test knet_send with valid data
FOE: knet_handle_enable_access_lists(knet_h1, 1)
[knet]: [debug] handle: Links access lists are enabled
FOE: knet_handle_enable_sock_notify(knet_h1, &private_data, sock_notify)
[knet]: [debug] handle: sock_notify_fn enabled
FOE: knet_handle_add_datafd(knet_h1, &datafd, &channel)
FOE: knet_host_add(knet_h1, 1)
Using port 1025
FOE: knet_link_set_enable(knet_h1, 1, 0, 1)
[knet]: [debug] transport: FREEBIND enabled on socket: 18
[knet]: [debug] transport: PMTUDISC enabled on socket: 18
[knet]: [debug] sctp: Listening on fd 18 for 127.0.0.1:1025
[knet]: [debug] transport: FREEBIND enabled on socket: 21
[knet]: [debug] transport: PMTUDISC enabled on socket: 21
[knet]: [debug] sctp: SCTP socket 21 received error: Operation now in progress
[knet]: [debug] link: host: 1 link: 0 is configured
[knet]: [debug] sctp: [event] sctp assoc change socket 21: comm_up
[knet]: [debug] rx: Transport is processing sock OOB data, continue
[knet]: [debug] sctp: Notifying connect thread that sockfd 21 received a link down event
FOE: knet_handle_setfwd(knet_h1, 1)
[knet]: [debug] sctp: Received notification from rx_error for connected socket
[knet]: [debug] sctp: Processing connected error on socket: 21
[knet]: [debug] transport: FREEBIND enabled on socket: 21
[knet]: [debug] transport: PMTUDISC enabled on socket: 21
[knet]: [debug] sctp: SCTP socket 21 received error: Operation now in progress
[knet]: [debug] sctp: SCTP socket 21 received error: Transport endpoint is already connected
[knet]: [debug] sctp: SCTP handler fd 21 now connected to 127.0.0.1 port 1025
[knet]: [debug] sctp: [event] sctp assoc change socket 21: comm_up
[knet]: [debug] rx: Transport is processing sock OOB data, continue
[knet]: [debug] sctp: Incoming: received connection from: 127.0.0.1 port: 46019
[knet]: [debug] sctp: Incoming: accepted new fd 22 for 127.0.0.1/46019 (listen fd: 18). index: 0
[knet]: [debug] sctp: Incoming: received connection from: 127.0.0.1 port: 55930
[knet]: [debug] sctp: Incoming: accepted new fd 23 for 127.0.0.1/55930 (listen fd: 18). index: 1
[knet]: [debug] sctp: [event] sctp assoc change socket 22: comm_up
[knet]: [debug] rx: Transport is processing sock OOB data, continue
[knet]: [debug] sctp: [event] sctp shutdown event socket 22
[knet]: [debug] rx: Transport is processing sock OOB data, continue
[knet]: [debug] sctp: [event] sctp assoc change socket 22: shutdown comp
[knet]: [debug] sctp: Notifying listen thread that sockfd 22 received an error
[knet]: [debug] handle: Data forwarding is enabled
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 1 has no active links
FOE: wait_for_host(knet_h1, 1, 10, logfds[0], stdout)
[knet]: [debug] sctp: Received notification from rx_error for listener/accepted socket
[knet]: [debug] sctp: Processing listen error on socket: 22
[knet]: [debug] sctp: Closing accepted socket 22
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [debug] rx: Transport has completed processing sock OOB data, stop
[knet]: [debug] sctp: [event] sctp assoc change socket 23: comm_up
[knet]: [debug] rx: Transport is processing sock OOB data, continue
[knet]: [debug] rx: host: 1 link: 0 received pong: 1
[knet]: [debug] rx: host: 1 link: 0 received pong: 2
[knet]: [debug] rx: host: 1 link: 0 received pong: 3
[knet]: [debug] rx: host: 1 link: 0 received pong: 4
[knet]: [debug] rx: host: 1 link: 0 received pong: 5
[knet]: [info] rx: host: 1 link: 0 is up
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [debug] host: host_status_change_notify_fn disabled
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] pmtud: Starting PMTUD for host: 1 link: 0
[knet]: [info] pmtud: PMTUD link change for host: 1 link: 0 from 502 to 65461
[knet]: [debug] pmtud: PMTUD completed for host: 1 link: 0 current link mtu: 65461
[knet]: [info] pmtud: Global data MTU changed to: 65461
FOE: knet_handle_setfwd(knet_h1, 0)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
FOE: wait_for_packet(knet_h1, 10, datafd, logfds[0], stdout)
FOE: knet_link_get_status(knet_h1, 1, 0, &link_status, sizeof(link_status))
FOE: knet_handle_setfwd(knet_h1, 1)
[knet]: [debug] handle: Data forwarding is enabled
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [debug] link: host: 1 link: 0 is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] dstcache: Unable to find host: 1
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: started req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

</details>

<a id="on-72"></a>

## 72. api_knet_strtoaddr_test · PASS

Parse a network address from text.

```sh
/usr/lib64/kronosnet/tests/api_knet_strtoaddr_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Checking knet_strtoaddr with invalid host
Checking knet_strtoaddr with invalid port
Checking knet_strtoaddr with invalid addr
Checking knet_strtoaddr with invalid size
Checking knet_strtoaddr with valid data (192.168.0.1:50000)
Checking knet_strtoaddr with valid data ([fd00::1]:50000)
```

</details>

<a id="on-73"></a>

## 73. fun_acl_check_test · PASS

Check access rule enforcement.

```sh
/usr/lib64/kronosnet/tests/fun_acl_check_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Testing with UDP
FOE: pipe(reply_pipe)
knet_h[1] at 0x3fba989010
knet_h[2] at 0x3fb63de010
FOE: knet_host_add(knet_h[2], 1)
FOE: knet_host_add(knet_h[1], 2)
FOE: knet_handle_enable_filter(knet_h[2], NULL, dhost_filter)
FOE: dyn_knet_link_set_config(knet_h[1], 2, 0, transport, 0, AF_INET, 1, &lo0, NULL)
Using port 1025
FOE: dyn_knet_link_set_config(knet_h[2], 1, 0, transport, 0, AF_INET, 0, &lo1, &lo0)
Using port 1026
FOE: knet_handle_enable_sock_notify(knet_h[1], 0, &notify_fn)
FOE: knet_handle_enable_sock_notify(knet_h[2], 0, &notify_fn)
FOE: knet_handle_add_datafd(knet_h[1], &datafd, &channel)
FOE: knet_handle_add_datafd(knet_h[2], &datafd, &channel)
FOE: knet_link_set_enable(knet_h[1], 2, 0, 1)
FOE: knet_link_set_enable(knet_h[2], 1, 0, 1)
FOE: knet_handle_setfwd(knet_h[1], 1)
FOE: knet_handle_setfwd(knet_h[2], 1)
FOE: pthread_create(&recv_thread, NULL, recv_messages, (void *)knet_h[1])
FOE: wait_for_nodes_state(knet_h[1], TESTNODES, 1, seconds, logfds[0], stdout)
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knetarget already reached
t]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
[knet]: [debug] handle: dst_host_filter_fn enabled
[knet]: [debug] transport: FREEBIND enabled on socket: 29
[knet]: [debug] transport: PMTUDISC enabled on socket: 29
[knet]: [debug] udp: IP_RECVERR enabled on socket: 29
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 29
[knet]: [debug] link: host: 2 link: 0 is configured
[knet]: [debug] transport: FREEBIND enabled on socket: 30
[knet]: [debug] transport: PMTUDISC enabled on socket: 30
[knet]: [debug] udp: IP_RECVERR enabled on socket: 30
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 30
[knet]: [ERROR] udp: Unable to bind listener socket: Address already in use
[knet]: [debug] transport: FREEBIND enabled on socket: 30
[knet]: [debug] transport: PMTUDISC enabled on socket: 30
[knet]: [debug] udp: IP_RECVERR enabled on socket: 30
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 30
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 30
[knet]: [debug] link: host: 1 link: 0 is configured
[knet]: [debug] handle: sock_notify_fn enabled
[knet]: [debug] handle: sock_notify_fn enabled
[knet]: [info] host: host: 2 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 2 has no active links
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [debug] handle: Data forwarding is enabled
[knet]: [debug] handle: Data forwarding is enabled
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [debug] rx: host: 2 link: 0 appears to have changed ip address
[knet]: [info] rx: host: 2 link: 0 new connection established from: 127.0.0.1:1026
[knet]: [debug] rx: host: 1 link: 0 received pong: 1
[knet]: [debug] rx: host: 2 link: 0 received pong: 1
[knet]: [debug] rx: host: 1 link: 0 received pong: 2
[knet]: [debug] rx: host: 2 link: 0 received pong: 2
[knet]: [debug] rx: host: 1 link: 0 received pong: 3
[knet]: [debug] rx: host: 2 link: 0 received pong: 3
[knet]: [debug] rx: host: 1 link: 0 received pong: 4
[knet]: [debug] rx: host: 2 link: 0 received pong: 4
[knet]: [debug] rx: host: 1 link: 0 received pong: 5
[knet]: [debug] rx: host: 2 link: 0 received pong: 5
[knet]: [info] rx: host: 1 link: 0 is up
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [info] rx: host: 2 link: 0 is up
[knet]: [info] link: Resetting MTU for link 0 because host 2 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [info] host: host: 2 (passive) best link: 0 (pri: 0)
[knet]: [debug] host: host_status_change_notify_fn disabled
FOE: wait_for_nodes_state(knet_h[2], TESTNODES, 1, seconds, logfds[0], stdout)
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [debug] host: host_status_change_notify_fn disabled
Testing No ACL - this should get through
FOE: knet_send_str(knet_h[2], "1No ACL - this should get through")
FOE: wait_for_reply(seconds)
recv: (34) 1No ACL - this should get through
FOE: knet_link_add_acl(knet_h[1], 2, 0, &ss1, NULL, CHECK_TYPE_ADDRESS, CHECK_REJECT)
FOE: knet_link_add_acl(knet_h[1], 2, 0, &ss1, NULL, CHECK_TYPE_ADDRESS, CHECK_ACCEPT)
FOE: knet_handle_enable_access_lists(knet_h[1], 1)
Testing Address blocked - this should NOT get through
FOE: knet_send_str(knet_h[2], "0Address blocked - this should NOT get through")
FOE: wait_for_nodes_state(knet_h[1], TESTNODES, 0, seconds, logfds[0], stdout)
[knet]: [debug] handle: Links access lists are enabled
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [WARNING] rx: Packet rejected from 127.0.0.1:1026
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] pmtud: Starting PMTUD for host: 1 link: 0
[knet]: [WARNING] rx: Packet rejected from 127.0.0.1:1026
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] pmtud: Starting target already reached
PMTUD for host: 2 link: 0
[knet]: [WARNING] rx: Packet rejected from 127.0.0.1:1026
[knet]: [WARNING] rx: Packet rejected from 127.0.0.1:1026
[knet]: [WARNING] rx: Packet rejected from 127.0.0.1:1026
[knet]: [WARNING] rx: Packet rejected from 127.0.0.1:1026
[knet]: [WARNING] rx: Packet rejected from 127.0.0.1:1026
[knet]: [WARNING] rx: Packet rejected from 127.0.0.1:1026
[knet]: [WARNING] rx: Packet rejected from 127.0.0.1:1026
[knet]: [info] link: host: 2 link: 0 is down
[knet]: [debug] pmtud: PMTUD for host: 2 link: 0 has been rescheduled
[knet]: [info] host: host: 2 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 2 has no active links
[knet]: [debug] host: host_status_change_notify_fn disabled
FOE: wait_for_nodes_state(knet_h[2], TESTNODES, 0, seconds, logfds[0], stdout)
[knet]: [debug] pmtud: PMTUD for host: 1 link: 0 has been rescheduled
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [debug] pmtud: Starting PMTUD for host: 1 link: 0
[knet]: [WARNING] rx: Packet rejected from 127.0.0.1:1026
[knet]: [info] link: host: 1 link: 0 is down
[knet]: [debug] pmtud: PMTUD for host: 1 link: 0 has been rescheduled
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [debug] host: host_status_change_notify_fn disabled
FOE: knet_link_rm_acl(knet_h[1], 2, 0, &ss1, NULL, CHECK_TYPE_ADDRESS, CHECK_REJECT)
FOE: wait_for_nodes_state(knet_h[1], TESTNODES, 1, seconds, logfds[0], stdout)
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [debug] rx: host: 1 link: 0 received pong: 1
[knet]: [debug] rx: host: 2 link: 0 received pong: 1
[knet]: [debug] rx: host: 1 link: 0 received pong: 2
[knet]: [debug] rx: host: 2 link: 0 received pong: 2
[knet]: [debug] rx: host: 1 link: 0 received pong: 3
[knet]: [debug] rx: host: 2 link: 0 received pong: 3
[knet]: [debug] rx: host: 1 link: 0 received pong: 4
[knet]: [debug] rx: host: 2 link: 0 received pong: 4
[knet]: [debug] rx: host: 1 link: 0 received pong: 5
[knet]: [debug] rx: host: 2 link: 0 received pong: 5
[knet]: [info] rx: host: 1 link: 0 is up
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] pmtud: Starting PMTUD for host: 1 link: 0
[knet]: [info] pmtud: PMTUD link change for host: 1 link: 0 from 522 to 65481
[knet]: [debug] pmtud: PMTUD completed for host: 1 link: 0 current link mtu: 65481
[knet]: [info] pmtud: Global data MTU changed to: 65481
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [info] rx: host: 2 link: 0 is up
[knet]: [info] link: Resetting MTU for link 0 because host 2 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] pmtud: Starting PMTUD for host: 2 link: 0
[knet]: [info] pmtud: PMTUD link change for host: 2 link: 0 from 482 to 65481
[knet]: [debug] pmtud: PMTUD completed for host: 2 link: 0 current link mtu: 65481
[knet]: [info] pmtud: Global data MTU changed to: 65481
[knet]: [info] host: host: 2 (passive) best link: 0 (pri: 0)
[knet]: [debug] host: host_status_change_notify_fn disabled
FOE: wait_for_nodes_state(knet_h[2], TESTNODES, 1, seconds, logfds[0], stdout)
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [debug] host: host_status_change_notify_fn disabled
Testing Address unblocked - this should get through
FOE: knet_send_str(knet_h[2], "1Address unblocked - this should get through")
FOE: wait_for_reply(seconds)
recv: (45) 1Address unblocked - this should get through
FOE: knet_link_insert_acl(knet_h[1], 2, 0, 0, &ss1, &ss2, CHECK_TYPE_MASK, CHECK_REJECT)
Testing Netmask blocked - this should NOT get through
FOE: knet_send_str(knet_h[2], "0Netmask blocked - this should NOT get through")
FOE: wait_for_nodes_state(knet_h[1], TESTNODES, 0, seconds, logfds[0], stdout)
[knet]: [WARNINGtarget already reached
] rx: Packet rejected from 127.0.0.1:1026
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [WARNING] rx: Packet rejected from 127.0.0.1:1026
[knet]: [WARNING] rx: Packet rejected from 127.0.0.1:1026
[knet]: [WARNING] rx: Packet rejected from 127.0.0.1:1026
[knet]: [WARNING] rx: Packet rejected from 127.0.0.1:1026
[knet]: [WARNING] rx: Packet rejected from 127.0.0.1:1026
[knet]: [WARNING] rx: Packet rejected from 127.0.0.1:1026
[knet]: [info] link: host: 2 link: 0 is down
[knet]: [info] host: host: 2 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 2 has no active links
[knet]: [debug] host: host_status_change_notify_fn disabled
FOE: wait_for_nodes_state(knet_h[2], TESTNODES, 0, seconds, logfds[0], stdout)
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [info] link: host: 1 link: 0 is down
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [debug] host: host_status_change_notify_fn disabled
FOE: knet_link_rm_acl(knet_h[1], 2, 0, &ss1, &ss2, CHECK_TYPE_MASK, CHECK_REJECT)
FOE: wait_for_nodes_state(knet_h[1], TESTNODES, 1, seconds, logfds[0], stdout)
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [debug] rx: host: 1 link: 0 received pong: 1
[knet]: [debug] rx: host: 2 link: 0 received pong: 1
[knet]: [debug] rx: host: 1 link: 0 received pong: 2
[knet]: [debug] rx: host: 2 link: 0 received pong: 2
[knet]: [debug] rx: host: 1 link: 0 received pong: 3
[knet]: [debug] rx: host: 2 link: 0 received pong: 3
[knet]: [debug] rx: host: 1 link: 0 received pong: 4
[knet]: [debug] rx: host: 2 link: 0 received pong: 4
[knet]: [debug] rx: host: 1 link: 0 received pong: 5
[knet]: [debug] rx: host: 2 link: 0 received pong: 5
[knet]: [info] rx: host: 1 link: 0 is up
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] pmtud: Starting PMTUD for host: 1 link: 0
[knet]: [debug] pmtud: PMTUD completed for host: 1 link: 0 current link mtu: 65481
[knet]: [info] pmtud: Global data MTU changed to: 65481
[knet]: [info] rx: host: 2 link: 0 is up
[knet]: [info] link: Resetting MTU for link 0 because host 2 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [info] host: host: 2 (passive) best link: 0 (pri: 0)
[knet]: [debug] host: host_status_change_notify_fn disabled
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] pmtud: Starting PMTUD for host: 2 link: 0
FOE: wait_for_nodes_state(knet_h[2], TESTNODES, 1, seconds, logfds[0], stdout)
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [debug] pmtud: PMTUD completed for host: 2 link: 0 current link mtu: 65481
[knet]: [info] pmtud: Global data MTU changed to: 65481
[knet]: [debug] host: host_status_change_notify_fn disabled
Testing Netmask unblocked - this should get through
FOE: knet_send_str(knet_h[2], "1Netmask unblocked - this should get through")
FOE: wait_for_reply(seconds)
recv: (45) 1Netmask unblocked - this should get through
FOE: knet_link_insert_acl(knet_h[1], 2, 0, 0, &ss1, &ss2, CHECK_TYPE_RANGE, CHECK_REJECT)
Testing Range blocked - this should NOT get through
FOE: knet_send_str(knet_h[2], "0Range blocked - this should NOT get through")
FOE: wait_for_nodes_state(knet_h[1], TESTNODES, 0, seconds, logfds[0], stdout)
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [WARNING] rx: Packet rejected from 127.0.0.1:1026
[knet]: [WARNING] rx: Packet rejected from 127.0.0.1:1026
[knet]: [WARNING] rx: Packet rejected from 127.0.0.1:1026
[knet]: [WARNING] rx: Packet rejected from 127.0.0.1:1026
[knet]: [WARNING] rx: Packet rejected from 127.0.0.1:1026
[knet]: [WARNING] rx: Packet rejected from 127.0.0.1:1026
[knet]: [WARNING] rx: Packet rejected from 127.0.0.1:1026
[knet]: [info] link: htarget already reached
target already reached
target already reached
ost: 2 link: 0 is down
[knet]: [info] host: host: 2 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 2 has no active links
[knet]: [debug] host: host_status_change_notify_fn disabled
FOE: wait_for_nodes_state(knet_h[2], TESTNODES, 0, seconds, logfds[0], stdout)
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [info] link: host: 1 link: 0 is down
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [debug] host: host_status_change_notify_fn disabled
FOE: knet_link_rm_acl(knet_h[1], 2, 0, &ss1, &ss2, CHECK_TYPE_RANGE, CHECK_REJECT)
FOE: wait_for_nodes_state(knet_h[1], TESTNODES, 1, seconds, logfds[0], stdout)
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [debug] rx: host: 1 link: 0 received pong: 1
[knet]: [debug] rx: host: 2 link: 0 received pong: 1
[knet]: [debug] rx: host: 1 link: 0 received pong: 2
[knet]: [debug] rx: host: 2 link: 0 received pong: 2
[knet]: [debug] rx: host: 1 link: 0 received pong: 3
[knet]: [debug] rx: host: 2 link: 0 received pong: 3
[knet]: [debug] rx: host: 1 link: 0 received pong: 4
[knet]: [debug] rx: host: 2 link: 0 received pong: 4
[knet]: [debug] rx: host: 1 link: 0 received pong: 5
[knet]: [debug] rx: host: 2 link: 0 received pong: 5
[knet]: [info] rx: host: 1 link: 0 is up
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] pmtud: Starting PMTUD for host: 1 link: 0
[knet]: [debug] pmtud: PMTUD completed for host: 1 link: 0 current link mtu: 65481
[knet]: [info] pmtud: Global data MTU changed to: 65481
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [info] rx: host: 2 link: 0 is up
[knet]: [info] link: Resetting MTU for link 0 because host 2 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [info] host: host: 2 (passive) best link: 0 (pri: 0)
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] pmtud: Starting PMTUD for host: 2 link: 0
[knet]: [debug] pmtud: PMTUD for host: 2 link: 0 has been rescheduled
[knet]: [debug] host: host_status_change_notify_fn disabled
FOE: wait_for_nodes_state(knet_h[2], TESTNODES, 1, seconds, logfds[0], stdout)
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [debug] host: host_status_change_notify_fn disabled
Testing Range unblocked - this should get through
FOE: knet_send_str(knet_h[2], "1Range unblocked - this should get through")
FOE: wait_for_reply(seconds)
recv: (43) 1Range unblocked - this should get through
FOE: knet_handle_enable_access_lists(knet_h[1], 0)
FOE: wait_for_nodes_state(knet_h[1], TESTNODES, 1, seconds, logfds[0], stdout)
[knet]: [debug] handle: Links access lists are disabled
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [debug] host: host_status_change_notify_fn disabled
FOE: wait_for_nodes_state(knet_h[2], TESTNODES, 1, seconds, logfds[0], stdout)
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [debug] host: host_status_change_notify_fn disabled
FOE: knet_send_str(knet_h[2], "QUIT")
recv: (5) QUIT
-- recv thread finished: 5 0 Success
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] pmtud: Starting PMTUD for host: 2 link: 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] pmtud: PMTUD completed for host: 2 link: 0 current link mtu: 65481
[knet]: [info] pmtud: Global data MTU changed to: 65481
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [info] link: Resetting MTU for link 0 because host 2 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [debug] link: host: 2 link: 0 is disabled
[knet]: [debug] link: host: 2 link: 0 config has been wiped
[knet]: [debug] dstcache: Unable to find host: 2
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] udp: Received ICMP error from 127.0.0.1: Connection refused 127.0.0.1
[knet]: [debug] udp: Setting down host 1 link 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [info] link: host: 1 link: 0 is down
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] link: host: 1 link: 0 is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] dstcache: Unable to find host: 1
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

</details>

<a id="on-74"></a>

## 74. fun_config_crypto_test · PASS

Check cryptographic configuration.

```sh
/usr/lib64/kronosnet/tests/fun_config_crypto_test
```

<details>
<summary>Command output · exit 0</summary>

```text
knet_h[1] at 0x3f9b3f3010
knet_h[2] at 0x3f96e48010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
FOE: knet_handle_crypto_set_config(knet_h[i], &knet_handle_crypto_cfg, 1)
[knet]: [info] common: crypto_nss.so has been loaded from /usr/lib64/kronosnet/crypto_nss.so
[knet]: [debug] crypto: Initializing crypto module [nss/aes128/sha256]
[knet]: [debug] nsscrypto: Initializing nss crypto module [aes128/sha256]
[knet]: [debug] crypto: Testing if model crypt and decrypt works
FOE: knet_handle_crypto_use_config(knet_h[i], 1)
[knet]: [debug] crypto: PMTUd has been reset to default
[knet]: [debug] crypto: Notifying PMTUd to rerun
FOE: knet_handle_crypto_rx_clear_traffic(knet_h[i], KNET_CRYPTO_RX_DISALLOW_CLEAR_TRAFFIC)
[knet]: [debug] crypto: Only crypto traffic allowed for RX
FOE: knet_handle_crypto_set_config(knet_h[i], &knet_handle_crypto_cfg, 1)
[knet]: [debug] crypto: Initializing crypto module [nss/aes128/sha256]
[knet]: [debug] nsscrypto: Itarget already reached
target already reached
target already reached
target already reached
nitializing nss crypto module [aes128/sha256]
[knet]: [debug] crypto: Testing if model crypt and decrypt works
FOE: knet_handle_crypto_use_config(knet_h[i], 1)
[knet]: [debug] crypto: PMTUd has been reset to default
[knet]: [debug] crypto: Notifying PMTUd to rerun
FOE: knet_handle_crypto_rx_clear_traffic(knet_h[i], KNET_CRYPTO_RX_DISALLOW_CLEAR_TRAFFIC)
[knet]: [debug] crypto: Only crypto traffic allowed for RX
host 1 adding host: 2
Using port 3461
Using port 3462
joining node 1 with node 2 via link 0 src offset: 1 dst offset: 2
host 2 adding host: 1
Using port 3462
Using port 3461
joining node 2 with node 1 via link 0 src offset: 2 dst offset: 1
[knet]: [debug] transport: FREEBIND enabled on socket: 27
[knet]: [debug] transport: PMTUDISC enabled on socket: 27
[knet]: [debug] udp: IP_RECVERR enabled on socket: 27
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 27
[knet]: [debug] link: Configuring default access lists for host: 2 link: 0 socket: 27
[knet]: [debug] link: host: 2 link: 0 is configured
[knet]: [info] host: host: 2 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 2 has no active links
[knet]: [debug] transport: FREEBIND enabled on socket: 28
[knet]: [debug] transport: PMTUDISC enabled on socket: 28
[knet]: [debug] udp: IP_RECVERR enabled on socket: 28
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 28
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 28
[knet]: [debug] link: host: 1 link: 0 is configured
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] rx: host: 2 link: 0 received pong: 1
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] rx: host: 1 link: 0 received pong: 1
[knet]: [debug] rx: host: 2 link: 0 received pong: 2
[knet]: [debug] rx: host: 1 link: 0 received pong: 2
[knet]: [debug] rx: host: 2 link: 0 received pong: 3
[knet]: [debug] rx: host: 1 link: 0 received pong: 3
[knet]: [debug] rx: host: 2 link: 0 received pong: 4
[knet]: [debug] rx: host: 1 link: 0 received pong: 4
[knet]: [debug] rx: host: 2 link: 0 received pong: 5
[knet]: [debug] rx: host: 1 link: 0 received pong: 5
[knet]: [info] rx: host: 2 link: 0 is up
[knet]: [info] link: Resetting MTU for link 0 because host 2 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [info] host: host: 2 (passive) best link: 0 (pri: 0)
[knet]: [debug] host: host_status_change_notify_fn disabled
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [info] rx: host: 1 link: 0 is up
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [debug] host: host_status_change_notify_fn disabled
[knet]: [debug] crypto: Initializing crypto module [nss/aes256/sha512]
[knet]: [debug] nsscrypto: Initializing nss crypto module [aes256/sha512]
[knet]: [debug] crypto: Testing if model crypt and decrypt works
[knet]: [debug] crypto: Initializing crypto module [nss/aes256/sha512]
[knet]: [debug] nsscrypto: Initializing nss crypto module [aes256/sha512]
[knet]: [debug] crypto: Testing if model crypt and decrypt works
Testing crypto config switch from 1 to 2
[knet]: [debug] crypto: PMTUd has been reset to default
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [debug] host: host_status_change_notify_fn disabled
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [debug] host: host_status_change_notify_fn disabled
[knet]: [debug] crypto: PMTUd has been reset to default
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [debug] host: host_status_change_notify_fn disabled
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [debug] host: host_status_change_notify_fn disabled
Testtarget already reached
target already reached
target already reached
target already reached
target already reached
target already reached
ing crypto config switch from 2 to 1
FOE: knet_handle_crypto_use_config(knet_h[i], 1)
[knet]: [debug] crypto: PMTUd has been reset to default
FOE: knet_handle_crypto_use_config(knet_h[i], 1)
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [debug] host: host_status_change_notify_fn disabled
[knet]: [debug] crypto: PMTUd has been reset to default
Testing disable crypto config and allow clear traffic
FOE: knet_handle_crypto_set_config(knet_h[i], &knet_handle_crypto_cfg, 2)
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [debug] host: host_status_change_notify_fn disabled
[knet]: [debug] crypto: crypto config 2 is not enabled
FOE: knet_handle_crypto_rx_clear_traffic(knet_h[i], KNET_CRYPTO_RX_ALLOW_CLEAR_TRAFFIC)
[knet]: [debug] crypto: Both crypto and clear traffic allowed for RX
FOE: knet_handle_crypto_set_config(knet_h[i], &knet_handle_crypto_cfg, 2)
[knet]: [debug] crypto: crypto config 2 is not enabled
FOE: knet_handle_crypto_rx_clear_traffic(knet_h[i], KNET_CRYPTO_RX_ALLOW_CLEAR_TRAFFIC)
[knet]: [debug] crypto: Both crypto and clear traffic allowed for RX
FOE: knet_handle_crypto_use_config(knet_h[i], 0)
[knet]: [debug] crypto: PMTUd has been reset to default
FOE: knet_handle_crypto_use_config(knet_h[i], 0)
[knet]: [debug] crypto: PMTUd has been reset to default
FOE: knet_handle_crypto_set_config(knet_h[i], &knet_handle_crypto_cfg, 1)
[knet]: [debug] crypto: crypto config 1 is not enabled
FOE: knet_handle_crypto_set_config(knet_h[i], &knet_handle_crypto_cfg, 1)
[knet]: [debug] crypto: crypto config 1 is not enabled
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] pmtud: Starting PMTUD for host: 2 link: 0
[knet]: [info] pmtud: PMTUD link change for host: 2 link: 0 from 469 to 65481
[knet]: [debug] pmtud: PMTUD completed for host: 2 link: 0 current link mtu: 65481
[knet]: [info] pmtud: Global data MTU changed to: 65481
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] pmtud: Starting PMTUD for host: 1 link: 0
[knet]: [info] pmtud: PMTUD link change for host: 1 link: 0 from 469 to 65481
[knet]: [debug] pmtud: PMTUD completed for host: 1 link: 0 current link mtu: 65481
[knet]: [info] pmtud: Global data MTU changed to: 65481
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [debug] host: host_status_change_notify_fn disabled
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [debug] host: host_status_change_notify_fn disabled
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [debug] host: host_status_change_notify_fn disabled
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [debug] host: host_status_change_notify_fn disabled
knet_h[1] at 0x3f9b3f3010
knet_h[2] at 0x3f9714b010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
FOE: knet_handle_crypto_set_config(knet_h[i], &knet_handle_crypto_cfg, 1)
[knet]: [info] common: crypto_openssl.so has been loaded from /usr/lib64/kronosnet/crypto_openssl.so
[knet]: [debug] crypto: Initializing crypto module [openssl/aes128/sha256]
[knet]: [debug] opensslcrypto: Initializing openssl crypto module [aes128/sha256]
[knet]: [debug] crypto: Testing if model crypt and decrypt works
FOE: knet_handle_crypto_use_config(knet_h[i], 1)
[knet]: [debug] crypto: PMTUd has been reset to default
[knet]: [debug] crypto: Notifying PMTUd to rerun
FOE: knet_handle_crypto_rx_clear_traffic(knet_h[i], KNET_CRYPTO_RX_DISALLOW_CLEAR_TRAFFIC)
[knet]: [debug] crypto: Only crypto traffic allowed for RX
FOE: knet_handle_crypto_set_config(knet_h[i], &knet_handle_crypto_cfg, 1)
[knet]: [debug] crypto: Initializing crypto module [openssl/aes128/sha256]
[knet]: [debug] opensslcrypto: Initializing openssl crypto module [aes128/sha256]
[knet]: [debug] crypto: Testing if model crypt and decrypt works
FOE: knet_handle_crypto_use_config(knet_h[i], 1)
[knet]: [debug] crypto: PMTUd has been reset to default
[knet]: [debug] crypto: Notifying PMTUd to rerun
FOE: knet_handle_crypto_rx_clear_traffic(knet_h[i], KNET_CRYPTO_RX_DISALLOW_CLEAR_TRAFFIC)
[knet]: [debug] crypto: Only crypto traffic allowed for RX
host 1 adding host: 2
Using port 3461
Using port 3462
joining node 1 with node 2 via link 0 src offset: 1 dst offset: 2
host 2 adding host: 1
Using port 3462
Using port 3461
joining node 2 with node 1 via link 0 src offset: 2 dst offset: 1
[knet]: [debug] transport: FREEBIND enabled on socket: 27
[knet]: [debug] transport: PMTUDISC enabled on socket: 27
[knet]: [debug] udp: IP_RECVERR enabled on socket: 27
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 27
[knet]: [debug] link: Configuring default access lists for host: 2 link: 0 socket: 27
[knet]: [debug] link: host: 2 link: 0 is configured
[knet]: [info] host: host: 2 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 2 has no active links
[knet]: [debug] transport: FREEBIND enabled on socket: 28
[knet]: [debug] transport: PMTUDISC enabled on socket: 28
[knet]: [debug] udp: IP_RECVERR enabled on socket: 28
[knet]: [debug] udp: IP_PKTINFOtarget already reached
target already reached
target already reached
target already reached
target already reached
target already reached
 enabled on socket: 28
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 28
[knet]: [debug] link: host: 1 link: 0 is configured
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] rx: host: 2 link: 0 received pong: 1
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] rx: host: 1 link: 0 received pong: 1
[knet]: [debug] rx: host: 2 link: 0 received pong: 2
[knet]: [debug] rx: host: 1 link: 0 received pong: 2
[knet]: [debug] rx: host: 2 link: 0 received pong: 3
[knet]: [debug] rx: host: 1 link: 0 received pong: 3
[knet]: [debug] rx: host: 2 link: 0 received pong: 4
[knet]: [debug] rx: host: 1 link: 0 received pong: 4
[knet]: [debug] rx: host: 2 link: 0 received pong: 5
[knet]: [debug] rx: host: 1 link: 0 received pong: 5
[knet]: [info] rx: host: 2 link: 0 is up
[knet]: [info] link: Resetting MTU for link 0 because host 2 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [info] host: host: 2 (passive) best link: 0 (pri: 0)
[knet]: [debug] host: host_status_change_notify_fn disabled
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [info] rx: host: 1 link: 0 is up
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [debug] host: host_status_change_notify_fn disabled
[knet]: [debug] crypto: Initializing crypto module [openssl/aes256/sha512]
[knet]: [debug] opensslcrypto: Initializing openssl crypto module [aes256/sha512]
[knet]: [debug] crypto: Testing if model crypt and decrypt works
[knet]: [debug] crypto: Initializing crypto module [openssl/aes256/sha512]
[knet]: [debug] opensslcrypto: Initializing openssl crypto module [aes256/sha512]
[knet]: [debug] crypto: Testing if model crypt and decrypt works
Testing crypto config switch from 1 to 2
[knet]: [debug] crypto: PMTUd has been reset to default
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [debug] host: host_status_change_notify_fn disabled
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [debug] host: host_status_change_notify_fn disabled
[knet]: [debug] crypto: PMTUd has been reset to default
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [debug] host: host_status_change_notify_fn disabled
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [debug] host: host_status_change_notify_fn disabled
Testing crypto config switch from 2 to 1
FOE: knet_handle_crypto_use_config(knet_h[i], 1)
[knet]: [debug] crypto: PMTUd has been reset to default
FOE: knet_handle_crypto_use_config(knet_h[i], 1)
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [debug] host: host_status_change_notify_fn disabled
[knet]: [debug] crypto: PMTUd has been reset to default
Testing disable crypto config and allow clear traffic
FOE: knet_handle_crypto_set_config(knet_h[i], &knet_handle_crypto_cfg, 2)
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [debug] host: host_status_change_notify_fn disabled
[knet]: [debug] crypto: crypto config 2 is not enabled
FOE: knet_handle_crypto_rx_clear_traffic(knet_h[i], KNET_CRYPTO_RX_ALLOW_CLEAR_TRAFFIC)
[knet]: [debug] crypto: Both crypto and clear traffic allowed for RX
FOE: knet_handle_crypto_set_config(knet_h[i], &knet_handle_crypto_cfg, 2)
[knet]: [debug] crypto: crypto config 2 is not enabled
FOE: knet_handle_crypto_rx_clear_traffic(knet_h[i], KNET_CRYPTO_RX_ALLOW_CLEAR_TRAFFIC)
[knet]: [debug] crypto: Both crypto and clear traffic allowed for RX
FOE: knet_handle_crypto_use_config(knet_h[i], 0)
[knet]: [debug] crypto: PMTUd has been reset to default
FOE: knet_handle_crypto_use_config(knet_h[i], 0)
[knet]: [debug] crypto: PMTUd has been restarget already reached
target already reached
target already reached
target already reached
et to default
FOE: knet_handle_crypto_set_config(knet_h[i], &knet_handle_crypto_cfg, 1)
[knet]: [debug] crypto: crypto config 1 is not enabled
FOE: knet_handle_crypto_set_config(knet_h[i], &knet_handle_crypto_cfg, 1)
[knet]: [debug] crypto: crypto config 1 is not enabled
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] pmtud: Starting PMTUD for host: 2 link: 0
[knet]: [info] pmtud: PMTUD link change for host: 2 link: 0 from 469 to 65481
[knet]: [debug] pmtud: PMTUD completed for host: 2 link: 0 current link mtu: 65481
[knet]: [info] pmtud: Global data MTU changed to: 65481
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] pmtud: Starting PMTUD for host: 1 link: 0
[knet]: [info] pmtud: PMTUD link change for host: 1 link: 0 from 469 to 65481
[knet]: [debug] pmtud: PMTUD completed for host: 1 link: 0 current link mtu: 65481
[knet]: [info] pmtud: Global data MTU changed to: 65481
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [debug] host: host_status_change_notify_fn disabled
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [debug] host: host_status_change_notify_fn disabled
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [debug] host: host_status_change_notify_fn disabled
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [debug] host: host_status_change_notify_fn disabled
```

</details>

<a id="on-75"></a>

## 75. fun_pmtud_crypto_test · PASS

Check path MTU discovery with encryption enabled.

```sh
/usr/lib64/kronosnet/tests/fun_pmtud_crypto_test
```

<details>
<summary>Command output · exit 0 · excerpt</summary>

[Full output (.gz)](output/riscv64-on-75.log.gz)

```text
Setting interface MTU to: 576
knet_handle_new at 0x3faecd8010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_send with nss and valid data
FOE: knet_handle_crypto(knet_h[1], &knet_handle_crypto_cfg)
[knet]: [info] common: crypto_nss.so has been loaded from /usr/lib64/kronosnet/crypto_nss.so
[knet]: [debug] crypto: Initializing crypto module [nss/aes128/sha1]
[knet]: [debug] nsscrypto: Initializing nss crypto module [aes128/sha1]
[knet]: [debug] crypto: Testing if model crypt and decrypt works
[knet]: [debug] crypto: Only crypto traffic allowed for RX
[knet]: [debug] crypto: PMTUd has been reset to default
[knet]: [debug] crypto: Notifying PMTUd to rerun
FOE: knet_handle_enable_sock_notify(knet_h[1], &private_data, sock_notify)
[knet]: [debug] handle: sock_notify_fn enabled
FOE: knet_handle_add_datafd(knet_h[1], &datafd, &channel)
FOE: knet_host_add(knet_h[1], 1)
FOE: _knet_link_set_config(knet_h[1], 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 0, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 19
[knet]: [debug] transport: PMTUDISC enabled on socket: 19
[knet]: [debug] udp: IP_RECVERR enabled on socket: 19
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 19
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 19
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_set_pong_count(knet_h[1], 1, 0, 1)
[knet]: [debug] link: host: 1 link: 0 pong count update: 1
FOE: knet_link_set_enable(knet_h[1], 1, 0, 1)
FOE: wait_for_host(knet_h[1], 1, 4, logfds[0], stdout)
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] rx: host: 1 link: 0 received pong: 1

[... output omitted ...]

[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_send with nss and valid data
FOE: knet_handle_crypto(knet_h[1], &knet_handle_crypto_cfg)
[knet]: [debug] crypto: Initializing crypto module [nss/aes256/sha256]
[knet]: [debug] nsscrypto: Initializing nss crypto module [aes256/sha256]
[knet]: [debug] crypto: Testing if model crypt and decrypt works
[knet]: [debug] crypto: Only crypto traffic allowed for RX
[knet]: [debug] crypto: PMTUd has been reset to default
[knet]: [debug] crypto: Notifying PMTUd to rerun
FOE: knet_handle_enable_sock_notify(knet_h[1], &private_data, sock_notify)
[knet]: [debug] handle: sock_notify_fn enabled
FOE: knet_handle_add_datafd(knet_h[1], &datafd, &channel)
FOE: knet_host_add(knet_h[1], 1)
FOE: _knet_link_set_config(knet_h[1], 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 0, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 19
[knet]: [debug] transport: PMTUDISC enabled on socket: 19
[knet]: [debug] udp: IP_RECVERR enabled on socket: 19
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 19
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 19
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_set_pong_count(knet_h[1], 1, 0, 1)
[knet]: [debug] link: host: 1 link: 0 pong count update: 1
FOE: knet_link_set_enable(knet_h[1], 1, 0, 1)
FOE: wait_for_host(knet_h[1], 1, 4, logfds[0], stdout)
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] rx: host: 1 link: 0 received pong: 1
[knet]: [info] rx: host: 1 link: 0 is up
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [debug] host: host_status_change_notify_fn disabled
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] pmtud: Starting PMTUD for host: 1 link: 0
[knet]: [info] pmtud: PMTUD link change for host: 1 link: 0 from 469 to 65429
[knet]: [debug] pmtud: PMTUD completed for host: 1 link: 0 current link mtu: 65429
[knet]: [info] pmtud: Global data MTU changed to: 65429
FOE: knet_handle_pmtud_get(knet_h[1], &data_mtu)
```

</details>

<a id="on-76"></a>

## 76. int_links_acl_ip_test · PASS

Match IP addresses against link access rules.

```sh
/usr/lib64/kronosnet/tests/int_links_acl_ip_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Parsing rule: RA192.168.0.3
Parsing rule: AA192.168.0.1
Parsing rule: RR192.168.0.10-192.168.0.20
Parsing rule: AR192.168.0.0-192.168.0.255
Parsing rule: RM192.168.2.0/255.255.255.0
Parsing rule: AM192.168.2.0/255.255.254.0
Parsing rule: RA3ffe::3
Parsing rule: AA3ffe::1
Parsing rule: RR3ffe::10-3ffe::20
Parsing rule: AR3ffe::0-3ffe::ff
Parsing rule: RM3ffe:1::0/ffff:ffff:ffff:ffff:ffff:ffff:ffff:0
Parsing rule: AM3ffe:1::0/ffff:ffff:ffff:ffff::0
Parsing rule: RA192.168.0.3
Parsing rule: AA192.168.0.1
Parsing rule: RR192.168.0.10-192.168.0.20
Parsing rule: AR192.168.0.0-192.168.0.255
Parsing rule: RM192.168.2.0/255.255.255.0
Parsing rule: AM192.168.2.0/255.255.254.0
Parsing rule: RA3ffe::3
Parsing rule: AA3ffe::1
Parsing rule: RR3ffe::10-3ffe::20
Parsing rule: AR3ffe::0-3ffe::ff
Parsing rule: RM3ffe:1::0/ffff:ffff:ffff:ffff:ffff:ffff:ffff:0
Parsing rule: AM3ffe:1::0/ffff:ffff:ffff:ffff::0
Parsing rule: RA192.168.0.3
Parsing rule: AA192.168.0.1
Parsing rule: RR192.168.0.10-192.168.0.20
Parsing rule: AR192.168.0.0-192.168.0.255
Parsing rule: RM192.168.2.0/255.255.255.0
Parsing rule: AM192.168.2.0/255.255.254.0
Parsing rule: RA3ffe::3
Parsing rule: AA3ffe::1
Parsing rule: RR3ffe::10-3ffe::20
Parsing rule: AR3ffe::0-3ffe::ff
Parsing rule: RM3ffe:1::0/ffff:ffff:ffff:ffff:ffff:ffff:ffff:0
Parsing rule: AM3ffe:1::0/ffff:ffff:ffff:ffff::0
```

</details>

<a id="on-77"></a>

## 77. int_timediff_test · PASS

Calculate elapsed time.

```sh
/usr/lib64/kronosnet/tests/int_timediff_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Checking 10000 == 10000
Checking 4999995000 == 4999995000
```

</details>

<a id="on-78"></a>

## 78. knet_bench_test · PASS

Measure network performance.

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

<details>
<summary>Command output · exit 0</summary>

```text
NODE 1 EXIT 0
[info]: waiting host 2 to be reachable
[knet]: [info] host: host: 2 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 2 has no active links
[knet]: [info] host: host: 2 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 2 has no active links
[info]: waiting host 2 to be reachable
[info]: waiting host 2 to be reachable
[knet]: [info] rx: host: 2 link: 0 is up
[knet]: [info] link: Resetting MTU for link 0 because host 2 joined
[knet]: [info] host: host: 2 (passive) best link: 0 (pri: 0)
[knet]: [info] pmtud: PMTUD link change for host: 2 link: 0 from 522 to 65481
[knet]: [info] pmtud: Global data MTU changed to: 65481
[info]: setting up rx thread
[info]: testing with 128 bytes packet size for 1 seconds.
[info]: shutting down rx thread
[knet]: [info] link: Resetting MTU for link 0 because host 2 joined
NODE 2 EXIT 0
[info]: waiting host 1 to be reachable
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 1 has no active links
[info]: waiting host 1 to be reachable
[info]: waiting host 1 to be reachable
[knet]: [info] rx: host: 1 link: 0 is up
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [info] pmtud: PMTUD link change for host: 1 link: 0 from 522 to 65481
[knet]: [info] pmtud: Global data MTU changed to: 65481
[info]: setting up rx thread
[info]: waiting for perf rx thread to finish
[perf],1.0043,128,65025,7.9039,64749.1204
[info]: shutting down rx thread
[knet]: [info] link: host: 1 link: 0 is down
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 1 has no active links
```

</details>

<a id="on-79"></a>

## 79. pckt_test · PASS

Exercise packet handling.

```sh
/usr/lib64/kronosnet/tests/pckt_test
```

<details>
<summary>Command output · exit 0</summary>

```text

Kronosnet network header size printout:

KNET_HEADER_ALL_SIZE: 26
KNET_HEADER_SIZE: 6
KNET_HEADER_PING_SIZE: 26 (20)
KNET_HEADER_PMTUD_SIZE: 9 (3)
KNET_HEADER_DATA_SIZE: 14 (8)
```

</details>
