# SPTM High-Level Diff: 27.2 beta 3 (24B5099f) → 27.2 beta 4 (24B5110a)

| Property | Old | New |
| :--- | :--- | :--- |
| **Binary Name** | `sptm.t8110.release` | `sptm.t8110.release` |
| **UUID** | `6696FF80-871D-35FA-B724-57C4D288B223` | `7012DC6E-7ED7-3D4B-B387-3ED66C83DF4F` |
| **File Size** | `1,212,448` B | `1,212,448` B |
| **Semantic Strings** | `2472` | `2472` (+1 / -1) |

## Segment & Section Deltas

| Section | Old Size | New Size | Delta |
| :--- | ---: | ---: | ---: |
| `__TEXT.__cstring` | `0x151be` (86462) | `0x151be` (86462) | `0` |
| `__TEXT.__const` | `0xa74` (2676) | `0xa74` (2676) | `0` |
| `__TEXT.__binname` | `0x40` (64) | `0x40` (64) | `0` |
| `__TEXT.__chain_starts` | `0x14` (20) | `0x14` (20) | `0` |
| `__DATA_CONST.__const` | `0x7b00` (31488) | `0x7b00` (31488) | `0` |
| `__LATE_CONST.__late_const` | `0x70840` (460864) | `0x70840` (460864) | `0` |
| `__TEXT_EXEC.__text` | `0x5c394` (377748) | `0x5c628` (378408) | `+660` |
| `__TEXT_EXEC.__exc` | `0x2000` (8192) | `0x2000` (8192) | `0` |
| `__LAST.__pinst` | `0xc` (12) | `0xc` (12) | `0` |
| `__DATA.__data` | `0xf` (15) | `0xf` (15) | `0` |
| `__DATA.__auth_ptr` | `0x18` (24) | `0x18` (24) | `0` |
| `__DATA.__bss` | `0x5fa8` (24488) | `0x5fa8` (24488) | `0` |
| `__DATA.__common` | `0xb488` (46216) | `0xb488` (46216) | `0` |
| `__BOOTDATA.__data` | `0x18000` (98304) | `0x18000` (98304) | `0` |

## Categorized String & Security-Boundary Deltas

#### Other (+1 / -1)

```diff
+ SPTM-820.40.24|2026-10-03:20:11:40.632663|
- SPTM-820.40.23|2026-09-27:19:59:11.633384|
```

### __TEXT_EXEC.__text Function Diff

- **Functions**: `634` → `634` (`identical=576`, `changed=58`, `added=0`, `removed=0`)

#### Changed Functions

| Old VA | New VA | Instrs (Old → New) | Changed Ops | Referenced Strings |
| :--- | :--- | :---: | ---: | :--- |
| `0xfffffff0270b9410` | `0xfffffff0270b9410` | `249 → 412` | `166` | `cpu_page_tsd`, `%s: Type (%s) class of FTE (%p) does not match the type class of…`, `rc32_dec`, `%s: refcnt underflow: rc %p old_value %lld value %lld`, +6 more |
| `0xfffffff0270e3e30` | `0xfffffff0270e40c4` | `1773 → 1773` | `14` | `/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E74787…`, `Could not find device tree in handoff region`, `!(io_range->flags & HIB_PHYS_RANGE_FLAG_PROHIBITED)`, `chosen/memory-map`, +54 more |
| `0xfffffff0270e6bb4` | `0xfffffff0270e6e48` | `2219 → 2219` | `10` | `key-sptm-ctrr`, `key-xnu-ctrr`, `key-exclave-original`, `key-exclave`, +37 more |
| `0xfffffff0270cb45c` | `0xfffffff0270cb6f0` | `941 → 941` | `9` | `/chosen`, `debug-enabled`, `dart-clock-protection`, `dart-ps-wr-dis-entries`, +19 more |
| `0xfffffff0270cc310` | `0xfffffff0270cc5a4` | `3376 → 3376` | `9` | `dart-id`, `name`, `dart-sep`, `txm-secure-channel-base`, +167 more |
| `0xfffffff0270bddc0` | `0xfffffff0270be04c` | `62 → 64` | `6` | `nvme_instance->allowed_functions`, `call`, `nvme.c`, `validate_nvme_call_allowed`, +1 more |
| `0xfffffff0270d8ce4` | `0xfffffff0270d8f78` | `3344 → 3344` | `6` | `/`, `/defaults`, `pmap-io-ranges`, `dynamic iboot`, +93 more |
| `0xfffffff0270c66d0` | `0xfffffff0270c6964` | `80 → 80` | `4` | `t8110dart_set_ps_wr_dis`, `/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E74787…`, `%s: dart %s:%s:%d: Failed to set WR_DIS bit`, `dart_ps_wr_dis_map`, +4 more |
| `0xfffffff0270b8058` | `0xfffffff0270b8058` | `67 → 67` | `3` | `chosen/hibernation`, `/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E74787…`, `chosen/hibernation node not found in DT for key`, `key has unexpected size`, +2 more |
| `0xfffffff0270bd660` | `0xfffffff0270bd8ec` | `472 → 472` | `3` | `addr`, `nvme_validation.h`, `validate_nvme_page`, `%s(%s:%d) - %s(%#llx)\n`, +29 more |
| `0xfffffff0270c50c4` | `0xfffffff0270c5358` | `1411 → 1411` | `3` | `state->power_state`, `dart_id`, `t8110dart.c`, `sptm_t8110dart_powerup`, +62 more |
| `0xfffffff0270c69bc` | `0xfffffff0270c6c50` | `681 → 681` | `3` | `t8110dart_read_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `down`, `sptm_t8110dart_disable_clock_protection`, +34 more |
| `0xfffffff0270e396c` | `0xfffffff0270e3c00` | `23 → 23` | `3` | — |
| `0xfffffff0270b8d14` | `0xfffffff0270b8d14` | `378 → 378` | `2` | `/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E74787…`, `key is all-zero`, `key not found in DT`, `/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5ED78…` |
| `0xfffffff0270bbde4` | `0xfffffff0270bc070` | `261 → 261` | `2` | `nvme_instance->allowed_functions`, `call`, `nvme.c`, `validate_nvme_call_allowed`, +20 more |
| `0xfffffff0270bcffc` | `0xfffffff0270bd288` | `409 → 409` | `2` | `nvme_instance->allowed_functions`, `call`, `nvme.c`, `validate_nvme_call_allowed`, +17 more |
| `0xfffffff0270cf7d0` | `0xfffffff0270cfa64` | `41 → 41` | `2` | `state`, `dart_assert_prop_size`, `/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E74787…`, `%s: dart %s:%s:%d: %s == NULL`, +3 more |
| `0xfffffff0270b4a08` | `0xfffffff0270b4a08` | `122 → 122` | `1` | `SPTM-820.40.24\|2026-10-03:20:11:40.632663\|`, `SPTM-820.40.23\|2026-09-27:19:59:11.633384\|` |
| `0xfffffff0270b4dd4` | `0xfffffff0270b4dd4` | `434 → 434` | `1` | `TXM-ro`, `BootKC-ro`, `BootKC-le`, `AuxKC-rw`, +7 more |
| `0xfffffff0270bc1f8` | `0xfffffff0270bc484` | `250 → 250` | `1` | `addr`, `nvme_validation.h`, `validate_nvme_page`, `%s(%s:%d) - %s(%#llx)\n`, +23 more |
| `0xfffffff0270bc5e0` | `0xfffffff0270bc86c` | `91 → 91` | `1` | `nvme_instance->allowed_functions`, `call`, `nvme.c`, `validate_nvme_call_allowed`, +7 more |
| `0xfffffff0270bc96c` | `0xfffffff0270bcbf8` | `85 → 85` | `1` | `nvme_instance->allowed_functions`, `call`, `nvme.c`, `validate_nvme_call_allowed`, +7 more |
| `0xfffffff0270bcac0` | `0xfffffff0270bcd4c` | `118 → 118` | `1` | `nvme_instance->allowed_functions`, `call`, `nvme.c`, `validate_nvme_call_allowed`, +12 more |
| `0xfffffff0270bcc98` | `0xfffffff0270bcf24` | `145 → 145` | `1` | `nvme_instance->allowed_functions`, `call`, `nvme.c`, `validate_nvme_call_allowed`, +12 more |
| `0xfffffff0270c1d1c` | `0xfffffff0270c1fb0` | `147 → 147` | `1` | `t8110dart_read_dart_reg`, `%s: dart %p (%s:%u): Invalid DART instance %u`, `state`, `t8110dart_poll`, +6 more |
| `0xfffffff0270c1fcc` | `0xfffffff0270c2260` | `40 → 40` | `1` | `state`, `t8110dart_write_dart_reg`, `/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E74787…`, `%s: dart %s:%s:%d: %s == NULL`, +2 more |
| `0xfffffff0270c35b0` | `0xfffffff0270c3844` | `17 → 17` | `1` | `state`, `t8110dart_sid_is_valid`, `/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E74787…`, `%s: dart %s:%s:%d: %s == NULL`, +1 more |
| `0xfffffff0270c3624` | `0xfffffff0270c38b8` | `17 → 17` | `1` | `state`, `t8110dart_sid_is_valid_apf_remap`, `/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E74787…`, `%s: dart %s:%s:%d: %s == NULL`, +1 more |
| `0xfffffff0270c4e94` | `0xfffffff0270c5128` | `71 → 71` | `1` | `state`, `t8110dart_verify_bypass`, `/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E74787…`, `%s: dart %s:%s:%d: %s == NULL`, +4 more |
| `0xfffffff0270c4fb0` | `0xfffffff0270c5244` | `69 → 69` | `1` | `state`, `t8110dart_read_dapf_reg`, `/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E74787…`, `%s: dart %s:%s:%d: %s == NULL`, +5 more |
| `0xfffffff0270c6810` | `0xfffffff0270c6aa4` | `53 → 53` | `1` | `state`, `t8110dart_write_dapf_reg`, `/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E74787…`, `%s: dart %s:%s:%d: %s == NULL`, +3 more |
| `0xfffffff0270c68e4` | `0xfffffff0270c6b78` | `54 → 54` | `1` | `state`, `t8110dart_read_dart_reg`, `/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E74787…`, `%s: dart %s:%s:%d: %s == NULL`, +4 more |
| `0xfffffff0270c7cb8` | `0xfffffff0270c7f4c` | `243 → 243` | `1` | `level`, `tte->raw`, `t8110dart.c`, `t8110dart_walk_tables`, +7 more |
| `0xfffffff0270c8084` | `0xfffffff0270c8318` | `241 → 241` | `1` | `t8110dart_invalidate_tlb_by_dva`, `state`, `t8110dart_invalidate_tlb`, `/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E74787…`, +13 more |
| `0xfffffff0270c9e54` | `0xfffffff0270ca0e8` | `242 → 242` | `1` | `t8110dart_verify_sid_config`, `%s: dart %p (%s:%u): DART instance %u: SID_CONFIG[%u] 0x%08x doe…`, `t8110dart_write_dart_reg`, `t8110dart_read_dart_reg`, +17 more |
| `0xfffffff0270cb1c8` | `0xfffffff0270cb45c` | `165 → 165` | `1` | `t8110dart.c`, `t8110dart_retype_in`, `%s(%s:%d) - new_type(%s)\n`, `dart_id`, +10 more |
| `0xfffffff0270cf9a0` | `0xfffffff0270cfc34` | `720 → 720` | `1` | `apf-bypass`, `%s-%d`, `vm-base`, `vm-size`, +33 more |
| `0xfffffff0270e2580` | `0xfffffff0270e2814` | `369 → 369` | `1` | `dispatch.c`, `dispatch_state_machine`, `%s(%s:%d) - txm_stack(%#llx), phys_type(%u), domain(%s), table(%…`, `INVALID_DISPATCH_STATE`, +20 more |
| `0xfffffff0270e2b44` | `0xfffffff0270e2dd8` | `36 → 36` | `1` | `handle_exception_action`, `%s: xnu_exc_return_handler not registered`, `%s: vector_type not valid` |
| `0xfffffff0270e2fe8` | `0xfffffff0270e327c` | `104 → 104` | `1` | `dispatch.c`, `dispatch_cmd_call_from_xnu_handler`, `%s(%s:%d) - caller_domain(%s), domain_id(%u), table(%s), endpoin…`, `SPTM_DISPATCH_TABLE_XNU_BOOTSTRAP`, +2 more |
| `0xfffffff0270e3188` | `0xfffffff0270e341c` | `15 → 15` | `1` | — |
| `0xfffffff0270e367c` | `0xfffffff0270e3910` | `176 → 176` | `1` | `get_callee_state`, `%s: [SPTM Dispatch] Invalid hop count in get_callee_state. hop_c…`, `dispatch_cmd_handler`, `%s: Invalid calling_exec_mode %u`, +4 more |
| `0xfffffff0270e39c8` | `0xfffffff0270e3c5c` | `82 → 82` | `1` | `dispatch_cmd_exception_saved_from_sk`, `%s: Unexpected current_hop %llu (vector_type=%s (%u), dispatch_s…`, `%s: Invalid exception vector type: %s (%u) (current_hop=%llu, di…`, `INVALID_VECTOR_TYPE`, +1 more |
| `0xfffffff0270e3cb0` | `0xfffffff0270e3f44` | `10 → 10` | `1` | — |
| `0xfffffff0270e3cd8` | `0xfffffff0270e3f6c` | `7 → 7` | `1` | — |
| `0xfffffff0270e3cf4` | `0xfffffff0270e3f88` | `9 → 9` | `1` | — |
| `0xfffffff0270e3d5c` | `0xfffffff0270e3ff0` | `14 → 14` | `1` | — |
| `0xfffffff0270e3d94` | `0xfffffff0270e4028` | `7 → 7` | `1` | — |
| `0xfffffff0270e3db0` | `0xfffffff0270e4044` | `8 → 8` | `1` | — |
| `0xfffffff0270e3dd0` | `0xfffffff0270e4064` | `9 → 9` | `1` | — |
| `0xfffffff0270e3df4` | `0xfffffff0270e4088` | `8 → 8` | `1` | — |
| `0xfffffff0270e3e14` | `0xfffffff0270e40a8` | `7 → 7` | `1` | — |
| `0xfffffff0270e59e4` | `0xfffffff0270e5c78` | `24 → 24` | `1` | `/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E74787…`, ` Assertion failed: `, `/Library/Caches/com.apple.xbs/0208AC2F-7AB9-4D84-A3C6-2BF5A5ED78…` |
| `0xfffffff0270e5f58` | `0xfffffff0270e61ec` | `122 → 122` | `1` | `!sptm_add_overflow(count, offset, &total_count)`, `!sptm_add_overflow(page, count, &total_count)`, `!sptm_add_overflow(bitmap->last_page, 1, &total_count)`, `!sptm_add_overflow(next_free_in_bank, bitmap_count, &total_count…`, +6 more |
| `0xfffffff0270e65a4` | `0xfffffff0270e6838` | `92 → 92` | `1` | `(hib_ctx->page_list != NULL) && (hib_ctx->next_free_page != 0)`, `/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E74787…`, `Invalid bitmap page attempted to be allocated`, `hib_ctx->restore_slide != 0`, +4 more |
| `0xfffffff0270e6714` | `0xfffffff0270e69a8` | `146 → 146` | `1` | `/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E74787…`, ` Assertion failed: `, `IS_PTE_INVALID(table_base[index + i])`, `level < LEAF_TABLE_LEVEL`, +7 more |
| `0xfffffff0270f1e08` | `0xfffffff0270f209c` | `168 → 168` | `1` | `release_shared_root_pt`, `release_root_pt`, `release_user_root_pt`, `%s: rw_guard_release_shared: %p`, +7 more |
| `0xfffffff0270f31c4` | `0xfffffff0270f3458` | `232 → 232` | `1` | `XNU_DEFAULT`, `sptm_guest_dispatch`, `%s: per-cpu last_avncr_paddr already set (%llx)`, `sptm.c`, +15 more |

<details>
<summary><i>View normalized instruction diffs (top 40 of 58)</i></summary>

##### `0xfffffff0270b9410` → `0xfffffff0270b9410` (249 → 412 instrs — refs: 'cpu_page_tsd', '%s: Type (%s) class of FTE (%p) does not match the type clas', 'rc32_dec')
```diff
  0xfffffff0270b9410: pacibsp
- 0xfffffff0270b9414: sub sp, sp, #0x90
- 0xfffffff0270b9418: stp x28, x27, [sp, #0x30]
- 0xfffffff0270b941c: stp x26, x25, [sp, #0x40]
- 0xfffffff0270b9420: stp x24, x23, [sp, #0x50]
- 0xfffffff0270b9424: stp x22, x21, [sp, #0x60]
- 0xfffffff0270b9428: stp x20, x19, [sp, #0x70]
- 0xfffffff0270b942c: stp x29, x30, [sp, #0x80]
- 0xfffffff0270b9430: add x29, sp, #0x80
+ 0xfffffff0270b9414: sub sp, sp, #0xd0
+ 0xfffffff0270b9418: stp x28, x27, [sp, #0x70]
+ 0xfffffff0270b941c: stp x26, x25, [sp, #0x80]
+ 0xfffffff0270b9420: stp x24, x23, [sp, #0x90]
+ 0xfffffff0270b9424: stp x22, x21, [sp, #0xa0]
+ 0xfffffff0270b9428: stp x20, x19, [sp, #0xb0]
+ 0xfffffff0270b942c: stp x29, x30, [sp, #0xc0]
+ 0xfffffff0270b9430: add x29, sp, #0xc0
  0xfffffff0270b9500: cmp w11, #0x3
- 0xfffffff0270b9504: b.ne 0xfffffff0270b9730
+ 0xfffffff0270b9504: b.ne 0xfffffff0270b99bc
  0xfffffff0270b950c: ldadd w25, w11, [x10]
- 0xfffffff0270b9510: cbz w11, 0xfffffff0270b9768
+ 0xfffffff0270b9510: cbz w11, 0xfffffff0270b99f4
  0xfffffff0270b9538: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270b953c: cbz x8, 0xfffffff0270b97a0
+ 0xfffffff0270b953c: cbz x8, 0xfffffff0270b9a2c
  0xfffffff0270b954c: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270b9550: cbz x8, 0xfffffff0270b97a8
+ 0xfffffff0270b9550: cbz x8, 0xfffffff0270b9a34
  0xfffffff0270b9560: mrs x8, S3_6_C15_C8_0
- 0xfffffff0270b9564: cbz x8, 0xfffffff0270b97b0
+ 0xfffffff0270b9564: cbz x8, 0xfffffff0270b9a3c
  0xfffffff0270b957c: ldr w9, [x8, #0x10]
- 0xfffffff0270b9580: cbz w9, 0xfffffff0270b96cc
+ 0xfffffff0270b9580: cbz w9, 0xfffffff0270b96e0
  0xfffffff0270b96c0: b 0xfffffff0270b9594
+ 0xfffffff0270b96c4: cbz w9, 0xfffffff0270b96e0
+ 0xfffffff0270b96c8: add x10, x8, #0x950
+ 0xfffffff0270b96cc: add x11, x8, #0xdec
+ 0xfffffff0270b96d0: cmp w9, #0x3
+ 0xfffffff0270b96d4: b.hi 0xfffffff0270b96e8
+ 0xfffffff0270b96d8: mov x12, #0x0
+ 0xfffffff0270b96dc: b 0xfffffff0270b9910
+ 0xfffffff0270b96e0: mov x1, #0x0
+ 0xfffffff0270b96e4: b 0xfffffff0270b9928
+ 0xfffffff0270b96e8: cmp w9, #0x20
+ 0xfffffff0270b96ec: b.hs 0xfffffff0270b96f8
+ 0xfffffff0270b96f0: mov x12, #0x0
+ 0xfffffff0270b96f4: b 0xfffffff0270b98a8
+ 0xfffffff0270b96f8: mov x13, #0x0
+ 0xfffffff0270b96fc: and x12, x9, #0xffffffe0
+ 0xfffffff0270b9700: movi.2d v0, #0000000000000000
+ 0xfffffff0270b9704: mov x14, x12
+ 0xfffffff0270b9708: add x15, x10, x13, lsl #2
+ 0xfffffff0270b970c: eor x16, x10, x15
+ 0xfffffff0270b9710: tst x16, #0xffc0000000000000
+ 0xfffffff0270b9714: b.eq 0xfffffff0270b971c
+ 0xfffffff0270b9718: movk x15, #0xc8a2, lsl #48
+ 0xfffffff0270b971c: stp wzr, wzr, [x15, #0x18]
+ 0xfffffff0270b9720: stp wzr, wzr, [x15, #0x10]
+ 0xfffffff0270b9724: stp wzr, wzr, [x15, #0x8]
+ 0xfffffff0270b9728: stp wzr, wzr, [x15]
+ 0xfffffff0270b972c: stp wzr, wzr, [x15, #0x38]
+ 0xfffffff0270b9730: stp wzr, wzr, [x15, #0x30]
+ 0xfffffff0270b9734: stp wzr, wzr, [x15, #0x28]
+ 0xfffffff0270b9738: stp wzr, wzr, [x15, #0x20]
+ 0xfffffff0270b973c: stp wzr, wzr, [x15, #0x58]
+ 0xfffffff0270b9740: stp wzr, wzr, [x15, #0x50]
+ 0xfffffff0270b9744: stp wzr, wzr, [x15, #0x48]
+ 0xfffffff0270b9748: stp wzr, wzr, [x15, #0x40]
+ 0xfffffff0270b974c: stp wzr, wzr, [x15, #0x78]
+ 0xfffffff0270b9750: stp wzr, wzr, [x15, #0x70]
+ 0xfffffff0270b9754: stp wzr, wzr, [x15, #0x68]
+ 0xfffffff0270b9758: stp wzr, wzr, [x15, #0x60]
+ 0xfffffff0270b975c: add x15, x11, x13, lsl #1
+ 0xfffffff0270b9760: eor x16, x11, x15
+ 0xfffffff0270b9764: tst x16, #0xffc0000000000000
+ 0xfffffff0270b9768: b.eq 0xfffffff0270b9770
+ 0xfffffff0270b976c: movk x15, #0xc8a2, lsl #48
+ 0xfffffff0270b9770: str q0, [sp, #0x30]
+ 0xfffffff0270b9774: ldr x16, [sp, #0x30]
+ 0xfffffff0270b9778: strh w16, [x15]
+ 0xfffffff0270b977c: ldr x17, [sp, #0x38]
+ 0xfffffff0270b9780: mov x0, x15
+ 0xfffffff0270b9784: strh w17, [x0, #0x8]!
+ 0xfffffff0270b9788: lsr x1, x17, #48
+ 0xfffffff0270b978c: strh w1, [x0, #0x6]
+ 0xfffffff0270b9790: lsr x1, x17, #32
+ 0xfffffff0270b9794: strh w1, [x0, #0x4]
+ 0xfffffff0270b9798: lsr x17, x17, #16
+ 0xfffffff0270b979c: lsr x0, x16, #48
+ 0xfffffff0270b97a0: strh w0, [x15, #0x6]
+ 0xfffffff0270b97a4: strh w17, [x15, #0xa]
+ 0xfffffff0270b97a8: lsr x17, x16, #32
+ 0xfffffff0270b97ac: strh w17, [x15, #0x4]
+ 0xfffffff0270b97b0: lsr x16, x16, #16
+ 0xfffffff0270b97b4: strh w16, [x15, #0x2]
+ 0xfffffff0270b97b8: str q0, [sp, #0x60]
+ 0xfffffff0270b97bc: ldr x16, [sp, #0x68]
+ 0xfffffff0270b97c0: lsr x17, x16, #16
+ 0xfffffff0270b97c4: strh w17, [x15, #0x1a]
+ 0xfffffff0270b97c8: ldr x17, [sp, #0x60]
+ 0xfffffff0270b97cc: mov x0, x15
+ 0xfffffff0270b97d0: strh w17, [x0, #0x10]!
+ 0xfffffff0270b97d4: lsr x1, x17, #48
+ 0xfffffff0270b97d8: strh w1, [x0, #0x6]
+ 0xfffffff0270b97dc: lsr x1, x17, #32
+ 0xfffffff0270b97e0: strh w1, [x0, #0x4]
+ 0xfffffff0270b97e4: lsr x17, x17, #16
+ 0xfffffff0270b97e8: strh w17, [x15, #0x12]
+ 0xfffffff0270b97ec: strh w16, [x0, #0x8]!
+ 0xfffffff0270b97f0: lsr x17, x16, #48
+ 0xfffffff0270b97f4: strh w17, [x0, #0x6]
+ 0xfffffff0270b97f8: lsr x16, x16, #32
+ 0xfffffff0270b97fc: strh w16, [x0, #0x4]
+ 0xfffffff0270b9800: str q0, [sp, #0x50]
+ 0xfffffff0270b9804: ldr x16, [sp, #0x58]
+ 0xfffffff0270b9808: lsr x17, x16, #16
+ 0xfffffff0270b980c: strh w17, [x15, #0x2a]
+ 0xfffffff0270b9810: ldr x17, [sp, #0x50]
+ 0xfffffff0270b9814: mov x0, x15
+ 0xfffffff0270b9818: strh w17, [x0, #0x20]!
+ 0xfffffff0270b981c: lsr x1, x17, #48
+ 0xfffffff0270b9820: strh w1, [x0, #0x6]
+ 0xfffffff0270b9824: lsr x1, x17, #32
+ 0xfffffff0270b9828: strh w1, [x0, #0x4]
+ 0xfffffff0270b982c: lsr x17, x17, #16
+ 0xfffffff0270b9830: strh w17, [x15, #0x22]
+ 0xfffffff0270b9834: strh w16, [x0, #0x8]!
+ 0xfffffff0270b9838: lsr x17, x16, #48
+ 0xfffffff0270b983c: strh w17, [x0, #0x6]
+ 0xfffffff0270b9840: lsr x16, x16, #32
+ 0xfffffff0270b9844: strh w16, [x0, #0x4]
+ 0xfffffff0270b9848: str q0, [sp, #0x40]
+ 0xfffffff0270b984c: ldr x16, [sp, #0x48]
+ 0xfffffff0270b9850: lsr x17, x16, #16
+ 0xfffffff0270b9854: strh w17, [x15, #0x3a]
+ 0xfffffff0270b9858: ldr x17, [sp, #0x40]
+ 0xfffffff0270b985c: lsr x0, x17, #16
+ 0xfffffff0270b9860: strh w0, [x15, #0x32]
+ 0xfffffff0270b9864: strh w17, [x15, #0x30]!
+ 0xfffffff0270b9868: lsr x0, x17, #48
+ 0xfffffff0270b986c: strh w0, [x15, #0x6]
+ 0xfffffff0270b9870: lsr x17, x17, #32
+ 0xfffffff0270b9874: strh w17, [x15, #0x4]
+ 0xfffffff0270b9878: strh w16, [x15, #0x8]!
+ 0xfffffff0270b987c: lsr x17, x16, #48
+ 0xfffffff0270b9880: strh w17, [x15, #0x6]
+ 0xfffffff0270b9884: lsr x16, x16, #32
+ 0xfffffff0270b9888: strh w16, [x15, #0x4]
+ 0xfffffff0270b988c: add x13, x13, #0x20
+ 0xfffffff0270b9890: subs x14, x14, #0x20
+ 0xfffffff0270b9894: b.ne 0xfffffff0270b9708
+ 0xfffffff0270b9898: cmp x12, x9
+ 0xfffffff0270b989c: b.eq 0xfffffff0270b9924
+ 0xfffffff0270b98a0: tst x9, #0x1c
+ 0xfffffff0270b98a4: b.eq 0xfffffff0270b9910
+ 0xfffffff0270b98a8: mov x13, x12
+ 0xfffffff0270b98ac: and x12, x9, #0xfffffffc
+ 0xfffffff0270b98b0: sub x14, x13, x12
+ 0xfffffff0270b98b4: movi.2d v0, #0000000000000000
+ 0xfffffff0270b98b8: fmov x15, d0
+ 0xfffffff0270b98bc: add x17, x10, x13, lsl #2
+ 0xfffffff0270b98c0: eor x16, x10, x17
+ 0xfffffff0270b98c4: tst x16, #0xffc0000000000000
+ 0xfffffff0270b98c8: b.eq 0xfffffff0270b98d0
+ 0xfffffff0270b98cc: movk x17, #0xc8a2, lsl #48
+ 0xfffffff0270b98d0: stp wzr, wzr, [x17, #0x8]
+ 0xfffffff0270b98d4: stp wzr, wzr, [x17]
+ 0xfffffff0270b98d8: add x17, x11, x13, lsl #1
+ 0xfffffff0270b98dc: eor x16, x11, x17
+ 0xfffffff0270b98e0: tst x16, #0xffc0000000000000
+ 0xfffffff0270b98e4: b.eq 0xfffffff0270b98ec
+ 0xfffffff0270b98e8: movk x17, #0xc8a2, lsl #48
+ 0xfffffff0270b98ec: strh wzr, [x17, #0x6]
+ 0xfffffff0270b98f0: strh wzr, [x17, #0x4]
+ 0xfffffff0270b98f4: strh w15, [x17, #0x2]
+ 0xfffffff0270b98f8: add x13, x13, #0x4
+ 0xfffffff0270b98fc: strh w15, [x17]
+ 0xfffffff0270b9900: adds x14, x14, #0x4
+ 0xfffffff0270b9904: b.ne 0xfffffff0270b98bc
+ 0xfffffff0270b9908: cmp x12, x9
+ 0xfffffff0270b990c: b.eq 0xfffffff0270b9924
+ 0xfffffff0270b9910: str wzr, [x10, x12, lsl #2]
+ 0xfffffff0270b9914: strh wzr, [x11, x12, lsl #1]
+ 0xfffffff0270b9918: add x12, x12, #0x1
+ 0xfffffff0270b991c: cmp x12, x9
+ 0xfffffff0270b9920: b.lo 0xfffffff0270b9910
  ... (166 changed ops total, truncated)
```
##### `0xfffffff0270e3e30` → `0xfffffff0270e40c4` (1773 → 1773 instrs — refs: '/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E7', 'Could not find device tree in handoff region', '!(io_range->flags & HIB_PHYS_RANGE_FLAG_PROHIBITED)')
```diff
  0xfffffff0270e4028: adrp x0, 0xfffffff027016000
- 0xfffffff0270e402c: add x0, x0, #0x136
+ 0xfffffff0270e42c0: add x0, x0, #0x136
  0xfffffff0270e572c: adrp x0, 0xfffffff027016000
- 0xfffffff0270e5730: add x0, x0, #0x136
+ 0xfffffff0270e59c4: add x0, x0, #0x136
  0xfffffff0270e584c: adrp x0, 0xfffffff027016000
- 0xfffffff0270e5850: add x0, x0, #0x136
+ 0xfffffff0270e5ae4: add x0, x0, #0x136
  0xfffffff0270e586c: adrp x0, 0xfffffff027016000
- 0xfffffff0270e5870: add x0, x0, #0x136
+ 0xfffffff0270e5b04: add x0, x0, #0x136
  0xfffffff0270e5884: adrp x0, 0xfffffff027016000
- 0xfffffff0270e5888: add x0, x0, #0x136
+ 0xfffffff0270e5b1c: add x0, x0, #0x136
  0xfffffff0270e58a0: adrp x0, 0xfffffff027016000
- 0xfffffff0270e58a4: add x0, x0, #0x136
+ 0xfffffff0270e5b38: add x0, x0, #0x136
  0xfffffff0270e58c0: adrp x0, 0xfffffff027016000
- 0xfffffff0270e58c4: add x0, x0, #0x136
+ 0xfffffff0270e5b58: add x0, x0, #0x136
  0xfffffff0270e58d8: adrp x0, 0xfffffff027016000
- 0xfffffff0270e58dc: add x0, x0, #0x136
+ 0xfffffff0270e5b70: add x0, x0, #0x136
  0xfffffff0270e58f4: adrp x0, 0xfffffff027016000
- 0xfffffff0270e58f8: add x0, x0, #0x136
+ 0xfffffff0270e5b8c: add x0, x0, #0x136
  0xfffffff0270e590c: adrp x0, 0xfffffff027016000
- 0xfffffff0270e5910: add x0, x0, #0x136
+ 0xfffffff0270e5ba4: add x0, x0, #0x136
  0xfffffff0270e5928: adrp x0, 0xfffffff027016000
- 0xfffffff0270e592c: add x0, x0, #0x136
+ 0xfffffff0270e5bc0: add x0, x0, #0x136
  0xfffffff0270e5940: adrp x0, 0xfffffff027016000
- 0xfffffff0270e5944: add x0, x0, #0x136
+ 0xfffffff0270e5bd8: add x0, x0, #0x136
  0xfffffff0270e5958: adrp x0, 0xfffffff027016000
- 0xfffffff0270e595c: add x0, x0, #0x136
+ 0xfffffff0270e5bf0: add x0, x0, #0x136
  0xfffffff0270e5974: adrp x0, 0xfffffff027016000
- 0xfffffff0270e5978: add x0, x0, #0x136
+ 0xfffffff0270e5c0c: add x0, x0, #0x136
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0270e6bb4` → `0xfffffff0270e6e48` (2219 → 2219 instrs — refs: 'key-sptm-ctrr', 'key-xnu-ctrr', 'key-exclave-original')
```diff
  0xfffffff0270e81d4: adrp x0, 0xfffffff027016000
- 0xfffffff0270e81d8: add x0, x0, #0x136
+ 0xfffffff0270e846c: add x0, x0, #0x136
  0xfffffff0270e820c: adrp x0, 0xfffffff027016000
- 0xfffffff0270e8210: add x0, x0, #0x136
+ 0xfffffff0270e84a4: add x0, x0, #0x136
  0xfffffff0270e8254: adrp x0, 0xfffffff027016000
- 0xfffffff0270e8258: add x0, x0, #0x136
+ 0xfffffff0270e84ec: add x0, x0, #0x136
  0xfffffff0270e8bc0: adrp x0, 0xfffffff027016000
- 0xfffffff0270e8bc4: add x0, x0, #0x136
+ 0xfffffff0270e8e58: add x0, x0, #0x136
  0xfffffff0270e8bf8: adrp x0, 0xfffffff027016000
- 0xfffffff0270e8bfc: add x0, x0, #0x136
+ 0xfffffff0270e8e90: add x0, x0, #0x136
  0xfffffff0270e8c30: adrp x0, 0xfffffff027016000
- 0xfffffff0270e8c34: add x0, x0, #0x136
+ 0xfffffff0270e8ec8: add x0, x0, #0x136
  0xfffffff0270e8c68: adrp x0, 0xfffffff027016000
- 0xfffffff0270e8c6c: add x0, x0, #0x136
+ 0xfffffff0270e8f00: add x0, x0, #0x136
  0xfffffff0270e8cb4: adrp x0, 0xfffffff027016000
- 0xfffffff0270e8cb8: add x0, x0, #0x136
+ 0xfffffff0270e8f4c: add x0, x0, #0x136
  0xfffffff0270e8d50: adrp x0, 0xfffffff027016000
- 0xfffffff0270e8d54: add x0, x0, #0x136
+ 0xfffffff0270e8fe8: add x0, x0, #0x136
  0xfffffff0270e8e3c: adrp x0, 0xfffffff027016000
- 0xfffffff0270e8e40: add x0, x0, #0x136
+ 0xfffffff0270e90d4: add x0, x0, #0x136
```
##### `0xfffffff0270cb45c` → `0xfffffff0270cb6f0` (941 → 941 instrs — refs: '/chosen', 'debug-enabled', 'dart-clock-protection')
```diff
  0xfffffff0270cc14c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cc150: add x10, x10, #0x91
+ 0xfffffff0270cc3e4: add x10, x10, #0x91
  0xfffffff0270cc184: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cc188: add x10, x10, #0x91
+ 0xfffffff0270cc41c: add x10, x10, #0x91
  0xfffffff0270cc1ac: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cc1b0: add x10, x10, #0x91
+ 0xfffffff0270cc444: add x10, x10, #0x91
  0xfffffff0270cc1d4: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cc1d8: add x10, x10, #0x91
+ 0xfffffff0270cc46c: add x10, x10, #0x91
  0xfffffff0270cc1fc: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cc200: add x10, x10, #0x91
+ 0xfffffff0270cc494: add x10, x10, #0x91
  0xfffffff0270cc22c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cc230: add x10, x10, #0x91
+ 0xfffffff0270cc4c4: add x10, x10, #0x91
  0xfffffff0270cc278: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cc27c: add x10, x10, #0x91
+ 0xfffffff0270cc510: add x10, x10, #0x91
  0xfffffff0270cc2a0: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cc2a4: add x10, x10, #0x91
+ 0xfffffff0270cc538: add x10, x10, #0x91
  0xfffffff0270cc2c8: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cc2cc: add x10, x10, #0x91
+ 0xfffffff0270cc560: add x10, x10, #0x91
```
##### `0xfffffff0270cc310` → `0xfffffff0270cc5a4` (3376 → 3376 instrs — refs: 'dart-id', 'name', 'dart-sep')
```diff
  0xfffffff0270ce6f8: adrp x10, 0xfffffff02700b000
- 0xfffffff0270ce6fc: add x10, x10, #0x91
+ 0xfffffff0270ce990: add x10, x10, #0x91
  0xfffffff0270ce92c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270ce930: add x10, x10, #0x91
+ 0xfffffff0270cebc4: add x10, x10, #0x91
  0xfffffff0270ce95c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270ce960: add x10, x10, #0x91
+ 0xfffffff0270cebf4: add x10, x10, #0x91
  0xfffffff0270cefa4: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cefa8: add x10, x10, #0x91
+ 0xfffffff0270cf23c: add x10, x10, #0x91
  0xfffffff0270cefdc: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cefe0: add x10, x10, #0x91
+ 0xfffffff0270cf274: add x10, x10, #0x91
  0xfffffff0270cf00c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cf010: add x10, x10, #0x91
+ 0xfffffff0270cf2a4: add x10, x10, #0x91
  0xfffffff0270cf034: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cf038: add x10, x10, #0x91
+ 0xfffffff0270cf2cc: add x10, x10, #0x91
  0xfffffff0270cf060: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cf064: add x10, x10, #0x91
+ 0xfffffff0270cf2f8: add x10, x10, #0x91
  0xfffffff0270cf3d0: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cf3d4: add x10, x10, #0x91
+ 0xfffffff0270cf668: add x10, x10, #0x91
```
##### `0xfffffff0270bddc0` → `0xfffffff0270be04c` (62 → 64 instrs — refs: 'nvme_instance->allowed_functions', 'call', 'nvme.c')
```diff
  0xfffffff0270bddd4: adrp x19, 0xfffffff027090000
- 0xfffffff0270bddd8: ldr x9, [x19, #0x5f8]
- 0xfffffff0270bdddc: ldr w8, [x9, #0x1c]
- 0xfffffff0270bdde0: tbz w8, #0x0, 0xfffffff0270bde70
- 0xfffffff0270bdde4: ldr x0, [x9, #0x128]
+ 0xfffffff0270be064: ldr x8, [x19, #0x5f8]
+ 0xfffffff0270be068: ldr w8, [x8, #0x1c]
+ 0xfffffff0270be06c: tbz w8, #0x0, 0xfffffff0270be104
+ 0xfffffff0270be070: dmb st
+ 0xfffffff0270be074: ldr x8, [x19, #0x5f8]
+ 0xfffffff0270be078: ldr x0, [x8, #0x128]
```
##### `0xfffffff0270d8ce4` → `0xfffffff0270d8f78` (3344 → 3344 instrs — refs: '/', '/defaults', 'pmap-io-ranges')
```diff
  0xfffffff0270da6b8: adrp x0, 0xfffffff027007000
- 0xfffffff0270da6bc: add x0, x0, #0xbd0
+ 0xfffffff0270da950: add x0, x0, #0xbd0
  0xfffffff0270dab64: adrp x0, 0xfffffff027007000
- 0xfffffff0270dab68: add x0, x0, #0xbd0
+ 0xfffffff0270dadfc: add x0, x0, #0xbd0
  0xfffffff0270dc07c: adrp x0, 0xfffffff027007000
- 0xfffffff0270dc080: add x0, x0, #0xbd0
+ 0xfffffff0270dc314: add x0, x0, #0xbd0
  0xfffffff0270dc098: adrp x0, 0xfffffff027007000
- 0xfffffff0270dc09c: add x0, x0, #0xbd0
+ 0xfffffff0270dc330: add x0, x0, #0xbd0
  0xfffffff0270dc0b4: adrp x0, 0xfffffff027007000
- 0xfffffff0270dc0b8: add x0, x0, #0xbd0
+ 0xfffffff0270dc34c: add x0, x0, #0xbd0
  0xfffffff0270dc108: adrp x0, 0xfffffff027007000
- 0xfffffff0270dc10c: add x0, x0, #0xbd0
+ 0xfffffff0270dc3a0: add x0, x0, #0xbd0
```
##### `0xfffffff0270c66d0` → `0xfffffff0270c6964` (80 → 80 instrs — refs: 't8110dart_set_ps_wr_dis', '/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E7', '%s: dart %s:%s:%d: Failed to set WR_DIS bit')
```diff
  0xfffffff0270c6750: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c6754: add x10, x10, #0x91
+ 0xfffffff0270c69e8: add x10, x10, #0x91
  0xfffffff0270c67a0: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c67a4: add x10, x10, #0x91
+ 0xfffffff0270c6a38: add x10, x10, #0x91
  0xfffffff0270c67cc: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c67d0: add x10, x10, #0x91
+ 0xfffffff0270c6a64: add x10, x10, #0x91
  0xfffffff0270c67f4: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c67f8: add x10, x10, #0x91
+ 0xfffffff0270c6a8c: add x10, x10, #0x91
```
##### `0xfffffff0270b8058` → `0xfffffff0270b8058` (67 → 67 instrs — refs: 'chosen/hibernation', '/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E7', 'chosen/hibernation node not found in DT for key')
```diff
  0xfffffff0270b80a0: adrp x0, 0xfffffff027007000
- 0xfffffff0270b80a4: add x0, x0, #0xbd0
+ 0xfffffff0270b80a4: add x0, x0, #0xbd0
  0xfffffff0270b8100: adrp x0, 0xfffffff027007000
- 0xfffffff0270b8104: add x0, x0, #0xbd0
+ 0xfffffff0270b8104: add x0, x0, #0xbd0
  0xfffffff0270b8128: adrp x0, 0xfffffff027007000
- 0xfffffff0270b812c: add x0, x0, #0xbd0
+ 0xfffffff0270b812c: add x0, x0, #0xbd0
```
##### `0xfffffff0270bd660` → `0xfffffff0270bd8ec` (472 → 472 instrs — refs: 'addr', 'nvme_validation.h', 'validate_nvme_page')
```diff
  0xfffffff0270bdcdc: add x10, x10, #0xb1d
- 0xfffffff0270bdce0: mov w12, #0x418
+ 0xfffffff0270bdf6c: mov w12, #0x432
  0xfffffff0270bdd24: add x11, x11, #0xbd2
- 0xfffffff0270bdd28: mov w12, #0x447
+ 0xfffffff0270bdfb4: mov w12, #0x461
  0xfffffff0270bdd90: add x9, x9, #0xbca
- 0xfffffff0270bdd94: mov w10, #0x43f
+ 0xfffffff0270be020: mov w10, #0x459
```
##### `0xfffffff0270c50c4` → `0xfffffff0270c5358` (1411 → 1411 instrs — refs: 'state->power_state', 'dart_id', 't8110dart.c')
```diff
  0xfffffff0270c6164: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c6168: add x10, x10, #0x91
+ 0xfffffff0270c63fc: add x10, x10, #0x91
  0xfffffff0270c64e4: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c64e8: add x10, x10, #0x91
+ 0xfffffff0270c677c: add x10, x10, #0x91
  0xfffffff0270c650c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c6510: add x10, x10, #0x91
+ 0xfffffff0270c67a4: add x10, x10, #0x91
```
##### `0xfffffff0270c69bc` → `0xfffffff0270c6c50` (681 → 681 instrs — refs: 't8110dart_read_dart_reg', '%s: dart %p (%s:%u): Invalid DART instance %u', 'down')
```diff
  0xfffffff0270c71ec: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c71f0: add x10, x10, #0x91
+ 0xfffffff0270c7484: add x10, x10, #0x91
  0xfffffff0270c72a0: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c72a4: add x10, x10, #0x91
+ 0xfffffff0270c7538: add x10, x10, #0x91
  0xfffffff0270c72c8: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c72cc: add x10, x10, #0x91
+ 0xfffffff0270c7560: add x10, x10, #0x91
```
##### `0xfffffff0270e396c` → `0xfffffff0270e3c00` (23 → 23 instrs)
```diff
  0xfffffff0270e3984: mov x1, #0x0
- 0xfffffff0270e3988: adr x30, 0xfffffff0270e3990
+ 0xfffffff0270e3c1c: adr x30, 0xfffffff0270e3c24
  0xfffffff0270e399c: mov x1, #0x0
- 0xfffffff0270e39a0: adr x30, 0xfffffff0270e39a8
+ 0xfffffff0270e3c34: adr x30, 0xfffffff0270e3c3c
  0xfffffff0270e39b8: mov x1, #0x0
- 0xfffffff0270e39bc: adr x30, 0xfffffff0270e39c4
+ 0xfffffff0270e3c50: adr x30, 0xfffffff0270e3c58
```
##### `0xfffffff0270b8d14` → `0xfffffff0270b8d14` (378 → 378 instrs — refs: '/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E7', 'key is all-zero', 'key not found in DT')
```diff
  0xfffffff0270b8d74: adrp x0, 0xfffffff027007000
- 0xfffffff0270b8d78: add x0, x0, #0xbd0
+ 0xfffffff0270b8d78: add x0, x0, #0xbd0
  0xfffffff0270b92e4: adrp x0, 0xfffffff027007000
- 0xfffffff0270b92e8: add x0, x0, #0xbd0
+ 0xfffffff0270b92e8: add x0, x0, #0xbd0
```
##### `0xfffffff0270bbde4` → `0xfffffff0270bc070` (261 → 261 instrs — refs: 'nvme_instance->allowed_functions', 'call', 'nvme.c')
```diff
  0xfffffff0270bc128: add x11, x11, #0xb1d
- 0xfffffff0270bc12c: mov w12, #0x51d
+ 0xfffffff0270bc3b8: mov w12, #0x537
  0xfffffff0270bc1c4: add x10, x10, #0xcee
- 0xfffffff0270bc1c8: mov w12, #0x525
+ 0xfffffff0270bc454: mov w12, #0x53f
```
##### `0xfffffff0270bcffc` → `0xfffffff0270bd288` (409 → 409 instrs — refs: 'nvme_instance->allowed_functions', 'call', 'nvme.c')
```diff
  0xfffffff0270bd5b0: add x10, x10, #0xb1d
- 0xfffffff0270bd5b4: mov w11, #0x4a2
+ 0xfffffff0270bd840: mov w11, #0x4bc
  0xfffffff0270bd5fc: add x10, x10, #0xb1d
- 0xfffffff0270bd600: mov w11, #0x49f
+ 0xfffffff0270bd88c: mov w11, #0x4b9
```
##### `0xfffffff0270cf7d0` → `0xfffffff0270cfa64` (41 → 41 instrs — refs: 'state', 'dart_assert_prop_size', '/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E7')
```diff
  0xfffffff0270cf80c: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cf810: add x10, x10, #0x91
+ 0xfffffff0270cfaa4: add x10, x10, #0x91
  0xfffffff0270cf858: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cf85c: add x10, x10, #0x91
+ 0xfffffff0270cfaf0: add x10, x10, #0x91
```
##### `0xfffffff0270b4a08` → `0xfffffff0270b4a08` (122 → 122 instrs — refs: 'SPTM-820.40.24|2026-10-03:20:11:40.632663|', 'SPTM-820.40.23|2026-09-27:19:59:11.633384|')
```diff
  0xfffffff0270b4bc0: adrp x8, 0xfffffff027019000
- 0xfffffff0270b4bc4: add x8, x8, #0x73c
+ 0xfffffff0270b4bc4: add x8, x8, #0x73c
```
##### `0xfffffff0270b4dd4` → `0xfffffff0270b4dd4` (434 → 434 instrs — refs: 'TXM-ro', 'BootKC-ro', 'BootKC-le')
```diff
  0xfffffff0270b5280: adrp x8, 0xfffffff027019000
- 0xfffffff0270b5284: add x8, x8, #0x73c
+ 0xfffffff0270b5284: add x8, x8, #0x73c
```
##### `0xfffffff0270bc1f8` → `0xfffffff0270bc484` (250 → 250 instrs — refs: 'addr', 'nvme_validation.h', 'validate_nvme_page')
```diff
  0xfffffff0270bc520: add x8, x8, #0xee3
- 0xfffffff0270bc524: mov w9, #0x5f3
+ 0xfffffff0270bc7b0: mov w9, #0x60d
```
##### `0xfffffff0270bc5e0` → `0xfffffff0270bc86c` (91 → 91 instrs — refs: 'nvme_instance->allowed_functions', 'call', 'nvme.c')
```diff
  0xfffffff0270bc71c: add x8, x8, #0xe92
- 0xfffffff0270bc720: mov w10, #0x5d6
+ 0xfffffff0270bc9ac: mov w10, #0x5f0
```
##### `0xfffffff0270bc96c` → `0xfffffff0270bcbf8` (85 → 85 instrs — refs: 'nvme_instance->allowed_functions', 'call', 'nvme.c')
```diff
  0xfffffff0270bca90: add x8, x8, #0xe5d
- 0xfffffff0270bca94: mov w10, #0x5c1
+ 0xfffffff0270bcd20: mov w10, #0x5db
```
##### `0xfffffff0270bcac0` → `0xfffffff0270bcd4c` (118 → 118 instrs — refs: 'nvme_instance->allowed_functions', 'call', 'nvme.c')
```diff
  0xfffffff0270bcc24: add x8, x8, #0xdf4
- 0xfffffff0270bcc28: mov w9, #0x59a
+ 0xfffffff0270bceb4: mov w9, #0x5b4
```
##### `0xfffffff0270bcc98` → `0xfffffff0270bcf24` (145 → 145 instrs — refs: 'nvme_instance->allowed_functions', 'call', 'nvme.c')
```diff
  0xfffffff0270bce68: add x8, x8, #0xd74
- 0xfffffff0270bce6c: mov w9, #0x568
+ 0xfffffff0270bd0f8: mov w9, #0x582
```
##### `0xfffffff0270c1d1c` → `0xfffffff0270c1fb0` (147 → 147 instrs — refs: 't8110dart_read_dart_reg', '%s: dart %p (%s:%u): Invalid DART instance %u', 'state')
```diff
  0xfffffff0270c1e98: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c1e9c: add x10, x10, #0x91
+ 0xfffffff0270c2130: add x10, x10, #0x91
```
##### `0xfffffff0270c1fcc` → `0xfffffff0270c2260` (40 → 40 instrs — refs: 'state', 't8110dart_write_dart_reg', '/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E7')
```diff
  0xfffffff0270c2024: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c2028: add x10, x10, #0x91
+ 0xfffffff0270c22bc: add x10, x10, #0x91
```
##### `0xfffffff0270c35b0` → `0xfffffff0270c3844` (17 → 17 instrs — refs: 'state', 't8110dart_sid_is_valid', '/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E7')
```diff
  0xfffffff0270c35d4: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c35d8: add x10, x10, #0x91
+ 0xfffffff0270c386c: add x10, x10, #0x91
```
##### `0xfffffff0270c3624` → `0xfffffff0270c38b8` (17 → 17 instrs — refs: 'state', 't8110dart_sid_is_valid_apf_remap', '/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E7')
```diff
  0xfffffff0270c3648: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c364c: add x10, x10, #0x91
+ 0xfffffff0270c38e0: add x10, x10, #0x91
```
##### `0xfffffff0270c4e94` → `0xfffffff0270c5128` (71 → 71 instrs — refs: 'state', 't8110dart_verify_bypass', '/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E7')
```diff
  0xfffffff0270c4f40: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c4f44: add x10, x10, #0x91
+ 0xfffffff0270c51d8: add x10, x10, #0x91
```
##### `0xfffffff0270c4fb0` → `0xfffffff0270c5244` (69 → 69 instrs — refs: 'state', 't8110dart_read_dapf_reg', '/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E7')
```diff
  0xfffffff0270c5024: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c5028: add x10, x10, #0x91
+ 0xfffffff0270c52bc: add x10, x10, #0x91
```
##### `0xfffffff0270c6810` → `0xfffffff0270c6aa4` (53 → 53 instrs — refs: 'state', 't8110dart_write_dapf_reg', '/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E7')
```diff
  0xfffffff0270c6874: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c6878: add x10, x10, #0x91
+ 0xfffffff0270c6b0c: add x10, x10, #0x91
```
##### `0xfffffff0270c68e4` → `0xfffffff0270c6b78` (54 → 54 instrs — refs: 'state', 't8110dart_read_dart_reg', '/Library/Caches/com.apple.xbs/248AEC5C-8250-43CF-8444-CCD9E7')
```diff
  0xfffffff0270c6944: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c6948: add x10, x10, #0x91
+ 0xfffffff0270c6bdc: add x10, x10, #0x91
```
##### `0xfffffff0270c7cb8` → `0xfffffff0270c7f4c` (243 → 243 instrs — refs: 'level', 'tte->raw', 't8110dart.c')
```diff
  0xfffffff0270c7fc4: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c7fc8: add x10, x10, #0x91
+ 0xfffffff0270c825c: add x10, x10, #0x91
```
##### `0xfffffff0270c8084` → `0xfffffff0270c8318` (241 → 241 instrs — refs: 't8110dart_invalidate_tlb_by_dva', 'state', 't8110dart_invalidate_tlb')
```diff
  0xfffffff0270c82b0: adrp x10, 0xfffffff02700b000
- 0xfffffff0270c82b4: add x10, x10, #0x91
+ 0xfffffff0270c8548: add x10, x10, #0x91
```
##### `0xfffffff0270c9e54` → `0xfffffff0270ca0e8` (242 → 242 instrs — refs: 't8110dart_verify_sid_config', '%s: dart %p (%s:%u): DART instance %u: SID_CONFIG[%u] 0x%08x', 't8110dart_write_dart_reg')
```diff
  0xfffffff0270ca0d0: adrp x10, 0xfffffff02700b000
- 0xfffffff0270ca0d4: add x10, x10, #0x91
+ 0xfffffff0270ca368: add x10, x10, #0x91
```
##### `0xfffffff0270cb1c8` → `0xfffffff0270cb45c` (165 → 165 instrs — refs: 't8110dart.c', 't8110dart_retype_in', '%s(%s:%d) - new_type(%s)\n')
```diff
  0xfffffff0270cb430: adrp x10, 0xfffffff02700b000
- 0xfffffff0270cb434: add x10, x10, #0x91
+ 0xfffffff0270cb6c8: add x10, x10, #0x91
```
##### `0xfffffff0270cf9a0` → `0xfffffff0270cfc34` (720 → 720 instrs — refs: 'apf-bypass', '%s-%d', 'vm-base')
```diff
  0xfffffff0270d01cc: adrp x10, 0xfffffff02700b000
- 0xfffffff0270d01d0: add x10, x10, #0x91
+ 0xfffffff0270d0464: add x10, x10, #0x91
```
##### `0xfffffff0270e2580` → `0xfffffff0270e2814` (369 → 369 instrs — refs: 'dispatch.c', 'dispatch_state_machine', '%s(%s:%d) - txm_stack(%#llx), phys_type(%u), domain(%s), tab')
```diff
  0xfffffff0270e2b34: mov w17, #0xd7e1
- 0xfffffff0270e2b38: adr x30, 0xfffffff0270e2b40
+ 0xfffffff0270e2dcc: adr x30, 0xfffffff0270e2dd4
```
##### `0xfffffff0270e2b44` → `0xfffffff0270e2dd8` (36 → 36 instrs — refs: 'handle_exception_action', '%s: xnu_exc_return_handler not registered', '%s: vector_type not valid')
```diff
  0xfffffff0270e2bc4: mov x1, x9
- 0xfffffff0270e2bc8: adr x30, 0xfffffff0270e2bd0
+ 0xfffffff0270e2e5c: adr x30, 0xfffffff0270e2e64
```
##### `0xfffffff0270e2fe8` → `0xfffffff0270e327c` (104 → 104 instrs — refs: 'dispatch.c', 'dispatch_cmd_call_from_xnu_handler', '%s(%s:%d) - caller_domain(%s), domain_id(%u), table(%s), end')
```diff
  0xfffffff0270e3178: mov x1, x9
- 0xfffffff0270e317c: adr x30, 0xfffffff0270e3184
+ 0xfffffff0270e3410: adr x30, 0xfffffff0270e3418
```
</details>
