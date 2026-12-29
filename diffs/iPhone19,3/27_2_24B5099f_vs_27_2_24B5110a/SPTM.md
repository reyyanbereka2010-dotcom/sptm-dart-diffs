# SPTM High-Level Diff: 27.2 beta 3 (24B5099f) → 27.2 beta 4 (24B5110a)

| Property | Old | New |
| :--- | :--- | :--- |
| **Binary Name** | `sptm.t8160.release` | `sptm.t8160.release` |
| **UUID** | `917068D6-8E18-33F3-A9D0-BE63EA5F90B8` | `268D3AFC-B84E-3F2F-A4E0-BB2FFAABB0F9` |
| **File Size** | `1,327,136` B | `1,327,136` B |
| **Semantic Strings** | `2601` | `2601` (+1 / -1) |

## Segment & Section Deltas

| Section | Old Size | New Size | Delta |
| :--- | ---: | ---: | ---: |
| `__TEXT.__cstring` | `0x1632c` (90924) | `0x1632c` (90924) | `0` |
| `__TEXT.__const` | `0xaa4` (2724) | `0xaa4` (2724) | `0` |
| `__TEXT.__binname` | `0x40` (64) | `0x40` (64) | `0` |
| `__TEXT.__chain_starts` | `0x14` (20) | `0x14` (20) | `0` |
| `__DATA_CONST.__const` | `0x7c00` (31744) | `0x7c00` (31744) | `0` |
| `__LATE_CONST.__late_const` | `0x8c890` (575632) | `0x8c890` (575632) | `0` |
| `__TEXT_EXEC.__text` | `0x61160` (397664) | `0x613b4` (398260) | `+596` |
| `__TEXT_EXEC.__exc` | `0x2000` (8192) | `0x2000` (8192) | `0` |
| `__LAST.__pinst` | `0xc` (12) | `0xc` (12) | `0` |
| `__DATA.__data` | `0xf` (15) | `0xf` (15) | `0` |
| `__DATA.__auth_ptr` | `0x18` (24) | `0x18` (24) | `0` |
| `__DATA.__bss` | `0x60a8` (24744) | `0x60a8` (24744) | `0` |
| `__DATA.__common` | `0x9208` (37384) | `0x9208` (37384) | `0` |
| `__BOOTDATA.__data` | `0x18000` (98304) | `0x18000` (98304) | `0` |

## Categorized String & Security-Boundary Deltas

#### Other (+1 / -1)

```diff
+ SPTM-820.40.24|2026-10-03:20:11:40.632663|
- SPTM-820.40.23|2026-09-27:19:59:11.633384|
```

### __TEXT_EXEC.__text Function Diff

- **Functions**: `598` → `598` (`identical=537`, `changed=61`, `added=0`, `removed=0`)

#### Changed Functions

| Old VA | New VA | Instrs (Old → New) | Changed Ops | Referenced Strings |
| :--- | :--- | :---: | ---: | :--- |
| `0xfffffff0270d5b10` | `0xfffffff0270d5b10` | `221 → 368` | `150` | `cpu_page_tsd`, `%s: Type (%s) class of FTE (%p) does not match the type class of…`, `rc32_dec`, `%s: refcnt underflow: rc %p old_value %lld value %lld`, +6 more |
| `0xfffffff0270ea1e0` | `0xfffffff0270ea434` | `1045 → 1045` | `14` | `/chosen`, `debug-enabled`, `dart-clock-protection`, `dart-ps-wr-dis-entries`, +31 more |
| `0xfffffff027103a88` | `0xfffffff027103cdc` | `1747 → 1747` | `14` | `/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E74787…`, `Could not find device tree in handoff region`, `!(io_range->flags & HIB_PHYS_RANGE_FLAG_PROHIBITED)`, `chosen/memory-map`, +54 more |
| `0xfffffff0270eb234` | `0xfffffff0270eb488` | `3363 → 3363` | `9` | `dart-id`, `name`, `dart-sep`, `txm-secure-channel-base`, +169 more |
| `0xfffffff02710675c` | `0xfffffff0271069b0` | `2240 → 2240` | `9` | `key-sptm-ctrr`, `key-xnu-ctrr`, `key-exclave-original`, `key-exclave`, +37 more |
| `0xfffffff0270daf6c` | `0xfffffff0270db1b8` | `154 → 156` | `6` | `nvme_instance->allowed_functions`, `call`, `nvme.c`, `validate_nvme_call_allowed`, +3 more |
| `0xfffffff0270f7610` | `0xfffffff0270f7864` | `3402 → 3402` | `6` | `/`, `/defaults`, `pmap-io-ranges`, `dynamic iboot`, +97 more |
| `0xfffffff0270e5348` | `0xfffffff0270e559c` | `102 → 102` | `4` | `t8110dart_set_ps_wr_dis`, `/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E74787…`, `%s: dart %s:%s:%d: Failed to set WR_DIS bit`, `dart_ps_wr_dis_map`, +6 more |
| `0xfffffff0270d45e0` | `0xfffffff0270d45e0` | `67 → 67` | `3` | `chosen/hibernation`, `/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E74787…`, `chosen/hibernation node not found in DT for key`, `key has unexpected size`, +2 more |
| `0xfffffff0270da80c` | `0xfffffff0270daa58` | `472 → 472` | `3` | `addr`, `nvme_validation.h`, `validate_nvme_page`, `%s(%s:%d) - %s(%#llx)\n`, +29 more |
| `0xfffffff0270e381c` | `0xfffffff0270e3a70` | `1673 → 1673` | `3` | `state->power_state`, `dart_id`, `t8110dart.c`, `sptm_t8110dart_powerup`, +60 more |
| `0xfffffff0270e57e4` | `0xfffffff0270e5a38` | `689 → 689` | `3` | `t8110dart_read_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `down`, `sptm_t8110dart_disable_clock_protection`, +31 more |
| `0xfffffff02710352c` | `0xfffffff027103780` | `23 → 23` | `3` | — |
| `0xfffffff0270d523c` | `0xfffffff0270d523c` | `362 → 362` | `2` | `/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E74787…`, `key is all-zero`, `key not found in DT`, `/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5ED78…` |
| `0xfffffff0270d8a88` | `0xfffffff0270d8cd4` | `237 → 237` | `2` | `nvme_instance->allowed_functions`, `call`, `nvme.c`, `validate_nvme_call_allowed`, +20 more |
| `0xfffffff0270d9fd4` | `0xfffffff0270da220` | `526 → 526` | `2` | `nvme_instance->allowed_functions`, `call`, `nvme.c`, `validate_nvme_call_allowed`, +19 more |
| `0xfffffff0270df958` | `0xfffffff0270dfbac` | `210 → 210` | `2` | `gen3_tlbi_cmd_payload_insert_field`, `/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E74787…`, `%s: dart %s:%s:%d: error, value (0x%016llx_%016llx) exceeds fiel…`, `gen3_dart_tlbi_aperture_base`, +10 more |
| `0xfffffff0270ee6c0` | `0xfffffff0270ee914` | `41 → 41` | `2` | `state`, `dart_assert_prop_size`, `/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E74787…`, `%s: dart %s:%s:%d: %s == NULL`, +3 more |
| `0xfffffff0270d1f04` | `0xfffffff0270d1f04` | `93 → 93` | `1` | `SPTM-820.40.24\|2026-10-03:20:11:40.632663\|`, `SPTM-820.40.23\|2026-09-27:19:59:11.633384\|` |
| `0xfffffff0270d8e3c` | `0xfffffff0270d9088` | `285 → 285` | `1` | `addr`, `nvme_validation.h`, `validate_nvme_page`, `%s(%s:%d) - %s(%#llx)\n`, +25 more |
| `0xfffffff0270d92b0` | `0xfffffff0270d94fc` | `135 → 135` | `1` | `nvme_instance->allowed_functions`, `call`, `nvme.c`, `validate_nvme_call_allowed`, +9 more |
| `0xfffffff0270d96ec` | `0xfffffff0270d9938` | `130 → 130` | `1` | `nvme_instance->allowed_functions`, `call`, `nvme.c`, `validate_nvme_call_allowed`, +9 more |
| `0xfffffff0270d98f4` | `0xfffffff0270d9b40` | `140 → 140` | `1` | `nvme_instance->allowed_functions`, `call`, `nvme.c`, `validate_nvme_call_allowed`, +14 more |
| `0xfffffff0270d9b24` | `0xfffffff0270d9d70` | `228 → 228` | `1` | `pio_write_synchronize_serror`, `nvme_instance->allowed_functions`, `call`, `nvme.c`, +14 more |
| `0xfffffff0270df398` | `0xfffffff0270df5ec` | `60 → 60` | `1` | `state`, `t8110dart_write_dart_reg`, `/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E74787…`, `%s: dart %s:%s:%d: %s == NULL`, +4 more |
| `0xfffffff0270e01dc` | `0xfffffff0270e0430` | `142 → 142` | `1` | `t8110dart_read_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `state`, `t8110dart_poll`, +6 more |
| `0xfffffff0270e1cf0` | `0xfffffff0270e1f44` | `17 → 17` | `1` | `state`, `t8110dart_sid_is_valid`, `/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E74787…`, `%s: dart %s:%s:%d: %s == NULL`, +1 more |
| `0xfffffff0270e1d64` | `0xfffffff0270e1fb8` | `17 → 17` | `1` | `state`, `t8110dart_sid_is_valid_apf_remap`, `/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E74787…`, `%s: dart %s:%s:%d: %s == NULL`, +1 more |
| `0xfffffff0270e35f0` | `0xfffffff0270e3844` | `70 → 70` | `1` | `state`, `t8110dart_verify_bypass`, `/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E74787…`, `%s: dart %s:%s:%d: %s == NULL`, +4 more |
| `0xfffffff0270e3708` | `0xfffffff0270e395c` | `69 → 69` | `1` | `state`, `t8110dart_read_dapf_reg`, `/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E74787…`, `%s: dart %s:%s:%d: %s == NULL`, +5 more |
| `0xfffffff0270e5240` | `0xfffffff0270e5494` | `66 → 66` | `1` | `state`, `t8110dart_write_piogw_reg`, `%s: dart %p (%s:%u): Invalid PIOGW instance %u`, `state->piogws[instance].register_base`, +5 more |
| `0xfffffff0270e54e0` | `0xfffffff0270e5734` | `66 → 66` | `1` | `state`, `t8110dart_write_gapf_reg`, `%s: dart %p (%s:%u): Invalid GAPF instance %u`, `state->gapfs[instance].register_base`, +5 more |
| `0xfffffff0270e55e8` | `0xfffffff0270e583c` | `74 → 74` | `1` | `state`, `t8110dart_write_dapf_reg`, `/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E74787…`, `%s: dart %s:%s:%d: %s == NULL`, +5 more |
| `0xfffffff0270e5710` | `0xfffffff0270e5964` | `53 → 53` | `1` | `state`, `t8110dart_read_dart_reg`, `/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E74787…`, `%s: dart %s:%s:%d: %s == NULL`, +4 more |
| `0xfffffff0270e6af0` | `0xfffffff0270e6d44` | `231 → 231` | `1` | `level`, `tte->raw`, `t8110dart.c`, `t8110dart_walk_tables`, +7 more |
| `0xfffffff0270e6e8c` | `0xfffffff0270e70e0` | `205 → 205` | `1` | `t8110dart_invalidate_tlb_by_dva`, `state`, `t8110dart_invalidate_tlb`, `/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E74787…`, +10 more |
| `0xfffffff0270e8b0c` | `0xfffffff0270e8d60` | `257 → 257` | `1` | `t8110dart_verify_sid_config`, `%s: dart %p (%s:%u): DART instance %u: SID_CONFIG[%u] 0x%08x doe…`, `t8110dart_write_dart_reg`, `pio_write_synchronize_serror`, +19 more |
| `0xfffffff0270e9f4c` | `0xfffffff0270ea1a0` | `165 → 165` | `1` | `t8110dart.c`, `t8110dart_retype_in`, `%s(%s:%d) - new_type(%s)\n`, `dart_id`, +10 more |
| `0xfffffff0270ee890` | `0xfffffff0270eeae4` | `715 → 715` | `1` | `apf-bypass`, `%s-%d`, `vm-base`, `vm-size`, +33 more |
| `0xfffffff027102098` | `0xfffffff0271022ec` | `361 → 361` | `1` | `dispatch.c`, `dispatch_state_machine`, `%s(%s:%d) - txm_stack(%#llx), phys_type(%u), domain(%s), table(%…`, `INVALID_DISPATCH_STATE`, +20 more |
| `0xfffffff02710263c` | `0xfffffff027102890` | `36 → 36` | `1` | `handle_exception_action`, `%s: xnu_exc_return_handler not registered`, `%s: vector_type not valid` |
| `0xfffffff027102ae0` | `0xfffffff027102d34` | `104 → 104` | `1` | `dispatch.c`, `dispatch_cmd_call_from_xnu_handler`, `%s(%s:%d) - caller_domain(%s), domain_id(%u), table(%s), endpoin…`, `SPTM_DISPATCH_TABLE_XNU_BOOTSTRAP`, +2 more |
| `0xfffffff027102c80` | `0xfffffff027102ed4` | `15 → 15` | `1` | — |
| `0xfffffff02710324c` | `0xfffffff0271034a0` | `172 → 172` | `1` | `get_callee_state`, `%s: [SPTM Dispatch] Invalid hop count in get_callee_state. hop_c…`, `dispatch_cmd_handler`, `%s: Invalid calling_exec_mode %u`, +4 more |
| `0xfffffff027103588` | `0xfffffff0271037dc` | `82 → 82` | `1` | `dispatch_cmd_exception_saved_from_sk`, `%s: Unexpected current_hop %llu (vector_type=%s (%u), dispatch_s…`, `%s: Invalid exception vector type: %s (%u) (current_hop=%llu, di…`, `INVALID_VECTOR_TYPE`, +1 more |
| `0xfffffff027103908` | `0xfffffff027103b5c` | `10 → 10` | `1` | — |
| `0xfffffff027103930` | `0xfffffff027103b84` | `7 → 7` | `1` | — |
| `0xfffffff02710394c` | `0xfffffff027103ba0` | `9 → 9` | `1` | — |
| `0xfffffff0271039b4` | `0xfffffff027103c08` | `14 → 14` | `1` | — |
| `0xfffffff0271039ec` | `0xfffffff027103c40` | `7 → 7` | `1` | — |
| `0xfffffff027103a08` | `0xfffffff027103c5c` | `8 → 8` | `1` | — |
| `0xfffffff027103a28` | `0xfffffff027103c7c` | `9 → 9` | `1` | — |
| `0xfffffff027103a4c` | `0xfffffff027103ca0` | `8 → 8` | `1` | — |
| `0xfffffff027103a6c` | `0xfffffff027103cc0` | `7 → 7` | `1` | — |
| `0xfffffff0271055d4` | `0xfffffff027105828` | `24 → 24` | `1` | `/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E74787…`, ` Assertion failed: `, `/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5ED78…` |
| `0xfffffff027105b48` | `0xfffffff027105d9c` | `118 → 118` | `1` | `!sptm_add_overflow(count, offset, &total_count)`, `!sptm_add_overflow(page, count, &total_count)`, `!sptm_add_overflow(bitmap->last_page, 1, &total_count)`, `!sptm_add_overflow(next_free_in_bank, bitmap_count, &total_count…`, +6 more |
| `0xfffffff027106160` | `0xfffffff0271063b4` | `92 → 92` | `1` | `(hib_ctx->page_list != NULL) && (hib_ctx->next_free_page != 0)`, `/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E74787…`, `Invalid bitmap page attempted to be allocated`, `hib_ctx->restore_slide != 0`, +4 more |
| `0xfffffff0271062d0` | `0xfffffff027106524` | `145 → 145` | `1` | `/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E74787…`, ` Assertion failed: `, `IS_PTE_INVALID(table_base[index + i])`, `level < LEAF_TABLE_LEVEL`, +7 more |
| `0xfffffff027108f70` | `0xfffffff0271091c4` | `63 → 63` | `1` | `/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E74787…`, `memory region HMAC mismatch!`, `/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5ED78…` |
| `0xfffffff027112424` | `0xfffffff027112678` | `168 → 168` | `1` | `release_shared_root_pt`, `release_root_pt`, `release_user_root_pt`, `%s: rw_guard_release_shared: %p`, +7 more |
| … | … | … | … | _1 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 61)</i></summary>

##### `0xfffffff0270d5b10` → `0xfffffff0270d5b10` (221 → 368 instrs — refs: 'cpu_page_tsd', '%s: Type (%s) class of FTE (%p) does not match the type clas', 'rc32_dec')
```diff
  0xfffffff0270d5b10: pacibsp
- 0xfffffff0270d5b14: sub sp, sp, #0x90
- 0xfffffff0270d5b18: stp x28, x27, [sp, #0x30]
- 0xfffffff0270d5b1c: stp x26, x25, [sp, #0x40]
- 0xfffffff0270d5b20: stp x24, x23, [sp, #0x50]
- 0xfffffff0270d5b24: stp x22, x21, [sp, #0x60]
- 0xfffffff0270d5b28: stp x20, x19, [sp, #0x70]
- 0xfffffff0270d5b2c: stp x29, x30, [sp, #0x80]
- 0xfffffff0270d5b30: add x29, sp, #0x80
+ 0xfffffff0270d5b14: sub sp, sp, #0xd0
+ 0xfffffff0270d5b18: stp x28, x27, [sp, #0x70]
+ 0xfffffff0270d5b1c: stp x26, x25, [sp, #0x80]
+ 0xfffffff0270d5b20: stp x24, x23, [sp, #0x90]
+ 0xfffffff0270d5b24: stp x22, x21, [sp, #0xa0]
+ 0xfffffff0270d5b28: stp x20, x19, [sp, #0xb0]
+ 0xfffffff0270d5b2c: stp x29, x30, [sp, #0xc0]
+ 0xfffffff0270d5b30: add x29, sp, #0xc0
  0xfffffff0270d5c00: cmp w11, #0x3
- 0xfffffff0270d5c04: b.ne 0xfffffff0270d5dc0
+ 0xfffffff0270d5c04: b.ne 0xfffffff0270d600c
  0xfffffff0270d5c0c: ldadd w25, w11, [x10]
- 0xfffffff0270d5c10: cbz w11, 0xfffffff0270d5df8
+ 0xfffffff0270d5c10: cbz w11, 0xfffffff0270d6044
  0xfffffff0270d5c38: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270d5c3c: cbz x8, 0xfffffff0270d5e30
+ 0xfffffff0270d5c3c: cbz x8, 0xfffffff0270d607c
  0xfffffff0270d5c4c: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270d5c50: cbz x8, 0xfffffff0270d5e38
+ 0xfffffff0270d5c50: cbz x8, 0xfffffff0270d6084
  0xfffffff0270d5c60: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270d5c64: cbz x8, 0xfffffff0270d5e40
+ 0xfffffff0270d5c64: cbz x8, 0xfffffff0270d608c
  0xfffffff0270d5c7c: ldr w9, [x8, #0x10]
- 0xfffffff0270d5c80: cbz w9, 0xfffffff0270d5d5c
+ 0xfffffff0270d5c80: cbz w9, 0xfffffff0270d5d70
  0xfffffff0270d5d50: b 0xfffffff0270d5c94
+ 0xfffffff0270d5d54: cbz w9, 0xfffffff0270d5d70
+ 0xfffffff0270d5d58: add x10, x8, #0x950
+ 0xfffffff0270d5d5c: add x11, x8, #0xdec
+ 0xfffffff0270d5d60: cmp w9, #0x3
+ 0xfffffff0270d5d64: b.hi 0xfffffff0270d5d78
+ 0xfffffff0270d5d68: mov x12, #0x0
+ 0xfffffff0270d5d6c: b 0xfffffff0270d5f60
+ 0xfffffff0270d5d70: mov x1, #0x0
+ 0xfffffff0270d5d74: b 0xfffffff0270d5f78
+ 0xfffffff0270d5d78: cmp w9, #0x20
+ 0xfffffff0270d5d7c: b.hs 0xfffffff0270d5d88
+ 0xfffffff0270d5d80: mov x12, #0x0
+ 0xfffffff0270d5d84: b 0xfffffff0270d5f18
+ 0xfffffff0270d5d88: mov x13, #0x0
+ 0xfffffff0270d5d8c: and x12, x9, #0xffffffe0
+ 0xfffffff0270d5d90: movi.2d v0, #0000000000000000
+ 0xfffffff0270d5d94: mov x14, x12
+ 0xfffffff0270d5d98: addpt x15, x10, x13, lsl #2
+ 0xfffffff0270d5d9c: stp wzr, wzr, [x15, #0x18]
+ 0xfffffff0270d5da0: stp wzr, wzr, [x15, #0x10]
+ 0xfffffff0270d5da4: stp wzr, wzr, [x15, #0x8]
+ 0xfffffff0270d5da8: stp wzr, wzr, [x15]
+ 0xfffffff0270d5dac: stp wzr, wzr, [x15, #0x38]
+ 0xfffffff0270d5db0: stp wzr, wzr, [x15, #0x30]
+ 0xfffffff0270d5db4: stp wzr, wzr, [x15, #0x28]
+ 0xfffffff0270d5db8: stp wzr, wzr, [x15, #0x20]
+ 0xfffffff0270d5dbc: stp wzr, wzr, [x15, #0x58]
+ 0xfffffff0270d5dc0: stp wzr, wzr, [x15, #0x50]
+ 0xfffffff0270d5dc4: stp wzr, wzr, [x15, #0x48]
+ 0xfffffff0270d5dc8: stp wzr, wzr, [x15, #0x40]
+ 0xfffffff0270d5dcc: stp wzr, wzr, [x15, #0x78]
+ 0xfffffff0270d5dd0: stp wzr, wzr, [x15, #0x70]
+ 0xfffffff0270d5dd4: stp wzr, wzr, [x15, #0x68]
+ 0xfffffff0270d5dd8: stp wzr, wzr, [x15, #0x60]
+ 0xfffffff0270d5ddc: addpt x15, x11, x13, lsl #1
+ 0xfffffff0270d5de0: str q0, [sp, #0x30]
+ 0xfffffff0270d5de4: ldr x16, [sp, #0x30]
+ 0xfffffff0270d5de8: strh w16, [x15]
+ 0xfffffff0270d5dec: ldr x17, [sp, #0x38]
+ 0xfffffff0270d5df0: mov x0, x15
+ 0xfffffff0270d5df4: strh w17, [x0, #0x8]!
+ 0xfffffff0270d5df8: lsr x1, x17, #48
+ 0xfffffff0270d5dfc: strh w1, [x0, #0x6]
+ 0xfffffff0270d5e00: lsr x1, x17, #32
+ 0xfffffff0270d5e04: strh w1, [x0, #0x4]
+ 0xfffffff0270d5e08: lsr x17, x17, #16
+ 0xfffffff0270d5e0c: lsr x0, x16, #48
+ 0xfffffff0270d5e10: strh w0, [x15, #0x6]
+ 0xfffffff0270d5e14: strh w17, [x15, #0xa]
+ 0xfffffff0270d5e18: lsr x17, x16, #32
+ 0xfffffff0270d5e1c: strh w17, [x15, #0x4]
+ 0xfffffff0270d5e20: lsr x16, x16, #16
+ 0xfffffff0270d5e24: strh w16, [x15, #0x2]
+ 0xfffffff0270d5e28: str q0, [sp, #0x60]
+ 0xfffffff0270d5e2c: ldr x16, [sp, #0x68]
+ 0xfffffff0270d5e30: lsr x17, x16, #16
+ 0xfffffff0270d5e34: strh w17, [x15, #0x1a]
+ 0xfffffff0270d5e38: ldr x17, [sp, #0x60]
+ 0xfffffff0270d5e3c: mov x0, x15
+ 0xfffffff0270d5e40: strh w17, [x0, #0x10]!
+ 0xfffffff0270d5e44: lsr x1, x17, #48
+ 0xfffffff0270d5e48: strh w1, [x0, #0x6]
+ 0xfffffff0270d5e4c: lsr x1, x17, #32
+ 0xfffffff0270d5e50: strh w1, [x0, #0x4]
+ 0xfffffff0270d5e54: lsr x17, x17, #16
+ 0xfffffff0270d5e58: strh w17, [x15, #0x12]
+ 0xfffffff0270d5e5c: strh w16, [x0, #0x8]!
+ 0xfffffff0270d5e60: lsr x17, x16, #48
+ 0xfffffff0270d5e64: strh w17, [x0, #0x6]
+ 0xfffffff0270d5e68: lsr x16, x16, #32
+ 0xfffffff0270d5e6c: strh w16, [x0, #0x4]
+ 0xfffffff0270d5e70: str q0, [sp, #0x50]
+ 0xfffffff0270d5e74: ldr x16, [sp, #0x58]
+ 0xfffffff0270d5e78: lsr x17, x16, #16
+ 0xfffffff0270d5e7c: strh w17, [x15, #0x2a]
+ 0xfffffff0270d5e80: ldr x17, [sp, #0x50]
+ 0xfffffff0270d5e84: mov x0, x15
+ 0xfffffff0270d5e88: strh w17, [x0, #0x20]!
+ 0xfffffff0270d5e8c: lsr x1, x17, #48
+ 0xfffffff0270d5e90: strh w1, [x0, #0x6]
+ 0xfffffff0270d5e94: lsr x1, x17, #32
+ 0xfffffff0270d5e98: strh w1, [x0, #0x4]
+ 0xfffffff0270d5e9c: lsr x17, x17, #16
+ 0xfffffff0270d5ea0: strh w17, [x15, #0x22]
+ 0xfffffff0270d5ea4: strh w16, [x0, #0x8]!
+ 0xfffffff0270d5ea8: lsr x17, x16, #48
+ 0xfffffff0270d5eac: strh w17, [x0, #0x6]
+ 0xfffffff0270d5eb0: lsr x16, x16, #32
+ 0xfffffff0270d5eb4: strh w16, [x0, #0x4]
+ 0xfffffff0270d5eb8: str q0, [sp, #0x40]
+ 0xfffffff0270d5ebc: ldr x16, [sp, #0x48]
+ 0xfffffff0270d5ec0: lsr x17, x16, #16
+ 0xfffffff0270d5ec4: strh w17, [x15, #0x3a]
+ 0xfffffff0270d5ec8: ldr x17, [sp, #0x40]
+ 0xfffffff0270d5ecc: lsr x0, x17, #16
+ 0xfffffff0270d5ed0: strh w0, [x15, #0x32]
+ 0xfffffff0270d5ed4: strh w17, [x15, #0x30]!
+ 0xfffffff0270d5ed8: lsr x0, x17, #48
+ 0xfffffff0270d5edc: strh w0, [x15, #0x6]
+ 0xfffffff0270d5ee0: lsr x17, x17, #32
+ 0xfffffff0270d5ee4: strh w17, [x15, #0x4]
+ 0xfffffff0270d5ee8: strh w16, [x15, #0x8]!
+ 0xfffffff0270d5eec: lsr x17, x16, #48
+ 0xfffffff0270d5ef0: strh w17, [x15, #0x6]
+ 0xfffffff0270d5ef4: lsr x16, x16, #32
+ 0xfffffff0270d5ef8: strh w16, [x15, #0x4]
+ 0xfffffff0270d5efc: add x13, x13, #0x20
+ 0xfffffff0270d5f00: subs x14, x14, #0x20
+ 0xfffffff0270d5f04: b.ne 0xfffffff0270d5d98
+ 0xfffffff0270d5f08: cmp x12, x9
+ 0xfffffff0270d5f0c: b.eq 0xfffffff0270d5f74
+ 0xfffffff0270d5f10: tst x9, #0x1c
+ 0xfffffff0270d5f14: b.eq 0xfffffff0270d5f60
+ 0xfffffff0270d5f18: mov x13, x12
+ 0xfffffff0270d5f1c: and x12, x9, #0xfffffffc
+ 0xfffffff0270d5f20: sub x14, x13, x12
+ 0xfffffff0270d5f24: movi.2d v0, #0000000000000000
+ 0xfffffff0270d5f28: fmov x15, d0
+ 0xfffffff0270d5f2c: addpt x16, x10, x13, lsl #2
+ 0xfffffff0270d5f30: stp wzr, wzr, [x16, #0x8]
+ 0xfffffff0270d5f34: stp wzr, wzr, [x16]
+ 0xfffffff0270d5f38: addpt x16, x11, x13, lsl #1
+ 0xfffffff0270d5f3c: strh wzr, [x16, #0x6]
+ 0xfffffff0270d5f40: strh wzr, [x16, #0x4]
+ 0xfffffff0270d5f44: strh w15, [x16, #0x2]
+ 0xfffffff0270d5f48: add x13, x13, #0x4
+ 0xfffffff0270d5f4c: strh w15, [x16]
+ 0xfffffff0270d5f50: adds x14, x14, #0x4
+ 0xfffffff0270d5f54: b.ne 0xfffffff0270d5f2c
+ 0xfffffff0270d5f58: cmp x12, x9
+ 0xfffffff0270d5f5c: b.eq 0xfffffff0270d5f74
+ 0xfffffff0270d5f60: str wzr, [x10, x12, lsl #2]
+ 0xfffffff0270d5f64: strh wzr, [x11, x12, lsl #1]
+ 0xfffffff0270d5f68: add x12, x12, #0x1
+ 0xfffffff0270d5f6c: cmp x12, x9
+ 0xfffffff0270d5f70: b.lo 0xfffffff0270d5f60
  ... (150 changed ops total, truncated)
```
##### `0xfffffff0270ea1e0` → `0xfffffff0270ea434` (1045 → 1045 instrs — refs: '/chosen', 'debug-enabled', 'dart-clock-protection')
```diff
  0xfffffff0270eaf64: adrp x10, 0xfffffff02700b000
- 0xfffffff0270eaf68: add x10, x10, #0x60f
+ 0xfffffff0270eb1bc: add x10, x10, #0x60f
  0xfffffff0270eaf98: adrp x10, 0xfffffff02700b000
- 0xfffffff0270eaf9c: add x10, x10, #0x60f
+ 0xfffffff0270eb1f0: add x10, x10, #0x60f
  0xfffffff0270eafc4: adrp x10, 0xfffffff02700b000
- 0xfffffff0270eafc8: add x10, x10, #0x60f
+ 0xfffffff0270eb21c: add x10, x10, #0x60f
  0xfffffff0270eafec: adrp x10, 0xfffffff02700b000
- 0xfffffff0270eaff0: add x10, x10, #0x60f
+ 0xfffffff0270eb244: add x10, x10, #0x60f
  0xfffffff0270eb014: adrp x10, 0xfffffff02700b000
- 0xfffffff0270eb018: add x10, x10, #0x60f
+ 0xfffffff0270eb26c: add x10, x10, #0x60f
  0xfffffff0270eb03c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270eb040: add x10, x10, #0x60f
+ 0xfffffff0270eb294: add x10, x10, #0x60f
  0xfffffff0270eb06c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270eb070: add x10, x10, #0x60f
+ 0xfffffff0270eb2c4: add x10, x10, #0x60f
  0xfffffff0270eb094: adrp x10, 0xfffffff02700b000
- 0xfffffff0270eb098: add x10, x10, #0x60f
+ 0xfffffff0270eb2ec: add x10, x10, #0x60f
  0xfffffff0270eb0bc: adrp x10, 0xfffffff02700b000
- 0xfffffff0270eb0c0: add x10, x10, #0x60f
+ 0xfffffff0270eb314: add x10, x10, #0x60f
  0xfffffff0270eb10c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270eb110: add x10, x10, #0x60f
+ 0xfffffff0270eb364: add x10, x10, #0x60f
  0xfffffff0270eb174: adrp x10, 0xfffffff02700b000
- 0xfffffff0270eb178: add x10, x10, #0x60f
+ 0xfffffff0270eb3cc: add x10, x10, #0x60f
  0xfffffff0270eb19c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270eb1a0: add x10, x10, #0x60f
+ 0xfffffff0270eb3f4: add x10, x10, #0x60f
  0xfffffff0270eb1c4: adrp x10, 0xfffffff02700b000
- 0xfffffff0270eb1c8: add x10, x10, #0x60f
+ 0xfffffff0270eb41c: add x10, x10, #0x60f
  0xfffffff0270eb1ec: adrp x10, 0xfffffff02700b000
- 0xfffffff0270eb1f0: add x10, x10, #0x60f
+ 0xfffffff0270eb444: add x10, x10, #0x60f
  ... (14 changed ops total, truncated)
```
##### `0xfffffff027103a88` → `0xfffffff027103cdc` (1747 → 1747 instrs — refs: '/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E7', 'Could not find device tree in handoff region', '!(io_range->flags & HIB_PHYS_RANGE_FLAG_PROHIBITED)')
```diff
  0xfffffff027103c60: adrp x0, 0xfffffff027017000
- 0xfffffff027103c64: add x0, x0, #0x46
+ 0xfffffff027103eb8: add x0, x0, #0x46
  0xfffffff02710531c: adrp x0, 0xfffffff027017000
- 0xfffffff027105320: add x0, x0, #0x46
+ 0xfffffff027105574: add x0, x0, #0x46
  0xfffffff02710543c: adrp x0, 0xfffffff027017000
- 0xfffffff027105440: add x0, x0, #0x46
+ 0xfffffff027105694: add x0, x0, #0x46
  0xfffffff02710545c: adrp x0, 0xfffffff027017000
- 0xfffffff027105460: add x0, x0, #0x46
+ 0xfffffff0271056b4: add x0, x0, #0x46
  0xfffffff027105474: adrp x0, 0xfffffff027017000
- 0xfffffff027105478: add x0, x0, #0x46
+ 0xfffffff0271056cc: add x0, x0, #0x46
  0xfffffff027105490: adrp x0, 0xfffffff027017000
- 0xfffffff027105494: add x0, x0, #0x46
+ 0xfffffff0271056e8: add x0, x0, #0x46
  0xfffffff0271054b0: adrp x0, 0xfffffff027017000
- 0xfffffff0271054b4: add x0, x0, #0x46
+ 0xfffffff027105708: add x0, x0, #0x46
  0xfffffff0271054c8: adrp x0, 0xfffffff027017000
- 0xfffffff0271054cc: add x0, x0, #0x46
+ 0xfffffff027105720: add x0, x0, #0x46
  0xfffffff0271054e4: adrp x0, 0xfffffff027017000
- 0xfffffff0271054e8: add x0, x0, #0x46
+ 0xfffffff02710573c: add x0, x0, #0x46
  0xfffffff0271054fc: adrp x0, 0xfffffff027017000
- 0xfffffff027105500: add x0, x0, #0x46
+ 0xfffffff027105754: add x0, x0, #0x46
  0xfffffff027105518: adrp x0, 0xfffffff027017000
- 0xfffffff02710551c: add x0, x0, #0x46
+ 0xfffffff027105770: add x0, x0, #0x46
  0xfffffff027105530: adrp x0, 0xfffffff027017000
- 0xfffffff027105534: add x0, x0, #0x46
+ 0xfffffff027105788: add x0, x0, #0x46
  0xfffffff027105548: adrp x0, 0xfffffff027017000
- 0xfffffff02710554c: add x0, x0, #0x46
+ 0xfffffff0271057a0: add x0, x0, #0x46
  0xfffffff027105564: adrp x0, 0xfffffff027017000
- 0xfffffff027105568: add x0, x0, #0x46
+ 0xfffffff0271057bc: add x0, x0, #0x46
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270eb234` → `0xfffffff0270eb488` (3363 → 3363 instrs — refs: 'dart-id', 'name', 'dart-sep')
```diff
  0xfffffff0270ed5c0: adrp x10, 0xfffffff02700b000
- 0xfffffff0270ed5c4: add x10, x10, #0x60f
+ 0xfffffff0270ed818: add x10, x10, #0x60f
  0xfffffff0270ed7f4: adrp x10, 0xfffffff02700b000
- 0xfffffff0270ed7f8: add x10, x10, #0x60f
+ 0xfffffff0270eda4c: add x10, x10, #0x60f
  0xfffffff0270ed824: adrp x10, 0xfffffff02700b000
- 0xfffffff0270ed828: add x10, x10, #0x60f
+ 0xfffffff0270eda7c: add x10, x10, #0x60f
  0xfffffff0270ede90: adrp x10, 0xfffffff02700b000
- 0xfffffff0270ede94: add x10, x10, #0x60f
+ 0xfffffff0270ee0e8: add x10, x10, #0x60f
  0xfffffff0270edec8: adrp x10, 0xfffffff02700b000
- 0xfffffff0270edecc: add x10, x10, #0x60f
+ 0xfffffff0270ee120: add x10, x10, #0x60f
  0xfffffff0270edef8: adrp x10, 0xfffffff02700b000
- 0xfffffff0270edefc: add x10, x10, #0x60f
+ 0xfffffff0270ee150: add x10, x10, #0x60f
  0xfffffff0270edf20: adrp x10, 0xfffffff02700b000
- 0xfffffff0270edf24: add x10, x10, #0x60f
+ 0xfffffff0270ee178: add x10, x10, #0x60f
  0xfffffff0270edf4c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270edf50: add x10, x10, #0x60f
+ 0xfffffff0270ee1a4: add x10, x10, #0x60f
  0xfffffff0270ee2bc: adrp x10, 0xfffffff02700b000
- 0xfffffff0270ee2c0: add x10, x10, #0x60f
+ 0xfffffff0270ee514: add x10, x10, #0x60f
```
##### `0xfffffff02710675c` → `0xfffffff0271069b0` (2240 → 2240 instrs — refs: 'key-sptm-ctrr', 'key-xnu-ctrr', 'key-exclave-original')
```diff
  0xfffffff027107de4: adrp x0, 0xfffffff027017000
- 0xfffffff027107de8: add x0, x0, #0x46
+ 0xfffffff02710803c: add x0, x0, #0x46
  0xfffffff027107e1c: adrp x0, 0xfffffff027017000
- 0xfffffff027107e20: add x0, x0, #0x46
+ 0xfffffff027108074: add x0, x0, #0x46
  0xfffffff027107e64: adrp x0, 0xfffffff027017000
- 0xfffffff027107e68: add x0, x0, #0x46
+ 0xfffffff0271080bc: add x0, x0, #0x46
  0xfffffff0271087d8: adrp x0, 0xfffffff027017000
- 0xfffffff0271087dc: add x0, x0, #0x46
+ 0xfffffff027108a30: add x0, x0, #0x46
  0xfffffff027108810: adrp x0, 0xfffffff027017000
- 0xfffffff027108814: add x0, x0, #0x46
+ 0xfffffff027108a68: add x0, x0, #0x46
  0xfffffff027108848: adrp x0, 0xfffffff027017000
- 0xfffffff02710884c: add x0, x0, #0x46
+ 0xfffffff027108aa0: add x0, x0, #0x46
  0xfffffff027108880: adrp x0, 0xfffffff027017000
- 0xfffffff027108884: add x0, x0, #0x46
+ 0xfffffff027108ad8: add x0, x0, #0x46
  0xfffffff0271088cc: adrp x0, 0xfffffff027017000
- 0xfffffff0271088d0: add x0, x0, #0x46
+ 0xfffffff027108b24: add x0, x0, #0x46
  0xfffffff027108978: adrp x0, 0xfffffff027017000
- 0xfffffff02710897c: add x0, x0, #0x46
+ 0xfffffff027108bd0: add x0, x0, #0x46
```
##### `0xfffffff0270daf6c` → `0xfffffff0270db1b8` (154 → 156 instrs — refs: 'nvme_instance->allowed_functions', 'call', 'nvme.c')
```diff
  0xfffffff0270daf80: adrp x19, 0xfffffff0270ac000
- 0xfffffff0270daf84: ldr x9, [x19, #0x650]
- 0xfffffff0270daf88: ldr w8, [x9, #0x1c]
- 0xfffffff0270daf8c: tbz w8, #0x0, 0xfffffff0270db114
- 0xfffffff0270daf90: ldr x0, [x9, #0x128]
+ 0xfffffff0270db1d0: ldr x8, [x19, #0x650]
+ 0xfffffff0270db1d4: ldr w8, [x8, #0x1c]
+ 0xfffffff0270db1d8: tbz w8, #0x0, 0xfffffff0270db368
+ 0xfffffff0270db1dc: dmb st
+ 0xfffffff0270db1e0: ldr x8, [x19, #0x650]
+ 0xfffffff0270db1e4: ldr x0, [x8, #0x128]
```
##### `0xfffffff0270f7610` → `0xfffffff0270f7864` (3402 → 3402 instrs — refs: '/', '/defaults', 'pmap-io-ranges')
```diff
  0xfffffff0270f8d74: adrp x0, 0xfffffff027007000
- 0xfffffff0270f8d78: add x0, x0, #0xd48
+ 0xfffffff0270f8fcc: add x0, x0, #0xd48
  0xfffffff0270f9224: adrp x0, 0xfffffff027007000
- 0xfffffff0270f9228: add x0, x0, #0xd48
+ 0xfffffff0270f947c: add x0, x0, #0xd48
  0xfffffff0270faa90: adrp x0, 0xfffffff027007000
- 0xfffffff0270faa94: add x0, x0, #0xd48
+ 0xfffffff0270face8: add x0, x0, #0xd48
  0xfffffff0270faaac: adrp x0, 0xfffffff027007000
- 0xfffffff0270faab0: add x0, x0, #0xd48
+ 0xfffffff0270fad04: add x0, x0, #0xd48
  0xfffffff0270faac8: adrp x0, 0xfffffff027007000
- 0xfffffff0270faacc: add x0, x0, #0xd48
+ 0xfffffff0270fad20: add x0, x0, #0xd48
  0xfffffff0270fab1c: adrp x0, 0xfffffff027007000
- 0xfffffff0270fab20: add x0, x0, #0xd48
+ 0xfffffff0270fad74: add x0, x0, #0xd48
```
##### `0xfffffff0270e5348` → `0xfffffff0270e559c` (102 → 102 instrs — refs: 't8110dart_set_ps_wr_dis', '/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E7', '%s: dart %s:%s:%d: Failed to set WR_DIS bit')
```diff
  0xfffffff0270e540c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270e5410: add x10, x10, #0x60f
+ 0xfffffff0270e5664: add x10, x10, #0x60f
  0xfffffff0270e544c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270e5450: add x10, x10, #0x60f
+ 0xfffffff0270e56a4: add x10, x10, #0x60f
  0xfffffff0270e5478: adrp x10, 0xfffffff02700b000
- 0xfffffff0270e547c: add x10, x10, #0x60f
+ 0xfffffff0270e56d0: add x10, x10, #0x60f
  0xfffffff0270e54c4: adrp x10, 0xfffffff02700b000
- 0xfffffff0270e54c8: add x10, x10, #0x60f
+ 0xfffffff0270e571c: add x10, x10, #0x60f
```
##### `0xfffffff0270d45e0` → `0xfffffff0270d45e0` (67 → 67 instrs — refs: 'chosen/hibernation', '/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E7', 'chosen/hibernation node not found in DT for key')
```diff
  0xfffffff0270d4628: adrp x0, 0xfffffff027007000
- 0xfffffff0270d462c: add x0, x0, #0xd48
+ 0xfffffff0270d462c: add x0, x0, #0xd48
  0xfffffff0270d4688: adrp x0, 0xfffffff027007000
- 0xfffffff0270d468c: add x0, x0, #0xd48
+ 0xfffffff0270d468c: add x0, x0, #0xd48
  0xfffffff0270d46b0: adrp x0, 0xfffffff027007000
- 0xfffffff0270d46b4: add x0, x0, #0xd48
+ 0xfffffff0270d46b4: add x0, x0, #0xd48
```
##### `0xfffffff0270da80c` → `0xfffffff0270daa58` (472 → 472 instrs — refs: 'addr', 'nvme_validation.h', 'validate_nvme_page')
```diff
  0xfffffff0270dae88: add x10, x10, #0xfdc
- 0xfffffff0270dae8c: mov w12, #0x418
+ 0xfffffff0270db0d8: mov w12, #0x432
  0xfffffff0270daed0: add x11, x11, #0x91
- 0xfffffff0270daed4: mov w12, #0x447
+ 0xfffffff0270db120: mov w12, #0x461
  0xfffffff0270daf3c: add x9, x9, #0x89
- 0xfffffff0270daf40: mov w10, #0x43f
+ 0xfffffff0270db18c: mov w10, #0x459
```
##### `0xfffffff0270e381c` → `0xfffffff0270e3a70` (1673 → 1673 instrs — refs: 'state->power_state', 'dart_id', 't8110dart.c')
```diff
  0xfffffff0270e4bd4: adrp x10, 0xfffffff02700b000
- 0xfffffff0270e4bd8: add x10, x10, #0x60f
+ 0xfffffff0270e4e2c: add x10, x10, #0x60f
  0xfffffff0270e5054: adrp x10, 0xfffffff02700b000
- 0xfffffff0270e5058: add x10, x10, #0x60f
+ 0xfffffff0270e52ac: add x10, x10, #0x60f
  0xfffffff0270e507c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270e5080: add x10, x10, #0x60f
+ 0xfffffff0270e52d4: add x10, x10, #0x60f
```
##### `0xfffffff0270e57e4` → `0xfffffff0270e5a38` (689 → 689 instrs — refs: 't8110dart_read_dart_reg', '%s: dart %p (%s:%u): Invalid DART instance %u', 'down')
```diff
  0xfffffff0270e60c0: adrp x10, 0xfffffff02700b000
- 0xfffffff0270e60c4: add x10, x10, #0x60f
+ 0xfffffff0270e6318: add x10, x10, #0x60f
  0xfffffff0270e60e8: adrp x10, 0xfffffff02700b000
- 0xfffffff0270e60ec: add x10, x10, #0x60f
+ 0xfffffff0270e6340: add x10, x10, #0x60f
  0xfffffff0270e6110: adrp x10, 0xfffffff02700b000
- 0xfffffff0270e6114: add x10, x10, #0x60f
+ 0xfffffff0270e6368: add x10, x10, #0x60f
```
##### `0xfffffff02710352c` → `0xfffffff027103780` (23 → 23 instrs)
```diff
  0xfffffff027103544: mov x1, #0x0
- 0xfffffff027103548: adr x30, 0xfffffff027103550
+ 0xfffffff02710379c: adr x30, 0xfffffff0271037a4
  0xfffffff02710355c: mov x1, #0x0
- 0xfffffff027103560: adr x30, 0xfffffff027103568
+ 0xfffffff0271037b4: adr x30, 0xfffffff0271037bc
  0xfffffff027103578: mov x1, #0x0
- 0xfffffff02710357c: adr x30, 0xfffffff027103584
+ 0xfffffff0271037d0: adr x30, 0xfffffff0271037d8
```
##### `0xfffffff0270d523c` → `0xfffffff0270d523c` (362 → 362 instrs — refs: '/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E7', 'key is all-zero', 'key not found in DT')
```diff
  0xfffffff0270d529c: adrp x0, 0xfffffff027007000
- 0xfffffff0270d52a0: add x0, x0, #0xd48
+ 0xfffffff0270d52a0: add x0, x0, #0xd48
  0xfffffff0270d57cc: adrp x0, 0xfffffff027007000
- 0xfffffff0270d57d0: add x0, x0, #0xd48
+ 0xfffffff0270d57d0: add x0, x0, #0xd48
```
##### `0xfffffff0270d8a88` → `0xfffffff0270d8cd4` (237 → 237 instrs — refs: 'nvme_instance->allowed_functions', 'call', 'nvme.c')
```diff
  0xfffffff0270d8d8c: add x11, x11, #0xfdc
- 0xfffffff0270d8d90: mov w12, #0x51d
+ 0xfffffff0270d8fdc: mov w12, #0x537
  0xfffffff0270d8e08: add x10, x10, #0x1ad
- 0xfffffff0270d8e0c: mov w12, #0x525
+ 0xfffffff0270d9058: mov w12, #0x53f
```
##### `0xfffffff0270d9fd4` → `0xfffffff0270da220` (526 → 526 instrs — refs: 'nvme_instance->allowed_functions', 'call', 'nvme.c')
```diff
  0xfffffff0270da75c: add x10, x10, #0xfdc
- 0xfffffff0270da760: mov w11, #0x4a2
+ 0xfffffff0270da9ac: mov w11, #0x4bc
  0xfffffff0270da7a8: add x10, x10, #0xfdc
- 0xfffffff0270da7ac: mov w11, #0x49f
+ 0xfffffff0270da9f8: mov w11, #0x4b9
```
##### `0xfffffff0270df958` → `0xfffffff0270dfbac` (210 → 210 instrs — refs: 'gen3_tlbi_cmd_payload_insert_field', '/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E7', '%s: dart %s:%s:%d: error, value (0x%016llx_%016llx) exceeds ')
```diff
  0xfffffff0270dfb60: adrp x10, 0xfffffff02700b000
- 0xfffffff0270dfb64: add x10, x10, #0x60f
+ 0xfffffff0270dfdb8: add x10, x10, #0x60f
  0xfffffff0270dfb94: adrp x10, 0xfffffff02700b000
- 0xfffffff0270dfb98: add x10, x10, #0x60f
+ 0xfffffff0270dfdec: add x10, x10, #0x60f
```
##### `0xfffffff0270ee6c0` → `0xfffffff0270ee914` (41 → 41 instrs — refs: 'state', 'dart_assert_prop_size', '/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E7')
```diff
  0xfffffff0270ee6fc: adrp x10, 0xfffffff02700b000
- 0xfffffff0270ee700: add x10, x10, #0x60f
+ 0xfffffff0270ee954: add x10, x10, #0x60f
  0xfffffff0270ee748: adrp x10, 0xfffffff02700b000
- 0xfffffff0270ee74c: add x10, x10, #0x60f
+ 0xfffffff0270ee9a0: add x10, x10, #0x60f
```
##### `0xfffffff0270d1f04` → `0xfffffff0270d1f04` (93 → 93 instrs — refs: 'SPTM-820.40.24|2026-10-03:20:11:40.632663|', 'SPTM-820.40.23|2026-09-27:19:59:11.633384|')
```diff
  0xfffffff0270d2068: adrp x8, 0xfffffff02701a000
- 0xfffffff0270d206c: add x8, x8, #0x8aa
+ 0xfffffff0270d206c: add x8, x8, #0x8aa
```
##### `0xfffffff0270d8e3c` → `0xfffffff0270d9088` (285 → 285 instrs — refs: 'addr', 'nvme_validation.h', 'validate_nvme_page')
```diff
  0xfffffff0270d91f0: add x8, x8, #0x3a2
- 0xfffffff0270d91f4: mov w9, #0x5f3
+ 0xfffffff0270d9440: mov w9, #0x60d
```
##### `0xfffffff0270d92b0` → `0xfffffff0270d94fc` (135 → 135 instrs — refs: 'nvme_instance->allowed_functions', 'call', 'nvme.c')
```diff
  0xfffffff0270d949c: add x8, x8, #0x351
- 0xfffffff0270d94a0: mov w10, #0x5d6
+ 0xfffffff0270d96ec: mov w10, #0x5f0
```
##### `0xfffffff0270d96ec` → `0xfffffff0270d9938` (130 → 130 instrs — refs: 'nvme_instance->allowed_functions', 'call', 'nvme.c')
```diff
  0xfffffff0270d98c4: add x8, x8, #0x31c
- 0xfffffff0270d98c8: mov w10, #0x5c1
+ 0xfffffff0270d9b14: mov w10, #0x5db
```
##### `0xfffffff0270d98f4` → `0xfffffff0270d9b40` (140 → 140 instrs — refs: 'nvme_instance->allowed_functions', 'call', 'nvme.c')
```diff
  0xfffffff0270d9ab0: add x8, x8, #0x2b3
- 0xfffffff0270d9ab4: mov w9, #0x59a
+ 0xfffffff0270d9d00: mov w9, #0x5b4
```
##### `0xfffffff0270d9b24` → `0xfffffff0270d9d70` (228 → 228 instrs — refs: 'pio_write_synchronize_serror', 'nvme_instance->allowed_functions', 'call')
```diff
  0xfffffff0270d9e40: add x8, x8, #0x233
- 0xfffffff0270d9e44: mov w9, #0x568
+ 0xfffffff0270da090: mov w9, #0x582
```
##### `0xfffffff0270df398` → `0xfffffff0270df5ec` (60 → 60 instrs — refs: 'state', 't8110dart_write_dart_reg', '/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E7')
```diff
  0xfffffff0270df418: adrp x10, 0xfffffff02700b000
- 0xfffffff0270df41c: add x10, x10, #0x60f
+ 0xfffffff0270df670: add x10, x10, #0x60f
```
##### `0xfffffff0270e01dc` → `0xfffffff0270e0430` (142 → 142 instrs — refs: 't8110dart_read_dart_reg', '%s: dart %p (%s:%u): Invalid DART instance %u', 'state')
```diff
  0xfffffff0270e0344: adrp x10, 0xfffffff02700b000
- 0xfffffff0270e0348: add x10, x10, #0x60f
+ 0xfffffff0270e059c: add x10, x10, #0x60f
```
##### `0xfffffff0270e1cf0` → `0xfffffff0270e1f44` (17 → 17 instrs — refs: 'state', 't8110dart_sid_is_valid', '/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E7')
```diff
  0xfffffff0270e1d14: adrp x10, 0xfffffff02700b000
- 0xfffffff0270e1d18: add x10, x10, #0x60f
+ 0xfffffff0270e1f6c: add x10, x10, #0x60f
```
##### `0xfffffff0270e1d64` → `0xfffffff0270e1fb8` (17 → 17 instrs — refs: 'state', 't8110dart_sid_is_valid_apf_remap', '/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E7')
```diff
  0xfffffff0270e1d88: adrp x10, 0xfffffff02700b000
- 0xfffffff0270e1d8c: add x10, x10, #0x60f
+ 0xfffffff0270e1fe0: add x10, x10, #0x60f
```
##### `0xfffffff0270e35f0` → `0xfffffff0270e3844` (70 → 70 instrs — refs: 'state', 't8110dart_verify_bypass', '/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E7')
```diff
  0xfffffff0270e3698: adrp x10, 0xfffffff02700b000
- 0xfffffff0270e369c: add x10, x10, #0x60f
+ 0xfffffff0270e38f0: add x10, x10, #0x60f
```
##### `0xfffffff0270e3708` → `0xfffffff0270e395c` (69 → 69 instrs — refs: 'state', 't8110dart_read_dapf_reg', '/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E7')
```diff
  0xfffffff0270e377c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270e3780: add x10, x10, #0x60f
+ 0xfffffff0270e39d4: add x10, x10, #0x60f
```
##### `0xfffffff0270e5240` → `0xfffffff0270e5494` (66 → 66 instrs — refs: 'state', 't8110dart_write_piogw_reg', '%s: dart %p (%s:%u): Invalid PIOGW instance %u')
```diff
  0xfffffff0270e5304: adrp x10, 0xfffffff02700b000
- 0xfffffff0270e5308: add x10, x10, #0x60f
+ 0xfffffff0270e555c: add x10, x10, #0x60f
```
##### `0xfffffff0270e54e0` → `0xfffffff0270e5734` (66 → 66 instrs — refs: 'state', 't8110dart_write_gapf_reg', '%s: dart %p (%s:%u): Invalid GAPF instance %u')
```diff
  0xfffffff0270e55a4: adrp x10, 0xfffffff02700b000
- 0xfffffff0270e55a8: add x10, x10, #0x60f
+ 0xfffffff0270e57fc: add x10, x10, #0x60f
```
##### `0xfffffff0270e55e8` → `0xfffffff0270e583c` (74 → 74 instrs — refs: 'state', 't8110dart_write_dapf_reg', '/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E7')
```diff
  0xfffffff0270e5678: adrp x10, 0xfffffff02700b000
- 0xfffffff0270e567c: add x10, x10, #0x60f
+ 0xfffffff0270e58d0: add x10, x10, #0x60f
```
##### `0xfffffff0270e5710` → `0xfffffff0270e5964` (53 → 53 instrs — refs: 'state', 't8110dart_read_dart_reg', '/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E7')
```diff
  0xfffffff0270e576c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270e5770: add x10, x10, #0x60f
+ 0xfffffff0270e59c4: add x10, x10, #0x60f
```
##### `0xfffffff0270e6af0` → `0xfffffff0270e6d44` (231 → 231 instrs — refs: 'level', 'tte->raw', 't8110dart.c')
```diff
  0xfffffff0270e6dcc: adrp x10, 0xfffffff02700b000
- 0xfffffff0270e6dd0: add x10, x10, #0x60f
+ 0xfffffff0270e7024: add x10, x10, #0x60f
```
##### `0xfffffff0270e6e8c` → `0xfffffff0270e70e0` (205 → 205 instrs — refs: 't8110dart_invalidate_tlb_by_dva', 'state', 't8110dart_invalidate_tlb')
```diff
  0xfffffff0270e7058: adrp x10, 0xfffffff02700b000
- 0xfffffff0270e705c: add x10, x10, #0x60f
+ 0xfffffff0270e72b0: add x10, x10, #0x60f
```
##### `0xfffffff0270e8b0c` → `0xfffffff0270e8d60` (257 → 257 instrs — refs: 't8110dart_verify_sid_config', '%s: dart %p (%s:%u): DART instance %u: SID_CONFIG[%u] 0x%08x', 't8110dart_write_dart_reg')
```diff
  0xfffffff0270e8dc4: adrp x10, 0xfffffff02700b000
- 0xfffffff0270e8dc8: add x10, x10, #0x60f
+ 0xfffffff0270e901c: add x10, x10, #0x60f
```
##### `0xfffffff0270e9f4c` → `0xfffffff0270ea1a0` (165 → 165 instrs — refs: 't8110dart.c', 't8110dart_retype_in', '%s(%s:%d) - new_type(%s)\n')
```diff
  0xfffffff0270ea1b4: adrp x10, 0xfffffff02700b000
- 0xfffffff0270ea1b8: add x10, x10, #0x60f
+ 0xfffffff0270ea40c: add x10, x10, #0x60f
```
##### `0xfffffff0270ee890` → `0xfffffff0270eeae4` (715 → 715 instrs — refs: 'apf-bypass', '%s-%d', 'vm-base')
```diff
  0xfffffff0270ef0a8: adrp x10, 0xfffffff02700b000
- 0xfffffff0270ef0ac: add x10, x10, #0x60f
+ 0xfffffff0270ef300: add x10, x10, #0x60f
```
##### `0xfffffff027102098` → `0xfffffff0271022ec` (361 → 361 instrs — refs: 'dispatch.c', 'dispatch_state_machine', '%s(%s:%d) - txm_stack(%#llx), phys_type(%u), domain(%s), tab')
```diff
  0xfffffff02710262c: mov w17, #0xd7e1
- 0xfffffff027102630: adr x30, 0xfffffff027102638
+ 0xfffffff027102884: adr x30, 0xfffffff02710288c
```
</details>
