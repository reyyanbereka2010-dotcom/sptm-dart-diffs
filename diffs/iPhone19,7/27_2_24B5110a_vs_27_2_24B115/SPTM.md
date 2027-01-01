# SPTM High-Level Diff: 27.2 beta 4 (24B5110a) → 27.2 RC (24B115)

| Property | Old | New |
| :--- | :--- | :--- |
| **Binary Name** | `sptm.t8160.release` | `sptm.t8160.release` |
| **UUID** | `268D3AFC-B84E-3F2F-A4E0-BB2FFAABB0F9` | `26BBDF54-5FDF-3636-8B7A-41BBF928B965` |
| **File Size** | `1,327,136` B | `1,327,136` B |
| **Semantic Strings** | `2601` | `2604` (+4 / -1) |

## Segment & Section Deltas

| Section | Old Size | New Size | Delta |
| :--- | ---: | ---: | ---: |
| `__TEXT.__cstring` | `0x1632c` (90924) | `0x163e4` (91108) | `+184` |
| `__TEXT.__const` | `0xaa4` (2724) | `0xaa4` (2724) | `0` |
| `__TEXT.__binname` | `0x40` (64) | `0x40` (64) | `0` |
| `__TEXT.__chain_starts` | `0x14` (20) | `0x14` (20) | `0` |
| `__DATA_CONST.__const` | `0x7c00` (31744) | `0x7c00` (31744) | `0` |
| `__LATE_CONST.__late_const` | `0x8c890` (575632) | `0x8c890` (575632) | `0` |
| `__TEXT_EXEC.__text` | `0x613b4` (398260) | `0x616d4` (399060) | `+800` |
| `__TEXT_EXEC.__exc` | `0x2000` (8192) | `0x2000` (8192) | `0` |
| `__LAST.__pinst` | `0xc` (12) | `0xc` (12) | `0` |
| `__DATA.__data` | `0xf` (15) | `0xf` (15) | `0` |
| `__DATA.__auth_ptr` | `0x18` (24) | `0x18` (24) | `0` |
| `__DATA.__bss` | `0x60a8` (24744) | `0x60a8` (24744) | `0` |
| `__DATA.__common` | `0x9208` (37384) | `0x9208` (37384) | `0` |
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

- **Functions**: `598` → `598` (`identical=546`, `changed=52`, `added=0`, `removed=0`)

#### Changed Functions

| Old VA | New VA | Instrs (Old → New) | Changed Ops | Referenced Strings |
| :--- | :--- | :---: | ---: | :--- |
| `0xfffffff0270e3a70` | `0xfffffff0270e3a70` | `1673 → 1766` | `33` | `state->power_state`, `dart_id`, `t8110dart.c`, `sptm_t8110dart_powerup`, +62 more |
| `0xfffffff0270e5a38` | `0xfffffff0270e5bac` | `689 → 793` | `15` | `t8110dart_read_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `down`, `sptm_t8110dart_disable_clock_protection`, +35 more |
| `0xfffffff0270ea434` | `0xfffffff0270ea748` | `1045 → 1047` | `14` | `/chosen`, `debug-enabled`, `dart-clock-protection`, `dart-ps-wr-dis-entries`, +31 more |
| `0xfffffff0270eb488` | `0xfffffff0270eb7a4` | `3363 → 3364` | `14` | `dart-id`, `name`, `dart-sep`, `txm-secure-channel-base`, +169 more |
| `0xfffffff027103cdc` | `0xfffffff027103ffc` | `1747 → 1747` | `14` | `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, `Could not find device tree in handoff region`, `!(io_range->flags & HIB_PHYS_RANGE_FLAG_PROHIBITED)`, `chosen/memory-map`, +54 more |
| `0xfffffff0271069b0` | `0xfffffff027106cd0` | `2240 → 2240` | `9` | `key-sptm-ctrr`, `key-xnu-ctrr`, `key-exclave-original`, `key-exclave`, +37 more |
| `0xfffffff0270f7864` | `0xfffffff0270f7b84` | `3402 → 3402` | `6` | `/`, `/defaults`, `pmap-io-ranges`, `dynamic iboot`, +97 more |
| `0xfffffff0270e559c` | `0xfffffff0270e5710` | `102 → 102` | `4` | `t8110dart_set_ps_wr_dis`, `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, `%s: dart %s:%s:%d: Failed to set WR_DIS bit`, `dart_ps_wr_dis_map`, +6 more |
| `0xfffffff0270d45e0` | `0xfffffff0270d45e0` | `67 → 67` | `3` | `chosen/hibernation`, `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, `chosen/hibernation node not found in DT for key`, `key has unexpected size`, +2 more |
| `0xfffffff027103780` | `0xfffffff027103aa0` | `23 → 23` | `3` | — |
| `0xfffffff0270d523c` | `0xfffffff0270d523c` | `362 → 362` | `2` | `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, `key is all-zero`, `key not found in DT`, `/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E74787…` |
| `0xfffffff0270dfbac` | `0xfffffff0270dfbac` | `210 → 210` | `2` | `gen3_tlbi_cmd_payload_insert_field`, `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, `%s: dart %s:%s:%d: error, value (0x%016llx_%016llx) exceeds fiel…`, `gen3_dart_tlbi_aperture_base`, +10 more |
| `0xfffffff0270dfef4` | `0xfffffff0270dfef4` | `335 → 335` | `2` | `t8110dart_write_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `pio_write_synchronize_serror`, `%s: Deferred SError detected: vaddr: %p, value: 0x%016llx_%016ll…`, +2 more |
| `0xfffffff0270ee914` | `0xfffffff0270eec34` | `41 → 41` | `2` | `state`, `dart_assert_prop_size`, `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, `%s: dart %s:%s:%d: %s == NULL`, +3 more |
| `0xfffffff0270d1f04` | `0xfffffff0270d1f04` | `93 → 93` | `1` | `SPTM-820.40.24\|2026-10-03:14:50:35.671934\|`, `SPTM-820.40.24\|2026-10-03:20:11:40.632663\|` |
| `0xfffffff0270df5ec` | `0xfffffff0270df5ec` | `60 → 60` | `1` | `state`, `t8110dart_write_dart_reg`, `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, `%s: dart %s:%s:%d: %s == NULL`, +4 more |
| `0xfffffff0270e0430` | `0xfffffff0270e0430` | `142 → 142` | `1` | `t8110dart_read_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `state`, `t8110dart_poll`, +6 more |
| `0xfffffff0270e1f44` | `0xfffffff0270e1f44` | `17 → 17` | `1` | `state`, `t8110dart_sid_is_valid`, `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, `%s: dart %s:%s:%d: %s == NULL`, +1 more |
| `0xfffffff0270e1fb8` | `0xfffffff0270e1fb8` | `17 → 17` | `1` | `state`, `t8110dart_sid_is_valid_apf_remap`, `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, `%s: dart %s:%s:%d: %s == NULL`, +1 more |
| `0xfffffff0270e3844` | `0xfffffff0270e3844` | `70 → 70` | `1` | `state`, `t8110dart_verify_bypass`, `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, `%s: dart %s:%s:%d: %s == NULL`, +4 more |
| `0xfffffff0270e395c` | `0xfffffff0270e395c` | `69 → 69` | `1` | `state`, `t8110dart_read_dapf_reg`, `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, `%s: dart %s:%s:%d: %s == NULL`, +5 more |
| `0xfffffff0270e5494` | `0xfffffff0270e5608` | `66 → 66` | `1` | `state`, `t8110dart_write_piogw_reg`, `%s: dart %p (%s:%u): Invalid PIOGW instance %u`, `state->piogws[instance].register_base`, +5 more |
| `0xfffffff0270e5734` | `0xfffffff0270e58a8` | `66 → 66` | `1` | `state`, `t8110dart_write_gapf_reg`, `%s: dart %p (%s:%u): Invalid GAPF instance %u`, `state->gapfs[instance].register_base`, +5 more |
| `0xfffffff0270e583c` | `0xfffffff0270e59b0` | `74 → 74` | `1` | `state`, `t8110dart_write_dapf_reg`, `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, `%s: dart %s:%s:%d: %s == NULL`, +5 more |
| `0xfffffff0270e5964` | `0xfffffff0270e5ad8` | `53 → 53` | `1` | `state`, `t8110dart_read_dart_reg`, `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, `%s: dart %s:%s:%d: %s == NULL`, +4 more |
| `0xfffffff0270e6d44` | `0xfffffff0270e7058` | `231 → 231` | `1` | `level`, `tte->raw`, `t8110dart.c`, `t8110dart_walk_tables`, +7 more |
| `0xfffffff0270e70e0` | `0xfffffff0270e73f4` | `205 → 205` | `1` | `t8110dart_invalidate_tlb_by_dva`, `state`, `t8110dart_invalidate_tlb`, `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, +10 more |
| `0xfffffff0270e8d60` | `0xfffffff0270e9074` | `257 → 257` | `1` | `t8110dart_verify_sid_config`, `%s: dart %p (%s:%u): DART instance %u: SID_CONFIG[%u] 0x%08x doe…`, `t8110dart_write_dart_reg`, `pio_write_synchronize_serror`, +19 more |
| `0xfffffff0270ea1a0` | `0xfffffff0270ea4b4` | `165 → 165` | `1` | `t8110dart.c`, `t8110dart_retype_in`, `%s(%s:%d) - new_type(%s)\n`, `dart_id`, +10 more |
| `0xfffffff0270eeae4` | `0xfffffff0270eee04` | `715 → 715` | `1` | `apf-bypass`, `%s-%d`, `vm-base`, `vm-size`, +33 more |
| `0xfffffff0271022ec` | `0xfffffff02710260c` | `361 → 361` | `1` | `dispatch.c`, `dispatch_state_machine`, `%s(%s:%d) - txm_stack(%#llx), phys_type(%u), domain(%s), table(%…`, `INVALID_DISPATCH_STATE`, +20 more |
| `0xfffffff027102890` | `0xfffffff027102bb0` | `36 → 36` | `1` | `handle_exception_action`, `%s: xnu_exc_return_handler not registered`, `%s: vector_type not valid` |
| `0xfffffff027102d34` | `0xfffffff027103054` | `104 → 104` | `1` | `dispatch.c`, `dispatch_cmd_call_from_xnu_handler`, `%s(%s:%d) - caller_domain(%s), domain_id(%u), table(%s), endpoin…`, `SPTM_DISPATCH_TABLE_XNU_BOOTSTRAP`, +2 more |
| `0xfffffff027102ed4` | `0xfffffff0271031f4` | `15 → 15` | `1` | — |
| `0xfffffff0271034a0` | `0xfffffff0271037c0` | `172 → 172` | `1` | `get_callee_state`, `%s: [SPTM Dispatch] Invalid hop count in get_callee_state. hop_c…`, `dispatch_cmd_handler`, `%s: Invalid calling_exec_mode %u`, +4 more |
| `0xfffffff0271037dc` | `0xfffffff027103afc` | `82 → 82` | `1` | `dispatch_cmd_exception_saved_from_sk`, `%s: Unexpected current_hop %llu (vector_type=%s (%u), dispatch_s…`, `%s: Invalid exception vector type: %s (%u) (current_hop=%llu, di…`, `INVALID_VECTOR_TYPE`, +1 more |
| `0xfffffff027103b5c` | `0xfffffff027103e7c` | `10 → 10` | `1` | — |
| `0xfffffff027103b84` | `0xfffffff027103ea4` | `7 → 7` | `1` | — |
| `0xfffffff027103ba0` | `0xfffffff027103ec0` | `9 → 9` | `1` | — |
| `0xfffffff027103c08` | `0xfffffff027103f28` | `14 → 14` | `1` | — |
| `0xfffffff027103c40` | `0xfffffff027103f60` | `7 → 7` | `1` | — |
| `0xfffffff027103c5c` | `0xfffffff027103f7c` | `8 → 8` | `1` | — |
| `0xfffffff027103c7c` | `0xfffffff027103f9c` | `9 → 9` | `1` | — |
| `0xfffffff027103ca0` | `0xfffffff027103fc0` | `8 → 8` | `1` | — |
| `0xfffffff027103cc0` | `0xfffffff027103fe0` | `7 → 7` | `1` | — |
| `0xfffffff027105828` | `0xfffffff027105b48` | `24 → 24` | `1` | `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, ` Assertion failed: `, `/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E74787…` |
| `0xfffffff027105d9c` | `0xfffffff0271060bc` | `118 → 118` | `1` | `!sptm_add_overflow(count, offset, &total_count)`, `!sptm_add_overflow(page, count, &total_count)`, `!sptm_add_overflow(bitmap->last_page, 1, &total_count)`, `!sptm_add_overflow(next_free_in_bank, bitmap_count, &total_count…`, +6 more |
| `0xfffffff0271063b4` | `0xfffffff0271066d4` | `92 → 92` | `1` | `(hib_ctx->page_list != NULL) && (hib_ctx->next_free_page != 0)`, `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, `Invalid bitmap page attempted to be allocated`, `hib_ctx->restore_slide != 0`, +4 more |
| `0xfffffff027106524` | `0xfffffff027106844` | `145 → 145` | `1` | `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, ` Assertion failed: `, `IS_PTE_INVALID(table_base[index + i])`, `level < LEAF_TABLE_LEVEL`, +7 more |
| `0xfffffff0271091c4` | `0xfffffff0271094e4` | `63 → 63` | `1` | `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, `memory region HMAC mismatch!`, `/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E74787…` |
| `0xfffffff027112678` | `0xfffffff027112998` | `168 → 168` | `1` | `release_shared_root_pt`, `release_root_pt`, `release_user_root_pt`, `%s: rw_guard_release_shared: %p`, +7 more |
| `0xfffffff0271142dc` | `0xfffffff0271145fc` | `232 → 232` | `1` | `XNU_DEFAULT`, `sptm_guest_dispatch`, `%s: per-cpu last_avncr_paddr already set (%llx)`, `sptm.c`, +15 more |

<details>
<summary><i>View normalized instruction diffs (top 40 of 52)</i></summary>

##### `0xfffffff0270e3a70` → `0xfffffff0270e3a70` (1673 → 1766 instrs — refs: 'state->power_state', 'dart_id', 't8110dart.c')
```diff
  0xfffffff0270e3aa8: cmp w0, w8
- 0xfffffff0270e3aac: b.eq 0xfffffff0270e52fc
+ 0xfffffff0270e3aac: b.eq 0xfffffff0270e53c8
  0xfffffff0270e3ab8: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270e3abc: cbz x8, 0xfffffff0270e533c
+ 0xfffffff0270e3abc: cbz x8, 0xfffffff0270e5408
  0xfffffff0270e3ae4: cmp w10, #0x0
- 0xfffffff0270e3ae8: b.ne 0xfffffff0270e5440
+ 0xfffffff0270e3ae8: b.ne 0xfffffff0270e5540
  0xfffffff0270e3b50: ldrb w8, [x19, #0xc1c]
- 0xfffffff0270e3b54: tbz w8, #0x0, 0xfffffff0270e4ce4
+ 0xfffffff0270e3b54: tbz w8, #0x0, 0xfffffff0270e4db0
  0xfffffff0270e3b88: ldr x9, [x25]
- 0xfffffff0270e3b8c: cbz x9, 0xfffffff0270e4d9c
+ 0xfffffff0270e3b8c: cbz x9, 0xfffffff0270e4e68
  0xfffffff0270e3cb0: cmp x20, x8
- 0xfffffff0270e3cb4: b.hs 0xfffffff0270e4ee0
+ 0xfffffff0270e3cb4: b.hs 0xfffffff0270e4fac
  0xfffffff0270e3cb8: ldr x8, [x25]
- 0xfffffff0270e3cbc: cbz x8, 0xfffffff0270e4d9c
+ 0xfffffff0270e3cbc: cbz x8, 0xfffffff0270e4e68
  0xfffffff0270e3ce4: ldr w8, [x19, #0xbdc]
- 0xfffffff0270e3ce8: cbz w8, 0xfffffff0270e4cdc
+ 0xfffffff0270e3ce8: cbz w8, 0xfffffff0270e4da8
  0xfffffff0270e3d18: cmp x20, x8
- 0xfffffff0270e3d1c: b.hs 0xfffffff0270e4cdc
+ 0xfffffff0270e3d1c: b.hs 0xfffffff0270e4da8
  0xfffffff0270e3d3c: ldrb w8, [x9, #0x2a]
- 0xfffffff0270e3d40: cbz w8, 0xfffffff0270e4164
+ 0xfffffff0270e3d40: cbz w8, 0xfffffff0270e4160
  0xfffffff0270e3d54: strb w10, [x9, x8]
- 0xfffffff0270e3d58: b 0xfffffff0270e3e48
+ 0xfffffff0270e3d58: b 0xfffffff0270e3e44
  0xfffffff0270e3d60: ldrb w8, [x8, #0x2d1]
- 0xfffffff0270e3d64: tbz w8, #0x0, 0xfffffff0270e3e40
+ 0xfffffff0270e3d64: tbz w8, #0x0, 0xfffffff0270e3e3c
  0xfffffff0270e3d68: ldrb w8, [x19, #0xc30]
- 0xfffffff0270e3d6c: tbz w8, #0x0, 0xfffffff0270e3d9c
+ 0xfffffff0270e3d6c: tbz w8, #0x0, 0xfffffff0270e41f4
+ 0xfffffff0270e3d70: mrs x8, S3_6_C15_C8_0
+ 0xfffffff0270e3d74: cbz x8, 0xfffffff0270e4d80
+ 0xfffffff0270e3d78: mrs x8, S3_6_C15_C11_1
+ 0xfffffff0270e3d7c: mov w9, #0x0
+ 0xfffffff0270e3d80: mov w10, #0x1638
+ 0xfffffff0270e3d84: add x8, x8, x10
+ 0xfffffff0270e3d88: ldrb w8, [x8]
+ 0xfffffff0270e3d8c: mov w10, #0x1
+ 0xfffffff0270e3d90: orr w8, w10, w8, lsl #1
+ 0xfffffff0270e3d94: adrp x10, 0xfffffff027121000
+ 0xfffffff0270e3d98: ldr x10, [x10, #0x2e8]
+ 0xfffffff0270e3d9c: ldrb w11, [x19, #0xc36]
+ 0xfffffff0270e3da0: add x11, x11, x11, lsl #1
+ 0xfffffff0270e3da4: addpt x10, x10, x11, lsl #3
+ 0xfffffff0270e3da8: add x10, x10, #0x10
+ 0xfffffff0270e3dac: casab w9, w8, [x10]
+ 0xfffffff0270e3db0: cmp w9, #0x0
+ 0xfffffff0270e3db4: b.ne 0xfffffff0270e5594
+ 0xfffffff0270e3db8: ldrb w8, [x19, #0xc30]
+ 0xfffffff0270e3dbc: tbz w8, #0x0, 0xfffffff0270e5420
  ... (33 changed ops total, truncated)
```
##### `0xfffffff0270e5a38` → `0xfffffff0270e5bac` (689 → 793 instrs — refs: 't8110dart_read_dart_reg', '%s: dart %p (%s:%u): Invalid DART instance %u', 'down')
```diff
  0xfffffff0270e5a74: cmp w0, w9
- 0xfffffff0270e5a78: b.eq 0xfffffff0270e6390
+ 0xfffffff0270e5bec: b.eq 0xfffffff0270e65d8
  0xfffffff0270e5a90: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270e5a94: cbz x8, 0xfffffff0270e63cc
+ 0xfffffff0270e5c08: cbz x8, 0xfffffff0270e6614
  0xfffffff0270e5abc: cmp w10, #0x0
- 0xfffffff0270e5ac0: b.ne 0xfffffff0270e64a8
+ 0xfffffff0270e5c34: b.ne 0xfffffff0270e6748
  0xfffffff0270e5ac8: cmp w8, #0x3
- 0xfffffff0270e5acc: b.ne 0xfffffff0270e6148
+ 0xfffffff0270e5c40: b.ne 0xfffffff0270e6390
  0xfffffff0270e5ad0: ldrb w8, [x19, #0xc2e]
- 0xfffffff0270e5ad4: tbnz w8, #0x0, 0xfffffff0270e6420
+ 0xfffffff0270e5c48: tbnz w8, #0x0, 0xfffffff0270e6658
  0xfffffff0270e5ad8: ldr w8, [x19, #0xbdc]
- 0xfffffff0270e5adc: cbz w8, 0xfffffff0270e60a8
+ 0xfffffff0270e5c50: cbz w8, 0xfffffff0270e62f0
  0xfffffff0270e5af0: add x27, x19, #0x208
+ 0xfffffff0270e5c68: mov w28, #-0x1
  0xfffffff0270e5b0c: cmp x20, x8
- 0xfffffff0270e5b10: b.hs 0xfffffff0270e60a8
+ 0xfffffff0270e5c88: b.hs 0xfffffff0270e62f0
  0xfffffff0270e5b14: cmp w8, w20
- 0xfffffff0270e5b18: b.ls 0xfffffff0270e61f4
+ 0xfffffff0270e5c90: b.ls 0xfffffff0270e643c
  0xfffffff0270e5b3c: lsr x10, x10, #2
- 0xfffffff0270e5b40: mov w11, #-0x1
- 0xfffffff0270e5b44: str w11, [x9, x10, lsl #2]
+ 0xfffffff0270e5cb8: str w28, [x9, x10, lsl #2]
  0xfffffff0270e5b4c: mrs x11, DISR_EL1
- 0xfffffff0270e5b50: tbnz w11, #0x1f, 0xfffffff0270e6280
+ 0xfffffff0270e5cc4: tbnz w11, #0x1f, 0xfffffff0270e64c8
  0xfffffff0270e5b64: cmp x20, x8
- 0xfffffff0270e5b68: b.hs 0xfffffff0270e619c
+ 0xfffffff0270e5cdc: b.hs 0xfffffff0270e63e4
  0xfffffff0270e5b94: cmp x20, x8
- 0xfffffff0270e5b98: b.hs 0xfffffff0270e619c
+ 0xfffffff0270e5d0c: b.hs 0xfffffff0270e63e4
  0xfffffff0270e5c1c: mrs x11, DISR_EL1
- 0xfffffff0270e5c20: tbnz w11, #0x1f, 0xfffffff0270e62bc
+ 0xfffffff0270e5d94: tbnz w11, #0x1f, 0xfffffff0270e6504
  ... (15 changed ops total, truncated)
```
##### `0xfffffff0270ea434` → `0xfffffff0270ea748` (1045 → 1047 instrs — refs: '/chosen', 'debug-enabled', 'dart-clock-protection')
```diff
  0xfffffff0270ead64: ldr x19, [x8, #0x658]
- 0xfffffff0270ead68: cbz x19, 0xfffffff0270eb1ac
+ 0xfffffff0270eb07c: cbz x19, 0xfffffff0270eb4c8
  0xfffffff0270ead8c: cmp w0, #0x1
- 0xfffffff0270ead90: b.ne 0xfffffff0270eb1d4
+ 0xfffffff0270eb0a4: b.ne 0xfffffff0270eb4f0
  0xfffffff0270eadc8: cmp w8, #0x3
- 0xfffffff0270eadcc: b.ls 0xfffffff0270eb234
+ 0xfffffff0270eb0e0: b.ls 0xfffffff0270eb550
  0xfffffff0270eae0c: cmp w0, #0x1
- 0xfffffff0270eae10: b.ne 0xfffffff0270eb028
+ 0xfffffff0270eb124: b.ne 0xfffffff0270eb344
  0xfffffff0270eae44: ldur w8, [x29, #-0x5c]
- 0xfffffff0270eae48: cbz w8, 0xfffffff0270eb25c
+ 0xfffffff0270eb15c: cbz w8, 0xfffffff0270eb578
  0xfffffff0270eae68: cmp w10, w11
- 0xfffffff0270eae6c: b.ne 0xfffffff0270eb25c
+ 0xfffffff0270eb180: b.ne 0xfffffff0270eb578
  0xfffffff0270eae78: cmp w8, #0x5
- 0xfffffff0270eae7c: b.ls 0xfffffff0270eb284
+ 0xfffffff0270eb190: b.ls 0xfffffff0270eb5a0
  0xfffffff0270eae84: cmp w8, w10
- 0xfffffff0270eae88: b.hs 0xfffffff0270eb2ac
+ 0xfffffff0270eb19c: b.hs 0xfffffff0270eb5c8
  0xfffffff0270eae98: ldr x8, [x21, #0x2c8]
- 0xfffffff0270eae9c: cbz x8, 0xfffffff0270eb330
+ 0xfffffff0270eb1b0: cbz x8, 0xfffffff0270eb64c
  0xfffffff0270eaea4: cmp x9, #0x4, lsl #12
- 0xfffffff0270eaea8: b.hi 0xfffffff0270eb330
+ 0xfffffff0270eb1bc: b.hi 0xfffffff0270eb64c
  0xfffffff0270eaee8: strb w8, [x9, #0x2e1]
- 0xfffffff0270eaeec: b 0xfffffff0270eb028
+ 0xfffffff0270eb200: b 0xfffffff0270eb344
  0xfffffff0270eaf18: cmp w8, #0x3
- 0xfffffff0270eaf1c: b.ls 0xfffffff0270eb3e4
+ 0xfffffff0270eb230: b.ls 0xfffffff0270eb700
  0xfffffff0270eaf58: cmp w8, #0x8
- 0xfffffff0270eaf5c: b.ne 0xfffffff0270eb40c
+ 0xfffffff0270eb270: b.ne 0xfffffff0270eb728
  0xfffffff0270eaf9c: cmp w0, #0x1
- 0xfffffff0270eafa0: b.ne 0xfffffff0270eb028
+ 0xfffffff0270eb2b4: b.ne 0xfffffff0270eb344
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270eb488` → `0xfffffff0270eb7a4` (3363 → 3364 instrs — refs: 'dart-id', 'name', 'dart-sep')
```diff
  0xfffffff0270eb4b8: stur x8, [x29, #-0x60]
- 0xfffffff0270eb4bc: cbz x1, 0xfffffff0270ee0bc
+ 0xfffffff0270eb7d8: cbz x1, 0xfffffff0270ee3dc
  0xfffffff0270eb4f4: cmp w0, #0x1
- 0xfffffff0270eb4f8: b.ne 0xfffffff0270ee0d8
+ 0xfffffff0270eb814: b.ne 0xfffffff0270ee3f8
  0xfffffff0270eb500: cmp w8, #0x4
- 0xfffffff0270eb504: b.ne 0xfffffff0270ee104
+ 0xfffffff0270eb820: b.ne 0xfffffff0270ee424
  0xfffffff0270eb510: cmp w21, #0x100
- 0xfffffff0270eb514: b.hs 0xfffffff0270ee138
+ 0xfffffff0270eb830: b.hs 0xfffffff0270ee458
  0xfffffff0270eb524: cmn w8, #0x1
- 0xfffffff0270eb528: b.ne 0xfffffff0270ee168
+ 0xfffffff0270eb844: b.ne 0xfffffff0270ee488
  0xfffffff0270eb548: cmp w0, #0x1
- 0xfffffff0270eb54c: b.ne 0xfffffff0270ee194
+ 0xfffffff0270eb868: b.ne 0xfffffff0270ee4b4
  0xfffffff0270eb568: ldr x9, [x11, #0x2c8]
- 0xfffffff0270eb56c: cbz x9, 0xfffffff0270ee1c8
+ 0xfffffff0270eb888: cbz x9, 0xfffffff0270ee4e8
  0xfffffff0270eb57c: cmp x8, x10
- 0xfffffff0270eb580: b.lo 0xfffffff0270ee1c8
+ 0xfffffff0270eb89c: b.lo 0xfffffff0270ee4e8
  0xfffffff0270eb66c: ldrb w8, [x19, #0xc33]
- 0xfffffff0270eb670: tbnz w8, #0x0, 0xfffffff0270ee474
+ 0xfffffff0270eb98c: tbnz w8, #0x0, 0xfffffff0270ee794
  0xfffffff0270eb6a8: cmn w0, #0x1
- 0xfffffff0270eb6ac: b.eq 0xfffffff0270ee1c0
+ 0xfffffff0270eb9c8: b.eq 0xfffffff0270ee4e0
  0xfffffff0270eb6b4: cmp w8, #0x4
- 0xfffffff0270eb6b8: b.ne 0xfffffff0270ee05c
+ 0xfffffff0270eb9d4: b.ne 0xfffffff0270ee37c
  0xfffffff0270eb738: ldrb w8, [x19, #0xc1b]
- 0xfffffff0270eb73c: tbnz w8, #0x0, 0xfffffff0270ee4c0
+ 0xfffffff0270eba58: tbnz w8, #0x0, 0xfffffff0270ee7e0
  0xfffffff0270eb7a8: cmp w8, #0x10
- 0xfffffff0270eb7ac: b.ne 0xfffffff0270ee4e8
+ 0xfffffff0270ebac8: b.ne 0xfffffff0270ee808
  0xfffffff0270eb838: cmp w8, #0x4
- 0xfffffff0270eb83c: b.ne 0xfffffff0270ee05c
+ 0xfffffff0270ebb58: b.ne 0xfffffff0270ee37c
  ... (14 changed ops total, truncated)
```
##### `0xfffffff027103cdc` → `0xfffffff027103ffc` (1747 → 1747 instrs — refs: '/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4B', 'Could not find device tree in handoff region', '!(io_range->flags & HIB_PHYS_RANGE_FLAG_PROHIBITED)')
```diff
  0xfffffff027103eb4: adrp x0, 0xfffffff027017000
- 0xfffffff027103eb8: add x0, x0, #0x46
+ 0xfffffff0271041d8: add x0, x0, #0xfe
  0xfffffff027105570: adrp x0, 0xfffffff027017000
- 0xfffffff027105574: add x0, x0, #0x46
+ 0xfffffff027105894: add x0, x0, #0xfe
  0xfffffff027105690: adrp x0, 0xfffffff027017000
- 0xfffffff027105694: add x0, x0, #0x46
+ 0xfffffff0271059b4: add x0, x0, #0xfe
  0xfffffff0271056b0: adrp x0, 0xfffffff027017000
- 0xfffffff0271056b4: add x0, x0, #0x46
+ 0xfffffff0271059d4: add x0, x0, #0xfe
  0xfffffff0271056c8: adrp x0, 0xfffffff027017000
- 0xfffffff0271056cc: add x0, x0, #0x46
+ 0xfffffff0271059ec: add x0, x0, #0xfe
  0xfffffff0271056e4: adrp x0, 0xfffffff027017000
- 0xfffffff0271056e8: add x0, x0, #0x46
+ 0xfffffff027105a08: add x0, x0, #0xfe
  0xfffffff027105704: adrp x0, 0xfffffff027017000
- 0xfffffff027105708: add x0, x0, #0x46
+ 0xfffffff027105a28: add x0, x0, #0xfe
  0xfffffff02710571c: adrp x0, 0xfffffff027017000
- 0xfffffff027105720: add x0, x0, #0x46
+ 0xfffffff027105a40: add x0, x0, #0xfe
  0xfffffff027105738: adrp x0, 0xfffffff027017000
- 0xfffffff02710573c: add x0, x0, #0x46
+ 0xfffffff027105a5c: add x0, x0, #0xfe
  0xfffffff027105750: adrp x0, 0xfffffff027017000
- 0xfffffff027105754: add x0, x0, #0x46
+ 0xfffffff027105a74: add x0, x0, #0xfe
  0xfffffff02710576c: adrp x0, 0xfffffff027017000
- 0xfffffff027105770: add x0, x0, #0x46
+ 0xfffffff027105a90: add x0, x0, #0xfe
  0xfffffff027105784: adrp x0, 0xfffffff027017000
- 0xfffffff027105788: add x0, x0, #0x46
+ 0xfffffff027105aa8: add x0, x0, #0xfe
  0xfffffff02710579c: adrp x0, 0xfffffff027017000
- 0xfffffff0271057a0: add x0, x0, #0x46
+ 0xfffffff027105ac0: add x0, x0, #0xfe
  0xfffffff0271057b8: adrp x0, 0xfffffff027017000
- 0xfffffff0271057bc: add x0, x0, #0x46
+ 0xfffffff027105adc: add x0, x0, #0xfe
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0271069b0` → `0xfffffff027106cd0` (2240 → 2240 instrs — refs: 'key-sptm-ctrr', 'key-xnu-ctrr', 'key-exclave-original')
```diff
  0xfffffff027108038: adrp x0, 0xfffffff027017000
- 0xfffffff02710803c: add x0, x0, #0x46
+ 0xfffffff02710835c: add x0, x0, #0xfe
  0xfffffff027108070: adrp x0, 0xfffffff027017000
- 0xfffffff027108074: add x0, x0, #0x46
+ 0xfffffff027108394: add x0, x0, #0xfe
  0xfffffff0271080b8: adrp x0, 0xfffffff027017000
- 0xfffffff0271080bc: add x0, x0, #0x46
+ 0xfffffff0271083dc: add x0, x0, #0xfe
  0xfffffff027108a2c: adrp x0, 0xfffffff027017000
- 0xfffffff027108a30: add x0, x0, #0x46
+ 0xfffffff027108d50: add x0, x0, #0xfe
  0xfffffff027108a64: adrp x0, 0xfffffff027017000
- 0xfffffff027108a68: add x0, x0, #0x46
+ 0xfffffff027108d88: add x0, x0, #0xfe
  0xfffffff027108a9c: adrp x0, 0xfffffff027017000
- 0xfffffff027108aa0: add x0, x0, #0x46
+ 0xfffffff027108dc0: add x0, x0, #0xfe
  0xfffffff027108ad4: adrp x0, 0xfffffff027017000
- 0xfffffff027108ad8: add x0, x0, #0x46
+ 0xfffffff027108df8: add x0, x0, #0xfe
  0xfffffff027108b20: adrp x0, 0xfffffff027017000
- 0xfffffff027108b24: add x0, x0, #0x46
+ 0xfffffff027108e44: add x0, x0, #0xfe
  0xfffffff027108bcc: adrp x0, 0xfffffff027017000
- 0xfffffff027108bd0: add x0, x0, #0x46
+ 0xfffffff027108ef0: add x0, x0, #0xfe
```
##### `0xfffffff0270f7864` → `0xfffffff0270f7b84` (3402 → 3402 instrs — refs: '/', '/defaults', 'pmap-io-ranges')
```diff
  0xfffffff0270f8fc8: adrp x0, 0xfffffff027007000
- 0xfffffff0270f8fcc: add x0, x0, #0xd48
+ 0xfffffff0270f92ec: add x0, x0, #0xd48
  0xfffffff0270f9478: adrp x0, 0xfffffff027007000
- 0xfffffff0270f947c: add x0, x0, #0xd48
+ 0xfffffff0270f979c: add x0, x0, #0xd48
  0xfffffff0270face4: adrp x0, 0xfffffff027007000
- 0xfffffff0270face8: add x0, x0, #0xd48
+ 0xfffffff0270fb008: add x0, x0, #0xd48
  0xfffffff0270fad00: adrp x0, 0xfffffff027007000
- 0xfffffff0270fad04: add x0, x0, #0xd48
+ 0xfffffff0270fb024: add x0, x0, #0xd48
  0xfffffff0270fad1c: adrp x0, 0xfffffff027007000
- 0xfffffff0270fad20: add x0, x0, #0xd48
+ 0xfffffff0270fb040: add x0, x0, #0xd48
  0xfffffff0270fad70: adrp x0, 0xfffffff027007000
- 0xfffffff0270fad74: add x0, x0, #0xd48
+ 0xfffffff0270fb094: add x0, x0, #0xd48
```
##### `0xfffffff0270e559c` → `0xfffffff0270e5710` (102 → 102 instrs — refs: 't8110dart_set_ps_wr_dis', '/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4B', '%s: dart %s:%s:%d: Failed to set WR_DIS bit')
```diff
  0xfffffff0270e5660: adrp x10, 0xfffffff02700b000
- 0xfffffff0270e5664: add x10, x10, #0x60f
+ 0xfffffff0270e57d8: add x10, x10, #0x60f
  0xfffffff0270e56a0: adrp x10, 0xfffffff02700b000
- 0xfffffff0270e56a4: add x10, x10, #0x60f
+ 0xfffffff0270e5818: add x10, x10, #0x60f
  0xfffffff0270e56cc: adrp x10, 0xfffffff02700b000
- 0xfffffff0270e56d0: add x10, x10, #0x60f
+ 0xfffffff0270e5844: add x10, x10, #0x60f
  0xfffffff0270e5718: adrp x10, 0xfffffff02700b000
- 0xfffffff0270e571c: add x10, x10, #0x60f
+ 0xfffffff0270e5890: add x10, x10, #0x60f
```
##### `0xfffffff0270d45e0` → `0xfffffff0270d45e0` (67 → 67 instrs — refs: 'chosen/hibernation', '/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4B', 'chosen/hibernation node not found in DT for key')
```diff
  0xfffffff0270d4628: adrp x0, 0xfffffff027007000
- 0xfffffff0270d462c: add x0, x0, #0xd48
+ 0xfffffff0270d462c: add x0, x0, #0xd48
  0xfffffff0270d4688: adrp x0, 0xfffffff027007000
- 0xfffffff0270d468c: add x0, x0, #0xd48
+ 0xfffffff0270d468c: add x0, x0, #0xd48
  0xfffffff0270d46b0: adrp x0, 0xfffffff027007000
- 0xfffffff0270d46b4: add x0, x0, #0xd48
+ 0xfffffff0270d46b4: add x0, x0, #0xd48
```
##### `0xfffffff027103780` → `0xfffffff027103aa0` (23 → 23 instrs)
```diff
  0xfffffff027103798: mov x1, #0x0
- 0xfffffff02710379c: adr x30, 0xfffffff0271037a4
+ 0xfffffff027103abc: adr x30, 0xfffffff027103ac4
  0xfffffff0271037b0: mov x1, #0x0
- 0xfffffff0271037b4: adr x30, 0xfffffff0271037bc
+ 0xfffffff027103ad4: adr x30, 0xfffffff027103adc
  0xfffffff0271037cc: mov x1, #0x0
- 0xfffffff0271037d0: adr x30, 0xfffffff0271037d8
+ 0xfffffff027103af0: adr x30, 0xfffffff027103af8
```
##### `0xfffffff0270d523c` → `0xfffffff0270d523c` (362 → 362 instrs — refs: '/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4B', 'key is all-zero', 'key not found in DT')
```diff
  0xfffffff0270d529c: adrp x0, 0xfffffff027007000
- 0xfffffff0270d52a0: add x0, x0, #0xd48
+ 0xfffffff0270d52a0: add x0, x0, #0xd48
  0xfffffff0270d57cc: adrp x0, 0xfffffff027007000
- 0xfffffff0270d57d0: add x0, x0, #0xd48
+ 0xfffffff0270d57d0: add x0, x0, #0xd48
```
##### `0xfffffff0270dfbac` → `0xfffffff0270dfbac` (210 → 210 instrs — refs: 'gen3_tlbi_cmd_payload_insert_field', '/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4B', '%s: dart %s:%s:%d: error, value (0x%016llx_%016llx) exceeds ')
```diff
  0xfffffff0270dfdb4: adrp x10, 0xfffffff02700b000
- 0xfffffff0270dfdb8: add x10, x10, #0x60f
+ 0xfffffff0270dfdb8: add x10, x10, #0x60f
  0xfffffff0270dfde8: adrp x10, 0xfffffff02700b000
- 0xfffffff0270dfdec: add x10, x10, #0x60f
+ 0xfffffff0270dfdec: add x10, x10, #0x60f
```
##### `0xfffffff0270dfef4` → `0xfffffff0270dfef4` (335 → 335 instrs — refs: 't8110dart_write_dart_reg', '%s: dart %p (%s:%u): Invalid DART instance %u', 'pio_write_synchronize_serror')
```diff
  0xfffffff0270e002c: ldrb w11, [x19, #0xc18]
- 0xfffffff0270e0030: cmp w11, #0x3
- 0xfffffff0270e0034: b.ne 0xfffffff0270e0284
+ 0xfffffff0270e0030: cmp w11, #0x2
+ 0xfffffff0270e0034: b.eq 0xfffffff0270e0284
```
##### `0xfffffff0270ee914` → `0xfffffff0270eec34` (41 → 41 instrs — refs: 'state', 'dart_assert_prop_size', '/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4B')
```diff
  0xfffffff0270ee950: adrp x10, 0xfffffff02700b000
- 0xfffffff0270ee954: add x10, x10, #0x60f
+ 0xfffffff0270eec74: add x10, x10, #0x60f
  0xfffffff0270ee99c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270ee9a0: add x10, x10, #0x60f
+ 0xfffffff0270eecc0: add x10, x10, #0x60f
```
##### `0xfffffff0270d1f04` → `0xfffffff0270d1f04` (93 → 93 instrs — refs: 'SPTM-820.40.24|2026-10-03:14:50:35.671934|', 'SPTM-820.40.24|2026-10-03:20:11:40.632663|')
```diff
  0xfffffff0270d2068: adrp x8, 0xfffffff02701a000
- 0xfffffff0270d206c: add x8, x8, #0x8aa
+ 0xfffffff0270d206c: add x8, x8, #0x962
```
##### `0xfffffff0270df5ec` → `0xfffffff0270df5ec` (60 → 60 instrs — refs: 'state', 't8110dart_write_dart_reg', '/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4B')
```diff
  0xfffffff0270df66c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270df670: add x10, x10, #0x60f
+ 0xfffffff0270df670: add x10, x10, #0x60f
```
##### `0xfffffff0270e0430` → `0xfffffff0270e0430` (142 → 142 instrs — refs: 't8110dart_read_dart_reg', '%s: dart %p (%s:%u): Invalid DART instance %u', 'state')
```diff
  0xfffffff0270e0598: adrp x10, 0xfffffff02700b000
- 0xfffffff0270e059c: add x10, x10, #0x60f
+ 0xfffffff0270e059c: add x10, x10, #0x60f
```
##### `0xfffffff0270e1f44` → `0xfffffff0270e1f44` (17 → 17 instrs — refs: 'state', 't8110dart_sid_is_valid', '/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4B')
```diff
  0xfffffff0270e1f68: adrp x10, 0xfffffff02700b000
- 0xfffffff0270e1f6c: add x10, x10, #0x60f
+ 0xfffffff0270e1f6c: add x10, x10, #0x60f
```
##### `0xfffffff0270e1fb8` → `0xfffffff0270e1fb8` (17 → 17 instrs — refs: 'state', 't8110dart_sid_is_valid_apf_remap', '/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4B')
```diff
  0xfffffff0270e1fdc: adrp x10, 0xfffffff02700b000
- 0xfffffff0270e1fe0: add x10, x10, #0x60f
+ 0xfffffff0270e1fe0: add x10, x10, #0x60f
```
##### `0xfffffff0270e3844` → `0xfffffff0270e3844` (70 → 70 instrs — refs: 'state', 't8110dart_verify_bypass', '/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4B')
```diff
  0xfffffff0270e38ec: adrp x10, 0xfffffff02700b000
- 0xfffffff0270e38f0: add x10, x10, #0x60f
+ 0xfffffff0270e38f0: add x10, x10, #0x60f
```
##### `0xfffffff0270e395c` → `0xfffffff0270e395c` (69 → 69 instrs — refs: 'state', 't8110dart_read_dapf_reg', '/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4B')
```diff
  0xfffffff0270e39d0: adrp x10, 0xfffffff02700b000
- 0xfffffff0270e39d4: add x10, x10, #0x60f
+ 0xfffffff0270e39d4: add x10, x10, #0x60f
```
##### `0xfffffff0270e5494` → `0xfffffff0270e5608` (66 → 66 instrs — refs: 'state', 't8110dart_write_piogw_reg', '%s: dart %p (%s:%u): Invalid PIOGW instance %u')
```diff
  0xfffffff0270e5558: adrp x10, 0xfffffff02700b000
- 0xfffffff0270e555c: add x10, x10, #0x60f
+ 0xfffffff0270e56d0: add x10, x10, #0x60f
```
##### `0xfffffff0270e5734` → `0xfffffff0270e58a8` (66 → 66 instrs — refs: 'state', 't8110dart_write_gapf_reg', '%s: dart %p (%s:%u): Invalid GAPF instance %u')
```diff
  0xfffffff0270e57f8: adrp x10, 0xfffffff02700b000
- 0xfffffff0270e57fc: add x10, x10, #0x60f
+ 0xfffffff0270e5970: add x10, x10, #0x60f
```
##### `0xfffffff0270e583c` → `0xfffffff0270e59b0` (74 → 74 instrs — refs: 'state', 't8110dart_write_dapf_reg', '/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4B')
```diff
  0xfffffff0270e58cc: adrp x10, 0xfffffff02700b000
- 0xfffffff0270e58d0: add x10, x10, #0x60f
+ 0xfffffff0270e5a44: add x10, x10, #0x60f
```
##### `0xfffffff0270e5964` → `0xfffffff0270e5ad8` (53 → 53 instrs — refs: 'state', 't8110dart_read_dart_reg', '/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4B')
```diff
  0xfffffff0270e59c0: adrp x10, 0xfffffff02700b000
- 0xfffffff0270e59c4: add x10, x10, #0x60f
+ 0xfffffff0270e5b38: add x10, x10, #0x60f
```
##### `0xfffffff0270e6d44` → `0xfffffff0270e7058` (231 → 231 instrs — refs: 'level', 'tte->raw', 't8110dart.c')
```diff
  0xfffffff0270e7020: adrp x10, 0xfffffff02700b000
- 0xfffffff0270e7024: add x10, x10, #0x60f
+ 0xfffffff0270e7338: add x10, x10, #0x60f
```
##### `0xfffffff0270e70e0` → `0xfffffff0270e73f4` (205 → 205 instrs — refs: 't8110dart_invalidate_tlb_by_dva', 'state', 't8110dart_invalidate_tlb')
```diff
  0xfffffff0270e72ac: adrp x10, 0xfffffff02700b000
- 0xfffffff0270e72b0: add x10, x10, #0x60f
+ 0xfffffff0270e75c4: add x10, x10, #0x60f
```
##### `0xfffffff0270e8d60` → `0xfffffff0270e9074` (257 → 257 instrs — refs: 't8110dart_verify_sid_config', '%s: dart %p (%s:%u): DART instance %u: SID_CONFIG[%u] 0x%08x', 't8110dart_write_dart_reg')
```diff
  0xfffffff0270e9018: adrp x10, 0xfffffff02700b000
- 0xfffffff0270e901c: add x10, x10, #0x60f
+ 0xfffffff0270e9330: add x10, x10, #0x60f
```
##### `0xfffffff0270ea1a0` → `0xfffffff0270ea4b4` (165 → 165 instrs — refs: 't8110dart.c', 't8110dart_retype_in', '%s(%s:%d) - new_type(%s)\n')
```diff
  0xfffffff0270ea408: adrp x10, 0xfffffff02700b000
- 0xfffffff0270ea40c: add x10, x10, #0x60f
+ 0xfffffff0270ea720: add x10, x10, #0x60f
```
##### `0xfffffff0270eeae4` → `0xfffffff0270eee04` (715 → 715 instrs — refs: 'apf-bypass', '%s-%d', 'vm-base')
```diff
  0xfffffff0270ef2fc: adrp x10, 0xfffffff02700b000
- 0xfffffff0270ef300: add x10, x10, #0x60f
+ 0xfffffff0270ef620: add x10, x10, #0x60f
```
##### `0xfffffff0271022ec` → `0xfffffff02710260c` (361 → 361 instrs — refs: 'dispatch.c', 'dispatch_state_machine', '%s(%s:%d) - txm_stack(%#llx), phys_type(%u), domain(%s), tab')
```diff
  0xfffffff027102880: mov w17, #0xd7e1
- 0xfffffff027102884: adr x30, 0xfffffff02710288c
+ 0xfffffff027102ba4: adr x30, 0xfffffff027102bac
```
##### `0xfffffff027102890` → `0xfffffff027102bb0` (36 → 36 instrs — refs: 'handle_exception_action', '%s: xnu_exc_return_handler not registered', '%s: vector_type not valid')
```diff
  0xfffffff027102910: mov x1, x9
- 0xfffffff027102914: adr x30, 0xfffffff02710291c
+ 0xfffffff027102c34: adr x30, 0xfffffff027102c3c
```
##### `0xfffffff027102d34` → `0xfffffff027103054` (104 → 104 instrs — refs: 'dispatch.c', 'dispatch_cmd_call_from_xnu_handler', '%s(%s:%d) - caller_domain(%s), domain_id(%u), table(%s), end')
```diff
  0xfffffff027102ec4: mov x1, x9
- 0xfffffff027102ec8: adr x30, 0xfffffff027102ed0
+ 0xfffffff0271031e8: adr x30, 0xfffffff0271031f0
```
##### `0xfffffff027102ed4` → `0xfffffff0271031f4` (15 → 15 instrs)
```diff
  0xfffffff027102f00: mov x1, x8
- 0xfffffff027102f04: adr x30, 0xfffffff027102f0c
+ 0xfffffff027103224: adr x30, 0xfffffff02710322c
```
##### `0xfffffff0271034a0` → `0xfffffff0271037c0` (172 → 172 instrs — refs: 'get_callee_state', '%s: [SPTM Dispatch] Invalid hop count in get_callee_state. h', 'dispatch_cmd_handler')
```diff
  0xfffffff027103740: mov x1, #0x0
- 0xfffffff027103744: adr x30, 0xfffffff02710374c
+ 0xfffffff027103a64: adr x30, 0xfffffff027103a6c
```
##### `0xfffffff0271037dc` → `0xfffffff027103afc` (82 → 82 instrs — refs: 'dispatch_cmd_exception_saved_from_sk', '%s: Unexpected current_hop %llu (vector_type=%s (%u), dispat', '%s: Invalid exception vector type: %s (%u) (current_hop=%llu')
```diff
  0xfffffff027103914: mov x1, x9
- 0xfffffff027103918: adr x30, 0xfffffff027103920
+ 0xfffffff027103c38: adr x30, 0xfffffff027103c40
```
##### `0xfffffff027103b5c` → `0xfffffff027103e7c` (10 → 10 instrs)
```diff
  0xfffffff027103b74: mov x1, #0x0
- 0xfffffff027103b78: adr x30, 0xfffffff027103b80
+ 0xfffffff027103e98: adr x30, 0xfffffff027103ea0
```
##### `0xfffffff027103b84` → `0xfffffff027103ea4` (7 → 7 instrs)
```diff
  0xfffffff027103b90: mov x1, x8
- 0xfffffff027103b94: adr x30, 0xfffffff027103b9c
+ 0xfffffff027103eb4: adr x30, 0xfffffff027103ebc
```
##### `0xfffffff027103ba0` → `0xfffffff027103ec0` (9 → 9 instrs)
```diff
  0xfffffff027103bb4: mov x1, #0x1
- 0xfffffff027103bb8: adr x30, 0xfffffff027103bc0
+ 0xfffffff027103ed8: adr x30, 0xfffffff027103ee0
```
##### `0xfffffff027103c08` → `0xfffffff027103f28` (14 → 14 instrs)
```diff
  0xfffffff027103c30: mov x1, x19
- 0xfffffff027103c34: adr x30, 0xfffffff027103c3c
+ 0xfffffff027103f54: adr x30, 0xfffffff027103f5c
```
</details>
