# SPTM High-Level Diff: 27.3 (24C69) → 27.4 beta (24D5036h)

| Property | Old | New |
| :--- | :--- | :--- |
| **Binary Name** | `sptm.t8110.release` | `sptm.t8110.release` |
| **UUID** | `A31C3EAD-6D46-3ADC-A72E-3D1FE6A59B96` | `7C62F7EC-D6F5-31B9-B250-4AC1E55384D0` |
| **File Size** | `1,212,448` B | `1,212,448` B |
| **Semantic Strings** | `2482` | `2482` (+1 / -1) |

## Segment & Section Deltas

| Section | Old Size | New Size | Delta |
| :--- | ---: | ---: | ---: |
| `__TEXT.__cstring` | `0x15360` (86880) | `0x1535f` (86879) | `-1` |
| `__TEXT.__const` | `0xa74` (2676) | `0xa74` (2676) | `0` |
| `__TEXT.__binname` | `0x40` (64) | `0x40` (64) | `0` |
| `__TEXT.__chain_starts` | `0x14` (20) | `0x14` (20) | `0` |
| `__DATA_CONST.__const` | `0x7b00` (31488) | `0x7b00` (31488) | `0` |
| `__LATE_CONST.__late_const` | `0x70840` (460864) | `0x70840` (460864) | `0` |
| `__TEXT_EXEC.__text` | `0x5cdac` (380332) | `0x5cddc` (380380) | `+48` |
| `__TEXT_EXEC.__exc` | `0x2000` (8192) | `0x2000` (8192) | `0` |
| `__LAST.__pinst` | `0xc` (12) | `0xc` (12) | `0` |
| `__DATA.__data` | `0xf` (15) | `0xf` (15) | `0` |
| `__DATA.__auth_ptr` | `0x18` (24) | `0x18` (24) | `0` |
| `__DATA.__bss` | `0x5fa8` (24488) | `0x5fa8` (24488) | `0` |
| `__DATA.__common` | `0xb488` (46216) | `0xb488` (46216) | `0` |
| `__BOOTDATA.__data` | `0x18000` (98304) | `0x18000` (98304) | `0` |

## Categorized String & Security-Boundary Deltas

#### Other (+1 / -1)

```diff
+ SPTM-820.80.2|2026-12-02:01:28:33.817342|
- SPTM-820.60.12|2026-11-14:16:07:45.331772|
```

### __TEXT_EXEC.__text Function Diff

- **Functions**: `636` → `636` (`identical=582`, `changed=54`, `added=0`, `removed=0`)

#### Changed Functions

| Old VA | New VA | Instrs (Old → New) | Changed Ops | Referenced Strings |
| :--- | :--- | :---: | ---: | :--- |
| `0xfffffff0270e2010` | `0xfffffff0270e2014` | `132 → 146` | `20` | `XNU_CPUTRACE_VA_BUFFER`, `iommu_set_page_pinned_state`, `%s: Only CPUTrace is allowed to call %s() with type %u - %s/%s`, `sptm_types.c`, +8 more |
| `0xfffffff0270deae4` | `0xfffffff0270deae4` | `89 → 90` | `15` | `sptm_types.c`, `frame_acquire`, `%s(%s:%d) - fte(%p), paddr(%#llx), fte->type(%s), fte->in_flight…`, `INVALID_FRAME_TYPE` |
| `0xfffffff0270ec40c` | `0xfffffff0270ec448` | `734 → 731` | `15` | `crt_mapcnt_inc`, `release_shared_root_pt`, `release_root_pt`, `cpu_root_table_tsd`, +40 more |
| `0xfffffff0270e4834` | `0xfffffff0270e4870` | `1773 → 1773` | `14` | `/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A0122…`, `Could not find device tree in handoff region`, `!(io_range->flags & HIB_PHYS_RANGE_FLAG_PROHIBITED)`, `chosen/memory-map`, +54 more |
| `0xfffffff0270e75b8` | `0xfffffff0270e75f4` | `2219 → 2219` | `10` | `key-sptm-ctrr`, `key-xnu-ctrr`, `key-exclave-original`, `key-exclave`, +37 more |
| `0xfffffff0270cbc14` | `0xfffffff0270cbc14` | `943 → 943` | `9` | `/chosen`, `debug-enabled`, `dart-clock-protection`, `dart-ps-wr-dis-entries`, +19 more |
| `0xfffffff0270ccad0` | `0xfffffff0270ccad0` | `3378 → 3378` | `9` | `dart-id`, `name`, `dart-sep`, `txm-secure-channel-base`, +167 more |
| `0xfffffff0270d96cc` | `0xfffffff0270d96cc` | `3344 → 3344` | `6` | `/`, `/defaults`, `pmap-io-ranges`, `dynamic iboot`, +93 more |
| `0xfffffff0270c6c3c` | `0xfffffff0270c6c3c` | `80 → 80` | `4` | `t8110dart_set_ps_wr_dis`, `/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A0122…`, `%s: dart %s:%s:%d: Failed to set WR_DIS bit`, `dart_ps_wr_dis_map`, +4 more |
| `0xfffffff0270b81bc` | `0xfffffff0270b81bc` | `67 → 67` | `3` | `chosen/hibernation`, `/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A0122…`, `chosen/hibernation node not found in DT for key`, `key has unexpected size`, +2 more |
| `0xfffffff0270c54bc` | `0xfffffff0270c54bc` | `1504 → 1504` | `3` | `state->power_state`, `dart_id`, `t8110dart.c`, `sptm_t8110dart_powerup`, +64 more |
| `0xfffffff0270c6f28` | `0xfffffff0270c6f28` | `792 → 792` | `3` | `t8110dart_read_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `down`, `sptm_t8110dart_disable_clock_protection`, +38 more |
| `0xfffffff0270e4370` | `0xfffffff0270e43ac` | `23 → 23` | `3` | — |
| `0xfffffff0270b8e78` | `0xfffffff0270b8e78` | `378 → 378` | `2` | `/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A0122…`, `key is all-zero`, `key not found in DT`, `/Library/Caches/com.apple.xbs/84D84196-F073-4669-BA2D-7715468531…` |
| `0xfffffff0270cff98` | `0xfffffff0270cff98` | `41 → 41` | `2` | `state`, `dart_assert_prop_size`, `/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A0122…`, `%s: dart %s:%s:%d: %s == NULL`, +3 more |
| `0xfffffff0270b4b6c` | `0xfffffff0270b4b6c` | `122 → 122` | `1` | `SPTM-820.80.2\|2026-12-02:01:28:33.817342\|`, `SPTM-820.60.12\|2026-11-14:16:07:45.331772\|` |
| `0xfffffff0270b4f38` | `0xfffffff0270b4f38` | `434 → 434` | `1` | `TXM-ro`, `BootKC-ro`, `BootKC-le`, `AuxKC-rw`, +7 more |
| `0xfffffff0270c2114` | `0xfffffff0270c2114` | `147 → 147` | `1` | `t8110dart_read_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `state`, `t8110dart_poll`, +6 more |
| `0xfffffff0270c23c4` | `0xfffffff0270c23c4` | `40 → 40` | `1` | `state`, `t8110dart_write_dart_reg`, `/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A0122…`, `%s: dart %s:%s:%d: %s == NULL`, +2 more |
| `0xfffffff0270c39a8` | `0xfffffff0270c39a8` | `17 → 17` | `1` | `state`, `t8110dart_sid_is_valid`, `/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A0122…`, `%s: dart %s:%s:%d: %s == NULL`, +1 more |
| `0xfffffff0270c3a1c` | `0xfffffff0270c3a1c` | `17 → 17` | `1` | `state`, `t8110dart_sid_is_valid_apf_remap`, `/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A0122…`, `%s: dart %s:%s:%d: %s == NULL`, +1 more |
| `0xfffffff0270c528c` | `0xfffffff0270c528c` | `71 → 71` | `1` | `state`, `t8110dart_verify_bypass`, `/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A0122…`, `%s: dart %s:%s:%d: %s == NULL`, +4 more |
| `0xfffffff0270c53a8` | `0xfffffff0270c53a8` | `69 → 69` | `1` | `state`, `t8110dart_read_dapf_reg`, `/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A0122…`, `%s: dart %s:%s:%d: %s == NULL`, +5 more |
| `0xfffffff0270c6d7c` | `0xfffffff0270c6d7c` | `53 → 53` | `1` | `state`, `t8110dart_write_dapf_reg`, `/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A0122…`, `%s: dart %s:%s:%d: %s == NULL`, +3 more |
| `0xfffffff0270c6e50` | `0xfffffff0270c6e50` | `54 → 54` | `1` | `state`, `t8110dart_read_dart_reg`, `/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A0122…`, `%s: dart %s:%s:%d: %s == NULL`, +4 more |
| `0xfffffff0270c83e0` | `0xfffffff0270c83e0` | `243 → 243` | `1` | `level`, `tte->raw`, `t8110dart.c`, `t8110dart_walk_tables`, +7 more |
| `0xfffffff0270c87ac` | `0xfffffff0270c87ac` | `241 → 241` | `1` | `t8110dart_invalidate_tlb_by_dva`, `state`, `t8110dart_invalidate_tlb`, `/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A0122…`, +13 more |
| `0xfffffff0270ca5ec` | `0xfffffff0270ca5ec` | `242 → 242` | `1` | `t8110dart_verify_sid_config`, `%s: dart %p (%s:%u): DART instance %u: SID_CONFIG[%u] 0x%08x doe…`, `t8110dart_write_dart_reg`, `t8110dart_read_dart_reg`, +17 more |
| `0xfffffff0270cb980` | `0xfffffff0270cb980` | `165 → 165` | `1` | `t8110dart.c`, `t8110dart_retype_in`, `%s(%s:%d) - new_type(%s)\n`, `dart_id`, +10 more |
| `0xfffffff0270d0168` | `0xfffffff0270d0168` | `720 → 720` | `1` | `apf-bypass`, `%s-%d`, `vm-base`, `vm-size`, +33 more |
| `0xfffffff0270e2f80` | `0xfffffff0270e2fbc` | `369 → 369` | `1` | `dispatch.c`, `dispatch_state_machine`, `%s(%s:%d) - txm_stack(%#llx), phys_type(%u), domain(%s), table(%…`, `INVALID_DISPATCH_STATE`, +20 more |
| `0xfffffff0270e3544` | `0xfffffff0270e3580` | `36 → 36` | `1` | `handle_exception_action`, `%s: xnu_exc_return_handler not registered`, `%s: vector_type not valid` |
| `0xfffffff0270e39e8` | `0xfffffff0270e3a24` | `104 → 104` | `1` | `dispatch.c`, `dispatch_cmd_call_from_xnu_handler`, `%s(%s:%d) - caller_domain(%s), domain_id(%u), table(%s), endpoin…`, `SPTM_DISPATCH_TABLE_XNU_BOOTSTRAP`, +2 more |
| `0xfffffff0270e3b88` | `0xfffffff0270e3bc4` | `15 → 15` | `1` | — |
| `0xfffffff0270e4080` | `0xfffffff0270e40bc` | `176 → 176` | `1` | `get_callee_state`, `%s: [SPTM Dispatch] Invalid hop count in get_callee_state. hop_c…`, `dispatch_cmd_handler`, `%s: Invalid calling_exec_mode %u`, +4 more |
| `0xfffffff0270e43cc` | `0xfffffff0270e4408` | `82 → 82` | `1` | `dispatch_cmd_exception_saved_from_sk`, `%s: Unexpected current_hop %llu (vector_type=%s (%u), dispatch_s…`, `%s: Invalid exception vector type: %s (%u) (current_hop=%llu, di…`, `INVALID_VECTOR_TYPE`, +1 more |
| `0xfffffff0270e46b4` | `0xfffffff0270e46f0` | `10 → 10` | `1` | — |
| `0xfffffff0270e46dc` | `0xfffffff0270e4718` | `7 → 7` | `1` | — |
| `0xfffffff0270e46f8` | `0xfffffff0270e4734` | `9 → 9` | `1` | — |
| `0xfffffff0270e4760` | `0xfffffff0270e479c` | `14 → 14` | `1` | — |
| `0xfffffff0270e4798` | `0xfffffff0270e47d4` | `7 → 7` | `1` | — |
| `0xfffffff0270e47b4` | `0xfffffff0270e47f0` | `8 → 8` | `1` | — |
| `0xfffffff0270e47d4` | `0xfffffff0270e4810` | `9 → 9` | `1` | — |
| `0xfffffff0270e47f8` | `0xfffffff0270e4834` | `8 → 8` | `1` | — |
| `0xfffffff0270e4818` | `0xfffffff0270e4854` | `7 → 7` | `1` | — |
| `0xfffffff0270e63e8` | `0xfffffff0270e6424` | `24 → 24` | `1` | `/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A0122…`, ` Assertion failed: `, `/Library/Caches/com.apple.xbs/84D84196-F073-4669-BA2D-7715468531…` |
| `0xfffffff0270e695c` | `0xfffffff0270e6998` | `122 → 122` | `1` | `!sptm_add_overflow(count, offset, &total_count)`, `!sptm_add_overflow(page, count, &total_count)`, `!sptm_add_overflow(bitmap->last_page, 1, &total_count)`, `!sptm_add_overflow(next_free_in_bank, bitmap_count, &total_count…`, +6 more |
| `0xfffffff0270e6fa8` | `0xfffffff0270e6fe4` | `92 → 92` | `1` | `(hib_ctx->page_list != NULL) && (hib_ctx->next_free_page != 0)`, `/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A0122…`, `Invalid bitmap page attempted to be allocated`, `hib_ctx->restore_slide != 0`, +4 more |
| `0xfffffff0270e7118` | `0xfffffff0270e7154` | `146 → 146` | `1` | `/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A0122…`, ` Assertion failed: `, `IS_PTE_INVALID(table_base[index + i])`, `level < LEAF_TABLE_LEVEL`, +7 more |
| `0xfffffff0270ed004` | `0xfffffff0270ed034` | `462 → 462` | `1` | `release_shared_root_pt`, `release_root_pt`, `parent_tte`, `parent_ttep`, +26 more |
| `0xfffffff0270f0674` | `0xfffffff0270f06a4` | `145 → 145` | `1` | `cpu_root_table_tsd`, `%s: Type (%s) class of FTE (%p) does not match the type class of…`, `shared_root_fte`, `sptm.c`, +14 more |
| `0xfffffff0270f08b8` | `0xfffffff0270f08e8` | `304 → 304` | `1` | `user_root_fte`, `sptm.c`, `sptm_set_shared_region`, `%s(%s:%d) - %s(%#llx)\n`, +21 more |
| `0xfffffff0270f2820` | `0xfffffff0270f2850` | `168 → 168` | `1` | `release_shared_root_pt`, `release_root_pt`, `release_user_root_pt`, `%s: rw_guard_release_shared: %p`, +7 more |
| `0xfffffff0270f3bdc` | `0xfffffff0270f3c0c` | `232 → 232` | `1` | `XNU_DEFAULT`, `sptm_guest_dispatch`, `%s: per-cpu last_avncr_paddr already set (%llx)`, `sptm.c`, +15 more |

<details>
<summary><i>View normalized instruction diffs (top 40 of 54)</i></summary>

##### `0xfffffff0270e2010` → `0xfffffff0270e2014` (132 → 146 instrs — refs: 'XNU_CPUTRACE_VA_BUFFER', 'iommu_set_page_pinned_state', '%s: Only CPUTrace is allowed to call %s() with type %u - %s/')
```diff
  0xfffffff0270e2024: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270e2028: cbz x8, 0xfffffff0270e2150
+ 0xfffffff0270e202c: cbz x8, 0xfffffff0270e2164
  0xfffffff0270e2038: cmp x9, #0x9
- 0xfffffff0270e203c: b.hs 0xfffffff0270e2158
+ 0xfffffff0270e2040: b.hs 0xfffffff0270e216c
  0xfffffff0270e2058: cmp w8, #0x2
- 0xfffffff0270e205c: b.lo 0xfffffff0270e2170
- 0xfffffff0270e2060: tbnz w8, #0x0, 0xfffffff0270e2170
+ 0xfffffff0270e2060: b.lo 0xfffffff0270e2184
+ 0xfffffff0270e2064: tbnz w8, #0x0, 0xfffffff0270e2184
  0xfffffff0270e2068: ldrb w8, [x8, #0x701]
- 0xfffffff0270e206c: cbz w8, 0xfffffff0270e2198
- 0xfffffff0270e2070: tbnz w8, #0x2, 0xfffffff0270e2198
+ 0xfffffff0270e2070: cbz w8, 0xfffffff0270e21ac
+ 0xfffffff0270e2074: tbnz w8, #0x2, 0xfffffff0270e21ac
  0xfffffff0270e2078: mov w9, #0x2
- 0xfffffff0270e207c: cash w9, w8, [x0]
+ 0xfffffff0270e2080: casah w9, w8, [x0]
  0xfffffff0270e2080: cmp w9, #0x2
- 0xfffffff0270e2084: b.ne 0xfffffff0270e21d4
+ 0xfffffff0270e2088: b.ne 0xfffffff0270e21e8
  0xfffffff0270e20d8: cmp x8, #0x43
- 0xfffffff0270e20dc: b.hi 0xfffffff0270e2214
+ 0xfffffff0270e20e0: b.hi 0xfffffff0270e2238
  0xfffffff0270e2110: bl 0xfffffff0270f4af8
+ 0xfffffff0270e2118: ldrb w9, [x0, #0x2]
+ 0xfffffff0270e211c: cmp x9, #0x43
+ 0xfffffff0270e2120: b.hi 0xfffffff0270e2244
+ 0xfffffff0270e2124: adrp x10, 0xfffffff02701e000
+ 0xfffffff0270e2128: add x10, x10, #0x698
+ 0xfffffff0270e212c: ldr x9, [x10, x9, lsl #3]
  0xfffffff0270e2114: stp x8, x1, [sp, #0x28]
- 0xfffffff0270e2118: adrp x9, 0xfffffff02700f000
- 0xfffffff0270e211c: add x9, x9, #0xa5c
  0xfffffff0270e2124: mov w8, #0xec2
- 0xfffffff0270e2128: str x8, [sp, #0x10]
+ 0xfffffff0270e213c: adrp x9, 0xfffffff027012000
+ 0xfffffff0270e2140: add x9, x9, #0xa2b
+ 0xfffffff0270e2144: stp x9, x8, [sp, #0x8]
  ... (20 changed ops total, truncated)
```
##### `0xfffffff0270deae4` → `0xfffffff0270deae4` (89 → 90 instrs — refs: 'sptm_types.c', 'frame_acquire', '%s(%s:%d) - fte(%p), paddr(%#llx), fte->type(%s), fte->in_fl')
```diff
  0xfffffff0270deb78: b.ne 0xfffffff0270deba8
- 0xfffffff0270deb7c: add x9, x8, x8, lsl #3
- 0xfffffff0270deb80: adrp x10, 0xfffffff027092000
- 0xfffffff0270deb84: add x10, x10, #0x200
- 0xfffffff0270deb88: add x9, x10, x9, lsl #4
- 0xfffffff0270deb8c: ldrb w9, [x9, #0x33]
- 0xfffffff0270deb90: tbz w9, #0x0, 0xfffffff0270debf4
+ 0xfffffff0270deb7c: add x8, x8, x8, lsl #3
+ 0xfffffff0270deb80: adrp x9, 0xfffffff027092000
+ 0xfffffff0270deb84: add x9, x9, #0x200
+ 0xfffffff0270deb88: add x8, x9, x8, lsl #4
+ 0xfffffff0270deb8c: ldrb w8, [x8, #0x33]
+ 0xfffffff0270deb90: tbz w8, #0x0, 0xfffffff0270debf4
  0xfffffff0270deba8: cmp w8, #0x43
- 0xfffffff0270debac: b.hi 0xfffffff0270dec30
+ 0xfffffff0270debac: b.hi 0xfffffff0270dec34
  0xfffffff0270debf0: bl 0xfffffff0270f4b38
- 0xfffffff0270debf4: mov w9, #0x1
- 0xfffffff0270debf8: mov w10, #0x2
- 0xfffffff0270debfc: cash w10, w9, [x0]
- 0xfffffff0270dec00: cmp w10, #0x2
+ 0xfffffff0270debf4: mov w8, #0x1
+ 0xfffffff0270debf8: mov w9, #0x2
+ 0xfffffff0270debfc: casah w9, w8, [x0]
+ 0xfffffff0270dec00: cmp w9, #0x2
  0xfffffff0270dec04: b.eq 0xfffffff0270deb94
- 0xfffffff0270dec08: cmp w8, #0x43
+ 0xfffffff0270dec08: ldrb w8, [x0, #0x2]
+ 0xfffffff0270dec0c: cmp x8, #0x43
  0xfffffff0270dec28: mov w8, #0xaea
- 0xfffffff0270dec2c: b 0xfffffff0270debcc
+ 0xfffffff0270dec30: b 0xfffffff0270debcc
  0xfffffff0270dec34: add x8, x8, #0xc6b
- 0xfffffff0270dec38: b 0xfffffff0270debbc
+ 0xfffffff0270dec3c: b 0xfffffff0270debbc
```
##### `0xfffffff0270ec40c` → `0xfffffff0270ec448` (734 → 731 instrs — refs: 'crt_mapcnt_inc', 'release_shared_root_pt', 'release_root_pt')
```diff
  0xfffffff0270ec45c: cmp w9, #0x1
- 0xfffffff0270ec460: b.ne 0xfffffff0270ec894
+ 0xfffffff0270ec49c: b.ne 0xfffffff0270ec8cc
  0xfffffff0270ec47c: cmp w11, #0x2
- 0xfffffff0270ec480: b.hi 0xfffffff0270ec8c0
+ 0xfffffff0270ec4bc: b.hi 0xfffffff0270ec8f8
  0xfffffff0270ec484: cmp w10, w20, uxtb
- 0xfffffff0270ec488: b.hi 0xfffffff0270ec8c0
+ 0xfffffff0270ec4c4: b.hi 0xfffffff0270ec8f8
  0xfffffff0270ec4a0: tst x8, #0x3
- 0xfffffff0270ec4a4: b.ne 0xfffffff0270ec914
+ 0xfffffff0270ec4e0: b.ne 0xfffffff0270ec94c
  0xfffffff0270ec4b8: cmp w8, #0x1
- 0xfffffff0270ec4bc: b.ne 0xfffffff0270ec934
+ 0xfffffff0270ec4f8: b.ne 0xfffffff0270ec96c
  0xfffffff0270ec4d8: tst x9, x25
- 0xfffffff0270ec4dc: b.ne 0xfffffff0270ec970
+ 0xfffffff0270ec518: b.ne 0xfffffff0270ec9a8
  0xfffffff0270ec4e0: tst x21, #0x3000
- 0xfffffff0270ec4e4: b.ne 0xfffffff0270ec9c4
+ 0xfffffff0270ec520: b.ne 0xfffffff0270ec9fc
  0xfffffff0270ec4f0: tst x21, x8
- 0xfffffff0270ec4f4: b.ne 0xfffffff0270ec9e4
+ 0xfffffff0270ec530: b.ne 0xfffffff0270eca1c
  0xfffffff0270ec514: bl 0xfffffff0270decb8
- 0xfffffff0270ec518: cbz x0, 0xfffffff0270eca28
+ 0xfffffff0270ec554: cbz x0, 0xfffffff0270eca60
  0xfffffff0270ec578: cmp w8, w9
- 0xfffffff0270ec57c: b.hi 0xfffffff0270eca7c
- 0xfffffff0270ec580: tbnz w8, #0x0, 0xfffffff0270eca7c
+ 0xfffffff0270ec5b8: b.hi 0xfffffff0270ecab4
+ 0xfffffff0270ec5bc: tbnz w8, #0x0, 0xfffffff0270ecab4
  0xfffffff0270ec588: cmp w28, #0x17
- 0xfffffff0270ec58c: b.eq 0xfffffff0270ecab4
+ 0xfffffff0270ec5c8: b.eq 0xfffffff0270ecaec
  0xfffffff0270ec594: mov w9, #0x2
- 0xfffffff0270ec598: cash w9, w8, [x24]
- 0xfffffff0270ec59c: mov x10, x28
+ 0xfffffff0270ec5d4: casah w9, w8, [x24]
  0xfffffff0270ec5a0: cmp w9, #0x2
- 0xfffffff0270ec5a4: b.ne 0xfffffff0270ecb70
+ 0xfffffff0270ec5dc: b.ne 0xfffffff0270ecbf0
  ... (15 changed ops total, truncated)
```
##### `0xfffffff0270e4834` → `0xfffffff0270e4870` (1773 → 1773 instrs — refs: '/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A', 'Could not find device tree in handoff region', '!(io_range->flags & HIB_PHYS_RANGE_FLAG_PROHIBITED)')
```diff
  0xfffffff0270e4a2c: adrp x0, 0xfffffff027016000
- 0xfffffff0270e4a30: add x0, x0, #0x2d8
+ 0xfffffff0270e4a6c: add x0, x0, #0x2d8
  0xfffffff0270e6130: adrp x0, 0xfffffff027016000
- 0xfffffff0270e6134: add x0, x0, #0x2d8
+ 0xfffffff0270e6170: add x0, x0, #0x2d8
  0xfffffff0270e6250: adrp x0, 0xfffffff027016000
- 0xfffffff0270e6254: add x0, x0, #0x2d8
+ 0xfffffff0270e6290: add x0, x0, #0x2d8
  0xfffffff0270e6270: adrp x0, 0xfffffff027016000
- 0xfffffff0270e6274: add x0, x0, #0x2d8
+ 0xfffffff0270e62b0: add x0, x0, #0x2d8
  0xfffffff0270e6288: adrp x0, 0xfffffff027016000
- 0xfffffff0270e628c: add x0, x0, #0x2d8
+ 0xfffffff0270e62c8: add x0, x0, #0x2d8
  0xfffffff0270e62a4: adrp x0, 0xfffffff027016000
- 0xfffffff0270e62a8: add x0, x0, #0x2d8
+ 0xfffffff0270e62e4: add x0, x0, #0x2d8
  0xfffffff0270e62c4: adrp x0, 0xfffffff027016000
- 0xfffffff0270e62c8: add x0, x0, #0x2d8
+ 0xfffffff0270e6304: add x0, x0, #0x2d8
  0xfffffff0270e62dc: adrp x0, 0xfffffff027016000
- 0xfffffff0270e62e0: add x0, x0, #0x2d8
+ 0xfffffff0270e631c: add x0, x0, #0x2d8
  0xfffffff0270e62f8: adrp x0, 0xfffffff027016000
- 0xfffffff0270e62fc: add x0, x0, #0x2d8
+ 0xfffffff0270e6338: add x0, x0, #0x2d8
  0xfffffff0270e6310: adrp x0, 0xfffffff027016000
- 0xfffffff0270e6314: add x0, x0, #0x2d8
+ 0xfffffff0270e6350: add x0, x0, #0x2d8
  0xfffffff0270e632c: adrp x0, 0xfffffff027016000
- 0xfffffff0270e6330: add x0, x0, #0x2d8
+ 0xfffffff0270e636c: add x0, x0, #0x2d8
  0xfffffff0270e6344: adrp x0, 0xfffffff027016000
- 0xfffffff0270e6348: add x0, x0, #0x2d8
+ 0xfffffff0270e6384: add x0, x0, #0x2d8
  0xfffffff0270e635c: adrp x0, 0xfffffff027016000
- 0xfffffff0270e6360: add x0, x0, #0x2d8
+ 0xfffffff0270e639c: add x0, x0, #0x2d8
  0xfffffff0270e6378: adrp x0, 0xfffffff027016000
- 0xfffffff0270e637c: add x0, x0, #0x2d8
+ 0xfffffff0270e63b8: add x0, x0, #0x2d8
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270e75b8` → `0xfffffff0270e75f4` (2219 → 2219 instrs — refs: 'key-sptm-ctrr', 'key-xnu-ctrr', 'key-exclave-original')
```diff
  0xfffffff0270e8bd8: adrp x0, 0xfffffff027016000
- 0xfffffff0270e8bdc: add x0, x0, #0x2d8
+ 0xfffffff0270e8c18: add x0, x0, #0x2d8
  0xfffffff0270e8c10: adrp x0, 0xfffffff027016000
- 0xfffffff0270e8c14: add x0, x0, #0x2d8
+ 0xfffffff0270e8c50: add x0, x0, #0x2d8
  0xfffffff0270e8c58: adrp x0, 0xfffffff027016000
- 0xfffffff0270e8c5c: add x0, x0, #0x2d8
+ 0xfffffff0270e8c98: add x0, x0, #0x2d8
  0xfffffff0270e95c4: adrp x0, 0xfffffff027016000
- 0xfffffff0270e95c8: add x0, x0, #0x2d8
+ 0xfffffff0270e9604: add x0, x0, #0x2d8
  0xfffffff0270e95fc: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9600: add x0, x0, #0x2d8
+ 0xfffffff0270e963c: add x0, x0, #0x2d8
  0xfffffff0270e9634: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9638: add x0, x0, #0x2d8
+ 0xfffffff0270e9674: add x0, x0, #0x2d8
  0xfffffff0270e966c: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9670: add x0, x0, #0x2d8
+ 0xfffffff0270e96ac: add x0, x0, #0x2d8
  0xfffffff0270e96b8: adrp x0, 0xfffffff027016000
- 0xfffffff0270e96bc: add x0, x0, #0x2d8
+ 0xfffffff0270e96f8: add x0, x0, #0x2d8
  0xfffffff0270e9754: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9758: add x0, x0, #0x2d8
+ 0xfffffff0270e9794: add x0, x0, #0x2d8
  0xfffffff0270e9840: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9844: add x0, x0, #0x2d8
+ 0xfffffff0270e9880: add x0, x0, #0x2d8
```
##### `0xfffffff0270cbc14` → `0xfffffff0270cbc14` (943 → 943 instrs — refs: '/chosen', 'debug-enabled', 'dart-clock-protection')
```diff
  0xfffffff0270cc90c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cc910: add x10, x10, #0x131
+ 0xfffffff0270cc910: add x10, x10, #0x131
  0xfffffff0270cc944: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cc948: add x10, x10, #0x131
+ 0xfffffff0270cc948: add x10, x10, #0x131
  0xfffffff0270cc96c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cc970: add x10, x10, #0x131
+ 0xfffffff0270cc970: add x10, x10, #0x131
  0xfffffff0270cc994: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cc998: add x10, x10, #0x131
+ 0xfffffff0270cc998: add x10, x10, #0x131
  0xfffffff0270cc9bc: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cc9c0: add x10, x10, #0x131
+ 0xfffffff0270cc9c0: add x10, x10, #0x131
  0xfffffff0270cc9ec: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cc9f0: add x10, x10, #0x131
+ 0xfffffff0270cc9f0: add x10, x10, #0x131
  0xfffffff0270cca38: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cca3c: add x10, x10, #0x131
+ 0xfffffff0270cca3c: add x10, x10, #0x131
  0xfffffff0270cca60: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cca64: add x10, x10, #0x131
+ 0xfffffff0270cca64: add x10, x10, #0x131
  0xfffffff0270cca88: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cca8c: add x10, x10, #0x131
+ 0xfffffff0270cca8c: add x10, x10, #0x131
```
##### `0xfffffff0270ccad0` → `0xfffffff0270ccad0` (3378 → 3378 instrs — refs: 'dart-id', 'name', 'dart-sep')
```diff
  0xfffffff0270ceec0: adrp x10, 0xfffffff02700b000
- 0xfffffff0270ceec4: add x10, x10, #0x131
+ 0xfffffff0270ceec4: add x10, x10, #0x131
  0xfffffff0270cf0f4: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cf0f8: add x10, x10, #0x131
+ 0xfffffff0270cf0f8: add x10, x10, #0x131
  0xfffffff0270cf124: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cf128: add x10, x10, #0x131
+ 0xfffffff0270cf128: add x10, x10, #0x131
  0xfffffff0270cf76c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cf770: add x10, x10, #0x131
+ 0xfffffff0270cf770: add x10, x10, #0x131
  0xfffffff0270cf7a4: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cf7a8: add x10, x10, #0x131
+ 0xfffffff0270cf7a8: add x10, x10, #0x131
  0xfffffff0270cf7d4: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cf7d8: add x10, x10, #0x131
+ 0xfffffff0270cf7d8: add x10, x10, #0x131
  0xfffffff0270cf7fc: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cf800: add x10, x10, #0x131
+ 0xfffffff0270cf800: add x10, x10, #0x131
  0xfffffff0270cf828: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cf82c: add x10, x10, #0x131
+ 0xfffffff0270cf82c: add x10, x10, #0x131
  0xfffffff0270cfb98: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cfb9c: add x10, x10, #0x131
+ 0xfffffff0270cfb9c: add x10, x10, #0x131
```
##### `0xfffffff0270d96cc` → `0xfffffff0270d96cc` (3344 → 3344 instrs — refs: '/', '/defaults', 'pmap-io-ranges')
```diff
  0xfffffff0270db0a0: adrp x0, 0xfffffff027007000
- 0xfffffff0270db0a4: add x0, x0, #0xc70
+ 0xfffffff0270db0a4: add x0, x0, #0xc70
  0xfffffff0270db54c: adrp x0, 0xfffffff027007000
- 0xfffffff0270db550: add x0, x0, #0xc70
+ 0xfffffff0270db550: add x0, x0, #0xc70
  0xfffffff0270dca64: adrp x0, 0xfffffff027007000
- 0xfffffff0270dca68: add x0, x0, #0xc70
+ 0xfffffff0270dca68: add x0, x0, #0xc70
  0xfffffff0270dca80: adrp x0, 0xfffffff027007000
- 0xfffffff0270dca84: add x0, x0, #0xc70
+ 0xfffffff0270dca84: add x0, x0, #0xc70
  0xfffffff0270dca9c: adrp x0, 0xfffffff027007000
- 0xfffffff0270dcaa0: add x0, x0, #0xc70
+ 0xfffffff0270dcaa0: add x0, x0, #0xc70
  0xfffffff0270dcaf0: adrp x0, 0xfffffff027007000
- 0xfffffff0270dcaf4: add x0, x0, #0xc70
+ 0xfffffff0270dcaf4: add x0, x0, #0xc70
```
##### `0xfffffff0270c6c3c` → `0xfffffff0270c6c3c` (80 → 80 instrs — refs: 't8110dart_set_ps_wr_dis', '/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A', '%s: dart %s:%s:%d: Failed to set WR_DIS bit')
```diff
  0xfffffff0270c6cbc: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c6cc0: add x10, x10, #0x131
+ 0xfffffff0270c6cc0: add x10, x10, #0x131
  0xfffffff0270c6d0c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c6d10: add x10, x10, #0x131
+ 0xfffffff0270c6d10: add x10, x10, #0x131
  0xfffffff0270c6d38: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c6d3c: add x10, x10, #0x131
+ 0xfffffff0270c6d3c: add x10, x10, #0x131
  0xfffffff0270c6d60: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c6d64: add x10, x10, #0x131
+ 0xfffffff0270c6d64: add x10, x10, #0x131
```
##### `0xfffffff0270b81bc` → `0xfffffff0270b81bc` (67 → 67 instrs — refs: 'chosen/hibernation', '/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A', 'chosen/hibernation node not found in DT for key')
```diff
  0xfffffff0270b8204: adrp x0, 0xfffffff027007000
- 0xfffffff0270b8208: add x0, x0, #0xc70
+ 0xfffffff0270b8208: add x0, x0, #0xc70
  0xfffffff0270b8264: adrp x0, 0xfffffff027007000
- 0xfffffff0270b8268: add x0, x0, #0xc70
+ 0xfffffff0270b8268: add x0, x0, #0xc70
  0xfffffff0270b828c: adrp x0, 0xfffffff027007000
- 0xfffffff0270b8290: add x0, x0, #0xc70
+ 0xfffffff0270b8290: add x0, x0, #0xc70
```
##### `0xfffffff0270c54bc` → `0xfffffff0270c54bc` (1504 → 1504 instrs — refs: 'state->power_state', 'dart_id', 't8110dart.c')
```diff
  0xfffffff0270c6628: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c662c: add x10, x10, #0x131
+ 0xfffffff0270c662c: add x10, x10, #0x131
  0xfffffff0270c69a8: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c69ac: add x10, x10, #0x131
+ 0xfffffff0270c69ac: add x10, x10, #0x131
  0xfffffff0270c69d0: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c69d4: add x10, x10, #0x131
+ 0xfffffff0270c69d4: add x10, x10, #0x131
```
##### `0xfffffff0270c6f28` → `0xfffffff0270c6f28` (792 → 792 instrs — refs: 't8110dart_read_dart_reg', '%s: dart %p (%s:%u): Invalid DART instance %u', 'down')
```diff
  0xfffffff0270c784c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c7850: add x10, x10, #0x131
+ 0xfffffff0270c7850: add x10, x10, #0x131
  0xfffffff0270c7900: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c7904: add x10, x10, #0x131
+ 0xfffffff0270c7904: add x10, x10, #0x131
  0xfffffff0270c7928: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c792c: add x10, x10, #0x131
+ 0xfffffff0270c792c: add x10, x10, #0x131
```
##### `0xfffffff0270e4370` → `0xfffffff0270e43ac` (23 → 23 instrs)
```diff
  0xfffffff0270e4388: mov x1, #0x0
- 0xfffffff0270e438c: adr x30, 0xfffffff0270e4394
+ 0xfffffff0270e43c8: adr x30, 0xfffffff0270e43d0
  0xfffffff0270e43a0: mov x1, #0x0
- 0xfffffff0270e43a4: adr x30, 0xfffffff0270e43ac
+ 0xfffffff0270e43e0: adr x30, 0xfffffff0270e43e8
  0xfffffff0270e43bc: mov x1, #0x0
- 0xfffffff0270e43c0: adr x30, 0xfffffff0270e43c8
+ 0xfffffff0270e43fc: adr x30, 0xfffffff0270e4404
```
##### `0xfffffff0270b8e78` → `0xfffffff0270b8e78` (378 → 378 instrs — refs: '/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A', 'key is all-zero', 'key not found in DT')
```diff
  0xfffffff0270b8ed8: adrp x0, 0xfffffff027007000
- 0xfffffff0270b8edc: add x0, x0, #0xc70
+ 0xfffffff0270b8edc: add x0, x0, #0xc70
  0xfffffff0270b9448: adrp x0, 0xfffffff027007000
- 0xfffffff0270b944c: add x0, x0, #0xc70
+ 0xfffffff0270b944c: add x0, x0, #0xc70
```
##### `0xfffffff0270cff98` → `0xfffffff0270cff98` (41 → 41 instrs — refs: 'state', 'dart_assert_prop_size', '/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A')
```diff
  0xfffffff0270cffd4: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cffd8: add x10, x10, #0x131
+ 0xfffffff0270cffd8: add x10, x10, #0x131
  0xfffffff0270d0020: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d0024: add x10, x10, #0x131
+ 0xfffffff0270d0024: add x10, x10, #0x131
```
##### `0xfffffff0270b4b6c` → `0xfffffff0270b4b6c` (122 → 122 instrs — refs: 'SPTM-820.80.2|2026-12-02:01:28:33.817342|', 'SPTM-820.60.12|2026-11-14:16:07:45.331772|')
```diff
  0xfffffff0270b4d24: adrp x8, 0xfffffff027019000
- 0xfffffff0270b4d28: add x8, x8, #0x8de
+ 0xfffffff0270b4d28: add x8, x8, #0x8de
```
##### `0xfffffff0270b4f38` → `0xfffffff0270b4f38` (434 → 434 instrs — refs: 'TXM-ro', 'BootKC-ro', 'BootKC-le')
```diff
  0xfffffff0270b53e4: adrp x8, 0xfffffff027019000
- 0xfffffff0270b53e8: add x8, x8, #0x8de
+ 0xfffffff0270b53e8: add x8, x8, #0x8de
```
##### `0xfffffff0270c2114` → `0xfffffff0270c2114` (147 → 147 instrs — refs: 't8110dart_read_dart_reg', '%s: dart %p (%s:%u): Invalid DART instance %u', 'state')
```diff
  0xfffffff0270c2290: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c2294: add x10, x10, #0x131
+ 0xfffffff0270c2294: add x10, x10, #0x131
```
##### `0xfffffff0270c23c4` → `0xfffffff0270c23c4` (40 → 40 instrs — refs: 'state', 't8110dart_write_dart_reg', '/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A')
```diff
  0xfffffff0270c241c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c2420: add x10, x10, #0x131
+ 0xfffffff0270c2420: add x10, x10, #0x131
```
##### `0xfffffff0270c39a8` → `0xfffffff0270c39a8` (17 → 17 instrs — refs: 'state', 't8110dart_sid_is_valid', '/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A')
```diff
  0xfffffff0270c39cc: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c39d0: add x10, x10, #0x131
+ 0xfffffff0270c39d0: add x10, x10, #0x131
```
##### `0xfffffff0270c3a1c` → `0xfffffff0270c3a1c` (17 → 17 instrs — refs: 'state', 't8110dart_sid_is_valid_apf_remap', '/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A')
```diff
  0xfffffff0270c3a40: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c3a44: add x10, x10, #0x131
+ 0xfffffff0270c3a44: add x10, x10, #0x131
```
##### `0xfffffff0270c528c` → `0xfffffff0270c528c` (71 → 71 instrs — refs: 'state', 't8110dart_verify_bypass', '/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A')
```diff
  0xfffffff0270c5338: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c533c: add x10, x10, #0x131
+ 0xfffffff0270c533c: add x10, x10, #0x131
```
##### `0xfffffff0270c53a8` → `0xfffffff0270c53a8` (69 → 69 instrs — refs: 'state', 't8110dart_read_dapf_reg', '/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A')
```diff
  0xfffffff0270c541c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c5420: add x10, x10, #0x131
+ 0xfffffff0270c5420: add x10, x10, #0x131
```
##### `0xfffffff0270c6d7c` → `0xfffffff0270c6d7c` (53 → 53 instrs — refs: 'state', 't8110dart_write_dapf_reg', '/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A')
```diff
  0xfffffff0270c6de0: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c6de4: add x10, x10, #0x131
+ 0xfffffff0270c6de4: add x10, x10, #0x131
```
##### `0xfffffff0270c6e50` → `0xfffffff0270c6e50` (54 → 54 instrs — refs: 'state', 't8110dart_read_dart_reg', '/Library/Caches/com.apple.xbs/7AF433F9-0EF1-47C5-9013-307C1A')
```diff
  0xfffffff0270c6eb0: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c6eb4: add x10, x10, #0x131
+ 0xfffffff0270c6eb4: add x10, x10, #0x131
```
##### `0xfffffff0270c83e0` → `0xfffffff0270c83e0` (243 → 243 instrs — refs: 'level', 'tte->raw', 't8110dart.c')
```diff
  0xfffffff0270c86ec: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c86f0: add x10, x10, #0x131
+ 0xfffffff0270c86f0: add x10, x10, #0x131
```
##### `0xfffffff0270c87ac` → `0xfffffff0270c87ac` (241 → 241 instrs — refs: 't8110dart_invalidate_tlb_by_dva', 'state', 't8110dart_invalidate_tlb')
```diff
  0xfffffff0270c89d8: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c89dc: add x10, x10, #0x131
+ 0xfffffff0270c89dc: add x10, x10, #0x131
```
##### `0xfffffff0270ca5ec` → `0xfffffff0270ca5ec` (242 → 242 instrs — refs: 't8110dart_verify_sid_config', '%s: dart %p (%s:%u): DART instance %u: SID_CONFIG[%u] 0x%08x', 't8110dart_write_dart_reg')
```diff
  0xfffffff0270ca868: adrp x10, 0xfffffff02700b000
- 0xfffffff0270ca86c: add x10, x10, #0x131
+ 0xfffffff0270ca86c: add x10, x10, #0x131
```
##### `0xfffffff0270cb980` → `0xfffffff0270cb980` (165 → 165 instrs — refs: 't8110dart.c', 't8110dart_retype_in', '%s(%s:%d) - new_type(%s)\n')
```diff
  0xfffffff0270cbbe8: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cbbec: add x10, x10, #0x131
+ 0xfffffff0270cbbec: add x10, x10, #0x131
```
##### `0xfffffff0270d0168` → `0xfffffff0270d0168` (720 → 720 instrs — refs: 'apf-bypass', '%s-%d', 'vm-base')
```diff
  0xfffffff0270d0994: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d0998: add x10, x10, #0x131
+ 0xfffffff0270d0998: add x10, x10, #0x131
```
##### `0xfffffff0270e2f80` → `0xfffffff0270e2fbc` (369 → 369 instrs — refs: 'dispatch.c', 'dispatch_state_machine', '%s(%s:%d) - txm_stack(%#llx), phys_type(%u), domain(%s), tab')
```diff
  0xfffffff0270e3534: mov w17, #0xd7e1
- 0xfffffff0270e3538: adr x30, 0xfffffff0270e3540
+ 0xfffffff0270e3574: adr x30, 0xfffffff0270e357c
```
##### `0xfffffff0270e3544` → `0xfffffff0270e3580` (36 → 36 instrs — refs: 'handle_exception_action', '%s: xnu_exc_return_handler not registered', '%s: vector_type not valid')
```diff
  0xfffffff0270e35c4: mov x1, x9
- 0xfffffff0270e35c8: adr x30, 0xfffffff0270e35d0
+ 0xfffffff0270e3604: adr x30, 0xfffffff0270e360c
```
##### `0xfffffff0270e39e8` → `0xfffffff0270e3a24` (104 → 104 instrs — refs: 'dispatch.c', 'dispatch_cmd_call_from_xnu_handler', '%s(%s:%d) - caller_domain(%s), domain_id(%u), table(%s), end')
```diff
  0xfffffff0270e3b78: mov x1, x9
- 0xfffffff0270e3b7c: adr x30, 0xfffffff0270e3b84
+ 0xfffffff0270e3bb8: adr x30, 0xfffffff0270e3bc0
```
##### `0xfffffff0270e3b88` → `0xfffffff0270e3bc4` (15 → 15 instrs)
```diff
  0xfffffff0270e3bb4: mov x1, x8
- 0xfffffff0270e3bb8: adr x30, 0xfffffff0270e3bc0
+ 0xfffffff0270e3bf4: adr x30, 0xfffffff0270e3bfc
```
##### `0xfffffff0270e4080` → `0xfffffff0270e40bc` (176 → 176 instrs — refs: 'get_callee_state', '%s: [SPTM Dispatch] Invalid hop count in get_callee_state. h', 'dispatch_cmd_handler')
```diff
  0xfffffff0270e4330: mov x1, #0x0
- 0xfffffff0270e4334: adr x30, 0xfffffff0270e433c
+ 0xfffffff0270e4370: adr x30, 0xfffffff0270e4378
```
##### `0xfffffff0270e43cc` → `0xfffffff0270e4408` (82 → 82 instrs — refs: 'dispatch_cmd_exception_saved_from_sk', '%s: Unexpected current_hop %llu (vector_type=%s (%u), dispat', '%s: Invalid exception vector type: %s (%u) (current_hop=%llu')
```diff
  0xfffffff0270e4504: mov x1, x9
- 0xfffffff0270e4508: adr x30, 0xfffffff0270e4510
+ 0xfffffff0270e4544: adr x30, 0xfffffff0270e454c
```
##### `0xfffffff0270e46b4` → `0xfffffff0270e46f0` (10 → 10 instrs)
```diff
  0xfffffff0270e46cc: mov x1, #0x0
- 0xfffffff0270e46d0: adr x30, 0xfffffff0270e46d8
+ 0xfffffff0270e470c: adr x30, 0xfffffff0270e4714
```
##### `0xfffffff0270e46dc` → `0xfffffff0270e4718` (7 → 7 instrs)
```diff
  0xfffffff0270e46e8: mov x1, x8
- 0xfffffff0270e46ec: adr x30, 0xfffffff0270e46f4
+ 0xfffffff0270e4728: adr x30, 0xfffffff0270e4730
```
##### `0xfffffff0270e46f8` → `0xfffffff0270e4734` (9 → 9 instrs)
```diff
  0xfffffff0270e470c: mov x1, #0x1
- 0xfffffff0270e4710: adr x30, 0xfffffff0270e4718
+ 0xfffffff0270e474c: adr x30, 0xfffffff0270e4754
```
##### `0xfffffff0270e4760` → `0xfffffff0270e479c` (14 → 14 instrs)
```diff
  0xfffffff0270e4788: mov x1, x19
- 0xfffffff0270e478c: adr x30, 0xfffffff0270e4794
+ 0xfffffff0270e47c8: adr x30, 0xfffffff0270e47d0
```
</details>
