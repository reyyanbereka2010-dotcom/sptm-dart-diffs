# SPTM High-Level Diff: 27.3 beta 2 (24C5049f) → 27.3 beta 3 (24C5058a)

| Property | Old | New |
| :--- | :--- | :--- |
| **Binary Name** | `sptm.t8110.release` | `sptm.t8110.release` |
| **UUID** | `D4ADF406-7E5F-38B4-BFDD-6F0C83194996` | `A06122DD-6CC8-31DB-B79C-65D3A34645BB` |
| **File Size** | `1,212,448` B | `1,212,448` B |
| **Semantic Strings** | `2482` | `2482` (+1 / -1) |

## Segment & Section Deltas

| Section | Old Size | New Size | Delta |
| :--- | ---: | ---: | ---: |
| `__TEXT.__cstring` | `0x15360` (86880) | `0x15360` (86880) | `0` |
| `__TEXT.__const` | `0xa74` (2676) | `0xa74` (2676) | `0` |
| `__TEXT.__binname` | `0x40` (64) | `0x40` (64) | `0` |
| `__TEXT.__chain_starts` | `0x14` (20) | `0x14` (20) | `0` |
| `__DATA_CONST.__const` | `0x7b00` (31488) | `0x7b00` (31488) | `0` |
| `__LATE_CONST.__late_const` | `0x70840` (460864) | `0x70840` (460864) | `0` |
| `__TEXT_EXEC.__text` | `0x5cdac` (380332) | `0x5cdac` (380332) | `0` |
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
+ SPTM-820.60.12|2026-11-17:18:21:40.096459|
- SPTM-820.60.12|2026-11-10:00:19:18.994396|
```

### __TEXT_EXEC.__text Function Diff

- **Functions**: `636` → `636` (`identical=606`, `changed=30`, `added=0`, `removed=0`)

#### Changed Functions

| Old VA | New VA | Instrs (Old → New) | Changed Ops | Referenced Strings |
| :--- | :--- | :---: | ---: | :--- |
| `0xfffffff0270e4834` | `0xfffffff0270e4834` | `1773 → 1773` | `14` | `/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95762F…`, `Could not find device tree in handoff region`, `!(io_range->flags & HIB_PHYS_RANGE_FLAG_PROHIBITED)`, `chosen/memory-map`, +54 more |
| `0xfffffff0270e75b8` | `0xfffffff0270e75b8` | `2219 → 2219` | `10` | `key-sptm-ctrr`, `key-xnu-ctrr`, `key-exclave-original`, `key-exclave`, +37 more |
| `0xfffffff0270cbc14` | `0xfffffff0270cbc14` | `943 → 943` | `9` | `/chosen`, `debug-enabled`, `dart-clock-protection`, `dart-ps-wr-dis-entries`, +19 more |
| `0xfffffff0270ccad0` | `0xfffffff0270ccad0` | `3378 → 3378` | `9` | `dart-id`, `name`, `dart-sep`, `txm-secure-channel-base`, +167 more |
| `0xfffffff0270d96cc` | `0xfffffff0270d96cc` | `3344 → 3344` | `6` | `/`, `/defaults`, `pmap-io-ranges`, `dynamic iboot`, +93 more |
| `0xfffffff0270c6c3c` | `0xfffffff0270c6c3c` | `80 → 80` | `4` | `t8110dart_set_ps_wr_dis`, `/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95762F…`, `%s: dart %s:%s:%d: Failed to set WR_DIS bit`, `dart_ps_wr_dis_map`, +4 more |
| `0xfffffff0270b81bc` | `0xfffffff0270b81bc` | `67 → 67` | `3` | `chosen/hibernation`, `/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95762F…`, `chosen/hibernation node not found in DT for key`, `key has unexpected size`, +2 more |
| `0xfffffff0270c54bc` | `0xfffffff0270c54bc` | `1504 → 1504` | `3` | `state->power_state`, `dart_id`, `t8110dart.c`, `sptm_t8110dart_powerup`, +64 more |
| `0xfffffff0270c6f28` | `0xfffffff0270c6f28` | `792 → 792` | `3` | `t8110dart_read_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `down`, `sptm_t8110dart_disable_clock_protection`, +38 more |
| `0xfffffff0270b8e78` | `0xfffffff0270b8e78` | `378 → 378` | `2` | `/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95762F…`, `key is all-zero`, `key not found in DT`, `/Library/Caches/com.apple.xbs/51977A79-CFFF-4F6B-8673-09F4C7F4D3…` |
| `0xfffffff0270cff98` | `0xfffffff0270cff98` | `41 → 41` | `2` | `state`, `dart_assert_prop_size`, `/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95762F…`, `%s: dart %s:%s:%d: %s == NULL`, +3 more |
| `0xfffffff0270b4b6c` | `0xfffffff0270b4b6c` | `122 → 122` | `1` | `SPTM-820.60.12\|2026-11-17:18:21:40.096459\|`, `SPTM-820.60.12\|2026-11-10:00:19:18.994396\|` |
| `0xfffffff0270b4f38` | `0xfffffff0270b4f38` | `434 → 434` | `1` | `TXM-ro`, `BootKC-ro`, `BootKC-le`, `AuxKC-rw`, +7 more |
| `0xfffffff0270c2114` | `0xfffffff0270c2114` | `147 → 147` | `1` | `t8110dart_read_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `state`, `t8110dart_poll`, +6 more |
| `0xfffffff0270c23c4` | `0xfffffff0270c23c4` | `40 → 40` | `1` | `state`, `t8110dart_write_dart_reg`, `/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95762F…`, `%s: dart %s:%s:%d: %s == NULL`, +2 more |
| `0xfffffff0270c39a8` | `0xfffffff0270c39a8` | `17 → 17` | `1` | `state`, `t8110dart_sid_is_valid`, `/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95762F…`, `%s: dart %s:%s:%d: %s == NULL`, +1 more |
| `0xfffffff0270c3a1c` | `0xfffffff0270c3a1c` | `17 → 17` | `1` | `state`, `t8110dart_sid_is_valid_apf_remap`, `/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95762F…`, `%s: dart %s:%s:%d: %s == NULL`, +1 more |
| `0xfffffff0270c528c` | `0xfffffff0270c528c` | `71 → 71` | `1` | `state`, `t8110dart_verify_bypass`, `/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95762F…`, `%s: dart %s:%s:%d: %s == NULL`, +4 more |
| `0xfffffff0270c53a8` | `0xfffffff0270c53a8` | `69 → 69` | `1` | `state`, `t8110dart_read_dapf_reg`, `/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95762F…`, `%s: dart %s:%s:%d: %s == NULL`, +5 more |
| `0xfffffff0270c6d7c` | `0xfffffff0270c6d7c` | `53 → 53` | `1` | `state`, `t8110dart_write_dapf_reg`, `/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95762F…`, `%s: dart %s:%s:%d: %s == NULL`, +3 more |
| `0xfffffff0270c6e50` | `0xfffffff0270c6e50` | `54 → 54` | `1` | `state`, `t8110dart_read_dart_reg`, `/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95762F…`, `%s: dart %s:%s:%d: %s == NULL`, +4 more |
| `0xfffffff0270c83e0` | `0xfffffff0270c83e0` | `243 → 243` | `1` | `level`, `tte->raw`, `t8110dart.c`, `t8110dart_walk_tables`, +7 more |
| `0xfffffff0270c87ac` | `0xfffffff0270c87ac` | `241 → 241` | `1` | `t8110dart_invalidate_tlb_by_dva`, `state`, `t8110dart_invalidate_tlb`, `/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95762F…`, +13 more |
| `0xfffffff0270ca5ec` | `0xfffffff0270ca5ec` | `242 → 242` | `1` | `t8110dart_verify_sid_config`, `%s: dart %p (%s:%u): DART instance %u: SID_CONFIG[%u] 0x%08x doe…`, `t8110dart_write_dart_reg`, `t8110dart_read_dart_reg`, +17 more |
| `0xfffffff0270cb980` | `0xfffffff0270cb980` | `165 → 165` | `1` | `t8110dart.c`, `t8110dart_retype_in`, `%s(%s:%d) - new_type(%s)\n`, `dart_id`, +10 more |
| `0xfffffff0270d0168` | `0xfffffff0270d0168` | `720 → 720` | `1` | `apf-bypass`, `%s-%d`, `vm-base`, `vm-size`, +33 more |
| `0xfffffff0270e63e8` | `0xfffffff0270e63e8` | `24 → 24` | `1` | `/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95762F…`, ` Assertion failed: `, `/Library/Caches/com.apple.xbs/51977A79-CFFF-4F6B-8673-09F4C7F4D3…` |
| `0xfffffff0270e695c` | `0xfffffff0270e695c` | `122 → 122` | `1` | `!sptm_add_overflow(count, offset, &total_count)`, `!sptm_add_overflow(page, count, &total_count)`, `!sptm_add_overflow(bitmap->last_page, 1, &total_count)`, `!sptm_add_overflow(next_free_in_bank, bitmap_count, &total_count…`, +6 more |
| `0xfffffff0270e6fa8` | `0xfffffff0270e6fa8` | `92 → 92` | `1` | `(hib_ctx->page_list != NULL) && (hib_ctx->next_free_page != 0)`, `/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95762F…`, `Invalid bitmap page attempted to be allocated`, `hib_ctx->restore_slide != 0`, +4 more |
| `0xfffffff0270e7118` | `0xfffffff0270e7118` | `146 → 146` | `1` | `/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95762F…`, ` Assertion failed: `, `IS_PTE_INVALID(table_base[index + i])`, `level < LEAF_TABLE_LEVEL`, +7 more |

<details>
<summary><i>View normalized instruction diffs (top 30 of 30)</i></summary>

##### `0xfffffff0270e4834` → `0xfffffff0270e4834` (1773 → 1773 instrs — refs: '/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95', 'Could not find device tree in handoff region', '!(io_range->flags & HIB_PHYS_RANGE_FLAG_PROHIBITED)')
```diff
  0xfffffff0270e4a2c: adrp x0, 0xfffffff027016000
- 0xfffffff0270e4a30: add x0, x0, #0x2d8
+ 0xfffffff0270e4a30: add x0, x0, #0x2d8
  0xfffffff0270e6130: adrp x0, 0xfffffff027016000
- 0xfffffff0270e6134: add x0, x0, #0x2d8
+ 0xfffffff0270e6134: add x0, x0, #0x2d8
  0xfffffff0270e6250: adrp x0, 0xfffffff027016000
- 0xfffffff0270e6254: add x0, x0, #0x2d8
+ 0xfffffff0270e6254: add x0, x0, #0x2d8
  0xfffffff0270e6270: adrp x0, 0xfffffff027016000
- 0xfffffff0270e6274: add x0, x0, #0x2d8
+ 0xfffffff0270e6274: add x0, x0, #0x2d8
  0xfffffff0270e6288: adrp x0, 0xfffffff027016000
- 0xfffffff0270e628c: add x0, x0, #0x2d8
+ 0xfffffff0270e628c: add x0, x0, #0x2d8
  0xfffffff0270e62a4: adrp x0, 0xfffffff027016000
- 0xfffffff0270e62a8: add x0, x0, #0x2d8
+ 0xfffffff0270e62a8: add x0, x0, #0x2d8
  0xfffffff0270e62c4: adrp x0, 0xfffffff027016000
- 0xfffffff0270e62c8: add x0, x0, #0x2d8
+ 0xfffffff0270e62c8: add x0, x0, #0x2d8
  0xfffffff0270e62dc: adrp x0, 0xfffffff027016000
- 0xfffffff0270e62e0: add x0, x0, #0x2d8
+ 0xfffffff0270e62e0: add x0, x0, #0x2d8
  0xfffffff0270e62f8: adrp x0, 0xfffffff027016000
- 0xfffffff0270e62fc: add x0, x0, #0x2d8
+ 0xfffffff0270e62fc: add x0, x0, #0x2d8
  0xfffffff0270e6310: adrp x0, 0xfffffff027016000
- 0xfffffff0270e6314: add x0, x0, #0x2d8
+ 0xfffffff0270e6314: add x0, x0, #0x2d8
  0xfffffff0270e632c: adrp x0, 0xfffffff027016000
- 0xfffffff0270e6330: add x0, x0, #0x2d8
+ 0xfffffff0270e6330: add x0, x0, #0x2d8
  0xfffffff0270e6344: adrp x0, 0xfffffff027016000
- 0xfffffff0270e6348: add x0, x0, #0x2d8
+ 0xfffffff0270e6348: add x0, x0, #0x2d8
  0xfffffff0270e635c: adrp x0, 0xfffffff027016000
- 0xfffffff0270e6360: add x0, x0, #0x2d8
+ 0xfffffff0270e6360: add x0, x0, #0x2d8
  0xfffffff0270e6378: adrp x0, 0xfffffff027016000
- 0xfffffff0270e637c: add x0, x0, #0x2d8
+ 0xfffffff0270e637c: add x0, x0, #0x2d8
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270e75b8` → `0xfffffff0270e75b8` (2219 → 2219 instrs — refs: 'key-sptm-ctrr', 'key-xnu-ctrr', 'key-exclave-original')
```diff
  0xfffffff0270e8bd8: adrp x0, 0xfffffff027016000
- 0xfffffff0270e8bdc: add x0, x0, #0x2d8
+ 0xfffffff0270e8bdc: add x0, x0, #0x2d8
  0xfffffff0270e8c10: adrp x0, 0xfffffff027016000
- 0xfffffff0270e8c14: add x0, x0, #0x2d8
+ 0xfffffff0270e8c14: add x0, x0, #0x2d8
  0xfffffff0270e8c58: adrp x0, 0xfffffff027016000
- 0xfffffff0270e8c5c: add x0, x0, #0x2d8
+ 0xfffffff0270e8c5c: add x0, x0, #0x2d8
  0xfffffff0270e95c4: adrp x0, 0xfffffff027016000
- 0xfffffff0270e95c8: add x0, x0, #0x2d8
+ 0xfffffff0270e95c8: add x0, x0, #0x2d8
  0xfffffff0270e95fc: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9600: add x0, x0, #0x2d8
+ 0xfffffff0270e9600: add x0, x0, #0x2d8
  0xfffffff0270e9634: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9638: add x0, x0, #0x2d8
+ 0xfffffff0270e9638: add x0, x0, #0x2d8
  0xfffffff0270e966c: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9670: add x0, x0, #0x2d8
+ 0xfffffff0270e9670: add x0, x0, #0x2d8
  0xfffffff0270e96b8: adrp x0, 0xfffffff027016000
- 0xfffffff0270e96bc: add x0, x0, #0x2d8
+ 0xfffffff0270e96bc: add x0, x0, #0x2d8
  0xfffffff0270e9754: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9758: add x0, x0, #0x2d8
+ 0xfffffff0270e9758: add x0, x0, #0x2d8
  0xfffffff0270e9840: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9844: add x0, x0, #0x2d8
+ 0xfffffff0270e9844: add x0, x0, #0x2d8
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
##### `0xfffffff0270c6c3c` → `0xfffffff0270c6c3c` (80 → 80 instrs — refs: 't8110dart_set_ps_wr_dis', '/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95', '%s: dart %s:%s:%d: Failed to set WR_DIS bit')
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
##### `0xfffffff0270b81bc` → `0xfffffff0270b81bc` (67 → 67 instrs — refs: 'chosen/hibernation', '/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95', 'chosen/hibernation node not found in DT for key')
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
##### `0xfffffff0270b8e78` → `0xfffffff0270b8e78` (378 → 378 instrs — refs: '/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95', 'key is all-zero', 'key not found in DT')
```diff
  0xfffffff0270b8ed8: adrp x0, 0xfffffff027007000
- 0xfffffff0270b8edc: add x0, x0, #0xc70
+ 0xfffffff0270b8edc: add x0, x0, #0xc70
  0xfffffff0270b9448: adrp x0, 0xfffffff027007000
- 0xfffffff0270b944c: add x0, x0, #0xc70
+ 0xfffffff0270b944c: add x0, x0, #0xc70
```
##### `0xfffffff0270cff98` → `0xfffffff0270cff98` (41 → 41 instrs — refs: 'state', 'dart_assert_prop_size', '/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95')
```diff
  0xfffffff0270cffd4: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cffd8: add x10, x10, #0x131
+ 0xfffffff0270cffd8: add x10, x10, #0x131
  0xfffffff0270d0020: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d0024: add x10, x10, #0x131
+ 0xfffffff0270d0024: add x10, x10, #0x131
```
##### `0xfffffff0270b4b6c` → `0xfffffff0270b4b6c` (122 → 122 instrs — refs: 'SPTM-820.60.12|2026-11-17:18:21:40.096459|', 'SPTM-820.60.12|2026-11-10:00:19:18.994396|')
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
##### `0xfffffff0270c23c4` → `0xfffffff0270c23c4` (40 → 40 instrs — refs: 'state', 't8110dart_write_dart_reg', '/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95')
```diff
  0xfffffff0270c241c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c2420: add x10, x10, #0x131
+ 0xfffffff0270c2420: add x10, x10, #0x131
```
##### `0xfffffff0270c39a8` → `0xfffffff0270c39a8` (17 → 17 instrs — refs: 'state', 't8110dart_sid_is_valid', '/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95')
```diff
  0xfffffff0270c39cc: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c39d0: add x10, x10, #0x131
+ 0xfffffff0270c39d0: add x10, x10, #0x131
```
##### `0xfffffff0270c3a1c` → `0xfffffff0270c3a1c` (17 → 17 instrs — refs: 'state', 't8110dart_sid_is_valid_apf_remap', '/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95')
```diff
  0xfffffff0270c3a40: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c3a44: add x10, x10, #0x131
+ 0xfffffff0270c3a44: add x10, x10, #0x131
```
##### `0xfffffff0270c528c` → `0xfffffff0270c528c` (71 → 71 instrs — refs: 'state', 't8110dart_verify_bypass', '/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95')
```diff
  0xfffffff0270c5338: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c533c: add x10, x10, #0x131
+ 0xfffffff0270c533c: add x10, x10, #0x131
```
##### `0xfffffff0270c53a8` → `0xfffffff0270c53a8` (69 → 69 instrs — refs: 'state', 't8110dart_read_dapf_reg', '/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95')
```diff
  0xfffffff0270c541c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c5420: add x10, x10, #0x131
+ 0xfffffff0270c5420: add x10, x10, #0x131
```
##### `0xfffffff0270c6d7c` → `0xfffffff0270c6d7c` (53 → 53 instrs — refs: 'state', 't8110dart_write_dapf_reg', '/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95')
```diff
  0xfffffff0270c6de0: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c6de4: add x10, x10, #0x131
+ 0xfffffff0270c6de4: add x10, x10, #0x131
```
##### `0xfffffff0270c6e50` → `0xfffffff0270c6e50` (54 → 54 instrs — refs: 'state', 't8110dart_read_dart_reg', '/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95')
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
##### `0xfffffff0270e63e8` → `0xfffffff0270e63e8` (24 → 24 instrs — refs: '/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95', ' Assertion failed: ', '/Library/Caches/com.apple.xbs/51977A79-CFFF-4F6B-8673-09F4C7')
```diff
  0xfffffff0270e6404: adrp x0, 0xfffffff027016000
- 0xfffffff0270e6408: add x0, x0, #0x2d8
+ 0xfffffff0270e6408: add x0, x0, #0x2d8
```
##### `0xfffffff0270e695c` → `0xfffffff0270e695c` (122 → 122 instrs — refs: '!sptm_add_overflow(count, offset, &total_count)', '!sptm_add_overflow(page, count, &total_count)', '!sptm_add_overflow(bitmap->last_page, 1, &total_count)')
```diff
  0xfffffff0270e6afc: adrp x0, 0xfffffff027016000
- 0xfffffff0270e6b00: add x0, x0, #0x2d8
+ 0xfffffff0270e6b00: add x0, x0, #0x2d8
```
##### `0xfffffff0270e6fa8` → `0xfffffff0270e6fa8` (92 → 92 instrs — refs: '(hib_ctx->page_list != NULL) && (hib_ctx->next_free_page != ', '/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95', 'Invalid bitmap page attempted to be allocated')
```diff
  0xfffffff0270e70b8: adrp x0, 0xfffffff027016000
- 0xfffffff0270e70bc: add x0, x0, #0x2d8
+ 0xfffffff0270e70bc: add x0, x0, #0x2d8
```
##### `0xfffffff0270e7118` → `0xfffffff0270e7118` (146 → 146 instrs — refs: '/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95', ' Assertion failed: ', 'IS_PTE_INVALID(table_base[index + i])')
```diff
  0xfffffff0270e72a8: adrp x0, 0xfffffff027016000
- 0xfffffff0270e72ac: add x0, x0, #0x2d8
+ 0xfffffff0270e72ac: add x0, x0, #0x2d8
```
</details>
