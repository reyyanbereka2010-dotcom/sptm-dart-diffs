# SPTM High-Level Diff: 27.2 beta (24B5084k) → 27.2 beta 2 (24B5089g)

| Property | Old | New |
| :--- | :--- | :--- |
| **Binary Name** | `sptm.t8160.release` | `sptm.t8160.release` |
| **UUID** | `362A7498-1916-3777-9428-73A103B5CA2A` | `5F3413A4-BA97-30CD-9825-C095514D6DB5` |
| **File Size** | `1,261,600` B | `1,261,600` B |
| **Semantic Strings** | `2587` | `2588` (+2 / -1) |

## Segment & Section Deltas

| Section | Old Size | New Size | Delta |
| :--- | ---: | ---: | ---: |
| `__TEXT.__cstring` | `0x1604c` (90188) | `0x16072` (90226) | `+38` |
| `__TEXT.__const` | `0xaa4` (2724) | `0xaa4` (2724) | `0` |
| `__TEXT.__binname` | `0x40` (64) | `0x40` (64) | `0` |
| `__TEXT.__chain_starts` | `0x14` (20) | `0x14` (20) | `0` |
| `__DATA_CONST.__const` | `0x7bf8` (31736) | `0x7c00` (31744) | `+8` |
| `__LATE_CONST.__late_const` | `0x7c880` (510080) | `0x7c890` (510096) | `+16` |
| `__TEXT_EXEC.__text` | `0x60438` (394296) | `0x6040c` (394252) | `-44` |
| `__TEXT_EXEC.__exc` | `0x2000` (8192) | `0x2000` (8192) | `0` |
| `__LAST.__pinst` | `0xc` (12) | `0xc` (12) | `0` |
| `__DATA.__data` | `0xf` (15) | `0xf` (15) | `0` |
| `__DATA.__auth_ptr` | `0x18` (24) | `0x18` (24) | `0` |
| `__DATA.__bss` | `0x60a8` (24744) | `0x60a8` (24744) | `0` |
| `__DATA.__common` | `0x9208` (37384) | `0x9208` (37384) | `0` |
| `__BOOTDATA.__data` | `0x18000` (98304) | `0x18000` (98304) | `0` |

## Categorized String & Security-Boundary Deltas

#### Violations (+1 / -0)

```diff
+ VIOLATION_T8110_DART_UNGANG_GAPF_RACE
```

#### Other (+1 / -1)

```diff
+ SPTM-820.40.20|2026-09-13:19:38:35.360456|
- SPTM-820.40.18|2026-09-04:20:09:28.017559|
```

### __TEXT_EXEC.__text Function Diff

- **Functions**: `596` → `596` (`identical=482`, `changed=114`, `added=0`, `removed=0`)

#### Changed Functions

| Old VA | New VA | Instrs (Old → New) | Changed Ops | Referenced Strings |
| :--- | :--- | :---: | ---: | :--- |
| `0xfffffff0270fc73c` | `0xfffffff0270fc724` | `320 → 315` | `33` | `surt_index`, `sptm_validation.h`, `validate_surt_index`, `%s(%s:%d) - %s(%#llx)\n`, +23 more |
| `0xfffffff0270d68f8` | `0xfffffff0270d68f8` | `1059 → 1059` | `14` | `addr`, `t8110dart.c`, `t8110dart_addr_to_te_phy`, `%s(%s:%d) - %s(%#llx)\n`, +44 more |
| `0xfffffff0270d9918` | `0xfffffff0270d9918` | `1045 → 1045` | `14` | `/chosen`, `debug-enabled`, `dart-clock-protection`, `dart-ps-wr-dis-entries`, +31 more |
| `0xfffffff0270da96c` | `0xfffffff0270da96c` | `3351 → 3351` | `14` | `dart-id`, `name`, `dart-sep`, `txm-secure-channel-base`, +168 more |
| `0xfffffff0270ec394` | `0xfffffff0270ec394` | `261 → 255` | `14` | `sptm_types.c`, `shared_region_alloc`, `%s(%s:%d)`, `supported_geometries[stage]`, +19 more |
| `0xfffffff0270f31a8` | `0xfffffff0270f3190` | `2094 → 2094` | `14` | `/Library/Caches/com.apple.xbs/D00A7475-8825-468B-815B-6D2B663EB9…`, `Could not find device tree in handoff region`, `!(io_range->flags & HIB_PHYS_RANGE_FLAG_PROHIBITED)`, `chosen/memory-map`, +54 more |
| `0xfffffff0270d2eb0` | `0xfffffff0270d2eb0` | `1673 → 1673` | `12` | `state->power_state`, `dart_id`, `t8110dart.c`, `sptm_t8110dart_powerup`, +60 more |
| `0xfffffff0270d8648` | `0xfffffff0270d8648` | `700 → 700` | `11` | `target_level`, `level`, `tte->raw`, `t8110dart.c`, +28 more |
| `0xfffffff0270d4e78` | `0xfffffff0270d4e78` | `689 → 689` | `10` | `t8110dart_read_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `down`, `sptm_t8110dart_disable_clock_protection`, +31 more |
| `0xfffffff0270fa8b0` | `0xfffffff0270fa898` | `284 → 284` | `10` | `sptm_last_phys`, `sptm_first_phys`, `user_root_pt`, `sptm_validation.h`, +13 more |
| `0xfffffff0270f633c` | `0xfffffff0270f6324` | `1822 → 1822` | `9` | `key-sptm-ctrr`, `key-xnu-ctrr`, `key-exclave-original`, `key-exclave`, +36 more |
| `0xfffffff0270d49dc` | `0xfffffff0270d49dc` | `102 → 102` | `8` | `t8110dart_set_ps_wr_dis`, `/Library/Caches/com.apple.xbs/D00A7475-8825-468B-815B-6D2B663EB9…`, `%s: dart %s:%s:%d: Failed to set WR_DIS bit`, `dart_ps_wr_dis_map`, +6 more |
| `0xfffffff0270d593c` | `0xfffffff0270d593c` | `571 → 571` | `8` | `pte->raw`, `cur_dva`, `sid`, `dart_id`, +27 more |
| `0xfffffff0270d7984` | `0xfffffff0270d7984` | `560 → 560` | `6` | `target_level`, `level`, `ttes[level]->raw`, `t8110dart.c`, +23 more |
| `0xfffffff0270d9684` | `0xfffffff0270d9684` | `165 → 165` | `6` | `t8110dart.c`, `t8110dart_retype_in`, `%s(%s:%d) - new_type(%s)\n`, `dart_id`, +10 more |
| `0xfffffff0270e6d18` | `0xfffffff0270e6d18` | `3402 → 3402` | `6` | `/`, `/defaults`, `pmap-io-ranges`, `dynamic iboot`, +97 more |
| `0xfffffff0270f8920` | `0xfffffff0270f8908` | `784 → 784` | `6` | `sptm_last_phys`, `sptm_first_phys`, `paddr`, `sptm_validation.h`, +31 more |
| `0xfffffff0270fd834` | `0xfffffff0270fd808` | `178 → 178` | `6` | `SPTM_KERNEL_ROOT_TABLE`, `max_page_count`, `page_count`, `sptm_validation.h`, +12 more |
| `0xfffffff0270bde94` | `0xfffffff0270bde94` | `258 → 258` | `5` | `sptm_slide_region`, `%s: Number of supported PAPT ranges has been exhausted`, `bootstrap_stage_enforce_before`, `%s: Unexpected bootstrap stages reached. Expected: %p, Actual: %…`, +10 more |
| `0xfffffff0270d8244` | `0xfffffff0270d8244` | `257 → 257` | `5` | `t8110dart_verify_sid_config`, `%s: dart %p (%s:%u): DART instance %u: SID_CONFIG[%u] 0x%08x doe…`, `t8110dart_write_dart_reg`, `pio_write_synchronize_serror`, +19 more |
| `0xfffffff0270cefec` | `0xfffffff0270cefec` | `210 → 210` | `4` | `gen3_tlbi_cmd_payload_insert_field`, `/Library/Caches/com.apple.xbs/D00A7475-8825-468B-815B-6D2B663EB9…`, `%s: dart %s:%s:%d: error, value (0x%016llx_%016llx) exceeds fiel…`, `gen3_dart_tlbi_aperture_base`, +10 more |
| `0xfffffff0270d0e94` | `0xfffffff0270d0e94` | `302 → 302` | `4` | `state`, `t8110dart.c`, `t8110dart_enable_translation`, `%s(%s:%d) - %s(%#llx)\n`, +20 more |
| `0xfffffff0270d65c4` | `0xfffffff0270d65c4` | `205 → 205` | `4` | `t8110dart_invalidate_tlb_by_dva`, `state`, `t8110dart_invalidate_tlb`, `/Library/Caches/com.apple.xbs/D00A7475-8825-468B-815B-6D2B663EB9…`, +10 more |
| `0xfffffff0270dddc8` | `0xfffffff0270dddc8` | `41 → 41` | `4` | `state`, `dart_assert_prop_size`, `/Library/Caches/com.apple.xbs/D00A7475-8825-468B-815B-6D2B663EB9…`, `%s: dart %s:%s:%d: %s == NULL`, +3 more |
| `0xfffffff0270ddf98` | `0xfffffff0270ddf98` | `715 → 715` | `4` | `apf-bypass`, `%s-%d`, `vm-base`, `vm-size`, +33 more |
| `0xfffffff0270fa388` | `0xfffffff0270fa370` | `136 → 136` | `4` | `sptm_last_phys`, `sptm_first_phys`, `root_pt`, `sptm_validation.h`, +7 more |
| `0xfffffff0270fa5a8` | `0xfffffff0270fa590` | `157 → 157` | `4` | `SPTM_KERNEL_ROOT_TABLE`, `sptm_validation.h`, `validate_aligned_vaddr`, `%s(%s:%d) - root_pt_fte(%p), root_pt_fte->type(%s), aligned_vadd…`, +7 more |
| `0xfffffff0270fad20` | `0xfffffff0270fad08` | `105 → 105` | `4` | `shared_root_pt`, `sptm_validation.h`, `acquire_shared_root_pt`, `%s(%s:%d) - %s(%#llx)\n`, +6 more |
| `0xfffffff0270faec4` | `0xfffffff0270faeac` | `734 → 734` | `4` | `crt_mapcnt_inc`, `release_shared_root_pt`, `release_root_pt`, `cpu_root_table_tsd`, +40 more |
| `0xfffffff0270fcc3c` | `0xfffffff0270fcc10` | `106 → 106` | `4` | `surt_frame`, `sptm_validation.h`, `acquire_surt_frame`, `%s(%s:%d) - %s(%#llx)\n`, +6 more |
| `0xfffffff02710199c` | `0xfffffff027101970` | `105 → 105` | `4` | `stage2_root_pt`, `sptm_validation.h`, `acquire_stage2_root_pt`, `%s(%s:%d) - %s(%#llx)\n`, +6 more |
| `0xfffffff0270c3c74` | `0xfffffff0270c3c74` | `67 → 67` | `3` | `chosen/hibernation`, `/Library/Caches/com.apple.xbs/D00A7475-8825-468B-815B-6D2B663EB9…`, `chosen/hibernation node not found in DT for key`, `key has unexpected size`, +2 more |
| `0xfffffff0270cfb08` | `0xfffffff0270cfb08` | `195 → 195` | `3` | `t8110dart_write_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `pio_write_synchronize_serror`, `%s: Deferred SError detected: vaddr: %p, value: 0x%016llx_%016ll…`, +13 more |
| `0xfffffff0270d143c` | `0xfffffff0270d143c` | `272 → 272` | `3` | `t8110dart_write_dart_reg`, `pio_write_synchronize_serror`, `%s: Deferred SError detected: vaddr: %p, value: 0x%016llx_%016ll…`, `t8110dart_read_dart_reg`, +17 more |
| `0xfffffff0270d48d4` | `0xfffffff0270d48d4` | `66 → 66` | `3` | `state`, `t8110dart_write_piogw_reg`, `%s: dart %p (%s:%u): Invalid PIOGW instance %u`, `state->piogws[instance].register_base`, +5 more |
| `0xfffffff0270d4b74` | `0xfffffff0270d4b74` | `66 → 66` | `3` | `state`, `t8110dart_write_gapf_reg`, `%s: dart %p (%s:%u): Invalid GAPF instance %u`, `state->gapfs[instance].register_base`, +5 more |
| `0xfffffff0270d6228` | `0xfffffff0270d6228` | `231 → 231` | `3` | `level`, `tte->raw`, `t8110dart.c`, `t8110dart_walk_tables`, +7 more |
| `0xfffffff0270f129c` | `0xfffffff0270f1284` | `191 → 191` | `3` | `table_id`, `sptm_validation.h`, `validate_sptm_dispatch_table_id`, `%s(%s:%d) - %s(%#llx)\n`, +12 more |
| `0xfffffff0270f17b8` | `0xfffffff0270f17a0` | `361 → 361` | `3` | `dispatch.c`, `dispatch_state_machine`, `%s(%s:%d) - txm_stack(%#llx), phys_type(%u), domain(%s), table(%…`, `INVALID_DISPATCH_STATE`, +20 more |
| `0xfffffff0270f2c4c` | `0xfffffff0270f2c34` | `23 → 23` | `3` | — |
| `0xfffffff0270f95c0` | `0xfffffff0270f95a8` | `882 → 882` | `3` | `page_paddr`, `sptm.c`, `sptm_map_page`, `%s(%s:%d) - %s(%#llx)\n`, +36 more |
| `0xfffffff0270c48d0` | `0xfffffff0270c48d0` | `362 → 362` | `2` | `/Library/Caches/com.apple.xbs/D00A7475-8825-468B-815B-6D2B663EB9…`, `key is all-zero`, `key not found in DT`, `/Library/Caches/com.apple.xbs/3454016F-F0CD-411F-B531-A062C46CCE…` |
| `0xfffffff0270c7004` | `0xfffffff0270c7004` | `180 → 180` | `2` | `sptm_hib_finalize_image`, `%s: Finalizing the image but the SHA context is not set correctl…`, `sptm_last_phys`, `sptm_first_phys`, +15 more |
| `0xfffffff0270cea2c` | `0xfffffff0270cea2c` | `60 → 60` | `2` | `state`, `t8110dart_write_dart_reg`, `/Library/Caches/com.apple.xbs/D00A7475-8825-468B-815B-6D2B663EB9…`, `%s: dart %s:%s:%d: %s == NULL`, +4 more |
| `0xfffffff0270cf870` | `0xfffffff0270cf870` | `142 → 142` | `2` | `t8110dart_read_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `state`, `t8110dart_poll`, +6 more |
| `0xfffffff0270cfe14` | `0xfffffff0270cfe14` | `162 → 162` | `2` | `t8110dart_write_smmu_reg`, `%s: dart %p (%s:%u): Invalid SMMU instance %u`, `pio_write_synchronize_serror`, `%s: Deferred SError detected: vaddr: %p, value: 0x%016llx_%016ll…`, +10 more |
| `0xfffffff0270d1384` | `0xfffffff0270d1384` | `17 → 17` | `2` | `state`, `t8110dart_sid_is_valid`, `/Library/Caches/com.apple.xbs/D00A7475-8825-468B-815B-6D2B663EB9…`, `%s: dart %s:%s:%d: %s == NULL`, +1 more |
| `0xfffffff0270d13f8` | `0xfffffff0270d13f8` | `17 → 17` | `2` | `state`, `t8110dart_sid_is_valid_apf_remap`, `/Library/Caches/com.apple.xbs/D00A7475-8825-468B-815B-6D2B663EB9…`, `%s: dart %s:%s:%d: %s == NULL`, +1 more |
| `0xfffffff0270d187c` | `0xfffffff0270d187c` | `1216 → 1216` | `2` | `t8110dart_init_instance`, `%s: dart %p (%s:%u): DART instance %u uses dual-vc-llt-workaroun…`, `t8110dart_verify_dapf_preconfiguration`, `%s: dart %p (%s:%u): DART instance %u: APF not locked`, +54 more |
| `0xfffffff0270d2c84` | `0xfffffff0270d2c84` | `70 → 70` | `2` | `state`, `t8110dart_verify_bypass`, `/Library/Caches/com.apple.xbs/D00A7475-8825-468B-815B-6D2B663EB9…`, `%s: dart %s:%s:%d: %s == NULL`, +4 more |
| `0xfffffff0270d2d9c` | `0xfffffff0270d2d9c` | `69 → 69` | `2` | `state`, `t8110dart_read_dapf_reg`, `/Library/Caches/com.apple.xbs/D00A7475-8825-468B-815B-6D2B663EB9…`, `%s: dart %s:%s:%d: %s == NULL`, +5 more |
| `0xfffffff0270d4c7c` | `0xfffffff0270d4c7c` | `74 → 74` | `2` | `state`, `t8110dart_write_dapf_reg`, `/Library/Caches/com.apple.xbs/D00A7475-8825-468B-815B-6D2B663EB9…`, `%s: dart %s:%s:%d: %s == NULL`, +5 more |
| `0xfffffff0270d4da4` | `0xfffffff0270d4da4` | `53 → 53` | `2` | `state`, `t8110dart_read_dart_reg`, `/Library/Caches/com.apple.xbs/D00A7475-8825-468B-815B-6D2B663EB9…`, `%s: dart %s:%s:%d: %s == NULL`, +4 more |
| `0xfffffff0270df730` | `0xfffffff0270df730` | `229 → 229` | `2` | `width`, `paddr`, `sptm_io.c`, `sptm_iofilter_protected_write`, +15 more |
| `0xfffffff0270eaff4` | `0xfffffff0270eaff4` | `157 → 157` | `2` | `sptm_validation.h`, `validate_sk_flags`, `%s(%s:%d) - sk_flags(%u), new_type(%s)\n`, `tag_storage_page_tsd`, +7 more |
| `0xfffffff0270fcde4` | `0xfffffff0270fcdb8` | `168 → 168` | `2` | `surt_index`, `sptm_validation.h`, `validate_surt_index`, `%s(%s:%d) - %s(%#llx)\n`, +11 more |
| `0xfffffff0270fef78` | `0xfffffff0270fef4c` | `366 → 366` | `2` | `options`, `sanitize_integer(disjoint_ops_U.UNSAFE_VALUE)`, `sanitize_integer(paddr_U.UNSAFE_VALUE)`, `sptm.c`, +25 more |
| `0xfffffff027100404` | `0xfffffff0271003d8` | `106 → 106` | `2` | `cpu_root_table_tsd_const`, `%s: Type (%s) class of FTE (%p) does not match the type class of…`, `end_vaddr`, `size`, +5 more |
| `0xfffffff027102694` | `0xfffffff027102668` | `155 → 155` | `2` | `jop_key`, `discriminator`, `key`, `value`, +15 more |
| `0xfffffff0270b7360` | `0xfffffff0270b7360` | `306 → 306` | `1` | `sptm_last_phys`, `sptm_first_phys`, `paddr`, `sptm_validation.h`, +22 more |
| … | … | … | … | _54 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 114)</i></summary>

##### `0xfffffff0270fc73c` → `0xfffffff0270fc724` (320 → 315 instrs — refs: 'surt_index', 'sptm_validation.h', 'validate_surt_index')
```diff
  0xfffffff0270fc774: cmp w8, #0xf
- 0xfffffff0270fc778: b.hs 0xfffffff0270fc9c0
+ 0xfffffff0270fc760: b.hs 0xfffffff0270fc940
  0xfffffff0270fc7a8: ldapr x9, [x9]
- 0xfffffff0270fc7ac: tbz w9, #0x8, 0xfffffff0270fc9fc
+ 0xfffffff0270fc794: tbz w9, #0x8, 0xfffffff0270fc97c
  0xfffffff0270fc82c: cmp w9, #0x0
- 0xfffffff0270fc830: b.ne 0xfffffff0270fca14
+ 0xfffffff0270fc818: b.ne 0xfffffff0270fc994
  0xfffffff0270fc834: ldrb w9, [x24, #0x10]
- 0xfffffff0270fc838: tbnz w9, #0x0, 0xfffffff0270fca68
+ 0xfffffff0270fc820: tbnz w9, #0x0, 0xfffffff0270fc9e8
  0xfffffff0270fc864: cmp w9, #0x7
- 0xfffffff0270fc868: b.ne 0xfffffff0270fcaac
+ 0xfffffff0270fc850: b.ne 0xfffffff0270fca2c
  0xfffffff0270fc88c: and x8, x22, #0xff
- 0xfffffff0270fc890: cmp w9, #0x1
- 0xfffffff0270fc894: b.hi 0xfffffff0270fc96c
- 0xfffffff0270fc898: cmp w8, #0x1
- 0xfffffff0270fc89c: b.ne 0xfffffff0270fc8ac
- 0xfffffff0270fc8a0: adrp x9, 0xfffffff02709e000
- 0xfffffff0270fc8a4: ldrb w9, [x9, #0x228]
- 0xfffffff0270fc8a8: tbz w9, #0x0, 0xfffffff0270fc96c
+ 0xfffffff0270fc878: cmp w9, #0x2
+ 0xfffffff0270fc87c: b.hs 0xfffffff0270fca64
  0xfffffff0270fc968: retab
- 0xfffffff0270fc96c: mov w9, #0x3
- 0xfffffff0270fc970: str x9, [sp, #0x40]
- 0xfffffff0270fc974: adrp x9, 0xfffffff027019000
- 0xfffffff0270fc978: add x9, x9, #0xf79
- 0xfffffff0270fc97c: adrp x10, 0xfffffff027019000
- 0xfffffff0270fc980: add x10, x10, #0xf73
- 0xfffffff0270fc984: stp xzr, x9, [sp, #0x30]
- 0xfffffff0270fc988: stp x8, x10, [sp, #0x20]
- 0xfffffff0270fc98c: adrp x8, 0xfffffff027018000
- 0xfffffff0270fc990: add x8, x8, #0xe7d
- 0xfffffff0270fc994: mov w9, #0xc3
- 0xfffffff0270fc998: adrp x10, 0xfffffff027019000
- 0xfffffff0270fc99c: add x10, x10, #0xa6a
- 0xfffffff0270fc9a0: stp x9, x8, [sp, #0x10]
- 0xfffffff0270fc9a4: adrp x8, 0xfffffff027019000
- 0xfffffff0270fc9a8: add x8, x8, #0xf5a
- 0xfffffff0270fc9ac: adrp x2, 0xfffffff027018000
- 0xfffffff0270fc9b0: add x2, x2, #0x797
- 0xfffffff0270fc9b4: stp x8, x10, [sp]
- 0xfffffff0270fc9b8: mov w0, #0x2
- 0xfffffff0270fc9bc: bl 0xfffffff027104260
  ... (33 changed ops total, truncated)
```
##### `0xfffffff0270d68f8` → `0xfffffff0270d68f8` (1059 → 1059 instrs — refs: 'addr', 't8110dart.c', 't8110dart_addr_to_te_phy')
```diff
  0xfffffff0270d6fe8: add x8, x8, #0x8b0
- 0xfffffff0270d6fec: mov w9, #0x1ad3
+ 0xfffffff0270d6fec: mov w9, #0x1b03
  0xfffffff0270d7184: add x8, x8, #0x483
- 0xfffffff0270d7188: mov w9, #0xfaa
+ 0xfffffff0270d7188: mov w9, #0xfb1
  0xfffffff0270d71e4: add x8, x8, #0x483
- 0xfffffff0270d71e8: mov w9, #0xf8f
+ 0xfffffff0270d71e8: mov w9, #0xf96
  0xfffffff0270d7224: add x8, x8, #0x483
- 0xfffffff0270d7228: mov w9, #0xf94
+ 0xfffffff0270d7228: mov w9, #0xf9b
  0xfffffff0270d7264: add x8, x8, #0x483
- 0xfffffff0270d7268: mov w9, #0xf9d
+ 0xfffffff0270d7268: mov w9, #0xfa4
  0xfffffff0270d72a4: add x8, x8, #0x483
- 0xfffffff0270d72a8: mov w9, #0xfa6
+ 0xfffffff0270d72a8: mov w9, #0xfad
  0xfffffff0270d7318: add x8, x8, #0x483
- 0xfffffff0270d731c: mov w9, #0xff3
+ 0xfffffff0270d731c: mov w9, #0xffa
  0xfffffff0270d738c: add x8, x8, #0x483
- 0xfffffff0270d7390: mov w9, #0x101a
+ 0xfffffff0270d7390: mov w9, #0x1021
  0xfffffff0270d73ec: add x8, x8, #0x483
- 0xfffffff0270d73f0: mov w9, #0xfff
+ 0xfffffff0270d73f0: mov w9, #0x1006
  0xfffffff0270d7478: add x10, x10, #0x477
- 0xfffffff0270d747c: mov w11, #0x100f
+ 0xfffffff0270d747c: mov w11, #0x1016
  0xfffffff0270d7590: add x8, x8, #0x483
- 0xfffffff0270d7594: mov w9, #0xf2e
+ 0xfffffff0270d7594: mov w9, #0xf35
  0xfffffff0270d765c: add x8, x8, #0x48b
- 0xfffffff0270d7660: mov w9, #0xf36
+ 0xfffffff0270d7660: mov w9, #0xf3d
  0xfffffff0270d76cc: add x8, x8, #0x8b0
- 0xfffffff0270d76d0: mov w9, #0x1adf
+ 0xfffffff0270d76d0: mov w9, #0x1b0f
  0xfffffff0270d7724: add x8, x8, #0x483
- 0xfffffff0270d7728: mov w9, #0xf52
+ 0xfffffff0270d7728: mov w9, #0xf59
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270d9918` → `0xfffffff0270d9918` (1045 → 1045 instrs — refs: '/chosen', 'debug-enabled', 'dart-clock-protection')
```diff
  0xfffffff0270da68c: retab
- 0xfffffff0270da690: mov w8, #0xb12
+ 0xfffffff0270da690: mov w8, #0xb19
  0xfffffff0270da69c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270da6a0: add x10, x10, #0x3c3
+ 0xfffffff0270da6a0: add x10, x10, #0x3e9
  0xfffffff0270da6b8: stp x0, x20, [sp, #0x20]
- 0xfffffff0270da6bc: mov w8, #0xb17
+ 0xfffffff0270da6bc: mov w8, #0xb1e
  0xfffffff0270da6c0: b 0xfffffff0270da6f4
- 0xfffffff0270da6c4: mov w8, #0x6b5
+ 0xfffffff0270da6c4: mov w8, #0x6bc
  0xfffffff0270da6d0: adrp x10, 0xfffffff02700b000
- 0xfffffff0270da6d4: add x10, x10, #0x3c3
+ 0xfffffff0270da6d4: add x10, x10, #0x3e9
  0xfffffff0270da6ec: stp x0, x21, [sp, #0x20]
- 0xfffffff0270da6f0: mov w8, #0xb6f
+ 0xfffffff0270da6f0: mov w8, #0xb76
  0xfffffff0270da6fc: adrp x10, 0xfffffff02700b000
- 0xfffffff0270da700: add x10, x10, #0x3c3
+ 0xfffffff0270da700: add x10, x10, #0x3e9
  0xfffffff0270da714: bl 0xfffffff027104220
- 0xfffffff0270da718: mov w8, #0xb1e
+ 0xfffffff0270da718: mov w8, #0xb25
  0xfffffff0270da724: adrp x10, 0xfffffff02700b000
- 0xfffffff0270da728: add x10, x10, #0x3c3
+ 0xfffffff0270da728: add x10, x10, #0x3e9
  0xfffffff0270da73c: bl 0xfffffff027104220
- 0xfffffff0270da740: mov w8, #0xb31
+ 0xfffffff0270da740: mov w8, #0xb38
  0xfffffff0270da74c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270da750: add x10, x10, #0x3c3
+ 0xfffffff0270da750: add x10, x10, #0x3e9
  0xfffffff0270da764: bl 0xfffffff027104220
- 0xfffffff0270da768: mov w8, #0x2a7
+ 0xfffffff0270da768: mov w8, #0x2ae
  0xfffffff0270da774: adrp x10, 0xfffffff02700b000
- 0xfffffff0270da778: add x10, x10, #0x3c3
+ 0xfffffff0270da778: add x10, x10, #0x3e9
  0xfffffff0270da794: str x8, [sp, #0x20]
- 0xfffffff0270da798: mov w8, #0x2ae
+ 0xfffffff0270da798: mov w8, #0x2b5
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270da96c` → `0xfffffff0270da96c` (3351 → 3351 instrs — refs: 'dart-id', 'name', 'dart-sep')
```diff
  0xfffffff0270dcca0: add x8, x8, #0x8b0
- 0xfffffff0270dcca4: mov w9, #0x1adf
+ 0xfffffff0270dcca4: mov w9, #0x1b0f
  0xfffffff0270dccdc: str x8, [sp, #0x20]
- 0xfffffff0270dcce0: mov w8, #0x1a2a
+ 0xfffffff0270dcce0: mov w8, #0x1a5a
  0xfffffff0270dccec: adrp x10, 0xfffffff02700b000
- 0xfffffff0270dccf0: add x10, x10, #0x3c3
+ 0xfffffff0270dccf0: add x10, x10, #0x3e9
  0xfffffff0270dcf10: bl 0xfffffff027104220
- 0xfffffff0270dcf14: mov w8, #0x2a7
+ 0xfffffff0270dcf14: mov w8, #0x2ae
  0xfffffff0270dcf20: adrp x10, 0xfffffff02700b000
- 0xfffffff0270dcf24: add x10, x10, #0x3c3
+ 0xfffffff0270dcf24: add x10, x10, #0x3e9
  0xfffffff0270dcf40: str x8, [sp, #0x20]
- 0xfffffff0270dcf44: mov w8, #0x2ae
+ 0xfffffff0270dcf44: mov w8, #0x2b5
  0xfffffff0270dcf50: adrp x10, 0xfffffff02700b000
- 0xfffffff0270dcf54: add x10, x10, #0x3c3
+ 0xfffffff0270dcf54: add x10, x10, #0x3e9
  0xfffffff0270dcf98: str x8, [sp, #0x20]
- 0xfffffff0270dcf9c: mov w8, #0x637
+ 0xfffffff0270dcf9c: mov w8, #0x63e
  0xfffffff0270dd59c: str x8, [sp, #0x20]
- 0xfffffff0270dd5a0: mov w8, #0xa06
+ 0xfffffff0270dd5a0: mov w8, #0xa0d
  0xfffffff0270dd5ac: b 0xfffffff0270dccec
- 0xfffffff0270dd5b0: mov w8, #0xa0e
+ 0xfffffff0270dd5b0: mov w8, #0xa15
  0xfffffff0270dd5bc: adrp x10, 0xfffffff02700b000
- 0xfffffff0270dd5c0: add x10, x10, #0x3c3
+ 0xfffffff0270dd5c0: add x10, x10, #0x3e9
  0xfffffff0270dd5e4: str x8, [sp, #0x20]
- 0xfffffff0270dd5e8: mov w8, #0xa10
+ 0xfffffff0270dd5e8: mov w8, #0xa17
  0xfffffff0270dd5f4: adrp x10, 0xfffffff02700b000
- 0xfffffff0270dd5f8: add x10, x10, #0x3c3
+ 0xfffffff0270dd5f8: add x10, x10, #0x3e9
  0xfffffff0270dd614: stp x8, x21, [sp, #0x20]
- 0xfffffff0270dd618: mov w8, #0xa14
+ 0xfffffff0270dd618: mov w8, #0xa1b
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270ec394` → `0xfffffff0270ec394` (261 → 255 instrs — refs: 'sptm_types.c', 'shared_region_alloc', '%s(%s:%d)')
```diff
  0xfffffff0270ec3c8: cmp w11, #0x5
- 0xfffffff0270ec3cc: b.hi 0xfffffff0270ec598
+ 0xfffffff0270ec3cc: b.hi 0xfffffff0270ec580
  0xfffffff0270ec3d0: lsr x11, x10, x9
- 0xfffffff0270ec3d4: tbz w11, #0x0, 0xfffffff0270ec598
+ 0xfffffff0270ec3d4: tbz w11, #0x0, 0xfffffff0270ec580
  0xfffffff0270ec3d8: mov x19, x0
- 0xfffffff0270ec3dc: and w11, w20, #0xff
- 0xfffffff0270ec3e0: cmp w11, #0x1
- 0xfffffff0270ec3e4: b.ne 0xfffffff0270ec3f4
- 0xfffffff0270ec3e8: adrp x11, 0xfffffff02709e000
- 0xfffffff0270ec3ec: ldrb w11, [x11, #0x228]
- 0xfffffff0270ec3f0: tbz w11, #0x0, 0xfffffff0270ec598
  0xfffffff0270ec5b8: add x8, x8, #0xe7d
- 0xfffffff0270ec5bc: mov w9, #0xc3
+ 0xfffffff0270ec5a4: mov w9, #0xc2
  0xfffffff0270ec5f0: add x9, x9, #0x841
- 0xfffffff0270ec5f4: mov w10, #0x130
+ 0xfffffff0270ec5dc: mov w10, #0x12f
  0xfffffff0270ec638: add x10, x10, #0xfc2
- 0xfffffff0270ec63c: mov w11, #0xdc
+ 0xfffffff0270ec624: mov w11, #0xdb
  0xfffffff0270ec674: add x9, x9, #0xfa9
- 0xfffffff0270ec678: mov w10, #0x4b8
+ 0xfffffff0270ec660: mov w10, #0x4b7
  0xfffffff0270ec6c4: add x9, x9, #0xfa9
- 0xfffffff0270ec6c8: mov w10, #0x4be
+ 0xfffffff0270ec6b0: mov w10, #0x4bd
  0xfffffff0270ec6d8: add x9, x9, #0xfa9
- 0xfffffff0270ec6dc: mov w10, #0x4c3
+ 0xfffffff0270ec6c4: mov w10, #0x4c2
```
##### `0xfffffff0270f31a8` → `0xfffffff0270f3190` (2094 → 2094 instrs — refs: '/Library/Caches/com.apple.xbs/D00A7475-8825-468B-815B-6D2B66', 'Could not find device tree in handoff region', '!(io_range->flags & HIB_PHYS_RANGE_FLAG_PROHIBITED)')
```diff
  0xfffffff0270f3380: adrp x0, 0xfffffff027016000
- 0xfffffff0270f3384: add x0, x0, #0xda6
+ 0xfffffff0270f336c: add x0, x0, #0xdcc
  0xfffffff0270f4fa8: adrp x0, 0xfffffff027016000
- 0xfffffff0270f4fac: add x0, x0, #0xda6
+ 0xfffffff0270f4f94: add x0, x0, #0xdcc
  0xfffffff0270f50c8: adrp x0, 0xfffffff027016000
- 0xfffffff0270f50cc: add x0, x0, #0xda6
+ 0xfffffff0270f50b4: add x0, x0, #0xdcc
  0xfffffff0270f50e8: adrp x0, 0xfffffff027016000
- 0xfffffff0270f50ec: add x0, x0, #0xda6
+ 0xfffffff0270f50d4: add x0, x0, #0xdcc
  0xfffffff0270f5100: adrp x0, 0xfffffff027016000
- 0xfffffff0270f5104: add x0, x0, #0xda6
+ 0xfffffff0270f50ec: add x0, x0, #0xdcc
  0xfffffff0270f511c: adrp x0, 0xfffffff027016000
- 0xfffffff0270f5120: add x0, x0, #0xda6
+ 0xfffffff0270f5108: add x0, x0, #0xdcc
  0xfffffff0270f513c: adrp x0, 0xfffffff027016000
- 0xfffffff0270f5140: add x0, x0, #0xda6
+ 0xfffffff0270f5128: add x0, x0, #0xdcc
  0xfffffff0270f5154: adrp x0, 0xfffffff027016000
- 0xfffffff0270f5158: add x0, x0, #0xda6
+ 0xfffffff0270f5140: add x0, x0, #0xdcc
  0xfffffff0270f5170: adrp x0, 0xfffffff027016000
- 0xfffffff0270f5174: add x0, x0, #0xda6
+ 0xfffffff0270f515c: add x0, x0, #0xdcc
  0xfffffff0270f5188: adrp x0, 0xfffffff027016000
- 0xfffffff0270f518c: add x0, x0, #0xda6
+ 0xfffffff0270f5174: add x0, x0, #0xdcc
  0xfffffff0270f51a4: adrp x0, 0xfffffff027016000
- 0xfffffff0270f51a8: add x0, x0, #0xda6
+ 0xfffffff0270f5190: add x0, x0, #0xdcc
  0xfffffff0270f51bc: adrp x0, 0xfffffff027016000
- 0xfffffff0270f51c0: add x0, x0, #0xda6
+ 0xfffffff0270f51a8: add x0, x0, #0xdcc
  0xfffffff0270f51d4: adrp x0, 0xfffffff027016000
- 0xfffffff0270f51d8: add x0, x0, #0xda6
+ 0xfffffff0270f51c0: add x0, x0, #0xdcc
  0xfffffff0270f51f0: adrp x0, 0xfffffff027016000
- 0xfffffff0270f51f4: add x0, x0, #0xda6
+ 0xfffffff0270f51dc: add x0, x0, #0xdcc
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270d2eb0` → `0xfffffff0270d2eb0` (1673 → 1673 instrs — refs: 'state->power_state', 'dart_id', 't8110dart.c')
```diff
  0xfffffff0270d2f54: add x9, x9, #0x483
- 0xfffffff0270d2f58: mov w10, #0x17e4
+ 0xfffffff0270d2f58: mov w10, #0x1814
  0xfffffff0270d41e4: str x8, [sp, #0x20]
- 0xfffffff0270d41e8: mov w8, #0x224
+ 0xfffffff0270d41e8: mov w8, #0x22b
  0xfffffff0270d4258: str x8, [sp, #0x20]
- 0xfffffff0270d425c: mov w8, #0x1a2a
+ 0xfffffff0270d425c: mov w8, #0x1a5a
  0xfffffff0270d4268: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d426c: add x10, x10, #0x3c3
+ 0xfffffff0270d426c: add x10, x10, #0x3e9
  0xfffffff0270d46c8: str x8, [sp, #0x20]
- 0xfffffff0270d46cc: mov w8, #0x1453
+ 0xfffffff0270d46cc: mov w8, #0x1465
  0xfffffff0270d46d8: b 0xfffffff0270d4268
- 0xfffffff0270d46dc: mov w8, #0x1454
+ 0xfffffff0270d46dc: mov w8, #0x1466
  0xfffffff0270d46e8: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d46ec: add x10, x10, #0x3c3
+ 0xfffffff0270d46ec: add x10, x10, #0x3e9
  0xfffffff0270d4700: bl 0xfffffff027104220
- 0xfffffff0270d4704: mov w8, #0x1457
+ 0xfffffff0270d4704: mov w8, #0x1469
  0xfffffff0270d4710: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d4714: add x10, x10, #0x3c3
+ 0xfffffff0270d4714: add x10, x10, #0x3e9
  0xfffffff0270d47e0: add x9, x9, #0x28f
- 0xfffffff0270d47e4: mov w11, #0x1610
+ 0xfffffff0270d47e4: mov w11, #0x1640
  0xfffffff0270d484c: add x10, x10, #0x42d
- 0xfffffff0270d4850: mov w11, #0x1451
+ 0xfffffff0270d4850: mov w11, #0x1463
  0xfffffff0270d489c: add x8, x8, #0x41a
- 0xfffffff0270d48a0: mov w11, #0x17df
+ 0xfffffff0270d48a0: mov w11, #0x180f
```
##### `0xfffffff0270d8648` → `0xfffffff0270d8648` (700 → 700 instrs — refs: 'target_level', 'level', 'tte->raw')
```diff
  0xfffffff0270d8c14: add x8, x8, #0x2c2
- 0xfffffff0270d8c18: mov w9, #0xe2e
+ 0xfffffff0270d8c18: mov w9, #0xe35
  0xfffffff0270d8cec: add x8, x8, #0x483
- 0xfffffff0270d8cf0: mov w9, #0xdaa
+ 0xfffffff0270d8cf0: mov w9, #0xdb1
  0xfffffff0270d8db4: add x8, x8, #0x48b
- 0xfffffff0270d8db8: mov w9, #0xdb2
+ 0xfffffff0270d8db8: mov w9, #0xdb9
  0xfffffff0270d8dcc: add x8, x8, #0x8b0
- 0xfffffff0270d8dd0: mov w9, #0x1adf
+ 0xfffffff0270d8dd0: mov w9, #0x1b0f
  0xfffffff0270d8e80: add x10, x10, #0x483
- 0xfffffff0270d8e84: mov w11, #0xdcc
+ 0xfffffff0270d8e84: mov w11, #0xdd3
  0xfffffff0270d8ef8: add x10, x10, #0x48b
- 0xfffffff0270d8efc: mov w11, #0xdd0
+ 0xfffffff0270d8efc: mov w11, #0xdd7
  0xfffffff0270d8f4c: add x10, x10, #0x483
- 0xfffffff0270d8f50: mov w11, #0xdd4
+ 0xfffffff0270d8f50: mov w11, #0xddb
  0xfffffff0270d9014: add x8, x8, #0x2c2
- 0xfffffff0270d9018: mov w9, #0xdec
+ 0xfffffff0270d9018: mov w9, #0xdf3
  0xfffffff0270d9044: add x8, x8, #0x8b0
- 0xfffffff0270d9048: mov w9, #0x1ad3
+ 0xfffffff0270d9048: mov w9, #0x1b03
  0xfffffff0270d90c4: add x8, x8, #0x483
- 0xfffffff0270d90c8: mov w9, #0xe14
+ 0xfffffff0270d90c8: mov w9, #0xe1b
  0xfffffff0270d912c: add x8, x8, #0x28f
- 0xfffffff0270d9130: mov w9, #0xdb6
+ 0xfffffff0270d9130: mov w9, #0xdbd
```
##### `0xfffffff0270d4e78` → `0xfffffff0270d4e78` (689 → 689 instrs — refs: 't8110dart_read_dart_reg', '%s: dart %p (%s:%u): Invalid DART instance %u', 'down')
```diff
  0xfffffff0270d56ac: str x8, [sp, #0x20]
- 0xfffffff0270d56b0: mov w8, #0x1a2a
+ 0xfffffff0270d56b0: mov w8, #0x1a5a
  0xfffffff0270d5728: str x8, [sp, #0x20]
- 0xfffffff0270d572c: mov w8, #0x224
+ 0xfffffff0270d572c: mov w8, #0x22b
  0xfffffff0270d5744: str x8, [sp, #0x20]
- 0xfffffff0270d5748: mov w8, #0x146c
+ 0xfffffff0270d5748: mov w8, #0x147e
  0xfffffff0270d5754: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d5758: add x10, x10, #0x3c3
+ 0xfffffff0270d5758: add x10, x10, #0x3e9
  0xfffffff0270d576c: bl 0xfffffff027104220
- 0xfffffff0270d5770: mov w8, #0x146d
+ 0xfffffff0270d5770: mov w8, #0x147f
  0xfffffff0270d577c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d5780: add x10, x10, #0x3c3
+ 0xfffffff0270d5780: add x10, x10, #0x3e9
  0xfffffff0270d5794: bl 0xfffffff027104220
- 0xfffffff0270d5798: mov w8, #0x1470
+ 0xfffffff0270d5798: mov w8, #0x1482
  0xfffffff0270d57a4: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d57a8: add x10, x10, #0x3c3
+ 0xfffffff0270d57a8: add x10, x10, #0x3e9
  0xfffffff0270d58b4: add x10, x10, #0x42d
- 0xfffffff0270d58b8: mov w11, #0x146a
+ 0xfffffff0270d58b8: mov w11, #0x147c
  0xfffffff0270d5904: add x8, x8, #0x41a
- 0xfffffff0270d5908: mov w11, #0x1802
+ 0xfffffff0270d5908: mov w11, #0x1832
```
##### `0xfffffff0270fa8b0` → `0xfffffff0270fa898` (284 → 284 instrs — refs: 'sptm_last_phys', 'sptm_first_phys', 'user_root_pt')
```diff
  0xfffffff0270faa94: add x8, x8, #0x298
- 0xfffffff0270faa98: mov w9, #0x2e4
+ 0xfffffff0270faa80: mov w9, #0x2e3
  0xfffffff0270faadc: stp x8, x9, [sp, #0x20]
- 0xfffffff0270faae0: mov w8, #0x2eb
+ 0xfffffff0270faac8: mov w8, #0x2ea
  0xfffffff0270fab14: add x8, x8, #0x298
- 0xfffffff0270fab18: mov w9, #0x2fb
+ 0xfffffff0270fab00: mov w9, #0x2fa
  0xfffffff0270fab28: add x8, x8, #0x298
- 0xfffffff0270fab2c: mov w9, #0x2f3
+ 0xfffffff0270fab14: mov w9, #0x2f2
  0xfffffff0270fab3c: add x8, x8, #0x298
- 0xfffffff0270fab40: mov w9, #0x302
+ 0xfffffff0270fab28: mov w9, #0x301
  0xfffffff0270fab68: bl 0xfffffff027104260
- 0xfffffff0270fab6c: ldr x8, [x8, #0x208]
+ 0xfffffff0270fab54: ldr x8, [x8, #0x218]
  0xfffffff0270faba0: stp x8, x9, [sp, #0x20]
- 0xfffffff0270faba4: mov w8, #0x311
+ 0xfffffff0270fab8c: mov w8, #0x310
  0xfffffff0270fabe0: add x8, x8, #0x298
- 0xfffffff0270fabe4: mov w9, #0x316
+ 0xfffffff0270fabcc: mov w9, #0x315
  0xfffffff0270fac78: add x8, x8, #0x363
- 0xfffffff0270fac7c: mov w9, #0x326
+ 0xfffffff0270fac64: mov w9, #0x325
  0xfffffff0270facc0: stp x0, x8, [sp, #0x18]
- 0xfffffff0270facc4: mov w8, #0x31f
+ 0xfffffff0270facac: mov w8, #0x31e
```
##### `0xfffffff0270f633c` → `0xfffffff0270f6324` (1822 → 1822 instrs — refs: 'key-sptm-ctrr', 'key-xnu-ctrr', 'key-exclave-original')
```diff
  0xfffffff0270f73ac: adrp x0, 0xfffffff027016000
- 0xfffffff0270f73b0: add x0, x0, #0xda6
+ 0xfffffff0270f7398: add x0, x0, #0xdcc
  0xfffffff0270f73e0: adrp x0, 0xfffffff027016000
- 0xfffffff0270f73e4: add x0, x0, #0xda6
+ 0xfffffff0270f73cc: add x0, x0, #0xdcc
  0xfffffff0270f7424: adrp x0, 0xfffffff027016000
- 0xfffffff0270f7428: add x0, x0, #0xda6
+ 0xfffffff0270f7410: add x0, x0, #0xdcc
  0xfffffff0270f7d4c: adrp x0, 0xfffffff027016000
- 0xfffffff0270f7d50: add x0, x0, #0xda6
+ 0xfffffff0270f7d38: add x0, x0, #0xdcc
  0xfffffff0270f7d80: adrp x0, 0xfffffff027016000
- 0xfffffff0270f7d84: add x0, x0, #0xda6
+ 0xfffffff0270f7d6c: add x0, x0, #0xdcc
  0xfffffff0270f7db4: adrp x0, 0xfffffff027016000
- 0xfffffff0270f7db8: add x0, x0, #0xda6
+ 0xfffffff0270f7da0: add x0, x0, #0xdcc
  0xfffffff0270f7de8: adrp x0, 0xfffffff027016000
- 0xfffffff0270f7dec: add x0, x0, #0xda6
+ 0xfffffff0270f7dd4: add x0, x0, #0xdcc
  0xfffffff0270f7e34: adrp x0, 0xfffffff027016000
- 0xfffffff0270f7e38: add x0, x0, #0xda6
+ 0xfffffff0270f7e20: add x0, x0, #0xdcc
  0xfffffff0270f7ee0: adrp x0, 0xfffffff027016000
- 0xfffffff0270f7ee4: add x0, x0, #0xda6
+ 0xfffffff0270f7ecc: add x0, x0, #0xdcc
```
##### `0xfffffff0270d49dc` → `0xfffffff0270d49dc` (102 → 102 instrs — refs: 't8110dart_set_ps_wr_dis', '/Library/Caches/com.apple.xbs/D00A7475-8825-468B-815B-6D2B66', '%s: dart %s:%s:%d: Failed to set WR_DIS bit')
```diff
  0xfffffff0270d4a90: cbnz w8, 0xfffffff0270d4ac0
- 0xfffffff0270d4a94: mov w8, #0x1444
+ 0xfffffff0270d4a94: mov w8, #0x1456
  0xfffffff0270d4aa0: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d4aa4: add x10, x10, #0x3c3
+ 0xfffffff0270d4aa4: add x10, x10, #0x3e9
  0xfffffff0270d4ad0: add x11, x8, #0x43f
- 0xfffffff0270d4ad4: mov w8, #0x1430
+ 0xfffffff0270d4ad4: mov w8, #0x1442
  0xfffffff0270d4ae0: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d4ae4: add x10, x10, #0x3c3
+ 0xfffffff0270d4ae4: add x10, x10, #0x3e9
  0xfffffff0270d4afc: bl 0xfffffff027104220
- 0xfffffff0270d4b00: mov w8, #0x1431
+ 0xfffffff0270d4b00: mov w8, #0x1443
  0xfffffff0270d4b0c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d4b10: add x10, x10, #0x3c3
+ 0xfffffff0270d4b10: add x10, x10, #0x3e9
  0xfffffff0270d4b48: bl 0xfffffff027104220
- 0xfffffff0270d4b4c: mov w8, #0x1446
+ 0xfffffff0270d4b4c: mov w8, #0x1458
  0xfffffff0270d4b58: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d4b5c: add x10, x10, #0x3c3
+ 0xfffffff0270d4b5c: add x10, x10, #0x3e9
```
##### `0xfffffff0270d593c` → `0xfffffff0270d593c` (571 → 571 instrs — refs: 'pte->raw', 'cur_dva', 'sid')
```diff
  0xfffffff0270d5c4c: add x8, x8, #0x483
- 0xfffffff0270d5c50: mov w10, #0x10a0
+ 0xfffffff0270d5c50: mov w10, #0x10a7
  0xfffffff0270d5df0: add x9, x9, #0x483
- 0xfffffff0270d5df4: mov w10, #0x10ab
+ 0xfffffff0270d5df4: mov w10, #0x10b2
  0xfffffff0270d5e7c: add x10, x10, #0x477
- 0xfffffff0270d5e80: mov w11, #0x10b7
+ 0xfffffff0270d5e80: mov w11, #0x10be
  0xfffffff0270d5ef8: add x8, x8, #0x483
- 0xfffffff0270d5efc: mov w9, #0x1061
+ 0xfffffff0270d5efc: mov w9, #0x1068
  0xfffffff0270d5fc0: add x8, x8, #0x48b
- 0xfffffff0270d5fc4: mov w9, #0x1069
+ 0xfffffff0270d5fc4: mov w9, #0x1070
  0xfffffff0270d60bc: add x8, x8, #0x483
- 0xfffffff0270d60c0: mov w9, #0x1083
+ 0xfffffff0270d60c0: mov w9, #0x108a
  0xfffffff0270d6100: add x8, x8, #0x8b0
- 0xfffffff0270d6104: mov w9, #0x1adf
+ 0xfffffff0270d6104: mov w9, #0x1b0f
  0xfffffff0270d6208: add x8, x8, #0x28f
- 0xfffffff0270d620c: mov w9, #0x1073
+ 0xfffffff0270d620c: mov w9, #0x107a
```
##### `0xfffffff0270d7984` → `0xfffffff0270d7984` (560 → 560 instrs — refs: 'target_level', 'level', 'ttes[level]->raw')
```diff
  0xfffffff0270d7ec8: add x10, x10, #0x477
- 0xfffffff0270d7ecc: mov w11, #0xe9a
+ 0xfffffff0270d7ecc: mov w11, #0xea1
  0xfffffff0270d7f50: add x8, x8, #0x483
- 0xfffffff0270d7f54: mov w9, #0xe6f
+ 0xfffffff0270d7f54: mov w9, #0xe76
  0xfffffff0270d8018: add x8, x8, #0x48b
- 0xfffffff0270d801c: mov w9, #0xe77
+ 0xfffffff0270d801c: mov w9, #0xe7e
  0xfffffff0270d80f4: add x11, x11, #0x483
- 0xfffffff0270d80f8: mov w12, #0xeb9
+ 0xfffffff0270d80f8: mov w12, #0xec0
  0xfffffff0270d81b4: add x8, x8, #0x8b0
- 0xfffffff0270d81b8: mov w9, #0x1adf
+ 0xfffffff0270d81b8: mov w9, #0x1b0f
  0xfffffff0270d8220: add x8, x8, #0x28f
- 0xfffffff0270d8224: mov w9, #0xe7b
+ 0xfffffff0270d8224: mov w9, #0xe82
```
##### `0xfffffff0270d9684` → `0xfffffff0270d9684` (165 → 165 instrs — refs: 't8110dart.c', 't8110dart_retype_in', '%s(%s:%d) - new_type(%s)\n')
```diff
  0xfffffff0270d97bc: ldr x8, [x8, w1, uxtw #3]
- 0xfffffff0270d97c0: mov w9, #0x23f
+ 0xfffffff0270d97c0: mov w9, #0x246
  0xfffffff0270d9800: add x10, x10, #0x483
- 0xfffffff0270d9804: mov w11, #0x248
+ 0xfffffff0270d9804: mov w11, #0x24f
  0xfffffff0270d984c: add x9, x9, #0x483
- 0xfffffff0270d9850: mov w10, #0x258
+ 0xfffffff0270d9850: mov w10, #0x25f
  0xfffffff0270d98a4: add x10, x10, #0x483
- 0xfffffff0270d98a8: mov w11, #0x25f
+ 0xfffffff0270d98a8: mov w11, #0x266
  0xfffffff0270d98dc: add x11, x8, #0x4ad
- 0xfffffff0270d98e0: mov w8, #0x26f
+ 0xfffffff0270d98e0: mov w8, #0x276
  0xfffffff0270d98ec: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d98f0: add x10, x10, #0x3c3
+ 0xfffffff0270d98f0: add x10, x10, #0x3e9
```
##### `0xfffffff0270e6d18` → `0xfffffff0270e6d18` (3402 → 3402 instrs — refs: '/', '/defaults', 'pmap-io-ranges')
```diff
  0xfffffff0270e847c: adrp x0, 0xfffffff027007000
- 0xfffffff0270e8480: add x0, x0, #0xb22
+ 0xfffffff0270e8480: add x0, x0, #0xb22
  0xfffffff0270e892c: adrp x0, 0xfffffff027007000
- 0xfffffff0270e8930: add x0, x0, #0xb22
+ 0xfffffff0270e8930: add x0, x0, #0xb22
  0xfffffff0270ea198: adrp x0, 0xfffffff027007000
- 0xfffffff0270ea19c: add x0, x0, #0xb22
+ 0xfffffff0270ea19c: add x0, x0, #0xb22
  0xfffffff0270ea1b4: adrp x0, 0xfffffff027007000
- 0xfffffff0270ea1b8: add x0, x0, #0xb22
+ 0xfffffff0270ea1b8: add x0, x0, #0xb22
  0xfffffff0270ea1d0: adrp x0, 0xfffffff027007000
- 0xfffffff0270ea1d4: add x0, x0, #0xb22
+ 0xfffffff0270ea1d4: add x0, x0, #0xb22
  0xfffffff0270ea224: adrp x0, 0xfffffff027007000
- 0xfffffff0270ea228: add x0, x0, #0xb22
+ 0xfffffff0270ea228: add x0, x0, #0xb22
```
##### `0xfffffff0270f8920` → `0xfffffff0270f8908` (784 → 784 instrs — refs: 'sptm_last_phys', 'sptm_first_phys', 'paddr')
```diff
  0xfffffff0270f8de4: bl 0xfffffff0270afa7c
- 0xfffffff0270f8de8: ldr x8, [x28, #0x1f8]
+ 0xfffffff0270f8dd0: ldr x8, [x28, #0x208]
  0xfffffff0270f93a4: mov w10, #0x1
- 0xfffffff0270f93a8: ldr x11, [x12, #0x1f8]
+ 0xfffffff0270f9390: ldr x11, [x12, #0x208]
  0xfffffff0270f93c4: b.ne 0xfffffff0270f93a8
- 0xfffffff0270f93c8: ldr x8, [x12, #0x1f8]
+ 0xfffffff0270f93b0: ldr x8, [x12, #0x208]
  0xfffffff0270f93e8: mov w10, #0x83
- 0xfffffff0270f93ec: ldr x11, [x12, #0x1f8]
+ 0xfffffff0270f93d4: ldr x11, [x12, #0x208]
  0xfffffff0270f940c: b.ne 0xfffffff0270f93ec
- 0xfffffff0270f9410: ldr x8, [x12, #0x1f8]
+ 0xfffffff0270f93f8: ldr x8, [x12, #0x208]
  0xfffffff0270f9474: dsb oshnxs
- 0xfffffff0270f9478: ldr x8, [x12, #0x1f8]
+ 0xfffffff0270f9460: ldr x8, [x12, #0x208]
```
##### `0xfffffff0270fd834` → `0xfffffff0270fd808` (178 → 178 instrs — refs: 'SPTM_KERNEL_ROOT_TABLE', 'max_page_count', 'page_count')
```diff
  0xfffffff0270fd8f4: stp x22, x8, [sp, #0x18]
- 0xfffffff0270fd8f8: mov w8, #0x407
+ 0xfffffff0270fd8cc: mov w8, #0x406
  0xfffffff0270fd93c: add x8, x8, #0x31
- 0xfffffff0270fd940: mov w9, #0x3ab
+ 0xfffffff0270fd914: mov w9, #0x3aa
  0xfffffff0270fd9b4: add x8, x8, #0xeeb
- 0xfffffff0270fd9b8: mov w9, #0x3e8
+ 0xfffffff0270fd98c: mov w9, #0x3e7
  0xfffffff0270fda08: add x8, x8, #0xeeb
- 0xfffffff0270fda0c: mov w9, #0x3ef
+ 0xfffffff0270fd9e0: mov w9, #0x3ee
  0xfffffff0270fda5c: add x8, x8, #0xeeb
- 0xfffffff0270fda60: mov w9, #0x3f6
+ 0xfffffff0270fda34: mov w9, #0x3f5
  0xfffffff0270fdab4: stp x23, x21, [sp, #0x18]
- 0xfffffff0270fdab8: mov w8, #0x40f
+ 0xfffffff0270fda8c: mov w8, #0x40e
```
##### `0xfffffff0270bde94` → `0xfffffff0270bde94` (258 → 258 instrs — refs: 'sptm_slide_region', '%s: Number of supported PAPT ranges has been exhausted', 'bootstrap_stage_enforce_before')
```diff
  0xfffffff0270be120: add x8, x8, #0xb26
- 0xfffffff0270be124: mov w9, #0x5ed
+ 0xfffffff0270be124: mov w9, #0x5ec
  0xfffffff0270be140: add x8, x8, #0xb26
- 0xfffffff0270be144: mov w9, #0x5f2
+ 0xfffffff0270be144: mov w9, #0x5f1
  0xfffffff0270be160: add x8, x8, #0xb26
- 0xfffffff0270be164: mov w9, #0x5fa
+ 0xfffffff0270be164: mov w9, #0x5f9
  0xfffffff0270be180: add x8, x8, #0xb26
- 0xfffffff0270be184: mov w9, #0x603
+ 0xfffffff0270be184: mov w9, #0x602
  0xfffffff0270be1c8: add x8, x8, #0x31
- 0xfffffff0270be1cc: mov w9, #0x3ab
+ 0xfffffff0270be1cc: mov w9, #0x3aa
```
##### `0xfffffff0270d8244` → `0xfffffff0270d8244` (257 → 257 instrs — refs: 't8110dart_verify_sid_config', '%s: dart %p (%s:%u): DART instance %u: SID_CONFIG[%u] 0x%08x', 't8110dart_write_dart_reg')
```diff
  0xfffffff0270d84ec: add x11, x8, #0x579
- 0xfffffff0270d84f0: mov w8, #0xbf3
+ 0xfffffff0270d84f0: mov w8, #0xbfa
  0xfffffff0270d84fc: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d8500: add x10, x10, #0x3c3
+ 0xfffffff0270d8500: add x10, x10, #0x3e9
  0xfffffff0270d8528: add x9, x9, #0x8b0
- 0xfffffff0270d852c: mov w10, #0x1ad3
+ 0xfffffff0270d852c: mov w10, #0x1b03
  0xfffffff0270d85d4: add x8, x8, #0x41a
- 0xfffffff0270d85d8: mov w11, #0xbfd
+ 0xfffffff0270d85d8: mov w11, #0xc04
  0xfffffff0270d8610: add x8, x8, #0x579
- 0xfffffff0270d8614: mov w9, #0xc24
+ 0xfffffff0270d8614: mov w9, #0xc2b
```
##### `0xfffffff0270cefec` → `0xfffffff0270cefec` (210 → 210 instrs — refs: 'gen3_tlbi_cmd_payload_insert_field', '/Library/Caches/com.apple.xbs/D00A7475-8825-468B-815B-6D2B66', '%s: dart %s:%s:%d: error, value (0x%016llx_%016llx) exceeds ')
```diff
  0xfffffff0270cf1e4: stp x14, x8, [sp, #0x28]
- 0xfffffff0270cf1e8: mov w8, #0x1a4
+ 0xfffffff0270cf1e8: mov w8, #0x1ab
  0xfffffff0270cf1f4: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cf1f8: add x10, x10, #0x3c3
+ 0xfffffff0270cf1f8: add x10, x10, #0x3e9
  0xfffffff0270cf218: add x11, x8, #0x7ae
- 0xfffffff0270cf21c: mov w8, #0x1a6e
+ 0xfffffff0270cf21c: mov w8, #0x1a9e
  0xfffffff0270cf228: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cf22c: add x10, x10, #0x3c3
+ 0xfffffff0270cf22c: add x10, x10, #0x3e9
```
##### `0xfffffff0270d0e94` → `0xfffffff0270d0e94` (302 → 302 instrs — refs: 'state', 't8110dart.c', 't8110dart_enable_translation')
```diff
  0xfffffff0270d10a0: add x8, x8, #0x579
- 0xfffffff0270d10a4: mov w9, #0x1719
+ 0xfffffff0270d10a4: mov w9, #0x1749
  0xfffffff0270d11ac: add x8, x8, #0x483
- 0xfffffff0270d11b0: mov w9, #0x19f3
+ 0xfffffff0270d11b0: mov w9, #0x1a23
  0xfffffff0270d12c8: add x8, x8, #0x48b
- 0xfffffff0270d12cc: mov w11, #0x19fb
+ 0xfffffff0270d12cc: mov w11, #0x1a2b
  0xfffffff0270d1314: add x8, x8, #0x41a
- 0xfffffff0270d1318: mov w11, #0x19ee
+ 0xfffffff0270d1318: mov w11, #0x1a1e
```
##### `0xfffffff0270d65c4` → `0xfffffff0270d65c4` (205 → 205 instrs — refs: 't8110dart_invalidate_tlb_by_dva', 'state', 't8110dart_invalidate_tlb')
```diff
  0xfffffff0270d6780: add x11, x8, #0x579
- 0xfffffff0270d6784: mov w8, #0xd40
+ 0xfffffff0270d6784: mov w8, #0xd47
  0xfffffff0270d6790: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d6794: add x10, x10, #0x3c3
+ 0xfffffff0270d6794: add x10, x10, #0x3e9
  0xfffffff0270d6884: add x8, x8, #0x41a
- 0xfffffff0270d6888: mov w11, #0xce2
+ 0xfffffff0270d6888: mov w11, #0xce9
  0xfffffff0270d68c0: add x8, x8, #0x41a
- 0xfffffff0270d68c4: mov w11, #0xd0e
+ 0xfffffff0270d68c4: mov w11, #0xd15
```
##### `0xfffffff0270dddc8` → `0xfffffff0270dddc8` (41 → 41 instrs — refs: 'state', 'dart_assert_prop_size', '/Library/Caches/com.apple.xbs/D00A7475-8825-468B-815B-6D2B66')
```diff
  0xfffffff0270dddf4: add x11, x8, #0x579
- 0xfffffff0270dddf8: mov w8, #0x2f1
+ 0xfffffff0270dddf8: mov w8, #0x2f8
  0xfffffff0270dde04: adrp x10, 0xfffffff02700b000
- 0xfffffff0270dde08: add x10, x10, #0x3c3
+ 0xfffffff0270dde08: add x10, x10, #0x3e9
  0xfffffff0270dde40: stp x0, x8, [sp, #0x20]
- 0xfffffff0270dde44: mov w8, #0x2f4
+ 0xfffffff0270dde44: mov w8, #0x2fb
  0xfffffff0270dde50: adrp x10, 0xfffffff02700b000
- 0xfffffff0270dde54: add x10, x10, #0x3c3
+ 0xfffffff0270dde54: add x10, x10, #0x3e9
```
##### `0xfffffff0270ddf98` → `0xfffffff0270ddf98` (715 → 715 instrs — refs: 'apf-bypass', '%s-%d', 'vm-base')
```diff
  0xfffffff0270de7a0: stp x9, x8, [sp, #0x20]
- 0xfffffff0270de7a4: mov w8, #0x32a
+ 0xfffffff0270de7a4: mov w8, #0x331
  0xfffffff0270de7b0: adrp x10, 0xfffffff02700b000
- 0xfffffff0270de7b4: add x10, x10, #0x3c3
+ 0xfffffff0270de7b4: add x10, x10, #0x3e9
  0xfffffff0270de940: add x8, x8, #0x8b0
- 0xfffffff0270de944: mov w9, #0x1ad3
+ 0xfffffff0270de944: mov w9, #0x1b03
  0xfffffff0270de9e0: add x8, x8, #0x8b0
- 0xfffffff0270de9e4: mov w9, #0x1adf
+ 0xfffffff0270de9e4: mov w9, #0x1b0f
```
##### `0xfffffff0270fa388` → `0xfffffff0270fa370` (136 → 136 instrs — refs: 'sptm_last_phys', 'sptm_first_phys', 'root_pt')
```diff
  0xfffffff0270fa484: add x8, x8, #0xb0c
- 0xfffffff0270fa488: mov w9, #0x359
+ 0xfffffff0270fa470: mov w9, #0x358
  0xfffffff0270fa4cc: stp x8, x9, [sp, #0x20]
- 0xfffffff0270fa4d0: mov w8, #0x362
+ 0xfffffff0270fa4b8: mov w8, #0x361
  0xfffffff0270fa518: add x8, x8, #0xb0c
- 0xfffffff0270fa51c: mov w9, #0x372
+ 0xfffffff0270fa504: mov w9, #0x371
  0xfffffff0270fa560: stp x19, x8, [sp, #0x18]
- 0xfffffff0270fa564: mov w8, #0x379
+ 0xfffffff0270fa54c: mov w8, #0x378
```
##### `0xfffffff0270fa5a8` → `0xfffffff0270fa590` (157 → 157 instrs — refs: 'SPTM_KERNEL_ROOT_TABLE', 'sptm_validation.h', 'validate_aligned_vaddr')
```diff
  0xfffffff0270fa680: stp x8, x20, [sp, #0x20]
- 0xfffffff0270fa684: mov w8, #0x202
+ 0xfffffff0270fa66c: mov w8, #0x201
  0xfffffff0270fa730: add x10, x10, #0xa6a
- 0xfffffff0270fa734: mov w11, #0x1e2
+ 0xfffffff0270fa71c: mov w11, #0x1e1
  0xfffffff0270fa77c: add x8, x8, #0x80a
- 0xfffffff0270fa780: mov w9, #0x1f0
+ 0xfffffff0270fa768: mov w9, #0x1ef
  0xfffffff0270fa7d0: stp x21, x20, [sp, #0x20]
- 0xfffffff0270fa7d4: mov w8, #0x20a
+ 0xfffffff0270fa7bc: mov w8, #0x209
```
##### `0xfffffff0270fad20` → `0xfffffff0270fad08` (105 → 105 instrs — refs: 'shared_root_pt', 'sptm_validation.h', 'acquire_shared_root_pt')
```diff
  0xfffffff0270fad9c: add x8, x8, #0x1a5
- 0xfffffff0270fada0: mov w9, #0x2a2
+ 0xfffffff0270fad88: mov w9, #0x2a1
  0xfffffff0270fadf0: add x8, x8, #0x1a5
- 0xfffffff0270fadf4: mov w9, #0x2a8
+ 0xfffffff0270faddc: mov w9, #0x2a7
  0xfffffff0270fae38: stp x8, x9, [sp, #0x20]
- 0xfffffff0270fae3c: mov w8, #0x2b1
+ 0xfffffff0270fae24: mov w8, #0x2b0
  0xfffffff0270fae7c: stp x0, x8, [sp, #0x18]
- 0xfffffff0270fae80: mov w8, #0x2b7
+ 0xfffffff0270fae68: mov w8, #0x2b6
```
##### `0xfffffff0270faec4` → `0xfffffff0270faeac` (734 → 734 instrs — refs: 'crt_mapcnt_inc', 'release_shared_root_pt', 'release_root_pt')
```diff
  0xfffffff0270fb394: str x9, [sp, #0x30]
- 0xfffffff0270fb398: mov w9, #0x19a
+ 0xfffffff0270fb380: mov w9, #0x199
  0xfffffff0270fb3e0: add x8, x8, #0x80a
- 0xfffffff0270fb3e4: mov w9, #0x24e
+ 0xfffffff0270fb3cc: mov w9, #0x24d
  0xfffffff0270fb490: add x8, x8, #0x80a
- 0xfffffff0270fb494: mov w9, #0x25d
+ 0xfffffff0270fb47c: mov w9, #0x25c
  0xfffffff0270fb4b0: add x8, x8, #0x80a
- 0xfffffff0270fb4b4: mov w9, #0x262
+ 0xfffffff0270fb49c: mov w9, #0x261
```
##### `0xfffffff0270fcc3c` → `0xfffffff0270fcc10` (106 → 106 instrs — refs: 'surt_frame', 'sptm_validation.h', 'acquire_surt_frame')
```diff
  0xfffffff0270fccbc: add x8, x8, #0xe98
- 0xfffffff0270fccc0: mov w9, #0x62b
+ 0xfffffff0270fcc94: mov w9, #0x62a
  0xfffffff0270fcd10: add x8, x8, #0xe98
- 0xfffffff0270fcd14: mov w9, #0x631
+ 0xfffffff0270fcce8: mov w9, #0x630
  0xfffffff0270fcd58: stp x9, x10, [sp, #0x20]
- 0xfffffff0270fcd5c: mov w9, #0x63a
+ 0xfffffff0270fcd30: mov w9, #0x639
  0xfffffff0270fcd9c: stp x0, x8, [sp, #0x18]
- 0xfffffff0270fcda0: mov w8, #0x640
+ 0xfffffff0270fcd74: mov w8, #0x63f
```
##### `0xfffffff02710199c` → `0xfffffff027101970` (105 → 105 instrs — refs: 'stage2_root_pt', 'sptm_validation.h', 'acquire_stage2_root_pt')
```diff
  0xfffffff027101a18: add x8, x8, #0x468
- 0xfffffff027101a1c: mov w9, #0x276
+ 0xfffffff0271019f0: mov w9, #0x275
  0xfffffff027101a6c: add x8, x8, #0x468
- 0xfffffff027101a70: mov w9, #0x27c
+ 0xfffffff027101a44: mov w9, #0x27b
  0xfffffff027101ab4: stp x8, x9, [sp, #0x20]
- 0xfffffff027101ab8: mov w8, #0x285
+ 0xfffffff027101a8c: mov w8, #0x284
  0xfffffff027101af8: stp x0, x8, [sp, #0x18]
- 0xfffffff027101afc: mov w8, #0x28b
+ 0xfffffff027101ad0: mov w8, #0x28a
```
##### `0xfffffff0270c3c74` → `0xfffffff0270c3c74` (67 → 67 instrs — refs: 'chosen/hibernation', '/Library/Caches/com.apple.xbs/D00A7475-8825-468B-815B-6D2B66', 'chosen/hibernation node not found in DT for key')
```diff
  0xfffffff0270c3cbc: adrp x0, 0xfffffff027007000
- 0xfffffff0270c3cc0: add x0, x0, #0xb22
+ 0xfffffff0270c3cc0: add x0, x0, #0xb22
  0xfffffff0270c3d1c: adrp x0, 0xfffffff027007000
- 0xfffffff0270c3d20: add x0, x0, #0xb22
+ 0xfffffff0270c3d20: add x0, x0, #0xb22
  0xfffffff0270c3d44: adrp x0, 0xfffffff027007000
- 0xfffffff0270c3d48: add x0, x0, #0xb22
+ 0xfffffff0270c3d48: add x0, x0, #0xb22
```
##### `0xfffffff0270cfb08` → `0xfffffff0270cfb08` (195 → 195 instrs — refs: 't8110dart_write_dart_reg', '%s: dart %p (%s:%u): Invalid DART instance %u', 'pio_write_synchronize_serror')
```diff
  0xfffffff0270cfd18: add x9, x9, #0x483
- 0xfffffff0270cfd1c: mov w10, #0x189a
+ 0xfffffff0270cfd1c: mov w10, #0x18ca
  0xfffffff0270cfd64: add x9, x9, #0x483
- 0xfffffff0270cfd68: mov w10, #0x189f
+ 0xfffffff0270cfd68: mov w10, #0x18cf
  0xfffffff0270cfddc: add x9, x9, #0x41a
- 0xfffffff0270cfde0: mov w11, #0x1897
+ 0xfffffff0270cfde0: mov w11, #0x18c7
```
##### `0xfffffff0270d143c` → `0xfffffff0270d143c` (272 → 272 instrs — refs: 't8110dart_write_dart_reg', 'pio_write_synchronize_serror', '%s: Deferred SError detected: vaddr: %p, value: 0x%016llx_%0')
```diff
  0xfffffff0270d16d4: add x9, x9, #0x483
- 0xfffffff0270d16d8: mov w10, #0x19d2
+ 0xfffffff0270d16d8: mov w10, #0x1a02
  0xfffffff0270d17d0: add x8, x8, #0x48b
- 0xfffffff0270d17d4: mov w11, #0x19da
+ 0xfffffff0270d17d4: mov w11, #0x1a0a
  0xfffffff0270d1844: add x8, x8, #0x41a
- 0xfffffff0270d1848: mov w11, #0x19cd
+ 0xfffffff0270d1848: mov w11, #0x19fd
```
##### `0xfffffff0270d48d4` → `0xfffffff0270d48d4` (66 → 66 instrs — refs: 'state', 't8110dart_write_piogw_reg', '%s: dart %p (%s:%u): Invalid PIOGW instance %u')
```diff
  0xfffffff0270d494c: str x8, [sp, #0x20]
- 0xfffffff0270d4950: mov w8, #0x20f
+ 0xfffffff0270d4950: mov w8, #0x216
  0xfffffff0270d4988: str x8, [sp, #0x20]
- 0xfffffff0270d498c: mov w8, #0x211
+ 0xfffffff0270d498c: mov w8, #0x218
  0xfffffff0270d4998: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d499c: add x10, x10, #0x3c3
+ 0xfffffff0270d499c: add x10, x10, #0x3e9
```
##### `0xfffffff0270d4b74` → `0xfffffff0270d4b74` (66 → 66 instrs — refs: 'state', 't8110dart_write_gapf_reg', '%s: dart %p (%s:%u): Invalid GAPF instance %u')
```diff
  0xfffffff0270d4bec: str x8, [sp, #0x20]
- 0xfffffff0270d4bf0: mov w8, #0x1a5f
+ 0xfffffff0270d4bf0: mov w8, #0x1a8f
  0xfffffff0270d4c28: str x8, [sp, #0x20]
- 0xfffffff0270d4c2c: mov w8, #0x1a61
+ 0xfffffff0270d4c2c: mov w8, #0x1a91
  0xfffffff0270d4c38: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d4c3c: add x10, x10, #0x3c3
+ 0xfffffff0270d4c3c: add x10, x10, #0x3e9
```
##### `0xfffffff0270d6228` → `0xfffffff0270d6228` (231 → 231 instrs — refs: 'level', 'tte->raw', 't8110dart.c')
```diff
  0xfffffff0270d64bc: add x8, x8, #0x2c2
- 0xfffffff0270d64c0: mov w9, #0xf0c
+ 0xfffffff0270d64c0: mov w9, #0xf13
  0xfffffff0270d64f4: add x11, x8, #0x579
- 0xfffffff0270d64f8: mov w8, #0xefb
+ 0xfffffff0270d64f8: mov w8, #0xf02
  0xfffffff0270d6504: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d6508: add x10, x10, #0x3c3
+ 0xfffffff0270d6508: add x10, x10, #0x3e9
```
##### `0xfffffff0270f129c` → `0xfffffff0270f1284` (191 → 191 instrs — refs: 'table_id', 'sptm_validation.h', 'validate_sptm_dispatch_table_id')
```diff
  0xfffffff0270f13f8: add x9, x9, #0xdb5
- 0xfffffff0270f13fc: mov w10, #0x542
+ 0xfffffff0270f13e4: mov w10, #0x541
  0xfffffff0270f1508: add x8, x8, #0xd9d
- 0xfffffff0270f150c: mov w9, #0x574
+ 0xfffffff0270f14f4: mov w9, #0x573
  0xfffffff0270f154c: add x8, x8, #0xd9d
- 0xfffffff0270f1550: mov w9, #0x585
+ 0xfffffff0270f1538: mov w9, #0x584
```
##### `0xfffffff0270f17b8` → `0xfffffff0270f17a0` (361 → 361 instrs — refs: 'dispatch.c', 'dispatch_state_machine', '%s(%s:%d) - txm_stack(%#llx), phys_type(%u), domain(%s), tab')
```diff
  0xfffffff0270f1b7c: add x8, x8, #0xd9d
- 0xfffffff0270f1b80: mov w9, #0xfa
+ 0xfffffff0270f1b68: mov w9, #0xf9
  0xfffffff0270f1bf4: add x8, x8, #0xd9d
- 0xfffffff0270f1bf8: mov w9, #0xff
+ 0xfffffff0270f1be0: mov w9, #0xfe
  0xfffffff0270f1d4c: mov w17, #0xd7e1
- 0xfffffff0270f1d50: adr x30, 0xfffffff0270f1d58
+ 0xfffffff0270f1d38: adr x30, 0xfffffff0270f1d40
```
##### `0xfffffff0270f2c4c` → `0xfffffff0270f2c34` (23 → 23 instrs)
```diff
  0xfffffff0270f2c64: mov x1, #0x0
- 0xfffffff0270f2c68: adr x30, 0xfffffff0270f2c70
+ 0xfffffff0270f2c50: adr x30, 0xfffffff0270f2c58
  0xfffffff0270f2c7c: mov x1, #0x0
- 0xfffffff0270f2c80: adr x30, 0xfffffff0270f2c88
+ 0xfffffff0270f2c68: adr x30, 0xfffffff0270f2c70
  0xfffffff0270f2c98: mov x1, #0x0
- 0xfffffff0270f2c9c: adr x30, 0xfffffff0270f2ca4
+ 0xfffffff0270f2c84: adr x30, 0xfffffff0270f2c8c
```
</details>
