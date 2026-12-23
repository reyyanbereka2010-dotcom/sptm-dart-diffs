# DART High-Level Diff: 27.2 beta 4 (24B5110a) → 27.2 RC (24B115)

## Kext Overview

| Kext | Status | Functions (Old → New) | Changed / Added / Removed | Strings (+/-) |
| :--- | :--- | :---: | :---: | :---: |
| `com.apple.driver.AppleT8110DART` | `changed` | `171 → 172` | `33 / +1 / -0` | `+1 / -1` |
| `com.apple.driver.AudioSharedDARTMapperProxy` | `changed` | `158 → 158` | `1 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.IODARTFamily` | `unchanged` | `398 → 398` | `0 / +0 / -0` | `+0 / -0` |

## `com.apple.driver.AppleT8110DART` — 🔄 CHANGED

- **Fileset VM**: `0xfffffff0077a3cc0` → `0xfffffff00779f7a0`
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
| `0xfffffff0097cb1f4` | `0xfffffff0097c18cc` | `125 → 141` | `24` | `/AppleT8110DART.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff0097ccdc0` | `0xfffffff0097c34d8` | `498 → 498` | `23` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `unknown`, +1 more |
| `0xfffffff0097c87e0` | `0xfffffff0097bee78` | `256 → 272` | `19` | `_prepareForPowerDown`, `AppleT8110DART`, `(%s) %s::%s: TLIMITs clamped. Client reset required!\n`, `/AppleT8110DART.h`, +4 more |
| `0xfffffff0097c4258` | `0xfffffff0097ba708` | `662 → 664` | `14` | `start`, `AppleT8110DART`, `(%s) %s::%s: Full state capture log option ignored -- requires l…`, `dart-id`, +8 more |
| `0xfffffff0097c4cb0` | `0xfffffff0097bb168` | `1094 → 1094` | `14` | `sids`, `bypass`, `bypass-address`, `pio-granularity`, +53 more |
| `0xfffffff0097cc25c` | `0xfffffff0097c2974` | `416 → 416` | `14` | `SMMU`, `DART`, ` after shutdown`, `_fatalException`, +28 more |
| `0xfffffff0097d265c` | `0xfffffff0097c8d74` | `7 → 15` | `9` | — |
| `0xfffffff0097d2678` | `0xfffffff0097c8db0` | `7 → 15` | `9` | — |
| `0xfffffff0097d1cb8` | `0xfffffff0097c83d0` | `230 → 230` | `7` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleT8110DART.cpp` |
| `0xfffffff0097c82fc` | `0xfffffff0097be7b4` | `132 → 132` | `6` | `clock-protection-slice-index`, `dart-ungang-shared-ps`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff0097ce73c` | `0xfffffff0097c4e54` | `51 → 51` | `5` | — |
| `0xfffffff0097cef48` | `0xfffffff0097c5660` | `178 → 178` | `5` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleT8110DART.cpp` |
| `0xfffffff0097c9bac` | `0xfffffff0097c0284` | `159 → 159` | `4` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff0097c7918` | `0xfffffff0097bddd0` | `633 → 633` | `3` | `dual-vc-llt-workaround-%d`, `filter-data-instance-%d`, `dapf-instance-%d`, `allow-dram-apf-slices-%d`, +7 more |
| `0xfffffff0097d2694` | `0xfffffff0097c8dec` | `144 → 144` | `3` | `still`, `not`, `_gapfAssertState`, `AppleT8110DART`, +5 more |
| `0xfffffff0097c7714` | `0xfffffff0097bdbcc` | `16 → 16` | `2` | — |
| `0xfffffff0097c7788` | `0xfffffff0097bdc40` | `100 → 100` | `2` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff0097cd5b0` | `0xfffffff0097c3cc8` | `143 → 143` | `2` | — |
| `0xfffffff0097cd7ec` | `0xfffffff0097c3f04` | `228 → 228` | `2` | — |
| `0xfffffff0097ce8c4` | `0xfffffff0097c4fdc` | `47 → 47` | `2` | — |
| `0xfffffff0097cf210` | `0xfffffff0097c5928` | `2709 → 2709` | `2` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff0097d33f8` | `0xfffffff0097c9b50` | `19 → 19` | `2` | — |
| `0xfffffff0097c3f90` | `0xfffffff0097ba440` | `19 → 19` | `1` | `AppleT8110DART` |
| `0xfffffff0097c4064` | `0xfffffff0097ba514` | `18 → 18` | `1` | — |
| `0xfffffff0097c40d4` | `0xfffffff0097ba584` | `19 → 19` | `1` | `AppleT8110DART` |
| `0xfffffff0097c4120` | `0xfffffff0097ba5d0` | `27 → 27` | `1` | — |
| `0xfffffff0097c850c` | `0xfffffff0097be9c4` | `77 → 77` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff0097c8c50` | `0xfffffff0097bf328` | `53 → 53` | `1` | — |
| `0xfffffff0097ceda4` | `0xfffffff0097c54bc` | `105 → 105` | `1` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleT8110DART.cpp` |
| `0xfffffff0097d1c64` | `0xfffffff0097c837c` | `21 → 21` | `1` | — |
| `0xfffffff0097d23a4` | `0xfffffff0097c8abc` | `124 → 124` | `1` | `_smmuInitializeStateCapture`, `AppleT8110DART`, `(%s) %s::%s: SMMU state capture %p\n`, `/AppleT8110DART.cpp`, +1 more |
| `0xfffffff0097d2594` | `0xfffffff0097c8cac` | `50 → 50` | `1` | `_apfInitializeStateCapture`, `AppleT8110DART`, `(%s) %s::%s: APF state capture %p\n` |
| `0xfffffff0097d37c4` | `0xfffffff0097c9f1c` | `21 → 21` | `1` | `AppleT8110DART` |

<details>
<summary><i>View normalized instruction diffs (top 33 of 33)</i></summary>

##### `0xfffffff0097cb1f4` → `0xfffffff0097c18cc` (125 → 141 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: VERIFY failed', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff0097cb218: ldrb w8, [x0, #0xc60]
- 0xfffffff0097cb21c: tbz w8, #0x0, 0xfffffff0097cb3a0
+ 0xfffffff0097c18f4: tbz w8, #0x0, 0xfffffff0097c1ab8
  0xfffffff0097cb224: bl 0xfffffff0097d4108
- 0xfffffff0097cb228: tbz w0, #0x0, 0xfffffff0097cb3ac
+ 0xfffffff0097c1900: tbz w0, #0x0, 0xfffffff0097c1ac4
  0xfffffff0097cb22c: ldrb w8, [x19, #0xc66]
- 0xfffffff0097cb230: tbz w8, #0x0, 0xfffffff0097cb3b8
+ 0xfffffff0097c1908: tbz w8, #0x0, 0xfffffff0097c1ad0
  0xfffffff0097cb240: ldrb w8, [x19, #0xc64]
- 0xfffffff0097cb244: tbz w8, #0x0, 0xfffffff0097cb35c
+ 0xfffffff0097c191c: tbz w8, #0x0, 0xfffffff0097c1a74
  0xfffffff0097cb248: ldrb w8, [x19, #0xc6d]
- 0xfffffff0097cb24c: tbz w8, #0x0, 0xfffffff0097cb260
+ 0xfffffff0097c1924: tbz w8, #0x0, 0xfffffff0097c1934
  0xfffffff0097cb250: adrp x8, 0xfffffff00b972000
- 0xfffffff0097cb254: ldr x0, [x8, #0xa40]
+ 0xfffffff0097c192c: add x8, x8, #0x960
+ 0xfffffff0097c1930: b 0xfffffff0097c194c
+ 0xfffffff0097c1934: mov w8, #0x16a0
+ 0xfffffff0097c1938: add x8, x19, x8
+ 0xfffffff0097c193c: ldrb w8, [x8]
+ 0xfffffff0097c1940: tbz w8, #0x0, 0xfffffff0097c1958
+ 0xfffffff0097c1944: mov w8, #0x16a8
+ 0xfffffff0097c1948: add x8, x19, x8
+ 0xfffffff0097c194c: ldr x0, [x8]
  0xfffffff0097cb274: bl 0xfffffff0097d4208
- 0xfffffff0097cb278: cbnz w0, 0xfffffff0097cb3c4
+ 0xfffffff0097c1970: cbnz w0, 0xfffffff0097c1adc
  0xfffffff0097cb284: adrp x8, 0xfffffff00b972000
- 0xfffffff0097cb288: ldr x0, [x8, #0xa40]
+ 0xfffffff0097c1980: add x8, x8, #0x960
+ 0xfffffff0097c1984: b 0xfffffff0097c19a0
+ 0xfffffff0097c1988: mov w8, #0x16a0
+ 0xfffffff0097c198c: add x8, x19, x8
+ 0xfffffff0097c1990: ldrb w8, [x8]
+ 0xfffffff0097c1994: tbz w8, #0x0, 0xfffffff0097c19a8
+ 0xfffffff0097c1998: mov w8, #0x16a8
+ 0xfffffff0097c199c: add x8, x19, x8
+ 0xfffffff0097c19a0: ldr x0, [x8]
  ... (24 changed ops total, truncated)
```
##### `0xfffffff0097ccdc0` → `0xfffffff0097c34d8` (498 → 498 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffff0097cce4c: lsr x13, x9, #14
- 0xfffffff0097cce50: add x10, x8, #0x8e8
+ 0xfffffff0097c3568: add x10, x8, #0x8f8
  0xfffffff0097cce58: stp x9, x10, [x29, #-0x90]
- 0xfffffff0097cce5c: add x9, x8, #0x8c8
- 0xfffffff0097cce60: add x8, x8, #0x8d8
+ 0xfffffff0097c3574: add x9, x8, #0x8d8
+ 0xfffffff0097c3578: add x8, x8, #0x8e8
  0xfffffff0097cce64: stp x8, x9, [x29, #-0xa0]
- 0xfffffff0097cce68: mov w8, #0x1908
+ 0xfffffff0097c3580: mov w8, #0x1918
  0xfffffff0097cce70: add x23, x21, #0x20
- 0xfffffff0097cce74: mov w8, #0x1928
+ 0xfffffff0097c358c: mov w8, #0x1938
  0xfffffff0097cce7c: add x28, x21, #0x30
- 0xfffffff0097cce80: mov w8, #0x1890
+ 0xfffffff0097c3598: mov w8, #0x18a0
  0xfffffff0097cce84: add x8, x19, x8
- 0xfffffff0097cce88: mov w9, #0x1848
+ 0xfffffff0097c35a0: mov w9, #0x1858
  0xfffffff0097cce9c: str w9, [sp, #0x94]
- 0xfffffff0097ccea0: mov w9, #0x1850
+ 0xfffffff0097c35b8: mov w9, #0x1860
  0xfffffff0097ccea8: str x9, [sp, #0x78]
- 0xfffffff0097cceac: mov w9, #0x1858
+ 0xfffffff0097c35c4: mov w9, #0x1868
  0xfffffff0097cceb4: str x9, [sp, #0x80]
- 0xfffffff0097cceb8: mov w9, #0x1810
+ 0xfffffff0097c35d0: mov w9, #0x1820
  0xfffffff0097ccee4: tst w12, #0x8
- 0xfffffff0097ccee8: mov w9, #0x1830
+ 0xfffffff0097c3600: mov w9, #0x1840
+ 0xfffffff0097c3604: mov w10, #0x1838
+ 0xfffffff0097c3608: csel x9, x10, x9, eq
+ 0xfffffff0097c360c: tst w12, #0xc
+ 0xfffffff0097c3610: mov w10, #0x1830
+ 0xfffffff0097c3614: csel x9, x10, x9, eq
+ 0xfffffff0097c3618: tst w12, #0xe
  0xfffffff0097ccef0: csel x9, x10, x9, eq
- 0xfffffff0097ccef4: tst w12, #0xc
- 0xfffffff0097ccef8: mov w10, #0x1820
- 0xfffffff0097ccefc: csel x9, x10, x9, eq
- 0xfffffff0097ccf00: tst w12, #0xe
- 0xfffffff0097ccf04: mov w10, #0x1818
- 0xfffffff0097ccf08: csel x9, x10, x9, eq
  ... (23 changed ops total, truncated)
```
##### `0xfffffff0097c87e0` → `0xfffffff0097bee78` (256 → 272 instrs — refs: '_prepareForPowerDown', 'AppleT8110DART', '(%s) %s::%s: TLIMITs clamped. Client reset required!\n')
```diff
  0xfffffff0097c8818: bl 0xfffffff0097d4108
- 0xfffffff0097c881c: tbz w0, #0x0, 0xfffffff0097c8b6c
+ 0xfffffff0097beeb4: tbz w0, #0x0, 0xfffffff0097bf244
  0xfffffff0097c8820: ldrb w8, [x19, #0xc60]
- 0xfffffff0097c8824: tbz w8, #0x0, 0xfffffff0097c8b78
+ 0xfffffff0097beebc: tbz w8, #0x0, 0xfffffff0097bf250
  0xfffffff0097c8830: ldrb w8, [x19, #0xc67]
- 0xfffffff0097c8834: tbnz w8, #0x0, 0xfffffff0097c8b84
+ 0xfffffff0097beecc: tbnz w8, #0x0, 0xfffffff0097bf25c
  0xfffffff0097c885c: bl 0xfffffff0097d4208
- 0xfffffff0097c8860: cbnz w0, 0xfffffff0097c8bcc
+ 0xfffffff0097beef8: cbnz w0, 0xfffffff0097bf2a4
  0xfffffff0097c8904: cmp x24, #0x4
- 0xfffffff0097c8908: b.hs 0xfffffff0097c8b3c
+ 0xfffffff0097befa0: b.hs 0xfffffff0097bf214
  0xfffffff0097c8930: cmp x24, #0x2
- 0xfffffff0097c8934: b.hs 0xfffffff0097c8b30
+ 0xfffffff0097befcc: b.hs 0xfffffff0097bf208
  0xfffffff0097c896c: b 0xfffffff0097c8988
- 0xfffffff0097c8970: cbnz x24, 0xfffffff0097c8b48
+ 0xfffffff0097bf008: cbnz x24, 0xfffffff0097bf220
  0xfffffff0097c8a54: mov w9, #0xd46
- 0xfffffff0097c8a58: b 0xfffffff0097c8bd4
+ 0xfffffff0097bf0f0: b 0xfffffff0097bf2ac
  0xfffffff0097c8a60: cmp w21, w8
- 0xfffffff0097c8a64: b.hs 0xfffffff0097c8b9c
+ 0xfffffff0097bf0fc: b.hs 0xfffffff0097bf274
  0xfffffff0097c8a68: ldrb w8, [x19, #0xc69]
- 0xfffffff0097c8a6c: tbnz w8, #0x0, 0xfffffff0097c8afc
+ 0xfffffff0097bf104: tbnz w8, #0x0, 0xfffffff0097bf1d4
  0xfffffff0097c8a78: adrp x8, 0xfffffff00b972000
- 0xfffffff0097c8a7c: ldr x0, [x8, #0xa40]
+ 0xfffffff0097bf114: add x8, x8, #0x960
+ 0xfffffff0097bf118: b 0xfffffff0097bf134
+ 0xfffffff0097bf11c: mov w8, #0x16a0
+ 0xfffffff0097bf120: add x8, x19, x8
+ 0xfffffff0097bf124: ldrb w8, [x8]
+ 0xfffffff0097bf128: tbz w8, #0x0, 0xfffffff0097bf13c
+ 0xfffffff0097bf12c: mov w8, #0x16a8
+ 0xfffffff0097bf130: add x8, x19, x8
+ 0xfffffff0097bf134: ldr x0, [x8]
  ... (19 changed ops total, truncated)
```
##### `0xfffffff0097c4258` → `0xfffffff0097ba708` (662 → 664 instrs — refs: 'start', 'AppleT8110DART', '(%s) %s::%s: Full state capture log option ignored -- requir')
```diff
  0xfffffff0097c42f0: blraa x8, x17
- 0xfffffff0097c42f4: tbz w0, #0x0, 0xfffffff0097c4c40
+ 0xfffffff0097ba7a4: tbz w0, #0x0, 0xfffffff0097bb0f8
  0xfffffff0097c4384: str x0, [x19, #0xc28]
- 0xfffffff0097c4388: cbz x0, 0xfffffff0097c4c4c
+ 0xfffffff0097ba838: cbz x0, 0xfffffff0097bb104
  0xfffffff0097c43d4: bl 0xfffffff0097d40b8
- 0xfffffff0097c43d8: cbz x0, 0xfffffff0097c4c58
+ 0xfffffff0097ba888: cbz x0, 0xfffffff0097bb110
  0xfffffff0097c43fc: cmp w0, #0x4
- 0xfffffff0097c4400: b.ne 0xfffffff0097c4c64
+ 0xfffffff0097ba8b0: b.ne 0xfffffff0097bb11c
  0xfffffff0097c4474: bl 0xfffffff0097d40b8
- 0xfffffff0097c4478: cbz x0, 0xfffffff0097c4c70
+ 0xfffffff0097ba928: cbz x0, 0xfffffff0097bb128
  0xfffffff0097c44a8: ccmp w9, #0x0, #0x0, ls
- 0xfffffff0097c44ac: b.ne 0xfffffff0097c4c7c
+ 0xfffffff0097ba95c: b.ne 0xfffffff0097bb134
  0xfffffff0097c4544: cmp w16, w14
- 0xfffffff0097c4548: b.ne 0xfffffff0097c4c00
- 0xfffffff0097c454c: ldr w16, [x19, #0x17b0]
+ 0xfffffff0097ba9f8: b.ne 0xfffffff0097bb0b8
+ 0xfffffff0097ba9fc: ldr w16, [x19, #0x17c0]
  0xfffffff0097c4550: cmp w16, #0x2
- 0xfffffff0097c4554: b.hs 0xfffffff0097c4be8
+ 0xfffffff0097baa04: b.hs 0xfffffff0097bb0a0
  0xfffffff0097c4558: add w3, w16, #0x1
- 0xfffffff0097c455c: str w3, [x19, #0x17b0]
+ 0xfffffff0097baa0c: str w3, [x19, #0x17c0]
  0xfffffff0097c458c: cmp w16, w1
- 0xfffffff0097c4590: b.ne 0xfffffff0097c4c00
- 0xfffffff0097c4594: ldr w16, [x19, #0x16a4]
+ 0xfffffff0097baa40: b.ne 0xfffffff0097bb0b8
+ 0xfffffff0097baa44: ldr w16, [x19, #0x16b0]
  0xfffffff0097c4598: cmp w16, #0x4
- 0xfffffff0097c459c: b.hs 0xfffffff0097c4bd0
+ 0xfffffff0097baa4c: b.hs 0xfffffff0097bb088
  0xfffffff0097c45a0: add w3, w16, #0x1
- 0xfffffff0097c45a4: str w3, [x19, #0x16a4]
+ 0xfffffff0097baa54: str w3, [x19, #0x16b0]
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0097c4cb0` → `0xfffffff0097bb168` (1094 → 1094 instrs — refs: 'sids', 'bypass', 'bypass-address')
```diff
  0xfffffff0097c5418: cbz x0, 0xfffffff0097c5424
- 0xfffffff0097c541c: ldr w8, [x19, #0x16a4]
+ 0xfffffff0097bb8d4: ldr w8, [x19, #0x16b0]
  0xfffffff0097c5500: ldr w8, [x19, #0x14d8]
- 0xfffffff0097c5504: ldr w9, [x19, #0x16a4]
+ 0xfffffff0097bb9bc: ldr w9, [x19, #0x16b0]
  0xfffffff0097c5508: add w8, w9, w8
- 0xfffffff0097c550c: ldr w9, [x19, #0x1728]
- 0xfffffff0097c5510: ldr w10, [x19, #0x17b0]
+ 0xfffffff0097bb9c4: ldr w9, [x19, #0x1738]
+ 0xfffffff0097bb9c8: ldr w10, [x19, #0x17c0]
  0xfffffff0097c5518: add w8, w8, w9
- 0xfffffff0097c551c: ldr w9, [x19, #0x17b4]
- 0xfffffff0097c5520: ldr w10, [x19, #0x17b8]
+ 0xfffffff0097bb9d4: ldr w9, [x19, #0x17c4]
+ 0xfffffff0097bb9d8: ldr w10, [x19, #0x17c8]
  0xfffffff0097c5970: bl 0xfffffff0097d4168
- 0xfffffff0097c5974: str x0, [x19, #0x17f0]
+ 0xfffffff0097bbe2c: str x0, [x19, #0x1800]
  0xfffffff0097c5984: bl 0xfffffff0097d4168
- 0xfffffff0097c5988: str x0, [x19, #0x17f8]
+ 0xfffffff0097bbe40: str x0, [x19, #0x1808]
  0xfffffff0097c5998: bl 0xfffffff0097d4168
- 0xfffffff0097c599c: str x0, [x19, #0x1800]
+ 0xfffffff0097bbe54: str x0, [x19, #0x1810]
  0xfffffff0097c59ac: bl 0xfffffff0097d4168
- 0xfffffff0097c59b0: str x0, [x19, #0x1808]
+ 0xfffffff0097bbe68: str x0, [x19, #0x1818]
  0xfffffff0097c59c0: bl 0xfffffff0097d4168
- 0xfffffff0097c59c4: str x0, [x19, #0x1810]
+ 0xfffffff0097bbe7c: str x0, [x19, #0x1820]
  0xfffffff0097c59d4: bl 0xfffffff0097d4168
- 0xfffffff0097c59d8: str x0, [x19, #0x1818]
+ 0xfffffff0097bbe90: str x0, [x19, #0x1828]
  0xfffffff0097c59e8: bl 0xfffffff0097d4168
- 0xfffffff0097c59ec: str x0, [x19, #0x1820]
+ 0xfffffff0097bbea4: str x0, [x19, #0x1830]
  0xfffffff0097c59fc: bl 0xfffffff0097d4168
- 0xfffffff0097c5a00: str x0, [x19, #0x1828]
+ 0xfffffff0097bbeb8: str x0, [x19, #0x1838]
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0097cc25c` → `0xfffffff0097c2974` (416 → 416 instrs — refs: 'SMMU', 'DART', ' after shutdown')
```diff
  0xfffffff0097cc408: mov w9, #0x4000
- 0xfffffff0097cc40c: mov w10, #0x1890
+ 0xfffffff0097c2b24: mov w10, #0x18a0
  0xfffffff0097cc440: mov w9, #0x1
- 0xfffffff0097cc444: mov w10, #0x1818
+ 0xfffffff0097c2b5c: mov w10, #0x1828
  0xfffffff0097cc464: mov w9, #0x2
- 0xfffffff0097cc468: mov w10, #0x1820
+ 0xfffffff0097c2b80: mov w10, #0x1830
  0xfffffff0097cc488: mov w9, #0x4
- 0xfffffff0097cc48c: mov w10, #0x1828
+ 0xfffffff0097c2ba4: mov w10, #0x1838
  0xfffffff0097cc4ac: mov w8, #0x1
- 0xfffffff0097cc4b0: mov w10, #0x1830
+ 0xfffffff0097c2bc8: mov w10, #0x1840
  0xfffffff0097cc594: mov w8, #0x1
- 0xfffffff0097cc598: mov w10, #0x1838
+ 0xfffffff0097c2cb0: mov w10, #0x1848
  0xfffffff0097cc5b4: ldrsw x16, [x17, x16, lsl #2]
- 0xfffffff0097cc5b8: adr x17, 0xfffffff0097cc5b8
+ 0xfffffff0097c2cd0: adr x17, 0xfffffff0097c2cd0
  0xfffffff0097cc5c8: mov w9, #0x20
- 0xfffffff0097cc5cc: mov w10, #0x1840
+ 0xfffffff0097c2ce4: mov w10, #0x1850
  0xfffffff0097cc5e0: mov w9, #0x2000
- 0xfffffff0097cc5e4: mov w10, #0x1888
+ 0xfffffff0097c2cfc: mov w10, #0x1898
  0xfffffff0097cc5f8: mov w9, #0x800
- 0xfffffff0097cc5fc: mov w10, #0x1878
+ 0xfffffff0097c2d14: mov w10, #0x1888
  0xfffffff0097cc624: mov w9, #0x100000
- 0xfffffff0097cc628: mov w10, #0x18a8
+ 0xfffffff0097c2d40: mov w10, #0x18b8
  0xfffffff0097cc63c: mov w9, #0x1000
- 0xfffffff0097cc640: mov w10, #0x1880
+ 0xfffffff0097c2d58: mov w10, #0x1890
  0xfffffff0097cc658: mov w9, #0x400
- 0xfffffff0097cc65c: mov w10, #0x1870
+ 0xfffffff0097c2d74: mov w10, #0x1880
  0xfffffff0097cc674: mov w9, #0x80
- 0xfffffff0097cc678: mov w10, #0x1858
+ 0xfffffff0097c2d90: mov w10, #0x1868
  ... (14 changed ops total, truncated)
```
##### `0xfffffff0097d265c` → `0xfffffff0097c8d74` (7 → 15 instrs)
```diff
  0xfffffff0097d2668: adrp x8, 0xfffffff00b972000
- 0xfffffff0097d266c: ldr x0, [x8, #0xa40]
+ 0xfffffff0097c8d84: add x8, x8, #0x960
+ 0xfffffff0097c8d88: b 0xfffffff0097c8da4
+ 0xfffffff0097c8d8c: mov w8, #0x16a0
+ 0xfffffff0097c8d90: add x8, x0, x8
+ 0xfffffff0097c8d94: ldrb w8, [x8]
+ 0xfffffff0097c8d98: tbz w8, #0x0, 0xfffffff0097c8dac
+ 0xfffffff0097c8d9c: mov w8, #0x16a8
+ 0xfffffff0097c8da0: add x8, x0, x8
+ 0xfffffff0097c8da4: ldr x0, [x8]
```
##### `0xfffffff0097d2678` → `0xfffffff0097c8db0` (7 → 15 instrs)
```diff
  0xfffffff0097d2684: adrp x8, 0xfffffff00b972000
- 0xfffffff0097d2688: ldr x0, [x8, #0xa40]
+ 0xfffffff0097c8dc0: add x8, x8, #0x960
+ 0xfffffff0097c8dc4: b 0xfffffff0097c8de0
+ 0xfffffff0097c8dc8: mov w8, #0x16a0
+ 0xfffffff0097c8dcc: add x8, x0, x8
+ 0xfffffff0097c8dd0: ldrb w8, [x8]
+ 0xfffffff0097c8dd4: tbz w8, #0x0, 0xfffffff0097c8de8
+ 0xfffffff0097c8dd8: mov w8, #0x16a8
+ 0xfffffff0097c8ddc: add x8, x0, x8
+ 0xfffffff0097c8de0: ldr x0, [x8]
```
##### `0xfffffff0097d1cb8` → `0xfffffff0097c83d0` (230 → 230 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed', '/AppleT8110DART.cpp')
```diff
  0xfffffff0097d1cc8: add x29, sp, #0x20
- 0xfffffff0097d1ccc: mov w8, #0x1730
+ 0xfffffff0097c83e4: mov w8, #0x1740
  0xfffffff0097d1d74: mov w14, #0x70
- 0xfffffff0097d1d78: ldr w16, [x0, #0x1728]
+ 0xfffffff0097c8490: ldr w16, [x0, #0x1738]
  0xfffffff0097d1dd8: mov x3, x9
- 0xfffffff0097d1ddc: ldr w16, [x0, #0x1728]
+ 0xfffffff0097c84f4: ldr w16, [x0, #0x1738]
  0xfffffff0097d1e38: mov x3, x9
- 0xfffffff0097d1e3c: ldr w16, [x0, #0x1728]
+ 0xfffffff0097c8554: ldr w16, [x0, #0x1738]
  0xfffffff0097d1e98: mov x3, x9
- 0xfffffff0097d1e9c: ldr w16, [x0, #0x1728]
+ 0xfffffff0097c85b4: ldr w16, [x0, #0x1738]
  0xfffffff0097d1ef8: mov x3, x9
- 0xfffffff0097d1efc: ldr w16, [x0, #0x1728]
+ 0xfffffff0097c8614: ldr w16, [x0, #0x1738]
  0xfffffff0097d1f64: orr x4, x15, x14, lsl #4
- 0xfffffff0097d1f68: ldr w16, [x0, #0x1728]
+ 0xfffffff0097c8680: ldr w16, [x0, #0x1738]
```
##### `0xfffffff0097c82fc` → `0xfffffff0097be7b4` (132 → 132 instrs — refs: 'clock-protection-slice-index', 'dart-ungang-shared-ps', '/AppleT8110DART.cpp')
```diff
  0xfffffff0097c8318: movi.2d v0, #0000000000000000
+ 0xfffffff0097be7d4: str q0, [x0, #0x17f0]
  0xfffffff0097c8320: str q0, [x0, #0x17d0]
- 0xfffffff0097c8324: str q0, [x0, #0x17c0]
  0xfffffff0097c8334: mov x19, x0
- 0xfffffff0097c8338: ldr w8, [x0, #0x17b0]
+ 0xfffffff0097be7f0: ldr w8, [x0, #0x17c0]
  0xfffffff0097c83ac: ldr w9, [x19, #0x14d8]
- 0xfffffff0097c83b0: ldr w10, [x19, #0x17b0]
+ 0xfffffff0097be868: ldr w10, [x19, #0x17c0]
  0xfffffff0097c83dc: blraa x8, x16
- 0xfffffff0097c83e0: ldr w14, [x19, #0x17b0]
+ 0xfffffff0097be898: ldr w14, [x19, #0x17c0]
  0xfffffff0097c845c: b.ne 0xfffffff0097c8428
- 0xfffffff0097c8460: ldr w14, [x19, #0x17b0]
+ 0xfffffff0097be918: ldr w14, [x19, #0x17c0]
```
##### `0xfffffff0097ce73c` → `0xfffffff0097c4e54` (51 → 51 instrs)
```diff
  0xfffffff0097ce778: b.lo 0xfffffff0097ce760
- 0xfffffff0097ce77c: ldr w8, [x19, #0x16a4]
+ 0xfffffff0097c4e94: ldr w8, [x19, #0x16b0]
  0xfffffff0097ce784: mov x20, #0x0
- 0xfffffff0097ce788: mov w9, #0x16a8
+ 0xfffffff0097c4ea0: mov w9, #0x16b8
  0xfffffff0097ce7b8: str w0, [x22]
- 0xfffffff0097ce7bc: ldr w8, [x19, #0x16a4]
+ 0xfffffff0097c4ed4: ldr w8, [x19, #0x16b0]
  0xfffffff0097ce7c8: b.lo 0xfffffff0097ce790
- 0xfffffff0097ce7cc: ldr w8, [x19, #0x1728]
+ 0xfffffff0097c4ee4: ldr w8, [x19, #0x1738]
  0xfffffff0097ce7e4: add w20, w20, #0x1
- 0xfffffff0097ce7e8: ldr w8, [x19, #0x1728]
+ 0xfffffff0097c4f00: ldr w8, [x19, #0x1738]
```
##### `0xfffffff0097cef48` → `0xfffffff0097c5660` (178 → 178 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed', '/AppleT8110DART.cpp')
```diff
  0xfffffff0097cef88: stp q0, q0, [sp, #0x20]
- 0xfffffff0097cef8c: ldr w8, [x0, #0x16a4]
+ 0xfffffff0097c56a4: ldr w8, [x0, #0x16b0]
  0xfffffff0097cef94: mov x9, #0x0
- 0xfffffff0097cef98: mov w10, #0x16a8
+ 0xfffffff0097c56b0: mov w10, #0x16b8
  0xfffffff0097cefe8: mov x20, #0x0
- 0xfffffff0097cefec: mov w8, #0x16a8
+ 0xfffffff0097c5704: mov w8, #0x16b8
  0xfffffff0097cf014: cbnz w0, 0xfffffff0097cf1f8
- 0xfffffff0097cf018: ldr w8, [x19, #0x16a4]
+ 0xfffffff0097c5730: ldr w8, [x19, #0x16b0]
  0xfffffff0097cf150: str x8, [x9, #0x8]
- 0xfffffff0097cf154: ldr w8, [x19, #0x16a4]
+ 0xfffffff0097c586c: ldr w8, [x19, #0x16b0]
```
##### `0xfffffff0097c9bac` → `0xfffffff0097c0284` (159 → 159 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff0097c9cc4: b.lo 0xfffffff0097c9cac
- 0xfffffff0097c9cc8: ldr w8, [x19, #0x16a4]
+ 0xfffffff0097c03a0: ldr w8, [x19, #0x16b0]
  0xfffffff0097c9ce0: add w20, w20, #0x1
- 0xfffffff0097c9ce4: ldr w8, [x19, #0x16a4]
+ 0xfffffff0097c03bc: ldr w8, [x19, #0x16b0]
  0xfffffff0097c9cec: b.lo 0xfffffff0097c9cd4
- 0xfffffff0097c9cf0: ldr w8, [x19, #0x1728]
+ 0xfffffff0097c03c8: ldr w8, [x19, #0x1738]
  0xfffffff0097c9d08: add w20, w20, #0x1
- 0xfffffff0097c9d0c: ldr w8, [x19, #0x1728]
+ 0xfffffff0097c03e4: ldr w8, [x19, #0x1738]
```
##### `0xfffffff0097c7918` → `0xfffffff0097bddd0` (633 → 633 instrs — refs: 'dual-vc-llt-workaround-%d', 'filter-data-instance-%d', 'dapf-instance-%d')
```diff
  0xfffffff0097c798c: mov x8, #0x0
- 0xfffffff0097c7990: mov w9, #0x1730
+ 0xfffffff0097bde48: mov w9, #0x1740
  0xfffffff0097c7a28: mov x21, x0
- 0xfffffff0097c7a2c: ldr w8, [x19, #0x1728]
+ 0xfffffff0097bdee4: ldr w8, [x19, #0x1738]
  0xfffffff0097c7c5c: bl 0xfffffff0097d4168
- 0xfffffff0097c7c60: mov w8, #0x1730
+ 0xfffffff0097be118: mov w8, #0x1740
```
##### `0xfffffff0097d2694` → `0xfffffff0097c8dec` (144 → 144 instrs — refs: 'still', 'not', '_gapfAssertState')
```diff
  0xfffffff0097d26c8: mov x19, x0
- 0xfffffff0097d26cc: ldr w8, [x0, #0x17b0]
+ 0xfffffff0097c8e24: ldr w8, [x0, #0x17c0]
  0xfffffff0097d26ec: add x25, x19, x9
- 0xfffffff0097d26f0: mov w9, #0x17c0
+ 0xfffffff0097c8e48: mov w9, #0x17d0
  0xfffffff0097d282c: b.lo 0xfffffff0097d273c
- 0xfffffff0097d2830: ldr w8, [x19, #0x17b0]
+ 0xfffffff0097c8f88: ldr w8, [x19, #0x17c0]
```
##### `0xfffffff0097c7714` → `0xfffffff0097bdbcc` (16 → 16 instrs)
```diff
  0xfffffff0097c7714: bti c
- 0xfffffff0097c7718: mov w8, #0x16a8
+ 0xfffffff0097bdbd0: mov w8, #0x16b8
  0xfffffff0097c7730: stp q0, q0, [x8]
- 0xfffffff0097c7734: ldr w8, [x0, #0x16a4]
+ 0xfffffff0097bdbec: ldr w8, [x0, #0x16b0]
```
##### `0xfffffff0097c7788` → `0xfffffff0097bdc40` (100 → 100 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff0097c77c8: mov x8, #0x0
- 0xfffffff0097c77cc: mov w9, #0x16a8
+ 0xfffffff0097bdc84: mov w9, #0x16b8
  0xfffffff0097c7808: bl 0xfffffff0097d4168
- 0xfffffff0097c780c: mov w8, #0x16a8
+ 0xfffffff0097bdcc4: mov w8, #0x16b8
```
##### `0xfffffff0097cd5b0` → `0xfffffff0097c3cc8` (143 → 143 instrs)
```diff
  0xfffffff0097cd784: str xzr, [x19, #0x68]
- 0xfffffff0097cd788: ldr w8, [x22, #0x16a4]
+ 0xfffffff0097c3ea0: ldr w8, [x22, #0x16b0]
  0xfffffff0097cd790: mov x9, #0x0
- 0xfffffff0097cd794: mov w10, #0x16a8
+ 0xfffffff0097c3eac: mov w10, #0x16b8
```
##### `0xfffffff0097cd7ec` → `0xfffffff0097c3f04` (228 → 228 instrs)
```diff
  0xfffffff0097cdad8: str xzr, [x19, #0x68]
- 0xfffffff0097cdadc: ldr w8, [x22, #0x16a4]
+ 0xfffffff0097c41f4: ldr w8, [x22, #0x16b0]
  0xfffffff0097cdae4: mov x9, #0x0
- 0xfffffff0097cdae8: mov w10, #0x16a8
+ 0xfffffff0097c4200: mov w10, #0x16b8
```
##### `0xfffffff0097ce8c4` → `0xfffffff0097c4fdc` (47 → 47 instrs)
```diff
  0xfffffff0097ce928: b.ne 0xfffffff0097ce960
- 0xfffffff0097ce92c: ldr w8, [x19, #0x16a4]
+ 0xfffffff0097c5044: ldr w8, [x19, #0x16b0]
  0xfffffff0097ce944: add w20, w20, #0x1
- 0xfffffff0097ce948: ldr w8, [x19, #0x16a4]
+ 0xfffffff0097c5060: ldr w8, [x19, #0x16b0]
```
##### `0xfffffff0097cf210` → `0xfffffff0097c5928` (2709 → 2709 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff0097cf268: ldr x23, [x10]
- 0xfffffff0097cf26c: ldr w10, [x0, #0x16a4]
+ 0xfffffff0097c5984: ldr w10, [x0, #0x16b0]
  0xfffffff0097cf274: mov x8, #0x0
- 0xfffffff0097cf278: mov w9, #0x16a8
+ 0xfffffff0097c5990: mov w9, #0x16b8
```
##### `0xfffffff0097d33f8` → `0xfffffff0097c9b50` (19 → 19 instrs)
```diff
  0xfffffff0097d33f8: bti c
- 0xfffffff0097d33fc: ldr w10, [x0, #0x16a4]
+ 0xfffffff0097c9b54: ldr w10, [x0, #0x16b0]
  0xfffffff0097d3404: mov x8, #0x0
- 0xfffffff0097d3408: mov w9, #0x16a8
+ 0xfffffff0097c9b60: mov w9, #0x16b8
```
##### `0xfffffff0097c3f90` → `0xfffffff0097ba440` (19 → 19 instrs — refs: 'AppleT8110DART')
```diff
  0xfffffff0097c3fac: ldr x2, [x2, #0xfc8]
- 0xfffffff0097c3fb0: mov w3, #0x1968
+ 0xfffffff0097ba460: mov w3, #0x1978
```
##### `0xfffffff0097c4064` → `0xfffffff0097ba514` (18 → 18 instrs)
```diff
  0xfffffff0097c4088: mov x1, x19
- 0xfffffff0097c408c: mov w2, #0x1968
+ 0xfffffff0097ba53c: mov w2, #0x1978
```
##### `0xfffffff0097c40d4` → `0xfffffff0097ba584` (19 → 19 instrs — refs: 'AppleT8110DART')
```diff
  0xfffffff0097c40f0: ldr x2, [x2, #0xfc8]
- 0xfffffff0097c40f4: mov w3, #0x1968
+ 0xfffffff0097ba5a4: mov w3, #0x1978
```
##### `0xfffffff0097c4120` → `0xfffffff0097ba5d0` (27 → 27 instrs)
```diff
  0xfffffff0097c4138: add x0, x0, #0x760
- 0xfffffff0097c413c: mov w1, #0x1968
+ 0xfffffff0097ba5ec: mov w1, #0x1978
```
##### `0xfffffff0097c850c` → `0xfffffff0097be9c4` (77 → 77 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff0097c8558: bl 0xfffffff0097d4168
- 0xfffffff0097c855c: mov w8, #0x17c0
+ 0xfffffff0097bea14: mov w8, #0x17d0
```
##### `0xfffffff0097c8c50` → `0xfffffff0097bf328` (53 → 53 instrs)
```diff
  0xfffffff0097c8ca8: mov w10, #0x100
- 0xfffffff0097c8cac: ldr w11, [x19, #0x16a4]
+ 0xfffffff0097bf384: ldr w11, [x19, #0x16b0]
```
##### `0xfffffff0097ceda4` → `0xfffffff0097c54bc` (105 → 105 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed', '/AppleT8110DART.cpp')
```diff
  0xfffffff0097cedc8: add x29, sp, #0x70
- 0xfffffff0097cedcc: mov w8, #0x16a8
+ 0xfffffff0097c54e4: mov w8, #0x16b8
```
##### `0xfffffff0097d1c64` → `0xfffffff0097c837c` (21 → 21 instrs)
```diff
  0xfffffff0097d1c74: add x29, sp, #0x10
- 0xfffffff0097d1c78: mov w8, #0x16a8
+ 0xfffffff0097c8390: mov w8, #0x16b8
```
##### `0xfffffff0097d23a4` → `0xfffffff0097c8abc` (124 → 124 instrs — refs: '_smmuInitializeStateCapture', 'AppleT8110DART', '(%s) %s::%s: SMMU state capture %p\n')
```diff
  0xfffffff0097d23c8: mov x19, x0
- 0xfffffff0097d23cc: mov w8, #0x16a8
+ 0xfffffff0097c8ae4: mov w8, #0x16b8
```
##### `0xfffffff0097d2594` → `0xfffffff0097c8cac` (50 → 50 instrs — refs: '_apfInitializeStateCapture', 'AppleT8110DART', '(%s) %s::%s: APF state capture %p\n')
```diff
  0xfffffff0097d25b8: mov x19, x0
- 0xfffffff0097d25bc: mov w8, #0x1730
+ 0xfffffff0097c8cd4: mov w8, #0x1740
```
##### `0xfffffff0097d37c4` → `0xfffffff0097c9f1c` (21 → 21 instrs — refs: 'AppleT8110DART')
```diff
  0xfffffff0097d37e8: ldr x2, [x2, #0xfc8]
- 0xfffffff0097d37ec: mov w3, #0x1968
+ 0xfffffff0097c9f44: mov w3, #0x1978
```
</details>

#### Added Functions (1)

| New VA | Instrs | Referenced Strings |
| :--- | ---: | :--- |
| `0xfffffff0097beaf8` | `120` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |

## `com.apple.driver.AudioSharedDARTMapperProxy` — 🔄 CHANGED

- **Fileset VM**: `0xfffffff007d5ed90` → `0xfffffff007d59940`
- **Semantic Strings**: `32` → `32` (+0 / -0)

### Section Deltas

| Section | Old Size | New Size | Delta |
| :--- | ---: | ---: | ---: |
| `__TEXT.__const` | `0x20` (32) | `0x20` (32) | `0` |
| `__TEXT.__cstring` | `0x8e9` (2281) | `0x8e9` (2281) | `0` |
| `__TEXT.__os_log` | `0xf8` (248) | `0xf8` (248) | `0` |
| `__TEXT_EXEC.__text` | `0x5bbc` (23484) | `0x5bbc` (23484) | `0` |
| `__TEXT_EXEC.__auth_stubs` | `0x3a0` (928) | `0x3a0` (928) | `0` |
| `__DATA.__data` | `0x188` (392) | `0x188` (392) | `0` |
| `__DATA.__common` | `0x38` (56) | `0x38` (56) | `0` |
| `__DATA_CONST.__mod_init_func` | `0x8` (8) | `0x8` (8) | `0` |
| `__DATA_CONST.__mod_term_func` | `0x8` (8) | `0x8` (8) | `0` |
| `__DATA_CONST.__const` | `0x730` (1840) | `0x730` (1840) | `0` |
| `__DATA_CONST.__kalloc_type` | `0x40` (64) | `0x40` (64) | `0` |
| `__DATA_CONST.__auth_got` | `0x1d0` (464) | `0x1d0` (464) | `0` |
| `__DATA_CONST.__got` | `0x28` (40) | `0x28` (40) | `0` |

### String Deltas

_No semantic string changes._
### Function Diff

- **Functions**: `158` → `158` (`identical=157`, `changed=1`, `added=0`, `removed=0`)

#### Changed Functions

| Old VA | New VA | Instrs (Old → New) | Changed Ops | Referenced Strings |
| :--- | :--- | :---: | ---: | :--- |
| `0xfffffff00a97aa0c` | `0xfffffff00a97146c` | `7 → 7` | `1` | `/Library/Caches/com.apple.xbs/E09B40F7-0D75-4ECD-B640-2994ACE89F…`, `/Library/Caches/com.apple.xbs/9DD2EDF3-46B9-4C98-9D11-A0FF7DA020…` |

<details>
<summary><i>View normalized instruction diffs (top 1 of 1)</i></summary>

##### `0xfffffff00a97aa0c` → `0xfffffff00a97146c` (7 → 7 instrs — refs: '/Library/Caches/com.apple.xbs/E09B40F7-0D75-4ECD-B640-2994AC', '/Library/Caches/com.apple.xbs/9DD2EDF3-46B9-4C98-9D11-A0FF7D')
```diff
  0xfffffff00a97aa10: adrp x8, 0xfffffff007d5f000
- 0xfffffff00a97aa14: add x8, x8, #0x48a
+ 0xfffffff00a971474: add x8, x8, #0x3a
```
</details>

## `com.apple.driver.IODARTFamily` — ✅ UNCHANGED

- **Fileset VM**: `0xfffffff007981320` → `0xfffffff00797ce70`
- **Semantic Strings**: `227` → `227` (+0 / -0)

_Identical across strings, sections, and slide-normalized functions._
