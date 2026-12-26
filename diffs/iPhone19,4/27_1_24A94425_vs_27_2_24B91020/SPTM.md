# SPTM High-Level Diff: 27.1 (24A94425) → 27.2 (24B91020)

| Property | Old | New |
| :--- | :--- | :--- |
| **Binary Name** | `sptm.t8160.release` | `sptm.t8160.release` |
| **UUID** | `3222348D-843E-326B-AC30-061B777F0C90` | `FE5EB997-1E8E-33AC-A83B-C990A7AB7072` |
| **File Size** | `1,261,600` B | `1,327,136` B |
| **Semantic Strings** | `2578` | `2604` (+30 / -4) |

## Segment & Section Deltas

| Section | Old Size | New Size | Delta |
| :--- | ---: | ---: | ---: |
| `__TEXT.__cstring` | `0x15f10` (89872) | `0x163e4` (91108) | `+1236` |
| `__TEXT.__const` | `0xaa4` (2724) | `0xaa4` (2724) | `0` |
| `__TEXT.__binname` | `0x40` (64) | `0x40` (64) | `0` |
| `__TEXT.__chain_starts` | `0x14` (20) | `0x14` (20) | `0` |
| `__DATA_CONST.__const` | `0x7bf0` (31728) | `0x7c00` (31744) | `+16` |
| `__LATE_CONST.__late_const` | `0x7c880` (510080) | `0x8c890` (575632) | `+65552` |
| `__TEXT_EXEC.__text` | `0x603e0` (394208) | `0x616d4` (399060) | `+4852` |
| `__TEXT_EXEC.__exc` | `0x2000` (8192) | `0x2000` (8192) | `0` |
| `__LAST.__pinst` | `0xc` (12) | `0xc` (12) | `0` |
| `__DATA.__data` | `0xf` (15) | `0xf` (15) | `0` |
| `__DATA.__auth_ptr` | `0x18` (24) | `0x18` (24) | `0` |
| `__DATA.__bss` | `0x60a8` (24744) | `0x60a8` (24744) | `0` |
| `__DATA.__common` | `0x9208` (37384) | `0x9208` (37384) | `0` |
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
+ SPTM-820.40.24|2026-10-03:15:39:53.723193|
+ enforce_no_hib_latch
+ hib_header_copy->handoffPageCount < HIB_HANDOFF_PAGECOUNT_LIMIT
+ internal-use-only-unit
+ iuos
- 0x4B1D000000000002ULL
- SPTM-820.0.22|2026-09-10:21:33:08.023044|
- wrprot
```

### __TEXT_EXEC.__text Function Diff

- **Functions**: `595` → `598` (`identical=395`, `changed=200`, `added=3`, `removed=0`)

#### Changed Functions

| Old VA | New VA | Instrs (Old → New) | Changed Ops | Referenced Strings |
| :--- | :--- | :---: | ---: | :--- |
| `0xfffffff0270bb768` | `0xfffffff0270cbe18` | `1172 → 1316` | `120` | `UAT Global`, `/arm-io/sgx`, `agx-address-space-mgmt-mode`, `issue-gmmu-tlbis-at-retype`, +61 more |
| `0xfffffff0270b7a90` | `0xfffffff0270c7aac` | `264 → 369` | `101` | `uat_dekkerlock_lock`, `%s: UAT Dekker lock acquisition timed out after %llu ns (spun fo…`, `uat_dekker_gate_lock`, `%s: UAT Dekker gate acquisition timed out after %llu ns (spun fo…`, +19 more |
| `0xfffffff0270b8438` | `0xfffffff0270c85f8` | `203 → 309` | `93` | `uat_dekkerlock_lock`, `%s: UAT Dekker lock acquisition timed out after %llu ns (spun fo…`, `uat_dekker_gate_lock`, `%s: UAT Dekker gate acquisition timed out after %llu ns (spun fo…`, +16 more |
| `0xfffffff0270ba7e8` | `0xfffffff0270cacf4` | `191 → 296` | `91` | `uat_dekkerlock_lock`, `%s: UAT Dekker lock acquisition timed out after %llu ns (spun fo…`, `uat_dekker_gate_lock`, `%s: UAT Dekker gate acquisition timed out after %llu ns (spun fo…`, +22 more |
| `0xfffffff0270b7360` | `0xfffffff0270c7360` | `299 → 306` | `60` | `sptm_last_phys`, `sptm_first_phys`, `paddr`, `sptm_validation.h`, +22 more |
| `0xfffffff0270eab78` | `0xfffffff0270fb9d8` | `172 → 176` | `37` | `cpu_page_tsd`, `%s: Type (%s) class of FTE (%p) does not match the type class of…`, `sptm_types.c`, `sk_types_retype_out`, +8 more |
| `0xfffffff0270c87d0` | `0xfffffff0270d94fc` | `203 → 135` | `33` | `nvme_instance->allowed_functions`, `call`, `nvme.c`, `validate_nvme_call_allowed`, +18 more |
| `0xfffffff0270fc6e4` | `0xfffffff02710d9ec` | `320 → 315` | `33` | `surt_index`, `sptm_validation.h`, `validate_surt_index`, `%s(%s:%d) - %s(%#llx)\n`, +23 more |
| `0xfffffff0270c9040` | `0xfffffff0270d9b40` | `330 → 140` | `32` | `nvme_instance->allowed_functions`, `call`, `nvme.c`, `validate_nvme_call_allowed`, +24 more |
| `0xfffffff0270c8e14` | `0xfffffff0270d9938` | `139 → 130` | `29` | `nvme_instance->allowed_functions`, `call`, `nvme.c`, `validate_nvme_call_allowed`, +16 more |
| `0xfffffff0270ebac4` | `0xfffffff0270fc934` | `150 → 165` | `29` | `cpu_page_tsd`, `%s: Type (%s) class of FTE (%p) does not match the type class of…`, `xnu_generic_retype_out`, `%s: %s: iommu_read_refcnt (0x%hhx) > read_refcnt(0x%x) for FTE %…`, +5 more |
| `0xfffffff0270c8380` | `0xfffffff0270d9088` | `276 → 285` | `28` | `addr`, `nvme_validation.h`, `validate_nvme_page`, `%s(%s:%d) - %s(%#llx)\n`, +25 more |
| `0xfffffff0270d2ecc` | `0xfffffff0270e3a70` | `1669 → 1766` | `28` | `state->power_state`, `dart_id`, `t8110dart.c`, `sptm_t8110dart_powerup`, +62 more |
| `0xfffffff0270f5264` | `0xfffffff027105ba8` | `306 → 325` | `27` | ` Hibernation Exit Panic: ` |
| `0xfffffff0270f5a54` | `0xfffffff0271063e8` | `187 → 187` | `26` | `/defaults`, `pmap-io-ranges`, `(addr & SPTM_PAGE_MASK) == 0`, `(len >> SPTM_PAGE_SHIFT) <= UINT32_MAX`, +3 more |
| `0xfffffff0270c8afc` | `0xfffffff0270d9718` | `198 → 136` | `25` | `paddr`, `sptm_internal.h`, `enforce_paddr_managed`, `%s(%s:%d) - %s(%#llx)\n`, +19 more |
| `0xfffffff0270d5948` | `0xfffffff0270e6810` | `571 → 530` | `19` | `pte->raw`, `cur_dva`, `sid`, `dart_id`, +27 more |
| `0xfffffff0270f3150` | `0xfffffff027103ffc` | `2094 → 1747` | `19` | `/Library/Caches/com.apple.xbs/E6EECBFA-A35F-4C31-99B3-BA4E76C73F…`, `Could not find device tree in handoff region`, `!(io_range->flags & HIB_PHYS_RANGE_FLAG_PROHIBITED)`, `chosen/memory-map`, +54 more |
| `0xfffffff0270be460` | `0xfffffff0270cede8` | `1685 → 1762` | `18` | `random-seed`, `cl4-entropy`, `/chosen`, `kernel-ctrr-to-be-enabled`, +93 more |
| `0xfffffff0270b0584` | `0xfffffff0270c0584` | `422 → 423` | `17` | `(null)` |
| `0xfffffff0270ec354` | `0xfffffff0270fd200` | `261 → 255` | `17` | `sptm_types.c`, `shared_region_alloc`, `%s(%s:%d)`, `supported_geometries[stage]`, +19 more |
| `0xfffffff0270c5054` | `0xfffffff0270d5b10` | `221 → 368` | `16` | `cpu_page_tsd`, `%s: Type (%s) class of FTE (%p) does not match the type class of…`, `rc32_dec`, `%s: refcnt underflow: rc %p old_value %lld value %lld`, +6 more |
| `0xfffffff0270ca620` | `0xfffffff0270db1b8` | `154 → 156` | `16` | `nvme_instance->allowed_functions`, `call`, `nvme.c`, `validate_nvme_call_allowed`, +3 more |
| `0xfffffff0270f88c8` | `0xfffffff027109940` | `784 → 948` | `16` | `sptm_last_phys`, `sptm_first_phys`, `paddr`, `sptm_validation.h`, +35 more |
| `0xfffffff0270b9514` | `0xfffffff0270c987c` | `218 → 323` | `15` | `uat_dekkerlock_lock`, `%s: UAT Dekker lock acquisition timed out after %llu ns (spun fo…`, `uat_dekker_gate_lock`, `%s: UAT Dekker gate acquisition timed out after %llu ns (spun fo…`, +16 more |
| `0xfffffff0270c9688` | `0xfffffff0270da220` | `526 → 526` | `15` | `nvme_instance->allowed_functions`, `call`, `nvme.c`, `validate_nvme_call_allowed`, +19 more |
| `0xfffffff0270d4e84` | `0xfffffff0270e5bac` | `689 → 793` | `15` | `t8110dart_read_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `down`, `sptm_t8110dart_disable_clock_protection`, +35 more |
| `0xfffffff0270c7fcc` | `0xfffffff0270d8cd4` | `237 → 237` | `14` | `nvme_instance->allowed_functions`, `call`, `nvme.c`, `validate_nvme_call_allowed`, +20 more |
| `0xfffffff0270c9ec0` | `0xfffffff0270daa58` | `472 → 472` | `14` | `addr`, `nvme_validation.h`, `validate_nvme_page`, `%s(%s:%d) - %s(%#llx)\n`, +29 more |
| `0xfffffff0270ca888` | `0xfffffff0270db428` | `626 → 627` | `14` | `NVMe`, `/defaults`, `nvme-iboot-sptm-security`, `/arm-io`, +29 more |
| `0xfffffff0270d6904` | `0xfffffff0270e7728` | `1059 → 1059` | `14` | `addr`, `t8110dart.c`, `t8110dart_addr_to_te_phy`, `%s(%s:%d) - %s(%#llx)\n`, +44 more |
| `0xfffffff0270d9924` | `0xfffffff0270ea748` | `1045 → 1047` | `14` | `/chosen`, `debug-enabled`, `dart-clock-protection`, `dart-ps-wr-dis-entries`, +31 more |
| `0xfffffff0270da978` | `0xfffffff0270eb7a4` | `3351 → 3364` | `14` | `dart-id`, `name`, `dart-sep`, `txm-secure-channel-base`, +169 more |
| `0xfffffff0270f01b4` | `0xfffffff027101048` | `213 → 219` | `14` | `sptm_iommus.c`, `iommu_update_page_refcount`, `%s(%s:%d) - fte(%p), fte->type(%s), current_iommu(%u)\n`, `current_iommu`, +6 more |
| `0xfffffff0270f5eb0` | `0xfffffff027106844` | `144 → 145` | `14` | `/Library/Caches/com.apple.xbs/E6EECBFA-A35F-4C31-99B3-BA4E76C73F…`, ` Assertion failed: `, `IS_PTE_INVALID(table_base[index + i])`, `level < LEAF_TABLE_LEVEL`, +7 more |
| `0xfffffff0270f62e4` | `0xfffffff027106cd0` | `1822 → 2240` | `14` | `key-sptm-ctrr`, `key-xnu-ctrr`, `key-exclave-original`, `key-exclave`, +37 more |
| `0xfffffff0270f7f5c` | `0xfffffff027108fd0` | `244 → 244` | `14` | `result.status == 0`, `(src != NULL) && (wkdm_scratch != NULL)`, `compressed_size > 0`, `!is_immutable(dst_paddr)`, +10 more |
| `0xfffffff0270d8654` | `0xfffffff0270e9478` | `700 → 700` | `11` | `target_level`, `level`, `tte->raw`, `t8110dart.c`, +28 more |
| `0xfffffff0270ee064` | `0xfffffff0270feef8` | `57 → 57` | `10` | — |
| `0xfffffff0270fa858` | `0xfffffff02710bb60` | `284 → 284` | `10` | `sptm_last_phys`, `sptm_first_phys`, `user_root_pt`, `sptm_validation.h`, +13 more |
| `0xfffffff0270f572c` | `0xfffffff0271060bc` | `117 → 118` | `9` | `!sptm_add_overflow(count, offset, &total_count)`, `!sptm_add_overflow(page, count, &total_count)`, `!sptm_add_overflow(bitmap->last_page, 1, &total_count)`, `!sptm_add_overflow(next_free_in_bank, bitmap_count, &total_count…`, +6 more |
| `0xfffffff0270b780c` | `0xfffffff0270c7828` | `161 → 161` | `8` | `uat_instance->mode`, `info_type`, `uat_validation.c`, `validate_uat_get_info_type`, +4 more |
| `0xfffffff0270d49e8` | `0xfffffff0270e5710` | `102 → 102` | `8` | `t8110dart_set_ps_wr_dis`, `/Library/Caches/com.apple.xbs/E6EECBFA-A35F-4C31-99B3-BA4E76C73F…`, `%s: dart %s:%s:%d: Failed to set WR_DIS bit`, `dart_ps_wr_dis_map`, +6 more |
| `0xfffffff0270b9a2c` | `0xfffffff0270c9f38` | `587 → 587` | `7` | `*ptep`, `ptep`, `cur_vaddr`, `state_object`, +44 more |
| `0xfffffff0270f5d40` | `0xfffffff0271066d4` | `92 → 92` | `7` | `(hib_ctx->page_list != NULL) && (hib_ctx->next_free_page != 0)`, `/Library/Caches/com.apple.xbs/E6EECBFA-A35F-4C31-99B3-BA4E76C73F…`, `Invalid bitmap page attempted to be allocated`, `hib_ctx->restore_slide != 0`, +4 more |
| `0xfffffff0270d7990` | `0xfffffff0270e87b4` | `560 → 560` | `6` | `target_level`, `level`, `ttes[level]->raw`, `t8110dart.c`, +23 more |
| `0xfffffff0270d9690` | `0xfffffff0270ea4b4` | `165 → 165` | `6` | `t8110dart.c`, `t8110dart_retype_in`, `%s(%s:%d) - new_type(%s)\n`, `dart_id`, +10 more |
| `0xfffffff0270e6d24` | `0xfffffff0270f7b84` | `3402 → 3402` | `6` | `/`, `/defaults`, `pmap-io-ranges`, `dynamic iboot`, +97 more |
| `0xfffffff0270ed470` | `0xfffffff0270fe304` | `333 → 333` | `6` | `sptm_types.c`, `refcounts_update_page_op`, `%s(%s:%d) - pt_fte(%p), fte(%p), fte->type(%s), old_wx_refcnt(%d…`, `%s(%s:%d) - pt_fte(%p), fte(%p), fte->type(%s), old_ro_refcnt(%d…`, +12 more |
| `0xfffffff0270fd7dc` | `0xfffffff02710ead0` | `178 → 178` | `6` | `SPTM_KERNEL_ROOT_TABLE`, `max_page_count`, `page_count`, `sptm_validation.h`, +12 more |
| `0xfffffff0270a7114` | `0xfffffff0270b7114` | `1262 → 1262` | `5` | `[SK HIB PANIC] SK panic during SPTM hibernation hook`, `[PANIC DURING BOOTSTRAP] `, `[SK BOOTSTRAP PANIC] `, `[SK] Unhandled synchronous exception taken from GL0`, +6 more |
| `0xfffffff0270b4d88` | `0xfffffff0270c4d88` | `67 → 67` | `5` | — |
| `0xfffffff0270b91fc` | `0xfffffff0270c9564` | `198 → 198` | `5` | `paddr`, `sptm_internal.h`, `enforce_paddr_managed`, `%s(%s:%d) - %s(%#llx)\n`, +15 more |
| `0xfffffff0270b987c` | `0xfffffff0270c9d88` | `108 → 108` | `5` | `maximum`, `size`, `sptm_validation.h`, `validate_size`, +8 more |
| `0xfffffff0270bde78` | `0xfffffff0270ce800` | `258 → 258` | `5` | `sptm_slide_region`, `%s: Number of supported PAPT ranges has been exhausted`, `bootstrap_stage_enforce_before`, `%s: Unexpected bootstrap stages reached. Expected: %p, Actual: %…`, +10 more |
| `0xfffffff0270d8250` | `0xfffffff0270e9074` | `257 → 257` | `5` | `t8110dart_verify_sid_config`, `%s: dart %p (%s:%u): DART instance %u: SID_CONFIG[%u] 0x%08x doe…`, `t8110dart_write_dart_reg`, `pio_write_synchronize_serror`, +19 more |
| `0xfffffff0270efdac` | `0xfffffff027100c40` | `258 → 258` | `5` | `current_iommu`, `%s: Unexpected Dispatch ID %llu`, `sptm_iommus.c`, `iommu_register_mapping`, +12 more |
| `0xfffffff0270f832c` | `0xfffffff0271093a0` | `81 → 81` | `5` | `cur_page_pos <= max_page_size`, `*next_page_ptr != NULL`, `(serialize != NULL) && (buffer != NULL)`, `size != 0`, +1 more |
| `0xfffffff0270fae6c` | `0xfffffff02710c174` | `734 → 734` | `5` | `crt_mapcnt_inc`, `release_shared_root_pt`, `release_root_pt`, `cpu_root_table_tsd`, +40 more |
| `0xfffffff0270b80c4` | `0xfffffff0270c8284` | `221 → 221` | `4` | `context_id`, `uat_validation.c`, `validate_uat_context_id`, `%s(%s:%d) - %s(%#llx)\n`, +17 more |
| … | … | … | … | _140 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 200)</i></summary>

##### `0xfffffff0270bb768` → `0xfffffff0270cbe18` (1172 → 1316 instrs — refs: 'UAT Global', '/arm-io/sgx', 'agx-address-space-mgmt-mode')
```diff
  0xfffffff0270bb7b0: str x0, [x8, #0x1f8]
- 0xfffffff0270bb7b4: cbz x0, 0xfffffff0270bc710
+ 0xfffffff0270cbe64: cbz x0, 0xfffffff0270ccfb4
  0xfffffff0270bb7bc: ldr x19, [x8, #0x658]
- 0xfffffff0270bb7c0: cbz x19, 0xfffffff0270bc728
+ 0xfffffff0270cbe70: cbz x19, 0xfffffff0270ccfcc
  0xfffffff0270bb7e0: cmp w0, #0x1
- 0xfffffff0270bb7e4: b.ne 0xfffffff0270bc740
+ 0xfffffff0270cbe94: b.ne 0xfffffff0270ccfe4
  0xfffffff0270bb820: cmp w8, #0x4
- 0xfffffff0270bb824: b.ne 0xfffffff0270bc708
+ 0xfffffff0270cbed4: b.ne 0xfffffff0270ccf98
  0xfffffff0270bb854: cmp w8, #0x4
- 0xfffffff0270bb858: b.ne 0xfffffff0270bc708
+ 0xfffffff0270cbf08: b.ne 0xfffffff0270ccf98
  0xfffffff0270bb8ac: cmp w8, #0x4
- 0xfffffff0270bb8b0: b.ne 0xfffffff0270bc708
+ 0xfffffff0270cbf60: b.ne 0xfffffff0270ccf98
  0xfffffff0270bb8e0: cmp w8, #0x4
- 0xfffffff0270bb8e4: b.ne 0xfffffff0270bc708
+ 0xfffffff0270cbf94: b.ne 0xfffffff0270ccf98
  0xfffffff0270bb900: adrp x9, 0xfffffff02709e000
+ 0xfffffff0270cbfb4: ldr x9, [x9, #0x208]
+ 0xfffffff0270cbfb8: strb w8, [x9, #0x80]
+ 0xfffffff0270cbfbc: str xzr, [sp, #0x80]
+ 0xfffffff0270cbfc0: str wzr, [sp, #0x60]
+ 0xfffffff0270cbfc4: ldp x4, x5, [x19]
+ 0xfffffff0270cbfc8: adrp x21, 0xfffffff027005000
+ 0xfffffff0270cbfcc: add x21, x21, #0xca8
+ 0xfffffff0270cbfd0: add x2, sp, #0x80
+ 0xfffffff0270cbfd4: add x3, sp, #0x60
+ 0xfffffff0270cbfd8: mov x0, x20
+ 0xfffffff0270cbfdc: mov x1, x21
+ 0xfffffff0270cbfe0: bl 0xfffffff0270cd94c
+ 0xfffffff0270cbfe4: cmp w0, #0x1
+ 0xfffffff0270cbfe8: b.ne 0xfffffff0270cc184
+ 0xfffffff0270cbfec: ldr w8, [sp, #0x60]
+ 0xfffffff0270cbff0: cmp w8, #0x4
+ 0xfffffff0270cbff4: b.ne 0xfffffff0270ccf98
+ 0xfffffff0270cbff8: ldr x8, [sp, #0x80]
+ 0xfffffff0270cbffc: cbz x8, 0xfffffff0270cc184
+ 0xfffffff0270cc000: str xzr, [sp, #0x80]
+ 0xfffffff0270cc004: str wzr, [sp, #0x60]
+ 0xfffffff0270cc008: ldp x4, x5, [x19]
+ 0xfffffff0270cc00c: add x2, sp, #0x80
+ 0xfffffff0270cc010: add x3, sp, #0x60
+ 0xfffffff0270cc014: mov x0, x20
+ 0xfffffff0270cc018: mov x1, x21
+ 0xfffffff0270cc01c: bl 0xfffffff0270cd94c
+ 0xfffffff0270cc020: ldr w8, [sp, #0x60]
+ 0xfffffff0270cc024: cmp w8, #0x4
+ 0xfffffff0270cc028: b.ne 0xfffffff0270ccf98
+ 0xfffffff0270cc02c: ldr x8, [sp, #0x80]
+ 0xfffffff0270cc030: ldr w8, [x8]
+ 0xfffffff0270cc034: cmp w8, #0x0
+ 0xfffffff0270cc038: cset w9, ne
+ 0xfffffff0270cc03c: adrp x10, 0xfffffff0270ae000
+ 0xfffffff0270cc040: ldr x22, [x10, #0x208]
+ 0xfffffff0270cc044: strb w9, [x22, #0x81]
+ 0xfffffff0270cc048: cbz w8, 0xfffffff0270cc190
+ 0xfffffff0270cc04c: str xzr, [sp, #0x80]
+ 0xfffffff0270cc050: str wzr, [sp, #0x60]
+ 0xfffffff0270cc054: ldp x4, x5, [x19]
+ 0xfffffff0270cc058: adrp x21, 0xfffffff027005000
+ 0xfffffff0270cc05c: add x21, x21, #0xcc2
+ 0xfffffff0270cc060: add x2, sp, #0x80
+ 0xfffffff0270cc064: add x3, sp, #0x60
+ 0xfffffff0270cc068: mov x0, x20
+ 0xfffffff0270cc06c: mov x1, x21
+ 0xfffffff0270cc070: bl 0xfffffff0270cd94c
+ 0xfffffff0270cc074: cmp w0, #0x1
+ 0xfffffff0270cc078: b.ne 0xfffffff0270cd260
+ 0xfffffff0270cc07c: ldr w8, [sp, #0x60]
+ 0xfffffff0270cc080: cmp w8, #0x8
+ 0xfffffff0270cc084: b.ne 0xfffffff0270ccf90
+ 0xfffffff0270cc088: ldr x8, [sp, #0x80]
+ 0xfffffff0270cc08c: cbz x8, 0xfffffff0270cd260
+ 0xfffffff0270cc090: str xzr, [sp, #0x80]
+ 0xfffffff0270cc094: str wzr, [sp, #0x60]
+ 0xfffffff0270cc098: ldp x4, x5, [x19]
+ 0xfffffff0270cc09c: add x2, sp, #0x80
+ 0xfffffff0270cc0a0: add x3, sp, #0x60
+ 0xfffffff0270cc0a4: mov x0, x20
+ 0xfffffff0270cc0a8: mov x1, x21
+ 0xfffffff0270cc0ac: bl 0xfffffff0270cd94c
+ 0xfffffff0270cc0b0: ldr w8, [sp, #0x60]
+ 0xfffffff0270cc0b4: cmp w8, #0x8
+ 0xfffffff0270cc0b8: b.ne 0xfffffff0270ccf90
+ 0xfffffff0270cc0bc: ldr x8, [sp, #0x80]
+ 0xfffffff0270cc0c0: ldr x21, [x8]
+ 0xfffffff0270cc0c4: cbz x21, 0xfffffff0270cd260
+ 0xfffffff0270cc0c8: tst x21, #0x7
+ 0xfffffff0270cc0cc: b.ne 0xfffffff0270cd1b4
+ 0xfffffff0270cc0d0: and x0, x21, #0xffffffffffffc000
+ 0xfffffff0270cc0d4: mov w1, #0x1
+ 0xfffffff0270cc0d8: mov w2, #0x0
+ 0xfffffff0270cc0dc: bl 0xfffffff0270f3b3c
+ 0xfffffff0270cc0e0: and x8, x21, #0x3ff8
+ 0xfffffff0270cc0e4: add x8, x8, x0
+ 0xfffffff0270cc0e8: adrp x9, 0xfffffff0270ae000
+ 0xfffffff0270cc0ec: ldr x9, [x9, #0x208]
+ 0xfffffff0270cc0f0: str x8, [x9, #0x88]
+ 0xfffffff0270cc0f4: str xzr, [sp, #0x80]
+ 0xfffffff0270cc0f8: str wzr, [sp, #0x60]
+ 0xfffffff0270cc0fc: ldp x4, x5, [x19]
+ 0xfffffff0270cc100: adrp x21, 0xfffffff027005000
+ 0xfffffff0270cc104: add x21, x21, #0xd6d
+ 0xfffffff0270cc108: add x2, sp, #0x80
+ 0xfffffff0270cc10c: add x3, sp, #0x60
+ 0xfffffff0270cc110: mov x0, x20
+ 0xfffffff0270cc114: mov x1, x21
+ 0xfffffff0270cc118: bl 0xfffffff0270cd94c
+ 0xfffffff0270cc11c: cmp w0, #0x1
+ 0xfffffff0270cc120: b.ne 0xfffffff0270cd278
+ 0xfffffff0270cc124: ldr w8, [sp, #0x60]
+ 0xfffffff0270cc128: cmp w8, #0x4
+ 0xfffffff0270cc12c: b.ne 0xfffffff0270ccf98
+ 0xfffffff0270cc130: ldr x8, [sp, #0x80]
+ 0xfffffff0270cc134: cbz x8, 0xfffffff0270cd278
+ 0xfffffff0270cc138: str xzr, [sp, #0x80]
+ 0xfffffff0270cc13c: str wzr, [sp, #0x60]
+ 0xfffffff0270cc140: ldp x4, x5, [x19]
+ 0xfffffff0270cc144: add x2, sp, #0x80
+ 0xfffffff0270cc148: add x3, sp, #0x60
+ 0xfffffff0270cc14c: mov x0, x20
+ 0xfffffff0270cc150: mov x1, x21
+ 0xfffffff0270cc154: bl 0xfffffff0270cd94c
+ 0xfffffff0270cc158: ldr w8, [sp, #0x60]
+ 0xfffffff0270cc15c: cmp w8, #0x4
+ 0xfffffff0270cc160: b.ne 0xfffffff0270ccf98
+ 0xfffffff0270cc164: ldr x8, [sp, #0x80]
+ 0xfffffff0270cc168: ldr w8, [x8]
+ 0xfffffff0270cc16c: cmp w8, #0x40
+ 0xfffffff0270cc170: b.hs 0xfffffff0270cd27c
+ 0xfffffff0270cc174: adrp x9, 0xfffffff0270ae000
  ... (120 changed ops total, truncated)
```
##### `0xfffffff0270b7a90` → `0xfffffff0270c7aac` (264 → 369 instrs — refs: 'uat_dekkerlock_lock', '%s: UAT Dekker lock acquisition timed out after %llu ns (spu', 'uat_dekker_gate_lock')
```diff
  0xfffffff0270b7ab8: cmp w20, #0x40
- 0xfffffff0270b7abc: b.hs 0xfffffff0270b7cc4
+ 0xfffffff0270c7ad8: b.hs 0xfffffff0270c7e6c
  0xfffffff0270b7ad0: ldr x8, [x21, #0x1f8]
- 0xfffffff0270b7ad4: ldr x8, [x8, #0x138]
+ 0xfffffff0270c7af0: ldr x8, [x8, #0x148]
  0xfffffff0270b7ae4: ldr w8, [x8, x9]
- 0xfffffff0270b7ae8: cbnz w8, 0xfffffff0270b7d78
+ 0xfffffff0270c7b04: cbnz w8, 0xfffffff0270c7f20
  0xfffffff0270b7aec: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270b7af0: cbz x8, 0xfffffff0270b7d10
+ 0xfffffff0270c7b0c: cbz x8, 0xfffffff0270c7eb8
  0xfffffff0270b7b20: cmp w10, #0x0
- 0xfffffff0270b7b24: b.ne 0xfffffff0270b7e50
+ 0xfffffff0270c7b40: b.ne 0xfffffff0270c8010
  0xfffffff0270b7b30: ldrb w10, [x9]
- 0xfffffff0270b7b34: tbz w10, #0x0, 0xfffffff0270b7d18
+ 0xfffffff0270c7b50: tbz w10, #0x0, 0xfffffff0270c7ec0
  0xfffffff0270b7b38: ldr x10, [x9, #0x8]
- 0xfffffff0270b7b3c: tbz w10, #0x0, 0xfffffff0270b7d18
+ 0xfffffff0270c7b58: tbz w10, #0x0, 0xfffffff0270c7ec0
  0xfffffff0270b7b78: tbz w9, #0x0, 0xfffffff0270b7b90
- 0xfffffff0270b7b7c: add x8, x8, #0x82
+ 0xfffffff0270c7b98: add x8, x8, #0x92
  0xfffffff0270b7bac: tst w9, w10
- 0xfffffff0270b7bb0: b.eq 0xfffffff0270b7dcc
+ 0xfffffff0270c7bcc: b.eq 0xfffffff0270c7f74
  0xfffffff0270b7bb4: ldr x9, [x21, #0x1f8]
- 0xfffffff0270b7bb8: ldrb w9, [x9, #0x1a0]
+ 0xfffffff0270c7bd4: ldrb w9, [x9, #0x1b0]
  0xfffffff0270b7bdc: cmp w8, #0x40
- 0xfffffff0270b7be0: b.hs 0xfffffff0270b7e34
+ 0xfffffff0270c7bfc: b.hs 0xfffffff0270c7fdc
  0xfffffff0270b7bec: dsb oshnxs
- 0xfffffff0270b7bf0: ldr x8, [x21, #0x1f8]
- 0xfffffff0270b7bf4: ldrb w9, [x8, #0x80]
- 0xfffffff0270b7bf8: tbz w9, #0x0, 0xfffffff0270b7c14
- 0xfffffff0270b7bfc: add x8, x8, #0x82
+ 0xfffffff0270c7c0c: ldr x9, [x21, #0x208]
+ 0xfffffff0270c7c10: ldrb w8, [x9, #0x81]
+ 0xfffffff0270c7c14: tbz w8, #0x0, 0xfffffff0270c7d68
+ 0xfffffff0270c7c18: ldr x9, [x9, #0x148]
+ 0xfffffff0270c7c1c: mrs x8, DAIF
+ 0xfffffff0270c7c20: mvn w10, w8
+ 0xfffffff0270c7c24: tst x10, #0x1c0
+ 0xfffffff0270c7c28: b.eq 0xfffffff0270c7c30
+ 0xfffffff0270c7c2c: msr DAIFSet, #0x7
+ 0xfffffff0270c7c30: dsb sy
+ 0xfffffff0270c7c34: mrs x11, CNTVCTSS_EL0
+ 0xfffffff0270c7c38: mrs x10, CNTFRQ_EL0
+ 0xfffffff0270c7c3c: and x12, x10, #0xfffffff8
+ 0xfffffff0270c7c40: mov x10, #0x2197
+ 0xfffffff0270c7c44: movk x10, #0x758e, lsl #16
+ 0xfffffff0270c7c48: movk x10, #0x1b71, lsl #32
+ 0xfffffff0270c7c4c: movk x10, #0xd, lsl #48
+ 0xfffffff0270c7c50: umulh x12, x12, x10
+ 0xfffffff0270c7c54: add x11, x12, x11
+ 0xfffffff0270c7c58: mov w12, #0x1
+ 0xfffffff0270c7c5c: b 0xfffffff0270c7c70
+ 0xfffffff0270c7c60: dsb sy
+ 0xfffffff0270c7c64: mrs x13, CNTVCTSS_EL0
+ 0xfffffff0270c7c68: subs x13, x13, x11
+ 0xfffffff0270c7c6c: b.hi 0xfffffff0270c7e38
+ 0xfffffff0270c7c70: ldr x13, [x21, #0x208]
+ 0xfffffff0270c7c74: ldrb w14, [x13, #0x91]!
+ 0xfffffff0270c7c78: tbnz w14, #0x0, 0xfffffff0270c7c60
+ 0xfffffff0270c7c7c: mov w14, #0x0
+ 0xfffffff0270c7c80: casab w14, w12, [x13]
+ 0xfffffff0270c7c84: cmp w14, #0x0
+ 0xfffffff0270c7c88: b.ne 0xfffffff0270c7c60
+ 0xfffffff0270c7c8c: mov w12, #0x1
+ 0xfffffff0270c7c90: strb w12, [x9, #0x10]
+ 0xfffffff0270c7c94: dmb sy
+ 0xfffffff0270c7c98: b 0xfffffff0270c7cb4
+ 0xfffffff0270c7c9c: strb w12, [x9, #0x10]
+ 0xfffffff0270c7ca0: dmb sy
+ 0xfffffff0270c7ca4: dsb sy
+ 0xfffffff0270c7ca8: mrs x13, CNTVCTSS_EL0
+ 0xfffffff0270c7cac: subs x13, x13, x11
+ 0xfffffff0270c7cb0: b.hi 0xfffffff0270c7ce8
+ 0xfffffff0270c7cb4: ldrb w13, [x9, #0x11]
+ 0xfffffff0270c7cb8: tbz w13, #0x0, 0xfffffff0270c7d1c
+ 0xfffffff0270c7cbc: ldr w13, [x9, #0x14]
+ 0xfffffff0270c7cc0: cmp w13, #0x1
+ 0xfffffff0270c7cc4: b.ne 0xfffffff0270c7ca4
+ 0xfffffff0270c7cc8: strb wzr, [x9, #0x10]
+ 0xfffffff0270c7ccc: ldr w13, [x9, #0x14]
+ 0xfffffff0270c7cd0: cmp w13, #0x1
+ 0xfffffff0270c7cd4: b.ne 0xfffffff0270c7c9c
+ 0xfffffff0270c7cd8: dsb sy
+ 0xfffffff0270c7cdc: mrs x13, CNTVCTSS_EL0
+ 0xfffffff0270c7ce0: subs x13, x13, x11
+ 0xfffffff0270c7ce4: b.ls 0xfffffff0270c7ccc
+ 0xfffffff0270c7ce8: mrs x8, CNTFRQ_EL0
+ 0xfffffff0270c7cec: and x8, x8, #0xfffffff8
+ 0xfffffff0270c7cf0: umulh x8, x8, x10
+ 0xfffffff0270c7cf4: add x8, x13, x8
+ 0xfffffff0270c7cf8: mov w9, #0xd40
+ 0xfffffff0270c7cfc: movk w9, #0x3, lsl #16
+ 0xfffffff0270c7d00: adrp x10, 0xfffffff027005000
+ 0xfffffff0270c7d04: add x10, x10, #0xb9a
+ 0xfffffff0270c7d08: stp x10, x9, [sp]
+ 0xfffffff0270c7d0c: str x8, [sp, #0x10]
+ 0xfffffff0270c7d10: adrp x0, 0xfffffff027005000
+ 0xfffffff0270c7d14: add x0, x0, #0xb4b
+ 0xfffffff0270c7d18: bl 0xfffffff0271154bc
+ 0xfffffff0270c7d1c: dmb sy
+ 0xfffffff0270c7d20: ldrb w10, [x9, #0x648]
+ 0xfffffff0270c7d24: tbz w10, #0x0, 0xfffffff0270c7d40
+ 0xfffffff0270c7d28: ldr x10, [x21, #0x208]
+ 0xfffffff0270c7d2c: ldr x11, [x10, #0x88]
+ 0xfffffff0270c7d30: ldr x11, [x11]
+ 0xfffffff0270c7d34: ldrb w10, [x10, #0x90]
+ 0xfffffff0270c7d38: lsr x10, x11, x10
+ 0xfffffff0270c7d3c: tbnz w10, #0x0, 0xfffffff0270c7ff8
+ 0xfffffff0270c7d40: dmb sy
+ 0xfffffff0270c7d44: mov w10, #0x1
+ 0xfffffff0270c7d48: str w10, [x9, #0x14]
+ 0xfffffff0270c7d4c: strb wzr, [x9, #0x10]
+ 0xfffffff0270c7d50: ldr x9, [x21, #0x208]
+ 0xfffffff0270c7d54: stlurb wzr, [x9, #0x91]
+ 0xfffffff0270c7d58: cmp x8, #0x1c0
+ 0xfffffff0270c7d5c: b.eq 0xfffffff0270c7d68
+ 0xfffffff0270c7d60: msr DAIF, x8
+ 0xfffffff0270c7d64: ldr x9, [x21, #0x208]
+ 0xfffffff0270c7d68: ldrb w8, [x9, #0x80]
+ 0xfffffff0270c7d6c: tbz w8, #0x0, 0xfffffff0270c7d88
+ 0xfffffff0270c7d70: add x8, x9, #0x92
  ... (101 changed ops total, truncated)
```
##### `0xfffffff0270b8438` → `0xfffffff0270c85f8` (203 → 309 instrs — refs: 'uat_dekkerlock_lock', '%s: UAT Dekker lock acquisition timed out after %llu ns (spu', 'uat_dekker_gate_lock')
```diff
  0xfffffff0270b8470: cmp w8, #0x1
- 0xfffffff0270b8474: b.ne 0xfffffff0270b859c
+ 0xfffffff0270c8634: b.ne 0xfffffff0270c88b8
  0xfffffff0270b8494: bl 0xfffffff0270b8764
- 0xfffffff0270b8498: tbnz w0, #0x0, 0xfffffff0270b8618
+ 0xfffffff0270c8658: tbnz w0, #0x0, 0xfffffff0270c8934
  0xfffffff0270b84ac: ldr x9, [x9, #0x1f8]
- 0xfffffff0270b84b0: ldr x9, [x9, #0x1b8]
+ 0xfffffff0270c8670: ldr x9, [x9, #0x1c8]
  0xfffffff0270b84b4: cmp x8, x9
- 0xfffffff0270b84b8: b.eq 0xfffffff0270b8618
+ 0xfffffff0270c8678: b.eq 0xfffffff0270c8934
  0xfffffff0270b84f8: ldr x8, [x8, #0x198]
- 0xfffffff0270b84fc: cbz x8, 0xfffffff0270b86a4
+ 0xfffffff0270c86bc: cbz x8, 0xfffffff0270c89f4
  0xfffffff0270b850c: ldapr x10, [x9]
- 0xfffffff0270b8510: tbz w10, #0xb, 0xfffffff0270b86bc
+ 0xfffffff0270c86d0: tbz w10, #0xb, 0xfffffff0270c8a0c
  0xfffffff0270b8574: dsb oshnxs
+ 0xfffffff0270c8738: adrp x8, 0xfffffff0270ae000
+ 0xfffffff0270c873c: ldr x9, [x8, #0x208]
+ 0xfffffff0270c8740: ldrb w10, [x9, #0x81]
+ 0xfffffff0270c8744: tbz w10, #0x0, 0xfffffff0270c8894
+ 0xfffffff0270c8748: ldr x10, [x9, #0x148]
+ 0xfffffff0270c874c: mrs x9, DAIF
+ 0xfffffff0270c8750: mvn w11, w9
+ 0xfffffff0270c8754: tst x11, #0x1c0
+ 0xfffffff0270c8758: b.eq 0xfffffff0270c8760
+ 0xfffffff0270c875c: msr DAIFSet, #0x7
+ 0xfffffff0270c8760: dsb sy
+ 0xfffffff0270c8764: mrs x12, CNTVCTSS_EL0
+ 0xfffffff0270c8768: mrs x11, CNTFRQ_EL0
+ 0xfffffff0270c876c: and x13, x11, #0xfffffff8
+ 0xfffffff0270c8770: mov x11, #0x2197
+ 0xfffffff0270c8774: movk x11, #0x758e, lsl #16
+ 0xfffffff0270c8778: movk x11, #0x1b71, lsl #32
+ 0xfffffff0270c877c: movk x11, #0xd, lsl #48
+ 0xfffffff0270c8780: umulh x13, x13, x11
+ 0xfffffff0270c8784: add x12, x13, x12
+ 0xfffffff0270c8788: mov w13, #0x1
+ 0xfffffff0270c878c: b 0xfffffff0270c87a0
+ 0xfffffff0270c8790: dsb sy
+ 0xfffffff0270c8794: mrs x14, CNTVCTSS_EL0
+ 0xfffffff0270c8798: subs x14, x14, x12
+ 0xfffffff0270c879c: b.hi 0xfffffff0270c899c
+ 0xfffffff0270c87a0: ldr x14, [x8, #0x208]
+ 0xfffffff0270c87a4: ldrb w15, [x14, #0x91]!
+ 0xfffffff0270c87a8: tbnz w15, #0x0, 0xfffffff0270c8790
+ 0xfffffff0270c87ac: mov w15, #0x0
+ 0xfffffff0270c87b0: casab w15, w13, [x14]
+ 0xfffffff0270c87b4: cmp w15, #0x0
+ 0xfffffff0270c87b8: b.ne 0xfffffff0270c8790
+ 0xfffffff0270c87bc: mov w13, #0x1
+ 0xfffffff0270c87c0: strb w13, [x10, #0x10]
+ 0xfffffff0270c87c4: dmb sy
+ 0xfffffff0270c87c8: b 0xfffffff0270c87e4
+ 0xfffffff0270c87cc: strb w13, [x10, #0x10]
+ 0xfffffff0270c87d0: dmb sy
+ 0xfffffff0270c87d4: dsb sy
+ 0xfffffff0270c87d8: mrs x14, CNTVCTSS_EL0
+ 0xfffffff0270c87dc: subs x14, x14, x12
+ 0xfffffff0270c87e0: b.hi 0xfffffff0270c8818
+ 0xfffffff0270c87e4: ldrb w14, [x10, #0x11]
+ 0xfffffff0270c87e8: tbz w14, #0x0, 0xfffffff0270c884c
+ 0xfffffff0270c87ec: ldr w14, [x10, #0x14]
+ 0xfffffff0270c87f0: cmp w14, #0x1
+ 0xfffffff0270c87f4: b.ne 0xfffffff0270c87d4
+ 0xfffffff0270c87f8: strb wzr, [x10, #0x10]
+ 0xfffffff0270c87fc: ldr w14, [x10, #0x14]
+ 0xfffffff0270c8800: cmp w14, #0x1
+ 0xfffffff0270c8804: b.ne 0xfffffff0270c87cc
+ 0xfffffff0270c8808: dsb sy
+ 0xfffffff0270c880c: mrs x14, CNTVCTSS_EL0
+ 0xfffffff0270c8810: subs x14, x14, x12
+ 0xfffffff0270c8814: b.ls 0xfffffff0270c87fc
+ 0xfffffff0270c8818: mrs x8, CNTFRQ_EL0
+ 0xfffffff0270c881c: and x8, x8, #0xfffffff8
+ 0xfffffff0270c8820: umulh x8, x8, x11
+ 0xfffffff0270c8824: add x8, x14, x8
+ 0xfffffff0270c8828: mov w9, #0xd40
+ 0xfffffff0270c882c: movk w9, #0x3, lsl #16
+ 0xfffffff0270c8830: adrp x10, 0xfffffff027005000
+ 0xfffffff0270c8834: add x10, x10, #0xb9a
+ 0xfffffff0270c8838: stp x10, x9, [sp]
+ 0xfffffff0270c883c: str x8, [sp, #0x10]
+ 0xfffffff0270c8840: adrp x0, 0xfffffff027005000
+ 0xfffffff0270c8844: add x0, x0, #0xb4b
+ 0xfffffff0270c8848: bl 0xfffffff0271154bc
+ 0xfffffff0270c884c: dmb sy
+ 0xfffffff0270c8850: ldrb w11, [x10, #0x648]
+ 0xfffffff0270c8854: tbz w11, #0x0, 0xfffffff0270c8870
+ 0xfffffff0270c8858: ldr x11, [x8, #0x208]
+ 0xfffffff0270c885c: ldr x12, [x11, #0x88]
+ 0xfffffff0270c8860: ldr x12, [x12]
+ 0xfffffff0270c8864: ldrb w11, [x11, #0x90]
+ 0xfffffff0270c8868: lsr x11, x12, x11
+ 0xfffffff0270c886c: tbnz w11, #0x0, 0xfffffff0270c8ab4
+ 0xfffffff0270c8870: dmb sy
+ 0xfffffff0270c8874: mov w11, #0x1
+ 0xfffffff0270c8878: str w11, [x10, #0x14]
+ 0xfffffff0270c887c: strb wzr, [x10, #0x10]
+ 0xfffffff0270c8880: ldr x8, [x8, #0x208]
+ 0xfffffff0270c8884: stlurb wzr, [x8, #0x91]
+ 0xfffffff0270c8888: cmp x9, #0x1c0
+ 0xfffffff0270c888c: b.eq 0xfffffff0270c8894
+ 0xfffffff0270c8890: msr DAIF, x9
  ... (93 changed ops total, truncated)
```
##### `0xfffffff0270ba7e8` → `0xfffffff0270cacf4` (191 → 296 instrs — refs: 'uat_dekkerlock_lock', '%s: UAT Dekker lock acquisition timed out after %llu ns (spu', 'uat_dekker_gate_lock')
```diff
  0xfffffff0270ba83c: cmp w8, #0xfd
- 0xfffffff0270ba840: b.ls 0xfffffff0270baaa4
+ 0xfffffff0270cad4c: b.ls 0xfffffff0270cb154
  0xfffffff0270ba850: ldr x8, [x23, #0x1f8]
- 0xfffffff0270ba854: ldrb w8, [x8, #0x1a1]
+ 0xfffffff0270cad60: ldrb w8, [x8, #0x1b1]
  0xfffffff0270ba870: tst w11, w10
- 0xfffffff0270ba874: b.eq 0xfffffff0270ba978
+ 0xfffffff0270cad80: b.eq 0xfffffff0270cb010
  0xfffffff0270ba8a0: tst x9, #0x3
- 0xfffffff0270ba8a4: b.ne 0xfffffff0270ba994
+ 0xfffffff0270cadb0: b.ne 0xfffffff0270cb02c
  0xfffffff0270ba8d4: dsb oshnxs
+ 0xfffffff0270cade4: ldr x9, [x23, #0x208]
+ 0xfffffff0270cade8: ldrb w8, [x9, #0x81]
+ 0xfffffff0270cadec: tbz w8, #0x0, 0xfffffff0270caf40
+ 0xfffffff0270cadf0: ldr x9, [x9, #0x148]
+ 0xfffffff0270cadf4: mrs x8, DAIF
+ 0xfffffff0270cadf8: mvn w10, w8
+ 0xfffffff0270cadfc: tst x10, #0x1c0
+ 0xfffffff0270cae00: b.eq 0xfffffff0270cae08
+ 0xfffffff0270cae04: msr DAIFSet, #0x7
+ 0xfffffff0270cae08: dsb sy
+ 0xfffffff0270cae0c: mrs x11, CNTVCTSS_EL0
+ 0xfffffff0270cae10: mrs x10, CNTFRQ_EL0
+ 0xfffffff0270cae14: and x12, x10, #0xfffffff8
+ 0xfffffff0270cae18: mov x10, #0x2197
+ 0xfffffff0270cae1c: movk x10, #0x758e, lsl #16
+ 0xfffffff0270cae20: movk x10, #0x1b71, lsl #32
+ 0xfffffff0270cae24: movk x10, #0xd, lsl #48
+ 0xfffffff0270cae28: umulh x12, x12, x10
+ 0xfffffff0270cae2c: add x11, x12, x11
+ 0xfffffff0270cae30: mov w12, #0x1
+ 0xfffffff0270cae34: b 0xfffffff0270cae48
+ 0xfffffff0270cae38: dsb sy
+ 0xfffffff0270cae3c: mrs x13, CNTVCTSS_EL0
+ 0xfffffff0270cae40: subs x13, x13, x11
+ 0xfffffff0270cae44: b.hi 0xfffffff0270cafdc
+ 0xfffffff0270cae48: ldr x13, [x23, #0x208]
+ 0xfffffff0270cae4c: ldrb w14, [x13, #0x91]!
+ 0xfffffff0270cae50: tbnz w14, #0x0, 0xfffffff0270cae38
+ 0xfffffff0270cae54: mov w14, #0x0
+ 0xfffffff0270cae58: casab w14, w12, [x13]
+ 0xfffffff0270cae5c: cmp w14, #0x0
+ 0xfffffff0270cae60: b.ne 0xfffffff0270cae38
+ 0xfffffff0270cae64: mov w12, #0x1
+ 0xfffffff0270cae68: strb w12, [x9, #0x10]
+ 0xfffffff0270cae6c: dmb sy
+ 0xfffffff0270cae70: b 0xfffffff0270cae8c
+ 0xfffffff0270cae74: strb w12, [x9, #0x10]
+ 0xfffffff0270cae78: dmb sy
+ 0xfffffff0270cae7c: dsb sy
+ 0xfffffff0270cae80: mrs x13, CNTVCTSS_EL0
+ 0xfffffff0270cae84: subs x13, x13, x11
+ 0xfffffff0270cae88: b.hi 0xfffffff0270caec0
+ 0xfffffff0270cae8c: ldrb w13, [x9, #0x11]
+ 0xfffffff0270cae90: tbz w13, #0x0, 0xfffffff0270caef4
+ 0xfffffff0270cae94: ldr w13, [x9, #0x14]
+ 0xfffffff0270cae98: cmp w13, #0x1
+ 0xfffffff0270cae9c: b.ne 0xfffffff0270cae7c
+ 0xfffffff0270caea0: strb wzr, [x9, #0x10]
+ 0xfffffff0270caea4: ldr w13, [x9, #0x14]
+ 0xfffffff0270caea8: cmp w13, #0x1
+ 0xfffffff0270caeac: b.ne 0xfffffff0270cae74
+ 0xfffffff0270caeb0: dsb sy
+ 0xfffffff0270caeb4: mrs x13, CNTVCTSS_EL0
+ 0xfffffff0270caeb8: subs x13, x13, x11
+ 0xfffffff0270caebc: b.ls 0xfffffff0270caea4
+ 0xfffffff0270caec0: mrs x8, CNTFRQ_EL0
+ 0xfffffff0270caec4: and x8, x8, #0xfffffff8
+ 0xfffffff0270caec8: umulh x8, x8, x10
+ 0xfffffff0270caecc: add x8, x13, x8
+ 0xfffffff0270caed0: mov w9, #0xd40
+ 0xfffffff0270caed4: movk w9, #0x3, lsl #16
+ 0xfffffff0270caed8: adrp x10, 0xfffffff027005000
+ 0xfffffff0270caedc: add x10, x10, #0xb9a
+ 0xfffffff0270caee0: stp x10, x9, [sp]
+ 0xfffffff0270caee4: str x8, [sp, #0x10]
+ 0xfffffff0270caee8: adrp x0, 0xfffffff027005000
+ 0xfffffff0270caeec: add x0, x0, #0xb4b
+ 0xfffffff0270caef0: bl 0xfffffff0271154bc
+ 0xfffffff0270caef4: dmb sy
+ 0xfffffff0270caef8: ldrb w10, [x9, #0x648]
+ 0xfffffff0270caefc: tbz w10, #0x0, 0xfffffff0270caf18
+ 0xfffffff0270caf00: ldr x10, [x23, #0x208]
+ 0xfffffff0270caf04: ldr x11, [x10, #0x88]
+ 0xfffffff0270caf08: ldr x11, [x11]
+ 0xfffffff0270caf0c: ldrb w10, [x10, #0x90]
+ 0xfffffff0270caf10: lsr x10, x11, x10
+ 0xfffffff0270caf14: tbnz w10, #0x0, 0xfffffff0270cb13c
+ 0xfffffff0270caf18: dmb sy
+ 0xfffffff0270caf1c: mov w10, #0x1
+ 0xfffffff0270caf20: str w10, [x9, #0x14]
+ 0xfffffff0270caf24: strb wzr, [x9, #0x10]
+ 0xfffffff0270caf28: ldr x9, [x23, #0x208]
+ 0xfffffff0270caf2c: stlurb wzr, [x9, #0x91]
+ 0xfffffff0270caf30: cmp x8, #0x1c0
+ 0xfffffff0270caf34: b.eq 0xfffffff0270caf40
+ 0xfffffff0270caf38: msr DAIF, x8
+ 0xfffffff0270caf3c: ldr x9, [x23, #0x208]
  ... (91 changed ops total, truncated)
```
##### `0xfffffff0270b7360` → `0xfffffff0270c7360` (299 → 306 instrs — refs: 'sptm_last_phys', 'sptm_first_phys', 'paddr')
```diff
  0xfffffff0270b7398: ccmp x0, x9, #0x2, hs
- 0xfffffff0270b739c: b.hs 0xfffffff0270b7744
+ 0xfffffff0270c739c: b.hs 0xfffffff0270c7760
  0xfffffff0270b73a8: cmn w8, #0x81
- 0xfffffff0270b73ac: b.ls 0xfffffff0270b7764
+ 0xfffffff0270c73ac: b.ls 0xfffffff0270c7780
  0xfffffff0270b73b0: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270b73b4: cbz x8, 0xfffffff0270b77ac
+ 0xfffffff0270c73b4: cbz x8, 0xfffffff0270c77c8
  0xfffffff0270b73c4: cmp x0, x9
- 0xfffffff0270b73c8: b.lo 0xfffffff0270b77b4
+ 0xfffffff0270c73c8: b.lo 0xfffffff0270c77d0
  0xfffffff0270b73cc: cmp x0, x10
- 0xfffffff0270b73d0: b.hs 0xfffffff0270b77b4
+ 0xfffffff0270c73d0: b.hs 0xfffffff0270c77d0
  0xfffffff0270b73f8: adrp x12, 0xfffffff02709d000
- 0xfffffff0270b73fc: mov w14, #0x3
- 0xfffffff0270b7400: adrp x15, 0xfffffff02709d000
- 0xfffffff0270b7404: add x15, x15, #0x1a8
+ 0xfffffff0270c73fc: mov w13, #0x3
+ 0xfffffff0270c7400: mov w15, #0x2
+ 0xfffffff0270c7404: adrp x16, 0xfffffff0270ad000
+ 0xfffffff0270c7408: add x16, x16, #0x1a8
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
+ 0xfffffff0270c7410: ldr x14, [x19, #0x218]
+ 0xfffffff0270c7414: ldr x17, [x20, #0x220]
+ 0xfffffff0270c7418: and x0, x8, #0x3fff
+ 0xfffffff0270c741c: cmp x0, #0x0
+ 0xfffffff0270c7420: ccmp x8, x14, #0x0, eq
+ 0xfffffff0270c7424: ccmp x8, x17, #0x2, hs
+ 0xfffffff0270c7428: b.hs 0xfffffff0270c756c
+ 0xfffffff0270c742c: mov w0, #0x0
+ 0xfffffff0270c7430: sub x14, x8, x14
+ 0xfffffff0270c7434: lsr x14, x14, #14
+ 0xfffffff0270c7438: ldr x17, [x10, #0x538]
+ 0xfffffff0270c743c: add x14, x17, w14, uxtw #4
+ 0xfffffff0270c7440: casah w0, w23, [x14]
+ 0xfffffff0270c7444: ldrb w17, [x14, #0x2]
+ 0xfffffff0270c7448: cmp w0, #0x0
+ 0xfffffff0270c744c: b.ne 0xfffffff0270c75bc
+ 0xfffffff0270c7450: cmp w17, #0xb
+ 0xfffffff0270c7454: b.ne 0xfffffff0270c7608
+ 0xfffffff0270c7458: ldrb w17, [x11, #0x881]
+ 0xfffffff0270c745c: cmp w17, #0x3
+ 0xfffffff0270c7460: b.ne 0xfffffff0270c7650
+ 0xfffffff0270c7464: ldr w0, [x14, #0x8]
+ 0xfffffff0270c7468: ldr w17, [x14, #0xc]
+ 0xfffffff0270c746c: orr w1, w0, w17
+ 0xfffffff0270c7470: cbnz w1, 0xfffffff0270c767c
+ 0xfffffff0270c7474: ldrb w17, [x14, #0x4]
+ 0xfffffff0270c7478: tbnz w17, #0x1, 0xfffffff0270c7528
+ 0xfffffff0270c747c: ldr x17, [x16]
+ 0xfffffff0270c7480: subs x17, x8, x17
+ 0xfffffff0270c7484: b.lo 0xfffffff0270c76e0
+ 0xfffffff0270c7488: ldr x0, [x16, #0x8]
+ 0xfffffff0270c748c: cmp x8, x0
+ 0xfffffff0270c7490: b.hi 0xfffffff0270c76e0
+ 0xfffffff0270c7494: lsr x0, x17, #16
+ 0xfffffff0270c7498: lsr x17, x17, #13
+ 0xfffffff0270c749c: ldr x1, [x12, #0x198]
+ 0xfffffff0270c74a0: ldrb w1, [x1, x0]
+ 0xfffffff0270c74a4: and w2, w17, #0x6
+ 0xfffffff0270c74a8: and x17, x17, #0x6
+ 0xfffffff0270c74ac: lsl w3, w13, w17
+ 0xfffffff0270c74b0: and w17, w1, #0xff
+ 0xfffffff0270c74b4: lsr w17, w17, w2
+ 0xfffffff0270c74b8: and w17, w17, #0x3
+ 0xfffffff0270c74bc: ldr x4, [x12, #0x198]
+ 0xfffffff0270c74c0: cmp w17, #0x3
  ... (60 changed ops total, truncated)
```
##### `0xfffffff0270eab78` → `0xfffffff0270fb9d8` (172 → 176 instrs — refs: 'cpu_page_tsd', '%s: Type (%s) class of FTE (%p) does not match the type clas', 'sptm_types.c')
```diff
  0xfffffff0270eaba4: cmp w9, #0x3
- 0xfffffff0270eaba8: b.ne 0xfffffff0270eac70
+ 0xfffffff0270fba08: b.ne 0xfffffff0270fbae0
  0xfffffff0270eabac: ldr w9, [x0, #0xc]
- 0xfffffff0270eabb0: cbnz w9, 0xfffffff0270eaca8
- 0xfffffff0270eabb4: sub w9, w1, #0x40
+ 0xfffffff0270fba10: cbnz w9, 0xfffffff0270fbb18
+ 0xfffffff0270fba14: sub w9, w1, #0x42
+ 0xfffffff0270fba18: cmn w9, #0x3
+ 0xfffffff0270fba1c: b.hi 0xfffffff0270fbab0
+ 0xfffffff0270fba20: cmp w8, #0x43
+ 0xfffffff0270fba24: b.eq 0xfffffff0270fba30
+ 0xfffffff0270fba28: ldr w9, [x0, #0x8]
+ 0xfffffff0270fba2c: cbnz w9, 0xfffffff0270fbb5c
+ 0xfffffff0270fba30: add x8, x0, #0x4
+ 0xfffffff0270fba34: mov w9, #-0x5
+ 0xfffffff0270fba38: ldclralb w9, w9, [x8]
+ 0xfffffff0270fba3c: ldarb w8, [x8]
+ 0xfffffff0270fba40: cmp w1, #0xb
+ 0xfffffff0270fba44: b.ne 0xfffffff0270fbad0
+ 0xfffffff0270fba48: tbz w8, #0x2, 0xfffffff0270fbad0
+ 0xfffffff0270fba4c: mov x20, x0
+ 0xfffffff0270fba50: bl 0xfffffff0270fbc98
+ 0xfffffff0270fba54: ldrb w9, [x0, #0x2]
+ 0xfffffff0270fba58: add x8, x9, x9, lsl #3
+ 0xfffffff0270fba5c: addpt x8, x19, x8, lsl #4
+ 0xfffffff0270fba60: ldrb w8, [x8, #0x1]
+ 0xfffffff0270fba64: cmp w8, #0x4
+ 0xfffffff0270fba68: b.ne 0xfffffff0270fbbb8
+ 0xfffffff0270fba6c: add x8, x0, #0x8
+ 0xfffffff0270fba70: mov w9, #-0x1
+ 0xfffffff0270fba74: ldadd w9, w9, [x8]
+ 0xfffffff0270fba78: cbz w9, 0xfffffff0270fbbe4
+ 0xfffffff0270fba7c: mov w8, #-0x2
+ 0xfffffff0270fba80: ldaddlh w8, w8, [x0]
+ 0xfffffff0270fba84: cbz w8, 0xfffffff0270fbc04
+ 0xfffffff0270fba88: tbnz w8, #0x0, 0xfffffff0270fbc04
+ 0xfffffff0270fba8c: mov x8, x20
+ 0xfffffff0270fba90: ldrb w10, [x20, #0x2]
+ 0xfffffff0270fba94: add x9, x10, x10, lsl #3
+ 0xfffffff0270fba98: addpt x9, x19, x9, lsl #4
+ 0xfffffff0270fba9c: ldrb w9, [x9, #0x1]
  ... (37 changed ops total, truncated)
```
##### `0xfffffff0270c87d0` → `0xfffffff0270d94fc` (203 → 135 instrs — refs: 'nvme_instance->allowed_functions', 'call', 'nvme.c')
```diff
  0xfffffff0270c87e0: add x29, sp, #0x60
- 0xfffffff0270c87e4: adrp x20, 0xfffffff02709c000
- 0xfffffff0270c87e8: ldr x9, [x20, #0x650]
- 0xfffffff0270c87ec: ldr w8, [x9, #0x14]
- 0xfffffff0270c87f0: tbz w8, #0x7, 0xfffffff0270c8930
+ 0xfffffff0270d9510: adrp x19, 0xfffffff0270ac000
+ 0xfffffff0270d9514: ldr x9, [x19, #0x650]
+ 0xfffffff0270d9518: ldr w8, [x9, #0x1c]
+ 0xfffffff0270d951c: tbz w8, #0x7, 0xfffffff0270d9600
  0xfffffff0270c87f4: mov w10, #0x0
- 0xfffffff0270c87f8: add x8, x9, #0xdbf
+ 0xfffffff0270d9524: add x8, x9, #0xdc7
  0xfffffff0270c8800: casab w10, w9, [x8]
- 0xfffffff0270c8804: ldr x8, [x20, #0x650]
+ 0xfffffff0270d9530: ldr x8, [x19, #0x650]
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
+ 0xfffffff0270d9538: b.ne 0xfffffff0270d96b8
+ 0xfffffff0270d953c: ldr w9, [x8, #0x18]
+ 0xfffffff0270d9540: add w9, w9, #0x1
+ 0xfffffff0270d9544: ubfiz x2, x9, #4, #32
+ 0xfffffff0270d9548: add x1, x8, #0xdb8
  ... (33 changed ops total, truncated)
```
##### `0xfffffff0270fc6e4` → `0xfffffff02710d9ec` (320 → 315 instrs — refs: 'surt_index', 'sptm_validation.h', 'validate_surt_index')
```diff
  0xfffffff0270fc71c: cmp w8, #0xf
- 0xfffffff0270fc720: b.hs 0xfffffff0270fc968
+ 0xfffffff02710da28: b.hs 0xfffffff02710dc08
  0xfffffff0270fc750: ldapr x9, [x9]
- 0xfffffff0270fc754: tbz w9, #0x8, 0xfffffff0270fc9a4
+ 0xfffffff02710da5c: tbz w9, #0x8, 0xfffffff02710dc44
  0xfffffff0270fc7d4: cmp w9, #0x0
- 0xfffffff0270fc7d8: b.ne 0xfffffff0270fc9bc
+ 0xfffffff02710dae0: b.ne 0xfffffff02710dc5c
  0xfffffff0270fc7dc: ldrb w9, [x24, #0x10]
- 0xfffffff0270fc7e0: tbnz w9, #0x0, 0xfffffff0270fca10
+ 0xfffffff02710dae8: tbnz w9, #0x0, 0xfffffff02710dcb0
  0xfffffff0270fc80c: cmp w9, #0x7
- 0xfffffff0270fc810: b.ne 0xfffffff0270fca54
+ 0xfffffff02710db18: b.ne 0xfffffff02710dcf4
  0xfffffff0270fc834: and x8, x22, #0xff
- 0xfffffff0270fc838: cmp w9, #0x1
- 0xfffffff0270fc83c: b.hi 0xfffffff0270fc914
- 0xfffffff0270fc840: cmp w8, #0x1
- 0xfffffff0270fc844: b.ne 0xfffffff0270fc854
- 0xfffffff0270fc848: adrp x9, 0xfffffff02709e000
- 0xfffffff0270fc84c: ldrb w9, [x9, #0x228]
- 0xfffffff0270fc850: tbz w9, #0x0, 0xfffffff0270fc914
+ 0xfffffff02710db40: cmp w9, #0x2
+ 0xfffffff02710db44: b.hs 0xfffffff02710dd2c
  0xfffffff0270fc910: retab
- 0xfffffff0270fc914: mov w9, #0x3
- 0xfffffff0270fc918: str x9, [sp, #0x40]
- 0xfffffff0270fc91c: adrp x9, 0xfffffff027019000
- 0xfffffff0270fc920: add x9, x9, #0xe3e
- 0xfffffff0270fc924: adrp x10, 0xfffffff027019000
- 0xfffffff0270fc928: add x10, x10, #0xe38
- 0xfffffff0270fc92c: stp xzr, x9, [sp, #0x30]
- 0xfffffff0270fc930: stp x8, x10, [sp, #0x20]
- 0xfffffff0270fc934: adrp x8, 0xfffffff027018000
- 0xfffffff0270fc938: add x8, x8, #0xd42
- 0xfffffff0270fc93c: mov w9, #0xc3
- 0xfffffff0270fc940: adrp x10, 0xfffffff027019000
- 0xfffffff0270fc944: add x10, x10, #0x92f
- 0xfffffff0270fc948: stp x9, x8, [sp, #0x10]
- 0xfffffff0270fc94c: adrp x8, 0xfffffff027019000
- 0xfffffff0270fc950: add x8, x8, #0xe1f
- 0xfffffff0270fc954: adrp x2, 0xfffffff027018000
- 0xfffffff0270fc958: add x2, x2, #0x65c
- 0xfffffff0270fc95c: stp x8, x10, [sp]
- 0xfffffff0270fc960: mov w0, #0x2
- 0xfffffff0270fc964: bl 0xfffffff027104208
  ... (33 changed ops total, truncated)
```
##### `0xfffffff0270c9040` → `0xfffffff0270d9b40` (330 → 140 instrs — refs: 'nvme_instance->allowed_functions', 'call', 'nvme.c')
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
+ 0xfffffff0270d9b44: sub sp, sp, #0x60
+ 0xfffffff0270d9b48: stp x29, x30, [sp, #0x50]
+ 0xfffffff0270d9b4c: add x29, sp, #0x50
+ 0xfffffff0270d9b50: adrp x8, 0xfffffff0270ac000
+ 0xfffffff0270d9b54: ldr x10, [x8, #0x650]
+ 0xfffffff0270d9b58: ldr w9, [x10, #0x1c]
+ 0xfffffff0270d9b5c: tbz w9, #0x5, 0xfffffff0270d9c18
+ 0xfffffff0270d9b60: mov w9, #0x0
+ 0xfffffff0270d9b64: add x10, x10, #0xdc5
+ 0xfffffff0270d9b68: mov w11, #0x1
+ 0xfffffff0270d9b6c: casab w9, w11, [x10]
+ 0xfffffff0270d9b70: ldr x10, [x8, #0x650]
+ 0xfffffff0270d9b74: cmp w9, #0x0
+ 0xfffffff0270d9b78: b.ne 0xfffffff0270d9cc8
+ 0xfffffff0270d9b7c: ldr w9, [x10, #0x10]
+ 0xfffffff0270d9b80: cmp w0, w9
+ 0xfffffff0270d9b84: b.hi 0xfffffff0270d9d28
+ 0xfffffff0270d9b88: cmp w1, w9
+ 0xfffffff0270d9b8c: b.hi 0xfffffff0270d9d30
+ 0xfffffff0270d9b90: orr w9, w0, w1, lsl #16
+ 0xfffffff0270d9b94: ldr w11, [x10, #0xda8]
+ 0xfffffff0270d9b98: cmn w11, #0x1
+ 0xfffffff0270d9b9c: ccmp w9, w11, #0x4, ne
+ 0xfffffff0270d9ba0: b.ne 0xfffffff0270d9c68
+ 0xfffffff0270d9ba4: str w9, [x10, #0xda8]
+ 0xfffffff0270d9ba8: stp w0, w1, [x10, #0x14]
+ 0xfffffff0270d9bac: ldr x10, [x10, #0xd88]
+ 0xfffffff0270d9bb0: mrs x11, DAIF
+ 0xfffffff0270d9bb4: mvn w12, w11
+ 0xfffffff0270d9bb8: tst x12, #0x1c0
  ... (32 changed ops total, truncated)
```
##### `0xfffffff0270c8e14` → `0xfffffff0270d9938` (139 → 130 instrs — refs: 'nvme_instance->allowed_functions', 'call', 'nvme.c')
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
+ 0xfffffff0270d993c: sub sp, sp, #0x70
+ 0xfffffff0270d9940: stp x20, x19, [sp, #0x50]
+ 0xfffffff0270d9944: stp x29, x30, [sp, #0x60]
+ 0xfffffff0270d9948: add x29, sp, #0x60
+ 0xfffffff0270d994c: adrp x19, 0xfffffff0270ac000
+ 0xfffffff0270d9950: ldr x9, [x19, #0x650]
+ 0xfffffff0270d9954: ldr w8, [x9, #0x1c]
+ 0xfffffff0270d9958: tbz w8, #0x6, 0xfffffff0270d9a28
+ 0xfffffff0270d995c: mov w10, #0x0
+ 0xfffffff0270d9960: add x8, x9, #0xdc6
+ 0xfffffff0270d9964: mov w9, #0x1
+ 0xfffffff0270d9968: casab w10, w9, [x8]
+ 0xfffffff0270d996c: ldr x8, [x19, #0x650]
+ 0xfffffff0270d9970: cmp w10, #0x0
+ 0xfffffff0270d9974: b.ne 0xfffffff0270d9ae0
+ 0xfffffff0270d9978: ldr w9, [x8, #0x14]
+ 0xfffffff0270d997c: add w9, w9, #0x1
+ 0xfffffff0270d9980: ubfiz x2, x9, #6, #32
+ 0xfffffff0270d9984: add x1, x8, #0xdb0
+ 0xfffffff0270d9988: bl 0xfffffff0270d9718
+ 0xfffffff0270d998c: ldr x8, [x19, #0x650]
+ 0xfffffff0270d9990: ldr x8, [x8, #0xd88]
+ 0xfffffff0270d9994: mrs x9, DAIF
+ 0xfffffff0270d9998: mvn w10, w9
+ 0xfffffff0270d999c: tst x10, #0x1c0
  ... (29 changed ops total, truncated)
```
##### `0xfffffff0270ebac4` → `0xfffffff0270fc934` (150 → 165 instrs — refs: 'cpu_page_tsd', '%s: Type (%s) class of FTE (%p) does not match the type clas', 'xnu_generic_retype_out')
```diff
  0xfffffff0270ebaec: cmp w8, #0x3
- 0xfffffff0270ebaf0: b.ne 0xfffffff0270ebb64
+ 0xfffffff0270fc960: b.ne 0xfffffff0270fc9f0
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
+ 0xfffffff0270fc968: ldr w11, [x0, #0xc]
+ 0xfffffff0270fc96c: ldrb w10, [x0, #0x4]
+ 0xfffffff0270fc970: ldrb w9, [x0, #0x5]
+ 0xfffffff0270fc974: cmp w8, w9
+ 0xfffffff0270fc978: b.lt 0xfffffff0270fca28
+ 0xfffffff0270fc97c: and w12, w10, #0xfe
+ 0xfffffff0270fc980: cmp w8, w9
+ 0xfffffff0270fc984: csel w12, w12, w10, eq
+ 0xfffffff0270fc988: mov w10, w1
+ 0xfffffff0270fc98c: mov w13, #0x1
+ 0xfffffff0270fc990: lsl x13, x13, x10
+ 0xfffffff0270fc994: tst x10, #0x40
+ 0xfffffff0270fc998: csel x10, x13, xzr, ne
+ 0xfffffff0270fc99c: csel x13, xzr, x13, ne
+ 0xfffffff0270fc9a0: mov x14, #0xc000
+ 0xfffffff0270fc9a4: movk x14, #0x201, lsl #16
+ 0xfffffff0270fc9a8: movk x14, #0x400, lsl #32
+ 0xfffffff0270fc9ac: and x13, x13, x14
+ 0xfffffff0270fc9b0: and x10, x10, #0x8
+ 0xfffffff0270fc9b4: orr x13, x13, x10
+ 0xfffffff0270fc9b8: and w10, w12, #0xff
+ 0xfffffff0270fc9bc: tst w12, #0x3
+ 0xfffffff0270fc9c0: ccmp x13, #0x0, #0x4, eq
+ 0xfffffff0270fc9c4: cset w12, eq
+ 0xfffffff0270fc9c8: cbz w8, 0xfffffff0270fc9d0
+ 0xfffffff0270fc9cc: cbnz w12, 0xfffffff0270fca48
+ 0xfffffff0270fc9d0: cbnz w11, 0xfffffff0270fca98
+ 0xfffffff0270fc9d4: tbnz w10, #0x1, 0xfffffff0270fcadc
  ... (29 changed ops total, truncated)
```
##### `0xfffffff0270c8380` → `0xfffffff0270d9088` (276 → 285 instrs — refs: 'addr', 'nvme_validation.h', 'validate_nvme_page')
```diff
  0xfffffff0270c8380: pacibsp
- 0xfffffff0270c8384: sub sp, sp, #0x90
- 0xfffffff0270c8388: stp x24, x23, [sp, #0x50]
- 0xfffffff0270c838c: stp x22, x21, [sp, #0x60]
- 0xfffffff0270c8390: stp x20, x19, [sp, #0x70]
- 0xfffffff0270c8394: stp x29, x30, [sp, #0x80]
- 0xfffffff0270c8398: add x29, sp, #0x80
+ 0xfffffff0270d908c: sub sp, sp, #0x80
+ 0xfffffff0270d9090: stp x22, x21, [sp, #0x50]
+ 0xfffffff0270d9094: stp x20, x19, [sp, #0x60]
+ 0xfffffff0270d9098: stp x29, x30, [sp, #0x70]
+ 0xfffffff0270d909c: add x29, sp, #0x70
  0xfffffff0270c83a0: ldr x8, [x20, #0x650]
- 0xfffffff0270c83a4: ldr w9, [x8, #0x14]
- 0xfffffff0270c83a8: tbz w9, #0x8, 0xfffffff0270c85e0
- 0xfffffff0270c83ac: ldrb w9, [x8, #0xff2]
- 0xfffffff0270c83b0: tbz w9, #0x0, 0xfffffff0270c8630
+ 0xfffffff0270d90a8: ldr w9, [x8, #0x1c]
+ 0xfffffff0270d90ac: tbz w9, #0x8, 0xfffffff0270d92dc
+ 0xfffffff0270d90b0: ldrb w9, [x8, #0xffa]
+ 0xfffffff0270d90b4: tbz w9, #0x0, 0xfffffff0270d932c
  0xfffffff0270c83b4: mov w9, #0x0
- 0xfffffff0270c83b8: add x8, x8, #0xdc0
+ 0xfffffff0270d90bc: add x8, x8, #0xdc8
  0xfffffff0270c83c8: cmp w9, #0x0
- 0xfffffff0270c83cc: b.ne 0xfffffff0270c86dc
+ 0xfffffff0270d90d0: b.ne 0xfffffff0270d9408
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
+ 0xfffffff0270d90d8: lsl w9, w9, #14
+ 0xfffffff0270d90dc: cmp x1, x9
+ 0xfffffff0270d90e0: b.ne 0xfffffff0270d9468
+ 0xfffffff0270d90e4: mov x19, x0
+ 0xfffffff0270d90e8: ldr x10, [x8, #0x1008]
+ 0xfffffff0270d90ec: cmn x10, #0x1
+ 0xfffffff0270d90f0: ccmp x19, x10, #0x4, ne
+ 0xfffffff0270d90f4: b.ne 0xfffffff0270d94a8
+ 0xfffffff0270d90f8: lsr x21, x9, #14
+ 0xfffffff0270d90fc: cbz w9, 0xfffffff0270d9160
+ 0xfffffff0270d9100: ldr x11, [x8, #0xd70]
+ 0xfffffff0270d9104: adrp x12, 0xfffffff0270ae000
+ 0xfffffff0270d9108: ldr x13, [x12, #0x218]
+ 0xfffffff0270d910c: and x14, x19, #0xfff
+ 0xfffffff0270d9110: and x15, x19, #0x3000
  ... (28 changed ops total, truncated)
```
##### `0xfffffff0270d2ecc` → `0xfffffff0270e3a70` (1669 → 1766 instrs — refs: 'state->power_state', 'dart_id', 't8110dart.c')
```diff
  0xfffffff0270d2f04: cmp w0, w8
- 0xfffffff0270d2f08: b.eq 0xfffffff0270d4748
+ 0xfffffff0270e3aac: b.eq 0xfffffff0270e53c8
  0xfffffff0270d2f14: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270d2f18: cbz x8, 0xfffffff0270d4788
+ 0xfffffff0270e3abc: cbz x8, 0xfffffff0270e5408
  0xfffffff0270d2f40: cmp w10, #0x0
- 0xfffffff0270d2f44: b.ne 0xfffffff0270d488c
+ 0xfffffff0270e3ae8: b.ne 0xfffffff0270e5540
  0xfffffff0270d2f70: add x9, x9, #0x3a0
- 0xfffffff0270d2f74: mov w10, #0x17da
+ 0xfffffff0270e3b18: mov w10, #0x1827
  0xfffffff0270d2fac: ldrb w8, [x19, #0xc1c]
- 0xfffffff0270d2fb0: tbz w8, #0x0, 0xfffffff0270d414c
+ 0xfffffff0270e3b54: tbz w8, #0x0, 0xfffffff0270e4db0
  0xfffffff0270d2fb4: ldr w8, [x19, #0xbe8]
- 0xfffffff0270d2fb8: cbz w8, 0xfffffff0270d3158
+ 0xfffffff0270e3b5c: cbz w8, 0xfffffff0270e3ce4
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
+ 0xfffffff0270e3b74: b 0xfffffff0270e3b84
  0xfffffff0270d2ff8: cmp x20, x8
- 0xfffffff0270d2ffc: b.hs 0xfffffff0270d3158
+ 0xfffffff0270e3b80: b.hs 0xfffffff0270e3ce4
  0xfffffff0270d3004: ldr x9, [x25]
- 0xfffffff0270d3008: cbz x9, 0xfffffff0270d313c
+ 0xfffffff0270e3b8c: cbz x9, 0xfffffff0270e4e68
  0xfffffff0270d312c: cmp x20, x8
- 0xfffffff0270d3130: b.hs 0xfffffff0270d432c
+ 0xfffffff0270e3cb4: b.hs 0xfffffff0270e4fac
  0xfffffff0270d3134: ldr x8, [x25]
- 0xfffffff0270d3138: cbnz x8, 0xfffffff0270d2fd4
- 0xfffffff0270d313c: adrp x8, 0xfffffff02700f000
- 0xfffffff0270d3140: add x8, x8, #0x8c
- 0xfffffff0270d3144: str x8, [sp, #0x20]
- 0xfffffff0270d3148: mov w8, #0x224
- 0xfffffff0270d314c: adrp x9, 0xfffffff02700f000
- 0xfffffff0270d3150: add x9, x9, #0x44
- 0xfffffff0270d3154: b 0xfffffff0270d4274
+ 0xfffffff0270e3cbc: cbz x8, 0xfffffff0270e4e68
+ 0xfffffff0270e3cc0: ldr w8, [x8, #0x4]
+ 0xfffffff0270e3cc4: orr w3, w8, #0x1
+ 0xfffffff0270e3cc8: mov x0, x19
+ 0xfffffff0270e3ccc: mov x1, x20
+ 0xfffffff0270e3cd0: mov w2, #0x4
+ 0xfffffff0270e3cd4: bl 0xfffffff0270e5608
+ 0xfffffff0270e3cd8: ldr w8, [x19, #0xbe8]
+ 0xfffffff0270e3cdc: ldr x11, [sp, #0x78]
+ 0xfffffff0270e3ce0: b 0xfffffff0270e3b78
  ... (28 changed ops total, truncated)
```
##### `0xfffffff0270f5264` → `0xfffffff027105ba8` (306 → 325 instrs — refs: ' Hibernation Exit Panic: ')
```diff
  0xfffffff0270f5264: pacibsp
- 0xfffffff0270f5268: stp x29, x30, [sp, #-0x10]!
- 0xfffffff0270f526c: mov x29, sp
+ 0xfffffff027105bac: stp x24, x23, [sp, #-0x40]!
+ 0xfffffff027105bb0: stp x22, x21, [sp, #0x10]
+ 0xfffffff027105bb4: stp x20, x19, [sp, #0x20]
+ 0xfffffff027105bb8: stp x29, x30, [sp, #0x30]
+ 0xfffffff027105bbc: add x29, sp, #0x30
+ 0xfffffff027105bc0: mov x19, x4
+ 0xfffffff027105bc4: mov x20, x3
+ 0xfffffff027105bc8: mov x21, x2
+ 0xfffffff027105bcc: mov x22, x1
+ 0xfffffff027105bd0: mov x23, x0
+ 0xfffffff027105bd4: mrs x24, TPIDRRO_EL0
+ 0xfffffff027105bd8: cbz x24, 0xfffffff027105c08
+ 0xfffffff027105bdc: add x1, x24, #0x728
+ 0xfffffff027105be0: mov w0, #0x30
+ 0xfffffff027105be4: bl 0xfffffff0270c7234
+ 0xfffffff027105be8: add x1, x24, #0x758
+ 0xfffffff027105bec: mov w0, #0x30
+ 0xfffffff027105bf0: bl 0xfffffff0270c7234
+ 0xfffffff027105bf4: add x1, x24, #0x788
+ 0xfffffff027105bf8: mov w0, #0x20
+ 0xfffffff027105bfc: bl 0xfffffff0270c7234
  0xfffffff0270f5270: b 0xfffffff0270f5278
- 0xfffffff0270f5274: add x0, x0, #0x1
- 0xfffffff0270f5278: ldrb w8, [x0]
+ 0xfffffff027105c04: add x23, x23, #0x1
+ 0xfffffff027105c08: ldrb w8, [x23]
  0xfffffff0270f52dc: str w8, [x9, #0x4]
- 0xfffffff0270f52e0: sxtw x8, w1
+ 0xfffffff027105c70: sxtw x8, w22
  0xfffffff0270f53c8: b 0xfffffff0270f538c
- 0xfffffff0270f53cc: add x2, x2, #0x1
- 0xfffffff0270f53d0: ldrb w8, [x2]
+ 0xfffffff027105d5c: add x21, x21, #0x1
+ 0xfffffff027105d60: ldrb w8, [x21]
  0xfffffff0270f5510: b.eq 0xfffffff0270f5578
- 0xfffffff0270f5514: lsr x10, x3, x8
+ 0xfffffff027105ea4: lsr x10, x20, x8
  ... (27 changed ops total, truncated)
```
##### `0xfffffff0270f5a54` → `0xfffffff0271063e8` (187 → 187 instrs — refs: '/defaults', 'pmap-io-ranges', '(addr & SPTM_PAGE_MASK) == 0')
```diff
  0xfffffff0270f5ce4: add x1, x1, #0x9f4
+ 0xfffffff02710667c: mov w0, #0x2b0
+ 0xfffffff027106680: bl 0xfffffff027105b48
+ 0xfffffff027106684: adrp x1, 0xfffffff027017000
+ 0xfffffff027106688: add x1, x1, #0xee4
+ 0xfffffff02710668c: mov w0, #0x2ba
+ 0xfffffff027106690: bl 0xfffffff027105b48
+ 0xfffffff027106694: adrp x1, 0xfffffff027017000
+ 0xfffffff027106698: add x1, x1, #0xf0b
+ 0xfffffff02710669c: mov w0, #0x2cd
+ 0xfffffff0271066a0: bl 0xfffffff027105b48
+ 0xfffffff0271066a4: adrp x1, 0xfffffff027017000
+ 0xfffffff0271066a8: add x1, x1, #0xe9a
  0xfffffff0270f5cf0: adrp x1, 0xfffffff027017000
- 0xfffffff0270f5cf4: add x1, x1, #0xa11
- 0xfffffff0270f5cf8: mov w0, #0x29a
- 0xfffffff0270f5cfc: bl 0xfffffff0270f5208
- 0xfffffff0270f5d00: adrp x1, 0xfffffff027017000
- 0xfffffff0270f5d04: add x1, x1, #0xa38
- 0xfffffff0270f5d08: mov w0, #0x2ad
- 0xfffffff0270f5d0c: bl 0xfffffff0270f5208
- 0xfffffff0270f5d10: adrp x1, 0xfffffff027017000
  0xfffffff0270f5d14: add x1, x1, #0x9c7
- 0xfffffff0270f5d18: mov w0, #0x270
- 0xfffffff0270f5d1c: bl 0xfffffff0270f5208
- 0xfffffff0270f5d20: adrp x1, 0xfffffff027017000
- 0xfffffff0270f5d24: add x1, x1, #0x9c7
- 0xfffffff0270f5d28: mov w0, #0x275
+ 0xfffffff0271066bc: mov w0, #0x295
  0xfffffff0270f5d34: add x1, x1, #0x9e6
- 0xfffffff0270f5d38: mov w0, #0x27b
+ 0xfffffff0271066cc: mov w0, #0x29b
```
##### `0xfffffff0270c8afc` → `0xfffffff0270d9718` (198 → 136 instrs — refs: 'paddr', 'sptm_internal.h', 'enforce_paddr_managed')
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
+ 0xfffffff0270d971c: sub sp, sp, #0x60
+ 0xfffffff0270d9720: stp x22, x21, [sp, #0x30]
+ 0xfffffff0270d9724: stp x20, x19, [sp, #0x40]
+ 0xfffffff0270d9728: stp x29, x30, [sp, #0x50]
+ 0xfffffff0270d972c: add x29, sp, #0x50
+ 0xfffffff0270d9730: mov x19, x0
+ 0xfffffff0270d9734: ldr x9, [x1]
  0xfffffff0270c8b40: cmn x9, #0x1
- 0xfffffff0270c8b44: ccmp x0, x9, #0x4, ne
- 0xfffffff0270c8b48: b.ne 0xfffffff0270c8dd4
- 0xfffffff0270c8b4c: ldr x10, [x8, #0xd68]
- 0xfffffff0270c8b50: cmp x0, x10
+ 0xfffffff0270d973c: ccmp x19, x9, #0x4, ne
+ 0xfffffff0270d9740: b.ne 0xfffffff0270d98f8
+ 0xfffffff0270d9744: adrp x8, 0xfffffff0270ac000
+ 0xfffffff0270d9748: ldr x8, [x8, #0x650]
+ 0xfffffff0270d974c: ldr x10, [x8, #0xd70]
+ 0xfffffff0270d9750: cmp x19, x10
  0xfffffff0270c8b54: b.lo 0xfffffff0270c8b68
- 0xfffffff0270c8b58: ldr x11, [x8, #0xd70]
+ 0xfffffff0270d9758: ldr x11, [x8, #0xd78]
  0xfffffff0270c8b5c: add x10, x11, x10
- 0xfffffff0270c8b60: cmp x0, x10
- 0xfffffff0270c8b64: b.lo 0xfffffff0270c8b88
+ 0xfffffff0270d9760: cmp x19, x10
+ 0xfffffff0270d9764: b.lo 0xfffffff0270d9784
  ... (25 changed ops total, truncated)
```
##### `0xfffffff0270d5948` → `0xfffffff0270e6810` (571 → 530 instrs — refs: 'pte->raw', 'cur_dva', 'sid')
```diff
  0xfffffff0270d5948: pacibsp
- 0xfffffff0270d594c: sub sp, sp, #0x120
- 0xfffffff0270d5950: stp x28, x27, [sp, #0xc0]
- 0xfffffff0270d5954: stp x26, x25, [sp, #0xd0]
- 0xfffffff0270d5958: stp x24, x23, [sp, #0xe0]
- 0xfffffff0270d595c: stp x22, x21, [sp, #0xf0]
- 0xfffffff0270d5960: stp x20, x19, [sp, #0x100]
- 0xfffffff0270d5964: stp x29, x30, [sp, #0x110]
- 0xfffffff0270d5968: add x29, sp, #0x110
- 0xfffffff0270d596c: and x20, x0, #0xff
+ 0xfffffff0270e6814: sub sp, sp, #0x110
+ 0xfffffff0270e6818: stp x28, x27, [sp, #0xb0]
+ 0xfffffff0270e681c: stp x26, x25, [sp, #0xc0]
+ 0xfffffff0270e6820: stp x24, x23, [sp, #0xd0]
+ 0xfffffff0270e6824: stp x22, x21, [sp, #0xe0]
+ 0xfffffff0270e6828: stp x20, x19, [sp, #0xf0]
+ 0xfffffff0270e682c: stp x29, x30, [sp, #0x100]
+ 0xfffffff0270e6830: add x29, sp, #0x100
+ 0xfffffff0270e6834: and x24, x0, #0xff
  0xfffffff0270d5974: add x8, x8, #0x960
- 0xfffffff0270d5978: ldrh w0, [x8, x20, lsl #1]
+ 0xfffffff0270e6840: ldrh w0, [x8, x24, lsl #1]
  0xfffffff0270d5980: cmp w0, w8
- 0xfffffff0270d5984: b.eq 0xfffffff0270d5eb0
- 0xfffffff0270d5988: mov x27, x4
+ 0xfffffff0270e684c: b.eq 0xfffffff0270e6cd4
+ 0xfffffff0270e6850: mov x28, x4
  0xfffffff0270d5990: mov x19, x2
- 0xfffffff0270d5994: mov x21, x1
+ 0xfffffff0270e685c: mov x26, x1
  0xfffffff0270d5998: bl 0xfffffff0270ef43c
- 0xfffffff0270d599c: ldr x24, [x0, #0x10]
- 0xfffffff0270d59a0: ldrb w8, [x24, #0xc18]
- 0xfffffff0270d59a4: cbz w8, 0xfffffff0270d5ee4
- 0xfffffff0270d59a8: ldrb w8, [x24, #0xc2a]
+ 0xfffffff0270e6864: ldr x27, [x0, #0x10]
+ 0xfffffff0270e6868: ldrb w8, [x27, #0xc18]
+ 0xfffffff0270e686c: cbz w8, 0xfffffff0270e6d08
+ 0xfffffff0270e6870: ldrb w8, [x27, #0xc2a]
  0xfffffff0270d59d4: csel x8, x16, x8, ne
- 0xfffffff0270d59d8: and w1, w21, #0xff
- 0xfffffff0270d59dc: mov x0, x24
+ 0xfffffff0270e68a0: and w1, w26, #0xff
+ 0xfffffff0270e68a4: mov x0, x27
  ... (19 changed ops total, truncated)
```
##### `0xfffffff0270f3150` → `0xfffffff027103ffc` (2094 → 1747 instrs — refs: '/Library/Caches/com.apple.xbs/E6EECBFA-A35F-4C31-99B3-BA4E76', 'Could not find device tree in handoff region', '!(io_range->flags & HIB_PHYS_RANGE_FLAG_PROHIBITED)')
```diff
  0xfffffff0270f3150: pacibsp
- 0xfffffff0270f3154: stp x28, x27, [sp, #-0x60]!
- 0xfffffff0270f3158: stp x26, x25, [sp, #0x10]
- 0xfffffff0270f315c: stp x24, x23, [sp, #0x20]
- 0xfffffff0270f3160: stp x22, x21, [sp, #0x30]
- 0xfffffff0270f3164: stp x20, x19, [sp, #0x40]
- 0xfffffff0270f3168: stp x29, x30, [sp, #0x50]
- 0xfffffff0270f316c: add x29, sp, #0x50
- 0xfffffff0270f3170: sub sp, sp, #0x1f0
- 0xfffffff0270f3174: ubfiz x19, x0, #14, #32
- 0xfffffff0270f3178: ldr w8, [x19, #0x64c]
- 0xfffffff0270f317c: ldr w9, [x19, #0x20]
+ 0xfffffff027104000: sub sp, sp, #0x1d0
+ 0xfffffff027104004: stp x28, x27, [sp, #0x170]
+ 0xfffffff027104008: stp x26, x25, [sp, #0x180]
+ 0xfffffff02710400c: stp x24, x23, [sp, #0x190]
+ 0xfffffff027104010: stp x22, x21, [sp, #0x1a0]
+ 0xfffffff027104014: stp x20, x19, [sp, #0x1b0]
+ 0xfffffff027104018: stp x29, x30, [sp, #0x1c0]
+ 0xfffffff02710401c: add x29, sp, #0x1c0
+ 0xfffffff027104020: ubfiz x20, x0, #14, #32
+ 0xfffffff027104024: ldr w8, [x20, #0x64c]
+ 0xfffffff027104028: ldr w9, [x20, #0x20]
  0xfffffff0270f3180: lsl w9, w9, #14
- 0xfffffff0270f3184: add x8, x8, x19
+ 0xfffffff027104030: add x8, x8, x20
  0xfffffff0270f318c: add x22, x8, #0x650
- 0xfffffff0270f3190: ldr w9, [x19, #0x88]
- 0xfffffff0270f3194: ldr w8, [x19, #0x30]
- 0xfffffff0270f3198: ldr x3, [x19, #0x8]
+ 0xfffffff02710403c: ldr w9, [x20, #0x88]
+ 0xfffffff027104040: ldr w8, [x20, #0x30]
+ 0xfffffff027104044: ldr x3, [x20, #0x8]
  0xfffffff0270f319c: add x21, x22, x9
- 0xfffffff0270f31a0: sub x9, x21, x19
+ 0xfffffff02710404c: sub x9, x21, x20
  0xfffffff0270f31a8: cmp x3, x9
- 0xfffffff0270f31ac: b.ls 0xfffffff0270f4f7c
- 0xfffffff0270f31b0: adds x9, x19, x3
- 0xfffffff0270f31b4: b.hs 0xfffffff0270f4f50
+ 0xfffffff027104058: b.ls 0xfffffff0271058bc
+ 0xfffffff02710405c: adds x9, x20, x3
+ 0xfffffff027104060: b.hs 0xfffffff027105890
  ... (19 changed ops total, truncated)
```
##### `0xfffffff0270be460` → `0xfffffff0270cede8` (1685 → 1762 instrs — refs: 'random-seed', 'cl4-entropy', '/chosen')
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
+ 0xfffffff0270cedec: sub sp, sp, #0xe0
+ 0xfffffff0270cedf0: stp x28, x27, [sp, #0x80]
+ 0xfffffff0270cedf4: stp x26, x25, [sp, #0x90]
+ 0xfffffff0270cedf8: stp x24, x23, [sp, #0xa0]
+ 0xfffffff0270cedfc: stp x22, x21, [sp, #0xb0]
+ 0xfffffff0270cee00: stp x20, x19, [sp, #0xc0]
+ 0xfffffff0270cee04: stp x29, x30, [sp, #0xd0]
+ 0xfffffff0270cee08: add x29, sp, #0xd0
  0xfffffff0270be4c0: ldsetl x8, x8, [x21]
- 0xfffffff0270be4c4: tbnz w8, #0x0, 0xfffffff0270bfc48
+ 0xfffffff0270cee4c: tbnz w8, #0x0, 0xfffffff0270d06dc
  0xfffffff0270be4f8: ldapr x8, [x21]
- 0xfffffff0270be4fc: tbnz w8, #0x8, 0xfffffff0270bfc68
+ 0xfffffff0270cee84: tbnz w8, #0x8, 0xfffffff0270d06fc
  0xfffffff0270be56c: cmp x0, #0xc0
- 0xfffffff0270be570: b.ne 0xfffffff0270bfc8c
+ 0xfffffff0270ceef8: b.ne 0xfffffff0270d0720
  0xfffffff0270be598: b.ne 0xfffffff0270be610
- 0xfffffff0270be59c: str xzr, [sp, #0x60]
- 0xfffffff0270be5a0: str wzr, [sp, #0x58]
+ 0xfffffff0270cef24: stur xzr, [x29, #-0x60]
+ 0xfffffff0270cef28: str wzr, [sp, #0x60]
  0xfffffff0270be5b4: add x1, x1, #0xb9b
- 0xfffffff0270be5b8: add x2, sp, #0x60
- 0xfffffff0270be5bc: add x3, sp, #0x58
+ 0xfffffff0270cef40: sub x2, x29, #0x60
+ 0xfffffff0270cef44: add x3, sp, #0x60
  0xfffffff0270be5c8: b.ne 0xfffffff0270be610
- 0xfffffff0270be5cc: ldr w8, [sp, #0x58]
+ 0xfffffff0270cef54: ldr w8, [sp, #0x60]
  0xfffffff0270be5d0: cmp w8, #0x4
- 0xfffffff0270be5d4: b.ne 0xfffffff0270bfcf4
- 0xfffffff0270be5d8: ldr x8, [sp, #0x60]
+ 0xfffffff0270cef5c: b.ne 0xfffffff0270d0788
+ 0xfffffff0270cef60: ldur x8, [x29, #-0x60]
  ... (18 changed ops total, truncated)
```
##### `0xfffffff0270b0584` → `0xfffffff0270c0584` (422 → 423 instrs — refs: '(null)')
```diff
  0xfffffff0270b05f4: cmp x9, x8
- 0xfffffff0270b05f8: b.ne 0xfffffff0270b0aac
+ 0xfffffff0270c05f8: b.ne 0xfffffff0270c0ab0
  0xfffffff0270b0658: ldrb w9, [x19]
- 0xfffffff0270b065c: cbz w9, 0xfffffff0270b0a74
+ 0xfffffff0270c065c: cbz w9, 0xfffffff0270c0a78
  0xfffffff0270b06a4: ldrsw x16, [x17, x16, lsl #2]
- 0xfffffff0270b06a8: adr x17, 0xfffffff0270b06a8
+ 0xfffffff0270c06a8: adr x17, 0xfffffff0270c06a8
  0xfffffff0270b06e4: cbnz w8, 0xfffffff0270b0658
- 0xfffffff0270b06e8: b 0xfffffff0270b0aa8
+ 0xfffffff0270c06e8: b 0xfffffff0270c0aac
  0xfffffff0270b0748: cmp w8, #0x68
- 0xfffffff0270b074c: b.eq 0xfffffff0270b0a60
+ 0xfffffff0270c074c: b.eq 0xfffffff0270c0a4c
  0xfffffff0270b0774: cmp w8, w9
- 0xfffffff0270b0778: b.eq 0xfffffff0270b0a54
+ 0xfffffff0270c0778: b.eq 0xfffffff0270c0a40
  0xfffffff0270b07ac: mov w5, #0xa
- 0xfffffff0270b07b0: b 0xfffffff0270b090c
+ 0xfffffff0270c07b0: b 0xfffffff0270c08f8
  0xfffffff0270b07f0: str w9, [sp, #0x18]
- 0xfffffff0270b07f4: tbnz w8, #0x0, 0xfffffff0270b09f8
+ 0xfffffff0270c07f4: tbnz w8, #0x0, 0xfffffff0270c09e4
  0xfffffff0270b0800: mov x5, x0
- 0xfffffff0270b0804: b 0xfffffff0270b0a18
+ 0xfffffff0270c0804: b 0xfffffff0270c0a04
  0xfffffff0270b081c: mov w5, #0x8
- 0xfffffff0270b0820: b 0xfffffff0270b09c4
+ 0xfffffff0270c0820: b 0xfffffff0270c09b0
  0xfffffff0270b0844: ldr w9, [x9]
- 0xfffffff0270b0848: tbnz w8, #0x0, 0xfffffff0270b09e4
+ 0xfffffff0270c0848: tbnz w8, #0x0, 0xfffffff0270c09d0
  0xfffffff0270b0850: cbnz w10, 0xfffffff0270b05e4
- 0xfffffff0270b0854: tbz w9, #0x1f, 0xfffffff0270b086c
- 0xfffffff0270b0858: tbnz w8, #0x6, 0xfffffff0270b05e4
- 0xfffffff0270b085c: and w8, w8, w22
- 0xfffffff0270b0860: orr w8, w8, #0x40
- 0xfffffff0270b0864: strb w8, [sp, #0x10]
- 0xfffffff0270b0868: neg w9, w9
+ 0xfffffff0270c0854: tbnz w9, #0x1f, 0xfffffff0270c0a60
  ... (17 changed ops total, truncated)
```
##### `0xfffffff0270ec354` → `0xfffffff0270fd200` (261 → 255 instrs — refs: 'sptm_types.c', 'shared_region_alloc', '%s(%s:%d)')
```diff
  0xfffffff0270ec388: cmp w11, #0x5
- 0xfffffff0270ec38c: b.hi 0xfffffff0270ec558
+ 0xfffffff0270fd238: b.hi 0xfffffff0270fd3ec
  0xfffffff0270ec390: lsr x11, x10, x9
- 0xfffffff0270ec394: tbz w11, #0x0, 0xfffffff0270ec558
+ 0xfffffff0270fd240: tbz w11, #0x0, 0xfffffff0270fd3ec
  0xfffffff0270ec398: mov x19, x0
- 0xfffffff0270ec39c: and w11, w20, #0xff
- 0xfffffff0270ec3a0: cmp w11, #0x1
- 0xfffffff0270ec3a4: b.ne 0xfffffff0270ec3b4
- 0xfffffff0270ec3a8: adrp x11, 0xfffffff02709e000
- 0xfffffff0270ec3ac: ldrb w11, [x11, #0x228]
- 0xfffffff0270ec3b0: tbz w11, #0x0, 0xfffffff0270ec558
  0xfffffff0270ec528: retab
- 0xfffffff0270ec52c: mov w8, #0xdcb
+ 0xfffffff0270fd3c0: mov w8, #0xde0
  0xfffffff0270ec578: add x8, x8, #0xd42
- 0xfffffff0270ec57c: mov w9, #0xc3
+ 0xfffffff0270fd410: mov w9, #0xc2
  0xfffffff0270ec5b0: add x9, x9, #0x75e
- 0xfffffff0270ec5b4: mov w10, #0x130
+ 0xfffffff0270fd448: mov w10, #0x12f
  0xfffffff0270ec5f8: add x10, x10, #0xe87
- 0xfffffff0270ec5fc: mov w11, #0xdc
+ 0xfffffff0270fd490: mov w11, #0xdb
  0xfffffff0270ec634: add x9, x9, #0xe6e
- 0xfffffff0270ec638: mov w10, #0x4b8
+ 0xfffffff0270fd4cc: mov w10, #0x4b7
  0xfffffff0270ec648: add x9, x9, #0x75e
- 0xfffffff0270ec64c: mov w10, #0xf7c
+ 0xfffffff0270fd4e0: mov w10, #0xf91
  0xfffffff0270ec684: add x9, x9, #0xe6e
- 0xfffffff0270ec688: mov w10, #0x4be
+ 0xfffffff0270fd51c: mov w10, #0x4bd
  0xfffffff0270ec698: add x9, x9, #0xe6e
- 0xfffffff0270ec69c: mov w10, #0x4c3
+ 0xfffffff0270fd530: mov w10, #0x4c2
  0xfffffff0270ec6e4: stp x8, x9, [sp, #0x20]
- 0xfffffff0270ec6e8: mov w8, #0xedc
+ 0xfffffff0270fd57c: mov w8, #0xef1
  ... (17 changed ops total, truncated)
```
##### `0xfffffff0270c5054` → `0xfffffff0270d5b10` (221 → 368 instrs — refs: 'cpu_page_tsd', '%s: Type (%s) class of FTE (%p) does not match the type clas', 'rc32_dec')
```diff
  0xfffffff0270c5054: pacibsp
- 0xfffffff0270c5058: sub sp, sp, #0x90
- 0xfffffff0270c505c: stp x28, x27, [sp, #0x30]
- 0xfffffff0270c5060: stp x26, x25, [sp, #0x40]
- 0xfffffff0270c5064: stp x24, x23, [sp, #0x50]
- 0xfffffff0270c5068: stp x22, x21, [sp, #0x60]
- 0xfffffff0270c506c: stp x20, x19, [sp, #0x70]
- 0xfffffff0270c5070: stp x29, x30, [sp, #0x80]
- 0xfffffff0270c5074: add x29, sp, #0x80
+ 0xfffffff0270d5b14: sub sp, sp, #0xd0
+ 0xfffffff0270d5b18: stp x28, x27, [sp, #0x70]
+ 0xfffffff0270d5b1c: stp x26, x25, [sp, #0x80]
+ 0xfffffff0270d5b20: stp x24, x23, [sp, #0x90]
+ 0xfffffff0270d5b24: stp x22, x21, [sp, #0xa0]
+ 0xfffffff0270d5b28: stp x20, x19, [sp, #0xb0]
+ 0xfffffff0270d5b2c: stp x29, x30, [sp, #0xc0]
+ 0xfffffff0270d5b30: add x29, sp, #0xc0
  0xfffffff0270c5144: cmp w11, #0x3
- 0xfffffff0270c5148: b.ne 0xfffffff0270c5304
+ 0xfffffff0270d5c04: b.ne 0xfffffff0270d600c
  0xfffffff0270c5150: ldadd w25, w11, [x10]
- 0xfffffff0270c5154: cbz w11, 0xfffffff0270c533c
+ 0xfffffff0270d5c10: cbz w11, 0xfffffff0270d6044
  0xfffffff0270c517c: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270c5180: cbz x8, 0xfffffff0270c5374
+ 0xfffffff0270d5c3c: cbz x8, 0xfffffff0270d607c
  0xfffffff0270c5190: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270c5194: cbz x8, 0xfffffff0270c537c
+ 0xfffffff0270d5c50: cbz x8, 0xfffffff0270d6084
  0xfffffff0270c51a4: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270c51a8: cbz x8, 0xfffffff0270c5384
+ 0xfffffff0270d5c64: cbz x8, 0xfffffff0270d608c
  0xfffffff0270c51c0: ldr w9, [x8, #0x10]
- 0xfffffff0270c51c4: cbz w9, 0xfffffff0270c52a0
+ 0xfffffff0270d5c80: cbz w9, 0xfffffff0270d5d70
  0xfffffff0270c51c8: mov x20, #0x0
- 0xfffffff0270c51cc: mov w21, #0x645
+ 0xfffffff0270d5c88: mov w21, #0x64d
  0xfffffff0270c51dc: ldr w9, [x8, #0x10]
- 0xfffffff0270c51e0: sub x10, x21, #0x644
+ 0xfffffff0270d5c9c: sub x10, x21, #0x64c
  ... (16 changed ops total, truncated)
```
##### `0xfffffff0270ca620` → `0xfffffff0270db1b8` (154 → 156 instrs — refs: 'nvme_instance->allowed_functions', 'call', 'nvme.c')
```diff
  0xfffffff0270ca634: adrp x19, 0xfffffff02709c000
- 0xfffffff0270ca638: ldr x9, [x19, #0x650]
- 0xfffffff0270ca63c: ldr w8, [x9, #0x14]
- 0xfffffff0270ca640: tbz w8, #0x0, 0xfffffff0270ca7c8
- 0xfffffff0270ca644: ldr x0, [x9, #0x120]
+ 0xfffffff0270db1d0: ldr x8, [x19, #0x650]
+ 0xfffffff0270db1d4: ldr w8, [x8, #0x1c]
+ 0xfffffff0270db1d8: tbz w8, #0x0, 0xfffffff0270db368
+ 0xfffffff0270db1dc: dmb st
+ 0xfffffff0270db1e0: ldr x8, [x19, #0x650]
+ 0xfffffff0270db1e4: ldr x0, [x8, #0x128]
  0xfffffff0270ca64c: ldr x8, [x19, #0x650]
- 0xfffffff0270ca650: ldr x8, [x8, #0xd50]
+ 0xfffffff0270db1f0: ldr x8, [x8, #0xd58]
  0xfffffff0270ca688: ldr x9, [x19, #0x650]
- 0xfffffff0270ca68c: ldr x10, [x9, #0xd50]
+ 0xfffffff0270db22c: ldr x10, [x9, #0xd58]
  0xfffffff0270ca6c0: ldr x8, [x19, #0x650]
- 0xfffffff0270ca6c4: ldr x0, [x8, #0x128]
+ 0xfffffff0270db264: ldr x0, [x8, #0x130]
  0xfffffff0270ca6cc: ldr x8, [x19, #0x650]
- 0xfffffff0270ca6d0: ldr x8, [x8, #0xd50]
+ 0xfffffff0270db270: ldr x8, [x8, #0xd58]
  0xfffffff0270ca708: ldr x9, [x19, #0x650]
- 0xfffffff0270ca70c: ldr x10, [x9, #0xd50]
+ 0xfffffff0270db2ac: ldr x10, [x9, #0xd58]
  0xfffffff0270ca740: ldr x8, [x19, #0x650]
- 0xfffffff0270ca744: ldr x9, [x8, #0xd50]
+ 0xfffffff0270db2e4: ldr x9, [x8, #0xd58]
  0xfffffff0270ca780: ldr x8, [x19, #0x650]
- 0xfffffff0270ca784: ldrb w9, [x8, #0xd79]
+ 0xfffffff0270db324: ldrb w9, [x8, #0xd81]
  0xfffffff0270ca788: tbz w9, #0x0, 0xfffffff0270ca798
- 0xfffffff0270ca78c: ldr w9, [x8, #0x14]
+ 0xfffffff0270db32c: ldr w9, [x8, #0x1c]
  0xfffffff0270ca794: b 0xfffffff0270ca7b4
- 0xfffffff0270ca798: ldrb w9, [x8, #0x18]
+ 0xfffffff0270db338: ldrb w9, [x8, #0x20]
  0xfffffff0270ca7a8: csel w9, w10, w9, ne
- 0xfffffff0270ca7ac: ldr w10, [x8, #0x14]
+ 0xfffffff0270db34c: ldr w10, [x8, #0x1c]
  ... (16 changed ops total, truncated)
```
##### `0xfffffff0270f88c8` → `0xfffffff027109940` (784 → 948 instrs — refs: 'sptm_last_phys', 'sptm_first_phys', 'paddr')
```diff
  0xfffffff0270f88c8: pacibsp
- 0xfffffff0270f88cc: sub sp, sp, #0xb0
- 0xfffffff0270f88d0: stp x28, x27, [sp, #0x50]
- 0xfffffff0270f88d4: stp x26, x25, [sp, #0x60]
- 0xfffffff0270f88d8: stp x24, x23, [sp, #0x70]
- 0xfffffff0270f88dc: stp x22, x21, [sp, #0x80]
- 0xfffffff0270f88e0: stp x20, x19, [sp, #0x90]
- 0xfffffff0270f88e4: stp x29, x30, [sp, #0xa0]
- 0xfffffff0270f88e8: add x29, sp, #0xa0
+ 0xfffffff027109944: sub sp, sp, #0xc0
+ 0xfffffff027109948: stp x28, x27, [sp, #0x60]
+ 0xfffffff02710994c: stp x26, x25, [sp, #0x70]
+ 0xfffffff027109950: stp x24, x23, [sp, #0x80]
+ 0xfffffff027109954: stp x22, x21, [sp, #0x90]
+ 0xfffffff027109958: stp x20, x19, [sp, #0xa0]
+ 0xfffffff02710995c: stp x29, x30, [sp, #0xb0]
+ 0xfffffff027109960: add x29, sp, #0xb0
  0xfffffff0270f8ab8: blraa x8, x17
- 0xfffffff0270f8abc: adrp x12, 0xfffffff02709e000
- 0xfffffff0270f8ac0: ldr x8, [x12, #0x1f8]
+ 0xfffffff027109b34: adrp x11, 0xfffffff0270ae000
+ 0xfffffff027109b38: ldr x8, [x11, #0x208]
  0xfffffff0270f8b08: ldrh w9, [x19, #0x6]
- 0xfffffff0270f8b0c: ands w11, w9, #0xc000
+ 0xfffffff027109b84: ands w10, w9, #0xc000
  0xfffffff0270f8b78: cmp w9, #0x3
- 0xfffffff0270f8b7c: b.ne 0xfffffff0270f94ac
+ 0xfffffff027109bf4: b.ne 0xfffffff02710a79c
  0xfffffff0270f8b80: ldrh w8, [x8, #0x4]
- 0xfffffff0270f8b84: cbz w8, 0xfffffff0270f94ac
+ 0xfffffff027109bfc: cbz w8, 0xfffffff02710a79c
  0xfffffff0270f8b8c: cmp w8, #0x1
- 0xfffffff0270f8b90: b.ne 0xfffffff0270f94ac
+ 0xfffffff027109c08: b.ne 0xfffffff02710a79c
  0xfffffff0270f8c9c: tbnz w8, #0x1f, 0xfffffff0270f8cac
- 0xfffffff0270f8ca0: mov x28, x12
+ 0xfffffff027109d18: mov x28, x11
  0xfffffff0270f8ca8: b 0xfffffff0270f8cb4
- 0xfffffff0270f8cac: mov x28, x12
+ 0xfffffff027109d24: mov x28, x11
  ... (16 changed ops total, truncated)
```
##### `0xfffffff0270b9514` → `0xfffffff0270c987c` (218 → 323 instrs — refs: 'uat_dekkerlock_lock', '%s: UAT Dekker lock acquisition timed out after %llu ns (spu', 'uat_dekker_gate_lock')
```diff
  0xfffffff0270b953c: ldrb w8, [x8, #0x319]
- 0xfffffff0270b9540: tbnz w8, #0x0, 0xfffffff0270b983c
+ 0xfffffff0270c98a8: tbnz w8, #0x0, 0xfffffff0270c9d48
  0xfffffff0270b954c: bl 0xfffffff0270cc1ac
- 0xfffffff0270b9550: ldp x9, x22, [x0, #0x28]
- 0xfffffff0270b9554: cmp x9, x22
- 0xfffffff0270b9558: b.hs 0xfffffff0270b9780
+ 0xfffffff0270c98b8: ldp x9, x23, [x0, #0x28]
+ 0xfffffff0270c98bc: cmp x9, x23
+ 0xfffffff0270c98c0: b.hs 0xfffffff0270c9c74
  0xfffffff0270b9564: add x24, x9, #0x1
- 0xfffffff0270b9568: neg x25, x22
+ 0xfffffff0270c98d0: neg x25, x23
  0xfffffff0270b9570: mov w26, #0x1
- 0xfffffff0270b9574: adrp x23, 0xfffffff02709e000
+ 0xfffffff0270c98dc: adrp x22, 0xfffffff0270ae000
  0xfffffff0270b95f4: cbz x9, 0xfffffff0270b9588
- 0xfffffff0270b95f8: ldr x9, [x23, #0x1f8]
- 0xfffffff0270b95fc: ldr x9, [x9, #0x1b8]
+ 0xfffffff0270c9960: ldr x9, [x22, #0x208]
+ 0xfffffff0270c9964: ldr x9, [x9, #0x1c8]
  0xfffffff0270b9624: b 0xfffffff0270b9588
- 0xfffffff0270b9628: ldr x8, [x23, #0x1f8]
- 0xfffffff0270b962c: ldrb w8, [x8, #0x1a1]
+ 0xfffffff0270c9990: ldr x8, [x22, #0x208]
+ 0xfffffff0270c9994: ldrb w8, [x8, #0x1b1]
  0xfffffff0270b9664: mov w19, #0x1
- 0xfffffff0270b9668: b 0xfffffff0270b9730
+ 0xfffffff0270c99d0: b 0xfffffff0270c9bf0
  0xfffffff0270b9670: tbz w8, #0x0, 0xfffffff0270b971c
- 0xfffffff0270b9674: lsl x20, x22, #14
+ 0xfffffff0270c99dc: lsl x20, x23, #14
  0xfffffff0270b969c: b.hi 0xfffffff0270b9724
- 0xfffffff0270b96a0: ldr x8, [x23, #0x1f8]
- 0xfffffff0270b96a4: ldr x10, [x8, #0x138]
+ 0xfffffff0270c9a08: ldr x8, [x22, #0x208]
+ 0xfffffff0270c9a0c: ldr x10, [x8, #0x148]
  0xfffffff0270b96b4: ldr w11, [x8]
- 0xfffffff0270b96b8: cbnz w11, 0xfffffff0270b97c0
+ 0xfffffff0270c9a20: cbnz w11, 0xfffffff0270c9cb4
  ... (15 changed ops total, truncated)
```
##### `0xfffffff0270c9688` → `0xfffffff0270da220` (526 → 526 instrs — refs: 'nvme_instance->allowed_functions', 'call', 'nvme.c')
```diff
  0xfffffff0270c96b4: ldr x9, [x21, #0x650]
- 0xfffffff0270c96b8: ldr w8, [x9, #0x14]
+ 0xfffffff0270da250: ldr w8, [x9, #0x1c]
  0xfffffff0270c96e0: lsl w8, w0, #4
- 0xfffffff0270c96e4: add x9, x9, #0x19
+ 0xfffffff0270da27c: add x9, x9, #0x21
  0xfffffff0270c970c: b.ne 0xfffffff0270c9df8
- 0xfffffff0270c9710: ldrb w9, [x11, #0x18]
+ 0xfffffff0270da2a8: ldrb w9, [x11, #0x20]
  0xfffffff0270c9714: tst w9, #0x1
- 0xfffffff0270c9718: mov w9, #0x120
- 0xfffffff0270c971c: mov w12, #0x130
+ 0xfffffff0270da2b0: mov w9, #0x128
+ 0xfffffff0270da2b4: mov w12, #0x138
  0xfffffff0270c974c: b.ne 0xfffffff0270c9e44
- 0xfffffff0270c9750: ldrb w12, [x9, #0x18]
- 0xfffffff0270c9754: add x13, x9, #0x130
- 0xfffffff0270c9758: add x11, x9, #0x120
+ 0xfffffff0270da2e8: ldrb w12, [x9, #0x20]
+ 0xfffffff0270da2ec: add x13, x9, #0x138
+ 0xfffffff0270da2f0: add x11, x9, #0x128
  0xfffffff0270c976c: tbz w12, #0x0, 0xfffffff0270c979c
- 0xfffffff0270c9770: add x9, x9, #0x140
+ 0xfffffff0270da308: add x9, x9, #0x148
  0xfffffff0270c978c: ldr x9, [x21, #0x650]
- 0xfffffff0270c9790: add x11, x9, #0x140
+ 0xfffffff0270da328: add x11, x9, #0x148
  0xfffffff0270c979c: strh wzr, [x19]
- 0xfffffff0270c97a0: ldrb w11, [x9, #0xff0]
+ 0xfffffff0270da338: ldrb w11, [x9, #0xff8]
  0xfffffff0270c97a4: tbz w11, #0x0, 0xfffffff0270c97bc
- 0xfffffff0270c97a8: ldr x9, [x9, #0xfe8]
+ 0xfffffff0270da340: ldr x9, [x9, #0xff0]
  0xfffffff0270c97c0: ldr x9, [x21, #0x650]
- 0xfffffff0270c97c4: ldr x11, [x9, #0xd50]
+ 0xfffffff0270da35c: ldr x11, [x9, #0xd58]
  0xfffffff0270c97fc: ldr x11, [x21, #0x650]
- 0xfffffff0270c9800: ldr x12, [x11, #0xd50]
+ 0xfffffff0270da398: ldr x12, [x11, #0xd58]
  0xfffffff0270c9818: b.ne 0xfffffff0270c9cb0
- 0xfffffff0270c981c: ldrb w9, [x11, #0xdc2]
+ 0xfffffff0270da3b4: ldrb w9, [x11, #0xdca]
  ... (15 changed ops total, truncated)
```
##### `0xfffffff0270d4e84` → `0xfffffff0270e5bac` (689 → 793 instrs — refs: 't8110dart_read_dart_reg', '%s: dart %p (%s:%u): Invalid DART instance %u', 'down')
```diff
  0xfffffff0270d4ec0: cmp w0, w9
- 0xfffffff0270d4ec4: b.eq 0xfffffff0270d57dc
+ 0xfffffff0270e5bec: b.eq 0xfffffff0270e65d8
  0xfffffff0270d4edc: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270d4ee0: cbz x8, 0xfffffff0270d5818
+ 0xfffffff0270e5c08: cbz x8, 0xfffffff0270e6614
  0xfffffff0270d4f08: cmp w10, #0x0
- 0xfffffff0270d4f0c: b.ne 0xfffffff0270d58f4
+ 0xfffffff0270e5c34: b.ne 0xfffffff0270e6748
  0xfffffff0270d4f14: cmp w8, #0x3
- 0xfffffff0270d4f18: b.ne 0xfffffff0270d5594
+ 0xfffffff0270e5c40: b.ne 0xfffffff0270e6390
  0xfffffff0270d4f1c: ldrb w8, [x19, #0xc2e]
- 0xfffffff0270d4f20: tbnz w8, #0x0, 0xfffffff0270d586c
+ 0xfffffff0270e5c48: tbnz w8, #0x0, 0xfffffff0270e6658
  0xfffffff0270d4f24: ldr w8, [x19, #0xbdc]
- 0xfffffff0270d4f28: cbz w8, 0xfffffff0270d54f4
+ 0xfffffff0270e5c50: cbz w8, 0xfffffff0270e62f0
  0xfffffff0270d4f3c: add x27, x19, #0x208
+ 0xfffffff0270e5c68: mov w28, #-0x1
  0xfffffff0270d4f58: cmp x20, x8
- 0xfffffff0270d4f5c: b.hs 0xfffffff0270d54f4
+ 0xfffffff0270e5c88: b.hs 0xfffffff0270e62f0
  0xfffffff0270d4f60: cmp w8, w20
- 0xfffffff0270d4f64: b.ls 0xfffffff0270d5640
+ 0xfffffff0270e5c90: b.ls 0xfffffff0270e643c
  0xfffffff0270d4f88: lsr x10, x10, #2
- 0xfffffff0270d4f8c: mov w11, #-0x1
- 0xfffffff0270d4f90: str w11, [x9, x10, lsl #2]
+ 0xfffffff0270e5cb8: str w28, [x9, x10, lsl #2]
  0xfffffff0270d4f98: mrs x11, DISR_EL1
- 0xfffffff0270d4f9c: tbnz w11, #0x1f, 0xfffffff0270d56cc
+ 0xfffffff0270e5cc4: tbnz w11, #0x1f, 0xfffffff0270e64c8
  0xfffffff0270d4fb0: cmp x20, x8
- 0xfffffff0270d4fb4: b.hs 0xfffffff0270d55e8
+ 0xfffffff0270e5cdc: b.hs 0xfffffff0270e63e4
  0xfffffff0270d4fe0: cmp x20, x8
- 0xfffffff0270d4fe4: b.hs 0xfffffff0270d55e8
+ 0xfffffff0270e5d0c: b.hs 0xfffffff0270e63e4
  0xfffffff0270d5068: mrs x11, DISR_EL1
- 0xfffffff0270d506c: tbnz w11, #0x1f, 0xfffffff0270d5708
+ 0xfffffff0270e5d94: tbnz w11, #0x1f, 0xfffffff0270e6504
  ... (15 changed ops total, truncated)
```
##### `0xfffffff0270c7fcc` → `0xfffffff0270d8cd4` (237 → 237 instrs — refs: 'nvme_instance->allowed_functions', 'call', 'nvme.c')
```diff
  0xfffffff0270c7ff0: ldr x8, [x20, #0x650]
- 0xfffffff0270c7ff4: ldr w9, [x8, #0x14]
+ 0xfffffff0270d8cfc: ldr w9, [x8, #0x1c]
  0xfffffff0270c7ff8: tbz w9, #0x9, 0xfffffff0270c8130
- 0xfffffff0270c7ffc: ldrb w9, [x8, #0x18]
+ 0xfffffff0270d8d04: ldrb w9, [x8, #0x20]
  0xfffffff0270c8028: bfi w10, w19, #4, #28
- 0xfffffff0270c802c: add x8, x8, #0x19
+ 0xfffffff0270d8d34: add x8, x8, #0x21
  0xfffffff0270c8054: mov w10, #0x0
- 0xfffffff0270c8058: add x11, x8, #0x544
+ 0xfffffff0270d8d60: add x11, x8, #0x54c
  0xfffffff0270c807c: b.ne 0xfffffff0270c8318
- 0xfffffff0270c8080: add x11, x9, #0x140
+ 0xfffffff0270d8d88: add x11, x9, #0x148
  0xfffffff0270c8090: str w2, [x11, x21, lsl #2]
- 0xfffffff0270c8094: add x10, x9, #0x130
+ 0xfffffff0270d8d9c: add x10, x9, #0x138
  0xfffffff0270c809c: addpt x24, x10, x21, lsl #7
- 0xfffffff0270c80a0: add x9, x9, #0x120
+ 0xfffffff0270d8da8: add x9, x9, #0x128
  0xfffffff0270c80d0: ldr x8, [x20, #0x650]
- 0xfffffff0270c80d4: add x8, x8, #0x544
+ 0xfffffff0270d8ddc: add x8, x8, #0x54c
  0xfffffff0270c80f8: ldr x10, [x20, #0x650]
- 0xfffffff0270c80fc: add x10, x10, #0x19
+ 0xfffffff0270d8e04: add x10, x10, #0x21
  0xfffffff0270c8150: add x9, x9, #0xe7
- 0xfffffff0270c8154: mov w10, #0x272
+ 0xfffffff0270d8e5c: mov w10, #0x273
  0xfffffff0270c82ac: bl 0xfffffff027104208
- 0xfffffff0270c82b0: add x8, x8, #0x19
+ 0xfffffff0270d8fb8: add x8, x8, #0x21
  0xfffffff0270c82d0: add x11, x11, #0xce8
- 0xfffffff0270c82d4: mov w12, #0x51a
+ 0xfffffff0270d8fdc: mov w12, #0x537
  0xfffffff0270c8314: bl 0xfffffff027104208
- 0xfffffff0270c8318: add x8, x9, #0x544
+ 0xfffffff0270d9020: add x8, x9, #0x54c
  0xfffffff0270c834c: add x10, x10, #0xeb9
- 0xfffffff0270c8350: mov w12, #0x522
+ 0xfffffff0270d9058: mov w12, #0x53f
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270c9ec0` → `0xfffffff0270daa58` (472 → 472 instrs — refs: 'addr', 'nvme_validation.h', 'validate_nvme_page')
```diff
  0xfffffff0270c9ee8: ldr x8, [x21, #0x650]
- 0xfffffff0270c9eec: ldr w9, [x8, #0x14]
+ 0xfffffff0270daa84: ldr w9, [x8, #0x1c]
  0xfffffff0270c9fa4: ldr x8, [x21, #0x650]
- 0xfffffff0270c9fa8: add x8, x8, #0x19
+ 0xfffffff0270dab40: add x8, x8, #0x21
  0xfffffff0270c9fc0: b.ne 0xfffffff0270ca50c
- 0xfffffff0270c9fc4: ldrb w9, [x8, #0x18]
+ 0xfffffff0270dab5c: ldrb w9, [x8, #0x20]
  0xfffffff0270c9fc8: tst w9, #0x1
- 0xfffffff0270c9fcc: mov w9, #0x120
- 0xfffffff0270c9fd0: mov w10, #0x130
+ 0xfffffff0270dab64: mov w9, #0x128
+ 0xfffffff0270dab68: mov w10, #0x138
  0xfffffff0270c9ffc: and w10, w9, #0x1f00
- 0xfffffff0270ca000: add x9, x8, #0x746
+ 0xfffffff0270dab98: add x9, x8, #0x74e
  0xfffffff0270ca004: strh w10, [x9, x22, lsl #1]
- 0xfffffff0270ca008: ldrb w10, [x8, #0xdc2]
+ 0xfffffff0270daba0: ldrb w10, [x8, #0xdca]
  0xfffffff0270ca028: lsl x28, x22, #11
- 0xfffffff0270ca02c: ldr x10, [x8, #0xd60]
+ 0xfffffff0270dabc4: ldr x10, [x8, #0xd68]
  0xfffffff0270ca038: str x27, [sp, #0x58]
- 0xfffffff0270ca03c: ldr x20, [x8, #0xd58]
+ 0xfffffff0270dabd4: ldr x20, [x8, #0xd60]
  0xfffffff0270ca078: b.ne 0xfffffff0270ca570
- 0xfffffff0270ca07c: ldr x10, [x8, #0xd68]
+ 0xfffffff0270dac14: ldr x10, [x8, #0xd70]
  0xfffffff0270ca084: b.lo 0xfffffff0270ca098
- 0xfffffff0270ca088: ldr x8, [x8, #0xd70]
+ 0xfffffff0270dac20: ldr x8, [x8, #0xd78]
  0xfffffff0270ca0e8: ldr x8, [x24, #0x650]
- 0xfffffff0270ca0ec: ldr x9, [x8, #0xd68]
+ 0xfffffff0270dac84: ldr x9, [x8, #0xd70]
  0xfffffff0270ca0f4: b.lo 0xfffffff0270ca108
- 0xfffffff0270ca0f8: ldr x10, [x8, #0xd70]
+ 0xfffffff0270dac90: ldr x10, [x8, #0xd78]
  0xfffffff0270ca130: mov x21, x20
- 0xfffffff0270ca134: add x8, x8, #0x746
+ 0xfffffff0270daccc: add x8, x8, #0x74e
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270ca888` → `0xfffffff0270db428` (626 → 627 instrs — refs: 'NVMe', '/defaults', 'nvme-iboot-sptm-security')
```diff
  0xfffffff0270ca8f4: cmp w0, #0x1
- 0xfffffff0270ca8f8: b.ne 0xfffffff0270cb140
+ 0xfffffff0270db498: b.ne 0xfffffff0270dbce4
  0xfffffff0270ca940: cmp w0, #0x1
- 0xfffffff0270ca944: b.ne 0xfffffff0270cb158
+ 0xfffffff0270db4e4: b.ne 0xfffffff0270dbcfc
  0xfffffff0270ca964: cmp w0, #0x1
- 0xfffffff0270ca968: b.ne 0xfffffff0270cb170
+ 0xfffffff0270db508: b.ne 0xfffffff0270dbd14
  0xfffffff0270ca998: cset w9, eq
- 0xfffffff0270ca99c: strb w9, [x8, #0xd79]
+ 0xfffffff0270db53c: strb w9, [x8, #0xd81]
  0xfffffff0270ca9c8: mov w9, #0x1
- 0xfffffff0270ca9cc: strb w9, [x8, #0xd79]
+ 0xfffffff0270db56c: strb w9, [x8, #0xd81]
  0xfffffff0270ca9d4: mov w9, #0x0
- 0xfffffff0270ca9d8: strb w9, [x8, #0xff1]
+ 0xfffffff0270db578: strb w9, [x8, #0xff9]
  0xfffffff0270caa00: ldr x9, [x23, #0x650]
- 0xfffffff0270caa04: strb w8, [x9, #0x18]
+ 0xfffffff0270db5a4: strb w8, [x9, #0x20]
  0xfffffff0270caa30: mov w9, #0x1
- 0xfffffff0270caa34: strb w9, [x8, #0xd78]
+ 0xfffffff0270db5d4: strb w9, [x8, #0xd80]
  0xfffffff0270caa54: cmp w0, #0x1
- 0xfffffff0270caa58: b.ne 0xfffffff0270cb188
+ 0xfffffff0270db5f8: b.ne 0xfffffff0270dbd2c
  0xfffffff0270caa90: ldr x9, [x23, #0x650]
- 0xfffffff0270caa94: strb w8, [x9, #0xdc2]
+ 0xfffffff0270db634: strb w8, [x9, #0xdca]
  0xfffffff0270caabc: ldr x9, [x23, #0x650]
- 0xfffffff0270caac0: strb w8, [x9, #0xff0]
+ 0xfffffff0270db660: strb w8, [x9, #0xff8]
  0xfffffff0270caae4: cmp w0, #0x1
- 0xfffffff0270caae8: b.ne 0xfffffff0270cb1a0
+ 0xfffffff0270db688: b.ne 0xfffffff0270dbd44
  0xfffffff0270caaf0: cmp w8, #0x3f
- 0xfffffff0270caaf4: b.ls 0xfffffff0270cb1b8
+ 0xfffffff0270db694: b.ls 0xfffffff0270dbd5c
  0xfffffff0270cab04: cmp x8, #0xa
- 0xfffffff0270cab08: b.ls 0xfffffff0270cb1d0
+ 0xfffffff0270db6a8: b.ls 0xfffffff0270dbd74
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270d6904` → `0xfffffff0270e7728` (1059 → 1059 instrs — refs: 'addr', 't8110dart.c', 't8110dart_addr_to_te_phy')
```diff
  0xfffffff0270d6ff4: add x8, x8, #0x7cd
- 0xfffffff0270d6ff8: mov w9, #0x1ac9
+ 0xfffffff0270e7e1c: mov w9, #0x1b16
  0xfffffff0270d7190: add x8, x8, #0x3a0
- 0xfffffff0270d7194: mov w9, #0xfaa
+ 0xfffffff0270e7fb8: mov w9, #0xfbb
  0xfffffff0270d71f0: add x8, x8, #0x3a0
- 0xfffffff0270d71f4: mov w9, #0xf8f
+ 0xfffffff0270e8018: mov w9, #0xfa0
  0xfffffff0270d7230: add x8, x8, #0x3a0
- 0xfffffff0270d7234: mov w9, #0xf94
+ 0xfffffff0270e8058: mov w9, #0xfa5
  0xfffffff0270d7270: add x8, x8, #0x3a0
- 0xfffffff0270d7274: mov w9, #0xf9d
+ 0xfffffff0270e8098: mov w9, #0xfae
  0xfffffff0270d72b0: add x8, x8, #0x3a0
- 0xfffffff0270d72b4: mov w9, #0xfa6
+ 0xfffffff0270e80d8: mov w9, #0xfb7
  0xfffffff0270d7324: add x8, x8, #0x3a0
- 0xfffffff0270d7328: mov w9, #0xff3
+ 0xfffffff0270e814c: mov w9, #0x1004
  0xfffffff0270d7398: add x8, x8, #0x3a0
- 0xfffffff0270d739c: mov w9, #0x101a
+ 0xfffffff0270e81c0: mov w9, #0x102b
  0xfffffff0270d73f8: add x8, x8, #0x3a0
- 0xfffffff0270d73fc: mov w9, #0xfff
+ 0xfffffff0270e8220: mov w9, #0x1010
  0xfffffff0270d7484: add x10, x10, #0x394
- 0xfffffff0270d7488: mov w11, #0x100f
+ 0xfffffff0270e82ac: mov w11, #0x1020
  0xfffffff0270d759c: add x8, x8, #0x3a0
- 0xfffffff0270d75a0: mov w9, #0xf2e
+ 0xfffffff0270e83c4: mov w9, #0xf3f
  0xfffffff0270d7668: add x8, x8, #0x3a8
- 0xfffffff0270d766c: mov w9, #0xf36
+ 0xfffffff0270e8490: mov w9, #0xf47
  0xfffffff0270d76d8: add x8, x8, #0x7cd
- 0xfffffff0270d76dc: mov w9, #0x1ad5
+ 0xfffffff0270e8500: mov w9, #0x1b22
  0xfffffff0270d7730: add x8, x8, #0x3a0
- 0xfffffff0270d7734: mov w9, #0xf52
+ 0xfffffff0270e8558: mov w9, #0xf63
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270d9924` → `0xfffffff0270ea748` (1045 → 1047 instrs — refs: '/chosen', 'debug-enabled', 'dart-clock-protection')
```diff
  0xfffffff0270da254: ldr x19, [x8, #0x658]
- 0xfffffff0270da258: cbz x19, 0xfffffff0270da69c
+ 0xfffffff0270eb07c: cbz x19, 0xfffffff0270eb4c8
  0xfffffff0270da27c: cmp w0, #0x1
- 0xfffffff0270da280: b.ne 0xfffffff0270da6c4
+ 0xfffffff0270eb0a4: b.ne 0xfffffff0270eb4f0
  0xfffffff0270da2b8: cmp w8, #0x3
- 0xfffffff0270da2bc: b.ls 0xfffffff0270da724
+ 0xfffffff0270eb0e0: b.ls 0xfffffff0270eb550
  0xfffffff0270da2fc: cmp w0, #0x1
- 0xfffffff0270da300: b.ne 0xfffffff0270da518
+ 0xfffffff0270eb124: b.ne 0xfffffff0270eb344
  0xfffffff0270da334: ldur w8, [x29, #-0x5c]
- 0xfffffff0270da338: cbz w8, 0xfffffff0270da74c
+ 0xfffffff0270eb15c: cbz w8, 0xfffffff0270eb578
  0xfffffff0270da358: cmp w10, w11
- 0xfffffff0270da35c: b.ne 0xfffffff0270da74c
+ 0xfffffff0270eb180: b.ne 0xfffffff0270eb578
  0xfffffff0270da368: cmp w8, #0x5
- 0xfffffff0270da36c: b.ls 0xfffffff0270da774
+ 0xfffffff0270eb190: b.ls 0xfffffff0270eb5a0
  0xfffffff0270da374: cmp w8, w10
- 0xfffffff0270da378: b.hs 0xfffffff0270da79c
+ 0xfffffff0270eb19c: b.hs 0xfffffff0270eb5c8
  0xfffffff0270da388: ldr x8, [x21, #0x2c8]
- 0xfffffff0270da38c: cbz x8, 0xfffffff0270da820
+ 0xfffffff0270eb1b0: cbz x8, 0xfffffff0270eb64c
  0xfffffff0270da394: cmp x9, #0x4, lsl #12
- 0xfffffff0270da398: b.hi 0xfffffff0270da820
+ 0xfffffff0270eb1bc: b.hi 0xfffffff0270eb64c
  0xfffffff0270da3d8: strb w8, [x9, #0x2e1]
- 0xfffffff0270da3dc: b 0xfffffff0270da518
+ 0xfffffff0270eb200: b 0xfffffff0270eb344
  0xfffffff0270da408: cmp w8, #0x3
- 0xfffffff0270da40c: b.ls 0xfffffff0270da8d4
+ 0xfffffff0270eb230: b.ls 0xfffffff0270eb700
  0xfffffff0270da448: cmp w8, #0x8
- 0xfffffff0270da44c: b.ne 0xfffffff0270da8fc
+ 0xfffffff0270eb270: b.ne 0xfffffff0270eb728
  0xfffffff0270da48c: cmp w0, #0x1
- 0xfffffff0270da490: b.ne 0xfffffff0270da518
+ 0xfffffff0270eb2b4: b.ne 0xfffffff0270eb344
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270da978` → `0xfffffff0270eb7a4` (3351 → 3364 instrs — refs: 'dart-id', 'name', 'dart-sep')
```diff
  0xfffffff0270da9a8: stur x8, [x29, #-0x60]
- 0xfffffff0270da9ac: cbz x1, 0xfffffff0270dd5a0
+ 0xfffffff0270eb7d8: cbz x1, 0xfffffff0270ee3dc
  0xfffffff0270da9e4: cmp w0, #0x1
- 0xfffffff0270da9e8: b.ne 0xfffffff0270dd5bc
+ 0xfffffff0270eb814: b.ne 0xfffffff0270ee3f8
  0xfffffff0270da9f0: cmp w8, #0x4
- 0xfffffff0270da9f4: b.ne 0xfffffff0270dd5e8
+ 0xfffffff0270eb820: b.ne 0xfffffff0270ee424
  0xfffffff0270daa00: cmp w21, #0x100
- 0xfffffff0270daa04: b.hs 0xfffffff0270dd61c
+ 0xfffffff0270eb830: b.hs 0xfffffff0270ee458
  0xfffffff0270daa14: cmn w8, #0x1
- 0xfffffff0270daa18: b.ne 0xfffffff0270dd64c
+ 0xfffffff0270eb844: b.ne 0xfffffff0270ee488
  0xfffffff0270daa38: cmp w0, #0x1
- 0xfffffff0270daa3c: b.ne 0xfffffff0270dd678
+ 0xfffffff0270eb868: b.ne 0xfffffff0270ee4b4
  0xfffffff0270daa58: ldr x9, [x11, #0x2c8]
- 0xfffffff0270daa5c: cbz x9, 0xfffffff0270dd6ac
+ 0xfffffff0270eb888: cbz x9, 0xfffffff0270ee4e8
  0xfffffff0270daa6c: cmp x8, x10
- 0xfffffff0270daa70: b.lo 0xfffffff0270dd6ac
+ 0xfffffff0270eb89c: b.lo 0xfffffff0270ee4e8
  0xfffffff0270dab5c: ldrb w8, [x19, #0xc33]
- 0xfffffff0270dab60: tbnz w8, #0x0, 0xfffffff0270dd958
+ 0xfffffff0270eb98c: tbnz w8, #0x0, 0xfffffff0270ee794
  0xfffffff0270dab98: cmn w0, #0x1
- 0xfffffff0270dab9c: b.eq 0xfffffff0270dd6a4
+ 0xfffffff0270eb9c8: b.eq 0xfffffff0270ee4e0
  0xfffffff0270daba4: cmp w8, #0x4
- 0xfffffff0270daba8: b.ne 0xfffffff0270dd540
+ 0xfffffff0270eb9d4: b.ne 0xfffffff0270ee37c
  0xfffffff0270dac28: ldrb w8, [x19, #0xc1b]
- 0xfffffff0270dac2c: tbnz w8, #0x0, 0xfffffff0270dd9a4
+ 0xfffffff0270eba58: tbnz w8, #0x0, 0xfffffff0270ee7e0
  0xfffffff0270dac98: cmp w8, #0x10
- 0xfffffff0270dac9c: b.ne 0xfffffff0270dd9cc
+ 0xfffffff0270ebac8: b.ne 0xfffffff0270ee808
  0xfffffff0270dad28: cmp w8, #0x4
- 0xfffffff0270dad2c: b.ne 0xfffffff0270dd540
+ 0xfffffff0270ebb58: b.ne 0xfffffff0270ee37c
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270f01b4` → `0xfffffff027101048` (213 → 219 instrs — refs: 'sptm_iommus.c', 'iommu_update_page_refcount', '%s(%s:%d) - fte(%p), fte->type(%s), current_iommu(%u)\n')
```diff
  0xfffffff0270f01c8: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270f01cc: cbz x8, 0xfffffff0270f0394
+ 0xfffffff027101060: cbz x8, 0xfffffff027101240
  0xfffffff0270f01dc: cmp x9, #0x9
- 0xfffffff0270f01e0: b.hs 0xfffffff0270f039c
+ 0xfffffff027101074: b.hs 0xfffffff027101248
  0xfffffff0270f01f8: ldrb w11, [x8]
- 0xfffffff0270f01fc: tbz w11, #0x0, 0xfffffff0270f04ec
+ 0xfffffff027101090: tbz w11, #0x0, 0xfffffff027101398
  0xfffffff0270f020c: mrs x12, S3_6_C15_C8_0
- 0xfffffff0270f0210: cbz x12, 0xfffffff0270f03ac
+ 0xfffffff0271010a4: cbz x12, 0xfffffff027101258
  0xfffffff0270f0220: cmp x13, #0x9
- 0xfffffff0270f0224: b.hs 0xfffffff0270f03b4
+ 0xfffffff0271010b8: b.hs 0xfffffff027101260
  0xfffffff0270f0240: lsr x12, x13, x12
- 0xfffffff0270f0244: tbz w12, #0x0, 0xfffffff0270f03d0
+ 0xfffffff0271010d8: tbz w12, #0x0, 0xfffffff02710127c
  0xfffffff0270f0248: mrs x10, S3_6_C15_C8_0
- 0xfffffff0270f024c: cbz x10, 0xfffffff0270f040c
+ 0xfffffff0271010e0: cbz x10, 0xfffffff0271012b8
  0xfffffff0270f025c: cmp x11, #0x9
- 0xfffffff0270f0260: b.hs 0xfffffff0270f0384
+ 0xfffffff0271010f4: b.hs 0xfffffff027101230
  0xfffffff0270f0270: ldrb w11, [x9, x11]
- 0xfffffff0270f0274: tbz w11, #0x0, 0xfffffff0270f04ec
+ 0xfffffff027101108: tbz w11, #0x0, 0xfffffff027101398
  0xfffffff0270f0288: cmp w10, #0x6
- 0xfffffff0270f028c: b.eq 0xfffffff0270f0374
+ 0xfffffff027101120: b.eq 0xfffffff027101220
  0xfffffff0270f0290: mrs x10, S3_6_C15_C8_0
- 0xfffffff0270f0294: cbz x10, 0xfffffff0270f0414
+ 0xfffffff027101128: cbz x10, 0xfffffff0271012c0
  0xfffffff0270f02a4: cmp x11, #0x9
- 0xfffffff0270f02a8: b.hs 0xfffffff0270f0384
+ 0xfffffff02710113c: b.hs 0xfffffff027101230
  0xfffffff0270f02b8: ldrb w9, [x11]
- 0xfffffff0270f02bc: tbz w9, #0x0, 0xfffffff0270f04ec
+ 0xfffffff027101150: tbz w9, #0x0, 0xfffffff027101398
  0xfffffff0270f02d0: cmp w12, #0x3
- 0xfffffff0270f02d4: b.ne 0xfffffff0270f041c
+ 0xfffffff027101168: b.ne 0xfffffff0271012c8
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270f5eb0` → `0xfffffff027106844` (144 → 145 instrs — refs: '/Library/Caches/com.apple.xbs/E6EECBFA-A35F-4C31-99B3-BA4E76', ' Assertion failed: ', 'IS_PTE_INVALID(table_base[index + i])')
```diff
  0xfffffff0270f5ed4: str x5, [sp, #0x8]
- 0xfffffff0270f5ed8: cbz x0, 0xfffffff0270f60b0
+ 0xfffffff02710686c: cbz x0, 0xfffffff027106a48
  0xfffffff0270f5ee0: tst x4, #0x3fff
- 0xfffffff0270f5ee4: b.ne 0xfffffff0270f60c0
+ 0xfffffff027106878: b.ne 0xfffffff027106a58
  0xfffffff0270f5ee8: ldr x8, [x0, #0x10]
- 0xfffffff0270f5eec: cbnz x8, 0xfffffff0270f60d0
+ 0xfffffff027106880: cbnz x8, 0xfffffff027106a68
  0xfffffff0270f5efc: ldr x27, [x0, x8]
- 0xfffffff0270f5f00: cbz x27, 0xfffffff0270f60e0
+ 0xfffffff027106894: cbz x27, 0xfffffff027106a78
  0xfffffff0270f5f64: cmp x28, #0x3
- 0xfffffff0270f5f68: b.eq 0xfffffff0270f6080
+ 0xfffffff0271068fc: b.eq 0xfffffff027106a18
  0xfffffff0270f5f74: cmp x9, #0x1
- 0xfffffff0270f5f78: b.eq 0xfffffff0270f6090
+ 0xfffffff02710690c: b.eq 0xfffffff027106a28
  0xfffffff0270f5f90: tst x0, #0x3fff
- 0xfffffff0270f5f94: b.ne 0xfffffff0270f60a0
+ 0xfffffff027106928: b.ne 0xfffffff027106a38
  0xfffffff0270f6034: retab
+ 0xfffffff0271069cc: bl 0xfffffff027106a88
  0xfffffff0270f6038: adrp x0, 0xfffffff027016000
- 0xfffffff0270f603c: add x0, x0, #0xc6b
+ 0xfffffff0271069d4: add x0, x0, #0xfe
  0xfffffff0270f6048: bl 0xfffffff0270f6138
- 0xfffffff0270f604c: mov w0, #0x540
+ 0xfffffff0271069e4: mov w0, #0x560
  0xfffffff0270f6084: add x1, x1, #0xcc8
- 0xfffffff0270f6088: mov w0, #0x558
+ 0xfffffff027106a20: mov w0, #0x578
  0xfffffff0270f6094: add x1, x1, #0xce1
- 0xfffffff0270f6098: mov w0, #0x562
+ 0xfffffff027106a30: mov w0, #0x582
  0xfffffff0270f60a4: add x1, x1, #0xd37
- 0xfffffff0270f60a8: mov w0, #0x568
+ 0xfffffff027106a40: mov w0, #0x588
  0xfffffff0270f60b4: add x1, x1, #0xc43
- 0xfffffff0270f60b8: mov w0, #0x509
+ 0xfffffff027106a50: mov w0, #0x529
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270f62e4` → `0xfffffff027106cd0` (1822 → 2240 instrs — refs: 'key-sptm-ctrr', 'key-xnu-ctrr', 'key-exclave-original')
```diff
  0xfffffff0270f6300: add x29, sp, #0x50
- 0xfffffff0270f6304: sub sp, sp, #0x110
+ 0xfffffff027106cf0: sub sp, sp, #0x190
  0xfffffff0270f6314: stur x8, [x29, #-0x60]
- 0xfffffff0270f6318: mrs x27, TPIDRRO_EL0
- 0xfffffff0270f631c: cbz x27, 0xfffffff0270f7c14
+ 0xfffffff027106d04: mrs x22, TPIDRRO_EL0
+ 0xfffffff027106d08: cbz x22, 0xfffffff027108c68
  0xfffffff0270f6320: mov x23, x0
- 0xfffffff0270f6324: ldp x9, x8, [x27, #0x18]
+ 0xfffffff027106d10: ldp x9, x8, [x22, #0x18]
  0xfffffff0270f6364: str w8, [x9, #0x4]
- 0xfffffff0270f6368: ldr x22, [x27, #0x70]
- 0xfffffff0270f636c: mov x0, x22
+ 0xfffffff027106d54: ldr x27, [x22, #0x70]
+ 0xfffffff027106d58: mov x0, x27
  0xfffffff0270f63b0: add x1, x1, #0xff8
- 0xfffffff0270f63b4: add x0, x22, #0x1e4
+ 0xfffffff027106da0: add x0, x27, #0x1e4
  0xfffffff0270f63bc: bl 0xfffffff0270b2160
- 0xfffffff0270f63c0: cbz w0, 0xfffffff0270f7e18
+ 0xfffffff027106dac: cbz w0, 0xfffffff027108e7c
  0xfffffff0270f63c8: add x1, x1, #0xff8
- 0xfffffff0270f63cc: add x0, x22, #0x214
+ 0xfffffff027106db8: add x0, x27, #0x214
  0xfffffff0270f63d4: bl 0xfffffff0270b2160
- 0xfffffff0270f63d8: cbz w0, 0xfffffff0270f7e28
+ 0xfffffff027106dc4: cbz w0, 0xfffffff027108e8c
  0xfffffff0270f63e0: add x1, x1, #0xff8
- 0xfffffff0270f63e4: add x0, x22, #0x244
+ 0xfffffff027106dd0: add x0, x27, #0x244
  0xfffffff0270f63ec: bl 0xfffffff0270b2160
- 0xfffffff0270f63f0: cbz w0, 0xfffffff0270f7e38
+ 0xfffffff027106ddc: cbz w0, 0xfffffff027108e9c
  0xfffffff0270f63f8: add x1, x1, #0xff8
- 0xfffffff0270f63fc: add x0, x22, #0x274
+ 0xfffffff027106de8: add x0, x27, #0x274
  0xfffffff0270f6404: bl 0xfffffff0270b2160
- 0xfffffff0270f6408: cbz w0, 0xfffffff0270f7e48
+ 0xfffffff027106df4: cbz w0, 0xfffffff027108eac
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270f7f5c` → `0xfffffff027108fd0` (244 → 244 instrs — refs: 'result.status == 0', '(src != NULL) && (wkdm_scratch != NULL)', 'compressed_size > 0')
```diff
  0xfffffff0270f81ac: add x1, x1, #0x353
- 0xfffffff0270f81b0: mov w0, #0xb2d
+ 0xfffffff027109224: mov w0, #0xb34
  0xfffffff0270f8254: add x1, x1, #0x20f
- 0xfffffff0270f8258: mov w0, #0xb6b
+ 0xfffffff0271092cc: mov w0, #0xb72
  0xfffffff0270f8264: add x1, x1, #0x237
- 0xfffffff0270f8268: mov w0, #0xb6c
+ 0xfffffff0271092dc: mov w0, #0xb73
  0xfffffff0270f8274: add x1, x1, #0x24b
- 0xfffffff0270f8278: mov w0, #0xb75
+ 0xfffffff0271092ec: mov w0, #0xb7c
  0xfffffff0270f8284: add x1, x1, #0x264
- 0xfffffff0270f8288: mov w0, #0xb79
+ 0xfffffff0271092fc: mov w0, #0xb80
  0xfffffff0270f82a0: add x1, x1, #0x28e
- 0xfffffff0270f82a4: mov w0, #0xb8b
+ 0xfffffff027109318: mov w0, #0xb92
  0xfffffff0270f82b0: add x1, x1, #0x4ae
- 0xfffffff0270f82b4: mov w0, #0x1ce
+ 0xfffffff027109328: mov w0, #0x1ee
  0xfffffff0270f82c0: add x1, x1, #0x4ca
- 0xfffffff0270f82c4: mov w0, #0x1cf
+ 0xfffffff027109338: mov w0, #0x1ef
  0xfffffff0270f82d0: add x1, x1, #0x4e6
- 0xfffffff0270f82d4: mov w0, #0x1d0
+ 0xfffffff027109348: mov w0, #0x1f0
  0xfffffff0270f82e0: add x1, x1, #0x2d4
- 0xfffffff0270f82e4: mov w0, #0xb0c
+ 0xfffffff027109358: mov w0, #0xb13
  0xfffffff0270f82f0: add x1, x1, #0x308
- 0xfffffff0270f82f4: mov w0, #0xb1b
+ 0xfffffff027109368: mov w0, #0xb22
  0xfffffff0270f8300: add x1, x1, #0x32a
- 0xfffffff0270f8304: mov w0, #0xb1c
+ 0xfffffff027109378: mov w0, #0xb23
  0xfffffff0270f8310: add x1, x1, #0x3fe
- 0xfffffff0270f8314: mov w0, #0xb7f
+ 0xfffffff027109388: mov w0, #0xb86
  0xfffffff0270f8320: add x1, x1, #0x9a8
- 0xfffffff0270f8324: mov w0, #0x164
+ 0xfffffff027109398: mov w0, #0x184
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270d8654` → `0xfffffff0270e9478` (700 → 700 instrs — refs: 'target_level', 'level', 'tte->raw')
```diff
  0xfffffff0270d8c20: add x8, x8, #0x1df
- 0xfffffff0270d8c24: mov w9, #0xe2e
+ 0xfffffff0270e9a48: mov w9, #0xe3f
  0xfffffff0270d8cf8: add x8, x8, #0x3a0
- 0xfffffff0270d8cfc: mov w9, #0xdaa
+ 0xfffffff0270e9b20: mov w9, #0xdbb
  0xfffffff0270d8dc0: add x8, x8, #0x3a8
- 0xfffffff0270d8dc4: mov w9, #0xdb2
+ 0xfffffff0270e9be8: mov w9, #0xdc3
  0xfffffff0270d8dd8: add x8, x8, #0x7cd
- 0xfffffff0270d8ddc: mov w9, #0x1ad5
+ 0xfffffff0270e9c00: mov w9, #0x1b22
  0xfffffff0270d8e8c: add x10, x10, #0x3a0
- 0xfffffff0270d8e90: mov w11, #0xdcc
+ 0xfffffff0270e9cb4: mov w11, #0xddd
  0xfffffff0270d8f04: add x10, x10, #0x3a8
- 0xfffffff0270d8f08: mov w11, #0xdd0
+ 0xfffffff0270e9d2c: mov w11, #0xde1
  0xfffffff0270d8f58: add x10, x10, #0x3a0
- 0xfffffff0270d8f5c: mov w11, #0xdd4
+ 0xfffffff0270e9d80: mov w11, #0xde5
  0xfffffff0270d9020: add x8, x8, #0x1df
- 0xfffffff0270d9024: mov w9, #0xdec
+ 0xfffffff0270e9e48: mov w9, #0xdfd
  0xfffffff0270d9050: add x8, x8, #0x7cd
- 0xfffffff0270d9054: mov w9, #0x1ac9
+ 0xfffffff0270e9e78: mov w9, #0x1b16
  0xfffffff0270d90d0: add x8, x8, #0x3a0
- 0xfffffff0270d90d4: mov w9, #0xe14
+ 0xfffffff0270e9ef8: mov w9, #0xe25
  0xfffffff0270d9138: add x8, x8, #0x1ac
- 0xfffffff0270d913c: mov w9, #0xdb6
+ 0xfffffff0270e9f60: mov w9, #0xdc7
```
##### `0xfffffff0270ee064` → `0xfffffff0270feef8` (57 → 57 instrs)
```diff
  0xfffffff0270ee074: ldr x8, [x8, #0x1f8]
- 0xfffffff0270ee078: ldp x10, x9, [x8, #0x140]
+ 0xfffffff0270fef0c: ldp x10, x9, [x8, #0x150]
  0xfffffff0270ee088: b.lo 0xfffffff0270ee100
- 0xfffffff0270ee08c: ldp x10, x9, [x8, #0x150]
+ 0xfffffff0270fef20: ldp x10, x9, [x8, #0x160]
  0xfffffff0270ee09c: b.lo 0xfffffff0270ee100
- 0xfffffff0270ee0a0: ldp x10, x9, [x8, #0x160]
+ 0xfffffff0270fef34: ldp x10, x9, [x8, #0x170]
  0xfffffff0270ee0b0: b.lo 0xfffffff0270ee100
- 0xfffffff0270ee0b4: ldp x10, x9, [x8, #0x170]
+ 0xfffffff0270fef48: ldp x10, x9, [x8, #0x180]
  0xfffffff0270ee0c4: b.lo 0xfffffff0270ee100
- 0xfffffff0270ee0c8: ldr x9, [x8, #0x180]
+ 0xfffffff0270fef5c: ldr x9, [x8, #0x190]
  0xfffffff0270ee0d0: b.lo 0xfffffff0270ee0e4
- 0xfffffff0270ee0d4: ldr x10, [x8, #0x188]
+ 0xfffffff0270fef68: ldr x10, [x8, #0x198]
  0xfffffff0270ee0e0: b.lo 0xfffffff0270ee100
- 0xfffffff0270ee0e4: ldr x9, [x8, #0x190]
+ 0xfffffff0270fef78: ldr x9, [x8, #0x1a0]
  0xfffffff0270ee0ec: b.lo 0xfffffff0270ee10c
- 0xfffffff0270ee0f0: ldr x10, [x8, #0x198]
+ 0xfffffff0270fef84: ldr x10, [x8, #0x1a8]
  0xfffffff0270ee108: ret
- 0xfffffff0270ee10c: ldp x10, x9, [x8, #0x118]
+ 0xfffffff0270fefa0: ldp x10, x9, [x8, #0x128]
  0xfffffff0270ee11c: cset w9, lo
- 0xfffffff0270ee120: ldp x10, x8, [x8, #0x128]
+ 0xfffffff0270fefb4: ldp x10, x8, [x8, #0x138]
```
##### `0xfffffff0270fa858` → `0xfffffff02710bb60` (284 → 284 instrs — refs: 'sptm_last_phys', 'sptm_first_phys', 'user_root_pt')
```diff
  0xfffffff0270faa3c: add x8, x8, #0x15d
- 0xfffffff0270faa40: mov w9, #0x2e4
+ 0xfffffff02710bd48: mov w9, #0x2e3
  0xfffffff0270faa84: stp x8, x9, [sp, #0x20]
- 0xfffffff0270faa88: mov w8, #0x2eb
+ 0xfffffff02710bd90: mov w8, #0x2ea
  0xfffffff0270faabc: add x8, x8, #0x15d
- 0xfffffff0270faac0: mov w9, #0x2fb
+ 0xfffffff02710bdc8: mov w9, #0x2fa
  0xfffffff0270faad0: add x8, x8, #0x15d
- 0xfffffff0270faad4: mov w9, #0x2f3
+ 0xfffffff02710bddc: mov w9, #0x2f2
  0xfffffff0270faae4: add x8, x8, #0x15d
- 0xfffffff0270faae8: mov w9, #0x302
+ 0xfffffff02710bdf0: mov w9, #0x301
  0xfffffff0270fab10: bl 0xfffffff027104208
- 0xfffffff0270fab14: ldr x8, [x8, #0x208]
+ 0xfffffff02710be1c: ldr x8, [x8, #0x218]
  0xfffffff0270fab48: stp x8, x9, [sp, #0x20]
- 0xfffffff0270fab4c: mov w8, #0x311
+ 0xfffffff02710be54: mov w8, #0x310
  0xfffffff0270fab88: add x8, x8, #0x15d
- 0xfffffff0270fab8c: mov w9, #0x316
+ 0xfffffff02710be94: mov w9, #0x315
  0xfffffff0270fac20: add x8, x8, #0x228
- 0xfffffff0270fac24: mov w9, #0x326
+ 0xfffffff02710bf2c: mov w9, #0x325
  0xfffffff0270fac68: stp x0, x8, [sp, #0x18]
- 0xfffffff0270fac6c: mov w8, #0x31f
+ 0xfffffff02710bf74: mov w8, #0x31e
```
</details>

#### Added Functions (3)

| New VA | Instrs | Referenced Strings |
| :--- | ---: | :--- |
| `0xfffffff0270cd3f8` | `38` | `uat_dekker_gate_lock`, `%s: UAT Dekker gate acquisition timed out after %llu ns (spun fo…` |
| `0xfffffff0270d9d70` | `228` | `pio_write_synchronize_serror`, `nvme_instance->allowed_functions`, `call`, `nvme.c`, +14 more |
| `0xfffffff027106a88` | `21` | — |
