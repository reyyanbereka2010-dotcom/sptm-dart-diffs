# SPTM High-Level Diff: 27.2 beta 2 (24B5089g) → 27.2 beta 3 (24B5099f)

| Property | Old | New |
| :--- | :--- | :--- |
| **Binary Name** | `sptm.t8160.release` | `sptm.t8160.release` |
| **UUID** | `5F3413A4-BA97-30CD-9825-C095514D6DB5` | `917068D6-8E18-33F3-A9D0-BE63EA5F90B8` |
| **File Size** | `1,261,600` B | `1,327,136` B |
| **Semantic Strings** | `2588` | `2601` (+16 / -3) |

## Segment & Section Deltas

| Section | Old Size | New Size | Delta |
| :--- | ---: | ---: | ---: |
| `__TEXT.__cstring` | `0x16072` (90226) | `0x1632c` (90924) | `+698` |
| `__TEXT.__const` | `0xaa4` (2724) | `0xaa4` (2724) | `0` |
| `__TEXT.__binname` | `0x40` (64) | `0x40` (64) | `0` |
| `__TEXT.__chain_starts` | `0x14` (20) | `0x14` (20) | `0` |
| `__DATA_CONST.__const` | `0x7c00` (31744) | `0x7c00` (31744) | `0` |
| `__LATE_CONST.__late_const` | `0x7c890` (510096) | `0x8c890` (575632) | `+65536` |
| `__TEXT_EXEC.__text` | `0x6040c` (394252) | `0x61160` (397664) | `+3412` |
| `__TEXT_EXEC.__exc` | `0x2000` (8192) | `0x2000` (8192) | `0` |
| `__LAST.__pinst` | `0xc` (12) | `0xc` (12) | `0` |
| `__DATA.__data` | `0xf` (15) | `0xf` (15) | `0` |
| `__DATA.__auth_ptr` | `0x18` (24) | `0x18` (24) | `0` |
| `__DATA.__bss` | `0x60a8` (24744) | `0x60a8` (24744) | `0` |
| `__DATA.__common` | `0x9208` (37384) | `0x9208` (37384) | `0` |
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

- **Functions**: `596` → `598` (`identical=479`, `changed=117`, `added=2`, `removed=0`)

#### Changed Functions

| Old VA | New VA | Instrs (Old → New) | Changed Ops | Referenced Strings |
| :--- | :--- | :---: | ---: | :--- |
| `0xfffffff0270bb784` | `0xfffffff0270cbe18` | `1172 → 1316` | `120` | `UAT Global`, `/arm-io/sgx`, `agx-address-space-mgmt-mode`, `issue-gmmu-tlbis-at-retype`, +61 more |
| `0xfffffff0270b7aac` | `0xfffffff0270c7aac` | `264 → 369` | `101` | `uat_dekkerlock_lock`, `%s: UAT Dekker lock acquisition timed out after %llu ns (spun fo…`, `uat_dekker_gate_lock`, `%s: UAT Dekker gate acquisition timed out after %llu ns (spun fo…`, +19 more |
| `0xfffffff0270b8454` | `0xfffffff0270c85f8` | `203 → 309` | `93` | `uat_dekkerlock_lock`, `%s: UAT Dekker lock acquisition timed out after %llu ns (spun fo…`, `uat_dekker_gate_lock`, `%s: UAT Dekker gate acquisition timed out after %llu ns (spun fo…`, +16 more |
| `0xfffffff0270ba804` | `0xfffffff0270cacf4` | `191 → 296` | `91` | `uat_dekkerlock_lock`, `%s: UAT Dekker lock acquisition timed out after %llu ns (spun fo…`, `uat_dekker_gate_lock`, `%s: UAT Dekker gate acquisition timed out after %llu ns (spun fo…`, +22 more |
| `0xfffffff0270f52a4` | `0xfffffff027105634` | `306 → 325` | `27` | ` Hibernation Exit Panic: ` |
| `0xfffffff0270f5a94` | `0xfffffff027105e74` | `187 → 187` | `26` | `/defaults`, `pmap-io-ranges`, `(addr & SPTM_PAGE_MASK) == 0`, `(len >> SPTM_PAGE_SHIFT) <= UINT32_MAX`, +3 more |
| `0xfffffff0270d593c` | `0xfffffff0270e62a8` | `571 → 530` | `19` | `pte->raw`, `cur_dva`, `sid`, `dart_id`, +27 more |
| `0xfffffff0270f3190` | `0xfffffff027103a88` | `2094 → 1747` | `19` | `/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5ED78…`, `Could not find device tree in handoff region`, `!(io_range->flags & HIB_PHYS_RANGE_FLAG_PROHIBITED)`, `chosen/memory-map`, +54 more |
| `0xfffffff0270f8908` | `0xfffffff0271093cc` | `784 → 948` | `16` | `sptm_last_phys`, `sptm_first_phys`, `paddr`, `sptm_validation.h`, +35 more |
| `0xfffffff0270b9530` | `0xfffffff0270c987c` | `218 → 323` | `15` | `uat_dekkerlock_lock`, `%s: UAT Dekker lock acquisition timed out after %llu ns (spun fo…`, `uat_dekker_gate_lock`, `%s: UAT Dekker gate acquisition timed out after %llu ns (spun fo…`, +16 more |
| `0xfffffff0270d68f8` | `0xfffffff0270e71c0` | `1059 → 1059` | `14` | `addr`, `t8110dart.c`, `t8110dart_addr_to_te_phy`, `%s(%s:%d) - %s(%#llx)\n`, +44 more |
| `0xfffffff0270d9918` | `0xfffffff0270ea1e0` | `1045 → 1045` | `14` | `/chosen`, `debug-enabled`, `dart-clock-protection`, `dart-ps-wr-dis-entries`, +31 more |
| `0xfffffff0270da96c` | `0xfffffff0270eb234` | `3351 → 3363` | `14` | `dart-id`, `name`, `dart-sep`, `txm-secure-channel-base`, +169 more |
| `0xfffffff0270f5ef0` | `0xfffffff0271062d0` | `144 → 145` | `14` | `/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5ED78…`, ` Assertion failed: `, `IS_PTE_INVALID(table_base[index + i])`, `level < LEAF_TABLE_LEVEL`, +7 more |
| `0xfffffff0270f6324` | `0xfffffff02710675c` | `1822 → 2240` | `14` | `key-sptm-ctrr`, `key-xnu-ctrr`, `key-exclave-original`, `key-exclave`, +37 more |
| `0xfffffff0270f7f9c` | `0xfffffff027108a5c` | `244 → 244` | `14` | `result.status == 0`, `(src != NULL) && (wkdm_scratch != NULL)`, `compressed_size > 0`, `!is_immutable(dst_paddr)`, +10 more |
| `0xfffffff0270d2eb0` | `0xfffffff0270e381c` | `1673 → 1673` | `11` | `state->power_state`, `dart_id`, `t8110dart.c`, `sptm_t8110dart_powerup`, +60 more |
| `0xfffffff0270d8648` | `0xfffffff0270e8f10` | `700 → 700` | `11` | `target_level`, `level`, `tte->raw`, `t8110dart.c`, +28 more |
| `0xfffffff0270ee08c` | `0xfffffff0270fe984` | `57 → 57` | `10` | — |
| `0xfffffff0270d4e78` | `0xfffffff0270e57e4` | `689 → 689` | `9` | `t8110dart_read_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `down`, `sptm_t8110dart_disable_clock_protection`, +31 more |
| `0xfffffff0270f576c` | `0xfffffff027105b48` | `117 → 118` | `9` | `!sptm_add_overflow(count, offset, &total_count)`, `!sptm_add_overflow(page, count, &total_count)`, `!sptm_add_overflow(bitmap->last_page, 1, &total_count)`, `!sptm_add_overflow(next_free_in_bank, bitmap_count, &total_count…`, +6 more |
| `0xfffffff0270b7828` | `0xfffffff0270c7828` | `161 → 161` | `8` | `uat_instance->mode`, `info_type`, `uat_validation.c`, `validate_uat_get_info_type`, +4 more |
| `0xfffffff0270d49dc` | `0xfffffff0270e5348` | `102 → 102` | `8` | `t8110dart_set_ps_wr_dis`, `/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5ED78…`, `%s: dart %s:%s:%d: Failed to set WR_DIS bit`, `dart_ps_wr_dis_map`, +6 more |
| `0xfffffff0270b9a48` | `0xfffffff0270c9f38` | `587 → 587` | `7` | `*ptep`, `ptep`, `cur_vaddr`, `state_object`, +44 more |
| `0xfffffff0270f5d80` | `0xfffffff027106160` | `92 → 92` | `7` | `(hib_ctx->page_list != NULL) && (hib_ctx->next_free_page != 0)`, `/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5ED78…`, `Invalid bitmap page attempted to be allocated`, `hib_ctx->restore_slide != 0`, +4 more |
| `0xfffffff0270d7984` | `0xfffffff0270e824c` | `560 → 560` | `6` | `target_level`, `level`, `ttes[level]->raw`, `t8110dart.c`, +23 more |
| `0xfffffff0270e6d18` | `0xfffffff0270f7610` | `3402 → 3402` | `6` | `/`, `/defaults`, `pmap-io-ranges`, `dynamic iboot`, +97 more |
| `0xfffffff0270a7114` | `0xfffffff0270b7114` | `1262 → 1262` | `5` | `[SK HIB PANIC] SK panic during SPTM hibernation hook`, `[PANIC DURING BOOTSTRAP] `, `[SK BOOTSTRAP PANIC] `, `[SK] Unhandled synchronous exception taken from GL0`, +6 more |
| `0xfffffff0270b4d88` | `0xfffffff0270c4d88` | `67 → 67` | `5` | — |
| `0xfffffff0270b9218` | `0xfffffff0270c9564` | `198 → 198` | `5` | `paddr`, `sptm_internal.h`, `enforce_paddr_managed`, `%s(%s:%d) - %s(%#llx)\n`, +15 more |
| `0xfffffff0270d8244` | `0xfffffff0270e8b0c` | `257 → 257` | `5` | `t8110dart_verify_sid_config`, `%s: dart %p (%s:%u): DART instance %u: SID_CONFIG[%u] 0x%08x doe…`, `t8110dart_write_dart_reg`, `pio_write_synchronize_serror`, +19 more |
| `0xfffffff0270f836c` | `0xfffffff027108e2c` | `81 → 81` | `5` | `cur_page_pos <= max_page_size`, `*next_page_ptr != NULL`, `(serialize != NULL) && (buffer != NULL)`, `size != 0`, +1 more |
| `0xfffffff0270b7360` | `0xfffffff0270c7360` | `306 → 306` | `4` | `sptm_last_phys`, `sptm_first_phys`, `paddr`, `sptm_validation.h`, +22 more |
| `0xfffffff0270b9898` | `0xfffffff0270c9d88` | `108 → 108` | `4` | `maximum`, `size`, `sptm_validation.h`, `validate_size`, +8 more |
| `0xfffffff0270bab00` | `0xfffffff0270cb194` | `183 → 183` | `4` | `uat_state_get_root_table_paddr`, `%s: %d is not a valid UAT state object type when getting TTBR%d`, `*ttep`, `ttep`, +15 more |
| `0xfffffff0270d0e94` | `0xfffffff0270e1800` | `302 → 302` | `4` | `state`, `t8110dart.c`, `t8110dart_enable_translation`, `%s(%s:%d) - %s(%#llx)\n`, +20 more |
| `0xfffffff0270d65c4` | `0xfffffff0270e6e8c` | `205 → 205` | `4` | `t8110dart_invalidate_tlb_by_dva`, `state`, `t8110dart_invalidate_tlb`, `/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5ED78…`, +10 more |
| `0xfffffff0270b80e0` | `0xfffffff0270c8284` | `221 → 221` | `3` | `context_id`, `uat_validation.c`, `validate_uat_context_id`, `%s(%s:%d) - %s(%#llx)\n`, +17 more |
| `0xfffffff0270b8780` | `0xfffffff0270c8acc` | `122 → 122` | `3` | `uuc_segment_walker`, `%s: Invalid cur_seg_offset %zu %zu`, `seg_size`, `segment->num_mappings`, +7 more |
| `0xfffffff0270b8968` | `0xfffffff0270c8cb4` | `202 → 202` | `3` | `cpu_page_tsd`, `%s: Type (%s) class of FTE (%p) does not match the type class of…`, `tlbi_info_for_tlbi_asid`, `%s: Provided CTXID %d does not fit in the ASID field`, +3 more |
| `0xfffffff0270b8f4c` | `0xfffffff0270c9298` | `179 → 179` | `3` | `prev_pte`, `ptep`, `cur_vaddr`, `state_object`, +9 more |
| `0xfffffff0270baddc` | `0xfffffff0270cb470` | `242 → 242` | `3` | `uat_state_get_root_table_paddr`, `ttbr0_refcnt`, `ttbr0_root_table_paddr`, `state_object`, +16 more |
| `0xfffffff0270c3c74` | `0xfffffff0270d45e0` | `67 → 67` | `3` | `chosen/hibernation`, `/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5ED78…`, `chosen/hibernation node not found in DT for key`, `key has unexpected size`, +2 more |
| `0xfffffff0270cefec` | `0xfffffff0270df958` | `210 → 210` | `3` | `gen3_tlbi_cmd_payload_insert_field`, `/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5ED78…`, `%s: dart %s:%s:%d: error, value (0x%016llx_%016llx) exceeds fiel…`, `gen3_dart_tlbi_aperture_base`, +10 more |
| `0xfffffff0270cfb08` | `0xfffffff0270e0474` | `195 → 195` | `3` | `t8110dart_write_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `pio_write_synchronize_serror`, `%s: Deferred SError detected: vaddr: %p, value: 0x%016llx_%016ll…`, +13 more |
| `0xfffffff0270d143c` | `0xfffffff0270e1da8` | `272 → 272` | `3` | `t8110dart_write_dart_reg`, `pio_write_synchronize_serror`, `%s: Deferred SError detected: vaddr: %p, value: 0x%016llx_%016ll…`, `t8110dart_read_dart_reg`, +17 more |
| `0xfffffff0270d4b74` | `0xfffffff0270e54e0` | `66 → 66` | `3` | `state`, `t8110dart_write_gapf_reg`, `%s: dart %p (%s:%u): Invalid GAPF instance %u`, `state->gapfs[instance].register_base`, +5 more |
| `0xfffffff0270d6228` | `0xfffffff0270e6af0` | `231 → 231` | `3` | `level`, `tte->raw`, `t8110dart.c`, `t8110dart_walk_tables`, +7 more |
| `0xfffffff0270ddf98` | `0xfffffff0270ee890` | `715 → 715` | `3` | `apf-bypass`, `%s-%d`, `vm-base`, `vm-size`, +33 more |
| `0xfffffff0270f2c34` | `0xfffffff02710352c` | `23 → 23` | `3` | — |
| `0xfffffff0270a42dc` | `0xfffffff0270b42dc` | `823 → 823` | `2` | — |
| `0xfffffff0270c48d0` | `0xfffffff0270d523c` | `362 → 362` | `2` | `/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5ED78…`, `key is all-zero`, `key not found in DT`, `/Library/Caches/com.apple.xbs/D00A7475-8825-468B-815B-6D2B663EB9…` |
| `0xfffffff0270cea2c` | `0xfffffff0270df398` | `60 → 60` | `2` | `state`, `t8110dart_write_dart_reg`, `/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5ED78…`, `%s: dart %s:%s:%d: %s == NULL`, +4 more |
| `0xfffffff0270cf870` | `0xfffffff0270e01dc` | `142 → 142` | `2` | `t8110dart_read_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `state`, `t8110dart_poll`, +6 more |
| `0xfffffff0270cfe14` | `0xfffffff0270e0780` | `162 → 162` | `2` | `t8110dart_write_smmu_reg`, `%s: dart %p (%s:%u): Invalid SMMU instance %u`, `pio_write_synchronize_serror`, `%s: Deferred SError detected: vaddr: %p, value: 0x%016llx_%016ll…`, +10 more |
| `0xfffffff0270d1384` | `0xfffffff0270e1cf0` | `17 → 17` | `2` | `state`, `t8110dart_sid_is_valid`, `/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5ED78…`, `%s: dart %s:%s:%d: %s == NULL`, +1 more |
| `0xfffffff0270d13f8` | `0xfffffff0270e1d64` | `17 → 17` | `2` | `state`, `t8110dart_sid_is_valid_apf_remap`, `/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5ED78…`, `%s: dart %s:%s:%d: %s == NULL`, +1 more |
| `0xfffffff0270d187c` | `0xfffffff0270e21e8` | `1216 → 1216` | `2` | `t8110dart_init_instance`, `%s: dart %p (%s:%u): DART instance %u uses dual-vc-llt-workaroun…`, `t8110dart_verify_dapf_preconfiguration`, `%s: dart %p (%s:%u): DART instance %u: APF not locked`, +54 more |
| `0xfffffff0270d2c84` | `0xfffffff0270e35f0` | `70 → 70` | `2` | `state`, `t8110dart_verify_bypass`, `/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5ED78…`, `%s: dart %s:%s:%d: %s == NULL`, +4 more |
| `0xfffffff0270d2d9c` | `0xfffffff0270e3708` | `69 → 69` | `2` | `state`, `t8110dart_read_dapf_reg`, `/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5ED78…`, `%s: dart %s:%s:%d: %s == NULL`, +5 more |
| … | … | … | … | _57 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 117)</i></summary>

##### `0xfffffff0270bb784` → `0xfffffff0270cbe18` (1172 → 1316 instrs — refs: 'UAT Global', '/arm-io/sgx', 'agx-address-space-mgmt-mode')
```diff
  0xfffffff0270bb7cc: str x0, [x8, #0x208]
- 0xfffffff0270bb7d0: cbz x0, 0xfffffff0270bc72c
+ 0xfffffff0270cbe64: cbz x0, 0xfffffff0270ccfb4
  0xfffffff0270bb7d8: ldr x19, [x8, #0x658]
- 0xfffffff0270bb7dc: cbz x19, 0xfffffff0270bc744
+ 0xfffffff0270cbe70: cbz x19, 0xfffffff0270ccfcc
  0xfffffff0270bb7fc: cmp w0, #0x1
- 0xfffffff0270bb800: b.ne 0xfffffff0270bc75c
+ 0xfffffff0270cbe94: b.ne 0xfffffff0270ccfe4
  0xfffffff0270bb83c: cmp w8, #0x4
- 0xfffffff0270bb840: b.ne 0xfffffff0270bc724
+ 0xfffffff0270cbed4: b.ne 0xfffffff0270ccf98
  0xfffffff0270bb870: cmp w8, #0x4
- 0xfffffff0270bb874: b.ne 0xfffffff0270bc724
+ 0xfffffff0270cbf08: b.ne 0xfffffff0270ccf98
  0xfffffff0270bb8c8: cmp w8, #0x4
- 0xfffffff0270bb8cc: b.ne 0xfffffff0270bc724
+ 0xfffffff0270cbf60: b.ne 0xfffffff0270ccf98
  0xfffffff0270bb8fc: cmp w8, #0x4
- 0xfffffff0270bb900: b.ne 0xfffffff0270bc724
+ 0xfffffff0270cbf94: b.ne 0xfffffff0270ccf98
  0xfffffff0270bb91c: adrp x9, 0xfffffff02709e000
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
+ 0xfffffff0270cc0dc: bl 0xfffffff0270f35c8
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
##### `0xfffffff0270b7aac` → `0xfffffff0270c7aac` (264 → 369 instrs — refs: 'uat_dekkerlock_lock', '%s: UAT Dekker lock acquisition timed out after %llu ns (spu', 'uat_dekker_gate_lock')
```diff
  0xfffffff0270b7ad4: cmp w20, #0x40
- 0xfffffff0270b7ad8: b.hs 0xfffffff0270b7ce0
+ 0xfffffff0270c7ad8: b.hs 0xfffffff0270c7e6c
  0xfffffff0270b7aec: ldr x8, [x21, #0x208]
- 0xfffffff0270b7af0: ldr x8, [x8, #0x138]
+ 0xfffffff0270c7af0: ldr x8, [x8, #0x148]
  0xfffffff0270b7b00: ldr w8, [x8, x9]
- 0xfffffff0270b7b04: cbnz w8, 0xfffffff0270b7d94
+ 0xfffffff0270c7b04: cbnz w8, 0xfffffff0270c7f20
  0xfffffff0270b7b08: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270b7b0c: cbz x8, 0xfffffff0270b7d2c
+ 0xfffffff0270c7b0c: cbz x8, 0xfffffff0270c7eb8
  0xfffffff0270b7b3c: cmp w10, #0x0
- 0xfffffff0270b7b40: b.ne 0xfffffff0270b7e6c
+ 0xfffffff0270c7b40: b.ne 0xfffffff0270c8010
  0xfffffff0270b7b4c: ldrb w10, [x9]
- 0xfffffff0270b7b50: tbz w10, #0x0, 0xfffffff0270b7d34
+ 0xfffffff0270c7b50: tbz w10, #0x0, 0xfffffff0270c7ec0
  0xfffffff0270b7b54: ldr x10, [x9, #0x8]
- 0xfffffff0270b7b58: tbz w10, #0x0, 0xfffffff0270b7d34
+ 0xfffffff0270c7b58: tbz w10, #0x0, 0xfffffff0270c7ec0
  0xfffffff0270b7b94: tbz w9, #0x0, 0xfffffff0270b7bac
- 0xfffffff0270b7b98: add x8, x8, #0x82
+ 0xfffffff0270c7b98: add x8, x8, #0x92
  0xfffffff0270b7bc8: tst w9, w10
- 0xfffffff0270b7bcc: b.eq 0xfffffff0270b7de8
+ 0xfffffff0270c7bcc: b.eq 0xfffffff0270c7f74
  0xfffffff0270b7bd0: ldr x9, [x21, #0x208]
- 0xfffffff0270b7bd4: ldrb w9, [x9, #0x1a0]
+ 0xfffffff0270c7bd4: ldrb w9, [x9, #0x1b0]
  0xfffffff0270b7bf8: cmp w8, #0x40
- 0xfffffff0270b7bfc: b.hs 0xfffffff0270b7e50
+ 0xfffffff0270c7bfc: b.hs 0xfffffff0270c7fdc
  0xfffffff0270b7c08: dsb oshnxs
- 0xfffffff0270b7c0c: ldr x8, [x21, #0x208]
- 0xfffffff0270b7c10: ldrb w9, [x8, #0x80]
- 0xfffffff0270b7c14: tbz w9, #0x0, 0xfffffff0270b7c30
- 0xfffffff0270b7c18: add x8, x8, #0x82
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
+ 0xfffffff0270c7d18: bl 0xfffffff027114f48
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
##### `0xfffffff0270b8454` → `0xfffffff0270c85f8` (203 → 309 instrs — refs: 'uat_dekkerlock_lock', '%s: UAT Dekker lock acquisition timed out after %llu ns (spu', 'uat_dekker_gate_lock')
```diff
  0xfffffff0270b848c: cmp w8, #0x1
- 0xfffffff0270b8490: b.ne 0xfffffff0270b85b8
+ 0xfffffff0270c8634: b.ne 0xfffffff0270c88b8
  0xfffffff0270b84b0: bl 0xfffffff0270b8780
- 0xfffffff0270b84b4: tbnz w0, #0x0, 0xfffffff0270b8634
+ 0xfffffff0270c8658: tbnz w0, #0x0, 0xfffffff0270c8934
  0xfffffff0270b84c8: ldr x9, [x9, #0x208]
- 0xfffffff0270b84cc: ldr x9, [x9, #0x1b8]
+ 0xfffffff0270c8670: ldr x9, [x9, #0x1c8]
  0xfffffff0270b84d0: cmp x8, x9
- 0xfffffff0270b84d4: b.eq 0xfffffff0270b8634
+ 0xfffffff0270c8678: b.eq 0xfffffff0270c8934
  0xfffffff0270b8514: ldr x8, [x8, #0x198]
- 0xfffffff0270b8518: cbz x8, 0xfffffff0270b86c0
+ 0xfffffff0270c86bc: cbz x8, 0xfffffff0270c89f4
  0xfffffff0270b8528: ldapr x10, [x9]
- 0xfffffff0270b852c: tbz w10, #0xb, 0xfffffff0270b86d8
+ 0xfffffff0270c86d0: tbz w10, #0xb, 0xfffffff0270c8a0c
  0xfffffff0270b8590: dsb oshnxs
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
+ 0xfffffff0270c8848: bl 0xfffffff027114f48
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
##### `0xfffffff0270ba804` → `0xfffffff0270cacf4` (191 → 296 instrs — refs: 'uat_dekkerlock_lock', '%s: UAT Dekker lock acquisition timed out after %llu ns (spu', 'uat_dekker_gate_lock')
```diff
  0xfffffff0270ba858: cmp w8, #0xfd
- 0xfffffff0270ba85c: b.ls 0xfffffff0270baac0
+ 0xfffffff0270cad4c: b.ls 0xfffffff0270cb154
  0xfffffff0270ba86c: ldr x8, [x23, #0x208]
- 0xfffffff0270ba870: ldrb w8, [x8, #0x1a1]
+ 0xfffffff0270cad60: ldrb w8, [x8, #0x1b1]
  0xfffffff0270ba88c: tst w11, w10
- 0xfffffff0270ba890: b.eq 0xfffffff0270ba994
+ 0xfffffff0270cad80: b.eq 0xfffffff0270cb010
  0xfffffff0270ba8bc: tst x9, #0x3
- 0xfffffff0270ba8c0: b.ne 0xfffffff0270ba9b0
+ 0xfffffff0270cadb0: b.ne 0xfffffff0270cb02c
  0xfffffff0270ba8f0: dsb oshnxs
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
+ 0xfffffff0270caef0: bl 0xfffffff027114f48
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
##### `0xfffffff0270f52a4` → `0xfffffff027105634` (306 → 325 instrs — refs: ' Hibernation Exit Panic: ')
```diff
  0xfffffff0270f52a4: pacibsp
- 0xfffffff0270f52a8: stp x29, x30, [sp, #-0x10]!
- 0xfffffff0270f52ac: mov x29, sp
+ 0xfffffff027105638: stp x24, x23, [sp, #-0x40]!
+ 0xfffffff02710563c: stp x22, x21, [sp, #0x10]
+ 0xfffffff027105640: stp x20, x19, [sp, #0x20]
+ 0xfffffff027105644: stp x29, x30, [sp, #0x30]
+ 0xfffffff027105648: add x29, sp, #0x30
+ 0xfffffff02710564c: mov x19, x4
+ 0xfffffff027105650: mov x20, x3
+ 0xfffffff027105654: mov x21, x2
+ 0xfffffff027105658: mov x22, x1
+ 0xfffffff02710565c: mov x23, x0
+ 0xfffffff027105660: mrs x24, TPIDRRO_EL0
+ 0xfffffff027105664: cbz x24, 0xfffffff027105694
+ 0xfffffff027105668: add x1, x24, #0x728
+ 0xfffffff02710566c: mov w0, #0x30
+ 0xfffffff027105670: bl 0xfffffff0270c7234
+ 0xfffffff027105674: add x1, x24, #0x758
+ 0xfffffff027105678: mov w0, #0x30
+ 0xfffffff02710567c: bl 0xfffffff0270c7234
+ 0xfffffff027105680: add x1, x24, #0x788
+ 0xfffffff027105684: mov w0, #0x20
+ 0xfffffff027105688: bl 0xfffffff0270c7234
  0xfffffff0270f52b0: b 0xfffffff0270f52b8
- 0xfffffff0270f52b4: add x0, x0, #0x1
- 0xfffffff0270f52b8: ldrb w8, [x0]
+ 0xfffffff027105690: add x23, x23, #0x1
+ 0xfffffff027105694: ldrb w8, [x23]
  0xfffffff0270f531c: str w8, [x9, #0x4]
- 0xfffffff0270f5320: sxtw x8, w1
+ 0xfffffff0271056fc: sxtw x8, w22
  0xfffffff0270f5408: b 0xfffffff0270f53cc
- 0xfffffff0270f540c: add x2, x2, #0x1
- 0xfffffff0270f5410: ldrb w8, [x2]
+ 0xfffffff0271057e8: add x21, x21, #0x1
+ 0xfffffff0271057ec: ldrb w8, [x21]
  0xfffffff0270f5550: b.eq 0xfffffff0270f55b8
- 0xfffffff0270f5554: lsr x10, x3, x8
+ 0xfffffff027105930: lsr x10, x20, x8
  ... (27 changed ops total, truncated)
```
##### `0xfffffff0270f5a94` → `0xfffffff027105e74` (187 → 187 instrs — refs: '/defaults', 'pmap-io-ranges', '(addr & SPTM_PAGE_MASK) == 0')
```diff
  0xfffffff0270f5d24: add x1, x1, #0xb55
+ 0xfffffff027106108: mov w0, #0x2b0
+ 0xfffffff02710610c: bl 0xfffffff0271055d4
+ 0xfffffff027106110: adrp x1, 0xfffffff027017000
+ 0xfffffff027106114: add x1, x1, #0xe2c
+ 0xfffffff027106118: mov w0, #0x2ba
+ 0xfffffff02710611c: bl 0xfffffff0271055d4
+ 0xfffffff027106120: adrp x1, 0xfffffff027017000
+ 0xfffffff027106124: add x1, x1, #0xe53
+ 0xfffffff027106128: mov w0, #0x2cd
+ 0xfffffff02710612c: bl 0xfffffff0271055d4
+ 0xfffffff027106130: adrp x1, 0xfffffff027017000
+ 0xfffffff027106134: add x1, x1, #0xde2
  0xfffffff0270f5d30: adrp x1, 0xfffffff027017000
- 0xfffffff0270f5d34: add x1, x1, #0xb72
- 0xfffffff0270f5d38: mov w0, #0x29a
- 0xfffffff0270f5d3c: bl 0xfffffff0270f5248
- 0xfffffff0270f5d40: adrp x1, 0xfffffff027017000
- 0xfffffff0270f5d44: add x1, x1, #0xb99
- 0xfffffff0270f5d48: mov w0, #0x2ad
- 0xfffffff0270f5d4c: bl 0xfffffff0270f5248
- 0xfffffff0270f5d50: adrp x1, 0xfffffff027017000
  0xfffffff0270f5d54: add x1, x1, #0xb28
- 0xfffffff0270f5d58: mov w0, #0x270
- 0xfffffff0270f5d5c: bl 0xfffffff0270f5248
- 0xfffffff0270f5d60: adrp x1, 0xfffffff027017000
- 0xfffffff0270f5d64: add x1, x1, #0xb28
- 0xfffffff0270f5d68: mov w0, #0x275
+ 0xfffffff027106148: mov w0, #0x295
  0xfffffff0270f5d74: add x1, x1, #0xb47
- 0xfffffff0270f5d78: mov w0, #0x27b
+ 0xfffffff027106158: mov w0, #0x29b
```
##### `0xfffffff0270d593c` → `0xfffffff0270e62a8` (571 → 530 instrs — refs: 'pte->raw', 'cur_dva', 'sid')
```diff
  0xfffffff0270d593c: pacibsp
- 0xfffffff0270d5940: sub sp, sp, #0x120
- 0xfffffff0270d5944: stp x28, x27, [sp, #0xc0]
- 0xfffffff0270d5948: stp x26, x25, [sp, #0xd0]
- 0xfffffff0270d594c: stp x24, x23, [sp, #0xe0]
- 0xfffffff0270d5950: stp x22, x21, [sp, #0xf0]
- 0xfffffff0270d5954: stp x20, x19, [sp, #0x100]
- 0xfffffff0270d5958: stp x29, x30, [sp, #0x110]
- 0xfffffff0270d595c: add x29, sp, #0x110
- 0xfffffff0270d5960: and x20, x0, #0xff
+ 0xfffffff0270e62ac: sub sp, sp, #0x110
+ 0xfffffff0270e62b0: stp x28, x27, [sp, #0xb0]
+ 0xfffffff0270e62b4: stp x26, x25, [sp, #0xc0]
+ 0xfffffff0270e62b8: stp x24, x23, [sp, #0xd0]
+ 0xfffffff0270e62bc: stp x22, x21, [sp, #0xe0]
+ 0xfffffff0270e62c0: stp x20, x19, [sp, #0xf0]
+ 0xfffffff0270e62c4: stp x29, x30, [sp, #0x100]
+ 0xfffffff0270e62c8: add x29, sp, #0x100
+ 0xfffffff0270e62cc: and x24, x0, #0xff
  0xfffffff0270d5968: add x8, x8, #0x960
- 0xfffffff0270d596c: ldrh w0, [x8, x20, lsl #1]
+ 0xfffffff0270e62d8: ldrh w0, [x8, x24, lsl #1]
  0xfffffff0270d5974: cmp w0, w8
- 0xfffffff0270d5978: b.eq 0xfffffff0270d5ea4
- 0xfffffff0270d597c: mov x27, x4
+ 0xfffffff0270e62e4: b.eq 0xfffffff0270e676c
+ 0xfffffff0270e62e8: mov x28, x4
  0xfffffff0270d5984: mov x19, x2
- 0xfffffff0270d5988: mov x21, x1
+ 0xfffffff0270e62f4: mov x26, x1
  0xfffffff0270d598c: bl 0xfffffff0270ef464
- 0xfffffff0270d5990: ldr x24, [x0, #0x10]
- 0xfffffff0270d5994: ldrb w8, [x24, #0xc18]
- 0xfffffff0270d5998: cbz w8, 0xfffffff0270d5ed8
- 0xfffffff0270d599c: ldrb w8, [x24, #0xc2a]
+ 0xfffffff0270e62fc: ldr x27, [x0, #0x10]
+ 0xfffffff0270e6300: ldrb w8, [x27, #0xc18]
+ 0xfffffff0270e6304: cbz w8, 0xfffffff0270e67a0
+ 0xfffffff0270e6308: ldrb w8, [x27, #0xc2a]
  0xfffffff0270d59c8: csel x8, x16, x8, ne
- 0xfffffff0270d59cc: and w1, w21, #0xff
- 0xfffffff0270d59d0: mov x0, x24
+ 0xfffffff0270e6338: and w1, w26, #0xff
+ 0xfffffff0270e633c: mov x0, x27
  ... (19 changed ops total, truncated)
```
##### `0xfffffff0270f3190` → `0xfffffff027103a88` (2094 → 1747 instrs — refs: '/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5', 'Could not find device tree in handoff region', '!(io_range->flags & HIB_PHYS_RANGE_FLAG_PROHIBITED)')
```diff
  0xfffffff0270f3190: pacibsp
- 0xfffffff0270f3194: stp x28, x27, [sp, #-0x60]!
- 0xfffffff0270f3198: stp x26, x25, [sp, #0x10]
- 0xfffffff0270f319c: stp x24, x23, [sp, #0x20]
- 0xfffffff0270f31a0: stp x22, x21, [sp, #0x30]
- 0xfffffff0270f31a4: stp x20, x19, [sp, #0x40]
- 0xfffffff0270f31a8: stp x29, x30, [sp, #0x50]
- 0xfffffff0270f31ac: add x29, sp, #0x50
- 0xfffffff0270f31b0: sub sp, sp, #0x1f0
- 0xfffffff0270f31b4: ubfiz x19, x0, #14, #32
- 0xfffffff0270f31b8: ldr w8, [x19, #0x64c]
- 0xfffffff0270f31bc: ldr w9, [x19, #0x20]
+ 0xfffffff027103a8c: sub sp, sp, #0x1d0
+ 0xfffffff027103a90: stp x28, x27, [sp, #0x170]
+ 0xfffffff027103a94: stp x26, x25, [sp, #0x180]
+ 0xfffffff027103a98: stp x24, x23, [sp, #0x190]
+ 0xfffffff027103a9c: stp x22, x21, [sp, #0x1a0]
+ 0xfffffff027103aa0: stp x20, x19, [sp, #0x1b0]
+ 0xfffffff027103aa4: stp x29, x30, [sp, #0x1c0]
+ 0xfffffff027103aa8: add x29, sp, #0x1c0
+ 0xfffffff027103aac: ubfiz x20, x0, #14, #32
+ 0xfffffff027103ab0: ldr w8, [x20, #0x64c]
+ 0xfffffff027103ab4: ldr w9, [x20, #0x20]
  0xfffffff0270f31c0: lsl w9, w9, #14
- 0xfffffff0270f31c4: add x8, x8, x19
+ 0xfffffff027103abc: add x8, x8, x20
  0xfffffff0270f31cc: add x22, x8, #0x650
- 0xfffffff0270f31d0: ldr w9, [x19, #0x88]
- 0xfffffff0270f31d4: ldr w8, [x19, #0x30]
- 0xfffffff0270f31d8: ldr x3, [x19, #0x8]
+ 0xfffffff027103ac8: ldr w9, [x20, #0x88]
+ 0xfffffff027103acc: ldr w8, [x20, #0x30]
+ 0xfffffff027103ad0: ldr x3, [x20, #0x8]
  0xfffffff0270f31dc: add x21, x22, x9
- 0xfffffff0270f31e0: sub x9, x21, x19
+ 0xfffffff027103ad8: sub x9, x21, x20
  0xfffffff0270f31e8: cmp x3, x9
- 0xfffffff0270f31ec: b.ls 0xfffffff0270f4fbc
- 0xfffffff0270f31f0: adds x9, x19, x3
- 0xfffffff0270f31f4: b.hs 0xfffffff0270f4f90
+ 0xfffffff027103ae4: b.ls 0xfffffff027105348
+ 0xfffffff027103ae8: adds x9, x20, x3
+ 0xfffffff027103aec: b.hs 0xfffffff02710531c
  ... (19 changed ops total, truncated)
```
##### `0xfffffff0270f8908` → `0xfffffff0271093cc` (784 → 948 instrs — refs: 'sptm_last_phys', 'sptm_first_phys', 'paddr')
```diff
  0xfffffff0270f8908: pacibsp
- 0xfffffff0270f890c: sub sp, sp, #0xb0
- 0xfffffff0270f8910: stp x28, x27, [sp, #0x50]
- 0xfffffff0270f8914: stp x26, x25, [sp, #0x60]
- 0xfffffff0270f8918: stp x24, x23, [sp, #0x70]
- 0xfffffff0270f891c: stp x22, x21, [sp, #0x80]
- 0xfffffff0270f8920: stp x20, x19, [sp, #0x90]
- 0xfffffff0270f8924: stp x29, x30, [sp, #0xa0]
- 0xfffffff0270f8928: add x29, sp, #0xa0
+ 0xfffffff0271093d0: sub sp, sp, #0xc0
+ 0xfffffff0271093d4: stp x28, x27, [sp, #0x60]
+ 0xfffffff0271093d8: stp x26, x25, [sp, #0x70]
+ 0xfffffff0271093dc: stp x24, x23, [sp, #0x80]
+ 0xfffffff0271093e0: stp x22, x21, [sp, #0x90]
+ 0xfffffff0271093e4: stp x20, x19, [sp, #0xa0]
+ 0xfffffff0271093e8: stp x29, x30, [sp, #0xb0]
+ 0xfffffff0271093ec: add x29, sp, #0xb0
  0xfffffff0270f8af8: blraa x8, x17
- 0xfffffff0270f8afc: adrp x12, 0xfffffff02709e000
- 0xfffffff0270f8b00: ldr x8, [x12, #0x208]
+ 0xfffffff0271095c0: adrp x11, 0xfffffff0270ae000
+ 0xfffffff0271095c4: ldr x8, [x11, #0x208]
  0xfffffff0270f8b48: ldrh w9, [x19, #0x6]
- 0xfffffff0270f8b4c: ands w11, w9, #0xc000
+ 0xfffffff027109610: ands w10, w9, #0xc000
  0xfffffff0270f8bb8: cmp w9, #0x3
- 0xfffffff0270f8bbc: b.ne 0xfffffff0270f94ec
+ 0xfffffff027109680: b.ne 0xfffffff02710a228
  0xfffffff0270f8bc0: ldrh w8, [x8, #0x4]
- 0xfffffff0270f8bc4: cbz w8, 0xfffffff0270f94ec
+ 0xfffffff027109688: cbz w8, 0xfffffff02710a228
  0xfffffff0270f8bcc: cmp w8, #0x1
- 0xfffffff0270f8bd0: b.ne 0xfffffff0270f94ec
+ 0xfffffff027109694: b.ne 0xfffffff02710a228
  0xfffffff0270f8cdc: tbnz w8, #0x1f, 0xfffffff0270f8cec
- 0xfffffff0270f8ce0: mov x28, x12
+ 0xfffffff0271097a4: mov x28, x11
  0xfffffff0270f8ce8: b 0xfffffff0270f8cf4
- 0xfffffff0270f8cec: mov x28, x12
+ 0xfffffff0271097b0: mov x28, x11
  ... (16 changed ops total, truncated)
```
##### `0xfffffff0270b9530` → `0xfffffff0270c987c` (218 → 323 instrs — refs: 'uat_dekkerlock_lock', '%s: UAT Dekker lock acquisition timed out after %llu ns (spu', 'uat_dekker_gate_lock')
```diff
  0xfffffff0270b9558: ldrb w8, [x8, #0x319]
- 0xfffffff0270b955c: tbnz w8, #0x0, 0xfffffff0270b9858
+ 0xfffffff0270c98a8: tbnz w8, #0x0, 0xfffffff0270c9d48
  0xfffffff0270b9568: bl 0xfffffff0270cc190
- 0xfffffff0270b956c: ldp x9, x22, [x0, #0x28]
- 0xfffffff0270b9570: cmp x9, x22
- 0xfffffff0270b9574: b.hs 0xfffffff0270b979c
+ 0xfffffff0270c98b8: ldp x9, x23, [x0, #0x28]
+ 0xfffffff0270c98bc: cmp x9, x23
+ 0xfffffff0270c98c0: b.hs 0xfffffff0270c9c74
  0xfffffff0270b9580: add x24, x9, #0x1
- 0xfffffff0270b9584: neg x25, x22
+ 0xfffffff0270c98d0: neg x25, x23
  0xfffffff0270b958c: mov w26, #0x1
- 0xfffffff0270b9590: adrp x23, 0xfffffff02709e000
+ 0xfffffff0270c98dc: adrp x22, 0xfffffff0270ae000
  0xfffffff0270b9610: cbz x9, 0xfffffff0270b95a4
- 0xfffffff0270b9614: ldr x9, [x23, #0x208]
- 0xfffffff0270b9618: ldr x9, [x9, #0x1b8]
+ 0xfffffff0270c9960: ldr x9, [x22, #0x208]
+ 0xfffffff0270c9964: ldr x9, [x9, #0x1c8]
  0xfffffff0270b9640: b 0xfffffff0270b95a4
- 0xfffffff0270b9644: ldr x8, [x23, #0x208]
- 0xfffffff0270b9648: ldrb w8, [x8, #0x1a1]
+ 0xfffffff0270c9990: ldr x8, [x22, #0x208]
+ 0xfffffff0270c9994: ldrb w8, [x8, #0x1b1]
  0xfffffff0270b9680: mov w19, #0x1
- 0xfffffff0270b9684: b 0xfffffff0270b974c
+ 0xfffffff0270c99d0: b 0xfffffff0270c9bf0
  0xfffffff0270b968c: tbz w8, #0x0, 0xfffffff0270b9738
- 0xfffffff0270b9690: lsl x20, x22, #14
+ 0xfffffff0270c99dc: lsl x20, x23, #14
  0xfffffff0270b96b8: b.hi 0xfffffff0270b9740
- 0xfffffff0270b96bc: ldr x8, [x23, #0x208]
- 0xfffffff0270b96c0: ldr x10, [x8, #0x138]
+ 0xfffffff0270c9a08: ldr x8, [x22, #0x208]
+ 0xfffffff0270c9a0c: ldr x10, [x8, #0x148]
  0xfffffff0270b96d0: ldr w11, [x8]
- 0xfffffff0270b96d4: cbnz w11, 0xfffffff0270b97dc
+ 0xfffffff0270c9a20: cbnz w11, 0xfffffff0270c9cb4
  ... (15 changed ops total, truncated)
```
##### `0xfffffff0270d68f8` → `0xfffffff0270e71c0` (1059 → 1059 instrs — refs: 'addr', 't8110dart.c', 't8110dart_addr_to_te_phy')
```diff
  0xfffffff0270d6fe8: add x8, x8, #0x8d6
- 0xfffffff0270d6fec: mov w9, #0x1b03
+ 0xfffffff0270e78b4: mov w9, #0x1b16
  0xfffffff0270d7184: add x8, x8, #0x4a9
- 0xfffffff0270d7188: mov w9, #0xfb1
+ 0xfffffff0270e7a50: mov w9, #0xfbb
  0xfffffff0270d71e4: add x8, x8, #0x4a9
- 0xfffffff0270d71e8: mov w9, #0xf96
+ 0xfffffff0270e7ab0: mov w9, #0xfa0
  0xfffffff0270d7224: add x8, x8, #0x4a9
- 0xfffffff0270d7228: mov w9, #0xf9b
+ 0xfffffff0270e7af0: mov w9, #0xfa5
  0xfffffff0270d7264: add x8, x8, #0x4a9
- 0xfffffff0270d7268: mov w9, #0xfa4
+ 0xfffffff0270e7b30: mov w9, #0xfae
  0xfffffff0270d72a4: add x8, x8, #0x4a9
- 0xfffffff0270d72a8: mov w9, #0xfad
+ 0xfffffff0270e7b70: mov w9, #0xfb7
  0xfffffff0270d7318: add x8, x8, #0x4a9
- 0xfffffff0270d731c: mov w9, #0xffa
+ 0xfffffff0270e7be4: mov w9, #0x1004
  0xfffffff0270d738c: add x8, x8, #0x4a9
- 0xfffffff0270d7390: mov w9, #0x1021
+ 0xfffffff0270e7c58: mov w9, #0x102b
  0xfffffff0270d73ec: add x8, x8, #0x4a9
- 0xfffffff0270d73f0: mov w9, #0x1006
+ 0xfffffff0270e7cb8: mov w9, #0x1010
  0xfffffff0270d7478: add x10, x10, #0x49d
- 0xfffffff0270d747c: mov w11, #0x1016
+ 0xfffffff0270e7d44: mov w11, #0x1020
  0xfffffff0270d7590: add x8, x8, #0x4a9
- 0xfffffff0270d7594: mov w9, #0xf35
+ 0xfffffff0270e7e5c: mov w9, #0xf3f
  0xfffffff0270d765c: add x8, x8, #0x4b1
- 0xfffffff0270d7660: mov w9, #0xf3d
+ 0xfffffff0270e7f28: mov w9, #0xf47
  0xfffffff0270d76cc: add x8, x8, #0x8d6
- 0xfffffff0270d76d0: mov w9, #0x1b0f
+ 0xfffffff0270e7f98: mov w9, #0x1b22
  0xfffffff0270d7724: add x8, x8, #0x4a9
- 0xfffffff0270d7728: mov w9, #0xf59
+ 0xfffffff0270e7ff0: mov w9, #0xf63
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270d9918` → `0xfffffff0270ea1e0` (1045 → 1045 instrs — refs: '/chosen', 'debug-enabled', 'dart-clock-protection')
```diff
  0xfffffff0270da68c: retab
- 0xfffffff0270da690: mov w8, #0xb19
+ 0xfffffff0270eaf58: mov w8, #0xb23
  0xfffffff0270da69c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270da6a0: add x10, x10, #0x3e9
+ 0xfffffff0270eaf68: add x10, x10, #0x60f
  0xfffffff0270da6b8: stp x0, x20, [sp, #0x20]
- 0xfffffff0270da6bc: mov w8, #0xb1e
+ 0xfffffff0270eaf84: mov w8, #0xb28
  0xfffffff0270da6d0: adrp x10, 0xfffffff02700b000
- 0xfffffff0270da6d4: add x10, x10, #0x3e9
+ 0xfffffff0270eaf9c: add x10, x10, #0x60f
  0xfffffff0270da6ec: stp x0, x21, [sp, #0x20]
- 0xfffffff0270da6f0: mov w8, #0xb76
+ 0xfffffff0270eafb8: mov w8, #0xb80
  0xfffffff0270da6fc: adrp x10, 0xfffffff02700b000
- 0xfffffff0270da700: add x10, x10, #0x3e9
+ 0xfffffff0270eafc8: add x10, x10, #0x60f
  0xfffffff0270da714: bl 0xfffffff0271041f4
- 0xfffffff0270da718: mov w8, #0xb25
+ 0xfffffff0270eafe0: mov w8, #0xb2f
  0xfffffff0270da724: adrp x10, 0xfffffff02700b000
- 0xfffffff0270da728: add x10, x10, #0x3e9
+ 0xfffffff0270eaff0: add x10, x10, #0x60f
  0xfffffff0270da73c: bl 0xfffffff0271041f4
- 0xfffffff0270da740: mov w8, #0xb38
+ 0xfffffff0270eb008: mov w8, #0xb42
  0xfffffff0270da74c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270da750: add x10, x10, #0x3e9
+ 0xfffffff0270eb018: add x10, x10, #0x60f
  0xfffffff0270da774: adrp x10, 0xfffffff02700b000
- 0xfffffff0270da778: add x10, x10, #0x3e9
+ 0xfffffff0270eb040: add x10, x10, #0x60f
  0xfffffff0270da7a4: adrp x10, 0xfffffff02700b000
- 0xfffffff0270da7a8: add x10, x10, #0x3e9
+ 0xfffffff0270eb070: add x10, x10, #0x60f
  0xfffffff0270da7cc: adrp x10, 0xfffffff02700b000
- 0xfffffff0270da7d0: add x10, x10, #0x3e9
+ 0xfffffff0270eb098: add x10, x10, #0x60f
  0xfffffff0270da7f4: adrp x10, 0xfffffff02700b000
- 0xfffffff0270da7f8: add x10, x10, #0x3e9
+ 0xfffffff0270eb0c0: add x10, x10, #0x60f
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270da96c` → `0xfffffff0270eb234` (3351 → 3363 instrs — refs: 'dart-id', 'name', 'dart-sep')
```diff
  0xfffffff0270da99c: stur x8, [x29, #-0x60]
- 0xfffffff0270da9a0: cbz x1, 0xfffffff0270dd594
+ 0xfffffff0270eb268: cbz x1, 0xfffffff0270ede68
  0xfffffff0270da9d8: cmp w0, #0x1
- 0xfffffff0270da9dc: b.ne 0xfffffff0270dd5b0
+ 0xfffffff0270eb2a4: b.ne 0xfffffff0270ede84
  0xfffffff0270da9e4: cmp w8, #0x4
- 0xfffffff0270da9e8: b.ne 0xfffffff0270dd5dc
+ 0xfffffff0270eb2b0: b.ne 0xfffffff0270edeb0
  0xfffffff0270da9f4: cmp w21, #0x100
- 0xfffffff0270da9f8: b.hs 0xfffffff0270dd610
+ 0xfffffff0270eb2c0: b.hs 0xfffffff0270edee4
  0xfffffff0270daa08: cmn w8, #0x1
- 0xfffffff0270daa0c: b.ne 0xfffffff0270dd640
+ 0xfffffff0270eb2d4: b.ne 0xfffffff0270edf14
  0xfffffff0270daa2c: cmp w0, #0x1
- 0xfffffff0270daa30: b.ne 0xfffffff0270dd66c
+ 0xfffffff0270eb2f8: b.ne 0xfffffff0270edf40
  0xfffffff0270daa4c: ldr x9, [x11, #0x2c8]
- 0xfffffff0270daa50: cbz x9, 0xfffffff0270dd6a0
+ 0xfffffff0270eb318: cbz x9, 0xfffffff0270edf74
  0xfffffff0270daa60: cmp x8, x10
- 0xfffffff0270daa64: b.lo 0xfffffff0270dd6a0
+ 0xfffffff0270eb32c: b.lo 0xfffffff0270edf74
  0xfffffff0270dab50: ldrb w8, [x19, #0xc33]
- 0xfffffff0270dab54: tbnz w8, #0x0, 0xfffffff0270dd94c
+ 0xfffffff0270eb41c: tbnz w8, #0x0, 0xfffffff0270ee220
  0xfffffff0270dab8c: cmn w0, #0x1
- 0xfffffff0270dab90: b.eq 0xfffffff0270dd698
+ 0xfffffff0270eb458: b.eq 0xfffffff0270edf6c
  0xfffffff0270dab98: cmp w8, #0x4
- 0xfffffff0270dab9c: b.ne 0xfffffff0270dd534
+ 0xfffffff0270eb464: b.ne 0xfffffff0270ede08
  0xfffffff0270dac1c: ldrb w8, [x19, #0xc1b]
- 0xfffffff0270dac20: tbnz w8, #0x0, 0xfffffff0270dd998
+ 0xfffffff0270eb4e8: tbnz w8, #0x0, 0xfffffff0270ee26c
  0xfffffff0270dac8c: cmp w8, #0x10
- 0xfffffff0270dac90: b.ne 0xfffffff0270dd9c0
+ 0xfffffff0270eb558: b.ne 0xfffffff0270ee294
  0xfffffff0270dad1c: cmp w8, #0x4
- 0xfffffff0270dad20: b.ne 0xfffffff0270dd534
+ 0xfffffff0270eb5e8: b.ne 0xfffffff0270ede08
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270f5ef0` → `0xfffffff0271062d0` (144 → 145 instrs — refs: '/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5', ' Assertion failed: ', 'IS_PTE_INVALID(table_base[index + i])')
```diff
  0xfffffff0270f5f14: str x5, [sp, #0x8]
- 0xfffffff0270f5f18: cbz x0, 0xfffffff0270f60f0
+ 0xfffffff0271062f8: cbz x0, 0xfffffff0271064d4
  0xfffffff0270f5f20: tst x4, #0x3fff
- 0xfffffff0270f5f24: b.ne 0xfffffff0270f6100
+ 0xfffffff027106304: b.ne 0xfffffff0271064e4
  0xfffffff0270f5f28: ldr x8, [x0, #0x10]
- 0xfffffff0270f5f2c: cbnz x8, 0xfffffff0270f6110
+ 0xfffffff02710630c: cbnz x8, 0xfffffff0271064f4
  0xfffffff0270f5f3c: ldr x27, [x0, x8]
- 0xfffffff0270f5f40: cbz x27, 0xfffffff0270f6120
+ 0xfffffff027106320: cbz x27, 0xfffffff027106504
  0xfffffff0270f5fa4: cmp x28, #0x3
- 0xfffffff0270f5fa8: b.eq 0xfffffff0270f60c0
+ 0xfffffff027106388: b.eq 0xfffffff0271064a4
  0xfffffff0270f5fb4: cmp x9, #0x1
- 0xfffffff0270f5fb8: b.eq 0xfffffff0270f60d0
+ 0xfffffff027106398: b.eq 0xfffffff0271064b4
  0xfffffff0270f5fd0: tst x0, #0x3fff
- 0xfffffff0270f5fd4: b.ne 0xfffffff0270f60e0
+ 0xfffffff0271063b4: b.ne 0xfffffff0271064c4
  0xfffffff0270f6074: retab
+ 0xfffffff027106458: bl 0xfffffff027106514
  0xfffffff0270f6078: adrp x0, 0xfffffff027016000
- 0xfffffff0270f607c: add x0, x0, #0xdcc
+ 0xfffffff027106460: add x0, x0, #0x46
  0xfffffff0270f6088: bl 0xfffffff0270f6178
- 0xfffffff0270f608c: mov w0, #0x540
+ 0xfffffff027106470: mov w0, #0x560
  0xfffffff0270f60c4: add x1, x1, #0xe29
- 0xfffffff0270f60c8: mov w0, #0x558
+ 0xfffffff0271064ac: mov w0, #0x578
  0xfffffff0270f60d4: add x1, x1, #0xe42
- 0xfffffff0270f60d8: mov w0, #0x562
+ 0xfffffff0271064bc: mov w0, #0x582
  0xfffffff0270f60e4: add x1, x1, #0xe98
- 0xfffffff0270f60e8: mov w0, #0x568
+ 0xfffffff0271064cc: mov w0, #0x588
  0xfffffff0270f60f4: add x1, x1, #0xda4
- 0xfffffff0270f60f8: mov w0, #0x509
+ 0xfffffff0271064dc: mov w0, #0x529
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270f6324` → `0xfffffff02710675c` (1822 → 2240 instrs — refs: 'key-sptm-ctrr', 'key-xnu-ctrr', 'key-exclave-original')
```diff
  0xfffffff0270f6340: add x29, sp, #0x50
- 0xfffffff0270f6344: sub sp, sp, #0x110
+ 0xfffffff02710677c: sub sp, sp, #0x190
  0xfffffff0270f6354: stur x8, [x29, #-0x60]
- 0xfffffff0270f6358: mrs x27, TPIDRRO_EL0
- 0xfffffff0270f635c: cbz x27, 0xfffffff0270f7c54
+ 0xfffffff027106790: mrs x22, TPIDRRO_EL0
+ 0xfffffff027106794: cbz x22, 0xfffffff0271086f4
  0xfffffff0270f6360: mov x23, x0
- 0xfffffff0270f6364: ldp x9, x8, [x27, #0x18]
+ 0xfffffff02710679c: ldp x9, x8, [x22, #0x18]
  0xfffffff0270f63a4: str w8, [x9, #0x4]
- 0xfffffff0270f63a8: ldr x22, [x27, #0x70]
- 0xfffffff0270f63ac: mov x0, x22
+ 0xfffffff0271067e0: ldr x27, [x22, #0x70]
+ 0xfffffff0271067e4: mov x0, x27
  0xfffffff0270f63f0: add x1, x1, #0x168
- 0xfffffff0270f63f4: add x0, x22, #0x1e4
+ 0xfffffff02710682c: add x0, x27, #0x1e4
  0xfffffff0270f63fc: bl 0xfffffff0270b2164
- 0xfffffff0270f6400: cbz w0, 0xfffffff0270f7e58
+ 0xfffffff027106838: cbz w0, 0xfffffff027108908
  0xfffffff0270f6408: add x1, x1, #0x168
- 0xfffffff0270f640c: add x0, x22, #0x214
+ 0xfffffff027106844: add x0, x27, #0x214
  0xfffffff0270f6414: bl 0xfffffff0270b2164
- 0xfffffff0270f6418: cbz w0, 0xfffffff0270f7e68
+ 0xfffffff027106850: cbz w0, 0xfffffff027108918
  0xfffffff0270f6420: add x1, x1, #0x168
- 0xfffffff0270f6424: add x0, x22, #0x244
+ 0xfffffff02710685c: add x0, x27, #0x244
  0xfffffff0270f642c: bl 0xfffffff0270b2164
- 0xfffffff0270f6430: cbz w0, 0xfffffff0270f7e78
+ 0xfffffff027106868: cbz w0, 0xfffffff027108928
  0xfffffff0270f6438: add x1, x1, #0x168
- 0xfffffff0270f643c: add x0, x22, #0x274
+ 0xfffffff027106874: add x0, x27, #0x274
  0xfffffff0270f6444: bl 0xfffffff0270b2164
- 0xfffffff0270f6448: cbz w0, 0xfffffff0270f7e88
+ 0xfffffff027106880: cbz w0, 0xfffffff027108938
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270f7f9c` → `0xfffffff027108a5c` (244 → 244 instrs — refs: 'result.status == 0', '(src != NULL) && (wkdm_scratch != NULL)', 'compressed_size > 0')
```diff
  0xfffffff0270f81ec: add x1, x1, #0x4b4
- 0xfffffff0270f81f0: mov w0, #0xb2d
+ 0xfffffff027108cb0: mov w0, #0xb34
  0xfffffff0270f8294: add x1, x1, #0x370
- 0xfffffff0270f8298: mov w0, #0xb6b
+ 0xfffffff027108d58: mov w0, #0xb72
  0xfffffff0270f82a4: add x1, x1, #0x398
- 0xfffffff0270f82a8: mov w0, #0xb6c
+ 0xfffffff027108d68: mov w0, #0xb73
  0xfffffff0270f82b4: add x1, x1, #0x3ac
- 0xfffffff0270f82b8: mov w0, #0xb75
+ 0xfffffff027108d78: mov w0, #0xb7c
  0xfffffff0270f82c4: add x1, x1, #0x3c5
- 0xfffffff0270f82c8: mov w0, #0xb79
+ 0xfffffff027108d88: mov w0, #0xb80
  0xfffffff0270f82e0: add x1, x1, #0x3ef
- 0xfffffff0270f82e4: mov w0, #0xb8b
+ 0xfffffff027108da4: mov w0, #0xb92
  0xfffffff0270f82f0: add x1, x1, #0x60f
- 0xfffffff0270f82f4: mov w0, #0x1ce
+ 0xfffffff027108db4: mov w0, #0x1ee
  0xfffffff0270f8300: add x1, x1, #0x62b
- 0xfffffff0270f8304: mov w0, #0x1cf
+ 0xfffffff027108dc4: mov w0, #0x1ef
  0xfffffff0270f8310: add x1, x1, #0x647
- 0xfffffff0270f8314: mov w0, #0x1d0
+ 0xfffffff027108dd4: mov w0, #0x1f0
  0xfffffff0270f8320: add x1, x1, #0x435
- 0xfffffff0270f8324: mov w0, #0xb0c
+ 0xfffffff027108de4: mov w0, #0xb13
  0xfffffff0270f8330: add x1, x1, #0x469
- 0xfffffff0270f8334: mov w0, #0xb1b
+ 0xfffffff027108df4: mov w0, #0xb22
  0xfffffff0270f8340: add x1, x1, #0x48b
- 0xfffffff0270f8344: mov w0, #0xb1c
+ 0xfffffff027108e04: mov w0, #0xb23
  0xfffffff0270f8350: add x1, x1, #0x55f
- 0xfffffff0270f8354: mov w0, #0xb7f
+ 0xfffffff027108e14: mov w0, #0xb86
  0xfffffff0270f8360: add x1, x1, #0xb09
- 0xfffffff0270f8364: mov w0, #0x164
+ 0xfffffff027108e24: mov w0, #0x184
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270d2eb0` → `0xfffffff0270e381c` (1673 → 1673 instrs — refs: 'state->power_state', 'dart_id', 't8110dart.c')
```diff
  0xfffffff0270d2f54: add x9, x9, #0x4a9
- 0xfffffff0270d2f58: mov w10, #0x1814
+ 0xfffffff0270e38c4: mov w10, #0x1827
  0xfffffff0270d4258: str x8, [sp, #0x20]
- 0xfffffff0270d425c: mov w8, #0x1a5a
+ 0xfffffff0270e4bc8: mov w8, #0x1a6d
  0xfffffff0270d4268: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d426c: add x10, x10, #0x3e9
+ 0xfffffff0270e4bd8: add x10, x10, #0x60f
  0xfffffff0270d46c8: str x8, [sp, #0x20]
- 0xfffffff0270d46cc: mov w8, #0x1465
+ 0xfffffff0270e5038: mov w8, #0x1478
  0xfffffff0270d46d8: b 0xfffffff0270d4268
- 0xfffffff0270d46dc: mov w8, #0x1466
+ 0xfffffff0270e5048: mov w8, #0x1479
  0xfffffff0270d46e8: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d46ec: add x10, x10, #0x3e9
+ 0xfffffff0270e5058: add x10, x10, #0x60f
  0xfffffff0270d4700: bl 0xfffffff0271041f4
- 0xfffffff0270d4704: mov w8, #0x1469
+ 0xfffffff0270e5070: mov w8, #0x147c
  0xfffffff0270d4710: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d4714: add x10, x10, #0x3e9
+ 0xfffffff0270e5080: add x10, x10, #0x60f
  0xfffffff0270d47e0: add x9, x9, #0x2b5
- 0xfffffff0270d47e4: mov w11, #0x1640
+ 0xfffffff0270e5150: mov w11, #0x1653
  0xfffffff0270d484c: add x10, x10, #0x453
- 0xfffffff0270d4850: mov w11, #0x1463
+ 0xfffffff0270e51bc: mov w11, #0x1476
  0xfffffff0270d489c: add x8, x8, #0x440
- 0xfffffff0270d48a0: mov w11, #0x180f
+ 0xfffffff0270e520c: mov w11, #0x1822
```
##### `0xfffffff0270d8648` → `0xfffffff0270e8f10` (700 → 700 instrs — refs: 'target_level', 'level', 'tte->raw')
```diff
  0xfffffff0270d8c14: add x8, x8, #0x2e8
- 0xfffffff0270d8c18: mov w9, #0xe35
+ 0xfffffff0270e94e0: mov w9, #0xe3f
  0xfffffff0270d8cec: add x8, x8, #0x4a9
- 0xfffffff0270d8cf0: mov w9, #0xdb1
+ 0xfffffff0270e95b8: mov w9, #0xdbb
  0xfffffff0270d8db4: add x8, x8, #0x4b1
- 0xfffffff0270d8db8: mov w9, #0xdb9
+ 0xfffffff0270e9680: mov w9, #0xdc3
  0xfffffff0270d8dcc: add x8, x8, #0x8d6
- 0xfffffff0270d8dd0: mov w9, #0x1b0f
+ 0xfffffff0270e9698: mov w9, #0x1b22
  0xfffffff0270d8e80: add x10, x10, #0x4a9
- 0xfffffff0270d8e84: mov w11, #0xdd3
+ 0xfffffff0270e974c: mov w11, #0xddd
  0xfffffff0270d8ef8: add x10, x10, #0x4b1
- 0xfffffff0270d8efc: mov w11, #0xdd7
+ 0xfffffff0270e97c4: mov w11, #0xde1
  0xfffffff0270d8f4c: add x10, x10, #0x4a9
- 0xfffffff0270d8f50: mov w11, #0xddb
+ 0xfffffff0270e9818: mov w11, #0xde5
  0xfffffff0270d9014: add x8, x8, #0x2e8
- 0xfffffff0270d9018: mov w9, #0xdf3
+ 0xfffffff0270e98e0: mov w9, #0xdfd
  0xfffffff0270d9044: add x8, x8, #0x8d6
- 0xfffffff0270d9048: mov w9, #0x1b03
+ 0xfffffff0270e9910: mov w9, #0x1b16
  0xfffffff0270d90c4: add x8, x8, #0x4a9
- 0xfffffff0270d90c8: mov w9, #0xe1b
+ 0xfffffff0270e9990: mov w9, #0xe25
  0xfffffff0270d912c: add x8, x8, #0x2b5
- 0xfffffff0270d9130: mov w9, #0xdbd
+ 0xfffffff0270e99f8: mov w9, #0xdc7
```
##### `0xfffffff0270ee08c` → `0xfffffff0270fe984` (57 → 57 instrs)
```diff
  0xfffffff0270ee09c: ldr x8, [x8, #0x208]
- 0xfffffff0270ee0a0: ldp x10, x9, [x8, #0x140]
+ 0xfffffff0270fe998: ldp x10, x9, [x8, #0x150]
  0xfffffff0270ee0b0: b.lo 0xfffffff0270ee128
- 0xfffffff0270ee0b4: ldp x10, x9, [x8, #0x150]
+ 0xfffffff0270fe9ac: ldp x10, x9, [x8, #0x160]
  0xfffffff0270ee0c4: b.lo 0xfffffff0270ee128
- 0xfffffff0270ee0c8: ldp x10, x9, [x8, #0x160]
+ 0xfffffff0270fe9c0: ldp x10, x9, [x8, #0x170]
  0xfffffff0270ee0d8: b.lo 0xfffffff0270ee128
- 0xfffffff0270ee0dc: ldp x10, x9, [x8, #0x170]
+ 0xfffffff0270fe9d4: ldp x10, x9, [x8, #0x180]
  0xfffffff0270ee0ec: b.lo 0xfffffff0270ee128
- 0xfffffff0270ee0f0: ldr x9, [x8, #0x180]
+ 0xfffffff0270fe9e8: ldr x9, [x8, #0x190]
  0xfffffff0270ee0f8: b.lo 0xfffffff0270ee10c
- 0xfffffff0270ee0fc: ldr x10, [x8, #0x188]
+ 0xfffffff0270fe9f4: ldr x10, [x8, #0x198]
  0xfffffff0270ee108: b.lo 0xfffffff0270ee128
- 0xfffffff0270ee10c: ldr x9, [x8, #0x190]
+ 0xfffffff0270fea04: ldr x9, [x8, #0x1a0]
  0xfffffff0270ee114: b.lo 0xfffffff0270ee134
- 0xfffffff0270ee118: ldr x10, [x8, #0x198]
+ 0xfffffff0270fea10: ldr x10, [x8, #0x1a8]
  0xfffffff0270ee130: ret
- 0xfffffff0270ee134: ldp x10, x9, [x8, #0x118]
+ 0xfffffff0270fea2c: ldp x10, x9, [x8, #0x128]
  0xfffffff0270ee144: cset w9, lo
- 0xfffffff0270ee148: ldp x10, x8, [x8, #0x128]
+ 0xfffffff0270fea40: ldp x10, x8, [x8, #0x138]
```
##### `0xfffffff0270d4e78` → `0xfffffff0270e57e4` (689 → 689 instrs — refs: 't8110dart_read_dart_reg', '%s: dart %p (%s:%u): Invalid DART instance %u', 'down')
```diff
  0xfffffff0270d56ac: str x8, [sp, #0x20]
- 0xfffffff0270d56b0: mov w8, #0x1a5a
+ 0xfffffff0270e601c: mov w8, #0x1a6d
  0xfffffff0270d5744: str x8, [sp, #0x20]
- 0xfffffff0270d5748: mov w8, #0x147e
+ 0xfffffff0270e60b4: mov w8, #0x1491
  0xfffffff0270d5754: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d5758: add x10, x10, #0x3e9
+ 0xfffffff0270e60c4: add x10, x10, #0x60f
  0xfffffff0270d576c: bl 0xfffffff0271041f4
- 0xfffffff0270d5770: mov w8, #0x147f
+ 0xfffffff0270e60dc: mov w8, #0x1492
  0xfffffff0270d577c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d5780: add x10, x10, #0x3e9
+ 0xfffffff0270e60ec: add x10, x10, #0x60f
  0xfffffff0270d5794: bl 0xfffffff0271041f4
- 0xfffffff0270d5798: mov w8, #0x1482
+ 0xfffffff0270e6104: mov w8, #0x1495
  0xfffffff0270d57a4: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d57a8: add x10, x10, #0x3e9
+ 0xfffffff0270e6114: add x10, x10, #0x60f
  0xfffffff0270d58b4: add x10, x10, #0x453
- 0xfffffff0270d58b8: mov w11, #0x147c
+ 0xfffffff0270e6224: mov w11, #0x148f
  0xfffffff0270d5904: add x8, x8, #0x440
- 0xfffffff0270d5908: mov w11, #0x1832
+ 0xfffffff0270e6274: mov w11, #0x1845
```
##### `0xfffffff0270f576c` → `0xfffffff027105b48` (117 → 118 instrs — refs: '!sptm_add_overflow(count, offset, &total_count)', '!sptm_add_overflow(page, count, &total_count)', '!sptm_add_overflow(bitmap->last_page, 1, &total_count)')
```diff
  0xfffffff0270f589c: add x1, x1, #0x9e3
- 0xfffffff0270f58a0: mov w0, #0x39e
+ 0xfffffff027105c7c: mov w0, #0x3be
  0xfffffff0270f58ac: add x1, x1, #0xa13
- 0xfffffff0270f58b0: mov w0, #0x3a9
+ 0xfffffff027105c8c: mov w0, #0x3c9
  0xfffffff0270f58bc: add x1, x1, #0xa41
- 0xfffffff0270f58c0: mov w0, #0x3aa
+ 0xfffffff027105c9c: mov w0, #0x3ca
  0xfffffff0270f58cc: add x1, x1, #0x95e
- 0xfffffff0270f58d0: mov w0, #0x3cb
+ 0xfffffff027105cac: mov w0, #0x3eb
  0xfffffff0270f58dc: add x1, x1, #0x9af
- 0xfffffff0270f58e0: mov w0, #0x394
+ 0xfffffff027105cbc: mov w0, #0x3b4
  0xfffffff0270f58ec: add x1, x1, #0x933
- 0xfffffff0270f58f0: mov w0, #0x3c2
+ 0xfffffff027105ccc: mov w0, #0x3e2
+ 0xfffffff027105cd0: bl 0xfffffff0271055d4
  0xfffffff0270f58f8: adrp x0, 0xfffffff027016000
- 0xfffffff0270f58fc: add x0, x0, #0xdcc
+ 0xfffffff027105cdc: add x0, x0, #0x46
  0xfffffff0270f5908: bl 0xfffffff0270f6178
- 0xfffffff0270f590c: mov w0, #0x3d5
+ 0xfffffff027105cec: mov w0, #0x3f5
```
##### `0xfffffff0270b7828` → `0xfffffff0270c7828` (161 → 161 instrs — refs: 'uat_instance->mode', 'info_type', 'uat_validation.c')
```diff
  0xfffffff0270b7868: ldrsw x16, [x17, x16, lsl #2]
- 0xfffffff0270b786c: adr x17, 0xfffffff0270b786c
+ 0xfffffff0270c786c: adr x17, 0xfffffff0270c786c
  0xfffffff0270b7894: ldr x8, [x8, #0x208]
- 0xfffffff0270b7898: ldrb w0, [x8, #0x1a1]
+ 0xfffffff0270c7898: ldrb w0, [x8, #0x1b1]
  0xfffffff0270b78a8: ldr x8, [x8, #0x208]
- 0xfffffff0270b78ac: ldr x0, [x8, #0x108]
+ 0xfffffff0270c78ac: ldr x0, [x8, #0x118]
  0xfffffff0270b7944: add x8, x8, #0xe2a
- 0xfffffff0270b7948: mov w9, #0xeeb
+ 0xfffffff0270c7948: mov w9, #0xff3
  0xfffffff0270b7990: ldr x8, [x8, #0x208]
- 0xfffffff0270b7994: ldr x0, [x8, #0x1a8]
+ 0xfffffff0270c7994: ldr x0, [x8, #0x1b8]
  0xfffffff0270b79a4: ldr x8, [x8, #0x208]
- 0xfffffff0270b79a8: ldr x0, [x8, #0x1b0]
+ 0xfffffff0270c79a8: ldr x0, [x8, #0x1c0]
  0xfffffff0270b79b8: ldr x8, [x8, #0x208]
- 0xfffffff0270b79bc: ldr x0, [x8, #0x1c0]
+ 0xfffffff0270c79bc: ldr x0, [x8, #0x1d0]
  0xfffffff0270b7a54: add x8, x8, #0xe2a
- 0xfffffff0270b7a58: mov w9, #0xef2
+ 0xfffffff0270c7a58: mov w9, #0xffa
```
##### `0xfffffff0270d49dc` → `0xfffffff0270e5348` (102 → 102 instrs — refs: 't8110dart_set_ps_wr_dis', '/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5', '%s: dart %s:%s:%d: Failed to set WR_DIS bit')
```diff
  0xfffffff0270d4a90: cbnz w8, 0xfffffff0270d4ac0
- 0xfffffff0270d4a94: mov w8, #0x1456
+ 0xfffffff0270e5400: mov w8, #0x1469
  0xfffffff0270d4aa0: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d4aa4: add x10, x10, #0x3e9
+ 0xfffffff0270e5410: add x10, x10, #0x60f
  0xfffffff0270d4ad0: add x11, x8, #0x465
- 0xfffffff0270d4ad4: mov w8, #0x1442
+ 0xfffffff0270e5440: mov w8, #0x1455
  0xfffffff0270d4ae0: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d4ae4: add x10, x10, #0x3e9
+ 0xfffffff0270e5450: add x10, x10, #0x60f
  0xfffffff0270d4afc: bl 0xfffffff0271041f4
- 0xfffffff0270d4b00: mov w8, #0x1443
+ 0xfffffff0270e546c: mov w8, #0x1456
  0xfffffff0270d4b0c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d4b10: add x10, x10, #0x3e9
+ 0xfffffff0270e547c: add x10, x10, #0x60f
  0xfffffff0270d4b48: bl 0xfffffff0271041f4
- 0xfffffff0270d4b4c: mov w8, #0x1458
+ 0xfffffff0270e54b8: mov w8, #0x146b
  0xfffffff0270d4b58: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d4b5c: add x10, x10, #0x3e9
+ 0xfffffff0270e54c8: add x10, x10, #0x60f
```
##### `0xfffffff0270b9a48` → `0xfffffff0270c9f38` (587 → 587 instrs — refs: '*ptep', 'ptep', 'cur_vaddr')
```diff
  0xfffffff0270b9b30: ldr x9, [x9, #0x208]
- 0xfffffff0270b9b34: ldr x9, [x9, #0x1b8]
+ 0xfffffff0270ca024: ldr x9, [x9, #0x1c8]
  0xfffffff0270b9e10: ldr x8, [x8, #0x208]
- 0xfffffff0270b9e14: ldrb w8, [x8, #0x1a1]
+ 0xfffffff0270ca304: ldrb w8, [x8, #0x1b1]
  0xfffffff0270b9e7c: ldr x9, [x9, #0x208]
- 0xfffffff0270b9e80: ldr x9, [x9, #0x1b8]
+ 0xfffffff0270ca370: ldr x9, [x9, #0x1c8]
  0xfffffff0270b9fb4: add x8, x8, #0x54b
- 0xfffffff0270b9fb8: mov w9, #0x95e
+ 0xfffffff0270ca4a8: mov w9, #0xa66
  0xfffffff0270ba03c: add x11, x11, #0x54b
- 0xfffffff0270ba040: mov w12, #0x96a
+ 0xfffffff0270ca530: mov w12, #0xa72
  0xfffffff0270ba1bc: add x8, x8, #0x54b
- 0xfffffff0270ba1c0: mov w9, #0x917
+ 0xfffffff0270ca6b0: mov w9, #0xa1f
  0xfffffff0270ba21c: add x9, x9, #0x54b
- 0xfffffff0270ba220: mov w10, #0x91e
+ 0xfffffff0270ca710: mov w10, #0xa26
```
##### `0xfffffff0270f5d80` → `0xfffffff027106160` (92 → 92 instrs — refs: '(hib_ctx->page_list != NULL) && (hib_ctx->next_free_page != ', '/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5', 'Invalid bitmap page attempted to be allocated')
```diff
  0xfffffff0270f5e78: add x1, x1, #0xc0c
- 0xfffffff0270f5e7c: mov w0, #0x4bb
+ 0xfffffff02710625c: mov w0, #0x4db
  0xfffffff0270f5e90: adrp x0, 0xfffffff027016000
- 0xfffffff0270f5e94: add x0, x0, #0xdcc
+ 0xfffffff027106274: add x0, x0, #0x46
  0xfffffff0270f5e9c: add x2, x2, #0xc4b
- 0xfffffff0270f5ea0: mov w1, #0x4c1
+ 0xfffffff027106280: mov w1, #0x4e1
  0xfffffff0270f5eb4: add x1, x1, #0x60f
- 0xfffffff0270f5eb8: mov w0, #0x1ce
+ 0xfffffff027106298: mov w0, #0x1ee
  0xfffffff0270f5ec4: add x1, x1, #0xb09
- 0xfffffff0270f5ec8: mov w0, #0x164
+ 0xfffffff0271062a8: mov w0, #0x184
  0xfffffff0270f5ed4: add x1, x1, #0x62b
- 0xfffffff0270f5ed8: mov w0, #0x1cf
+ 0xfffffff0271062b8: mov w0, #0x1ef
  0xfffffff0270f5ee4: add x1, x1, #0x647
- 0xfffffff0270f5ee8: mov w0, #0x1d0
+ 0xfffffff0271062c8: mov w0, #0x1f0
```
##### `0xfffffff0270d7984` → `0xfffffff0270e824c` (560 → 560 instrs — refs: 'target_level', 'level', 'ttes[level]->raw')
```diff
  0xfffffff0270d7ec8: add x10, x10, #0x49d
- 0xfffffff0270d7ecc: mov w11, #0xea1
+ 0xfffffff0270e8794: mov w11, #0xeab
  0xfffffff0270d7f50: add x8, x8, #0x4a9
- 0xfffffff0270d7f54: mov w9, #0xe76
+ 0xfffffff0270e881c: mov w9, #0xe80
  0xfffffff0270d8018: add x8, x8, #0x4b1
- 0xfffffff0270d801c: mov w9, #0xe7e
+ 0xfffffff0270e88e4: mov w9, #0xe88
  0xfffffff0270d80f4: add x11, x11, #0x4a9
- 0xfffffff0270d80f8: mov w12, #0xec0
+ 0xfffffff0270e89c0: mov w12, #0xeca
  0xfffffff0270d81b4: add x8, x8, #0x8d6
- 0xfffffff0270d81b8: mov w9, #0x1b0f
+ 0xfffffff0270e8a80: mov w9, #0x1b22
  0xfffffff0270d8220: add x8, x8, #0x2b5
- 0xfffffff0270d8224: mov w9, #0xe82
+ 0xfffffff0270e8aec: mov w9, #0xe8c
```
##### `0xfffffff0270e6d18` → `0xfffffff0270f7610` (3402 → 3402 instrs — refs: '/', '/defaults', 'pmap-io-ranges')
```diff
  0xfffffff0270e847c: adrp x0, 0xfffffff027007000
- 0xfffffff0270e8480: add x0, x0, #0xb22
+ 0xfffffff0270f8d78: add x0, x0, #0xd48
  0xfffffff0270e892c: adrp x0, 0xfffffff027007000
- 0xfffffff0270e8930: add x0, x0, #0xb22
+ 0xfffffff0270f9228: add x0, x0, #0xd48
  0xfffffff0270ea198: adrp x0, 0xfffffff027007000
- 0xfffffff0270ea19c: add x0, x0, #0xb22
+ 0xfffffff0270faa94: add x0, x0, #0xd48
  0xfffffff0270ea1b4: adrp x0, 0xfffffff027007000
- 0xfffffff0270ea1b8: add x0, x0, #0xb22
+ 0xfffffff0270faab0: add x0, x0, #0xd48
  0xfffffff0270ea1d0: adrp x0, 0xfffffff027007000
- 0xfffffff0270ea1d4: add x0, x0, #0xb22
+ 0xfffffff0270faacc: add x0, x0, #0xd48
  0xfffffff0270ea224: adrp x0, 0xfffffff027007000
- 0xfffffff0270ea228: add x0, x0, #0xb22
+ 0xfffffff0270fab20: add x0, x0, #0xd48
```
##### `0xfffffff0270a7114` → `0xfffffff0270b7114` (1262 → 1262 instrs — refs: '[SK HIB PANIC] SK panic during SPTM hibernation hook', '[PANIC DURING BOOTSTRAP] ', '[SK BOOTSTRAP PANIC] ')
```diff
  0xfffffff0270a7234: mov x0, #0xb
- 0xfffffff0270a7238: adr x30, 0xfffffff0270a7240
+ 0xfffffff0270b7238: adr x30, 0xfffffff0270b7240
  0xfffffff0270a8134: str x10, [x8, #0x40]
- 0xfffffff0270a8138: adr x30, 0xfffffff0270a8140
+ 0xfffffff0270b8138: adr x30, 0xfffffff0270b8140
  0xfffffff0270a82b8: add x1, x1, #0x94d
- 0xfffffff0270a82bc: adr x30, 0xfffffff0270a82c4
+ 0xfffffff0270b82bc: adr x30, 0xfffffff0270b82c4
  0xfffffff0270a82fc: add x1, x1, #0xa27
- 0xfffffff0270a8300: adr x30, 0xfffffff0270a8308
+ 0xfffffff0270b8300: adr x30, 0xfffffff0270b8308
  0xfffffff0270a84b4: add x1, x1, #0x983
- 0xfffffff0270a84b8: adr x30, 0xfffffff0270a84c0
+ 0xfffffff0270b84b8: adr x30, 0xfffffff0270b84c0
```
##### `0xfffffff0270b4d88` → `0xfffffff0270c4d88` (67 → 67 instrs)
```diff
  0xfffffff0270b4dbc: adds x21, x22, x28, lsl #23
- 0xfffffff0270b4dc0: prfm #0x18, 0xfffffff0270c4310
+ 0xfffffff0270c4dc0: prfm #0x18, 0xfffffff0270d4310
  0xfffffff0270b4df4: <unknown>
- 0xfffffff0270b4df8: ldr d28, 0xfffffff027016330
+ 0xfffffff0270c4df8: ldr d28, 0xfffffff027026330
  0xfffffff0270b4dfc: <unknown>
- 0xfffffff0270b4e00: ldrsw x18, 0xfffffff027131828
+ 0xfffffff0270c4e00: ldrsw x18, 0xfffffff027141828
  0xfffffff0270b4e54: <unknown>
- 0xfffffff0270b4e58: cbgt x5, x14, 0xfffffff0270b4d08
- 0xfffffff0270b4e5c: adr x16, 0xfffffff02718a268
+ 0xfffffff0270c4e58: cbgt x5, x14, 0xfffffff0270c4d08
+ 0xfffffff0270c4e5c: adr x16, 0xfffffff02719a268
```
##### `0xfffffff0270b9218` → `0xfffffff0270c9564` (198 → 198 instrs — refs: 'paddr', 'sptm_internal.h', 'enforce_paddr_managed')
```diff
  0xfffffff0270b9260: tbnz w8, #0x0, 0xfffffff0270b9280
- 0xfffffff0270b9264: mov x8, #0x2
+ 0xfffffff0270c95b0: mov x8, #0x3
  0xfffffff0270b926c: ldr x9, [x23, #0x208]
- 0xfffffff0270b9270: ldr x9, [x9, #0x138]
+ 0xfffffff0270c95bc: ldr x9, [x9, #0x148]
  0xfffffff0270b92b4: ldr x8, [x23, #0x208]
- 0xfffffff0270b92b8: ldr x8, [x8, #0x1b0]
+ 0xfffffff0270c9604: ldr x8, [x8, #0x1c0]
  0xfffffff0270b94fc: adrp x8, 0xfffffff027005000
- 0xfffffff0270b9500: add x8, x8, #0x6db
- 0xfffffff0270b9504: mov w9, #0xaf7
+ 0xfffffff0270c984c: add x8, x8, #0x713
+ 0xfffffff0270c9850: mov w9, #0xbff
```
##### `0xfffffff0270d8244` → `0xfffffff0270e8b0c` (257 → 257 instrs — refs: 't8110dart_verify_sid_config', '%s: dart %p (%s:%u): DART instance %u: SID_CONFIG[%u] 0x%08x', 't8110dart_write_dart_reg')
```diff
  0xfffffff0270d84ec: add x11, x8, #0x59f
- 0xfffffff0270d84f0: mov w8, #0xbfa
+ 0xfffffff0270e8db8: mov w8, #0xc04
  0xfffffff0270d84fc: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d8500: add x10, x10, #0x3e9
+ 0xfffffff0270e8dc8: add x10, x10, #0x60f
  0xfffffff0270d8528: add x9, x9, #0x8d6
- 0xfffffff0270d852c: mov w10, #0x1b03
+ 0xfffffff0270e8df4: mov w10, #0x1b16
  0xfffffff0270d85d4: add x8, x8, #0x440
- 0xfffffff0270d85d8: mov w11, #0xc04
+ 0xfffffff0270e8ea0: mov w11, #0xc0e
  0xfffffff0270d8610: add x8, x8, #0x59f
- 0xfffffff0270d8614: mov w9, #0xc2b
+ 0xfffffff0270e8edc: mov w9, #0xc35
```
##### `0xfffffff0270f836c` → `0xfffffff027108e2c` (81 → 81 instrs — refs: 'cur_page_pos <= max_page_size', '*next_page_ptr != NULL', '(serialize != NULL) && (buffer != NULL)')
```diff
  0xfffffff0270f8464: add x1, x1, #0x33b
- 0xfffffff0270f8468: mov w0, #0x91c
+ 0xfffffff027108f28: mov w0, #0x923
  0xfffffff0270f8474: add x1, x1, #0x359
- 0xfffffff0270f8478: mov w0, #0x92a
+ 0xfffffff027108f38: mov w0, #0x931
  0xfffffff0270f8484: add x1, x1, #0x2cb
- 0xfffffff0270f8488: mov w0, #0x903
+ 0xfffffff027108f48: mov w0, #0x90a
  0xfffffff0270f8494: add x1, x1, #0x2f3
- 0xfffffff0270f8498: mov w0, #0x904
+ 0xfffffff027108f58: mov w0, #0x90b
  0xfffffff0270f84a4: add x1, x1, #0x2fd
- 0xfffffff0270f84a8: mov w0, #0x90b
+ 0xfffffff027108f68: mov w0, #0x912
```
##### `0xfffffff0270b7360` → `0xfffffff0270c7360` (306 → 306 instrs — refs: 'sptm_last_phys', 'sptm_first_phys', 'paddr')
```diff
  0xfffffff0270b75d8: stp x14, x9, [sp, #0x20]
- 0xfffffff0270b75dc: mov w9, #0xea3
+ 0xfffffff0270c75dc: mov w9, #0xfab
  0xfffffff0270b761c: stp x8, x9, [sp, #0x18]
- 0xfffffff0270b7620: mov w9, #0xea8
+ 0xfffffff0270c7620: mov w9, #0xfb0
  0xfffffff0270b76b0: add x8, x8, #0x82c
- 0xfffffff0270b76b4: mov w9, #0xeb0
+ 0xfffffff0270c76b4: mov w9, #0xfb8
  0xfffffff0270b7730: add x8, x8, #0x82c
- 0xfffffff0270b7734: mov w10, #0xed1
+ 0xfffffff0270c7734: mov w10, #0xfd9
```
##### `0xfffffff0270b9898` → `0xfffffff0270c9d88` (108 → 108 instrs — refs: 'maximum', 'size', 'sptm_validation.h')
```diff
  0xfffffff0270b98cc: mov x22, x1
- 0xfffffff0270b98d0: mov x23, #0x2
+ 0xfffffff0270c9dc0: mov x23, #0x3
  0xfffffff0270b98ec: ldr x8, [x8, #0x208]
- 0xfffffff0270b98f0: ldr x8, [x8, #0x138]
+ 0xfffffff0270c9de0: ldr x8, [x8, #0x148]
  0xfffffff0270b9a0c: adrp x8, 0xfffffff027005000
- 0xfffffff0270b9a10: add x8, x8, #0x6db
- 0xfffffff0270b9a14: mov w9, #0xa16
+ 0xfffffff0270c9f00: add x8, x8, #0x713
+ 0xfffffff0270c9f04: mov w9, #0xb1e
```
##### `0xfffffff0270bab00` → `0xfffffff0270cb194` (183 → 183 instrs — refs: 'uat_state_get_root_table_paddr', '%s: %d is not a valid UAT state object type when getting TTB', '*ttep')
```diff
  0xfffffff0270bab84: ldr x8, [x24, #0x208]
- 0xfffffff0270bab88: ldrb w8, [x8, #0x1a1]
+ 0xfffffff0270cb21c: ldrb w8, [x8, #0x1b1]
  0xfffffff0270babe4: ldr x8, [x24, #0x208]
- 0xfffffff0270babe8: ldr x8, [x8, #0x108]
+ 0xfffffff0270cb27c: ldr x8, [x8, #0x118]
  0xfffffff0270bace4: add x11, x11, #0x54b
- 0xfffffff0270bace8: mov w12, #0x82a
+ 0xfffffff0270cb37c: mov w12, #0x932
  0xfffffff0270bad44: add x11, x11, #0x54b
- 0xfffffff0270bad48: mov w12, #0x841
+ 0xfffffff0270cb3dc: mov w12, #0x949
```
##### `0xfffffff0270d0e94` → `0xfffffff0270e1800` (302 → 302 instrs — refs: 'state', 't8110dart.c', 't8110dart_enable_translation')
```diff
  0xfffffff0270d10a0: add x8, x8, #0x59f
- 0xfffffff0270d10a4: mov w9, #0x1749
+ 0xfffffff0270e1a10: mov w9, #0x175c
  0xfffffff0270d11ac: add x8, x8, #0x4a9
- 0xfffffff0270d11b0: mov w9, #0x1a23
+ 0xfffffff0270e1b1c: mov w9, #0x1a36
  0xfffffff0270d12c8: add x8, x8, #0x4b1
- 0xfffffff0270d12cc: mov w11, #0x1a2b
+ 0xfffffff0270e1c38: mov w11, #0x1a3e
  0xfffffff0270d1314: add x8, x8, #0x440
- 0xfffffff0270d1318: mov w11, #0x1a1e
+ 0xfffffff0270e1c84: mov w11, #0x1a31
```
##### `0xfffffff0270d65c4` → `0xfffffff0270e6e8c` (205 → 205 instrs — refs: 't8110dart_invalidate_tlb_by_dva', 'state', 't8110dart_invalidate_tlb')
```diff
  0xfffffff0270d6780: add x11, x8, #0x59f
- 0xfffffff0270d6784: mov w8, #0xd47
+ 0xfffffff0270e704c: mov w8, #0xd51
  0xfffffff0270d6790: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d6794: add x10, x10, #0x3e9
+ 0xfffffff0270e705c: add x10, x10, #0x60f
  0xfffffff0270d6884: add x8, x8, #0x440
- 0xfffffff0270d6888: mov w11, #0xce9
+ 0xfffffff0270e7150: mov w11, #0xcf3
  0xfffffff0270d68c0: add x8, x8, #0x440
- 0xfffffff0270d68c4: mov w11, #0xd15
+ 0xfffffff0270e718c: mov w11, #0xd1f
```
##### `0xfffffff0270b80e0` → `0xfffffff0270c8284` (221 → 221 instrs — refs: 'context_id', 'uat_validation.c', 'validate_uat_context_id')
```diff
  0xfffffff0270b82d0: add x10, x10, #0x4bf
- 0xfffffff0270b82d4: mov w11, #0xdba
+ 0xfffffff0270c8478: mov w11, #0xec2
  0xfffffff0270b8328: add x8, x8, #0x54b
- 0xfffffff0270b832c: mov w9, #0xdd0
+ 0xfffffff0270c84d0: mov w9, #0xed8
  0xfffffff0270b8424: add x8, x8, #0x896
- 0xfffffff0270b8428: mov w9, #0xdbe
+ 0xfffffff0270c85cc: mov w9, #0xec6
```
##### `0xfffffff0270b8780` → `0xfffffff0270c8acc` (122 → 122 instrs — refs: 'uuc_segment_walker', '%s: Invalid cur_seg_offset %zu %zu', 'seg_size')
```diff
  0xfffffff0270b8818: ldr x9, [x28, #0x208]
- 0xfffffff0270b881c: ldr x9, [x9, #0x1b8]
+ 0xfffffff0270c8b68: ldr x9, [x9, #0x1c8]
  0xfffffff0270b8870: ldr x10, [x28, #0x208]
- 0xfffffff0270b8874: ldr x10, [x10, #0x1b8]
+ 0xfffffff0270c8bc0: ldr x10, [x10, #0x1c8]
  0xfffffff0270b8918: add x8, x8, #0x54b
- 0xfffffff0270b891c: mov w9, #0xb33
+ 0xfffffff0270c8c68: mov w9, #0xc3b
```
##### `0xfffffff0270b8968` → `0xfffffff0270c8cb4` (202 → 202 instrs — refs: 'cpu_page_tsd', '%s: Type (%s) class of FTE (%p) does not match the type clas', 'tlbi_info_for_tlbi_asid')
```diff
  0xfffffff0270b8a88: ldr x15, [x25, #0x208]
- 0xfffffff0270b8a8c: ldrh w15, [x15, #0x102]
+ 0xfffffff0270c8dd8: ldrh w15, [x15, #0x112]
  0xfffffff0270b8ad8: ldr x15, [x25, #0x208]
- 0xfffffff0270b8adc: add x15, x15, #0x82
+ 0xfffffff0270c8e28: add x15, x15, #0x92
  0xfffffff0270b8bc8: ldr x8, [x25, #0x208]
- 0xfffffff0270b8bcc: ldrb w8, [x8, #0x1a1]
+ 0xfffffff0270c8f18: ldrb w8, [x8, #0x1b1]
```
</details>

#### Added Functions (2)

| New VA | Instrs | Referenced Strings |
| :--- | ---: | :--- |
| `0xfffffff0270cd3f8` | `38` | `uat_dekker_gate_lock`, `%s: UAT Dekker gate acquisition timed out after %llu ns (spun fo…` |
| `0xfffffff027106514` | `21` | — |
