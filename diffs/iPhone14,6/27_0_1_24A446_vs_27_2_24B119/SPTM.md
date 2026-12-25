# SPTM High-Level Diff: 27.0.1 (24A446) → 27.2 (24B119)

| Property | Old | New |
| :--- | :--- | :--- |
| **Binary Name** | `sptm.t8110.release` | `sptm.t8110.release` |
| **UUID** | `EB8F0265-6796-399D-8BA4-88F1DC626AC5` | `D7CE35B7-C651-3B77-A017-1CA621CC00FA` |
| **File Size** | `1,196,064` B | `1,212,448` B |
| **Semantic Strings** | `2449` | `2475` (+30 / -4) |

## Segment & Section Deltas

| Section | Old Size | New Size | Delta |
| :--- | ---: | ---: | ---: |
| `__TEXT.__cstring` | `0x14da2` (85410) | `0x15276` (86646) | `+1236` |
| `__TEXT.__const` | `0xa74` (2676) | `0xa74` (2676) | `0` |
| `__TEXT.__binname` | `0x40` (64) | `0x40` (64) | `0` |
| `__TEXT.__chain_starts` | `0x14` (20) | `0x14` (20) | `0` |
| `__DATA_CONST.__const` | `0x7af0` (31472) | `0x7b00` (31488) | `+16` |
| `__LATE_CONST.__late_const` | `0x70840` (460864) | `0x70840` (460864) | `0` |
| `__TEXT_EXEC.__text` | `0x5b7b0` (374704) | `0x5c968` (379240) | `+4536` |
| `__TEXT_EXEC.__exc` | `0x2000` (8192) | `0x2000` (8192) | `0` |
| `__LAST.__pinst` | `0xc` (12) | `0xc` (12) | `0` |
| `__DATA.__data` | `0xf` (15) | `0xf` (15) | `0` |
| `__DATA.__auth_ptr` | `0x18` (24) | `0x18` (24) | `0` |
| `__DATA.__bss` | `0x5fa8` (24488) | `0x5fa8` (24488) | `0` |
| `__DATA.__common` | `0xb488` (46216) | `0xb488` (46216) | `0` |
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

- **Functions**: `631` → `634` (`identical=465`, `changed=166`, `added=3`, `removed=0`)

#### Changed Functions

| Old VA | New VA | Instrs (Old → New) | Changed Ops | Referenced Strings |
| :--- | :--- | :---: | ---: | :--- |
| `0xfffffff0270af4d4` | `0xfffffff0270afb68` | `1010 → 1152` | `120` | `UAT Global`, `/arm-io/sgx`, `agx-address-space-mgmt-mode`, `issue-gmmu-tlbis-at-retype`, +46 more |
| `0xfffffff0270bc1dc` | `0xfffffff0270bcd4c` | `245 → 118` | `103` | `nvme_instance->allowed_functions`, `call`, `nvme.c`, `validate_nvme_call_allowed`, +22 more |
| `0xfffffff0270abc74` | `0xfffffff0270abc74` | `259 → 364` | `101` | `uat_dekkerlock_lock`, `%s: UAT Dekker lock acquisition timed out after %llu ns (spun fo…`, `uat_dekker_gate_lock`, `%s: UAT Dekker gate acquisition timed out after %llu ns (spun fo…`, +19 more |
| `0xfffffff0270ac614` | `0xfffffff0270ac7b8` | `156 → 262` | `91` | `uat_dekkerlock_lock`, `%s: UAT Dekker lock acquisition timed out after %llu ns (spun fo…`, `uat_dekker_gate_lock`, `%s: UAT Dekker gate acquisition timed out after %llu ns (spun fo…`, +12 more |
| `0xfffffff0270ae534` | `0xfffffff0270aea24` | `191 → 296` | `91` | `uat_dekkerlock_lock`, `%s: UAT Dekker lock acquisition timed out after %llu ns (spun fo…`, `uat_dekker_gate_lock`, `%s: UAT Dekker gate acquisition timed out after %llu ns (spun fo…`, +22 more |
| `0xfffffff0270bbb1c` | `0xfffffff0270bc86c` | `160 → 91` | `33` | `nvme_instance->allowed_functions`, `call`, `nvme.c`, `validate_nvme_call_allowed`, +16 more |
| `0xfffffff0270ec688` | `0xfffffff0270ed854` | `324 → 319` | `33` | `surt_index`, `sptm_validation.h`, `validate_surt_index`, `%s(%s:%d) - %s(%#llx)\n`, +23 more |
| `0xfffffff0270bc008` | `0xfffffff0270bcbf8` | `117 → 85` | `29` | `nvme_instance->allowed_functions`, `call`, `nvme.c`, `validate_nvme_call_allowed`, +14 more |
| `0xfffffff0270dc7b0` | `0xfffffff0270dd658` | `139 → 154` | `29` | `cpu_page_tsd`, `%s: Type (%s) class of FTE (%p) does not match the type class of…`, `xnu_generic_retype_out`, `%s: %s: iommu_read_refcnt (0x%hhx) > read_refcnt(0x%x) for FTE %…`, +7 more |
| `0xfffffff0270bb768` | `0xfffffff0270bc484` | `237 → 250` | `28` | `addr`, `nvme_validation.h`, `validate_nvme_page`, `%s(%s:%d) - %s(%#llx)\n`, +23 more |
| `0xfffffff0270e56ec` | `0xfffffff0270e6018` | `306 → 325` | `27` | ` Hibernation Exit Panic: ` |
| `0xfffffff0270e5efc` | `0xfffffff0270e6878` | `192 → 192` | `26` | `/defaults`, `pmap-io-ranges`, `(addr & SPTM_PAGE_MASK) == 0`, `(len >> SPTM_PAGE_SHIFT) <= UINT32_MAX`, +3 more |
| `0xfffffff0270bbd9c` | `0xfffffff0270bc9d8` | `155 → 136` | `25` | `paddr`, `sptm_internal.h`, `enforce_paddr_managed`, `%s(%s:%d) - %s(%#llx)\n`, +17 more |
| `0xfffffff0270e8d9c` | `0xfffffff0270e9ccc` | `610 → 777` | `25` | `sptm_last_phys`, `sptm_first_phys`, `paddr`, `sptm_validation.h`, +23 more |
| `0xfffffff0270dbe20` | `0xfffffff0270dccbc` | `91 → 94` | `22` | `INVALID_FRAME_TYPE`, `cpu_page_tsd`, `%s: Type (%s) class of FTE (%p) does not match the type class of…`, `sptm_types.c`, +3 more |
| `0xfffffff0270c6b24` | `0xfffffff0270c7a24` | `575 → 534` | `19` | `pte->raw`, `cur_dva`, `sid`, `dart_id`, +27 more |
| `0xfffffff0270e3540` | `0xfffffff0270e4404` | `2132 → 1773` | `19` | `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, `Could not find device tree in handoff region`, `!(io_range->flags & HIB_PHYS_RANGE_FLAG_PROHIBITED)`, `chosen/memory-map`, +54 more |
| `0xfffffff0270b2224` | `0xfffffff0270b2b88` | `1440 → 1515` | `18` | `random-seed`, `cl4-entropy`, `/chosen`, `kernel-ctrr-to-be-enabled`, +85 more |
| `0xfffffff0270a4be4` | `0xfffffff0270a4be4` | `422 → 423` | `17` | `(null)` |
| `0xfffffff0270dd020` | `0xfffffff0270ddf04` | `262 → 256` | `17` | `sptm_types.c`, `shared_region_alloc`, `%s(%s:%d)`, `supported_geometries[stage]`, +19 more |
| `0xfffffff0270b8980` | `0xfffffff0270b9410` | `249 → 412` | `16` | `cpu_page_tsd`, `%s: Type (%s) class of FTE (%p) does not match the type class of…`, `rc32_dec`, `%s: refcnt underflow: rc %p old_value %lld value %lld`, +6 more |
| `0xfffffff0270e67b4` | `0xfffffff0270e7188` | `1877 → 2219` | `16` | `key-sptm-ctrr`, `key-xnu-ctrr`, `key-exclave-original`, `key-exclave`, +37 more |
| `0xfffffff0270ad5a4` | `0xfffffff0270ad8f0` | `192 → 297` | `15` | `uat_dekkerlock_lock`, `%s: UAT Dekker lock acquisition timed out after %llu ns (spun fo…`, `uat_dekker_gate_lock`, `%s: UAT Dekker gate acquisition timed out after %llu ns (spun fo…`, +14 more |
| `0xfffffff0270bc6d0` | `0xfffffff0270bd288` | `409 → 409` | `15` | `nvme_instance->allowed_functions`, `call`, `nvme.c`, `validate_nvme_call_allowed`, +17 more |
| `0xfffffff0270bd494` | `0xfffffff0270be04c` | `62 → 64` | `15` | `nvme_instance->allowed_functions`, `call`, `nvme.c`, `validate_nvme_call_allowed`, +1 more |
| `0xfffffff0270c6080` | `0xfffffff0270c6dc4` | `681 → 792` | `15` | `t8110dart_read_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `down`, `sptm_t8110dart_disable_clock_protection`, +38 more |
| `0xfffffff0270bb354` | `0xfffffff0270bc070` | `261 → 261` | `14` | `nvme_instance->allowed_functions`, `call`, `nvme.c`, `validate_nvme_call_allowed`, +20 more |
| `0xfffffff0270bcd34` | `0xfffffff0270bd8ec` | `472 → 472` | `14` | `addr`, `nvme_validation.h`, `validate_nvme_page`, `%s(%s:%d) - %s(%#llx)\n`, +29 more |
| `0xfffffff0270bd58c` | `0xfffffff0270be14c` | `629 → 630` | `14` | `NVMe`, `/defaults`, `nvme-iboot-sptm-security`, `/arm-io`, +29 more |
| `0xfffffff0270c4794` | `0xfffffff0270c5358` | `1408 → 1504` | `14` | `state->power_state`, `dart_id`, `t8110dart.c`, `sptm_t8110dart_powerup`, +64 more |
| `0xfffffff0270c7c40` | `0xfffffff0270c8a9c` | `1063 → 1063` | `14` | `addr`, `t8110dart.c`, `t8110dart_addr_to_te_phy`, `%s(%s:%d) - %s(%#llx)\n`, +44 more |
| `0xfffffff0270cabc4` | `0xfffffff0270cba20` | `941 → 943` | `14` | `/chosen`, `debug-enabled`, `dart-clock-protection`, `dart-ps-wr-dis-entries`, +19 more |
| `0xfffffff0270cba78` | `0xfffffff0270cc8dc` | `3364 → 3378` | `14` | `dart-id`, `name`, `dart-sep`, `txm-secure-channel-base`, +167 more |
| `0xfffffff0270e06a4` | `0xfffffff0270e1570` | `221 → 219` | `14` | `sptm_iommus.c`, `iommu_update_page_refcount`, `%s(%s:%d) - fte(%p), fte->type(%s), current_iommu(%u)\n`, `current_iommu`, +6 more |
| `0xfffffff0270e636c` | `0xfffffff0270e6ce8` | `145 → 146` | `14` | `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, ` Assertion failed: `, `IS_PTE_INVALID(table_base[index + i])`, `level < LEAF_TABLE_LEVEL`, +7 more |
| `0xfffffff0270e8508` | `0xfffffff0270e9434` | `248 → 248` | `14` | `result.status == 0`, `(src != NULL) && (wkdm_scratch != NULL)`, `compressed_size > 0`, `!is_immutable(dst_paddr)`, +10 more |
| `0xfffffff0270c9984` | `0xfffffff0270ca7e0` | `688 → 688` | `11` | `target_level`, `level`, `tte->raw`, `t8110dart.c`, +24 more |
| `0xfffffff0270e5bb4` | `0xfffffff0270e652c` | `121 → 122` | `9` | `!sptm_add_overflow(count, offset, &total_count)`, `!sptm_add_overflow(page, count, &total_count)`, `!sptm_add_overflow(bitmap->last_page, 1, &total_count)`, `!sptm_add_overflow(next_free_in_bank, bitmap_count, &total_count…`, +6 more |
| `0xfffffff0270ea7ec` | `0xfffffff0270eb9b8` | `288 → 288` | `9` | `sptm_last_phys`, `sptm_first_phys`, `user_root_pt`, `sptm_validation.h`, +13 more |
| `0xfffffff0270c5d94` | `0xfffffff0270c6ad8` | `80 → 80` | `8` | `t8110dart_set_ps_wr_dis`, `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, `%s: dart %s:%s:%d: Failed to set WR_DIS bit`, `dart_ps_wr_dis_map`, +4 more |
| `0xfffffff0270ab9e0` | `0xfffffff0270ab9e0` | `165 → 165` | `7` | `uat_instance->mode`, `info_type`, `uat_validation.c`, `validate_uat_get_info_type`, +4 more |
| `0xfffffff0270ada40` | `0xfffffff0270adf30` | `409 → 409` | `7` | `*ptep`, `ptep`, `cur_vaddr`, `state_object`, +28 more |
| `0xfffffff0270e61fc` | `0xfffffff0270e6b78` | `92 → 92` | `7` | `(hib_ctx->page_list != NULL) && (hib_ctx->next_free_page != 0)`, `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, `Invalid bitmap page attempted to be allocated`, `hib_ctx->restore_slide != 0`, +4 more |
| `0xfffffff0270c8cdc` | `0xfffffff0270c9b38` | `568 → 568` | `6` | `target_level`, `level`, `ttes[level]->raw`, `t8110dart.c`, +23 more |
| `0xfffffff0270ca930` | `0xfffffff0270cb78c` | `165 → 165` | `6` | `t8110dart.c`, `t8110dart_retype_in`, `%s(%s:%d) - new_type(%s)\n`, `dart_id`, +10 more |
| `0xfffffff0270d841c` | `0xfffffff0270d92b8` | `3344 → 3344` | `6` | `/`, `/defaults`, `pmap-io-ranges`, `dynamic iboot`, +93 more |
| `0xfffffff0270de064` | `0xfffffff0270def30` | `333 → 333` | `6` | `sptm_types.c`, `refcounts_update_page_op`, `%s(%s:%d) - pt_fte(%p), fte(%p), fte->type(%s), old_wx_refcnt(%d…`, `%s(%s:%d) - pt_fte(%p), fte(%p), fte->type(%s), old_ro_refcnt(%d…`, +12 more |
| `0xfffffff0270ed6c0` | `0xfffffff0270ee878` | `178 → 178` | `6` | `SPTM_KERNEL_ROOT_TABLE`, `max_page_count`, `page_count`, `sptm_validation.h`, +12 more |
| `0xfffffff0270ad28c` | `0xfffffff0270ad5d8` | `198 → 198` | `5` | `paddr`, `sptm_internal.h`, `enforce_paddr_managed`, `%s(%s:%d) - %s(%#llx)\n`, +15 more |
| `0xfffffff0270ad8a4` | `0xfffffff0270add94` | `103 → 103` | `5` | `maximum`, `size`, `sptm_validation.h`, `validate_size`, +8 more |
| `0xfffffff0270b1bdc` | `0xfffffff0270b2540` | `271 → 271` | `5` | `sptm_slide_region`, `%s: Number of supported PAPT ranges has been exhausted`, `bootstrap_stage_enforce_before`, `%s: Unexpected bootstrap stages reached. Expected: %p, Actual: %…`, +10 more |
| `0xfffffff0270c95bc` | `0xfffffff0270ca418` | `242 → 242` | `5` | `t8110dart_verify_sid_config`, `%s: dart %p (%s:%u): DART instance %u: SID_CONFIG[%u] 0x%08x doe…`, `t8110dart_write_dart_reg`, `t8110dart_read_dart_reg`, +17 more |
| `0xfffffff0270e029c` | `0xfffffff0270e1168` | `258 → 258` | `5` | `current_iommu`, `%s: Unexpected Dispatch ID %llu`, `sptm_iommus.c`, `iommu_register_mapping`, +12 more |
| `0xfffffff0270e88e8` | `0xfffffff0270e9814` | `86 → 86` | `5` | `cur_page_pos <= max_page_size`, `*next_page_ptr != NULL`, `(serialize != NULL) && (buffer != NULL)`, `size != 0`, +1 more |
| `0xfffffff0270eae10` | `0xfffffff0270ebfdc` | `734 → 734` | `5` | `crt_mapcnt_inc`, `release_shared_root_pt`, `release_root_pt`, `cpu_root_table_tsd`, +40 more |
| `0xfffffff0270ae830` | `0xfffffff0270aeec4` | `183 → 183` | `4` | `uat_state_get_root_table_paddr`, `%s: %d is not a valid UAT state object type when getting TTBR%d`, `*ttep`, `ttep`, +15 more |
| `0xfffffff0270c27e4` | `0xfffffff0270c33a8` | `281 → 281` | `4` | `t8110dart_verify_sid_shadow_config`, `%s: dart %p (%s:%u): DART instance %u: TTBR[%u] 0x%08x does not …`, `state`, `t8110dart.c`, +18 more |
| `0xfffffff0270c77ec` | `0xfffffff0270c8648` | `241 → 241` | `4` | `t8110dart_invalidate_tlb_by_dva`, `state`, `t8110dart_invalidate_tlb`, `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, +13 more |
| `0xfffffff0270cef08` | `0xfffffff0270cfda4` | `41 → 41` | `4` | `state`, `dart_assert_prop_size`, `/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4BE3EE…`, `%s: dart %s:%s:%d: %s == NULL`, +3 more |
| `0xfffffff0270cf0d8` | `0xfffffff0270cff74` | `720 → 720` | `4` | `apf-bypass`, `%s-%d`, `vm-base`, `vm-size`, +33 more |
| … | … | … | … | _106 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 166)</i></summary>

##### `0xfffffff0270af4d4` → `0xfffffff0270afb68` (1010 → 1152 instrs — refs: 'UAT Global', '/arm-io/sgx', 'agx-address-space-mgmt-mode')
```diff
  0xfffffff0270af51c: str x0, [x8, #0x1b8]
- 0xfffffff0270af520: cbz x0, 0xfffffff0270b02a0
+ 0xfffffff0270afbb4: cbz x0, 0xfffffff0270b0b20
  0xfffffff0270af528: ldr x19, [x8, #0x600]
- 0xfffffff0270af52c: cbz x19, 0xfffffff0270b02b8
+ 0xfffffff0270afbc0: cbz x19, 0xfffffff0270b0b38
  0xfffffff0270af54c: cmp w0, #0x1
- 0xfffffff0270af550: b.ne 0xfffffff0270b02d0
+ 0xfffffff0270afbe4: b.ne 0xfffffff0270b0b50
  0xfffffff0270af58c: cmp w8, #0x4
- 0xfffffff0270af590: b.ne 0xfffffff0270b0284
+ 0xfffffff0270afc24: b.ne 0xfffffff0270b0b04
  0xfffffff0270af5c0: cmp w8, #0x4
- 0xfffffff0270af5c4: b.ne 0xfffffff0270b0284
+ 0xfffffff0270afc58: b.ne 0xfffffff0270b0b04
  0xfffffff0270af618: cmp w8, #0x4
- 0xfffffff0270af61c: b.ne 0xfffffff0270b0284
+ 0xfffffff0270afcb0: b.ne 0xfffffff0270b0b04
  0xfffffff0270af64c: cmp w8, #0x4
- 0xfffffff0270af650: b.ne 0xfffffff0270b0284
+ 0xfffffff0270afce4: b.ne 0xfffffff0270b0b04
  0xfffffff0270af66c: adrp x9, 0xfffffff027092000
+ 0xfffffff0270afd04: ldr x9, [x9, #0x1b8]
+ 0xfffffff0270afd08: strb w8, [x9, #0x80]
+ 0xfffffff0270afd0c: str xzr, [sp, #0x80]
+ 0xfffffff0270afd10: str wzr, [sp, #0x60]
+ 0xfffffff0270afd14: ldp x4, x5, [x19]
+ 0xfffffff0270afd18: adrp x21, 0xfffffff027005000
+ 0xfffffff0270afd1c: add x21, x21, #0xc3f
+ 0xfffffff0270afd20: add x2, sp, #0x80
+ 0xfffffff0270afd24: add x3, sp, #0x60
+ 0xfffffff0270afd28: mov x0, x20
+ 0xfffffff0270afd2c: mov x1, x21
+ 0xfffffff0270afd30: bl 0xfffffff0270b142c
+ 0xfffffff0270afd34: cmp w0, #0x1
+ 0xfffffff0270afd38: b.ne 0xfffffff0270afed4
+ 0xfffffff0270afd3c: ldr w8, [sp, #0x60]
+ 0xfffffff0270afd40: cmp w8, #0x4
+ 0xfffffff0270afd44: b.ne 0xfffffff0270b0b04
+ 0xfffffff0270afd48: ldr x8, [sp, #0x80]
+ 0xfffffff0270afd4c: cbz x8, 0xfffffff0270afed4
+ 0xfffffff0270afd50: str xzr, [sp, #0x80]
+ 0xfffffff0270afd54: str wzr, [sp, #0x60]
+ 0xfffffff0270afd58: ldp x4, x5, [x19]
+ 0xfffffff0270afd5c: add x2, sp, #0x80
+ 0xfffffff0270afd60: add x3, sp, #0x60
+ 0xfffffff0270afd64: mov x0, x20
+ 0xfffffff0270afd68: mov x1, x21
+ 0xfffffff0270afd6c: bl 0xfffffff0270b142c
+ 0xfffffff0270afd70: ldr w8, [sp, #0x60]
+ 0xfffffff0270afd74: cmp w8, #0x4
+ 0xfffffff0270afd78: b.ne 0xfffffff0270b0b04
+ 0xfffffff0270afd7c: ldr x8, [sp, #0x80]
+ 0xfffffff0270afd80: ldr w8, [x8]
+ 0xfffffff0270afd84: cmp w8, #0x0
+ 0xfffffff0270afd88: cset w9, ne
+ 0xfffffff0270afd8c: adrp x10, 0xfffffff027092000
+ 0xfffffff0270afd90: ldr x22, [x10, #0x1b8]
+ 0xfffffff0270afd94: strb w9, [x22, #0x81]
+ 0xfffffff0270afd98: cbz w8, 0xfffffff0270afee0
+ 0xfffffff0270afd9c: str xzr, [sp, #0x80]
+ 0xfffffff0270afda0: str wzr, [sp, #0x60]
+ 0xfffffff0270afda4: ldp x4, x5, [x19]
+ 0xfffffff0270afda8: adrp x21, 0xfffffff027005000
+ 0xfffffff0270afdac: add x21, x21, #0xc59
+ 0xfffffff0270afdb0: add x2, sp, #0x80
+ 0xfffffff0270afdb4: add x3, sp, #0x60
+ 0xfffffff0270afdb8: mov x0, x20
+ 0xfffffff0270afdbc: mov x1, x21
+ 0xfffffff0270afdc0: bl 0xfffffff0270b142c
+ 0xfffffff0270afdc4: cmp w0, #0x1
+ 0xfffffff0270afdc8: b.ne 0xfffffff0270b0d30
+ 0xfffffff0270afdcc: ldr w8, [sp, #0x60]
+ 0xfffffff0270afdd0: cmp w8, #0x8
+ 0xfffffff0270afdd4: b.ne 0xfffffff0270b0afc
+ 0xfffffff0270afdd8: ldr x8, [sp, #0x80]
+ 0xfffffff0270afddc: cbz x8, 0xfffffff0270b0d30
+ 0xfffffff0270afde0: str xzr, [sp, #0x80]
+ 0xfffffff0270afde4: str wzr, [sp, #0x60]
+ 0xfffffff0270afde8: ldp x4, x5, [x19]
+ 0xfffffff0270afdec: add x2, sp, #0x80
+ 0xfffffff0270afdf0: add x3, sp, #0x60
+ 0xfffffff0270afdf4: mov x0, x20
+ 0xfffffff0270afdf8: mov x1, x21
+ 0xfffffff0270afdfc: bl 0xfffffff0270b142c
+ 0xfffffff0270afe00: ldr w8, [sp, #0x60]
+ 0xfffffff0270afe04: cmp w8, #0x8
+ 0xfffffff0270afe08: b.ne 0xfffffff0270b0afc
+ 0xfffffff0270afe0c: ldr x8, [sp, #0x80]
+ 0xfffffff0270afe10: ldr x21, [x8]
+ 0xfffffff0270afe14: cbz x21, 0xfffffff0270b0d30
+ 0xfffffff0270afe18: tst x21, #0x7
+ 0xfffffff0270afe1c: b.ne 0xfffffff0270b0c6c
+ 0xfffffff0270afe20: and x0, x21, #0xffffffffffffc000
+ 0xfffffff0270afe24: mov w1, #0x1
+ 0xfffffff0270afe28: mov w2, #0x0
+ 0xfffffff0270afe2c: bl 0xfffffff0270d4cd4
+ 0xfffffff0270afe30: and x8, x21, #0x3ff8
+ 0xfffffff0270afe34: add x8, x8, x0
+ 0xfffffff0270afe38: adrp x9, 0xfffffff027092000
+ 0xfffffff0270afe3c: ldr x9, [x9, #0x1b8]
+ 0xfffffff0270afe40: str x8, [x9, #0x88]
+ 0xfffffff0270afe44: str xzr, [sp, #0x80]
+ 0xfffffff0270afe48: str wzr, [sp, #0x60]
+ 0xfffffff0270afe4c: ldp x4, x5, [x19]
+ 0xfffffff0270afe50: adrp x21, 0xfffffff027005000
+ 0xfffffff0270afe54: add x21, x21, #0xd04
+ 0xfffffff0270afe58: add x2, sp, #0x80
+ 0xfffffff0270afe5c: add x3, sp, #0x60
+ 0xfffffff0270afe60: mov x0, x20
+ 0xfffffff0270afe64: mov x1, x21
+ 0xfffffff0270afe68: bl 0xfffffff0270b142c
+ 0xfffffff0270afe6c: cmp w0, #0x1
+ 0xfffffff0270afe70: b.ne 0xfffffff0270b0d48
+ 0xfffffff0270afe74: ldr w8, [sp, #0x60]
+ 0xfffffff0270afe78: cmp w8, #0x4
+ 0xfffffff0270afe7c: b.ne 0xfffffff0270b0b04
+ 0xfffffff0270afe80: ldr x8, [sp, #0x80]
+ 0xfffffff0270afe84: cbz x8, 0xfffffff0270b0d48
+ 0xfffffff0270afe88: str xzr, [sp, #0x80]
+ 0xfffffff0270afe8c: str wzr, [sp, #0x60]
+ 0xfffffff0270afe90: ldp x4, x5, [x19]
+ 0xfffffff0270afe94: add x2, sp, #0x80
+ 0xfffffff0270afe98: add x3, sp, #0x60
+ 0xfffffff0270afe9c: mov x0, x20
+ 0xfffffff0270afea0: mov x1, x21
+ 0xfffffff0270afea4: bl 0xfffffff0270b142c
+ 0xfffffff0270afea8: ldr w8, [sp, #0x60]
+ 0xfffffff0270afeac: cmp w8, #0x4
+ 0xfffffff0270afeb0: b.ne 0xfffffff0270b0b04
+ 0xfffffff0270afeb4: ldr x8, [sp, #0x80]
+ 0xfffffff0270afeb8: ldr w8, [x8]
+ 0xfffffff0270afebc: cmp w8, #0x40
+ 0xfffffff0270afec0: b.hs 0xfffffff0270b0d4c
+ 0xfffffff0270afec4: adrp x9, 0xfffffff027092000
  ... (120 changed ops total, truncated)
```
##### `0xfffffff0270bc1dc` → `0xfffffff0270bcd4c` (245 → 118 instrs — refs: 'nvme_instance->allowed_functions', 'call', 'nvme.c')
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
+ 0xfffffff0270bcd50: sub sp, sp, #0x60
+ 0xfffffff0270bcd54: stp x29, x30, [sp, #0x50]
+ 0xfffffff0270bcd58: add x29, sp, #0x50
+ 0xfffffff0270bcd5c: adrp x8, 0xfffffff027090000
+ 0xfffffff0270bcd60: ldr x10, [x8, #0x5f8]
+ 0xfffffff0270bcd64: ldr w9, [x10, #0x1c]
+ 0xfffffff0270bcd68: tbz w9, #0x5, 0xfffffff0270bcdf4
+ 0xfffffff0270bcd6c: mov w9, #0x0
+ 0xfffffff0270bcd70: add x10, x10, #0xdc5
+ 0xfffffff0270bcd74: mov w11, #0x1
+ 0xfffffff0270bcd78: casab w9, w11, [x10]
+ 0xfffffff0270bcd7c: ldr x8, [x8, #0x5f8]
+ 0xfffffff0270bcd80: cmp w9, #0x0
+ 0xfffffff0270bcd84: b.ne 0xfffffff0270bce7c
+ 0xfffffff0270bcd88: ldr w9, [x8, #0x10]
+ 0xfffffff0270bcd8c: cmp w0, w9
+ 0xfffffff0270bcd90: b.hi 0xfffffff0270bcedc
+ 0xfffffff0270bcd94: cmp w1, w9
+ 0xfffffff0270bcd98: b.hi 0xfffffff0270bcee4
+ 0xfffffff0270bcd9c: orr w9, w0, w1, lsl #16
+ 0xfffffff0270bcda0: ldr w10, [x8, #0xda8]
+ 0xfffffff0270bcda4: cmn w10, #0x1
+ 0xfffffff0270bcda8: ccmp w9, w10, #0x4, ne
+ 0xfffffff0270bcdac: b.ne 0xfffffff0270bce44
+ 0xfffffff0270bcdb0: str w9, [x8, #0xda8]
+ 0xfffffff0270bcdb4: stp w0, w1, [x8, #0x14]
+ 0xfffffff0270bcdb8: ldr x10, [x8, #0xd88]
+ 0xfffffff0270bcdbc: str w9, [x10, #0x1210]
+ 0xfffffff0270bcdc0: ldrb w9, [x8, #0xd81]
+ 0xfffffff0270bcdc4: tbz w9, #0x0, 0xfffffff0270bcdd4
+ 0xfffffff0270bcdc8: ldr w9, [x8, #0x1c]
+ 0xfffffff0270bcdcc: orr w9, w9, #0x80
+ 0xfffffff0270bcdd0: str w9, [x8, #0x1c]
+ 0xfffffff0270bcdd4: add x8, x8, #0xdc5
  ... (103 changed ops total, truncated)
```
##### `0xfffffff0270abc74` → `0xfffffff0270abc74` (259 → 364 instrs — refs: 'uat_dekkerlock_lock', '%s: UAT Dekker lock acquisition timed out after %llu ns (spu', 'uat_dekker_gate_lock')
```diff
  0xfffffff0270abc9c: cmp w20, #0x40
- 0xfffffff0270abca0: b.hs 0xfffffff0270abe94
+ 0xfffffff0270abca0: b.hs 0xfffffff0270ac020
  0xfffffff0270abca8: ldr x8, [x21, #0x1b8]
- 0xfffffff0270abcac: ldr x8, [x8, #0x138]
+ 0xfffffff0270abcac: ldr x8, [x8, #0x148]
  0xfffffff0270abcbc: ldr w8, [x8, x9]
- 0xfffffff0270abcc0: cbnz w8, 0xfffffff0270abee0
+ 0xfffffff0270abcc0: cbnz w8, 0xfffffff0270ac06c
  0xfffffff0270abcc4: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270abcc8: cbz x8, 0xfffffff0270abf34
+ 0xfffffff0270abcc8: cbz x8, 0xfffffff0270ac0c0
  0xfffffff0270abcf8: cmp w10, #0x0
- 0xfffffff0270abcfc: b.ne 0xfffffff0270ac020
+ 0xfffffff0270abcfc: b.ne 0xfffffff0270ac1c4
  0xfffffff0270abd08: ldrb w10, [x9]
- 0xfffffff0270abd0c: tbz w10, #0x0, 0xfffffff0270abf3c
+ 0xfffffff0270abd0c: tbz w10, #0x0, 0xfffffff0270ac0c8
  0xfffffff0270abd10: ldr x10, [x9, #0x8]
- 0xfffffff0270abd14: tbz w10, #0x0, 0xfffffff0270abf3c
+ 0xfffffff0270abd14: tbz w10, #0x0, 0xfffffff0270ac0c8
  0xfffffff0270abd50: tbz w9, #0x0, 0xfffffff0270abd68
- 0xfffffff0270abd54: add x8, x8, #0x82
+ 0xfffffff0270abd54: add x8, x8, #0x92
  0xfffffff0270abd84: tst w9, w10
- 0xfffffff0270abd88: b.eq 0xfffffff0270abfec
+ 0xfffffff0270abd88: b.eq 0xfffffff0270ac178
  0xfffffff0270abd8c: ldr x9, [x21, #0x1b8]
- 0xfffffff0270abd90: ldrb w9, [x9, #0x1a0]
+ 0xfffffff0270abd90: ldrb w9, [x9, #0x1b0]
  0xfffffff0270abdb4: cmp w8, #0x40
- 0xfffffff0270abdb8: b.hs 0xfffffff0270ac004
+ 0xfffffff0270abdb8: b.hs 0xfffffff0270ac190
  0xfffffff0270abdc4: dsb osh
- 0xfffffff0270abdc8: ldr x8, [x21, #0x1b8]
- 0xfffffff0270abdcc: ldrb w9, [x8, #0x80]
- 0xfffffff0270abdd0: tbz w9, #0x0, 0xfffffff0270abdf0
- 0xfffffff0270abdd4: add x8, x8, #0x82
+ 0xfffffff0270abdc8: ldr x9, [x21, #0x1b8]
+ 0xfffffff0270abdcc: ldrb w8, [x9, #0x81]
+ 0xfffffff0270abdd0: tbz w8, #0x0, 0xfffffff0270abf24
+ 0xfffffff0270abdd4: ldr x9, [x9, #0x148]
+ 0xfffffff0270abdd8: mrs x8, DAIF
+ 0xfffffff0270abddc: mvn w10, w8
+ 0xfffffff0270abde0: tst x10, #0x1c0
+ 0xfffffff0270abde4: b.eq 0xfffffff0270abdec
+ 0xfffffff0270abde8: msr DAIFSet, #0x7
+ 0xfffffff0270abdec: dsb sy
+ 0xfffffff0270abdf0: mrs x11, S3_4_C15_C10_6
+ 0xfffffff0270abdf4: mrs x10, CNTFRQ_EL0
+ 0xfffffff0270abdf8: and x12, x10, #0xfffffff8
+ 0xfffffff0270abdfc: mov x10, #0x2197
+ 0xfffffff0270abe00: movk x10, #0x758e, lsl #16
+ 0xfffffff0270abe04: movk x10, #0x1b71, lsl #32
+ 0xfffffff0270abe08: movk x10, #0xd, lsl #48
+ 0xfffffff0270abe0c: umulh x12, x12, x10
+ 0xfffffff0270abe10: add x11, x12, x11
+ 0xfffffff0270abe14: mov w12, #0x1
+ 0xfffffff0270abe18: b 0xfffffff0270abe2c
+ 0xfffffff0270abe1c: dsb sy
+ 0xfffffff0270abe20: mrs x13, S3_4_C15_C10_6
+ 0xfffffff0270abe24: subs x13, x13, x11
+ 0xfffffff0270abe28: b.hi 0xfffffff0270abfec
+ 0xfffffff0270abe2c: ldr x13, [x21, #0x1b8]
+ 0xfffffff0270abe30: ldrb w14, [x13, #0x91]!
+ 0xfffffff0270abe34: tbnz w14, #0x0, 0xfffffff0270abe1c
+ 0xfffffff0270abe38: mov w14, #0x0
+ 0xfffffff0270abe3c: casab w14, w12, [x13]
+ 0xfffffff0270abe40: cmp w14, #0x0
+ 0xfffffff0270abe44: b.ne 0xfffffff0270abe1c
+ 0xfffffff0270abe48: mov w12, #0x1
+ 0xfffffff0270abe4c: strb w12, [x9, #0x10]
+ 0xfffffff0270abe50: dmb sy
+ 0xfffffff0270abe54: b 0xfffffff0270abe70
+ 0xfffffff0270abe58: strb w12, [x9, #0x10]
+ 0xfffffff0270abe5c: dmb sy
+ 0xfffffff0270abe60: dsb sy
+ 0xfffffff0270abe64: mrs x13, S3_4_C15_C10_6
+ 0xfffffff0270abe68: subs x13, x13, x11
+ 0xfffffff0270abe6c: b.hi 0xfffffff0270abea4
+ 0xfffffff0270abe70: ldrb w13, [x9, #0x11]
+ 0xfffffff0270abe74: tbz w13, #0x0, 0xfffffff0270abed8
+ 0xfffffff0270abe78: ldr w13, [x9, #0x14]
+ 0xfffffff0270abe7c: cmp w13, #0x1
+ 0xfffffff0270abe80: b.ne 0xfffffff0270abe60
+ 0xfffffff0270abe84: strb wzr, [x9, #0x10]
+ 0xfffffff0270abe88: ldr w13, [x9, #0x14]
+ 0xfffffff0270abe8c: cmp w13, #0x1
+ 0xfffffff0270abe90: b.ne 0xfffffff0270abe58
+ 0xfffffff0270abe94: dsb sy
+ 0xfffffff0270abe98: mrs x13, S3_4_C15_C10_6
+ 0xfffffff0270abe9c: subs x13, x13, x11
+ 0xfffffff0270abea0: b.ls 0xfffffff0270abe88
+ 0xfffffff0270abea4: mrs x8, CNTFRQ_EL0
+ 0xfffffff0270abea8: and x8, x8, #0xfffffff8
+ 0xfffffff0270abeac: umulh x8, x8, x10
+ 0xfffffff0270abeb0: add x8, x13, x8
+ 0xfffffff0270abeb4: mov w9, #0xd40
+ 0xfffffff0270abeb8: movk w9, #0x3, lsl #16
+ 0xfffffff0270abebc: adrp x10, 0xfffffff027005000
+ 0xfffffff0270abec0: add x10, x10, #0xb31
+ 0xfffffff0270abec4: stp x10, x9, [sp]
+ 0xfffffff0270abec8: str x8, [sp, #0x10]
+ 0xfffffff0270abecc: adrp x0, 0xfffffff027005000
+ 0xfffffff0270abed0: add x0, x0, #0xae2
+ 0xfffffff0270abed4: bl 0xfffffff0270f46b4
+ 0xfffffff0270abed8: dmb sy
+ 0xfffffff0270abedc: ldrb w10, [x9, #0x648]
+ 0xfffffff0270abee0: tbz w10, #0x0, 0xfffffff0270abefc
+ 0xfffffff0270abee4: ldr x10, [x21, #0x1b8]
+ 0xfffffff0270abee8: ldr x11, [x10, #0x88]
+ 0xfffffff0270abeec: ldr x11, [x11]
+ 0xfffffff0270abef0: ldrb w10, [x10, #0x90]
+ 0xfffffff0270abef4: lsr x10, x11, x10
+ 0xfffffff0270abef8: tbnz w10, #0x0, 0xfffffff0270ac1ac
+ 0xfffffff0270abefc: dmb sy
+ 0xfffffff0270abf00: mov w10, #0x1
+ 0xfffffff0270abf04: str w10, [x9, #0x14]
+ 0xfffffff0270abf08: strb wzr, [x9, #0x10]
+ 0xfffffff0270abf0c: ldr x9, [x21, #0x1b8]
+ 0xfffffff0270abf10: stlurb wzr, [x9, #0x91]
+ 0xfffffff0270abf14: cmp x8, #0x1c0
+ 0xfffffff0270abf18: b.eq 0xfffffff0270abf24
+ 0xfffffff0270abf1c: msr DAIF, x8
+ 0xfffffff0270abf20: ldr x9, [x21, #0x1b8]
+ 0xfffffff0270abf24: ldrb w8, [x9, #0x80]
+ 0xfffffff0270abf28: tbz w8, #0x0, 0xfffffff0270abf48
+ 0xfffffff0270abf2c: add x8, x9, #0x92
  ... (101 changed ops total, truncated)
```
##### `0xfffffff0270ac614` → `0xfffffff0270ac7b8` (156 → 262 instrs — refs: 'uat_dekkerlock_lock', '%s: UAT Dekker lock acquisition timed out after %llu ns (spu', 'uat_dekker_gate_lock')
```diff
  0xfffffff0270ac64c: cmp w8, #0x1
- 0xfffffff0270ac650: b.ne 0xfffffff0270ac6f8
+ 0xfffffff0270ac7f4: b.ne 0xfffffff0270ac9f8
  0xfffffff0270ac670: bl 0xfffffff0270ac884
- 0xfffffff0270ac674: tbnz w0, #0x0, 0xfffffff0270ac774
+ 0xfffffff0270ac818: tbnz w0, #0x0, 0xfffffff0270aca74
  0xfffffff0270ac688: ldr x9, [x9, #0x1b8]
- 0xfffffff0270ac68c: ldr x9, [x9, #0x1b8]
+ 0xfffffff0270ac830: ldr x9, [x9, #0x1c8]
  0xfffffff0270ac690: cmp x8, x9
- 0xfffffff0270ac694: b.eq 0xfffffff0270ac774
+ 0xfffffff0270ac838: b.eq 0xfffffff0270aca74
  0xfffffff0270ac6e0: dsb osh
+ 0xfffffff0270ac888: adrp x8, 0xfffffff027092000
+ 0xfffffff0270ac88c: ldr x9, [x8, #0x1b8]
+ 0xfffffff0270ac890: ldrb w10, [x9, #0x81]
+ 0xfffffff0270ac894: tbz w10, #0x0, 0xfffffff0270ac9e4
+ 0xfffffff0270ac898: ldr x10, [x9, #0x148]
+ 0xfffffff0270ac89c: mrs x9, DAIF
+ 0xfffffff0270ac8a0: mvn w11, w9
+ 0xfffffff0270ac8a4: tst x11, #0x1c0
+ 0xfffffff0270ac8a8: b.eq 0xfffffff0270ac8b0
+ 0xfffffff0270ac8ac: msr DAIFSet, #0x7
+ 0xfffffff0270ac8b0: dsb sy
+ 0xfffffff0270ac8b4: mrs x12, S3_4_C15_C10_6
+ 0xfffffff0270ac8b8: mrs x11, CNTFRQ_EL0
+ 0xfffffff0270ac8bc: and x13, x11, #0xfffffff8
+ 0xfffffff0270ac8c0: mov x11, #0x2197
+ 0xfffffff0270ac8c4: movk x11, #0x758e, lsl #16
+ 0xfffffff0270ac8c8: movk x11, #0x1b71, lsl #32
+ 0xfffffff0270ac8cc: movk x11, #0xd, lsl #48
+ 0xfffffff0270ac8d0: umulh x13, x13, x11
+ 0xfffffff0270ac8d4: add x12, x13, x12
+ 0xfffffff0270ac8d8: mov w13, #0x1
+ 0xfffffff0270ac8dc: b 0xfffffff0270ac8f0
+ 0xfffffff0270ac8e0: dsb sy
+ 0xfffffff0270ac8e4: mrs x14, S3_4_C15_C10_6
+ 0xfffffff0270ac8e8: subs x14, x14, x12
+ 0xfffffff0270ac8ec: b.hi 0xfffffff0270acadc
+ 0xfffffff0270ac8f0: ldr x14, [x8, #0x1b8]
+ 0xfffffff0270ac8f4: ldrb w15, [x14, #0x91]!
+ 0xfffffff0270ac8f8: tbnz w15, #0x0, 0xfffffff0270ac8e0
+ 0xfffffff0270ac8fc: mov w15, #0x0
+ 0xfffffff0270ac900: casab w15, w13, [x14]
+ 0xfffffff0270ac904: cmp w15, #0x0
+ 0xfffffff0270ac908: b.ne 0xfffffff0270ac8e0
+ 0xfffffff0270ac90c: mov w13, #0x1
+ 0xfffffff0270ac910: strb w13, [x10, #0x10]
+ 0xfffffff0270ac914: dmb sy
+ 0xfffffff0270ac918: b 0xfffffff0270ac934
+ 0xfffffff0270ac91c: strb w13, [x10, #0x10]
+ 0xfffffff0270ac920: dmb sy
+ 0xfffffff0270ac924: dsb sy
+ 0xfffffff0270ac928: mrs x14, S3_4_C15_C10_6
+ 0xfffffff0270ac92c: subs x14, x14, x12
+ 0xfffffff0270ac930: b.hi 0xfffffff0270ac968
+ 0xfffffff0270ac934: ldrb w14, [x10, #0x11]
+ 0xfffffff0270ac938: tbz w14, #0x0, 0xfffffff0270ac99c
+ 0xfffffff0270ac93c: ldr w14, [x10, #0x14]
+ 0xfffffff0270ac940: cmp w14, #0x1
+ 0xfffffff0270ac944: b.ne 0xfffffff0270ac924
+ 0xfffffff0270ac948: strb wzr, [x10, #0x10]
+ 0xfffffff0270ac94c: ldr w14, [x10, #0x14]
+ 0xfffffff0270ac950: cmp w14, #0x1
+ 0xfffffff0270ac954: b.ne 0xfffffff0270ac91c
+ 0xfffffff0270ac958: dsb sy
+ 0xfffffff0270ac95c: mrs x14, S3_4_C15_C10_6
+ 0xfffffff0270ac960: subs x14, x14, x12
+ 0xfffffff0270ac964: b.ls 0xfffffff0270ac94c
+ 0xfffffff0270ac968: mrs x8, CNTFRQ_EL0
+ 0xfffffff0270ac96c: and x8, x8, #0xfffffff8
+ 0xfffffff0270ac970: umulh x8, x8, x11
+ 0xfffffff0270ac974: add x8, x14, x8
+ 0xfffffff0270ac978: mov w9, #0xd40
+ 0xfffffff0270ac97c: movk w9, #0x3, lsl #16
+ 0xfffffff0270ac980: adrp x10, 0xfffffff027005000
+ 0xfffffff0270ac984: add x10, x10, #0xb31
+ 0xfffffff0270ac988: stp x10, x9, [sp]
+ 0xfffffff0270ac98c: str x8, [sp, #0x10]
+ 0xfffffff0270ac990: adrp x0, 0xfffffff027005000
+ 0xfffffff0270ac994: add x0, x0, #0xae2
+ 0xfffffff0270ac998: bl 0xfffffff0270f46b4
+ 0xfffffff0270ac99c: dmb sy
+ 0xfffffff0270ac9a0: ldrb w11, [x10, #0x648]
+ 0xfffffff0270ac9a4: tbz w11, #0x0, 0xfffffff0270ac9c0
+ 0xfffffff0270ac9a8: ldr x11, [x8, #0x1b8]
+ 0xfffffff0270ac9ac: ldr x12, [x11, #0x88]
+ 0xfffffff0270ac9b0: ldr x12, [x12]
+ 0xfffffff0270ac9b4: ldrb w11, [x11, #0x90]
+ 0xfffffff0270ac9b8: lsr x11, x12, x11
+ 0xfffffff0270ac9bc: tbnz w11, #0x0, 0xfffffff0270acbb8
+ 0xfffffff0270ac9c0: dmb sy
+ 0xfffffff0270ac9c4: mov w11, #0x1
+ 0xfffffff0270ac9c8: str w11, [x10, #0x14]
+ 0xfffffff0270ac9cc: strb wzr, [x10, #0x10]
+ 0xfffffff0270ac9d0: ldr x8, [x8, #0x1b8]
+ 0xfffffff0270ac9d4: stlurb wzr, [x8, #0x91]
+ 0xfffffff0270ac9d8: cmp x9, #0x1c0
+ 0xfffffff0270ac9dc: b.eq 0xfffffff0270ac9e4
+ 0xfffffff0270ac9e0: msr DAIF, x9
  ... (91 changed ops total, truncated)
```
##### `0xfffffff0270ae534` → `0xfffffff0270aea24` (191 → 296 instrs — refs: 'uat_dekkerlock_lock', '%s: UAT Dekker lock acquisition timed out after %llu ns (spu', 'uat_dekker_gate_lock')
```diff
  0xfffffff0270ae588: cmp w8, #0xfd
- 0xfffffff0270ae58c: b.ls 0xfffffff0270ae7f0
+ 0xfffffff0270aea7c: b.ls 0xfffffff0270aee84
  0xfffffff0270ae59c: ldr x8, [x23, #0x1b8]
- 0xfffffff0270ae5a0: ldrb w8, [x8, #0x1a1]
+ 0xfffffff0270aea90: ldrb w8, [x8, #0x1b1]
  0xfffffff0270ae5bc: tst w11, w10
- 0xfffffff0270ae5c0: b.eq 0xfffffff0270ae6c4
+ 0xfffffff0270aeab0: b.eq 0xfffffff0270aed40
  0xfffffff0270ae5ec: tst x9, #0x3
- 0xfffffff0270ae5f0: b.ne 0xfffffff0270ae6e0
+ 0xfffffff0270aeae0: b.ne 0xfffffff0270aed5c
  0xfffffff0270ae620: dsb osh
+ 0xfffffff0270aeb14: ldr x9, [x23, #0x1b8]
+ 0xfffffff0270aeb18: ldrb w8, [x9, #0x81]
+ 0xfffffff0270aeb1c: tbz w8, #0x0, 0xfffffff0270aec70
+ 0xfffffff0270aeb20: ldr x9, [x9, #0x148]
+ 0xfffffff0270aeb24: mrs x8, DAIF
+ 0xfffffff0270aeb28: mvn w10, w8
+ 0xfffffff0270aeb2c: tst x10, #0x1c0
+ 0xfffffff0270aeb30: b.eq 0xfffffff0270aeb38
+ 0xfffffff0270aeb34: msr DAIFSet, #0x7
+ 0xfffffff0270aeb38: dsb sy
+ 0xfffffff0270aeb3c: mrs x11, S3_4_C15_C10_6
+ 0xfffffff0270aeb40: mrs x10, CNTFRQ_EL0
+ 0xfffffff0270aeb44: and x12, x10, #0xfffffff8
+ 0xfffffff0270aeb48: mov x10, #0x2197
+ 0xfffffff0270aeb4c: movk x10, #0x758e, lsl #16
+ 0xfffffff0270aeb50: movk x10, #0x1b71, lsl #32
+ 0xfffffff0270aeb54: movk x10, #0xd, lsl #48
+ 0xfffffff0270aeb58: umulh x12, x12, x10
+ 0xfffffff0270aeb5c: add x11, x12, x11
+ 0xfffffff0270aeb60: mov w12, #0x1
+ 0xfffffff0270aeb64: b 0xfffffff0270aeb78
+ 0xfffffff0270aeb68: dsb sy
+ 0xfffffff0270aeb6c: mrs x13, S3_4_C15_C10_6
+ 0xfffffff0270aeb70: subs x13, x13, x11
+ 0xfffffff0270aeb74: b.hi 0xfffffff0270aed0c
+ 0xfffffff0270aeb78: ldr x13, [x23, #0x1b8]
+ 0xfffffff0270aeb7c: ldrb w14, [x13, #0x91]!
+ 0xfffffff0270aeb80: tbnz w14, #0x0, 0xfffffff0270aeb68
+ 0xfffffff0270aeb84: mov w14, #0x0
+ 0xfffffff0270aeb88: casab w14, w12, [x13]
+ 0xfffffff0270aeb8c: cmp w14, #0x0
+ 0xfffffff0270aeb90: b.ne 0xfffffff0270aeb68
+ 0xfffffff0270aeb94: mov w12, #0x1
+ 0xfffffff0270aeb98: strb w12, [x9, #0x10]
+ 0xfffffff0270aeb9c: dmb sy
+ 0xfffffff0270aeba0: b 0xfffffff0270aebbc
+ 0xfffffff0270aeba4: strb w12, [x9, #0x10]
+ 0xfffffff0270aeba8: dmb sy
+ 0xfffffff0270aebac: dsb sy
+ 0xfffffff0270aebb0: mrs x13, S3_4_C15_C10_6
+ 0xfffffff0270aebb4: subs x13, x13, x11
+ 0xfffffff0270aebb8: b.hi 0xfffffff0270aebf0
+ 0xfffffff0270aebbc: ldrb w13, [x9, #0x11]
+ 0xfffffff0270aebc0: tbz w13, #0x0, 0xfffffff0270aec24
+ 0xfffffff0270aebc4: ldr w13, [x9, #0x14]
+ 0xfffffff0270aebc8: cmp w13, #0x1
+ 0xfffffff0270aebcc: b.ne 0xfffffff0270aebac
+ 0xfffffff0270aebd0: strb wzr, [x9, #0x10]
+ 0xfffffff0270aebd4: ldr w13, [x9, #0x14]
+ 0xfffffff0270aebd8: cmp w13, #0x1
+ 0xfffffff0270aebdc: b.ne 0xfffffff0270aeba4
+ 0xfffffff0270aebe0: dsb sy
+ 0xfffffff0270aebe4: mrs x13, S3_4_C15_C10_6
+ 0xfffffff0270aebe8: subs x13, x13, x11
+ 0xfffffff0270aebec: b.ls 0xfffffff0270aebd4
+ 0xfffffff0270aebf0: mrs x8, CNTFRQ_EL0
+ 0xfffffff0270aebf4: and x8, x8, #0xfffffff8
+ 0xfffffff0270aebf8: umulh x8, x8, x10
+ 0xfffffff0270aebfc: add x8, x13, x8
+ 0xfffffff0270aec00: mov w9, #0xd40
+ 0xfffffff0270aec04: movk w9, #0x3, lsl #16
+ 0xfffffff0270aec08: adrp x10, 0xfffffff027005000
+ 0xfffffff0270aec0c: add x10, x10, #0xb31
+ 0xfffffff0270aec10: stp x10, x9, [sp]
+ 0xfffffff0270aec14: str x8, [sp, #0x10]
+ 0xfffffff0270aec18: adrp x0, 0xfffffff027005000
+ 0xfffffff0270aec1c: add x0, x0, #0xae2
+ 0xfffffff0270aec20: bl 0xfffffff0270f46b4
+ 0xfffffff0270aec24: dmb sy
+ 0xfffffff0270aec28: ldrb w10, [x9, #0x648]
+ 0xfffffff0270aec2c: tbz w10, #0x0, 0xfffffff0270aec48
+ 0xfffffff0270aec30: ldr x10, [x23, #0x1b8]
+ 0xfffffff0270aec34: ldr x11, [x10, #0x88]
+ 0xfffffff0270aec38: ldr x11, [x11]
+ 0xfffffff0270aec3c: ldrb w10, [x10, #0x90]
+ 0xfffffff0270aec40: lsr x10, x11, x10
+ 0xfffffff0270aec44: tbnz w10, #0x0, 0xfffffff0270aee6c
+ 0xfffffff0270aec48: dmb sy
+ 0xfffffff0270aec4c: mov w10, #0x1
+ 0xfffffff0270aec50: str w10, [x9, #0x14]
+ 0xfffffff0270aec54: strb wzr, [x9, #0x10]
+ 0xfffffff0270aec58: ldr x9, [x23, #0x1b8]
+ 0xfffffff0270aec5c: stlurb wzr, [x9, #0x91]
+ 0xfffffff0270aec60: cmp x8, #0x1c0
+ 0xfffffff0270aec64: b.eq 0xfffffff0270aec70
+ 0xfffffff0270aec68: msr DAIF, x8
+ 0xfffffff0270aec6c: ldr x9, [x23, #0x1b8]
  ... (91 changed ops total, truncated)
```
##### `0xfffffff0270bbb1c` → `0xfffffff0270bc86c` (160 → 91 instrs — refs: 'nvme_instance->allowed_functions', 'call', 'nvme.c')
```diff
  0xfffffff0270bbb2c: add x29, sp, #0x60
- 0xfffffff0270bbb30: adrp x20, 0xfffffff027090000
- 0xfffffff0270bbb34: ldr x9, [x20, #0x5f8]
- 0xfffffff0270bbb38: ldr w8, [x9, #0x14]
- 0xfffffff0270bbb3c: tbz w8, #0x7, 0xfffffff0270bbc18
+ 0xfffffff0270bc880: adrp x19, 0xfffffff027090000
+ 0xfffffff0270bc884: ldr x9, [x19, #0x5f8]
+ 0xfffffff0270bc888: ldr w8, [x9, #0x1c]
+ 0xfffffff0270bc88c: tbz w8, #0x7, 0xfffffff0270bc90c
  0xfffffff0270bbb40: mov w10, #0x0
- 0xfffffff0270bbb44: add x8, x9, #0xdbf
+ 0xfffffff0270bc894: add x8, x9, #0xdc7
  0xfffffff0270bbb4c: casab w10, w9, [x8]
- 0xfffffff0270bbb50: ldr x8, [x20, #0x5f8]
+ 0xfffffff0270bc8a0: ldr x8, [x19, #0x5f8]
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
+ 0xfffffff0270bc8a8: b.ne 0xfffffff0270bc978
+ 0xfffffff0270bc8ac: ldr w9, [x8, #0x18]
+ 0xfffffff0270bc8b0: add w9, w9, #0x1
+ 0xfffffff0270bc8b4: ubfiz x2, x9, #4, #32
+ 0xfffffff0270bc8b8: add x1, x8, #0xdb8
  ... (33 changed ops total, truncated)
```
##### `0xfffffff0270ec688` → `0xfffffff0270ed854` (324 → 319 instrs — refs: 'surt_index', 'sptm_validation.h', 'validate_surt_index')
```diff
  0xfffffff0270ec6c0: cmp w8, #0xf
- 0xfffffff0270ec6c4: b.hs 0xfffffff0270ec91c
+ 0xfffffff0270ed890: b.hs 0xfffffff0270eda80
  0xfffffff0270ec6f4: ldapr x9, [x9]
- 0xfffffff0270ec6f8: tbz w9, #0x8, 0xfffffff0270ec958
+ 0xfffffff0270ed8c4: tbz w9, #0x8, 0xfffffff0270edabc
  0xfffffff0270ec788: cmp w9, #0x0
- 0xfffffff0270ec78c: b.ne 0xfffffff0270ec970
+ 0xfffffff0270ed958: b.ne 0xfffffff0270edad4
  0xfffffff0270ec790: ldrb w9, [x24, #0x10]
- 0xfffffff0270ec794: tbnz w9, #0x0, 0xfffffff0270ec9c4
+ 0xfffffff0270ed960: tbnz w9, #0x0, 0xfffffff0270edb28
  0xfffffff0270ec7c0: cmp w9, #0x7
- 0xfffffff0270ec7c4: b.ne 0xfffffff0270eca08
+ 0xfffffff0270ed990: b.ne 0xfffffff0270edb6c
  0xfffffff0270ec7e4: and x8, x22, #0xff
- 0xfffffff0270ec7e8: cmp w9, #0x1
- 0xfffffff0270ec7ec: b.hi 0xfffffff0270ec8c8
- 0xfffffff0270ec7f0: cmp w8, #0x1
- 0xfffffff0270ec7f4: b.ne 0xfffffff0270ec804
- 0xfffffff0270ec7f8: adrp x9, 0xfffffff027092000
- 0xfffffff0270ec7fc: ldrb w9, [x9, #0x1e8]
- 0xfffffff0270ec800: tbz w9, #0x0, 0xfffffff0270ec8c8
+ 0xfffffff0270ed9b4: cmp w9, #0x2
+ 0xfffffff0270ed9b8: b.hs 0xfffffff0270edba4
  0xfffffff0270ec8c4: retab
- 0xfffffff0270ec8c8: mov w9, #0x3
- 0xfffffff0270ec8cc: str x9, [sp, #0x40]
- 0xfffffff0270ec8d0: adrp x9, 0xfffffff027018000
- 0xfffffff0270ec8d4: add x9, x9, #0xcdd
- 0xfffffff0270ec8d8: adrp x10, 0xfffffff027018000
- 0xfffffff0270ec8dc: add x10, x10, #0xcd7
- 0xfffffff0270ec8e0: stp xzr, x9, [sp, #0x30]
- 0xfffffff0270ec8e4: stp x8, x10, [sp, #0x20]
- 0xfffffff0270ec8e8: adrp x8, 0xfffffff027017000
- 0xfffffff0270ec8ec: add x8, x8, #0xd67
- 0xfffffff0270ec8f0: mov w9, #0xc3
- 0xfffffff0270ec8f4: adrp x10, 0xfffffff027018000
- 0xfffffff0270ec8f8: add x10, x10, #0x844
- 0xfffffff0270ec8fc: stp x9, x8, [sp, #0x10]
- 0xfffffff0270ec900: adrp x8, 0xfffffff027018000
- 0xfffffff0270ec904: add x8, x8, #0xcbe
- 0xfffffff0270ec908: adrp x2, 0xfffffff027017000
- 0xfffffff0270ec90c: add x2, x2, #0x68a
- 0xfffffff0270ec910: stp x8, x10, [sp]
- 0xfffffff0270ec914: mov w0, #0x2
- 0xfffffff0270ec918: bl 0xfffffff0270f353c
  ... (33 changed ops total, truncated)
```
##### `0xfffffff0270bc008` → `0xfffffff0270bcbf8` (117 → 85 instrs — refs: 'nvme_instance->allowed_functions', 'call', 'nvme.c')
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
+ 0xfffffff0270bcbfc: sub sp, sp, #0x70
+ 0xfffffff0270bcc00: stp x20, x19, [sp, #0x50]
+ 0xfffffff0270bcc04: stp x29, x30, [sp, #0x60]
+ 0xfffffff0270bcc08: add x29, sp, #0x60
+ 0xfffffff0270bcc0c: adrp x20, 0xfffffff027090000
+ 0xfffffff0270bcc10: ldr x9, [x20, #0x5f8]
+ 0xfffffff0270bcc14: ldr w8, [x9, #0x1c]
+ 0xfffffff0270bcc18: tbz w8, #0x6, 0xfffffff0270bcc80
+ 0xfffffff0270bcc1c: mov w10, #0x0
+ 0xfffffff0270bcc20: add x8, x9, #0xdc6
+ 0xfffffff0270bcc24: mov w19, #0x1
+ 0xfffffff0270bcc28: casab w10, w19, [x8]
+ 0xfffffff0270bcc2c: ldr x8, [x20, #0x5f8]
+ 0xfffffff0270bcc30: cmp w10, #0x0
+ 0xfffffff0270bcc34: b.ne 0xfffffff0270bccec
  ... (29 changed ops total, truncated)
```
##### `0xfffffff0270dc7b0` → `0xfffffff0270dd658` (139 → 154 instrs — refs: 'cpu_page_tsd', '%s: Type (%s) class of FTE (%p) does not match the type clas', 'xnu_generic_retype_out')
```diff
  0xfffffff0270dc7d8: cmp w8, #0x3
- 0xfffffff0270dc7dc: b.ne 0xfffffff0270dc850
+ 0xfffffff0270dd684: b.ne 0xfffffff0270dd714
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
+ 0xfffffff0270dd68c: ldr w11, [x0, #0xc]
+ 0xfffffff0270dd690: ldrb w10, [x0, #0x4]
+ 0xfffffff0270dd694: ldrb w9, [x0, #0x5]
+ 0xfffffff0270dd698: cmp w8, w9
+ 0xfffffff0270dd69c: b.lt 0xfffffff0270dd74c
+ 0xfffffff0270dd6a0: and w12, w10, #0xfe
+ 0xfffffff0270dd6a4: cmp w8, w9
+ 0xfffffff0270dd6a8: csel w12, w12, w10, eq
+ 0xfffffff0270dd6ac: mov w10, w1
+ 0xfffffff0270dd6b0: mov w13, #0x1
+ 0xfffffff0270dd6b4: lsl x13, x13, x10
+ 0xfffffff0270dd6b8: tst x10, #0x40
+ 0xfffffff0270dd6bc: csel x10, x13, xzr, ne
+ 0xfffffff0270dd6c0: csel x13, xzr, x13, ne
+ 0xfffffff0270dd6c4: mov x14, #0xc000
+ 0xfffffff0270dd6c8: movk x14, #0x201, lsl #16
+ 0xfffffff0270dd6cc: movk x14, #0x400, lsl #32
+ 0xfffffff0270dd6d0: and x13, x13, x14
+ 0xfffffff0270dd6d4: and x10, x10, #0x8
+ 0xfffffff0270dd6d8: orr x13, x13, x10
+ 0xfffffff0270dd6dc: and w10, w12, #0xff
+ 0xfffffff0270dd6e0: tst w12, #0x3
+ 0xfffffff0270dd6e4: ccmp x13, #0x0, #0x4, eq
+ 0xfffffff0270dd6e8: cset w12, eq
+ 0xfffffff0270dd6ec: cbz w8, 0xfffffff0270dd6f4
+ 0xfffffff0270dd6f0: cbnz w12, 0xfffffff0270dd76c
+ 0xfffffff0270dd6f4: cbnz w11, 0xfffffff0270dd7bc
+ 0xfffffff0270dd6f8: tbnz w10, #0x1, 0xfffffff0270dd800
  ... (29 changed ops total, truncated)
```
##### `0xfffffff0270bb768` → `0xfffffff0270bc484` (237 → 250 instrs — refs: 'addr', 'nvme_validation.h', 'validate_nvme_page')
```diff
  0xfffffff0270bb768: pacibsp
- 0xfffffff0270bb76c: sub sp, sp, #0x90
- 0xfffffff0270bb770: stp x24, x23, [sp, #0x50]
- 0xfffffff0270bb774: stp x22, x21, [sp, #0x60]
- 0xfffffff0270bb778: stp x20, x19, [sp, #0x70]
- 0xfffffff0270bb77c: stp x29, x30, [sp, #0x80]
- 0xfffffff0270bb780: add x29, sp, #0x80
+ 0xfffffff0270bc488: sub sp, sp, #0x80
+ 0xfffffff0270bc48c: stp x22, x21, [sp, #0x50]
+ 0xfffffff0270bc490: stp x20, x19, [sp, #0x60]
+ 0xfffffff0270bc494: stp x29, x30, [sp, #0x70]
+ 0xfffffff0270bc498: add x29, sp, #0x70
  0xfffffff0270bb788: ldr x8, [x20, #0x5f8]
- 0xfffffff0270bb78c: ldr w9, [x8, #0x14]
- 0xfffffff0270bb790: tbz w9, #0x8, 0xfffffff0270bb964
- 0xfffffff0270bb794: ldrb w9, [x8, #0xff2]
- 0xfffffff0270bb798: tbz w9, #0x0, 0xfffffff0270bb9b4
+ 0xfffffff0270bc4a4: ldr w9, [x8, #0x1c]
+ 0xfffffff0270bc4a8: tbz w9, #0x8, 0xfffffff0270bc674
+ 0xfffffff0270bc4ac: ldrb w9, [x8, #0xffa]
+ 0xfffffff0270bc4b0: tbz w9, #0x0, 0xfffffff0270bc6c4
  0xfffffff0270bb79c: mov w9, #0x0
- 0xfffffff0270bb7a0: add x8, x8, #0xdc0
+ 0xfffffff0270bc4b8: add x8, x8, #0xdc8
  0xfffffff0270bb7b0: cmp w9, #0x0
- 0xfffffff0270bb7b4: b.ne 0xfffffff0270bba28
+ 0xfffffff0270bc4cc: b.ne 0xfffffff0270bc778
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
+ 0xfffffff0270bc4d4: lsl w9, w9, #14
+ 0xfffffff0270bc4d8: cmp x1, x9
+ 0xfffffff0270bc4dc: b.ne 0xfffffff0270bc7d8
+ 0xfffffff0270bc4e0: mov x19, x0
+ 0xfffffff0270bc4e4: ldr x10, [x8, #0x1008]
+ 0xfffffff0270bc4e8: cmn x10, #0x1
+ 0xfffffff0270bc4ec: ccmp x19, x10, #0x4, ne
+ 0xfffffff0270bc4f0: b.ne 0xfffffff0270bc818
+ 0xfffffff0270bc4f4: lsr x21, x9, #14
+ 0xfffffff0270bc4f8: cbz w9, 0xfffffff0270bc55c
+ 0xfffffff0270bc4fc: ldr x11, [x8, #0xd70]
+ 0xfffffff0270bc500: adrp x12, 0xfffffff027092000
+ 0xfffffff0270bc504: ldr x13, [x12, #0x1c8]
+ 0xfffffff0270bc508: and x14, x19, #0xfff
+ 0xfffffff0270bc50c: and x15, x19, #0x3000
  ... (28 changed ops total, truncated)
```
##### `0xfffffff0270e56ec` → `0xfffffff0270e6018` (306 → 325 instrs — refs: ' Hibernation Exit Panic: ')
```diff
  0xfffffff0270e56ec: pacibsp
- 0xfffffff0270e56f0: stp x29, x30, [sp, #-0x10]!
- 0xfffffff0270e56f4: mov x29, sp
+ 0xfffffff0270e601c: stp x24, x23, [sp, #-0x40]!
+ 0xfffffff0270e6020: stp x22, x21, [sp, #0x10]
+ 0xfffffff0270e6024: stp x20, x19, [sp, #0x20]
+ 0xfffffff0270e6028: stp x29, x30, [sp, #0x30]
+ 0xfffffff0270e602c: add x29, sp, #0x30
+ 0xfffffff0270e6030: mov x19, x4
+ 0xfffffff0270e6034: mov x20, x3
+ 0xfffffff0270e6038: mov x21, x2
+ 0xfffffff0270e603c: mov x22, x1
+ 0xfffffff0270e6040: mov x23, x0
+ 0xfffffff0270e6044: mrs x24, TPIDRRO_EL0
+ 0xfffffff0270e6048: cbz x24, 0xfffffff0270e6078
+ 0xfffffff0270e604c: add x1, x24, #0x728
+ 0xfffffff0270e6050: mov w0, #0x30
+ 0xfffffff0270e6054: bl 0xfffffff0270ab8b4
+ 0xfffffff0270e6058: add x1, x24, #0x758
+ 0xfffffff0270e605c: mov w0, #0x30
+ 0xfffffff0270e6060: bl 0xfffffff0270ab8b4
+ 0xfffffff0270e6064: add x1, x24, #0x788
+ 0xfffffff0270e6068: mov w0, #0x20
+ 0xfffffff0270e606c: bl 0xfffffff0270ab8b4
  0xfffffff0270e56f8: b 0xfffffff0270e5700
- 0xfffffff0270e56fc: add x0, x0, #0x1
- 0xfffffff0270e5700: ldrb w8, [x0]
+ 0xfffffff0270e6074: add x23, x23, #0x1
+ 0xfffffff0270e6078: ldrb w8, [x23]
  0xfffffff0270e5764: str w8, [x9, #0x4]
- 0xfffffff0270e5768: sxtw x8, w1
+ 0xfffffff0270e60e0: sxtw x8, w22
  0xfffffff0270e5850: b 0xfffffff0270e5814
- 0xfffffff0270e5854: add x2, x2, #0x1
- 0xfffffff0270e5858: ldrb w8, [x2]
+ 0xfffffff0270e61cc: add x21, x21, #0x1
+ 0xfffffff0270e61d0: ldrb w8, [x21]
  0xfffffff0270e5998: b.eq 0xfffffff0270e5a00
- 0xfffffff0270e599c: lsr x10, x3, x8
+ 0xfffffff0270e6314: lsr x10, x20, x8
  ... (27 changed ops total, truncated)
```
##### `0xfffffff0270e5efc` → `0xfffffff0270e6878` (192 → 192 instrs — refs: '/defaults', 'pmap-io-ranges', '(addr & SPTM_PAGE_MASK) == 0')
```diff
  0xfffffff0270e61a0: add x1, x1, #0xa97
+ 0xfffffff0270e6b20: mov w0, #0x2b0
+ 0xfffffff0270e6b24: bl 0xfffffff0270e5fb8
+ 0xfffffff0270e6b28: adrp x1, 0xfffffff027016000
+ 0xfffffff0270e6b2c: add x1, x1, #0xf87
+ 0xfffffff0270e6b30: mov w0, #0x2ba
+ 0xfffffff0270e6b34: bl 0xfffffff0270e5fb8
+ 0xfffffff0270e6b38: adrp x1, 0xfffffff027016000
+ 0xfffffff0270e6b3c: add x1, x1, #0xfae
+ 0xfffffff0270e6b40: mov w0, #0x2cd
+ 0xfffffff0270e6b44: bl 0xfffffff0270e5fb8
+ 0xfffffff0270e6b48: adrp x1, 0xfffffff027016000
+ 0xfffffff0270e6b4c: add x1, x1, #0xf3d
  0xfffffff0270e61ac: adrp x1, 0xfffffff027016000
- 0xfffffff0270e61b0: add x1, x1, #0xab4
- 0xfffffff0270e61b4: mov w0, #0x29a
- 0xfffffff0270e61b8: bl 0xfffffff0270e5690
- 0xfffffff0270e61bc: adrp x1, 0xfffffff027016000
- 0xfffffff0270e61c0: add x1, x1, #0xadb
- 0xfffffff0270e61c4: mov w0, #0x2ad
- 0xfffffff0270e61c8: bl 0xfffffff0270e5690
- 0xfffffff0270e61cc: adrp x1, 0xfffffff027016000
  0xfffffff0270e61d0: add x1, x1, #0xa6a
- 0xfffffff0270e61d4: mov w0, #0x270
- 0xfffffff0270e61d8: bl 0xfffffff0270e5690
- 0xfffffff0270e61dc: adrp x1, 0xfffffff027016000
- 0xfffffff0270e61e0: add x1, x1, #0xa6a
- 0xfffffff0270e61e4: mov w0, #0x275
+ 0xfffffff0270e6b60: mov w0, #0x295
  0xfffffff0270e61f0: add x1, x1, #0xa89
- 0xfffffff0270e61f4: mov w0, #0x27b
+ 0xfffffff0270e6b70: mov w0, #0x29b
```
##### `0xfffffff0270bbd9c` → `0xfffffff0270bc9d8` (155 → 136 instrs — refs: 'paddr', 'sptm_internal.h', 'enforce_paddr_managed')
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
+ 0xfffffff0270bc9dc: sub sp, sp, #0x60
+ 0xfffffff0270bc9e0: stp x22, x21, [sp, #0x30]
+ 0xfffffff0270bc9e4: stp x20, x19, [sp, #0x40]
+ 0xfffffff0270bc9e8: stp x29, x30, [sp, #0x50]
+ 0xfffffff0270bc9ec: add x29, sp, #0x50
+ 0xfffffff0270bc9f0: mov x19, x0
+ 0xfffffff0270bc9f4: ldr x9, [x1]
  0xfffffff0270bbde0: cmn x9, #0x1
- 0xfffffff0270bbde4: ccmp x0, x9, #0x4, ne
- 0xfffffff0270bbde8: b.ne 0xfffffff0270bbfc8
- 0xfffffff0270bbdec: ldr x10, [x8, #0xd68]
- 0xfffffff0270bbdf0: cmp x0, x10
+ 0xfffffff0270bc9fc: ccmp x19, x9, #0x4, ne
+ 0xfffffff0270bca00: b.ne 0xfffffff0270bcbb8
+ 0xfffffff0270bca04: adrp x8, 0xfffffff027090000
+ 0xfffffff0270bca08: ldr x8, [x8, #0x5f8]
+ 0xfffffff0270bca0c: ldr x10, [x8, #0xd70]
+ 0xfffffff0270bca10: cmp x19, x10
  0xfffffff0270bbdf4: b.lo 0xfffffff0270bbe08
- 0xfffffff0270bbdf8: ldr x11, [x8, #0xd70]
+ 0xfffffff0270bca18: ldr x11, [x8, #0xd78]
  0xfffffff0270bbdfc: add x10, x11, x10
- 0xfffffff0270bbe00: cmp x0, x10
- 0xfffffff0270bbe04: b.lo 0xfffffff0270bbe28
+ 0xfffffff0270bca20: cmp x19, x10
+ 0xfffffff0270bca24: b.lo 0xfffffff0270bca44
  ... (25 changed ops total, truncated)
```
##### `0xfffffff0270e8d9c` → `0xfffffff0270e9ccc` (610 → 777 instrs — refs: 'sptm_last_phys', 'sptm_first_phys', 'paddr')
```diff
  0xfffffff0270e8d9c: pacibsp
- 0xfffffff0270e8da0: sub sp, sp, #0xb0
- 0xfffffff0270e8da4: stp x28, x27, [sp, #0x50]
- 0xfffffff0270e8da8: stp x26, x25, [sp, #0x60]
- 0xfffffff0270e8dac: stp x24, x23, [sp, #0x70]
- 0xfffffff0270e8db0: stp x22, x21, [sp, #0x80]
- 0xfffffff0270e8db4: stp x20, x19, [sp, #0x90]
- 0xfffffff0270e8db8: stp x29, x30, [sp, #0xa0]
- 0xfffffff0270e8dbc: add x29, sp, #0xa0
+ 0xfffffff0270e9cd0: sub sp, sp, #0xd0
+ 0xfffffff0270e9cd4: stp x28, x27, [sp, #0x70]
+ 0xfffffff0270e9cd8: stp x26, x25, [sp, #0x80]
+ 0xfffffff0270e9cdc: stp x24, x23, [sp, #0x90]
+ 0xfffffff0270e9ce0: stp x22, x21, [sp, #0xa0]
+ 0xfffffff0270e9ce4: stp x20, x19, [sp, #0xb0]
+ 0xfffffff0270e9ce8: stp x29, x30, [sp, #0xc0]
+ 0xfffffff0270e9cec: add x29, sp, #0xc0
  0xfffffff0270e8dc0: mov x19, x0
- 0xfffffff0270e8dc4: adrp x24, 0xfffffff027092000
- 0xfffffff0270e8dc8: ldr x9, [x24, #0x1c8]
+ 0xfffffff0270e9cf4: adrp x12, 0xfffffff027092000
+ 0xfffffff0270e9cf8: ldr x9, [x12, #0x1c8]
  0xfffffff0270e8e18: str x10, [x9, #0x1640]
- 0xfffffff0270e8e1c: ldr x9, [x24, #0x1c8]
+ 0xfffffff0270e9d4c: ldr x9, [x12, #0x1c8]
  0xfffffff0270e8ea0: cmp w8, w10
- 0xfffffff0270e8ea4: b.ne 0xfffffff0270e9450
+ 0xfffffff0270e9dd4: b.ne 0xfffffff0270ea384
  0xfffffff0270e8ed8: b.eq 0xfffffff0270e8ee0
- 0xfffffff0270e8edc: tbnz w10, #0x0, 0xfffffff0270e9504
+ 0xfffffff0270e9e0c: tbnz w10, #0x0, 0xfffffff0270ea43c
  0xfffffff0270e8ef4: mov x10, x28
- 0xfffffff0270e8ef8: b.ne 0xfffffff0270e9508
+ 0xfffffff0270e9e28: b.ne 0xfffffff0270ea440
  0xfffffff0270e8f40: ldrh w10, [x20]
- 0xfffffff0270e8f44: cbz w10, 0xfffffff0270e94cc
+ 0xfffffff0270e9e74: cbz w10, 0xfffffff0270ea404
  0xfffffff0270e8f8c: blraa x8, x17
- 0xfffffff0270e8f90: adrp x8, 0xfffffff027092000
- 0xfffffff0270e8f94: ldr x9, [x8, #0x1b8]
- 0xfffffff0270e8f98: cbz x9, 0xfffffff0270e8fe8
- 0xfffffff0270e8f9c: ldrb w10, [x9, #0x80]
- 0xfffffff0270e8fa0: tbz w10, #0x0, 0xfffffff0270e8fe8
- 0xfffffff0270e8fa4: and x10, x23, #0xff
- 0xfffffff0270e8fa8: add x10, x10, w23, uxtb #3
- 0xfffffff0270e8fac: add x10, x27, x10, lsl #4
- 0xfffffff0270e8fb0: ldrb w10, [x10, #0x1]
- 0xfffffff0270e8fb4: cmp w10, #0x3
+ 0xfffffff0270e9ec0: adrp x24, 0xfffffff027092000
+ 0xfffffff0270e9ec4: ldr x8, [x24, #0x1b8]
+ 0xfffffff0270e9ec8: cbz x8, 0xfffffff0270e9f18
+ 0xfffffff0270e9ecc: ldrb w9, [x8, #0x80]
+ 0xfffffff0270e9ed0: tbz w9, #0x0, 0xfffffff0270e9f18
+ 0xfffffff0270e9ed4: and x9, x23, #0xff
+ 0xfffffff0270e9ed8: add x9, x9, w23, uxtb #3
+ 0xfffffff0270e9edc: add x9, x27, x9, lsl #4
+ 0xfffffff0270e9ee0: ldrb w9, [x9, #0x1]
+ 0xfffffff0270e9ee4: cmp w9, #0x3
  ... (25 changed ops total, truncated)
```
##### `0xfffffff0270dbe20` → `0xfffffff0270dccbc` (91 → 94 instrs — refs: 'INVALID_FRAME_TYPE', 'cpu_page_tsd', '%s: Type (%s) class of FTE (%p) does not match the type clas')
```diff
  0xfffffff0270dbe48: cmp w9, #0x3
- 0xfffffff0270dbe4c: b.ne 0xfffffff0270dbe80
+ 0xfffffff0270dcce8: b.ne 0xfffffff0270dcd40
  0xfffffff0270dbe50: ldr w9, [x0, #0xc]
- 0xfffffff0270dbe54: cbnz w9, 0xfffffff0270dbeb8
- 0xfffffff0270dbe58: sub w9, w1, #0x40
- 0xfffffff0270dbe5c: cmp w9, #0x3
- 0xfffffff0270dbe60: b.hi 0xfffffff0270dbe6c
- 0xfffffff0270dbe64: cmp w9, #0x2
+ 0xfffffff0270dccf0: cbnz w9, 0xfffffff0270dcd78
+ 0xfffffff0270dccf4: sub w9, w1, #0x42
+ 0xfffffff0270dccf8: cmn w9, #0x3
+ 0xfffffff0270dccfc: b.hi 0xfffffff0270dcd24
+ 0xfffffff0270dcd00: cmp w8, #0x43
+ 0xfffffff0270dcd04: b.eq 0xfffffff0270dcd34
+ 0xfffffff0270dcd08: ldr w9, [x0, #0x8]
+ 0xfffffff0270dcd0c: cbz w9, 0xfffffff0270dcd34
+ 0xfffffff0270dcd10: cmp w8, #0x43
+ 0xfffffff0270dcd14: b.ls 0xfffffff0270dcdbc
+ 0xfffffff0270dcd18: adrp x8, 0xfffffff02700f000
+ 0xfffffff0270dcd1c: add x8, x8, #0xc34
+ 0xfffffff0270dcd20: b 0xfffffff0270dcdc8
+ 0xfffffff0270dcd24: cmp w8, #0x3f
  0xfffffff0270dbe80: cmp w8, #0x43
- 0xfffffff0270dbe84: b.hi 0xfffffff0270dbf58
+ 0xfffffff0270dcd44: b.hi 0xfffffff0270dce10
  0xfffffff0270dbeb8: cmp w1, #0x43
- 0xfffffff0270dbebc: b.hi 0xfffffff0270dbf64
+ 0xfffffff0270dcd7c: b.hi 0xfffffff0270dce1c
  0xfffffff0270dbecc: stp x8, x9, [sp, #0x20]
- 0xfffffff0270dbed0: mov w8, #0x113e
+ 0xfffffff0270dcd90: mov w8, #0x116b
  0xfffffff0270dbef8: bl 0xfffffff0270f353c
- 0xfffffff0270dbefc: cmp w8, #0x43
- 0xfffffff0270dbf00: b.hi 0xfffffff0270dbf70
  0xfffffff0270dbf10: cmp w1, #0x43
- 0xfffffff0270dbf14: b.hi 0xfffffff0270dbf80
+ 0xfffffff0270dcdcc: b.hi 0xfffffff0270dce28
  0xfffffff0270dbf28: stp x0, x8, [sp, #0x18]
- 0xfffffff0270dbf2c: mov w8, #0x114d
+ 0xfffffff0270dcde4: mov w8, #0x117b
  ... (22 changed ops total, truncated)
```
##### `0xfffffff0270c6b24` → `0xfffffff0270c7a24` (575 → 534 instrs — refs: 'pte->raw', 'cur_dva', 'sid')
```diff
  0xfffffff0270c6b24: pacibsp
- 0xfffffff0270c6b28: sub sp, sp, #0x120
- 0xfffffff0270c6b2c: stp x28, x27, [sp, #0xc0]
- 0xfffffff0270c6b30: stp x26, x25, [sp, #0xd0]
- 0xfffffff0270c6b34: stp x24, x23, [sp, #0xe0]
- 0xfffffff0270c6b38: stp x22, x21, [sp, #0xf0]
- 0xfffffff0270c6b3c: stp x20, x19, [sp, #0x100]
- 0xfffffff0270c6b40: stp x29, x30, [sp, #0x110]
- 0xfffffff0270c6b44: add x29, sp, #0x110
- 0xfffffff0270c6b48: and x20, x0, #0xff
+ 0xfffffff0270c7a28: sub sp, sp, #0x110
+ 0xfffffff0270c7a2c: stp x28, x27, [sp, #0xb0]
+ 0xfffffff0270c7a30: stp x26, x25, [sp, #0xc0]
+ 0xfffffff0270c7a34: stp x24, x23, [sp, #0xd0]
+ 0xfffffff0270c7a38: stp x22, x21, [sp, #0xe0]
+ 0xfffffff0270c7a3c: stp x20, x19, [sp, #0xf0]
+ 0xfffffff0270c7a40: stp x29, x30, [sp, #0x100]
+ 0xfffffff0270c7a44: add x29, sp, #0x100
+ 0xfffffff0270c7a48: and x24, x0, #0xff
  0xfffffff0270c6b50: add x8, x8, #0x910
- 0xfffffff0270c6b54: ldrh w0, [x8, x20, lsl #1]
+ 0xfffffff0270c7a54: ldrh w0, [x8, x24, lsl #1]
  0xfffffff0270c6b5c: cmp w0, w8
- 0xfffffff0270c6b60: b.eq 0xfffffff0270c709c
- 0xfffffff0270c6b64: mov x27, x4
+ 0xfffffff0270c7a60: b.eq 0xfffffff0270c7ef8
+ 0xfffffff0270c7a64: mov x28, x4
  0xfffffff0270c6b6c: mov x19, x2
- 0xfffffff0270c6b70: mov x21, x1
+ 0xfffffff0270c7a70: mov x26, x1
  0xfffffff0270c6b74: bl 0xfffffff0270df91c
- 0xfffffff0270c6b78: ldr x24, [x0, #0x10]
- 0xfffffff0270c6b7c: ldrb w8, [x24, #0xbf8]
- 0xfffffff0270c6b80: cbz w8, 0xfffffff0270c70d0
- 0xfffffff0270c6b84: ldrb w8, [x24, #0xc0a]
+ 0xfffffff0270c7a78: ldr x27, [x0, #0x10]
+ 0xfffffff0270c7a7c: ldrb w8, [x27, #0xbf8]
+ 0xfffffff0270c7a80: cbz w8, 0xfffffff0270c7f2c
+ 0xfffffff0270c7a84: ldrb w8, [x27, #0xc0a]
  0xfffffff0270c6bb0: csel x8, x16, x8, ne
- 0xfffffff0270c6bb4: and w1, w21, #0xff
- 0xfffffff0270c6bb8: mov x0, x24
+ 0xfffffff0270c7ab4: and w1, w26, #0xff
+ 0xfffffff0270c7ab8: mov x0, x27
  ... (19 changed ops total, truncated)
```
##### `0xfffffff0270e3540` → `0xfffffff0270e4404` (2132 → 1773 instrs — refs: '/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4B', 'Could not find device tree in handoff region', '!(io_range->flags & HIB_PHYS_RANGE_FLAG_PROHIBITED)')
```diff
  0xfffffff0270e3540: pacibsp
- 0xfffffff0270e3544: stp x28, x27, [sp, #-0x60]!
- 0xfffffff0270e3548: stp x26, x25, [sp, #0x10]
- 0xfffffff0270e354c: stp x24, x23, [sp, #0x20]
- 0xfffffff0270e3550: stp x22, x21, [sp, #0x30]
- 0xfffffff0270e3554: stp x20, x19, [sp, #0x40]
- 0xfffffff0270e3558: stp x29, x30, [sp, #0x50]
- 0xfffffff0270e355c: add x29, sp, #0x50
- 0xfffffff0270e3560: sub sp, sp, #0x1f0
- 0xfffffff0270e3564: ubfiz x19, x0, #14, #32
- 0xfffffff0270e3568: ldr w8, [x19, #0x64c]
- 0xfffffff0270e356c: ldr w9, [x19, #0x20]
+ 0xfffffff0270e4408: sub sp, sp, #0x1d0
+ 0xfffffff0270e440c: stp x28, x27, [sp, #0x170]
+ 0xfffffff0270e4410: stp x26, x25, [sp, #0x180]
+ 0xfffffff0270e4414: stp x24, x23, [sp, #0x190]
+ 0xfffffff0270e4418: stp x22, x21, [sp, #0x1a0]
+ 0xfffffff0270e441c: stp x20, x19, [sp, #0x1b0]
+ 0xfffffff0270e4420: stp x29, x30, [sp, #0x1c0]
+ 0xfffffff0270e4424: add x29, sp, #0x1c0
+ 0xfffffff0270e4428: ubfiz x20, x0, #14, #32
+ 0xfffffff0270e442c: ldr w8, [x20, #0x64c]
+ 0xfffffff0270e4430: ldr w9, [x20, #0x20]
  0xfffffff0270e3570: lsl w9, w9, #14
- 0xfffffff0270e3574: add x8, x8, x19
+ 0xfffffff0270e4438: add x8, x8, x20
  0xfffffff0270e357c: add x22, x8, #0x650
- 0xfffffff0270e3580: ldr w9, [x19, #0x88]
- 0xfffffff0270e3584: ldr w8, [x19, #0x30]
- 0xfffffff0270e3588: ldr x3, [x19, #0x8]
+ 0xfffffff0270e4444: ldr w9, [x20, #0x88]
+ 0xfffffff0270e4448: ldr w8, [x20, #0x30]
+ 0xfffffff0270e444c: ldr x3, [x20, #0x8]
  0xfffffff0270e358c: add x21, x22, x9
- 0xfffffff0270e3590: sub x9, x21, x19
+ 0xfffffff0270e4454: sub x9, x21, x20
  0xfffffff0270e3598: cmp x3, x9
- 0xfffffff0270e359c: b.ls 0xfffffff0270e5404
- 0xfffffff0270e35a0: adds x9, x19, x3
- 0xfffffff0270e35a4: b.hs 0xfffffff0270e53d8
+ 0xfffffff0270e4460: b.ls 0xfffffff0270e5d2c
+ 0xfffffff0270e4464: adds x9, x20, x3
+ 0xfffffff0270e4468: b.hs 0xfffffff0270e5d00
  ... (19 changed ops total, truncated)
```
##### `0xfffffff0270b2224` → `0xfffffff0270b2b88` (1440 → 1515 instrs — refs: 'random-seed', 'cl4-entropy', '/chosen')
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
+ 0xfffffff0270b2b8c: sub sp, sp, #0xc0
+ 0xfffffff0270b2b90: stp x28, x27, [sp, #0x60]
+ 0xfffffff0270b2b94: stp x26, x25, [sp, #0x70]
+ 0xfffffff0270b2b98: stp x24, x23, [sp, #0x80]
+ 0xfffffff0270b2b9c: stp x22, x21, [sp, #0x90]
+ 0xfffffff0270b2ba0: stp x20, x19, [sp, #0xa0]
+ 0xfffffff0270b2ba4: stp x29, x30, [sp, #0xb0]
+ 0xfffffff0270b2ba8: add x29, sp, #0xb0
  0xfffffff0270b2264: bl 0xfffffff0270b0e14
- 0xfffffff0270b2268: adrp x27, 0xfffffff027102000
- 0xfffffff0270b226c: add x27, x27, #0x40
+ 0xfffffff0270b2bcc: adrp x24, 0xfffffff027106000
+ 0xfffffff0270b2bd0: add x24, x24, #0x40
  0xfffffff0270b2270: mov w8, #0x1
- 0xfffffff0270b2274: ldsetl x8, x8, [x27]
- 0xfffffff0270b2278: tbnz w8, #0x0, 0xfffffff0270b36e8
+ 0xfffffff0270b2bd8: ldsetl x8, x8, [x24]
+ 0xfffffff0270b2bdc: tbnz w8, #0x0, 0xfffffff0270b4150
  0xfffffff0270b22a8: str x9, [x8, #0x1c8]
- 0xfffffff0270b22ac: ldapr x8, [x27]
- 0xfffffff0270b22b0: tbnz w8, #0x8, 0xfffffff0270b3708
+ 0xfffffff0270b2c10: ldapr x8, [x24]
+ 0xfffffff0270b2c14: tbnz w8, #0x8, 0xfffffff0270b4170
  0xfffffff0270b2320: cmp x0, #0xc0
- 0xfffffff0270b2324: b.ne 0xfffffff0270b372c
- 0xfffffff0270b2328: str xzr, [sp, #0x48]
- 0xfffffff0270b232c: adrp x20, 0xfffffff027090000
- 0xfffffff0270b2330: ldr x0, [x20, #0x600]
+ 0xfffffff0270b2c88: b.ne 0xfffffff0270b4194
+ 0xfffffff0270b2c8c: str xzr, [sp, #0x58]
+ 0xfffffff0270b2c90: adrp x28, 0xfffffff027090000
+ 0xfffffff0270b2c94: ldr x0, [x28, #0x600]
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
##### `0xfffffff0270dd020` → `0xfffffff0270ddf04` (262 → 256 instrs — refs: 'sptm_types.c', 'shared_region_alloc', '%s(%s:%d)')
```diff
  0xfffffff0270dd054: cmp w11, #0x5
- 0xfffffff0270dd058: b.hi 0xfffffff0270dd228
+ 0xfffffff0270ddf3c: b.hi 0xfffffff0270de0f4
  0xfffffff0270dd05c: lsr x11, x10, x9
- 0xfffffff0270dd060: tbz w11, #0x0, 0xfffffff0270dd228
+ 0xfffffff0270ddf44: tbz w11, #0x0, 0xfffffff0270de0f4
  0xfffffff0270dd064: mov x19, x0
- 0xfffffff0270dd068: and w11, w20, #0xff
- 0xfffffff0270dd06c: cmp w11, #0x1
- 0xfffffff0270dd070: b.ne 0xfffffff0270dd080
- 0xfffffff0270dd074: adrp x11, 0xfffffff027092000
- 0xfffffff0270dd078: ldrb w11, [x11, #0x1e8]
- 0xfffffff0270dd07c: tbz w11, #0x0, 0xfffffff0270dd228
  0xfffffff0270dd1f8: retab
- 0xfffffff0270dd1fc: mov w8, #0xdcb
+ 0xfffffff0270de0c8: mov w8, #0xde0
  0xfffffff0270dd248: add x8, x8, #0xd67
- 0xfffffff0270dd24c: mov w9, #0xc3
+ 0xfffffff0270de118: mov w9, #0xc2
  0xfffffff0270dd280: add x9, x9, #0xe50
- 0xfffffff0270dd284: mov w10, #0x130
+ 0xfffffff0270de150: mov w10, #0x12f
  0xfffffff0270dd2c8: add x10, x10, #0xd26
- 0xfffffff0270dd2cc: mov w11, #0xdc
+ 0xfffffff0270de198: mov w11, #0xdb
  0xfffffff0270dd304: add x9, x9, #0xd0d
- 0xfffffff0270dd308: mov w10, #0x4b8
+ 0xfffffff0270de1d4: mov w10, #0x4b7
  0xfffffff0270dd318: add x9, x9, #0xe50
- 0xfffffff0270dd31c: mov w10, #0xf7c
+ 0xfffffff0270de1e8: mov w10, #0xf91
  0xfffffff0270dd354: add x9, x9, #0xd0d
- 0xfffffff0270dd358: mov w10, #0x4be
+ 0xfffffff0270de224: mov w10, #0x4bd
  0xfffffff0270dd368: add x9, x9, #0xd0d
- 0xfffffff0270dd36c: mov w10, #0x4c3
+ 0xfffffff0270de238: mov w10, #0x4c2
  0xfffffff0270dd3b4: stp x8, x9, [sp, #0x20]
- 0xfffffff0270dd3b8: mov w8, #0xedc
+ 0xfffffff0270de284: mov w8, #0xef1
  ... (17 changed ops total, truncated)
```
##### `0xfffffff0270b8980` → `0xfffffff0270b9410` (249 → 412 instrs — refs: 'cpu_page_tsd', '%s: Type (%s) class of FTE (%p) does not match the type clas', 'rc32_dec')
```diff
  0xfffffff0270b8980: pacibsp
- 0xfffffff0270b8984: sub sp, sp, #0x90
- 0xfffffff0270b8988: stp x28, x27, [sp, #0x30]
- 0xfffffff0270b898c: stp x26, x25, [sp, #0x40]
- 0xfffffff0270b8990: stp x24, x23, [sp, #0x50]
- 0xfffffff0270b8994: stp x22, x21, [sp, #0x60]
- 0xfffffff0270b8998: stp x20, x19, [sp, #0x70]
- 0xfffffff0270b899c: stp x29, x30, [sp, #0x80]
- 0xfffffff0270b89a0: add x29, sp, #0x80
+ 0xfffffff0270b9414: sub sp, sp, #0xd0
+ 0xfffffff0270b9418: stp x28, x27, [sp, #0x70]
+ 0xfffffff0270b941c: stp x26, x25, [sp, #0x80]
+ 0xfffffff0270b9420: stp x24, x23, [sp, #0x90]
+ 0xfffffff0270b9424: stp x22, x21, [sp, #0xa0]
+ 0xfffffff0270b9428: stp x20, x19, [sp, #0xb0]
+ 0xfffffff0270b942c: stp x29, x30, [sp, #0xc0]
+ 0xfffffff0270b9430: add x29, sp, #0xc0
  0xfffffff0270b8a70: cmp w11, #0x3
- 0xfffffff0270b8a74: b.ne 0xfffffff0270b8ca0
+ 0xfffffff0270b9504: b.ne 0xfffffff0270b99bc
  0xfffffff0270b8a7c: ldadd w25, w11, [x10]
- 0xfffffff0270b8a80: cbz w11, 0xfffffff0270b8cd8
+ 0xfffffff0270b9510: cbz w11, 0xfffffff0270b99f4
  0xfffffff0270b8aa8: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270b8aac: cbz x8, 0xfffffff0270b8d10
+ 0xfffffff0270b953c: cbz x8, 0xfffffff0270b9a2c
  0xfffffff0270b8abc: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270b8ac0: cbz x8, 0xfffffff0270b8d18
+ 0xfffffff0270b9550: cbz x8, 0xfffffff0270b9a34
  0xfffffff0270b8ad0: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270b8ad4: cbz x8, 0xfffffff0270b8d20
+ 0xfffffff0270b9564: cbz x8, 0xfffffff0270b9a3c
  0xfffffff0270b8aec: ldr w9, [x8, #0x10]
- 0xfffffff0270b8af0: cbz w9, 0xfffffff0270b8c3c
+ 0xfffffff0270b9580: cbz w9, 0xfffffff0270b96e0
  0xfffffff0270b8af4: mov x20, #0x0
- 0xfffffff0270b8af8: mov w21, #0x645
+ 0xfffffff0270b9588: mov w21, #0x64d
  0xfffffff0270b8b08: ldr w9, [x8, #0x10]
- 0xfffffff0270b8b0c: sub x10, x21, #0x644
+ 0xfffffff0270b959c: sub x10, x21, #0x64c
  ... (16 changed ops total, truncated)
```
##### `0xfffffff0270e67b4` → `0xfffffff0270e7188` (1877 → 2219 instrs — refs: 'key-sptm-ctrr', 'key-xnu-ctrr', 'key-exclave-original')
```diff
  0xfffffff0270e67d0: add x29, sp, #0x50
- 0xfffffff0270e67d4: sub sp, sp, #0x110
+ 0xfffffff0270e71a8: sub sp, sp, #0x190
+ 0xfffffff0270e71ac: mov x19, sp
  0xfffffff0270e67e4: stur x8, [x29, #-0x60]
- 0xfffffff0270e67e8: mrs x26, TPIDRRO_EL0
- 0xfffffff0270e67ec: cbz x26, 0xfffffff0270e81a8
- 0xfffffff0270e67f0: mov x22, x0
- 0xfffffff0270e67f4: ldp x9, x8, [x26, #0x18]
+ 0xfffffff0270e71c0: mrs x20, TPIDRRO_EL0
+ 0xfffffff0270e71c4: cbz x20, 0xfffffff0270e90b0
+ 0xfffffff0270e71c8: mov x23, x0
+ 0xfffffff0270e71cc: ldp x9, x8, [x20, #0x18]
  0xfffffff0270e6834: str w8, [x9, #0x4]
- 0xfffffff0270e6838: ldr x19, [x26, #0x70]
- 0xfffffff0270e683c: mov x0, x19
- 0xfffffff0270e6840: mov x1, x22
+ 0xfffffff0270e7210: ldr x27, [x20, #0x70]
+ 0xfffffff0270e7214: mov x0, x27
+ 0xfffffff0270e7218: mov x1, x23
  0xfffffff0270e6880: add x1, x1, #0xe68
- 0xfffffff0270e6884: add x0, x19, #0x1e4
+ 0xfffffff0270e725c: add x0, x27, #0x1e4
  0xfffffff0270e688c: bl 0xfffffff0270a67c0
- 0xfffffff0270e6890: cbz w0, 0xfffffff0270e83ac
+ 0xfffffff0270e7268: cbz w0, 0xfffffff0270e92c4
  0xfffffff0270e6898: add x1, x1, #0xe68
- 0xfffffff0270e689c: add x0, x19, #0x214
+ 0xfffffff0270e7274: add x0, x27, #0x214
  0xfffffff0270e68a4: bl 0xfffffff0270a67c0
- 0xfffffff0270e68a8: cbz w0, 0xfffffff0270e83bc
+ 0xfffffff0270e7280: cbz w0, 0xfffffff0270e92d4
  0xfffffff0270e68b0: add x1, x1, #0xe68
- 0xfffffff0270e68b4: add x0, x19, #0x244
+ 0xfffffff0270e728c: add x0, x27, #0x244
  0xfffffff0270e68bc: bl 0xfffffff0270a67c0
- 0xfffffff0270e68c0: cbz w0, 0xfffffff0270e83cc
+ 0xfffffff0270e7298: cbz w0, 0xfffffff0270e92e4
  0xfffffff0270e68c8: add x1, x1, #0xe68
- 0xfffffff0270e68cc: add x0, x19, #0x274
+ 0xfffffff0270e72a4: add x0, x27, #0x274
  ... (16 changed ops total, truncated)
```
##### `0xfffffff0270ad5a4` → `0xfffffff0270ad8f0` (192 → 297 instrs — refs: 'uat_dekkerlock_lock', '%s: UAT Dekker lock acquisition timed out after %llu ns (spu', 'uat_dekker_gate_lock')
```diff
  0xfffffff0270ad5d0: bl 0xfffffff0270be6dc
- 0xfffffff0270ad5d4: ldp x9, x22, [x0, #0x28]
- 0xfffffff0270ad5d8: cmp x9, x22
- 0xfffffff0270ad5dc: b.hs 0xfffffff0270ad7e8
+ 0xfffffff0270ad920: ldp x9, x23, [x0, #0x28]
+ 0xfffffff0270ad924: cmp x9, x23
+ 0xfffffff0270ad928: b.hs 0xfffffff0270adcc0
  0xfffffff0270ad5e8: add x24, x9, #0x1
- 0xfffffff0270ad5ec: neg x25, x22
+ 0xfffffff0270ad938: neg x25, x23
  0xfffffff0270ad5f4: mov w26, #0x1
- 0xfffffff0270ad5f8: adrp x23, 0xfffffff027092000
+ 0xfffffff0270ad944: adrp x22, 0xfffffff027092000
  0xfffffff0270ad678: cbz x9, 0xfffffff0270ad604
- 0xfffffff0270ad67c: ldr x9, [x23, #0x1b8]
- 0xfffffff0270ad680: ldr x9, [x9, #0x1b8]
+ 0xfffffff0270ad9c8: ldr x9, [x22, #0x1b8]
+ 0xfffffff0270ad9cc: ldr x9, [x9, #0x1c8]
  0xfffffff0270ad68c: b 0xfffffff0270ad6c4
- 0xfffffff0270ad690: ldr x8, [x23, #0x1b8]
- 0xfffffff0270ad694: ldrb w8, [x8, #0x1a1]
+ 0xfffffff0270ad9dc: ldr x8, [x22, #0x1b8]
+ 0xfffffff0270ad9e0: ldrb w8, [x8, #0x1b1]
  0xfffffff0270ad6cc: mov w19, #0x1
- 0xfffffff0270ad6d0: b 0xfffffff0270ad798
+ 0xfffffff0270ada1c: b 0xfffffff0270adc3c
  0xfffffff0270ad6d8: tbz w8, #0x0, 0xfffffff0270ad784
- 0xfffffff0270ad6dc: lsl x20, x22, #14
+ 0xfffffff0270ada28: lsl x20, x23, #14
  0xfffffff0270ad704: b.hi 0xfffffff0270ad78c
- 0xfffffff0270ad708: ldr x8, [x23, #0x1b8]
- 0xfffffff0270ad70c: ldr x10, [x8, #0x138]
+ 0xfffffff0270ada54: ldr x8, [x22, #0x1b8]
+ 0xfffffff0270ada58: ldr x10, [x8, #0x148]
  0xfffffff0270ad71c: ldr w11, [x8]
- 0xfffffff0270ad720: cbnz w11, 0xfffffff0270ad828
+ 0xfffffff0270ada6c: cbnz w11, 0xfffffff0270add00
  0xfffffff0270ad784: mov w19, #0x0
- 0xfffffff0270ad788: b 0xfffffff0270ad794
+ 0xfffffff0270adad4: b 0xfffffff0270adc38
  ... (15 changed ops total, truncated)
```
##### `0xfffffff0270bc6d0` → `0xfffffff0270bd288` (409 → 409 instrs — refs: 'nvme_instance->allowed_functions', 'call', 'nvme.c')
```diff
  0xfffffff0270bc6fc: ldr x9, [x21, #0x5f8]
- 0xfffffff0270bc700: ldr w8, [x9, #0x14]
+ 0xfffffff0270bd2b8: ldr w8, [x9, #0x1c]
  0xfffffff0270bc728: lsl w8, w0, #4
- 0xfffffff0270bc72c: add x9, x9, #0x19
+ 0xfffffff0270bd2e4: add x9, x9, #0x21
  0xfffffff0270bc764: b.ne 0xfffffff0270bcc6c
- 0xfffffff0270bc768: ldrb w10, [x9, #0x18]
+ 0xfffffff0270bd320: ldrb w10, [x9, #0x20]
  0xfffffff0270bc76c: tst w10, #0x1
- 0xfffffff0270bc770: mov w10, #0x120
- 0xfffffff0270bc774: mov w12, #0x130
+ 0xfffffff0270bd328: mov w10, #0x128
+ 0xfffffff0270bd32c: mov w12, #0x138
  0xfffffff0270bc7b8: b.ne 0xfffffff0270bccb8
- 0xfffffff0270bc7bc: ldrb w12, [x9, #0x18]
- 0xfffffff0270bc7c0: add x13, x9, #0x130
- 0xfffffff0270bc7c4: add x10, x9, #0x120
+ 0xfffffff0270bd374: ldrb w12, [x9, #0x20]
+ 0xfffffff0270bd378: add x13, x9, #0x138
+ 0xfffffff0270bd37c: add x10, x9, #0x128
  0xfffffff0270bc7d8: tbz w12, #0x0, 0xfffffff0270bc818
- 0xfffffff0270bc7dc: add x9, x9, #0x140
+ 0xfffffff0270bd394: add x9, x9, #0x148
  0xfffffff0270bc808: ldr x9, [x21, #0x5f8]
- 0xfffffff0270bc80c: add x10, x9, #0x140
+ 0xfffffff0270bd3c4: add x10, x9, #0x148
  0xfffffff0270bc818: strh wzr, [x19]
- 0xfffffff0270bc81c: ldrb w10, [x9, #0xff0]
+ 0xfffffff0270bd3d4: ldrb w10, [x9, #0xff8]
  0xfffffff0270bc820: tbz w10, #0x0, 0xfffffff0270bc838
- 0xfffffff0270bc824: ldr x9, [x9, #0xfe8]
+ 0xfffffff0270bd3dc: ldr x9, [x9, #0xff0]
  0xfffffff0270bc83c: ldr x9, [x21, #0x5f8]
- 0xfffffff0270bc840: ldr x10, [x9, #0xd50]
+ 0xfffffff0270bd3f8: ldr x10, [x9, #0xd58]
  0xfffffff0270bc85c: b.ne 0xfffffff0270bcbb0
- 0xfffffff0270bc860: ldrb w10, [x9, #0xdc2]
+ 0xfffffff0270bd418: ldrb w10, [x9, #0xdca]
  0xfffffff0270bc864: tbz w10, #0x0, 0xfffffff0270bc9f8
- 0xfffffff0270bc868: add x10, x9, #0x746
+ 0xfffffff0270bd420: add x10, x9, #0x74e
  ... (15 changed ops total, truncated)
```
##### `0xfffffff0270bd494` → `0xfffffff0270be04c` (62 → 64 instrs — refs: 'nvme_instance->allowed_functions', 'call', 'nvme.c')
```diff
  0xfffffff0270bd4a8: adrp x19, 0xfffffff027090000
- 0xfffffff0270bd4ac: ldr x9, [x19, #0x5f8]
- 0xfffffff0270bd4b0: ldr w8, [x9, #0x14]
- 0xfffffff0270bd4b4: tbz w8, #0x0, 0xfffffff0270bd544
- 0xfffffff0270bd4b8: ldr x0, [x9, #0x120]
+ 0xfffffff0270be064: ldr x8, [x19, #0x5f8]
+ 0xfffffff0270be068: ldr w8, [x8, #0x1c]
+ 0xfffffff0270be06c: tbz w8, #0x0, 0xfffffff0270be104
+ 0xfffffff0270be070: dmb st
+ 0xfffffff0270be074: ldr x8, [x19, #0x5f8]
+ 0xfffffff0270be078: ldr x0, [x8, #0x128]
  0xfffffff0270bd4c0: ldr x8, [x19, #0x5f8]
- 0xfffffff0270bd4c4: ldr x9, [x8, #0xd50]
+ 0xfffffff0270be084: ldr x9, [x8, #0xd58]
  0xfffffff0270bd4d0: str w10, [x9, #0x10c]
- 0xfffffff0270bd4d4: ldr x0, [x8, #0x128]
+ 0xfffffff0270be094: ldr x0, [x8, #0x130]
  0xfffffff0270bd4dc: ldr x8, [x19, #0x5f8]
- 0xfffffff0270bd4e0: ldr x8, [x8, #0xd50]
+ 0xfffffff0270be0a0: ldr x8, [x8, #0xd58]
  0xfffffff0270bd4fc: ldr x8, [x19, #0x5f8]
- 0xfffffff0270bd500: ldrb w9, [x8, #0xd79]
+ 0xfffffff0270be0c0: ldrb w9, [x8, #0xd81]
  0xfffffff0270bd504: tbz w9, #0x0, 0xfffffff0270bd514
- 0xfffffff0270bd508: ldr w9, [x8, #0x14]
+ 0xfffffff0270be0c8: ldr w9, [x8, #0x1c]
  0xfffffff0270bd510: b 0xfffffff0270bd530
- 0xfffffff0270bd514: ldrb w9, [x8, #0x18]
+ 0xfffffff0270be0d4: ldrb w9, [x8, #0x20]
  0xfffffff0270bd524: csel w9, w10, w9, ne
- 0xfffffff0270bd528: ldr w10, [x8, #0x14]
+ 0xfffffff0270be0e8: ldr w10, [x8, #0x1c]
  0xfffffff0270bd52c: orr w9, w9, w10
- 0xfffffff0270bd530: str w9, [x8, #0x14]
+ 0xfffffff0270be0f0: str w9, [x8, #0x1c]
  0xfffffff0270bd554: add x8, x8, #0xc28
- 0xfffffff0270bd558: mov w9, #0x272
+ 0xfffffff0270be118: mov w9, #0x273
```
##### `0xfffffff0270c6080` → `0xfffffff0270c6dc4` (681 → 792 instrs — refs: 't8110dart_read_dart_reg', '%s: dart %p (%s:%u): Invalid DART instance %u', 'down')
```diff
  0xfffffff0270c60bc: cmp w0, w9
- 0xfffffff0270c60c0: b.eq 0xfffffff0270c69b8
+ 0xfffffff0270c6e04: b.eq 0xfffffff0270c77f0
  0xfffffff0270c60d8: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270c60dc: cbz x8, 0xfffffff0270c69f4
+ 0xfffffff0270c6e20: cbz x8, 0xfffffff0270c782c
  0xfffffff0270c6104: cmp w10, #0x0
- 0xfffffff0270c6108: b.ne 0xfffffff0270c6ad0
+ 0xfffffff0270c6e4c: b.ne 0xfffffff0270c7960
  0xfffffff0270c6110: cmp w8, #0x3
- 0xfffffff0270c6114: b.ne 0xfffffff0270c677c
+ 0xfffffff0270c6e58: b.ne 0xfffffff0270c75b4
  0xfffffff0270c6118: ldrb w8, [x19, #0xc0e]
- 0xfffffff0270c611c: tbnz w8, #0x0, 0xfffffff0270c6a48
+ 0xfffffff0270c6e60: tbnz w8, #0x0, 0xfffffff0270c7870
  0xfffffff0270c6120: ldr w8, [x19, #0xbbc]
- 0xfffffff0270c6124: cbz w8, 0xfffffff0270c66dc
+ 0xfffffff0270c6e68: cbz w8, 0xfffffff0270c7514
  0xfffffff0270c615c: cmp x20, x8
- 0xfffffff0270c6160: b.hs 0xfffffff0270c66dc
+ 0xfffffff0270c6ea4: b.hs 0xfffffff0270c7514
  0xfffffff0270c616c: sub x8, x8, x20, lsl #3
- 0xfffffff0270c6170: add x27, x22, x8
- 0xfffffff0270c6174: eor x16, x22, x27
+ 0xfffffff0270c6eb4: add x28, x22, x8
+ 0xfffffff0270c6eb8: eor x16, x22, x28
  0xfffffff0270c617c: b.eq 0xfffffff0270c6184
- 0xfffffff0270c6180: movk x27, #0xc8a2, lsl #48
- 0xfffffff0270c6184: ldr x8, [x27]
+ 0xfffffff0270c6ec4: movk x28, #0xc8a2, lsl #48
+ 0xfffffff0270c6ec8: ldr x8, [x28]
  0xfffffff0270c6198: cmp x20, x9
- 0xfffffff0270c619c: b.hs 0xfffffff0270c68cc
+ 0xfffffff0270c6ee0: b.hs 0xfffffff0270c7704
  0xfffffff0270c61c4: cmp x20, x8
- 0xfffffff0270c61c8: b.hs 0xfffffff0270c67d0
- 0xfffffff0270c61cc: ldr x8, [x27]
+ 0xfffffff0270c6f0c: b.hs 0xfffffff0270c7608
+ 0xfffffff0270c6f10: ldr x8, [x28]
  0xfffffff0270c61d0: ldr w9, [x8, #0x760]
- 0xfffffff0270c61d4: str w9, [x27, #0x58]
+ 0xfffffff0270c6f18: str w9, [x28, #0x58]
  ... (15 changed ops total, truncated)
```
##### `0xfffffff0270bb354` → `0xfffffff0270bc070` (261 → 261 instrs — refs: 'nvme_instance->allowed_functions', 'call', 'nvme.c')
```diff
  0xfffffff0270bb378: ldr x8, [x20, #0x5f8]
- 0xfffffff0270bb37c: ldr w9, [x8, #0x14]
+ 0xfffffff0270bc098: ldr w9, [x8, #0x1c]
  0xfffffff0270bb380: tbz w9, #0x9, 0xfffffff0270bb4f8
- 0xfffffff0270bb384: ldrb w9, [x8, #0x18]
+ 0xfffffff0270bc0a0: ldrb w9, [x8, #0x20]
  0xfffffff0270bb3b0: bfi w10, w19, #4, #28
- 0xfffffff0270bb3b4: add x8, x8, #0x19
+ 0xfffffff0270bc0d0: add x8, x8, #0x21
  0xfffffff0270bb3dc: mov w10, #0x0
- 0xfffffff0270bb3e0: add x11, x8, #0x544
+ 0xfffffff0270bc0fc: add x11, x8, #0x54c
  0xfffffff0270bb414: b.ne 0xfffffff0270bb6e0
- 0xfffffff0270bb418: add x11, x9, #0x140
+ 0xfffffff0270bc134: add x11, x9, #0x148
  0xfffffff0270bb428: str w2, [x11, x21, lsl #2]
- 0xfffffff0270bb42c: add x10, x9, #0x130
+ 0xfffffff0270bc148: add x10, x9, #0x138
  0xfffffff0270bb434: add x24, x10, x21, lsl #7
- 0xfffffff0270bb438: add x9, x9, #0x120
+ 0xfffffff0270bc154: add x9, x9, #0x128
  0xfffffff0270bb478: ldr x8, [x20, #0x5f8]
- 0xfffffff0270bb47c: add x8, x8, #0x544
+ 0xfffffff0270bc198: add x8, x8, #0x54c
  0xfffffff0270bb4c0: ldr x10, [x20, #0x5f8]
- 0xfffffff0270bb4c4: add x10, x10, #0x19
+ 0xfffffff0270bc1e0: add x10, x10, #0x21
  0xfffffff0270bb518: add x9, x9, #0xc28
- 0xfffffff0270bb51c: mov w10, #0x272
+ 0xfffffff0270bc238: mov w10, #0x273
  0xfffffff0270bb674: bl 0xfffffff0270f353c
- 0xfffffff0270bb678: add x8, x8, #0x19
+ 0xfffffff0270bc394: add x8, x8, #0x21
  0xfffffff0270bb698: add x11, x11, #0x829
- 0xfffffff0270bb69c: mov w12, #0x51a
+ 0xfffffff0270bc3b8: mov w12, #0x537
  0xfffffff0270bb6dc: bl 0xfffffff0270f353c
- 0xfffffff0270bb6e0: add x8, x9, #0x544
+ 0xfffffff0270bc3fc: add x8, x9, #0x54c
  0xfffffff0270bb734: add x10, x10, #0x9fa
- 0xfffffff0270bb738: mov w12, #0x522
+ 0xfffffff0270bc454: mov w12, #0x53f
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270bcd34` → `0xfffffff0270bd8ec` (472 → 472 instrs — refs: 'addr', 'nvme_validation.h', 'validate_nvme_page')
```diff
  0xfffffff0270bcd5c: ldr x8, [x21, #0x5f8]
- 0xfffffff0270bcd60: ldr w9, [x8, #0x14]
+ 0xfffffff0270bd918: ldr w9, [x8, #0x1c]
  0xfffffff0270bce18: ldr x8, [x21, #0x5f8]
- 0xfffffff0270bce1c: add x8, x8, #0x19
+ 0xfffffff0270bd9d4: add x8, x8, #0x21
  0xfffffff0270bce34: b.ne 0xfffffff0270bd380
- 0xfffffff0270bce38: ldrb w9, [x8, #0x18]
+ 0xfffffff0270bd9f0: ldrb w9, [x8, #0x20]
  0xfffffff0270bce3c: tst w9, #0x1
- 0xfffffff0270bce40: mov w9, #0x120
- 0xfffffff0270bce44: mov w10, #0x130
+ 0xfffffff0270bd9f8: mov w9, #0x128
+ 0xfffffff0270bd9fc: mov w10, #0x138
  0xfffffff0270bce70: and w10, w9, #0x1f00
- 0xfffffff0270bce74: add x9, x8, #0x746
+ 0xfffffff0270bda2c: add x9, x8, #0x74e
  0xfffffff0270bce78: strh w10, [x9, x22, lsl #1]
- 0xfffffff0270bce7c: ldrb w10, [x8, #0xdc2]
+ 0xfffffff0270bda34: ldrb w10, [x8, #0xdca]
  0xfffffff0270bce9c: lsl x28, x22, #11
- 0xfffffff0270bcea0: ldr x10, [x8, #0xd60]
+ 0xfffffff0270bda58: ldr x10, [x8, #0xd68]
  0xfffffff0270bceac: str x27, [sp, #0x58]
- 0xfffffff0270bceb0: ldr x20, [x8, #0xd58]
+ 0xfffffff0270bda68: ldr x20, [x8, #0xd60]
  0xfffffff0270bceec: b.ne 0xfffffff0270bd3e4
- 0xfffffff0270bcef0: ldr x10, [x8, #0xd68]
+ 0xfffffff0270bdaa8: ldr x10, [x8, #0xd70]
  0xfffffff0270bcef8: b.lo 0xfffffff0270bcf0c
- 0xfffffff0270bcefc: ldr x8, [x8, #0xd70]
+ 0xfffffff0270bdab4: ldr x8, [x8, #0xd78]
  0xfffffff0270bcf5c: ldr x8, [x24, #0x5f8]
- 0xfffffff0270bcf60: ldr x9, [x8, #0xd68]
+ 0xfffffff0270bdb18: ldr x9, [x8, #0xd70]
  0xfffffff0270bcf68: b.lo 0xfffffff0270bcf7c
- 0xfffffff0270bcf6c: ldr x10, [x8, #0xd70]
+ 0xfffffff0270bdb24: ldr x10, [x8, #0xd78]
  0xfffffff0270bcfa4: mov x21, x20
- 0xfffffff0270bcfa8: add x8, x8, #0x746
+ 0xfffffff0270bdb60: add x8, x8, #0x74e
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270bd58c` → `0xfffffff0270be14c` (629 → 630 instrs — refs: 'NVMe', '/defaults', 'nvme-iboot-sptm-security')
```diff
  0xfffffff0270bd5f8: cmp w0, #0x1
- 0xfffffff0270bd5fc: b.ne 0xfffffff0270bde50
+ 0xfffffff0270be1bc: b.ne 0xfffffff0270bea14
  0xfffffff0270bd644: cmp w0, #0x1
- 0xfffffff0270bd648: b.ne 0xfffffff0270bde68
+ 0xfffffff0270be208: b.ne 0xfffffff0270bea2c
  0xfffffff0270bd668: cmp w0, #0x1
- 0xfffffff0270bd66c: b.ne 0xfffffff0270bde80
+ 0xfffffff0270be22c: b.ne 0xfffffff0270bea44
  0xfffffff0270bd69c: cset w9, eq
- 0xfffffff0270bd6a0: strb w9, [x8, #0xd79]
+ 0xfffffff0270be260: strb w9, [x8, #0xd81]
  0xfffffff0270bd6cc: mov w9, #0x1
- 0xfffffff0270bd6d0: strb w9, [x8, #0xd79]
+ 0xfffffff0270be290: strb w9, [x8, #0xd81]
  0xfffffff0270bd6d8: mov w9, #0x0
- 0xfffffff0270bd6dc: strb w9, [x8, #0xff1]
+ 0xfffffff0270be29c: strb w9, [x8, #0xff9]
  0xfffffff0270bd704: ldr x9, [x23, #0x5f8]
- 0xfffffff0270bd708: strb w8, [x9, #0x18]
+ 0xfffffff0270be2c8: strb w8, [x9, #0x20]
  0xfffffff0270bd734: mov w9, #0x1
- 0xfffffff0270bd738: strb w9, [x8, #0xd78]
+ 0xfffffff0270be2f8: strb w9, [x8, #0xd80]
  0xfffffff0270bd758: cmp w0, #0x1
- 0xfffffff0270bd75c: b.ne 0xfffffff0270bde98
+ 0xfffffff0270be31c: b.ne 0xfffffff0270bea5c
  0xfffffff0270bd794: ldr x9, [x23, #0x5f8]
- 0xfffffff0270bd798: strb w8, [x9, #0xdc2]
+ 0xfffffff0270be358: strb w8, [x9, #0xdca]
  0xfffffff0270bd7c0: ldr x9, [x23, #0x5f8]
- 0xfffffff0270bd7c4: strb w8, [x9, #0xff0]
+ 0xfffffff0270be384: strb w8, [x9, #0xff8]
  0xfffffff0270bd7e8: cmp w0, #0x1
- 0xfffffff0270bd7ec: b.ne 0xfffffff0270bdeb0
+ 0xfffffff0270be3ac: b.ne 0xfffffff0270bea74
  0xfffffff0270bd7f4: cmp w8, #0x3f
- 0xfffffff0270bd7f8: b.ls 0xfffffff0270bdec8
+ 0xfffffff0270be3b8: b.ls 0xfffffff0270bea8c
  0xfffffff0270bd808: cmp x8, #0xa
- 0xfffffff0270bd80c: b.ls 0xfffffff0270bdee0
+ 0xfffffff0270be3cc: b.ls 0xfffffff0270beaa4
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270c4794` → `0xfffffff0270c5358` (1408 → 1504 instrs — refs: 'state->power_state', 'dart_id', 't8110dart.c')
```diff
  0xfffffff0270c47cc: cmp w0, w8
- 0xfffffff0270c47d0: b.eq 0xfffffff0270c5bfc
+ 0xfffffff0270c5394: b.eq 0xfffffff0270c6898
  0xfffffff0270c47dc: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270c47e0: cbz x8, 0xfffffff0270c5c3c
+ 0xfffffff0270c53a4: cbz x8, 0xfffffff0270c68d8
  0xfffffff0270c4808: cmp w10, #0x0
- 0xfffffff0270c480c: b.ne 0xfffffff0270c5d40
+ 0xfffffff0270c53d0: b.ne 0xfffffff0270c6a10
  0xfffffff0270c4838: add x9, x9, #0xe22
- 0xfffffff0270c483c: mov w10, #0x17da
+ 0xfffffff0270c5400: mov w10, #0x1827
  0xfffffff0270c4874: ldrb w8, [x19, #0xbfc]
- 0xfffffff0270c4878: tbz w8, #0x0, 0xfffffff0270c5694
+ 0xfffffff0270c543c: tbz w8, #0x0, 0xfffffff0270c6330
  0xfffffff0270c48b8: cmp x8, x16
- 0xfffffff0270c48bc: b.hs 0xfffffff0270c5918
+ 0xfffffff0270c5480: b.hs 0xfffffff0270c65b4
  0xfffffff0270c48e0: ldr x2, [x9, x2]
- 0xfffffff0270c48e4: cbz x2, 0xfffffff0270c5810
+ 0xfffffff0270c54a8: cbz x2, 0xfffffff0270c64ac
  0xfffffff0270c4900: cmp x8, x16
- 0xfffffff0270c4904: b.hs 0xfffffff0270c5804
+ 0xfffffff0270c54c8: b.hs 0xfffffff0270c6480
  0xfffffff0270c4910: cmp x8, x16
- 0xfffffff0270c4914: b.hs 0xfffffff0270c5804
+ 0xfffffff0270c54d8: b.hs 0xfffffff0270c6480
  0xfffffff0270c4920: cmp x8, x16
- 0xfffffff0270c4924: b.hs 0xfffffff0270c5804
+ 0xfffffff0270c54e8: b.hs 0xfffffff0270c6480
  0xfffffff0270c4930: cmp x8, x16
- 0xfffffff0270c4934: b.hs 0xfffffff0270c5804
+ 0xfffffff0270c54f8: b.hs 0xfffffff0270c6480
  0xfffffff0270c4964: cmp w16, w8
- 0xfffffff0270c4968: b.ls 0xfffffff0270c56e8
+ 0xfffffff0270c552c: b.ls 0xfffffff0270c6384
  0xfffffff0270c4988: cmp w5, w8
- 0xfffffff0270c498c: b.ls 0xfffffff0270c56e8
+ 0xfffffff0270c5550: b.ls 0xfffffff0270c6384
  0xfffffff0270c49a0: cmp w5, w8
- 0xfffffff0270c49a4: b.ls 0xfffffff0270c56e8
+ 0xfffffff0270c5568: b.ls 0xfffffff0270c6384
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270c7c40` → `0xfffffff0270c8a9c` (1063 → 1063 instrs — refs: 'addr', 't8110dart.c', 't8110dart_addr_to_te_phy')
```diff
  0xfffffff0270c8340: add x8, x8, #0x1df
- 0xfffffff0270c8344: mov w9, #0x1ac9
+ 0xfffffff0270c91a0: mov w9, #0x1b16
  0xfffffff0270c84dc: add x8, x8, #0xe22
- 0xfffffff0270c84e0: mov w9, #0xfaa
+ 0xfffffff0270c933c: mov w9, #0xfbb
  0xfffffff0270c853c: add x8, x8, #0xe22
- 0xfffffff0270c8540: mov w9, #0xf8f
+ 0xfffffff0270c939c: mov w9, #0xfa0
  0xfffffff0270c857c: add x8, x8, #0xe22
- 0xfffffff0270c8580: mov w9, #0xf94
+ 0xfffffff0270c93dc: mov w9, #0xfa5
  0xfffffff0270c85bc: add x8, x8, #0xe22
- 0xfffffff0270c85c0: mov w9, #0xf9d
+ 0xfffffff0270c941c: mov w9, #0xfae
  0xfffffff0270c85fc: add x8, x8, #0xe22
- 0xfffffff0270c8600: mov w9, #0xfa6
+ 0xfffffff0270c945c: mov w9, #0xfb7
  0xfffffff0270c8670: add x8, x8, #0xe22
- 0xfffffff0270c8674: mov w9, #0xff3
+ 0xfffffff0270c94d0: mov w9, #0x1004
  0xfffffff0270c86e4: add x8, x8, #0xe22
- 0xfffffff0270c86e8: mov w9, #0x101a
+ 0xfffffff0270c9544: mov w9, #0x102b
  0xfffffff0270c8744: add x8, x8, #0xe22
- 0xfffffff0270c8748: mov w9, #0xfff
+ 0xfffffff0270c95a4: mov w9, #0x1010
  0xfffffff0270c87d0: add x10, x10, #0xe16
- 0xfffffff0270c87d4: mov w11, #0x100f
+ 0xfffffff0270c9630: mov w11, #0x1020
  0xfffffff0270c88e8: add x8, x8, #0xe22
- 0xfffffff0270c88ec: mov w9, #0xf2e
+ 0xfffffff0270c9748: mov w9, #0xf3f
  0xfffffff0270c89b4: add x8, x8, #0xe2a
- 0xfffffff0270c89b8: mov w9, #0xf36
+ 0xfffffff0270c9814: mov w9, #0xf47
  0xfffffff0270c8a24: add x8, x8, #0x1df
- 0xfffffff0270c8a28: mov w9, #0x1ad5
+ 0xfffffff0270c9884: mov w9, #0x1b22
  0xfffffff0270c8a7c: add x8, x8, #0xe22
- 0xfffffff0270c8a80: mov w9, #0xf52
+ 0xfffffff0270c98dc: mov w9, #0xf63
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270cabc4` → `0xfffffff0270cba20` (941 → 943 instrs — refs: '/chosen', 'debug-enabled', 'dart-clock-protection')
```diff
  0xfffffff0270cb4f4: ldr x19, [x8, #0x600]
- 0xfffffff0270cb4f8: cbz x19, 0xfffffff0270cb8a8
+ 0xfffffff0270cc354: cbz x19, 0xfffffff0270cc70c
  0xfffffff0270cb51c: cmp w0, #0x1
- 0xfffffff0270cb520: b.ne 0xfffffff0270cb8d0
+ 0xfffffff0270cc37c: b.ne 0xfffffff0270cc734
  0xfffffff0270cb558: cmp w8, #0x3
- 0xfffffff0270cb55c: b.ls 0xfffffff0270cb908
+ 0xfffffff0270cc3b8: b.ls 0xfffffff0270cc76c
  0xfffffff0270cb59c: cmp w0, #0x1
- 0xfffffff0270cb5a0: b.ne 0xfffffff0270cb7d8
+ 0xfffffff0270cc3fc: b.ne 0xfffffff0270cc63c
  0xfffffff0270cb5d4: ldur w8, [x29, #-0x54]
- 0xfffffff0270cb5d8: cbz w8, 0xfffffff0270cb930
+ 0xfffffff0270cc434: cbz w8, 0xfffffff0270cc794
  0xfffffff0270cb5f8: cmp w10, w11
- 0xfffffff0270cb5fc: b.ne 0xfffffff0270cb930
+ 0xfffffff0270cc458: b.ne 0xfffffff0270cc794
  0xfffffff0270cb608: cmp w8, #0x5
- 0xfffffff0270cb60c: b.ls 0xfffffff0270cb958
+ 0xfffffff0270cc468: b.ls 0xfffffff0270cc7bc
  0xfffffff0270cb614: cmp w8, w10
- 0xfffffff0270cb618: b.hs 0xfffffff0270cb980
+ 0xfffffff0270cc474: b.hs 0xfffffff0270cc7e4
  0xfffffff0270cb628: ldr x8, [x21, #0x1e8]
- 0xfffffff0270cb62c: cbz x8, 0xfffffff0270cb9b0
+ 0xfffffff0270cc488: cbz x8, 0xfffffff0270cc814
  0xfffffff0270cb634: cmp x9, #0x4, lsl #12
- 0xfffffff0270cb638: b.hi 0xfffffff0270cb9b0
+ 0xfffffff0270cc494: b.hi 0xfffffff0270cc814
  0xfffffff0270cb678: strb w8, [x9, #0x201]
- 0xfffffff0270cb67c: b 0xfffffff0270cb7d8
+ 0xfffffff0270cc4d8: b 0xfffffff0270cc63c
  0xfffffff0270cb6a8: cmp w8, #0x3
- 0xfffffff0270cb6ac: b.ls 0xfffffff0270cb9d4
+ 0xfffffff0270cc508: b.ls 0xfffffff0270cc838
  0xfffffff0270cb6e8: cmp w8, #0x8
- 0xfffffff0270cb6ec: b.ne 0xfffffff0270cb9fc
+ 0xfffffff0270cc548: b.ne 0xfffffff0270cc860
  0xfffffff0270cb72c: cmp w0, #0x1
- 0xfffffff0270cb730: b.ne 0xfffffff0270cb7d8
+ 0xfffffff0270cc58c: b.ne 0xfffffff0270cc63c
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270cba78` → `0xfffffff0270cc8dc` (3364 → 3378 instrs — refs: 'dart-id', 'name', 'dart-sep')
```diff
  0xfffffff0270cbaa8: stur x8, [x29, #-0x60]
- 0xfffffff0270cbaac: cbz x1, 0xfffffff0270ce6d8
+ 0xfffffff0270cc910: cbz x1, 0xfffffff0270cf550
  0xfffffff0270cbae4: cmp w0, #0x1
- 0xfffffff0270cbae8: b.ne 0xfffffff0270ce6f4
+ 0xfffffff0270cc94c: b.ne 0xfffffff0270cf56c
  0xfffffff0270cbaf0: cmp w8, #0x4
- 0xfffffff0270cbaf4: b.ne 0xfffffff0270ce720
+ 0xfffffff0270cc958: b.ne 0xfffffff0270cf598
  0xfffffff0270cbb00: cmp w21, #0x100
- 0xfffffff0270cbb04: b.hs 0xfffffff0270ce754
+ 0xfffffff0270cc968: b.hs 0xfffffff0270cf5cc
  0xfffffff0270cbb14: cmn w8, #0x1
- 0xfffffff0270cbb18: b.ne 0xfffffff0270ce784
+ 0xfffffff0270cc97c: b.ne 0xfffffff0270cf5fc
  0xfffffff0270cbb38: cmp w0, #0x1
- 0xfffffff0270cbb3c: b.ne 0xfffffff0270ce7b0
+ 0xfffffff0270cc9a0: b.ne 0xfffffff0270cf628
  0xfffffff0270cbb58: ldr x9, [x11, #0x1e8]
- 0xfffffff0270cbb5c: cbz x9, 0xfffffff0270ce7e4
+ 0xfffffff0270cc9c0: cbz x9, 0xfffffff0270cf65c
  0xfffffff0270cbb6c: cmp x8, x10
- 0xfffffff0270cbb70: b.lo 0xfffffff0270ce7e4
+ 0xfffffff0270cc9d4: b.lo 0xfffffff0270cf65c
  0xfffffff0270cbc5c: ldrb w8, [x19, #0xc13]
- 0xfffffff0270cbc60: tbnz w8, #0x0, 0xfffffff0270cea90
+ 0xfffffff0270ccac4: tbnz w8, #0x0, 0xfffffff0270cf908
  0xfffffff0270cbc98: cmn w0, #0x1
- 0xfffffff0270cbc9c: b.eq 0xfffffff0270ce7dc
+ 0xfffffff0270ccb00: b.eq 0xfffffff0270cf654
  0xfffffff0270cbca4: cmp w8, #0x4
- 0xfffffff0270cbca8: b.ne 0xfffffff0270ce678
+ 0xfffffff0270ccb0c: b.ne 0xfffffff0270cf4f0
  0xfffffff0270cbd28: ldrb w8, [x19, #0xbfb]
- 0xfffffff0270cbd2c: tbnz w8, #0x0, 0xfffffff0270ceadc
+ 0xfffffff0270ccb90: tbnz w8, #0x0, 0xfffffff0270cf954
  0xfffffff0270cbd98: cmp w8, #0x10
- 0xfffffff0270cbd9c: b.ne 0xfffffff0270ceb04
+ 0xfffffff0270ccc00: b.ne 0xfffffff0270cf97c
  0xfffffff0270cbe28: cmp w8, #0x4
- 0xfffffff0270cbe2c: b.ne 0xfffffff0270ce678
+ 0xfffffff0270ccc90: b.ne 0xfffffff0270cf4f0
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270e06a4` → `0xfffffff0270e1570` (221 → 219 instrs — refs: 'sptm_iommus.c', 'iommu_update_page_refcount', '%s(%s:%d) - fte(%p), fte->type(%s), current_iommu(%u)\n')
```diff
  0xfffffff0270e06b8: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270e06bc: cbz x8, 0xfffffff0270e08a4
+ 0xfffffff0270e1588: cbz x8, 0xfffffff0270e1768
  0xfffffff0270e06cc: cmp x9, #0x9
- 0xfffffff0270e06d0: b.hs 0xfffffff0270e08ac
+ 0xfffffff0270e159c: b.hs 0xfffffff0270e1770
  0xfffffff0270e06e8: ldrb w11, [x8]
- 0xfffffff0270e06ec: tbz w11, #0x0, 0xfffffff0270e09fc
+ 0xfffffff0270e15b8: tbz w11, #0x0, 0xfffffff0270e18c0
  0xfffffff0270e06fc: mrs x12, S3_6_C15_C8_0
- 0xfffffff0270e0700: cbz x12, 0xfffffff0270e08bc
+ 0xfffffff0270e15cc: cbz x12, 0xfffffff0270e1780
  0xfffffff0270e0710: cmp x13, #0x9
- 0xfffffff0270e0714: b.hs 0xfffffff0270e08c4
+ 0xfffffff0270e15e0: b.hs 0xfffffff0270e1788
  0xfffffff0270e0730: lsr x12, x13, x12
- 0xfffffff0270e0734: tbz w12, #0x0, 0xfffffff0270e08e0
+ 0xfffffff0270e1600: tbz w12, #0x0, 0xfffffff0270e17a4
  0xfffffff0270e0738: mrs x10, S3_6_C15_C8_0
- 0xfffffff0270e073c: cbz x10, 0xfffffff0270e091c
+ 0xfffffff0270e1608: cbz x10, 0xfffffff0270e17e0
  0xfffffff0270e074c: cmp x11, #0x9
- 0xfffffff0270e0750: b.hs 0xfffffff0270e0894
+ 0xfffffff0270e161c: b.hs 0xfffffff0270e1758
  0xfffffff0270e0760: ldrb w11, [x9, x11]
- 0xfffffff0270e0764: tbz w11, #0x0, 0xfffffff0270e09fc
+ 0xfffffff0270e1630: tbz w11, #0x0, 0xfffffff0270e18c0
  0xfffffff0270e0778: cmp w10, #0x6
- 0xfffffff0270e077c: b.eq 0xfffffff0270e0884
+ 0xfffffff0270e1648: b.eq 0xfffffff0270e1748
  0xfffffff0270e0780: mrs x10, S3_6_C15_C8_0
- 0xfffffff0270e0784: cbz x10, 0xfffffff0270e0924
+ 0xfffffff0270e1650: cbz x10, 0xfffffff0270e17e8
  0xfffffff0270e0794: cmp x11, #0x9
- 0xfffffff0270e0798: b.hs 0xfffffff0270e0894
+ 0xfffffff0270e1664: b.hs 0xfffffff0270e1758
  0xfffffff0270e07a8: ldrb w9, [x11]
- 0xfffffff0270e07ac: tbz w9, #0x0, 0xfffffff0270e09fc
+ 0xfffffff0270e1678: tbz w9, #0x0, 0xfffffff0270e18c0
  0xfffffff0270e07c0: cmp w12, #0x3
- 0xfffffff0270e07c4: b.ne 0xfffffff0270e092c
+ 0xfffffff0270e1690: b.ne 0xfffffff0270e17f0
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270e636c` → `0xfffffff0270e6ce8` (145 → 146 instrs — refs: '/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4B', ' Assertion failed: ', 'IS_PTE_INVALID(table_base[index + i])')
```diff
  0xfffffff0270e6390: str x5, [sp, #0x8]
- 0xfffffff0270e6394: cbz x0, 0xfffffff0270e6570
+ 0xfffffff0270e6d10: cbz x0, 0xfffffff0270e6ef0
  0xfffffff0270e639c: tst x4, #0x3fff
- 0xfffffff0270e63a0: b.ne 0xfffffff0270e6580
+ 0xfffffff0270e6d1c: b.ne 0xfffffff0270e6f00
  0xfffffff0270e63a4: ldr x8, [x0, #0x10]
- 0xfffffff0270e63a8: cbnz x8, 0xfffffff0270e6590
+ 0xfffffff0270e6d24: cbnz x8, 0xfffffff0270e6f10
  0xfffffff0270e63b8: ldr x27, [x0, x8]
- 0xfffffff0270e63bc: cbz x27, 0xfffffff0270e65a0
+ 0xfffffff0270e6d38: cbz x27, 0xfffffff0270e6f20
  0xfffffff0270e6420: cmp x28, #0x3
- 0xfffffff0270e6424: b.eq 0xfffffff0270e6540
+ 0xfffffff0270e6da0: b.eq 0xfffffff0270e6ec0
  0xfffffff0270e6430: cmp x9, #0x1
- 0xfffffff0270e6434: b.eq 0xfffffff0270e6550
+ 0xfffffff0270e6db0: b.eq 0xfffffff0270e6ed0
  0xfffffff0270e644c: tst x0, #0x3fff
- 0xfffffff0270e6450: b.ne 0xfffffff0270e6560
+ 0xfffffff0270e6dcc: b.ne 0xfffffff0270e6ee0
  0xfffffff0270e64f4: retab
+ 0xfffffff0270e6e74: bl 0xfffffff0270e6f30
  0xfffffff0270e64f8: adrp x0, 0xfffffff027015000
- 0xfffffff0270e64fc: add x0, x0, #0xd5b
+ 0xfffffff0270e6e7c: add x0, x0, #0x1ee
  0xfffffff0270e6508: bl 0xfffffff0270e65f8
- 0xfffffff0270e650c: mov w0, #0x540
+ 0xfffffff0270e6e8c: mov w0, #0x560
  0xfffffff0270e6544: add x1, x1, #0xd6b
- 0xfffffff0270e6548: mov w0, #0x558
+ 0xfffffff0270e6ec8: mov w0, #0x578
  0xfffffff0270e6554: add x1, x1, #0xd84
- 0xfffffff0270e6558: mov w0, #0x562
+ 0xfffffff0270e6ed8: mov w0, #0x582
  0xfffffff0270e6564: add x1, x1, #0xdda
- 0xfffffff0270e6568: mov w0, #0x568
+ 0xfffffff0270e6ee8: mov w0, #0x588
  0xfffffff0270e6574: add x1, x1, #0xce6
- 0xfffffff0270e6578: mov w0, #0x509
+ 0xfffffff0270e6ef8: mov w0, #0x529
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270e8508` → `0xfffffff0270e9434` (248 → 248 instrs — refs: 'result.status == 0', '(src != NULL) && (wkdm_scratch != NULL)', 'compressed_size > 0')
```diff
  0xfffffff0270e8768: add x1, x1, #0x3f6
- 0xfffffff0270e876c: mov w0, #0xb2d
+ 0xfffffff0270e9698: mov w0, #0xb34
  0xfffffff0270e8810: add x1, x1, #0x2b2
- 0xfffffff0270e8814: mov w0, #0xb6b
+ 0xfffffff0270e9740: mov w0, #0xb72
  0xfffffff0270e8820: add x1, x1, #0x2da
- 0xfffffff0270e8824: mov w0, #0xb6c
+ 0xfffffff0270e9750: mov w0, #0xb73
  0xfffffff0270e8830: add x1, x1, #0x2ee
- 0xfffffff0270e8834: mov w0, #0xb75
+ 0xfffffff0270e9760: mov w0, #0xb7c
  0xfffffff0270e8840: add x1, x1, #0x307
- 0xfffffff0270e8844: mov w0, #0xb79
+ 0xfffffff0270e9770: mov w0, #0xb80
  0xfffffff0270e885c: add x1, x1, #0x331
- 0xfffffff0270e8860: mov w0, #0xb8b
+ 0xfffffff0270e978c: mov w0, #0xb92
  0xfffffff0270e886c: add x1, x1, #0x551
- 0xfffffff0270e8870: mov w0, #0x1ce
+ 0xfffffff0270e979c: mov w0, #0x1ee
  0xfffffff0270e887c: add x1, x1, #0x56d
- 0xfffffff0270e8880: mov w0, #0x1cf
+ 0xfffffff0270e97ac: mov w0, #0x1ef
  0xfffffff0270e888c: add x1, x1, #0x589
- 0xfffffff0270e8890: mov w0, #0x1d0
+ 0xfffffff0270e97bc: mov w0, #0x1f0
  0xfffffff0270e889c: add x1, x1, #0x377
- 0xfffffff0270e88a0: mov w0, #0xb0c
+ 0xfffffff0270e97cc: mov w0, #0xb13
  0xfffffff0270e88ac: add x1, x1, #0x3ab
- 0xfffffff0270e88b0: mov w0, #0xb1b
+ 0xfffffff0270e97dc: mov w0, #0xb22
  0xfffffff0270e88bc: add x1, x1, #0x3cd
- 0xfffffff0270e88c0: mov w0, #0xb1c
+ 0xfffffff0270e97ec: mov w0, #0xb23
  0xfffffff0270e88cc: add x1, x1, #0x4a1
- 0xfffffff0270e88d0: mov w0, #0xb7f
+ 0xfffffff0270e97fc: mov w0, #0xb86
  0xfffffff0270e88dc: add x1, x1, #0xa4b
- 0xfffffff0270e88e0: mov w0, #0x164
+ 0xfffffff0270e980c: mov w0, #0x184
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270c9984` → `0xfffffff0270ca7e0` (688 → 688 instrs — refs: 'target_level', 'level', 'tte->raw')
```diff
  0xfffffff0270c9f44: add x8, x8, #0xc61
- 0xfffffff0270c9f48: mov w9, #0xe2e
+ 0xfffffff0270cada4: mov w9, #0xe3f
  0xfffffff0270c9fd0: add x8, x8, #0xe22
- 0xfffffff0270c9fd4: mov w9, #0xdaa
+ 0xfffffff0270cae30: mov w9, #0xdbb
  0xfffffff0270ca0a0: add x8, x8, #0xe2a
- 0xfffffff0270ca0a4: mov w9, #0xdb2
+ 0xfffffff0270caf00: mov w9, #0xdc3
  0xfffffff0270ca0b8: add x8, x8, #0x1df
- 0xfffffff0270ca0bc: mov w9, #0x1ad5
+ 0xfffffff0270caf18: mov w9, #0x1b22
  0xfffffff0270ca170: add x10, x10, #0xe22
- 0xfffffff0270ca174: mov w11, #0xdcc
+ 0xfffffff0270cafd0: mov w11, #0xddd
  0xfffffff0270ca1f0: add x10, x10, #0xe2a
- 0xfffffff0270ca1f4: mov w11, #0xdd0
+ 0xfffffff0270cb050: mov w11, #0xde1
  0xfffffff0270ca24c: add x10, x10, #0xe22
- 0xfffffff0270ca250: mov w11, #0xdd4
+ 0xfffffff0270cb0ac: mov w11, #0xde5
  0xfffffff0270ca318: add x8, x8, #0xc61
- 0xfffffff0270ca31c: mov w9, #0xdec
+ 0xfffffff0270cb178: mov w9, #0xdfd
  0xfffffff0270ca348: add x8, x8, #0x1df
- 0xfffffff0270ca34c: mov w9, #0x1ac9
+ 0xfffffff0270cb1a8: mov w9, #0x1b16
  0xfffffff0270ca3cc: add x8, x8, #0xe22
- 0xfffffff0270ca3d0: mov w9, #0xe14
+ 0xfffffff0270cb22c: mov w9, #0xe25
  0xfffffff0270ca438: add x8, x8, #0xc2e
- 0xfffffff0270ca43c: mov w9, #0xdb6
+ 0xfffffff0270cb298: mov w9, #0xdc7
```
##### `0xfffffff0270e5bb4` → `0xfffffff0270e652c` (121 → 122 instrs — refs: '!sptm_add_overflow(count, offset, &total_count)', '!sptm_add_overflow(page, count, &total_count)', '!sptm_add_overflow(bitmap->last_page, 1, &total_count)')
```diff
  0xfffffff0270e5cf4: add x1, x1, #0x925
- 0xfffffff0270e5cf8: mov w0, #0x39e
+ 0xfffffff0270e6670: mov w0, #0x3be
  0xfffffff0270e5d04: add x1, x1, #0x955
- 0xfffffff0270e5d08: mov w0, #0x3a9
+ 0xfffffff0270e6680: mov w0, #0x3c9
  0xfffffff0270e5d14: add x1, x1, #0x983
- 0xfffffff0270e5d18: mov w0, #0x3aa
+ 0xfffffff0270e6690: mov w0, #0x3ca
  0xfffffff0270e5d24: add x1, x1, #0x8a0
- 0xfffffff0270e5d28: mov w0, #0x3cb
+ 0xfffffff0270e66a0: mov w0, #0x3eb
  0xfffffff0270e5d34: add x1, x1, #0x8f1
- 0xfffffff0270e5d38: mov w0, #0x394
+ 0xfffffff0270e66b0: mov w0, #0x3b4
  0xfffffff0270e5d44: add x1, x1, #0x875
- 0xfffffff0270e5d48: mov w0, #0x3c2
+ 0xfffffff0270e66c0: mov w0, #0x3e2
+ 0xfffffff0270e66c4: bl 0xfffffff0270e5fb8
  0xfffffff0270e5d50: adrp x0, 0xfffffff027015000
- 0xfffffff0270e5d54: add x0, x0, #0xd5b
+ 0xfffffff0270e66d0: add x0, x0, #0x1ee
  0xfffffff0270e5d60: bl 0xfffffff0270e65f8
- 0xfffffff0270e5d64: mov w0, #0x3d5
+ 0xfffffff0270e66e0: mov w0, #0x3f5
```
##### `0xfffffff0270ea7ec` → `0xfffffff0270eb9b8` (288 → 288 instrs — refs: 'sptm_last_phys', 'sptm_first_phys', 'user_root_pt')
```diff
  0xfffffff0270ea9e0: add x8, x8, #0xfbd
- 0xfffffff0270ea9e4: mov w9, #0x2e4
+ 0xfffffff0270ebbb0: mov w9, #0x2e3
  0xfffffff0270eaa28: stp x8, x9, [sp, #0x20]
- 0xfffffff0270eaa2c: mov w8, #0x2eb
+ 0xfffffff0270ebbf8: mov w8, #0x2ea
  0xfffffff0270eaa60: add x8, x8, #0xfbd
- 0xfffffff0270eaa64: mov w9, #0x2fb
+ 0xfffffff0270ebc30: mov w9, #0x2fa
  0xfffffff0270eaa74: add x8, x8, #0xfbd
- 0xfffffff0270eaa78: mov w9, #0x2f3
+ 0xfffffff0270ebc44: mov w9, #0x2f2
  0xfffffff0270eaa88: add x8, x8, #0xfbd
- 0xfffffff0270eaa8c: mov w9, #0x302
+ 0xfffffff0270ebc58: mov w9, #0x301
  0xfffffff0270eaaec: stp x8, x9, [sp, #0x20]
- 0xfffffff0270eaaf0: mov w8, #0x311
+ 0xfffffff0270ebcbc: mov w8, #0x310
  0xfffffff0270eab2c: add x8, x8, #0xfbd
- 0xfffffff0270eab30: mov w9, #0x316
+ 0xfffffff0270ebcfc: mov w9, #0x315
  0xfffffff0270eabc4: add x8, x8, #0x88
- 0xfffffff0270eabc8: mov w9, #0x326
+ 0xfffffff0270ebd94: mov w9, #0x325
  0xfffffff0270eac0c: stp x0, x8, [sp, #0x18]
- 0xfffffff0270eac10: mov w8, #0x31f
+ 0xfffffff0270ebddc: mov w8, #0x31e
```
##### `0xfffffff0270c5d94` → `0xfffffff0270c6ad8` (80 → 80 instrs — refs: 't8110dart_set_ps_wr_dis', '/Library/Caches/com.apple.xbs/DA043924-204F-486E-9EC6-E67E4B', '%s: dart %s:%s:%d: Failed to set WR_DIS bit')
```diff
  0xfffffff0270c5e04: tbnz w8, #0x0, 0xfffffff0270c5e44
- 0xfffffff0270c5e08: mov w8, #0x1444
+ 0xfffffff0270c6b4c: mov w8, #0x1469
  0xfffffff0270c5e14: adrp x10, 0xfffffff02700a000
- 0xfffffff0270c5e18: add x10, x10, #0xd62
+ 0xfffffff0270c6b5c: add x10, x10, #0x91
  0xfffffff0270c5e54: add x11, x8, #0xbbe
- 0xfffffff0270c5e58: mov w8, #0x1430
+ 0xfffffff0270c6b9c: mov w8, #0x1455
  0xfffffff0270c5e64: adrp x10, 0xfffffff02700a000
- 0xfffffff0270c5e68: add x10, x10, #0xd62
+ 0xfffffff0270c6bac: add x10, x10, #0x91
  0xfffffff0270c5e80: bl 0xfffffff0270f34fc
- 0xfffffff0270c5e84: mov w8, #0x1431
+ 0xfffffff0270c6bc8: mov w8, #0x1456
  0xfffffff0270c5e90: adrp x10, 0xfffffff02700a000
- 0xfffffff0270c5e94: add x10, x10, #0xd62
+ 0xfffffff0270c6bd8: add x10, x10, #0x91
  0xfffffff0270c5ea8: bl 0xfffffff0270f34fc
- 0xfffffff0270c5eac: mov w8, #0x1446
+ 0xfffffff0270c6bf0: mov w8, #0x146b
  0xfffffff0270c5eb8: adrp x10, 0xfffffff02700a000
- 0xfffffff0270c5ebc: add x10, x10, #0xd62
+ 0xfffffff0270c6c00: add x10, x10, #0x91
```
</details>

#### Added Functions (3)

| New VA | Instrs | Referenced Strings |
| :--- | ---: | :--- |
| `0xfffffff0270b0eb8` | `38` | `uat_dekker_gate_lock`, `%s: UAT Dekker gate acquisition timed out after %llu ns (spun fo…` |
| `0xfffffff0270bcf24` | `145` | `nvme_instance->allowed_functions`, `call`, `nvme.c`, `validate_nvme_call_allowed`, +12 more |
| `0xfffffff0270e6f30` | `21` | — |
