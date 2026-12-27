# systemd · x86_64 · PASS · 98–205

Only program outcomes were recorded.

<a id="on-525"></a>

## 525. test-dns-packet-extract · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-dns-packet-extract
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_packet_query_bad_compression_5 */
/* test_packet_query_bad_compression_4 */
/* test_packet_query_bad_compression_3 */
/* test_packet_query_bad_compression_2 */
/* test_packet_query_bad_compression */
/* test_packet_query_extra_question */
Trailing garbage in packet, suppressing OPT.
/* test_packet_query_missing_question */
/* test_packet_query_single_domain_missing_root */
/* test_packet_query_single_domain_underflow */
/* test_packet_query_single_domain_overflow */
/* test_packet_query_single_extra_bytes */
Trailing garbage in packet, suppressing OPT.
/* test_packet_query_single_invalid_label */
/* test_packet_query_single_long_label */
/* test_packet_query_single_long_domain */
/* test_packet_query_single_bad_type */
/* test_packet_query_single_unknown_type */
/* test_packet_query_single_unknown_class */
/* test_packet_query_single_missing_bytes */
/* test_packet_query_multi_compressed_domain_2 */
/* test_packet_query_multi_compressed_domain_1 */
/* test_packet_query_multi */
/* test_packet_query_single */
/* test_packet_validate_query_mdns_bad_rcode */
/* test_packet_validate_query_mdns_valid_rcode */
/* test_packet_validate_query_llmnr_with_authority */
/* test_packet_validate_query_with_answer */
/* test_packet_validate_query_too_many_questions */
/* test_packet_validate_query_no_questions */
/* test_packet_validate_query_truncated */
/* test_packet_validate_query_bad_opcode */
/* test_packet_validate_query_no_qr_bit */
/* test_packet_validate_query_qr_bit */
/* test_packet_header_reply_dnssec_bits */
/* test_packet_header_reply_delegate */
/* test_packet_header_reply_recursive_non_authoritative */
/* test_packet_header_reply_nxdomain */
/* test_packet_header_reply_authoritative */
/* test_packet_header_query_status_recursion_desired */
/* test_packet_header_query_basic */
/* test_packet_reply_naptr_basic */
/* test_packet_reply_srv_allow_non_srv_names */
/* test_packet_reply_srv_compression */
/* test_packet_reply_srv_with_a */
/* test_packet_reply_loc_bad_version */
/* test_packet_reply_loc_basic */
/* test_packet_reply_txt_overflow_rdata */
/* test_packet_reply_txt_empty */
/* test_packet_reply_txt */
/* test_packet_reply_hinfo_invalid_utf8 */
/* test_packet_reply_hinfo_valid_utf8 */
/* test_packet_reply_hinfo_overflow */
/* test_packet_reply_hinfo_basic */
/* test_packet_reply_soa_rdata_partial_final_field */
/* test_packet_reply_soa_rdata_missing_field */
/* test_packet_reply_soa_rdata_underminated_domain */
/* test_packet_reply_soa_rdata_overflow */
/* test_packet_reply_soa_basic */
/* test_packet_reply_cname_full_compression */
/* test_packet_reply_cname_partial_compression */
/* test_packet_reply_cname_uncompressed */
/* test_packet_reply_ns_domain_unterminated */
/* test_packet_reply_ns_domain_overflows_rdata_compressed */
/* test_packet_reply_ns_domain_overflows_rdata */
/* test_packet_reply_ns_domain_underflows_rdata */
/* test_packet_reply_ns_multi */
/* test_packet_reply_ns_single */
/* test_packet_reply_a_rdata_truncated */
/* test_packet_reply_a_bad_rdata_size */
/* test_packet_reply_a_multi */
/* test_packet_reply_a_zero_ip */
/* test_packet_reply_a_single */
/* test_packet_reply_cannot_use_type_any */
/* test_packet_reply_cannot_use_class_any */
/* test_packet_is_reply_for_extract_failure */
/* test_packet_is_reply_for_no_match_question */
/* test_packet_is_reply_for_match_question */
/* test_packet_is_reply_for_too_many_questions */
/* test_packet_is_reply_for_no_question */
/* test_packet_validate_reply_llmnr_no_questions */
/* test_packet_validate_reply_llmnr_with_questions */
/* test_packet_validate_reply_mdns_bad_rcode */
/* test_packet_validate_reply_mdns_success_rcode */
/* test_packet_validate_reply_bad_opcode */
/* test_packet_validate_reply_no_qr_bit */
/* test_packet_validate_reply_qr_bit */
/* test_packet_query_bad_compression_6 */
/* test_compression_pointer_chain_per_name_cap_boundary */
/* test_compression_pointer_chain_exceeds_per_name_cap */
/* test_overlong_domain */
/* test_format_dns_svc_param_key */
/* test_format_dns_ede_rcode */
/* test_format_dns_rcode */
/* test_dns_ede_rcode_is_dnssec */
/* test_packet_equal_no_match */
/* test_packet_equal_match */
/* test_packet_reply_svcb_service_mode_bad_ipv6hint */
/* test_packet_reply_svcb_service_mode_bad_ipv4hint */
/* test_packet_reply_svcb_service_mode_port_too_short */
/* test_packet_reply_svcb_service_mode_port_too_long */
/* test_packet_reply_svcb_service_mode_bad_no_default_alpn */
/* test_packet_reply_svcb_service_mode_valid_alpn_and_port_overflows_rdata */
/* test_packet_reply_svcb_service_mode_valid_alpn_overflows_rdata */
/* test_packet_reply_svcb_service_mode_alpn_too_short */
/* test_packet_reply_svcb_service_mode_alpn_too_long */
/* test_packet_reply_svcb_service_mode_key_bad_order */
/* test_packet_reply_svcb_service_mode_duplicate_key */
/* test_packet_reply_svcb_service_mode_unknown_param */
/* test_packet_reply_svcb_service_mode */
/* test_packet_reply_svcb_alias_mode_with_param */
/* test_packet_reply_svcb_alias_mode_same_owner_and_target */
/* test_packet_reply_svcb_compressed_target */
/* test_packet_reply_svcb_alias_mode */
/* test_packet_reply_rrsig_signer_overflow */
/* test_packet_reply_rrsig_signature_underflow */
/* test_packet_reply_rrsig_no_compression */
/* test_packet_reply_rrsig_for_a */
/* test_packet_has_nsid_request_match_not_empty */
Non-empty NSID option in DNS request.
/* test_packet_has_nsid_request_match_multiple */
Duplicate NSID option in EDNS0 variable part.
/* test_packet_has_nsid_request_match_empty_option */
/* test_packet_has_nsid_request_no_match */
/* test_packet_ede_rcode_malformed_ede_payload */
Malformed OPT RR, ignoring.
/* test_packet_ede_rcode_non_ede_code */
/* test_packet_ede_rcode_ede_invalid_utf8 */
/* test_packet_ede_rcode_ede_valid_utf8 */
/* test_packet_ede_rcode_ede_option_code */
/* test_packet_ede_rcode_empty */
/* test_packet_reply_opt_with_rfc6975_data */
OPT RR contains RFC6975 data, ignoring.
/* test_packet_query_opt_with_rfc6975_data */
/* test_packet_reply_opt_bad_data_size */
/* test_packet_reply_opt_with_data */
/* test_packet_reply_opt_with_do */
/* test_packet_reply_opt_version_bad */
EDNS version newer that our request, bad server.
/* test_packet_query_opt_version_ok */
/* test_packet_reply_opt_wrong_section */
OPT RR in wrong section, ignoring.
/* test_packet_reply_opt_not_root */
OPT RR is not owned by root domain, ignoring.
/* test_packet_reply_opt_multiple */
Multiple OPT RRs detected, ignoring all.
/* test_packet_reply_opt_no_do_empty */
/* test_packet_reply_naptr_compressed_replace */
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

<a id="on-526"></a>

## 526. test-dns-query · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-dns-query
```

<details>
<summary>Command output · exit 0 · excerpt</summary>

[Full output (.gz)](../output/x86_64-on-526.log.gz)

```text
/* test_dns_query_go */
New scope on link *, protocol dns, family AF_INET, origin global, delegate n/a
Looking up RR for www.example.com IN A.
Switching to fallback DNS server 127.0.0.1:53#localhost.
Regular transaction 19715 for <www.example.com IN A> on scope dns on */INET now complete with <network-down> from none (unsigned; non-confidential).
Freeing transaction 19715.
Removing scope on link *, protocol dns, family AF_INET, origin global, delegate n/a
New scope on link (null), protocol dns, family AF_INET, origin link, delegate n/a
Looking up RR for www.example.com IN A.
Switching to DNS server 127.0.0.1:53#localhost.
Cache miss for www.example.com IN A
Firing regular transaction 42107 for <www.example.com IN A> scope dns on (null)/INET (validate=yes).
Using feature level UDP+EDNS0 for transaction 42107.
Using DNS server 127.0.0.1:53#localhost for transaction 42107.
Announcing packet size 65508 in egress EDNS(0) packet.
Emitting UDP, link MTU is 0, socket MTU is 65535, minimal MTU is 40
Sending query via TCP since it is too large.
Added socket 5 to graveyard
Using feature level UDP+EDNS0 for transaction 42107.
Announcing packet size 65508 in egress EDNS(0) packet.
Freeing transaction 42107.
Removing scope on link (null), protocol dns, family AF_INET, origin link, delegate n/a
New scope on link *, protocol dns, family AF_INET, origin global, delegate n/a
Looking up bypass packet for www.example.com IN A.
Switching to fallback DNS server 127.0.0.1:53#localhost.
Bypass transaction 50193 for <www.example.com IN A> on scope dns on */INET now complete with <network-down> from none (unsigned; non-confidential).
Freeing transaction 50193.
Removing scope on link *, protocol dns, family AF_INET, origin global, delegate n/a
Looking up RR for www.example.com IN A.
New scope on link *, protocol dns, family AF_INET, origin global, delegate n/a
Looking up RR for berlin IN A.
Switching to fallback DNS server 127.0.0.1:53#localhost.
Regular transaction 56230 for <berlin.local IN A> on scope dns on */INET now complete with <network-down> from none (unsigned; non-confidential).
Regular transaction 32811 for <berlin.example.com IN A> on scope dns on */INET now complete with <network-down> from none (unsigned; non-confidential).
Freeing transaction 56230.
Freeing transaction 32811.
Removing scope on link *, protocol dns, family AF_INET, origin global, delegate n/a
/* test_dns_query_string_request_address */
Looking up RR for www.example.com IN A.
/* test_dns_query_string_question_bypass */
Looking up bypass packet for bypass.example.com IN A.
/* test_dns_query_string_question_idna */
Looking up IDNA RR for idna.example.com IN A.
/* test_dns_query_string_question_utf8 */
Looking up RR for utf8.example.com IN A.
/* test_dns_query_process_cname_many_success_match_multiple_cname */
Looking up IDNA RR for www.example.com IN A.
Following CNAME/DNAME www.example.com → tmp1.example.com.
Following CNAME/DNAME tmp1.example.com → tmp2.example.com.
Following CNAME/DNAME tmp2.example.com → example.com.
/* test_dns_query_process_cname_one_success_match_dname_utf8_different */
Loaded shared library 'libidn2.so.0' via dlopen().
idn2_lookup_u8: www.🎼.com → www.xn--tl8h.com
Looking up RR for www.😱.com IN A.
Looking up IDNA RR for www.xn--tl8h.com IN A.
Following CNAME/DNAME www.xn--tl8h.com → www.v2.xn--tl8h.com.

[... output omitted ...]

Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN A.
/* test_dns_query_new_bypass_conflict */
/* test_dns_query_new_bypass_ok */
Looking up bypass packet for www.example.com IN A.
/* test_dns_query_new_different_utf8_and_idna */
idn2_lookup_u8: www.🎼.com → www.xn--tl8h.com
Looking up RR for www.😱.com IN A.
Looking up IDNA RR for www.xn--tl8h.com IN A.
/* test_dns_query_new_same_utf8_and_idna */
idn2_lookup_u8: www.😱.com → www.xn--s38h.com
Looking up RR for www.😱.com IN A.
Looking up IDNA RR for www.xn--s38h.com IN A.
/* test_dns_query_new_multi_question_different_domain */
/* test_dns_query_new_multi_question_same_domain */
Looking up RR for www.example.com IN A.
Looking up RR for www.example.com IN AAAA.
/* test_dns_query_new_single_question */
Looking up RR for www.example.com IN A.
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

<a id="on-527"></a>

## 527. test-dns-question · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-dns-question
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_dns_question_merge_empty_first */
/* test_dns_question_first_name */
/* test_dns_question_dump */
/* test_dns_question_cname_redirect */
/* test_dns_question_is_equal */
/* test_dns_question_is_valid_for_query */
/* test_dns_question_matches_cname_or_dname */
/* test_dns_question_matches_rr */
/* test_dns_question_new_service */
Loaded shared library 'libidn2.so.0' via dlopen().
idn2_lookup_u8: 😱.com → xn--s38h.com
idn2_lookup_u8: 😱.com → xn--s38h.com
/* test_dns_question_new_reverse */
/* test_dns_question_new_address_convert_idna */
idn2_lookup_u8: www.😱.com → www.xn--s38h.com
/* test_dns_question_new_address */
/* test_dns_question_add */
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

<a id="on-528"></a>

## 528. test-dns-rr · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-dns-rr
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_dns_resource_record_to_string_ptr */
/* test_dns_resource_record_to_json_openpgpkey */
/* test_dns_resource_record_to_json_soa */
/* test_dns_resource_record_to_string_soa */
/* test_dns_resource_record_to_string_cname */
/* test_dns_resource_record_to_string_ns */
/* test_dns_resource_record_to_string_aaaa */
/* test_dns_resource_record_to_string_a */
/* test_dns_resource_record_equal_svcb_param_different */
/* test_dns_resource_record_equal_svcb_param_extra */
/* test_dns_resource_record_equal_svcb_param_missing */
/* test_dns_resource_record_equal_svcb_bad_target_name */
/* test_dns_resource_record_equal_svcb_bad_priority */
/* test_dns_resource_record_equal_svcb_copy */
/* test_dns_resource_record_equal_rrsig_bad_signature */
/* test_dns_resource_record_equal_rrsig_bad_signer */
/* test_dns_resource_record_equal_rrsig_bad_key_tag */
/* test_dns_resource_record_equal_rrsig_bad_inception */
/* test_dns_resource_record_equal_rrsig_bad_expiration */
/* test_dns_resource_record_equal_rrsig_bad_original_ttl */
/* test_dns_resource_record_equal_rrsig_bad_labels */
/* test_dns_resource_record_equal_rrsig_bad_algorithm */
/* test_dns_resource_record_equal_rrsig_bad_type_covered */
/* test_dns_resource_record_equal_rrsig_copy */
/* test_dns_resource_record_equal_naptr_bad_replacement */
/* test_dns_resource_record_equal_naptr_bad_regexp */
/* test_dns_resource_record_equal_naptr_bad_services */
/* test_dns_resource_record_equal_naptr_bad_flags */
/* test_dns_resource_record_equal_naptr_bad_preference */
/* test_dns_resource_record_equal_naptr_bad_order */
/* test_dns_resource_record_equal_naptr_copy */
/* test_dns_resource_record_equal_srv_bad_port */
/* test_dns_resource_record_equal_srv_bad_weight */
/* test_dns_resource_record_equal_srv_bad_priority */
/* test_dns_resource_record_equal_srv_bad_name */
/* test_dns_resource_record_equal_srv_copy */
/* test_dns_resource_record_equal_loc_bad_altitude */
/* test_dns_resource_record_equal_loc_bad_longitude */
/* test_dns_resource_record_equal_loc_bad_latitude */
/* test_dns_resource_record_equal_loc_vert_pre */
/* test_dns_resource_record_equal_loc_bad_horiz_pre */
/* test_dns_resource_record_equal_loc_bad_size */
/* test_dns_resource_record_equal_loc_copy */
/* test_dns_resource_record_equal_txt_different_text */
/* test_dns_resource_record_equal_txt_missing */
/* test_dns_resource_record_equal_txt_copy */
/* test_dns_resource_record_equal_mx_bad_exchange */
/* test_dns_resource_record_equal_mx_bad_priority */
/* test_dns_resource_record_equal_mx_copy */
/* test_dns_resource_record_equal_hinfo_bad_os */
/* test_dns_resource_record_equal_hinfo_bad_cpu */
/* test_dns_resource_record_equal_hinfo_case_insensitive */
/* test_dns_resource_record_equal_hinfo_copy */
/* test_dns_resource_record_equal_ptr_fail */
/* test_dns_resource_record_equal_ptr_copy */
/* test_dns_resource_record_equal_soa_bad_minimum */
/* test_dns_resource_record_equal_soa_bad_expire */
/* test_dns_resource_record_equal_soa_bad_retry */
/* test_dns_resource_record_equal_soa_bad_refresh */
/* test_dns_resource_record_equal_soa_bad_serial */
/* test_dns_resource_record_equal_soa_bad_rname */
/* test_dns_resource_record_equal_soa_bad_mname */
/* test_dns_resource_record_equal_soa_copy */
/* test_dns_resource_record_equal_dname_fail */
/* test_dns_resource_record_equal_dname */
/* test_dns_resource_record_equal_cname_fail */
/* test_dns_resource_record_equal_cname_copy */
/* test_dns_resource_record_equal_ns_fail */
/* test_dns_resource_record_equal_ns_copy */
/* test_dns_resource_record_equal_aaaa_fail */
/* test_dns_resource_record_equal_aaaa_copy */
/* test_dns_resource_record_equal_a_fail */
/* test_dns_resource_record_equal_a_copy */
/* test_dns_resource_record_equal_different_types */
/* test_dns_resource_record_equal_different_classes */
/* test_dns_resource_record_equal_different_names */
/* test_dns_resource_record_equal_trailing_dot */
/* test_dns_resource_record_equal_case_insensitive_name */
/* test_dns_resource_record_equal_equal_name */
/* test_dns_resource_record_equal_same_pointer */
/* test_dns_resource_record_new_reverse */
/* test_dns_resource_record_new_address_ipv6 */
/* test_dns_resource_record_new_address_ipv4 */
/* test_dns_resource_key_reduce_refcount */
/* test_dns_resource_key_reduce_different_values */
/* test_dns_resource_key_reduce_same_values */
/* test_dns_resource_key_reduce_same_pointer */
/* test_dns_resource_key_from_json */
/* test_dns_resource_key_to_string */
/* test_dns_resource_key_no_match_soa_parent_domain */
/* test_dns_resource_key_match_soa_child_domain */
/* test_dns_resource_key_no_match_soa_bad_type */
/* test_dns_resource_key_no_match_soa_any_class */
/* test_dns_resource_key_match_soa_simple */
/* test_dns_resource_key_match_cname_or_dname_search_domain_dname_fail */
/* test_dns_resource_key_match_cname_or_dname_search_domain_dname_pass */
/* test_dns_resource_key_match_cname_or_dname_suffix_dname */
/* test_dns_resource_key_match_cname_or_dname_prefix_dname */
/* test_dns_resource_key_match_cname_or_dname_case_insensitive_dname */
/* test_dns_resource_key_match_cname_or_dname_search_domain_cname_fail */
/* test_dns_resource_key_match_cname_or_dname_search_domain_cname_pass */
/* test_dns_resource_key_match_cname_or_dname_suffix_cname */
/* test_dns_resource_key_match_cname_or_dname_prefix_cname */
/* test_dns_resource_key_match_cname_or_dname_case_insensitive_cname */
/* test_dns_resource_key_match_cname_or_dname_bad_type */
/* test_dns_resource_key_match_cname_or_dname_any_class */
/* test_dns_resource_key_match_cname_or_dname_simple */
/* test_dns_resource_key_match_rr_different_search_domain */
/* test_dns_resource_key_match_rr_no_search_domain */
/* test_dns_resource_key_match_rr_search_domain */
/* test_dns_resource_key_match_rr_escape_error */
/* test_dns_resource_key_match_rr_case_insensitive_name */
/* test_dns_resource_key_match_rr_different_name */
/* test_dns_resource_key_match_rr_different_type */
/* test_dns_resource_key_match_rr_any_type */
/* test_dns_resource_key_match_rr_any_class */
/* test_dns_resource_key_match_rr_simple */
/* test_dns_resource_key_equal_different_types */
/* test_dns_resource_key_equal_different_classes */
/* test_dns_resource_key_equal_different_names */
/* test_dns_resource_key_equal_trailing_dot */
/* test_dns_resource_key_equal_case_insensitive_name */
/* test_dns_resource_key_equal_equal_name */
/* test_dns_resource_key_equal_same_pointer */
/* test_dns_resource_key_is_dnssd_two_label_ptr */
/* test_dns_resource_key_is_dnssd_ptr */
/* test_dns_resource_key_is_address */
/* test_dns_resource_key_new_append_suffix_not_root */
/* test_dns_resource_key_new_append_suffix_root */
/* test_dns_resource_key_new_redirect_dname_no_match */
/* test_dns_resource_key_new_redirect_dname */
/* test_dns_resource_key_new_redirect_cname_no_match */
/* test_dns_resource_key_new_redirect_cname */
/* test_dns_resource_key_new */
/* test_dns_resource_record_rdata */
/* test_from_bad_json */
Trying to parse as JSON RR: {}
Resource record entry lacks key field, refusing.
Trying to parse as JSON RR: {"key":{}}
(string):1:8: Missing object field 'type'.
Trying to parse as JSON RR: {"key":{"name":"foobar","type":9}}
Decoding DNS type MR is currently not supported.
Trying to parse as JSON RR: {"key":{"name":"foobar"}}
(string):1:8: Missing object field 'type'.
Trying to parse as JSON RR: {"key":{"type":9}}
(string):1:8: Missing object field 'name'.
Trying to parse as JSON RR: {"key":{"name":"foobar","type":1}}
(string):1:1: Missing object field 'address'.
Trying to parse as JSON RR: {"key":{"name":"foobar","type":1},"address":[1,2,3,4]}
Trying to parse as JSON RR: {"key":{"name":"aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa","type":1},"address":[1,2,3,4]}
Trying to parse as JSON RR: {"key":{"name":"aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa","type":1},"address":[1,2,3,4]}
Trying to parse as JSON RR: {"key":{"name":"a.a","type":1},"address":[1,2,3,4]}
Trying to parse as JSON RR: {"key":{"name":"a..a","type":1},"address":[1,2,3,4]}
/* test_dns_resource_record_clamp_ttl_copy */
/* test_dns_resource_record_clamp_ttl_in_place */
/* test_dns_resource_record_is_synthetic */
/* test_dns_resource_record_source */
/* test_dns_resource_record_is_signer */
/* test_dns_resource_record_signer */
/* test_dns_resource_record_to_wire_format */
/* test_dns_resource_record_to_string_svcb */
/* test_dns_resource_record_to_string_srv */
/* test_dns_resource_record_to_string_mx */
/* test_dns_resource_record_to_string_hinfo */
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

<a id="on-529"></a>

## 529. test-dns-scope · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-dns-scope
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_dns_scope_check_conflicts_mdns_own_record */
Checking for conflicts...
Checking for conflicts...
Verifying RR host.local IN A 192.0.2.100
Freeing transaction 21236.
/* test_dns_scope_check_conflicts_mdns_nsec_no_advisory */
Added positive unauthenticated non-confidential cache entry for host.local IN NSEC 120s on */INET/192.0.2.1
Checking for conflicts...
/* test_dns_scope_check_conflicts_mdns_no_advisory */
Added positive unauthenticated non-confidential cache entry for host.local IN A 120s on */INET/192.0.2.1
Checking for conflicts...
/* test_dns_scope_check_conflicts_llmnr_sends_advisory */
Added positive unauthenticated non-confidential cache entry for host.local IN A 120s on */INET/192.0.2.1
Checking for conflicts...
Sending query packet with id 44147 on interface 1/AF_INET of size 44.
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

<a id="on-530"></a>

## 530. test-dns-search-domain · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-dns-search-domain
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_dns_search_domain_find */
/* test_dns_search_domain_unlink_marked */
/* test_dns_search_domain_move_back_and_unmark */
/* test_dns_search_domain_mark_all */
/* test_dns_search_domain_unlink_link */
/* test_dns_search_domain_unlink_system */
/* test_dns_search_domain_new_link_limit */
/* test_dns_search_domain_new_link */
/* test_dns_search_domain_new_system_limit */
/* test_dns_search_domain_new_system */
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

<a id="on-531"></a>

## 531. test-dns-server · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-dns-server
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_dns_server_grace_period_restarts_on_rcode_downgrade */
Verified we get a response at feature level UDP+EDNS0+DO from DNS server 192.0.2.1:53.
Downgrading transaction feature level fixed an RCODE error, downgrading server 192.0.2.1:53 too.
/* test_dns_server_grace_period_counts_from_feature_level_change */
Lost too many UDP packets, downgrading feature level...
Using degraded feature set UDP+EDNS0 instead of UDP+EDNS0+DO for DNS server 192.0.2.1:53.
Verified we get a response at feature level UDP+EDNS0 from DNS server 192.0.2.1:53.
Grace period over, resuming full feature set (UDP+EDNS0+DO) for DNS server 192.0.2.1:53.
Lost too many UDP packets, downgrading feature level...
Using degraded feature set UDP+EDNS0 instead of UDP+EDNS0+DO for DNS server 192.0.2.1:53.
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

<a id="on-532"></a>

## 532. test-dns-stub · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-dns-stub
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_patch_bypass_reply_packet_trailing_garbage */
Trailing garbage in packet, suppressing OPT.
Artificially truncating stub response, as advertised size of client is smaller than upstream one.
Reading RR at offset 21 of 464
Reading RR at offset 237 of 464
Reading RR at offset 453 of 464
/* test_patch_bypass_reply_packet_truncated_sections */
Client payload size 512
Artificially truncating stub response, as advertised size of client is smaller than upstream one.
Reading RR at offset 21 of 464
Reading RR at offset 237 of 464
Reading RR at offset 453 of 464
Client payload size 900
Artificially truncating stub response, as advertised size of client is smaller than upstream one.
Reading RR at offset 21 of 896
Reading RR at offset 237 of 896
Reading RR at offset 453 of 896
Reading RR at offset 669 of 896
Reading RR at offset 885 of 896
Client payload size 1200
Artificially truncating stub response, as advertised size of client is smaller than upstream one.
Reading RR at offset 21 of 1112
Reading RR at offset 237 of 1112
Reading RR at offset 453 of 1112
Reading RR at offset 669 of 1112
Reading RR at offset 885 of 1112
Reading RR at offset 1101 of 1112
Client payload size 1400
Artificially truncating stub response, as advertised size of client is smaller than upstream one.
Reading RR at offset 21 of 1328
Reading RR at offset 237 of 1328
Reading RR at offset 453 of 1328
Reading RR at offset 669 of 1328
Reading RR at offset 885 of 1328
Reading RR at offset 1101 of 1328
Reading RR at offset 1317 of 1328
/* test_patch_bypass_reply_packet_truncated_no_edns */
Artificially truncating stub response, as advertised size of client is smaller than upstream one.
Reading RR at offset 21 of 453
Reading RR at offset 237 of 453
/* test_patch_bypass_reply_packet_truncated_large_opt */
Artificially truncating stub response, as advertised size of client is smaller than upstream one.
Reading RR at offset 21 of 464
Reading RR at offset 237 of 464
Reading RR at offset 453 of 464
/* test_patch_bypass_reply_packet_truncated */
Artificially truncating stub response, as advertised size of client is smaller than upstream one.
Reading RR at offset 21 of 464
Reading RR at offset 237 of 464
Reading RR at offset 453 of 464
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

<a id="on-533"></a>

## 533. test-dns-synthesize · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-dns-synthesize
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_dns_synthesize_answer_onion */
/* test_dns_synthesize_answer_address_local_dns_proxy */
/* test_dns_synthesize_answer_address_local_dns_stub */
/* test_dns_synthesize_answer_address_local_hostname */
/* test_dns_synthesize_answer_address */
/* test_dns_synthesize_answer_localhost_ptr */
/* test_dns_synthesize_answer_stub */
/* test_dns_synthesize_answer_own_hostname */
/* test_dns_synthesize_answer_localhost */
/* test_dns_synthesize_answer_reverse */
/* test_dns_synthesize_answer_empty */
/* test_dns_synthesize_family_and_protocol */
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

<a id="on-534"></a>

## 534. test-dns-transaction · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-dns-transaction
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_dns_transaction_process_reply_do_cached_auxiliary */
New scope on link *, protocol dns, family AF_INET, origin global, delegate n/a
Announcing packet size 1472 in egress EDNS(0) packet.
Processing incoming packet of size 60 on transaction 27592 (rcode=SUCCESS).
Requesting DS to validate transaction 27592 (www.example.com, unsigned non-SOA/NS RRset <www.example.com IN A 192.0.2.2>).
Validating response from transaction 27592 (www.example.com IN A).
Looking at www.example.com IN A 192.0.2.2: no-signature
Found verdict for lookup www.example.com IN A: insecure
Added positive unauthenticated non-confidential cache entry for www.example.com IN A 3600s on */INET/192.0.2.1
Regular transaction 27592 for <www.example.com IN A> on scope dns on */INET now complete with <success> from network (unsigned; non-confidential).
Freeing transaction 27592.
Freeing transaction 49748.
Removing scope on link *, protocol dns, family AF_INET, origin global, delegate n/a
/* test_dns_transaction_process_reply_bypass_no_do */
New scope on link *, protocol dns, family AF_INET, origin global, delegate n/a
Processing incoming packet of size 60 on transaction 53255 (rcode=SUCCESS).
Not validating response for 53255, the server does not support DNSSEC, or the query or an auxiliary one was sent without DO.
Bypass transaction 53255 for <www.example.com IN A> on scope dns on */INET now complete with <success> from network (unsigned; non-confidential).
Freeing transaction 53255.
Removing scope on link *, protocol dns, family AF_INET, origin global, delegate n/a
/* test_dns_transaction_process_reply_bypass_do_degraded_server */
New scope on link *, protocol dns, family AF_INET, origin global, delegate n/a
Processing incoming packet of size 60 on transaction 60086 (rcode=SUCCESS).
Requesting DS to validate transaction 60086 (www.example.com, unsigned non-SOA/NS RRset <www.example.com IN A 192.0.2.2>).
Regular transaction 6267 for <www.example.com IN DS> on scope dns on */INET now complete with <network-down> from none (unsigned; non-confidential).
Auxiliary DNSSEC RR query failed with network-down
DNSSEC validation failed for question www.example.com IN A: failed-auxiliary
Bypass transaction 60086 for <www.example.com IN A> on scope dns on */INET now complete with <dnssec-failed> from network (unsigned; non-confidential).
Freeing transaction 60086.
Freeing transaction 6267.
Removing scope on link *, protocol dns, family AF_INET, origin global, delegate n/a
/* test_dns_transaction_process_reply_no_do_server_back_at_do */
New scope on link *, protocol dns, family AF_INET, origin global, delegate n/a
Announcing packet size 1472 in egress EDNS(0) packet.
Processing incoming packet of size 60 on transaction 47080 (rcode=SUCCESS).
Not validating response for 47080, the server does not support DNSSEC, or the query or an auxiliary one was sent without DO.
Regular transaction 47080 for <www.example.com IN A> on scope dns on */INET now complete with <success> from network (unsigned; non-confidential).
Freeing transaction 47080.
Removing scope on link *, protocol dns, family AF_INET, origin global, delegate n/a
/* test_dns_transaction_process_reply_no_do_incapable_server */
New scope on link *, protocol dns, family AF_INET, origin global, delegate n/a
Processing incoming packet of size 49 on transaction 59742 (rcode=SUCCESS).
Not validating response for 59742, the server does not support DNSSEC, or the query or an auxiliary one was sent without DO.
Server 192.0.2.1:53 does not support DNSSEC, downgrading to non-DNSSEC mode.
Added positive unauthenticated non-confidential cache entry for www.example.com IN A 3600s on */INET/192.0.2.1
Regular transaction 59742 for <www.example.com IN A> on scope dns on */INET now complete with <success> from network (unsigned; non-confidential).
Freeing transaction 59742.
Removing scope on link *, protocol dns, family AF_INET, origin global, delegate n/a
/* test_dns_transaction_process_reply_do_allow_downgrade */
New scope on link *, protocol dns, family AF_INET, origin global, delegate n/a
Announcing packet size 1472 in egress EDNS(0) packet.
Processing incoming packet of size 60 on transaction 49115 (rcode=SUCCESS).
Requesting DS to validate transaction 49115 (www.example.com, unsigned non-SOA/NS RRset <www.example.com IN A 192.0.2.2>).
Regular transaction 53364 for <www.example.com IN DS> on scope dns on */INET now complete with <network-down> from none (unsigned; non-confidential).
Auxiliary DNSSEC RR query failed with network-down
DNSSEC validation failed for question www.example.com IN A: failed-auxiliary
Regular transaction 49115 for <www.example.com IN A> on scope dns on */INET now complete with <dnssec-failed> from network (unsigned; non-confidential).
Freeing transaction 49115.
Freeing transaction 53364.
Removing scope on link *, protocol dns, family AF_INET, origin global, delegate n/a
/* test_dns_transaction_process_reply_no_do_strict */
New scope on link *, protocol dns, family AF_INET, origin global, delegate n/a
Processing incoming packet of size 49 on transaction 29639 (rcode=SUCCESS).
Requesting DS to validate transaction 29639 (www.example.com, unsigned non-SOA/NS RRset <www.example.com IN A 192.0.2.2>).
Regular transaction 59283 for <www.example.com IN DS> on scope dns on */INET now complete with <network-down> from none (unsigned; non-confidential).
Auxiliary DNSSEC RR query failed with network-down
DNSSEC validation failed for question www.example.com IN A: failed-auxiliary
Regular transaction 29639 for <www.example.com IN A> on scope dns on */INET now complete with <dnssec-failed> from network (unsigned; non-confidential).
Freeing transaction 29639.
Freeing transaction 59283.
Removing scope on link *, protocol dns, family AF_INET, origin global, delegate n/a
/* test_dns_transaction_process_reply_no_do_allow_downgrade */
New scope on link *, protocol dns, family AF_INET, origin global, delegate n/a
Processing incoming packet of size 49 on transaction 26395 (rcode=SUCCESS).
Not validating response for 26395, the server does not support DNSSEC, or the query or an auxiliary one was sent without DO.
Regular transaction 26395 for <www.example.com IN A> on scope dns on */INET now complete with <success> from network (unsigned; non-confidential).
Freeing transaction 26395.
Removing scope on link *, protocol dns, family AF_INET, origin global, delegate n/a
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

<a id="on-535"></a>

## 535. test-dns-zone · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-dns-zone
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_dns_zone_remove_rrs_by_key */
New scope on link *, protocol dns, family AF_INET, origin global, delegate n/a
Removing scope on link *, protocol dns, family AF_INET, origin global, delegate n/a
/* test_dns_zone_remove_rr_different_payload */
New scope on link *, protocol dns, family AF_INET, origin global, delegate n/a
Removing scope on link *, protocol dns, family AF_INET, origin global, delegate n/a
/* test_dns_zone_remove_rr_match_one */
New scope on link *, protocol dns, family AF_INET, origin global, delegate n/a
Removing scope on link *, protocol dns, family AF_INET, origin global, delegate n/a
/* test_dns_zone_remove_rr_match */
New scope on link *, protocol dns, family AF_INET, origin global, delegate n/a
Removing scope on link *, protocol dns, family AF_INET, origin global, delegate n/a
/* test_dns_zone_put_any_type_is_invalid */
New scope on link *, protocol dns, family AF_INET, origin global, delegate n/a
Removing scope on link *, protocol dns, family AF_INET, origin global, delegate n/a
/* test_dns_zone_put_any_class_is_invalid */
New scope on link *, protocol dns, family AF_INET, origin global, delegate n/a
Removing scope on link *, protocol dns, family AF_INET, origin global, delegate n/a
/* test_dns_zone_put_simple */
New scope on link *, protocol dns, family AF_INET, origin global, delegate n/a
Removing scope on link *, protocol dns, family AF_INET, origin global, delegate n/a
/* test_dns_zone_lookup_match_nothing_with_soa */
New scope on link *, protocol dns, family AF_INET, origin global, delegate n/a
Removing scope on link *, protocol dns, family AF_INET, origin global, delegate n/a
/* test_dns_zone_lookup_match_nothing */
New scope on link *, protocol dns, family AF_INET, origin global, delegate n/a
Removing scope on link *, protocol dns, family AF_INET, origin global, delegate n/a
/* test_dns_zone_lookup_match_any_apex */
New scope on link *, protocol dns, family AF_INET, origin global, delegate n/a
Removing scope on link *, protocol dns, family AF_INET, origin global, delegate n/a
/* test_dns_zone_lookup_match_any */
New scope on link *, protocol dns, family AF_INET, origin global, delegate n/a
Removing scope on link *, protocol dns, family AF_INET, origin global, delegate n/a
/* test_dns_zone_lookup_match_cname */
New scope on link *, protocol dns, family AF_INET, origin global, delegate n/a
Removing scope on link *, protocol dns, family AF_INET, origin global, delegate n/a
/* test_dns_zone_lookup_match_a */
New scope on link *, protocol dns, family AF_INET, origin global, delegate n/a
Removing scope on link *, protocol dns, family AF_INET, origin global, delegate n/a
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

<a id="on-536"></a>

## 536. test-dnssec · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-dnssec
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_dnssec_nsec3_hash */
NSEC3: PJ8S08RR45VIQDAQGE7EN3VHKNROTBMM.eurid.eu. IN NSEC3 1 1 1 b01dface GG82CKU9V96OAR4NGBH8VNPDBQ3MJH2I (  )
/* test_dnssec_verify_rrset3 */
MX: kodapan.se IN MX 1 ASPMX.L.GOOGLE.COM
MX: kodapan.se IN MX 5 ALT2.ASPMX.L.GOOGLE.COM
MX: kodapan.se IN MX 10 ASPMX2.GOOGLEMAIL.COM
MX: kodapan.se IN MX 10 ASPMX3.GOOGLEMAIL.COM
RRSIG: kodapan.se IN RRSIG MX RSASHA256 2 900 20200305051340 20200220051340 44028 kodapan.se.
        QQkIZ1FtAvIXHmEDxoB6go9sjExobxyqSuCbct9/FforxWNvUqJgWSS2w0M9RzjYDMxsEEmS
        l2x9MsJigzSW3735zM/ZTYuKqTwficSt1bt0+O5gVHrsNkXy7LlzZq5XLdSRApnNur1u+6b2
        NM5MRAvSZttOXgByG+UvJNLIcjeXK9DNqWuEMlZ6iW49jwOanW335RPXS7zibNEYYA4a4/nA
        NEscghde34Ey11swHeApgGuxab8/ElawgJEiGjHVXT3dcF7Lxy24PlQ001CJdwjB9xFuV9cJ
        lCADOMM605OP0GXFoeBpLPYKzgG2DZWgXZeUw/HNSeog06mmZ5RkFw==
DNSKEY: kodapan.se IN DNSKEY 256 3 RSASHA256 AwEAAb/dJJUhcKhbGaZ201s3z1kNPNsMz9YZAseOVk0
                                     Ut51x9N0kNsgyHGP3wPzjg6Yii2o0QXKqlZgGrAPsw6
                                     Ftixv9pAVy5uC5mAdUerJVMJajIjvgnWH23DErySwSB
                                     n88XSl2AWLjQUFPpgf6LQxkiNFWGEsrwhl+0BqMLY0G
                                     302v2eMxWbzDNiLnFfmyRIoz12zxzDcFaTJxdthQBq4
                                     n7TvbGpeboz5AQimvdRz/Ha+FArMumWcIE9XabWWyNm
                                     8vZOD604GGa0E+kaoK07KS2UI2ihELW7DqrXbVtIEwy
                                     lxP2ernSxAKCUtzZu2OhKJPk34p3Gq9EqE90tYqZ5lN
                                     80M=
        -- Flags: ZONE_KEY
        -- Key tag: 44028
DNSKEY keytag: 44028
/* test_dnssec_verify_rrset2 */
NSEC: nasa.gov IN NSEC 3D-Printing.nasa.gov ( A NS SOA MX TXT RRSIG NSEC DNSKEY TYPE65534 )
RRSIG: NaSa.GOV. IN RRSIG NSEC RSASHA256 2 300 20160103110415 20151204110000 30390 Nasa.Gov.
        SEXIi8AUkvUVxoSdL+MyEX3x5oe5QtOLnq+SMQpTrYunXIM5jCiszm6cGOMxFm7KODGv2ZTx
        hLHfWsJzIvbLoueMdwx0L8ITsJNRqU+uCtpFzP1DmTaaDSHg6zBl1KAnNzvkwcWhKtF2xH5k
        DlqmUCTVLMxt5TfqvQk07SQGoSI=
DNSKEY: nASA.gOV IN DNSKEY 256 3 RSASHA256 AwEAAcN/HdEcl7ETNDqa6u7ZWhEbF8fj1NogvF26dOM3m
                                   ewlzpN/vSJzfhRx4GAH1DmLXum6JehJ6TTv/gRcpSfNqd
                                   pwBSGrFYIkw5T117fEZssybmArVVkoiYpy3ohWJ5XZrIh
                                   PZSto/OZBwRvvTtbCD2SIlV7dOgIHUKnapEl0Yv7X
        -- Flags: ZONE_KEY
        -- Key tag: 30390
DNSKEY keytag: 30390
/* test_dnssec_verify_rrset_invalid_rsa_dnskey */
/* test_dnssec_verify_rrset */
A: nAsA.gov IN A 52.0.14.116
RRSIG: NaSa.GOV. IN RRSIG A RSASHA256 2 600 20151229231228 20151129223520 63876 Nasa.Gov.
        f3ndXol5GNA0hoxyd3VITcN9OASrzZ5MgrCSyulm6W5Hx2iMlPZpy3WU5jCm+2hklhqE4dwW
        TINsRPJ0TXR5j/P0Yw3vWufi/fIrOHwolp22zVw7V+IkeGXQnneDCWz/PVI/btHtLvnujqa+
        mqiHdth3zJagmKHRaAlDz1bZ0WY=
DNSKEY: nASA.gOV IN DNSKEY 256 3 RSASHA256 AwEAAZtJm8H5muBOz8sURS7J+XSnGLXz3jlJ32Mzl1Lgj
                                   qxQMI4J1SQ9JqRJNyuwaxvf3oWDyyJOYAqRGh/FQLHDFc
                                   FUd4ZlU+wQkAyRAF4V3AgCTIwNwKxuxD4bgBnk9193UQa
                                   HYd6iGA9Ai3ly+o0aREcNjjotxzm/ViiX2SBPAFE7
        -- Flags: ZONE_KEY
        -- Key tag: 63876
DNSKEY keytag: 63876
/* test_dnssec_verify_rfc6605_example2 */
DNSKEY: example.net. IN DNSKEY 257 3 ECDSAP384SHA384
        xKYaNhWdGOfJ+nPrL8/arkwf2EY3MDJ+SErKivBVSum1w/egsXvSADtNJhyem5RCOpgQ6K8X
        1DRSEkrbYQ+OB+v8/uX45NBwY8rp65F6Glur8I/mlVNgF6W/qTI37m40
        -- Flags: SEP ZONE_KEY
        -- Key tag: 10771
DS: example.net. IN DS 10771 14 4 ef677b6fadbdefa71ed3ae37f1ef5cd1b7f7d7dd35ddc7fcd357f4f5e71cf386fc77b7bde3de5fdbb7b7d3973a6bd6f4e7addaf5be5fe1ddbcf38d39737d34f1af78e9d7fdf3777a
A: www.example.net IN A 192.0.2.1
RRSIG: www.example.net. IN RRSIG A ECDSAP384SHA384 3 3600 20100909102025 20100812102025 10771 example.net.
        /L5hDKIvGDyI1fcARX3z65qrmPsVz73QD1Mr5CEqOiLP95hxQouuroGCeZOvzFaxsT8Glr74
        hbavRKayJNuydCuzWTSSPdz7wnqXL5bdcJzusdnI0RSMROxxwGipWcJm
/* test_dnssec_verify_rfc6605_example1 */
DNSKEY: example.net. IN DNSKEY 257 3 ECDSAP256SHA256
        GojIhhXUN/u4v54ZQqGSnyhWJwaubCvTmeexv7bR6edbkrSqQpF64cYbcB7wNcP+e+MAnLr+
        Wi9xMWyQLc8NAA==
        -- Flags: SEP ZONE_KEY
        -- Key tag: 55648
DS: example.net. IN DS 55648 13 2 6f873c7357ded9eef8efbd76edbdbbd75e7ae7a69deb6e7a7f8db8eb6e5b7f97357b6efbd1c7ba77a7b7edd7fad5dd7b
A: www.example.net IN A 192.0.2.1
RRSIG: www.example.net. IN RRSIG A ECDSAP256SHA256 3 3600 20100909100439 20100812100439 55648 example.net.
        qx6wLYqmh+l9oCKTN6qIc+bw6ya+KJ8oMz0YP107epXAyGmt+3SNruPFKG7tZoLBLlUzGGus
        7ZwmwWep666VCw==
/* test_dnssec_verify_rfc8080_ed25519_example2 */
DNSKEY: example.com. IN DNSKEY 257 3 ED25519 zPnZ/QwEe7S8C5SPz2OfS5RR40ATk2/rYnE9xHIEijs
                                     =
        -- Flags: SEP ZONE_KEY
        -- Key tag: 35217
DS: example.com. IN DS 35217 15 2 e34d7bf356fddf87b7f7675ee3dd9e73beda7b67b5e5def47fae7be5ad5cd1b739f5ce76ef9734e1e6def3473aeb5e1c
MX: example.com. IN MX 10 mail.example.com.
RRSIG: example.com. IN RRSIG MX ED25519 2 3600 20150819220000 20150729220000 35217 example.com.
        zXQ0bkYgQTEFyfLyi9QoiY6D8ZdYo4wyUhVioYZXFdT410QPRITQSqJSnzQoSm5poJ7gD7AQ
        R0O7KuI5k2pcBg==
/* test_dnssec_verify_rfc8080_ed25519_example1 */
DNSKEY: example.com. IN DNSKEY 257 3 ED25519 l02Woi0iS8Aa25FQkUd9RMzZHJpBoRQwAQEX1SxZJA4
                                     =
        -- Flags: SEP ZONE_KEY
        -- Key tag: 3613
DS: example.com. IN DS 3613 15 2 dda6b969bdfb79f71ee7b7fbdfb7dcd7adbbd35ddf79ed3b6dd7f6e356ddd747f76f5f7ae1a6f9e5cefc7bbf5adf4e1b
MX: example.com. IN MX 10 mail.example.com.
RRSIG: example.com. IN RRSIG MX ED25519 2 3600 20150819220000 20150729220000 3613 example.com.
        oL9krJun7xfBOIWcGHi7mag5/hdZrKWw15jPGrHpjQeRAvTdszaPD+QLs3fx8A4M3e23mRZ9
        VrbpMngwcrqNAg==
/* test_dnssec_verify_dns_key */
DS1: nasa.gov IN DS 47857 8 1 468bc8ddc7e8270340bb8a1f3b2e459d80671401
DS2: NASA.GOV IN DS 47857 8 2 8aee8047055f83d148ba8ff6dda760ce94f7c75e524cf2e950b92ecbef96b998
DNSKEY: nasa.GOV IN DNSKEY 257 3 RSASHA256 AwEAAagS2k/SfVQUDsxbXkWclpjAwIWBsUeMfeg5UMzF0
                                   PIAgWd59sydrWy7e29IlxUc/Qv+09d9n4Em08VlSc9GYr
                                   BVbkfHMO9R+z7G794nP/pXLacdgEaaXxSzsCy+csrfsv8
                                   2W0/sWI6NAemp37VgrVJN/Kk+jTWVs04PykUb9+86iCUI
                                   x04GwWIazth3vQJl+En7zvaoCfzesgmdOfhjnDJCfKAwh
                                   nJ6SsbUsy0k75Y/wtrT8hVv2mVLgSho9P4+cU9QlnJYoY
                                   ndAWE5OcZ2pNoCcD3A3I1wcgSQedTsZc9JNSU6FBpFIOs
                                   xr5K6INPNpxNE3M/wJzS55yRvc+fqdwM=
        -- Flags: SEP ZONE_KEY
        -- Key tag: 47857
DNSKEY keytag: 47857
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

<a id="on-537"></a>

## 537. test-dnssec-crypto · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-dnssec-crypto
```

<details>
<summary>Command output · exit 0</summary>

```text
Loaded shared library 'libcrypto.so.4' via dlopen().
/* test_dnssec_ecdsa_verify_raw */
Failed to load EC public key from raw data: error:030000EA:digital envelope routines::provider signature failure
Failed to load EC public key from raw data: error:030000EA:digital envelope routines::provider signature failure
Failed to load EC public key from raw data: error:030000EA:digital envelope routines::provider signature failure
Failed to load EC public key from raw data: error:030000EA:digital envelope routines::provider signature failure
Failed to load EC public key from raw data: error:030000EA:digital envelope routines::provider signature failure
Failed to load EC public key from raw data: error:030000EA:digital envelope routines::provider signature failure
Failed to load EC public key from raw data: error:0800006B:elliptic curve routines::point is not on curve
Failed to load EC public key from raw data: error:08000066:elliptic curve routines::invalid encoding
/* test_generate_ecdsa_test_vectors */
/* test_dnssec_rsa_verify_raw */
/* test_generate_rsa_test_vectors */
static const uint8_t test_ecdsa_r_buf[] = {
        0x2a, 0x1e, 0x9b, 0x0c, 0x60, 0xaf, 0xfa, 0xa9,
        0x33, 0xfe, 0x7f, 0x24, 0x97, 0x94, 0xc1, 0x9e,
        0xf8, 0xd3, 0xf4, 0x70, 0x2c, 0x91, 0xd2, 0x53,
        0x57, 0xda, 0xd5, 0x11, 0x9b, 0x43, 0x8f, 0x0b,
};

static const uint8_t test_ecdsa_s_buf[] = {
        0x41, 0xec, 0x29, 0xd7, 0x2a, 0xd7, 0x67, 0x20,
        0xc7, 0x5d, 0x17, 0xe8, 0x84, 0xb3, 0x7e, 0x5a,
        0x19, 0xa0, 0x5f, 0x3b, 0x3c, 0x14, 0x62, 0x73,
        0x92, 0x60, 0x5a, 0x87, 0xef, 0xe4, 0x95, 0x20,
};

static const uint8_t test_ecdsa_key_buf[] = {
        0x04, 0xf0, 0x84, 0x01, 0x17, 0xad, 0xe6, 0xe1,
        0x27, 0x49, 0x92, 0xe3, 0xe9, 0x92, 0xbf, 0xad,
        0xcd, 0x5d, 0x79, 0xd9, 0x7a, 0xf3, 0x28, 0x84,
        0x82, 0xdd, 0x33, 0x94, 0xa6, 0xd0, 0x87, 0xcf,
        0x44, 0xc1, 0xbd, 0xcc, 0xb0, 0xcd, 0x50, 0x78,
        0xba, 0xec, 0xb9, 0xa0, 0x91, 0x6a, 0x4b, 0xaa,
        0x03, 0x4a, 0x94, 0xb6, 0xaa, 0xa4, 0xc1, 0xc1,
        0xc1, 0xfc, 0x91, 0xed, 0xec, 0xf9, 0x5f, 0x48,
        0x5e,
};

static const uint8_t test_signature_buf[] = {
        0x6b, 0x47, 0x67, 0x9d, 0x8e, 0x58, 0x80, 0xf1,
        0x17, 0xa0, 0xb6, 0xa4, 0x3c, 0x57, 0x0b, 0x97,
        0xa6, 0x89, 0x29, 0xe5, 0x8f, 0xcc, 0xc6, 0x80,
        0x13, 0x45, 0x89, 0x52, 0x7e, 0xdd, 0x34, 0xaa,
        0xbb, 0xcf, 0xaf, 0x94, 0x70, 0xe5, 0x1f, 0x61,
        0x94, 0x38, 0xda, 0x9a, 0x83, 0x9f, 0x74, 0x61,
        0xb7, 0x67, 0xd7, 0xd0, 0x68, 0xe6, 0x97, 0x32,
        0x3f, 0x6a, 0xe3, 0x1a, 0xa5, 0xb8, 0x36, 0x5e,
        0x26, 0x43, 0x76, 0x1d, 0xb5, 0xa3, 0xe6, 0xc7,
        0x65, 0xf0, 0xf5, 0x6e, 0x49, 0x58, 0x3e, 0x93,
        0xbd, 0xe5, 0x87, 0xe6, 0x56, 0xf9, 0xde, 0xdf,
        0x24, 0x49, 0xce, 0x91, 0x6c, 0x29, 0x63, 0x36,
        0x2f, 0x5c, 0x03, 0x4b, 0x6f, 0xe3, 0xe8, 0x9f,
        0x1c, 0xbe, 0x9c, 0xff, 0xfa, 0x4e, 0xba, 0xa3,
        0xc3, 0x54, 0xca, 0x7c, 0xa6, 0x48, 0x0c, 0x10,
        0x80, 0xa0, 0x79, 0x69, 0x8b, 0x8f, 0xe0, 0x32,
        0x40, 0x5e, 0xc3, 0xff, 0x33, 0x4d, 0x6d, 0x11,
        0xf6, 0xff, 0x02, 0x38, 0xe8, 0xf3, 0x01, 0xa0,
        0xe7, 0x23, 0x4e, 0x70, 0x63, 0x96, 0x82, 0xe3,
        0x0e, 0x37, 0xb8, 0xde, 0x14, 0x8f, 0xcf, 0xf5,
        0xfc, 0x41, 0x6e, 0x6d, 0x73, 0xd0, 0xa7, 0x9a,
        0x2d, 0x5f, 0xb5, 0x97, 0x57, 0xd2, 0x47, 0x38,
        0x4e, 0x45, 0x89, 0x95, 0x2f, 0xa8, 0xab, 0xe2,
        0x5a, 0x5b, 0x9c, 0x91, 0x38, 0x1f, 0x94, 0xe5,
        0x90, 0x24, 0xaa, 0x37, 0xa5, 0x8a, 0xc7, 0x61,
        0x46, 0xe6, 0x6b, 0xcc, 0x8d, 0xb1, 0x2b, 0x13,
        0x62, 0xfd, 0xcf, 0xe4, 0x62, 0x0e, 0xdb, 0xe7,
        0x54, 0x53, 0x5a, 0xa2, 0xf2, 0x0a, 0xf9, 0x47,
        0x30, 0xcb, 0x9a, 0x03, 0xc5, 0x4a, 0x42, 0xd7,
        0xfc, 0x7a, 0xbd, 0x46, 0x33, 0x3b, 0x44, 0xee,
        0x7c, 0xd5, 0xaa, 0x9a, 0x97, 0x9f, 0x8f, 0xd5,
        0x81, 0x55, 0xa8, 0x6d, 0xc9, 0x92, 0x6f, 0x2e,
};

static const uint8_t test_digest_buf[] = {
        0x64, 0xec, 0x88, 0xca, 0x00, 0xb2, 0x68, 0xe5,
        0xba, 0x1a, 0x35, 0x67, 0x8a, 0x1b, 0x53, 0x16,
        0xd2, 0x12, 0xf4, 0xf3, 0x66, 0xb2, 0x47, 0x72,
        0x32, 0x53, 0x4a, 0x8a, 0xec, 0xa3, 0x7f, 0x3c,
};

static const uint8_t test_exponent_buf[] = {
        0x01, 0x00, 0x01,
};

static const uint8_t test_modulus_buf[] = {
        0xc0, 0x68, 0x7e, 0xd9, 0xb2, 0xc9, 0x14, 0x0f,
        0x90, 0x3b, 0xb3, 0xfa, 0x0a, 0x67, 0x1f, 0xba,
        0x39, 0xea, 0x85, 0x9c, 0xa4, 0xb6, 0x00, 0x0b,
        0xdc, 0x5c, 0x4b, 0x25, 0x70, 0x3d, 0x2c, 0x3b,
        0x06, 0xf2, 0xb2, 0x41, 0x93, 0xdd, 0xc3, 0x15,
        0x76, 0x4d, 0xb5, 0xce, 0x89, 0xff, 0xbb, 0x82,
        0x48, 0xef, 0x7b, 0x00, 0x4d, 0x64, 0xa0, 0xc0,
        0xff, 0x89, 0xf3, 0xb4, 0x66, 0x77, 0xd9, 0x96,
        0x03, 0xa9, 0x56, 0x25, 0xd0, 0x7e, 0x21, 0x42,
        0x7a, 0xe0, 0x94, 0x12, 0x0b, 0xb7, 0x4d, 0x73,
        0x83, 0x1a, 0xb7, 0x83, 0x48, 0xd9, 0xdb, 0x2d,
        0xb7, 0xcd, 0xc6, 0x78, 0xb6, 0x75, 0x86, 0x5b,
        0xdd, 0xc6, 0xa2, 0xf3, 0x8c, 0xdd, 0xb6, 0x8f,
        0x78, 0x7a, 0x5b, 0x89, 0x1c, 0xbf, 0x6b, 0x20,
        0x2f, 0xfd, 0x46, 0xa7, 0xf6, 0xf6, 0x64, 0xa1,
        0x04, 0x4f, 0x4f, 0x7c, 0x4d, 0xc0, 0xc6, 0xa3,
        0xb7, 0x17, 0x02, 0xa9, 0x07, 0x78, 0x7b, 0x81,
        0x14, 0xb5, 0x05, 0x58, 0x9b, 0x56, 0xd3, 0x2f,
        0x5c, 0xfd, 0x28, 0x8b, 0x41, 0x85, 0x39, 0xd7,
        0x72, 0x45, 0x35, 0xb9, 0xe6, 0xf9, 0x4e, 0xa6,
        0x4f, 0x07, 0xfd, 0xc6, 0x6b, 0x00, 0xf4, 0xc2,
        0xbe, 0xdf, 0x23, 0xc3, 0x60, 0x05, 0x95, 0x6c,
        0x1a, 0x95, 0x71, 0xec, 0xa9, 0xc7, 0x8b, 0x11,
        0x91, 0x12, 0x95, 0xe0, 0x1d, 0xf3, 0x85, 0xc0,
        0x4c, 0x0f, 0x73, 0x05, 0x15, 0xa4, 0x4a, 0x78,
        0xf9, 0x86, 0x79, 0x55, 0x3c, 0x15, 0x33, 0xd1,
        0xf0, 0xf2, 0x99, 0x2c, 0x49, 0xf2, 0x03, 0xaa,
        0x6c, 0x3e, 0xf5, 0xb6, 0x20, 0x2b, 0x69, 0xdb,
        0xc0, 0xbc, 0xea, 0x39, 0x5d, 0xd4, 0xce, 0x29,
        0x6c, 0x43, 0x11, 0xad, 0x0d, 0x11, 0x3e, 0xdf,
        0xca, 0x0f, 0xe2, 0x69, 0xf0, 0x1a, 0xb5, 0x52,
        0xc3, 0x4d, 0x5a, 0x95, 0xa1, 0x56, 0xf4, 0x7f,
};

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

<a id="on-538"></a>

## 538. test-efi-string · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-efi-string
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_efi_fnmatch */
/* test_startswith8 */
/* test_xstrn16_to_ascii */
/* test_xstrn8_to_16 */
/* test_xstrdup16 */
/* test_xstrndup16 */
/* test_xstrdup8 */
/* test_xstrndup8 */
/* test_strchr16 */
/* test_strchr8 */
/* test_strcpy16 */
/* test_strcpy8 */
/* test_strncasecmp16 */
/* test_strncasecmp8 */
/* test_strncmp16 */
/* test_strncmp8 */
/* test_strtolower16 */
/* test_strtolower8 */
/* test_strsize16 */
/* test_strsize8 */
/* test_strnlen16 */
/* test_strnlen8 */
/* test_strlen16 */
/* test_strlen8 */
/* test_efi_strcspn */
/* test_efi_strspn */
/* test_efi_memset */
/* test_efi_memcpy */
/* test_efi_memcmp */
/* test_efi_memchr */
/* test_xvasprintf_status */
/* test_printf_one() -> "" */
/* test_printf_one(string) -> "string" */
string
/* test_printf_one(%%-%%%%) -> "%-%%" */
%-%%
/* test_printf_one(%p %p %32p %*p %*p) -> "(nil) 0xf                   0x7f01de4f8700 0x55cfed0f7388       0x55cfed0f7380" */
(nil) 0xf                   0x7f01de4f8700 0x55cfed0f7388       0x55cfed0f7380
/* test_printf_one(%-10p %-32p %-*p %-*p) -> "(nil)      0x7f01de4f8700                   0x55cfed0f7388 0x55cfed0f7380      " */
(nil)      0x7f01de4f8700                   0x55cfed0f7388 0x55cfed0f7380      
/* test_printf_one(%c %3c %*c %*c %-8c) -> "1   ! a         _ >       " */
1   ! a         _ >       
/* test_printf_one(%s %s %s) -> "012345 6789 ab" */
012345 6789 ab
/* test_printf_one(%.4s %.4s %.4s %.0s) -> "cdef ijkl mn " */
cdef ijkl mn 
/* test_printf_one(%8s %8s %8s) -> "  opqrst     uvwx       yz" */
  opqrst     uvwx       yz
/* test_printf_one(%8.4s %8.4s %8.4s %8.0s) -> "    ABCD     GHIJ       KL         " */
    ABCD     GHIJ       KL         
/* test_printf_one(%4.8s %4.8s %4.8s) -> "ABCDEFGH ABCDEFGH ABCD" */
ABCDEFGH ABCDEFGH ABCD
/* test_printf_one(%.*s %.*s %.*s %.*s) -> "0123 6789 ab " */
0123 6789 ab 
/* test_printf_one(%*s %*s %*s) -> "  cdefgh     ijkl       mn" */
  cdefgh     ijkl       mn
/* test_printf_one(%*.*s %*.*s %*.*s %*.*s) -> "    opqr     uvwx       yz         " */
    opqr     uvwx       yz         
/* test_printf_one(%*.*s %*.*s %*.*s) -> "OPQRST UVWX  YZ" */
OPQRST UVWX  YZ
/* test_printf_one(%ls %ls %ls) -> "012345 6789 ab" */
012345 6789 ab
/* test_printf_one(%.4ls %.4ls %.4ls %.0ls) -> "cdef ijkl mn " */
cdef ijkl mn 
/* test_printf_one(%8ls %8ls %8ls) -> "  opqrst     uvwx       yz" */
  opqrst     uvwx       yz
/* test_printf_one(%8.4ls %8.4ls %8.4ls %8.0ls) -> "    ABCD     GHIJ       KL         " */
    ABCD     GHIJ       KL         
/* test_printf_one(%4.8ls %4.8ls %4.8ls) -> "ABCDEFGH ABCDEFGH ABCD" */
ABCDEFGH ABCDEFGH ABCD
/* test_printf_one(%.*ls %.*ls %.*ls %.*ls) -> "0123 6789 ab " */
0123 6789 ab 
/* test_printf_one(%*ls %*ls %*ls) -> "  cdefgh     ijkl       mn" */
  cdefgh     ijkl       mn
/* test_printf_one(%*.*ls %*.*ls %*.*ls %*.*ls) -> "    opqr     uvwx       yz         " */
    opqr     uvwx       yz         
/* test_printf_one(%*.*ls %*.*ls %*.*ls) -> "OPQRST UVWX  YZ" */
OPQRST UVWX  YZ
/* test_printf_one(%-14s %-10.0s %-10.3s) -> "left                      cho       " */
left                      cho       
/* test_printf_one(%-14ls %-10.0ls %-10.3ls) -> "left                      cho       " */
left                      cho       
/* test_printf_one(%.6s) -> "no nul" */
no nul
/* test_printf_one(%.6ls) -> "no nul" */
no nul
/* test_printf_one(%u %u %u) -> "0 42 1234567890" */
0 42 1234567890
/* test_printf_one(%i %i %i) -> "0 -42 -1234567890" */
0 -42 -1234567890
/* test_printf_one(%x %x %x) -> "0 42 123abc" */
0 42 123abc
/* test_printf_one(%X %X %X) -> "1 43 234BCD" */
1 43 234BCD
/* test_printf_one(%#x %#x %#x) -> "0x2 0x44 0x345cde" */
0x2 0x44 0x345cde
/* test_printf_one(%#X %#X %#X) -> "0X3 0X45 0X456FED" */
0X3 0X45 0X456FED
/* test_printf_one(%u %lu %llu %zu) -> "4294967295 18446744073709551615 18446744073709551615 18446744073709551615" */
4294967295 18446744073709551615 18446744073709551615 18446744073709551615
/* test_printf_one(%i %i %zi) -> "-2147483648 2147483647 9223372036854775807" */
-2147483648 2147483647 9223372036854775807
/* test_printf_one(%li %li %lli %lli) -> "-9223372036854775808 9223372036854775807 -9223372036854775808 9223372036854775807" */
-9223372036854775808 9223372036854775807 -9223372036854775808 9223372036854775807
/* test_printf_one(%x %#lx %llx %#zx) -> "ffffffff 0xffffffffffffffff ffffffffffffffff 0xffffffffffffffff" */
ffffffff 0xffffffffffffffff ffffffffffffffff 0xffffffffffffffff
/* test_printf_one(%X %#lX %llX %#zX) -> "FFFFFFFF 0XFFFFFFFFFFFFFFFF FFFFFFFFFFFFFFFF 0XFFFFFFFFFFFFFFFF" */
FFFFFFFF 0XFFFFFFFFFFFFFFFF FFFFFFFFFFFFFFFF 0XFFFFFFFFFFFFFFFF
/* test_printf_one(%ju %ji %ji) -> "18446744073709551615 -9223372036854775808 9223372036854775807" */
18446744073709551615 -9223372036854775808 9223372036854775807
/* test_printf_one(%ti %ti) -> "-9223372036854775808 9223372036854775807" */
-9223372036854775808 9223372036854775807
/* test_printf_one(%u %i %i) -> "4294967295 -2147483648 2147483647" */
4294967295 -2147483648 2147483647
/* test_printf_one(%x %X) -> "ffffffff FFFFFFFF" */
ffffffff FFFFFFFF
/* test_printf_one(%#x %#X) -> "0xffffffff 0XFFFFFFFF" */
0xffffffff 0XFFFFFFFF
/* test_printf_one(%lu %li %li) -> "18446744073709551615 -9223372036854775808 9223372036854775807" */
18446744073709551615 -9223372036854775808 9223372036854775807
/* test_printf_one(%lx %lX) -> "ffffffffffffffff FFFFFFFFFFFFFFFF" */
ffffffffffffffff FFFFFFFFFFFFFFFF
/* test_printf_one(%#lx %#lX) -> "0xffffffffffffffff 0XFFFFFFFFFFFFFFFF" */
0xffffffffffffffff 0XFFFFFFFFFFFFFFFF
/* test_printf_one(%.11u %.11i %.11x %.11X %#.11x %#.11X) -> "00000000001 -00000000002 00000000003 000000000A1 0x000000000b2 0X000000000C3" */
00000000001 -00000000002 00000000003 000000000A1 0x000000000b2 0X000000000C3
/* test_printf_one(%13u %13i %13x %13X %#13x %#13X) -> "            4            -5             6            D4          0xe5          0XF6" */
            4            -5             6            D4          0xe5          0XF6
/* test_printf_one(%9.5u %9.5i %9.5x %9.5X %#9.5x %#9.5X) -> "    00007    -00008     00009     000A9   0x000b8   0X000C7" */
    00007    -00008     00009     000A9   0x000b8   0X000C7
/* test_printf_one(%09u %09i %09x %09X %#09x %#09X) -> "000000004 -00000005 000000006 0000000D6 0x00000e5 0X00000F4" */
000000004 -00000005 000000006 0000000D6 0x00000e5 0X00000F4
/* test_printf_one(%*u %.*u %*i %.*i) -> "             42 000000000000043             -42 -000000000000043" */
             42 000000000000043             -42 -000000000000043
/* test_printf_one(%*.*u %*.*i) -> "    0000000013    -0000000014" */
    0000000013    -0000000014
/* test_printf_one(%*x %*X %.*x %.*X) -> "             1a              2B 00000000000003c 00000000000004D" */
             1a              2B 00000000000003c 00000000000004D
/* test_printf_one(%#*x %#*X %#.*x %#.*X) -> "           0xa1            0XB2 0x0000000000000c3 0X0000000000000D4" */
           0xa1            0XB2 0x0000000000000c3 0X0000000000000D4
/* test_printf_one(%*.*x %*.*X) -> "    000000001a     000000002B" */
    000000001a     000000002B
/* test_printf_one(%#*.*x %#*.*X) -> "  0x000000003c   0X000000004D" */
  0x000000003c   0X000000004D
/* test_printf_one(%+.5i %+.5i % .7i % .7i) -> "-00015 +00051 -0000015  0000051" */
-00015 +00051 -0000015  0000051
/* test_printf_one(%+5.i %+5.i % 7.i % 7.i) -> "  -15   +51     -15      51" */
  -15   +51     -15      51
/* test_printf_one(%-10u %-10i %-10x %#-10X %- 10i) -> "1          -2         a2d2       0XB3F4     -512      " */
1          -2         a2d2       0XB3F4     -512      
/* test_printf_one(%-10.6u %-10.6i %-10.6x %#-10.6X %- 10.6i) -> "000001     -000002    00a2d2     0X00B3F4   -000512   " */
000001     -000002    00a2d2     0X00B3F4   -000512   
/* test_printf_one(%-6.10u %-6.10i %-6.10x %#-6.10X %- 6.10i) -> "0000000003 -0000000004 0000002a2d 0X0000003B4F -0000000215" */
0000000003 -0000000004 0000002a2d 0X0000003B4F -0000000215
/* test_printf_one(%*.u %.*i %.*i) -> "9    8 -6" */
9    8 -6
/* test_printf_one(%.0u %.0i %.0x %.0X) -> "   " */
   
/* test_printf_one(%.*u %.*i %.*x %.*X) -> "   " */
   
/* test_printf_one(%*u %*i %*x %*X) -> "0 0 0 0" */
0 0 0 0
/* test_printf_one(%*s%*s%*s) -> "                                                                                                    " */
                                                                                                    
/* test_printf_one(%0*i%0*i%0*i) -> "0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000" */
0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000
/* test_printf_one(%0*i) -> "0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000" */
0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000
/* test_hexdump */
/* test_line_get_key_value */
/* test_parse_boolean */
/* test_parse_number16 */
/* test_parse_number8 */
NAME = openRuyi
PRETTY_NAME = openRuyi Creek
ID = openruyi
ID_LIKE = openruyi
LOGO = openRuyi
VERSION_ID = Creek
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

<a id="on-539"></a>

## 539. test-ellipsize · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-ellipsize
```

<details>
<summary>Command output · exit 0 · excerpt · escaped or normalized</summary>

[Full output (.gz)](../output/x86_64-on-539.log.gz)

```text
/* test_ellipsize_esc_infinite_loop */
/* test_ellipsize_ansi_two_byte */
/* test_ellipsize_ansi_cats */
/* test_ellipsize_ansi */
…\x1bM🐱🐱\x1bM
ab\x1bMcd\x1bM
01\x1b[0m23
ab\x1b[0mcd
…\x1b[0m🐱🐱\x1b[0m
🐱…\x1b[0m🐱\x1b[0m
21: "\x1b[0;1;4;38:5:185myęllow\x1b[0;1;4;38:5:245mgrěy\x1b[0;1;4;34mblue\x1b[0mnórmął"
20: "\x1b[0;1;4;38:5:185myęllow\x1b[0;1;4;38:5:245mgrěy\x1b[0;1;4;34mblue\x1b[0mnórmął"
19: "\x1b[0;1;4;38:5:185m…llow\x1b[0;1;4;38:5:245mgrěy\x1b[0;1;4;34mblue\x1b[0mnórmął"
18: "\x1b[0;1;4;38:5:185m…low\x1b[0;1;4;38:5:245mgrěy\x1b[0;1;4;34mblue\x1b[0mnórmął"
17: "\x1b[0;1;4;38:5:185m…ow\x1b[0;1;4;38:5:245mgrěy\x1b[0;1;4;34mblue\x1b[0mnórmął"
16: "\x1b[0;1;4;38:5:185m…w\x1b[0;1;4;38:5:245mgrěy\x1b[0;1;4;34mblue\x1b[0mnórmął"
15: "\x1b[0;1;4;38:5:185m…\x1b[0;1;4;38:5:245mgrěy\x1b[0;1;4;34mblue\x1b[0mnórmął"
14: "\x1b[0;1;4;38:5:185m…\x1b[0;1;4;38:5:245mrěy\x1b[0;1;4;34mblue\x1b[0mnórmął"
13: "\x1b[0;1;4;38:5:185m…\x1b[0;1;4;38:5:245měy\x1b[0;1;4;34mblue\x1b[0mnórmął"
12: "\x1b[0;1;4;38:5:185m…\x1b[0;1;4;38:5:245my\x1b[0;1;4;34mblue\x1b[0mnórmął"
11: "\x1b[0;1;4;38:5:185m…\x1b[0;1;4;38:5:245m\x1b[0;1;4;34mblue\x1b[0mnórmął"
10: "\x1b[0;1;4;38:5:185m…\x1b[0;1;4;38:5:245m\x1b[0;1;4;34mlue\x1b[0mnórmął"
09: "\x1b[0;1;4;38:5:185m…\x1b[0;1;4;38:5:245m\x1b[0;1;4;34mue\x1b[0mnórmął"
08: "\x1b[0;1;4;38:5:185m…\x1b[0;1;4;38:5:245m\x1b[0;1;4;34me\x1b[0mnórmął"
07: "\x1b[0;1;4;38:5:185m…\x1b[0;1;4;38:5:245m\x1b[0;1;4;34m\x1b[0mnórmął"
06: "\x1b[0;1;4;38:5:185m…\x1b[0;1;4;38:5:245m\x1b[0;1;4;34m\x1b[0mórmął"
05: "\x1b[0;1;4;38:5:185m…\x1b[0;1;4;38:5:245m\x1b[0;1;4;34m\x1b[0mrmął"
04: "\x1b[0;1;4;38:5:185m…\x1b[0;1;4;38:5:245m\x1b[0;1;4;34m\x1b[0mmął"
03: "\x1b[0;1;4;38:5:185m…\x1b[0;1;4;38:5:245m\x1b[0;1;4;34m\x1b[0mął"
02: "\x1b[0;1;4;38:5:185m…\x1b[0;1;4;38:5:245m\x1b[0;1;4;34m\x1b[0mł"
01: "\x1b[0;1;4;38:5:185m…\x1b[0;1;4;38:5:245m\x1b[0;1;4;34m\x1b[0m"
00: ""
21: "\x1b[0;1;4;38:5:185myęllow\x1b[0;1;4;38:5:245mgrěy\x1b[0;1;4;34mblue\x1b[0mnórmął"
20: "\x1b[0;1;4;38:5:185myęllow\x1b[0;1;4;38:5:245mgrěy\x1b[0;1;4;34mblue\x1b[0mnórmął"
19: "\x1b[0;1;4;38:5:185myę…ow\x1b[0;1;4;38:5:245mgrěy\x1b[0;1;4;34mblue\x1b[0mnórmął"
18: "\x1b[0;1;4;38:5:185myę…w\x1b[0;1;4;38:5:245mgrěy\x1b[0;1;4;34mblue\x1b[0mnórmął"
17: "\x1b[0;1;4;38:5:185myę…\x1b[0;1;4;38:5:245mgrěy\x1b[0;1;4;34mblue\x1b[0mnórmął"
16: "\x1b[0;1;4;38:5:185myę…\x1b[0;1;4;38:5:245mrěy\x1b[0;1;4;34mblue\x1b[0mnórmął"
15: "\x1b[0;1;4;38:5:185myę…\x1b[0;1;4;38:5:245měy\x1b[0;1;4;34mblue\x1b[0mnórmął"
14: "\x1b[0;1;4;38:5:185my…\x1b[0;1;4;38:5:245měy\x1b[0;1;4;34mblue\x1b[0mnórmął"
13: "\x1b[0;1;4;38:5:185my…\x1b[0;1;4;38:5:245my\x1b[0;1;4;34mblue\x1b[0mnórmął"
12: "\x1b[0;1;4;38:5:185my…\x1b[0;1;4;38:5:245m\x1b[0;1;4;34mblue\x1b[0mnórmął"
11: "\x1b[0;1;4;38:5:185my…\x1b[0;1;4;38:5:245m\x1b[0;1;4;34mlue\x1b[0mnórmął"
10: "\x1b[0;1;4;38:5:185my…\x1b[0;1;4;38:5:245m\x1b[0;1;4;34mue\x1b[0mnórmął"
09: "\x1b[0;1;4;38:5:185my…\x1b[0;1;4;38:5:245m\x1b[0;1;4;34me\x1b[0mnórmął"
08: "\x1b[0;1;4;38:5:185my…\x1b[0;1;4;38:5:245m\x1b[0;1;4;34m\x1b[0mnórmął"
07: "\x1b[0;1;4;38:5:185m…\x1b[0;1;4;38:5:245m\x1b[0;1;4;34m\x1b[0mnórmął"
06: "\x1b[0;1;4;38:5:185m…\x1b[0;1;4;38:5:245m\x1b[0;1;4;34m\x1b[0mórmął"
05: "\x1b[0;1;4;38:5:185m…\x1b[0;1;4;38:5:245m\x1b[0;1;4;34m\x1b[0mrmął"
04: "\x1b[0;1;4;38:5:185m…\x1b[0;1;4;38:5:245m\x1b[0;1;4;34m\x1b[0mmął"
03: "\x1b[0;1;4;38:5:185m…\x1b[0;1;4;38:5:245m\x1b[0;1;4;34m\x1b[0mął"
02: "\x1b[0;1;4;38:5:185m…\x1b[0;1;4;38:5:245m\x1b[0;1;4;34m\x1b[0mł"
01: "\x1b[0;1;4;38:5:185m…\x1b[0;1;4;38:5:245m\x1b[0;1;4;34m\x1b[0m"
00: ""
21: "\x1b[0;1;4;38:5:185myęllow\x1b[0;1;4;38:5:245mgrěy\x1b[0;1;4;34mblue\x1b[0mnórmął"

[... output omitted ...]

30% →  utf8_console_width=0
90% →  utf8_console_width=0
100% →  utf8_console_width=0
test_ellipsize_mem_one "" old_length=0/0 new_length=14
30% →  utf8_console_width=0
90% →  utf8_console_width=0
100% →  utf8_console_width=0
test_ellipsize_mem_one "" old_length=0/0 new_length=13
30% →  utf8_console_width=0
90% →  utf8_console_width=0
100% →  utf8_console_width=0
test_ellipsize_mem_one "" old_length=0/0 new_length=12
30% →  utf8_console_width=0
90% →  utf8_console_width=0
100% →  utf8_console_width=0
test_ellipsize_mem_one "" old_length=0/0 new_length=11
30% →  utf8_console_width=0
90% →  utf8_console_width=0
100% →  utf8_console_width=0
test_ellipsize_mem_one "" old_length=0/0 new_length=10
30% →  utf8_console_width=0
90% →  utf8_console_width=0
100% →  utf8_console_width=0
test_ellipsize_mem_one "" old_length=0/0 new_length=9
30% →  utf8_console_width=0
90% →  utf8_console_width=0
100% →  utf8_console_width=0
test_ellipsize_mem_one "" old_length=0/0 new_length=8
30% →  utf8_console_width=0
90% →  utf8_console_width=0
100% →  utf8_console_width=0
test_ellipsize_mem_one "" old_length=0/0 new_length=7
30% →  utf8_console_width=0
90% →  utf8_console_width=0
100% →  utf8_console_width=0
test_ellipsize_mem_one "" old_length=0/0 new_length=6
30% →  utf8_console_width=0
90% →  utf8_console_width=0
100% →  utf8_console_width=0
test_ellipsize_mem_one "" old_length=0/0 new_length=5
30% →  utf8_console_width=0
90% →  utf8_console_width=0
100% →  utf8_console_width=0
test_ellipsize_mem_one "" old_length=0/0 new_length=4
30% →  utf8_console_width=0
90% →  utf8_console_width=0
100% →  utf8_console_width=0
test_ellipsize_mem_one "" old_length=0/0 new_length=3
30% →  utf8_console_width=0
90% →  utf8_console_width=0
100% →  utf8_console_width=0
test_ellipsize_mem_one "" old_length=0/0 new_length=2
30% →  utf8_console_width=0
90% →  utf8_console_width=0
100% →  utf8_console_width=0
test_ellipsize_mem_one "" old_length=0/0 new_length=1
30% →  utf8_console_width=0
90% →  utf8_console_width=0
100% →  utf8_console_width=0
test_ellipsize_mem_one "" old_length=0/0 new_length=0
30% →  utf8_console_width=0
90% →  utf8_console_width=0
100% →  utf8_console_width=0
d
…sÿstëmd sÿstëmd sÿstëmd sÿstëmd sÿstëmd sÿstëmd sÿstëmd sÿstëmd sÿstëmd sÿstëmd
sÿstëmd sÿstëmd sÿstëmd sÿstëmd sÿstëmd sÿstëmd sÿstëmd sÿstëmd sÿstëmd sÿstëmd…

…
…d
s…d
s…md
sÿ…md
🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮…🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮
…🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮
🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮🐮…

…
…
…🐮
…🐮
🐮…🐮
Lorem ipsum dolor sit amet, consectetur adipisicing eli…lit anim id est laborum.
…at non proident, sunt in culpa qui officia deserunt mollit anim id est laborum.
Lorem ipsum dolor sit amet, consectetur adipisicing elit, sed do eiusmod tempor…

…
L…
L….
Lo….
Lo…m.
shórt
shórt
shórt

…
…t
s…t
s…rt
shórt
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

<a id="on-540"></a>

## 540. test-emergency-action · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-emergency-action
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_parse_emergency_action */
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

<a id="on-541"></a>

## 541. test-engine · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-engine
```

<details>
<summary>Command output · exit 0 · excerpt</summary>

[Full output (.gz)](../output/x86_64-on-541.log.gz)

```text
Bus n/a: changing state UNSET → OPENING
sd-bus: starting bus by connecting to /tmp/tester/private-system-bus...
Bus n/a: changing state OPENING → AUTHENTICATING
Bus n/a: changing state AUTHENTICATING → HELLO
Sent message type=method_call sender=n/a destination=org.freedesktop.DBus path=/org/freedesktop/DBus interface=org.freedesktop.DBus member=Hello cookie=1 reply_cookie=0 signature=n/a error-name=n/a error-message=n/a
Sent message type=method_call sender=n/a destination=org.freedesktop.DBus path=/org/freedesktop/DBus interface=org.freedesktop.DBus member=AddMatch cookie=2 reply_cookie=0 signature=s error-name=n/a error-message=n/a
Got message type=method_return sender=org.freedesktop.DBus destination=:1.3 path=n/a interface=n/a member=n/a  cookie=1 reply_cookie=1 signature=s error-name=n/a error-message=n/a
Bus n/a: changing state HELLO → RUNNING
Sent message type=method_call sender=n/a destination=org.freedesktop.systemd1 path=/org/freedesktop/systemd1 interface=org.freedesktop.systemd1.Manager member=StartTransientUnit cookie=3 reply_cookie=0 signature=ssa(sv)a(sa(sv)) error-name=n/a error-message=n/a
Got message type=error sender=org.freedesktop.DBus destination=:1.3 path=n/a interface=n/a member=n/a  cookie=4 reply_cookie=3 signature=s error-name=org.freedesktop.DBus.Error.Spawn.PermissionsInvalid error-message=The permission of the setuid helper is not correct
Failed to start transient scope unit: The permission of the setuid helper is not correct
Bus n/a: changing state RUNNING → CLOSED
Couldn't allocate a scope unit for this test, proceeding without.
Reading /usr/lib/systemd/tests/unit-tests/systemd-runtest.env failed, ignoring: No such file or directory
Can't load kernel CGROUP SKB BPF program, assuming BPF is not supported: Operation not permitted
Controller 'cpu' supported: yes
Controller 'cpuacct' supported: no
Controller 'cpuset' supported: no
Controller 'io' supported: yes
Controller 'blkio' supported: no
Controller 'memory' supported: yes
Controller 'devices' supported: no
Controller 'pids' supported: yes
Controller 'bpf-firewall' supported: no
Controller 'bpf-devices' supported: no
Controller 'bpf-foreign' supported: no
Controller 'bpf-socket-bind' supported: no
Controller 'bpf-restrict-network-interfaces' supported: no
Controller 'bpf-bind-network-interface' supported: no
Failed to stat /etc/localtime, ignoring: No such file or directory
Failed to establish memory pressure event source, ignoring: Read-only file system
Failed to establish cpu pressure event source, ignoring: Read-only file system
Failed to establish io pressure event source, ignoring: Read-only file system
Using systemd-executor binary /usr/lib/systemd/systemd-executor.
Looking for unit files in (higher priority first):
	/usr/lib/systemd/tests/testdata/test-engine
Failed to determine whether '/tmp/systemd-temporary-EObmMD/transient' is the root file system: No such file or directory
Loaded shared library 'libmount.so.1' via dlopen().
Found container virtualization podman.
Unit type .swap is not supported on this system.
Unit type .device is not supported on this system.
Unit type .automount is not supported on this system.
Unit type .swap is not supported on this system.
Unit type .device is not supported on this system.
Unit type .automount is not supported on this system.
Modification times have changed, need to update cache.

[... output omitted ...]

domizedExtraSec: 0
		WatchdogSec: 0
		KillMode: control-group
		KillSignal: SIGTERM
		RestartKillSignal: SIGTERM
		FinalKillSignal: SIGKILL
		SendSIGKILL: yes
		SendSIGHUP: no
		UMask: 0022
		WorkingDirectory: /tmp/tester
		RootDirectory: /
		RootEphemeral: no
		NonBlocking: no
		PrivateTmp: no
		PrivateDevices: no
		ProtectKernelTunables: no
		ProtectKernelModules: no
		ProtectKernelLogs: no
		ProtectClock: no
		ProtectControlGroups: no
		PrivateNetwork: no
		PrivateUsers: no
		PrivatePIDs: no
		ProtectHome: no
		ProtectSystem: no
		MountAPIVFS: no
		BindLogSockets: no
		IgnoreSIGPIPE: yes
		MemoryDenyWriteExecute: no
		RestrictRealtime: no
		RestrictSUIDSGID: no
		KeyringMode: inherit
		ProtectHostname: no
		ProtectProc: default
		ProcSubset: all
		MemoryTHP: inherit
		PrivateBPF: no
		RuntimeDirectoryPreserve: no
		RuntimeDirectoryMode: 0755
		StateDirectoryMode: 0755
		CacheDirectoryMode: 0755
		LogsDirectoryMode: 0755
		ConfigurationDirectoryMode: 0755
		TimeoutCleanSec: infinity
		StandardInput: null
		StandardOutput: journal
		StandardError: inherit
		SyslogFacility: daemon
		SyslogLevel: info
		CapabilityBoundingSet: cap_chown cap_dac_override cap_dac_read_search cap_fowner cap_fsetid cap_kill cap_setgid cap_setuid cap_setpcap cap_linux_immutable cap_net_bind_service cap_net_broadcast cap_net_admin cap_net_raw cap_ipc_lock cap_ipc_owner cap_sys_module cap_sys_rawio cap_sys_chroot cap_sys_ptrace cap_sys_pacct cap_sys_admin cap_sys_boot cap_sys_nice cap_sys_resource cap_sys_time cap_sys_tty_config cap_mknod cap_lease cap_audit_write cap_audit_control cap_setfcap cap_mac_override cap_mac_admin cap_syslog cap_wake_alarm cap_block_suspend cap_audit_read cap_perfmon cap_bpf cap_checkpoint_restore
		DynamicUser: no
		LockPersonality: no
		SystemCallErrorNumber: kill
		→ ExecStart:
			Command Line: true
		IOAccounting: no
		MemoryAccounting: yes
		TasksAccounting: yes
		IPAccounting: no
		CPUWeight: 18446744073709551615
		StartupCPUWeight: 18446744073709551615
		CPUQuotaPerSecSec: infinity
		CPUQuotaPeriodSec: infinity
		AllowedCPUs: 
		StartupAllowedCPUs: 
		AllowedMemoryNodes: 
		StartupAllowedMemoryNodes: 
		CPUSetPartition: n/a
		IOWeight: 18446744073709551615
		StartupIOWeight: 18446744073709551615
		MemoryMin: 0
		MemoryLow: 0
		StartupMemoryLow: 0 (error getting kernel value: Invalid argument)
		MemoryHigh: 18446744073709551615
		StartupMemoryHigh: 18446744073709551615 (error getting kernel value: Invalid argument)
		MemoryMax: 18446744073709551615
		StartupMemoryMax: 18446744073709551615 (error getting kernel value: Invalid argument)
		MemorySwapMax: 18446744073709551615
		StartupMemorySwapMax: 18446744073709551615 (error getting kernel value: Invalid argument)
		MemoryZSwapMax: 18446744073709551615
		StartupMemoryZSwapMax: 18446744073709551615 (error getting kernel value: Invalid argument)
		MemoryZSwapWriteback: yes
		TasksMax: 614
		DevicePolicy: auto
		DisableControllers: 
		Delegate: no
		ManagedOOMSwap: auto
		ManagedOOMMemoryPressure: auto
		ManagedOOMMemoryPressureLimit: 0.00%
		ManagedOOMPreference: none
		MemoryPressureWatch: auto
		CPUPressureWatch: auto
		IOPressureWatch: auto
		CoredumpReceive: no
		MemoryPressureThresholdSec: 200ms
		CPUPressureThresholdSec: 200ms
		IOPressureThresholdSec: 200ms
Test12: (Trivial cycle, Unfixable)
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

<a id="on-542"></a>

## 542. test-env-file · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-env-file
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_load_env_file_pairs */
/* test_merge_env_file_invalid */
/tmp/test-fileio-lTtNcA:3: invalid syntax (around "unset one"), ignoring.
/tmp/test-fileio-lTtNcA:4: invalid variable name "unset one", ignoring.
/tmp/test-fileio-lTtNcA:6: invalid syntax (around "one"), ignoring.
/tmp/test-fileio-lTtNcA:7: invalid syntax (around "one two"), ignoring.
/tmp/test-fileio-lTtNcA:8: invalid syntax (around "two"), ignoring.
/* test_merge_env_file */
/* test_parse_multiline_env_file */
/* test_parse_env_file */
/* test_write_and_load_env_file */
/* test_load_env_file_invalid_utf8 */
/tmp/test-load-env-file.a2Tz31:1: invalid UTF-8 in key 'fo���o', ignoring.
/tmp/test-load-env-file.kj9Uym:1: invalid UTF-8 value for key foo: 'b���ar', ignoring.
/tmp/test-load-env-file.gx5s59:1: invalid UTF-8 value for key baz: 'hello world���', ignoring.
/* test_load_env_file_6 */
/* test_load_env_file_5 */
/* test_load_env_file_4 */
/* test_load_env_file_3 */
/* test_load_env_file_2 */
/* test_load_env_file_1 */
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

<a id="on-543"></a>

## 543. test-env-util · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-env-util
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_replace_env_argv_unterminated */
/* test_strv_env_get_merged */
/* test_getenv_path_list */
Path '' is not absolute, refusing.
Path '' is not absolute, refusing.
Path '' is not absolute, refusing.
Path ' ' is not absolute, refusing.
Path '.' is not absolute, refusing.
Path '..' is not absolute, refusing.
Path '/../' is not normalized, refusing.
Path '/' is the root fs, refusing.
Path '/foo/bar/baz/../foo' is not normalized, refusing.
Path 'foo/bar/baz' is not absolute, refusing.
Path '/../' is not normalized, refusing.
/* test_strv_env_name_is_valid */
/* test_getenv_steal_erase */
Skipping PR_SET_MM, as we don't have privileges.
Successfully forked off '(sd-getenvstealerase)' as PID 384.
'(sd-getenvstealerase)' succeeded.
/* test_setenv_systemd_exec_pid */
/* test_putenv_dup */
/* test_env_assignment_is_valid */
/* test_env_value_is_valid */
/* test_env_name_is_valid */
/* test_env_clean */
/* test_replace_env_argv_bad */
/* test_replace_env_argv */
/* test_replace_env */
/* test_replace_env1(braceless=no) */
/* test_replace_env1(braceless=yes) */
/* test_replace_env2(extended=no) */
/* test_replace_env2(extended=yes) */
/* test_env_strv_get_n */
/* test_strv_env_assign_many */
/* test_strv_env_assignf */
/* test_strv_env_assign */
/* test_strv_env_replace_strdup_passthrough */
/* test_strv_env_replace_strdup */
/* test_strv_env_merge */
/* test_strv_env_unset */
/* test_strv_env_pairs_get */
/* test_strv_env_get */
/* test_strv_env_delete */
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

<a id="on-544"></a>

## 544. test-errno-list · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-errno-list
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_ERRNO_NAME_FULL */
/* test_errno_name_full */
/* test_errno_name_no_fallback */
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

<a id="on-545"></a>

## 545. test-errno-util · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-errno-util
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_ERRNO_IS_TRANSIENT */
/* test_RET_GATHER */
/* test_UNPROTECT_ERRNO */
/* test_PROTECT_ERRNO */
/* test_STRERROR_OR_EOF */
STRERROR_OR_EOF(0, "EOF") → Unexpected EOF
STRERROR_OR_EOF(EPERM, "EOF") → Operation not permitted
STRERROR_OR_EOF(-EPERM, "EOF") → Operation not permitted
/* test_STRERROR */
STRERROR(200) → Unknown error 200
STRERROR(201) → Unknown error 201
STRERROR(200), STRERROR(201) → Unknown error 200, Unknown error 201
STRERROR(2147483647) → Unknown error 2147483647
/* test_strerror_not_threadsafe */
strerror(200) → Unknown error 200
strerror(201) → Unknown error 201
strerror(2147483647) → Unknown error 2147483647
strerror(200), strerror(201) → 0x555b64b733e0, 0x555b64b73400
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

<a id="on-546"></a>

## 546. test-escape · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-escape
```

<details>
<summary>Command output · exit 0 · escaped or normalized</summary>

[Full output (.gz)](../output/x86_64-on-546.log.gz)

```text
/* test_decescape */
decescape("(null)") → "" (expected: "")
decescape("foo") → "foo" (expected: "foo")
decescape("foo") → "\102oo" (expected: "\102oo")
decescape("foo") → "f\111\111" (expected: "f\111\111")
decescape("go"bb\ledyg\x03ook
") → "go\034bb\092ledyg\003ook\013\010" (expected: "go\034bb\092ledyg\003ook\013\010")
decescape("\xff\xfff") → "\092x\102\102\255\102" (expected: "\092x\102\102\255\102")
decescape("all") → "\097\108\108" (expected: "\097\108\108")
/* test_octescape */
octescape("(null)") → "" (expected: "")
octescape("") → "" (expected: "")
octescape("foo") → "foo" (expected: "foo")
octescape(""\"") → "\042\134\042" (expected: "\042\134\042")
octescape("S\x8b\x92") → "S\213\222" (expected: "S\213\222")
/* test_quote_command_line */
true true
true "with a space"
true "with a 'quote'"
true "with a \"quote\""
true "\$dollar"
/* test_shell_maybe_quote */
[] → [] ()
[] → [""] ("")
[] → [] ()
[] → [""] ("")
[\] → ["\\"] ("\\")
[\] → [$'\\'] ($'\\')
["] → ["\""] ("\"")
["] → [$'"'] ($'"')
[foobar] → [foobar] (foobar)
[foobar] → [foobar] (foobar)
[foo bar] → ["foo bar"] ("foo bar")
[foo bar] → [$'foo bar'] ($'foo bar')
[foo	bar] → ["foo\tbar"] ("foo\tbar")
[foo	bar] → [$'foo\tbar'] ($'foo\tbar')
[foo
bar] → ["foo\nbar"] ("foo\nbar")
[foo
bar] → [$'foo\nbar'] ($'foo\nbar')
[foo "bar" waldo] → ["foo \"bar\" waldo"] ("foo \"bar\" waldo")
[foo "bar" waldo] → [$'foo "bar" waldo'] ($'foo "bar" waldo')
[foo$bar] → ["foo\$bar"] ("foo\$bar")
[foo$bar] → ["foo\$bar"] ("foo\$bar")
[foo$bar] → [$'foo$bar'] ($'foo$bar')
[foo$bar] → [$'foo$bar'] ($'foo$bar')
[foo!bar] → ["foo!bar"] ("foo!bar")
[foo!bar] → [$'foo!bar'] ($'foo!bar')
[a
b\x01] → ["a\nb\001"] ("a\nb\001")
[a
b\x01] → [$'a\nb\001'] ($'a\nb\001')
[głąb] → [głąb] (głąb)
[głąb] → [głąb] (głąb)
[głąb\x02\x03] → ["głąb\002\003"] ("głąb\002\003")
[głąb\x02\x03] → [$'głąb\002\003'] ($'głąb\002\003')
[głąb\x02\x03rząd] → ["głąb\002\003rząd"] ("głąb\002\003rząd")
[głąb\x02\x03rząd] → [$'głąb\002\003rząd'] ($'głąb\002\003rząd')
[\xa8\xe8] → ["\250\350"] ("\250\350")
[\xa8\xe8] → [$'\250\350'] ($'\250\350')
/* test_shell_escape */
 →  (expected )
\ → \\ (expected \\)
foobar → foobar (expected foobar)
foobar → f\o\obar (expected f\o\obar)
foo:bar,baz → foo\:bar\,baz (expected foo\:bar\,baz)
foo
bar
baz → foo\nbar\nbaz (expected foo\nbar\nbaz)
/* test_cunescape */
/* test_xescape_full_ellipsis */
/* test_xescape_full */
/* test_xescape_full_one */
00: <>
00: <>
01: <.>
01: <.>
02: <..>
02: <..>
03: <...>
03: <...>
04: <a...>
04: <a...>
05: <a...>
05: <a...>
06: <a...>
06: <a...>
07: <a...>
07: <a...>
08: <a\x62...>
08: <a\x62...>
09: <a\x62c...>
09: <a\x62c...>
10: <a\x62c...>
10: <a\x62c...>
11: <a\x62c...>
11: <a\x62c...>
12: <a\x62c...>
12: <a\x62c...>
13: <a\x62c\x5c...>
13: <a\x62c\x5c...>
14: <a\x62c\x5c"...>
14: <a\x62c\x5c"...>
15: <a\x62c\x5c"...>
15: <a\x62c\x5c"...>
16: <a\x62c\x5c"...>
16: <a\x62c\x5c"...>
17: <a\x62c\x5c"...>
17: <a\x62c\x5c"...>
18: <a\x62c\x5c"\x08...>
18: <a\x62c\x5c"\x08...>
19: <a\x62c\x5c"\x08...>
19: <a\x62c\x5c"\x08...>
20: <a\x62c\x5c"\x08...>
20: <a\x62c\x5c"\x08...>
21: <a\x62c\x5c"\x08...>
21: <a\x62c\x5c"\x08...>
22: <a\x62c\x5c"\x08\x0c...>
22: <a\x62c\x5c"\x08\x0c...>
23: <a\x62c\x5c"\x08\x0c...>
23: <a\x62c\x5c"\x08\x0c...>
24: <a\x62c\x5c"\x08\x0c...>
24: <a\x62c\x5c"\x08\x0c...>
25: <a\x62c\x5c"\x08\x0c...>
25: <a\x62c\x5c"\x08\x0c...>
26: <a\x62c\x5c"\x08\x0c\x0a...>
26: <a\x62c\x5c"\x08\x0c\x0a...>
27: <a\x62c\x5c"\x08\x0c\x0a...>
27: <a\x62c\x5c"\x08\x0c\x0a...>
28: <a\x62c\x5c"\x08\x0c\x0a...>
28: <a\x62c\x5c"\x08\x0c\x0a...>
29: <a\x62c\x5c"\x08\x0c\x0a...>
29: <a\x62c\x5c"\x08\x0c\x0a...>
30: <a\x62c\x5c"\x08\x0c\x0a\x0d...>
30: <a\x62c\x5c"\x08\x0c\x0a\x0d...>
31: <a\x62c\x5c"\x08\x0c\x0a\x0d...>
31: <a\x62c\x5c"\x08\x0c\x0a\x0d...>
32: <a\x62c\x5c"\x08\x0c\x0a\x0d...>
32: <a\x62c\x5c"\x08\x0c\x0a\x0d...>
33: <a\x62c\x5c"\x08\x0c\x0a\x0d...>
33: <a\x62c\x5c"\x08\x0c\x0a\x0d...>
34: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09...>
34: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09...>
35: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09...>
35: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09...>
36: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09...>
36: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09...>
37: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09...>
37: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09...>
38: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b...>
38: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b...>
39: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b...>
39: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b...>
40: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b...>
40: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b...>
41: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b...>
41: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b...>
42: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07...>
42: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07...>
43: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07...>
43: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07...>
44: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07...>
44: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07...>
45: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07...>
45: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07...>
46: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03...>
46: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03...>
47: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03...>
47: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03...>
48: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03...>
48: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03...>
49: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03...>
49: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03...>
50: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03\x7f...>
50: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03\x7f...>
51: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03\x7f...>
51: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03\x7f...>
52: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03\x7f...>
52: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03\x7f...>
53: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03\x7f...>
53: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03\x7f...>
54: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03\x7f\x9c...>
54: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03\x7f\x9c...>
55: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03\x7f\x9c\xcb>
55: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03\x7f\x9c...>
56: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03\x7f\x9c\xcb>
56: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03\x7f\x9c...>
57: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03\x7f\x9c\xcb>
57: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03\x7f\x9c...>
58: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03\x7f\x9c\xcb>
58: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03\x7f\x9c\xcb...>
59: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03\x7f\x9c\xcb>
59: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03\x7f\x9c\xcb...>
/* test_xescape_full_one */
00: <>
00: <>
01: <.>
01: <.>
02: <..>
02: <..>
03: <...>
03: <...>
04: <a...>
04: <a...>
05: <a...>
05: <a...>
06: <a...>
06: <a...>
07: <a...>
07: <a...>
08: <a\x62...>
08: <a\x62...>
09: <a\x62c...>
09: <a\x62c...>
10: <a\x62c...>
10: <a\x62c...>
11: <a\x62c...>
11: <a\x62c...>
12: <a\x62c...>
12: <a\x62c...>
13: <a\x62c\x5c...>
13: <a\x62c\x5c...>
14: <a\x62c\x5c"...>
14: <a\x62c\x5c"...>
15: <a\x62c\x5c"...>
15: <a\x62c\x5c"...>
16: <a\x62c\x5c"...>
16: <a\x62c\x5c"...>
17: <a\x62c\x5c"...>
17: <a\x62c\x5c"...>
18: <a\x62c\x5c"\x08...>
18: <a\x62c\x5c"\x08...>
19: <a\x62c\x5c"\x08...>
19: <a\x62c\x5c"\x08...>
20: <a\x62c\x5c"\x08...>
20: <a\x62c\x5c"\x08...>
21: <a\x62c\x5c"\x08...>
21: <a\x62c\x5c"\x08...>
22: <a\x62c\x5c"\x08\x0c...>
22: <a\x62c\x5c"\x08\x0c...>
23: <a\x62c\x5c"\x08\x0c...>
23: <a\x62c\x5c"\x08\x0c...>
24: <a\x62c\x5c"\x08\x0c...>
24: <a\x62c\x5c"\x08\x0c...>
25: <a\x62c\x5c"\x08\x0c...>
25: <a\x62c\x5c"\x08\x0c...>
26: <a\x62c\x5c"\x08\x0c\x0a...>
26: <a\x62c\x5c"\x08\x0c\x0a...>
27: <a\x62c\x5c"\x08\x0c\x0a...>
27: <a\x62c\x5c"\x08\x0c\x0a...>
28: <a\x62c\x5c"\x08\x0c\x0a...>
28: <a\x62c\x5c"\x08\x0c\x0a...>
29: <a\x62c\x5c"\x08\x0c\x0a...>
29: <a\x62c\x5c"\x08\x0c\x0a...>
30: <a\x62c\x5c"\x08\x0c\x0a\x0d...>
30: <a\x62c\x5c"\x08\x0c\x0a\x0d...>
31: <a\x62c\x5c"\x08\x0c\x0a\x0d...>
31: <a\x62c\x5c"\x08\x0c\x0a\x0d...>
32: <a\x62c\x5c"\x08\x0c\x0a\x0d...>
32: <a\x62c\x5c"\x08\x0c\x0a\x0d...>
33: <a\x62c\x5c"\x08\x0c\x0a\x0d...>
33: <a\x62c\x5c"\x08\x0c\x0a\x0d...>
34: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09...>
34: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09...>
35: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09...>
35: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09...>
36: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09...>
36: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09...>
37: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09...>
37: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09...>
38: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b...>
38: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b...>
39: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b...>
39: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b...>
40: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b...>
40: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b...>
41: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b...>
41: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b...>
42: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07...>
42: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07...>
43: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07...>
43: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07...>
44: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07...>
44: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07...>
45: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x0...>
45: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07...>
46: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03\x7f\x9c\xcb>
46: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03...>
47: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03\x7f\x9c\xcb>
47: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03\x7f...>
48: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03\x7f\x9c\xcb>
48: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03\x7f\x9c...>
49: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03\x7f\x9c\xcb>
49: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03\x7f\x9c\xcb...>
50: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03\x7f\x9c\xcb>
50: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03\x7f\x9c\xcb...>
51: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03\x7f\x9c\xcb>
51: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03\x7f\x9c\xcb...>
52: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03\x7f\x9c\xcb>
52: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03\x7f\x9c\xcb...>
53: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03\x7f\x9c\xcb>
53: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03\x7f\x9c\xcb...>
54: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03\x7f\x9c\xcb>
54: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03\x7f\x9c\xcb...>
55: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03\x7f\x9c\xcb>
55: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03\x7f\x9c\xcb...>
56: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03\x7f\x9c\xcb>
56: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03\x7f\x9c\xcb...>
57: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03\x7f\x9c\xcb>
57: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03\x7f\x9c\xcb...>
58: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03\x7f\x9c\xcb>
58: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03\x7f\x9c\xcb...>
59: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03\x7f\x9c\xcb>
59: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03\x7f\x9c\xcb...>
/* test_xescape */
/* test_cescape */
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

<a id="on-547"></a>

## 547. test-ether-addr-util · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-ether-addr-util
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_parse_hw_addr */
/* test_HW_ADDR_TO_STRING */
null: 00:00:00:00:00:00
null×2: 00:00:00:00:00:00, 00:00:00:00:00:00
null×3: 00:00:00:00:00:00, 00:00:00:00:00:00, 00:00:00:00:00:00
infiniband: 01:02:03:04:05:06:07:08:09:0a:0b:0c:0d:0e:0f:10:11:12:13:14
infiniband×3: 00:00:00:00:00:00:00:00:00:00:00:00:00:00:00:00:00:00:00:00
              01:02:03:04:05:06:07:08:09:0a:0b:0c:0d:0e:0f:10:11:12:13:14
              00:00:00:00:00:00:00:00:00:00:00:00:00:00:00:00:00:00:00:00
joint: 00:00:00:00:00:00, 00:00:00:00:00:00
/* test_ether_addr_helpers */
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

<a id="on-548"></a>

## 548. test-event · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-event
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_child_autoreap_ebusy */
Successfully forked off '(child-autoreaping-ebusy)' as PID 390.
/* test_defer_fair_scheduling */
/* test_exit_on_idle_no_sources */
/* test_exit_on_idle */
/* test_child_pidfd_wnowait */
/* test_child_wnowait */
/* test_ratelimit_expire_with_pending */
Event source 0x560264101de0 (n/a) entered rate limit state.
Event source 0x560264101de0 (n/a) left rate limit state.
/* test_defer_add_post */
/* test_leave_ratelimit */
Event source 0x560264101de0 (n/a) entered rate limit state.
Event source 0x560264101de0 (n/a) left rate limit state.
/* test_sd_event_source_set_io_fd */
/* test_fork */
Successfully forked off '(bus-fork-test)' as PID 393.
Skipping PR_SET_MM, as we don't have privileges.
'(bus-fork-test)' succeeded.
/* test_inotify_issue_38265 */
Running event loop cycle 1 to process inotify events...
Inotify event: mask=0x100 name=hoge
Running event loop cycle 2 to process inotify events...
Running event loop cycle 3 to process inotify events...
Running event loop cycle 4 to process inotify events...
/* test_inotify_process_buffered_data */
/* test_inotify_self_destroy */
/* test_simple_timeout */
/* test_ratelimit */
slow loop iteration 0
slow loop iteration 1
slow loop iteration 2
slow loop iteration 3
slow loop iteration 4
slow loop iteration 5
slow loop iteration 6
slow loop iteration 7
slow loop iteration 8
slow loop iteration 9
ratelimit_io_handler: called 10 times, event source not ratelimited
fast event loop iteration 0
fast event loop iteration 1
fast event loop iteration 2
fast event loop iteration 3
fast event loop iteration 4
fast event loop iteration 5
Event source 0x560264101de0 (test-ratelimit-io) entered rate limit state.
fast event loop iteration 6
Event source 0x560264101de0 (test-ratelimit-io) left rate limit state.
fast event loop iteration 7
fast event loop iteration 8
fast event loop iteration 9
ratelimit_io_handler: called 9 times, event source got ratelimited
Event source 0x560264101de0 (n/a) entered rate limit state.
ratelimit_time_handler: called 10 times, event source got ratelimited
Event source 0x560264101de0 (n/a) left rate limit state.
Event source 0x560264101de0 (n/a) entered rate limit state.
ratelimit_time_handler: called 10 more times, event source got ratelimited
Event source 0x560264101de0 (n/a) left rate limit state.
/* test_pidfd */
got pidfd on p
/* test_inotify */
/* test_inotify_one(100) */
inotify-handler for /tmp/test-inotify-FIsuwX <1>: create on sub
inotify-handler for /tmp/test-inotify-FIsuwX <0>: create on sub
inotify-handler for /tmp/test-inotify-FIsuwX <1>: delete of sub
delete-self-handler for /tmp/test-inotify-FIsuwX/sub: delete-self
delete-self-handler for /tmp/test-inotify-FIsuwX/sub: ignore
inotify-handler for /tmp/test-inotify-FIsuwX <2>: create on sub
/* test_inotify_one(33000) */
inotify-handler for /tmp/test-inotify-E3kvrv <1>: create on sub
inotify-handler for /tmp/test-inotify-E3kvrv <0>: create on sub
inotify-handler for /tmp/test-inotify-E3kvrv <1>: overflow
delete-self-handler for /tmp/test-inotify-E3kvrv/sub: overflow
inotify-handler for /tmp/test-inotify-E3kvrv <0>: overflow
inotify-handler for /tmp/test-inotify-E3kvrv <2>: create on sub
inotify-handler for /tmp/test-inotify-E3kvrv <2>: overflow
/* test_rtqueue */
/* test_sd_event_now */
/* test_basic */
got IO on d
got IO on d
preparing c
preparing a
got IO on b
preparing c
preparing a
got timer on c
preparing a
got IO on a
preparing c
got timer on c
got post handler
got defer on d
got post handler
got signal on e
got post handler
got child on f
got quit handler on g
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

<a id="on-549"></a>

## 549. test-event-future · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-event-future
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_sd_event_run_timer */
run-suspend-timer: Scheduling fiber
run-suspend-timer: Fiber suspended execution
run-suspend-timer: Scheduling fiber
run-suspend-timer: Fiber finished executing
/* test_sd_event_run_loop */
run-suspend-loop: Scheduling fiber
run-suspend-loop: Fiber suspended execution
run-suspend-loop: Scheduling fiber
run-suspend-loop: Fiber suspended execution
run-suspend-loop: Scheduling fiber
run-suspend-loop: Fiber suspended execution
run-suspend-loop: Scheduling fiber
run-suspend-loop: Fiber suspended execution
run-suspend-loop: Scheduling fiber
run-suspend-loop: Fiber suspended execution
run-suspend-loop: Scheduling fiber
run-suspend-loop: Fiber finished executing
/* test_sd_event_run_io */
run-suspend-io: Scheduling fiber
run-suspend-io: Fiber suspended execution
run-suspend-io: Scheduling fiber
run-suspend-io: Fiber finished executing
/* test_sd_event_run_immediate */
run-suspend-immediate: Scheduling fiber
run-suspend-immediate: Fiber finished executing
/* test_sd_event_run_zero_timeout */
run-suspend-zero: Scheduling fiber
run-suspend-zero: Fiber finished executing
/* test_sd_event_run_fiber_timeout */
event-timeout: Scheduling fiber
event-timeout: Fiber suspended execution
event-timeout: Scheduling fiber
event-timeout: Fiber finished executing
/* test_sd_event_loop_fiber */
event-runner: Scheduling fiber
event-runner: Fiber suspended execution
event-runner: Scheduling fiber
event-runner: Fiber suspended execution
event-runner: Scheduling fiber
event-runner: Fiber suspended execution
event-runner: Scheduling fiber
event-runner: Fiber finished executing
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

<a id="on-550"></a>

## 550. test-exec-directory · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-exec-directory
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_executor_directory_roundtrip */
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

<a id="on-551"></a>

## 551. test-exec-util · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-exec-util
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_exec_command_flags_to_strv */
/* test_exec_command_flags_from_strv */
/* test_error_catching */
Successfully forked off '(test_error_catching)' as PID 400.
Skipping PR_SET_MM, as we don't have privileges.
About to execute /tmp/test-exec-util.X31AoEw/10-foo
Successfully forked off '(exec-inner)' as PID 401.
a
b
c
'/tmp/test-exec-util.X31AoEw/10-foo' succeeded.
About to execute /tmp/test-exec-util.X31AoEw/20-bar
Successfully forked off '(exec-inner)' as PID 402.
'/tmp/test-exec-util.X31AoEw/20-bar' failed with exit status 42.
/tmp/test-exec-util.X31AoEw/20-bar failed with exit status 42.
'(test_error_catching)' failed with exit status 42.
/* test_environment_gathering */
Serializing test_environment_gathering to memfd.
Successfully forked off '(test_environment_gathering)' as PID 403.
Skipping PR_SET_MM, as we don't have privileges.
Serializing 10-foo to memfd.
About to execute /tmp/test-exec-util.XNl9tDN/10-foo
Successfully forked off '(exec-inner)' as PID 404.
'/tmp/test-exec-util.XNl9tDN/10-foo' succeeded.
Serializing 20-bar to memfd.
About to execute /tmp/test-exec-util.XNl9tDN/20-bar
Successfully forked off '(exec-inner)' as PID 405.
'/tmp/test-exec-util.XNl9tDN/20-bar' succeeded.
Serializing 30-last to memfd.
About to execute /tmp/test-exec-util.XNl9tDN/30-last
Successfully forked off '(exec-inner)' as PID 406.
'/tmp/test-exec-util.XNl9tDN/30-last' succeeded.
Invalid variable assignment "unset A=...", ignoring.
Invalid variable assignment "A B=...", ignoring.
'(test_environment_gathering)' succeeded.
got env: "A=22:23:24"
got env: "B=12"
got env: "C=001"
got env: "PATH=no-sh-built-in-path:/no/such/file"
Serializing test_environment_gathering to memfd.
Successfully forked off '(test_environment_gathering)' as PID 407.
Skipping PR_SET_MM, as we don't have privileges.
Serializing 10-foo to memfd.
About to execute /tmp/test-exec-util.XNl9tDN/10-foo
Successfully forked off '(exec-inner)' as PID 408.
'/tmp/test-exec-util.XNl9tDN/10-foo' succeeded.
Serializing 20-bar to memfd.
About to execute /tmp/test-exec-util.XNl9tDN/20-bar
Successfully forked off '(exec-inner)' as PID 409.
'/tmp/test-exec-util.XNl9tDN/20-bar' succeeded.
Serializing 30-last to memfd.
About to execute /tmp/test-exec-util.XNl9tDN/30-last
Successfully forked off '(exec-inner)' as PID 410.
'/tmp/test-exec-util.XNl9tDN/30-last' succeeded.
Invalid variable assignment "unset A=...", ignoring.
Invalid variable assignment "A B=...", ignoring.
'(test_environment_gathering)' succeeded.
got env: "PATH=/usr/local/bin:/usr/bin:/no/such/file"
got env: "A=22:23:24"
got env: "B=12"
got env: "C=001"
/* test_stdout_gathering */
Serializing test_stdout_gathering to memfd.
Successfully forked off '(test_stdout_gathering)' as PID 411.
Skipping PR_SET_MM, as we don't have privileges.
Serializing 10-foo to memfd.
About to execute /tmp/test-exec-util.XFCD7zD/10-foo
Successfully forked off '(exec-inner)' as PID 412.
'/tmp/test-exec-util.XFCD7zD/10-foo' succeeded.
Serializing 20-bar to memfd.
About to execute /tmp/test-exec-util.XFCD7zD/20-bar
Successfully forked off '(exec-inner)' as PID 413.
'/tmp/test-exec-util.XFCD7zD/20-bar' succeeded.
Serializing 30-last to memfd.
About to execute /tmp/test-exec-util.XFCD7zD/30-last
Successfully forked off '(exec-inner)' as PID 414.
'/tmp/test-exec-util.XFCD7zD/30-last' succeeded.
'(test_stdout_gathering)' succeeded.
got: a
b
c
d
/* test_execution_order */
/* test_execution_order >>/tmp/test-exec-util-hi.XtQXFwC/output */
File '/tmp/test-exec-util-hi.XtQXFwC/10-masked' is a mask (symlink to /dev/null).
Skipping overridden file '/tmp/test-exec-util-lo.Xy0Sew9/30-override'.
File '/tmp/test-exec-util-lo.Xy0Sew9/10-masked' is masked by previous entry.
Serializing test_execution_order to memfd.
Successfully forked off '(test_execution_order)' as PID 416.
Skipping PR_SET_MM, as we don't have privileges.
Serializing 30-override to memfd.
About to execute /tmp/test-exec-util-hi.XtQXFwC/30-override
Successfully forked off '(exec-inner)' as PID 417.
'/tmp/test-exec-util-hi.XtQXFwC/30-override' succeeded.
Serializing 80-foo to memfd.
About to execute /tmp/test-exec-util-hi.XtQXFwC/80-foo
Successfully forked off '(exec-inner)' as PID 419.
'/tmp/test-exec-util-hi.XtQXFwC/80-foo' succeeded.
Serializing 90-bar to memfd.
About to execute /tmp/test-exec-util-lo.Xy0Sew9/90-bar
Successfully forked off '(exec-inner)' as PID 421.
'/tmp/test-exec-util-lo.Xy0Sew9/90-bar' succeeded.
Serializing last to memfd.
About to execute /tmp/test-exec-util-lo.Xy0Sew9/last
Successfully forked off '(exec-inner)' as PID 423.
'/tmp/test-exec-util-lo.Xy0Sew9/last' succeeded.
'(test_execution_order)' succeeded.
/* test_execute_directory */
/* test_execute_directory_one (gathering stdout) */
File '/tmp/test-exec-util.hi.XLTwrUl/masked' is a mask (symlink to /dev/null).
File '/tmp/test-exec-util.hi.XLTwrUl/masked2' is a mask (an empty file).
File '/tmp/test-exec-util.hi.XLTwrUl/masked2e' is a mask (an empty file).
Skipping overridden file '/tmp/test-exec-util.lo.XDyQ8ZE/overridden'.
File '/tmp/test-exec-util.lo.XDyQ8ZE/masked' is masked by previous entry.
File '/tmp/test-exec-util.lo.XDyQ8ZE/masked2' is masked by previous entry.
File '/tmp/test-exec-util.lo.XDyQ8ZE/masked2e' is masked by previous entry.
File '/tmp/test-exec-util.lo.XDyQ8ZE/useless' is a mask (an empty file).
Serializing test to memfd.
Successfully forked off '(test)' as PID 425.
Skipping PR_SET_MM, as we don't have privileges.
Serializing overridden to memfd.
About to execute /tmp/test-exec-util.hi.XLTwrUl/overridden
Successfully forked off '(exec-inner)' as PID 426.
'/tmp/test-exec-util.hi.XLTwrUl/overridden' succeeded.
Serializing script to memfd.
About to execute /tmp/test-exec-util.lo.XDyQ8ZE/script
Successfully forked off '(exec-inner)' as PID 427.
'/tmp/test-exec-util.lo.XDyQ8ZE/script' succeeded.
Serializing script2 to memfd.
About to execute /tmp/test-exec-util.hi.XLTwrUl/script2
Successfully forked off '(exec-inner)' as PID 430.
'/tmp/test-exec-util.hi.XLTwrUl/script2' succeeded.
'(test)' succeeded.
/* test_execute_directory_one (asynchronous) */
File '/tmp/test-exec-util.hi.XqBv5fT/masked' is a mask (symlink to /dev/null).
File '/tmp/test-exec-util.hi.XqBv5fT/masked2' is a mask (an empty file).
File '/tmp/test-exec-util.hi.XqBv5fT/masked2e' is a mask (an empty file).
Skipping overridden file '/tmp/test-exec-util.lo.XfMCr8G/overridden'.
File '/tmp/test-exec-util.lo.XfMCr8G/masked' is masked by previous entry.
File '/tmp/test-exec-util.lo.XfMCr8G/masked2' is masked by previous entry.
File '/tmp/test-exec-util.lo.XfMCr8G/masked2e' is masked by previous entry.
File '/tmp/test-exec-util.lo.XfMCr8G/useless' is a mask (an empty file).
Successfully forked off '(test)' as PID 433.
Skipping PR_SET_MM, as we don't have privileges.
About to execute /tmp/test-exec-util.hi.XqBv5fT/overridden
Successfully forked off '(exec-inner)' as PID 434.
About to execute /tmp/test-exec-util.lo.XfMCr8G/script
Successfully forked off '(exec-inner)' as PID 435.
About to execute /tmp/test-exec-util.hi.XqBv5fT/script2
Successfully forked off '(exec-inner)' as PID 436.
shell-init: error retrieving current directory: getcwd: cannot access parent directories: No such file or directory
Executing /tmp/test-exec-util.hi.XqBv5fT/overridden
shell-init: error retrieving current directory: getcwd: cannot access parent directories: No such file or directory
Executing /tmp/test-exec-util.hi.XqBv5fT/script2
shell-init: error retrieving current directory: getcwd: cannot access parent directories: No such file or directory
Executing /tmp/test-exec-util.lo.XfMCr8G/script
job-working-directory: error retrieving current directory: getcwd: cannot access parent directories: No such file or directory
'/tmp/test-exec-util.hi.XqBv5fT/overridden' succeeded.
job-working-directory: error retrieving current directory: getcwd: cannot access parent directories: No such file or directory
'/tmp/test-exec-util.hi.XqBv5fT/script2' succeeded.
'/tmp/test-exec-util.lo.XfMCr8G/script' succeeded.
'(test)' succeeded.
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

<a id="on-553"></a>

## 553. test-execve · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-execve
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

<a id="on-554"></a>

## 554. test-exit-status · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-exit-status
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_exit_status_NUMA_POLICY */
/* test_exit_status_from_string */
/* test_exit_status_to_string */
-1: -
0: SUCCESS (libc)
1: FAILURE (libc)
2: INVALIDARGUMENT (LSB)
3: NOTIMPLEMENTED (LSB)
4: NOPERMISSION (LSB)
5: NOTINSTALLED (LSB)
6: NOTCONFIGURED (LSB)
7: NOTRUNNING (LSB)
8: -
9: -
10: -
11: -
12: -
13: -
14: -
15: -
16: -
17: -
18: -
19: -
20: -
21: -
22: -
23: -
24: -
25: -
26: -
27: -
28: -
29: -
30: -
31: -
32: -
33: -
34: -
35: -
36: -
37: -
38: -
39: -
40: -
41: -
42: -
43: -
44: -
45: -
46: -
47: -
48: -
49: -
50: -
51: -
52: -
53: -
54: -
55: -
56: -
57: -
58: -
59: -
60: -
61: -
62: -
63: -
64: USAGE (BSD)
65: DATAERR (BSD)
66: NOINPUT (BSD)
67: NOUSER (BSD)
68: NOHOST (BSD)
69: UNAVAILABLE (BSD)
70: SOFTWARE (BSD)
71: OSERR (BSD)
72: OSFILE (BSD)
73: CANTCREAT (BSD)
74: IOERR (BSD)
75: TEMPFAIL (BSD)
76: PROTOCOL (BSD)
77: NOPERM (BSD)
78: CONFIG (BSD)
79: -
80: -
81: -
82: -
83: -
84: -
85: -
86: -
87: -
88: -
89: -
90: -
91: -
92: -
93: -
94: -
95: -
96: -
97: -
98: -
99: -
100: -
101: -
102: -
103: -
104: -
105: -
106: -
107: -
108: -
109: -
110: -
111: -
112: -
113: -
114: -
115: -
116: -
117: -
118: -
119: -
120: -
121: -
122: -
123: -
124: -
125: -
126: -
127: -
128: -
129: -
130: -
131: -
132: -
133: -
134: -
135: -
136: -
137: -
138: -
139: -
140: -
141: -
142: -
143: -
144: -
145: -
146: -
147: -
148: -
149: -
150: -
151: -
152: -
153: -
154: -
155: -
156: -
157: -
158: -
159: -
160: -
161: -
162: -
163: -
164: -
165: -
166: -
167: -
168: -
169: -
170: -
171: -
172: -
173: -
174: -
175: -
176: -
177: -
178: -
179: -
180: -
181: -
182: -
183: -
184: -
185: -
186: -
187: -
188: -
189: -
190: -
191: -
192: -
193: -
194: -
195: -
196: -
197: -
198: -
199: -
200: CHDIR (systemd)
201: NICE (systemd)
202: FDS (systemd)
203: EXEC (systemd)
204: MEMORY (systemd)
205: LIMITS (systemd)
206: OOM_ADJUST (systemd)
207: SIGNAL_MASK (systemd)
208: STDIN (systemd)
209: STDOUT (systemd)
210: CHROOT (systemd)
211: IOPRIO (systemd)
212: TIMERSLACK (systemd)
213: SECUREBITS (systemd)
214: SETSCHEDULER (systemd)
215: CPUAFFINITY (systemd)
216: GROUP (systemd)
217: USER (systemd)
218: CAPABILITIES (systemd)
219: CGROUP (systemd)
220: SETSID (systemd)
221: CONFIRM (systemd)
222: STDERR (systemd)
223: -
224: PAM (systemd)
225: NETWORK (systemd)
226: NAMESPACE (systemd)
227: NO_NEW_PRIVILEGES (systemd)
228: SECCOMP (systemd)
229: SELINUX_CONTEXT (systemd)
230: PERSONALITY (systemd)
231: APPARMOR (systemd)
232: ADDRESS_FAMILIES (systemd)
233: RUNTIME_DIRECTORY (systemd)
234: -
235: CHOWN (systemd)
236: SMACK_PROCESS_LABEL (systemd)
237: KEYRING (systemd)
238: STATE_DIRECTORY (systemd)
239: CACHE_DIRECTORY (systemd)
240: LOGS_DIRECTORY (systemd)
241: CONFIGURATION_DIRECTORY (systemd)
242: NUMA_POLICY (systemd)
243: CREDENTIALS (systemd)
244: BPF (systemd)
245: KSM (systemd)
246: MEMORY_THP (systemd)
247: -
248: -
249: -
250: -
251: -
252: -
253: -
254: -
255: EXCEPTION (systemd)
256: -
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

<a id="on-555"></a>

## 555. test-extract-word · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-extract-word
```

<details>
<summary>Command output · exit 0 · escaped or normalized</summary>

[Full output (.gz)](../output/x86_64-on-555.log.gz)

```text
/* test_extract_many_words */
/* test_extract_first_word_and_warn */
fake:1: Unbalanced quoting, ignoring: """
fake:1: Unbalanced quoting, ignoring: "'"
fake:1: Unbalanced quoting, ignoring: "'fooo"
fake:1: Ignoring unknown escape sequences: "fooo\"
fake:1: Ignoring unknown escape sequences: "fooo\"
fake:1: Unbalanced quoting, ignoring: ""foo\"
fake:1: Unbalanced quoting, ignoring: ""foo\"
fake:1: Ignoring unknown escape sequences: "fooo\ bar"
fake:1: Ignoring unknown escape sequences: "\w+@\K[\d.]+"
fake:1: Ignoring unknown escape sequences: "\w+\x08"
/* test_extract_first_word */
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

<a id="on-556"></a>

## 556. test-fd-util · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-fd-util
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_fd_is_writable */
Assertion 'fd >= 0' failed at src/basic/fd-util.c:988, function fd_is_writable(). Aborting.
/* test_fd_vet_accmode */
/* test_fd_get_path */
/* test_fds_inode_and_mount_same */
/* test_path_is_root_at */
Failed to acquire mount namespace: Operation not permitted
test-fd-util: Failed to detach mount namespace, skipping tests: Operation not permitted
/* test_dir_fd_is_root */
Failed to acquire mount namespace: Operation not permitted
test-fd-util: Failed to detach mount namespace, skipping tests: Operation not permitted
/* test_take_fd */
/* test_fd_reopen_condition */
/* test_fd_dup_or_reopen_stdio_nonblock */
/* test_fd_reopen */
/* test_format_proc_fd_path */
/* test_close_all_fds */
Successfully forked off '(caf-plain)' as PID 447.
Skipping PR_SET_MM, as we don't have privileges.
'(caf-plain)' succeeded.
Successfully forked off '(caf-nomalloc)' as PID 448.
Skipping PR_SET_MM, as we don't have privileges.
'(caf-nomalloc)' succeeded.
Successfully forked off '(caf-frugal)' as PID 449.
Skipping PR_SET_MM, as we don't have privileges.
'(caf-frugal)' succeeded.
/* test_read_nr_open */
nr-open: 2147483584
/* test_rearrange_stdio */
Successfully forked off 'rearrange' as PID 450.
Skipping PR_SET_MM, as we don't have privileges.
'rearrange' succeeded.
/* test_fd_move_above_stdio */
/* test_open_serialization_file */
Serializing test to memfd.
/* test_open_serialization_fd */
Serializing test to memfd.
/* test_same_fd */
/* test_fd_validate */
/* test_close_nointr */
/* test_close_many */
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

<a id="on-557"></a>

## 557. test-fdset · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-fdset
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_fdset_new_array */
/* test_fdset_steal_first */
/* test_fdset_isempty */
/* test_fdset_iterate */
/* test_fdset_remove */
/* test_fdset_close_others */
/* test_fdset_cloexec */
/* test_fdset_put_dup */
/* test_fdset_new_fill */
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

<a id="on-558"></a>

## 558. test-fiber · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-fiber
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_fiber_stack_guard */
Successfully forked off '(stack-overflow)' as PID 453.
Skipping PR_SET_MM, as we don't have privileges.
overflow: Scheduling fiber
/* test_fiber_log_context_per_fiber */
log-waiter: Scheduling fiber
log-waiter: Fiber suspended execution
log-peer: Scheduling fiber
log-peer: Fiber finished executing
log-waiter: Scheduling fiber
log-waiter: Fiber finished executing
/* test_fiber_signal_mask_is_per_thread */
sigmask-waiter: Scheduling fiber
sigmask-waiter: Fiber suspended execution
sigmask-peer: Scheduling fiber
sigmask-peer: Fiber finished executing
sigmask-waiter: Scheduling fiber
sigmask-waiter: Fiber finished executing
/* test_fiber_timeout_nested */
nested-timeout: Scheduling fiber
nested-timeout: Fiber suspended execution
nested-timeout: Scheduling fiber
nested-timeout: Fiber suspended execution
nested-timeout: Scheduling fiber
nested-timeout: Fiber finished executing
/* test_fiber_with_timeout_block */
with-timeout: Scheduling fiber
with-timeout: Fiber suspended execution
with-timeout: Scheduling fiber
with-timeout: Fiber failed with error: Timer expired
/* test_fiber_timeout_infinite_no_op */
infinite: Scheduling fiber
infinite: Fiber suspended execution
infinite: Scheduling fiber
infinite: Fiber finished executing
/* test_fiber_timeout_sleep_in_time */
in-time: Scheduling fiber
in-time: Fiber suspended execution
in-time: Scheduling fiber
in-time: Fiber finished executing
/* test_fiber_timeout_suspend_expires */
timeout-suspend: Scheduling fiber
timeout-suspend: Fiber suspended execution
timeout-suspend: Scheduling fiber
timeout-suspend: Fiber failed with error: Timer expired
/* test_fiber_floating_toggle */
floating-toggle: Scheduling fiber
floating-toggle: Fiber yielded execution
floating-toggle: Scheduling fiber
floating-toggle: Fiber finished executing
/* test_fiber_floating_callback_drops_ref */
floating-cb: Scheduling fiber
floating-cb: Fiber yielded execution
floating-cb: Scheduling fiber
floating-cb: Fiber finished executing
/* test_fiber_floating */
floating: Scheduling fiber
floating: Fiber yielded execution
floating: Scheduling fiber
floating: Fiber finished executing
/* test_fiber_priority_get */
priority-check: Scheduling fiber
priority-check: Fiber suspended execution
priority-check: Scheduling fiber
priority-check: Fiber finished executing
/* test_nested_fiber_cleanup */
outer: Scheduling fiber
outer: Fiber yielded execution
nested: Scheduling fiber
nested: Fiber suspended execution
outer: Scheduling fiber
outer: Fiber suspended execution
nested: Scheduling fiber
nested: Fiber finished executing
outer: Scheduling fiber
outer: Fiber finished executing
/* test_fiber_nested_cancellation */
outer: Scheduling fiber
outer: Fiber suspended execution
nested-cancellation-1: Scheduling fiber
nested-cancellation-1: Fiber suspended execution
nested-cancellation-2: Scheduling fiber
nested-cancellation-2: Fiber suspended execution
nested-cancellation-3: Scheduling fiber
nested-cancellation-3: Fiber suspended execution
nested-cancellation-4: Scheduling fiber
nested-cancellation-4: Fiber suspended execution
nested-cancellation-5: Scheduling fiber
nested-cancellation-5: Fiber suspended execution
exit-loop: Scheduling fiber
exit-loop: Fiber finished executing
outer: Scheduling fiber
outer: Fiber suspended execution
nested-cancellation-1: Scheduling fiber
nested-cancellation-1: Fiber suspended execution
nested-cancellation-2: Scheduling fiber
nested-cancellation-2: Fiber suspended execution
nested-cancellation-3: Scheduling fiber
nested-cancellation-3: Fiber suspended execution
nested-cancellation-4: Scheduling fiber
nested-cancellation-4: Fiber suspended execution
nested-cancellation-5: Scheduling fiber
nested-cancellation-5: Fiber finished executing
nested-cancellation-4: Scheduling fiber
nested-cancellation-4: Fiber finished executing
nested-cancellation-3: Scheduling fiber
nested-cancellation-3: Fiber finished executing
nested-cancellation-2: Scheduling fiber
nested-cancellation-2: Fiber finished executing
nested-cancellation-1: Scheduling fiber
nested-cancellation-1: Fiber finished executing
outer: Scheduling fiber
outer: Fiber finished executing
/* test_fiber_nested_run_current_restored */
outer: Scheduling fiber
inner: Scheduling fiber
inner: Fiber yielded execution
inner: Scheduling fiber
inner: Fiber finished executing
outer: Fiber finished executing
/* test_fiber_nested_run */
outer: Scheduling fiber
outer: Fiber yielded execution
outer: Scheduling fiber
inner: Scheduling fiber
inner: Fiber yielded execution
inner: Scheduling fiber
inner: Fiber finished executing
outer: Fiber yielded execution
outer: Scheduling fiber
outer: Fiber finished executing
/* test_fiber_wait_for_chain */
simple: Scheduling fiber
simple: Fiber finished executing
chain-waiter: Scheduling fiber
chain-waiter: Fiber finished executing
chain-waiter: Scheduling fiber
chain-waiter: Fiber suspended execution
chain-waiter: Scheduling fiber
chain-waiter: Fiber suspended execution
chain-waiter: Scheduling fiber
chain-waiter: Fiber finished executing
chain-waiter: Scheduling fiber
chain-waiter: Fiber finished executing
chain-waiter: Scheduling fiber
chain-waiter: Fiber finished executing
/* test_fiber_wait_for_multiple_waiters */
slow: Scheduling fiber
slow: Fiber yielded execution
multi-waiter: Scheduling fiber
multi-waiter: Fiber suspended execution
multi-waiter: Scheduling fiber
multi-waiter: Fiber suspended execution
multi-waiter: Scheduling fiber
multi-waiter: Fiber suspended execution
slow: Scheduling fiber
slow: Fiber yielded execution
slow: Scheduling fiber
slow: Fiber yielded execution
slow: Scheduling fiber
slow: Fiber finished executing
multi-waiter: Scheduling fiber
multi-waiter: Fiber finished executing
multi-waiter: Scheduling fiber
multi-waiter: Fiber finished executing
multi-waiter: Scheduling fiber
multi-waiter: Fiber finished executing
/* test_fiber_wait_for_cancelled */
yielding: Scheduling fiber
yielding: Fiber yielded execution
wait-for-cancelled: Scheduling fiber
wait-for-cancelled: Fiber suspended execution
yielding: Scheduling fiber
yielding: Fiber finished executing
wait-for-cancelled: Scheduling fiber
wait-for-cancelled: Fiber finished executing
/* test_fiber_await_resolved_returns_result */
target: Scheduling fiber
target: Fiber finished executing
await-resolved: Scheduling fiber
await-resolved: Fiber finished executing
/* test_fiber_wait_for_completed */
simple: Scheduling fiber
simple: Fiber finished executing
wait-for-completed: Scheduling fiber
wait-for-completed: Fiber finished executing
/* test_fiber_wait_for_basic */
waiting: Scheduling fiber
waiting: Fiber suspended execution
slow: Scheduling fiber
slow: Fiber yielded execution
slow: Scheduling fiber
slow: Fiber yielded execution
slow: Scheduling fiber
slow: Fiber yielded execution
slow: Scheduling fiber
slow: Fiber finished executing
waiting: Scheduling fiber
waiting: Fiber finished executing
/* test_fiber_cancel_one_of_many */
multiple-yield: Scheduling fiber
multiple-yield: Fiber yielded execution
multiple-yield: Scheduling fiber
multiple-yield: Fiber yielded execution
multiple-yield: Scheduling fiber
multiple-yield: Fiber yielded execution
multiple-yield: Scheduling fiber
multiple-yield: Fiber yielded execution
multiple-yield: Scheduling fiber
multiple-yield: Fiber finished executing
multiple-yield: Scheduling fiber
multiple-yield: Fiber yielded execution
multiple-yield: Scheduling fiber
multiple-yield: Fiber yielded execution
multiple-yield: Scheduling fiber
multiple-yield: Fiber yielded execution
multiple-yield: Scheduling fiber
multiple-yield: Fiber finished executing
multiple-yield: Scheduling fiber
multiple-yield: Fiber finished executing
/* test_fiber_cancel_completed */
simple: Scheduling fiber
simple: Fiber finished executing
/* test_fiber_cancel_propagation_via_yield */
yielding: Scheduling fiber
yielding: Fiber yielded execution
yielding: Scheduling fiber
yielding: Fiber yielded execution
yielding: Scheduling fiber
yielding: Fiber finished executing
/* test_fiber_cancel_basic */
/* test_fiber_error_return */
error: Scheduling fiber
error: Fiber failed with error: No such file or directory
/* test_fiber_priority_identical */
priority-0: Scheduling fiber
priority-0: Fiber yielded execution
priority-1: Scheduling fiber
priority-1: Fiber yielded execution
priority-3: Scheduling fiber
priority-3: Fiber yielded execution
priority-4: Scheduling fiber
priority-4: Fiber yielded execution
priority-2: Scheduling fiber
priority-2: Fiber yielded execution
priority-0: Scheduling fiber
priority-0: Fiber finished executing
priority-1: Scheduling fiber
priority-1: Fiber finished executing
priority-3: Scheduling fiber
priority-3: Fiber finished executing
priority-4: Scheduling fiber
priority-4: Fiber finished executing
priority-2: Scheduling fiber
priority-2: Fiber finished executing
/* test_fiber_priority_ascending */
priority-0: Scheduling fiber
priority-0: Fiber yielded execution
priority-0: Scheduling fiber
priority-0: Fiber finished executing
priority-1: Scheduling fiber
priority-1: Fiber yielded execution
priority-1: Scheduling fiber
priority-1: Fiber finished executing
priority-2: Scheduling fiber
priority-2: Fiber yielded execution
priority-2: Scheduling fiber
priority-2: Fiber finished executing
priority-3: Scheduling fiber
priority-3: Fiber yielded execution
priority-3: Scheduling fiber
priority-3: Fiber finished executing
priority-4: Scheduling fiber
priority-4: Fiber yielded execution
priority-4: Scheduling fiber
priority-4: Fiber finished executing
/* test_fiber_multiple_yield */
counting-0: Scheduling fiber
counting-0: Fiber yielded execution
counting-1: Scheduling fiber
counting-1: Fiber yielded execution
counting-3: Scheduling fiber
counting-3: Fiber yielded execution
counting-4: Scheduling fiber
counting-4: Fiber yielded execution
counting-2: Scheduling fiber
counting-2: Fiber yielded execution
counting-0: Scheduling fiber
counting-0: Fiber yielded execution
counting-1: Scheduling fiber
counting-1: Fiber yielded execution
counting-3: Scheduling fiber
counting-3: Fiber yielded execution
counting-4: Scheduling fiber
counting-4: Fiber yielded execution
counting-2: Scheduling fiber
counting-2: Fiber yielded execution
counting-0: Scheduling fiber
counting-0: Fiber yielded execution
counting-1: Scheduling fiber
counting-1: Fiber yielded execution
counting-3: Scheduling fiber
counting-3: Fiber yielded execution
counting-4: Scheduling fiber
counting-4: Fiber yielded execution
counting-2: Scheduling fiber
counting-2: Fiber yielded execution
counting-0: Scheduling fiber
counting-0: Fiber yielded execution
counting-1: Scheduling fiber
counting-1: Fiber yielded execution
counting-3: Scheduling fiber
counting-3: Fiber yielded execution
counting-4: Scheduling fiber
counting-4: Fiber yielded execution
counting-2: Scheduling fiber
counting-2: Fiber yielded execution
counting-0: Scheduling fiber
counting-0: Fiber yielded execution
counting-1: Scheduling fiber
counting-1: Fiber yielded execution
counting-3: Scheduling fiber
counting-3: Fiber yielded execution
counting-4: Scheduling fiber
counting-4: Fiber yielded execution
counting-2: Scheduling fiber
counting-2: Fiber yielded execution
counting-0: Scheduling fiber
counting-0: Fiber finished executing
counting-1: Scheduling fiber
counting-1: Fiber finished executing
counting-3: Scheduling fiber
counting-3: Fiber finished executing
counting-4: Scheduling fiber
counting-4: Fiber finished executing
counting-2: Scheduling fiber
counting-2: Fiber finished executing
/* test_fiber_single_yield */
yielding: Scheduling fiber
yielding: Fiber yielded execution
yielding: Scheduling fiber
yielding: Fiber finished executing
/* test_fiber_simple */
simple: Scheduling fiber
simple: Fiber finished executing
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

<a id="on-559"></a>

## 559. test-fiber-io · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-fiber-io
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_fiber_io_connect_blocking */
connect-blocking: Scheduling fiber
connect-blocking: Fiber finished executing
/* test_fiber_io_blocking_fd_preserved */
blocking-fd-preserve: Scheduling fiber
blocking-fd-preserve: Fiber finished executing
/* test_fiber_io_same_fd_multiple_fibers */
shared-fd-read: Scheduling fiber
shared-fd-read: Fiber suspended execution
shared-fd-read: Scheduling fiber
shared-fd-read: Fiber suspended execution
shared-fd-read: Scheduling fiber
shared-fd-read: Fiber suspended execution
shared-fd-read: Scheduling fiber
shared-fd-read: Fiber finished executing
shared-fd-read: Scheduling fiber
shared-fd-read: Fiber finished executing
shared-fd-read: Scheduling fiber
shared-fd-read: Fiber finished executing
/* test_fiber_poll_negative_fd */
poll-negative-fd: Scheduling fiber
poll-negative-fd: Fiber finished executing
/* test_fiber_poll_zero_fds_no_timeout */
poll-zero-fds-no-timeout: Scheduling fiber
poll-zero-fds-no-timeout: Fiber failed with error: Invalid argument
/* test_fiber_poll_zero_fds */
poll-zero-fds: Scheduling fiber
poll-zero-fds: Fiber finished executing
/* test_fiber_poll_zero_timeout */
poll-zero-timeout: Scheduling fiber
poll-zero-timeout: Fiber finished executing
/* test_fiber_poll_timeout */
poll-timeout: Scheduling fiber
poll-timeout: Fiber suspended execution
poll-timeout: Scheduling fiber
poll-timeout: Fiber finished executing
/* test_fiber_poll_pollout */
poll-pollout: Scheduling fiber
poll-pollout: Fiber finished executing
/* test_fiber_poll_multiple */
poll-multiple: Scheduling fiber
poll-multiple: Fiber suspended execution
poll-multiple: Scheduling fiber
poll-multiple: Fiber finished executing
/* test_fiber_poll */
poll-suspend: Scheduling fiber
poll-suspend: Fiber suspended execution
poll-suspend: Scheduling fiber
poll-suspend: Fiber finished executing
/* test_fiber_poll_immediate */
poll-immediate: Scheduling fiber
poll-immediate: Fiber finished executing
/* test_fiber_io_accept_and_read */
accept-and-read: Scheduling fiber
accept-and-read: Fiber finished executing
/* test_fiber_io_accept_multiple */
accept-multiple: Scheduling fiber
accept-multiple: Fiber finished executing
/* test_fiber_io_accept_basic */
accept: Scheduling fiber
accept: Fiber finished executing
/* test_fiber_io_socket_cancel */
blocking-recv: Scheduling fiber
blocking-recv: Fiber suspended execution
blocking-recv: Scheduling fiber
blocking-recv: Fiber finished executing
/* test_fiber_io_socket_fallback */
/* test_fiber_io_sendmsg_recvmsg_fd */
socket-sendmsg-fd: Scheduling fiber
socket-sendmsg-fd: Fiber finished executing
socket-recvmsg-fd: Scheduling fiber
socket-recvmsg-fd: Fiber finished executing
/* test_fiber_io_recvfrom_sendto */
socket-sendto: Scheduling fiber
socket-sendto: Fiber finished executing
socket-recvfrom: Scheduling fiber
socket-recvfrom: Fiber finished executing
/* test_fiber_io_recvmsg_sendmsg */
socket-sendmsg: Scheduling fiber
socket-sendmsg: Fiber finished executing
socket-recvmsg: Scheduling fiber
socket-recvmsg: Fiber finished executing
/* test_fiber_io_connect */
socket-connect: Scheduling fiber
socket-connect: Fiber finished executing
/* test_fiber_io_recv_peek */
socket-recv-peek: Scheduling fiber
socket-recv-peek: Fiber finished executing
/* test_fiber_io_recv_send */
socket-recv: Scheduling fiber
socket-recv: Fiber suspended execution
socket-send: Scheduling fiber
socket-send: Fiber finished executing
socket-recv: Scheduling fiber
socket-recv: Fiber finished executing
/* test_fiber_io_readv_concurrent */
concurrent-readv: Scheduling fiber
concurrent-readv: Fiber finished executing
concurrent-readv: Scheduling fiber
concurrent-readv: Fiber finished executing
concurrent-readv: Scheduling fiber
concurrent-readv: Fiber finished executing
/* test_fiber_io_readv_writev */
pipe-readv: Scheduling fiber
pipe-readv: Fiber suspended execution
pipe-writev: Scheduling fiber
pipe-writev: Fiber finished executing
pipe-readv: Scheduling fiber
pipe-readv: Fiber finished executing
/* test_fiber_io_fallback */
/* test_fiber_io_cancel */
blocking-read: Scheduling fiber
blocking-read: Fiber suspended execution
blocking-read: Scheduling fiber
blocking-read: Fiber finished executing
/* test_fiber_io_concurrent */
concurrent-read: Scheduling fiber
concurrent-read: Fiber finished executing
concurrent-read: Scheduling fiber
concurrent-read: Fiber finished executing
concurrent-read: Scheduling fiber
concurrent-read: Fiber finished executing
/* test_fiber_io_read_write */
pipe-read: Scheduling fiber
pipe-read: Fiber suspended execution
pipe-write: Scheduling fiber
pipe-write: Fiber finished executing
pipe-read: Scheduling fiber
pipe-read: Fiber finished executing
/* test_fiber_io_basic */
pipe-read: Scheduling fiber
pipe-read: Fiber finished executing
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

<a id="on-560"></a>

## 560. test-fiber-ops · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-fiber-ops
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_loop_read_write_fallback */
/* test_loop_read_no_poll_blocking */
loop-read-np-blk: Scheduling fiber
loop-read-np-blk: Fiber suspended execution
loop-write-np-blk: Scheduling fiber
loop-write-np-blk: Fiber finished executing
loop-read-np-blk: Scheduling fiber
loop-read-np-blk: Fiber finished executing
/* test_loop_read_no_poll_nonblock */
loop-read-np-nb: Scheduling fiber
loop-read-np-nb: Fiber failed with error: Resource temporarily unavailable
/* test_loop_write_zero_timeout_blocking */
loop-write-zt-blk: Scheduling fiber
loop-write-zt-blk: Fiber suspended execution
loop-read-zt-blk: Scheduling fiber
loop-read-zt-blk: Fiber suspended execution
loop-write-zt-blk: Scheduling fiber
loop-write-zt-blk: Fiber finished executing
loop-read-zt-blk: Scheduling fiber
loop-read-zt-blk: Fiber finished executing
/* test_loop_write_zero_timeout_nonblock */
loop-write-zt-nb: Scheduling fiber
loop-write-zt-nb: Fiber failed with error: Resource temporarily unavailable
/* test_ppoll_usec_dispatch */
ppoll-read: Scheduling fiber
ppoll-read: Fiber suspended execution
ppoll-write: Scheduling fiber
ppoll-write: Fiber finished executing
ppoll-read: Scheduling fiber
ppoll-read: Fiber finished executing
/* test_loop_write_full_timeout */
loop-write-timeout: Scheduling fiber
loop-write-timeout: Fiber suspended execution
loop-write-timeout: Scheduling fiber
loop-write-timeout: Fiber finished executing
/* test_loop_read_exact_short */
loop-read-exact: Scheduling fiber
loop-read-exact: Fiber failed with error: Input/output error
/* test_loop_read_write_suspend */
loop-read: Scheduling fiber
loop-read: Fiber suspended execution
loop-write: Scheduling fiber
loop-write: Fiber finished executing
loop-read: Scheduling fiber
loop-read: Fiber finished executing
/* test_wait_for_terminate_fiber_concurrent */
concurrent-wait: Scheduling fiber
concurrent-wait: Successfully forked off '(test-child)' as PID 456.
concurrent-wait: Fiber suspended execution
concurrent-wait: Scheduling fiber
concurrent-wait: Skipping PR_SET_MM, as we don't have privileges.
concurrent-wait: Successfully forked off '(test-child)' as PID 457.
concurrent-wait: Fiber suspended execution
concurrent-wait: Scheduling fiber
concurrent-wait: Successfully forked off '(test-child)' as PID 458.
concurrent-wait: Fiber suspended execution
concurrent-wait: Skipping PR_SET_MM, as we don't have privileges.
concurrent-wait: Skipping PR_SET_MM, as we don't have privileges.
concurrent-wait: Scheduling fiber
concurrent-wait: Fiber finished executing
concurrent-wait: Scheduling fiber
concurrent-wait: Fiber finished executing
concurrent-wait: Scheduling fiber
concurrent-wait: Fiber finished executing
/* test_wait_for_terminate_fiber_multiple */
wait-multiple: Scheduling fiber
wait-multiple: Successfully forked off '(test-child)' as PID 459.
wait-multiple: Successfully forked off '(test-child)' as PID 460.
wait-multiple: Skipping PR_SET_MM, as we don't have privileges.
wait-multiple: Skipping PR_SET_MM, as we don't have privileges.
wait-multiple: Successfully forked off '(test-child)' as PID 461.
wait-multiple: Fiber suspended execution
wait-multiple: Skipping PR_SET_MM, as we don't have privileges.
wait-multiple: Scheduling fiber
wait-multiple: Fiber finished executing
/* test_wait_for_terminate_fiber_basic */
wait-simple: Scheduling fiber
wait-simple: Successfully forked off '(test-child)' as PID 462.
wait-simple: Fiber suspended execution
wait-simple: Skipping PR_SET_MM, as we don't have privileges.
wait-simple: Scheduling fiber
wait-simple: Fiber finished executing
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

<a id="on-561"></a>

## 561. test-fido-id-desc · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-fido-id-desc
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_is_fido_security_token_desc__invalid */
/* test_is_fido_security_token_desc__non_fido */
/* test_is_fido_security_token_desc__fido */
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

<a id="on-562"></a>

## 562. test-fiemap · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-fiemap
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_fiemap */
/* test_fiemap_one */
extent map information for /usr/lib/systemd/tests/unit-tests/test-fiemap:
	 start: 0
	 length: 14520
	 flags: 1
	 number of mapped extents: 1
	 extent count: 1
	 first extent location: 2682397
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

<a id="on-563"></a>

## 563. test-fileio · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-fileio
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_read_boolean_file */
/* test_read_one_line_file_at_xat_fdroot */
Successfully forked off '(server)' as PID 466.
Skipping PR_SET_MM, as we don't have privileges.
'(server)' succeeded.
/* test_write_data_file_atomic_at */
/* test_fdopen_independent */
/* test_read_virtual_file */
/* test_read_virtual_file_one (max_size=0) */
read_virtual_file("/proc/1/cmdline", 0): truncated (0 bytes)
read_virtual_file("/etc/nsswitch.conf", 0): truncated (0 bytes)
read_virtual_file("/sys/kernel/uevent_seqnum", 0): truncated (0 bytes)
read_virtual_file("/proc/kallsyms", 0): truncated (0 bytes)
read_virtual_file("/proc/self/exe", 0): truncated (0 bytes)
/* test_read_virtual_file_one (max_size=1) */
read_virtual_file("/proc/1/cmdline", 1): truncated (1 bytes)
read_virtual_file("/etc/nsswitch.conf", 1): truncated (1 bytes)
read_virtual_file("/sys/kernel/uevent_seqnum", 1): truncated (1 bytes)
read_virtual_file("/proc/kallsyms", 1): truncated (1 bytes)
read_virtual_file("/proc/self/exe", 1): truncated (1 bytes)
/* test_read_virtual_file_one (max_size=2) */
read_virtual_file("/proc/1/cmdline", 2): truncated (2 bytes)
read_virtual_file("/etc/nsswitch.conf", 2): truncated (2 bytes)
read_virtual_file("/sys/kernel/uevent_seqnum", 2): truncated (2 bytes)
read_virtual_file("/proc/kallsyms", 2): truncated (2 bytes)
read_virtual_file("/proc/self/exe", 2): truncated (2 bytes)
/* test_read_virtual_file_one (max_size=20) */
read_virtual_file("/proc/1/cmdline", 20): truncated (20 bytes)
read_virtual_file("/etc/nsswitch.conf", 20): truncated (20 bytes)
read_virtual_file("/sys/kernel/uevent_seqnum", 20): non-truncated (7 bytes)
read_virtual_file("/proc/kallsyms", 20): truncated (20 bytes)
read_virtual_file("/proc/self/exe", 20): truncated (20 bytes)
/* test_read_virtual_file_one (max_size=4096) */
read_virtual_file("/proc/1/cmdline", 4096): non-truncated (47 bytes)
read_virtual_file("/etc/nsswitch.conf", 4096): non-truncated (683 bytes)
read_virtual_file("/sys/kernel/uevent_seqnum", 4096): non-truncated (7 bytes)
read_virtual_file("/proc/kallsyms", 4096): non-truncated (4050 bytes)
read_virtual_file("/proc/self/exe", 4096): truncated (4096 bytes)
/* test_read_virtual_file_one (max_size=4097) */
read_virtual_file("/proc/1/cmdline", 4097): non-truncated (47 bytes)
read_virtual_file("/etc/nsswitch.conf", 4097): non-truncated (683 bytes)
read_virtual_file("/sys/kernel/uevent_seqnum", 4097): non-truncated (7 bytes)
read_virtual_file("/proc/kallsyms", 4097): non-truncated (4050 bytes)
read_virtual_file("/proc/self/exe", 4097): truncated (4097 bytes)
/* test_read_virtual_file_one (max_size=18446744073709551615) */
read_virtual_file("/proc/1/cmdline", 18446744073709551615): non-truncated (47 bytes)
read_virtual_file("/etc/nsswitch.conf", 18446744073709551615): non-truncated (683 bytes)
read_virtual_file("/sys/kernel/uevent_seqnum", 18446744073709551615): non-truncated (7 bytes)
read_virtual_file("/proc/kallsyms", 18446744073709551615): non-truncated (4050 bytes)
read_virtual_file("/proc/self/exe", 18446744073709551615): non-truncated (92920 bytes)
/* test_read_full_file_full */
/* test_read_full_file_socket */
Successfully forked off '(server)' as PID 467.
Skipping PR_SET_MM, as we don't have privileges.
'(server)' succeeded.
/* test_read_nul_string */
/* test_read_line_one_file_4 */
/* test_read_line_one_file_3 */
/* test_reaad_line_one_file_2 */
/* test_read_line_one_file_1 */
/* test_safe_fgetc */
/* test_search_and_fopen_nulstr */
/* test_search_and_fopen */
/* test_write_string_file_verify */
/* test_write_string_file_no_create */
/* test_write_string_file */
/* test_write_string_stream */
/* test_read_one_line_file */
/* test_get_proc_field */
/* test_script_get_shebang_interpreter */
8065632
568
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

<a id="on-565"></a>

## 565. test-firstboot-util · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-firstboot-util
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_firstboot_mode_from_string */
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

<a id="on-566"></a>

## 566. test-format-table · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-format-table
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_table_ansi */
/* test_table_bps */
/* test_dup_cell */
/* test_path_basename */
/* test_vertical */
/* test_unsigned_integers */
FOO   BAR            BAZ    KKK
hallo knuerzredgreen noansi thisisgrey
[{"foo":"hallo","bar":"knuerzredgreen","baz":"noansi","kkk":"thisisgrey"}]
UINT64             SIZE           BPS
2500               2.4K           2.5Kbps
10000000           9.5M           10Mbps
20000000           19M            20Mbps
25000000           23.8M          25Mbps
1000000000         953.6M         1Gbps
2000000000         1.8G           2Gbps
2500000000         2.3G           2.5Gbps
FOO     BAR   X       BAZ          .      %      !        ~        +
hello   42    666     253          0%     bar    aaa      bbb      ccc
hello   42    666     253          0%     bar    aaa      bbb      ccc
aaa     0     65535   4294967295   100%   ../    hello    hello    hello

UINT       UINT8 UINT16 UINT32     UHEX32   UINT64               UHEX64
0          0     0      0          0        0                    0
4294967295 255   65535  4294967295 ffffffff 18446744073709551615 ffffffffffffffff

[{"uint":0,"uint8":0,"uint16":0,"uint32":0,"uhex32":0,"uint64":0,"uhex64":0},{"uint":4294967295,"uint8":255,"uint16":65535,"uint32":4294967295,"uhex32":4294967295,"uint64":18446744073709551615,"uhex64":18446744073709551615}]
/* test_signed_integers */
[{"uint":0,"uint8":0,"uint16":0,"uint32":0,"uhex32":0,"uint64":0,"uhex64":0},{"uint":4294967295,"uint8":255,"uint16":65535,"uint32":4294967295,"uhex32":4294967295,"uint64":18446744073709551615,"uhex64":18446744073709551615}]
INT         INT8 INT16  INT32       INT64
-1          -1   -1     -1          -1
2147483647  127  32767  2147483647  9223372036854775807
-2147483648 -128 -32768 -2147483648 -9223372036854775808

[{"int":-1,"int8":-1,"int16":-1,"int32":-1,"int64":-1},{"int":2147483647,"int8":127,"int16":32767,"int32":2147483647,"int64":9223372036854775807},{"int":-2147483648,"int8":-128,"int16":-32768,"int32":-2147483648,"int64":-9223372036854775808}]
/* test_tristate */
/* test_empty_primary_sort */
/* test_mixed_type_sort */
/* test_table */
/* test_json_mangling */
/* test_json */
/* test_strv_wrapped */
/* test_strv */
/* test_multiline */
/* test_tab_in_cell */
[{"int":-1,"int8":-1,"int16":-1,"int32":-1,"int64":-1},{"int":2147483647,"int8":127,"int16":32767,"int32":2147483647,"int64":9223372036854775807},{"int":-2147483648,"int8":-128,"int16":-32768,"int32":-2147483648,"int64":-9223372036854775808}]
NAME FLAG
neg  
zero no
pos  yes

NAME FLAG
neg  -
zero no
pos  yes

NAME FLAG
neg  -
zero no
pos  yes

ONE          TWO THREE    FOUR
xxx          yyy yes        -1
a long field YYY no    -999999

ONE            TWO   THREE          FOUR
xxx            yyy   yes              -1
a long field   YYY   no          -999999

ONE TWO TH… FO…
xxx yyy yes  -1
a … YYY no  -9…

… … … …
… … … …
… … … …

… … … …
… … … …
… … … …

ONE          TWO THREE    FOUR
a long field YYY no    -999999
xxx          yyy yes        -1

a long field YYY  no      -999999
fäää         zzz  no            0
fäää         uuu  yes          42
xxx          yyy  yes          -1
             4.6K 5min -123456789

no   a long field no   a long field a long field
no   fäää         no   fäää         fäää
yes  fäää         yes  fäää         fäää
yes  xxx          yes  xxx          xxx
5min              5min              

"foo" -> "foo"
"foo_bar" -> "foo_bar"
"fooBar" -> "fooBar"
"fooBar123" -> "fooBar123"
"foo_bar123" -> "foo_bar123"
"abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789" -> "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
"_123" -> "_123"
"Foo Bar" -> "foo_bar"
"Foo-Bar" -> "foo_bar"
"Foo@Bar" -> "foo_bar"
"Foo (Bar)" -> "foo__bar_"
"MixedCase ALLCAPS" -> "mixedCase_ALLCAPS"
"_X" -> "_x"
"_Foo" -> "_foo"
FOO                         BAR
three different lines two lines
FOO                         BAR
three different lines two lines
FOO                         BAR
three different lines two lines
FOO                         BAR
three different lines two lines
FOO                             BAR
three different…          two lines
short                        a pair
short2           a eight line ćęłł…
FOO                           BAR
three different         two lines
lines           
short                      a pair
short2          a eight line ćęłł
                 ___5___ ___6___…
FOO                           BAR
three different         two lines
lines           
short                      a pair
short2          a eight line ćęłł
                  ___5___ ___6___
                  ___7___ ___8___
FOO                           BAR
three different         two lines
lines           
short                      a pair
short2          a eight line ćęłł
                  ___5___ ___6___
                  ___7___ ___8___
FOO     BAR
three… two…
FOO          BAR
three        two
different… lines
FOO         BAR
three       two
different lines
lines     
FOO         BAR
three       two
different lines
lines     
FOO     BAR
three… two…
short    a…
short2   a…
FOO          BAR
three        two
different… lines
short          a
            pair
short2         a
           four…
FOO         BAR
three       two
different lines
lines     
short         a
           pair
short2        a
           four
          line…
FOO         BAR
three       two
different lines
lines     
short         a
           pair
short2        a
           four
           line
           cell
FOO     BAR
three… two…
FOO          BAR
three        two
different… lines
FOO         BAR
three       two
different lines
lines     
FOO         BAR
three       two
different lines
lines     
FOO     BAR
three… two…
short    a…
short2   a…
FOO          BAR
three        two
different… lines
short          a
            pair
short2         a
           four…
FOO         BAR
three       two
different lines
lines     
short         a
           pair
short2        a
           four
          line…
FOO         BAR
three       two
different lines
lines     
short         a
           pair
short2        a
           four
           line
           cell
NAME                             VALUE
aaaaaa/* test_invalid_utf8_cell */
/* test_issue_9549 */
aa	b                1
wide enough to pad the tab cell  2

NAME           VALUE
aaaaaaaa…bbbbb 1
short          2

NAME  TYPE RO  USAGE CREATED                    MODIFIED
foooo raw  no 673.6M Wed 2018-07-11 00:10:33 J… Wed 2018-07-11 00:16:00 JST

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

<a id="on-567"></a>

## 567. test-format-util · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-format-util
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_format_bytes */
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

<a id="on-568"></a>

## 568. test-fs-util · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-fs-util
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_xat_fdroot */
/* test_readlinkat_malloc */
/* test_linkat_replace */
/* test_xopenat_lock_full */
/* test_xopenat_auto_rw_ro */
/* test_xopenat_trigger_automount */
/* test_xopenat_socket */
/* test_xopenat_regular */
/* test_xopenat_full */
/* test_openat_report_new */
/* test_open_mkdir_at */
/* test_parse_cifs_service */
/* test_rmdir_parents */
/* test_conservative_rename */
/* test_chmod_and_chown */
/* test_rename_noreplace */
/* test_fsync_directory_of_file */
/* test_unlinkat_deallocate */
/* test_touch_file */
Running in unprivileged container? Skipping remaining tests in test_touch_file
/* test_access_fd */
/* test_dot_or_dot_dot */
/* test_var_tmp */
/* test_get_files_in_directory */
/* test_readlink_and_make_absolute */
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

<a id="on-569"></a>

## 569. test-fsprg · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-fsprg
```

<details>
<summary>Command output · exit 0</summary>

```text
gcrypt support is not compiled in.
Loaded shared library 'libcrypto.so.4' via dlopen().
/* test_hmac */
/* test_fsprg */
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

<a id="on-570"></a>

## 570. test-fstab-generator.sh · PASS

```sh
bash /tmp/tester/test-fstab-generator.sh
```

<details>
<summary>Command output · exit 0 · excerpt</summary>

[Full output (.gz)](../output/x86_64-on-570.log.gz)

```text
+ shopt -s nullglob
+ shopt -s globstar
+ [[ -n '' ]]
+ [[ -x /usr/lib/systemd/system-generators/systemd-fstab-generator ]]
+ generator=/usr/lib/systemd/system-generators/systemd-fstab-generator
++ dirname /tmp/tester/test-fstab-generator.sh
+ src=/tmp/tester/testdata/test-fstab-generator
+ PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin:/usr/sbin
+ export SYSTEMD_FORCE_MEASURE=0
+ SYSTEMD_FORCE_MEASURE=0
+ for f in "$src"/test-*.input
+ [[ /tmp/tester/testdata/test-fstab-generator/test-01-dev-nfs.input == /tmp/tester/testdata/test\-fstab\-generator/test\-18\-options\.fstab\.input ]]
+ test_one /tmp/tester/testdata/test-fstab-generator/test-01-dev-nfs.input yes
+ local initrd input out exp i j k dir fname expf
+ input=/tmp/tester/testdata/test-fstab-generator/test-01-dev-nfs.input
+ initrd=yes
+ : '*** Running /tmp/tester/testdata/test-fstab-generator/test-01-dev-nfs.input (initrd=yes)'
++ mktemp --tmpdir --directory test-fstab-generator.XXXXXXXXXX
+ out=/tmp/test-fstab-generator.i0kSKrmG2I
+ trap 'rm -rf '\''/tmp/test-fstab-generator.i0kSKrmG2I'\''' EXIT INT QUIT PIPE
+ exp=/tmp/tester/testdata/test-fstab-generator/test-01-dev-nfs.expected
+ [[ test-01-dev-nfs.input =~ swap ]]
+ [[ yes == no ]]
+ [[ test-01-dev-nfs.input =~ \.fstab\.input ]]
+ SYSTEMD_LOG_LEVEL=debug
+ SYSTEMD_IN_INITRD=yes
+ SYSTEMD_SYSFS_CHECK=no
++ cat /tmp/tester/testdata/test-fstab-generator/test-01-dev-nfs.input
+ SYSTEMD_PROC_CMDLINE='fstab=no root=/dev/nfs nfsroot=192.168.0.1:/nfsroot/root1:rw'
+ /usr/lib/systemd/system-generators/systemd-fstab-generator /tmp/test-fstab-generator.i0kSKrmG2I /tmp/test-fstab-generator.i0kSKrmG2I /tmp/test-fstab-generator.i0kSKrmG2I
Disabling partition auto-detection, root= is neither unset, nor set to 'gpt-auto', 'gpt-auto-force', 'dissect' or 'dissect-force'.
Skipping root= directory handling, as root on NFS was requested.
+ for i in "$out"/*/systemd-growfs@*.service "$out"/local-fs.target.wants/systemd-remount-fs.service
+ [[ -L /tmp/test-fstab-generator.i0kSKrmG2I/local-fs.target.wants/systemd-remount-fs.service ]]
+ continue
+ [[ test-01-dev-nfs.input =~ \.fstab\.input ]]
++ ls -A /tmp/test-fstab-generator.i0kSKrmG2I
+ [[ -z initrd-usr-fs.target.requires ]]
+ diff -u /dev/fd/63 /dev/fd/62
++ sort
++ find /tmp/tester/testdata/test-fstab-generator/test-01-dev-nfs.expected -printf '%P\n'
++ sort
++ find /tmp/test-fstab-generator.i0kSKrmG2I -printf '%P\n'
+ diff -u /tmp/test-fstab-generator.i0kSKrmG2I /tmp/tester/testdata/test-fstab-generator/test-01-dev-nfs.expected
Common subdirectories: /tmp/test-fstab-generator.i0kSKrmG2I/initrd-usr-fs.target.requires and /tmp/tester/testdata/test-fstab-generator/test-01-dev-nfs.expected/initrd-usr-fs.target.requires
+ for i in "$out"/*
+ [[ -d /tmp/test-fstab-generator.i0kSKrmG2I/initrd-usr-fs.target.requires ]]
+ dir=initrd-usr-fs.target.requires
+ for j in "$i"/*
+ fname=sysroot.mount
+ expf=/tmp/tester/testdata/test-fstab-generator/test-01-dev-nfs.expected/initrd-usr-fs.target.requires/sysroot.mount
+ [[ -L /tmp/test-fstab-generator.i0kSKrmG2I/initrd-usr-fs.target.requires/sysroot.mount ]]
+ [[ ! -e /tmp/test-fstab-generator.i0kSKrmG2I/initrd-usr-fs.target.requires/sysroot.mount ]]
+ [[ ! -e /tmp/tester/testdata/test-fstab-generator/test-01-dev-nfs.expected/initrd-usr-fs.target.requires/sysroot.mount ]]

[... output omitted ...]

Common subdirectories: /tmp/test-fstab-generator.ykOu9OJEXl/initrd-usr-fs.target.requires and /tmp/tester/testdata/test-fstab-generator/test-22-bind.expected/initrd-usr-fs.target.requires
+ for i in "$out"/*
+ [[ -d /tmp/test-fstab-generator.ykOu9OJEXl/initrd-root-fs.target.requires ]]
+ dir=initrd-root-fs.target.requires
+ for j in "$i"/*
+ fname=sysroot.mount
+ expf=/tmp/tester/testdata/test-fstab-generator/test-22-bind.expected/initrd-root-fs.target.requires/sysroot.mount
+ [[ -L /tmp/test-fstab-generator.ykOu9OJEXl/initrd-root-fs.target.requires/sysroot.mount ]]
+ [[ ! -e /tmp/test-fstab-generator.ykOu9OJEXl/initrd-root-fs.target.requires/sysroot.mount ]]
+ diff -u /tmp/test-fstab-generator.ykOu9OJEXl/initrd-root-fs.target.requires/sysroot.mount /tmp/tester/testdata/test-fstab-generator/test-22-bind.expected/initrd-root-fs.target.requires/sysroot.mount
+ for i in "$out"/*
+ [[ -d /tmp/test-fstab-generator.ykOu9OJEXl/initrd-usr-fs.target.requires ]]
+ dir=initrd-usr-fs.target.requires
+ for j in "$i"/*
+ fname=sysroot.mount
+ expf=/tmp/tester/testdata/test-fstab-generator/test-22-bind.expected/initrd-usr-fs.target.requires/sysroot.mount
+ [[ -L /tmp/test-fstab-generator.ykOu9OJEXl/initrd-usr-fs.target.requires/sysroot.mount ]]
+ [[ ! -e /tmp/test-fstab-generator.ykOu9OJEXl/initrd-usr-fs.target.requires/sysroot.mount ]]
+ diff -u /tmp/test-fstab-generator.ykOu9OJEXl/initrd-usr-fs.target.requires/sysroot.mount /tmp/tester/testdata/test-fstab-generator/test-22-bind.expected/initrd-usr-fs.target.requires/sysroot.mount
+ for i in "$out"/*
+ [[ -d /tmp/test-fstab-generator.ykOu9OJEXl/sysroot.mount ]]
+ continue
+ return 0
++ rm -rf /tmp/test-fstab-generator.ykOu9OJEXl
+ test_one /tmp/tester/testdata/test-fstab-generator/test-22-bind.input no
+ local initrd input out exp i j k dir fname expf
+ input=/tmp/tester/testdata/test-fstab-generator/test-22-bind.input
+ initrd=no
+ : '*** Running /tmp/tester/testdata/test-fstab-generator/test-22-bind.input (initrd=no)'
++ mktemp --tmpdir --directory test-fstab-generator.XXXXXXXXXX
+ out=/tmp/test-fstab-generator.MrReg5vwrA
+ trap 'rm -rf '\''/tmp/test-fstab-generator.MrReg5vwrA'\''' EXIT INT QUIT PIPE
+ exp=/tmp/tester/testdata/test-fstab-generator/test-22-bind.expected
+ [[ test-22-bind.input =~ swap ]]
+ [[ no == no ]]
+ exp=/tmp/tester/testdata/test-fstab-generator/test-22-bind.expected.sysroot
+ [[ test-22-bind.input =~ \.fstab\.input ]]
+ SYSTEMD_LOG_LEVEL=debug
+ SYSTEMD_IN_INITRD=no
+ SYSTEMD_SYSFS_CHECK=no
++ cat /tmp/tester/testdata/test-fstab-generator/test-22-bind.input
+ SYSTEMD_PROC_CMDLINE='fstab=no root=bind:/run/machines/root'
+ /usr/lib/systemd/system-generators/systemd-fstab-generator /tmp/test-fstab-generator.MrReg5vwrA /tmp/test-fstab-generator.MrReg5vwrA /tmp/test-fstab-generator.MrReg5vwrA
+ for i in "$out"/*/systemd-growfs@*.service "$out"/local-fs.target.wants/systemd-remount-fs.service
+ [[ -L /tmp/test-fstab-generator.MrReg5vwrA/local-fs.target.wants/systemd-remount-fs.service ]]
+ continue
+ [[ test-22-bind.input =~ \.fstab\.input ]]
++ ls -A /tmp/test-fstab-generator.MrReg5vwrA
+ [[ -z '' ]]
+ [[ ! -d /tmp/tester/testdata/test-fstab-generator/test-22-bind.expected.sysroot ]]
+ return 0
++ rm -rf /tmp/test-fstab-generator.MrReg5vwrA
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

<a id="on-571"></a>

## 571. test-fstab-util · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-fstab-util
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_fstab_node_to_udev_node */
/* test_fstab_yes_no_option */
/* test_fstab_find_pri */
/* test_fstab_filter_options */
1: "opt=0" → 1, "opt", "0", "", expected 1, "opt", "0", ""
2: "opt=0" → 1, "opt", "0", expected 1, "opt", "0"
3: "opt=0" → 1, "opt", expected 1, "opt"
-
1: "opt=0" → 1, "opt", "0", "", expected 1, "opt", "0", ""
2: "opt=0" → 1, "opt", "0", expected 1, "opt", "0"
3: "opt=0" → 1, "opt", expected 1, "opt"
-
1: "opt" → 1, "opt", "(null)", "", expected 1, "opt", "(null)", ""
2: "opt" → 0, "(null)", "", expected 0, "opt", ""
3: "opt" → 1, "opt", expected 1, "opt"
-
1: "opt" → 1, "opt", "(null)", "", expected 1, "opt", "(null)", ""
2: "opt" → 0, "(null)", "", expected 0, "opt", ""
3: "opt" → 1, "opt", expected 1, "opt"
-
1: "x-opt" → 1, "x-opt", "(null)", "", expected 1, "x-opt", "(null)", ""
2: "x-opt" → 0, "(null)", "", expected 0, "x-opt", ""
3: "x-opt" → 1, "x-opt", expected 1, "x-opt"
-
1: "opt=0,other" → 1, "opt", "0", "other", expected 1, "opt", "0", "other"
2: "opt=0,other" → 1, "opt", "0", expected 1, "opt", "0"
3: "opt=0,other" → 1, "opt", expected 1, "opt"
-
1: "opt=0,other" → 1, "opt", "0", "other", expected 1, "opt", "0", "other"
2: "opt=0,other" → 1, "opt", "0", expected 1, "opt", "0"
3: "opt=0,other" → 1, "opt", expected 1, "opt"
-
1: "opt,other" → 1, "opt", "(null)", "other", expected 1, "opt", "(null)", "other"
2: "opt,other" → 0, "(null)", "", expected 0, "opt", ""
3: "opt,other" → 1, "opt", expected 1, "opt"
-
1: "opt,other" → 1, "opt", "(null)", "other", expected 1, "opt", "(null)", "other"
2: "opt,other" → 0, "(null)", "", expected 0, "opt", ""
3: "opt,other" → 1, "opt", expected 1, "opt"
-
1: "x-opt,other" → 1, "x-opt", "(null)", "other", expected 1, "x-opt", "(null)", "other"
2: "x-opt,other" → 0, "(null)", "", expected 0, "x-opt", ""
3: "x-opt,other" → 1, "x-opt", expected 1, "x-opt"
-
1: "opt=0\,1,other" → 1, "opt", "0,1", "other", expected 1, "opt", "0,1", "other"
2: "opt=0\,1,other" → 1, "opt", "0,1", expected 1, "opt", "0,1"
3: "opt=0\,1,other" → 1, "opt", expected 1, "opt"
-
1: "opt=0,other,x-opt\,foobar" → 1, "opt", "0", "other,x-opt\,foobar", expected 1, "opt", "0", "other,x-opt\,foobar"
2: "opt=0,other,x-opt\,foobar" → 1, "opt", "0", expected 1, "opt", "0"
3: "opt=0,other,x-opt\,foobar" → 1, "opt", expected 1, "opt"
-
1: "opt,other,x-opt\,part" → 1, "opt", "(null)", "other,x-opt\,part", expected 1, "opt", "(null)", "other,x-opt\,part"
2: "opt,other,x-opt\,part" → 0, "(null)", "", expected 0, "opt", ""
3: "opt,other,x-opt\,part" → 1, "opt", expected 1, "opt"
-
1: "opt,other,part\,x-opt" → 1, "opt", "(null)", "other,part\,x-opt", expected 1, "opt", "(null)", "other,part\,x-opt"
2: "opt,other,part\,x-opt" → 0, "(null)", "", expected 0, "opt", ""
3: "opt,other,part\,x-opt" → 1, "opt", expected 1, "opt"
-
1: "opt,other\,\,\,opt,x-part" → 1, "opt", "(null)", "other\,\,\,opt,x-part", expected 1, "opt", "(null)", "other\,\,\,opt,x-part"
2: "opt,other\,\,\,opt,x-part" → 0, "(null)", "", expected 0, "opt", ""
3: "opt,other\,\,\,opt,x-part" → 1, "opt", expected 1, "opt"
-
1: "opto=0,other" → 0, "(null)", "(null)", "opto=0,other", expected 0, "(null)", "(null)", "opto=0,other"
2: "opto=0,other" → 0, "(null)", "", expected 0, "(null)", ""
3: "opto=0,other" → 0, "(null)", expected 0, "(null)"
-
1: "opto,other" → 0, "(null)", "(null)", "opto,other", expected 0, "(null)", "(null)", "opto,other"
2: "opto,other" → 0, "(null)", "", expected 0, "(null)", ""
3: "opto,other" → 0, "(null)", expected 0, "(null)"
-
1: "x-opto,other" → 0, "(null)", "(null)", "x-opto,other", expected 0, "(null)", "(null)", "x-opto,other"
2: "x-opto,other" → 0, "(null)", "", expected 0, "(null)", ""
3: "x-opto,other" → 0, "(null)", expected 0, "(null)"
-
1: "first,opt=0" → 1, "opt", "0", "first", expected 1, "opt", "0", "first"
2: "first,opt=0" → 1, "opt", "0", expected 1, "opt", "0"
3: "first,opt=0" → 1, "opt", expected 1, "opt"
-
1: "first=1,opt=0" → 1, "opt", "0", "first=1", expected 1, "opt", "0", "first=1"
2: "first=1,opt=0" → 1, "opt", "0", expected 1, "opt", "0"
3: "first=1,opt=0" → 1, "opt", expected 1, "opt"
-
1: "first,opt=" → 1, "opt", "", "first", expected 1, "opt", "", "first"
2: "first,opt=" → 1, "opt", "", expected 1, "opt", ""
3: "first,opt=" → 1, "opt", expected 1, "opt"
-
1: "first=1,opt" → 1, "opt", "(null)", "first=1", expected 1, "opt", "(null)", "first=1"
2: "first=1,opt" → 0, "(null)", "", expected 0, "opt", ""
3: "first=1,opt" → 1, "opt", expected 1, "opt"
-
1: "first=1,x-opt" → 1, "x-opt", "(null)", "first=1", expected 1, "x-opt", "(null)", "first=1"
2: "first=1,x-opt" → 0, "(null)", "", expected 0, "x-opt", ""
3: "first=1,x-opt" → 1, "x-opt", expected 1, "x-opt"
-
1: "first,opt=0,last=1" → 1, "opt", "0", "first,last=1", expected 1, "opt", "0", "first,last=1"
2: "first,opt=0,last=1" → 1, "opt", "0", expected 1, "opt", "0"
3: "first,opt=0,last=1" → 1, "opt", expected 1, "opt"
-
1: "first=1,opt=0,last=2" → 1, "opt", "0", "first=1,last=2", expected 1, "opt", "0", "first=1,last=2"
2: "first=1,opt=0,last=2" → 1, "opt", "0", expected 1, "opt", "0"
3: "first=1,opt=0,last=2" → 1, "opt", expected 1, "opt"
-
1: "first,opt,last" → 1, "opt", "(null)", "first,last", expected 1, "opt", "(null)", "first,last"
2: "first,opt,last" → 0, "(null)", "", expected 0, "opt", ""
3: "first,opt,last" → 1, "opt", expected 1, "opt"
-
1: "first=1,opt,last" → 1, "opt", "(null)", "first=1,last", expected 1, "opt", "(null)", "first=1,last"
2: "first=1,opt,last" → 0, "(null)", "", expected 0, "opt", ""
3: "first=1,opt,last" → 1, "opt", expected 1, "opt"
-
1: "first=,opt,last" → 1, "opt", "(null)", "first=,last", expected 1, "opt", "(null)", "first=,last"
2: "first=,opt,last" → 0, "(null)", "", expected 0, "opt", ""
3: "first=,opt,last" → 1, "opt", expected 1, "opt"
-
1: "first,opt=0,noopt=1,last=1" → 1, "noopt", "1", "first,last=1", expected 1, "noopt", "1", "first,last=1"
2: "first,opt=0,noopt=1,last=1" → 1, "noopt", "0:1", expected 1, "noopt", "0:1"
3: "first,opt=0,noopt=1,last=1" → 1, "noopt", expected 1, "noopt"
-
1: "first=1,opt=0,last=2,opt=1" → 1, "opt", "1", "first=1,last=2", expected 1, "opt", "1", "first=1,last=2"
2: "first=1,opt=0,last=2,opt=1" → 1, "opt", "0:1", expected 1, "opt", "0:1"
3: "first=1,opt=0,last=2,opt=1" → 1, "opt", expected 1, "opt"
-
1: "x-opt=0,x-opt=1" → 1, "x-opt", "1", "", expected 1, "x-opt", "1", ""
2: "x-opt=0,x-opt=1" → 1, "x-opt", "0:1", expected 1, "x-opt", "0:1"
3: "x-opt=0,x-opt=1" → 1, "x-opt", expected 1, "x-opt"
-
1: "opt=0,x-opt=1" → 1, "x-opt", "1", "", expected 1, "x-opt", "1", ""
2: "opt=0,x-opt=1" → 1, "x-opt", "0:1", expected 1, "x-opt", "0:1"
3: "opt=0,x-opt=1" → 1, "x-opt", expected 1, "x-opt"
-
1: "opt=0,opt=1,opt=,opt=,opt=2" → 1, "opt", "2", "", expected 1, "opt", "2", ""
2: "opt=0,opt=1,opt=,opt=,opt=2" → 1, "opt", "0:1:::2", expected 1, "opt", "0:1:::2"
3: "opt=0,opt=1,opt=,opt=,opt=2" → 1, "opt", expected 1, "opt"
-
1: "opt=0;" → 1, "opt", "0;", "", expected 1, "opt", "0;", ""
2: "opt=0;" → 1, "opt", "0;", expected 1, "opt", "0;"
3: "opt=0;" → 1, "opt", expected 1, "opt"
-
1: "opt;=0" → 0, "(null)", "(null)", "opt;=0", expected 0, "(null)", "(null)", "opt;=0"
2: "opt;=0" → 0, "(null)", "", expected 0, "(null)", ""
3: "opt;=0" → 0, "(null)", expected 0, "(null)"
-
1: "opt;" → 0, "(null)", "(null)", "opt;", expected 0, "(null)", "(null)", "opt;"
2: "opt;" → 0, "(null)", "", expected 0, "(null)", ""
3: "opt;" → 0, "(null)", expected 0, "(null)"
-
1: "opt=0 " → 1, "opt", "0 ", "", expected 1, "opt", "0 ", ""
2: "opt=0 " → 1, "opt", "0 ", expected 1, "opt", "0 "
3: "opt=0 " → 1, "opt", expected 1, "opt"
-
1: "opt =0" → 0, "(null)", "(null)", "opt =0", expected 0, "(null)", "(null)", "opt =0"
2: "opt =0" → 0, "(null)", "", expected 0, "(null)", ""
3: "opt =0" → 0, "(null)", expected 0, "(null)"
-
1: " opt " → 0, "(null)", "(null)", " opt ", expected 0, "(null)", "(null)", " opt "
2: " opt " → 0, "(null)", "", expected 0, "(null)", ""
3: " opt " → 0, "(null)", expected 0, "(null)"
-
1: "(null)" → 0, "(null)", "(null)", "(null)", expected 0, "(null)", "(null)", "(null)"
2: "(null)" → 0, "(null)", "", expected 0, "(null)", ""
3: "(null)" → 0, "(null)", expected 0, "(null)"
-
1: "" → 0, "(null)", "(null)", "", expected 0, "(null)", "(null)", ""
2: "" → 0, "(null)", "", expected 0, "(null)", ""
3: "" → 0, "(null)", expected 0, "(null)"
-
1: "opt=x,,,," → 1, "opt", "x", "", expected 1, "opt", "x", ""
2: "opt=x,,,," → 1, "opt", "x", expected 1, "opt", "x"
3: "opt=x,,,," → 1, "opt", expected 1, "opt"
-
1: ",,,opt=x,,,," → 1, "opt", "x", "", expected 1, "opt", "x", ""
2: ",,,opt=x,,,," → 1, "opt", "x", expected 1, "opt", "x"
3: ",,,opt=x,,,," → 1, "opt", expected 1, "opt"
-
1: "opt1=\\,opt2=\xff" → 1, "opt1", "\", "opt2=\xff", expected 1, "opt1", "\", "opt2=\xff"
2: "opt1=\\,opt2=\xff" → 1, "opt1", "\", expected 1, "opt1", "\"
3: "opt1=\\,opt2=\xff" → 1, "opt1", expected 1, "opt1"
-
1: "opt1=\\,opt2=\xff" → 1, "opt2", "\xff", "opt1=\\", expected 1, "opt2", "\xff", "opt1=\\"
2: "opt1=\\,opt2=\xff" → 1, "opt2", "\xff", expected 1, "opt2", "\xff"
3: "opt1=\\,opt2=\xff" → 1, "opt2", expected 1, "opt2"
-
/dev/disk/by-label/applé\x2fjack
/dev/disk/by-partlabel/pinkié\x20pie
/dev/disk/by-uuid/037b9d94-148e-4ee4-8d38-67bfe15bb535
/dev/disk/by-partuuid/037b9d94-148e-4ee4-8d38-67bfe15bb535
PONIES=awesome
/dev/xda1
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

<a id="on-572"></a>

## 572. test-glob-util · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-glob-util
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_glob_non_glob */
/* test_safe_glob */
/* test_glob_exists */
/* test_glob_first */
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

<a id="on-573"></a>

## 573. test-gpt · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-gpt
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_gpt_probe_ambiguous */
/* test_gpt_probe_sector_4096 */
/* test_gpt_probe_sector_512 */
/* test_gpt_probe_no_signature */
/* test_gpt_probe_too_short */
/* test_gpt_probe_empty */
/* test_override_architecture */
/* test_type_alias_same */
/* test_verity_mappings */
/* test_gpt_types_against_architectures */
✓ root-alpha
✓ root-alpha-verity
✓ root-alpha-verity-sig
✓ root-arc
✓ root-arc-verity
✓ root-arc-verity-sig
✗ root-arc-be
✗ root-arc-be-verity
✗ root-arc-be-verity-sig
✓ root-arm
✓ root-arm-verity
✓ root-arm-verity-sig
✓ root-arm64
✓ root-arm64-verity
✓ root-arm64-verity-sig
✗ root-arm64-be
✗ root-arm64-be-verity
✗ root-arm64-be-verity-sig
✗ root-arm-be
✗ root-arm-be-verity
✗ root-arm-be-verity-sig
✗ root-cris
✗ root-cris-verity
✗ root-cris-verity-sig
✓ root-ia64
✓ root-ia64-verity
✓ root-ia64-verity-sig
✓ root-loongarch64
✓ root-loongarch64-verity
✓ root-loongarch64-verity-sig
✗ root-m68k
✗ root-m68k-verity
✗ root-m68k-verity-sig
✓ root-mips
✓ root-mips-verity
✓ root-mips-verity-sig
✓ root-mips64
✓ root-mips64-verity
✓ root-mips64-verity-sig
✓ root-mips64-le
✓ root-mips64-le-verity
✓ root-mips64-le-verity-sig
✓ root-mips-le
✓ root-mips-le-verity
✓ root-mips-le-verity-sig
✗ root-nios2
✗ root-nios2-verity
✗ root-nios2-verity-sig
✓ root-parisc
✓ root-parisc-verity
✓ root-parisc-verity-sig
✗ root-parisc64
✗ root-parisc64-verity
✗ root-parisc64-verity-sig
✓ root-ppc
✓ root-ppc-verity
✓ root-ppc-verity-sig
✓ root-ppc64
✓ root-ppc64-verity
✓ root-ppc64-verity-sig
✓ root-ppc64-le
✓ root-ppc64-le-verity
✓ root-ppc64-le-verity-sig
✗ root-ppc-le
✗ root-ppc-le-verity
✗ root-ppc-le-verity-sig
✓ root-riscv32
✓ root-riscv32-verity
✓ root-riscv32-verity-sig
✓ root-riscv64
✓ root-riscv64-verity
✓ root-riscv64-verity-sig
✓ root-s390
✓ root-s390-verity
✓ root-s390-verity-sig
✓ root-s390x
✓ root-s390x-verity
✓ root-s390x-verity-sig
✗ root-sh
✗ root-sh-verity
✗ root-sh-verity-sig
✗ root-sh64
✗ root-sh64-verity
✗ root-sh64-verity-sig
✗ root-sparc
✗ root-sparc-verity
✗ root-sparc-verity-sig
✗ root-sparc64
✗ root-sparc64-verity
✗ root-sparc64-verity-sig
✓ root-tilegx
✓ root-tilegx-verity
✓ root-tilegx-verity-sig
✓ root-x86
✓ root-x86-verity
✓ root-x86-verity-sig
✓ root-x86-64
✓ root-x86-64-verity
✓ root-x86-64-verity-sig
✓ usr-alpha
✓ usr-alpha-verity
✓ usr-alpha-verity-sig
✓ usr-arc
✓ usr-arc-verity
✓ usr-arc-verity-sig
✗ usr-arc-be
✗ usr-arc-be-verity
✗ usr-arc-be-verity-sig
✓ usr-arm
✓ usr-arm-verity
✓ usr-arm-verity-sig
✓ usr-arm64
✓ usr-arm64-verity
✓ usr-arm64-verity-sig
✗ usr-arm64-be
✗ usr-arm64-be-verity
✗ usr-arm64-be-verity-sig
✗ usr-arm-be
✗ usr-arm-be-verity
✗ usr-arm-be-verity-sig
✗ usr-cris
✗ usr-cris-verity
✗ usr-cris-verity-sig
✓ usr-ia64
✓ usr-ia64-verity
✓ usr-ia64-verity-sig
✓ usr-loongarch64
✓ usr-loongarch64-verity
✓ usr-loongarch64-verity-sig
✗ usr-m68k
✗ usr-m68k-verity
✗ usr-m68k-verity-sig
✓ usr-mips
✓ usr-mips-verity
✓ usr-mips-verity-sig
✓ usr-mips64
✓ usr-mips64-verity
✓ usr-mips64-verity-sig
✓ usr-mips64-le
✓ usr-mips64-le-verity
✓ usr-mips64-le-verity-sig
✓ usr-mips-le
✓ usr-mips-le-verity
✓ usr-mips-le-verity-sig
✗ usr-nios2
✗ usr-nios2-verity
✗ usr-nios2-verity-sig
✓ usr-parisc
✓ usr-parisc-verity
✓ usr-parisc-verity-sig
✗ usr-parisc64
✗ usr-parisc64-verity
✗ usr-parisc64-verity-sig
✓ usr-ppc
✓ usr-ppc-verity
✓ usr-ppc-verity-sig
✓ usr-ppc64
✓ usr-ppc64-verity
✓ usr-ppc64-verity-sig
✓ usr-ppc64-le
✓ usr-ppc64-le-verity
✓ usr-ppc64-le-verity-sig
✗ usr-ppc-le
✗ usr-ppc-le-verity
✗ usr-ppc-le-verity-sig
✓ usr-riscv32
✓ usr-riscv32-verity
✓ usr-riscv32-verity-sig
✓ usr-riscv64
✓ usr-riscv64-verity
✓ usr-riscv64-verity-sig
✓ usr-s390
✓ usr-s390-verity
✓ usr-s390-verity-sig
✓ usr-s390x
✓ usr-s390x-verity
✓ usr-s390x-verity-sig
✗ usr-sh
✗ usr-sh-verity
✗ usr-sh-verity-sig
✗ usr-sh64
✗ usr-sh64-verity
✗ usr-sh64-verity-sig
✗ usr-sparc
✗ usr-sparc-verity
✗ usr-sparc-verity-sig
✗ usr-sparc64
✗ usr-sparc64-verity
✗ usr-sparc64-verity-sig
✓ usr-tilegx
✓ usr-tilegx-verity
✓ usr-tilegx-verity-sig
✓ usr-x86
✓ usr-x86-verity
✓ usr-x86-verity-sig
✓ usr-x86-64
✓ usr-x86-64-verity
✓ usr-x86-64-verity-sig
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

<a id="on-574"></a>

## 574. test-group-record-nss · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-group-record-nss
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_nss_group_alias_fuzzy_match */
/* test_nss_group_null_alias_noop */
/* test_nss_group_alias_same_as_canonical_noop */
/* test_nss_group_alias_realm */
/* test_nss_group_invalid_alias */
/* test_nss_group_alias */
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

<a id="on-575"></a>

## 575. test-gunicode · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-gunicode
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_unichar_iswide */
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

<a id="on-576"></a>

## 576. test-hash-funcs · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-hash-funcs
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_path_hash_set */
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

<a id="on-577"></a>

## 577. test-hashmap · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-hashmap
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_path_hashmap */
/* test_hashmap_reserve */
/* test_hashmap_clear */
/* test_hashmap_steal_first */
/* test_hashmap_steal_first_key */
/* test_hashmap_first_key */
/* test_hashmap_first */
/* test_hashmap_free */
/* test_hashmap_free (fast, 240 entries) */
string_hash_ops test took 189us
custom_free_hash_ops test took 249us
/* test_hashmap_many */
/* test_hashmap_many (fast) */
trivial_hashmap_ops 240 <= 481 * 0.8 = 384.8
test took 377us
crippled_hashmap_ops 140 <= 240 * 0.8 = 192
test took 243us
/* test_hashmap_get2 */
/* test_hashmap_get */
/* test_hashmap_size */
/* test_hashmap_isempty */
/* test_hashmap_contains */
/* test_hashmap_merge */
/* test_hashmap_foreach */
/* test_hashmap_foreach_key */
/* test_hashmap_ensure_allocated */
Assertion '(*h)->hash_ops == (hash_ops ?: &trivial_hash_ops)' failed at src/basic/hashmap.c:846, function hashmap_base_ensure_allocated(). Aborting.
/* test_hashmap_remove_and_replace */
/* test_hashmap_remove_and_put */
/* test_hashmap_remove_value */
/* test_hashmap_remove2 */
/* test_hashmap_remove1 */
/* test_hashmap_put */
/* test_hashmap_update */
/* test_hashmap_move */
/* test_hashmap_move_one */
/* test_hashmap_get_strv */
/* test_hashmap_copy */
/* test_hashmap_ensure_replace */
/* test_hashmap_replace */
/* test_hashmap_put_strdup_null */
/* test_hashmap_put_strdup */
/* test_iterated_cache */
/* test_string_compare_func */
/* test_trivial_compare_func */
/* test_uint64_compare_func */
/* test_ordered_hashmap_next */
/* test_ensure_extern_ordered_hashmap_tests */
/* test_ordered_hashmap_dump_sorted */
/* test_string_strv_ordered_hashmap */
/* test_path_ordered_hashmap */
/* test_ordered_hashmap_reserve */
/* test_ordered_hashmap_clear */
/* test_ordered_hashmap_steal_first */
/* test_ordered_hashmap_steal_first_key */
/* test_ordered_hashmap_first_key */
/* test_ordered_hashmap_first */
/* test_ordered_hashmap_free */
/* test_ordered_hashmap_free (fast, 240 entries) */
string_hash_ops test took 182us
custom_free_hash_ops test took 441us
/* test_ordered_hashmap_many */
/* test_ordered_hashmap_many (fast) */
trivial_ordered_hashmap_ops 240 <= 327 * 0.8 = 261.6
test took 352us
crippled_ordered_hashmap_ops 140 <= 327 * 0.8 = 261.6
test took 221us
/* test_ordered_hashmap_get2 */
/* test_ordered_hashmap_get */
/* test_ordered_hashmap_size */
/* test_ordered_hashmap_isempty */
/* test_ordered_hashmap_contains */
/* test_ordered_hashmap_merge */
/* test_ordered_hashmap_foreach */
/* test_ordered_hashmap_foreach_key */
/* test_ordered_hashmap_ensure_allocated */
Assertion '(*h)->hash_ops == (hash_ops ?: &trivial_hash_ops)' failed at src/basic/hashmap.c:846, function hashmap_base_ensure_allocated(). Aborting.
/* test_ordered_hashmap_remove_and_replace */
/* test_ordered_hashmap_remove_and_put */
/* test_ordered_hashmap_remove_value */
/* test_ordered_hashmap_remove2 */
/* test_ordered_hashmap_remove1 */
/* test_ordered_hashmap_put */
/* test_ordered_hashmap_update */
/* test_ordered_hashmap_move */
/* test_ordered_hashmap_move_one */
/* test_ordered_hashmap_get_strv */
/* test_ordered_hashmap_copy */
/* test_ordered_hashmap_ensure_replace */
/* test_ordered_hashmap_replace */
/* test_ensure_extern_hashmap_tests */
/* test_hashmap_dump_sorted */
/* test_string_strv_hashmap */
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

<a id="on-578"></a>

## 578. test-hexdecoct · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-hexdecoct
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_base64withwithouturl */
/* test_hexdump */
/* test_unbase64mem */
/* test_base64_append */
/* test_base64mem_linebreak */
/* test_base64mem */
/* test_unbase32hexmem */
/* test_base32hexmem */
/* test_unhexmem */
/* test_hexmem */
/* test_undecchar */
/* test_decchar */
/* test_unoctchar */
/* test_octchar */
/* test_unbase64char */
/* test_base64char */
/* test_unbase32hexchar */
/* test_base32hexchar */
/* test_unhexchar */
/* test_hexchar */
0000  00                                                .               
0000  78                                                x               
0000  78                                                x               
0000  78 00                                             x.              
0000  66 6f 6f 62 61 72 00                              foobar.         
0000  66 6f 6f 62 61 72                                 foobar          
0000  66 0a 6f 62 61 72 00                              f.obar.         
0000  66 0a 6f 62 61 72                                 f.obar          
0000  78 78 78 78 78 78 78 78  78 78 78 78 78 78 78 78  xxxxxxxxxxxxxxxx
0010  78 78 78 78 79 7a 00                              xxxxyz.         
0000  00 02 04 06 08 0a 0c 0e  10 12 14 16 18 1a 1c 1e  ................
0010  20 22 24 26 28 2a 2c 2e  30 32 34 36 38 3a 3c 3e   "$&(*,.02468:<>
0020  40 42 44 46 48 4a 4c 4e  50 52 54 56 58 5a 5c 5e  @BDFHJLNPRTVXZ\^
0030  60 62 64 66 68 6a 6c 6e  70 72 74 76 78 7a 7c 7e  `bdfhjlnprtvxz|~
0040  80 82 84 86 88 8a 8c 8e  90 92 94 96 98 9a 9c 9e  ................
0050  a0 a2 a4 a6 a8 aa ac ae  b0 b2 b4 b6 b8 ba bc be  ................
0060  c0 c2 c4 c6 c8 ca cc ce  d0 d2 d4 d6 d8 da dc de  ................
0070  e0 e2 e4 e6 e8 ea ec ee  f0 f2 f4 f6 f8 fa fc fe  ................
0080  00 02 04 06 08 0a 0c 0e  10 12 14 16 18 1a 1c 1e  ................
0090  20 22                                              "              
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

<a id="on-579"></a>

## 579. test-hmac · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-hmac
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_hmac */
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

<a id="on-581"></a>

## 581. test-hostname-util · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-hostname-util
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_machine_tags_from_string */
/* test_machine_tag_list_is_valid */
/* test_machine_tag_is_valid */
/* test_split_user_at_host */
/* test_hostname_cleanup */
/* test_hostname_is_valid */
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

<a id="on-582"></a>

## 582. test-id128 · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-id128
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_ID128_REFUSE_NULL */
/* test_id128_at */
/* test_benchmark_sd_id128_get_machine_app_specific */
/* test_benchmark_sd_id128_get_machine_app_specific (1000 iterations) */
4.484000 μs each
/* test_sd_id128_get_invocation */
Failed to get invocation ID, ignoring: No such device or address
Failed to get invocation ID, ignoring: No such device or address
Failed to get invocation ID, ignoring: No such device or address
Failed to get invocation ID, ignoring: No such device or address
/* test_id128 */
random: 0f31c21b60024208802098da684ce0ab
waldi: 0102030405060708090a0b0c0d0e0f10
waldi2: 0102030405060708090a0b0c0d0e0f10
waldi3: 01020304-0506-0708-090a-0b0c0d0e0f10
waldi4: 01020304-0506-0708-090a-0b0c0d0e0f10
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

<a id="on-583"></a>

## 583. test-image-filter · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-image-filter
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_image_filter_test_verity_explicit */
/* test_image_filter_test_verity_fallback */
/* test_image_filter_test_basic */
/* test_image_filter */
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

<a id="on-584"></a>

## 584. test-image-policy · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-image-policy
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_image_policy_new_from_dissected */
/* test_partition_policy_determine_fstype */
/* test_image_policy_ignore_designators */
- → - vs. -
- → - vs. -
* → root=ignore:=open vs. root=ignore:=open
* → root=ignore:usr=ignore:=open vs. root=ignore:usr=ignore:=open
~ → esp=ignore:var=ignore:=absent vs. esp=ignore:var=ignore:=absent
/* test_image_policy_union */
root=verity+signed:=unused+absent U root=verity+signed:=unused+absent → root=verity+signed:=unused+absent vs. root=verity+signed:=unused+absent
root=verity+signed:=unused+absent U root=signed:=unused+absent → root=verity+signed:=unused+absent vs. root=verity+signed:=unused+absent
root=verity+signed:=unused+absent U root=verity:=unused+absent → root=verity+signed:=unused+absent vs. root=verity+signed:=unused+absent
root=signed:=unused+absent U root=verity:=unused+absent → root=verity+signed:=unused+absent vs. root=verity+signed:=unused+absent
root=signed:=absent U root=verity:=unused → root=verity+signed:=unused+absent vs. root=verity+signed:=unused+absent
root=verity+signed+encrypted+encryptedwithintegrity+unprotected+unused+absent:=unused+absent U root=verity:=unused+absent → root=verity+signed+encrypted+encryptedwithintegrity+unprotected+unused+absent:=unused+absent vs. root=-:=unused+absent
root=verity+signed+encrypted+encryptedwithintegrity+unprotected+unused+absent:=unused+absent U =verity+unused+absent → root=verity+signed+encrypted+encryptedwithintegrity+unprotected+unused+absent:=verity+unused+absent vs. root=-:=verity+unused+absent
root=verity+signed+encrypted+encryptedwithintegrity+unprotected+unused+absent:usr=absent:=unused+absent U root=verity+signed+encrypted+encryptedwithintegrity+unprotected+unused+absent:usr=absent:=unused+absent → root=verity+signed+encrypted+encryptedwithintegrity+unprotected+unused+absent:usr=absent:=unused+absent vs. root=-:usr=absent:=unused+absent
/* test_image_policy_intersect */
=unused+absent ^ =unused+absent → =unused+absent vs. =unused+absent
=unused+absent ^ =unused+absent → =unused+absent vs. =unused+absent
=verity+signed+encrypted+encryptedwithintegrity+unprotected+unused+absent ^ =verity+signed+encrypted+encryptedwithintegrity+unprotected+unused+absent → =verity+signed+encrypted+encryptedwithintegrity+unprotected+unused+absent vs. =-
=absent ^ =absent → =absent vs. =absent
root=verity+signed:=unused+absent ^ root=verity+signed:=unused+absent → root=verity+signed:=unused+absent vs. root=verity+signed:=unused+absent
root=verity+signed:=unused+absent ^ root=signed:=unused+absent → root=signed:=unused+absent vs. root=signed:=unused+absent
root=verity+signed:=unused+absent ^ root=verity:=unused+absent → root=verity:=unused+absent vs. root=verity:=unused+absent
root=verity+signed+encrypted+encryptedwithintegrity+unprotected+unused+absent:=unused+absent ^ root=verity:=unused+absent → root=verity:=unused+absent vs. root=verity:=unused+absent
root=verity+signed+encrypted+encryptedwithintegrity+unprotected+unused+absent:=unused+absent ^ =verity+unused+absent → root=verity+unused+absent:=unused+absent vs. root=verity+unused+absent:=unused+absent
/* test_extend */
/* test_test_image_policy_to_string */
*
	root → n/a (exhaustively: open)
	usr → n/a (exhaustively: open)
	home → n/a (exhaustively: encrypted+encryptedwithintegrity+unprotected+unused+absent)
	srv → n/a (exhaustively: encrypted+encryptedwithintegrity+unprotected+unused+absent)
	esp → n/a (exhaustively: encrypted+encryptedwithintegrity+unprotected+unused+absent)
	xbootldr → n/a (exhaustively: encrypted+encryptedwithintegrity+unprotected+unused+absent)
	swap → n/a (exhaustively: encrypted+encryptedwithintegrity+unprotected+unused+absent)
	root-verity → n/a (exhaustively: unprotected+unused+absent)
	usr-verity → n/a (exhaustively: unprotected+unused+absent)
	root-verity-sig → n/a (exhaustively: unprotected+unused+absent)
	usr-verity-sig → n/a (exhaustively: unprotected+unused+absent)
	tmp → n/a (exhaustively: encrypted+encryptedwithintegrity+unprotected+unused+absent)
	var → n/a (exhaustively: encrypted+encryptedwithintegrity+unprotected+unused+absent)
	default → open
-
	root → n/a (exhaustively: ignore)
	usr → n/a (exhaustively: ignore)
	home → n/a (exhaustively: ignore)
	srv → n/a (exhaustively: ignore)
	esp → n/a (exhaustively: ignore)
	xbootldr → n/a (exhaustively: ignore)
	swap → n/a (exhaustively: ignore)
	root-verity → n/a (exhaustively: ignore)
	usr-verity → n/a (exhaustively: ignore)
	root-verity-sig → n/a (exhaustively: ignore)
	usr-verity-sig → n/a (exhaustively: ignore)
	tmp → n/a (exhaustively: ignore)
	var → n/a (exhaustively: ignore)
	default → ignore
~
	root → n/a (exhaustively: absent)
	usr → n/a (exhaustively: absent)
	home → n/a (exhaustively: absent)
	srv → n/a (exhaustively: absent)
	esp → n/a (exhaustively: absent)
	xbootldr → n/a (exhaustively: absent)
	swap → n/a (exhaustively: absent)
	root-verity → n/a (exhaustively: absent)
	usr-verity → n/a (exhaustively: absent)
	root-verity-sig → n/a (exhaustively: absent)
	usr-verity-sig → n/a (exhaustively: absent)
	tmp → n/a (exhaustively: absent)
	var → n/a (exhaustively: absent)
	default → absent
sysext → root=verity+signed+encrypted+encryptedwithintegrity+unprotected+absent:usr=verity+signed+encrypted+encryptedwithintegrity+unprotected+absent (aka root=verity+signed+encrypted+encryptedwithintegrity+unprotected+absent:usr=verity+signed+encrypted+encryptedwithintegrity+unprotected+absent:=unused+absent)
	root → verity+signed+encrypted+encryptedwithintegrity+unprotected+absent
	usr → verity+signed+encrypted+encryptedwithintegrity+unprotected+absent
	home → n/a (exhaustively: ignore)
	srv → n/a (exhaustively: ignore)
	esp → n/a (exhaustively: ignore)
	xbootldr → n/a (exhaustively: ignore)
	swap → n/a (exhaustively: ignore)
	root-verity → unprotected+absent
	usr-verity → unprotected+absent
	root-verity-sig → unprotected+absent
	usr-verity-sig → unprotected+absent
	tmp → n/a (exhaustively: ignore)
	var → n/a (exhaustively: ignore)
	default → ignore
sysext-strict → root=signed+absent:usr=signed+absent (aka root=signed+absent:usr=signed+absent:=unused+absent)
	root → signed+absent
	usr → signed+absent
	home → n/a (exhaustively: ignore)
	srv → n/a (exhaustively: ignore)
	esp → n/a (exhaustively: ignore)
	xbootldr → n/a (exhaustively: ignore)
	swap → n/a (exhaustively: ignore)
	root-verity → unprotected+absent
	usr-verity → unprotected+absent
	root-verity-sig → unprotected+absent
	usr-verity-sig → unprotected+absent
	tmp → n/a (exhaustively: ignore)
	var → n/a (exhaustively: ignore)
	default → ignore
confext → root=verity+signed+encrypted+encryptedwithintegrity+unprotected+absent (aka root=verity+signed+encrypted+encryptedwithintegrity+unprotected+absent:=unused+absent)
	root → verity+signed+encrypted+encryptedwithintegrity+unprotected+absent
	usr → n/a (exhaustively: ignore)
	home → n/a (exhaustively: ignore)
	srv → n/a (exhaustively: ignore)
	esp → n/a (exhaustively: ignore)
	xbootldr → n/a (exhaustively: ignore)
	swap → n/a (exhaustively: ignore)
	root-verity → unprotected+absent
	usr-verity → n/a (exhaustively: ignore)
	root-verity-sig → unprotected+absent
	usr-verity-sig → n/a (exhaustively: ignore)
	tmp → n/a (exhaustively: ignore)
	var → n/a (exhaustively: ignore)
	default → ignore
confext-strict → root=signed+absent (aka root=signed+absent:=unused+absent)
	root → signed+absent
	usr → n/a (exhaustively: ignore)
	home → n/a (exhaustively: ignore)
	srv → n/a (exhaustively: ignore)
	esp → n/a (exhaustively: ignore)
	xbootldr → n/a (exhaustively: ignore)
	swap → n/a (exhaustively: ignore)
	root-verity → unprotected+absent
	usr-verity → n/a (exhaustively: ignore)
	root-verity-sig → unprotected+absent
	usr-verity-sig → n/a (exhaustively: ignore)
	tmp → n/a (exhaustively: ignore)
	var → n/a (exhaustively: ignore)
	default → ignore
container → root=verity+signed+encrypted+encryptedwithintegrity+unprotected+absent:usr=verity+signed+encrypted+encryptedwithintegrity+unprotected+absent:home=encrypted+encryptedwithintegrity+unprotected+absent:srv=encrypted+encryptedwithintegrity+unprotected+absent:esp=unprotected+absent:xbootldr=unprotected+absent:tmp=encrypted+encryptedwithintegrity+unprotected+absent:var=encrypted+encryptedwithintegrity+unprotected+absent (aka root=verity+signed+encrypted+encryptedwithintegrity+unprotected+absent:usr=verity+signed+encrypted+encryptedwithintegrity+unprotected+absent:home=encrypted+encryptedwithintegrity+unprotected+absent:srv=encrypted+encryptedwithintegrity+unprotected+absent:esp=unprotected+absent:xbootldr=unprotected+absent:tmp=encrypted+encryptedwithintegrity+unprotected+absent:var=encrypted+encryptedwithintegrity+unprotected+absent:=unused+absent)
	root → verity+signed+encrypted+encryptedwithintegrity+unprotected+absent
	usr → verity+signed+encrypted+encryptedwithintegrity+unprotected+absent
	home → encrypted+encryptedwithintegrity+unprotected+absent
	srv → encrypted+encryptedwithintegrity+unprotected+absent
	esp → unprotected+absent
	xbootldr → unprotected+absent
	swap → n/a (exhaustively: ignore)
	root-verity → unprotected+absent
	usr-verity → unprotected+absent
	root-verity-sig → unprotected+absent
	usr-verity-sig → unprotected+absent
	tmp → encrypted+encryptedwithintegrity+unprotected+absent
	var → encrypted+encryptedwithintegrity+unprotected+absent
	default → ignore
host → root=verity+signed+encrypted+encryptedwithintegrity+unprotected+absent:usr=verity+signed+encrypted+encryptedwithintegrity+unprotected+absent:home=encrypted+encryptedwithintegrity+unprotected+absent:srv=encrypted+encryptedwithintegrity+unprotected+absent:esp=unprotected+absent:xbootldr=unprotected+absent:swap=encrypted+encryptedwithintegrity+unprotected+absent:tmp=encrypted+encryptedwithintegrity+unprotected+absent:var=encrypted+encryptedwithintegrity+unprotected+absent (aka root=verity+signed+encrypted+encryptedwithintegrity+unprotected+absent:usr=verity+signed+encrypted+encryptedwithintegrity+unprotected+absent:home=encrypted+encryptedwithintegrity+unprotected+absent:srv=encrypted+encryptedwithintegrity+unprotected+absent:esp=unprotected+absent:xbootldr=unprotected+absent:swap=encrypted+encryptedwithintegrity+unprotected+absent:tmp=encrypted+encryptedwithintegrity+unprotected+absent:var=encrypted+encryptedwithintegrity+unprotected+absent:=unused+absent)
	root → verity+signed+encrypted+encryptedwithintegrity+unprotected+absent
	usr → verity+signed+encrypted+encryptedwithintegrity+unprotected+absent
	home → encrypted+encryptedwithintegrity+unprotected+absent
	srv → encrypted+encryptedwithintegrity+unprotected+absent
	esp → unprotected+absent
	xbootldr → unprotected+absent
	swap → encrypted+encryptedwithintegrity+unprotected+absent
	root-verity → unprotected+absent
	usr-verity → unprotected+absent
	root-verity-sig → unprotected+absent
	usr-verity-sig → unprotected+absent
	tmp → encrypted+encryptedwithintegrity+unprotected+absent
	var → encrypted+encryptedwithintegrity+unprotected+absent
	default → ignore
service → root=verity+signed+encrypted+encryptedwithintegrity+unprotected+absent:usr=verity+signed+encrypted+encryptedwithintegrity+unprotected+absent:home=encrypted+encryptedwithintegrity+unprotected+absent:srv=encrypted+encryptedwithintegrity+unprotected+absent:tmp=encrypted+encryptedwithintegrity+unprotected+absent:var=encrypted+encryptedwithintegrity+unprotected+absent (aka root=verity+signed+encrypted+encryptedwithintegrity+unprotected+absent:usr=verity+signed+encrypted+encryptedwithintegrity+unprotected+absent:home=encrypted+encryptedwithintegrity+unprotected+absent:srv=encrypted+encryptedwithintegrity+unprotected+absent:tmp=encrypted+encryptedwithintegrity+unprotected+absent:var=encrypted+encryptedwithintegrity+unprotected+absent:=unused+absent)
	root → verity+signed+encrypted+encryptedwithintegrity+unprotected+absent
	usr → verity+signed+encrypted+encryptedwithintegrity+unprotected+absent
	home → encrypted+encryptedwithintegrity+unprotected+absent
	srv → encrypted+encryptedwithintegrity+unprotected+absent
	esp → n/a (exhaustively: ignore)
	xbootldr → n/a (exhaustively: ignore)
	swap → n/a (exhaustively: ignore)
	root-verity → unprotected+absent
	usr-verity → unprotected+absent
	root-verity-sig → unprotected+absent
	usr-verity-sig → unprotected+absent
	tmp → encrypted+encryptedwithintegrity+unprotected+absent
	var → encrypted+encryptedwithintegrity+unprotected+absent
	default → ignore
null → * (aka =verity+signed+encrypted+encryptedwithintegrity+unprotected+unused+absent)
	root → open
	usr → open
	home → encrypted+encryptedwithintegrity+unprotected+unused+absent
	srv → encrypted+encryptedwithintegrity+unprotected+unused+absent
	esp → encrypted+encryptedwithintegrity+unprotected+unused+absent
	xbootldr → encrypted+encryptedwithintegrity+unprotected+unused+absent
	swap → encrypted+encryptedwithintegrity+unprotected+unused+absent
	root-verity → unprotected+unused+absent
	usr-verity → unprotected+unused+absent
	root-verity-sig → unprotected+unused+absent
	usr-verity-sig → unprotected+unused+absent
	tmp → encrypted+encryptedwithintegrity+unprotected+unused+absent
	var → encrypted+encryptedwithintegrity+unprotected+unused+absent
	default → open
 → - (aka =unused+absent)
	root → n/a (exhaustively: ignore)
	usr → n/a (exhaustively: ignore)
	home → n/a (exhaustively: ignore)
	srv → n/a (exhaustively: ignore)
	esp → n/a (exhaustively: ignore)
	xbootldr → n/a (exhaustively: ignore)
	swap → n/a (exhaustively: ignore)
	root-verity → n/a (exhaustively: ignore)
	usr-verity → n/a (exhaustively: ignore)
	root-verity-sig → n/a (exhaustively: ignore)
	usr-verity-sig → n/a (exhaustively: ignore)
	tmp → n/a (exhaustively: ignore)
	var → n/a (exhaustively: ignore)
	default → ignore
-
	root → n/a (exhaustively: ignore)
	usr → n/a (exhaustively: ignore)
	home → n/a (exhaustively: ignore)
	srv → n/a (exhaustively: ignore)
	esp → n/a (exhaustively: ignore)
	xbootldr → n/a (exhaustively: ignore)
	swap → n/a (exhaustively: ignore)
	root-verity → n/a (exhaustively: ignore)
	usr-verity → n/a (exhaustively: ignore)
	root-verity-sig → n/a (exhaustively: ignore)
	usr-verity-sig → n/a (exhaustively: ignore)
	tmp → n/a (exhaustively: ignore)
	var → n/a (exhaustively: ignore)
	default → ignore
*
	root → n/a (exhaustively: open)
	usr → n/a (exhaustively: open)
	home → n/a (exhaustively: encrypted+encryptedwithintegrity+unprotected+unused+absent)
	srv → n/a (exhaustively: encrypted+encryptedwithintegrity+unprotected+unused+absent)
	esp → n/a (exhaustively: encrypted+encryptedwithintegrity+unprotected+unused+absent)
	xbootldr → n/a (exhaustively: encrypted+encryptedwithintegrity+unprotected+unused+absent)
	swap → n/a (exhaustively: encrypted+encryptedwithintegrity+unprotected+unused+absent)
	root-verity → n/a (exhaustively: unprotected+unused+absent)
	usr-verity → n/a (exhaustively: unprotected+unused+absent)
	root-verity-sig → n/a (exhaustively: unprotected+unused+absent)
	usr-verity-sig → n/a (exhaustively: unprotected+unused+absent)
	tmp → n/a (exhaustively: encrypted+encryptedwithintegrity+unprotected+unused+absent)
	var → n/a (exhaustively: encrypted+encryptedwithintegrity+unprotected+unused+absent)
	default → open
~
	root → n/a (exhaustively: absent)
	usr → n/a (exhaustively: absent)
	home → n/a (exhaustively: absent)
	srv → n/a (exhaustively: absent)
	esp → n/a (exhaustively: absent)
	xbootldr → n/a (exhaustively: absent)
	swap → n/a (exhaustively: absent)
	root-verity → n/a (exhaustively: absent)
	usr-verity → n/a (exhaustively: absent)
	root-verity-sig → n/a (exhaustively: absent)
	usr-verity-sig → n/a (exhaustively: absent)
	tmp → n/a (exhaustively: absent)
	var → n/a (exhaustively: absent)
	default → absent
swap=open
	root → n/a (exhaustively: ignore)
	usr → n/a (exhaustively: ignore)
	home → n/a (exhaustively: ignore)
	srv → n/a (exhaustively: ignore)
	esp → n/a (exhaustively: ignore)
	xbootldr → n/a (exhaustively: ignore)
	swap → encrypted+encryptedwithintegrity+unprotected+unused+absent
	root-verity → n/a (exhaustively: ignore)
	usr-verity → n/a (exhaustively: ignore)
	root-verity-sig → n/a (exhaustively: ignore)
	usr-verity-sig → n/a (exhaustively: ignore)
	tmp → n/a (exhaustively: ignore)
	var → n/a (exhaustively: ignore)
	default → ignore
swap=open:root=signed → root=signed:swap=open (aka root=signed:swap=verity+signed+encrypted+encryptedwithintegrity+unprotected+unused+absent:=unused+absent)
	root → signed
	usr → n/a (exhaustively: ignore)
	home → n/a (exhaustively: ignore)
	srv → n/a (exhaustively: ignore)
	esp → n/a (exhaustively: ignore)
	xbootldr → n/a (exhaustively: ignore)
	swap → encrypted+encryptedwithintegrity+unprotected+unused+absent
	root-verity → unprotected
	usr-verity → n/a (exhaustively: ignore)
	root-verity-sig → unprotected
	usr-verity-sig → n/a (exhaustively: ignore)
	tmp → n/a (exhaustively: ignore)
	var → n/a (exhaustively: ignore)
	default → ignore
swap=open:root=signed+read-only-on+growfs-off:=absent → root=signed+read-only-on+growfs-off:swap=open:=absent (aka root=signed+read-only-on+growfs-off:swap=verity+signed+encrypted+encryptedwithintegrity+unprotected+unused+absent:=absent)
	root → signed+read-only-on+growfs-off
	usr → n/a (exhaustively: absent)
	home → n/a (exhaustively: absent)
	srv → n/a (exhaustively: absent)
	esp → n/a (exhaustively: absent)
	xbootldr → n/a (exhaustively: absent)
	swap → encrypted+encryptedwithintegrity+unprotected+unused+absent
	root-verity → unprotected+read-only-on+growfs-off
	usr-verity → n/a (exhaustively: absent)
	root-verity-sig → unprotected+read-only-on+growfs-off
	usr-verity-sig → n/a (exhaustively: absent)
	tmp → n/a (exhaustively: absent)
	var → n/a (exhaustively: absent)
	default → absent
=- → * (aka =-)
	root → n/a (exhaustively: open)
	usr → n/a (exhaustively: open)
	home → n/a (exhaustively: encrypted+encryptedwithintegrity+unprotected+unused+absent)
	srv → n/a (exhaustively: encrypted+encryptedwithintegrity+unprotected+unused+absent)
	esp → n/a (exhaustively: encrypted+encryptedwithintegrity+unprotected+unused+absent)
	xbootldr → n/a (exhaustively: encrypted+encryptedwithintegrity+unprotected+unused+absent)
	swap → n/a (exhaustively: encrypted+encryptedwithintegrity+unprotected+unused+absent)
	root-verity → n/a (exhaustively: unprotected+unused+absent)
	usr-verity → n/a (exhaustively: unprotected+unused+absent)
	root-verity-sig → n/a (exhaustively: unprotected+unused+absent)
	usr-verity-sig → n/a (exhaustively: unprotected+unused+absent)
	tmp → n/a (exhaustively: encrypted+encryptedwithintegrity+unprotected+unused+absent)
	var → n/a (exhaustively: encrypted+encryptedwithintegrity+unprotected+unused+absent)
	default → -
= → * (aka =-)
	root → n/a (exhaustively: open)
	usr → n/a (exhaustively: open)
	home → n/a (exhaustively: encrypted+encryptedwithintegrity+unprotected+unused+absent)
	srv → n/a (exhaustively: encrypted+encryptedwithintegrity+unprotected+unused+absent)
	esp → n/a (exhaustively: encrypted+encryptedwithintegrity+unprotected+unused+absent)
	xbootldr → n/a (exhaustively: encrypted+encryptedwithintegrity+unprotected+unused+absent)
	swap → n/a (exhaustively: encrypted+encryptedwithintegrity+unprotected+unused+absent)
	root-verity → n/a (exhaustively: unprotected+unused+absent)
	usr-verity → n/a (exhaustively: unprotected+unused+absent)
	root-verity-sig → n/a (exhaustively: unprotected+unused+absent)
	usr-verity-sig → n/a (exhaustively: unprotected+unused+absent)
	tmp → n/a (exhaustively: encrypted+encryptedwithintegrity+unprotected+unused+absent)
	var → n/a (exhaustively: encrypted+encryptedwithintegrity+unprotected+unused+absent)
	default → -
root=ext4+squashfs+verity → root=verity+ext4+squashfs (aka root=verity+ext4+squashfs:=unused+absent)
	root → verity+ext4+squashfs
	usr → n/a (exhaustively: ignore)
	home → n/a (exhaustively: ignore)
	srv → n/a (exhaustively: ignore)
	esp → n/a (exhaustively: ignore)
	xbootldr → n/a (exhaustively: ignore)
	swap → n/a (exhaustively: ignore)
	root-verity → unprotected
	usr-verity → n/a (exhaustively: ignore)
	root-verity-sig → n/a (exhaustively: ignore)
	usr-verity-sig → n/a (exhaustively: ignore)
	tmp → n/a (exhaustively: ignore)
	var → n/a (exhaustively: ignore)
	default → ignore
usr=encrypted+erofs+read-only-off → usr=encrypted+read-only-off+erofs (aka usr=encrypted+read-only-off+erofs:=unused+absent)
	root → n/a (exhaustively: ignore)
	usr → encrypted+read-only-off+erofs
	home → n/a (exhaustively: ignore)
	srv → n/a (exhaustively: ignore)
	esp → n/a (exhaustively: ignore)
	xbootldr → n/a (exhaustively: ignore)
	swap → n/a (exhaustively: ignore)
	root-verity → n/a (exhaustively: ignore)
	usr-verity → n/a (exhaustively: ignore)
	root-verity-sig → n/a (exhaustively: ignore)
	usr-verity-sig → n/a (exhaustively: ignore)
	tmp → n/a (exhaustively: ignore)
	var → n/a (exhaustively: ignore)
	default → ignore
home=unprotected+btrfs
	root → n/a (exhaustively: ignore)
	usr → n/a (exhaustively: ignore)
	home → unprotected+btrfs
	srv → n/a (exhaustively: ignore)
	esp → n/a (exhaustively: ignore)
	xbootldr → n/a (exhaustively: ignore)
	swap → n/a (exhaustively: ignore)
	root-verity → n/a (exhaustively: ignore)
	usr-verity → n/a (exhaustively: ignore)
	root-verity-sig → n/a (exhaustively: ignore)
	usr-verity-sig → n/a (exhaustively: ignore)
	tmp → n/a (exhaustively: ignore)
	var → n/a (exhaustively: ignore)
	default → ignore
=vfat+erofs → =erofs+vfat
	root → n/a (exhaustively: open+erofs+vfat)
	usr → n/a (exhaustively: open+erofs+vfat)
	home → n/a (exhaustively: encrypted+encryptedwithintegrity+unprotected+unused+absent+erofs+vfat)
	srv → n/a (exhaustively: encrypted+encryptedwithintegrity+unprotected+unused+absent+erofs+vfat)
	esp → n/a (exhaustively: encrypted+encryptedwithintegrity+unprotected+unused+absent+erofs+vfat)
	xbootldr → n/a (exhaustively: encrypted+encryptedwithintegrity+unprotected+unused+absent+erofs+vfat)
	swap → n/a (exhaustively: encrypted+encryptedwithintegrity+unprotected+unused+absent+erofs+vfat)
	root-verity → n/a (exhaustively: unprotected+unused+absent+erofs+vfat)
	usr-verity → n/a (exhaustively: unprotected+unused+absent+erofs+vfat)
	root-verity-sig → n/a (exhaustively: unprotected+unused+absent+erofs+vfat)
	usr-verity-sig → n/a (exhaustively: unprotected+unused+absent+erofs+vfat)
	tmp → n/a (exhaustively: encrypted+encryptedwithintegrity+unprotected+unused+absent+erofs+vfat)
	var → n/a (exhaustively: encrypted+encryptedwithintegrity+unprotected+unused+absent+erofs+vfat)
	default → erofs+vfat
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

<a id="on-585"></a>

## 585. test-import-util · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-import-util
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_import_url_change_suffix */
/* test_import_url_last_component */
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

<a id="on-586"></a>

## 586. test-in-addr-prefix-util · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-in-addr-prefix-util
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_in_addr_prefixes */
/* test_config_parse_in_addr_prefixes() */
/* test_in_addr_prefixes_reduce() */
/* test_in_addr_to_string_prefix */
test_in_addr_prefix_to_string_one: 192.168.0.1/0 == 192.168.0.1/0
test_in_addr_prefix_to_string_one: 192.168.0.1/1 == 192.168.0.1/1
test_in_addr_prefix_to_string_one: 192.168.0.1/31 == 192.168.0.1/31
test_in_addr_prefix_to_string_one: 192.168.0.1/32 == 192.168.0.1/32
test_in_addr_prefix_to_string_one: 192.168.0.1/256 == 192.168.0.1/256
test_in_addr_prefix_to_string_one: 10.11.12.13/4294967295 == 10.11.12.13/4294967295
test_in_addr_prefix_to_string_one: ffff:ffff:ffff:ffff:ffff:ffff:ffff:ffff/0 == ffff:ffff:ffff:ffff:ffff:ffff:ffff:ffff/0
test_in_addr_prefix_to_string_one: ffff:ffff:ffff:ffff:ffff:ffff:ffff:ffff/4294967295 == ffff:ffff:ffff:ffff:ffff:ffff:ffff:ffff/4294967295
test_in_addr_prefix_to_string_one: ::1/11 == ::1/11
test_in_addr_prefix_to_string_one: fe80::/33 == fe80::/33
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

<a id="on-587"></a>

## 587. test-in-addr-util · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-in-addr-util
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_in_addr_prefix_covers_full */
/* test_in_addr_prefixlen_to_netmask */
test_in_addr_prefixlen_to_netmask: 0.0.0.0 == 0.0.0.0
test_in_addr_prefixlen_to_netmask: 128.0.0.0 == 128.0.0.0
test_in_addr_prefixlen_to_netmask: 192.0.0.0 == 192.0.0.0
test_in_addr_prefixlen_to_netmask: 224.0.0.0 == 224.0.0.0
test_in_addr_prefixlen_to_netmask: 240.0.0.0 == 240.0.0.0
test_in_addr_prefixlen_to_netmask: 248.0.0.0 == 248.0.0.0
test_in_addr_prefixlen_to_netmask: 252.0.0.0 == 252.0.0.0
test_in_addr_prefixlen_to_netmask: 254.0.0.0 == 254.0.0.0
test_in_addr_prefixlen_to_netmask: 255.0.0.0 == 255.0.0.0
test_in_addr_prefixlen_to_netmask: 255.128.0.0 == 255.128.0.0
test_in_addr_prefixlen_to_netmask: 255.192.0.0 == 255.192.0.0
test_in_addr_prefixlen_to_netmask: 255.224.0.0 == 255.224.0.0
test_in_addr_prefixlen_to_netmask: 255.240.0.0 == 255.240.0.0
test_in_addr_prefixlen_to_netmask: 255.248.0.0 == 255.248.0.0
test_in_addr_prefixlen_to_netmask: 255.252.0.0 == 255.252.0.0
test_in_addr_prefixlen_to_netmask: 255.254.0.0 == 255.254.0.0
test_in_addr_prefixlen_to_netmask: 255.255.0.0 == 255.255.0.0
test_in_addr_prefixlen_to_netmask: 255.255.128.0 == 255.255.128.0
test_in_addr_prefixlen_to_netmask: 255.255.192.0 == 255.255.192.0
test_in_addr_prefixlen_to_netmask: 255.255.224.0 == 255.255.224.0
test_in_addr_prefixlen_to_netmask: 255.255.240.0 == 255.255.240.0
test_in_addr_prefixlen_to_netmask: 255.255.248.0 == 255.255.248.0
test_in_addr_prefixlen_to_netmask: 255.255.252.0 == 255.255.252.0
test_in_addr_prefixlen_to_netmask: 255.255.254.0 == 255.255.254.0
test_in_addr_prefixlen_to_netmask: 255.255.255.0 == 255.255.255.0
test_in_addr_prefixlen_to_netmask: 255.255.255.128 == 255.255.255.128
test_in_addr_prefixlen_to_netmask: 255.255.255.192 == 255.255.255.192
test_in_addr_prefixlen_to_netmask: 255.255.255.224 == 255.255.255.224
test_in_addr_prefixlen_to_netmask: 255.255.255.240 == 255.255.255.240
test_in_addr_prefixlen_to_netmask: 255.255.255.248 == 255.255.255.248
test_in_addr_prefixlen_to_netmask: 255.255.255.252 == 255.255.255.252
test_in_addr_prefixlen_to_netmask: 255.255.255.254 == 255.255.255.254
test_in_addr_prefixlen_to_netmask: 255.255.255.255 == 255.255.255.255
test_in_addr_prefixlen_to_netmask: ::
test_in_addr_prefixlen_to_netmask: 8000::
test_in_addr_prefixlen_to_netmask: c000::
test_in_addr_prefixlen_to_netmask: e000::
test_in_addr_prefixlen_to_netmask: f000::
test_in_addr_prefixlen_to_netmask: f800::
test_in_addr_prefixlen_to_netmask: fc00::
test_in_addr_prefixlen_to_netmask: fe00::
test_in_addr_prefixlen_to_netmask: ff00::
test_in_addr_prefixlen_to_netmask: ff80::
test_in_addr_prefixlen_to_netmask: ffc0::
test_in_addr_prefixlen_to_netmask: ffe0::
test_in_addr_prefixlen_to_netmask: fff0::
test_in_addr_prefixlen_to_netmask: fff8::
test_in_addr_prefixlen_to_netmask: fffc::
test_in_addr_prefixlen_to_netmask: fffe::
test_in_addr_prefixlen_to_netmask: ffff::
test_in_addr_prefixlen_to_netmask: ffff:8000::
test_in_addr_prefixlen_to_netmask: ffff:c000::
test_in_addr_prefixlen_to_netmask: ffff:e000::
test_in_addr_prefixlen_to_netmask: ffff:f000::
test_in_addr_prefixlen_to_netmask: ffff:f800::
test_in_addr_prefixlen_to_netmask: ffff:fc00::
test_in_addr_prefixlen_to_netmask: ffff:fe00::
test_in_addr_prefixlen_to_netmask: ffff:ff00::
test_in_addr_prefixlen_to_netmask: ffff:ff80::
test_in_addr_prefixlen_to_netmask: ffff:ffc0::
test_in_addr_prefixlen_to_netmask: ffff:ffe0::
test_in_addr_prefixlen_to_netmask: ffff:fff0::
test_in_addr_prefixlen_to_netmask: ffff:fff8::
test_in_addr_prefixlen_to_netmask: ffff:fffc::
test_in_addr_prefixlen_to_netmask: ffff:fffe::
test_in_addr_prefixlen_to_netmask: ffff:ffff::
test_in_addr_prefixlen_to_netmask: ffff:ffff:8000::
test_in_addr_prefixlen_to_netmask: ffff:ffff:c000::
test_in_addr_prefixlen_to_netmask: ffff:ffff:e000::
test_in_addr_prefixlen_to_netmask: ffff:ffff:f000::
test_in_addr_prefixlen_to_netmask: ffff:ffff:f800::
test_in_addr_prefixlen_to_netmask: ffff:ffff:fc00::
test_in_addr_prefixlen_to_netmask: ffff:ffff:fe00::
test_in_addr_prefixlen_to_netmask: ffff:ffff:ff00::
test_in_addr_prefixlen_to_netmask: ffff:ffff:ff80::
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffc0::
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffe0::
test_in_addr_prefixlen_to_netmask: ffff:ffff:fff0::
test_in_addr_prefixlen_to_netmask: ffff:ffff:fff8::
test_in_addr_prefixlen_to_netmask: ffff:ffff:fffc::
test_in_addr_prefixlen_to_netmask: ffff:ffff:fffe::
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff::
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:8000::
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:c000::
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:e000::
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:f000::
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:f800::
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:fc00::
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:fe00::
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ff00::
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ff80::
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffc0::
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffe0::
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:fff0::
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:fff8::
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:fffc::
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:fffe::
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff::
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:8000::
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:c000::
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:e000::
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:f000::
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:f800::
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:fc00::
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:fe00::
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ff00::
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ff80::
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ffc0::
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ffe0::
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:fff0::
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:fff8::
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:fffc::
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:fffe::
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ffff::
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ffff:8000::
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ffff:c000::
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ffff:e000::
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ffff:f000::
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ffff:f800::
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ffff:fc00::
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ffff:fe00::
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ffff:ff00::
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ffff:ff80::
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ffff:ffc0::
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ffff:ffe0::
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ffff:fff0::
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ffff:fff8::
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ffff:fffc::
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ffff:fffe::
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ffff:ffff::
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ffff:ffff:8000:0
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ffff:ffff:c000:0
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ffff:ffff:e000:0
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ffff:ffff:f000:0
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ffff:ffff:f800:0
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ffff:ffff:fc00:0
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ffff:ffff:fe00:0
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ffff:ffff:ff00:0
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ffff:ffff:ff80:0
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ffff:ffff:ffc0:0
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ffff:ffff:ffe0:0
test_in_addr_prefixlen_to_ne/* test_in_addr_to_string */
/* test_in_addr_prefix_range */
/* test_in_addr_prefix_range_one(192.168.123.123, prefixlen=24) */
/* test_in_addr_prefix_range_one(192.168.123.123, prefixlen=16) */
/* test_in_addr_prefix_range_one(dead:beef::, prefixlen=64) */
/* test_in_addr_prefix_range_one(dead:0:0:beef::, prefixlen=64) */
/* test_in_addr_prefix_range_one(2001::, prefixlen=48) */
/* test_in_addr_prefix_range_one(2001::, prefixlen=56) */
/* test_in_addr_prefix_range_one(2001::, prefixlen=65) */
/* test_in_addr_prefix_range_one(2001::, prefixlen=66) */
/* test_in_addr_prefix_range_one(2001::, prefixlen=127) */
/* test_in_addr_prefix_nth */
/* test_in_addr_prefix_nth_one(192.168.0.0, prefixlen=24, nth=0) */
/* test_in_addr_prefix_nth_one(192.168.0.123, prefixlen=24, nth=0) */
/* test_in_addr_prefix_nth_one(192.168.0.123, prefixlen=24, nth=1) */
/* test_in_addr_prefix_nth_one(192.168.0.0, prefixlen=24, nth=4) */
/* test_in_addr_prefix_nth_one(192.168.0.0, prefixlen=25, nth=1) */
/* test_in_addr_prefix_nth_one(192.168.255.0, prefixlen=25, nth=1) */
/* test_in_addr_prefix_nth_one(192.168.255.0, prefixlen=24, nth=0) */
/* test_in_addr_prefix_nth_one(255.255.255.255, prefixlen=32, nth=1) */
/* test_in_addr_prefix_nth_one(255.255.255.255, prefixlen=0, nth=1) */
/* test_in_addr_prefix_nth_one(4400::, prefixlen=8, nth=1) */
/* test_in_addr_prefix_nth_one(4400::, prefixlen=7, nth=1) */
/* test_in_addr_prefix_nth_one(4400::, prefixlen=64, nth=1) */
/* test_in_addr_prefix_nth_one(4400::, prefixlen=64, nth=2) */
/* test_in_addr_prefix_nth_one(4400::, prefixlen=64, nth=2989) */
/* test_in_addr_prefix_nth_one(4400:0:0:ffff::, prefixlen=64, nth=1) */
/* test_in_addr_prefix_nth_one(4400::, prefixlen=56, nth=281474976710655) */
/* test_in_addr_prefix_nth_one(0000::, prefixlen=8, nth=255) */
/* test_in_addr_prefix_nth_one(0000::, prefixlen=8, nth=256) */
/* test_in_addr_prefix_nth_one(ffff:ffff:ffff:ffff:ffff:ffff:ffff:ffff, prefixlen=128, nth=1) */
/* test_in_addr_prefix_nth_one(ffff:ffff:ffff:ffff:ffff:ffff:ffff:ffff, prefixlen=0, nth=1) */
/* test_in_addr_prefix_nth_one(1234:5678:90ab:cdef:1234:5678:90ab:cdef, prefixlen=12, nth=1) */
/* test_in_addr_prefix_next */
/* test_in_addr_prefix_next_one(192.168.0.0, prefixlen=24) */
/* test_in_addr_prefix_next_one(192.168.0.0, prefixlen=16) */
/* test_in_addr_prefix_next_one(192.168.0.0, prefixlen=20) */
/* test_in_addr_prefix_next_one(0.0.0.0, prefixlen=32) */
/* test_in_addr_prefix_next_one(255.255.255.254, prefixlen=32) */
/* test_in_addr_prefix_next_one(255.255.255.255, prefixlen=32) */
/* test_in_addr_prefix_next_one(255.255.255.0, prefixlen=24) */
/* test_in_addr_prefix_next_one(4400::, prefixlen=128) */
/* test_in_addr_prefix_next_one(4400::, prefixlen=120) */
/* test_in_addr_prefix_next_one(4400::, prefixlen=127) */
/* test_in_addr_prefix_next_one(4400::, prefixlen=8) */
/* test_in_addr_prefix_next_one(4400::, prefixlen=7) */
/* test_in_addr_prefix_next_one(::, prefixlen=128) */
/* test_in_addr_prefix_next_one(ffff:ffff:ffff:ffff:ffff:ffff:ffff:ffff, prefixlen=128) */
/* test_in_addr_prefix_next_one(ffff:ffff:ffff:ffff:ffff:ffff:ffff:ff00, prefixlen=120) */
/* test_in_addr_prefix_intersect */
/* test_in_addr_is_null */
/* test_in_addr_random_prefix */
/* test_in_addr_prefix_to_string */
test_in_addr_prefix_to_string_valid: 0.0.0.0/32
test_in_addr_prefix_to_string_valid: 1.2.3.4/0
test_in_addr_prefix_to_string_valid: 1.2.3.4/24
test_in_addr_prefix_to_string_valid: 1.2.3.4/32
test_in_addr_prefix_to_string_valid: 255.255.255.255/32
test_in_addr_prefix_to_string_valid: ::1/128
test_in_addr_prefix_to_string_valid: fd00:abcd::1/64
test_in_addr_prefix_to_string_valid: fd00:abcd::1234:1/64
test_in_addr_prefix_to_string_valid: 1111:2222:3333:4444:5555:6666:7777:8888/128
test_in_addr_prefix_to_string_unoptimized: 0.0.0.0
test_in_addr_prefix_to_string_unoptimized: 192.168.0.1
test_in_addr_prefix_to_string_unoptimized: fd00:0000:0000:0000:0000:0000:0000:0001/64
test_in_addr_prefix_to_string_unoptimized: fd00:1111::0000:2222:3333:4444:0001/64
/* test_in_addr_prefix_from_string */
tmask: ffff:ffff:ffff:ffff:ffff:ffff:fff0:0
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ffff:ffff:fff8:0
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ffff:ffff:fffc:0
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ffff:ffff:fffe:0
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ffff:ffff:ffff:0
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ffff:ffff:ffff:8000
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ffff:ffff:ffff:c000
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ffff:ffff:ffff:e000
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ffff:ffff:ffff:f000
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ffff:ffff:ffff:f800
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ffff:ffff:ffff:fc00
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ffff:ffff:ffff:fe00
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ffff:ffff:ffff:ff00
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ffff:ffff:ffff:ff80
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ffff:ffff:ffff:ffc0
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ffff:ffff:ffff:ffe0
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ffff:ffff:ffff:fff0
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ffff:ffff:ffff:fff8
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ffff:ffff:ffff:fffc
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ffff:ffff:ffff:fffe
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ffff:ffff:ffff:ffff
test_in_addr_to_string_one: 192.168.0.1 == 192.168.0.1
test_in_addr_to_string_one: 10.11.12.13 == 10.11.12.13
test_in_addr_to_string_one: ffff:ffff:ffff:ffff:ffff:ffff:ffff:ffff == ffff:ffff:ffff:ffff:ffff:ffff:ffff:ffff
test_in_addr_to_string_one: ::1 == ::1
test_in_addr_to_string_one: fe80:: == fe80::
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

<a id="on-588"></a>

## 588. test-initrd-cpio · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-initrd-cpio
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_initrd_cpio_credentials_rejects_invalid_name */
Invalid credential name '../../etc/evil'.
/* test_initrd_cpio_credentials_basic */
2 blocks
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

<a id="on-589"></a>

## 589. test-install-file · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-install-file
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_install_file */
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

<a id="on-590"></a>

## 590. test-install-root · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-install-root
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_with_dropin */
/* test_static_instance */
/* test_preset_order */
/* test_revert */
/* test_preset_and_list */
/tmp/rootmXqcAp/usr/lib/systemd/system-preset/test.preset:4: Couldn't parse line 'rvice'. Ignoring.
/tmp/rootmXqcAp/usr/lib/systemd/system-preset/test.preset:4: Couldn't parse line 'rvice'. Ignoring.
/tmp/rootmXqcAp/usr/lib/systemd/system-preset/test.preset:4: Couldn't parse line 'rvice'. Ignoring.
/tmp/rootmXqcAp/usr/lib/systemd/system-preset/test.preset:4: Couldn't parse line 'rvice'. Ignoring.
/* test_indirect */
/* test_template_enable */
== test_template_enable ==
== test_template_enable with template@.service enabled ==
== test_template_enable with template@foo.service enabled ==
== test_template_enable with template-symlink@quux.service enabled ==
/* test_add_dependency */
/* test_default */
/* test_linked_units */
/* test_basic_mask_and_enable */
/* test_verify_alias */
-- plain.service --
alias plain.service ← alias.service: 0/Success (expected 0)
alias plain.service ← alias.socket: -18/Invalid cross-device link (expected -18)
alias plain.service ← alias@.service: -18/Invalid cross-device link (expected -18)
alias plain.service ← alias@inst.service: -18/Invalid cross-device link (expected -18)
alias plain.service ← foo.target.wants/plain.service: 0/Success (expected 0)
alias plain.service ← foo.target.wants/plain.socket: -18/Invalid cross-device link (expected -18)
alias plain.service ← foo.target.wants/plain@.service: -18/Invalid cross-device link (expected -18)
alias plain.service ← foo.target.wants/service: -18/Invalid cross-device link (expected -18)
alias plain.service ← foo.target.requires/plain.service: 0/Success (expected 0)
alias plain.service ← foo.target.requires/plain.socket: -18/Invalid cross-device link (expected -18)
alias plain.service ← foo.target.requires/plain@.service: -18/Invalid cross-device link (expected -18)
alias plain.service ← foo.target.requires/service: -18/Invalid cross-device link (expected -18)
alias plain.service ← asdf.requires/plain.service: -18/Invalid cross-device link (expected -18)
alias plain.service ← foo.target.upholds/plain.service: -18/Invalid cross-device link (expected -18)
alias plain.service ← foo.target.upholds/plain.socket: -18/Invalid cross-device link (expected -18)
alias plain.service ← foo.target.upholds/plain@.service: -18/Invalid cross-device link (expected -18)
alias plain.service ← foo.target.upholds/service: -18/Invalid cross-device link (expected -18)
alias plain.service ← foo.service/plain.service: -18/Invalid cross-device link (expected -18)
alias plain.service ← foo.target.conf/plain.service: -18/Invalid cross-device link (expected -18)
-- template1@.service --
alias template1@.service ← alias.service: -18/Invalid cross-device link (expected -18)
alias template1@.service ← alias.socket: -18/Invalid cross-device link (expected -18)
alias template1@.service ← alias@.socket: -18/Invalid cross-device link (expected -18)
alias template1@.service ← alias@inst.socket: -18/Invalid cross-device link (expected -18)
alias template1@.service ← alias@.service: 0/Success (expected 0)
alias template1@.service ← alias@inst.service: 0/Success (expected 0)
alias template1@.service ← foo.target.wants/plain.service: -18/Invalid cross-device link (expected -18)
alias template1@.service ← foo.target.wants/plain.socket: -18/Invalid cross-device link (expected -18)
alias template1@.service ← foo.target.wants/plain@.service: -18/Invalid cross-device link (expected -18)
alias template1@.service ← foo.target.wants/plain@foo.service: -18/Invalid cross-device link (expected -18)
alias template1@.service ← foo.target.wants/template1@foo.service: 0/Success (expected 0)
alias template1@.service ← foo.target.wants/service: -18/Invalid cross-device link (expected -18)
alias template1@.service ← foo.target.requires/plain.service: -18/Invalid cross-device link (expected -18)
alias template1@.service ← foo.target.requires/plain.socket: -18/Invalid cross-device link (expected -18)
alias template1@.service ← foo.target.requires/plain@.service: -18/Invalid cross-device link (expected -18)
alias template1@.service ← foo.target.requires/template1@inst.service: 0/Success (expected 0)
alias template1@.service ← foo.target.requires/service: -18/Invalid cross-device link (expected -18)
alias template1@.service ← foo.target.conf/plain.service: -18/Invalid cross-device link (expected -18)
alias template1@.service ← FOO@.target.requires/plain@.service: -18/Invalid cross-device link (expected -18)
alias template1@.service ← FOO@inst.target.requires/plain@.service: -18/Invalid cross-device link (expected -18)
alias template1@.service ← FOO@inst.target.requires/plain@inst.service: -18/Invalid cross-device link (expected -18)
alias template1@.service ← FOO@.target.requires/template1@.service: 0/Success (expected 0)
alias template1@.service ← FOO@inst.target.requires/template1@.service: -18/Invalid cross-device link (expected -18)
alias template1@.service ← FOO@inst.target.requires/template1@inst.service: 0/Success (expected 0)
-- template2@.service --
alias template2@.service ← alias.service: -18/Invalid cross-device link (expected -18)
alias template2@.service ← alias.socket: -18/Invalid cross-device link (expected -18)
alias template2@.service ← alias@.socket: -18/Invalid cross-device link (expected -18)
alias template2@.service ← alias@inst.socket: -18/Invalid cross-device link (expected -18)
alias template2@.service ← alias@inst.service: 0/Success (expected 0)
alias template2@.service ← alias@.service: 0/Success (expected 0)
alias template2@.service ← alias@di.service: 0/Success (expected 0)
alias template2@.service ← foo.target.wants/plain.service: -18/Invalid cross-device link (expected -18)
alias template2@.service ← foo.target.wants/plain.socket: -18/Invalid cross-device link (expected -18)
alias template2@.service ← foo.target.wants/plain@.service: -18/Invalid cross-device link (expected -18)
alias template2@.service ← foo.target.wants/plain@di.service: -18/Invalid cross-device link (expected -18)
alias template2@.service ← foo.target.wants/template2@di.service: 0/Success (expected 0)
alias template2@.service ← foo.target.wants/service: -18/Invalid cross-device link (expected -18)
alias template2@.service ← foo.target.requires/plain.service: -18/Invalid cross-device link (expected -18)
alias template2@.service ← foo.target.requires/plain.socket: -18/Invalid cross-device link (expected -18)
alias template2@.service ← foo.target.requires/plain@.service: -18/Invalid cross-device link (expected -18)
alias template2@.service ← foo.target.requires/plain@di.service: -18/Invalid cross-device link (expected -18)
alias template2@.service ← foo.target.requires/plain@foo.service: -18/Invalid cross-device link (expected -18)
alias template2@.service ← foo.target.requires/template2@.service: -18/Invalid cross-device link (expected -18)
alias template2@.service ← foo.target.requires/template2@di.service: 0/Success (expected 0)
alias template2@.service ← foo.target.requires/service: -18/Invalid cross-device link (expected -18)
alias template2@.service ← foo.target.conf/plain.service: -18/Invalid cross-device link (expected -18)
-- template3@inst.service --
alias template3@inst.service ← alias.service: -18/Invalid cross-device link (expected -18)
alias template3@inst.service ← alias.socket: -18/Invalid cross-device link (expected -18)
alias template3@inst.service ← alias@.socket: -18/Invalid cross-device link (expected -18)
alias template3@inst.service ← alias@inst.socket: -18/Invalid cross-device link (expected -18)
alias template3@inst.service ← alias@inst.service: 0/Success (expected 0)
alias template3@inst.service ← alias@.service: 0/Success (expected 0) [alias@inst.service]
alias template3@inst.service ← alias@di.service: -18/Invalid cross-device link (expected -18)
alias template3@inst.service ← bar.target.wants/plain.service: -18/Invalid cross-device link (expected -18)
alias template3@inst.service ← bar.target.wants/plain.socket: -18/Invalid cross-device link (expected -18)
alias template3@inst.service ← bar.target.wants/plain@.service: -18/Invalid cross-device link (expected -18)
alias template3@inst.service ← bar.target.wants/plain@di.service: -18/Invalid cross-device link (expected -18)
alias template3@inst.service ← bar.target.wants/plain@inst.service: -18/Invalid cross-device link (expected -18)
alias template3@inst.service ← bar.target.wants/template3@foo.service: -18/Invalid cross-device link (expected -18)
alias template3@inst.service ← bar.target.wants/template3@inst.service: 0/Success (expected 0)
alias template3@inst.service ← bar.target.wants/service: -18/Invalid cross-device link (expected -18)
alias template3@inst.service ← bar.target.requires/plain.service: -18/Invalid cross-device link (expected -18)
alias template3@inst.service ← bar.target.requires/plain.socket: -18/Invalid cross-device link (expected -18)
alias template3@inst.service ← bar.target.requires/plain@.service: -18/Invalid cross-device link (expected -18)
alias template3@inst.service ← bar.target.requires/plain@di.service: -18/Invalid cross-device link (expected -18)
alias template3@inst.service ← bar.target.requires/plain@inst.service: -18/Invalid cross-device link (expected -18)
alias template3@inst.service ← bar.target.requires/template3@foo.service: -18/Invalid cross-device link (expected -18)
alias template3@inst.service ← bar.target.requires/template3@inst.service: 0/Success (expected 0)
alias template3@inst.service ← bar.target.requires/service: -18/Invalid cross-device link (expected -18)
alias template3@inst.service ← bar.target.conf/plain.service: -18/Invalid cross-device link (expected -18)
alias template3@inst.service ← BAR@.target.requires/plain@.service: -18/Invalid cross-device link (expected -18)
alias template3@inst.service ← BAR@inst.target.requires/plain@.service: -18/Invalid cross-device link (expected -18)
alias template3@inst.service ← BAR@inst.target.requires/plain@inst.service: -18/Invalid cross-device link (expected -18)
alias template3@inst.service ← BAR@.target.requires/template3@.service: -18/Invalid cross-device link (expected -18)
alias template3@inst.service ← BAR@inst.target.requires/template3@.service: -18/Invalid cross-device link (expected -18)
alias template3@inst.service ← BAR@inst.target.requires/template3@inst.service: 0/Success (expected 0)
alias template3@inst.service ← BAR@inst.target.requires/template3@ins2.service: -18/Invalid cross-device link (expected -18)
-- template4@inst.service --
alias template4@inst.service ← alias.service: -18/Invalid cross-device link (expected -18)
alias template4@inst.service ← alias.socket: -18/Invalid cross-device link (expected -18)
alias template4@inst.service ← alias@.socket: -18/Invalid cross-device link (expected -18)
alias template4@inst.service ← alias@inst.socket: -18/Invalid cross-device link (expected -18)
alias template4@inst.service ← alias@inst.service: 0/Success (expected 0)
alias template4@inst.service ← alias@.service: 0/Success (expected 0) [alias@inst.service]
alias template4@inst.service ← alias@di.service: -18/Invalid cross-device link (expected -18)
alias template4@inst.service ← goo.target.wants/plain.service: -18/Invalid cross-device link (expected -18)
alias template4@inst.service ← goo.target.wants/plain.socket: -18/Invalid cross-device link (expected -18)
alias template4@inst.service ← goo.target.wants/plain@.service: -18/Invalid cross-device link (expected -18)
alias template4@inst.service ← goo.target.wants/plain@di.service: -18/Invalid cross-device link (expected -18)
alias template4@inst.service ← goo.target.wants/template4@foo.service: -18/Invalid cross-device link (expected -18)
alias template4@inst.service ← goo.target.wants/template4@inst.service: 0/Success (expected 0)
alias template4@inst.service ← goo.target.wants/template4@di.service: -18/Invalid cross-device link (expected -18)
alias template4@inst.service ← goo.target.wants/service: -18/Invalid cross-device link (expected -18)
alias template4@inst.service ← goo.target.requires/plain.service: -18/Invalid cross-device link (expected -18)
alias template4@inst.service ← goo.target.requires/plain.socket: -18/Invalid cross-device link (expected -18)
alias template4@inst.service ← goo.target.requires/plain@.service: -18/Invalid cross-device link (expected -18)
alias template4@inst.service ← goo.target.requires/plain@di.service: -18/Invalid cross-device link (expected -18)
alias template4@inst.service ← goo.target.requires/plain@inst.service: -18/Invalid cross-device link (expected -18)
alias template4@inst.service ← goo.target.requires/template4@foo.service: -18/Invalid cross-device link (expected -18)
alias template4@inst.service ← goo.target.requires/template4@inst.service: 0/Success (expected 0)
alias template4@inst.service ← goo.target.requires/service: -18/Invalid cross-device link (expected -18)
alias template4@inst.service ← goo.target.conf/plain.service: -18/Invalid cross-device link (expected -18)
/* test_preset_scope */
/* test_preset_multiple_instances */
/* test_with_dropin_template */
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

<a id="on-591"></a>

## 591. test-io-util · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-io-util
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_pwrite_full */
/* test_pwritev_full */
/* test_sparse_write */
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

<a id="on-592"></a>

## 592. test-iovec-util · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-iovec-util
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_iovec_done_and_memdup */
/* test_iovec_make_byte */
/* test_iovec_append */
/* test_iovec_set_and_valid */
/* test_iovec_memcmp */
/* test_iovec_inc_many */
Assertion 'k == 0' failed at src/basic/iovec-util.c:64, function iovec_inc_many(). Aborting.
/* test_iovec_inc */
/* test_iovec_shift */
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

<a id="on-593"></a>

## 593. test-iovec-wrapper · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-iovec-wrapper
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_iovw_merge_and_iovec_split */
/* test_iovw_to_cstring */
/* test_iovw_concat */
/* test_iovw_size */
/* test_iovw_rebase */
/* test_iovw_put_string_field_free */
/* test_iovw_put_string_fieldf */
/* test_iovw_replace_string_field */
/* test_iovw_put_string_field */
/* test_iovw_isempty */
/* test_iovw_consume_iov */
/* test_iovw_consume */
/* test_iovw_extend_iovw */
/* test_iovw_extend_iov */
/* test_iovw_extend */
/* test_iovw_put_iovw */
/* test_iovw_put_iov */
/* test_iovw_put */
/* test_iovw_compare */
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

<a id="on-594"></a>

## 594. test-ip-protocol-list · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-ip-protocol-list
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_parse_ip_protocol_full */
/* test_parse_ip_protocol */
/* test_string */
/* test_integer */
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

<a id="on-595"></a>

## 595. test-ip-util · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-ip-util
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_udp_packet_build_and_verify */
UDP: to port 43, which is not the expected port (42), ignoring packet.
IPv4: packet (383 bytes) smaller than expected (384) by IP header, ignoring packet.
IPv4: packet is not IPv4, ignoring packet.
IPv4: IP header size (4 bytes) smaller than minimum (20 bytes), ignoring packet.
IPv4: packet size (1 bytes) by IP header is smaller than the IP header size (20), ignoring packet.
IPv4: packet (384 bytes) smaller than expected (385) by IP header, ignoring packet.
IPv4: not UDP, ignoring packet.
IPv4: invalid IP checksum, ignoring packet.
UDP: UDP datagram (1 bytes) smaller than UDP header (8 bytes), ignoring packet.
UDP: packet length by IP header (384 bytes) does not match with the one by UDP header (IP header 20 bytes + UDP 363 bytes = 383 bytes), ignoring packet.
UDP: packet length by IP header (384 bytes) does not match with the one by UDP header (IP header 20 bytes + UDP 365 bytes = 385 bytes), ignoring packet.
UDP: invalid UDP checksum, ignoring packet.
/* test_ip_checksum */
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

<a id="on-596"></a>

## 596. test-ipv4ll · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-ipv4ll
```

<details>
<summary>Command output · exit 0</summary>

```text
Assertion 'll' failed at src/libsystemd-network/sd-ipv4ll.c:162, function sd_ipv4ll_attach_event(), ignoring.
Assertion '!acd->event' failed at src/libsystemd-network/sd-ipv4acd.c:527, function sd_ipv4acd_attach_event(), ignoring.
Assertion 'll' failed at src/libsystemd-network/sd-ipv4ll.c:168, function sd_ipv4ll_set_callback(), ignoring.
Assertion 'in4_addr_is_link_local_dynamic(address)' failed at src/libsystemd-network/sd-ipv4ll.c:219, function sd_ipv4ll_set_address(), ignoring.
Assertion 'in4_addr_is_link_local_dynamic(address)' failed at src/libsystemd-network/sd-ipv4ll.c:219, function sd_ipv4ll_set_address(), ignoring.
Assertion 'in4_addr_is_link_local_dynamic(address)' failed at src/libsystemd-network/sd-ipv4ll.c:219, function sd_ipv4ll_set_address(), ignoring.
Assertion 'in4_addr_is_link_local_dynamic(address)' failed at src/libsystemd-network/sd-ipv4ll.c:219, function sd_ipv4ll_set_address(), ignoring.
Assertion 'll' failed at src/libsystemd-network/sd-ipv4ll.c:198, function sd_ipv4ll_set_address_seed(), ignoring.
Assertion 'll' failed at src/libsystemd-network/sd-ipv4ll.c:137, function sd_ipv4ll_set_mac(), ignoring.
Assertion 'addr' failed at src/libsystemd-network/sd-ipv4ll.c:138, function sd_ipv4ll_set_mac(), ignoring.
Assertion 'll' failed at src/libsystemd-network/sd-ipv4ll.c:107, function sd_ipv4ll_set_ifindex(), ignoring.
Assertion 'ifindex > 0' failed at src/libsystemd-network/sd-ipv4ll.c:108, function sd_ipv4ll_set_ifindex(), ignoring.
Assertion 'ifindex > 0' failed at src/libsystemd-network/sd-ipv4ll.c:108, function sd_ipv4ll_set_ifindex(), ignoring.
Assertion '!ether_addr_is_null(&ll->mac)' failed at src/libsystemd-network/sd-ipv4ll.c:261, function ipv4ll_start_internal(), ignoring.
Assertion '!ether_addr_is_null(&ll->mac)' failed at src/libsystemd-network/sd-ipv4ll.c:261, function ipv4ll_start_internal(), ignoring.
IPv4LL: Picked new IP address 169.254.135.24.
Assertion 'acd->ifindex > 0' failed at src/libsystemd-network/sd-ipv4acd.c:618, function sd_ipv4acd_start(), ignoring.
IPv4LL: Picked new IP address 169.254.135.24.
Assertion 'acd->ifindex > 0' failed at src/libsystemd-network/sd-ipv4acd.c:618, function sd_ipv4acd_start(), ignoring.
lo: IPv4LL: Picked new IP address 169.254.135.24.
lo: IPv4ACD: init -> started
lo: IPv4ACD: Started on address 169.254.135.24 with a max timeout of 199ms
lo: IPv4ACD: started -> waiting-probe
lo: IPv4ACD: Probing 169.254.135.24
lo: IPv4ACD: waiting-probe -> probing
lo: IPv4ACD: probing -> init
lo: IPv4ACD: STOPPED
Assertion '!ether_addr_is_null(&ll->mac)' failed at src/libsystemd-network/sd-ipv4ll.c:261, function ipv4ll_start_internal(), ignoring.
Assertion '!ether_addr_is_null(&ll->mac)' failed at src/libsystemd-network/sd-ipv4ll.c:261, function ipv4ll_start_internal(), ignoring.
Assertion 'acd->ifindex > 0' failed at src/libsystemd-network/sd-ipv4acd.c:618, function sd_ipv4acd_start(), ignoring.
Assertion 'acd->ifindex > 0' failed at src/libsystemd-network/sd-ipv4acd.c:618, function sd_ipv4acd_start(), ignoring.
lo: IPv4ACD: init -> started
lo: IPv4ACD: Started on address 169.254.1.2 with a max timeout of 199ms
lo: IPv4ACD: started -> waiting-probe
lo: IPv4ACD: Probing 169.254.1.2
lo: IPv4ACD: waiting-probe -> probing
lo: IPv4ACD: probing -> init
lo: IPv4ACD: STOPPED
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

<a id="on-597"></a>

## 597. test-job-type · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-job-type
```

<details>
<summary>Command output · exit 0</summary>

```text

With collapsing for service state dead
=========================================
start + start = start
start + start + start = start
start + start + verify-active = start
start + start + reload = start
start + start + restart = restart
start + verify-active = start
start + verify-active + start = start
start + verify-active + verify-active = start
start + verify-active + reload = start
start + verify-active + restart = restart
Not mergeable: start + stop
start + reload = start
start + reload + start = start
start + reload + verify-active = start
start + reload + reload = start
start + reload + restart = restart
start + restart = restart
start + restart + start = restart
start + restart + verify-active = restart
start + restart + reload = restart
start + restart + restart = restart
verify-active + start = start
verify-active + start + start = start
verify-active + start + verify-active = start
verify-active + start + reload = start
verify-active + start + restart = restart
verify-active + verify-active = verify-active
verify-active + verify-active + start = start
verify-active + verify-active + verify-active = verify-active
verify-active + verify-active + reload = reload
verify-active + verify-active + restart = restart
Not mergeable: verify-active + stop
verify-active + reload = reload
verify-active + reload + start = start
verify-active + reload + verify-active = reload
verify-active + reload + reload = reload
verify-active + reload + restart = restart
verify-active + restart = restart
verify-active + restart + start = restart
verify-active + restart + verify-active = restart
verify-active + restart + reload = restart
verify-active + restart + restart = restart
Not mergeable: stop + start
Not mergeable: stop + verify-active
stop + stop = stop
stop + stop + stop = stop
Not mergeable: stop + reload
Not mergeable: stop + restart
reload + start = start
reload + start + start = start
reload + start + verify-active = start
reload + start + reload = start
reload + start + restart = restart
reload + verify-active = reload
reload + verify-active + start = start
reload + verify-active + verify-active = reload
reload + verify-active + reload = reload
reload + verify-active + restart = restart
Not mergeable: reload + stop
reload + reload = reload
reload + reload + start = start
reload + reload + verify-active = reload
reload + reload + reload = reload
reload + reload + restart = restart
reload + restart = restart
reload + restart + start = restart
reload + restart + verify-active = restart
reload + restart + reload = restart
reload + restart + restart = restart
restart + start = restart
restart + start + start = restart
restart + start + verify-active = restart
restart + start + reload = restart
restart + start + restart = restart
restart + verify-active = restart
restart + verify-active + start = restart
restart + verify-active + verify-active = restart
restart + verify-active + reload = restart
restart + verify-active + restart = restart
Not mergeable: restart + stop
restart + reload = restart
restart + reload + start = restart
restart + reload + verify-active = restart
restart + reload + reload = restart
restart + reload + restart = restart
restart + restart = restart
restart + restart + start = restart
restart + restart + verify-active = restart
restart + restart + reload = restart
restart + restart + restart = restart

With collapsing for service state running
=========================================
start + start = start
start + start + start = start
start + start + verify-active = start
start + start + reload = reload
start + start + restart = restart
start + verify-active = start
start + verify-active + start = start
start + verify-active + verify-active = start
start + verify-active + reload = reload
start + verify-active + restart = restart
Not mergeable: start + stop
start + reload = reload
start + reload + start = reload
start + reload + verify-active = reload
start + reload + reload = reload
start + reload + restart = restart
start + restart = restart
start + restart + start = restart
start + restart + verify-active = restart
start + restart + reload = restart
start + restart + restart = restart
verify-active + start = start
verify-active + start + start = start
verify-active + start + verify-active = start
verify-active + start + reload = reload
verify-active + start + restart = restart
verify-active + verify-active = verify-active
verify-active + verify-active + start = start
verify-active + verify-active + verify-active = verify-active
verify-active + verify-active + reload = reload
verify-active + verify-active + restart = restart
Not mergeable: verify-active + stop
verify-active + reload = reload
verify-active + reload + start = reload
verify-active + reload + verify-active = reload
verify-active + reload + reload = reload
verify-active + reload + restart = restart
verify-active + restart = restart
verify-active + restart + start = restart
verify-active + restart + verify-active = restart
verify-active + restart + reload = restart
verify-active + restart + restart = restart
Not mergeable: stop + start
Not mergeable: stop + verify-active
stop + stop = stop
stop + stop + stop = stop
Not mergeable: stop + reload
Not mergeable: stop + restart
reload + start = reload
reload + start + start = reload
reload + start + verify-active = reload
reload + start + reload = reload
reload + start + restart = restart
reload + verify-active = reload
reload + verify-active + start = reload
reload + verify-active + verify-active = reload
reload + verify-active + reload = reload
reload + verify-active + restart = restart
Not mergeable: reload + stop
reload + reload = reload
reload + reload + start = reload
reload + reload + verify-active = reload
reload + reload + reload = reload
reload + reload + restart = restart
reload + restart = restart
reload + restart + start = restart
reload + restart + verify-active = restart
reload + restart + reload = restart
reload + restart + restart = restart
restart + start = restart
restart + start + start = restart
restart + start + verify-active = restart
restart + start + reload = restart
restart + start + restart = restart
restart + verify-active = restart
restart + verify-active + start = restart
restart + verify-active + verify-active = restart
restart + verify-active + reload = restart
restart + verify-active + restart = restart
Not mergeable: restart + stop
restart + reload = restart
restart + reload + start = restart
restart + reload + verify-active = restart
restart + reload + reload = restart
restart + reload + restart = restart
restart + restart = restart
restart + restart + start = restart
restart + restart + verify-active = restart
restart + restart + reload = restart
restart + restart + restart = restart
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

<a id="on-598"></a>

## 598. test-journal · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-journal
```

<details>
<summary>Command output · exit 0 · excerpt</summary>

[Full output (.gz)](../output/x86_64-on-598.log.gz)

```text
/* test_enumerate_unique_field_list_cycle */
Reserving 1023 entries in field hash table.
Reserving 2047 entries in data hash table.
Journal effective settings seal=no keyed_hash=yes compress=zstd compress_threshold_bytes=512B
Journal file /var/tmp/journal-mKudt8/test.journal is synchronously transitioning to offline.
Starting new synchronous offlining operation for journal file /var/tmp/journal-mKudt8/test.journal.
Considering root directory '/var/tmp/journal-mKudt8'.
Root directory /var/tmp/journal-mKudt8 added.
Journal effective settings seal=no keyed_hash=yes compress=zstd compress_threshold_bytes=8B
Invalid data object next_field_offset: 49424: 49424
Entry item 0 data object is bad, skipping over it: Bad message
File /var/tmp/journal-mKudt8/test.journal added.
Invalid data object next_field_offset: 49424: 49424
mmap cache statistics: 5 category cache hit, 4 window list hit, 1 miss, 1 files, 1 windows, 0 unused
Root directory /var/tmp/journal-mKudt8 removed.
Reserving 1023 entries in field hash table.
Reserving 2047 entries in data hash table.
Journal effective settings seal=no keyed_hash=yes compress=zstd compress_threshold_bytes=512B
Journal file /var/tmp/journal-g0kOWu/test.journal is synchronously transitioning to offline.
Starting new synchronous offlining operation for journal file /var/tmp/journal-g0kOWu/test.journal.
Considering root directory '/var/tmp/journal-g0kOWu'.
Root directory /var/tmp/journal-g0kOWu added.
Journal effective settings seal=no keyed_hash=yes compress=zstd compress_threshold_bytes=8B
Invalid data object next_field_offset: 49424: 49424
Entry item 0 data object is bad, skipping over it: Bad message
File /var/tmp/journal-g0kOWu/test.journal added.
Invalid data object next_field_offset: 49424: 49424
mmap cache statistics: 5 category cache hit, 4 window list hit, 1 miss, 1 files, 1 windows, 0 unused
Root directory /var/tmp/journal-g0kOWu removed.
/* test_enumerate_fields_hash_chain_cycle */
Reserving 1023 entries in field hash table.
Reserving 2047 entries in data hash table.
Journal effective settings seal=no keyed_hash=yes compress=zstd compress_threshold_bytes=512B
Journal file /var/tmp/journal-iokyke/test.journal is synchronously transitioning to offline.
Starting new synchronous offlining operation for journal file /var/tmp/journal-iokyke/test.journal.
Considering root directory '/var/tmp/journal-iokyke'.
Root directory /var/tmp/journal-iokyke added.
Journal effective settings seal=no keyed_hash=yes compress=zstd compress_threshold_bytes=8B
File /var/tmp/journal-iokyke/test.journal added.
Invalid field object next_hash_offset: 49496: 49496
mmap cache statistics: 3 category cache hit, 4 window list hit, 1 miss, 1 files, 1 windows, 0 unused
Root directory /var/tmp/journal-iokyke removed.
Reserving 1023 entries in field hash table.
Reserving 2047 entries in data hash table.
Journal effective settings seal=no keyed_hash=yes compress=zstd compress_threshold_bytes=512B
Journal file /var/tmp/journal-ApkAam/test.journal is synchronously transitioning to offline.
Starting new synchronous offlining operation for journal file /var/tmp/journal-ApkAam/test.journal.
Considering root directory '/var/tmp/journal-ApkAam'.
Root directory /var/tmp/journal-ApkAam added.
Journal effective settings seal=no keyed_hash=yes compress=zstd compress_threshold_bytes=8B
File /var/tmp/journal-ApkAam/test.journal added.

[... output omitted ...]

Failed to re-enable copy-on-write for /var/tmp/journal-Jnj29n/test@ae09cade81024347be483232ea4b1785-0000000000000001-0006638444361041.journal: Invalid argument, rewriting file
Reserving 1023 entries in field hash table.
Reserving 2047 entries in data hash table.
Journal file /var/tmp/journal-Jnj29n/test@ae09cade81024347be483232ea4b1785-0000000000000000-0000000000000000.journal is synchronously transitioning to archived.
Starting new synchronous offlining operation for journal file /var/tmp/journal-Jnj29n/test@ae09cade81024347be483232ea4b1785-0000000000000000-0000000000000000.journal.
Failed to re-enable copy-on-write for /var/tmp/journal-Jnj29n/test@ae09cade81024347be483232ea4b1785-0000000000000000-0000000000000000.journal: Invalid argument, rewriting file
Journal file /var/tmp/journal-Jnj29n/test.journal is synchronously transitioning to offline.
Starting new synchronous offlining operation for journal file /var/tmp/journal-Jnj29n/test.journal.
Done...
Deleted empty archived journal ./test@ae09cade81024347be483232ea4b1785-0000000000000000-0000000000000000.journal (12K).
Deleted archived journal ./test@ae09cade81024347be483232ea4b1785-0000000000000001-0006638444361041.journal (28K).
Vacuuming done, freed 40K of archived journals from ..
 usage: 8M

File path: /var/tmp/journal-ws6NSp/test.journal
File ID: 4f22857d0e6641e6b5a6430f0430679b
Machine ID: 0123456789abcdef0123456789abcdef
Boot ID: 944a9cc147fb4207b35ecb0ba8af18c7
Sequential number ID: 4f22857d0e6641e6b5a6430f0430679b
State: ONLINE
Compatible flags: TAIL_ENTRY_BOOT_ID
Incompatible flags: COMPRESSED-ZSTD KEYED-HASH
Header size: 272
Arena size: 8388336
Data hash table size: 2047
Field hash table size: 1023
Rotate suggested: no
Head sequential number: 1 (1)
Tail sequential number: 3 (3)
Head realtime timestamp: Sat 2026-12-26 07:19:51 UTC (663844433fc4d)
Tail realtime timestamp: Sat 2026-12-26 07:19:51 UTC (663844433fc4d)
Tail monotonic timestamp: 3w 2d 15h 18min 40.290s (1db83c6817f)
Objects: 11
Entry objects: 3
Data objects: 2
Data hash table fill: 0.1%
Field objects: 2
Field hash table fill: 0.2%
Tag objects: 0
Entry array objects: 2
Deepest field hash chain: 0
Deepest data hash chain: 0
Disk usage: 8M
------------------------------------------------------------
File path: /var/tmp/journal-Jnj29n/test.journal
File ID: ae09cade81024347be483232ea4b1785
Machine ID: 0123456789abcdef0123456789abcdef
Boot ID: d29c9d7803854e368750c1b87fab1ca3
Sequential number ID: ae09cade81024347be483232ea4b1785
State: ONLINE
Compatible flags: TAIL_ENTRY_BOOT_ID
Incompatible flags: COMPRESSED-ZSTD KEYED-HASH
Header size: 272
Arena size: 8388336
Data hash table size: 2047
Field hash table size: 1023
Rotate suggested: no
Head sequential number: 1 (1)
Tail sequential number: 3 (3)
Head realtime timestamp: Sat 2026-12-26 07:19:51 UTC (6638444361041)
Tail realtime timestamp: Sat 2026-12-26 07:19:51 UTC (6638444361041)
Tail monotonic timestamp: 3w 2d 15h 18min 40.426s (1db83c89573)
Objects: 11
Entry objects: 3
Data objects: 2
Data hash table fill: 0.1%
Field objects: 2
Field hash table fill: 0.2%
Tag objects: 0
Entry array objects: 2
Deepest field hash chain: 0
Deepest data hash chain: 0
Disk usage: 8M
------------------------------------------------------------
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

<a id="on-599"></a>

## 599. test-journal-enum · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-journal-enum
```

<details>
<summary>Command output · exit 0</summary>

```text
Considering root directory '/run/log/journal'.
Considering root directory '/var/log/journal'.
Root directory /var/log/journal added.
mmap cache statistics: 0 category cache hit, 0 window list hit, 0 miss, 0 files, 0 windows, 0 unused
Root directory /var/log/journal removed.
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

<a id="on-600"></a>

## 600. test-journal-file · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-journal-file
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_journal_file_parse_uid_from_filename */
testing /var/log/journal/
testing /etc/password
testing system.journal
testing user-1000@0005d26980bdce6e-2f2a4939583822ef.journal~
testing user-1000@xxx-yyy-zzz.journal
testing user-1000.journal
testing user-foo.journal
testing user-65535.journal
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

<a id="on-601"></a>

## 601. test-journal-flush · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-journal-flush
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_journal_flush_compact */
test-journal-flush: No journal entry found, skipping tests.
/* test_journal_flush */
test-journal-flush: No journal entry found, skipping tests.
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

<a id="on-602"></a>

## 602. test-journal-header-util · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-journal-header-util
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_compression_none_then_algorithm */
/* test_header_put */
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

<a id="on-603"></a>

## 603. test-journal-importer · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-journal-importer
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_bad_input */
Reading /usr/lib/systemd/tests/unit-tests/systemd-runtest.env failed, ignoring: No such file or directory
Closing importer (fd=3)
/* test_basic_parsing */
Closing importer (fd=3)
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

<a id="on-604"></a>

## 604. test-journal-init · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-journal-init
```

<details>
<summary>Command output · exit 0 · excerpt</summary>

[Full output (.gz)](../output/x86_64-on-604.log.gz)

```text
Running 100 loops
Considering root directory '/run/log/journal'.
Considering root directory '/var/log/journal'.
Root directory /var/log/journal added.
mmap cache statistics: 0 category cache hit, 0 window list hit, 0 miss, 0 files, 0 windows, 0 unused
Root directory /var/log/journal removed.
Considering root directory '/var/tmp/journal-stream-7Si5ou'.
Root directory /var/tmp/journal-stream-7Si5ou added.
Successfully forked off '(journal-fork-test)' as PID 1147.
Skipping PR_SET_MM, as we don't have privileges.
Assertion '!journal_origin_changed(j)' failed at src/libsystemd/sd-journal/sd-journal.c:2788, function sd_journal_get_realtime_usec(), ignoring.
Assertion '!journal_origin_changed(j)' failed at src/libsystemd/sd-journal/sd-journal.c:1532, function sd_journal_seek_tail(), ignoring.
'(journal-fork-test)' succeeded.
mmap cache statistics: 0 category cache hit, 0 window list hit, 0 miss, 0 files, 0 windows, 0 unused
Root directory /var/tmp/journal-stream-7Si5ou removed.
Assertion '(flags & ~(SD_JOURNAL_OS_ROOT | SD_JOURNAL_SYSTEM | SD_JOURNAL_CURRENT_USER | SD_JOURNAL_ASSUME_IMMUTABLE)) == 0' failed at src/libsystemd/sd-journal/sd-journal.c:2446, function sd_journal_open_directory(), ignoring.
Considering root directory '/run/log/journal'.
Considering root directory '/var/log/journal'.
Root directory /var/log/journal added.
mmap cache statistics: 0 category cache hit, 0 window list hit, 0 miss, 0 files, 0 windows, 0 unused
Root directory /var/log/journal removed.
Considering root directory '/var/tmp/journal-stream-7Si5ou'.
Root directory /var/tmp/journal-stream-7Si5ou added.
Successfully forked off '(journal-fork-test)' as PID 1148.
Skipping PR_SET_MM, as we don't have privileges.
Assertion '!journal_origin_changed(j)' failed at src/libsystemd/sd-journal/sd-journal.c:2788, function sd_journal_get_realtime_usec(), ignoring.
Assertion '!journal_origin_changed(j)' failed at src/libsystemd/sd-journal/sd-journal.c:1532, function sd_journal_seek_tail(), ignoring.
'(journal-fork-test)' succeeded.
mmap cache statistics: 0 category cache hit, 0 window list hit, 0 miss, 0 files, 0 windows, 0 unused
Root directory /var/tmp/journal-stream-7Si5ou removed.
Assertion '(flags & ~(SD_JOURNAL_OS_ROOT | SD_JOURNAL_SYSTEM | SD_JOURNAL_CURRENT_USER | SD_JOURNAL_ASSUME_IMMUTABLE)) == 0' failed at src/libsystemd/sd-journal/sd-journal.c:2446, function sd_journal_open_directory(), ignoring.
Considering root directory '/run/log/journal'.
Considering root directory '/var/log/journal'.
Root directory /var/log/journal added.
mmap cache statistics: 0 category cache hit, 0 window list hit, 0 miss, 0 files, 0 windows, 0 unused
Root directory /var/log/journal removed.
Considering root directory '/var/tmp/journal-stream-7Si5ou'.
Root directory /var/tmp/journal-stream-7Si5ou added.
Successfully forked off '(journal-fork-test)' as PID 1149.
Skipping PR_SET_MM, as we don't have privileges.
Assertion '!journal_origin_changed(j)' failed at src/libsystemd/sd-journal/sd-journal.c:2788, function sd_journal_get_realtime_usec(), ignoring.
Assertion '!journal_origin_changed(j)' failed at src/libsystemd/sd-journal/sd-journal.c:1532, function sd_journal_seek_tail(), ignoring.
'(journal-fork-test)' succeeded.
mmap cache statistics: 0 category cache hit, 0 window list hit, 0 miss, 0 files, 0 windows, 0 unused
Root directory /var/tmp/journal-stream-7Si5ou removed.

[... output omitted ...]

Root directory /var/log/journal removed.
Considering root directory '/var/tmp/journal-stream-7Si5ou'.
Root directory /var/tmp/journal-stream-7Si5ou added.
Successfully forked off '(journal-fork-test)' as PID 1244.
Skipping PR_SET_MM, as we don't have privileges.
Assertion '!journal_origin_changed(j)' failed at src/libsystemd/sd-journal/sd-journal.c:2788, function sd_journal_get_realtime_usec(), ignoring.
Assertion '!journal_origin_changed(j)' failed at src/libsystemd/sd-journal/sd-journal.c:1532, function sd_journal_seek_tail(), ignoring.
'(journal-fork-test)' succeeded.
mmap cache statistics: 0 category cache hit, 0 window list hit, 0 miss, 0 files, 0 windows, 0 unused
Root directory /var/tmp/journal-stream-7Si5ou removed.
Assertion '(flags & ~(SD_JOURNAL_OS_ROOT | SD_JOURNAL_SYSTEM | SD_JOURNAL_CURRENT_USER | SD_JOURNAL_ASSUME_IMMUTABLE)) == 0' failed at src/libsystemd/sd-journal/sd-journal.c:2446, function sd_journal_open_directory(), ignoring.
Considering root directory '/run/log/journal'.
Considering root directory '/var/log/journal'.
Root directory /var/log/journal added.
mmap cache statistics: 0 category cache hit, 0 window list hit, 0 miss, 0 files, 0 windows, 0 unused
Root directory /var/log/journal removed.
Considering root directory '/var/tmp/journal-stream-7Si5ou'.
Root directory /var/tmp/journal-stream-7Si5ou added.
Skipping PR_SET_MM, as we don't have privileges.
Assertion '!journal_origin_changed(j)' failed at src/libsystemd/sd-journal/sd-journal.c:2788, function sd_journal_get_realtime_usec(), ignoring.
Assertion '!journal_origin_changed(j)' failed at src/libsystemd/sd-journal/sd-journal.c:1532, function sd_journal_seek_tail(), ignoring.
Successfully forked off '(journal-fork-test)' as PID 1245.
'(journal-fork-test)' succeeded.
mmap cache statistics: 0 category cache hit, 0 window list hit, 0 miss, 0 files, 0 windows, 0 unused
Root directory /var/tmp/journal-stream-7Si5ou removed.
Assertion '(flags & ~(SD_JOURNAL_OS_ROOT | SD_JOURNAL_SYSTEM | SD_JOURNAL_CURRENT_USER | SD_JOURNAL_ASSUME_IMMUTABLE)) == 0' failed at src/libsystemd/sd-journal/sd-journal.c:2446, function sd_journal_open_directory(), ignoring.
Considering root directory '/run/log/journal'.
Considering root directory '/var/log/journal'.
Root directory /var/log/journal added.
mmap cache statistics: 0 category cache hit, 0 window list hit, 0 miss, 0 files, 0 windows, 0 unused
Root directory /var/log/journal removed.
Considering root directory '/var/tmp/journal-stream-7Si5ou'.
Root directory /var/tmp/journal-stream-7Si5ou added.
Successfully forked off '(journal-fork-test)' as PID 1246.
Skipping PR_SET_MM, as we don't have privileges.
Assertion '!journal_origin_changed(j)' failed at src/libsystemd/sd-journal/sd-journal.c:2788, function sd_journal_get_realtime_usec(), ignoring.
Assertion '!journal_origin_changed(j)' failed at src/libsystemd/sd-journal/sd-journal.c:1532, function sd_journal_seek_tail(), ignoring.
'(journal-fork-test)' succeeded.
mmap cache statistics: 0 category cache hit, 0 window list hit, 0 miss, 0 files, 0 windows, 0 unused
Root directory /var/tmp/journal-stream-7Si5ou removed.
Assertion '(flags & ~(SD_JOURNAL_OS_ROOT | SD_JOURNAL_SYSTEM | SD_JOURNAL_CURRENT_USER | SD_JOURNAL_ASSUME_IMMUTABLE)) == 0' failed at src/libsystemd/sd-journal/sd-journal.c:2446, function sd_journal_open_directory(), ignoring.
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

<a id="on-605"></a>

## 605. test-journal-interleaving · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-journal-interleaving
```

<details>
<summary>Command output · exit 0 · excerpt</summary>

[Full output (.gz)](../output/x86_64-on-605.log.gz)

```text
/* test_open_and_follow_edge_cases */
Reserving 1023 entries in field hash table.
Reserving 2047 entries in data hash table.
Journal effective settings seal=no keyed_hash=yes compress=zstd compress_threshold_bytes=512B
Reserving 1023 entries in field hash table.
Reserving 2047 entries in data hash table.
Reserving 1023 entries in field hash table.
Reserving 2047 entries in data hash table.
boot_id: 74b72430d7504e4ba510eeb7da4ddeaf
boot_id: 3934c4ef63df4740bb4284e8512b53be
boot_id: cc254888d8bc4019baf1670685f26b1e
Journal file /var/tmp/journal-open-kKVhss/three.journal is synchronously transitioning to offline.
Starting new synchronous offlining operation for journal file /var/tmp/journal-open-kKVhss/three.journal.
Journal file /var/tmp/journal-open-kKVhss/two.journal is synchronously transitioning to offline.
Starting new synchronous offlining operation for journal file /var/tmp/journal-open-kKVhss/two.journal.
Journal file /var/tmp/journal-open-kKVhss/one.journal is synchronously transitioning to offline.
Starting new synchronous offlining operation for journal file /var/tmp/journal-open-kKVhss/one.journal.
Considering root directory '/var/tmp/journal-open-kKVhss'.
Root directory /var/tmp/journal-open-kKVhss added.
Journal effective settings seal=no keyed_hash=yes compress=zstd compress_threshold_bytes=8B
File /var/tmp/journal-open-kKVhss/one.journal added.
File /var/tmp/journal-open-kKVhss/two.journal added.
File /var/tmp/journal-open-kKVhss/three.journal added.
Failed to open journal file /var/tmp/journal-open-kKVhss/bad.journal: No data available
mmap cache statistics: 78 category cache hit, 18 window list hit, 3 miss, 3 files, 3 windows, 0 unused
Root directory /var/tmp/journal-open-kKVhss removed.
Failed to open journal file /var/tmp/journal-open-kKVhss/bad.journal: No data available
mmap cache statistics: 0 category cache hit, 0 window list hit, 0 miss, 0 files, 0 windows, 0 unused
File /var/tmp/journal-open-kKVhss/one.journal added.
File /var/tmp/journal-open-kKVhss/two.journal added.
mmap cache statistics: 52 category cache hit, 12 window list hit, 2 miss, 2 files, 2 windows, 0 unused
Considering root directory '/var/tmp/journal-open-kKVhss'.
Root directory /var/tmp/journal-open-kKVhss added.
File /var/tmp/journal-open-kKVhss/one.journal added.
File /var/tmp/journal-open-kKVhss/two.journal added.
File /var/tmp/journal-open-kKVhss/three.journal added.
Failed to open journal file /var/tmp/journal-open-kKVhss/bad.journal: No data available
Reiterating files to get inotify watches established.
Considering root directory '/var/tmp/journal-open-kKVhss'.
Failed to open journal file /var/tmp/journal-open-kKVhss/bad.journal: No data available
Journal effective settings seal=no keyed_hash=yes compress=zstd compress_threshold_bytes=512B
Journal file /var/tmp/journal-open-kKVhss/one.journal is synchronously transitioning to offline.
Starting new synchronous offlining operation for journal file /var/tmp/journal-open-kKVhss/one.journal.
mmap cache statistics: 40 category cache hit, 11 window list hit, 3 miss, 3 files, 3 windows, 0 unused
Root directory /var/tmp/journal-open-kKVhss removed.
Considering root directory '/var/tmp/journal-open-kKVhss'.
Root directory /var/tmp/journal-open-kKVhss added.
Journal effective settings seal=no keyed_hash=yes compress=zstd compress_threshold_bytes=8B
File /var/tmp/journal-open-kKVhss/one.journal added.

[... output omitted ...]

boot_id: 56ce5d35ae66473c8626de41ca625b23
boot_id: 4fedae2ff902483ab68049cfc5ab7bb7
Realtime timestamp 1798269595579213 smaller than previous realtime timestamp 1798269595579223, refusing entry.
boot_id: 295885c697ad47c3a848a99570f96014
Realtime timestamp 1798269595579281 smaller than previous realtime timestamp 1798269595579291, refusing entry.
Journal file /var/tmp/journal-boot-id-3Kgb7t/three.journal is synchronously transitioning to offline.
Starting new synchronous offlining operation for journal file /var/tmp/journal-boot-id-3Kgb7t/three.journal.
Journal file /var/tmp/journal-boot-id-3Kgb7t/two.journal is synchronously transitioning to offline.
Starting new synchronous offlining operation for journal file /var/tmp/journal-boot-id-3Kgb7t/two.journal.
Journal file /var/tmp/journal-boot-id-3Kgb7t/one.journal is synchronously transitioning to offline.
Starting new synchronous offlining operation for journal file /var/tmp/journal-boot-id-3Kgb7t/one.journal.
Considering root directory '/var/tmp/journal-boot-id-3Kgb7t'.
Root directory /var/tmp/journal-boot-id-3Kgb7t added.
Journal effective settings seal=no keyed_hash=yes compress=zstd compress_threshold_bytes=8B
File /var/tmp/journal-boot-id-3Kgb7t/one.journal added.
File /var/tmp/journal-boot-id-3Kgb7t/two.journal added.
File /var/tmp/journal-boot-id-3Kgb7t/three.journal added.
Found boot ID 56ce5d35ae66473c8626de41ca625b23 by offset 1.
Found boot ID 295885c697ad47c3a848a99570f96014 by offset 0.
Found boot ID 4fedae2ff902483ab68049cfc5ab7bb7 by offset -1.
Found boot ID 56ce5d35ae66473c8626de41ca625b23 by offset -2.
Found boot ID 4fedae2ff902483ab68049cfc5ab7bb7 by offset 1.
Found boot ID 4fedae2ff902483ab68049cfc5ab7bb7 by offset 1.
Found boot ID 295885c697ad47c3a848a99570f96014 by offset 2.
Found boot ID 56ce5d35ae66473c8626de41ca625b23 by offset 1.
Found boot ID 4fedae2ff902483ab68049cfc5ab7bb7 by offset 2.
Found boot ID 295885c697ad47c3a848a99570f96014 by offset 0.
Found boot ID 4fedae2ff902483ab68049cfc5ab7bb7 by offset -1.
Found boot ID 56ce5d35ae66473c8626de41ca625b23 by offset -1.
Found boot ID 295885c697ad47c3a848a99570f96014 by offset 1.
Found boot ID 56ce5d35ae66473c8626de41ca625b23 by offset 1.
Found boot ID 4fedae2ff902483ab68049cfc5ab7bb7 by offset 2.
Found boot ID 295885c697ad47c3a848a99570f96014 by offset 3.
Found boot ID 295885c697ad47c3a848a99570f96014 by offset 0.
Found boot ID 4fedae2ff902483ab68049cfc5ab7bb7 by offset -1.
Found boot ID 56ce5d35ae66473c8626de41ca625b23 by offset -2.
Found boot ID 4fedae2ff902483ab68049cfc5ab7bb7 by offset -1.
mmap cache statistics: 2362 category cache hit, 449 window list hit, 3 miss, 3 files, 3 windows, 0 unused
Root directory /var/tmp/journal-boot-id-3Kgb7t removed.
Done...
Vacuuming done, freed 0B of archived journals from ..
------------------------------------------------------------
6c7f69a NUMBER=8 (expected=8)
0a990ef845744c708399b15e66c7f69a NUMBER=7 (expected=7)
0a990ef845744c708399b15e66c7f69a NUMBER=6 (expected=6)
0a990ef845744c708399b15e66c7f69a NUMBER=5 (expected=5)
0a990ef845744c708399b15e66c7f69a NUMBER=4 (expected=4)
0a990ef845744c708399b15e66c7f69a NUMBER=3 (expected=3)
0a990ef845744c708399b15e66c7f69a NUMBER=2 (expected=2)
0a990ef845744c708399b15e66c7f69a NUMBER=1 (expected=1)
seqnum=1
seqnum=2
seqnum=3
seqnum=4
seqnum=5
seqnum=6
seqnum=5
seqnum=1
seqnum=2
seqnum=3
seqnum=4
seqnum=5
seqnum=6
seqnum=5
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

<a id="on-606"></a>

## 606. test-journal-match · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-journal-match
```

<details>
<summary>Command output · exit 0</summary>

```text
Considering root directory '/run/log/journal'.
Considering root directory '/var/log/journal'.
Root directory /var/log/journal added.
Considering root directory '/var/log/journal/remote'.
mmap cache statistics: 0 category cache hit, 0 window list hit, 0 miss, 0 files, 0 windows, 0 unused
Root directory /var/log/journal removed.
resulting match expression is: (((L3=ok OR L3=yes) OR ((L4_2=ok OR L4_2=yes) AND (L4_1=ok OR L4_1=yes))) AND ((TWO=two AND (ONE=two OR ONE=one)) OR (PIFF=paff AND (QUUX=yyyyy OR QUUX=xxxxx OR QUUX=mmmm) AND (HALLO= OR HALLO=WALDO) AND B=C\000D AND A=\001\002)))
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

<a id="on-607"></a>

## 607. test-journal-send · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-journal-send
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_journal_send_huge */
/* test_journal_send */
/* test_journal_print */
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

<a id="on-608"></a>

## 608. test-journal-stream · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-journal-stream
```

<details>
<summary>Command output · exit 0 · excerpt</summary>

[Full output (.gz)](../output/x86_64-on-608.log.gz)

```text
Reserving 1023 entries in field hash table.
Reserving 2047 entries in data hash table.
Journal effective settings seal=no keyed_hash=no compress=zstd compress_threshold_bytes=512B
Reserving 1023 entries in field hash table.
Reserving 2047 entries in data hash table.
Reserving 1023 entries in field hash table.
Reserving 2047 entries in data hash table.
Journal file /var/tmp/journal-stream-g6cJfJ/one.journal is synchronously transitioning to offline.
Starting new synchronous offlining operation for journal file /var/tmp/journal-stream-g6cJfJ/one.journal.
Journal file /var/tmp/journal-stream-g6cJfJ/two.journal is synchronously transitioning to offline.
Starting new synchronous offlining operation for journal file /var/tmp/journal-stream-g6cJfJ/two.journal.
Journal file /var/tmp/journal-stream-g6cJfJ/three.journal is synchronously transitioning to offline.
Starting new synchronous offlining operation for journal file /var/tmp/journal-stream-g6cJfJ/three.journal.
Considering root directory '/var/tmp/journal-stream-g6cJfJ'.
Root directory /var/tmp/journal-stream-g6cJfJ added.
Journal effective settings seal=no keyed_hash=no compress=zstd compress_threshold_bytes=8B
File /var/tmp/journal-stream-g6cJfJ/one.journal added.
File /var/tmp/journal-stream-g6cJfJ/two.journal added.
File /var/tmp/journal-stream-g6cJfJ/three.journal added.
	NUMBER=195
	NUMBER=190
	NUMBER=185
	NUMBER=180
	NUMBER=175
	NUMBER=170
	NUMBER=165
	NUMBER=160
	NUMBER=155
	NUMBER=150
	NUMBER=145
	NUMBER=140
	NUMBER=135
	NUMBER=130
	NUMBER=125
	NUMBER=120
	NUMBER=115
	NUMBER=110
	NUMBER=105
	NUMBER=100
	NUMBER=95
	NUMBER=90
	NUMBER=85
	NUMBER=80
	NUMBER=75
	NUMBER=70
	NUMBER=65
	NUMBER=60
	NUMBER=55
	NUMBER=50
	NUMBER=45
	NUMBER=40
	NUMBER=35
	NUMBER=30
	NUMBER=25
	NUMBER=20
	NUMBER=15
	NUMBER=10
	NUMBER=5
	NUMBER=0
	NUMBER=0
	NUMBER=5
	NUMBER=10
	NUMBER=15
	NUMBER=20
	NUMBER=25
	NUMBER=30
	NUMBER=35
	NUMBER=40
	NUMBER=45
	NUMBER=50
	NUMBER=55
	NUMBER=60
	NUMBER=65
	NUMBER=70
	NUMBER=75
	NUMBER=80
	NUMBER=85
	NUMBER=90
	NUMBER=95
	NUMBER=100
	NUMBER=105
	NUMBER=110
	NUMBER=115
	NUMBER=120
	NUMBER=125
	NUMBER=130
	NUMBER=135
	NUMBER=140
	NUMBER=145
	NUMBER=150
	NUMBER=155
	NUMBER=160
	NUMBER=165
	NUMBER=170
	NUMBER=175
	NUMBER=180
	NUMBER=185
	NUMBER=190
	NUMBER=195
cursor: s=76d44648cb72440a994983cada05144f;i=1;b=d60907a836d94e449faeeaed5de1f5cf;m=1db842ca950;t=66384449a241e;x=a27045f3abfa2ebc
	MAGIC=quux
	NUMBER=0
cursor: s=724667f8dd5d4b50b02f388bbb1321ff;i=1;b=d60907a836d94e449faeeaed5de1f5cf;m=1db842caa3b;t=66384449a2509;x=297b962c3c13e1b4
	MAGIC=waldo
	NUMBER=1
cursor: s=724667f8dd5d4b50b02f388bbb1321ff;i=2;b=d60907a836d94e449faeeaed5de1f5cf;m=1db842caa63;t=66384449a2531;x=8e1dc337ca5bb3d8
	MAGIC=waldo
	NUMBER=2
cursor: s=724667f8dd5d4b50b02f388bbb1321ff;i=3;b=d60907a836d94e449faeeaed5de1f5cf;m=1db842caa71;t=66384449a253f;x=ecd5ac6d40440526
	MAGIC=waldo
	NUMBER=3
cursor: s=724667f8dd5d4b50b02f388bbb1321ff;i=4;b=d60907a836d94e449faeeaed5de1f5cf;m=1db842cab73;t=66384449a2642;x=395570bc7360e7d2
	MAGIC=waldo
	NUMBER=4
cursor: s=724667f8dd5d4b50b02f388bbb1321ff;i=5;b=d60907a836d94e449faeeaed5de1f5cf;m=1db842cab83;t=66384449a2651;x=3094af36a4faa5b7
	MAGIC=quux
	NUMBER=5
cursor: s=724667f8dd5d4b50b02f388bbb1321ff;i=6;b=d60907a836d94e449faeeaed5de1f5cf;m=1db842cab8f;t=66384449a265e;x=7470deaffb7b9736
	MAGIC=waldo
	NUMBER=6

[... output omitted ...]

	MAGIC=quux
	NUMBER=170
cursor: s=491c8c18e2364d09b83eb140c91e861b;i=9e;b=d60907a836d94e449faeeaed5de1f5cf;m=1db8431a742;t=66384449f2210;x=942da506f5fea9c9
	MAGIC=quux
	NUMBER=175
cursor: s=86d2c29b3d2d4a9ab700ad57ed5371e9;i=13;b=d60907a836d94e449faeeaed5de1f5cf;m=1db8431a76d;t=66384449f223b;x=fe1ac94ef8628ec0
	MAGIC=quux
	NUMBER=180
cursor: s=491c8c18e2364d09b83eb140c91e861b;i=a7;b=d60907a836d94e449faeeaed5de1f5cf;m=1db8431a799;t=66384449f2267;x=cc71e94192b60b7c
	MAGIC=quux
	NUMBER=185
cursor: s=86d2c29b3d2d4a9ab700ad57ed5371e9;i=14;b=d60907a836d94e449faeeaed5de1f5cf;m=1db8431a7ca;t=66384449f2298;x=97cac630426946ce
	MAGIC=quux
	NUMBER=190
cursor: s=491c8c18e2364d09b83eb140c91e861b;i=b0;b=d60907a836d94e449faeeaed5de1f5cf;m=1db8431a7f3;t=66384449f22c2;x=1df95a12a65db7fb
	MAGIC=quux
	NUMBER=195
NEXT TEST
resulting match expression is: ((NUMBER=12 OR NUMBER=11 OR NUMBER=10) AND MAGIC=waldo)
cursor: s=491c8c18e2364d09b83eb140c91e861b;i=a;b=d60907a836d94e449faeeaed5de1f5cf;m=1db8431a044;t=66384449f1b13;x=2b94bf401094bc9e
	MAGIC=waldo
	NUMBER=11
cursor: s=491c8c18e2364d09b83eb140c91e861b;i=b;b=d60907a836d94e449faeeaed5de1f5cf;m=1db8431a050;t=66384449f1b1f;x=dd067399ff9a089f
	MAGIC=waldo
	NUMBER=12
NUMBER=199
NUMBER=198
NUMBER=197
NUMBER=196
NUMBER=195
NUMBER=194
NUMBER=193
NUMBER=192
NUMBER=191
NUMBER=189
NUMBER=188
NUMBER=187
NUMBER=186
NUMBER=185
NUMBER=184
NUMBER=183
NUMBER=182
NUMBER=181
NUMBER=179
NUMBER=178
NUMBER=177
NUMBER=176
NUMBER=175
NUMBER=174
NUMBER=173
NUMBER=172
NUMBER=171
NUMBER=169
NUMBER=168
NUMBER=167
NUMBER=166
NUMBER=165
NUMBER=164
NUMBER=163
NUMBER=162
NUMBER=161
NUMBER=159
NUMBER=158
NUMBER=157
NUMBER=156
NUMBER=155
NUMBER=154
NUMBER=153
NUMBER=152
NUMBER=151
NUMBER=149
NUMBER=148
NUMBER=147
NUMBER=146
NUMBER=145
NUMBER=144
NUMBER=143
NUMBER=142
NUMBER=141
NUMBER=139
NUMBER=138
NUMBER=137
NUMBER=136
NUMBER=135
NUMBER=134
NUMBER=133
NUMBER=132
NUMBER=131
NUMBER=129
NUMBER=128
NUMBER=127
NUMBER=126
NUMBER=125
NUMBER=124
NUMBER=123
NUMBER=122
NUMBER=121
NUMBER=119
NUMBER=118
NUMBER=117
NUMBER=116
NUMBER=115
NUMBER=114
NUMBER=113
NUMBER=112
NUMBER=111
NUMBER=109
NUMBER=108
NUMBER=107
NUMBER=106
NUMBER=105
NUMBER=104
NUMBER=103
NUMBER=102
NUMBER=101
NUMBER=99
NUMBER=98
NUMBER=97
NUMBER=96
NUMBER=95
NUMBER=94
NUMBER=93
NUMBER=92
NUMBER=91
NUMBER=89
NUMBER=88
NUMBER=87
NUMBER=86
NUMBER=85
NUMBER=84
NUMBER=83
NUMBER=82
NUMBER=81
NUMBER=79
NUMBER=78
NUMBER=77
NUMBER=76
NUMBER=75
NUMBER=74
NUMBER=73
NUMBER=72
NUMBER=71
NUMBER=69
NUMBER=68
NUMBER=67
NUMBER=66
NUMBER=65
NUMBER=64
NUMBER=63
NUMBER=62
NUMBER=61
NUMBER=59
NUMBER=58
NUMBER=57
NUMBER=56
NUMBER=55
NUMBER=54
NUMBER=53
NUMBER=52
NUMBER=51
NUMBER=49
NUMBER=48
NUMBER=47
NUMBER=46
NUMBER=45
NUMBER=44
NUMBER=43
NUMBER=42
NUMBER=41
NUMBER=39
NUMBER=38
NUMBER=37
NUMBER=36
NUMBER=35
NUMBER=34
NUMBER=33
NUMBER=32
NUMBER=31
NUMBER=29
NUMBER=28
NUMBER=27
NUMBER=26
NUMBER=25
NUMBER=24
NUMBER=23
NUMBER=22
NUMBER=21
NUMBER=19
NUMBER=18
NUMBER=17
NUMBER=16
NUMBER=15
NUMBER=14
NUMBER=13
NUMBER=12
NUMBER=11
NUMBER=9
NUMBER=8
NUMBER=7
NUMBER=6
NUMBER=5
NUMBER=4
NUMBER=3
NUMBER=2
NUMBER=1
NUMBER=190
NUMBER=180
NUMBER=170
NUMBER=160
NUMBER=150
NUMBER=140
NUMBER=130
NUMBER=120
NUMBER=110
NUMBER=100
NUMBER=90
NUMBER=80
NUMBER=70
NUMBER=60
NUMBER=50
NUMBER=40
NUMBER=30
NUMBER=20
NUMBER=10
NUMBER=0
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

<a id="on-609"></a>

## 609. test-journal-verify · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-journal-verify
```

<details>
<summary>Command output · exit 0 · excerpt</summary>

[Full output (.gz)](../output/x86_64-on-609.log.gz)

```text
Generating a test journal
Reserving 1023 entries in field hash table.
Reserving 2047 entries in data hash table.
Journal effective settings seal=no keyed_hash=yes compress=zstd compress_threshold_bytes=512B
Journal file /var/tmp/journal-9CpAqW/test.journal is synchronously transitioning to offline.
Starting new synchronous offlining operation for journal file /var/tmp/journal-9CpAqW/test.journal.
Verifying with key: n/a
Type: field hash table 
Type: data hash table 
Type: data 
Type: field 
Type: entry seqnum=1 monotonic=2042327736872 realtime=1798269598801141
Type: entry array 
Type: data 
Type: entry seqnum=2 monotonic=2042327737096 realtime=1798269598801366
Type: data 
Type: entry seqnum=3 monotonic=2042327737154 realtime=1798269598801424
Type: data 
Type: entry seqnum=4 monotonic=2042327737164 realtime=1798269598801435
Type: data 
Type: entry seqnum=5 monotonic=2042327737171 realtime=1798269598801441
Type: entry array 
Type: data 
Type: entry seqnum=6 monotonic=2042327737193 realtime=1798269598801464
Type: data 
Type: entry seqnum=7 monotonic=2042327737203 realtime=1798269598801474
Type: entry seqnum=8 monotonic=2042327737210 realtime=1798269598801481
Type: entry array 
Type: data 
Type: entry seqnum=9 monotonic=2042327737218 realtime=1798269598801488
Type: data 
Type: entry seqnum=10 monotonic=2042327737244 realtime=1798269598801514
Type: data 
Type: entry seqnum=11 monotonic=2042327737252 realtime=1798269598801523
Type: data 
Type: entry seqnum=12 monotonic=2042327737259 realtime=1798269598801530
Type: data 
Type: entry seqnum=13 monotonic=2042327737266 realtime=1798269598801537
Type: entry array 
Type: data 
Type: entry seqnum=14 monotonic=2042327737273 realtime=1798269598801544
Type: data 
Type: entry seqnum=15 monotonic=2042327737279 realtime=1798269598801550
Type: data 
Type: entry seqnum=16 monotonic=2042327737286 realtime=1798269598801557
Type: data 
Type: entry seqnum=17 monotonic=2042327737293 realtime=1798269598801563
Type: data 
Type: entry seqnum=18 monotonic=2042327737302 realtime=1798269598801572
Type: data 
Type: entry seqnum=19 monotonic=2042327737308 realtime=1798269598801579
Type: data 
Type: entry seqnum=20 monotonic=2042327737321 realtime=1798269598801592
Type: data 
Type: entry seqnum=21 monotonic=2042327737328 realtime=1798269598801598
Type: data 
Type: entry seqnum=22 monotonic=2042327737370 realtime=1798269598801640
Type: data 
Type: entry seqnum=23 monotonic=2042327737381 realtime=1798269598801652
Type: entry seqnum=24 monotonic=2042327737388 realtime=1798269598801659
Type: entry array 
Type: data 
Type: entry seqnum=25 monotonic=2042327737397 realtime=1798269598801668
Type: data 
Type: entry seqnum=26 monotonic=2042327737405 realtime=1798269598801675
Type: data 
Type: entry seqnum=27 monotonic=2042327737411 realtime=1798269598801681
Type: data 
Type: entry seqnum=28 monotonic=2042327737425 realtime=1798269598801696
Type: entry seqnum=29 monotonic=2042327737433 realtime=1798269598801704
Type: entry array 
Type: data 
Type: entry seqnum=30 monotonic=2042327737444 realtime=1798269598801714
Type: entry seqnum=31 monotonic=2042327737457 realtime=1798269598801728
Type: entry array 
Type: data 
Type: entry seqnum=32 monotonic=2042327737466 realtime=1798269598801736
Type: entry seqnum=33 monotonic=2042327737476 realtime=1798269598801747
Type: entry array 
Type: data 

[... output omitted ...]

Field hash table size: 1023
Rotate suggested: no
Head sequential number: 1 (1)
Tail sequential number: 6000 (1770)
Head realtime timestamp: Sat 2026-12-26 07:20:00 UTC (6638444c400cf)
Tail realtime timestamp: Sat 2026-12-26 07:20:00 UTC (6638444c58bca)
Tail monotonic timestamp: 3w 2d 15h 18min 49.829s (1db845810fb)
Objects: 6396
Entry objects: 6000
Data objects: 77
Data hash table fill: 3.8%
Field objects: 1
Field hash table fill: 0.1%
Tag objects: 0
Entry array objects: 316
Deepest field hash chain: 0
Deepest data hash chain: 1
Disk usage: 8M
File path: /var/tmp/journal-LyXHpv/test.journal
File ID: 986d75f2ce314dae99aeee6eb83d0554
Machine ID: 0123456789abcdef0123456789abcdef
Boot ID: d60907a836d94e449faeeaed5de1f5cf
Sequential number ID: 986d75f2ce314dae99aeee6eb83d0554
State: OFFLINE
Compatible flags: TAIL_ENTRY_BOOT_ID
Incompatible flags: COMPRESSED-ZSTD KEYED-HASH
Header size: 272
Arena size: 8388336
Data hash table size: 2047
Field hash table size: 1023
Rotate suggested: no
Head sequential number: 1 (1)
Tail sequential number: 6000 (1770)
Head realtime timestamp: Sat 2026-12-26 07:20:00 UTC (6638444c400cf)
Tail realtime timestamp: Sat 2026-12-26 07:20:00 UTC (6638444c58bca)
Tail monotonic timestamp: 3w 2d 15h 18min 49.829s (1db845810fb)
Objects: 6396
Entry objects: 6000
Data objects: 77
Data hash table fill: 3.8%
Field objects: 1
Field hash table fill: 0.1%
Tag objects: 0
Entry array objects: 316
Deepest field hash chain: 0
Deepest data hash chain: 1
Disk usage: 8M
File path: /var/tmp/journal-WxY4BK/test.journal
File ID: 170e4d73c6574465a0c2632826d5faa1
Machine ID: 0123456789abcdef0123456789abcdef
Boot ID: d60907a836d94e449faeeaed5de1f5cf
Sequential number ID: 170e4d73c6574465a0c2632826d5faa1
State: OFFLINE
Compatible flags: TAIL_ENTRY_BOOT_ID
Incompatible flags: COMPRESSED-ZSTD KEYED-HASH
Header size: 272
Arena size: 8388336
Data hash table size: 2047
Field hash table size: 1023
Rotate suggested: no
Head sequential number: 1 (1)
Tail sequential number: 6000 (1770)
Head realtime timestamp: Sat 2026-12-26 07:20:01 UTC (6638444cf897e)
Tail realtime timestamp: Sat 2026-12-26 07:20:01 UTC (6638444d0f841)
Tail monotonic timestamp: 3w 2d 15h 18min 50.578s (1db84637d72)
Objects: 6396
Entry objects: 6000
Data objects: 77
Data hash table fill: 3.8%
Field objects: 1
Field hash table fill: 0.1%
Tag objects: 0
Entry array objects: 316
Deepest field hash chain: 0
Deepest data hash chain: 0
Disk usage: 8M
File path: /var/tmp/journal-WxY4BK/test.journal
File ID: 170e4d73c6574465a0c2632826d5faa1
Machine ID: 0123456789abcdef0123456789abcdef
Boot ID: d60907a836d94e449faeeaed5de1f5cf
Sequential number ID: 170e4d73c6574465a0c2632826d5faa1
State: OFFLINE
Compatible flags: TAIL_ENTRY_BOOT_ID
Incompatible flags: COMPRESSED-ZSTD KEYED-HASH
Header size: 272
Arena size: 8388336
Data hash table size: 2047
Field hash table size: 1023
Rotate suggested: no
Head sequential number: 1 (1)
Tail sequential number: 6000 (1770)
Head realtime timestamp: Sat 2026-12-26 07:20:01 UTC (6638444cf897e)
Tail realtime timestamp: Sat 2026-12-26 07:20:01 UTC (6638444d0f841)
Tail monotonic timestamp: 3w 2d 15h 18min 50.578s (1db84637d72)
Objects: 6396
Entry objects: 6000
Data objects: 77
Data hash table fill: 3.8%
Field objects: 1
Field hash table fill: 0.1%
Tag objects: 0
Entry array objects: 316
Deepest field hash chain: 0
Deepest data hash chain: 0
Disk usage: 8M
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

<a id="on-610"></a>

## 610. test-journald-config · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-journald-config
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_config_forward_to_socket */
"/run/host/journal/socket" parsed as "/run/host/journal/socket", should be "/run/host/journal/socket"
socket_address_verify(&expected_addr, false) = 0
socket_address_verify(&conf, false) = 0
socket_address_family(&expected_addr) = 1
socket_address_family(&conf) = 1
expected_addr.size = 27
conf.size = 27
"@run/host/journal/socket" parsed as "@run/host/journal/socket", should be "@run/host/journal/socket"
socket_address_verify(&expected_addr, false) = 0
socket_address_verify(&conf, false) = 0
socket_address_family(&expected_addr) = 1
socket_address_family(&conf) = 1
expected_addr.size = 26
conf.size = 26
"192.168.0.1:1234" parsed as "192.168.0.1:1234", should be "192.168.0.1:1234"
socket_address_verify(&expected_addr, false) = 0
socket_address_verify(&conf, false) = 0
socket_address_family(&expected_addr) = 2
socket_address_family(&conf) = 2
expected_addr.size = 16
conf.size = 16
"[2001:db8:4006:812::200e]:8080" parsed as "[2001:db8:4006:812::200e]:8080", should be "[2001:db8:4006:812::200e]:8080"
socket_address_verify(&expected_addr, false) = 0
socket_address_verify(&conf, false) = 0
socket_address_family(&expected_addr) = 10
socket_address_family(&conf) = 10
expected_addr.size = 28
conf.size = 28
"vsock:123456:654321" parsed as "vsock:123456:654321", should be "vsock:123456:654321"
socket_address_verify(&expected_addr, false) = 0
socket_address_verify(&conf, false) = 0
socket_address_family(&expected_addr) = 40
socket_address_family(&conf) = 40
expected_addr.size = 16
conf.size = 16
: Failed to parse =256.123.45.12:1235, ignoring: Invalid argument
: Failed to parse =252.123.45.12:123500, ignoring: Numerical result out of range
: Failed to parse =252.123.45.12:0, ignoring: Invalid argument
: Failed to parse =252.123.45.12:-1, ignoring: Numerical result out of range
: Failed to parse =-1.123.45.12:22, ignoring: Invalid argument
: Failed to parse =[2001:db8:4006:812::200e]:80800, ignoring: Numerical result out of range
: Failed to parse =[1ffff:db8:4006:812::200e]:8080, ignoring: Invalid argument
: Failed to parse =[-1:db8:4006:812::200e]:8080, ignoring: Invalid argument
: Failed to parse =[2001:db8:4006:812::200e]:-1, ignoring: Numerical result out of range
: Failed to parse =a/b/c, ignoring: Invalid argument
: Failed to parse =vsock:4294967296:1234, ignoring: Numerical result out of range
: Failed to parse =vsock:1234:4294967296, ignoring: Numerical result out of range
: Failed to parse =vsock:abcd:1234, ignoring: Invalid argument
: Failed to parse =vsock:1234:abcd, ignoring: Invalid argument
: Failed to parse =vsock:1234, ignoring: Invalid argument
: Failed to parse =ahh yes sockets, mmh, ignoring: Invalid argument
/* test_config_compress */
: Compress= ambiguously specified as 1, enabling compression with default threshold.
: Compress= ambiguously specified as 0, disabling compression.
: Failed to parse =-1, ignoring: Numerical result out of range
: Failed to parse =blah blah, ignoring: Invalid argument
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

<a id="on-611"></a>

## 611. test-journald-rate-limit · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-journald-rate-limit
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_journal_ratelimit_test */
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

<a id="on-612"></a>

## 612. test-journald-syslog · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-journald-syslog
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_syslog_socket_replaces_existing_event_source */
/* test_syslog_parse_priority */
/* test_syslog_parse_identifier */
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

<a id="on-613"></a>

## 613. test-journald-tables · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-journald-tables
```

<details>
<summary>Command output · exit 0</summary>

```text
split_mode: -22 → (null) → -22
split_mode: -21 → (null) → -22
split_mode: -20 → (null) → -22
split_mode: -19 → (null) → -22
split_mode: -18 → (null) → -22
split_mode: -17 → (null) → -22
split_mode: -16 → (null) → -22
split_mode: -15 → (null) → -22
split_mode: -14 → (null) → -22
split_mode: -13 → (null) → -22
split_mode: -12 → (null) → -22
split_mode: -11 → (null) → -22
split_mode: -10 → (null) → -22
split_mode: -9 → (null) → -22
split_mode: -8 → (null) → -22
split_mode: -7 → (null) → -22
split_mode: -6 → (null) → -22
split_mode: -5 → (null) → -22
split_mode: -4 → (null) → -22
split_mode: -3 → (null) → -22
split_mode: -2 → (null) → -22
split_mode: -1 → (null) → -22
split_mode: 0 → uid → 0
split_mode: 1 → login → 1
split_mode: 2 → none → 2
split_mode: 3 → (null) → -22
storage: -22 → (null) → -22
storage: -21 → (null) → -22
storage: -20 → (null) → -22
storage: -19 → (null) → -22
storage: -18 → (null) → -22
storage: -17 → (null) → -22
storage: -16 → (null) → -22
storage: -15 → (null) → -22
storage: -14 → (null) → -22
storage: -13 → (null) → -22
storage: -12 → (null) → -22
storage: -11 → (null) → -22
storage: -10 → (null) → -22
storage: -9 → (null) → -22
storage: -8 → (null) → -22
storage: -7 → (null) → -22
storage: -6 → (null) → -22
storage: -5 → (null) → -22
storage: -4 → (null) → -22
storage: -3 → (null) → -22
storage: -2 → (null) → -22
storage: -1 → (null) → -22
storage: 0 → auto → 0
storage: 1 → volatile → 1
storage: 2 → persistent → 2
storage: 3 → none → 3
storage: 4 → (null) → -22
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

<a id="on-614"></a>

## 614. test-json · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-json
```

<details>
<summary>Command output · exit 0 · escaped or normalized</summary>

[Full output (.gz)](../output/x86_64-on-614.log.gz)

```text
/* test_must_be */
/* test_json_variant_compare */
null vs "a" → -1 (expected -1)
(null) vs "a" → -1 (expected -1)
0 vs 1 → -1 (expected -1)
1 vs 0 → 1 (expected 1)
0 vs 0 → 0 (expected 0)
1 vs 1 → 0 (expected 0)
1 vs null → 1 (expected 1)
null vs 1 → -1 (expected -1)
null vs null → 0 (expected 0)
false vs true → -1 (expected -1)
true vs false → 1 (expected 1)
true vs true → 0 (expected 0)
false vs false → 0 (expected 0)
"a" vs "b" → -1 (expected -1)
"b" vs "a" → 1 (expected 1)
18446744073709551615 vs 0 → 1 (expected 1)
0 vs 18446744073709551615 → -1 (expected -1)
18446744073709551615 vs 18446744073709551615 → 0 (expected 0)
-9223372036854775808 vs 18446744073709551615 → -1 (expected -1)
18446744073709551615 vs -9223372036854775808 → 1 (expected 1)
1.1 vs 3.4 → -1 (expected -1)
1 vs 3.4 → -1 (expected -1)
[1,2] vs [1,2] → 0 (expected 0)
[1,2] vs [2,1] → -1 (expected -1)
[1,2] vs [1,2,3] → -1 (expected -1)
{} vs {"a":"b"} → -1 (expected -1)
{"a":"b"} vs {"a":"b"} → 0 (expected 0)
{"a":"b"} vs {"b":"c"} → 1 (expected 1)
{"a":"b","b":"c"} vs {"b":"c","a":"b"} → 0 (expected 0)
{"a":"b","b":"c"} vs {"a":"b"} → 1 (expected 1)
/* test_job_id */
(string):1:7: JSON field 'a' is not a valid job ID.
(string):1:7: JSON field 'a' is not an unsigned integer, nor one formatted as decimal string.
/* test_access_mode */
(string):1:49: JSON field 'd' outside of valid range 0…0777.
/* test_unit_name */
JSON field 'instance' is not a valid unit name.
JSON field 'template' is not a valid unit name.
/* test_fd_info */
/* test_devnum */
JSON field 'devnum' is not a valid device number.
JSON field 'devnum' is not a valid device number.
/* test_pidref */
JSON field 'remote' refers to non-local PID, proceeding.
/* test_parse_continue */
/* test_json_dispatch_nullable */
Object field 'x7' may not be null.
Object field 'x7' has wrong type null, expected string.
Object field 'x7' has wrong type null, expected string.
/* test_json_iovec */
/* test_json_sensitive */
{
	"plain\x1b[0m" : "myservice.service\x1b[0m",
	"instance\x1b[0m" : "myservice@instance1.service\x1b[0m",
	"template\x1b[0m" : "myservice@.service\x1b[0m"
}
{"path":"/tmp/tester","stat":{"dev":{"major":0,"minor":86},"inode":3536515,"type":"dir","mode":"0755","linkCount":1,"uid":2000,"gid":2000,"size":248,"blockSize":4096,"blocks":0},"mountId":1215,"fileHandle":{"type":129,"handle":"g/Y1AAAAAAAAAAAA"}}
{"fd":3,"path":"/tmp/tester","stat":{"dev":{"major":0,"minor":86},"inode":3536515,"type":"dir","mode":"0755","linkCount":1,"uid":2000,"gid":2000,"size":248,"blockSize":4096,"blocks":0},"mountId":1215,"fileHandle":{"type":129,"handle":"g/Y1AAAAAAAAAAAA"}}
{"fd":3,"path":"/tmp/#3599499 (deleted)","stat":{"dev":{"major":0,"minor":86},"inode":3599499,"type":"reg","mode":"0600","linkCount":0,"uid":0,"gid":0,"size":0,"blockSize":4096,"blocks":0},"mountId":1215,"fileHandle":{"type":129,"handle":"i+w2AAAAAAAAAAAA"}}
{"fd":3,"path":"/sys/devices/virtual/net/lo/uevent","stat":{"dev":{"major":0,"minor":97},"inode":539846,"type":"reg","mode":"0644","linkCount":1,"uid":0,"gid":0,"size":4096,"blockSize":4096,"blocks":0},"mountId":992,"fileHandle":{"type":129,"handle":"xjwIAAAAAAABAAAA"}}
{"fd":1,"path":"/evidence/entry-00613.log","stat":{"dev":{"major":0,"minor":57},"inode":3599498,"type":"reg","mode":"0644","linkCount":1,"uid":0,"gid":0,"size":1584,"blockSize":4096,"blocks":8},"mountId":870,"fileHandle":{"type":77,"handle":"iuw2AAAAAAABAQAAAAAAAPZTAAA="}}
{"fd":3,"path":"socket:[7264934]","stat":{"dev":{"major":0,"minor":12},"inode":7264934,"type":"sock","mode":"0777","linkCount":1,"uid":0,"gid":0,"size":0,"blockSize":4096,"blocks":0},"mountId":14,"fileHandle":{"type":129,"handle":"ptpuAAAAAAAAAAAA"}}
{"fd":3,"path":"anon_inode:[pidfd]","stat":{"dev":{"major":0,"minor":8},"inode":1993268,"mode":"0700","linkCount":1,"uid":65534,"gid":65534,"size":0,"blockSize":4096,"blocks":0},"mountId":8,"fileHandle":{"type":254,"handle":"NGoeAAAAAAA="}}
{"fd":3,"path":"anon_inode:[pidfd]","stat":{"dev":{"major":0,"minor":8},"inode":1980399,"mode":"0700","linkCount":1,"uid":65534,"gid":65534,"size":0,"blockSize":4096,"blocks":0},"mountId":8,"fileHandle":{"type":254,"handle":"7zceAAAAAAA="}}
{"major":123,"minor":456}
{"major":4096,"minor":456}
{"major":123,"minor":1048576}
{
	"myself\x1b[0m" : {
		"pid\x1b[0m" : 1258\x1b[0m,
		"pidfdId\x1b[0m" : 1993268\x1b[0m,
		"bootId\x1b[0m" : "d60907a836d94e449faeeaed5de1f5cf\x1b[0m"
	},
	"pid1\x1b[0m" : {
		"pid\x1b[0m" : 1\x1b[0m,
		"pidfdId\x1b[0m" : 1980399\x1b[0m,
		"bootId\x1b[0m" : "d60907a836d94e449faeeaed5de1f5cf\x1b[0m"
	},
	"remote\x1b[0m" : {
		"pid\x1b[0m" : 1\x1b[0m,
		"pidfdId\x1b[0m" : 4711\x1b[0m,
		"bootId\x1b[0m" : "9a567f156b294551b74e90a438f5bd28\x1b[0m"
	},
	"automatic\x1b[0m" : {
		"pid\x1b[0m" : 0\x1b[0m
	}
}
{"nr1":"w7x4a27DvHJ6","nr2":"77756666777566666d696175"}
{
	"c\x1b[0m" : -9223372036854775808\x1b[0m,
	"d\x1b[0m" : "-9223372036854775808\x1b[0m",
	"e\x1b[0m" : {}
}
{
	"b\x1b[0m" : [
		"foo\x1b[0m",
		"bar\x1b[0m",
		"baz\x1b[0m",
		"qux\x1b[0m"
	],
	"c\x1b[0m" : -9223372036854775808\x1b[0m,
	"d\x1b[0m" : "-9223372036854775808\x1b[0m",
	"e\x1b[0m" : {}
}
{
	"b\x1b[0m" : [
		"foo\x1b[0m",
		"bar\x1b[0m",
		"baz\x1b[0m",
		"qux\x1b[0m"
	],
	"a\x1b[0m" : [
		"foo\x1b[0m",
		"bar\x1b[0m",
		"baz\x1b[0m",
		"bar\x1b[0m",
		"baz\x1b[0m",
		"foo\x1b[0m",
		"qux\x1b[0m",
		"baz\x1b[0m"
	],
	"c\x1b[0m" : -9223372036854775808\x1b[0m,
	"d\x1b[0m" : "-9223372036854775808\x1b[0m",
	"e\x1b[0m" : {}
}
{
	"b\x1b[0m" : [
		"foo\x1b[0m",
		"bar\x1b[0m",
		"baz\x1b[0m",
		"qux\x1b[0m"
	],
	"c\x1b[0m" : -9223372036854775808\x1b[0m,
	"a\x1b[0m" : [
		"foo\x1b[0m",
		"bar\x1b[0m",
		"baz\x1b[0m",
		"bar\x1b[0m",
		"baz\x1b[0m",
		"foo\x1b[0m",
		"qux\x1b[0m",
		"baz\x1b[0m"
	],
	"d\x1b[0m" : "-9223372036854775808\x1b[0m",
	"e\x1b[0m" : {}
}
{
	"b\x1b[0m" : [
		"foo\x1b[0m",
		"bar\x1b[0m",
		"baz\x1b[0m",
		"qux\x1b[0m"
	],
	"c\x1b[0m" : -9223372036854775808\x1b[0m,
	"d\x1b[0m" : "-9223372036854775808\x1b[0m",
	"a\x1b[0m" : [
		"foo\x1b[0m",
		"bar\x1b[0m",
		"baz\x1b[0m",
		"bar\x1b[0m",
		"baz\x1b[0m",
		"foo\x1b[0m",
		"qux\x1b[0m",
		"baz\x1b[0m"
	],
	"e\x1b[0m" : {}
}
{
	"b\x1b[0m" : [
		"foo\x1b[0m",
		"bar\x1b[0m",
		"baz\x1b[0m",
		"qux\x1b[0m"
	],
	"c\x1b[0m" : -9223372036854775808\x1b[0m,
	"d\x1b[0m" : "-9223372036854775808\x1b[0m",
	"e\x1b[0m" : {},
	"a\x1b[0m" : [
		"foo\x1b[0m",
		"bar\x1b[0m",
		"baz\x1b[0m",
		"bar\x1b[0m",
		"baz\x1b[0m",
/* test_json_dispatch_double */
/* test_json_dispatch_enum_define */
/* test_json_dispatch */
/* test_json_array_append_nodup */
/* test_json_array_append_without_source */
Number of elements in non-array/non-object JSON variant requested, returning 0.
/* test_json_array_append_with_source */
Number of elements in non-array/non-object JSON variant requested, returning 0.
/* test_json_variant_merge_objectb */
/* test_variant */
/* test_variant_one data="{\"k\": \"v\", \"foo\": [1, 2, 3], \"bar\": {\"zap\": null}}" */
formatted normally: {"k":"v","foo":[1,2,3],"bar":{"zap":null}}
formatted prettily:
{
	"k" : "v",
	"foo" : [
		1,
		2,
		3
	],
	"bar" : {
		"zap" : null
	}
}
/* test_1 */
/* test_variant_one data="{\"mutant\": [1, null, \"1\", {\"1\": [1, \"1\"]}], \"thisisaverylongproperty\": 1.27}" */
formatted normally: {"mutant":[1,null,"1",{"1":[1,"1"]}],"thisisaverylongproperty":1.270000000000000017764e+00}
formatted prettily:
{
	"mutant" : [
		1,
		null,
		"1",
		{
			"1" : [
				1,
				"1"
			]
		}
	],
	"thisisaverylongproperty" : 1.270000000000000017764e+00
}
/* test_2 */
/* test_variant_one data="{\"foo\" : \"\\u0935\\u093f\\u0935\\u0947\\u0915\\u0916\\u094d\\u092f\\u093e\\u0924\\u093f\\u0930\\u0935\\u093f\\u092a\\u094d\\u0932\\u0935\\u093e\\u0020\\u0939\\u093e\\u0928\\u094b\\u092a\\u093e\\u092f\\u0903\\u0964\"}" */
formatted normally: {"foo":"विवेकख्यातिरविप्लवा हानोपायः।"}
formatted prettily:
{
	"foo" : "विवेकख्यातिरविप्लवा हानोपायः।"
}
/* test_variant_one data="[ 0, -0, 0.0, -0.0, 0.000, -0.000, 0e0, -0e0, 0e+0, -0e-0, 0e-0, -0e000, 0e+000 ]" */
formatted normally: [0,0,0.000000000000000000000e+00,0.000000000000000000000e+00,0.000000000000000000000e+00,0.000000000000000000000e+00,0.000000000000000000000e+00,0.000000000000000000000e+00,0.000000000000000000000e+00,0.000000000000000000000e+00,0.000000000000000000000e+00,0.000000000000000000000e+00,0.000000000000000000000e+00]
formatted prettily:
[
	0,
	0,
	0.000000000000000000000e+00,
	0.000000000000000000000e+00,
	0.000000000000000000000e+00,
	0.000000000000000000000e+00,
	0.000000000000000000000e+00,
	0.000000000000000000000e+00,
	0.000000000000000000000e+00,
	0.000000000000000000000e+00,
	0.000000000000000000000e+00,
	0.000000000000000000000e+00,
	0.000000000000000000000e+00
]
/* test_zeroes */
/* test_tokenizer */
/* test_tokenizer_one data="x" */
/* test_tokenizer_one data="" */
/* test_tokenizer_one data=" " */
/* test_tokenizer_one data="0" */
/* test_tokenizer_one data="-0" */
/* test_tokenizer_one data="1234" */
/* test_tokenizer_one data="-1234" */
/* test_tokenizer_one data="18446744073709551615" */
/* test_tokenizer_one data="-9223372036854775808" */
/* test_tokenizer_one data="18446744073709551616" */
/* test_tokenizer_one data="-9223372036854775809" */
/* test_tokenizer_one data="-1234" */
/* test_tokenizer_one data="3.141" */
/* test_tokenizer_one data="0.0" */
/* test_tokenizer_one data="7e3" */
/* test_tokenizer_one data="-7e-3" */
/* test_tokenizer_one data="true" */
/* test_tokenizer_one data="false" */
/* test_tokenizer_one data="null" */
/* test_tokenizer_one data="{}" */
/* test_tokenizer_one data="\t {\n} \n" */
/* test_tokenizer_one data="[]" */
/* test_tokenizer_one data="\t [] \n\n" */
/* test_tokenizer_one data="\"\"" */
/* test_tokenizer_one data="\"foo\"" */
/* test_tokenizer_one data="\"foo\\nfoo\"" */
/* test_tokenizer_one data="{\"foo\" : \"bar\"}" */
/* test_tokenizer_one data="{\"foo\" : [true, false]}" */
/* test_tokenizer_one data="\"\357\277\275\"" */
/* test_tokenizer_one data="\"\\ufffd\"" */
/* test_tokenizer_one data="\"\\uf\"" */
/* test_tokenizer_one data="\"\\ud800a\"" */
/* test_tokenizer_one data="\"\\udc00\\udc00\"" */
/* test_tokenizer_one data="\"\\ud801\\udc37\"" */
/* test_tokenizer_one data="[1, 2, -3]" */
/* test_set_field */
/* test_float */
/* test_bisect */
/* test_normalize */
/* test_parse_depth */
/* test_depth */
max depth at 2048
		"foo\x1b[0m",
		"qux\x1b[0m",
		"baz\x1b[0m"
	]
}
{"a":18446744073709551615,"b":"18446744073709551615","c":-9223372036854775808,"d":"-9223372036854775808","e":4294967295,"f":"4294967295","g":-2147483648,"h":"-2147483648","i":65535,"j":"65535","k":-32768,"l":"-32768","m":255,"n":"255","o":-128,"p":"-128"}
Normal with color: {"k\x1b[0m":"v\x1b[0m","foo\x1b[0m":[1\x1b[0m,2\x1b[0m,3\x1b[0m],"bar\x1b[0m":{"zap\x1b[0m":\x1b[0;1;39mnull\x1b[0m}}
Pretty with color:
{
	"k\x1b[0m" : "v\x1b[0m",
	"foo\x1b[0m" : [
		1\x1b[0m,
		2\x1b[0m,
		3\x1b[0m
	],
	"bar\x1b[0m" : {
		"zap\x1b[0m" : \x1b[0;1;39mnull\x1b[0m
	}
}

Normal with color: {"mutant\x1b[0m":[1\x1b[0m,\x1b[0;1;39mnull\x1b[0m,"1\x1b[0m",{"1\x1b[0m":[1\x1b[0m,"1\x1b[0m"]}],"thisisaverylongproperty\x1b[0m":1.270000000000000017764e+00\x1b[0m}
Pretty with color:
{
	"mutant\x1b[0m" : [
		1\x1b[0m,
		\x1b[0;1;39mnull\x1b[0m,
		"1\x1b[0m",
		{
			"1\x1b[0m" : [
				1\x1b[0m,
				"1\x1b[0m"
			]
		}
	],
	"thisisaverylongproperty\x1b[0m" : 1.270000000000000017764e+00\x1b[0m
}

Normal with color: {"foo\x1b[0m":"विवेकख्यातिरविप्लवा हानोपायः।\x1b[0m"}
Pretty with color:
{
	"foo\x1b[0m" : "विवेकख्यातिरविप्लवा हानोपायः।\x1b[0m"
}

Normal with color: [0\x1b[0m,0\x1b[0m,0.000000000000000000000e+00\x1b[0m,0.000000000000000000000e+00\x1b[0m,0.000000000000000000000e+00\x1b[0m,0.000000000000000000000e+00\x1b[0m,0.000000000000000000000e+00\x1b[0m,0.000000000000000000000e+00\x1b[0m,0.000000000000000000000e+00\x1b[0m,0.000000000000000000000e+00\x1b[0m,0.000000000000000000000e+00\x1b[0m,0.000000000000000000000e+00\x1b[0m,0.000000000000000000000e+00\x1b[0m]
Pretty with color:
[
	0\x1b[0m,
	0\x1b[0m,
	0.000000000000000000000e+00\x1b[0m,
	0.000000000000000000000e+00\x1b[0m,
	0.000000000000000000000e+00\x1b[0m,
	0.000000000000000000000e+00\x1b[0m,
	0.000000000000000000000e+00\x1b[0m,
	0.000000000000000000000e+00\x1b[0m,
	0.000000000000000000000e+00\x1b[0m,
	0.000000000000000000000e+00\x1b[0m,
	0.000000000000000000000e+00\x1b[0m,
	0.000000000000000000000e+00\x1b[0m,
	0.000000000000000000000e+00\x1b[0m
]

[
	2.225073858507201383090e-308\x1b[0m,
	1.797693134862315708145e+308\x1b[0m,
	\x1b[0;1;39mnull\x1b[0m,
	\x1b[0;1;39mnull\x1b[0m,
	\x1b[0;1;39mnull\x1b[0m,
	\x1b[0;1;39mnull\x1b[0m,
	0.000000000000000000000e+00\x1b[0m,
	1.000000000000000000000e+01\x1b[0m,
	-1.000000000000000000000e+01\x1b[0m,
	1.112536929253600691545e-308\x1b[0m,
	-1.112536929253600691545e-308\x1b[0m
]
[
	2.225073858507202371222e-308\x1b[0m,
	1.797693134862315308977e+308\x1b[0m,
	\x1b[0;1;39mnull\x1b[0m,
	\x1b[0;1;39mnull\x1b[0m,
	\x1b[0;1;39mnull\x1b[0m,
	\x1b[0;1;39mnull\x1b[0m,
	0.000000000000000000000e+00\x1b[0m,
	1.000000000000000000000e+01\x1b[0m,
	-1.000000000000000000000e+01\x1b[0m,
	1.112536929253601185611e-308\x1b[0m,
	-1.112536929253601185611e-308\x1b[0m
]
{
	"z\x1b[0m" : "<zz>\x1b[0m",
	"y\x1b[0m" : "<yy>\x1b[0m",
	"w\x1b[0m" : "<ww>\x1b[0m",
	"v\x1b[0m" : "<vv>\x1b[0m",
	"t\x1b[0m" : "<tt>\x1b[0m",
	"s\x1b[0m" : "<ss>\x1b[0m",
	"q\x1b[0m" : "<qq>\x1b[0m",
	"p\x1b[0m" : "<pp>\x1b[0m",
	"n\x1b[0m" : "<nn>\x1b[0m",
	"m\x1b[0m" : "<mm>\x1b[0m",
	"k\x1b[0m" : "<kk>\x1b[0m",
	"j\x1b[0m" : "<jj>\x1b[0m",
	"h\x1b[0m" : "<hh>\x1b[0m",
	"g\x1b[0m" : "<gg>\x1b[0m",
	"e\x1b[0m" : "<ee>\x1b[0m",
	"d\x1b[0m" : "<dd>\x1b[0m",
	"b\x1b[0m" : "<bb>\x1b[0m",
	"a\x1b[0m" : "<aa>\x1b[0m"
}
{
	"a\x1b[0m" : "<aa>\x1b[0m",
	"b\x1b[0m" : "<bb>\x1b[0m",
	"d\x1b[0m" : "<dd>\x1b[0m",
	"e\x1b[0m" : "<ee>\x1b[0m",
	"g\x1b[0m" : "<gg>\x1b[0m",
	"h\x1b[0m" : "<hh>\x1b[0m",
	"j\x1b[0m" : "<jj>\x1b[0m",
	"k\x1b[0m" : "<kk>\x1b[0m",
	"m\x1b[0m" : "<mm>\x1b[0m",
	"n\x1b[0m" : "<nn>\x1b[0m",
	"p\x1b[0m" : "<pp>\x1b[0m",
	"q\x1b[0m" : "<qq>\x1b[0m",
	"s\x1b[0m" : "<ss>\x1b[0m",
	"t\x1b[0m" : "<tt>\x1b[0m",
	"v\x1b[0m" : "<vv>\x1b[0m",
	"w\x1b[0m" : "<ww>\x1b[0m",
	"y\x1b[0m" : "<yy>\x1b[0m",
	"z\x1b[0m" : "<zz>\x1b[0m"
}
[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":[{"key":"start"}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}/* test_parse_fd */
Assertion '!((~(flags) & (SD_JSON_PARSE_DONATE_FD)) == 0)' failed at src/libsystemd/sd-json/sd-json.c:3549, function sd_json_parse_fd(), ignoring.
/* test_source */
/* test_json_parse_file_invalid */
/* test_json_parse_file_empty */
/* test_json_buildo */
/* test_build */
GOT: [{"x":true,"y":{"this":null}},null,null,null,null,77,["foobar","zzz"],["one","two","three","four"]]
GOT: 3.141592653589793115998e+00
GOT: 3.141592653589793115998e+00
/* test_json_dispatch_in_addr_data */
JSON field 'addr' is array of unexpected size.
JSON field 'addr' is array of unexpected size.
JSON field 'addr' is not an array.
Element 0 of JSON field 'addr' is out of range 0…255.
Element 0 of JSON field 'addr' is out of range 0…255.
JSON field 'addr' is array of unexpected size.
JSON field 'addr' is array of unexpected size.
JSON field 'addr' is not an array.
/* test_json_dispatch_in6_addr */
Expected JSON field 'addr' to be an array of 16 bytes.
Expected JSON field 'addr' to be an array of 16 bytes.
JSON field 'addr' is not an array.
/* test_json_dispatch_in_addr */
Expected JSON field 'addr' to be an array of 4 bytes.
Expected JSON field 'addr' to be an array of 4 bytes.
JSON field 'addr' is not an array.
Element 0 of JSON field 'addr' is out of range 0…255.
Element 0 of JSON field 'addr' is not an unsigned integer.
]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]}]
--- original begin ---


{
"foo" : "bar", 
"qüüx" : [ 1, 2, 3,
4,
5 ],
"miep" : { "hallo" : 1 },

"zzzzzz" 
:
[ true, 
false, 7.5, {} ]
}
--- original end ---
--- non-pretty begin ---
{"foo":"bar","qüüx":[1,2,3,4,5],"miep":{"hallo":1},"zzzzzz":[true,false,7.500000000000000000000e+00,{}]}
--- non-pretty end ---
--- pretty begin ---
[waldo: 3: 1] {
[waldo: 4: 1] 	"foo\x1b[0m" : "bar\x1b[0m",
[waldo: 5: 1] 	"qüüx\x1b[0m" : [
[waldo: 5:12] 		1\x1b[0m,
[waldo: 5:15] 		2\x1b[0m,
[waldo: 5:18] 		3\x1b[0m,
[waldo: 6: 1] 		4\x1b[0m,
[waldo: 7: 1] 		5\x1b[0m
              	],
[waldo: 8: 1] 	"miep\x1b[0m" : {
[waldo: 8:12] 		"hallo\x1b[0m" : 1\x1b[0m
              	},
[waldo:10: 1] 	"zzzzzz\x1b[0m" : [
[waldo:12: 3] 		\x1b[0;1;39mtrue\x1b[0m,
[waldo:13: 1] 		\x1b[0;1;39mfalse\x1b[0m,
[waldo:13: 8] 		7.500000000000000000000e+00\x1b[0m,
[waldo:13:13] 		{}
              	]
              }
--- pretty end ---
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

<a id="on-615"></a>

## 615. test-kbd-util · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-kbd-util
```

<details>
<summary>Command output · exit 0</summary>

```text
Found keymap: 3l
Found keymap: ANSI-dvorak
Found keymap: adnw
Found keymap: amiga-de
Found keymap: amiga-us
Found keymap: apple-a1048-sv
Found keymap: apple-a1243-sv
Found keymap: apple-a1243-sv-fn-reverse
Found keymap: apple-internal-0x0253-sv
Found keymap: apple-internal-0x0253-sv-fn-reverse
Found keymap: applkey
Found keymap: atari-de
Found keymap: atari-se
Found keymap: atari-uk-falcon
Found keymap: atari-us
Found keymap: azerty
Found keymap: backspace
Found keymap: bashkir
Found keymap: be-latin1
Found keymap: bg-cp1251
Found keymap: bg-cp855
Found keymap: bg_bds-cp1251
Found keymap: bg_bds-utf8
Found keymap: bg_pho-cp1251
Found keymap: bg_pho-utf8
Found keymap: bone
Found keymap: br-abnt
Found keymap: br-abnt2
Found keymap: br-latin1-abnt2
Found keymap: br-latin1-us
Found keymap: by
Found keymap: by-cp1251
Found keymap: bywin-cp1251
Found keymap: ca
Found keymap: carpalx
Found keymap: carpalx-full
Found keymap: cf
Found keymap: croat
Found keymap: ctrl
Found keymap: cz
Found keymap: cz-cp1250
Found keymap: cz-lat2
Found keymap: cz-lat2-prog
Found keymap: cz-us-qwertz
Found keymap: de
Found keymap: de-latin1
Found keymap: de-latin1-nodeadkeys
Found keymap: de-mobii
Found keymap: de_CH-latin1
Found keymap: de_alt_UTF-8
Found keymap: defkeymap
Found keymap: defkeymap_V1.0
Found keymap: dk
Found keymap: dk-latin1
Found keymap: dvorak
Found keymap: dvorak-ca-fr
Found keymap: dvorak-de
Found keymap: dvorak-es
Found keymap: dvorak-fr
Found keymap: dvorak-l
Found keymap: dvorak-la
Found keymap: dvorak-no
Found keymap: dvorak-programmer
Found keymap: dvorak-r
Found keymap: dvorak-ru
Found keymap: dvorak-sv-a1
Found keymap: dvorak-sv-a5
Found keymap: dvorak-uk
Found keymap: dvorak-ukp
Found keymap: emacs
Found keymap: emacs2
Found keymap: en
Found keymap: en-latin9
Found keymap: es
Found keymap: es-cp850
Found keymap: et
Found keymap: et-nodeadkeys
Found keymap: euro
Found keymap: euro1
Found keymap: euro2
Found keymap: fa
Found keymap: fi
Found keymap: fr
Found keymap: fr-afnor
Found keymap: fr-bepo
Found keymap: fr-bepo-latin9
Found keymap: fr-latin1
Found keymap: fr-latin9
Found keymap: fr-pc
Found keymap: fr_CH
Found keymap: fr_CH-latin1
Found keymap: ge
Found keymap: gr
Found keymap: gr-pc
Found keymap: hcesar
Found keymap: hu
Found keymap: hu101
Found keymap: ie
Found keymap: il
Found keymap: il-heb
Found keymap: il-phonetic
Found keymap: is-latin1
Found keymap: is-latin1-us
Found keymap: it
Found keymap: it-ibm
Found keymap: it2
Found keymap: jp106
Found keymap: kazakh
Found keymap: keypad
Found keymap: koy
Found keymap: ky_alt_sh-UTF-8
Found keymap: kyrgyz
Found keymap: la-latin1
Found keymap: lt
Found keymap: lt.baltic
Found keymap: lt.l4
Found keymap: lv
Found keymap: lv-tilde
Found keymap: mac-be
Found keymap: mac-de-latin1
Found keymap: mac-de-latin1-nodeadkeys
Found keymap: mac-de_CH
Found keymap: mac-dk-latin1
Found keymap: mac-dvorak
Found keymap: mac-es
Found keymap: mac-euro
Found keymap: mac-euro2
Found keymap: mac-fi-latin1
Found keymap: mac-fr
Found keymap: mac-fr-legacy
Found keymap: mac-fr_CH-latin1
Found keymap: mac-it
Found keymap: mac-no-latin1
Found keymap: mac-pl
Found keymap: mac-pt-latin1
Found keymap: mac-se
Found keymap: mac-template
Found keymap: mac-uk
Found keymap: mac-us
Found keymap: mk
Found keymap: mk-cp1251
Found keymap: mk-utf
Found keymap: mk0
Found keymap: mod-dh-ansi-us
Found keymap: mod-dh-ansi-us-awing
Found keymap: mod-dh-ansi-us-fatz
Found keymap: mod-dh-ansi-us-fatz-wide
Found keymap: mod-dh-ansi-us-wide
Found keymap: mod-dh-iso-uk
Found keymap: mod-dh-iso-uk-wide
Found keymap: mod-dh-iso-us
Found keymap: mod-dh-iso-us-wide
Found keymap: mod-dh-matrix-us
Found keymap: neo
Found keymap: neoqwertz
Found keymap: nl
Found keymap: nl2
Found keymap: no
Found keymap: no-latin1
Found keymap: pc110
Found keymap: pl
Found keymap: pl1
Found keymap: pl2
Found keymap: pl3
Found keymap: pl4
Found keymap: pt
Found keymap: pt-latin1
Found keymap: pt-latin9
Found keymap: ro
Found keymap: ro_std
Found keymap: ro_win
Found keymap: ru
Found keymap: ru-cp1251
Found keymap: ru-ms
Found keymap: ru-yawerty
Found keymap: ru1
Found keymap: ru2
Found keymap: ru3
Found keymap: ru4
Found keymap: ru_win
Found keymap: ruwin_alt-CP1251
Found keymap: ruwin_alt-KOI8-R
Found keymap: ruwin_alt-UTF-8
Found keymap: ruwin_alt_sh-UTF-8
Found keymap: ruwin_cplk-CP1251
Found keymap: ruwin_cplk-KOI8-R
Found keymap: ruwin_cplk-UTF-8
Found keymap: ruwin_ct_sh-CP1251
Found keymap: ruwin_ct_sh-KOI8-R
Found keymap: ruwin_ct_sh-UTF-8
Found keymap: ruwin_ctrl-CP1251
Found keymap: ruwin_ctrl-KOI8-R
Found keymap: ruwin_ctrl-UTF-8
Found keymap: se-fi-ir209
Found keymap: se-fi-lat6
Found keymap: se-ir209
Found keymap: se-lat6
Found keymap: sg
Found keymap: sg-latin1
Found keymap: sg-latin1-lk450
Found keymap: sg-mac
Found keymap: sk-prog-qwerty
Found keymap: sk-prog-qwertz
Found keymap: sk-qwerty
Found keymap: sk-qwertz
Found keymap: slovene
Found keymap: sr-cy
Found keymap: sr-latin
Found keymap: sun-pl
Found keymap: sun-pl-altgraph
Found keymap: sundvorak
Found keymap: sunkeymap
Found keymap: sunt4-es
Found keymap: sunt4-fi-latin1
Found keymap: sunt4-no-latin1
Found keymap: sunt5-cz-us
Found keymap: sunt5-de-latin1
Found keymap: sunt5-es
Found keymap: sunt5-fi-latin1
Found keymap: sunt5-fr-latin1
Found keymap: sunt5-ru
Found keymap: sunt5-uk
Found keymap: sunt5-us-cz
Found keymap: sunt6-uk
Found keymap: sv-latin1
Found keymap: tj_alt-UTF8
Found keymap: tr_f-latin5
Found keymap: tr_q-latin5
Found keymap: tralt
Found keymap: trf
Found keymap: trq
Found keymap: ttwin_alt-UTF-8
Found keymap: ttwin_cplk-UTF-8
Found keymap: ttwin_ct_sh-UTF-8
Found keymap: ttwin_ctrl-UTF-8
Found keymap: ua
Found keymap: ua-cp1251
Found keymap: ua-utf
Found keymap: ua-utf-ws
Found keymap: ua-ws
Found keymap: uk
Found keymap: unicode
Found keymap: us
Found keymap: us-acentos
Found keymap: us1
Found keymap: wangbe
Found keymap: wangbe2
Found keymap: windowkeys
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

<a id="on-616"></a>

## 616. test-kexec · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-kexec
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_system_kernel */
test-kexec: No kernel image found on this system, skipping tests: No such file or directory
/* test_zboot_synthetic */
Loaded shared library 'libz.so.1' via dlopen().
gzip compression finished (512 -> 26 bytes, 5.1%)
Detected ZBOOT image '/tmp/test-kexec-zboot.pn6c10' (compression=gzip, offset=64, size=26)
/* test_gzip_round_trip */
gzip compression finished (4096 -> 40 bytes, 1.0%)
Detected gzip-compressed kernel '/tmp/test-kexec-gz.86xGEm', decompressing.
gzip decompression finished (40 -> 4096 bytes, 10240.0%)
/* test_passthrough_unrecognized */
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

<a id="on-617"></a>

## 617. test-label · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-label
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_label_ops_post */
Error in getting file status =>: No such file or directory
Error in getting file status =>: No such file or directory
Error in pathname =>: Permission denied
Error in pathname =>: Invalid argument
/* test_label_ops_pre */
Error in pathname =>: Permission denied
Error in pathname =>: Invalid argument
Error in pathname =>: File name too long
/* test_label_ops_set */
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

<a id="on-618"></a>

## 618. test-libcrypt-util · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-libcrypt-util
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_hash_password */
Shared library 'libcrypt.so.2' is not available: libcrypt.so.2: cannot open shared object file: No such file or directory
Loaded shared library 'libcrypt.so.1' via dlopen().
Generating salt for hash prefix: $y$
"abc123" → "$y$j9T$BaL3zIs9QcsfN/XaAGKxB0$zAhj7kvOziW/XpFiIY3XKV65Q8e2IxHfuAwlAreDVyA"
Generating salt for hash prefix: $y$
"h⸿sło" → "$y$j9T$Bvu6AbLXW4j6wLJdsyVeg/$.GsCCXJNMzd4k574PDIUT4dljXfmBO3c04VvDa3oL/D"
/* test_make_salt */
Generating salt for hash prefix: $y$
$y$j9T$MSNfmmXdDVSyRbBGzgwYi/
Generating salt for hash prefix: $y$
$y$j9T$cQIvhjE.XCj8thF9NvEbX0
Generating salt for hash prefix: $y$
$y$j9T$kQRDXMoVmYJtlZClIhS.1.
Generating salt for hash prefix: $y$
$y$j9T$GlFCc3vmqvGE6xeRZvq/S1
Generating salt for hash prefix: $y$
$y$j9T$Eua0om.n4wiw7chwIlraS.
Generating salt for hash prefix: $y$
$y$j9T$8Izfr1ayIZ2fPUQ2oisMO0
Generating salt for hash prefix: $y$
$y$j9T$G0AEbbrrEHMz6qoFUslJ/.
Generating salt for hash prefix: $y$
$y$j9T$xkLAIs31tDaZeR2ONkY0u/
Generating salt for hash prefix: $y$
$y$j9T$Cb3NHEUStah7FE2WM9VBD1
Generating salt for hash prefix: $y$
$y$j9T$CXtLmfR.2lOVt5925ncwZ/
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

<a id="on-619"></a>

## 619. test-libmount · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-libmount
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_libmount_unescaping */
/* test_libmount_unescaping_one escaped space + utf8 */
Loaded shared library 'libmount.so.1' via dlopen().
from '729 38 0:59 / /tmp/\342\200\236zupa\\040z\304\231bowa\342\200\235 rw,relatime shared:395 - tmpfs die\\040Br\303\274he rw,seclabel'
source: 'die Brühe'
source: 'die Br\303\274he'
source: 'die Brühe'
expected: 'die Brühe'
target: '/tmp/„zupa zębowa”'
target: '/tmp/\342\200\236zupa z\304\231bowa\342\200\235'
target: '/tmp/„zupa zębowa”'
expected: '/tmp/„zupa zębowa”'
/* test_libmount_unescaping_one escaped newline */
from '729 38 0:59 / /tmp/x\\012y rw,relatime shared:395 - tmpfs newline rw,seclabel'
source: 'newline'
source: 'newline'
source: 'newline'
expected: 'newline'
target: '/tmp/x
y'
target: '/tmp/x\ny'
target: '/tmp/x
y'
expected: '/tmp/x
y'
/* test_libmount_unescaping_one empty source */
from '760 38 0:60 / /tmp/emptysource rw,relatime shared:410 - tmpfs  rw,seclabel'
source: ''
source: ''
source: ''
expected: ''
target: '/tmp/emptysource'
target: '/tmp/emptysource'
target: '/tmp/emptysource'
expected: '/tmp/emptysource'
/* test_libmount_unescaping_one foo\rbar */
from '790 38 0:61 / /tmp/foo\rbar rw,relatime shared:425 - tmpfs tmpfs rw,seclabel'
source: 'tmpfs'
source: 'tmpfs'
source: 'tmpfs'
expected: 'tmpfs'
target: '/tmp/foo
bar'
target: '/tmp/foo\rbar'
target: '/tmp/foo
bar'
expected: '/tmp/foo
bar'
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

<a id="on-620"></a>

## 620. test-libsystemd-sym · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-libsystemd-sym
```

<details>
<summary>Command output · exit 0 · excerpt</summary>

[Full output (.gz)](../output/x86_64-on-620.log.gz)

```text
From symbol file:
0x7f5767668a40: sd_booted
0x7f576769a1f0: sd_bus_add_fallback
0x7f576769ae20: sd_bus_add_fallback_vtable
0x7f57676adaf0: sd_bus_add_filter
0x7f57676b18c0: sd_bus_add_match
0x7f57676b18e0: sd_bus_add_match_async
0x7f576769ae40: sd_bus_add_node_enumerator
0x7f576769a1e0: sd_bus_add_object
0x7f576769b130: sd_bus_add_object_manager
0x7f576769ae00: sd_bus_add_object_vtable
0x7f57676b1f10: sd_bus_attach_event
0x7f57676ab3f0: sd_bus_call
0x7f57676a9dc0: sd_bus_call_async
0x7f5767679a70: sd_bus_call_method
0x7f5767678cf0: sd_bus_call_method_async
0x7f5767678a80: sd_bus_call_method_asyncv
0x7f57676797b0: sd_bus_call_methodv
0x7f57676a94c0: sd_bus_can_send
0x7f57676a6590: sd_bus_close
0x7f57676a66d0: sd_bus_close_unref
0x7f5767680be0: sd_bus_creds_get_audit_login_uid
0x7f5767680b50: sd_bus_creds_get_audit_session_id
0x7f5767674300: sd_bus_creds_get_augmented_mask
0x7f576767fe50: sd_bus_creds_get_cgroup
0x7f5767680750: sd_bus_creds_get_cmdline
0x7f576767fc70: sd_bus_creds_get_comm
0x7f5767681b80: sd_bus_creds_get_description
0x7f576767f730: sd_bus_creds_get_egid
0x7f57676743c0: sd_bus_creds_get_euid
0x7f576767fdd0: sd_bus_creds_get_exe
0x7f576767f830: sd_bus_creds_get_fsgid
0x7f57676744c0: sd_bus_creds_get_fsuid
0x7f576767f6b0: sd_bus_creds_get_gid
0x7f57676742c0: sd_bus_creds_get_mask
0x7f5767680610: sd_bus_creds_get_owner_uid
0x7f576767f930: sd_bus_creds_get_pid
0x7f576767f9d0: sd_bus_creds_get_pidfd_dup
0x7f576767faa0: sd_bus_creds_get_ppid
0x7f576767fbc0: sd_bus_creds_get_selinux_context
0x7f57676804c0: sd_bus_creds_get_session
0x7f576767f7b0: sd_bus_creds_get_sgid
0x7f57676801d0: sd_bus_creds_get_slice
0x7f5767674440: sd_bus_creds_get_suid
0x7f576767f8b0: sd_bus_creds_get_supplementary_gids
0x7f576767fb20: sd_bus_creds_get_tid
0x7f576767fd20: sd_bus_creds_get_tid_comm
0x7f5767680c80: sd_bus_creds_get_tty
0x7f5767674340: sd_bus_creds_get_uid
0x7f5767680d10: sd_bus_creds_get_unique_name
0x7f576767ff00: sd_bus_creds_get_unit
0x7f5767680320: sd_bus_creds_get_user_slice
0x7f5767680050: sd_bus_creds_get_user_unit
0x7f5767680d90: sd_bus_creds_get_well_known_names
0x7f576767ef50: sd_bus_creds_has_bounding_cap
0x7f576767edd0: sd_bus_creds_has_effective_cap
0x7f576767eed0: sd_bus_creds_has_inheritable_cap
0x7f576767ee50: sd_bus_creds_has_permitted_cap
0x7f5767677d10: sd_bus_creds_new_from_pid
0x7f5767677e40: sd_bus_creds_new_from_pidfd
0x7f576767e390: sd_bus_creds_ref
0x7f5767677180: sd_bus_creds_unref
0x7f57676b2200: sd_bus_default
0x7f57676b2650: sd_bus_default_flush_close
0x7f57676b22f0: sd_bus_default_system
0x7f57676b23e0: sd_bus_default_user
0x7f57676b1db0: sd_bus_detach_event
0x7f576769d960: sd_bus_emit_interfaces_added
0x7f576769d300: sd_bus_emit_interfaces_added_strv
0x7f576769dfb0: sd_bus_emit_interfaces_removed
0x7f576769dc50: sd_bus_emit_interfaces_removed_strv
0x7f576769c430: sd_bus_emit_object_added
0x7f576769ca00: sd_bus_emit_object_removed
0x7f576769c110: sd_bus_emit_properties_changed
0x7f576769bca0: sd_bus_emit_properties_changed_strv
0x7f5767679710: sd_bus_emit_signal
0x7f5767679650: sd_bus_emit_signal_to
0x7f57676793e0: sd_bus_emit_signal_tov
0x7f57676796f0: sd_bus_emit_signalv
0x7f57676af0a0: sd_bus_enqueue_for_read
0x7f5767683ff0: sd_bus_error_add_map
0x7f5767683860: sd_bus_error_copy
0x7f5767683160: sd_bus_error_free
0x7f5767683b50: sd_bus_error_get_errno
0x7f57676839e0: sd_bus_error_has_name

[... output omitted ...]

0x7f57676e67d0: sd_varlink_get_peer_pid
0x7f57676e68b0: sd_varlink_get_peer_pidfd
0x7f57676e65d0: sd_varlink_get_peer_uid
0x7f57676e69a0: sd_varlink_get_server
0x7f57676dc8c0: sd_varlink_get_timeout
0x7f57676e6470: sd_varlink_get_userdata
0x7f57676e7df0: sd_varlink_idl_dump
0x7f57676e80b0: sd_varlink_idl_format
0x7f57676e7fd0: sd_varlink_idl_format_full
0x7f57676e8130: sd_varlink_idl_parse
0x7f57676e80d0: sd_varlink_interface_free
0x7f57676ea1f0: sd_varlink_invocation
0x7f57676df410: sd_varlink_invoke
0x7f57676dfbf0: sd_varlink_invokeb
0x7f57676dc710: sd_varlink_is_connected
0x7f57676dc6b0: sd_varlink_is_idle
0x7f57676ec130: sd_varlink_notify
0x7f57676ec310: sd_varlink_notifyb
0x7f57676df5b0: sd_varlink_observe
0x7f57676dfd70: sd_varlink_observeb
0x7f57676e6d30: sd_varlink_peek_dup_fd
0x7f57676e6cc0: sd_varlink_peek_fd
0x7f57676e0620: sd_varlink_process
0x7f57676e6bd0: sd_varlink_push_dup_fd
0x7f57676e6aa0: sd_varlink_push_fd
0x7f57676dc560: sd_varlink_ref
0x7f57676e3820: sd_varlink_reply
0x7f57676df960: sd_varlink_reply_and_upgrade
0x7f57676e3860: sd_varlink_replyb
0x7f57676dc980: sd_varlink_reset_fds
0x7f57676df750: sd_varlink_respond_and_upgrade
0x7f57676dfef0: sd_varlink_respond_and_upgradeb
0x7f57676df270: sd_varlink_send
0x7f57676dfa70: sd_varlink_sendb
0x7f57676e9d20: sd_varlink_server_add_connection
0x7f57676e9790: sd_varlink_server_add_connection_pair
0x7f57676e9f00: sd_varlink_server_add_connection_stdio
0x7f57676e7840: sd_varlink_server_add_interface
0x7f57676e7a30: sd_varlink_server_add_interface_many_internal
0x7f57676eb080: sd_varlink_server_attach_event
0x7f57676e7780: sd_varlink_server_bind_connect
0x7f57676e77e0: sd_varlink_server_bind_disconnect
0x7f57676e7540: sd_varlink_server_bind_method
0x7f57676e75e0: sd_varlink_server_bind_method_many_internal
0x7f57676e7b90: sd_varlink_server_connections_max
0x7f57676e7be0: sd_varlink_server_connections_per_uid_max
0x7f57676e7d00: sd_varlink_server_current_connections
0x7f57676e96f0: sd_varlink_server_detach_event
0x7f57676e7500: sd_varlink_server_get_event
0x7f57676e74c0: sd_varlink_server_get_userdata
0x7f57676eab10: sd_varlink_server_listen_address
0x7f57676eafa0: sd_varlink_server_listen_auto
0x7f57676ea710: sd_varlink_server_listen_fd
0x7f57676ea8e0: sd_varlink_server_listen_name
0x7f57676eb190: sd_varlink_server_loop_auto
0x7f57676e9560: sd_varlink_server_new
0x7f57676e70b0: sd_varlink_server_ref
0x7f57676e7c90: sd_varlink_server_set_connections_max
0x7f57676e7c20: sd_varlink_server_set_connections_per_uid_max
0x7f57676e7d20: sd_varlink_server_set_description
0x7f57676ea430: sd_varlink_server_set_exit_on_idle
0x7f57676e7120: sd_varlink_server_set_info
0x7f57676e7480: sd_varlink_server_set_userdata
0x7f57676e8e80: sd_varlink_server_shutdown
0x7f57676e93e0: sd_varlink_server_unref
0x7f57676e6e60: sd_varlink_set_allow_fd_passing_input
0x7f57676e6fd0: sd_varlink_set_allow_fd_passing_output
0x7f57676e69e0: sd_varlink_set_description
0x7f57676e7070: sd_varlink_set_input_sensitive
0x7f57676e6940: sd_varlink_set_relative_timeout
0x7f57676e64b0: sd_varlink_set_sentinel
0x7f57676e6430: sd_varlink_set_userdata
0x7f57676e6da0: sd_varlink_take_fd
0x7f57676dd460: sd_varlink_unref
0x7f57676dc660: sd_varlink_wait
0x7f5767668ac0: sd_watchdog_enabled

Found 887 symbols from symbol file.
Found 910 symbols from header files.
Found 887 symbols from source files.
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

<a id="on-621"></a>

## 621. test-libudev · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-libudev
```

<details>
<summary>Command output · exit 0 · excerpt</summary>

[Full output (.gz)](../output/x86_64-on-621.log.gz)

```text
/* test_device, device /sys//devices/virtual/mem/null */
*** device: 0x557df7b15710 ***
syspath:   '/sys/devices/virtual/mem/null'
sysname:   'null'
devpath:   '/devices/virtual/mem/null'
subsystem: 'mem'
devname:   '/dev/null'
devnum:    1:3
property:  'DEVMODE=0666'
property:  'DEVNAME=/dev/null'
property:  'DEVPATH=/devices/virtual/mem/null'
property:  'MAJOR=1'
property:  'MINOR=3'
property:  'SUBSYSTEM=mem'
found 6 properties
MAJOR: '1'
attr{dev}: '1:3'
/* test_device_devnum, device 1:3 */
*** device: 0x557df7b171b0 ***
syspath:   '/sys/devices/virtual/mem/null'
sysname:   'null'
devpath:   '/devices/virtual/mem/null'
subsystem: 'mem'
devname:   '/dev/null'
devnum:    1:3
property:  'DEVMODE=0666'
property:  'DEVNAME=/dev/null'
property:  'DEVPATH=/devices/virtual/mem/null'
property:  'MAJOR=1'
property:  'MINOR=3'
property:  'SUBSYSTEM=mem'
found 6 properties
MAJOR: '1'
attr{dev}: '1:3'
looking up device: 'block:sda'
udev_device_new_from_subsystem_sysname: No such device
looking up device: 'subsystem:pci'
*** device: 0x557df7b156e0 ***
syspath:   '/sys/bus/pci'
sysname:   'pci'
devpath:   '/bus/pci'
subsystem: 'subsystem'
property:  'DEVPATH=/bus/pci'
property:  'SUBSYSTEM=subsystem'
found 2 properties
looking up device: 'drivers:scsi:sd'
*** device: 0x557df7b16dc0 ***
syspath:   '/sys/bus/scsi/drivers/sd'
sysname:   'sd'
devpath:   '/bus/scsi/drivers/sd'
subsystem: 'drivers'
property:  'DEVPATH=/bus/scsi/drivers/sd'
property:  'SUBSYSTEM=drivers'
found 2 properties
looking up device: 'module:printk'
*** device: 0x557df7b171b0 ***
syspath:   '/sys/module/printk'
sysname:   'printk'
devpath:   '/module/printk'
subsystem: 'module'
property:  'DEVPATH=/module/printk'
property:  'SUBSYSTEM=module'
found 2 properties
/* test_device_parents, device /sys//devices/virtual/mem/null */
looking at parents
*** device: 0x557df7b171b0 ***
syspath:   '/sys/devices/virtual/mem/null'
sysname:   'null'
devpath:   '/devices/virtual/mem/null'
subsystem: 'mem'
devname:   '/dev/null'
devnum:    1:3
property:  'DEVMODE=0666'
property:  'DEVNAME=/dev/null'
property:  'DEVPATH=/devices/virtual/mem/null'
property:  'MAJOR=1'
property:  'MINOR=3'
property:  'SUBSYSTEM=mem'
found 6 properties
MAJOR: '1'
attr{dev}: '1:3'
looking at parents again
*** device: 0x557df7b171b0 ***
syspath:   '/sys/devices/virtual/mem/null'
sysname:   'null'
devpath:   '/devices/virtual/mem/null'
subsystem: 'mem'
devname:   '/dev/null'
devnum:    1:3
property:  'DEVMODE=0666'
property:  'DEVNAME=/dev/null'
property:  'DEVPATH=/devices/virtual/mem/null'
property:  'MAJOR=1'
property:  'MINOR=3'
property:  'SUBSYSTEM=mem'
found 6 properties
MAJOR: '1'
attr{dev}: '1:3'
/* test_enumerate */
enumerate '<all>'
device: '/sys/devices/LNXSYSTM:00' (acpi)
device: '/sys/devices/LNXSYSTM:00/LNXPWRBN:00' (acpi)
device: '/sys/devices/LNXSYSTM:00/LNXSYBUS:00' (acpi)
device: '/sys/devices/LNXSYSTM:00/LNXSYBUS:00/ACPI0003:00' (acpi)
device: '/sys/devices/LNXSYSTM:00/LNXSYBUS:00/INT0E0C:00' (acpi)
device: '/sys/devices/LNXSYSTM:00/LNXSYBUS:00/LNXCPU:00' (acpi)
device: '/sys/devices/LNXSYSTM:00/LNXSYBUS:00/LNXCPU:01' (acpi)
device: '/sys/devices/LNXSYSTM:00/LNXSYBUS:00/LNXCPU:02' (acpi)
device: '/sys/devices/LNXSYSTM:00/LNXSYBUS:00/LNXCPU:03' (acpi)
device: '/sys/devices/LNXSYSTM:00/LNXSYBUS:00/LNXCPU:04' (acpi)
device: '/sys/devices/LNXSYSTM:00/LNXSYBUS:00/LNXCPU:05' (acpi)

[... output omitted ...]

device: '/sys/module/serio_raw' (module)
device: '/sys/module/sg' (module)
device: '/sys/module/shpchp' (module)
device: '/sys/module/simpledrm' (module)
device: '/sys/module/sis_agp' (module)
device: '/sys/module/slab_common' (module)
device: '/sys/module/snd' (module)
device: '/sys/module/snd_ac97_codec' (module)
device: '/sys/module/snd_ens1371' (module)
device: '/sys/module/snd_hrtimer' (module)
device: '/sys/module/snd_pcm' (module)
device: '/sys/module/snd_rawmidi' (module)
device: '/sys/module/snd_seq' (module)
device: '/sys/module/snd_seq_device' (module)
device: '/sys/module/snd_seq_dummy' (module)
device: '/sys/module/snd_seq_midi' (module)
device: '/sys/module/snd_seq_midi_event' (module)
device: '/sys/module/snd_timer' (module)
device: '/sys/module/soundcore' (module)
device: '/sys/module/spi_amd' (module)
device: '/sys/module/spi_amd_pci' (module)
device: '/sys/module/spurious' (module)
device: '/sys/module/squashfs' (module)
device: '/sys/module/sr_mod' (module)
device: '/sys/module/srcutree' (module)
device: '/sys/module/stall' (module)
device: '/sys/module/stp' (module)
device: '/sys/module/sunrpc' (module)
device: '/sys/module/suspend' (module)
device: '/sys/module/sysrq' (module)
device: '/sys/module/tcp_cubic' (module)
device: '/sys/module/thermal' (module)
device: '/sys/module/tpm' (module)
device: '/sys/module/tpm_crb' (module)
device: '/sys/module/tpm_tis' (module)
device: '/sys/module/tpm_tis_core' (module)
device: '/sys/module/ttm' (module)
device: '/sys/module/tun' (module)
device: '/sys/module/udmabuf' (module)
device: '/sys/module/udp_tunnel' (module)
device: '/sys/module/uhci_hcd' (module)
device: '/sys/module/uinput' (module)
device: '/sys/module/usbcore' (module)
device: '/sys/module/usbhid' (module)
device: '/sys/module/usbserial' (module)
device: '/sys/module/uv_nmi' (module)
device: '/sys/module/uvc' (module)
device: '/sys/module/uvcvideo' (module)
device: '/sys/module/vesafb' (module)
device: '/sys/module/veth' (module)
device: '/sys/module/vfat' (module)
device: '/sys/module/via_agp' (module)
device: '/sys/module/videobuf2_common' (module)
device: '/sys/module/videobuf2_memops' (module)
device: '/sys/module/videobuf2_v4l2' (module)
device: '/sys/module/videobuf2_vmalloc' (module)
device: '/sys/module/videodev' (module)
device: '/sys/module/virtio_blk' (module)
device: '/sys/module/virtio_pci' (module)
device: '/sys/module/virtio_pci_legacy_dev' (module)
device: '/sys/module/virtio_pci_modern_dev' (module)
device: '/sys/module/vmgenid' (module)
device: '/sys/module/vmw_balloon' (module)
device: '/sys/module/vmw_vmci' (module)
device: '/sys/module/vmw_vsock_vmci_transport' (module)
device: '/sys/module/vmwgfx' (module)
device: '/sys/module/vmxnet3' (module)
device: '/sys/module/vsock' (module)
device: '/sys/module/vt' (module)
device: '/sys/module/watchdog' (module)
device: '/sys/module/workqueue' (module)
device: '/sys/module/xen' (module)
device: '/sys/module/xhci_hcd' (module)
device: '/sys/module/xhci_pci' (module)
device: '/sys/module/xhci_pci_renesas' (module)
device: '/sys/module/xz_dec' (module)
device: '/sys/module/zram' (module)
device: '/sys/module/zswap' (module)
found 472 devices
enumerate 'property IF_FS_*=filesystem'
found 0 devices
/* test_queue */
queue is empty
/* test_hwdb */
'ID_MODEL_FROM_DATABASE'='USB-Temp2 Thermometer'
'ID_VENDOR_FROM_DATABASE'='Cleware GmbH'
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

<a id="on-622"></a>

## 622. test-libudev-sym · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-libudev-sym
```

<details>
<summary>Command output · exit 0</summary>

```text
From symbol file:
0x7f9544deb9e0: udev_device_get_action
0x7f9544dec760: udev_device_get_current_tags_list_entry
0x7f9544deb430: udev_device_get_devlinks_list_entry
0x7f9544deb310: udev_device_get_devnode
0x7f9544de9fd0: udev_device_get_devnum
0x7f9544deafb0: udev_device_get_devpath
0x7f9544dea390: udev_device_get_devtype
0x7f9544dea0d0: udev_device_get_driver
0x7f9544dec410: udev_device_get_is_initialized
0x7f9544dea950: udev_device_get_parent
0x7f9544deaa80: udev_device_get_parent_with_subsystem_devtype
0x7f9544deb6c0: udev_device_get_properties_list_entry
0x7f9544dea560: udev_device_get_property_value
0x7f9544de9f50: udev_device_get_seqnum
0x7f9544dea460: udev_device_get_subsystem
0x7f9544dec120: udev_device_get_sysattr_list_entry
0x7f9544debb80: udev_device_get_sysattr_value
0x7f9544deb170: udev_device_get_sysname
0x7f9544deb240: udev_device_get_sysnum
0x7f9544deb0a0: udev_device_get_syspath
0x7f9544dec4d0: udev_device_get_tags_list_entry
0x7f9544deac50: udev_device_get_udev
0x7f9544deba70: udev_device_get_usec_since_initialized
0x7f9544deca40: udev_device_has_current_tag
0x7f9544dec9f0: udev_device_has_tag
0x7f9544dea820: udev_device_new_from_device_id
0x7f9544dea720: udev_device_new_from_devnum
0x7f9544df1870: udev_device_new_from_environment
0x7f9544dea8b0: udev_device_new_from_subsystem_sysname
0x7f9544dea680: udev_device_new_from_syspath
0x7f9544deaca0: udev_device_ref
0x7f9544debc30: udev_device_set_sysattr_value
0x7f9544dead10: udev_device_unref
0x7f9544deda70: udev_enumerate_add_match_is_initialized
0x7f9544ded900: udev_enumerate_add_match_parent
0x7f9544ded790: udev_enumerate_add_match_property
0x7f9544ded4b0: udev_enumerate_add_match_subsystem
0x7f9544ded610: udev_enumerate_add_match_sysattr
0x7f9544dedb00: udev_enumerate_add_match_sysname
0x7f9544ded850: udev_enumerate_add_match_tag
0x7f9544ded560: udev_enumerate_add_nomatch_subsystem
0x7f9544ded6d0: udev_enumerate_add_nomatch_sysattr
0x7f9544dedbb0: udev_enumerate_add_syspath
0x7f9544decdf0: udev_enumerate_get_list_entry
0x7f9544decda0: udev_enumerate_get_udev
0x7f9544decb40: udev_enumerate_new
0x7f9544decc30: udev_enumerate_ref
0x7f9544dedc90: udev_enumerate_scan_devices
0x7f9544dee030: udev_enumerate_scan_subsystems
0x7f9544decca0: udev_enumerate_unref
0x7f9544df0510: udev_get_log_priority
0x7f9544df03a0: udev_get_userdata
0x7f9544deead0: udev_hwdb_get_properties_list_entry
0x7f9544dee3d0: udev_hwdb_new
0x7f9544dee960: udev_hwdb_ref
0x7f9544dee9d0: udev_hwdb_unref
0x7f9544deedb0: udev_list_entry_get_by_name
0x7f9544deede0: udev_list_entry_get_name
0x7f9544deed80: udev_list_entry_get_next
0x7f9544deee00: udev_list_entry_get_value
0x7f9544def520: udev_monitor_enable_receiving
0x7f9544def750: udev_monitor_filter_add_match_subsystem_devtype
0x7f9544defa40: udev_monitor_filter_add_match_tag
0x7f9544defb20: udev_monitor_filter_remove
0x7f9544def4e0: udev_monitor_filter_update
0x7f9544def6d0: udev_monitor_get_fd
0x7f9544def690: udev_monitor_get_udev
0x7f9544deee20: udev_monitor_new_from_netlink
0x7f9544df3340: udev_monitor_receive_device
0x7f9544def5b0: udev_monitor_ref
0x7f9544def530: udev_monitor_set_receive_buffer_size
0x7f9544def620: udev_monitor_unref
0x7f9544df03f0: udev_new
0x7f9544df0030: udev_queue_flush
0x7f9544deff30: udev_queue_get_fd
0x7f9544defe10: udev_queue_get_kernel_seqnum
0x7f9544defe50: udev_queue_get_queue_is_empty
0x7f9544deff10: udev_queue_get_queued_list_entry
0x7f9544defed0: udev_queue_get_seqnum_is_finished
0x7f9544defe90: udev_queue_get_seqnum_sequence_is_finished
0x7f9544defdc0: udev_queue_get_udev
0x7f9544defe30: udev_queue_get_udev_is_active
0x7f9544defe20: udev_queue_get_udev_seqnum
0x7f9544defc90: udev_queue_new
0x7f9544defce0: udev_queue_ref
0x7f9544defd50: udev_queue_unref
0x7f9544df0430: udev_ref
0x7f9544df0500: udev_set_log_fn
0x7f9544df0520: udev_set_log_priority
0x7f9544df03e0: udev_set_userdata
0x7f9544df04a0: udev_unref
0x7f9544df0080: udev_util_encode_string

From header files:
0x7f9544deb9e0: udev_device_get_action
0x7f9544dec760: udev_device_get_current_tags_list_entry
0x7f9544deb430: udev_device_get_devlinks_list_entry
0x7f9544deb310: udev_device_get_devnode
0x7f9544de9fd0: udev_device_get_devnum
0x7f9544deafb0: udev_device_get_devpath
0x7f9544dea390: udev_device_get_devtype
0x7f9544dea0d0: udev_device_get_driver
0x7f9544dec410: udev_device_get_is_initialized
0x7f9544dea950: udev_device_get_parent
0x7f9544deaa80: udev_device_get_parent_with_subsystem_devtype
0x7f9544deb6c0: udev_device_get_properties_list_entry
0x7f9544dea560: udev_device_get_property_value
0x7f9544de9f50: udev_device_get_seqnum
0x7f9544dea460: udev_device_get_subsystem
0x7f9544dec120: udev_device_get_sysattr_list_entry
0x7f9544debb80: udev_device_get_sysattr_value
0x7f9544deb170: udev_device_get_sysname
0x7f9544deb240: udev_device_get_sysnum
0x7f9544deb0a0: udev_device_get_syspath
0x7f9544dec4d0: udev_device_get_tags_list_entry
0x7f9544deac50: udev_device_get_udev
0x7f9544deba70: udev_device_get_usec_since_initialized
0x7f9544deca40: udev_device_has_current_tag
0x7f9544dec9f0: udev_device_has_tag
0x7f9544dea820: udev_device_new_from_device_id
0x7f9544dea720: udev_device_new_from_devnum
0x7f9544df1870: udev_device_new_from_environment
0x7f9544dea8b0: udev_device_new_from_subsystem_sysname
0x7f9544dea680: udev_device_new_from_syspath
0x7f9544deaca0: udev_device_ref
0x7f9544debc30: udev_device_set_sysattr_value
0x7f9544dead10: udev_device_unref
0x7f9544deda70: udev_enumerate_add_match_is_initialized
0x7f9544ded900: udev_enumerate_add_match_parent
0x7f9544ded790: udev_enumerate_add_match_property
0x7f9544ded4b0: udev_enumerate_add_match_subsystem
0x7f9544ded610: udev_enumerate_add_match_sysattr
0x7f9544dedb00: udev_enumerate_add_match_sysname
0x7f9544ded850: udev_enumerate_add_match_tag
0x7f9544ded560: udev_enumerate_add_nomatch_subsystem
0x7f9544ded6d0: udev_enumerate_add_nomatch_sysattr
0x7f9544dedbb0: udev_enumerate_add_syspath
0x7f9544decdf0: udev_enumerate_get_list_entry
0x7f9544decda0: udev_enumerate_get_udev
0x7f9544decb40: udev_enumerate_new
0x7f9544decc30: udev_enumerate_ref
0x7f9544dedc90: udev_enumerate_scan_devices
0x7f9544dee030: udev_enumerate_scan_subsystems
0x7f9544decca0: udev_enumerate_unref
0x7f9544df0510: udev_get_log_priority
0x7f9544df03a0: udev_get_userdata
0x7f9544deead0: udev_hwdb_get_properties_list_entry
0x7f9544dee3d0: udev_hwdb_new
0x7f9544dee960: udev_hwdb_ref
0x7f9544dee9d0: udev_hwdb_unref
0x7f9544deedb0: udev_list_entry_get_by_name
0x7f9544deede0: udev_list_entry_get_name
0x7f9544deed80: udev_list_entry_get_next
0x7f9544deee00: udev_list_entry_get_value
0x7f9544def520: udev_monitor_enable_receiving
0x7f9544def750: udev_monitor_filter_add_match_subsystem_devtype
0x7f9544defa40: udev_monitor_filter_add_match_tag
0x7f9544defb20: udev_monitor_filter_remove
0x7f9544def4e0: udev_monitor_filter_update
0x7f9544def6d0: udev_monitor_get_fd
0x7f9544def690: udev_monitor_get_udev
0x7f9544deee20: udev_monitor_new_from_netlink
0x7f9544df3340: udev_monitor_receive_device
0x7f9544def5b0: udev_monitor_ref
0x7f9544def530: udev_monitor_set_receive_buffer_size
0x7f9544def620: udev_monitor_unref
0x7f9544df03f0: udev_new
0x7f9544df0030: udev_queue_flush
0x7f9544deff30: udev_queue_get_fd
0x7f9544defe10: udev_queue_get_kernel_seqnum
0x7f9544defe50: udev_queue_get_queue_is_empty
0x7f9544deff10: udev_queue_get_queued_list_entry
0x7f9544defed0: udev_queue_get_seqnum_is_finished
0x7f9544defe90: udev_queue_get_seqnum_sequence_is_finished
0x7f9544defdc0: udev_queue_get_udev
0x7f9544defe30: udev_queue_get_udev_is_active
0x7f9544defe20: udev_queue_get_udev_seqnum
0x7f9544defc90: udev_queue_new
0x7f9544defce0: udev_queue_ref
0x7f9544defd50: udev_queue_unref
0x7f9544df0430: udev_ref
0x7f9544df0500: udev_set_log_fn
0x7f9544df0520: udev_set_log_priority
0x7f9544df03e0: udev_set_userdata
0x7f9544df04a0: udev_unref
0x7f9544df0080: udev_util_encode_string

From source files:
0x7f9544deb9e0: udev_device_get_action
0x7f9544dec760: udev_device_get_current_tags_list_entry
0x7f9544deb430: udev_device_get_devlinks_list_entry
0x7f9544deb310: udev_device_get_devnode
0x7f9544de9fd0: udev_device_get_devnum
0x7f9544deafb0: udev_device_get_devpath
0x7f9544dea390: udev_device_get_devtype
0x7f9544dea0d0: udev_device_get_driver
0x7f9544dec410: udev_device_get_is_initialized
0x7f9544dea950: udev_device_get_parent
0x7f9544deaa80: udev_device_get_parent_with_subsystem_devtype
0x7f9544deb6c0: udev_device_get_properties_list_entry
0x7f9544dea560: udev_device_get_property_value
0x7f9544de9f50: udev_device_get_seqnum
0x7f9544dea460: udev_device_get_subsystem
0x7f9544dec120: udev_device_get_sysattr_list_entry
0x7f9544debb80: udev_device_get_sysattr_value
0x7f9544deb170: udev_device_get_sysname
0x7f9544deb240: udev_device_get_sysnum
0x7f9544deb0a0: udev_device_get_syspath
0x7f9544dec4d0: udev_device_get_tags_list_entry
0x7f9544deac50: udev_device_get_udev
0x7f9544deba70: udev_device_get_usec_since_initialized
0x7f9544deca40: udev_device_has_current_tag
0x7f9544dec9f0: udev_device_has_tag
0x7f9544dea820: udev_device_new_from_device_id
0x7f9544dea720: udev_device_new_from_devnum
0x7f9544df1870: udev_device_new_from_environment
0x7f9544dea8b0: udev_device_new_from_subsystem_sysname
0x7f9544dea680: udev_device_new_from_syspath
0x7f9544deaca0: udev_device_ref
0x7f9544debc30: udev_device_set_sysattr_value
0x7f9544dead10: udev_device_unref
0x7f9544deda70: udev_enumerate_add_match_is_initialized
0x7f9544ded900: udev_enumerate_add_match_parent
0x7f9544ded790: udev_enumerate_add_match_property
0x7f9544ded4b0: udev_enumerate_add_match_subsystem
0x7f9544ded610: udev_enumerate_add_match_sysattr
0x7f9544dedb00: udev_enumerate_add_match_sysname
0x7f9544ded850: udev_enumerate_add_match_tag
0x7f9544ded560: udev_enumerate_add_nomatch_subsystem
0x7f9544ded6d0: udev_enumerate_add_nomatch_sysattr
0x7f9544dedbb0: udev_enumerate_add_syspath
0x7f9544decdf0: udev_enumerate_get_list_entry
0x7f9544decda0: udev_enumerate_get_udev
0x7f9544decb40: udev_enumerate_new
0x7f9544decc30: udev_enumerate_ref
0x7f9544dedc90: udev_enumerate_scan_devices
0x7f9544dee030: udev_enumerate_scan_subsystems
0x7f9544decca0: udev_enumerate_unref
0x7f9544df0510: udev_get_log_priority
0x7f9544df03a0: udev_get_userdata
0x7f9544deead0: udev_hwdb_get_properties_list_entry
0x7f9544dee3d0: udev_hwdb_new
0x7f9544dee960: udev_hwdb_ref
0x7f9544dee9d0: udev_hwdb_unref
0x7f9544deedb0: udev_list_entry_get_by_name
0x7f9544deede0: udev_list_entry_get_name
0x7f9544deed80: udev_list_entry_get_next
0x7f9544deee00: udev_list_entry_get_value
0x7f9544def520: udev_monitor_enable_receiving
0x7f9544def750: udev_monitor_filter_add_match_subsystem_devtype
0x7f9544defa40: udev_monitor_filter_add_match_tag
0x7f9544defb20: udev_monitor_filter_remove
0x7f9544def4e0: udev_monitor_filter_update
0x7f9544def6d0: udev_monitor_get_fd
0x7f9544def690: udev_monitor_get_udev
0x7f9544deee20: udev_monitor_new_from_netlink
0x7f9544df3340: udev_monitor_receive_device
0x7f9544def5b0: udev_monitor_ref
0x7f9544def530: udev_monitor_set_receive_buffer_size
0x7f9544def620: udev_monitor_unref
0x7f9544df03f0: udev_new
0x7f9544df0030: udev_queue_flush
0x7f9544deff30: udev_queue_get_fd
0x7f9544defe10: udev_queue_get_kernel_seqnum
0x7f9544defe50: udev_queue_get_queue_is_empty
0x7f9544deff10: udev_queue_get_queued_list_entry
0x7f9544defed0: udev_queue_get_seqnum_is_finished
0x7f9544defe90: udev_queue_get_seqnum_sequence_is_finished
0x7f9544defdc0: udev_queue_get_udev
0x7f9544defe30: udev_queue_get_udev_is_active
0x7f9544defe20: udev_queue_get_udev_seqnum
0x7f9544defc90: udev_queue_new
0x7f9544defce0: udev_queue_ref
0x7f9544defd50: udev_queue_unref
0x7f9544df0430: udev_ref
0x7f9544df0500: udev_set_log_fn
0x7f9544df0520: udev_set_log_priority
0x7f9544df03e0: udev_set_userdata
0x7f9544df04a0: udev_unref
0x7f9544df0080: udev_util_encode_string

Found 92 symbols from symbol file.
Found 92 symbols from header files.
Found 92 symbols from source files.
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

<a id="on-623"></a>

## 623. test-limits-util · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-limits-util
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_system_tasks_max_scale */
/* test_system_tasks_max */
Max tasks: 4096
/* test_physical_memory_scale */
Memory original: 4294967296
Memory scaled by 50%: 2147483648
Memory divided by 2: 2147483648
Page size: 4096
/* test_physical_memory */
Memory: 4G (4294967296)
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

<a id="on-624"></a>

## 624. test-link · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-link
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_tables */
/* test_link_config_load_reload */
Parsed configuration file "/tmp/test-link-config.28mvoa"
Skipping file '/usr/lib/systemd/network/80-6rd-tunnel.network', suffix is not '.link'.
Skipping file '/usr/lib/systemd/network/80-auto-link-local.network.example', suffix is not '.link'.
Skipping file '/usr/lib/systemd/network/80-container-host0-tun.network', suffix is not '.link'.
Skipping file '/usr/lib/systemd/network/80-container-host0.network', suffix is not '.link'.
Skipping file '/usr/lib/systemd/network/80-container-vb.network', suffix is not '.link'.
Skipping file '/usr/lib/systemd/network/80-container-ve.network', suffix is not '.link'.
Skipping file '/usr/lib/systemd/network/80-container-vz.network', suffix is not '.link'.
Skipping file '/usr/lib/systemd/network/80-namespace-ns-tun.network', suffix is not '.link'.
Skipping file '/usr/lib/systemd/network/80-namespace-ns.network', suffix is not '.link'.
Skipping file '/usr/lib/systemd/network/80-vm-vt.network', suffix is not '.link'.
Skipping file '/usr/lib/systemd/network/80-wifi-adhoc.network', suffix is not '.link'.
Skipping file '/usr/lib/systemd/network/80-wifi-ap.network.example', suffix is not '.link'.
Skipping file '/usr/lib/systemd/network/80-wifi-station.network.example', suffix is not '.link'.
Skipping file '/usr/lib/systemd/network/89-ethernet.network.example', suffix is not '.link'.
Parsed configuration file "/usr/lib/systemd/network/99-default.link"
Parsed configuration file "/usr/lib/systemd/network/80-vm-vt.link"
Parsed configuration file "/usr/lib/systemd/network/80-namespace-ns.link"
Parsed configuration file "/usr/lib/systemd/network/80-namespace-ns-tun.link"
Parsed configuration file "/usr/lib/systemd/network/80-container-vz.link"
Parsed configuration file "/usr/lib/systemd/network/80-container-ve.link"
Parsed configuration file "/usr/lib/systemd/network/80-container-vb.link"
Parsed configuration file "/usr/lib/systemd/network/80-6rd-tunnel.link"
mac_address_policy: -22 → (null) → -22
mac_address_policy: -21 → (null) → -22
mac_address_policy: -20 → (null) → -22
mac_address_policy: -19 → (null) → -22
mac_address_policy: -18 → (null) → -22
mac_address_policy: -17 → (null) → -22
mac_address_policy: -16 → (null) → -22
mac_address_policy: -15 → (null) → -22
mac_address_policy: -14 → (null) → -22
mac_address_policy: -13 → (null) → -22
mac_address_policy: -12 → (null) → -22
mac_address_policy: -11 → (null) → -22
mac_address_policy: -10 → (null) → -22
mac_address_policy: -9 → (null) → -22
mac_address_policy: -8 → (null) → -22
mac_address_policy: -7 → (null) → -22
mac_address_policy: -6 → (null) → -22
mac_address_policy: -5 → (null) → -22
mac_address_policy: -4 → (null) → -22
mac_address_policy: -3 → (null) → -22
mac_address_policy: -2 → (null) → -22
mac_address_policy: -1 → (null) → -22
mac_address_policy: 0 → persistent → 0
mac_address_policy: 1 → random → 1
mac_address_policy: 2 → none → 2
mac_address_policy: 3 → (null) → -22
irq_affinity_policy: -22 → (null) → -22
irq_affinity_policy: -21 → (null) → -22
irq_affinity_policy: -20 → (null) → -22
irq_affinity_policy: -19 → (null) → -22
irq_affinity_policy: -18 → (null) → -22
irq_affinity_policy: -17 → (null) → -22
irq_affinity_policy: -16 → (null) → -22
irq_affinity_policy: -15 → (null) → -22
irq_affinity_policy: -14 → (null) → -22
irq_affinity_policy: -13 → (null) → -22
irq_affinity_policy: -12 → (null) → -22
irq_affinity_policy: -11 → (null) → -22
irq_affinity_policy: -10 → (null) → -22
irq_affinity_policy: -9 → (null) → -22
irq_affinity_policy: -8 → (null) → -22
irq_affinity_policy: -7 → (null) → -22
irq_affinity_policy: -6 → (null) → -22
irq_affinity_policy: -5 → (null) → -22
irq_affinity_policy: -4 → (null) → -22
irq_affinity_policy: -3 → (null) → -22
irq_affinity_policy: -2 → (null) → -22
irq_affinity_policy: -1 → (null) → -22
irq_affinity_policy: 0 → single → 0
irq_affinity_policy: 1 → spread → 1
irq_affinity_policy: 2 → (null) → -22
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

<a id="on-625"></a>

## 625. test-list · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-list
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

<a id="on-626"></a>

## 626. test-lldp-rx · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-lldp-rx
```

<details>
<summary>Command output · exit 0</summary>

```text
LLDP Rx: Started LLDP client
LLDP Rx: Invoking callback for 'added' event.
LLDP Rx: Successfully processed LLDP datagram.
LLDP Rx: Stopping LLDP client
LLDP Rx: Started LLDP client
LLDP Rx: One or more mandatory TLV missing in datagram. Ignoring.
LLDP Rx: Stopping LLDP client
LLDP Rx: Started LLDP client
LLDP Rx: Invoking callback for 'added' event.
LLDP Rx: Successfully processed LLDP datagram.
LLDP Rx: Stopping LLDP client
LLDP Rx: Started LLDP client
LLDP Rx: Invoking callback for 'added' event.
LLDP Rx: Successfully processed LLDP datagram.
LLDP Rx: Invoking callback for 'added' event.
LLDP Rx: Successfully processed LLDP datagram.
LLDP Rx: Invoking callback for 'added' event.
LLDP Rx: Successfully processed LLDP datagram.
LLDP Rx: Invoking callback for 'added' event.
LLDP Rx: Successfully processed LLDP datagram.
LLDP Rx: Invoking callback for 'added' event.
LLDP Rx: Successfully processed LLDP datagram.
LLDP Rx: Invoking callback for 'added' event.
LLDP Rx: Successfully processed LLDP datagram.
LLDP Rx: Stopping LLDP client
LLDP Rx: Started LLDP client
LLDP Rx: Invoking callback for 'added' event.
LLDP Rx: Successfully processed LLDP datagram.
LLDP Rx: Stopping LLDP client
LLDP Rx: Started LLDP client
LLDP Rx: Invoking callback for 'added' event.
LLDP Rx: Successfully processed LLDP datagram.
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

<a id="on-627"></a>

## 627. test-load-fragment · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-load-fragment
```

<details>
<summary>Command output · exit 0 · excerpt</summary>

[Full output (.gz)](../output/x86_64-on-627.log.gz)

```text
Failed to start transient scope unit: The permission of the setuid helper is not correct
Couldn't allocate a scope unit for this test, proceeding without.
/* test_config_parse_rlimit */
fake:1: Failed to parse LimitNOFILE=10:20:30, ignoring: Invalid argument
fake:1: Failed to parse LimitNOFILE=wat:wat, ignoring: Invalid argument
fake:1: Failed to parse LimitNOFILE=66:wat, ignoring: Invalid argument
fake:1: Soft resource limit chosen higher than hard limit, ignoring: 200:100
/* test_config_parse_capability_set */
/* systemd not booted, skipping test_install_printf */
/* test_config_parse_log_extra_fields */
/* test_config_parse_log_extra_fields – basic test */
/* test_config_parse_log_extra_fields – add some */
fake:1: Log field lacks '=' character, ignoring:   
/* test_config_parse_log_extra_fields – reset */
/* test_config_parse_log_extra_fields – bye */
/* test_config_parse_bind_paths */
/* test_config_parse_exec */
/* basic test */
expect: "/RValue" ["/RValue" "r1" "(null)"]
actual: "/RValue" ["/RValue" "r1" "(null)"]
/* test slashes */
expect: "/RValue/slashes" ["/RValue///slashes" "r1///" "(null)"]
actual: "/RValue/slashes" ["/RValue///slashes" "r1///" "(null)"]
/* trailing slash */
fake:4: Executable path specifies a directory: /RValue/
/* honour_argv0 */
expect: "/RValue/slashes2" ["///argv0" "r1" "(null)"]
actual: "/RValue/slashes2" ["///argv0" "r1" "(null)"]
/* honour_argv0, no args */
fake:3: Empty executable name or zeroeth argument: @/RValue
/* no command, whitespace only, reset */
/* ignore && honour_argv0 */
expect: "/RValue/slashes3" ["argv0a" "r1" "(null)"]
actual: "/RValue/slashes3" ["argv0a" "r1" "(null)"]
/* ignore && honour_argv0 */
expect: "/RValue/slashes4" ["argv0b" "r1" "(null)"]
actual: "/RValue/slashes4" ["argv0b" "r1" "(null)"]
/* ignore && ignore */
fake:4: Neither a valid executable name nor an absolute path, ignoring: -/RValue
/* ignore && ignore (2) */
fake:4: Neither a valid executable name nor an absolute path, ignoring: -/RValue
/* semicolon */
expect: "/RValue" ["argv0" "r1" "(null)"]
actual: "/RValue" ["argv0" "r1" "(null)"]
expect: "/goo/goo" ["/goo/goo" "boo" "(null)"]
actual: "/goo/goo" ["/goo/goo" "boo" "(null)"]
/* two semicolons in a row */
expect: "/RValue" ["argv0" "r1" "(null)"]
actual: "/RValue" ["argv0" "r1" "(null)"]
expect: "/goo/goo" ["/goo/goo" "boo" "(null)"]
actual: "/goo/goo" ["/goo/goo" "boo" "(null)"]
/* trailing semicolon */
expect: "/RValue" ["argv0" "r1" "(null)"]
actual: "/RValue" ["argv0" "r1" "(null)"]
/* trailing semicolon, no whitespace */
expect: "/RValue" ["argv0" "r1" "(null)"]
actual: "/RValue" ["argv0" "r1" "(null)"]
/* trailing semicolon in single quotes */
expect: "/RValue" ["argv0" "r1" ";"]
actual: "/RValue" ["argv0" "r1" ";"]
/* escaped semicolon */
expect: "/bin/find" ["/bin/find" ";" "(null)"]
actual: "/bin/find" ["/bin/find" ";" "(null)"]
/* escaped semicolon with following arg */
expect: "/sbin/find" ["/sbin/find" ";" "/x"]
actual: "/sbin/find" ["/sbin/find" ";" "/x"]
/* escaped semicolon as part of an expression */
fake:5: Ignoring unknown escape sequences: "\;x"
expect: "/sbin/find" ["/sbin/find" "\;x" "(null)"]
actual: "/sbin/find" ["/sbin/find" "\;x" "(null)"]
/* encoded semicolon */
expect: "/bin/find" ["/bin/find" ";" "(null)"]
actual: "/bin/find" ["/bin/find" ";" "(null)"]
/* quoted semicolon */
expect: "/bin/find" ["/bin/find" ";" "(null)"]

[... output omitted ...]


[Slice]
ConcurrencySoftMax=OTHER
ConcurrencyHardMax=OTHER
ActivatingConcurrencyMax=OTHER
Slice=SLICE
AllowedCPUs=OTHER
StartupAllowedCPUs=OTHER
AllowedMemoryNodes=OTHER
StartupAllowedMemoryNodes=OTHER
CPUSetPartition=OTHER
CPUWeight=CPUWEIGHT
StartupCPUWeight=CPUWEIGHT
CPUQuota=OTHER
CPUQuotaPeriodSec=OTHER
MemoryAccounting=BOOLEAN
MemoryMin=LIMIT
MemoryLow=LIMIT
StartupMemoryLow=LIMIT
MemoryHigh=LIMIT
StartupMemoryHigh=LIMIT
MemoryMax=LIMIT
StartupMemoryMax=LIMIT
MemorySwapMax=LIMIT
StartupMemorySwapMax=LIMIT
MemoryZSwapMax=LIMIT
StartupMemoryZSwapMax=LIMIT
MemoryZSwapWriteback=BOOLEAN
DeviceAllow=DEVICE
DevicePolicy=POLICY
IOAccounting=BOOLEAN
IOWeight=WEIGHT
StartupIOWeight=WEIGHT
IODeviceWeight=DEVICEWEIGHT
IOReadBandwidthMax=LIMIT
IOWriteBandwidthMax=LIMIT
IOReadIOPSMax=LIMIT
IOWriteIOPSMax=LIMIT
IODeviceLatencyTargetSec=DEVICELATENCY
TasksAccounting=BOOLEAN
TasksMax=OTHER
Delegate=OTHER
DelegateSubgroup=OTHER
DisableControllers=OTHER
IPAccounting=BOOLEAN
IPAddressAllow=OTHER
IPAddressDeny=OTHER
IPIngressFilterPath=OTHER
IPEgressFilterPath=OTHER
ManagedOOMSwap=OTHER
ManagedOOMMemoryPressure=OTHER
ManagedOOMMemoryPressureLimit=OTHER
ManagedOOMMemoryPressureDurationSec=OTHER
ManagedOOMPreference=OTHER
OOMRules=OTHER
BPFProgram=OTHER
SocketBindAllow=OTHER
SocketBindDeny=OTHER
RestrictNetworkInterfaces=OTHER
MemoryPressureThresholdSec=SECONDS
MemoryPressureWatch=OTHER
CPUPressureThresholdSec=SECONDS
CPUPressureWatch=OTHER
IOPressureThresholdSec=SECONDS
IOPressureWatch=OTHER
NFTSet=OTHER
CoredumpReceive=BOOLEAN
BindNetworkInterface=OTHER

[Scope]
Slice=SLICE
AllowedCPUs=OTHER
StartupAllowedCPUs=OTHER
AllowedMemoryNodes=OTHER
StartupAllowedMemoryNodes=OTHER
CPUSetPartition=OTHER
CPUWeight=CPUWEIGHT
StartupCPUWeight=CPUWEIGHT
CPUQuota=OTHER
CPUQuotaPeriodSec=OTHER
MemoryAccounting=BOOLEAN
MemoryMin=LIMIT
MemoryLow=LIMIT
StartupMemoryLow=LIMIT
MemoryHigh=LIMIT
StartupMemoryHigh=LIMIT
MemoryMax=LIMIT
StartupMemoryMax=LIMIT
MemorySwapMax=LIMIT
StartupMemorySwapMax=LIMIT
MemoryZSwapMax=LIMIT
StartupMemoryZSwapMax=LIMIT
MemoryZSwapWriteback=BOOLEAN
DeviceAllow=DEVICE
DevicePolicy=POLICY
IOAccounting=BOOLEAN
IOWeight=WEIGHT
StartupIOWeight=WEIGHT
IODeviceWeight=DEVICEWEIGHT
IOReadBandwidthMax=LIMIT
IOWriteBandwidthMax=LIMIT
IOReadIOPSMax=LIMIT
IOWriteIOPSMax=LIMIT
IODeviceLatencyTargetSec=DEVICELATENCY
TasksAccounting=BOOLEAN
TasksMax=OTHER
Delegate=OTHER
DelegateSubgroup=OTHER
DisableControllers=OTHER
IPAccounting=BOOLEAN
IPAddressAllow=OTHER
IPAddressDeny=OTHER
IPIngressFilterPath=OTHER
IPEgressFilterPath=OTHER
ManagedOOMSwap=OTHER
ManagedOOMMemoryPressure=OTHER
ManagedOOMMemoryPressureLimit=OTHER
ManagedOOMMemoryPressureDurationSec=OTHER
ManagedOOMPreference=OTHER
OOMRules=OTHER
BPFProgram=OTHER
SocketBindAllow=OTHER
SocketBindDeny=OTHER
RestrictNetworkInterfaces=OTHER
MemoryPressureThresholdSec=SECONDS
MemoryPressureWatch=OTHER
CPUPressureThresholdSec=SECONDS
CPUPressureWatch=OTHER
IOPressureThresholdSec=SECONDS
IOPressureWatch=OTHER
NFTSet=OTHER
CoredumpReceive=BOOLEAN
BindNetworkInterface=OTHER
SendSIGKILL=BOOLEAN
SendSIGHUP=BOOLEAN
KillMode=KILLMODE
KillSignal=SIGNAL
RestartKillSignal=SIGNAL
FinalKillSignal=SIGNAL
WatchdogSignal=SIGNAL
RuntimeMaxSec=SECONDS
RuntimeRandomizedExtraSec=SECONDS
TimeoutStopSec=SECONDS
OOMPolicy=OTHER

[Install]
Alias=OTHER
WantedBy=OTHER
RequiredBy=OTHER
UpheldBy=OTHER
Also=OTHER
DefaultInstance=OTHER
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

<a id="on-628"></a>

## 628. test-local-addresses · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-local-addresses
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_local_addresses_with_dummy */
test-local-addresses: missing required capabilities, skipping tests.
/* test_local_addresses */
/* Local Addresses(ifindex:0, AF_INET) */
AF_INET ifindex=2 scope=0 priority=0 weight=0 address=192.168.80.130
/* Local Addresses(ifindex:0, AF_INET6) */
AF_INET6 ifindex=2 scope=253 priority=0 weight=0 address=fe80::68a0:31ff:fe2b:e8ed
/* Local Addresses(ifindex:0, AF_UNSPEC) */
AF_INET ifindex=2 scope=0 priority=0 weight=0 address=192.168.80.130
AF_INET6 ifindex=2 scope=253 priority=0 weight=0 address=fe80::68a0:31ff:fe2b:e8ed
/* Local Addresses(ifindex:1, AF_INET) */
AF_INET ifindex=1 scope=254 priority=0 weight=0 address=127.0.0.1
/* Local Addresses(ifindex:1, AF_INET6) */
AF_INET6 ifindex=1 scope=254 priority=0 weight=0 address=::1
/* Local Addresses(ifindex:1, AF_UNSPEC) */
AF_INET ifindex=1 scope=254 priority=0 weight=0 address=127.0.0.1
AF_INET6 ifindex=1 scope=254 priority=0 weight=0 address=::1
/* Local Gateways */
AF_INET ifindex=2 scope=0 priority=100 weight=0 address=192.168.80.2
AF_INET6 ifindex=2 scope=0 priority=1024 weight=0 address=fe80::1
/* Local Outbounds */
AF_INET ifindex=2 scope=0 priority=0 weight=0 address=192.168.80.130
AF_INET6 ifindex=2 scope=0 priority=0 weight=0 address=fe80::68a0:31ff:fe2b:e8ed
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

<a id="on-629"></a>

## 629. test-locale-util · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-locale-util
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_dump_glyphs */
is_locale_utf8: yes
GLYPH_TREE_VERTICAL: │ 
GLYPH_TREE_BRANCH: ├─
GLYPH_TREE_RIGHT: └─
GLYPH_TREE_SPACE:   
GLYPH_TREE_TOP: ┌─
GLYPH_VERTICAL_DOTTED: ┆
GLYPH_HORIZONTAL_DOTTED: ┄
GLYPH_HORIZONTAL_FAT: ━
GLYPH_TRIANGULAR_BULLET: ‣
GLYPH_BLACK_CIRCLE: ●
GLYPH_WHITE_CIRCLE: ○
GLYPH_MULTIPLICATION_SIGN: ×
GLYPH_CIRCLE_ARROW: ↻
GLYPH_BULLET: •
GLYPH_MU: μ
GLYPH_CHECK_MARK: ✓
GLYPH_CROSS_MARK: ✗
GLYPH_LIGHT_SHADE: ░
GLYPH_DARK_SHADE: ▒
GLYPH_FULL_BLOCK: █
GLYPH_SIGMA: Σ
GLYPH_ARROW_UP: ↑
GLYPH_ARROW_DOWN: ↓
GLYPH_ARROW_LEFT: ←
GLYPH_ARROW_RIGHT: →
GLYPH_ELLIPSIS: …
GLYPH_EXTERNAL_LINK: [🡕]
GLYPH_ECSTATIC_SMILEY: :-]
GLYPH_HAPPY_SMILEY: :-}
GLYPH_SLIGHTLY_HAPPY_SMILEY: :-)
GLYPH_NEUTRAL_SMILEY: :-|
GLYPH_SLIGHTLY_UNHAPPY_SMILEY: :-(
GLYPH_UNHAPPY_SMILEY: :-{
GLYPH_DEPRESSED_SMILEY: :-[
GLYPH_LOCK_AND_KEY: o-,
GLYPH_TOUCH: O=
GLYPH_RECYCLING: ~
GLYPH_DOWNLOAD: \
GLYPH_SPARKLES: *
GLYPH_LOW_BATTERY: !
GLYPH_WARNING_SIGN: !
GLYPH_COMPUTER_DISK: o
GLYPH_WORLD: W
GLYPH_RED_CIRCLE: o
GLYPH_YELLOW_CIRCLE: o
GLYPH_BLUE_CIRCLE: o
GLYPH_GREEN_CIRCLE: o
GLYPH_SUPERHERO: S
GLYPH_IDCARD: @
GLYPH_HOME: ^
GLYPH_ROCKET: ^
GLYPH_BROOM: /
GLYPH_KEYBOARD: K
GLYPH_CLOCK: O
GLYPH_LABEL: L
GLYPH_SHELL: $
/* test_keymaps */
/* test_locale_is_installed */
/* test_locale_is_valid */
/* test_get_locales */
3l
ANSI-dvorak
adnw
amiga-de
amiga-us
apple-a1048-sv
apple-a1243-sv
apple-a1243-sv-fn-reverse
apple-internal-0x0253-sv
apple-internal-0x0253-sv-fn-reverse
applkey
atari-de
atari-se
atari-uk-falcon
atari-us
azerty
backspace
bashkir
be-latin1
bg-cp1251
bg-cp855
bg_bds-cp1251
bg_bds-utf8
bg_pho-cp1251
bg_pho-utf8
bone
br-abnt
br-abnt2
br-latin1-abnt2
br-latin1-us
by
by-cp1251
bywin-cp1251
ca
carpalx
carpalx-full
cf
croat
ctrl
cz
cz-cp1250
cz-lat2
cz-lat2-prog
cz-us-qwertz
de
de-latin1
de-latin1-nodeadkeys
de-mobii
de_CH-latin1
de_alt_UTF-8
defkeymap
defkeymap_V1.0
dk
dk-latin1
dvorak
dvorak-ca-fr
dvorak-de
dvorak-es
dvorak-fr
dvorak-l
dvorak-la
dvorak-no
dvorak-programmer
dvorak-r
dvorak-ru
dvorak-sv-a1
dvorak-sv-a5
dvorak-uk
dvorak-ukp
emacs
emacs2
en
en-latin9
es
es-cp850
et
et-nodeadkeys
euro
euro1
euro2
fa
fi
fr
fr-afnor
fr-bepo
fr-bepo-latin9
fr-latin1
fr-latin9
fr-pc
fr_CH
fr_CH-latin1
ge
gr
gr-pc
hcesar
hu
hu101
ie
il
il-heb
il-phonetic
is-latin1
is-latin1-us
it
it-ibm
it2
jp106
kazakh
keypad
koy
ky_alt_sh-UTF-8
kyrgyz
la-latin1
lt
lt.baltic
lt.l4
lv
lv-tilde
mac-be
mac-de-latin1
mac-de-latin1-nodeadkeys
mac-de_CH
mac-dk-latin1
mac-dvorak
mac-es
mac-euro
mac-euro2
mac-fi-latin1
mac-fr
mac-fr-legacy
mac-fr_CH-latin1
mac-it
mac-no-latin1
mac-pl
mac-pt-latin1
mac-se
mac-template
mac-uk
mac-us
mk
mk-cp1251
mk-utf
mk0
mod-dh-ansi-us
mod-dh-ansi-us-awing
mod-dh-ansi-us-fatz
mod-dh-ansi-us-fatz-wide
mod-dh-ansi-us-wide
mod-dh-iso-uk
mod-dh-iso-uk-wide
mod-dh-iso-us
mod-dh-iso-us-wide
mod-dh-matrix-us
neo
neoqwertz
nl
nl2
no
no-latin1
pc110
pl
pl1
pl2
pl3
pl4
pt
pt-latin1
pt-latin9
ro
ro_std
ro_win
ru
ru-cp1251
ru-ms
ru-yawerty
ru1
ru2
ru3
ru4
ru_win
ruwin_alt-CP1251
ruwin_alt-KOI8-R
ruwin_alt-UTF-8
ruwin_alt_sh-UTF-8
ruwin_cplk-CP1251
ruwin_cplk-KOI8-R
ruwin_cplk-UTF-8
ruwin_ct_sh-CP1251
ruwin_ct_sh-KOI8-R
ruwin_ct_sh-UTF-8
ruwin_ctrl-CP1251
ruwin_ctrl-KOI8-R
ruwin_ctrl-UTF-8
se-fi-ir209
se-fi-lat6
se-ir209
se-lat6
sg
sg-latin1
sg-latin1-lk450
sg-mac
sk-prog-qwerty
sk-prog-qwertz
sk-qwerty
sk-qwertz
slovene
sr-cy
sr-latin
sun-pl
sun-pl-altgraph
sundvorak
sunkeymap
sunt4-es
sunt4-fi-latin1
sunt4-no-latin1
sunt5-cz-us
sunt5-de-latin1
sunt5-es
sunt5-fi-latin1
sunt5-fr-latin1
sunt5-ru
sunt5-uk
sunt5-us-cz
sunt6-uk
sv-latin1
tj_alt-UTF8
tr_f-latin5
tr_q-latin5
tralt
trf
trq
ttwin_alt-UTF-8
ttwin_cplk-UTF-8
ttwin_ct_sh-UTF-8
ttwin_ctrl-UTF-8
ua
ua-cp1251
ua-utf
ua-utf-ws
ua-ws
uk
unicode
us
us-acentos
us1
wangbe
wangbe2
windowkeys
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

<a id="on-630"></a>

## 630. test-localed-util · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-localed-util
```

<details>
<summary>Command output · exit 0</summary>

```text
Reading /usr/lib/systemd/tests/unit-tests/systemd-runtest.env failed, ignoring: No such file or directory
/* test_x11_context_normalize */
/* test_x11_convert_to_vconsole */
/* test empty layout (:) */
/* test leading-comma layout */
/* test without variant, new mapping (es:) */
Found legacy keymap es with score 12
/* test with unknown variant, new mapping (es:foobar) */
Found legacy keymap es with score 11
Found legacy keymap es-dvorak with score 11
/* test with known variant, new mapping (es:dvorak) */
Found legacy keymap es with score 11
Found legacy keymap es-dvorak with score 12
/* test without variant, desired match second (bg,us:) */
Found legacy keymap bg_pho-utf8 with score 11
Found legacy keymap bg_bds-utf8 with score 12
/* test with variant as ',', desired match second (bg,us:) */
Found legacy keymap bg_pho-utf8 with score 11
Found legacy keymap bg_bds-utf8 with score 12
/* test with old mapping (fr:latin9) */
Found legacy keymap fr with score 11
Found legacy keymap fr-latin1 with score 11
Found legacy keymap fr-pc with score 11
Found legacy keymap fr-latin9 with score 12
/* test with a compound mapping (us,ru:) */
Found legacy keymap us with score 7
Found legacy keymap ru with score 11
/* test with a compound mapping (ru,us:) */
Found legacy keymap ru with score 12
/* test with a simple new mapping (ru:) */
Found legacy keymap ru with score 3
/* test_vconsole_convert_to_x11 */
/* test empty keymap */
/* test leading-dash keymap */
/* test without variant, new mapping (es:) */
/* test with known variant, new mapping (es:dvorak) */
/* test with old mapping (fr:latin9) */
/* test with a compound mapping (ru,us) */
/* test with a simple mapping (us) */
/* test with a converted keymap (gh:) */
test-localed-util: keymaps are not installed, skipping tests.
/* test_find_legacy_keymap */
Found legacy keymap pl2 with score 12
Found legacy keymap pl2 with score 7
/* test_find_converted_keymap */
test-localed-util: keymaps are not installed, skipping tests.
/* test_find_language_fallback */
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

<a id="on-631"></a>

## 631. test-lock-util · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-lock-util
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_lock_generic_with_timeout */
/* test_make_lock_file */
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

<a id="on-632"></a>

## 632. test-log · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-log
```

<details>
<summary>Command output · exit 0 · excerpt</summary>

[Full output (.gz)](../output/x86_64-on-632.log.gz)

```text
/* test_log_target */
Waldo PID=1280 (no errno)
Waldo PID=1280 (no errno)
Waldo PID=1280: Invalid or incomplete multibyte or wide character (normal)
Waldo PID=1280: Invalid or incomplete multibyte or wide character (synthetic)
Foobar PID=1280

[... output omitted ...]

filename:10: EINVAL: hogehoge: Invalid argument
filename:10: ENOENT: hogehoge: No such file or directory
filename:10: ENOTTY: hogehoge: Inappropriate ioctl for device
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

<a id="on-633"></a>

## 633. test-logarithm · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-logarithm
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_popcount */
/* test_log2i */
/* test_log2u */
/* test_log2u64 */
/* test_NONCONST_LOG2ULL */
/* test_CONST_LOG2ULL */
/* test_LOG2ULL */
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

<a id="on-634"></a>

## 634. test-login · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-login
```

<details>
<summary>Command output · exit 0</summary>

```text
/* Information printed is from the live system */
/* test_monitor */
/* test_login */
sd_pid_get_unit(0, …) → ENODATA / "(null)"
sd_pid_get_user_unit(0, …) → ENODATA / "(null)"
sd_pid_get_slice(0, …) → OK / "-.slice"
sd_pid_get_owner_uid(0, …) → ENODATA / 4294967295
sd_pid_get_session(0, …) → ENODATA / "(null)"
sd_pid_get_cgroup(0, …) → OK / "/"
sd_pidfd_get_unit(pidfd, …) → ENODATA / "(null)"
sd_pidfd_get_user_unit(pidfd, …) → ENODATA / "(null)"
sd_pidfd_get_slice(pidfd, …) → OK / "-.slice"
sd_pidfd_get_owner_uid(pidfd, …) → ENODATA / 4294967295
sd_pidfd_get_session(pidfd, …) → ENODATA / "(null)"
sd_pidfd_get_cgroup(pidfd, …) → OK / "/"
sd_uid_get_display(4294967295, …) → EINVAL / "(null)"
sd_uid_get_sessions(4294967295, …) → EINVAL ""
sd_uid_get_seats(4294967295, …) → EINVAL ""
sd_get_seats(…) → [0] ""
sd_seat_get_active(NULL, …) (active session on current seat) → ENODATA / "(null)"
sd_get_sessions(…) → [0] ""
sd_get_uids(…) → [0] {}
sd_get_machines(…) → [0] ""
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

<a id="on-635"></a>

## 635. test-login-shared · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-login-shared
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_session_id_valid */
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
