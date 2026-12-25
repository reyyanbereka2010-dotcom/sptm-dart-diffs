# SPTM High-Level Diff: 27.2 beta 2 (24B5089g) → 27.2 beta 3 (24B5099f)

| Property | Old | New |
| :--- | :--- | :--- |
| **Binary Name** | `sptm.t8110.release` | `sptm.t8110.release` |
| **UUID** | `587A85F5-DCB9-3852-8154-3CC9AB21943C` | `6696FF80-871D-35FA-B724-57C4D288B223` |
| **File Size** | `1,196,064` B | `1,212,448` B |
| **Semantic Strings** | `2459` | `2472` (+16 / -3) |

## Segment & Section Deltas

| Section | Old Size | New Size | Delta |
| :--- | ---: | ---: | ---: |
| `__TEXT.__cstring` | `0x14f04` (85764) | `0x151be` (86462) | `+698` |
| `__TEXT.__const` | `0xa74` (2676) | `0xa74` (2676) | `0` |
| `__TEXT.__binname` | `0x40` (64) | `0x40` (64) | `0` |
| `__TEXT.__chain_starts` | `0x14` (20) | `0x14` (20) | `0` |
| `__DATA_CONST.__const` | `0x7b00` (31488) | `0x7b00` (31488) | `0` |
| `__LATE_CONST.__late_const` | `0x70840` (460864) | `0x70840` (460864) | `0` |
| `__TEXT_EXEC.__text` | `0x5b79c` (374684) | `0x5c394` (377748) | `+3064` |
| `__TEXT_EXEC.__exc` | `0x2000` (8192) | `0x2000` (8192) | `0` |
| `__LAST.__pinst` | `0xc` (12) | `0xc` (12) | `0` |
| `__DATA.__data` | `0xf` (15) | `0xf` (15) | `0` |
| `__DATA.__auth_ptr` | `0x18` (24) | `0x18` (24) | `0` |
| `__DATA.__bss` | `0x5fa8` (24488) | `0x5fa8` (24488) | `0` |
| `__DATA.__common` | `0xb488` (46216) | `0xb488` (46216) | `0` |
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

- **Functions**: `632` → `634` (`identical=539`, `changed=93`, `added=2`, `removed=0`)

#### Changed Functions

| Old VA | New VA | Instrs (Old → New) | Changed Ops | Referenced Strings |
| :--- | :--- | :---: | ---: | :--- |
| `0xfffffff0270af4d4` | `0xfffffff0270afb68` | `1010 → 1152` | `120` | `UAT Global`, `/arm-io/sgx`, `agx-address-space-mgmt-mode`, `issue-gmmu-tlbis-at-retype`, +46 more |
| `0xfffffff0270abc74` | `0xfffffff0270abc74` | `259 → 364` | `101` | `uat_dekkerlock_lock`, `%s: UAT Dekker lock acquisition timed out after %llu ns (spun fo…`, `uat_dekker_gate_lock`, `%s: UAT Dekker gate acquisition timed out after %llu ns (spun fo…`, +19 more |
| `0xfffffff0270ac614` | `0xfffffff0270ac7b8` | `156 → 262` | `91` | `uat_dekkerlock_lock`, `%s: UAT Dekker lock acquisition timed out after %llu ns (spun fo…`, `uat_dekker_gate_lock`, `%s: UAT Dekker gate acquisition timed out after %llu ns (spun fo…`, +12 more |
| `0xfffffff0270ae534` | `0xfffffff0270aea24` | `191 → 296` | `91` | `uat_dekkerlock_lock`, `%s: UAT Dekker lock acquisition timed out after %llu ns (spun fo…`, `uat_dekker_gate_lock`, `%s: UAT Dekker gate acquisition timed out after %llu ns (spun fo…`, +22 more |
| `0xfffffff0270e56ec` | `0xfffffff0270e5a44` | `306 → 325` | `27` | ` Hibernation Exit Panic: ` |
| `0xfffffff0270e5efc` | `0xfffffff0270e62a4` | `192 → 192` | `26` | `/defaults`, `pmap-io-ranges`, `(addr & SPTM_PAGE_MASK) == 0`, `(len >> SPTM_PAGE_SHIFT) <= UINT32_MAX`, +3 more |
| `0xfffffff0270e8d9c` | `0xfffffff0270e96f8` | `610 → 777` | `25` | `sptm_last_phys`, `sptm_first_phys`, `paddr`, `sptm_validation.h`, +23 more |
| `0xfffffff0270c6afc` | `0xfffffff0270c7460` | `575 → 534` | `19` | `pte->raw`, `cur_dva`, `sid`, `dart_id`, +27 more |
| `0xfffffff0270e3540` | `0xfffffff0270e3e30` | `2132 → 1773` | `19` | `/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5ED78…`, `Could not find device tree in handoff region`, `!(io_range->flags & HIB_PHYS_RANGE_FLAG_PROHIBITED)`, `chosen/memory-map`, +54 more |
| `0xfffffff0270e67b4` | `0xfffffff0270e6bb4` | `1877 → 2219` | `16` | `key-sptm-ctrr`, `key-xnu-ctrr`, `key-exclave-original`, `key-exclave`, +37 more |
| `0xfffffff0270ad5a4` | `0xfffffff0270ad8f0` | `192 → 297` | `15` | `uat_dekkerlock_lock`, `%s: UAT Dekker lock acquisition timed out after %llu ns (spun fo…`, `uat_dekker_gate_lock`, `%s: UAT Dekker gate acquisition timed out after %llu ns (spun fo…`, +14 more |
| `0xfffffff0270c7c18` | `0xfffffff0270c84d8` | `1063 → 1063` | `14` | `addr`, `t8110dart.c`, `t8110dart_addr_to_te_phy`, `%s(%s:%d) - %s(%#llx)\n`, +44 more |
| `0xfffffff0270cab9c` | `0xfffffff0270cb45c` | `941 → 941` | `14` | `/chosen`, `debug-enabled`, `dart-clock-protection`, `dart-ps-wr-dis-entries`, +19 more |
| `0xfffffff0270cba50` | `0xfffffff0270cc310` | `3364 → 3376` | `14` | `dart-id`, `name`, `dart-sep`, `txm-secure-channel-base`, +167 more |
| `0xfffffff0270e636c` | `0xfffffff0270e6714` | `145 → 146` | `14` | `/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5ED78…`, ` Assertion failed: `, `IS_PTE_INVALID(table_base[index + i])`, `level < LEAF_TABLE_LEVEL`, +7 more |
| `0xfffffff0270e8508` | `0xfffffff0270e8e60` | `248 → 248` | `14` | `result.status == 0`, `(src != NULL) && (wkdm_scratch != NULL)`, `compressed_size > 0`, `!is_immutable(dst_paddr)`, +10 more |
| `0xfffffff0270c4760` | `0xfffffff0270c50c4` | `1411 → 1411` | `11` | `state->power_state`, `dart_id`, `t8110dart.c`, `sptm_t8110dart_powerup`, +62 more |
| `0xfffffff0270c995c` | `0xfffffff0270ca21c` | `688 → 688` | `11` | `target_level`, `level`, `tte->raw`, `t8110dart.c`, +24 more |
| `0xfffffff0270c6058` | `0xfffffff0270c69bc` | `681 → 681` | `9` | `t8110dart_read_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `down`, `sptm_t8110dart_disable_clock_protection`, +34 more |
| `0xfffffff0270e5bb4` | `0xfffffff0270e5f58` | `121 → 122` | `9` | `!sptm_add_overflow(count, offset, &total_count)`, `!sptm_add_overflow(page, count, &total_count)`, `!sptm_add_overflow(bitmap->last_page, 1, &total_count)`, `!sptm_add_overflow(next_free_in_bank, bitmap_count, &total_count…`, +6 more |
| `0xfffffff0270c5d6c` | `0xfffffff0270c66d0` | `80 → 80` | `8` | `t8110dart_set_ps_wr_dis`, `/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5ED78…`, `%s: dart %s:%s:%d: Failed to set WR_DIS bit`, `dart_ps_wr_dis_map`, +4 more |
| `0xfffffff0270ab9e0` | `0xfffffff0270ab9e0` | `165 → 165` | `7` | `uat_instance->mode`, `info_type`, `uat_validation.c`, `validate_uat_get_info_type`, +4 more |
| `0xfffffff0270ada40` | `0xfffffff0270adf30` | `409 → 409` | `7` | `*ptep`, `ptep`, `cur_vaddr`, `state_object`, +28 more |
| `0xfffffff0270e61fc` | `0xfffffff0270e65a4` | `92 → 92` | `7` | `(hib_ctx->page_list != NULL) && (hib_ctx->next_free_page != 0)`, `/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5ED78…`, `Invalid bitmap page attempted to be allocated`, `hib_ctx->restore_slide != 0`, +4 more |
| `0xfffffff0270c8cb4` | `0xfffffff0270c9574` | `568 → 568` | `6` | `target_level`, `level`, `ttes[level]->raw`, `t8110dart.c`, +23 more |
| `0xfffffff0270d83f4` | `0xfffffff0270d8ce4` | `3344 → 3344` | `6` | `/`, `/defaults`, `pmap-io-ranges`, `dynamic iboot`, +93 more |
| `0xfffffff0270ad28c` | `0xfffffff0270ad5d8` | `198 → 198` | `5` | `paddr`, `sptm_internal.h`, `enforce_paddr_managed`, `%s(%s:%d) - %s(%#llx)\n`, +15 more |
| `0xfffffff0270c9594` | `0xfffffff0270c9e54` | `242 → 242` | `5` | `t8110dart_verify_sid_config`, `%s: dart %p (%s:%u): DART instance %u: SID_CONFIG[%u] 0x%08x doe…`, `t8110dart_write_dart_reg`, `t8110dart_read_dart_reg`, +17 more |
| `0xfffffff0270e88e8` | `0xfffffff0270e9240` | `86 → 86` | `5` | `cur_page_pos <= max_page_size`, `*next_page_ptr != NULL`, `(serialize != NULL) && (buffer != NULL)`, `size != 0`, +1 more |
| `0xfffffff0270ad8a4` | `0xfffffff0270add94` | `103 → 103` | `4` | `maximum`, `size`, `sptm_validation.h`, `validate_size`, +8 more |
| `0xfffffff0270ae830` | `0xfffffff0270aeec4` | `183 → 183` | `4` | `uat_state_get_root_table_paddr`, `%s: %d is not a valid UAT state object type when getting TTBR%d`, `*ttep`, `ttep`, +15 more |
| `0xfffffff0270c27b0` | `0xfffffff0270c3114` | `281 → 281` | `4` | `t8110dart_verify_sid_shadow_config`, `%s: dart %p (%s:%u): DART instance %u: TTBR[%u] 0x%08x does not …`, `state`, `t8110dart.c`, +18 more |
| `0xfffffff0270c77c4` | `0xfffffff0270c8084` | `241 → 241` | `4` | `t8110dart_invalidate_tlb_by_dva`, `state`, `t8110dart_invalidate_tlb`, `/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5ED78…`, +13 more |
| `0xfffffff0270ac298` | `0xfffffff0270ac43c` | `223 → 223` | `3` | `context_id`, `uat_validation.c`, `validate_uat_context_id`, `%s(%s:%d) - %s(%#llx)\n`, +17 more |
| `0xfffffff0270ac884` | `0xfffffff0270acbd0` | `127 → 127` | `3` | `uuc_segment_walker`, `%s: Invalid cur_seg_offset %zu %zu`, `seg_size`, `segment->num_mappings`, +7 more |
| `0xfffffff0270aca80` | `0xfffffff0270acdcc` | `202 → 202` | `3` | `cpu_page_tsd`, `%s: Type (%s) class of FTE (%p) does not match the type class of…`, `tlbi_info_for_tlbi_asid`, `%s: Provided CTXID %d does not fit in the ASID field`, +3 more |
| `0xfffffff0270ad0c0` | `0xfffffff0270ad40c` | `115 → 115` | `3` | `prev_pte`, `ptep`, `cur_vaddr`, `state_object`, +5 more |
| `0xfffffff0270aeb0c` | `0xfffffff0270af1a0` | `242 → 242` | `3` | `uat_state_get_root_table_paddr`, `ttbr0_refcnt`, `ttbr0_root_table_paddr`, `state_object`, +16 more |
| `0xfffffff0270b76f4` | `0xfffffff0270b8058` | `67 → 67` | `3` | `chosen/hibernation`, `/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5ED78…`, `chosen/hibernation node not found in DT for key`, `key has unexpected size`, +2 more |
| `0xfffffff0270c1708` | `0xfffffff0270c206c` | `157 → 157` | `3` | `t8110dart_write_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `dart_id`, `t8110dart_validation.h`, +11 more |
| `0xfffffff0270c2d04` | `0xfffffff0270c3668` | `252 → 252` | `3` | `t8110dart_write_dart_reg`, `t8110dart_read_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `dart_id`, +15 more |
| `0xfffffff0270c73f8` | `0xfffffff0270c7cb8` | `243 → 243` | `3` | `level`, `tte->raw`, `t8110dart.c`, `t8110dart_walk_tables`, +7 more |
| `0xfffffff0270cf0b0` | `0xfffffff0270cf9a0` | `720 → 720` | `3` | `apf-bypass`, `%s-%d`, `vm-base`, `vm-size`, +33 more |
| `0xfffffff0270e307c` | `0xfffffff0270e396c` | `23 → 23` | `3` | — |
| `0xfffffff0270ace00` | `0xfffffff0270ad14c` | `176 → 176` | `2` | `uat_state_get_root_table_paddr`, `%s: %d is not a valid UAT state object type when getting TTBR%d`, `uat_get_table_ttep`, `%s: Found an unmanaged page table which should not be possible; …`, +11 more |
| `0xfffffff0270b83b0` | `0xfffffff0270b8d14` | `378 → 378` | `2` | `/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5ED78…`, `key is all-zero`, `key not found in DT`, `/Library/Caches/com.apple.xbs/D00A7475-8825-468B-815B-6D2B663EB9…` |
| `0xfffffff0270c13b8` | `0xfffffff0270c1d1c` | `147 → 147` | `2` | `t8110dart_read_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `state`, `t8110dart_poll`, +6 more |
| `0xfffffff0270c1668` | `0xfffffff0270c1fcc` | `40 → 40` | `2` | `state`, `t8110dart_write_dart_reg`, `/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5ED78…`, `%s: dart %s:%s:%d: %s == NULL`, +2 more |
| `0xfffffff0270c197c` | `0xfffffff0270c22e0` | `134 → 134` | `2` | `dart_id`, `t8110dart_validation.h`, `validate_t8110dart_dart_id`, `%s(%s:%d) - %s(%#llx)\n`, +6 more |
| `0xfffffff0270c2c4c` | `0xfffffff0270c35b0` | `17 → 17` | `2` | `state`, `t8110dart_sid_is_valid`, `/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5ED78…`, `%s: dart %s:%s:%d: %s == NULL`, +1 more |
| `0xfffffff0270c2cc0` | `0xfffffff0270c3624` | `17 → 17` | `2` | `state`, `t8110dart_sid_is_valid_apf_remap`, `/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5ED78…`, `%s: dart %s:%s:%d: %s == NULL`, +1 more |
| `0xfffffff0270c30f4` | `0xfffffff0270c3a58` | `1225 → 1225` | `2` | `t8110dart_init_instance`, `%s: dart %p (%s:%u): DART instance %u uses dual-vc-llt-workaroun…`, `%s: dart %p (%s:%u): DART instance %u: APF slice %u uses invalid…`, `%s: dart %p (%s:%u): DART instance %u: Invalid APF slice %u rang…`, +54 more |
| `0xfffffff0270c4530` | `0xfffffff0270c4e94` | `71 → 71` | `2` | `state`, `t8110dart_verify_bypass`, `/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5ED78…`, `%s: dart %s:%s:%d: %s == NULL`, +4 more |
| `0xfffffff0270c464c` | `0xfffffff0270c4fb0` | `69 → 69` | `2` | `state`, `t8110dart_read_dapf_reg`, `/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5ED78…`, `%s: dart %s:%s:%d: %s == NULL`, +5 more |
| `0xfffffff0270c5eac` | `0xfffffff0270c6810` | `53 → 53` | `2` | `state`, `t8110dart_write_dapf_reg`, `/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5ED78…`, `%s: dart %s:%s:%d: %s == NULL`, +3 more |
| `0xfffffff0270c5f80` | `0xfffffff0270c68e4` | `54 → 54` | `2` | `state`, `t8110dart_read_dart_reg`, `/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5ED78…`, `%s: dart %s:%s:%d: %s == NULL`, +4 more |
| `0xfffffff0270ceee0` | `0xfffffff0270cf7d0` | `41 → 41` | `2` | `state`, `dart_assert_prop_size`, `/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5ED78…`, `%s: dart %s:%s:%d: %s == NULL`, +3 more |
| `0xfffffff0270e5690` | `0xfffffff0270e59e4` | `23 → 24` | `2` | `/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5ED78…`, ` Assertion failed: `, `/Library/Caches/com.apple.xbs/D00A7475-8825-468B-815B-6D2B663EB9…` |
| `0xfffffff0270e5d98` | `0xfffffff0270e6140` | `89 → 89` | `2` | `!((uint64_t)sptm_hib_unaligned_read_uint32(&range->flags) & (uin…`, `dt != NULL` |
| `0xfffffff0270ac080` | `0xfffffff0270ac224` | `110 → 110` | `1` | `generate_rtlbi_param`, `%s: expected %#llx <= npages <= %#llx but got npages=%#llx`, `issue_tlbi_by_addr`, `%s: Attempted a TLB flush on a TTBR%d address but UAT state obje…` |
| … | … | … | … | _33 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 93)</i></summary>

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
+ 0xfffffff0270afe2c: bl 0xfffffff0270d4700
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
+ 0xfffffff0270abed4: bl 0xfffffff0270f40e0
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
+ 0xfffffff0270ac998: bl 0xfffffff0270f40e0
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
+ 0xfffffff0270aec20: bl 0xfffffff0270f40e0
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
##### `0xfffffff0270e56ec` → `0xfffffff0270e5a44` (306 → 325 instrs — refs: ' Hibernation Exit Panic: ')
```diff
  0xfffffff0270e56ec: pacibsp
- 0xfffffff0270e56f0: stp x29, x30, [sp, #-0x10]!
- 0xfffffff0270e56f4: mov x29, sp
+ 0xfffffff0270e5a48: stp x24, x23, [sp, #-0x40]!
+ 0xfffffff0270e5a4c: stp x22, x21, [sp, #0x10]
+ 0xfffffff0270e5a50: stp x20, x19, [sp, #0x20]
+ 0xfffffff0270e5a54: stp x29, x30, [sp, #0x30]
+ 0xfffffff0270e5a58: add x29, sp, #0x30
+ 0xfffffff0270e5a5c: mov x19, x4
+ 0xfffffff0270e5a60: mov x20, x3
+ 0xfffffff0270e5a64: mov x21, x2
+ 0xfffffff0270e5a68: mov x22, x1
+ 0xfffffff0270e5a6c: mov x23, x0
+ 0xfffffff0270e5a70: mrs x24, TPIDRRO_EL0
+ 0xfffffff0270e5a74: cbz x24, 0xfffffff0270e5aa4
+ 0xfffffff0270e5a78: add x1, x24, #0x728
+ 0xfffffff0270e5a7c: mov w0, #0x30
+ 0xfffffff0270e5a80: bl 0xfffffff0270ab8b4
+ 0xfffffff0270e5a84: add x1, x24, #0x758
+ 0xfffffff0270e5a88: mov w0, #0x30
+ 0xfffffff0270e5a8c: bl 0xfffffff0270ab8b4
+ 0xfffffff0270e5a90: add x1, x24, #0x788
+ 0xfffffff0270e5a94: mov w0, #0x20
+ 0xfffffff0270e5a98: bl 0xfffffff0270ab8b4
  0xfffffff0270e56f8: b 0xfffffff0270e5700
- 0xfffffff0270e56fc: add x0, x0, #0x1
- 0xfffffff0270e5700: ldrb w8, [x0]
+ 0xfffffff0270e5aa0: add x23, x23, #0x1
+ 0xfffffff0270e5aa4: ldrb w8, [x23]
  0xfffffff0270e5764: str w8, [x9, #0x4]
- 0xfffffff0270e5768: sxtw x8, w1
+ 0xfffffff0270e5b0c: sxtw x8, w22
  0xfffffff0270e5850: b 0xfffffff0270e5814
- 0xfffffff0270e5854: add x2, x2, #0x1
- 0xfffffff0270e5858: ldrb w8, [x2]
+ 0xfffffff0270e5bf8: add x21, x21, #0x1
+ 0xfffffff0270e5bfc: ldrb w8, [x21]
  0xfffffff0270e5998: b.eq 0xfffffff0270e5a00
- 0xfffffff0270e599c: lsr x10, x3, x8
+ 0xfffffff0270e5d40: lsr x10, x20, x8
  ... (27 changed ops total, truncated)
```
##### `0xfffffff0270e5efc` → `0xfffffff0270e62a4` (192 → 192 instrs — refs: '/defaults', 'pmap-io-ranges', '(addr & SPTM_PAGE_MASK) == 0')
```diff
  0xfffffff0270e61a0: add x1, x1, #0xbf8
+ 0xfffffff0270e654c: mov w0, #0x2b0
+ 0xfffffff0270e6550: bl 0xfffffff0270e59e4
+ 0xfffffff0270e6554: adrp x1, 0xfffffff027016000
+ 0xfffffff0270e6558: add x1, x1, #0xecf
+ 0xfffffff0270e655c: mov w0, #0x2ba
+ 0xfffffff0270e6560: bl 0xfffffff0270e59e4
+ 0xfffffff0270e6564: adrp x1, 0xfffffff027016000
+ 0xfffffff0270e6568: add x1, x1, #0xef6
+ 0xfffffff0270e656c: mov w0, #0x2cd
+ 0xfffffff0270e6570: bl 0xfffffff0270e59e4
+ 0xfffffff0270e6574: adrp x1, 0xfffffff027016000
+ 0xfffffff0270e6578: add x1, x1, #0xe85
  0xfffffff0270e61ac: adrp x1, 0xfffffff027016000
- 0xfffffff0270e61b0: add x1, x1, #0xc15
- 0xfffffff0270e61b4: mov w0, #0x29a
- 0xfffffff0270e61b8: bl 0xfffffff0270e5690
- 0xfffffff0270e61bc: adrp x1, 0xfffffff027016000
- 0xfffffff0270e61c0: add x1, x1, #0xc3c
- 0xfffffff0270e61c4: mov w0, #0x2ad
- 0xfffffff0270e61c8: bl 0xfffffff0270e5690
- 0xfffffff0270e61cc: adrp x1, 0xfffffff027016000
  0xfffffff0270e61d0: add x1, x1, #0xbcb
- 0xfffffff0270e61d4: mov w0, #0x270
- 0xfffffff0270e61d8: bl 0xfffffff0270e5690
- 0xfffffff0270e61dc: adrp x1, 0xfffffff027016000
- 0xfffffff0270e61e0: add x1, x1, #0xbcb
- 0xfffffff0270e61e4: mov w0, #0x275
+ 0xfffffff0270e658c: mov w0, #0x295
  0xfffffff0270e61f0: add x1, x1, #0xbea
- 0xfffffff0270e61f4: mov w0, #0x27b
+ 0xfffffff0270e659c: mov w0, #0x29b
```
##### `0xfffffff0270e8d9c` → `0xfffffff0270e96f8` (610 → 777 instrs — refs: 'sptm_last_phys', 'sptm_first_phys', 'paddr')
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
+ 0xfffffff0270e96fc: sub sp, sp, #0xd0
+ 0xfffffff0270e9700: stp x28, x27, [sp, #0x70]
+ 0xfffffff0270e9704: stp x26, x25, [sp, #0x80]
+ 0xfffffff0270e9708: stp x24, x23, [sp, #0x90]
+ 0xfffffff0270e970c: stp x22, x21, [sp, #0xa0]
+ 0xfffffff0270e9710: stp x20, x19, [sp, #0xb0]
+ 0xfffffff0270e9714: stp x29, x30, [sp, #0xc0]
+ 0xfffffff0270e9718: add x29, sp, #0xc0
  0xfffffff0270e8dc0: mov x19, x0
- 0xfffffff0270e8dc4: adrp x24, 0xfffffff027092000
- 0xfffffff0270e8dc8: ldr x9, [x24, #0x1c8]
+ 0xfffffff0270e9720: adrp x12, 0xfffffff027092000
+ 0xfffffff0270e9724: ldr x9, [x12, #0x1c8]
  0xfffffff0270e8e18: str x10, [x9, #0x1640]
- 0xfffffff0270e8e1c: ldr x9, [x24, #0x1c8]
+ 0xfffffff0270e9778: ldr x9, [x12, #0x1c8]
  0xfffffff0270e8ea0: cmp w8, w10
- 0xfffffff0270e8ea4: b.ne 0xfffffff0270e9450
+ 0xfffffff0270e9800: b.ne 0xfffffff0270e9db0
  0xfffffff0270e8ed8: b.eq 0xfffffff0270e8ee0
- 0xfffffff0270e8edc: tbnz w10, #0x0, 0xfffffff0270e9504
+ 0xfffffff0270e9838: tbnz w10, #0x0, 0xfffffff0270e9e68
  0xfffffff0270e8ef4: mov x10, x28
- 0xfffffff0270e8ef8: b.ne 0xfffffff0270e9508
+ 0xfffffff0270e9854: b.ne 0xfffffff0270e9e6c
  0xfffffff0270e8f40: ldrh w10, [x20]
- 0xfffffff0270e8f44: cbz w10, 0xfffffff0270e94cc
+ 0xfffffff0270e98a0: cbz w10, 0xfffffff0270e9e30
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
+ 0xfffffff0270e98ec: adrp x24, 0xfffffff027092000
+ 0xfffffff0270e98f0: ldr x8, [x24, #0x1b8]
+ 0xfffffff0270e98f4: cbz x8, 0xfffffff0270e9944
+ 0xfffffff0270e98f8: ldrb w9, [x8, #0x80]
+ 0xfffffff0270e98fc: tbz w9, #0x0, 0xfffffff0270e9944
+ 0xfffffff0270e9900: and x9, x23, #0xff
+ 0xfffffff0270e9904: add x9, x9, w23, uxtb #3
+ 0xfffffff0270e9908: add x9, x27, x9, lsl #4
+ 0xfffffff0270e990c: ldrb w9, [x9, #0x1]
+ 0xfffffff0270e9910: cmp w9, #0x3
  ... (25 changed ops total, truncated)
```
##### `0xfffffff0270c6afc` → `0xfffffff0270c7460` (575 → 534 instrs — refs: 'pte->raw', 'cur_dva', 'sid')
```diff
  0xfffffff0270c6afc: pacibsp
- 0xfffffff0270c6b00: sub sp, sp, #0x120
- 0xfffffff0270c6b04: stp x28, x27, [sp, #0xc0]
- 0xfffffff0270c6b08: stp x26, x25, [sp, #0xd0]
- 0xfffffff0270c6b0c: stp x24, x23, [sp, #0xe0]
- 0xfffffff0270c6b10: stp x22, x21, [sp, #0xf0]
- 0xfffffff0270c6b14: stp x20, x19, [sp, #0x100]
- 0xfffffff0270c6b18: stp x29, x30, [sp, #0x110]
- 0xfffffff0270c6b1c: add x29, sp, #0x110
- 0xfffffff0270c6b20: and x20, x0, #0xff
+ 0xfffffff0270c7464: sub sp, sp, #0x110
+ 0xfffffff0270c7468: stp x28, x27, [sp, #0xb0]
+ 0xfffffff0270c746c: stp x26, x25, [sp, #0xc0]
+ 0xfffffff0270c7470: stp x24, x23, [sp, #0xd0]
+ 0xfffffff0270c7474: stp x22, x21, [sp, #0xe0]
+ 0xfffffff0270c7478: stp x20, x19, [sp, #0xf0]
+ 0xfffffff0270c747c: stp x29, x30, [sp, #0x100]
+ 0xfffffff0270c7480: add x29, sp, #0x100
+ 0xfffffff0270c7484: and x24, x0, #0xff
  0xfffffff0270c6b28: add x8, x8, #0x910
- 0xfffffff0270c6b2c: ldrh w0, [x8, x20, lsl #1]
+ 0xfffffff0270c7490: ldrh w0, [x8, x24, lsl #1]
  0xfffffff0270c6b34: cmp w0, w8
- 0xfffffff0270c6b38: b.eq 0xfffffff0270c7074
- 0xfffffff0270c6b3c: mov x27, x4
+ 0xfffffff0270c749c: b.eq 0xfffffff0270c7934
+ 0xfffffff0270c74a0: mov x28, x4
  0xfffffff0270c6b44: mov x19, x2
- 0xfffffff0270c6b48: mov x21, x1
+ 0xfffffff0270c74ac: mov x26, x1
  0xfffffff0270c6b4c: bl 0xfffffff0270df924
- 0xfffffff0270c6b50: ldr x24, [x0, #0x10]
- 0xfffffff0270c6b54: ldrb w8, [x24, #0xbf8]
- 0xfffffff0270c6b58: cbz w8, 0xfffffff0270c70a8
- 0xfffffff0270c6b5c: ldrb w8, [x24, #0xc0a]
+ 0xfffffff0270c74b4: ldr x27, [x0, #0x10]
+ 0xfffffff0270c74b8: ldrb w8, [x27, #0xbf8]
+ 0xfffffff0270c74bc: cbz w8, 0xfffffff0270c7968
+ 0xfffffff0270c74c0: ldrb w8, [x27, #0xc0a]
  0xfffffff0270c6b88: csel x8, x16, x8, ne
- 0xfffffff0270c6b8c: and w1, w21, #0xff
- 0xfffffff0270c6b90: mov x0, x24
+ 0xfffffff0270c74f0: and w1, w26, #0xff
+ 0xfffffff0270c74f4: mov x0, x27
  ... (19 changed ops total, truncated)
```
##### `0xfffffff0270e3540` → `0xfffffff0270e3e30` (2132 → 1773 instrs — refs: '/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5', 'Could not find device tree in handoff region', '!(io_range->flags & HIB_PHYS_RANGE_FLAG_PROHIBITED)')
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
+ 0xfffffff0270e3e34: sub sp, sp, #0x1d0
+ 0xfffffff0270e3e38: stp x28, x27, [sp, #0x170]
+ 0xfffffff0270e3e3c: stp x26, x25, [sp, #0x180]
+ 0xfffffff0270e3e40: stp x24, x23, [sp, #0x190]
+ 0xfffffff0270e3e44: stp x22, x21, [sp, #0x1a0]
+ 0xfffffff0270e3e48: stp x20, x19, [sp, #0x1b0]
+ 0xfffffff0270e3e4c: stp x29, x30, [sp, #0x1c0]
+ 0xfffffff0270e3e50: add x29, sp, #0x1c0
+ 0xfffffff0270e3e54: ubfiz x20, x0, #14, #32
+ 0xfffffff0270e3e58: ldr w8, [x20, #0x64c]
+ 0xfffffff0270e3e5c: ldr w9, [x20, #0x20]
  0xfffffff0270e3570: lsl w9, w9, #14
- 0xfffffff0270e3574: add x8, x8, x19
+ 0xfffffff0270e3e64: add x8, x8, x20
  0xfffffff0270e357c: add x22, x8, #0x650
- 0xfffffff0270e3580: ldr w9, [x19, #0x88]
- 0xfffffff0270e3584: ldr w8, [x19, #0x30]
- 0xfffffff0270e3588: ldr x3, [x19, #0x8]
+ 0xfffffff0270e3e70: ldr w9, [x20, #0x88]
+ 0xfffffff0270e3e74: ldr w8, [x20, #0x30]
+ 0xfffffff0270e3e78: ldr x3, [x20, #0x8]
  0xfffffff0270e358c: add x21, x22, x9
- 0xfffffff0270e3590: sub x9, x21, x19
+ 0xfffffff0270e3e80: sub x9, x21, x20
  0xfffffff0270e3598: cmp x3, x9
- 0xfffffff0270e359c: b.ls 0xfffffff0270e5404
- 0xfffffff0270e35a0: adds x9, x19, x3
- 0xfffffff0270e35a4: b.hs 0xfffffff0270e53d8
+ 0xfffffff0270e3e8c: b.ls 0xfffffff0270e5758
+ 0xfffffff0270e3e90: adds x9, x20, x3
+ 0xfffffff0270e3e94: b.hs 0xfffffff0270e572c
  ... (19 changed ops total, truncated)
```
##### `0xfffffff0270e67b4` → `0xfffffff0270e6bb4` (1877 → 2219 instrs — refs: 'key-sptm-ctrr', 'key-xnu-ctrr', 'key-exclave-original')
```diff
  0xfffffff0270e67d0: add x29, sp, #0x50
- 0xfffffff0270e67d4: sub sp, sp, #0x110
+ 0xfffffff0270e6bd4: sub sp, sp, #0x190
+ 0xfffffff0270e6bd8: mov x19, sp
  0xfffffff0270e67e4: stur x8, [x29, #-0x60]
- 0xfffffff0270e67e8: mrs x26, TPIDRRO_EL0
- 0xfffffff0270e67ec: cbz x26, 0xfffffff0270e81a8
- 0xfffffff0270e67f0: mov x22, x0
- 0xfffffff0270e67f4: ldp x9, x8, [x26, #0x18]
+ 0xfffffff0270e6bec: mrs x20, TPIDRRO_EL0
+ 0xfffffff0270e6bf0: cbz x20, 0xfffffff0270e8adc
+ 0xfffffff0270e6bf4: mov x23, x0
+ 0xfffffff0270e6bf8: ldp x9, x8, [x20, #0x18]
  0xfffffff0270e6834: str w8, [x9, #0x4]
- 0xfffffff0270e6838: ldr x19, [x26, #0x70]
- 0xfffffff0270e683c: mov x0, x19
- 0xfffffff0270e6840: mov x1, x22
+ 0xfffffff0270e6c3c: ldr x27, [x20, #0x70]
+ 0xfffffff0270e6c40: mov x0, x27
+ 0xfffffff0270e6c44: mov x1, x23
  0xfffffff0270e6880: add x1, x1, #0xfc8
- 0xfffffff0270e6884: add x0, x19, #0x1e4
+ 0xfffffff0270e6c88: add x0, x27, #0x1e4
  0xfffffff0270e688c: bl 0xfffffff0270a67c4
- 0xfffffff0270e6890: cbz w0, 0xfffffff0270e83ac
+ 0xfffffff0270e6c94: cbz w0, 0xfffffff0270e8cf0
  0xfffffff0270e6898: add x1, x1, #0xfc8
- 0xfffffff0270e689c: add x0, x19, #0x214
+ 0xfffffff0270e6ca0: add x0, x27, #0x214
  0xfffffff0270e68a4: bl 0xfffffff0270a67c4
- 0xfffffff0270e68a8: cbz w0, 0xfffffff0270e83bc
+ 0xfffffff0270e6cac: cbz w0, 0xfffffff0270e8d00
  0xfffffff0270e68b0: add x1, x1, #0xfc8
- 0xfffffff0270e68b4: add x0, x19, #0x244
+ 0xfffffff0270e6cb8: add x0, x27, #0x244
  0xfffffff0270e68bc: bl 0xfffffff0270a67c4
- 0xfffffff0270e68c0: cbz w0, 0xfffffff0270e83cc
+ 0xfffffff0270e6cc4: cbz w0, 0xfffffff0270e8d10
  0xfffffff0270e68c8: add x1, x1, #0xfc8
- 0xfffffff0270e68cc: add x0, x19, #0x274
+ 0xfffffff0270e6cd0: add x0, x27, #0x274
  ... (16 changed ops total, truncated)
```
##### `0xfffffff0270ad5a4` → `0xfffffff0270ad8f0` (192 → 297 instrs — refs: 'uat_dekkerlock_lock', '%s: UAT Dekker lock acquisition timed out after %llu ns (spu', 'uat_dekker_gate_lock')
```diff
  0xfffffff0270ad5d0: bl 0xfffffff0270be6a8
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
##### `0xfffffff0270c7c18` → `0xfffffff0270c84d8` (1063 → 1063 instrs — refs: 'addr', 't8110dart.c', 't8110dart_addr_to_te_phy')
```diff
  0xfffffff0270c8318: add x8, x8, #0x2e8
- 0xfffffff0270c831c: mov w9, #0x1b03
+ 0xfffffff0270c8bdc: mov w9, #0x1b16
  0xfffffff0270c84b4: add x8, x8, #0xf2b
- 0xfffffff0270c84b8: mov w9, #0xfb1
+ 0xfffffff0270c8d78: mov w9, #0xfbb
  0xfffffff0270c8514: add x8, x8, #0xf2b
- 0xfffffff0270c8518: mov w9, #0xf96
+ 0xfffffff0270c8dd8: mov w9, #0xfa0
  0xfffffff0270c8554: add x8, x8, #0xf2b
- 0xfffffff0270c8558: mov w9, #0xf9b
+ 0xfffffff0270c8e18: mov w9, #0xfa5
  0xfffffff0270c8594: add x8, x8, #0xf2b
- 0xfffffff0270c8598: mov w9, #0xfa4
+ 0xfffffff0270c8e58: mov w9, #0xfae
  0xfffffff0270c85d4: add x8, x8, #0xf2b
- 0xfffffff0270c85d8: mov w9, #0xfad
+ 0xfffffff0270c8e98: mov w9, #0xfb7
  0xfffffff0270c8648: add x8, x8, #0xf2b
- 0xfffffff0270c864c: mov w9, #0xffa
+ 0xfffffff0270c8f0c: mov w9, #0x1004
  0xfffffff0270c86bc: add x8, x8, #0xf2b
- 0xfffffff0270c86c0: mov w9, #0x1021
+ 0xfffffff0270c8f80: mov w9, #0x102b
  0xfffffff0270c871c: add x8, x8, #0xf2b
- 0xfffffff0270c8720: mov w9, #0x1006
+ 0xfffffff0270c8fe0: mov w9, #0x1010
  0xfffffff0270c87a8: add x10, x10, #0xf1f
- 0xfffffff0270c87ac: mov w11, #0x1016
+ 0xfffffff0270c906c: mov w11, #0x1020
  0xfffffff0270c88c0: add x8, x8, #0xf2b
- 0xfffffff0270c88c4: mov w9, #0xf35
+ 0xfffffff0270c9184: mov w9, #0xf3f
  0xfffffff0270c898c: add x8, x8, #0xf33
- 0xfffffff0270c8990: mov w9, #0xf3d
+ 0xfffffff0270c9250: mov w9, #0xf47
  0xfffffff0270c89fc: add x8, x8, #0x2e8
- 0xfffffff0270c8a00: mov w9, #0x1b0f
+ 0xfffffff0270c92c0: mov w9, #0x1b22
  0xfffffff0270c8a54: add x8, x8, #0xf2b
- 0xfffffff0270c8a58: mov w9, #0xf59
+ 0xfffffff0270c9318: mov w9, #0xf63
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270cab9c` → `0xfffffff0270cb45c` (941 → 941 instrs — refs: '/chosen', 'debug-enabled', 'dart-clock-protection')
```diff
  0xfffffff0270cb87c: retab
- 0xfffffff0270cb880: mov w8, #0xb19
+ 0xfffffff0270cc140: mov w8, #0xb23
  0xfffffff0270cb88c: adrp x10, 0xfffffff02700a000
- 0xfffffff0270cb890: add x10, x10, #0xe6b
+ 0xfffffff0270cc150: add x10, x10, #0x91
  0xfffffff0270cb8a8: stp x0, x20, [sp, #0x20]
- 0xfffffff0270cb8ac: mov w8, #0xb1e
+ 0xfffffff0270cc16c: mov w8, #0xb28
  0xfffffff0270cb8b4: stp x0, x21, [sp, #0x20]
- 0xfffffff0270cb8b8: mov w8, #0xb76
+ 0xfffffff0270cc178: mov w8, #0xb80
  0xfffffff0270cb8c4: adrp x10, 0xfffffff02700a000
- 0xfffffff0270cb8c8: add x10, x10, #0xe6b
+ 0xfffffff0270cc188: add x10, x10, #0x91
  0xfffffff0270cb8dc: bl 0xfffffff0270f34e8
- 0xfffffff0270cb8e0: mov w8, #0xb25
+ 0xfffffff0270cc1a0: mov w8, #0xb2f
  0xfffffff0270cb8ec: adrp x10, 0xfffffff02700a000
- 0xfffffff0270cb8f0: add x10, x10, #0xe6b
+ 0xfffffff0270cc1b0: add x10, x10, #0x91
  0xfffffff0270cb904: bl 0xfffffff0270f34e8
- 0xfffffff0270cb908: mov w8, #0xb38
+ 0xfffffff0270cc1c8: mov w8, #0xb42
  0xfffffff0270cb914: adrp x10, 0xfffffff02700a000
- 0xfffffff0270cb918: add x10, x10, #0xe6b
+ 0xfffffff0270cc1d8: add x10, x10, #0x91
  0xfffffff0270cb93c: adrp x10, 0xfffffff02700a000
- 0xfffffff0270cb940: add x10, x10, #0xe6b
+ 0xfffffff0270cc200: add x10, x10, #0x91
  0xfffffff0270cb96c: adrp x10, 0xfffffff02700a000
- 0xfffffff0270cb970: add x10, x10, #0xe6b
+ 0xfffffff0270cc230: add x10, x10, #0x91
  0xfffffff0270cb9a8: b 0xfffffff0270cb620
- 0xfffffff0270cb9ac: mov w8, #0xb48
+ 0xfffffff0270cc26c: mov w8, #0xb52
  0xfffffff0270cb9b8: adrp x10, 0xfffffff02700a000
- 0xfffffff0270cb9bc: add x10, x10, #0xe6b
+ 0xfffffff0270cc27c: add x10, x10, #0x91
  0xfffffff0270cb9d0: bl 0xfffffff0270f34e8
- 0xfffffff0270cb9d4: mov w8, #0xb50
+ 0xfffffff0270cc294: mov w8, #0xb5a
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270cba50` → `0xfffffff0270cc310` (3364 → 3376 instrs — refs: 'dart-id', 'name', 'dart-sep')
```diff
  0xfffffff0270cba80: stur x8, [x29, #-0x60]
- 0xfffffff0270cba84: cbz x1, 0xfffffff0270ce6b0
+ 0xfffffff0270cc344: cbz x1, 0xfffffff0270cef7c
  0xfffffff0270cbabc: cmp w0, #0x1
- 0xfffffff0270cbac0: b.ne 0xfffffff0270ce6cc
+ 0xfffffff0270cc380: b.ne 0xfffffff0270cef98
  0xfffffff0270cbac8: cmp w8, #0x4
- 0xfffffff0270cbacc: b.ne 0xfffffff0270ce6f8
+ 0xfffffff0270cc38c: b.ne 0xfffffff0270cefc4
  0xfffffff0270cbad8: cmp w21, #0x100
- 0xfffffff0270cbadc: b.hs 0xfffffff0270ce72c
+ 0xfffffff0270cc39c: b.hs 0xfffffff0270ceff8
  0xfffffff0270cbaec: cmn w8, #0x1
- 0xfffffff0270cbaf0: b.ne 0xfffffff0270ce75c
+ 0xfffffff0270cc3b0: b.ne 0xfffffff0270cf028
  0xfffffff0270cbb10: cmp w0, #0x1
- 0xfffffff0270cbb14: b.ne 0xfffffff0270ce788
+ 0xfffffff0270cc3d4: b.ne 0xfffffff0270cf054
  0xfffffff0270cbb30: ldr x9, [x11, #0x1e8]
- 0xfffffff0270cbb34: cbz x9, 0xfffffff0270ce7bc
+ 0xfffffff0270cc3f4: cbz x9, 0xfffffff0270cf088
  0xfffffff0270cbb44: cmp x8, x10
- 0xfffffff0270cbb48: b.lo 0xfffffff0270ce7bc
+ 0xfffffff0270cc408: b.lo 0xfffffff0270cf088
  0xfffffff0270cbc34: ldrb w8, [x19, #0xc13]
- 0xfffffff0270cbc38: tbnz w8, #0x0, 0xfffffff0270cea68
+ 0xfffffff0270cc4f8: tbnz w8, #0x0, 0xfffffff0270cf334
  0xfffffff0270cbc70: cmn w0, #0x1
- 0xfffffff0270cbc74: b.eq 0xfffffff0270ce7b4
+ 0xfffffff0270cc534: b.eq 0xfffffff0270cf080
  0xfffffff0270cbc7c: cmp w8, #0x4
- 0xfffffff0270cbc80: b.ne 0xfffffff0270ce650
+ 0xfffffff0270cc540: b.ne 0xfffffff0270cef1c
  0xfffffff0270cbd00: ldrb w8, [x19, #0xbfb]
- 0xfffffff0270cbd04: tbnz w8, #0x0, 0xfffffff0270ceab4
+ 0xfffffff0270cc5c4: tbnz w8, #0x0, 0xfffffff0270cf380
  0xfffffff0270cbd70: cmp w8, #0x10
- 0xfffffff0270cbd74: b.ne 0xfffffff0270ceadc
+ 0xfffffff0270cc634: b.ne 0xfffffff0270cf3a8
  0xfffffff0270cbe00: cmp w8, #0x4
- 0xfffffff0270cbe04: b.ne 0xfffffff0270ce650
+ 0xfffffff0270cc6c4: b.ne 0xfffffff0270cef1c
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270e636c` → `0xfffffff0270e6714` (145 → 146 instrs — refs: '/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5', ' Assertion failed: ', 'IS_PTE_INVALID(table_base[index + i])')
```diff
  0xfffffff0270e6390: str x5, [sp, #0x8]
- 0xfffffff0270e6394: cbz x0, 0xfffffff0270e6570
+ 0xfffffff0270e673c: cbz x0, 0xfffffff0270e691c
  0xfffffff0270e639c: tst x4, #0x3fff
- 0xfffffff0270e63a0: b.ne 0xfffffff0270e6580
+ 0xfffffff0270e6748: b.ne 0xfffffff0270e692c
  0xfffffff0270e63a4: ldr x8, [x0, #0x10]
- 0xfffffff0270e63a8: cbnz x8, 0xfffffff0270e6590
+ 0xfffffff0270e6750: cbnz x8, 0xfffffff0270e693c
  0xfffffff0270e63b8: ldr x27, [x0, x8]
- 0xfffffff0270e63bc: cbz x27, 0xfffffff0270e65a0
+ 0xfffffff0270e6764: cbz x27, 0xfffffff0270e694c
  0xfffffff0270e6420: cmp x28, #0x3
- 0xfffffff0270e6424: b.eq 0xfffffff0270e6540
+ 0xfffffff0270e67cc: b.eq 0xfffffff0270e68ec
  0xfffffff0270e6430: cmp x9, #0x1
- 0xfffffff0270e6434: b.eq 0xfffffff0270e6550
+ 0xfffffff0270e67dc: b.eq 0xfffffff0270e68fc
  0xfffffff0270e644c: tst x0, #0x3fff
- 0xfffffff0270e6450: b.ne 0xfffffff0270e6560
+ 0xfffffff0270e67f8: b.ne 0xfffffff0270e690c
  0xfffffff0270e64f4: retab
+ 0xfffffff0270e68a0: bl 0xfffffff0270e695c
  0xfffffff0270e64f8: adrp x0, 0xfffffff027015000
- 0xfffffff0270e64fc: add x0, x0, #0xebc
+ 0xfffffff0270e68a8: add x0, x0, #0x136
  0xfffffff0270e6508: bl 0xfffffff0270e65f8
- 0xfffffff0270e650c: mov w0, #0x540
+ 0xfffffff0270e68b8: mov w0, #0x560
  0xfffffff0270e6544: add x1, x1, #0xecc
- 0xfffffff0270e6548: mov w0, #0x558
+ 0xfffffff0270e68f4: mov w0, #0x578
  0xfffffff0270e6554: add x1, x1, #0xee5
- 0xfffffff0270e6558: mov w0, #0x562
+ 0xfffffff0270e6904: mov w0, #0x582
  0xfffffff0270e6564: add x1, x1, #0xf3b
- 0xfffffff0270e6568: mov w0, #0x568
+ 0xfffffff0270e6914: mov w0, #0x588
  0xfffffff0270e6574: add x1, x1, #0xe47
- 0xfffffff0270e6578: mov w0, #0x509
+ 0xfffffff0270e6924: mov w0, #0x529
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270e8508` → `0xfffffff0270e8e60` (248 → 248 instrs — refs: 'result.status == 0', '(src != NULL) && (wkdm_scratch != NULL)', 'compressed_size > 0')
```diff
  0xfffffff0270e8768: add x1, x1, #0x557
- 0xfffffff0270e876c: mov w0, #0xb2d
+ 0xfffffff0270e90c4: mov w0, #0xb34
  0xfffffff0270e8810: add x1, x1, #0x413
- 0xfffffff0270e8814: mov w0, #0xb6b
+ 0xfffffff0270e916c: mov w0, #0xb72
  0xfffffff0270e8820: add x1, x1, #0x43b
- 0xfffffff0270e8824: mov w0, #0xb6c
+ 0xfffffff0270e917c: mov w0, #0xb73
  0xfffffff0270e8830: add x1, x1, #0x44f
- 0xfffffff0270e8834: mov w0, #0xb75
+ 0xfffffff0270e918c: mov w0, #0xb7c
  0xfffffff0270e8840: add x1, x1, #0x468
- 0xfffffff0270e8844: mov w0, #0xb79
+ 0xfffffff0270e919c: mov w0, #0xb80
  0xfffffff0270e885c: add x1, x1, #0x492
- 0xfffffff0270e8860: mov w0, #0xb8b
+ 0xfffffff0270e91b8: mov w0, #0xb92
  0xfffffff0270e886c: add x1, x1, #0x6b2
- 0xfffffff0270e8870: mov w0, #0x1ce
+ 0xfffffff0270e91c8: mov w0, #0x1ee
  0xfffffff0270e887c: add x1, x1, #0x6ce
- 0xfffffff0270e8880: mov w0, #0x1cf
+ 0xfffffff0270e91d8: mov w0, #0x1ef
  0xfffffff0270e888c: add x1, x1, #0x6ea
- 0xfffffff0270e8890: mov w0, #0x1d0
+ 0xfffffff0270e91e8: mov w0, #0x1f0
  0xfffffff0270e889c: add x1, x1, #0x4d8
- 0xfffffff0270e88a0: mov w0, #0xb0c
+ 0xfffffff0270e91f8: mov w0, #0xb13
  0xfffffff0270e88ac: add x1, x1, #0x50c
- 0xfffffff0270e88b0: mov w0, #0xb1b
+ 0xfffffff0270e9208: mov w0, #0xb22
  0xfffffff0270e88bc: add x1, x1, #0x52e
- 0xfffffff0270e88c0: mov w0, #0xb1c
+ 0xfffffff0270e9218: mov w0, #0xb23
  0xfffffff0270e88cc: add x1, x1, #0x602
- 0xfffffff0270e88d0: mov w0, #0xb7f
+ 0xfffffff0270e9228: mov w0, #0xb86
  0xfffffff0270e88dc: add x1, x1, #0xbac
- 0xfffffff0270e88e0: mov w0, #0x164
+ 0xfffffff0270e9238: mov w0, #0x184
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270c4760` → `0xfffffff0270c50c4` (1411 → 1411 instrs — refs: 'state->power_state', 'dart_id', 't8110dart.c')
```diff
  0xfffffff0270c4804: add x9, x9, #0xf2b
- 0xfffffff0270c4808: mov w10, #0x1814
+ 0xfffffff0270c516c: mov w10, #0x1827
  0xfffffff0270c5778: str x8, [sp, #0x20]
- 0xfffffff0270c577c: mov w8, #0x1a5a
+ 0xfffffff0270c60e0: mov w8, #0x1a6d
  0xfffffff0270c5800: adrp x10, 0xfffffff02700a000
- 0xfffffff0270c5804: add x10, x10, #0xe6b
+ 0xfffffff0270c6168: add x10, x10, #0x91
  0xfffffff0270c5b60: str x8, [sp, #0x20]
- 0xfffffff0270c5b64: mov w8, #0x1465
+ 0xfffffff0270c64c8: mov w8, #0x1478
  0xfffffff0270c5b70: b 0xfffffff0270c5800
- 0xfffffff0270c5b74: mov w8, #0x1466
+ 0xfffffff0270c64d8: mov w8, #0x1479
  0xfffffff0270c5b80: adrp x10, 0xfffffff02700a000
- 0xfffffff0270c5b84: add x10, x10, #0xe6b
+ 0xfffffff0270c64e8: add x10, x10, #0x91
  0xfffffff0270c5b98: bl 0xfffffff0270f34e8
- 0xfffffff0270c5b9c: mov w8, #0x1469
+ 0xfffffff0270c6500: mov w8, #0x147c
  0xfffffff0270c5ba8: adrp x10, 0xfffffff02700a000
- 0xfffffff0270c5bac: add x10, x10, #0xe6b
+ 0xfffffff0270c6510: add x10, x10, #0x91
  0xfffffff0270c5c78: add x9, x9, #0xd37
- 0xfffffff0270c5c7c: mov w11, #0x1640
+ 0xfffffff0270c65e0: mov w11, #0x1653
  0xfffffff0270c5ce4: add x10, x10, #0xcb5
- 0xfffffff0270c5ce8: mov w11, #0x1463
+ 0xfffffff0270c664c: mov w11, #0x1476
  0xfffffff0270c5d34: add x8, x8, #0xec2
- 0xfffffff0270c5d38: mov w11, #0x180f
+ 0xfffffff0270c669c: mov w11, #0x1822
```
##### `0xfffffff0270c995c` → `0xfffffff0270ca21c` (688 → 688 instrs — refs: 'target_level', 'level', 'tte->raw')
```diff
  0xfffffff0270c9f1c: add x8, x8, #0xd6a
- 0xfffffff0270c9f20: mov w9, #0xe35
+ 0xfffffff0270ca7e0: mov w9, #0xe3f
  0xfffffff0270c9fa8: add x8, x8, #0xf2b
- 0xfffffff0270c9fac: mov w9, #0xdb1
+ 0xfffffff0270ca86c: mov w9, #0xdbb
  0xfffffff0270ca078: add x8, x8, #0xf33
- 0xfffffff0270ca07c: mov w9, #0xdb9
+ 0xfffffff0270ca93c: mov w9, #0xdc3
  0xfffffff0270ca090: add x8, x8, #0x2e8
- 0xfffffff0270ca094: mov w9, #0x1b0f
+ 0xfffffff0270ca954: mov w9, #0x1b22
  0xfffffff0270ca148: add x10, x10, #0xf2b
- 0xfffffff0270ca14c: mov w11, #0xdd3
+ 0xfffffff0270caa0c: mov w11, #0xddd
  0xfffffff0270ca1c8: add x10, x10, #0xf33
- 0xfffffff0270ca1cc: mov w11, #0xdd7
+ 0xfffffff0270caa8c: mov w11, #0xde1
  0xfffffff0270ca224: add x10, x10, #0xf2b
- 0xfffffff0270ca228: mov w11, #0xddb
+ 0xfffffff0270caae8: mov w11, #0xde5
  0xfffffff0270ca2f0: add x8, x8, #0xd6a
- 0xfffffff0270ca2f4: mov w9, #0xdf3
+ 0xfffffff0270cabb4: mov w9, #0xdfd
  0xfffffff0270ca320: add x8, x8, #0x2e8
- 0xfffffff0270ca324: mov w9, #0x1b03
+ 0xfffffff0270cabe4: mov w9, #0x1b16
  0xfffffff0270ca3a4: add x8, x8, #0xf2b
- 0xfffffff0270ca3a8: mov w9, #0xe1b
+ 0xfffffff0270cac68: mov w9, #0xe25
  0xfffffff0270ca410: add x8, x8, #0xd37
- 0xfffffff0270ca414: mov w9, #0xdbd
+ 0xfffffff0270cacd4: mov w9, #0xdc7
```
##### `0xfffffff0270c6058` → `0xfffffff0270c69bc` (681 → 681 instrs — refs: 't8110dart_read_dart_reg', '%s: dart %p (%s:%u): Invalid DART instance %u', 'down')
```diff
  0xfffffff0270c6878: str x8, [sp, #0x20]
- 0xfffffff0270c687c: mov w8, #0x1a5a
+ 0xfffffff0270c71e0: mov w8, #0x1a6d
  0xfffffff0270c6888: adrp x10, 0xfffffff02700a000
- 0xfffffff0270c688c: add x10, x10, #0xe6b
+ 0xfffffff0270c71f0: add x10, x10, #0x91
  0xfffffff0270c691c: str x8, [sp, #0x20]
- 0xfffffff0270c6920: mov w8, #0x147e
+ 0xfffffff0270c7284: mov w8, #0x1491
  0xfffffff0270c692c: b 0xfffffff0270c6888
- 0xfffffff0270c6930: mov w8, #0x147f
+ 0xfffffff0270c7294: mov w8, #0x1492
  0xfffffff0270c693c: adrp x10, 0xfffffff02700a000
- 0xfffffff0270c6940: add x10, x10, #0xe6b
+ 0xfffffff0270c72a4: add x10, x10, #0x91
  0xfffffff0270c6954: bl 0xfffffff0270f34e8
- 0xfffffff0270c6958: mov w8, #0x1482
+ 0xfffffff0270c72bc: mov w8, #0x1495
  0xfffffff0270c6964: adrp x10, 0xfffffff02700a000
- 0xfffffff0270c6968: add x10, x10, #0xe6b
+ 0xfffffff0270c72cc: add x10, x10, #0x91
  0xfffffff0270c6a74: add x10, x10, #0xcb5
- 0xfffffff0270c6a78: mov w11, #0x147c
+ 0xfffffff0270c73dc: mov w11, #0x148f
  0xfffffff0270c6ac4: add x8, x8, #0xec2
- 0xfffffff0270c6ac8: mov w11, #0x1832
+ 0xfffffff0270c742c: mov w11, #0x1845
```
##### `0xfffffff0270e5bb4` → `0xfffffff0270e5f58` (121 → 122 instrs — refs: '!sptm_add_overflow(count, offset, &total_count)', '!sptm_add_overflow(page, count, &total_count)', '!sptm_add_overflow(bitmap->last_page, 1, &total_count)')
```diff
  0xfffffff0270e5cf4: add x1, x1, #0xa86
- 0xfffffff0270e5cf8: mov w0, #0x39e
+ 0xfffffff0270e609c: mov w0, #0x3be
  0xfffffff0270e5d04: add x1, x1, #0xab6
- 0xfffffff0270e5d08: mov w0, #0x3a9
+ 0xfffffff0270e60ac: mov w0, #0x3c9
  0xfffffff0270e5d14: add x1, x1, #0xae4
- 0xfffffff0270e5d18: mov w0, #0x3aa
+ 0xfffffff0270e60bc: mov w0, #0x3ca
  0xfffffff0270e5d24: add x1, x1, #0xa01
- 0xfffffff0270e5d28: mov w0, #0x3cb
+ 0xfffffff0270e60cc: mov w0, #0x3eb
  0xfffffff0270e5d34: add x1, x1, #0xa52
- 0xfffffff0270e5d38: mov w0, #0x394
+ 0xfffffff0270e60dc: mov w0, #0x3b4
  0xfffffff0270e5d44: add x1, x1, #0x9d6
- 0xfffffff0270e5d48: mov w0, #0x3c2
+ 0xfffffff0270e60ec: mov w0, #0x3e2
+ 0xfffffff0270e60f0: bl 0xfffffff0270e59e4
  0xfffffff0270e5d50: adrp x0, 0xfffffff027015000
- 0xfffffff0270e5d54: add x0, x0, #0xebc
+ 0xfffffff0270e60fc: add x0, x0, #0x136
  0xfffffff0270e5d60: bl 0xfffffff0270e65f8
- 0xfffffff0270e5d64: mov w0, #0x3d5
+ 0xfffffff0270e610c: mov w0, #0x3f5
```
##### `0xfffffff0270c5d6c` → `0xfffffff0270c66d0` (80 → 80 instrs — refs: 't8110dart_set_ps_wr_dis', '/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5', '%s: dart %s:%s:%d: Failed to set WR_DIS bit')
```diff
  0xfffffff0270c5ddc: tbnz w8, #0x0, 0xfffffff0270c5e1c
- 0xfffffff0270c5de0: mov w8, #0x1456
+ 0xfffffff0270c6744: mov w8, #0x1469
  0xfffffff0270c5dec: adrp x10, 0xfffffff02700a000
- 0xfffffff0270c5df0: add x10, x10, #0xe6b
+ 0xfffffff0270c6754: add x10, x10, #0x91
  0xfffffff0270c5e2c: add x11, x8, #0xcc7
- 0xfffffff0270c5e30: mov w8, #0x1442
+ 0xfffffff0270c6794: mov w8, #0x1455
  0xfffffff0270c5e3c: adrp x10, 0xfffffff02700a000
- 0xfffffff0270c5e40: add x10, x10, #0xe6b
+ 0xfffffff0270c67a4: add x10, x10, #0x91
  0xfffffff0270c5e58: bl 0xfffffff0270f34e8
- 0xfffffff0270c5e5c: mov w8, #0x1443
+ 0xfffffff0270c67c0: mov w8, #0x1456
  0xfffffff0270c5e68: adrp x10, 0xfffffff02700a000
- 0xfffffff0270c5e6c: add x10, x10, #0xe6b
+ 0xfffffff0270c67d0: add x10, x10, #0x91
  0xfffffff0270c5e80: bl 0xfffffff0270f34e8
- 0xfffffff0270c5e84: mov w8, #0x1458
+ 0xfffffff0270c67e8: mov w8, #0x146b
  0xfffffff0270c5e90: adrp x10, 0xfffffff02700a000
- 0xfffffff0270c5e94: add x10, x10, #0xe6b
+ 0xfffffff0270c67f8: add x10, x10, #0x91
```
##### `0xfffffff0270ab9e0` → `0xfffffff0270ab9e0` (165 → 165 instrs — refs: 'uat_instance->mode', 'info_type', 'uat_validation.c')
```diff
  0xfffffff0270aba4c: ldr x8, [x8, #0x1b8]
- 0xfffffff0270aba50: ldrb w0, [x8, #0x1a1]
+ 0xfffffff0270aba50: ldrb w0, [x8, #0x1b1]
  0xfffffff0270aba60: ldr x8, [x8, #0x1b8]
- 0xfffffff0270aba64: ldr x0, [x8, #0x108]
+ 0xfffffff0270aba64: ldr x0, [x8, #0x118]
  0xfffffff0270abb0c: add x8, x8, #0x873
- 0xfffffff0270abb10: mov w9, #0xeeb
+ 0xfffffff0270abb10: mov w9, #0xff3
  0xfffffff0270abb58: ldr x8, [x8, #0x1b8]
- 0xfffffff0270abb5c: ldr x0, [x8, #0x1a8]
+ 0xfffffff0270abb5c: ldr x0, [x8, #0x1b8]
  0xfffffff0270abb6c: ldr x8, [x8, #0x1b8]
- 0xfffffff0270abb70: ldr x0, [x8, #0x1b0]
+ 0xfffffff0270abb70: ldr x0, [x8, #0x1c0]
  0xfffffff0270abb80: ldr x8, [x8, #0x1b8]
- 0xfffffff0270abb84: ldr x0, [x8, #0x1c0]
+ 0xfffffff0270abb84: ldr x0, [x8, #0x1d0]
  0xfffffff0270abc1c: add x8, x8, #0x873
- 0xfffffff0270abc20: mov w9, #0xef2
+ 0xfffffff0270abc20: mov w9, #0xffa
```
##### `0xfffffff0270ada40` → `0xfffffff0270adf30` (409 → 409 instrs — refs: '*ptep', 'ptep', 'cur_vaddr')
```diff
  0xfffffff0270adb30: ldr x9, [x9, #0x1b8]
- 0xfffffff0270adb34: ldr x9, [x9, #0x1b8]
+ 0xfffffff0270ae024: ldr x9, [x9, #0x1c8]
  0xfffffff0270adcb0: ldr x8, [x8, #0x1b8]
- 0xfffffff0270adcb4: ldrb w8, [x8, #0x1a1]
+ 0xfffffff0270ae1a4: ldrb w8, [x8, #0x1b1]
  0xfffffff0270add08: ldr x9, [x9, #0x1b8]
- 0xfffffff0270add0c: ldr x9, [x9, #0x1b8]
+ 0xfffffff0270ae1fc: ldr x9, [x9, #0x1c8]
  0xfffffff0270ade18: add x8, x8, #0x54b
- 0xfffffff0270ade1c: mov w9, #0x95e
+ 0xfffffff0270ae30c: mov w9, #0xa66
  0xfffffff0270ade98: add x11, x11, #0x54b
- 0xfffffff0270ade9c: mov w12, #0x96a
+ 0xfffffff0270ae38c: mov w12, #0xa72
  0xfffffff0270adf2c: add x8, x8, #0x54b
- 0xfffffff0270adf30: mov w9, #0x917
+ 0xfffffff0270ae420: mov w9, #0xa1f
  0xfffffff0270adf8c: add x9, x9, #0x54b
- 0xfffffff0270adf90: mov w10, #0x91e
+ 0xfffffff0270ae480: mov w10, #0xa26
```
##### `0xfffffff0270e61fc` → `0xfffffff0270e65a4` (92 → 92 instrs — refs: '(hib_ctx->page_list != NULL) && (hib_ctx->next_free_page != ', '/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5', 'Invalid bitmap page attempted to be allocated')
```diff
  0xfffffff0270e62f4: add x1, x1, #0xcaf
- 0xfffffff0270e62f8: mov w0, #0x4bb
+ 0xfffffff0270e66a0: mov w0, #0x4db
  0xfffffff0270e630c: adrp x0, 0xfffffff027015000
- 0xfffffff0270e6310: add x0, x0, #0xebc
+ 0xfffffff0270e66b8: add x0, x0, #0x136
  0xfffffff0270e6318: add x2, x2, #0xcee
- 0xfffffff0270e631c: mov w1, #0x4c1
+ 0xfffffff0270e66c4: mov w1, #0x4e1
  0xfffffff0270e6330: add x1, x1, #0x6b2
- 0xfffffff0270e6334: mov w0, #0x1ce
+ 0xfffffff0270e66dc: mov w0, #0x1ee
  0xfffffff0270e6340: add x1, x1, #0xbac
- 0xfffffff0270e6344: mov w0, #0x164
+ 0xfffffff0270e66ec: mov w0, #0x184
  0xfffffff0270e6350: add x1, x1, #0x6ce
- 0xfffffff0270e6354: mov w0, #0x1cf
+ 0xfffffff0270e66fc: mov w0, #0x1ef
  0xfffffff0270e6360: add x1, x1, #0x6ea
- 0xfffffff0270e6364: mov w0, #0x1d0
+ 0xfffffff0270e670c: mov w0, #0x1f0
```
##### `0xfffffff0270c8cb4` → `0xfffffff0270c9574` (568 → 568 instrs — refs: 'target_level', 'level', 'ttes[level]->raw')
```diff
  0xfffffff0270c9218: add x10, x10, #0xf1f
- 0xfffffff0270c921c: mov w11, #0xea1
+ 0xfffffff0270c9adc: mov w11, #0xeab
  0xfffffff0270c92a0: add x8, x8, #0xf2b
- 0xfffffff0270c92a4: mov w9, #0xe76
+ 0xfffffff0270c9b64: mov w9, #0xe80
  0xfffffff0270c9368: add x8, x8, #0xf33
- 0xfffffff0270c936c: mov w9, #0xe7e
+ 0xfffffff0270c9c2c: mov w9, #0xe88
  0xfffffff0270c9444: add x11, x11, #0xf2b
- 0xfffffff0270c9448: mov w12, #0xec0
+ 0xfffffff0270c9d08: mov w12, #0xeca
  0xfffffff0270c9504: add x8, x8, #0x2e8
- 0xfffffff0270c9508: mov w9, #0x1b0f
+ 0xfffffff0270c9dc8: mov w9, #0x1b22
  0xfffffff0270c9570: add x8, x8, #0xd37
- 0xfffffff0270c9574: mov w9, #0xe82
+ 0xfffffff0270c9e34: mov w9, #0xe8c
```
##### `0xfffffff0270d83f4` → `0xfffffff0270d8ce4` (3344 → 3344 instrs — refs: '/', '/defaults', 'pmap-io-ranges')
```diff
  0xfffffff0270d9dc8: adrp x0, 0xfffffff027007000
- 0xfffffff0270d9dcc: add x0, x0, #0x9aa
+ 0xfffffff0270da6bc: add x0, x0, #0xbd0
  0xfffffff0270da274: adrp x0, 0xfffffff027007000
- 0xfffffff0270da278: add x0, x0, #0x9aa
+ 0xfffffff0270dab68: add x0, x0, #0xbd0
  0xfffffff0270db78c: adrp x0, 0xfffffff027007000
- 0xfffffff0270db790: add x0, x0, #0x9aa
+ 0xfffffff0270dc080: add x0, x0, #0xbd0
  0xfffffff0270db7a8: adrp x0, 0xfffffff027007000
- 0xfffffff0270db7ac: add x0, x0, #0x9aa
+ 0xfffffff0270dc09c: add x0, x0, #0xbd0
  0xfffffff0270db7c4: adrp x0, 0xfffffff027007000
- 0xfffffff0270db7c8: add x0, x0, #0x9aa
+ 0xfffffff0270dc0b8: add x0, x0, #0xbd0
  0xfffffff0270db818: adrp x0, 0xfffffff027007000
- 0xfffffff0270db81c: add x0, x0, #0x9aa
+ 0xfffffff0270dc10c: add x0, x0, #0xbd0
```
##### `0xfffffff0270ad28c` → `0xfffffff0270ad5d8` (198 → 198 instrs — refs: 'paddr', 'sptm_internal.h', 'enforce_paddr_managed')
```diff
  0xfffffff0270ad2b4: mov x19, x0
- 0xfffffff0270ad2b8: mov x24, #0x2
+ 0xfffffff0270ad604: mov x24, #0x3
  0xfffffff0270ad2d0: ldr x8, [x23, #0x1b8]
- 0xfffffff0270ad2d4: ldr x8, [x8, #0x138]
+ 0xfffffff0270ad620: ldr x8, [x8, #0x148]
  0xfffffff0270ad31c: ldr x8, [x23, #0x1b8]
- 0xfffffff0270ad320: ldr x8, [x8, #0x1b0]
+ 0xfffffff0270ad66c: ldr x8, [x8, #0x1c0]
  0xfffffff0270ad52c: adrp x8, 0xfffffff027005000
- 0xfffffff0270ad530: add x8, x8, #0x6db
- 0xfffffff0270ad534: mov w10, #0xaf7
+ 0xfffffff0270ad87c: add x8, x8, #0x713
+ 0xfffffff0270ad880: mov w10, #0xbff
```
##### `0xfffffff0270c9594` → `0xfffffff0270c9e54` (242 → 242 instrs — refs: 't8110dart_verify_sid_config', '%s: dart %p (%s:%u): DART instance %u: SID_CONFIG[%u] 0x%08x', 't8110dart_write_dart_reg')
```diff
  0xfffffff0270c9800: add x11, x8, #0x21
- 0xfffffff0270c9804: mov w8, #0xbfa
+ 0xfffffff0270ca0c4: mov w8, #0xc04
  0xfffffff0270c9810: adrp x10, 0xfffffff02700a000
- 0xfffffff0270c9814: add x10, x10, #0xe6b
+ 0xfffffff0270ca0d4: add x10, x10, #0x91
  0xfffffff0270c983c: add x9, x9, #0x2e8
- 0xfffffff0270c9840: mov w10, #0x1b03
+ 0xfffffff0270ca100: mov w10, #0x1b16
  0xfffffff0270c98e8: add x8, x8, #0xec2
- 0xfffffff0270c98ec: mov w11, #0xc04
+ 0xfffffff0270ca1ac: mov w11, #0xc0e
  0xfffffff0270c9924: add x8, x8, #0x21
- 0xfffffff0270c9928: mov w9, #0xc2b
+ 0xfffffff0270ca1e8: mov w9, #0xc35
```
##### `0xfffffff0270e88e8` → `0xfffffff0270e9240` (86 → 86 instrs — refs: 'cur_page_pos <= max_page_size', '*next_page_ptr != NULL', '(serialize != NULL) && (buffer != NULL)')
```diff
  0xfffffff0270e89f4: add x1, x1, #0x3de
- 0xfffffff0270e89f8: mov w0, #0x91c
+ 0xfffffff0270e9350: mov w0, #0x923
  0xfffffff0270e8a04: add x1, x1, #0x3fc
- 0xfffffff0270e8a08: mov w0, #0x92a
+ 0xfffffff0270e9360: mov w0, #0x931
  0xfffffff0270e8a14: add x1, x1, #0x36e
- 0xfffffff0270e8a18: mov w0, #0x903
+ 0xfffffff0270e9370: mov w0, #0x90a
  0xfffffff0270e8a24: add x1, x1, #0x396
- 0xfffffff0270e8a28: mov w0, #0x904
+ 0xfffffff0270e9380: mov w0, #0x90b
  0xfffffff0270e8a34: add x1, x1, #0x3a0
- 0xfffffff0270e8a38: mov w0, #0x90b
+ 0xfffffff0270e9390: mov w0, #0x912
```
##### `0xfffffff0270ad8a4` → `0xfffffff0270add94` (103 → 103 instrs — refs: 'maximum', 'size', 'sptm_validation.h')
```diff
  0xfffffff0270ad8c8: mov x19, x0
- 0xfffffff0270ad8cc: mov x23, #0x2
+ 0xfffffff0270addbc: mov x23, #0x3
  0xfffffff0270ad8e4: ldr x8, [x8, #0x1b8]
- 0xfffffff0270ad8e8: ldr x8, [x8, #0x138]
+ 0xfffffff0270addd8: ldr x8, [x8, #0x148]
  0xfffffff0270ada04: adrp x8, 0xfffffff027005000
- 0xfffffff0270ada08: add x8, x8, #0x6db
- 0xfffffff0270ada0c: mov w9, #0xa16
+ 0xfffffff0270adef8: add x8, x8, #0x713
+ 0xfffffff0270adefc: mov w9, #0xb1e
```
##### `0xfffffff0270ae830` → `0xfffffff0270aeec4` (183 → 183 instrs — refs: 'uat_state_get_root_table_paddr', '%s: %d is not a valid UAT state object type when getting TTB', '*ttep')
```diff
  0xfffffff0270ae8b4: ldr x8, [x24, #0x1b8]
- 0xfffffff0270ae8b8: ldrb w8, [x8, #0x1a1]
+ 0xfffffff0270aef4c: ldrb w8, [x8, #0x1b1]
  0xfffffff0270ae914: ldr x8, [x24, #0x1b8]
- 0xfffffff0270ae918: ldr x8, [x8, #0x108]
+ 0xfffffff0270aefac: ldr x8, [x8, #0x118]
  0xfffffff0270aea14: add x11, x11, #0x54b
- 0xfffffff0270aea18: mov w12, #0x82a
+ 0xfffffff0270af0ac: mov w12, #0x932
  0xfffffff0270aea74: add x11, x11, #0x54b
- 0xfffffff0270aea78: mov w12, #0x841
+ 0xfffffff0270af10c: mov w12, #0x949
```
##### `0xfffffff0270c27b0` → `0xfffffff0270c3114` (281 → 281 instrs — refs: 't8110dart_verify_sid_shadow_config', '%s: dart %p (%s:%u): DART instance %u: TTBR[%u] 0x%08x does ', 'state')
```diff
  0xfffffff0270c29b8: add x8, x8, #0x21
- 0xfffffff0270c29bc: mov w9, #0x1749
+ 0xfffffff0270c3320: mov w9, #0x175c
  0xfffffff0270c2a74: add x8, x8, #0xf2b
- 0xfffffff0270c2a78: mov w9, #0x1a23
+ 0xfffffff0270c33dc: mov w9, #0x1a36
  0xfffffff0270c2b90: add x9, x9, #0xf33
- 0xfffffff0270c2b94: mov w11, #0x1a2b
+ 0xfffffff0270c34f8: mov w11, #0x1a3e
  0xfffffff0270c2bdc: add x8, x8, #0xec2
- 0xfffffff0270c2be0: mov w11, #0x1a1e
+ 0xfffffff0270c3544: mov w11, #0x1a31
```
##### `0xfffffff0270c77c4` → `0xfffffff0270c8084` (241 → 241 instrs — refs: 't8110dart_invalidate_tlb_by_dva', 'state', 't8110dart_invalidate_tlb')
```diff
  0xfffffff0270c79e0: add x11, x8, #0x21
- 0xfffffff0270c79e4: mov w8, #0xd47
+ 0xfffffff0270c82a4: mov w8, #0xd51
  0xfffffff0270c79f0: adrp x10, 0xfffffff02700a000
- 0xfffffff0270c79f4: add x10, x10, #0xe6b
+ 0xfffffff0270c82b4: add x10, x10, #0x91
  0xfffffff0270c7b14: add x8, x8, #0xec2
- 0xfffffff0270c7b18: mov w11, #0xce9
+ 0xfffffff0270c83d8: mov w11, #0xcf3
  0xfffffff0270c7b50: add x8, x8, #0xec2
- 0xfffffff0270c7b54: mov w11, #0xd15
+ 0xfffffff0270c8414: mov w11, #0xd1f
```
##### `0xfffffff0270ac298` → `0xfffffff0270ac43c` (223 → 223 instrs — refs: 'context_id', 'uat_validation.c', 'validate_uat_context_id')
```diff
  0xfffffff0270ac490: add x10, x10, #0x4bf
- 0xfffffff0270ac494: mov w11, #0xdba
+ 0xfffffff0270ac638: mov w11, #0xec2
  0xfffffff0270ac4e8: add x8, x8, #0x54b
- 0xfffffff0270ac4ec: mov w9, #0xdd0
+ 0xfffffff0270ac690: mov w9, #0xed8
  0xfffffff0270ac5e4: add x8, x8, #0x861
- 0xfffffff0270ac5e8: mov w9, #0xdbe
+ 0xfffffff0270ac78c: mov w9, #0xec6
```
##### `0xfffffff0270ac884` → `0xfffffff0270acbd0` (127 → 127 instrs — refs: 'uuc_segment_walker', '%s: Invalid cur_seg_offset %zu %zu', 'seg_size')
```diff
  0xfffffff0270ac92c: ldr x9, [x28, #0x1b8]
- 0xfffffff0270ac930: ldr x9, [x9, #0x1b8]
+ 0xfffffff0270acc7c: ldr x9, [x9, #0x1c8]
  0xfffffff0270ac988: ldr x10, [x28, #0x1b8]
- 0xfffffff0270ac98c: ldr x10, [x10, #0x1b8]
+ 0xfffffff0270accd8: ldr x10, [x10, #0x1c8]
  0xfffffff0270aca30: add x8, x8, #0x54b
- 0xfffffff0270aca34: mov w9, #0xb33
+ 0xfffffff0270acd80: mov w9, #0xc3b
```
##### `0xfffffff0270aca80` → `0xfffffff0270acdcc` (202 → 202 instrs — refs: 'cpu_page_tsd', '%s: Type (%s) class of FTE (%p) does not match the type clas', 'tlbi_info_for_tlbi_asid')
```diff
  0xfffffff0270acba0: ldr x15, [x25, #0x1b8]
- 0xfffffff0270acba4: ldrh w15, [x15, #0x102]
+ 0xfffffff0270acef0: ldrh w15, [x15, #0x112]
  0xfffffff0270acbf0: ldr x15, [x25, #0x1b8]
- 0xfffffff0270acbf4: add x15, x15, #0x82
+ 0xfffffff0270acf40: add x15, x15, #0x92
  0xfffffff0270acce0: ldr x8, [x25, #0x1b8]
- 0xfffffff0270acce4: ldrb w8, [x8, #0x1a1]
+ 0xfffffff0270ad030: ldrb w8, [x8, #0x1b1]
```
##### `0xfffffff0270ad0c0` → `0xfffffff0270ad40c` (115 → 115 instrs — refs: 'prev_pte', 'ptep', 'cur_vaddr')
```diff
  0xfffffff0270ad160: ldr x8, [x21, #0x1b8]
- 0xfffffff0270ad164: ldrb w8, [x8, #0x1a1]
+ 0xfffffff0270ad4b0: ldrb w8, [x8, #0x1b1]
  0xfffffff0270ad1e8: add x8, x8, #0x54b
- 0xfffffff0270ad1ec: mov w9, #0xc51
+ 0xfffffff0270ad538: mov w9, #0xd59
  0xfffffff0270ad25c: add x8, x8, #0x54b
- 0xfffffff0270ad260: mov w9, #0xc6a
+ 0xfffffff0270ad5ac: mov w9, #0xd72
```
##### `0xfffffff0270aeb0c` → `0xfffffff0270af1a0` (242 → 242 instrs — refs: 'uat_state_get_root_table_paddr', 'ttbr0_refcnt', 'ttbr0_root_table_paddr')
```diff
  0xfffffff0270aed74: add x10, x10, #0x4bf
- 0xfffffff0270aed78: mov w11, #0x7cd
+ 0xfffffff0270af40c: mov w11, #0x8d5
  0xfffffff0270aedb8: add x8, x8, #0x54b
- 0xfffffff0270aedbc: mov w9, #0x7f1
+ 0xfffffff0270af450: mov w9, #0x8f9
  0xfffffff0270aee30: add x10, x10, #0x4bf
- 0xfffffff0270aee34: mov w11, #0x7d3
+ 0xfffffff0270af4c8: mov w11, #0x8db
```
##### `0xfffffff0270b76f4` → `0xfffffff0270b8058` (67 → 67 instrs — refs: 'chosen/hibernation', '/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5', 'chosen/hibernation node not found in DT for key')
```diff
  0xfffffff0270b773c: adrp x0, 0xfffffff027007000
- 0xfffffff0270b7740: add x0, x0, #0x9aa
+ 0xfffffff0270b80a4: add x0, x0, #0xbd0
  0xfffffff0270b779c: adrp x0, 0xfffffff027007000
- 0xfffffff0270b77a0: add x0, x0, #0x9aa
+ 0xfffffff0270b8104: add x0, x0, #0xbd0
  0xfffffff0270b77c4: adrp x0, 0xfffffff027007000
- 0xfffffff0270b77c8: add x0, x0, #0x9aa
+ 0xfffffff0270b812c: add x0, x0, #0xbd0
```
##### `0xfffffff0270c1708` → `0xfffffff0270c206c` (157 → 157 instrs — refs: 't8110dart_write_dart_reg', '%s: dart %p (%s:%u): Invalid DART instance %u', 'dart_id')
```diff
  0xfffffff0270c1880: add x9, x9, #0xf2b
- 0xfffffff0270c1884: mov w10, #0x18ca
+ 0xfffffff0270c21e8: mov w10, #0x18dd
  0xfffffff0270c18cc: add x9, x9, #0xf2b
- 0xfffffff0270c18d0: mov w10, #0x18cf
+ 0xfffffff0270c2234: mov w10, #0x18e2
  0xfffffff0270c1944: add x9, x9, #0xec2
- 0xfffffff0270c1948: mov w11, #0x18c7
+ 0xfffffff0270c22ac: mov w11, #0x18da
```
</details>

#### Added Functions (2)

| New VA | Instrs | Referenced Strings |
| :--- | ---: | :--- |
| `0xfffffff0270b0eb8` | `38` | `uat_dekker_gate_lock`, `%s: UAT Dekker gate acquisition timed out after %llu ns (spun fo…` |
| `0xfffffff0270e695c` | `21` | — |
