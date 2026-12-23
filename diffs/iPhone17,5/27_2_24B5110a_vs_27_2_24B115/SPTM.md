# SPTM High-Level Diff: 27.2 beta 4 (24B5110a) → 27.2 RC (24B115)

| Property | Old | New |
| :--- | :--- | :--- |
| **Binary Name** | `sptm.t8140.release` | `sptm.t8140.release` |
| **UUID** | `B510FBA0-2462-3A2E-9D44-D90AB1F8C849` | `327B8EB7-66FE-3069-A4D8-52CE0D60E638` |
| **File Size** | `1,212,448` B | `1,212,448` B |
| **Semantic Strings** | `2552` | `2555` (+4 / -1) |

## Segment & Section Deltas

| Section | Old Size | New Size | Delta |
| :--- | ---: | ---: | ---: |
| `__TEXT.__cstring` | `0x15b39` (88889) | `0x15bf1` (89073) | `+184` |
| `__TEXT.__const` | `0xa74` (2676) | `0xa74` (2676) | `0` |
| `__TEXT.__binname` | `0x40` (64) | `0x40` (64) | `0` |
| `__TEXT.__chain_starts` | `0x14` (20) | `0x14` (20) | `0` |
| `__DATA_CONST.__const` | `0x7c00` (31744) | `0x7c00` (31744) | `0` |
| `__LATE_CONST.__late_const` | `0x70870` (460912) | `0x70870` (460912) | `0` |
| `__TEXT_EXEC.__text` | `0x60a0c` (395788) | `0x60d78` (396664) | `+876` |
| `__TEXT_EXEC.__exc` | `0x2000` (8192) | `0x2000` (8192) | `0` |
| `__LAST.__pinst` | `0xc` (12) | `0xc` (12) | `0` |
| `__DATA.__data` | `0xf` (15) | `0xf` (15) | `0` |
| `__DATA.__auth_ptr` | `0x18` (24) | `0x18` (24) | `0` |
| `__DATA.__bss` | `0x60a8` (24744) | `0x60a8` (24744) | `0` |
| `__DATA.__common` | `0x8a88` (35464) | `0x8a88` (35464) | `0` |
| `__BOOTDATA.__data` | `0x18000` (98304) | `0x18000` (98304) | `0` |

## Categorized String & Security-Boundary Deltas

#### DART / IOMMU / UAT / SART (+3 / -0)

```diff
+ %s: dart %p (%s:%u): Inconsistent unganged clock protection configuration
+ (&dart_gapf_ungang_map[state->gapf_ungang_map_index].lock)
+ sptm_t8110dart_skip_disable_clock_protection_write
```

#### Other (+1 / -1)

```diff
+ SPTM-820.40.24|2026-10-03:14:50:35.671934|
- SPTM-820.40.24|2026-10-03:20:11:40.632663|
```

### __TEXT_EXEC.__text Function Diff

- **Functions**: `589` → `589` (`identical=538`, `changed=51`, `added=0`, `removed=0`)

#### Changed Functions

| Old VA | New VA | Instrs (Old → New) | Changed Ops | Referenced Strings |
| :--- | :--- | :---: | ---: | :--- |
| `0xfffffff0270c98b0` | `0xfffffff0270c9a58` | `730 → 839` | `16` | `t8110dart_read_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `down`, `sptm_t8110dart_disable_clock_protection`, +38 more |
| `0xfffffff0270c79a4` | `0xfffffff0270c79a4` | `1636 → 1742` | `15` | `state->power_state`, `dart_id`, `t8110dart.c`, `sptm_t8110dart_powerup`, +65 more |
| `0xfffffff0270ce50c` | `0xfffffff0270ce868` | `941 → 943` | `14` | `/chosen`, `debug-enabled`, `dart-clock-protection`, `dart-ps-wr-dis-entries`, +19 more |
| `0xfffffff0270cf3c0` | `0xfffffff0270cf724` | `3376 → 3378` | `14` | `dart-id`, `name`, `dart-sep`, `txm-secure-channel-base`, +167 more |
| `0xfffffff0270e8110` | `0xfffffff0270e847c` | `1773 → 1773` | `14` | `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, `Could not find device tree in handoff region`, `!(io_range->flags & HIB_PHYS_RANGE_FLAG_PROHIBITED)`, `chosen/memory-map`, +54 more |
| `0xfffffff0270eae94` | `0xfffffff0270eb200` | `2283 → 2283` | `9` | `key-sptm-ctrr`, `key-xnu-ctrr`, `key-exclave-original`, `key-exclave`, +37 more |
| `0xfffffff0270dbf50` | `0xfffffff0270dc2bc` | `3481 → 3481` | `6` | `/`, `/defaults`, `pmap-io-ranges`, `dynamic iboot`, +97 more |
| `0xfffffff0270c9434` | `0xfffffff0270c95dc` | `97 → 97` | `4` | `t8110dart_set_ps_wr_dis`, `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, `%s: dart %s:%s:%d: Failed to set WR_DIS bit`, `dart_ps_wr_dis_map`, +6 more |
| `0xfffffff0270b84d0` | `0xfffffff0270b84d0` | `67 → 67` | `3` | `chosen/hibernation`, `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, `chosen/hibernation node not found in DT for key`, `key has unexpected size`, +2 more |
| `0xfffffff0270e7bb4` | `0xfffffff0270e7f20` | `23 → 23` | `3` | — |
| `0xfffffff0270b918c` | `0xfffffff0270b918c` | `378 → 378` | `2` | `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, `key is all-zero`, `key not found in DT`, `/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E74787…` |
| `0xfffffff0270c3cd0` | `0xfffffff0270c3cd0` | `334 → 334` | `2` | `t8110dart_write_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `pio_write_verify_llc_err_inf_nrec`, `%s: Nonrecoverable PIO error detected: vaddr: %p, value: 0x%016l…`, +2 more |
| `0xfffffff0270d2880` | `0xfffffff0270d2bec` | `41 → 41` | `2` | `state`, `dart_assert_prop_size`, `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, `%s: dart %s:%s:%d: %s == NULL`, +3 more |
| `0xfffffff0270b5f6c` | `0xfffffff0270b5f6c` | `84 → 84` | `1` | `SPTM-820.40.24\|2026-10-03:14:50:35.671934\|`, `SPTM-820.40.24\|2026-10-03:20:11:40.632663\|` |
| `0xfffffff0270c3760` | `0xfffffff0270c3760` | `59 → 59` | `1` | `state`, `t8110dart_write_dart_reg`, `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, `%s: dart %s:%s:%d: %s == NULL`, +4 more |
| `0xfffffff0270c4208` | `0xfffffff0270c4208` | `147 → 147` | `1` | `t8110dart_read_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `state`, `t8110dart_poll`, +6 more |
| `0xfffffff0270c5e14` | `0xfffffff0270c5e14` | `17 → 17` | `1` | `state`, `t8110dart_sid_is_valid`, `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, `%s: dart %s:%s:%d: %s == NULL`, +1 more |
| `0xfffffff0270c5e88` | `0xfffffff0270c5e88` | `17 → 17` | `1` | `state`, `t8110dart_sid_is_valid_apf_remap`, `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, `%s: dart %s:%s:%d: %s == NULL`, +1 more |
| `0xfffffff0270c7774` | `0xfffffff0270c7774` | `71 → 71` | `1` | `state`, `t8110dart_verify_bypass`, `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, `%s: dart %s:%s:%d: %s == NULL`, +4 more |
| `0xfffffff0270c7890` | `0xfffffff0270c7890` | `69 → 69` | `1` | `state`, `t8110dart_read_dapf_reg`, `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, `%s: dart %s:%s:%d: %s == NULL`, +5 more |
| `0xfffffff0270c9334` | `0xfffffff0270c94dc` | `64 → 64` | `1` | `state`, `t8110dart_write_piogw_reg`, `%s: dart %p (%s:%u): Invalid PIOGW instance %u`, `state->piogws[instance].register_base`, +5 more |
| `0xfffffff0270c95b8` | `0xfffffff0270c9760` | `64 → 64` | `1` | `state`, `t8110dart_write_gapf_reg`, `%s: dart %p (%s:%u): Invalid GAPF instance %u`, `state->gapfs[instance].register_base`, +5 more |
| `0xfffffff0270c96b8` | `0xfffffff0270c9860` | `72 → 72` | `1` | `state`, `t8110dart_write_dapf_reg`, `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, `%s: dart %s:%s:%d: %s == NULL`, +5 more |
| `0xfffffff0270c97d8` | `0xfffffff0270c9980` | `54 → 54` | `1` | `state`, `t8110dart_read_dart_reg`, `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, `%s: dart %s:%s:%d: %s == NULL`, +4 more |
| `0xfffffff0270cac88` | `0xfffffff0270cafe4` | `243 → 243` | `1` | `level`, `tte->raw`, `t8110dart.c`, `t8110dart_walk_tables`, +7 more |
| `0xfffffff0270cb054` | `0xfffffff0270cb3b0` | `249 → 249` | `1` | `t8110dart_invalidate_tlb_by_dva`, `state`, `t8110dart_invalidate_tlb`, `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, +13 more |
| `0xfffffff0270cce64` | `0xfffffff0270cd1c0` | `265 → 265` | `1` | `t8110dart_verify_sid_config`, `%s: dart %p (%s:%u): DART instance %u: SID_CONFIG[%u] 0x%08x doe…`, `t8110dart_write_dart_reg`, `pio_write_verify_llc_err_inf_nrec`, +19 more |
| `0xfffffff0270ce278` | `0xfffffff0270ce5d4` | `165 → 165` | `1` | `t8110dart.c`, `t8110dart_retype_in`, `%s(%s:%d) - new_type(%s)\n`, `dart_id`, +10 more |
| `0xfffffff0270d2a50` | `0xfffffff0270d2dbc` | `720 → 720` | `1` | `apf-bypass`, `%s-%d`, `vm-base`, `vm-size`, +33 more |
| `0xfffffff0270e66d0` | `0xfffffff0270e6a3c` | `371 → 371` | `1` | `dispatch.c`, `dispatch_state_machine`, `%s(%s:%d) - txm_stack(%#llx), phys_type(%u), domain(%s), table(%…`, `INVALID_DISPATCH_STATE`, +20 more |
| `0xfffffff0270e6c9c` | `0xfffffff0270e7008` | `38 → 38` | `1` | `handle_exception_action`, `%s: xnu_exc_return_handler not registered`, `%s: vector_type not valid` |
| `0xfffffff0270e714c` | `0xfffffff0270e74b8` | `106 → 106` | `1` | `dispatch.c`, `dispatch_cmd_call_from_xnu_handler`, `%s(%s:%d) - caller_domain(%s), domain_id(%u), table(%s), endpoin…`, `SPTM_DISPATCH_TABLE_XNU_BOOTSTRAP`, +2 more |
| `0xfffffff0270e72f4` | `0xfffffff0270e7660` | `17 → 17` | `1` | — |
| `0xfffffff0270e78bc` | `0xfffffff0270e7c28` | `178 → 178` | `1` | `get_callee_state`, `%s: [SPTM Dispatch] Invalid hop count in get_callee_state. hop_c…`, `dispatch_cmd_handler`, `%s: Invalid calling_exec_mode %u`, +4 more |
| `0xfffffff0270e7c10` | `0xfffffff0270e7f7c` | `82 → 82` | `1` | `dispatch_cmd_exception_saved_from_sk`, `%s: Unexpected current_hop %llu (vector_type=%s (%u), dispatch_s…`, `%s: Invalid exception vector type: %s (%u) (current_hop=%llu, di…`, `INVALID_VECTOR_TYPE`, +1 more |
| `0xfffffff0270e7f90` | `0xfffffff0270e82fc` | `10 → 10` | `1` | — |
| `0xfffffff0270e7fb8` | `0xfffffff0270e8324` | `7 → 7` | `1` | — |
| `0xfffffff0270e7fd4` | `0xfffffff0270e8340` | `9 → 9` | `1` | — |
| `0xfffffff0270e803c` | `0xfffffff0270e83a8` | `14 → 14` | `1` | — |
| `0xfffffff0270e8074` | `0xfffffff0270e83e0` | `7 → 7` | `1` | — |
| `0xfffffff0270e8090` | `0xfffffff0270e83fc` | `8 → 8` | `1` | — |
| `0xfffffff0270e80b0` | `0xfffffff0270e841c` | `9 → 9` | `1` | — |
| `0xfffffff0270e80d4` | `0xfffffff0270e8440` | `8 → 8` | `1` | — |
| `0xfffffff0270e80f4` | `0xfffffff0270e8460` | `7 → 7` | `1` | — |
| `0xfffffff0270e9cc4` | `0xfffffff0270ea030` | `24 → 24` | `1` | `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, ` Assertion failed: `, `/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E74787…` |
| `0xfffffff0270ea238` | `0xfffffff0270ea5a4` | `122 → 122` | `1` | `!sptm_add_overflow(count, offset, &total_count)`, `!sptm_add_overflow(page, count, &total_count)`, `!sptm_add_overflow(bitmap->last_page, 1, &total_count)`, `!sptm_add_overflow(next_free_in_bank, bitmap_count, &total_count…`, +6 more |
| `0xfffffff0270ea884` | `0xfffffff0270eabf0` | `92 → 92` | `1` | `(hib_ctx->page_list != NULL) && (hib_ctx->next_free_page != 0)`, `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, `Invalid bitmap page attempted to be allocated`, `hib_ctx->restore_slide != 0`, +4 more |
| `0xfffffff0270ea9f4` | `0xfffffff0270ead60` | `146 → 146` | `1` | `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, ` Assertion failed: `, `IS_PTE_INVALID(table_base[index + i])`, `level < LEAF_TABLE_LEVEL`, +7 more |
| `0xfffffff0270ed778` | `0xfffffff0270edae4` | `63 → 63` | `1` | `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, `memory region HMAC mismatch!`, `/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E74787…` |
| `0xfffffff0270f6550` | `0xfffffff0270f68bc` | `168 → 168` | `1` | `release_shared_root_pt`, `release_root_pt`, `release_user_root_pt`, `%s: rw_guard_release_shared: %p`, +7 more |
| `0xfffffff0270f7888` | `0xfffffff0270f7bf4` | `232 → 232` | `1` | `XNU_DEFAULT`, `sptm_guest_dispatch`, `%s: per-cpu last_avncr_paddr already set (%llx)`, `sptm.c`, +15 more |

<details>
<summary><i>View normalized instruction diffs (top 40 of 51)</i></summary>

##### `0xfffffff0270c98b0` → `0xfffffff0270c9a58` (730 → 839 instrs — refs: 't8110dart_read_dart_reg', '%s: dart %p (%s:%u): Invalid DART instance %u', 'down')
```diff
  0xfffffff0270c98ec: cmp w0, w9
- 0xfffffff0270c98f0: b.eq 0xfffffff0270ca2a4
+ 0xfffffff0270c9a98: b.eq 0xfffffff0270ca534
  0xfffffff0270c9908: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270c990c: cbz x8, 0xfffffff0270ca2e0
+ 0xfffffff0270c9ab4: cbz x8, 0xfffffff0270ca570
  0xfffffff0270c9938: cmp w10, #0x0
- 0xfffffff0270c993c: b.ne 0xfffffff0270ca3c4
+ 0xfffffff0270c9ae4: b.ne 0xfffffff0270ca6ac
  0xfffffff0270c9944: cmp w8, #0x3
- 0xfffffff0270c9948: b.ne 0xfffffff0270ca00c
+ 0xfffffff0270c9af0: b.ne 0xfffffff0270ca29c
  0xfffffff0270c994c: ldrb w8, [x19, #0xc0e]
- 0xfffffff0270c9950: tbnz w8, #0x0, 0xfffffff0270ca33c
+ 0xfffffff0270c9af8: tbnz w8, #0x0, 0xfffffff0270ca5bc
  0xfffffff0270c9954: ldr w8, [x19, #0xbbc]
- 0xfffffff0270c9958: cbz w8, 0xfffffff0270c9f6c
+ 0xfffffff0270c9b00: cbz w8, 0xfffffff0270ca1fc
  0xfffffff0270c996c: add x27, x19, #0x1e8
+ 0xfffffff0270c9b18: str w23, [sp, #0x48]
  0xfffffff0270c998c: cmp x20, x8
- 0xfffffff0270c9990: b.hs 0xfffffff0270c9f6c
+ 0xfffffff0270c9b3c: b.hs 0xfffffff0270ca1fc
  0xfffffff0270c9994: cmp w8, w20
- 0xfffffff0270c9998: b.ls 0xfffffff0270ca0bc
+ 0xfffffff0270c9b44: b.ls 0xfffffff0270ca34c
  0xfffffff0270c99a8: sub x9, x9, x20, lsl #3
- 0xfffffff0270c99ac: add x22, x24, x9
- 0xfffffff0270c99b0: eor x16, x24, x22
+ 0xfffffff0270c9b58: add x21, x24, x9
+ 0xfffffff0270c9b5c: eor x16, x24, x21
  0xfffffff0270c99b8: b.eq 0xfffffff0270c99c0
- 0xfffffff0270c99bc: movk x22, #0xc8a2, lsl #48
- 0xfffffff0270c99c0: ldr x10, [x22]
+ 0xfffffff0270c9b68: movk x21, #0xc8a2, lsl #48
+ 0xfffffff0270c9b6c: ldr x10, [x21]
  0xfffffff0270c99cc: dsb sy
- 0xfffffff0270c99d0: mrs x21, S3_6_C15_C11_1
- 0xfffffff0270c99d4: orr x21, x21, x21
- 0xfffffff0270c99d8: ldr x11, [x21, #0x1638]
+ 0xfffffff0270c9b7c: mrs x28, S3_6_C15_C11_1
+ 0xfffffff0270c9b80: orr x28, x28, x28
+ 0xfffffff0270c9b84: ldr x11, [x28, #0x1638]
  ... (16 changed ops total, truncated)
```
##### `0xfffffff0270c79a4` → `0xfffffff0270c79a4` (1636 → 1742 instrs — refs: 'state->power_state', 'dart_id', 't8110dart.c')
```diff
  0xfffffff0270c79dc: cmp w0, w8
- 0xfffffff0270c79e0: b.eq 0xfffffff0270c9194
+ 0xfffffff0270c79e0: b.eq 0xfffffff0270c9294
  0xfffffff0270c79ec: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270c79f0: cbz x8, 0xfffffff0270c91d4
+ 0xfffffff0270c79f0: cbz x8, 0xfffffff0270c92d4
  0xfffffff0270c7a1c: cmp w10, #0x0
- 0xfffffff0270c7a20: b.ne 0xfffffff0270c92e0
+ 0xfffffff0270c7a20: b.ne 0xfffffff0270c9414
  0xfffffff0270c7a88: ldrb w8, [x19, #0xbfc]
- 0xfffffff0270c7a8c: tbz w8, #0x0, 0xfffffff0270c8ab8
+ 0xfffffff0270c7a8c: tbz w8, #0x0, 0xfffffff0270c8bb8
  0xfffffff0270c7ad0: ldr x9, [x25]
- 0xfffffff0270c7ad4: cbz x9, 0xfffffff0270c8ba8
+ 0xfffffff0270c7ad4: cbz x9, 0xfffffff0270c8ca8
  0xfffffff0270c7c08: cmp x20, x8
- 0xfffffff0270c7c0c: b.hs 0xfffffff0270c8cfc
+ 0xfffffff0270c7c0c: b.hs 0xfffffff0270c8dfc
  0xfffffff0270c7c10: ldr x8, [x25]
- 0xfffffff0270c7c14: cbz x8, 0xfffffff0270c8ba8
+ 0xfffffff0270c7c14: cbz x8, 0xfffffff0270c8ca8
  0xfffffff0270c7c3c: ldr w8, [x19, #0xbbc]
- 0xfffffff0270c7c40: cbz w8, 0xfffffff0270c8ab0
+ 0xfffffff0270c7c40: cbz w8, 0xfffffff0270c8bb0
  0xfffffff0270c7c48: add x25, x19, #0x1e8
- 0xfffffff0270c7c4c: add x26, x19, #0x8
+ 0xfffffff0270c7c4c: add x24, x19, #0x8
  0xfffffff0270c7c58: stp x25, x8, [sp, #0x58]
- 0xfffffff0270c7c5c: mov w24, #0x1608
- 0xfffffff0270c7c60: mov w27, #0x8
- 0xfffffff0270c7c64: str x26, [sp, #0x50]
+ 0xfffffff0270c7c5c: mov w26, #0x8
+ 0xfffffff0270c7c60: str x24, [sp, #0x50]
  0xfffffff0270c7c78: cmp x20, x8
- 0xfffffff0270c7c7c: b.hs 0xfffffff0270c8ab0
+ 0xfffffff0270c7c78: b.hs 0xfffffff0270c8bb0
  0xfffffff0270c7c94: sub x8, x23, x20, lsl #3
- 0xfffffff0270c7c98: add x21, x26, x8
- 0xfffffff0270c7c9c: eor x16, x26, x21
+ 0xfffffff0270c7c94: add x21, x24, x8
+ 0xfffffff0270c7c98: eor x16, x24, x21
  ... (15 changed ops total, truncated)
```
##### `0xfffffff0270ce50c` → `0xfffffff0270ce868` (941 → 943 instrs — refs: '/chosen', 'debug-enabled', 'dart-clock-protection')
```diff
  0xfffffff0270cee3c: ldr x19, [x8, #0x658]
- 0xfffffff0270cee40: cbz x19, 0xfffffff0270cf1f0
+ 0xfffffff0270cf19c: cbz x19, 0xfffffff0270cf554
  0xfffffff0270cee64: cmp w0, #0x1
- 0xfffffff0270cee68: b.ne 0xfffffff0270cf218
+ 0xfffffff0270cf1c4: b.ne 0xfffffff0270cf57c
  0xfffffff0270ceea0: cmp w8, #0x3
- 0xfffffff0270ceea4: b.ls 0xfffffff0270cf250
+ 0xfffffff0270cf200: b.ls 0xfffffff0270cf5b4
  0xfffffff0270ceee4: cmp w0, #0x1
- 0xfffffff0270ceee8: b.ne 0xfffffff0270cf120
+ 0xfffffff0270cf244: b.ne 0xfffffff0270cf484
  0xfffffff0270cef1c: ldur w8, [x29, #-0x54]
- 0xfffffff0270cef20: cbz w8, 0xfffffff0270cf278
+ 0xfffffff0270cf27c: cbz w8, 0xfffffff0270cf5dc
  0xfffffff0270cef40: cmp w10, w11
- 0xfffffff0270cef44: b.ne 0xfffffff0270cf278
+ 0xfffffff0270cf2a0: b.ne 0xfffffff0270cf5dc
  0xfffffff0270cef50: cmp w8, #0x5
- 0xfffffff0270cef54: b.ls 0xfffffff0270cf2a0
+ 0xfffffff0270cf2b0: b.ls 0xfffffff0270cf604
  0xfffffff0270cef5c: cmp w8, w10
- 0xfffffff0270cef60: b.hs 0xfffffff0270cf2c8
+ 0xfffffff0270cf2bc: b.hs 0xfffffff0270cf62c
  0xfffffff0270cef70: ldr x8, [x21, #0x2b8]
- 0xfffffff0270cef74: cbz x8, 0xfffffff0270cf2f8
+ 0xfffffff0270cf2d0: cbz x8, 0xfffffff0270cf65c
  0xfffffff0270cef7c: cmp x9, #0x4, lsl #12
- 0xfffffff0270cef80: b.hi 0xfffffff0270cf2f8
+ 0xfffffff0270cf2dc: b.hi 0xfffffff0270cf65c
  0xfffffff0270cefc0: strb w8, [x9, #0x2d1]
- 0xfffffff0270cefc4: b 0xfffffff0270cf120
+ 0xfffffff0270cf320: b 0xfffffff0270cf484
  0xfffffff0270ceff0: cmp w8, #0x3
- 0xfffffff0270ceff4: b.ls 0xfffffff0270cf31c
+ 0xfffffff0270cf350: b.ls 0xfffffff0270cf680
  0xfffffff0270cf030: cmp w8, #0x8
- 0xfffffff0270cf034: b.ne 0xfffffff0270cf344
+ 0xfffffff0270cf390: b.ne 0xfffffff0270cf6a8
  0xfffffff0270cf074: cmp w0, #0x1
- 0xfffffff0270cf078: b.ne 0xfffffff0270cf120
+ 0xfffffff0270cf3d4: b.ne 0xfffffff0270cf484
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270cf3c0` → `0xfffffff0270cf724` (3376 → 3378 instrs — refs: 'dart-id', 'name', 'dart-sep')
```diff
  0xfffffff0270cf3f0: stur x8, [x29, #-0x60]
- 0xfffffff0270cf3f4: cbz x1, 0xfffffff0270d202c
+ 0xfffffff0270cf758: cbz x1, 0xfffffff0270d2398
  0xfffffff0270cf42c: cmp w0, #0x1
- 0xfffffff0270cf430: b.ne 0xfffffff0270d2048
+ 0xfffffff0270cf794: b.ne 0xfffffff0270d23b4
  0xfffffff0270cf438: cmp w8, #0x4
- 0xfffffff0270cf43c: b.ne 0xfffffff0270d2074
+ 0xfffffff0270cf7a0: b.ne 0xfffffff0270d23e0
  0xfffffff0270cf448: cmp w21, #0x100
- 0xfffffff0270cf44c: b.hs 0xfffffff0270d20a8
+ 0xfffffff0270cf7b0: b.hs 0xfffffff0270d2414
  0xfffffff0270cf45c: cmn w8, #0x1
- 0xfffffff0270cf460: b.ne 0xfffffff0270d20d8
+ 0xfffffff0270cf7c4: b.ne 0xfffffff0270d2444
  0xfffffff0270cf480: cmp w0, #0x1
- 0xfffffff0270cf484: b.ne 0xfffffff0270d2104
+ 0xfffffff0270cf7e8: b.ne 0xfffffff0270d2470
  0xfffffff0270cf4a0: ldr x9, [x11, #0x2b8]
- 0xfffffff0270cf4a4: cbz x9, 0xfffffff0270d2138
+ 0xfffffff0270cf808: cbz x9, 0xfffffff0270d24a4
  0xfffffff0270cf4b4: cmp x8, x10
- 0xfffffff0270cf4b8: b.lo 0xfffffff0270d2138
+ 0xfffffff0270cf81c: b.lo 0xfffffff0270d24a4
  0xfffffff0270cf5a4: ldrb w8, [x19, #0xc13]
- 0xfffffff0270cf5a8: tbnz w8, #0x0, 0xfffffff0270d23e4
+ 0xfffffff0270cf90c: tbnz w8, #0x0, 0xfffffff0270d2750
  0xfffffff0270cf5e0: cmn w0, #0x1
- 0xfffffff0270cf5e4: b.eq 0xfffffff0270d2130
+ 0xfffffff0270cf948: b.eq 0xfffffff0270d249c
  0xfffffff0270cf5ec: cmp w8, #0x4
- 0xfffffff0270cf5f0: b.ne 0xfffffff0270d1fcc
+ 0xfffffff0270cf954: b.ne 0xfffffff0270d2338
  0xfffffff0270cf670: ldrb w8, [x19, #0xbfb]
- 0xfffffff0270cf674: tbnz w8, #0x0, 0xfffffff0270d2430
+ 0xfffffff0270cf9d8: tbnz w8, #0x0, 0xfffffff0270d279c
  0xfffffff0270cf6e0: cmp w8, #0x10
- 0xfffffff0270cf6e4: b.ne 0xfffffff0270d2458
+ 0xfffffff0270cfa48: b.ne 0xfffffff0270d27c4
  0xfffffff0270cf770: cmp w8, #0x4
- 0xfffffff0270cf774: b.ne 0xfffffff0270d1fcc
+ 0xfffffff0270cfad8: b.ne 0xfffffff0270d2338
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270e8110` → `0xfffffff0270e847c` (1773 → 1773 instrs — refs: '/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4B', 'Could not find device tree in handoff region', '!(io_range->flags & HIB_PHYS_RANGE_FLAG_PROHIBITED)')
```diff
  0xfffffff0270e8308: adrp x0, 0xfffffff027016000
- 0xfffffff0270e830c: add x0, x0, #0xa67
+ 0xfffffff0270e8678: add x0, x0, #0xb1f
  0xfffffff0270e9a0c: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9a10: add x0, x0, #0xa67
+ 0xfffffff0270e9d7c: add x0, x0, #0xb1f
  0xfffffff0270e9b2c: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9b30: add x0, x0, #0xa67
+ 0xfffffff0270e9e9c: add x0, x0, #0xb1f
  0xfffffff0270e9b4c: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9b50: add x0, x0, #0xa67
+ 0xfffffff0270e9ebc: add x0, x0, #0xb1f
  0xfffffff0270e9b64: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9b68: add x0, x0, #0xa67
+ 0xfffffff0270e9ed4: add x0, x0, #0xb1f
  0xfffffff0270e9b80: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9b84: add x0, x0, #0xa67
+ 0xfffffff0270e9ef0: add x0, x0, #0xb1f
  0xfffffff0270e9ba0: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9ba4: add x0, x0, #0xa67
+ 0xfffffff0270e9f10: add x0, x0, #0xb1f
  0xfffffff0270e9bb8: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9bbc: add x0, x0, #0xa67
+ 0xfffffff0270e9f28: add x0, x0, #0xb1f
  0xfffffff0270e9bd4: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9bd8: add x0, x0, #0xa67
+ 0xfffffff0270e9f44: add x0, x0, #0xb1f
  0xfffffff0270e9bec: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9bf0: add x0, x0, #0xa67
+ 0xfffffff0270e9f5c: add x0, x0, #0xb1f
  0xfffffff0270e9c08: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9c0c: add x0, x0, #0xa67
+ 0xfffffff0270e9f78: add x0, x0, #0xb1f
  0xfffffff0270e9c20: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9c24: add x0, x0, #0xa67
+ 0xfffffff0270e9f90: add x0, x0, #0xb1f
  0xfffffff0270e9c38: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9c3c: add x0, x0, #0xa67
+ 0xfffffff0270e9fa8: add x0, x0, #0xb1f
  0xfffffff0270e9c54: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9c58: add x0, x0, #0xa67
+ 0xfffffff0270e9fc4: add x0, x0, #0xb1f
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270eae94` → `0xfffffff0270eb200` (2283 → 2283 instrs — refs: 'key-sptm-ctrr', 'key-xnu-ctrr', 'key-exclave-original')
```diff
  0xfffffff0270ec5c8: adrp x0, 0xfffffff027016000
- 0xfffffff0270ec5cc: add x0, x0, #0xa67
+ 0xfffffff0270ec938: add x0, x0, #0xb1f
  0xfffffff0270ec600: adrp x0, 0xfffffff027016000
- 0xfffffff0270ec604: add x0, x0, #0xa67
+ 0xfffffff0270ec970: add x0, x0, #0xb1f
  0xfffffff0270ec648: adrp x0, 0xfffffff027016000
- 0xfffffff0270ec64c: add x0, x0, #0xa67
+ 0xfffffff0270ec9b8: add x0, x0, #0xb1f
  0xfffffff0270ecfbc: adrp x0, 0xfffffff027016000
- 0xfffffff0270ecfc0: add x0, x0, #0xa67
+ 0xfffffff0270ed32c: add x0, x0, #0xb1f
  0xfffffff0270ecff4: adrp x0, 0xfffffff027016000
- 0xfffffff0270ecff8: add x0, x0, #0xa67
+ 0xfffffff0270ed364: add x0, x0, #0xb1f
  0xfffffff0270ed02c: adrp x0, 0xfffffff027016000
- 0xfffffff0270ed030: add x0, x0, #0xa67
+ 0xfffffff0270ed39c: add x0, x0, #0xb1f
  0xfffffff0270ed064: adrp x0, 0xfffffff027016000
- 0xfffffff0270ed068: add x0, x0, #0xa67
+ 0xfffffff0270ed3d4: add x0, x0, #0xb1f
  0xfffffff0270ed0b0: adrp x0, 0xfffffff027016000
- 0xfffffff0270ed0b4: add x0, x0, #0xa67
+ 0xfffffff0270ed420: add x0, x0, #0xb1f
  0xfffffff0270ed15c: adrp x0, 0xfffffff027016000
- 0xfffffff0270ed160: add x0, x0, #0xa67
+ 0xfffffff0270ed4cc: add x0, x0, #0xb1f
```
##### `0xfffffff0270dbf50` → `0xfffffff0270dc2bc` (3481 → 3481 instrs — refs: '/', '/defaults', 'pmap-io-ranges')
```diff
  0xfffffff0270dd8f4: adrp x0, 0xfffffff027007000
- 0xfffffff0270dd8f8: add x0, x0, #0xbe6
+ 0xfffffff0270ddc64: add x0, x0, #0xbe6
  0xfffffff0270ddda4: adrp x0, 0xfffffff027007000
- 0xfffffff0270ddda8: add x0, x0, #0xbe6
+ 0xfffffff0270de114: add x0, x0, #0xbe6
  0xfffffff0270df50c: adrp x0, 0xfffffff027007000
- 0xfffffff0270df510: add x0, x0, #0xbe6
+ 0xfffffff0270df87c: add x0, x0, #0xbe6
  0xfffffff0270df528: adrp x0, 0xfffffff027007000
- 0xfffffff0270df52c: add x0, x0, #0xbe6
+ 0xfffffff0270df898: add x0, x0, #0xbe6
  0xfffffff0270df544: adrp x0, 0xfffffff027007000
- 0xfffffff0270df548: add x0, x0, #0xbe6
+ 0xfffffff0270df8b4: add x0, x0, #0xbe6
  0xfffffff0270df598: adrp x0, 0xfffffff027007000
- 0xfffffff0270df59c: add x0, x0, #0xbe6
+ 0xfffffff0270df908: add x0, x0, #0xbe6
```
##### `0xfffffff0270c9434` → `0xfffffff0270c95dc` (97 → 97 instrs — refs: 't8110dart_set_ps_wr_dis', '/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4B', '%s: dart %s:%s:%d: Failed to set WR_DIS bit')
```diff
  0xfffffff0270c94dc: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c94e0: add x10, x10, #0x47e
+ 0xfffffff0270c9688: add x10, x10, #0x47e
  0xfffffff0270c951c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c9520: add x10, x10, #0x47e
+ 0xfffffff0270c96c8: add x10, x10, #0x47e
  0xfffffff0270c9548: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c954c: add x10, x10, #0x47e
+ 0xfffffff0270c96f4: add x10, x10, #0x47e
  0xfffffff0270c959c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c95a0: add x10, x10, #0x47e
+ 0xfffffff0270c9748: add x10, x10, #0x47e
```
##### `0xfffffff0270b84d0` → `0xfffffff0270b84d0` (67 → 67 instrs — refs: 'chosen/hibernation', '/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4B', 'chosen/hibernation node not found in DT for key')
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
##### `0xfffffff0270e7bb4` → `0xfffffff0270e7f20` (23 → 23 instrs)
```diff
  0xfffffff0270e7bcc: mov x1, #0x0
- 0xfffffff0270e7bd0: adr x30, 0xfffffff0270e7bd8
+ 0xfffffff0270e7f3c: adr x30, 0xfffffff0270e7f44
  0xfffffff0270e7be4: mov x1, #0x0
- 0xfffffff0270e7be8: adr x30, 0xfffffff0270e7bf0
+ 0xfffffff0270e7f54: adr x30, 0xfffffff0270e7f5c
  0xfffffff0270e7c00: mov x1, #0x0
- 0xfffffff0270e7c04: adr x30, 0xfffffff0270e7c0c
+ 0xfffffff0270e7f70: adr x30, 0xfffffff0270e7f78
```
##### `0xfffffff0270b918c` → `0xfffffff0270b918c` (378 → 378 instrs — refs: '/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4B', 'key is all-zero', 'key not found in DT')
```diff
  0xfffffff0270b91ec: adrp x0, 0xfffffff027007000
- 0xfffffff0270b91f0: add x0, x0, #0xbe6
+ 0xfffffff0270b91f0: add x0, x0, #0xbe6
  0xfffffff0270b975c: adrp x0, 0xfffffff027007000
- 0xfffffff0270b9760: add x0, x0, #0xbe6
+ 0xfffffff0270b9760: add x0, x0, #0xbe6
```
##### `0xfffffff0270c3cd0` → `0xfffffff0270c3cd0` (334 → 334 instrs — refs: 't8110dart_write_dart_reg', '%s: dart %p (%s:%u): Invalid DART instance %u', 'pio_write_verify_llc_err_inf_nrec')
```diff
  0xfffffff0270c3e18: ldrb w11, [x19, #0xbf8]
- 0xfffffff0270c3e1c: cmp w11, #0x3
- 0xfffffff0270c3e20: b.ne 0xfffffff0270c4064
+ 0xfffffff0270c3e1c: cmp w11, #0x2
+ 0xfffffff0270c3e20: b.eq 0xfffffff0270c4064
```
##### `0xfffffff0270d2880` → `0xfffffff0270d2bec` (41 → 41 instrs — refs: 'state', 'dart_assert_prop_size', '/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4B')
```diff
  0xfffffff0270d28bc: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d28c0: add x10, x10, #0x47e
+ 0xfffffff0270d2c2c: add x10, x10, #0x47e
  0xfffffff0270d2908: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d290c: add x10, x10, #0x47e
+ 0xfffffff0270d2c78: add x10, x10, #0x47e
```
##### `0xfffffff0270b5f6c` → `0xfffffff0270b5f6c` (84 → 84 instrs — refs: 'SPTM-820.40.24|2026-10-03:14:50:35.671934|', 'SPTM-820.40.24|2026-10-03:20:11:40.632663|')
```diff
  0xfffffff0270b60ac: adrp x8, 0xfffffff02701a000
- 0xfffffff0270b60b0: add x8, x8, #0xb7
+ 0xfffffff0270b60b0: add x8, x8, #0x16f
```
##### `0xfffffff0270c3760` → `0xfffffff0270c3760` (59 → 59 instrs — refs: 'state', 't8110dart_write_dart_reg', '/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4B')
```diff
  0xfffffff0270c37d4: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c37d8: add x10, x10, #0x47e
+ 0xfffffff0270c37d8: add x10, x10, #0x47e
```
##### `0xfffffff0270c4208` → `0xfffffff0270c4208` (147 → 147 instrs — refs: 't8110dart_read_dart_reg', '%s: dart %p (%s:%u): Invalid DART instance %u', 'state')
```diff
  0xfffffff0270c4384: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c4388: add x10, x10, #0x47e
+ 0xfffffff0270c4388: add x10, x10, #0x47e
```
##### `0xfffffff0270c5e14` → `0xfffffff0270c5e14` (17 → 17 instrs — refs: 'state', 't8110dart_sid_is_valid', '/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4B')
```diff
  0xfffffff0270c5e38: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c5e3c: add x10, x10, #0x47e
+ 0xfffffff0270c5e3c: add x10, x10, #0x47e
```
##### `0xfffffff0270c5e88` → `0xfffffff0270c5e88` (17 → 17 instrs — refs: 'state', 't8110dart_sid_is_valid_apf_remap', '/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4B')
```diff
  0xfffffff0270c5eac: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c5eb0: add x10, x10, #0x47e
+ 0xfffffff0270c5eb0: add x10, x10, #0x47e
```
##### `0xfffffff0270c7774` → `0xfffffff0270c7774` (71 → 71 instrs — refs: 'state', 't8110dart_verify_bypass', '/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4B')
```diff
  0xfffffff0270c7820: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c7824: add x10, x10, #0x47e
+ 0xfffffff0270c7824: add x10, x10, #0x47e
```
##### `0xfffffff0270c7890` → `0xfffffff0270c7890` (69 → 69 instrs — refs: 'state', 't8110dart_read_dapf_reg', '/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4B')
```diff
  0xfffffff0270c7904: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c7908: add x10, x10, #0x47e
+ 0xfffffff0270c7908: add x10, x10, #0x47e
```
##### `0xfffffff0270c9334` → `0xfffffff0270c94dc` (64 → 64 instrs — refs: 'state', 't8110dart_write_piogw_reg', '%s: dart %p (%s:%u): Invalid PIOGW instance %u')
```diff
  0xfffffff0270c93e8: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c93ec: add x10, x10, #0x47e
+ 0xfffffff0270c9594: add x10, x10, #0x47e
```
##### `0xfffffff0270c95b8` → `0xfffffff0270c9760` (64 → 64 instrs — refs: 'state', 't8110dart_write_gapf_reg', '%s: dart %p (%s:%u): Invalid GAPF instance %u')
```diff
  0xfffffff0270c966c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c9670: add x10, x10, #0x47e
+ 0xfffffff0270c9818: add x10, x10, #0x47e
```
##### `0xfffffff0270c96b8` → `0xfffffff0270c9860` (72 → 72 instrs — refs: 'state', 't8110dart_write_dapf_reg', '/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4B')
```diff
  0xfffffff0270c9738: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c973c: add x10, x10, #0x47e
+ 0xfffffff0270c98e4: add x10, x10, #0x47e
```
##### `0xfffffff0270c97d8` → `0xfffffff0270c9980` (54 → 54 instrs — refs: 'state', 't8110dart_read_dart_reg', '/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4B')
```diff
  0xfffffff0270c9838: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c983c: add x10, x10, #0x47e
+ 0xfffffff0270c99e4: add x10, x10, #0x47e
```
##### `0xfffffff0270cac88` → `0xfffffff0270cafe4` (243 → 243 instrs — refs: 'level', 'tte->raw', 't8110dart.c')
```diff
  0xfffffff0270caf94: adrp x10, 0xfffffff02700b000
- 0xfffffff0270caf98: add x10, x10, #0x47e
+ 0xfffffff0270cb2f4: add x10, x10, #0x47e
```
##### `0xfffffff0270cb054` → `0xfffffff0270cb3b0` (249 → 249 instrs — refs: 't8110dart_invalidate_tlb_by_dva', 'state', 't8110dart_invalidate_tlb')
```diff
  0xfffffff0270cb290: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cb294: add x10, x10, #0x47e
+ 0xfffffff0270cb5f0: add x10, x10, #0x47e
```
##### `0xfffffff0270cce64` → `0xfffffff0270cd1c0` (265 → 265 instrs — refs: 't8110dart_verify_sid_config', '%s: dart %p (%s:%u): DART instance %u: SID_CONFIG[%u] 0x%08x', 't8110dart_write_dart_reg')
```diff
  0xfffffff0270cd134: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cd138: add x10, x10, #0x47e
+ 0xfffffff0270cd494: add x10, x10, #0x47e
```
##### `0xfffffff0270ce278` → `0xfffffff0270ce5d4` (165 → 165 instrs — refs: 't8110dart.c', 't8110dart_retype_in', '%s(%s:%d) - new_type(%s)\n')
```diff
  0xfffffff0270ce4e0: adrp x10, 0xfffffff02700b000
- 0xfffffff0270ce4e4: add x10, x10, #0x47e
+ 0xfffffff0270ce840: add x10, x10, #0x47e
```
##### `0xfffffff0270d2a50` → `0xfffffff0270d2dbc` (720 → 720 instrs — refs: 'apf-bypass', '%s-%d', 'vm-base')
```diff
  0xfffffff0270d327c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d3280: add x10, x10, #0x47e
+ 0xfffffff0270d35ec: add x10, x10, #0x47e
```
##### `0xfffffff0270e66d0` → `0xfffffff0270e6a3c` (371 → 371 instrs — refs: 'dispatch.c', 'dispatch_state_machine', '%s(%s:%d) - txm_stack(%#llx), phys_type(%u), domain(%s), tab')
```diff
  0xfffffff0270e6c8c: mov w17, #0xd7e1
- 0xfffffff0270e6c90: adr x30, 0xfffffff0270e6c98
+ 0xfffffff0270e6ffc: adr x30, 0xfffffff0270e7004
```
##### `0xfffffff0270e6c9c` → `0xfffffff0270e7008` (38 → 38 instrs — refs: 'handle_exception_action', '%s: xnu_exc_return_handler not registered', '%s: vector_type not valid')
```diff
  0xfffffff0270e6d24: mov x1, x9
- 0xfffffff0270e6d28: adr x30, 0xfffffff0270e6d30
+ 0xfffffff0270e7094: adr x30, 0xfffffff0270e709c
```
##### `0xfffffff0270e714c` → `0xfffffff0270e74b8` (106 → 106 instrs — refs: 'dispatch.c', 'dispatch_cmd_call_from_xnu_handler', '%s(%s:%d) - caller_domain(%s), domain_id(%u), table(%s), end')
```diff
  0xfffffff0270e72e4: mov x1, x9
- 0xfffffff0270e72e8: adr x30, 0xfffffff0270e72f0
+ 0xfffffff0270e7654: adr x30, 0xfffffff0270e765c
```
##### `0xfffffff0270e72f4` → `0xfffffff0270e7660` (17 → 17 instrs)
```diff
  0xfffffff0270e7328: mov x1, x8
- 0xfffffff0270e732c: adr x30, 0xfffffff0270e7334
+ 0xfffffff0270e7698: adr x30, 0xfffffff0270e76a0
```
##### `0xfffffff0270e78bc` → `0xfffffff0270e7c28` (178 → 178 instrs — refs: 'get_callee_state', '%s: [SPTM Dispatch] Invalid hop count in get_callee_state. h', 'dispatch_cmd_handler')
```diff
  0xfffffff0270e7b74: mov x1, #0x0
- 0xfffffff0270e7b78: adr x30, 0xfffffff0270e7b80
+ 0xfffffff0270e7ee4: adr x30, 0xfffffff0270e7eec
```
##### `0xfffffff0270e7c10` → `0xfffffff0270e7f7c` (82 → 82 instrs — refs: 'dispatch_cmd_exception_saved_from_sk', '%s: Unexpected current_hop %llu (vector_type=%s (%u), dispat', '%s: Invalid exception vector type: %s (%u) (current_hop=%llu')
```diff
  0xfffffff0270e7d48: mov x1, x9
- 0xfffffff0270e7d4c: adr x30, 0xfffffff0270e7d54
+ 0xfffffff0270e80b8: adr x30, 0xfffffff0270e80c0
```
##### `0xfffffff0270e7f90` → `0xfffffff0270e82fc` (10 → 10 instrs)
```diff
  0xfffffff0270e7fa8: mov x1, #0x0
- 0xfffffff0270e7fac: adr x30, 0xfffffff0270e7fb4
+ 0xfffffff0270e8318: adr x30, 0xfffffff0270e8320
```
##### `0xfffffff0270e7fb8` → `0xfffffff0270e8324` (7 → 7 instrs)
```diff
  0xfffffff0270e7fc4: mov x1, x8
- 0xfffffff0270e7fc8: adr x30, 0xfffffff0270e7fd0
+ 0xfffffff0270e8334: adr x30, 0xfffffff0270e833c
```
##### `0xfffffff0270e7fd4` → `0xfffffff0270e8340` (9 → 9 instrs)
```diff
  0xfffffff0270e7fe8: mov x1, #0x1
- 0xfffffff0270e7fec: adr x30, 0xfffffff0270e7ff4
+ 0xfffffff0270e8358: adr x30, 0xfffffff0270e8360
```
##### `0xfffffff0270e803c` → `0xfffffff0270e83a8` (14 → 14 instrs)
```diff
  0xfffffff0270e8064: mov x1, x19
- 0xfffffff0270e8068: adr x30, 0xfffffff0270e8070
+ 0xfffffff0270e83d4: adr x30, 0xfffffff0270e83dc
```
##### `0xfffffff0270e8074` → `0xfffffff0270e83e0` (7 → 7 instrs)
```diff
  0xfffffff0270e8080: mov x1, x8
- 0xfffffff0270e8084: adr x30, 0xfffffff0270e808c
+ 0xfffffff0270e83f0: adr x30, 0xfffffff0270e83f8
```
</details>
