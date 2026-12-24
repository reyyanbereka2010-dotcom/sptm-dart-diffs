# SPTM High-Level Diff: 27.2 beta (24B5084k) → 27.2 beta 2 (24B5089g)

| Property | Old | New |
| :--- | :--- | :--- |
| **Binary Name** | `sptm.t8110.release` | `sptm.t8110.release` |
| **UUID** | `687FC052-156C-313A-9792-41E238A8A3C7` | `587A85F5-DCB9-3852-8154-3CC9AB21943C` |
| **File Size** | `1,196,064` B | `1,196,064` B |
| **Semantic Strings** | `2458` | `2459` (+2 / -1) |

## Segment & Section Deltas

| Section | Old Size | New Size | Delta |
| :--- | ---: | ---: | ---: |
| `__TEXT.__cstring` | `0x14ede` (85726) | `0x14f04` (85764) | `+38` |
| `__TEXT.__const` | `0xa74` (2676) | `0xa74` (2676) | `0` |
| `__TEXT.__binname` | `0x40` (64) | `0x40` (64) | `0` |
| `__TEXT.__chain_starts` | `0x14` (20) | `0x14` (20) | `0` |
| `__DATA_CONST.__const` | `0x7af8` (31480) | `0x7b00` (31488) | `+8` |
| `__LATE_CONST.__late_const` | `0x70840` (460864) | `0x70840` (460864) | `0` |
| `__TEXT_EXEC.__text` | `0x5b7c8` (374728) | `0x5b79c` (374684) | `-44` |
| `__TEXT_EXEC.__exc` | `0x2000` (8192) | `0x2000` (8192) | `0` |
| `__LAST.__pinst` | `0xc` (12) | `0xc` (12) | `0` |
| `__DATA.__data` | `0xf` (15) | `0xf` (15) | `0` |
| `__DATA.__auth_ptr` | `0x18` (24) | `0x18` (24) | `0` |
| `__DATA.__bss` | `0x5fa8` (24488) | `0x5fa8` (24488) | `0` |
| `__DATA.__common` | `0xb488` (46216) | `0xb488` (46216) | `0` |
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

- **Functions**: `632` → `632` (`identical=533`, `changed=99`, `added=0`, `removed=0`)

#### Changed Functions

| Old VA | New VA | Instrs (Old → New) | Changed Ops | Referenced Strings |
| :--- | :--- | :---: | ---: | :--- |
| `0xfffffff0270ec6a0` | `0xfffffff0270ec688` | `324 → 319` | `33` | `surt_index`, `sptm_validation.h`, `validate_surt_index`, `%s(%s:%d) - %s(%#llx)\n`, +23 more |
| `0xfffffff0270c7c18` | `0xfffffff0270c7c18` | `1063 → 1063` | `14` | `addr`, `t8110dart.c`, `t8110dart_addr_to_te_phy`, `%s(%s:%d) - %s(%#llx)\n`, +44 more |
| `0xfffffff0270cab9c` | `0xfffffff0270cab9c` | `941 → 941` | `14` | `/chosen`, `debug-enabled`, `dart-clock-protection`, `dart-ps-wr-dis-entries`, +19 more |
| `0xfffffff0270cba50` | `0xfffffff0270cba50` | `3364 → 3364` | `14` | `dart-id`, `name`, `dart-sep`, `txm-secure-channel-base`, +166 more |
| `0xfffffff0270dd040` | `0xfffffff0270dd040` | `262 → 256` | `14` | `sptm_types.c`, `shared_region_alloc`, `%s(%s:%d)`, `supported_geometries[stage]`, +19 more |
| `0xfffffff0270e3558` | `0xfffffff0270e3540` | `2132 → 2132` | `14` | `/Library/Caches/com.apple.xbs/D00A7475-8825-468B-815B-6D2B663EB9…`, `Could not find device tree in handoff region`, `!(io_range->flags & HIB_PHYS_RANGE_FLAG_PROHIBITED)`, `chosen/memory-map`, +54 more |
| `0xfffffff0270c4760` | `0xfffffff0270c4760` | `1411 → 1411` | `12` | `state->power_state`, `dart_id`, `t8110dart.c`, `sptm_t8110dart_powerup`, +62 more |
| `0xfffffff0270c995c` | `0xfffffff0270c995c` | `688 → 688` | `11` | `target_level`, `level`, `tte->raw`, `t8110dart.c`, +24 more |
| `0xfffffff0270c6058` | `0xfffffff0270c6058` | `681 → 681` | `10` | `t8110dart_read_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `down`, `sptm_t8110dart_disable_clock_protection`, +34 more |
| `0xfffffff0270e67cc` | `0xfffffff0270e67b4` | `1877 → 1877` | `10` | `key-sptm-ctrr`, `key-xnu-ctrr`, `key-exclave-original`, `key-exclave`, +36 more |
| `0xfffffff0270ea804` | `0xfffffff0270ea7ec` | `288 → 288` | `9` | `sptm_last_phys`, `sptm_first_phys`, `user_root_pt`, `sptm_validation.h`, +13 more |
| `0xfffffff0270c5d6c` | `0xfffffff0270c5d6c` | `80 → 80` | `8` | `t8110dart_set_ps_wr_dis`, `/Library/Caches/com.apple.xbs/D00A7475-8825-468B-815B-6D2B663EB9…`, `%s: dart %s:%s:%d: Failed to set WR_DIS bit`, `dart_ps_wr_dis_map`, +4 more |
| `0xfffffff0270c6afc` | `0xfffffff0270c6afc` | `575 → 575` | `8` | `pte->raw`, `cur_dva`, `sid`, `dart_id`, +27 more |
| `0xfffffff0270c8cb4` | `0xfffffff0270c8cb4` | `568 → 568` | `6` | `target_level`, `level`, `ttes[level]->raw`, `t8110dart.c`, +23 more |
| `0xfffffff0270ca908` | `0xfffffff0270ca908` | `165 → 165` | `6` | `t8110dart.c`, `t8110dart_retype_in`, `%s(%s:%d) - new_type(%s)\n`, `dart_id`, +10 more |
| `0xfffffff0270d83f4` | `0xfffffff0270d83f4` | `3344 → 3344` | `6` | `/`, `/defaults`, `pmap-io-ranges`, `dynamic iboot`, +93 more |
| `0xfffffff0270ed6d8` | `0xfffffff0270ed6ac` | `178 → 178` | `6` | `SPTM_KERNEL_ROOT_TABLE`, `max_page_count`, `page_count`, `sptm_validation.h`, +12 more |
| `0xfffffff0270b1bdc` | `0xfffffff0270b1bdc` | `271 → 271` | `5` | `sptm_slide_region`, `%s: Number of supported PAPT ranges has been exhausted`, `bootstrap_stage_enforce_before`, `%s: Unexpected bootstrap stages reached. Expected: %p, Actual: %…`, +10 more |
| `0xfffffff0270c9594` | `0xfffffff0270c9594` | `242 → 242` | `5` | `t8110dart_verify_sid_config`, `%s: dart %p (%s:%u): DART instance %u: SID_CONFIG[%u] 0x%08x doe…`, `t8110dart_write_dart_reg`, `t8110dart_read_dart_reg`, +17 more |
| `0xfffffff0270c27b0` | `0xfffffff0270c27b0` | `281 → 281` | `4` | `t8110dart_verify_sid_shadow_config`, `%s: dart %p (%s:%u): DART instance %u: TTBR[%u] 0x%08x does not …`, `state`, `t8110dart.c`, +18 more |
| `0xfffffff0270c77c4` | `0xfffffff0270c77c4` | `241 → 241` | `4` | `t8110dart_invalidate_tlb_by_dva`, `state`, `t8110dart_invalidate_tlb`, `/Library/Caches/com.apple.xbs/D00A7475-8825-468B-815B-6D2B663EB9…`, +13 more |
| `0xfffffff0270ceee0` | `0xfffffff0270ceee0` | `41 → 41` | `4` | `state`, `dart_assert_prop_size`, `/Library/Caches/com.apple.xbs/D00A7475-8825-468B-815B-6D2B663EB9…`, `%s: dart %s:%s:%d: %s == NULL`, +3 more |
| `0xfffffff0270cf0b0` | `0xfffffff0270cf0b0` | `720 → 720` | `4` | `apf-bypass`, `%s-%d`, `vm-base`, `vm-size`, +33 more |
| `0xfffffff0270ea2dc` | `0xfffffff0270ea2c4` | `136 → 136` | `4` | `sptm_last_phys`, `sptm_first_phys`, `root_pt`, `sptm_validation.h`, +7 more |
| `0xfffffff0270ea4fc` | `0xfffffff0270ea4e4` | `157 → 157` | `4` | `SPTM_KERNEL_ROOT_TABLE`, `sptm_validation.h`, `validate_aligned_vaddr`, `%s(%s:%d) - root_pt_fte(%p), root_pt_fte->type(%s), aligned_vadd…`, +7 more |
| `0xfffffff0270eac84` | `0xfffffff0270eac6c` | `105 → 105` | `4` | `shared_root_pt`, `sptm_validation.h`, `acquire_shared_root_pt`, `%s(%s:%d) - %s(%#llx)\n`, +6 more |
| `0xfffffff0270eae28` | `0xfffffff0270eae10` | `734 → 734` | `4` | `crt_mapcnt_inc`, `release_shared_root_pt`, `release_root_pt`, `cpu_root_table_tsd`, +40 more |
| `0xfffffff0270ecbb0` | `0xfffffff0270ecb84` | `106 → 106` | `4` | `surt_frame`, `sptm_validation.h`, `acquire_surt_frame`, `%s(%s:%d) - %s(%#llx)\n`, +6 more |
| `0xfffffff0270f14dc` | `0xfffffff0270f14b0` | `105 → 105` | `4` | `stage2_root_pt`, `sptm_validation.h`, `acquire_stage2_root_pt`, `%s(%s:%d) - %s(%#llx)\n`, +6 more |
| `0xfffffff0270b76f4` | `0xfffffff0270b76f4` | `67 → 67` | `3` | `chosen/hibernation`, `/Library/Caches/com.apple.xbs/D00A7475-8825-468B-815B-6D2B663EB9…`, `chosen/hibernation node not found in DT for key`, `key has unexpected size`, +2 more |
| `0xfffffff0270c1708` | `0xfffffff0270c1708` | `157 → 157` | `3` | `t8110dart_write_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `dart_id`, `t8110dart_validation.h`, +11 more |
| `0xfffffff0270c2d04` | `0xfffffff0270c2d04` | `252 → 252` | `3` | `t8110dart_write_dart_reg`, `t8110dart_read_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `dart_id`, +15 more |
| `0xfffffff0270c73f8` | `0xfffffff0270c73f8` | `243 → 243` | `3` | `level`, `tte->raw`, `t8110dart.c`, `t8110dart_walk_tables`, +7 more |
| `0xfffffff0270e176c` | `0xfffffff0270e1754` | `195 → 195` | `3` | `table_id`, `sptm_validation.h`, `validate_sptm_dispatch_table_id`, `%s(%s:%d) - %s(%#llx)\n`, +12 more |
| `0xfffffff0270e1ca8` | `0xfffffff0270e1c90` | `369 → 369` | `3` | `dispatch.c`, `dispatch_state_machine`, `%s(%s:%d) - txm_stack(%#llx), phys_type(%u), domain(%s), table(%…`, `INVALID_DISPATCH_STATE`, +20 more |
| `0xfffffff0270e3094` | `0xfffffff0270e307c` | `23 → 23` | `3` | — |
| `0xfffffff0270e97d4` | `0xfffffff0270e97bc` | `706 → 706` | `3` | `page_paddr`, `sptm.c`, `sptm_map_page`, `%s(%s:%d) - %s(%#llx)\n`, +28 more |
| `0xfffffff0270b83b0` | `0xfffffff0270b83b0` | `378 → 378` | `2` | `/Library/Caches/com.apple.xbs/D00A7475-8825-468B-815B-6D2B663EB9…`, `key is all-zero`, `key not found in DT`, `/Library/Caches/com.apple.xbs/3454016F-F0CD-411F-B531-A062C46CCE…` |
| `0xfffffff0270c13b8` | `0xfffffff0270c13b8` | `147 → 147` | `2` | `t8110dart_read_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `state`, `t8110dart_poll`, +6 more |
| `0xfffffff0270c1668` | `0xfffffff0270c1668` | `40 → 40` | `2` | `state`, `t8110dart_write_dart_reg`, `/Library/Caches/com.apple.xbs/D00A7475-8825-468B-815B-6D2B663EB9…`, `%s: dart %s:%s:%d: %s == NULL`, +2 more |
| `0xfffffff0270c197c` | `0xfffffff0270c197c` | `134 → 134` | `2` | `dart_id`, `t8110dart_validation.h`, `validate_t8110dart_dart_id`, `%s(%s:%d) - %s(%#llx)\n`, +6 more |
| `0xfffffff0270c2c4c` | `0xfffffff0270c2c4c` | `17 → 17` | `2` | `state`, `t8110dart_sid_is_valid`, `/Library/Caches/com.apple.xbs/D00A7475-8825-468B-815B-6D2B663EB9…`, `%s: dart %s:%s:%d: %s == NULL`, +1 more |
| `0xfffffff0270c2cc0` | `0xfffffff0270c2cc0` | `17 → 17` | `2` | `state`, `t8110dart_sid_is_valid_apf_remap`, `/Library/Caches/com.apple.xbs/D00A7475-8825-468B-815B-6D2B663EB9…`, `%s: dart %s:%s:%d: %s == NULL`, +1 more |
| `0xfffffff0270c30f4` | `0xfffffff0270c30f4` | `1225 → 1225` | `2` | `t8110dart_init_instance`, `%s: dart %p (%s:%u): DART instance %u uses dual-vc-llt-workaroun…`, `%s: dart %p (%s:%u): DART instance %u: APF slice %u uses invalid…`, `%s: dart %p (%s:%u): DART instance %u: Invalid APF slice %u rang…`, +54 more |
| `0xfffffff0270c4530` | `0xfffffff0270c4530` | `71 → 71` | `2` | `state`, `t8110dart_verify_bypass`, `/Library/Caches/com.apple.xbs/D00A7475-8825-468B-815B-6D2B663EB9…`, `%s: dart %s:%s:%d: %s == NULL`, +4 more |
| `0xfffffff0270c464c` | `0xfffffff0270c464c` | `69 → 69` | `2` | `state`, `t8110dart_read_dapf_reg`, `/Library/Caches/com.apple.xbs/D00A7475-8825-468B-815B-6D2B663EB9…`, `%s: dart %s:%s:%d: %s == NULL`, +5 more |
| `0xfffffff0270c5eac` | `0xfffffff0270c5eac` | `53 → 53` | `2` | `state`, `t8110dart_write_dapf_reg`, `/Library/Caches/com.apple.xbs/D00A7475-8825-468B-815B-6D2B663EB9…`, `%s: dart %s:%s:%d: %s == NULL`, +3 more |
| `0xfffffff0270c5f80` | `0xfffffff0270c5f80` | `54 → 54` | `2` | `state`, `t8110dart_read_dart_reg`, `/Library/Caches/com.apple.xbs/D00A7475-8825-468B-815B-6D2B663EB9…`, `%s: dart %s:%s:%d: %s == NULL`, +4 more |
| `0xfffffff0270d089c` | `0xfffffff0270d089c` | `239 → 239` | `2` | `width`, `paddr`, `sptm_io.c`, `sptm_iofilter_protected_write`, +15 more |
| `0xfffffff0270dbf70` | `0xfffffff0270dbf70` | `84 → 84` | `2` | `sptm_validation.h`, `validate_sk_flags`, `%s(%s:%d) - sk_flags(%u), new_type(%s)\n`, `cpu_page_tsd`, +2 more |
| `0xfffffff0270eeb60` | `0xfffffff0270eeb34` | `332 → 332` | `2` | `options`, `sanitize_integer(disjoint_ops_U.UNSAFE_VALUE)`, `sanitize_integer(paddr_U.UNSAFE_VALUE)`, `sptm.c`, +24 more |
| `0xfffffff0270eff64` | `0xfffffff0270eff38` | `106 → 106` | `2` | `cpu_root_table_tsd_const`, `%s: Type (%s) class of FTE (%p) does not match the type class of…`, `end_vaddr`, `size`, +5 more |
| `0xfffffff0270f2244` | `0xfffffff0270f2218` | `157 → 157` | `2` | `jop_key`, `discriminator`, `key`, `value`, +15 more |
| `0xfffffff0270ad8a4` | `0xfffffff0270ad8a4` | `103 → 103` | `1` | `maximum`, `size`, `sptm_validation.h`, `validate_size`, +7 more |
| `0xfffffff0270b40a4` | `0xfffffff0270b40a4` | `122 → 122` | `1` | `SPTM-820.40.20\|2026-09-13:19:38:35.360456\|`, `SPTM-820.40.18\|2026-09-04:20:09:28.017559\|` |
| `0xfffffff0270b4470` | `0xfffffff0270b4470` | `434 → 434` | `1` | `TXM-ro`, `BootKC-ro`, `BootKC-le`, `AuxKC-rw`, +7 more |
| `0xfffffff0270b4d48` | `0xfffffff0270b4d48` | `205 → 205` | `1` | `BootKC-rx`, `sptm_bootstrap_validate_alias_ranges`, `%s: %p in alias papt range %u has mismatched physical mapping (%…`, `%s: %p in alias papt range %u has mismatched PTE (%#llx != %#llx…`, +11 more |
| `0xfffffff0270b9078` | `0xfffffff0270b9078` | `803 → 803` | `1` | `frame_release`, `%s: rw_guard_release_shared: %p`, `sptm_hibentry.c`, `sptm_hib_begin`, +29 more |
| `0xfffffff0270bab90` | `0xfffffff0270bab90` | `184 → 184` | `1` | `sptm_hib_finalize_image`, `%s: Finalizing the image but the SHA context is not set correctl…`, `sptm_last_phys`, `sptm_first_phys`, +15 more |
| `0xfffffff0270bf858` | `0xfffffff0270bf858` | `160 → 160` | `1` | `size`, `paddr`, `IOMMU_ID_SART`, `sart_validation.h`, +12 more |
| … | … | … | … | _39 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 99)</i></summary>

##### `0xfffffff0270ec6a0` → `0xfffffff0270ec688` (324 → 319 instrs — refs: 'surt_index', 'sptm_validation.h', 'validate_surt_index')
```diff
  0xfffffff0270ec6d8: cmp w8, #0xf
- 0xfffffff0270ec6dc: b.hs 0xfffffff0270ec934
+ 0xfffffff0270ec6c4: b.hs 0xfffffff0270ec8b4
  0xfffffff0270ec70c: ldapr x9, [x9]
- 0xfffffff0270ec710: tbz w9, #0x8, 0xfffffff0270ec970
+ 0xfffffff0270ec6f8: tbz w9, #0x8, 0xfffffff0270ec8f0
  0xfffffff0270ec7a0: cmp w9, #0x0
- 0xfffffff0270ec7a4: b.ne 0xfffffff0270ec988
+ 0xfffffff0270ec78c: b.ne 0xfffffff0270ec908
  0xfffffff0270ec7a8: ldrb w9, [x24, #0x10]
- 0xfffffff0270ec7ac: tbnz w9, #0x0, 0xfffffff0270ec9dc
+ 0xfffffff0270ec794: tbnz w9, #0x0, 0xfffffff0270ec95c
  0xfffffff0270ec7d8: cmp w9, #0x7
- 0xfffffff0270ec7dc: b.ne 0xfffffff0270eca20
+ 0xfffffff0270ec7c4: b.ne 0xfffffff0270ec9a0
  0xfffffff0270ec7fc: and x8, x22, #0xff
- 0xfffffff0270ec800: cmp w9, #0x1
- 0xfffffff0270ec804: b.hi 0xfffffff0270ec8e0
- 0xfffffff0270ec808: cmp w8, #0x1
- 0xfffffff0270ec80c: b.ne 0xfffffff0270ec81c
- 0xfffffff0270ec810: adrp x9, 0xfffffff027092000
- 0xfffffff0270ec814: ldrb w9, [x9, #0x1e8]
- 0xfffffff0270ec818: tbz w9, #0x0, 0xfffffff0270ec8e0
+ 0xfffffff0270ec7e8: cmp w9, #0x2
+ 0xfffffff0270ec7ec: b.hs 0xfffffff0270ec9d8
  0xfffffff0270ec8dc: retab
- 0xfffffff0270ec8e0: mov w9, #0x3
- 0xfffffff0270ec8e4: str x9, [sp, #0x40]
- 0xfffffff0270ec8e8: adrp x9, 0xfffffff027018000
- 0xfffffff0270ec8ec: add x9, x9, #0xe18
- 0xfffffff0270ec8f0: adrp x10, 0xfffffff027018000
- 0xfffffff0270ec8f4: add x10, x10, #0xe12
- 0xfffffff0270ec8f8: stp xzr, x9, [sp, #0x30]
- 0xfffffff0270ec8fc: stp x8, x10, [sp, #0x20]
- 0xfffffff0270ec900: adrp x8, 0xfffffff027017000
- 0xfffffff0270ec904: add x8, x8, #0xea2
- 0xfffffff0270ec908: mov w9, #0xc3
- 0xfffffff0270ec90c: adrp x10, 0xfffffff027018000
- 0xfffffff0270ec910: add x10, x10, #0x97f
- 0xfffffff0270ec914: stp x9, x8, [sp, #0x10]
- 0xfffffff0270ec918: adrp x8, 0xfffffff027018000
- 0xfffffff0270ec91c: add x8, x8, #0xdf9
- 0xfffffff0270ec920: adrp x2, 0xfffffff027017000
- 0xfffffff0270ec924: add x2, x2, #0x7c5
- 0xfffffff0270ec928: stp x8, x10, [sp]
- 0xfffffff0270ec92c: mov w0, #0x2
- 0xfffffff0270ec930: bl 0xfffffff0270f3554
  ... (33 changed ops total, truncated)
```
##### `0xfffffff0270c7c18` → `0xfffffff0270c7c18` (1063 → 1063 instrs — refs: 'addr', 't8110dart.c', 't8110dart_addr_to_te_phy')
```diff
  0xfffffff0270c8318: add x8, x8, #0x2c2
- 0xfffffff0270c831c: mov w9, #0x1ad3
+ 0xfffffff0270c831c: mov w9, #0x1b03
  0xfffffff0270c84b4: add x8, x8, #0xf05
- 0xfffffff0270c84b8: mov w9, #0xfaa
+ 0xfffffff0270c84b8: mov w9, #0xfb1
  0xfffffff0270c8514: add x8, x8, #0xf05
- 0xfffffff0270c8518: mov w9, #0xf8f
+ 0xfffffff0270c8518: mov w9, #0xf96
  0xfffffff0270c8554: add x8, x8, #0xf05
- 0xfffffff0270c8558: mov w9, #0xf94
+ 0xfffffff0270c8558: mov w9, #0xf9b
  0xfffffff0270c8594: add x8, x8, #0xf05
- 0xfffffff0270c8598: mov w9, #0xf9d
+ 0xfffffff0270c8598: mov w9, #0xfa4
  0xfffffff0270c85d4: add x8, x8, #0xf05
- 0xfffffff0270c85d8: mov w9, #0xfa6
+ 0xfffffff0270c85d8: mov w9, #0xfad
  0xfffffff0270c8648: add x8, x8, #0xf05
- 0xfffffff0270c864c: mov w9, #0xff3
+ 0xfffffff0270c864c: mov w9, #0xffa
  0xfffffff0270c86bc: add x8, x8, #0xf05
- 0xfffffff0270c86c0: mov w9, #0x101a
+ 0xfffffff0270c86c0: mov w9, #0x1021
  0xfffffff0270c871c: add x8, x8, #0xf05
- 0xfffffff0270c8720: mov w9, #0xfff
+ 0xfffffff0270c8720: mov w9, #0x1006
  0xfffffff0270c87a8: add x10, x10, #0xef9
- 0xfffffff0270c87ac: mov w11, #0x100f
+ 0xfffffff0270c87ac: mov w11, #0x1016
  0xfffffff0270c88c0: add x8, x8, #0xf05
- 0xfffffff0270c88c4: mov w9, #0xf2e
+ 0xfffffff0270c88c4: mov w9, #0xf35
  0xfffffff0270c898c: add x8, x8, #0xf0d
- 0xfffffff0270c8990: mov w9, #0xf36
+ 0xfffffff0270c8990: mov w9, #0xf3d
  0xfffffff0270c89fc: add x8, x8, #0x2c2
- 0xfffffff0270c8a00: mov w9, #0x1adf
+ 0xfffffff0270c8a00: mov w9, #0x1b0f
  0xfffffff0270c8a54: add x8, x8, #0xf05
- 0xfffffff0270c8a58: mov w9, #0xf52
+ 0xfffffff0270c8a58: mov w9, #0xf59
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270cab9c` → `0xfffffff0270cab9c` (941 → 941 instrs — refs: '/chosen', 'debug-enabled', 'dart-clock-protection')
```diff
  0xfffffff0270cb87c: retab
- 0xfffffff0270cb880: mov w8, #0xb12
+ 0xfffffff0270cb880: mov w8, #0xb19
  0xfffffff0270cb88c: adrp x10, 0xfffffff02700a000
- 0xfffffff0270cb890: add x10, x10, #0xe45
+ 0xfffffff0270cb890: add x10, x10, #0xe6b
  0xfffffff0270cb8a8: stp x0, x20, [sp, #0x20]
- 0xfffffff0270cb8ac: mov w8, #0xb17
+ 0xfffffff0270cb8ac: mov w8, #0xb1e
  0xfffffff0270cb8b4: stp x0, x21, [sp, #0x20]
- 0xfffffff0270cb8b8: mov w8, #0xb6f
+ 0xfffffff0270cb8b8: mov w8, #0xb76
  0xfffffff0270cb8c4: adrp x10, 0xfffffff02700a000
- 0xfffffff0270cb8c8: add x10, x10, #0xe45
+ 0xfffffff0270cb8c8: add x10, x10, #0xe6b
  0xfffffff0270cb8dc: bl 0xfffffff0270f3514
- 0xfffffff0270cb8e0: mov w8, #0xb1e
+ 0xfffffff0270cb8e0: mov w8, #0xb25
  0xfffffff0270cb8ec: adrp x10, 0xfffffff02700a000
- 0xfffffff0270cb8f0: add x10, x10, #0xe45
+ 0xfffffff0270cb8f0: add x10, x10, #0xe6b
  0xfffffff0270cb904: bl 0xfffffff0270f3514
- 0xfffffff0270cb908: mov w8, #0xb31
+ 0xfffffff0270cb908: mov w8, #0xb38
  0xfffffff0270cb914: adrp x10, 0xfffffff02700a000
- 0xfffffff0270cb918: add x10, x10, #0xe45
+ 0xfffffff0270cb918: add x10, x10, #0xe6b
  0xfffffff0270cb92c: bl 0xfffffff0270f3514
- 0xfffffff0270cb930: mov w8, #0x2a7
+ 0xfffffff0270cb930: mov w8, #0x2ae
  0xfffffff0270cb93c: adrp x10, 0xfffffff02700a000
- 0xfffffff0270cb940: add x10, x10, #0xe45
+ 0xfffffff0270cb940: add x10, x10, #0xe6b
  0xfffffff0270cb95c: str x8, [sp, #0x20]
- 0xfffffff0270cb960: mov w8, #0x2ae
+ 0xfffffff0270cb960: mov w8, #0x2b5
  0xfffffff0270cb96c: adrp x10, 0xfffffff02700a000
- 0xfffffff0270cb970: add x10, x10, #0xe45
+ 0xfffffff0270cb970: add x10, x10, #0xe6b
  0xfffffff0270cb9a8: b 0xfffffff0270cb620
- 0xfffffff0270cb9ac: mov w8, #0xb41
+ 0xfffffff0270cb9ac: mov w8, #0xb48
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270cba50` → `0xfffffff0270cba50` (3364 → 3364 instrs — refs: 'dart-id', 'name', 'dart-sep')
```diff
  0xfffffff0270cdde0: add x8, x8, #0x2c2
- 0xfffffff0270cdde4: mov w9, #0x1adf
+ 0xfffffff0270cdde4: mov w9, #0x1b0f
  0xfffffff0270cde1c: str x8, [sp, #0x20]
- 0xfffffff0270cde20: mov w8, #0x1a2a
+ 0xfffffff0270cde20: mov w8, #0x1a5a
  0xfffffff0270cde2c: adrp x10, 0xfffffff02700a000
- 0xfffffff0270cde30: add x10, x10, #0xe45
+ 0xfffffff0270cde30: add x10, x10, #0xe6b
  0xfffffff0270ce050: bl 0xfffffff0270f3514
- 0xfffffff0270ce054: mov w8, #0x2a7
+ 0xfffffff0270ce054: mov w8, #0x2ae
  0xfffffff0270ce060: adrp x10, 0xfffffff02700a000
- 0xfffffff0270ce064: add x10, x10, #0xe45
+ 0xfffffff0270ce064: add x10, x10, #0xe6b
  0xfffffff0270ce080: str x8, [sp, #0x20]
- 0xfffffff0270ce084: mov w8, #0x2ae
+ 0xfffffff0270ce084: mov w8, #0x2b5
  0xfffffff0270ce090: adrp x10, 0xfffffff02700a000
- 0xfffffff0270ce094: add x10, x10, #0xe45
+ 0xfffffff0270ce094: add x10, x10, #0xe6b
  0xfffffff0270ce0b4: str x8, [sp, #0x20]
- 0xfffffff0270ce0b8: mov w8, #0x637
+ 0xfffffff0270ce0b8: mov w8, #0x63e
  0xfffffff0270ce6b8: str x8, [sp, #0x20]
- 0xfffffff0270ce6bc: mov w8, #0xa06
+ 0xfffffff0270ce6bc: mov w8, #0xa0d
  0xfffffff0270ce6c8: b 0xfffffff0270cde2c
- 0xfffffff0270ce6cc: mov w8, #0xa0e
+ 0xfffffff0270ce6cc: mov w8, #0xa15
  0xfffffff0270ce6d8: adrp x10, 0xfffffff02700a000
- 0xfffffff0270ce6dc: add x10, x10, #0xe45
+ 0xfffffff0270ce6dc: add x10, x10, #0xe6b
  0xfffffff0270ce700: str x8, [sp, #0x20]
- 0xfffffff0270ce704: mov w8, #0xa10
+ 0xfffffff0270ce704: mov w8, #0xa17
  0xfffffff0270ce710: adrp x10, 0xfffffff02700a000
- 0xfffffff0270ce714: add x10, x10, #0xe45
+ 0xfffffff0270ce714: add x10, x10, #0xe6b
  0xfffffff0270ce730: stp x8, x21, [sp, #0x20]
- 0xfffffff0270ce734: mov w8, #0xa14
+ 0xfffffff0270ce734: mov w8, #0xa1b
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270dd040` → `0xfffffff0270dd040` (262 → 256 instrs — refs: 'sptm_types.c', 'shared_region_alloc', '%s(%s:%d)')
```diff
  0xfffffff0270dd074: cmp w11, #0x5
- 0xfffffff0270dd078: b.hi 0xfffffff0270dd248
+ 0xfffffff0270dd078: b.hi 0xfffffff0270dd230
  0xfffffff0270dd07c: lsr x11, x10, x9
- 0xfffffff0270dd080: tbz w11, #0x0, 0xfffffff0270dd248
+ 0xfffffff0270dd080: tbz w11, #0x0, 0xfffffff0270dd230
  0xfffffff0270dd084: mov x19, x0
- 0xfffffff0270dd088: and w11, w20, #0xff
- 0xfffffff0270dd08c: cmp w11, #0x1
- 0xfffffff0270dd090: b.ne 0xfffffff0270dd0a0
- 0xfffffff0270dd094: adrp x11, 0xfffffff027092000
- 0xfffffff0270dd098: ldrb w11, [x11, #0x1e8]
- 0xfffffff0270dd09c: tbz w11, #0x0, 0xfffffff0270dd248
  0xfffffff0270dd268: add x8, x8, #0xea2
- 0xfffffff0270dd26c: mov w9, #0xc3
+ 0xfffffff0270dd254: mov w9, #0xc2
  0xfffffff0270dd2a0: add x9, x9, #0xf33
- 0xfffffff0270dd2a4: mov w10, #0x130
+ 0xfffffff0270dd28c: mov w10, #0x12f
  0xfffffff0270dd2e8: add x10, x10, #0xe61
- 0xfffffff0270dd2ec: mov w11, #0xdc
+ 0xfffffff0270dd2d4: mov w11, #0xdb
  0xfffffff0270dd324: add x9, x9, #0xe48
- 0xfffffff0270dd328: mov w10, #0x4b8
+ 0xfffffff0270dd310: mov w10, #0x4b7
  0xfffffff0270dd374: add x9, x9, #0xe48
- 0xfffffff0270dd378: mov w10, #0x4be
+ 0xfffffff0270dd360: mov w10, #0x4bd
  0xfffffff0270dd388: add x9, x9, #0xe48
- 0xfffffff0270dd38c: mov w10, #0x4c3
+ 0xfffffff0270dd374: mov w10, #0x4c2
```
##### `0xfffffff0270e3558` → `0xfffffff0270e3540` (2132 → 2132 instrs — refs: '/Library/Caches/com.apple.xbs/D00A7475-8825-468B-815B-6D2B66', 'Could not find device tree in handoff region', '!(io_range->flags & HIB_PHYS_RANGE_FLAG_PROHIBITED)')
```diff
  0xfffffff0270e3750: adrp x0, 0xfffffff027015000
- 0xfffffff0270e3754: add x0, x0, #0xe96
+ 0xfffffff0270e373c: add x0, x0, #0xebc
  0xfffffff0270e53f0: adrp x0, 0xfffffff027015000
- 0xfffffff0270e53f4: add x0, x0, #0xe96
+ 0xfffffff0270e53dc: add x0, x0, #0xebc
  0xfffffff0270e5510: adrp x0, 0xfffffff027015000
- 0xfffffff0270e5514: add x0, x0, #0xe96
+ 0xfffffff0270e54fc: add x0, x0, #0xebc
  0xfffffff0270e5530: adrp x0, 0xfffffff027015000
- 0xfffffff0270e5534: add x0, x0, #0xe96
+ 0xfffffff0270e551c: add x0, x0, #0xebc
  0xfffffff0270e5548: adrp x0, 0xfffffff027015000
- 0xfffffff0270e554c: add x0, x0, #0xe96
+ 0xfffffff0270e5534: add x0, x0, #0xebc
  0xfffffff0270e5564: adrp x0, 0xfffffff027015000
- 0xfffffff0270e5568: add x0, x0, #0xe96
+ 0xfffffff0270e5550: add x0, x0, #0xebc
  0xfffffff0270e5584: adrp x0, 0xfffffff027015000
- 0xfffffff0270e5588: add x0, x0, #0xe96
+ 0xfffffff0270e5570: add x0, x0, #0xebc
  0xfffffff0270e559c: adrp x0, 0xfffffff027015000
- 0xfffffff0270e55a0: add x0, x0, #0xe96
+ 0xfffffff0270e5588: add x0, x0, #0xebc
  0xfffffff0270e55b8: adrp x0, 0xfffffff027015000
- 0xfffffff0270e55bc: add x0, x0, #0xe96
+ 0xfffffff0270e55a4: add x0, x0, #0xebc
  0xfffffff0270e55d0: adrp x0, 0xfffffff027015000
- 0xfffffff0270e55d4: add x0, x0, #0xe96
+ 0xfffffff0270e55bc: add x0, x0, #0xebc
  0xfffffff0270e55ec: adrp x0, 0xfffffff027015000
- 0xfffffff0270e55f0: add x0, x0, #0xe96
+ 0xfffffff0270e55d8: add x0, x0, #0xebc
  0xfffffff0270e5604: adrp x0, 0xfffffff027015000
- 0xfffffff0270e5608: add x0, x0, #0xe96
+ 0xfffffff0270e55f0: add x0, x0, #0xebc
  0xfffffff0270e561c: adrp x0, 0xfffffff027015000
- 0xfffffff0270e5620: add x0, x0, #0xe96
+ 0xfffffff0270e5608: add x0, x0, #0xebc
  0xfffffff0270e5638: adrp x0, 0xfffffff027015000
- 0xfffffff0270e563c: add x0, x0, #0xe96
+ 0xfffffff0270e5624: add x0, x0, #0xebc
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270c4760` → `0xfffffff0270c4760` (1411 → 1411 instrs — refs: 'state->power_state', 'dart_id', 't8110dart.c')
```diff
  0xfffffff0270c4804: add x9, x9, #0xf05
- 0xfffffff0270c4808: mov w10, #0x17e4
+ 0xfffffff0270c4808: mov w10, #0x1814
  0xfffffff0270c5778: str x8, [sp, #0x20]
- 0xfffffff0270c577c: mov w8, #0x1a2a
+ 0xfffffff0270c577c: mov w8, #0x1a5a
  0xfffffff0270c57f0: str x8, [sp, #0x20]
- 0xfffffff0270c57f4: mov w8, #0x224
+ 0xfffffff0270c57f4: mov w8, #0x22b
  0xfffffff0270c5800: adrp x10, 0xfffffff02700a000
- 0xfffffff0270c5804: add x10, x10, #0xe45
+ 0xfffffff0270c5804: add x10, x10, #0xe6b
  0xfffffff0270c5b60: str x8, [sp, #0x20]
- 0xfffffff0270c5b64: mov w8, #0x1453
+ 0xfffffff0270c5b64: mov w8, #0x1465
  0xfffffff0270c5b70: b 0xfffffff0270c5800
- 0xfffffff0270c5b74: mov w8, #0x1454
+ 0xfffffff0270c5b74: mov w8, #0x1466
  0xfffffff0270c5b80: adrp x10, 0xfffffff02700a000
- 0xfffffff0270c5b84: add x10, x10, #0xe45
+ 0xfffffff0270c5b84: add x10, x10, #0xe6b
  0xfffffff0270c5b98: bl 0xfffffff0270f3514
- 0xfffffff0270c5b9c: mov w8, #0x1457
+ 0xfffffff0270c5b9c: mov w8, #0x1469
  0xfffffff0270c5ba8: adrp x10, 0xfffffff02700a000
- 0xfffffff0270c5bac: add x10, x10, #0xe45
+ 0xfffffff0270c5bac: add x10, x10, #0xe6b
  0xfffffff0270c5c78: add x9, x9, #0xd11
- 0xfffffff0270c5c7c: mov w11, #0x1610
+ 0xfffffff0270c5c7c: mov w11, #0x1640
  0xfffffff0270c5ce4: add x10, x10, #0xc8f
- 0xfffffff0270c5ce8: mov w11, #0x1451
+ 0xfffffff0270c5ce8: mov w11, #0x1463
  0xfffffff0270c5d34: add x8, x8, #0xe9c
- 0xfffffff0270c5d38: mov w11, #0x17df
+ 0xfffffff0270c5d38: mov w11, #0x180f
```
##### `0xfffffff0270c995c` → `0xfffffff0270c995c` (688 → 688 instrs — refs: 'target_level', 'level', 'tte->raw')
```diff
  0xfffffff0270c9f1c: add x8, x8, #0xd44
- 0xfffffff0270c9f20: mov w9, #0xe2e
+ 0xfffffff0270c9f20: mov w9, #0xe35
  0xfffffff0270c9fa8: add x8, x8, #0xf05
- 0xfffffff0270c9fac: mov w9, #0xdaa
+ 0xfffffff0270c9fac: mov w9, #0xdb1
  0xfffffff0270ca078: add x8, x8, #0xf0d
- 0xfffffff0270ca07c: mov w9, #0xdb2
+ 0xfffffff0270ca07c: mov w9, #0xdb9
  0xfffffff0270ca090: add x8, x8, #0x2c2
- 0xfffffff0270ca094: mov w9, #0x1adf
+ 0xfffffff0270ca094: mov w9, #0x1b0f
  0xfffffff0270ca148: add x10, x10, #0xf05
- 0xfffffff0270ca14c: mov w11, #0xdcc
+ 0xfffffff0270ca14c: mov w11, #0xdd3
  0xfffffff0270ca1c8: add x10, x10, #0xf0d
- 0xfffffff0270ca1cc: mov w11, #0xdd0
+ 0xfffffff0270ca1cc: mov w11, #0xdd7
  0xfffffff0270ca224: add x10, x10, #0xf05
- 0xfffffff0270ca228: mov w11, #0xdd4
+ 0xfffffff0270ca228: mov w11, #0xddb
  0xfffffff0270ca2f0: add x8, x8, #0xd44
- 0xfffffff0270ca2f4: mov w9, #0xdec
+ 0xfffffff0270ca2f4: mov w9, #0xdf3
  0xfffffff0270ca320: add x8, x8, #0x2c2
- 0xfffffff0270ca324: mov w9, #0x1ad3
+ 0xfffffff0270ca324: mov w9, #0x1b03
  0xfffffff0270ca3a4: add x8, x8, #0xf05
- 0xfffffff0270ca3a8: mov w9, #0xe14
+ 0xfffffff0270ca3a8: mov w9, #0xe1b
  0xfffffff0270ca410: add x8, x8, #0xd11
- 0xfffffff0270ca414: mov w9, #0xdb6
+ 0xfffffff0270ca414: mov w9, #0xdbd
```
##### `0xfffffff0270c6058` → `0xfffffff0270c6058` (681 → 681 instrs — refs: 't8110dart_read_dart_reg', '%s: dart %p (%s:%u): Invalid DART instance %u', 'down')
```diff
  0xfffffff0270c6878: str x8, [sp, #0x20]
- 0xfffffff0270c687c: mov w8, #0x1a2a
+ 0xfffffff0270c687c: mov w8, #0x1a5a
  0xfffffff0270c6888: adrp x10, 0xfffffff02700a000
- 0xfffffff0270c688c: add x10, x10, #0xe45
+ 0xfffffff0270c688c: add x10, x10, #0xe6b
  0xfffffff0270c68d0: str x8, [sp, #0x20]
- 0xfffffff0270c68d4: mov w8, #0x224
+ 0xfffffff0270c68d4: mov w8, #0x22b
  0xfffffff0270c691c: str x8, [sp, #0x20]
- 0xfffffff0270c6920: mov w8, #0x146c
+ 0xfffffff0270c6920: mov w8, #0x147e
  0xfffffff0270c692c: b 0xfffffff0270c6888
- 0xfffffff0270c6930: mov w8, #0x146d
+ 0xfffffff0270c6930: mov w8, #0x147f
  0xfffffff0270c693c: adrp x10, 0xfffffff02700a000
- 0xfffffff0270c6940: add x10, x10, #0xe45
+ 0xfffffff0270c6940: add x10, x10, #0xe6b
  0xfffffff0270c6954: bl 0xfffffff0270f3514
- 0xfffffff0270c6958: mov w8, #0x1470
+ 0xfffffff0270c6958: mov w8, #0x1482
  0xfffffff0270c6964: adrp x10, 0xfffffff02700a000
- 0xfffffff0270c6968: add x10, x10, #0xe45
+ 0xfffffff0270c6968: add x10, x10, #0xe6b
  0xfffffff0270c6a74: add x10, x10, #0xc8f
- 0xfffffff0270c6a78: mov w11, #0x146a
+ 0xfffffff0270c6a78: mov w11, #0x147c
  0xfffffff0270c6ac4: add x8, x8, #0xe9c
- 0xfffffff0270c6ac8: mov w11, #0x1802
+ 0xfffffff0270c6ac8: mov w11, #0x1832
```
##### `0xfffffff0270e67cc` → `0xfffffff0270e67b4` (1877 → 1877 instrs — refs: 'key-sptm-ctrr', 'key-xnu-ctrr', 'key-exclave-original')
```diff
  0xfffffff0270e78e8: adrp x0, 0xfffffff027015000
- 0xfffffff0270e78ec: add x0, x0, #0xe96
+ 0xfffffff0270e78d4: add x0, x0, #0xebc
  0xfffffff0270e791c: adrp x0, 0xfffffff027015000
- 0xfffffff0270e7920: add x0, x0, #0xe96
+ 0xfffffff0270e7908: add x0, x0, #0xebc
  0xfffffff0270e7960: adrp x0, 0xfffffff027015000
- 0xfffffff0270e7964: add x0, x0, #0xe96
+ 0xfffffff0270e794c: add x0, x0, #0xebc
  0xfffffff0270e82a0: adrp x0, 0xfffffff027015000
- 0xfffffff0270e82a4: add x0, x0, #0xe96
+ 0xfffffff0270e828c: add x0, x0, #0xebc
  0xfffffff0270e82d4: adrp x0, 0xfffffff027015000
- 0xfffffff0270e82d8: add x0, x0, #0xe96
+ 0xfffffff0270e82c0: add x0, x0, #0xebc
  0xfffffff0270e8308: adrp x0, 0xfffffff027015000
- 0xfffffff0270e830c: add x0, x0, #0xe96
+ 0xfffffff0270e82f4: add x0, x0, #0xebc
  0xfffffff0270e833c: adrp x0, 0xfffffff027015000
- 0xfffffff0270e8340: add x0, x0, #0xe96
+ 0xfffffff0270e8328: add x0, x0, #0xebc
  0xfffffff0270e8388: adrp x0, 0xfffffff027015000
- 0xfffffff0270e838c: add x0, x0, #0xe96
+ 0xfffffff0270e8374: add x0, x0, #0xebc
  0xfffffff0270e8424: adrp x0, 0xfffffff027015000
- 0xfffffff0270e8428: add x0, x0, #0xe96
+ 0xfffffff0270e8410: add x0, x0, #0xebc
  0xfffffff0270e8500: adrp x0, 0xfffffff027015000
- 0xfffffff0270e8504: add x0, x0, #0xe96
+ 0xfffffff0270e84ec: add x0, x0, #0xebc
```
##### `0xfffffff0270ea804` → `0xfffffff0270ea7ec` (288 → 288 instrs — refs: 'sptm_last_phys', 'sptm_first_phys', 'user_root_pt')
```diff
  0xfffffff0270ea9f8: add x8, x8, #0xf8
- 0xfffffff0270ea9fc: mov w9, #0x2e4
+ 0xfffffff0270ea9e4: mov w9, #0x2e3
  0xfffffff0270eaa40: stp x8, x9, [sp, #0x20]
- 0xfffffff0270eaa44: mov w8, #0x2eb
+ 0xfffffff0270eaa2c: mov w8, #0x2ea
  0xfffffff0270eaa78: add x8, x8, #0xf8
- 0xfffffff0270eaa7c: mov w9, #0x2fb
+ 0xfffffff0270eaa64: mov w9, #0x2fa
  0xfffffff0270eaa8c: add x8, x8, #0xf8
- 0xfffffff0270eaa90: mov w9, #0x2f3
+ 0xfffffff0270eaa78: mov w9, #0x2f2
  0xfffffff0270eaaa0: add x8, x8, #0xf8
- 0xfffffff0270eaaa4: mov w9, #0x302
+ 0xfffffff0270eaa8c: mov w9, #0x301
  0xfffffff0270eab04: stp x8, x9, [sp, #0x20]
- 0xfffffff0270eab08: mov w8, #0x311
+ 0xfffffff0270eaaf0: mov w8, #0x310
  0xfffffff0270eab44: add x8, x8, #0xf8
- 0xfffffff0270eab48: mov w9, #0x316
+ 0xfffffff0270eab30: mov w9, #0x315
  0xfffffff0270eabdc: add x8, x8, #0x1c3
- 0xfffffff0270eabe0: mov w9, #0x326
+ 0xfffffff0270eabc8: mov w9, #0x325
  0xfffffff0270eac24: stp x0, x8, [sp, #0x18]
- 0xfffffff0270eac28: mov w8, #0x31f
+ 0xfffffff0270eac10: mov w8, #0x31e
```
##### `0xfffffff0270c5d6c` → `0xfffffff0270c5d6c` (80 → 80 instrs — refs: 't8110dart_set_ps_wr_dis', '/Library/Caches/com.apple.xbs/D00A7475-8825-468B-815B-6D2B66', '%s: dart %s:%s:%d: Failed to set WR_DIS bit')
```diff
  0xfffffff0270c5ddc: tbnz w8, #0x0, 0xfffffff0270c5e1c
- 0xfffffff0270c5de0: mov w8, #0x1444
+ 0xfffffff0270c5de0: mov w8, #0x1456
  0xfffffff0270c5dec: adrp x10, 0xfffffff02700a000
- 0xfffffff0270c5df0: add x10, x10, #0xe45
+ 0xfffffff0270c5df0: add x10, x10, #0xe6b
  0xfffffff0270c5e2c: add x11, x8, #0xca1
- 0xfffffff0270c5e30: mov w8, #0x1430
+ 0xfffffff0270c5e30: mov w8, #0x1442
  0xfffffff0270c5e3c: adrp x10, 0xfffffff02700a000
- 0xfffffff0270c5e40: add x10, x10, #0xe45
+ 0xfffffff0270c5e40: add x10, x10, #0xe6b
  0xfffffff0270c5e58: bl 0xfffffff0270f3514
- 0xfffffff0270c5e5c: mov w8, #0x1431
+ 0xfffffff0270c5e5c: mov w8, #0x1443
  0xfffffff0270c5e68: adrp x10, 0xfffffff02700a000
- 0xfffffff0270c5e6c: add x10, x10, #0xe45
+ 0xfffffff0270c5e6c: add x10, x10, #0xe6b
  0xfffffff0270c5e80: bl 0xfffffff0270f3514
- 0xfffffff0270c5e84: mov w8, #0x1446
+ 0xfffffff0270c5e84: mov w8, #0x1458
  0xfffffff0270c5e90: adrp x10, 0xfffffff02700a000
- 0xfffffff0270c5e94: add x10, x10, #0xe45
+ 0xfffffff0270c5e94: add x10, x10, #0xe6b
```
##### `0xfffffff0270c6afc` → `0xfffffff0270c6afc` (575 → 575 instrs — refs: 'pte->raw', 'cur_dva', 'sid')
```diff
  0xfffffff0270c6e1c: add x8, x8, #0xf05
- 0xfffffff0270c6e20: mov w10, #0x10a0
+ 0xfffffff0270c6e20: mov w10, #0x10a7
  0xfffffff0270c6fc0: add x9, x9, #0xf05
- 0xfffffff0270c6fc4: mov w10, #0x10ab
+ 0xfffffff0270c6fc4: mov w10, #0x10b2
  0xfffffff0270c704c: add x10, x10, #0xef9
- 0xfffffff0270c7050: mov w11, #0x10b7
+ 0xfffffff0270c7050: mov w11, #0x10be
  0xfffffff0270c70c8: add x8, x8, #0xf05
- 0xfffffff0270c70cc: mov w9, #0x1061
+ 0xfffffff0270c70cc: mov w9, #0x1068
  0xfffffff0270c7190: add x8, x8, #0xf0d
- 0xfffffff0270c7194: mov w9, #0x1069
+ 0xfffffff0270c7194: mov w9, #0x1070
  0xfffffff0270c728c: add x8, x8, #0xf05
- 0xfffffff0270c7290: mov w9, #0x1083
+ 0xfffffff0270c7290: mov w9, #0x108a
  0xfffffff0270c72d0: add x8, x8, #0x2c2
- 0xfffffff0270c72d4: mov w9, #0x1adf
+ 0xfffffff0270c72d4: mov w9, #0x1b0f
  0xfffffff0270c73d8: add x8, x8, #0xd11
- 0xfffffff0270c73dc: mov w9, #0x1073
+ 0xfffffff0270c73dc: mov w9, #0x107a
```
##### `0xfffffff0270c8cb4` → `0xfffffff0270c8cb4` (568 → 568 instrs — refs: 'target_level', 'level', 'ttes[level]->raw')
```diff
  0xfffffff0270c9218: add x10, x10, #0xef9
- 0xfffffff0270c921c: mov w11, #0xe9a
+ 0xfffffff0270c921c: mov w11, #0xea1
  0xfffffff0270c92a0: add x8, x8, #0xf05
- 0xfffffff0270c92a4: mov w9, #0xe6f
+ 0xfffffff0270c92a4: mov w9, #0xe76
  0xfffffff0270c9368: add x8, x8, #0xf0d
- 0xfffffff0270c936c: mov w9, #0xe77
+ 0xfffffff0270c936c: mov w9, #0xe7e
  0xfffffff0270c9444: add x11, x11, #0xf05
- 0xfffffff0270c9448: mov w12, #0xeb9
+ 0xfffffff0270c9448: mov w12, #0xec0
  0xfffffff0270c9504: add x8, x8, #0x2c2
- 0xfffffff0270c9508: mov w9, #0x1adf
+ 0xfffffff0270c9508: mov w9, #0x1b0f
  0xfffffff0270c9570: add x8, x8, #0xd11
- 0xfffffff0270c9574: mov w9, #0xe7b
+ 0xfffffff0270c9574: mov w9, #0xe82
```
##### `0xfffffff0270ca908` → `0xfffffff0270ca908` (165 → 165 instrs — refs: 't8110dart.c', 't8110dart_retype_in', '%s(%s:%d) - new_type(%s)\n')
```diff
  0xfffffff0270caa40: ldr x8, [x8, w1, uxtw #3]
- 0xfffffff0270caa44: mov w9, #0x23f
+ 0xfffffff0270caa44: mov w9, #0x246
  0xfffffff0270caa84: add x10, x10, #0xf05
- 0xfffffff0270caa88: mov w11, #0x248
+ 0xfffffff0270caa88: mov w11, #0x24f
  0xfffffff0270caad0: add x9, x9, #0xf05
- 0xfffffff0270caad4: mov w10, #0x258
+ 0xfffffff0270caad4: mov w10, #0x25f
  0xfffffff0270cab28: add x10, x10, #0xf05
- 0xfffffff0270cab2c: mov w11, #0x25f
+ 0xfffffff0270cab2c: mov w11, #0x266
  0xfffffff0270cab60: add x11, x8, #0xf2f
- 0xfffffff0270cab64: mov w8, #0x26f
+ 0xfffffff0270cab64: mov w8, #0x276
  0xfffffff0270cab70: adrp x10, 0xfffffff02700a000
- 0xfffffff0270cab74: add x10, x10, #0xe45
+ 0xfffffff0270cab74: add x10, x10, #0xe6b
```
##### `0xfffffff0270d83f4` → `0xfffffff0270d83f4` (3344 → 3344 instrs — refs: '/', '/defaults', 'pmap-io-ranges')
```diff
  0xfffffff0270d9dc8: adrp x0, 0xfffffff027007000
- 0xfffffff0270d9dcc: add x0, x0, #0x9aa
+ 0xfffffff0270d9dcc: add x0, x0, #0x9aa
  0xfffffff0270da274: adrp x0, 0xfffffff027007000
- 0xfffffff0270da278: add x0, x0, #0x9aa
+ 0xfffffff0270da278: add x0, x0, #0x9aa
  0xfffffff0270db78c: adrp x0, 0xfffffff027007000
- 0xfffffff0270db790: add x0, x0, #0x9aa
+ 0xfffffff0270db790: add x0, x0, #0x9aa
  0xfffffff0270db7a8: adrp x0, 0xfffffff027007000
- 0xfffffff0270db7ac: add x0, x0, #0x9aa
+ 0xfffffff0270db7ac: add x0, x0, #0x9aa
  0xfffffff0270db7c4: adrp x0, 0xfffffff027007000
- 0xfffffff0270db7c8: add x0, x0, #0x9aa
+ 0xfffffff0270db7c8: add x0, x0, #0x9aa
  0xfffffff0270db818: adrp x0, 0xfffffff027007000
- 0xfffffff0270db81c: add x0, x0, #0x9aa
+ 0xfffffff0270db81c: add x0, x0, #0x9aa
```
##### `0xfffffff0270ed6d8` → `0xfffffff0270ed6ac` (178 → 178 instrs — refs: 'SPTM_KERNEL_ROOT_TABLE', 'max_page_count', 'page_count')
```diff
  0xfffffff0270ed798: stp x22, x8, [sp, #0x18]
- 0xfffffff0270ed79c: mov w8, #0x407
+ 0xfffffff0270ed770: mov w8, #0x406
  0xfffffff0270ed7e0: add x8, x8, #0xed0
- 0xfffffff0270ed7e4: mov w9, #0x3ab
+ 0xfffffff0270ed7b8: mov w9, #0x3aa
  0xfffffff0270ed858: add x8, x8, #0xf10
- 0xfffffff0270ed85c: mov w9, #0x3e8
+ 0xfffffff0270ed830: mov w9, #0x3e7
  0xfffffff0270ed8ac: add x8, x8, #0xf10
- 0xfffffff0270ed8b0: mov w9, #0x3ef
+ 0xfffffff0270ed884: mov w9, #0x3ee
  0xfffffff0270ed900: add x8, x8, #0xf10
- 0xfffffff0270ed904: mov w9, #0x3f6
+ 0xfffffff0270ed8d8: mov w9, #0x3f5
  0xfffffff0270ed958: stp x23, x21, [sp, #0x18]
- 0xfffffff0270ed95c: mov w8, #0x40f
+ 0xfffffff0270ed930: mov w8, #0x40e
```
##### `0xfffffff0270b1bdc` → `0xfffffff0270b1bdc` (271 → 271 instrs — refs: 'sptm_slide_region', '%s: Number of supported PAPT ranges has been exhausted', 'bootstrap_stage_enforce_before')
```diff
  0xfffffff0270b1e9c: add x8, x8, #0xaed
- 0xfffffff0270b1ea0: mov w9, #0x5ed
+ 0xfffffff0270b1ea0: mov w9, #0x5ec
  0xfffffff0270b1ebc: add x8, x8, #0xaed
- 0xfffffff0270b1ec0: mov w9, #0x5f2
+ 0xfffffff0270b1ec0: mov w9, #0x5f1
  0xfffffff0270b1edc: add x8, x8, #0xaed
- 0xfffffff0270b1ee0: mov w9, #0x5fa
+ 0xfffffff0270b1ee0: mov w9, #0x5f9
  0xfffffff0270b1efc: add x8, x8, #0xaed
- 0xfffffff0270b1f00: mov w9, #0x603
+ 0xfffffff0270b1f00: mov w9, #0x602
  0xfffffff0270b1f44: add x8, x8, #0xed0
- 0xfffffff0270b1f48: mov w9, #0x3ab
+ 0xfffffff0270b1f48: mov w9, #0x3aa
```
##### `0xfffffff0270c9594` → `0xfffffff0270c9594` (242 → 242 instrs — refs: 't8110dart_verify_sid_config', '%s: dart %p (%s:%u): DART instance %u: SID_CONFIG[%u] 0x%08x', 't8110dart_write_dart_reg')
```diff
  0xfffffff0270c9800: add x11, x8, #0xffb
- 0xfffffff0270c9804: mov w8, #0xbf3
+ 0xfffffff0270c9804: mov w8, #0xbfa
  0xfffffff0270c9810: adrp x10, 0xfffffff02700a000
- 0xfffffff0270c9814: add x10, x10, #0xe45
+ 0xfffffff0270c9814: add x10, x10, #0xe6b
  0xfffffff0270c983c: add x9, x9, #0x2c2
- 0xfffffff0270c9840: mov w10, #0x1ad3
+ 0xfffffff0270c9840: mov w10, #0x1b03
  0xfffffff0270c98e8: add x8, x8, #0xe9c
- 0xfffffff0270c98ec: mov w11, #0xbfd
+ 0xfffffff0270c98ec: mov w11, #0xc04
  0xfffffff0270c9924: add x8, x8, #0xffb
- 0xfffffff0270c9928: mov w9, #0xc24
+ 0xfffffff0270c9928: mov w9, #0xc2b
```
##### `0xfffffff0270c27b0` → `0xfffffff0270c27b0` (281 → 281 instrs — refs: 't8110dart_verify_sid_shadow_config', '%s: dart %p (%s:%u): DART instance %u: TTBR[%u] 0x%08x does ', 'state')
```diff
  0xfffffff0270c29b8: add x8, x8, #0xffb
- 0xfffffff0270c29bc: mov w9, #0x1719
+ 0xfffffff0270c29bc: mov w9, #0x1749
  0xfffffff0270c2a74: add x8, x8, #0xf05
- 0xfffffff0270c2a78: mov w9, #0x19f3
+ 0xfffffff0270c2a78: mov w9, #0x1a23
  0xfffffff0270c2b90: add x9, x9, #0xf0d
- 0xfffffff0270c2b94: mov w11, #0x19fb
+ 0xfffffff0270c2b94: mov w11, #0x1a2b
  0xfffffff0270c2bdc: add x8, x8, #0xe9c
- 0xfffffff0270c2be0: mov w11, #0x19ee
+ 0xfffffff0270c2be0: mov w11, #0x1a1e
```
##### `0xfffffff0270c77c4` → `0xfffffff0270c77c4` (241 → 241 instrs — refs: 't8110dart_invalidate_tlb_by_dva', 'state', 't8110dart_invalidate_tlb')
```diff
  0xfffffff0270c79e0: add x11, x8, #0xffb
- 0xfffffff0270c79e4: mov w8, #0xd40
+ 0xfffffff0270c79e4: mov w8, #0xd47
  0xfffffff0270c79f0: adrp x10, 0xfffffff02700a000
- 0xfffffff0270c79f4: add x10, x10, #0xe45
+ 0xfffffff0270c79f4: add x10, x10, #0xe6b
  0xfffffff0270c7b14: add x8, x8, #0xe9c
- 0xfffffff0270c7b18: mov w11, #0xce2
+ 0xfffffff0270c7b18: mov w11, #0xce9
  0xfffffff0270c7b50: add x8, x8, #0xe9c
- 0xfffffff0270c7b54: mov w11, #0xd0e
+ 0xfffffff0270c7b54: mov w11, #0xd15
```
##### `0xfffffff0270ceee0` → `0xfffffff0270ceee0` (41 → 41 instrs — refs: 'state', 'dart_assert_prop_size', '/Library/Caches/com.apple.xbs/D00A7475-8825-468B-815B-6D2B66')
```diff
  0xfffffff0270cef0c: add x11, x8, #0xffb
- 0xfffffff0270cef10: mov w8, #0x2f1
+ 0xfffffff0270cef10: mov w8, #0x2f8
  0xfffffff0270cef1c: adrp x10, 0xfffffff02700a000
- 0xfffffff0270cef20: add x10, x10, #0xe45
+ 0xfffffff0270cef20: add x10, x10, #0xe6b
  0xfffffff0270cef58: stp x0, x8, [sp, #0x20]
- 0xfffffff0270cef5c: mov w8, #0x2f4
+ 0xfffffff0270cef5c: mov w8, #0x2fb
  0xfffffff0270cef68: adrp x10, 0xfffffff02700a000
- 0xfffffff0270cef6c: add x10, x10, #0xe45
+ 0xfffffff0270cef6c: add x10, x10, #0xe6b
```
##### `0xfffffff0270cf0b0` → `0xfffffff0270cf0b0` (720 → 720 instrs — refs: 'apf-bypass', '%s-%d', 'vm-base')
```diff
  0xfffffff0270cf8cc: stp x9, x8, [sp, #0x20]
- 0xfffffff0270cf8d0: mov w8, #0x32a
+ 0xfffffff0270cf8d0: mov w8, #0x331
  0xfffffff0270cf8dc: adrp x10, 0xfffffff02700a000
- 0xfffffff0270cf8e0: add x10, x10, #0xe45
+ 0xfffffff0270cf8e0: add x10, x10, #0xe6b
  0xfffffff0270cfa6c: add x8, x8, #0x2c2
- 0xfffffff0270cfa70: mov w9, #0x1ad3
+ 0xfffffff0270cfa70: mov w9, #0x1b03
  0xfffffff0270cfb0c: add x8, x8, #0x2c2
- 0xfffffff0270cfb10: mov w9, #0x1adf
+ 0xfffffff0270cfb10: mov w9, #0x1b0f
```
##### `0xfffffff0270ea2dc` → `0xfffffff0270ea2c4` (136 → 136 instrs — refs: 'sptm_last_phys', 'sptm_first_phys', 'root_pt')
```diff
  0xfffffff0270ea3d8: add x8, x8, #0x9f3
- 0xfffffff0270ea3dc: mov w9, #0x359
+ 0xfffffff0270ea3c4: mov w9, #0x358
  0xfffffff0270ea420: stp x8, x9, [sp, #0x20]
- 0xfffffff0270ea424: mov w8, #0x362
+ 0xfffffff0270ea40c: mov w8, #0x361
  0xfffffff0270ea46c: add x8, x8, #0x9f3
- 0xfffffff0270ea470: mov w9, #0x372
+ 0xfffffff0270ea458: mov w9, #0x371
  0xfffffff0270ea4b4: stp x19, x8, [sp, #0x18]
- 0xfffffff0270ea4b8: mov w8, #0x379
+ 0xfffffff0270ea4a0: mov w8, #0x378
```
##### `0xfffffff0270ea4fc` → `0xfffffff0270ea4e4` (157 → 157 instrs — refs: 'SPTM_KERNEL_ROOT_TABLE', 'sptm_validation.h', 'validate_aligned_vaddr')
```diff
  0xfffffff0270ea5d4: stp x8, x20, [sp, #0x20]
- 0xfffffff0270ea5d8: mov w8, #0x202
+ 0xfffffff0270ea5c0: mov w8, #0x201
  0xfffffff0270ea684: add x10, x10, #0x97f
- 0xfffffff0270ea688: mov w11, #0x1e2
+ 0xfffffff0270ea670: mov w11, #0x1e1
  0xfffffff0270ea6d0: add x8, x8, #0xc6e
- 0xfffffff0270ea6d4: mov w9, #0x1f0
+ 0xfffffff0270ea6bc: mov w9, #0x1ef
  0xfffffff0270ea724: stp x21, x20, [sp, #0x20]
- 0xfffffff0270ea728: mov w8, #0x20a
+ 0xfffffff0270ea710: mov w8, #0x209
```
##### `0xfffffff0270eac84` → `0xfffffff0270eac6c` (105 → 105 instrs — refs: 'shared_root_pt', 'sptm_validation.h', 'acquire_shared_root_pt')
```diff
  0xfffffff0270ead00: add x8, x8, #0x5
- 0xfffffff0270ead04: mov w9, #0x2a2
+ 0xfffffff0270eacec: mov w9, #0x2a1
  0xfffffff0270ead54: add x8, x8, #0x5
- 0xfffffff0270ead58: mov w9, #0x2a8
+ 0xfffffff0270ead40: mov w9, #0x2a7
  0xfffffff0270ead9c: stp x8, x9, [sp, #0x20]
- 0xfffffff0270eada0: mov w8, #0x2b1
+ 0xfffffff0270ead88: mov w8, #0x2b0
  0xfffffff0270eade0: stp x0, x8, [sp, #0x18]
- 0xfffffff0270eade4: mov w8, #0x2b7
+ 0xfffffff0270eadcc: mov w8, #0x2b6
```
##### `0xfffffff0270eae28` → `0xfffffff0270eae10` (734 → 734 instrs — refs: 'crt_mapcnt_inc', 'release_shared_root_pt', 'release_root_pt')
```diff
  0xfffffff0270eb2f8: str x9, [sp, #0x30]
- 0xfffffff0270eb2fc: mov w9, #0x19a
+ 0xfffffff0270eb2e4: mov w9, #0x199
  0xfffffff0270eb344: add x8, x8, #0xc6e
- 0xfffffff0270eb348: mov w9, #0x24e
+ 0xfffffff0270eb330: mov w9, #0x24d
  0xfffffff0270eb3f4: add x8, x8, #0xc6e
- 0xfffffff0270eb3f8: mov w9, #0x25d
+ 0xfffffff0270eb3e0: mov w9, #0x25c
  0xfffffff0270eb414: add x8, x8, #0xc6e
- 0xfffffff0270eb418: mov w9, #0x262
+ 0xfffffff0270eb400: mov w9, #0x261
```
##### `0xfffffff0270ecbb0` → `0xfffffff0270ecb84` (106 → 106 instrs — refs: 'surt_frame', 'sptm_validation.h', 'acquire_surt_frame')
```diff
  0xfffffff0270ecc30: add x8, x8, #0xd37
- 0xfffffff0270ecc34: mov w9, #0x62b
+ 0xfffffff0270ecc08: mov w9, #0x62a
  0xfffffff0270ecc84: add x8, x8, #0xd37
- 0xfffffff0270ecc88: mov w9, #0x631
+ 0xfffffff0270ecc5c: mov w9, #0x630
  0xfffffff0270ecccc: stp x9, x10, [sp, #0x20]
- 0xfffffff0270eccd0: mov w9, #0x63a
+ 0xfffffff0270ecca4: mov w9, #0x639
  0xfffffff0270ecd10: stp x0, x8, [sp, #0x18]
- 0xfffffff0270ecd14: mov w8, #0x640
+ 0xfffffff0270ecce8: mov w8, #0x63f
```
##### `0xfffffff0270f14dc` → `0xfffffff0270f14b0` (105 → 105 instrs — refs: 'stage2_root_pt', 'sptm_validation.h', 'acquire_stage2_root_pt')
```diff
  0xfffffff0270f1558: add x8, x8, #0x2fe
- 0xfffffff0270f155c: mov w9, #0x276
+ 0xfffffff0270f1530: mov w9, #0x275
  0xfffffff0270f15ac: add x8, x8, #0x2fe
- 0xfffffff0270f15b0: mov w9, #0x27c
+ 0xfffffff0270f1584: mov w9, #0x27b
  0xfffffff0270f15f4: stp x8, x9, [sp, #0x20]
- 0xfffffff0270f15f8: mov w8, #0x285
+ 0xfffffff0270f15cc: mov w8, #0x284
  0xfffffff0270f1638: stp x0, x8, [sp, #0x18]
- 0xfffffff0270f163c: mov w8, #0x28b
+ 0xfffffff0270f1610: mov w8, #0x28a
```
##### `0xfffffff0270b76f4` → `0xfffffff0270b76f4` (67 → 67 instrs — refs: 'chosen/hibernation', '/Library/Caches/com.apple.xbs/D00A7475-8825-468B-815B-6D2B66', 'chosen/hibernation node not found in DT for key')
```diff
  0xfffffff0270b773c: adrp x0, 0xfffffff027007000
- 0xfffffff0270b7740: add x0, x0, #0x9aa
+ 0xfffffff0270b7740: add x0, x0, #0x9aa
  0xfffffff0270b779c: adrp x0, 0xfffffff027007000
- 0xfffffff0270b77a0: add x0, x0, #0x9aa
+ 0xfffffff0270b77a0: add x0, x0, #0x9aa
  0xfffffff0270b77c4: adrp x0, 0xfffffff027007000
- 0xfffffff0270b77c8: add x0, x0, #0x9aa
+ 0xfffffff0270b77c8: add x0, x0, #0x9aa
```
##### `0xfffffff0270c1708` → `0xfffffff0270c1708` (157 → 157 instrs — refs: 't8110dart_write_dart_reg', '%s: dart %p (%s:%u): Invalid DART instance %u', 'dart_id')
```diff
  0xfffffff0270c1880: add x9, x9, #0xf05
- 0xfffffff0270c1884: mov w10, #0x189a
+ 0xfffffff0270c1884: mov w10, #0x18ca
  0xfffffff0270c18cc: add x9, x9, #0xf05
- 0xfffffff0270c18d0: mov w10, #0x189f
+ 0xfffffff0270c18d0: mov w10, #0x18cf
  0xfffffff0270c1944: add x9, x9, #0xe9c
- 0xfffffff0270c1948: mov w11, #0x1897
+ 0xfffffff0270c1948: mov w11, #0x18c7
```
##### `0xfffffff0270c2d04` → `0xfffffff0270c2d04` (252 → 252 instrs — refs: 't8110dart_write_dart_reg', 't8110dart_read_dart_reg', '%s: dart %p (%s:%u): Invalid DART instance %u')
```diff
  0xfffffff0270c2f4c: add x9, x9, #0xf05
- 0xfffffff0270c2f50: mov w10, #0x19d2
+ 0xfffffff0270c2f50: mov w10, #0x1a02
  0xfffffff0270c3048: add x8, x8, #0xf0d
- 0xfffffff0270c304c: mov w11, #0x19da
+ 0xfffffff0270c304c: mov w11, #0x1a0a
  0xfffffff0270c30bc: add x8, x8, #0xe9c
- 0xfffffff0270c30c0: mov w11, #0x19cd
+ 0xfffffff0270c30c0: mov w11, #0x19fd
```
##### `0xfffffff0270c73f8` → `0xfffffff0270c73f8` (243 → 243 instrs — refs: 'level', 'tte->raw', 't8110dart.c')
```diff
  0xfffffff0270c76bc: add x8, x8, #0xd44
- 0xfffffff0270c76c0: mov w9, #0xf0c
+ 0xfffffff0270c76c0: mov w9, #0xf13
  0xfffffff0270c76f4: add x11, x8, #0xffb
- 0xfffffff0270c76f8: mov w8, #0xefb
+ 0xfffffff0270c76f8: mov w8, #0xf02
  0xfffffff0270c7704: adrp x10, 0xfffffff02700a000
- 0xfffffff0270c7708: add x10, x10, #0xe45
+ 0xfffffff0270c7708: add x10, x10, #0xe6b
```
##### `0xfffffff0270e176c` → `0xfffffff0270e1754` (195 → 195 instrs — refs: 'table_id', 'sptm_validation.h', 'validate_sptm_dispatch_table_id')
```diff
  0xfffffff0270e18d8: add x9, x9, #0xf6c
- 0xfffffff0270e18dc: mov w10, #0x542
+ 0xfffffff0270e18c4: mov w10, #0x541
  0xfffffff0270e19e8: add x8, x8, #0xf54
- 0xfffffff0270e19ec: mov w9, #0x574
+ 0xfffffff0270e19d4: mov w9, #0x573
  0xfffffff0270e1a2c: add x8, x8, #0xf54
- 0xfffffff0270e1a30: mov w9, #0x585
+ 0xfffffff0270e1a18: mov w9, #0x584
```
##### `0xfffffff0270e1ca8` → `0xfffffff0270e1c90` (369 → 369 instrs — refs: 'dispatch.c', 'dispatch_state_machine', '%s(%s:%d) - txm_stack(%#llx), phys_type(%u), domain(%s), tab')
```diff
  0xfffffff0270e208c: add x8, x8, #0xf54
- 0xfffffff0270e2090: mov w9, #0xfa
+ 0xfffffff0270e2078: mov w9, #0xf9
  0xfffffff0270e2104: add x8, x8, #0xf54
- 0xfffffff0270e2108: mov w9, #0xff
+ 0xfffffff0270e20f0: mov w9, #0xfe
  0xfffffff0270e225c: mov w17, #0xd7e1
- 0xfffffff0270e2260: adr x30, 0xfffffff0270e2268
+ 0xfffffff0270e2248: adr x30, 0xfffffff0270e2250
```
##### `0xfffffff0270e3094` → `0xfffffff0270e307c` (23 → 23 instrs)
```diff
  0xfffffff0270e30ac: mov x1, #0x0
- 0xfffffff0270e30b0: adr x30, 0xfffffff0270e30b8
+ 0xfffffff0270e3098: adr x30, 0xfffffff0270e30a0
  0xfffffff0270e30c4: mov x1, #0x0
- 0xfffffff0270e30c8: adr x30, 0xfffffff0270e30d0
+ 0xfffffff0270e30b0: adr x30, 0xfffffff0270e30b8
  0xfffffff0270e30e0: mov x1, #0x0
- 0xfffffff0270e30e4: adr x30, 0xfffffff0270e30ec
+ 0xfffffff0270e30cc: adr x30, 0xfffffff0270e30d4
```
##### `0xfffffff0270e97d4` → `0xfffffff0270e97bc` (706 → 706 instrs — refs: 'page_paddr', 'sptm.c', 'sptm_map_page')
```diff
  0xfffffff0270e9ebc: add x8, x8, #0xc6e
- 0xfffffff0270e9ec0: mov w9, #0x225
+ 0xfffffff0270e9ea8: mov w9, #0x224
  0xfffffff0270e9edc: add x8, x8, #0xc6e
- 0xfffffff0270e9ee0: mov w9, #0x22a
+ 0xfffffff0270e9ec8: mov w9, #0x229
  0xfffffff0270e9efc: add x8, x8, #0xc6e
- 0xfffffff0270e9f00: mov w9, #0x22f
+ 0xfffffff0270e9ee8: mov w9, #0x22e
```
##### `0xfffffff0270b83b0` → `0xfffffff0270b83b0` (378 → 378 instrs — refs: '/Library/Caches/com.apple.xbs/D00A7475-8825-468B-815B-6D2B66', 'key is all-zero', 'key not found in DT')
```diff
  0xfffffff0270b8410: adrp x0, 0xfffffff027007000
- 0xfffffff0270b8414: add x0, x0, #0x9aa
+ 0xfffffff0270b8414: add x0, x0, #0x9aa
  0xfffffff0270b8980: adrp x0, 0xfffffff027007000
- 0xfffffff0270b8984: add x0, x0, #0x9aa
+ 0xfffffff0270b8984: add x0, x0, #0x9aa
```
##### `0xfffffff0270c13b8` → `0xfffffff0270c13b8` (147 → 147 instrs — refs: 't8110dart_read_dart_reg', '%s: dart %p (%s:%u): Invalid DART instance %u', 'state')
```diff
  0xfffffff0270c1524: add x11, x8, #0xffb
- 0xfffffff0270c1528: mov w8, #0xc52
+ 0xfffffff0270c1528: mov w8, #0xc59
  0xfffffff0270c1534: adrp x10, 0xfffffff02700a000
- 0xfffffff0270c1538: add x10, x10, #0xe45
+ 0xfffffff0270c1538: add x10, x10, #0xe6b
```
##### `0xfffffff0270c1668` → `0xfffffff0270c1668` (40 → 40 instrs — refs: 'state', 't8110dart_write_dart_reg', '/Library/Caches/com.apple.xbs/D00A7475-8825-468B-815B-6D2B66')
```diff
  0xfffffff0270c16b0: add x11, x8, #0xffb
- 0xfffffff0270c16b4: mov w8, #0x1a36
+ 0xfffffff0270c16b4: mov w8, #0x1a66
  0xfffffff0270c16c0: adrp x10, 0xfffffff02700a000
- 0xfffffff0270c16c4: add x10, x10, #0xe45
+ 0xfffffff0270c16c4: add x10, x10, #0xe6b
```
</details>
