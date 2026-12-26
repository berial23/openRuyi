# test-batch-alloc · 1–62

[Back to the test item](../riscv64-commands-and-output.md#rocm-on-9)

One invocation produced these results. Its exit status was <code>0</code>.

```sh
/usr/bin/test-batch-alloc
```

62 passed.

| Case | Result |
|---|---|
| <code>rejects_n_seq_max_too_large (1 assertion(s))</code> | PASS |
| <code>rejects_invalid_token (3 assertion(s))</code> | PASS |
| <code>rejects_invalid_seq_id (4 assertion(s))</code> | PASS |
| <code>copies_pos_seq_output (26 assertion(s))</code> | PASS |
| <code>output_all (2 assertion(s))</code> | PASS |
| <code>explicit_logits (9 assertion(s))</code> | PASS |
| <code>pos_after_memory (3 assertion(s))</code> | PASS |
| <code>pos_continuity_with_memory (3 assertion(s))</code> | PASS |
| <code>rejects_non_continuous_positions (1 assertion(s))</code> | PASS |
| <code>rejects_decreasing_positions (1 assertion(s))</code> | PASS |
| <code>allows_equal_positions_in_seq (1 assertion(s))</code> | PASS |
| <code>rejects_coupled_diverged_seqs (2 assertion(s))</code> | PASS |
| <code>init (56 assertion(s))</code> | PASS |
| <code>token_and_embd_together (10 assertion(s))</code> | PASS |
| <code>rejects_mixed_content_types (1 assertion(s))</code> | PASS |
| <code>rejects_neither_token_nor_embd (1 assertion(s))</code> | PASS |
| <code>rejects_embd_size_mismatch (5 assertion(s))</code> | PASS |
| <code>rejects_double_embd (1 assertion(s))</code> | PASS |
| <code>encoder_width (5 assertion(s))</code> | PASS |
| <code>rejects_mixing_widths (1 assertion(s))</code> | PASS |
| <code>content_types (24 assertion(s))</code> | PASS |
| <code>rejected_unless_allowed (2 assertion(s))</code> | PASS |
| <code>layout_and_split (31 assertion(s))</code> | PASS |
| <code>rejects_entry_with_both (2 assertion(s))</code> | PASS |
| <code>mrope_pos_expanded (9 assertion(s))</code> | PASS |
| <code>mrope_rule_follows_first_entry (2 assertion(s))</code> | PASS |
| <code>mixed (46 assertion(s))</code> | PASS |
| <code>token_batch_explicit_fields (27 assertion(s))</code> | PASS |
| <code>defaults_for_null_fields (14 assertion(s))</code> | PASS |
| <code>auto_pos_starts_at_zero_without_memory (2 assertion(s))</code> | PASS |
| <code>auto_pos_is_tracked_per_seq (4 assertion(s))</code> | PASS |
| <code>embd_batch_with_mrope_positions (27 assertion(s))</code> | PASS |
| <code>token_and_embd_both_set (9 assertion(s))</code> | PASS |
| <code>embd_row_width_override (6 assertion(s))</code> | PASS |
| <code>compat (89 assertion(s))</code> | PASS |
| <code>split_simple_chunks (26 assertion(s))</code> | PASS |
| <code>split_reset_allows_resplit (4 assertion(s))</code> | PASS |
| <code>split_equal_unequal_lengths (20 assertion(s))</code> | PASS |
| <code>split_equal_coupled (8 assertion(s))</code> | PASS |
| <code>split_seq_per_sequence (15 assertion(s))</code> | PASS |
| <code>ubatch_reserve (9 assertion(s))</code> | PASS |
| <code>split (82 assertion(s))</code> | PASS |
| <code>spans_types_and_ranges (26 assertion(s))</code> | PASS |
| <code>no_span (4 assertion(s))</code> | PASS |
| <code>rejects_span_in_two_runs (1 assertion(s))</code> | PASS |
| <code>rejects_span_over_two_sequences (1 assertion(s))</code> | PASS |
| <code>rejects_invalid_args (5 assertion(s))</code> | PASS |
| <code>spans (37 assertion(s))</code> | PASS |
| <code>noop_when_seqs_complete (5 assertion(s))</code> | PASS |
| <code>defers_seq_with_short_remainder (13 assertion(s))</code> | PASS |
| <code>completes_first_seq_when_all_violate (12 assertion(s))</code> | PASS |
| <code>truncates_to_preserve_tail (10 assertion(s))</code> | PASS |
| <code>keeps_full_ubatch_with_sufficient_remainder (6 assertion(s))</code> | PASS |
| <code>multi_seq_prefix_kept (8 assertion(s))</code> | PASS |
| <code>keep_tail (54 assertion(s))</code> | PASS |
| <code>pos_layout_and_split (12 assertion(s))</code> | PASS |
| <code>pos_jump_allowed (3 assertion(s))</code> | PASS |
| <code>mrope (15 assertion(s))</code> | PASS |
| <code>mtp_keeps_n_embd_inp_and_takes_state_at_n_embd_out (4 assertion(s))</code> | PASS |
| <code>mtp_state_falls_back_to_n_embd_when_no_override (2 assertion(s))</code> | PASS |
| <code>dflash_uses_n_embd_inp_enc (3 assertion(s))</code> | PASS |
| <code>mtp_embd_width (9 assertion(s))</code> | PASS |
