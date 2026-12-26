# SPTM High-Level Diff: 27.2 (24B91020) → 27.3 beta (24C5037i)

| Property | Old | New |
| :--- | :--- | :--- |
| **Binary Name** | `sptm.t8160.release` | `sptm.t8160.release` |
| **UUID** | `FE5EB997-1E8E-33AC-A83B-C990A7AB7072` | `DBDBA380-5197-3B86-AD8C-5ED396C4BF29` |
| **File Size** | `1,327,136` B | `1,310,752` B |
| **Semantic Strings** | `2604` | `2502` (+162 / -264) |

## Segment & Section Deltas

| Section | Old Size | New Size | Delta |
| :--- | ---: | ---: | ---: |
| `__TEXT.__cstring` | `0x163e4` (91108) | `0x152bd` (86717) | `-4391` |
| `__TEXT.__const` | `0xaa4` (2724) | `0xa4c` (2636) | `-88` |
| `__TEXT.__binname` | `0x40` (64) | `0x40` (64) | `0` |
| `__TEXT.__chain_starts` | `0x14` (20) | `0x14` (20) | `0` |
| `__DATA_CONST.__const` | `0x7c00` (31744) | `0x7bf8` (31736) | `-8` |
| `__LATE_CONST.__late_const` | `0x8c890` (575632) | `0x8c890` (575632) | `0` |
| `__TEXT_EXEC.__text` | `0x616d4` (399060) | `0x5d7bc` (382908) | `-16152` |
| `__TEXT_EXEC.__exc` | `0x2000` (8192) | `0x2000` (8192) | `0` |
| `__LAST.__pinst` | `0xc` (12) | `0xc` (12) | `0` |
| `__DATA.__data` | `0xf` (15) | `0xf` (15) | `0` |
| `__DATA.__auth_ptr` | `0x18` (24) | `0x18` (24) | `0` |
| `__DATA.__bss` | `0x60a8` (24744) | `0x60a8` (24744) | `0` |
| `__DATA.__common` | `0x9208` (37384) | `0x9208` (37384) | `0` |
| `__BOOTDATA.__data` | `0x18000` (98304) | `0x18000` (98304) | `0` |

## Categorized String & Security-Boundary Deltas

#### Violations (+40 / -41)

```diff
+ VIOLATION_GEN3_DART_FREE_TABLE_IN_USE
+ VIOLATION_GEN3_DART_INVALID_ADDRESS
+ VIOLATION_GEN3_DART_INVALID_DART_ID
+ VIOLATION_GEN3_DART_INVALID_DART_INSTANCE
+ VIOLATION_GEN3_DART_INVALID_DVA
+ VIOLATION_GEN3_DART_INVALID_DVA_END
+ VIOLATION_GEN3_DART_INVALID_ERR_MASK
+ VIOLATION_GEN3_DART_INVALID_FTE_TYPE
+ VIOLATION_GEN3_DART_INVALID_HARDWARE_VERSION
+ VIOLATION_GEN3_DART_INVALID_INTERMEDIATE_LEVEL_TTE
+ VIOLATION_GEN3_DART_INVALID_LEVEL
+ VIOLATION_GEN3_DART_INVALID_MAPPING
+ VIOLATION_GEN3_DART_INVALID_MAP_OPTION
+ VIOLATION_GEN3_DART_INVALID_NBYTES
+ VIOLATION_GEN3_DART_INVALID_POWER_STATE
+ VIOLATION_GEN3_DART_INVALID_PTE
+ VIOLATION_GEN3_DART_INVALID_PTE_REMAP
+ VIOLATION_GEN3_DART_INVALID_RETYPE_DART_ID
+ VIOLATION_GEN3_DART_INVALID_RETYPE_LEVEL
+ VIOLATION_GEN3_DART_INVALID_RETYPE_NEW_TYPE
+ VIOLATION_GEN3_DART_INVALID_RETYPE_SID
+ VIOLATION_GEN3_DART_INVALID_SID
+ VIOLATION_GEN3_DART_INVALID_SK_POLLER
+ VIOLATION_GEN3_DART_INVALID_SMMU_WINDOW
+ VIOLATION_GEN3_DART_INVALID_STT_DEPTH
+ VIOLATION_GEN3_DART_INVALID_STT_INDEX
+ VIOLATION_GEN3_DART_INVALID_TARGET_LEVEL_TTE
+ VIOLATION_GEN3_DART_INVALID_TLB_OP_INDEX
+ VIOLATION_GEN3_DART_INVALID_TSD_DART_ID
+ VIOLATION_GEN3_DART_INVALID_TSD_LEVEL
+ VIOLATION_GEN3_DART_INVALID_TSD_SID
+ VIOLATION_GEN3_DART_INVALID_UNMAP
+ VIOLATION_GEN3_DART_MULTIPLE_MAP_TABLE
+ VIOLATION_GEN3_DART_PROT_MISMATCH
+ VIOLATION_GEN3_DART_PS_WR_DIS_RACE
+ VIOLATION_GEN3_DART_RACE
+ VIOLATION_GEN3_DART_SID_ACCESS_DENIED
+ VIOLATION_GEN3_DART_SID_RACE
+ VIOLATION_GEN3_DART_SID_TRANSLATION_DISABLED
+ VIOLATION_GEN3_DART_UNPERMITTED_TLIMIT_CLAMP
- VIOLATION_T8110_DART_FREE_TABLE_IN_USE
- VIOLATION_T8110_DART_INVALID_ADDRESS
- VIOLATION_T8110_DART_INVALID_DART_ID
- VIOLATION_T8110_DART_INVALID_DART_INSTANCE
- VIOLATION_T8110_DART_INVALID_DVA
- VIOLATION_T8110_DART_INVALID_DVA_END
- VIOLATION_T8110_DART_INVALID_ERR_MASK
- VIOLATION_T8110_DART_INVALID_FTE_TYPE
- VIOLATION_T8110_DART_INVALID_HARDWARE_VERSION
- VIOLATION_T8110_DART_INVALID_INTERMEDIATE_LEVEL_TTE
- VIOLATION_T8110_DART_INVALID_LEVEL
- VIOLATION_T8110_DART_INVALID_MAPPING
- VIOLATION_T8110_DART_INVALID_MAP_OPTION
- VIOLATION_T8110_DART_INVALID_NBYTES
- VIOLATION_T8110_DART_INVALID_POWER_STATE
- VIOLATION_T8110_DART_INVALID_PTE
- VIOLATION_T8110_DART_INVALID_PTE_REMAP
- VIOLATION_T8110_DART_INVALID_RETYPE_DART_ID
- VIOLATION_T8110_DART_INVALID_RETYPE_LEVEL
- VIOLATION_T8110_DART_INVALID_RETYPE_NEW_TYPE
- VIOLATION_T8110_DART_INVALID_RETYPE_SID
- VIOLATION_T8110_DART_INVALID_SID
- VIOLATION_T8110_DART_INVALID_SK_POLLER
- VIOLATION_T8110_DART_INVALID_SMMU_WINDOW
- VIOLATION_T8110_DART_INVALID_STT_DEPTH
- VIOLATION_T8110_DART_INVALID_STT_INDEX
- VIOLATION_T8110_DART_INVALID_TARGET_LEVEL_TTE
- VIOLATION_T8110_DART_INVALID_TLB_OP_INDEX
- VIOLATION_T8110_DART_INVALID_TSD_DART_ID
- VIOLATION_T8110_DART_INVALID_TSD_LEVEL
- VIOLATION_T8110_DART_INVALID_TSD_SID
- VIOLATION_T8110_DART_INVALID_UNMAP
- VIOLATION_T8110_DART_MULTIPLE_MAP_TABLE
- VIOLATION_T8110_DART_PROT_MISMATCH
- VIOLATION_T8110_DART_PS_WR_DIS_RACE
- VIOLATION_T8110_DART_RACE
- VIOLATION_T8110_DART_SID_ACCESS_DENIED
- VIOLATION_T8110_DART_SID_RACE
- VIOLATION_T8110_DART_SID_TRANSLATION_DISABLED
- VIOLATION_T8110_DART_UNGANG_GAPF_RACE
- VIOLATION_T8110_DART_UNPERMITTED_TLIMIT_CLAMP
```

#### DART / IOMMU / UAT / SART (+113 / -195)

```diff
+ %s: dart %p (%s:%u): Cannot put SID %d in bypass because this DART has no BPFs!
+ %s: dart %p (%s:%u): DART instance %u: Attempt to modify APF locked reg at offset 0x%x 0x%08x->0x%08x
+ %s: dart %p (%s:%u): DART instance %u: Attempt to modify locked reg at offset 0x%x 0x%08x->0x%08x
+ %s: dart %p (%s:%u): DART instance %u: HW reported num_sids %u exceeds GEN3_DART_MAX_SIDS %u
+ %s: dart %p (%s:%u): DART instance %u: Inconsistent hardware definition: min_page %#x hw %#x
+ %s: dart %p (%s:%u): DART instance %u: SID %u page limits [%#x..%#x) outside required limits [%#x..%#x)
+ %s: dart %p (%s:%u): DART instance %u: SID %u page limits not set [%#x..%#x)
+ %s: dart %p (%s:%u): Invalid flush-by-DVA range [%#x,%#x]
+ %s: dart %p (%s:%u): SID %u end page %u is greater than maximum
+ %s: dart %p (%s:%u): TLBI aperture base not mapped
+ %s: dart %p (%s:%u): The scratch size requested must be <= GEN3_DART_PAGE_SIZE
+ %s: dart %p (%s:%u): gen3 DART allows PTE remap only from carveout 
+ %s: dart %p (%s:%u): tlbi-aperture-offset not set
+ %s: dart %s:%s:%d:  DART TLBI Aperture not defined, add dart-tlbi-aperture property
+ %s: dart %s:%s:%d: reg property not defined for dart-tlbi-aperture
+ SPTM_GEN3_DART_CLAMP_TLIMITS
+ SPTM_GEN3_DART_CLEAR_ALL_INTERRUPTS
+ SPTM_GEN3_DART_CLEAR_ERR
+ SPTM_GEN3_DART_CLEAR_EXCEPTION
+ SPTM_GEN3_DART_CLEAR_PERF_INTERRUPTS
+ SPTM_GEN3_DART_DISABLE_ALL_INTERRUPTS
+ SPTM_GEN3_DART_DISABLE_TRANSLATION
+ SPTM_GEN3_DART_ENABLE_TRANSLATION
+ SPTM_GEN3_DART_INIT
+ SPTM_GEN3_DART_MAP
+ SPTM_GEN3_DART_MAP_TABLE
+ SPTM_GEN3_DART_POWERDOWN
+ SPTM_GEN3_DART_POWERUP
+ SPTM_GEN3_DART_QUERY_TLB
+ SPTM_GEN3_DART_READ_SMMU_STT_INDEX
+ SPTM_GEN3_DART_SET_SMMU_WINDOW
+ SPTM_GEN3_DART_SK_POWER_ASSERT
+ SPTM_GEN3_DART_SK_POWER_RELEASE
+ SPTM_GEN3_DART_SK_TLBI_BARRIER
+ SPTM_GEN3_DART_SK_TLBI_REQUEST
+ SPTM_GEN3_DART_TEST_TRANSLATION
+ SPTM_GEN3_DART_UNMAP
+ SPTM_GEN3_DART_UNMAP_TABLE
+ Sources/SPTM/sptm/iommu/dart/gen3dart.c
+ gen3dart
+ gen3dart.c
+ gen3dart_addr_to_page
+ gen3dart_addr_to_te_phy
+ gen3dart_bootstrap
+ gen3dart_bootstrap_allocate
+ gen3dart_bootstrap_dapf_instance_properties
+ gen3dart_bootstrap_dart_instance_properties
+ gen3dart_bootstrap_dart_instances
+ gen3dart_bootstrap_instance
+ gen3dart_bootstrap_preconfig_exception_sid
+ gen3dart_bootstrap_sid
+ gen3dart_bootstrap_sids
+ gen3dart_bootstrap_smmu_instance_properties
+ gen3dart_bootstrap_tz
+ gen3dart_carveout_phys_to_papt
+ gen3dart_cmaint_tlbi
+ gen3dart_dart_regs_are_locked
+ gen3dart_enable_translation
+ gen3dart_get_sid_property
+ gen3dart_init_instance
+ gen3dart_invalidate_tlb
+ gen3dart_invalidate_tlb_by_dva
+ gen3dart_invalidate_tlb_by_sid
+ gen3dart_new_sid
+ gen3dart_poll
+ gen3dart_powerup_instance
+ gen3dart_read_dapf_reg
+ gen3dart_read_dart_reg
+ gen3dart_retype_in
+ gen3dart_sid_is_valid
+ gen3dart_tlb_flush_unlock
+ gen3dart_update_ttbr
+ gen3dart_validate_carveout_table
+ gen3dart_validate_tunable
+ gen3dart_validation.h
+ gen3dart_verify_bypass
+ gen3dart_verify_dapf_preconfiguration
+ gen3dart_verify_dapf_reg
+ gen3dart_verify_dart_reg
+ gen3dart_verify_sid_config
+ ... (33 more added)
- %s: dart %p (%s:%u): %hu: Per-SID vm-base/vm-size override not supported for this class of DART
- %s: dart %p (%s:%u): %s and %s are mutually exclusive
- %s: dart %p (%s:%u): %s clock protection configuration
- %s: dart %p (%s:%u): '%s' property not permitted
- %s: dart %p (%s:%u): APF bypass and Dynamic SIDs are mutually exclusive
- %s: dart %p (%s:%u): APF slice %u instance %u can not have both dual-vc-llt-workaround and alllow-dram-apf-slices properties
- %s: dart %p (%s:%u): DART CMAINT TLBI support is not enabled
- %s: dart %p (%s:%u): DART instance %d: invalid SID %u legacy bypass addr 0x%llx
- %s: dart %p (%s:%u): DART instance %u SID %u invalid translation setting
- %s: dart %p (%s:%u): DART instance %u uses dual-vc-llt-workaround, but has no APF
- %s: dart %p (%s:%u): DART instance %u: Attempt to modify locked reg at offset %x 0x%08x->0x%08x
- %s: dart %p (%s:%u): DART instance %u: HW reported num_sids %u exceeds T8110_DART_MAX_SIDS %u
- %s: dart %p (%s:%u): DART instance %u: Inconsistent hardware definition: min_page %#llx hw %#x
- %s: dart %p (%s:%u): DART instance %u: SID %u inconsistent APF bypass configuration: actual %#x expected %#x
- %s: dart %p (%s:%u): DART instance %u: SID %u page limits [%#llx..%#llx) outside required limits [%#llx..%#llx)
- %s: dart %p (%s:%u): DART instance %u: SID %u page limits not set [%#llx..%#llx)
- %s: dart %p (%s:%u): DART instance %u: SID %u translation disabled
- %s: dart %p (%s:%u): DART instance %u: SID %u unexpected non-zero TTBR for full bypass %#llx
- %s: dart %p (%s:%u): DART instance %u: SID %u unexpected zero TTBR for legacy bypass %#llx
- %s: dart %p (%s:%u): DART instance %u: SID %u: 3-level translation with noncompliant dead mappings and flush-by-DVA is unsupported on pre-Gen3 DARTs
- %s: dart %p (%s:%u): DART instance %u: Unrecoverable secondary error 0x%08x
- %s: dart %p (%s:%u): DART instance %u: invalid SID %u full bypass addr %#llx
- %s: dart %p (%s:%u): Flush Unlock not supported
- %s: dart %p (%s:%u): GAPF instance %u 'reg' not page sized
- %s: dart %p (%s:%u): Inconsistent %s GAPF filter slice control: %#x
- %s: dart %p (%s:%u): Inconsistent clock protection configuration
- %s: dart %p (%s:%u): Inconsistent power %s GAPF slice_ctrl: %#x
- %s: dart %p (%s:%u): Inconsistent unganged clock protection configuration
- %s: dart %p (%s:%u): Inconsistent unganged clock protection counter
- %s: dart %p (%s:%u): Invalid '%s': %#x
- %s: dart %p (%s:%u): Invalid '%s': %#x max %x
- %s: dart %p (%s:%u): Invalid 'piogw_ps_protection' size (%d)
- %s: dart %p (%s:%u): Invalid GAPF instance %u
- %s: dart %p (%s:%u): Invalid GAPF_CFG: %#x
- %s: dart %p (%s:%u): Invalid GAPF_LOCK: %#x
- %s: dart %p (%s:%u): Invalid PIOGW instance %u
- %s: dart %p (%s:%u): Invalid PIOGW slice (%d) or address (%#llx)
- %s: dart %p (%s:%u): Invalid SID (%u) configured as bypass
- %s: dart %p (%s:%u): Invalid flush-by-DVA range [%#llx,%#llx]
- %s: dart %p (%s:%u): Invalid poller type %d
- %s: dart %p (%s:%u): Invalid slice address range: %#x..%x
- %s: dart %p (%s:%u): Multiple instances using dual vc limits
- %s: dart %p (%s:%u): Non-compliant dead page mapping not supported
- %s: dart %p (%s:%u): Not serialized request from %s

- %s: dart %p (%s:%u): PS write disable: %s GAPF configuration
- %s: dart %p (%s:%u): SID %u end page %llu is greater than maximum
- %s: dart %p (%s:%u): TZ Dead Page is not supported for hw version: %#hx
- %s: dart %p (%s:%u): The scratch size requested must be <= T8110_DART_PAGE_SIZE
- %s: dart %p (%s:%u): dual VC LLT limit %d is invalid: [%#llx,%#llx]
- %s: dart %p (%s:%u): flush-by-dva not supported
- %s: dart %p (%s:%u): invalid dual-vc-llt-workaround size
- %s: dart %p (%s:%u): mis-aligned GAPF register base %#llx
- %s: dart %p (%s:%u): num_dual_vc_limits %u exceed maximum %u
- %s: dart %s:%s:%d: Failed to clear WR_DIS bit
- %s: dart %s:%s:%d: Failed to set WR_DIS bit
- %s: dart %s:%s:%d: Invalid ps wr_dis id
- %s: dart %s:%s:%d: invalid papt returned by iommu_bootstrap_register_io_range
- %s: dart %s:%s:%d: ps refcount overflow
- %s: dart %s:%s:%d: ps refcount underflow
- %s: dart %s:%s:%d: unexpected size for 'dart-clock-gapf-ungang-count'
- %s: dart %s:%s:%d: unexpected size for 'dart-clock-gapf-ungang-entries'
- %s: dart %s:%s:%d: unexpected size for 'dart-gapf-sr-region'
- %s: dart %s:%s:%d: unexpected size for 'dart-ps-wr-dis-entries'
- (&dart_gapf_ungang_map[state->gapf_ungang_map_index].lock)
- SPTM_T8110_DART_CLAMP_TLIMITS
- SPTM_T8110_DART_CLEAR_ALL_INTERRUPTS
- SPTM_T8110_DART_CLEAR_ERR
- SPTM_T8110_DART_CLEAR_EXCEPTION
- SPTM_T8110_DART_CLEAR_PERF_INTERRUPTS
- SPTM_T8110_DART_DISABLE_ALL_INTERRUPTS
- SPTM_T8110_DART_DISABLE_TRANSLATION
- SPTM_T8110_DART_ENABLE_TRANSLATION
- SPTM_T8110_DART_INIT
- SPTM_T8110_DART_MAP
- SPTM_T8110_DART_MAP_TABLE
- SPTM_T8110_DART_POWERDOWN
- SPTM_T8110_DART_POWERUP
- SPTM_T8110_DART_QUERY_TLB
- SPTM_T8110_DART_READ_SMMU_STT_INDEX
- SPTM_T8110_DART_SET_SMMU_WINDOW
- ... (115 more removed)
```

#### Dispatch / Retype / Locking (+6 / -3)

```diff
+ %s(%s:%d) - papt_start(%#llx), num_mappings(%u), flags(%#x)

+ SPTM_FUNCTIONID_REMAP_REGION_RNX
+ sptm_prepare_region_for_remapping
+ sptm_remap_region_rnx
+ target_papt.num_mappings
+ target_papt.start
- (&ps_wr_dis_lock)
- clock-protection-slice-index
- clock-protection-wr-dis-id
```

#### Other (+3 / -25)

```diff
+ %s: (range %s): no primary range found for requested alias at phys %p, size %u
+ %s: (range %s): reserved VA range must not have a physical address
+ SPTM-820.60.12|2026-10-24:01:08:56.464194|
- GAPF
- GAPF slice ctrl
- Inconsistent
- Missing
- PIOGW
- PSWRDIS
- SPTM-820.40.24|2026-10-03:15:39:53.723193|
- allow-apf-sid-remap
- allow-mixed-bypass-mode
- apf-bypass
- down
- dual-vc-llt-workaround-%d
- err_mask
- ignore-secondary
- no-sleep
- piogw-ps-protection
- power up
- set
- slice_index
- state->gapfs[instance].register_base
- state->piogws[instance].register_base
- te
- up
- way
- xnu
```

### __TEXT_EXEC.__text Function Diff

- **Functions**: `598` → `588` (`identical=457`, `changed=86`, `added=45`, `removed=55`)

#### Changed Functions

| Old VA | New VA | Instrs (Old → New) | Changed Ops | Referenced Strings |
| :--- | :--- | :---: | ---: | :--- |
| `0xfffffff0270ce800` | `0xfffffff0270ce800` | `258 → 137` | `66` | `sptm_slide_region`, `%s: Number of supported PAPT ranges has been exhausted`, `target_papt.num_mappings`, `target_papt.start`, +12 more |
| `0xfffffff02710d9ec` | `0xfffffff0271099f0` | `315 → 320` | `33` | `supported_geometries[stage]`, `stage`, `attr_idx`, `sptm_validation.h`, +23 more |
| `0xfffffff0270f3ca4` | `0xfffffff0270efa1c` | `75 → 231` | `26` | `bootstrap_stage_enforce_before`, `%s: Unexpected bootstrap stages reached. Expected: %p, Actual: %…`, `bootstrap_register_papt_range`, `%s: (range %s): Invalid bootstrap type %u`, +6 more |
| `0xfffffff0270d0a80` | `0xfffffff0270d0bc0` | `708 → 715` | `15` | `/cpus`, `die-id`, `CTRR-C`, `validate_ctXr_region_bounds`, +25 more |
| `0xfffffff0270f7b84` | `0xfffffff0270f3b6c` | `3402 → 3402` | `14` | `/`, `/defaults`, `pmap-io-ranges`, `dynamic iboot`, +97 more |
| `0xfffffff0270fd200` | `0xfffffff0270f91e8` | `255 → 261` | `14` | `sptm_types.c`, `shared_region_alloc`, `%s(%s:%d)`, `supported_geometries[stage]`, +19 more |
| `0xfffffff027103ffc` | `0xfffffff027100000` | `1747 → 1747` | `14` | `/Library/Caches/com.apple.xbs/0BB8184F-FCFF-4AB5-BDF3-6B30F4979E…`, `Could not find device tree in handoff region`, `!(io_range->flags & HIB_PHYS_RANGE_FLAG_PROHIBITED)`, `chosen/memory-map`, +54 more |
| `0xfffffff0270d62b8` | `0xfffffff0270d6414` | `681 → 681` | `10` | `frame_release`, `%s: rw_guard_release_shared: %p`, `sptm_hibentry.c`, `sptm_hib_begin`, +29 more |
| `0xfffffff0270f4320` | `0xfffffff0270f0308` | `3511 → 3511` | `10` | `/chosen`, `dram-base`, `dram-size`, `SPTM Boot Pages`, +69 more |
| `0xfffffff027106cd0` | `0xfffffff027102cd4` | `2240 → 2240` | `9` | `key-sptm-ctrr`, `key-xnu-ctrr`, `key-exclave-original`, `key-exclave`, +37 more |
| `0xfffffff02710bb60` | `0xfffffff027107b64` | `284 → 284` | `9` | `sptm_last_phys`, `sptm_first_phys`, `user_root_pt`, `sptm_validation.h`, +13 more |
| `0xfffffff0270bf934` | `0xfffffff0270bf934` | `31 → 35` | `6` | — |
| `0xfffffff0270daa58` | `0xfffffff0270dabb4` | `472 → 472` | `6` | `addr`, `nvme_validation.h`, `validate_nvme_page`, `%s(%s:%d) - %s(%#llx)\n`, +29 more |
| `0xfffffff02710ead0` | `0xfffffff02710aae8` | `178 → 178` | `6` | `SPTM_KERNEL_ROOT_TABLE`, `max_page_count`, `page_count`, `sptm_validation.h`, +12 more |
| `0xfffffff027113cb0` | `0xfffffff02710fcc8` | `487 → 487` | `6` | `sptm_tag_op`, `%s: SPTM_UPDATE_DEFER_TLBI passed for untag operation?!`, `sptm_last_phys`, `sptm_first_phys`, +28 more |
| `0xfffffff027102d70` | `0xfffffff0270fed70` | `185 → 185` | `4` | `dispatch.c`, `sptm_dispatch`, `%s(%s:%d) - caller_domain(%s), domain(%s), table(%s), endpoint_i…`, `64`, +7 more |
| `0xfffffff02710b638` | `0xfffffff02710763c` | `136 → 136` | `4` | `sptm_last_phys`, `sptm_first_phys`, `root_pt`, `sptm_validation.h`, +7 more |
| `0xfffffff02710b858` | `0xfffffff02710785c` | `157 → 157` | `4` | `SPTM_KERNEL_ROOT_TABLE`, `sptm_validation.h`, `validate_aligned_vaddr`, `%s(%s:%d) - root_pt_fte(%p), root_pt_fte->type(%s), aligned_vadd…`, +7 more |
| `0xfffffff02710bfd0` | `0xfffffff027107fd4` | `105 → 105` | `4` | `shared_root_pt`, `sptm_validation.h`, `acquire_shared_root_pt`, `%s(%s:%d) - %s(%#llx)\n`, +6 more |
| `0xfffffff02710c174` | `0xfffffff027108178` | `734 → 734` | `4` | `crt_mapcnt_inc`, `release_shared_root_pt`, `release_root_pt`, `cpu_root_table_tsd`, +40 more |
| `0xfffffff02710ded8` | `0xfffffff027109ef0` | `106 → 106` | `4` | `surt_frame`, `sptm_validation.h`, `acquire_surt_frame`, `%s(%s:%d) - %s(%#llx)\n`, +6 more |
| `0xfffffff027112c38` | `0xfffffff02710ec50` | `105 → 105` | `4` | `stage2_root_pt`, `sptm_validation.h`, `acquire_stage2_root_pt`, `%s(%s:%d) - %s(%#llx)\n`, +6 more |
| `0xfffffff0270d45e0` | `0xfffffff0270d473c` | `67 → 67` | `3` | `chosen/hibernation`, `/Library/Caches/com.apple.xbs/0BB8184F-FCFF-4AB5-BDF3-6B30F4979E…`, `chosen/hibernation node not found in DT for key`, `key has unexpected size`, +2 more |
| `0xfffffff0270fb0ac` | `0xfffffff0270f7094` | `325 → 325` | `3` | `AVAILABLE`, `sapt_paddr_to_pai`, `%s: Address 0x%llx not within DRAM`, `sptm_bootstrap_finalize`, +18 more |
| `0xfffffff0271020f0` | `0xfffffff0270fe0f0` | `191 → 191` | `3` | `table_id`, `sptm_validation.h`, `validate_sptm_dispatch_table_id`, `%s(%s:%d) - %s(%#llx)\n`, +12 more |
| `0xfffffff02710260c` | `0xfffffff0270fe60c` | `361 → 361` | `3` | `dispatch.c`, `dispatch_state_machine`, `%s(%s:%d) - txm_stack(%#llx), phys_type(%u), domain(%s), table(%…`, `INVALID_DISPATCH_STATE`, +20 more |
| `0xfffffff027103054` | `0xfffffff0270ff054` | `104 → 104` | `3` | `dispatch.c`, `dispatch_cmd_call_from_xnu_handler`, `%s(%s:%d) - caller_domain(%s), domain_id(%u), table(%s), endpoin…`, `SPTM_DISPATCH_TABLE_XNU_BOOTSTRAP`, +2 more |
| `0xfffffff0271037c0` | `0xfffffff0270ff7c4` | `172 → 172` | `3` | `get_callee_state`, `%s: [SPTM Dispatch] Invalid hop count in get_callee_state. hop_c…`, `dispatch_cmd_handler`, `%s: Invalid calling_exec_mode %u`, +4 more |
| `0xfffffff027103aa0` | `0xfffffff0270ffaa4` | `23 → 23` | `3` | — |
| `0xfffffff02710a870` | `0xfffffff027106874` | `882 → 882` | `3` | `page_paddr`, `sptm.c`, `sptm_map_page`, `%s(%s:%d) - %s(%#llx)\n`, +36 more |
| `0xfffffff027113930` | `0xfffffff02710f948` | `155 → 155` | `3` | `jop_key`, `discriminator`, `key`, `value`, +15 more |
| `0xfffffff0271145fc` | `0xfffffff027110614` | `232 → 232` | `3` | `XNU_DEFAULT`, `sptm_guest_dispatch`, `%s: per-cpu last_avncr_paddr already set (%llx)`, `sptm.c`, +15 more |
| `0xfffffff0270cecd4` | `0xfffffff0270cee14` | `69 → 69` | `2` | `sptm_cpu_id`, `sptm_init.c`, `sptm_output_area`, `%s(%s:%d) - %s(%#llx)\n`, +4 more |
| `0xfffffff0270cede8` | `0xfffffff0270cef28` | `1762 → 1762` | `2` | `random-seed`, `cl4-entropy`, `/chosen`, `kernel-ctrr-to-be-enabled`, +93 more |
| `0xfffffff0270d523c` | `0xfffffff0270d5398` | `362 → 362` | `2` | `/Library/Caches/com.apple.xbs/0BB8184F-FCFF-4AB5-BDF3-6B30F4979E…`, `key is all-zero`, `key not found in DT`, `/Library/Caches/com.apple.xbs/E6EECBFA-A35F-4C31-99B3-BA4E76C73F…` |
| `0xfffffff0270deb8c` | `0xfffffff0270eb428` | `248 → 248` | `2` | `sart_bootstrap_register_bootloader_mappings`, `%s: Invalid bootloader mapping covers managed memory %llx`, `sart_read_reg`, `%s: Invalid SART offset %x`, +16 more |
| `0xfffffff0270f059c` | `0xfffffff0270ec314` | `229 → 229` | `2` | `width`, `paddr`, `sptm_io.c`, `sptm_iofilter_protected_write`, +15 more |
| `0xfffffff0270f1044` | `0xfffffff0270ecdbc` | `328 → 328` | `2` | `cpu_root_table_tsd`, `%s: Type (%s) class of FTE (%p) does not match the type class of…`, `INVALID_FRAME_TYPE`, `table_paddr`, +6 more |
| `0xfffffff0270fbe60` | `0xfffffff0270f7e48` | `157 → 157` | `2` | `sptm_validation.h`, `validate_sk_flags`, `%s(%s:%d) - sk_flags(%u), new_type(%s)\n`, `tag_storage_page_tsd`, +7 more |
| `0xfffffff0270ff2ac` | `0xfffffff0270fb2ac` | `133 → 133` | `2` | `XNU_IO`, `io_range_tsd`, `%s: Type (%s) class of FTE (%p) does not match the type class of…` |
| `0xfffffff0271035cc` | `0xfffffff0270ff5cc` | `58 → 59` | `2` | — |
| `0xfffffff027110214` | `0xfffffff02710c22c` | `366 → 366` | `2` | `options`, `sanitize_integer(disjoint_ops_U.UNSAFE_VALUE)`, `sanitize_integer(paddr_U.UNSAFE_VALUE)`, `sptm.c`, +25 more |
| `0xfffffff0271116a0` | `0xfffffff02710d6b8` | `106 → 106` | `2` | `cpu_root_table_tsd_const`, `%s: Type (%s) class of FTE (%p) does not match the type class of…`, `end_vaddr`, `size`, +5 more |
| `0xfffffff027112998` | `0xfffffff02710e9b0` | `168 → 168` | `2` | `release_shared_root_pt`, `release_root_pt`, `release_user_root_pt`, `%s: rw_guard_release_shared: %p`, +7 more |
| `0xfffffff0271130f0` | `0xfffffff02710f108` | `317 → 317` | `2` | `release_shared_root_pt`, `release_root_pt`, `sptm.c`, `sptm_guest_exit`, +16 more |
| `0xfffffff0270b84cc` | `0xfffffff0270b84cc` | `1392 → 1392` | `1` | — |
| `0xfffffff0270c7360` | `0xfffffff0270c7360` | `306 → 306` | `1` | `sptm_last_phys`, `sptm_first_phys`, `paddr`, `sptm_validation.h`, +22 more |
| `0xfffffff0270c9d88` | `0xfffffff0270c9d88` | `108 → 108` | `1` | `maximum`, `size`, `sptm_validation.h`, `validate_size`, +7 more |
| `0xfffffff0270ce430` | `0xfffffff0270ce430` | `244 → 244` | `1` | `/cpus`, `reg`, `cpu-impl-reg`, `acc-impl-reg`, +15 more |
| `0xfffffff0270cec8c` | `0xfffffff0270cedcc` | `18 → 18` | `1` | `physical_id`, `sptm_init.c`, `sptm_cpu_id`, `%s(%s:%d) - %s(%#llx)\n` |
| `0xfffffff0270d1f04` | `0xfffffff0270d2060` | `93 → 93` | `1` | `SPTM-820.60.12\|2026-10-24:01:08:56.464194\|`, `SPTM-820.40.24\|2026-10-03:15:39:53.723193\|` |
| `0xfffffff0270d21bc` | `0xfffffff0270d2318` | `192 → 192` | `1` | `BootKC-rx`, `sptm_bootstrap_validate_alias_ranges`, `%s: %p in alias papt range %u has mismatched physical mapping (%…`, `%s: %p in alias papt range %u has mismatched PTE (%#llx != %#llx…`, +11 more |
| `0xfffffff0270d7bbc` | `0xfffffff0270d7d18` | `180 → 180` | `1` | `sptm_hib_finalize_image`, `%s: Finalizing the image but the SHA context is not set correctl…`, `sptm_last_phys`, `sptm_first_phys`, +15 more |
| `0xfffffff0270de088` | `0xfffffff0270ea924` | `160 → 160` | `1` | `size`, `paddr`, `IOMMU_ID_SART`, `sart_validation.h`, +12 more |
| `0xfffffff0270de458` | `0xfffffff0270eacf4` | `293 → 293` | `1` | `perms`, `sart_instance->iommu_instance.iommu_id`, `IOMMU_ID_SART`, `sart_validation.h`, +18 more |
| `0xfffffff0270f0930` | `0xfffffff0270ec6a8` | `396 → 396` | `1` | `DeviceTree`, `reg`, `reg-`, `%s(%s:%d) - %s(%#llx), %s(%#llx), %s(%#llx), %s(%#llx), %s(%#llx…`, +18 more |
| `0xfffffff0270fc544` | `0xfffffff0270f852c` | `64 → 64` | `1` | `SPTM_IOMMUS_N_IDS`, `iommu_id`, `sptm_validation.h`, `validate_iommu_id`, +3 more |
| `0xfffffff0270fc7dc` | `0xfffffff0270f87c4` | `22 → 22` | `1` | `level`, `root_pt_fte`, `sptm_validation.h`, `validate_pt_level`, +1 more |
| `0xfffffff027102424` | `0xfffffff0270fe424` | `99 → 99` | `1` | `BootKC-rx`, `*xnu_exc_return_handler`, `return_addr`, `dispatch.c`, +8 more |
| `0xfffffff027102bb0` | `0xfffffff0270febb0` | `36 → 36` | `1` | `handle_exception_action`, `%s: xnu_exc_return_handler not registered`, `%s: vector_type not valid` |
| … | … | … | … | _26 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 86)</i></summary>

##### `0xfffffff0270ce800` → `0xfffffff0270ce800` (258 → 137 instrs — refs: 'sptm_slide_region', '%s: Number of supported PAPT ranges has been exhausted', 'target_papt.num_mappings')
```diff
  0xfffffff0270ce800: pacibsp
- 0xfffffff0270ce804: sub sp, sp, #0x90
- 0xfffffff0270ce808: stp x26, x25, [sp, #0x40]
- 0xfffffff0270ce80c: stp x24, x23, [sp, #0x50]
- 0xfffffff0270ce810: stp x22, x21, [sp, #0x60]
- 0xfffffff0270ce814: stp x20, x19, [sp, #0x70]
- 0xfffffff0270ce818: stp x29, x30, [sp, #0x80]
- 0xfffffff0270ce81c: add x29, sp, #0x80
- 0xfffffff0270ce820: adrp x8, 0xfffffff027126000
- 0xfffffff0270ce824: add x8, x8, #0x140
- 0xfffffff0270ce828: ldapr x9, [x8]
- 0xfffffff0270ce82c: tbnz w9, #0x11, 0xfffffff0270cea54
- 0xfffffff0270ce830: mov x20, x1
- 0xfffffff0270ce834: mov x19, x0
- 0xfffffff0270ce838: cbz w20, 0xfffffff0270cea78
- 0xfffffff0270ce83c: adrp x8, 0xfffffff0270ad000
- 0xfffffff0270ce840: ldr x10, [x8, #0x48]
+ 0xfffffff0270ce804: sub sp, sp, #0xa0
+ 0xfffffff0270ce808: stp x24, x23, [sp, #0x60]
+ 0xfffffff0270ce80c: stp x22, x21, [sp, #0x70]
+ 0xfffffff0270ce810: stp x20, x19, [sp, #0x80]
+ 0xfffffff0270ce814: stp x29, x30, [sp, #0x90]
+ 0xfffffff0270ce818: add x29, sp, #0x90
+ 0xfffffff0270ce81c: mov x2, x1
+ 0xfffffff0270ce820: mov x1, x0
+ 0xfffffff0270ce824: movi.2d v0, #0000000000000000
+ 0xfffffff0270ce828: stp q0, q0, [sp, #0x40]
+ 0xfffffff0270ce82c: add x0, sp, #0x40
+ 0xfffffff0270ce830: mov w3, #0x37
+ 0xfffffff0270ce834: bl 0xfffffff0270cea24
+ 0xfffffff0270ce838: ldp x20, x22, [sp, #0x40]
+ 0xfffffff0270ce83c: sub x8, x22, x20
+ 0xfffffff0270ce840: adrp x9, 0xfffffff0270ad000
+ 0xfffffff0270ce844: ldr x9, [x9, #0x530]
  0xfffffff0270ce844: adrp x21, 0xfffffff027121000
- 0xfffffff0270ce848: ldr x9, [x21, #0xfa0]
- 0xfffffff0270ce84c: mov w8, w20
- 0xfffffff0270ce850: cmp x19, x10
- 0xfffffff0270ce854: ccmp x19, x9, #0x2, hs
- 0xfffffff0270ce858: b.hs 0xfffffff0270cea98
- 0xfffffff0270ce85c: lsl x22, x8, #14
- 0xfffffff0270ce860: adds x23, x19, x22
- 0xfffffff0270ce864: b.hs 0xfffffff0270ceab8
- 0xfffffff0270ce868: sub x11, x23, #0x1
- 0xfffffff0270ce86c: cmp x11, x10
- 0xfffffff0270ce870: ccmp x11, x9, #0x2, hs
- 0xfffffff0270ce874: b.hs 0xfffffff0270cead8
- 0xfffffff0270ce878: sub w10, w20, #0x40, lsl #12
- 0xfffffff0270ce87c: cmn w10, #0x40, lsl #12
- 0xfffffff0270ce880: b.ls 0xfffffff0270ceb1c
- 0xfffffff0270ce884: tst x19, #0x3fff
- 0xfffffff0270ce888: b.ne 0xfffffff0270ceb64
- 0xfffffff0270ce88c: sub x10, x23, x19
- 0xfffffff0270ce890: adrp x11, 0xfffffff0270ad000
- 0xfffffff0270ce894: ldr x11, [x11, #0x520]
- 0xfffffff0270ce898: sub x9, x11, x9
- 0xfffffff0270ce89c: cmp x10, x9
- 0xfffffff0270ce8a0: b.hs 0xfffffff0270ceb84
- 0xfffffff0270ce8a4: adrp x24, 0xfffffff027121000
- 0xfffffff0270ce8a8: ldr w9, [x24, #0x308]
- 0xfffffff0270ce8ac: cbz w9, 0xfffffff0270cebe8
- 0xfffffff0270ce8b0: mov x10, #0x0
- 0xfffffff0270ce8b4: mov x26, #0x0
- 0xfffffff0270ce8b8: adrp x25, 0xfffffff027121000
- 0xfffffff0270ce8bc: add x25, x25, #0x310
- 0xfffffff0270ce8c0: b 0xfffffff0270ce8d0
- 0xfffffff0270ce8c4: add x10, x10, #0x1
- 0xfffffff0270ce8c8: subs x9, x9, #0x1
- 0xfffffff0270ce8cc: b.eq 0xfffffff0270ce8f8
- 0xfffffff0270ce8d0: add x11, x10, x10, lsl #2
- 0xfffffff0270ce8d4: addpt x11, x25, x11, lsl #3
- 0xfffffff0270ce8d8: ldr x12, [x11, #0x18]
- 0xfffffff0270ce8dc: cmp x19, x12
- 0xfffffff0270ce8e0: b.lo 0xfffffff0270ce8c4
- 0xfffffff0270ce8e4: ldr w13, [x11, #0x20]
- 0xfffffff0270ce8e8: add x12, x12, x13, lsl #14
- 0xfffffff0270ce8ec: cmp x23, x12
- 0xfffffff0270ce8f0: csel x26, x26, x11, hi
- 0xfffffff0270ce8f4: b 0xfffffff0270ce8c4
- 0xfffffff0270ce8f8: cbz x26, 0xfffffff0270cebe8
- 0xfffffff0270ce8fc: ldrb w9, [x26, #0x24]
- 0xfffffff0270ce900: tbz w9, #0x4, 0xfffffff0270ceba4
- 0xfffffff0270ce904: mov x0, x19
- 0xfffffff0270ce908: mov x1, x20
+ 0xfffffff0270ce84c: ldr x10, [x21, #0xf80]
+ 0xfffffff0270ce850: sub x9, x9, x10
+ 0xfffffff0270ce854: cmp x8, x9
+ 0xfffffff0270ce858: b.hs 0xfffffff0270ce9bc
+ 0xfffffff0270ce85c: ldr x23, [sp, #0x50]
+ 0xfffffff0270ce860: ldr w19, [sp, #0x58]
+ 0xfffffff0270ce864: ldrb w8, [x23, #0x24]
+ 0xfffffff0270ce868: tbz w8, #0x4, 0xfffffff0270ce9e0
+ 0xfffffff0270ce86c: mov x0, x20
+ 0xfffffff0270ce870: mov x1, x19
  ... (66 changed ops total, truncated)
```
##### `0xfffffff02710d9ec` → `0xfffffff0271099f0` (315 → 320 instrs — refs: 'supported_geometries[stage]', 'stage', 'attr_idx')
```diff
  0xfffffff02710da24: cmp w8, #0xf
- 0xfffffff02710da28: b.hs 0xfffffff02710dc08
+ 0xfffffff027109a2c: b.hs 0xfffffff027109c74
  0xfffffff02710da58: ldapr x9, [x9]
- 0xfffffff02710da5c: tbz w9, #0x8, 0xfffffff02710dc44
+ 0xfffffff027109a60: tbz w9, #0x8, 0xfffffff027109cb0
  0xfffffff02710dadc: cmp w9, #0x0
- 0xfffffff02710dae0: b.ne 0xfffffff02710dc5c
+ 0xfffffff027109ae4: b.ne 0xfffffff027109cc8
  0xfffffff02710dae4: ldrb w9, [x24, #0x10]
- 0xfffffff02710dae8: tbnz w9, #0x0, 0xfffffff02710dcb0
+ 0xfffffff027109aec: tbnz w9, #0x0, 0xfffffff027109d1c
  0xfffffff02710db14: cmp w9, #0x7
- 0xfffffff02710db18: b.ne 0xfffffff02710dcf4
+ 0xfffffff027109b1c: b.ne 0xfffffff027109d60
  0xfffffff02710db3c: and x8, x22, #0xff
- 0xfffffff02710db40: cmp w9, #0x2
- 0xfffffff02710db44: b.hs 0xfffffff02710dd2c
+ 0xfffffff027109b44: cmp w9, #0x1
+ 0xfffffff027109b48: b.hi 0xfffffff027109c20
+ 0xfffffff027109b4c: cmp w8, #0x1
+ 0xfffffff027109b50: b.ne 0xfffffff027109b60
+ 0xfffffff027109b54: adrp x9, 0xfffffff0270ae000
+ 0xfffffff027109b58: ldrb w9, [x9, #0x238]
+ 0xfffffff027109b5c: tbz w9, #0x0, 0xfffffff027109c20
  0xfffffff02710dc04: retab
+ 0xfffffff027109c20: mov w9, #0x3
+ 0xfffffff027109c24: str x9, [sp, #0x40]
+ 0xfffffff027109c28: adrp x9, 0xfffffff027019000
+ 0xfffffff027109c2c: add x9, x9, #0x1ea
+ 0xfffffff027109c30: adrp x10, 0xfffffff027019000
+ 0xfffffff027109c34: add x10, x10, #0x1e4
+ 0xfffffff027109c38: stp xzr, x9, [sp, #0x30]
+ 0xfffffff027109c3c: stp x8, x10, [sp, #0x20]
+ 0xfffffff027109c40: adrp x8, 0xfffffff027018000
+ 0xfffffff027109c44: add x8, x8, #0xee
+ 0xfffffff027109c48: mov w9, #0xc3
+ 0xfffffff027109c4c: adrp x10, 0xfffffff027018000
+ 0xfffffff027109c50: add x10, x10, #0xcdb
+ 0xfffffff027109c54: stp x9, x8, [sp, #0x10]
+ 0xfffffff027109c58: adrp x8, 0xfffffff027019000
+ 0xfffffff027109c5c: add x8, x8, #0x1cb
+ 0xfffffff027109c60: adrp x2, 0xfffffff027017000
+ 0xfffffff027109c64: add x2, x2, #0xa08
+ 0xfffffff027109c68: stp x8, x10, [sp]
+ 0xfffffff027109c6c: mov w0, #0x2
+ 0xfffffff027109c70: bl 0xfffffff0271115e4
  ... (33 changed ops total, truncated)
```
##### `0xfffffff0270f3ca4` → `0xfffffff0270efa1c` (75 → 231 instrs — refs: 'bootstrap_stage_enforce_before', '%s: Unexpected bootstrap stages reached. Expected: %p, Actua', 'bootstrap_register_papt_range')
```diff
  0xfffffff0270f3cbc: ldapr x9, [x8]
- 0xfffffff0270f3cc0: tbnz w9, #0x7, 0xfffffff0270f3d30
- 0xfffffff0270f3cc4: cbz x0, 0xfffffff0270f3da0
- 0xfffffff0270f3cc8: cbz w3, 0xfffffff0270f3d20
+ 0xfffffff0270efa38: tbnz w9, #0x7, 0xfffffff0270efce4
+ 0xfffffff0270efa3c: cbnz x0, 0xfffffff0270efa44
+ 0xfffffff0270efa40: tbz w4, #0xa, 0xfffffff0270efd54
+ 0xfffffff0270efa44: cbz w3, 0xfffffff0270efb10
  0xfffffff0270f3ccc: cmp w1, #0x44
- 0xfffffff0270f3cd0: b.hs 0xfffffff0270f3d54
+ 0xfffffff0270efa4c: b.hs 0xfffffff0270efd08
  0xfffffff0270f3cdc: cmp w8, #0x32
+ 0xfffffff0270efa5c: b.hs 0xfffffff0270efd24
+ 0xfffffff0270efa60: tbz w4, #0x7, 0xfffffff0270efa70
+ 0xfffffff0270efa64: mov w10, #0xf7f
+ 0xfffffff0270efa68: and w10, w4, w10
+ 0xfffffff0270efa6c: cbnz w10, 0xfffffff0270efd3c
+ 0xfffffff0270efa70: adrp x10, 0xfffffff02711d000
+ 0xfffffff0270efa74: add x10, x10, #0x2f0
+ 0xfffffff0270efa78: tbz w4, #0x9, 0xfffffff0270efaa4
+ 0xfffffff0270efa7c: cbz w8, 0xfffffff0270efd84
+ 0xfffffff0270efa80: mov w11, w3
+ 0xfffffff0270efa84: add x11, x2, x11, lsl #14
+ 0xfffffff0270efa88: and x12, x8, #0x7
+ 0xfffffff0270efa8c: cmp w8, #0x8
  0xfffffff0270f3ce0: b.hs 0xfffffff0270f3d70
- 0xfffffff0270f3ce4: tbz w4, #0x7, 0xfffffff0270f3cf4
- 0xfffffff0270f3ce8: mov w10, #0x17f
- 0xfffffff0270f3cec: and w10, w4, w10
- 0xfffffff0270f3cf0: cbnz w10, 0xfffffff0270f3d88
- 0xfffffff0270f3cf4: add w10, w8, #0x1
- 0xfffffff0270f3cf8: str w10, [x9, #0x308]
+ 0xfffffff0270efa94: mov w13, #0x0
+ 0xfffffff0270efa98: mov x14, #0x0
+ 0xfffffff0270efa9c: cbnz x12, 0xfffffff0270efadc
+ 0xfffffff0270efaa0: tbz w13, #0x0, 0xfffffff0270efd84
+ 0xfffffff0270efaa4: cbz x2, 0xfffffff0270efaac
+ 0xfffffff0270efaa8: tbnz w4, #0xa, 0xfffffff0270efda0
+ 0xfffffff0270efaac: add w11, w8, #0x1
+ 0xfffffff0270efab0: str w11, [x9, #0x2e8]
  ... (26 changed ops total, truncated)
```
##### `0xfffffff0270d0a80` → `0xfffffff0270d0bc0` (708 → 715 instrs — refs: '/cpus', 'die-id', 'CTRR-C')
```diff
  0xfffffff0270d0ac4: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270d0ac8: cbz x8, 0xfffffff0270d14c8
+ 0xfffffff0270d0c08: cbz x8, 0xfffffff0270d161c
  0xfffffff0270d0b98: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270d0b9c: cbz x8, 0xfffffff0270d10d8
+ 0xfffffff0270d0cdc: cbz x8, 0xfffffff0270d122c
  0xfffffff0270d0ba8: mrs x9, S3_6_C15_C8_0
- 0xfffffff0270d0bac: cbz x9, 0xfffffff0270d10e0
+ 0xfffffff0270d0cec: cbz x9, 0xfffffff0270d1234
  0xfffffff0270d0be8: cmp w0, #0x1
- 0xfffffff0270d0bec: b.ne 0xfffffff0270d1560
+ 0xfffffff0270d0d2c: b.ne 0xfffffff0270d16bc
  0xfffffff0270d0bf0: ldr x0, [x21, #0x658]
- 0xfffffff0270d0bf4: cbz x0, 0xfffffff0270d1578
+ 0xfffffff0270d0d34: cbz x0, 0xfffffff0270d16d4
  0xfffffff0270d0c88: msr ACTLR_EL1, x8
- 0xfffffff0270d0c8c: ldrb w8, [x0, #0x1]
- 0xfffffff0270d0c90: tbnz w8, #0x0, 0xfffffff0270d0cc0
  0xfffffff0270d0ccc: cmn x10, #0x2
- 0xfffffff0270d0cd0: b.hs 0xfffffff0270d10f0
+ 0xfffffff0270d0e08: b.hs 0xfffffff0270d1244
  0xfffffff0270d0ce0: cmn x12, #0x2
- 0xfffffff0270d0ce4: b.hs 0xfffffff0270d110c
+ 0xfffffff0270d0e1c: b.hs 0xfffffff0270d1260
  0xfffffff0270d0ce8: cmp x9, x10
- 0xfffffff0270d0cec: b.hi 0xfffffff0270d1124
+ 0xfffffff0270d0e24: b.hi 0xfffffff0270d1278
  0xfffffff0270d0cfc: cmn x12, #0x2
- 0xfffffff0270d0d00: b.hs 0xfffffff0270d1140
+ 0xfffffff0270d0e38: b.hs 0xfffffff0270d1294
  0xfffffff0270d0d10: cmn x14, #0x2
- 0xfffffff0270d0d14: b.hs 0xfffffff0270d1158
+ 0xfffffff0270d0e4c: b.hs 0xfffffff0270d12ac
  0xfffffff0270d0d18: cmp x10, x13
- 0xfffffff0270d0d1c: b.hi 0xfffffff0270d1170
+ 0xfffffff0270d0e54: b.hi 0xfffffff0270d12c4
  0xfffffff0270d0d2c: cmn x14, #0x2
- 0xfffffff0270d0d30: b.hs 0xfffffff0270d1188
+ 0xfffffff0270d0e68: b.hs 0xfffffff0270d12dc
  0xfffffff0270d0d40: cmn x16, #0x2
- 0xfffffff0270d0d44: b.hs 0xfffffff0270d11a0
+ 0xfffffff0270d0e7c: b.hs 0xfffffff0270d12f4
  ... (15 changed ops total, truncated)
```
##### `0xfffffff0270f7b84` → `0xfffffff0270f3b6c` (3402 → 3402 instrs — refs: '/', '/defaults', 'pmap-io-ranges')
```diff
  0xfffffff0270f7d64: adrp x0, 0xfffffff0270ad000
- 0xfffffff0270f7d68: str wzr, [x0]
+ 0xfffffff0270f3d50: str wzr, [x0, #0x10]
  0xfffffff0270f8430: tbnz w8, #0x15, 0xfffffff0270fa87c
- 0xfffffff0270f8434: ldr x22, [x20, #0x658]
+ 0xfffffff0270f441c: ldr x22, [x20, #0x660]
  0xfffffff0270f8490: adrp x19, 0xfffffff0270ac000
- 0xfffffff0270f8494: str wzr, [x19, #0xff0]
+ 0xfffffff0270f447c: str wzr, [x19]
  0xfffffff0270f84f4: tbz w8, #0x8, 0xfffffff0270faec0
- 0xfffffff0270f84f8: ldr w8, [x25, #0xae0]
+ 0xfffffff0270f44e0: ldr w8, [x25, #0xac0]
  0xfffffff0270f92e8: adrp x0, 0xfffffff027007000
- 0xfffffff0270f92ec: add x0, x0, #0xd48
+ 0xfffffff0270f52d4: add x0, x0, #0xde8
  0xfffffff0270f9798: adrp x0, 0xfffffff027007000
- 0xfffffff0270f979c: add x0, x0, #0xd48
+ 0xfffffff0270f5784: add x0, x0, #0xde8
  0xfffffff0270f9c44: bl 0xfffffff0271018cc
- 0xfffffff0270f9c48: mov w0, #0x5
+ 0xfffffff0270f5c30: mov w0, #0x8
  0xfffffff0270f9c60: tbnz w8, #0x7, 0xfffffff0270fa8e0
- 0xfffffff0270f9c64: ldr w1, [x28, #0x508]
+ 0xfffffff0270f5c4c: ldr w1, [x28, #0x518]
  0xfffffff0270f9cb4: b.ne 0xfffffff0270faaa0
- 0xfffffff0270f9cb8: ldr w10, [x28, #0x508]
+ 0xfffffff0270f5ca0: ldr w10, [x28, #0x518]
  0xfffffff0270fa4a8: add x23, x23, #0x1
- 0xfffffff0270fa4ac: ldr w8, [x19, #0x50c]
+ 0xfffffff0270f6494: ldr w8, [x19, #0x51c]
  0xfffffff0270fa4b4: b.hs 0xfffffff0270f9e24
- 0xfffffff0270fa4b8: ldr x8, [x20, #0x518]
+ 0xfffffff0270f64a0: ldr x8, [x20, #0x528]
  0xfffffff0270fa4c0: ldr x1, [x24, #0x510]
- 0xfffffff0270fa4c4: ldr w2, [x28, #0x508]
+ 0xfffffff0270f64ac: ldr w2, [x28, #0x518]
  0xfffffff0270fb004: adrp x0, 0xfffffff027007000
- 0xfffffff0270fb008: add x0, x0, #0xd48
+ 0xfffffff0270f6ff0: add x0, x0, #0xde8
  0xfffffff0270fb020: adrp x0, 0xfffffff027007000
- 0xfffffff0270fb024: add x0, x0, #0xd48
+ 0xfffffff0270f700c: add x0, x0, #0xde8
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270fd200` → `0xfffffff0270f91e8` (255 → 261 instrs — refs: 'sptm_types.c', 'shared_region_alloc', '%s(%s:%d)')
```diff
  0xfffffff0270fd234: cmp w11, #0x5
- 0xfffffff0270fd238: b.hi 0xfffffff0270fd3ec
+ 0xfffffff0270f9220: b.hi 0xfffffff0270f93ec
  0xfffffff0270fd23c: lsr x11, x10, x9
- 0xfffffff0270fd240: tbz w11, #0x0, 0xfffffff0270fd3ec
+ 0xfffffff0270f9228: tbz w11, #0x0, 0xfffffff0270f93ec
  0xfffffff0270fd244: mov x19, x0
+ 0xfffffff0270f9230: and w11, w20, #0xff
+ 0xfffffff0270f9234: cmp w11, #0x1
+ 0xfffffff0270f9238: b.ne 0xfffffff0270f9248
+ 0xfffffff0270f923c: adrp x11, 0xfffffff0270ae000
+ 0xfffffff0270f9240: ldrb w11, [x11, #0x238]
+ 0xfffffff0270f9244: tbz w11, #0x0, 0xfffffff0270f93ec
  0xfffffff0270fd40c: add x8, x8, #0x215
- 0xfffffff0270fd410: mov w9, #0xc2
+ 0xfffffff0270f9410: mov w9, #0xc3
  0xfffffff0270fd444: add x9, x9, #0xb99
- 0xfffffff0270fd448: mov w10, #0x12f
+ 0xfffffff0270f9448: mov w10, #0x130
  0xfffffff0270fd48c: add x10, x10, #0x35a
- 0xfffffff0270fd490: mov w11, #0xdb
+ 0xfffffff0270f9490: mov w11, #0xdc
  0xfffffff0270fd4c8: add x9, x9, #0x341
- 0xfffffff0270fd4cc: mov w10, #0x4b7
+ 0xfffffff0270f94cc: mov w10, #0x4b8
  0xfffffff0270fd518: add x9, x9, #0x341
- 0xfffffff0270fd51c: mov w10, #0x4bd
+ 0xfffffff0270f951c: mov w10, #0x4be
  0xfffffff0270fd52c: add x9, x9, #0x341
- 0xfffffff0270fd530: mov w10, #0x4c2
+ 0xfffffff0270f9530: mov w10, #0x4c3
```
##### `0xfffffff027103ffc` → `0xfffffff027100000` (1747 → 1747 instrs — refs: '/Library/Caches/com.apple.xbs/0BB8184F-FCFF-4AB5-BDF3-6B30F4', 'Could not find device tree in handoff region', '!(io_range->flags & HIB_PHYS_RANGE_FLAG_PROHIBITED)')
```diff
  0xfffffff0271041d4: adrp x0, 0xfffffff027017000
- 0xfffffff0271041d8: add x0, x0, #0xfe
+ 0xfffffff0271001dc: add x0, x0, #0xfd7
  0xfffffff027105890: adrp x0, 0xfffffff027017000
- 0xfffffff027105894: add x0, x0, #0xfe
+ 0xfffffff027101898: add x0, x0, #0xfd7
  0xfffffff0271059b0: adrp x0, 0xfffffff027017000
- 0xfffffff0271059b4: add x0, x0, #0xfe
+ 0xfffffff0271019b8: add x0, x0, #0xfd7
  0xfffffff0271059d0: adrp x0, 0xfffffff027017000
- 0xfffffff0271059d4: add x0, x0, #0xfe
+ 0xfffffff0271019d8: add x0, x0, #0xfd7
  0xfffffff0271059e8: adrp x0, 0xfffffff027017000
- 0xfffffff0271059ec: add x0, x0, #0xfe
+ 0xfffffff0271019f0: add x0, x0, #0xfd7
  0xfffffff027105a04: adrp x0, 0xfffffff027017000
- 0xfffffff027105a08: add x0, x0, #0xfe
+ 0xfffffff027101a0c: add x0, x0, #0xfd7
  0xfffffff027105a24: adrp x0, 0xfffffff027017000
- 0xfffffff027105a28: add x0, x0, #0xfe
+ 0xfffffff027101a2c: add x0, x0, #0xfd7
  0xfffffff027105a3c: adrp x0, 0xfffffff027017000
- 0xfffffff027105a40: add x0, x0, #0xfe
+ 0xfffffff027101a44: add x0, x0, #0xfd7
  0xfffffff027105a58: adrp x0, 0xfffffff027017000
- 0xfffffff027105a5c: add x0, x0, #0xfe
+ 0xfffffff027101a60: add x0, x0, #0xfd7
  0xfffffff027105a70: adrp x0, 0xfffffff027017000
- 0xfffffff027105a74: add x0, x0, #0xfe
+ 0xfffffff027101a78: add x0, x0, #0xfd7
  0xfffffff027105a8c: adrp x0, 0xfffffff027017000
- 0xfffffff027105a90: add x0, x0, #0xfe
+ 0xfffffff027101a94: add x0, x0, #0xfd7
  0xfffffff027105aa4: adrp x0, 0xfffffff027017000
- 0xfffffff027105aa8: add x0, x0, #0xfe
+ 0xfffffff027101aac: add x0, x0, #0xfd7
  0xfffffff027105abc: adrp x0, 0xfffffff027017000
- 0xfffffff027105ac0: add x0, x0, #0xfe
+ 0xfffffff027101ac4: add x0, x0, #0xfd7
  0xfffffff027105ad8: adrp x0, 0xfffffff027017000
- 0xfffffff027105adc: add x0, x0, #0xfe
+ 0xfffffff027101ae0: add x0, x0, #0xfd7
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270d62b8` → `0xfffffff0270d6414` (681 → 681 instrs — refs: 'frame_release', '%s: rw_guard_release_shared: %p', 'sptm_hibentry.c')
```diff
  0xfffffff0270d6518: ldclrb w14, w11, [x11]
- 0xfffffff0270d651c: ldr x11, [x8, #0x538]
+ 0xfffffff0270d6678: ldr x11, [x8, #0x548]
  0xfffffff0270d6538: ldclrb w14, w11, [x11]
- 0xfffffff0270d653c: ldr x11, [x8, #0x538]
+ 0xfffffff0270d6698: ldr x11, [x8, #0x548]
  0xfffffff0270d6554: ldclrb w14, w11, [x11]
- 0xfffffff0270d6558: ldr x11, [x8, #0x538]
+ 0xfffffff0270d66b4: ldr x11, [x8, #0x548]
  0xfffffff0270d6570: ldclrb w14, w11, [x11]
- 0xfffffff0270d6574: ldr x11, [x8, #0x538]
+ 0xfffffff0270d66d0: ldr x11, [x8, #0x548]
  0xfffffff0270d658c: ldclrb w14, w11, [x11]
- 0xfffffff0270d6590: ldr x11, [x8, #0x538]
+ 0xfffffff0270d66ec: ldr x11, [x8, #0x548]
  0xfffffff0270d65a8: ldclrb w14, w11, [x11]
- 0xfffffff0270d65ac: ldr x11, [x8, #0x538]
+ 0xfffffff0270d6708: ldr x11, [x8, #0x548]
  0xfffffff0270d65c4: ldclrb w14, w11, [x11]
- 0xfffffff0270d65c8: ldr x11, [x8, #0x538]
+ 0xfffffff0270d6724: ldr x11, [x8, #0x548]
  0xfffffff0270d65e0: ldclrb w14, w11, [x11]
- 0xfffffff0270d65e4: ldr x11, [x8, #0x538]
+ 0xfffffff0270d6740: ldr x11, [x8, #0x548]
  0xfffffff0270d6b80: bl 0xfffffff0271154bc
- 0xfffffff0270d6b84: ldrb w9, [x8, #0xe20]
+ 0xfffffff0270d6ce0: ldrb w9, [x8, #0xe18]
  0xfffffff0270d6c44: add x8, x8, #0x3c9
- 0xfffffff0270d6c48: mov w9, #0x3aa
+ 0xfffffff0270d6da4: mov w9, #0x3ab
```
##### `0xfffffff0270f4320` → `0xfffffff0270f0308` (3511 → 3511 instrs — refs: '/chosen', 'dram-base', 'dram-size')
```diff
  0xfffffff0270f4704: adrp x8, 0xfffffff0270ad000
- 0xfffffff0270f4708: str wzr, [x8, #0x50c]
+ 0xfffffff0270f06f0: str wzr, [x8, #0x51c]
  0xfffffff0270f470c: adrp x8, 0xfffffff0270ad000
- 0xfffffff0270f4710: str wzr, [x8, #0x508]
+ 0xfffffff0270f06f8: str wzr, [x8, #0x518]
  0xfffffff0270f4714: adrp x8, 0xfffffff0270ad000
- 0xfffffff0270f4718: str wzr, [x8, #0x1c]
+ 0xfffffff0270f0700: str wzr, [x8, #0x2c]
  0xfffffff0270f4734: adrp x8, 0xfffffff0270ad000
- 0xfffffff0270f4738: strb wzr, [x8, #0x530]
+ 0xfffffff0270f0720: strb wzr, [x8, #0x540]
  0xfffffff0270f473c: adrp x8, 0xfffffff0270ad000
- 0xfffffff0270f4740: str wzr, [x8, #0x24]
+ 0xfffffff0270f0728: str wzr, [x8, #0x34]
  0xfffffff0270f4764: adrp x8, 0xfffffff0270ad000
- 0xfffffff0270f4768: str wzr, [x8, #0x2c]
+ 0xfffffff0270f0750: str wzr, [x8, #0x3c]
  0xfffffff0270f5560: tbz w8, #0x8, 0xfffffff0270f55f4
- 0xfffffff0270f5564: ldr w8, [x9, #0xae0]
+ 0xfffffff0270f154c: ldr w8, [x9, #0xac0]
  0xfffffff0270f5620: tbz w8, #0x8, 0xfffffff0270f75d8
- 0xfffffff0270f5624: ldr w8, [x10, #0xae0]
+ 0xfffffff0270f160c: ldr w8, [x10, #0xac0]
  0xfffffff0270f56f4: isb
- 0xfffffff0270f56f8: str wzr, [x20, #0x14]
+ 0xfffffff0270f16e0: str wzr, [x20, #0x24]
  0xfffffff0270f70f0: adrp x20, 0xfffffff027120000
- 0xfffffff0270f70f4: strb wzr, [x20, #0xe20]
+ 0xfffffff0270f30dc: strb wzr, [x20, #0xe18]
```
##### `0xfffffff027106cd0` → `0xfffffff027102cd4` (2240 → 2240 instrs — refs: 'key-sptm-ctrr', 'key-xnu-ctrr', 'key-exclave-original')
```diff
  0xfffffff027108358: adrp x0, 0xfffffff027017000
- 0xfffffff02710835c: add x0, x0, #0xfe
+ 0xfffffff027104360: add x0, x0, #0xfd7
  0xfffffff027108390: adrp x0, 0xfffffff027017000
- 0xfffffff027108394: add x0, x0, #0xfe
+ 0xfffffff027104398: add x0, x0, #0xfd7
  0xfffffff0271083d8: adrp x0, 0xfffffff027017000
- 0xfffffff0271083dc: add x0, x0, #0xfe
+ 0xfffffff0271043e0: add x0, x0, #0xfd7
  0xfffffff027108d4c: adrp x0, 0xfffffff027017000
- 0xfffffff027108d50: add x0, x0, #0xfe
+ 0xfffffff027104d54: add x0, x0, #0xfd7
  0xfffffff027108d84: adrp x0, 0xfffffff027017000
- 0xfffffff027108d88: add x0, x0, #0xfe
+ 0xfffffff027104d8c: add x0, x0, #0xfd7
  0xfffffff027108dbc: adrp x0, 0xfffffff027017000
- 0xfffffff027108dc0: add x0, x0, #0xfe
+ 0xfffffff027104dc4: add x0, x0, #0xfd7
  0xfffffff027108df4: adrp x0, 0xfffffff027017000
- 0xfffffff027108df8: add x0, x0, #0xfe
+ 0xfffffff027104dfc: add x0, x0, #0xfd7
  0xfffffff027108e40: adrp x0, 0xfffffff027017000
- 0xfffffff027108e44: add x0, x0, #0xfe
+ 0xfffffff027104e48: add x0, x0, #0xfd7
  0xfffffff027108eec: adrp x0, 0xfffffff027017000
- 0xfffffff027108ef0: add x0, x0, #0xfe
+ 0xfffffff027104ef4: add x0, x0, #0xfd7
```
##### `0xfffffff02710bb60` → `0xfffffff027107b64` (284 → 284 instrs — refs: 'sptm_last_phys', 'sptm_first_phys', 'user_root_pt')
```diff
  0xfffffff02710bd44: add x8, x8, #0x630
- 0xfffffff02710bd48: mov w9, #0x2e3
+ 0xfffffff027107d4c: mov w9, #0x2e4
  0xfffffff02710bd8c: stp x8, x9, [sp, #0x20]
- 0xfffffff02710bd90: mov w8, #0x2ea
+ 0xfffffff027107d94: mov w8, #0x2eb
  0xfffffff02710bdc4: add x8, x8, #0x630
- 0xfffffff02710bdc8: mov w9, #0x2fa
+ 0xfffffff027107dcc: mov w9, #0x2fb
  0xfffffff02710bdd8: add x8, x8, #0x630
- 0xfffffff02710bddc: mov w9, #0x2f2
+ 0xfffffff027107de0: mov w9, #0x2f3
  0xfffffff02710bdec: add x8, x8, #0x630
- 0xfffffff02710bdf0: mov w9, #0x301
+ 0xfffffff027107df4: mov w9, #0x302
  0xfffffff02710be50: stp x8, x9, [sp, #0x20]
- 0xfffffff02710be54: mov w8, #0x310
+ 0xfffffff027107e58: mov w8, #0x311
  0xfffffff02710be90: add x8, x8, #0x630
- 0xfffffff02710be94: mov w9, #0x315
+ 0xfffffff027107e98: mov w9, #0x316
  0xfffffff02710bf28: add x8, x8, #0x6fb
- 0xfffffff02710bf2c: mov w9, #0x325
+ 0xfffffff027107f30: mov w9, #0x326
  0xfffffff02710bf70: stp x0, x8, [sp, #0x18]
- 0xfffffff02710bf74: mov w8, #0x31e
+ 0xfffffff027107f78: mov w8, #0x31f
```
##### `0xfffffff0270bf934` → `0xfffffff0270bf934` (31 → 35 instrs)
```diff
  0xfffffff0270bf984: ldrb w1, [x1]
- 0xfffffff0270bf988: cbnz w1, 0xfffffff0270bf99c
+ 0xfffffff0270bf988: cbnz w1, 0xfffffff0270bf9ac
+ 0xfffffff0270bf98c: movk x2, #0x8000, lsl #48
+ 0xfffffff0270bf990: movk x2, #0x0, lsl #32
+ 0xfffffff0270bf994: movk x2, #0x0, lsl #16
+ 0xfffffff0270bf998: movk x2, #0x0
  0xfffffff0270bf98c: msr S3_6_C15_C15_1, xzr
- 0xfffffff0270bf990: msr S3_6_C15_C15_2, xzr
+ 0xfffffff0270bf9a0: msr S3_6_C15_C15_2, x2
```
##### `0xfffffff0270daa58` → `0xfffffff0270dabb4` (472 → 472 instrs — refs: 'addr', 'nvme_validation.h', 'validate_nvme_page')
```diff
  0xfffffff0270dac7c: ldr x27, [x26, #0x8]
- 0xfffffff0270dac80: ldr x8, [x24, #0x650]
+ 0xfffffff0270daddc: ldr x8, [x24, #0x658]
  0xfffffff0270dad10: ldr x27, [x26, x21, lsl #3]
- 0xfffffff0270dad14: ldr x8, [x24, #0x650]
+ 0xfffffff0270dae70: ldr x8, [x24, #0x658]
  0xfffffff0270dad88: mov x21, x24
- 0xfffffff0270dad8c: ldr x8, [x24, #0x650]
+ 0xfffffff0270daee8: ldr x8, [x24, #0x658]
  0xfffffff0270dadb0: strh w8, [x24, #0x2]
- 0xfffffff0270dadb4: ldr x8, [x21, #0x650]
+ 0xfffffff0270daf10: ldr x8, [x21, #0x658]
  0xfffffff0270dadc8: dmb st
- 0xfffffff0270dadcc: ldr x8, [x21, #0x650]
+ 0xfffffff0270daf28: ldr x8, [x21, #0x658]
  0xfffffff0270dae14: bl 0xfffffff0270bfa38
- 0xfffffff0270dae18: ldr x8, [x21, #0x650]
+ 0xfffffff0270daf74: ldr x8, [x21, #0x658]
```
##### `0xfffffff02710ead0` → `0xfffffff02710aae8` (178 → 178 instrs — refs: 'SPTM_KERNEL_ROOT_TABLE', 'max_page_count', 'page_count')
```diff
  0xfffffff02710eb90: stp x22, x8, [sp, #0x18]
- 0xfffffff02710eb94: mov w8, #0x406
+ 0xfffffff02710abac: mov w8, #0x407
  0xfffffff02710ebd8: add x8, x8, #0x3c9
- 0xfffffff02710ebdc: mov w9, #0x3aa
+ 0xfffffff02710abf4: mov w9, #0x3ab
  0xfffffff02710ec50: add x8, x8, #0x283
- 0xfffffff02710ec54: mov w9, #0x3e7
+ 0xfffffff02710ac6c: mov w9, #0x3e8
  0xfffffff02710eca4: add x8, x8, #0x283
- 0xfffffff02710eca8: mov w9, #0x3ee
+ 0xfffffff02710acc0: mov w9, #0x3ef
  0xfffffff02710ecf8: add x8, x8, #0x283
- 0xfffffff02710ecfc: mov w9, #0x3f5
+ 0xfffffff02710ad14: mov w9, #0x3f6
  0xfffffff02710ed50: stp x23, x21, [sp, #0x18]
- 0xfffffff02710ed54: mov w8, #0x40e
+ 0xfffffff02710ad6c: mov w8, #0x40f
```
##### `0xfffffff027113cb0` → `0xfffffff02710fcc8` (487 → 487 instrs — refs: 'sptm_tag_op', '%s: SPTM_UPDATE_DEFER_TLBI passed for untag operation?!', 'sptm_last_phys')
```diff
  0xfffffff0271140d0: add x8, x8, #0xb9e
- 0xfffffff0271140d4: mov w9, #0x1328
+ 0xfffffff0271100ec: mov w9, #0x132f
  0xfffffff027114114: add x8, x8, #0xb9e
- 0xfffffff027114118: mov w9, #0x132c
+ 0xfffffff027110130: mov w9, #0x1333
  0xfffffff0271141ac: add x8, x8, #0xb9e
- 0xfffffff0271141b0: mov w9, #0x1336
+ 0xfffffff0271101c8: mov w9, #0x133d
  0xfffffff027114264: add x8, x8, #0xb9e
- 0xfffffff027114268: mov w9, #0x1340
+ 0xfffffff027110280: mov w9, #0x1347
  0xfffffff0271142a8: add x8, x8, #0xb9e
- 0xfffffff0271142ac: mov w9, #0x133c
+ 0xfffffff0271102c4: mov w9, #0x1343
  0xfffffff0271143d4: add x8, x8, #0x3c9
- 0xfffffff0271143d8: mov w9, #0x3aa
+ 0xfffffff0271103f0: mov w9, #0x3ab
```
##### `0xfffffff027102d70` → `0xfffffff0270fed70` (185 → 185 instrs — refs: 'dispatch.c', 'sptm_dispatch', '%s(%s:%d) - caller_domain(%s), domain(%s), table(%s), endpoi')
```diff
  0xfffffff027102e64: stp x21, x22, [sp, #0x18]
- 0xfffffff027102e68: mov w8, #0x6d8
+ 0xfffffff0270fee68: mov w8, #0x6d9
  0xfffffff027102ec0: add x8, x8, #0x103
- 0xfffffff027102ec4: mov w9, #0x115
+ 0xfffffff0270feec4: mov w9, #0x116
  0xfffffff027102f50: stp x21, x23, [sp, #0x18]
- 0xfffffff027102f54: mov w8, #0x709
+ 0xfffffff0270fef54: mov w8, #0x70a
  0xfffffff027102fec: stp x22, x23, [sp, #0x18]
- 0xfffffff027102ff0: mov w8, #0x6f4
+ 0xfffffff0270feff0: mov w8, #0x6f5
```
##### `0xfffffff02710b638` → `0xfffffff02710763c` (136 → 136 instrs — refs: 'sptm_last_phys', 'sptm_first_phys', 'root_pt')
```diff
  0xfffffff02710b734: add x8, x8, #0xea4
- 0xfffffff02710b738: mov w9, #0x358
+ 0xfffffff02710773c: mov w9, #0x359
  0xfffffff02710b77c: stp x8, x9, [sp, #0x20]
- 0xfffffff02710b780: mov w8, #0x361
+ 0xfffffff027107784: mov w8, #0x362
  0xfffffff02710b7c8: add x8, x8, #0xea4
- 0xfffffff02710b7cc: mov w9, #0x371
+ 0xfffffff0271077d0: mov w9, #0x372
  0xfffffff02710b810: stp x19, x8, [sp, #0x18]
- 0xfffffff02710b814: mov w8, #0x378
+ 0xfffffff027107818: mov w8, #0x379
```
##### `0xfffffff02710b858` → `0xfffffff02710785c` (157 → 157 instrs — refs: 'SPTM_KERNEL_ROOT_TABLE', 'sptm_validation.h', 'validate_aligned_vaddr')
```diff
  0xfffffff02710b930: stp x8, x20, [sp, #0x20]
- 0xfffffff02710b934: mov w8, #0x201
+ 0xfffffff027107938: mov w8, #0x202
  0xfffffff02710b9e0: add x10, x10, #0xe02
- 0xfffffff02710b9e4: mov w11, #0x1e1
+ 0xfffffff0271079e8: mov w11, #0x1e2
  0xfffffff02710ba2c: add x8, x8, #0xba2
- 0xfffffff02710ba30: mov w9, #0x1ef
+ 0xfffffff027107a34: mov w9, #0x1f0
  0xfffffff02710ba80: stp x21, x20, [sp, #0x20]
- 0xfffffff02710ba84: mov w8, #0x209
+ 0xfffffff027107a88: mov w8, #0x20a
```
##### `0xfffffff02710bfd0` → `0xfffffff027107fd4` (105 → 105 instrs — refs: 'shared_root_pt', 'sptm_validation.h', 'acquire_shared_root_pt')
```diff
  0xfffffff02710c04c: add x8, x8, #0x53d
- 0xfffffff02710c050: mov w9, #0x2a1
+ 0xfffffff027108054: mov w9, #0x2a2
  0xfffffff02710c0a0: add x8, x8, #0x53d
- 0xfffffff02710c0a4: mov w9, #0x2a7
+ 0xfffffff0271080a8: mov w9, #0x2a8
  0xfffffff02710c0e8: stp x8, x9, [sp, #0x20]
- 0xfffffff02710c0ec: mov w8, #0x2b0
+ 0xfffffff0271080f0: mov w8, #0x2b1
  0xfffffff02710c12c: stp x0, x8, [sp, #0x18]
- 0xfffffff02710c130: mov w8, #0x2b6
+ 0xfffffff027108134: mov w8, #0x2b7
```
##### `0xfffffff02710c174` → `0xfffffff027108178` (734 → 734 instrs — refs: 'crt_mapcnt_inc', 'release_shared_root_pt', 'release_root_pt')
```diff
  0xfffffff02710c644: str x9, [sp, #0x30]
- 0xfffffff02710c648: mov w9, #0x199
+ 0xfffffff02710864c: mov w9, #0x19a
  0xfffffff02710c690: add x8, x8, #0xba2
- 0xfffffff02710c694: mov w9, #0x24d
+ 0xfffffff027108698: mov w9, #0x24e
  0xfffffff02710c740: add x8, x8, #0xba2
- 0xfffffff02710c744: mov w9, #0x25c
+ 0xfffffff027108748: mov w9, #0x25d
  0xfffffff02710c760: add x8, x8, #0xba2
- 0xfffffff02710c764: mov w9, #0x261
+ 0xfffffff027108768: mov w9, #0x262
```
##### `0xfffffff02710ded8` → `0xfffffff027109ef0` (106 → 106 instrs — refs: 'surt_frame', 'sptm_validation.h', 'acquire_surt_frame')
```diff
  0xfffffff02710df58: add x8, x8, #0x230
- 0xfffffff02710df5c: mov w9, #0x62a
+ 0xfffffff027109f74: mov w9, #0x62b
  0xfffffff02710dfac: add x8, x8, #0x230
- 0xfffffff02710dfb0: mov w9, #0x630
+ 0xfffffff027109fc8: mov w9, #0x631
  0xfffffff02710dff4: stp x9, x10, [sp, #0x20]
- 0xfffffff02710dff8: mov w9, #0x639
+ 0xfffffff02710a010: mov w9, #0x63a
  0xfffffff02710e038: stp x0, x8, [sp, #0x18]
- 0xfffffff02710e03c: mov w8, #0x63f
+ 0xfffffff02710a054: mov w8, #0x640
```
##### `0xfffffff027112c38` → `0xfffffff02710ec50` (105 → 105 instrs — refs: 'stage2_root_pt', 'sptm_validation.h', 'acquire_stage2_root_pt')
```diff
  0xfffffff027112cb4: add x8, x8, #0x800
- 0xfffffff027112cb8: mov w9, #0x275
+ 0xfffffff02710ecd0: mov w9, #0x276
  0xfffffff027112d08: add x8, x8, #0x800
- 0xfffffff027112d0c: mov w9, #0x27b
+ 0xfffffff02710ed24: mov w9, #0x27c
  0xfffffff027112d50: stp x8, x9, [sp, #0x20]
- 0xfffffff027112d54: mov w8, #0x284
+ 0xfffffff02710ed6c: mov w8, #0x285
  0xfffffff027112d94: stp x0, x8, [sp, #0x18]
- 0xfffffff027112d98: mov w8, #0x28a
+ 0xfffffff02710edb0: mov w8, #0x28b
```
##### `0xfffffff0270d45e0` → `0xfffffff0270d473c` (67 → 67 instrs — refs: 'chosen/hibernation', '/Library/Caches/com.apple.xbs/0BB8184F-FCFF-4AB5-BDF3-6B30F4', 'chosen/hibernation node not found in DT for key')
```diff
  0xfffffff0270d4628: adrp x0, 0xfffffff027007000
- 0xfffffff0270d462c: add x0, x0, #0xd48
+ 0xfffffff0270d4788: add x0, x0, #0xde8
  0xfffffff0270d4688: adrp x0, 0xfffffff027007000
- 0xfffffff0270d468c: add x0, x0, #0xd48
+ 0xfffffff0270d47e8: add x0, x0, #0xde8
  0xfffffff0270d46b0: adrp x0, 0xfffffff027007000
- 0xfffffff0270d46b4: add x0, x0, #0xd48
+ 0xfffffff0270d4810: add x0, x0, #0xde8
```
##### `0xfffffff0270fb0ac` → `0xfffffff0270f7094` (325 → 325 instrs — refs: 'AVAILABLE', 'sapt_paddr_to_pai', '%s: Address 0x%llx not within DRAM')
```diff
  0xfffffff0270fb3cc: add x25, x25, #0x1
- 0xfffffff0270fb3d0: ldr w8, [x24, #0x1c8]
+ 0xfffffff0270f73b8: ldr w8, [x24, #0x1d8]
  0xfffffff0270fb41c: and x9, x9, #0x6
- 0xfffffff0270fb420: ldr x10, [x22, #0x198]
+ 0xfffffff0270f7408: ldr x10, [x22, #0x1a8]
  0xfffffff0270fb44c: orr w13, w13, w12
- 0xfffffff0270fb450: ldr x14, [x22, #0x198]
+ 0xfffffff0270f7438: ldr x14, [x22, #0x1a8]
```
##### `0xfffffff0271020f0` → `0xfffffff0270fe0f0` (191 → 191 instrs — refs: 'table_id', 'sptm_validation.h', 'validate_sptm_dispatch_table_id')
```diff
  0xfffffff02710224c: add x9, x9, #0x10d
- 0xfffffff027102250: mov w10, #0x541
+ 0xfffffff0270fe250: mov w10, #0x542
  0xfffffff02710235c: add x8, x8, #0xf5
- 0xfffffff027102360: mov w9, #0x573
+ 0xfffffff0270fe360: mov w9, #0x574
  0xfffffff0271023a0: add x8, x8, #0xf5
- 0xfffffff0271023a4: mov w9, #0x584
+ 0xfffffff0270fe3a4: mov w9, #0x585
```
##### `0xfffffff02710260c` → `0xfffffff0270fe60c` (361 → 361 instrs — refs: 'dispatch.c', 'dispatch_state_machine', '%s(%s:%d) - txm_stack(%#llx), phys_type(%u), domain(%s), tab')
```diff
  0xfffffff0271029d0: add x8, x8, #0xf5
- 0xfffffff0271029d4: mov w9, #0xf9
+ 0xfffffff0270fe9d4: mov w9, #0xfa
  0xfffffff027102a48: add x8, x8, #0xf5
- 0xfffffff027102a4c: mov w9, #0xfe
+ 0xfffffff0270fea4c: mov w9, #0xff
  0xfffffff027102ba0: mov w17, #0xd7e1
- 0xfffffff027102ba4: adr x30, 0xfffffff027102bac
+ 0xfffffff0270feba4: adr x30, 0xfffffff0270febac
```
##### `0xfffffff027103054` → `0xfffffff0270ff054` (104 → 104 instrs — refs: 'dispatch.c', 'dispatch_cmd_call_from_xnu_handler', '%s(%s:%d) - caller_domain(%s), domain_id(%u), table(%s), end')
```diff
  0xfffffff0271030e4: stp x22, x21, [sp, #0x18]
- 0xfffffff0271030e8: mov w8, #0x6a3
+ 0xfffffff0270ff0e8: mov w8, #0x6a4
  0xfffffff02710316c: stp x19, x20, [sp, #0x18]
- 0xfffffff027103170: mov w8, #0x68e
+ 0xfffffff0270ff170: mov w8, #0x68f
  0xfffffff0271031e4: mov x1, x9
- 0xfffffff0271031e8: adr x30, 0xfffffff0271031f0
+ 0xfffffff0270ff1e8: adr x30, 0xfffffff0270ff1f0
```
##### `0xfffffff0271037c0` → `0xfffffff0270ff7c4` (172 → 172 instrs — refs: 'get_callee_state', '%s: [SPTM Dispatch] Invalid hop count in get_callee_state. h', 'dispatch_cmd_handler')
```diff
  0xfffffff0271039a8: str x19, [sp, #0x20]
- 0xfffffff0271039ac: mov w9, #0xcf1
+ 0xfffffff0270ff9b0: mov w9, #0xcf2
  0xfffffff0271039fc: str x19, [sp, #0x20]
- 0xfffffff027103a00: mov w9, #0xcfc
+ 0xfffffff0270ffa04: mov w9, #0xcfd
  0xfffffff027103a60: mov x1, #0x0
- 0xfffffff027103a64: adr x30, 0xfffffff027103a6c
+ 0xfffffff0270ffa68: adr x30, 0xfffffff0270ffa70
```
##### `0xfffffff027103aa0` → `0xfffffff0270ffaa4` (23 → 23 instrs)
```diff
  0xfffffff027103ab8: mov x1, #0x0
- 0xfffffff027103abc: adr x30, 0xfffffff027103ac4
+ 0xfffffff0270ffac0: adr x30, 0xfffffff0270ffac8
  0xfffffff027103ad0: mov x1, #0x0
- 0xfffffff027103ad4: adr x30, 0xfffffff027103adc
+ 0xfffffff0270ffad8: adr x30, 0xfffffff0270ffae0
  0xfffffff027103aec: mov x1, #0x0
- 0xfffffff027103af0: adr x30, 0xfffffff027103af8
+ 0xfffffff0270ffaf4: adr x30, 0xfffffff0270ffafc
```
##### `0xfffffff02710a870` → `0xfffffff027106874` (882 → 882 instrs — refs: 'page_paddr', 'sptm.c', 'sptm_map_page')
```diff
  0xfffffff02710b138: add x8, x8, #0xba2
- 0xfffffff02710b13c: mov w9, #0x224
+ 0xfffffff027107140: mov w9, #0x225
  0xfffffff02710b158: add x8, x8, #0xba2
- 0xfffffff02710b15c: mov w9, #0x229
+ 0xfffffff027107160: mov w9, #0x22a
  0xfffffff02710b178: add x8, x8, #0xba2
- 0xfffffff02710b17c: mov w9, #0x22e
+ 0xfffffff027107180: mov w9, #0x22f
```
##### `0xfffffff027113930` → `0xfffffff02710f948` (155 → 155 instrs — refs: 'jop_key', 'discriminator', 'key')
```diff
  0xfffffff027113a7c: add x8, x8, #0x906
- 0xfffffff027113a80: mov w9, #0x614
+ 0xfffffff02710fa98: mov w9, #0x615
  0xfffffff027113b18: add x8, x8, #0xb80
- 0xfffffff027113b1c: mov w9, #0x3be
+ 0xfffffff02710fb34: mov w9, #0x3bf
  0xfffffff027113b68: add x8, x8, #0xb6c
- 0xfffffff027113b6c: mov w9, #0x1171
+ 0xfffffff02710fb84: mov w9, #0x1178
```
##### `0xfffffff0271145fc` → `0xfffffff027110614` (232 → 232 instrs — refs: 'XNU_DEFAULT', 'sptm_guest_dispatch', '%s: per-cpu last_avncr_paddr already set (%llx)')
```diff
  0xfffffff027114770: stp x19, x20, [sp, #0x18]
- 0xfffffff027114774: mov w8, #0x13fc
+ 0xfffffff02711078c: mov w8, #0x1403
  0xfffffff0271147a4: add x8, x8, #0xca2
- 0xfffffff0271147a8: mov w9, #0x13cb
+ 0xfffffff0271107c0: mov w9, #0x13d2
  0xfffffff02711498c: mov x1, #0x0
- 0xfffffff027114990: adr x30, 0xfffffff027114998
+ 0xfffffff0271109a8: adr x30, 0xfffffff0271109b0
```
##### `0xfffffff0270cecd4` → `0xfffffff0270cee14` (69 → 69 instrs — refs: 'sptm_cpu_id', 'sptm_init.c', 'sptm_output_area')
```diff
  0xfffffff0270ced3c: add x8, x8, #0x9a3
- 0xfffffff0270ced40: mov w9, #0x6e8
+ 0xfffffff0270cee80: mov w9, #0x726
  0xfffffff0270ced9c: add x8, x8, #0x9a3
- 0xfffffff0270ceda0: mov w9, #0x6ef
+ 0xfffffff0270ceee0: mov w9, #0x72d
```
##### `0xfffffff0270cede8` → `0xfffffff0270cef28` (1762 → 1762 instrs — refs: 'random-seed', 'cl4-entropy', '/chosen')
```diff
  0xfffffff0270cef98: adrp x8, 0xfffffff027120000
- 0xfffffff0270cef9c: strb wzr, [x8, #0xe18]
+ 0xfffffff0270cf0dc: strb wzr, [x8, #0x650]
  0xfffffff0270cf724: mov w1, #0x23
- 0xfffffff0270cf728: mov w4, #0x141
+ 0xfffffff0270cf868: mov w4, #0x941
```
##### `0xfffffff0270d523c` → `0xfffffff0270d5398` (362 → 362 instrs — refs: '/Library/Caches/com.apple.xbs/0BB8184F-FCFF-4AB5-BDF3-6B30F4', 'key is all-zero', 'key not found in DT')
```diff
  0xfffffff0270d529c: adrp x0, 0xfffffff027007000
- 0xfffffff0270d52a0: add x0, x0, #0xd48
+ 0xfffffff0270d53fc: add x0, x0, #0xde8
  0xfffffff0270d57cc: adrp x0, 0xfffffff027007000
- 0xfffffff0270d57d0: add x0, x0, #0xd48
+ 0xfffffff0270d592c: add x0, x0, #0xde8
```
##### `0xfffffff0270deb8c` → `0xfffffff0270eb428` (248 → 248 instrs — refs: 'sart_bootstrap_register_bootloader_mappings', '%s: Invalid bootloader mapping covers managed memory %llx', 'sart_read_reg')
```diff
  0xfffffff0270dee60: b 0xfffffff0270debb0
- 0xfffffff0270dee64: ldr x8, [x20, #0x868]
+ 0xfffffff0270eb700: ldr x8, [x20, #0x870]
  0xfffffff0270def08: bl 0xfffffff0271154bc
- 0xfffffff0270def0c: ldr x9, [x20, #0x868]
+ 0xfffffff0270eb7a8: ldr x9, [x20, #0x870]
```
##### `0xfffffff0270f059c` → `0xfffffff0270ec314` (229 → 229 instrs — refs: 'width', 'paddr', 'sptm_io.c')
```diff
  0xfffffff0270f07f0: add x8, x8, #0xe63
- 0xfffffff0270f07f4: mov w9, #0x52e
+ 0xfffffff0270ec56c: mov w9, #0x52f
  0xfffffff0270f08fc: add x8, x8, #0xe17
- 0xfffffff0270f0900: mov w9, #0x50f
+ 0xfffffff0270ec678: mov w9, #0x510
```
##### `0xfffffff0270f1044` → `0xfffffff0270ecdbc` (328 → 328 instrs — refs: 'cpu_root_table_tsd', '%s: Type (%s) class of FTE (%p) does not match the type clas', 'INVALID_FRAME_TYPE')
```diff
  0xfffffff0270f1244: tbz w8, #0x8, 0xfffffff0270f14c0
- 0xfffffff0270f1248: ldr w8, [x28, #0xae0]
+ 0xfffffff0270ecfc0: ldr w8, [x28, #0xac0]
  0xfffffff0270f1324: tbz w8, #0x8, 0xfffffff0270f14dc
- 0xfffffff0270f1328: ldr w8, [x28, #0xae0]
+ 0xfffffff0270ed0a0: ldr w8, [x28, #0xac0]
```
##### `0xfffffff0270fbe60` → `0xfffffff0270f7e48` (157 → 157 instrs — refs: 'sptm_validation.h', 'validate_sk_flags', '%s(%s:%d) - sk_flags(%u), new_type(%s)\n')
```diff
  0xfffffff0270fbfa4: str x8, [sp, #0x20]
- 0xfffffff0270fbfa8: mov w8, #0x4d8
+ 0xfffffff0270f7f90: mov w8, #0x4d9
  0xfffffff0270fbfc4: str x8, [sp, #0x20]
- 0xfffffff0270fbfc8: mov w8, #0x4e1
+ 0xfffffff0270f7fb0: mov w8, #0x4e2
```
##### `0xfffffff0270ff2ac` → `0xfffffff0270fb2ac` (133 → 133 instrs — refs: 'XNU_IO', 'io_range_tsd', '%s: Type (%s) class of FTE (%p) does not match the type clas')
```diff
  0xfffffff0270ff41c: b.lo 0xfffffff0270ff3fc
- 0xfffffff0270ff420: ldr w8, [x20, #0x50c]
+ 0xfffffff0270fb420: ldr w8, [x20, #0x51c]
  0xfffffff0270ff448: add x21, x21, #0x1
- 0xfffffff0270ff44c: ldr w8, [x20, #0x50c]
+ 0xfffffff0270fb44c: ldr w8, [x20, #0x51c]
```
</details>

#### Added Functions (45)

| New VA | Instrs | Referenced Strings |
| :--- | ---: | :--- |
| `0xfffffff0270cea24` | `149` | `bootstrap_stage_enforce_before`, `%s: Unexpected bootstrap stages reached. Expected: %p, Actual: %…`, `page_count`, `base_addr`, +9 more |
| `0xfffffff0270cec78` | `52` | `bootstrap_stage_enforce_after`, `%s: Expected bootstrap stages not reached. Expected: %p, Actual:…`, `sptm_init.c`, `sptm_remap_region_rnx`, +1 more |
| `0xfffffff0270dd970` | `115` | `gen3dart_write_dart_reg`, `pio_write_synchronize_serror`, `%s: Deferred SError detected: vaddr: %p, value: 0x%016llx_%016ll…`, `gen3dart_read_dart_reg`, +5 more |
| `0xfffffff0270ddb3c` | `61` | `state`, `gen3dart_write_dart_reg`, `/Library/Caches/com.apple.xbs/0BB8184F-FCFF-4AB5-BDF3-6B30F4979E…`, `%s: dart %s:%s:%d: %s == NULL`, +3 more |
| `0xfffffff0270ddc30` | `2` | — |
| `0xfffffff0270ddc38` | `207` | `gen3dart_read_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `sptm_last_phys`, `sptm_first_phys`, +18 more |
| `0xfffffff0270ddf74` | `199` | `gen3_tlbi_cmd_payload_insert_field`, `/Library/Caches/com.apple.xbs/0BB8184F-FCFF-4AB5-BDF3-6B30F4979E…`, `%s: dart %s:%s:%d: error, value (0x%016llx_%016llx) exceeds fiel…`, `gen3_dart_tlbi_aperture_base`, +8 more |
| `0xfffffff0270de290` | `219` | `gen3dart_write_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `pio_write_synchronize_serror`, `%s: Deferred SError detected: vaddr: %p, value: 0x%016llx_%016ll…`, +13 more |
| `0xfffffff0270de5fc` | `143` | `gen3dart_write_smmu_reg`, `%s: dart %p (%s:%u): Invalid SMMU instance %u`, `pio_write_synchronize_serror`, `%s: Deferred SError detected: vaddr: %p, value: 0x%016llx_%016ll…`, +10 more |
| `0xfffffff0270de838` | `123` | `gen3dart_poll`, `%s: dart %p (%s:%u): DART instance %u: %s still busy after %zu p…`, `gen3dart_read_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, +4 more |
| `0xfffffff0270dea24` | `11` | — |
| `0xfffffff0270dea50` | `14` | `gen3dart_read_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u` |
| `0xfffffff0270dea88` | `2` | — |
| `0xfffffff0270dea90` | `129` | `gen3dart_read_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `pio_write_synchronize_serror`, `%s: Deferred SError detected: vaddr: %p, value: 0x%016llx_%016ll…`, +5 more |
| `0xfffffff0270dec94` | `105` | `dart_id`, `gen3dart_validation.h`, `validate_gen3dart_dart_id`, `%s(%s:%d) - %s(%#llx)\n`, +8 more |
| `0xfffffff0270dee38` | `279` | `state`, `gen3dart.c`, `gen3dart_enable_translation`, `%s(%s:%d) - %s(%#llx)\n`, +20 more |
| `0xfffffff0270df294` | `254` | `gen3dart_write_dart_reg`, `pio_write_synchronize_serror`, `%s: Deferred SError detected: vaddr: %p, value: 0x%016llx_%016ll…`, `gen3dart_read_dart_reg`, +17 more |
| `0xfffffff0270df68c` | `914` | `gen3dart_init_instance`, `%s: dart %p (%s:%u): DART instance %u: Invalid APF slice %u rang…`, `%s: dart %p (%s:%u): Invalid limits for APF slice %u instance %u…`, `%s: dart %p (%s:%u): DART instance %u: invalid SID %u`, +41 more |
| `0xfffffff0270e04d4` | `67` | `state`, `gen3dart_read_dart_reg`, `/Library/Caches/com.apple.xbs/0BB8184F-FCFF-4AB5-BDF3-6B30F4979E…`, `%s: dart %s:%s:%d: %s == NULL`, +3 more |
| `0xfffffff0270e05e0` | `69` | `state`, `gen3dart_verify_dapf_reg`, `/Library/Caches/com.apple.xbs/0BB8184F-FCFF-4AB5-BDF3-6B30F4979E…`, `%s: dart %s:%s:%d: %s == NULL`, +4 more |
| `0xfffffff0270e06f4` | `1038` | `state->power_state`, `dart_id`, `gen3dart.c`, `sptm_gen3dart_powerup`, +38 more |
| `0xfffffff0270e172c` | `74` | `state`, `gen3dart_write_dapf_reg`, `/Library/Caches/com.apple.xbs/0BB8184F-FCFF-4AB5-BDF3-6B30F4979E…`, `%s: dart %s:%s:%d: %s == NULL`, +4 more |
| `0xfffffff0270e1854` | `54` | `state`, `gen3dart_read_dart_reg`, `/Library/Caches/com.apple.xbs/0BB8184F-FCFF-4AB5-BDF3-6B30F4979E…`, `%s: dart %s:%s:%d: %s == NULL`, +3 more |
| `0xfffffff0270e192c` | `393` | `gen3dart_read_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `pio_write_synchronize_serror`, `%s: Deferred SError detected: vaddr: %p, value: 0x%016llx_%016ll…`, +13 more |
| `0xfffffff0270e1f50` | `514` | `pte->raw`, `cur_dva`, `sid`, `dart_id`, +24 more |
| `0xfffffff0270e2758` | `229` | `level`, `tte->raw`, `gen3dart.c`, `gen3dart_walk_tables`, +6 more |
| `0xfffffff0270e2aec` | `170` | `gen3dart_invalidate_tlb_by_dva`, `state`, `gen3dart_invalidate_tlb`, `/Library/Caches/com.apple.xbs/0BB8184F-FCFF-4AB5-BDF3-6B30F4979E…`, +9 more |
| `0xfffffff0270e2d94` | `1040` | `addr`, `gen3dart.c`, `gen3dart_addr_to_te_phy`, `%s(%s:%d) - %s(%#llx)\n`, +44 more |
| `0xfffffff0270e3dd4` | `568` | `target_level`, `level`, `ttes[level]->raw`, `gen3dart.c`, +23 more |
| `0xfffffff0270e46b4` | `252` | `gen3dart_verify_sid_config`, `%s: dart %p (%s:%u): DART instance %u: SID_CONFIG[%u] 0x%08x doe…`, `gen3dart_write_dart_reg`, `pio_write_synchronize_serror`, +18 more |
| `0xfffffff0270e4aa4` | `721` | `target_level`, `level`, `tte->raw`, `gen3dart.c`, +28 more |
| `0xfffffff0270e55e8` | `33` | `dart_id`, `gen3dart_validation.h`, `validate_gen3dart_dart_id`, `%s(%s:%d) - %s(%#llx)\n` |
| `0xfffffff0270e566c` | `38` | `dart_id`, `gen3dart_validation.h`, `validate_gen3dart_dart_id`, `%s(%s:%d) - %s(%#llx)\n` |
| `0xfffffff0270e5704` | `3` | — |
| `0xfffffff0270e5710` | `153` | `sid`, `state->dart_id`, `gen3dart_validation.h`, `validate_gen3dart_sid`, +13 more |
| `0xfffffff0270e5974` | `3` | — |
| `0xfffffff0270e5980` | `159` | `sid`, `dart_id`, `gen3dart.c`, `gen3dart_retype_in`, +11 more |
| `0xfffffff0270e5bfc` | `3295` | `/chosen`, `debug-enabled`, `arm-io/dart-tlbi-aperture`, `reg`, +147 more |
| `0xfffffff0270e8f78` | `41` | `state`, `dart_assert_prop_size`, `/Library/Caches/com.apple.xbs/0BB8184F-FCFF-4AB5-BDF3-6B30F4979E…`, `%s: dart %s:%s:%d: %s == NULL`, +2 more |
| `0xfffffff0270e901c` | `75` | `gen3dart_bootstrap_preconfig_exception_sid`, `%s: dart %p (%s:%u): %s (%u) must be less than sid-count (%u)`, `%s: dart %p (%s:%u): Number of %s props (%u) is greater than max…` |
| … | … | _5 more added functions_ |

#### Removed Functions (55)

| Old VA | Instrs | Referenced Strings |
| :--- | ---: | :--- |
| `0xfffffff0270df420` | `115` | `t8110dart_write_dart_reg`, `pio_write_synchronize_serror`, `%s: Deferred SError detected: vaddr: %p, value: 0x%016llx_%016ll…`, `t8110dart_read_dart_reg`, +5 more |
| `0xfffffff0270df5ec` | `60` | `state`, `t8110dart_write_dart_reg`, `/Library/Caches/com.apple.xbs/E6EECBFA-A35F-4C31-99B3-BA4E76C73F…`, `%s: dart %s:%s:%d: %s == NULL`, +3 more |
| `0xfffffff0270df6dc` | `170` | `t8110dart_read_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `sptm_last_phys`, `sptm_first_phys`, +14 more |
| `0xfffffff0270df984` | `90` | `t8110dart_tlb_flush_unlock`, `%s: dart %p (%s:%u): Flush Unlock not supported`, `%s: state_guard_release - %#llx, %#llx`, `_mga_lock`, +4 more |
| `0xfffffff0270dfaec` | `48` | `xnu`, `t8110dart_tlbi_request`, `%s: dart %p (%s:%u): Not serialized request from %s\n` |
| `0xfffffff0270dfbac` | `210` | `gen3_tlbi_cmd_payload_insert_field`, `/Library/Caches/com.apple.xbs/E6EECBFA-A35F-4C31-99B3-BA4E76C73F…`, `%s: dart %s:%s:%d: error, value (0x%016llx_%016llx) exceeds fiel…`, `gen3_dart_tlbi_aperture_base`, +9 more |
| `0xfffffff0270dfef4` | `335` | `t8110dart_write_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `pio_write_synchronize_serror`, `%s: Deferred SError detected: vaddr: %p, value: 0x%016llx_%016ll…`, +2 more |
| `0xfffffff0270e0430` | `142` | `t8110dart_read_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `state`, `t8110dart_poll`, +5 more |
| `0xfffffff0270e0668` | `10` | — |
| `0xfffffff0270e0690` | `14` | `t8110dart_read_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u` |
| `0xfffffff0270e06c8` | `195` | `t8110dart_write_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `pio_write_synchronize_serror`, `%s: Deferred SError detected: vaddr: %p, value: 0x%016llx_%016ll…`, +13 more |
| `0xfffffff0270e09d4` | `162` | `t8110dart_write_smmu_reg`, `%s: dart %p (%s:%u): Invalid SMMU instance %u`, `pio_write_synchronize_serror`, `%s: Deferred SError detected: vaddr: %p, value: 0x%016llx_%016ll…`, +10 more |
| `0xfffffff0270e0c5c` | `137` | `dart_id`, `t8110dart_validation.h`, `validate_t8110dart_dart_id`, `%s(%s:%d) - %s(%#llx)\n`, +11 more |
| `0xfffffff0270e0e80` | `229` | `dart_id`, `t8110dart_validation.h`, `validate_t8110dart_dart_id`, `%s(%s:%d) - %s(%#llx)\n`, +18 more |
| `0xfffffff0270e1214` | `43` | `dart_id`, `t8110dart_validation.h`, `validate_t8110dart_dart_id`, `%s(%s:%d) - %s(%#llx)\n` |
| `0xfffffff0270e12c0` | `167` | `t8110dart_read_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `pio_write_synchronize_serror`, `%s: Deferred SError detected: vaddr: %p, value: 0x%016llx_%016ll…`, +3 more |
| `0xfffffff0270e155c` | `106` | `dart_id`, `t8110dart_validation.h`, `validate_t8110dart_dart_id`, `%s(%s:%d) - %s(%#llx)\n`, +8 more |
| `0xfffffff0270e1704` | `212` | `err_mask`, `state->dart_id`, `t8110dart_validation.h`, `validate_t8110dart_err_mask`, +14 more |
| `0xfffffff0270e1a54` | `302` | `state`, `t8110dart.c`, `t8110dart_enable_translation`, `%s(%s:%d) - %s(%#llx)\n`, +20 more |
| `0xfffffff0270e1f0c` | `14` | — |
| `0xfffffff0270e1f44` | `17` | `state`, `t8110dart_sid_is_valid`, `/Library/Caches/com.apple.xbs/E6EECBFA-A35F-4C31-99B3-BA4E76C73F…`, `%s: dart %s:%s:%d: %s == NULL` |
| `0xfffffff0270e1f88` | `12` | — |
| `0xfffffff0270e1fb8` | `17` | `state`, `t8110dart_sid_is_valid_apf_remap`, `/Library/Caches/com.apple.xbs/E6EECBFA-A35F-4C31-99B3-BA4E76C73F…`, `%s: dart %s:%s:%d: %s == NULL` |
| `0xfffffff0270e1ffc` | `272` | `t8110dart_write_dart_reg`, `pio_write_synchronize_serror`, `%s: Deferred SError detected: vaddr: %p, value: 0x%016llx_%016ll…`, `t8110dart_read_dart_reg`, +17 more |
| `0xfffffff0270e243c` | `1216` | `t8110dart_init_instance`, `%s: dart %p (%s:%u): DART instance %u uses dual-vc-llt-workaroun…`, `t8110dart_verify_dapf_preconfiguration`, `%s: dart %p (%s:%u): DART instance %u: APF not locked`, +54 more |
| `0xfffffff0270e373c` | `66` | `t8110dart_read_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `t8110dart_dart_regs_are_locked`, `%s: dart %p (%s:%u): (DART instance %u): Inconsistent write disa…` |
| `0xfffffff0270e3844` | `70` | `state`, `t8110dart_verify_bypass`, `/Library/Caches/com.apple.xbs/E6EECBFA-A35F-4C31-99B3-BA4E76C73F…`, `%s: dart %s:%s:%d: %s == NULL`, +3 more |
| `0xfffffff0270e395c` | `69` | `state`, `t8110dart_read_dapf_reg`, `/Library/Caches/com.apple.xbs/E6EECBFA-A35F-4C31-99B3-BA4E76C73F…`, `%s: dart %s:%s:%d: %s == NULL`, +4 more |
| `0xfffffff0270e3a70` | `1766` | `state->power_state`, `dart_id`, `t8110dart.c`, `sptm_t8110dart_powerup`, +61 more |
| `0xfffffff0270e5608` | `66` | `state`, `t8110dart_write_piogw_reg`, `%s: dart %p (%s:%u): Invalid PIOGW instance %u`, `state->piogws[instance].register_base`, +4 more |
| `0xfffffff0270e5710` | `102` | `t8110dart_set_ps_wr_dis`, `/Library/Caches/com.apple.xbs/E6EECBFA-A35F-4C31-99B3-BA4E76C73F…`, `%s: dart %s:%s:%d: Failed to set WR_DIS bit`, `dart_ps_wr_dis_map`, +5 more |
| `0xfffffff0270e58a8` | `66` | `state`, `t8110dart_write_gapf_reg`, `%s: dart %p (%s:%u): Invalid GAPF instance %u`, `state->gapfs[instance].register_base`, +4 more |
| `0xfffffff0270e59b0` | `74` | `state`, `t8110dart_write_dapf_reg`, `/Library/Caches/com.apple.xbs/E6EECBFA-A35F-4C31-99B3-BA4E76C73F…`, `%s: dart %s:%s:%d: %s == NULL`, +4 more |
| `0xfffffff0270e5ad8` | `53` | `state`, `t8110dart_read_dart_reg`, `/Library/Caches/com.apple.xbs/E6EECBFA-A35F-4C31-99B3-BA4E76C73F…`, `%s: dart %s:%s:%d: %s == NULL`, +3 more |
| `0xfffffff0270e5bac` | `793` | `t8110dart_read_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `down`, `sptm_t8110dart_disable_clock_protection`, +34 more |
| `0xfffffff0270e6810` | `530` | `pte->raw`, `cur_dva`, `sid`, `dart_id`, +24 more |
| `0xfffffff0270e7058` | `231` | `level`, `tte->raw`, `t8110dart.c`, `t8110dart_walk_tables`, +6 more |
| `0xfffffff0270e73f4` | `205` | `t8110dart_invalidate_tlb_by_dva`, `state`, `t8110dart_invalidate_tlb`, `/Library/Caches/com.apple.xbs/E6EECBFA-A35F-4C31-99B3-BA4E76C73F…`, +9 more |
| `0xfffffff0270e7728` | `1059` | `addr`, `t8110dart.c`, `t8110dart_addr_to_te_phy`, `%s(%s:%d) - %s(%#llx)\n`, +44 more |
| `0xfffffff0270e87b4` | `560` | `target_level`, `level`, `ttes[level]->raw`, `t8110dart.c`, +23 more |
| … | … | _15 more removed functions_ |
