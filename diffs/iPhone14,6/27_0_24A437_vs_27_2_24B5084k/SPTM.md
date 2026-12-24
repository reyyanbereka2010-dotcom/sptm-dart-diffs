# SPTM High-Level Diff: 27.0 (24A437) → 27.2 beta (24B5084k)

| Property | Old | New |
| :--- | :--- | :--- |
| **Binary Name** | `sptm.t8110.release` | `sptm.t8110.release` |
| **UUID** | `EB8F0265-6796-399D-8BA4-88F1DC626AC5` | `687FC052-156C-313A-9792-41E238A8A3C7` |
| **File Size** | `1,196,064` B | `1,196,064` B |
| **Semantic Strings** | `2449` | `2458` (+11 / -2) |

## Segment & Section Deltas

| Section | Old Size | New Size | Delta |
| :--- | ---: | ---: | ---: |
| `__TEXT.__cstring` | `0x14da2` (85410) | `0x14ede` (85726) | `+316` |
| `__TEXT.__const` | `0xa74` (2676) | `0xa74` (2676) | `0` |
| `__TEXT.__binname` | `0x40` (64) | `0x40` (64) | `0` |
| `__TEXT.__chain_starts` | `0x14` (20) | `0x14` (20) | `0` |
| `__DATA_CONST.__const` | `0x7af0` (31472) | `0x7af8` (31480) | `+8` |
| `__LATE_CONST.__late_const` | `0x70840` (460864) | `0x70840` (460864) | `0` |
| `__TEXT_EXEC.__text` | `0x5b7b0` (374704) | `0x5b7c8` (374728) | `+24` |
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

- **Functions**: `631` → `632` (`identical=527`, `changed=104`, `added=1`, `removed=0`)

#### Changed Functions

| Old VA | New VA | Instrs (Old → New) | Changed Ops | Referenced Strings |
| :--- | :--- | :---: | ---: | :--- |
| `0xfffffff0270bc1dc` | `0xfffffff0270bc15c` | `245 → 118` | `103` | `nvme_instance->allowed_functions`, `call`, `nvme.c`, `validate_nvme_call_allowed`, +22 more |
| `0xfffffff0270bbb1c` | `0xfffffff0270bbc7c` | `160 → 91` | `33` | `nvme_instance->allowed_functions`, `call`, `nvme.c`, `validate_nvme_call_allowed`, +16 more |
| `0xfffffff0270bc008` | `0xfffffff0270bc008` | `117 → 85` | `29` | `nvme_instance->allowed_functions`, `call`, `nvme.c`, `validate_nvme_call_allowed`, +14 more |
| `0xfffffff0270dc7b0` | `0xfffffff0270dc794` | `139 → 154` | `29` | `cpu_page_tsd`, `%s: Type (%s) class of FTE (%p) does not match the type class of…`, `xnu_generic_retype_out`, `%s: %s: iommu_read_refcnt (0x%hhx) > read_refcnt(0x%x) for FTE %…`, +7 more |
| `0xfffffff0270bb768` | `0xfffffff0270bb894` | `237 → 250` | `28` | `addr`, `nvme_validation.h`, `validate_nvme_page`, `%s(%s:%d) - %s(%#llx)\n`, +23 more |
| `0xfffffff0270b8980` | `0xfffffff0270b8aac` | `249 → 249` | `27` | `cpu_page_tsd`, `%s: Type (%s) class of FTE (%p) does not match the type class of…`, `rc32_dec`, `%s: refcnt underflow: rc %p old_value %lld value %lld`, +6 more |
| `0xfffffff0270bbd9c` | `0xfffffff0270bbde8` | `155 → 136` | `25` | `paddr`, `sptm_internal.h`, `enforce_paddr_managed`, `%s(%s:%d) - %s(%#llx)\n`, +17 more |
| `0xfffffff0270dbe20` | `0xfffffff0270dbdf8` | `91 → 94` | `22` | `INVALID_FRAME_TYPE`, `cpu_page_tsd`, `%s: Type (%s) class of FTE (%p) does not match the type class of…`, `sptm_types.c`, +3 more |
| `0xfffffff0270b2224` | `0xfffffff0270b2224` | `1440 → 1515` | `18` | `random-seed`, `cl4-entropy`, `/chosen`, `kernel-ctrr-to-be-enabled`, +85 more |
| `0xfffffff0270c4794` | `0xfffffff0270c4760` | `1408 → 1411` | `18` | `state->power_state`, `dart_id`, `t8110dart.c`, `sptm_t8110dart_powerup`, +62 more |
| `0xfffffff0270a4be4` | `0xfffffff0270a4be4` | `422 → 423` | `17` | `(null)` |
| `0xfffffff0270bc6d0` | `0xfffffff0270bc698` | `409 → 409` | `15` | `nvme_instance->allowed_functions`, `call`, `nvme.c`, `validate_nvme_call_allowed`, +17 more |
| `0xfffffff0270bb354` | `0xfffffff0270bb480` | `261 → 261` | `14` | `nvme_instance->allowed_functions`, `call`, `nvme.c`, `validate_nvme_call_allowed`, +20 more |
| `0xfffffff0270bcd34` | `0xfffffff0270bccfc` | `472 → 472` | `14` | `addr`, `nvme_validation.h`, `validate_nvme_page`, `%s(%s:%d) - %s(%#llx)\n`, +29 more |
| `0xfffffff0270bd58c` | `0xfffffff0270bd554` | `629 → 630` | `14` | `NVMe`, `/defaults`, `nvme-iboot-sptm-security`, `/arm-io`, +29 more |
| `0xfffffff0270e06a4` | `0xfffffff0270e06c4` | `221 → 219` | `14` | `sptm_iommus.c`, `iommu_update_page_refcount`, `%s(%s:%d) - fte(%p), fte->type(%s), current_iommu(%u)\n`, `current_iommu`, +6 more |
| `0xfffffff0270e3540` | `0xfffffff0270e3558` | `2132 → 2132` | `14` | `/Library/Caches/com.apple.xbs/3454016F-F0CD-411F-B531-A062C46CCE…`, `Could not find device tree in handoff region`, `!(io_range->flags & HIB_PHYS_RANGE_FLAG_PROHIBITED)`, `chosen/memory-map`, +54 more |
| `0xfffffff0270bd494` | `0xfffffff0270bd45c` | `62 → 62` | `11` | `nvme_instance->allowed_functions`, `call`, `nvme.c`, `validate_nvme_call_allowed`, +1 more |
| `0xfffffff0270cba78` | `0xfffffff0270cba50` | `3364 → 3364` | `11` | `dart-id`, `name`, `dart-sep`, `txm-secure-channel-base`, +166 more |
| `0xfffffff0270e67b4` | `0xfffffff0270e67cc` | `1877 → 1877` | `10` | `key-sptm-ctrr`, `key-xnu-ctrr`, `key-exclave-original`, `key-exclave`, +36 more |
| `0xfffffff0270cabc4` | `0xfffffff0270cab9c` | `941 → 941` | `9` | `/chosen`, `debug-enabled`, `dart-clock-protection`, `dart-ps-wr-dis-entries`, +19 more |
| `0xfffffff0270d841c` | `0xfffffff0270d83f4` | `3344 → 3344` | `6` | `/`, `/defaults`, `pmap-io-ranges`, `dynamic iboot`, +93 more |
| `0xfffffff0270de064` | `0xfffffff0270de084` | `333 → 333` | `6` | `sptm_types.c`, `refcounts_update_page_op`, `%s(%s:%d) - pt_fte(%p), fte(%p), fte->type(%s), old_wx_refcnt(%d…`, `%s(%s:%d) - pt_fte(%p), fte(%p), fte->type(%s), old_ro_refcnt(%d…`, +12 more |
| `0xfffffff0270c6080` | `0xfffffff0270c6058` | `681 → 681` | `5` | `t8110dart_read_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `down`, `sptm_t8110dart_disable_clock_protection`, +34 more |
| `0xfffffff0270e029c` | `0xfffffff0270e02bc` | `258 → 258` | `5` | `current_iommu`, `%s: Unexpected Dispatch ID %llu`, `sptm_iommus.c`, `iommu_register_mapping`, +12 more |
| `0xfffffff0270c27e4` | `0xfffffff0270c27b0` | `281 → 281` | `4` | `t8110dart_verify_sid_shadow_config`, `%s: dart %p (%s:%u): DART instance %u: TTBR[%u] 0x%08x does not …`, `state`, `t8110dart.c`, +18 more |
| `0xfffffff0270c5d94` | `0xfffffff0270c5d6c` | `80 → 80` | `4` | `t8110dart_set_ps_wr_dis`, `/Library/Caches/com.apple.xbs/3454016F-F0CD-411F-B531-A062C46CCE…`, `%s: dart %s:%s:%d: Failed to set WR_DIS bit`, `dart_ps_wr_dis_map`, +4 more |
| `0xfffffff0270dd9c0` | `0xfffffff0270dd9e0` | `284 → 284` | `4` | `table_acquire_if_present`, `%s: Incorrect level set in page table FTE`, `%s: NULL ptep pointer`, `cpu_root_table_tsd`, +14 more |
| `0xfffffff0270b75c8` | `0xfffffff0270b76f4` | `67 → 67` | `3` | `chosen/hibernation`, `/Library/Caches/com.apple.xbs/3454016F-F0CD-411F-B531-A062C46CCE…`, `chosen/hibernation node not found in DT for key`, `key has unexpected size`, +2 more |
| `0xfffffff0270bc5b0` | `0xfffffff0270bc578` | `72 → 72` | `3` | `nvme_instance->allowed_functions`, `call`, `nvme.c`, `validate_nvme_call_allowed`, +7 more |
| `0xfffffff0270c173c` | `0xfffffff0270c1708` | `157 → 157` | `3` | `t8110dart_write_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `dart_id`, `t8110dart_validation.h`, +11 more |
| `0xfffffff0270c2d38` | `0xfffffff0270c2d04` | `252 → 252` | `3` | `t8110dart_write_dart_reg`, `t8110dart_read_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `dart_id`, +15 more |
| `0xfffffff0270cf0d8` | `0xfffffff0270cf0b0` | `720 → 720` | `3` | `apf-bypass`, `%s-%d`, `vm-base`, `vm-size`, +33 more |
| `0xfffffff0270dd020` | `0xfffffff0270dd040` | `262 → 262` | `3` | `sptm_types.c`, `shared_region_alloc`, `%s(%s:%d)`, `supported_geometries[stage]`, +19 more |
| `0xfffffff0270dfa18` | `0xfffffff0270dfa38` | `145 → 145` | `3` | `paddr`, `fte->iommu_page.iommu_id`, `iommu_id`, `sptm_iommus.c`, +10 more |
| `0xfffffff0270e0d20` | `0xfffffff0270e0d38` | `132 → 132` | `3` | `XNU_CPUTRACE_VA_BUFFER`, `iommu_set_page_pinned_state`, `%s: Only CPUTrace is allowed to call %s() with type %u - %s/%s`, `sptm_types.c`, +8 more |
| `0xfffffff0270e307c` | `0xfffffff0270e3094` | `23 → 23` | `3` | — |
| `0xfffffff0270ab9e0` | `0xfffffff0270ab9e0` | `165 → 165` | `2` | `uat_instance->mode`, `info_type`, `uat_validation.c`, `validate_uat_get_info_type`, +4 more |
| `0xfffffff0270b8284` | `0xfffffff0270b83b0` | `378 → 378` | `2` | `/Library/Caches/com.apple.xbs/3454016F-F0CD-411F-B531-A062C46CCE…`, `key is all-zero`, `key not found in DT`, `/Library/Caches/com.apple.xbs/2DC20043-D59F-4C6A-88F0-0DCCBADDC5…` |
| `0xfffffff0270c169c` | `0xfffffff0270c1668` | `40 → 40` | `2` | `state`, `t8110dart_write_dart_reg`, `/Library/Caches/com.apple.xbs/3454016F-F0CD-411F-B531-A062C46CCE…`, `%s: dart %s:%s:%d: %s == NULL`, +2 more |
| `0xfffffff0270c19b0` | `0xfffffff0270c197c` | `134 → 134` | `2` | `dart_id`, `t8110dart_validation.h`, `validate_t8110dart_dart_id`, `%s(%s:%d) - %s(%#llx)\n`, +6 more |
| `0xfffffff0270c2c80` | `0xfffffff0270c2c4c` | `17 → 17` | `2` | `state`, `t8110dart_sid_is_valid`, `/Library/Caches/com.apple.xbs/3454016F-F0CD-411F-B531-A062C46CCE…`, `%s: dart %s:%s:%d: %s == NULL`, +1 more |
| `0xfffffff0270c2cf4` | `0xfffffff0270c2cc0` | `17 → 17` | `2` | `state`, `t8110dart_sid_is_valid_apf_remap`, `/Library/Caches/com.apple.xbs/3454016F-F0CD-411F-B531-A062C46CCE…`, `%s: dart %s:%s:%d: %s == NULL`, +1 more |
| `0xfffffff0270c3128` | `0xfffffff0270c30f4` | `1225 → 1225` | `2` | `t8110dart_init_instance`, `%s: dart %p (%s:%u): DART instance %u uses dual-vc-llt-workaroun…`, `%s: dart %p (%s:%u): DART instance %u: APF slice %u uses invalid…`, `%s: dart %p (%s:%u): DART instance %u: Invalid APF slice %u rang…`, +54 more |
| `0xfffffff0270c4680` | `0xfffffff0270c464c` | `69 → 69` | `2` | `state`, `t8110dart_read_dapf_reg`, `/Library/Caches/com.apple.xbs/3454016F-F0CD-411F-B531-A062C46CCE…`, `%s: dart %s:%s:%d: %s == NULL`, +5 more |
| `0xfffffff0270c5ed4` | `0xfffffff0270c5eac` | `53 → 53` | `2` | `state`, `t8110dart_write_dapf_reg`, `/Library/Caches/com.apple.xbs/3454016F-F0CD-411F-B531-A062C46CCE…`, `%s: dart %s:%s:%d: %s == NULL`, +3 more |
| `0xfffffff0270c5fa8` | `0xfffffff0270c5f80` | `54 → 54` | `2` | `state`, `t8110dart_read_dart_reg`, `/Library/Caches/com.apple.xbs/3454016F-F0CD-411F-B531-A062C46CCE…`, `%s: dart %s:%s:%d: %s == NULL`, +4 more |
| `0xfffffff0270c7c40` | `0xfffffff0270c7c18` | `1063 → 1063` | `2` | `addr`, `t8110dart.c`, `t8110dart_addr_to_te_phy`, `%s(%s:%d) - %s(%#llx)\n`, +44 more |
| `0xfffffff0270c95bc` | `0xfffffff0270c9594` | `242 → 242` | `2` | `t8110dart_verify_sid_config`, `%s: dart %p (%s:%u): DART instance %u: SID_CONFIG[%u] 0x%08x doe…`, `t8110dart_write_dart_reg`, `t8110dart_read_dart_reg`, +17 more |
| `0xfffffff0270c9984` | `0xfffffff0270c995c` | `688 → 688` | `2` | `target_level`, `level`, `tte->raw`, `t8110dart.c`, +24 more |
| `0xfffffff0270cef08` | `0xfffffff0270ceee0` | `41 → 41` | `2` | `state`, `dart_assert_prop_size`, `/Library/Caches/com.apple.xbs/3454016F-F0CD-411F-B531-A062C46CCE…`, `%s: dart %s:%s:%d: %s == NULL`, +3 more |
| `0xfffffff0270dca40` | `0xfffffff0270dca60` | `203 → 203` | `2` | `cpu_root_table_tsd`, `%s: Type (%s) class of FTE (%p) does not match the type class of…`, `sptm_types.c`, `cpu_root_table_retype_out`, +9 more |
| `0xfffffff0270dd7ec` | `0xfffffff0270dd80c` | `89 → 89` | `2` | `sptm_types.c`, `frame_acquire`, `%s(%s:%d) - fte(%p), paddr(%#llx), fte->type(%s), fte->in_flight…`, `INVALID_FRAME_TYPE` |
| `0xfffffff0270e0a18` | `0xfffffff0270e0a30` | `194 → 194` | `2` | `current_iommu`, `iommu_unregister_mapping`, `%s: IOMMU %s (%d): attempted to unregister illegal mapping`, `sptm_iommus.c`, +10 more |
| `0xfffffff0270ef77c` | `0xfffffff0270ef794` | `500 → 500` | `2` | `start_vaddr`, `user_tt_fte->type`, `leaf_pt_fte->type`, `sanitize_integer(shared_root_pt_U.UNSAFE_VALUE)`, +33 more |
| `0xfffffff0270f00f4` | `0xfffffff0270f010c` | `467 → 467` | `2` | `user_tte`, `user_ttep`, `user_tt_fte`, `sptm.c`, +24 more |
| `0xfffffff0270a5330` | `0xfffffff0270a5334` | `131 → 131` | `1` | `0123456789abcdef`, `0123456789ABCDEF`, `fmt->flags & FLAG_HAS_PRECISION`, `src/libc/stdio/format.c`, +1 more |
| `0xfffffff0270b3f78` | `0xfffffff0270b40a4` | `122 → 122` | `1` | `SPTM-820.40.18\|2026-09-04:20:09:28.017559\|`, `SPTM-820.0.22\|2026-08-08:13:24:32.076410\|` |
| `0xfffffff0270b4344` | `0xfffffff0270b4470` | `434 → 434` | `1` | `TXM-ro`, `BootKC-ro`, `BootKC-le`, `AuxKC-rw`, +7 more |
| `0xfffffff0270c0bfc` | `0xfffffff0270c0bc8` | `183 → 183` | `1` | `t8110dart_read_dart_reg`, `t8110dart_write_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `sptm_last_phys`, +15 more |
| … | … | … | … | _44 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 104)</i></summary>

##### `0xfffffff0270bc1dc` → `0xfffffff0270bc15c` (245 → 118 instrs — refs: 'nvme_instance->allowed_functions', 'call', 'nvme.c')
```diff
  0xfffffff0270bc1dc: pacibsp
- 0xfffffff0270bc1e0: sub sp, sp, #0x90
- 0xfffffff0270bc1e4: stp x24, x23, [sp, #0x50]
- 0xfffffff0270bc1e8: stp x22, x21, [sp, #0x60]
- 0xfffffff0270bc1ec: stp x20, x19, [sp, #0x70]
- 0xfffffff0270bc1f0: stp x29, x30, [sp, #0x80]
- 0xfffffff0270bc1f4: add x29, sp, #0x80
- 0xfffffff0270bc1f8: adrp x21, 0xfffffff027090000
- 0xfffffff0270bc1fc: ldr x9, [x21, #0x5f8]
- 0xfffffff0270bc200: ldr w8, [x9, #0x14]
- 0xfffffff0270bc204: tbz w8, #0x4, 0xfffffff0270bc3a4
- 0xfffffff0270bc208: mov w8, #0x0
- 0xfffffff0270bc20c: add x9, x9, #0xdbc
- 0xfffffff0270bc210: mov w10, #0x1
- 0xfffffff0270bc214: casab w8, w10, [x9]
- 0xfffffff0270bc218: cmp w8, #0x0
- 0xfffffff0270bc21c: b.ne 0xfffffff0270bc4b0
- 0xfffffff0270bc220: cmp w1, #0xfff
- 0xfffffff0270bc224: b.hs 0xfffffff0270bc514
- 0xfffffff0270bc228: cmp w3, #0xfff
- 0xfffffff0270bc22c: b.hs 0xfffffff0270bc51c
- 0xfffffff0270bc230: orr w10, w1, w3, lsl #16
- 0xfffffff0270bc234: ldr x8, [x21, #0x5f8]
- 0xfffffff0270bc238: ldr w9, [x8, #0xd88]
- 0xfffffff0270bc23c: cmn w9, #0x1
- 0xfffffff0270bc240: ccmp w10, w9, #0x4, ne
- 0xfffffff0270bc244: b.ne 0xfffffff0270bc3f4
- 0xfffffff0270bc248: str w10, [x8, #0xd88]
- 0xfffffff0270bc24c: ldr x9, [x8, #0xd80]
- 0xfffffff0270bc250: str w10, [x9, #0x24]
- 0xfffffff0270bc254: ldr x10, [x8, #0xd90]
- 0xfffffff0270bc258: cmn x10, #0x1
- 0xfffffff0270bc25c: ccmp x0, x10, #0x4, ne
- 0xfffffff0270bc260: b.ne 0xfffffff0270bc560
- 0xfffffff0270bc264: mov x19, x2
- 0xfffffff0270bc268: ldr x11, [x8, #0xd68]
- 0xfffffff0270bc26c: adrp x23, 0xfffffff027092000
- 0xfffffff0270bc270: adrp x22, 0xfffffff027092000
- 0xfffffff0270bc274: cmp x0, x11
- 0xfffffff0270bc278: b.lo 0xfffffff0270bc28c
- 0xfffffff0270bc27c: ldr x12, [x8, #0xd70]
- 0xfffffff0270bc280: add x11, x12, x11
- 0xfffffff0270bc284: cmp x0, x11
- 0xfffffff0270bc288: b.lo 0xfffffff0270bc2a4
- 0xfffffff0270bc28c: ldr x11, [x23, #0x1c8]
- 0xfffffff0270bc290: cmp x0, x11
- 0xfffffff0270bc294: b.lo 0xfffffff0270bc470
- 0xfffffff0270bc298: ldr x11, [x22, #0x1d0]
- 0xfffffff0270bc29c: cmp x0, x11
- 0xfffffff0270bc2a0: b.hs 0xfffffff0270bc470
- 0xfffffff0270bc2a4: tst x0, #0xfff
- 0xfffffff0270bc2a8: b.ne 0xfffffff0270bc40c
- 0xfffffff0270bc2ac: cmn x10, #0x1
- 0xfffffff0270bc2b0: b.ne 0xfffffff0270bc2d0
- 0xfffffff0270bc2b4: str x0, [x8, #0xd90]
- 0xfffffff0270bc2b8: mov x20, x0
- 0xfffffff0270bc2bc: mov w1, #0x2
- 0xfffffff0270bc2c0: bl 0xfffffff0270e029c
- 0xfffffff0270bc2c4: mov x0, x20
- 0xfffffff0270bc2c8: ldr x8, [x21, #0x5f8]
- 0xfffffff0270bc2cc: ldr x9, [x8, #0xd80]
- 0xfffffff0270bc2d0: str w0, [x9, #0x28]
- 0xfffffff0270bc2d4: lsr x10, x0, #32
- 0xfffffff0270bc2d8: str w10, [x9, #0x2c]
- 0xfffffff0270bc2dc: ldr x10, [x8, #0xd98]
- 0xfffffff0270bc2e0: cmn x10, #0x1
- 0xfffffff0270bc2e4: b.eq 0xfffffff0270bc2f0
- 0xfffffff0270bc2e8: cmp x19, x10
- 0xfffffff0270bc2ec: b.ne 0xfffffff0270bc570
- 0xfffffff0270bc2f0: ldr x11, [x8, #0xd68]
- 0xfffffff0270bc2f4: cmp x19, x11
- 0xfffffff0270bc2f8: b.lo 0xfffffff0270bc30c
- 0xfffffff0270bc2fc: ldr x12, [x8, #0xd70]
- 0xfffffff0270bc300: add x11, x12, x11
- 0xfffffff0270bc304: cmp x19, x11
- 0xfffffff0270bc308: b.lo 0xfffffff0270bc324
- 0xfffffff0270bc30c: ldr x11, [x23, #0x1c8]
- 0xfffffff0270bc310: cmp x19, x11
- 0xfffffff0270bc314: b.lo 0xfffffff0270bc478
- 0xfffffff0270bc318: ldr x11, [x22, #0x1d0]
- 0xfffffff0270bc31c: cmp x19, x11
- 0xfffffff0270bc320: b.hs 0xfffffff0270bc478
- 0xfffffff0270bc324: tst x19, #0xfff
- 0xfffffff0270bc328: b.ne 0xfffffff0270bc414
- 0xfffffff0270bc32c: cmn x10, #0x1
- 0xfffffff0270bc330: b.ne 0xfffffff0270bc34c
- 0xfffffff0270bc334: str x19, [x8, #0xd98]
- 0xfffffff0270bc338: mov x0, x19
- 0xfffffff0270bc33c: mov w1, #0x2
- 0xfffffff0270bc340: bl 0xfffffff0270e029c
- 0xfffffff0270bc344: ldr x8, [x21, #0x5f8]
- 0xfffffff0270bc348: ldr x9, [x8, #0xd80]
- 0xfffffff0270bc34c: str w19, [x9, #0x30]
- 0xfffffff0270bc350: lsr x10, x19, #32
- 0xfffffff0270bc354: str w10, [x9, #0x34]
- 0xfffffff0270bc358: ldrb w9, [x8, #0x18]
- 0xfffffff0270bc35c: tst w9, #0x1
- 0xfffffff0270bc360: mov w9, #0x26
- 0xfffffff0270bc364: mov w10, #0x226
- 0xfffffff0270bc368: csel w9, w10, w9, ne
- 0xfffffff0270bc36c: ldr w10, [x8, #0x14]
- 0xfffffff0270bc370: orr w9, w9, w10
- 0xfffffff0270bc374: str w9, [x8, #0x14]
- 0xfffffff0270bc378: add x8, x8, #0xdbc
+ 0xfffffff0270bc160: sub sp, sp, #0x60
+ 0xfffffff0270bc164: stp x29, x30, [sp, #0x50]
+ 0xfffffff0270bc168: add x29, sp, #0x50
+ 0xfffffff0270bc16c: adrp x8, 0xfffffff027090000
+ 0xfffffff0270bc170: ldr x10, [x8, #0x5f8]
+ 0xfffffff0270bc174: ldr w9, [x10, #0x1c]
+ 0xfffffff0270bc178: tbz w9, #0x5, 0xfffffff0270bc204
+ 0xfffffff0270bc17c: mov w9, #0x0
+ 0xfffffff0270bc180: add x10, x10, #0xdc5
+ 0xfffffff0270bc184: mov w11, #0x1
+ 0xfffffff0270bc188: casab w9, w11, [x10]
+ 0xfffffff0270bc18c: ldr x8, [x8, #0x5f8]
+ 0xfffffff0270bc190: cmp w9, #0x0
+ 0xfffffff0270bc194: b.ne 0xfffffff0270bc28c
+ 0xfffffff0270bc198: ldr w9, [x8, #0x10]
+ 0xfffffff0270bc19c: cmp w0, w9
+ 0xfffffff0270bc1a0: b.hi 0xfffffff0270bc2ec
+ 0xfffffff0270bc1a4: cmp w1, w9
+ 0xfffffff0270bc1a8: b.hi 0xfffffff0270bc2f4
+ 0xfffffff0270bc1ac: orr w9, w0, w1, lsl #16
+ 0xfffffff0270bc1b0: ldr w10, [x8, #0xda8]
+ 0xfffffff0270bc1b4: cmn w10, #0x1
+ 0xfffffff0270bc1b8: ccmp w9, w10, #0x4, ne
+ 0xfffffff0270bc1bc: b.ne 0xfffffff0270bc254
+ 0xfffffff0270bc1c0: str w9, [x8, #0xda8]
+ 0xfffffff0270bc1c4: stp w0, w1, [x8, #0x14]
+ 0xfffffff0270bc1c8: ldr x10, [x8, #0xd88]
+ 0xfffffff0270bc1cc: str w9, [x10, #0x1210]
+ 0xfffffff0270bc1d0: ldrb w9, [x8, #0xd81]
+ 0xfffffff0270bc1d4: tbz w9, #0x0, 0xfffffff0270bc1e4
+ 0xfffffff0270bc1d8: ldr w9, [x8, #0x1c]
+ 0xfffffff0270bc1dc: orr w9, w9, #0x80
+ 0xfffffff0270bc1e0: str w9, [x8, #0x1c]
+ 0xfffffff0270bc1e4: add x8, x8, #0xdc5
  ... (103 changed ops total, truncated)
```
##### `0xfffffff0270bbb1c` → `0xfffffff0270bbc7c` (160 → 91 instrs — refs: 'nvme_instance->allowed_functions', 'call', 'nvme.c')
```diff
  0xfffffff0270bbb2c: add x29, sp, #0x60
- 0xfffffff0270bbb30: adrp x20, 0xfffffff027090000
- 0xfffffff0270bbb34: ldr x9, [x20, #0x5f8]
- 0xfffffff0270bbb38: ldr w8, [x9, #0x14]
- 0xfffffff0270bbb3c: tbz w8, #0x7, 0xfffffff0270bbc18
+ 0xfffffff0270bbc90: adrp x19, 0xfffffff027090000
+ 0xfffffff0270bbc94: ldr x9, [x19, #0x5f8]
+ 0xfffffff0270bbc98: ldr w8, [x9, #0x1c]
+ 0xfffffff0270bbc9c: tbz w8, #0x7, 0xfffffff0270bbd1c
  0xfffffff0270bbb40: mov w10, #0x0
- 0xfffffff0270bbb44: add x8, x9, #0xdbf
+ 0xfffffff0270bbca4: add x8, x9, #0xdc7
  0xfffffff0270bbb4c: casab w10, w9, [x8]
- 0xfffffff0270bbb50: ldr x8, [x20, #0x5f8]
+ 0xfffffff0270bbcb0: ldr x8, [x19, #0x5f8]
  0xfffffff0270bbb54: cmp w10, #0x0
- 0xfffffff0270bbb58: b.ne 0xfffffff0270bbcfc
- 0xfffffff0270bbb5c: ldr x9, [x8, #0xdb0]
- 0xfffffff0270bbb60: cmn x9, #0x1
- 0xfffffff0270bbb64: ccmp x0, x9, #0x4, ne
- 0xfffffff0270bbb68: b.ne 0xfffffff0270bbd5c
- 0xfffffff0270bbb6c: ldr x10, [x8, #0xd68]
- 0xfffffff0270bbb70: cmp x0, x10
- 0xfffffff0270bbb74: b.lo 0xfffffff0270bbb88
- 0xfffffff0270bbb78: ldr x11, [x8, #0xd70]
- 0xfffffff0270bbb7c: add x10, x11, x10
- 0xfffffff0270bbb80: cmp x0, x10
- 0xfffffff0270bbb84: b.lo 0xfffffff0270bbba8
- 0xfffffff0270bbb88: adrp x10, 0xfffffff027092000
- 0xfffffff0270bbb8c: ldr x10, [x10, #0x1c8]
- 0xfffffff0270bbb90: cmp x0, x10
- 0xfffffff0270bbb94: b.lo 0xfffffff0270bbcc4
- 0xfffffff0270bbb98: adrp x10, 0xfffffff027092000
- 0xfffffff0270bbb9c: ldr x10, [x10, #0x1d0]
- 0xfffffff0270bbba0: cmp x0, x10
- 0xfffffff0270bbba4: b.hs 0xfffffff0270bbcc4
- 0xfffffff0270bbba8: tst x0, #0xfff
- 0xfffffff0270bbbac: b.ne 0xfffffff0270bbc68
- 0xfffffff0270bbbb0: cmn x9, #0x1
- 0xfffffff0270bbbb4: b.ne 0xfffffff0270bbbd0
- 0xfffffff0270bbbb8: str x0, [x8, #0xdb0]
- 0xfffffff0270bbbbc: mov x19, x0
- 0xfffffff0270bbbc0: mov w1, #0x2
+ 0xfffffff0270bbcb8: b.ne 0xfffffff0270bbd88
+ 0xfffffff0270bbcbc: ldr w9, [x8, #0x18]
+ 0xfffffff0270bbcc0: add w9, w9, #0x1
+ 0xfffffff0270bbcc4: ubfiz x2, x9, #4, #32
+ 0xfffffff0270bbcc8: add x1, x8, #0xdb8
  ... (33 changed ops total, truncated)
```
##### `0xfffffff0270bc008` → `0xfffffff0270bc008` (117 → 85 instrs — refs: 'nvme_instance->allowed_functions', 'call', 'nvme.c')
```diff
  0xfffffff0270bc008: pacibsp
- 0xfffffff0270bc00c: sub sp, sp, #0x60
- 0xfffffff0270bc010: stp x29, x30, [sp, #0x50]
- 0xfffffff0270bc014: add x29, sp, #0x50
- 0xfffffff0270bc018: adrp x8, 0xfffffff027090000
- 0xfffffff0270bc01c: ldr x10, [x8, #0x5f8]
- 0xfffffff0270bc020: ldr w9, [x10, #0x14]
- 0xfffffff0270bc024: tbz w9, #0x5, 0xfffffff0270bc0ac
- 0xfffffff0270bc028: mov w9, #0x0
- 0xfffffff0270bc02c: add x10, x10, #0xdbd
- 0xfffffff0270bc030: mov w11, #0x1
- 0xfffffff0270bc034: casab w9, w11, [x10]
- 0xfffffff0270bc038: ldr x8, [x8, #0x5f8]
- 0xfffffff0270bc03c: cmp w9, #0x0
- 0xfffffff0270bc040: b.ne 0xfffffff0270bc134
- 0xfffffff0270bc044: ldr w9, [x8, #0x10]
- 0xfffffff0270bc048: cmp w0, w9
- 0xfffffff0270bc04c: b.hi 0xfffffff0270bc194
- 0xfffffff0270bc050: cmp w1, w9
- 0xfffffff0270bc054: b.hi 0xfffffff0270bc19c
- 0xfffffff0270bc058: orr w9, w0, w1, lsl #16
- 0xfffffff0270bc05c: ldr w10, [x8, #0xda0]
- 0xfffffff0270bc060: cmn w10, #0x1
- 0xfffffff0270bc064: ccmp w9, w10, #0x4, ne
- 0xfffffff0270bc068: b.ne 0xfffffff0270bc0fc
- 0xfffffff0270bc06c: str w9, [x8, #0xda0]
- 0xfffffff0270bc070: ldr x10, [x8, #0xd80]
- 0xfffffff0270bc074: str w9, [x10, #0x1210]
- 0xfffffff0270bc078: ldrb w9, [x8, #0xd79]
- 0xfffffff0270bc07c: tbz w9, #0x0, 0xfffffff0270bc08c
+ 0xfffffff0270bc00c: sub sp, sp, #0x70
+ 0xfffffff0270bc010: stp x20, x19, [sp, #0x50]
+ 0xfffffff0270bc014: stp x29, x30, [sp, #0x60]
+ 0xfffffff0270bc018: add x29, sp, #0x60
+ 0xfffffff0270bc01c: adrp x20, 0xfffffff027090000
+ 0xfffffff0270bc020: ldr x9, [x20, #0x5f8]
+ 0xfffffff0270bc024: ldr w8, [x9, #0x1c]
+ 0xfffffff0270bc028: tbz w8, #0x6, 0xfffffff0270bc090
+ 0xfffffff0270bc02c: mov w10, #0x0
+ 0xfffffff0270bc030: add x8, x9, #0xdc6
+ 0xfffffff0270bc034: mov w19, #0x1
+ 0xfffffff0270bc038: casab w10, w19, [x8]
+ 0xfffffff0270bc03c: ldr x8, [x20, #0x5f8]
+ 0xfffffff0270bc040: cmp w10, #0x0
+ 0xfffffff0270bc044: b.ne 0xfffffff0270bc0fc
  ... (29 changed ops total, truncated)
```
##### `0xfffffff0270dc7b0` → `0xfffffff0270dc794` (139 → 154 instrs — refs: 'cpu_page_tsd', '%s: Type (%s) class of FTE (%p) does not match the type clas', 'xnu_generic_retype_out')
```diff
  0xfffffff0270dc7d8: cmp w8, #0x3
- 0xfffffff0270dc7dc: b.ne 0xfffffff0270dc850
+ 0xfffffff0270dc7c0: b.ne 0xfffffff0270dc850
  0xfffffff0270dc7e0: ldr w8, [x0, #0x8]
- 0xfffffff0270dc7e4: ldr w10, [x0, #0xc]
- 0xfffffff0270dc7e8: ldrb w9, [x0, #0x4]
- 0xfffffff0270dc7ec: mov w11, w1
- 0xfffffff0270dc7f0: mov w12, #0x1
- 0xfffffff0270dc7f4: lsl x12, x12, x11
- 0xfffffff0270dc7f8: tst x11, #0x40
- 0xfffffff0270dc7fc: csel x11, x12, xzr, ne
- 0xfffffff0270dc800: csel x12, xzr, x12, ne
- 0xfffffff0270dc804: mov x13, #0xc000
- 0xfffffff0270dc808: movk x13, #0x201, lsl #16
- 0xfffffff0270dc80c: movk x13, #0x400, lsl #32
- 0xfffffff0270dc810: and x12, x12, x13
- 0xfffffff0270dc814: and x11, x11, #0x8
- 0xfffffff0270dc818: orr x11, x12, x11
- 0xfffffff0270dc81c: tst w9, #0x3
- 0xfffffff0270dc820: ccmp x11, #0x0, #0x4, eq
- 0xfffffff0270dc824: and w9, w9, #0xff
- 0xfffffff0270dc828: ccmp w8, #0x0, #0x4, eq
- 0xfffffff0270dc82c: b.ne 0xfffffff0270dc888
- 0xfffffff0270dc830: cbnz w10, 0xfffffff0270dc8d8
- 0xfffffff0270dc834: tbnz w9, #0x1, 0xfffffff0270dc91c
+ 0xfffffff0270dc7c8: ldr w11, [x0, #0xc]
+ 0xfffffff0270dc7cc: ldrb w10, [x0, #0x4]
+ 0xfffffff0270dc7d0: ldrb w9, [x0, #0x5]
+ 0xfffffff0270dc7d4: cmp w8, w9
+ 0xfffffff0270dc7d8: b.lt 0xfffffff0270dc888
+ 0xfffffff0270dc7dc: and w12, w10, #0xfe
+ 0xfffffff0270dc7e0: cmp w8, w9
+ 0xfffffff0270dc7e4: csel w12, w12, w10, eq
+ 0xfffffff0270dc7e8: mov w10, w1
+ 0xfffffff0270dc7ec: mov w13, #0x1
+ 0xfffffff0270dc7f0: lsl x13, x13, x10
+ 0xfffffff0270dc7f4: tst x10, #0x40
+ 0xfffffff0270dc7f8: csel x10, x13, xzr, ne
+ 0xfffffff0270dc7fc: csel x13, xzr, x13, ne
+ 0xfffffff0270dc800: mov x14, #0xc000
+ 0xfffffff0270dc804: movk x14, #0x201, lsl #16
+ 0xfffffff0270dc808: movk x14, #0x400, lsl #32
+ 0xfffffff0270dc80c: and x13, x13, x14
+ 0xfffffff0270dc810: and x10, x10, #0x8
+ 0xfffffff0270dc814: orr x13, x13, x10
+ 0xfffffff0270dc818: and w10, w12, #0xff
+ 0xfffffff0270dc81c: tst w12, #0x3
+ 0xfffffff0270dc820: ccmp x13, #0x0, #0x4, eq
+ 0xfffffff0270dc824: cset w12, eq
+ 0xfffffff0270dc828: cbz w8, 0xfffffff0270dc830
+ 0xfffffff0270dc82c: cbnz w12, 0xfffffff0270dc8a8
+ 0xfffffff0270dc830: cbnz w11, 0xfffffff0270dc8f8
+ 0xfffffff0270dc834: tbnz w10, #0x1, 0xfffffff0270dc93c
  ... (29 changed ops total, truncated)
```
##### `0xfffffff0270bb768` → `0xfffffff0270bb894` (237 → 250 instrs — refs: 'addr', 'nvme_validation.h', 'validate_nvme_page')
```diff
  0xfffffff0270bb768: pacibsp
- 0xfffffff0270bb76c: sub sp, sp, #0x90
- 0xfffffff0270bb770: stp x24, x23, [sp, #0x50]
- 0xfffffff0270bb774: stp x22, x21, [sp, #0x60]
- 0xfffffff0270bb778: stp x20, x19, [sp, #0x70]
- 0xfffffff0270bb77c: stp x29, x30, [sp, #0x80]
- 0xfffffff0270bb780: add x29, sp, #0x80
+ 0xfffffff0270bb898: sub sp, sp, #0x80
+ 0xfffffff0270bb89c: stp x22, x21, [sp, #0x50]
+ 0xfffffff0270bb8a0: stp x20, x19, [sp, #0x60]
+ 0xfffffff0270bb8a4: stp x29, x30, [sp, #0x70]
+ 0xfffffff0270bb8a8: add x29, sp, #0x70
  0xfffffff0270bb788: ldr x8, [x20, #0x5f8]
- 0xfffffff0270bb78c: ldr w9, [x8, #0x14]
- 0xfffffff0270bb790: tbz w9, #0x8, 0xfffffff0270bb964
- 0xfffffff0270bb794: ldrb w9, [x8, #0xff2]
- 0xfffffff0270bb798: tbz w9, #0x0, 0xfffffff0270bb9b4
+ 0xfffffff0270bb8b4: ldr w9, [x8, #0x1c]
+ 0xfffffff0270bb8b8: tbz w9, #0x8, 0xfffffff0270bba84
+ 0xfffffff0270bb8bc: ldrb w9, [x8, #0xffa]
+ 0xfffffff0270bb8c0: tbz w9, #0x0, 0xfffffff0270bbad4
  0xfffffff0270bb79c: mov w9, #0x0
- 0xfffffff0270bb7a0: add x8, x8, #0xdc0
+ 0xfffffff0270bb8c8: add x8, x8, #0xdc8
  0xfffffff0270bb7b0: cmp w9, #0x0
- 0xfffffff0270bb7b4: b.ne 0xfffffff0270bba28
+ 0xfffffff0270bb8dc: b.ne 0xfffffff0270bbb88
  0xfffffff0270bb7b8: ldr w9, [x8, #0x10]
- 0xfffffff0270bb7bc: lsl w10, w9, #14
- 0xfffffff0270bb7c0: cmp x1, x10
- 0xfffffff0270bb7c4: b.ne 0xfffffff0270bba88
- 0xfffffff0270bb7c8: ldr x9, [x8, #0x1000]
- 0xfffffff0270bb7cc: cmn x9, #0x1
- 0xfffffff0270bb7d0: ccmp x0, x9, #0x4, ne
- 0xfffffff0270bb7d4: b.ne 0xfffffff0270bbac8
- 0xfffffff0270bb7d8: cbz w10, 0xfffffff0270bb87c
- 0xfffffff0270bb7dc: lsr x21, x10, #14
- 0xfffffff0270bb7e0: ldr x11, [x8, #0xd68]
- 0xfffffff0270bb7e4: adrp x10, 0xfffffff027092000
- 0xfffffff0270bb7e8: ldr x12, [x10, #0x1c8]
- 0xfffffff0270bb7ec: adrp x10, 0xfffffff027092000
- 0xfffffff0270bb7f0: ldr x13, [x10, #0x1d0]
- 0xfffffff0270bb7f4: and x14, x0, #0xfff
- 0xfffffff0270bb7f8: and x15, x0, #0x3000
+ 0xfffffff0270bb8e4: lsl w9, w9, #14
+ 0xfffffff0270bb8e8: cmp x1, x9
+ 0xfffffff0270bb8ec: b.ne 0xfffffff0270bbbe8
+ 0xfffffff0270bb8f0: mov x19, x0
+ 0xfffffff0270bb8f4: ldr x10, [x8, #0x1008]
+ 0xfffffff0270bb8f8: cmn x10, #0x1
+ 0xfffffff0270bb8fc: ccmp x19, x10, #0x4, ne
+ 0xfffffff0270bb900: b.ne 0xfffffff0270bbc28
+ 0xfffffff0270bb904: lsr x21, x9, #14
+ 0xfffffff0270bb908: cbz w9, 0xfffffff0270bb96c
+ 0xfffffff0270bb90c: ldr x11, [x8, #0xd70]
+ 0xfffffff0270bb910: adrp x12, 0xfffffff027092000
+ 0xfffffff0270bb914: ldr x13, [x12, #0x1c8]
+ 0xfffffff0270bb918: and x14, x19, #0xfff
+ 0xfffffff0270bb91c: and x15, x19, #0x3000
  ... (28 changed ops total, truncated)
```
##### `0xfffffff0270b8980` → `0xfffffff0270b8aac` (249 → 249 instrs — refs: 'cpu_page_tsd', '%s: Type (%s) class of FTE (%p) does not match the type clas', 'rc32_dec')
```diff
  0xfffffff0270b8af4: mov x20, #0x0
- 0xfffffff0270b8af8: mov w21, #0x645
+ 0xfffffff0270b8c24: mov w21, #0x64d
  0xfffffff0270b8b08: ldr w9, [x8, #0x10]
- 0xfffffff0270b8b0c: sub x10, x21, #0x644
+ 0xfffffff0270b8c38: sub x10, x21, #0x64c
  0xfffffff0270b8b18: b.hs 0xfffffff0270b8c34
- 0xfffffff0270b8b1c: add x8, x8, #0x19
+ 0xfffffff0270b8c48: add x8, x8, #0x21
  0xfffffff0270b8b38: ldr x8, [x19, #0x5f8]
- 0xfffffff0270b8b3c: add x9, x8, #0x746
+ 0xfffffff0270b8c68: add x9, x8, #0x74e
  0xfffffff0270b8b40: strh wzr, [x9, x20, lsl #1]
- 0xfffffff0270b8b44: add x9, x8, #0x140
+ 0xfffffff0270b8c70: add x9, x8, #0x148
  0xfffffff0270b8b48: str w22, [x9, x20, lsl #2]
- 0xfffffff0270b8b4c: ldr x8, [x8, #0x120]
+ 0xfffffff0270b8c78: ldr x8, [x8, #0x128]
  0xfffffff0270b8b6c: ldr x8, [x19, #0x5f8]
- 0xfffffff0270b8b70: ldrb w9, [x8, #0x18]
+ 0xfffffff0270b8c9c: ldrb w9, [x8, #0x20]
  0xfffffff0270b8b74: tbz w9, #0x0, 0xfffffff0270b8bbc
- 0xfffffff0270b8b78: add x8, x8, #0x544
+ 0xfffffff0270b8ca4: add x8, x8, #0x54c
  0xfffffff0270b8b90: stlrb wzr, [x9]
+ 0xfffffff0270b8cc0: ldr x8, [x19, #0x5f8]
+ 0xfffffff0270b8cc4: ldr x8, [x8, #0x138]
+ 0xfffffff0270b8cc8: add x0, x8, x20, lsl #7
+ 0xfffffff0270b8ccc: eor x16, x8, x0
+ 0xfffffff0270b8cd0: tst x16, #0xffc0000000000000
+ 0xfffffff0270b8cd4: b.eq 0xfffffff0270b8cdc
+ 0xfffffff0270b8cd8: movk x0, #0xc8a2, lsl #48
+ 0xfffffff0270b8cdc: mov w1, #0x80
+ 0xfffffff0270b8ce0: bl 0xfffffff0270a6a54
  0xfffffff0270b8bb8: ldr x8, [x19, #0x5f8]
- 0xfffffff0270b8bbc: ldr x8, [x8, #0x128]
- 0xfffffff0270b8bc0: add x0, x8, x20, lsl #7
- 0xfffffff0270b8bc4: eor x16, x8, x0
- 0xfffffff0270b8bc8: tst x16, #0xffc0000000000000
- 0xfffffff0270b8bcc: b.eq 0xfffffff0270b8bd4
- 0xfffffff0270b8bd0: movk x0, #0xc8a2, lsl #48
- 0xfffffff0270b8bd4: mov w1, #0x80
- 0xfffffff0270b8bd8: bl 0xfffffff0270a6a50
- 0xfffffff0270b8bdc: ldr x8, [x19, #0x5f8]
- 0xfffffff0270b8be0: ldrb w9, [x8, #0x18]
+ 0xfffffff0270b8d0c: ldrb w9, [x8, #0x20]
  ... (27 changed ops total, truncated)
```
##### `0xfffffff0270bbd9c` → `0xfffffff0270bbde8` (155 → 136 instrs — refs: 'paddr', 'sptm_internal.h', 'enforce_paddr_managed')
```diff
  0xfffffff0270bbd9c: pacibsp
- 0xfffffff0270bbda0: sub sp, sp, #0x70
- 0xfffffff0270bbda4: stp x20, x19, [sp, #0x50]
- 0xfffffff0270bbda8: stp x29, x30, [sp, #0x60]
- 0xfffffff0270bbdac: add x29, sp, #0x60
- 0xfffffff0270bbdb0: adrp x20, 0xfffffff027090000
- 0xfffffff0270bbdb4: ldr x9, [x20, #0x5f8]
- 0xfffffff0270bbdb8: ldr w8, [x9, #0x14]
- 0xfffffff0270bbdbc: tbz w8, #0x6, 0xfffffff0270bbe84
- 0xfffffff0270bbdc0: mov w10, #0x0
- 0xfffffff0270bbdc4: add x8, x9, #0xdbe
- 0xfffffff0270bbdc8: mov w9, #0x1
- 0xfffffff0270bbdcc: casab w10, w9, [x8]
- 0xfffffff0270bbdd0: ldr x8, [x20, #0x5f8]
- 0xfffffff0270bbdd4: cmp w10, #0x0
- 0xfffffff0270bbdd8: b.ne 0xfffffff0270bbf68
- 0xfffffff0270bbddc: ldr x9, [x8, #0xda8]
+ 0xfffffff0270bbdec: sub sp, sp, #0x60
+ 0xfffffff0270bbdf0: stp x22, x21, [sp, #0x30]
+ 0xfffffff0270bbdf4: stp x20, x19, [sp, #0x40]
+ 0xfffffff0270bbdf8: stp x29, x30, [sp, #0x50]
+ 0xfffffff0270bbdfc: add x29, sp, #0x50
+ 0xfffffff0270bbe00: mov x19, x0
+ 0xfffffff0270bbe04: ldr x9, [x1]
  0xfffffff0270bbde0: cmn x9, #0x1
- 0xfffffff0270bbde4: ccmp x0, x9, #0x4, ne
- 0xfffffff0270bbde8: b.ne 0xfffffff0270bbfc8
- 0xfffffff0270bbdec: ldr x10, [x8, #0xd68]
- 0xfffffff0270bbdf0: cmp x0, x10
+ 0xfffffff0270bbe0c: ccmp x19, x9, #0x4, ne
+ 0xfffffff0270bbe10: b.ne 0xfffffff0270bbfc8
+ 0xfffffff0270bbe14: adrp x8, 0xfffffff027090000
+ 0xfffffff0270bbe18: ldr x8, [x8, #0x5f8]
+ 0xfffffff0270bbe1c: ldr x10, [x8, #0xd70]
+ 0xfffffff0270bbe20: cmp x19, x10
  0xfffffff0270bbdf4: b.lo 0xfffffff0270bbe08
- 0xfffffff0270bbdf8: ldr x11, [x8, #0xd70]
+ 0xfffffff0270bbe28: ldr x11, [x8, #0xd78]
  0xfffffff0270bbdfc: add x10, x11, x10
- 0xfffffff0270bbe00: cmp x0, x10
- 0xfffffff0270bbe04: b.lo 0xfffffff0270bbe28
+ 0xfffffff0270bbe30: cmp x19, x10
+ 0xfffffff0270bbe34: b.lo 0xfffffff0270bbe54
  ... (25 changed ops total, truncated)
```
##### `0xfffffff0270dbe20` → `0xfffffff0270dbdf8` (91 → 94 instrs — refs: 'INVALID_FRAME_TYPE', 'cpu_page_tsd', '%s: Type (%s) class of FTE (%p) does not match the type clas')
```diff
  0xfffffff0270dbe48: cmp w9, #0x3
- 0xfffffff0270dbe4c: b.ne 0xfffffff0270dbe80
+ 0xfffffff0270dbe24: b.ne 0xfffffff0270dbe7c
  0xfffffff0270dbe50: ldr w9, [x0, #0xc]
- 0xfffffff0270dbe54: cbnz w9, 0xfffffff0270dbeb8
- 0xfffffff0270dbe58: sub w9, w1, #0x40
- 0xfffffff0270dbe5c: cmp w9, #0x3
- 0xfffffff0270dbe60: b.hi 0xfffffff0270dbe6c
- 0xfffffff0270dbe64: cmp w9, #0x2
+ 0xfffffff0270dbe2c: cbnz w9, 0xfffffff0270dbeb4
+ 0xfffffff0270dbe30: sub w9, w1, #0x42
+ 0xfffffff0270dbe34: cmn w9, #0x3
+ 0xfffffff0270dbe38: b.hi 0xfffffff0270dbe60
+ 0xfffffff0270dbe3c: cmp w8, #0x43
+ 0xfffffff0270dbe40: b.eq 0xfffffff0270dbe70
+ 0xfffffff0270dbe44: ldr w9, [x0, #0x8]
+ 0xfffffff0270dbe48: cbz w9, 0xfffffff0270dbe70
+ 0xfffffff0270dbe4c: cmp w8, #0x43
+ 0xfffffff0270dbe50: b.ls 0xfffffff0270dbef8
+ 0xfffffff0270dbe54: adrp x8, 0xfffffff02700f000
+ 0xfffffff0270dbe58: add x8, x8, #0x8dc
+ 0xfffffff0270dbe5c: b 0xfffffff0270dbf04
+ 0xfffffff0270dbe60: cmp w8, #0x3f
  0xfffffff0270dbe80: cmp w8, #0x43
- 0xfffffff0270dbe84: b.hi 0xfffffff0270dbf58
+ 0xfffffff0270dbe80: b.hi 0xfffffff0270dbf4c
  0xfffffff0270dbeb8: cmp w1, #0x43
- 0xfffffff0270dbebc: b.hi 0xfffffff0270dbf64
+ 0xfffffff0270dbeb8: b.hi 0xfffffff0270dbf58
  0xfffffff0270dbecc: stp x8, x9, [sp, #0x20]
- 0xfffffff0270dbed0: mov w8, #0x113e
+ 0xfffffff0270dbecc: mov w8, #0x116b
  0xfffffff0270dbef8: bl 0xfffffff0270f353c
- 0xfffffff0270dbefc: cmp w8, #0x43
- 0xfffffff0270dbf00: b.hi 0xfffffff0270dbf70
  0xfffffff0270dbf10: cmp w1, #0x43
- 0xfffffff0270dbf14: b.hi 0xfffffff0270dbf80
+ 0xfffffff0270dbf08: b.hi 0xfffffff0270dbf64
  0xfffffff0270dbf28: stp x0, x8, [sp, #0x18]
- 0xfffffff0270dbf2c: mov w8, #0x114d
+ 0xfffffff0270dbf20: mov w8, #0x117b
  ... (22 changed ops total, truncated)
```
##### `0xfffffff0270b2224` → `0xfffffff0270b2224` (1440 → 1515 instrs — refs: 'random-seed', 'cl4-entropy', '/chosen')
```diff
  0xfffffff0270b2224: pacibsp
- 0xfffffff0270b2228: sub sp, sp, #0xb0
- 0xfffffff0270b222c: stp x28, x27, [sp, #0x50]
- 0xfffffff0270b2230: stp x26, x25, [sp, #0x60]
- 0xfffffff0270b2234: stp x24, x23, [sp, #0x70]
- 0xfffffff0270b2238: stp x22, x21, [sp, #0x80]
- 0xfffffff0270b223c: stp x20, x19, [sp, #0x90]
- 0xfffffff0270b2240: stp x29, x30, [sp, #0xa0]
- 0xfffffff0270b2244: add x29, sp, #0xa0
+ 0xfffffff0270b2228: sub sp, sp, #0xc0
+ 0xfffffff0270b222c: stp x28, x27, [sp, #0x60]
+ 0xfffffff0270b2230: stp x26, x25, [sp, #0x70]
+ 0xfffffff0270b2234: stp x24, x23, [sp, #0x80]
+ 0xfffffff0270b2238: stp x22, x21, [sp, #0x90]
+ 0xfffffff0270b223c: stp x20, x19, [sp, #0xa0]
+ 0xfffffff0270b2240: stp x29, x30, [sp, #0xb0]
+ 0xfffffff0270b2244: add x29, sp, #0xb0
  0xfffffff0270b2264: bl 0xfffffff0270b0e14
- 0xfffffff0270b2268: adrp x27, 0xfffffff027102000
- 0xfffffff0270b226c: add x27, x27, #0x40
+ 0xfffffff0270b2268: adrp x24, 0xfffffff027102000
+ 0xfffffff0270b226c: add x24, x24, #0x40
  0xfffffff0270b2270: mov w8, #0x1
- 0xfffffff0270b2274: ldsetl x8, x8, [x27]
- 0xfffffff0270b2278: tbnz w8, #0x0, 0xfffffff0270b36e8
+ 0xfffffff0270b2274: ldsetl x8, x8, [x24]
+ 0xfffffff0270b2278: tbnz w8, #0x0, 0xfffffff0270b37ec
  0xfffffff0270b22a8: str x9, [x8, #0x1c8]
- 0xfffffff0270b22ac: ldapr x8, [x27]
- 0xfffffff0270b22b0: tbnz w8, #0x8, 0xfffffff0270b3708
+ 0xfffffff0270b22ac: ldapr x8, [x24]
+ 0xfffffff0270b22b0: tbnz w8, #0x8, 0xfffffff0270b380c
  0xfffffff0270b2320: cmp x0, #0xc0
- 0xfffffff0270b2324: b.ne 0xfffffff0270b372c
- 0xfffffff0270b2328: str xzr, [sp, #0x48]
- 0xfffffff0270b232c: adrp x20, 0xfffffff027090000
- 0xfffffff0270b2330: ldr x0, [x20, #0x600]
+ 0xfffffff0270b2324: b.ne 0xfffffff0270b3830
+ 0xfffffff0270b2328: str xzr, [sp, #0x58]
+ 0xfffffff0270b232c: adrp x28, 0xfffffff027090000
+ 0xfffffff0270b2330: ldr x0, [x28, #0x600]
  ... (18 changed ops total, truncated)
```
##### `0xfffffff0270c4794` → `0xfffffff0270c4760` (1408 → 1411 instrs — refs: 'state->power_state', 'dart_id', 't8110dart.c')
```diff
  0xfffffff0270c47cc: cmp w0, w8
- 0xfffffff0270c47d0: b.eq 0xfffffff0270c5bfc
+ 0xfffffff0270c479c: b.eq 0xfffffff0270c5bd4
  0xfffffff0270c47dc: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270c47e0: cbz x8, 0xfffffff0270c5c3c
+ 0xfffffff0270c47ac: cbz x8, 0xfffffff0270c5c14
  0xfffffff0270c4808: cmp w10, #0x0
- 0xfffffff0270c480c: b.ne 0xfffffff0270c5d40
+ 0xfffffff0270c47d8: b.ne 0xfffffff0270c5d18
  0xfffffff0270c4838: add x9, x9, #0xe22
- 0xfffffff0270c483c: mov w10, #0x17da
+ 0xfffffff0270c4808: mov w10, #0x17e4
  0xfffffff0270c4874: ldrb w8, [x19, #0xbfc]
- 0xfffffff0270c4878: tbz w8, #0x0, 0xfffffff0270c5694
+ 0xfffffff0270c4844: tbz w8, #0x0, 0xfffffff0270c566c
  0xfffffff0270c48ac: mov w1, #0x6
- 0xfffffff0270c48b0: b 0xfffffff0270c48dc
- 0xfffffff0270c48b4: ldr w16, [x19, #0xbc8]
- 0xfffffff0270c48b8: cmp x8, x16
- 0xfffffff0270c48bc: b.hs 0xfffffff0270c5918
- 0xfffffff0270c48c0: ldr w16, [x2, #0x4]
- 0xfffffff0270c48c4: orr w16, w16, #0x1
- 0xfffffff0270c48c8: str w16, [x2, #0x4]
- 0xfffffff0270c48cc: ldr w16, [x19, #0xbc8]
+ 0xfffffff0270c487c: b 0xfffffff0270c488c
  0xfffffff0270c48d4: cmp x8, x16
- 0xfffffff0270c48d8: b.hs 0xfffffff0270c49f4
+ 0xfffffff0270c4888: b.hs 0xfffffff0270c49c0
  0xfffffff0270c48e0: ldr x2, [x9, x2]
- 0xfffffff0270c48e4: cbz x2, 0xfffffff0270c5810
+ 0xfffffff0270c4894: cbz x2, 0xfffffff0270c57e8
  0xfffffff0270c4900: cmp x8, x16
- 0xfffffff0270c4904: b.hs 0xfffffff0270c5804
+ 0xfffffff0270c48b4: b.hs 0xfffffff0270c57dc
  0xfffffff0270c4910: cmp x8, x16
- 0xfffffff0270c4914: b.hs 0xfffffff0270c5804
+ 0xfffffff0270c48c4: b.hs 0xfffffff0270c57dc
  0xfffffff0270c4920: cmp x8, x16
- 0xfffffff0270c4924: b.hs 0xfffffff0270c5804
+ 0xfffffff0270c48d4: b.hs 0xfffffff0270c57dc
  ... (18 changed ops total, truncated)
```
##### `0xfffffff0270a4be4` → `0xfffffff0270a4be4` (422 → 423 instrs — refs: '(null)')
```diff
  0xfffffff0270a4c54: cmp x9, x8
- 0xfffffff0270a4c58: b.ne 0xfffffff0270a510c
+ 0xfffffff0270a4c58: b.ne 0xfffffff0270a5110
  0xfffffff0270a4cb8: ldrb w9, [x19]
- 0xfffffff0270a4cbc: cbz w9, 0xfffffff0270a50d4
+ 0xfffffff0270a4cbc: cbz w9, 0xfffffff0270a50d8
  0xfffffff0270a4d44: cbnz w8, 0xfffffff0270a4cb8
- 0xfffffff0270a4d48: b 0xfffffff0270a5108
+ 0xfffffff0270a4d48: b 0xfffffff0270a510c
  0xfffffff0270a4da8: cmp w8, #0x68
- 0xfffffff0270a4dac: b.eq 0xfffffff0270a50c0
+ 0xfffffff0270a4dac: b.eq 0xfffffff0270a50ac
  0xfffffff0270a4dd4: cmp w8, w9
- 0xfffffff0270a4dd8: b.eq 0xfffffff0270a50b4
+ 0xfffffff0270a4dd8: b.eq 0xfffffff0270a50a0
  0xfffffff0270a4e0c: mov w5, #0xa
- 0xfffffff0270a4e10: b 0xfffffff0270a4f6c
+ 0xfffffff0270a4e10: b 0xfffffff0270a4f58
  0xfffffff0270a4e50: str w9, [sp, #0x18]
- 0xfffffff0270a4e54: tbnz w8, #0x0, 0xfffffff0270a5058
+ 0xfffffff0270a4e54: tbnz w8, #0x0, 0xfffffff0270a5044
  0xfffffff0270a4e60: mov x5, x0
- 0xfffffff0270a4e64: b 0xfffffff0270a5078
+ 0xfffffff0270a4e64: b 0xfffffff0270a5064
  0xfffffff0270a4e7c: mov w5, #0x8
- 0xfffffff0270a4e80: b 0xfffffff0270a5024
+ 0xfffffff0270a4e80: b 0xfffffff0270a5010
  0xfffffff0270a4ea4: ldr w9, [x9]
- 0xfffffff0270a4ea8: tbnz w8, #0x0, 0xfffffff0270a5044
+ 0xfffffff0270a4ea8: tbnz w8, #0x0, 0xfffffff0270a5030
  0xfffffff0270a4eb0: cbnz w10, 0xfffffff0270a4c44
- 0xfffffff0270a4eb4: tbz w9, #0x1f, 0xfffffff0270a4ecc
- 0xfffffff0270a4eb8: tbnz w8, #0x6, 0xfffffff0270a4c44
- 0xfffffff0270a4ebc: and w8, w8, w22
- 0xfffffff0270a4ec0: orr w8, w8, #0x40
- 0xfffffff0270a4ec4: strb w8, [sp, #0x10]
- 0xfffffff0270a4ec8: neg w9, w9
+ 0xfffffff0270a4eb4: tbnz w9, #0x1f, 0xfffffff0270a50c0
  0xfffffff0270a4ecc: str w9, [sp, #0x14]
- 0xfffffff0270a4ed0: b 0xfffffff0270a4d40
+ 0xfffffff0270a4ebc: b 0xfffffff0270a4d40
  ... (17 changed ops total, truncated)
```
##### `0xfffffff0270bc6d0` → `0xfffffff0270bc698` (409 → 409 instrs — refs: 'nvme_instance->allowed_functions', 'call', 'nvme.c')
```diff
  0xfffffff0270bc6fc: ldr x9, [x21, #0x5f8]
- 0xfffffff0270bc700: ldr w8, [x9, #0x14]
+ 0xfffffff0270bc6c8: ldr w8, [x9, #0x1c]
  0xfffffff0270bc728: lsl w8, w0, #4
- 0xfffffff0270bc72c: add x9, x9, #0x19
+ 0xfffffff0270bc6f4: add x9, x9, #0x21
  0xfffffff0270bc764: b.ne 0xfffffff0270bcc6c
- 0xfffffff0270bc768: ldrb w10, [x9, #0x18]
+ 0xfffffff0270bc730: ldrb w10, [x9, #0x20]
  0xfffffff0270bc76c: tst w10, #0x1
- 0xfffffff0270bc770: mov w10, #0x120
- 0xfffffff0270bc774: mov w12, #0x130
+ 0xfffffff0270bc738: mov w10, #0x128
+ 0xfffffff0270bc73c: mov w12, #0x138
  0xfffffff0270bc7b8: b.ne 0xfffffff0270bccb8
- 0xfffffff0270bc7bc: ldrb w12, [x9, #0x18]
- 0xfffffff0270bc7c0: add x13, x9, #0x130
- 0xfffffff0270bc7c4: add x10, x9, #0x120
+ 0xfffffff0270bc784: ldrb w12, [x9, #0x20]
+ 0xfffffff0270bc788: add x13, x9, #0x138
+ 0xfffffff0270bc78c: add x10, x9, #0x128
  0xfffffff0270bc7d8: tbz w12, #0x0, 0xfffffff0270bc818
- 0xfffffff0270bc7dc: add x9, x9, #0x140
+ 0xfffffff0270bc7a4: add x9, x9, #0x148
  0xfffffff0270bc808: ldr x9, [x21, #0x5f8]
- 0xfffffff0270bc80c: add x10, x9, #0x140
+ 0xfffffff0270bc7d4: add x10, x9, #0x148
  0xfffffff0270bc818: strh wzr, [x19]
- 0xfffffff0270bc81c: ldrb w10, [x9, #0xff0]
+ 0xfffffff0270bc7e4: ldrb w10, [x9, #0xff8]
  0xfffffff0270bc820: tbz w10, #0x0, 0xfffffff0270bc838
- 0xfffffff0270bc824: ldr x9, [x9, #0xfe8]
+ 0xfffffff0270bc7ec: ldr x9, [x9, #0xff0]
  0xfffffff0270bc83c: ldr x9, [x21, #0x5f8]
- 0xfffffff0270bc840: ldr x10, [x9, #0xd50]
+ 0xfffffff0270bc808: ldr x10, [x9, #0xd58]
  0xfffffff0270bc85c: b.ne 0xfffffff0270bcbb0
- 0xfffffff0270bc860: ldrb w10, [x9, #0xdc2]
+ 0xfffffff0270bc828: ldrb w10, [x9, #0xdca]
  0xfffffff0270bc864: tbz w10, #0x0, 0xfffffff0270bc9f8
- 0xfffffff0270bc868: add x10, x9, #0x746
+ 0xfffffff0270bc830: add x10, x9, #0x74e
  ... (15 changed ops total, truncated)
```
##### `0xfffffff0270bb354` → `0xfffffff0270bb480` (261 → 261 instrs — refs: 'nvme_instance->allowed_functions', 'call', 'nvme.c')
```diff
  0xfffffff0270bb378: ldr x8, [x20, #0x5f8]
- 0xfffffff0270bb37c: ldr w9, [x8, #0x14]
+ 0xfffffff0270bb4a8: ldr w9, [x8, #0x1c]
  0xfffffff0270bb380: tbz w9, #0x9, 0xfffffff0270bb4f8
- 0xfffffff0270bb384: ldrb w9, [x8, #0x18]
+ 0xfffffff0270bb4b0: ldrb w9, [x8, #0x20]
  0xfffffff0270bb3b0: bfi w10, w19, #4, #28
- 0xfffffff0270bb3b4: add x8, x8, #0x19
+ 0xfffffff0270bb4e0: add x8, x8, #0x21
  0xfffffff0270bb3dc: mov w10, #0x0
- 0xfffffff0270bb3e0: add x11, x8, #0x544
+ 0xfffffff0270bb50c: add x11, x8, #0x54c
  0xfffffff0270bb414: b.ne 0xfffffff0270bb6e0
- 0xfffffff0270bb418: add x11, x9, #0x140
+ 0xfffffff0270bb544: add x11, x9, #0x148
  0xfffffff0270bb428: str w2, [x11, x21, lsl #2]
- 0xfffffff0270bb42c: add x10, x9, #0x130
+ 0xfffffff0270bb558: add x10, x9, #0x138
  0xfffffff0270bb434: add x24, x10, x21, lsl #7
- 0xfffffff0270bb438: add x9, x9, #0x120
+ 0xfffffff0270bb564: add x9, x9, #0x128
  0xfffffff0270bb478: ldr x8, [x20, #0x5f8]
- 0xfffffff0270bb47c: add x8, x8, #0x544
+ 0xfffffff0270bb5a8: add x8, x8, #0x54c
  0xfffffff0270bb4c0: ldr x10, [x20, #0x5f8]
- 0xfffffff0270bb4c4: add x10, x10, #0x19
+ 0xfffffff0270bb5f0: add x10, x10, #0x21
  0xfffffff0270bb518: add x9, x9, #0xc28
- 0xfffffff0270bb51c: mov w10, #0x272
+ 0xfffffff0270bb648: mov w10, #0x273
  0xfffffff0270bb674: bl 0xfffffff0270f353c
- 0xfffffff0270bb678: add x8, x8, #0x19
+ 0xfffffff0270bb7a4: add x8, x8, #0x21
  0xfffffff0270bb698: add x11, x11, #0x829
- 0xfffffff0270bb69c: mov w12, #0x51a
+ 0xfffffff0270bb7c8: mov w12, #0x51d
  0xfffffff0270bb6dc: bl 0xfffffff0270f353c
- 0xfffffff0270bb6e0: add x8, x9, #0x544
+ 0xfffffff0270bb80c: add x8, x9, #0x54c
  0xfffffff0270bb734: add x10, x10, #0x9fa
- 0xfffffff0270bb738: mov w12, #0x522
+ 0xfffffff0270bb864: mov w12, #0x525
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270bcd34` → `0xfffffff0270bccfc` (472 → 472 instrs — refs: 'addr', 'nvme_validation.h', 'validate_nvme_page')
```diff
  0xfffffff0270bcd5c: ldr x8, [x21, #0x5f8]
- 0xfffffff0270bcd60: ldr w9, [x8, #0x14]
+ 0xfffffff0270bcd28: ldr w9, [x8, #0x1c]
  0xfffffff0270bce18: ldr x8, [x21, #0x5f8]
- 0xfffffff0270bce1c: add x8, x8, #0x19
+ 0xfffffff0270bcde4: add x8, x8, #0x21
  0xfffffff0270bce34: b.ne 0xfffffff0270bd380
- 0xfffffff0270bce38: ldrb w9, [x8, #0x18]
+ 0xfffffff0270bce00: ldrb w9, [x8, #0x20]
  0xfffffff0270bce3c: tst w9, #0x1
- 0xfffffff0270bce40: mov w9, #0x120
- 0xfffffff0270bce44: mov w10, #0x130
+ 0xfffffff0270bce08: mov w9, #0x128
+ 0xfffffff0270bce0c: mov w10, #0x138
  0xfffffff0270bce70: and w10, w9, #0x1f00
- 0xfffffff0270bce74: add x9, x8, #0x746
+ 0xfffffff0270bce3c: add x9, x8, #0x74e
  0xfffffff0270bce78: strh w10, [x9, x22, lsl #1]
- 0xfffffff0270bce7c: ldrb w10, [x8, #0xdc2]
+ 0xfffffff0270bce44: ldrb w10, [x8, #0xdca]
  0xfffffff0270bce9c: lsl x28, x22, #11
- 0xfffffff0270bcea0: ldr x10, [x8, #0xd60]
+ 0xfffffff0270bce68: ldr x10, [x8, #0xd68]
  0xfffffff0270bceac: str x27, [sp, #0x58]
- 0xfffffff0270bceb0: ldr x20, [x8, #0xd58]
+ 0xfffffff0270bce78: ldr x20, [x8, #0xd60]
  0xfffffff0270bceec: b.ne 0xfffffff0270bd3e4
- 0xfffffff0270bcef0: ldr x10, [x8, #0xd68]
+ 0xfffffff0270bceb8: ldr x10, [x8, #0xd70]
  0xfffffff0270bcef8: b.lo 0xfffffff0270bcf0c
- 0xfffffff0270bcefc: ldr x8, [x8, #0xd70]
+ 0xfffffff0270bcec4: ldr x8, [x8, #0xd78]
  0xfffffff0270bcf5c: ldr x8, [x24, #0x5f8]
- 0xfffffff0270bcf60: ldr x9, [x8, #0xd68]
+ 0xfffffff0270bcf28: ldr x9, [x8, #0xd70]
  0xfffffff0270bcf68: b.lo 0xfffffff0270bcf7c
- 0xfffffff0270bcf6c: ldr x10, [x8, #0xd70]
+ 0xfffffff0270bcf34: ldr x10, [x8, #0xd78]
  0xfffffff0270bcfa4: mov x21, x20
- 0xfffffff0270bcfa8: add x8, x8, #0x746
+ 0xfffffff0270bcf70: add x8, x8, #0x74e
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270bd58c` → `0xfffffff0270bd554` (629 → 630 instrs — refs: 'NVMe', '/defaults', 'nvme-iboot-sptm-security')
```diff
  0xfffffff0270bd5f8: cmp w0, #0x1
- 0xfffffff0270bd5fc: b.ne 0xfffffff0270bde50
+ 0xfffffff0270bd5c4: b.ne 0xfffffff0270bde1c
  0xfffffff0270bd644: cmp w0, #0x1
- 0xfffffff0270bd648: b.ne 0xfffffff0270bde68
+ 0xfffffff0270bd610: b.ne 0xfffffff0270bde34
  0xfffffff0270bd668: cmp w0, #0x1
- 0xfffffff0270bd66c: b.ne 0xfffffff0270bde80
+ 0xfffffff0270bd634: b.ne 0xfffffff0270bde4c
  0xfffffff0270bd69c: cset w9, eq
- 0xfffffff0270bd6a0: strb w9, [x8, #0xd79]
+ 0xfffffff0270bd668: strb w9, [x8, #0xd81]
  0xfffffff0270bd6cc: mov w9, #0x1
- 0xfffffff0270bd6d0: strb w9, [x8, #0xd79]
+ 0xfffffff0270bd698: strb w9, [x8, #0xd81]
  0xfffffff0270bd6d8: mov w9, #0x0
- 0xfffffff0270bd6dc: strb w9, [x8, #0xff1]
+ 0xfffffff0270bd6a4: strb w9, [x8, #0xff9]
  0xfffffff0270bd704: ldr x9, [x23, #0x5f8]
- 0xfffffff0270bd708: strb w8, [x9, #0x18]
+ 0xfffffff0270bd6d0: strb w8, [x9, #0x20]
  0xfffffff0270bd734: mov w9, #0x1
- 0xfffffff0270bd738: strb w9, [x8, #0xd78]
+ 0xfffffff0270bd700: strb w9, [x8, #0xd80]
  0xfffffff0270bd758: cmp w0, #0x1
- 0xfffffff0270bd75c: b.ne 0xfffffff0270bde98
+ 0xfffffff0270bd724: b.ne 0xfffffff0270bde64
  0xfffffff0270bd794: ldr x9, [x23, #0x5f8]
- 0xfffffff0270bd798: strb w8, [x9, #0xdc2]
+ 0xfffffff0270bd760: strb w8, [x9, #0xdca]
  0xfffffff0270bd7c0: ldr x9, [x23, #0x5f8]
- 0xfffffff0270bd7c4: strb w8, [x9, #0xff0]
+ 0xfffffff0270bd78c: strb w8, [x9, #0xff8]
  0xfffffff0270bd7e8: cmp w0, #0x1
- 0xfffffff0270bd7ec: b.ne 0xfffffff0270bdeb0
+ 0xfffffff0270bd7b4: b.ne 0xfffffff0270bde7c
  0xfffffff0270bd7f4: cmp w8, #0x3f
- 0xfffffff0270bd7f8: b.ls 0xfffffff0270bdec8
+ 0xfffffff0270bd7c0: b.ls 0xfffffff0270bde94
  0xfffffff0270bd808: cmp x8, #0xa
- 0xfffffff0270bd80c: b.ls 0xfffffff0270bdee0
+ 0xfffffff0270bd7d4: b.ls 0xfffffff0270bdeac
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270e06a4` → `0xfffffff0270e06c4` (221 → 219 instrs — refs: 'sptm_iommus.c', 'iommu_update_page_refcount', '%s(%s:%d) - fte(%p), fte->type(%s), current_iommu(%u)\n')
```diff
  0xfffffff0270e06b8: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270e06bc: cbz x8, 0xfffffff0270e08a4
+ 0xfffffff0270e06dc: cbz x8, 0xfffffff0270e08bc
  0xfffffff0270e06cc: cmp x9, #0x9
- 0xfffffff0270e06d0: b.hs 0xfffffff0270e08ac
+ 0xfffffff0270e06f0: b.hs 0xfffffff0270e08c4
  0xfffffff0270e06e8: ldrb w11, [x8]
- 0xfffffff0270e06ec: tbz w11, #0x0, 0xfffffff0270e09fc
+ 0xfffffff0270e070c: tbz w11, #0x0, 0xfffffff0270e0a14
  0xfffffff0270e06fc: mrs x12, S3_6_C15_C8_0
- 0xfffffff0270e0700: cbz x12, 0xfffffff0270e08bc
+ 0xfffffff0270e0720: cbz x12, 0xfffffff0270e08d4
  0xfffffff0270e0710: cmp x13, #0x9
- 0xfffffff0270e0714: b.hs 0xfffffff0270e08c4
+ 0xfffffff0270e0734: b.hs 0xfffffff0270e08dc
  0xfffffff0270e0730: lsr x12, x13, x12
- 0xfffffff0270e0734: tbz w12, #0x0, 0xfffffff0270e08e0
+ 0xfffffff0270e0754: tbz w12, #0x0, 0xfffffff0270e08f8
  0xfffffff0270e0738: mrs x10, S3_6_C15_C8_0
- 0xfffffff0270e073c: cbz x10, 0xfffffff0270e091c
+ 0xfffffff0270e075c: cbz x10, 0xfffffff0270e0934
  0xfffffff0270e074c: cmp x11, #0x9
- 0xfffffff0270e0750: b.hs 0xfffffff0270e0894
+ 0xfffffff0270e0770: b.hs 0xfffffff0270e08ac
  0xfffffff0270e0760: ldrb w11, [x9, x11]
- 0xfffffff0270e0764: tbz w11, #0x0, 0xfffffff0270e09fc
+ 0xfffffff0270e0784: tbz w11, #0x0, 0xfffffff0270e0a14
  0xfffffff0270e0778: cmp w10, #0x6
- 0xfffffff0270e077c: b.eq 0xfffffff0270e0884
+ 0xfffffff0270e079c: b.eq 0xfffffff0270e089c
  0xfffffff0270e0780: mrs x10, S3_6_C15_C8_0
- 0xfffffff0270e0784: cbz x10, 0xfffffff0270e0924
+ 0xfffffff0270e07a4: cbz x10, 0xfffffff0270e093c
  0xfffffff0270e0794: cmp x11, #0x9
- 0xfffffff0270e0798: b.hs 0xfffffff0270e0894
+ 0xfffffff0270e07b8: b.hs 0xfffffff0270e08ac
  0xfffffff0270e07a8: ldrb w9, [x11]
- 0xfffffff0270e07ac: tbz w9, #0x0, 0xfffffff0270e09fc
+ 0xfffffff0270e07cc: tbz w9, #0x0, 0xfffffff0270e0a14
  0xfffffff0270e07c0: cmp w12, #0x3
- 0xfffffff0270e07c4: b.ne 0xfffffff0270e092c
+ 0xfffffff0270e07e4: b.ne 0xfffffff0270e0944
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270e3540` → `0xfffffff0270e3558` (2132 → 2132 instrs — refs: '/Library/Caches/com.apple.xbs/3454016F-F0CD-411F-B531-A062C4', 'Could not find device tree in handoff region', '!(io_range->flags & HIB_PHYS_RANGE_FLAG_PROHIBITED)')
```diff
  0xfffffff0270e3738: adrp x0, 0xfffffff027015000
- 0xfffffff0270e373c: add x0, x0, #0xd5b
+ 0xfffffff0270e3754: add x0, x0, #0xe96
  0xfffffff0270e53d8: adrp x0, 0xfffffff027015000
- 0xfffffff0270e53dc: add x0, x0, #0xd5b
+ 0xfffffff0270e53f4: add x0, x0, #0xe96
  0xfffffff0270e54f8: adrp x0, 0xfffffff027015000
- 0xfffffff0270e54fc: add x0, x0, #0xd5b
+ 0xfffffff0270e5514: add x0, x0, #0xe96
  0xfffffff0270e5518: adrp x0, 0xfffffff027015000
- 0xfffffff0270e551c: add x0, x0, #0xd5b
+ 0xfffffff0270e5534: add x0, x0, #0xe96
  0xfffffff0270e5530: adrp x0, 0xfffffff027015000
- 0xfffffff0270e5534: add x0, x0, #0xd5b
+ 0xfffffff0270e554c: add x0, x0, #0xe96
  0xfffffff0270e554c: adrp x0, 0xfffffff027015000
- 0xfffffff0270e5550: add x0, x0, #0xd5b
+ 0xfffffff0270e5568: add x0, x0, #0xe96
  0xfffffff0270e556c: adrp x0, 0xfffffff027015000
- 0xfffffff0270e5570: add x0, x0, #0xd5b
+ 0xfffffff0270e5588: add x0, x0, #0xe96
  0xfffffff0270e5584: adrp x0, 0xfffffff027015000
- 0xfffffff0270e5588: add x0, x0, #0xd5b
+ 0xfffffff0270e55a0: add x0, x0, #0xe96
  0xfffffff0270e55a0: adrp x0, 0xfffffff027015000
- 0xfffffff0270e55a4: add x0, x0, #0xd5b
+ 0xfffffff0270e55bc: add x0, x0, #0xe96
  0xfffffff0270e55b8: adrp x0, 0xfffffff027015000
- 0xfffffff0270e55bc: add x0, x0, #0xd5b
+ 0xfffffff0270e55d4: add x0, x0, #0xe96
  0xfffffff0270e55d4: adrp x0, 0xfffffff027015000
- 0xfffffff0270e55d8: add x0, x0, #0xd5b
+ 0xfffffff0270e55f0: add x0, x0, #0xe96
  0xfffffff0270e55ec: adrp x0, 0xfffffff027015000
- 0xfffffff0270e55f0: add x0, x0, #0xd5b
+ 0xfffffff0270e5608: add x0, x0, #0xe96
  0xfffffff0270e5604: adrp x0, 0xfffffff027015000
- 0xfffffff0270e5608: add x0, x0, #0xd5b
+ 0xfffffff0270e5620: add x0, x0, #0xe96
  0xfffffff0270e5620: adrp x0, 0xfffffff027015000
- 0xfffffff0270e5624: add x0, x0, #0xd5b
+ 0xfffffff0270e563c: add x0, x0, #0xe96
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270bd494` → `0xfffffff0270bd45c` (62 → 62 instrs — refs: 'nvme_instance->allowed_functions', 'call', 'nvme.c')
```diff
  0xfffffff0270bd4ac: ldr x9, [x19, #0x5f8]
- 0xfffffff0270bd4b0: ldr w8, [x9, #0x14]
+ 0xfffffff0270bd478: ldr w8, [x9, #0x1c]
  0xfffffff0270bd4b4: tbz w8, #0x0, 0xfffffff0270bd544
- 0xfffffff0270bd4b8: ldr x0, [x9, #0x120]
+ 0xfffffff0270bd480: ldr x0, [x9, #0x128]
  0xfffffff0270bd4c0: ldr x8, [x19, #0x5f8]
- 0xfffffff0270bd4c4: ldr x9, [x8, #0xd50]
+ 0xfffffff0270bd48c: ldr x9, [x8, #0xd58]
  0xfffffff0270bd4d0: str w10, [x9, #0x10c]
- 0xfffffff0270bd4d4: ldr x0, [x8, #0x128]
+ 0xfffffff0270bd49c: ldr x0, [x8, #0x130]
  0xfffffff0270bd4dc: ldr x8, [x19, #0x5f8]
- 0xfffffff0270bd4e0: ldr x8, [x8, #0xd50]
+ 0xfffffff0270bd4a8: ldr x8, [x8, #0xd58]
  0xfffffff0270bd4fc: ldr x8, [x19, #0x5f8]
- 0xfffffff0270bd500: ldrb w9, [x8, #0xd79]
+ 0xfffffff0270bd4c8: ldrb w9, [x8, #0xd81]
  0xfffffff0270bd504: tbz w9, #0x0, 0xfffffff0270bd514
- 0xfffffff0270bd508: ldr w9, [x8, #0x14]
+ 0xfffffff0270bd4d0: ldr w9, [x8, #0x1c]
  0xfffffff0270bd510: b 0xfffffff0270bd530
- 0xfffffff0270bd514: ldrb w9, [x8, #0x18]
+ 0xfffffff0270bd4dc: ldrb w9, [x8, #0x20]
  0xfffffff0270bd524: csel w9, w10, w9, ne
- 0xfffffff0270bd528: ldr w10, [x8, #0x14]
+ 0xfffffff0270bd4f0: ldr w10, [x8, #0x1c]
  0xfffffff0270bd52c: orr w9, w9, w10
- 0xfffffff0270bd530: str w9, [x8, #0x14]
+ 0xfffffff0270bd4f8: str w9, [x8, #0x1c]
  0xfffffff0270bd554: add x8, x8, #0xc28
- 0xfffffff0270bd558: mov w9, #0x272
+ 0xfffffff0270bd520: mov w9, #0x273
```
##### `0xfffffff0270cba78` → `0xfffffff0270cba50` (3364 → 3364 instrs — refs: 'dart-id', 'name', 'dart-sep')
```diff
  0xfffffff0270cde08: add x8, x8, #0x1df
- 0xfffffff0270cde0c: mov w9, #0x1ad5
+ 0xfffffff0270cdde4: mov w9, #0x1adf
  0xfffffff0270cde44: str x8, [sp, #0x20]
- 0xfffffff0270cde48: mov w8, #0x1a20
+ 0xfffffff0270cde20: mov w8, #0x1a2a
  0xfffffff0270cde54: adrp x10, 0xfffffff02700a000
- 0xfffffff0270cde58: add x10, x10, #0xd62
+ 0xfffffff0270cde30: add x10, x10, #0xe45
  0xfffffff0270ce088: adrp x10, 0xfffffff02700a000
- 0xfffffff0270ce08c: add x10, x10, #0xd62
+ 0xfffffff0270ce064: add x10, x10, #0xe45
  0xfffffff0270ce0b8: adrp x10, 0xfffffff02700a000
- 0xfffffff0270ce0bc: add x10, x10, #0xd62
+ 0xfffffff0270ce094: add x10, x10, #0xe45
  0xfffffff0270ce700: adrp x10, 0xfffffff02700a000
- 0xfffffff0270ce704: add x10, x10, #0xd62
+ 0xfffffff0270ce6dc: add x10, x10, #0xe45
  0xfffffff0270ce738: adrp x10, 0xfffffff02700a000
- 0xfffffff0270ce73c: add x10, x10, #0xd62
+ 0xfffffff0270ce714: add x10, x10, #0xe45
  0xfffffff0270ce768: adrp x10, 0xfffffff02700a000
- 0xfffffff0270ce76c: add x10, x10, #0xd62
+ 0xfffffff0270ce744: add x10, x10, #0xe45
  0xfffffff0270ce790: adrp x10, 0xfffffff02700a000
- 0xfffffff0270ce794: add x10, x10, #0xd62
+ 0xfffffff0270ce76c: add x10, x10, #0xe45
  0xfffffff0270ce7bc: adrp x10, 0xfffffff02700a000
- 0xfffffff0270ce7c0: add x10, x10, #0xd62
+ 0xfffffff0270ce798: add x10, x10, #0xe45
  0xfffffff0270ceb2c: adrp x10, 0xfffffff02700a000
- 0xfffffff0270ceb30: add x10, x10, #0xd62
+ 0xfffffff0270ceb08: add x10, x10, #0xe45
```
##### `0xfffffff0270e67b4` → `0xfffffff0270e67cc` (1877 → 1877 instrs — refs: 'key-sptm-ctrr', 'key-xnu-ctrr', 'key-exclave-original')
```diff
  0xfffffff0270e78d0: adrp x0, 0xfffffff027015000
- 0xfffffff0270e78d4: add x0, x0, #0xd5b
+ 0xfffffff0270e78ec: add x0, x0, #0xe96
  0xfffffff0270e7904: adrp x0, 0xfffffff027015000
- 0xfffffff0270e7908: add x0, x0, #0xd5b
+ 0xfffffff0270e7920: add x0, x0, #0xe96
  0xfffffff0270e7948: adrp x0, 0xfffffff027015000
- 0xfffffff0270e794c: add x0, x0, #0xd5b
+ 0xfffffff0270e7964: add x0, x0, #0xe96
  0xfffffff0270e8288: adrp x0, 0xfffffff027015000
- 0xfffffff0270e828c: add x0, x0, #0xd5b
+ 0xfffffff0270e82a4: add x0, x0, #0xe96
  0xfffffff0270e82bc: adrp x0, 0xfffffff027015000
- 0xfffffff0270e82c0: add x0, x0, #0xd5b
+ 0xfffffff0270e82d8: add x0, x0, #0xe96
  0xfffffff0270e82f0: adrp x0, 0xfffffff027015000
- 0xfffffff0270e82f4: add x0, x0, #0xd5b
+ 0xfffffff0270e830c: add x0, x0, #0xe96
  0xfffffff0270e8324: adrp x0, 0xfffffff027015000
- 0xfffffff0270e8328: add x0, x0, #0xd5b
+ 0xfffffff0270e8340: add x0, x0, #0xe96
  0xfffffff0270e8370: adrp x0, 0xfffffff027015000
- 0xfffffff0270e8374: add x0, x0, #0xd5b
+ 0xfffffff0270e838c: add x0, x0, #0xe96
  0xfffffff0270e840c: adrp x0, 0xfffffff027015000
- 0xfffffff0270e8410: add x0, x0, #0xd5b
+ 0xfffffff0270e8428: add x0, x0, #0xe96
  0xfffffff0270e84e8: adrp x0, 0xfffffff027015000
- 0xfffffff0270e84ec: add x0, x0, #0xd5b
+ 0xfffffff0270e8504: add x0, x0, #0xe96
```
##### `0xfffffff0270cabc4` → `0xfffffff0270cab9c` (941 → 941 instrs — refs: '/chosen', 'debug-enabled', 'dart-clock-protection')
```diff
  0xfffffff0270cb8b4: adrp x10, 0xfffffff02700a000
- 0xfffffff0270cb8b8: add x10, x10, #0xd62
+ 0xfffffff0270cb890: add x10, x10, #0xe45
  0xfffffff0270cb8ec: adrp x10, 0xfffffff02700a000
- 0xfffffff0270cb8f0: add x10, x10, #0xd62
+ 0xfffffff0270cb8c8: add x10, x10, #0xe45
  0xfffffff0270cb914: adrp x10, 0xfffffff02700a000
- 0xfffffff0270cb918: add x10, x10, #0xd62
+ 0xfffffff0270cb8f0: add x10, x10, #0xe45
  0xfffffff0270cb93c: adrp x10, 0xfffffff02700a000
- 0xfffffff0270cb940: add x10, x10, #0xd62
+ 0xfffffff0270cb918: add x10, x10, #0xe45
  0xfffffff0270cb964: adrp x10, 0xfffffff02700a000
- 0xfffffff0270cb968: add x10, x10, #0xd62
+ 0xfffffff0270cb940: add x10, x10, #0xe45
  0xfffffff0270cb994: adrp x10, 0xfffffff02700a000
- 0xfffffff0270cb998: add x10, x10, #0xd62
+ 0xfffffff0270cb970: add x10, x10, #0xe45
  0xfffffff0270cb9e0: adrp x10, 0xfffffff02700a000
- 0xfffffff0270cb9e4: add x10, x10, #0xd62
+ 0xfffffff0270cb9bc: add x10, x10, #0xe45
  0xfffffff0270cba08: adrp x10, 0xfffffff02700a000
- 0xfffffff0270cba0c: add x10, x10, #0xd62
+ 0xfffffff0270cb9e4: add x10, x10, #0xe45
  0xfffffff0270cba30: adrp x10, 0xfffffff02700a000
- 0xfffffff0270cba34: add x10, x10, #0xd62
+ 0xfffffff0270cba0c: add x10, x10, #0xe45
```
##### `0xfffffff0270d841c` → `0xfffffff0270d83f4` (3344 → 3344 instrs — refs: '/', '/defaults', 'pmap-io-ranges')
```diff
  0xfffffff0270d9df0: adrp x0, 0xfffffff027007000
- 0xfffffff0270d9df4: add x0, x0, #0x90b
+ 0xfffffff0270d9dcc: add x0, x0, #0x9aa
  0xfffffff0270da29c: adrp x0, 0xfffffff027007000
- 0xfffffff0270da2a0: add x0, x0, #0x90b
+ 0xfffffff0270da278: add x0, x0, #0x9aa
  0xfffffff0270db7b4: adrp x0, 0xfffffff027007000
- 0xfffffff0270db7b8: add x0, x0, #0x90b
+ 0xfffffff0270db790: add x0, x0, #0x9aa
  0xfffffff0270db7d0: adrp x0, 0xfffffff027007000
- 0xfffffff0270db7d4: add x0, x0, #0x90b
+ 0xfffffff0270db7ac: add x0, x0, #0x9aa
  0xfffffff0270db7ec: adrp x0, 0xfffffff027007000
- 0xfffffff0270db7f0: add x0, x0, #0x90b
+ 0xfffffff0270db7c8: add x0, x0, #0x9aa
  0xfffffff0270db840: adrp x0, 0xfffffff027007000
- 0xfffffff0270db844: add x0, x0, #0x90b
+ 0xfffffff0270db81c: add x0, x0, #0x9aa
```
##### `0xfffffff0270de064` → `0xfffffff0270de084` (333 → 333 instrs — refs: 'sptm_types.c', 'refcounts_update_page_op', '%s(%s:%d) - pt_fte(%p), fte(%p), fte->type(%s), old_wx_refcn')
```diff
  0xfffffff0270de230: stp x1, x8, [sp, #0x20]
- 0xfffffff0270de234: mov w8, #0xcec
+ 0xfffffff0270de254: mov w8, #0xd01
  0xfffffff0270de2b8: stp x1, x8, [sp, #0x20]
- 0xfffffff0270de2bc: mov w8, #0xd24
+ 0xfffffff0270de2dc: mov w8, #0xd39
  0xfffffff0270de438: stp x1, x8, [sp, #0x20]
- 0xfffffff0270de43c: mov w8, #0xcc7
+ 0xfffffff0270de45c: mov w8, #0xcdc
  0xfffffff0270de480: stp x1, x8, [sp, #0x20]
- 0xfffffff0270de484: mov w8, #0xd05
+ 0xfffffff0270de4a4: mov w8, #0xd1a
  0xfffffff0270de4c8: stp x0, x1, [sp, #0x18]
- 0xfffffff0270de4cc: mov w8, #0xcd5
+ 0xfffffff0270de4ec: mov w8, #0xcea
  0xfffffff0270de508: stp x0, x1, [sp, #0x18]
- 0xfffffff0270de50c: mov w8, #0xd13
+ 0xfffffff0270de52c: mov w8, #0xd28
```
##### `0xfffffff0270c6080` → `0xfffffff0270c6058` (681 → 681 instrs — refs: 't8110dart_read_dart_reg', '%s: dart %p (%s:%u): Invalid DART instance %u', 'down')
```diff
  0xfffffff0270c68a0: str x8, [sp, #0x20]
- 0xfffffff0270c68a4: mov w8, #0x1a20
+ 0xfffffff0270c687c: mov w8, #0x1a2a
  0xfffffff0270c68b0: adrp x10, 0xfffffff02700a000
- 0xfffffff0270c68b4: add x10, x10, #0xd62
+ 0xfffffff0270c688c: add x10, x10, #0xe45
  0xfffffff0270c6964: adrp x10, 0xfffffff02700a000
- 0xfffffff0270c6968: add x10, x10, #0xd62
+ 0xfffffff0270c6940: add x10, x10, #0xe45
  0xfffffff0270c698c: adrp x10, 0xfffffff02700a000
- 0xfffffff0270c6990: add x10, x10, #0xd62
+ 0xfffffff0270c6968: add x10, x10, #0xe45
  0xfffffff0270c6aec: add x8, x8, #0xdb9
- 0xfffffff0270c6af0: mov w11, #0x17f8
+ 0xfffffff0270c6ac8: mov w11, #0x1802
```
##### `0xfffffff0270e029c` → `0xfffffff0270e02bc` (258 → 258 instrs — refs: 'current_iommu', '%s: Unexpected Dispatch ID %llu', 'sptm_iommus.c')
```diff
  0xfffffff0270e045c: stp x19, x21, [sp, #0x18]
- 0xfffffff0270e0460: mov w8, #0x30f
+ 0xfffffff0270e0480: mov w8, #0x317
  0xfffffff0270e0518: add x8, x8, #0x856
- 0xfffffff0270e051c: mov w9, #0x325
+ 0xfffffff0270e053c: mov w9, #0x32d
  0xfffffff0270e05a0: add x9, x9, #0x856
- 0xfffffff0270e05a4: mov w10, #0x314
+ 0xfffffff0270e05c4: mov w10, #0x31c
  0xfffffff0270e0610: add x8, x8, #0x856
- 0xfffffff0270e0614: mov w9, #0x2ea
+ 0xfffffff0270e0634: mov w9, #0x2f2
  0xfffffff0270e0670: add x8, x8, #0x856
- 0xfffffff0270e0674: mov w9, #0x321
+ 0xfffffff0270e0694: mov w9, #0x329
```
##### `0xfffffff0270c27e4` → `0xfffffff0270c27b0` (281 → 281 instrs — refs: 't8110dart_verify_sid_shadow_config', '%s: dart %p (%s:%u): DART instance %u: TTBR[%u] 0x%08x does ', 'state')
```diff
  0xfffffff0270c29ec: add x8, x8, #0xf18
- 0xfffffff0270c29f0: mov w9, #0x170f
+ 0xfffffff0270c29bc: mov w9, #0x1719
  0xfffffff0270c2aa8: add x8, x8, #0xe22
- 0xfffffff0270c2aac: mov w9, #0x19e9
+ 0xfffffff0270c2a78: mov w9, #0x19f3
  0xfffffff0270c2bc4: add x9, x9, #0xe2a
- 0xfffffff0270c2bc8: mov w11, #0x19f1
+ 0xfffffff0270c2b94: mov w11, #0x19fb
  0xfffffff0270c2c10: add x8, x8, #0xdb9
- 0xfffffff0270c2c14: mov w11, #0x19e4
+ 0xfffffff0270c2be0: mov w11, #0x19ee
```
##### `0xfffffff0270c5d94` → `0xfffffff0270c5d6c` (80 → 80 instrs — refs: 't8110dart_set_ps_wr_dis', '/Library/Caches/com.apple.xbs/3454016F-F0CD-411F-B531-A062C4', '%s: dart %s:%s:%d: Failed to set WR_DIS bit')
```diff
  0xfffffff0270c5e14: adrp x10, 0xfffffff02700a000
- 0xfffffff0270c5e18: add x10, x10, #0xd62
+ 0xfffffff0270c5df0: add x10, x10, #0xe45
  0xfffffff0270c5e64: adrp x10, 0xfffffff02700a000
- 0xfffffff0270c5e68: add x10, x10, #0xd62
+ 0xfffffff0270c5e40: add x10, x10, #0xe45
  0xfffffff0270c5e90: adrp x10, 0xfffffff02700a000
- 0xfffffff0270c5e94: add x10, x10, #0xd62
+ 0xfffffff0270c5e6c: add x10, x10, #0xe45
  0xfffffff0270c5eb8: adrp x10, 0xfffffff02700a000
- 0xfffffff0270c5ebc: add x10, x10, #0xd62
+ 0xfffffff0270c5e94: add x10, x10, #0xe45
```
##### `0xfffffff0270dd9c0` → `0xfffffff0270dd9e0` (284 → 284 instrs — refs: 'table_acquire_if_present', '%s: Incorrect level set in page table FTE', '%s: NULL ptep pointer')
```diff
  0xfffffff0270ddc28: stp x9, x8, [sp, #0x20]
- 0xfffffff0270ddc2c: mov w8, #0xbc9
+ 0xfffffff0270ddc4c: mov w8, #0xbde
  0xfffffff0270ddc6c: stp x21, x8, [sp, #0x18]
- 0xfffffff0270ddc70: mov w8, #0xbd9
+ 0xfffffff0270ddc90: mov w8, #0xbee
  0xfffffff0270ddcf4: stp x8, x9, [sp, #0x20]
- 0xfffffff0270ddcf8: mov w8, #0xb91
+ 0xfffffff0270ddd18: mov w8, #0xba6
  0xfffffff0270dddc4: stp x8, x19, [sp, #0x18]
- 0xfffffff0270dddc8: mov w9, #0xbb5
+ 0xfffffff0270ddde8: mov w9, #0xbca
```
##### `0xfffffff0270b75c8` → `0xfffffff0270b76f4` (67 → 67 instrs — refs: 'chosen/hibernation', '/Library/Caches/com.apple.xbs/3454016F-F0CD-411F-B531-A062C4', 'chosen/hibernation node not found in DT for key')
```diff
  0xfffffff0270b7610: adrp x0, 0xfffffff027007000
- 0xfffffff0270b7614: add x0, x0, #0x90b
+ 0xfffffff0270b7740: add x0, x0, #0x9aa
  0xfffffff0270b7670: adrp x0, 0xfffffff027007000
- 0xfffffff0270b7674: add x0, x0, #0x90b
+ 0xfffffff0270b77a0: add x0, x0, #0x9aa
  0xfffffff0270b7698: adrp x0, 0xfffffff027007000
- 0xfffffff0270b769c: add x0, x0, #0x90b
+ 0xfffffff0270b77c8: add x0, x0, #0x9aa
```
##### `0xfffffff0270bc5b0` → `0xfffffff0270bc578` (72 → 72 instrs — refs: 'nvme_instance->allowed_functions', 'call', 'nvme.c')
```diff
  0xfffffff0270bc5c4: ldr x8, [x8, #0x5f8]
- 0xfffffff0270bc5c8: ldr w9, [x8, #0x14]
+ 0xfffffff0270bc590: ldr w9, [x8, #0x1c]
  0xfffffff0270bc5d8: b.ne 0xfffffff0270bc64c
- 0xfffffff0270bc5dc: ldrb w8, [x8, #0x18]
+ 0xfffffff0270bc5a4: ldrb w8, [x8, #0x20]
  0xfffffff0270bc618: add x8, x8, #0xc28
- 0xfffffff0270bc61c: mov w9, #0x272
+ 0xfffffff0270bc5e4: mov w9, #0x273
```
##### `0xfffffff0270c173c` → `0xfffffff0270c1708` (157 → 157 instrs — refs: 't8110dart_write_dart_reg', '%s: dart %p (%s:%u): Invalid DART instance %u', 'dart_id')
```diff
  0xfffffff0270c18b4: add x9, x9, #0xe22
- 0xfffffff0270c18b8: mov w10, #0x1890
+ 0xfffffff0270c1884: mov w10, #0x189a
  0xfffffff0270c1900: add x9, x9, #0xe22
- 0xfffffff0270c1904: mov w10, #0x1895
+ 0xfffffff0270c18d0: mov w10, #0x189f
  0xfffffff0270c1978: add x9, x9, #0xdb9
- 0xfffffff0270c197c: mov w11, #0x188d
+ 0xfffffff0270c1948: mov w11, #0x1897
```
##### `0xfffffff0270c2d38` → `0xfffffff0270c2d04` (252 → 252 instrs — refs: 't8110dart_write_dart_reg', 't8110dart_read_dart_reg', '%s: dart %p (%s:%u): Invalid DART instance %u')
```diff
  0xfffffff0270c2f80: add x9, x9, #0xe22
- 0xfffffff0270c2f84: mov w10, #0x19c8
+ 0xfffffff0270c2f50: mov w10, #0x19d2
  0xfffffff0270c307c: add x8, x8, #0xe2a
- 0xfffffff0270c3080: mov w11, #0x19d0
+ 0xfffffff0270c304c: mov w11, #0x19da
  0xfffffff0270c30f0: add x8, x8, #0xdb9
- 0xfffffff0270c30f4: mov w11, #0x19c3
+ 0xfffffff0270c30c0: mov w11, #0x19cd
```
##### `0xfffffff0270cf0d8` → `0xfffffff0270cf0b0` (720 → 720 instrs — refs: 'apf-bypass', '%s-%d', 'vm-base')
```diff
  0xfffffff0270cf904: adrp x10, 0xfffffff02700a000
- 0xfffffff0270cf908: add x10, x10, #0xd62
+ 0xfffffff0270cf8e0: add x10, x10, #0xe45
  0xfffffff0270cfa94: add x8, x8, #0x1df
- 0xfffffff0270cfa98: mov w9, #0x1ac9
+ 0xfffffff0270cfa70: mov w9, #0x1ad3
  0xfffffff0270cfb34: add x8, x8, #0x1df
- 0xfffffff0270cfb38: mov w9, #0x1ad5
+ 0xfffffff0270cfb10: mov w9, #0x1adf
```
##### `0xfffffff0270dd020` → `0xfffffff0270dd040` (262 → 262 instrs — refs: 'sptm_types.c', 'shared_region_alloc', '%s(%s:%d)')
```diff
  0xfffffff0270dd1f8: retab
- 0xfffffff0270dd1fc: mov w8, #0xdcb
+ 0xfffffff0270dd21c: mov w8, #0xde0
  0xfffffff0270dd318: add x9, x9, #0xe50
- 0xfffffff0270dd31c: mov w10, #0xf7c
+ 0xfffffff0270dd33c: mov w10, #0xf91
  0xfffffff0270dd3b4: stp x8, x9, [sp, #0x20]
- 0xfffffff0270dd3b8: mov w8, #0xedc
+ 0xfffffff0270dd3d8: mov w8, #0xef1
```
##### `0xfffffff0270dfa18` → `0xfffffff0270dfa38` (145 → 145 instrs — refs: 'paddr', 'fte->iommu_page.iommu_id', 'iommu_id')
```diff
  0xfffffff0270dfab4: add x9, x9, #0x87e
- 0xfffffff0270dfab8: mov w10, #0x281
+ 0xfffffff0270dfad8: mov w10, #0x289
  0xfffffff0270dfb6c: stp x8, x9, [sp, #0x18]
- 0xfffffff0270dfb70: mov w9, #0x278
+ 0xfffffff0270dfb90: mov w9, #0x280
  0xfffffff0270dfc08: add x9, x9, #0x870
- 0xfffffff0270dfc0c: mov w10, #0x28b
+ 0xfffffff0270dfc2c: mov w10, #0x293
```
##### `0xfffffff0270e0d20` → `0xfffffff0270e0d38` (132 → 132 instrs — refs: 'XNU_CPUTRACE_VA_BUFFER', 'iommu_set_page_pinned_state', '%s: Only CPUTrace is allowed to call %s() with type %u - %s/')
```diff
  0xfffffff0270e0e30: stp x0, x9, [sp, #0x18]
- 0xfffffff0270e0e34: mov w8, #0xead
+ 0xfffffff0270e0e4c: mov w8, #0xec2
  0xfffffff0270e0eb4: stp x0, x9, [sp, #0x18]
- 0xfffffff0270e0eb8: mov w8, #0xe92
+ 0xfffffff0270e0ed0: mov w8, #0xea7
  0xfffffff0270e0ef4: stp x0, x9, [sp, #0x18]
- 0xfffffff0270e0ef8: mov w8, #0xe9e
+ 0xfffffff0270e0f10: mov w8, #0xeb3
```
##### `0xfffffff0270e307c` → `0xfffffff0270e3094` (23 → 23 instrs)
```diff
  0xfffffff0270e3094: mov x1, #0x0
- 0xfffffff0270e3098: adr x30, 0xfffffff0270e30a0
+ 0xfffffff0270e30b0: adr x30, 0xfffffff0270e30b8
  0xfffffff0270e30ac: mov x1, #0x0
- 0xfffffff0270e30b0: adr x30, 0xfffffff0270e30b8
+ 0xfffffff0270e30c8: adr x30, 0xfffffff0270e30d0
  0xfffffff0270e30c8: mov x1, #0x0
- 0xfffffff0270e30cc: adr x30, 0xfffffff0270e30d4
+ 0xfffffff0270e30e4: adr x30, 0xfffffff0270e30ec
```
##### `0xfffffff0270ab9e0` → `0xfffffff0270ab9e0` (165 → 165 instrs — refs: 'uat_instance->mode', 'info_type', 'uat_validation.c')
```diff
  0xfffffff0270abb0c: add x8, x8, #0x790
- 0xfffffff0270abb10: mov w9, #0xee0
+ 0xfffffff0270abb10: mov w9, #0xeeb
  0xfffffff0270abc1c: add x8, x8, #0x790
- 0xfffffff0270abc20: mov w9, #0xee7
+ 0xfffffff0270abc20: mov w9, #0xef2
```
##### `0xfffffff0270b8284` → `0xfffffff0270b83b0` (378 → 378 instrs — refs: '/Library/Caches/com.apple.xbs/3454016F-F0CD-411F-B531-A062C4', 'key is all-zero', 'key not found in DT')
```diff
  0xfffffff0270b82e4: adrp x0, 0xfffffff027007000
- 0xfffffff0270b82e8: add x0, x0, #0x90b
+ 0xfffffff0270b8414: add x0, x0, #0x9aa
  0xfffffff0270b8854: adrp x0, 0xfffffff027007000
- 0xfffffff0270b8858: add x0, x0, #0x90b
+ 0xfffffff0270b8984: add x0, x0, #0x9aa
```
##### `0xfffffff0270c169c` → `0xfffffff0270c1668` (40 → 40 instrs — refs: 'state', 't8110dart_write_dart_reg', '/Library/Caches/com.apple.xbs/3454016F-F0CD-411F-B531-A062C4')
```diff
  0xfffffff0270c16e4: add x11, x8, #0xf18
- 0xfffffff0270c16e8: mov w8, #0x1a2c
+ 0xfffffff0270c16b4: mov w8, #0x1a36
  0xfffffff0270c16f4: adrp x10, 0xfffffff02700a000
- 0xfffffff0270c16f8: add x10, x10, #0xd62
+ 0xfffffff0270c16c4: add x10, x10, #0xe45
```
</details>

#### Added Functions (1)

| New VA | Instrs | Referenced Strings |
| :--- | ---: | :--- |
| `0xfffffff0270bc334` | `145` | `nvme_instance->allowed_functions`, `call`, `nvme.c`, `validate_nvme_call_allowed`, +12 more |
