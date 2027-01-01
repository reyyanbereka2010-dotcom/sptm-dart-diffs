# SPTM High-Level Diff: 27.3 beta 2 (24C5049f) → 27.3 beta 3 (24C5058a)

| Property | Old | New |
| :--- | :--- | :--- |
| **Binary Name** | `sptm.t8160.release` | `sptm.t8160.release` |
| **UUID** | `886D7921-AA01-379D-A857-D5DD61527F47` | `9A53881F-1B7F-39D7-83B5-FEB1D3AF18C3` |
| **File Size** | `1,310,752` B | `1,310,752` B |
| **Semantic Strings** | `2502` | `2502` (+1 / -1) |

## Segment & Section Deltas

| Section | Old Size | New Size | Delta |
| :--- | ---: | ---: | ---: |
| `__TEXT.__cstring` | `0x152bd` (86717) | `0x152bd` (86717) | `0` |
| `__TEXT.__const` | `0xa4c` (2636) | `0xa4c` (2636) | `0` |
| `__TEXT.__binname` | `0x40` (64) | `0x40` (64) | `0` |
| `__TEXT.__chain_starts` | `0x14` (20) | `0x14` (20) | `0` |
| `__DATA_CONST.__const` | `0x7bf8` (31736) | `0x7bf8` (31736) | `0` |
| `__LATE_CONST.__late_const` | `0x8c890` (575632) | `0x8c890` (575632) | `0` |
| `__TEXT_EXEC.__text` | `0x5d7bc` (382908) | `0x5d7bc` (382908) | `0` |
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
+ SPTM-820.60.12|2026-11-17:18:21:40.096459|
- SPTM-820.60.12|2026-11-10:00:19:18.994396|
```

### __TEXT_EXEC.__text Function Diff

- **Functions**: `588` → `588` (`identical=563`, `changed=25`, `added=0`, `removed=0`)

#### Changed Functions

| Old VA | New VA | Instrs (Old → New) | Changed Ops | Referenced Strings |
| :--- | :--- | :---: | ---: | :--- |
| `0xfffffff0270e5bfc` | `0xfffffff0270e5bfc` | `3295 → 3295` | `14` | `/chosen`, `debug-enabled`, `arm-io/dart-tlbi-aperture`, `reg`, +148 more |
| `0xfffffff027100000` | `0xfffffff027100000` | `1747 → 1747` | `14` | `/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95762F…`, `Could not find device tree in handoff region`, `!(io_range->flags & HIB_PHYS_RANGE_FLAG_PROHIBITED)`, `chosen/memory-map`, +54 more |
| `0xfffffff027102cd4` | `0xfffffff027102cd4` | `2240 → 2240` | `9` | `key-sptm-ctrr`, `key-xnu-ctrr`, `key-exclave-original`, `key-exclave`, +37 more |
| `0xfffffff0270f3b6c` | `0xfffffff0270f3b6c` | `3402 → 3402` | `6` | `/`, `/defaults`, `pmap-io-ranges`, `dynamic iboot`, +97 more |
| `0xfffffff0270d473c` | `0xfffffff0270d473c` | `67 → 67` | `3` | `chosen/hibernation`, `/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95762F…`, `chosen/hibernation node not found in DT for key`, `key has unexpected size`, +2 more |
| `0xfffffff0270d5398` | `0xfffffff0270d5398` | `362 → 362` | `2` | `/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95762F…`, `key is all-zero`, `key not found in DT`, `/Library/Caches/com.apple.xbs/51977A79-CFFF-4F6B-8673-09F4C7F4D3…` |
| `0xfffffff0270ddf74` | `0xfffffff0270ddf74` | `199 → 199` | `2` | `gen3_tlbi_cmd_payload_insert_field`, `/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95762F…`, `%s: dart %s:%s:%d: error, value (0x%016llx_%016llx) exceeds fiel…`, `gen3_dart_tlbi_aperture_base`, +9 more |
| `0xfffffff0270e8f78` | `0xfffffff0270e8f78` | `41 → 41` | `2` | `state`, `dart_assert_prop_size`, `/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95762F…`, `%s: dart %s:%s:%d: %s == NULL`, +3 more |
| `0xfffffff0270d2060` | `0xfffffff0270d2060` | `93 → 93` | `1` | `SPTM-820.60.12\|2026-11-17:18:21:40.096459\|`, `SPTM-820.60.12\|2026-11-10:00:19:18.994396\|` |
| `0xfffffff0270ddb3c` | `0xfffffff0270ddb3c` | `61 → 61` | `1` | `state`, `gen3dart_write_dart_reg`, `/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95762F…`, `%s: dart %s:%s:%d: %s == NULL`, +4 more |
| `0xfffffff0270de838` | `0xfffffff0270de838` | `123 → 123` | `1` | `gen3dart_poll`, `%s: dart %p (%s:%u): DART instance %u: %s still busy after %zu p…`, `gen3dart_read_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, +5 more |
| `0xfffffff0270e04d4` | `0xfffffff0270e04d4` | `67 → 67` | `1` | `state`, `gen3dart_read_dart_reg`, `/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95762F…`, `%s: dart %s:%s:%d: %s == NULL`, +4 more |
| `0xfffffff0270e05e0` | `0xfffffff0270e05e0` | `69 → 69` | `1` | `state`, `gen3dart_verify_dapf_reg`, `/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95762F…`, `%s: dart %s:%s:%d: %s == NULL`, +5 more |
| `0xfffffff0270e172c` | `0xfffffff0270e172c` | `74 → 74` | `1` | `state`, `gen3dart_write_dapf_reg`, `/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95762F…`, `%s: dart %s:%s:%d: %s == NULL`, +5 more |
| `0xfffffff0270e1854` | `0xfffffff0270e1854` | `54 → 54` | `1` | `state`, `gen3dart_read_dart_reg`, `/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95762F…`, `%s: dart %s:%s:%d: %s == NULL`, +4 more |
| `0xfffffff0270e2758` | `0xfffffff0270e2758` | `229 → 229` | `1` | `level`, `tte->raw`, `gen3dart.c`, `gen3dart_walk_tables`, +7 more |
| `0xfffffff0270e2aec` | `0xfffffff0270e2aec` | `170 → 170` | `1` | `gen3dart_invalidate_tlb_by_dva`, `state`, `gen3dart_invalidate_tlb`, `/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95762F…`, +10 more |
| `0xfffffff0270e46b4` | `0xfffffff0270e46b4` | `252 → 252` | `1` | `gen3dart_verify_sid_config`, `%s: dart %p (%s:%u): DART instance %u: SID_CONFIG[%u] 0x%08x doe…`, `gen3dart_write_dart_reg`, `pio_write_synchronize_serror`, +19 more |
| `0xfffffff0270e5980` | `0xfffffff0270e5980` | `159 → 159` | `1` | `sid`, `dart_id`, `gen3dart.c`, `gen3dart_retype_in`, +12 more |
| `0xfffffff0270e9148` | `0xfffffff0270e9148` | `610 → 610` | `1` | `vm-base`, `%s-%d`, `vm-size`, `bypass`, +29 more |
| `0xfffffff027101b4c` | `0xfffffff027101b4c` | `24 → 24` | `1` | `/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95762F…`, ` Assertion failed: `, `/Library/Caches/com.apple.xbs/51977A79-CFFF-4F6B-8673-09F4C7F4D3…` |
| `0xfffffff0271020c0` | `0xfffffff0271020c0` | `118 → 118` | `1` | `!sptm_add_overflow(count, offset, &total_count)`, `!sptm_add_overflow(page, count, &total_count)`, `!sptm_add_overflow(bitmap->last_page, 1, &total_count)`, `!sptm_add_overflow(next_free_in_bank, bitmap_count, &total_count…`, +6 more |
| `0xfffffff0271026d8` | `0xfffffff0271026d8` | `92 → 92` | `1` | `(hib_ctx->page_list != NULL) && (hib_ctx->next_free_page != 0)`, `/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95762F…`, `Invalid bitmap page attempted to be allocated`, `hib_ctx->restore_slide != 0`, +4 more |
| `0xfffffff027102848` | `0xfffffff027102848` | `145 → 145` | `1` | `/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95762F…`, ` Assertion failed: `, `IS_PTE_INVALID(table_base[index + i])`, `level < LEAF_TABLE_LEVEL`, +7 more |
| `0xfffffff0271054e8` | `0xfffffff0271054e8` | `63 → 63` | `1` | `/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95762F…`, `memory region HMAC mismatch!`, `/Library/Caches/com.apple.xbs/51977A79-CFFF-4F6B-8673-09F4C7F4D3…` |

<details>
<summary><i>View normalized instruction diffs (top 25 of 25)</i></summary>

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
##### `0xfffffff027100000` → `0xfffffff027100000` (1747 → 1747 instrs — refs: '/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95', 'Could not find device tree in handoff region', '!(io_range->flags & HIB_PHYS_RANGE_FLAG_PROHIBITED)')
```diff
  0xfffffff0271001d8: adrp x0, 0xfffffff027015000
- 0xfffffff0271001dc: add x0, x0, #0xfd7
+ 0xfffffff0271001dc: add x0, x0, #0xfd7
  0xfffffff027101894: adrp x0, 0xfffffff027015000
- 0xfffffff027101898: add x0, x0, #0xfd7
+ 0xfffffff027101898: add x0, x0, #0xfd7
  0xfffffff0271019b4: adrp x0, 0xfffffff027015000
- 0xfffffff0271019b8: add x0, x0, #0xfd7
+ 0xfffffff0271019b8: add x0, x0, #0xfd7
  0xfffffff0271019d4: adrp x0, 0xfffffff027015000
- 0xfffffff0271019d8: add x0, x0, #0xfd7
+ 0xfffffff0271019d8: add x0, x0, #0xfd7
  0xfffffff0271019ec: adrp x0, 0xfffffff027015000
- 0xfffffff0271019f0: add x0, x0, #0xfd7
+ 0xfffffff0271019f0: add x0, x0, #0xfd7
  0xfffffff027101a08: adrp x0, 0xfffffff027015000
- 0xfffffff027101a0c: add x0, x0, #0xfd7
+ 0xfffffff027101a0c: add x0, x0, #0xfd7
  0xfffffff027101a28: adrp x0, 0xfffffff027015000
- 0xfffffff027101a2c: add x0, x0, #0xfd7
+ 0xfffffff027101a2c: add x0, x0, #0xfd7
  0xfffffff027101a40: adrp x0, 0xfffffff027015000
- 0xfffffff027101a44: add x0, x0, #0xfd7
+ 0xfffffff027101a44: add x0, x0, #0xfd7
  0xfffffff027101a5c: adrp x0, 0xfffffff027015000
- 0xfffffff027101a60: add x0, x0, #0xfd7
+ 0xfffffff027101a60: add x0, x0, #0xfd7
  0xfffffff027101a74: adrp x0, 0xfffffff027015000
- 0xfffffff027101a78: add x0, x0, #0xfd7
+ 0xfffffff027101a78: add x0, x0, #0xfd7
  0xfffffff027101a90: adrp x0, 0xfffffff027015000
- 0xfffffff027101a94: add x0, x0, #0xfd7
+ 0xfffffff027101a94: add x0, x0, #0xfd7
  0xfffffff027101aa8: adrp x0, 0xfffffff027015000
- 0xfffffff027101aac: add x0, x0, #0xfd7
+ 0xfffffff027101aac: add x0, x0, #0xfd7
  0xfffffff027101ac0: adrp x0, 0xfffffff027015000
- 0xfffffff027101ac4: add x0, x0, #0xfd7
+ 0xfffffff027101ac4: add x0, x0, #0xfd7
  0xfffffff027101adc: adrp x0, 0xfffffff027015000
- 0xfffffff027101ae0: add x0, x0, #0xfd7
+ 0xfffffff027101ae0: add x0, x0, #0xfd7
  ... (14 changed ops total, truncated)
```
##### `0xfffffff027102cd4` → `0xfffffff027102cd4` (2240 → 2240 instrs — refs: 'key-sptm-ctrr', 'key-xnu-ctrr', 'key-exclave-original')
```diff
  0xfffffff02710435c: adrp x0, 0xfffffff027015000
- 0xfffffff027104360: add x0, x0, #0xfd7
+ 0xfffffff027104360: add x0, x0, #0xfd7
  0xfffffff027104394: adrp x0, 0xfffffff027015000
- 0xfffffff027104398: add x0, x0, #0xfd7
+ 0xfffffff027104398: add x0, x0, #0xfd7
  0xfffffff0271043dc: adrp x0, 0xfffffff027015000
- 0xfffffff0271043e0: add x0, x0, #0xfd7
+ 0xfffffff0271043e0: add x0, x0, #0xfd7
  0xfffffff027104d50: adrp x0, 0xfffffff027015000
- 0xfffffff027104d54: add x0, x0, #0xfd7
+ 0xfffffff027104d54: add x0, x0, #0xfd7
  0xfffffff027104d88: adrp x0, 0xfffffff027015000
- 0xfffffff027104d8c: add x0, x0, #0xfd7
+ 0xfffffff027104d8c: add x0, x0, #0xfd7
  0xfffffff027104dc0: adrp x0, 0xfffffff027015000
- 0xfffffff027104dc4: add x0, x0, #0xfd7
+ 0xfffffff027104dc4: add x0, x0, #0xfd7
  0xfffffff027104df8: adrp x0, 0xfffffff027015000
- 0xfffffff027104dfc: add x0, x0, #0xfd7
+ 0xfffffff027104dfc: add x0, x0, #0xfd7
  0xfffffff027104e44: adrp x0, 0xfffffff027015000
- 0xfffffff027104e48: add x0, x0, #0xfd7
+ 0xfffffff027104e48: add x0, x0, #0xfd7
  0xfffffff027104ef0: adrp x0, 0xfffffff027015000
- 0xfffffff027104ef4: add x0, x0, #0xfd7
+ 0xfffffff027104ef4: add x0, x0, #0xfd7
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
##### `0xfffffff0270d473c` → `0xfffffff0270d473c` (67 → 67 instrs — refs: 'chosen/hibernation', '/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95', 'chosen/hibernation node not found in DT for key')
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
##### `0xfffffff0270d5398` → `0xfffffff0270d5398` (362 → 362 instrs — refs: '/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95', 'key is all-zero', 'key not found in DT')
```diff
  0xfffffff0270d53f8: adrp x0, 0xfffffff027007000
- 0xfffffff0270d53fc: add x0, x0, #0xde8
+ 0xfffffff0270d53fc: add x0, x0, #0xde8
  0xfffffff0270d5928: adrp x0, 0xfffffff027007000
- 0xfffffff0270d592c: add x0, x0, #0xde8
+ 0xfffffff0270d592c: add x0, x0, #0xde8
```
##### `0xfffffff0270ddf74` → `0xfffffff0270ddf74` (199 → 199 instrs — refs: 'gen3_tlbi_cmd_payload_insert_field', '/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95', '%s: dart %s:%s:%d: error, value (0x%016llx_%016llx) exceeds ')
```diff
  0xfffffff0270de174: adrp x10, 0xfffffff02700a000
- 0xfffffff0270de178: add x10, x10, #0xdfb
+ 0xfffffff0270de178: add x10, x10, #0xdfb
  0xfffffff0270de1a8: adrp x10, 0xfffffff02700a000
- 0xfffffff0270de1ac: add x10, x10, #0xdfb
+ 0xfffffff0270de1ac: add x10, x10, #0xdfb
```
##### `0xfffffff0270e8f78` → `0xfffffff0270e8f78` (41 → 41 instrs — refs: 'state', 'dart_assert_prop_size', '/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95')
```diff
  0xfffffff0270e8fb4: adrp x10, 0xfffffff02700a000
- 0xfffffff0270e8fb8: add x10, x10, #0xdfb
+ 0xfffffff0270e8fb8: add x10, x10, #0xdfb
  0xfffffff0270e9000: adrp x10, 0xfffffff02700a000
- 0xfffffff0270e9004: add x10, x10, #0xdfb
+ 0xfffffff0270e9004: add x10, x10, #0xdfb
```
##### `0xfffffff0270d2060` → `0xfffffff0270d2060` (93 → 93 instrs — refs: 'SPTM-820.60.12|2026-11-17:18:21:40.096459|', 'SPTM-820.60.12|2026-11-10:00:19:18.994396|')
```diff
  0xfffffff0270d21c4: adrp x8, 0xfffffff027019000
- 0xfffffff0270d21c8: add x8, x8, #0x83b
+ 0xfffffff0270d21c8: add x8, x8, #0x83b
```
##### `0xfffffff0270ddb3c` → `0xfffffff0270ddb3c` (61 → 61 instrs — refs: 'state', 'gen3dart_write_dart_reg', '/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95')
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
##### `0xfffffff0270e04d4` → `0xfffffff0270e04d4` (67 → 67 instrs — refs: 'state', 'gen3dart_read_dart_reg', '/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95')
```diff
  0xfffffff0270e056c: adrp x10, 0xfffffff02700a000
- 0xfffffff0270e0570: add x10, x10, #0xdfb
+ 0xfffffff0270e0570: add x10, x10, #0xdfb
```
##### `0xfffffff0270e05e0` → `0xfffffff0270e05e0` (69 → 69 instrs — refs: 'state', 'gen3dart_verify_dapf_reg', '/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95')
```diff
  0xfffffff0270e0654: adrp x10, 0xfffffff02700a000
- 0xfffffff0270e0658: add x10, x10, #0xdfb
+ 0xfffffff0270e0658: add x10, x10, #0xdfb
```
##### `0xfffffff0270e172c` → `0xfffffff0270e172c` (74 → 74 instrs — refs: 'state', 'gen3dart_write_dapf_reg', '/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95')
```diff
  0xfffffff0270e17bc: adrp x10, 0xfffffff02700a000
- 0xfffffff0270e17c0: add x10, x10, #0xdfb
+ 0xfffffff0270e17c0: add x10, x10, #0xdfb
```
##### `0xfffffff0270e1854` → `0xfffffff0270e1854` (54 → 54 instrs — refs: 'state', 'gen3dart_read_dart_reg', '/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95')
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
##### `0xfffffff027101b4c` → `0xfffffff027101b4c` (24 → 24 instrs — refs: '/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95', ' Assertion failed: ', '/Library/Caches/com.apple.xbs/51977A79-CFFF-4F6B-8673-09F4C7')
```diff
  0xfffffff027101b68: adrp x0, 0xfffffff027015000
- 0xfffffff027101b6c: add x0, x0, #0xfd7
+ 0xfffffff027101b6c: add x0, x0, #0xfd7
```
##### `0xfffffff0271020c0` → `0xfffffff0271020c0` (118 → 118 instrs — refs: '!sptm_add_overflow(count, offset, &total_count)', '!sptm_add_overflow(page, count, &total_count)', '!sptm_add_overflow(bitmap->last_page, 1, &total_count)')
```diff
  0xfffffff027102250: adrp x0, 0xfffffff027015000
- 0xfffffff027102254: add x0, x0, #0xfd7
+ 0xfffffff027102254: add x0, x0, #0xfd7
```
##### `0xfffffff0271026d8` → `0xfffffff0271026d8` (92 → 92 instrs — refs: '(hib_ctx->page_list != NULL) && (hib_ctx->next_free_page != ', '/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95', 'Invalid bitmap page attempted to be allocated')
```diff
  0xfffffff0271027e8: adrp x0, 0xfffffff027015000
- 0xfffffff0271027ec: add x0, x0, #0xfd7
+ 0xfffffff0271027ec: add x0, x0, #0xfd7
```
##### `0xfffffff027102848` → `0xfffffff027102848` (145 → 145 instrs — refs: '/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95', ' Assertion failed: ', 'IS_PTE_INVALID(table_base[index + i])')
```diff
  0xfffffff0271029d4: adrp x0, 0xfffffff027015000
- 0xfffffff0271029d8: add x0, x0, #0xfd7
+ 0xfffffff0271029d8: add x0, x0, #0xfd7
```
##### `0xfffffff0271054e8` → `0xfffffff0271054e8` (63 → 63 instrs — refs: '/Library/Caches/com.apple.xbs/9511986F-3A8B-4B72-B272-B6CC95', 'memory region HMAC mismatch!', '/Library/Caches/com.apple.xbs/51977A79-CFFF-4F6B-8673-09F4C7')
```diff
  0xfffffff0271055c4: adrp x0, 0xfffffff027015000
- 0xfffffff0271055c8: add x0, x0, #0xfd7
+ 0xfffffff0271055c8: add x0, x0, #0xfd7
```
</details>
