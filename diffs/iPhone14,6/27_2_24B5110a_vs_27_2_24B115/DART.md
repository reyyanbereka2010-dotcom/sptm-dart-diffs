# DART High-Level Diff: 27.2 beta 4 (24B5110a) → 27.2 RC (24B115)

## Kext Overview

| Kext | Status | Functions (Old → New) | Changed / Added / Removed | Strings (+/-) |
| :--- | :--- | :---: | :---: | :---: |
| `com.apple.driver.AppleT8110DART` | `changed` | `171 → 172` | `33 / +1 / -0` | `+1 / -1` |
| `com.apple.driver.IODARTFamily` | `unchanged` | `398 → 398` | `0 / +0 / -0` | `+0 / -0` |

## `com.apple.driver.AppleT8110DART` — 🔄 CHANGED

- **Fileset VM**: `0xfffffff00774b300` → `0xfffffff007746de0`
- **Semantic Strings**: `235` → `235` (+1 / -1)

### Section Deltas

| Section | Old Size | New Size | Delta |
| :--- | ---: | ---: | ---: |
| `__TEXT.__const` | `0x60` (96) | `0x60` (96) | `0` |
| `__TEXT.__cstring` | `0x2961` (10593) | `0x2963` (10595) | `+2` |
| `__TEXT_EXEC.__text` | `0xfff8` (65528) | `0x102a0` (66208) | `+680` |
| `__TEXT_EXEC.__auth_stubs` | `0x320` (800) | `0x350` (848) | `+48` |
| `__DATA.__data` | `0xc8` (200) | `0xc8` (200) | `0` |
| `__DATA.__common` | `0x38` (56) | `0x38` (56) | `0` |
| `__DATA.__bss` | `0x8` (8) | `0x48` (72) | `+64` |
| `__DATA_CONST.__mod_init_func` | `0x8` (8) | `0x8` (8) | `0` |
| `__DATA_CONST.__mod_term_func` | `0x8` (8) | `0x8` (8) | `0` |
| `__DATA_CONST.__const` | `0x790` (1936) | `0x790` (1936) | `0` |
| `__DATA_CONST.__kalloc_type` | `0x2c0` (704) | `0x2c0` (704) | `0` |
| `__DATA_CONST.__kalloc_var` | `0x410` (1040) | `0x410` (1040) | `0` |
| `__DATA_CONST.__auth_got` | `0x190` (400) | `0x1a8` (424) | `+24` |
| `__DATA_CONST.__got` | `0x40` (64) | `0x40` (64) | `0` |

### String Deltas

#### Other (+1 / -1)

```diff
+ 12111112122212121112211211111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111112222222222222222222222221212223312111111111111111111111111111111111111111111111111111111111111111112112112112111121222212232121221211111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111112111222222222221112222222222211122222222222111222222222222121112111211121112211121112111211122211111111111111111111111111111111111111111111111111111
- 121111121222121211122112111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111122222222222222222222222212122233121111111111111111111111111111111111111111111111111111111111111111121121121121111212222122321212212111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111121112222222222211122222222222111222222222221112222222222221112111211121112211121112111211122211111111111111111111111111111111111111111111111111111
```

### Function Diff

- **Functions**: `171` → `172` (`identical=138`, `changed=33`, `added=1`, `removed=0`)

#### Changed Functions

| Old VA | New VA | Instrs (Old → New) | Changed Ops | Referenced Strings |
| :--- | :--- | :---: | ---: | :--- |
| `0xfffffff0093d3df4` | `0xfffffff0093ce4ac` | `125 → 141` | `24` | `/AppleT8110DART.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff0093d59c0` | `0xfffffff0093d00b8` | `498 → 498` | `23` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `unknown`, +1 more |
| `0xfffffff0093d13e0` | `0xfffffff0093cba58` | `256 → 272` | `19` | `_prepareForPowerDown`, `AppleT8110DART`, `(%s) %s::%s: TLIMITs clamped. Client reset required!\n`, `/AppleT8110DART.h`, +4 more |
| `0xfffffff0093cce58` | `0xfffffff0093c72e8` | `662 → 664` | `14` | `start`, `AppleT8110DART`, `(%s) %s::%s: Full state capture log option ignored -- requires l…`, `dart-id`, +8 more |
| `0xfffffff0093cd8b0` | `0xfffffff0093c7d48` | `1094 → 1094` | `14` | `sids`, `bypass`, `bypass-address`, `pio-granularity`, +53 more |
| `0xfffffff0093d4e5c` | `0xfffffff0093cf554` | `416 → 416` | `14` | `SMMU`, `DART`, ` after shutdown`, `_fatalException`, +28 more |
| `0xfffffff0093db25c` | `0xfffffff0093d5954` | `7 → 15` | `9` | — |
| `0xfffffff0093db278` | `0xfffffff0093d5990` | `7 → 15` | `9` | — |
| `0xfffffff0093da8b8` | `0xfffffff0093d4fb0` | `230 → 230` | `7` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleT8110DART.cpp` |
| `0xfffffff0093d0efc` | `0xfffffff0093cb394` | `132 → 132` | `6` | `clock-protection-slice-index`, `dart-ungang-shared-ps`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff0093d733c` | `0xfffffff0093d1a34` | `51 → 51` | `5` | — |
| `0xfffffff0093d7b48` | `0xfffffff0093d2240` | `178 → 178` | `5` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleT8110DART.cpp` |
| `0xfffffff0093d27ac` | `0xfffffff0093cce64` | `159 → 159` | `4` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff0093d0518` | `0xfffffff0093ca9b0` | `633 → 633` | `3` | `dual-vc-llt-workaround-%d`, `filter-data-instance-%d`, `dapf-instance-%d`, `allow-dram-apf-slices-%d`, +7 more |
| `0xfffffff0093db294` | `0xfffffff0093d59cc` | `144 → 144` | `3` | `still`, `not`, `_gapfAssertState`, `AppleT8110DART`, +5 more |
| `0xfffffff0093d0314` | `0xfffffff0093ca7ac` | `16 → 16` | `2` | — |
| `0xfffffff0093d0388` | `0xfffffff0093ca820` | `100 → 100` | `2` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff0093d61b0` | `0xfffffff0093d08a8` | `143 → 143` | `2` | — |
| `0xfffffff0093d63ec` | `0xfffffff0093d0ae4` | `228 → 228` | `2` | — |
| `0xfffffff0093d74c4` | `0xfffffff0093d1bbc` | `47 → 47` | `2` | — |
| `0xfffffff0093d7e10` | `0xfffffff0093d2508` | `2709 → 2709` | `2` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff0093dbff8` | `0xfffffff0093d6730` | `19 → 19` | `2` | — |
| `0xfffffff0093ccb90` | `0xfffffff0093c7020` | `19 → 19` | `1` | `AppleT8110DART` |
| `0xfffffff0093ccc64` | `0xfffffff0093c70f4` | `18 → 18` | `1` | — |
| `0xfffffff0093cccd4` | `0xfffffff0093c7164` | `19 → 19` | `1` | `AppleT8110DART` |
| `0xfffffff0093ccd20` | `0xfffffff0093c71b0` | `27 → 27` | `1` | — |
| `0xfffffff0093d110c` | `0xfffffff0093cb5a4` | `77 → 77` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff0093d1850` | `0xfffffff0093cbf08` | `53 → 53` | `1` | — |
| `0xfffffff0093d79a4` | `0xfffffff0093d209c` | `105 → 105` | `1` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleT8110DART.cpp` |
| `0xfffffff0093da864` | `0xfffffff0093d4f5c` | `21 → 21` | `1` | — |
| `0xfffffff0093dafa4` | `0xfffffff0093d569c` | `124 → 124` | `1` | `_smmuInitializeStateCapture`, `AppleT8110DART`, `(%s) %s::%s: SMMU state capture %p\n`, `/AppleT8110DART.cpp`, +1 more |
| `0xfffffff0093db194` | `0xfffffff0093d588c` | `50 → 50` | `1` | `_apfInitializeStateCapture`, `AppleT8110DART`, `(%s) %s::%s: APF state capture %p\n` |
| `0xfffffff0093dc3c4` | `0xfffffff0093d6afc` | `21 → 21` | `1` | `AppleT8110DART` |

<details>
<summary><i>View normalized instruction diffs (top 33 of 33)</i></summary>

##### `0xfffffff0093d3df4` → `0xfffffff0093ce4ac` (125 → 141 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: VERIFY failed', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff0093d3e18: ldrb w8, [x0, #0xc60]
- 0xfffffff0093d3e1c: tbz w8, #0x0, 0xfffffff0093d3fa0
+ 0xfffffff0093ce4d4: tbz w8, #0x0, 0xfffffff0093ce698
  0xfffffff0093d3e24: bl 0xfffffff0093dcd08
- 0xfffffff0093d3e28: tbz w0, #0x0, 0xfffffff0093d3fac
+ 0xfffffff0093ce4e0: tbz w0, #0x0, 0xfffffff0093ce6a4
  0xfffffff0093d3e2c: ldrb w8, [x19, #0xc66]
- 0xfffffff0093d3e30: tbz w8, #0x0, 0xfffffff0093d3fb8
+ 0xfffffff0093ce4e8: tbz w8, #0x0, 0xfffffff0093ce6b0
  0xfffffff0093d3e40: ldrb w8, [x19, #0xc64]
- 0xfffffff0093d3e44: tbz w8, #0x0, 0xfffffff0093d3f5c
+ 0xfffffff0093ce4fc: tbz w8, #0x0, 0xfffffff0093ce654
  0xfffffff0093d3e48: ldrb w8, [x19, #0xc6d]
- 0xfffffff0093d3e4c: tbz w8, #0x0, 0xfffffff0093d3e60
+ 0xfffffff0093ce504: tbz w8, #0x0, 0xfffffff0093ce514
  0xfffffff0093d3e50: adrp x8, 0xfffffff00af97000
- 0xfffffff0093d3e54: ldr x0, [x8, #0x878]
+ 0xfffffff0093ce50c: add x8, x8, #0x778
+ 0xfffffff0093ce510: b 0xfffffff0093ce52c
+ 0xfffffff0093ce514: mov w8, #0x16a0
+ 0xfffffff0093ce518: add x8, x19, x8
+ 0xfffffff0093ce51c: ldrb w8, [x8]
+ 0xfffffff0093ce520: tbz w8, #0x0, 0xfffffff0093ce538
+ 0xfffffff0093ce524: mov w8, #0x16a8
+ 0xfffffff0093ce528: add x8, x19, x8
+ 0xfffffff0093ce52c: ldr x0, [x8]
  0xfffffff0093d3e74: bl 0xfffffff0093dce08
- 0xfffffff0093d3e78: cbnz w0, 0xfffffff0093d3fc4
+ 0xfffffff0093ce550: cbnz w0, 0xfffffff0093ce6bc
  0xfffffff0093d3e84: adrp x8, 0xfffffff00af97000
- 0xfffffff0093d3e88: ldr x0, [x8, #0x878]
+ 0xfffffff0093ce560: add x8, x8, #0x778
+ 0xfffffff0093ce564: b 0xfffffff0093ce580
+ 0xfffffff0093ce568: mov w8, #0x16a0
+ 0xfffffff0093ce56c: add x8, x19, x8
+ 0xfffffff0093ce570: ldrb w8, [x8]
+ 0xfffffff0093ce574: tbz w8, #0x0, 0xfffffff0093ce588
+ 0xfffffff0093ce578: mov w8, #0x16a8
+ 0xfffffff0093ce57c: add x8, x19, x8
+ 0xfffffff0093ce580: ldr x0, [x8]
  ... (24 changed ops total, truncated)
```
##### `0xfffffff0093d59c0` → `0xfffffff0093d00b8` (498 → 498 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffff0093d5a4c: lsr x13, x9, #14
- 0xfffffff0093d5a50: add x10, x8, #0x8e8
+ 0xfffffff0093d0148: add x10, x8, #0x8f8
  0xfffffff0093d5a58: stp x9, x10, [x29, #-0x90]
- 0xfffffff0093d5a5c: add x9, x8, #0x8c8
- 0xfffffff0093d5a60: add x8, x8, #0x8d8
+ 0xfffffff0093d0154: add x9, x8, #0x8d8
+ 0xfffffff0093d0158: add x8, x8, #0x8e8
  0xfffffff0093d5a64: stp x8, x9, [x29, #-0xa0]
- 0xfffffff0093d5a68: mov w8, #0x1908
+ 0xfffffff0093d0160: mov w8, #0x1918
  0xfffffff0093d5a70: add x23, x21, #0x20
- 0xfffffff0093d5a74: mov w8, #0x1928
+ 0xfffffff0093d016c: mov w8, #0x1938
  0xfffffff0093d5a7c: add x28, x21, #0x30
- 0xfffffff0093d5a80: mov w8, #0x1890
+ 0xfffffff0093d0178: mov w8, #0x18a0
  0xfffffff0093d5a84: add x8, x19, x8
- 0xfffffff0093d5a88: mov w9, #0x1848
+ 0xfffffff0093d0180: mov w9, #0x1858
  0xfffffff0093d5a9c: str w9, [sp, #0x94]
- 0xfffffff0093d5aa0: mov w9, #0x1850
+ 0xfffffff0093d0198: mov w9, #0x1860
  0xfffffff0093d5aa8: str x9, [sp, #0x78]
- 0xfffffff0093d5aac: mov w9, #0x1858
+ 0xfffffff0093d01a4: mov w9, #0x1868
  0xfffffff0093d5ab4: str x9, [sp, #0x80]
- 0xfffffff0093d5ab8: mov w9, #0x1810
+ 0xfffffff0093d01b0: mov w9, #0x1820
  0xfffffff0093d5ae4: tst w12, #0x8
- 0xfffffff0093d5ae8: mov w9, #0x1830
+ 0xfffffff0093d01e0: mov w9, #0x1840
+ 0xfffffff0093d01e4: mov w10, #0x1838
+ 0xfffffff0093d01e8: csel x9, x10, x9, eq
+ 0xfffffff0093d01ec: tst w12, #0xc
+ 0xfffffff0093d01f0: mov w10, #0x1830
+ 0xfffffff0093d01f4: csel x9, x10, x9, eq
+ 0xfffffff0093d01f8: tst w12, #0xe
  0xfffffff0093d5af0: csel x9, x10, x9, eq
- 0xfffffff0093d5af4: tst w12, #0xc
- 0xfffffff0093d5af8: mov w10, #0x1820
- 0xfffffff0093d5afc: csel x9, x10, x9, eq
- 0xfffffff0093d5b00: tst w12, #0xe
- 0xfffffff0093d5b04: mov w10, #0x1818
- 0xfffffff0093d5b08: csel x9, x10, x9, eq
  ... (23 changed ops total, truncated)
```
##### `0xfffffff0093d13e0` → `0xfffffff0093cba58` (256 → 272 instrs — refs: '_prepareForPowerDown', 'AppleT8110DART', '(%s) %s::%s: TLIMITs clamped. Client reset required!\n')
```diff
  0xfffffff0093d1418: bl 0xfffffff0093dcd08
- 0xfffffff0093d141c: tbz w0, #0x0, 0xfffffff0093d176c
+ 0xfffffff0093cba94: tbz w0, #0x0, 0xfffffff0093cbe24
  0xfffffff0093d1420: ldrb w8, [x19, #0xc60]
- 0xfffffff0093d1424: tbz w8, #0x0, 0xfffffff0093d1778
+ 0xfffffff0093cba9c: tbz w8, #0x0, 0xfffffff0093cbe30
  0xfffffff0093d1430: ldrb w8, [x19, #0xc67]
- 0xfffffff0093d1434: tbnz w8, #0x0, 0xfffffff0093d1784
+ 0xfffffff0093cbaac: tbnz w8, #0x0, 0xfffffff0093cbe3c
  0xfffffff0093d145c: bl 0xfffffff0093dce08
- 0xfffffff0093d1460: cbnz w0, 0xfffffff0093d17cc
+ 0xfffffff0093cbad8: cbnz w0, 0xfffffff0093cbe84
  0xfffffff0093d1504: cmp x24, #0x4
- 0xfffffff0093d1508: b.hs 0xfffffff0093d173c
+ 0xfffffff0093cbb80: b.hs 0xfffffff0093cbdf4
  0xfffffff0093d1530: cmp x24, #0x2
- 0xfffffff0093d1534: b.hs 0xfffffff0093d1730
+ 0xfffffff0093cbbac: b.hs 0xfffffff0093cbde8
  0xfffffff0093d156c: b 0xfffffff0093d1588
- 0xfffffff0093d1570: cbnz x24, 0xfffffff0093d1748
+ 0xfffffff0093cbbe8: cbnz x24, 0xfffffff0093cbe00
  0xfffffff0093d1654: mov w9, #0xd46
- 0xfffffff0093d1658: b 0xfffffff0093d17d4
+ 0xfffffff0093cbcd0: b 0xfffffff0093cbe8c
  0xfffffff0093d1660: cmp w21, w8
- 0xfffffff0093d1664: b.hs 0xfffffff0093d179c
+ 0xfffffff0093cbcdc: b.hs 0xfffffff0093cbe54
  0xfffffff0093d1668: ldrb w8, [x19, #0xc69]
- 0xfffffff0093d166c: tbnz w8, #0x0, 0xfffffff0093d16fc
+ 0xfffffff0093cbce4: tbnz w8, #0x0, 0xfffffff0093cbdb4
  0xfffffff0093d1678: adrp x8, 0xfffffff00af97000
- 0xfffffff0093d167c: ldr x0, [x8, #0x878]
+ 0xfffffff0093cbcf4: add x8, x8, #0x778
+ 0xfffffff0093cbcf8: b 0xfffffff0093cbd14
+ 0xfffffff0093cbcfc: mov w8, #0x16a0
+ 0xfffffff0093cbd00: add x8, x19, x8
+ 0xfffffff0093cbd04: ldrb w8, [x8]
+ 0xfffffff0093cbd08: tbz w8, #0x0, 0xfffffff0093cbd1c
+ 0xfffffff0093cbd0c: mov w8, #0x16a8
+ 0xfffffff0093cbd10: add x8, x19, x8
+ 0xfffffff0093cbd14: ldr x0, [x8]
  ... (19 changed ops total, truncated)
```
##### `0xfffffff0093cce58` → `0xfffffff0093c72e8` (662 → 664 instrs — refs: 'start', 'AppleT8110DART', '(%s) %s::%s: Full state capture log option ignored -- requir')
```diff
  0xfffffff0093ccef0: blraa x8, x17
- 0xfffffff0093ccef4: tbz w0, #0x0, 0xfffffff0093cd840
+ 0xfffffff0093c7384: tbz w0, #0x0, 0xfffffff0093c7cd8
  0xfffffff0093ccf84: str x0, [x19, #0xc28]
- 0xfffffff0093ccf88: cbz x0, 0xfffffff0093cd84c
+ 0xfffffff0093c7418: cbz x0, 0xfffffff0093c7ce4
  0xfffffff0093ccfd4: bl 0xfffffff0093dccb8
- 0xfffffff0093ccfd8: cbz x0, 0xfffffff0093cd858
+ 0xfffffff0093c7468: cbz x0, 0xfffffff0093c7cf0
  0xfffffff0093ccffc: cmp w0, #0x4
- 0xfffffff0093cd000: b.ne 0xfffffff0093cd864
+ 0xfffffff0093c7490: b.ne 0xfffffff0093c7cfc
  0xfffffff0093cd074: bl 0xfffffff0093dccb8
- 0xfffffff0093cd078: cbz x0, 0xfffffff0093cd870
+ 0xfffffff0093c7508: cbz x0, 0xfffffff0093c7d08
  0xfffffff0093cd0a8: ccmp w9, #0x0, #0x0, ls
- 0xfffffff0093cd0ac: b.ne 0xfffffff0093cd87c
+ 0xfffffff0093c753c: b.ne 0xfffffff0093c7d14
  0xfffffff0093cd144: cmp w16, w14
- 0xfffffff0093cd148: b.ne 0xfffffff0093cd800
- 0xfffffff0093cd14c: ldr w16, [x19, #0x17b0]
+ 0xfffffff0093c75d8: b.ne 0xfffffff0093c7c98
+ 0xfffffff0093c75dc: ldr w16, [x19, #0x17c0]
  0xfffffff0093cd150: cmp w16, #0x2
- 0xfffffff0093cd154: b.hs 0xfffffff0093cd7e8
+ 0xfffffff0093c75e4: b.hs 0xfffffff0093c7c80
  0xfffffff0093cd158: add w3, w16, #0x1
- 0xfffffff0093cd15c: str w3, [x19, #0x17b0]
+ 0xfffffff0093c75ec: str w3, [x19, #0x17c0]
  0xfffffff0093cd18c: cmp w16, w1
- 0xfffffff0093cd190: b.ne 0xfffffff0093cd800
- 0xfffffff0093cd194: ldr w16, [x19, #0x16a4]
+ 0xfffffff0093c7620: b.ne 0xfffffff0093c7c98
+ 0xfffffff0093c7624: ldr w16, [x19, #0x16b0]
  0xfffffff0093cd198: cmp w16, #0x4
- 0xfffffff0093cd19c: b.hs 0xfffffff0093cd7d0
+ 0xfffffff0093c762c: b.hs 0xfffffff0093c7c68
  0xfffffff0093cd1a0: add w3, w16, #0x1
- 0xfffffff0093cd1a4: str w3, [x19, #0x16a4]
+ 0xfffffff0093c7634: str w3, [x19, #0x16b0]
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0093cd8b0` → `0xfffffff0093c7d48` (1094 → 1094 instrs — refs: 'sids', 'bypass', 'bypass-address')
```diff
  0xfffffff0093ce018: cbz x0, 0xfffffff0093ce024
- 0xfffffff0093ce01c: ldr w8, [x19, #0x16a4]
+ 0xfffffff0093c84b4: ldr w8, [x19, #0x16b0]
  0xfffffff0093ce100: ldr w8, [x19, #0x14d8]
- 0xfffffff0093ce104: ldr w9, [x19, #0x16a4]
+ 0xfffffff0093c859c: ldr w9, [x19, #0x16b0]
  0xfffffff0093ce108: add w8, w9, w8
- 0xfffffff0093ce10c: ldr w9, [x19, #0x1728]
- 0xfffffff0093ce110: ldr w10, [x19, #0x17b0]
+ 0xfffffff0093c85a4: ldr w9, [x19, #0x1738]
+ 0xfffffff0093c85a8: ldr w10, [x19, #0x17c0]
  0xfffffff0093ce118: add w8, w8, w9
- 0xfffffff0093ce11c: ldr w9, [x19, #0x17b4]
- 0xfffffff0093ce120: ldr w10, [x19, #0x17b8]
+ 0xfffffff0093c85b4: ldr w9, [x19, #0x17c4]
+ 0xfffffff0093c85b8: ldr w10, [x19, #0x17c8]
  0xfffffff0093ce570: bl 0xfffffff0093dcd68
- 0xfffffff0093ce574: str x0, [x19, #0x17f0]
+ 0xfffffff0093c8a0c: str x0, [x19, #0x1800]
  0xfffffff0093ce584: bl 0xfffffff0093dcd68
- 0xfffffff0093ce588: str x0, [x19, #0x17f8]
+ 0xfffffff0093c8a20: str x0, [x19, #0x1808]
  0xfffffff0093ce598: bl 0xfffffff0093dcd68
- 0xfffffff0093ce59c: str x0, [x19, #0x1800]
+ 0xfffffff0093c8a34: str x0, [x19, #0x1810]
  0xfffffff0093ce5ac: bl 0xfffffff0093dcd68
- 0xfffffff0093ce5b0: str x0, [x19, #0x1808]
+ 0xfffffff0093c8a48: str x0, [x19, #0x1818]
  0xfffffff0093ce5c0: bl 0xfffffff0093dcd68
- 0xfffffff0093ce5c4: str x0, [x19, #0x1810]
+ 0xfffffff0093c8a5c: str x0, [x19, #0x1820]
  0xfffffff0093ce5d4: bl 0xfffffff0093dcd68
- 0xfffffff0093ce5d8: str x0, [x19, #0x1818]
+ 0xfffffff0093c8a70: str x0, [x19, #0x1828]
  0xfffffff0093ce5e8: bl 0xfffffff0093dcd68
- 0xfffffff0093ce5ec: str x0, [x19, #0x1820]
+ 0xfffffff0093c8a84: str x0, [x19, #0x1830]
  0xfffffff0093ce5fc: bl 0xfffffff0093dcd68
- 0xfffffff0093ce600: str x0, [x19, #0x1828]
+ 0xfffffff0093c8a98: str x0, [x19, #0x1838]
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0093d4e5c` → `0xfffffff0093cf554` (416 → 416 instrs — refs: 'SMMU', 'DART', ' after shutdown')
```diff
  0xfffffff0093d5008: mov w9, #0x4000
- 0xfffffff0093d500c: mov w10, #0x1890
+ 0xfffffff0093cf704: mov w10, #0x18a0
  0xfffffff0093d5040: mov w9, #0x1
- 0xfffffff0093d5044: mov w10, #0x1818
+ 0xfffffff0093cf73c: mov w10, #0x1828
  0xfffffff0093d5064: mov w9, #0x2
- 0xfffffff0093d5068: mov w10, #0x1820
+ 0xfffffff0093cf760: mov w10, #0x1830
  0xfffffff0093d5088: mov w9, #0x4
- 0xfffffff0093d508c: mov w10, #0x1828
+ 0xfffffff0093cf784: mov w10, #0x1838
  0xfffffff0093d50ac: mov w8, #0x1
- 0xfffffff0093d50b0: mov w10, #0x1830
+ 0xfffffff0093cf7a8: mov w10, #0x1840
  0xfffffff0093d5194: mov w8, #0x1
- 0xfffffff0093d5198: mov w10, #0x1838
+ 0xfffffff0093cf890: mov w10, #0x1848
  0xfffffff0093d51b4: ldrsw x16, [x17, x16, lsl #2]
- 0xfffffff0093d51b8: adr x17, 0xfffffff0093d51b8
+ 0xfffffff0093cf8b0: adr x17, 0xfffffff0093cf8b0
  0xfffffff0093d51c8: mov w9, #0x20
- 0xfffffff0093d51cc: mov w10, #0x1840
+ 0xfffffff0093cf8c4: mov w10, #0x1850
  0xfffffff0093d51e0: mov w9, #0x2000
- 0xfffffff0093d51e4: mov w10, #0x1888
+ 0xfffffff0093cf8dc: mov w10, #0x1898
  0xfffffff0093d51f8: mov w9, #0x800
- 0xfffffff0093d51fc: mov w10, #0x1878
+ 0xfffffff0093cf8f4: mov w10, #0x1888
  0xfffffff0093d5224: mov w9, #0x100000
- 0xfffffff0093d5228: mov w10, #0x18a8
+ 0xfffffff0093cf920: mov w10, #0x18b8
  0xfffffff0093d523c: mov w9, #0x1000
- 0xfffffff0093d5240: mov w10, #0x1880
+ 0xfffffff0093cf938: mov w10, #0x1890
  0xfffffff0093d5258: mov w9, #0x400
- 0xfffffff0093d525c: mov w10, #0x1870
+ 0xfffffff0093cf954: mov w10, #0x1880
  0xfffffff0093d5274: mov w9, #0x80
- 0xfffffff0093d5278: mov w10, #0x1858
+ 0xfffffff0093cf970: mov w10, #0x1868
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0093db25c` → `0xfffffff0093d5954` (7 → 15 instrs)
```diff
  0xfffffff0093db268: adrp x8, 0xfffffff00af97000
- 0xfffffff0093db26c: ldr x0, [x8, #0x878]
+ 0xfffffff0093d5964: add x8, x8, #0x778
+ 0xfffffff0093d5968: b 0xfffffff0093d5984
+ 0xfffffff0093d596c: mov w8, #0x16a0
+ 0xfffffff0093d5970: add x8, x0, x8
+ 0xfffffff0093d5974: ldrb w8, [x8]
+ 0xfffffff0093d5978: tbz w8, #0x0, 0xfffffff0093d598c
+ 0xfffffff0093d597c: mov w8, #0x16a8
+ 0xfffffff0093d5980: add x8, x0, x8
+ 0xfffffff0093d5984: ldr x0, [x8]
```
##### `0xfffffff0093db278` → `0xfffffff0093d5990` (7 → 15 instrs)
```diff
  0xfffffff0093db284: adrp x8, 0xfffffff00af97000
- 0xfffffff0093db288: ldr x0, [x8, #0x878]
+ 0xfffffff0093d59a0: add x8, x8, #0x778
+ 0xfffffff0093d59a4: b 0xfffffff0093d59c0
+ 0xfffffff0093d59a8: mov w8, #0x16a0
+ 0xfffffff0093d59ac: add x8, x0, x8
+ 0xfffffff0093d59b0: ldrb w8, [x8]
+ 0xfffffff0093d59b4: tbz w8, #0x0, 0xfffffff0093d59c8
+ 0xfffffff0093d59b8: mov w8, #0x16a8
+ 0xfffffff0093d59bc: add x8, x0, x8
+ 0xfffffff0093d59c0: ldr x0, [x8]
```
##### `0xfffffff0093da8b8` → `0xfffffff0093d4fb0` (230 → 230 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed', '/AppleT8110DART.cpp')
```diff
  0xfffffff0093da8c8: add x29, sp, #0x20
- 0xfffffff0093da8cc: mov w8, #0x1730
+ 0xfffffff0093d4fc4: mov w8, #0x1740
  0xfffffff0093da974: mov w14, #0x70
- 0xfffffff0093da978: ldr w16, [x0, #0x1728]
+ 0xfffffff0093d5070: ldr w16, [x0, #0x1738]
  0xfffffff0093da9d8: mov x3, x9
- 0xfffffff0093da9dc: ldr w16, [x0, #0x1728]
+ 0xfffffff0093d50d4: ldr w16, [x0, #0x1738]
  0xfffffff0093daa38: mov x3, x9
- 0xfffffff0093daa3c: ldr w16, [x0, #0x1728]
+ 0xfffffff0093d5134: ldr w16, [x0, #0x1738]
  0xfffffff0093daa98: mov x3, x9
- 0xfffffff0093daa9c: ldr w16, [x0, #0x1728]
+ 0xfffffff0093d5194: ldr w16, [x0, #0x1738]
  0xfffffff0093daaf8: mov x3, x9
- 0xfffffff0093daafc: ldr w16, [x0, #0x1728]
+ 0xfffffff0093d51f4: ldr w16, [x0, #0x1738]
  0xfffffff0093dab64: orr x4, x15, x14, lsl #4
- 0xfffffff0093dab68: ldr w16, [x0, #0x1728]
+ 0xfffffff0093d5260: ldr w16, [x0, #0x1738]
```
##### `0xfffffff0093d0efc` → `0xfffffff0093cb394` (132 → 132 instrs — refs: 'clock-protection-slice-index', 'dart-ungang-shared-ps', '/AppleT8110DART.cpp')
```diff
  0xfffffff0093d0f18: movi.2d v0, #0000000000000000
+ 0xfffffff0093cb3b4: str q0, [x0, #0x17f0]
  0xfffffff0093d0f20: str q0, [x0, #0x17d0]
- 0xfffffff0093d0f24: str q0, [x0, #0x17c0]
  0xfffffff0093d0f34: mov x19, x0
- 0xfffffff0093d0f38: ldr w8, [x0, #0x17b0]
+ 0xfffffff0093cb3d0: ldr w8, [x0, #0x17c0]
  0xfffffff0093d0fac: ldr w9, [x19, #0x14d8]
- 0xfffffff0093d0fb0: ldr w10, [x19, #0x17b0]
+ 0xfffffff0093cb448: ldr w10, [x19, #0x17c0]
  0xfffffff0093d0fdc: blraa x8, x16
- 0xfffffff0093d0fe0: ldr w14, [x19, #0x17b0]
+ 0xfffffff0093cb478: ldr w14, [x19, #0x17c0]
  0xfffffff0093d105c: b.ne 0xfffffff0093d1028
- 0xfffffff0093d1060: ldr w14, [x19, #0x17b0]
+ 0xfffffff0093cb4f8: ldr w14, [x19, #0x17c0]
```
##### `0xfffffff0093d733c` → `0xfffffff0093d1a34` (51 → 51 instrs)
```diff
  0xfffffff0093d7378: b.lo 0xfffffff0093d7360
- 0xfffffff0093d737c: ldr w8, [x19, #0x16a4]
+ 0xfffffff0093d1a74: ldr w8, [x19, #0x16b0]
  0xfffffff0093d7384: mov x20, #0x0
- 0xfffffff0093d7388: mov w9, #0x16a8
+ 0xfffffff0093d1a80: mov w9, #0x16b8
  0xfffffff0093d73b8: str w0, [x22]
- 0xfffffff0093d73bc: ldr w8, [x19, #0x16a4]
+ 0xfffffff0093d1ab4: ldr w8, [x19, #0x16b0]
  0xfffffff0093d73c8: b.lo 0xfffffff0093d7390
- 0xfffffff0093d73cc: ldr w8, [x19, #0x1728]
+ 0xfffffff0093d1ac4: ldr w8, [x19, #0x1738]
  0xfffffff0093d73e4: add w20, w20, #0x1
- 0xfffffff0093d73e8: ldr w8, [x19, #0x1728]
+ 0xfffffff0093d1ae0: ldr w8, [x19, #0x1738]
```
##### `0xfffffff0093d7b48` → `0xfffffff0093d2240` (178 → 178 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed', '/AppleT8110DART.cpp')
```diff
  0xfffffff0093d7b88: stp q0, q0, [sp, #0x20]
- 0xfffffff0093d7b8c: ldr w8, [x0, #0x16a4]
+ 0xfffffff0093d2284: ldr w8, [x0, #0x16b0]
  0xfffffff0093d7b94: mov x9, #0x0
- 0xfffffff0093d7b98: mov w10, #0x16a8
+ 0xfffffff0093d2290: mov w10, #0x16b8
  0xfffffff0093d7be8: mov x20, #0x0
- 0xfffffff0093d7bec: mov w8, #0x16a8
+ 0xfffffff0093d22e4: mov w8, #0x16b8
  0xfffffff0093d7c14: cbnz w0, 0xfffffff0093d7df8
- 0xfffffff0093d7c18: ldr w8, [x19, #0x16a4]
+ 0xfffffff0093d2310: ldr w8, [x19, #0x16b0]
  0xfffffff0093d7d50: str x8, [x9, #0x8]
- 0xfffffff0093d7d54: ldr w8, [x19, #0x16a4]
+ 0xfffffff0093d244c: ldr w8, [x19, #0x16b0]
```
##### `0xfffffff0093d27ac` → `0xfffffff0093cce64` (159 → 159 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff0093d28c4: b.lo 0xfffffff0093d28ac
- 0xfffffff0093d28c8: ldr w8, [x19, #0x16a4]
+ 0xfffffff0093ccf80: ldr w8, [x19, #0x16b0]
  0xfffffff0093d28e0: add w20, w20, #0x1
- 0xfffffff0093d28e4: ldr w8, [x19, #0x16a4]
+ 0xfffffff0093ccf9c: ldr w8, [x19, #0x16b0]
  0xfffffff0093d28ec: b.lo 0xfffffff0093d28d4
- 0xfffffff0093d28f0: ldr w8, [x19, #0x1728]
+ 0xfffffff0093ccfa8: ldr w8, [x19, #0x1738]
  0xfffffff0093d2908: add w20, w20, #0x1
- 0xfffffff0093d290c: ldr w8, [x19, #0x1728]
+ 0xfffffff0093ccfc4: ldr w8, [x19, #0x1738]
```
##### `0xfffffff0093d0518` → `0xfffffff0093ca9b0` (633 → 633 instrs — refs: 'dual-vc-llt-workaround-%d', 'filter-data-instance-%d', 'dapf-instance-%d')
```diff
  0xfffffff0093d058c: mov x8, #0x0
- 0xfffffff0093d0590: mov w9, #0x1730
+ 0xfffffff0093caa28: mov w9, #0x1740
  0xfffffff0093d0628: mov x21, x0
- 0xfffffff0093d062c: ldr w8, [x19, #0x1728]
+ 0xfffffff0093caac4: ldr w8, [x19, #0x1738]
  0xfffffff0093d085c: bl 0xfffffff0093dcd68
- 0xfffffff0093d0860: mov w8, #0x1730
+ 0xfffffff0093cacf8: mov w8, #0x1740
```
##### `0xfffffff0093db294` → `0xfffffff0093d59cc` (144 → 144 instrs — refs: 'still', 'not', '_gapfAssertState')
```diff
  0xfffffff0093db2c8: mov x19, x0
- 0xfffffff0093db2cc: ldr w8, [x0, #0x17b0]
+ 0xfffffff0093d5a04: ldr w8, [x0, #0x17c0]
  0xfffffff0093db2ec: add x25, x19, x9
- 0xfffffff0093db2f0: mov w9, #0x17c0
+ 0xfffffff0093d5a28: mov w9, #0x17d0
  0xfffffff0093db42c: b.lo 0xfffffff0093db33c
- 0xfffffff0093db430: ldr w8, [x19, #0x17b0]
+ 0xfffffff0093d5b68: ldr w8, [x19, #0x17c0]
```
##### `0xfffffff0093d0314` → `0xfffffff0093ca7ac` (16 → 16 instrs)
```diff
  0xfffffff0093d0314: bti c
- 0xfffffff0093d0318: mov w8, #0x16a8
+ 0xfffffff0093ca7b0: mov w8, #0x16b8
  0xfffffff0093d0330: stp q0, q0, [x8]
- 0xfffffff0093d0334: ldr w8, [x0, #0x16a4]
+ 0xfffffff0093ca7cc: ldr w8, [x0, #0x16b0]
```
##### `0xfffffff0093d0388` → `0xfffffff0093ca820` (100 → 100 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff0093d03c8: mov x8, #0x0
- 0xfffffff0093d03cc: mov w9, #0x16a8
+ 0xfffffff0093ca864: mov w9, #0x16b8
  0xfffffff0093d0408: bl 0xfffffff0093dcd68
- 0xfffffff0093d040c: mov w8, #0x16a8
+ 0xfffffff0093ca8a4: mov w8, #0x16b8
```
##### `0xfffffff0093d61b0` → `0xfffffff0093d08a8` (143 → 143 instrs)
```diff
  0xfffffff0093d6384: str xzr, [x19, #0x68]
- 0xfffffff0093d6388: ldr w8, [x22, #0x16a4]
+ 0xfffffff0093d0a80: ldr w8, [x22, #0x16b0]
  0xfffffff0093d6390: mov x9, #0x0
- 0xfffffff0093d6394: mov w10, #0x16a8
+ 0xfffffff0093d0a8c: mov w10, #0x16b8
```
##### `0xfffffff0093d63ec` → `0xfffffff0093d0ae4` (228 → 228 instrs)
```diff
  0xfffffff0093d66d8: str xzr, [x19, #0x68]
- 0xfffffff0093d66dc: ldr w8, [x22, #0x16a4]
+ 0xfffffff0093d0dd4: ldr w8, [x22, #0x16b0]
  0xfffffff0093d66e4: mov x9, #0x0
- 0xfffffff0093d66e8: mov w10, #0x16a8
+ 0xfffffff0093d0de0: mov w10, #0x16b8
```
##### `0xfffffff0093d74c4` → `0xfffffff0093d1bbc` (47 → 47 instrs)
```diff
  0xfffffff0093d7528: b.ne 0xfffffff0093d7560
- 0xfffffff0093d752c: ldr w8, [x19, #0x16a4]
+ 0xfffffff0093d1c24: ldr w8, [x19, #0x16b0]
  0xfffffff0093d7544: add w20, w20, #0x1
- 0xfffffff0093d7548: ldr w8, [x19, #0x16a4]
+ 0xfffffff0093d1c40: ldr w8, [x19, #0x16b0]
```
##### `0xfffffff0093d7e10` → `0xfffffff0093d2508` (2709 → 2709 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff0093d7e68: ldr x23, [x10]
- 0xfffffff0093d7e6c: ldr w10, [x0, #0x16a4]
+ 0xfffffff0093d2564: ldr w10, [x0, #0x16b0]
  0xfffffff0093d7e74: mov x8, #0x0
- 0xfffffff0093d7e78: mov w9, #0x16a8
+ 0xfffffff0093d2570: mov w9, #0x16b8
```
##### `0xfffffff0093dbff8` → `0xfffffff0093d6730` (19 → 19 instrs)
```diff
  0xfffffff0093dbff8: bti c
- 0xfffffff0093dbffc: ldr w10, [x0, #0x16a4]
+ 0xfffffff0093d6734: ldr w10, [x0, #0x16b0]
  0xfffffff0093dc004: mov x8, #0x0
- 0xfffffff0093dc008: mov w9, #0x16a8
+ 0xfffffff0093d6740: mov w9, #0x16b8
```
##### `0xfffffff0093ccb90` → `0xfffffff0093c7020` (19 → 19 instrs — refs: 'AppleT8110DART')
```diff
  0xfffffff0093ccbac: ldr x2, [x2, #0x718]
- 0xfffffff0093ccbb0: mov w3, #0x1968
+ 0xfffffff0093c7040: mov w3, #0x1978
```
##### `0xfffffff0093ccc64` → `0xfffffff0093c70f4` (18 → 18 instrs)
```diff
  0xfffffff0093ccc88: mov x1, x19
- 0xfffffff0093ccc8c: mov w2, #0x1968
+ 0xfffffff0093c711c: mov w2, #0x1978
```
##### `0xfffffff0093cccd4` → `0xfffffff0093c7164` (19 → 19 instrs — refs: 'AppleT8110DART')
```diff
  0xfffffff0093cccf0: ldr x2, [x2, #0x718]
- 0xfffffff0093cccf4: mov w3, #0x1968
+ 0xfffffff0093c7184: mov w3, #0x1978
```
##### `0xfffffff0093ccd20` → `0xfffffff0093c71b0` (27 → 27 instrs)
```diff
  0xfffffff0093ccd38: add x0, x0, #0xeb0
- 0xfffffff0093ccd3c: mov w1, #0x1968
+ 0xfffffff0093c71cc: mov w1, #0x1978
```
##### `0xfffffff0093d110c` → `0xfffffff0093cb5a4` (77 → 77 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff0093d1158: bl 0xfffffff0093dcd68
- 0xfffffff0093d115c: mov w8, #0x17c0
+ 0xfffffff0093cb5f4: mov w8, #0x17d0
```
##### `0xfffffff0093d1850` → `0xfffffff0093cbf08` (53 → 53 instrs)
```diff
  0xfffffff0093d18a8: mov w10, #0x100
- 0xfffffff0093d18ac: ldr w11, [x19, #0x16a4]
+ 0xfffffff0093cbf64: ldr w11, [x19, #0x16b0]
```
##### `0xfffffff0093d79a4` → `0xfffffff0093d209c` (105 → 105 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed', '/AppleT8110DART.cpp')
```diff
  0xfffffff0093d79c8: add x29, sp, #0x70
- 0xfffffff0093d79cc: mov w8, #0x16a8
+ 0xfffffff0093d20c4: mov w8, #0x16b8
```
##### `0xfffffff0093da864` → `0xfffffff0093d4f5c` (21 → 21 instrs)
```diff
  0xfffffff0093da874: add x29, sp, #0x10
- 0xfffffff0093da878: mov w8, #0x16a8
+ 0xfffffff0093d4f70: mov w8, #0x16b8
```
##### `0xfffffff0093dafa4` → `0xfffffff0093d569c` (124 → 124 instrs — refs: '_smmuInitializeStateCapture', 'AppleT8110DART', '(%s) %s::%s: SMMU state capture %p\n')
```diff
  0xfffffff0093dafc8: mov x19, x0
- 0xfffffff0093dafcc: mov w8, #0x16a8
+ 0xfffffff0093d56c4: mov w8, #0x16b8
```
##### `0xfffffff0093db194` → `0xfffffff0093d588c` (50 → 50 instrs — refs: '_apfInitializeStateCapture', 'AppleT8110DART', '(%s) %s::%s: APF state capture %p\n')
```diff
  0xfffffff0093db1b8: mov x19, x0
- 0xfffffff0093db1bc: mov w8, #0x1730
+ 0xfffffff0093d58b4: mov w8, #0x1740
```
##### `0xfffffff0093dc3c4` → `0xfffffff0093d6afc` (21 → 21 instrs — refs: 'AppleT8110DART')
```diff
  0xfffffff0093dc3e8: ldr x2, [x2, #0x718]
- 0xfffffff0093dc3ec: mov w3, #0x1968
+ 0xfffffff0093d6b24: mov w3, #0x1978
```
</details>

#### Added Functions (1)

| New VA | Instrs | Referenced Strings |
| :--- | ---: | :--- |
| `0xfffffff0093cb6d8` | `120` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |

## `com.apple.driver.IODARTFamily` — ✅ UNCHANGED

- **Fileset VM**: `0xfffffff007828790` → `0xfffffff0078242e0`
- **Semantic Strings**: `227` → `227` (+0 / -0)

_Identical across strings, sections, and slide-normalized functions._
