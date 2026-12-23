# SPTM High-Level Diff: 27.2 beta 3 (24B5099f) → 27.2 beta 4 (24B5110a)

| Property | Old | New |
| :--- | :--- | :--- |
| **Binary Name** | `sptm.t8140.release` | `sptm.t8140.release` |
| **UUID** | `33B5BFFD-A643-320A-B131-D1B5DF31DEAF` | `B510FBA0-2462-3A2E-9D44-D90AB1F8C849` |
| **File Size** | `1,212,448` B | `1,212,448` B |
| **Semantic Strings** | `2552` | `2552` (+1 / -1) |

## Segment & Section Deltas

| Section | Old Size | New Size | Delta |
| :--- | ---: | ---: | ---: |
| `__TEXT.__cstring` | `0x15b39` (88889) | `0x15b39` (88889) | `0` |
| `__TEXT.__const` | `0xa74` (2676) | `0xa74` (2676) | `0` |
| `__TEXT.__binname` | `0x40` (64) | `0x40` (64) | `0` |
| `__TEXT.__chain_starts` | `0x14` (20) | `0x14` (20) | `0` |
| `__DATA_CONST.__const` | `0x7c00` (31744) | `0x7c00` (31744) | `0` |
| `__LATE_CONST.__late_const` | `0x70870` (460912) | `0x70870` (460912) | `0` |
| `__TEXT_EXEC.__text` | `0x60778` (395128) | `0x60a0c` (395788) | `+660` |
| `__TEXT_EXEC.__exc` | `0x2000` (8192) | `0x2000` (8192) | `0` |
| `__LAST.__pinst` | `0xc` (12) | `0xc` (12) | `0` |
| `__DATA.__data` | `0xf` (15) | `0xf` (15) | `0` |
| `__DATA.__auth_ptr` | `0x18` (24) | `0x18` (24) | `0` |
| `__DATA.__bss` | `0x60a8` (24744) | `0x60a8` (24744) | `0` |
| `__DATA.__common` | `0x8a88` (35464) | `0x8a88` (35464) | `0` |
| `__BOOTDATA.__data` | `0x18000` (98304) | `0x18000` (98304) | `0` |

## Categorized String & Security-Boundary Deltas

#### Other (+1 / -1)

```diff
+ SPTM-820.40.24|2026-10-03:20:11:40.632663|
- SPTM-820.40.23|2026-09-27:19:59:11.633384|
```

### __TEXT_EXEC.__text Function Diff

- **Functions**: `589` → `589` (`identical=529`, `changed=60`, `added=0`, `removed=0`)

#### Changed Functions

| Old VA | New VA | Instrs (Old → New) | Changed Ops | Referenced Strings |
| :--- | :--- | :---: | ---: | :--- |
| `0xfffffff0270b9ab0` | `0xfffffff0270b9ab0` | `255 → 418` | `166` | `cpu_page_tsd`, `%s: Type (%s) class of FTE (%p) does not match the type class of…`, `rc32_dec`, `%s: refcnt underflow: rc %p old_value %lld value %lld`, +6 more |
| `0xfffffff0270e7e7c` | `0xfffffff0270e8110` | `1773 → 1773` | `14` | `/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E74787…`, `Could not find device tree in handoff region`, `!(io_range->flags & HIB_PHYS_RANGE_FLAG_PROHIBITED)`, `chosen/memory-map`, +54 more |
| `0xfffffff0270ce278` | `0xfffffff0270ce50c` | `941 → 941` | `9` | `/chosen`, `debug-enabled`, `dart-clock-protection`, `dart-ps-wr-dis-entries`, +19 more |
| `0xfffffff0270cf12c` | `0xfffffff0270cf3c0` | `3376 → 3376` | `9` | `dart-id`, `name`, `dart-sep`, `txm-secure-channel-base`, +167 more |
| `0xfffffff0270eac00` | `0xfffffff0270eae94` | `2283 → 2283` | `9` | `key-sptm-ctrr`, `key-xnu-ctrr`, `key-exclave-original`, `key-exclave`, +37 more |
| `0xfffffff0270bf154` | `0xfffffff0270bf3e0` | `133 → 135` | `6` | `nvme_instance->allowed_functions`, `call`, `nvme.c`, `validate_nvme_call_allowed`, +3 more |
| `0xfffffff0270dbcbc` | `0xfffffff0270dbf50` | `3481 → 3481` | `6` | `/`, `/defaults`, `pmap-io-ranges`, `dynamic iboot`, +97 more |
| `0xfffffff0270c91a0` | `0xfffffff0270c9434` | `97 → 97` | `4` | `t8110dart_set_ps_wr_dis`, `/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E74787…`, `%s: dart %s:%s:%d: Failed to set WR_DIS bit`, `dart_ps_wr_dis_map`, +6 more |
| `0xfffffff0270b84d0` | `0xfffffff0270b84d0` | `67 → 67` | `3` | `chosen/hibernation`, `/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E74787…`, `chosen/hibernation node not found in DT for key`, `key has unexpected size`, +2 more |
| `0xfffffff0270be9f4` | `0xfffffff0270bec80` | `472 → 472` | `3` | `addr`, `nvme_validation.h`, `validate_nvme_page`, `%s(%s:%d) - %s(%#llx)\n`, +29 more |
| `0xfffffff0270c7710` | `0xfffffff0270c79a4` | `1636 → 1636` | `3` | `state->power_state`, `dart_id`, `t8110dart.c`, `sptm_t8110dart_powerup`, +63 more |
| `0xfffffff0270c961c` | `0xfffffff0270c98b0` | `730 → 730` | `3` | `t8110dart_read_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `down`, `sptm_t8110dart_disable_clock_protection`, +34 more |
| `0xfffffff0270e7920` | `0xfffffff0270e7bb4` | `23 → 23` | `3` | — |
| `0xfffffff0270b918c` | `0xfffffff0270b918c` | `378 → 378` | `2` | `/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E74787…`, `key is all-zero`, `key not found in DT`, `/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5ED78…` |
| `0xfffffff0270bccfc` | `0xfffffff0270bcf88` | `261 → 261` | `2` | `nvme_instance->allowed_functions`, `call`, `nvme.c`, `validate_nvme_call_allowed`, +20 more |
| `0xfffffff0270be1d8` | `0xfffffff0270be464` | `519 → 519` | `2` | `nvme_instance->allowed_functions`, `call`, `nvme.c`, `validate_nvme_call_allowed`, +19 more |
| `0xfffffff0270d25ec` | `0xfffffff0270d2880` | `41 → 41` | `2` | `state`, `dart_assert_prop_size`, `/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E74787…`, `%s: dart %s:%s:%d: %s == NULL`, +3 more |
| `0xfffffff0270b5f6c` | `0xfffffff0270b5f6c` | `84 → 84` | `1` | `SPTM-820.40.24\|2026-10-03:20:11:40.632663\|`, `SPTM-820.40.23\|2026-09-27:19:59:11.633384\|` |
| `0xfffffff0270bd110` | `0xfffffff0270bd39c` | `280 → 280` | `1` | `addr`, `nvme_validation.h`, `validate_nvme_page`, `%s(%s:%d) - %s(%#llx)\n`, +25 more |
| `0xfffffff0270bd570` | `0xfffffff0270bd7fc` | `128 → 128` | `1` | `nvme_instance->allowed_functions`, `call`, `nvme.c`, `validate_nvme_call_allowed`, +9 more |
| `0xfffffff0270bd990` | `0xfffffff0270bdc1c` | `123 → 123` | `1` | `nvme_instance->allowed_functions`, `call`, `nvme.c`, `validate_nvme_call_allowed`, +9 more |
| `0xfffffff0270bdb7c` | `0xfffffff0270bde08` | `138 → 138` | `1` | `nvme_instance->allowed_functions`, `call`, `nvme.c`, `validate_nvme_call_allowed`, +14 more |
| `0xfffffff0270bdda4` | `0xfffffff0270be030` | `197 → 197` | `1` | `pio_write_verify_llc_err_inf_nrec`, `%s: Nonrecoverable PIO error detected: vaddr: %p, value: 0x%016l…`, `nvme_instance->allowed_functions`, `call`, +14 more |
| `0xfffffff0270c34cc` | `0xfffffff0270c3760` | `59 → 59` | `1` | `state`, `t8110dart_write_dart_reg`, `/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E74787…`, `%s: dart %s:%s:%d: %s == NULL`, +4 more |
| `0xfffffff0270c3f74` | `0xfffffff0270c4208` | `147 → 147` | `1` | `t8110dart_read_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `state`, `t8110dart_poll`, +6 more |
| `0xfffffff0270c5b80` | `0xfffffff0270c5e14` | `17 → 17` | `1` | `state`, `t8110dart_sid_is_valid`, `/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E74787…`, `%s: dart %s:%s:%d: %s == NULL`, +1 more |
| `0xfffffff0270c5bf4` | `0xfffffff0270c5e88` | `17 → 17` | `1` | `state`, `t8110dart_sid_is_valid_apf_remap`, `/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E74787…`, `%s: dart %s:%s:%d: %s == NULL`, +1 more |
| `0xfffffff0270c74e0` | `0xfffffff0270c7774` | `71 → 71` | `1` | `state`, `t8110dart_verify_bypass`, `/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E74787…`, `%s: dart %s:%s:%d: %s == NULL`, +4 more |
| `0xfffffff0270c75fc` | `0xfffffff0270c7890` | `69 → 69` | `1` | `state`, `t8110dart_read_dapf_reg`, `/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E74787…`, `%s: dart %s:%s:%d: %s == NULL`, +5 more |
| `0xfffffff0270c90a0` | `0xfffffff0270c9334` | `64 → 64` | `1` | `state`, `t8110dart_write_piogw_reg`, `%s: dart %p (%s:%u): Invalid PIOGW instance %u`, `state->piogws[instance].register_base`, +5 more |
| `0xfffffff0270c9324` | `0xfffffff0270c95b8` | `64 → 64` | `1` | `state`, `t8110dart_write_gapf_reg`, `%s: dart %p (%s:%u): Invalid GAPF instance %u`, `state->gapfs[instance].register_base`, +5 more |
| `0xfffffff0270c9424` | `0xfffffff0270c96b8` | `72 → 72` | `1` | `state`, `t8110dart_write_dapf_reg`, `/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E74787…`, `%s: dart %s:%s:%d: %s == NULL`, +5 more |
| `0xfffffff0270c9544` | `0xfffffff0270c97d8` | `54 → 54` | `1` | `state`, `t8110dart_read_dart_reg`, `/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E74787…`, `%s: dart %s:%s:%d: %s == NULL`, +4 more |
| `0xfffffff0270ca9f4` | `0xfffffff0270cac88` | `243 → 243` | `1` | `level`, `tte->raw`, `t8110dart.c`, `t8110dart_walk_tables`, +7 more |
| `0xfffffff0270cadc0` | `0xfffffff0270cb054` | `249 → 249` | `1` | `t8110dart_invalidate_tlb_by_dva`, `state`, `t8110dart_invalidate_tlb`, `/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E74787…`, +13 more |
| `0xfffffff0270ccbd0` | `0xfffffff0270cce64` | `265 → 265` | `1` | `t8110dart_verify_sid_config`, `%s: dart %p (%s:%u): DART instance %u: SID_CONFIG[%u] 0x%08x doe…`, `t8110dart_write_dart_reg`, `pio_write_verify_llc_err_inf_nrec`, +19 more |
| `0xfffffff0270cdfe4` | `0xfffffff0270ce278` | `165 → 165` | `1` | `t8110dart.c`, `t8110dart_retype_in`, `%s(%s:%d) - new_type(%s)\n`, `dart_id`, +10 more |
| `0xfffffff0270d27bc` | `0xfffffff0270d2a50` | `720 → 720` | `1` | `apf-bypass`, `%s-%d`, `vm-base`, `vm-size`, +33 more |
| `0xfffffff0270e643c` | `0xfffffff0270e66d0` | `371 → 371` | `1` | `dispatch.c`, `dispatch_state_machine`, `%s(%s:%d) - txm_stack(%#llx), phys_type(%u), domain(%s), table(%…`, `INVALID_DISPATCH_STATE`, +20 more |
| `0xfffffff0270e6a08` | `0xfffffff0270e6c9c` | `38 → 38` | `1` | `handle_exception_action`, `%s: xnu_exc_return_handler not registered`, `%s: vector_type not valid` |
| `0xfffffff0270e6eb8` | `0xfffffff0270e714c` | `106 → 106` | `1` | `dispatch.c`, `dispatch_cmd_call_from_xnu_handler`, `%s(%s:%d) - caller_domain(%s), domain_id(%u), table(%s), endpoin…`, `SPTM_DISPATCH_TABLE_XNU_BOOTSTRAP`, +2 more |
| `0xfffffff0270e7060` | `0xfffffff0270e72f4` | `17 → 17` | `1` | — |
| `0xfffffff0270e7628` | `0xfffffff0270e78bc` | `178 → 178` | `1` | `get_callee_state`, `%s: [SPTM Dispatch] Invalid hop count in get_callee_state. hop_c…`, `dispatch_cmd_handler`, `%s: Invalid calling_exec_mode %u`, +4 more |
| `0xfffffff0270e797c` | `0xfffffff0270e7c10` | `82 → 82` | `1` | `dispatch_cmd_exception_saved_from_sk`, `%s: Unexpected current_hop %llu (vector_type=%s (%u), dispatch_s…`, `%s: Invalid exception vector type: %s (%u) (current_hop=%llu, di…`, `INVALID_VECTOR_TYPE`, +1 more |
| `0xfffffff0270e7cfc` | `0xfffffff0270e7f90` | `10 → 10` | `1` | — |
| `0xfffffff0270e7d24` | `0xfffffff0270e7fb8` | `7 → 7` | `1` | — |
| `0xfffffff0270e7d40` | `0xfffffff0270e7fd4` | `9 → 9` | `1` | — |
| `0xfffffff0270e7da8` | `0xfffffff0270e803c` | `14 → 14` | `1` | — |
| `0xfffffff0270e7de0` | `0xfffffff0270e8074` | `7 → 7` | `1` | — |
| `0xfffffff0270e7dfc` | `0xfffffff0270e8090` | `8 → 8` | `1` | — |
| `0xfffffff0270e7e1c` | `0xfffffff0270e80b0` | `9 → 9` | `1` | — |
| `0xfffffff0270e7e40` | `0xfffffff0270e80d4` | `8 → 8` | `1` | — |
| `0xfffffff0270e7e60` | `0xfffffff0270e80f4` | `7 → 7` | `1` | — |
| `0xfffffff0270e9a30` | `0xfffffff0270e9cc4` | `24 → 24` | `1` | `/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E74787…`, ` Assertion failed: `, `/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5ED78…` |
| `0xfffffff0270e9fa4` | `0xfffffff0270ea238` | `122 → 122` | `1` | `!sptm_add_overflow(count, offset, &total_count)`, `!sptm_add_overflow(page, count, &total_count)`, `!sptm_add_overflow(bitmap->last_page, 1, &total_count)`, `!sptm_add_overflow(next_free_in_bank, bitmap_count, &total_count…`, +6 more |
| `0xfffffff0270ea5f0` | `0xfffffff0270ea884` | `92 → 92` | `1` | `(hib_ctx->page_list != NULL) && (hib_ctx->next_free_page != 0)`, `/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E74787…`, `Invalid bitmap page attempted to be allocated`, `hib_ctx->restore_slide != 0`, +4 more |
| `0xfffffff0270ea760` | `0xfffffff0270ea9f4` | `146 → 146` | `1` | `/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E74787…`, ` Assertion failed: `, `IS_PTE_INVALID(table_base[index + i])`, `level < LEAF_TABLE_LEVEL`, +7 more |
| `0xfffffff0270ed4e4` | `0xfffffff0270ed778` | `63 → 63` | `1` | `/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E74787…`, `memory region HMAC mismatch!`, `/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5ED78…` |
| `0xfffffff0270f62bc` | `0xfffffff0270f6550` | `168 → 168` | `1` | `release_shared_root_pt`, `release_root_pt`, `release_user_root_pt`, `%s: rw_guard_release_shared: %p`, +7 more |
| `0xfffffff0270f75f4` | `0xfffffff0270f7888` | `232 → 232` | `1` | `XNU_DEFAULT`, `sptm_guest_dispatch`, `%s: per-cpu last_avncr_paddr already set (%llx)`, `sptm.c`, +15 more |

<details>
<summary><i>View normalized instruction diffs (top 40 of 60)</i></summary>

##### `0xfffffff0270b9ab0` → `0xfffffff0270b9ab0` (255 → 418 instrs — refs: 'cpu_page_tsd', '%s: Type (%s) class of FTE (%p) does not match the type clas', 'rc32_dec')
```diff
  0xfffffff0270b9ab0: pacibsp
- 0xfffffff0270b9ab4: sub sp, sp, #0x90
- 0xfffffff0270b9ab8: stp x28, x27, [sp, #0x30]
- 0xfffffff0270b9abc: stp x26, x25, [sp, #0x40]
- 0xfffffff0270b9ac0: stp x24, x23, [sp, #0x50]
- 0xfffffff0270b9ac4: stp x22, x21, [sp, #0x60]
- 0xfffffff0270b9ac8: stp x20, x19, [sp, #0x70]
- 0xfffffff0270b9acc: stp x29, x30, [sp, #0x80]
- 0xfffffff0270b9ad0: add x29, sp, #0x80
+ 0xfffffff0270b9ab4: sub sp, sp, #0xd0
+ 0xfffffff0270b9ab8: stp x28, x27, [sp, #0x70]
+ 0xfffffff0270b9abc: stp x26, x25, [sp, #0x80]
+ 0xfffffff0270b9ac0: stp x24, x23, [sp, #0x90]
+ 0xfffffff0270b9ac4: stp x22, x21, [sp, #0xa0]
+ 0xfffffff0270b9ac8: stp x20, x19, [sp, #0xb0]
+ 0xfffffff0270b9acc: stp x29, x30, [sp, #0xc0]
+ 0xfffffff0270b9ad0: add x29, sp, #0xc0
  0xfffffff0270b9ba0: cmp w11, #0x3
- 0xfffffff0270b9ba4: b.ne 0xfffffff0270b9ddc
+ 0xfffffff0270b9ba4: b.ne 0xfffffff0270ba068
  0xfffffff0270b9bac: ldadd w25, w11, [x10]
- 0xfffffff0270b9bb0: cbz w11, 0xfffffff0270b9e14
+ 0xfffffff0270b9bb0: cbz w11, 0xfffffff0270ba0a0
  0xfffffff0270b9bd8: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270b9bdc: cbz x8, 0xfffffff0270b9e4c
+ 0xfffffff0270b9bdc: cbz x8, 0xfffffff0270ba0d8
  0xfffffff0270b9bf0: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270b9bf4: cbz x8, 0xfffffff0270b9e58
+ 0xfffffff0270b9bf4: cbz x8, 0xfffffff0270ba0e4
  0xfffffff0270b9c08: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270b9c0c: cbz x8, 0xfffffff0270b9e64
+ 0xfffffff0270b9c0c: cbz x8, 0xfffffff0270ba0f0
  0xfffffff0270b9c28: ldr w9, [x8, #0x10]
- 0xfffffff0270b9c2c: cbz w9, 0xfffffff0270b9d78
+ 0xfffffff0270b9c2c: cbz w9, 0xfffffff0270b9d8c
  0xfffffff0270b9d6c: b 0xfffffff0270b9c40
+ 0xfffffff0270b9d70: cbz w9, 0xfffffff0270b9d8c
+ 0xfffffff0270b9d74: add x10, x8, #0x950
+ 0xfffffff0270b9d78: add x11, x8, #0xdec
+ 0xfffffff0270b9d7c: cmp w9, #0x3
+ 0xfffffff0270b9d80: b.hi 0xfffffff0270b9d94
+ 0xfffffff0270b9d84: mov x12, #0x0
+ 0xfffffff0270b9d88: b 0xfffffff0270b9fbc
+ 0xfffffff0270b9d8c: mov x1, #0x0
+ 0xfffffff0270b9d90: b 0xfffffff0270b9fd4
+ 0xfffffff0270b9d94: cmp w9, #0x20
+ 0xfffffff0270b9d98: b.hs 0xfffffff0270b9da4
+ 0xfffffff0270b9d9c: mov x12, #0x0
+ 0xfffffff0270b9da0: b 0xfffffff0270b9f54
+ 0xfffffff0270b9da4: mov x13, #0x0
+ 0xfffffff0270b9da8: and x12, x9, #0xffffffe0
+ 0xfffffff0270b9dac: movi.2d v0, #0000000000000000
+ 0xfffffff0270b9db0: mov x14, x12
+ 0xfffffff0270b9db4: add x15, x10, x13, lsl #2
+ 0xfffffff0270b9db8: eor x16, x10, x15
+ 0xfffffff0270b9dbc: tst x16, #0xffc0000000000000
+ 0xfffffff0270b9dc0: b.eq 0xfffffff0270b9dc8
+ 0xfffffff0270b9dc4: movk x15, #0xc8a2, lsl #48
+ 0xfffffff0270b9dc8: stp wzr, wzr, [x15, #0x18]
+ 0xfffffff0270b9dcc: stp wzr, wzr, [x15, #0x10]
+ 0xfffffff0270b9dd0: stp wzr, wzr, [x15, #0x8]
+ 0xfffffff0270b9dd4: stp wzr, wzr, [x15]
+ 0xfffffff0270b9dd8: stp wzr, wzr, [x15, #0x38]
+ 0xfffffff0270b9ddc: stp wzr, wzr, [x15, #0x30]
+ 0xfffffff0270b9de0: stp wzr, wzr, [x15, #0x28]
+ 0xfffffff0270b9de4: stp wzr, wzr, [x15, #0x20]
+ 0xfffffff0270b9de8: stp wzr, wzr, [x15, #0x58]
+ 0xfffffff0270b9dec: stp wzr, wzr, [x15, #0x50]
+ 0xfffffff0270b9df0: stp wzr, wzr, [x15, #0x48]
+ 0xfffffff0270b9df4: stp wzr, wzr, [x15, #0x40]
+ 0xfffffff0270b9df8: stp wzr, wzr, [x15, #0x78]
+ 0xfffffff0270b9dfc: stp wzr, wzr, [x15, #0x70]
+ 0xfffffff0270b9e00: stp wzr, wzr, [x15, #0x68]
+ 0xfffffff0270b9e04: stp wzr, wzr, [x15, #0x60]
+ 0xfffffff0270b9e08: add x15, x11, x13, lsl #1
+ 0xfffffff0270b9e0c: eor x16, x11, x15
+ 0xfffffff0270b9e10: tst x16, #0xffc0000000000000
+ 0xfffffff0270b9e14: b.eq 0xfffffff0270b9e1c
+ 0xfffffff0270b9e18: movk x15, #0xc8a2, lsl #48
+ 0xfffffff0270b9e1c: str q0, [sp, #0x30]
+ 0xfffffff0270b9e20: ldr x16, [sp, #0x30]
+ 0xfffffff0270b9e24: strh w16, [x15]
+ 0xfffffff0270b9e28: ldr x17, [sp, #0x38]
+ 0xfffffff0270b9e2c: mov x0, x15
+ 0xfffffff0270b9e30: strh w17, [x0, #0x8]!
+ 0xfffffff0270b9e34: lsr x1, x17, #48
+ 0xfffffff0270b9e38: strh w1, [x0, #0x6]
+ 0xfffffff0270b9e3c: lsr x1, x17, #32
+ 0xfffffff0270b9e40: strh w1, [x0, #0x4]
+ 0xfffffff0270b9e44: lsr x17, x17, #16
+ 0xfffffff0270b9e48: lsr x0, x16, #48
+ 0xfffffff0270b9e4c: strh w0, [x15, #0x6]
+ 0xfffffff0270b9e50: strh w17, [x15, #0xa]
+ 0xfffffff0270b9e54: lsr x17, x16, #32
+ 0xfffffff0270b9e58: strh w17, [x15, #0x4]
+ 0xfffffff0270b9e5c: lsr x16, x16, #16
+ 0xfffffff0270b9e60: strh w16, [x15, #0x2]
+ 0xfffffff0270b9e64: str q0, [sp, #0x60]
+ 0xfffffff0270b9e68: ldr x16, [sp, #0x68]
+ 0xfffffff0270b9e6c: lsr x17, x16, #16
+ 0xfffffff0270b9e70: strh w17, [x15, #0x1a]
+ 0xfffffff0270b9e74: ldr x17, [sp, #0x60]
+ 0xfffffff0270b9e78: mov x0, x15
+ 0xfffffff0270b9e7c: strh w17, [x0, #0x10]!
+ 0xfffffff0270b9e80: lsr x1, x17, #48
+ 0xfffffff0270b9e84: strh w1, [x0, #0x6]
+ 0xfffffff0270b9e88: lsr x1, x17, #32
+ 0xfffffff0270b9e8c: strh w1, [x0, #0x4]
+ 0xfffffff0270b9e90: lsr x17, x17, #16
+ 0xfffffff0270b9e94: strh w17, [x15, #0x12]
+ 0xfffffff0270b9e98: strh w16, [x0, #0x8]!
+ 0xfffffff0270b9e9c: lsr x17, x16, #48
+ 0xfffffff0270b9ea0: strh w17, [x0, #0x6]
+ 0xfffffff0270b9ea4: lsr x16, x16, #32
+ 0xfffffff0270b9ea8: strh w16, [x0, #0x4]
+ 0xfffffff0270b9eac: str q0, [sp, #0x50]
+ 0xfffffff0270b9eb0: ldr x16, [sp, #0x58]
+ 0xfffffff0270b9eb4: lsr x17, x16, #16
+ 0xfffffff0270b9eb8: strh w17, [x15, #0x2a]
+ 0xfffffff0270b9ebc: ldr x17, [sp, #0x50]
+ 0xfffffff0270b9ec0: mov x0, x15
+ 0xfffffff0270b9ec4: strh w17, [x0, #0x20]!
+ 0xfffffff0270b9ec8: lsr x1, x17, #48
+ 0xfffffff0270b9ecc: strh w1, [x0, #0x6]
+ 0xfffffff0270b9ed0: lsr x1, x17, #32
+ 0xfffffff0270b9ed4: strh w1, [x0, #0x4]
+ 0xfffffff0270b9ed8: lsr x17, x17, #16
+ 0xfffffff0270b9edc: strh w17, [x15, #0x22]
+ 0xfffffff0270b9ee0: strh w16, [x0, #0x8]!
+ 0xfffffff0270b9ee4: lsr x17, x16, #48
+ 0xfffffff0270b9ee8: strh w17, [x0, #0x6]
+ 0xfffffff0270b9eec: lsr x16, x16, #32
+ 0xfffffff0270b9ef0: strh w16, [x0, #0x4]
+ 0xfffffff0270b9ef4: str q0, [sp, #0x40]
+ 0xfffffff0270b9ef8: ldr x16, [sp, #0x48]
+ 0xfffffff0270b9efc: lsr x17, x16, #16
+ 0xfffffff0270b9f00: strh w17, [x15, #0x3a]
+ 0xfffffff0270b9f04: ldr x17, [sp, #0x40]
+ 0xfffffff0270b9f08: lsr x0, x17, #16
+ 0xfffffff0270b9f0c: strh w0, [x15, #0x32]
+ 0xfffffff0270b9f10: strh w17, [x15, #0x30]!
+ 0xfffffff0270b9f14: lsr x0, x17, #48
+ 0xfffffff0270b9f18: strh w0, [x15, #0x6]
+ 0xfffffff0270b9f1c: lsr x17, x17, #32
+ 0xfffffff0270b9f20: strh w17, [x15, #0x4]
+ 0xfffffff0270b9f24: strh w16, [x15, #0x8]!
+ 0xfffffff0270b9f28: lsr x17, x16, #48
+ 0xfffffff0270b9f2c: strh w17, [x15, #0x6]
+ 0xfffffff0270b9f30: lsr x16, x16, #32
+ 0xfffffff0270b9f34: strh w16, [x15, #0x4]
+ 0xfffffff0270b9f38: add x13, x13, #0x20
+ 0xfffffff0270b9f3c: subs x14, x14, #0x20
+ 0xfffffff0270b9f40: b.ne 0xfffffff0270b9db4
+ 0xfffffff0270b9f44: cmp x12, x9
+ 0xfffffff0270b9f48: b.eq 0xfffffff0270b9fd0
+ 0xfffffff0270b9f4c: tst x9, #0x1c
+ 0xfffffff0270b9f50: b.eq 0xfffffff0270b9fbc
+ 0xfffffff0270b9f54: mov x13, x12
+ 0xfffffff0270b9f58: and x12, x9, #0xfffffffc
+ 0xfffffff0270b9f5c: sub x14, x13, x12
+ 0xfffffff0270b9f60: movi.2d v0, #0000000000000000
+ 0xfffffff0270b9f64: fmov x15, d0
+ 0xfffffff0270b9f68: add x17, x10, x13, lsl #2
+ 0xfffffff0270b9f6c: eor x16, x10, x17
+ 0xfffffff0270b9f70: tst x16, #0xffc0000000000000
+ 0xfffffff0270b9f74: b.eq 0xfffffff0270b9f7c
+ 0xfffffff0270b9f78: movk x17, #0xc8a2, lsl #48
+ 0xfffffff0270b9f7c: stp wzr, wzr, [x17, #0x8]
+ 0xfffffff0270b9f80: stp wzr, wzr, [x17]
+ 0xfffffff0270b9f84: add x17, x11, x13, lsl #1
+ 0xfffffff0270b9f88: eor x16, x11, x17
+ 0xfffffff0270b9f8c: tst x16, #0xffc0000000000000
+ 0xfffffff0270b9f90: b.eq 0xfffffff0270b9f98
+ 0xfffffff0270b9f94: movk x17, #0xc8a2, lsl #48
+ 0xfffffff0270b9f98: strh wzr, [x17, #0x6]
+ 0xfffffff0270b9f9c: strh wzr, [x17, #0x4]
+ 0xfffffff0270b9fa0: strh w15, [x17, #0x2]
+ 0xfffffff0270b9fa4: add x13, x13, #0x4
+ 0xfffffff0270b9fa8: strh w15, [x17]
+ 0xfffffff0270b9fac: adds x14, x14, #0x4
+ 0xfffffff0270b9fb0: b.ne 0xfffffff0270b9f68
+ 0xfffffff0270b9fb4: cmp x12, x9
+ 0xfffffff0270b9fb8: b.eq 0xfffffff0270b9fd0
+ 0xfffffff0270b9fbc: str wzr, [x10, x12, lsl #2]
+ 0xfffffff0270b9fc0: strh wzr, [x11, x12, lsl #1]
+ 0xfffffff0270b9fc4: add x12, x12, #0x1
+ 0xfffffff0270b9fc8: cmp x12, x9
+ 0xfffffff0270b9fcc: b.lo 0xfffffff0270b9fbc
  ... (166 changed ops total, truncated)
```
##### `0xfffffff0270e7e7c` → `0xfffffff0270e8110` (1773 → 1773 instrs — refs: '/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E7', 'Could not find device tree in handoff region', '!(io_range->flags & HIB_PHYS_RANGE_FLAG_PROHIBITED)')
```diff
  0xfffffff0270e8074: adrp x0, 0xfffffff027016000
- 0xfffffff0270e8078: add x0, x0, #0xa67
+ 0xfffffff0270e830c: add x0, x0, #0xa67
  0xfffffff0270e9778: adrp x0, 0xfffffff027016000
- 0xfffffff0270e977c: add x0, x0, #0xa67
+ 0xfffffff0270e9a10: add x0, x0, #0xa67
  0xfffffff0270e9898: adrp x0, 0xfffffff027016000
- 0xfffffff0270e989c: add x0, x0, #0xa67
+ 0xfffffff0270e9b30: add x0, x0, #0xa67
  0xfffffff0270e98b8: adrp x0, 0xfffffff027016000
- 0xfffffff0270e98bc: add x0, x0, #0xa67
+ 0xfffffff0270e9b50: add x0, x0, #0xa67
  0xfffffff0270e98d0: adrp x0, 0xfffffff027016000
- 0xfffffff0270e98d4: add x0, x0, #0xa67
+ 0xfffffff0270e9b68: add x0, x0, #0xa67
  0xfffffff0270e98ec: adrp x0, 0xfffffff027016000
- 0xfffffff0270e98f0: add x0, x0, #0xa67
+ 0xfffffff0270e9b84: add x0, x0, #0xa67
  0xfffffff0270e990c: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9910: add x0, x0, #0xa67
+ 0xfffffff0270e9ba4: add x0, x0, #0xa67
  0xfffffff0270e9924: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9928: add x0, x0, #0xa67
+ 0xfffffff0270e9bbc: add x0, x0, #0xa67
  0xfffffff0270e9940: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9944: add x0, x0, #0xa67
+ 0xfffffff0270e9bd8: add x0, x0, #0xa67
  0xfffffff0270e9958: adrp x0, 0xfffffff027016000
- 0xfffffff0270e995c: add x0, x0, #0xa67
+ 0xfffffff0270e9bf0: add x0, x0, #0xa67
  0xfffffff0270e9974: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9978: add x0, x0, #0xa67
+ 0xfffffff0270e9c0c: add x0, x0, #0xa67
  0xfffffff0270e998c: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9990: add x0, x0, #0xa67
+ 0xfffffff0270e9c24: add x0, x0, #0xa67
  0xfffffff0270e99a4: adrp x0, 0xfffffff027016000
- 0xfffffff0270e99a8: add x0, x0, #0xa67
+ 0xfffffff0270e9c3c: add x0, x0, #0xa67
  0xfffffff0270e99c0: adrp x0, 0xfffffff027016000
- 0xfffffff0270e99c4: add x0, x0, #0xa67
+ 0xfffffff0270e9c58: add x0, x0, #0xa67
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270ce278` → `0xfffffff0270ce50c` (941 → 941 instrs — refs: '/chosen', 'debug-enabled', 'dart-clock-protection')
```diff
  0xfffffff0270cef68: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cef6c: add x10, x10, #0x47e
+ 0xfffffff0270cf200: add x10, x10, #0x47e
  0xfffffff0270cefa0: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cefa4: add x10, x10, #0x47e
+ 0xfffffff0270cf238: add x10, x10, #0x47e
  0xfffffff0270cefc8: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cefcc: add x10, x10, #0x47e
+ 0xfffffff0270cf260: add x10, x10, #0x47e
  0xfffffff0270ceff0: adrp x10, 0xfffffff02700b000
- 0xfffffff0270ceff4: add x10, x10, #0x47e
+ 0xfffffff0270cf288: add x10, x10, #0x47e
  0xfffffff0270cf018: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cf01c: add x10, x10, #0x47e
+ 0xfffffff0270cf2b0: add x10, x10, #0x47e
  0xfffffff0270cf048: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cf04c: add x10, x10, #0x47e
+ 0xfffffff0270cf2e0: add x10, x10, #0x47e
  0xfffffff0270cf094: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cf098: add x10, x10, #0x47e
+ 0xfffffff0270cf32c: add x10, x10, #0x47e
  0xfffffff0270cf0bc: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cf0c0: add x10, x10, #0x47e
+ 0xfffffff0270cf354: add x10, x10, #0x47e
  0xfffffff0270cf0e4: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cf0e8: add x10, x10, #0x47e
+ 0xfffffff0270cf37c: add x10, x10, #0x47e
```
##### `0xfffffff0270cf12c` → `0xfffffff0270cf3c0` (3376 → 3376 instrs — refs: 'dart-id', 'name', 'dart-sep')
```diff
  0xfffffff0270d1514: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d1518: add x10, x10, #0x47e
+ 0xfffffff0270d17ac: add x10, x10, #0x47e
  0xfffffff0270d1748: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d174c: add x10, x10, #0x47e
+ 0xfffffff0270d19e0: add x10, x10, #0x47e
  0xfffffff0270d1778: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d177c: add x10, x10, #0x47e
+ 0xfffffff0270d1a10: add x10, x10, #0x47e
  0xfffffff0270d1dc0: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d1dc4: add x10, x10, #0x47e
+ 0xfffffff0270d2058: add x10, x10, #0x47e
  0xfffffff0270d1df8: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d1dfc: add x10, x10, #0x47e
+ 0xfffffff0270d2090: add x10, x10, #0x47e
  0xfffffff0270d1e28: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d1e2c: add x10, x10, #0x47e
+ 0xfffffff0270d20c0: add x10, x10, #0x47e
  0xfffffff0270d1e50: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d1e54: add x10, x10, #0x47e
+ 0xfffffff0270d20e8: add x10, x10, #0x47e
  0xfffffff0270d1e7c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d1e80: add x10, x10, #0x47e
+ 0xfffffff0270d2114: add x10, x10, #0x47e
  0xfffffff0270d21ec: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d21f0: add x10, x10, #0x47e
+ 0xfffffff0270d2484: add x10, x10, #0x47e
```
##### `0xfffffff0270eac00` → `0xfffffff0270eae94` (2283 → 2283 instrs — refs: 'key-sptm-ctrr', 'key-xnu-ctrr', 'key-exclave-original')
```diff
  0xfffffff0270ec334: adrp x0, 0xfffffff027016000
- 0xfffffff0270ec338: add x0, x0, #0xa67
+ 0xfffffff0270ec5cc: add x0, x0, #0xa67
  0xfffffff0270ec36c: adrp x0, 0xfffffff027016000
- 0xfffffff0270ec370: add x0, x0, #0xa67
+ 0xfffffff0270ec604: add x0, x0, #0xa67
  0xfffffff0270ec3b4: adrp x0, 0xfffffff027016000
- 0xfffffff0270ec3b8: add x0, x0, #0xa67
+ 0xfffffff0270ec64c: add x0, x0, #0xa67
  0xfffffff0270ecd28: adrp x0, 0xfffffff027016000
- 0xfffffff0270ecd2c: add x0, x0, #0xa67
+ 0xfffffff0270ecfc0: add x0, x0, #0xa67
  0xfffffff0270ecd60: adrp x0, 0xfffffff027016000
- 0xfffffff0270ecd64: add x0, x0, #0xa67
+ 0xfffffff0270ecff8: add x0, x0, #0xa67
  0xfffffff0270ecd98: adrp x0, 0xfffffff027016000
- 0xfffffff0270ecd9c: add x0, x0, #0xa67
+ 0xfffffff0270ed030: add x0, x0, #0xa67
  0xfffffff0270ecdd0: adrp x0, 0xfffffff027016000
- 0xfffffff0270ecdd4: add x0, x0, #0xa67
+ 0xfffffff0270ed068: add x0, x0, #0xa67
  0xfffffff0270ece1c: adrp x0, 0xfffffff027016000
- 0xfffffff0270ece20: add x0, x0, #0xa67
+ 0xfffffff0270ed0b4: add x0, x0, #0xa67
  0xfffffff0270ecec8: adrp x0, 0xfffffff027016000
- 0xfffffff0270ececc: add x0, x0, #0xa67
+ 0xfffffff0270ed160: add x0, x0, #0xa67
```
##### `0xfffffff0270bf154` → `0xfffffff0270bf3e0` (133 → 135 instrs — refs: 'nvme_instance->allowed_functions', 'call', 'nvme.c')
```diff
  0xfffffff0270bf168: adrp x19, 0xfffffff027090000
- 0xfffffff0270bf16c: ldr x9, [x19, #0x650]
- 0xfffffff0270bf170: ldr w8, [x9, #0x1c]
- 0xfffffff0270bf174: tbz w8, #0x0, 0xfffffff0270bf278
- 0xfffffff0270bf178: ldr x0, [x9, #0x128]
+ 0xfffffff0270bf3f8: ldr x8, [x19, #0x650]
+ 0xfffffff0270bf3fc: ldr w8, [x8, #0x1c]
+ 0xfffffff0270bf400: tbz w8, #0x0, 0xfffffff0270bf50c
+ 0xfffffff0270bf404: dmb st
+ 0xfffffff0270bf408: ldr x8, [x19, #0x650]
+ 0xfffffff0270bf40c: ldr x0, [x8, #0x128]
```
##### `0xfffffff0270dbcbc` → `0xfffffff0270dbf50` (3481 → 3481 instrs — refs: '/', '/defaults', 'pmap-io-ranges')
```diff
  0xfffffff0270dd660: adrp x0, 0xfffffff027007000
- 0xfffffff0270dd664: add x0, x0, #0xbe6
+ 0xfffffff0270dd8f8: add x0, x0, #0xbe6
  0xfffffff0270ddb10: adrp x0, 0xfffffff027007000
- 0xfffffff0270ddb14: add x0, x0, #0xbe6
+ 0xfffffff0270ddda8: add x0, x0, #0xbe6
  0xfffffff0270df278: adrp x0, 0xfffffff027007000
- 0xfffffff0270df27c: add x0, x0, #0xbe6
+ 0xfffffff0270df510: add x0, x0, #0xbe6
  0xfffffff0270df294: adrp x0, 0xfffffff027007000
- 0xfffffff0270df298: add x0, x0, #0xbe6
+ 0xfffffff0270df52c: add x0, x0, #0xbe6
  0xfffffff0270df2b0: adrp x0, 0xfffffff027007000
- 0xfffffff0270df2b4: add x0, x0, #0xbe6
+ 0xfffffff0270df548: add x0, x0, #0xbe6
  0xfffffff0270df304: adrp x0, 0xfffffff027007000
- 0xfffffff0270df308: add x0, x0, #0xbe6
+ 0xfffffff0270df59c: add x0, x0, #0xbe6
```
##### `0xfffffff0270c91a0` → `0xfffffff0270c9434` (97 → 97 instrs — refs: 't8110dart_set_ps_wr_dis', '/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E7', '%s: dart %s:%s:%d: Failed to set WR_DIS bit')
```diff
  0xfffffff0270c9248: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c924c: add x10, x10, #0x47e
+ 0xfffffff0270c94e0: add x10, x10, #0x47e
  0xfffffff0270c9288: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c928c: add x10, x10, #0x47e
+ 0xfffffff0270c9520: add x10, x10, #0x47e
  0xfffffff0270c92b4: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c92b8: add x10, x10, #0x47e
+ 0xfffffff0270c954c: add x10, x10, #0x47e
  0xfffffff0270c9308: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c930c: add x10, x10, #0x47e
+ 0xfffffff0270c95a0: add x10, x10, #0x47e
```
##### `0xfffffff0270b84d0` → `0xfffffff0270b84d0` (67 → 67 instrs — refs: 'chosen/hibernation', '/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E7', 'chosen/hibernation node not found in DT for key')
```diff
  0xfffffff0270b8518: adrp x0, 0xfffffff027007000
- 0xfffffff0270b851c: add x0, x0, #0xbe6
+ 0xfffffff0270b851c: add x0, x0, #0xbe6
  0xfffffff0270b8578: adrp x0, 0xfffffff027007000
- 0xfffffff0270b857c: add x0, x0, #0xbe6
+ 0xfffffff0270b857c: add x0, x0, #0xbe6
  0xfffffff0270b85a0: adrp x0, 0xfffffff027007000
- 0xfffffff0270b85a4: add x0, x0, #0xbe6
+ 0xfffffff0270b85a4: add x0, x0, #0xbe6
```
##### `0xfffffff0270be9f4` → `0xfffffff0270bec80` (472 → 472 instrs — refs: 'addr', 'nvme_validation.h', 'validate_nvme_page')
```diff
  0xfffffff0270bf070: add x10, x10, #0xe4b
- 0xfffffff0270bf074: mov w12, #0x418
+ 0xfffffff0270bf300: mov w12, #0x432
  0xfffffff0270bf0b8: add x11, x11, #0xf00
- 0xfffffff0270bf0bc: mov w12, #0x447
+ 0xfffffff0270bf348: mov w12, #0x461
  0xfffffff0270bf124: add x9, x9, #0xef8
- 0xfffffff0270bf128: mov w10, #0x43f
+ 0xfffffff0270bf3b4: mov w10, #0x459
```
##### `0xfffffff0270c7710` → `0xfffffff0270c79a4` (1636 → 1636 instrs — refs: 'state->power_state', 'dart_id', 't8110dart.c')
```diff
  0xfffffff0270c89a0: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c89a4: add x10, x10, #0x47e
+ 0xfffffff0270c8c38: add x10, x10, #0x47e
  0xfffffff0270c8eac: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c8eb0: add x10, x10, #0x47e
+ 0xfffffff0270c9144: add x10, x10, #0x47e
  0xfffffff0270c8ed4: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c8ed8: add x10, x10, #0x47e
+ 0xfffffff0270c916c: add x10, x10, #0x47e
```
##### `0xfffffff0270c961c` → `0xfffffff0270c98b0` (730 → 730 instrs — refs: 't8110dart_read_dart_reg', '%s: dart %p (%s:%u): Invalid DART instance %u', 'down')
```diff
  0xfffffff0270c9f94: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c9f98: add x10, x10, #0x47e
+ 0xfffffff0270ca22c: add x10, x10, #0x47e
  0xfffffff0270c9fbc: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c9fc0: add x10, x10, #0x47e
+ 0xfffffff0270ca254: add x10, x10, #0x47e
  0xfffffff0270c9fe4: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c9fe8: add x10, x10, #0x47e
+ 0xfffffff0270ca27c: add x10, x10, #0x47e
```
##### `0xfffffff0270e7920` → `0xfffffff0270e7bb4` (23 → 23 instrs)
```diff
  0xfffffff0270e7938: mov x1, #0x0
- 0xfffffff0270e793c: adr x30, 0xfffffff0270e7944
+ 0xfffffff0270e7bd0: adr x30, 0xfffffff0270e7bd8
  0xfffffff0270e7950: mov x1, #0x0
- 0xfffffff0270e7954: adr x30, 0xfffffff0270e795c
+ 0xfffffff0270e7be8: adr x30, 0xfffffff0270e7bf0
  0xfffffff0270e796c: mov x1, #0x0
- 0xfffffff0270e7970: adr x30, 0xfffffff0270e7978
+ 0xfffffff0270e7c04: adr x30, 0xfffffff0270e7c0c
```
##### `0xfffffff0270b918c` → `0xfffffff0270b918c` (378 → 378 instrs — refs: '/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E7', 'key is all-zero', 'key not found in DT')
```diff
  0xfffffff0270b91ec: adrp x0, 0xfffffff027007000
- 0xfffffff0270b91f0: add x0, x0, #0xbe6
+ 0xfffffff0270b91f0: add x0, x0, #0xbe6
  0xfffffff0270b975c: adrp x0, 0xfffffff027007000
- 0xfffffff0270b9760: add x0, x0, #0xbe6
+ 0xfffffff0270b9760: add x0, x0, #0xbe6
```
##### `0xfffffff0270bccfc` → `0xfffffff0270bcf88` (261 → 261 instrs — refs: 'nvme_instance->allowed_functions', 'call', 'nvme.c')
```diff
  0xfffffff0270bd040: add x11, x11, #0xe4b
- 0xfffffff0270bd044: mov w12, #0x51d
+ 0xfffffff0270bd2d0: mov w12, #0x537
  0xfffffff0270bd0dc: add x10, x10, #0x1c
- 0xfffffff0270bd0e0: mov w12, #0x525
+ 0xfffffff0270bd36c: mov w12, #0x53f
```
##### `0xfffffff0270be1d8` → `0xfffffff0270be464` (519 → 519 instrs — refs: 'nvme_instance->allowed_functions', 'call', 'nvme.c')
```diff
  0xfffffff0270be934: add x9, x9, #0xe4b
- 0xfffffff0270be938: mov w11, #0x4a2
+ 0xfffffff0270bebc4: mov w11, #0x4bc
  0xfffffff0270be990: add x10, x10, #0xe4b
- 0xfffffff0270be994: mov w11, #0x49f
+ 0xfffffff0270bec20: mov w11, #0x4b9
```
##### `0xfffffff0270d25ec` → `0xfffffff0270d2880` (41 → 41 instrs — refs: 'state', 'dart_assert_prop_size', '/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E7')
```diff
  0xfffffff0270d2628: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d262c: add x10, x10, #0x47e
+ 0xfffffff0270d28c0: add x10, x10, #0x47e
  0xfffffff0270d2674: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d2678: add x10, x10, #0x47e
+ 0xfffffff0270d290c: add x10, x10, #0x47e
```
##### `0xfffffff0270b5f6c` → `0xfffffff0270b5f6c` (84 → 84 instrs — refs: 'SPTM-820.40.24|2026-10-03:20:11:40.632663|', 'SPTM-820.40.23|2026-09-27:19:59:11.633384|')
```diff
  0xfffffff0270b60ac: adrp x8, 0xfffffff02701a000
- 0xfffffff0270b60b0: add x8, x8, #0xb7
+ 0xfffffff0270b60b0: add x8, x8, #0xb7
```
##### `0xfffffff0270bd110` → `0xfffffff0270bd39c` (280 → 280 instrs — refs: 'addr', 'nvme_validation.h', 'validate_nvme_page')
```diff
  0xfffffff0270bd4b0: add x8, x8, #0x211
- 0xfffffff0270bd4b4: mov w9, #0x5f3
+ 0xfffffff0270bd740: mov w9, #0x60d
```
##### `0xfffffff0270bd570` → `0xfffffff0270bd7fc` (128 → 128 instrs — refs: 'nvme_instance->allowed_functions', 'call', 'nvme.c')
```diff
  0xfffffff0270bd740: add x8, x8, #0x1c0
- 0xfffffff0270bd744: mov w10, #0x5d6
+ 0xfffffff0270bd9d0: mov w10, #0x5f0
```
##### `0xfffffff0270bd990` → `0xfffffff0270bdc1c` (123 → 123 instrs — refs: 'nvme_instance->allowed_functions', 'call', 'nvme.c')
```diff
  0xfffffff0270bdb4c: add x8, x8, #0x18b
- 0xfffffff0270bdb50: mov w10, #0x5c1
+ 0xfffffff0270bdddc: mov w10, #0x5db
```
##### `0xfffffff0270bdb7c` → `0xfffffff0270bde08` (138 → 138 instrs — refs: 'nvme_instance->allowed_functions', 'call', 'nvme.c')
```diff
  0xfffffff0270bdd30: add x8, x8, #0x122
- 0xfffffff0270bdd34: mov w9, #0x59a
+ 0xfffffff0270bdfc0: mov w9, #0x5b4
```
##### `0xfffffff0270bdda4` → `0xfffffff0270be030` (197 → 197 instrs — refs: 'pio_write_verify_llc_err_inf_nrec', '%s: Nonrecoverable PIO error detected: vaddr: %p, value: 0x%', 'nvme_instance->allowed_functions')
```diff
  0xfffffff0270be044: add x8, x8, #0xa2
- 0xfffffff0270be048: mov w9, #0x568
+ 0xfffffff0270be2d4: mov w9, #0x582
```
##### `0xfffffff0270c34cc` → `0xfffffff0270c3760` (59 → 59 instrs — refs: 'state', 't8110dart_write_dart_reg', '/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E7')
```diff
  0xfffffff0270c3540: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c3544: add x10, x10, #0x47e
+ 0xfffffff0270c37d8: add x10, x10, #0x47e
```
##### `0xfffffff0270c3f74` → `0xfffffff0270c4208` (147 → 147 instrs — refs: 't8110dart_read_dart_reg', '%s: dart %p (%s:%u): Invalid DART instance %u', 'state')
```diff
  0xfffffff0270c40f0: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c40f4: add x10, x10, #0x47e
+ 0xfffffff0270c4388: add x10, x10, #0x47e
```
##### `0xfffffff0270c5b80` → `0xfffffff0270c5e14` (17 → 17 instrs — refs: 'state', 't8110dart_sid_is_valid', '/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E7')
```diff
  0xfffffff0270c5ba4: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c5ba8: add x10, x10, #0x47e
+ 0xfffffff0270c5e3c: add x10, x10, #0x47e
```
##### `0xfffffff0270c5bf4` → `0xfffffff0270c5e88` (17 → 17 instrs — refs: 'state', 't8110dart_sid_is_valid_apf_remap', '/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E7')
```diff
  0xfffffff0270c5c18: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c5c1c: add x10, x10, #0x47e
+ 0xfffffff0270c5eb0: add x10, x10, #0x47e
```
##### `0xfffffff0270c74e0` → `0xfffffff0270c7774` (71 → 71 instrs — refs: 'state', 't8110dart_verify_bypass', '/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E7')
```diff
  0xfffffff0270c758c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c7590: add x10, x10, #0x47e
+ 0xfffffff0270c7824: add x10, x10, #0x47e
```
##### `0xfffffff0270c75fc` → `0xfffffff0270c7890` (69 → 69 instrs — refs: 'state', 't8110dart_read_dapf_reg', '/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E7')
```diff
  0xfffffff0270c7670: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c7674: add x10, x10, #0x47e
+ 0xfffffff0270c7908: add x10, x10, #0x47e
```
##### `0xfffffff0270c90a0` → `0xfffffff0270c9334` (64 → 64 instrs — refs: 'state', 't8110dart_write_piogw_reg', '%s: dart %p (%s:%u): Invalid PIOGW instance %u')
```diff
  0xfffffff0270c9154: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c9158: add x10, x10, #0x47e
+ 0xfffffff0270c93ec: add x10, x10, #0x47e
```
##### `0xfffffff0270c9324` → `0xfffffff0270c95b8` (64 → 64 instrs — refs: 'state', 't8110dart_write_gapf_reg', '%s: dart %p (%s:%u): Invalid GAPF instance %u')
```diff
  0xfffffff0270c93d8: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c93dc: add x10, x10, #0x47e
+ 0xfffffff0270c9670: add x10, x10, #0x47e
```
##### `0xfffffff0270c9424` → `0xfffffff0270c96b8` (72 → 72 instrs — refs: 'state', 't8110dart_write_dapf_reg', '/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E7')
```diff
  0xfffffff0270c94a4: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c94a8: add x10, x10, #0x47e
+ 0xfffffff0270c973c: add x10, x10, #0x47e
```
##### `0xfffffff0270c9544` → `0xfffffff0270c97d8` (54 → 54 instrs — refs: 'state', 't8110dart_read_dart_reg', '/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E7')
```diff
  0xfffffff0270c95a4: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c95a8: add x10, x10, #0x47e
+ 0xfffffff0270c983c: add x10, x10, #0x47e
```
##### `0xfffffff0270ca9f4` → `0xfffffff0270cac88` (243 → 243 instrs — refs: 'level', 'tte->raw', 't8110dart.c')
```diff
  0xfffffff0270cad00: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cad04: add x10, x10, #0x47e
+ 0xfffffff0270caf98: add x10, x10, #0x47e
```
##### `0xfffffff0270cadc0` → `0xfffffff0270cb054` (249 → 249 instrs — refs: 't8110dart_invalidate_tlb_by_dva', 'state', 't8110dart_invalidate_tlb')
```diff
  0xfffffff0270caffc: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cb000: add x10, x10, #0x47e
+ 0xfffffff0270cb294: add x10, x10, #0x47e
```
##### `0xfffffff0270ccbd0` → `0xfffffff0270cce64` (265 → 265 instrs — refs: 't8110dart_verify_sid_config', '%s: dart %p (%s:%u): DART instance %u: SID_CONFIG[%u] 0x%08x', 't8110dart_write_dart_reg')
```diff
  0xfffffff0270ccea0: adrp x10, 0xfffffff02700b000
- 0xfffffff0270ccea4: add x10, x10, #0x47e
+ 0xfffffff0270cd138: add x10, x10, #0x47e
```
##### `0xfffffff0270cdfe4` → `0xfffffff0270ce278` (165 → 165 instrs — refs: 't8110dart.c', 't8110dart_retype_in', '%s(%s:%d) - new_type(%s)\n')
```diff
  0xfffffff0270ce24c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270ce250: add x10, x10, #0x47e
+ 0xfffffff0270ce4e4: add x10, x10, #0x47e
```
##### `0xfffffff0270d27bc` → `0xfffffff0270d2a50` (720 → 720 instrs — refs: 'apf-bypass', '%s-%d', 'vm-base')
```diff
  0xfffffff0270d2fe8: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d2fec: add x10, x10, #0x47e
+ 0xfffffff0270d3280: add x10, x10, #0x47e
```
##### `0xfffffff0270e643c` → `0xfffffff0270e66d0` (371 → 371 instrs — refs: 'dispatch.c', 'dispatch_state_machine', '%s(%s:%d) - txm_stack(%#llx), phys_type(%u), domain(%s), tab')
```diff
  0xfffffff0270e69f8: mov w17, #0xd7e1
- 0xfffffff0270e69fc: adr x30, 0xfffffff0270e6a04
+ 0xfffffff0270e6c90: adr x30, 0xfffffff0270e6c98
```
##### `0xfffffff0270e6a08` → `0xfffffff0270e6c9c` (38 → 38 instrs — refs: 'handle_exception_action', '%s: xnu_exc_return_handler not registered', '%s: vector_type not valid')
```diff
  0xfffffff0270e6a90: mov x1, x9
- 0xfffffff0270e6a94: adr x30, 0xfffffff0270e6a9c
+ 0xfffffff0270e6d28: adr x30, 0xfffffff0270e6d30
```
</details>
