# SPTM High-Level Diff: 27.3 (24C69) → 27.4 beta (24D5036h)

| Property | Old | New |
| :--- | :--- | :--- |
| **Binary Name** | `sptm.t8140.release` | `sptm.t8140.release` |
| **UUID** | `7374E0D8-3EBE-3CAF-81C0-4931443DF5B2` | `FEA89F82-1318-3124-8F51-4A22EC794FE5` |
| **File Size** | `1,212,448` B | `1,212,448` B |
| **Semantic Strings** | `2562` | `2562` (+1 / -1) |

## Segment & Section Deltas

| Section | Old Size | New Size | Delta |
| :--- | ---: | ---: | ---: |
| `__TEXT.__cstring` | `0x15cdb` (89307) | `0x15cda` (89306) | `-1` |
| `__TEXT.__const` | `0xa74` (2676) | `0xa74` (2676) | `0` |
| `__TEXT.__binname` | `0x40` (64) | `0x40` (64) | `0` |
| `__TEXT.__chain_starts` | `0x14` (20) | `0x14` (20) | `0` |
| `__DATA_CONST.__const` | `0x7c00` (31744) | `0x7c00` (31744) | `0` |
| `__LATE_CONST.__late_const` | `0x70880` (460928) | `0x70880` (460928) | `0` |
| `__TEXT_EXEC.__text` | `0x611c4` (397764) | `0x611f4` (397812) | `+48` |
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
+ SPTM-820.80.2|2026-12-02:01:28:33.817342|
- SPTM-820.60.12|2026-11-14:16:07:45.331772|
```

### __TEXT_EXEC.__text Function Diff

- **Functions**: `591` → `591` (`identical=535`, `changed=56`, `added=0`, `removed=0`)

#### Changed Functions

| Old VA | New VA | Instrs (Old → New) | Changed Ops | Referenced Strings |
| :--- | :--- | :---: | ---: | :--- |
| `0xfffffff0270e5edc` | `0xfffffff0270e5ee0` | `134 → 148` | `20` | `XNU_CPUTRACE_VA_BUFFER`, `iommu_set_page_pinned_state`, `%s: Only CPUTrace is allowed to call %s() with type %u - %s/%s`, `sptm_types.c`, +8 more |
| `0xfffffff0270e2104` | `0xfffffff0270e2104` | `89 → 90` | `15` | `sptm_types.c`, `frame_acquire`, `%s(%s:%d) - fte(%p), paddr(%#llx), fte->type(%s), fte->in_flight…`, `INVALID_FRAME_TYPE` |
| `0xfffffff0270f0844` | `0xfffffff0270f0880` | `734 → 731` | `15` | `crt_mapcnt_inc`, `release_shared_root_pt`, `release_root_pt`, `cpu_root_table_tsd`, +40 more |
| `0xfffffff0270e88b0` | `0xfffffff0270e88ec` | `1773 → 1773` | `14` | `/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A0122…`, `Could not find device tree in handoff region`, `!(io_range->flags & HIB_PHYS_RANGE_FLAG_PROHIBITED)`, `chosen/memory-map`, +54 more |
| `0xfffffff0270cea60` | `0xfffffff0270cea60` | `943 → 943` | `9` | `/chosen`, `debug-enabled`, `dart-clock-protection`, `dart-ps-wr-dis-entries`, +19 more |
| `0xfffffff0270cf91c` | `0xfffffff0270cf91c` | `3378 → 3378` | `9` | `dart-id`, `name`, `dart-sep`, `txm-secure-channel-base`, +167 more |
| `0xfffffff0270eb634` | `0xfffffff0270eb670` | `2283 → 2283` | `9` | `key-sptm-ctrr`, `key-xnu-ctrr`, `key-exclave-original`, `key-exclave`, +37 more |
| `0xfffffff0270dc6d4` | `0xfffffff0270dc6d4` | `3481 → 3481` | `6` | `/`, `/defaults`, `pmap-io-ranges`, `dynamic iboot`, +97 more |
| `0xfffffff0270c9740` | `0xfffffff0270c9740` | `97 → 97` | `4` | `t8110dart_set_ps_wr_dis`, `/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A0122…`, `%s: dart %s:%s:%d: Failed to set WR_DIS bit`, `dart_ps_wr_dis_map`, +6 more |
| `0xfffffff0270b8634` | `0xfffffff0270b8634` | `67 → 67` | `3` | `chosen/hibernation`, `/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A0122…`, `chosen/hibernation node not found in DT for key`, `key has unexpected size`, +2 more |
| `0xfffffff0270c7b08` | `0xfffffff0270c7b08` | `1742 → 1742` | `3` | `state->power_state`, `dart_id`, `t8110dart.c`, `sptm_t8110dart_powerup`, +65 more |
| `0xfffffff0270c9bbc` | `0xfffffff0270c9bbc` | `839 → 839` | `3` | `t8110dart_read_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `down`, `sptm_t8110dart_disable_clock_protection`, +38 more |
| `0xfffffff0270e8354` | `0xfffffff0270e8390` | `23 → 23` | `3` | — |
| `0xfffffff0270b92f0` | `0xfffffff0270b92f0` | `378 → 378` | `2` | `/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A0122…`, `key is all-zero`, `key not found in DT`, `/Library/Caches/com.apple.xbs/84D84196-F073-4669-BA2D-7715468531…` |
| `0xfffffff0270d2de4` | `0xfffffff0270d2de4` | `41 → 41` | `2` | `state`, `dart_assert_prop_size`, `/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A0122…`, `%s: dart %s:%s:%d: %s == NULL`, +3 more |
| `0xfffffff0270b60d0` | `0xfffffff0270b60d0` | `84 → 84` | `1` | `SPTM-820.80.2\|2026-12-02:01:28:33.817342\|`, `SPTM-820.60.12\|2026-11-14:16:07:45.331772\|` |
| `0xfffffff0270c38c4` | `0xfffffff0270c38c4` | `59 → 59` | `1` | `state`, `t8110dart_write_dart_reg`, `/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A0122…`, `%s: dart %s:%s:%d: %s == NULL`, +4 more |
| `0xfffffff0270c436c` | `0xfffffff0270c436c` | `147 → 147` | `1` | `t8110dart_read_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `state`, `t8110dart_poll`, +6 more |
| `0xfffffff0270c5f78` | `0xfffffff0270c5f78` | `17 → 17` | `1` | `state`, `t8110dart_sid_is_valid`, `/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A0122…`, `%s: dart %s:%s:%d: %s == NULL`, +1 more |
| `0xfffffff0270c5fec` | `0xfffffff0270c5fec` | `17 → 17` | `1` | `state`, `t8110dart_sid_is_valid_apf_remap`, `/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A0122…`, `%s: dart %s:%s:%d: %s == NULL`, +1 more |
| `0xfffffff0270c78d8` | `0xfffffff0270c78d8` | `71 → 71` | `1` | `state`, `t8110dart_verify_bypass`, `/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A0122…`, `%s: dart %s:%s:%d: %s == NULL`, +4 more |
| `0xfffffff0270c79f4` | `0xfffffff0270c79f4` | `69 → 69` | `1` | `state`, `t8110dart_read_dapf_reg`, `/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A0122…`, `%s: dart %s:%s:%d: %s == NULL`, +5 more |
| `0xfffffff0270c9640` | `0xfffffff0270c9640` | `64 → 64` | `1` | `state`, `t8110dart_write_piogw_reg`, `%s: dart %p (%s:%u): Invalid PIOGW instance %u`, `state->piogws[instance].register_base`, +5 more |
| `0xfffffff0270c98c4` | `0xfffffff0270c98c4` | `64 → 64` | `1` | `state`, `t8110dart_write_gapf_reg`, `%s: dart %p (%s:%u): Invalid GAPF instance %u`, `state->gapfs[instance].register_base`, +5 more |
| `0xfffffff0270c99c4` | `0xfffffff0270c99c4` | `72 → 72` | `1` | `state`, `t8110dart_write_dapf_reg`, `/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A0122…`, `%s: dart %s:%s:%d: %s == NULL`, +5 more |
| `0xfffffff0270c9ae4` | `0xfffffff0270c9ae4` | `54 → 54` | `1` | `state`, `t8110dart_read_dart_reg`, `/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A0122…`, `%s: dart %s:%s:%d: %s == NULL`, +4 more |
| `0xfffffff0270cb148` | `0xfffffff0270cb148` | `243 → 243` | `1` | `level`, `tte->raw`, `t8110dart.c`, `t8110dart_walk_tables`, +7 more |
| `0xfffffff0270cb514` | `0xfffffff0270cb514` | `249 → 249` | `1` | `t8110dart_invalidate_tlb_by_dva`, `state`, `t8110dart_invalidate_tlb`, `/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A0122…`, +13 more |
| `0xfffffff0270cd394` | `0xfffffff0270cd394` | `265 → 265` | `1` | `t8110dart_verify_sid_config`, `%s: dart %p (%s:%u): DART instance %u: SID_CONFIG[%u] 0x%08x doe…`, `t8110dart_write_dart_reg`, `pio_write_verify_llc_err_inf_nrec`, +19 more |
| `0xfffffff0270ce7cc` | `0xfffffff0270ce7cc` | `165 → 165` | `1` | `t8110dart.c`, `t8110dart_retype_in`, `%s(%s:%d) - new_type(%s)\n`, `dart_id`, +10 more |
| `0xfffffff0270d2fb4` | `0xfffffff0270d2fb4` | `720 → 720` | `1` | `apf-bypass`, `%s-%d`, `vm-base`, `vm-size`, +33 more |
| `0xfffffff0270e6e6c` | `0xfffffff0270e6ea8` | `371 → 371` | `1` | `dispatch.c`, `dispatch_state_machine`, `%s(%s:%d) - txm_stack(%#llx), phys_type(%u), domain(%s), table(%…`, `INVALID_DISPATCH_STATE`, +20 more |
| `0xfffffff0270e7438` | `0xfffffff0270e7474` | `38 → 38` | `1` | `handle_exception_action`, `%s: xnu_exc_return_handler not registered`, `%s: vector_type not valid` |
| `0xfffffff0270e78e8` | `0xfffffff0270e7924` | `106 → 106` | `1` | `dispatch.c`, `dispatch_cmd_call_from_xnu_handler`, `%s(%s:%d) - caller_domain(%s), domain_id(%u), table(%s), endpoin…`, `SPTM_DISPATCH_TABLE_XNU_BOOTSTRAP`, +2 more |
| `0xfffffff0270e7a90` | `0xfffffff0270e7acc` | `17 → 17` | `1` | — |
| `0xfffffff0270e805c` | `0xfffffff0270e8098` | `178 → 178` | `1` | `get_callee_state`, `%s: [SPTM Dispatch] Invalid hop count in get_callee_state. hop_c…`, `dispatch_cmd_handler`, `%s: Invalid calling_exec_mode %u`, +4 more |
| `0xfffffff0270e83b0` | `0xfffffff0270e83ec` | `82 → 82` | `1` | `dispatch_cmd_exception_saved_from_sk`, `%s: Unexpected current_hop %llu (vector_type=%s (%u), dispatch_s…`, `%s: Invalid exception vector type: %s (%u) (current_hop=%llu, di…`, `INVALID_VECTOR_TYPE`, +1 more |
| `0xfffffff0270e8730` | `0xfffffff0270e876c` | `10 → 10` | `1` | — |
| `0xfffffff0270e8758` | `0xfffffff0270e8794` | `7 → 7` | `1` | — |
| `0xfffffff0270e8774` | `0xfffffff0270e87b0` | `9 → 9` | `1` | — |
| `0xfffffff0270e87dc` | `0xfffffff0270e8818` | `14 → 14` | `1` | — |
| `0xfffffff0270e8814` | `0xfffffff0270e8850` | `7 → 7` | `1` | — |
| `0xfffffff0270e8830` | `0xfffffff0270e886c` | `8 → 8` | `1` | — |
| `0xfffffff0270e8850` | `0xfffffff0270e888c` | `9 → 9` | `1` | — |
| `0xfffffff0270e8874` | `0xfffffff0270e88b0` | `8 → 8` | `1` | — |
| `0xfffffff0270e8894` | `0xfffffff0270e88d0` | `7 → 7` | `1` | — |
| `0xfffffff0270ea464` | `0xfffffff0270ea4a0` | `24 → 24` | `1` | `/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A0122…`, ` Assertion failed: `, `/Library/Caches/com.apple.xbs/84D84196-F073-4669-BA2D-7715468531…` |
| `0xfffffff0270ea9d8` | `0xfffffff0270eaa14` | `122 → 122` | `1` | `!sptm_add_overflow(count, offset, &total_count)`, `!sptm_add_overflow(page, count, &total_count)`, `!sptm_add_overflow(bitmap->last_page, 1, &total_count)`, `!sptm_add_overflow(next_free_in_bank, bitmap_count, &total_count…`, +6 more |
| `0xfffffff0270eb024` | `0xfffffff0270eb060` | `92 → 92` | `1` | `(hib_ctx->page_list != NULL) && (hib_ctx->next_free_page != 0)`, `/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A0122…`, `Invalid bitmap page attempted to be allocated`, `hib_ctx->restore_slide != 0`, +4 more |
| `0xfffffff0270eb194` | `0xfffffff0270eb1d0` | `146 → 146` | `1` | `/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A0122…`, ` Assertion failed: `, `IS_PTE_INVALID(table_base[index + i])`, `level < LEAF_TABLE_LEVEL`, +7 more |
| `0xfffffff0270edf1c` | `0xfffffff0270edf58` | `63 → 63` | `1` | `/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A0122…`, `memory region HMAC mismatch!`, `/Library/Caches/com.apple.xbs/84D84196-F073-4669-BA2D-7715468531…` |
| `0xfffffff0270f143c` | `0xfffffff0270f146c` | `462 → 462` | `1` | `release_shared_root_pt`, `release_root_pt`, `parent_tte`, `parent_ttep`, +26 more |
| `0xfffffff0270f4c54` | `0xfffffff0270f4c84` | `145 → 145` | `1` | `cpu_root_table_tsd`, `%s: Type (%s) class of FTE (%p) does not match the type class of…`, `shared_root_fte`, `sptm.c`, +14 more |
| `0xfffffff0270f4e98` | `0xfffffff0270f4ec8` | `306 → 306` | `1` | `user_root_fte`, `sptm.c`, `sptm_set_shared_region`, `%s(%s:%d) - %s(%#llx)\n`, +21 more |
| `0xfffffff0270f6d08` | `0xfffffff0270f6d38` | `168 → 168` | `1` | `release_shared_root_pt`, `release_root_pt`, `release_user_root_pt`, `%s: rw_guard_release_shared: %p`, +7 more |
| `0xfffffff0270f8040` | `0xfffffff0270f8070` | `232 → 232` | `1` | `XNU_DEFAULT`, `sptm_guest_dispatch`, `%s: per-cpu last_avncr_paddr already set (%llx)`, `sptm.c`, +15 more |

<details>
<summary><i>View normalized instruction diffs (top 40 of 56)</i></summary>

##### `0xfffffff0270e5edc` → `0xfffffff0270e5ee0` (134 → 148 instrs — refs: 'XNU_CPUTRACE_VA_BUFFER', 'iommu_set_page_pinned_state', '%s: Only CPUTrace is allowed to call %s() with type %u - %s/')
```diff
  0xfffffff0270e5ef0: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270e5ef4: cbz x8, 0xfffffff0270e6020
+ 0xfffffff0270e5ef8: cbz x8, 0xfffffff0270e6034
  0xfffffff0270e5f08: cmp x9, #0x9
- 0xfffffff0270e5f0c: b.hs 0xfffffff0270e602c
+ 0xfffffff0270e5f10: b.hs 0xfffffff0270e6040
  0xfffffff0270e5f28: cmp w8, #0x2
- 0xfffffff0270e5f2c: b.lo 0xfffffff0270e6044
- 0xfffffff0270e5f30: tbnz w8, #0x0, 0xfffffff0270e6044
+ 0xfffffff0270e5f30: b.lo 0xfffffff0270e6058
+ 0xfffffff0270e5f34: tbnz w8, #0x0, 0xfffffff0270e6058
  0xfffffff0270e5f38: ldrb w8, [x8, #0x741]
- 0xfffffff0270e5f3c: cbz w8, 0xfffffff0270e606c
- 0xfffffff0270e5f40: tbnz w8, #0x2, 0xfffffff0270e606c
+ 0xfffffff0270e5f40: cbz w8, 0xfffffff0270e6080
+ 0xfffffff0270e5f44: tbnz w8, #0x2, 0xfffffff0270e6080
  0xfffffff0270e5f48: mov w9, #0x2
- 0xfffffff0270e5f4c: cash w9, w8, [x0]
+ 0xfffffff0270e5f50: casah w9, w8, [x0]
  0xfffffff0270e5f50: cmp w9, #0x2
- 0xfffffff0270e5f54: b.ne 0xfffffff0270e60a8
+ 0xfffffff0270e5f58: b.ne 0xfffffff0270e60bc
  0xfffffff0270e5fa8: cmp x8, #0x43
- 0xfffffff0270e5fac: b.hi 0xfffffff0270e60e8
+ 0xfffffff0270e5fb0: b.hi 0xfffffff0270e610c
  0xfffffff0270e5fe0: bl 0xfffffff0270f8f08
+ 0xfffffff0270e5fe8: ldrb w9, [x0, #0x2]
+ 0xfffffff0270e5fec: cmp x9, #0x43
+ 0xfffffff0270e5ff0: b.hi 0xfffffff0270e6118
+ 0xfffffff0270e5ff4: adrp x10, 0xfffffff02701e000
+ 0xfffffff0270e5ff8: add x10, x10, #0x6b8
+ 0xfffffff0270e5ffc: ldr x9, [x10, x9, lsl #3]
  0xfffffff0270e5fe4: stp x8, x1, [sp, #0x28]
- 0xfffffff0270e5fe8: adrp x9, 0xfffffff02700f000
- 0xfffffff0270e5fec: add x9, x9, #0xf24
  0xfffffff0270e5ff4: mov w8, #0xec2
- 0xfffffff0270e5ff8: str x8, [sp, #0x10]
+ 0xfffffff0270e600c: adrp x9, 0xfffffff027012000
+ 0xfffffff0270e6010: add x9, x9, #0xeeb
+ 0xfffffff0270e6014: stp x9, x8, [sp, #0x8]
  ... (20 changed ops total, truncated)
```
##### `0xfffffff0270e2104` → `0xfffffff0270e2104` (89 → 90 instrs — refs: 'sptm_types.c', 'frame_acquire', '%s(%s:%d) - fte(%p), paddr(%#llx), fte->type(%s), fte->in_fl')
```diff
  0xfffffff0270e2198: b.ne 0xfffffff0270e21c8
- 0xfffffff0270e219c: add x9, x8, x8, lsl #3
- 0xfffffff0270e21a0: adrp x10, 0xfffffff027092000
- 0xfffffff0270e21a4: add x10, x10, #0x240
- 0xfffffff0270e21a8: add x9, x10, x9, lsl #4
- 0xfffffff0270e21ac: ldrb w9, [x9, #0x33]
- 0xfffffff0270e21b0: tbz w9, #0x0, 0xfffffff0270e2214
+ 0xfffffff0270e219c: add x8, x8, x8, lsl #3
+ 0xfffffff0270e21a0: adrp x9, 0xfffffff027092000
+ 0xfffffff0270e21a4: add x9, x9, #0x240
+ 0xfffffff0270e21a8: add x8, x9, x8, lsl #4
+ 0xfffffff0270e21ac: ldrb w8, [x8, #0x33]
+ 0xfffffff0270e21b0: tbz w8, #0x0, 0xfffffff0270e2214
  0xfffffff0270e21c8: cmp w8, #0x43
- 0xfffffff0270e21cc: b.hi 0xfffffff0270e2250
+ 0xfffffff0270e21cc: b.hi 0xfffffff0270e2254
  0xfffffff0270e2210: bl 0xfffffff0270f8f48
- 0xfffffff0270e2214: mov w9, #0x1
- 0xfffffff0270e2218: mov w10, #0x2
- 0xfffffff0270e221c: cash w10, w9, [x0]
- 0xfffffff0270e2220: cmp w10, #0x2
+ 0xfffffff0270e2214: mov w8, #0x1
+ 0xfffffff0270e2218: mov w9, #0x2
+ 0xfffffff0270e221c: casah w9, w8, [x0]
+ 0xfffffff0270e2220: cmp w9, #0x2
  0xfffffff0270e2224: b.eq 0xfffffff0270e21b4
- 0xfffffff0270e2228: cmp w8, #0x43
+ 0xfffffff0270e2228: ldrb w8, [x0, #0x2]
+ 0xfffffff0270e222c: cmp x8, #0x43
  0xfffffff0270e2248: mov w8, #0xaea
- 0xfffffff0270e224c: b 0xfffffff0270e21ec
+ 0xfffffff0270e2250: b 0xfffffff0270e21ec
  0xfffffff0270e2254: add x8, x8, #0x133
- 0xfffffff0270e2258: b 0xfffffff0270e21dc
+ 0xfffffff0270e225c: b 0xfffffff0270e21dc
```
##### `0xfffffff0270f0844` → `0xfffffff0270f0880` (734 → 731 instrs — refs: 'crt_mapcnt_inc', 'release_shared_root_pt', 'release_root_pt')
```diff
  0xfffffff0270f0894: cmp w9, #0x1
- 0xfffffff0270f0898: b.ne 0xfffffff0270f0ccc
+ 0xfffffff0270f08d4: b.ne 0xfffffff0270f0d04
  0xfffffff0270f08b4: cmp w11, #0x2
- 0xfffffff0270f08b8: b.hi 0xfffffff0270f0cf8
+ 0xfffffff0270f08f4: b.hi 0xfffffff0270f0d30
  0xfffffff0270f08bc: cmp w10, w20, uxtb
- 0xfffffff0270f08c0: b.hi 0xfffffff0270f0cf8
+ 0xfffffff0270f08fc: b.hi 0xfffffff0270f0d30
  0xfffffff0270f08d8: tst x8, #0x3
- 0xfffffff0270f08dc: b.ne 0xfffffff0270f0d4c
+ 0xfffffff0270f0918: b.ne 0xfffffff0270f0d84
  0xfffffff0270f08f0: cmp w8, #0x1
- 0xfffffff0270f08f4: b.ne 0xfffffff0270f0d6c
+ 0xfffffff0270f0930: b.ne 0xfffffff0270f0da4
  0xfffffff0270f0910: tst x9, x25
- 0xfffffff0270f0914: b.ne 0xfffffff0270f0da8
+ 0xfffffff0270f0950: b.ne 0xfffffff0270f0de0
  0xfffffff0270f0918: tst x21, #0x3000
- 0xfffffff0270f091c: b.ne 0xfffffff0270f0dfc
+ 0xfffffff0270f0958: b.ne 0xfffffff0270f0e34
  0xfffffff0270f0928: tst x21, x8
- 0xfffffff0270f092c: b.ne 0xfffffff0270f0e1c
+ 0xfffffff0270f0968: b.ne 0xfffffff0270f0e54
  0xfffffff0270f094c: bl 0xfffffff0270e22d8
- 0xfffffff0270f0950: cbz x0, 0xfffffff0270f0e60
+ 0xfffffff0270f098c: cbz x0, 0xfffffff0270f0e98
  0xfffffff0270f09b0: cmp w8, w9
- 0xfffffff0270f09b4: b.hi 0xfffffff0270f0eb4
- 0xfffffff0270f09b8: tbnz w8, #0x0, 0xfffffff0270f0eb4
+ 0xfffffff0270f09f0: b.hi 0xfffffff0270f0eec
+ 0xfffffff0270f09f4: tbnz w8, #0x0, 0xfffffff0270f0eec
  0xfffffff0270f09c0: cmp w28, #0x17
- 0xfffffff0270f09c4: b.eq 0xfffffff0270f0eec
+ 0xfffffff0270f0a00: b.eq 0xfffffff0270f0f24
  0xfffffff0270f09cc: mov w9, #0x2
- 0xfffffff0270f09d0: cash w9, w8, [x24]
- 0xfffffff0270f09d4: mov x10, x28
+ 0xfffffff0270f0a0c: casah w9, w8, [x24]
  0xfffffff0270f09d8: cmp w9, #0x2
- 0xfffffff0270f09dc: b.ne 0xfffffff0270f0fa8
+ 0xfffffff0270f0a14: b.ne 0xfffffff0270f1028
  ... (15 changed ops total, truncated)
```
##### `0xfffffff0270e88b0` → `0xfffffff0270e88ec` (1773 → 1773 instrs — refs: '/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A', 'Could not find device tree in handoff region', '!(io_range->flags & HIB_PHYS_RANGE_FLAG_PROHIBITED)')
```diff
  0xfffffff0270e8aa8: adrp x0, 0xfffffff027016000
- 0xfffffff0270e8aac: add x0, x0, #0xc09
+ 0xfffffff0270e8ae8: add x0, x0, #0xc09
  0xfffffff0270ea1ac: adrp x0, 0xfffffff027016000
- 0xfffffff0270ea1b0: add x0, x0, #0xc09
+ 0xfffffff0270ea1ec: add x0, x0, #0xc09
  0xfffffff0270ea2cc: adrp x0, 0xfffffff027016000
- 0xfffffff0270ea2d0: add x0, x0, #0xc09
+ 0xfffffff0270ea30c: add x0, x0, #0xc09
  0xfffffff0270ea2ec: adrp x0, 0xfffffff027016000
- 0xfffffff0270ea2f0: add x0, x0, #0xc09
+ 0xfffffff0270ea32c: add x0, x0, #0xc09
  0xfffffff0270ea304: adrp x0, 0xfffffff027016000
- 0xfffffff0270ea308: add x0, x0, #0xc09
+ 0xfffffff0270ea344: add x0, x0, #0xc09
  0xfffffff0270ea320: adrp x0, 0xfffffff027016000
- 0xfffffff0270ea324: add x0, x0, #0xc09
+ 0xfffffff0270ea360: add x0, x0, #0xc09
  0xfffffff0270ea340: adrp x0, 0xfffffff027016000
- 0xfffffff0270ea344: add x0, x0, #0xc09
+ 0xfffffff0270ea380: add x0, x0, #0xc09
  0xfffffff0270ea358: adrp x0, 0xfffffff027016000
- 0xfffffff0270ea35c: add x0, x0, #0xc09
+ 0xfffffff0270ea398: add x0, x0, #0xc09
  0xfffffff0270ea374: adrp x0, 0xfffffff027016000
- 0xfffffff0270ea378: add x0, x0, #0xc09
+ 0xfffffff0270ea3b4: add x0, x0, #0xc09
  0xfffffff0270ea38c: adrp x0, 0xfffffff027016000
- 0xfffffff0270ea390: add x0, x0, #0xc09
+ 0xfffffff0270ea3cc: add x0, x0, #0xc09
  0xfffffff0270ea3a8: adrp x0, 0xfffffff027016000
- 0xfffffff0270ea3ac: add x0, x0, #0xc09
+ 0xfffffff0270ea3e8: add x0, x0, #0xc09
  0xfffffff0270ea3c0: adrp x0, 0xfffffff027016000
- 0xfffffff0270ea3c4: add x0, x0, #0xc09
+ 0xfffffff0270ea400: add x0, x0, #0xc09
  0xfffffff0270ea3d8: adrp x0, 0xfffffff027016000
- 0xfffffff0270ea3dc: add x0, x0, #0xc09
+ 0xfffffff0270ea418: add x0, x0, #0xc09
  0xfffffff0270ea3f4: adrp x0, 0xfffffff027016000
- 0xfffffff0270ea3f8: add x0, x0, #0xc09
+ 0xfffffff0270ea434: add x0, x0, #0xc09
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270cea60` → `0xfffffff0270cea60` (943 → 943 instrs — refs: '/chosen', 'debug-enabled', 'dart-clock-protection')
```diff
  0xfffffff0270cf758: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cf75c: add x10, x10, #0x51e
+ 0xfffffff0270cf75c: add x10, x10, #0x51e
  0xfffffff0270cf790: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cf794: add x10, x10, #0x51e
+ 0xfffffff0270cf794: add x10, x10, #0x51e
  0xfffffff0270cf7b8: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cf7bc: add x10, x10, #0x51e
+ 0xfffffff0270cf7bc: add x10, x10, #0x51e
  0xfffffff0270cf7e0: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cf7e4: add x10, x10, #0x51e
+ 0xfffffff0270cf7e4: add x10, x10, #0x51e
  0xfffffff0270cf808: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cf80c: add x10, x10, #0x51e
+ 0xfffffff0270cf80c: add x10, x10, #0x51e
  0xfffffff0270cf838: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cf83c: add x10, x10, #0x51e
+ 0xfffffff0270cf83c: add x10, x10, #0x51e
  0xfffffff0270cf884: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cf888: add x10, x10, #0x51e
+ 0xfffffff0270cf888: add x10, x10, #0x51e
  0xfffffff0270cf8ac: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cf8b0: add x10, x10, #0x51e
+ 0xfffffff0270cf8b0: add x10, x10, #0x51e
  0xfffffff0270cf8d4: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cf8d8: add x10, x10, #0x51e
+ 0xfffffff0270cf8d8: add x10, x10, #0x51e
```
##### `0xfffffff0270cf91c` → `0xfffffff0270cf91c` (3378 → 3378 instrs — refs: 'dart-id', 'name', 'dart-sep')
```diff
  0xfffffff0270d1d0c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d1d10: add x10, x10, #0x51e
+ 0xfffffff0270d1d10: add x10, x10, #0x51e
  0xfffffff0270d1f40: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d1f44: add x10, x10, #0x51e
+ 0xfffffff0270d1f44: add x10, x10, #0x51e
  0xfffffff0270d1f70: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d1f74: add x10, x10, #0x51e
+ 0xfffffff0270d1f74: add x10, x10, #0x51e
  0xfffffff0270d25b8: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d25bc: add x10, x10, #0x51e
+ 0xfffffff0270d25bc: add x10, x10, #0x51e
  0xfffffff0270d25f0: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d25f4: add x10, x10, #0x51e
+ 0xfffffff0270d25f4: add x10, x10, #0x51e
  0xfffffff0270d2620: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d2624: add x10, x10, #0x51e
+ 0xfffffff0270d2624: add x10, x10, #0x51e
  0xfffffff0270d2648: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d264c: add x10, x10, #0x51e
+ 0xfffffff0270d264c: add x10, x10, #0x51e
  0xfffffff0270d2674: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d2678: add x10, x10, #0x51e
+ 0xfffffff0270d2678: add x10, x10, #0x51e
  0xfffffff0270d29e4: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d29e8: add x10, x10, #0x51e
+ 0xfffffff0270d29e8: add x10, x10, #0x51e
```
##### `0xfffffff0270eb634` → `0xfffffff0270eb670` (2283 → 2283 instrs — refs: 'key-sptm-ctrr', 'key-xnu-ctrr', 'key-exclave-original')
```diff
  0xfffffff0270ecd68: adrp x0, 0xfffffff027016000
- 0xfffffff0270ecd6c: add x0, x0, #0xc09
+ 0xfffffff0270ecda8: add x0, x0, #0xc09
  0xfffffff0270ecda0: adrp x0, 0xfffffff027016000
- 0xfffffff0270ecda4: add x0, x0, #0xc09
+ 0xfffffff0270ecde0: add x0, x0, #0xc09
  0xfffffff0270ecde8: adrp x0, 0xfffffff027016000
- 0xfffffff0270ecdec: add x0, x0, #0xc09
+ 0xfffffff0270ece28: add x0, x0, #0xc09
  0xfffffff0270ed75c: adrp x0, 0xfffffff027016000
- 0xfffffff0270ed760: add x0, x0, #0xc09
+ 0xfffffff0270ed79c: add x0, x0, #0xc09
  0xfffffff0270ed794: adrp x0, 0xfffffff027016000
- 0xfffffff0270ed798: add x0, x0, #0xc09
+ 0xfffffff0270ed7d4: add x0, x0, #0xc09
  0xfffffff0270ed7cc: adrp x0, 0xfffffff027016000
- 0xfffffff0270ed7d0: add x0, x0, #0xc09
+ 0xfffffff0270ed80c: add x0, x0, #0xc09
  0xfffffff0270ed804: adrp x0, 0xfffffff027016000
- 0xfffffff0270ed808: add x0, x0, #0xc09
+ 0xfffffff0270ed844: add x0, x0, #0xc09
  0xfffffff0270ed850: adrp x0, 0xfffffff027016000
- 0xfffffff0270ed854: add x0, x0, #0xc09
+ 0xfffffff0270ed890: add x0, x0, #0xc09
  0xfffffff0270ed8fc: adrp x0, 0xfffffff027016000
- 0xfffffff0270ed900: add x0, x0, #0xc09
+ 0xfffffff0270ed93c: add x0, x0, #0xc09
```
##### `0xfffffff0270dc6d4` → `0xfffffff0270dc6d4` (3481 → 3481 instrs — refs: '/', '/defaults', 'pmap-io-ranges')
```diff
  0xfffffff0270de078: adrp x0, 0xfffffff027007000
- 0xfffffff0270de07c: add x0, x0, #0xc86
+ 0xfffffff0270de07c: add x0, x0, #0xc86
  0xfffffff0270de528: adrp x0, 0xfffffff027007000
- 0xfffffff0270de52c: add x0, x0, #0xc86
+ 0xfffffff0270de52c: add x0, x0, #0xc86
  0xfffffff0270dfc90: adrp x0, 0xfffffff027007000
- 0xfffffff0270dfc94: add x0, x0, #0xc86
+ 0xfffffff0270dfc94: add x0, x0, #0xc86
  0xfffffff0270dfcac: adrp x0, 0xfffffff027007000
- 0xfffffff0270dfcb0: add x0, x0, #0xc86
+ 0xfffffff0270dfcb0: add x0, x0, #0xc86
  0xfffffff0270dfcc8: adrp x0, 0xfffffff027007000
- 0xfffffff0270dfccc: add x0, x0, #0xc86
+ 0xfffffff0270dfccc: add x0, x0, #0xc86
  0xfffffff0270dfd1c: adrp x0, 0xfffffff027007000
- 0xfffffff0270dfd20: add x0, x0, #0xc86
+ 0xfffffff0270dfd20: add x0, x0, #0xc86
```
##### `0xfffffff0270c9740` → `0xfffffff0270c9740` (97 → 97 instrs — refs: 't8110dart_set_ps_wr_dis', '/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A', '%s: dart %s:%s:%d: Failed to set WR_DIS bit')
```diff
  0xfffffff0270c97e8: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c97ec: add x10, x10, #0x51e
+ 0xfffffff0270c97ec: add x10, x10, #0x51e
  0xfffffff0270c9828: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c982c: add x10, x10, #0x51e
+ 0xfffffff0270c982c: add x10, x10, #0x51e
  0xfffffff0270c9854: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c9858: add x10, x10, #0x51e
+ 0xfffffff0270c9858: add x10, x10, #0x51e
  0xfffffff0270c98a8: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c98ac: add x10, x10, #0x51e
+ 0xfffffff0270c98ac: add x10, x10, #0x51e
```
##### `0xfffffff0270b8634` → `0xfffffff0270b8634` (67 → 67 instrs — refs: 'chosen/hibernation', '/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A', 'chosen/hibernation node not found in DT for key')
```diff
  0xfffffff0270b867c: adrp x0, 0xfffffff027007000
- 0xfffffff0270b8680: add x0, x0, #0xc86
+ 0xfffffff0270b8680: add x0, x0, #0xc86
  0xfffffff0270b86dc: adrp x0, 0xfffffff027007000
- 0xfffffff0270b86e0: add x0, x0, #0xc86
+ 0xfffffff0270b86e0: add x0, x0, #0xc86
  0xfffffff0270b8704: adrp x0, 0xfffffff027007000
- 0xfffffff0270b8708: add x0, x0, #0xc86
+ 0xfffffff0270b8708: add x0, x0, #0xc86
```
##### `0xfffffff0270c7b08` → `0xfffffff0270c7b08` (1742 → 1742 instrs — refs: 'state->power_state', 'dart_id', 't8110dart.c')
```diff
  0xfffffff0270c8e98: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c8e9c: add x10, x10, #0x51e
+ 0xfffffff0270c8e9c: add x10, x10, #0x51e
  0xfffffff0270c93a4: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c93a8: add x10, x10, #0x51e
+ 0xfffffff0270c93a8: add x10, x10, #0x51e
  0xfffffff0270c93cc: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c93d0: add x10, x10, #0x51e
+ 0xfffffff0270c93d0: add x10, x10, #0x51e
```
##### `0xfffffff0270c9bbc` → `0xfffffff0270c9bbc` (839 → 839 instrs — refs: 't8110dart_read_dart_reg', '%s: dart %p (%s:%u): Invalid DART instance %u', 'down')
```diff
  0xfffffff0270ca61c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270ca620: add x10, x10, #0x51e
+ 0xfffffff0270ca620: add x10, x10, #0x51e
  0xfffffff0270ca644: adrp x10, 0xfffffff02700b000
- 0xfffffff0270ca648: add x10, x10, #0x51e
+ 0xfffffff0270ca648: add x10, x10, #0x51e
  0xfffffff0270ca66c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270ca670: add x10, x10, #0x51e
+ 0xfffffff0270ca670: add x10, x10, #0x51e
```
##### `0xfffffff0270e8354` → `0xfffffff0270e8390` (23 → 23 instrs)
```diff
  0xfffffff0270e836c: mov x1, #0x0
- 0xfffffff0270e8370: adr x30, 0xfffffff0270e8378
+ 0xfffffff0270e83ac: adr x30, 0xfffffff0270e83b4
  0xfffffff0270e8384: mov x1, #0x0
- 0xfffffff0270e8388: adr x30, 0xfffffff0270e8390
+ 0xfffffff0270e83c4: adr x30, 0xfffffff0270e83cc
  0xfffffff0270e83a0: mov x1, #0x0
- 0xfffffff0270e83a4: adr x30, 0xfffffff0270e83ac
+ 0xfffffff0270e83e0: adr x30, 0xfffffff0270e83e8
```
##### `0xfffffff0270b92f0` → `0xfffffff0270b92f0` (378 → 378 instrs — refs: '/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A', 'key is all-zero', 'key not found in DT')
```diff
  0xfffffff0270b9350: adrp x0, 0xfffffff027007000
- 0xfffffff0270b9354: add x0, x0, #0xc86
+ 0xfffffff0270b9354: add x0, x0, #0xc86
  0xfffffff0270b98c0: adrp x0, 0xfffffff027007000
- 0xfffffff0270b98c4: add x0, x0, #0xc86
+ 0xfffffff0270b98c4: add x0, x0, #0xc86
```
##### `0xfffffff0270d2de4` → `0xfffffff0270d2de4` (41 → 41 instrs — refs: 'state', 'dart_assert_prop_size', '/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A')
```diff
  0xfffffff0270d2e20: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d2e24: add x10, x10, #0x51e
+ 0xfffffff0270d2e24: add x10, x10, #0x51e
  0xfffffff0270d2e6c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d2e70: add x10, x10, #0x51e
+ 0xfffffff0270d2e70: add x10, x10, #0x51e
```
##### `0xfffffff0270b60d0` → `0xfffffff0270b60d0` (84 → 84 instrs — refs: 'SPTM-820.80.2|2026-12-02:01:28:33.817342|', 'SPTM-820.60.12|2026-11-14:16:07:45.331772|')
```diff
  0xfffffff0270b6210: adrp x8, 0xfffffff02701a000
- 0xfffffff0270b6214: add x8, x8, #0x259
+ 0xfffffff0270b6214: add x8, x8, #0x259
```
##### `0xfffffff0270c38c4` → `0xfffffff0270c38c4` (59 → 59 instrs — refs: 'state', 't8110dart_write_dart_reg', '/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A')
```diff
  0xfffffff0270c3938: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c393c: add x10, x10, #0x51e
+ 0xfffffff0270c393c: add x10, x10, #0x51e
```
##### `0xfffffff0270c436c` → `0xfffffff0270c436c` (147 → 147 instrs — refs: 't8110dart_read_dart_reg', '%s: dart %p (%s:%u): Invalid DART instance %u', 'state')
```diff
  0xfffffff0270c44e8: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c44ec: add x10, x10, #0x51e
+ 0xfffffff0270c44ec: add x10, x10, #0x51e
```
##### `0xfffffff0270c5f78` → `0xfffffff0270c5f78` (17 → 17 instrs — refs: 'state', 't8110dart_sid_is_valid', '/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A')
```diff
  0xfffffff0270c5f9c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c5fa0: add x10, x10, #0x51e
+ 0xfffffff0270c5fa0: add x10, x10, #0x51e
```
##### `0xfffffff0270c5fec` → `0xfffffff0270c5fec` (17 → 17 instrs — refs: 'state', 't8110dart_sid_is_valid_apf_remap', '/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A')
```diff
  0xfffffff0270c6010: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c6014: add x10, x10, #0x51e
+ 0xfffffff0270c6014: add x10, x10, #0x51e
```
##### `0xfffffff0270c78d8` → `0xfffffff0270c78d8` (71 → 71 instrs — refs: 'state', 't8110dart_verify_bypass', '/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A')
```diff
  0xfffffff0270c7984: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c7988: add x10, x10, #0x51e
+ 0xfffffff0270c7988: add x10, x10, #0x51e
```
##### `0xfffffff0270c79f4` → `0xfffffff0270c79f4` (69 → 69 instrs — refs: 'state', 't8110dart_read_dapf_reg', '/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A')
```diff
  0xfffffff0270c7a68: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c7a6c: add x10, x10, #0x51e
+ 0xfffffff0270c7a6c: add x10, x10, #0x51e
```
##### `0xfffffff0270c9640` → `0xfffffff0270c9640` (64 → 64 instrs — refs: 'state', 't8110dart_write_piogw_reg', '%s: dart %p (%s:%u): Invalid PIOGW instance %u')
```diff
  0xfffffff0270c96f4: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c96f8: add x10, x10, #0x51e
+ 0xfffffff0270c96f8: add x10, x10, #0x51e
```
##### `0xfffffff0270c98c4` → `0xfffffff0270c98c4` (64 → 64 instrs — refs: 'state', 't8110dart_write_gapf_reg', '%s: dart %p (%s:%u): Invalid GAPF instance %u')
```diff
  0xfffffff0270c9978: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c997c: add x10, x10, #0x51e
+ 0xfffffff0270c997c: add x10, x10, #0x51e
```
##### `0xfffffff0270c99c4` → `0xfffffff0270c99c4` (72 → 72 instrs — refs: 'state', 't8110dart_write_dapf_reg', '/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A')
```diff
  0xfffffff0270c9a44: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c9a48: add x10, x10, #0x51e
+ 0xfffffff0270c9a48: add x10, x10, #0x51e
```
##### `0xfffffff0270c9ae4` → `0xfffffff0270c9ae4` (54 → 54 instrs — refs: 'state', 't8110dart_read_dart_reg', '/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A')
```diff
  0xfffffff0270c9b44: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c9b48: add x10, x10, #0x51e
+ 0xfffffff0270c9b48: add x10, x10, #0x51e
```
##### `0xfffffff0270cb148` → `0xfffffff0270cb148` (243 → 243 instrs — refs: 'level', 'tte->raw', 't8110dart.c')
```diff
  0xfffffff0270cb454: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cb458: add x10, x10, #0x51e
+ 0xfffffff0270cb458: add x10, x10, #0x51e
```
##### `0xfffffff0270cb514` → `0xfffffff0270cb514` (249 → 249 instrs — refs: 't8110dart_invalidate_tlb_by_dva', 'state', 't8110dart_invalidate_tlb')
```diff
  0xfffffff0270cb750: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cb754: add x10, x10, #0x51e
+ 0xfffffff0270cb754: add x10, x10, #0x51e
```
##### `0xfffffff0270cd394` → `0xfffffff0270cd394` (265 → 265 instrs — refs: 't8110dart_verify_sid_config', '%s: dart %p (%s:%u): DART instance %u: SID_CONFIG[%u] 0x%08x', 't8110dart_write_dart_reg')
```diff
  0xfffffff0270cd664: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cd668: add x10, x10, #0x51e
+ 0xfffffff0270cd668: add x10, x10, #0x51e
```
##### `0xfffffff0270ce7cc` → `0xfffffff0270ce7cc` (165 → 165 instrs — refs: 't8110dart.c', 't8110dart_retype_in', '%s(%s:%d) - new_type(%s)\n')
```diff
  0xfffffff0270cea34: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cea38: add x10, x10, #0x51e
+ 0xfffffff0270cea38: add x10, x10, #0x51e
```
##### `0xfffffff0270d2fb4` → `0xfffffff0270d2fb4` (720 → 720 instrs — refs: 'apf-bypass', '%s-%d', 'vm-base')
```diff
  0xfffffff0270d37e0: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d37e4: add x10, x10, #0x51e
+ 0xfffffff0270d37e4: add x10, x10, #0x51e
```
##### `0xfffffff0270e6e6c` → `0xfffffff0270e6ea8` (371 → 371 instrs — refs: 'dispatch.c', 'dispatch_state_machine', '%s(%s:%d) - txm_stack(%#llx), phys_type(%u), domain(%s), tab')
```diff
  0xfffffff0270e7428: mov w17, #0xd7e1
- 0xfffffff0270e742c: adr x30, 0xfffffff0270e7434
+ 0xfffffff0270e7468: adr x30, 0xfffffff0270e7470
```
##### `0xfffffff0270e7438` → `0xfffffff0270e7474` (38 → 38 instrs — refs: 'handle_exception_action', '%s: xnu_exc_return_handler not registered', '%s: vector_type not valid')
```diff
  0xfffffff0270e74c0: mov x1, x9
- 0xfffffff0270e74c4: adr x30, 0xfffffff0270e74cc
+ 0xfffffff0270e7500: adr x30, 0xfffffff0270e7508
```
##### `0xfffffff0270e78e8` → `0xfffffff0270e7924` (106 → 106 instrs — refs: 'dispatch.c', 'dispatch_cmd_call_from_xnu_handler', '%s(%s:%d) - caller_domain(%s), domain_id(%u), table(%s), end')
```diff
  0xfffffff0270e7a80: mov x1, x9
- 0xfffffff0270e7a84: adr x30, 0xfffffff0270e7a8c
+ 0xfffffff0270e7ac0: adr x30, 0xfffffff0270e7ac8
```
##### `0xfffffff0270e7a90` → `0xfffffff0270e7acc` (17 → 17 instrs)
```diff
  0xfffffff0270e7ac4: mov x1, x8
- 0xfffffff0270e7ac8: adr x30, 0xfffffff0270e7ad0
+ 0xfffffff0270e7b04: adr x30, 0xfffffff0270e7b0c
```
##### `0xfffffff0270e805c` → `0xfffffff0270e8098` (178 → 178 instrs — refs: 'get_callee_state', '%s: [SPTM Dispatch] Invalid hop count in get_callee_state. h', 'dispatch_cmd_handler')
```diff
  0xfffffff0270e8314: mov x1, #0x0
- 0xfffffff0270e8318: adr x30, 0xfffffff0270e8320
+ 0xfffffff0270e8354: adr x30, 0xfffffff0270e835c
```
##### `0xfffffff0270e83b0` → `0xfffffff0270e83ec` (82 → 82 instrs — refs: 'dispatch_cmd_exception_saved_from_sk', '%s: Unexpected current_hop %llu (vector_type=%s (%u), dispat', '%s: Invalid exception vector type: %s (%u) (current_hop=%llu')
```diff
  0xfffffff0270e84e8: mov x1, x9
- 0xfffffff0270e84ec: adr x30, 0xfffffff0270e84f4
+ 0xfffffff0270e8528: adr x30, 0xfffffff0270e8530
```
##### `0xfffffff0270e8730` → `0xfffffff0270e876c` (10 → 10 instrs)
```diff
  0xfffffff0270e8748: mov x1, #0x0
- 0xfffffff0270e874c: adr x30, 0xfffffff0270e8754
+ 0xfffffff0270e8788: adr x30, 0xfffffff0270e8790
```
##### `0xfffffff0270e8758` → `0xfffffff0270e8794` (7 → 7 instrs)
```diff
  0xfffffff0270e8764: mov x1, x8
- 0xfffffff0270e8768: adr x30, 0xfffffff0270e8770
+ 0xfffffff0270e87a4: adr x30, 0xfffffff0270e87ac
```
##### `0xfffffff0270e8774` → `0xfffffff0270e87b0` (9 → 9 instrs)
```diff
  0xfffffff0270e8788: mov x1, #0x1
- 0xfffffff0270e878c: adr x30, 0xfffffff0270e8794
+ 0xfffffff0270e87c8: adr x30, 0xfffffff0270e87d0
```
</details>
