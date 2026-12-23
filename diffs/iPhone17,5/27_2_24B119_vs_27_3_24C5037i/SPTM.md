# SPTM High-Level Diff: 27.2 (24B119) → 27.3 beta (24C5037i)

| Property | Old | New |
| :--- | :--- | :--- |
| **Binary Name** | `sptm.t8140.release` | `sptm.t8140.release` |
| **UUID** | `327B8EB7-66FE-3069-A4D8-52CE0D60E638` | `38484A60-B010-3C21-8D73-52C2D07D7F77` |
| **File Size** | `1,212,448` B | `1,212,448` B |
| **Semantic Strings** | `2555` | `2562` (+9 / -2) |

## Segment & Section Deltas

| Section | Old Size | New Size | Delta |
| :--- | ---: | ---: | ---: |
| `__TEXT.__cstring` | `0x15bf1` (89073) | `0x15cdb` (89307) | `+234` |
| `__TEXT.__const` | `0xa74` (2676) | `0xa74` (2676) | `0` |
| `__TEXT.__binname` | `0x40` (64) | `0x40` (64) | `0` |
| `__TEXT.__chain_starts` | `0x14` (20) | `0x14` (20) | `0` |
| `__DATA_CONST.__const` | `0x7c00` (31744) | `0x7c00` (31744) | `0` |
| `__LATE_CONST.__late_const` | `0x70870` (460912) | `0x70880` (460928) | `+16` |
| `__TEXT_EXEC.__text` | `0x60d78` (396664) | `0x611c4` (397764) | `+1100` |
| `__TEXT_EXEC.__exc` | `0x2000` (8192) | `0x2000` (8192) | `0` |
| `__LAST.__pinst` | `0xc` (12) | `0xc` (12) | `0` |
| `__DATA.__data` | `0xf` (15) | `0xf` (15) | `0` |
| `__DATA.__auth_ptr` | `0x18` (24) | `0x18` (24) | `0` |
| `__DATA.__bss` | `0x60a8` (24744) | `0x60a8` (24744) | `0` |
| `__DATA.__common` | `0x8a88` (35464) | `0x8a88` (35464) | `0` |
| `__BOOTDATA.__data` | `0x18000` (98304) | `0x18000` (98304) | `0` |

## Categorized String & Security-Boundary Deltas

#### DART / IOMMU / UAT / SART (+0 / -1)

```diff
- %s: dart %p (%s:%u): SID %u leaf page table flags present in level %hhu page table entry %#zx: 0x%016llx
```

#### Dispatch / Retype / Locking (+6 / -0)

```diff
+ %s(%s:%d) - papt_start(%#llx), num_mappings(%u), flags(%#x)

+ SPTM_FUNCTIONID_REMAP_REGION_RNX
+ sptm_prepare_region_for_remapping
+ sptm_remap_region_rnx
+ target_papt.num_mappings
+ target_papt.start
```

#### Other (+3 / -1)

```diff
+ %s: (range %s): no primary range found for requested alias at phys %p, size %u
+ %s: (range %s): reserved VA range must not have a physical address
+ SPTM-820.60.12|2026-10-24:01:08:56.464194|
- SPTM-820.40.24|2026-10-03:14:50:35.671934|
```

### __TEXT_EXEC.__text Function Diff

- **Functions**: `589` → `591` (`identical=457`, `changed=132`, `added=2`, `removed=0`)

#### Changed Functions

| Old VA | New VA | Instrs (Old → New) | Changed Ops | Referenced Strings |
| :--- | :--- | :---: | ---: | :--- |
| `0xfffffff0270b2960` | `0xfffffff0270b2960` | `271 → 146` | `70` | `sptm_slide_region`, `%s: Number of supported PAPT ranges has been exhausted`, `target_papt.num_mappings`, `target_papt.start`, +12 more |
| `0xfffffff0270f1c84` | `0xfffffff0270f20bc` | `320 → 325` | `33` | `supported_geometries[stage]`, `stage`, `attr_idx`, `sptm_validation.h`, +23 more |
| `0xfffffff0270d7e5c` | `0xfffffff0270d8004` | `79 → 235` | `26` | `bootstrap_stage_enforce_before`, `%s: Unexpected bootstrap stages reached. Expected: %p, Actual: %…`, `bootstrap_register_papt_range`, `%s: (range %s): Invalid bootstrap type %u`, +6 more |
| `0xfffffff0270d3aa4` | `0xfffffff0270d3c9c` | `288 → 268` | `17` | `t8110dart_validate_carveout_table`, `%s: dart %p (%s:%u): SID %u level %hhu table PA %#llx falls outs…`, `t8110dart_carveout_phys_to_papt`, `%s: dart %p (%s:%u): Unable to convert secure carveout physical …`, +4 more |
| `0xfffffff0270cd5e4` | `0xfffffff0270cd7b8` | `705 → 714` | `16` | `target_level`, `level`, `tte->raw`, `t8110dart.c`, +28 more |
| `0xfffffff0270b4aa8` | `0xfffffff0270b4be8` | `699 → 708` | `15` | `/cpus`, `die-id`, `CTRR-C`, `validate_ctXr_region_bounds`, +25 more |
| `0xfffffff0270cb824` | `0xfffffff0270cb988` | `1067 → 1067` | `14` | `addr`, `t8110dart.c`, `t8110dart_addr_to_te_phy`, `%s(%s:%d) - %s(%#llx)\n`, +44 more |
| `0xfffffff0270cc8d0` | `0xfffffff0270cca34` | `572 → 600` | `14` | `target_level`, `level`, `ttes[level]->raw`, `t8110dart.c`, +23 more |
| `0xfffffff0270ce868` | `0xfffffff0270cea60` | `943 → 943` | `14` | `/chosen`, `debug-enabled`, `dart-clock-protection`, `dart-ps-wr-dis-entries`, +19 more |
| `0xfffffff0270cf724` | `0xfffffff0270cf91c` | `3378 → 3378` | `14` | `dart-id`, `name`, `dart-sep`, `txm-secure-channel-base`, +167 more |
| `0xfffffff0270dc2bc` | `0xfffffff0270dc6d4` | `3481 → 3481` | `14` | `/`, `/defaults`, `pmap-io-ranges`, `dynamic iboot`, +97 more |
| `0xfffffff0270e1514` | `0xfffffff0270e192c` | `259 → 265` | `14` | `sptm_types.c`, `shared_region_alloc`, `%s(%s:%d)`, `supported_geometries[stage]`, +19 more |
| `0xfffffff0270e847c` | `0xfffffff0270e88b0` | `1773 → 1773` | `14` | `/Library/Caches/com.apple.xbs/0BB8184F-FCFF-4AB5-BDF3-6B30F4979E…`, `Could not find device tree in handoff region`, `!(io_range->flags & HIB_PHYS_RANGE_FLAG_PROHIBITED)`, `chosen/memory-map`, +54 more |
| `0xfffffff0270ed5ac` | `0xfffffff0270ed9e0` | `248 → 249` | `14` | `result.status == 0`, `(src != NULL) && (wkdm_scratch != NULL)`, `compressed_size > 0`, `!is_immutable(dst_paddr)`, +10 more |
| `0xfffffff0270c79a4` | `0xfffffff0270c7b08` | `1742 → 1742` | `12` | `state->power_state`, `dart_id`, `t8110dart.c`, `sptm_t8110dart_powerup`, +65 more |
| `0xfffffff0270ba320` | `0xfffffff0270ba484` | `807 → 807` | `10` | `frame_release`, `%s: rw_guard_release_shared: %p`, `sptm_hibentry.c`, `sptm_hib_begin`, +29 more |
| `0xfffffff0270c9a58` | `0xfffffff0270c9bbc` | `839 → 839` | `10` | `t8110dart_read_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `down`, `sptm_t8110dart_disable_clock_protection`, +38 more |
| `0xfffffff0270efde8` | `0xfffffff0270f0220` | `288 → 288` | `10` | `sptm_last_phys`, `sptm_first_phys`, `user_root_pt`, `sptm_validation.h`, +13 more |
| `0xfffffff0270eb200` | `0xfffffff0270eb634` | `2283 → 2283` | `9` | `key-sptm-ctrr`, `key-xnu-ctrr`, `key-exclave-original`, `key-exclave`, +37 more |
| `0xfffffff0270c95dc` | `0xfffffff0270c9740` | `97 → 97` | `8` | `t8110dart_set_ps_wr_dis`, `/Library/Caches/com.apple.xbs/0BB8184F-FCFF-4AB5-BDF3-6B30F4979E…`, `%s: dart %s:%s:%d: Failed to set WR_DIS bit`, `dart_ps_wr_dis_map`, +6 more |
| `0xfffffff0270d85ec` | `0xfffffff0270d8a04` | `3794 → 3794` | `8` | `/chosen`, `dram-base`, `dram-size`, `SPTM Boot Pages`, +69 more |
| `0xfffffff0270ca774` | `0xfffffff0270ca8d8` | `540 → 540` | `7` | `pte->raw`, `cur_dva`, `sid`, `dart_id`, +24 more |
| `0xfffffff0270a3910` | `0xfffffff0270a3910` | `32 → 36` | `6` | — |
| `0xfffffff0270bec80` | `0xfffffff0270bede4` | `472 → 472` | `6` | `addr`, `nvme_validation.h`, `validate_nvme_page`, `%s(%s:%d) - %s(%#llx)\n`, +29 more |
| `0xfffffff0270f2d70` | `0xfffffff0270f31bc` | `178 → 178` | `6` | `SPTM_KERNEL_ROOT_TABLE`, `max_page_count`, `page_count`, `sptm_validation.h`, +12 more |
| `0xfffffff0270cd1c0` | `0xfffffff0270cd394` | `265 → 265` | `5` | `t8110dart_verify_sid_config`, `%s: dart %p (%s:%u): DART instance %u: SID_CONFIG[%u] 0x%08x doe…`, `t8110dart_write_dart_reg`, `pio_write_verify_llc_err_inf_nrec`, +19 more |
| `0xfffffff0270c5918` | `0xfffffff0270c5a7c` | `305 → 305` | `4` | `state`, `t8110dart.c`, `t8110dart_enable_translation`, `%s(%s:%d) - %s(%#llx)\n`, +20 more |
| `0xfffffff0270cb3b0` | `0xfffffff0270cb514` | `249 → 249` | `4` | `t8110dart_invalidate_tlb_by_dva`, `state`, `t8110dart_invalidate_tlb`, `/Library/Caches/com.apple.xbs/0BB8184F-FCFF-4AB5-BDF3-6B30F4979E…`, +13 more |
| `0xfffffff0270d2dbc` | `0xfffffff0270d2fb4` | `720 → 720` | `4` | `apf-bypass`, `%s-%d`, `vm-base`, `vm-size`, +33 more |
| `0xfffffff0270e71d0` | `0xfffffff0270e7600` | `186 → 186` | `4` | `dispatch.c`, `sptm_dispatch`, `%s(%s:%d) - caller_domain(%s), domain(%s), table(%s), endpoint_i…`, `64`, +7 more |
| `0xfffffff0270ef8c0` | `0xfffffff0270efcf8` | `136 → 136` | `4` | `sptm_last_phys`, `sptm_first_phys`, `root_pt`, `sptm_validation.h`, +7 more |
| `0xfffffff0270efae0` | `0xfffffff0270eff18` | `157 → 157` | `4` | `SPTM_KERNEL_ROOT_TABLE`, `sptm_validation.h`, `validate_aligned_vaddr`, `%s(%s:%d) - root_pt_fte(%p), root_pt_fte->type(%s), aligned_vadd…`, +7 more |
| `0xfffffff0270f0268` | `0xfffffff0270f06a0` | `105 → 105` | `4` | `shared_root_pt`, `sptm_validation.h`, `acquire_shared_root_pt`, `%s(%s:%d) - %s(%#llx)\n`, +6 more |
| `0xfffffff0270f040c` | `0xfffffff0270f0844` | `734 → 734` | `4` | `crt_mapcnt_inc`, `release_shared_root_pt`, `release_root_pt`, `cpu_root_table_tsd`, +40 more |
| `0xfffffff0270f2184` | `0xfffffff0270f25d0` | `106 → 106` | `4` | `surt_frame`, `sptm_validation.h`, `acquire_surt_frame`, `%s(%s:%d) - %s(%#llx)\n`, +6 more |
| `0xfffffff0270f6b5c` | `0xfffffff0270f6fa8` | `105 → 105` | `4` | `stage2_root_pt`, `sptm_validation.h`, `acquire_stage2_root_pt`, `%s(%s:%d) - %s(%#llx)\n`, +6 more |
| `0xfffffff0270b6df4` | `0xfffffff0270b6f58` | `214 → 214` | `3` | `cputrace_va_get_stream_base`, `%s: assert '!(size_limit >> PROD_TRC_STRM_BASE_VALID_BASE)' fail…`, `cputrace_mode_bits()`, `cputrace.c`, +16 more |
| `0xfffffff0270b84d0` | `0xfffffff0270b8634` | `67 → 67` | `3` | `chosen/hibernation`, `/Library/Caches/com.apple.xbs/0BB8184F-FCFF-4AB5-BDF3-6B30F4979E…`, `chosen/hibernation node not found in DT for key`, `key has unexpected size`, +2 more |
| `0xfffffff0270c44b8` | `0xfffffff0270c461c` | `196 → 196` | `3` | `t8110dart_write_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `pio_write_verify_llc_err_inf_nrec`, `%s: Nonrecoverable PIO error detected: vaddr: %p, value: 0x%016l…`, +13 more |
| `0xfffffff0270c5ecc` | `0xfffffff0270c6030` | `279 → 279` | `3` | `t8110dart_read_dart_reg`, `t8110dart_write_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `pio_write_verify_llc_err_inf_nrec`, +17 more |
| `0xfffffff0270c9760` | `0xfffffff0270c98c4` | `64 → 64` | `3` | `state`, `t8110dart_write_gapf_reg`, `%s: dart %p (%s:%u): Invalid GAPF instance %u`, `state->gapfs[instance].register_base`, +5 more |
| `0xfffffff0270cafe4` | `0xfffffff0270cb148` | `243 → 243` | `3` | `level`, `tte->raw`, `t8110dart.c`, `t8110dart_walk_tables`, +7 more |
| `0xfffffff0270e3524` | `0xfffffff0270e3954` | `153 → 153` | `3` | `XNU_IO`, `io_range_tsd`, `%s: Type (%s) class of FTE (%p) does not match the type class of…` |
| `0xfffffff0270e64f8` | `0xfffffff0270e6928` | `197 → 197` | `3` | `table_id`, `sptm_validation.h`, `validate_sptm_dispatch_table_id`, `%s(%s:%d) - %s(%#llx)\n`, +12 more |
| `0xfffffff0270e6a3c` | `0xfffffff0270e6e6c` | `371 → 371` | `3` | `dispatch.c`, `dispatch_state_machine`, `%s(%s:%d) - txm_stack(%#llx), phys_type(%u), domain(%s), table(%…`, `INVALID_DISPATCH_STATE`, +20 more |
| `0xfffffff0270e74b8` | `0xfffffff0270e78e8` | `106 → 106` | `3` | `dispatch.c`, `dispatch_cmd_call_from_xnu_handler`, `%s(%s:%d) - caller_domain(%s), domain_id(%u), table(%s), endpoin…`, `SPTM_DISPATCH_TABLE_XNU_BOOTSTRAP`, +2 more |
| `0xfffffff0270e7c28` | `0xfffffff0270e805c` | `178 → 178` | `3` | `get_callee_state`, `%s: [SPTM Dispatch] Invalid hop count in get_callee_state. hop_c…`, `dispatch_cmd_handler`, `%s: Invalid calling_exec_mode %u`, +4 more |
| `0xfffffff0270e7f20` | `0xfffffff0270e8354` | `23 → 23` | `3` | — |
| `0xfffffff0270eed20` | `0xfffffff0270ef158` | `744 → 744` | `3` | `page_paddr`, `sptm.c`, `sptm_map_page`, `%s(%s:%d) - %s(%#llx)\n`, +30 more |
| `0xfffffff0270f7864` | `0xfffffff0270f7cb0` | `157 → 157` | `3` | `jop_key`, `discriminator`, `key`, `value`, +15 more |
| `0xfffffff0270f7bf4` | `0xfffffff0270f8040` | `232 → 232` | `3` | `XNU_DEFAULT`, `sptm_guest_dispatch`, `%s: per-cpu last_avncr_paddr already set (%llx)`, `sptm.c`, +15 more |
| `0xfffffff0270ac64c` | `0xfffffff0270ac64c` | `317 → 317` | `2` | `uat_dekkerlock_lock`, `%s: UAT Dekker lock acquisition timed out after %llu ns (spun fo…`, `uat_dekker_gate_lock`, `%s: UAT Dekker gate acquisition timed out after %llu ns (spun fo…`, +16 more |
| `0xfffffff0270b2e68` | `0xfffffff0270b2fa8` | `70 → 70` | `2` | `sptm_cpu_id`, `sptm_init.c`, `sptm_output_area`, `%s(%s:%d) - %s(%#llx)\n`, +4 more |
| `0xfffffff0270b2f80` | `0xfffffff0270b30c0` | `1670 → 1670` | `2` | `random-seed`, `cl4-entropy`, `/chosen`, `kernel-ctrr-to-be-enabled`, +85 more |
| `0xfffffff0270b918c` | `0xfffffff0270b92f0` | `378 → 378` | `2` | `/Library/Caches/com.apple.xbs/0BB8184F-FCFF-4AB5-BDF3-6B30F4979E…`, `key is all-zero`, `key not found in DT`, `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…` |
| `0xfffffff0270bbe48` | `0xfffffff0270bbfac` | `184 → 184` | `2` | `sptm_hib_finalize_image`, `%s: Finalizing the image but the SHA context is not set correctl…`, `sptm_last_phys`, `sptm_first_phys`, +15 more |
| `0xfffffff0270c2cb0` | `0xfffffff0270c2e14` | `252 → 252` | `2` | `sart_bootstrap_register_bootloader_mappings`, `%s: Invalid bootloader mapping covers managed memory %llx`, `sart_read_reg`, `%s: Invalid SART offset %x`, +16 more |
| `0xfffffff0270c3760` | `0xfffffff0270c38c4` | `59 → 59` | `2` | `state`, `t8110dart_write_dart_reg`, `/Library/Caches/com.apple.xbs/0BB8184F-FCFF-4AB5-BDF3-6B30F4979E…`, `%s: dart %s:%s:%d: %s == NULL`, +4 more |
| `0xfffffff0270c4208` | `0xfffffff0270c436c` | `147 → 147` | `2` | `t8110dart_read_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `state`, `t8110dart_poll`, +6 more |
| `0xfffffff0270c47c8` | `0xfffffff0270c492c` | `164 → 164` | `2` | `t8110dart_write_smmu_reg`, `%s: dart %p (%s:%u): Invalid SMMU instance %u`, `pio_write_verify_llc_err_inf_nrec`, `%s: Nonrecoverable PIO error detected: vaddr: %p, value: 0x%016l…`, +10 more |
| … | … | … | … | _72 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 132)</i></summary>

##### `0xfffffff0270b2960` → `0xfffffff0270b2960` (271 → 146 instrs — refs: 'sptm_slide_region', '%s: Number of supported PAPT ranges has been exhausted', 'target_papt.num_mappings')
```diff
  0xfffffff0270b2960: pacibsp
- 0xfffffff0270b2964: sub sp, sp, #0x90
- 0xfffffff0270b2968: stp x26, x25, [sp, #0x40]
- 0xfffffff0270b296c: stp x24, x23, [sp, #0x50]
- 0xfffffff0270b2970: stp x22, x21, [sp, #0x60]
- 0xfffffff0270b2974: stp x20, x19, [sp, #0x70]
- 0xfffffff0270b2978: stp x29, x30, [sp, #0x80]
- 0xfffffff0270b297c: add x29, sp, #0x80
- 0xfffffff0270b2980: adrp x8, 0xfffffff02710a000
- 0xfffffff0270b2984: add x8, x8, #0x140
- 0xfffffff0270b2988: ldapr x9, [x8]
- 0xfffffff0270b298c: tbnz w9, #0x11, 0xfffffff0270b2be8
- 0xfffffff0270b2990: mov x20, x1
- 0xfffffff0270b2994: mov x19, x0
- 0xfffffff0270b2998: cbz w20, 0xfffffff0270b2c0c
- 0xfffffff0270b299c: adrp x8, 0xfffffff027091000
- 0xfffffff0270b29a0: ldr x10, [x8, #0x48]
+ 0xfffffff0270b2964: sub sp, sp, #0xa0
+ 0xfffffff0270b2968: stp x24, x23, [sp, #0x60]
+ 0xfffffff0270b296c: stp x22, x21, [sp, #0x70]
+ 0xfffffff0270b2970: stp x20, x19, [sp, #0x80]
+ 0xfffffff0270b2974: stp x29, x30, [sp, #0x90]
+ 0xfffffff0270b2978: add x29, sp, #0x90
+ 0xfffffff0270b297c: mov x2, x1
+ 0xfffffff0270b2980: mov x1, x0
+ 0xfffffff0270b2984: movi.2d v0, #0000000000000000
+ 0xfffffff0270b2988: stp q0, q0, [sp, #0x40]
+ 0xfffffff0270b298c: add x0, sp, #0x40
+ 0xfffffff0270b2990: mov w3, #0x37
+ 0xfffffff0270b2994: bl 0xfffffff0270b2ba8
+ 0xfffffff0270b2998: ldp x20, x22, [sp, #0x40]
+ 0xfffffff0270b299c: sub x8, x22, x20
+ 0xfffffff0270b29a0: adrp x9, 0xfffffff027091000
+ 0xfffffff0270b29a4: ldr x9, [x9, #0x518]
  0xfffffff0270b29a4: adrp x21, 0xfffffff027105000
- 0xfffffff0270b29a8: ldr x9, [x21, #0xf80]
- 0xfffffff0270b29ac: mov w8, w20
- 0xfffffff0270b29b0: cmp x19, x10
- 0xfffffff0270b29b4: ccmp x19, x9, #0x2, hs
- 0xfffffff0270b29b8: b.hs 0xfffffff0270b2c2c
- 0xfffffff0270b29bc: lsl x22, x8, #14
- 0xfffffff0270b29c0: adds x23, x19, x22
- 0xfffffff0270b29c4: b.hs 0xfffffff0270b2c4c
- 0xfffffff0270b29c8: sub x11, x23, #0x1
- 0xfffffff0270b29cc: cmp x11, x10
- 0xfffffff0270b29d0: ccmp x11, x9, #0x2, hs
- 0xfffffff0270b29d4: b.hs 0xfffffff0270b2c6c
- 0xfffffff0270b29d8: sub w10, w20, #0x40, lsl #12
- 0xfffffff0270b29dc: cmn w10, #0x40, lsl #12
- 0xfffffff0270b29e0: b.ls 0xfffffff0270b2cb0
- 0xfffffff0270b29e4: tst x19, #0x3fff
- 0xfffffff0270b29e8: b.ne 0xfffffff0270b2cf8
- 0xfffffff0270b29ec: sub x10, x23, x19
- 0xfffffff0270b29f0: adrp x11, 0xfffffff027091000
- 0xfffffff0270b29f4: ldr x11, [x11, #0x508]
- 0xfffffff0270b29f8: sub x9, x11, x9
- 0xfffffff0270b29fc: cmp x10, x9
- 0xfffffff0270b2a00: b.hs 0xfffffff0270b2d18
- 0xfffffff0270b2a04: adrp x24, 0xfffffff027105000
- 0xfffffff0270b2a08: ldr w9, [x24, #0x2f0]
- 0xfffffff0270b2a0c: cbz w9, 0xfffffff0270b2d7c
- 0xfffffff0270b2a10: mov x10, #0x0
- 0xfffffff0270b2a14: mov x26, #0x0
- 0xfffffff0270b2a18: adrp x25, 0xfffffff027105000
- 0xfffffff0270b2a1c: add x25, x25, #0x2f8
- 0xfffffff0270b2a20: b 0xfffffff0270b2a30
- 0xfffffff0270b2a24: add x10, x10, #0x1
- 0xfffffff0270b2a28: subs x9, x9, #0x1
- 0xfffffff0270b2a2c: b.eq 0xfffffff0270b2a68
- 0xfffffff0270b2a30: add x12, x10, x10, lsl #2
- 0xfffffff0270b2a34: add x11, x25, x12, lsl #3
- 0xfffffff0270b2a38: eor x16, x25, x11
- 0xfffffff0270b2a3c: tst x16, #0xffc0000000000000
- 0xfffffff0270b2a40: b.eq 0xfffffff0270b2a48
- 0xfffffff0270b2a44: movk x11, #0xc8a2, lsl #48
- 0xfffffff0270b2a48: ldr x12, [x11, #0x18]
- 0xfffffff0270b2a4c: cmp x19, x12
- 0xfffffff0270b2a50: b.lo 0xfffffff0270b2a24
- 0xfffffff0270b2a54: ldr w13, [x11, #0x20]
- 0xfffffff0270b2a58: add x12, x12, x13, lsl #14
- 0xfffffff0270b2a5c: cmp x23, x12
- 0xfffffff0270b2a60: csel x26, x26, x11, hi
- 0xfffffff0270b2a64: b 0xfffffff0270b2a24
- 0xfffffff0270b2a68: cbz x26, 0xfffffff0270b2d7c
- 0xfffffff0270b2a6c: ldrb w9, [x26, #0x24]
- 0xfffffff0270b2a70: tbz w9, #0x4, 0xfffffff0270b2d38
- 0xfffffff0270b2a74: mov x0, x19
- 0xfffffff0270b2a78: mov x1, x20
+ 0xfffffff0270b29ac: ldr x10, [x21, #0xf80]
+ 0xfffffff0270b29b0: sub x9, x9, x10
+ 0xfffffff0270b29b4: cmp x8, x9
+ 0xfffffff0270b29b8: b.hs 0xfffffff0270b2b40
+ 0xfffffff0270b29bc: ldr x23, [sp, #0x50]
+ 0xfffffff0270b29c0: ldr w19, [sp, #0x58]
+ 0xfffffff0270b29c4: ldrb w8, [x23, #0x24]
+ 0xfffffff0270b29c8: tbz w8, #0x4, 0xfffffff0270b2b64
+ 0xfffffff0270b29cc: mov x0, x20
+ 0xfffffff0270b29d0: mov x1, x19
  ... (70 changed ops total, truncated)
```
##### `0xfffffff0270f1c84` → `0xfffffff0270f20bc` (320 → 325 instrs — refs: 'supported_geometries[stage]', 'stage', 'attr_idx')
```diff
  0xfffffff0270f1cbc: cmp w8, #0xf
- 0xfffffff0270f1cc0: b.hs 0xfffffff0270f1eb0
+ 0xfffffff0270f20f8: b.hs 0xfffffff0270f2350
  0xfffffff0270f1cf0: ldapr x9, [x9]
- 0xfffffff0270f1cf4: tbz w9, #0x8, 0xfffffff0270f1eec
+ 0xfffffff0270f212c: tbz w9, #0x8, 0xfffffff0270f238c
  0xfffffff0270f1d84: cmp w9, #0x0
- 0xfffffff0270f1d88: b.ne 0xfffffff0270f1f04
+ 0xfffffff0270f21c0: b.ne 0xfffffff0270f23a4
  0xfffffff0270f1d8c: ldrb w9, [x24, #0x10]
- 0xfffffff0270f1d90: tbnz w9, #0x0, 0xfffffff0270f1f58
+ 0xfffffff0270f21c8: tbnz w9, #0x0, 0xfffffff0270f23f8
  0xfffffff0270f1dbc: cmp w9, #0x7
- 0xfffffff0270f1dc0: b.ne 0xfffffff0270f1f9c
+ 0xfffffff0270f21f8: b.ne 0xfffffff0270f243c
  0xfffffff0270f1de0: and x8, x22, #0xff
- 0xfffffff0270f1de4: cmp w9, #0x2
- 0xfffffff0270f1de8: b.hs 0xfffffff0270f1fd4
+ 0xfffffff0270f221c: cmp w9, #0x1
+ 0xfffffff0270f2220: b.hi 0xfffffff0270f22fc
+ 0xfffffff0270f2224: cmp w8, #0x1
+ 0xfffffff0270f2228: b.ne 0xfffffff0270f2238
+ 0xfffffff0270f222c: adrp x9, 0xfffffff027092000
+ 0xfffffff0270f2230: ldrb w9, [x9, #0x228]
+ 0xfffffff0270f2234: tbz w9, #0x0, 0xfffffff0270f22fc
  0xfffffff0270f1eac: retab
+ 0xfffffff0270f22fc: mov w9, #0x3
+ 0xfffffff0270f2300: str x9, [sp, #0x40]
+ 0xfffffff0270f2304: adrp x9, 0xfffffff027019000
+ 0xfffffff0270f2308: add x9, x9, #0xc15
+ 0xfffffff0270f230c: adrp x10, 0xfffffff027019000
+ 0xfffffff0270f2310: add x10, x10, #0xc0f
+ 0xfffffff0270f2314: stp xzr, x9, [sp, #0x30]
+ 0xfffffff0270f2318: stp x8, x10, [sp, #0x20]
+ 0xfffffff0270f231c: adrp x8, 0xfffffff027018000
+ 0xfffffff0270f2320: add x8, x8, #0xca2
+ 0xfffffff0270f2324: mov w9, #0xc3
+ 0xfffffff0270f2328: adrp x10, 0xfffffff027019000
+ 0xfffffff0270f232c: add x10, x10, #0x752
+ 0xfffffff0270f2330: stp x9, x8, [sp, #0x10]
+ 0xfffffff0270f2334: adrp x8, 0xfffffff027019000
+ 0xfffffff0270f2338: add x8, x8, #0xbf6
+ 0xfffffff0270f233c: adrp x2, 0xfffffff027018000
+ 0xfffffff0270f2340: add x2, x2, #0x5c5
+ 0xfffffff0270f2344: stp x8, x10, [sp]
+ 0xfffffff0270f2348: mov w0, #0x2
+ 0xfffffff0270f234c: bl 0xfffffff0270f8f48
  ... (33 changed ops total, truncated)
```
##### `0xfffffff0270d7e5c` → `0xfffffff0270d8004` (79 → 235 instrs — refs: 'bootstrap_stage_enforce_before', '%s: Unexpected bootstrap stages reached. Expected: %p, Actua', 'bootstrap_register_papt_range')
```diff
  0xfffffff0270d7e74: ldapr x9, [x8]
- 0xfffffff0270d7e78: tbnz w9, #0x7, 0xfffffff0270d7ef8
- 0xfffffff0270d7e7c: cbz x0, 0xfffffff0270d7f68
- 0xfffffff0270d7e80: cbz w3, 0xfffffff0270d7ee8
+ 0xfffffff0270d8020: tbnz w9, #0x7, 0xfffffff0270d82dc
+ 0xfffffff0270d8024: cbnz x0, 0xfffffff0270d802c
+ 0xfffffff0270d8028: tbz w4, #0xa, 0xfffffff0270d834c
+ 0xfffffff0270d802c: cbz w3, 0xfffffff0270d8108
  0xfffffff0270d7e84: cmp w1, #0x44
- 0xfffffff0270d7e88: b.hs 0xfffffff0270d7f1c
+ 0xfffffff0270d8034: b.hs 0xfffffff0270d8300
  0xfffffff0270d7e94: cmp w8, #0x32
+ 0xfffffff0270d8044: b.hs 0xfffffff0270d831c
+ 0xfffffff0270d8048: tbz w4, #0x7, 0xfffffff0270d8058
+ 0xfffffff0270d804c: mov w10, #0xf7f
+ 0xfffffff0270d8050: and w10, w4, w10
+ 0xfffffff0270d8054: cbnz w10, 0xfffffff0270d8334
+ 0xfffffff0270d8058: adrp x10, 0xfffffff027105000
+ 0xfffffff0270d805c: add x10, x10, #0x2f0
+ 0xfffffff0270d8060: tbz w4, #0x9, 0xfffffff0270d808c
+ 0xfffffff0270d8064: cbz w8, 0xfffffff0270d837c
+ 0xfffffff0270d8068: mov w11, w3
+ 0xfffffff0270d806c: add x11, x2, x11, lsl #14
+ 0xfffffff0270d8070: and x12, x8, #0x7
+ 0xfffffff0270d8074: cmp w8, #0x8
  0xfffffff0270d7e98: b.hs 0xfffffff0270d7f38
- 0xfffffff0270d7e9c: tbz w4, #0x7, 0xfffffff0270d7eac
- 0xfffffff0270d7ea0: mov w10, #0x17f
- 0xfffffff0270d7ea4: and w10, w4, w10
- 0xfffffff0270d7ea8: cbnz w10, 0xfffffff0270d7f50
- 0xfffffff0270d7eac: add w10, w8, #0x1
- 0xfffffff0270d7eb0: str w10, [x9, #0x2f0]
+ 0xfffffff0270d807c: mov w13, #0x0
+ 0xfffffff0270d8080: mov x14, #0x0
+ 0xfffffff0270d8084: cbnz x12, 0xfffffff0270d80d4
+ 0xfffffff0270d8088: tbz w13, #0x0, 0xfffffff0270d837c
+ 0xfffffff0270d808c: cbz x2, 0xfffffff0270d8094
+ 0xfffffff0270d8090: tbnz w4, #0xa, 0xfffffff0270d8398
+ 0xfffffff0270d8094: add w11, w8, #0x1
+ 0xfffffff0270d8098: str w11, [x9, #0x2e8]
  ... (26 changed ops total, truncated)
```
##### `0xfffffff0270d3aa4` → `0xfffffff0270d3c9c` (288 → 268 instrs — refs: 't8110dart_validate_carveout_table', '%s: dart %p (%s:%u): SID %u level %hhu table PA %#llx falls ', 't8110dart_carveout_phys_to_papt')
```diff
  0xfffffff0270d3aa4: pacibsp
- 0xfffffff0270d3aa8: sub sp, sp, #0xd0
- 0xfffffff0270d3aac: stp x28, x27, [sp, #0x70]
- 0xfffffff0270d3ab0: stp x26, x25, [sp, #0x80]
- 0xfffffff0270d3ab4: stp x24, x23, [sp, #0x90]
- 0xfffffff0270d3ab8: stp x22, x21, [sp, #0xa0]
- 0xfffffff0270d3abc: stp x20, x19, [sp, #0xb0]
- 0xfffffff0270d3ac0: stp x29, x30, [sp, #0xc0]
- 0xfffffff0270d3ac4: add x29, sp, #0xc0
- 0xfffffff0270d3ac8: mov x21, x3
- 0xfffffff0270d3acc: mov x22, x2
+ 0xfffffff0270d3ca0: sub sp, sp, #0xc0
+ 0xfffffff0270d3ca4: stp x28, x27, [sp, #0x60]
+ 0xfffffff0270d3ca8: stp x26, x25, [sp, #0x70]
+ 0xfffffff0270d3cac: stp x24, x23, [sp, #0x80]
+ 0xfffffff0270d3cb0: stp x22, x21, [sp, #0x90]
+ 0xfffffff0270d3cb4: stp x20, x19, [sp, #0xa0]
+ 0xfffffff0270d3cb8: stp x29, x30, [sp, #0xb0]
+ 0xfffffff0270d3cbc: add x29, sp, #0xb0
+ 0xfffffff0270d3cc0: mov x22, x3
+ 0xfffffff0270d3cc4: mov x21, x2
  0xfffffff0270d3ad8: add x8, x0, #0x238
- 0xfffffff0270d3adc: str x8, [sp, #0x50]
+ 0xfffffff0270d3cd4: str x8, [sp, #0x40]
  0xfffffff0270d3ae4: ldr x10, [x8, #0x8]
- 0xfffffff0270d3ae8: cbz x10, 0xfffffff0270d3e58
+ 0xfffffff0270d3ce0: cbz x10, 0xfffffff0270d4000
  0xfffffff0270d3aec: ldr x9, [x10]
- 0xfffffff0270d3af0: subs x9, x22, x9
- 0xfffffff0270d3af4: b.lo 0xfffffff0270d3e58
+ 0xfffffff0270d3ce8: subs x9, x21, x9
+ 0xfffffff0270d3cec: b.lo 0xfffffff0270d4000
  0xfffffff0270d3af8: ldr x11, [x10, #0x8]
- 0xfffffff0270d3afc: cmp x22, x11
- 0xfffffff0270d3b00: b.hs 0xfffffff0270d3e58
+ 0xfffffff0270d3cf4: cmp x21, x11
+ 0xfffffff0270d3cf8: b.hs 0xfffffff0270d4000
  0xfffffff0270d3b04: ldr x10, [x10, #0x10]
- 0xfffffff0270d3b08: cbz x10, 0xfffffff0270d3e84
+ 0xfffffff0270d3d00: cbz x10, 0xfffffff0270d402c
  ... (17 changed ops total, truncated)
```
##### `0xfffffff0270cd5e4` → `0xfffffff0270cd7b8` (705 → 714 instrs — refs: 'target_level', 'level', 'tte->raw')
```diff
  0xfffffff0270cd61c: cmp w0, w8
- 0xfffffff0270cd620: b.eq 0xfffffff0270cdc34
- 0xfffffff0270cd624: mov x20, x4
- 0xfffffff0270cd628: mov x21, x3
+ 0xfffffff0270cd7f4: b.eq 0xfffffff0270cde2c
+ 0xfffffff0270cd7f8: mov x21, x4
+ 0xfffffff0270cd7fc: mov x23, x3
  0xfffffff0270cd634: bl 0xfffffff0270e4644
- 0xfffffff0270cd638: ldr x23, [x0, #0x10]
- 0xfffffff0270cd63c: ldrb w8, [x23, #0xbf8]
- 0xfffffff0270cd640: cbz w8, 0xfffffff0270cdc74
- 0xfffffff0270cd644: ldrb w8, [x23, #0xc0a]
+ 0xfffffff0270cd80c: ldr x20, [x0, #0x10]
+ 0xfffffff0270cd810: ldrb w8, [x20, #0xbf8]
+ 0xfffffff0270cd814: cbz w8, 0xfffffff0270cde6c
+ 0xfffffff0270cd818: ldrb w8, [x20, #0xc0a]
  0xfffffff0270cd674: and w1, w27, #0xff
- 0xfffffff0270cd678: mov x0, x23
+ 0xfffffff0270cd84c: mov x0, x20
  0xfffffff0270cd680: blraa x8, x17
- 0xfffffff0270cd684: tbz w0, #0x0, 0xfffffff0270cdca0
- 0xfffffff0270cd688: add x26, x23, #0x238
+ 0xfffffff0270cd858: tbz w0, #0x0, 0xfffffff0270cde98
+ 0xfffffff0270cd85c: add x26, x20, #0x238
  0xfffffff0270cd694: ldrb w9, [x8, #0x20]
- 0xfffffff0270cd698: tbz w9, #0x0, 0xfffffff0270cdcec
+ 0xfffffff0270cd86c: tbz w9, #0x0, 0xfffffff0270cdee4
  0xfffffff0270cd69c: and w11, w27, #0xff
- 0xfffffff0270cd6a0: ldr w9, [x23, #0xbb0]
+ 0xfffffff0270cd874: ldr w9, [x20, #0xbb0]
  0xfffffff0270cd6ac: ldrb w8, [x8, #0x25]
- 0xfffffff0270cd6b0: tbnz w8, #0x0, 0xfffffff0270cdd3c
+ 0xfffffff0270cd884: tbnz w8, #0x0, 0xfffffff0270cdf34
  0xfffffff0270cd6b4: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270cd6b8: cbz x8, 0xfffffff0270cdd68
+ 0xfffffff0270cd88c: cbz x8, 0xfffffff0270cdf60
  0xfffffff0270cd6e8: cmp w9, #0x0
- 0xfffffff0270cd6ec: b.ne 0xfffffff0270ce0a4
+ 0xfffffff0270cd8c0: b.ne 0xfffffff0270ce29c
  0xfffffff0270cd6f0: lsr x8, x24, #42
- 0xfffffff0270cd6f4: cbnz x8, 0xfffffff0270cdd74
+ 0xfffffff0270cd8c8: cbnz x8, 0xfffffff0270cdf6c
  ... (16 changed ops total, truncated)
```
##### `0xfffffff0270b4aa8` → `0xfffffff0270b4be8` (699 → 708 instrs — refs: '/cpus', 'die-id', 'CTRR-C')
```diff
  0xfffffff0270b4aec: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270b4af0: cbz x8, 0xfffffff0270b54c8
+ 0xfffffff0270b4c30: cbz x8, 0xfffffff0270b5620
  0xfffffff0270b4b74: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270b4b78: cbz x8, 0xfffffff0270b50c8
+ 0xfffffff0270b4cb8: cbz x8, 0xfffffff0270b5220
  0xfffffff0270b4b88: mrs x9, S3_6_C15_C8_0
- 0xfffffff0270b4b8c: cbz x9, 0xfffffff0270b50d4
+ 0xfffffff0270b4ccc: cbz x9, 0xfffffff0270b522c
  0xfffffff0270b4bcc: cmp w0, #0x1
- 0xfffffff0270b4bd0: b.ne 0xfffffff0270b5564
+ 0xfffffff0270b4d10: b.ne 0xfffffff0270b56c8
  0xfffffff0270b4bd4: ldr x0, [x21, #0x658]
- 0xfffffff0270b4bd8: cbz x0, 0xfffffff0270b557c
+ 0xfffffff0270b4d18: cbz x0, 0xfffffff0270b56e0
  0xfffffff0270b4c70: msr ACTLR_EL1, x8
- 0xfffffff0270b4c74: ldrb w8, [x0, #0x1]
- 0xfffffff0270b4c78: tbnz w8, #0x0, 0xfffffff0270b4ca8
  0xfffffff0270b4cb4: cmn x10, #0x2
- 0xfffffff0270b4cb8: b.hs 0xfffffff0270b50e8
+ 0xfffffff0270b4df0: b.hs 0xfffffff0270b5240
  0xfffffff0270b4cc8: cmn x12, #0x2
- 0xfffffff0270b4ccc: b.hs 0xfffffff0270b5104
+ 0xfffffff0270b4e04: b.hs 0xfffffff0270b525c
  0xfffffff0270b4cd0: cmp x9, x10
- 0xfffffff0270b4cd4: b.hi 0xfffffff0270b511c
+ 0xfffffff0270b4e0c: b.hi 0xfffffff0270b5274
  0xfffffff0270b4ce4: cmn x12, #0x2
- 0xfffffff0270b4ce8: b.hs 0xfffffff0270b5138
+ 0xfffffff0270b4e20: b.hs 0xfffffff0270b5290
  0xfffffff0270b4cf8: cmn x14, #0x2
- 0xfffffff0270b4cfc: b.hs 0xfffffff0270b5150
+ 0xfffffff0270b4e34: b.hs 0xfffffff0270b52a8
  0xfffffff0270b4d00: cmp x10, x13
- 0xfffffff0270b4d04: b.hi 0xfffffff0270b5168
+ 0xfffffff0270b4e3c: b.hi 0xfffffff0270b52c0
  0xfffffff0270b4d14: cmn x14, #0x2
- 0xfffffff0270b4d18: b.hs 0xfffffff0270b5180
+ 0xfffffff0270b4e50: b.hs 0xfffffff0270b52d8
  0xfffffff0270b4d28: cmn x16, #0x2
- 0xfffffff0270b4d2c: b.hs 0xfffffff0270b5198
+ 0xfffffff0270b4e64: b.hs 0xfffffff0270b52f0
  ... (15 changed ops total, truncated)
```
##### `0xfffffff0270cb824` → `0xfffffff0270cb988` (1067 → 1067 instrs — refs: 'addr', 't8110dart.c', 't8110dart_addr_to_te_phy')
```diff
  0xfffffff0270cbf28: add x8, x8, #0x926
- 0xfffffff0270cbf2c: mov w9, #0x1b16
+ 0xfffffff0270cc090: mov w9, #0x1b3e
  0xfffffff0270cc0c8: add x8, x8, #0x53e
- 0xfffffff0270cc0cc: mov w9, #0xfbb
+ 0xfffffff0270cc230: mov w9, #0xfe3
  0xfffffff0270cc128: add x8, x8, #0x53e
- 0xfffffff0270cc12c: mov w9, #0xfa0
+ 0xfffffff0270cc290: mov w9, #0xfc8
  0xfffffff0270cc168: add x8, x8, #0x53e
- 0xfffffff0270cc16c: mov w9, #0xfa5
+ 0xfffffff0270cc2d0: mov w9, #0xfcd
  0xfffffff0270cc1a8: add x8, x8, #0x53e
- 0xfffffff0270cc1ac: mov w9, #0xfae
+ 0xfffffff0270cc310: mov w9, #0xfd6
  0xfffffff0270cc1e8: add x8, x8, #0x53e
- 0xfffffff0270cc1ec: mov w9, #0xfb7
+ 0xfffffff0270cc350: mov w9, #0xfdf
  0xfffffff0270cc25c: add x8, x8, #0x53e
- 0xfffffff0270cc260: mov w9, #0x1004
+ 0xfffffff0270cc3c4: mov w9, #0x102c
  0xfffffff0270cc2d0: add x8, x8, #0x53e
- 0xfffffff0270cc2d4: mov w9, #0x102b
+ 0xfffffff0270cc438: mov w9, #0x1053
  0xfffffff0270cc330: add x8, x8, #0x53e
- 0xfffffff0270cc334: mov w9, #0x1010
+ 0xfffffff0270cc498: mov w9, #0x1038
  0xfffffff0270cc3bc: add x10, x10, #0x532
- 0xfffffff0270cc3c0: mov w11, #0x1020
+ 0xfffffff0270cc524: mov w11, #0x1048
  0xfffffff0270cc4d4: add x8, x8, #0x53e
- 0xfffffff0270cc4d8: mov w9, #0xf3f
+ 0xfffffff0270cc63c: mov w9, #0xf67
  0xfffffff0270cc5a0: add x8, x8, #0x546
- 0xfffffff0270cc5a4: mov w9, #0xf47
+ 0xfffffff0270cc708: mov w9, #0xf6f
  0xfffffff0270cc614: add x8, x8, #0x926
- 0xfffffff0270cc618: mov w9, #0x1b22
+ 0xfffffff0270cc77c: mov w9, #0x1b4a
  0xfffffff0270cc66c: add x8, x8, #0x53e
- 0xfffffff0270cc670: mov w9, #0xf63
+ 0xfffffff0270cc7d4: mov w9, #0xf8b
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270cc8d0` → `0xfffffff0270cca34` (572 → 600 instrs — refs: 'target_level', 'level', 'ttes[level]->raw')
```diff
  0xfffffff0270cc918: cmp w0, w8
- 0xfffffff0270cc91c: b.eq 0xfffffff0270cce64
+ 0xfffffff0270cca80: b.eq 0xfffffff0270cd038
  0xfffffff0270cc934: ldrb w8, [x28, #0xbf8]
- 0xfffffff0270cc938: cbz w8, 0xfffffff0270ccea4
+ 0xfffffff0270cca9c: cbz w8, 0xfffffff0270cd078
  0xfffffff0270cc978: blraa x8, x17
- 0xfffffff0270cc97c: tbz w0, #0x0, 0xfffffff0270cced0
+ 0xfffffff0270ccae0: tbz w0, #0x0, 0xfffffff0270cd0a4
  0xfffffff0270cc98c: ldrb w9, [x8, #0x20]
- 0xfffffff0270cc990: tbz w9, #0x0, 0xfffffff0270ccf1c
+ 0xfffffff0270ccaf4: tbz w9, #0x0, 0xfffffff0270cd0f0
  0xfffffff0270cc9a0: ldrb w8, [x8, #0x25]
- 0xfffffff0270cc9a4: tbnz w8, #0x0, 0xfffffff0270ccf6c
+ 0xfffffff0270ccb08: tbnz w8, #0x0, 0xfffffff0270cd140
  0xfffffff0270cc9a8: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270cc9ac: cbz x8, 0xfffffff0270ccfb8
+ 0xfffffff0270ccb10: cbz x8, 0xfffffff0270cd18c
  0xfffffff0270cc9dc: cmp w9, #0x0
- 0xfffffff0270cc9e0: b.ne 0xfffffff0270cd164
+ 0xfffffff0270ccb44: b.ne 0xfffffff0270cd338
  0xfffffff0270cc9e4: lsr x8, x22, #42
- 0xfffffff0270cc9e8: cbnz x8, 0xfffffff0270ccfc4
+ 0xfffffff0270ccb4c: cbnz x8, 0xfffffff0270cd198
  0xfffffff0270cca0c: ldrb w8, [x28, #0xc05]
- 0xfffffff0270cca10: tbz w8, #0x0, 0xfffffff0270cd0cc
+ 0xfffffff0270ccb74: tbz w8, #0x0, 0xfffffff0270cd2a0
  0xfffffff0270cca2c: cmp w10, #0x2
- 0xfffffff0270cca30: b.hi 0xfffffff0270ccfcc
- 0xfffffff0270cca34: cbnz w9, 0xfffffff0270ccfcc
+ 0xfffffff0270ccb94: b.hi 0xfffffff0270cd1a0
+ 0xfffffff0270ccb98: cbnz w9, 0xfffffff0270cd1a0
  0xfffffff0270cca48: stp q0, q0, [x29, #-0x80]
- 0xfffffff0270cca4c: stur w9, [x29, #-0x84]
+ 0xfffffff0270ccbb0: str w9, [sp, #0x84]
  0xfffffff0270cca50: cmp w9, w24
- 0xfffffff0270cca54: str x20, [sp, #0x80]
- 0xfffffff0270cca58: b.lo 0xfffffff0270ccbac
+ 0xfffffff0270ccbb8: str x20, [sp, #0x78]
+ 0xfffffff0270ccbbc: b.lo 0xfffffff0270ccd3c
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270ce868` → `0xfffffff0270cea60` (943 → 943 instrs — refs: '/chosen', 'debug-enabled', 'dart-clock-protection')
```diff
  0xfffffff0270cf30c: adrp x8, 0xfffffff027105000
- 0xfffffff0270cf310: strb wzr, [x8, #0x2d0]
+ 0xfffffff0270cf508: strb wzr, [x8, #0x2c8]
  0xfffffff0270cf550: retab
- 0xfffffff0270cf554: mov w8, #0xb23
+ 0xfffffff0270cf74c: mov w8, #0xb2f
  0xfffffff0270cf560: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cf564: add x10, x10, #0x47e
+ 0xfffffff0270cf75c: add x10, x10, #0x51e
  0xfffffff0270cf57c: stp x0, x20, [sp, #0x20]
- 0xfffffff0270cf580: mov w8, #0xb28
+ 0xfffffff0270cf778: mov w8, #0xb34
  0xfffffff0270cf588: stp x0, x21, [sp, #0x20]
- 0xfffffff0270cf58c: mov w8, #0xb80
+ 0xfffffff0270cf784: mov w8, #0xb8c
  0xfffffff0270cf598: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cf59c: add x10, x10, #0x47e
+ 0xfffffff0270cf794: add x10, x10, #0x51e
  0xfffffff0270cf5b0: bl 0xfffffff0270f8abc
- 0xfffffff0270cf5b4: mov w8, #0xb2f
+ 0xfffffff0270cf7ac: mov w8, #0xb3b
  0xfffffff0270cf5c0: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cf5c4: add x10, x10, #0x47e
+ 0xfffffff0270cf7bc: add x10, x10, #0x51e
  0xfffffff0270cf5d8: bl 0xfffffff0270f8abc
- 0xfffffff0270cf5dc: mov w8, #0xb42
+ 0xfffffff0270cf7d4: mov w8, #0xb4e
  0xfffffff0270cf5e8: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cf5ec: add x10, x10, #0x47e
+ 0xfffffff0270cf7e4: add x10, x10, #0x51e
  0xfffffff0270cf610: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cf614: add x10, x10, #0x47e
+ 0xfffffff0270cf80c: add x10, x10, #0x51e
  0xfffffff0270cf640: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cf644: add x10, x10, #0x47e
+ 0xfffffff0270cf83c: add x10, x10, #0x51e
  0xfffffff0270cf66c: str x0, [x9, #0x2b0]
- 0xfffffff0270cf670: ldr w9, [x22, #0x2c4]
+ 0xfffffff0270cf868: ldr w9, [x22, #0x2bc]
  0xfffffff0270cf67c: b 0xfffffff0270cf2ec
- 0xfffffff0270cf680: mov w8, #0xb52
+ 0xfffffff0270cf878: mov w8, #0xb5e
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270cf724` → `0xfffffff0270cf91c` (3378 → 3378 instrs — refs: 'dart-id', 'name', 'dart-sep')
```diff
  0xfffffff0270d1ac8: add x8, x8, #0x926
- 0xfffffff0270d1acc: mov w9, #0x1b22
+ 0xfffffff0270d1cc4: mov w9, #0x1b4a
  0xfffffff0270d1b04: str x8, [sp, #0x20]
- 0xfffffff0270d1b08: mov w8, #0x1a6d
+ 0xfffffff0270d1d00: mov w8, #0x1a95
  0xfffffff0270d1b14: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d1b18: add x10, x10, #0x47e
+ 0xfffffff0270d1d10: add x10, x10, #0x51e
  0xfffffff0270d1d48: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d1d4c: add x10, x10, #0x47e
+ 0xfffffff0270d1f44: add x10, x10, #0x51e
  0xfffffff0270d1d78: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d1d7c: add x10, x10, #0x47e
+ 0xfffffff0270d1f74: add x10, x10, #0x51e
  0xfffffff0270d1d9c: str x8, [sp, #0x20]
- 0xfffffff0270d1da0: mov w8, #0x63e
+ 0xfffffff0270d1f98: mov w8, #0x64a
  0xfffffff0270d23a0: str x8, [sp, #0x20]
- 0xfffffff0270d23a4: mov w8, #0xa17
+ 0xfffffff0270d259c: mov w8, #0xa23
  0xfffffff0270d23b0: b 0xfffffff0270d1b14
- 0xfffffff0270d23b4: mov w8, #0xa1f
+ 0xfffffff0270d25ac: mov w8, #0xa2b
  0xfffffff0270d23c0: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d23c4: add x10, x10, #0x47e
+ 0xfffffff0270d25bc: add x10, x10, #0x51e
  0xfffffff0270d23e8: str x8, [sp, #0x20]
- 0xfffffff0270d23ec: mov w8, #0xa21
+ 0xfffffff0270d25e4: mov w8, #0xa2d
  0xfffffff0270d23f8: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d23fc: add x10, x10, #0x47e
+ 0xfffffff0270d25f4: add x10, x10, #0x51e
  0xfffffff0270d2418: stp x8, x21, [sp, #0x20]
- 0xfffffff0270d241c: mov w8, #0xa25
+ 0xfffffff0270d2614: mov w8, #0xa31
  0xfffffff0270d2428: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d242c: add x10, x10, #0x47e
+ 0xfffffff0270d2624: add x10, x10, #0x51e
  0xfffffff0270d2440: bl 0xfffffff0270f8abc
- 0xfffffff0270d2444: mov w8, #0xa29
+ 0xfffffff0270d263c: mov w8, #0xa35
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270dc2bc` → `0xfffffff0270dc6d4` (3481 → 3481 instrs — refs: '/', '/defaults', 'pmap-io-ranges')
```diff
  0xfffffff0270dc4ac: adrp x0, 0xfffffff027091000
- 0xfffffff0270dc4b0: str wzr, [x0]
+ 0xfffffff0270dc8c8: str wzr, [x0, #0x10]
  0xfffffff0270dcbc8: tbnz w8, #0x15, 0xfffffff0270df0e8
- 0xfffffff0270dcbcc: ldr x22, [x20, #0x658]
+ 0xfffffff0270dcfe4: ldr x22, [x20, #0x660]
  0xfffffff0270dcc28: adrp x19, 0xfffffff027090000
- 0xfffffff0270dcc2c: str wzr, [x19, #0xff0]
+ 0xfffffff0270dd044: str wzr, [x19]
  0xfffffff0270dcc8c: tbz w8, #0x8, 0xfffffff0270df734
- 0xfffffff0270dcc90: ldr w8, [x25, #0xac8]
+ 0xfffffff0270dd0a8: ldr w8, [x25, #0xac0]
  0xfffffff0270ddc60: adrp x0, 0xfffffff027007000
- 0xfffffff0270ddc64: add x0, x0, #0xbe6
+ 0xfffffff0270de07c: add x0, x0, #0xc86
  0xfffffff0270de110: adrp x0, 0xfffffff027007000
- 0xfffffff0270de114: add x0, x0, #0xbe6
+ 0xfffffff0270de52c: add x0, x0, #0xc86
  0xfffffff0270de5d8: tbnz w8, #0x7, 0xfffffff0270df14c
- 0xfffffff0270de5dc: ldr w1, [x28, #0x4f0]
+ 0xfffffff0270de9f4: ldr w1, [x28, #0x500]
  0xfffffff0270de62c: b.ne 0xfffffff0270df314
- 0xfffffff0270de630: ldr w10, [x28, #0x4f0]
+ 0xfffffff0270dea48: ldr w10, [x28, #0x500]
  0xfffffff0270ded04: add x23, x23, #0x1
- 0xfffffff0270ded08: ldr w8, [x19, #0x4f4]
+ 0xfffffff0270df120: ldr w8, [x19, #0x504]
  0xfffffff0270ded10: b.hs 0xfffffff0270de7d4
- 0xfffffff0270ded14: ldr x8, [x20, #0x500]
+ 0xfffffff0270df12c: ldr x8, [x20, #0x510]
  0xfffffff0270ded2c: ldr x1, [x24, #0x4f8]
- 0xfffffff0270ded30: ldr w2, [x28, #0x4f0]
+ 0xfffffff0270df148: ldr w2, [x28, #0x500]
  0xfffffff0270df878: adrp x0, 0xfffffff027007000
- 0xfffffff0270df87c: add x0, x0, #0xbe6
+ 0xfffffff0270dfc94: add x0, x0, #0xc86
  0xfffffff0270df894: adrp x0, 0xfffffff027007000
- 0xfffffff0270df898: add x0, x0, #0xbe6
+ 0xfffffff0270dfcb0: add x0, x0, #0xc86
  0xfffffff0270df8b0: adrp x0, 0xfffffff027007000
- 0xfffffff0270df8b4: add x0, x0, #0xbe6
+ 0xfffffff0270dfccc: add x0, x0, #0xc86
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270e1514` → `0xfffffff0270e192c` (259 → 265 instrs — refs: 'sptm_types.c', 'shared_region_alloc', '%s(%s:%d)')
```diff
  0xfffffff0270e1548: cmp w11, #0x5
- 0xfffffff0270e154c: b.hi 0xfffffff0270e1708
+ 0xfffffff0270e1964: b.hi 0xfffffff0270e1b38
  0xfffffff0270e1550: lsr x11, x10, x9
- 0xfffffff0270e1554: tbz w11, #0x0, 0xfffffff0270e1708
+ 0xfffffff0270e196c: tbz w11, #0x0, 0xfffffff0270e1b38
  0xfffffff0270e1558: mov x19, x0
+ 0xfffffff0270e1974: and w11, w20, #0xff
+ 0xfffffff0270e1978: cmp w11, #0x1
+ 0xfffffff0270e197c: b.ne 0xfffffff0270e198c
+ 0xfffffff0270e1980: adrp x11, 0xfffffff027092000
+ 0xfffffff0270e1984: ldrb w11, [x11, #0x228]
+ 0xfffffff0270e1988: tbz w11, #0x0, 0xfffffff0270e1b38
  0xfffffff0270e1728: add x8, x8, #0xbb8
- 0xfffffff0270e172c: mov w9, #0xc2
+ 0xfffffff0270e1b5c: mov w9, #0xc3
  0xfffffff0270e1760: add x9, x9, #0x703
- 0xfffffff0270e1764: mov w10, #0x12f
+ 0xfffffff0270e1b94: mov w10, #0x130
  0xfffffff0270e17a8: add x10, x10, #0xb74
- 0xfffffff0270e17ac: mov w11, #0xdb
+ 0xfffffff0270e1bdc: mov w11, #0xdc
  0xfffffff0270e17e4: add x9, x9, #0xb5b
- 0xfffffff0270e17e8: mov w10, #0x4b7
+ 0xfffffff0270e1c18: mov w10, #0x4b8
  0xfffffff0270e1834: add x9, x9, #0xb5b
- 0xfffffff0270e1838: mov w10, #0x4bd
+ 0xfffffff0270e1c68: mov w10, #0x4be
  0xfffffff0270e1848: add x9, x9, #0xb5b
- 0xfffffff0270e184c: mov w10, #0x4c2
+ 0xfffffff0270e1c7c: mov w10, #0x4c3
```
##### `0xfffffff0270e847c` → `0xfffffff0270e88b0` (1773 → 1773 instrs — refs: '/Library/Caches/com.apple.xbs/0BB8184F-FCFF-4AB5-BDF3-6B30F4', 'Could not find device tree in handoff region', '!(io_range->flags & HIB_PHYS_RANGE_FLAG_PROHIBITED)')
```diff
  0xfffffff0270e8674: adrp x0, 0xfffffff027016000
- 0xfffffff0270e8678: add x0, x0, #0xb1f
+ 0xfffffff0270e8aac: add x0, x0, #0xc09
  0xfffffff0270e9d78: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9d7c: add x0, x0, #0xb1f
+ 0xfffffff0270ea1b0: add x0, x0, #0xc09
  0xfffffff0270e9e98: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9e9c: add x0, x0, #0xb1f
+ 0xfffffff0270ea2d0: add x0, x0, #0xc09
  0xfffffff0270e9eb8: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9ebc: add x0, x0, #0xb1f
+ 0xfffffff0270ea2f0: add x0, x0, #0xc09
  0xfffffff0270e9ed0: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9ed4: add x0, x0, #0xb1f
+ 0xfffffff0270ea308: add x0, x0, #0xc09
  0xfffffff0270e9eec: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9ef0: add x0, x0, #0xb1f
+ 0xfffffff0270ea324: add x0, x0, #0xc09
  0xfffffff0270e9f0c: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9f10: add x0, x0, #0xb1f
+ 0xfffffff0270ea344: add x0, x0, #0xc09
  0xfffffff0270e9f24: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9f28: add x0, x0, #0xb1f
+ 0xfffffff0270ea35c: add x0, x0, #0xc09
  0xfffffff0270e9f40: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9f44: add x0, x0, #0xb1f
+ 0xfffffff0270ea378: add x0, x0, #0xc09
  0xfffffff0270e9f58: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9f5c: add x0, x0, #0xb1f
+ 0xfffffff0270ea390: add x0, x0, #0xc09
  0xfffffff0270e9f74: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9f78: add x0, x0, #0xb1f
+ 0xfffffff0270ea3ac: add x0, x0, #0xc09
  0xfffffff0270e9f8c: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9f90: add x0, x0, #0xb1f
+ 0xfffffff0270ea3c4: add x0, x0, #0xc09
  0xfffffff0270e9fa4: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9fa8: add x0, x0, #0xb1f
+ 0xfffffff0270ea3dc: add x0, x0, #0xc09
  0xfffffff0270e9fc0: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9fc4: add x0, x0, #0xb1f
+ 0xfffffff0270ea3f8: add x0, x0, #0xc09
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270ed5ac` → `0xfffffff0270ed9e0` (248 → 249 instrs — refs: 'result.status == 0', '(src != NULL) && (wkdm_scratch != NULL)', 'compressed_size > 0')
```diff
  0xfffffff0270ed5c0: add x29, sp, #0x60
- 0xfffffff0270ed5c4: cbz x0, 0xfffffff0270ed8b0
- 0xfffffff0270ed5c8: cbz x3, 0xfffffff0270ed8b0
- 0xfffffff0270ed5cc: cbz w1, 0xfffffff0270ed8c0
+ 0xfffffff0270ed9f8: cbz x0, 0xfffffff0270edce8
+ 0xfffffff0270ed9fc: cbz x3, 0xfffffff0270edce8
+ 0xfffffff0270eda00: cbz w1, 0xfffffff0270edcf8
  0xfffffff0270ed5d0: mrs x10, TPIDRRO_EL0
- 0xfffffff0270ed5d4: cbz x10, 0xfffffff0270ed8a4
+ 0xfffffff0270eda08: cbz x10, 0xfffffff0270edcdc
  0xfffffff0270ed5fc: cmp x9, x11
- 0xfffffff0270ed600: b.lo 0xfffffff0270ed8d0
+ 0xfffffff0270eda34: b.lo 0xfffffff0270edd08
  0xfffffff0270ed608: cmp x9, x10
- 0xfffffff0270ed60c: b.hs 0xfffffff0270ed8d0
+ 0xfffffff0270eda40: b.hs 0xfffffff0270edd08
  0xfffffff0270ed610: mrs x10, TPIDRRO_EL0
- 0xfffffff0270ed614: cbz x10, 0xfffffff0270ed8a4
+ 0xfffffff0270eda48: cbz x10, 0xfffffff0270edcdc
  0xfffffff0270ed61c: cmp x9, x11
- 0xfffffff0270ed620: b.eq 0xfffffff0270ed8e0
+ 0xfffffff0270eda54: b.eq 0xfffffff0270edd18
  0xfffffff0270ed678: ldrb w11, [x10, #0xc]
- 0xfffffff0270ed67c: tbnz w11, #0x3, 0xfffffff0270ed96c
+ 0xfffffff0270edab0: tbnz w11, #0x3, 0xfffffff0270edda4
  0xfffffff0270ed690: mrs x12, TPIDRRO_EL0
- 0xfffffff0270ed694: cbz x12, 0xfffffff0270ed8a4
+ 0xfffffff0270edac8: cbz x12, 0xfffffff0270edcdc
  0xfffffff0270ed69c: cmp x9, x13
- 0xfffffff0270ed6a0: b.lo 0xfffffff0270ed8f0
+ 0xfffffff0270edad4: b.lo 0xfffffff0270edd28
  0xfffffff0270ed6a8: cmp x9, x12
- 0xfffffff0270ed6ac: b.hs 0xfffffff0270ed8f0
+ 0xfffffff0270edae0: b.hs 0xfffffff0270edd28
  0xfffffff0270ed6b0: mrs x12, TPIDRRO_EL0
- 0xfffffff0270ed6b4: cbz x12, 0xfffffff0270ed8a4
+ 0xfffffff0270edae8: cbz x12, 0xfffffff0270edcdc
  0xfffffff0270ed6b8: ldr x13, [x12, #0x10]
- 0xfffffff0270ed6bc: cbz x13, 0xfffffff0270ed90c
+ 0xfffffff0270edaf0: cbz x13, 0xfffffff0270edd44
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270c79a4` → `0xfffffff0270c7b08` (1742 → 1742 instrs — refs: 'state->power_state', 'dart_id', 't8110dart.c')
```diff
  0xfffffff0270c7a4c: add x9, x9, #0x53e
- 0xfffffff0270c7a50: mov w10, #0x1827
+ 0xfffffff0270c7bb4: mov w10, #0x184f
  0xfffffff0270c8d24: str x8, [sp, #0x20]
- 0xfffffff0270c8d28: mov w8, #0x1a6d
+ 0xfffffff0270c8e8c: mov w8, #0x1a95
  0xfffffff0270c8d34: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c8d38: add x10, x10, #0x47e
+ 0xfffffff0270c8e9c: add x10, x10, #0x51e
  0xfffffff0270c9220: str x8, [sp, #0x20]
- 0xfffffff0270c9224: mov w8, #0x1478
+ 0xfffffff0270c9388: mov w8, #0x14a0
  0xfffffff0270c9230: b 0xfffffff0270c8d34
- 0xfffffff0270c9234: mov w8, #0x1479
+ 0xfffffff0270c9398: mov w8, #0x14a1
  0xfffffff0270c9240: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c9244: add x10, x10, #0x47e
+ 0xfffffff0270c93a8: add x10, x10, #0x51e
  0xfffffff0270c9258: bl 0xfffffff0270f8abc
- 0xfffffff0270c925c: mov w8, #0x147c
+ 0xfffffff0270c93c0: mov w8, #0x14a4
  0xfffffff0270c9268: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c926c: add x10, x10, #0x47e
+ 0xfffffff0270c93d0: add x10, x10, #0x51e
  0xfffffff0270c9374: add x9, x9, #0x34a
- 0xfffffff0270c9378: mov w11, #0x1653
+ 0xfffffff0270c94dc: mov w11, #0x167b
  0xfffffff0270c93e0: add x10, x10, #0x389
- 0xfffffff0270c93e4: mov w11, #0x1476
+ 0xfffffff0270c9548: mov w11, #0x149e
  0xfffffff0270c9430: add x8, x8, #0x4ce
- 0xfffffff0270c9434: mov w11, #0x1822
+ 0xfffffff0270c9598: mov w11, #0x184a
  0xfffffff0270c94a8: add x8, x8, #0x28b
- 0xfffffff0270c94ac: mov w12, #0x14c4
+ 0xfffffff0270c9610: mov w12, #0x14ec
```
##### `0xfffffff0270ba320` → `0xfffffff0270ba484` (807 → 807 instrs — refs: 'frame_release', '%s: rw_guard_release_shared: %p', 'sptm_hibentry.c')
```diff
  0xfffffff0270ba5a4: ldclrb w14, w11, [x11]
- 0xfffffff0270ba5a8: ldr x11, [x8, #0x520]
+ 0xfffffff0270ba70c: ldr x11, [x8, #0x530]
  0xfffffff0270ba5d4: ldclrb w14, w11, [x11]
- 0xfffffff0270ba5d8: ldr x11, [x8, #0x520]
+ 0xfffffff0270ba73c: ldr x11, [x8, #0x530]
  0xfffffff0270ba600: ldclrb w14, w11, [x11]
- 0xfffffff0270ba604: ldr x11, [x8, #0x520]
+ 0xfffffff0270ba768: ldr x11, [x8, #0x530]
  0xfffffff0270ba62c: ldclrb w14, w11, [x11]
- 0xfffffff0270ba630: ldr x11, [x8, #0x520]
+ 0xfffffff0270ba794: ldr x11, [x8, #0x530]
  0xfffffff0270ba658: ldclrb w14, w11, [x11]
- 0xfffffff0270ba65c: ldr x11, [x8, #0x520]
+ 0xfffffff0270ba7c0: ldr x11, [x8, #0x530]
  0xfffffff0270ba684: ldclrb w14, w11, [x11]
- 0xfffffff0270ba688: ldr x11, [x8, #0x520]
+ 0xfffffff0270ba7ec: ldr x11, [x8, #0x530]
  0xfffffff0270ba6b0: ldclrb w14, w11, [x11]
- 0xfffffff0270ba6b4: ldr x11, [x8, #0x520]
+ 0xfffffff0270ba818: ldr x11, [x8, #0x530]
  0xfffffff0270ba6dc: ldclrb w14, w11, [x11]
- 0xfffffff0270ba6e0: ldr x11, [x8, #0x520]
+ 0xfffffff0270ba844: ldr x11, [x8, #0x530]
  0xfffffff0270badd8: bl 0xfffffff0270f8abc
- 0xfffffff0270baddc: ldrb w9, [x8, #0xe10]
+ 0xfffffff0270baf40: ldrb w9, [x8, #0xe08]
  0xfffffff0270bae9c: add x8, x8, #0xbe3
- 0xfffffff0270baea0: mov w9, #0x3aa
+ 0xfffffff0270bb004: mov w9, #0x3ab
```
##### `0xfffffff0270c9a58` → `0xfffffff0270c9bbc` (839 → 839 instrs — refs: 't8110dart_read_dart_reg', '%s: dart %p (%s:%u): Invalid DART instance %u', 'down')
```diff
  0xfffffff0270ca3c4: str x8, [sp, #0x20]
- 0xfffffff0270ca3c8: mov w8, #0x1a6d
+ 0xfffffff0270ca52c: mov w8, #0x1a95
  0xfffffff0270ca4a8: str x8, [sp, #0x20]
- 0xfffffff0270ca4ac: mov w8, #0x1491
+ 0xfffffff0270ca610: mov w8, #0x14b9
  0xfffffff0270ca4b8: adrp x10, 0xfffffff02700b000
- 0xfffffff0270ca4bc: add x10, x10, #0x47e
+ 0xfffffff0270ca620: add x10, x10, #0x51e
  0xfffffff0270ca4d0: bl 0xfffffff0270f8abc
- 0xfffffff0270ca4d4: mov w8, #0x1492
+ 0xfffffff0270ca638: mov w8, #0x14ba
  0xfffffff0270ca4e0: adrp x10, 0xfffffff02700b000
- 0xfffffff0270ca4e4: add x10, x10, #0x47e
+ 0xfffffff0270ca648: add x10, x10, #0x51e
  0xfffffff0270ca4f8: bl 0xfffffff0270f8abc
- 0xfffffff0270ca4fc: mov w8, #0x1495
+ 0xfffffff0270ca660: mov w8, #0x14bd
  0xfffffff0270ca508: adrp x10, 0xfffffff02700b000
- 0xfffffff0270ca50c: add x10, x10, #0x47e
+ 0xfffffff0270ca670: add x10, x10, #0x51e
  0xfffffff0270ca678: add x10, x10, #0x389
- 0xfffffff0270ca67c: mov w11, #0x148f
+ 0xfffffff0270ca7e0: mov w11, #0x14b7
  0xfffffff0270ca6c8: add x8, x8, #0x4ce
- 0xfffffff0270ca6cc: mov w11, #0x1845
+ 0xfffffff0270ca830: mov w11, #0x186d
  0xfffffff0270ca740: add x8, x8, #0x28b
- 0xfffffff0270ca744: mov w12, #0x15c3
+ 0xfffffff0270ca8a8: mov w12, #0x15eb
```
##### `0xfffffff0270efde8` → `0xfffffff0270f0220` (288 → 288 instrs — refs: 'sptm_last_phys', 'sptm_first_phys', 'user_root_pt')
```diff
  0xfffffff0270effdc: add x8, x8, #0xe0b
- 0xfffffff0270effe0: mov w9, #0x2e3
+ 0xfffffff0270f0418: mov w9, #0x2e4
  0xfffffff0270f0024: stp x8, x9, [sp, #0x20]
- 0xfffffff0270f0028: mov w8, #0x2ea
+ 0xfffffff0270f0460: mov w8, #0x2eb
  0xfffffff0270f005c: add x8, x8, #0xe0b
- 0xfffffff0270f0060: mov w9, #0x2fa
+ 0xfffffff0270f0498: mov w9, #0x2fb
  0xfffffff0270f0070: add x8, x8, #0xe0b
- 0xfffffff0270f0074: mov w9, #0x2f2
+ 0xfffffff0270f04ac: mov w9, #0x2f3
  0xfffffff0270f0084: add x8, x8, #0xe0b
- 0xfffffff0270f0088: mov w9, #0x301
+ 0xfffffff0270f04c0: mov w9, #0x302
  0xfffffff0270f00b0: bl 0xfffffff0270f8afc
- 0xfffffff0270f00b4: ldr x8, [x8, #0x1f8]
+ 0xfffffff0270f04ec: ldr x8, [x8, #0x208]
  0xfffffff0270f00e8: stp x8, x9, [sp, #0x20]
- 0xfffffff0270f00ec: mov w8, #0x310
+ 0xfffffff0270f0524: mov w8, #0x311
  0xfffffff0270f0128: add x8, x8, #0xe0b
- 0xfffffff0270f012c: mov w9, #0x315
+ 0xfffffff0270f0564: mov w9, #0x316
  0xfffffff0270f01c0: add x8, x8, #0xed6
- 0xfffffff0270f01c4: mov w9, #0x325
+ 0xfffffff0270f05fc: mov w9, #0x326
  0xfffffff0270f0208: stp x0, x8, [sp, #0x18]
- 0xfffffff0270f020c: mov w8, #0x31e
+ 0xfffffff0270f0644: mov w8, #0x31f
```
##### `0xfffffff0270eb200` → `0xfffffff0270eb634` (2283 → 2283 instrs — refs: 'key-sptm-ctrr', 'key-xnu-ctrr', 'key-exclave-original')
```diff
  0xfffffff0270ec934: adrp x0, 0xfffffff027016000
- 0xfffffff0270ec938: add x0, x0, #0xb1f
+ 0xfffffff0270ecd6c: add x0, x0, #0xc09
  0xfffffff0270ec96c: adrp x0, 0xfffffff027016000
- 0xfffffff0270ec970: add x0, x0, #0xb1f
+ 0xfffffff0270ecda4: add x0, x0, #0xc09
  0xfffffff0270ec9b4: adrp x0, 0xfffffff027016000
- 0xfffffff0270ec9b8: add x0, x0, #0xb1f
+ 0xfffffff0270ecdec: add x0, x0, #0xc09
  0xfffffff0270ed328: adrp x0, 0xfffffff027016000
- 0xfffffff0270ed32c: add x0, x0, #0xb1f
+ 0xfffffff0270ed760: add x0, x0, #0xc09
  0xfffffff0270ed360: adrp x0, 0xfffffff027016000
- 0xfffffff0270ed364: add x0, x0, #0xb1f
+ 0xfffffff0270ed798: add x0, x0, #0xc09
  0xfffffff0270ed398: adrp x0, 0xfffffff027016000
- 0xfffffff0270ed39c: add x0, x0, #0xb1f
+ 0xfffffff0270ed7d0: add x0, x0, #0xc09
  0xfffffff0270ed3d0: adrp x0, 0xfffffff027016000
- 0xfffffff0270ed3d4: add x0, x0, #0xb1f
+ 0xfffffff0270ed808: add x0, x0, #0xc09
  0xfffffff0270ed41c: adrp x0, 0xfffffff027016000
- 0xfffffff0270ed420: add x0, x0, #0xb1f
+ 0xfffffff0270ed854: add x0, x0, #0xc09
  0xfffffff0270ed4c8: adrp x0, 0xfffffff027016000
- 0xfffffff0270ed4cc: add x0, x0, #0xb1f
+ 0xfffffff0270ed900: add x0, x0, #0xc09
```
##### `0xfffffff0270c95dc` → `0xfffffff0270c9740` (97 → 97 instrs — refs: 't8110dart_set_ps_wr_dis', '/Library/Caches/com.apple.xbs/0BB8184F-FCFF-4AB5-BDF3-6B30F4', '%s: dart %s:%s:%d: Failed to set WR_DIS bit')
```diff
  0xfffffff0270c9674: cbnz w8, 0xfffffff0270c96a4
- 0xfffffff0270c9678: mov w8, #0x1469
+ 0xfffffff0270c97dc: mov w8, #0x1491
  0xfffffff0270c9684: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c9688: add x10, x10, #0x47e
+ 0xfffffff0270c97ec: add x10, x10, #0x51e
  0xfffffff0270c96b4: add x11, x8, #0x39b
- 0xfffffff0270c96b8: mov w8, #0x1455
+ 0xfffffff0270c981c: mov w8, #0x147d
  0xfffffff0270c96c4: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c96c8: add x10, x10, #0x47e
+ 0xfffffff0270c982c: add x10, x10, #0x51e
  0xfffffff0270c96e0: bl 0xfffffff0270f8abc
- 0xfffffff0270c96e4: mov w8, #0x1456
+ 0xfffffff0270c9848: mov w8, #0x147e
  0xfffffff0270c96f0: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c96f4: add x10, x10, #0x47e
+ 0xfffffff0270c9858: add x10, x10, #0x51e
  0xfffffff0270c9734: bl 0xfffffff0270f8abc
- 0xfffffff0270c9738: mov w8, #0x146b
+ 0xfffffff0270c989c: mov w8, #0x1493
  0xfffffff0270c9744: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c9748: add x10, x10, #0x47e
+ 0xfffffff0270c98ac: add x10, x10, #0x51e
```
##### `0xfffffff0270d85ec` → `0xfffffff0270d8a04` (3794 → 3794 instrs — refs: '/chosen', 'dram-base', 'dram-size')
```diff
  0xfffffff0270d8a04: adrp x8, 0xfffffff027091000
- 0xfffffff0270d8a08: str wzr, [x8, #0x4f4]
+ 0xfffffff0270d8e20: str wzr, [x8, #0x504]
  0xfffffff0270d8a0c: adrp x8, 0xfffffff027091000
- 0xfffffff0270d8a10: str wzr, [x8, #0x4f0]
+ 0xfffffff0270d8e28: str wzr, [x8, #0x500]
  0xfffffff0270d8a14: adrp x8, 0xfffffff027091000
- 0xfffffff0270d8a18: str wzr, [x8, #0x1c]
+ 0xfffffff0270d8e30: str wzr, [x8, #0x2c]
  0xfffffff0270d8a34: adrp x8, 0xfffffff027091000
- 0xfffffff0270d8a38: strb wzr, [x8, #0x518]
+ 0xfffffff0270d8e50: strb wzr, [x8, #0x528]
  0xfffffff0270d8a3c: adrp x8, 0xfffffff027091000
- 0xfffffff0270d8a40: str wzr, [x8, #0x24]
+ 0xfffffff0270d8e58: str wzr, [x8, #0x34]
  0xfffffff0270d8a64: adrp x8, 0xfffffff027091000
- 0xfffffff0270d8a68: str wzr, [x8, #0x2c]
+ 0xfffffff0270d8e80: str wzr, [x8, #0x3c]
  0xfffffff0270d9cc0: isb
- 0xfffffff0270d9cc4: str wzr, [x23, #0x14]
+ 0xfffffff0270da0dc: str wzr, [x23, #0x24]
  0xfffffff0270db804: adrp x20, 0xfffffff027104000
- 0xfffffff0270db808: strb wzr, [x20, #0xe10]
+ 0xfffffff0270dbc20: strb wzr, [x20, #0xe08]
```
##### `0xfffffff0270ca774` → `0xfffffff0270ca8d8` (540 → 540 instrs — refs: 'pte->raw', 'cur_dva', 'sid')
```diff
  0xfffffff0270caa7c: add x8, x8, #0x53e
- 0xfffffff0270caa80: mov w10, #0x10b9
+ 0xfffffff0270cabe4: mov w10, #0x10e1
  0xfffffff0270cac24: add x9, x9, #0x53e
- 0xfffffff0270cac28: mov w10, #0x10c4
+ 0xfffffff0270cad8c: mov w10, #0x10ec
  0xfffffff0270caca8: add x8, x8, #0x53e
- 0xfffffff0270cacac: mov w9, #0x1072
+ 0xfffffff0270cae10: mov w9, #0x109a
  0xfffffff0270cad70: add x8, x8, #0x546
- 0xfffffff0270cad74: mov w9, #0x107a
+ 0xfffffff0270caed8: mov w9, #0x10a2
  0xfffffff0270cae70: add x8, x8, #0x53e
- 0xfffffff0270cae74: mov w9, #0x1094
+ 0xfffffff0270cafd8: mov w9, #0x10bc
  0xfffffff0270caeb8: add x8, x8, #0x926
- 0xfffffff0270caebc: mov w9, #0x1b22
+ 0xfffffff0270cb020: mov w9, #0x1b4a
  0xfffffff0270cafc4: add x8, x8, #0x34a
- 0xfffffff0270cafc8: mov w9, #0x1084
+ 0xfffffff0270cb12c: mov w9, #0x10ac
```
##### `0xfffffff0270a3910` → `0xfffffff0270a3910` (32 → 36 instrs)
```diff
  0xfffffff0270a3960: ldrb w1, [x1]
- 0xfffffff0270a3964: cbnz w1, 0xfffffff0270a3978
+ 0xfffffff0270a3964: cbnz w1, 0xfffffff0270a3988
+ 0xfffffff0270a3968: movk x2, #0x8000, lsl #48
+ 0xfffffff0270a396c: movk x2, #0x0, lsl #32
+ 0xfffffff0270a3970: movk x2, #0x0, lsl #16
+ 0xfffffff0270a3974: movk x2, #0x0
  0xfffffff0270a3968: msr S3_6_C15_C15_1, xzr
- 0xfffffff0270a396c: msr S3_6_C15_C15_2, xzr
+ 0xfffffff0270a397c: msr S3_6_C15_C15_2, x2
```
##### `0xfffffff0270bec80` → `0xfffffff0270bede4` (472 → 472 instrs — refs: 'addr', 'nvme_validation.h', 'validate_nvme_page')
```diff
  0xfffffff0270beea4: ldr x27, [x26, #0x8]
- 0xfffffff0270beea8: ldr x8, [x24, #0x650]
+ 0xfffffff0270bf00c: ldr x8, [x24, #0x658]
  0xfffffff0270bef38: ldr x27, [x26, x21, lsl #3]
- 0xfffffff0270bef3c: ldr x8, [x24, #0x650]
+ 0xfffffff0270bf0a0: ldr x8, [x24, #0x658]
  0xfffffff0270befb0: mov x21, x24
- 0xfffffff0270befb4: ldr x8, [x24, #0x650]
+ 0xfffffff0270bf118: ldr x8, [x24, #0x658]
  0xfffffff0270befd8: strh w8, [x24, #0x2]
- 0xfffffff0270befdc: ldr x8, [x21, #0x650]
+ 0xfffffff0270bf140: ldr x8, [x21, #0x658]
  0xfffffff0270beff0: dmb st
- 0xfffffff0270beff4: ldr x8, [x21, #0x650]
+ 0xfffffff0270bf158: ldr x8, [x21, #0x658]
  0xfffffff0270bf03c: bl 0xfffffff0270a3a18
- 0xfffffff0270bf040: ldr x8, [x21, #0x650]
+ 0xfffffff0270bf1a4: ldr x8, [x21, #0x658]
```
##### `0xfffffff0270f2d70` → `0xfffffff0270f31bc` (178 → 178 instrs — refs: 'SPTM_KERNEL_ROOT_TABLE', 'max_page_count', 'page_count')
```diff
  0xfffffff0270f2e30: stp x22, x8, [sp, #0x18]
- 0xfffffff0270f2e34: mov w8, #0x406
+ 0xfffffff0270f3280: mov w8, #0x407
  0xfffffff0270f2e78: add x8, x8, #0xbe3
- 0xfffffff0270f2e7c: mov w9, #0x3aa
+ 0xfffffff0270f32c8: mov w9, #0x3ab
  0xfffffff0270f2ef0: add x8, x8, #0xc26
- 0xfffffff0270f2ef4: mov w9, #0x3e7
+ 0xfffffff0270f3340: mov w9, #0x3e8
  0xfffffff0270f2f44: add x8, x8, #0xc26
- 0xfffffff0270f2f48: mov w9, #0x3ee
+ 0xfffffff0270f3394: mov w9, #0x3ef
  0xfffffff0270f2f98: add x8, x8, #0xc26
- 0xfffffff0270f2f9c: mov w9, #0x3f5
+ 0xfffffff0270f33e8: mov w9, #0x3f6
  0xfffffff0270f2ff0: stp x23, x21, [sp, #0x18]
- 0xfffffff0270f2ff4: mov w8, #0x40e
+ 0xfffffff0270f3440: mov w8, #0x40f
```
##### `0xfffffff0270cd1c0` → `0xfffffff0270cd394` (265 → 265 instrs — refs: 't8110dart_verify_sid_config', '%s: dart %p (%s:%u): DART instance %u: SID_CONFIG[%u] 0x%08x', 't8110dart_write_dart_reg')
```diff
  0xfffffff0270cd480: add x11, x8, #0x634
- 0xfffffff0270cd484: mov w8, #0xc04
+ 0xfffffff0270cd658: mov w8, #0xc13
  0xfffffff0270cd490: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cd494: add x10, x10, #0x47e
+ 0xfffffff0270cd668: add x10, x10, #0x51e
  0xfffffff0270cd4bc: add x9, x9, #0x926
- 0xfffffff0270cd4c0: mov w10, #0x1b16
+ 0xfffffff0270cd694: mov w10, #0x1b3e
  0xfffffff0270cd570: add x8, x8, #0x4ce
- 0xfffffff0270cd574: mov w11, #0xc0e
+ 0xfffffff0270cd748: mov w11, #0xc1d
  0xfffffff0270cd5ac: add x8, x8, #0x634
- 0xfffffff0270cd5b0: mov w9, #0xc35
+ 0xfffffff0270cd784: mov w9, #0xc44
```
##### `0xfffffff0270c5918` → `0xfffffff0270c5a7c` (305 → 305 instrs — refs: 'state', 't8110dart.c', 't8110dart_enable_translation')
```diff
  0xfffffff0270c5b1c: add x8, x8, #0x634
- 0xfffffff0270c5b20: mov w9, #0x175c
+ 0xfffffff0270c5c84: mov w9, #0x1784
  0xfffffff0270c5c38: add x8, x8, #0x53e
- 0xfffffff0270c5c3c: mov w9, #0x1a36
+ 0xfffffff0270c5da0: mov w9, #0x1a5e
  0xfffffff0270c5d58: add x8, x8, #0x546
- 0xfffffff0270c5d5c: mov w11, #0x1a3e
+ 0xfffffff0270c5ec0: mov w11, #0x1a66
  0xfffffff0270c5da4: add x8, x8, #0x4ce
- 0xfffffff0270c5da8: mov w11, #0x1a31
+ 0xfffffff0270c5f0c: mov w11, #0x1a59
```
##### `0xfffffff0270cb3b0` → `0xfffffff0270cb514` (249 → 249 instrs — refs: 't8110dart_invalidate_tlb_by_dva', 'state', 't8110dart_invalidate_tlb')
```diff
  0xfffffff0270cb5dc: add x11, x8, #0x634
- 0xfffffff0270cb5e0: mov w8, #0xd51
+ 0xfffffff0270cb744: mov w8, #0xd60
  0xfffffff0270cb5ec: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cb5f0: add x10, x10, #0x47e
+ 0xfffffff0270cb754: add x10, x10, #0x51e
  0xfffffff0270cb720: add x8, x8, #0x4ce
- 0xfffffff0270cb724: mov w11, #0xcf3
+ 0xfffffff0270cb888: mov w11, #0xd02
  0xfffffff0270cb75c: add x8, x8, #0x4ce
- 0xfffffff0270cb760: mov w11, #0xd1f
+ 0xfffffff0270cb8c4: mov w11, #0xd2e
```
##### `0xfffffff0270d2dbc` → `0xfffffff0270d2fb4` (720 → 720 instrs — refs: 'apf-bypass', '%s-%d', 'vm-base')
```diff
  0xfffffff0270d35e8: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d35ec: add x10, x10, #0x47e
+ 0xfffffff0270d37e4: add x10, x10, #0x51e
  0xfffffff0270d3778: add x8, x8, #0x926
- 0xfffffff0270d377c: mov w9, #0x1b16
+ 0xfffffff0270d3974: mov w9, #0x1b3e
  0xfffffff0270d37dc: mov x8, #0x0
- 0xfffffff0270d37e0: str x0, [x24, #0x2b0]
+ 0xfffffff0270d39d8: str x0, [x24, #0x2a8]
  0xfffffff0270d3818: add x8, x8, #0x926
- 0xfffffff0270d381c: mov w9, #0x1b22
+ 0xfffffff0270d3a14: mov w9, #0x1b4a
```
##### `0xfffffff0270e71d0` → `0xfffffff0270e7600` (186 → 186 instrs — refs: 'dispatch.c', 'sptm_dispatch', '%s(%s:%d) - caller_domain(%s), domain(%s), table(%s), endpoi')
```diff
  0xfffffff0270e72c4: stp x21, x22, [sp, #0x18]
- 0xfffffff0270e72c8: mov w8, #0x6d8
+ 0xfffffff0270e76f8: mov w8, #0x6d9
  0xfffffff0270e7324: add x8, x8, #0xbeb
- 0xfffffff0270e7328: mov w9, #0x115
+ 0xfffffff0270e7758: mov w9, #0x116
  0xfffffff0270e73b4: stp x21, x23, [sp, #0x18]
- 0xfffffff0270e73b8: mov w8, #0x709
+ 0xfffffff0270e77e8: mov w8, #0x70a
  0xfffffff0270e7450: stp x22, x23, [sp, #0x18]
- 0xfffffff0270e7454: mov w8, #0x6f4
+ 0xfffffff0270e7884: mov w8, #0x6f5
```
##### `0xfffffff0270ef8c0` → `0xfffffff0270efcf8` (136 → 136 instrs — refs: 'sptm_last_phys', 'sptm_first_phys', 'root_pt')
```diff
  0xfffffff0270ef9bc: add x8, x8, #0x6dc
- 0xfffffff0270ef9c0: mov w9, #0x358
+ 0xfffffff0270efdf8: mov w9, #0x359
  0xfffffff0270efa04: stp x8, x9, [sp, #0x20]
- 0xfffffff0270efa08: mov w8, #0x361
+ 0xfffffff0270efe40: mov w8, #0x362
  0xfffffff0270efa50: add x8, x8, #0x6dc
- 0xfffffff0270efa54: mov w9, #0x371
+ 0xfffffff0270efe8c: mov w9, #0x372
  0xfffffff0270efa98: stp x19, x8, [sp, #0x18]
- 0xfffffff0270efa9c: mov w8, #0x378
+ 0xfffffff0270efed4: mov w8, #0x379
```
##### `0xfffffff0270efae0` → `0xfffffff0270eff18` (157 → 157 instrs — refs: 'SPTM_KERNEL_ROOT_TABLE', 'sptm_validation.h', 'validate_aligned_vaddr')
```diff
  0xfffffff0270efbb8: stp x8, x20, [sp, #0x20]
- 0xfffffff0270efbbc: mov w8, #0x201
+ 0xfffffff0270efff4: mov w8, #0x202
  0xfffffff0270efc68: add x10, x10, #0x668
- 0xfffffff0270efc6c: mov w11, #0x1e1
+ 0xfffffff0270f00a4: mov w11, #0x1e2
  0xfffffff0270efcb4: add x8, x8, #0x984
- 0xfffffff0270efcb8: mov w9, #0x1ef
+ 0xfffffff0270f00f0: mov w9, #0x1f0
  0xfffffff0270efd08: stp x21, x20, [sp, #0x20]
- 0xfffffff0270efd0c: mov w8, #0x209
+ 0xfffffff0270f0144: mov w8, #0x20a
```
##### `0xfffffff0270f0268` → `0xfffffff0270f06a0` (105 → 105 instrs — refs: 'shared_root_pt', 'sptm_validation.h', 'acquire_shared_root_pt')
```diff
  0xfffffff0270f02e4: add x8, x8, #0xd18
- 0xfffffff0270f02e8: mov w9, #0x2a1
+ 0xfffffff0270f0720: mov w9, #0x2a2
  0xfffffff0270f0338: add x8, x8, #0xd18
- 0xfffffff0270f033c: mov w9, #0x2a7
+ 0xfffffff0270f0774: mov w9, #0x2a8
  0xfffffff0270f0380: stp x8, x9, [sp, #0x20]
- 0xfffffff0270f0384: mov w8, #0x2b0
+ 0xfffffff0270f07bc: mov w8, #0x2b1
  0xfffffff0270f03c4: stp x0, x8, [sp, #0x18]
- 0xfffffff0270f03c8: mov w8, #0x2b6
+ 0xfffffff0270f0800: mov w8, #0x2b7
```
##### `0xfffffff0270f040c` → `0xfffffff0270f0844` (734 → 734 instrs — refs: 'crt_mapcnt_inc', 'release_shared_root_pt', 'release_root_pt')
```diff
  0xfffffff0270f08dc: str x9, [sp, #0x30]
- 0xfffffff0270f08e0: mov w9, #0x199
+ 0xfffffff0270f0d18: mov w9, #0x19a
  0xfffffff0270f0928: add x8, x8, #0x984
- 0xfffffff0270f092c: mov w9, #0x24d
+ 0xfffffff0270f0d64: mov w9, #0x24e
  0xfffffff0270f09d8: add x8, x8, #0x984
- 0xfffffff0270f09dc: mov w9, #0x25c
+ 0xfffffff0270f0e14: mov w9, #0x25d
  0xfffffff0270f09f8: add x8, x8, #0x984
- 0xfffffff0270f09fc: mov w9, #0x261
+ 0xfffffff0270f0e34: mov w9, #0x262
```
##### `0xfffffff0270f2184` → `0xfffffff0270f25d0` (106 → 106 instrs — refs: 'surt_frame', 'sptm_validation.h', 'acquire_surt_frame')
```diff
  0xfffffff0270f2204: add x8, x8, #0xa4a
- 0xfffffff0270f2208: mov w9, #0x62a
+ 0xfffffff0270f2654: mov w9, #0x62b
  0xfffffff0270f2258: add x8, x8, #0xa4a
- 0xfffffff0270f225c: mov w9, #0x630
+ 0xfffffff0270f26a8: mov w9, #0x631
  0xfffffff0270f22a0: stp x9, x10, [sp, #0x20]
- 0xfffffff0270f22a4: mov w9, #0x639
+ 0xfffffff0270f26f0: mov w9, #0x63a
  0xfffffff0270f22e4: stp x0, x8, [sp, #0x18]
- 0xfffffff0270f22e8: mov w8, #0x63f
+ 0xfffffff0270f2734: mov w8, #0x640
```
##### `0xfffffff0270f6b5c` → `0xfffffff0270f6fa8` (105 → 105 instrs — refs: 'stage2_root_pt', 'sptm_validation.h', 'acquire_stage2_root_pt')
```diff
  0xfffffff0270f6bd8: add x8, x8, #0x11
- 0xfffffff0270f6bdc: mov w9, #0x275
+ 0xfffffff0270f7028: mov w9, #0x276
  0xfffffff0270f6c2c: add x8, x8, #0x11
- 0xfffffff0270f6c30: mov w9, #0x27b
+ 0xfffffff0270f707c: mov w9, #0x27c
  0xfffffff0270f6c74: stp x8, x9, [sp, #0x20]
- 0xfffffff0270f6c78: mov w8, #0x284
+ 0xfffffff0270f70c4: mov w8, #0x285
  0xfffffff0270f6cb8: stp x0, x8, [sp, #0x18]
- 0xfffffff0270f6cbc: mov w8, #0x28a
+ 0xfffffff0270f7108: mov w8, #0x28b
```
##### `0xfffffff0270b6df4` → `0xfffffff0270b6f58` (214 → 214 instrs — refs: 'cputrace_va_get_stream_base', "%s: assert '!(size_limit >> PROD_TRC_STRM_BASE_VALID_BASE)' ", 'cputrace_mode_bits()')
```diff
  0xfffffff0270b6ed8: bl 0xfffffff0270f8abc
- 0xfffffff0270b6edc: ldr x9, [x8, #0x220]
+ 0xfffffff0270b7040: ldr x9, [x8, #0x230]
  0xfffffff0270b6f1c: orr w9, w10, w9, lsl #1
- 0xfffffff0270b6f20: ldr x8, [x8, #0x220]
+ 0xfffffff0270b7084: ldr x8, [x8, #0x230]
  0xfffffff0270b70e4: b 0xfffffff0270b6fa8
- 0xfffffff0270b70e8: ldr x8, [x8, #0x220]
+ 0xfffffff0270b724c: ldr x8, [x8, #0x230]
```
##### `0xfffffff0270b84d0` → `0xfffffff0270b8634` (67 → 67 instrs — refs: 'chosen/hibernation', '/Library/Caches/com.apple.xbs/0BB8184F-FCFF-4AB5-BDF3-6B30F4', 'chosen/hibernation node not found in DT for key')
```diff
  0xfffffff0270b8518: adrp x0, 0xfffffff027007000
- 0xfffffff0270b851c: add x0, x0, #0xbe6
+ 0xfffffff0270b8680: add x0, x0, #0xc86
  0xfffffff0270b8578: adrp x0, 0xfffffff027007000
- 0xfffffff0270b857c: add x0, x0, #0xbe6
+ 0xfffffff0270b86e0: add x0, x0, #0xc86
  0xfffffff0270b85a0: adrp x0, 0xfffffff027007000
- 0xfffffff0270b85a4: add x0, x0, #0xbe6
+ 0xfffffff0270b8708: add x0, x0, #0xc86
```
##### `0xfffffff0270c44b8` → `0xfffffff0270c461c` (196 → 196 instrs — refs: 't8110dart_write_dart_reg', '%s: dart %p (%s:%u): Invalid DART instance %u', 'pio_write_verify_llc_err_inf_nrec')
```diff
  0xfffffff0270c46c8: add x9, x9, #0x53e
- 0xfffffff0270c46cc: mov w10, #0x18dd
+ 0xfffffff0270c4830: mov w10, #0x1905
  0xfffffff0270c4714: add x9, x9, #0x53e
- 0xfffffff0270c4718: mov w10, #0x18e2
+ 0xfffffff0270c487c: mov w10, #0x190a
  0xfffffff0270c4790: add x9, x9, #0x4ce
- 0xfffffff0270c4794: mov w11, #0x18da
+ 0xfffffff0270c48f8: mov w11, #0x1902
```
##### `0xfffffff0270c5ecc` → `0xfffffff0270c6030` (279 → 279 instrs — refs: 't8110dart_read_dart_reg', 't8110dart_write_dart_reg', '%s: dart %p (%s:%u): Invalid DART instance %u')
```diff
  0xfffffff0270c617c: add x9, x9, #0x53e
- 0xfffffff0270c6180: mov w10, #0x1a15
+ 0xfffffff0270c62e4: mov w10, #0x1a3d
  0xfffffff0270c6278: add x8, x8, #0x546
- 0xfffffff0270c627c: mov w11, #0x1a1d
+ 0xfffffff0270c63e0: mov w11, #0x1a45
  0xfffffff0270c62f0: add x8, x8, #0x4ce
- 0xfffffff0270c62f4: mov w11, #0x1a10
+ 0xfffffff0270c6458: mov w11, #0x1a38
```
</details>

#### Added Functions (2)

| New VA | Instrs | Referenced Strings |
| :--- | ---: | :--- |
| `0xfffffff0270b2ba8` | `153` | `bootstrap_stage_enforce_before`, `%s: Unexpected bootstrap stages reached. Expected: %p, Actual: %…`, `page_count`, `base_addr`, +9 more |
| `0xfffffff0270b2e0c` | `52` | `bootstrap_stage_enforce_after`, `%s: Expected bootstrap stages not reached. Expected: %p, Actual:…`, `sptm_init.c`, `sptm_remap_region_rnx`, +1 more |
