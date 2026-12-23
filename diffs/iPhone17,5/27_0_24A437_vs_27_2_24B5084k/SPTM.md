# SPTM High-Level Diff: 27.0 (24A437) → 27.2 beta (24B5084k)

| Property | Old | New |
| :--- | :--- | :--- |
| **Binary Name** | `sptm.t8140.release` | `sptm.t8140.release` |
| **UUID** | `0EF461B7-7A09-3E76-8B64-4ADD0487AC24` | `81950961-8126-3C2A-9E6B-1B82A838A9A0` |
| **File Size** | `1,196,064` B | `1,196,064` B |
| **Semantic Strings** | `2529` | `2538` (+11 / -2) |

## Segment & Section Deltas

| Section | Old Size | New Size | Delta |
| :--- | ---: | ---: | ---: |
| `__TEXT.__cstring` | `0x1571d` (87837) | `0x15859` (88153) | `+316` |
| `__TEXT.__const` | `0xa74` (2676) | `0xa74` (2676) | `0` |
| `__TEXT.__binname` | `0x40` (64) | `0x40` (64) | `0` |
| `__TEXT.__chain_starts` | `0x14` (20) | `0x14` (20) | `0` |
| `__DATA_CONST.__const` | `0x7bf0` (31728) | `0x7bf8` (31736) | `+8` |
| `__LATE_CONST.__late_const` | `0x70870` (460912) | `0x70870` (460912) | `0` |
| `__TEXT_EXEC.__text` | `0x5fa2c` (391724) | `0x5fa5c` (391772) | `+48` |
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

- **Functions**: `586` → `587` (`identical=479`, `changed=107`, `added=1`, `removed=0`)

#### Changed Functions

| Old VA | New VA | Instrs (Old → New) | Changed Ops | Referenced Strings |
| :--- | :--- | :---: | ---: | :--- |
| `0xfffffff0270bca8c` | `0xfffffff0270bcc04` | `197 → 128` | `33` | `nvme_instance->allowed_functions`, `call`, `nvme.c`, `validate_nvme_call_allowed`, +18 more |
| `0xfffffff0270bd2c4` | `0xfffffff0270bd210` | `299 → 138` | `29` | `nvme_instance->allowed_functions`, `call`, `nvme.c`, `validate_nvme_call_allowed`, +24 more |
| `0xfffffff0270dfd44` | `0xfffffff0270dfd40` | `150 → 165` | `29` | `cpu_page_tsd`, `%s: Type (%s) class of FTE (%p) does not match the type class of…`, `xnu_generic_retype_out`, `%s: %s: iommu_read_refcnt (0x%hhx) > read_refcnt(0x%x) for FTE %…`, +5 more |
| `0xfffffff0270bc654` | `0xfffffff0270bc7a4` | `270 → 280` | `28` | `addr`, `nvme_validation.h`, `validate_nvme_page`, `%s(%s:%d) - %s(%#llx)\n`, +25 more |
| `0xfffffff0270c6dc4` | `0xfffffff0270c6da4` | `1632 → 1636` | `28` | `state->power_state`, `dart_id`, `t8110dart.c`, `sptm_t8110dart_powerup`, +63 more |
| `0xfffffff0270b8ff4` | `0xfffffff0270b9144` | `255 → 255` | `27` | `cpu_page_tsd`, `%s: Type (%s) class of FTE (%p) does not match the type class of…`, `rc32_dec`, `%s: refcnt underflow: rc %p old_value %lld value %lld`, +6 more |
| `0xfffffff0270bd0a0` | `0xfffffff0270bd024` | `137 → 123` | `27` | `nvme_instance->allowed_functions`, `call`, `nvme.c`, `validate_nvme_call_allowed`, +16 more |
| `0xfffffff0270bcda0` | `0xfffffff0270bce04` | `192 → 136` | `25` | `paddr`, `sptm_internal.h`, `enforce_paddr_managed`, `%s(%s:%d) - %s(%#llx)\n`, +19 more |
| `0xfffffff0270df3dc` | `0xfffffff0270df3cc` | `91 → 94` | `22` | `INVALID_FRAME_TYPE`, `cpu_page_tsd`, `%s: Type (%s) class of FTE (%p) does not match the type class of…`, `sptm_types.c`, +3 more |
| `0xfffffff0270b25f8` | `0xfffffff0270b2614` | `1593 → 1670` | `18` | `random-seed`, `cl4-entropy`, `/chosen`, `kernel-ctrr-to-be-enabled`, +85 more |
| `0xfffffff0270a4564` | `0xfffffff0270a4564` | `422 → 423` | `17` | `(null)` |
| `0xfffffff0270ab360` | `0xfffffff0270ab360` | `305 → 312` | `17` | `sptm_last_phys`, `sptm_first_phys`, `paddr`, `sptm_validation.h`, +22 more |
| `0xfffffff0270bd890` | `0xfffffff0270bd86c` | `519 → 519` | `15` | `nvme_instance->allowed_functions`, `call`, `nvme.c`, `validate_nvme_call_allowed`, +19 more |
| `0xfffffff0270bc240` | `0xfffffff0270bc390` | `261 → 261` | `14` | `nvme_instance->allowed_functions`, `call`, `nvme.c`, `validate_nvme_call_allowed`, +20 more |
| `0xfffffff0270be0ac` | `0xfffffff0270be088` | `472 → 472` | `14` | `addr`, `nvme_validation.h`, `validate_nvme_page`, `%s(%s:%d) - %s(%#llx)\n`, +29 more |
| `0xfffffff0270be80c` | `0xfffffff0270be7e8` | `133 → 133` | `14` | `nvme_instance->allowed_functions`, `call`, `nvme.c`, `validate_nvme_call_allowed`, +3 more |
| `0xfffffff0270bea20` | `0xfffffff0270be9fc` | `629 → 630` | `14` | `NVMe`, `/defaults`, `nvme-iboot-sptm-security`, `/arm-io`, +29 more |
| `0xfffffff0270e44fc` | `0xfffffff0270e4534` | `224 → 222` | `14` | `sptm_iommus.c`, `iommu_update_page_refcount`, `%s(%s:%d) - fte(%p), fte->type(%s), current_iommu(%u)\n`, `current_iommu`, +6 more |
| `0xfffffff0270e756c` | `0xfffffff0270e759c` | `2132 → 2132` | `14` | `/Library/Caches/com.apple.xbs/3454016F-F0CD-411F-B531-A062C46CCE…`, `Could not find device tree in handoff region`, `!(io_range->flags & HIB_PHYS_RANGE_FLAG_PROHIBITED)`, `chosen/memory-map`, +54 more |
| `0xfffffff0270ce874` | `0xfffffff0270ce864` | `3364 → 3364` | `11` | `dart-id`, `name`, `dart-sep`, `txm-secure-channel-base`, +166 more |
| `0xfffffff0270cd9c0` | `0xfffffff0270cd9b0` | `941 → 941` | `9` | `/chosen`, `debug-enabled`, `dart-clock-protection`, `dart-ps-wr-dis-entries`, +19 more |
| `0xfffffff0270ea7e0` | `0xfffffff0270ea810` | `1865 → 1865` | `9` | `key-sptm-ctrr`, `key-xnu-ctrr`, `key-exclave-original`, `key-exclave`, +36 more |
| `0xfffffff0270db3d4` | `0xfffffff0270db3c4` | `3481 → 3481` | `6` | `/`, `/defaults`, `pmap-io-ranges`, `dynamic iboot`, +97 more |
| `0xfffffff0270e1634` | `0xfffffff0270e166c` | `333 → 333` | `6` | `sptm_types.c`, `refcounts_update_page_op`, `%s(%s:%d) - pt_fte(%p), fte(%p), fte->type(%s), old_wx_refcnt(%d…`, `%s(%s:%d) - pt_fte(%p), fte(%p), fte->type(%s), old_ro_refcnt(%d…`, +12 more |
| `0xfffffff0270c8cc0` | `0xfffffff0270c8cb0` | `730 → 730` | `5` | `t8110dart_read_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `down`, `sptm_t8110dart_disable_clock_protection`, +34 more |
| `0xfffffff0270e40f4` | `0xfffffff0270e412c` | `258 → 258` | `5` | `sptm_iommus.c`, `iommu_register_mapping`, `%s(%s:%d) - paddr(%#llx), fte(%p), fte->type(%s), current_iommu(…`, `restriction->type`, +12 more |
| `0xfffffff0270c4d38` | `0xfffffff0270c4d18` | `305 → 305` | `4` | `state`, `t8110dart.c`, `t8110dart_enable_translation`, `%s(%s:%d) - %s(%#llx)\n`, +20 more |
| `0xfffffff0270c8844` | `0xfffffff0270c8834` | `97 → 97` | `4` | `t8110dart_set_ps_wr_dis`, `/Library/Caches/com.apple.xbs/3454016F-F0CD-411F-B531-A062C46CCE…`, `%s: dart %s:%s:%d: Failed to set WR_DIS bit`, `dart_ps_wr_dis_map`, +6 more |
| `0xfffffff0270e0f90` | `0xfffffff0270e0fc8` | `284 → 284` | `4` | `table_acquire_if_present`, `%s: Incorrect level set in page table FTE`, `%s: NULL ptep pointer`, `cpu_root_table_tsd`, +14 more |
| `0xfffffff0270ab824` | `0xfffffff0270ab840` | `165 → 165` | `3` | `uat_instance->mode`, `info_type`, `uat_validation.c`, `validate_uat_get_info_type`, +4 more |
| `0xfffffff0270b7a14` | `0xfffffff0270b7b64` | `67 → 67` | `3` | `chosen/hibernation`, `/Library/Caches/com.apple.xbs/3454016F-F0CD-411F-B531-A062C46CCE…`, `chosen/hibernation node not found in DT for key`, `key has unexpected size`, +2 more |
| `0xfffffff0270bd770` | `0xfffffff0270bd74c` | `72 → 72` | `3` | `nvme_instance->allowed_functions`, `call`, `nvme.c`, `validate_nvme_call_allowed`, +7 more |
| `0xfffffff0270c38d8` | `0xfffffff0270c38b8` | `196 → 196` | `3` | `t8110dart_write_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `pio_write_verify_llc_err_inf_nrec`, `%s: Nonrecoverable PIO error detected: vaddr: %p, value: 0x%016l…`, +13 more |
| `0xfffffff0270c52ec` | `0xfffffff0270c52cc` | `279 → 279` | `3` | `t8110dart_read_dart_reg`, `t8110dart_write_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `pio_write_verify_llc_err_inf_nrec`, +17 more |
| `0xfffffff0270c89c8` | `0xfffffff0270c89b8` | `64 → 64` | `3` | `state`, `t8110dart_write_gapf_reg`, `%s: dart %p (%s:%u): Invalid GAPF instance %u`, `state->gapfs[instance].register_base`, +5 more |
| `0xfffffff0270d1ed4` | `0xfffffff0270d1ec4` | `720 → 720` | `3` | `apf-bypass`, `%s-%d`, `vm-base`, `vm-size`, +33 more |
| `0xfffffff0270e05e4` | `0xfffffff0270e061c` | `265 → 265` | `3` | `sptm_types.c`, `shared_region_alloc`, `%s(%s:%d)`, `supported_geometries[stage]`, +19 more |
| `0xfffffff0270e3830` | `0xfffffff0270e3868` | `149 → 149` | `3` | `paddr`, `fte->iommu_page.iommu_id`, `iommu_id`, `sptm_iommus.c`, +10 more |
| `0xfffffff0270e4b9c` | `0xfffffff0270e4bcc` | `134 → 134` | `3` | `XNU_CPUTRACE_VA_BUFFER`, `iommu_set_page_pinned_state`, `%s: Only CPUTrace is allowed to call %s() with type %u - %s/%s`, `sptm_types.c`, +8 more |
| `0xfffffff0270e7010` | `0xfffffff0270e7040` | `23 → 23` | `3` | — |
| `0xfffffff0270b86d0` | `0xfffffff0270b8820` | `378 → 378` | `2` | `/Library/Caches/com.apple.xbs/3454016F-F0CD-411F-B531-A062C46CCE…`, `key is all-zero`, `key not found in DT`, `/Library/Caches/com.apple.xbs/2DC20043-D59F-4C6A-88F0-0DCCBADDC5…` |
| `0xfffffff0270c2b80` | `0xfffffff0270c2b60` | `59 → 59` | `2` | `state`, `t8110dart_write_dart_reg`, `/Library/Caches/com.apple.xbs/3454016F-F0CD-411F-B531-A062C46CCE…`, `%s: dart %s:%s:%d: %s == NULL`, +4 more |
| `0xfffffff0270c3be8` | `0xfffffff0270c3bc8` | `164 → 164` | `2` | `t8110dart_write_smmu_reg`, `%s: dart %p (%s:%u): Invalid SMMU instance %u`, `pio_write_verify_llc_err_inf_nrec`, `%s: Nonrecoverable PIO error detected: vaddr: %p, value: 0x%016l…`, +10 more |
| `0xfffffff0270c5234` | `0xfffffff0270c5214` | `17 → 17` | `2` | `state`, `t8110dart_sid_is_valid`, `/Library/Caches/com.apple.xbs/3454016F-F0CD-411F-B531-A062C46CCE…`, `%s: dart %s:%s:%d: %s == NULL`, +1 more |
| `0xfffffff0270c52a8` | `0xfffffff0270c5288` | `17 → 17` | `2` | `state`, `t8110dart_sid_is_valid_apf_remap`, `/Library/Caches/com.apple.xbs/3454016F-F0CD-411F-B531-A062C46CCE…`, `%s: dart %s:%s:%d: %s == NULL`, +1 more |
| `0xfffffff0270c5748` | `0xfffffff0270c5728` | `1229 → 1229` | `2` | `t8110dart_init_instance`, `%s: dart %p (%s:%u): DART instance %u uses dual-vc-llt-workaroun…`, `%s: dart %p (%s:%u): DART instance %u: APF slice %u uses invalid…`, `%s: dart %p (%s:%u): DART instance %u: Invalid APF slice %u rang…`, +54 more |
| `0xfffffff0270c6cb0` | `0xfffffff0270c6c90` | `69 → 69` | `2` | `state`, `t8110dart_read_dapf_reg`, `/Library/Caches/com.apple.xbs/3454016F-F0CD-411F-B531-A062C46CCE…`, `%s: dart %s:%s:%d: %s == NULL`, +5 more |
| `0xfffffff0270c8ac8` | `0xfffffff0270c8ab8` | `72 → 72` | `2` | `state`, `t8110dart_write_dapf_reg`, `/Library/Caches/com.apple.xbs/3454016F-F0CD-411F-B531-A062C46CCE…`, `%s: dart %s:%s:%d: %s == NULL`, +5 more |
| `0xfffffff0270c8be8` | `0xfffffff0270c8bd8` | `54 → 54` | `2` | `state`, `t8110dart_read_dart_reg`, `/Library/Caches/com.apple.xbs/3454016F-F0CD-411F-B531-A062C46CCE…`, `%s: dart %s:%s:%d: %s == NULL`, +4 more |
| `0xfffffff0270ca97c` | `0xfffffff0270ca96c` | `1067 → 1067` | `2` | `addr`, `t8110dart.c`, `t8110dart_addr_to_te_phy`, `%s(%s:%d) - %s(%#llx)\n`, +44 more |
| `0xfffffff0270cc318` | `0xfffffff0270cc308` | `265 → 265` | `2` | `t8110dart_verify_sid_config`, `%s: dart %p (%s:%u): DART instance %u: SID_CONFIG[%u] 0x%08x doe…`, `t8110dart_write_dart_reg`, `pio_write_verify_llc_err_inf_nrec`, +19 more |
| `0xfffffff0270cc73c` | `0xfffffff0270cc72c` | `705 → 705` | `2` | `target_level`, `level`, `tte->raw`, `t8110dart.c`, +28 more |
| `0xfffffff0270d1d04` | `0xfffffff0270d1cf4` | `41 → 41` | `2` | `state`, `dart_assert_prop_size`, `/Library/Caches/com.apple.xbs/3454016F-F0CD-411F-B531-A062C46CCE…`, `%s: dart %s:%s:%d: %s == NULL`, +3 more |
| `0xfffffff0270e0000` | `0xfffffff0270e0038` | `202 → 202` | `2` | `cpu_root_table_tsd`, `%s: Type (%s) class of FTE (%p) does not match the type class of…`, `sptm_types.c`, `cpu_root_table_retype_out`, +9 more |
| `0xfffffff0270e0dbc` | `0xfffffff0270e0df4` | `89 → 89` | `2` | `sptm_types.c`, `frame_acquire`, `%s(%s:%d) - fte(%p), paddr(%#llx), fte->type(%s), fte->in_flight…`, `INVALID_FRAME_TYPE` |
| `0xfffffff0270e487c` | `0xfffffff0270e48ac` | `200 → 200` | `2` | `current_iommu`, `iommu_unregister_mapping`, `%s: IOMMU %s (%d): attempted to unregister illegal mapping`, `sptm_iommus.c`, +10 more |
| `0xfffffff0270f3bc8` | `0xfffffff0270f3bf8` | `500 → 500` | `2` | `start_vaddr`, `user_tt_fte->type`, `leaf_pt_fte->type`, `sanitize_integer(shared_root_pt_U.UNSAFE_VALUE)`, +33 more |
| `0xfffffff0270f4540` | `0xfffffff0270f4570` | `469 → 469` | `2` | `user_tte`, `user_ttep`, `user_tt_fte`, `sptm.c`, +24 more |
| `0xfffffff0270a4cb0` | `0xfffffff0270a4cb4` | `131 → 131` | `1` | `0123456789abcdef`, `0123456789ABCDEF`, `fmt->flags & FLAG_HAS_PRECISION`, `src/libc/stdio/format.c`, +1 more |
| `0xfffffff0270b54b0` | `0xfffffff0270b5600` | `84 → 84` | `1` | `SPTM-820.40.18\|2026-09-04:20:09:28.017559\|`, `SPTM-820.0.22\|2026-08-08:13:24:32.076410\|` |
| … | … | … | … | _47 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 107)</i></summary>

##### `0xfffffff0270bca8c` → `0xfffffff0270bcc04` (197 → 128 instrs — refs: 'nvme_instance->allowed_functions', 'call', 'nvme.c')
```diff
  0xfffffff0270bca9c: add x29, sp, #0x60
- 0xfffffff0270bcaa0: adrp x20, 0xfffffff027090000
- 0xfffffff0270bcaa4: ldr x9, [x20, #0x650]
- 0xfffffff0270bcaa8: ldr w8, [x9, #0x14]
- 0xfffffff0270bcaac: tbz w8, #0x7, 0xfffffff0270bcbbc
+ 0xfffffff0270bcc18: adrp x19, 0xfffffff027090000
+ 0xfffffff0270bcc1c: ldr x9, [x19, #0x650]
+ 0xfffffff0270bcc20: ldr w8, [x9, #0x1c]
+ 0xfffffff0270bcc24: tbz w8, #0x7, 0xfffffff0270bccd8
  0xfffffff0270bcab0: mov w10, #0x0
- 0xfffffff0270bcab4: add x8, x9, #0xdbf
+ 0xfffffff0270bcc2c: add x8, x9, #0xdc7
  0xfffffff0270bcabc: casab w10, w9, [x8]
- 0xfffffff0270bcac0: ldr x8, [x20, #0x650]
+ 0xfffffff0270bcc38: ldr x8, [x19, #0x650]
  0xfffffff0270bcac4: cmp w10, #0x0
- 0xfffffff0270bcac8: b.ne 0xfffffff0270bcd00
- 0xfffffff0270bcacc: ldr x9, [x8, #0xdb0]
- 0xfffffff0270bcad0: cmn x9, #0x1
- 0xfffffff0270bcad4: ccmp x0, x9, #0x4, ne
- 0xfffffff0270bcad8: b.ne 0xfffffff0270bcd60
- 0xfffffff0270bcadc: ldr x10, [x8, #0xd68]
- 0xfffffff0270bcae0: cmp x0, x10
- 0xfffffff0270bcae4: b.lo 0xfffffff0270bcaf8
- 0xfffffff0270bcae8: ldr x11, [x8, #0xd70]
- 0xfffffff0270bcaec: add x10, x11, x10
- 0xfffffff0270bcaf0: cmp x0, x10
- 0xfffffff0270bcaf4: b.lo 0xfffffff0270bcb18
- 0xfffffff0270bcaf8: adrp x10, 0xfffffff027092000
- 0xfffffff0270bcafc: ldr x10, [x10, #0x1f8]
- 0xfffffff0270bcb00: cmp x0, x10
- 0xfffffff0270bcb04: b.lo 0xfffffff0270bccc8
- 0xfffffff0270bcb08: adrp x10, 0xfffffff027092000
- 0xfffffff0270bcb0c: ldr x10, [x10, #0x200]
- 0xfffffff0270bcb10: cmp x0, x10
- 0xfffffff0270bcb14: b.hs 0xfffffff0270bccc8
- 0xfffffff0270bcb18: tst x0, #0xfff
- 0xfffffff0270bcb1c: b.ne 0xfffffff0270bcc0c
- 0xfffffff0270bcb20: cmn x9, #0x1
- 0xfffffff0270bcb24: b.ne 0xfffffff0270bcb40
- 0xfffffff0270bcb28: str x0, [x8, #0xdb0]
- 0xfffffff0270bcb2c: mov x19, x0
- 0xfffffff0270bcb30: mov w1, #0x2
+ 0xfffffff0270bcc40: b.ne 0xfffffff0270bcda4
+ 0xfffffff0270bcc44: ldr w9, [x8, #0x18]
+ 0xfffffff0270bcc48: add w9, w9, #0x1
+ 0xfffffff0270bcc4c: ubfiz x2, x9, #4, #32
+ 0xfffffff0270bcc50: add x1, x8, #0xdb8
  ... (33 changed ops total, truncated)
```
##### `0xfffffff0270bd2c4` → `0xfffffff0270bd210` (299 → 138 instrs — refs: 'nvme_instance->allowed_functions', 'call', 'nvme.c')
```diff
  0xfffffff0270bd2c4: pacibsp
- 0xfffffff0270bd2c8: sub sp, sp, #0x90
- 0xfffffff0270bd2cc: stp x24, x23, [sp, #0x50]
- 0xfffffff0270bd2d0: stp x22, x21, [sp, #0x60]
- 0xfffffff0270bd2d4: stp x20, x19, [sp, #0x70]
- 0xfffffff0270bd2d8: stp x29, x30, [sp, #0x80]
- 0xfffffff0270bd2dc: add x29, sp, #0x80
- 0xfffffff0270bd2e0: adrp x21, 0xfffffff027090000
- 0xfffffff0270bd2e4: ldr x9, [x21, #0x650]
- 0xfffffff0270bd2e8: ldr w8, [x9, #0x14]
- 0xfffffff0270bd2ec: tbz w8, #0x4, 0xfffffff0270bd52c
- 0xfffffff0270bd2f0: mov w8, #0x0
- 0xfffffff0270bd2f4: add x9, x9, #0xdbc
- 0xfffffff0270bd2f8: mov w10, #0x1
- 0xfffffff0270bd2fc: casab w8, w10, [x9]
- 0xfffffff0270bd300: cmp w8, #0x0
- 0xfffffff0270bd304: b.ne 0xfffffff0270bd670
- 0xfffffff0270bd308: cmp w1, #0xfff
- 0xfffffff0270bd30c: b.hs 0xfffffff0270bd6d4
- 0xfffffff0270bd310: cmp w3, #0xfff
- 0xfffffff0270bd314: b.hs 0xfffffff0270bd6dc
- 0xfffffff0270bd318: orr w8, w1, w3, lsl #16
- 0xfffffff0270bd31c: ldr x9, [x21, #0x650]
- 0xfffffff0270bd320: ldr w10, [x9, #0xd88]
- 0xfffffff0270bd324: cmn w10, #0x1
- 0xfffffff0270bd328: ccmp w8, w10, #0x4, ne
- 0xfffffff0270bd32c: b.ne 0xfffffff0270bd57c
- 0xfffffff0270bd330: str w8, [x9, #0xd88]
- 0xfffffff0270bd334: ldr x9, [x9, #0xd80]
- 0xfffffff0270bd338: str w8, [x9, #0x24]!
+ 0xfffffff0270bd214: sub sp, sp, #0x60
+ 0xfffffff0270bd218: stp x29, x30, [sp, #0x50]
+ 0xfffffff0270bd21c: add x29, sp, #0x50
+ 0xfffffff0270bd220: adrp x8, 0xfffffff027090000
+ 0xfffffff0270bd224: ldr x10, [x8, #0x650]
+ 0xfffffff0270bd228: ldr w9, [x10, #0x1c]
+ 0xfffffff0270bd22c: tbz w9, #0x5, 0xfffffff0270bd2d4
+ 0xfffffff0270bd230: mov w9, #0x0
+ 0xfffffff0270bd234: add x10, x10, #0xdc5
+ 0xfffffff0270bd238: mov w11, #0x1
+ 0xfffffff0270bd23c: casab w9, w11, [x10]
+ 0xfffffff0270bd240: ldr x10, [x8, #0x650]
+ 0xfffffff0270bd244: cmp w9, #0x0
+ 0xfffffff0270bd248: b.ne 0xfffffff0270bd390
+ 0xfffffff0270bd24c: ldr w9, [x10, #0x10]
+ 0xfffffff0270bd250: cmp w0, w9
+ 0xfffffff0270bd254: b.hi 0xfffffff0270bd3f0
+ 0xfffffff0270bd258: cmp w1, w9
+ 0xfffffff0270bd25c: b.hi 0xfffffff0270bd3f8
+ 0xfffffff0270bd260: orr w9, w0, w1, lsl #16
+ 0xfffffff0270bd264: ldr w11, [x10, #0xda8]
+ 0xfffffff0270bd268: cmn w11, #0x1
+ 0xfffffff0270bd26c: ccmp w9, w11, #0x4, ne
+ 0xfffffff0270bd270: b.ne 0xfffffff0270bd324
+ 0xfffffff0270bd274: str w9, [x10, #0xda8]
+ 0xfffffff0270bd278: stp w0, w1, [x10, #0x14]
+ 0xfffffff0270bd27c: ldr x10, [x10, #0xd88]
+ 0xfffffff0270bd280: str w9, [x10, #0x1210]
  ... (29 changed ops total, truncated)
```
##### `0xfffffff0270dfd44` → `0xfffffff0270dfd40` (150 → 165 instrs — refs: 'cpu_page_tsd', '%s: Type (%s) class of FTE (%p) does not match the type clas', 'xnu_generic_retype_out')
```diff
  0xfffffff0270dfd6c: cmp w8, #0x3
- 0xfffffff0270dfd70: b.ne 0xfffffff0270dfde4
+ 0xfffffff0270dfd6c: b.ne 0xfffffff0270dfdfc
  0xfffffff0270dfd74: ldr w8, [x0, #0x8]
- 0xfffffff0270dfd78: ldr w10, [x0, #0xc]
- 0xfffffff0270dfd7c: ldrb w9, [x0, #0x4]
- 0xfffffff0270dfd80: mov w11, w1
- 0xfffffff0270dfd84: mov w12, #0x1
- 0xfffffff0270dfd88: lsl x12, x12, x11
- 0xfffffff0270dfd8c: tst x11, #0x40
- 0xfffffff0270dfd90: csel x11, x12, xzr, ne
- 0xfffffff0270dfd94: csel x12, xzr, x12, ne
- 0xfffffff0270dfd98: mov x13, #0xc000
- 0xfffffff0270dfd9c: movk x13, #0x201, lsl #16
- 0xfffffff0270dfda0: movk x13, #0x400, lsl #32
- 0xfffffff0270dfda4: and x12, x12, x13
- 0xfffffff0270dfda8: and x11, x11, #0x8
- 0xfffffff0270dfdac: orr x11, x12, x11
- 0xfffffff0270dfdb0: tst w9, #0x3
- 0xfffffff0270dfdb4: ccmp x11, #0x0, #0x4, eq
- 0xfffffff0270dfdb8: and w9, w9, #0xff
- 0xfffffff0270dfdbc: ccmp w8, #0x0, #0x4, eq
- 0xfffffff0270dfdc0: b.ne 0xfffffff0270dfe1c
- 0xfffffff0270dfdc4: cbnz w10, 0xfffffff0270dfe6c
- 0xfffffff0270dfdc8: tbnz w9, #0x1, 0xfffffff0270dfeb0
+ 0xfffffff0270dfd74: ldr w11, [x0, #0xc]
+ 0xfffffff0270dfd78: ldrb w10, [x0, #0x4]
+ 0xfffffff0270dfd7c: ldrb w9, [x0, #0x5]
+ 0xfffffff0270dfd80: cmp w8, w9
+ 0xfffffff0270dfd84: b.lt 0xfffffff0270dfe34
+ 0xfffffff0270dfd88: and w12, w10, #0xfe
+ 0xfffffff0270dfd8c: cmp w8, w9
+ 0xfffffff0270dfd90: csel w12, w12, w10, eq
+ 0xfffffff0270dfd94: mov w10, w1
+ 0xfffffff0270dfd98: mov w13, #0x1
+ 0xfffffff0270dfd9c: lsl x13, x13, x10
+ 0xfffffff0270dfda0: tst x10, #0x40
+ 0xfffffff0270dfda4: csel x10, x13, xzr, ne
+ 0xfffffff0270dfda8: csel x13, xzr, x13, ne
+ 0xfffffff0270dfdac: mov x14, #0xc000
+ 0xfffffff0270dfdb0: movk x14, #0x201, lsl #16
+ 0xfffffff0270dfdb4: movk x14, #0x400, lsl #32
+ 0xfffffff0270dfdb8: and x13, x13, x14
+ 0xfffffff0270dfdbc: and x10, x10, #0x8
+ 0xfffffff0270dfdc0: orr x13, x13, x10
+ 0xfffffff0270dfdc4: and w10, w12, #0xff
+ 0xfffffff0270dfdc8: tst w12, #0x3
+ 0xfffffff0270dfdcc: ccmp x13, #0x0, #0x4, eq
+ 0xfffffff0270dfdd0: cset w12, eq
+ 0xfffffff0270dfdd4: cbz w8, 0xfffffff0270dfddc
+ 0xfffffff0270dfdd8: cbnz w12, 0xfffffff0270dfe54
+ 0xfffffff0270dfddc: cbnz w11, 0xfffffff0270dfea4
+ 0xfffffff0270dfde0: tbnz w10, #0x1, 0xfffffff0270dfee8
  ... (29 changed ops total, truncated)
```
##### `0xfffffff0270bc654` → `0xfffffff0270bc7a4` (270 → 280 instrs — refs: 'addr', 'nvme_validation.h', 'validate_nvme_page')
```diff
  0xfffffff0270bc654: pacibsp
- 0xfffffff0270bc658: sub sp, sp, #0x90
- 0xfffffff0270bc65c: stp x24, x23, [sp, #0x50]
- 0xfffffff0270bc660: stp x22, x21, [sp, #0x60]
- 0xfffffff0270bc664: stp x20, x19, [sp, #0x70]
- 0xfffffff0270bc668: stp x29, x30, [sp, #0x80]
- 0xfffffff0270bc66c: add x29, sp, #0x80
+ 0xfffffff0270bc7a8: sub sp, sp, #0x80
+ 0xfffffff0270bc7ac: stp x22, x21, [sp, #0x50]
+ 0xfffffff0270bc7b0: stp x20, x19, [sp, #0x60]
+ 0xfffffff0270bc7b4: stp x29, x30, [sp, #0x70]
+ 0xfffffff0270bc7b8: add x29, sp, #0x70
  0xfffffff0270bc674: ldr x8, [x20, #0x650]
- 0xfffffff0270bc678: ldr w9, [x8, #0x14]
- 0xfffffff0270bc67c: tbz w9, #0x8, 0xfffffff0270bc884
- 0xfffffff0270bc680: ldrb w9, [x8, #0xff2]
- 0xfffffff0270bc684: tbz w9, #0x0, 0xfffffff0270bc8d4
+ 0xfffffff0270bc7c4: ldr w9, [x8, #0x1c]
+ 0xfffffff0270bc7c8: tbz w9, #0x8, 0xfffffff0270bc9c8
+ 0xfffffff0270bc7cc: ldrb w9, [x8, #0xffa]
+ 0xfffffff0270bc7d0: tbz w9, #0x0, 0xfffffff0270bca18
  0xfffffff0270bc688: mov w9, #0x0
- 0xfffffff0270bc68c: add x8, x8, #0xdc0
+ 0xfffffff0270bc7d8: add x8, x8, #0xdc8
  0xfffffff0270bc69c: cmp w9, #0x0
- 0xfffffff0270bc6a0: b.ne 0xfffffff0270bc998
+ 0xfffffff0270bc7ec: b.ne 0xfffffff0270bcb10
  0xfffffff0270bc6a4: ldr w9, [x8, #0x10]
- 0xfffffff0270bc6a8: lsl w10, w9, #14
- 0xfffffff0270bc6ac: cmp x1, x10
- 0xfffffff0270bc6b0: b.ne 0xfffffff0270bc9f8
- 0xfffffff0270bc6b4: ldr x9, [x8, #0x1000]
- 0xfffffff0270bc6b8: cmn x9, #0x1
- 0xfffffff0270bc6bc: ccmp x0, x9, #0x4, ne
- 0xfffffff0270bc6c0: b.ne 0xfffffff0270bca38
- 0xfffffff0270bc6c4: cbz w10, 0xfffffff0270bc768
- 0xfffffff0270bc6c8: lsr x21, x10, #14
- 0xfffffff0270bc6cc: ldr x11, [x8, #0xd68]
- 0xfffffff0270bc6d0: adrp x10, 0xfffffff027092000
- 0xfffffff0270bc6d4: ldr x12, [x10, #0x1f8]
- 0xfffffff0270bc6d8: adrp x10, 0xfffffff027092000
- 0xfffffff0270bc6dc: ldr x13, [x10, #0x200]
- 0xfffffff0270bc6e0: and x14, x0, #0xfff
- 0xfffffff0270bc6e4: and x15, x0, #0x3000
+ 0xfffffff0270bc7f4: lsl w9, w9, #14
+ 0xfffffff0270bc7f8: cmp x1, x9
+ 0xfffffff0270bc7fc: b.ne 0xfffffff0270bcb70
+ 0xfffffff0270bc800: mov x19, x0
+ 0xfffffff0270bc804: ldr x10, [x8, #0x1008]
+ 0xfffffff0270bc808: cmn x10, #0x1
+ 0xfffffff0270bc80c: ccmp x19, x10, #0x4, ne
+ 0xfffffff0270bc810: b.ne 0xfffffff0270bcbb0
+ 0xfffffff0270bc814: lsr x21, x9, #14
+ 0xfffffff0270bc818: cbz w9, 0xfffffff0270bc87c
+ 0xfffffff0270bc81c: ldr x11, [x8, #0xd70]
+ 0xfffffff0270bc820: adrp x12, 0xfffffff027092000
+ 0xfffffff0270bc824: ldr x13, [x12, #0x1f8]
+ 0xfffffff0270bc828: and x14, x19, #0xfff
+ 0xfffffff0270bc82c: and x15, x19, #0x3000
  ... (28 changed ops total, truncated)
```
##### `0xfffffff0270c6dc4` → `0xfffffff0270c6da4` (1632 → 1636 instrs — refs: 'state->power_state', 'dart_id', 't8110dart.c')
```diff
  0xfffffff0270c6dfc: cmp w0, w8
- 0xfffffff0270c6e00: b.eq 0xfffffff0270c85a4
+ 0xfffffff0270c6de0: b.eq 0xfffffff0270c8594
  0xfffffff0270c6e0c: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270c6e10: cbz x8, 0xfffffff0270c85e4
+ 0xfffffff0270c6df0: cbz x8, 0xfffffff0270c85d4
  0xfffffff0270c6e3c: cmp w10, #0x0
- 0xfffffff0270c6e40: b.ne 0xfffffff0270c86f0
+ 0xfffffff0270c6e20: b.ne 0xfffffff0270c86e0
  0xfffffff0270c6e6c: add x9, x9, #0x20f
- 0xfffffff0270c6e70: mov w10, #0x17da
+ 0xfffffff0270c6e50: mov w10, #0x17e4
  0xfffffff0270c6ea8: ldrb w8, [x19, #0xbfc]
- 0xfffffff0270c6eac: tbz w8, #0x0, 0xfffffff0270c7ee4
+ 0xfffffff0270c6e8c: tbz w8, #0x0, 0xfffffff0270c7eb8
  0xfffffff0270c6eb0: ldr w8, [x19, #0xbc8]
- 0xfffffff0270c6eb4: cbz w8, 0xfffffff0270c7074
+ 0xfffffff0270c6e94: cbz w8, 0xfffffff0270c703c
  0xfffffff0270c6ec8: mov w28, #0x1124
- 0xfffffff0270c6ecc: b 0xfffffff0270c6efc
- 0xfffffff0270c6ed0: ldr w8, [x8, #0x4]
- 0xfffffff0270c6ed4: orr w3, w8, #0x1
- 0xfffffff0270c6ed8: mov x0, x19
- 0xfffffff0270c6edc: mov x1, x20
- 0xfffffff0270c6ee0: mov w2, #0x4
- 0xfffffff0270c6ee4: bl 0xfffffff0270c8744
- 0xfffffff0270c6ee8: ldr w8, [x19, #0xbc8]
- 0xfffffff0270c6eec: ldr x11, [sp, #0x88]
+ 0xfffffff0270c6eac: b 0xfffffff0270c6ebc
  0xfffffff0270c6ef4: cmp x20, x8
- 0xfffffff0270c6ef8: b.hs 0xfffffff0270c7074
+ 0xfffffff0270c6eb8: b.hs 0xfffffff0270c703c
  0xfffffff0270c6f10: ldr x9, [x25]
- 0xfffffff0270c6f14: cbz x9, 0xfffffff0270c7058
+ 0xfffffff0270c6ed4: cbz x9, 0xfffffff0270c7fa8
  0xfffffff0270c7048: cmp x20, x8
- 0xfffffff0270c704c: b.hs 0xfffffff0270c810c
+ 0xfffffff0270c700c: b.hs 0xfffffff0270c80fc
  0xfffffff0270c7050: ldr x8, [x25]
- 0xfffffff0270c7054: cbnz x8, 0xfffffff0270c6ed0
- 0xfffffff0270c7058: adrp x8, 0xfffffff02700e000
- 0xfffffff0270c705c: add x8, x8, #0xd0d
- 0xfffffff0270c7060: str x8, [sp, #0x20]
- 0xfffffff0270c7064: mov w8, #0x224
- 0xfffffff0270c7068: adrp x9, 0xfffffff02700e000
- 0xfffffff0270c706c: add x9, x9, #0xcc5
- 0xfffffff0270c7070: b 0xfffffff0270c8044
+ 0xfffffff0270c7014: cbz x8, 0xfffffff0270c7fa8
+ 0xfffffff0270c7018: ldr w8, [x8, #0x4]
+ 0xfffffff0270c701c: orr w3, w8, #0x1
+ 0xfffffff0270c7020: mov x0, x19
+ 0xfffffff0270c7024: mov x1, x20
+ 0xfffffff0270c7028: mov w2, #0x4
+ 0xfffffff0270c702c: bl 0xfffffff0270c8734
+ 0xfffffff0270c7030: ldr w8, [x19, #0xbc8]
+ 0xfffffff0270c7034: ldr x11, [sp, #0x88]
+ 0xfffffff0270c7038: b 0xfffffff0270c6eb0
  ... (28 changed ops total, truncated)
```
##### `0xfffffff0270b8ff4` → `0xfffffff0270b9144` (255 → 255 instrs — refs: 'cpu_page_tsd', '%s: Type (%s) class of FTE (%p) does not match the type clas', 'rc32_dec')
```diff
  0xfffffff0270b9174: mov x20, #0x0
- 0xfffffff0270b9178: mov w21, #0x645
+ 0xfffffff0270b92c8: mov w21, #0x64d
  0xfffffff0270b9188: ldr w9, [x8, #0x10]
- 0xfffffff0270b918c: sub x10, x21, #0x644
+ 0xfffffff0270b92dc: sub x10, x21, #0x64c
  0xfffffff0270b9198: b.hs 0xfffffff0270b92b4
- 0xfffffff0270b919c: add x8, x8, #0x19
+ 0xfffffff0270b92ec: add x8, x8, #0x21
  0xfffffff0270b91b8: ldr x8, [x19, #0x650]
- 0xfffffff0270b91bc: add x9, x8, #0x746
+ 0xfffffff0270b930c: add x9, x8, #0x74e
  0xfffffff0270b91c0: strh wzr, [x9, x20, lsl #1]
- 0xfffffff0270b91c4: add x9, x8, #0x140
+ 0xfffffff0270b9314: add x9, x8, #0x148
  0xfffffff0270b91c8: str w22, [x9, x20, lsl #2]
- 0xfffffff0270b91cc: ldr x8, [x8, #0x120]
+ 0xfffffff0270b931c: ldr x8, [x8, #0x128]
  0xfffffff0270b91ec: ldr x8, [x19, #0x650]
- 0xfffffff0270b91f0: ldrb w9, [x8, #0x18]
+ 0xfffffff0270b9340: ldrb w9, [x8, #0x20]
  0xfffffff0270b91f4: tbz w9, #0x0, 0xfffffff0270b923c
- 0xfffffff0270b91f8: add x8, x8, #0x544
+ 0xfffffff0270b9348: add x8, x8, #0x54c
  0xfffffff0270b9210: stlrb wzr, [x9]
+ 0xfffffff0270b9364: ldr x8, [x19, #0x650]
+ 0xfffffff0270b9368: ldr x8, [x8, #0x138]
+ 0xfffffff0270b936c: add x0, x8, x20, lsl #7
+ 0xfffffff0270b9370: eor x16, x8, x0
+ 0xfffffff0270b9374: tst x16, #0xffc0000000000000
+ 0xfffffff0270b9378: b.eq 0xfffffff0270b9380
+ 0xfffffff0270b937c: movk x0, #0xc8a2, lsl #48
+ 0xfffffff0270b9380: mov w1, #0x80
+ 0xfffffff0270b9384: bl 0xfffffff0270a63d4
  0xfffffff0270b9238: ldr x8, [x19, #0x650]
- 0xfffffff0270b923c: ldr x8, [x8, #0x128]
- 0xfffffff0270b9240: add x0, x8, x20, lsl #7
- 0xfffffff0270b9244: eor x16, x8, x0
- 0xfffffff0270b9248: tst x16, #0xffc0000000000000
- 0xfffffff0270b924c: b.eq 0xfffffff0270b9254
- 0xfffffff0270b9250: movk x0, #0xc8a2, lsl #48
- 0xfffffff0270b9254: mov w1, #0x80
- 0xfffffff0270b9258: bl 0xfffffff0270a63d0
- 0xfffffff0270b925c: ldr x8, [x19, #0x650]
- 0xfffffff0270b9260: ldrb w9, [x8, #0x18]
+ 0xfffffff0270b93b0: ldrb w9, [x8, #0x20]
  ... (27 changed ops total, truncated)
```
##### `0xfffffff0270bd0a0` → `0xfffffff0270bd024` (137 → 123 instrs — refs: 'nvme_instance->allowed_functions', 'call', 'nvme.c')
```diff
  0xfffffff0270bd0a0: pacibsp
- 0xfffffff0270bd0a4: sub sp, sp, #0x60
- 0xfffffff0270bd0a8: stp x29, x30, [sp, #0x50]
- 0xfffffff0270bd0ac: add x29, sp, #0x50
- 0xfffffff0270bd0b0: adrp x8, 0xfffffff027090000
- 0xfffffff0270bd0b4: ldr x10, [x8, #0x650]
- 0xfffffff0270bd0b8: ldr w9, [x10, #0x14]
- 0xfffffff0270bd0bc: tbz w9, #0x5, 0xfffffff0270bd160
- 0xfffffff0270bd0c0: mov w9, #0x0
- 0xfffffff0270bd0c4: add x10, x10, #0xdbd
- 0xfffffff0270bd0c8: mov w11, #0x1
- 0xfffffff0270bd0cc: casab w9, w11, [x10]
- 0xfffffff0270bd0d0: ldr x10, [x8, #0x650]
- 0xfffffff0270bd0d4: cmp w9, #0x0
- 0xfffffff0270bd0d8: b.ne 0xfffffff0270bd21c
- 0xfffffff0270bd0dc: ldr w9, [x10, #0x10]
- 0xfffffff0270bd0e0: cmp w0, w9
- 0xfffffff0270bd0e4: b.hi 0xfffffff0270bd27c
- 0xfffffff0270bd0e8: cmp w1, w9
- 0xfffffff0270bd0ec: b.hi 0xfffffff0270bd284
- 0xfffffff0270bd0f0: orr w9, w0, w1, lsl #16
- 0xfffffff0270bd0f4: ldr w11, [x10, #0xda0]
- 0xfffffff0270bd0f8: cmn w11, #0x1
- 0xfffffff0270bd0fc: ccmp w9, w11, #0x4, ne
- 0xfffffff0270bd100: b.ne 0xfffffff0270bd1b0
- 0xfffffff0270bd104: str w9, [x10, #0xda0]
- 0xfffffff0270bd108: ldr x10, [x10, #0xd80]
- 0xfffffff0270bd10c: str w9, [x10, #0x1210]
+ 0xfffffff0270bd028: sub sp, sp, #0x70
+ 0xfffffff0270bd02c: stp x20, x19, [sp, #0x50]
+ 0xfffffff0270bd030: stp x29, x30, [sp, #0x60]
+ 0xfffffff0270bd034: add x29, sp, #0x60
+ 0xfffffff0270bd038: adrp x19, 0xfffffff027090000
+ 0xfffffff0270bd03c: ldr x9, [x19, #0x650]
+ 0xfffffff0270bd040: ldr w8, [x9, #0x1c]
+ 0xfffffff0270bd044: tbz w8, #0x6, 0xfffffff0270bd0e4
+ 0xfffffff0270bd048: mov w10, #0x0
+ 0xfffffff0270bd04c: add x8, x9, #0xdc6
+ 0xfffffff0270bd050: mov w9, #0x1
+ 0xfffffff0270bd054: casab w10, w9, [x8]
+ 0xfffffff0270bd058: ldr x8, [x19, #0x650]
+ 0xfffffff0270bd05c: cmp w10, #0x0
+ 0xfffffff0270bd060: b.ne 0xfffffff0270bd1b0
+ 0xfffffff0270bd064: ldr w9, [x8, #0x14]
+ 0xfffffff0270bd068: add w9, w9, #0x1
+ 0xfffffff0270bd06c: ubfiz x2, x9, #6, #32
+ 0xfffffff0270bd070: add x1, x8, #0xdb0
+ 0xfffffff0270bd074: bl 0xfffffff0270bce04
+ 0xfffffff0270bd078: ldr x8, [x19, #0x650]
+ 0xfffffff0270bd07c: ldr x8, [x8, #0xd88]
+ 0xfffffff0270bd080: str w0, [x8, #0x1200]
  ... (27 changed ops total, truncated)
```
##### `0xfffffff0270bcda0` → `0xfffffff0270bce04` (192 → 136 instrs — refs: 'paddr', 'sptm_internal.h', 'enforce_paddr_managed')
```diff
  0xfffffff0270bcda0: pacibsp
- 0xfffffff0270bcda4: sub sp, sp, #0x70
- 0xfffffff0270bcda8: stp x20, x19, [sp, #0x50]
- 0xfffffff0270bcdac: stp x29, x30, [sp, #0x60]
- 0xfffffff0270bcdb0: add x29, sp, #0x60
- 0xfffffff0270bcdb4: adrp x20, 0xfffffff027090000
- 0xfffffff0270bcdb8: ldr x9, [x20, #0x650]
- 0xfffffff0270bcdbc: ldr w8, [x9, #0x14]
- 0xfffffff0270bcdc0: tbz w8, #0x6, 0xfffffff0270bcebc
- 0xfffffff0270bcdc4: mov w10, #0x0
- 0xfffffff0270bcdc8: add x8, x9, #0xdbe
- 0xfffffff0270bcdcc: mov w9, #0x1
- 0xfffffff0270bcdd0: casab w10, w9, [x8]
- 0xfffffff0270bcdd4: ldr x8, [x20, #0x650]
- 0xfffffff0270bcdd8: cmp w10, #0x0
- 0xfffffff0270bcddc: b.ne 0xfffffff0270bd000
- 0xfffffff0270bcde0: ldr x9, [x8, #0xda8]
+ 0xfffffff0270bce08: sub sp, sp, #0x60
+ 0xfffffff0270bce0c: stp x22, x21, [sp, #0x30]
+ 0xfffffff0270bce10: stp x20, x19, [sp, #0x40]
+ 0xfffffff0270bce14: stp x29, x30, [sp, #0x50]
+ 0xfffffff0270bce18: add x29, sp, #0x50
+ 0xfffffff0270bce1c: mov x19, x0
+ 0xfffffff0270bce20: ldr x9, [x1]
  0xfffffff0270bcde4: cmn x9, #0x1
- 0xfffffff0270bcde8: ccmp x0, x9, #0x4, ne
- 0xfffffff0270bcdec: b.ne 0xfffffff0270bd060
- 0xfffffff0270bcdf0: ldr x10, [x8, #0xd68]
- 0xfffffff0270bcdf4: cmp x0, x10
+ 0xfffffff0270bce28: ccmp x19, x9, #0x4, ne
+ 0xfffffff0270bce2c: b.ne 0xfffffff0270bcfe4
+ 0xfffffff0270bce30: adrp x8, 0xfffffff027090000
+ 0xfffffff0270bce34: ldr x8, [x8, #0x650]
+ 0xfffffff0270bce38: ldr x10, [x8, #0xd70]
+ 0xfffffff0270bce3c: cmp x19, x10
  0xfffffff0270bcdf8: b.lo 0xfffffff0270bce0c
- 0xfffffff0270bcdfc: ldr x11, [x8, #0xd70]
+ 0xfffffff0270bce44: ldr x11, [x8, #0xd78]
  0xfffffff0270bce00: add x10, x11, x10
- 0xfffffff0270bce04: cmp x0, x10
- 0xfffffff0270bce08: b.lo 0xfffffff0270bce2c
+ 0xfffffff0270bce4c: cmp x19, x10
+ 0xfffffff0270bce50: b.lo 0xfffffff0270bce70
  ... (25 changed ops total, truncated)
```
##### `0xfffffff0270df3dc` → `0xfffffff0270df3cc` (91 → 94 instrs — refs: 'INVALID_FRAME_TYPE', 'cpu_page_tsd', '%s: Type (%s) class of FTE (%p) does not match the type clas')
```diff
  0xfffffff0270df404: cmp w9, #0x3
- 0xfffffff0270df408: b.ne 0xfffffff0270df43c
+ 0xfffffff0270df3f8: b.ne 0xfffffff0270df450
  0xfffffff0270df40c: ldr w9, [x0, #0xc]
- 0xfffffff0270df410: cbnz w9, 0xfffffff0270df474
- 0xfffffff0270df414: sub w9, w1, #0x40
- 0xfffffff0270df418: cmp w9, #0x3
- 0xfffffff0270df41c: b.hi 0xfffffff0270df428
- 0xfffffff0270df420: cmp w9, #0x2
+ 0xfffffff0270df400: cbnz w9, 0xfffffff0270df488
+ 0xfffffff0270df404: sub w9, w1, #0x42
+ 0xfffffff0270df408: cmn w9, #0x3
+ 0xfffffff0270df40c: b.hi 0xfffffff0270df434
+ 0xfffffff0270df410: cmp w8, #0x43
+ 0xfffffff0270df414: b.eq 0xfffffff0270df444
+ 0xfffffff0270df418: ldr w9, [x0, #0x8]
+ 0xfffffff0270df41c: cbz w9, 0xfffffff0270df444
+ 0xfffffff0270df420: cmp w8, #0x43
+ 0xfffffff0270df424: b.ls 0xfffffff0270df4cc
+ 0xfffffff0270df428: adrp x8, 0xfffffff02700f000
+ 0xfffffff0270df42c: add x8, x8, #0xda4
+ 0xfffffff0270df430: b 0xfffffff0270df4d8
+ 0xfffffff0270df434: cmp w8, #0x3f
  0xfffffff0270df43c: cmp w8, #0x43
- 0xfffffff0270df440: b.hi 0xfffffff0270df514
+ 0xfffffff0270df454: b.hi 0xfffffff0270df520
  0xfffffff0270df474: cmp w1, #0x43
- 0xfffffff0270df478: b.hi 0xfffffff0270df520
+ 0xfffffff0270df48c: b.hi 0xfffffff0270df52c
  0xfffffff0270df488: stp x8, x9, [sp, #0x20]
- 0xfffffff0270df48c: mov w8, #0x113e
+ 0xfffffff0270df4a0: mov w8, #0x116b
  0xfffffff0270df4b4: bl 0xfffffff0270f77b0
- 0xfffffff0270df4b8: cmp w8, #0x43
- 0xfffffff0270df4bc: b.hi 0xfffffff0270df52c
  0xfffffff0270df4cc: cmp w1, #0x43
- 0xfffffff0270df4d0: b.hi 0xfffffff0270df53c
+ 0xfffffff0270df4dc: b.hi 0xfffffff0270df538
  0xfffffff0270df4e4: stp x0, x8, [sp, #0x18]
- 0xfffffff0270df4e8: mov w8, #0x114d
+ 0xfffffff0270df4f4: mov w8, #0x117b
  ... (22 changed ops total, truncated)
```
##### `0xfffffff0270b25f8` → `0xfffffff0270b2614` (1593 → 1670 instrs — refs: 'random-seed', 'cl4-entropy', '/chosen')
```diff
  0xfffffff0270b25f8: pacibsp
- 0xfffffff0270b25fc: sub sp, sp, #0xd0
- 0xfffffff0270b2600: stp x28, x27, [sp, #0x70]
- 0xfffffff0270b2604: stp x26, x25, [sp, #0x80]
- 0xfffffff0270b2608: stp x24, x23, [sp, #0x90]
- 0xfffffff0270b260c: stp x22, x21, [sp, #0xa0]
- 0xfffffff0270b2610: stp x20, x19, [sp, #0xb0]
- 0xfffffff0270b2614: stp x29, x30, [sp, #0xc0]
- 0xfffffff0270b2618: add x29, sp, #0xc0
+ 0xfffffff0270b2618: sub sp, sp, #0xe0
+ 0xfffffff0270b261c: stp x28, x27, [sp, #0x80]
+ 0xfffffff0270b2620: stp x26, x25, [sp, #0x90]
+ 0xfffffff0270b2624: stp x24, x23, [sp, #0xa0]
+ 0xfffffff0270b2628: stp x22, x21, [sp, #0xb0]
+ 0xfffffff0270b262c: stp x20, x19, [sp, #0xc0]
+ 0xfffffff0270b2630: stp x29, x30, [sp, #0xd0]
+ 0xfffffff0270b2634: add x29, sp, #0xd0
  0xfffffff0270b2658: ldsetl x8, x8, [x21]
- 0xfffffff0270b265c: tbnz w8, #0x0, 0xfffffff0270b3cf0
+ 0xfffffff0270b2678: tbnz w8, #0x0, 0xfffffff0270b3e18
  0xfffffff0270b2690: ldapr x8, [x21]
- 0xfffffff0270b2694: tbnz w8, #0x8, 0xfffffff0270b3d10
+ 0xfffffff0270b26b0: tbnz w8, #0x8, 0xfffffff0270b3e38
  0xfffffff0270b2704: cmp x0, #0xc0
- 0xfffffff0270b2708: b.ne 0xfffffff0270b3d34
+ 0xfffffff0270b2724: b.ne 0xfffffff0270b3e5c
  0xfffffff0270b2730: b.ne 0xfffffff0270b27a8
- 0xfffffff0270b2734: str xzr, [sp, #0x60]
- 0xfffffff0270b2738: str wzr, [sp, #0x58]
+ 0xfffffff0270b2750: stur xzr, [x29, #-0x60]
+ 0xfffffff0270b2754: str wzr, [sp, #0x60]
  0xfffffff0270b274c: add x1, x1, #0xba9
- 0xfffffff0270b2750: add x2, sp, #0x60
- 0xfffffff0270b2754: add x3, sp, #0x58
+ 0xfffffff0270b276c: sub x2, x29, #0x60
+ 0xfffffff0270b2770: add x3, sp, #0x60
  0xfffffff0270b2760: b.ne 0xfffffff0270b27a8
- 0xfffffff0270b2764: ldr w8, [sp, #0x58]
+ 0xfffffff0270b2780: ldr w8, [sp, #0x60]
  0xfffffff0270b2768: cmp w8, #0x4
- 0xfffffff0270b276c: b.ne 0xfffffff0270b3d9c
- 0xfffffff0270b2770: ldr x8, [sp, #0x60]
+ 0xfffffff0270b2788: b.ne 0xfffffff0270b3ec4
+ 0xfffffff0270b278c: ldur x8, [x29, #-0x60]
  ... (18 changed ops total, truncated)
```
##### `0xfffffff0270a4564` → `0xfffffff0270a4564` (422 → 423 instrs — refs: '(null)')
```diff
  0xfffffff0270a45d4: cmp x9, x8
- 0xfffffff0270a45d8: b.ne 0xfffffff0270a4a8c
+ 0xfffffff0270a45d8: b.ne 0xfffffff0270a4a90
  0xfffffff0270a4638: ldrb w9, [x19]
- 0xfffffff0270a463c: cbz w9, 0xfffffff0270a4a54
+ 0xfffffff0270a463c: cbz w9, 0xfffffff0270a4a58
  0xfffffff0270a46c4: cbnz w8, 0xfffffff0270a4638
- 0xfffffff0270a46c8: b 0xfffffff0270a4a88
+ 0xfffffff0270a46c8: b 0xfffffff0270a4a8c
  0xfffffff0270a4728: cmp w8, #0x68
- 0xfffffff0270a472c: b.eq 0xfffffff0270a4a40
+ 0xfffffff0270a472c: b.eq 0xfffffff0270a4a2c
  0xfffffff0270a4754: cmp w8, w9
- 0xfffffff0270a4758: b.eq 0xfffffff0270a4a34
+ 0xfffffff0270a4758: b.eq 0xfffffff0270a4a20
  0xfffffff0270a478c: mov w5, #0xa
- 0xfffffff0270a4790: b 0xfffffff0270a48ec
+ 0xfffffff0270a4790: b 0xfffffff0270a48d8
  0xfffffff0270a47d0: str w9, [sp, #0x18]
- 0xfffffff0270a47d4: tbnz w8, #0x0, 0xfffffff0270a49d8
+ 0xfffffff0270a47d4: tbnz w8, #0x0, 0xfffffff0270a49c4
  0xfffffff0270a47e0: mov x5, x0
- 0xfffffff0270a47e4: b 0xfffffff0270a49f8
+ 0xfffffff0270a47e4: b 0xfffffff0270a49e4
  0xfffffff0270a47fc: mov w5, #0x8
- 0xfffffff0270a4800: b 0xfffffff0270a49a4
+ 0xfffffff0270a4800: b 0xfffffff0270a4990
  0xfffffff0270a4824: ldr w9, [x9]
- 0xfffffff0270a4828: tbnz w8, #0x0, 0xfffffff0270a49c4
+ 0xfffffff0270a4828: tbnz w8, #0x0, 0xfffffff0270a49b0
  0xfffffff0270a4830: cbnz w10, 0xfffffff0270a45c4
- 0xfffffff0270a4834: tbz w9, #0x1f, 0xfffffff0270a484c
- 0xfffffff0270a4838: tbnz w8, #0x6, 0xfffffff0270a45c4
- 0xfffffff0270a483c: and w8, w8, w22
- 0xfffffff0270a4840: orr w8, w8, #0x40
- 0xfffffff0270a4844: strb w8, [sp, #0x10]
- 0xfffffff0270a4848: neg w9, w9
+ 0xfffffff0270a4834: tbnz w9, #0x1f, 0xfffffff0270a4a40
  0xfffffff0270a484c: str w9, [sp, #0x14]
- 0xfffffff0270a4850: b 0xfffffff0270a46c0
+ 0xfffffff0270a483c: b 0xfffffff0270a46c0
  ... (17 changed ops total, truncated)
```
##### `0xfffffff0270ab360` → `0xfffffff0270ab360` (305 → 312 instrs — refs: 'sptm_last_phys', 'sptm_first_phys', 'paddr')
```diff
  0xfffffff0270ab398: ccmp x0, x9, #0x2, hs
- 0xfffffff0270ab39c: b.hs 0xfffffff0270ab758
+ 0xfffffff0270ab39c: b.hs 0xfffffff0270ab774
  0xfffffff0270ab3a8: cmn w8, #0x81
- 0xfffffff0270ab3ac: b.ls 0xfffffff0270ab778
+ 0xfffffff0270ab3ac: b.ls 0xfffffff0270ab794
  0xfffffff0270ab3b0: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270ab3b4: cbz x8, 0xfffffff0270ab7c0
+ 0xfffffff0270ab3b4: cbz x8, 0xfffffff0270ab7dc
  0xfffffff0270ab3c8: cmp x0, x9
- 0xfffffff0270ab3cc: b.lo 0xfffffff0270ab7cc
+ 0xfffffff0270ab3cc: b.lo 0xfffffff0270ab7e8
  0xfffffff0270ab3d0: cmp x0, x10
- 0xfffffff0270ab3d4: b.hs 0xfffffff0270ab7cc
+ 0xfffffff0270ab3d4: b.hs 0xfffffff0270ab7e8
  0xfffffff0270ab3fc: adrp x12, 0xfffffff027091000
- 0xfffffff0270ab400: mov w14, #0x3
- 0xfffffff0270ab404: adrp x15, 0xfffffff027091000
- 0xfffffff0270ab408: add x15, x15, #0x190
+ 0xfffffff0270ab400: mov w13, #0x3
+ 0xfffffff0270ab404: mov w15, #0x2
+ 0xfffffff0270ab408: adrp x17, 0xfffffff027091000
+ 0xfffffff0270ab40c: add x17, x17, #0x190
  0xfffffff0270ab40c: ldr x8, [x22, x9, lsl #3]
- 0xfffffff0270ab410: ldr x13, [x19, #0x1f8]
+ 0xfffffff0270ab414: ldr x14, [x19, #0x1f8]
  0xfffffff0270ab414: ldr x16, [x20, #0x200]
- 0xfffffff0270ab418: and x17, x8, #0x3fff
- 0xfffffff0270ab41c: cmp x17, #0x0
- 0xfffffff0270ab420: ccmp x8, x13, #0x0, eq
+ 0xfffffff0270ab41c: and x0, x8, #0x3fff
+ 0xfffffff0270ab420: cmp x0, #0x0
+ 0xfffffff0270ab424: ccmp x8, x14, #0x0, eq
  0xfffffff0270ab424: ccmp x8, x16, #0x2, hs
- 0xfffffff0270ab428: b.hs 0xfffffff0270ab564
- 0xfffffff0270ab42c: mov w17, #0x0
- 0xfffffff0270ab430: sub x13, x8, x13
- 0xfffffff0270ab434: lsr x13, x13, #14
+ 0xfffffff0270ab42c: b.hs 0xfffffff0270ab580
+ 0xfffffff0270ab430: mov w0, #0x0
+ 0xfffffff0270ab434: sub x14, x8, x14
+ 0xfffffff0270ab438: lsr x14, x14, #14
  ... (17 changed ops total, truncated)
```
##### `0xfffffff0270bd890` → `0xfffffff0270bd86c` (519 → 519 instrs — refs: 'nvme_instance->allowed_functions', 'call', 'nvme.c')
```diff
  0xfffffff0270bd8bc: ldr x9, [x21, #0x650]
- 0xfffffff0270bd8c0: ldr w8, [x9, #0x14]
+ 0xfffffff0270bd89c: ldr w8, [x9, #0x1c]
  0xfffffff0270bd8e8: lsl w8, w0, #4
- 0xfffffff0270bd8ec: add x9, x9, #0x19
+ 0xfffffff0270bd8c8: add x9, x9, #0x21
  0xfffffff0270bd924: b.ne 0xfffffff0270bdfd4
- 0xfffffff0270bd928: ldrb w9, [x11, #0x18]
+ 0xfffffff0270bd904: ldrb w9, [x11, #0x20]
  0xfffffff0270bd92c: tst w9, #0x1
- 0xfffffff0270bd930: mov w9, #0x120
- 0xfffffff0270bd934: mov w12, #0x130
+ 0xfffffff0270bd90c: mov w9, #0x128
+ 0xfffffff0270bd910: mov w12, #0x138
  0xfffffff0270bd978: b.ne 0xfffffff0270be030
- 0xfffffff0270bd97c: ldrb w12, [x9, #0x18]
- 0xfffffff0270bd980: add x13, x9, #0x130
- 0xfffffff0270bd984: add x11, x9, #0x120
+ 0xfffffff0270bd958: ldrb w12, [x9, #0x20]
+ 0xfffffff0270bd95c: add x13, x9, #0x138
+ 0xfffffff0270bd960: add x11, x9, #0x128
  0xfffffff0270bd998: tbz w12, #0x0, 0xfffffff0270bd9d8
- 0xfffffff0270bd99c: add x9, x9, #0x140
+ 0xfffffff0270bd978: add x9, x9, #0x148
  0xfffffff0270bd9c8: ldr x9, [x21, #0x650]
- 0xfffffff0270bd9cc: add x11, x9, #0x140
+ 0xfffffff0270bd9a8: add x11, x9, #0x148
  0xfffffff0270bd9d8: strh wzr, [x19]
- 0xfffffff0270bd9dc: ldrb w11, [x9, #0xff0]
+ 0xfffffff0270bd9b8: ldrb w11, [x9, #0xff8]
  0xfffffff0270bd9e0: tbz w11, #0x0, 0xfffffff0270bd9f8
- 0xfffffff0270bd9e4: ldr x9, [x9, #0xfe8]
+ 0xfffffff0270bd9c0: ldr x9, [x9, #0xff0]
  0xfffffff0270bd9fc: ldr x9, [x21, #0x650]
- 0xfffffff0270bda00: ldr x9, [x9, #0xd50]
+ 0xfffffff0270bd9dc: ldr x9, [x9, #0xd58]
  0xfffffff0270bda24: ldr x11, [x21, #0x650]
- 0xfffffff0270bda28: ldr x12, [x11, #0xd50]
+ 0xfffffff0270bda04: ldr x12, [x11, #0xd58]
  0xfffffff0270bda40: b.ne 0xfffffff0270bde48
- 0xfffffff0270bda44: ldrb w9, [x11, #0xdc2]
+ 0xfffffff0270bda20: ldrb w9, [x11, #0xdca]
  ... (15 changed ops total, truncated)
```
##### `0xfffffff0270bc240` → `0xfffffff0270bc390` (261 → 261 instrs — refs: 'nvme_instance->allowed_functions', 'call', 'nvme.c')
```diff
  0xfffffff0270bc264: ldr x8, [x20, #0x650]
- 0xfffffff0270bc268: ldr w9, [x8, #0x14]
+ 0xfffffff0270bc3b8: ldr w9, [x8, #0x1c]
  0xfffffff0270bc26c: tbz w9, #0x9, 0xfffffff0270bc3e4
- 0xfffffff0270bc270: ldrb w9, [x8, #0x18]
+ 0xfffffff0270bc3c0: ldrb w9, [x8, #0x20]
  0xfffffff0270bc29c: bfi w10, w19, #4, #28
- 0xfffffff0270bc2a0: add x8, x8, #0x19
+ 0xfffffff0270bc3f0: add x8, x8, #0x21
  0xfffffff0270bc2c8: mov w10, #0x0
- 0xfffffff0270bc2cc: add x11, x8, #0x544
+ 0xfffffff0270bc41c: add x11, x8, #0x54c
  0xfffffff0270bc300: b.ne 0xfffffff0270bc5cc
- 0xfffffff0270bc304: add x11, x9, #0x140
+ 0xfffffff0270bc454: add x11, x9, #0x148
  0xfffffff0270bc314: str w2, [x11, x21, lsl #2]
- 0xfffffff0270bc318: add x10, x9, #0x130
+ 0xfffffff0270bc468: add x10, x9, #0x138
  0xfffffff0270bc320: add x24, x10, x21, lsl #7
- 0xfffffff0270bc324: add x9, x9, #0x120
+ 0xfffffff0270bc474: add x9, x9, #0x128
  0xfffffff0270bc364: ldr x8, [x20, #0x650]
- 0xfffffff0270bc368: add x8, x8, #0x544
+ 0xfffffff0270bc4b8: add x8, x8, #0x54c
  0xfffffff0270bc3ac: ldr x10, [x20, #0x650]
- 0xfffffff0270bc3b0: add x10, x10, #0x19
+ 0xfffffff0270bc500: add x10, x10, #0x21
  0xfffffff0270bc404: add x9, x9, #0xf56
- 0xfffffff0270bc408: mov w10, #0x272
+ 0xfffffff0270bc558: mov w10, #0x273
  0xfffffff0270bc560: bl 0xfffffff0270f77b0
- 0xfffffff0270bc564: add x8, x8, #0x19
+ 0xfffffff0270bc6b4: add x8, x8, #0x21
  0xfffffff0270bc584: add x11, x11, #0xb57
- 0xfffffff0270bc588: mov w12, #0x51a
+ 0xfffffff0270bc6d8: mov w12, #0x51d
  0xfffffff0270bc5c8: bl 0xfffffff0270f77b0
- 0xfffffff0270bc5cc: add x8, x9, #0x544
+ 0xfffffff0270bc71c: add x8, x9, #0x54c
  0xfffffff0270bc620: add x10, x10, #0xd28
- 0xfffffff0270bc624: mov w12, #0x522
+ 0xfffffff0270bc774: mov w12, #0x525
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270be0ac` → `0xfffffff0270be088` (472 → 472 instrs — refs: 'addr', 'nvme_validation.h', 'validate_nvme_page')
```diff
  0xfffffff0270be0d4: ldr x8, [x21, #0x650]
- 0xfffffff0270be0d8: ldr w9, [x8, #0x14]
+ 0xfffffff0270be0b4: ldr w9, [x8, #0x1c]
  0xfffffff0270be190: ldr x8, [x21, #0x650]
- 0xfffffff0270be194: add x8, x8, #0x19
+ 0xfffffff0270be170: add x8, x8, #0x21
  0xfffffff0270be1ac: b.ne 0xfffffff0270be6f8
- 0xfffffff0270be1b0: ldrb w9, [x8, #0x18]
+ 0xfffffff0270be18c: ldrb w9, [x8, #0x20]
  0xfffffff0270be1b4: tst w9, #0x1
- 0xfffffff0270be1b8: mov w9, #0x120
- 0xfffffff0270be1bc: mov w10, #0x130
+ 0xfffffff0270be194: mov w9, #0x128
+ 0xfffffff0270be198: mov w10, #0x138
  0xfffffff0270be1e8: and w10, w9, #0x1f00
- 0xfffffff0270be1ec: add x9, x8, #0x746
+ 0xfffffff0270be1c8: add x9, x8, #0x74e
  0xfffffff0270be1f0: strh w10, [x9, x22, lsl #1]
- 0xfffffff0270be1f4: ldrb w10, [x8, #0xdc2]
+ 0xfffffff0270be1d0: ldrb w10, [x8, #0xdca]
  0xfffffff0270be214: lsl x28, x22, #11
- 0xfffffff0270be218: ldr x10, [x8, #0xd60]
+ 0xfffffff0270be1f4: ldr x10, [x8, #0xd68]
  0xfffffff0270be224: str x27, [sp, #0x58]
- 0xfffffff0270be228: ldr x20, [x8, #0xd58]
+ 0xfffffff0270be204: ldr x20, [x8, #0xd60]
  0xfffffff0270be264: b.ne 0xfffffff0270be75c
- 0xfffffff0270be268: ldr x10, [x8, #0xd68]
+ 0xfffffff0270be244: ldr x10, [x8, #0xd70]
  0xfffffff0270be270: b.lo 0xfffffff0270be284
- 0xfffffff0270be274: ldr x8, [x8, #0xd70]
+ 0xfffffff0270be250: ldr x8, [x8, #0xd78]
  0xfffffff0270be2d4: ldr x8, [x24, #0x650]
- 0xfffffff0270be2d8: ldr x9, [x8, #0xd68]
+ 0xfffffff0270be2b4: ldr x9, [x8, #0xd70]
  0xfffffff0270be2e0: b.lo 0xfffffff0270be2f4
- 0xfffffff0270be2e4: ldr x10, [x8, #0xd70]
+ 0xfffffff0270be2c0: ldr x10, [x8, #0xd78]
  0xfffffff0270be31c: mov x21, x20
- 0xfffffff0270be320: add x8, x8, #0x746
+ 0xfffffff0270be2fc: add x8, x8, #0x74e
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270be80c` → `0xfffffff0270be7e8` (133 → 133 instrs — refs: 'nvme_instance->allowed_functions', 'call', 'nvme.c')
```diff
  0xfffffff0270be824: ldr x9, [x19, #0x650]
- 0xfffffff0270be828: ldr w8, [x9, #0x14]
+ 0xfffffff0270be804: ldr w8, [x9, #0x1c]
  0xfffffff0270be82c: tbz w8, #0x0, 0xfffffff0270be930
- 0xfffffff0270be830: ldr x0, [x9, #0x120]
+ 0xfffffff0270be80c: ldr x0, [x9, #0x128]
  0xfffffff0270be838: ldr x8, [x19, #0x650]
- 0xfffffff0270be83c: ldr x8, [x8, #0xd50]
+ 0xfffffff0270be818: ldr x8, [x8, #0xd58]
  0xfffffff0270be860: ldr x9, [x19, #0x650]
- 0xfffffff0270be864: ldr x11, [x9, #0xd50]
+ 0xfffffff0270be840: ldr x11, [x9, #0xd58]
  0xfffffff0270be87c: ldr x8, [x19, #0x650]
- 0xfffffff0270be880: ldr x0, [x8, #0x128]
+ 0xfffffff0270be85c: ldr x0, [x8, #0x130]
  0xfffffff0270be888: ldr x8, [x19, #0x650]
- 0xfffffff0270be88c: ldr x8, [x8, #0xd50]
+ 0xfffffff0270be868: ldr x8, [x8, #0xd58]
  0xfffffff0270be8a8: ldr x9, [x19, #0x650]
- 0xfffffff0270be8ac: ldr x11, [x9, #0xd50]
+ 0xfffffff0270be888: ldr x11, [x9, #0xd58]
  0xfffffff0270be8c4: ldr x8, [x19, #0x650]
- 0xfffffff0270be8c8: ldr x8, [x8, #0xd50]
+ 0xfffffff0270be8a4: ldr x8, [x8, #0xd58]
  0xfffffff0270be8e8: ldr x8, [x19, #0x650]
- 0xfffffff0270be8ec: ldrb w9, [x8, #0xd79]
+ 0xfffffff0270be8c8: ldrb w9, [x8, #0xd81]
  0xfffffff0270be8f0: tbz w9, #0x0, 0xfffffff0270be900
- 0xfffffff0270be8f4: ldr w9, [x8, #0x14]
+ 0xfffffff0270be8d0: ldr w9, [x8, #0x1c]
  0xfffffff0270be8fc: b 0xfffffff0270be91c
- 0xfffffff0270be900: ldrb w9, [x8, #0x18]
+ 0xfffffff0270be8dc: ldrb w9, [x8, #0x20]
  0xfffffff0270be910: csel w9, w10, w9, ne
- 0xfffffff0270be914: ldr w10, [x8, #0x14]
+ 0xfffffff0270be8f0: ldr w10, [x8, #0x1c]
  0xfffffff0270be918: orr w9, w9, w10
- 0xfffffff0270be91c: str w9, [x8, #0x14]
+ 0xfffffff0270be8f8: str w9, [x8, #0x1c]
  0xfffffff0270be940: add x8, x8, #0xf56
- 0xfffffff0270be944: mov w9, #0x272
+ 0xfffffff0270be920: mov w9, #0x273
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270bea20` → `0xfffffff0270be9fc` (629 → 630 instrs — refs: 'NVMe', '/defaults', 'nvme-iboot-sptm-security')
```diff
  0xfffffff0270bea8c: cmp w0, #0x1
- 0xfffffff0270bea90: b.ne 0xfffffff0270bf2e4
+ 0xfffffff0270bea6c: b.ne 0xfffffff0270bf2c4
  0xfffffff0270bead8: cmp w0, #0x1
- 0xfffffff0270beadc: b.ne 0xfffffff0270bf2fc
+ 0xfffffff0270beab8: b.ne 0xfffffff0270bf2dc
  0xfffffff0270beafc: cmp w0, #0x1
- 0xfffffff0270beb00: b.ne 0xfffffff0270bf314
+ 0xfffffff0270beadc: b.ne 0xfffffff0270bf2f4
  0xfffffff0270beb30: cset w9, eq
- 0xfffffff0270beb34: strb w9, [x8, #0xd79]
+ 0xfffffff0270beb10: strb w9, [x8, #0xd81]
  0xfffffff0270beb60: mov w9, #0x1
- 0xfffffff0270beb64: strb w9, [x8, #0xd79]
+ 0xfffffff0270beb40: strb w9, [x8, #0xd81]
  0xfffffff0270beb6c: mov w9, #0x0
- 0xfffffff0270beb70: strb w9, [x8, #0xff1]
+ 0xfffffff0270beb4c: strb w9, [x8, #0xff9]
  0xfffffff0270beb98: ldr x9, [x23, #0x650]
- 0xfffffff0270beb9c: strb w8, [x9, #0x18]
+ 0xfffffff0270beb78: strb w8, [x9, #0x20]
  0xfffffff0270bebc8: mov w9, #0x1
- 0xfffffff0270bebcc: strb w9, [x8, #0xd78]
+ 0xfffffff0270beba8: strb w9, [x8, #0xd80]
  0xfffffff0270bebec: cmp w0, #0x1
- 0xfffffff0270bebf0: b.ne 0xfffffff0270bf32c
+ 0xfffffff0270bebcc: b.ne 0xfffffff0270bf30c
  0xfffffff0270bec28: ldr x9, [x23, #0x650]
- 0xfffffff0270bec2c: strb w8, [x9, #0xdc2]
+ 0xfffffff0270bec08: strb w8, [x9, #0xdca]
  0xfffffff0270bec54: ldr x9, [x23, #0x650]
- 0xfffffff0270bec58: strb w8, [x9, #0xff0]
+ 0xfffffff0270bec34: strb w8, [x9, #0xff8]
  0xfffffff0270bec7c: cmp w0, #0x1
- 0xfffffff0270bec80: b.ne 0xfffffff0270bf344
+ 0xfffffff0270bec5c: b.ne 0xfffffff0270bf324
  0xfffffff0270bec88: cmp w8, #0x3f
- 0xfffffff0270bec8c: b.ls 0xfffffff0270bf35c
+ 0xfffffff0270bec68: b.ls 0xfffffff0270bf33c
  0xfffffff0270bec9c: cmp x8, #0xa
- 0xfffffff0270beca0: b.ls 0xfffffff0270bf374
+ 0xfffffff0270bec7c: b.ls 0xfffffff0270bf354
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270e44fc` → `0xfffffff0270e4534` (224 → 222 instrs — refs: 'sptm_iommus.c', 'iommu_update_page_refcount', '%s(%s:%d) - fte(%p), fte->type(%s), current_iommu(%u)\n')
```diff
  0xfffffff0270e4510: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270e4514: cbz x8, 0xfffffff0270e471c
+ 0xfffffff0270e454c: cbz x8, 0xfffffff0270e474c
  0xfffffff0270e4528: cmp x9, #0x9
- 0xfffffff0270e452c: b.hs 0xfffffff0270e46f4
+ 0xfffffff0270e4564: b.hs 0xfffffff0270e4724
  0xfffffff0270e4544: ldrb w8, [x11]
- 0xfffffff0270e4548: tbz w8, #0x0, 0xfffffff0270e4860
+ 0xfffffff0270e4580: tbz w8, #0x0, 0xfffffff0270e4890
  0xfffffff0270e454c: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270e4550: cbz x8, 0xfffffff0270e4728
+ 0xfffffff0270e4588: cbz x8, 0xfffffff0270e4758
  0xfffffff0270e4564: cmp x12, #0x9
- 0xfffffff0270e4568: b.hs 0xfffffff0270e46f4
+ 0xfffffff0270e45a0: b.hs 0xfffffff0270e4724
  0xfffffff0270e4588: lsr x12, x12, x13
- 0xfffffff0270e458c: tbz w12, #0x0, 0xfffffff0270e4734
+ 0xfffffff0270e45c4: tbz w12, #0x0, 0xfffffff0270e4764
  0xfffffff0270e4590: mrs x10, S3_6_C15_C8_0
- 0xfffffff0270e4594: cbz x10, 0xfffffff0270e4778
+ 0xfffffff0270e45cc: cbz x10, 0xfffffff0270e47a8
  0xfffffff0270e45a8: cmp x11, #0x9
- 0xfffffff0270e45ac: b.hs 0xfffffff0270e4704
+ 0xfffffff0270e45e4: b.hs 0xfffffff0270e4734
  0xfffffff0270e45bc: ldrb w11, [x9, x11]
- 0xfffffff0270e45c0: tbz w11, #0x0, 0xfffffff0270e4860
+ 0xfffffff0270e45f8: tbz w11, #0x0, 0xfffffff0270e4890
  0xfffffff0270e45d4: cmp w10, #0x6
- 0xfffffff0270e45d8: b.eq 0xfffffff0270e46e4
+ 0xfffffff0270e4610: b.eq 0xfffffff0270e4714
  0xfffffff0270e45dc: mrs x10, S3_6_C15_C8_0
- 0xfffffff0270e45e0: cbz x10, 0xfffffff0270e4784
+ 0xfffffff0270e4618: cbz x10, 0xfffffff0270e47b4
  0xfffffff0270e45f4: cmp x11, #0x9
- 0xfffffff0270e45f8: b.hs 0xfffffff0270e4704
+ 0xfffffff0270e4630: b.hs 0xfffffff0270e4734
  0xfffffff0270e4608: ldrb w9, [x11]
- 0xfffffff0270e460c: tbz w9, #0x0, 0xfffffff0270e4860
+ 0xfffffff0270e4644: tbz w9, #0x0, 0xfffffff0270e4890
  0xfffffff0270e4620: cmp w12, #0x3
- 0xfffffff0270e4624: b.ne 0xfffffff0270e4790
+ 0xfffffff0270e465c: b.ne 0xfffffff0270e47c0
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270e756c` → `0xfffffff0270e759c` (2132 → 2132 instrs — refs: '/Library/Caches/com.apple.xbs/3454016F-F0CD-411F-B531-A062C4', 'Could not find device tree in handoff region', '!(io_range->flags & HIB_PHYS_RANGE_FLAG_PROHIBITED)')
```diff
  0xfffffff0270e7764: adrp x0, 0xfffffff027016000
- 0xfffffff0270e7768: add x0, x0, #0x68c
+ 0xfffffff0270e7798: add x0, x0, #0x7c7
  0xfffffff0270e9404: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9408: add x0, x0, #0x68c
+ 0xfffffff0270e9438: add x0, x0, #0x7c7
  0xfffffff0270e9524: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9528: add x0, x0, #0x68c
+ 0xfffffff0270e9558: add x0, x0, #0x7c7
  0xfffffff0270e9544: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9548: add x0, x0, #0x68c
+ 0xfffffff0270e9578: add x0, x0, #0x7c7
  0xfffffff0270e955c: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9560: add x0, x0, #0x68c
+ 0xfffffff0270e9590: add x0, x0, #0x7c7
  0xfffffff0270e9578: adrp x0, 0xfffffff027016000
- 0xfffffff0270e957c: add x0, x0, #0x68c
+ 0xfffffff0270e95ac: add x0, x0, #0x7c7
  0xfffffff0270e9598: adrp x0, 0xfffffff027016000
- 0xfffffff0270e959c: add x0, x0, #0x68c
+ 0xfffffff0270e95cc: add x0, x0, #0x7c7
  0xfffffff0270e95b0: adrp x0, 0xfffffff027016000
- 0xfffffff0270e95b4: add x0, x0, #0x68c
+ 0xfffffff0270e95e4: add x0, x0, #0x7c7
  0xfffffff0270e95cc: adrp x0, 0xfffffff027016000
- 0xfffffff0270e95d0: add x0, x0, #0x68c
+ 0xfffffff0270e9600: add x0, x0, #0x7c7
  0xfffffff0270e95e4: adrp x0, 0xfffffff027016000
- 0xfffffff0270e95e8: add x0, x0, #0x68c
+ 0xfffffff0270e9618: add x0, x0, #0x7c7
  0xfffffff0270e9600: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9604: add x0, x0, #0x68c
+ 0xfffffff0270e9634: add x0, x0, #0x7c7
  0xfffffff0270e9618: adrp x0, 0xfffffff027016000
- 0xfffffff0270e961c: add x0, x0, #0x68c
+ 0xfffffff0270e964c: add x0, x0, #0x7c7
  0xfffffff0270e9630: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9634: add x0, x0, #0x68c
+ 0xfffffff0270e9664: add x0, x0, #0x7c7
  0xfffffff0270e964c: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9650: add x0, x0, #0x68c
+ 0xfffffff0270e9680: add x0, x0, #0x7c7
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270ce874` → `0xfffffff0270ce864` (3364 → 3364 instrs — refs: 'dart-id', 'name', 'dart-sep')
```diff
  0xfffffff0270d0c04: add x8, x8, #0x5fe
- 0xfffffff0270d0c08: mov w9, #0x1ad5
+ 0xfffffff0270d0bf8: mov w9, #0x1adf
  0xfffffff0270d0c40: str x8, [sp, #0x20]
- 0xfffffff0270d0c44: mov w8, #0x1a20
+ 0xfffffff0270d0c34: mov w8, #0x1a2a
  0xfffffff0270d0c50: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d0c54: add x10, x10, #0x14f
+ 0xfffffff0270d0c44: add x10, x10, #0x232
  0xfffffff0270d0e84: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d0e88: add x10, x10, #0x14f
+ 0xfffffff0270d0e78: add x10, x10, #0x232
  0xfffffff0270d0eb4: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d0eb8: add x10, x10, #0x14f
+ 0xfffffff0270d0ea8: add x10, x10, #0x232
  0xfffffff0270d14fc: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d1500: add x10, x10, #0x14f
+ 0xfffffff0270d14f0: add x10, x10, #0x232
  0xfffffff0270d1534: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d1538: add x10, x10, #0x14f
+ 0xfffffff0270d1528: add x10, x10, #0x232
  0xfffffff0270d1564: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d1568: add x10, x10, #0x14f
+ 0xfffffff0270d1558: add x10, x10, #0x232
  0xfffffff0270d158c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d1590: add x10, x10, #0x14f
+ 0xfffffff0270d1580: add x10, x10, #0x232
  0xfffffff0270d15b8: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d15bc: add x10, x10, #0x14f
+ 0xfffffff0270d15ac: add x10, x10, #0x232
  0xfffffff0270d1928: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d192c: add x10, x10, #0x14f
+ 0xfffffff0270d191c: add x10, x10, #0x232
```
##### `0xfffffff0270cd9c0` → `0xfffffff0270cd9b0` (941 → 941 instrs — refs: '/chosen', 'debug-enabled', 'dart-clock-protection')
```diff
  0xfffffff0270ce6b0: adrp x10, 0xfffffff02700b000
- 0xfffffff0270ce6b4: add x10, x10, #0x14f
+ 0xfffffff0270ce6a4: add x10, x10, #0x232
  0xfffffff0270ce6e8: adrp x10, 0xfffffff02700b000
- 0xfffffff0270ce6ec: add x10, x10, #0x14f
+ 0xfffffff0270ce6dc: add x10, x10, #0x232
  0xfffffff0270ce710: adrp x10, 0xfffffff02700b000
- 0xfffffff0270ce714: add x10, x10, #0x14f
+ 0xfffffff0270ce704: add x10, x10, #0x232
  0xfffffff0270ce738: adrp x10, 0xfffffff02700b000
- 0xfffffff0270ce73c: add x10, x10, #0x14f
+ 0xfffffff0270ce72c: add x10, x10, #0x232
  0xfffffff0270ce760: adrp x10, 0xfffffff02700b000
- 0xfffffff0270ce764: add x10, x10, #0x14f
+ 0xfffffff0270ce754: add x10, x10, #0x232
  0xfffffff0270ce790: adrp x10, 0xfffffff02700b000
- 0xfffffff0270ce794: add x10, x10, #0x14f
+ 0xfffffff0270ce784: add x10, x10, #0x232
  0xfffffff0270ce7dc: adrp x10, 0xfffffff02700b000
- 0xfffffff0270ce7e0: add x10, x10, #0x14f
+ 0xfffffff0270ce7d0: add x10, x10, #0x232
  0xfffffff0270ce804: adrp x10, 0xfffffff02700b000
- 0xfffffff0270ce808: add x10, x10, #0x14f
+ 0xfffffff0270ce7f8: add x10, x10, #0x232
  0xfffffff0270ce82c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270ce830: add x10, x10, #0x14f
+ 0xfffffff0270ce820: add x10, x10, #0x232
```
##### `0xfffffff0270ea7e0` → `0xfffffff0270ea810` (1865 → 1865 instrs — refs: 'key-sptm-ctrr', 'key-xnu-ctrr', 'key-exclave-original')
```diff
  0xfffffff0270eb8fc: adrp x0, 0xfffffff027016000
- 0xfffffff0270eb900: add x0, x0, #0x68c
+ 0xfffffff0270eb930: add x0, x0, #0x7c7
  0xfffffff0270eb930: adrp x0, 0xfffffff027016000
- 0xfffffff0270eb934: add x0, x0, #0x68c
+ 0xfffffff0270eb964: add x0, x0, #0x7c7
  0xfffffff0270eb974: adrp x0, 0xfffffff027016000
- 0xfffffff0270eb978: add x0, x0, #0x68c
+ 0xfffffff0270eb9a8: add x0, x0, #0x7c7
  0xfffffff0270ec29c: adrp x0, 0xfffffff027016000
- 0xfffffff0270ec2a0: add x0, x0, #0x68c
+ 0xfffffff0270ec2d0: add x0, x0, #0x7c7
  0xfffffff0270ec2d0: adrp x0, 0xfffffff027016000
- 0xfffffff0270ec2d4: add x0, x0, #0x68c
+ 0xfffffff0270ec304: add x0, x0, #0x7c7
  0xfffffff0270ec304: adrp x0, 0xfffffff027016000
- 0xfffffff0270ec308: add x0, x0, #0x68c
+ 0xfffffff0270ec338: add x0, x0, #0x7c7
  0xfffffff0270ec338: adrp x0, 0xfffffff027016000
- 0xfffffff0270ec33c: add x0, x0, #0x68c
+ 0xfffffff0270ec36c: add x0, x0, #0x7c7
  0xfffffff0270ec384: adrp x0, 0xfffffff027016000
- 0xfffffff0270ec388: add x0, x0, #0x68c
+ 0xfffffff0270ec3b8: add x0, x0, #0x7c7
  0xfffffff0270ec430: adrp x0, 0xfffffff027016000
- 0xfffffff0270ec434: add x0, x0, #0x68c
+ 0xfffffff0270ec464: add x0, x0, #0x7c7
```
##### `0xfffffff0270db3d4` → `0xfffffff0270db3c4` (3481 → 3481 instrs — refs: '/', '/defaults', 'pmap-io-ranges')
```diff
  0xfffffff0270dcd78: adrp x0, 0xfffffff027007000
- 0xfffffff0270dcd7c: add x0, x0, #0x921
+ 0xfffffff0270dcd6c: add x0, x0, #0x9c0
  0xfffffff0270dd228: adrp x0, 0xfffffff027007000
- 0xfffffff0270dd22c: add x0, x0, #0x921
+ 0xfffffff0270dd21c: add x0, x0, #0x9c0
  0xfffffff0270de990: adrp x0, 0xfffffff027007000
- 0xfffffff0270de994: add x0, x0, #0x921
+ 0xfffffff0270de984: add x0, x0, #0x9c0
  0xfffffff0270de9ac: adrp x0, 0xfffffff027007000
- 0xfffffff0270de9b0: add x0, x0, #0x921
+ 0xfffffff0270de9a0: add x0, x0, #0x9c0
  0xfffffff0270de9c8: adrp x0, 0xfffffff027007000
- 0xfffffff0270de9cc: add x0, x0, #0x921
+ 0xfffffff0270de9bc: add x0, x0, #0x9c0
  0xfffffff0270dea1c: adrp x0, 0xfffffff027007000
- 0xfffffff0270dea20: add x0, x0, #0x921
+ 0xfffffff0270dea10: add x0, x0, #0x9c0
```
##### `0xfffffff0270e1634` → `0xfffffff0270e166c` (333 → 333 instrs — refs: 'sptm_types.c', 'refcounts_update_page_op', '%s(%s:%d) - pt_fte(%p), fte(%p), fte->type(%s), old_wx_refcn')
```diff
  0xfffffff0270e1800: stp x1, x8, [sp, #0x20]
- 0xfffffff0270e1804: mov w8, #0xcec
+ 0xfffffff0270e183c: mov w8, #0xd01
  0xfffffff0270e1888: stp x1, x8, [sp, #0x20]
- 0xfffffff0270e188c: mov w8, #0xd24
+ 0xfffffff0270e18c4: mov w8, #0xd39
  0xfffffff0270e1a08: stp x1, x8, [sp, #0x20]
- 0xfffffff0270e1a0c: mov w8, #0xcc7
+ 0xfffffff0270e1a44: mov w8, #0xcdc
  0xfffffff0270e1a50: stp x1, x8, [sp, #0x20]
- 0xfffffff0270e1a54: mov w8, #0xd05
+ 0xfffffff0270e1a8c: mov w8, #0xd1a
  0xfffffff0270e1a98: stp x0, x1, [sp, #0x18]
- 0xfffffff0270e1a9c: mov w8, #0xcd5
+ 0xfffffff0270e1ad4: mov w8, #0xcea
  0xfffffff0270e1ad8: stp x0, x1, [sp, #0x18]
- 0xfffffff0270e1adc: mov w8, #0xd13
+ 0xfffffff0270e1b14: mov w8, #0xd28
```
##### `0xfffffff0270c8cc0` → `0xfffffff0270c8cb0` (730 → 730 instrs — refs: 't8110dart_read_dart_reg', '%s: dart %p (%s:%u): Invalid DART instance %u', 'down')
```diff
  0xfffffff0270c9544: str x8, [sp, #0x20]
- 0xfffffff0270c9548: mov w8, #0x1a20
+ 0xfffffff0270c9538: mov w8, #0x1a2a
  0xfffffff0270c9638: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c963c: add x10, x10, #0x14f
+ 0xfffffff0270c962c: add x10, x10, #0x232
  0xfffffff0270c9660: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c9664: add x10, x10, #0x14f
+ 0xfffffff0270c9654: add x10, x10, #0x232
  0xfffffff0270c9688: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c968c: add x10, x10, #0x14f
+ 0xfffffff0270c967c: add x10, x10, #0x232
  0xfffffff0270c97f0: add x8, x8, #0x1a6
- 0xfffffff0270c97f4: mov w11, #0x17f8
+ 0xfffffff0270c97e4: mov w11, #0x1802
```
##### `0xfffffff0270e40f4` → `0xfffffff0270e412c` (258 → 258 instrs — refs: 'sptm_iommus.c', 'iommu_register_mapping', '%s(%s:%d) - paddr(%#llx), fte(%p), fte->type(%s), current_io')
```diff
  0xfffffff0270e42a4: stp x19, x21, [sp, #0x18]
- 0xfffffff0270e42a8: mov w8, #0x30f
+ 0xfffffff0270e42e0: mov w8, #0x317
  0xfffffff0270e4360: add x8, x8, #0x1a7
- 0xfffffff0270e4364: mov w9, #0x325
+ 0xfffffff0270e439c: mov w9, #0x32d
  0xfffffff0270e4404: add x9, x9, #0x1a7
- 0xfffffff0270e4408: mov w10, #0x314
+ 0xfffffff0270e4440: mov w10, #0x31c
  0xfffffff0270e4474: add x8, x8, #0x1a7
- 0xfffffff0270e4478: mov w9, #0x2ea
+ 0xfffffff0270e44b0: mov w9, #0x2f2
  0xfffffff0270e44c8: add x8, x8, #0x1a7
- 0xfffffff0270e44cc: mov w9, #0x321
+ 0xfffffff0270e4504: mov w9, #0x329
```
##### `0xfffffff0270c4d38` → `0xfffffff0270c4d18` (305 → 305 instrs — refs: 'state', 't8110dart.c', 't8110dart_enable_translation')
```diff
  0xfffffff0270c4f3c: add x8, x8, #0x305
- 0xfffffff0270c4f40: mov w9, #0x170f
+ 0xfffffff0270c4f20: mov w9, #0x1719
  0xfffffff0270c5058: add x8, x8, #0x20f
- 0xfffffff0270c505c: mov w9, #0x19e9
+ 0xfffffff0270c503c: mov w9, #0x19f3
  0xfffffff0270c5178: add x8, x8, #0x217
- 0xfffffff0270c517c: mov w11, #0x19f1
+ 0xfffffff0270c515c: mov w11, #0x19fb
  0xfffffff0270c51c4: add x8, x8, #0x1a6
- 0xfffffff0270c51c8: mov w11, #0x19e4
+ 0xfffffff0270c51a8: mov w11, #0x19ee
```
##### `0xfffffff0270c8844` → `0xfffffff0270c8834` (97 → 97 instrs — refs: 't8110dart_set_ps_wr_dis', '/Library/Caches/com.apple.xbs/3454016F-F0CD-411F-B531-A062C4', '%s: dart %s:%s:%d: Failed to set WR_DIS bit')
```diff
  0xfffffff0270c88ec: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c88f0: add x10, x10, #0x14f
+ 0xfffffff0270c88e0: add x10, x10, #0x232
  0xfffffff0270c892c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c8930: add x10, x10, #0x14f
+ 0xfffffff0270c8920: add x10, x10, #0x232
  0xfffffff0270c8958: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c895c: add x10, x10, #0x14f
+ 0xfffffff0270c894c: add x10, x10, #0x232
  0xfffffff0270c89ac: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c89b0: add x10, x10, #0x14f
+ 0xfffffff0270c89a0: add x10, x10, #0x232
```
##### `0xfffffff0270e0f90` → `0xfffffff0270e0fc8` (284 → 284 instrs — refs: 'table_acquire_if_present', '%s: Incorrect level set in page table FTE', '%s: NULL ptep pointer')
```diff
  0xfffffff0270e11f8: stp x9, x8, [sp, #0x20]
- 0xfffffff0270e11fc: mov w8, #0xbc9
+ 0xfffffff0270e1234: mov w8, #0xbde
  0xfffffff0270e123c: stp x21, x8, [sp, #0x18]
- 0xfffffff0270e1240: mov w8, #0xbd9
+ 0xfffffff0270e1278: mov w8, #0xbee
  0xfffffff0270e12c4: stp x8, x9, [sp, #0x20]
- 0xfffffff0270e12c8: mov w8, #0xb91
+ 0xfffffff0270e1300: mov w8, #0xba6
  0xfffffff0270e1394: stp x8, x19, [sp, #0x18]
- 0xfffffff0270e1398: mov w9, #0xbb5
+ 0xfffffff0270e13d0: mov w9, #0xbca
```
##### `0xfffffff0270ab824` → `0xfffffff0270ab840` (165 → 165 instrs — refs: 'uat_instance->mode', 'info_type', 'uat_validation.c')
```diff
  0xfffffff0270ab864: ldrsw x16, [x17, x16, lsl #2]
- 0xfffffff0270ab868: adr x17, 0xfffffff0270ab868
+ 0xfffffff0270ab884: adr x17, 0xfffffff0270ab884
  0xfffffff0270ab950: add x8, x8, #0xbb6
- 0xfffffff0270ab954: mov w9, #0xee0
+ 0xfffffff0270ab970: mov w9, #0xeeb
  0xfffffff0270aba60: add x8, x8, #0xbb6
- 0xfffffff0270aba64: mov w9, #0xee7
+ 0xfffffff0270aba80: mov w9, #0xef2
```
##### `0xfffffff0270b7a14` → `0xfffffff0270b7b64` (67 → 67 instrs — refs: 'chosen/hibernation', '/Library/Caches/com.apple.xbs/3454016F-F0CD-411F-B531-A062C4', 'chosen/hibernation node not found in DT for key')
```diff
  0xfffffff0270b7a5c: adrp x0, 0xfffffff027007000
- 0xfffffff0270b7a60: add x0, x0, #0x921
+ 0xfffffff0270b7bb0: add x0, x0, #0x9c0
  0xfffffff0270b7abc: adrp x0, 0xfffffff027007000
- 0xfffffff0270b7ac0: add x0, x0, #0x921
+ 0xfffffff0270b7c10: add x0, x0, #0x9c0
  0xfffffff0270b7ae4: adrp x0, 0xfffffff027007000
- 0xfffffff0270b7ae8: add x0, x0, #0x921
+ 0xfffffff0270b7c38: add x0, x0, #0x9c0
```
##### `0xfffffff0270bd770` → `0xfffffff0270bd74c` (72 → 72 instrs — refs: 'nvme_instance->allowed_functions', 'call', 'nvme.c')
```diff
  0xfffffff0270bd784: ldr x8, [x8, #0x650]
- 0xfffffff0270bd788: ldr w9, [x8, #0x14]
+ 0xfffffff0270bd764: ldr w9, [x8, #0x1c]
  0xfffffff0270bd798: b.ne 0xfffffff0270bd80c
- 0xfffffff0270bd79c: ldrb w8, [x8, #0x18]
+ 0xfffffff0270bd778: ldrb w8, [x8, #0x20]
  0xfffffff0270bd7d8: add x8, x8, #0xf56
- 0xfffffff0270bd7dc: mov w9, #0x272
+ 0xfffffff0270bd7b8: mov w9, #0x273
```
##### `0xfffffff0270c38d8` → `0xfffffff0270c38b8` (196 → 196 instrs — refs: 't8110dart_write_dart_reg', '%s: dart %p (%s:%u): Invalid DART instance %u', 'pio_write_verify_llc_err_inf_nrec')
```diff
  0xfffffff0270c3ae8: add x9, x9, #0x20f
- 0xfffffff0270c3aec: mov w10, #0x1890
+ 0xfffffff0270c3acc: mov w10, #0x189a
  0xfffffff0270c3b34: add x9, x9, #0x20f
- 0xfffffff0270c3b38: mov w10, #0x1895
+ 0xfffffff0270c3b18: mov w10, #0x189f
  0xfffffff0270c3bb0: add x9, x9, #0x1a6
- 0xfffffff0270c3bb4: mov w11, #0x188d
+ 0xfffffff0270c3b94: mov w11, #0x1897
```
##### `0xfffffff0270c52ec` → `0xfffffff0270c52cc` (279 → 279 instrs — refs: 't8110dart_read_dart_reg', 't8110dart_write_dart_reg', '%s: dart %p (%s:%u): Invalid DART instance %u')
```diff
  0xfffffff0270c559c: add x9, x9, #0x20f
- 0xfffffff0270c55a0: mov w10, #0x19c8
+ 0xfffffff0270c5580: mov w10, #0x19d2
  0xfffffff0270c5698: add x8, x8, #0x217
- 0xfffffff0270c569c: mov w11, #0x19d0
+ 0xfffffff0270c567c: mov w11, #0x19da
  0xfffffff0270c5710: add x8, x8, #0x1a6
- 0xfffffff0270c5714: mov w11, #0x19c3
+ 0xfffffff0270c56f4: mov w11, #0x19cd
```
##### `0xfffffff0270c89c8` → `0xfffffff0270c89b8` (64 → 64 instrs — refs: 'state', 't8110dart_write_gapf_reg', '%s: dart %p (%s:%u): Invalid GAPF instance %u')
```diff
  0xfffffff0270c8a30: str x8, [sp, #0x20]
- 0xfffffff0270c8a34: mov w8, #0x1a55
+ 0xfffffff0270c8a24: mov w8, #0x1a5f
  0xfffffff0270c8a6c: str x8, [sp, #0x20]
- 0xfffffff0270c8a70: mov w8, #0x1a57
+ 0xfffffff0270c8a60: mov w8, #0x1a61
  0xfffffff0270c8a7c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c8a80: add x10, x10, #0x14f
+ 0xfffffff0270c8a70: add x10, x10, #0x232
```
##### `0xfffffff0270d1ed4` → `0xfffffff0270d1ec4` (720 → 720 instrs — refs: 'apf-bypass', '%s-%d', 'vm-base')
```diff
  0xfffffff0270d2700: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d2704: add x10, x10, #0x14f
+ 0xfffffff0270d26f4: add x10, x10, #0x232
  0xfffffff0270d2890: add x8, x8, #0x5fe
- 0xfffffff0270d2894: mov w9, #0x1ac9
+ 0xfffffff0270d2884: mov w9, #0x1ad3
  0xfffffff0270d2930: add x8, x8, #0x5fe
- 0xfffffff0270d2934: mov w9, #0x1ad5
+ 0xfffffff0270d2924: mov w9, #0x1adf
```
##### `0xfffffff0270e05e4` → `0xfffffff0270e061c` (265 → 265 instrs — refs: 'sptm_types.c', 'shared_region_alloc', '%s(%s:%d)')
```diff
  0xfffffff0270e07c0: retab
- 0xfffffff0270e07c4: mov w8, #0xdcb
+ 0xfffffff0270e07fc: mov w8, #0xde0
  0xfffffff0270e08e0: add x9, x9, #0x2c8
- 0xfffffff0270e08e4: mov w10, #0xf7c
+ 0xfffffff0270e091c: mov w10, #0xf91
  0xfffffff0270e097c: stp x8, x9, [sp, #0x20]
- 0xfffffff0270e0980: mov w8, #0xedc
+ 0xfffffff0270e09b8: mov w8, #0xef1
```
##### `0xfffffff0270e3830` → `0xfffffff0270e3868` (149 → 149 instrs — refs: 'paddr', 'fte->iommu_page.iommu_id', 'iommu_id')
```diff
  0xfffffff0270e38d0: add x9, x9, #0x135
- 0xfffffff0270e38d4: mov w10, #0x281
+ 0xfffffff0270e390c: mov w10, #0x289
  0xfffffff0270e3990: stp x8, x9, [sp, #0x18]
- 0xfffffff0270e3994: mov w9, #0x278
+ 0xfffffff0270e39cc: mov w9, #0x280
  0xfffffff0270e3a30: add x9, x9, #0x127
- 0xfffffff0270e3a34: mov w10, #0x28b
+ 0xfffffff0270e3a6c: mov w10, #0x293
```
##### `0xfffffff0270e4b9c` → `0xfffffff0270e4bcc` (134 → 134 instrs — refs: 'XNU_CPUTRACE_VA_BUFFER', 'iommu_set_page_pinned_state', '%s: Only CPUTrace is allowed to call %s() with type %u - %s/')
```diff
  0xfffffff0270e4cb0: stp x0, x9, [sp, #0x18]
- 0xfffffff0270e4cb4: mov w8, #0xead
+ 0xfffffff0270e4ce4: mov w8, #0xec2
  0xfffffff0270e4d38: stp x0, x9, [sp, #0x18]
- 0xfffffff0270e4d3c: mov w8, #0xe92
+ 0xfffffff0270e4d6c: mov w8, #0xea7
  0xfffffff0270e4d78: stp x0, x9, [sp, #0x18]
- 0xfffffff0270e4d7c: mov w8, #0xe9e
+ 0xfffffff0270e4dac: mov w8, #0xeb3
```
##### `0xfffffff0270e7010` → `0xfffffff0270e7040` (23 → 23 instrs)
```diff
  0xfffffff0270e7028: mov x1, #0x0
- 0xfffffff0270e702c: adr x30, 0xfffffff0270e7034
+ 0xfffffff0270e705c: adr x30, 0xfffffff0270e7064
  0xfffffff0270e7040: mov x1, #0x0
- 0xfffffff0270e7044: adr x30, 0xfffffff0270e704c
+ 0xfffffff0270e7074: adr x30, 0xfffffff0270e707c
  0xfffffff0270e705c: mov x1, #0x0
- 0xfffffff0270e7060: adr x30, 0xfffffff0270e7068
+ 0xfffffff0270e7090: adr x30, 0xfffffff0270e7098
```
</details>

#### Added Functions (1)

| New VA | Instrs | Referenced Strings |
| :--- | ---: | :--- |
| `0xfffffff0270bd438` | `197` | `pio_write_verify_llc_err_inf_nrec`, `%s: Nonrecoverable PIO error detected: vaddr: %p, value: 0x%016l…`, `nvme_instance->allowed_functions`, `call`, +14 more |
