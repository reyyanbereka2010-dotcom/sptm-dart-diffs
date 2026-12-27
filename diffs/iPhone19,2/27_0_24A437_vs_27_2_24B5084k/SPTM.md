# SPTM High-Level Diff: 27.0 (24A437) → 27.2 beta (24B5084k)

| Property | Old | New |
| :--- | :--- | :--- |
| **Binary Name** | `sptm.t8160.release` | `sptm.t8160.release` |
| **UUID** | `A85728E6-8156-3846-9D20-E5382EBD594A` | `362A7498-1916-3777-9428-73A103B5CA2A` |
| **File Size** | `1,261,600` B | `1,261,600` B |
| **Semantic Strings** | `2578` | `2587` (+11 / -2) |

## Segment & Section Deltas

| Section | Old Size | New Size | Delta |
| :--- | ---: | ---: | ---: |
| `__TEXT.__cstring` | `0x15f10` (89872) | `0x1604c` (90188) | `+316` |
| `__TEXT.__const` | `0xaa4` (2724) | `0xaa4` (2724) | `0` |
| `__TEXT.__binname` | `0x40` (64) | `0x40` (64) | `0` |
| `__TEXT.__chain_starts` | `0x14` (20) | `0x14` (20) | `0` |
| `__DATA_CONST.__const` | `0x7bf0` (31728) | `0x7bf8` (31736) | `+8` |
| `__LATE_CONST.__late_const` | `0x7c880` (510080) | `0x7c880` (510080) | `0` |
| `__TEXT_EXEC.__text` | `0x603e0` (394208) | `0x60438` (394296) | `+88` |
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
+ VIOLATION_NVME_ILLEGAL_HIBERNATION_QUEUE_LATCH
```

#### DART / IOMMU / UAT / SART (+2 / -0)

```diff
+ %s(%s:%d) - fte(%p), new_type(%s), page_flags(%u), read_refcnt(%d) iommu_read_refcnt(%u)

+ %s: %s: iommu_read_refcnt (0x%hhx) > read_refcnt(0x%x) for FTE %p
```

#### Dispatch / Retype / Locking (+2 / -1)

```diff
+ sptm_allow_vm_isa_internal_guests
+ sptm_is_iuou_or_iuos_device
- %s(%s:%d) - fte(%p), new_type(%s), page_flags(%u), read_refcnt(%d)

```

#### Other (+6 / -1)

```diff
+ %s: unexpected size %u for property '%s'
+ /chosen/manifest-properties
+ SPTM-820.40.18|2026-09-04:20:09:28.017559|
+ enforce_no_hib_latch
+ internal-use-only-unit
+ iuos
- SPTM-820.0.22|2026-08-08:13:24:32.076410|
```

### __TEXT_EXEC.__text Function Diff

- **Functions**: `595` → `596` (`identical=484`, `changed=111`, `added=1`, `removed=0`)

#### Changed Functions

| Old VA | New VA | Instrs (Old → New) | Changed Ops | Referenced Strings |
| :--- | :--- | :---: | ---: | :--- |
| `0xfffffff0270b7360` | `0xfffffff0270b7360` | `299 → 306` | `60` | `sptm_last_phys`, `sptm_first_phys`, `paddr`, `sptm_validation.h`, +22 more |
| `0xfffffff0270eab78` | `0xfffffff0270eab6c` | `172 → 176` | `37` | `cpu_page_tsd`, `%s: Type (%s) class of FTE (%p) does not match the type class of…`, `sptm_types.c`, `sk_types_retype_out`, +8 more |
| `0xfffffff0270c87d0` | `0xfffffff0270c8944` | `203 → 135` | `33` | `nvme_instance->allowed_functions`, `call`, `nvme.c`, `validate_nvme_call_allowed`, +18 more |
| `0xfffffff0270c9040` | `0xfffffff0270c8f88` | `330 → 140` | `32` | `nvme_instance->allowed_functions`, `call`, `nvme.c`, `validate_nvme_call_allowed`, +24 more |
| `0xfffffff0270c8e14` | `0xfffffff0270c8d80` | `139 → 130` | `29` | `nvme_instance->allowed_functions`, `call`, `nvme.c`, `validate_nvme_call_allowed`, +16 more |
| `0xfffffff0270ebac4` | `0xfffffff0270ebac8` | `150 → 165` | `29` | `cpu_page_tsd`, `%s: Type (%s) class of FTE (%p) does not match the type class of…`, `xnu_generic_retype_out`, `%s: %s: iommu_read_refcnt (0x%hhx) > read_refcnt(0x%x) for FTE %…`, +5 more |
| `0xfffffff0270c8380` | `0xfffffff0270c84d0` | `276 → 285` | `28` | `addr`, `nvme_validation.h`, `validate_nvme_page`, `%s(%s:%d) - %s(%#llx)\n`, +25 more |
| `0xfffffff0270d2ecc` | `0xfffffff0270d2eb0` | `1669 → 1673` | `28` | `state->power_state`, `dart_id`, `t8110dart.c`, `sptm_t8110dart_powerup`, +60 more |
| `0xfffffff0270c8afc` | `0xfffffff0270c8b60` | `198 → 136` | `25` | `paddr`, `sptm_internal.h`, `enforce_paddr_managed`, `%s(%s:%d) - %s(%#llx)\n`, +19 more |
| `0xfffffff0270c5054` | `0xfffffff0270c51a4` | `221 → 221` | `20` | `cpu_page_tsd`, `%s: Type (%s) class of FTE (%p) does not match the type class of…`, `rc32_dec`, `%s: refcnt underflow: rc %p old_value %lld value %lld`, +6 more |
| `0xfffffff0270be460` | `0xfffffff0270be47c` | `1685 → 1762` | `18` | `random-seed`, `cl4-entropy`, `/chosen`, `kernel-ctrr-to-be-enabled`, +93 more |
| `0xfffffff0270b0584` | `0xfffffff0270b0584` | `422 → 423` | `17` | `(null)` |
| `0xfffffff0270c9688` | `0xfffffff0270c9668` | `526 → 526` | `15` | `nvme_instance->allowed_functions`, `call`, `nvme.c`, `validate_nvme_call_allowed`, +19 more |
| `0xfffffff0270c7fcc` | `0xfffffff0270c811c` | `237 → 237` | `14` | `nvme_instance->allowed_functions`, `call`, `nvme.c`, `validate_nvme_call_allowed`, +20 more |
| `0xfffffff0270c9ec0` | `0xfffffff0270c9ea0` | `472 → 472` | `14` | `addr`, `nvme_validation.h`, `validate_nvme_page`, `%s(%s:%d) - %s(%#llx)\n`, +29 more |
| `0xfffffff0270ca620` | `0xfffffff0270ca600` | `154 → 154` | `14` | `nvme_instance->allowed_functions`, `call`, `nvme.c`, `validate_nvme_call_allowed`, +3 more |
| `0xfffffff0270ca888` | `0xfffffff0270ca868` | `626 → 627` | `14` | `NVMe`, `/defaults`, `nvme-iboot-sptm-security`, `/arm-io`, +29 more |
| `0xfffffff0270d9924` | `0xfffffff0270d9918` | `1045 → 1045` | `14` | `/chosen`, `debug-enabled`, `dart-clock-protection`, `dart-ps-wr-dis-entries`, +31 more |
| `0xfffffff0270f01b4` | `0xfffffff0270f01f4` | `213 → 219` | `14` | `sptm_iommus.c`, `iommu_update_page_refcount`, `%s(%s:%d) - fte(%p), fte->type(%s), current_iommu(%u)\n`, `current_iommu`, +6 more |
| `0xfffffff0270f3150` | `0xfffffff0270f31a8` | `2094 → 2094` | `14` | `/Library/Caches/com.apple.xbs/3454016F-F0CD-411F-B531-A062C46CCE…`, `Could not find device tree in handoff region`, `!(io_range->flags & HIB_PHYS_RANGE_FLAG_PROHIBITED)`, `chosen/memory-map`, +54 more |
| `0xfffffff0270da978` | `0xfffffff0270da96c` | `3351 → 3351` | `11` | `dart-id`, `name`, `dart-sep`, `txm-secure-channel-base`, +168 more |
| `0xfffffff0270f62e4` | `0xfffffff0270f633c` | `1822 → 1822` | `9` | `key-sptm-ctrr`, `key-xnu-ctrr`, `key-exclave-original`, `key-exclave`, +36 more |
| `0xfffffff0270e6d24` | `0xfffffff0270e6d18` | `3402 → 3402` | `6` | `/`, `/defaults`, `pmap-io-ranges`, `dynamic iboot`, +97 more |
| `0xfffffff0270ed470` | `0xfffffff0270ed4b0` | `333 → 333` | `6` | `sptm_types.c`, `refcounts_update_page_op`, `%s(%s:%d) - pt_fte(%p), fte(%p), fte->type(%s), old_wx_refcnt(%d…`, `%s(%s:%d) - pt_fte(%p), fte(%p), fte->type(%s), old_ro_refcnt(%d…`, +12 more |
| `0xfffffff0270d4e84` | `0xfffffff0270d4e78` | `689 → 689` | `5` | `t8110dart_read_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `down`, `sptm_t8110dart_disable_clock_protection`, +31 more |
| `0xfffffff0270efdac` | `0xfffffff0270efdec` | `258 → 258` | `5` | `current_iommu`, `%s: Unexpected Dispatch ID %llu`, `sptm_iommus.c`, `iommu_register_mapping`, +12 more |
| `0xfffffff0270d0eb0` | `0xfffffff0270d0e94` | `302 → 302` | `4` | `state`, `t8110dart.c`, `t8110dart_enable_translation`, `%s(%s:%d) - %s(%#llx)\n`, +20 more |
| `0xfffffff0270d49e8` | `0xfffffff0270d49dc` | `102 → 102` | `4` | `t8110dart_set_ps_wr_dis`, `/Library/Caches/com.apple.xbs/3454016F-F0CD-411F-B531-A062C46CCE…`, `%s: dart %s:%s:%d: Failed to set WR_DIS bit`, `dart_ps_wr_dis_map`, +6 more |
| `0xfffffff0270ecdcc` | `0xfffffff0270ece0c` | `284 → 284` | `4` | `table_acquire_if_present`, `%s: Incorrect level set in page table FTE`, `%s: NULL ptep pointer`, `cpu_root_table_tsd`, +14 more |
| `0xfffffff0270b780c` | `0xfffffff0270b7828` | `161 → 161` | `3` | `uat_instance->mode`, `info_type`, `uat_validation.c`, `validate_uat_get_info_type`, +4 more |
| `0xfffffff0270c3b24` | `0xfffffff0270c3c74` | `67 → 67` | `3` | `chosen/hibernation`, `/Library/Caches/com.apple.xbs/3454016F-F0CD-411F-B531-A062C46CCE…`, `chosen/hibernation node not found in DT for key`, `key has unexpected size`, +2 more |
| `0xfffffff0270c9568` | `0xfffffff0270c9548` | `72 → 72` | `3` | `nvme_instance->allowed_functions`, `call`, `nvme.c`, `validate_nvme_call_allowed`, +7 more |
| `0xfffffff0270cf008` | `0xfffffff0270cefec` | `210 → 210` | `3` | `gen3_tlbi_cmd_payload_insert_field`, `/Library/Caches/com.apple.xbs/3454016F-F0CD-411F-B531-A062C46CCE…`, `%s: dart %s:%s:%d: error, value (0x%016llx_%016llx) exceeds fiel…`, `gen3_dart_tlbi_aperture_base`, +10 more |
| `0xfffffff0270cfb24` | `0xfffffff0270cfb08` | `195 → 195` | `3` | `t8110dart_write_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `pio_write_synchronize_serror`, `%s: Deferred SError detected: vaddr: %p, value: 0x%016llx_%016ll…`, +13 more |
| `0xfffffff0270d1458` | `0xfffffff0270d143c` | `272 → 272` | `3` | `t8110dart_write_dart_reg`, `pio_write_synchronize_serror`, `%s: Deferred SError detected: vaddr: %p, value: 0x%016llx_%016ll…`, `t8110dart_read_dart_reg`, +17 more |
| `0xfffffff0270d4b80` | `0xfffffff0270d4b74` | `66 → 66` | `3` | `state`, `t8110dart_write_gapf_reg`, `%s: dart %p (%s:%u): Invalid GAPF instance %u`, `state->gapfs[instance].register_base`, +5 more |
| `0xfffffff0270ddfa4` | `0xfffffff0270ddf98` | `715 → 715` | `3` | `apf-bypass`, `%s-%d`, `vm-base`, `vm-size`, +33 more |
| `0xfffffff0270eae28` | `0xfffffff0270eae2c` | `114 → 114` | `3` | `tag_storage_paddr`, `tag_storage_fte`, `paddr`, `fte`, +6 more |
| `0xfffffff0270ec354` | `0xfffffff0270ec394` | `261 → 261` | `3` | `sptm_types.c`, `shared_region_alloc`, `%s(%s:%d)`, `supported_geometries[stage]`, +19 more |
| `0xfffffff0270ef538` | `0xfffffff0270ef578` | `145 → 145` | `3` | `paddr`, `fte->iommu_page.iommu_id`, `iommu_id`, `sptm_iommus.c`, +10 more |
| `0xfffffff0270f0810` | `0xfffffff0270f0868` | `132 → 132` | `3` | `XNU_CPUTRACE_VA_BUFFER`, `iommu_set_page_pinned_state`, `%s: Only CPUTrace is allowed to call %s() with type %u - %s/%s`, `sptm_types.c`, +8 more |
| `0xfffffff0270f2bf4` | `0xfffffff0270f2c4c` | `23 → 23` | `3` | — |
| `0xfffffff0270c4780` | `0xfffffff0270c48d0` | `362 → 362` | `2` | `/Library/Caches/com.apple.xbs/3454016F-F0CD-411F-B531-A062C46CCE…`, `key is all-zero`, `key not found in DT`, `/Library/Caches/com.apple.xbs/2DC20043-D59F-4C6A-88F0-0DCCBADDC5…` |
| `0xfffffff0270cea48` | `0xfffffff0270cea2c` | `60 → 60` | `2` | `state`, `t8110dart_write_dart_reg`, `/Library/Caches/com.apple.xbs/3454016F-F0CD-411F-B531-A062C46CCE…`, `%s: dart %s:%s:%d: %s == NULL`, +4 more |
| `0xfffffff0270cfe30` | `0xfffffff0270cfe14` | `162 → 162` | `2` | `t8110dart_write_smmu_reg`, `%s: dart %p (%s:%u): Invalid SMMU instance %u`, `pio_write_synchronize_serror`, `%s: Deferred SError detected: vaddr: %p, value: 0x%016llx_%016ll…`, +10 more |
| `0xfffffff0270d13a0` | `0xfffffff0270d1384` | `17 → 17` | `2` | `state`, `t8110dart_sid_is_valid`, `/Library/Caches/com.apple.xbs/3454016F-F0CD-411F-B531-A062C46CCE…`, `%s: dart %s:%s:%d: %s == NULL`, +1 more |
| `0xfffffff0270d1414` | `0xfffffff0270d13f8` | `17 → 17` | `2` | `state`, `t8110dart_sid_is_valid_apf_remap`, `/Library/Caches/com.apple.xbs/3454016F-F0CD-411F-B531-A062C46CCE…`, `%s: dart %s:%s:%d: %s == NULL`, +1 more |
| `0xfffffff0270d1898` | `0xfffffff0270d187c` | `1216 → 1216` | `2` | `t8110dart_init_instance`, `%s: dart %p (%s:%u): DART instance %u uses dual-vc-llt-workaroun…`, `t8110dart_verify_dapf_preconfiguration`, `%s: dart %p (%s:%u): DART instance %u: APF not locked`, +54 more |
| `0xfffffff0270d2db8` | `0xfffffff0270d2d9c` | `69 → 69` | `2` | `state`, `t8110dart_read_dapf_reg`, `/Library/Caches/com.apple.xbs/3454016F-F0CD-411F-B531-A062C46CCE…`, `%s: dart %s:%s:%d: %s == NULL`, +5 more |
| `0xfffffff0270d4c88` | `0xfffffff0270d4c7c` | `74 → 74` | `2` | `state`, `t8110dart_write_dapf_reg`, `/Library/Caches/com.apple.xbs/3454016F-F0CD-411F-B531-A062C46CCE…`, `%s: dart %s:%s:%d: %s == NULL`, +5 more |
| `0xfffffff0270d4db0` | `0xfffffff0270d4da4` | `53 → 53` | `2` | `state`, `t8110dart_read_dart_reg`, `/Library/Caches/com.apple.xbs/3454016F-F0CD-411F-B531-A062C46CCE…`, `%s: dart %s:%s:%d: %s == NULL`, +4 more |
| `0xfffffff0270d6904` | `0xfffffff0270d68f8` | `1059 → 1059` | `2` | `addr`, `t8110dart.c`, `t8110dart_addr_to_te_phy`, `%s(%s:%d) - %s(%#llx)\n`, +44 more |
| `0xfffffff0270d8250` | `0xfffffff0270d8244` | `257 → 257` | `2` | `t8110dart_verify_sid_config`, `%s: dart %p (%s:%u): DART instance %u: SID_CONFIG[%u] 0x%08x doe…`, `t8110dart_write_dart_reg`, `pio_write_synchronize_serror`, +19 more |
| `0xfffffff0270d8654` | `0xfffffff0270d8648` | `700 → 700` | `2` | `target_level`, `level`, `tte->raw`, `t8110dart.c`, +28 more |
| `0xfffffff0270dddd4` | `0xfffffff0270dddc8` | `41 → 41` | `2` | `state`, `dart_assert_prop_size`, `/Library/Caches/com.apple.xbs/3454016F-F0CD-411F-B531-A062C46CCE…`, `%s: dart %s:%s:%d: %s == NULL`, +3 more |
| `0xfffffff0270ebd80` | `0xfffffff0270ebdc0` | `200 → 200` | `2` | `cpu_root_table_tsd`, `%s: Type (%s) class of FTE (%p) does not match the type class of…`, `sptm_types.c`, `cpu_root_table_retype_out`, +9 more |
| `0xfffffff0270ecb0c` | `0xfffffff0270ecb4c` | `89 → 89` | `2` | `sptm_types.c`, `frame_acquire`, `%s(%s:%d) - fte(%p), paddr(%#llx), fte->type(%s), fte->in_flight…`, `INVALID_FRAME_TYPE` |
| `0xfffffff0270f0508` | `0xfffffff0270f0560` | `194 → 194` | `2` | `current_iommu`, `iommu_unregister_mapping`, `%s: IOMMU %s (%d): attempted to unregister illegal mapping`, `sptm_iommus.c`, +10 more |
| `0xfffffff0270ffbdc` | `0xfffffff0270ffc34` | `500 → 500` | `2` | `start_vaddr`, `user_tt_fte->type`, `leaf_pt_fte->type`, `sanitize_integer(shared_root_pt_U.UNSAFE_VALUE)`, +33 more |
| `0xfffffff027100554` | `0xfffffff0271005ac` | `467 → 467` | `2` | `user_tte`, `user_ttep`, `user_tt_fte`, `sptm.c`, +24 more |
| … | … | … | … | _51 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 111)</i></summary>

##### `0xfffffff0270b7360` → `0xfffffff0270b7360` (299 → 306 instrs — refs: 'sptm_last_phys', 'sptm_first_phys', 'paddr')
```diff
  0xfffffff0270b7398: ccmp x0, x9, #0x2, hs
- 0xfffffff0270b739c: b.hs 0xfffffff0270b7744
+ 0xfffffff0270b739c: b.hs 0xfffffff0270b7760
  0xfffffff0270b73a8: cmn w8, #0x81
- 0xfffffff0270b73ac: b.ls 0xfffffff0270b7764
+ 0xfffffff0270b73ac: b.ls 0xfffffff0270b7780
  0xfffffff0270b73b0: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270b73b4: cbz x8, 0xfffffff0270b77ac
+ 0xfffffff0270b73b4: cbz x8, 0xfffffff0270b77c8
  0xfffffff0270b73c4: cmp x0, x9
- 0xfffffff0270b73c8: b.lo 0xfffffff0270b77b4
+ 0xfffffff0270b73c8: b.lo 0xfffffff0270b77d0
  0xfffffff0270b73cc: cmp x0, x10
- 0xfffffff0270b73d0: b.hs 0xfffffff0270b77b4
+ 0xfffffff0270b73d0: b.hs 0xfffffff0270b77d0
  0xfffffff0270b73f8: adrp x12, 0xfffffff02709d000
- 0xfffffff0270b73fc: mov w14, #0x3
- 0xfffffff0270b7400: adrp x15, 0xfffffff02709d000
- 0xfffffff0270b7404: add x15, x15, #0x1a8
+ 0xfffffff0270b73fc: mov w13, #0x3
+ 0xfffffff0270b7400: mov w15, #0x2
+ 0xfffffff0270b7404: adrp x16, 0xfffffff02709d000
+ 0xfffffff0270b7408: add x16, x16, #0x1a8
  0xfffffff0270b7408: ldr x8, [x22, x9, lsl #3]
- 0xfffffff0270b740c: ldr x13, [x19, #0x208]
- 0xfffffff0270b7410: ldr x16, [x20, #0x210]
- 0xfffffff0270b7414: and x17, x8, #0x3fff
- 0xfffffff0270b7418: cmp x17, #0x0
- 0xfffffff0270b741c: ccmp x8, x13, #0x0, eq
- 0xfffffff0270b7420: ccmp x8, x16, #0x2, hs
- 0xfffffff0270b7424: b.hs 0xfffffff0270b7550
- 0xfffffff0270b7428: mov w17, #0x0
- 0xfffffff0270b742c: sub x13, x8, x13
- 0xfffffff0270b7430: lsr x13, x13, #14
- 0xfffffff0270b7434: ldr x16, [x10, #0x538]
- 0xfffffff0270b7438: add x13, x16, w13, uxtw #4
- 0xfffffff0270b743c: casah w17, w23, [x13]
- 0xfffffff0270b7440: ldrb w16, [x13, #0x2]
- 0xfffffff0270b7444: cmp w17, #0x0
- 0xfffffff0270b7448: b.ne 0xfffffff0270b75a0
- 0xfffffff0270b744c: cmp w16, #0xb
- 0xfffffff0270b7450: b.ne 0xfffffff0270b75ec
- 0xfffffff0270b7454: ldrb w16, [x11, #0x871]
- 0xfffffff0270b7458: cmp w16, #0x3
- 0xfffffff0270b745c: b.ne 0xfffffff0270b7634
- 0xfffffff0270b7460: ldr w17, [x13, #0x8]
- 0xfffffff0270b7464: ldr w16, [x13, #0xc]
- 0xfffffff0270b7468: orr w0, w17, w16
- 0xfffffff0270b746c: cbnz w0, 0xfffffff0270b7660
- 0xfffffff0270b7470: <unknown>
- 0xfffffff0270b7474: orr x16, x8, #0x1000
- 0xfffffff0270b7478: <unknown>
- 0xfffffff0270b747c: orr x16, x8, #0x2000
- 0xfffffff0270b7480: <unknown>
- 0xfffffff0270b7484: orr x16, x8, #0x3000
- 0xfffffff0270b7488: <unknown>
- 0xfffffff0270b748c: dsb osh
- 0xfffffff0270b7490: ldr x16, [x15]
- 0xfffffff0270b7494: subs x16, x8, x16
- 0xfffffff0270b7498: b.lo 0xfffffff0270b76c4
- 0xfffffff0270b749c: ldr x17, [x15, #0x8]
- 0xfffffff0270b74a0: cmp x8, x17
- 0xfffffff0270b74a4: b.hi 0xfffffff0270b76c4
- 0xfffffff0270b74a8: lsr x17, x16, #16
- 0xfffffff0270b74ac: lsr x16, x16, #13
- 0xfffffff0270b74b0: ldr x0, [x12, #0x198]
- 0xfffffff0270b74b4: ldrb w0, [x0, x17]
- 0xfffffff0270b74b8: and w1, w16, #0x6
- 0xfffffff0270b74bc: and x16, x16, #0x6
- 0xfffffff0270b74c0: lsl w2, w14, w16
- 0xfffffff0270b74c4: and w16, w0, #0xff
- 0xfffffff0270b74c8: lsr w16, w16, w1
- 0xfffffff0270b74cc: and w16, w16, #0x3
- 0xfffffff0270b74d0: ldr x3, [x12, #0x198]
- 0xfffffff0270b74d4: cmp w16, #0x3
+ 0xfffffff0270b7410: ldr x14, [x19, #0x208]
+ 0xfffffff0270b7414: ldr x17, [x20, #0x210]
+ 0xfffffff0270b7418: and x0, x8, #0x3fff
+ 0xfffffff0270b741c: cmp x0, #0x0
+ 0xfffffff0270b7420: ccmp x8, x14, #0x0, eq
+ 0xfffffff0270b7424: ccmp x8, x17, #0x2, hs
+ 0xfffffff0270b7428: b.hs 0xfffffff0270b756c
+ 0xfffffff0270b742c: mov w0, #0x0
+ 0xfffffff0270b7430: sub x14, x8, x14
+ 0xfffffff0270b7434: lsr x14, x14, #14
+ 0xfffffff0270b7438: ldr x17, [x10, #0x538]
+ 0xfffffff0270b743c: add x14, x17, w14, uxtw #4
+ 0xfffffff0270b7440: casah w0, w23, [x14]
+ 0xfffffff0270b7444: ldrb w17, [x14, #0x2]
+ 0xfffffff0270b7448: cmp w0, #0x0
+ 0xfffffff0270b744c: b.ne 0xfffffff0270b75bc
+ 0xfffffff0270b7450: cmp w17, #0xb
+ 0xfffffff0270b7454: b.ne 0xfffffff0270b7608
+ 0xfffffff0270b7458: ldrb w17, [x11, #0x871]
+ 0xfffffff0270b745c: cmp w17, #0x3
+ 0xfffffff0270b7460: b.ne 0xfffffff0270b7650
+ 0xfffffff0270b7464: ldr w0, [x14, #0x8]
+ 0xfffffff0270b7468: ldr w17, [x14, #0xc]
+ 0xfffffff0270b746c: orr w1, w0, w17
+ 0xfffffff0270b7470: cbnz w1, 0xfffffff0270b767c
+ 0xfffffff0270b7474: ldrb w17, [x14, #0x4]
+ 0xfffffff0270b7478: tbnz w17, #0x1, 0xfffffff0270b7528
+ 0xfffffff0270b747c: ldr x17, [x16]
+ 0xfffffff0270b7480: subs x17, x8, x17
+ 0xfffffff0270b7484: b.lo 0xfffffff0270b76e0
+ 0xfffffff0270b7488: ldr x0, [x16, #0x8]
+ 0xfffffff0270b748c: cmp x8, x0
+ 0xfffffff0270b7490: b.hi 0xfffffff0270b76e0
+ 0xfffffff0270b7494: lsr x0, x17, #16
+ 0xfffffff0270b7498: lsr x17, x17, #13
+ 0xfffffff0270b749c: ldr x1, [x12, #0x198]
+ 0xfffffff0270b74a0: ldrb w1, [x1, x0]
+ 0xfffffff0270b74a4: and w2, w17, #0x6
+ 0xfffffff0270b74a8: and x17, x17, #0x6
+ 0xfffffff0270b74ac: lsl w3, w13, w17
+ 0xfffffff0270b74b0: and w17, w1, #0xff
+ 0xfffffff0270b74b4: lsr w17, w17, w2
+ 0xfffffff0270b74b8: and w17, w17, #0x3
+ 0xfffffff0270b74bc: ldr x4, [x12, #0x198]
+ 0xfffffff0270b74c0: cmp w17, #0x3
  ... (60 changed ops total, truncated)
```
##### `0xfffffff0270eab78` → `0xfffffff0270eab6c` (172 → 176 instrs — refs: 'cpu_page_tsd', '%s: Type (%s) class of FTE (%p) does not match the type clas', 'sptm_types.c')
```diff
  0xfffffff0270eaba4: cmp w9, #0x3
- 0xfffffff0270eaba8: b.ne 0xfffffff0270eac70
+ 0xfffffff0270eab9c: b.ne 0xfffffff0270eac74
  0xfffffff0270eabac: ldr w9, [x0, #0xc]
- 0xfffffff0270eabb0: cbnz w9, 0xfffffff0270eaca8
- 0xfffffff0270eabb4: sub w9, w1, #0x40
+ 0xfffffff0270eaba4: cbnz w9, 0xfffffff0270eacac
+ 0xfffffff0270eaba8: sub w9, w1, #0x42
+ 0xfffffff0270eabac: cmn w9, #0x3
+ 0xfffffff0270eabb0: b.hi 0xfffffff0270eac44
+ 0xfffffff0270eabb4: cmp w8, #0x43
+ 0xfffffff0270eabb8: b.eq 0xfffffff0270eabc4
+ 0xfffffff0270eabbc: ldr w9, [x0, #0x8]
+ 0xfffffff0270eabc0: cbnz w9, 0xfffffff0270eacf0
+ 0xfffffff0270eabc4: add x8, x0, #0x4
+ 0xfffffff0270eabc8: mov w9, #-0x5
+ 0xfffffff0270eabcc: ldclralb w9, w9, [x8]
+ 0xfffffff0270eabd0: ldarb w8, [x8]
+ 0xfffffff0270eabd4: cmp w1, #0xb
+ 0xfffffff0270eabd8: b.ne 0xfffffff0270eac64
+ 0xfffffff0270eabdc: tbz w8, #0x2, 0xfffffff0270eac64
+ 0xfffffff0270eabe0: mov x20, x0
+ 0xfffffff0270eabe4: bl 0xfffffff0270eae2c
+ 0xfffffff0270eabe8: ldrb w9, [x0, #0x2]
+ 0xfffffff0270eabec: add x8, x9, x9, lsl #3
+ 0xfffffff0270eabf0: addpt x8, x19, x8, lsl #4
+ 0xfffffff0270eabf4: ldrb w8, [x8, #0x1]
+ 0xfffffff0270eabf8: cmp w8, #0x4
+ 0xfffffff0270eabfc: b.ne 0xfffffff0270ead4c
+ 0xfffffff0270eac00: add x8, x0, #0x8
+ 0xfffffff0270eac04: mov w9, #-0x1
+ 0xfffffff0270eac08: ldadd w9, w9, [x8]
+ 0xfffffff0270eac0c: cbz w9, 0xfffffff0270ead78
+ 0xfffffff0270eac10: mov w8, #-0x2
+ 0xfffffff0270eac14: ldaddlh w8, w8, [x0]
+ 0xfffffff0270eac18: cbz w8, 0xfffffff0270ead98
+ 0xfffffff0270eac1c: tbnz w8, #0x0, 0xfffffff0270ead98
+ 0xfffffff0270eac20: mov x8, x20
+ 0xfffffff0270eac24: ldrb w10, [x20, #0x2]
+ 0xfffffff0270eac28: add x9, x10, x10, lsl #3
+ 0xfffffff0270eac2c: addpt x9, x19, x9, lsl #4
+ 0xfffffff0270eac30: ldrb w9, [x9, #0x1]
  ... (37 changed ops total, truncated)
```
##### `0xfffffff0270c87d0` → `0xfffffff0270c8944` (203 → 135 instrs — refs: 'nvme_instance->allowed_functions', 'call', 'nvme.c')
```diff
  0xfffffff0270c87e0: add x29, sp, #0x60
- 0xfffffff0270c87e4: adrp x20, 0xfffffff02709c000
- 0xfffffff0270c87e8: ldr x9, [x20, #0x650]
- 0xfffffff0270c87ec: ldr w8, [x9, #0x14]
- 0xfffffff0270c87f0: tbz w8, #0x7, 0xfffffff0270c8930
+ 0xfffffff0270c8958: adrp x19, 0xfffffff02709c000
+ 0xfffffff0270c895c: ldr x9, [x19, #0x650]
+ 0xfffffff0270c8960: ldr w8, [x9, #0x1c]
+ 0xfffffff0270c8964: tbz w8, #0x7, 0xfffffff0270c8a48
  0xfffffff0270c87f4: mov w10, #0x0
- 0xfffffff0270c87f8: add x8, x9, #0xdbf
+ 0xfffffff0270c896c: add x8, x9, #0xdc7
  0xfffffff0270c8800: casab w10, w9, [x8]
- 0xfffffff0270c8804: ldr x8, [x20, #0x650]
+ 0xfffffff0270c8978: ldr x8, [x19, #0x650]
  0xfffffff0270c8808: cmp w10, #0x0
- 0xfffffff0270c880c: b.ne 0xfffffff0270c8a5c
- 0xfffffff0270c8810: ldr x9, [x8, #0xdb0]
- 0xfffffff0270c8814: cmn x9, #0x1
- 0xfffffff0270c8818: ccmp x0, x9, #0x4, ne
- 0xfffffff0270c881c: b.ne 0xfffffff0270c8abc
- 0xfffffff0270c8820: ldr x10, [x8, #0xd68]
- 0xfffffff0270c8824: cmp x0, x10
- 0xfffffff0270c8828: b.lo 0xfffffff0270c883c
- 0xfffffff0270c882c: ldr x11, [x8, #0xd70]
- 0xfffffff0270c8830: add x10, x11, x10
- 0xfffffff0270c8834: cmp x0, x10
- 0xfffffff0270c8838: b.lo 0xfffffff0270c885c
- 0xfffffff0270c883c: adrp x10, 0xfffffff02709e000
- 0xfffffff0270c8840: ldr x10, [x10, #0x208]
- 0xfffffff0270c8844: cmp x0, x10
- 0xfffffff0270c8848: b.lo 0xfffffff0270c8a24
- 0xfffffff0270c884c: adrp x10, 0xfffffff02709e000
- 0xfffffff0270c8850: ldr x10, [x10, #0x210]
- 0xfffffff0270c8854: cmp x0, x10
- 0xfffffff0270c8858: b.hs 0xfffffff0270c8a24
- 0xfffffff0270c885c: tst x0, #0xfff
- 0xfffffff0270c8860: b.ne 0xfffffff0270c8980
- 0xfffffff0270c8864: cmn x9, #0x1
- 0xfffffff0270c8868: b.ne 0xfffffff0270c8884
- 0xfffffff0270c886c: str x0, [x8, #0xdb0]
- 0xfffffff0270c8870: mov x19, x0
- 0xfffffff0270c8874: mov w1, #0x2
+ 0xfffffff0270c8980: b.ne 0xfffffff0270c8b00
+ 0xfffffff0270c8984: ldr w9, [x8, #0x18]
+ 0xfffffff0270c8988: add w9, w9, #0x1
+ 0xfffffff0270c898c: ubfiz x2, x9, #4, #32
+ 0xfffffff0270c8990: add x1, x8, #0xdb8
  ... (33 changed ops total, truncated)
```
##### `0xfffffff0270c9040` → `0xfffffff0270c8f88` (330 → 140 instrs — refs: 'nvme_instance->allowed_functions', 'call', 'nvme.c')
```diff
  0xfffffff0270c9040: pacibsp
- 0xfffffff0270c9044: sub sp, sp, #0x90
- 0xfffffff0270c9048: stp x24, x23, [sp, #0x50]
- 0xfffffff0270c904c: stp x22, x21, [sp, #0x60]
- 0xfffffff0270c9050: stp x20, x19, [sp, #0x70]
- 0xfffffff0270c9054: stp x29, x30, [sp, #0x80]
- 0xfffffff0270c9058: add x29, sp, #0x80
- 0xfffffff0270c905c: adrp x21, 0xfffffff02709c000
- 0xfffffff0270c9060: ldr x9, [x21, #0x650]
- 0xfffffff0270c9064: ldr w8, [x9, #0x14]
- 0xfffffff0270c9068: tbz w8, #0x4, 0xfffffff0270c9314
- 0xfffffff0270c906c: mov w8, #0x0
- 0xfffffff0270c9070: add x9, x9, #0xdbc
- 0xfffffff0270c9074: mov w10, #0x1
- 0xfffffff0270c9078: casab w8, w10, [x9]
- 0xfffffff0270c907c: cmp w8, #0x0
- 0xfffffff0270c9080: b.ne 0xfffffff0270c9468
- 0xfffffff0270c9084: cmp w1, #0xfff
- 0xfffffff0270c9088: b.hs 0xfffffff0270c94cc
- 0xfffffff0270c908c: cmp w3, #0xfff
- 0xfffffff0270c9090: b.hs 0xfffffff0270c94d4
- 0xfffffff0270c9094: orr w8, w1, w3, lsl #16
- 0xfffffff0270c9098: ldr x9, [x21, #0x650]
- 0xfffffff0270c909c: ldr w10, [x9, #0xd88]
- 0xfffffff0270c90a0: cmn w10, #0x1
- 0xfffffff0270c90a4: ccmp w8, w10, #0x4, ne
- 0xfffffff0270c90a8: b.ne 0xfffffff0270c9364
- 0xfffffff0270c90ac: mov x19, x2
- 0xfffffff0270c90b0: str w8, [x9, #0xd88]
- 0xfffffff0270c90b4: ldr x10, [x9, #0xd80]
- 0xfffffff0270c90b8: mrs x9, DAIF
- 0xfffffff0270c90bc: mvn w11, w9
- 0xfffffff0270c90c0: tst x11, #0x1c0
+ 0xfffffff0270c8f8c: sub sp, sp, #0x60
+ 0xfffffff0270c8f90: stp x29, x30, [sp, #0x50]
+ 0xfffffff0270c8f94: add x29, sp, #0x50
+ 0xfffffff0270c8f98: adrp x8, 0xfffffff02709c000
+ 0xfffffff0270c8f9c: ldr x10, [x8, #0x650]
+ 0xfffffff0270c8fa0: ldr w9, [x10, #0x1c]
+ 0xfffffff0270c8fa4: tbz w9, #0x5, 0xfffffff0270c9060
+ 0xfffffff0270c8fa8: mov w9, #0x0
+ 0xfffffff0270c8fac: add x10, x10, #0xdc5
+ 0xfffffff0270c8fb0: mov w11, #0x1
+ 0xfffffff0270c8fb4: casab w9, w11, [x10]
+ 0xfffffff0270c8fb8: ldr x10, [x8, #0x650]
+ 0xfffffff0270c8fbc: cmp w9, #0x0
+ 0xfffffff0270c8fc0: b.ne 0xfffffff0270c9110
+ 0xfffffff0270c8fc4: ldr w9, [x10, #0x10]
+ 0xfffffff0270c8fc8: cmp w0, w9
+ 0xfffffff0270c8fcc: b.hi 0xfffffff0270c9170
+ 0xfffffff0270c8fd0: cmp w1, w9
+ 0xfffffff0270c8fd4: b.hi 0xfffffff0270c9178
+ 0xfffffff0270c8fd8: orr w9, w0, w1, lsl #16
+ 0xfffffff0270c8fdc: ldr w11, [x10, #0xda8]
+ 0xfffffff0270c8fe0: cmn w11, #0x1
+ 0xfffffff0270c8fe4: ccmp w9, w11, #0x4, ne
+ 0xfffffff0270c8fe8: b.ne 0xfffffff0270c90b0
+ 0xfffffff0270c8fec: str w9, [x10, #0xda8]
+ 0xfffffff0270c8ff0: stp w0, w1, [x10, #0x14]
+ 0xfffffff0270c8ff4: ldr x10, [x10, #0xd88]
+ 0xfffffff0270c8ff8: mrs x11, DAIF
+ 0xfffffff0270c8ffc: mvn w12, w11
+ 0xfffffff0270c9000: tst x12, #0x1c0
  ... (32 changed ops total, truncated)
```
##### `0xfffffff0270c8e14` → `0xfffffff0270c8d80` (139 → 130 instrs — refs: 'nvme_instance->allowed_functions', 'call', 'nvme.c')
```diff
  0xfffffff0270c8e14: pacibsp
- 0xfffffff0270c8e18: sub sp, sp, #0x60
- 0xfffffff0270c8e1c: stp x29, x30, [sp, #0x50]
- 0xfffffff0270c8e20: add x29, sp, #0x50
- 0xfffffff0270c8e24: adrp x8, 0xfffffff02709c000
- 0xfffffff0270c8e28: ldr x10, [x8, #0x650]
- 0xfffffff0270c8e2c: ldr w9, [x10, #0x14]
- 0xfffffff0270c8e30: tbz w9, #0x5, 0xfffffff0270c8ee8
- 0xfffffff0270c8e34: mov w9, #0x0
- 0xfffffff0270c8e38: add x10, x10, #0xdbd
- 0xfffffff0270c8e3c: mov w11, #0x1
- 0xfffffff0270c8e40: casab w9, w11, [x10]
- 0xfffffff0270c8e44: ldr x10, [x8, #0x650]
- 0xfffffff0270c8e48: cmp w9, #0x0
- 0xfffffff0270c8e4c: b.ne 0xfffffff0270c8f98
- 0xfffffff0270c8e50: ldr w9, [x10, #0x10]
- 0xfffffff0270c8e54: cmp w0, w9
- 0xfffffff0270c8e58: b.hi 0xfffffff0270c8ff8
- 0xfffffff0270c8e5c: cmp w1, w9
- 0xfffffff0270c8e60: b.hi 0xfffffff0270c9000
- 0xfffffff0270c8e64: orr w9, w0, w1, lsl #16
- 0xfffffff0270c8e68: ldr w11, [x10, #0xda0]
- 0xfffffff0270c8e6c: cmn w11, #0x1
- 0xfffffff0270c8e70: ccmp w9, w11, #0x4, ne
- 0xfffffff0270c8e74: b.ne 0xfffffff0270c8f38
- 0xfffffff0270c8e78: str w9, [x10, #0xda0]
- 0xfffffff0270c8e7c: ldr x10, [x10, #0xd80]
- 0xfffffff0270c8e80: mrs x11, DAIF
- 0xfffffff0270c8e84: mvn w12, w11
- 0xfffffff0270c8e88: tst x12, #0x1c0
+ 0xfffffff0270c8d84: sub sp, sp, #0x70
+ 0xfffffff0270c8d88: stp x20, x19, [sp, #0x50]
+ 0xfffffff0270c8d8c: stp x29, x30, [sp, #0x60]
+ 0xfffffff0270c8d90: add x29, sp, #0x60
+ 0xfffffff0270c8d94: adrp x19, 0xfffffff02709c000
+ 0xfffffff0270c8d98: ldr x9, [x19, #0x650]
+ 0xfffffff0270c8d9c: ldr w8, [x9, #0x1c]
+ 0xfffffff0270c8da0: tbz w8, #0x6, 0xfffffff0270c8e70
+ 0xfffffff0270c8da4: mov w10, #0x0
+ 0xfffffff0270c8da8: add x8, x9, #0xdc6
+ 0xfffffff0270c8dac: mov w9, #0x1
+ 0xfffffff0270c8db0: casab w10, w9, [x8]
+ 0xfffffff0270c8db4: ldr x8, [x19, #0x650]
+ 0xfffffff0270c8db8: cmp w10, #0x0
+ 0xfffffff0270c8dbc: b.ne 0xfffffff0270c8f28
+ 0xfffffff0270c8dc0: ldr w9, [x8, #0x14]
+ 0xfffffff0270c8dc4: add w9, w9, #0x1
+ 0xfffffff0270c8dc8: ubfiz x2, x9, #6, #32
+ 0xfffffff0270c8dcc: add x1, x8, #0xdb0
+ 0xfffffff0270c8dd0: bl 0xfffffff0270c8b60
+ 0xfffffff0270c8dd4: ldr x8, [x19, #0x650]
+ 0xfffffff0270c8dd8: ldr x8, [x8, #0xd88]
+ 0xfffffff0270c8ddc: mrs x9, DAIF
+ 0xfffffff0270c8de0: mvn w10, w9
+ 0xfffffff0270c8de4: tst x10, #0x1c0
  ... (29 changed ops total, truncated)
```
##### `0xfffffff0270ebac4` → `0xfffffff0270ebac8` (150 → 165 instrs — refs: 'cpu_page_tsd', '%s: Type (%s) class of FTE (%p) does not match the type clas', 'xnu_generic_retype_out')
```diff
  0xfffffff0270ebaec: cmp w8, #0x3
- 0xfffffff0270ebaf0: b.ne 0xfffffff0270ebb64
+ 0xfffffff0270ebaf4: b.ne 0xfffffff0270ebb84
  0xfffffff0270ebaf4: ldr w8, [x0, #0x8]
- 0xfffffff0270ebaf8: ldr w10, [x0, #0xc]
- 0xfffffff0270ebafc: ldrb w9, [x0, #0x4]
- 0xfffffff0270ebb00: mov w11, w1
- 0xfffffff0270ebb04: mov w12, #0x1
- 0xfffffff0270ebb08: lsl x12, x12, x11
- 0xfffffff0270ebb0c: tst x11, #0x40
- 0xfffffff0270ebb10: csel x11, x12, xzr, ne
- 0xfffffff0270ebb14: csel x12, xzr, x12, ne
- 0xfffffff0270ebb18: mov x13, #0xc000
- 0xfffffff0270ebb1c: movk x13, #0x201, lsl #16
- 0xfffffff0270ebb20: movk x13, #0x400, lsl #32
- 0xfffffff0270ebb24: and x12, x12, x13
- 0xfffffff0270ebb28: and x11, x11, #0x8
- 0xfffffff0270ebb2c: orr x11, x12, x11
- 0xfffffff0270ebb30: tst w9, #0x3
- 0xfffffff0270ebb34: ccmp x11, #0x0, #0x4, eq
- 0xfffffff0270ebb38: and w9, w9, #0xff
- 0xfffffff0270ebb3c: ccmp w8, #0x0, #0x4, eq
- 0xfffffff0270ebb40: b.ne 0xfffffff0270ebb9c
- 0xfffffff0270ebb44: cbnz w10, 0xfffffff0270ebbec
- 0xfffffff0270ebb48: tbnz w9, #0x1, 0xfffffff0270ebc30
+ 0xfffffff0270ebafc: ldr w11, [x0, #0xc]
+ 0xfffffff0270ebb00: ldrb w10, [x0, #0x4]
+ 0xfffffff0270ebb04: ldrb w9, [x0, #0x5]
+ 0xfffffff0270ebb08: cmp w8, w9
+ 0xfffffff0270ebb0c: b.lt 0xfffffff0270ebbbc
+ 0xfffffff0270ebb10: and w12, w10, #0xfe
+ 0xfffffff0270ebb14: cmp w8, w9
+ 0xfffffff0270ebb18: csel w12, w12, w10, eq
+ 0xfffffff0270ebb1c: mov w10, w1
+ 0xfffffff0270ebb20: mov w13, #0x1
+ 0xfffffff0270ebb24: lsl x13, x13, x10
+ 0xfffffff0270ebb28: tst x10, #0x40
+ 0xfffffff0270ebb2c: csel x10, x13, xzr, ne
+ 0xfffffff0270ebb30: csel x13, xzr, x13, ne
+ 0xfffffff0270ebb34: mov x14, #0xc000
+ 0xfffffff0270ebb38: movk x14, #0x201, lsl #16
+ 0xfffffff0270ebb3c: movk x14, #0x400, lsl #32
+ 0xfffffff0270ebb40: and x13, x13, x14
+ 0xfffffff0270ebb44: and x10, x10, #0x8
+ 0xfffffff0270ebb48: orr x13, x13, x10
+ 0xfffffff0270ebb4c: and w10, w12, #0xff
+ 0xfffffff0270ebb50: tst w12, #0x3
+ 0xfffffff0270ebb54: ccmp x13, #0x0, #0x4, eq
+ 0xfffffff0270ebb58: cset w12, eq
+ 0xfffffff0270ebb5c: cbz w8, 0xfffffff0270ebb64
+ 0xfffffff0270ebb60: cbnz w12, 0xfffffff0270ebbdc
+ 0xfffffff0270ebb64: cbnz w11, 0xfffffff0270ebc2c
+ 0xfffffff0270ebb68: tbnz w10, #0x1, 0xfffffff0270ebc70
  ... (29 changed ops total, truncated)
```
##### `0xfffffff0270c8380` → `0xfffffff0270c84d0` (276 → 285 instrs — refs: 'addr', 'nvme_validation.h', 'validate_nvme_page')
```diff
  0xfffffff0270c8380: pacibsp
- 0xfffffff0270c8384: sub sp, sp, #0x90
- 0xfffffff0270c8388: stp x24, x23, [sp, #0x50]
- 0xfffffff0270c838c: stp x22, x21, [sp, #0x60]
- 0xfffffff0270c8390: stp x20, x19, [sp, #0x70]
- 0xfffffff0270c8394: stp x29, x30, [sp, #0x80]
- 0xfffffff0270c8398: add x29, sp, #0x80
+ 0xfffffff0270c84d4: sub sp, sp, #0x80
+ 0xfffffff0270c84d8: stp x22, x21, [sp, #0x50]
+ 0xfffffff0270c84dc: stp x20, x19, [sp, #0x60]
+ 0xfffffff0270c84e0: stp x29, x30, [sp, #0x70]
+ 0xfffffff0270c84e4: add x29, sp, #0x70
  0xfffffff0270c83a0: ldr x8, [x20, #0x650]
- 0xfffffff0270c83a4: ldr w9, [x8, #0x14]
- 0xfffffff0270c83a8: tbz w9, #0x8, 0xfffffff0270c85e0
- 0xfffffff0270c83ac: ldrb w9, [x8, #0xff2]
- 0xfffffff0270c83b0: tbz w9, #0x0, 0xfffffff0270c8630
+ 0xfffffff0270c84f0: ldr w9, [x8, #0x1c]
+ 0xfffffff0270c84f4: tbz w9, #0x8, 0xfffffff0270c8724
+ 0xfffffff0270c84f8: ldrb w9, [x8, #0xffa]
+ 0xfffffff0270c84fc: tbz w9, #0x0, 0xfffffff0270c8774
  0xfffffff0270c83b4: mov w9, #0x0
- 0xfffffff0270c83b8: add x8, x8, #0xdc0
+ 0xfffffff0270c8504: add x8, x8, #0xdc8
  0xfffffff0270c83c8: cmp w9, #0x0
- 0xfffffff0270c83cc: b.ne 0xfffffff0270c86dc
+ 0xfffffff0270c8518: b.ne 0xfffffff0270c8850
  0xfffffff0270c83d0: ldr w9, [x8, #0x10]
- 0xfffffff0270c83d4: lsl w10, w9, #14
- 0xfffffff0270c83d8: cmp x1, x10
- 0xfffffff0270c83dc: b.ne 0xfffffff0270c873c
- 0xfffffff0270c83e0: ldr x9, [x8, #0x1000]
- 0xfffffff0270c83e4: cmn x9, #0x1
- 0xfffffff0270c83e8: ccmp x0, x9, #0x4, ne
- 0xfffffff0270c83ec: b.ne 0xfffffff0270c877c
- 0xfffffff0270c83f0: cbz w10, 0xfffffff0270c8494
- 0xfffffff0270c83f4: lsr x21, x10, #14
- 0xfffffff0270c83f8: ldr x11, [x8, #0xd68]
- 0xfffffff0270c83fc: adrp x10, 0xfffffff02709e000
- 0xfffffff0270c8400: ldr x12, [x10, #0x208]
- 0xfffffff0270c8404: adrp x10, 0xfffffff02709e000
- 0xfffffff0270c8408: ldr x13, [x10, #0x210]
- 0xfffffff0270c840c: and x14, x0, #0xfff
- 0xfffffff0270c8410: and x15, x0, #0x3000
+ 0xfffffff0270c8520: lsl w9, w9, #14
+ 0xfffffff0270c8524: cmp x1, x9
+ 0xfffffff0270c8528: b.ne 0xfffffff0270c88b0
+ 0xfffffff0270c852c: mov x19, x0
+ 0xfffffff0270c8530: ldr x10, [x8, #0x1008]
+ 0xfffffff0270c8534: cmn x10, #0x1
+ 0xfffffff0270c8538: ccmp x19, x10, #0x4, ne
+ 0xfffffff0270c853c: b.ne 0xfffffff0270c88f0
+ 0xfffffff0270c8540: lsr x21, x9, #14
+ 0xfffffff0270c8544: cbz w9, 0xfffffff0270c85a8
+ 0xfffffff0270c8548: ldr x11, [x8, #0xd70]
+ 0xfffffff0270c854c: adrp x12, 0xfffffff02709e000
+ 0xfffffff0270c8550: ldr x13, [x12, #0x208]
+ 0xfffffff0270c8554: and x14, x19, #0xfff
+ 0xfffffff0270c8558: and x15, x19, #0x3000
  ... (28 changed ops total, truncated)
```
##### `0xfffffff0270d2ecc` → `0xfffffff0270d2eb0` (1669 → 1673 instrs — refs: 'state->power_state', 'dart_id', 't8110dart.c')
```diff
  0xfffffff0270d2f04: cmp w0, w8
- 0xfffffff0270d2f08: b.eq 0xfffffff0270d4748
+ 0xfffffff0270d2eec: b.eq 0xfffffff0270d473c
  0xfffffff0270d2f14: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270d2f18: cbz x8, 0xfffffff0270d4788
+ 0xfffffff0270d2efc: cbz x8, 0xfffffff0270d477c
  0xfffffff0270d2f40: cmp w10, #0x0
- 0xfffffff0270d2f44: b.ne 0xfffffff0270d488c
+ 0xfffffff0270d2f28: b.ne 0xfffffff0270d4880
  0xfffffff0270d2f70: add x9, x9, #0x3a0
- 0xfffffff0270d2f74: mov w10, #0x17da
+ 0xfffffff0270d2f58: mov w10, #0x17e4
  0xfffffff0270d2fac: ldrb w8, [x19, #0xc1c]
- 0xfffffff0270d2fb0: tbz w8, #0x0, 0xfffffff0270d414c
+ 0xfffffff0270d2f94: tbz w8, #0x0, 0xfffffff0270d4124
  0xfffffff0270d2fb4: ldr w8, [x19, #0xbe8]
- 0xfffffff0270d2fb8: cbz w8, 0xfffffff0270d3158
+ 0xfffffff0270d2f9c: cbz w8, 0xfffffff0270d3124
  0xfffffff0270d2fcc: mov w28, #0x1124
- 0xfffffff0270d2fd0: b 0xfffffff0270d3000
- 0xfffffff0270d2fd4: ldr w8, [x8, #0x4]
- 0xfffffff0270d2fd8: orr w3, w8, #0x1
- 0xfffffff0270d2fdc: mov x0, x19
- 0xfffffff0270d2fe0: mov x1, x20
- 0xfffffff0270d2fe4: mov w2, #0x4
- 0xfffffff0270d2fe8: bl 0xfffffff0270d48e0
- 0xfffffff0270d2fec: ldr w8, [x19, #0xbe8]
- 0xfffffff0270d2ff0: ldr x11, [sp, #0x78]
+ 0xfffffff0270d2fb4: b 0xfffffff0270d2fc4
  0xfffffff0270d2ff8: cmp x20, x8
- 0xfffffff0270d2ffc: b.hs 0xfffffff0270d3158
+ 0xfffffff0270d2fc0: b.hs 0xfffffff0270d3124
  0xfffffff0270d3004: ldr x9, [x25]
- 0xfffffff0270d3008: cbz x9, 0xfffffff0270d313c
+ 0xfffffff0270d2fcc: cbz x9, 0xfffffff0270d41dc
  0xfffffff0270d312c: cmp x20, x8
- 0xfffffff0270d3130: b.hs 0xfffffff0270d432c
+ 0xfffffff0270d30f4: b.hs 0xfffffff0270d4320
  0xfffffff0270d3134: ldr x8, [x25]
- 0xfffffff0270d3138: cbnz x8, 0xfffffff0270d2fd4
- 0xfffffff0270d313c: adrp x8, 0xfffffff02700f000
- 0xfffffff0270d3140: add x8, x8, #0x8c
- 0xfffffff0270d3144: str x8, [sp, #0x20]
- 0xfffffff0270d3148: mov w8, #0x224
- 0xfffffff0270d314c: adrp x9, 0xfffffff02700f000
- 0xfffffff0270d3150: add x9, x9, #0x44
- 0xfffffff0270d3154: b 0xfffffff0270d4274
+ 0xfffffff0270d30fc: cbz x8, 0xfffffff0270d41dc
+ 0xfffffff0270d3100: ldr w8, [x8, #0x4]
+ 0xfffffff0270d3104: orr w3, w8, #0x1
+ 0xfffffff0270d3108: mov x0, x19
+ 0xfffffff0270d310c: mov x1, x20
+ 0xfffffff0270d3110: mov w2, #0x4
+ 0xfffffff0270d3114: bl 0xfffffff0270d48d4
+ 0xfffffff0270d3118: ldr w8, [x19, #0xbe8]
+ 0xfffffff0270d311c: ldr x11, [sp, #0x78]
+ 0xfffffff0270d3120: b 0xfffffff0270d2fb8
  ... (28 changed ops total, truncated)
```
##### `0xfffffff0270c8afc` → `0xfffffff0270c8b60` (198 → 136 instrs — refs: 'paddr', 'sptm_internal.h', 'enforce_paddr_managed')
```diff
  0xfffffff0270c8afc: pacibsp
- 0xfffffff0270c8b00: sub sp, sp, #0x70
- 0xfffffff0270c8b04: stp x20, x19, [sp, #0x50]
- 0xfffffff0270c8b08: stp x29, x30, [sp, #0x60]
- 0xfffffff0270c8b0c: add x29, sp, #0x60
- 0xfffffff0270c8b10: adrp x20, 0xfffffff02709c000
- 0xfffffff0270c8b14: ldr x9, [x20, #0x650]
- 0xfffffff0270c8b18: ldr w8, [x9, #0x14]
- 0xfffffff0270c8b1c: tbz w8, #0x6, 0xfffffff0270c8c48
- 0xfffffff0270c8b20: mov w10, #0x0
- 0xfffffff0270c8b24: add x8, x9, #0xdbe
- 0xfffffff0270c8b28: mov w9, #0x1
- 0xfffffff0270c8b2c: casab w10, w9, [x8]
- 0xfffffff0270c8b30: ldr x8, [x20, #0x650]
- 0xfffffff0270c8b34: cmp w10, #0x0
- 0xfffffff0270c8b38: b.ne 0xfffffff0270c8d74
- 0xfffffff0270c8b3c: ldr x9, [x8, #0xda8]
+ 0xfffffff0270c8b64: sub sp, sp, #0x60
+ 0xfffffff0270c8b68: stp x22, x21, [sp, #0x30]
+ 0xfffffff0270c8b6c: stp x20, x19, [sp, #0x40]
+ 0xfffffff0270c8b70: stp x29, x30, [sp, #0x50]
+ 0xfffffff0270c8b74: add x29, sp, #0x50
+ 0xfffffff0270c8b78: mov x19, x0
+ 0xfffffff0270c8b7c: ldr x9, [x1]
  0xfffffff0270c8b40: cmn x9, #0x1
- 0xfffffff0270c8b44: ccmp x0, x9, #0x4, ne
- 0xfffffff0270c8b48: b.ne 0xfffffff0270c8dd4
- 0xfffffff0270c8b4c: ldr x10, [x8, #0xd68]
- 0xfffffff0270c8b50: cmp x0, x10
+ 0xfffffff0270c8b84: ccmp x19, x9, #0x4, ne
+ 0xfffffff0270c8b88: b.ne 0xfffffff0270c8d40
+ 0xfffffff0270c8b8c: adrp x8, 0xfffffff02709c000
+ 0xfffffff0270c8b90: ldr x8, [x8, #0x650]
+ 0xfffffff0270c8b94: ldr x10, [x8, #0xd70]
+ 0xfffffff0270c8b98: cmp x19, x10
  0xfffffff0270c8b54: b.lo 0xfffffff0270c8b68
- 0xfffffff0270c8b58: ldr x11, [x8, #0xd70]
+ 0xfffffff0270c8ba0: ldr x11, [x8, #0xd78]
  0xfffffff0270c8b5c: add x10, x11, x10
- 0xfffffff0270c8b60: cmp x0, x10
- 0xfffffff0270c8b64: b.lo 0xfffffff0270c8b88
+ 0xfffffff0270c8ba8: cmp x19, x10
+ 0xfffffff0270c8bac: b.lo 0xfffffff0270c8bcc
  ... (25 changed ops total, truncated)
```
##### `0xfffffff0270c5054` → `0xfffffff0270c51a4` (221 → 221 instrs — refs: 'cpu_page_tsd', '%s: Type (%s) class of FTE (%p) does not match the type clas', 'rc32_dec')
```diff
  0xfffffff0270c51c8: mov x20, #0x0
- 0xfffffff0270c51cc: mov w21, #0x645
+ 0xfffffff0270c531c: mov w21, #0x64d
  0xfffffff0270c51dc: ldr w9, [x8, #0x10]
- 0xfffffff0270c51e0: sub x10, x21, #0x644
+ 0xfffffff0270c5330: sub x10, x21, #0x64c
  0xfffffff0270c51ec: b.hs 0xfffffff0270c5298
- 0xfffffff0270c51f0: add x8, x8, #0x19
+ 0xfffffff0270c5340: add x8, x8, #0x21
  0xfffffff0270c51fc: ldr x8, [x19, #0x650]
- 0xfffffff0270c5200: add x9, x8, #0x746
+ 0xfffffff0270c5350: add x9, x8, #0x74e
  0xfffffff0270c5204: strh wzr, [x9, x20, lsl #1]
- 0xfffffff0270c5208: add x9, x8, #0x140
+ 0xfffffff0270c5358: add x9, x8, #0x148
  0xfffffff0270c520c: str w22, [x9, x20, lsl #2]
- 0xfffffff0270c5210: ldr x8, [x8, #0x120]
+ 0xfffffff0270c5360: ldr x8, [x8, #0x128]
  0xfffffff0270c5220: ldr x8, [x19, #0x650]
- 0xfffffff0270c5224: ldrb w9, [x8, #0x18]
+ 0xfffffff0270c5374: ldrb w9, [x8, #0x20]
  0xfffffff0270c5228: tbz w9, #0x0, 0xfffffff0270c5250
- 0xfffffff0270c522c: add x8, x8, #0x544
+ 0xfffffff0270c537c: add x8, x8, #0x54c
  0xfffffff0270c5234: stlrb wzr, [x8]
+ 0xfffffff0270c5388: ldr x8, [x19, #0x650]
+ 0xfffffff0270c538c: ldr x8, [x8, #0x138]
+ 0xfffffff0270c5390: addpt x0, x8, x20, lsl #7
+ 0xfffffff0270c5394: mov w1, #0x80
+ 0xfffffff0270c5398: bl 0xfffffff0270b23f4
  0xfffffff0270c524c: ldr x8, [x19, #0x650]
- 0xfffffff0270c5250: ldr x8, [x8, #0x128]
- 0xfffffff0270c5254: addpt x0, x8, x20, lsl #7
- 0xfffffff0270c5258: mov w1, #0x80
- 0xfffffff0270c525c: bl 0xfffffff0270b23f0
- 0xfffffff0270c5260: ldr x8, [x19, #0x650]
- 0xfffffff0270c5264: ldrb w9, [x8, #0x18]
+ 0xfffffff0270c53b4: ldrb w9, [x8, #0x20]
  0xfffffff0270c5268: tbz w9, #0x0, 0xfffffff0270c51d8
- 0xfffffff0270c526c: add x8, x8, #0x544
+ 0xfffffff0270c53bc: add x8, x8, #0x54c
  ... (20 changed ops total, truncated)
```
##### `0xfffffff0270be460` → `0xfffffff0270be47c` (1685 → 1762 instrs — refs: 'random-seed', 'cl4-entropy', '/chosen')
```diff
  0xfffffff0270be460: pacibsp
- 0xfffffff0270be464: sub sp, sp, #0xd0
- 0xfffffff0270be468: stp x28, x27, [sp, #0x70]
- 0xfffffff0270be46c: stp x26, x25, [sp, #0x80]
- 0xfffffff0270be470: stp x24, x23, [sp, #0x90]
- 0xfffffff0270be474: stp x22, x21, [sp, #0xa0]
- 0xfffffff0270be478: stp x20, x19, [sp, #0xb0]
- 0xfffffff0270be47c: stp x29, x30, [sp, #0xc0]
- 0xfffffff0270be480: add x29, sp, #0xc0
+ 0xfffffff0270be480: sub sp, sp, #0xe0
+ 0xfffffff0270be484: stp x28, x27, [sp, #0x80]
+ 0xfffffff0270be488: stp x26, x25, [sp, #0x90]
+ 0xfffffff0270be48c: stp x24, x23, [sp, #0xa0]
+ 0xfffffff0270be490: stp x22, x21, [sp, #0xb0]
+ 0xfffffff0270be494: stp x20, x19, [sp, #0xc0]
+ 0xfffffff0270be498: stp x29, x30, [sp, #0xd0]
+ 0xfffffff0270be49c: add x29, sp, #0xd0
  0xfffffff0270be4c0: ldsetl x8, x8, [x21]
- 0xfffffff0270be4c4: tbnz w8, #0x0, 0xfffffff0270bfc48
+ 0xfffffff0270be4e0: tbnz w8, #0x0, 0xfffffff0270bfd70
  0xfffffff0270be4f8: ldapr x8, [x21]
- 0xfffffff0270be4fc: tbnz w8, #0x8, 0xfffffff0270bfc68
+ 0xfffffff0270be518: tbnz w8, #0x8, 0xfffffff0270bfd90
  0xfffffff0270be56c: cmp x0, #0xc0
- 0xfffffff0270be570: b.ne 0xfffffff0270bfc8c
+ 0xfffffff0270be58c: b.ne 0xfffffff0270bfdb4
  0xfffffff0270be598: b.ne 0xfffffff0270be610
- 0xfffffff0270be59c: str xzr, [sp, #0x60]
- 0xfffffff0270be5a0: str wzr, [sp, #0x58]
+ 0xfffffff0270be5b8: stur xzr, [x29, #-0x60]
+ 0xfffffff0270be5bc: str wzr, [sp, #0x60]
  0xfffffff0270be5b4: add x1, x1, #0xb9b
- 0xfffffff0270be5b8: add x2, sp, #0x60
- 0xfffffff0270be5bc: add x3, sp, #0x58
+ 0xfffffff0270be5d4: sub x2, x29, #0x60
+ 0xfffffff0270be5d8: add x3, sp, #0x60
  0xfffffff0270be5c8: b.ne 0xfffffff0270be610
- 0xfffffff0270be5cc: ldr w8, [sp, #0x58]
+ 0xfffffff0270be5e8: ldr w8, [sp, #0x60]
  0xfffffff0270be5d0: cmp w8, #0x4
- 0xfffffff0270be5d4: b.ne 0xfffffff0270bfcf4
- 0xfffffff0270be5d8: ldr x8, [sp, #0x60]
+ 0xfffffff0270be5f0: b.ne 0xfffffff0270bfe1c
+ 0xfffffff0270be5f4: ldur x8, [x29, #-0x60]
  ... (18 changed ops total, truncated)
```
##### `0xfffffff0270b0584` → `0xfffffff0270b0584` (422 → 423 instrs — refs: '(null)')
```diff
  0xfffffff0270b05f4: cmp x9, x8
- 0xfffffff0270b05f8: b.ne 0xfffffff0270b0aac
+ 0xfffffff0270b05f8: b.ne 0xfffffff0270b0ab0
  0xfffffff0270b0658: ldrb w9, [x19]
- 0xfffffff0270b065c: cbz w9, 0xfffffff0270b0a74
+ 0xfffffff0270b065c: cbz w9, 0xfffffff0270b0a78
  0xfffffff0270b06e4: cbnz w8, 0xfffffff0270b0658
- 0xfffffff0270b06e8: b 0xfffffff0270b0aa8
+ 0xfffffff0270b06e8: b 0xfffffff0270b0aac
  0xfffffff0270b0748: cmp w8, #0x68
- 0xfffffff0270b074c: b.eq 0xfffffff0270b0a60
+ 0xfffffff0270b074c: b.eq 0xfffffff0270b0a4c
  0xfffffff0270b0774: cmp w8, w9
- 0xfffffff0270b0778: b.eq 0xfffffff0270b0a54
+ 0xfffffff0270b0778: b.eq 0xfffffff0270b0a40
  0xfffffff0270b07ac: mov w5, #0xa
- 0xfffffff0270b07b0: b 0xfffffff0270b090c
+ 0xfffffff0270b07b0: b 0xfffffff0270b08f8
  0xfffffff0270b07f0: str w9, [sp, #0x18]
- 0xfffffff0270b07f4: tbnz w8, #0x0, 0xfffffff0270b09f8
+ 0xfffffff0270b07f4: tbnz w8, #0x0, 0xfffffff0270b09e4
  0xfffffff0270b0800: mov x5, x0
- 0xfffffff0270b0804: b 0xfffffff0270b0a18
+ 0xfffffff0270b0804: b 0xfffffff0270b0a04
  0xfffffff0270b081c: mov w5, #0x8
- 0xfffffff0270b0820: b 0xfffffff0270b09c4
+ 0xfffffff0270b0820: b 0xfffffff0270b09b0
  0xfffffff0270b0844: ldr w9, [x9]
- 0xfffffff0270b0848: tbnz w8, #0x0, 0xfffffff0270b09e4
+ 0xfffffff0270b0848: tbnz w8, #0x0, 0xfffffff0270b09d0
  0xfffffff0270b0850: cbnz w10, 0xfffffff0270b05e4
- 0xfffffff0270b0854: tbz w9, #0x1f, 0xfffffff0270b086c
- 0xfffffff0270b0858: tbnz w8, #0x6, 0xfffffff0270b05e4
- 0xfffffff0270b085c: and w8, w8, w22
- 0xfffffff0270b0860: orr w8, w8, #0x40
- 0xfffffff0270b0864: strb w8, [sp, #0x10]
- 0xfffffff0270b0868: neg w9, w9
+ 0xfffffff0270b0854: tbnz w9, #0x1f, 0xfffffff0270b0a60
  0xfffffff0270b086c: str w9, [sp, #0x14]
- 0xfffffff0270b0870: b 0xfffffff0270b06e0
+ 0xfffffff0270b085c: b 0xfffffff0270b06e0
  ... (17 changed ops total, truncated)
```
##### `0xfffffff0270c9688` → `0xfffffff0270c9668` (526 → 526 instrs — refs: 'nvme_instance->allowed_functions', 'call', 'nvme.c')
```diff
  0xfffffff0270c96b4: ldr x9, [x21, #0x650]
- 0xfffffff0270c96b8: ldr w8, [x9, #0x14]
+ 0xfffffff0270c9698: ldr w8, [x9, #0x1c]
  0xfffffff0270c96e0: lsl w8, w0, #4
- 0xfffffff0270c96e4: add x9, x9, #0x19
+ 0xfffffff0270c96c4: add x9, x9, #0x21
  0xfffffff0270c970c: b.ne 0xfffffff0270c9df8
- 0xfffffff0270c9710: ldrb w9, [x11, #0x18]
+ 0xfffffff0270c96f0: ldrb w9, [x11, #0x20]
  0xfffffff0270c9714: tst w9, #0x1
- 0xfffffff0270c9718: mov w9, #0x120
- 0xfffffff0270c971c: mov w12, #0x130
+ 0xfffffff0270c96f8: mov w9, #0x128
+ 0xfffffff0270c96fc: mov w12, #0x138
  0xfffffff0270c974c: b.ne 0xfffffff0270c9e44
- 0xfffffff0270c9750: ldrb w12, [x9, #0x18]
- 0xfffffff0270c9754: add x13, x9, #0x130
- 0xfffffff0270c9758: add x11, x9, #0x120
+ 0xfffffff0270c9730: ldrb w12, [x9, #0x20]
+ 0xfffffff0270c9734: add x13, x9, #0x138
+ 0xfffffff0270c9738: add x11, x9, #0x128
  0xfffffff0270c976c: tbz w12, #0x0, 0xfffffff0270c979c
- 0xfffffff0270c9770: add x9, x9, #0x140
+ 0xfffffff0270c9750: add x9, x9, #0x148
  0xfffffff0270c978c: ldr x9, [x21, #0x650]
- 0xfffffff0270c9790: add x11, x9, #0x140
+ 0xfffffff0270c9770: add x11, x9, #0x148
  0xfffffff0270c979c: strh wzr, [x19]
- 0xfffffff0270c97a0: ldrb w11, [x9, #0xff0]
+ 0xfffffff0270c9780: ldrb w11, [x9, #0xff8]
  0xfffffff0270c97a4: tbz w11, #0x0, 0xfffffff0270c97bc
- 0xfffffff0270c97a8: ldr x9, [x9, #0xfe8]
+ 0xfffffff0270c9788: ldr x9, [x9, #0xff0]
  0xfffffff0270c97c0: ldr x9, [x21, #0x650]
- 0xfffffff0270c97c4: ldr x11, [x9, #0xd50]
+ 0xfffffff0270c97a4: ldr x11, [x9, #0xd58]
  0xfffffff0270c97fc: ldr x11, [x21, #0x650]
- 0xfffffff0270c9800: ldr x12, [x11, #0xd50]
+ 0xfffffff0270c97e0: ldr x12, [x11, #0xd58]
  0xfffffff0270c9818: b.ne 0xfffffff0270c9cb0
- 0xfffffff0270c981c: ldrb w9, [x11, #0xdc2]
+ 0xfffffff0270c97fc: ldrb w9, [x11, #0xdca]
  ... (15 changed ops total, truncated)
```
##### `0xfffffff0270c7fcc` → `0xfffffff0270c811c` (237 → 237 instrs — refs: 'nvme_instance->allowed_functions', 'call', 'nvme.c')
```diff
  0xfffffff0270c7ff0: ldr x8, [x20, #0x650]
- 0xfffffff0270c7ff4: ldr w9, [x8, #0x14]
+ 0xfffffff0270c8144: ldr w9, [x8, #0x1c]
  0xfffffff0270c7ff8: tbz w9, #0x9, 0xfffffff0270c8130
- 0xfffffff0270c7ffc: ldrb w9, [x8, #0x18]
+ 0xfffffff0270c814c: ldrb w9, [x8, #0x20]
  0xfffffff0270c8028: bfi w10, w19, #4, #28
- 0xfffffff0270c802c: add x8, x8, #0x19
+ 0xfffffff0270c817c: add x8, x8, #0x21
  0xfffffff0270c8054: mov w10, #0x0
- 0xfffffff0270c8058: add x11, x8, #0x544
+ 0xfffffff0270c81a8: add x11, x8, #0x54c
  0xfffffff0270c807c: b.ne 0xfffffff0270c8318
- 0xfffffff0270c8080: add x11, x9, #0x140
+ 0xfffffff0270c81d0: add x11, x9, #0x148
  0xfffffff0270c8090: str w2, [x11, x21, lsl #2]
- 0xfffffff0270c8094: add x10, x9, #0x130
+ 0xfffffff0270c81e4: add x10, x9, #0x138
  0xfffffff0270c809c: addpt x24, x10, x21, lsl #7
- 0xfffffff0270c80a0: add x9, x9, #0x120
+ 0xfffffff0270c81f0: add x9, x9, #0x128
  0xfffffff0270c80d0: ldr x8, [x20, #0x650]
- 0xfffffff0270c80d4: add x8, x8, #0x544
+ 0xfffffff0270c8224: add x8, x8, #0x54c
  0xfffffff0270c80f8: ldr x10, [x20, #0x650]
- 0xfffffff0270c80fc: add x10, x10, #0x19
+ 0xfffffff0270c824c: add x10, x10, #0x21
  0xfffffff0270c8150: add x9, x9, #0xe7
- 0xfffffff0270c8154: mov w10, #0x272
+ 0xfffffff0270c82a4: mov w10, #0x273
  0xfffffff0270c82ac: bl 0xfffffff027104208
- 0xfffffff0270c82b0: add x8, x8, #0x19
+ 0xfffffff0270c8400: add x8, x8, #0x21
  0xfffffff0270c82d0: add x11, x11, #0xce8
- 0xfffffff0270c82d4: mov w12, #0x51a
+ 0xfffffff0270c8424: mov w12, #0x51d
  0xfffffff0270c8314: bl 0xfffffff027104208
- 0xfffffff0270c8318: add x8, x9, #0x544
+ 0xfffffff0270c8468: add x8, x9, #0x54c
  0xfffffff0270c834c: add x10, x10, #0xeb9
- 0xfffffff0270c8350: mov w12, #0x522
+ 0xfffffff0270c84a0: mov w12, #0x525
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270c9ec0` → `0xfffffff0270c9ea0` (472 → 472 instrs — refs: 'addr', 'nvme_validation.h', 'validate_nvme_page')
```diff
  0xfffffff0270c9ee8: ldr x8, [x21, #0x650]
- 0xfffffff0270c9eec: ldr w9, [x8, #0x14]
+ 0xfffffff0270c9ecc: ldr w9, [x8, #0x1c]
  0xfffffff0270c9fa4: ldr x8, [x21, #0x650]
- 0xfffffff0270c9fa8: add x8, x8, #0x19
+ 0xfffffff0270c9f88: add x8, x8, #0x21
  0xfffffff0270c9fc0: b.ne 0xfffffff0270ca50c
- 0xfffffff0270c9fc4: ldrb w9, [x8, #0x18]
+ 0xfffffff0270c9fa4: ldrb w9, [x8, #0x20]
  0xfffffff0270c9fc8: tst w9, #0x1
- 0xfffffff0270c9fcc: mov w9, #0x120
- 0xfffffff0270c9fd0: mov w10, #0x130
+ 0xfffffff0270c9fac: mov w9, #0x128
+ 0xfffffff0270c9fb0: mov w10, #0x138
  0xfffffff0270c9ffc: and w10, w9, #0x1f00
- 0xfffffff0270ca000: add x9, x8, #0x746
+ 0xfffffff0270c9fe0: add x9, x8, #0x74e
  0xfffffff0270ca004: strh w10, [x9, x22, lsl #1]
- 0xfffffff0270ca008: ldrb w10, [x8, #0xdc2]
+ 0xfffffff0270c9fe8: ldrb w10, [x8, #0xdca]
  0xfffffff0270ca028: lsl x28, x22, #11
- 0xfffffff0270ca02c: ldr x10, [x8, #0xd60]
+ 0xfffffff0270ca00c: ldr x10, [x8, #0xd68]
  0xfffffff0270ca038: str x27, [sp, #0x58]
- 0xfffffff0270ca03c: ldr x20, [x8, #0xd58]
+ 0xfffffff0270ca01c: ldr x20, [x8, #0xd60]
  0xfffffff0270ca078: b.ne 0xfffffff0270ca570
- 0xfffffff0270ca07c: ldr x10, [x8, #0xd68]
+ 0xfffffff0270ca05c: ldr x10, [x8, #0xd70]
  0xfffffff0270ca084: b.lo 0xfffffff0270ca098
- 0xfffffff0270ca088: ldr x8, [x8, #0xd70]
+ 0xfffffff0270ca068: ldr x8, [x8, #0xd78]
  0xfffffff0270ca0e8: ldr x8, [x24, #0x650]
- 0xfffffff0270ca0ec: ldr x9, [x8, #0xd68]
+ 0xfffffff0270ca0cc: ldr x9, [x8, #0xd70]
  0xfffffff0270ca0f4: b.lo 0xfffffff0270ca108
- 0xfffffff0270ca0f8: ldr x10, [x8, #0xd70]
+ 0xfffffff0270ca0d8: ldr x10, [x8, #0xd78]
  0xfffffff0270ca130: mov x21, x20
- 0xfffffff0270ca134: add x8, x8, #0x746
+ 0xfffffff0270ca114: add x8, x8, #0x74e
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270ca620` → `0xfffffff0270ca600` (154 → 154 instrs — refs: 'nvme_instance->allowed_functions', 'call', 'nvme.c')
```diff
  0xfffffff0270ca638: ldr x9, [x19, #0x650]
- 0xfffffff0270ca63c: ldr w8, [x9, #0x14]
+ 0xfffffff0270ca61c: ldr w8, [x9, #0x1c]
  0xfffffff0270ca640: tbz w8, #0x0, 0xfffffff0270ca7c8
- 0xfffffff0270ca644: ldr x0, [x9, #0x120]
+ 0xfffffff0270ca624: ldr x0, [x9, #0x128]
  0xfffffff0270ca64c: ldr x8, [x19, #0x650]
- 0xfffffff0270ca650: ldr x8, [x8, #0xd50]
+ 0xfffffff0270ca630: ldr x8, [x8, #0xd58]
  0xfffffff0270ca688: ldr x9, [x19, #0x650]
- 0xfffffff0270ca68c: ldr x10, [x9, #0xd50]
+ 0xfffffff0270ca66c: ldr x10, [x9, #0xd58]
  0xfffffff0270ca6c0: ldr x8, [x19, #0x650]
- 0xfffffff0270ca6c4: ldr x0, [x8, #0x128]
+ 0xfffffff0270ca6a4: ldr x0, [x8, #0x130]
  0xfffffff0270ca6cc: ldr x8, [x19, #0x650]
- 0xfffffff0270ca6d0: ldr x8, [x8, #0xd50]
+ 0xfffffff0270ca6b0: ldr x8, [x8, #0xd58]
  0xfffffff0270ca708: ldr x9, [x19, #0x650]
- 0xfffffff0270ca70c: ldr x10, [x9, #0xd50]
+ 0xfffffff0270ca6ec: ldr x10, [x9, #0xd58]
  0xfffffff0270ca740: ldr x8, [x19, #0x650]
- 0xfffffff0270ca744: ldr x9, [x8, #0xd50]
+ 0xfffffff0270ca724: ldr x9, [x8, #0xd58]
  0xfffffff0270ca780: ldr x8, [x19, #0x650]
- 0xfffffff0270ca784: ldrb w9, [x8, #0xd79]
+ 0xfffffff0270ca764: ldrb w9, [x8, #0xd81]
  0xfffffff0270ca788: tbz w9, #0x0, 0xfffffff0270ca798
- 0xfffffff0270ca78c: ldr w9, [x8, #0x14]
+ 0xfffffff0270ca76c: ldr w9, [x8, #0x1c]
  0xfffffff0270ca794: b 0xfffffff0270ca7b4
- 0xfffffff0270ca798: ldrb w9, [x8, #0x18]
+ 0xfffffff0270ca778: ldrb w9, [x8, #0x20]
  0xfffffff0270ca7a8: csel w9, w10, w9, ne
- 0xfffffff0270ca7ac: ldr w10, [x8, #0x14]
+ 0xfffffff0270ca78c: ldr w10, [x8, #0x1c]
  0xfffffff0270ca7b0: orr w9, w9, w10
- 0xfffffff0270ca7b4: str w9, [x8, #0x14]
+ 0xfffffff0270ca794: str w9, [x8, #0x1c]
  0xfffffff0270ca7d8: add x8, x8, #0xe7
- 0xfffffff0270ca7dc: mov w9, #0x272
+ 0xfffffff0270ca7bc: mov w9, #0x273
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270ca888` → `0xfffffff0270ca868` (626 → 627 instrs — refs: 'NVMe', '/defaults', 'nvme-iboot-sptm-security')
```diff
  0xfffffff0270ca8f4: cmp w0, #0x1
- 0xfffffff0270ca8f8: b.ne 0xfffffff0270cb140
+ 0xfffffff0270ca8d8: b.ne 0xfffffff0270cb124
  0xfffffff0270ca940: cmp w0, #0x1
- 0xfffffff0270ca944: b.ne 0xfffffff0270cb158
+ 0xfffffff0270ca924: b.ne 0xfffffff0270cb13c
  0xfffffff0270ca964: cmp w0, #0x1
- 0xfffffff0270ca968: b.ne 0xfffffff0270cb170
+ 0xfffffff0270ca948: b.ne 0xfffffff0270cb154
  0xfffffff0270ca998: cset w9, eq
- 0xfffffff0270ca99c: strb w9, [x8, #0xd79]
+ 0xfffffff0270ca97c: strb w9, [x8, #0xd81]
  0xfffffff0270ca9c8: mov w9, #0x1
- 0xfffffff0270ca9cc: strb w9, [x8, #0xd79]
+ 0xfffffff0270ca9ac: strb w9, [x8, #0xd81]
  0xfffffff0270ca9d4: mov w9, #0x0
- 0xfffffff0270ca9d8: strb w9, [x8, #0xff1]
+ 0xfffffff0270ca9b8: strb w9, [x8, #0xff9]
  0xfffffff0270caa00: ldr x9, [x23, #0x650]
- 0xfffffff0270caa04: strb w8, [x9, #0x18]
+ 0xfffffff0270ca9e4: strb w8, [x9, #0x20]
  0xfffffff0270caa30: mov w9, #0x1
- 0xfffffff0270caa34: strb w9, [x8, #0xd78]
+ 0xfffffff0270caa14: strb w9, [x8, #0xd80]
  0xfffffff0270caa54: cmp w0, #0x1
- 0xfffffff0270caa58: b.ne 0xfffffff0270cb188
+ 0xfffffff0270caa38: b.ne 0xfffffff0270cb16c
  0xfffffff0270caa90: ldr x9, [x23, #0x650]
- 0xfffffff0270caa94: strb w8, [x9, #0xdc2]
+ 0xfffffff0270caa74: strb w8, [x9, #0xdca]
  0xfffffff0270caabc: ldr x9, [x23, #0x650]
- 0xfffffff0270caac0: strb w8, [x9, #0xff0]
+ 0xfffffff0270caaa0: strb w8, [x9, #0xff8]
  0xfffffff0270caae4: cmp w0, #0x1
- 0xfffffff0270caae8: b.ne 0xfffffff0270cb1a0
+ 0xfffffff0270caac8: b.ne 0xfffffff0270cb184
  0xfffffff0270caaf0: cmp w8, #0x3f
- 0xfffffff0270caaf4: b.ls 0xfffffff0270cb1b8
+ 0xfffffff0270caad4: b.ls 0xfffffff0270cb19c
  0xfffffff0270cab04: cmp x8, #0xa
- 0xfffffff0270cab08: b.ls 0xfffffff0270cb1d0
+ 0xfffffff0270caae8: b.ls 0xfffffff0270cb1b4
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270d9924` → `0xfffffff0270d9918` (1045 → 1045 instrs — refs: '/chosen', 'debug-enabled', 'dart-clock-protection')
```diff
  0xfffffff0270da6a8: adrp x10, 0xfffffff02700b000
- 0xfffffff0270da6ac: add x10, x10, #0x2e0
+ 0xfffffff0270da6a0: add x10, x10, #0x3c3
  0xfffffff0270da6dc: adrp x10, 0xfffffff02700b000
- 0xfffffff0270da6e0: add x10, x10, #0x2e0
+ 0xfffffff0270da6d4: add x10, x10, #0x3c3
  0xfffffff0270da708: adrp x10, 0xfffffff02700b000
- 0xfffffff0270da70c: add x10, x10, #0x2e0
+ 0xfffffff0270da700: add x10, x10, #0x3c3
  0xfffffff0270da730: adrp x10, 0xfffffff02700b000
- 0xfffffff0270da734: add x10, x10, #0x2e0
+ 0xfffffff0270da728: add x10, x10, #0x3c3
  0xfffffff0270da758: adrp x10, 0xfffffff02700b000
- 0xfffffff0270da75c: add x10, x10, #0x2e0
+ 0xfffffff0270da750: add x10, x10, #0x3c3
  0xfffffff0270da780: adrp x10, 0xfffffff02700b000
- 0xfffffff0270da784: add x10, x10, #0x2e0
+ 0xfffffff0270da778: add x10, x10, #0x3c3
  0xfffffff0270da7b0: adrp x10, 0xfffffff02700b000
- 0xfffffff0270da7b4: add x10, x10, #0x2e0
+ 0xfffffff0270da7a8: add x10, x10, #0x3c3
  0xfffffff0270da7d8: adrp x10, 0xfffffff02700b000
- 0xfffffff0270da7dc: add x10, x10, #0x2e0
+ 0xfffffff0270da7d0: add x10, x10, #0x3c3
  0xfffffff0270da800: adrp x10, 0xfffffff02700b000
- 0xfffffff0270da804: add x10, x10, #0x2e0
+ 0xfffffff0270da7f8: add x10, x10, #0x3c3
  0xfffffff0270da850: adrp x10, 0xfffffff02700b000
- 0xfffffff0270da854: add x10, x10, #0x2e0
+ 0xfffffff0270da848: add x10, x10, #0x3c3
  0xfffffff0270da878: add x8, x8, #0x7cd
- 0xfffffff0270da87c: mov w9, #0x1ad5
+ 0xfffffff0270da870: mov w9, #0x1adf
  0xfffffff0270da8b8: adrp x10, 0xfffffff02700b000
- 0xfffffff0270da8bc: add x10, x10, #0x2e0
+ 0xfffffff0270da8b0: add x10, x10, #0x3c3
  0xfffffff0270da8e0: adrp x10, 0xfffffff02700b000
- 0xfffffff0270da8e4: add x10, x10, #0x2e0
+ 0xfffffff0270da8d8: add x10, x10, #0x3c3
  0xfffffff0270da908: adrp x10, 0xfffffff02700b000
- 0xfffffff0270da90c: add x10, x10, #0x2e0
+ 0xfffffff0270da900: add x10, x10, #0x3c3
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270f01b4` → `0xfffffff0270f01f4` (213 → 219 instrs — refs: 'sptm_iommus.c', 'iommu_update_page_refcount', '%s(%s:%d) - fte(%p), fte->type(%s), current_iommu(%u)\n')
```diff
  0xfffffff0270f01c8: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270f01cc: cbz x8, 0xfffffff0270f0394
+ 0xfffffff0270f020c: cbz x8, 0xfffffff0270f03ec
  0xfffffff0270f01dc: cmp x9, #0x9
- 0xfffffff0270f01e0: b.hs 0xfffffff0270f039c
+ 0xfffffff0270f0220: b.hs 0xfffffff0270f03f4
  0xfffffff0270f01f8: ldrb w11, [x8]
- 0xfffffff0270f01fc: tbz w11, #0x0, 0xfffffff0270f04ec
+ 0xfffffff0270f023c: tbz w11, #0x0, 0xfffffff0270f0544
  0xfffffff0270f020c: mrs x12, S3_6_C15_C8_0
- 0xfffffff0270f0210: cbz x12, 0xfffffff0270f03ac
+ 0xfffffff0270f0250: cbz x12, 0xfffffff0270f0404
  0xfffffff0270f0220: cmp x13, #0x9
- 0xfffffff0270f0224: b.hs 0xfffffff0270f03b4
+ 0xfffffff0270f0264: b.hs 0xfffffff0270f040c
  0xfffffff0270f0240: lsr x12, x13, x12
- 0xfffffff0270f0244: tbz w12, #0x0, 0xfffffff0270f03d0
+ 0xfffffff0270f0284: tbz w12, #0x0, 0xfffffff0270f0428
  0xfffffff0270f0248: mrs x10, S3_6_C15_C8_0
- 0xfffffff0270f024c: cbz x10, 0xfffffff0270f040c
+ 0xfffffff0270f028c: cbz x10, 0xfffffff0270f0464
  0xfffffff0270f025c: cmp x11, #0x9
- 0xfffffff0270f0260: b.hs 0xfffffff0270f0384
+ 0xfffffff0270f02a0: b.hs 0xfffffff0270f03dc
  0xfffffff0270f0270: ldrb w11, [x9, x11]
- 0xfffffff0270f0274: tbz w11, #0x0, 0xfffffff0270f04ec
+ 0xfffffff0270f02b4: tbz w11, #0x0, 0xfffffff0270f0544
  0xfffffff0270f0288: cmp w10, #0x6
- 0xfffffff0270f028c: b.eq 0xfffffff0270f0374
+ 0xfffffff0270f02cc: b.eq 0xfffffff0270f03cc
  0xfffffff0270f0290: mrs x10, S3_6_C15_C8_0
- 0xfffffff0270f0294: cbz x10, 0xfffffff0270f0414
+ 0xfffffff0270f02d4: cbz x10, 0xfffffff0270f046c
  0xfffffff0270f02a4: cmp x11, #0x9
- 0xfffffff0270f02a8: b.hs 0xfffffff0270f0384
+ 0xfffffff0270f02e8: b.hs 0xfffffff0270f03dc
  0xfffffff0270f02b8: ldrb w9, [x11]
- 0xfffffff0270f02bc: tbz w9, #0x0, 0xfffffff0270f04ec
+ 0xfffffff0270f02fc: tbz w9, #0x0, 0xfffffff0270f0544
  0xfffffff0270f02d0: cmp w12, #0x3
- 0xfffffff0270f02d4: b.ne 0xfffffff0270f041c
+ 0xfffffff0270f0314: b.ne 0xfffffff0270f0474
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270f3150` → `0xfffffff0270f31a8` (2094 → 2094 instrs — refs: '/Library/Caches/com.apple.xbs/3454016F-F0CD-411F-B531-A062C4', 'Could not find device tree in handoff region', '!(io_range->flags & HIB_PHYS_RANGE_FLAG_PROHIBITED)')
```diff
  0xfffffff0270f3328: adrp x0, 0xfffffff027016000
- 0xfffffff0270f332c: add x0, x0, #0xc6b
+ 0xfffffff0270f3384: add x0, x0, #0xda6
  0xfffffff0270f4f50: adrp x0, 0xfffffff027016000
- 0xfffffff0270f4f54: add x0, x0, #0xc6b
+ 0xfffffff0270f4fac: add x0, x0, #0xda6
  0xfffffff0270f5070: adrp x0, 0xfffffff027016000
- 0xfffffff0270f5074: add x0, x0, #0xc6b
+ 0xfffffff0270f50cc: add x0, x0, #0xda6
  0xfffffff0270f5090: adrp x0, 0xfffffff027016000
- 0xfffffff0270f5094: add x0, x0, #0xc6b
+ 0xfffffff0270f50ec: add x0, x0, #0xda6
  0xfffffff0270f50a8: adrp x0, 0xfffffff027016000
- 0xfffffff0270f50ac: add x0, x0, #0xc6b
+ 0xfffffff0270f5104: add x0, x0, #0xda6
  0xfffffff0270f50c4: adrp x0, 0xfffffff027016000
- 0xfffffff0270f50c8: add x0, x0, #0xc6b
+ 0xfffffff0270f5120: add x0, x0, #0xda6
  0xfffffff0270f50e4: adrp x0, 0xfffffff027016000
- 0xfffffff0270f50e8: add x0, x0, #0xc6b
+ 0xfffffff0270f5140: add x0, x0, #0xda6
  0xfffffff0270f50fc: adrp x0, 0xfffffff027016000
- 0xfffffff0270f5100: add x0, x0, #0xc6b
+ 0xfffffff0270f5158: add x0, x0, #0xda6
  0xfffffff0270f5118: adrp x0, 0xfffffff027016000
- 0xfffffff0270f511c: add x0, x0, #0xc6b
+ 0xfffffff0270f5174: add x0, x0, #0xda6
  0xfffffff0270f5130: adrp x0, 0xfffffff027016000
- 0xfffffff0270f5134: add x0, x0, #0xc6b
+ 0xfffffff0270f518c: add x0, x0, #0xda6
  0xfffffff0270f514c: adrp x0, 0xfffffff027016000
- 0xfffffff0270f5150: add x0, x0, #0xc6b
+ 0xfffffff0270f51a8: add x0, x0, #0xda6
  0xfffffff0270f5164: adrp x0, 0xfffffff027016000
- 0xfffffff0270f5168: add x0, x0, #0xc6b
+ 0xfffffff0270f51c0: add x0, x0, #0xda6
  0xfffffff0270f517c: adrp x0, 0xfffffff027016000
- 0xfffffff0270f5180: add x0, x0, #0xc6b
+ 0xfffffff0270f51d8: add x0, x0, #0xda6
  0xfffffff0270f5198: adrp x0, 0xfffffff027016000
- 0xfffffff0270f519c: add x0, x0, #0xc6b
+ 0xfffffff0270f51f4: add x0, x0, #0xda6
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270da978` → `0xfffffff0270da96c` (3351 → 3351 instrs — refs: 'dart-id', 'name', 'dart-sep')
```diff
  0xfffffff0270dccac: add x8, x8, #0x7cd
- 0xfffffff0270dccb0: mov w9, #0x1ad5
+ 0xfffffff0270dcca4: mov w9, #0x1adf
  0xfffffff0270dcce8: str x8, [sp, #0x20]
- 0xfffffff0270dccec: mov w8, #0x1a20
+ 0xfffffff0270dcce0: mov w8, #0x1a2a
  0xfffffff0270dccf8: adrp x10, 0xfffffff02700b000
- 0xfffffff0270dccfc: add x10, x10, #0x2e0
+ 0xfffffff0270dccf0: add x10, x10, #0x3c3
  0xfffffff0270dcf2c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270dcf30: add x10, x10, #0x2e0
+ 0xfffffff0270dcf24: add x10, x10, #0x3c3
  0xfffffff0270dcf5c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270dcf60: add x10, x10, #0x2e0
+ 0xfffffff0270dcf54: add x10, x10, #0x3c3
  0xfffffff0270dd5c8: adrp x10, 0xfffffff02700b000
- 0xfffffff0270dd5cc: add x10, x10, #0x2e0
+ 0xfffffff0270dd5c0: add x10, x10, #0x3c3
  0xfffffff0270dd600: adrp x10, 0xfffffff02700b000
- 0xfffffff0270dd604: add x10, x10, #0x2e0
+ 0xfffffff0270dd5f8: add x10, x10, #0x3c3
  0xfffffff0270dd630: adrp x10, 0xfffffff02700b000
- 0xfffffff0270dd634: add x10, x10, #0x2e0
+ 0xfffffff0270dd628: add x10, x10, #0x3c3
  0xfffffff0270dd658: adrp x10, 0xfffffff02700b000
- 0xfffffff0270dd65c: add x10, x10, #0x2e0
+ 0xfffffff0270dd650: add x10, x10, #0x3c3
  0xfffffff0270dd684: adrp x10, 0xfffffff02700b000
- 0xfffffff0270dd688: add x10, x10, #0x2e0
+ 0xfffffff0270dd67c: add x10, x10, #0x3c3
  0xfffffff0270dd9f4: adrp x10, 0xfffffff02700b000
- 0xfffffff0270dd9f8: add x10, x10, #0x2e0
+ 0xfffffff0270dd9ec: add x10, x10, #0x3c3
```
##### `0xfffffff0270f62e4` → `0xfffffff0270f633c` (1822 → 1822 instrs — refs: 'key-sptm-ctrr', 'key-xnu-ctrr', 'key-exclave-original')
```diff
  0xfffffff0270f7354: adrp x0, 0xfffffff027016000
- 0xfffffff0270f7358: add x0, x0, #0xc6b
+ 0xfffffff0270f73b0: add x0, x0, #0xda6
  0xfffffff0270f7388: adrp x0, 0xfffffff027016000
- 0xfffffff0270f738c: add x0, x0, #0xc6b
+ 0xfffffff0270f73e4: add x0, x0, #0xda6
  0xfffffff0270f73cc: adrp x0, 0xfffffff027016000
- 0xfffffff0270f73d0: add x0, x0, #0xc6b
+ 0xfffffff0270f7428: add x0, x0, #0xda6
  0xfffffff0270f7cf4: adrp x0, 0xfffffff027016000
- 0xfffffff0270f7cf8: add x0, x0, #0xc6b
+ 0xfffffff0270f7d50: add x0, x0, #0xda6
  0xfffffff0270f7d28: adrp x0, 0xfffffff027016000
- 0xfffffff0270f7d2c: add x0, x0, #0xc6b
+ 0xfffffff0270f7d84: add x0, x0, #0xda6
  0xfffffff0270f7d5c: adrp x0, 0xfffffff027016000
- 0xfffffff0270f7d60: add x0, x0, #0xc6b
+ 0xfffffff0270f7db8: add x0, x0, #0xda6
  0xfffffff0270f7d90: adrp x0, 0xfffffff027016000
- 0xfffffff0270f7d94: add x0, x0, #0xc6b
+ 0xfffffff0270f7dec: add x0, x0, #0xda6
  0xfffffff0270f7ddc: adrp x0, 0xfffffff027016000
- 0xfffffff0270f7de0: add x0, x0, #0xc6b
+ 0xfffffff0270f7e38: add x0, x0, #0xda6
  0xfffffff0270f7e88: adrp x0, 0xfffffff027016000
- 0xfffffff0270f7e8c: add x0, x0, #0xc6b
+ 0xfffffff0270f7ee4: add x0, x0, #0xda6
```
##### `0xfffffff0270e6d24` → `0xfffffff0270e6d18` (3402 → 3402 instrs — refs: '/', '/defaults', 'pmap-io-ranges')
```diff
  0xfffffff0270e8488: adrp x0, 0xfffffff027007000
- 0xfffffff0270e848c: add x0, x0, #0xa83
+ 0xfffffff0270e8480: add x0, x0, #0xb22
  0xfffffff0270e8938: adrp x0, 0xfffffff027007000
- 0xfffffff0270e893c: add x0, x0, #0xa83
+ 0xfffffff0270e8930: add x0, x0, #0xb22
  0xfffffff0270ea1a4: adrp x0, 0xfffffff027007000
- 0xfffffff0270ea1a8: add x0, x0, #0xa83
+ 0xfffffff0270ea19c: add x0, x0, #0xb22
  0xfffffff0270ea1c0: adrp x0, 0xfffffff027007000
- 0xfffffff0270ea1c4: add x0, x0, #0xa83
+ 0xfffffff0270ea1b8: add x0, x0, #0xb22
  0xfffffff0270ea1dc: adrp x0, 0xfffffff027007000
- 0xfffffff0270ea1e0: add x0, x0, #0xa83
+ 0xfffffff0270ea1d4: add x0, x0, #0xb22
  0xfffffff0270ea230: adrp x0, 0xfffffff027007000
- 0xfffffff0270ea234: add x0, x0, #0xa83
+ 0xfffffff0270ea228: add x0, x0, #0xb22
```
##### `0xfffffff0270ed470` → `0xfffffff0270ed4b0` (333 → 333 instrs — refs: 'sptm_types.c', 'refcounts_update_page_op', '%s(%s:%d) - pt_fte(%p), fte(%p), fte->type(%s), old_wx_refcn')
```diff
  0xfffffff0270ed63c: stp x1, x8, [sp, #0x20]
- 0xfffffff0270ed640: mov w8, #0xcec
+ 0xfffffff0270ed680: mov w8, #0xd01
  0xfffffff0270ed6c4: stp x1, x8, [sp, #0x20]
- 0xfffffff0270ed6c8: mov w8, #0xd24
+ 0xfffffff0270ed708: mov w8, #0xd39
  0xfffffff0270ed844: stp x1, x8, [sp, #0x20]
- 0xfffffff0270ed848: mov w8, #0xcc7
+ 0xfffffff0270ed888: mov w8, #0xcdc
  0xfffffff0270ed88c: stp x1, x8, [sp, #0x20]
- 0xfffffff0270ed890: mov w8, #0xd05
+ 0xfffffff0270ed8d0: mov w8, #0xd1a
  0xfffffff0270ed8d4: stp x0, x1, [sp, #0x18]
- 0xfffffff0270ed8d8: mov w8, #0xcd5
+ 0xfffffff0270ed918: mov w8, #0xcea
  0xfffffff0270ed914: stp x0, x1, [sp, #0x18]
- 0xfffffff0270ed918: mov w8, #0xd13
+ 0xfffffff0270ed958: mov w8, #0xd28
```
##### `0xfffffff0270d4e84` → `0xfffffff0270d4e78` (689 → 689 instrs — refs: 't8110dart_read_dart_reg', '%s: dart %p (%s:%u): Invalid DART instance %u', 'down')
```diff
  0xfffffff0270d56b8: str x8, [sp, #0x20]
- 0xfffffff0270d56bc: mov w8, #0x1a20
+ 0xfffffff0270d56b0: mov w8, #0x1a2a
  0xfffffff0270d5760: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d5764: add x10, x10, #0x2e0
+ 0xfffffff0270d5758: add x10, x10, #0x3c3
  0xfffffff0270d5788: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d578c: add x10, x10, #0x2e0
+ 0xfffffff0270d5780: add x10, x10, #0x3c3
  0xfffffff0270d57b0: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d57b4: add x10, x10, #0x2e0
+ 0xfffffff0270d57a8: add x10, x10, #0x3c3
  0xfffffff0270d5910: add x8, x8, #0x337
- 0xfffffff0270d5914: mov w11, #0x17f8
+ 0xfffffff0270d5908: mov w11, #0x1802
```
##### `0xfffffff0270efdac` → `0xfffffff0270efdec` (258 → 258 instrs — refs: 'current_iommu', '%s: Unexpected Dispatch ID %llu', 'sptm_iommus.c')
```diff
  0xfffffff0270eff60: stp x19, x21, [sp, #0x18]
- 0xfffffff0270eff64: mov w8, #0x30f
+ 0xfffffff0270effa4: mov w8, #0x317
  0xfffffff0270f0028: add x8, x8, #0x6cb
- 0xfffffff0270f002c: mov w9, #0x325
+ 0xfffffff0270f006c: mov w9, #0x32d
  0xfffffff0270f00b0: add x9, x9, #0x6cb
- 0xfffffff0270f00b4: mov w10, #0x314
+ 0xfffffff0270f00f4: mov w10, #0x31c
  0xfffffff0270f0120: add x8, x8, #0x6cb
- 0xfffffff0270f0124: mov w9, #0x2ea
+ 0xfffffff0270f0164: mov w9, #0x2f2
  0xfffffff0270f0180: add x8, x8, #0x6cb
- 0xfffffff0270f0184: mov w9, #0x321
+ 0xfffffff0270f01c4: mov w9, #0x329
```
##### `0xfffffff0270d0eb0` → `0xfffffff0270d0e94` (302 → 302 instrs — refs: 'state', 't8110dart.c', 't8110dart_enable_translation')
```diff
  0xfffffff0270d10bc: add x8, x8, #0x496
- 0xfffffff0270d10c0: mov w9, #0x170f
+ 0xfffffff0270d10a4: mov w9, #0x1719
  0xfffffff0270d11c8: add x8, x8, #0x3a0
- 0xfffffff0270d11cc: mov w9, #0x19e9
+ 0xfffffff0270d11b0: mov w9, #0x19f3
  0xfffffff0270d12e4: add x8, x8, #0x3a8
- 0xfffffff0270d12e8: mov w11, #0x19f1
+ 0xfffffff0270d12cc: mov w11, #0x19fb
  0xfffffff0270d1330: add x8, x8, #0x337
- 0xfffffff0270d1334: mov w11, #0x19e4
+ 0xfffffff0270d1318: mov w11, #0x19ee
```
##### `0xfffffff0270d49e8` → `0xfffffff0270d49dc` (102 → 102 instrs — refs: 't8110dart_set_ps_wr_dis', '/Library/Caches/com.apple.xbs/3454016F-F0CD-411F-B531-A062C4', '%s: dart %s:%s:%d: Failed to set WR_DIS bit')
```diff
  0xfffffff0270d4aac: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d4ab0: add x10, x10, #0x2e0
+ 0xfffffff0270d4aa4: add x10, x10, #0x3c3
  0xfffffff0270d4aec: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d4af0: add x10, x10, #0x2e0
+ 0xfffffff0270d4ae4: add x10, x10, #0x3c3
  0xfffffff0270d4b18: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d4b1c: add x10, x10, #0x2e0
+ 0xfffffff0270d4b10: add x10, x10, #0x3c3
  0xfffffff0270d4b64: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d4b68: add x10, x10, #0x2e0
+ 0xfffffff0270d4b5c: add x10, x10, #0x3c3
```
##### `0xfffffff0270ecdcc` → `0xfffffff0270ece0c` (284 → 284 instrs — refs: 'table_acquire_if_present', '%s: Incorrect level set in page table FTE', '%s: NULL ptep pointer')
```diff
  0xfffffff0270ed034: stp x9, x8, [sp, #0x20]
- 0xfffffff0270ed038: mov w8, #0xbc9
+ 0xfffffff0270ed078: mov w8, #0xbde
  0xfffffff0270ed078: stp x21, x8, [sp, #0x18]
- 0xfffffff0270ed07c: mov w8, #0xbd9
+ 0xfffffff0270ed0bc: mov w8, #0xbee
  0xfffffff0270ed100: stp x8, x9, [sp, #0x20]
- 0xfffffff0270ed104: mov w8, #0xb91
+ 0xfffffff0270ed144: mov w8, #0xba6
  0xfffffff0270ed1d0: stp x8, x19, [sp, #0x18]
- 0xfffffff0270ed1d4: mov w9, #0xbb5
+ 0xfffffff0270ed214: mov w9, #0xbca
```
##### `0xfffffff0270b780c` → `0xfffffff0270b7828` (161 → 161 instrs — refs: 'uat_instance->mode', 'info_type', 'uat_validation.c')
```diff
  0xfffffff0270b784c: ldrsw x16, [x17, x16, lsl #2]
- 0xfffffff0270b7850: adr x17, 0xfffffff0270b7850
+ 0xfffffff0270b786c: adr x17, 0xfffffff0270b786c
  0xfffffff0270b7928: add x8, x8, #0xd47
- 0xfffffff0270b792c: mov w9, #0xee0
+ 0xfffffff0270b7948: mov w9, #0xeeb
  0xfffffff0270b7a38: add x8, x8, #0xd47
- 0xfffffff0270b7a3c: mov w9, #0xee7
+ 0xfffffff0270b7a58: mov w9, #0xef2
```
##### `0xfffffff0270c3b24` → `0xfffffff0270c3c74` (67 → 67 instrs — refs: 'chosen/hibernation', '/Library/Caches/com.apple.xbs/3454016F-F0CD-411F-B531-A062C4', 'chosen/hibernation node not found in DT for key')
```diff
  0xfffffff0270c3b6c: adrp x0, 0xfffffff027007000
- 0xfffffff0270c3b70: add x0, x0, #0xa83
+ 0xfffffff0270c3cc0: add x0, x0, #0xb22
  0xfffffff0270c3bcc: adrp x0, 0xfffffff027007000
- 0xfffffff0270c3bd0: add x0, x0, #0xa83
+ 0xfffffff0270c3d20: add x0, x0, #0xb22
  0xfffffff0270c3bf4: adrp x0, 0xfffffff027007000
- 0xfffffff0270c3bf8: add x0, x0, #0xa83
+ 0xfffffff0270c3d48: add x0, x0, #0xb22
```
##### `0xfffffff0270c9568` → `0xfffffff0270c9548` (72 → 72 instrs — refs: 'nvme_instance->allowed_functions', 'call', 'nvme.c')
```diff
  0xfffffff0270c957c: ldr x8, [x8, #0x650]
- 0xfffffff0270c9580: ldr w9, [x8, #0x14]
+ 0xfffffff0270c9560: ldr w9, [x8, #0x1c]
  0xfffffff0270c9590: b.ne 0xfffffff0270c9604
- 0xfffffff0270c9594: ldrb w8, [x8, #0x18]
+ 0xfffffff0270c9574: ldrb w8, [x8, #0x20]
  0xfffffff0270c95d0: add x8, x8, #0xe7
- 0xfffffff0270c95d4: mov w9, #0x272
+ 0xfffffff0270c95b4: mov w9, #0x273
```
##### `0xfffffff0270cf008` → `0xfffffff0270cefec` (210 → 210 instrs — refs: 'gen3_tlbi_cmd_payload_insert_field', '/Library/Caches/com.apple.xbs/3454016F-F0CD-411F-B531-A062C4', '%s: dart %s:%s:%d: error, value (0x%016llx_%016llx) exceeds ')
```diff
  0xfffffff0270cf210: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cf214: add x10, x10, #0x2e0
+ 0xfffffff0270cf1f8: add x10, x10, #0x3c3
  0xfffffff0270cf234: add x11, x8, #0x6cb
- 0xfffffff0270cf238: mov w8, #0x1a64
+ 0xfffffff0270cf21c: mov w8, #0x1a6e
  0xfffffff0270cf244: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cf248: add x10, x10, #0x2e0
+ 0xfffffff0270cf22c: add x10, x10, #0x3c3
```
##### `0xfffffff0270cfb24` → `0xfffffff0270cfb08` (195 → 195 instrs — refs: 't8110dart_write_dart_reg', '%s: dart %p (%s:%u): Invalid DART instance %u', 'pio_write_synchronize_serror')
```diff
  0xfffffff0270cfd34: add x9, x9, #0x3a0
- 0xfffffff0270cfd38: mov w10, #0x1890
+ 0xfffffff0270cfd1c: mov w10, #0x189a
  0xfffffff0270cfd80: add x9, x9, #0x3a0
- 0xfffffff0270cfd84: mov w10, #0x1895
+ 0xfffffff0270cfd68: mov w10, #0x189f
  0xfffffff0270cfdf8: add x9, x9, #0x337
- 0xfffffff0270cfdfc: mov w11, #0x188d
+ 0xfffffff0270cfde0: mov w11, #0x1897
```
##### `0xfffffff0270d1458` → `0xfffffff0270d143c` (272 → 272 instrs — refs: 't8110dart_write_dart_reg', 'pio_write_synchronize_serror', '%s: Deferred SError detected: vaddr: %p, value: 0x%016llx_%0')
```diff
  0xfffffff0270d16f0: add x9, x9, #0x3a0
- 0xfffffff0270d16f4: mov w10, #0x19c8
+ 0xfffffff0270d16d8: mov w10, #0x19d2
  0xfffffff0270d17ec: add x8, x8, #0x3a8
- 0xfffffff0270d17f0: mov w11, #0x19d0
+ 0xfffffff0270d17d4: mov w11, #0x19da
  0xfffffff0270d1860: add x8, x8, #0x337
- 0xfffffff0270d1864: mov w11, #0x19c3
+ 0xfffffff0270d1848: mov w11, #0x19cd
```
##### `0xfffffff0270d4b80` → `0xfffffff0270d4b74` (66 → 66 instrs — refs: 'state', 't8110dart_write_gapf_reg', '%s: dart %p (%s:%u): Invalid GAPF instance %u')
```diff
  0xfffffff0270d4bf8: str x8, [sp, #0x20]
- 0xfffffff0270d4bfc: mov w8, #0x1a55
+ 0xfffffff0270d4bf0: mov w8, #0x1a5f
  0xfffffff0270d4c34: str x8, [sp, #0x20]
- 0xfffffff0270d4c38: mov w8, #0x1a57
+ 0xfffffff0270d4c2c: mov w8, #0x1a61
  0xfffffff0270d4c44: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d4c48: add x10, x10, #0x2e0
+ 0xfffffff0270d4c3c: add x10, x10, #0x3c3
```
##### `0xfffffff0270ddfa4` → `0xfffffff0270ddf98` (715 → 715 instrs — refs: 'apf-bypass', '%s-%d', 'vm-base')
```diff
  0xfffffff0270de7bc: adrp x10, 0xfffffff02700b000
- 0xfffffff0270de7c0: add x10, x10, #0x2e0
+ 0xfffffff0270de7b4: add x10, x10, #0x3c3
  0xfffffff0270de94c: add x8, x8, #0x7cd
- 0xfffffff0270de950: mov w9, #0x1ac9
+ 0xfffffff0270de944: mov w9, #0x1ad3
  0xfffffff0270de9ec: add x8, x8, #0x7cd
- 0xfffffff0270de9f0: mov w9, #0x1ad5
+ 0xfffffff0270de9e4: mov w9, #0x1adf
```
##### `0xfffffff0270eae28` → `0xfffffff0270eae2c` (114 → 114 instrs — refs: 'tag_storage_paddr', 'tag_storage_fte', 'paddr')
```diff
  0xfffffff0270eaf34: add x8, x8, #0xe1b
- 0xfffffff0270eaf38: mov w9, #0xb21
+ 0xfffffff0270eaf3c: mov w9, #0xb36
  0xfffffff0270eaf6c: add x8, x8, #0xe1b
- 0xfffffff0270eaf70: mov w9, #0xb14
+ 0xfffffff0270eaf74: mov w9, #0xb29
  0xfffffff0270eafb4: stp x0, x8, [sp, #0x20]
- 0xfffffff0270eafb8: mov w8, #0xb28
+ 0xfffffff0270eafbc: mov w8, #0xb3d
```
##### `0xfffffff0270ec354` → `0xfffffff0270ec394` (261 → 261 instrs — refs: 'sptm_types.c', 'shared_region_alloc', '%s(%s:%d)')
```diff
  0xfffffff0270ec528: retab
- 0xfffffff0270ec52c: mov w8, #0xdcb
+ 0xfffffff0270ec56c: mov w8, #0xde0
  0xfffffff0270ec648: add x9, x9, #0x75e
- 0xfffffff0270ec64c: mov w10, #0xf7c
+ 0xfffffff0270ec68c: mov w10, #0xf91
  0xfffffff0270ec6e4: stp x8, x9, [sp, #0x20]
- 0xfffffff0270ec6e8: mov w8, #0xedc
+ 0xfffffff0270ec728: mov w8, #0xef1
```
##### `0xfffffff0270ef538` → `0xfffffff0270ef578` (145 → 145 instrs — refs: 'paddr', 'fte->iommu_page.iommu_id', 'iommu_id')
```diff
  0xfffffff0270ef5d4: add x9, x9, #0x64d
- 0xfffffff0270ef5d8: mov w10, #0x281
+ 0xfffffff0270ef618: mov w10, #0x289
  0xfffffff0270ef68c: stp x8, x9, [sp, #0x18]
- 0xfffffff0270ef690: mov w9, #0x278
+ 0xfffffff0270ef6d0: mov w9, #0x280
  0xfffffff0270ef728: add x9, x9, #0x63f
- 0xfffffff0270ef72c: mov w10, #0x28b
+ 0xfffffff0270ef76c: mov w10, #0x293
```
</details>

#### Added Functions (1)

| New VA | Instrs | Referenced Strings |
| :--- | ---: | :--- |
| `0xfffffff0270c91b8` | `228` | `pio_write_synchronize_serror`, `nvme_instance->allowed_functions`, `call`, `nvme.c`, +14 more |
