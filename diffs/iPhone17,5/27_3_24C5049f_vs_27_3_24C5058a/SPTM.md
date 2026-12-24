# SPTM High-Level Diff: 27.3 beta 2 (24C5049f) → 27.3 beta 3 (24C5058a)

| Property | Old | New |
| :--- | :--- | :--- |
| **Binary Name** | `sptm.t8140.release` | `sptm.t8140.release` |
| **UUID** | `77A3BEE7-2E72-3147-9D98-9C4C15E1179E` | `7C89F44C-2B56-3CCA-9CEC-F983CD8FD500` |
| **File Size** | `1,212,448` B | `1,212,448` B |
| **Semantic Strings** | `2562` | `2562` (+1 / -1) |

## Segment & Section Deltas

| Section | Old Size | New Size | Delta |
| :--- | ---: | ---: | ---: |
| `__TEXT.__cstring` | `0x15cdb` (89307) | `0x15cdb` (89307) | `0` |
| `__TEXT.__const` | `0xa74` (2676) | `0xa74` (2676) | `0` |
| `__TEXT.__binname` | `0x40` (64) | `0x40` (64) | `0` |
| `__TEXT.__chain_starts` | `0x14` (20) | `0x14` (20) | `0` |
| `__DATA_CONST.__const` | `0x7c00` (31744) | `0x7c00` (31744) | `0` |
| `__LATE_CONST.__late_const` | `0x70880` (460928) | `0x70880` (460928) | `0` |
| `__TEXT_EXEC.__text` | `0x611c4` (397764) | `0x611c4` (397764) | `0` |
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
+ SPTM-820.60.12|2026-11-17:18:21:40.096459|
- SPTM-820.60.12|2026-11-10:00:19:18.994396|
```

### __TEXT_EXEC.__text Function Diff

- **Functions**: `591` → `591` (`identical=559`, `changed=32`, `added=0`, `removed=0`)

#### Changed Functions

| Old VA | New VA | Instrs (Old → New) | Changed Ops | Referenced Strings |
| :--- | :--- | :---: | ---: | :--- |
| `0xfffffff0270e88b0` | `0xfffffff0270e88b0` | `1773 → 1773` | `14` | `/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95762F…`, `Could not find device tree in handoff region`, `!(io_range->flags & HIB_PHYS_RANGE_FLAG_PROHIBITED)`, `chosen/memory-map`, +54 more |
| `0xfffffff0270cea60` | `0xfffffff0270cea60` | `943 → 943` | `9` | `/chosen`, `debug-enabled`, `dart-clock-protection`, `dart-ps-wr-dis-entries`, +19 more |
| `0xfffffff0270cf91c` | `0xfffffff0270cf91c` | `3378 → 3378` | `9` | `dart-id`, `name`, `dart-sep`, `txm-secure-channel-base`, +167 more |
| `0xfffffff0270eb634` | `0xfffffff0270eb634` | `2283 → 2283` | `9` | `key-sptm-ctrr`, `key-xnu-ctrr`, `key-exclave-original`, `key-exclave`, +37 more |
| `0xfffffff0270dc6d4` | `0xfffffff0270dc6d4` | `3481 → 3481` | `6` | `/`, `/defaults`, `pmap-io-ranges`, `dynamic iboot`, +97 more |
| `0xfffffff0270c9740` | `0xfffffff0270c9740` | `97 → 97` | `4` | `t8110dart_set_ps_wr_dis`, `/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95762F…`, `%s: dart %s:%s:%d: Failed to set WR_DIS bit`, `dart_ps_wr_dis_map`, +6 more |
| `0xfffffff0270b8634` | `0xfffffff0270b8634` | `67 → 67` | `3` | `chosen/hibernation`, `/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95762F…`, `chosen/hibernation node not found in DT for key`, `key has unexpected size`, +2 more |
| `0xfffffff0270c7b08` | `0xfffffff0270c7b08` | `1742 → 1742` | `3` | `state->power_state`, `dart_id`, `t8110dart.c`, `sptm_t8110dart_powerup`, +65 more |
| `0xfffffff0270c9bbc` | `0xfffffff0270c9bbc` | `839 → 839` | `3` | `t8110dart_read_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `down`, `sptm_t8110dart_disable_clock_protection`, +38 more |
| `0xfffffff0270b92f0` | `0xfffffff0270b92f0` | `378 → 378` | `2` | `/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95762F…`, `key is all-zero`, `key not found in DT`, `/Library/Caches/com.apple.xbs/51977A79-CFFF-4F6B-8673-09F4C7F4D3…` |
| `0xfffffff0270d2de4` | `0xfffffff0270d2de4` | `41 → 41` | `2` | `state`, `dart_assert_prop_size`, `/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95762F…`, `%s: dart %s:%s:%d: %s == NULL`, +3 more |
| `0xfffffff0270b60d0` | `0xfffffff0270b60d0` | `84 → 84` | `1` | `SPTM-820.60.12\|2026-11-17:18:21:40.096459\|`, `SPTM-820.60.12\|2026-11-10:00:19:18.994396\|` |
| `0xfffffff0270c38c4` | `0xfffffff0270c38c4` | `59 → 59` | `1` | `state`, `t8110dart_write_dart_reg`, `/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95762F…`, `%s: dart %s:%s:%d: %s == NULL`, +4 more |
| `0xfffffff0270c436c` | `0xfffffff0270c436c` | `147 → 147` | `1` | `t8110dart_read_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `state`, `t8110dart_poll`, +6 more |
| `0xfffffff0270c5f78` | `0xfffffff0270c5f78` | `17 → 17` | `1` | `state`, `t8110dart_sid_is_valid`, `/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95762F…`, `%s: dart %s:%s:%d: %s == NULL`, +1 more |
| `0xfffffff0270c5fec` | `0xfffffff0270c5fec` | `17 → 17` | `1` | `state`, `t8110dart_sid_is_valid_apf_remap`, `/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95762F…`, `%s: dart %s:%s:%d: %s == NULL`, +1 more |
| `0xfffffff0270c78d8` | `0xfffffff0270c78d8` | `71 → 71` | `1` | `state`, `t8110dart_verify_bypass`, `/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95762F…`, `%s: dart %s:%s:%d: %s == NULL`, +4 more |
| `0xfffffff0270c79f4` | `0xfffffff0270c79f4` | `69 → 69` | `1` | `state`, `t8110dart_read_dapf_reg`, `/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95762F…`, `%s: dart %s:%s:%d: %s == NULL`, +5 more |
| `0xfffffff0270c9640` | `0xfffffff0270c9640` | `64 → 64` | `1` | `state`, `t8110dart_write_piogw_reg`, `%s: dart %p (%s:%u): Invalid PIOGW instance %u`, `state->piogws[instance].register_base`, +5 more |
| `0xfffffff0270c98c4` | `0xfffffff0270c98c4` | `64 → 64` | `1` | `state`, `t8110dart_write_gapf_reg`, `%s: dart %p (%s:%u): Invalid GAPF instance %u`, `state->gapfs[instance].register_base`, +5 more |
| `0xfffffff0270c99c4` | `0xfffffff0270c99c4` | `72 → 72` | `1` | `state`, `t8110dart_write_dapf_reg`, `/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95762F…`, `%s: dart %s:%s:%d: %s == NULL`, +5 more |
| `0xfffffff0270c9ae4` | `0xfffffff0270c9ae4` | `54 → 54` | `1` | `state`, `t8110dart_read_dart_reg`, `/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95762F…`, `%s: dart %s:%s:%d: %s == NULL`, +4 more |
| `0xfffffff0270cb148` | `0xfffffff0270cb148` | `243 → 243` | `1` | `level`, `tte->raw`, `t8110dart.c`, `t8110dart_walk_tables`, +7 more |
| `0xfffffff0270cb514` | `0xfffffff0270cb514` | `249 → 249` | `1` | `t8110dart_invalidate_tlb_by_dva`, `state`, `t8110dart_invalidate_tlb`, `/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95762F…`, +13 more |
| `0xfffffff0270cd394` | `0xfffffff0270cd394` | `265 → 265` | `1` | `t8110dart_verify_sid_config`, `%s: dart %p (%s:%u): DART instance %u: SID_CONFIG[%u] 0x%08x doe…`, `t8110dart_write_dart_reg`, `pio_write_verify_llc_err_inf_nrec`, +19 more |
| `0xfffffff0270ce7cc` | `0xfffffff0270ce7cc` | `165 → 165` | `1` | `t8110dart.c`, `t8110dart_retype_in`, `%s(%s:%d) - new_type(%s)\n`, `dart_id`, +10 more |
| `0xfffffff0270d2fb4` | `0xfffffff0270d2fb4` | `720 → 720` | `1` | `apf-bypass`, `%s-%d`, `vm-base`, `vm-size`, +33 more |
| `0xfffffff0270ea464` | `0xfffffff0270ea464` | `24 → 24` | `1` | `/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95762F…`, ` Assertion failed: `, `/Library/Caches/com.apple.xbs/51977A79-CFFF-4F6B-8673-09F4C7F4D3…` |
| `0xfffffff0270ea9d8` | `0xfffffff0270ea9d8` | `122 → 122` | `1` | `!sptm_add_overflow(count, offset, &total_count)`, `!sptm_add_overflow(page, count, &total_count)`, `!sptm_add_overflow(bitmap->last_page, 1, &total_count)`, `!sptm_add_overflow(next_free_in_bank, bitmap_count, &total_count…`, +6 more |
| `0xfffffff0270eb024` | `0xfffffff0270eb024` | `92 → 92` | `1` | `(hib_ctx->page_list != NULL) && (hib_ctx->next_free_page != 0)`, `/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95762F…`, `Invalid bitmap page attempted to be allocated`, `hib_ctx->restore_slide != 0`, +4 more |
| `0xfffffff0270eb194` | `0xfffffff0270eb194` | `146 → 146` | `1` | `/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95762F…`, ` Assertion failed: `, `IS_PTE_INVALID(table_base[index + i])`, `level < LEAF_TABLE_LEVEL`, +7 more |
| `0xfffffff0270edf1c` | `0xfffffff0270edf1c` | `63 → 63` | `1` | `/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95762F…`, `memory region HMAC mismatch!`, `/Library/Caches/com.apple.xbs/51977A79-CFFF-4F6B-8673-09F4C7F4D3…` |

<details>
<summary><i>View normalized instruction diffs (top 32 of 32)</i></summary>

##### `0xfffffff0270e88b0` → `0xfffffff0270e88b0` (1773 → 1773 instrs — refs: '/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95', 'Could not find device tree in handoff region', '!(io_range->flags & HIB_PHYS_RANGE_FLAG_PROHIBITED)')
```diff
  0xfffffff0270e8aa8: adrp x0, 0xfffffff027016000
- 0xfffffff0270e8aac: add x0, x0, #0xc09
+ 0xfffffff0270e8aac: add x0, x0, #0xc09
  0xfffffff0270ea1ac: adrp x0, 0xfffffff027016000
- 0xfffffff0270ea1b0: add x0, x0, #0xc09
+ 0xfffffff0270ea1b0: add x0, x0, #0xc09
  0xfffffff0270ea2cc: adrp x0, 0xfffffff027016000
- 0xfffffff0270ea2d0: add x0, x0, #0xc09
+ 0xfffffff0270ea2d0: add x0, x0, #0xc09
  0xfffffff0270ea2ec: adrp x0, 0xfffffff027016000
- 0xfffffff0270ea2f0: add x0, x0, #0xc09
+ 0xfffffff0270ea2f0: add x0, x0, #0xc09
  0xfffffff0270ea304: adrp x0, 0xfffffff027016000
- 0xfffffff0270ea308: add x0, x0, #0xc09
+ 0xfffffff0270ea308: add x0, x0, #0xc09
  0xfffffff0270ea320: adrp x0, 0xfffffff027016000
- 0xfffffff0270ea324: add x0, x0, #0xc09
+ 0xfffffff0270ea324: add x0, x0, #0xc09
  0xfffffff0270ea340: adrp x0, 0xfffffff027016000
- 0xfffffff0270ea344: add x0, x0, #0xc09
+ 0xfffffff0270ea344: add x0, x0, #0xc09
  0xfffffff0270ea358: adrp x0, 0xfffffff027016000
- 0xfffffff0270ea35c: add x0, x0, #0xc09
+ 0xfffffff0270ea35c: add x0, x0, #0xc09
  0xfffffff0270ea374: adrp x0, 0xfffffff027016000
- 0xfffffff0270ea378: add x0, x0, #0xc09
+ 0xfffffff0270ea378: add x0, x0, #0xc09
  0xfffffff0270ea38c: adrp x0, 0xfffffff027016000
- 0xfffffff0270ea390: add x0, x0, #0xc09
+ 0xfffffff0270ea390: add x0, x0, #0xc09
  0xfffffff0270ea3a8: adrp x0, 0xfffffff027016000
- 0xfffffff0270ea3ac: add x0, x0, #0xc09
+ 0xfffffff0270ea3ac: add x0, x0, #0xc09
  0xfffffff0270ea3c0: adrp x0, 0xfffffff027016000
- 0xfffffff0270ea3c4: add x0, x0, #0xc09
+ 0xfffffff0270ea3c4: add x0, x0, #0xc09
  0xfffffff0270ea3d8: adrp x0, 0xfffffff027016000
- 0xfffffff0270ea3dc: add x0, x0, #0xc09
+ 0xfffffff0270ea3dc: add x0, x0, #0xc09
  0xfffffff0270ea3f4: adrp x0, 0xfffffff027016000
- 0xfffffff0270ea3f8: add x0, x0, #0xc09
+ 0xfffffff0270ea3f8: add x0, x0, #0xc09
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
##### `0xfffffff0270eb634` → `0xfffffff0270eb634` (2283 → 2283 instrs — refs: 'key-sptm-ctrr', 'key-xnu-ctrr', 'key-exclave-original')
```diff
  0xfffffff0270ecd68: adrp x0, 0xfffffff027016000
- 0xfffffff0270ecd6c: add x0, x0, #0xc09
+ 0xfffffff0270ecd6c: add x0, x0, #0xc09
  0xfffffff0270ecda0: adrp x0, 0xfffffff027016000
- 0xfffffff0270ecda4: add x0, x0, #0xc09
+ 0xfffffff0270ecda4: add x0, x0, #0xc09
  0xfffffff0270ecde8: adrp x0, 0xfffffff027016000
- 0xfffffff0270ecdec: add x0, x0, #0xc09
+ 0xfffffff0270ecdec: add x0, x0, #0xc09
  0xfffffff0270ed75c: adrp x0, 0xfffffff027016000
- 0xfffffff0270ed760: add x0, x0, #0xc09
+ 0xfffffff0270ed760: add x0, x0, #0xc09
  0xfffffff0270ed794: adrp x0, 0xfffffff027016000
- 0xfffffff0270ed798: add x0, x0, #0xc09
+ 0xfffffff0270ed798: add x0, x0, #0xc09
  0xfffffff0270ed7cc: adrp x0, 0xfffffff027016000
- 0xfffffff0270ed7d0: add x0, x0, #0xc09
+ 0xfffffff0270ed7d0: add x0, x0, #0xc09
  0xfffffff0270ed804: adrp x0, 0xfffffff027016000
- 0xfffffff0270ed808: add x0, x0, #0xc09
+ 0xfffffff0270ed808: add x0, x0, #0xc09
  0xfffffff0270ed850: adrp x0, 0xfffffff027016000
- 0xfffffff0270ed854: add x0, x0, #0xc09
+ 0xfffffff0270ed854: add x0, x0, #0xc09
  0xfffffff0270ed8fc: adrp x0, 0xfffffff027016000
- 0xfffffff0270ed900: add x0, x0, #0xc09
+ 0xfffffff0270ed900: add x0, x0, #0xc09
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
##### `0xfffffff0270c9740` → `0xfffffff0270c9740` (97 → 97 instrs — refs: 't8110dart_set_ps_wr_dis', '/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95', '%s: dart %s:%s:%d: Failed to set WR_DIS bit')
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
##### `0xfffffff0270b8634` → `0xfffffff0270b8634` (67 → 67 instrs — refs: 'chosen/hibernation', '/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95', 'chosen/hibernation node not found in DT for key')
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
##### `0xfffffff0270b92f0` → `0xfffffff0270b92f0` (378 → 378 instrs — refs: '/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95', 'key is all-zero', 'key not found in DT')
```diff
  0xfffffff0270b9350: adrp x0, 0xfffffff027007000
- 0xfffffff0270b9354: add x0, x0, #0xc86
+ 0xfffffff0270b9354: add x0, x0, #0xc86
  0xfffffff0270b98c0: adrp x0, 0xfffffff027007000
- 0xfffffff0270b98c4: add x0, x0, #0xc86
+ 0xfffffff0270b98c4: add x0, x0, #0xc86
```
##### `0xfffffff0270d2de4` → `0xfffffff0270d2de4` (41 → 41 instrs — refs: 'state', 'dart_assert_prop_size', '/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95')
```diff
  0xfffffff0270d2e20: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d2e24: add x10, x10, #0x51e
+ 0xfffffff0270d2e24: add x10, x10, #0x51e
  0xfffffff0270d2e6c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d2e70: add x10, x10, #0x51e
+ 0xfffffff0270d2e70: add x10, x10, #0x51e
```
##### `0xfffffff0270b60d0` → `0xfffffff0270b60d0` (84 → 84 instrs — refs: 'SPTM-820.60.12|2026-11-17:18:21:40.096459|', 'SPTM-820.60.12|2026-11-10:00:19:18.994396|')
```diff
  0xfffffff0270b6210: adrp x8, 0xfffffff02701a000
- 0xfffffff0270b6214: add x8, x8, #0x259
+ 0xfffffff0270b6214: add x8, x8, #0x259
```
##### `0xfffffff0270c38c4` → `0xfffffff0270c38c4` (59 → 59 instrs — refs: 'state', 't8110dart_write_dart_reg', '/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95')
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
##### `0xfffffff0270c5f78` → `0xfffffff0270c5f78` (17 → 17 instrs — refs: 'state', 't8110dart_sid_is_valid', '/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95')
```diff
  0xfffffff0270c5f9c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c5fa0: add x10, x10, #0x51e
+ 0xfffffff0270c5fa0: add x10, x10, #0x51e
```
##### `0xfffffff0270c5fec` → `0xfffffff0270c5fec` (17 → 17 instrs — refs: 'state', 't8110dart_sid_is_valid_apf_remap', '/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95')
```diff
  0xfffffff0270c6010: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c6014: add x10, x10, #0x51e
+ 0xfffffff0270c6014: add x10, x10, #0x51e
```
##### `0xfffffff0270c78d8` → `0xfffffff0270c78d8` (71 → 71 instrs — refs: 'state', 't8110dart_verify_bypass', '/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95')
```diff
  0xfffffff0270c7984: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c7988: add x10, x10, #0x51e
+ 0xfffffff0270c7988: add x10, x10, #0x51e
```
##### `0xfffffff0270c79f4` → `0xfffffff0270c79f4` (69 → 69 instrs — refs: 'state', 't8110dart_read_dapf_reg', '/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95')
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
##### `0xfffffff0270c99c4` → `0xfffffff0270c99c4` (72 → 72 instrs — refs: 'state', 't8110dart_write_dapf_reg', '/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95')
```diff
  0xfffffff0270c9a44: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c9a48: add x10, x10, #0x51e
+ 0xfffffff0270c9a48: add x10, x10, #0x51e
```
##### `0xfffffff0270c9ae4` → `0xfffffff0270c9ae4` (54 → 54 instrs — refs: 'state', 't8110dart_read_dart_reg', '/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95')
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
##### `0xfffffff0270ea464` → `0xfffffff0270ea464` (24 → 24 instrs — refs: '/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95', ' Assertion failed: ', '/Library/Caches/com.apple.xbs/51977A79-CFFF-4F6B-8673-09F4C7')
```diff
  0xfffffff0270ea480: adrp x0, 0xfffffff027016000
- 0xfffffff0270ea484: add x0, x0, #0xc09
+ 0xfffffff0270ea484: add x0, x0, #0xc09
```
##### `0xfffffff0270ea9d8` → `0xfffffff0270ea9d8` (122 → 122 instrs — refs: '!sptm_add_overflow(count, offset, &total_count)', '!sptm_add_overflow(page, count, &total_count)', '!sptm_add_overflow(bitmap->last_page, 1, &total_count)')
```diff
  0xfffffff0270eab78: adrp x0, 0xfffffff027016000
- 0xfffffff0270eab7c: add x0, x0, #0xc09
+ 0xfffffff0270eab7c: add x0, x0, #0xc09
```
##### `0xfffffff0270eb024` → `0xfffffff0270eb024` (92 → 92 instrs — refs: '(hib_ctx->page_list != NULL) && (hib_ctx->next_free_page != ', '/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95', 'Invalid bitmap page attempted to be allocated')
```diff
  0xfffffff0270eb134: adrp x0, 0xfffffff027016000
- 0xfffffff0270eb138: add x0, x0, #0xc09
+ 0xfffffff0270eb138: add x0, x0, #0xc09
```
##### `0xfffffff0270eb194` → `0xfffffff0270eb194` (146 → 146 instrs — refs: '/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95', ' Assertion failed: ', 'IS_PTE_INVALID(table_base[index + i])')
```diff
  0xfffffff0270eb324: adrp x0, 0xfffffff027016000
- 0xfffffff0270eb328: add x0, x0, #0xc09
+ 0xfffffff0270eb328: add x0, x0, #0xc09
```
##### `0xfffffff0270edf1c` → `0xfffffff0270edf1c` (63 → 63 instrs — refs: '/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95', 'memory region HMAC mismatch!', '/Library/Caches/com.apple.xbs/51977A79-CFFF-4F6B-8673-09F4C7')
```diff
  0xfffffff0270edff8: adrp x0, 0xfffffff027016000
- 0xfffffff0270edffc: add x0, x0, #0xc09
+ 0xfffffff0270edffc: add x0, x0, #0xc09
```
</details>
