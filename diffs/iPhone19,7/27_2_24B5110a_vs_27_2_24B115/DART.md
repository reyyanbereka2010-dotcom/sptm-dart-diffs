# DART High-Level Diff: 27.2 beta 4 (24B5110a) → 27.2 RC (24B115)

## Kext Overview

| Kext | Status | Functions (Old → New) | Changed / Added / Removed | Strings (+/-) |
| :--- | :--- | :---: | :---: | :---: |
| `com.apple.driver.AppleT8110DART` | `changed` | `171 → 172` | `85 / +1 / -0` | `+1 / -1` |
| `com.apple.driver.AudioSharedDARTMapperProxy` | `changed` | `158 → 158` | `59 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.IODARTFamily` | `changed` | `398 → 398` | `214 / +0 / -0` | `+0 / -0` |

## `com.apple.driver.AppleT8110DART` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe00077a8300` → `0xfffffe00077a3de0`
- **Semantic Strings**: `235` → `235` (+1 / -1)

### Section Deltas

| Section | Old Size | New Size | Delta |
| :--- | ---: | ---: | ---: |
| `__TEXT.__const` | `0x60` (96) | `0x60` (96) | `0` |
| `__TEXT.__cstring` | `0x2961` (10593) | `0x2963` (10595) | `+2` |
| `__TEXT_EXEC.__text` | `0xfc10` (64528) | `0xfeac` (65196) | `+668` |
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

- **Functions**: `171` → `172` (`identical=86`, `changed=85`, `added=1`, `removed=0`)

#### Changed Functions

| Old VA | New VA | Instrs (Old → New) | Changed Ops | Referenced Strings |
| :--- | :--- | :---: | ---: | :--- |
| `0xfffffe00097a5ac4` | `0xfffffe000979c1b0` | `125 → 141` | `24` | `/AppleT8110DART.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097a7690` | `0xfffffe000979ddbc` | `498 → 498` | `23` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `unknown`, +1 more |
| `0xfffffe00097a3134` | `0xfffffe00097997e0` | `255 → 271` | `19` | `_prepareForPowerDown`, `AppleT8110DART`, `(%s) %s::%s: TLIMITs clamped. Client reset required!\n`, `/AppleT8110DART.h`, +4 more |
| `0xfffffe000979ee1c` | `0xfffffe00097952ec` | `638 → 640` | `14` | `start`, `AppleT8110DART`, `(%s) %s::%s: Full state capture log option ignored -- requires l…`, `dart-id`, +8 more |
| `0xfffffe000979f814` | `0xfffffe0009795cec` | `1034 → 1034` | `14` | `sids`, `bypass`, `bypass-address`, `pio-granularity`, +53 more |
| `0xfffffe00097a6b2c` | `0xfffffe000979d258` | `416 → 416` | `14` | `SMMU`, `DART`, ` after shutdown`, `_fatalException`, +28 more |
| `0xfffffe00097ace8c` | `0xfffffe00097a35b8` | `7 → 15` | `9` | — |
| `0xfffffe00097acea8` | `0xfffffe00097a35f4` | `7 → 15` | `9` | — |
| `0xfffffe00097ac4e8` | `0xfffffe00097a2c14` | `230 → 230` | `8` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleT8110DART.cpp` |
| `0xfffffe00097a2c80` | `0xfffffe0009799158` | `128 → 128` | `7` | `clock-protection-slice-index`, `dart-ungang-shared-ps`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097a8fc8` | `0xfffffe000979f6f4` | `47 → 47` | `6` | — |
| `0xfffffe00097a97a8` | `0xfffffe000979fed4` | `166 → 166` | `6` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleT8110DART.cpp` |
| `0xfffffe00097a44e8` | `0xfffffe000979abd4` | `154 → 154` | `5` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097a2324` | `0xfffffe00097987fc` | `599 → 599` | `4` | `dual-vc-llt-workaround-%d`, `filter-data-instance-%d`, `dapf-instance-%d`, `allow-dram-apf-slices-%d`, +7 more |
| `0xfffffe00097a9140` | `0xfffffe000979f86c` | `44 → 44` | `4` | — |
| `0xfffffe00097acec4` | `0xfffffe00097a3630` | `140 → 140` | `4` | `still`, `not`, `_gapfAssertState`, `AppleT8110DART`, +5 more |
| `0xfffffe00097a21a8` | `0xfffffe0009798680` | `95 → 95` | `3` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097a7e80` | `0xfffffe000979e5ac` | `139 → 139` | `3` | — |
| `0xfffffe00097a80ac` | `0xfffffe000979e7d8` | `224 → 224` | `3` | — |
| `0xfffffe00097a9a40` | `0xfffffe00097a016c` | `2709 → 2709` | `3` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000979eb60` | `0xfffffe0009795030` | `19 → 19` | `2` | `AppleT8110DART` |
| `0xfffffe000979ec34` | `0xfffffe0009795104` | `15 → 15` | `2` | — |
| `0xfffffe000979ec98` | `0xfffffe0009795168` | `19 → 19` | `2` | `AppleT8110DART` |
| `0xfffffe000979ece4` | `0xfffffe00097951b4` | `27 → 27` | `2` | — |
| `0xfffffe00097a2134` | `0xfffffe000979860c` | `16 → 16` | `2` | — |
| `0xfffffe00097a2e80` | `0xfffffe0009799358` | `72 → 72` | `2` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097a3018` | `0xfffffe00097996c4` | `71 → 71` | `2` | — |
| `0xfffffe00097a35a0` | `0xfffffe0009799c8c` | `53 → 53` | `2` | — |
| `0xfffffe00097a4750` | `0xfffffe000979ae3c` | `69 → 69` | `2` | — |
| `0xfffffe00097a5978` | `0xfffffe000979c064` | `19 → 19` | `2` | — |
| `0xfffffe00097a9604` | `0xfffffe000979fd30` | `105 → 105` | `2` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleT8110DART.cpp` |
| `0xfffffe00097ac494` | `0xfffffe00097a2bc0` | `21 → 21` | `2` | — |
| `0xfffffe00097acbd4` | `0xfffffe00097a3300` | `124 → 124` | `2` | `_smmuInitializeStateCapture`, `AppleT8110DART`, `(%s) %s::%s: SMMU state capture %p\n`, `/AppleT8110DART.cpp`, +1 more |
| `0xfffffe00097acdc4` | `0xfffffe00097a34f0` | `50 → 50` | `2` | `_apfInitializeStateCapture`, `AppleT8110DART`, `(%s) %s::%s: APF state capture %p\n` |
| `0xfffffe00097adc04` | `0xfffffe00097a4370` | `19 → 19` | `2` | — |
| `0xfffffe00097adfd0` | `0xfffffe00097a473c` | `21 → 21` | `2` | `AppleT8110DART` |
| `0xfffffe000979ebb4` | `0xfffffe0009795084` | `14 → 14` | `1` | — |
| `0xfffffe000979ebec` | `0xfffffe00097950bc` | `14 → 14` | `1` | — |
| `0xfffffe000979ed64` | `0xfffffe0009795234` | `23 → 23` | `1` | — |
| `0xfffffe000979edc0` | `0xfffffe0009795290` | `23 → 23` | `1` | — |
| `0xfffffe00097a083c` | `0xfffffe0009796d14` | `1446 → 1446` | `1` | `protection-granularity`, `vm-size`, `vm-base`, `vm-alignment`, +23 more |
| `0xfffffe00097a1ed4` | `0xfffffe00097983ac` | `152 → 152` | `1` | `dart-tunables-instance-%d`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097a2fb4` | `0xfffffe0009799660` | `25 → 25` | `1` | — |
| `0xfffffe00097a3530` | `0xfffffe0009799c1c` | `28 → 28` | `1` | — |
| `0xfffffe00097a3674` | `0xfffffe0009799d60` | `85 → 85` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097a3a0c` | `0xfffffe000979a0f8` | `74 → 74` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097a3b34` | `0xfffffe000979a220` | `168 → 168` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097a3dd4` | `0xfffffe000979a4c0` | `90 → 90` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097a3f3c` | `0xfffffe000979a628` | `109 → 109` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `"%s: failed to create dynamic SID %u for mapper %p: 0x%x" @%s:%d` |
| `0xfffffe00097a40f0` | `0xfffffe000979a7dc` | `140 → 140` | `1` | `AppleT8110DART.cpp`, `"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffe00097a4320` | `0xfffffe000979aa0c` | `43 → 43` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `"%s: Unsupported DART version %x" @%s:%d` |
| `0xfffffe00097a43e0` | `0xfffffe000979aacc` | `35 → 35` | `1` | — |
| `0xfffffe00097a446c` | `0xfffffe000979ab58` | `31 → 31` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097a4864` | `0xfffffe000979af50` | `40 → 40` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097a4904` | `0xfffffe000979aff0` | `144 → 144` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe00097a4ba8` | `0xfffffe000979b294` | `177 → 177` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe00097a4e6c` | `0xfffffe000979b558` | `189 → 189` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `(%s) %s:%u: VERIFY failed`, +2 more |
| `0xfffffe00097a5160` | `0xfffffe000979b84c` | `110 → 110` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe00097a5318` | `0xfffffe000979ba04` | `65 → 65` | `1` | — |
| `0xfffffe00097a5438` | `0xfffffe000979bb24` | `75 → 75` | `1` | `%s-%d`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| … | … | … | … | _25 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 85)</i></summary>

##### `0xfffffe00097a5ac4` → `0xfffffe000979c1b0` (125 → 141 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: VERIFY failed', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe00097a5ae8: ldrb w8, [x0, #0xc60]
- 0xfffffe00097a5aec: tbz w8, #0x0, 0xfffffe00097a5c70
+ 0xfffffe000979c1d8: tbz w8, #0x0, 0xfffffe000979c39c
  0xfffffe00097a5af4: bl 0xfffffe00097ae8f0
- 0xfffffe00097a5af8: tbz w0, #0x0, 0xfffffe00097a5c7c
+ 0xfffffe000979c1e4: tbz w0, #0x0, 0xfffffe000979c3a8
  0xfffffe00097a5afc: ldrb w8, [x19, #0xc66]
- 0xfffffe00097a5b00: tbz w8, #0x0, 0xfffffe00097a5c88
+ 0xfffffe000979c1ec: tbz w8, #0x0, 0xfffffe000979c3b4
  0xfffffe00097a5b10: ldrb w8, [x19, #0xc64]
- 0xfffffe00097a5b14: tbz w8, #0x0, 0xfffffe00097a5c2c
+ 0xfffffe000979c200: tbz w8, #0x0, 0xfffffe000979c358
  0xfffffe00097a5b18: ldrb w8, [x19, #0xc6d]
- 0xfffffe00097a5b1c: tbz w8, #0x0, 0xfffffe00097a5b30
+ 0xfffffe000979c208: tbz w8, #0x0, 0xfffffe000979c218
  0xfffffe00097a5b20: adrp x8, 0xfffffe000b9c5000
- 0xfffffe00097a5b24: ldr x0, [x8, #0xc80]
+ 0xfffffe000979c210: add x8, x8, #0xba0
+ 0xfffffe000979c214: b 0xfffffe000979c230
+ 0xfffffe000979c218: mov w8, #0x16a0
+ 0xfffffe000979c21c: add x8, x19, x8
+ 0xfffffe000979c220: ldrb w8, [x8]
+ 0xfffffe000979c224: tbz w8, #0x0, 0xfffffe000979c23c
+ 0xfffffe000979c228: mov w8, #0x16a8
+ 0xfffffe000979c22c: add x8, x19, x8
+ 0xfffffe000979c230: ldr x0, [x8]
  0xfffffe00097a5b44: bl 0xfffffe00097ae9f0
- 0xfffffe00097a5b48: cbnz w0, 0xfffffe00097a5c94
+ 0xfffffe000979c254: cbnz w0, 0xfffffe000979c3c0
  0xfffffe00097a5b54: adrp x8, 0xfffffe000b9c5000
- 0xfffffe00097a5b58: ldr x0, [x8, #0xc80]
+ 0xfffffe000979c264: add x8, x8, #0xba0
+ 0xfffffe000979c268: b 0xfffffe000979c284
+ 0xfffffe000979c26c: mov w8, #0x16a0
+ 0xfffffe000979c270: add x8, x19, x8
+ 0xfffffe000979c274: ldrb w8, [x8]
+ 0xfffffe000979c278: tbz w8, #0x0, 0xfffffe000979c28c
+ 0xfffffe000979c27c: mov w8, #0x16a8
+ 0xfffffe000979c280: add x8, x19, x8
+ 0xfffffe000979c284: ldr x0, [x8]
  ... (24 changed ops total, truncated)
```
##### `0xfffffe00097a7690` → `0xfffffe000979ddbc` (498 → 498 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffe00097a771c: lsr x13, x9, #14
- 0xfffffe00097a7720: add x10, x8, #0x8e8
+ 0xfffffe000979de4c: add x10, x8, #0x8f8
  0xfffffe00097a7728: stp x9, x10, [x29, #-0x90]
- 0xfffffe00097a772c: add x9, x8, #0x8c8
- 0xfffffe00097a7730: add x8, x8, #0x8d8
+ 0xfffffe000979de58: add x9, x8, #0x8d8
+ 0xfffffe000979de5c: add x8, x8, #0x8e8
  0xfffffe00097a7734: stp x8, x9, [x29, #-0xa0]
- 0xfffffe00097a7738: mov w8, #0x1908
+ 0xfffffe000979de64: mov w8, #0x1918
  0xfffffe00097a7740: add x23, x21, #0x20
- 0xfffffe00097a7744: mov w8, #0x1928
+ 0xfffffe000979de70: mov w8, #0x1938
  0xfffffe00097a774c: add x28, x21, #0x30
- 0xfffffe00097a7750: mov w8, #0x1890
+ 0xfffffe000979de7c: mov w8, #0x18a0
  0xfffffe00097a7754: add x8, x19, x8
- 0xfffffe00097a7758: mov w9, #0x1848
+ 0xfffffe000979de84: mov w9, #0x1858
  0xfffffe00097a776c: str w9, [sp, #0x94]
- 0xfffffe00097a7770: mov w9, #0x1850
+ 0xfffffe000979de9c: mov w9, #0x1860
  0xfffffe00097a7778: str x9, [sp, #0x78]
- 0xfffffe00097a777c: mov w9, #0x1858
+ 0xfffffe000979dea8: mov w9, #0x1868
  0xfffffe00097a7784: str x9, [sp, #0x80]
- 0xfffffe00097a7788: mov w9, #0x1810
+ 0xfffffe000979deb4: mov w9, #0x1820
  0xfffffe00097a77b4: tst w12, #0x8
- 0xfffffe00097a77b8: mov w9, #0x1830
+ 0xfffffe000979dee4: mov w9, #0x1840
+ 0xfffffe000979dee8: mov w10, #0x1838
+ 0xfffffe000979deec: csel x9, x10, x9, eq
+ 0xfffffe000979def0: tst w12, #0xc
+ 0xfffffe000979def4: mov w10, #0x1830
+ 0xfffffe000979def8: csel x9, x10, x9, eq
+ 0xfffffe000979defc: tst w12, #0xe
  0xfffffe00097a77c0: csel x9, x10, x9, eq
- 0xfffffe00097a77c4: tst w12, #0xc
- 0xfffffe00097a77c8: mov w10, #0x1820
- 0xfffffe00097a77cc: csel x9, x10, x9, eq
- 0xfffffe00097a77d0: tst w12, #0xe
- 0xfffffe00097a77d4: mov w10, #0x1818
- 0xfffffe00097a77d8: csel x9, x10, x9, eq
  ... (23 changed ops total, truncated)
```
##### `0xfffffe00097a3134` → `0xfffffe00097997e0` (255 → 271 instrs — refs: '_prepareForPowerDown', 'AppleT8110DART', '(%s) %s::%s: TLIMITs clamped. Client reset required!\n')
```diff
  0xfffffe00097a316c: bl 0xfffffe00097ae8f0
- 0xfffffe00097a3170: tbz w0, #0x0, 0xfffffe00097a34bc
+ 0xfffffe000979981c: tbz w0, #0x0, 0xfffffe0009799ba8
  0xfffffe00097a3174: ldrb w8, [x19, #0xc60]
- 0xfffffe00097a3178: tbz w8, #0x0, 0xfffffe00097a34c8
+ 0xfffffe0009799824: tbz w8, #0x0, 0xfffffe0009799bb4
  0xfffffe00097a3184: ldrb w8, [x19, #0xc67]
- 0xfffffe00097a3188: tbnz w8, #0x0, 0xfffffe00097a34d4
+ 0xfffffe0009799834: tbnz w8, #0x0, 0xfffffe0009799bc0
  0xfffffe00097a31b0: bl 0xfffffe00097ae9f0
- 0xfffffe00097a31b4: cbnz w0, 0xfffffe00097a351c
+ 0xfffffe0009799860: cbnz w0, 0xfffffe0009799c08
  0xfffffe00097a3254: cmp x24, #0x4
- 0xfffffe00097a3258: b.hs 0xfffffe00097a348c
+ 0xfffffe0009799904: b.hs 0xfffffe0009799b78
  0xfffffe00097a3280: cmp x24, #0x2
- 0xfffffe00097a3284: b.hs 0xfffffe00097a3480
+ 0xfffffe0009799930: b.hs 0xfffffe0009799b6c
  0xfffffe00097a32bc: b 0xfffffe00097a32d8
- 0xfffffe00097a32c0: cbnz x24, 0xfffffe00097a3498
+ 0xfffffe000979996c: cbnz x24, 0xfffffe0009799b84
  0xfffffe00097a33a4: mov w9, #0xd46
- 0xfffffe00097a33a8: b 0xfffffe00097a3524
+ 0xfffffe0009799a54: b 0xfffffe0009799c10
  0xfffffe00097a33b0: cmp w21, w8
- 0xfffffe00097a33b4: b.hs 0xfffffe00097a34ec
+ 0xfffffe0009799a60: b.hs 0xfffffe0009799bd8
  0xfffffe00097a33b8: ldrb w8, [x19, #0xc69]
- 0xfffffe00097a33bc: tbnz w8, #0x0, 0xfffffe00097a344c
+ 0xfffffe0009799a68: tbnz w8, #0x0, 0xfffffe0009799b38
  0xfffffe00097a33c8: adrp x8, 0xfffffe000b9c5000
- 0xfffffe00097a33cc: ldr x0, [x8, #0xc80]
+ 0xfffffe0009799a78: add x8, x8, #0xba0
+ 0xfffffe0009799a7c: b 0xfffffe0009799a98
+ 0xfffffe0009799a80: mov w8, #0x16a0
+ 0xfffffe0009799a84: add x8, x19, x8
+ 0xfffffe0009799a88: ldrb w8, [x8]
+ 0xfffffe0009799a8c: tbz w8, #0x0, 0xfffffe0009799aa0
+ 0xfffffe0009799a90: mov w8, #0x16a8
+ 0xfffffe0009799a94: add x8, x19, x8
+ 0xfffffe0009799a98: ldr x0, [x8]
  ... (19 changed ops total, truncated)
```
##### `0xfffffe000979ee1c` → `0xfffffe00097952ec` (638 → 640 instrs — refs: 'start', 'AppleT8110DART', '(%s) %s::%s: Full state capture log option ignored -- requir')
```diff
  0xfffffe000979eeb4: blraa x8, x17
- 0xfffffe000979eeb8: tbz w0, #0x0, 0xfffffe000979f7a4
+ 0xfffffe0009795388: tbz w0, #0x0, 0xfffffe0009795c7c
  0xfffffe000979ef48: str x0, [x19, #0xc28]
- 0xfffffe000979ef4c: cbz x0, 0xfffffe000979f7b0
+ 0xfffffe000979541c: cbz x0, 0xfffffe0009795c88
  0xfffffe000979ef98: bl 0xfffffe00097ae8a0
- 0xfffffe000979ef9c: cbz x0, 0xfffffe000979f7bc
+ 0xfffffe000979546c: cbz x0, 0xfffffe0009795c94
  0xfffffe000979efc0: cmp w0, #0x4
- 0xfffffe000979efc4: b.ne 0xfffffe000979f7c8
+ 0xfffffe0009795494: b.ne 0xfffffe0009795ca0
  0xfffffe000979f024: bl 0xfffffe00097ae8a0
- 0xfffffe000979f028: cbz x0, 0xfffffe000979f7d4
+ 0xfffffe00097954f8: cbz x0, 0xfffffe0009795cac
  0xfffffe000979f058: ccmp w9, #0x0, #0x0, ls
- 0xfffffe000979f05c: b.ne 0xfffffe000979f7e0
+ 0xfffffe000979552c: b.ne 0xfffffe0009795cb8
  0xfffffe000979f0f4: cmp w16, w14
- 0xfffffe000979f0f8: b.ne 0xfffffe000979f764
- 0xfffffe000979f0fc: ldr w16, [x19, #0x17b0]
+ 0xfffffe00097955c8: b.ne 0xfffffe0009795c3c
+ 0xfffffe00097955cc: ldr w16, [x19, #0x17c0]
  0xfffffe000979f100: cmp w16, #0x2
- 0xfffffe000979f104: b.hs 0xfffffe000979f74c
+ 0xfffffe00097955d4: b.hs 0xfffffe0009795c24
  0xfffffe000979f108: add w3, w16, #0x1
- 0xfffffe000979f10c: str w3, [x19, #0x17b0]
+ 0xfffffe00097955dc: str w3, [x19, #0x17c0]
  0xfffffe000979f13c: cmp w16, w1
- 0xfffffe000979f140: b.ne 0xfffffe000979f764
- 0xfffffe000979f144: ldr w16, [x19, #0x16a4]
+ 0xfffffe0009795610: b.ne 0xfffffe0009795c3c
+ 0xfffffe0009795614: ldr w16, [x19, #0x16b0]
  0xfffffe000979f148: cmp w16, #0x4
- 0xfffffe000979f14c: b.hs 0xfffffe000979f734
+ 0xfffffe000979561c: b.hs 0xfffffe0009795c0c
  0xfffffe000979f150: add w3, w16, #0x1
- 0xfffffe000979f154: str w3, [x19, #0x16a4]
+ 0xfffffe0009795624: str w3, [x19, #0x16b0]
  ... (14 changed ops total, truncated)
```
##### `0xfffffe000979f814` → `0xfffffe0009795cec` (1034 → 1034 instrs — refs: 'sids', 'bypass', 'bypass-address')
```diff
  0xfffffe000979fedc: cbz x0, 0xfffffe000979fee8
- 0xfffffe000979fee0: ldr w8, [x19, #0x16a4]
+ 0xfffffe00097963b8: ldr w8, [x19, #0x16b0]
  0xfffffe000979ffb0: ldr w8, [x19, #0x14d8]
- 0xfffffe000979ffb4: ldr w9, [x19, #0x16a4]
+ 0xfffffe000979648c: ldr w9, [x19, #0x16b0]
  0xfffffe000979ffb8: add w8, w9, w8
- 0xfffffe000979ffbc: ldr w9, [x19, #0x1728]
- 0xfffffe000979ffc0: ldr w10, [x19, #0x17b0]
+ 0xfffffe0009796494: ldr w9, [x19, #0x1738]
+ 0xfffffe0009796498: ldr w10, [x19, #0x17c0]
  0xfffffe000979ffc8: add w8, w8, w9
- 0xfffffe000979ffcc: ldr w9, [x19, #0x17b4]
- 0xfffffe000979ffd0: ldr w10, [x19, #0x17b8]
+ 0xfffffe00097964a4: ldr w9, [x19, #0x17c4]
+ 0xfffffe00097964a8: ldr w10, [x19, #0x17c8]
  0xfffffe00097a03e4: bl 0xfffffe00097ae950
- 0xfffffe00097a03e8: str x0, [x19, #0x17f0]
+ 0xfffffe00097968c0: str x0, [x19, #0x1800]
  0xfffffe00097a03f8: bl 0xfffffe00097ae950
- 0xfffffe00097a03fc: str x0, [x19, #0x17f8]
+ 0xfffffe00097968d4: str x0, [x19, #0x1808]
  0xfffffe00097a040c: bl 0xfffffe00097ae950
- 0xfffffe00097a0410: str x0, [x19, #0x1800]
+ 0xfffffe00097968e8: str x0, [x19, #0x1810]
  0xfffffe00097a0420: bl 0xfffffe00097ae950
- 0xfffffe00097a0424: str x0, [x19, #0x1808]
+ 0xfffffe00097968fc: str x0, [x19, #0x1818]
  0xfffffe00097a0434: bl 0xfffffe00097ae950
- 0xfffffe00097a0438: str x0, [x19, #0x1810]
+ 0xfffffe0009796910: str x0, [x19, #0x1820]
  0xfffffe00097a0448: bl 0xfffffe00097ae950
- 0xfffffe00097a044c: str x0, [x19, #0x1818]
+ 0xfffffe0009796924: str x0, [x19, #0x1828]
  0xfffffe00097a045c: bl 0xfffffe00097ae950
- 0xfffffe00097a0460: str x0, [x19, #0x1820]
+ 0xfffffe0009796938: str x0, [x19, #0x1830]
  0xfffffe00097a0470: bl 0xfffffe00097ae950
- 0xfffffe00097a0474: str x0, [x19, #0x1828]
+ 0xfffffe000979694c: str x0, [x19, #0x1838]
  ... (14 changed ops total, truncated)
```
##### `0xfffffe00097a6b2c` → `0xfffffe000979d258` (416 → 416 instrs — refs: 'SMMU', 'DART', ' after shutdown')
```diff
  0xfffffe00097a6cd8: mov w9, #0x4000
- 0xfffffe00097a6cdc: mov w10, #0x1890
+ 0xfffffe000979d408: mov w10, #0x18a0
  0xfffffe00097a6d10: mov w9, #0x1
- 0xfffffe00097a6d14: mov w10, #0x1818
+ 0xfffffe000979d440: mov w10, #0x1828
  0xfffffe00097a6d34: mov w9, #0x2
- 0xfffffe00097a6d38: mov w10, #0x1820
+ 0xfffffe000979d464: mov w10, #0x1830
  0xfffffe00097a6d58: mov w9, #0x4
- 0xfffffe00097a6d5c: mov w10, #0x1828
+ 0xfffffe000979d488: mov w10, #0x1838
  0xfffffe00097a6d7c: mov w8, #0x1
- 0xfffffe00097a6d80: mov w10, #0x1830
+ 0xfffffe000979d4ac: mov w10, #0x1840
  0xfffffe00097a6e4c: add sp, sp, #0xc0
- 0xfffffe00097a6e50: retabsppc 0xfffffe00097a6b30
+ 0xfffffe000979d57c: retabsppc 0xfffffe000979d25c
  0xfffffe00097a6e64: mov w8, #0x1
- 0xfffffe00097a6e68: mov w10, #0x1838
+ 0xfffffe000979d594: mov w10, #0x1848
  0xfffffe00097a6e84: ldrsw x16, [x17, x16, lsl #2]
- 0xfffffe00097a6e88: adr x17, 0xfffffe00097a6e88
+ 0xfffffe000979d5b4: adr x17, 0xfffffe000979d5b4
  0xfffffe00097a6e98: mov w9, #0x20
- 0xfffffe00097a6e9c: mov w10, #0x1840
+ 0xfffffe000979d5c8: mov w10, #0x1850
  0xfffffe00097a6eb0: mov w9, #0x2000
- 0xfffffe00097a6eb4: mov w10, #0x1888
+ 0xfffffe000979d5e0: mov w10, #0x1898
  0xfffffe00097a6ec8: mov w9, #0x800
- 0xfffffe00097a6ecc: mov w10, #0x1878
+ 0xfffffe000979d5f8: mov w10, #0x1888
  0xfffffe00097a6ef4: mov w9, #0x100000
- 0xfffffe00097a6ef8: mov w10, #0x18a8
+ 0xfffffe000979d624: mov w10, #0x18b8
  0xfffffe00097a6f0c: mov w9, #0x1000
- 0xfffffe00097a6f10: mov w10, #0x1880
+ 0xfffffe000979d63c: mov w10, #0x1890
  0xfffffe00097a6f28: mov w9, #0x400
- 0xfffffe00097a6f2c: mov w10, #0x1870
+ 0xfffffe000979d658: mov w10, #0x1880
  ... (14 changed ops total, truncated)
```
##### `0xfffffe00097ace8c` → `0xfffffe00097a35b8` (7 → 15 instrs)
```diff
  0xfffffe00097ace98: adrp x8, 0xfffffe000b9c5000
- 0xfffffe00097ace9c: ldr x0, [x8, #0xc80]
+ 0xfffffe00097a35c8: add x8, x8, #0xba0
+ 0xfffffe00097a35cc: b 0xfffffe00097a35e8
+ 0xfffffe00097a35d0: mov w8, #0x16a0
+ 0xfffffe00097a35d4: add x8, x0, x8
+ 0xfffffe00097a35d8: ldrb w8, [x8]
+ 0xfffffe00097a35dc: tbz w8, #0x0, 0xfffffe00097a35f0
+ 0xfffffe00097a35e0: mov w8, #0x16a8
+ 0xfffffe00097a35e4: add x8, x0, x8
+ 0xfffffe00097a35e8: ldr x0, [x8]
```
##### `0xfffffe00097acea8` → `0xfffffe00097a35f4` (7 → 15 instrs)
```diff
  0xfffffe00097aceb4: adrp x8, 0xfffffe000b9c5000
- 0xfffffe00097aceb8: ldr x0, [x8, #0xc80]
+ 0xfffffe00097a3604: add x8, x8, #0xba0
+ 0xfffffe00097a3608: b 0xfffffe00097a3624
+ 0xfffffe00097a360c: mov w8, #0x16a0
+ 0xfffffe00097a3610: add x8, x0, x8
+ 0xfffffe00097a3614: ldrb w8, [x8]
+ 0xfffffe00097a3618: tbz w8, #0x0, 0xfffffe00097a362c
+ 0xfffffe00097a361c: mov w8, #0x16a8
+ 0xfffffe00097a3620: add x8, x0, x8
+ 0xfffffe00097a3624: ldr x0, [x8]
```
##### `0xfffffe00097ac4e8` → `0xfffffe00097a2c14` (230 → 230 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed', '/AppleT8110DART.cpp')
```diff
  0xfffffe00097ac4f8: add x29, sp, #0x20
- 0xfffffe00097ac4fc: mov w8, #0x1730
+ 0xfffffe00097a2c28: mov w8, #0x1740
  0xfffffe00097ac5a4: mov w14, #0x70
- 0xfffffe00097ac5a8: ldr w16, [x0, #0x1728]
+ 0xfffffe00097a2cd4: ldr w16, [x0, #0x1738]
  0xfffffe00097ac608: mov x3, x9
- 0xfffffe00097ac60c: ldr w16, [x0, #0x1728]
+ 0xfffffe00097a2d38: ldr w16, [x0, #0x1738]
  0xfffffe00097ac668: mov x3, x9
- 0xfffffe00097ac66c: ldr w16, [x0, #0x1728]
+ 0xfffffe00097a2d98: ldr w16, [x0, #0x1738]
  0xfffffe00097ac6c8: mov x3, x9
- 0xfffffe00097ac6cc: ldr w16, [x0, #0x1728]
+ 0xfffffe00097a2df8: ldr w16, [x0, #0x1738]
  0xfffffe00097ac728: mov x3, x9
- 0xfffffe00097ac72c: ldr w16, [x0, #0x1728]
+ 0xfffffe00097a2e58: ldr w16, [x0, #0x1738]
  0xfffffe00097ac794: orr x4, x15, x14, lsl #4
- 0xfffffe00097ac798: ldr w16, [x0, #0x1728]
+ 0xfffffe00097a2ec4: ldr w16, [x0, #0x1738]
  0xfffffe00097ac7f8: add sp, sp, #0x30
- 0xfffffe00097ac7fc: retabsppc 0xfffffe00097ac4ec
+ 0xfffffe00097a2f28: retabsppc 0xfffffe00097a2c18
```
##### `0xfffffe00097a2c80` → `0xfffffe0009799158` (128 → 128 instrs — refs: 'clock-protection-slice-index', 'dart-ungang-shared-ps', '/AppleT8110DART.cpp')
```diff
  0xfffffe00097a2c9c: movi.2d v0, #0000000000000000
+ 0xfffffe0009799178: str q0, [x0, #0x17f0]
  0xfffffe00097a2ca4: str q0, [x0, #0x17d0]
- 0xfffffe00097a2ca8: str q0, [x0, #0x17c0]
  0xfffffe00097a2cb8: mov x19, x0
- 0xfffffe00097a2cbc: ldr w8, [x0, #0x17b0]
+ 0xfffffe0009799194: ldr w8, [x0, #0x17c0]
  0xfffffe00097a2d30: ldr w9, [x19, #0x14d8]
- 0xfffffe00097a2d34: ldr w10, [x19, #0x17b0]
+ 0xfffffe000979920c: ldr w10, [x19, #0x17c0]
  0xfffffe00097a2d60: blraa x8, x16
- 0xfffffe00097a2d64: ldr w14, [x19, #0x17b0]
+ 0xfffffe000979923c: ldr w14, [x19, #0x17c0]
  0xfffffe00097a2dd0: b.ne 0xfffffe00097a2d9c
- 0xfffffe00097a2dd4: ldr w14, [x19, #0x17b0]
+ 0xfffffe00097992ac: ldr w14, [x19, #0x17c0]
  0xfffffe00097a2e40: add sp, sp, #0x50
- 0xfffffe00097a2e44: retabsppc 0xfffffe00097a2c84
+ 0xfffffe000979931c: retabsppc 0xfffffe000979915c
```
##### `0xfffffe00097a8fc8` → `0xfffffe000979f6f4` (47 → 47 instrs)
```diff
  0xfffffe00097a9004: b.lo 0xfffffe00097a8fec
- 0xfffffe00097a9008: ldr w8, [x19, #0x16a4]
+ 0xfffffe000979f734: ldr w8, [x19, #0x16b0]
  0xfffffe00097a9010: mov x20, #0x0
- 0xfffffe00097a9014: mov w9, #0x16a8
+ 0xfffffe000979f740: mov w9, #0x16b8
  0xfffffe00097a9034: str w0, [x22]
- 0xfffffe00097a9038: ldr w8, [x19, #0x16a4]
+ 0xfffffe000979f764: ldr w8, [x19, #0x16b0]
  0xfffffe00097a9044: b.lo 0xfffffe00097a901c
- 0xfffffe00097a9048: ldr w8, [x19, #0x1728]
+ 0xfffffe000979f774: ldr w8, [x19, #0x1738]
  0xfffffe00097a9060: add w20, w20, #0x1
- 0xfffffe00097a9064: ldr w8, [x19, #0x1728]
+ 0xfffffe000979f790: ldr w8, [x19, #0x1738]
  0xfffffe00097a9078: ldp x22, x21, [sp], #0x30
- 0xfffffe00097a907c: autibsppc 0xfffffe00097a8fc8
+ 0xfffffe000979f7a8: autibsppc 0xfffffe000979f6f4
```
##### `0xfffffe00097a97a8` → `0xfffffe000979fed4` (166 → 166 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed', '/AppleT8110DART.cpp')
```diff
  0xfffffe00097a97e8: stp q0, q0, [sp, #0x20]
- 0xfffffe00097a97ec: ldr w8, [x0, #0x16a4]
+ 0xfffffe000979ff18: ldr w8, [x0, #0x16b0]
  0xfffffe00097a97f4: mov x9, #0x0
- 0xfffffe00097a97f8: mov w10, #0x16a8
+ 0xfffffe000979ff24: mov w10, #0x16b8
  0xfffffe00097a9838: mov x20, #0x0
- 0xfffffe00097a983c: mov w8, #0x16a8
+ 0xfffffe000979ff68: mov w8, #0x16b8
  0xfffffe00097a9864: cbnz w0, 0xfffffe00097a9a28
- 0xfffffe00097a9868: ldr w8, [x19, #0x16a4]
+ 0xfffffe000979ff94: ldr w8, [x19, #0x16b0]
  0xfffffe00097a9980: str x8, [x9, #0x8]
- 0xfffffe00097a9984: ldr w8, [x19, #0x16a4]
+ 0xfffffe00097a00b0: ldr w8, [x19, #0x16b0]
  0xfffffe00097a99d8: add sp, sp, #0xb0
- 0xfffffe00097a99dc: retabsppc 0xfffffe00097a97ac
+ 0xfffffe00097a0108: retabsppc 0xfffffe000979fed8
```
##### `0xfffffe00097a44e8` → `0xfffffe000979abd4` (154 → 154 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe00097a45ec: b.lo 0xfffffe00097a45d4
- 0xfffffe00097a45f0: ldr w8, [x19, #0x16a4]
+ 0xfffffe000979acdc: ldr w8, [x19, #0x16b0]
  0xfffffe00097a4608: add w20, w20, #0x1
- 0xfffffe00097a460c: ldr w8, [x19, #0x16a4]
+ 0xfffffe000979acf8: ldr w8, [x19, #0x16b0]
  0xfffffe00097a4614: b.lo 0xfffffe00097a45fc
- 0xfffffe00097a4618: ldr w8, [x19, #0x1728]
+ 0xfffffe000979ad04: ldr w8, [x19, #0x1738]
  0xfffffe00097a4630: add w20, w20, #0x1
- 0xfffffe00097a4634: ldr w8, [x19, #0x1728]
+ 0xfffffe000979ad20: ldr w8, [x19, #0x1738]
  0xfffffe00097a4718: add sp, sp, #0x50
- 0xfffffe00097a471c: retabsppc 0xfffffe00097a44ec
+ 0xfffffe000979ae08: retabsppc 0xfffffe000979abd8
```
##### `0xfffffe00097a2324` → `0xfffffe00097987fc` (599 → 599 instrs — refs: 'dual-vc-llt-workaround-%d', 'filter-data-instance-%d', 'dapf-instance-%d')
```diff
  0xfffffe00097a2398: mov x8, #0x0
- 0xfffffe00097a239c: mov w9, #0x1730
+ 0xfffffe0009798874: mov w9, #0x1740
  0xfffffe00097a2420: mov x21, x0
- 0xfffffe00097a2424: ldr w8, [x19, #0x1728]
+ 0xfffffe00097988fc: ldr w8, [x19, #0x1738]
  0xfffffe00097a261c: bl 0xfffffe00097ae950
- 0xfffffe00097a2620: mov w8, #0x1730
+ 0xfffffe0009798af8: mov w8, #0x1740
  0xfffffe00097a2aec: ldp x28, x27, [sp], #0x60
- 0xfffffe00097a2af0: retabsppc 0xfffffe00097a2328
+ 0xfffffe0009798fc8: retabsppc 0xfffffe0009798800
```
##### `0xfffffe00097a9140` → `0xfffffe000979f86c` (44 → 44 instrs)
```diff
  0xfffffe00097a91a4: b.ne 0xfffffe00097a91dc
- 0xfffffe00097a91a8: ldr w8, [x19, #0x16a4]
+ 0xfffffe000979f8d4: ldr w8, [x19, #0x16b0]
  0xfffffe00097a91c0: add w20, w20, #0x1
- 0xfffffe00097a91c4: ldr w8, [x19, #0x16a4]
+ 0xfffffe000979f8f0: ldr w8, [x19, #0x16b0]
  0xfffffe00097a91d4: ldp x20, x19, [sp], #0x20
- 0xfffffe00097a91d8: retabsppc 0xfffffe00097a9144
+ 0xfffffe000979f904: retabsppc 0xfffffe000979f870
  0xfffffe00097a91e4: ldp x20, x19, [sp], #0x20
- 0xfffffe00097a91e8: autibsppc 0xfffffe00097a9144
+ 0xfffffe000979f914: autibsppc 0xfffffe000979f870
```
##### `0xfffffe00097acec4` → `0xfffffe00097a3630` (140 → 140 instrs — refs: 'still', 'not', '_gapfAssertState')
```diff
  0xfffffe00097acef8: mov x19, x0
- 0xfffffe00097acefc: ldr w8, [x0, #0x17b0]
+ 0xfffffe00097a3668: ldr w8, [x0, #0x17c0]
  0xfffffe00097acf1c: add x25, x19, x9
- 0xfffffe00097acf20: mov w9, #0x17c0
+ 0xfffffe00097a368c: mov w9, #0x17d0
  0xfffffe00097ad04c: b.lo 0xfffffe00097acf6c
- 0xfffffe00097ad050: ldr w8, [x19, #0x17b0]
+ 0xfffffe00097a37bc: ldr w8, [x19, #0x17c0]
  0xfffffe00097ad078: add sp, sp, #0xc0
- 0xfffffe00097ad07c: retabsppc 0xfffffe00097acec8
+ 0xfffffe00097a37e8: retabsppc 0xfffffe00097a3634
```
##### `0xfffffe00097a21a8` → `0xfffffe0009798680` (95 → 95 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe00097a21e8: mov x8, #0x0
- 0xfffffe00097a21ec: mov w9, #0x16a8
+ 0xfffffe00097986c4: mov w9, #0x16b8
  0xfffffe00097a2228: bl 0xfffffe00097ae950
- 0xfffffe00097a222c: mov w8, #0x16a8
+ 0xfffffe0009798704: mov w8, #0x16b8
  0xfffffe00097a22e0: add sp, sp, #0x60
- 0xfffffe00097a22e4: retabsppc 0xfffffe00097a21ac
+ 0xfffffe00097987bc: retabsppc 0xfffffe0009798684
```
##### `0xfffffe00097a7e80` → `0xfffffe000979e5ac` (139 → 139 instrs)
```diff
  0xfffffe00097a8054: str xzr, [x19, #0x68]
- 0xfffffe00097a8058: ldr w8, [x22, #0x16a4]
+ 0xfffffe000979e784: ldr w8, [x22, #0x16b0]
  0xfffffe00097a8060: mov x9, #0x0
- 0xfffffe00097a8064: mov w10, #0x16a8
+ 0xfffffe000979e790: mov w10, #0x16b8
  0xfffffe00097a80a4: ldp x24, x23, [sp], #0x40
- 0xfffffe00097a80a8: retabsppc 0xfffffe00097a7e84
+ 0xfffffe000979e7d4: retabsppc 0xfffffe000979e5b0
```
##### `0xfffffe00097a80ac` → `0xfffffe000979e7d8` (224 → 224 instrs)
```diff
  0xfffffe00097a8398: str xzr, [x19, #0x68]
- 0xfffffe00097a839c: ldr w8, [x22, #0x16a4]
+ 0xfffffe000979eac8: ldr w8, [x22, #0x16b0]
  0xfffffe00097a83a4: mov x9, #0x0
- 0xfffffe00097a83a8: mov w10, #0x16a8
+ 0xfffffe000979ead4: mov w10, #0x16b8
  0xfffffe00097a8424: ldp x26, x25, [sp], #0x50
- 0xfffffe00097a8428: retabsppc 0xfffffe00097a80b0
+ 0xfffffe000979eb54: retabsppc 0xfffffe000979e7dc
```
##### `0xfffffe00097a9a40` → `0xfffffe00097a016c` (2709 → 2709 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe00097a9a98: ldr x23, [x10]
- 0xfffffe00097a9a9c: ldr w10, [x0, #0x16a4]
+ 0xfffffe00097a01c8: ldr w10, [x0, #0x16b0]
  0xfffffe00097a9aa4: mov x8, #0x0
- 0xfffffe00097a9aa8: mov w9, #0x16a8
+ 0xfffffe00097a01d4: mov w9, #0x16b8
  0xfffffe00097ab574: add sp, sp, #0x90
- 0xfffffe00097ab578: retabsppc 0xfffffe00097a9a44
+ 0xfffffe00097a1ca4: retabsppc 0xfffffe00097a0170
```
##### `0xfffffe000979eb60` → `0xfffffe0009795030` (19 → 19 instrs — refs: 'AppleT8110DART')
```diff
  0xfffffe000979eb7c: ldr x2, [x2, #0x2f0]
- 0xfffffe000979eb80: mov w3, #0x1968
+ 0xfffffe0009795050: mov w3, #0x1978
  0xfffffe000979eba4: ldp x29, x30, [sp], #0x10
- 0xfffffe000979eba8: retabsppc 0xfffffe000979eb64
+ 0xfffffe0009795078: retabsppc 0xfffffe0009795034
```
##### `0xfffffe000979ec34` → `0xfffffe0009795104` (15 → 15 instrs)
```diff
  0xfffffe000979ec58: mov x1, x19
- 0xfffffe000979ec5c: mov w2, #0x1968
+ 0xfffffe000979512c: mov w2, #0x1978
  0xfffffe000979ec64: ldp x20, x19, [sp], #0x20
- 0xfffffe000979ec68: autibsppc 0xfffffe000979ec38
+ 0xfffffe0009795138: autibsppc 0xfffffe0009795108
```
##### `0xfffffe000979ec98` → `0xfffffe0009795168` (19 → 19 instrs — refs: 'AppleT8110DART')
```diff
  0xfffffe000979ecb4: ldr x2, [x2, #0x2f0]
- 0xfffffe000979ecb8: mov w3, #0x1968
+ 0xfffffe0009795188: mov w3, #0x1978
  0xfffffe000979ecdc: ldp x29, x30, [sp], #0x10
- 0xfffffe000979ece0: retabsppc 0xfffffe000979ec9c
+ 0xfffffe00097951b0: retabsppc 0xfffffe000979516c
```
##### `0xfffffe000979ece4` → `0xfffffe00097951b4` (27 → 27 instrs)
```diff
  0xfffffe000979ecfc: add x0, x0, #0xa88
- 0xfffffe000979ed00: mov w1, #0x1968
+ 0xfffffe00097951d0: mov w1, #0x1978
  0xfffffe000979ed48: ldp x20, x19, [sp], #0x20
- 0xfffffe000979ed4c: retabsppc 0xfffffe000979ece8
+ 0xfffffe000979521c: retabsppc 0xfffffe00097951b8
```
##### `0xfffffe00097a2134` → `0xfffffe000979860c` (16 → 16 instrs)
```diff
  0xfffffe00097a2134: bti c
- 0xfffffe00097a2138: mov w8, #0x16a8
+ 0xfffffe0009798610: mov w8, #0x16b8
  0xfffffe00097a2150: stp q0, q0, [x8]
- 0xfffffe00097a2154: ldr w8, [x0, #0x16a4]
+ 0xfffffe000979862c: ldr w8, [x0, #0x16b0]
```
##### `0xfffffe00097a2e80` → `0xfffffe0009799358` (72 → 72 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe00097a2ecc: bl 0xfffffe00097ae950
- 0xfffffe00097a2ed0: mov w8, #0x17c0
+ 0xfffffe00097993a8: mov w8, #0x17d0
  0xfffffe00097a2f5c: add sp, sp, #0x50
- 0xfffffe00097a2f60: retabsppc 0xfffffe00097a2e84
+ 0xfffffe0009799438: retabsppc 0xfffffe000979935c
```
##### `0xfffffe00097a3018` → `0xfffffe00097996c4` (71 → 71 instrs)
```diff
  0xfffffe00097a3064: ldp x22, x21, [sp], #0x30
- 0xfffffe00097a3068: autibsppc 0xfffffe00097a301c
+ 0xfffffe0009799714: autibsppc 0xfffffe00097996c8
  0xfffffe00097a3124: ldp x22, x21, [sp], #0x30
- 0xfffffe00097a3128: retabsppc 0xfffffe00097a301c
+ 0xfffffe00097997d4: retabsppc 0xfffffe00097996c8
```
##### `0xfffffe00097a35a0` → `0xfffffe0009799c8c` (53 → 53 instrs)
```diff
  0xfffffe00097a35f8: mov w10, #0x100
- 0xfffffe00097a35fc: ldr w11, [x19, #0x16a4]
+ 0xfffffe0009799ce8: ldr w11, [x19, #0x16b0]
  0xfffffe00097a366c: ldp x20, x19, [sp], #0x20
- 0xfffffe00097a3670: retabsppc 0xfffffe00097a35a4
+ 0xfffffe0009799d5c: retabsppc 0xfffffe0009799c90
```
##### `0xfffffe00097a4750` → `0xfffffe000979ae3c` (69 → 69 instrs)
```diff
  0xfffffe00097a47e4: ldp x22, x21, [sp], #0x30
- 0xfffffe00097a47e8: retabsppc 0xfffffe00097a4754
+ 0xfffffe000979aed4: retabsppc 0xfffffe000979ae40
  0xfffffe00097a4850: ldp x22, x21, [sp], #0x30
- 0xfffffe00097a4854: autibsppc 0xfffffe00097a4754
+ 0xfffffe000979af40: autibsppc 0xfffffe000979ae40
```
##### `0xfffffe00097a5978` → `0xfffffe000979c064` (19 → 19 instrs)
```diff
  0xfffffe00097a59a4: ldp x20, x19, [sp], #0x20
- 0xfffffe00097a59a8: autibsppc 0xfffffe00097a597c
+ 0xfffffe000979c094: autibsppc 0xfffffe000979c068
  0xfffffe00097a59b8: ldp x20, x19, [sp], #0x20
- 0xfffffe00097a59bc: autibsppc 0xfffffe00097a597c
+ 0xfffffe000979c0a8: autibsppc 0xfffffe000979c068
```
##### `0xfffffe00097a9604` → `0xfffffe000979fd30` (105 → 105 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed', '/AppleT8110DART.cpp')
```diff
  0xfffffe00097a9628: add x29, sp, #0x70
- 0xfffffe00097a962c: mov w8, #0x16a8
+ 0xfffffe000979fd58: mov w8, #0x16b8
  0xfffffe00097a9768: add sp, sp, #0x80
- 0xfffffe00097a976c: retabsppc 0xfffffe00097a9608
+ 0xfffffe000979fe98: retabsppc 0xfffffe000979fd34
```
##### `0xfffffe00097ac494` → `0xfffffe00097a2bc0` (21 → 21 instrs)
```diff
  0xfffffe00097ac4a4: add x29, sp, #0x10
- 0xfffffe00097ac4a8: mov w8, #0x16a8
+ 0xfffffe00097a2bd4: mov w8, #0x16b8
  0xfffffe00097ac4e0: ldp x20, x19, [sp], #0x20
- 0xfffffe00097ac4e4: retabsppc 0xfffffe00097ac498
+ 0xfffffe00097a2c10: retabsppc 0xfffffe00097a2bc4
```
##### `0xfffffe00097acbd4` → `0xfffffe00097a3300` (124 → 124 instrs — refs: '_smmuInitializeStateCapture', 'AppleT8110DART', '(%s) %s::%s: SMMU state capture %p\n')
```diff
  0xfffffe00097acbf8: mov x19, x0
- 0xfffffe00097acbfc: mov w8, #0x16a8
+ 0xfffffe00097a3328: mov w8, #0x16b8
  0xfffffe00097acd78: add sp, sp, #0x50
- 0xfffffe00097acd7c: retabsppc 0xfffffe00097acbd8
+ 0xfffffe00097a34a8: retabsppc 0xfffffe00097a3304
```
##### `0xfffffe00097acdc4` → `0xfffffe00097a34f0` (50 → 50 instrs — refs: '_apfInitializeStateCapture', 'AppleT8110DART', '(%s) %s::%s: APF state capture %p\n')
```diff
  0xfffffe00097acde8: mov x19, x0
- 0xfffffe00097acdec: mov w8, #0x1730
+ 0xfffffe00097a3518: mov w8, #0x1740
  0xfffffe00097ace84: add sp, sp, #0x50
- 0xfffffe00097ace88: retabsppc 0xfffffe00097acdc8
+ 0xfffffe00097a35b4: retabsppc 0xfffffe00097a34f4
```
##### `0xfffffe00097adc04` → `0xfffffe00097a4370` (19 → 19 instrs)
```diff
  0xfffffe00097adc04: bti c
- 0xfffffe00097adc08: ldr w10, [x0, #0x16a4]
+ 0xfffffe00097a4374: ldr w10, [x0, #0x16b0]
  0xfffffe00097adc10: mov x8, #0x0
- 0xfffffe00097adc14: mov w9, #0x16a8
+ 0xfffffe00097a4380: mov w9, #0x16b8
```
##### `0xfffffe00097adfd0` → `0xfffffe00097a473c` (21 → 21 instrs — refs: 'AppleT8110DART')
```diff
  0xfffffe00097adff4: ldr x2, [x2, #0x2f0]
- 0xfffffe00097adff8: mov w3, #0x1968
+ 0xfffffe00097a4764: mov w3, #0x1978
  0xfffffe00097ae01c: ldp x29, x30, [sp], #0x10
- 0xfffffe00097ae020: retabsppc 0xfffffe00097adfd4
+ 0xfffffe00097a478c: retabsppc 0xfffffe00097a4740
```
##### `0xfffffe000979ebb4` → `0xfffffe0009795084` (14 → 14 instrs)
```diff
  0xfffffe000979ebe4: ldp x29, x30, [sp], #0x10
- 0xfffffe000979ebe8: retabsppc 0xfffffe000979ebb8
+ 0xfffffe00097950b8: retabsppc 0xfffffe0009795088
```
##### `0xfffffe000979ebec` → `0xfffffe00097950bc` (14 → 14 instrs)
```diff
  0xfffffe000979ec1c: ldp x29, x30, [sp], #0x10
- 0xfffffe000979ec20: retabsppc 0xfffffe000979ebf0
+ 0xfffffe00097950f0: retabsppc 0xfffffe00097950c0
```
##### `0xfffffe000979ed64` → `0xfffffe0009795234` (23 → 23 instrs)
```diff
  0xfffffe000979edb8: ldp x20, x19, [sp], #0x20
- 0xfffffe000979edbc: retabsppc 0xfffffe000979ed68
+ 0xfffffe000979528c: retabsppc 0xfffffe0009795238
```
##### `0xfffffe000979edc0` → `0xfffffe0009795290` (23 → 23 instrs)
```diff
  0xfffffe000979ee14: ldp x20, x19, [sp], #0x20
- 0xfffffe000979ee18: retabsppc 0xfffffe000979edc4
+ 0xfffffe00097952e8: retabsppc 0xfffffe0009795294
```
</details>

#### Added Functions (1)

| New VA | Instrs | Referenced Strings |
| :--- | ---: | :--- |
| `0xfffffe0009799478` | `117` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |

## `com.apple.driver.AudioSharedDARTMapperProxy` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe0007dad6c0` → `0xfffffe0007da8270`
- **Semantic Strings**: `32` → `32` (+0 / -0)

### Section Deltas

| Section | Old Size | New Size | Delta |
| :--- | ---: | ---: | ---: |
| `__TEXT.__const` | `0x20` (32) | `0x20` (32) | `0` |
| `__TEXT.__cstring` | `0x8e9` (2281) | `0x8e9` (2281) | `0` |
| `__TEXT.__os_log` | `0xf8` (248) | `0xf8` (248) | `0` |
| `__TEXT_EXEC.__text` | `0x5afc` (23292) | `0x5afc` (23292) | `0` |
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

- **Functions**: `158` → `158` (`identical=99`, `changed=59`, `added=0`, `removed=0`)

#### Changed Functions

| Old VA | New VA | Instrs (Old → New) | Changed Ops | Referenced Strings |
| :--- | :--- | :---: | ---: | :--- |
| `0xfffffe000a9a4420` | `0xfffffe000a99ae80` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a9a4474` | `0xfffffe000a99aed4` | `15 → 15` | `1` | — |
| `0xfffffe000a9a44b0` | `0xfffffe000a99af10` | `15 → 15` | `1` | — |
| `0xfffffe000a9a44ec` | `0xfffffe000a99af4c` | `38 → 38` | `1` | — |
| `0xfffffe000a9a4584` | `0xfffffe000a99afe4` | `38 → 38` | `1` | — |
| `0xfffffe000a9a461c` | `0xfffffe000a99b07c` | `15 → 15` | `1` | — |
| `0xfffffe000a9a4680` | `0xfffffe000a99b0e0` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a9a46cc` | `0xfffffe000a99b12c` | `28 → 28` | `1` | — |
| `0xfffffe000a9a4750` | `0xfffffe000a99b1b0` | `24 → 24` | `1` | — |
| `0xfffffe000a9a47b0` | `0xfffffe000a99b210` | `24 → 24` | `1` | — |
| `0xfffffe000a9a4810` | `0xfffffe000a99b270` | `156 → 156` | `1` | — |
| `0xfffffe000a9a4a80` | `0xfffffe000a99b4e0` | `56 → 56` | `1` | — |
| `0xfffffe000a9a4b60` | `0xfffffe000a99b5c0` | `106 → 106` | `1` | — |
| `0xfffffe000a9a4d08` | `0xfffffe000a99b768` | `21 → 21` | `1` | — |
| `0xfffffe000a9a4d80` | `0xfffffe000a99b7e0` | `21 → 21` | `1` | — |
| `0xfffffe000a9a4dd4` | `0xfffffe000a99b834` | `18 → 18` | `1` | — |
| `0xfffffe000a9a4e1c` | `0xfffffe000a99b87c` | `15 → 15` | `1` | — |
| `0xfffffe000a9a4e60` | `0xfffffe000a99b8c0` | `21 → 21` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a9a4ec4` | `0xfffffe000a99b924` | `7 → 7` | `1` | `/Library/Caches/com.apple.xbs/E09B40F7-0D75-4ECD-B640-2994ACE89F…`, `/Library/Caches/com.apple.xbs/9DD2EDF3-46B9-4C98-9D11-A0FF7DA020…` |
| `0xfffffe000a9a4f10` | `0xfffffe000a99b970` | `51 → 51` | `1` | — |
| `0xfffffe000a9a4fdc` | `0xfffffe000a99ba3c` | `65 → 65` | `1` | — |
| `0xfffffe000a9a54cc` | `0xfffffe000a99bf2c` | `230 → 230` | `1` | — |
| `0xfffffe000a9a5bd8` | `0xfffffe000a99c638` | `210 → 210` | `1` | — |
| `0xfffffe000a9a5f20` | `0xfffffe000a99c980` | `210 → 210` | `1` | — |
| `0xfffffe000a9a6268` | `0xfffffe000a99ccc8` | `22 → 22` | `1` | — |
| `0xfffffe000a9a62c0` | `0xfffffe000a99cd20` | `29 → 29` | `1` | — |
| `0xfffffe000a9a6350` | `0xfffffe000a99cdb0` | `11 → 11` | `1` | — |
| `0xfffffe000a9a637c` | `0xfffffe000a99cddc` | `47 → 47` | `1` | — |
| `0xfffffe000a9a6438` | `0xfffffe000a99ce98` | `407 → 407` | `1` | — |
| `0xfffffe000a9a6a94` | `0xfffffe000a99d4f4` | `174 → 174` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9a6d4c` | `0xfffffe000a99d7ac` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9a6fdc` | `0xfffffe000a99da3c` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9a7278` | `0xfffffe000a99dcd8` | `139 → 139` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9a74a4` | `0xfffffe000a99df04` | `152 → 152` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a9a7810` | `0xfffffe000a99e270` | `151 → 151` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9a7a6c` | `0xfffffe000a99e4cc` | `170 → 170` | `1` | — |
| `0xfffffe000a9a7d20` | `0xfffffe000a99e780` | `95 → 95` | `1` | — |
| `0xfffffe000a9a7e9c` | `0xfffffe000a99e8fc` | `115 → 115` | `1` | — |
| `0xfffffe000a9a8074` | `0xfffffe000a99ead4` | `93 → 93` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9a81e8` | `0xfffffe000a99ec48` | `102 → 102` | `1` | — |
| `0xfffffe000a9a8380` | `0xfffffe000a99ede0` | `57 → 57` | `1` | — |
| `0xfffffe000a9a8464` | `0xfffffe000a99eec4` | `285 → 285` | `1` | — |
| `0xfffffe000a9a88d8` | `0xfffffe000a99f338` | `145 → 145` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9a8b1c` | `0xfffffe000a99f57c` | `90 → 90` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a9a8c90` | `0xfffffe000a99f6f0` | `142 → 142` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9a8ec8` | `0xfffffe000a99f928` | `89 → 89` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a9a9038` | `0xfffffe000a99fa98` | `64 → 64` | `1` | — |
| `0xfffffe000a9a9138` | `0xfffffe000a99fb98` | `89 → 89` | `1` | — |
| `0xfffffe000a9a929c` | `0xfffffe000a99fcfc` | `102 → 102` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9a9434` | `0xfffffe000a99fe94` | `101 → 101` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a9a95c8` | `0xfffffe000a9a0028` | `81 → 81` | `1` | — |
| `0xfffffe000a9a97f8` | `0xfffffe000a9a0258` | `26 → 26` | `1` | `started` |
| `0xfffffe000a9a9860` | `0xfffffe000a9a02c0` | `24 → 24` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a9a98c0` | `0xfffffe000a9a0320` | `25 → 25` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a9a9924` | `0xfffffe000a9a0384` | `26 → 26` | `1` | `!((mExclaveCommsEndpoint) == nullptr)` |
| `0xfffffe000a9a998c` | `0xfffffe000a9a03ec` | `26 → 26` | `1` | `!((mWorkLoop) == nullptr)` |
| `0xfffffe000a9a99f4` | `0xfffffe000a9a0454` | `26 → 26` | `1` | `!((provider) == nullptr)` |
| `0xfffffe000a9a9a5c` | `0xfffffe000a9a04bc` | `26 → 26` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a9a9ac4` | `0xfffffe000a9a0524` | `26 → 26` | `1` | `ret = ret == 0 ` |

<details>
<summary><i>View normalized instruction diffs (top 40 of 59)</i></summary>

##### `0xfffffe000a9a4420` → `0xfffffe000a99ae80` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a9a4464: ldp x29, x30, [sp], #0x10
- 0xfffffe000a9a4468: retabsppc 0xfffffe000a9a4424
+ 0xfffffe000a99aec8: retabsppc 0xfffffe000a99ae84
```
##### `0xfffffe000a9a4474` → `0xfffffe000a99aed4` (15 → 15 instrs)
```diff
  0xfffffe000a9a44a8: ldp x29, x30, [sp], #0x10
- 0xfffffe000a9a44ac: retabsppc 0xfffffe000a9a4478
+ 0xfffffe000a99af0c: retabsppc 0xfffffe000a99aed8
```
##### `0xfffffe000a9a44b0` → `0xfffffe000a99af10` (15 → 15 instrs)
```diff
  0xfffffe000a9a44e4: ldp x29, x30, [sp], #0x10
- 0xfffffe000a9a44e8: retabsppc 0xfffffe000a9a44b4
+ 0xfffffe000a99af48: retabsppc 0xfffffe000a99af14
```
##### `0xfffffe000a9a44ec` → `0xfffffe000a99af4c` (38 → 38 instrs)
```diff
  0xfffffe000a9a4578: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9a457c: autibsppc 0xfffffe000a9a44f0
+ 0xfffffe000a99afdc: autibsppc 0xfffffe000a99af50
```
##### `0xfffffe000a9a4584` → `0xfffffe000a99afe4` (38 → 38 instrs)
```diff
  0xfffffe000a9a4610: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9a4614: autibsppc 0xfffffe000a9a4588
+ 0xfffffe000a99b074: autibsppc 0xfffffe000a99afe8
```
##### `0xfffffe000a9a461c` → `0xfffffe000a99b07c` (15 → 15 instrs)
```diff
  0xfffffe000a9a464c: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9a4650: autibsppc 0xfffffe000a9a4620
+ 0xfffffe000a99b0b0: autibsppc 0xfffffe000a99b080
```
##### `0xfffffe000a9a4680` → `0xfffffe000a99b0e0` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a9a46c4: ldp x29, x30, [sp], #0x10
- 0xfffffe000a9a46c8: retabsppc 0xfffffe000a9a4684
+ 0xfffffe000a99b128: retabsppc 0xfffffe000a99b0e4
```
##### `0xfffffe000a9a46cc` → `0xfffffe000a99b12c` (28 → 28 instrs)
```diff
  0xfffffe000a9a4734: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9a4738: retabsppc 0xfffffe000a9a46d0
+ 0xfffffe000a99b198: retabsppc 0xfffffe000a99b130
```
##### `0xfffffe000a9a4750` → `0xfffffe000a99b1b0` (24 → 24 instrs)
```diff
  0xfffffe000a9a47a8: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9a47ac: retabsppc 0xfffffe000a9a4754
+ 0xfffffe000a99b20c: retabsppc 0xfffffe000a99b1b4
```
##### `0xfffffe000a9a47b0` → `0xfffffe000a99b210` (24 → 24 instrs)
```diff
  0xfffffe000a9a4808: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9a480c: retabsppc 0xfffffe000a9a47b4
+ 0xfffffe000a99b26c: retabsppc 0xfffffe000a99b214
```
##### `0xfffffe000a9a4810` → `0xfffffe000a99b270` (156 → 156 instrs)
```diff
  0xfffffe000a9a4a78: add sp, sp, #0x40
- 0xfffffe000a9a4a7c: retabsppc 0xfffffe000a9a4814
+ 0xfffffe000a99b4dc: retabsppc 0xfffffe000a99b274
```
##### `0xfffffe000a9a4a80` → `0xfffffe000a99b4e0` (56 → 56 instrs)
```diff
  0xfffffe000a9a4b58: add sp, sp, #0xa0
- 0xfffffe000a9a4b5c: retabsppc 0xfffffe000a9a4a84
+ 0xfffffe000a99b5bc: retabsppc 0xfffffe000a99b4e4
```
##### `0xfffffe000a9a4b60` → `0xfffffe000a99b5c0` (106 → 106 instrs)
```diff
  0xfffffe000a9a4cd8: add sp, sp, #0x70
- 0xfffffe000a9a4cdc: retabsppc 0xfffffe000a9a4b64
+ 0xfffffe000a99b73c: retabsppc 0xfffffe000a99b5c4
```
##### `0xfffffe000a9a4d08` → `0xfffffe000a99b768` (21 → 21 instrs)
```diff
  0xfffffe000a9a4d54: add sp, sp, #0x30
- 0xfffffe000a9a4d58: retabsppc 0xfffffe000a9a4d0c
+ 0xfffffe000a99b7b8: retabsppc 0xfffffe000a99b76c
```
##### `0xfffffe000a9a4d80` → `0xfffffe000a99b7e0` (21 → 21 instrs)
```diff
  0xfffffe000a9a4dcc: add sp, sp, #0x30
- 0xfffffe000a9a4dd0: retabsppc 0xfffffe000a9a4d84
+ 0xfffffe000a99b830: retabsppc 0xfffffe000a99b7e4
```
##### `0xfffffe000a9a4dd4` → `0xfffffe000a99b834` (18 → 18 instrs)
```diff
  0xfffffe000a9a4e10: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9a4e14: autibsppc 0xfffffe000a9a4dd8
+ 0xfffffe000a99b874: autibsppc 0xfffffe000a99b838
```
##### `0xfffffe000a9a4e1c` → `0xfffffe000a99b87c` (15 → 15 instrs)
```diff
  0xfffffe000a9a4e4c: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9a4e50: autibsppc 0xfffffe000a9a4e20
+ 0xfffffe000a99b8b0: autibsppc 0xfffffe000a99b880
```
##### `0xfffffe000a9a4e60` → `0xfffffe000a99b8c0` (21 → 21 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a9a4eac: ldp x29, x30, [sp], #0x10
- 0xfffffe000a9a4eb0: retabsppc 0xfffffe000a9a4e64
+ 0xfffffe000a99b910: retabsppc 0xfffffe000a99b8c4
```
##### `0xfffffe000a9a4ec4` → `0xfffffe000a99b924` (7 → 7 instrs — refs: '/Library/Caches/com.apple.xbs/E09B40F7-0D75-4ECD-B640-2994AC', '/Library/Caches/com.apple.xbs/9DD2EDF3-46B9-4C98-9D11-A0FF7D')
```diff
  0xfffffe000a9a4ec8: adrp x8, 0xfffffe0007dad000
- 0xfffffe000a9a4ecc: add x8, x8, #0xdba
+ 0xfffffe000a99b92c: add x8, x8, #0x96a
```
##### `0xfffffe000a9a4f10` → `0xfffffe000a99b970` (51 → 51 instrs)
```diff
  0xfffffe000a9a4fd0: add sp, sp, #0xf0
- 0xfffffe000a9a4fd4: retabsppc 0xfffffe000a9a4f14
+ 0xfffffe000a99ba34: retabsppc 0xfffffe000a99b974
```
##### `0xfffffe000a9a4fdc` → `0xfffffe000a99ba3c` (65 → 65 instrs)
```diff
  0xfffffe000a9a50d4: add sp, sp, #0x110
- 0xfffffe000a9a50d8: retabsppc 0xfffffe000a9a4fe0
+ 0xfffffe000a99bb38: retabsppc 0xfffffe000a99ba40
```
##### `0xfffffe000a9a54cc` → `0xfffffe000a99bf2c` (230 → 230 instrs)
```diff
  0xfffffe000a9a5854: add sp, sp, #0x150
- 0xfffffe000a9a5858: retabsppc 0xfffffe000a9a54d0
+ 0xfffffe000a99c2b8: retabsppc 0xfffffe000a99bf30
```
##### `0xfffffe000a9a5bd8` → `0xfffffe000a99c638` (210 → 210 instrs)
```diff
  0xfffffe000a9a5f10: add sp, sp, #0x130
- 0xfffffe000a9a5f14: retabsppc 0xfffffe000a9a5bdc
+ 0xfffffe000a99c974: retabsppc 0xfffffe000a99c63c
```
##### `0xfffffe000a9a5f20` → `0xfffffe000a99c980` (210 → 210 instrs)
```diff
  0xfffffe000a9a6258: add sp, sp, #0x130
- 0xfffffe000a9a625c: retabsppc 0xfffffe000a9a5f24
+ 0xfffffe000a99ccbc: retabsppc 0xfffffe000a99c984
```
##### `0xfffffe000a9a6268` → `0xfffffe000a99ccc8` (22 → 22 instrs)
```diff
  0xfffffe000a9a62b8: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9a62bc: retabsppc 0xfffffe000a9a626c
+ 0xfffffe000a99cd1c: retabsppc 0xfffffe000a99cccc
```
##### `0xfffffe000a9a62c0` → `0xfffffe000a99cd20` (29 → 29 instrs)
```diff
  0xfffffe000a9a632c: ldp x22, x21, [sp], #0x30
- 0xfffffe000a9a6330: retabsppc 0xfffffe000a9a62c4
+ 0xfffffe000a99cd90: retabsppc 0xfffffe000a99cd24
```
##### `0xfffffe000a9a6350` → `0xfffffe000a99cdb0` (11 → 11 instrs)
```diff
  0xfffffe000a9a6374: add sp, sp, #0x20
- 0xfffffe000a9a6378: retabsppc 0xfffffe000a9a6354
+ 0xfffffe000a99cdd8: retabsppc 0xfffffe000a99cdb4
```
##### `0xfffffe000a9a637c` → `0xfffffe000a99cddc` (47 → 47 instrs)
```diff
  0xfffffe000a9a6430: add sp, sp, #0x60
- 0xfffffe000a9a6434: retabsppc 0xfffffe000a9a6380
+ 0xfffffe000a99ce94: retabsppc 0xfffffe000a99cde0
```
##### `0xfffffe000a9a6438` → `0xfffffe000a99ce98` (407 → 407 instrs)
```diff
  0xfffffe000a9a6a60: add sp, sp, #0xf0
- 0xfffffe000a9a6a64: retabsppc 0xfffffe000a9a643c
+ 0xfffffe000a99d4c4: retabsppc 0xfffffe000a99ce9c
```
##### `0xfffffe000a9a6a94` → `0xfffffe000a99d4f4` (174 → 174 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a9a6d20: add sp, sp, #0x60
- 0xfffffe000a9a6d24: retabsppc 0xfffffe000a9a6a98
+ 0xfffffe000a99d784: retabsppc 0xfffffe000a99d4f8
```
##### `0xfffffe000a9a6d4c` → `0xfffffe000a99d7ac` (164 → 164 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a9a6fb0: add sp, sp, #0x60
- 0xfffffe000a9a6fb4: retabsppc 0xfffffe000a9a6d50
+ 0xfffffe000a99da14: retabsppc 0xfffffe000a99d7b0
```
##### `0xfffffe000a9a6fdc` → `0xfffffe000a99da3c` (164 → 164 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a9a7240: add sp, sp, #0x60
- 0xfffffe000a9a7244: retabsppc 0xfffffe000a9a6fe0
+ 0xfffffe000a99dca4: retabsppc 0xfffffe000a99da40
```
##### `0xfffffe000a9a7278` → `0xfffffe000a99dcd8` (139 → 139 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a9a7438: add sp, sp, #0x120
- 0xfffffe000a9a743c: retabsppc 0xfffffe000a9a727c
+ 0xfffffe000a99de9c: retabsppc 0xfffffe000a99dcdc
```
##### `0xfffffe000a9a74a4` → `0xfffffe000a99df04` (152 → 152 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffe000a9a76c0: add sp, sp, #0x130
- 0xfffffe000a9a76c4: retabsppc 0xfffffe000a9a74a8
+ 0xfffffe000a99e124: retabsppc 0xfffffe000a99df08
```
##### `0xfffffe000a9a7810` → `0xfffffe000a99e270` (151 → 151 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a9a7a30: add sp, sp, #0x120
- 0xfffffe000a9a7a34: retabsppc 0xfffffe000a9a7814
+ 0xfffffe000a99e494: retabsppc 0xfffffe000a99e274
```
##### `0xfffffe000a9a7a6c` → `0xfffffe000a99e4cc` (170 → 170 instrs)
```diff
  0xfffffe000a9a7cf0: add sp, sp, #0x140
- 0xfffffe000a9a7cf4: retabsppc 0xfffffe000a9a7a70
+ 0xfffffe000a99e754: retabsppc 0xfffffe000a99e4d0
```
##### `0xfffffe000a9a7d20` → `0xfffffe000a99e780` (95 → 95 instrs)
```diff
  0xfffffe000a9a7e88: add sp, sp, #0xf0
- 0xfffffe000a9a7e8c: retabsppc 0xfffffe000a9a7d24
+ 0xfffffe000a99e8ec: retabsppc 0xfffffe000a99e784
```
##### `0xfffffe000a9a7e9c` → `0xfffffe000a99e8fc` (115 → 115 instrs)
```diff
  0xfffffe000a9a805c: add sp, sp, #0x160
- 0xfffffe000a9a8060: retabsppc 0xfffffe000a9a7ea0
+ 0xfffffe000a99eac0: retabsppc 0xfffffe000a99e900
```
##### `0xfffffe000a9a8074` → `0xfffffe000a99ead4` (93 → 93 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a9a81bc: add sp, sp, #0x120
- 0xfffffe000a9a81c0: retabsppc 0xfffffe000a9a8078
+ 0xfffffe000a99ec20: retabsppc 0xfffffe000a99ead8
```
##### `0xfffffe000a9a81e8` → `0xfffffe000a99ec48` (102 → 102 instrs)
```diff
  0xfffffe000a9a836c: add sp, sp, #0x110
- 0xfffffe000a9a8370: retabsppc 0xfffffe000a9a81ec
+ 0xfffffe000a99edd0: retabsppc 0xfffffe000a99ec4c
```
</details>

## `com.apple.driver.IODARTFamily` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe00079ccec0` → `0xfffffe00079c8a10`
- **Semantic Strings**: `227` → `227` (+0 / -0)

### Section Deltas

| Section | Old Size | New Size | Delta |
| :--- | ---: | ---: | ---: |
| `__TEXT.__cstring` | `0x1efb` (7931) | `0x1efb` (7931) | `0` |
| `__TEXT.__const` | `0x20` (32) | `0x20` (32) | `0` |
| `__TEXT_EXEC.__text` | `0x13818` (79896) | `0x13818` (79896) | `0` |
| `__TEXT_EXEC.__auth_stubs` | `0x470` (1136) | `0x470` (1136) | `0` |
| `__DATA.__data` | `0xc8` (200) | `0xc8` (200) | `0` |
| `__DATA.__common` | `0x178` (376) | `0x178` (376) | `0` |
| `__DATA_CONST.__mod_init_func` | `0x38` (56) | `0x38` (56) | `0` |
| `__DATA_CONST.__mod_term_func` | `0x38` (56) | `0x38` (56) | `0` |
| `__DATA_CONST.__const` | `0x26d8` (9944) | `0x26d8` (9944) | `0` |
| `__DATA_CONST.__kalloc_type` | `0x400` (1024) | `0x400` (1024) | `0` |
| `__DATA_CONST.__kalloc_var` | `0x410` (1040) | `0x410` (1040) | `0` |
| `__DATA_CONST.__auth_got` | `0x238` (568) | `0x238` (568) | `0` |
| `__DATA_CONST.__got` | `0xb8` (184) | `0xb8` (184) | `0` |

### String Deltas

_No semantic string changes._
### Function Diff

- **Functions**: `398` → `398` (`identical=184`, `changed=214`, `added=0`, `removed=0`)

#### Changed Functions

| Old VA | New VA | Instrs (Old → New) | Changed Ops | Referenced Strings |
| :--- | :--- | :---: | ---: | :--- |
| `0xfffffe000a096620` | `0xfffffe000a08d030` | `280 → 280` | `7` | — |
| `0xfffffe000a0a1334` | `0xfffffe000a097d44` | `375 → 375` | `4` | `callPlatformFunction`, `IODARTMapper`, `(%s) %s::%s: passed object %p is not IODARTVMAllocator\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a0974c0` | `0xfffffe000a08ded0` | `30 → 30` | `2` | — |
| `0xfffffe000a09c4f0` | `0xfffffe000a092f00` | `95 → 95` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a09caa4` | `0xfffffe000a0934b4` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a09cb28` | `0xfffffe000a093538` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a09d034` | `0xfffffe000a093a44` | `78 → 78` | `2` | `_iomdCacheReclaimStop`, `IODARTMapper`, `(%s) %s::%s: result=%d,_reclaimScheduled=%d\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a09f5f0` | `0xfffffe000a096000` | `112 → 112` | `2` | `_iovmFree`, `IODARTMapper`, `(%s) %s::%s: free request at 0x%08x has different number of clie…`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a0a5b14` | `0xfffffe000a09c524` | `388 → 388` | `2` | `retrieveVMLimits`, `externalMethod`, `IODARTMapperClient`, `(%s) %s::%s: GetAllocations: no structure or descriptor\n` |
| `0xfffffe000a0944a0` | `0xfffffe000a08aeb0` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a0944f4` | `0xfffffe000a08af04` | `17 → 17` | `1` | `dead-mappings` |
| `0xfffffe000a094550` | `0xfffffe000a08af60` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a0945d4` | `0xfffffe000a08afe4` | `367 → 367` | `1` | `dart-options`, `smmu-options`, `manual-availability`, `relaxed-rw-protections`, +12 more |
| `0xfffffe000a094b90` | `0xfffffe000a08b5a0` | `31 → 31` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a094c0c` | `0xfffffe000a08b61c` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a094d70` | `0xfffffe000a08b780` | `45 → 45` | `1` | — |
| `0xfffffe000a094e24` | `0xfffffe000a08b834` | `13 → 13` | `1` | — |
| `0xfffffe000a094e74` | `0xfffffe000a08b884` | `39 → 39` | `1` | — |
| `0xfffffe000a094f10` | `0xfffffe000a08b920` | `60 → 60` | `1` | — |
| `0xfffffe000a095000` | `0xfffffe000a08ba10` | `39 → 39` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0950cc` | `0xfffffe000a08badc` | `209 → 209` | `1` | `pt-region-%d`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a095410` | `0xfffffe000a08be20` | `83 → 83` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a09555c` | `0xfffffe000a08bf6c` | `77 → 77` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a095690` | `0xfffffe000a08c0a0` | `109 → 109` | `1` | `%s(%d): L%u(%d) page table @ %p:\n`, `  %016llx`, `%s L%u(%d): %04X:`, `%s\n` |
| `0xfffffe000a095844` | `0xfffffe000a08c254` | `50 → 50` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a09590c` | `0xfffffe000a08c31c` | `648 → 648` | `1` | `real-time`, `l%u-tt-%u`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, +3 more |
| `0xfffffe000a096378` | `0xfffffe000a08cd88` | `57 → 57` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a0964a8` | `0xfffffe000a08ceb8` | `43 → 43` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a096578` | `0xfffffe000a08cf88` | `42 → 42` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a096a80` | `0xfffffe000a08d490` | `40 → 40` | `1` | — |
| `0xfffffe000a096b38` | `0xfffffe000a08d548` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a096c9c` | `0xfffffe000a08d6ac` | `171 → 171` | `1` | `_errorHandlerUnregister`, `IODART`, `(%s) %s::%s: client_function=%p,%p clientObject=%p,%p clientOpti…`, `/IODART.cpp`, +1 more |
| `0xfffffe000a096f84` | `0xfffffe000a08d994` | `13 → 13` | `1` | — |
| `0xfffffe000a096fb8` | `0xfffffe000a08d9c8` | `19 → 19` | `1` | — |
| `0xfffffe000a09708c` | `0xfffffe000a08da9c` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a0970e0` | `0xfffffe000a08daf0` | `14 → 14` | `1` | — |
| `0xfffffe000a097118` | `0xfffffe000a08db28` | `14 → 14` | `1` | — |
| `0xfffffe000a097160` | `0xfffffe000a08db70` | `15 → 15` | `1` | — |
| `0xfffffe000a0971c4` | `0xfffffe000a08dbd4` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a097210` | `0xfffffe000a08dc20` | `27 → 27` | `1` | — |
| `0xfffffe000a097290` | `0xfffffe000a08dca0` | `23 → 23` | `1` | — |
| `0xfffffe000a0972ec` | `0xfffffe000a08dcfc` | `23 → 23` | `1` | — |
| `0xfffffe000a097348` | `0xfffffe000a08dd58` | `27 → 27` | `1` | — |
| `0xfffffe000a0973b4` | `0xfffffe000a08ddc4` | `45 → 45` | `1` | — |
| `0xfffffe000a097468` | `0xfffffe000a08de78` | `22 → 22` | `1` | — |
| `0xfffffe000a097608` | `0xfffffe000a08e018` | `38 → 38` | `1` | `IODART`, `IODARTMapperNub` |
| `0xfffffe000a0976a0` | `0xfffffe000a08e0b0` | `12 → 12` | `1` | — |
| `0xfffffe000a0976ec` | `0xfffffe000a08e0fc` | `19 → 19` | `1` | `IODARTClient` |
| `0xfffffe000a097740` | `0xfffffe000a08e150` | `14 → 14` | `1` | — |
| `0xfffffe000a097778` | `0xfffffe000a08e188` | `14 → 14` | `1` | — |
| `0xfffffe000a0977c0` | `0xfffffe000a08e1d0` | `15 → 15` | `1` | — |
| `0xfffffe000a097824` | `0xfffffe000a08e234` | `19 → 19` | `1` | `IODARTClient` |
| `0xfffffe000a097870` | `0xfffffe000a08e280` | `27 → 27` | `1` | — |
| `0xfffffe000a0978f0` | `0xfffffe000a08e300` | `23 → 23` | `1` | — |
| `0xfffffe000a09794c` | `0xfffffe000a08e35c` | `23 → 23` | `1` | — |
| `0xfffffe000a0979b0` | `0xfffffe000a08e3c0` | `33 → 33` | `1` | — |
| `0xfffffe000a097a34` | `0xfffffe000a08e444` | `77 → 77` | `1` | `destroyMapper` |
| `0xfffffe000a097b68` | `0xfffffe000a08e578` | `32 → 32` | `1` | — |
| `0xfffffe000a097be8` | `0xfffffe000a08e5f8` | `96 → 96` | `1` | `_mapClientBuffer`, `IODARTClient`, `(%s) %s::%s: descriptor map failed\n`, `/IODARTClient.cpp`, +1 more |
| `0xfffffe000a097d68` | `0xfffffe000a08e778` | `62 → 62` | `1` | — |
| … | … | … | … | _154 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 214)</i></summary>

##### `0xfffffe000a096620` → `0xfffffe000a08d030` (280 → 280 instrs)
```diff
  0xfffffe000a0966cc: ldp x26, x25, [sp], #0x50
- 0xfffffe000a0966d0: autibsppc 0xfffffe000a096624
+ 0xfffffe000a08d0e0: autibsppc 0xfffffe000a08d034
  0xfffffe000a096718: ldp x26, x25, [sp], #0x50
- 0xfffffe000a09671c: autibsppc 0xfffffe000a096624
+ 0xfffffe000a08d12c: autibsppc 0xfffffe000a08d034
  0xfffffe000a096750: ldp x26, x25, [sp], #0x50
- 0xfffffe000a096754: retabsppc 0xfffffe000a096624
+ 0xfffffe000a08d164: retabsppc 0xfffffe000a08d034
  0xfffffe000a09683c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a096840: autibsppc 0xfffffe000a096624
+ 0xfffffe000a08d250: autibsppc 0xfffffe000a08d034
  0xfffffe000a096910: ldp x26, x25, [sp], #0x50
- 0xfffffe000a096914: autibsppc 0xfffffe000a096624
+ 0xfffffe000a08d324: autibsppc 0xfffffe000a08d034
  0xfffffe000a0969b8: ldp x26, x25, [sp], #0x50
- 0xfffffe000a0969bc: autibsppc 0xfffffe000a096624
+ 0xfffffe000a08d3cc: autibsppc 0xfffffe000a08d034
  0xfffffe000a096a6c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a096a70: autibsppc 0xfffffe000a096624
+ 0xfffffe000a08d480: autibsppc 0xfffffe000a08d034
```
##### `0xfffffe000a0a1334` → `0xfffffe000a097d44` (375 → 375 instrs — refs: 'callPlatformFunction', 'IODARTMapper', '(%s) %s::%s: passed object %p is not IODARTVMAllocator\n')
```diff
  0xfffffe000a0a1598: add sp, sp, #0x90
- 0xfffffe000a0a159c: autibsppc 0xfffffe000a0a1338
+ 0xfffffe000a097fac: autibsppc 0xfffffe000a097d48
  0xfffffe000a0a1630: add sp, sp, #0x90
- 0xfffffe000a0a1634: autibsppc 0xfffffe000a0a1338
+ 0xfffffe000a098044: autibsppc 0xfffffe000a097d48
  0xfffffe000a0a173c: add sp, sp, #0x90
- 0xfffffe000a0a1740: retabsppc 0xfffffe000a0a1338
+ 0xfffffe000a098150: retabsppc 0xfffffe000a097d48
  0xfffffe000a0a1780: add sp, sp, #0x90
- 0xfffffe000a0a1784: autibsppc 0xfffffe000a0a1338
+ 0xfffffe000a098194: autibsppc 0xfffffe000a097d48
```
##### `0xfffffe000a0974c0` → `0xfffffe000a08ded0` (30 → 30 instrs)
```diff
  0xfffffe000a0974f8: ldp x22, x21, [sp], #0x30
- 0xfffffe000a0974fc: retabsppc 0xfffffe000a0974c4
+ 0xfffffe000a08df0c: retabsppc 0xfffffe000a08ded4
  0xfffffe000a097524: ldp x22, x21, [sp], #0x30
- 0xfffffe000a097528: autibsppc 0xfffffe000a0974c4
+ 0xfffffe000a08df38: autibsppc 0xfffffe000a08ded4
```
##### `0xfffffe000a09c4f0` → `0xfffffe000a092f00` (95 → 95 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a09c53c: add sp, sp, #0x40
- 0xfffffe000a09c540: retabsppc 0xfffffe000a09c4f4
+ 0xfffffe000a092f50: retabsppc 0xfffffe000a092f04
  0xfffffe000a09c608: add sp, sp, #0x40
- 0xfffffe000a09c60c: autibsppc 0xfffffe000a09c4f4
+ 0xfffffe000a09301c: autibsppc 0xfffffe000a092f04
```
##### `0xfffffe000a09caa4` → `0xfffffe000a0934b4` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a09cae8: add sp, sp, #0x40
- 0xfffffe000a09caec: autibsppc 0xfffffe000a09caa8
+ 0xfffffe000a0934fc: autibsppc 0xfffffe000a0934b8
  0xfffffe000a09cafc: add sp, sp, #0x40
- 0xfffffe000a09cb00: retabsppc 0xfffffe000a09caa8
+ 0xfffffe000a093510: retabsppc 0xfffffe000a0934b8
```
##### `0xfffffe000a09cb28` → `0xfffffe000a093538` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a09cb6c: add sp, sp, #0x40
- 0xfffffe000a09cb70: autibsppc 0xfffffe000a09cb2c
+ 0xfffffe000a093580: autibsppc 0xfffffe000a09353c
  0xfffffe000a09cb80: add sp, sp, #0x40
- 0xfffffe000a09cb84: retabsppc 0xfffffe000a09cb2c
+ 0xfffffe000a093594: retabsppc 0xfffffe000a09353c
```
##### `0xfffffe000a09d034` → `0xfffffe000a093a44` (78 → 78 instrs — refs: '_iomdCacheReclaimStop', 'IODARTMapper', '(%s) %s::%s: result=%d,_reclaimScheduled=%d\n')
```diff
  0xfffffe000a09d0fc: add sp, sp, #0x50
- 0xfffffe000a09d100: retabsppc 0xfffffe000a09d038
+ 0xfffffe000a093b10: retabsppc 0xfffffe000a093a48
  0xfffffe000a09d13c: add sp, sp, #0x50
- 0xfffffe000a09d140: autibsppc 0xfffffe000a09d038
+ 0xfffffe000a093b50: autibsppc 0xfffffe000a093a48
```
##### `0xfffffe000a09f5f0` → `0xfffffe000a096000` (112 → 112 instrs — refs: '_iovmFree', 'IODARTMapper', '(%s) %s::%s: free request at 0x%08x has different number of ')
```diff
  0xfffffe000a09f6c8: add sp, sp, #0xa0
- 0xfffffe000a09f6cc: autibsppc 0xfffffe000a09f5f4
+ 0xfffffe000a0960dc: autibsppc 0xfffffe000a096004
  0xfffffe000a09f784: add sp, sp, #0xa0
- 0xfffffe000a09f788: retabsppc 0xfffffe000a09f5f4
+ 0xfffffe000a096198: retabsppc 0xfffffe000a096004
```
##### `0xfffffe000a0a5b14` → `0xfffffe000a09c524` (388 → 388 instrs — refs: 'retrieveVMLimits', 'externalMethod', 'IODARTMapperClient')
```diff
  0xfffffe000a0a5f30: add sp, sp, #0xa0
- 0xfffffe000a0a5f34: autibsppc 0xfffffe000a0a5b18
+ 0xfffffe000a09c944: autibsppc 0xfffffe000a09c528
  0xfffffe000a0a5f7c: add sp, sp, #0xa0
- 0xfffffe000a0a5f80: retabsppc 0xfffffe000a0a5b18
+ 0xfffffe000a09c990: retabsppc 0xfffffe000a09c528
```
##### `0xfffffe000a0944a0` → `0xfffffe000a08aeb0` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a0944e4: ldp x29, x30, [sp], #0x10
- 0xfffffe000a0944e8: retabsppc 0xfffffe000a0944a4
+ 0xfffffe000a08aef8: retabsppc 0xfffffe000a08aeb4
```
##### `0xfffffe000a0944f4` → `0xfffffe000a08af04` (17 → 17 instrs — refs: 'dead-mappings')
```diff
  0xfffffe000a094530: ldp x29, x30, [sp], #0x10
- 0xfffffe000a094534: retabsppc 0xfffffe000a0944f8
+ 0xfffffe000a08af44: retabsppc 0xfffffe000a08af08
```
##### `0xfffffe000a094550` → `0xfffffe000a08af60` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a094594: ldp x29, x30, [sp], #0x10
- 0xfffffe000a094598: retabsppc 0xfffffe000a094554
+ 0xfffffe000a08afa8: retabsppc 0xfffffe000a08af64
```
##### `0xfffffe000a0945d4` → `0xfffffe000a08afe4` (367 → 367 instrs — refs: 'dart-options', 'smmu-options', 'manual-availability')
```diff
  0xfffffe000a094ae4: add sp, sp, #0x60
- 0xfffffe000a094ae8: retabsppc 0xfffffe000a0945d8
+ 0xfffffe000a08b4f8: retabsppc 0xfffffe000a08afe8
```
##### `0xfffffe000a094b90` → `0xfffffe000a08b5a0` (31 → 31 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a094bd4: add sp, sp, #0x30
- 0xfffffe000a094bd8: retabsppc 0xfffffe000a094b94
+ 0xfffffe000a08b5e8: retabsppc 0xfffffe000a08b5a4
```
##### `0xfffffe000a094c0c` → `0xfffffe000a08b61c` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a094d38: add sp, sp, #0x50
- 0xfffffe000a094d3c: autibsppc 0xfffffe000a094c10
+ 0xfffffe000a08b74c: autibsppc 0xfffffe000a08b620
```
##### `0xfffffe000a094d70` → `0xfffffe000a08b780` (45 → 45 instrs)
```diff
  0xfffffe000a094e1c: ldp x22, x21, [sp], #0x30
- 0xfffffe000a094e20: retabsppc 0xfffffe000a094d74
+ 0xfffffe000a08b830: retabsppc 0xfffffe000a08b784
```
##### `0xfffffe000a094e24` → `0xfffffe000a08b834` (13 → 13 instrs)
```diff
  0xfffffe000a094e50: ldp x20, x19, [sp], #0x20
- 0xfffffe000a094e54: retabsppc 0xfffffe000a094e28
+ 0xfffffe000a08b864: retabsppc 0xfffffe000a08b838
```
##### `0xfffffe000a094e74` → `0xfffffe000a08b884` (39 → 39 instrs)
```diff
  0xfffffe000a094f04: ldp x22, x21, [sp], #0x30
- 0xfffffe000a094f08: autibsppc 0xfffffe000a094e74
+ 0xfffffe000a08b918: autibsppc 0xfffffe000a08b884
```
##### `0xfffffe000a094f10` → `0xfffffe000a08b920` (60 → 60 instrs)
```diff
  0xfffffe000a094ff8: ldp x22, x21, [sp], #0x30
- 0xfffffe000a094ffc: retabsppc 0xfffffe000a094f14
+ 0xfffffe000a08ba0c: retabsppc 0xfffffe000a08b924
```
##### `0xfffffe000a095000` → `0xfffffe000a08ba10` (39 → 39 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a095070: add sp, sp, #0x40
- 0xfffffe000a095074: retabsppc 0xfffffe000a095004
+ 0xfffffe000a08ba84: retabsppc 0xfffffe000a08ba14
```
##### `0xfffffe000a0950cc` → `0xfffffe000a08badc` (209 → 209 instrs — refs: 'pt-region-%d', '/IODART.cpp', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a095374: add sp, sp, #0x110
- 0xfffffe000a095378: retabsppc 0xfffffe000a0950d0
+ 0xfffffe000a08bd88: retabsppc 0xfffffe000a08bae0
```
##### `0xfffffe000a095410` → `0xfffffe000a08be20` (83 → 83 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a095524: add sp, sp, #0x30
- 0xfffffe000a095528: retabsppc 0xfffffe000a095414
+ 0xfffffe000a08bf38: retabsppc 0xfffffe000a08be24
```
##### `0xfffffe000a09555c` → `0xfffffe000a08bf6c` (77 → 77 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a095634: add sp, sp, #0x70
- 0xfffffe000a095638: retabsppc 0xfffffe000a095560
+ 0xfffffe000a08c048: retabsppc 0xfffffe000a08bf70
```
##### `0xfffffe000a095690` → `0xfffffe000a08c0a0` (109 → 109 instrs — refs: '%s(%d): L%u(%d) page table @ %p:\n', '  %016llx', '%s L%u(%d): %04X:')
```diff
  0xfffffe000a095758: add sp, sp, #0x1a0
- 0xfffffe000a09575c: retabsppc 0xfffffe000a095694
+ 0xfffffe000a08c16c: retabsppc 0xfffffe000a08c0a4
```
##### `0xfffffe000a095844` → `0xfffffe000a08c254` (50 → 50 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a0958bc: add sp, sp, #0x30
- 0xfffffe000a0958c0: retabsppc 0xfffffe000a095848
+ 0xfffffe000a08c2d0: retabsppc 0xfffffe000a08c258
```
##### `0xfffffe000a09590c` → `0xfffffe000a08c31c` (648 → 648 instrs — refs: 'real-time', 'l%u-tt-%u', '/IODART.cpp')
```diff
  0xfffffe000a096260: add sp, sp, #0x130
- 0xfffffe000a096264: retabsppc 0xfffffe000a095910
+ 0xfffffe000a08cc74: retabsppc 0xfffffe000a08c320
```
##### `0xfffffe000a096378` → `0xfffffe000a08cd88` (57 → 57 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a09640c: add sp, sp, #0x30
- 0xfffffe000a096410: retabsppc 0xfffffe000a09637c
+ 0xfffffe000a08ce20: retabsppc 0xfffffe000a08cd8c
```
##### `0xfffffe000a0964a8` → `0xfffffe000a08ceb8` (43 → 43 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a096528: add sp, sp, #0x40
- 0xfffffe000a09652c: retabsppc 0xfffffe000a0964ac
+ 0xfffffe000a08cf3c: retabsppc 0xfffffe000a08cebc
```
##### `0xfffffe000a096578` → `0xfffffe000a08cf88` (42 → 42 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0965e8: add sp, sp, #0x40
- 0xfffffe000a0965ec: autibsppc 0xfffffe000a09657c
+ 0xfffffe000a08cffc: autibsppc 0xfffffe000a08cf8c
```
##### `0xfffffe000a096a80` → `0xfffffe000a08d490` (40 → 40 instrs)
```diff
  0xfffffe000a096b18: ldp x24, x23, [sp], #0x40
- 0xfffffe000a096b1c: retabsppc 0xfffffe000a096a84
+ 0xfffffe000a08d52c: retabsppc 0xfffffe000a08d494
```
##### `0xfffffe000a096b38` → `0xfffffe000a08d548` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a096c70: add sp, sp, #0x70
- 0xfffffe000a096c74: retabsppc 0xfffffe000a096b3c
+ 0xfffffe000a08d684: retabsppc 0xfffffe000a08d54c
```
##### `0xfffffe000a096c9c` → `0xfffffe000a08d6ac` (171 → 171 instrs — refs: '_errorHandlerUnregister', 'IODART', '(%s) %s::%s: client_function=%p,%p clientObject=%p,%p client')
```diff
  0xfffffe000a096f0c: add sp, sp, #0xd0
- 0xfffffe000a096f10: retabsppc 0xfffffe000a096ca0
+ 0xfffffe000a08d920: retabsppc 0xfffffe000a08d6b0
```
##### `0xfffffe000a096f84` → `0xfffffe000a08d994` (13 → 13 instrs)
```diff
  0xfffffe000a096fb0: add sp, sp, #0x20
- 0xfffffe000a096fb4: retabsppc 0xfffffe000a096f88
+ 0xfffffe000a08d9c4: retabsppc 0xfffffe000a08d998
```
##### `0xfffffe000a096fb8` → `0xfffffe000a08d9c8` (19 → 19 instrs)
```diff
  0xfffffe000a096ffc: ldp x20, x19, [sp], #0x20
- 0xfffffe000a097000: retabsppc 0xfffffe000a096fbc
+ 0xfffffe000a08da10: retabsppc 0xfffffe000a08d9cc
```
##### `0xfffffe000a09708c` → `0xfffffe000a08da9c` (19 → 19 instrs — refs: 'IODARTMapperNub')
```diff
  0xfffffe000a0970d0: ldp x29, x30, [sp], #0x10
- 0xfffffe000a0970d4: retabsppc 0xfffffe000a097090
+ 0xfffffe000a08dae4: retabsppc 0xfffffe000a08daa0
```
##### `0xfffffe000a0970e0` → `0xfffffe000a08daf0` (14 → 14 instrs)
```diff
  0xfffffe000a097110: ldp x29, x30, [sp], #0x10
- 0xfffffe000a097114: retabsppc 0xfffffe000a0970e4
+ 0xfffffe000a08db24: retabsppc 0xfffffe000a08daf4
```
##### `0xfffffe000a097118` → `0xfffffe000a08db28` (14 → 14 instrs)
```diff
  0xfffffe000a097148: ldp x29, x30, [sp], #0x10
- 0xfffffe000a09714c: retabsppc 0xfffffe000a09711c
+ 0xfffffe000a08db5c: retabsppc 0xfffffe000a08db2c
```
##### `0xfffffe000a097160` → `0xfffffe000a08db70` (15 → 15 instrs)
```diff
  0xfffffe000a097190: ldp x20, x19, [sp], #0x20
- 0xfffffe000a097194: autibsppc 0xfffffe000a097164
+ 0xfffffe000a08dba4: autibsppc 0xfffffe000a08db74
```
##### `0xfffffe000a0971c4` → `0xfffffe000a08dbd4` (19 → 19 instrs — refs: 'IODARTMapperNub')
```diff
  0xfffffe000a097208: ldp x29, x30, [sp], #0x10
- 0xfffffe000a09720c: retabsppc 0xfffffe000a0971c8
+ 0xfffffe000a08dc1c: retabsppc 0xfffffe000a08dbd8
```
##### `0xfffffe000a097210` → `0xfffffe000a08dc20` (27 → 27 instrs)
```diff
  0xfffffe000a097274: ldp x20, x19, [sp], #0x20
- 0xfffffe000a097278: retabsppc 0xfffffe000a097214
+ 0xfffffe000a08dc88: retabsppc 0xfffffe000a08dc24
```
</details>
