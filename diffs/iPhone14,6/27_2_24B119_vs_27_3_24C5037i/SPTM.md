# SPTM High-Level Diff: 27.2 (24B119) → 27.3 beta (24C5037i)

| Property | Old | New |
| :--- | :--- | :--- |
| **Binary Name** | `sptm.t8110.release` | `sptm.t8110.release` |
| **UUID** | `D7CE35B7-C651-3B77-A017-1CA621CC00FA` | `E0458013-A25F-3392-9B8E-2454C3F7A069` |
| **File Size** | `1,212,448` B | `1,212,448` B |
| **Semantic Strings** | `2475` | `2482` (+9 / -2) |

## Segment & Section Deltas

| Section | Old Size | New Size | Delta |
| :--- | ---: | ---: | ---: |
| `__TEXT.__cstring` | `0x15276` (86646) | `0x15360` (86880) | `+234` |
| `__TEXT.__const` | `0xa74` (2676) | `0xa74` (2676) | `0` |
| `__TEXT.__binname` | `0x40` (64) | `0x40` (64) | `0` |
| `__TEXT.__chain_starts` | `0x14` (20) | `0x14` (20) | `0` |
| `__DATA_CONST.__const` | `0x7b00` (31488) | `0x7b00` (31488) | `0` |
| `__LATE_CONST.__late_const` | `0x70840` (460864) | `0x70840` (460864) | `0` |
| `__TEXT_EXEC.__text` | `0x5c968` (379240) | `0x5cdac` (380332) | `+1092` |
| `__TEXT_EXEC.__exc` | `0x2000` (8192) | `0x2000` (8192) | `0` |
| `__LAST.__pinst` | `0xc` (12) | `0xc` (12) | `0` |
| `__DATA.__data` | `0xf` (15) | `0xf` (15) | `0` |
| `__DATA.__auth_ptr` | `0x18` (24) | `0x18` (24) | `0` |
| `__DATA.__bss` | `0x5fa8` (24488) | `0x5fa8` (24488) | `0` |
| `__DATA.__common` | `0xb488` (46216) | `0xb488` (46216) | `0` |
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

- **Functions**: `634` → `636` (`identical=517`, `changed=117`, `added=2`, `removed=0`)

#### Changed Functions

| Old VA | New VA | Instrs (Old → New) | Changed Ops | Referenced Strings |
| :--- | :--- | :---: | ---: | :--- |
| `0xfffffff0270b2540` | `0xfffffff0270b2540` | `271 → 146` | `70` | `sptm_slide_region`, `%s: Number of supported PAPT ranges has been exhausted`, `target_papt.num_mappings`, `target_papt.start`, +12 more |
| `0xfffffff0270ed854` | `0xfffffff0270edc84` | `319 → 324` | `33` | `supported_geometries[stage]`, `stage`, `attr_idx`, `sptm_validation.h`, +23 more |
| `0xfffffff0270d4e3c` | `0xfffffff0270d4fe0` | `79 → 235` | `26` | `bootstrap_stage_enforce_before`, `%s: Unexpected bootstrap stages reached. Expected: %p, Actual: %…`, `bootstrap_register_papt_range`, `%s: (range %s): Invalid bootstrap type %u`, +6 more |
| `0xfffffff0270b4444` | `0xfffffff0270b4584` | `293 → 302` | `23` | `/cpus`, `die-id`, `cpu_lock_system_registers`, `%s: didn't skip late PIO lockdown for non cluster master.`, +3 more |
| `0xfffffff0270ca7e0` | `0xfffffff0270ca9b4` | `688 → 696` | `17` | `target_level`, `level`, `tte->raw`, `t8110dart.c`, +24 more |
| `0xfffffff0270d0c5c` | `0xfffffff0270d0e50` | `288 → 268` | `17` | `t8110dart_validate_carveout_table`, `%s: dart %p (%s:%u): SID %u level %hhu table PA %#llx falls outs…`, `t8110dart_carveout_phys_to_papt`, `%s: dart %p (%s:%u): Unable to convert secure carveout physical …`, +4 more |
| `0xfffffff0270c8a9c` | `0xfffffff0270c8c00` | `1063 → 1063` | `14` | `addr`, `t8110dart.c`, `t8110dart_addr_to_te_phy`, `%s(%s:%d) - %s(%#llx)\n`, +44 more |
| `0xfffffff0270c9b38` | `0xfffffff0270c9c9c` | `568 → 596` | `14` | `target_level`, `level`, `ttes[level]->raw`, `t8110dart.c`, +23 more |
| `0xfffffff0270cba20` | `0xfffffff0270cbc14` | `943 → 943` | `14` | `/chosen`, `debug-enabled`, `dart-clock-protection`, `dart-ps-wr-dis-entries`, +19 more |
| `0xfffffff0270cc8dc` | `0xfffffff0270ccad0` | `3378 → 3378` | `14` | `dart-id`, `name`, `dart-sep`, `txm-secure-channel-base`, +167 more |
| `0xfffffff0270ddf04` | `0xfffffff0270de318` | `256 → 262` | `14` | `sptm_types.c`, `shared_region_alloc`, `%s(%s:%d)`, `supported_geometries[stage]`, +19 more |
| `0xfffffff0270e4404` | `0xfffffff0270e4834` | `1773 → 1773` | `14` | `/Library/Caches/com.apple.xbs/0BB8184F-FCFF-4AB5-BDF3-6B30F4979E…`, `Could not find device tree in handoff region`, `!(io_range->flags & HIB_PHYS_RANGE_FLAG_PROHIBITED)`, `chosen/memory-map`, +54 more |
| `0xfffffff0270c5358` | `0xfffffff0270c54bc` | `1504 → 1504` | `12` | `state->power_state`, `dart_id`, `t8110dart.c`, `sptm_t8110dart_powerup`, +64 more |
| `0xfffffff0270c6dc4` | `0xfffffff0270c6f28` | `792 → 792` | `10` | `t8110dart_read_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `down`, `sptm_t8110dart_disable_clock_protection`, +38 more |
| `0xfffffff0270e7188` | `0xfffffff0270e75b8` | `2219 → 2219` | `10` | `key-sptm-ctrr`, `key-xnu-ctrr`, `key-exclave-original`, `key-exclave`, +37 more |
| `0xfffffff0270eb9b8` | `0xfffffff0270ebde8` | `288 → 288` | `9` | `sptm_last_phys`, `sptm_first_phys`, `user_root_pt`, `sptm_validation.h`, +13 more |
| `0xfffffff0270c6ad8` | `0xfffffff0270c6c3c` | `80 → 80` | `8` | `t8110dart_set_ps_wr_dis`, `/Library/Caches/com.apple.xbs/0BB8184F-FCFF-4AB5-BDF3-6B30F4979E…`, `%s: dart %s:%s:%d: Failed to set WR_DIS bit`, `dart_ps_wr_dis_map`, +4 more |
| `0xfffffff0270c7a24` | `0xfffffff0270c7b88` | `534 → 534` | `7` | `pte->raw`, `cur_dva`, `sid`, `dart_id`, +24 more |
| `0xfffffff0270a3f08` | `0xfffffff0270a3f08` | `32 → 36` | `6` | — |
| `0xfffffff0270d92b8` | `0xfffffff0270d96cc` | `3344 → 3344` | `6` | `/`, `/defaults`, `pmap-io-ranges`, `dynamic iboot`, +93 more |
| `0xfffffff0270ee878` | `0xfffffff0270eecbc` | `178 → 178` | `6` | `SPTM_KERNEL_ROOT_TABLE`, `max_page_count`, `page_count`, `sptm_validation.h`, +12 more |
| `0xfffffff0270ca418` | `0xfffffff0270ca5ec` | `242 → 242` | `5` | `t8110dart_verify_sid_config`, `%s: dart %p (%s:%u): DART instance %u: SID_CONFIG[%u] 0x%08x doe…`, `t8110dart_write_dart_reg`, `t8110dart_read_dart_reg`, +17 more |
| `0xfffffff0270c33a8` | `0xfffffff0270c350c` | `281 → 281` | `4` | `t8110dart_verify_sid_shadow_config`, `%s: dart %p (%s:%u): DART instance %u: TTBR[%u] 0x%08x does not …`, `state`, `t8110dart.c`, +18 more |
| `0xfffffff0270c8648` | `0xfffffff0270c87ac` | `241 → 241` | `4` | `t8110dart_invalidate_tlb_by_dva`, `state`, `t8110dart_invalidate_tlb`, `/Library/Caches/com.apple.xbs/0BB8184F-FCFF-4AB5-BDF3-6B30F4979E…`, +13 more |
| `0xfffffff0270e32d8` | `0xfffffff0270e3704` | `185 → 185` | `4` | `dispatch.c`, `sptm_dispatch`, `%s(%s:%d) - caller_domain(%s), domain(%s), table(%s), endpoint_i…`, `64`, +7 more |
| `0xfffffff0270eb490` | `0xfffffff0270eb8c0` | `136 → 136` | `4` | `sptm_last_phys`, `sptm_first_phys`, `root_pt`, `sptm_validation.h`, +7 more |
| `0xfffffff0270eb6b0` | `0xfffffff0270ebae0` | `157 → 157` | `4` | `SPTM_KERNEL_ROOT_TABLE`, `sptm_validation.h`, `validate_aligned_vaddr`, `%s(%s:%d) - root_pt_fte(%p), root_pt_fte->type(%s), aligned_vadd…`, +7 more |
| `0xfffffff0270ebe38` | `0xfffffff0270ec268` | `105 → 105` | `4` | `shared_root_pt`, `sptm_validation.h`, `acquire_shared_root_pt`, `%s(%s:%d) - %s(%#llx)\n`, +6 more |
| `0xfffffff0270ebfdc` | `0xfffffff0270ec40c` | `734 → 734` | `4` | `crt_mapcnt_inc`, `release_shared_root_pt`, `release_root_pt`, `cpu_root_table_tsd`, +40 more |
| `0xfffffff0270edd50` | `0xfffffff0270ee194` | `106 → 106` | `4` | `surt_frame`, `sptm_validation.h`, `acquire_surt_frame`, `%s(%s:%d) - %s(%#llx)\n`, +6 more |
| `0xfffffff0270f267c` | `0xfffffff0270f2ac0` | `105 → 105` | `4` | `stage2_root_pt`, `sptm_validation.h`, `acquire_stage2_root_pt`, `%s(%s:%d) - %s(%#llx)\n`, +6 more |
| `0xfffffff0270b8058` | `0xfffffff0270b81bc` | `67 → 67` | `3` | `chosen/hibernation`, `/Library/Caches/com.apple.xbs/0BB8184F-FCFF-4AB5-BDF3-6B30F4979E…`, `chosen/hibernation node not found in DT for key`, `key has unexpected size`, +2 more |
| `0xfffffff0270c2300` | `0xfffffff0270c2464` | `157 → 157` | `3` | `t8110dart_write_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `dart_id`, `t8110dart_validation.h`, +11 more |
| `0xfffffff0270c38fc` | `0xfffffff0270c3a60` | `252 → 252` | `3` | `t8110dart_write_dart_reg`, `t8110dart_read_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `dart_id`, +15 more |
| `0xfffffff0270c827c` | `0xfffffff0270c83e0` | `243 → 243` | `3` | `level`, `tte->raw`, `t8110dart.c`, `t8110dart_walk_tables`, +7 more |
| `0xfffffff0270cff74` | `0xfffffff0270d0168` | `720 → 720` | `3` | `apf-bypass`, `%s-%d`, `vm-base`, `vm-size`, +33 more |
| `0xfffffff0270e2618` | `0xfffffff0270e2a44` | `195 → 195` | `3` | `table_id`, `sptm_validation.h`, `validate_sptm_dispatch_table_id`, `%s(%s:%d) - %s(%#llx)\n`, +12 more |
| `0xfffffff0270e2b54` | `0xfffffff0270e2f80` | `369 → 369` | `3` | `dispatch.c`, `dispatch_state_machine`, `%s(%s:%d) - txm_stack(%#llx), phys_type(%u), domain(%s), table(%…`, `INVALID_DISPATCH_STATE`, +20 more |
| `0xfffffff0270e35bc` | `0xfffffff0270e39e8` | `104 → 104` | `3` | `dispatch.c`, `dispatch_cmd_call_from_xnu_handler`, `%s(%s:%d) - caller_domain(%s), domain_id(%u), table(%s), endpoin…`, `SPTM_DISPATCH_TABLE_XNU_BOOTSTRAP`, +2 more |
| `0xfffffff0270e3c50` | `0xfffffff0270e4080` | `176 → 176` | `3` | `get_callee_state`, `%s: [SPTM Dispatch] Invalid hop count in get_callee_state. hop_c…`, `dispatch_cmd_handler`, `%s: Invalid calling_exec_mode %u`, +4 more |
| `0xfffffff0270e3f40` | `0xfffffff0270e4370` | `23 → 23` | `3` | — |
| `0xfffffff0270ea988` | `0xfffffff0270eadb8` | `706 → 706` | `3` | `page_paddr`, `sptm.c`, `sptm_map_page`, `%s(%s:%d) - %s(%#llx)\n`, +28 more |
| `0xfffffff0270f33e4` | `0xfffffff0270f3828` | `157 → 157` | `3` | `jop_key`, `discriminator`, `key`, `value`, +15 more |
| `0xfffffff0270f3798` | `0xfffffff0270f3bdc` | `232 → 232` | `3` | `XNU_DEFAULT`, `sptm_guest_dispatch`, `%s: per-cpu last_avncr_paddr already set (%llx)`, `sptm.c`, +15 more |
| `0xfffffff0270b2a70` | `0xfffffff0270b2bb0` | `70 → 70` | `2` | `sptm_cpu_id`, `sptm_init.c`, `sptm_output_area`, `%s(%s:%d) - %s(%#llx)\n`, +4 more |
| `0xfffffff0270b8d14` | `0xfffffff0270b8e78` | `378 → 378` | `2` | `/Library/Caches/com.apple.xbs/0BB8184F-FCFF-4AB5-BDF3-6B30F4979E…`, `key is all-zero`, `key not found in DT`, `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…` |
| `0xfffffff0270c1fb0` | `0xfffffff0270c2114` | `147 → 147` | `2` | `t8110dart_read_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `state`, `t8110dart_poll`, +6 more |
| `0xfffffff0270c2260` | `0xfffffff0270c23c4` | `40 → 40` | `2` | `state`, `t8110dart_write_dart_reg`, `/Library/Caches/com.apple.xbs/0BB8184F-FCFF-4AB5-BDF3-6B30F4979E…`, `%s: dart %s:%s:%d: %s == NULL`, +2 more |
| `0xfffffff0270c2574` | `0xfffffff0270c26d8` | `134 → 134` | `2` | `dart_id`, `t8110dart_validation.h`, `validate_t8110dart_dart_id`, `%s(%s:%d) - %s(%#llx)\n`, +6 more |
| `0xfffffff0270c3844` | `0xfffffff0270c39a8` | `17 → 17` | `2` | `state`, `t8110dart_sid_is_valid`, `/Library/Caches/com.apple.xbs/0BB8184F-FCFF-4AB5-BDF3-6B30F4979E…`, `%s: dart %s:%s:%d: %s == NULL`, +1 more |
| `0xfffffff0270c38b8` | `0xfffffff0270c3a1c` | `17 → 17` | `2` | `state`, `t8110dart_sid_is_valid_apf_remap`, `/Library/Caches/com.apple.xbs/0BB8184F-FCFF-4AB5-BDF3-6B30F4979E…`, `%s: dart %s:%s:%d: %s == NULL`, +1 more |
| `0xfffffff0270c3cec` | `0xfffffff0270c3e50` | `1225 → 1225` | `2` | `t8110dart_init_instance`, `%s: dart %p (%s:%u): DART instance %u uses dual-vc-llt-workaroun…`, `%s: dart %p (%s:%u): DART instance %u: APF slice %u uses invalid…`, `%s: dart %p (%s:%u): DART instance %u: Invalid APF slice %u rang…`, +54 more |
| `0xfffffff0270c5128` | `0xfffffff0270c528c` | `71 → 71` | `2` | `state`, `t8110dart_verify_bypass`, `/Library/Caches/com.apple.xbs/0BB8184F-FCFF-4AB5-BDF3-6B30F4979E…`, `%s: dart %s:%s:%d: %s == NULL`, +4 more |
| `0xfffffff0270c5244` | `0xfffffff0270c53a8` | `69 → 69` | `2` | `state`, `t8110dart_read_dapf_reg`, `/Library/Caches/com.apple.xbs/0BB8184F-FCFF-4AB5-BDF3-6B30F4979E…`, `%s: dart %s:%s:%d: %s == NULL`, +5 more |
| `0xfffffff0270c6c18` | `0xfffffff0270c6d7c` | `53 → 53` | `2` | `state`, `t8110dart_write_dapf_reg`, `/Library/Caches/com.apple.xbs/0BB8184F-FCFF-4AB5-BDF3-6B30F4979E…`, `%s: dart %s:%s:%d: %s == NULL`, +3 more |
| `0xfffffff0270c6cec` | `0xfffffff0270c6e50` | `54 → 54` | `2` | `state`, `t8110dart_read_dart_reg`, `/Library/Caches/com.apple.xbs/0BB8184F-FCFF-4AB5-BDF3-6B30F4979E…`, `%s: dart %s:%s:%d: %s == NULL`, +4 more |
| `0xfffffff0270cfda4` | `0xfffffff0270cff98` | `41 → 41` | `2` | `state`, `dart_assert_prop_size`, `/Library/Caches/com.apple.xbs/0BB8184F-FCFF-4AB5-BDF3-6B30F4979E…`, `%s: dart %s:%s:%d: %s == NULL`, +3 more |
| `0xfffffff0270d1760` | `0xfffffff0270d1904` | `239 → 239` | `2` | `width`, `paddr`, `sptm_io.c`, `sptm_iofilter_protected_write`, +15 more |
| `0xfffffff0270dce34` | `0xfffffff0270dd248` | `84 → 84` | `2` | `sptm_validation.h`, `validate_sk_flags`, `%s(%s:%d) - sk_flags(%u), new_type(%s)\n`, `cpu_page_tsd`, +2 more |
| `0xfffffff0270e3a8c` | `0xfffffff0270e3eb8` | `50 → 51` | `2` | — |
| … | … | … | … | _57 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 117)</i></summary>

##### `0xfffffff0270b2540` → `0xfffffff0270b2540` (271 → 146 instrs — refs: 'sptm_slide_region', '%s: Number of supported PAPT ranges has been exhausted', 'target_papt.num_mappings')
```diff
  0xfffffff0270b2540: pacibsp
- 0xfffffff0270b2544: sub sp, sp, #0x90
- 0xfffffff0270b2548: stp x26, x25, [sp, #0x40]
- 0xfffffff0270b254c: stp x24, x23, [sp, #0x50]
- 0xfffffff0270b2550: stp x22, x21, [sp, #0x60]
- 0xfffffff0270b2554: stp x20, x19, [sp, #0x70]
- 0xfffffff0270b2558: stp x29, x30, [sp, #0x80]
- 0xfffffff0270b255c: add x29, sp, #0x80
- 0xfffffff0270b2560: adrp x8, 0xfffffff027106000
- 0xfffffff0270b2564: add x8, x8, #0x40
- 0xfffffff0270b2568: ldapr x9, [x8]
- 0xfffffff0270b256c: tbnz w9, #0x11, 0xfffffff0270b27c8
- 0xfffffff0270b2570: mov x20, x1
- 0xfffffff0270b2574: mov x19, x0
- 0xfffffff0270b2578: cbz w20, 0xfffffff0270b27ec
- 0xfffffff0270b257c: adrp x8, 0xfffffff027090000
- 0xfffffff0270b2580: ldr x10, [x8, #0xff8]
+ 0xfffffff0270b2544: sub sp, sp, #0xa0
+ 0xfffffff0270b2548: stp x24, x23, [sp, #0x60]
+ 0xfffffff0270b254c: stp x22, x21, [sp, #0x70]
+ 0xfffffff0270b2550: stp x20, x19, [sp, #0x80]
+ 0xfffffff0270b2554: stp x29, x30, [sp, #0x90]
+ 0xfffffff0270b2558: add x29, sp, #0x90
+ 0xfffffff0270b255c: mov x2, x1
+ 0xfffffff0270b2560: mov x1, x0
+ 0xfffffff0270b2564: movi.2d v0, #0000000000000000
+ 0xfffffff0270b2568: stp q0, q0, [sp, #0x40]
+ 0xfffffff0270b256c: add x0, sp, #0x40
+ 0xfffffff0270b2570: mov w3, #0x37
+ 0xfffffff0270b2574: bl 0xfffffff0270b2788
+ 0xfffffff0270b2578: ldp x20, x22, [sp, #0x40]
+ 0xfffffff0270b257c: sub x8, x22, x20
+ 0xfffffff0270b2580: adrp x9, 0xfffffff027091000
+ 0xfffffff0270b2584: ldr x9, [x9, #0x4d8]
  0xfffffff0270b2584: adrp x21, 0xfffffff027101000
- 0xfffffff0270b2588: ldr x9, [x21, #0xeb0]
- 0xfffffff0270b258c: mov w8, w20
- 0xfffffff0270b2590: cmp x19, x10
- 0xfffffff0270b2594: ccmp x19, x9, #0x2, hs
- 0xfffffff0270b2598: b.hs 0xfffffff0270b280c
- 0xfffffff0270b259c: lsl x22, x8, #14
- 0xfffffff0270b25a0: adds x23, x19, x22
- 0xfffffff0270b25a4: b.hs 0xfffffff0270b282c
- 0xfffffff0270b25a8: sub x11, x23, #0x1
- 0xfffffff0270b25ac: cmp x11, x10
- 0xfffffff0270b25b0: ccmp x11, x9, #0x2, hs
- 0xfffffff0270b25b4: b.hs 0xfffffff0270b284c
- 0xfffffff0270b25b8: sub w10, w20, #0x40, lsl #12
- 0xfffffff0270b25bc: cmn w10, #0x40, lsl #12
- 0xfffffff0270b25c0: b.ls 0xfffffff0270b2890
- 0xfffffff0270b25c4: tst x19, #0x3fff
- 0xfffffff0270b25c8: b.ne 0xfffffff0270b28d8
- 0xfffffff0270b25cc: sub x10, x23, x19
- 0xfffffff0270b25d0: adrp x11, 0xfffffff027091000
- 0xfffffff0270b25d4: ldr x11, [x11, #0x4d8]
- 0xfffffff0270b25d8: sub x9, x11, x9
- 0xfffffff0270b25dc: cmp x10, x9
- 0xfffffff0270b25e0: b.hs 0xfffffff0270b28f8
- 0xfffffff0270b25e4: adrp x24, 0xfffffff027101000
- 0xfffffff0270b25e8: ldr w9, [x24, #0x220]
- 0xfffffff0270b25ec: cbz w9, 0xfffffff0270b295c
- 0xfffffff0270b25f0: mov x10, #0x0
- 0xfffffff0270b25f4: mov x26, #0x0
- 0xfffffff0270b25f8: adrp x25, 0xfffffff027101000
- 0xfffffff0270b25fc: add x25, x25, #0x228
- 0xfffffff0270b2600: b 0xfffffff0270b2610
- 0xfffffff0270b2604: add x10, x10, #0x1
- 0xfffffff0270b2608: subs x9, x9, #0x1
- 0xfffffff0270b260c: b.eq 0xfffffff0270b2648
- 0xfffffff0270b2610: add x12, x10, x10, lsl #2
- 0xfffffff0270b2614: add x11, x25, x12, lsl #3
- 0xfffffff0270b2618: eor x16, x25, x11
- 0xfffffff0270b261c: tst x16, #0xffc0000000000000
- 0xfffffff0270b2620: b.eq 0xfffffff0270b2628
- 0xfffffff0270b2624: movk x11, #0xc8a2, lsl #48
- 0xfffffff0270b2628: ldr x12, [x11, #0x18]
- 0xfffffff0270b262c: cmp x19, x12
- 0xfffffff0270b2630: b.lo 0xfffffff0270b2604
- 0xfffffff0270b2634: ldr w13, [x11, #0x20]
- 0xfffffff0270b2638: add x12, x12, x13, lsl #14
- 0xfffffff0270b263c: cmp x23, x12
- 0xfffffff0270b2640: csel x26, x26, x11, hi
- 0xfffffff0270b2644: b 0xfffffff0270b2604
- 0xfffffff0270b2648: cbz x26, 0xfffffff0270b295c
- 0xfffffff0270b264c: ldrb w9, [x26, #0x24]
- 0xfffffff0270b2650: tbz w9, #0x4, 0xfffffff0270b2918
- 0xfffffff0270b2654: mov x0, x19
- 0xfffffff0270b2658: mov x1, x20
+ 0xfffffff0270b258c: ldr x10, [x21, #0xeb0]
+ 0xfffffff0270b2590: sub x9, x9, x10
+ 0xfffffff0270b2594: cmp x8, x9
+ 0xfffffff0270b2598: b.hs 0xfffffff0270b2720
+ 0xfffffff0270b259c: ldr x23, [sp, #0x50]
+ 0xfffffff0270b25a0: ldr w19, [sp, #0x58]
+ 0xfffffff0270b25a4: ldrb w8, [x23, #0x24]
+ 0xfffffff0270b25a8: tbz w8, #0x4, 0xfffffff0270b2744
+ 0xfffffff0270b25ac: mov x0, x20
+ 0xfffffff0270b25b0: mov x1, x19
  ... (70 changed ops total, truncated)
```
##### `0xfffffff0270ed854` → `0xfffffff0270edc84` (319 → 324 instrs — refs: 'supported_geometries[stage]', 'stage', 'attr_idx')
```diff
  0xfffffff0270ed88c: cmp w8, #0xf
- 0xfffffff0270ed890: b.hs 0xfffffff0270eda80
+ 0xfffffff0270edcc0: b.hs 0xfffffff0270edf18
  0xfffffff0270ed8c0: ldapr x9, [x9]
- 0xfffffff0270ed8c4: tbz w9, #0x8, 0xfffffff0270edabc
+ 0xfffffff0270edcf4: tbz w9, #0x8, 0xfffffff0270edf54
  0xfffffff0270ed954: cmp w9, #0x0
- 0xfffffff0270ed958: b.ne 0xfffffff0270edad4
+ 0xfffffff0270edd88: b.ne 0xfffffff0270edf6c
  0xfffffff0270ed95c: ldrb w9, [x24, #0x10]
- 0xfffffff0270ed960: tbnz w9, #0x0, 0xfffffff0270edb28
+ 0xfffffff0270edd90: tbnz w9, #0x0, 0xfffffff0270edfc0
  0xfffffff0270ed98c: cmp w9, #0x7
- 0xfffffff0270ed990: b.ne 0xfffffff0270edb6c
+ 0xfffffff0270eddc0: b.ne 0xfffffff0270ee004
  0xfffffff0270ed9b0: and x8, x22, #0xff
- 0xfffffff0270ed9b4: cmp w9, #0x2
- 0xfffffff0270ed9b8: b.hs 0xfffffff0270edba4
+ 0xfffffff0270edde4: cmp w9, #0x1
+ 0xfffffff0270edde8: b.hi 0xfffffff0270edec4
+ 0xfffffff0270eddec: cmp w8, #0x1
+ 0xfffffff0270eddf0: b.ne 0xfffffff0270ede00
+ 0xfffffff0270eddf4: adrp x9, 0xfffffff027092000
+ 0xfffffff0270eddf8: ldrb w9, [x9, #0x1e8]
+ 0xfffffff0270eddfc: tbz w9, #0x0, 0xfffffff0270edec4
  0xfffffff0270eda7c: retab
+ 0xfffffff0270edec4: mov w9, #0x3
+ 0xfffffff0270edec8: str x9, [sp, #0x40]
+ 0xfffffff0270edecc: adrp x9, 0xfffffff027019000
+ 0xfffffff0270eded0: add x9, x9, #0x29a
+ 0xfffffff0270eded4: adrp x10, 0xfffffff027019000
+ 0xfffffff0270eded8: add x10, x10, #0x294
+ 0xfffffff0270ededc: stp xzr, x9, [sp, #0x30]
+ 0xfffffff0270edee0: stp x8, x10, [sp, #0x20]
+ 0xfffffff0270edee4: adrp x8, 0xfffffff027018000
+ 0xfffffff0270edee8: add x8, x8, #0x324
+ 0xfffffff0270edeec: mov w9, #0xc3
+ 0xfffffff0270edef0: adrp x10, 0xfffffff027018000
+ 0xfffffff0270edef4: add x10, x10, #0xe01
+ 0xfffffff0270edef8: stp x9, x8, [sp, #0x10]
+ 0xfffffff0270edefc: adrp x8, 0xfffffff027019000
+ 0xfffffff0270edf00: add x8, x8, #0x27b
+ 0xfffffff0270edf04: adrp x2, 0xfffffff027017000
+ 0xfffffff0270edf08: add x2, x2, #0xc47
+ 0xfffffff0270edf0c: stp x8, x10, [sp]
+ 0xfffffff0270edf10: mov w0, #0x2
+ 0xfffffff0270edf14: bl 0xfffffff0270f4b38
  ... (33 changed ops total, truncated)
```
##### `0xfffffff0270d4e3c` → `0xfffffff0270d4fe0` (79 → 235 instrs — refs: 'bootstrap_stage_enforce_before', '%s: Unexpected bootstrap stages reached. Expected: %p, Actua', 'bootstrap_register_papt_range')
```diff
  0xfffffff0270d4e54: ldapr x9, [x8]
- 0xfffffff0270d4e58: tbnz w9, #0x7, 0xfffffff0270d4ed8
- 0xfffffff0270d4e5c: cbz x0, 0xfffffff0270d4f48
- 0xfffffff0270d4e60: cbz w3, 0xfffffff0270d4ec8
+ 0xfffffff0270d4ffc: tbnz w9, #0x7, 0xfffffff0270d52b8
+ 0xfffffff0270d5000: cbnz x0, 0xfffffff0270d5008
+ 0xfffffff0270d5004: tbz w4, #0xa, 0xfffffff0270d5328
+ 0xfffffff0270d5008: cbz w3, 0xfffffff0270d50e4
  0xfffffff0270d4e64: cmp w1, #0x44
- 0xfffffff0270d4e68: b.hs 0xfffffff0270d4efc
+ 0xfffffff0270d5010: b.hs 0xfffffff0270d52dc
  0xfffffff0270d4e74: cmp w8, #0x32
+ 0xfffffff0270d5020: b.hs 0xfffffff0270d52f8
+ 0xfffffff0270d5024: tbz w4, #0x7, 0xfffffff0270d5034
+ 0xfffffff0270d5028: mov w10, #0xf7f
+ 0xfffffff0270d502c: and w10, w4, w10
+ 0xfffffff0270d5030: cbnz w10, 0xfffffff0270d5310
+ 0xfffffff0270d5034: adrp x10, 0xfffffff027101000
+ 0xfffffff0270d5038: add x10, x10, #0x228
+ 0xfffffff0270d503c: tbz w4, #0x9, 0xfffffff0270d5068
+ 0xfffffff0270d5040: cbz w8, 0xfffffff0270d5358
+ 0xfffffff0270d5044: mov w11, w3
+ 0xfffffff0270d5048: add x11, x2, x11, lsl #14
+ 0xfffffff0270d504c: and x12, x8, #0x7
+ 0xfffffff0270d5050: cmp w8, #0x8
  0xfffffff0270d4e78: b.hs 0xfffffff0270d4f18
- 0xfffffff0270d4e7c: tbz w4, #0x7, 0xfffffff0270d4e8c
- 0xfffffff0270d4e80: mov w10, #0x17f
- 0xfffffff0270d4e84: and w10, w4, w10
- 0xfffffff0270d4e88: cbnz w10, 0xfffffff0270d4f30
- 0xfffffff0270d4e8c: add w10, w8, #0x1
- 0xfffffff0270d4e90: str w10, [x9, #0x220]
+ 0xfffffff0270d5058: mov w13, #0x0
+ 0xfffffff0270d505c: mov x14, #0x0
+ 0xfffffff0270d5060: cbnz x12, 0xfffffff0270d50b0
+ 0xfffffff0270d5064: tbz w13, #0x0, 0xfffffff0270d5358
+ 0xfffffff0270d5068: cbz x2, 0xfffffff0270d5070
+ 0xfffffff0270d506c: tbnz w4, #0xa, 0xfffffff0270d5374
+ 0xfffffff0270d5070: add w11, w8, #0x1
+ 0xfffffff0270d5074: str w11, [x9, #0x220]
  ... (26 changed ops total, truncated)
```
##### `0xfffffff0270b4444` → `0xfffffff0270b4584` (293 → 302 instrs — refs: '/cpus', 'die-id', 'cpu_lock_system_registers')
```diff
  0xfffffff0270b447c: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270b4480: cbz x8, 0xfffffff0270b4864
+ 0xfffffff0270b45c0: cbz x8, 0xfffffff0270b49c0
  0xfffffff0270b44f8: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270b44fc: cbz x8, 0xfffffff0270b4714
+ 0xfffffff0270b463c: cbz x8, 0xfffffff0270b4870
  0xfffffff0270b4508: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270b450c: cbz x8, 0xfffffff0270b471c
+ 0xfffffff0270b464c: cbz x8, 0xfffffff0270b4878
  0xfffffff0270b454c: cmp w0, #0x1
- 0xfffffff0270b4550: b.ne 0xfffffff0270b48a8
+ 0xfffffff0270b4690: b.ne 0xfffffff0270b4a0c
  0xfffffff0270b4554: ldr x0, [x24, #0x600]
- 0xfffffff0270b4558: cbz x0, 0xfffffff0270b48c0
+ 0xfffffff0270b4698: cbz x0, 0xfffffff0270b4a24
  0xfffffff0270b4634: ldrb w8, [x19, #0x1]
- 0xfffffff0270b4638: adrp x21, 0xfffffff027090000
- 0xfffffff0270b463c: tbnz w8, #0x0, 0xfffffff0270b4688
+ 0xfffffff0270b4778: tbnz w8, #0x0, 0xfffffff0270b4794
  0xfffffff0270b4640: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270b4644: cbz x8, 0xfffffff0270b4874
+ 0xfffffff0270b4780: cbz x8, 0xfffffff0270b49d0
  0xfffffff0270b4654: bl 0xfffffff0270b5d5c
+ 0xfffffff0270b4794: adrp x21, 0xfffffff027090000
  0xfffffff0270b468c: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270b4690: cbz x8, 0xfffffff0270b4724
- 0xfffffff0270b4694: mrs x8, S3_6_C15_C11_1
- 0xfffffff0270b4698: ldrh w8, [x8, #0x14a8]
- 0xfffffff0270b469c: cmp w8, #0x0
+ 0xfffffff0270b47d0: cbz x8, 0xfffffff0270b4880
+ 0xfffffff0270b47d4: mrs x9, S3_6_C15_C11_1
  0xfffffff0270b46a4: movk x8, #0x8000, lsl #48
- 0xfffffff0270b46a8: cinc x0, x8, ne
+ 0xfffffff0270b47e0: ldrh w9, [x9, #0x14a8]
+ 0xfffffff0270b47e4: cbz w9, 0xfffffff0270b47f0
+ 0xfffffff0270b47e8: orr x0, x8, #0x1
+ 0xfffffff0270b47ec: b 0xfffffff0270b4808
+ 0xfffffff0270b47f0: mrs x9, S3_6_C15_C8_0
+ 0xfffffff0270b47f4: cbz x9, 0xfffffff0270b49e0
+ 0xfffffff0270b47f8: mrs x9, S3_6_C15_C11_1
+ 0xfffffff0270b47fc: ldrb w9, [x9, #0x1]
+ 0xfffffff0270b4800: and x9, x9, #0x1
+ 0xfffffff0270b4804: orr x0, x9, x8
  ... (23 changed ops total, truncated)
```
##### `0xfffffff0270ca7e0` → `0xfffffff0270ca9b4` (688 → 696 instrs — refs: 'target_level', 'level', 'tte->raw')
```diff
  0xfffffff0270ca818: cmp w0, w8
- 0xfffffff0270ca81c: b.eq 0xfffffff0270cadcc
- 0xfffffff0270ca820: mov x20, x4
- 0xfffffff0270ca824: mov x23, x3
- 0xfffffff0270ca828: mov x24, x2
- 0xfffffff0270ca82c: mov x25, x1
+ 0xfffffff0270ca9f0: b.eq 0xfffffff0270cafc0
+ 0xfffffff0270ca9f4: mov x23, x4
+ 0xfffffff0270ca9f8: mov x25, x3
+ 0xfffffff0270ca9fc: mov x20, x2
+ 0xfffffff0270caa00: mov x24, x1
  0xfffffff0270ca838: ldrb w8, [x21, #0xbf8]
- 0xfffffff0270ca83c: cbz w8, 0xfffffff0270cae0c
+ 0xfffffff0270caa10: cbz w8, 0xfffffff0270cb000
  0xfffffff0270ca86c: csel x8, x16, x8, ne
- 0xfffffff0270ca870: and w1, w25, #0xff
+ 0xfffffff0270caa44: and w1, w24, #0xff
  0xfffffff0270ca87c: blraa x8, x17
- 0xfffffff0270ca880: tbz w0, #0x0, 0xfffffff0270cae38
+ 0xfffffff0270caa54: tbz w0, #0x0, 0xfffffff0270cb02c
  0xfffffff0270ca884: add x26, x21, #0x238
- 0xfffffff0270ca888: and x8, x25, #0xff
+ 0xfffffff0270caa5c: and x8, x24, #0xff
  0xfffffff0270ca894: ldrb w9, [x8, #0x20]
- 0xfffffff0270ca898: tbz w9, #0x0, 0xfffffff0270cae84
- 0xfffffff0270ca89c: and w27, w25, #0xff
+ 0xfffffff0270caa6c: tbz w9, #0x0, 0xfffffff0270cb078
+ 0xfffffff0270caa70: and w27, w24, #0xff
  0xfffffff0270ca8ac: ldrb w8, [x8, #0x25]
- 0xfffffff0270ca8b0: tbnz w8, #0x0, 0xfffffff0270caed8
+ 0xfffffff0270caa84: tbnz w8, #0x0, 0xfffffff0270cb0cc
  0xfffffff0270ca8b4: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270ca8b8: cbz x8, 0xfffffff0270caf08
+ 0xfffffff0270caa8c: cbz x8, 0xfffffff0270cb0fc
  0xfffffff0270ca8e8: cmp w9, #0x0
- 0xfffffff0270ca8ec: b.ne 0xfffffff0270cb258
- 0xfffffff0270ca8f0: lsr x8, x24, #42
- 0xfffffff0270ca8f4: cbnz x8, 0xfffffff0270caf10
- 0xfffffff0270ca8f8: lsr x22, x24, #14
+ 0xfffffff0270caac0: b.ne 0xfffffff0270cb44c
+ 0xfffffff0270caac4: lsr x8, x20, #42
+ 0xfffffff0270caac8: cbnz x8, 0xfffffff0270cb104
+ 0xfffffff0270caacc: lsr x22, x20, #14
  ... (17 changed ops total, truncated)
```
##### `0xfffffff0270d0c5c` → `0xfffffff0270d0e50` (288 → 268 instrs — refs: 't8110dart_validate_carveout_table', '%s: dart %p (%s:%u): SID %u level %hhu table PA %#llx falls ', 't8110dart_carveout_phys_to_papt')
```diff
  0xfffffff0270d0c5c: pacibsp
- 0xfffffff0270d0c60: sub sp, sp, #0xd0
- 0xfffffff0270d0c64: stp x28, x27, [sp, #0x70]
- 0xfffffff0270d0c68: stp x26, x25, [sp, #0x80]
- 0xfffffff0270d0c6c: stp x24, x23, [sp, #0x90]
- 0xfffffff0270d0c70: stp x22, x21, [sp, #0xa0]
- 0xfffffff0270d0c74: stp x20, x19, [sp, #0xb0]
- 0xfffffff0270d0c78: stp x29, x30, [sp, #0xc0]
- 0xfffffff0270d0c7c: add x29, sp, #0xc0
- 0xfffffff0270d0c80: mov x21, x3
- 0xfffffff0270d0c84: mov x22, x2
+ 0xfffffff0270d0e54: sub sp, sp, #0xc0
+ 0xfffffff0270d0e58: stp x28, x27, [sp, #0x60]
+ 0xfffffff0270d0e5c: stp x26, x25, [sp, #0x70]
+ 0xfffffff0270d0e60: stp x24, x23, [sp, #0x80]
+ 0xfffffff0270d0e64: stp x22, x21, [sp, #0x90]
+ 0xfffffff0270d0e68: stp x20, x19, [sp, #0xa0]
+ 0xfffffff0270d0e6c: stp x29, x30, [sp, #0xb0]
+ 0xfffffff0270d0e70: add x29, sp, #0xb0
+ 0xfffffff0270d0e74: mov x22, x3
+ 0xfffffff0270d0e78: mov x21, x2
  0xfffffff0270d0c90: add x8, x0, #0x238
- 0xfffffff0270d0c94: str x8, [sp, #0x50]
+ 0xfffffff0270d0e88: str x8, [sp, #0x40]
  0xfffffff0270d0c9c: ldr x10, [x8, #0x8]
- 0xfffffff0270d0ca0: cbz x10, 0xfffffff0270d1010
+ 0xfffffff0270d0e94: cbz x10, 0xfffffff0270d11b4
  0xfffffff0270d0ca4: ldr x9, [x10]
- 0xfffffff0270d0ca8: subs x9, x22, x9
- 0xfffffff0270d0cac: b.lo 0xfffffff0270d1010
+ 0xfffffff0270d0e9c: subs x9, x21, x9
+ 0xfffffff0270d0ea0: b.lo 0xfffffff0270d11b4
  0xfffffff0270d0cb0: ldr x11, [x10, #0x8]
- 0xfffffff0270d0cb4: cmp x22, x11
- 0xfffffff0270d0cb8: b.hs 0xfffffff0270d1010
+ 0xfffffff0270d0ea8: cmp x21, x11
+ 0xfffffff0270d0eac: b.hs 0xfffffff0270d11b4
  0xfffffff0270d0cbc: ldr x10, [x10, #0x10]
- 0xfffffff0270d0cc0: cbz x10, 0xfffffff0270d103c
+ 0xfffffff0270d0eb4: cbz x10, 0xfffffff0270d11e0
  ... (17 changed ops total, truncated)
```
##### `0xfffffff0270c8a9c` → `0xfffffff0270c8c00` (1063 → 1063 instrs — refs: 'addr', 't8110dart.c', 't8110dart_addr_to_te_phy')
```diff
  0xfffffff0270c919c: add x8, x8, #0x507
- 0xfffffff0270c91a0: mov w9, #0x1b16
+ 0xfffffff0270c9304: mov w9, #0x1b3e
  0xfffffff0270c9338: add x8, x8, #0x151
- 0xfffffff0270c933c: mov w9, #0xfbb
+ 0xfffffff0270c94a0: mov w9, #0xfe3
  0xfffffff0270c9398: add x8, x8, #0x151
- 0xfffffff0270c939c: mov w9, #0xfa0
+ 0xfffffff0270c9500: mov w9, #0xfc8
  0xfffffff0270c93d8: add x8, x8, #0x151
- 0xfffffff0270c93dc: mov w9, #0xfa5
+ 0xfffffff0270c9540: mov w9, #0xfcd
  0xfffffff0270c9418: add x8, x8, #0x151
- 0xfffffff0270c941c: mov w9, #0xfae
+ 0xfffffff0270c9580: mov w9, #0xfd6
  0xfffffff0270c9458: add x8, x8, #0x151
- 0xfffffff0270c945c: mov w9, #0xfb7
+ 0xfffffff0270c95c0: mov w9, #0xfdf
  0xfffffff0270c94cc: add x8, x8, #0x151
- 0xfffffff0270c94d0: mov w9, #0x1004
+ 0xfffffff0270c9634: mov w9, #0x102c
  0xfffffff0270c9540: add x8, x8, #0x151
- 0xfffffff0270c9544: mov w9, #0x102b
+ 0xfffffff0270c96a8: mov w9, #0x1053
  0xfffffff0270c95a0: add x8, x8, #0x151
- 0xfffffff0270c95a4: mov w9, #0x1010
+ 0xfffffff0270c9708: mov w9, #0x1038
  0xfffffff0270c962c: add x10, x10, #0x145
- 0xfffffff0270c9630: mov w11, #0x1020
+ 0xfffffff0270c9794: mov w11, #0x1048
  0xfffffff0270c9744: add x8, x8, #0x151
- 0xfffffff0270c9748: mov w9, #0xf3f
+ 0xfffffff0270c98ac: mov w9, #0xf67
  0xfffffff0270c9810: add x8, x8, #0x159
- 0xfffffff0270c9814: mov w9, #0xf47
+ 0xfffffff0270c9978: mov w9, #0xf6f
  0xfffffff0270c9880: add x8, x8, #0x507
- 0xfffffff0270c9884: mov w9, #0x1b22
+ 0xfffffff0270c99e8: mov w9, #0x1b4a
  0xfffffff0270c98d8: add x8, x8, #0x151
- 0xfffffff0270c98dc: mov w9, #0xf63
+ 0xfffffff0270c9a40: mov w9, #0xf8b
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270c9b38` → `0xfffffff0270c9c9c` (568 → 596 instrs — refs: 'target_level', 'level', 'ttes[level]->raw')
```diff
  0xfffffff0270c9b80: cmp w0, w8
- 0xfffffff0270c9b84: b.eq 0xfffffff0270ca0c4
+ 0xfffffff0270c9ce8: b.eq 0xfffffff0270ca298
  0xfffffff0270c9b9c: ldrb w8, [x28, #0xbf8]
- 0xfffffff0270c9ba0: cbz w8, 0xfffffff0270ca104
+ 0xfffffff0270c9d04: cbz w8, 0xfffffff0270ca2d8
  0xfffffff0270c9be0: blraa x8, x17
- 0xfffffff0270c9be4: tbz w0, #0x0, 0xfffffff0270ca130
+ 0xfffffff0270c9d48: tbz w0, #0x0, 0xfffffff0270ca304
  0xfffffff0270c9bf4: ldrb w9, [x8, #0x20]
- 0xfffffff0270c9bf8: tbz w9, #0x0, 0xfffffff0270ca17c
+ 0xfffffff0270c9d5c: tbz w9, #0x0, 0xfffffff0270ca350
  0xfffffff0270c9c08: ldrb w8, [x8, #0x25]
- 0xfffffff0270c9c0c: tbnz w8, #0x0, 0xfffffff0270ca1cc
+ 0xfffffff0270c9d70: tbnz w8, #0x0, 0xfffffff0270ca3a0
  0xfffffff0270c9c10: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270c9c14: cbz x8, 0xfffffff0270ca218
+ 0xfffffff0270c9d78: cbz x8, 0xfffffff0270ca3ec
  0xfffffff0270c9c40: cmp w9, #0x0
- 0xfffffff0270c9c44: b.ne 0xfffffff0270ca3bc
+ 0xfffffff0270c9da8: b.ne 0xfffffff0270ca590
  0xfffffff0270c9c48: lsr x8, x22, #42
- 0xfffffff0270c9c4c: cbnz x8, 0xfffffff0270ca220
+ 0xfffffff0270c9db0: cbnz x8, 0xfffffff0270ca3f4
  0xfffffff0270c9c70: ldrb w8, [x28, #0xc05]
- 0xfffffff0270c9c74: tbz w8, #0x0, 0xfffffff0270ca324
+ 0xfffffff0270c9dd8: tbz w8, #0x0, 0xfffffff0270ca4f8
  0xfffffff0270c9c90: cmp w10, #0x2
- 0xfffffff0270c9c94: b.hi 0xfffffff0270ca228
- 0xfffffff0270c9c98: cbnz w9, 0xfffffff0270ca228
+ 0xfffffff0270c9df8: b.hi 0xfffffff0270ca3fc
+ 0xfffffff0270c9dfc: cbnz w9, 0xfffffff0270ca3fc
  0xfffffff0270c9cac: stp q0, q0, [x29, #-0x80]
- 0xfffffff0270c9cb0: stur w9, [x29, #-0x84]
+ 0xfffffff0270c9e14: str w9, [sp, #0x84]
  0xfffffff0270c9cb4: cmp w9, w24
- 0xfffffff0270c9cb8: str x20, [sp, #0x80]
- 0xfffffff0270c9cbc: b.lo 0xfffffff0270c9e10
+ 0xfffffff0270c9e1c: str x20, [sp, #0x78]
+ 0xfffffff0270c9e20: b.lo 0xfffffff0270c9fa0
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270cba20` → `0xfffffff0270cbc14` (943 → 943 instrs — refs: '/chosen', 'debug-enabled', 'dart-clock-protection')
```diff
  0xfffffff0270cc708: retab
- 0xfffffff0270cc70c: mov w8, #0xb23
+ 0xfffffff0270cc900: mov w8, #0xb2f
  0xfffffff0270cc718: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cc71c: add x10, x10, #0x91
+ 0xfffffff0270cc910: add x10, x10, #0x131
  0xfffffff0270cc734: stp x0, x20, [sp, #0x20]
- 0xfffffff0270cc738: mov w8, #0xb28
+ 0xfffffff0270cc92c: mov w8, #0xb34
  0xfffffff0270cc740: stp x0, x21, [sp, #0x20]
- 0xfffffff0270cc744: mov w8, #0xb80
+ 0xfffffff0270cc938: mov w8, #0xb8c
  0xfffffff0270cc750: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cc754: add x10, x10, #0x91
+ 0xfffffff0270cc948: add x10, x10, #0x131
  0xfffffff0270cc768: bl 0xfffffff0270f46b4
- 0xfffffff0270cc76c: mov w8, #0xb2f
+ 0xfffffff0270cc960: mov w8, #0xb3b
  0xfffffff0270cc778: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cc77c: add x10, x10, #0x91
+ 0xfffffff0270cc970: add x10, x10, #0x131
  0xfffffff0270cc790: bl 0xfffffff0270f46b4
- 0xfffffff0270cc794: mov w8, #0xb42
+ 0xfffffff0270cc988: mov w8, #0xb4e
  0xfffffff0270cc7a0: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cc7a4: add x10, x10, #0x91
+ 0xfffffff0270cc998: add x10, x10, #0x131
  0xfffffff0270cc7c8: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cc7cc: add x10, x10, #0x91
+ 0xfffffff0270cc9c0: add x10, x10, #0x131
  0xfffffff0270cc7f8: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cc7fc: add x10, x10, #0x91
+ 0xfffffff0270cc9f0: add x10, x10, #0x131
  0xfffffff0270cc834: b 0xfffffff0270cc4a4
- 0xfffffff0270cc838: mov w8, #0xb52
+ 0xfffffff0270cca2c: mov w8, #0xb5e
  0xfffffff0270cc844: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cc848: add x10, x10, #0x91
+ 0xfffffff0270cca3c: add x10, x10, #0x131
  0xfffffff0270cc85c: bl 0xfffffff0270f46b4
- 0xfffffff0270cc860: mov w8, #0xb5a
+ 0xfffffff0270cca54: mov w8, #0xb66
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270cc8dc` → `0xfffffff0270ccad0` (3378 → 3378 instrs — refs: 'dart-id', 'name', 'dart-sep')
```diff
  0xfffffff0270cec80: add x8, x8, #0x507
- 0xfffffff0270cec84: mov w9, #0x1b22
+ 0xfffffff0270cee78: mov w9, #0x1b4a
  0xfffffff0270cecbc: str x8, [sp, #0x20]
- 0xfffffff0270cecc0: mov w8, #0x1a6d
+ 0xfffffff0270ceeb4: mov w8, #0x1a95
  0xfffffff0270ceccc: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cecd0: add x10, x10, #0x91
+ 0xfffffff0270ceec4: add x10, x10, #0x131
  0xfffffff0270cef00: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cef04: add x10, x10, #0x91
+ 0xfffffff0270cf0f8: add x10, x10, #0x131
  0xfffffff0270cef30: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cef34: add x10, x10, #0x91
+ 0xfffffff0270cf128: add x10, x10, #0x131
  0xfffffff0270cef54: str x8, [sp, #0x20]
- 0xfffffff0270cef58: mov w8, #0x63e
+ 0xfffffff0270cf14c: mov w8, #0x64a
  0xfffffff0270cf558: str x8, [sp, #0x20]
- 0xfffffff0270cf55c: mov w8, #0xa17
+ 0xfffffff0270cf750: mov w8, #0xa23
  0xfffffff0270cf568: b 0xfffffff0270ceccc
- 0xfffffff0270cf56c: mov w8, #0xa1f
+ 0xfffffff0270cf760: mov w8, #0xa2b
  0xfffffff0270cf578: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cf57c: add x10, x10, #0x91
+ 0xfffffff0270cf770: add x10, x10, #0x131
  0xfffffff0270cf5a0: str x8, [sp, #0x20]
- 0xfffffff0270cf5a4: mov w8, #0xa21
+ 0xfffffff0270cf798: mov w8, #0xa2d
  0xfffffff0270cf5b0: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cf5b4: add x10, x10, #0x91
+ 0xfffffff0270cf7a8: add x10, x10, #0x131
  0xfffffff0270cf5d0: stp x8, x21, [sp, #0x20]
- 0xfffffff0270cf5d4: mov w8, #0xa25
+ 0xfffffff0270cf7c8: mov w8, #0xa31
  0xfffffff0270cf5e0: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cf5e4: add x10, x10, #0x91
+ 0xfffffff0270cf7d8: add x10, x10, #0x131
  0xfffffff0270cf5f8: bl 0xfffffff0270f46b4
- 0xfffffff0270cf5fc: mov w8, #0xa29
+ 0xfffffff0270cf7f0: mov w8, #0xa35
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270ddf04` → `0xfffffff0270de318` (256 → 262 instrs — refs: 'sptm_types.c', 'shared_region_alloc', '%s(%s:%d)')
```diff
  0xfffffff0270ddf38: cmp w11, #0x5
- 0xfffffff0270ddf3c: b.hi 0xfffffff0270de0f4
+ 0xfffffff0270de350: b.hi 0xfffffff0270de520
  0xfffffff0270ddf40: lsr x11, x10, x9
- 0xfffffff0270ddf44: tbz w11, #0x0, 0xfffffff0270de0f4
+ 0xfffffff0270de358: tbz w11, #0x0, 0xfffffff0270de520
  0xfffffff0270ddf48: mov x19, x0
+ 0xfffffff0270de360: and w11, w20, #0xff
+ 0xfffffff0270de364: cmp w11, #0x1
+ 0xfffffff0270de368: b.ne 0xfffffff0270de378
+ 0xfffffff0270de36c: adrp x11, 0xfffffff027092000
+ 0xfffffff0270de370: ldrb w11, [x11, #0x1e8]
+ 0xfffffff0270de374: tbz w11, #0x0, 0xfffffff0270de520
  0xfffffff0270de114: add x8, x8, #0x23a
- 0xfffffff0270de118: mov w9, #0xc2
+ 0xfffffff0270de544: mov w9, #0xc3
  0xfffffff0270de14c: add x9, x9, #0x28b
- 0xfffffff0270de150: mov w10, #0x12f
+ 0xfffffff0270de57c: mov w10, #0x130
  0xfffffff0270de194: add x10, x10, #0x1f9
- 0xfffffff0270de198: mov w11, #0xdb
+ 0xfffffff0270de5c4: mov w11, #0xdc
  0xfffffff0270de1d0: add x9, x9, #0x1e0
- 0xfffffff0270de1d4: mov w10, #0x4b7
+ 0xfffffff0270de600: mov w10, #0x4b8
  0xfffffff0270de220: add x9, x9, #0x1e0
- 0xfffffff0270de224: mov w10, #0x4bd
+ 0xfffffff0270de650: mov w10, #0x4be
  0xfffffff0270de234: add x9, x9, #0x1e0
- 0xfffffff0270de238: mov w10, #0x4c2
+ 0xfffffff0270de664: mov w10, #0x4c3
```
##### `0xfffffff0270e4404` → `0xfffffff0270e4834` (1773 → 1773 instrs — refs: '/Library/Caches/com.apple.xbs/0BB8184F-FCFF-4AB5-BDF3-6B30F4', 'Could not find device tree in handoff region', '!(io_range->flags & HIB_PHYS_RANGE_FLAG_PROHIBITED)')
```diff
  0xfffffff0270e45fc: adrp x0, 0xfffffff027016000
- 0xfffffff0270e4600: add x0, x0, #0x1ee
+ 0xfffffff0270e4a30: add x0, x0, #0x2d8
  0xfffffff0270e5d00: adrp x0, 0xfffffff027016000
- 0xfffffff0270e5d04: add x0, x0, #0x1ee
+ 0xfffffff0270e6134: add x0, x0, #0x2d8
  0xfffffff0270e5e20: adrp x0, 0xfffffff027016000
- 0xfffffff0270e5e24: add x0, x0, #0x1ee
+ 0xfffffff0270e6254: add x0, x0, #0x2d8
  0xfffffff0270e5e40: adrp x0, 0xfffffff027016000
- 0xfffffff0270e5e44: add x0, x0, #0x1ee
+ 0xfffffff0270e6274: add x0, x0, #0x2d8
  0xfffffff0270e5e58: adrp x0, 0xfffffff027016000
- 0xfffffff0270e5e5c: add x0, x0, #0x1ee
+ 0xfffffff0270e628c: add x0, x0, #0x2d8
  0xfffffff0270e5e74: adrp x0, 0xfffffff027016000
- 0xfffffff0270e5e78: add x0, x0, #0x1ee
+ 0xfffffff0270e62a8: add x0, x0, #0x2d8
  0xfffffff0270e5e94: adrp x0, 0xfffffff027016000
- 0xfffffff0270e5e98: add x0, x0, #0x1ee
+ 0xfffffff0270e62c8: add x0, x0, #0x2d8
  0xfffffff0270e5eac: adrp x0, 0xfffffff027016000
- 0xfffffff0270e5eb0: add x0, x0, #0x1ee
+ 0xfffffff0270e62e0: add x0, x0, #0x2d8
  0xfffffff0270e5ec8: adrp x0, 0xfffffff027016000
- 0xfffffff0270e5ecc: add x0, x0, #0x1ee
+ 0xfffffff0270e62fc: add x0, x0, #0x2d8
  0xfffffff0270e5ee0: adrp x0, 0xfffffff027016000
- 0xfffffff0270e5ee4: add x0, x0, #0x1ee
+ 0xfffffff0270e6314: add x0, x0, #0x2d8
  0xfffffff0270e5efc: adrp x0, 0xfffffff027016000
- 0xfffffff0270e5f00: add x0, x0, #0x1ee
+ 0xfffffff0270e6330: add x0, x0, #0x2d8
  0xfffffff0270e5f14: adrp x0, 0xfffffff027016000
- 0xfffffff0270e5f18: add x0, x0, #0x1ee
+ 0xfffffff0270e6348: add x0, x0, #0x2d8
  0xfffffff0270e5f2c: adrp x0, 0xfffffff027016000
- 0xfffffff0270e5f30: add x0, x0, #0x1ee
+ 0xfffffff0270e6360: add x0, x0, #0x2d8
  0xfffffff0270e5f48: adrp x0, 0xfffffff027016000
- 0xfffffff0270e5f4c: add x0, x0, #0x1ee
+ 0xfffffff0270e637c: add x0, x0, #0x2d8
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270c5358` → `0xfffffff0270c54bc` (1504 → 1504 instrs — refs: 'state->power_state', 'dart_id', 't8110dart.c')
```diff
  0xfffffff0270c53fc: add x9, x9, #0x151
- 0xfffffff0270c5400: mov w10, #0x1827
+ 0xfffffff0270c5564: mov w10, #0x184f
  0xfffffff0270c643c: str x8, [sp, #0x20]
- 0xfffffff0270c6440: mov w8, #0x1a6d
+ 0xfffffff0270c65a4: mov w8, #0x1a95
  0xfffffff0270c64c4: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c64c8: add x10, x10, #0x91
+ 0xfffffff0270c662c: add x10, x10, #0x131
  0xfffffff0270c6824: str x8, [sp, #0x20]
- 0xfffffff0270c6828: mov w8, #0x1478
+ 0xfffffff0270c698c: mov w8, #0x14a0
  0xfffffff0270c6834: b 0xfffffff0270c64c4
- 0xfffffff0270c6838: mov w8, #0x1479
+ 0xfffffff0270c699c: mov w8, #0x14a1
  0xfffffff0270c6844: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c6848: add x10, x10, #0x91
+ 0xfffffff0270c69ac: add x10, x10, #0x131
  0xfffffff0270c685c: bl 0xfffffff0270f46b4
- 0xfffffff0270c6860: mov w8, #0x147c
+ 0xfffffff0270c69c4: mov w8, #0x14a4
  0xfffffff0270c686c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c6870: add x10, x10, #0x91
+ 0xfffffff0270c69d4: add x10, x10, #0x131
  0xfffffff0270c6970: add x9, x9, #0xf5d
- 0xfffffff0270c6974: mov w11, #0x1653
+ 0xfffffff0270c6ad8: mov w11, #0x167b
  0xfffffff0270c69dc: add x10, x10, #0xf6a
- 0xfffffff0270c69e0: mov w11, #0x1476
+ 0xfffffff0270c6b44: mov w11, #0x149e
  0xfffffff0270c6a2c: add x8, x8, #0xe1
- 0xfffffff0270c6a30: mov w11, #0x1822
+ 0xfffffff0270c6b94: mov w11, #0x184a
  0xfffffff0270c6aa4: add x8, x8, #0xe6c
- 0xfffffff0270c6aa8: mov w12, #0x14c4
+ 0xfffffff0270c6c0c: mov w12, #0x14ec
```
##### `0xfffffff0270c6dc4` → `0xfffffff0270c6f28` (792 → 792 instrs — refs: 't8110dart_read_dart_reg', '%s: dart %p (%s:%u): Invalid DART instance %u', 'down')
```diff
  0xfffffff0270c76d8: str x8, [sp, #0x20]
- 0xfffffff0270c76dc: mov w8, #0x1a6d
+ 0xfffffff0270c7840: mov w8, #0x1a95
  0xfffffff0270c76e8: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c76ec: add x10, x10, #0x91
+ 0xfffffff0270c7850: add x10, x10, #0x131
  0xfffffff0270c777c: str x8, [sp, #0x20]
- 0xfffffff0270c7780: mov w8, #0x1491
+ 0xfffffff0270c78e4: mov w8, #0x14b9
  0xfffffff0270c778c: b 0xfffffff0270c76e8
- 0xfffffff0270c7790: mov w8, #0x1492
+ 0xfffffff0270c78f4: mov w8, #0x14ba
  0xfffffff0270c779c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c77a0: add x10, x10, #0x91
+ 0xfffffff0270c7904: add x10, x10, #0x131
  0xfffffff0270c77b4: bl 0xfffffff0270f46b4
- 0xfffffff0270c77b8: mov w8, #0x1495
+ 0xfffffff0270c791c: mov w8, #0x14bd
  0xfffffff0270c77c4: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c77c8: add x10, x10, #0x91
+ 0xfffffff0270c792c: add x10, x10, #0x131
  0xfffffff0270c792c: add x10, x10, #0xf6a
- 0xfffffff0270c7930: mov w11, #0x148f
+ 0xfffffff0270c7a94: mov w11, #0x14b7
  0xfffffff0270c797c: add x8, x8, #0xe1
- 0xfffffff0270c7980: mov w11, #0x1845
+ 0xfffffff0270c7ae4: mov w11, #0x186d
  0xfffffff0270c79f0: add x8, x8, #0xe6c
- 0xfffffff0270c79f4: mov w12, #0x15c3
+ 0xfffffff0270c7b58: mov w12, #0x15eb
```
##### `0xfffffff0270e7188` → `0xfffffff0270e75b8` (2219 → 2219 instrs — refs: 'key-sptm-ctrr', 'key-xnu-ctrr', 'key-exclave-original')
```diff
  0xfffffff0270e87a8: adrp x0, 0xfffffff027016000
- 0xfffffff0270e87ac: add x0, x0, #0x1ee
+ 0xfffffff0270e8bdc: add x0, x0, #0x2d8
  0xfffffff0270e87e0: adrp x0, 0xfffffff027016000
- 0xfffffff0270e87e4: add x0, x0, #0x1ee
+ 0xfffffff0270e8c14: add x0, x0, #0x2d8
  0xfffffff0270e8828: adrp x0, 0xfffffff027016000
- 0xfffffff0270e882c: add x0, x0, #0x1ee
+ 0xfffffff0270e8c5c: add x0, x0, #0x2d8
  0xfffffff0270e9194: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9198: add x0, x0, #0x1ee
+ 0xfffffff0270e95c8: add x0, x0, #0x2d8
  0xfffffff0270e91cc: adrp x0, 0xfffffff027016000
- 0xfffffff0270e91d0: add x0, x0, #0x1ee
+ 0xfffffff0270e9600: add x0, x0, #0x2d8
  0xfffffff0270e9204: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9208: add x0, x0, #0x1ee
+ 0xfffffff0270e9638: add x0, x0, #0x2d8
  0xfffffff0270e923c: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9240: add x0, x0, #0x1ee
+ 0xfffffff0270e9670: add x0, x0, #0x2d8
  0xfffffff0270e9288: adrp x0, 0xfffffff027016000
- 0xfffffff0270e928c: add x0, x0, #0x1ee
+ 0xfffffff0270e96bc: add x0, x0, #0x2d8
  0xfffffff0270e9324: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9328: add x0, x0, #0x1ee
+ 0xfffffff0270e9758: add x0, x0, #0x2d8
  0xfffffff0270e9410: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9414: add x0, x0, #0x1ee
+ 0xfffffff0270e9844: add x0, x0, #0x2d8
```
##### `0xfffffff0270eb9b8` → `0xfffffff0270ebde8` (288 → 288 instrs — refs: 'sptm_last_phys', 'sptm_first_phys', 'user_root_pt')
```diff
  0xfffffff0270ebbac: add x8, x8, #0x490
- 0xfffffff0270ebbb0: mov w9, #0x2e3
+ 0xfffffff0270ebfe0: mov w9, #0x2e4
  0xfffffff0270ebbf4: stp x8, x9, [sp, #0x20]
- 0xfffffff0270ebbf8: mov w8, #0x2ea
+ 0xfffffff0270ec028: mov w8, #0x2eb
  0xfffffff0270ebc2c: add x8, x8, #0x490
- 0xfffffff0270ebc30: mov w9, #0x2fa
+ 0xfffffff0270ec060: mov w9, #0x2fb
  0xfffffff0270ebc40: add x8, x8, #0x490
- 0xfffffff0270ebc44: mov w9, #0x2f2
+ 0xfffffff0270ec074: mov w9, #0x2f3
  0xfffffff0270ebc54: add x8, x8, #0x490
- 0xfffffff0270ebc58: mov w9, #0x301
+ 0xfffffff0270ec088: mov w9, #0x302
  0xfffffff0270ebcb8: stp x8, x9, [sp, #0x20]
- 0xfffffff0270ebcbc: mov w8, #0x310
+ 0xfffffff0270ec0ec: mov w8, #0x311
  0xfffffff0270ebcf8: add x8, x8, #0x490
- 0xfffffff0270ebcfc: mov w9, #0x315
+ 0xfffffff0270ec12c: mov w9, #0x316
  0xfffffff0270ebd90: add x8, x8, #0x55b
- 0xfffffff0270ebd94: mov w9, #0x325
+ 0xfffffff0270ec1c4: mov w9, #0x326
  0xfffffff0270ebdd8: stp x0, x8, [sp, #0x18]
- 0xfffffff0270ebddc: mov w8, #0x31e
+ 0xfffffff0270ec20c: mov w8, #0x31f
```
##### `0xfffffff0270c6ad8` → `0xfffffff0270c6c3c` (80 → 80 instrs — refs: 't8110dart_set_ps_wr_dis', '/Library/Caches/com.apple.xbs/0BB8184F-FCFF-4AB5-BDF3-6B30F4', '%s: dart %s:%s:%d: Failed to set WR_DIS bit')
```diff
  0xfffffff0270c6b48: tbnz w8, #0x0, 0xfffffff0270c6b88
- 0xfffffff0270c6b4c: mov w8, #0x1469
+ 0xfffffff0270c6cb0: mov w8, #0x1491
  0xfffffff0270c6b58: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c6b5c: add x10, x10, #0x91
+ 0xfffffff0270c6cc0: add x10, x10, #0x131
  0xfffffff0270c6b98: add x11, x8, #0xf7c
- 0xfffffff0270c6b9c: mov w8, #0x1455
+ 0xfffffff0270c6d00: mov w8, #0x147d
  0xfffffff0270c6ba8: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c6bac: add x10, x10, #0x91
+ 0xfffffff0270c6d10: add x10, x10, #0x131
  0xfffffff0270c6bc4: bl 0xfffffff0270f46b4
- 0xfffffff0270c6bc8: mov w8, #0x1456
+ 0xfffffff0270c6d2c: mov w8, #0x147e
  0xfffffff0270c6bd4: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c6bd8: add x10, x10, #0x91
+ 0xfffffff0270c6d3c: add x10, x10, #0x131
  0xfffffff0270c6bec: bl 0xfffffff0270f46b4
- 0xfffffff0270c6bf0: mov w8, #0x146b
+ 0xfffffff0270c6d54: mov w8, #0x1493
  0xfffffff0270c6bfc: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c6c00: add x10, x10, #0x91
+ 0xfffffff0270c6d64: add x10, x10, #0x131
```
##### `0xfffffff0270c7a24` → `0xfffffff0270c7b88` (534 → 534 instrs — refs: 'pte->raw', 'cur_dva', 'sid')
```diff
  0xfffffff0270c7d24: add x8, x8, #0x151
- 0xfffffff0270c7d28: mov w10, #0x10b9
+ 0xfffffff0270c7e8c: mov w10, #0x10e1
  0xfffffff0270c7ec8: add x9, x9, #0x151
- 0xfffffff0270c7ecc: mov w10, #0x10c4
+ 0xfffffff0270c8030: mov w10, #0x10ec
  0xfffffff0270c7f4c: add x8, x8, #0x151
- 0xfffffff0270c7f50: mov w9, #0x1072
+ 0xfffffff0270c80b4: mov w9, #0x109a
  0xfffffff0270c8014: add x8, x8, #0x159
- 0xfffffff0270c8018: mov w9, #0x107a
+ 0xfffffff0270c817c: mov w9, #0x10a2
  0xfffffff0270c8110: add x8, x8, #0x151
- 0xfffffff0270c8114: mov w9, #0x1094
+ 0xfffffff0270c8278: mov w9, #0x10bc
  0xfffffff0270c8154: add x8, x8, #0x507
- 0xfffffff0270c8158: mov w9, #0x1b22
+ 0xfffffff0270c82bc: mov w9, #0x1b4a
  0xfffffff0270c825c: add x8, x8, #0xf5d
- 0xfffffff0270c8260: mov w9, #0x1084
+ 0xfffffff0270c83c4: mov w9, #0x10ac
```
##### `0xfffffff0270a3f08` → `0xfffffff0270a3f08` (32 → 36 instrs)
```diff
  0xfffffff0270a3f58: ldrb w1, [x1]
- 0xfffffff0270a3f5c: cbnz w1, 0xfffffff0270a3f70
+ 0xfffffff0270a3f5c: cbnz w1, 0xfffffff0270a3f80
+ 0xfffffff0270a3f60: movk x2, #0x8000, lsl #48
+ 0xfffffff0270a3f64: movk x2, #0x0, lsl #32
+ 0xfffffff0270a3f68: movk x2, #0x0, lsl #16
+ 0xfffffff0270a3f6c: movk x2, #0x0
  0xfffffff0270a3f60: msr S3_6_C15_C15_1, xzr
- 0xfffffff0270a3f64: msr S3_6_C15_C15_2, xzr
+ 0xfffffff0270a3f74: msr S3_6_C15_C15_2, x2
```
##### `0xfffffff0270d92b8` → `0xfffffff0270d96cc` (3344 → 3344 instrs — refs: '/', '/defaults', 'pmap-io-ranges')
```diff
  0xfffffff0270dac8c: adrp x0, 0xfffffff027007000
- 0xfffffff0270dac90: add x0, x0, #0xbd0
+ 0xfffffff0270db0a4: add x0, x0, #0xc70
  0xfffffff0270db138: adrp x0, 0xfffffff027007000
- 0xfffffff0270db13c: add x0, x0, #0xbd0
+ 0xfffffff0270db550: add x0, x0, #0xc70
  0xfffffff0270dc650: adrp x0, 0xfffffff027007000
- 0xfffffff0270dc654: add x0, x0, #0xbd0
+ 0xfffffff0270dca68: add x0, x0, #0xc70
  0xfffffff0270dc66c: adrp x0, 0xfffffff027007000
- 0xfffffff0270dc670: add x0, x0, #0xbd0
+ 0xfffffff0270dca84: add x0, x0, #0xc70
  0xfffffff0270dc688: adrp x0, 0xfffffff027007000
- 0xfffffff0270dc68c: add x0, x0, #0xbd0
+ 0xfffffff0270dcaa0: add x0, x0, #0xc70
  0xfffffff0270dc6dc: adrp x0, 0xfffffff027007000
- 0xfffffff0270dc6e0: add x0, x0, #0xbd0
+ 0xfffffff0270dcaf4: add x0, x0, #0xc70
```
##### `0xfffffff0270ee878` → `0xfffffff0270eecbc` (178 → 178 instrs — refs: 'SPTM_KERNEL_ROOT_TABLE', 'max_page_count', 'page_count')
```diff
  0xfffffff0270ee938: stp x22, x8, [sp, #0x18]
- 0xfffffff0270ee93c: mov w8, #0x406
+ 0xfffffff0270eed80: mov w8, #0x407
  0xfffffff0270ee980: add x8, x8, #0x268
- 0xfffffff0270ee984: mov w9, #0x3aa
+ 0xfffffff0270eedc8: mov w9, #0x3ab
  0xfffffff0270ee9f8: add x8, x8, #0x2a8
- 0xfffffff0270ee9fc: mov w9, #0x3e7
+ 0xfffffff0270eee40: mov w9, #0x3e8
  0xfffffff0270eea4c: add x8, x8, #0x2a8
- 0xfffffff0270eea50: mov w9, #0x3ee
+ 0xfffffff0270eee94: mov w9, #0x3ef
  0xfffffff0270eeaa0: add x8, x8, #0x2a8
- 0xfffffff0270eeaa4: mov w9, #0x3f5
+ 0xfffffff0270eeee8: mov w9, #0x3f6
  0xfffffff0270eeaf8: stp x23, x21, [sp, #0x18]
- 0xfffffff0270eeafc: mov w8, #0x40e
+ 0xfffffff0270eef40: mov w8, #0x40f
```
##### `0xfffffff0270ca418` → `0xfffffff0270ca5ec` (242 → 242 instrs — refs: 't8110dart_verify_sid_config', '%s: dart %p (%s:%u): DART instance %u: SID_CONFIG[%u] 0x%08x', 't8110dart_write_dart_reg')
```diff
  0xfffffff0270ca684: add x11, x8, #0x247
- 0xfffffff0270ca688: mov w8, #0xc04
+ 0xfffffff0270ca85c: mov w8, #0xc13
  0xfffffff0270ca694: adrp x10, 0xfffffff02700b000
- 0xfffffff0270ca698: add x10, x10, #0x91
+ 0xfffffff0270ca86c: add x10, x10, #0x131
  0xfffffff0270ca6c0: add x9, x9, #0x507
- 0xfffffff0270ca6c4: mov w10, #0x1b16
+ 0xfffffff0270ca898: mov w10, #0x1b3e
  0xfffffff0270ca76c: add x8, x8, #0xe1
- 0xfffffff0270ca770: mov w11, #0xc0e
+ 0xfffffff0270ca944: mov w11, #0xc1d
  0xfffffff0270ca7a8: add x8, x8, #0x247
- 0xfffffff0270ca7ac: mov w9, #0xc35
+ 0xfffffff0270ca980: mov w9, #0xc44
```
##### `0xfffffff0270c33a8` → `0xfffffff0270c350c` (281 → 281 instrs — refs: 't8110dart_verify_sid_shadow_config', '%s: dart %p (%s:%u): DART instance %u: TTBR[%u] 0x%08x does ', 'state')
```diff
  0xfffffff0270c35b0: add x8, x8, #0x247
- 0xfffffff0270c35b4: mov w9, #0x175c
+ 0xfffffff0270c3718: mov w9, #0x1784
  0xfffffff0270c366c: add x8, x8, #0x151
- 0xfffffff0270c3670: mov w9, #0x1a36
+ 0xfffffff0270c37d4: mov w9, #0x1a5e
  0xfffffff0270c3788: add x9, x9, #0x159
- 0xfffffff0270c378c: mov w11, #0x1a3e
+ 0xfffffff0270c38f0: mov w11, #0x1a66
  0xfffffff0270c37d4: add x8, x8, #0xe1
- 0xfffffff0270c37d8: mov w11, #0x1a31
+ 0xfffffff0270c393c: mov w11, #0x1a59
```
##### `0xfffffff0270c8648` → `0xfffffff0270c87ac` (241 → 241 instrs — refs: 't8110dart_invalidate_tlb_by_dva', 'state', 't8110dart_invalidate_tlb')
```diff
  0xfffffff0270c8864: add x11, x8, #0x247
- 0xfffffff0270c8868: mov w8, #0xd51
+ 0xfffffff0270c89cc: mov w8, #0xd60
  0xfffffff0270c8874: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c8878: add x10, x10, #0x91
+ 0xfffffff0270c89dc: add x10, x10, #0x131
  0xfffffff0270c8998: add x8, x8, #0xe1
- 0xfffffff0270c899c: mov w11, #0xcf3
+ 0xfffffff0270c8b00: mov w11, #0xd02
  0xfffffff0270c89d4: add x8, x8, #0xe1
- 0xfffffff0270c89d8: mov w11, #0xd1f
+ 0xfffffff0270c8b3c: mov w11, #0xd2e
```
##### `0xfffffff0270e32d8` → `0xfffffff0270e3704` (185 → 185 instrs — refs: 'dispatch.c', 'sptm_dispatch', '%s(%s:%d) - caller_domain(%s), domain(%s), table(%s), endpoi')
```diff
  0xfffffff0270e33c8: stp x21, x22, [sp, #0x18]
- 0xfffffff0270e33cc: mov w8, #0x6d8
+ 0xfffffff0270e37f8: mov w8, #0x6d9
  0xfffffff0270e3428: add x8, x8, #0x2ba
- 0xfffffff0270e342c: mov w9, #0x115
+ 0xfffffff0270e3858: mov w9, #0x116
  0xfffffff0270e34b8: stp x21, x23, [sp, #0x18]
- 0xfffffff0270e34bc: mov w8, #0x709
+ 0xfffffff0270e38e8: mov w8, #0x70a
  0xfffffff0270e3554: stp x22, x23, [sp, #0x18]
- 0xfffffff0270e3558: mov w8, #0x6f4
+ 0xfffffff0270e3984: mov w8, #0x6f5
```
##### `0xfffffff0270eb490` → `0xfffffff0270eb8c0` (136 → 136 instrs — refs: 'sptm_last_phys', 'sptm_first_phys', 'root_pt')
```diff
  0xfffffff0270eb58c: add x8, x8, #0xd8b
- 0xfffffff0270eb590: mov w9, #0x358
+ 0xfffffff0270eb9c0: mov w9, #0x359
  0xfffffff0270eb5d4: stp x8, x9, [sp, #0x20]
- 0xfffffff0270eb5d8: mov w8, #0x361
+ 0xfffffff0270eba08: mov w8, #0x362
  0xfffffff0270eb620: add x8, x8, #0xd8b
- 0xfffffff0270eb624: mov w9, #0x371
+ 0xfffffff0270eba54: mov w9, #0x372
  0xfffffff0270eb668: stp x19, x8, [sp, #0x18]
- 0xfffffff0270eb66c: mov w8, #0x378
+ 0xfffffff0270eba9c: mov w8, #0x379
```
##### `0xfffffff0270eb6b0` → `0xfffffff0270ebae0` (157 → 157 instrs — refs: 'SPTM_KERNEL_ROOT_TABLE', 'sptm_validation.h', 'validate_aligned_vaddr')
```diff
  0xfffffff0270eb788: stp x8, x20, [sp, #0x20]
- 0xfffffff0270eb78c: mov w8, #0x201
+ 0xfffffff0270ebbbc: mov w8, #0x202
  0xfffffff0270eb838: add x10, x10, #0xd17
- 0xfffffff0270eb83c: mov w11, #0x1e1
+ 0xfffffff0270ebc6c: mov w11, #0x1e2
  0xfffffff0270eb884: add x8, x8, #0x6
- 0xfffffff0270eb888: mov w9, #0x1ef
+ 0xfffffff0270ebcb8: mov w9, #0x1f0
  0xfffffff0270eb8d8: stp x21, x20, [sp, #0x20]
- 0xfffffff0270eb8dc: mov w8, #0x209
+ 0xfffffff0270ebd0c: mov w8, #0x20a
```
##### `0xfffffff0270ebe38` → `0xfffffff0270ec268` (105 → 105 instrs — refs: 'shared_root_pt', 'sptm_validation.h', 'acquire_shared_root_pt')
```diff
  0xfffffff0270ebeb4: add x8, x8, #0x39d
- 0xfffffff0270ebeb8: mov w9, #0x2a1
+ 0xfffffff0270ec2e8: mov w9, #0x2a2
  0xfffffff0270ebf08: add x8, x8, #0x39d
- 0xfffffff0270ebf0c: mov w9, #0x2a7
+ 0xfffffff0270ec33c: mov w9, #0x2a8
  0xfffffff0270ebf50: stp x8, x9, [sp, #0x20]
- 0xfffffff0270ebf54: mov w8, #0x2b0
+ 0xfffffff0270ec384: mov w8, #0x2b1
  0xfffffff0270ebf94: stp x0, x8, [sp, #0x18]
- 0xfffffff0270ebf98: mov w8, #0x2b6
+ 0xfffffff0270ec3c8: mov w8, #0x2b7
```
##### `0xfffffff0270ebfdc` → `0xfffffff0270ec40c` (734 → 734 instrs — refs: 'crt_mapcnt_inc', 'release_shared_root_pt', 'release_root_pt')
```diff
  0xfffffff0270ec4ac: str x9, [sp, #0x30]
- 0xfffffff0270ec4b0: mov w9, #0x199
+ 0xfffffff0270ec8e0: mov w9, #0x19a
  0xfffffff0270ec4f8: add x8, x8, #0x6
- 0xfffffff0270ec4fc: mov w9, #0x24d
+ 0xfffffff0270ec92c: mov w9, #0x24e
  0xfffffff0270ec5a8: add x8, x8, #0x6
- 0xfffffff0270ec5ac: mov w9, #0x25c
+ 0xfffffff0270ec9dc: mov w9, #0x25d
  0xfffffff0270ec5c8: add x8, x8, #0x6
- 0xfffffff0270ec5cc: mov w9, #0x261
+ 0xfffffff0270ec9fc: mov w9, #0x262
```
##### `0xfffffff0270edd50` → `0xfffffff0270ee194` (106 → 106 instrs — refs: 'surt_frame', 'sptm_validation.h', 'acquire_surt_frame')
```diff
  0xfffffff0270eddd0: add x8, x8, #0xcf
- 0xfffffff0270eddd4: mov w9, #0x62a
+ 0xfffffff0270ee218: mov w9, #0x62b
  0xfffffff0270ede24: add x8, x8, #0xcf
- 0xfffffff0270ede28: mov w9, #0x630
+ 0xfffffff0270ee26c: mov w9, #0x631
  0xfffffff0270ede6c: stp x9, x10, [sp, #0x20]
- 0xfffffff0270ede70: mov w9, #0x639
+ 0xfffffff0270ee2b4: mov w9, #0x63a
  0xfffffff0270edeb0: stp x0, x8, [sp, #0x18]
- 0xfffffff0270edeb4: mov w8, #0x63f
+ 0xfffffff0270ee2f8: mov w8, #0x640
```
##### `0xfffffff0270f267c` → `0xfffffff0270f2ac0` (105 → 105 instrs — refs: 'stage2_root_pt', 'sptm_validation.h', 'acquire_stage2_root_pt')
```diff
  0xfffffff0270f26f8: add x8, x8, #0x696
- 0xfffffff0270f26fc: mov w9, #0x275
+ 0xfffffff0270f2b40: mov w9, #0x276
  0xfffffff0270f274c: add x8, x8, #0x696
- 0xfffffff0270f2750: mov w9, #0x27b
+ 0xfffffff0270f2b94: mov w9, #0x27c
  0xfffffff0270f2794: stp x8, x9, [sp, #0x20]
- 0xfffffff0270f2798: mov w8, #0x284
+ 0xfffffff0270f2bdc: mov w8, #0x285
  0xfffffff0270f27d8: stp x0, x8, [sp, #0x18]
- 0xfffffff0270f27dc: mov w8, #0x28a
+ 0xfffffff0270f2c20: mov w8, #0x28b
```
##### `0xfffffff0270b8058` → `0xfffffff0270b81bc` (67 → 67 instrs — refs: 'chosen/hibernation', '/Library/Caches/com.apple.xbs/0BB8184F-FCFF-4AB5-BDF3-6B30F4', 'chosen/hibernation node not found in DT for key')
```diff
  0xfffffff0270b80a0: adrp x0, 0xfffffff027007000
- 0xfffffff0270b80a4: add x0, x0, #0xbd0
+ 0xfffffff0270b8208: add x0, x0, #0xc70
  0xfffffff0270b8100: adrp x0, 0xfffffff027007000
- 0xfffffff0270b8104: add x0, x0, #0xbd0
+ 0xfffffff0270b8268: add x0, x0, #0xc70
  0xfffffff0270b8128: adrp x0, 0xfffffff027007000
- 0xfffffff0270b812c: add x0, x0, #0xbd0
+ 0xfffffff0270b8290: add x0, x0, #0xc70
```
##### `0xfffffff0270c2300` → `0xfffffff0270c2464` (157 → 157 instrs — refs: 't8110dart_write_dart_reg', '%s: dart %p (%s:%u): Invalid DART instance %u', 'dart_id')
```diff
  0xfffffff0270c2478: add x9, x9, #0x151
- 0xfffffff0270c247c: mov w10, #0x18dd
+ 0xfffffff0270c25e0: mov w10, #0x1905
  0xfffffff0270c24c4: add x9, x9, #0x151
- 0xfffffff0270c24c8: mov w10, #0x18e2
+ 0xfffffff0270c262c: mov w10, #0x190a
  0xfffffff0270c253c: add x9, x9, #0xe1
- 0xfffffff0270c2540: mov w11, #0x18da
+ 0xfffffff0270c26a4: mov w11, #0x1902
```
##### `0xfffffff0270c38fc` → `0xfffffff0270c3a60` (252 → 252 instrs — refs: 't8110dart_write_dart_reg', 't8110dart_read_dart_reg', '%s: dart %p (%s:%u): Invalid DART instance %u')
```diff
  0xfffffff0270c3b44: add x9, x9, #0x151
- 0xfffffff0270c3b48: mov w10, #0x1a15
+ 0xfffffff0270c3cac: mov w10, #0x1a3d
  0xfffffff0270c3c40: add x8, x8, #0x159
- 0xfffffff0270c3c44: mov w11, #0x1a1d
+ 0xfffffff0270c3da8: mov w11, #0x1a45
  0xfffffff0270c3cb4: add x8, x8, #0xe1
- 0xfffffff0270c3cb8: mov w11, #0x1a10
+ 0xfffffff0270c3e1c: mov w11, #0x1a38
```
##### `0xfffffff0270c827c` → `0xfffffff0270c83e0` (243 → 243 instrs — refs: 'level', 'tte->raw', 't8110dart.c')
```diff
  0xfffffff0270c8540: add x8, x8, #0xf90
- 0xfffffff0270c8544: mov w9, #0xf1d
+ 0xfffffff0270c86a8: mov w9, #0xf45
  0xfffffff0270c8578: add x11, x8, #0x247
- 0xfffffff0270c857c: mov w8, #0xf0c
+ 0xfffffff0270c86e0: mov w8, #0xf34
  0xfffffff0270c8588: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c858c: add x10, x10, #0x91
+ 0xfffffff0270c86f0: add x10, x10, #0x131
```
##### `0xfffffff0270cff74` → `0xfffffff0270d0168` (720 → 720 instrs — refs: 'apf-bypass', '%s-%d', 'vm-base')
```diff
  0xfffffff0270d07a0: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d07a4: add x10, x10, #0x91
+ 0xfffffff0270d0998: add x10, x10, #0x131
  0xfffffff0270d0930: add x8, x8, #0x507
- 0xfffffff0270d0934: mov w9, #0x1b16
+ 0xfffffff0270d0b28: mov w9, #0x1b3e
  0xfffffff0270d09d0: add x8, x8, #0x507
- 0xfffffff0270d09d4: mov w9, #0x1b22
+ 0xfffffff0270d0bc8: mov w9, #0x1b4a
```
##### `0xfffffff0270e2618` → `0xfffffff0270e2a44` (195 → 195 instrs — refs: 'table_id', 'sptm_validation.h', 'validate_sptm_dispatch_table_id')
```diff
  0xfffffff0270e2784: add x9, x9, #0x2c4
- 0xfffffff0270e2788: mov w10, #0x541
+ 0xfffffff0270e2bb4: mov w10, #0x542
  0xfffffff0270e2894: add x8, x8, #0x2ac
- 0xfffffff0270e2898: mov w9, #0x573
+ 0xfffffff0270e2cc4: mov w9, #0x574
  0xfffffff0270e28d8: add x8, x8, #0x2ac
- 0xfffffff0270e28dc: mov w9, #0x584
+ 0xfffffff0270e2d08: mov w9, #0x585
```
##### `0xfffffff0270e2b54` → `0xfffffff0270e2f80` (369 → 369 instrs — refs: 'dispatch.c', 'dispatch_state_machine', '%s(%s:%d) - txm_stack(%#llx), phys_type(%u), domain(%s), tab')
```diff
  0xfffffff0270e2f38: add x8, x8, #0x2ac
- 0xfffffff0270e2f3c: mov w9, #0xf9
+ 0xfffffff0270e3368: mov w9, #0xfa
  0xfffffff0270e2fb0: add x8, x8, #0x2ac
- 0xfffffff0270e2fb4: mov w9, #0xfe
+ 0xfffffff0270e33e0: mov w9, #0xff
  0xfffffff0270e3108: mov w17, #0xd7e1
- 0xfffffff0270e310c: adr x30, 0xfffffff0270e3114
+ 0xfffffff0270e3538: adr x30, 0xfffffff0270e3540
```
##### `0xfffffff0270e35bc` → `0xfffffff0270e39e8` (104 → 104 instrs — refs: 'dispatch.c', 'dispatch_cmd_call_from_xnu_handler', '%s(%s:%d) - caller_domain(%s), domain_id(%u), table(%s), end')
```diff
  0xfffffff0270e364c: stp x22, x21, [sp, #0x18]
- 0xfffffff0270e3650: mov w8, #0x6a3
+ 0xfffffff0270e3a7c: mov w8, #0x6a4
  0xfffffff0270e36d4: stp x19, x20, [sp, #0x18]
- 0xfffffff0270e36d8: mov w8, #0x68e
+ 0xfffffff0270e3b04: mov w8, #0x68f
  0xfffffff0270e374c: mov x1, x9
- 0xfffffff0270e3750: adr x30, 0xfffffff0270e3758
+ 0xfffffff0270e3b7c: adr x30, 0xfffffff0270e3b84
```
##### `0xfffffff0270e3c50` → `0xfffffff0270e4080` (176 → 176 instrs — refs: 'get_callee_state', '%s: [SPTM Dispatch] Invalid hop count in get_callee_state. h', 'dispatch_cmd_handler')
```diff
  0xfffffff0270e3e48: str x19, [sp, #0x20]
- 0xfffffff0270e3e4c: mov w9, #0xcf1
+ 0xfffffff0270e427c: mov w9, #0xcf2
  0xfffffff0270e3e9c: str x19, [sp, #0x20]
- 0xfffffff0270e3ea0: mov w9, #0xcfc
+ 0xfffffff0270e42d0: mov w9, #0xcfd
  0xfffffff0270e3f00: mov x1, #0x0
- 0xfffffff0270e3f04: adr x30, 0xfffffff0270e3f0c
+ 0xfffffff0270e4334: adr x30, 0xfffffff0270e433c
```
</details>

#### Added Functions (2)

| New VA | Instrs | Referenced Strings |
| :--- | ---: | :--- |
| `0xfffffff0270b2788` | `153` | `bootstrap_stage_enforce_before`, `%s: Unexpected bootstrap stages reached. Expected: %p, Actual: %…`, `page_count`, `base_addr`, +9 more |
| `0xfffffff0270b29ec` | `52` | `bootstrap_stage_enforce_after`, `%s: Expected bootstrap stages not reached. Expected: %p, Actual:…`, `sptm_init.c`, `sptm_remap_region_rnx`, +1 more |
