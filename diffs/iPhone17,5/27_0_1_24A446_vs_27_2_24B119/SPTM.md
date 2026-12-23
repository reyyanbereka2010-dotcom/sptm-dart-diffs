# SPTM High-Level Diff: 27.0.1 (24A446) → 27.2 (24B119)

| Property | Old | New |
| :--- | :--- | :--- |
| **Binary Name** | `sptm.t8140.release` | `sptm.t8140.release` |
| **UUID** | `0EF461B7-7A09-3E76-8B64-4ADD0487AC24` | `327B8EB7-66FE-3069-A4D8-52CE0D60E638` |
| **File Size** | `1,196,064` B | `1,212,448` B |
| **Semantic Strings** | `2529` | `2555` (+30 / -4) |

## Segment & Section Deltas

| Section | Old Size | New Size | Delta |
| :--- | ---: | ---: | ---: |
| `__TEXT.__cstring` | `0x1571d` (87837) | `0x15bf1` (89073) | `+1236` |
| `__TEXT.__const` | `0xa74` (2676) | `0xa74` (2676) | `0` |
| `__TEXT.__binname` | `0x40` (64) | `0x40` (64) | `0` |
| `__TEXT.__chain_starts` | `0x14` (20) | `0x14` (20) | `0` |
| `__DATA_CONST.__const` | `0x7bf0` (31728) | `0x7c00` (31744) | `+16` |
| `__LATE_CONST.__late_const` | `0x70870` (460912) | `0x70870` (460912) | `0` |
| `__TEXT_EXEC.__text` | `0x5fa2c` (391724) | `0x60d78` (396664) | `+4940` |
| `__TEXT_EXEC.__exc` | `0x2000` (8192) | `0x2000` (8192) | `0` |
| `__LAST.__pinst` | `0xc` (12) | `0xc` (12) | `0` |
| `__DATA.__data` | `0xf` (15) | `0xf` (15) | `0` |
| `__DATA.__auth_ptr` | `0x18` (24) | `0x18` (24) | `0` |
| `__DATA.__bss` | `0x60a8` (24744) | `0x60a8` (24744) | `0` |
| `__DATA.__common` | `0x8a88` (35464) | `0x8a88` (35464) | `0` |
| `__BOOTDATA.__data` | `0x18000` (98304) | `0x18000` (98304) | `0` |

## Categorized String & Security-Boundary Deltas

#### Violations (+2 / -0)

```diff
+ VIOLATION_NVME_ILLEGAL_HIBERNATION_QUEUE_LATCH
+ VIOLATION_T8110_DART_UNGANG_GAPF_RACE
```

#### DART / IOMMU / UAT / SART (+18 / -0)

```diff
+ %s(%s:%d) - fte(%p), new_type(%s), page_flags(%u), read_refcnt(%d) iommu_read_refcnt(%u)

+ %s: %s: iommu_read_refcnt (0x%hhx) > read_refcnt(0x%x) for FTE %p
+ %s: Failed to verify TLBI
+ %s: The GMMU TLBI verification register should be 8B-aligned
+ %s: UAT Dekker gate acquisition timed out after %llu ns (spun for %llu cycles)
+ %s: UAT Dekker lock acquisition timed out after %llu ns (spun for %llu cycles)
+ %s: dart %p (%s:%u): Inconsistent unganged clock protection configuration
+ %s: dart %p (%s:%u): relaxed_rw_protections and allow_pte_remap are not supported together
+ %s: gmmu-tlbi-verification-bit (%llu) is unset or out of range [0, 63]
+ %s: verify-gmmu-tlbis-at-sync is enabled but gmmu-tlbi-verification-reg is not set
+ (&dart_gapf_ungang_map[state->gapf_ungang_map_index].lock)
+ gmmu-tlbi-verification-bit
+ gmmu-tlbi-verification-reg
+ sptm_t8110dart_skip_disable_clock_protection_write
+ uat_dekker_gate_lock
+ uat_dekkerlock_lock
+ uat_sync_outer_tlb_sapt_flush
+ verify-gmmu-tlbis-at-sync
```

#### Dispatch / Retype / Locking (+2 / -1)

```diff
+ sptm_allow_vm_isa_internal_guests
+ sptm_is_iuou_or_iuos_device
- %s(%s:%d) - fte(%p), new_type(%s), page_flags(%u), read_refcnt(%d)

```

#### Other (+8 / -3)

```diff
+ %s: unexpected size %u for property '%s'
+ /chosen/manifest-properties
+ 0x4B1D000000000003ULL
+ SPTM-820.40.24|2026-10-03:14:50:35.671934|
+ enforce_no_hib_latch
+ hib_header_copy->handoffPageCount < HIB_HANDOFF_PAGECOUNT_LIMIT
+ internal-use-only-unit
+ iuos
- 0x4B1D000000000002ULL
- SPTM-820.0.22|2026-08-08:13:24:32.076410|
- wrprot
```

### __TEXT_EXEC.__text Function Diff

- **Functions**: `586` → `589` (`identical=413`, `changed=173`, `added=3`, `removed=0`)

#### Changed Functions

| Old VA | New VA | Instrs (Old → New) | Changed Ops | Referenced Strings |
| :--- | :--- | :---: | ---: | :--- |
| `0xfffffff0270af85c` | `0xfffffff0270aff0c` | `1188 → 1332` | `120` | `UAT Global`, `/arm-io/sgx`, `agx-address-space-mgmt-mode`, `issue-gmmu-tlbis-at-retype`, +61 more |
| `0xfffffff0270abab8` | `0xfffffff0270abad4` | `268 → 373` | `101` | `uat_dekkerlock_lock`, `%s: UAT Dekker lock acquisition timed out after %llu ns (spun fo…`, `uat_dekker_gate_lock`, `%s: UAT Dekker gate acquisition timed out after %llu ns (spun fo…`, +19 more |
| `0xfffffff0270ac48c` | `0xfffffff0270ac64c` | `211 → 317` | `93` | `uat_dekkerlock_lock`, `%s: UAT Dekker lock acquisition timed out after %llu ns (spun fo…`, `uat_dekker_gate_lock`, `%s: UAT Dekker gate acquisition timed out after %llu ns (spun fo…`, +16 more |
| `0xfffffff0270ae8bc` | `0xfffffff0270aedc8` | `191 → 296` | `91` | `uat_dekkerlock_lock`, `%s: UAT Dekker lock acquisition timed out after %llu ns (spun fo…`, `uat_dekker_gate_lock`, `%s: UAT Dekker gate acquisition timed out after %llu ns (spun fo…`, +22 more |
| `0xfffffff0270bca8c` | `0xfffffff0270bd7fc` | `197 → 128` | `33` | `nvme_instance->allowed_functions`, `call`, `nvme.c`, `validate_nvme_call_allowed`, +18 more |
| `0xfffffff0270f0924` | `0xfffffff0270f1c84` | `325 → 320` | `33` | `surt_index`, `sptm_validation.h`, `validate_surt_index`, `%s(%s:%d) - %s(%#llx)\n`, +23 more |
| `0xfffffff0270bd2c4` | `0xfffffff0270bde08` | `299 → 138` | `29` | `nvme_instance->allowed_functions`, `call`, `nvme.c`, `validate_nvme_call_allowed`, +24 more |
| `0xfffffff0270dfd44` | `0xfffffff0270e0c38` | `150 → 165` | `29` | `cpu_page_tsd`, `%s: Type (%s) class of FTE (%p) does not match the type class of…`, `xnu_generic_retype_out`, `%s: %s: iommu_read_refcnt (0x%hhx) > read_refcnt(0x%x) for FTE %…`, +5 more |
| `0xfffffff0270bc654` | `0xfffffff0270bd39c` | `270 → 280` | `28` | `addr`, `nvme_validation.h`, `validate_nvme_page`, `%s(%s:%d) - %s(%#llx)\n`, +25 more |
| `0xfffffff0270c6dc4` | `0xfffffff0270c79a4` | `1632 → 1742` | `28` | `state->power_state`, `dart_id`, `t8110dart.c`, `sptm_t8110dart_powerup`, +65 more |
| `0xfffffff0270bd0a0` | `0xfffffff0270bdc1c` | `137 → 123` | `27` | `nvme_instance->allowed_functions`, `call`, `nvme.c`, `validate_nvme_call_allowed`, +16 more |
| `0xfffffff0270e9718` | `0xfffffff0270ea090` | `306 → 325` | `27` | ` Hibernation Exit Panic: ` |
| `0xfffffff0270e9f28` | `0xfffffff0270ea8f0` | `192 → 192` | `26` | `/defaults`, `pmap-io-ranges`, `(addr & SPTM_PAGE_MASK) == 0`, `(len >> SPTM_PAGE_SHIFT) <= UINT32_MAX`, +3 more |
| `0xfffffff0270bcda0` | `0xfffffff0270bd9fc` | `192 → 136` | `25` | `paddr`, `sptm_internal.h`, `enforce_paddr_managed`, `%s(%s:%d) - %s(%#llx)\n`, +19 more |
| `0xfffffff0270df3dc` | `0xfffffff0270e02c4` | `91 → 94` | `22` | `INVALID_FRAME_TYPE`, `cpu_page_tsd`, `%s: Type (%s) class of FTE (%p) does not match the type class of…`, `sptm_types.c`, +3 more |
| `0xfffffff0270c9828` | `0xfffffff0270ca774` | `581 → 540` | `19` | `pte->raw`, `cur_dva`, `sid`, `dart_id`, +27 more |
| `0xfffffff0270e756c` | `0xfffffff0270e847c` | `2132 → 1773` | `19` | `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, `Could not find device tree in handoff region`, `!(io_range->flags & HIB_PHYS_RANGE_FLAG_PROHIBITED)`, `chosen/memory-map`, +54 more |
| `0xfffffff0270b25f8` | `0xfffffff0270b2f80` | `1593 → 1670` | `18` | `random-seed`, `cl4-entropy`, `/chosen`, `kernel-ctrr-to-be-enabled`, +85 more |
| `0xfffffff0270a4564` | `0xfffffff0270a4564` | `422 → 423` | `17` | `(null)` |
| `0xfffffff0270ab360` | `0xfffffff0270ab360` | `305 → 312` | `17` | `sptm_last_phys`, `sptm_first_phys`, `paddr`, `sptm_validation.h`, +22 more |
| `0xfffffff0270e05e4` | `0xfffffff0270e1514` | `265 → 259` | `17` | `sptm_types.c`, `shared_region_alloc`, `%s(%s:%d)`, `supported_geometries[stage]`, +19 more |
| `0xfffffff0270b8ff4` | `0xfffffff0270b9ab0` | `255 → 418` | `16` | `cpu_page_tsd`, `%s: Type (%s) class of FTE (%p) does not match the type class of…`, `rc32_dec`, `%s: refcnt underflow: rc %p old_value %lld value %lld`, +6 more |
| `0xfffffff0270be80c` | `0xfffffff0270bf3e0` | `133 → 135` | `16` | `nvme_instance->allowed_functions`, `call`, `nvme.c`, `validate_nvme_call_allowed`, +3 more |
| `0xfffffff0270c8cc0` | `0xfffffff0270c9a58` | `730 → 839` | `16` | `t8110dart_read_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `down`, `sptm_t8110dart_disable_clock_protection`, +38 more |
| `0xfffffff0270ece94` | `0xfffffff0270edf40` | `691 → 864` | `16` | `sptm_last_phys`, `sptm_first_phys`, `paddr`, `sptm_validation.h`, +31 more |
| `0xfffffff0270ad5c8` | `0xfffffff0270ad930` | `211 → 316` | `15` | `uat_dekkerlock_lock`, `%s: UAT Dekker lock acquisition timed out after %llu ns (spun fo…`, `uat_dekker_gate_lock`, `%s: UAT Dekker gate acquisition timed out after %llu ns (spun fo…`, +16 more |
| `0xfffffff0270bd890` | `0xfffffff0270be464` | `519 → 519` | `15` | `nvme_instance->allowed_functions`, `call`, `nvme.c`, `validate_nvme_call_allowed`, +19 more |
| `0xfffffff0270bc240` | `0xfffffff0270bcf88` | `261 → 261` | `14` | `nvme_instance->allowed_functions`, `call`, `nvme.c`, `validate_nvme_call_allowed`, +20 more |
| `0xfffffff0270be0ac` | `0xfffffff0270bec80` | `472 → 472` | `14` | `addr`, `nvme_validation.h`, `validate_nvme_page`, `%s(%s:%d) - %s(%#llx)\n`, +29 more |
| `0xfffffff0270bea20` | `0xfffffff0270bf5fc` | `629 → 630` | `14` | `NVMe`, `/defaults`, `nvme-iboot-sptm-security`, `/arm-io`, +29 more |
| `0xfffffff0270ca97c` | `0xfffffff0270cb824` | `1067 → 1067` | `14` | `addr`, `t8110dart.c`, `t8110dart_addr_to_te_phy`, `%s(%s:%d) - %s(%#llx)\n`, +44 more |
| `0xfffffff0270cd9c0` | `0xfffffff0270ce868` | `941 → 943` | `14` | `/chosen`, `debug-enabled`, `dart-clock-protection`, `dart-ps-wr-dis-entries`, +19 more |
| `0xfffffff0270ce874` | `0xfffffff0270cf724` | `3364 → 3378` | `14` | `dart-id`, `name`, `dart-sep`, `txm-secure-channel-base`, +167 more |
| `0xfffffff0270e44fc` | `0xfffffff0270e5414` | `224 → 222` | `14` | `sptm_iommus.c`, `iommu_update_page_refcount`, `%s(%s:%d) - fte(%p), fte->type(%s), current_iommu(%u)\n`, `current_iommu`, +6 more |
| `0xfffffff0270ea398` | `0xfffffff0270ead60` | `145 → 146` | `14` | `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, ` Assertion failed: `, `IS_PTE_INVALID(table_base[index + i])`, `level < LEAF_TABLE_LEVEL`, +7 more |
| `0xfffffff0270ea7e0` | `0xfffffff0270eb200` | `1865 → 2283` | `14` | `key-sptm-ctrr`, `key-xnu-ctrr`, `key-exclave-original`, `key-exclave`, +37 more |
| `0xfffffff0270ec504` | `0xfffffff0270ed5ac` | `248 → 248` | `14` | `result.status == 0`, `(src != NULL) && (wkdm_scratch != NULL)`, `compressed_size > 0`, `!is_immutable(dst_paddr)`, +10 more |
| `0xfffffff0270cc73c` | `0xfffffff0270cd5e4` | `705 → 705` | `11` | `target_level`, `level`, `tte->raw`, `t8110dart.c`, +28 more |
| `0xfffffff0270e2258` | `0xfffffff0270e3170` | `57 → 57` | `10` | — |
| `0xfffffff0270e9be0` | `0xfffffff0270ea5a4` | `121 → 122` | `9` | `!sptm_add_overflow(count, offset, &total_count)`, `!sptm_add_overflow(page, count, &total_count)`, `!sptm_add_overflow(bitmap->last_page, 1, &total_count)`, `!sptm_add_overflow(next_free_in_bank, bitmap_count, &total_count…`, +6 more |
| `0xfffffff0270eea88` | `0xfffffff0270efde8` | `288 → 288` | `9` | `sptm_last_phys`, `sptm_first_phys`, `user_root_pt`, `sptm_validation.h`, +13 more |
| `0xfffffff0270ab824` | `0xfffffff0270ab840` | `165 → 165` | `8` | `uat_instance->mode`, `info_type`, `uat_validation.c`, `validate_uat_get_info_type`, +4 more |
| `0xfffffff0270c8844` | `0xfffffff0270c95dc` | `97 → 97` | `8` | `t8110dart_set_ps_wr_dis`, `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, `%s: dart %s:%s:%d: Failed to set WR_DIS bit`, `dart_ps_wr_dis_map`, +6 more |
| `0xfffffff0270adac4` | `0xfffffff0270adfd0` | `598 → 598` | `7` | `*ptep`, `ptep`, `cur_vaddr`, `state_object`, +44 more |
| `0xfffffff0270ea228` | `0xfffffff0270eabf0` | `92 → 92` | `7` | `(hib_ctx->page_list != NULL) && (hib_ctx->next_free_page != 0)`, `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, `Invalid bitmap page attempted to be allocated`, `hib_ctx->restore_slide != 0`, +4 more |
| `0xfffffff0270cba28` | `0xfffffff0270cc8d0` | `572 → 572` | `6` | `target_level`, `level`, `ttes[level]->raw`, `t8110dart.c`, +23 more |
| `0xfffffff0270cd72c` | `0xfffffff0270ce5d4` | `165 → 165` | `6` | `t8110dart.c`, `t8110dart_retype_in`, `%s(%s:%d) - new_type(%s)\n`, `dart_id`, +10 more |
| `0xfffffff0270db3d4` | `0xfffffff0270dc2bc` | `3481 → 3481` | `6` | `/`, `/defaults`, `pmap-io-ranges`, `dynamic iboot`, +97 more |
| `0xfffffff0270e1634` | `0xfffffff0270e254c` | `333 → 333` | `6` | `sptm_types.c`, `refcounts_update_page_op`, `%s(%s:%d) - pt_fte(%p), fte(%p), fte->type(%s), old_wx_refcnt(%d…`, `%s(%s:%d) - pt_fte(%p), fte(%p), fte->type(%s), old_ro_refcnt(%d…`, +12 more |
| `0xfffffff0270f1a24` | `0xfffffff0270f2d70` | `178 → 178` | `6` | `SPTM_KERNEL_ROOT_TABLE`, `max_page_count`, `page_count`, `sptm_validation.h`, +12 more |
| `0xfffffff0270ad2a0` | `0xfffffff0270ad608` | `202 → 202` | `5` | `paddr`, `sptm_internal.h`, `enforce_paddr_managed`, `%s(%s:%d) - %s(%#llx)\n`, +15 more |
| `0xfffffff0270ad914` | `0xfffffff0270ade20` | `108 → 108` | `5` | `maximum`, `size`, `sptm_validation.h`, `validate_size`, +8 more |
| `0xfffffff0270b1fd8` | `0xfffffff0270b2960` | `271 → 271` | `5` | `sptm_slide_region`, `%s: Number of supported PAPT ranges has been exhausted`, `bootstrap_stage_enforce_before`, `%s: Unexpected bootstrap stages reached. Expected: %p, Actual: %…`, +10 more |
| `0xfffffff0270cc318` | `0xfffffff0270cd1c0` | `265 → 265` | `5` | `t8110dart_verify_sid_config`, `%s: dart %p (%s:%u): DART instance %u: SID_CONFIG[%u] 0x%08x doe…`, `t8110dart_write_dart_reg`, `pio_write_verify_llc_err_inf_nrec`, +19 more |
| `0xfffffff0270e40f4` | `0xfffffff0270e500c` | `258 → 258` | `5` | `sptm_iommus.c`, `iommu_register_mapping`, `%s(%s:%d) - paddr(%#llx), fte(%p), fte->type(%s), current_iommu(…`, `restriction->type`, +12 more |
| `0xfffffff0270ec8e4` | `0xfffffff0270ed98c` | `86 → 86` | `5` | `cur_page_pos <= max_page_size`, `*next_page_ptr != NULL`, `(serialize != NULL) && (buffer != NULL)`, `size != 0`, +1 more |
| `0xfffffff0270ef0ac` | `0xfffffff0270f040c` | `734 → 734` | `5` | `crt_mapcnt_inc`, `release_shared_root_pt`, `release_root_pt`, `cpu_root_table_tsd`, +40 more |
| `0xfffffff0270aebb8` | `0xfffffff0270af268` | `183 → 183` | `4` | `uat_state_get_root_table_paddr`, `%s: %d is not a valid UAT state object type when getting TTBR%d`, `*ttep`, `ttep`, +15 more |
| `0xfffffff0270c4d38` | `0xfffffff0270c5918` | `305 → 305` | `4` | `state`, `t8110dart.c`, `t8110dart_enable_translation`, `%s(%s:%d) - %s(%#llx)\n`, +20 more |
| `0xfffffff0270ca508` | `0xfffffff0270cb3b0` | `249 → 249` | `4` | `t8110dart_invalidate_tlb_by_dva`, `state`, `t8110dart_invalidate_tlb`, `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, +13 more |
| … | … | … | … | _113 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 173)</i></summary>

##### `0xfffffff0270af85c` → `0xfffffff0270aff0c` (1188 → 1332 instrs — refs: 'UAT Global', '/arm-io/sgx', 'agx-address-space-mgmt-mode')
```diff
  0xfffffff0270af8a4: str x0, [x8, #0x1e8]
- 0xfffffff0270af8a8: cbz x0, 0xfffffff0270b0844
+ 0xfffffff0270aff58: cbz x0, 0xfffffff0270b10e8
  0xfffffff0270af8b0: ldr x19, [x8, #0x658]
- 0xfffffff0270af8b4: cbz x19, 0xfffffff0270b085c
+ 0xfffffff0270aff64: cbz x19, 0xfffffff0270b1100
  0xfffffff0270af8d4: cmp w0, #0x1
- 0xfffffff0270af8d8: b.ne 0xfffffff0270b0874
+ 0xfffffff0270aff88: b.ne 0xfffffff0270b1118
  0xfffffff0270af914: cmp w8, #0x4
- 0xfffffff0270af918: b.ne 0xfffffff0270b083c
+ 0xfffffff0270affc8: b.ne 0xfffffff0270b10cc
  0xfffffff0270af948: cmp w8, #0x4
- 0xfffffff0270af94c: b.ne 0xfffffff0270b083c
+ 0xfffffff0270afffc: b.ne 0xfffffff0270b10cc
  0xfffffff0270af9a0: cmp w8, #0x4
- 0xfffffff0270af9a4: b.ne 0xfffffff0270b083c
+ 0xfffffff0270b0054: b.ne 0xfffffff0270b10cc
  0xfffffff0270af9d4: cmp w8, #0x4
- 0xfffffff0270af9d8: b.ne 0xfffffff0270b083c
+ 0xfffffff0270b0088: b.ne 0xfffffff0270b10cc
  0xfffffff0270af9f4: adrp x9, 0xfffffff027092000
+ 0xfffffff0270b00a8: ldr x9, [x9, #0x1e8]
+ 0xfffffff0270b00ac: strb w8, [x9, #0x80]
+ 0xfffffff0270b00b0: str xzr, [sp, #0x80]
+ 0xfffffff0270b00b4: str wzr, [sp, #0x60]
+ 0xfffffff0270b00b8: ldp x4, x5, [x19]
+ 0xfffffff0270b00bc: adrp x21, 0xfffffff027005000
+ 0xfffffff0270b00c0: add x21, x21, #0xcc6
+ 0xfffffff0270b00c4: add x2, sp, #0x80
+ 0xfffffff0270b00c8: add x3, sp, #0x60
+ 0xfffffff0270b00cc: mov x0, x20
+ 0xfffffff0270b00d0: mov x1, x21
+ 0xfffffff0270b00d4: bl 0xfffffff0270b1aa0
+ 0xfffffff0270b00d8: cmp w0, #0x1
+ 0xfffffff0270b00dc: b.ne 0xfffffff0270b0278
+ 0xfffffff0270b00e0: ldr w8, [sp, #0x60]
+ 0xfffffff0270b00e4: cmp w8, #0x4
+ 0xfffffff0270b00e8: b.ne 0xfffffff0270b10cc
+ 0xfffffff0270b00ec: ldr x8, [sp, #0x80]
+ 0xfffffff0270b00f0: cbz x8, 0xfffffff0270b0278
+ 0xfffffff0270b00f4: str xzr, [sp, #0x80]
+ 0xfffffff0270b00f8: str wzr, [sp, #0x60]
+ 0xfffffff0270b00fc: ldp x4, x5, [x19]
+ 0xfffffff0270b0100: add x2, sp, #0x80
+ 0xfffffff0270b0104: add x3, sp, #0x60
+ 0xfffffff0270b0108: mov x0, x20
+ 0xfffffff0270b010c: mov x1, x21
+ 0xfffffff0270b0110: bl 0xfffffff0270b1aa0
+ 0xfffffff0270b0114: ldr w8, [sp, #0x60]
+ 0xfffffff0270b0118: cmp w8, #0x4
+ 0xfffffff0270b011c: b.ne 0xfffffff0270b10cc
+ 0xfffffff0270b0120: ldr x8, [sp, #0x80]
+ 0xfffffff0270b0124: ldr w8, [x8]
+ 0xfffffff0270b0128: cmp w8, #0x0
+ 0xfffffff0270b012c: cset w9, ne
+ 0xfffffff0270b0130: adrp x10, 0xfffffff027092000
+ 0xfffffff0270b0134: ldr x22, [x10, #0x1e8]
+ 0xfffffff0270b0138: strb w9, [x22, #0x81]
+ 0xfffffff0270b013c: cbz w8, 0xfffffff0270b0284
+ 0xfffffff0270b0140: str xzr, [sp, #0x80]
+ 0xfffffff0270b0144: str wzr, [sp, #0x60]
+ 0xfffffff0270b0148: ldp x4, x5, [x19]
+ 0xfffffff0270b014c: adrp x21, 0xfffffff027005000
+ 0xfffffff0270b0150: add x21, x21, #0xce0
+ 0xfffffff0270b0154: add x2, sp, #0x80
+ 0xfffffff0270b0158: add x3, sp, #0x60
+ 0xfffffff0270b015c: mov x0, x20
+ 0xfffffff0270b0160: mov x1, x21
+ 0xfffffff0270b0164: bl 0xfffffff0270b1aa0
+ 0xfffffff0270b0168: cmp w0, #0x1
+ 0xfffffff0270b016c: b.ne 0xfffffff0270b1394
+ 0xfffffff0270b0170: ldr w8, [sp, #0x60]
+ 0xfffffff0270b0174: cmp w8, #0x8
+ 0xfffffff0270b0178: b.ne 0xfffffff0270b10c4
+ 0xfffffff0270b017c: ldr x8, [sp, #0x80]
+ 0xfffffff0270b0180: cbz x8, 0xfffffff0270b1394
+ 0xfffffff0270b0184: str xzr, [sp, #0x80]
+ 0xfffffff0270b0188: str wzr, [sp, #0x60]
+ 0xfffffff0270b018c: ldp x4, x5, [x19]
+ 0xfffffff0270b0190: add x2, sp, #0x80
+ 0xfffffff0270b0194: add x3, sp, #0x60
+ 0xfffffff0270b0198: mov x0, x20
+ 0xfffffff0270b019c: mov x1, x21
+ 0xfffffff0270b01a0: bl 0xfffffff0270b1aa0
+ 0xfffffff0270b01a4: ldr w8, [sp, #0x60]
+ 0xfffffff0270b01a8: cmp w8, #0x8
+ 0xfffffff0270b01ac: b.ne 0xfffffff0270b10c4
+ 0xfffffff0270b01b0: ldr x8, [sp, #0x80]
+ 0xfffffff0270b01b4: ldr x21, [x8]
+ 0xfffffff0270b01b8: cbz x21, 0xfffffff0270b1394
+ 0xfffffff0270b01bc: tst x21, #0x7
+ 0xfffffff0270b01c0: b.ne 0xfffffff0270b12e8
+ 0xfffffff0270b01c4: and x0, x21, #0xffffffffffffc000
+ 0xfffffff0270b01c8: mov w1, #0x1
+ 0xfffffff0270b01cc: mov w2, #0x0
+ 0xfffffff0270b01d0: bl 0xfffffff0270d7cf4
+ 0xfffffff0270b01d4: and x8, x21, #0x3ff8
+ 0xfffffff0270b01d8: add x8, x8, x0
+ 0xfffffff0270b01dc: adrp x9, 0xfffffff027092000
+ 0xfffffff0270b01e0: ldr x9, [x9, #0x1e8]
+ 0xfffffff0270b01e4: str x8, [x9, #0x88]
+ 0xfffffff0270b01e8: str xzr, [sp, #0x80]
+ 0xfffffff0270b01ec: str wzr, [sp, #0x60]
+ 0xfffffff0270b01f0: ldp x4, x5, [x19]
+ 0xfffffff0270b01f4: adrp x21, 0xfffffff027005000
+ 0xfffffff0270b01f8: add x21, x21, #0xd8b
+ 0xfffffff0270b01fc: add x2, sp, #0x80
+ 0xfffffff0270b0200: add x3, sp, #0x60
+ 0xfffffff0270b0204: mov x0, x20
+ 0xfffffff0270b0208: mov x1, x21
+ 0xfffffff0270b020c: bl 0xfffffff0270b1aa0
+ 0xfffffff0270b0210: cmp w0, #0x1
+ 0xfffffff0270b0214: b.ne 0xfffffff0270b13ac
+ 0xfffffff0270b0218: ldr w8, [sp, #0x60]
+ 0xfffffff0270b021c: cmp w8, #0x4
+ 0xfffffff0270b0220: b.ne 0xfffffff0270b10cc
+ 0xfffffff0270b0224: ldr x8, [sp, #0x80]
+ 0xfffffff0270b0228: cbz x8, 0xfffffff0270b13ac
+ 0xfffffff0270b022c: str xzr, [sp, #0x80]
+ 0xfffffff0270b0230: str wzr, [sp, #0x60]
+ 0xfffffff0270b0234: ldp x4, x5, [x19]
+ 0xfffffff0270b0238: add x2, sp, #0x80
+ 0xfffffff0270b023c: add x3, sp, #0x60
+ 0xfffffff0270b0240: mov x0, x20
+ 0xfffffff0270b0244: mov x1, x21
+ 0xfffffff0270b0248: bl 0xfffffff0270b1aa0
+ 0xfffffff0270b024c: ldr w8, [sp, #0x60]
+ 0xfffffff0270b0250: cmp w8, #0x4
+ 0xfffffff0270b0254: b.ne 0xfffffff0270b10cc
+ 0xfffffff0270b0258: ldr x8, [sp, #0x80]
+ 0xfffffff0270b025c: ldr w8, [x8]
+ 0xfffffff0270b0260: cmp w8, #0x40
+ 0xfffffff0270b0264: b.hs 0xfffffff0270b13b0
+ 0xfffffff0270b0268: adrp x9, 0xfffffff027092000
  ... (120 changed ops total, truncated)
```
##### `0xfffffff0270abab8` → `0xfffffff0270abad4` (268 → 373 instrs — refs: 'uat_dekkerlock_lock', '%s: UAT Dekker lock acquisition timed out after %llu ns (spu', 'uat_dekker_gate_lock')
```diff
  0xfffffff0270abae0: cmp w20, #0x40
- 0xfffffff0270abae4: b.hs 0xfffffff0270abcf4
+ 0xfffffff0270abb00: b.hs 0xfffffff0270abe9c
  0xfffffff0270abaf8: ldr x8, [x21, #0x1e8]
- 0xfffffff0270abafc: ldr x8, [x8, #0x138]
+ 0xfffffff0270abb18: ldr x8, [x8, #0x148]
  0xfffffff0270abb0c: ldr w8, [x8, x9]
- 0xfffffff0270abb10: cbnz w8, 0xfffffff0270abdb0
+ 0xfffffff0270abb2c: cbnz w8, 0xfffffff0270abf58
  0xfffffff0270abb14: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270abb18: cbz x8, 0xfffffff0270abd40
+ 0xfffffff0270abb34: cbz x8, 0xfffffff0270abee8
  0xfffffff0270abb4c: cmp w10, #0x0
- 0xfffffff0270abb50: b.ne 0xfffffff0270abe88
+ 0xfffffff0270abb6c: b.ne 0xfffffff0270ac048
  0xfffffff0270abb5c: ldrb w10, [x9]
- 0xfffffff0270abb60: tbz w10, #0x0, 0xfffffff0270abd4c
+ 0xfffffff0270abb7c: tbz w10, #0x0, 0xfffffff0270abef4
  0xfffffff0270abb64: ldr x10, [x9, #0x8]
- 0xfffffff0270abb68: tbz w10, #0x0, 0xfffffff0270abd4c
+ 0xfffffff0270abb84: tbz w10, #0x0, 0xfffffff0270abef4
  0xfffffff0270abba4: tbz w9, #0x0, 0xfffffff0270abbbc
- 0xfffffff0270abba8: add x8, x8, #0x82
+ 0xfffffff0270abbc4: add x8, x8, #0x92
  0xfffffff0270abbd8: tst w9, w10
- 0xfffffff0270abbdc: b.eq 0xfffffff0270abe04
+ 0xfffffff0270abbf8: b.eq 0xfffffff0270abfac
  0xfffffff0270abbe0: ldr x9, [x21, #0x1e8]
- 0xfffffff0270abbe4: ldrb w9, [x9, #0x1a0]
+ 0xfffffff0270abc00: ldrb w9, [x9, #0x1b0]
  0xfffffff0270abc08: cmp w8, #0x40
- 0xfffffff0270abc0c: b.hs 0xfffffff0270abe6c
+ 0xfffffff0270abc28: b.hs 0xfffffff0270ac014
  0xfffffff0270abc18: dsb oshnxs
- 0xfffffff0270abc1c: ldr x8, [x21, #0x1e8]
- 0xfffffff0270abc20: ldrb w9, [x8, #0x80]
- 0xfffffff0270abc24: tbz w9, #0x0, 0xfffffff0270abc40
- 0xfffffff0270abc28: add x8, x8, #0x82
+ 0xfffffff0270abc38: ldr x9, [x21, #0x1e8]
+ 0xfffffff0270abc3c: ldrb w8, [x9, #0x81]
+ 0xfffffff0270abc40: tbz w8, #0x0, 0xfffffff0270abd94
+ 0xfffffff0270abc44: ldr x9, [x9, #0x148]
+ 0xfffffff0270abc48: mrs x8, DAIF
+ 0xfffffff0270abc4c: mvn w10, w8
+ 0xfffffff0270abc50: tst x10, #0x1c0
+ 0xfffffff0270abc54: b.eq 0xfffffff0270abc5c
+ 0xfffffff0270abc58: msr DAIFSet, #0x7
+ 0xfffffff0270abc5c: dsb sy
+ 0xfffffff0270abc60: mrs x11, CNTVCTSS_EL0
+ 0xfffffff0270abc64: mrs x10, CNTFRQ_EL0
+ 0xfffffff0270abc68: and x12, x10, #0xfffffff8
+ 0xfffffff0270abc6c: mov x10, #0x2197
+ 0xfffffff0270abc70: movk x10, #0x758e, lsl #16
+ 0xfffffff0270abc74: movk x10, #0x1b71, lsl #32
+ 0xfffffff0270abc78: movk x10, #0xd, lsl #48
+ 0xfffffff0270abc7c: umulh x12, x12, x10
+ 0xfffffff0270abc80: add x11, x12, x11
+ 0xfffffff0270abc84: mov w12, #0x1
+ 0xfffffff0270abc88: b 0xfffffff0270abc9c
+ 0xfffffff0270abc8c: dsb sy
+ 0xfffffff0270abc90: mrs x13, CNTVCTSS_EL0
+ 0xfffffff0270abc94: subs x13, x13, x11
+ 0xfffffff0270abc98: b.hi 0xfffffff0270abe68
+ 0xfffffff0270abc9c: ldr x13, [x21, #0x1e8]
+ 0xfffffff0270abca0: ldrb w14, [x13, #0x91]!
+ 0xfffffff0270abca4: tbnz w14, #0x0, 0xfffffff0270abc8c
+ 0xfffffff0270abca8: mov w14, #0x0
+ 0xfffffff0270abcac: casab w14, w12, [x13]
+ 0xfffffff0270abcb0: cmp w14, #0x0
+ 0xfffffff0270abcb4: b.ne 0xfffffff0270abc8c
+ 0xfffffff0270abcb8: mov w12, #0x1
+ 0xfffffff0270abcbc: strb w12, [x9, #0x10]
+ 0xfffffff0270abcc0: dmb sy
+ 0xfffffff0270abcc4: b 0xfffffff0270abce0
+ 0xfffffff0270abcc8: strb w12, [x9, #0x10]
+ 0xfffffff0270abccc: dmb sy
+ 0xfffffff0270abcd0: dsb sy
+ 0xfffffff0270abcd4: mrs x13, CNTVCTSS_EL0
+ 0xfffffff0270abcd8: subs x13, x13, x11
+ 0xfffffff0270abcdc: b.hi 0xfffffff0270abd14
+ 0xfffffff0270abce0: ldrb w13, [x9, #0x11]
+ 0xfffffff0270abce4: tbz w13, #0x0, 0xfffffff0270abd48
+ 0xfffffff0270abce8: ldr w13, [x9, #0x14]
+ 0xfffffff0270abcec: cmp w13, #0x1
+ 0xfffffff0270abcf0: b.ne 0xfffffff0270abcd0
+ 0xfffffff0270abcf4: strb wzr, [x9, #0x10]
+ 0xfffffff0270abcf8: ldr w13, [x9, #0x14]
+ 0xfffffff0270abcfc: cmp w13, #0x1
+ 0xfffffff0270abd00: b.ne 0xfffffff0270abcc8
+ 0xfffffff0270abd04: dsb sy
+ 0xfffffff0270abd08: mrs x13, CNTVCTSS_EL0
+ 0xfffffff0270abd0c: subs x13, x13, x11
+ 0xfffffff0270abd10: b.ls 0xfffffff0270abcf8
+ 0xfffffff0270abd14: mrs x8, CNTFRQ_EL0
+ 0xfffffff0270abd18: and x8, x8, #0xfffffff8
+ 0xfffffff0270abd1c: umulh x8, x8, x10
+ 0xfffffff0270abd20: add x8, x13, x8
+ 0xfffffff0270abd24: mov w9, #0xd40
+ 0xfffffff0270abd28: movk w9, #0x3, lsl #16
+ 0xfffffff0270abd2c: adrp x10, 0xfffffff027005000
+ 0xfffffff0270abd30: add x10, x10, #0xbb8
+ 0xfffffff0270abd34: stp x10, x9, [sp]
+ 0xfffffff0270abd38: str x8, [sp, #0x10]
+ 0xfffffff0270abd3c: adrp x0, 0xfffffff027005000
+ 0xfffffff0270abd40: add x0, x0, #0xb69
+ 0xfffffff0270abd44: bl 0xfffffff0270f8abc
+ 0xfffffff0270abd48: dmb sy
+ 0xfffffff0270abd4c: ldrb w10, [x9, #0x648]
+ 0xfffffff0270abd50: tbz w10, #0x0, 0xfffffff0270abd6c
+ 0xfffffff0270abd54: ldr x10, [x21, #0x1e8]
+ 0xfffffff0270abd58: ldr x11, [x10, #0x88]
+ 0xfffffff0270abd5c: ldr x11, [x11]
+ 0xfffffff0270abd60: ldrb w10, [x10, #0x90]
+ 0xfffffff0270abd64: lsr x10, x11, x10
+ 0xfffffff0270abd68: tbnz w10, #0x0, 0xfffffff0270ac030
+ 0xfffffff0270abd6c: dmb sy
+ 0xfffffff0270abd70: mov w10, #0x1
+ 0xfffffff0270abd74: str w10, [x9, #0x14]
+ 0xfffffff0270abd78: strb wzr, [x9, #0x10]
+ 0xfffffff0270abd7c: ldr x9, [x21, #0x1e8]
+ 0xfffffff0270abd80: stlurb wzr, [x9, #0x91]
+ 0xfffffff0270abd84: cmp x8, #0x1c0
+ 0xfffffff0270abd88: b.eq 0xfffffff0270abd94
+ 0xfffffff0270abd8c: msr DAIF, x8
+ 0xfffffff0270abd90: ldr x9, [x21, #0x1e8]
+ 0xfffffff0270abd94: ldrb w8, [x9, #0x80]
+ 0xfffffff0270abd98: tbz w8, #0x0, 0xfffffff0270abdb4
+ 0xfffffff0270abd9c: add x8, x9, #0x92
  ... (101 changed ops total, truncated)
```
##### `0xfffffff0270ac48c` → `0xfffffff0270ac64c` (211 → 317 instrs — refs: 'uat_dekkerlock_lock', '%s: UAT Dekker lock acquisition timed out after %llu ns (spu', 'uat_dekker_gate_lock')
```diff
  0xfffffff0270ac4c4: cmp w8, #0x1
- 0xfffffff0270ac4c8: b.ne 0xfffffff0270ac610
+ 0xfffffff0270ac688: b.ne 0xfffffff0270ac92c
  0xfffffff0270ac4e8: bl 0xfffffff0270ac7d8
- 0xfffffff0270ac4ec: tbnz w0, #0x0, 0xfffffff0270ac68c
+ 0xfffffff0270ac6ac: tbnz w0, #0x0, 0xfffffff0270ac9a8
  0xfffffff0270ac500: ldr x9, [x9, #0x1e8]
- 0xfffffff0270ac504: ldr x9, [x9, #0x1b8]
+ 0xfffffff0270ac6c4: ldr x9, [x9, #0x1c8]
  0xfffffff0270ac508: cmp x8, x9
- 0xfffffff0270ac50c: b.eq 0xfffffff0270ac68c
+ 0xfffffff0270ac6cc: b.eq 0xfffffff0270ac9a8
  0xfffffff0270ac55c: ldr x8, [x8, #0x180]
- 0xfffffff0270ac560: cbz x8, 0xfffffff0270ac718
+ 0xfffffff0270ac720: cbz x8, 0xfffffff0270aca68
  0xfffffff0270ac570: ldapr x10, [x9]
- 0xfffffff0270ac574: tbz w10, #0xb, 0xfffffff0270ac730
+ 0xfffffff0270ac734: tbz w10, #0xb, 0xfffffff0270aca80
  0xfffffff0270ac5e8: dsb oshnxs
+ 0xfffffff0270ac7ac: adrp x8, 0xfffffff027092000
+ 0xfffffff0270ac7b0: ldr x9, [x8, #0x1e8]
+ 0xfffffff0270ac7b4: ldrb w10, [x9, #0x81]
+ 0xfffffff0270ac7b8: tbz w10, #0x0, 0xfffffff0270ac908
+ 0xfffffff0270ac7bc: ldr x10, [x9, #0x148]
+ 0xfffffff0270ac7c0: mrs x9, DAIF
+ 0xfffffff0270ac7c4: mvn w11, w9
+ 0xfffffff0270ac7c8: tst x11, #0x1c0
+ 0xfffffff0270ac7cc: b.eq 0xfffffff0270ac7d4
+ 0xfffffff0270ac7d0: msr DAIFSet, #0x7
+ 0xfffffff0270ac7d4: dsb sy
+ 0xfffffff0270ac7d8: mrs x12, CNTVCTSS_EL0
+ 0xfffffff0270ac7dc: mrs x11, CNTFRQ_EL0
+ 0xfffffff0270ac7e0: and x13, x11, #0xfffffff8
+ 0xfffffff0270ac7e4: mov x11, #0x2197
+ 0xfffffff0270ac7e8: movk x11, #0x758e, lsl #16
+ 0xfffffff0270ac7ec: movk x11, #0x1b71, lsl #32
+ 0xfffffff0270ac7f0: movk x11, #0xd, lsl #48
+ 0xfffffff0270ac7f4: umulh x13, x13, x11
+ 0xfffffff0270ac7f8: add x12, x13, x12
+ 0xfffffff0270ac7fc: mov w13, #0x1
+ 0xfffffff0270ac800: b 0xfffffff0270ac814
+ 0xfffffff0270ac804: dsb sy
+ 0xfffffff0270ac808: mrs x14, CNTVCTSS_EL0
+ 0xfffffff0270ac80c: subs x14, x14, x12
+ 0xfffffff0270ac810: b.hi 0xfffffff0270aca10
+ 0xfffffff0270ac814: ldr x14, [x8, #0x1e8]
+ 0xfffffff0270ac818: ldrb w15, [x14, #0x91]!
+ 0xfffffff0270ac81c: tbnz w15, #0x0, 0xfffffff0270ac804
+ 0xfffffff0270ac820: mov w15, #0x0
+ 0xfffffff0270ac824: casab w15, w13, [x14]
+ 0xfffffff0270ac828: cmp w15, #0x0
+ 0xfffffff0270ac82c: b.ne 0xfffffff0270ac804
+ 0xfffffff0270ac830: mov w13, #0x1
+ 0xfffffff0270ac834: strb w13, [x10, #0x10]
+ 0xfffffff0270ac838: dmb sy
+ 0xfffffff0270ac83c: b 0xfffffff0270ac858
+ 0xfffffff0270ac840: strb w13, [x10, #0x10]
+ 0xfffffff0270ac844: dmb sy
+ 0xfffffff0270ac848: dsb sy
+ 0xfffffff0270ac84c: mrs x14, CNTVCTSS_EL0
+ 0xfffffff0270ac850: subs x14, x14, x12
+ 0xfffffff0270ac854: b.hi 0xfffffff0270ac88c
+ 0xfffffff0270ac858: ldrb w14, [x10, #0x11]
+ 0xfffffff0270ac85c: tbz w14, #0x0, 0xfffffff0270ac8c0
+ 0xfffffff0270ac860: ldr w14, [x10, #0x14]
+ 0xfffffff0270ac864: cmp w14, #0x1
+ 0xfffffff0270ac868: b.ne 0xfffffff0270ac848
+ 0xfffffff0270ac86c: strb wzr, [x10, #0x10]
+ 0xfffffff0270ac870: ldr w14, [x10, #0x14]
+ 0xfffffff0270ac874: cmp w14, #0x1
+ 0xfffffff0270ac878: b.ne 0xfffffff0270ac840
+ 0xfffffff0270ac87c: dsb sy
+ 0xfffffff0270ac880: mrs x14, CNTVCTSS_EL0
+ 0xfffffff0270ac884: subs x14, x14, x12
+ 0xfffffff0270ac888: b.ls 0xfffffff0270ac870
+ 0xfffffff0270ac88c: mrs x8, CNTFRQ_EL0
+ 0xfffffff0270ac890: and x8, x8, #0xfffffff8
+ 0xfffffff0270ac894: umulh x8, x8, x11
+ 0xfffffff0270ac898: add x8, x14, x8
+ 0xfffffff0270ac89c: mov w9, #0xd40
+ 0xfffffff0270ac8a0: movk w9, #0x3, lsl #16
+ 0xfffffff0270ac8a4: adrp x10, 0xfffffff027005000
+ 0xfffffff0270ac8a8: add x10, x10, #0xbb8
+ 0xfffffff0270ac8ac: stp x10, x9, [sp]
+ 0xfffffff0270ac8b0: str x8, [sp, #0x10]
+ 0xfffffff0270ac8b4: adrp x0, 0xfffffff027005000
+ 0xfffffff0270ac8b8: add x0, x0, #0xb69
+ 0xfffffff0270ac8bc: bl 0xfffffff0270f8abc
+ 0xfffffff0270ac8c0: dmb sy
+ 0xfffffff0270ac8c4: ldrb w11, [x10, #0x648]
+ 0xfffffff0270ac8c8: tbz w11, #0x0, 0xfffffff0270ac8e4
+ 0xfffffff0270ac8cc: ldr x11, [x8, #0x1e8]
+ 0xfffffff0270ac8d0: ldr x12, [x11, #0x88]
+ 0xfffffff0270ac8d4: ldr x12, [x12]
+ 0xfffffff0270ac8d8: ldrb w11, [x11, #0x90]
+ 0xfffffff0270ac8dc: lsr x11, x12, x11
+ 0xfffffff0270ac8e0: tbnz w11, #0x0, 0xfffffff0270acb28
+ 0xfffffff0270ac8e4: dmb sy
+ 0xfffffff0270ac8e8: mov w11, #0x1
+ 0xfffffff0270ac8ec: str w11, [x10, #0x14]
+ 0xfffffff0270ac8f0: strb wzr, [x10, #0x10]
+ 0xfffffff0270ac8f4: ldr x8, [x8, #0x1e8]
+ 0xfffffff0270ac8f8: stlurb wzr, [x8, #0x91]
+ 0xfffffff0270ac8fc: cmp x9, #0x1c0
+ 0xfffffff0270ac900: b.eq 0xfffffff0270ac908
+ 0xfffffff0270ac904: msr DAIF, x9
  ... (93 changed ops total, truncated)
```
##### `0xfffffff0270ae8bc` → `0xfffffff0270aedc8` (191 → 296 instrs — refs: 'uat_dekkerlock_lock', '%s: UAT Dekker lock acquisition timed out after %llu ns (spu', 'uat_dekker_gate_lock')
```diff
  0xfffffff0270ae910: cmp w8, #0xfd
- 0xfffffff0270ae914: b.ls 0xfffffff0270aeb78
+ 0xfffffff0270aee20: b.ls 0xfffffff0270af228
  0xfffffff0270ae924: ldr x8, [x23, #0x1e8]
- 0xfffffff0270ae928: ldrb w8, [x8, #0x1a1]
+ 0xfffffff0270aee34: ldrb w8, [x8, #0x1b1]
  0xfffffff0270ae944: tst w11, w10
- 0xfffffff0270ae948: b.eq 0xfffffff0270aea4c
+ 0xfffffff0270aee54: b.eq 0xfffffff0270af0e4
  0xfffffff0270ae974: tst x9, #0x3
- 0xfffffff0270ae978: b.ne 0xfffffff0270aea68
+ 0xfffffff0270aee84: b.ne 0xfffffff0270af100
  0xfffffff0270ae9a8: dsb oshnxs
+ 0xfffffff0270aeeb8: ldr x9, [x23, #0x1e8]
+ 0xfffffff0270aeebc: ldrb w8, [x9, #0x81]
+ 0xfffffff0270aeec0: tbz w8, #0x0, 0xfffffff0270af014
+ 0xfffffff0270aeec4: ldr x9, [x9, #0x148]
+ 0xfffffff0270aeec8: mrs x8, DAIF
+ 0xfffffff0270aeecc: mvn w10, w8
+ 0xfffffff0270aeed0: tst x10, #0x1c0
+ 0xfffffff0270aeed4: b.eq 0xfffffff0270aeedc
+ 0xfffffff0270aeed8: msr DAIFSet, #0x7
+ 0xfffffff0270aeedc: dsb sy
+ 0xfffffff0270aeee0: mrs x11, CNTVCTSS_EL0
+ 0xfffffff0270aeee4: mrs x10, CNTFRQ_EL0
+ 0xfffffff0270aeee8: and x12, x10, #0xfffffff8
+ 0xfffffff0270aeeec: mov x10, #0x2197
+ 0xfffffff0270aeef0: movk x10, #0x758e, lsl #16
+ 0xfffffff0270aeef4: movk x10, #0x1b71, lsl #32
+ 0xfffffff0270aeef8: movk x10, #0xd, lsl #48
+ 0xfffffff0270aeefc: umulh x12, x12, x10
+ 0xfffffff0270aef00: add x11, x12, x11
+ 0xfffffff0270aef04: mov w12, #0x1
+ 0xfffffff0270aef08: b 0xfffffff0270aef1c
+ 0xfffffff0270aef0c: dsb sy
+ 0xfffffff0270aef10: mrs x13, CNTVCTSS_EL0
+ 0xfffffff0270aef14: subs x13, x13, x11
+ 0xfffffff0270aef18: b.hi 0xfffffff0270af0b0
+ 0xfffffff0270aef1c: ldr x13, [x23, #0x1e8]
+ 0xfffffff0270aef20: ldrb w14, [x13, #0x91]!
+ 0xfffffff0270aef24: tbnz w14, #0x0, 0xfffffff0270aef0c
+ 0xfffffff0270aef28: mov w14, #0x0
+ 0xfffffff0270aef2c: casab w14, w12, [x13]
+ 0xfffffff0270aef30: cmp w14, #0x0
+ 0xfffffff0270aef34: b.ne 0xfffffff0270aef0c
+ 0xfffffff0270aef38: mov w12, #0x1
+ 0xfffffff0270aef3c: strb w12, [x9, #0x10]
+ 0xfffffff0270aef40: dmb sy
+ 0xfffffff0270aef44: b 0xfffffff0270aef60
+ 0xfffffff0270aef48: strb w12, [x9, #0x10]
+ 0xfffffff0270aef4c: dmb sy
+ 0xfffffff0270aef50: dsb sy
+ 0xfffffff0270aef54: mrs x13, CNTVCTSS_EL0
+ 0xfffffff0270aef58: subs x13, x13, x11
+ 0xfffffff0270aef5c: b.hi 0xfffffff0270aef94
+ 0xfffffff0270aef60: ldrb w13, [x9, #0x11]
+ 0xfffffff0270aef64: tbz w13, #0x0, 0xfffffff0270aefc8
+ 0xfffffff0270aef68: ldr w13, [x9, #0x14]
+ 0xfffffff0270aef6c: cmp w13, #0x1
+ 0xfffffff0270aef70: b.ne 0xfffffff0270aef50
+ 0xfffffff0270aef74: strb wzr, [x9, #0x10]
+ 0xfffffff0270aef78: ldr w13, [x9, #0x14]
+ 0xfffffff0270aef7c: cmp w13, #0x1
+ 0xfffffff0270aef80: b.ne 0xfffffff0270aef48
+ 0xfffffff0270aef84: dsb sy
+ 0xfffffff0270aef88: mrs x13, CNTVCTSS_EL0
+ 0xfffffff0270aef8c: subs x13, x13, x11
+ 0xfffffff0270aef90: b.ls 0xfffffff0270aef78
+ 0xfffffff0270aef94: mrs x8, CNTFRQ_EL0
+ 0xfffffff0270aef98: and x8, x8, #0xfffffff8
+ 0xfffffff0270aef9c: umulh x8, x8, x10
+ 0xfffffff0270aefa0: add x8, x13, x8
+ 0xfffffff0270aefa4: mov w9, #0xd40
+ 0xfffffff0270aefa8: movk w9, #0x3, lsl #16
+ 0xfffffff0270aefac: adrp x10, 0xfffffff027005000
+ 0xfffffff0270aefb0: add x10, x10, #0xbb8
+ 0xfffffff0270aefb4: stp x10, x9, [sp]
+ 0xfffffff0270aefb8: str x8, [sp, #0x10]
+ 0xfffffff0270aefbc: adrp x0, 0xfffffff027005000
+ 0xfffffff0270aefc0: add x0, x0, #0xb69
+ 0xfffffff0270aefc4: bl 0xfffffff0270f8abc
+ 0xfffffff0270aefc8: dmb sy
+ 0xfffffff0270aefcc: ldrb w10, [x9, #0x648]
+ 0xfffffff0270aefd0: tbz w10, #0x0, 0xfffffff0270aefec
+ 0xfffffff0270aefd4: ldr x10, [x23, #0x1e8]
+ 0xfffffff0270aefd8: ldr x11, [x10, #0x88]
+ 0xfffffff0270aefdc: ldr x11, [x11]
+ 0xfffffff0270aefe0: ldrb w10, [x10, #0x90]
+ 0xfffffff0270aefe4: lsr x10, x11, x10
+ 0xfffffff0270aefe8: tbnz w10, #0x0, 0xfffffff0270af210
+ 0xfffffff0270aefec: dmb sy
+ 0xfffffff0270aeff0: mov w10, #0x1
+ 0xfffffff0270aeff4: str w10, [x9, #0x14]
+ 0xfffffff0270aeff8: strb wzr, [x9, #0x10]
+ 0xfffffff0270aeffc: ldr x9, [x23, #0x1e8]
+ 0xfffffff0270af000: stlurb wzr, [x9, #0x91]
+ 0xfffffff0270af004: cmp x8, #0x1c0
+ 0xfffffff0270af008: b.eq 0xfffffff0270af014
+ 0xfffffff0270af00c: msr DAIF, x8
+ 0xfffffff0270af010: ldr x9, [x23, #0x1e8]
  ... (91 changed ops total, truncated)
```
##### `0xfffffff0270bca8c` → `0xfffffff0270bd7fc` (197 → 128 instrs — refs: 'nvme_instance->allowed_functions', 'call', 'nvme.c')
```diff
  0xfffffff0270bca9c: add x29, sp, #0x60
- 0xfffffff0270bcaa0: adrp x20, 0xfffffff027090000
- 0xfffffff0270bcaa4: ldr x9, [x20, #0x650]
- 0xfffffff0270bcaa8: ldr w8, [x9, #0x14]
- 0xfffffff0270bcaac: tbz w8, #0x7, 0xfffffff0270bcbbc
+ 0xfffffff0270bd810: adrp x19, 0xfffffff027090000
+ 0xfffffff0270bd814: ldr x9, [x19, #0x650]
+ 0xfffffff0270bd818: ldr w8, [x9, #0x1c]
+ 0xfffffff0270bd81c: tbz w8, #0x7, 0xfffffff0270bd8d0
  0xfffffff0270bcab0: mov w10, #0x0
- 0xfffffff0270bcab4: add x8, x9, #0xdbf
+ 0xfffffff0270bd824: add x8, x9, #0xdc7
  0xfffffff0270bcabc: casab w10, w9, [x8]
- 0xfffffff0270bcac0: ldr x8, [x20, #0x650]
+ 0xfffffff0270bd830: ldr x8, [x19, #0x650]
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
+ 0xfffffff0270bd838: b.ne 0xfffffff0270bd99c
+ 0xfffffff0270bd83c: ldr w9, [x8, #0x18]
+ 0xfffffff0270bd840: add w9, w9, #0x1
+ 0xfffffff0270bd844: ubfiz x2, x9, #4, #32
+ 0xfffffff0270bd848: add x1, x8, #0xdb8
  ... (33 changed ops total, truncated)
```
##### `0xfffffff0270f0924` → `0xfffffff0270f1c84` (325 → 320 instrs — refs: 'surt_index', 'sptm_validation.h', 'validate_surt_index')
```diff
  0xfffffff0270f095c: cmp w8, #0xf
- 0xfffffff0270f0960: b.hs 0xfffffff0270f0bb8
+ 0xfffffff0270f1cc0: b.hs 0xfffffff0270f1eb0
  0xfffffff0270f0990: ldapr x9, [x9]
- 0xfffffff0270f0994: tbz w9, #0x8, 0xfffffff0270f0bf4
+ 0xfffffff0270f1cf4: tbz w9, #0x8, 0xfffffff0270f1eec
  0xfffffff0270f0a24: cmp w9, #0x0
- 0xfffffff0270f0a28: b.ne 0xfffffff0270f0c0c
+ 0xfffffff0270f1d88: b.ne 0xfffffff0270f1f04
  0xfffffff0270f0a2c: ldrb w9, [x24, #0x10]
- 0xfffffff0270f0a30: tbnz w9, #0x0, 0xfffffff0270f0c60
+ 0xfffffff0270f1d90: tbnz w9, #0x0, 0xfffffff0270f1f58
  0xfffffff0270f0a5c: cmp w9, #0x7
- 0xfffffff0270f0a60: b.ne 0xfffffff0270f0ca4
+ 0xfffffff0270f1dc0: b.ne 0xfffffff0270f1f9c
  0xfffffff0270f0a80: and x8, x22, #0xff
- 0xfffffff0270f0a84: cmp w9, #0x1
- 0xfffffff0270f0a88: b.hi 0xfffffff0270f0b64
- 0xfffffff0270f0a8c: cmp w8, #0x1
- 0xfffffff0270f0a90: b.ne 0xfffffff0270f0aa0
- 0xfffffff0270f0a94: adrp x9, 0xfffffff027092000
- 0xfffffff0270f0a98: ldrb w9, [x9, #0x218]
- 0xfffffff0270f0a9c: tbz w9, #0x0, 0xfffffff0270f0b64
+ 0xfffffff0270f1de4: cmp w9, #0x2
+ 0xfffffff0270f1de8: b.hs 0xfffffff0270f1fd4
  0xfffffff0270f0b60: retab
- 0xfffffff0270f0b64: mov w9, #0x3
- 0xfffffff0270f0b68: str x9, [sp, #0x40]
- 0xfffffff0270f0b6c: adrp x9, 0xfffffff027019000
- 0xfffffff0270f0b70: add x9, x9, #0x658
- 0xfffffff0270f0b74: adrp x10, 0xfffffff027019000
- 0xfffffff0270f0b78: add x10, x10, #0x652
- 0xfffffff0270f0b7c: stp xzr, x9, [sp, #0x30]
- 0xfffffff0270f0b80: stp x8, x10, [sp, #0x20]
- 0xfffffff0270f0b84: adrp x8, 0xfffffff027018000
- 0xfffffff0270f0b88: add x8, x8, #0x6e5
- 0xfffffff0270f0b8c: mov w9, #0xc3
- 0xfffffff0270f0b90: adrp x10, 0xfffffff027019000
- 0xfffffff0270f0b94: add x10, x10, #0x195
- 0xfffffff0270f0b98: stp x9, x8, [sp, #0x10]
- 0xfffffff0270f0b9c: adrp x8, 0xfffffff027019000
- 0xfffffff0270f0ba0: add x8, x8, #0x639
- 0xfffffff0270f0ba4: adrp x2, 0xfffffff027018000
- 0xfffffff0270f0ba8: add x2, x2, #0x8
- 0xfffffff0270f0bac: stp x8, x10, [sp]
- 0xfffffff0270f0bb0: mov w0, #0x2
- 0xfffffff0270f0bb4: bl 0xfffffff0270f77b0
  ... (33 changed ops total, truncated)
```
##### `0xfffffff0270bd2c4` → `0xfffffff0270bde08` (299 → 138 instrs — refs: 'nvme_instance->allowed_functions', 'call', 'nvme.c')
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
+ 0xfffffff0270bde0c: sub sp, sp, #0x60
+ 0xfffffff0270bde10: stp x29, x30, [sp, #0x50]
+ 0xfffffff0270bde14: add x29, sp, #0x50
+ 0xfffffff0270bde18: adrp x8, 0xfffffff027090000
+ 0xfffffff0270bde1c: ldr x10, [x8, #0x650]
+ 0xfffffff0270bde20: ldr w9, [x10, #0x1c]
+ 0xfffffff0270bde24: tbz w9, #0x5, 0xfffffff0270bdecc
+ 0xfffffff0270bde28: mov w9, #0x0
+ 0xfffffff0270bde2c: add x10, x10, #0xdc5
+ 0xfffffff0270bde30: mov w11, #0x1
+ 0xfffffff0270bde34: casab w9, w11, [x10]
+ 0xfffffff0270bde38: ldr x10, [x8, #0x650]
+ 0xfffffff0270bde3c: cmp w9, #0x0
+ 0xfffffff0270bde40: b.ne 0xfffffff0270bdf88
+ 0xfffffff0270bde44: ldr w9, [x10, #0x10]
+ 0xfffffff0270bde48: cmp w0, w9
+ 0xfffffff0270bde4c: b.hi 0xfffffff0270bdfe8
+ 0xfffffff0270bde50: cmp w1, w9
+ 0xfffffff0270bde54: b.hi 0xfffffff0270bdff0
+ 0xfffffff0270bde58: orr w9, w0, w1, lsl #16
+ 0xfffffff0270bde5c: ldr w11, [x10, #0xda8]
+ 0xfffffff0270bde60: cmn w11, #0x1
+ 0xfffffff0270bde64: ccmp w9, w11, #0x4, ne
+ 0xfffffff0270bde68: b.ne 0xfffffff0270bdf1c
+ 0xfffffff0270bde6c: str w9, [x10, #0xda8]
+ 0xfffffff0270bde70: stp w0, w1, [x10, #0x14]
+ 0xfffffff0270bde74: ldr x10, [x10, #0xd88]
+ 0xfffffff0270bde78: str w9, [x10, #0x1210]
  ... (29 changed ops total, truncated)
```
##### `0xfffffff0270dfd44` → `0xfffffff0270e0c38` (150 → 165 instrs — refs: 'cpu_page_tsd', '%s: Type (%s) class of FTE (%p) does not match the type clas', 'xnu_generic_retype_out')
```diff
  0xfffffff0270dfd6c: cmp w8, #0x3
- 0xfffffff0270dfd70: b.ne 0xfffffff0270dfde4
+ 0xfffffff0270e0c64: b.ne 0xfffffff0270e0cf4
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
+ 0xfffffff0270e0c6c: ldr w11, [x0, #0xc]
+ 0xfffffff0270e0c70: ldrb w10, [x0, #0x4]
+ 0xfffffff0270e0c74: ldrb w9, [x0, #0x5]
+ 0xfffffff0270e0c78: cmp w8, w9
+ 0xfffffff0270e0c7c: b.lt 0xfffffff0270e0d2c
+ 0xfffffff0270e0c80: and w12, w10, #0xfe
+ 0xfffffff0270e0c84: cmp w8, w9
+ 0xfffffff0270e0c88: csel w12, w12, w10, eq
+ 0xfffffff0270e0c8c: mov w10, w1
+ 0xfffffff0270e0c90: mov w13, #0x1
+ 0xfffffff0270e0c94: lsl x13, x13, x10
+ 0xfffffff0270e0c98: tst x10, #0x40
+ 0xfffffff0270e0c9c: csel x10, x13, xzr, ne
+ 0xfffffff0270e0ca0: csel x13, xzr, x13, ne
+ 0xfffffff0270e0ca4: mov x14, #0xc000
+ 0xfffffff0270e0ca8: movk x14, #0x201, lsl #16
+ 0xfffffff0270e0cac: movk x14, #0x400, lsl #32
+ 0xfffffff0270e0cb0: and x13, x13, x14
+ 0xfffffff0270e0cb4: and x10, x10, #0x8
+ 0xfffffff0270e0cb8: orr x13, x13, x10
+ 0xfffffff0270e0cbc: and w10, w12, #0xff
+ 0xfffffff0270e0cc0: tst w12, #0x3
+ 0xfffffff0270e0cc4: ccmp x13, #0x0, #0x4, eq
+ 0xfffffff0270e0cc8: cset w12, eq
+ 0xfffffff0270e0ccc: cbz w8, 0xfffffff0270e0cd4
+ 0xfffffff0270e0cd0: cbnz w12, 0xfffffff0270e0d4c
+ 0xfffffff0270e0cd4: cbnz w11, 0xfffffff0270e0d9c
+ 0xfffffff0270e0cd8: tbnz w10, #0x1, 0xfffffff0270e0de0
  ... (29 changed ops total, truncated)
```
##### `0xfffffff0270bc654` → `0xfffffff0270bd39c` (270 → 280 instrs — refs: 'addr', 'nvme_validation.h', 'validate_nvme_page')
```diff
  0xfffffff0270bc654: pacibsp
- 0xfffffff0270bc658: sub sp, sp, #0x90
- 0xfffffff0270bc65c: stp x24, x23, [sp, #0x50]
- 0xfffffff0270bc660: stp x22, x21, [sp, #0x60]
- 0xfffffff0270bc664: stp x20, x19, [sp, #0x70]
- 0xfffffff0270bc668: stp x29, x30, [sp, #0x80]
- 0xfffffff0270bc66c: add x29, sp, #0x80
+ 0xfffffff0270bd3a0: sub sp, sp, #0x80
+ 0xfffffff0270bd3a4: stp x22, x21, [sp, #0x50]
+ 0xfffffff0270bd3a8: stp x20, x19, [sp, #0x60]
+ 0xfffffff0270bd3ac: stp x29, x30, [sp, #0x70]
+ 0xfffffff0270bd3b0: add x29, sp, #0x70
  0xfffffff0270bc674: ldr x8, [x20, #0x650]
- 0xfffffff0270bc678: ldr w9, [x8, #0x14]
- 0xfffffff0270bc67c: tbz w9, #0x8, 0xfffffff0270bc884
- 0xfffffff0270bc680: ldrb w9, [x8, #0xff2]
- 0xfffffff0270bc684: tbz w9, #0x0, 0xfffffff0270bc8d4
+ 0xfffffff0270bd3bc: ldr w9, [x8, #0x1c]
+ 0xfffffff0270bd3c0: tbz w9, #0x8, 0xfffffff0270bd5c0
+ 0xfffffff0270bd3c4: ldrb w9, [x8, #0xffa]
+ 0xfffffff0270bd3c8: tbz w9, #0x0, 0xfffffff0270bd610
  0xfffffff0270bc688: mov w9, #0x0
- 0xfffffff0270bc68c: add x8, x8, #0xdc0
+ 0xfffffff0270bd3d0: add x8, x8, #0xdc8
  0xfffffff0270bc69c: cmp w9, #0x0
- 0xfffffff0270bc6a0: b.ne 0xfffffff0270bc998
+ 0xfffffff0270bd3e4: b.ne 0xfffffff0270bd708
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
+ 0xfffffff0270bd3ec: lsl w9, w9, #14
+ 0xfffffff0270bd3f0: cmp x1, x9
+ 0xfffffff0270bd3f4: b.ne 0xfffffff0270bd768
+ 0xfffffff0270bd3f8: mov x19, x0
+ 0xfffffff0270bd3fc: ldr x10, [x8, #0x1008]
+ 0xfffffff0270bd400: cmn x10, #0x1
+ 0xfffffff0270bd404: ccmp x19, x10, #0x4, ne
+ 0xfffffff0270bd408: b.ne 0xfffffff0270bd7a8
+ 0xfffffff0270bd40c: lsr x21, x9, #14
+ 0xfffffff0270bd410: cbz w9, 0xfffffff0270bd474
+ 0xfffffff0270bd414: ldr x11, [x8, #0xd70]
+ 0xfffffff0270bd418: adrp x12, 0xfffffff027092000
+ 0xfffffff0270bd41c: ldr x13, [x12, #0x1f8]
+ 0xfffffff0270bd420: and x14, x19, #0xfff
+ 0xfffffff0270bd424: and x15, x19, #0x3000
  ... (28 changed ops total, truncated)
```
##### `0xfffffff0270c6dc4` → `0xfffffff0270c79a4` (1632 → 1742 instrs — refs: 'state->power_state', 'dart_id', 't8110dart.c')
```diff
  0xfffffff0270c6dfc: cmp w0, w8
- 0xfffffff0270c6e00: b.eq 0xfffffff0270c85a4
+ 0xfffffff0270c79e0: b.eq 0xfffffff0270c9294
  0xfffffff0270c6e0c: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270c6e10: cbz x8, 0xfffffff0270c85e4
+ 0xfffffff0270c79f0: cbz x8, 0xfffffff0270c92d4
  0xfffffff0270c6e3c: cmp w10, #0x0
- 0xfffffff0270c6e40: b.ne 0xfffffff0270c86f0
+ 0xfffffff0270c7a20: b.ne 0xfffffff0270c9414
  0xfffffff0270c6e6c: add x9, x9, #0x20f
- 0xfffffff0270c6e70: mov w10, #0x17da
+ 0xfffffff0270c7a50: mov w10, #0x1827
  0xfffffff0270c6ea8: ldrb w8, [x19, #0xbfc]
- 0xfffffff0270c6eac: tbz w8, #0x0, 0xfffffff0270c7ee4
+ 0xfffffff0270c7a8c: tbz w8, #0x0, 0xfffffff0270c8bb8
  0xfffffff0270c6eb0: ldr w8, [x19, #0xbc8]
- 0xfffffff0270c6eb4: cbz w8, 0xfffffff0270c7074
+ 0xfffffff0270c7a94: cbz w8, 0xfffffff0270c7c3c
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
+ 0xfffffff0270c7aac: b 0xfffffff0270c7abc
  0xfffffff0270c6ef4: cmp x20, x8
- 0xfffffff0270c6ef8: b.hs 0xfffffff0270c7074
+ 0xfffffff0270c7ab8: b.hs 0xfffffff0270c7c3c
  0xfffffff0270c6f10: ldr x9, [x25]
- 0xfffffff0270c6f14: cbz x9, 0xfffffff0270c7058
+ 0xfffffff0270c7ad4: cbz x9, 0xfffffff0270c8ca8
  0xfffffff0270c7048: cmp x20, x8
- 0xfffffff0270c704c: b.hs 0xfffffff0270c810c
+ 0xfffffff0270c7c0c: b.hs 0xfffffff0270c8dfc
  0xfffffff0270c7050: ldr x8, [x25]
- 0xfffffff0270c7054: cbnz x8, 0xfffffff0270c6ed0
- 0xfffffff0270c7058: adrp x8, 0xfffffff02700e000
- 0xfffffff0270c705c: add x8, x8, #0xd0d
- 0xfffffff0270c7060: str x8, [sp, #0x20]
- 0xfffffff0270c7064: mov w8, #0x224
- 0xfffffff0270c7068: adrp x9, 0xfffffff02700e000
- 0xfffffff0270c706c: add x9, x9, #0xcc5
- 0xfffffff0270c7070: b 0xfffffff0270c8044
+ 0xfffffff0270c7c14: cbz x8, 0xfffffff0270c8ca8
+ 0xfffffff0270c7c18: ldr w8, [x8, #0x4]
+ 0xfffffff0270c7c1c: orr w3, w8, #0x1
+ 0xfffffff0270c7c20: mov x0, x19
+ 0xfffffff0270c7c24: mov x1, x20
+ 0xfffffff0270c7c28: mov w2, #0x4
+ 0xfffffff0270c7c2c: bl 0xfffffff0270c94dc
+ 0xfffffff0270c7c30: ldr w8, [x19, #0xbc8]
+ 0xfffffff0270c7c34: ldr x11, [sp, #0x88]
+ 0xfffffff0270c7c38: b 0xfffffff0270c7ab0
  ... (28 changed ops total, truncated)
```
##### `0xfffffff0270bd0a0` → `0xfffffff0270bdc1c` (137 → 123 instrs — refs: 'nvme_instance->allowed_functions', 'call', 'nvme.c')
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
+ 0xfffffff0270bdc20: sub sp, sp, #0x70
+ 0xfffffff0270bdc24: stp x20, x19, [sp, #0x50]
+ 0xfffffff0270bdc28: stp x29, x30, [sp, #0x60]
+ 0xfffffff0270bdc2c: add x29, sp, #0x60
+ 0xfffffff0270bdc30: adrp x19, 0xfffffff027090000
+ 0xfffffff0270bdc34: ldr x9, [x19, #0x650]
+ 0xfffffff0270bdc38: ldr w8, [x9, #0x1c]
+ 0xfffffff0270bdc3c: tbz w8, #0x6, 0xfffffff0270bdcdc
+ 0xfffffff0270bdc40: mov w10, #0x0
+ 0xfffffff0270bdc44: add x8, x9, #0xdc6
+ 0xfffffff0270bdc48: mov w9, #0x1
+ 0xfffffff0270bdc4c: casab w10, w9, [x8]
+ 0xfffffff0270bdc50: ldr x8, [x19, #0x650]
+ 0xfffffff0270bdc54: cmp w10, #0x0
+ 0xfffffff0270bdc58: b.ne 0xfffffff0270bdda8
+ 0xfffffff0270bdc5c: ldr w9, [x8, #0x14]
+ 0xfffffff0270bdc60: add w9, w9, #0x1
+ 0xfffffff0270bdc64: ubfiz x2, x9, #6, #32
+ 0xfffffff0270bdc68: add x1, x8, #0xdb0
+ 0xfffffff0270bdc6c: bl 0xfffffff0270bd9fc
+ 0xfffffff0270bdc70: ldr x8, [x19, #0x650]
+ 0xfffffff0270bdc74: ldr x8, [x8, #0xd88]
+ 0xfffffff0270bdc78: str w0, [x8, #0x1200]
  ... (27 changed ops total, truncated)
```
##### `0xfffffff0270e9718` → `0xfffffff0270ea090` (306 → 325 instrs — refs: ' Hibernation Exit Panic: ')
```diff
  0xfffffff0270e9718: pacibsp
- 0xfffffff0270e971c: stp x29, x30, [sp, #-0x10]!
- 0xfffffff0270e9720: mov x29, sp
+ 0xfffffff0270ea094: stp x24, x23, [sp, #-0x40]!
+ 0xfffffff0270ea098: stp x22, x21, [sp, #0x10]
+ 0xfffffff0270ea09c: stp x20, x19, [sp, #0x20]
+ 0xfffffff0270ea0a0: stp x29, x30, [sp, #0x30]
+ 0xfffffff0270ea0a4: add x29, sp, #0x30
+ 0xfffffff0270ea0a8: mov x19, x4
+ 0xfffffff0270ea0ac: mov x20, x3
+ 0xfffffff0270ea0b0: mov x21, x2
+ 0xfffffff0270ea0b4: mov x22, x1
+ 0xfffffff0270ea0b8: mov x23, x0
+ 0xfffffff0270ea0bc: mrs x24, TPIDRRO_EL0
+ 0xfffffff0270ea0c0: cbz x24, 0xfffffff0270ea0f0
+ 0xfffffff0270ea0c4: add x1, x24, #0x728
+ 0xfffffff0270ea0c8: mov w0, #0x30
+ 0xfffffff0270ea0cc: bl 0xfffffff0270ab234
+ 0xfffffff0270ea0d0: add x1, x24, #0x758
+ 0xfffffff0270ea0d4: mov w0, #0x30
+ 0xfffffff0270ea0d8: bl 0xfffffff0270ab234
+ 0xfffffff0270ea0dc: add x1, x24, #0x788
+ 0xfffffff0270ea0e0: mov w0, #0x20
+ 0xfffffff0270ea0e4: bl 0xfffffff0270ab234
  0xfffffff0270e9724: b 0xfffffff0270e972c
- 0xfffffff0270e9728: add x0, x0, #0x1
- 0xfffffff0270e972c: ldrb w8, [x0]
+ 0xfffffff0270ea0ec: add x23, x23, #0x1
+ 0xfffffff0270ea0f0: ldrb w8, [x23]
  0xfffffff0270e9790: str w8, [x9, #0x4]
- 0xfffffff0270e9794: sxtw x8, w1
+ 0xfffffff0270ea158: sxtw x8, w22
  0xfffffff0270e987c: b 0xfffffff0270e9840
- 0xfffffff0270e9880: add x2, x2, #0x1
- 0xfffffff0270e9884: ldrb w8, [x2]
+ 0xfffffff0270ea244: add x21, x21, #0x1
+ 0xfffffff0270ea248: ldrb w8, [x21]
  0xfffffff0270e99c4: b.eq 0xfffffff0270e9a2c
- 0xfffffff0270e99c8: lsr x10, x3, x8
+ 0xfffffff0270ea38c: lsr x10, x20, x8
  ... (27 changed ops total, truncated)
```
##### `0xfffffff0270e9f28` → `0xfffffff0270ea8f0` (192 → 192 instrs — refs: '/defaults', 'pmap-io-ranges', '(addr & SPTM_PAGE_MASK) == 0')
```diff
  0xfffffff0270ea1cc: add x1, x1, #0x415
+ 0xfffffff0270eab98: mov w0, #0x2b0
+ 0xfffffff0270eab9c: bl 0xfffffff0270ea030
+ 0xfffffff0270eaba0: adrp x1, 0xfffffff027017000
+ 0xfffffff0270eaba4: add x1, x1, #0x905
+ 0xfffffff0270eaba8: mov w0, #0x2ba
+ 0xfffffff0270eabac: bl 0xfffffff0270ea030
+ 0xfffffff0270eabb0: adrp x1, 0xfffffff027017000
+ 0xfffffff0270eabb4: add x1, x1, #0x92c
+ 0xfffffff0270eabb8: mov w0, #0x2cd
+ 0xfffffff0270eabbc: bl 0xfffffff0270ea030
+ 0xfffffff0270eabc0: adrp x1, 0xfffffff027017000
+ 0xfffffff0270eabc4: add x1, x1, #0x8bb
  0xfffffff0270ea1d8: adrp x1, 0xfffffff027017000
- 0xfffffff0270ea1dc: add x1, x1, #0x432
- 0xfffffff0270ea1e0: mov w0, #0x29a
- 0xfffffff0270ea1e4: bl 0xfffffff0270e96bc
- 0xfffffff0270ea1e8: adrp x1, 0xfffffff027017000
- 0xfffffff0270ea1ec: add x1, x1, #0x459
- 0xfffffff0270ea1f0: mov w0, #0x2ad
- 0xfffffff0270ea1f4: bl 0xfffffff0270e96bc
- 0xfffffff0270ea1f8: adrp x1, 0xfffffff027017000
  0xfffffff0270ea1fc: add x1, x1, #0x3e8
- 0xfffffff0270ea200: mov w0, #0x270
- 0xfffffff0270ea204: bl 0xfffffff0270e96bc
- 0xfffffff0270ea208: adrp x1, 0xfffffff027017000
- 0xfffffff0270ea20c: add x1, x1, #0x3e8
- 0xfffffff0270ea210: mov w0, #0x275
+ 0xfffffff0270eabd8: mov w0, #0x295
  0xfffffff0270ea21c: add x1, x1, #0x407
- 0xfffffff0270ea220: mov w0, #0x27b
+ 0xfffffff0270eabe8: mov w0, #0x29b
```
##### `0xfffffff0270bcda0` → `0xfffffff0270bd9fc` (192 → 136 instrs — refs: 'paddr', 'sptm_internal.h', 'enforce_paddr_managed')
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
+ 0xfffffff0270bda00: sub sp, sp, #0x60
+ 0xfffffff0270bda04: stp x22, x21, [sp, #0x30]
+ 0xfffffff0270bda08: stp x20, x19, [sp, #0x40]
+ 0xfffffff0270bda0c: stp x29, x30, [sp, #0x50]
+ 0xfffffff0270bda10: add x29, sp, #0x50
+ 0xfffffff0270bda14: mov x19, x0
+ 0xfffffff0270bda18: ldr x9, [x1]
  0xfffffff0270bcde4: cmn x9, #0x1
- 0xfffffff0270bcde8: ccmp x0, x9, #0x4, ne
- 0xfffffff0270bcdec: b.ne 0xfffffff0270bd060
- 0xfffffff0270bcdf0: ldr x10, [x8, #0xd68]
- 0xfffffff0270bcdf4: cmp x0, x10
+ 0xfffffff0270bda20: ccmp x19, x9, #0x4, ne
+ 0xfffffff0270bda24: b.ne 0xfffffff0270bdbdc
+ 0xfffffff0270bda28: adrp x8, 0xfffffff027090000
+ 0xfffffff0270bda2c: ldr x8, [x8, #0x650]
+ 0xfffffff0270bda30: ldr x10, [x8, #0xd70]
+ 0xfffffff0270bda34: cmp x19, x10
  0xfffffff0270bcdf8: b.lo 0xfffffff0270bce0c
- 0xfffffff0270bcdfc: ldr x11, [x8, #0xd70]
+ 0xfffffff0270bda3c: ldr x11, [x8, #0xd78]
  0xfffffff0270bce00: add x10, x11, x10
- 0xfffffff0270bce04: cmp x0, x10
- 0xfffffff0270bce08: b.lo 0xfffffff0270bce2c
+ 0xfffffff0270bda44: cmp x19, x10
+ 0xfffffff0270bda48: b.lo 0xfffffff0270bda68
  ... (25 changed ops total, truncated)
```
##### `0xfffffff0270df3dc` → `0xfffffff0270e02c4` (91 → 94 instrs — refs: 'INVALID_FRAME_TYPE', 'cpu_page_tsd', '%s: Type (%s) class of FTE (%p) does not match the type clas')
```diff
  0xfffffff0270df404: cmp w9, #0x3
- 0xfffffff0270df408: b.ne 0xfffffff0270df43c
+ 0xfffffff0270e02f0: b.ne 0xfffffff0270e0348
  0xfffffff0270df40c: ldr w9, [x0, #0xc]
- 0xfffffff0270df410: cbnz w9, 0xfffffff0270df474
- 0xfffffff0270df414: sub w9, w1, #0x40
- 0xfffffff0270df418: cmp w9, #0x3
- 0xfffffff0270df41c: b.hi 0xfffffff0270df428
- 0xfffffff0270df420: cmp w9, #0x2
+ 0xfffffff0270e02f8: cbnz w9, 0xfffffff0270e0380
+ 0xfffffff0270e02fc: sub w9, w1, #0x42
+ 0xfffffff0270e0300: cmn w9, #0x3
+ 0xfffffff0270e0304: b.hi 0xfffffff0270e032c
+ 0xfffffff0270e0308: cmp w8, #0x43
+ 0xfffffff0270e030c: b.eq 0xfffffff0270e033c
+ 0xfffffff0270e0310: ldr w9, [x0, #0x8]
+ 0xfffffff0270e0314: cbz w9, 0xfffffff0270e033c
+ 0xfffffff0270e0318: cmp w8, #0x43
+ 0xfffffff0270e031c: b.ls 0xfffffff0270e03c4
+ 0xfffffff0270e0320: adrp x8, 0xfffffff027010000
+ 0xfffffff0270e0324: add x8, x8, #0xfc
+ 0xfffffff0270e0328: b 0xfffffff0270e03d0
+ 0xfffffff0270e032c: cmp w8, #0x3f
  0xfffffff0270df43c: cmp w8, #0x43
- 0xfffffff0270df440: b.hi 0xfffffff0270df514
+ 0xfffffff0270e034c: b.hi 0xfffffff0270e0418
  0xfffffff0270df474: cmp w1, #0x43
- 0xfffffff0270df478: b.hi 0xfffffff0270df520
+ 0xfffffff0270e0384: b.hi 0xfffffff0270e0424
  0xfffffff0270df488: stp x8, x9, [sp, #0x20]
- 0xfffffff0270df48c: mov w8, #0x113e
+ 0xfffffff0270e0398: mov w8, #0x116b
  0xfffffff0270df4b4: bl 0xfffffff0270f77b0
- 0xfffffff0270df4b8: cmp w8, #0x43
- 0xfffffff0270df4bc: b.hi 0xfffffff0270df52c
  0xfffffff0270df4cc: cmp w1, #0x43
- 0xfffffff0270df4d0: b.hi 0xfffffff0270df53c
+ 0xfffffff0270e03d4: b.hi 0xfffffff0270e0430
  0xfffffff0270df4e4: stp x0, x8, [sp, #0x18]
- 0xfffffff0270df4e8: mov w8, #0x114d
+ 0xfffffff0270e03ec: mov w8, #0x117b
  ... (22 changed ops total, truncated)
```
##### `0xfffffff0270c9828` → `0xfffffff0270ca774` (581 → 540 instrs — refs: 'pte->raw', 'cur_dva', 'sid')
```diff
  0xfffffff0270c9828: pacibsp
- 0xfffffff0270c982c: sub sp, sp, #0x120
- 0xfffffff0270c9830: stp x28, x27, [sp, #0xc0]
- 0xfffffff0270c9834: stp x26, x25, [sp, #0xd0]
- 0xfffffff0270c9838: stp x24, x23, [sp, #0xe0]
- 0xfffffff0270c983c: stp x22, x21, [sp, #0xf0]
- 0xfffffff0270c9840: stp x20, x19, [sp, #0x100]
- 0xfffffff0270c9844: stp x29, x30, [sp, #0x110]
- 0xfffffff0270c9848: add x29, sp, #0x110
- 0xfffffff0270c984c: and x20, x0, #0xff
+ 0xfffffff0270ca778: sub sp, sp, #0x110
+ 0xfffffff0270ca77c: stp x28, x27, [sp, #0xb0]
+ 0xfffffff0270ca780: stp x26, x25, [sp, #0xc0]
+ 0xfffffff0270ca784: stp x24, x23, [sp, #0xd0]
+ 0xfffffff0270ca788: stp x22, x21, [sp, #0xe0]
+ 0xfffffff0270ca78c: stp x20, x19, [sp, #0xf0]
+ 0xfffffff0270ca790: stp x29, x30, [sp, #0x100]
+ 0xfffffff0270ca794: add x29, sp, #0x100
+ 0xfffffff0270ca798: and x24, x0, #0xff
  0xfffffff0270c9854: add x8, x8, #0x960
- 0xfffffff0270c9858: ldrh w0, [x8, x20, lsl #1]
+ 0xfffffff0270ca7a4: ldrh w0, [x8, x24, lsl #1]
  0xfffffff0270c9860: cmp w0, w8
- 0xfffffff0270c9864: b.eq 0xfffffff0270c9dac
- 0xfffffff0270c9868: mov x27, x4
+ 0xfffffff0270ca7b0: b.eq 0xfffffff0270cac54
+ 0xfffffff0270ca7b4: mov x28, x4
  0xfffffff0270c9870: mov x19, x2
- 0xfffffff0270c9874: mov x21, x1
+ 0xfffffff0270ca7c0: mov x26, x1
  0xfffffff0270c9878: bl 0xfffffff0270e372c
- 0xfffffff0270c987c: ldr x24, [x0, #0x10]
- 0xfffffff0270c9880: ldrb w8, [x24, #0xbf8]
- 0xfffffff0270c9884: cbz w8, 0xfffffff0270c9de0
- 0xfffffff0270c9888: ldrb w8, [x24, #0xc0a]
+ 0xfffffff0270ca7c8: ldr x27, [x0, #0x10]
+ 0xfffffff0270ca7cc: ldrb w8, [x27, #0xbf8]
+ 0xfffffff0270ca7d0: cbz w8, 0xfffffff0270cac88
+ 0xfffffff0270ca7d4: ldrb w8, [x27, #0xc0a]
  0xfffffff0270c98b4: csel x8, x16, x8, ne
- 0xfffffff0270c98b8: and w1, w21, #0xff
- 0xfffffff0270c98bc: mov x0, x24
+ 0xfffffff0270ca804: and w1, w26, #0xff
+ 0xfffffff0270ca808: mov x0, x27
  ... (19 changed ops total, truncated)
```
##### `0xfffffff0270e756c` → `0xfffffff0270e847c` (2132 → 1773 instrs — refs: '/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4B', 'Could not find device tree in handoff region', '!(io_range->flags & HIB_PHYS_RANGE_FLAG_PROHIBITED)')
```diff
  0xfffffff0270e756c: pacibsp
- 0xfffffff0270e7570: stp x28, x27, [sp, #-0x60]!
- 0xfffffff0270e7574: stp x26, x25, [sp, #0x10]
- 0xfffffff0270e7578: stp x24, x23, [sp, #0x20]
- 0xfffffff0270e757c: stp x22, x21, [sp, #0x30]
- 0xfffffff0270e7580: stp x20, x19, [sp, #0x40]
- 0xfffffff0270e7584: stp x29, x30, [sp, #0x50]
- 0xfffffff0270e7588: add x29, sp, #0x50
- 0xfffffff0270e758c: sub sp, sp, #0x1f0
- 0xfffffff0270e7590: ubfiz x19, x0, #14, #32
- 0xfffffff0270e7594: ldr w8, [x19, #0x64c]
- 0xfffffff0270e7598: ldr w9, [x19, #0x20]
+ 0xfffffff0270e8480: sub sp, sp, #0x1d0
+ 0xfffffff0270e8484: stp x28, x27, [sp, #0x170]
+ 0xfffffff0270e8488: stp x26, x25, [sp, #0x180]
+ 0xfffffff0270e848c: stp x24, x23, [sp, #0x190]
+ 0xfffffff0270e8490: stp x22, x21, [sp, #0x1a0]
+ 0xfffffff0270e8494: stp x20, x19, [sp, #0x1b0]
+ 0xfffffff0270e8498: stp x29, x30, [sp, #0x1c0]
+ 0xfffffff0270e849c: add x29, sp, #0x1c0
+ 0xfffffff0270e84a0: ubfiz x20, x0, #14, #32
+ 0xfffffff0270e84a4: ldr w8, [x20, #0x64c]
+ 0xfffffff0270e84a8: ldr w9, [x20, #0x20]
  0xfffffff0270e759c: lsl w9, w9, #14
- 0xfffffff0270e75a0: add x8, x8, x19
+ 0xfffffff0270e84b0: add x8, x8, x20
  0xfffffff0270e75a8: add x22, x8, #0x650
- 0xfffffff0270e75ac: ldr w9, [x19, #0x88]
- 0xfffffff0270e75b0: ldr w8, [x19, #0x30]
- 0xfffffff0270e75b4: ldr x3, [x19, #0x8]
+ 0xfffffff0270e84bc: ldr w9, [x20, #0x88]
+ 0xfffffff0270e84c0: ldr w8, [x20, #0x30]
+ 0xfffffff0270e84c4: ldr x3, [x20, #0x8]
  0xfffffff0270e75b8: add x21, x22, x9
- 0xfffffff0270e75bc: sub x9, x21, x19
+ 0xfffffff0270e84cc: sub x9, x21, x20
  0xfffffff0270e75c4: cmp x3, x9
- 0xfffffff0270e75c8: b.ls 0xfffffff0270e9430
- 0xfffffff0270e75cc: adds x9, x19, x3
- 0xfffffff0270e75d0: b.hs 0xfffffff0270e9404
+ 0xfffffff0270e84d8: b.ls 0xfffffff0270e9da4
+ 0xfffffff0270e84dc: adds x9, x20, x3
+ 0xfffffff0270e84e0: b.hs 0xfffffff0270e9d78
  ... (19 changed ops total, truncated)
```
##### `0xfffffff0270b25f8` → `0xfffffff0270b2f80` (1593 → 1670 instrs — refs: 'random-seed', 'cl4-entropy', '/chosen')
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
+ 0xfffffff0270b2f84: sub sp, sp, #0xe0
+ 0xfffffff0270b2f88: stp x28, x27, [sp, #0x80]
+ 0xfffffff0270b2f8c: stp x26, x25, [sp, #0x90]
+ 0xfffffff0270b2f90: stp x24, x23, [sp, #0xa0]
+ 0xfffffff0270b2f94: stp x22, x21, [sp, #0xb0]
+ 0xfffffff0270b2f98: stp x20, x19, [sp, #0xc0]
+ 0xfffffff0270b2f9c: stp x29, x30, [sp, #0xd0]
+ 0xfffffff0270b2fa0: add x29, sp, #0xd0
  0xfffffff0270b2658: ldsetl x8, x8, [x21]
- 0xfffffff0270b265c: tbnz w8, #0x0, 0xfffffff0270b3cf0
+ 0xfffffff0270b2fe4: tbnz w8, #0x0, 0xfffffff0270b4784
  0xfffffff0270b2690: ldapr x8, [x21]
- 0xfffffff0270b2694: tbnz w8, #0x8, 0xfffffff0270b3d10
+ 0xfffffff0270b301c: tbnz w8, #0x8, 0xfffffff0270b47a4
  0xfffffff0270b2704: cmp x0, #0xc0
- 0xfffffff0270b2708: b.ne 0xfffffff0270b3d34
+ 0xfffffff0270b3090: b.ne 0xfffffff0270b47c8
  0xfffffff0270b2730: b.ne 0xfffffff0270b27a8
- 0xfffffff0270b2734: str xzr, [sp, #0x60]
- 0xfffffff0270b2738: str wzr, [sp, #0x58]
+ 0xfffffff0270b30bc: stur xzr, [x29, #-0x60]
+ 0xfffffff0270b30c0: str wzr, [sp, #0x60]
  0xfffffff0270b274c: add x1, x1, #0xba9
- 0xfffffff0270b2750: add x2, sp, #0x60
- 0xfffffff0270b2754: add x3, sp, #0x58
+ 0xfffffff0270b30d8: sub x2, x29, #0x60
+ 0xfffffff0270b30dc: add x3, sp, #0x60
  0xfffffff0270b2760: b.ne 0xfffffff0270b27a8
- 0xfffffff0270b2764: ldr w8, [sp, #0x58]
+ 0xfffffff0270b30ec: ldr w8, [sp, #0x60]
  0xfffffff0270b2768: cmp w8, #0x4
- 0xfffffff0270b276c: b.ne 0xfffffff0270b3d9c
- 0xfffffff0270b2770: ldr x8, [sp, #0x60]
+ 0xfffffff0270b30f4: b.ne 0xfffffff0270b4830
+ 0xfffffff0270b30f8: ldur x8, [x29, #-0x60]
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
##### `0xfffffff0270e05e4` → `0xfffffff0270e1514` (265 → 259 instrs — refs: 'sptm_types.c', 'shared_region_alloc', '%s(%s:%d)')
```diff
  0xfffffff0270e0618: cmp w11, #0x5
- 0xfffffff0270e061c: b.hi 0xfffffff0270e07f0
+ 0xfffffff0270e154c: b.hi 0xfffffff0270e1708
  0xfffffff0270e0620: lsr x11, x10, x9
- 0xfffffff0270e0624: tbz w11, #0x0, 0xfffffff0270e07f0
+ 0xfffffff0270e1554: tbz w11, #0x0, 0xfffffff0270e1708
  0xfffffff0270e0628: mov x19, x0
- 0xfffffff0270e062c: and w11, w20, #0xff
- 0xfffffff0270e0630: cmp w11, #0x1
- 0xfffffff0270e0634: b.ne 0xfffffff0270e0644
- 0xfffffff0270e0638: adrp x11, 0xfffffff027092000
- 0xfffffff0270e063c: ldrb w11, [x11, #0x218]
- 0xfffffff0270e0640: tbz w11, #0x0, 0xfffffff0270e07f0
  0xfffffff0270e07c0: retab
- 0xfffffff0270e07c4: mov w8, #0xdcb
+ 0xfffffff0270e16dc: mov w8, #0xde0
  0xfffffff0270e0810: add x8, x8, #0x6e5
- 0xfffffff0270e0814: mov w9, #0xc3
+ 0xfffffff0270e172c: mov w9, #0xc2
  0xfffffff0270e0848: add x9, x9, #0x2c8
- 0xfffffff0270e084c: mov w10, #0x130
+ 0xfffffff0270e1764: mov w10, #0x12f
  0xfffffff0270e0890: add x10, x10, #0x6a1
- 0xfffffff0270e0894: mov w11, #0xdc
+ 0xfffffff0270e17ac: mov w11, #0xdb
  0xfffffff0270e08cc: add x9, x9, #0x688
- 0xfffffff0270e08d0: mov w10, #0x4b8
+ 0xfffffff0270e17e8: mov w10, #0x4b7
  0xfffffff0270e08e0: add x9, x9, #0x2c8
- 0xfffffff0270e08e4: mov w10, #0xf7c
+ 0xfffffff0270e17fc: mov w10, #0xf91
  0xfffffff0270e091c: add x9, x9, #0x688
- 0xfffffff0270e0920: mov w10, #0x4be
+ 0xfffffff0270e1838: mov w10, #0x4bd
  0xfffffff0270e0930: add x9, x9, #0x688
- 0xfffffff0270e0934: mov w10, #0x4c3
+ 0xfffffff0270e184c: mov w10, #0x4c2
  0xfffffff0270e097c: stp x8, x9, [sp, #0x20]
- 0xfffffff0270e0980: mov w8, #0xedc
+ 0xfffffff0270e1898: mov w8, #0xef1
  ... (17 changed ops total, truncated)
```
##### `0xfffffff0270b8ff4` → `0xfffffff0270b9ab0` (255 → 418 instrs — refs: 'cpu_page_tsd', '%s: Type (%s) class of FTE (%p) does not match the type clas', 'rc32_dec')
```diff
  0xfffffff0270b8ff4: pacibsp
- 0xfffffff0270b8ff8: sub sp, sp, #0x90
- 0xfffffff0270b8ffc: stp x28, x27, [sp, #0x30]
- 0xfffffff0270b9000: stp x26, x25, [sp, #0x40]
- 0xfffffff0270b9004: stp x24, x23, [sp, #0x50]
- 0xfffffff0270b9008: stp x22, x21, [sp, #0x60]
- 0xfffffff0270b900c: stp x20, x19, [sp, #0x70]
- 0xfffffff0270b9010: stp x29, x30, [sp, #0x80]
- 0xfffffff0270b9014: add x29, sp, #0x80
+ 0xfffffff0270b9ab4: sub sp, sp, #0xd0
+ 0xfffffff0270b9ab8: stp x28, x27, [sp, #0x70]
+ 0xfffffff0270b9abc: stp x26, x25, [sp, #0x80]
+ 0xfffffff0270b9ac0: stp x24, x23, [sp, #0x90]
+ 0xfffffff0270b9ac4: stp x22, x21, [sp, #0xa0]
+ 0xfffffff0270b9ac8: stp x20, x19, [sp, #0xb0]
+ 0xfffffff0270b9acc: stp x29, x30, [sp, #0xc0]
+ 0xfffffff0270b9ad0: add x29, sp, #0xc0
  0xfffffff0270b90e4: cmp w11, #0x3
- 0xfffffff0270b90e8: b.ne 0xfffffff0270b9320
+ 0xfffffff0270b9ba4: b.ne 0xfffffff0270ba068
  0xfffffff0270b90f0: ldadd w25, w11, [x10]
- 0xfffffff0270b90f4: cbz w11, 0xfffffff0270b9358
+ 0xfffffff0270b9bb0: cbz w11, 0xfffffff0270ba0a0
  0xfffffff0270b911c: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270b9120: cbz x8, 0xfffffff0270b9390
+ 0xfffffff0270b9bdc: cbz x8, 0xfffffff0270ba0d8
  0xfffffff0270b9134: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270b9138: cbz x8, 0xfffffff0270b939c
+ 0xfffffff0270b9bf4: cbz x8, 0xfffffff0270ba0e4
  0xfffffff0270b914c: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270b9150: cbz x8, 0xfffffff0270b93a8
+ 0xfffffff0270b9c0c: cbz x8, 0xfffffff0270ba0f0
  0xfffffff0270b916c: ldr w9, [x8, #0x10]
- 0xfffffff0270b9170: cbz w9, 0xfffffff0270b92bc
+ 0xfffffff0270b9c2c: cbz w9, 0xfffffff0270b9d8c
  0xfffffff0270b9174: mov x20, #0x0
- 0xfffffff0270b9178: mov w21, #0x645
+ 0xfffffff0270b9c34: mov w21, #0x64d
  0xfffffff0270b9188: ldr w9, [x8, #0x10]
- 0xfffffff0270b918c: sub x10, x21, #0x644
+ 0xfffffff0270b9c48: sub x10, x21, #0x64c
  ... (16 changed ops total, truncated)
```
##### `0xfffffff0270be80c` → `0xfffffff0270bf3e0` (133 → 135 instrs — refs: 'nvme_instance->allowed_functions', 'call', 'nvme.c')
```diff
  0xfffffff0270be820: adrp x19, 0xfffffff027090000
- 0xfffffff0270be824: ldr x9, [x19, #0x650]
- 0xfffffff0270be828: ldr w8, [x9, #0x14]
- 0xfffffff0270be82c: tbz w8, #0x0, 0xfffffff0270be930
- 0xfffffff0270be830: ldr x0, [x9, #0x120]
+ 0xfffffff0270bf3f8: ldr x8, [x19, #0x650]
+ 0xfffffff0270bf3fc: ldr w8, [x8, #0x1c]
+ 0xfffffff0270bf400: tbz w8, #0x0, 0xfffffff0270bf50c
+ 0xfffffff0270bf404: dmb st
+ 0xfffffff0270bf408: ldr x8, [x19, #0x650]
+ 0xfffffff0270bf40c: ldr x0, [x8, #0x128]
  0xfffffff0270be838: ldr x8, [x19, #0x650]
- 0xfffffff0270be83c: ldr x8, [x8, #0xd50]
+ 0xfffffff0270bf418: ldr x8, [x8, #0xd58]
  0xfffffff0270be860: ldr x9, [x19, #0x650]
- 0xfffffff0270be864: ldr x11, [x9, #0xd50]
+ 0xfffffff0270bf440: ldr x11, [x9, #0xd58]
  0xfffffff0270be87c: ldr x8, [x19, #0x650]
- 0xfffffff0270be880: ldr x0, [x8, #0x128]
+ 0xfffffff0270bf45c: ldr x0, [x8, #0x130]
  0xfffffff0270be888: ldr x8, [x19, #0x650]
- 0xfffffff0270be88c: ldr x8, [x8, #0xd50]
+ 0xfffffff0270bf468: ldr x8, [x8, #0xd58]
  0xfffffff0270be8a8: ldr x9, [x19, #0x650]
- 0xfffffff0270be8ac: ldr x11, [x9, #0xd50]
+ 0xfffffff0270bf488: ldr x11, [x9, #0xd58]
  0xfffffff0270be8c4: ldr x8, [x19, #0x650]
- 0xfffffff0270be8c8: ldr x8, [x8, #0xd50]
+ 0xfffffff0270bf4a4: ldr x8, [x8, #0xd58]
  0xfffffff0270be8e8: ldr x8, [x19, #0x650]
- 0xfffffff0270be8ec: ldrb w9, [x8, #0xd79]
+ 0xfffffff0270bf4c8: ldrb w9, [x8, #0xd81]
  0xfffffff0270be8f0: tbz w9, #0x0, 0xfffffff0270be900
- 0xfffffff0270be8f4: ldr w9, [x8, #0x14]
+ 0xfffffff0270bf4d0: ldr w9, [x8, #0x1c]
  0xfffffff0270be8fc: b 0xfffffff0270be91c
- 0xfffffff0270be900: ldrb w9, [x8, #0x18]
+ 0xfffffff0270bf4dc: ldrb w9, [x8, #0x20]
  0xfffffff0270be910: csel w9, w10, w9, ne
- 0xfffffff0270be914: ldr w10, [x8, #0x14]
+ 0xfffffff0270bf4f0: ldr w10, [x8, #0x1c]
  ... (16 changed ops total, truncated)
```
##### `0xfffffff0270c8cc0` → `0xfffffff0270c9a58` (730 → 839 instrs — refs: 't8110dart_read_dart_reg', '%s: dart %p (%s:%u): Invalid DART instance %u', 'down')
```diff
  0xfffffff0270c8cfc: cmp w0, w9
- 0xfffffff0270c8d00: b.eq 0xfffffff0270c96b4
+ 0xfffffff0270c9a98: b.eq 0xfffffff0270ca534
  0xfffffff0270c8d18: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270c8d1c: cbz x8, 0xfffffff0270c96f0
+ 0xfffffff0270c9ab4: cbz x8, 0xfffffff0270ca570
  0xfffffff0270c8d48: cmp w10, #0x0
- 0xfffffff0270c8d4c: b.ne 0xfffffff0270c97d4
+ 0xfffffff0270c9ae4: b.ne 0xfffffff0270ca6ac
  0xfffffff0270c8d54: cmp w8, #0x3
- 0xfffffff0270c8d58: b.ne 0xfffffff0270c941c
+ 0xfffffff0270c9af0: b.ne 0xfffffff0270ca29c
  0xfffffff0270c8d5c: ldrb w8, [x19, #0xc0e]
- 0xfffffff0270c8d60: tbnz w8, #0x0, 0xfffffff0270c974c
+ 0xfffffff0270c9af8: tbnz w8, #0x0, 0xfffffff0270ca5bc
  0xfffffff0270c8d64: ldr w8, [x19, #0xbbc]
- 0xfffffff0270c8d68: cbz w8, 0xfffffff0270c937c
+ 0xfffffff0270c9b00: cbz w8, 0xfffffff0270ca1fc
  0xfffffff0270c8d7c: add x27, x19, #0x1e8
+ 0xfffffff0270c9b18: str w23, [sp, #0x48]
  0xfffffff0270c8d9c: cmp x20, x8
- 0xfffffff0270c8da0: b.hs 0xfffffff0270c937c
+ 0xfffffff0270c9b3c: b.hs 0xfffffff0270ca1fc
  0xfffffff0270c8da4: cmp w8, w20
- 0xfffffff0270c8da8: b.ls 0xfffffff0270c94cc
+ 0xfffffff0270c9b44: b.ls 0xfffffff0270ca34c
  0xfffffff0270c8db8: sub x9, x9, x20, lsl #3
- 0xfffffff0270c8dbc: add x22, x24, x9
- 0xfffffff0270c8dc0: eor x16, x24, x22
+ 0xfffffff0270c9b58: add x21, x24, x9
+ 0xfffffff0270c9b5c: eor x16, x24, x21
  0xfffffff0270c8dc8: b.eq 0xfffffff0270c8dd0
- 0xfffffff0270c8dcc: movk x22, #0xc8a2, lsl #48
- 0xfffffff0270c8dd0: ldr x10, [x22]
+ 0xfffffff0270c9b68: movk x21, #0xc8a2, lsl #48
+ 0xfffffff0270c9b6c: ldr x10, [x21]
  0xfffffff0270c8ddc: dsb sy
- 0xfffffff0270c8de0: mrs x21, S3_6_C15_C11_1
- 0xfffffff0270c8de4: orr x21, x21, x21
- 0xfffffff0270c8de8: ldr x11, [x21, #0x1638]
+ 0xfffffff0270c9b7c: mrs x28, S3_6_C15_C11_1
+ 0xfffffff0270c9b80: orr x28, x28, x28
+ 0xfffffff0270c9b84: ldr x11, [x28, #0x1638]
  ... (16 changed ops total, truncated)
```
##### `0xfffffff0270ece94` → `0xfffffff0270edf40` (691 → 864 instrs — refs: 'sptm_last_phys', 'sptm_first_phys', 'paddr')
```diff
  0xfffffff0270ece94: pacibsp
- 0xfffffff0270ece98: sub sp, sp, #0xb0
- 0xfffffff0270ece9c: stp x28, x27, [sp, #0x50]
- 0xfffffff0270ecea0: stp x26, x25, [sp, #0x60]
- 0xfffffff0270ecea4: stp x24, x23, [sp, #0x70]
- 0xfffffff0270ecea8: stp x22, x21, [sp, #0x80]
- 0xfffffff0270eceac: stp x20, x19, [sp, #0x90]
- 0xfffffff0270eceb0: stp x29, x30, [sp, #0xa0]
- 0xfffffff0270eceb4: add x29, sp, #0xa0
+ 0xfffffff0270edf44: sub sp, sp, #0xd0
+ 0xfffffff0270edf48: stp x28, x27, [sp, #0x70]
+ 0xfffffff0270edf4c: stp x26, x25, [sp, #0x80]
+ 0xfffffff0270edf50: stp x24, x23, [sp, #0x90]
+ 0xfffffff0270edf54: stp x22, x21, [sp, #0xa0]
+ 0xfffffff0270edf58: stp x20, x19, [sp, #0xb0]
+ 0xfffffff0270edf5c: stp x29, x30, [sp, #0xc0]
+ 0xfffffff0270edf60: add x29, sp, #0xc0
  0xfffffff0270eced8: ccmp x19, x9, #0x2, hs
- 0xfffffff0270ecedc: b.hs 0xfffffff0270ed478
+ 0xfffffff0270edf88: b.hs 0xfffffff0270ee520
  0xfffffff0270ecee8: cmp w9, #0x44
- 0xfffffff0270eceec: b.hs 0xfffffff0270ed4c8
+ 0xfffffff0270edf98: b.hs 0xfffffff0270ee570
  0xfffffff0270ecef8: cmp w9, #0x44
- 0xfffffff0270ecefc: b.hs 0xfffffff0270ed4d0
+ 0xfffffff0270edfa8: b.hs 0xfffffff0270ee578
  0xfffffff0270ecf3c: cmp w10, #0x0
- 0xfffffff0270ecf40: b.ne 0xfffffff0270ed51c
+ 0xfffffff0270edfec: b.ne 0xfffffff0270ee5c4
  0xfffffff0270ecf64: cmp w10, w11
- 0xfffffff0270ecf68: b.ne 0xfffffff0270ed638
+ 0xfffffff0270ee014: b.ne 0xfffffff0270ee6e0
  0xfffffff0270ecf9c: b.eq 0xfffffff0270ecfa4
- 0xfffffff0270ecfa0: tbnz w10, #0x0, 0xfffffff0270ed738
+ 0xfffffff0270ee04c: tbnz w10, #0x0, 0xfffffff0270ee7e0
  0xfffffff0270ecfc4: mov x10, x24
- 0xfffffff0270ecfc8: b.ne 0xfffffff0270ed73c
+ 0xfffffff0270ee074: b.ne 0xfffffff0270ee7e4
  0xfffffff0270ecff4: csel x9, x9, x10, ne
- 0xfffffff0270ecff8: tbz w9, #0x0, 0xfffffff0270ed56c
+ 0xfffffff0270ee0a4: tbz w9, #0x0, 0xfffffff0270ee614
  ... (16 changed ops total, truncated)
```
##### `0xfffffff0270ad5c8` → `0xfffffff0270ad930` (211 → 316 instrs — refs: 'uat_dekkerlock_lock', '%s: UAT Dekker lock acquisition timed out after %llu ns (spu', 'uat_dekker_gate_lock')
```diff
  0xfffffff0270ad5f0: ldrb w8, [x8, #0x319]
- 0xfffffff0270ad5f4: tbnz w8, #0x0, 0xfffffff0270ad8d4
+ 0xfffffff0270ad95c: tbnz w8, #0x0, 0xfffffff0270adde0
  0xfffffff0270ad600: bl 0xfffffff0270c031c
- 0xfffffff0270ad604: ldp x9, x22, [x0, #0x28]
- 0xfffffff0270ad608: cmp x9, x22
- 0xfffffff0270ad60c: b.hs 0xfffffff0270ad818
+ 0xfffffff0270ad96c: ldp x9, x23, [x0, #0x28]
+ 0xfffffff0270ad970: cmp x9, x23
+ 0xfffffff0270ad974: b.hs 0xfffffff0270add0c
  0xfffffff0270ad618: add x24, x9, #0x1
- 0xfffffff0270ad61c: neg x25, x22
+ 0xfffffff0270ad984: neg x25, x23
  0xfffffff0270ad624: mov w26, #0x1
- 0xfffffff0270ad628: adrp x23, 0xfffffff027092000
+ 0xfffffff0270ad990: adrp x22, 0xfffffff027092000
  0xfffffff0270ad6a8: cbz x9, 0xfffffff0270ad634
- 0xfffffff0270ad6ac: ldr x9, [x23, #0x1e8]
- 0xfffffff0270ad6b0: ldr x9, [x9, #0x1b8]
+ 0xfffffff0270ada14: ldr x9, [x22, #0x1e8]
+ 0xfffffff0270ada18: ldr x9, [x9, #0x1c8]
  0xfffffff0270ad6bc: b 0xfffffff0270ad6f4
- 0xfffffff0270ad6c0: ldr x8, [x23, #0x1e8]
- 0xfffffff0270ad6c4: ldrb w8, [x8, #0x1a1]
+ 0xfffffff0270ada28: ldr x8, [x22, #0x1e8]
+ 0xfffffff0270ada2c: ldrb w8, [x8, #0x1b1]
  0xfffffff0270ad6fc: mov w19, #0x1
- 0xfffffff0270ad700: b 0xfffffff0270ad7c8
+ 0xfffffff0270ada68: b 0xfffffff0270adc88
  0xfffffff0270ad708: tbz w8, #0x0, 0xfffffff0270ad7b4
- 0xfffffff0270ad70c: lsl x20, x22, #14
+ 0xfffffff0270ada74: lsl x20, x23, #14
  0xfffffff0270ad734: b.hi 0xfffffff0270ad7bc
- 0xfffffff0270ad738: ldr x8, [x23, #0x1e8]
- 0xfffffff0270ad73c: ldr x10, [x8, #0x138]
+ 0xfffffff0270adaa0: ldr x8, [x22, #0x1e8]
+ 0xfffffff0270adaa4: ldr x10, [x8, #0x148]
  0xfffffff0270ad74c: ldr w11, [x8]
- 0xfffffff0270ad750: cbnz w11, 0xfffffff0270ad858
+ 0xfffffff0270adab8: cbnz w11, 0xfffffff0270add4c
  ... (15 changed ops total, truncated)
```
##### `0xfffffff0270bd890` → `0xfffffff0270be464` (519 → 519 instrs — refs: 'nvme_instance->allowed_functions', 'call', 'nvme.c')
```diff
  0xfffffff0270bd8bc: ldr x9, [x21, #0x650]
- 0xfffffff0270bd8c0: ldr w8, [x9, #0x14]
+ 0xfffffff0270be494: ldr w8, [x9, #0x1c]
  0xfffffff0270bd8e8: lsl w8, w0, #4
- 0xfffffff0270bd8ec: add x9, x9, #0x19
+ 0xfffffff0270be4c0: add x9, x9, #0x21
  0xfffffff0270bd924: b.ne 0xfffffff0270bdfd4
- 0xfffffff0270bd928: ldrb w9, [x11, #0x18]
+ 0xfffffff0270be4fc: ldrb w9, [x11, #0x20]
  0xfffffff0270bd92c: tst w9, #0x1
- 0xfffffff0270bd930: mov w9, #0x120
- 0xfffffff0270bd934: mov w12, #0x130
+ 0xfffffff0270be504: mov w9, #0x128
+ 0xfffffff0270be508: mov w12, #0x138
  0xfffffff0270bd978: b.ne 0xfffffff0270be030
- 0xfffffff0270bd97c: ldrb w12, [x9, #0x18]
- 0xfffffff0270bd980: add x13, x9, #0x130
- 0xfffffff0270bd984: add x11, x9, #0x120
+ 0xfffffff0270be550: ldrb w12, [x9, #0x20]
+ 0xfffffff0270be554: add x13, x9, #0x138
+ 0xfffffff0270be558: add x11, x9, #0x128
  0xfffffff0270bd998: tbz w12, #0x0, 0xfffffff0270bd9d8
- 0xfffffff0270bd99c: add x9, x9, #0x140
+ 0xfffffff0270be570: add x9, x9, #0x148
  0xfffffff0270bd9c8: ldr x9, [x21, #0x650]
- 0xfffffff0270bd9cc: add x11, x9, #0x140
+ 0xfffffff0270be5a0: add x11, x9, #0x148
  0xfffffff0270bd9d8: strh wzr, [x19]
- 0xfffffff0270bd9dc: ldrb w11, [x9, #0xff0]
+ 0xfffffff0270be5b0: ldrb w11, [x9, #0xff8]
  0xfffffff0270bd9e0: tbz w11, #0x0, 0xfffffff0270bd9f8
- 0xfffffff0270bd9e4: ldr x9, [x9, #0xfe8]
+ 0xfffffff0270be5b8: ldr x9, [x9, #0xff0]
  0xfffffff0270bd9fc: ldr x9, [x21, #0x650]
- 0xfffffff0270bda00: ldr x9, [x9, #0xd50]
+ 0xfffffff0270be5d4: ldr x9, [x9, #0xd58]
  0xfffffff0270bda24: ldr x11, [x21, #0x650]
- 0xfffffff0270bda28: ldr x12, [x11, #0xd50]
+ 0xfffffff0270be5fc: ldr x12, [x11, #0xd58]
  0xfffffff0270bda40: b.ne 0xfffffff0270bde48
- 0xfffffff0270bda44: ldrb w9, [x11, #0xdc2]
+ 0xfffffff0270be618: ldrb w9, [x11, #0xdca]
  ... (15 changed ops total, truncated)
```
##### `0xfffffff0270bc240` → `0xfffffff0270bcf88` (261 → 261 instrs — refs: 'nvme_instance->allowed_functions', 'call', 'nvme.c')
```diff
  0xfffffff0270bc264: ldr x8, [x20, #0x650]
- 0xfffffff0270bc268: ldr w9, [x8, #0x14]
+ 0xfffffff0270bcfb0: ldr w9, [x8, #0x1c]
  0xfffffff0270bc26c: tbz w9, #0x9, 0xfffffff0270bc3e4
- 0xfffffff0270bc270: ldrb w9, [x8, #0x18]
+ 0xfffffff0270bcfb8: ldrb w9, [x8, #0x20]
  0xfffffff0270bc29c: bfi w10, w19, #4, #28
- 0xfffffff0270bc2a0: add x8, x8, #0x19
+ 0xfffffff0270bcfe8: add x8, x8, #0x21
  0xfffffff0270bc2c8: mov w10, #0x0
- 0xfffffff0270bc2cc: add x11, x8, #0x544
+ 0xfffffff0270bd014: add x11, x8, #0x54c
  0xfffffff0270bc300: b.ne 0xfffffff0270bc5cc
- 0xfffffff0270bc304: add x11, x9, #0x140
+ 0xfffffff0270bd04c: add x11, x9, #0x148
  0xfffffff0270bc314: str w2, [x11, x21, lsl #2]
- 0xfffffff0270bc318: add x10, x9, #0x130
+ 0xfffffff0270bd060: add x10, x9, #0x138
  0xfffffff0270bc320: add x24, x10, x21, lsl #7
- 0xfffffff0270bc324: add x9, x9, #0x120
+ 0xfffffff0270bd06c: add x9, x9, #0x128
  0xfffffff0270bc364: ldr x8, [x20, #0x650]
- 0xfffffff0270bc368: add x8, x8, #0x544
+ 0xfffffff0270bd0b0: add x8, x8, #0x54c
  0xfffffff0270bc3ac: ldr x10, [x20, #0x650]
- 0xfffffff0270bc3b0: add x10, x10, #0x19
+ 0xfffffff0270bd0f8: add x10, x10, #0x21
  0xfffffff0270bc404: add x9, x9, #0xf56
- 0xfffffff0270bc408: mov w10, #0x272
+ 0xfffffff0270bd150: mov w10, #0x273
  0xfffffff0270bc560: bl 0xfffffff0270f77b0
- 0xfffffff0270bc564: add x8, x8, #0x19
+ 0xfffffff0270bd2ac: add x8, x8, #0x21
  0xfffffff0270bc584: add x11, x11, #0xb57
- 0xfffffff0270bc588: mov w12, #0x51a
+ 0xfffffff0270bd2d0: mov w12, #0x537
  0xfffffff0270bc5c8: bl 0xfffffff0270f77b0
- 0xfffffff0270bc5cc: add x8, x9, #0x544
+ 0xfffffff0270bd314: add x8, x9, #0x54c
  0xfffffff0270bc620: add x10, x10, #0xd28
- 0xfffffff0270bc624: mov w12, #0x522
+ 0xfffffff0270bd36c: mov w12, #0x53f
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270be0ac` → `0xfffffff0270bec80` (472 → 472 instrs — refs: 'addr', 'nvme_validation.h', 'validate_nvme_page')
```diff
  0xfffffff0270be0d4: ldr x8, [x21, #0x650]
- 0xfffffff0270be0d8: ldr w9, [x8, #0x14]
+ 0xfffffff0270becac: ldr w9, [x8, #0x1c]
  0xfffffff0270be190: ldr x8, [x21, #0x650]
- 0xfffffff0270be194: add x8, x8, #0x19
+ 0xfffffff0270bed68: add x8, x8, #0x21
  0xfffffff0270be1ac: b.ne 0xfffffff0270be6f8
- 0xfffffff0270be1b0: ldrb w9, [x8, #0x18]
+ 0xfffffff0270bed84: ldrb w9, [x8, #0x20]
  0xfffffff0270be1b4: tst w9, #0x1
- 0xfffffff0270be1b8: mov w9, #0x120
- 0xfffffff0270be1bc: mov w10, #0x130
+ 0xfffffff0270bed8c: mov w9, #0x128
+ 0xfffffff0270bed90: mov w10, #0x138
  0xfffffff0270be1e8: and w10, w9, #0x1f00
- 0xfffffff0270be1ec: add x9, x8, #0x746
+ 0xfffffff0270bedc0: add x9, x8, #0x74e
  0xfffffff0270be1f0: strh w10, [x9, x22, lsl #1]
- 0xfffffff0270be1f4: ldrb w10, [x8, #0xdc2]
+ 0xfffffff0270bedc8: ldrb w10, [x8, #0xdca]
  0xfffffff0270be214: lsl x28, x22, #11
- 0xfffffff0270be218: ldr x10, [x8, #0xd60]
+ 0xfffffff0270bedec: ldr x10, [x8, #0xd68]
  0xfffffff0270be224: str x27, [sp, #0x58]
- 0xfffffff0270be228: ldr x20, [x8, #0xd58]
+ 0xfffffff0270bedfc: ldr x20, [x8, #0xd60]
  0xfffffff0270be264: b.ne 0xfffffff0270be75c
- 0xfffffff0270be268: ldr x10, [x8, #0xd68]
+ 0xfffffff0270bee3c: ldr x10, [x8, #0xd70]
  0xfffffff0270be270: b.lo 0xfffffff0270be284
- 0xfffffff0270be274: ldr x8, [x8, #0xd70]
+ 0xfffffff0270bee48: ldr x8, [x8, #0xd78]
  0xfffffff0270be2d4: ldr x8, [x24, #0x650]
- 0xfffffff0270be2d8: ldr x9, [x8, #0xd68]
+ 0xfffffff0270beeac: ldr x9, [x8, #0xd70]
  0xfffffff0270be2e0: b.lo 0xfffffff0270be2f4
- 0xfffffff0270be2e4: ldr x10, [x8, #0xd70]
+ 0xfffffff0270beeb8: ldr x10, [x8, #0xd78]
  0xfffffff0270be31c: mov x21, x20
- 0xfffffff0270be320: add x8, x8, #0x746
+ 0xfffffff0270beef4: add x8, x8, #0x74e
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270bea20` → `0xfffffff0270bf5fc` (629 → 630 instrs — refs: 'NVMe', '/defaults', 'nvme-iboot-sptm-security')
```diff
  0xfffffff0270bea8c: cmp w0, #0x1
- 0xfffffff0270bea90: b.ne 0xfffffff0270bf2e4
+ 0xfffffff0270bf66c: b.ne 0xfffffff0270bfec4
  0xfffffff0270bead8: cmp w0, #0x1
- 0xfffffff0270beadc: b.ne 0xfffffff0270bf2fc
+ 0xfffffff0270bf6b8: b.ne 0xfffffff0270bfedc
  0xfffffff0270beafc: cmp w0, #0x1
- 0xfffffff0270beb00: b.ne 0xfffffff0270bf314
+ 0xfffffff0270bf6dc: b.ne 0xfffffff0270bfef4
  0xfffffff0270beb30: cset w9, eq
- 0xfffffff0270beb34: strb w9, [x8, #0xd79]
+ 0xfffffff0270bf710: strb w9, [x8, #0xd81]
  0xfffffff0270beb60: mov w9, #0x1
- 0xfffffff0270beb64: strb w9, [x8, #0xd79]
+ 0xfffffff0270bf740: strb w9, [x8, #0xd81]
  0xfffffff0270beb6c: mov w9, #0x0
- 0xfffffff0270beb70: strb w9, [x8, #0xff1]
+ 0xfffffff0270bf74c: strb w9, [x8, #0xff9]
  0xfffffff0270beb98: ldr x9, [x23, #0x650]
- 0xfffffff0270beb9c: strb w8, [x9, #0x18]
+ 0xfffffff0270bf778: strb w8, [x9, #0x20]
  0xfffffff0270bebc8: mov w9, #0x1
- 0xfffffff0270bebcc: strb w9, [x8, #0xd78]
+ 0xfffffff0270bf7a8: strb w9, [x8, #0xd80]
  0xfffffff0270bebec: cmp w0, #0x1
- 0xfffffff0270bebf0: b.ne 0xfffffff0270bf32c
+ 0xfffffff0270bf7cc: b.ne 0xfffffff0270bff0c
  0xfffffff0270bec28: ldr x9, [x23, #0x650]
- 0xfffffff0270bec2c: strb w8, [x9, #0xdc2]
+ 0xfffffff0270bf808: strb w8, [x9, #0xdca]
  0xfffffff0270bec54: ldr x9, [x23, #0x650]
- 0xfffffff0270bec58: strb w8, [x9, #0xff0]
+ 0xfffffff0270bf834: strb w8, [x9, #0xff8]
  0xfffffff0270bec7c: cmp w0, #0x1
- 0xfffffff0270bec80: b.ne 0xfffffff0270bf344
+ 0xfffffff0270bf85c: b.ne 0xfffffff0270bff24
  0xfffffff0270bec88: cmp w8, #0x3f
- 0xfffffff0270bec8c: b.ls 0xfffffff0270bf35c
+ 0xfffffff0270bf868: b.ls 0xfffffff0270bff3c
  0xfffffff0270bec9c: cmp x8, #0xa
- 0xfffffff0270beca0: b.ls 0xfffffff0270bf374
+ 0xfffffff0270bf87c: b.ls 0xfffffff0270bff54
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270ca97c` → `0xfffffff0270cb824` (1067 → 1067 instrs — refs: 'addr', 't8110dart.c', 't8110dart_addr_to_te_phy')
```diff
  0xfffffff0270cb080: add x8, x8, #0x5fe
- 0xfffffff0270cb084: mov w9, #0x1ac9
+ 0xfffffff0270cbf2c: mov w9, #0x1b16
  0xfffffff0270cb220: add x8, x8, #0x20f
- 0xfffffff0270cb224: mov w9, #0xfaa
+ 0xfffffff0270cc0cc: mov w9, #0xfbb
  0xfffffff0270cb280: add x8, x8, #0x20f
- 0xfffffff0270cb284: mov w9, #0xf8f
+ 0xfffffff0270cc12c: mov w9, #0xfa0
  0xfffffff0270cb2c0: add x8, x8, #0x20f
- 0xfffffff0270cb2c4: mov w9, #0xf94
+ 0xfffffff0270cc16c: mov w9, #0xfa5
  0xfffffff0270cb300: add x8, x8, #0x20f
- 0xfffffff0270cb304: mov w9, #0xf9d
+ 0xfffffff0270cc1ac: mov w9, #0xfae
  0xfffffff0270cb340: add x8, x8, #0x20f
- 0xfffffff0270cb344: mov w9, #0xfa6
+ 0xfffffff0270cc1ec: mov w9, #0xfb7
  0xfffffff0270cb3b4: add x8, x8, #0x20f
- 0xfffffff0270cb3b8: mov w9, #0xff3
+ 0xfffffff0270cc260: mov w9, #0x1004
  0xfffffff0270cb428: add x8, x8, #0x20f
- 0xfffffff0270cb42c: mov w9, #0x101a
+ 0xfffffff0270cc2d4: mov w9, #0x102b
  0xfffffff0270cb488: add x8, x8, #0x20f
- 0xfffffff0270cb48c: mov w9, #0xfff
+ 0xfffffff0270cc334: mov w9, #0x1010
  0xfffffff0270cb514: add x10, x10, #0x203
- 0xfffffff0270cb518: mov w11, #0x100f
+ 0xfffffff0270cc3c0: mov w11, #0x1020
  0xfffffff0270cb62c: add x8, x8, #0x20f
- 0xfffffff0270cb630: mov w9, #0xf2e
+ 0xfffffff0270cc4d8: mov w9, #0xf3f
  0xfffffff0270cb6f8: add x8, x8, #0x217
- 0xfffffff0270cb6fc: mov w9, #0xf36
+ 0xfffffff0270cc5a4: mov w9, #0xf47
  0xfffffff0270cb76c: add x8, x8, #0x5fe
- 0xfffffff0270cb770: mov w9, #0x1ad5
+ 0xfffffff0270cc618: mov w9, #0x1b22
  0xfffffff0270cb7c4: add x8, x8, #0x20f
- 0xfffffff0270cb7c8: mov w9, #0xf52
+ 0xfffffff0270cc670: mov w9, #0xf63
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270cd9c0` → `0xfffffff0270ce868` (941 → 943 instrs — refs: '/chosen', 'debug-enabled', 'dart-clock-protection')
```diff
  0xfffffff0270ce2f0: ldr x19, [x8, #0x658]
- 0xfffffff0270ce2f4: cbz x19, 0xfffffff0270ce6a4
+ 0xfffffff0270cf19c: cbz x19, 0xfffffff0270cf554
  0xfffffff0270ce318: cmp w0, #0x1
- 0xfffffff0270ce31c: b.ne 0xfffffff0270ce6cc
+ 0xfffffff0270cf1c4: b.ne 0xfffffff0270cf57c
  0xfffffff0270ce354: cmp w8, #0x3
- 0xfffffff0270ce358: b.ls 0xfffffff0270ce704
+ 0xfffffff0270cf200: b.ls 0xfffffff0270cf5b4
  0xfffffff0270ce398: cmp w0, #0x1
- 0xfffffff0270ce39c: b.ne 0xfffffff0270ce5d4
+ 0xfffffff0270cf244: b.ne 0xfffffff0270cf484
  0xfffffff0270ce3d0: ldur w8, [x29, #-0x54]
- 0xfffffff0270ce3d4: cbz w8, 0xfffffff0270ce72c
+ 0xfffffff0270cf27c: cbz w8, 0xfffffff0270cf5dc
  0xfffffff0270ce3f4: cmp w10, w11
- 0xfffffff0270ce3f8: b.ne 0xfffffff0270ce72c
+ 0xfffffff0270cf2a0: b.ne 0xfffffff0270cf5dc
  0xfffffff0270ce404: cmp w8, #0x5
- 0xfffffff0270ce408: b.ls 0xfffffff0270ce754
+ 0xfffffff0270cf2b0: b.ls 0xfffffff0270cf604
  0xfffffff0270ce410: cmp w8, w10
- 0xfffffff0270ce414: b.hs 0xfffffff0270ce77c
+ 0xfffffff0270cf2bc: b.hs 0xfffffff0270cf62c
  0xfffffff0270ce424: ldr x8, [x21, #0x2b8]
- 0xfffffff0270ce428: cbz x8, 0xfffffff0270ce7ac
+ 0xfffffff0270cf2d0: cbz x8, 0xfffffff0270cf65c
  0xfffffff0270ce430: cmp x9, #0x4, lsl #12
- 0xfffffff0270ce434: b.hi 0xfffffff0270ce7ac
+ 0xfffffff0270cf2dc: b.hi 0xfffffff0270cf65c
  0xfffffff0270ce474: strb w8, [x9, #0x2d1]
- 0xfffffff0270ce478: b 0xfffffff0270ce5d4
+ 0xfffffff0270cf320: b 0xfffffff0270cf484
  0xfffffff0270ce4a4: cmp w8, #0x3
- 0xfffffff0270ce4a8: b.ls 0xfffffff0270ce7d0
+ 0xfffffff0270cf350: b.ls 0xfffffff0270cf680
  0xfffffff0270ce4e4: cmp w8, #0x8
- 0xfffffff0270ce4e8: b.ne 0xfffffff0270ce7f8
+ 0xfffffff0270cf390: b.ne 0xfffffff0270cf6a8
  0xfffffff0270ce528: cmp w0, #0x1
- 0xfffffff0270ce52c: b.ne 0xfffffff0270ce5d4
+ 0xfffffff0270cf3d4: b.ne 0xfffffff0270cf484
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270ce874` → `0xfffffff0270cf724` (3364 → 3378 instrs — refs: 'dart-id', 'name', 'dart-sep')
```diff
  0xfffffff0270ce8a4: stur x8, [x29, #-0x60]
- 0xfffffff0270ce8a8: cbz x1, 0xfffffff0270d14d4
+ 0xfffffff0270cf758: cbz x1, 0xfffffff0270d2398
  0xfffffff0270ce8e0: cmp w0, #0x1
- 0xfffffff0270ce8e4: b.ne 0xfffffff0270d14f0
+ 0xfffffff0270cf794: b.ne 0xfffffff0270d23b4
  0xfffffff0270ce8ec: cmp w8, #0x4
- 0xfffffff0270ce8f0: b.ne 0xfffffff0270d151c
+ 0xfffffff0270cf7a0: b.ne 0xfffffff0270d23e0
  0xfffffff0270ce8fc: cmp w21, #0x100
- 0xfffffff0270ce900: b.hs 0xfffffff0270d1550
+ 0xfffffff0270cf7b0: b.hs 0xfffffff0270d2414
  0xfffffff0270ce910: cmn w8, #0x1
- 0xfffffff0270ce914: b.ne 0xfffffff0270d1580
+ 0xfffffff0270cf7c4: b.ne 0xfffffff0270d2444
  0xfffffff0270ce934: cmp w0, #0x1
- 0xfffffff0270ce938: b.ne 0xfffffff0270d15ac
+ 0xfffffff0270cf7e8: b.ne 0xfffffff0270d2470
  0xfffffff0270ce954: ldr x9, [x11, #0x2b8]
- 0xfffffff0270ce958: cbz x9, 0xfffffff0270d15e0
+ 0xfffffff0270cf808: cbz x9, 0xfffffff0270d24a4
  0xfffffff0270ce968: cmp x8, x10
- 0xfffffff0270ce96c: b.lo 0xfffffff0270d15e0
+ 0xfffffff0270cf81c: b.lo 0xfffffff0270d24a4
  0xfffffff0270cea58: ldrb w8, [x19, #0xc13]
- 0xfffffff0270cea5c: tbnz w8, #0x0, 0xfffffff0270d188c
+ 0xfffffff0270cf90c: tbnz w8, #0x0, 0xfffffff0270d2750
  0xfffffff0270cea94: cmn w0, #0x1
- 0xfffffff0270cea98: b.eq 0xfffffff0270d15d8
+ 0xfffffff0270cf948: b.eq 0xfffffff0270d249c
  0xfffffff0270ceaa0: cmp w8, #0x4
- 0xfffffff0270ceaa4: b.ne 0xfffffff0270d1474
+ 0xfffffff0270cf954: b.ne 0xfffffff0270d2338
  0xfffffff0270ceb24: ldrb w8, [x19, #0xbfb]
- 0xfffffff0270ceb28: tbnz w8, #0x0, 0xfffffff0270d18d8
+ 0xfffffff0270cf9d8: tbnz w8, #0x0, 0xfffffff0270d279c
  0xfffffff0270ceb94: cmp w8, #0x10
- 0xfffffff0270ceb98: b.ne 0xfffffff0270d1900
+ 0xfffffff0270cfa48: b.ne 0xfffffff0270d27c4
  0xfffffff0270cec24: cmp w8, #0x4
- 0xfffffff0270cec28: b.ne 0xfffffff0270d1474
+ 0xfffffff0270cfad8: b.ne 0xfffffff0270d2338
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270e44fc` → `0xfffffff0270e5414` (224 → 222 instrs — refs: 'sptm_iommus.c', 'iommu_update_page_refcount', '%s(%s:%d) - fte(%p), fte->type(%s), current_iommu(%u)\n')
```diff
  0xfffffff0270e4510: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270e4514: cbz x8, 0xfffffff0270e471c
+ 0xfffffff0270e542c: cbz x8, 0xfffffff0270e562c
  0xfffffff0270e4528: cmp x9, #0x9
- 0xfffffff0270e452c: b.hs 0xfffffff0270e46f4
+ 0xfffffff0270e5444: b.hs 0xfffffff0270e5604
  0xfffffff0270e4544: ldrb w8, [x11]
- 0xfffffff0270e4548: tbz w8, #0x0, 0xfffffff0270e4860
+ 0xfffffff0270e5460: tbz w8, #0x0, 0xfffffff0270e5770
  0xfffffff0270e454c: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270e4550: cbz x8, 0xfffffff0270e4728
+ 0xfffffff0270e5468: cbz x8, 0xfffffff0270e5638
  0xfffffff0270e4564: cmp x12, #0x9
- 0xfffffff0270e4568: b.hs 0xfffffff0270e46f4
+ 0xfffffff0270e5480: b.hs 0xfffffff0270e5604
  0xfffffff0270e4588: lsr x12, x12, x13
- 0xfffffff0270e458c: tbz w12, #0x0, 0xfffffff0270e4734
+ 0xfffffff0270e54a4: tbz w12, #0x0, 0xfffffff0270e5644
  0xfffffff0270e4590: mrs x10, S3_6_C15_C8_0
- 0xfffffff0270e4594: cbz x10, 0xfffffff0270e4778
+ 0xfffffff0270e54ac: cbz x10, 0xfffffff0270e5688
  0xfffffff0270e45a8: cmp x11, #0x9
- 0xfffffff0270e45ac: b.hs 0xfffffff0270e4704
+ 0xfffffff0270e54c4: b.hs 0xfffffff0270e5614
  0xfffffff0270e45bc: ldrb w11, [x9, x11]
- 0xfffffff0270e45c0: tbz w11, #0x0, 0xfffffff0270e4860
+ 0xfffffff0270e54d8: tbz w11, #0x0, 0xfffffff0270e5770
  0xfffffff0270e45d4: cmp w10, #0x6
- 0xfffffff0270e45d8: b.eq 0xfffffff0270e46e4
+ 0xfffffff0270e54f0: b.eq 0xfffffff0270e55f4
  0xfffffff0270e45dc: mrs x10, S3_6_C15_C8_0
- 0xfffffff0270e45e0: cbz x10, 0xfffffff0270e4784
+ 0xfffffff0270e54f8: cbz x10, 0xfffffff0270e5694
  0xfffffff0270e45f4: cmp x11, #0x9
- 0xfffffff0270e45f8: b.hs 0xfffffff0270e4704
+ 0xfffffff0270e5510: b.hs 0xfffffff0270e5614
  0xfffffff0270e4608: ldrb w9, [x11]
- 0xfffffff0270e460c: tbz w9, #0x0, 0xfffffff0270e4860
+ 0xfffffff0270e5524: tbz w9, #0x0, 0xfffffff0270e5770
  0xfffffff0270e4620: cmp w12, #0x3
- 0xfffffff0270e4624: b.ne 0xfffffff0270e4790
+ 0xfffffff0270e553c: b.ne 0xfffffff0270e56a0
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270ea398` → `0xfffffff0270ead60` (145 → 146 instrs — refs: '/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4B', ' Assertion failed: ', 'IS_PTE_INVALID(table_base[index + i])')
```diff
  0xfffffff0270ea3bc: str x5, [sp, #0x8]
- 0xfffffff0270ea3c0: cbz x0, 0xfffffff0270ea59c
+ 0xfffffff0270ead88: cbz x0, 0xfffffff0270eaf68
  0xfffffff0270ea3c8: tst x4, #0x3fff
- 0xfffffff0270ea3cc: b.ne 0xfffffff0270ea5ac
+ 0xfffffff0270ead94: b.ne 0xfffffff0270eaf78
  0xfffffff0270ea3d0: ldr x8, [x0, #0x10]
- 0xfffffff0270ea3d4: cbnz x8, 0xfffffff0270ea5bc
+ 0xfffffff0270ead9c: cbnz x8, 0xfffffff0270eaf88
  0xfffffff0270ea3e4: ldr x27, [x0, x8]
- 0xfffffff0270ea3e8: cbz x27, 0xfffffff0270ea5cc
+ 0xfffffff0270eadb0: cbz x27, 0xfffffff0270eaf98
  0xfffffff0270ea44c: cmp x28, #0x3
- 0xfffffff0270ea450: b.eq 0xfffffff0270ea56c
+ 0xfffffff0270eae18: b.eq 0xfffffff0270eaf38
  0xfffffff0270ea45c: cmp x9, #0x1
- 0xfffffff0270ea460: b.eq 0xfffffff0270ea57c
+ 0xfffffff0270eae28: b.eq 0xfffffff0270eaf48
  0xfffffff0270ea478: tst x0, #0x3fff
- 0xfffffff0270ea47c: b.ne 0xfffffff0270ea58c
+ 0xfffffff0270eae44: b.ne 0xfffffff0270eaf58
  0xfffffff0270ea520: retab
+ 0xfffffff0270eaeec: bl 0xfffffff0270eafa8
  0xfffffff0270ea524: adrp x0, 0xfffffff027016000
- 0xfffffff0270ea528: add x0, x0, #0x68c
+ 0xfffffff0270eaef4: add x0, x0, #0xb1f
  0xfffffff0270ea534: bl 0xfffffff0270ea624
- 0xfffffff0270ea538: mov w0, #0x540
+ 0xfffffff0270eaf04: mov w0, #0x560
  0xfffffff0270ea570: add x1, x1, #0x6e9
- 0xfffffff0270ea574: mov w0, #0x558
+ 0xfffffff0270eaf40: mov w0, #0x578
  0xfffffff0270ea580: add x1, x1, #0x702
- 0xfffffff0270ea584: mov w0, #0x562
+ 0xfffffff0270eaf50: mov w0, #0x582
  0xfffffff0270ea590: add x1, x1, #0x758
- 0xfffffff0270ea594: mov w0, #0x568
+ 0xfffffff0270eaf60: mov w0, #0x588
  0xfffffff0270ea5a0: add x1, x1, #0x664
- 0xfffffff0270ea5a4: mov w0, #0x509
+ 0xfffffff0270eaf70: mov w0, #0x529
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270ea7e0` → `0xfffffff0270eb200` (1865 → 2283 instrs — refs: 'key-sptm-ctrr', 'key-xnu-ctrr', 'key-exclave-original')
```diff
  0xfffffff0270ea7fc: add x29, sp, #0x50
- 0xfffffff0270ea800: sub sp, sp, #0x110
+ 0xfffffff0270eb220: sub sp, sp, #0x190
  0xfffffff0270ea810: stur x8, [x29, #-0x60]
- 0xfffffff0270ea814: mrs x27, TPIDRRO_EL0
- 0xfffffff0270ea818: cbz x27, 0xfffffff0270ec1bc
+ 0xfffffff0270eb234: mrs x22, TPIDRRO_EL0
+ 0xfffffff0270eb238: cbz x22, 0xfffffff0270ed244
  0xfffffff0270ea81c: mov x23, x0
- 0xfffffff0270ea820: ldp x9, x8, [x27, #0x18]
+ 0xfffffff0270eb240: ldp x9, x8, [x22, #0x18]
  0xfffffff0270ea860: str w8, [x9, #0x4]
- 0xfffffff0270ea864: ldr x22, [x27, #0x70]
- 0xfffffff0270ea868: mov x0, x22
+ 0xfffffff0270eb284: ldr x27, [x22, #0x70]
+ 0xfffffff0270eb288: mov x0, x27
  0xfffffff0270ea8ac: add x1, x1, #0x7d8
- 0xfffffff0270ea8b0: add x0, x22, #0x1e4
+ 0xfffffff0270eb2d0: add x0, x27, #0x1e4
  0xfffffff0270ea8b8: bl 0xfffffff0270a6140
- 0xfffffff0270ea8bc: cbz w0, 0xfffffff0270ec3c0
+ 0xfffffff0270eb2dc: cbz w0, 0xfffffff0270ed458
  0xfffffff0270ea8c4: add x1, x1, #0x7d8
- 0xfffffff0270ea8c8: add x0, x22, #0x214
+ 0xfffffff0270eb2e8: add x0, x27, #0x214
  0xfffffff0270ea8d0: bl 0xfffffff0270a6140
- 0xfffffff0270ea8d4: cbz w0, 0xfffffff0270ec3d0
+ 0xfffffff0270eb2f4: cbz w0, 0xfffffff0270ed468
  0xfffffff0270ea8dc: add x1, x1, #0x7d8
- 0xfffffff0270ea8e0: add x0, x22, #0x244
+ 0xfffffff0270eb300: add x0, x27, #0x244
  0xfffffff0270ea8e8: bl 0xfffffff0270a6140
- 0xfffffff0270ea8ec: cbz w0, 0xfffffff0270ec3e0
+ 0xfffffff0270eb30c: cbz w0, 0xfffffff0270ed478
  0xfffffff0270ea8f4: add x1, x1, #0x7d8
- 0xfffffff0270ea8f8: add x0, x22, #0x274
+ 0xfffffff0270eb318: add x0, x27, #0x274
  0xfffffff0270ea900: bl 0xfffffff0270a6140
- 0xfffffff0270ea904: cbz w0, 0xfffffff0270ec3f0
+ 0xfffffff0270eb324: cbz w0, 0xfffffff0270ed488
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270ec504` → `0xfffffff0270ed5ac` (248 → 248 instrs — refs: 'result.status == 0', '(src != NULL) && (wkdm_scratch != NULL)', 'compressed_size > 0')
```diff
  0xfffffff0270ec764: add x1, x1, #0xd74
- 0xfffffff0270ec768: mov w0, #0xb2d
+ 0xfffffff0270ed810: mov w0, #0xb34
  0xfffffff0270ec80c: add x1, x1, #0xc30
- 0xfffffff0270ec810: mov w0, #0xb6b
+ 0xfffffff0270ed8b8: mov w0, #0xb72
  0xfffffff0270ec81c: add x1, x1, #0xc58
- 0xfffffff0270ec820: mov w0, #0xb6c
+ 0xfffffff0270ed8c8: mov w0, #0xb73
  0xfffffff0270ec82c: add x1, x1, #0xc6c
- 0xfffffff0270ec830: mov w0, #0xb75
+ 0xfffffff0270ed8d8: mov w0, #0xb7c
  0xfffffff0270ec83c: add x1, x1, #0xc85
- 0xfffffff0270ec840: mov w0, #0xb79
+ 0xfffffff0270ed8e8: mov w0, #0xb80
  0xfffffff0270ec858: add x1, x1, #0xcaf
- 0xfffffff0270ec85c: mov w0, #0xb8b
+ 0xfffffff0270ed904: mov w0, #0xb92
  0xfffffff0270ec868: add x1, x1, #0xecf
- 0xfffffff0270ec86c: mov w0, #0x1ce
+ 0xfffffff0270ed914: mov w0, #0x1ee
  0xfffffff0270ec878: add x1, x1, #0xeeb
- 0xfffffff0270ec87c: mov w0, #0x1cf
+ 0xfffffff0270ed924: mov w0, #0x1ef
  0xfffffff0270ec888: add x1, x1, #0xf07
- 0xfffffff0270ec88c: mov w0, #0x1d0
+ 0xfffffff0270ed934: mov w0, #0x1f0
  0xfffffff0270ec898: add x1, x1, #0xcf5
- 0xfffffff0270ec89c: mov w0, #0xb0c
+ 0xfffffff0270ed944: mov w0, #0xb13
  0xfffffff0270ec8a8: add x1, x1, #0xd29
- 0xfffffff0270ec8ac: mov w0, #0xb1b
+ 0xfffffff0270ed954: mov w0, #0xb22
  0xfffffff0270ec8b8: add x1, x1, #0xd4b
- 0xfffffff0270ec8bc: mov w0, #0xb1c
+ 0xfffffff0270ed964: mov w0, #0xb23
  0xfffffff0270ec8c8: add x1, x1, #0xe1f
- 0xfffffff0270ec8cc: mov w0, #0xb7f
+ 0xfffffff0270ed974: mov w0, #0xb86
  0xfffffff0270ec8d8: add x1, x1, #0x3c9
- 0xfffffff0270ec8dc: mov w0, #0x164
+ 0xfffffff0270ed984: mov w0, #0x184
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270cc73c` → `0xfffffff0270cd5e4` (705 → 705 instrs — refs: 'target_level', 'level', 'tte->raw')
```diff
  0xfffffff0270ccd08: add x8, x8, #0x4e
- 0xfffffff0270ccd0c: mov w9, #0xe2e
+ 0xfffffff0270cdbb4: mov w9, #0xe3f
  0xfffffff0270ccdec: add x8, x8, #0x20f
- 0xfffffff0270ccdf0: mov w9, #0xdaa
+ 0xfffffff0270cdc98: mov w9, #0xdbb
  0xfffffff0270cceb4: add x8, x8, #0x217
- 0xfffffff0270cceb8: mov w9, #0xdb2
+ 0xfffffff0270cdd60: mov w9, #0xdc3
  0xfffffff0270cced0: add x8, x8, #0x5fe
- 0xfffffff0270cced4: mov w9, #0x1ad5
+ 0xfffffff0270cdd7c: mov w9, #0x1b22
  0xfffffff0270ccf84: add x10, x10, #0x20f
- 0xfffffff0270ccf88: mov w11, #0xdcc
+ 0xfffffff0270cde30: mov w11, #0xddd
  0xfffffff0270ccffc: add x10, x10, #0x217
- 0xfffffff0270cd000: mov w11, #0xdd0
+ 0xfffffff0270cdea8: mov w11, #0xde1
  0xfffffff0270cd050: add x10, x10, #0x20f
- 0xfffffff0270cd054: mov w11, #0xdd4
+ 0xfffffff0270cdefc: mov w11, #0xde5
  0xfffffff0270cd11c: add x8, x8, #0x4e
- 0xfffffff0270cd120: mov w9, #0xdec
+ 0xfffffff0270cdfc8: mov w9, #0xdfd
  0xfffffff0270cd14c: add x8, x8, #0x5fe
- 0xfffffff0270cd150: mov w9, #0x1ac9
+ 0xfffffff0270cdff8: mov w9, #0x1b16
  0xfffffff0270cd1cc: add x8, x8, #0x20f
- 0xfffffff0270cd1d0: mov w9, #0xe14
+ 0xfffffff0270ce078: mov w9, #0xe25
  0xfffffff0270cd234: add x8, x8, #0x1b
- 0xfffffff0270cd238: mov w9, #0xdb6
+ 0xfffffff0270ce0e0: mov w9, #0xdc7
```
##### `0xfffffff0270e2258` → `0xfffffff0270e3170` (57 → 57 instrs)
```diff
  0xfffffff0270e2268: ldr x8, [x8, #0x1e8]
- 0xfffffff0270e226c: ldp x10, x9, [x8, #0x140]
+ 0xfffffff0270e3184: ldp x10, x9, [x8, #0x150]
  0xfffffff0270e227c: b.lo 0xfffffff0270e22f4
- 0xfffffff0270e2280: ldp x10, x9, [x8, #0x150]
+ 0xfffffff0270e3198: ldp x10, x9, [x8, #0x160]
  0xfffffff0270e2290: b.lo 0xfffffff0270e22f4
- 0xfffffff0270e2294: ldp x10, x9, [x8, #0x160]
+ 0xfffffff0270e31ac: ldp x10, x9, [x8, #0x170]
  0xfffffff0270e22a4: b.lo 0xfffffff0270e22f4
- 0xfffffff0270e22a8: ldp x10, x9, [x8, #0x170]
+ 0xfffffff0270e31c0: ldp x10, x9, [x8, #0x180]
  0xfffffff0270e22b8: b.lo 0xfffffff0270e22f4
- 0xfffffff0270e22bc: ldr x9, [x8, #0x180]
+ 0xfffffff0270e31d4: ldr x9, [x8, #0x190]
  0xfffffff0270e22c4: b.lo 0xfffffff0270e22d8
- 0xfffffff0270e22c8: ldr x10, [x8, #0x188]
+ 0xfffffff0270e31e0: ldr x10, [x8, #0x198]
  0xfffffff0270e22d4: b.lo 0xfffffff0270e22f4
- 0xfffffff0270e22d8: ldr x9, [x8, #0x190]
+ 0xfffffff0270e31f0: ldr x9, [x8, #0x1a0]
  0xfffffff0270e22e0: b.lo 0xfffffff0270e2300
- 0xfffffff0270e22e4: ldr x10, [x8, #0x198]
+ 0xfffffff0270e31fc: ldr x10, [x8, #0x1a8]
  0xfffffff0270e22fc: ret
- 0xfffffff0270e2300: ldp x10, x9, [x8, #0x118]
+ 0xfffffff0270e3218: ldp x10, x9, [x8, #0x128]
  0xfffffff0270e2310: cset w9, lo
- 0xfffffff0270e2314: ldp x10, x8, [x8, #0x128]
+ 0xfffffff0270e322c: ldp x10, x8, [x8, #0x138]
```
##### `0xfffffff0270e9be0` → `0xfffffff0270ea5a4` (121 → 122 instrs — refs: '!sptm_add_overflow(count, offset, &total_count)', '!sptm_add_overflow(page, count, &total_count)', '!sptm_add_overflow(bitmap->last_page, 1, &total_count)')
```diff
  0xfffffff0270e9d20: add x1, x1, #0x2a3
- 0xfffffff0270e9d24: mov w0, #0x39e
+ 0xfffffff0270ea6e8: mov w0, #0x3be
  0xfffffff0270e9d30: add x1, x1, #0x2d3
- 0xfffffff0270e9d34: mov w0, #0x3a9
+ 0xfffffff0270ea6f8: mov w0, #0x3c9
  0xfffffff0270e9d40: add x1, x1, #0x301
- 0xfffffff0270e9d44: mov w0, #0x3aa
+ 0xfffffff0270ea708: mov w0, #0x3ca
  0xfffffff0270e9d50: add x1, x1, #0x21e
- 0xfffffff0270e9d54: mov w0, #0x3cb
+ 0xfffffff0270ea718: mov w0, #0x3eb
  0xfffffff0270e9d60: add x1, x1, #0x26f
- 0xfffffff0270e9d64: mov w0, #0x394
+ 0xfffffff0270ea728: mov w0, #0x3b4
  0xfffffff0270e9d70: add x1, x1, #0x1f3
- 0xfffffff0270e9d74: mov w0, #0x3c2
+ 0xfffffff0270ea738: mov w0, #0x3e2
+ 0xfffffff0270ea73c: bl 0xfffffff0270ea030
  0xfffffff0270e9d7c: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9d80: add x0, x0, #0x68c
+ 0xfffffff0270ea748: add x0, x0, #0xb1f
  0xfffffff0270e9d8c: bl 0xfffffff0270ea624
- 0xfffffff0270e9d90: mov w0, #0x3d5
+ 0xfffffff0270ea758: mov w0, #0x3f5
```
</details>

#### Added Functions (3)

| New VA | Instrs | Referenced Strings |
| :--- | ---: | :--- |
| `0xfffffff0270b152c` | `38` | `uat_dekker_gate_lock`, `%s: UAT Dekker gate acquisition timed out after %llu ns (spun fo…` |
| `0xfffffff0270be030` | `197` | `pio_write_verify_llc_err_inf_nrec`, `%s: Nonrecoverable PIO error detected: vaddr: %p, value: 0x%016l…`, `nvme_instance->allowed_functions`, `call`, +14 more |
| `0xfffffff0270eafa8` | `21` | — |
