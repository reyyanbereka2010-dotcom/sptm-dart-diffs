# SPTM High-Level Diff: 27.2 beta 4 (24B5110a) → 27.2 RC (24B115)

| Property | Old | New |
| :--- | :--- | :--- |
| **Binary Name** | `sptm.t8110.release` | `sptm.t8110.release` |
| **UUID** | `7012DC6E-7ED7-3D4B-B387-3ED66C83DF4F` | `D7CE35B7-C651-3B77-A017-1CA621CC00FA` |
| **File Size** | `1,212,448` B | `1,212,448` B |
| **Semantic Strings** | `2472` | `2475` (+4 / -1) |

## Segment & Section Deltas

| Section | Old Size | New Size | Delta |
| :--- | ---: | ---: | ---: |
| `__TEXT.__cstring` | `0x151be` (86462) | `0x15276` (86646) | `+184` |
| `__TEXT.__const` | `0xa74` (2676) | `0xa74` (2676) | `0` |
| `__TEXT.__binname` | `0x40` (64) | `0x40` (64) | `0` |
| `__TEXT.__chain_starts` | `0x14` (20) | `0x14` (20) | `0` |
| `__DATA_CONST.__const` | `0x7b00` (31488) | `0x7b00` (31488) | `0` |
| `__LATE_CONST.__late_const` | `0x70840` (460864) | `0x70840` (460864) | `0` |
| `__TEXT_EXEC.__text` | `0x5c628` (378408) | `0x5c968` (379240) | `+832` |
| `__TEXT_EXEC.__exc` | `0x2000` (8192) | `0x2000` (8192) | `0` |
| `__LAST.__pinst` | `0xc` (12) | `0xc` (12) | `0` |
| `__DATA.__data` | `0xf` (15) | `0xf` (15) | `0` |
| `__DATA.__auth_ptr` | `0x18` (24) | `0x18` (24) | `0` |
| `__DATA.__bss` | `0x5fa8` (24488) | `0x5fa8` (24488) | `0` |
| `__DATA.__common` | `0xb488` (46216) | `0xb488` (46216) | `0` |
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

- **Functions**: `634` → `634` (`identical=585`, `changed=49`, `added=0`, `removed=0`)

#### Changed Functions

| Old VA | New VA | Instrs (Old → New) | Changed Ops | Referenced Strings |
| :--- | :--- | :---: | ---: | :--- |
| `0xfffffff0270c5358` | `0xfffffff0270c5358` | `1411 → 1504` | `18` | `state->power_state`, `dart_id`, `t8110dart.c`, `sptm_t8110dart_powerup`, +64 more |
| `0xfffffff0270c6c50` | `0xfffffff0270c6dc4` | `681 → 792` | `15` | `t8110dart_read_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `down`, `sptm_t8110dart_disable_clock_protection`, +38 more |
| `0xfffffff0270cb6f0` | `0xfffffff0270cba20` | `941 → 943` | `14` | `/chosen`, `debug-enabled`, `dart-clock-protection`, `dart-ps-wr-dis-entries`, +19 more |
| `0xfffffff0270cc5a4` | `0xfffffff0270cc8dc` | `3376 → 3378` | `14` | `dart-id`, `name`, `dart-sep`, `txm-secure-channel-base`, +167 more |
| `0xfffffff0270e40c4` | `0xfffffff0270e4404` | `1773 → 1773` | `14` | `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, `Could not find device tree in handoff region`, `!(io_range->flags & HIB_PHYS_RANGE_FLAG_PROHIBITED)`, `chosen/memory-map`, +54 more |
| `0xfffffff0270e6e48` | `0xfffffff0270e7188` | `2219 → 2219` | `10` | `key-sptm-ctrr`, `key-xnu-ctrr`, `key-exclave-original`, `key-exclave`, +37 more |
| `0xfffffff0270d8f78` | `0xfffffff0270d92b8` | `3344 → 3344` | `6` | `/`, `/defaults`, `pmap-io-ranges`, `dynamic iboot`, +93 more |
| `0xfffffff0270c6964` | `0xfffffff0270c6ad8` | `80 → 80` | `4` | `t8110dart_set_ps_wr_dis`, `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, `%s: dart %s:%s:%d: Failed to set WR_DIS bit`, `dart_ps_wr_dis_map`, +4 more |
| `0xfffffff0270b8058` | `0xfffffff0270b8058` | `67 → 67` | `3` | `chosen/hibernation`, `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, `chosen/hibernation node not found in DT for key`, `key has unexpected size`, +2 more |
| `0xfffffff0270e3c00` | `0xfffffff0270e3f40` | `23 → 23` | `3` | — |
| `0xfffffff0270b8d14` | `0xfffffff0270b8d14` | `378 → 378` | `2` | `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, `key is all-zero`, `key not found in DT`, `/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E74787…` |
| `0xfffffff0270c1c64` | `0xfffffff0270c1c64` | `211 → 211` | `2` | `t8110dart_write_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `t8110dart_tlbi_start`, `%s: dart %p (%s:%u): Unsupported TLB operation %#x\n` |
| `0xfffffff0270cfa64` | `0xfffffff0270cfda4` | `41 → 41` | `2` | `state`, `dart_assert_prop_size`, `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, `%s: dart %s:%s:%d: %s == NULL`, +3 more |
| `0xfffffff0270b4a08` | `0xfffffff0270b4a08` | `122 → 122` | `1` | `SPTM-820.40.24\|2026-10-03:14:50:35.671934\|`, `SPTM-820.40.24\|2026-10-03:20:11:40.632663\|` |
| `0xfffffff0270b4dd4` | `0xfffffff0270b4dd4` | `434 → 434` | `1` | `TXM-ro`, `BootKC-ro`, `BootKC-le`, `AuxKC-rw`, +7 more |
| `0xfffffff0270c1fb0` | `0xfffffff0270c1fb0` | `147 → 147` | `1` | `t8110dart_read_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `state`, `t8110dart_poll`, +6 more |
| `0xfffffff0270c2260` | `0xfffffff0270c2260` | `40 → 40` | `1` | `state`, `t8110dart_write_dart_reg`, `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, `%s: dart %s:%s:%d: %s == NULL`, +2 more |
| `0xfffffff0270c3844` | `0xfffffff0270c3844` | `17 → 17` | `1` | `state`, `t8110dart_sid_is_valid`, `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, `%s: dart %s:%s:%d: %s == NULL`, +1 more |
| `0xfffffff0270c38b8` | `0xfffffff0270c38b8` | `17 → 17` | `1` | `state`, `t8110dart_sid_is_valid_apf_remap`, `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, `%s: dart %s:%s:%d: %s == NULL`, +1 more |
| `0xfffffff0270c5128` | `0xfffffff0270c5128` | `71 → 71` | `1` | `state`, `t8110dart_verify_bypass`, `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, `%s: dart %s:%s:%d: %s == NULL`, +4 more |
| `0xfffffff0270c5244` | `0xfffffff0270c5244` | `69 → 69` | `1` | `state`, `t8110dart_read_dapf_reg`, `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, `%s: dart %s:%s:%d: %s == NULL`, +5 more |
| `0xfffffff0270c6aa4` | `0xfffffff0270c6c18` | `53 → 53` | `1` | `state`, `t8110dart_write_dapf_reg`, `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, `%s: dart %s:%s:%d: %s == NULL`, +3 more |
| `0xfffffff0270c6b78` | `0xfffffff0270c6cec` | `54 → 54` | `1` | `state`, `t8110dart_read_dart_reg`, `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, `%s: dart %s:%s:%d: %s == NULL`, +4 more |
| `0xfffffff0270c7f4c` | `0xfffffff0270c827c` | `243 → 243` | `1` | `level`, `tte->raw`, `t8110dart.c`, `t8110dart_walk_tables`, +7 more |
| `0xfffffff0270c8318` | `0xfffffff0270c8648` | `241 → 241` | `1` | `t8110dart_invalidate_tlb_by_dva`, `state`, `t8110dart_invalidate_tlb`, `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, +13 more |
| `0xfffffff0270ca0e8` | `0xfffffff0270ca418` | `242 → 242` | `1` | `t8110dart_verify_sid_config`, `%s: dart %p (%s:%u): DART instance %u: SID_CONFIG[%u] 0x%08x doe…`, `t8110dart_write_dart_reg`, `t8110dart_read_dart_reg`, +17 more |
| `0xfffffff0270cb45c` | `0xfffffff0270cb78c` | `165 → 165` | `1` | `t8110dart.c`, `t8110dart_retype_in`, `%s(%s:%d) - new_type(%s)\n`, `dart_id`, +10 more |
| `0xfffffff0270cfc34` | `0xfffffff0270cff74` | `720 → 720` | `1` | `apf-bypass`, `%s-%d`, `vm-base`, `vm-size`, +33 more |
| `0xfffffff0270e2814` | `0xfffffff0270e2b54` | `369 → 369` | `1` | `dispatch.c`, `dispatch_state_machine`, `%s(%s:%d) - txm_stack(%#llx), phys_type(%u), domain(%s), table(%…`, `INVALID_DISPATCH_STATE`, +20 more |
| `0xfffffff0270e2dd8` | `0xfffffff0270e3118` | `36 → 36` | `1` | `handle_exception_action`, `%s: xnu_exc_return_handler not registered`, `%s: vector_type not valid` |
| `0xfffffff0270e327c` | `0xfffffff0270e35bc` | `104 → 104` | `1` | `dispatch.c`, `dispatch_cmd_call_from_xnu_handler`, `%s(%s:%d) - caller_domain(%s), domain_id(%u), table(%s), endpoin…`, `SPTM_DISPATCH_TABLE_XNU_BOOTSTRAP`, +2 more |
| `0xfffffff0270e341c` | `0xfffffff0270e375c` | `15 → 15` | `1` | — |
| `0xfffffff0270e3910` | `0xfffffff0270e3c50` | `176 → 176` | `1` | `get_callee_state`, `%s: [SPTM Dispatch] Invalid hop count in get_callee_state. hop_c…`, `dispatch_cmd_handler`, `%s: Invalid calling_exec_mode %u`, +4 more |
| `0xfffffff0270e3c5c` | `0xfffffff0270e3f9c` | `82 → 82` | `1` | `dispatch_cmd_exception_saved_from_sk`, `%s: Unexpected current_hop %llu (vector_type=%s (%u), dispatch_s…`, `%s: Invalid exception vector type: %s (%u) (current_hop=%llu, di…`, `INVALID_VECTOR_TYPE`, +1 more |
| `0xfffffff0270e3f44` | `0xfffffff0270e4284` | `10 → 10` | `1` | — |
| `0xfffffff0270e3f6c` | `0xfffffff0270e42ac` | `7 → 7` | `1` | — |
| `0xfffffff0270e3f88` | `0xfffffff0270e42c8` | `9 → 9` | `1` | — |
| `0xfffffff0270e3ff0` | `0xfffffff0270e4330` | `14 → 14` | `1` | — |
| `0xfffffff0270e4028` | `0xfffffff0270e4368` | `7 → 7` | `1` | — |
| `0xfffffff0270e4044` | `0xfffffff0270e4384` | `8 → 8` | `1` | — |
| `0xfffffff0270e4064` | `0xfffffff0270e43a4` | `9 → 9` | `1` | — |
| `0xfffffff0270e4088` | `0xfffffff0270e43c8` | `8 → 8` | `1` | — |
| `0xfffffff0270e40a8` | `0xfffffff0270e43e8` | `7 → 7` | `1` | — |
| `0xfffffff0270e5c78` | `0xfffffff0270e5fb8` | `24 → 24` | `1` | `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, ` Assertion failed: `, `/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E74787…` |
| `0xfffffff0270e61ec` | `0xfffffff0270e652c` | `122 → 122` | `1` | `!sptm_add_overflow(count, offset, &total_count)`, `!sptm_add_overflow(page, count, &total_count)`, `!sptm_add_overflow(bitmap->last_page, 1, &total_count)`, `!sptm_add_overflow(next_free_in_bank, bitmap_count, &total_count…`, +6 more |
| `0xfffffff0270e6838` | `0xfffffff0270e6b78` | `92 → 92` | `1` | `(hib_ctx->page_list != NULL) && (hib_ctx->next_free_page != 0)`, `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, `Invalid bitmap page attempted to be allocated`, `hib_ctx->restore_slide != 0`, +4 more |
| `0xfffffff0270e69a8` | `0xfffffff0270e6ce8` | `146 → 146` | `1` | `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, ` Assertion failed: `, `IS_PTE_INVALID(table_base[index + i])`, `level < LEAF_TABLE_LEVEL`, +7 more |
| `0xfffffff0270f209c` | `0xfffffff0270f23dc` | `168 → 168` | `1` | `release_shared_root_pt`, `release_root_pt`, `release_user_root_pt`, `%s: rw_guard_release_shared: %p`, +7 more |
| `0xfffffff0270f3458` | `0xfffffff0270f3798` | `232 → 232` | `1` | `XNU_DEFAULT`, `sptm_guest_dispatch`, `%s: per-cpu last_avncr_paddr already set (%llx)`, `sptm.c`, +15 more |

<details>
<summary><i>View normalized instruction diffs (top 40 of 49)</i></summary>

##### `0xfffffff0270c5358` → `0xfffffff0270c5358` (1411 → 1504 instrs — refs: 'state->power_state', 'dart_id', 't8110dart.c')
```diff
  0xfffffff0270c5390: cmp w0, w8
- 0xfffffff0270c5394: b.eq 0xfffffff0270c67cc
+ 0xfffffff0270c5394: b.eq 0xfffffff0270c6898
  0xfffffff0270c53a0: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270c53a4: cbz x8, 0xfffffff0270c680c
+ 0xfffffff0270c53a4: cbz x8, 0xfffffff0270c68d8
  0xfffffff0270c53cc: cmp w10, #0x0
- 0xfffffff0270c53d0: b.ne 0xfffffff0270c6910
+ 0xfffffff0270c53d0: b.ne 0xfffffff0270c6a10
  0xfffffff0270c5438: ldrb w8, [x19, #0xbfc]
- 0xfffffff0270c543c: tbz w8, #0x0, 0xfffffff0270c6264
+ 0xfffffff0270c543c: tbz w8, #0x0, 0xfffffff0270c6330
  0xfffffff0270c5470: mov w1, #0x6
- 0xfffffff0270c5474: b 0xfffffff0270c5484
+ 0xfffffff0270c5474: b 0xfffffff0270c54a0
+ 0xfffffff0270c5478: ldr w16, [x19, #0xbc8]
+ 0xfffffff0270c547c: cmp x8, x16
+ 0xfffffff0270c5480: b.hs 0xfffffff0270c65b4
+ 0xfffffff0270c5484: ldr w16, [x2, #0x4]
+ 0xfffffff0270c5488: orr w16, w16, #0x1
+ 0xfffffff0270c548c: str w16, [x2, #0x4]
+ 0xfffffff0270c5490: ldr w16, [x19, #0xbc8]
  0xfffffff0270c547c: cmp x8, x16
- 0xfffffff0270c5480: b.hs 0xfffffff0270c55b8
+ 0xfffffff0270c549c: b.hs 0xfffffff0270c55b8
  0xfffffff0270c5488: ldr x2, [x9, x2]
- 0xfffffff0270c548c: cbz x2, 0xfffffff0270c63e0
+ 0xfffffff0270c54a8: cbz x2, 0xfffffff0270c64ac
  0xfffffff0270c54a8: cmp x8, x16
- 0xfffffff0270c54ac: b.hs 0xfffffff0270c63d4
+ 0xfffffff0270c54c8: b.hs 0xfffffff0270c6480
  0xfffffff0270c54b8: cmp x8, x16
- 0xfffffff0270c54bc: b.hs 0xfffffff0270c63d4
+ 0xfffffff0270c54d8: b.hs 0xfffffff0270c6480
  0xfffffff0270c54c8: cmp x8, x16
- 0xfffffff0270c54cc: b.hs 0xfffffff0270c63d4
+ 0xfffffff0270c54e8: b.hs 0xfffffff0270c6480
  0xfffffff0270c54d8: cmp x8, x16
- 0xfffffff0270c54dc: b.hs 0xfffffff0270c63d4
+ 0xfffffff0270c54f8: b.hs 0xfffffff0270c6480
  ... (18 changed ops total, truncated)
```
##### `0xfffffff0270c6c50` → `0xfffffff0270c6dc4` (681 → 792 instrs — refs: 't8110dart_read_dart_reg', '%s: dart %p (%s:%u): Invalid DART instance %u', 'down')
```diff
  0xfffffff0270c6c8c: cmp w0, w9
- 0xfffffff0270c6c90: b.eq 0xfffffff0270c7588
+ 0xfffffff0270c6e04: b.eq 0xfffffff0270c77f0
  0xfffffff0270c6ca8: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270c6cac: cbz x8, 0xfffffff0270c75c4
+ 0xfffffff0270c6e20: cbz x8, 0xfffffff0270c782c
  0xfffffff0270c6cd4: cmp w10, #0x0
- 0xfffffff0270c6cd8: b.ne 0xfffffff0270c76a0
+ 0xfffffff0270c6e4c: b.ne 0xfffffff0270c7960
  0xfffffff0270c6ce0: cmp w8, #0x3
- 0xfffffff0270c6ce4: b.ne 0xfffffff0270c734c
+ 0xfffffff0270c6e58: b.ne 0xfffffff0270c75b4
  0xfffffff0270c6ce8: ldrb w8, [x19, #0xc0e]
- 0xfffffff0270c6cec: tbnz w8, #0x0, 0xfffffff0270c7618
+ 0xfffffff0270c6e60: tbnz w8, #0x0, 0xfffffff0270c7870
  0xfffffff0270c6cf0: ldr w8, [x19, #0xbbc]
- 0xfffffff0270c6cf4: cbz w8, 0xfffffff0270c72ac
+ 0xfffffff0270c6e68: cbz w8, 0xfffffff0270c7514
  0xfffffff0270c6d2c: cmp x20, x8
- 0xfffffff0270c6d30: b.hs 0xfffffff0270c72ac
+ 0xfffffff0270c6ea4: b.hs 0xfffffff0270c7514
  0xfffffff0270c6d3c: sub x8, x8, x20, lsl #3
- 0xfffffff0270c6d40: add x27, x22, x8
- 0xfffffff0270c6d44: eor x16, x22, x27
+ 0xfffffff0270c6eb4: add x28, x22, x8
+ 0xfffffff0270c6eb8: eor x16, x22, x28
  0xfffffff0270c6d4c: b.eq 0xfffffff0270c6d54
- 0xfffffff0270c6d50: movk x27, #0xc8a2, lsl #48
- 0xfffffff0270c6d54: ldr x8, [x27]
+ 0xfffffff0270c6ec4: movk x28, #0xc8a2, lsl #48
+ 0xfffffff0270c6ec8: ldr x8, [x28]
  0xfffffff0270c6d68: cmp x20, x9
- 0xfffffff0270c6d6c: b.hs 0xfffffff0270c749c
+ 0xfffffff0270c6ee0: b.hs 0xfffffff0270c7704
  0xfffffff0270c6d94: cmp x20, x8
- 0xfffffff0270c6d98: b.hs 0xfffffff0270c73a0
- 0xfffffff0270c6d9c: ldr x8, [x27]
+ 0xfffffff0270c6f0c: b.hs 0xfffffff0270c7608
+ 0xfffffff0270c6f10: ldr x8, [x28]
  0xfffffff0270c6da0: ldr w9, [x8, #0x760]
- 0xfffffff0270c6da4: str w9, [x27, #0x58]
+ 0xfffffff0270c6f18: str w9, [x28, #0x58]
  ... (15 changed ops total, truncated)
```
##### `0xfffffff0270cb6f0` → `0xfffffff0270cba20` (941 → 943 instrs — refs: '/chosen', 'debug-enabled', 'dart-clock-protection')
```diff
  0xfffffff0270cc020: ldr x19, [x8, #0x600]
- 0xfffffff0270cc024: cbz x19, 0xfffffff0270cc3d4
+ 0xfffffff0270cc354: cbz x19, 0xfffffff0270cc70c
  0xfffffff0270cc048: cmp w0, #0x1
- 0xfffffff0270cc04c: b.ne 0xfffffff0270cc3fc
+ 0xfffffff0270cc37c: b.ne 0xfffffff0270cc734
  0xfffffff0270cc084: cmp w8, #0x3
- 0xfffffff0270cc088: b.ls 0xfffffff0270cc434
+ 0xfffffff0270cc3b8: b.ls 0xfffffff0270cc76c
  0xfffffff0270cc0c8: cmp w0, #0x1
- 0xfffffff0270cc0cc: b.ne 0xfffffff0270cc304
+ 0xfffffff0270cc3fc: b.ne 0xfffffff0270cc63c
  0xfffffff0270cc100: ldur w8, [x29, #-0x54]
- 0xfffffff0270cc104: cbz w8, 0xfffffff0270cc45c
+ 0xfffffff0270cc434: cbz w8, 0xfffffff0270cc794
  0xfffffff0270cc124: cmp w10, w11
- 0xfffffff0270cc128: b.ne 0xfffffff0270cc45c
+ 0xfffffff0270cc458: b.ne 0xfffffff0270cc794
  0xfffffff0270cc134: cmp w8, #0x5
- 0xfffffff0270cc138: b.ls 0xfffffff0270cc484
+ 0xfffffff0270cc468: b.ls 0xfffffff0270cc7bc
  0xfffffff0270cc140: cmp w8, w10
- 0xfffffff0270cc144: b.hs 0xfffffff0270cc4ac
+ 0xfffffff0270cc474: b.hs 0xfffffff0270cc7e4
  0xfffffff0270cc154: ldr x8, [x21, #0x1e8]
- 0xfffffff0270cc158: cbz x8, 0xfffffff0270cc4dc
+ 0xfffffff0270cc488: cbz x8, 0xfffffff0270cc814
  0xfffffff0270cc160: cmp x9, #0x4, lsl #12
- 0xfffffff0270cc164: b.hi 0xfffffff0270cc4dc
+ 0xfffffff0270cc494: b.hi 0xfffffff0270cc814
  0xfffffff0270cc1a4: strb w8, [x9, #0x201]
- 0xfffffff0270cc1a8: b 0xfffffff0270cc304
+ 0xfffffff0270cc4d8: b 0xfffffff0270cc63c
  0xfffffff0270cc1d4: cmp w8, #0x3
- 0xfffffff0270cc1d8: b.ls 0xfffffff0270cc500
+ 0xfffffff0270cc508: b.ls 0xfffffff0270cc838
  0xfffffff0270cc214: cmp w8, #0x8
- 0xfffffff0270cc218: b.ne 0xfffffff0270cc528
+ 0xfffffff0270cc548: b.ne 0xfffffff0270cc860
  0xfffffff0270cc258: cmp w0, #0x1
- 0xfffffff0270cc25c: b.ne 0xfffffff0270cc304
+ 0xfffffff0270cc58c: b.ne 0xfffffff0270cc63c
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270cc5a4` → `0xfffffff0270cc8dc` (3376 → 3378 instrs — refs: 'dart-id', 'name', 'dart-sep')
```diff
  0xfffffff0270cc5d4: stur x8, [x29, #-0x60]
- 0xfffffff0270cc5d8: cbz x1, 0xfffffff0270cf210
+ 0xfffffff0270cc910: cbz x1, 0xfffffff0270cf550
  0xfffffff0270cc610: cmp w0, #0x1
- 0xfffffff0270cc614: b.ne 0xfffffff0270cf22c
+ 0xfffffff0270cc94c: b.ne 0xfffffff0270cf56c
  0xfffffff0270cc61c: cmp w8, #0x4
- 0xfffffff0270cc620: b.ne 0xfffffff0270cf258
+ 0xfffffff0270cc958: b.ne 0xfffffff0270cf598
  0xfffffff0270cc62c: cmp w21, #0x100
- 0xfffffff0270cc630: b.hs 0xfffffff0270cf28c
+ 0xfffffff0270cc968: b.hs 0xfffffff0270cf5cc
  0xfffffff0270cc640: cmn w8, #0x1
- 0xfffffff0270cc644: b.ne 0xfffffff0270cf2bc
+ 0xfffffff0270cc97c: b.ne 0xfffffff0270cf5fc
  0xfffffff0270cc664: cmp w0, #0x1
- 0xfffffff0270cc668: b.ne 0xfffffff0270cf2e8
+ 0xfffffff0270cc9a0: b.ne 0xfffffff0270cf628
  0xfffffff0270cc684: ldr x9, [x11, #0x1e8]
- 0xfffffff0270cc688: cbz x9, 0xfffffff0270cf31c
+ 0xfffffff0270cc9c0: cbz x9, 0xfffffff0270cf65c
  0xfffffff0270cc698: cmp x8, x10
- 0xfffffff0270cc69c: b.lo 0xfffffff0270cf31c
+ 0xfffffff0270cc9d4: b.lo 0xfffffff0270cf65c
  0xfffffff0270cc788: ldrb w8, [x19, #0xc13]
- 0xfffffff0270cc78c: tbnz w8, #0x0, 0xfffffff0270cf5c8
+ 0xfffffff0270ccac4: tbnz w8, #0x0, 0xfffffff0270cf908
  0xfffffff0270cc7c4: cmn w0, #0x1
- 0xfffffff0270cc7c8: b.eq 0xfffffff0270cf314
+ 0xfffffff0270ccb00: b.eq 0xfffffff0270cf654
  0xfffffff0270cc7d0: cmp w8, #0x4
- 0xfffffff0270cc7d4: b.ne 0xfffffff0270cf1b0
+ 0xfffffff0270ccb0c: b.ne 0xfffffff0270cf4f0
  0xfffffff0270cc854: ldrb w8, [x19, #0xbfb]
- 0xfffffff0270cc858: tbnz w8, #0x0, 0xfffffff0270cf614
+ 0xfffffff0270ccb90: tbnz w8, #0x0, 0xfffffff0270cf954
  0xfffffff0270cc8c4: cmp w8, #0x10
- 0xfffffff0270cc8c8: b.ne 0xfffffff0270cf63c
+ 0xfffffff0270ccc00: b.ne 0xfffffff0270cf97c
  0xfffffff0270cc954: cmp w8, #0x4
- 0xfffffff0270cc958: b.ne 0xfffffff0270cf1b0
+ 0xfffffff0270ccc90: b.ne 0xfffffff0270cf4f0
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270e40c4` → `0xfffffff0270e4404` (1773 → 1773 instrs — refs: '/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4B', 'Could not find device tree in handoff region', '!(io_range->flags & HIB_PHYS_RANGE_FLAG_PROHIBITED)')
```diff
  0xfffffff0270e42bc: adrp x0, 0xfffffff027016000
- 0xfffffff0270e42c0: add x0, x0, #0x136
+ 0xfffffff0270e4600: add x0, x0, #0x1ee
  0xfffffff0270e59c0: adrp x0, 0xfffffff027016000
- 0xfffffff0270e59c4: add x0, x0, #0x136
+ 0xfffffff0270e5d04: add x0, x0, #0x1ee
  0xfffffff0270e5ae0: adrp x0, 0xfffffff027016000
- 0xfffffff0270e5ae4: add x0, x0, #0x136
+ 0xfffffff0270e5e24: add x0, x0, #0x1ee
  0xfffffff0270e5b00: adrp x0, 0xfffffff027016000
- 0xfffffff0270e5b04: add x0, x0, #0x136
+ 0xfffffff0270e5e44: add x0, x0, #0x1ee
  0xfffffff0270e5b18: adrp x0, 0xfffffff027016000
- 0xfffffff0270e5b1c: add x0, x0, #0x136
+ 0xfffffff0270e5e5c: add x0, x0, #0x1ee
  0xfffffff0270e5b34: adrp x0, 0xfffffff027016000
- 0xfffffff0270e5b38: add x0, x0, #0x136
+ 0xfffffff0270e5e78: add x0, x0, #0x1ee
  0xfffffff0270e5b54: adrp x0, 0xfffffff027016000
- 0xfffffff0270e5b58: add x0, x0, #0x136
+ 0xfffffff0270e5e98: add x0, x0, #0x1ee
  0xfffffff0270e5b6c: adrp x0, 0xfffffff027016000
- 0xfffffff0270e5b70: add x0, x0, #0x136
+ 0xfffffff0270e5eb0: add x0, x0, #0x1ee
  0xfffffff0270e5b88: adrp x0, 0xfffffff027016000
- 0xfffffff0270e5b8c: add x0, x0, #0x136
+ 0xfffffff0270e5ecc: add x0, x0, #0x1ee
  0xfffffff0270e5ba0: adrp x0, 0xfffffff027016000
- 0xfffffff0270e5ba4: add x0, x0, #0x136
+ 0xfffffff0270e5ee4: add x0, x0, #0x1ee
  0xfffffff0270e5bbc: adrp x0, 0xfffffff027016000
- 0xfffffff0270e5bc0: add x0, x0, #0x136
+ 0xfffffff0270e5f00: add x0, x0, #0x1ee
  0xfffffff0270e5bd4: adrp x0, 0xfffffff027016000
- 0xfffffff0270e5bd8: add x0, x0, #0x136
+ 0xfffffff0270e5f18: add x0, x0, #0x1ee
  0xfffffff0270e5bec: adrp x0, 0xfffffff027016000
- 0xfffffff0270e5bf0: add x0, x0, #0x136
+ 0xfffffff0270e5f30: add x0, x0, #0x1ee
  0xfffffff0270e5c08: adrp x0, 0xfffffff027016000
- 0xfffffff0270e5c0c: add x0, x0, #0x136
+ 0xfffffff0270e5f4c: add x0, x0, #0x1ee
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270e6e48` → `0xfffffff0270e7188` (2219 → 2219 instrs — refs: 'key-sptm-ctrr', 'key-xnu-ctrr', 'key-exclave-original')
```diff
  0xfffffff0270e8468: adrp x0, 0xfffffff027016000
- 0xfffffff0270e846c: add x0, x0, #0x136
+ 0xfffffff0270e87ac: add x0, x0, #0x1ee
  0xfffffff0270e84a0: adrp x0, 0xfffffff027016000
- 0xfffffff0270e84a4: add x0, x0, #0x136
+ 0xfffffff0270e87e4: add x0, x0, #0x1ee
  0xfffffff0270e84e8: adrp x0, 0xfffffff027016000
- 0xfffffff0270e84ec: add x0, x0, #0x136
+ 0xfffffff0270e882c: add x0, x0, #0x1ee
  0xfffffff0270e8e54: adrp x0, 0xfffffff027016000
- 0xfffffff0270e8e58: add x0, x0, #0x136
+ 0xfffffff0270e9198: add x0, x0, #0x1ee
  0xfffffff0270e8e8c: adrp x0, 0xfffffff027016000
- 0xfffffff0270e8e90: add x0, x0, #0x136
+ 0xfffffff0270e91d0: add x0, x0, #0x1ee
  0xfffffff0270e8ec4: adrp x0, 0xfffffff027016000
- 0xfffffff0270e8ec8: add x0, x0, #0x136
+ 0xfffffff0270e9208: add x0, x0, #0x1ee
  0xfffffff0270e8efc: adrp x0, 0xfffffff027016000
- 0xfffffff0270e8f00: add x0, x0, #0x136
+ 0xfffffff0270e9240: add x0, x0, #0x1ee
  0xfffffff0270e8f48: adrp x0, 0xfffffff027016000
- 0xfffffff0270e8f4c: add x0, x0, #0x136
+ 0xfffffff0270e928c: add x0, x0, #0x1ee
  0xfffffff0270e8fe4: adrp x0, 0xfffffff027016000
- 0xfffffff0270e8fe8: add x0, x0, #0x136
+ 0xfffffff0270e9328: add x0, x0, #0x1ee
  0xfffffff0270e90d0: adrp x0, 0xfffffff027016000
- 0xfffffff0270e90d4: add x0, x0, #0x136
+ 0xfffffff0270e9414: add x0, x0, #0x1ee
```
##### `0xfffffff0270d8f78` → `0xfffffff0270d92b8` (3344 → 3344 instrs — refs: '/', '/defaults', 'pmap-io-ranges')
```diff
  0xfffffff0270da94c: adrp x0, 0xfffffff027007000
- 0xfffffff0270da950: add x0, x0, #0xbd0
+ 0xfffffff0270dac90: add x0, x0, #0xbd0
  0xfffffff0270dadf8: adrp x0, 0xfffffff027007000
- 0xfffffff0270dadfc: add x0, x0, #0xbd0
+ 0xfffffff0270db13c: add x0, x0, #0xbd0
  0xfffffff0270dc310: adrp x0, 0xfffffff027007000
- 0xfffffff0270dc314: add x0, x0, #0xbd0
+ 0xfffffff0270dc654: add x0, x0, #0xbd0
  0xfffffff0270dc32c: adrp x0, 0xfffffff027007000
- 0xfffffff0270dc330: add x0, x0, #0xbd0
+ 0xfffffff0270dc670: add x0, x0, #0xbd0
  0xfffffff0270dc348: adrp x0, 0xfffffff027007000
- 0xfffffff0270dc34c: add x0, x0, #0xbd0
+ 0xfffffff0270dc68c: add x0, x0, #0xbd0
  0xfffffff0270dc39c: adrp x0, 0xfffffff027007000
- 0xfffffff0270dc3a0: add x0, x0, #0xbd0
+ 0xfffffff0270dc6e0: add x0, x0, #0xbd0
```
##### `0xfffffff0270c6964` → `0xfffffff0270c6ad8` (80 → 80 instrs — refs: 't8110dart_set_ps_wr_dis', '/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4B', '%s: dart %s:%s:%d: Failed to set WR_DIS bit')
```diff
  0xfffffff0270c69e4: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c69e8: add x10, x10, #0x91
+ 0xfffffff0270c6b5c: add x10, x10, #0x91
  0xfffffff0270c6a34: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c6a38: add x10, x10, #0x91
+ 0xfffffff0270c6bac: add x10, x10, #0x91
  0xfffffff0270c6a60: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c6a64: add x10, x10, #0x91
+ 0xfffffff0270c6bd8: add x10, x10, #0x91
  0xfffffff0270c6a88: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c6a8c: add x10, x10, #0x91
+ 0xfffffff0270c6c00: add x10, x10, #0x91
```
##### `0xfffffff0270b8058` → `0xfffffff0270b8058` (67 → 67 instrs — refs: 'chosen/hibernation', '/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4B', 'chosen/hibernation node not found in DT for key')
```diff
  0xfffffff0270b80a0: adrp x0, 0xfffffff027007000
- 0xfffffff0270b80a4: add x0, x0, #0xbd0
+ 0xfffffff0270b80a4: add x0, x0, #0xbd0
  0xfffffff0270b8100: adrp x0, 0xfffffff027007000
- 0xfffffff0270b8104: add x0, x0, #0xbd0
+ 0xfffffff0270b8104: add x0, x0, #0xbd0
  0xfffffff0270b8128: adrp x0, 0xfffffff027007000
- 0xfffffff0270b812c: add x0, x0, #0xbd0
+ 0xfffffff0270b812c: add x0, x0, #0xbd0
```
##### `0xfffffff0270e3c00` → `0xfffffff0270e3f40` (23 → 23 instrs)
```diff
  0xfffffff0270e3c18: mov x1, #0x0
- 0xfffffff0270e3c1c: adr x30, 0xfffffff0270e3c24
+ 0xfffffff0270e3f5c: adr x30, 0xfffffff0270e3f64
  0xfffffff0270e3c30: mov x1, #0x0
- 0xfffffff0270e3c34: adr x30, 0xfffffff0270e3c3c
+ 0xfffffff0270e3f74: adr x30, 0xfffffff0270e3f7c
  0xfffffff0270e3c4c: mov x1, #0x0
- 0xfffffff0270e3c50: adr x30, 0xfffffff0270e3c58
+ 0xfffffff0270e3f90: adr x30, 0xfffffff0270e3f98
```
##### `0xfffffff0270b8d14` → `0xfffffff0270b8d14` (378 → 378 instrs — refs: '/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4B', 'key is all-zero', 'key not found in DT')
```diff
  0xfffffff0270b8d74: adrp x0, 0xfffffff027007000
- 0xfffffff0270b8d78: add x0, x0, #0xbd0
+ 0xfffffff0270b8d78: add x0, x0, #0xbd0
  0xfffffff0270b92e4: adrp x0, 0xfffffff027007000
- 0xfffffff0270b92e8: add x0, x0, #0xbd0
+ 0xfffffff0270b92e8: add x0, x0, #0xbd0
```
##### `0xfffffff0270c1c64` → `0xfffffff0270c1c64` (211 → 211 instrs — refs: 't8110dart_write_dart_reg', '%s: dart %p (%s:%u): Invalid DART instance %u', 't8110dart_tlbi_start')
```diff
  0xfffffff0270c1dac: ldrb w11, [x19, #0xbf8]
- 0xfffffff0270c1db0: cmp w11, #0x3
- 0xfffffff0270c1db4: b.ne 0xfffffff0270c1f24
+ 0xfffffff0270c1db0: cmp w11, #0x2
+ 0xfffffff0270c1db4: b.eq 0xfffffff0270c1f24
```
##### `0xfffffff0270cfa64` → `0xfffffff0270cfda4` (41 → 41 instrs — refs: 'state', 'dart_assert_prop_size', '/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4B')
```diff
  0xfffffff0270cfaa0: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cfaa4: add x10, x10, #0x91
+ 0xfffffff0270cfde4: add x10, x10, #0x91
  0xfffffff0270cfaec: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cfaf0: add x10, x10, #0x91
+ 0xfffffff0270cfe30: add x10, x10, #0x91
```
##### `0xfffffff0270b4a08` → `0xfffffff0270b4a08` (122 → 122 instrs — refs: 'SPTM-820.40.24|2026-10-03:14:50:35.671934|', 'SPTM-820.40.24|2026-10-03:20:11:40.632663|')
```diff
  0xfffffff0270b4bc0: adrp x8, 0xfffffff027019000
- 0xfffffff0270b4bc4: add x8, x8, #0x73c
+ 0xfffffff0270b4bc4: add x8, x8, #0x7f4
```
##### `0xfffffff0270b4dd4` → `0xfffffff0270b4dd4` (434 → 434 instrs — refs: 'TXM-ro', 'BootKC-ro', 'BootKC-le')
```diff
  0xfffffff0270b5280: adrp x8, 0xfffffff027019000
- 0xfffffff0270b5284: add x8, x8, #0x73c
+ 0xfffffff0270b5284: add x8, x8, #0x7f4
```
##### `0xfffffff0270c1fb0` → `0xfffffff0270c1fb0` (147 → 147 instrs — refs: 't8110dart_read_dart_reg', '%s: dart %p (%s:%u): Invalid DART instance %u', 'state')
```diff
  0xfffffff0270c212c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c2130: add x10, x10, #0x91
+ 0xfffffff0270c2130: add x10, x10, #0x91
```
##### `0xfffffff0270c2260` → `0xfffffff0270c2260` (40 → 40 instrs — refs: 'state', 't8110dart_write_dart_reg', '/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4B')
```diff
  0xfffffff0270c22b8: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c22bc: add x10, x10, #0x91
+ 0xfffffff0270c22bc: add x10, x10, #0x91
```
##### `0xfffffff0270c3844` → `0xfffffff0270c3844` (17 → 17 instrs — refs: 'state', 't8110dart_sid_is_valid', '/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4B')
```diff
  0xfffffff0270c3868: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c386c: add x10, x10, #0x91
+ 0xfffffff0270c386c: add x10, x10, #0x91
```
##### `0xfffffff0270c38b8` → `0xfffffff0270c38b8` (17 → 17 instrs — refs: 'state', 't8110dart_sid_is_valid_apf_remap', '/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4B')
```diff
  0xfffffff0270c38dc: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c38e0: add x10, x10, #0x91
+ 0xfffffff0270c38e0: add x10, x10, #0x91
```
##### `0xfffffff0270c5128` → `0xfffffff0270c5128` (71 → 71 instrs — refs: 'state', 't8110dart_verify_bypass', '/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4B')
```diff
  0xfffffff0270c51d4: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c51d8: add x10, x10, #0x91
+ 0xfffffff0270c51d8: add x10, x10, #0x91
```
##### `0xfffffff0270c5244` → `0xfffffff0270c5244` (69 → 69 instrs — refs: 'state', 't8110dart_read_dapf_reg', '/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4B')
```diff
  0xfffffff0270c52b8: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c52bc: add x10, x10, #0x91
+ 0xfffffff0270c52bc: add x10, x10, #0x91
```
##### `0xfffffff0270c6aa4` → `0xfffffff0270c6c18` (53 → 53 instrs — refs: 'state', 't8110dart_write_dapf_reg', '/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4B')
```diff
  0xfffffff0270c6b08: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c6b0c: add x10, x10, #0x91
+ 0xfffffff0270c6c80: add x10, x10, #0x91
```
##### `0xfffffff0270c6b78` → `0xfffffff0270c6cec` (54 → 54 instrs — refs: 'state', 't8110dart_read_dart_reg', '/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4B')
```diff
  0xfffffff0270c6bd8: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c6bdc: add x10, x10, #0x91
+ 0xfffffff0270c6d50: add x10, x10, #0x91
```
##### `0xfffffff0270c7f4c` → `0xfffffff0270c827c` (243 → 243 instrs — refs: 'level', 'tte->raw', 't8110dart.c')
```diff
  0xfffffff0270c8258: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c825c: add x10, x10, #0x91
+ 0xfffffff0270c858c: add x10, x10, #0x91
```
##### `0xfffffff0270c8318` → `0xfffffff0270c8648` (241 → 241 instrs — refs: 't8110dart_invalidate_tlb_by_dva', 'state', 't8110dart_invalidate_tlb')
```diff
  0xfffffff0270c8544: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c8548: add x10, x10, #0x91
+ 0xfffffff0270c8878: add x10, x10, #0x91
```
##### `0xfffffff0270ca0e8` → `0xfffffff0270ca418` (242 → 242 instrs — refs: 't8110dart_verify_sid_config', '%s: dart %p (%s:%u): DART instance %u: SID_CONFIG[%u] 0x%08x', 't8110dart_write_dart_reg')
```diff
  0xfffffff0270ca364: adrp x10, 0xfffffff02700b000
- 0xfffffff0270ca368: add x10, x10, #0x91
+ 0xfffffff0270ca698: add x10, x10, #0x91
```
##### `0xfffffff0270cb45c` → `0xfffffff0270cb78c` (165 → 165 instrs — refs: 't8110dart.c', 't8110dart_retype_in', '%s(%s:%d) - new_type(%s)\n')
```diff
  0xfffffff0270cb6c4: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cb6c8: add x10, x10, #0x91
+ 0xfffffff0270cb9f8: add x10, x10, #0x91
```
##### `0xfffffff0270cfc34` → `0xfffffff0270cff74` (720 → 720 instrs — refs: 'apf-bypass', '%s-%d', 'vm-base')
```diff
  0xfffffff0270d0460: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d0464: add x10, x10, #0x91
+ 0xfffffff0270d07a4: add x10, x10, #0x91
```
##### `0xfffffff0270e2814` → `0xfffffff0270e2b54` (369 → 369 instrs — refs: 'dispatch.c', 'dispatch_state_machine', '%s(%s:%d) - txm_stack(%#llx), phys_type(%u), domain(%s), tab')
```diff
  0xfffffff0270e2dc8: mov w17, #0xd7e1
- 0xfffffff0270e2dcc: adr x30, 0xfffffff0270e2dd4
+ 0xfffffff0270e310c: adr x30, 0xfffffff0270e3114
```
##### `0xfffffff0270e2dd8` → `0xfffffff0270e3118` (36 → 36 instrs — refs: 'handle_exception_action', '%s: xnu_exc_return_handler not registered', '%s: vector_type not valid')
```diff
  0xfffffff0270e2e58: mov x1, x9
- 0xfffffff0270e2e5c: adr x30, 0xfffffff0270e2e64
+ 0xfffffff0270e319c: adr x30, 0xfffffff0270e31a4
```
##### `0xfffffff0270e327c` → `0xfffffff0270e35bc` (104 → 104 instrs — refs: 'dispatch.c', 'dispatch_cmd_call_from_xnu_handler', '%s(%s:%d) - caller_domain(%s), domain_id(%u), table(%s), end')
```diff
  0xfffffff0270e340c: mov x1, x9
- 0xfffffff0270e3410: adr x30, 0xfffffff0270e3418
+ 0xfffffff0270e3750: adr x30, 0xfffffff0270e3758
```
##### `0xfffffff0270e341c` → `0xfffffff0270e375c` (15 → 15 instrs)
```diff
  0xfffffff0270e3448: mov x1, x8
- 0xfffffff0270e344c: adr x30, 0xfffffff0270e3454
+ 0xfffffff0270e378c: adr x30, 0xfffffff0270e3794
```
##### `0xfffffff0270e3910` → `0xfffffff0270e3c50` (176 → 176 instrs — refs: 'get_callee_state', '%s: [SPTM Dispatch] Invalid hop count in get_callee_state. h', 'dispatch_cmd_handler')
```diff
  0xfffffff0270e3bc0: mov x1, #0x0
- 0xfffffff0270e3bc4: adr x30, 0xfffffff0270e3bcc
+ 0xfffffff0270e3f04: adr x30, 0xfffffff0270e3f0c
```
##### `0xfffffff0270e3c5c` → `0xfffffff0270e3f9c` (82 → 82 instrs — refs: 'dispatch_cmd_exception_saved_from_sk', '%s: Unexpected current_hop %llu (vector_type=%s (%u), dispat', '%s: Invalid exception vector type: %s (%u) (current_hop=%llu')
```diff
  0xfffffff0270e3d94: mov x1, x9
- 0xfffffff0270e3d98: adr x30, 0xfffffff0270e3da0
+ 0xfffffff0270e40d8: adr x30, 0xfffffff0270e40e0
```
##### `0xfffffff0270e3f44` → `0xfffffff0270e4284` (10 → 10 instrs)
```diff
  0xfffffff0270e3f5c: mov x1, #0x0
- 0xfffffff0270e3f60: adr x30, 0xfffffff0270e3f68
+ 0xfffffff0270e42a0: adr x30, 0xfffffff0270e42a8
```
##### `0xfffffff0270e3f6c` → `0xfffffff0270e42ac` (7 → 7 instrs)
```diff
  0xfffffff0270e3f78: mov x1, x8
- 0xfffffff0270e3f7c: adr x30, 0xfffffff0270e3f84
+ 0xfffffff0270e42bc: adr x30, 0xfffffff0270e42c4
```
##### `0xfffffff0270e3f88` → `0xfffffff0270e42c8` (9 → 9 instrs)
```diff
  0xfffffff0270e3f9c: mov x1, #0x1
- 0xfffffff0270e3fa0: adr x30, 0xfffffff0270e3fa8
+ 0xfffffff0270e42e0: adr x30, 0xfffffff0270e42e8
```
##### `0xfffffff0270e3ff0` → `0xfffffff0270e4330` (14 → 14 instrs)
```diff
  0xfffffff0270e4018: mov x1, x19
- 0xfffffff0270e401c: adr x30, 0xfffffff0270e4024
+ 0xfffffff0270e435c: adr x30, 0xfffffff0270e4364
```
##### `0xfffffff0270e4028` → `0xfffffff0270e4368` (7 → 7 instrs)
```diff
  0xfffffff0270e4034: mov x1, x8
- 0xfffffff0270e4038: adr x30, 0xfffffff0270e4040
+ 0xfffffff0270e4378: adr x30, 0xfffffff0270e4380
```
##### `0xfffffff0270e4044` → `0xfffffff0270e4384` (8 → 8 instrs)
```diff
  0xfffffff0270e4054: mov x1, #0x3000000000000
- 0xfffffff0270e4058: adr x30, 0xfffffff0270e4060
+ 0xfffffff0270e4398: adr x30, 0xfffffff0270e43a0
```
</details>
