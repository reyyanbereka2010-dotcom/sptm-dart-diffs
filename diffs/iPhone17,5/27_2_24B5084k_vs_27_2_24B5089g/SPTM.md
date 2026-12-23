# SPTM High-Level Diff: 27.2 beta (24B5084k) → 27.2 beta 2 (24B5089g)

| Property | Old | New |
| :--- | :--- | :--- |
| **Binary Name** | `sptm.t8140.release` | `sptm.t8140.release` |
| **UUID** | `81950961-8126-3C2A-9E6B-1B82A838A9A0` | `52F1BAF9-659D-3C08-9E02-AEF3EED8ABBC` |
| **File Size** | `1,196,064` B | `1,196,064` B |
| **Semantic Strings** | `2538` | `2539` (+2 / -1) |

## Segment & Section Deltas

| Section | Old Size | New Size | Delta |
| :--- | ---: | ---: | ---: |
| `__TEXT.__cstring` | `0x15859` (88153) | `0x1587f` (88191) | `+38` |
| `__TEXT.__const` | `0xa74` (2676) | `0xa74` (2676) | `0` |
| `__TEXT.__binname` | `0x40` (64) | `0x40` (64) | `0` |
| `__TEXT.__chain_starts` | `0x14` (20) | `0x14` (20) | `0` |
| `__DATA_CONST.__const` | `0x7bf8` (31736) | `0x7c00` (31744) | `+8` |
| `__LATE_CONST.__late_const` | `0x70870` (460912) | `0x70870` (460912) | `0` |
| `__TEXT_EXEC.__text` | `0x5fa5c` (391772) | `0x5fa30` (391728) | `-44` |
| `__TEXT_EXEC.__exc` | `0x2000` (8192) | `0x2000` (8192) | `0` |
| `__LAST.__pinst` | `0xc` (12) | `0xc` (12) | `0` |
| `__DATA.__data` | `0xf` (15) | `0xf` (15) | `0` |
| `__DATA.__auth_ptr` | `0x18` (24) | `0x18` (24) | `0` |
| `__DATA.__bss` | `0x60a8` (24744) | `0x60a8` (24744) | `0` |
| `__DATA.__common` | `0x8a88` (35464) | `0x8a88` (35464) | `0` |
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

- **Functions**: `587` → `587` (`identical=485`, `changed=102`, `added=0`, `removed=0`)

#### Changed Functions

| Old VA | New VA | Instrs (Old → New) | Changed Ops | Referenced Strings |
| :--- | :--- | :---: | ---: | :--- |
| `0xfffffff0270f0954` | `0xfffffff0270f093c` | `325 → 320` | `33` | `surt_index`, `sptm_validation.h`, `validate_surt_index`, `%s(%s:%d) - %s(%#llx)\n`, +23 more |
| `0xfffffff0270ca96c` | `0xfffffff0270ca96c` | `1067 → 1067` | `14` | `addr`, `t8110dart.c`, `t8110dart_addr_to_te_phy`, `%s(%s:%d) - %s(%#llx)\n`, +44 more |
| `0xfffffff0270cd9b0` | `0xfffffff0270cd9b0` | `941 → 941` | `14` | `/chosen`, `debug-enabled`, `dart-clock-protection`, `dart-ps-wr-dis-entries`, +19 more |
| `0xfffffff0270ce864` | `0xfffffff0270ce864` | `3364 → 3364` | `14` | `dart-id`, `name`, `dart-sep`, `txm-secure-channel-base`, +166 more |
| `0xfffffff0270e061c` | `0xfffffff0270e061c` | `265 → 259` | `14` | `sptm_types.c`, `shared_region_alloc`, `%s(%s:%d)`, `supported_geometries[stage]`, +19 more |
| `0xfffffff0270e759c` | `0xfffffff0270e7584` | `2132 → 2132` | `14` | `/Library/Caches/com.apple.xbs/D00A7475-8825-468B-815B-6D2B663EB9…`, `Could not find device tree in handoff region`, `!(io_range->flags & HIB_PHYS_RANGE_FLAG_PROHIBITED)`, `chosen/memory-map`, +54 more |
| `0xfffffff0270c6da4` | `0xfffffff0270c6da4` | `1636 → 1636` | `12` | `state->power_state`, `dart_id`, `t8110dart.c`, `sptm_t8110dart_powerup`, +63 more |
| `0xfffffff0270cc72c` | `0xfffffff0270cc72c` | `705 → 705` | `11` | `target_level`, `level`, `tte->raw`, `t8110dart.c`, +28 more |
| `0xfffffff0270c8cb0` | `0xfffffff0270c8cb0` | `730 → 730` | `10` | `t8110dart_read_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `down`, `sptm_t8110dart_disable_clock_protection`, +34 more |
| `0xfffffff0270ea810` | `0xfffffff0270ea7f8` | `1865 → 1865` | `9` | `key-sptm-ctrr`, `key-xnu-ctrr`, `key-exclave-original`, `key-exclave`, +36 more |
| `0xfffffff0270eeab8` | `0xfffffff0270eeaa0` | `288 → 288` | `9` | `sptm_last_phys`, `sptm_first_phys`, `user_root_pt`, `sptm_validation.h`, +13 more |
| `0xfffffff0270c8834` | `0xfffffff0270c8834` | `97 → 97` | `8` | `t8110dart_set_ps_wr_dis`, `/Library/Caches/com.apple.xbs/D00A7475-8825-468B-815B-6D2B663EB9…`, `%s: dart %s:%s:%d: Failed to set WR_DIS bit`, `dart_ps_wr_dis_map`, +6 more |
| `0xfffffff0270c9818` | `0xfffffff0270c9818` | `581 → 581` | `8` | `pte->raw`, `cur_dva`, `sid`, `dart_id`, +27 more |
| `0xfffffff0270cba18` | `0xfffffff0270cba18` | `572 → 572` | `6` | `target_level`, `level`, `ttes[level]->raw`, `t8110dart.c`, +23 more |
| `0xfffffff0270cd71c` | `0xfffffff0270cd71c` | `165 → 165` | `6` | `t8110dart.c`, `t8110dart_retype_in`, `%s(%s:%d) - new_type(%s)\n`, `dart_id`, +10 more |
| `0xfffffff0270db3c4` | `0xfffffff0270db3c4` | `3481 → 3481` | `6` | `/`, `/defaults`, `pmap-io-ranges`, `dynamic iboot`, +97 more |
| `0xfffffff0270f1a54` | `0xfffffff0270f1a28` | `178 → 178` | `6` | `SPTM_KERNEL_ROOT_TABLE`, `max_page_count`, `page_count`, `sptm_validation.h`, +12 more |
| `0xfffffff0270b1ff4` | `0xfffffff0270b1ff4` | `271 → 271` | `5` | `sptm_slide_region`, `%s: Number of supported PAPT ranges has been exhausted`, `bootstrap_stage_enforce_before`, `%s: Unexpected bootstrap stages reached. Expected: %p, Actual: %…`, +10 more |
| `0xfffffff0270cc308` | `0xfffffff0270cc308` | `265 → 265` | `5` | `t8110dart_verify_sid_config`, `%s: dart %p (%s:%u): DART instance %u: SID_CONFIG[%u] 0x%08x doe…`, `t8110dart_write_dart_reg`, `pio_write_verify_llc_err_inf_nrec`, +19 more |
| `0xfffffff0270c4d18` | `0xfffffff0270c4d18` | `305 → 305` | `4` | `state`, `t8110dart.c`, `t8110dart_enable_translation`, `%s(%s:%d) - %s(%#llx)\n`, +20 more |
| `0xfffffff0270ca4f8` | `0xfffffff0270ca4f8` | `249 → 249` | `4` | `t8110dart_invalidate_tlb_by_dva`, `state`, `t8110dart_invalidate_tlb`, `/Library/Caches/com.apple.xbs/D00A7475-8825-468B-815B-6D2B663EB9…`, +13 more |
| `0xfffffff0270d1cf4` | `0xfffffff0270d1cf4` | `41 → 41` | `4` | `state`, `dart_assert_prop_size`, `/Library/Caches/com.apple.xbs/D00A7475-8825-468B-815B-6D2B663EB9…`, `%s: dart %s:%s:%d: %s == NULL`, +3 more |
| `0xfffffff0270d1ec4` | `0xfffffff0270d1ec4` | `720 → 720` | `4` | `apf-bypass`, `%s-%d`, `vm-base`, `vm-size`, +33 more |
| `0xfffffff0270ee590` | `0xfffffff0270ee578` | `136 → 136` | `4` | `sptm_last_phys`, `sptm_first_phys`, `root_pt`, `sptm_validation.h`, +7 more |
| `0xfffffff0270ee7b0` | `0xfffffff0270ee798` | `157 → 157` | `4` | `SPTM_KERNEL_ROOT_TABLE`, `sptm_validation.h`, `validate_aligned_vaddr`, `%s(%s:%d) - root_pt_fte(%p), root_pt_fte->type(%s), aligned_vadd…`, +7 more |
| `0xfffffff0270eef38` | `0xfffffff0270eef20` | `105 → 105` | `4` | `shared_root_pt`, `sptm_validation.h`, `acquire_shared_root_pt`, `%s(%s:%d) - %s(%#llx)\n`, +6 more |
| `0xfffffff0270ef0dc` | `0xfffffff0270ef0c4` | `734 → 734` | `4` | `crt_mapcnt_inc`, `release_shared_root_pt`, `release_root_pt`, `cpu_root_table_tsd`, +40 more |
| `0xfffffff0270f0e68` | `0xfffffff0270f0e3c` | `106 → 106` | `4` | `surt_frame`, `sptm_validation.h`, `acquire_surt_frame`, `%s(%s:%d) - %s(%#llx)\n`, +6 more |
| `0xfffffff0270f5840` | `0xfffffff0270f5814` | `105 → 105` | `4` | `stage2_root_pt`, `sptm_validation.h`, `acquire_stage2_root_pt`, `%s(%s:%d) - %s(%#llx)\n`, +6 more |
| `0xfffffff0270b7b64` | `0xfffffff0270b7b64` | `67 → 67` | `3` | `chosen/hibernation`, `/Library/Caches/com.apple.xbs/D00A7475-8825-468B-815B-6D2B663EB9…`, `chosen/hibernation node not found in DT for key`, `key has unexpected size`, +2 more |
| `0xfffffff0270c38b8` | `0xfffffff0270c38b8` | `196 → 196` | `3` | `t8110dart_write_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `pio_write_verify_llc_err_inf_nrec`, `%s: Nonrecoverable PIO error detected: vaddr: %p, value: 0x%016l…`, +13 more |
| `0xfffffff0270c52cc` | `0xfffffff0270c52cc` | `279 → 279` | `3` | `t8110dart_read_dart_reg`, `t8110dart_write_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `pio_write_verify_llc_err_inf_nrec`, +17 more |
| `0xfffffff0270c8734` | `0xfffffff0270c8734` | `64 → 64` | `3` | `state`, `t8110dart_write_piogw_reg`, `%s: dart %p (%s:%u): Invalid PIOGW instance %u`, `state->piogws[instance].register_base`, +5 more |
| `0xfffffff0270c89b8` | `0xfffffff0270c89b8` | `64 → 64` | `3` | `state`, `t8110dart_write_gapf_reg`, `%s: dart %p (%s:%u): Invalid GAPF instance %u`, `state->gapfs[instance].register_base`, +5 more |
| `0xfffffff0270ca12c` | `0xfffffff0270ca12c` | `243 → 243` | `3` | `level`, `tte->raw`, `t8110dart.c`, `t8110dart_walk_tables`, +7 more |
| `0xfffffff0270e5618` | `0xfffffff0270e5600` | `197 → 197` | `3` | `table_id`, `sptm_validation.h`, `validate_sptm_dispatch_table_id`, `%s(%s:%d) - %s(%#llx)\n`, +12 more |
| `0xfffffff0270e5b5c` | `0xfffffff0270e5b44` | `371 → 371` | `3` | `dispatch.c`, `dispatch_state_machine`, `%s(%s:%d) - txm_stack(%#llx), phys_type(%u), domain(%s), table(%…`, `INVALID_DISPATCH_STATE`, +20 more |
| `0xfffffff0270e7040` | `0xfffffff0270e7028` | `23 → 23` | `3` | — |
| `0xfffffff0270ed9f0` | `0xfffffff0270ed9d8` | `744 → 744` | `3` | `page_paddr`, `sptm.c`, `sptm_map_page`, `%s(%s:%d) - %s(%#llx)\n`, +30 more |
| `0xfffffff0270b8820` | `0xfffffff0270b8820` | `378 → 378` | `2` | `/Library/Caches/com.apple.xbs/D00A7475-8825-468B-815B-6D2B663EB9…`, `key is all-zero`, `key not found in DT`, `/Library/Caches/com.apple.xbs/3454016F-F0CD-411F-B531-A062C46CCE…` |
| `0xfffffff0270c2b60` | `0xfffffff0270c2b60` | `59 → 59` | `2` | `state`, `t8110dart_write_dart_reg`, `/Library/Caches/com.apple.xbs/D00A7475-8825-468B-815B-6D2B663EB9…`, `%s: dart %s:%s:%d: %s == NULL`, +4 more |
| `0xfffffff0270c3608` | `0xfffffff0270c3608` | `147 → 147` | `2` | `t8110dart_read_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `state`, `t8110dart_poll`, +6 more |
| `0xfffffff0270c3bc8` | `0xfffffff0270c3bc8` | `164 → 164` | `2` | `t8110dart_write_smmu_reg`, `%s: dart %p (%s:%u): Invalid SMMU instance %u`, `pio_write_verify_llc_err_inf_nrec`, `%s: Nonrecoverable PIO error detected: vaddr: %p, value: 0x%016l…`, +10 more |
| `0xfffffff0270c5214` | `0xfffffff0270c5214` | `17 → 17` | `2` | `state`, `t8110dart_sid_is_valid`, `/Library/Caches/com.apple.xbs/D00A7475-8825-468B-815B-6D2B663EB9…`, `%s: dart %s:%s:%d: %s == NULL`, +1 more |
| `0xfffffff0270c5288` | `0xfffffff0270c5288` | `17 → 17` | `2` | `state`, `t8110dart_sid_is_valid_apf_remap`, `/Library/Caches/com.apple.xbs/D00A7475-8825-468B-815B-6D2B663EB9…`, `%s: dart %s:%s:%d: %s == NULL`, +1 more |
| `0xfffffff0270c5728` | `0xfffffff0270c5728` | `1229 → 1229` | `2` | `t8110dart_init_instance`, `%s: dart %p (%s:%u): DART instance %u uses dual-vc-llt-workaroun…`, `%s: dart %p (%s:%u): DART instance %u: APF slice %u uses invalid…`, `%s: dart %p (%s:%u): DART instance %u: Invalid APF slice %u rang…`, +54 more |
| `0xfffffff0270c6b74` | `0xfffffff0270c6b74` | `71 → 71` | `2` | `state`, `t8110dart_verify_bypass`, `/Library/Caches/com.apple.xbs/D00A7475-8825-468B-815B-6D2B663EB9…`, `%s: dart %s:%s:%d: %s == NULL`, +4 more |
| `0xfffffff0270c6c90` | `0xfffffff0270c6c90` | `69 → 69` | `2` | `state`, `t8110dart_read_dapf_reg`, `/Library/Caches/com.apple.xbs/D00A7475-8825-468B-815B-6D2B663EB9…`, `%s: dart %s:%s:%d: %s == NULL`, +5 more |
| `0xfffffff0270c8ab8` | `0xfffffff0270c8ab8` | `72 → 72` | `2` | `state`, `t8110dart_write_dapf_reg`, `/Library/Caches/com.apple.xbs/D00A7475-8825-468B-815B-6D2B663EB9…`, `%s: dart %s:%s:%d: %s == NULL`, +5 more |
| `0xfffffff0270c8bd8` | `0xfffffff0270c8bd8` | `54 → 54` | `2` | `state`, `t8110dart_read_dart_reg`, `/Library/Caches/com.apple.xbs/D00A7475-8825-468B-815B-6D2B663EB9…`, `%s: dart %s:%s:%d: %s == NULL`, +4 more |
| `0xfffffff0270d36ac` | `0xfffffff0270d36ac` | `239 → 239` | `2` | `width`, `paddr`, `sptm_io.c`, `sptm_iofilter_protected_write`, +15 more |
| `0xfffffff0270df544` | `0xfffffff0270df544` | `84 → 84` | `2` | `sptm_validation.h`, `validate_sk_flags`, `%s(%s:%d) - sk_flags(%u), new_type(%s)\n`, `cpu_page_tsd`, +2 more |
| `0xfffffff0270f2fbc` | `0xfffffff0270f2f90` | `332 → 332` | `2` | `options`, `sanitize_integer(disjoint_ops_U.UNSAFE_VALUE)`, `sanitize_integer(paddr_U.UNSAFE_VALUE)`, `sptm.c`, +24 more |
| `0xfffffff0270f43c8` | `0xfffffff0270f439c` | `106 → 106` | `2` | `cpu_root_table_tsd_const`, `%s: Type (%s) class of FTE (%p) does not match the type class of…`, `end_vaddr`, `size`, +5 more |
| `0xfffffff0270f6548` | `0xfffffff0270f651c` | `157 → 157` | `2` | `jop_key`, `discriminator`, `key`, `value`, +15 more |
| `0xfffffff0270ab360` | `0xfffffff0270ab360` | `312 → 312` | `1` | `sptm_last_phys`, `sptm_first_phys`, `paddr`, `sptm_validation.h`, +22 more |
| `0xfffffff0270ad930` | `0xfffffff0270ad930` | `108 → 108` | `1` | `maximum`, `size`, `sptm_validation.h`, `validate_size`, +7 more |
| `0xfffffff0270b5600` | `0xfffffff0270b5600` | `84 → 84` | `1` | `SPTM-820.40.20\|2026-09-13:19:38:35.360456\|`, `SPTM-820.40.18\|2026-09-04:20:09:28.017559\|` |
| `0xfffffff0270b58bc` | `0xfffffff0270b58bc` | `204 → 204` | `1` | `BootKC-rx`, `sptm_bootstrap_validate_alias_ranges`, `%s: %p in alias papt range %u has mismatched physical mapping (%…`, `%s: %p in alias papt range %u has mismatched PTE (%#llx != %#llx…`, +11 more |
| `0xfffffff0270b9728` | `0xfffffff0270b9728` | `807 → 807` | `1` | `frame_release`, `%s: rw_guard_release_shared: %p`, `sptm_hibentry.c`, `sptm_hib_begin`, +29 more |
| … | … | … | … | _42 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 102)</i></summary>

##### `0xfffffff0270f0954` → `0xfffffff0270f093c` (325 → 320 instrs — refs: 'surt_index', 'sptm_validation.h', 'validate_surt_index')
```diff
  0xfffffff0270f098c: cmp w8, #0xf
- 0xfffffff0270f0990: b.hs 0xfffffff0270f0be8
+ 0xfffffff0270f0978: b.hs 0xfffffff0270f0b68
  0xfffffff0270f09c0: ldapr x9, [x9]
- 0xfffffff0270f09c4: tbz w9, #0x8, 0xfffffff0270f0c24
+ 0xfffffff0270f09ac: tbz w9, #0x8, 0xfffffff0270f0ba4
  0xfffffff0270f0a54: cmp w9, #0x0
- 0xfffffff0270f0a58: b.ne 0xfffffff0270f0c3c
+ 0xfffffff0270f0a40: b.ne 0xfffffff0270f0bbc
  0xfffffff0270f0a5c: ldrb w9, [x24, #0x10]
- 0xfffffff0270f0a60: tbnz w9, #0x0, 0xfffffff0270f0c90
+ 0xfffffff0270f0a48: tbnz w9, #0x0, 0xfffffff0270f0c10
  0xfffffff0270f0a8c: cmp w9, #0x7
- 0xfffffff0270f0a90: b.ne 0xfffffff0270f0cd4
+ 0xfffffff0270f0a78: b.ne 0xfffffff0270f0c54
  0xfffffff0270f0ab0: and x8, x22, #0xff
- 0xfffffff0270f0ab4: cmp w9, #0x1
- 0xfffffff0270f0ab8: b.hi 0xfffffff0270f0b94
- 0xfffffff0270f0abc: cmp w8, #0x1
- 0xfffffff0270f0ac0: b.ne 0xfffffff0270f0ad0
- 0xfffffff0270f0ac4: adrp x9, 0xfffffff027092000
- 0xfffffff0270f0ac8: ldrb w9, [x9, #0x218]
- 0xfffffff0270f0acc: tbz w9, #0x0, 0xfffffff0270f0b94
+ 0xfffffff0270f0a9c: cmp w9, #0x2
+ 0xfffffff0270f0aa0: b.hs 0xfffffff0270f0c8c
  0xfffffff0270f0b90: retab
- 0xfffffff0270f0b94: mov w9, #0x3
- 0xfffffff0270f0b98: str x9, [sp, #0x40]
- 0xfffffff0270f0b9c: adrp x9, 0xfffffff027019000
- 0xfffffff0270f0ba0: add x9, x9, #0x793
- 0xfffffff0270f0ba4: adrp x10, 0xfffffff027019000
- 0xfffffff0270f0ba8: add x10, x10, #0x78d
- 0xfffffff0270f0bac: stp xzr, x9, [sp, #0x30]
- 0xfffffff0270f0bb0: stp x8, x10, [sp, #0x20]
- 0xfffffff0270f0bb4: adrp x8, 0xfffffff027018000
- 0xfffffff0270f0bb8: add x8, x8, #0x820
- 0xfffffff0270f0bbc: mov w9, #0xc3
- 0xfffffff0270f0bc0: adrp x10, 0xfffffff027019000
- 0xfffffff0270f0bc4: add x10, x10, #0x2d0
- 0xfffffff0270f0bc8: stp x9, x8, [sp, #0x10]
- 0xfffffff0270f0bcc: adrp x8, 0xfffffff027019000
- 0xfffffff0270f0bd0: add x8, x8, #0x774
- 0xfffffff0270f0bd4: adrp x2, 0xfffffff027018000
- 0xfffffff0270f0bd8: add x2, x2, #0x143
- 0xfffffff0270f0bdc: stp x8, x10, [sp]
- 0xfffffff0270f0be0: mov w0, #0x2
- 0xfffffff0270f0be4: bl 0xfffffff0270f77e0
  ... (33 changed ops total, truncated)
```
##### `0xfffffff0270ca96c` → `0xfffffff0270ca96c` (1067 → 1067 instrs — refs: 'addr', 't8110dart.c', 't8110dart_addr_to_te_phy')
```diff
  0xfffffff0270cb070: add x8, x8, #0x6e1
- 0xfffffff0270cb074: mov w9, #0x1ad3
+ 0xfffffff0270cb074: mov w9, #0x1b03
  0xfffffff0270cb210: add x8, x8, #0x2f2
- 0xfffffff0270cb214: mov w9, #0xfaa
+ 0xfffffff0270cb214: mov w9, #0xfb1
  0xfffffff0270cb270: add x8, x8, #0x2f2
- 0xfffffff0270cb274: mov w9, #0xf8f
+ 0xfffffff0270cb274: mov w9, #0xf96
  0xfffffff0270cb2b0: add x8, x8, #0x2f2
- 0xfffffff0270cb2b4: mov w9, #0xf94
+ 0xfffffff0270cb2b4: mov w9, #0xf9b
  0xfffffff0270cb2f0: add x8, x8, #0x2f2
- 0xfffffff0270cb2f4: mov w9, #0xf9d
+ 0xfffffff0270cb2f4: mov w9, #0xfa4
  0xfffffff0270cb330: add x8, x8, #0x2f2
- 0xfffffff0270cb334: mov w9, #0xfa6
+ 0xfffffff0270cb334: mov w9, #0xfad
  0xfffffff0270cb3a4: add x8, x8, #0x2f2
- 0xfffffff0270cb3a8: mov w9, #0xff3
+ 0xfffffff0270cb3a8: mov w9, #0xffa
  0xfffffff0270cb418: add x8, x8, #0x2f2
- 0xfffffff0270cb41c: mov w9, #0x101a
+ 0xfffffff0270cb41c: mov w9, #0x1021
  0xfffffff0270cb478: add x8, x8, #0x2f2
- 0xfffffff0270cb47c: mov w9, #0xfff
+ 0xfffffff0270cb47c: mov w9, #0x1006
  0xfffffff0270cb504: add x10, x10, #0x2e6
- 0xfffffff0270cb508: mov w11, #0x100f
+ 0xfffffff0270cb508: mov w11, #0x1016
  0xfffffff0270cb61c: add x8, x8, #0x2f2
- 0xfffffff0270cb620: mov w9, #0xf2e
+ 0xfffffff0270cb620: mov w9, #0xf35
  0xfffffff0270cb6e8: add x8, x8, #0x2fa
- 0xfffffff0270cb6ec: mov w9, #0xf36
+ 0xfffffff0270cb6ec: mov w9, #0xf3d
  0xfffffff0270cb75c: add x8, x8, #0x6e1
- 0xfffffff0270cb760: mov w9, #0x1adf
+ 0xfffffff0270cb760: mov w9, #0x1b0f
  0xfffffff0270cb7b4: add x8, x8, #0x2f2
- 0xfffffff0270cb7b8: mov w9, #0xf52
+ 0xfffffff0270cb7b8: mov w9, #0xf59
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270cd9b0` → `0xfffffff0270cd9b0` (941 → 941 instrs — refs: '/chosen', 'debug-enabled', 'dart-clock-protection')
```diff
  0xfffffff0270ce690: retab
- 0xfffffff0270ce694: mov w8, #0xb12
+ 0xfffffff0270ce694: mov w8, #0xb19
  0xfffffff0270ce6a0: adrp x10, 0xfffffff02700b000
- 0xfffffff0270ce6a4: add x10, x10, #0x232
+ 0xfffffff0270ce6a4: add x10, x10, #0x258
  0xfffffff0270ce6bc: stp x0, x20, [sp, #0x20]
- 0xfffffff0270ce6c0: mov w8, #0xb17
+ 0xfffffff0270ce6c0: mov w8, #0xb1e
  0xfffffff0270ce6c8: stp x0, x21, [sp, #0x20]
- 0xfffffff0270ce6cc: mov w8, #0xb6f
+ 0xfffffff0270ce6cc: mov w8, #0xb76
  0xfffffff0270ce6d8: adrp x10, 0xfffffff02700b000
- 0xfffffff0270ce6dc: add x10, x10, #0x232
+ 0xfffffff0270ce6dc: add x10, x10, #0x258
  0xfffffff0270ce6f0: bl 0xfffffff0270f77a0
- 0xfffffff0270ce6f4: mov w8, #0xb1e
+ 0xfffffff0270ce6f4: mov w8, #0xb25
  0xfffffff0270ce700: adrp x10, 0xfffffff02700b000
- 0xfffffff0270ce704: add x10, x10, #0x232
+ 0xfffffff0270ce704: add x10, x10, #0x258
  0xfffffff0270ce718: bl 0xfffffff0270f77a0
- 0xfffffff0270ce71c: mov w8, #0xb31
+ 0xfffffff0270ce71c: mov w8, #0xb38
  0xfffffff0270ce728: adrp x10, 0xfffffff02700b000
- 0xfffffff0270ce72c: add x10, x10, #0x232
+ 0xfffffff0270ce72c: add x10, x10, #0x258
  0xfffffff0270ce740: bl 0xfffffff0270f77a0
- 0xfffffff0270ce744: mov w8, #0x2a7
+ 0xfffffff0270ce744: mov w8, #0x2ae
  0xfffffff0270ce750: adrp x10, 0xfffffff02700b000
- 0xfffffff0270ce754: add x10, x10, #0x232
+ 0xfffffff0270ce754: add x10, x10, #0x258
  0xfffffff0270ce770: str x8, [sp, #0x20]
- 0xfffffff0270ce774: mov w8, #0x2ae
+ 0xfffffff0270ce774: mov w8, #0x2b5
  0xfffffff0270ce780: adrp x10, 0xfffffff02700b000
- 0xfffffff0270ce784: add x10, x10, #0x232
+ 0xfffffff0270ce784: add x10, x10, #0x258
  0xfffffff0270ce7bc: b 0xfffffff0270ce434
- 0xfffffff0270ce7c0: mov w8, #0xb41
+ 0xfffffff0270ce7c0: mov w8, #0xb48
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270ce864` → `0xfffffff0270ce864` (3364 → 3364 instrs — refs: 'dart-id', 'name', 'dart-sep')
```diff
  0xfffffff0270d0bf4: add x8, x8, #0x6e1
- 0xfffffff0270d0bf8: mov w9, #0x1adf
+ 0xfffffff0270d0bf8: mov w9, #0x1b0f
  0xfffffff0270d0c30: str x8, [sp, #0x20]
- 0xfffffff0270d0c34: mov w8, #0x1a2a
+ 0xfffffff0270d0c34: mov w8, #0x1a5a
  0xfffffff0270d0c40: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d0c44: add x10, x10, #0x232
+ 0xfffffff0270d0c44: add x10, x10, #0x258
  0xfffffff0270d0e64: bl 0xfffffff0270f77a0
- 0xfffffff0270d0e68: mov w8, #0x2a7
+ 0xfffffff0270d0e68: mov w8, #0x2ae
  0xfffffff0270d0e74: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d0e78: add x10, x10, #0x232
+ 0xfffffff0270d0e78: add x10, x10, #0x258
  0xfffffff0270d0e94: str x8, [sp, #0x20]
- 0xfffffff0270d0e98: mov w8, #0x2ae
+ 0xfffffff0270d0e98: mov w8, #0x2b5
  0xfffffff0270d0ea4: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d0ea8: add x10, x10, #0x232
+ 0xfffffff0270d0ea8: add x10, x10, #0x258
  0xfffffff0270d0ec8: str x8, [sp, #0x20]
- 0xfffffff0270d0ecc: mov w8, #0x637
+ 0xfffffff0270d0ecc: mov w8, #0x63e
  0xfffffff0270d14cc: str x8, [sp, #0x20]
- 0xfffffff0270d14d0: mov w8, #0xa06
+ 0xfffffff0270d14d0: mov w8, #0xa0d
  0xfffffff0270d14dc: b 0xfffffff0270d0c40
- 0xfffffff0270d14e0: mov w8, #0xa0e
+ 0xfffffff0270d14e0: mov w8, #0xa15
  0xfffffff0270d14ec: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d14f0: add x10, x10, #0x232
+ 0xfffffff0270d14f0: add x10, x10, #0x258
  0xfffffff0270d1514: str x8, [sp, #0x20]
- 0xfffffff0270d1518: mov w8, #0xa10
+ 0xfffffff0270d1518: mov w8, #0xa17
  0xfffffff0270d1524: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d1528: add x10, x10, #0x232
+ 0xfffffff0270d1528: add x10, x10, #0x258
  0xfffffff0270d1544: stp x8, x21, [sp, #0x20]
- 0xfffffff0270d1548: mov w8, #0xa14
+ 0xfffffff0270d1548: mov w8, #0xa1b
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270e061c` → `0xfffffff0270e061c` (265 → 259 instrs — refs: 'sptm_types.c', 'shared_region_alloc', '%s(%s:%d)')
```diff
  0xfffffff0270e0650: cmp w11, #0x5
- 0xfffffff0270e0654: b.hi 0xfffffff0270e0828
+ 0xfffffff0270e0654: b.hi 0xfffffff0270e0810
  0xfffffff0270e0658: lsr x11, x10, x9
- 0xfffffff0270e065c: tbz w11, #0x0, 0xfffffff0270e0828
+ 0xfffffff0270e065c: tbz w11, #0x0, 0xfffffff0270e0810
  0xfffffff0270e0660: mov x19, x0
- 0xfffffff0270e0664: and w11, w20, #0xff
- 0xfffffff0270e0668: cmp w11, #0x1
- 0xfffffff0270e066c: b.ne 0xfffffff0270e067c
- 0xfffffff0270e0670: adrp x11, 0xfffffff027092000
- 0xfffffff0270e0674: ldrb w11, [x11, #0x218]
- 0xfffffff0270e0678: tbz w11, #0x0, 0xfffffff0270e0828
  0xfffffff0270e0848: add x8, x8, #0x820
- 0xfffffff0270e084c: mov w9, #0xc3
+ 0xfffffff0270e0834: mov w9, #0xc2
  0xfffffff0270e0880: add x9, x9, #0x3ab
- 0xfffffff0270e0884: mov w10, #0x130
+ 0xfffffff0270e086c: mov w10, #0x12f
  0xfffffff0270e08c8: add x10, x10, #0x7dc
- 0xfffffff0270e08cc: mov w11, #0xdc
+ 0xfffffff0270e08b4: mov w11, #0xdb
  0xfffffff0270e0904: add x9, x9, #0x7c3
- 0xfffffff0270e0908: mov w10, #0x4b8
+ 0xfffffff0270e08f0: mov w10, #0x4b7
  0xfffffff0270e0954: add x9, x9, #0x7c3
- 0xfffffff0270e0958: mov w10, #0x4be
+ 0xfffffff0270e0940: mov w10, #0x4bd
  0xfffffff0270e0968: add x9, x9, #0x7c3
- 0xfffffff0270e096c: mov w10, #0x4c3
+ 0xfffffff0270e0954: mov w10, #0x4c2
```
##### `0xfffffff0270e759c` → `0xfffffff0270e7584` (2132 → 2132 instrs — refs: '/Library/Caches/com.apple.xbs/D00A7475-8825-468B-815B-6D2B66', 'Could not find device tree in handoff region', '!(io_range->flags & HIB_PHYS_RANGE_FLAG_PROHIBITED)')
```diff
  0xfffffff0270e7794: adrp x0, 0xfffffff027016000
- 0xfffffff0270e7798: add x0, x0, #0x7c7
+ 0xfffffff0270e7780: add x0, x0, #0x7ed
  0xfffffff0270e9434: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9438: add x0, x0, #0x7c7
+ 0xfffffff0270e9420: add x0, x0, #0x7ed
  0xfffffff0270e9554: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9558: add x0, x0, #0x7c7
+ 0xfffffff0270e9540: add x0, x0, #0x7ed
  0xfffffff0270e9574: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9578: add x0, x0, #0x7c7
+ 0xfffffff0270e9560: add x0, x0, #0x7ed
  0xfffffff0270e958c: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9590: add x0, x0, #0x7c7
+ 0xfffffff0270e9578: add x0, x0, #0x7ed
  0xfffffff0270e95a8: adrp x0, 0xfffffff027016000
- 0xfffffff0270e95ac: add x0, x0, #0x7c7
+ 0xfffffff0270e9594: add x0, x0, #0x7ed
  0xfffffff0270e95c8: adrp x0, 0xfffffff027016000
- 0xfffffff0270e95cc: add x0, x0, #0x7c7
+ 0xfffffff0270e95b4: add x0, x0, #0x7ed
  0xfffffff0270e95e0: adrp x0, 0xfffffff027016000
- 0xfffffff0270e95e4: add x0, x0, #0x7c7
+ 0xfffffff0270e95cc: add x0, x0, #0x7ed
  0xfffffff0270e95fc: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9600: add x0, x0, #0x7c7
+ 0xfffffff0270e95e8: add x0, x0, #0x7ed
  0xfffffff0270e9614: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9618: add x0, x0, #0x7c7
+ 0xfffffff0270e9600: add x0, x0, #0x7ed
  0xfffffff0270e9630: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9634: add x0, x0, #0x7c7
+ 0xfffffff0270e961c: add x0, x0, #0x7ed
  0xfffffff0270e9648: adrp x0, 0xfffffff027016000
- 0xfffffff0270e964c: add x0, x0, #0x7c7
+ 0xfffffff0270e9634: add x0, x0, #0x7ed
  0xfffffff0270e9660: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9664: add x0, x0, #0x7c7
+ 0xfffffff0270e964c: add x0, x0, #0x7ed
  0xfffffff0270e967c: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9680: add x0, x0, #0x7c7
+ 0xfffffff0270e9668: add x0, x0, #0x7ed
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270c6da4` → `0xfffffff0270c6da4` (1636 → 1636 instrs — refs: 'state->power_state', 'dart_id', 't8110dart.c')
```diff
  0xfffffff0270c6e4c: add x9, x9, #0x2f2
- 0xfffffff0270c6e50: mov w10, #0x17e4
+ 0xfffffff0270c6e50: mov w10, #0x1814
  0xfffffff0270c7fb0: str x8, [sp, #0x20]
- 0xfffffff0270c7fb4: mov w8, #0x224
+ 0xfffffff0270c7fb4: mov w8, #0x22b
  0xfffffff0270c8024: str x8, [sp, #0x20]
- 0xfffffff0270c8028: mov w8, #0x1a2a
+ 0xfffffff0270c8028: mov w8, #0x1a5a
  0xfffffff0270c8034: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c8038: add x10, x10, #0x232
+ 0xfffffff0270c8038: add x10, x10, #0x258
  0xfffffff0270c8520: str x8, [sp, #0x20]
- 0xfffffff0270c8524: mov w8, #0x1453
+ 0xfffffff0270c8524: mov w8, #0x1465
  0xfffffff0270c8530: b 0xfffffff0270c8034
- 0xfffffff0270c8534: mov w8, #0x1454
+ 0xfffffff0270c8534: mov w8, #0x1466
  0xfffffff0270c8540: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c8544: add x10, x10, #0x232
+ 0xfffffff0270c8544: add x10, x10, #0x258
  0xfffffff0270c8558: bl 0xfffffff0270f77a0
- 0xfffffff0270c855c: mov w8, #0x1457
+ 0xfffffff0270c855c: mov w8, #0x1469
  0xfffffff0270c8568: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c856c: add x10, x10, #0x232
+ 0xfffffff0270c856c: add x10, x10, #0x258
  0xfffffff0270c8640: add x9, x9, #0xfe
- 0xfffffff0270c8644: mov w11, #0x1610
+ 0xfffffff0270c8644: mov w11, #0x1640
  0xfffffff0270c86ac: add x10, x10, #0xae
- 0xfffffff0270c86b0: mov w11, #0x1451
+ 0xfffffff0270c86b0: mov w11, #0x1463
  0xfffffff0270c86fc: add x8, x8, #0x289
- 0xfffffff0270c8700: mov w11, #0x17df
+ 0xfffffff0270c8700: mov w11, #0x180f
```
##### `0xfffffff0270cc72c` → `0xfffffff0270cc72c` (705 → 705 instrs — refs: 'target_level', 'level', 'tte->raw')
```diff
  0xfffffff0270cccf8: add x8, x8, #0x131
- 0xfffffff0270cccfc: mov w9, #0xe2e
+ 0xfffffff0270cccfc: mov w9, #0xe35
  0xfffffff0270ccddc: add x8, x8, #0x2f2
- 0xfffffff0270ccde0: mov w9, #0xdaa
+ 0xfffffff0270ccde0: mov w9, #0xdb1
  0xfffffff0270ccea4: add x8, x8, #0x2fa
- 0xfffffff0270ccea8: mov w9, #0xdb2
+ 0xfffffff0270ccea8: mov w9, #0xdb9
  0xfffffff0270ccec0: add x8, x8, #0x6e1
- 0xfffffff0270ccec4: mov w9, #0x1adf
+ 0xfffffff0270ccec4: mov w9, #0x1b0f
  0xfffffff0270ccf74: add x10, x10, #0x2f2
- 0xfffffff0270ccf78: mov w11, #0xdcc
+ 0xfffffff0270ccf78: mov w11, #0xdd3
  0xfffffff0270ccfec: add x10, x10, #0x2fa
- 0xfffffff0270ccff0: mov w11, #0xdd0
+ 0xfffffff0270ccff0: mov w11, #0xdd7
  0xfffffff0270cd040: add x10, x10, #0x2f2
- 0xfffffff0270cd044: mov w11, #0xdd4
+ 0xfffffff0270cd044: mov w11, #0xddb
  0xfffffff0270cd10c: add x8, x8, #0x131
- 0xfffffff0270cd110: mov w9, #0xdec
+ 0xfffffff0270cd110: mov w9, #0xdf3
  0xfffffff0270cd13c: add x8, x8, #0x6e1
- 0xfffffff0270cd140: mov w9, #0x1ad3
+ 0xfffffff0270cd140: mov w9, #0x1b03
  0xfffffff0270cd1bc: add x8, x8, #0x2f2
- 0xfffffff0270cd1c0: mov w9, #0xe14
+ 0xfffffff0270cd1c0: mov w9, #0xe1b
  0xfffffff0270cd224: add x8, x8, #0xfe
- 0xfffffff0270cd228: mov w9, #0xdb6
+ 0xfffffff0270cd228: mov w9, #0xdbd
```
##### `0xfffffff0270c8cb0` → `0xfffffff0270c8cb0` (730 → 730 instrs — refs: 't8110dart_read_dart_reg', '%s: dart %p (%s:%u): Invalid DART instance %u', 'down')
```diff
  0xfffffff0270c9534: str x8, [sp, #0x20]
- 0xfffffff0270c9538: mov w8, #0x1a2a
+ 0xfffffff0270c9538: mov w8, #0x1a5a
  0xfffffff0270c95cc: str x8, [sp, #0x20]
- 0xfffffff0270c95d0: mov w8, #0x224
+ 0xfffffff0270c95d0: mov w8, #0x22b
  0xfffffff0270c9618: str x8, [sp, #0x20]
- 0xfffffff0270c961c: mov w8, #0x146c
+ 0xfffffff0270c961c: mov w8, #0x147e
  0xfffffff0270c9628: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c962c: add x10, x10, #0x232
+ 0xfffffff0270c962c: add x10, x10, #0x258
  0xfffffff0270c9640: bl 0xfffffff0270f77a0
- 0xfffffff0270c9644: mov w8, #0x146d
+ 0xfffffff0270c9644: mov w8, #0x147f
  0xfffffff0270c9650: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c9654: add x10, x10, #0x232
+ 0xfffffff0270c9654: add x10, x10, #0x258
  0xfffffff0270c9668: bl 0xfffffff0270f77a0
- 0xfffffff0270c966c: mov w8, #0x1470
+ 0xfffffff0270c966c: mov w8, #0x1482
  0xfffffff0270c9678: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c967c: add x10, x10, #0x232
+ 0xfffffff0270c967c: add x10, x10, #0x258
  0xfffffff0270c9790: add x10, x10, #0xae
- 0xfffffff0270c9794: mov w11, #0x146a
+ 0xfffffff0270c9794: mov w11, #0x147c
  0xfffffff0270c97e0: add x8, x8, #0x289
- 0xfffffff0270c97e4: mov w11, #0x1802
+ 0xfffffff0270c97e4: mov w11, #0x1832
```
##### `0xfffffff0270ea810` → `0xfffffff0270ea7f8` (1865 → 1865 instrs — refs: 'key-sptm-ctrr', 'key-xnu-ctrr', 'key-exclave-original')
```diff
  0xfffffff0270eb92c: adrp x0, 0xfffffff027016000
- 0xfffffff0270eb930: add x0, x0, #0x7c7
+ 0xfffffff0270eb918: add x0, x0, #0x7ed
  0xfffffff0270eb960: adrp x0, 0xfffffff027016000
- 0xfffffff0270eb964: add x0, x0, #0x7c7
+ 0xfffffff0270eb94c: add x0, x0, #0x7ed
  0xfffffff0270eb9a4: adrp x0, 0xfffffff027016000
- 0xfffffff0270eb9a8: add x0, x0, #0x7c7
+ 0xfffffff0270eb990: add x0, x0, #0x7ed
  0xfffffff0270ec2cc: adrp x0, 0xfffffff027016000
- 0xfffffff0270ec2d0: add x0, x0, #0x7c7
+ 0xfffffff0270ec2b8: add x0, x0, #0x7ed
  0xfffffff0270ec300: adrp x0, 0xfffffff027016000
- 0xfffffff0270ec304: add x0, x0, #0x7c7
+ 0xfffffff0270ec2ec: add x0, x0, #0x7ed
  0xfffffff0270ec334: adrp x0, 0xfffffff027016000
- 0xfffffff0270ec338: add x0, x0, #0x7c7
+ 0xfffffff0270ec320: add x0, x0, #0x7ed
  0xfffffff0270ec368: adrp x0, 0xfffffff027016000
- 0xfffffff0270ec36c: add x0, x0, #0x7c7
+ 0xfffffff0270ec354: add x0, x0, #0x7ed
  0xfffffff0270ec3b4: adrp x0, 0xfffffff027016000
- 0xfffffff0270ec3b8: add x0, x0, #0x7c7
+ 0xfffffff0270ec3a0: add x0, x0, #0x7ed
  0xfffffff0270ec460: adrp x0, 0xfffffff027016000
- 0xfffffff0270ec464: add x0, x0, #0x7c7
+ 0xfffffff0270ec44c: add x0, x0, #0x7ed
```
##### `0xfffffff0270eeab8` → `0xfffffff0270eeaa0` (288 → 288 instrs — refs: 'sptm_last_phys', 'sptm_first_phys', 'user_root_pt')
```diff
  0xfffffff0270eecac: add x8, x8, #0xa73
- 0xfffffff0270eecb0: mov w9, #0x2e4
+ 0xfffffff0270eec98: mov w9, #0x2e3
  0xfffffff0270eecf4: stp x8, x9, [sp, #0x20]
- 0xfffffff0270eecf8: mov w8, #0x2eb
+ 0xfffffff0270eece0: mov w8, #0x2ea
  0xfffffff0270eed2c: add x8, x8, #0xa73
- 0xfffffff0270eed30: mov w9, #0x2fb
+ 0xfffffff0270eed18: mov w9, #0x2fa
  0xfffffff0270eed40: add x8, x8, #0xa73
- 0xfffffff0270eed44: mov w9, #0x2f3
+ 0xfffffff0270eed2c: mov w9, #0x2f2
  0xfffffff0270eed54: add x8, x8, #0xa73
- 0xfffffff0270eed58: mov w9, #0x302
+ 0xfffffff0270eed40: mov w9, #0x301
  0xfffffff0270eedb8: stp x8, x9, [sp, #0x20]
- 0xfffffff0270eedbc: mov w8, #0x311
+ 0xfffffff0270eeda4: mov w8, #0x310
  0xfffffff0270eedf8: add x8, x8, #0xa73
- 0xfffffff0270eedfc: mov w9, #0x316
+ 0xfffffff0270eede4: mov w9, #0x315
  0xfffffff0270eee90: add x8, x8, #0xb3e
- 0xfffffff0270eee94: mov w9, #0x326
+ 0xfffffff0270eee7c: mov w9, #0x325
  0xfffffff0270eeed8: stp x0, x8, [sp, #0x18]
- 0xfffffff0270eeedc: mov w8, #0x31f
+ 0xfffffff0270eeec4: mov w8, #0x31e
```
##### `0xfffffff0270c8834` → `0xfffffff0270c8834` (97 → 97 instrs — refs: 't8110dart_set_ps_wr_dis', '/Library/Caches/com.apple.xbs/D00A7475-8825-468B-815B-6D2B66', '%s: dart %s:%s:%d: Failed to set WR_DIS bit')
```diff
  0xfffffff0270c88cc: cbnz w8, 0xfffffff0270c88fc
- 0xfffffff0270c88d0: mov w8, #0x1444
+ 0xfffffff0270c88d0: mov w8, #0x1456
  0xfffffff0270c88dc: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c88e0: add x10, x10, #0x232
+ 0xfffffff0270c88e0: add x10, x10, #0x258
  0xfffffff0270c890c: add x11, x8, #0xc0
- 0xfffffff0270c8910: mov w8, #0x1430
+ 0xfffffff0270c8910: mov w8, #0x1442
  0xfffffff0270c891c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c8920: add x10, x10, #0x232
+ 0xfffffff0270c8920: add x10, x10, #0x258
  0xfffffff0270c8938: bl 0xfffffff0270f77a0
- 0xfffffff0270c893c: mov w8, #0x1431
+ 0xfffffff0270c893c: mov w8, #0x1443
  0xfffffff0270c8948: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c894c: add x10, x10, #0x232
+ 0xfffffff0270c894c: add x10, x10, #0x258
  0xfffffff0270c898c: bl 0xfffffff0270f77a0
- 0xfffffff0270c8990: mov w8, #0x1446
+ 0xfffffff0270c8990: mov w8, #0x1458
  0xfffffff0270c899c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c89a0: add x10, x10, #0x232
+ 0xfffffff0270c89a0: add x10, x10, #0x258
```
##### `0xfffffff0270c9818` → `0xfffffff0270c9818` (581 → 581 instrs — refs: 'pte->raw', 'cur_dva', 'sid')
```diff
  0xfffffff0270c9b40: add x8, x8, #0x2f2
- 0xfffffff0270c9b44: mov w10, #0x10a0
+ 0xfffffff0270c9b44: mov w10, #0x10a7
  0xfffffff0270c9ce8: add x9, x9, #0x2f2
- 0xfffffff0270c9cec: mov w10, #0x10ab
+ 0xfffffff0270c9cec: mov w10, #0x10b2
  0xfffffff0270c9d74: add x10, x10, #0x2e6
- 0xfffffff0270c9d78: mov w11, #0x10b7
+ 0xfffffff0270c9d78: mov w11, #0x10be
  0xfffffff0270c9df0: add x8, x8, #0x2f2
- 0xfffffff0270c9df4: mov w9, #0x1061
+ 0xfffffff0270c9df4: mov w9, #0x1068
  0xfffffff0270c9eb8: add x8, x8, #0x2fa
- 0xfffffff0270c9ebc: mov w9, #0x1069
+ 0xfffffff0270c9ebc: mov w9, #0x1070
  0xfffffff0270c9fb8: add x8, x8, #0x2f2
- 0xfffffff0270c9fbc: mov w9, #0x1083
+ 0xfffffff0270c9fbc: mov w9, #0x108a
  0xfffffff0270ca000: add x8, x8, #0x6e1
- 0xfffffff0270ca004: mov w9, #0x1adf
+ 0xfffffff0270ca004: mov w9, #0x1b0f
  0xfffffff0270ca10c: add x8, x8, #0xfe
- 0xfffffff0270ca110: mov w9, #0x1073
+ 0xfffffff0270ca110: mov w9, #0x107a
```
##### `0xfffffff0270cba18` → `0xfffffff0270cba18` (572 → 572 instrs — refs: 'target_level', 'level', 'ttes[level]->raw')
```diff
  0xfffffff0270cbf84: add x10, x10, #0x2e6
- 0xfffffff0270cbf88: mov w11, #0xe9a
+ 0xfffffff0270cbf88: mov w11, #0xea1
  0xfffffff0270cc00c: add x8, x8, #0x2f2
- 0xfffffff0270cc010: mov w9, #0xe6f
+ 0xfffffff0270cc010: mov w9, #0xe76
  0xfffffff0270cc0d4: add x8, x8, #0x2fa
- 0xfffffff0270cc0d8: mov w9, #0xe77
+ 0xfffffff0270cc0d8: mov w9, #0xe7e
  0xfffffff0270cc1b4: add x11, x11, #0x2f2
- 0xfffffff0270cc1b8: mov w12, #0xeb9
+ 0xfffffff0270cc1b8: mov w12, #0xec0
  0xfffffff0270cc278: add x8, x8, #0x6e1
- 0xfffffff0270cc27c: mov w9, #0x1adf
+ 0xfffffff0270cc27c: mov w9, #0x1b0f
  0xfffffff0270cc2e4: add x8, x8, #0xfe
- 0xfffffff0270cc2e8: mov w9, #0xe7b
+ 0xfffffff0270cc2e8: mov w9, #0xe82
```
##### `0xfffffff0270cd71c` → `0xfffffff0270cd71c` (165 → 165 instrs — refs: 't8110dart.c', 't8110dart_retype_in', '%s(%s:%d) - new_type(%s)\n')
```diff
  0xfffffff0270cd854: ldr x8, [x8, w1, uxtw #3]
- 0xfffffff0270cd858: mov w9, #0x23f
+ 0xfffffff0270cd858: mov w9, #0x246
  0xfffffff0270cd898: add x10, x10, #0x2f2
- 0xfffffff0270cd89c: mov w11, #0x248
+ 0xfffffff0270cd89c: mov w11, #0x24f
  0xfffffff0270cd8e4: add x9, x9, #0x2f2
- 0xfffffff0270cd8e8: mov w10, #0x258
+ 0xfffffff0270cd8e8: mov w10, #0x25f
  0xfffffff0270cd93c: add x10, x10, #0x2f2
- 0xfffffff0270cd940: mov w11, #0x25f
+ 0xfffffff0270cd940: mov w11, #0x266
  0xfffffff0270cd974: add x11, x8, #0x31c
- 0xfffffff0270cd978: mov w8, #0x26f
+ 0xfffffff0270cd978: mov w8, #0x276
  0xfffffff0270cd984: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cd988: add x10, x10, #0x232
+ 0xfffffff0270cd988: add x10, x10, #0x258
```
##### `0xfffffff0270db3c4` → `0xfffffff0270db3c4` (3481 → 3481 instrs — refs: '/', '/defaults', 'pmap-io-ranges')
```diff
  0xfffffff0270dcd68: adrp x0, 0xfffffff027007000
- 0xfffffff0270dcd6c: add x0, x0, #0x9c0
+ 0xfffffff0270dcd6c: add x0, x0, #0x9c0
  0xfffffff0270dd218: adrp x0, 0xfffffff027007000
- 0xfffffff0270dd21c: add x0, x0, #0x9c0
+ 0xfffffff0270dd21c: add x0, x0, #0x9c0
  0xfffffff0270de980: adrp x0, 0xfffffff027007000
- 0xfffffff0270de984: add x0, x0, #0x9c0
+ 0xfffffff0270de984: add x0, x0, #0x9c0
  0xfffffff0270de99c: adrp x0, 0xfffffff027007000
- 0xfffffff0270de9a0: add x0, x0, #0x9c0
+ 0xfffffff0270de9a0: add x0, x0, #0x9c0
  0xfffffff0270de9b8: adrp x0, 0xfffffff027007000
- 0xfffffff0270de9bc: add x0, x0, #0x9c0
+ 0xfffffff0270de9bc: add x0, x0, #0x9c0
  0xfffffff0270dea0c: adrp x0, 0xfffffff027007000
- 0xfffffff0270dea10: add x0, x0, #0x9c0
+ 0xfffffff0270dea10: add x0, x0, #0x9c0
```
##### `0xfffffff0270f1a54` → `0xfffffff0270f1a28` (178 → 178 instrs — refs: 'SPTM_KERNEL_ROOT_TABLE', 'max_page_count', 'page_count')
```diff
  0xfffffff0270f1b14: stp x22, x8, [sp, #0x18]
- 0xfffffff0270f1b18: mov w8, #0x407
+ 0xfffffff0270f1aec: mov w8, #0x406
  0xfffffff0270f1b5c: add x8, x8, #0x84b
- 0xfffffff0270f1b60: mov w9, #0x3ab
+ 0xfffffff0270f1b34: mov w9, #0x3aa
  0xfffffff0270f1bd4: add x8, x8, #0x88e
- 0xfffffff0270f1bd8: mov w9, #0x3e8
+ 0xfffffff0270f1bac: mov w9, #0x3e7
  0xfffffff0270f1c28: add x8, x8, #0x88e
- 0xfffffff0270f1c2c: mov w9, #0x3ef
+ 0xfffffff0270f1c00: mov w9, #0x3ee
  0xfffffff0270f1c7c: add x8, x8, #0x88e
- 0xfffffff0270f1c80: mov w9, #0x3f6
+ 0xfffffff0270f1c54: mov w9, #0x3f5
  0xfffffff0270f1cd4: stp x23, x21, [sp, #0x18]
- 0xfffffff0270f1cd8: mov w8, #0x40f
+ 0xfffffff0270f1cac: mov w8, #0x40e
```
##### `0xfffffff0270b1ff4` → `0xfffffff0270b1ff4` (271 → 271 instrs — refs: 'sptm_slide_region', '%s: Number of supported PAPT ranges has been exhausted', 'bootstrap_stage_enforce_before')
```diff
  0xfffffff0270b22b4: add x8, x8, #0xb34
- 0xfffffff0270b22b8: mov w9, #0x5ed
+ 0xfffffff0270b22b8: mov w9, #0x5ec
  0xfffffff0270b22d4: add x8, x8, #0xb34
- 0xfffffff0270b22d8: mov w9, #0x5f2
+ 0xfffffff0270b22d8: mov w9, #0x5f1
  0xfffffff0270b22f4: add x8, x8, #0xb34
- 0xfffffff0270b22f8: mov w9, #0x5fa
+ 0xfffffff0270b22f8: mov w9, #0x5f9
  0xfffffff0270b2314: add x8, x8, #0xb34
- 0xfffffff0270b2318: mov w9, #0x603
+ 0xfffffff0270b2318: mov w9, #0x602
  0xfffffff0270b235c: add x8, x8, #0x84b
- 0xfffffff0270b2360: mov w9, #0x3ab
+ 0xfffffff0270b2360: mov w9, #0x3aa
```
##### `0xfffffff0270cc308` → `0xfffffff0270cc308` (265 → 265 instrs — refs: 't8110dart_verify_sid_config', '%s: dart %p (%s:%u): DART instance %u: SID_CONFIG[%u] 0x%08x', 't8110dart_write_dart_reg')
```diff
  0xfffffff0270cc5c8: add x11, x8, #0x3e8
- 0xfffffff0270cc5cc: mov w8, #0xbf3
+ 0xfffffff0270cc5cc: mov w8, #0xbfa
  0xfffffff0270cc5d8: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cc5dc: add x10, x10, #0x232
+ 0xfffffff0270cc5dc: add x10, x10, #0x258
  0xfffffff0270cc604: add x9, x9, #0x6e1
- 0xfffffff0270cc608: mov w10, #0x1ad3
+ 0xfffffff0270cc608: mov w10, #0x1b03
  0xfffffff0270cc6b8: add x8, x8, #0x289
- 0xfffffff0270cc6bc: mov w11, #0xbfd
+ 0xfffffff0270cc6bc: mov w11, #0xc04
  0xfffffff0270cc6f4: add x8, x8, #0x3e8
- 0xfffffff0270cc6f8: mov w9, #0xc24
+ 0xfffffff0270cc6f8: mov w9, #0xc2b
```
##### `0xfffffff0270c4d18` → `0xfffffff0270c4d18` (305 → 305 instrs — refs: 'state', 't8110dart.c', 't8110dart_enable_translation')
```diff
  0xfffffff0270c4f1c: add x8, x8, #0x3e8
- 0xfffffff0270c4f20: mov w9, #0x1719
+ 0xfffffff0270c4f20: mov w9, #0x1749
  0xfffffff0270c5038: add x8, x8, #0x2f2
- 0xfffffff0270c503c: mov w9, #0x19f3
+ 0xfffffff0270c503c: mov w9, #0x1a23
  0xfffffff0270c5158: add x8, x8, #0x2fa
- 0xfffffff0270c515c: mov w11, #0x19fb
+ 0xfffffff0270c515c: mov w11, #0x1a2b
  0xfffffff0270c51a4: add x8, x8, #0x289
- 0xfffffff0270c51a8: mov w11, #0x19ee
+ 0xfffffff0270c51a8: mov w11, #0x1a1e
```
##### `0xfffffff0270ca4f8` → `0xfffffff0270ca4f8` (249 → 249 instrs — refs: 't8110dart_invalidate_tlb_by_dva', 'state', 't8110dart_invalidate_tlb')
```diff
  0xfffffff0270ca724: add x11, x8, #0x3e8
- 0xfffffff0270ca728: mov w8, #0xd40
+ 0xfffffff0270ca728: mov w8, #0xd47
  0xfffffff0270ca734: adrp x10, 0xfffffff02700b000
- 0xfffffff0270ca738: add x10, x10, #0x232
+ 0xfffffff0270ca738: add x10, x10, #0x258
  0xfffffff0270ca868: add x8, x8, #0x289
- 0xfffffff0270ca86c: mov w11, #0xce2
+ 0xfffffff0270ca86c: mov w11, #0xce9
  0xfffffff0270ca8a4: add x8, x8, #0x289
- 0xfffffff0270ca8a8: mov w11, #0xd0e
+ 0xfffffff0270ca8a8: mov w11, #0xd15
```
##### `0xfffffff0270d1cf4` → `0xfffffff0270d1cf4` (41 → 41 instrs — refs: 'state', 'dart_assert_prop_size', '/Library/Caches/com.apple.xbs/D00A7475-8825-468B-815B-6D2B66')
```diff
  0xfffffff0270d1d20: add x11, x8, #0x3e8
- 0xfffffff0270d1d24: mov w8, #0x2f1
+ 0xfffffff0270d1d24: mov w8, #0x2f8
  0xfffffff0270d1d30: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d1d34: add x10, x10, #0x232
+ 0xfffffff0270d1d34: add x10, x10, #0x258
  0xfffffff0270d1d6c: stp x0, x8, [sp, #0x20]
- 0xfffffff0270d1d70: mov w8, #0x2f4
+ 0xfffffff0270d1d70: mov w8, #0x2fb
  0xfffffff0270d1d7c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d1d80: add x10, x10, #0x232
+ 0xfffffff0270d1d80: add x10, x10, #0x258
```
##### `0xfffffff0270d1ec4` → `0xfffffff0270d1ec4` (720 → 720 instrs — refs: 'apf-bypass', '%s-%d', 'vm-base')
```diff
  0xfffffff0270d26e0: stp x9, x8, [sp, #0x20]
- 0xfffffff0270d26e4: mov w8, #0x32a
+ 0xfffffff0270d26e4: mov w8, #0x331
  0xfffffff0270d26f0: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d26f4: add x10, x10, #0x232
+ 0xfffffff0270d26f4: add x10, x10, #0x258
  0xfffffff0270d2880: add x8, x8, #0x6e1
- 0xfffffff0270d2884: mov w9, #0x1ad3
+ 0xfffffff0270d2884: mov w9, #0x1b03
  0xfffffff0270d2920: add x8, x8, #0x6e1
- 0xfffffff0270d2924: mov w9, #0x1adf
+ 0xfffffff0270d2924: mov w9, #0x1b0f
```
##### `0xfffffff0270ee590` → `0xfffffff0270ee578` (136 → 136 instrs — refs: 'sptm_last_phys', 'sptm_first_phys', 'root_pt')
```diff
  0xfffffff0270ee68c: add x8, x8, #0x344
- 0xfffffff0270ee690: mov w9, #0x359
+ 0xfffffff0270ee678: mov w9, #0x358
  0xfffffff0270ee6d4: stp x8, x9, [sp, #0x20]
- 0xfffffff0270ee6d8: mov w8, #0x362
+ 0xfffffff0270ee6c0: mov w8, #0x361
  0xfffffff0270ee720: add x8, x8, #0x344
- 0xfffffff0270ee724: mov w9, #0x372
+ 0xfffffff0270ee70c: mov w9, #0x371
  0xfffffff0270ee768: stp x19, x8, [sp, #0x18]
- 0xfffffff0270ee76c: mov w8, #0x379
+ 0xfffffff0270ee754: mov w8, #0x378
```
##### `0xfffffff0270ee7b0` → `0xfffffff0270ee798` (157 → 157 instrs — refs: 'SPTM_KERNEL_ROOT_TABLE', 'sptm_validation.h', 'validate_aligned_vaddr')
```diff
  0xfffffff0270ee888: stp x8, x20, [sp, #0x20]
- 0xfffffff0270ee88c: mov w8, #0x202
+ 0xfffffff0270ee874: mov w8, #0x201
  0xfffffff0270ee938: add x10, x10, #0x2d0
- 0xfffffff0270ee93c: mov w11, #0x1e2
+ 0xfffffff0270ee924: mov w11, #0x1e1
  0xfffffff0270ee984: add x8, x8, #0x5ec
- 0xfffffff0270ee988: mov w9, #0x1f0
+ 0xfffffff0270ee970: mov w9, #0x1ef
  0xfffffff0270ee9d8: stp x21, x20, [sp, #0x20]
- 0xfffffff0270ee9dc: mov w8, #0x20a
+ 0xfffffff0270ee9c4: mov w8, #0x209
```
##### `0xfffffff0270eef38` → `0xfffffff0270eef20` (105 → 105 instrs — refs: 'shared_root_pt', 'sptm_validation.h', 'acquire_shared_root_pt')
```diff
  0xfffffff0270eefb4: add x8, x8, #0x980
- 0xfffffff0270eefb8: mov w9, #0x2a2
+ 0xfffffff0270eefa0: mov w9, #0x2a1
  0xfffffff0270ef008: add x8, x8, #0x980
- 0xfffffff0270ef00c: mov w9, #0x2a8
+ 0xfffffff0270eeff4: mov w9, #0x2a7
  0xfffffff0270ef050: stp x8, x9, [sp, #0x20]
- 0xfffffff0270ef054: mov w8, #0x2b1
+ 0xfffffff0270ef03c: mov w8, #0x2b0
  0xfffffff0270ef094: stp x0, x8, [sp, #0x18]
- 0xfffffff0270ef098: mov w8, #0x2b7
+ 0xfffffff0270ef080: mov w8, #0x2b6
```
##### `0xfffffff0270ef0dc` → `0xfffffff0270ef0c4` (734 → 734 instrs — refs: 'crt_mapcnt_inc', 'release_shared_root_pt', 'release_root_pt')
```diff
  0xfffffff0270ef5ac: str x9, [sp, #0x30]
- 0xfffffff0270ef5b0: mov w9, #0x19a
+ 0xfffffff0270ef598: mov w9, #0x199
  0xfffffff0270ef5f8: add x8, x8, #0x5ec
- 0xfffffff0270ef5fc: mov w9, #0x24e
+ 0xfffffff0270ef5e4: mov w9, #0x24d
  0xfffffff0270ef6a8: add x8, x8, #0x5ec
- 0xfffffff0270ef6ac: mov w9, #0x25d
+ 0xfffffff0270ef694: mov w9, #0x25c
  0xfffffff0270ef6c8: add x8, x8, #0x5ec
- 0xfffffff0270ef6cc: mov w9, #0x262
+ 0xfffffff0270ef6b4: mov w9, #0x261
```
##### `0xfffffff0270f0e68` → `0xfffffff0270f0e3c` (106 → 106 instrs — refs: 'surt_frame', 'sptm_validation.h', 'acquire_surt_frame')
```diff
  0xfffffff0270f0ee8: add x8, x8, #0x6b2
- 0xfffffff0270f0eec: mov w9, #0x62b
+ 0xfffffff0270f0ec0: mov w9, #0x62a
  0xfffffff0270f0f3c: add x8, x8, #0x6b2
- 0xfffffff0270f0f40: mov w9, #0x631
+ 0xfffffff0270f0f14: mov w9, #0x630
  0xfffffff0270f0f84: stp x9, x10, [sp, #0x20]
- 0xfffffff0270f0f88: mov w9, #0x63a
+ 0xfffffff0270f0f5c: mov w9, #0x639
  0xfffffff0270f0fc8: stp x0, x8, [sp, #0x18]
- 0xfffffff0270f0fcc: mov w8, #0x640
+ 0xfffffff0270f0fa0: mov w8, #0x63f
```
##### `0xfffffff0270f5840` → `0xfffffff0270f5814` (105 → 105 instrs — refs: 'stage2_root_pt', 'sptm_validation.h', 'acquire_stage2_root_pt')
```diff
  0xfffffff0270f58bc: add x8, x8, #0xc79
- 0xfffffff0270f58c0: mov w9, #0x276
+ 0xfffffff0270f5894: mov w9, #0x275
  0xfffffff0270f5910: add x8, x8, #0xc79
- 0xfffffff0270f5914: mov w9, #0x27c
+ 0xfffffff0270f58e8: mov w9, #0x27b
  0xfffffff0270f5958: stp x8, x9, [sp, #0x20]
- 0xfffffff0270f595c: mov w8, #0x285
+ 0xfffffff0270f5930: mov w8, #0x284
  0xfffffff0270f599c: stp x0, x8, [sp, #0x18]
- 0xfffffff0270f59a0: mov w8, #0x28b
+ 0xfffffff0270f5974: mov w8, #0x28a
```
##### `0xfffffff0270b7b64` → `0xfffffff0270b7b64` (67 → 67 instrs — refs: 'chosen/hibernation', '/Library/Caches/com.apple.xbs/D00A7475-8825-468B-815B-6D2B66', 'chosen/hibernation node not found in DT for key')
```diff
  0xfffffff0270b7bac: adrp x0, 0xfffffff027007000
- 0xfffffff0270b7bb0: add x0, x0, #0x9c0
+ 0xfffffff0270b7bb0: add x0, x0, #0x9c0
  0xfffffff0270b7c0c: adrp x0, 0xfffffff027007000
- 0xfffffff0270b7c10: add x0, x0, #0x9c0
+ 0xfffffff0270b7c10: add x0, x0, #0x9c0
  0xfffffff0270b7c34: adrp x0, 0xfffffff027007000
- 0xfffffff0270b7c38: add x0, x0, #0x9c0
+ 0xfffffff0270b7c38: add x0, x0, #0x9c0
```
##### `0xfffffff0270c38b8` → `0xfffffff0270c38b8` (196 → 196 instrs — refs: 't8110dart_write_dart_reg', '%s: dart %p (%s:%u): Invalid DART instance %u', 'pio_write_verify_llc_err_inf_nrec')
```diff
  0xfffffff0270c3ac8: add x9, x9, #0x2f2
- 0xfffffff0270c3acc: mov w10, #0x189a
+ 0xfffffff0270c3acc: mov w10, #0x18ca
  0xfffffff0270c3b14: add x9, x9, #0x2f2
- 0xfffffff0270c3b18: mov w10, #0x189f
+ 0xfffffff0270c3b18: mov w10, #0x18cf
  0xfffffff0270c3b90: add x9, x9, #0x289
- 0xfffffff0270c3b94: mov w11, #0x1897
+ 0xfffffff0270c3b94: mov w11, #0x18c7
```
##### `0xfffffff0270c52cc` → `0xfffffff0270c52cc` (279 → 279 instrs — refs: 't8110dart_read_dart_reg', 't8110dart_write_dart_reg', '%s: dart %p (%s:%u): Invalid DART instance %u')
```diff
  0xfffffff0270c557c: add x9, x9, #0x2f2
- 0xfffffff0270c5580: mov w10, #0x19d2
+ 0xfffffff0270c5580: mov w10, #0x1a02
  0xfffffff0270c5678: add x8, x8, #0x2fa
- 0xfffffff0270c567c: mov w11, #0x19da
+ 0xfffffff0270c567c: mov w11, #0x1a0a
  0xfffffff0270c56f0: add x8, x8, #0x289
- 0xfffffff0270c56f4: mov w11, #0x19cd
+ 0xfffffff0270c56f4: mov w11, #0x19fd
```
##### `0xfffffff0270c8734` → `0xfffffff0270c8734` (64 → 64 instrs — refs: 'state', 't8110dart_write_piogw_reg', '%s: dart %p (%s:%u): Invalid PIOGW instance %u')
```diff
  0xfffffff0270c879c: str x8, [sp, #0x20]
- 0xfffffff0270c87a0: mov w8, #0x20f
+ 0xfffffff0270c87a0: mov w8, #0x216
  0xfffffff0270c87d8: str x8, [sp, #0x20]
- 0xfffffff0270c87dc: mov w8, #0x211
+ 0xfffffff0270c87dc: mov w8, #0x218
  0xfffffff0270c87e8: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c87ec: add x10, x10, #0x232
+ 0xfffffff0270c87ec: add x10, x10, #0x258
```
##### `0xfffffff0270c89b8` → `0xfffffff0270c89b8` (64 → 64 instrs — refs: 'state', 't8110dart_write_gapf_reg', '%s: dart %p (%s:%u): Invalid GAPF instance %u')
```diff
  0xfffffff0270c8a20: str x8, [sp, #0x20]
- 0xfffffff0270c8a24: mov w8, #0x1a5f
+ 0xfffffff0270c8a24: mov w8, #0x1a8f
  0xfffffff0270c8a5c: str x8, [sp, #0x20]
- 0xfffffff0270c8a60: mov w8, #0x1a61
+ 0xfffffff0270c8a60: mov w8, #0x1a91
  0xfffffff0270c8a6c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c8a70: add x10, x10, #0x232
+ 0xfffffff0270c8a70: add x10, x10, #0x258
```
##### `0xfffffff0270ca12c` → `0xfffffff0270ca12c` (243 → 243 instrs — refs: 'level', 'tte->raw', 't8110dart.c')
```diff
  0xfffffff0270ca3f0: add x8, x8, #0x131
- 0xfffffff0270ca3f4: mov w9, #0xf0c
+ 0xfffffff0270ca3f4: mov w9, #0xf13
  0xfffffff0270ca428: add x11, x8, #0x3e8
- 0xfffffff0270ca42c: mov w8, #0xefb
+ 0xfffffff0270ca42c: mov w8, #0xf02
  0xfffffff0270ca438: adrp x10, 0xfffffff02700b000
- 0xfffffff0270ca43c: add x10, x10, #0x232
+ 0xfffffff0270ca43c: add x10, x10, #0x258
```
##### `0xfffffff0270e5618` → `0xfffffff0270e5600` (197 → 197 instrs — refs: 'table_id', 'sptm_validation.h', 'validate_sptm_dispatch_table_id')
```diff
  0xfffffff0270e578c: add x9, x9, #0x89d
- 0xfffffff0270e5790: mov w10, #0x542
+ 0xfffffff0270e5778: mov w10, #0x541
  0xfffffff0270e589c: add x8, x8, #0x885
- 0xfffffff0270e58a0: mov w9, #0x574
+ 0xfffffff0270e5888: mov w9, #0x573
  0xfffffff0270e58e0: add x8, x8, #0x885
- 0xfffffff0270e58e4: mov w9, #0x585
+ 0xfffffff0270e58cc: mov w9, #0x584
```
##### `0xfffffff0270e5b5c` → `0xfffffff0270e5b44` (371 → 371 instrs — refs: 'dispatch.c', 'dispatch_state_machine', '%s(%s:%d) - txm_stack(%#llx), phys_type(%u), domain(%s), tab')
```diff
  0xfffffff0270e5f48: add x8, x8, #0x885
- 0xfffffff0270e5f4c: mov w9, #0xfa
+ 0xfffffff0270e5f34: mov w9, #0xf9
  0xfffffff0270e5fc0: add x8, x8, #0x885
- 0xfffffff0270e5fc4: mov w9, #0xff
+ 0xfffffff0270e5fac: mov w9, #0xfe
  0xfffffff0270e6118: mov w17, #0xd7e1
- 0xfffffff0270e611c: adr x30, 0xfffffff0270e6124
+ 0xfffffff0270e6104: adr x30, 0xfffffff0270e610c
```
##### `0xfffffff0270e7040` → `0xfffffff0270e7028` (23 → 23 instrs)
```diff
  0xfffffff0270e7058: mov x1, #0x0
- 0xfffffff0270e705c: adr x30, 0xfffffff0270e7064
+ 0xfffffff0270e7044: adr x30, 0xfffffff0270e704c
  0xfffffff0270e7070: mov x1, #0x0
- 0xfffffff0270e7074: adr x30, 0xfffffff0270e707c
+ 0xfffffff0270e705c: adr x30, 0xfffffff0270e7064
  0xfffffff0270e708c: mov x1, #0x0
- 0xfffffff0270e7090: adr x30, 0xfffffff0270e7098
+ 0xfffffff0270e7078: adr x30, 0xfffffff0270e7080
```
##### `0xfffffff0270ed9f0` → `0xfffffff0270ed9d8` (744 → 744 instrs — refs: 'page_paddr', 'sptm.c', 'sptm_map_page')
```diff
  0xfffffff0270ee150: add x8, x8, #0x5ec
- 0xfffffff0270ee154: mov w9, #0x225
+ 0xfffffff0270ee13c: mov w9, #0x224
  0xfffffff0270ee170: add x8, x8, #0x5ec
- 0xfffffff0270ee174: mov w9, #0x22a
+ 0xfffffff0270ee15c: mov w9, #0x229
  0xfffffff0270ee190: add x8, x8, #0x5ec
- 0xfffffff0270ee194: mov w9, #0x22f
+ 0xfffffff0270ee17c: mov w9, #0x22e
```
##### `0xfffffff0270b8820` → `0xfffffff0270b8820` (378 → 378 instrs — refs: '/Library/Caches/com.apple.xbs/D00A7475-8825-468B-815B-6D2B66', 'key is all-zero', 'key not found in DT')
```diff
  0xfffffff0270b8880: adrp x0, 0xfffffff027007000
- 0xfffffff0270b8884: add x0, x0, #0x9c0
+ 0xfffffff0270b8884: add x0, x0, #0x9c0
  0xfffffff0270b8df0: adrp x0, 0xfffffff027007000
- 0xfffffff0270b8df4: add x0, x0, #0x9c0
+ 0xfffffff0270b8df4: add x0, x0, #0x9c0
```
</details>
