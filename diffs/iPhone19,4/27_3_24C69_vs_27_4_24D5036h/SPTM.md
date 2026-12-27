# SPTM High-Level Diff: 27.3 (24C69) → 27.4 beta (24D5036h)

| Property | Old | New |
| :--- | :--- | :--- |
| **Binary Name** | `sptm.t8160.release` | `sptm.t8160.release` |
| **UUID** | `4719A43B-87BC-354D-A2F5-86A7798AB1CA` | `7190BB1F-FB49-38D1-8701-E5217DE935D2` |
| **File Size** | `1,310,752` B | `1,310,752` B |
| **Semantic Strings** | `2502` | `2502` (+1 / -1) |

## Segment & Section Deltas

| Section | Old Size | New Size | Delta |
| :--- | ---: | ---: | ---: |
| `__TEXT.__cstring` | `0x152bd` (86717) | `0x152bc` (86716) | `-1` |
| `__TEXT.__const` | `0xa4c` (2636) | `0xa4c` (2636) | `0` |
| `__TEXT.__binname` | `0x40` (64) | `0x40` (64) | `0` |
| `__TEXT.__chain_starts` | `0x14` (20) | `0x14` (20) | `0` |
| `__DATA_CONST.__const` | `0x7bf8` (31736) | `0x7bf8` (31736) | `0` |
| `__LATE_CONST.__late_const` | `0x8c890` (575632) | `0x8c890` (575632) | `0` |
| `__TEXT_EXEC.__text` | `0x5d7bc` (382908) | `0x5d7ec` (382956) | `+48` |
| `__TEXT_EXEC.__exc` | `0x2000` (8192) | `0x2000` (8192) | `0` |
| `__LAST.__pinst` | `0xc` (12) | `0xc` (12) | `0` |
| `__DATA.__data` | `0xf` (15) | `0xf` (15) | `0` |
| `__DATA.__auth_ptr` | `0x18` (24) | `0x18` (24) | `0` |
| `__DATA.__bss` | `0x60a8` (24744) | `0x60a8` (24744) | `0` |
| `__DATA.__common` | `0x9208` (37384) | `0x9208` (37384) | `0` |
| `__BOOTDATA.__data` | `0x18000` (98304) | `0x18000` (98304) | `0` |

## Categorized String & Security-Boundary Deltas

#### Other (+1 / -1)

```diff
+ SPTM-820.80.2|2026-12-02:01:28:33.817342|
- SPTM-820.60.12|2026-11-14:16:07:45.331772|
```

### __TEXT_EXEC.__text Function Diff

- **Functions**: `588` → `588` (`identical=539`, `changed=49`, `added=0`, `removed=0`)

#### Changed Functions

| Old VA | New VA | Instrs (Old → New) | Changed Ops | Referenced Strings |
| :--- | :--- | :---: | ---: | :--- |
| `0xfffffff0270fd6bc` | `0xfffffff0270fd6c0` | `132 → 146` | `20` | `XNU_CPUTRACE_VA_BUFFER`, `iommu_set_page_pinned_state`, `%s: Only CPUTrace is allowed to call %s() with type %u - %s/%s`, `sptm_types.c`, +8 more |
| `0xfffffff0270f99a0` | `0xfffffff0270f99a0` | `89 → 90` | `15` | `sptm_types.c`, `frame_acquire`, `%s(%s:%d) - fte(%p), paddr(%#llx), fte->type(%s), fte->in_flight…`, `INVALID_FRAME_TYPE` |
| `0xfffffff027108178` | `0xfffffff0271081b4` | `734 → 731` | `15` | `crt_mapcnt_inc`, `release_shared_root_pt`, `release_root_pt`, `cpu_root_table_tsd`, +40 more |
| `0xfffffff0270e5bfc` | `0xfffffff0270e5bfc` | `3295 → 3295` | `14` | `/chosen`, `debug-enabled`, `arm-io/dart-tlbi-aperture`, `reg`, +148 more |
| `0xfffffff027100000` | `0xfffffff02710003c` | `1747 → 1747` | `14` | `/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A0122…`, `Could not find device tree in handoff region`, `!(io_range->flags & HIB_PHYS_RANGE_FLAG_PROHIBITED)`, `chosen/memory-map`, +54 more |
| `0xfffffff027102cd4` | `0xfffffff027102d10` | `2240 → 2240` | `9` | `key-sptm-ctrr`, `key-xnu-ctrr`, `key-exclave-original`, `key-exclave`, +37 more |
| `0xfffffff0270f3b6c` | `0xfffffff0270f3b6c` | `3402 → 3402` | `6` | `/`, `/defaults`, `pmap-io-ranges`, `dynamic iboot`, +97 more |
| `0xfffffff0270d473c` | `0xfffffff0270d473c` | `67 → 67` | `3` | `chosen/hibernation`, `/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A0122…`, `chosen/hibernation node not found in DT for key`, `key has unexpected size`, +2 more |
| `0xfffffff0270ffaa4` | `0xfffffff0270ffae0` | `23 → 23` | `3` | — |
| `0xfffffff0270d5398` | `0xfffffff0270d5398` | `362 → 362` | `2` | `/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A0122…`, `key is all-zero`, `key not found in DT`, `/Library/Caches/com.apple.xbs/84D84196-F073-4669-BA2D-7715468531…` |
| `0xfffffff0270ddf74` | `0xfffffff0270ddf74` | `199 → 199` | `2` | `gen3_tlbi_cmd_payload_insert_field`, `/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A0122…`, `%s: dart %s:%s:%d: error, value (0x%016llx_%016llx) exceeds fiel…`, `gen3_dart_tlbi_aperture_base`, +9 more |
| `0xfffffff0270e8f78` | `0xfffffff0270e8f78` | `41 → 41` | `2` | `state`, `dart_assert_prop_size`, `/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A0122…`, `%s: dart %s:%s:%d: %s == NULL`, +3 more |
| `0xfffffff0270d2060` | `0xfffffff0270d2060` | `93 → 93` | `1` | `SPTM-820.80.2\|2026-12-02:01:28:33.817342\|`, `SPTM-820.60.12\|2026-11-14:16:07:45.331772\|` |
| `0xfffffff0270ddb3c` | `0xfffffff0270ddb3c` | `61 → 61` | `1` | `state`, `gen3dart_write_dart_reg`, `/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A0122…`, `%s: dart %s:%s:%d: %s == NULL`, +4 more |
| `0xfffffff0270de838` | `0xfffffff0270de838` | `123 → 123` | `1` | `gen3dart_poll`, `%s: dart %p (%s:%u): DART instance %u: %s still busy after %zu p…`, `gen3dart_read_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, +5 more |
| `0xfffffff0270e04d4` | `0xfffffff0270e04d4` | `67 → 67` | `1` | `state`, `gen3dart_read_dart_reg`, `/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A0122…`, `%s: dart %s:%s:%d: %s == NULL`, +4 more |
| `0xfffffff0270e05e0` | `0xfffffff0270e05e0` | `69 → 69` | `1` | `state`, `gen3dart_verify_dapf_reg`, `/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A0122…`, `%s: dart %s:%s:%d: %s == NULL`, +5 more |
| `0xfffffff0270e172c` | `0xfffffff0270e172c` | `74 → 74` | `1` | `state`, `gen3dart_write_dapf_reg`, `/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A0122…`, `%s: dart %s:%s:%d: %s == NULL`, +5 more |
| `0xfffffff0270e1854` | `0xfffffff0270e1854` | `54 → 54` | `1` | `state`, `gen3dart_read_dart_reg`, `/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A0122…`, `%s: dart %s:%s:%d: %s == NULL`, +4 more |
| `0xfffffff0270e2758` | `0xfffffff0270e2758` | `229 → 229` | `1` | `level`, `tte->raw`, `gen3dart.c`, `gen3dart_walk_tables`, +7 more |
| `0xfffffff0270e2aec` | `0xfffffff0270e2aec` | `170 → 170` | `1` | `gen3dart_invalidate_tlb_by_dva`, `state`, `gen3dart_invalidate_tlb`, `/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A0122…`, +10 more |
| `0xfffffff0270e46b4` | `0xfffffff0270e46b4` | `252 → 252` | `1` | `gen3dart_verify_sid_config`, `%s: dart %p (%s:%u): DART instance %u: SID_CONFIG[%u] 0x%08x doe…`, `gen3dart_write_dart_reg`, `pio_write_synchronize_serror`, +19 more |
| `0xfffffff0270e5980` | `0xfffffff0270e5980` | `159 → 159` | `1` | `sid`, `dart_id`, `gen3dart.c`, `gen3dart_retype_in`, +12 more |
| `0xfffffff0270e9148` | `0xfffffff0270e9148` | `610 → 610` | `1` | `vm-base`, `%s-%d`, `vm-size`, `bypass`, +29 more |
| `0xfffffff0270fe60c` | `0xfffffff0270fe648` | `361 → 361` | `1` | `dispatch.c`, `dispatch_state_machine`, `%s(%s:%d) - txm_stack(%#llx), phys_type(%u), domain(%s), table(%…`, `INVALID_DISPATCH_STATE`, +20 more |
| `0xfffffff0270febb0` | `0xfffffff0270febec` | `36 → 36` | `1` | `handle_exception_action`, `%s: xnu_exc_return_handler not registered`, `%s: vector_type not valid` |
| `0xfffffff0270ff054` | `0xfffffff0270ff090` | `104 → 104` | `1` | `dispatch.c`, `dispatch_cmd_call_from_xnu_handler`, `%s(%s:%d) - caller_domain(%s), domain_id(%u), table(%s), endpoin…`, `SPTM_DISPATCH_TABLE_XNU_BOOTSTRAP`, +2 more |
| `0xfffffff0270ff1f4` | `0xfffffff0270ff230` | `15 → 15` | `1` | — |
| `0xfffffff0270ff7c4` | `0xfffffff0270ff800` | `172 → 172` | `1` | `get_callee_state`, `%s: [SPTM Dispatch] Invalid hop count in get_callee_state. hop_c…`, `dispatch_cmd_handler`, `%s: Invalid calling_exec_mode %u`, +4 more |
| `0xfffffff0270ffb00` | `0xfffffff0270ffb3c` | `82 → 82` | `1` | `dispatch_cmd_exception_saved_from_sk`, `%s: Unexpected current_hop %llu (vector_type=%s (%u), dispatch_s…`, `%s: Invalid exception vector type: %s (%u) (current_hop=%llu, di…`, `INVALID_VECTOR_TYPE`, +1 more |
| `0xfffffff0270ffe80` | `0xfffffff0270ffebc` | `10 → 10` | `1` | — |
| `0xfffffff0270ffea8` | `0xfffffff0270ffee4` | `7 → 7` | `1` | — |
| `0xfffffff0270ffec4` | `0xfffffff0270fff00` | `9 → 9` | `1` | — |
| `0xfffffff0270fff2c` | `0xfffffff0270fff68` | `14 → 14` | `1` | — |
| `0xfffffff0270fff64` | `0xfffffff0270fffa0` | `7 → 7` | `1` | — |
| `0xfffffff0270fff80` | `0xfffffff0270fffbc` | `8 → 8` | `1` | — |
| `0xfffffff0270fffa0` | `0xfffffff0270fffdc` | `9 → 9` | `1` | — |
| `0xfffffff0270fffc4` | `0xfffffff027100000` | `8 → 8` | `1` | — |
| `0xfffffff0270fffe4` | `0xfffffff027100020` | `7 → 7` | `1` | — |
| `0xfffffff027101b4c` | `0xfffffff027101b88` | `24 → 24` | `1` | `/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A0122…`, ` Assertion failed: `, `/Library/Caches/com.apple.xbs/84D84196-F073-4669-BA2D-7715468531…` |
| `0xfffffff0271020c0` | `0xfffffff0271020fc` | `118 → 118` | `1` | `!sptm_add_overflow(count, offset, &total_count)`, `!sptm_add_overflow(page, count, &total_count)`, `!sptm_add_overflow(bitmap->last_page, 1, &total_count)`, `!sptm_add_overflow(next_free_in_bank, bitmap_count, &total_count…`, +6 more |
| `0xfffffff0271026d8` | `0xfffffff027102714` | `92 → 92` | `1` | `(hib_ctx->page_list != NULL) && (hib_ctx->next_free_page != 0)`, `/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A0122…`, `Invalid bitmap page attempted to be allocated`, `hib_ctx->restore_slide != 0`, +4 more |
| `0xfffffff027102848` | `0xfffffff027102884` | `145 → 145` | `1` | `/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A0122…`, ` Assertion failed: `, `IS_PTE_INVALID(table_base[index + i])`, `level < LEAF_TABLE_LEVEL`, +7 more |
| `0xfffffff0271054e8` | `0xfffffff027105524` | `63 → 63` | `1` | `/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A0122…`, `memory region HMAC mismatch!`, `/Library/Caches/com.apple.xbs/84D84196-F073-4669-BA2D-7715468531…` |
| `0xfffffff027108d70` | `0xfffffff027108da0` | `462 → 462` | `1` | `release_shared_root_pt`, `release_root_pt`, `parent_tte`, `parent_ttep`, +26 more |
| `0xfffffff02710c7e4` | `0xfffffff02710c814` | `145 → 145` | `1` | `cpu_root_table_tsd`, `%s: Type (%s) class of FTE (%p) does not match the type class of…`, `shared_root_fte`, `sptm.c`, +14 more |
| `0xfffffff02710ca28` | `0xfffffff02710ca58` | `304 → 304` | `1` | `user_root_fte`, `sptm.c`, `sptm_set_shared_region`, `%s(%s:%d) - %s(%#llx)\n`, +21 more |
| `0xfffffff02710e9b0` | `0xfffffff02710e9e0` | `168 → 168` | `1` | `release_shared_root_pt`, `release_root_pt`, `release_user_root_pt`, `%s: rw_guard_release_shared: %p`, +7 more |
| `0xfffffff027110614` | `0xfffffff027110644` | `232 → 232` | `1` | `XNU_DEFAULT`, `sptm_guest_dispatch`, `%s: per-cpu last_avncr_paddr already set (%llx)`, `sptm.c`, +15 more |

<details>
<summary><i>View normalized instruction diffs (top 40 of 49)</i></summary>

##### `0xfffffff0270fd6bc` → `0xfffffff0270fd6c0` (132 → 146 instrs — refs: 'XNU_CPUTRACE_VA_BUFFER', 'iommu_set_page_pinned_state', '%s: Only CPUTrace is allowed to call %s() with type %u - %s/')
```diff
  0xfffffff0270fd6d0: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270fd6d4: cbz x8, 0xfffffff0270fd7fc
+ 0xfffffff0270fd6d8: cbz x8, 0xfffffff0270fd810
  0xfffffff0270fd6e4: cmp x9, #0x9
- 0xfffffff0270fd6e8: b.hs 0xfffffff0270fd804
+ 0xfffffff0270fd6ec: b.hs 0xfffffff0270fd818
  0xfffffff0270fd704: cmp w8, #0x2
- 0xfffffff0270fd708: b.lo 0xfffffff0270fd81c
- 0xfffffff0270fd70c: tbnz w8, #0x0, 0xfffffff0270fd81c
+ 0xfffffff0270fd70c: b.lo 0xfffffff0270fd830
+ 0xfffffff0270fd710: tbnz w8, #0x0, 0xfffffff0270fd830
  0xfffffff0270fd714: ldrb w8, [x8, #0x751]
- 0xfffffff0270fd718: cbz w8, 0xfffffff0270fd844
- 0xfffffff0270fd71c: tbnz w8, #0x2, 0xfffffff0270fd844
+ 0xfffffff0270fd71c: cbz w8, 0xfffffff0270fd858
+ 0xfffffff0270fd720: tbnz w8, #0x2, 0xfffffff0270fd858
  0xfffffff0270fd724: mov w9, #0x2
- 0xfffffff0270fd728: cash w9, w8, [x0]
+ 0xfffffff0270fd72c: casah w9, w8, [x0]
  0xfffffff0270fd72c: cmp w9, #0x2
- 0xfffffff0270fd730: b.ne 0xfffffff0270fd880
+ 0xfffffff0270fd734: b.ne 0xfffffff0270fd894
  0xfffffff0270fd784: cmp x8, #0x43
- 0xfffffff0270fd788: b.hi 0xfffffff0270fd8c0
+ 0xfffffff0270fd78c: b.hi 0xfffffff0270fd8e4
  0xfffffff0270fd7bc: bl 0xfffffff0271114d4
+ 0xfffffff0270fd7c4: ldrb w9, [x0, #0x2]
+ 0xfffffff0270fd7c8: cmp x9, #0x43
+ 0xfffffff0270fd7cc: b.hi 0xfffffff0270fd8f0
+ 0xfffffff0270fd7d0: adrp x10, 0xfffffff02701e000
+ 0xfffffff0270fd7d4: add x10, x10, #0x6b8
+ 0xfffffff0270fd7d8: ldr x9, [x10, x9, lsl #3]
  0xfffffff0270fd7c0: stp x8, x1, [sp, #0x28]
- 0xfffffff0270fd7c4: adrp x9, 0xfffffff02700f000
- 0xfffffff0270fd7c8: add x9, x9, #0x11a
  0xfffffff0270fd7d0: mov w8, #0xec2
- 0xfffffff0270fd7d4: str x8, [sp, #0x10]
+ 0xfffffff0270fd7e8: adrp x9, 0xfffffff027012000
+ 0xfffffff0270fd7ec: add x9, x9, #0xe1
+ 0xfffffff0270fd7f0: stp x9, x8, [sp, #0x8]
  ... (20 changed ops total, truncated)
```
##### `0xfffffff0270f99a0` → `0xfffffff0270f99a0` (89 → 90 instrs — refs: 'sptm_types.c', 'frame_acquire', '%s(%s:%d) - fte(%p), paddr(%#llx), fte->type(%s), fte->in_fl')
```diff
  0xfffffff0270f9a34: b.ne 0xfffffff0270f9a64
- 0xfffffff0270f9a38: add x9, x8, x8, lsl #3
- 0xfffffff0270f9a3c: adrp x10, 0xfffffff0270ae000
- 0xfffffff0270f9a40: add x10, x10, #0x250
- 0xfffffff0270f9a44: addpt x9, x10, x9, lsl #4
- 0xfffffff0270f9a48: ldrb w9, [x9, #0x33]
- 0xfffffff0270f9a4c: tbz w9, #0x0, 0xfffffff0270f9ab0
+ 0xfffffff0270f9a38: add x8, x8, x8, lsl #3
+ 0xfffffff0270f9a3c: adrp x9, 0xfffffff0270ae000
+ 0xfffffff0270f9a40: add x9, x9, #0x250
+ 0xfffffff0270f9a44: addpt x8, x9, x8, lsl #4
+ 0xfffffff0270f9a48: ldrb w8, [x8, #0x33]
+ 0xfffffff0270f9a4c: tbz w8, #0x0, 0xfffffff0270f9ab0
  0xfffffff0270f9a64: cmp w8, #0x43
- 0xfffffff0270f9a68: b.hi 0xfffffff0270f9aec
+ 0xfffffff0270f9a68: b.hi 0xfffffff0270f9af0
  0xfffffff0270f9aac: bl 0xfffffff0271115e4
- 0xfffffff0270f9ab0: mov w9, #0x1
- 0xfffffff0270f9ab4: mov w10, #0x2
- 0xfffffff0270f9ab8: cash w10, w9, [x0]
- 0xfffffff0270f9abc: cmp w10, #0x2
+ 0xfffffff0270f9ab0: mov w8, #0x1
+ 0xfffffff0270f9ab4: mov w9, #0x2
+ 0xfffffff0270f9ab8: casah w9, w8, [x0]
+ 0xfffffff0270f9abc: cmp w9, #0x2
  0xfffffff0270f9ac0: b.eq 0xfffffff0270f9a50
- 0xfffffff0270f9ac4: cmp w8, #0x43
+ 0xfffffff0270f9ac4: ldrb w8, [x0, #0x2]
+ 0xfffffff0270f9ac8: cmp x8, #0x43
  0xfffffff0270f9ae4: mov w8, #0xaea
- 0xfffffff0270f9ae8: b 0xfffffff0270f9a88
+ 0xfffffff0270f9aec: b 0xfffffff0270f9a88
  0xfffffff0270f9af0: add x8, x8, #0x329
- 0xfffffff0270f9af4: b 0xfffffff0270f9a78
+ 0xfffffff0270f9af8: b 0xfffffff0270f9a78
```
##### `0xfffffff027108178` → `0xfffffff0271081b4` (734 → 731 instrs — refs: 'crt_mapcnt_inc', 'release_shared_root_pt', 'release_root_pt')
```diff
  0xfffffff0271081c8: cmp w9, #0x1
- 0xfffffff0271081cc: b.ne 0xfffffff027108600
+ 0xfffffff027108208: b.ne 0xfffffff027108638
  0xfffffff0271081e8: cmp w11, #0x2
- 0xfffffff0271081ec: b.hi 0xfffffff02710862c
+ 0xfffffff027108228: b.hi 0xfffffff027108664
  0xfffffff0271081f0: cmp w10, w20, uxtb
- 0xfffffff0271081f4: b.hi 0xfffffff02710862c
+ 0xfffffff027108230: b.hi 0xfffffff027108664
  0xfffffff02710820c: tst x8, #0x3
- 0xfffffff027108210: b.ne 0xfffffff027108680
+ 0xfffffff02710824c: b.ne 0xfffffff0271086b8
  0xfffffff027108224: cmp w8, #0x1
- 0xfffffff027108228: b.ne 0xfffffff0271086a0
+ 0xfffffff027108264: b.ne 0xfffffff0271086d8
  0xfffffff027108244: tst x9, x25
- 0xfffffff027108248: b.ne 0xfffffff0271086dc
+ 0xfffffff027108284: b.ne 0xfffffff027108714
  0xfffffff02710824c: tst x21, #0x3000
- 0xfffffff027108250: b.ne 0xfffffff027108730
+ 0xfffffff02710828c: b.ne 0xfffffff027108768
  0xfffffff02710825c: tst x21, x8
- 0xfffffff027108260: b.ne 0xfffffff027108750
+ 0xfffffff02710829c: b.ne 0xfffffff027108788
  0xfffffff027108280: bl 0xfffffff0270f9c60
- 0xfffffff027108284: cbz x0, 0xfffffff027108794
+ 0xfffffff0271082c0: cbz x0, 0xfffffff0271087cc
  0xfffffff0271082e4: cmp w8, w9
- 0xfffffff0271082e8: b.hi 0xfffffff0271087e8
- 0xfffffff0271082ec: tbnz w8, #0x0, 0xfffffff0271087e8
+ 0xfffffff027108324: b.hi 0xfffffff027108820
+ 0xfffffff027108328: tbnz w8, #0x0, 0xfffffff027108820
  0xfffffff0271082f4: cmp w28, #0x17
- 0xfffffff0271082f8: b.eq 0xfffffff027108820
+ 0xfffffff027108334: b.eq 0xfffffff027108858
  0xfffffff027108300: mov w9, #0x2
- 0xfffffff027108304: cash w9, w8, [x24]
- 0xfffffff027108308: mov x10, x28
+ 0xfffffff027108340: casah w9, w8, [x24]
  0xfffffff02710830c: cmp w9, #0x2
- 0xfffffff027108310: b.ne 0xfffffff0271088dc
+ 0xfffffff027108348: b.ne 0xfffffff02710895c
  ... (15 changed ops total, truncated)
```
##### `0xfffffff0270e5bfc` → `0xfffffff0270e5bfc` (3295 → 3295 instrs — refs: '/chosen', 'debug-enabled', 'arm-io/dart-tlbi-aperture')
```diff
  0xfffffff0270e827c: adrp x10, 0xfffffff02700a000
- 0xfffffff0270e8280: add x10, x10, #0xdfb
+ 0xfffffff0270e8280: add x10, x10, #0xdfb
  0xfffffff0270e82ac: adrp x10, 0xfffffff02700a000
- 0xfffffff0270e82b0: add x10, x10, #0xdfb
+ 0xfffffff0270e82b0: add x10, x10, #0xdfb
  0xfffffff0270e82e0: adrp x10, 0xfffffff02700a000
- 0xfffffff0270e82e4: add x10, x10, #0xdfb
+ 0xfffffff0270e82e4: add x10, x10, #0xdfb
  0xfffffff0270e8624: adrp x10, 0xfffffff02700a000
- 0xfffffff0270e8628: add x10, x10, #0xdfb
+ 0xfffffff0270e8628: add x10, x10, #0xdfb
  0xfffffff0270e8664: adrp x10, 0xfffffff02700a000
- 0xfffffff0270e8668: add x10, x10, #0xdfb
+ 0xfffffff0270e8668: add x10, x10, #0xdfb
  0xfffffff0270e8694: adrp x10, 0xfffffff02700a000
- 0xfffffff0270e8698: add x10, x10, #0xdfb
+ 0xfffffff0270e8698: add x10, x10, #0xdfb
  0xfffffff0270e86bc: adrp x10, 0xfffffff02700a000
- 0xfffffff0270e86c0: add x10, x10, #0xdfb
+ 0xfffffff0270e86c0: add x10, x10, #0xdfb
  0xfffffff0270e86e8: adrp x10, 0xfffffff02700a000
- 0xfffffff0270e86ec: add x10, x10, #0xdfb
+ 0xfffffff0270e86ec: add x10, x10, #0xdfb
  0xfffffff0270e8a2c: adrp x10, 0xfffffff02700a000
- 0xfffffff0270e8a30: add x10, x10, #0xdfb
+ 0xfffffff0270e8a30: add x10, x10, #0xdfb
  0xfffffff0270e8a60: adrp x10, 0xfffffff02700a000
- 0xfffffff0270e8a64: add x10, x10, #0xdfb
+ 0xfffffff0270e8a64: add x10, x10, #0xdfb
  0xfffffff0270e8a88: adrp x10, 0xfffffff02700a000
- 0xfffffff0270e8a8c: add x10, x10, #0xdfb
+ 0xfffffff0270e8a8c: add x10, x10, #0xdfb
  0xfffffff0270e8ab0: adrp x10, 0xfffffff02700a000
- 0xfffffff0270e8ab4: add x10, x10, #0xdfb
+ 0xfffffff0270e8ab4: add x10, x10, #0xdfb
  0xfffffff0270e8ad8: adrp x10, 0xfffffff02700a000
- 0xfffffff0270e8adc: add x10, x10, #0xdfb
+ 0xfffffff0270e8adc: add x10, x10, #0xdfb
  0xfffffff0270e8b00: adrp x10, 0xfffffff02700a000
- 0xfffffff0270e8b04: add x10, x10, #0xdfb
+ 0xfffffff0270e8b04: add x10, x10, #0xdfb
  ... (14 changed ops total, truncated)
```
##### `0xfffffff027100000` → `0xfffffff02710003c` (1747 → 1747 instrs — refs: '/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A', 'Could not find device tree in handoff region', '!(io_range->flags & HIB_PHYS_RANGE_FLAG_PROHIBITED)')
```diff
  0xfffffff0271001d8: adrp x0, 0xfffffff027015000
- 0xfffffff0271001dc: add x0, x0, #0xfd7
+ 0xfffffff027100218: add x0, x0, #0xfd7
  0xfffffff027101894: adrp x0, 0xfffffff027015000
- 0xfffffff027101898: add x0, x0, #0xfd7
+ 0xfffffff0271018d4: add x0, x0, #0xfd7
  0xfffffff0271019b4: adrp x0, 0xfffffff027015000
- 0xfffffff0271019b8: add x0, x0, #0xfd7
+ 0xfffffff0271019f4: add x0, x0, #0xfd7
  0xfffffff0271019d4: adrp x0, 0xfffffff027015000
- 0xfffffff0271019d8: add x0, x0, #0xfd7
+ 0xfffffff027101a14: add x0, x0, #0xfd7
  0xfffffff0271019ec: adrp x0, 0xfffffff027015000
- 0xfffffff0271019f0: add x0, x0, #0xfd7
+ 0xfffffff027101a2c: add x0, x0, #0xfd7
  0xfffffff027101a08: adrp x0, 0xfffffff027015000
- 0xfffffff027101a0c: add x0, x0, #0xfd7
+ 0xfffffff027101a48: add x0, x0, #0xfd7
  0xfffffff027101a28: adrp x0, 0xfffffff027015000
- 0xfffffff027101a2c: add x0, x0, #0xfd7
+ 0xfffffff027101a68: add x0, x0, #0xfd7
  0xfffffff027101a40: adrp x0, 0xfffffff027015000
- 0xfffffff027101a44: add x0, x0, #0xfd7
+ 0xfffffff027101a80: add x0, x0, #0xfd7
  0xfffffff027101a5c: adrp x0, 0xfffffff027015000
- 0xfffffff027101a60: add x0, x0, #0xfd7
+ 0xfffffff027101a9c: add x0, x0, #0xfd7
  0xfffffff027101a74: adrp x0, 0xfffffff027015000
- 0xfffffff027101a78: add x0, x0, #0xfd7
+ 0xfffffff027101ab4: add x0, x0, #0xfd7
  0xfffffff027101a90: adrp x0, 0xfffffff027015000
- 0xfffffff027101a94: add x0, x0, #0xfd7
+ 0xfffffff027101ad0: add x0, x0, #0xfd7
  0xfffffff027101aa8: adrp x0, 0xfffffff027015000
- 0xfffffff027101aac: add x0, x0, #0xfd7
+ 0xfffffff027101ae8: add x0, x0, #0xfd7
  0xfffffff027101ac0: adrp x0, 0xfffffff027015000
- 0xfffffff027101ac4: add x0, x0, #0xfd7
+ 0xfffffff027101b00: add x0, x0, #0xfd7
  0xfffffff027101adc: adrp x0, 0xfffffff027015000
- 0xfffffff027101ae0: add x0, x0, #0xfd7
+ 0xfffffff027101b1c: add x0, x0, #0xfd7
  ... (14 changed ops total, truncated)
```
##### `0xfffffff027102cd4` → `0xfffffff027102d10` (2240 → 2240 instrs — refs: 'key-sptm-ctrr', 'key-xnu-ctrr', 'key-exclave-original')
```diff
  0xfffffff02710435c: adrp x0, 0xfffffff027015000
- 0xfffffff027104360: add x0, x0, #0xfd7
+ 0xfffffff02710439c: add x0, x0, #0xfd7
  0xfffffff027104394: adrp x0, 0xfffffff027015000
- 0xfffffff027104398: add x0, x0, #0xfd7
+ 0xfffffff0271043d4: add x0, x0, #0xfd7
  0xfffffff0271043dc: adrp x0, 0xfffffff027015000
- 0xfffffff0271043e0: add x0, x0, #0xfd7
+ 0xfffffff02710441c: add x0, x0, #0xfd7
  0xfffffff027104d50: adrp x0, 0xfffffff027015000
- 0xfffffff027104d54: add x0, x0, #0xfd7
+ 0xfffffff027104d90: add x0, x0, #0xfd7
  0xfffffff027104d88: adrp x0, 0xfffffff027015000
- 0xfffffff027104d8c: add x0, x0, #0xfd7
+ 0xfffffff027104dc8: add x0, x0, #0xfd7
  0xfffffff027104dc0: adrp x0, 0xfffffff027015000
- 0xfffffff027104dc4: add x0, x0, #0xfd7
+ 0xfffffff027104e00: add x0, x0, #0xfd7
  0xfffffff027104df8: adrp x0, 0xfffffff027015000
- 0xfffffff027104dfc: add x0, x0, #0xfd7
+ 0xfffffff027104e38: add x0, x0, #0xfd7
  0xfffffff027104e44: adrp x0, 0xfffffff027015000
- 0xfffffff027104e48: add x0, x0, #0xfd7
+ 0xfffffff027104e84: add x0, x0, #0xfd7
  0xfffffff027104ef0: adrp x0, 0xfffffff027015000
- 0xfffffff027104ef4: add x0, x0, #0xfd7
+ 0xfffffff027104f30: add x0, x0, #0xfd7
```
##### `0xfffffff0270f3b6c` → `0xfffffff0270f3b6c` (3402 → 3402 instrs — refs: '/', '/defaults', 'pmap-io-ranges')
```diff
  0xfffffff0270f52d0: adrp x0, 0xfffffff027007000
- 0xfffffff0270f52d4: add x0, x0, #0xde8
+ 0xfffffff0270f52d4: add x0, x0, #0xde8
  0xfffffff0270f5780: adrp x0, 0xfffffff027007000
- 0xfffffff0270f5784: add x0, x0, #0xde8
+ 0xfffffff0270f5784: add x0, x0, #0xde8
  0xfffffff0270f6fec: adrp x0, 0xfffffff027007000
- 0xfffffff0270f6ff0: add x0, x0, #0xde8
+ 0xfffffff0270f6ff0: add x0, x0, #0xde8
  0xfffffff0270f7008: adrp x0, 0xfffffff027007000
- 0xfffffff0270f700c: add x0, x0, #0xde8
+ 0xfffffff0270f700c: add x0, x0, #0xde8
  0xfffffff0270f7024: adrp x0, 0xfffffff027007000
- 0xfffffff0270f7028: add x0, x0, #0xde8
+ 0xfffffff0270f7028: add x0, x0, #0xde8
  0xfffffff0270f7078: adrp x0, 0xfffffff027007000
- 0xfffffff0270f707c: add x0, x0, #0xde8
+ 0xfffffff0270f707c: add x0, x0, #0xde8
```
##### `0xfffffff0270d473c` → `0xfffffff0270d473c` (67 → 67 instrs — refs: 'chosen/hibernation', '/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A', 'chosen/hibernation node not found in DT for key')
```diff
  0xfffffff0270d4784: adrp x0, 0xfffffff027007000
- 0xfffffff0270d4788: add x0, x0, #0xde8
+ 0xfffffff0270d4788: add x0, x0, #0xde8
  0xfffffff0270d47e4: adrp x0, 0xfffffff027007000
- 0xfffffff0270d47e8: add x0, x0, #0xde8
+ 0xfffffff0270d47e8: add x0, x0, #0xde8
  0xfffffff0270d480c: adrp x0, 0xfffffff027007000
- 0xfffffff0270d4810: add x0, x0, #0xde8
+ 0xfffffff0270d4810: add x0, x0, #0xde8
```
##### `0xfffffff0270ffaa4` → `0xfffffff0270ffae0` (23 → 23 instrs)
```diff
  0xfffffff0270ffabc: mov x1, #0x0
- 0xfffffff0270ffac0: adr x30, 0xfffffff0270ffac8
+ 0xfffffff0270ffafc: adr x30, 0xfffffff0270ffb04
  0xfffffff0270ffad4: mov x1, #0x0
- 0xfffffff0270ffad8: adr x30, 0xfffffff0270ffae0
+ 0xfffffff0270ffb14: adr x30, 0xfffffff0270ffb1c
  0xfffffff0270ffaf0: mov x1, #0x0
- 0xfffffff0270ffaf4: adr x30, 0xfffffff0270ffafc
+ 0xfffffff0270ffb30: adr x30, 0xfffffff0270ffb38
```
##### `0xfffffff0270d5398` → `0xfffffff0270d5398` (362 → 362 instrs — refs: '/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A', 'key is all-zero', 'key not found in DT')
```diff
  0xfffffff0270d53f8: adrp x0, 0xfffffff027007000
- 0xfffffff0270d53fc: add x0, x0, #0xde8
+ 0xfffffff0270d53fc: add x0, x0, #0xde8
  0xfffffff0270d5928: adrp x0, 0xfffffff027007000
- 0xfffffff0270d592c: add x0, x0, #0xde8
+ 0xfffffff0270d592c: add x0, x0, #0xde8
```
##### `0xfffffff0270ddf74` → `0xfffffff0270ddf74` (199 → 199 instrs — refs: 'gen3_tlbi_cmd_payload_insert_field', '/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A', '%s: dart %s:%s:%d: error, value (0x%016llx_%016llx) exceeds ')
```diff
  0xfffffff0270de174: adrp x10, 0xfffffff02700a000
- 0xfffffff0270de178: add x10, x10, #0xdfb
+ 0xfffffff0270de178: add x10, x10, #0xdfb
  0xfffffff0270de1a8: adrp x10, 0xfffffff02700a000
- 0xfffffff0270de1ac: add x10, x10, #0xdfb
+ 0xfffffff0270de1ac: add x10, x10, #0xdfb
```
##### `0xfffffff0270e8f78` → `0xfffffff0270e8f78` (41 → 41 instrs — refs: 'state', 'dart_assert_prop_size', '/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A')
```diff
  0xfffffff0270e8fb4: adrp x10, 0xfffffff02700a000
- 0xfffffff0270e8fb8: add x10, x10, #0xdfb
+ 0xfffffff0270e8fb8: add x10, x10, #0xdfb
  0xfffffff0270e9000: adrp x10, 0xfffffff02700a000
- 0xfffffff0270e9004: add x10, x10, #0xdfb
+ 0xfffffff0270e9004: add x10, x10, #0xdfb
```
##### `0xfffffff0270d2060` → `0xfffffff0270d2060` (93 → 93 instrs — refs: 'SPTM-820.80.2|2026-12-02:01:28:33.817342|', 'SPTM-820.60.12|2026-11-14:16:07:45.331772|')
```diff
  0xfffffff0270d21c4: adrp x8, 0xfffffff027019000
- 0xfffffff0270d21c8: add x8, x8, #0x83b
+ 0xfffffff0270d21c8: add x8, x8, #0x83b
```
##### `0xfffffff0270ddb3c` → `0xfffffff0270ddb3c` (61 → 61 instrs — refs: 'state', 'gen3dart_write_dart_reg', '/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A')
```diff
  0xfffffff0270ddbc0: adrp x10, 0xfffffff02700a000
- 0xfffffff0270ddbc4: add x10, x10, #0xdfb
+ 0xfffffff0270ddbc4: add x10, x10, #0xdfb
```
##### `0xfffffff0270de838` → `0xfffffff0270de838` (123 → 123 instrs — refs: 'gen3dart_poll', '%s: dart %p (%s:%u): DART instance %u: %s still busy after %', 'gen3dart_read_dart_reg')
```diff
  0xfffffff0270de9dc: adrp x10, 0xfffffff02700a000
- 0xfffffff0270de9e0: add x10, x10, #0xdfb
+ 0xfffffff0270de9e0: add x10, x10, #0xdfb
```
##### `0xfffffff0270e04d4` → `0xfffffff0270e04d4` (67 → 67 instrs — refs: 'state', 'gen3dart_read_dart_reg', '/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A')
```diff
  0xfffffff0270e056c: adrp x10, 0xfffffff02700a000
- 0xfffffff0270e0570: add x10, x10, #0xdfb
+ 0xfffffff0270e0570: add x10, x10, #0xdfb
```
##### `0xfffffff0270e05e0` → `0xfffffff0270e05e0` (69 → 69 instrs — refs: 'state', 'gen3dart_verify_dapf_reg', '/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A')
```diff
  0xfffffff0270e0654: adrp x10, 0xfffffff02700a000
- 0xfffffff0270e0658: add x10, x10, #0xdfb
+ 0xfffffff0270e0658: add x10, x10, #0xdfb
```
##### `0xfffffff0270e172c` → `0xfffffff0270e172c` (74 → 74 instrs — refs: 'state', 'gen3dart_write_dapf_reg', '/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A')
```diff
  0xfffffff0270e17bc: adrp x10, 0xfffffff02700a000
- 0xfffffff0270e17c0: add x10, x10, #0xdfb
+ 0xfffffff0270e17c0: add x10, x10, #0xdfb
```
##### `0xfffffff0270e1854` → `0xfffffff0270e1854` (54 → 54 instrs — refs: 'state', 'gen3dart_read_dart_reg', '/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A')
```diff
  0xfffffff0270e18b4: adrp x10, 0xfffffff02700a000
- 0xfffffff0270e18b8: add x10, x10, #0xdfb
+ 0xfffffff0270e18b8: add x10, x10, #0xdfb
```
##### `0xfffffff0270e2758` → `0xfffffff0270e2758` (229 → 229 instrs — refs: 'level', 'tte->raw', 'gen3dart.c')
```diff
  0xfffffff0270e2a2c: adrp x10, 0xfffffff02700a000
- 0xfffffff0270e2a30: add x10, x10, #0xdfb
+ 0xfffffff0270e2a30: add x10, x10, #0xdfb
```
##### `0xfffffff0270e2aec` → `0xfffffff0270e2aec` (170 → 170 instrs — refs: 'gen3dart_invalidate_tlb_by_dva', 'state', 'gen3dart_invalidate_tlb')
```diff
  0xfffffff0270e2c7c: adrp x10, 0xfffffff02700a000
- 0xfffffff0270e2c80: add x10, x10, #0xdfb
+ 0xfffffff0270e2c80: add x10, x10, #0xdfb
```
##### `0xfffffff0270e46b4` → `0xfffffff0270e46b4` (252 → 252 instrs — refs: 'gen3dart_verify_sid_config', '%s: dart %p (%s:%u): DART instance %u: SID_CONFIG[%u] 0x%08x', 'gen3dart_write_dart_reg')
```diff
  0xfffffff0270e4958: adrp x10, 0xfffffff02700a000
- 0xfffffff0270e495c: add x10, x10, #0xdfb
+ 0xfffffff0270e495c: add x10, x10, #0xdfb
```
##### `0xfffffff0270e5980` → `0xfffffff0270e5980` (159 → 159 instrs — refs: 'sid', 'dart_id', 'gen3dart.c')
```diff
  0xfffffff0270e5bd4: adrp x10, 0xfffffff02700a000
- 0xfffffff0270e5bd8: add x10, x10, #0xdfb
+ 0xfffffff0270e5bd8: add x10, x10, #0xdfb
```
##### `0xfffffff0270e9148` → `0xfffffff0270e9148` (610 → 610 instrs — refs: 'vm-base', '%s-%d', 'vm-size')
```diff
  0xfffffff0270e9818: adrp x10, 0xfffffff02700a000
- 0xfffffff0270e981c: add x10, x10, #0xdfb
+ 0xfffffff0270e981c: add x10, x10, #0xdfb
```
##### `0xfffffff0270fe60c` → `0xfffffff0270fe648` (361 → 361 instrs — refs: 'dispatch.c', 'dispatch_state_machine', '%s(%s:%d) - txm_stack(%#llx), phys_type(%u), domain(%s), tab')
```diff
  0xfffffff0270feba0: mov w17, #0xd7e1
- 0xfffffff0270feba4: adr x30, 0xfffffff0270febac
+ 0xfffffff0270febe0: adr x30, 0xfffffff0270febe8
```
##### `0xfffffff0270febb0` → `0xfffffff0270febec` (36 → 36 instrs — refs: 'handle_exception_action', '%s: xnu_exc_return_handler not registered', '%s: vector_type not valid')
```diff
  0xfffffff0270fec30: mov x1, x9
- 0xfffffff0270fec34: adr x30, 0xfffffff0270fec3c
+ 0xfffffff0270fec70: adr x30, 0xfffffff0270fec78
```
##### `0xfffffff0270ff054` → `0xfffffff0270ff090` (104 → 104 instrs — refs: 'dispatch.c', 'dispatch_cmd_call_from_xnu_handler', '%s(%s:%d) - caller_domain(%s), domain_id(%u), table(%s), end')
```diff
  0xfffffff0270ff1e4: mov x1, x9
- 0xfffffff0270ff1e8: adr x30, 0xfffffff0270ff1f0
+ 0xfffffff0270ff224: adr x30, 0xfffffff0270ff22c
```
##### `0xfffffff0270ff1f4` → `0xfffffff0270ff230` (15 → 15 instrs)
```diff
  0xfffffff0270ff220: mov x1, x8
- 0xfffffff0270ff224: adr x30, 0xfffffff0270ff22c
+ 0xfffffff0270ff260: adr x30, 0xfffffff0270ff268
```
##### `0xfffffff0270ff7c4` → `0xfffffff0270ff800` (172 → 172 instrs — refs: 'get_callee_state', '%s: [SPTM Dispatch] Invalid hop count in get_callee_state. h', 'dispatch_cmd_handler')
```diff
  0xfffffff0270ffa64: mov x1, #0x0
- 0xfffffff0270ffa68: adr x30, 0xfffffff0270ffa70
+ 0xfffffff0270ffaa4: adr x30, 0xfffffff0270ffaac
```
##### `0xfffffff0270ffb00` → `0xfffffff0270ffb3c` (82 → 82 instrs — refs: 'dispatch_cmd_exception_saved_from_sk', '%s: Unexpected current_hop %llu (vector_type=%s (%u), dispat', '%s: Invalid exception vector type: %s (%u) (current_hop=%llu')
```diff
  0xfffffff0270ffc38: mov x1, x9
- 0xfffffff0270ffc3c: adr x30, 0xfffffff0270ffc44
+ 0xfffffff0270ffc78: adr x30, 0xfffffff0270ffc80
```
##### `0xfffffff0270ffe80` → `0xfffffff0270ffebc` (10 → 10 instrs)
```diff
  0xfffffff0270ffe98: mov x1, #0x0
- 0xfffffff0270ffe9c: adr x30, 0xfffffff0270ffea4
+ 0xfffffff0270ffed8: adr x30, 0xfffffff0270ffee0
```
##### `0xfffffff0270ffea8` → `0xfffffff0270ffee4` (7 → 7 instrs)
```diff
  0xfffffff0270ffeb4: mov x1, x8
- 0xfffffff0270ffeb8: adr x30, 0xfffffff0270ffec0
+ 0xfffffff0270ffef4: adr x30, 0xfffffff0270ffefc
```
##### `0xfffffff0270ffec4` → `0xfffffff0270fff00` (9 → 9 instrs)
```diff
  0xfffffff0270ffed8: mov x1, #0x1
- 0xfffffff0270ffedc: adr x30, 0xfffffff0270ffee4
+ 0xfffffff0270fff18: adr x30, 0xfffffff0270fff20
```
##### `0xfffffff0270fff2c` → `0xfffffff0270fff68` (14 → 14 instrs)
```diff
  0xfffffff0270fff54: mov x1, x19
- 0xfffffff0270fff58: adr x30, 0xfffffff0270fff60
+ 0xfffffff0270fff94: adr x30, 0xfffffff0270fff9c
```
##### `0xfffffff0270fff64` → `0xfffffff0270fffa0` (7 → 7 instrs)
```diff
  0xfffffff0270fff70: mov x1, x8
- 0xfffffff0270fff74: adr x30, 0xfffffff0270fff7c
+ 0xfffffff0270fffb0: adr x30, 0xfffffff0270fffb8
```
##### `0xfffffff0270fff80` → `0xfffffff0270fffbc` (8 → 8 instrs)
```diff
  0xfffffff0270fff90: mov x1, #0x3000000000000
- 0xfffffff0270fff94: adr x30, 0xfffffff0270fff9c
+ 0xfffffff0270fffd0: adr x30, 0xfffffff0270fffd8
```
##### `0xfffffff0270fffa0` → `0xfffffff0270fffdc` (9 → 9 instrs)
```diff
  0xfffffff0270fffb4: mov x1, #0x2000000000000
- 0xfffffff0270fffb8: adr x30, 0xfffffff0270fffc0
+ 0xfffffff0270ffff4: adr x30, 0xfffffff0270ffffc
```
##### `0xfffffff0270fffc4` → `0xfffffff027100000` (8 → 8 instrs)
```diff
  0xfffffff0270fffd4: mov x1, #0x0
- 0xfffffff0270fffd8: adr x30, 0xfffffff0270fffe0
+ 0xfffffff027100014: adr x30, 0xfffffff02710001c
```
##### `0xfffffff0270fffe4` → `0xfffffff027100020` (7 → 7 instrs)
```diff
  0xfffffff0270ffff0: mov x1, #0x0
- 0xfffffff0270ffff4: adr x30, 0xfffffff0270ffffc
+ 0xfffffff027100030: adr x30, 0xfffffff027100038
```
##### `0xfffffff027101b4c` → `0xfffffff027101b88` (24 → 24 instrs — refs: '/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A', ' Assertion failed: ', '/Library/Caches/com.apple.xbs/84D84196-F073-4669-BA2D-771546')
```diff
  0xfffffff027101b68: adrp x0, 0xfffffff027015000
- 0xfffffff027101b6c: add x0, x0, #0xfd7
+ 0xfffffff027101ba8: add x0, x0, #0xfd7
```
</details>
