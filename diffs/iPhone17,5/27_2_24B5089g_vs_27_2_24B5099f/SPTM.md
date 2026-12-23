# SPTM High-Level Diff: 27.2 beta 2 (24B5089g) → 27.2 beta 3 (24B5099f)

| Property | Old | New |
| :--- | :--- | :--- |
| **Binary Name** | `sptm.t8140.release` | `sptm.t8140.release` |
| **UUID** | `52F1BAF9-659D-3C08-9E02-AEF3EED8ABBC` | `33B5BFFD-A643-320A-B131-D1B5DF31DEAF` |
| **File Size** | `1,196,064` B | `1,212,448` B |
| **Semantic Strings** | `2539` | `2552` (+16 / -3) |

## Segment & Section Deltas

| Section | Old Size | New Size | Delta |
| :--- | ---: | ---: | ---: |
| `__TEXT.__cstring` | `0x1587f` (88191) | `0x15b39` (88889) | `+698` |
| `__TEXT.__const` | `0xa74` (2676) | `0xa74` (2676) | `0` |
| `__TEXT.__binname` | `0x40` (64) | `0x40` (64) | `0` |
| `__TEXT.__chain_starts` | `0x14` (20) | `0x14` (20) | `0` |
| `__DATA_CONST.__const` | `0x7c00` (31744) | `0x7c00` (31744) | `0` |
| `__LATE_CONST.__late_const` | `0x70870` (460912) | `0x70870` (460912) | `0` |
| `__TEXT_EXEC.__text` | `0x5fa30` (391728) | `0x60778` (395128) | `+3400` |
| `__TEXT_EXEC.__exc` | `0x2000` (8192) | `0x2000` (8192) | `0` |
| `__LAST.__pinst` | `0xc` (12) | `0xc` (12) | `0` |
| `__DATA.__data` | `0xf` (15) | `0xf` (15) | `0` |
| `__DATA.__auth_ptr` | `0x18` (24) | `0x18` (24) | `0` |
| `__DATA.__bss` | `0x60a8` (24744) | `0x60a8` (24744) | `0` |
| `__DATA.__common` | `0x8a88` (35464) | `0x8a88` (35464) | `0` |
| `__BOOTDATA.__data` | `0x18000` (98304) | `0x18000` (98304) | `0` |

## Categorized String & Security-Boundary Deltas

#### DART / IOMMU / UAT / SART (+13 / -0)

```diff
+ %s: Failed to verify TLBI
+ %s: The GMMU TLBI verification register should be 8B-aligned
+ %s: UAT Dekker gate acquisition timed out after %llu ns (spun for %llu cycles)
+ %s: UAT Dekker lock acquisition timed out after %llu ns (spun for %llu cycles)
+ %s: dart %p (%s:%u): relaxed_rw_protections and allow_pte_remap are not supported together
+ %s: gmmu-tlbi-verification-bit (%llu) is unset or out of range [0, 63]
+ %s: verify-gmmu-tlbis-at-sync is enabled but gmmu-tlbi-verification-reg is not set
+ gmmu-tlbi-verification-bit
+ gmmu-tlbi-verification-reg
+ uat_dekker_gate_lock
+ uat_dekkerlock_lock
+ uat_sync_outer_tlb_sapt_flush
+ verify-gmmu-tlbis-at-sync
```

#### Other (+3 / -3)

```diff
+ 0x4B1D000000000003ULL
+ SPTM-820.40.23|2026-09-27:19:59:11.633384|
+ hib_header_copy->handoffPageCount < HIB_HANDOFF_PAGECOUNT_LIMIT
- 0x4B1D000000000002ULL
- SPTM-820.40.20|2026-09-13:19:38:35.360456|
- wrprot
```

### __TEXT_EXEC.__text Function Diff

- **Functions**: `587` → `589` (`identical=487`, `changed=100`, `added=2`, `removed=0`)

#### Changed Functions

| Old VA | New VA | Instrs (Old → New) | Changed Ops | Referenced Strings |
| :--- | :--- | :---: | ---: | :--- |
| `0xfffffff0270af878` | `0xfffffff0270aff0c` | `1188 → 1332` | `120` | `UAT Global`, `/arm-io/sgx`, `agx-address-space-mgmt-mode`, `issue-gmmu-tlbis-at-retype`, +61 more |
| `0xfffffff0270abad4` | `0xfffffff0270abad4` | `268 → 373` | `101` | `uat_dekkerlock_lock`, `%s: UAT Dekker lock acquisition timed out after %llu ns (spun fo…`, `uat_dekker_gate_lock`, `%s: UAT Dekker gate acquisition timed out after %llu ns (spun fo…`, +19 more |
| `0xfffffff0270ac4a8` | `0xfffffff0270ac64c` | `211 → 317` | `93` | `uat_dekkerlock_lock`, `%s: UAT Dekker lock acquisition timed out after %llu ns (spun fo…`, `uat_dekker_gate_lock`, `%s: UAT Dekker gate acquisition timed out after %llu ns (spun fo…`, +16 more |
| `0xfffffff0270ae8d8` | `0xfffffff0270aedc8` | `191 → 296` | `91` | `uat_dekkerlock_lock`, `%s: UAT Dekker lock acquisition timed out after %llu ns (spun fo…`, `uat_dekker_gate_lock`, `%s: UAT Dekker gate acquisition timed out after %llu ns (spun fo…`, +22 more |
| `0xfffffff0270e9730` | `0xfffffff0270e9a90` | `306 → 325` | `27` | ` Hibernation Exit Panic: ` |
| `0xfffffff0270e9f40` | `0xfffffff0270ea2f0` | `192 → 192` | `26` | `/defaults`, `pmap-io-ranges`, `(addr & SPTM_PAGE_MASK) == 0`, `(len >> SPTM_PAGE_SHIFT) <= UINT32_MAX`, +3 more |
| `0xfffffff0270c9818` | `0xfffffff0270ca184` | `581 → 540` | `19` | `pte->raw`, `cur_dva`, `sid`, `dart_id`, +27 more |
| `0xfffffff0270e7584` | `0xfffffff0270e7e7c` | `2132 → 1773` | `19` | `/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5ED78…`, `Could not find device tree in handoff region`, `!(io_range->flags & HIB_PHYS_RANGE_FLAG_PROHIBITED)`, `chosen/memory-map`, +54 more |
| `0xfffffff0270eceac` | `0xfffffff0270ed940` | `691 → 864` | `16` | `sptm_last_phys`, `sptm_first_phys`, `paddr`, `sptm_validation.h`, +31 more |
| `0xfffffff0270ad5e4` | `0xfffffff0270ad930` | `211 → 316` | `15` | `uat_dekkerlock_lock`, `%s: UAT Dekker lock acquisition timed out after %llu ns (spun fo…`, `uat_dekker_gate_lock`, `%s: UAT Dekker gate acquisition timed out after %llu ns (spun fo…`, +16 more |
| `0xfffffff0270ca96c` | `0xfffffff0270cb234` | `1067 → 1067` | `14` | `addr`, `t8110dart.c`, `t8110dart_addr_to_te_phy`, `%s(%s:%d) - %s(%#llx)\n`, +44 more |
| `0xfffffff0270cd9b0` | `0xfffffff0270ce278` | `941 → 941` | `14` | `/chosen`, `debug-enabled`, `dart-clock-protection`, `dart-ps-wr-dis-entries`, +19 more |
| `0xfffffff0270ce864` | `0xfffffff0270cf12c` | `3364 → 3376` | `14` | `dart-id`, `name`, `dart-sep`, `txm-secure-channel-base`, +167 more |
| `0xfffffff0270ea3b0` | `0xfffffff0270ea760` | `145 → 146` | `14` | `/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5ED78…`, ` Assertion failed: `, `IS_PTE_INVALID(table_base[index + i])`, `level < LEAF_TABLE_LEVEL`, +7 more |
| `0xfffffff0270ea7f8` | `0xfffffff0270eac00` | `1865 → 2283` | `14` | `key-sptm-ctrr`, `key-xnu-ctrr`, `key-exclave-original`, `key-exclave`, +37 more |
| `0xfffffff0270ec51c` | `0xfffffff0270ecfac` | `248 → 248` | `14` | `result.status == 0`, `(src != NULL) && (wkdm_scratch != NULL)`, `compressed_size > 0`, `!is_immutable(dst_paddr)`, +10 more |
| `0xfffffff0270c6da4` | `0xfffffff0270c7710` | `1636 → 1636` | `11` | `state->power_state`, `dart_id`, `t8110dart.c`, `sptm_t8110dart_powerup`, +63 more |
| `0xfffffff0270cc72c` | `0xfffffff0270ccff4` | `705 → 705` | `11` | `target_level`, `level`, `tte->raw`, `t8110dart.c`, +28 more |
| `0xfffffff0270e2278` | `0xfffffff0270e2b70` | `57 → 57` | `10` | — |
| `0xfffffff0270c8cb0` | `0xfffffff0270c961c` | `730 → 730` | `9` | `t8110dart_read_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `down`, `sptm_t8110dart_disable_clock_protection`, +34 more |
| `0xfffffff0270e9bf8` | `0xfffffff0270e9fa4` | `121 → 122` | `9` | `!sptm_add_overflow(count, offset, &total_count)`, `!sptm_add_overflow(page, count, &total_count)`, `!sptm_add_overflow(bitmap->last_page, 1, &total_count)`, `!sptm_add_overflow(next_free_in_bank, bitmap_count, &total_count…`, +6 more |
| `0xfffffff0270c8834` | `0xfffffff0270c91a0` | `97 → 97` | `8` | `t8110dart_set_ps_wr_dis`, `/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5ED78…`, `%s: dart %s:%s:%d: Failed to set WR_DIS bit`, `dart_ps_wr_dis_map`, +6 more |
| `0xfffffff0270ab840` | `0xfffffff0270ab840` | `165 → 165` | `7` | `uat_instance->mode`, `info_type`, `uat_validation.c`, `validate_uat_get_info_type`, +4 more |
| `0xfffffff0270adae0` | `0xfffffff0270adfd0` | `598 → 598` | `7` | `*ptep`, `ptep`, `cur_vaddr`, `state_object`, +44 more |
| `0xfffffff0270ea240` | `0xfffffff0270ea5f0` | `92 → 92` | `7` | `(hib_ctx->page_list != NULL) && (hib_ctx->next_free_page != 0)`, `/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5ED78…`, `Invalid bitmap page attempted to be allocated`, `hib_ctx->restore_slide != 0`, +4 more |
| `0xfffffff0270cba18` | `0xfffffff0270cc2e0` | `572 → 572` | `6` | `target_level`, `level`, `ttes[level]->raw`, `t8110dart.c`, +23 more |
| `0xfffffff0270db3c4` | `0xfffffff0270dbcbc` | `3481 → 3481` | `6` | `/`, `/defaults`, `pmap-io-ranges`, `dynamic iboot`, +97 more |
| `0xfffffff0270ad2bc` | `0xfffffff0270ad608` | `202 → 202` | `5` | `paddr`, `sptm_internal.h`, `enforce_paddr_managed`, `%s(%s:%d) - %s(%#llx)\n`, +15 more |
| `0xfffffff0270cc308` | `0xfffffff0270ccbd0` | `265 → 265` | `5` | `t8110dart_verify_sid_config`, `%s: dart %p (%s:%u): DART instance %u: SID_CONFIG[%u] 0x%08x doe…`, `t8110dart_write_dart_reg`, `pio_write_verify_llc_err_inf_nrec`, +19 more |
| `0xfffffff0270ec8fc` | `0xfffffff0270ed38c` | `86 → 86` | `5` | `cur_page_pos <= max_page_size`, `*next_page_ptr != NULL`, `(serialize != NULL) && (buffer != NULL)`, `size != 0`, +1 more |
| `0xfffffff0270ab360` | `0xfffffff0270ab360` | `312 → 312` | `4` | `sptm_last_phys`, `sptm_first_phys`, `paddr`, `sptm_validation.h`, +22 more |
| `0xfffffff0270ad930` | `0xfffffff0270ade20` | `108 → 108` | `4` | `maximum`, `size`, `sptm_validation.h`, `validate_size`, +8 more |
| `0xfffffff0270aebd4` | `0xfffffff0270af268` | `183 → 183` | `4` | `uat_state_get_root_table_paddr`, `%s: %d is not a valid UAT state object type when getting TTBR%d`, `*ttep`, `ttep`, +15 more |
| `0xfffffff0270c4d18` | `0xfffffff0270c5684` | `305 → 305` | `4` | `state`, `t8110dart.c`, `t8110dart_enable_translation`, `%s(%s:%d) - %s(%#llx)\n`, +20 more |
| `0xfffffff0270ca4f8` | `0xfffffff0270cadc0` | `249 → 249` | `4` | `t8110dart_invalidate_tlb_by_dva`, `state`, `t8110dart_invalidate_tlb`, `/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5ED78…`, +13 more |
| `0xfffffff0270ac11c` | `0xfffffff0270ac2c0` | `227 → 227` | `3` | `context_id`, `uat_validation.c`, `validate_uat_context_id`, `%s(%s:%d) - %s(%#llx)\n`, +17 more |
| `0xfffffff0270ac7f4` | `0xfffffff0270acb40` | `127 → 127` | `3` | `uuc_segment_walker`, `%s: Invalid cur_seg_offset %zu %zu`, `seg_size`, `segment->num_mappings`, +7 more |
| `0xfffffff0270ac9f0` | `0xfffffff0270acd3c` | `203 → 203` | `3` | `cpu_page_tsd`, `%s: Type (%s) class of FTE (%p) does not match the type class of…`, `tlbi_info_for_tlbi_asid`, `%s: Provided CTXID %d does not fit in the ASID field`, +3 more |
| `0xfffffff0270acfe8` | `0xfffffff0270ad334` | `181 → 181` | `3` | `prev_pte`, `ptep`, `cur_vaddr`, `state_object`, +9 more |
| `0xfffffff0270aeeb0` | `0xfffffff0270af544` | `242 → 242` | `3` | `uat_state_get_root_table_paddr`, `ttbr0_refcnt`, `ttbr0_root_table_paddr`, `state_object`, +16 more |
| `0xfffffff0270b7b64` | `0xfffffff0270b84d0` | `67 → 67` | `3` | `chosen/hibernation`, `/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5ED78…`, `chosen/hibernation node not found in DT for key`, `key has unexpected size`, +2 more |
| `0xfffffff0270c38b8` | `0xfffffff0270c4224` | `196 → 196` | `3` | `t8110dart_write_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `pio_write_verify_llc_err_inf_nrec`, `%s: Nonrecoverable PIO error detected: vaddr: %p, value: 0x%016l…`, +13 more |
| `0xfffffff0270c52cc` | `0xfffffff0270c5c38` | `279 → 279` | `3` | `t8110dart_read_dart_reg`, `t8110dart_write_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `pio_write_verify_llc_err_inf_nrec`, +17 more |
| `0xfffffff0270c89b8` | `0xfffffff0270c9324` | `64 → 64` | `3` | `state`, `t8110dart_write_gapf_reg`, `%s: dart %p (%s:%u): Invalid GAPF instance %u`, `state->gapfs[instance].register_base`, +5 more |
| `0xfffffff0270ca12c` | `0xfffffff0270ca9f4` | `243 → 243` | `3` | `level`, `tte->raw`, `t8110dart.c`, `t8110dart_walk_tables`, +7 more |
| `0xfffffff0270d1ec4` | `0xfffffff0270d27bc` | `720 → 720` | `3` | `apf-bypass`, `%s-%d`, `vm-base`, `vm-size`, +33 more |
| `0xfffffff0270e7028` | `0xfffffff0270e7920` | `23 → 23` | `3` | — |
| `0xfffffff0270b8820` | `0xfffffff0270b918c` | `378 → 378` | `2` | `/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5ED78…`, `key is all-zero`, `key not found in DT`, `/Library/Caches/com.apple.xbs/D00A7475-8825-468B-815B-6D2B663EB9…` |
| `0xfffffff0270c2b60` | `0xfffffff0270c34cc` | `59 → 59` | `2` | `state`, `t8110dart_write_dart_reg`, `/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5ED78…`, `%s: dart %s:%s:%d: %s == NULL`, +4 more |
| `0xfffffff0270c3608` | `0xfffffff0270c3f74` | `147 → 147` | `2` | `t8110dart_read_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `state`, `t8110dart_poll`, +6 more |
| `0xfffffff0270c3bc8` | `0xfffffff0270c4534` | `164 → 164` | `2` | `t8110dart_write_smmu_reg`, `%s: dart %p (%s:%u): Invalid SMMU instance %u`, `pio_write_verify_llc_err_inf_nrec`, `%s: Nonrecoverable PIO error detected: vaddr: %p, value: 0x%016l…`, +10 more |
| `0xfffffff0270c5214` | `0xfffffff0270c5b80` | `17 → 17` | `2` | `state`, `t8110dart_sid_is_valid`, `/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5ED78…`, `%s: dart %s:%s:%d: %s == NULL`, +1 more |
| `0xfffffff0270c5288` | `0xfffffff0270c5bf4` | `17 → 17` | `2` | `state`, `t8110dart_sid_is_valid_apf_remap`, `/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5ED78…`, `%s: dart %s:%s:%d: %s == NULL`, +1 more |
| `0xfffffff0270c5728` | `0xfffffff0270c6094` | `1229 → 1229` | `2` | `t8110dart_init_instance`, `%s: dart %p (%s:%u): DART instance %u uses dual-vc-llt-workaroun…`, `%s: dart %p (%s:%u): DART instance %u: APF slice %u uses invalid…`, `%s: dart %p (%s:%u): DART instance %u: Invalid APF slice %u rang…`, +54 more |
| `0xfffffff0270c6b74` | `0xfffffff0270c74e0` | `71 → 71` | `2` | `state`, `t8110dart_verify_bypass`, `/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5ED78…`, `%s: dart %s:%s:%d: %s == NULL`, +4 more |
| `0xfffffff0270c6c90` | `0xfffffff0270c75fc` | `69 → 69` | `2` | `state`, `t8110dart_read_dapf_reg`, `/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5ED78…`, `%s: dart %s:%s:%d: %s == NULL`, +5 more |
| `0xfffffff0270c8ab8` | `0xfffffff0270c9424` | `72 → 72` | `2` | `state`, `t8110dart_write_dapf_reg`, `/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5ED78…`, `%s: dart %s:%s:%d: %s == NULL`, +5 more |
| `0xfffffff0270c8bd8` | `0xfffffff0270c9544` | `54 → 54` | `2` | `state`, `t8110dart_read_dart_reg`, `/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5ED78…`, `%s: dart %s:%s:%d: %s == NULL`, +4 more |
| `0xfffffff0270d1cf4` | `0xfffffff0270d25ec` | `41 → 41` | `2` | `state`, `dart_assert_prop_size`, `/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5ED78…`, `%s: dart %s:%s:%d: %s == NULL`, +3 more |
| `0xfffffff0270dea28` | `0xfffffff0270df320` | `348 → 348` | `2` | `AVAILABLE`, `sapt_paddr_to_pai`, `%s: Address 0x%llx not within DRAM`, `sptm_bootstrap_finalize`, +18 more |
| … | … | … | … | _40 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 100)</i></summary>

##### `0xfffffff0270af878` → `0xfffffff0270aff0c` (1188 → 1332 instrs — refs: 'UAT Global', '/arm-io/sgx', 'agx-address-space-mgmt-mode')
```diff
  0xfffffff0270af8c0: str x0, [x8, #0x1e8]
- 0xfffffff0270af8c4: cbz x0, 0xfffffff0270b0860
+ 0xfffffff0270aff58: cbz x0, 0xfffffff0270b10e8
  0xfffffff0270af8cc: ldr x19, [x8, #0x658]
- 0xfffffff0270af8d0: cbz x19, 0xfffffff0270b0878
+ 0xfffffff0270aff64: cbz x19, 0xfffffff0270b1100
  0xfffffff0270af8f0: cmp w0, #0x1
- 0xfffffff0270af8f4: b.ne 0xfffffff0270b0890
+ 0xfffffff0270aff88: b.ne 0xfffffff0270b1118
  0xfffffff0270af930: cmp w8, #0x4
- 0xfffffff0270af934: b.ne 0xfffffff0270b0858
+ 0xfffffff0270affc8: b.ne 0xfffffff0270b10cc
  0xfffffff0270af964: cmp w8, #0x4
- 0xfffffff0270af968: b.ne 0xfffffff0270b0858
+ 0xfffffff0270afffc: b.ne 0xfffffff0270b10cc
  0xfffffff0270af9bc: cmp w8, #0x4
- 0xfffffff0270af9c0: b.ne 0xfffffff0270b0858
+ 0xfffffff0270b0054: b.ne 0xfffffff0270b10cc
  0xfffffff0270af9f0: cmp w8, #0x4
- 0xfffffff0270af9f4: b.ne 0xfffffff0270b0858
+ 0xfffffff0270b0088: b.ne 0xfffffff0270b10cc
  0xfffffff0270afa10: adrp x9, 0xfffffff027092000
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
+ 0xfffffff0270b01d0: bl 0xfffffff0270d76f4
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
##### `0xfffffff0270abad4` → `0xfffffff0270abad4` (268 → 373 instrs — refs: 'uat_dekkerlock_lock', '%s: UAT Dekker lock acquisition timed out after %llu ns (spu', 'uat_dekker_gate_lock')
```diff
  0xfffffff0270abafc: cmp w20, #0x40
- 0xfffffff0270abb00: b.hs 0xfffffff0270abd10
+ 0xfffffff0270abb00: b.hs 0xfffffff0270abe9c
  0xfffffff0270abb14: ldr x8, [x21, #0x1e8]
- 0xfffffff0270abb18: ldr x8, [x8, #0x138]
+ 0xfffffff0270abb18: ldr x8, [x8, #0x148]
  0xfffffff0270abb28: ldr w8, [x8, x9]
- 0xfffffff0270abb2c: cbnz w8, 0xfffffff0270abdcc
+ 0xfffffff0270abb2c: cbnz w8, 0xfffffff0270abf58
  0xfffffff0270abb30: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270abb34: cbz x8, 0xfffffff0270abd5c
+ 0xfffffff0270abb34: cbz x8, 0xfffffff0270abee8
  0xfffffff0270abb68: cmp w10, #0x0
- 0xfffffff0270abb6c: b.ne 0xfffffff0270abea4
+ 0xfffffff0270abb6c: b.ne 0xfffffff0270ac048
  0xfffffff0270abb78: ldrb w10, [x9]
- 0xfffffff0270abb7c: tbz w10, #0x0, 0xfffffff0270abd68
+ 0xfffffff0270abb7c: tbz w10, #0x0, 0xfffffff0270abef4
  0xfffffff0270abb80: ldr x10, [x9, #0x8]
- 0xfffffff0270abb84: tbz w10, #0x0, 0xfffffff0270abd68
+ 0xfffffff0270abb84: tbz w10, #0x0, 0xfffffff0270abef4
  0xfffffff0270abbc0: tbz w9, #0x0, 0xfffffff0270abbd8
- 0xfffffff0270abbc4: add x8, x8, #0x82
+ 0xfffffff0270abbc4: add x8, x8, #0x92
  0xfffffff0270abbf4: tst w9, w10
- 0xfffffff0270abbf8: b.eq 0xfffffff0270abe20
+ 0xfffffff0270abbf8: b.eq 0xfffffff0270abfac
  0xfffffff0270abbfc: ldr x9, [x21, #0x1e8]
- 0xfffffff0270abc00: ldrb w9, [x9, #0x1a0]
+ 0xfffffff0270abc00: ldrb w9, [x9, #0x1b0]
  0xfffffff0270abc24: cmp w8, #0x40
- 0xfffffff0270abc28: b.hs 0xfffffff0270abe88
+ 0xfffffff0270abc28: b.hs 0xfffffff0270ac014
  0xfffffff0270abc34: dsb oshnxs
- 0xfffffff0270abc38: ldr x8, [x21, #0x1e8]
- 0xfffffff0270abc3c: ldrb w9, [x8, #0x80]
- 0xfffffff0270abc40: tbz w9, #0x0, 0xfffffff0270abc5c
- 0xfffffff0270abc44: add x8, x8, #0x82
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
+ 0xfffffff0270abd44: bl 0xfffffff0270f84bc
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
##### `0xfffffff0270ac4a8` → `0xfffffff0270ac64c` (211 → 317 instrs — refs: 'uat_dekkerlock_lock', '%s: UAT Dekker lock acquisition timed out after %llu ns (spu', 'uat_dekker_gate_lock')
```diff
  0xfffffff0270ac4e0: cmp w8, #0x1
- 0xfffffff0270ac4e4: b.ne 0xfffffff0270ac62c
+ 0xfffffff0270ac688: b.ne 0xfffffff0270ac92c
  0xfffffff0270ac504: bl 0xfffffff0270ac7f4
- 0xfffffff0270ac508: tbnz w0, #0x0, 0xfffffff0270ac6a8
+ 0xfffffff0270ac6ac: tbnz w0, #0x0, 0xfffffff0270ac9a8
  0xfffffff0270ac51c: ldr x9, [x9, #0x1e8]
- 0xfffffff0270ac520: ldr x9, [x9, #0x1b8]
+ 0xfffffff0270ac6c4: ldr x9, [x9, #0x1c8]
  0xfffffff0270ac524: cmp x8, x9
- 0xfffffff0270ac528: b.eq 0xfffffff0270ac6a8
+ 0xfffffff0270ac6cc: b.eq 0xfffffff0270ac9a8
  0xfffffff0270ac578: ldr x8, [x8, #0x180]
- 0xfffffff0270ac57c: cbz x8, 0xfffffff0270ac734
+ 0xfffffff0270ac720: cbz x8, 0xfffffff0270aca68
  0xfffffff0270ac58c: ldapr x10, [x9]
- 0xfffffff0270ac590: tbz w10, #0xb, 0xfffffff0270ac74c
+ 0xfffffff0270ac734: tbz w10, #0xb, 0xfffffff0270aca80
  0xfffffff0270ac604: dsb oshnxs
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
+ 0xfffffff0270ac8bc: bl 0xfffffff0270f84bc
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
##### `0xfffffff0270ae8d8` → `0xfffffff0270aedc8` (191 → 296 instrs — refs: 'uat_dekkerlock_lock', '%s: UAT Dekker lock acquisition timed out after %llu ns (spu', 'uat_dekker_gate_lock')
```diff
  0xfffffff0270ae92c: cmp w8, #0xfd
- 0xfffffff0270ae930: b.ls 0xfffffff0270aeb94
+ 0xfffffff0270aee20: b.ls 0xfffffff0270af228
  0xfffffff0270ae940: ldr x8, [x23, #0x1e8]
- 0xfffffff0270ae944: ldrb w8, [x8, #0x1a1]
+ 0xfffffff0270aee34: ldrb w8, [x8, #0x1b1]
  0xfffffff0270ae960: tst w11, w10
- 0xfffffff0270ae964: b.eq 0xfffffff0270aea68
+ 0xfffffff0270aee54: b.eq 0xfffffff0270af0e4
  0xfffffff0270ae990: tst x9, #0x3
- 0xfffffff0270ae994: b.ne 0xfffffff0270aea84
+ 0xfffffff0270aee84: b.ne 0xfffffff0270af100
  0xfffffff0270ae9c4: dsb oshnxs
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
+ 0xfffffff0270aefc4: bl 0xfffffff0270f84bc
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
##### `0xfffffff0270e9730` → `0xfffffff0270e9a90` (306 → 325 instrs — refs: ' Hibernation Exit Panic: ')
```diff
  0xfffffff0270e9730: pacibsp
- 0xfffffff0270e9734: stp x29, x30, [sp, #-0x10]!
- 0xfffffff0270e9738: mov x29, sp
+ 0xfffffff0270e9a94: stp x24, x23, [sp, #-0x40]!
+ 0xfffffff0270e9a98: stp x22, x21, [sp, #0x10]
+ 0xfffffff0270e9a9c: stp x20, x19, [sp, #0x20]
+ 0xfffffff0270e9aa0: stp x29, x30, [sp, #0x30]
+ 0xfffffff0270e9aa4: add x29, sp, #0x30
+ 0xfffffff0270e9aa8: mov x19, x4
+ 0xfffffff0270e9aac: mov x20, x3
+ 0xfffffff0270e9ab0: mov x21, x2
+ 0xfffffff0270e9ab4: mov x22, x1
+ 0xfffffff0270e9ab8: mov x23, x0
+ 0xfffffff0270e9abc: mrs x24, TPIDRRO_EL0
+ 0xfffffff0270e9ac0: cbz x24, 0xfffffff0270e9af0
+ 0xfffffff0270e9ac4: add x1, x24, #0x728
+ 0xfffffff0270e9ac8: mov w0, #0x30
+ 0xfffffff0270e9acc: bl 0xfffffff0270ab234
+ 0xfffffff0270e9ad0: add x1, x24, #0x758
+ 0xfffffff0270e9ad4: mov w0, #0x30
+ 0xfffffff0270e9ad8: bl 0xfffffff0270ab234
+ 0xfffffff0270e9adc: add x1, x24, #0x788
+ 0xfffffff0270e9ae0: mov w0, #0x20
+ 0xfffffff0270e9ae4: bl 0xfffffff0270ab234
  0xfffffff0270e973c: b 0xfffffff0270e9744
- 0xfffffff0270e9740: add x0, x0, #0x1
- 0xfffffff0270e9744: ldrb w8, [x0]
+ 0xfffffff0270e9aec: add x23, x23, #0x1
+ 0xfffffff0270e9af0: ldrb w8, [x23]
  0xfffffff0270e97a8: str w8, [x9, #0x4]
- 0xfffffff0270e97ac: sxtw x8, w1
+ 0xfffffff0270e9b58: sxtw x8, w22
  0xfffffff0270e9894: b 0xfffffff0270e9858
- 0xfffffff0270e9898: add x2, x2, #0x1
- 0xfffffff0270e989c: ldrb w8, [x2]
+ 0xfffffff0270e9c44: add x21, x21, #0x1
+ 0xfffffff0270e9c48: ldrb w8, [x21]
  0xfffffff0270e99dc: b.eq 0xfffffff0270e9a44
- 0xfffffff0270e99e0: lsr x10, x3, x8
+ 0xfffffff0270e9d8c: lsr x10, x20, x8
  ... (27 changed ops total, truncated)
```
##### `0xfffffff0270e9f40` → `0xfffffff0270ea2f0` (192 → 192 instrs — refs: '/defaults', 'pmap-io-ranges', '(addr & SPTM_PAGE_MASK) == 0')
```diff
  0xfffffff0270ea1e4: add x1, x1, #0x576
+ 0xfffffff0270ea598: mov w0, #0x2b0
+ 0xfffffff0270ea59c: bl 0xfffffff0270e9a30
+ 0xfffffff0270ea5a0: adrp x1, 0xfffffff027017000
+ 0xfffffff0270ea5a4: add x1, x1, #0x84d
+ 0xfffffff0270ea5a8: mov w0, #0x2ba
+ 0xfffffff0270ea5ac: bl 0xfffffff0270e9a30
+ 0xfffffff0270ea5b0: adrp x1, 0xfffffff027017000
+ 0xfffffff0270ea5b4: add x1, x1, #0x874
+ 0xfffffff0270ea5b8: mov w0, #0x2cd
+ 0xfffffff0270ea5bc: bl 0xfffffff0270e9a30
+ 0xfffffff0270ea5c0: adrp x1, 0xfffffff027017000
+ 0xfffffff0270ea5c4: add x1, x1, #0x803
  0xfffffff0270ea1f0: adrp x1, 0xfffffff027017000
- 0xfffffff0270ea1f4: add x1, x1, #0x593
- 0xfffffff0270ea1f8: mov w0, #0x29a
- 0xfffffff0270ea1fc: bl 0xfffffff0270e96d4
- 0xfffffff0270ea200: adrp x1, 0xfffffff027017000
- 0xfffffff0270ea204: add x1, x1, #0x5ba
- 0xfffffff0270ea208: mov w0, #0x2ad
- 0xfffffff0270ea20c: bl 0xfffffff0270e96d4
- 0xfffffff0270ea210: adrp x1, 0xfffffff027017000
  0xfffffff0270ea214: add x1, x1, #0x549
- 0xfffffff0270ea218: mov w0, #0x270
- 0xfffffff0270ea21c: bl 0xfffffff0270e96d4
- 0xfffffff0270ea220: adrp x1, 0xfffffff027017000
- 0xfffffff0270ea224: add x1, x1, #0x549
- 0xfffffff0270ea228: mov w0, #0x275
+ 0xfffffff0270ea5d8: mov w0, #0x295
  0xfffffff0270ea234: add x1, x1, #0x568
- 0xfffffff0270ea238: mov w0, #0x27b
+ 0xfffffff0270ea5e8: mov w0, #0x29b
```
##### `0xfffffff0270c9818` → `0xfffffff0270ca184` (581 → 540 instrs — refs: 'pte->raw', 'cur_dva', 'sid')
```diff
  0xfffffff0270c9818: pacibsp
- 0xfffffff0270c981c: sub sp, sp, #0x120
- 0xfffffff0270c9820: stp x28, x27, [sp, #0xc0]
- 0xfffffff0270c9824: stp x26, x25, [sp, #0xd0]
- 0xfffffff0270c9828: stp x24, x23, [sp, #0xe0]
- 0xfffffff0270c982c: stp x22, x21, [sp, #0xf0]
- 0xfffffff0270c9830: stp x20, x19, [sp, #0x100]
- 0xfffffff0270c9834: stp x29, x30, [sp, #0x110]
- 0xfffffff0270c9838: add x29, sp, #0x110
- 0xfffffff0270c983c: and x20, x0, #0xff
+ 0xfffffff0270ca188: sub sp, sp, #0x110
+ 0xfffffff0270ca18c: stp x28, x27, [sp, #0xb0]
+ 0xfffffff0270ca190: stp x26, x25, [sp, #0xc0]
+ 0xfffffff0270ca194: stp x24, x23, [sp, #0xd0]
+ 0xfffffff0270ca198: stp x22, x21, [sp, #0xe0]
+ 0xfffffff0270ca19c: stp x20, x19, [sp, #0xf0]
+ 0xfffffff0270ca1a0: stp x29, x30, [sp, #0x100]
+ 0xfffffff0270ca1a4: add x29, sp, #0x100
+ 0xfffffff0270ca1a8: and x24, x0, #0xff
  0xfffffff0270c9844: add x8, x8, #0x960
- 0xfffffff0270c9848: ldrh w0, [x8, x20, lsl #1]
+ 0xfffffff0270ca1b4: ldrh w0, [x8, x24, lsl #1]
  0xfffffff0270c9850: cmp w0, w8
- 0xfffffff0270c9854: b.eq 0xfffffff0270c9d9c
- 0xfffffff0270c9858: mov x27, x4
+ 0xfffffff0270ca1c0: b.eq 0xfffffff0270ca664
+ 0xfffffff0270ca1c4: mov x28, x4
  0xfffffff0270c9860: mov x19, x2
- 0xfffffff0270c9864: mov x21, x1
+ 0xfffffff0270ca1d0: mov x26, x1
  0xfffffff0270c9868: bl 0xfffffff0270e374c
- 0xfffffff0270c986c: ldr x24, [x0, #0x10]
- 0xfffffff0270c9870: ldrb w8, [x24, #0xbf8]
- 0xfffffff0270c9874: cbz w8, 0xfffffff0270c9dd0
- 0xfffffff0270c9878: ldrb w8, [x24, #0xc0a]
+ 0xfffffff0270ca1d8: ldr x27, [x0, #0x10]
+ 0xfffffff0270ca1dc: ldrb w8, [x27, #0xbf8]
+ 0xfffffff0270ca1e0: cbz w8, 0xfffffff0270ca698
+ 0xfffffff0270ca1e4: ldrb w8, [x27, #0xc0a]
  0xfffffff0270c98a4: csel x8, x16, x8, ne
- 0xfffffff0270c98a8: and w1, w21, #0xff
- 0xfffffff0270c98ac: mov x0, x24
+ 0xfffffff0270ca214: and w1, w26, #0xff
+ 0xfffffff0270ca218: mov x0, x27
  ... (19 changed ops total, truncated)
```
##### `0xfffffff0270e7584` → `0xfffffff0270e7e7c` (2132 → 1773 instrs — refs: '/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5', 'Could not find device tree in handoff region', '!(io_range->flags & HIB_PHYS_RANGE_FLAG_PROHIBITED)')
```diff
  0xfffffff0270e7584: pacibsp
- 0xfffffff0270e7588: stp x28, x27, [sp, #-0x60]!
- 0xfffffff0270e758c: stp x26, x25, [sp, #0x10]
- 0xfffffff0270e7590: stp x24, x23, [sp, #0x20]
- 0xfffffff0270e7594: stp x22, x21, [sp, #0x30]
- 0xfffffff0270e7598: stp x20, x19, [sp, #0x40]
- 0xfffffff0270e759c: stp x29, x30, [sp, #0x50]
- 0xfffffff0270e75a0: add x29, sp, #0x50
- 0xfffffff0270e75a4: sub sp, sp, #0x1f0
- 0xfffffff0270e75a8: ubfiz x19, x0, #14, #32
- 0xfffffff0270e75ac: ldr w8, [x19, #0x64c]
- 0xfffffff0270e75b0: ldr w9, [x19, #0x20]
+ 0xfffffff0270e7e80: sub sp, sp, #0x1d0
+ 0xfffffff0270e7e84: stp x28, x27, [sp, #0x170]
+ 0xfffffff0270e7e88: stp x26, x25, [sp, #0x180]
+ 0xfffffff0270e7e8c: stp x24, x23, [sp, #0x190]
+ 0xfffffff0270e7e90: stp x22, x21, [sp, #0x1a0]
+ 0xfffffff0270e7e94: stp x20, x19, [sp, #0x1b0]
+ 0xfffffff0270e7e98: stp x29, x30, [sp, #0x1c0]
+ 0xfffffff0270e7e9c: add x29, sp, #0x1c0
+ 0xfffffff0270e7ea0: ubfiz x20, x0, #14, #32
+ 0xfffffff0270e7ea4: ldr w8, [x20, #0x64c]
+ 0xfffffff0270e7ea8: ldr w9, [x20, #0x20]
  0xfffffff0270e75b4: lsl w9, w9, #14
- 0xfffffff0270e75b8: add x8, x8, x19
+ 0xfffffff0270e7eb0: add x8, x8, x20
  0xfffffff0270e75c0: add x22, x8, #0x650
- 0xfffffff0270e75c4: ldr w9, [x19, #0x88]
- 0xfffffff0270e75c8: ldr w8, [x19, #0x30]
- 0xfffffff0270e75cc: ldr x3, [x19, #0x8]
+ 0xfffffff0270e7ebc: ldr w9, [x20, #0x88]
+ 0xfffffff0270e7ec0: ldr w8, [x20, #0x30]
+ 0xfffffff0270e7ec4: ldr x3, [x20, #0x8]
  0xfffffff0270e75d0: add x21, x22, x9
- 0xfffffff0270e75d4: sub x9, x21, x19
+ 0xfffffff0270e7ecc: sub x9, x21, x20
  0xfffffff0270e75dc: cmp x3, x9
- 0xfffffff0270e75e0: b.ls 0xfffffff0270e9448
- 0xfffffff0270e75e4: adds x9, x19, x3
- 0xfffffff0270e75e8: b.hs 0xfffffff0270e941c
+ 0xfffffff0270e7ed8: b.ls 0xfffffff0270e97a4
+ 0xfffffff0270e7edc: adds x9, x20, x3
+ 0xfffffff0270e7ee0: b.hs 0xfffffff0270e9778
  ... (19 changed ops total, truncated)
```
##### `0xfffffff0270eceac` → `0xfffffff0270ed940` (691 → 864 instrs — refs: 'sptm_last_phys', 'sptm_first_phys', 'paddr')
```diff
  0xfffffff0270eceac: pacibsp
- 0xfffffff0270eceb0: sub sp, sp, #0xb0
- 0xfffffff0270eceb4: stp x28, x27, [sp, #0x50]
- 0xfffffff0270eceb8: stp x26, x25, [sp, #0x60]
- 0xfffffff0270ecebc: stp x24, x23, [sp, #0x70]
- 0xfffffff0270ecec0: stp x22, x21, [sp, #0x80]
- 0xfffffff0270ecec4: stp x20, x19, [sp, #0x90]
- 0xfffffff0270ecec8: stp x29, x30, [sp, #0xa0]
- 0xfffffff0270ececc: add x29, sp, #0xa0
+ 0xfffffff0270ed944: sub sp, sp, #0xd0
+ 0xfffffff0270ed948: stp x28, x27, [sp, #0x70]
+ 0xfffffff0270ed94c: stp x26, x25, [sp, #0x80]
+ 0xfffffff0270ed950: stp x24, x23, [sp, #0x90]
+ 0xfffffff0270ed954: stp x22, x21, [sp, #0xa0]
+ 0xfffffff0270ed958: stp x20, x19, [sp, #0xb0]
+ 0xfffffff0270ed95c: stp x29, x30, [sp, #0xc0]
+ 0xfffffff0270ed960: add x29, sp, #0xc0
  0xfffffff0270ecef0: ccmp x19, x9, #0x2, hs
- 0xfffffff0270ecef4: b.hs 0xfffffff0270ed490
+ 0xfffffff0270ed988: b.hs 0xfffffff0270edf20
  0xfffffff0270ecf00: cmp w9, #0x44
- 0xfffffff0270ecf04: b.hs 0xfffffff0270ed4e0
+ 0xfffffff0270ed998: b.hs 0xfffffff0270edf70
  0xfffffff0270ecf10: cmp w9, #0x44
- 0xfffffff0270ecf14: b.hs 0xfffffff0270ed4e8
+ 0xfffffff0270ed9a8: b.hs 0xfffffff0270edf78
  0xfffffff0270ecf54: cmp w10, #0x0
- 0xfffffff0270ecf58: b.ne 0xfffffff0270ed534
+ 0xfffffff0270ed9ec: b.ne 0xfffffff0270edfc4
  0xfffffff0270ecf7c: cmp w10, w11
- 0xfffffff0270ecf80: b.ne 0xfffffff0270ed650
+ 0xfffffff0270eda14: b.ne 0xfffffff0270ee0e0
  0xfffffff0270ecfb4: b.eq 0xfffffff0270ecfbc
- 0xfffffff0270ecfb8: tbnz w10, #0x0, 0xfffffff0270ed750
+ 0xfffffff0270eda4c: tbnz w10, #0x0, 0xfffffff0270ee1e0
  0xfffffff0270ecfdc: mov x10, x24
- 0xfffffff0270ecfe0: b.ne 0xfffffff0270ed754
+ 0xfffffff0270eda74: b.ne 0xfffffff0270ee1e4
  0xfffffff0270ed00c: csel x9, x9, x10, ne
- 0xfffffff0270ed010: tbz w9, #0x0, 0xfffffff0270ed584
+ 0xfffffff0270edaa4: tbz w9, #0x0, 0xfffffff0270ee014
  ... (16 changed ops total, truncated)
```
##### `0xfffffff0270ad5e4` → `0xfffffff0270ad930` (211 → 316 instrs — refs: 'uat_dekkerlock_lock', '%s: UAT Dekker lock acquisition timed out after %llu ns (spu', 'uat_dekker_gate_lock')
```diff
  0xfffffff0270ad60c: ldrb w8, [x8, #0x319]
- 0xfffffff0270ad610: tbnz w8, #0x0, 0xfffffff0270ad8f0
+ 0xfffffff0270ad95c: tbnz w8, #0x0, 0xfffffff0270adde0
  0xfffffff0270ad61c: bl 0xfffffff0270c02fc
- 0xfffffff0270ad620: ldp x9, x22, [x0, #0x28]
- 0xfffffff0270ad624: cmp x9, x22
- 0xfffffff0270ad628: b.hs 0xfffffff0270ad834
+ 0xfffffff0270ad96c: ldp x9, x23, [x0, #0x28]
+ 0xfffffff0270ad970: cmp x9, x23
+ 0xfffffff0270ad974: b.hs 0xfffffff0270add0c
  0xfffffff0270ad634: add x24, x9, #0x1
- 0xfffffff0270ad638: neg x25, x22
+ 0xfffffff0270ad984: neg x25, x23
  0xfffffff0270ad640: mov w26, #0x1
- 0xfffffff0270ad644: adrp x23, 0xfffffff027092000
+ 0xfffffff0270ad990: adrp x22, 0xfffffff027092000
  0xfffffff0270ad6c4: cbz x9, 0xfffffff0270ad650
- 0xfffffff0270ad6c8: ldr x9, [x23, #0x1e8]
- 0xfffffff0270ad6cc: ldr x9, [x9, #0x1b8]
+ 0xfffffff0270ada14: ldr x9, [x22, #0x1e8]
+ 0xfffffff0270ada18: ldr x9, [x9, #0x1c8]
  0xfffffff0270ad6d8: b 0xfffffff0270ad710
- 0xfffffff0270ad6dc: ldr x8, [x23, #0x1e8]
- 0xfffffff0270ad6e0: ldrb w8, [x8, #0x1a1]
+ 0xfffffff0270ada28: ldr x8, [x22, #0x1e8]
+ 0xfffffff0270ada2c: ldrb w8, [x8, #0x1b1]
  0xfffffff0270ad718: mov w19, #0x1
- 0xfffffff0270ad71c: b 0xfffffff0270ad7e4
+ 0xfffffff0270ada68: b 0xfffffff0270adc88
  0xfffffff0270ad724: tbz w8, #0x0, 0xfffffff0270ad7d0
- 0xfffffff0270ad728: lsl x20, x22, #14
+ 0xfffffff0270ada74: lsl x20, x23, #14
  0xfffffff0270ad750: b.hi 0xfffffff0270ad7d8
- 0xfffffff0270ad754: ldr x8, [x23, #0x1e8]
- 0xfffffff0270ad758: ldr x10, [x8, #0x138]
+ 0xfffffff0270adaa0: ldr x8, [x22, #0x1e8]
+ 0xfffffff0270adaa4: ldr x10, [x8, #0x148]
  0xfffffff0270ad768: ldr w11, [x8]
- 0xfffffff0270ad76c: cbnz w11, 0xfffffff0270ad874
+ 0xfffffff0270adab8: cbnz w11, 0xfffffff0270add4c
  ... (15 changed ops total, truncated)
```
##### `0xfffffff0270ca96c` → `0xfffffff0270cb234` (1067 → 1067 instrs — refs: 'addr', 't8110dart.c', 't8110dart_addr_to_te_phy')
```diff
  0xfffffff0270cb070: add x8, x8, #0x707
- 0xfffffff0270cb074: mov w9, #0x1b03
+ 0xfffffff0270cb93c: mov w9, #0x1b16
  0xfffffff0270cb210: add x8, x8, #0x318
- 0xfffffff0270cb214: mov w9, #0xfb1
+ 0xfffffff0270cbadc: mov w9, #0xfbb
  0xfffffff0270cb270: add x8, x8, #0x318
- 0xfffffff0270cb274: mov w9, #0xf96
+ 0xfffffff0270cbb3c: mov w9, #0xfa0
  0xfffffff0270cb2b0: add x8, x8, #0x318
- 0xfffffff0270cb2b4: mov w9, #0xf9b
+ 0xfffffff0270cbb7c: mov w9, #0xfa5
  0xfffffff0270cb2f0: add x8, x8, #0x318
- 0xfffffff0270cb2f4: mov w9, #0xfa4
+ 0xfffffff0270cbbbc: mov w9, #0xfae
  0xfffffff0270cb330: add x8, x8, #0x318
- 0xfffffff0270cb334: mov w9, #0xfad
+ 0xfffffff0270cbbfc: mov w9, #0xfb7
  0xfffffff0270cb3a4: add x8, x8, #0x318
- 0xfffffff0270cb3a8: mov w9, #0xffa
+ 0xfffffff0270cbc70: mov w9, #0x1004
  0xfffffff0270cb418: add x8, x8, #0x318
- 0xfffffff0270cb41c: mov w9, #0x1021
+ 0xfffffff0270cbce4: mov w9, #0x102b
  0xfffffff0270cb478: add x8, x8, #0x318
- 0xfffffff0270cb47c: mov w9, #0x1006
+ 0xfffffff0270cbd44: mov w9, #0x1010
  0xfffffff0270cb504: add x10, x10, #0x30c
- 0xfffffff0270cb508: mov w11, #0x1016
+ 0xfffffff0270cbdd0: mov w11, #0x1020
  0xfffffff0270cb61c: add x8, x8, #0x318
- 0xfffffff0270cb620: mov w9, #0xf35
+ 0xfffffff0270cbee8: mov w9, #0xf3f
  0xfffffff0270cb6e8: add x8, x8, #0x320
- 0xfffffff0270cb6ec: mov w9, #0xf3d
+ 0xfffffff0270cbfb4: mov w9, #0xf47
  0xfffffff0270cb75c: add x8, x8, #0x707
- 0xfffffff0270cb760: mov w9, #0x1b0f
+ 0xfffffff0270cc028: mov w9, #0x1b22
  0xfffffff0270cb7b4: add x8, x8, #0x318
- 0xfffffff0270cb7b8: mov w9, #0xf59
+ 0xfffffff0270cc080: mov w9, #0xf63
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270cd9b0` → `0xfffffff0270ce278` (941 → 941 instrs — refs: '/chosen', 'debug-enabled', 'dart-clock-protection')
```diff
  0xfffffff0270ce690: retab
- 0xfffffff0270ce694: mov w8, #0xb19
+ 0xfffffff0270cef5c: mov w8, #0xb23
  0xfffffff0270ce6a0: adrp x10, 0xfffffff02700b000
- 0xfffffff0270ce6a4: add x10, x10, #0x258
+ 0xfffffff0270cef6c: add x10, x10, #0x47e
  0xfffffff0270ce6bc: stp x0, x20, [sp, #0x20]
- 0xfffffff0270ce6c0: mov w8, #0xb1e
+ 0xfffffff0270cef88: mov w8, #0xb28
  0xfffffff0270ce6c8: stp x0, x21, [sp, #0x20]
- 0xfffffff0270ce6cc: mov w8, #0xb76
+ 0xfffffff0270cef94: mov w8, #0xb80
  0xfffffff0270ce6d8: adrp x10, 0xfffffff02700b000
- 0xfffffff0270ce6dc: add x10, x10, #0x258
+ 0xfffffff0270cefa4: add x10, x10, #0x47e
  0xfffffff0270ce6f0: bl 0xfffffff0270f7774
- 0xfffffff0270ce6f4: mov w8, #0xb25
+ 0xfffffff0270cefbc: mov w8, #0xb2f
  0xfffffff0270ce700: adrp x10, 0xfffffff02700b000
- 0xfffffff0270ce704: add x10, x10, #0x258
+ 0xfffffff0270cefcc: add x10, x10, #0x47e
  0xfffffff0270ce718: bl 0xfffffff0270f7774
- 0xfffffff0270ce71c: mov w8, #0xb38
+ 0xfffffff0270cefe4: mov w8, #0xb42
  0xfffffff0270ce728: adrp x10, 0xfffffff02700b000
- 0xfffffff0270ce72c: add x10, x10, #0x258
+ 0xfffffff0270ceff4: add x10, x10, #0x47e
  0xfffffff0270ce750: adrp x10, 0xfffffff02700b000
- 0xfffffff0270ce754: add x10, x10, #0x258
+ 0xfffffff0270cf01c: add x10, x10, #0x47e
  0xfffffff0270ce780: adrp x10, 0xfffffff02700b000
- 0xfffffff0270ce784: add x10, x10, #0x258
+ 0xfffffff0270cf04c: add x10, x10, #0x47e
  0xfffffff0270ce7bc: b 0xfffffff0270ce434
- 0xfffffff0270ce7c0: mov w8, #0xb48
+ 0xfffffff0270cf088: mov w8, #0xb52
  0xfffffff0270ce7cc: adrp x10, 0xfffffff02700b000
- 0xfffffff0270ce7d0: add x10, x10, #0x258
+ 0xfffffff0270cf098: add x10, x10, #0x47e
  0xfffffff0270ce7e4: bl 0xfffffff0270f7774
- 0xfffffff0270ce7e8: mov w8, #0xb50
+ 0xfffffff0270cf0b0: mov w8, #0xb5a
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270ce864` → `0xfffffff0270cf12c` (3364 → 3376 instrs — refs: 'dart-id', 'name', 'dart-sep')
```diff
  0xfffffff0270ce894: stur x8, [x29, #-0x60]
- 0xfffffff0270ce898: cbz x1, 0xfffffff0270d14c4
+ 0xfffffff0270cf160: cbz x1, 0xfffffff0270d1d98
  0xfffffff0270ce8d0: cmp w0, #0x1
- 0xfffffff0270ce8d4: b.ne 0xfffffff0270d14e0
+ 0xfffffff0270cf19c: b.ne 0xfffffff0270d1db4
  0xfffffff0270ce8dc: cmp w8, #0x4
- 0xfffffff0270ce8e0: b.ne 0xfffffff0270d150c
+ 0xfffffff0270cf1a8: b.ne 0xfffffff0270d1de0
  0xfffffff0270ce8ec: cmp w21, #0x100
- 0xfffffff0270ce8f0: b.hs 0xfffffff0270d1540
+ 0xfffffff0270cf1b8: b.hs 0xfffffff0270d1e14
  0xfffffff0270ce900: cmn w8, #0x1
- 0xfffffff0270ce904: b.ne 0xfffffff0270d1570
+ 0xfffffff0270cf1cc: b.ne 0xfffffff0270d1e44
  0xfffffff0270ce924: cmp w0, #0x1
- 0xfffffff0270ce928: b.ne 0xfffffff0270d159c
+ 0xfffffff0270cf1f0: b.ne 0xfffffff0270d1e70
  0xfffffff0270ce944: ldr x9, [x11, #0x2b8]
- 0xfffffff0270ce948: cbz x9, 0xfffffff0270d15d0
+ 0xfffffff0270cf210: cbz x9, 0xfffffff0270d1ea4
  0xfffffff0270ce958: cmp x8, x10
- 0xfffffff0270ce95c: b.lo 0xfffffff0270d15d0
+ 0xfffffff0270cf224: b.lo 0xfffffff0270d1ea4
  0xfffffff0270cea48: ldrb w8, [x19, #0xc13]
- 0xfffffff0270cea4c: tbnz w8, #0x0, 0xfffffff0270d187c
+ 0xfffffff0270cf314: tbnz w8, #0x0, 0xfffffff0270d2150
  0xfffffff0270cea84: cmn w0, #0x1
- 0xfffffff0270cea88: b.eq 0xfffffff0270d15c8
+ 0xfffffff0270cf350: b.eq 0xfffffff0270d1e9c
  0xfffffff0270cea90: cmp w8, #0x4
- 0xfffffff0270cea94: b.ne 0xfffffff0270d1464
+ 0xfffffff0270cf35c: b.ne 0xfffffff0270d1d38
  0xfffffff0270ceb14: ldrb w8, [x19, #0xbfb]
- 0xfffffff0270ceb18: tbnz w8, #0x0, 0xfffffff0270d18c8
+ 0xfffffff0270cf3e0: tbnz w8, #0x0, 0xfffffff0270d219c
  0xfffffff0270ceb84: cmp w8, #0x10
- 0xfffffff0270ceb88: b.ne 0xfffffff0270d18f0
+ 0xfffffff0270cf450: b.ne 0xfffffff0270d21c4
  0xfffffff0270cec14: cmp w8, #0x4
- 0xfffffff0270cec18: b.ne 0xfffffff0270d1464
+ 0xfffffff0270cf4e0: b.ne 0xfffffff0270d1d38
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270ea3b0` → `0xfffffff0270ea760` (145 → 146 instrs — refs: '/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5', ' Assertion failed: ', 'IS_PTE_INVALID(table_base[index + i])')
```diff
  0xfffffff0270ea3d4: str x5, [sp, #0x8]
- 0xfffffff0270ea3d8: cbz x0, 0xfffffff0270ea5b4
+ 0xfffffff0270ea788: cbz x0, 0xfffffff0270ea968
  0xfffffff0270ea3e0: tst x4, #0x3fff
- 0xfffffff0270ea3e4: b.ne 0xfffffff0270ea5c4
+ 0xfffffff0270ea794: b.ne 0xfffffff0270ea978
  0xfffffff0270ea3e8: ldr x8, [x0, #0x10]
- 0xfffffff0270ea3ec: cbnz x8, 0xfffffff0270ea5d4
+ 0xfffffff0270ea79c: cbnz x8, 0xfffffff0270ea988
  0xfffffff0270ea3fc: ldr x27, [x0, x8]
- 0xfffffff0270ea400: cbz x27, 0xfffffff0270ea5e4
+ 0xfffffff0270ea7b0: cbz x27, 0xfffffff0270ea998
  0xfffffff0270ea464: cmp x28, #0x3
- 0xfffffff0270ea468: b.eq 0xfffffff0270ea584
+ 0xfffffff0270ea818: b.eq 0xfffffff0270ea938
  0xfffffff0270ea474: cmp x9, #0x1
- 0xfffffff0270ea478: b.eq 0xfffffff0270ea594
+ 0xfffffff0270ea828: b.eq 0xfffffff0270ea948
  0xfffffff0270ea490: tst x0, #0x3fff
- 0xfffffff0270ea494: b.ne 0xfffffff0270ea5a4
+ 0xfffffff0270ea844: b.ne 0xfffffff0270ea958
  0xfffffff0270ea538: retab
+ 0xfffffff0270ea8ec: bl 0xfffffff0270ea9a8
  0xfffffff0270ea53c: adrp x0, 0xfffffff027016000
- 0xfffffff0270ea540: add x0, x0, #0x7ed
+ 0xfffffff0270ea8f4: add x0, x0, #0xa67
  0xfffffff0270ea54c: bl 0xfffffff0270ea63c
- 0xfffffff0270ea550: mov w0, #0x540
+ 0xfffffff0270ea904: mov w0, #0x560
  0xfffffff0270ea588: add x1, x1, #0x84a
- 0xfffffff0270ea58c: mov w0, #0x558
+ 0xfffffff0270ea940: mov w0, #0x578
  0xfffffff0270ea598: add x1, x1, #0x863
- 0xfffffff0270ea59c: mov w0, #0x562
+ 0xfffffff0270ea950: mov w0, #0x582
  0xfffffff0270ea5a8: add x1, x1, #0x8b9
- 0xfffffff0270ea5ac: mov w0, #0x568
+ 0xfffffff0270ea960: mov w0, #0x588
  0xfffffff0270ea5b8: add x1, x1, #0x7c5
- 0xfffffff0270ea5bc: mov w0, #0x509
+ 0xfffffff0270ea970: mov w0, #0x529
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270ea7f8` → `0xfffffff0270eac00` (1865 → 2283 instrs — refs: 'key-sptm-ctrr', 'key-xnu-ctrr', 'key-exclave-original')
```diff
  0xfffffff0270ea814: add x29, sp, #0x50
- 0xfffffff0270ea818: sub sp, sp, #0x110
+ 0xfffffff0270eac20: sub sp, sp, #0x190
  0xfffffff0270ea828: stur x8, [x29, #-0x60]
- 0xfffffff0270ea82c: mrs x27, TPIDRRO_EL0
- 0xfffffff0270ea830: cbz x27, 0xfffffff0270ec1d4
+ 0xfffffff0270eac34: mrs x22, TPIDRRO_EL0
+ 0xfffffff0270eac38: cbz x22, 0xfffffff0270ecc44
  0xfffffff0270ea834: mov x23, x0
- 0xfffffff0270ea838: ldp x9, x8, [x27, #0x18]
+ 0xfffffff0270eac40: ldp x9, x8, [x22, #0x18]
  0xfffffff0270ea878: str w8, [x9, #0x4]
- 0xfffffff0270ea87c: ldr x22, [x27, #0x70]
- 0xfffffff0270ea880: mov x0, x22
+ 0xfffffff0270eac84: ldr x27, [x22, #0x70]
+ 0xfffffff0270eac88: mov x0, x27
  0xfffffff0270ea8c4: add x1, x1, #0x938
- 0xfffffff0270ea8c8: add x0, x22, #0x1e4
+ 0xfffffff0270eacd0: add x0, x27, #0x1e4
  0xfffffff0270ea8d0: bl 0xfffffff0270a6144
- 0xfffffff0270ea8d4: cbz w0, 0xfffffff0270ec3d8
+ 0xfffffff0270eacdc: cbz w0, 0xfffffff0270ece58
  0xfffffff0270ea8dc: add x1, x1, #0x938
- 0xfffffff0270ea8e0: add x0, x22, #0x214
+ 0xfffffff0270eace8: add x0, x27, #0x214
  0xfffffff0270ea8e8: bl 0xfffffff0270a6144
- 0xfffffff0270ea8ec: cbz w0, 0xfffffff0270ec3e8
+ 0xfffffff0270eacf4: cbz w0, 0xfffffff0270ece68
  0xfffffff0270ea8f4: add x1, x1, #0x938
- 0xfffffff0270ea8f8: add x0, x22, #0x244
+ 0xfffffff0270ead00: add x0, x27, #0x244
  0xfffffff0270ea900: bl 0xfffffff0270a6144
- 0xfffffff0270ea904: cbz w0, 0xfffffff0270ec3f8
+ 0xfffffff0270ead0c: cbz w0, 0xfffffff0270ece78
  0xfffffff0270ea90c: add x1, x1, #0x938
- 0xfffffff0270ea910: add x0, x22, #0x274
+ 0xfffffff0270ead18: add x0, x27, #0x274
  0xfffffff0270ea918: bl 0xfffffff0270a6144
- 0xfffffff0270ea91c: cbz w0, 0xfffffff0270ec408
+ 0xfffffff0270ead24: cbz w0, 0xfffffff0270ece88
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270ec51c` → `0xfffffff0270ecfac` (248 → 248 instrs — refs: 'result.status == 0', '(src != NULL) && (wkdm_scratch != NULL)', 'compressed_size > 0')
```diff
  0xfffffff0270ec77c: add x1, x1, #0xed5
- 0xfffffff0270ec780: mov w0, #0xb2d
+ 0xfffffff0270ed210: mov w0, #0xb34
  0xfffffff0270ec824: add x1, x1, #0xd91
- 0xfffffff0270ec828: mov w0, #0xb6b
+ 0xfffffff0270ed2b8: mov w0, #0xb72
  0xfffffff0270ec834: add x1, x1, #0xdb9
- 0xfffffff0270ec838: mov w0, #0xb6c
+ 0xfffffff0270ed2c8: mov w0, #0xb73
  0xfffffff0270ec844: add x1, x1, #0xdcd
- 0xfffffff0270ec848: mov w0, #0xb75
+ 0xfffffff0270ed2d8: mov w0, #0xb7c
  0xfffffff0270ec854: add x1, x1, #0xde6
- 0xfffffff0270ec858: mov w0, #0xb79
+ 0xfffffff0270ed2e8: mov w0, #0xb80
  0xfffffff0270ec870: add x1, x1, #0xe10
- 0xfffffff0270ec874: mov w0, #0xb8b
+ 0xfffffff0270ed304: mov w0, #0xb92
  0xfffffff0270ec880: add x1, x1, #0x30
- 0xfffffff0270ec884: mov w0, #0x1ce
+ 0xfffffff0270ed314: mov w0, #0x1ee
  0xfffffff0270ec890: add x1, x1, #0x4c
- 0xfffffff0270ec894: mov w0, #0x1cf
+ 0xfffffff0270ed324: mov w0, #0x1ef
  0xfffffff0270ec8a0: add x1, x1, #0x68
- 0xfffffff0270ec8a4: mov w0, #0x1d0
+ 0xfffffff0270ed334: mov w0, #0x1f0
  0xfffffff0270ec8b0: add x1, x1, #0xe56
- 0xfffffff0270ec8b4: mov w0, #0xb0c
+ 0xfffffff0270ed344: mov w0, #0xb13
  0xfffffff0270ec8c0: add x1, x1, #0xe8a
- 0xfffffff0270ec8c4: mov w0, #0xb1b
+ 0xfffffff0270ed354: mov w0, #0xb22
  0xfffffff0270ec8d0: add x1, x1, #0xeac
- 0xfffffff0270ec8d4: mov w0, #0xb1c
+ 0xfffffff0270ed364: mov w0, #0xb23
  0xfffffff0270ec8e0: add x1, x1, #0xf80
- 0xfffffff0270ec8e4: mov w0, #0xb7f
+ 0xfffffff0270ed374: mov w0, #0xb86
  0xfffffff0270ec8f0: add x1, x1, #0x52a
- 0xfffffff0270ec8f4: mov w0, #0x164
+ 0xfffffff0270ed384: mov w0, #0x184
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270c6da4` → `0xfffffff0270c7710` (1636 → 1636 instrs — refs: 'state->power_state', 'dart_id', 't8110dart.c')
```diff
  0xfffffff0270c6e4c: add x9, x9, #0x318
- 0xfffffff0270c6e50: mov w10, #0x1814
+ 0xfffffff0270c77bc: mov w10, #0x1827
  0xfffffff0270c8024: str x8, [sp, #0x20]
- 0xfffffff0270c8028: mov w8, #0x1a5a
+ 0xfffffff0270c8994: mov w8, #0x1a6d
  0xfffffff0270c8034: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c8038: add x10, x10, #0x258
+ 0xfffffff0270c89a4: add x10, x10, #0x47e
  0xfffffff0270c8520: str x8, [sp, #0x20]
- 0xfffffff0270c8524: mov w8, #0x1465
+ 0xfffffff0270c8e90: mov w8, #0x1478
  0xfffffff0270c8530: b 0xfffffff0270c8034
- 0xfffffff0270c8534: mov w8, #0x1466
+ 0xfffffff0270c8ea0: mov w8, #0x1479
  0xfffffff0270c8540: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c8544: add x10, x10, #0x258
+ 0xfffffff0270c8eb0: add x10, x10, #0x47e
  0xfffffff0270c8558: bl 0xfffffff0270f7774
- 0xfffffff0270c855c: mov w8, #0x1469
+ 0xfffffff0270c8ec8: mov w8, #0x147c
  0xfffffff0270c8568: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c856c: add x10, x10, #0x258
+ 0xfffffff0270c8ed8: add x10, x10, #0x47e
  0xfffffff0270c8640: add x9, x9, #0x124
- 0xfffffff0270c8644: mov w11, #0x1640
+ 0xfffffff0270c8fb0: mov w11, #0x1653
  0xfffffff0270c86ac: add x10, x10, #0xd4
- 0xfffffff0270c86b0: mov w11, #0x1463
+ 0xfffffff0270c901c: mov w11, #0x1476
  0xfffffff0270c86fc: add x8, x8, #0x2af
- 0xfffffff0270c8700: mov w11, #0x180f
+ 0xfffffff0270c906c: mov w11, #0x1822
```
##### `0xfffffff0270cc72c` → `0xfffffff0270ccff4` (705 → 705 instrs — refs: 'target_level', 'level', 'tte->raw')
```diff
  0xfffffff0270cccf8: add x8, x8, #0x157
- 0xfffffff0270cccfc: mov w9, #0xe35
+ 0xfffffff0270cd5c4: mov w9, #0xe3f
  0xfffffff0270ccddc: add x8, x8, #0x318
- 0xfffffff0270ccde0: mov w9, #0xdb1
+ 0xfffffff0270cd6a8: mov w9, #0xdbb
  0xfffffff0270ccea4: add x8, x8, #0x320
- 0xfffffff0270ccea8: mov w9, #0xdb9
+ 0xfffffff0270cd770: mov w9, #0xdc3
  0xfffffff0270ccec0: add x8, x8, #0x707
- 0xfffffff0270ccec4: mov w9, #0x1b0f
+ 0xfffffff0270cd78c: mov w9, #0x1b22
  0xfffffff0270ccf74: add x10, x10, #0x318
- 0xfffffff0270ccf78: mov w11, #0xdd3
+ 0xfffffff0270cd840: mov w11, #0xddd
  0xfffffff0270ccfec: add x10, x10, #0x320
- 0xfffffff0270ccff0: mov w11, #0xdd7
+ 0xfffffff0270cd8b8: mov w11, #0xde1
  0xfffffff0270cd040: add x10, x10, #0x318
- 0xfffffff0270cd044: mov w11, #0xddb
+ 0xfffffff0270cd90c: mov w11, #0xde5
  0xfffffff0270cd10c: add x8, x8, #0x157
- 0xfffffff0270cd110: mov w9, #0xdf3
+ 0xfffffff0270cd9d8: mov w9, #0xdfd
  0xfffffff0270cd13c: add x8, x8, #0x707
- 0xfffffff0270cd140: mov w9, #0x1b03
+ 0xfffffff0270cda08: mov w9, #0x1b16
  0xfffffff0270cd1bc: add x8, x8, #0x318
- 0xfffffff0270cd1c0: mov w9, #0xe1b
+ 0xfffffff0270cda88: mov w9, #0xe25
  0xfffffff0270cd224: add x8, x8, #0x124
- 0xfffffff0270cd228: mov w9, #0xdbd
+ 0xfffffff0270cdaf0: mov w9, #0xdc7
```
##### `0xfffffff0270e2278` → `0xfffffff0270e2b70` (57 → 57 instrs)
```diff
  0xfffffff0270e2288: ldr x8, [x8, #0x1e8]
- 0xfffffff0270e228c: ldp x10, x9, [x8, #0x140]
+ 0xfffffff0270e2b84: ldp x10, x9, [x8, #0x150]
  0xfffffff0270e229c: b.lo 0xfffffff0270e2314
- 0xfffffff0270e22a0: ldp x10, x9, [x8, #0x150]
+ 0xfffffff0270e2b98: ldp x10, x9, [x8, #0x160]
  0xfffffff0270e22b0: b.lo 0xfffffff0270e2314
- 0xfffffff0270e22b4: ldp x10, x9, [x8, #0x160]
+ 0xfffffff0270e2bac: ldp x10, x9, [x8, #0x170]
  0xfffffff0270e22c4: b.lo 0xfffffff0270e2314
- 0xfffffff0270e22c8: ldp x10, x9, [x8, #0x170]
+ 0xfffffff0270e2bc0: ldp x10, x9, [x8, #0x180]
  0xfffffff0270e22d8: b.lo 0xfffffff0270e2314
- 0xfffffff0270e22dc: ldr x9, [x8, #0x180]
+ 0xfffffff0270e2bd4: ldr x9, [x8, #0x190]
  0xfffffff0270e22e4: b.lo 0xfffffff0270e22f8
- 0xfffffff0270e22e8: ldr x10, [x8, #0x188]
+ 0xfffffff0270e2be0: ldr x10, [x8, #0x198]
  0xfffffff0270e22f4: b.lo 0xfffffff0270e2314
- 0xfffffff0270e22f8: ldr x9, [x8, #0x190]
+ 0xfffffff0270e2bf0: ldr x9, [x8, #0x1a0]
  0xfffffff0270e2300: b.lo 0xfffffff0270e2320
- 0xfffffff0270e2304: ldr x10, [x8, #0x198]
+ 0xfffffff0270e2bfc: ldr x10, [x8, #0x1a8]
  0xfffffff0270e231c: ret
- 0xfffffff0270e2320: ldp x10, x9, [x8, #0x118]
+ 0xfffffff0270e2c18: ldp x10, x9, [x8, #0x128]
  0xfffffff0270e2330: cset w9, lo
- 0xfffffff0270e2334: ldp x10, x8, [x8, #0x128]
+ 0xfffffff0270e2c2c: ldp x10, x8, [x8, #0x138]
```
##### `0xfffffff0270c8cb0` → `0xfffffff0270c961c` (730 → 730 instrs — refs: 't8110dart_read_dart_reg', '%s: dart %p (%s:%u): Invalid DART instance %u', 'down')
```diff
  0xfffffff0270c9534: str x8, [sp, #0x20]
- 0xfffffff0270c9538: mov w8, #0x1a5a
+ 0xfffffff0270c9ea4: mov w8, #0x1a6d
  0xfffffff0270c9618: str x8, [sp, #0x20]
- 0xfffffff0270c961c: mov w8, #0x147e
+ 0xfffffff0270c9f88: mov w8, #0x1491
  0xfffffff0270c9628: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c962c: add x10, x10, #0x258
+ 0xfffffff0270c9f98: add x10, x10, #0x47e
  0xfffffff0270c9640: bl 0xfffffff0270f7774
- 0xfffffff0270c9644: mov w8, #0x147f
+ 0xfffffff0270c9fb0: mov w8, #0x1492
  0xfffffff0270c9650: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c9654: add x10, x10, #0x258
+ 0xfffffff0270c9fc0: add x10, x10, #0x47e
  0xfffffff0270c9668: bl 0xfffffff0270f7774
- 0xfffffff0270c966c: mov w8, #0x1482
+ 0xfffffff0270c9fd8: mov w8, #0x1495
  0xfffffff0270c9678: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c967c: add x10, x10, #0x258
+ 0xfffffff0270c9fe8: add x10, x10, #0x47e
  0xfffffff0270c9790: add x10, x10, #0xd4
- 0xfffffff0270c9794: mov w11, #0x147c
+ 0xfffffff0270ca100: mov w11, #0x148f
  0xfffffff0270c97e0: add x8, x8, #0x2af
- 0xfffffff0270c97e4: mov w11, #0x1832
+ 0xfffffff0270ca150: mov w11, #0x1845
```
##### `0xfffffff0270e9bf8` → `0xfffffff0270e9fa4` (121 → 122 instrs — refs: '!sptm_add_overflow(count, offset, &total_count)', '!sptm_add_overflow(page, count, &total_count)', '!sptm_add_overflow(bitmap->last_page, 1, &total_count)')
```diff
  0xfffffff0270e9d38: add x1, x1, #0x404
- 0xfffffff0270e9d3c: mov w0, #0x39e
+ 0xfffffff0270ea0e8: mov w0, #0x3be
  0xfffffff0270e9d48: add x1, x1, #0x434
- 0xfffffff0270e9d4c: mov w0, #0x3a9
+ 0xfffffff0270ea0f8: mov w0, #0x3c9
  0xfffffff0270e9d58: add x1, x1, #0x462
- 0xfffffff0270e9d5c: mov w0, #0x3aa
+ 0xfffffff0270ea108: mov w0, #0x3ca
  0xfffffff0270e9d68: add x1, x1, #0x37f
- 0xfffffff0270e9d6c: mov w0, #0x3cb
+ 0xfffffff0270ea118: mov w0, #0x3eb
  0xfffffff0270e9d78: add x1, x1, #0x3d0
- 0xfffffff0270e9d7c: mov w0, #0x394
+ 0xfffffff0270ea128: mov w0, #0x3b4
  0xfffffff0270e9d88: add x1, x1, #0x354
- 0xfffffff0270e9d8c: mov w0, #0x3c2
+ 0xfffffff0270ea138: mov w0, #0x3e2
+ 0xfffffff0270ea13c: bl 0xfffffff0270e9a30
  0xfffffff0270e9d94: adrp x0, 0xfffffff027016000
- 0xfffffff0270e9d98: add x0, x0, #0x7ed
+ 0xfffffff0270ea148: add x0, x0, #0xa67
  0xfffffff0270e9da4: bl 0xfffffff0270ea63c
- 0xfffffff0270e9da8: mov w0, #0x3d5
+ 0xfffffff0270ea158: mov w0, #0x3f5
```
##### `0xfffffff0270c8834` → `0xfffffff0270c91a0` (97 → 97 instrs — refs: 't8110dart_set_ps_wr_dis', '/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5', '%s: dart %s:%s:%d: Failed to set WR_DIS bit')
```diff
  0xfffffff0270c88cc: cbnz w8, 0xfffffff0270c88fc
- 0xfffffff0270c88d0: mov w8, #0x1456
+ 0xfffffff0270c923c: mov w8, #0x1469
  0xfffffff0270c88dc: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c88e0: add x10, x10, #0x258
+ 0xfffffff0270c924c: add x10, x10, #0x47e
  0xfffffff0270c890c: add x11, x8, #0xe6
- 0xfffffff0270c8910: mov w8, #0x1442
+ 0xfffffff0270c927c: mov w8, #0x1455
  0xfffffff0270c891c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c8920: add x10, x10, #0x258
+ 0xfffffff0270c928c: add x10, x10, #0x47e
  0xfffffff0270c8938: bl 0xfffffff0270f7774
- 0xfffffff0270c893c: mov w8, #0x1443
+ 0xfffffff0270c92a8: mov w8, #0x1456
  0xfffffff0270c8948: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c894c: add x10, x10, #0x258
+ 0xfffffff0270c92b8: add x10, x10, #0x47e
  0xfffffff0270c898c: bl 0xfffffff0270f7774
- 0xfffffff0270c8990: mov w8, #0x1458
+ 0xfffffff0270c92fc: mov w8, #0x146b
  0xfffffff0270c899c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c89a0: add x10, x10, #0x258
+ 0xfffffff0270c930c: add x10, x10, #0x47e
```
##### `0xfffffff0270ab840` → `0xfffffff0270ab840` (165 → 165 instrs — refs: 'uat_instance->mode', 'info_type', 'uat_validation.c')
```diff
  0xfffffff0270ab8ac: ldr x8, [x8, #0x1e8]
- 0xfffffff0270ab8b0: ldrb w0, [x8, #0x1a1]
+ 0xfffffff0270ab8b0: ldrb w0, [x8, #0x1b1]
  0xfffffff0270ab8c0: ldr x8, [x8, #0x1e8]
- 0xfffffff0270ab8c4: ldr x0, [x8, #0x108]
+ 0xfffffff0270ab8c4: ldr x0, [x8, #0x118]
  0xfffffff0270ab96c: add x8, x8, #0xc99
- 0xfffffff0270ab970: mov w9, #0xeeb
+ 0xfffffff0270ab970: mov w9, #0xff3
  0xfffffff0270ab9b8: ldr x8, [x8, #0x1e8]
- 0xfffffff0270ab9bc: ldr x0, [x8, #0x1a8]
+ 0xfffffff0270ab9bc: ldr x0, [x8, #0x1b8]
  0xfffffff0270ab9cc: ldr x8, [x8, #0x1e8]
- 0xfffffff0270ab9d0: ldr x0, [x8, #0x1b0]
+ 0xfffffff0270ab9d0: ldr x0, [x8, #0x1c0]
  0xfffffff0270ab9e0: ldr x8, [x8, #0x1e8]
- 0xfffffff0270ab9e4: ldr x0, [x8, #0x1c0]
+ 0xfffffff0270ab9e4: ldr x0, [x8, #0x1d0]
  0xfffffff0270aba7c: add x8, x8, #0xc99
- 0xfffffff0270aba80: mov w9, #0xef2
+ 0xfffffff0270aba80: mov w9, #0xffa
```
##### `0xfffffff0270adae0` → `0xfffffff0270adfd0` (598 → 598 instrs — refs: '*ptep', 'ptep', 'cur_vaddr')
```diff
  0xfffffff0270adbd8: ldr x9, [x9, #0x1e8]
- 0xfffffff0270adbdc: ldr x9, [x9, #0x1b8]
+ 0xfffffff0270ae0cc: ldr x9, [x9, #0x1c8]
  0xfffffff0270aded0: ldr x8, [x8, #0x1e8]
- 0xfffffff0270aded4: ldrb w8, [x8, #0x1a1]
+ 0xfffffff0270ae3c4: ldrb w8, [x8, #0x1b1]
  0xfffffff0270adf40: ldr x9, [x9, #0x1e8]
- 0xfffffff0270adf44: ldr x9, [x9, #0x1b8]
+ 0xfffffff0270ae434: ldr x9, [x9, #0x1c8]
  0xfffffff0270ae078: add x8, x8, #0x54b
- 0xfffffff0270ae07c: mov w9, #0x95e
+ 0xfffffff0270ae56c: mov w9, #0xa66
  0xfffffff0270ae100: add x11, x11, #0x54b
- 0xfffffff0270ae104: mov w12, #0x96a
+ 0xfffffff0270ae5f4: mov w12, #0xa72
  0xfffffff0270ae280: add x8, x8, #0x54b
- 0xfffffff0270ae284: mov w9, #0x917
+ 0xfffffff0270ae774: mov w9, #0xa1f
  0xfffffff0270ae2e0: add x9, x9, #0x54b
- 0xfffffff0270ae2e4: mov w10, #0x91e
+ 0xfffffff0270ae7d4: mov w10, #0xa26
```
##### `0xfffffff0270ea240` → `0xfffffff0270ea5f0` (92 → 92 instrs — refs: '(hib_ctx->page_list != NULL) && (hib_ctx->next_free_page != ', '/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5', 'Invalid bitmap page attempted to be allocated')
```diff
  0xfffffff0270ea338: add x1, x1, #0x62d
- 0xfffffff0270ea33c: mov w0, #0x4bb
+ 0xfffffff0270ea6ec: mov w0, #0x4db
  0xfffffff0270ea350: adrp x0, 0xfffffff027016000
- 0xfffffff0270ea354: add x0, x0, #0x7ed
+ 0xfffffff0270ea704: add x0, x0, #0xa67
  0xfffffff0270ea35c: add x2, x2, #0x66c
- 0xfffffff0270ea360: mov w1, #0x4c1
+ 0xfffffff0270ea710: mov w1, #0x4e1
  0xfffffff0270ea374: add x1, x1, #0x30
- 0xfffffff0270ea378: mov w0, #0x1ce
+ 0xfffffff0270ea728: mov w0, #0x1ee
  0xfffffff0270ea384: add x1, x1, #0x52a
- 0xfffffff0270ea388: mov w0, #0x164
+ 0xfffffff0270ea738: mov w0, #0x184
  0xfffffff0270ea394: add x1, x1, #0x4c
- 0xfffffff0270ea398: mov w0, #0x1cf
+ 0xfffffff0270ea748: mov w0, #0x1ef
  0xfffffff0270ea3a4: add x1, x1, #0x68
- 0xfffffff0270ea3a8: mov w0, #0x1d0
+ 0xfffffff0270ea758: mov w0, #0x1f0
```
##### `0xfffffff0270cba18` → `0xfffffff0270cc2e0` (572 → 572 instrs — refs: 'target_level', 'level', 'ttes[level]->raw')
```diff
  0xfffffff0270cbf84: add x10, x10, #0x30c
- 0xfffffff0270cbf88: mov w11, #0xea1
+ 0xfffffff0270cc850: mov w11, #0xeab
  0xfffffff0270cc00c: add x8, x8, #0x318
- 0xfffffff0270cc010: mov w9, #0xe76
+ 0xfffffff0270cc8d8: mov w9, #0xe80
  0xfffffff0270cc0d4: add x8, x8, #0x320
- 0xfffffff0270cc0d8: mov w9, #0xe7e
+ 0xfffffff0270cc9a0: mov w9, #0xe88
  0xfffffff0270cc1b4: add x11, x11, #0x318
- 0xfffffff0270cc1b8: mov w12, #0xec0
+ 0xfffffff0270cca80: mov w12, #0xeca
  0xfffffff0270cc278: add x8, x8, #0x707
- 0xfffffff0270cc27c: mov w9, #0x1b0f
+ 0xfffffff0270ccb44: mov w9, #0x1b22
  0xfffffff0270cc2e4: add x8, x8, #0x124
- 0xfffffff0270cc2e8: mov w9, #0xe82
+ 0xfffffff0270ccbb0: mov w9, #0xe8c
```
##### `0xfffffff0270db3c4` → `0xfffffff0270dbcbc` (3481 → 3481 instrs — refs: '/', '/defaults', 'pmap-io-ranges')
```diff
  0xfffffff0270dcd68: adrp x0, 0xfffffff027007000
- 0xfffffff0270dcd6c: add x0, x0, #0x9c0
+ 0xfffffff0270dd664: add x0, x0, #0xbe6
  0xfffffff0270dd218: adrp x0, 0xfffffff027007000
- 0xfffffff0270dd21c: add x0, x0, #0x9c0
+ 0xfffffff0270ddb14: add x0, x0, #0xbe6
  0xfffffff0270de980: adrp x0, 0xfffffff027007000
- 0xfffffff0270de984: add x0, x0, #0x9c0
+ 0xfffffff0270df27c: add x0, x0, #0xbe6
  0xfffffff0270de99c: adrp x0, 0xfffffff027007000
- 0xfffffff0270de9a0: add x0, x0, #0x9c0
+ 0xfffffff0270df298: add x0, x0, #0xbe6
  0xfffffff0270de9b8: adrp x0, 0xfffffff027007000
- 0xfffffff0270de9bc: add x0, x0, #0x9c0
+ 0xfffffff0270df2b4: add x0, x0, #0xbe6
  0xfffffff0270dea0c: adrp x0, 0xfffffff027007000
- 0xfffffff0270dea10: add x0, x0, #0x9c0
+ 0xfffffff0270df308: add x0, x0, #0xbe6
```
##### `0xfffffff0270ad2bc` → `0xfffffff0270ad608` (202 → 202 instrs — refs: 'paddr', 'sptm_internal.h', 'enforce_paddr_managed')
```diff
  0xfffffff0270ad304: tbnz w8, #0x0, 0xfffffff0270ad324
- 0xfffffff0270ad308: mov x8, #0x2
+ 0xfffffff0270ad654: mov x8, #0x3
  0xfffffff0270ad310: ldr x9, [x23, #0x1e8]
- 0xfffffff0270ad314: ldr x9, [x9, #0x138]
+ 0xfffffff0270ad660: ldr x9, [x9, #0x148]
  0xfffffff0270ad358: ldr x8, [x23, #0x1e8]
- 0xfffffff0270ad35c: ldr x8, [x8, #0x1b0]
+ 0xfffffff0270ad6a8: ldr x8, [x8, #0x1c0]
  0xfffffff0270ad5b0: adrp x8, 0xfffffff027005000
- 0xfffffff0270ad5b4: add x8, x8, #0x6db
- 0xfffffff0270ad5b8: mov w9, #0xaf7
+ 0xfffffff0270ad900: add x8, x8, #0x713
+ 0xfffffff0270ad904: mov w9, #0xbff
```
##### `0xfffffff0270cc308` → `0xfffffff0270ccbd0` (265 → 265 instrs — refs: 't8110dart_verify_sid_config', '%s: dart %p (%s:%u): DART instance %u: SID_CONFIG[%u] 0x%08x', 't8110dart_write_dart_reg')
```diff
  0xfffffff0270cc5c8: add x11, x8, #0x40e
- 0xfffffff0270cc5cc: mov w8, #0xbfa
+ 0xfffffff0270cce94: mov w8, #0xc04
  0xfffffff0270cc5d8: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cc5dc: add x10, x10, #0x258
+ 0xfffffff0270ccea4: add x10, x10, #0x47e
  0xfffffff0270cc604: add x9, x9, #0x707
- 0xfffffff0270cc608: mov w10, #0x1b03
+ 0xfffffff0270cced0: mov w10, #0x1b16
  0xfffffff0270cc6b8: add x8, x8, #0x2af
- 0xfffffff0270cc6bc: mov w11, #0xc04
+ 0xfffffff0270ccf84: mov w11, #0xc0e
  0xfffffff0270cc6f4: add x8, x8, #0x40e
- 0xfffffff0270cc6f8: mov w9, #0xc2b
+ 0xfffffff0270ccfc0: mov w9, #0xc35
```
##### `0xfffffff0270ec8fc` → `0xfffffff0270ed38c` (86 → 86 instrs — refs: 'cur_page_pos <= max_page_size', '*next_page_ptr != NULL', '(serialize != NULL) && (buffer != NULL)')
```diff
  0xfffffff0270eca08: add x1, x1, #0xd5c
- 0xfffffff0270eca0c: mov w0, #0x91c
+ 0xfffffff0270ed49c: mov w0, #0x923
  0xfffffff0270eca18: add x1, x1, #0xd7a
- 0xfffffff0270eca1c: mov w0, #0x92a
+ 0xfffffff0270ed4ac: mov w0, #0x931
  0xfffffff0270eca28: add x1, x1, #0xcec
- 0xfffffff0270eca2c: mov w0, #0x903
+ 0xfffffff0270ed4bc: mov w0, #0x90a
  0xfffffff0270eca38: add x1, x1, #0xd14
- 0xfffffff0270eca3c: mov w0, #0x904
+ 0xfffffff0270ed4cc: mov w0, #0x90b
  0xfffffff0270eca48: add x1, x1, #0xd1e
- 0xfffffff0270eca4c: mov w0, #0x90b
+ 0xfffffff0270ed4dc: mov w0, #0x912
```
##### `0xfffffff0270ab360` → `0xfffffff0270ab360` (312 → 312 instrs — refs: 'sptm_last_phys', 'sptm_first_phys', 'paddr')
```diff
  0xfffffff0270ab5ec: stp x14, x9, [sp, #0x20]
- 0xfffffff0270ab5f0: mov w9, #0xea3
+ 0xfffffff0270ab5f0: mov w9, #0xfab
  0xfffffff0270ab630: stp x8, x9, [sp, #0x18]
- 0xfffffff0270ab634: mov w9, #0xea8
+ 0xfffffff0270ab634: mov w9, #0xfb0
  0xfffffff0270ab6c4: add x8, x8, #0x308
- 0xfffffff0270ab6c8: mov w9, #0xeb0
+ 0xfffffff0270ab6c8: mov w9, #0xfb8
  0xfffffff0270ab744: add x8, x8, #0x308
- 0xfffffff0270ab748: mov w10, #0xed1
+ 0xfffffff0270ab748: mov w10, #0xfd9
```
##### `0xfffffff0270ad930` → `0xfffffff0270ade20` (108 → 108 instrs — refs: 'maximum', 'size', 'sptm_validation.h')
```diff
  0xfffffff0270ad964: mov x22, x1
- 0xfffffff0270ad968: mov x23, #0x2
+ 0xfffffff0270ade58: mov x23, #0x3
  0xfffffff0270ad984: ldr x8, [x8, #0x1e8]
- 0xfffffff0270ad988: ldr x8, [x8, #0x138]
+ 0xfffffff0270ade78: ldr x8, [x8, #0x148]
  0xfffffff0270adaa4: adrp x8, 0xfffffff027005000
- 0xfffffff0270adaa8: add x8, x8, #0x6db
- 0xfffffff0270adaac: mov w9, #0xa16
+ 0xfffffff0270adf98: add x8, x8, #0x713
+ 0xfffffff0270adf9c: mov w9, #0xb1e
```
##### `0xfffffff0270aebd4` → `0xfffffff0270af268` (183 → 183 instrs — refs: 'uat_state_get_root_table_paddr', '%s: %d is not a valid UAT state object type when getting TTB', '*ttep')
```diff
  0xfffffff0270aec58: ldr x8, [x24, #0x1e8]
- 0xfffffff0270aec5c: ldrb w8, [x8, #0x1a1]
+ 0xfffffff0270af2f0: ldrb w8, [x8, #0x1b1]
  0xfffffff0270aecb8: ldr x8, [x24, #0x1e8]
- 0xfffffff0270aecbc: ldr x8, [x8, #0x108]
+ 0xfffffff0270af350: ldr x8, [x8, #0x118]
  0xfffffff0270aedb8: add x11, x11, #0x54b
- 0xfffffff0270aedbc: mov w12, #0x82a
+ 0xfffffff0270af450: mov w12, #0x932
  0xfffffff0270aee18: add x11, x11, #0x54b
- 0xfffffff0270aee1c: mov w12, #0x841
+ 0xfffffff0270af4b0: mov w12, #0x949
```
##### `0xfffffff0270c4d18` → `0xfffffff0270c5684` (305 → 305 instrs — refs: 'state', 't8110dart.c', 't8110dart_enable_translation')
```diff
  0xfffffff0270c4f1c: add x8, x8, #0x40e
- 0xfffffff0270c4f20: mov w9, #0x1749
+ 0xfffffff0270c588c: mov w9, #0x175c
  0xfffffff0270c5038: add x8, x8, #0x318
- 0xfffffff0270c503c: mov w9, #0x1a23
+ 0xfffffff0270c59a8: mov w9, #0x1a36
  0xfffffff0270c5158: add x8, x8, #0x320
- 0xfffffff0270c515c: mov w11, #0x1a2b
+ 0xfffffff0270c5ac8: mov w11, #0x1a3e
  0xfffffff0270c51a4: add x8, x8, #0x2af
- 0xfffffff0270c51a8: mov w11, #0x1a1e
+ 0xfffffff0270c5b14: mov w11, #0x1a31
```
##### `0xfffffff0270ca4f8` → `0xfffffff0270cadc0` (249 → 249 instrs — refs: 't8110dart_invalidate_tlb_by_dva', 'state', 't8110dart_invalidate_tlb')
```diff
  0xfffffff0270ca724: add x11, x8, #0x40e
- 0xfffffff0270ca728: mov w8, #0xd47
+ 0xfffffff0270caff0: mov w8, #0xd51
  0xfffffff0270ca734: adrp x10, 0xfffffff02700b000
- 0xfffffff0270ca738: add x10, x10, #0x258
+ 0xfffffff0270cb000: add x10, x10, #0x47e
  0xfffffff0270ca868: add x8, x8, #0x2af
- 0xfffffff0270ca86c: mov w11, #0xce9
+ 0xfffffff0270cb134: mov w11, #0xcf3
  0xfffffff0270ca8a4: add x8, x8, #0x2af
- 0xfffffff0270ca8a8: mov w11, #0xd15
+ 0xfffffff0270cb170: mov w11, #0xd1f
```
##### `0xfffffff0270ac11c` → `0xfffffff0270ac2c0` (227 → 227 instrs — refs: 'context_id', 'uat_validation.c', 'validate_uat_context_id')
```diff
  0xfffffff0270ac31c: add x10, x10, #0x4bf
- 0xfffffff0270ac320: mov w11, #0xdba
+ 0xfffffff0270ac4c4: mov w11, #0xec2
  0xfffffff0270ac378: add x8, x8, #0x54b
- 0xfffffff0270ac37c: mov w9, #0xdd0
+ 0xfffffff0270ac520: mov w9, #0xed8
  0xfffffff0270ac478: add x8, x8, #0x896
- 0xfffffff0270ac47c: mov w9, #0xdbe
+ 0xfffffff0270ac620: mov w9, #0xec6
```
##### `0xfffffff0270ac7f4` → `0xfffffff0270acb40` (127 → 127 instrs — refs: 'uuc_segment_walker', '%s: Invalid cur_seg_offset %zu %zu', 'seg_size')
```diff
  0xfffffff0270ac89c: ldr x9, [x28, #0x1e8]
- 0xfffffff0270ac8a0: ldr x9, [x9, #0x1b8]
+ 0xfffffff0270acbec: ldr x9, [x9, #0x1c8]
  0xfffffff0270ac8f8: ldr x10, [x28, #0x1e8]
- 0xfffffff0270ac8fc: ldr x10, [x10, #0x1b8]
+ 0xfffffff0270acc48: ldr x10, [x10, #0x1c8]
  0xfffffff0270ac9a0: add x8, x8, #0x54b
- 0xfffffff0270ac9a4: mov w9, #0xb33
+ 0xfffffff0270accf0: mov w9, #0xc3b
```
##### `0xfffffff0270ac9f0` → `0xfffffff0270acd3c` (203 → 203 instrs — refs: 'cpu_page_tsd', '%s: Type (%s) class of FTE (%p) does not match the type clas', 'tlbi_info_for_tlbi_asid')
```diff
  0xfffffff0270acb10: ldr x15, [x25, #0x1e8]
- 0xfffffff0270acb14: ldrh w15, [x15, #0x102]
+ 0xfffffff0270ace60: ldrh w15, [x15, #0x112]
  0xfffffff0270acb60: ldr x15, [x25, #0x1e8]
- 0xfffffff0270acb64: add x15, x15, #0x82
+ 0xfffffff0270aceb0: add x15, x15, #0x92
  0xfffffff0270acc54: ldr x8, [x25, #0x1e8]
- 0xfffffff0270acc58: ldrb w8, [x8, #0x1a1]
+ 0xfffffff0270acfa4: ldrb w8, [x8, #0x1b1]
```
##### `0xfffffff0270acfe8` → `0xfffffff0270ad334` (181 → 181 instrs — refs: 'prev_pte', 'ptep', 'cur_vaddr')
```diff
  0xfffffff0270ad160: ldr x8, [x8, #0x1e8]
- 0xfffffff0270ad164: ldrb w8, [x8, #0x1a1]
+ 0xfffffff0270ad4b0: ldrb w8, [x8, #0x1b1]
  0xfffffff0270ad1d8: add x8, x8, #0x54b
- 0xfffffff0270ad1dc: mov w9, #0xc51
+ 0xfffffff0270ad528: mov w9, #0xd59
  0xfffffff0270ad288: add x9, x9, #0x54b
- 0xfffffff0270ad28c: mov w10, #0xc6a
+ 0xfffffff0270ad5d8: mov w10, #0xd72
```
##### `0xfffffff0270aeeb0` → `0xfffffff0270af544` (242 → 242 instrs — refs: 'uat_state_get_root_table_paddr', 'ttbr0_refcnt', 'ttbr0_root_table_paddr')
```diff
  0xfffffff0270af118: add x10, x10, #0x4bf
- 0xfffffff0270af11c: mov w11, #0x7cd
+ 0xfffffff0270af7b0: mov w11, #0x8d5
  0xfffffff0270af15c: add x8, x8, #0x54b
- 0xfffffff0270af160: mov w9, #0x7f1
+ 0xfffffff0270af7f4: mov w9, #0x8f9
  0xfffffff0270af1d4: add x10, x10, #0x4bf
- 0xfffffff0270af1d8: mov w11, #0x7d3
+ 0xfffffff0270af86c: mov w11, #0x8db
```
</details>

#### Added Functions (2)

| New VA | Instrs | Referenced Strings |
| :--- | ---: | :--- |
| `0xfffffff0270b152c` | `38` | `uat_dekker_gate_lock`, `%s: UAT Dekker gate acquisition timed out after %llu ns (spun fo…` |
| `0xfffffff0270ea9a8` | `21` | — |
