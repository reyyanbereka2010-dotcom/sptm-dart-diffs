# DART High-Level Diff: 27.2 beta 4 (24B5110a) → 27.2 RC (24B115)

## Kext Overview

| Kext | Status | Functions (Old → New) | Changed / Added / Removed | Strings (+/-) |
| :--- | :--- | :---: | :---: | :---: |
| `com.apple.driver.AppleT8110DART` | `changed` | `171 → 172` | `85 / +1 / -0` | `+1 / -1` |
| `com.apple.driver.AudioSharedDARTMapperProxy` | `changed` | `158 → 158` | `59 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.IODARTFamily` | `changed` | `398 → 398` | `214 / +0 / -0` | `+0 / -0` |

## `com.apple.driver.AppleT8110DART` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe00077a89e0` → `0xfffffe00077a44c0`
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
| `0xfffffe00097a66c4` | `0xfffffe000979cdb0` | `125 → 141` | `24` | `/AppleT8110DART.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097a8290` | `0xfffffe000979e9bc` | `498 → 498` | `23` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `unknown`, +1 more |
| `0xfffffe00097a3d34` | `0xfffffe000979a3e0` | `255 → 271` | `19` | `_prepareForPowerDown`, `AppleT8110DART`, `(%s) %s::%s: TLIMITs clamped. Client reset required!\n`, `/AppleT8110DART.h`, +4 more |
| `0xfffffe000979fa1c` | `0xfffffe0009795eec` | `638 → 640` | `14` | `start`, `AppleT8110DART`, `(%s) %s::%s: Full state capture log option ignored -- requires l…`, `dart-id`, +8 more |
| `0xfffffe00097a0414` | `0xfffffe00097968ec` | `1034 → 1034` | `14` | `sids`, `bypass`, `bypass-address`, `pio-granularity`, +53 more |
| `0xfffffe00097a772c` | `0xfffffe000979de58` | `416 → 416` | `14` | `SMMU`, `DART`, ` after shutdown`, `_fatalException`, +28 more |
| `0xfffffe00097ada8c` | `0xfffffe00097a41b8` | `7 → 15` | `9` | — |
| `0xfffffe00097adaa8` | `0xfffffe00097a41f4` | `7 → 15` | `9` | — |
| `0xfffffe00097ad0e8` | `0xfffffe00097a3814` | `230 → 230` | `8` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleT8110DART.cpp` |
| `0xfffffe00097a3880` | `0xfffffe0009799d58` | `128 → 128` | `7` | `clock-protection-slice-index`, `dart-ungang-shared-ps`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097a9bc8` | `0xfffffe00097a02f4` | `47 → 47` | `6` | — |
| `0xfffffe00097aa3a8` | `0xfffffe00097a0ad4` | `166 → 166` | `6` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleT8110DART.cpp` |
| `0xfffffe00097a50e8` | `0xfffffe000979b7d4` | `154 → 154` | `5` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097a2f24` | `0xfffffe00097993fc` | `599 → 599` | `4` | `dual-vc-llt-workaround-%d`, `filter-data-instance-%d`, `dapf-instance-%d`, `allow-dram-apf-slices-%d`, +7 more |
| `0xfffffe00097a9d40` | `0xfffffe00097a046c` | `44 → 44` | `4` | — |
| `0xfffffe00097adac4` | `0xfffffe00097a4230` | `140 → 140` | `4` | `still`, `not`, `_gapfAssertState`, `AppleT8110DART`, +5 more |
| `0xfffffe00097a2da8` | `0xfffffe0009799280` | `95 → 95` | `3` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097a8a80` | `0xfffffe000979f1ac` | `139 → 139` | `3` | — |
| `0xfffffe00097a8cac` | `0xfffffe000979f3d8` | `224 → 224` | `3` | — |
| `0xfffffe00097aa640` | `0xfffffe00097a0d6c` | `2709 → 2709` | `3` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000979f760` | `0xfffffe0009795c30` | `19 → 19` | `2` | `AppleT8110DART` |
| `0xfffffe000979f834` | `0xfffffe0009795d04` | `15 → 15` | `2` | — |
| `0xfffffe000979f898` | `0xfffffe0009795d68` | `19 → 19` | `2` | `AppleT8110DART` |
| `0xfffffe000979f8e4` | `0xfffffe0009795db4` | `27 → 27` | `2` | — |
| `0xfffffe00097a2d34` | `0xfffffe000979920c` | `16 → 16` | `2` | — |
| `0xfffffe00097a3a80` | `0xfffffe0009799f58` | `72 → 72` | `2` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097a3c18` | `0xfffffe000979a2c4` | `71 → 71` | `2` | — |
| `0xfffffe00097a41a0` | `0xfffffe000979a88c` | `53 → 53` | `2` | — |
| `0xfffffe00097a5350` | `0xfffffe000979ba3c` | `69 → 69` | `2` | — |
| `0xfffffe00097a6578` | `0xfffffe000979cc64` | `19 → 19` | `2` | — |
| `0xfffffe00097aa204` | `0xfffffe00097a0930` | `105 → 105` | `2` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleT8110DART.cpp` |
| `0xfffffe00097ad094` | `0xfffffe00097a37c0` | `21 → 21` | `2` | — |
| `0xfffffe00097ad7d4` | `0xfffffe00097a3f00` | `124 → 124` | `2` | `_smmuInitializeStateCapture`, `AppleT8110DART`, `(%s) %s::%s: SMMU state capture %p\n`, `/AppleT8110DART.cpp`, +1 more |
| `0xfffffe00097ad9c4` | `0xfffffe00097a40f0` | `50 → 50` | `2` | `_apfInitializeStateCapture`, `AppleT8110DART`, `(%s) %s::%s: APF state capture %p\n` |
| `0xfffffe00097ae804` | `0xfffffe00097a4f70` | `19 → 19` | `2` | — |
| `0xfffffe00097aebd0` | `0xfffffe00097a533c` | `21 → 21` | `2` | `AppleT8110DART` |
| `0xfffffe000979f7b4` | `0xfffffe0009795c84` | `14 → 14` | `1` | — |
| `0xfffffe000979f7ec` | `0xfffffe0009795cbc` | `14 → 14` | `1` | — |
| `0xfffffe000979f964` | `0xfffffe0009795e34` | `23 → 23` | `1` | — |
| `0xfffffe000979f9c0` | `0xfffffe0009795e90` | `23 → 23` | `1` | — |
| `0xfffffe00097a143c` | `0xfffffe0009797914` | `1446 → 1446` | `1` | `protection-granularity`, `vm-size`, `vm-base`, `vm-alignment`, +23 more |
| `0xfffffe00097a2ad4` | `0xfffffe0009798fac` | `152 → 152` | `1` | `dart-tunables-instance-%d`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097a3bb4` | `0xfffffe000979a260` | `25 → 25` | `1` | — |
| `0xfffffe00097a4130` | `0xfffffe000979a81c` | `28 → 28` | `1` | — |
| `0xfffffe00097a4274` | `0xfffffe000979a960` | `85 → 85` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097a460c` | `0xfffffe000979acf8` | `74 → 74` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097a4734` | `0xfffffe000979ae20` | `168 → 168` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097a49d4` | `0xfffffe000979b0c0` | `90 → 90` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097a4b3c` | `0xfffffe000979b228` | `109 → 109` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `"%s: failed to create dynamic SID %u for mapper %p: 0x%x" @%s:%d` |
| `0xfffffe00097a4cf0` | `0xfffffe000979b3dc` | `140 → 140` | `1` | `AppleT8110DART.cpp`, `"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffe00097a4f20` | `0xfffffe000979b60c` | `43 → 43` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `"%s: Unsupported DART version %x" @%s:%d` |
| `0xfffffe00097a4fe0` | `0xfffffe000979b6cc` | `35 → 35` | `1` | — |
| `0xfffffe00097a506c` | `0xfffffe000979b758` | `31 → 31` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097a5464` | `0xfffffe000979bb50` | `40 → 40` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097a5504` | `0xfffffe000979bbf0` | `144 → 144` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe00097a57a8` | `0xfffffe000979be94` | `177 → 177` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe00097a5a6c` | `0xfffffe000979c158` | `189 → 189` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `(%s) %s:%u: VERIFY failed`, +2 more |
| `0xfffffe00097a5d60` | `0xfffffe000979c44c` | `110 → 110` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe00097a5f18` | `0xfffffe000979c604` | `65 → 65` | `1` | — |
| `0xfffffe00097a6038` | `0xfffffe000979c724` | `75 → 75` | `1` | `%s-%d`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| … | … | … | … | _25 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 85)</i></summary>

##### `0xfffffe00097a66c4` → `0xfffffe000979cdb0` (125 → 141 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: VERIFY failed', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe00097a66e8: ldrb w8, [x0, #0xc60]
- 0xfffffe00097a66ec: tbz w8, #0x0, 0xfffffe00097a6870
+ 0xfffffe000979cdd8: tbz w8, #0x0, 0xfffffe000979cf9c
  0xfffffe00097a66f4: bl 0xfffffe00097af4f0
- 0xfffffe00097a66f8: tbz w0, #0x0, 0xfffffe00097a687c
+ 0xfffffe000979cde4: tbz w0, #0x0, 0xfffffe000979cfa8
  0xfffffe00097a66fc: ldrb w8, [x19, #0xc66]
- 0xfffffe00097a6700: tbz w8, #0x0, 0xfffffe00097a6888
+ 0xfffffe000979cdec: tbz w8, #0x0, 0xfffffe000979cfb4
  0xfffffe00097a6710: ldrb w8, [x19, #0xc64]
- 0xfffffe00097a6714: tbz w8, #0x0, 0xfffffe00097a682c
+ 0xfffffe000979ce00: tbz w8, #0x0, 0xfffffe000979cf58
  0xfffffe00097a6718: ldrb w8, [x19, #0xc6d]
- 0xfffffe00097a671c: tbz w8, #0x0, 0xfffffe00097a6730
+ 0xfffffe000979ce08: tbz w8, #0x0, 0xfffffe000979ce18
  0xfffffe00097a6720: adrp x8, 0xfffffe000b975000
- 0xfffffe00097a6724: ldr x0, [x8, #0xcd0]
+ 0xfffffe000979ce10: add x8, x8, #0xbf0
+ 0xfffffe000979ce14: b 0xfffffe000979ce30
+ 0xfffffe000979ce18: mov w8, #0x16a0
+ 0xfffffe000979ce1c: add x8, x19, x8
+ 0xfffffe000979ce20: ldrb w8, [x8]
+ 0xfffffe000979ce24: tbz w8, #0x0, 0xfffffe000979ce3c
+ 0xfffffe000979ce28: mov w8, #0x16a8
+ 0xfffffe000979ce2c: add x8, x19, x8
+ 0xfffffe000979ce30: ldr x0, [x8]
  0xfffffe00097a6744: bl 0xfffffe00097af5f0
- 0xfffffe00097a6748: cbnz w0, 0xfffffe00097a6894
+ 0xfffffe000979ce54: cbnz w0, 0xfffffe000979cfc0
  0xfffffe00097a6754: adrp x8, 0xfffffe000b975000
- 0xfffffe00097a6758: ldr x0, [x8, #0xcd0]
+ 0xfffffe000979ce64: add x8, x8, #0xbf0
+ 0xfffffe000979ce68: b 0xfffffe000979ce84
+ 0xfffffe000979ce6c: mov w8, #0x16a0
+ 0xfffffe000979ce70: add x8, x19, x8
+ 0xfffffe000979ce74: ldrb w8, [x8]
+ 0xfffffe000979ce78: tbz w8, #0x0, 0xfffffe000979ce8c
+ 0xfffffe000979ce7c: mov w8, #0x16a8
+ 0xfffffe000979ce80: add x8, x19, x8
+ 0xfffffe000979ce84: ldr x0, [x8]
  ... (24 changed ops total, truncated)
```
##### `0xfffffe00097a8290` → `0xfffffe000979e9bc` (498 → 498 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffe00097a831c: lsr x13, x9, #14
- 0xfffffe00097a8320: add x10, x8, #0x8e8
+ 0xfffffe000979ea4c: add x10, x8, #0x8f8
  0xfffffe00097a8328: stp x9, x10, [x29, #-0x90]
- 0xfffffe00097a832c: add x9, x8, #0x8c8
- 0xfffffe00097a8330: add x8, x8, #0x8d8
+ 0xfffffe000979ea58: add x9, x8, #0x8d8
+ 0xfffffe000979ea5c: add x8, x8, #0x8e8
  0xfffffe00097a8334: stp x8, x9, [x29, #-0xa0]
- 0xfffffe00097a8338: mov w8, #0x1908
+ 0xfffffe000979ea64: mov w8, #0x1918
  0xfffffe00097a8340: add x23, x21, #0x20
- 0xfffffe00097a8344: mov w8, #0x1928
+ 0xfffffe000979ea70: mov w8, #0x1938
  0xfffffe00097a834c: add x28, x21, #0x30
- 0xfffffe00097a8350: mov w8, #0x1890
+ 0xfffffe000979ea7c: mov w8, #0x18a0
  0xfffffe00097a8354: add x8, x19, x8
- 0xfffffe00097a8358: mov w9, #0x1848
+ 0xfffffe000979ea84: mov w9, #0x1858
  0xfffffe00097a836c: str w9, [sp, #0x94]
- 0xfffffe00097a8370: mov w9, #0x1850
+ 0xfffffe000979ea9c: mov w9, #0x1860
  0xfffffe00097a8378: str x9, [sp, #0x78]
- 0xfffffe00097a837c: mov w9, #0x1858
+ 0xfffffe000979eaa8: mov w9, #0x1868
  0xfffffe00097a8384: str x9, [sp, #0x80]
- 0xfffffe00097a8388: mov w9, #0x1810
+ 0xfffffe000979eab4: mov w9, #0x1820
  0xfffffe00097a83b4: tst w12, #0x8
- 0xfffffe00097a83b8: mov w9, #0x1830
+ 0xfffffe000979eae4: mov w9, #0x1840
+ 0xfffffe000979eae8: mov w10, #0x1838
+ 0xfffffe000979eaec: csel x9, x10, x9, eq
+ 0xfffffe000979eaf0: tst w12, #0xc
+ 0xfffffe000979eaf4: mov w10, #0x1830
+ 0xfffffe000979eaf8: csel x9, x10, x9, eq
+ 0xfffffe000979eafc: tst w12, #0xe
  0xfffffe00097a83c0: csel x9, x10, x9, eq
- 0xfffffe00097a83c4: tst w12, #0xc
- 0xfffffe00097a83c8: mov w10, #0x1820
- 0xfffffe00097a83cc: csel x9, x10, x9, eq
- 0xfffffe00097a83d0: tst w12, #0xe
- 0xfffffe00097a83d4: mov w10, #0x1818
- 0xfffffe00097a83d8: csel x9, x10, x9, eq
  ... (23 changed ops total, truncated)
```
##### `0xfffffe00097a3d34` → `0xfffffe000979a3e0` (255 → 271 instrs — refs: '_prepareForPowerDown', 'AppleT8110DART', '(%s) %s::%s: TLIMITs clamped. Client reset required!\n')
```diff
  0xfffffe00097a3d6c: bl 0xfffffe00097af4f0
- 0xfffffe00097a3d70: tbz w0, #0x0, 0xfffffe00097a40bc
+ 0xfffffe000979a41c: tbz w0, #0x0, 0xfffffe000979a7a8
  0xfffffe00097a3d74: ldrb w8, [x19, #0xc60]
- 0xfffffe00097a3d78: tbz w8, #0x0, 0xfffffe00097a40c8
+ 0xfffffe000979a424: tbz w8, #0x0, 0xfffffe000979a7b4
  0xfffffe00097a3d84: ldrb w8, [x19, #0xc67]
- 0xfffffe00097a3d88: tbnz w8, #0x0, 0xfffffe00097a40d4
+ 0xfffffe000979a434: tbnz w8, #0x0, 0xfffffe000979a7c0
  0xfffffe00097a3db0: bl 0xfffffe00097af5f0
- 0xfffffe00097a3db4: cbnz w0, 0xfffffe00097a411c
+ 0xfffffe000979a460: cbnz w0, 0xfffffe000979a808
  0xfffffe00097a3e54: cmp x24, #0x4
- 0xfffffe00097a3e58: b.hs 0xfffffe00097a408c
+ 0xfffffe000979a504: b.hs 0xfffffe000979a778
  0xfffffe00097a3e80: cmp x24, #0x2
- 0xfffffe00097a3e84: b.hs 0xfffffe00097a4080
+ 0xfffffe000979a530: b.hs 0xfffffe000979a76c
  0xfffffe00097a3ebc: b 0xfffffe00097a3ed8
- 0xfffffe00097a3ec0: cbnz x24, 0xfffffe00097a4098
+ 0xfffffe000979a56c: cbnz x24, 0xfffffe000979a784
  0xfffffe00097a3fa4: mov w9, #0xd46
- 0xfffffe00097a3fa8: b 0xfffffe00097a4124
+ 0xfffffe000979a654: b 0xfffffe000979a810
  0xfffffe00097a3fb0: cmp w21, w8
- 0xfffffe00097a3fb4: b.hs 0xfffffe00097a40ec
+ 0xfffffe000979a660: b.hs 0xfffffe000979a7d8
  0xfffffe00097a3fb8: ldrb w8, [x19, #0xc69]
- 0xfffffe00097a3fbc: tbnz w8, #0x0, 0xfffffe00097a404c
+ 0xfffffe000979a668: tbnz w8, #0x0, 0xfffffe000979a738
  0xfffffe00097a3fc8: adrp x8, 0xfffffe000b975000
- 0xfffffe00097a3fcc: ldr x0, [x8, #0xcd0]
+ 0xfffffe000979a678: add x8, x8, #0xbf0
+ 0xfffffe000979a67c: b 0xfffffe000979a698
+ 0xfffffe000979a680: mov w8, #0x16a0
+ 0xfffffe000979a684: add x8, x19, x8
+ 0xfffffe000979a688: ldrb w8, [x8]
+ 0xfffffe000979a68c: tbz w8, #0x0, 0xfffffe000979a6a0
+ 0xfffffe000979a690: mov w8, #0x16a8
+ 0xfffffe000979a694: add x8, x19, x8
+ 0xfffffe000979a698: ldr x0, [x8]
  ... (19 changed ops total, truncated)
```
##### `0xfffffe000979fa1c` → `0xfffffe0009795eec` (638 → 640 instrs — refs: 'start', 'AppleT8110DART', '(%s) %s::%s: Full state capture log option ignored -- requir')
```diff
  0xfffffe000979fab4: blraa x8, x17
- 0xfffffe000979fab8: tbz w0, #0x0, 0xfffffe00097a03a4
+ 0xfffffe0009795f88: tbz w0, #0x0, 0xfffffe000979687c
  0xfffffe000979fb48: str x0, [x19, #0xc28]
- 0xfffffe000979fb4c: cbz x0, 0xfffffe00097a03b0
+ 0xfffffe000979601c: cbz x0, 0xfffffe0009796888
  0xfffffe000979fb98: bl 0xfffffe00097af4a0
- 0xfffffe000979fb9c: cbz x0, 0xfffffe00097a03bc
+ 0xfffffe000979606c: cbz x0, 0xfffffe0009796894
  0xfffffe000979fbc0: cmp w0, #0x4
- 0xfffffe000979fbc4: b.ne 0xfffffe00097a03c8
+ 0xfffffe0009796094: b.ne 0xfffffe00097968a0
  0xfffffe000979fc24: bl 0xfffffe00097af4a0
- 0xfffffe000979fc28: cbz x0, 0xfffffe00097a03d4
+ 0xfffffe00097960f8: cbz x0, 0xfffffe00097968ac
  0xfffffe000979fc58: ccmp w9, #0x0, #0x0, ls
- 0xfffffe000979fc5c: b.ne 0xfffffe00097a03e0
+ 0xfffffe000979612c: b.ne 0xfffffe00097968b8
  0xfffffe000979fcf4: cmp w16, w14
- 0xfffffe000979fcf8: b.ne 0xfffffe00097a0364
- 0xfffffe000979fcfc: ldr w16, [x19, #0x17b0]
+ 0xfffffe00097961c8: b.ne 0xfffffe000979683c
+ 0xfffffe00097961cc: ldr w16, [x19, #0x17c0]
  0xfffffe000979fd00: cmp w16, #0x2
- 0xfffffe000979fd04: b.hs 0xfffffe00097a034c
+ 0xfffffe00097961d4: b.hs 0xfffffe0009796824
  0xfffffe000979fd08: add w3, w16, #0x1
- 0xfffffe000979fd0c: str w3, [x19, #0x17b0]
+ 0xfffffe00097961dc: str w3, [x19, #0x17c0]
  0xfffffe000979fd3c: cmp w16, w1
- 0xfffffe000979fd40: b.ne 0xfffffe00097a0364
- 0xfffffe000979fd44: ldr w16, [x19, #0x16a4]
+ 0xfffffe0009796210: b.ne 0xfffffe000979683c
+ 0xfffffe0009796214: ldr w16, [x19, #0x16b0]
  0xfffffe000979fd48: cmp w16, #0x4
- 0xfffffe000979fd4c: b.hs 0xfffffe00097a0334
+ 0xfffffe000979621c: b.hs 0xfffffe000979680c
  0xfffffe000979fd50: add w3, w16, #0x1
- 0xfffffe000979fd54: str w3, [x19, #0x16a4]
+ 0xfffffe0009796224: str w3, [x19, #0x16b0]
  ... (14 changed ops total, truncated)
```
##### `0xfffffe00097a0414` → `0xfffffe00097968ec` (1034 → 1034 instrs — refs: 'sids', 'bypass', 'bypass-address')
```diff
  0xfffffe00097a0adc: cbz x0, 0xfffffe00097a0ae8
- 0xfffffe00097a0ae0: ldr w8, [x19, #0x16a4]
+ 0xfffffe0009796fb8: ldr w8, [x19, #0x16b0]
  0xfffffe00097a0bb0: ldr w8, [x19, #0x14d8]
- 0xfffffe00097a0bb4: ldr w9, [x19, #0x16a4]
+ 0xfffffe000979708c: ldr w9, [x19, #0x16b0]
  0xfffffe00097a0bb8: add w8, w9, w8
- 0xfffffe00097a0bbc: ldr w9, [x19, #0x1728]
- 0xfffffe00097a0bc0: ldr w10, [x19, #0x17b0]
+ 0xfffffe0009797094: ldr w9, [x19, #0x1738]
+ 0xfffffe0009797098: ldr w10, [x19, #0x17c0]
  0xfffffe00097a0bc8: add w8, w8, w9
- 0xfffffe00097a0bcc: ldr w9, [x19, #0x17b4]
- 0xfffffe00097a0bd0: ldr w10, [x19, #0x17b8]
+ 0xfffffe00097970a4: ldr w9, [x19, #0x17c4]
+ 0xfffffe00097970a8: ldr w10, [x19, #0x17c8]
  0xfffffe00097a0fe4: bl 0xfffffe00097af550
- 0xfffffe00097a0fe8: str x0, [x19, #0x17f0]
+ 0xfffffe00097974c0: str x0, [x19, #0x1800]
  0xfffffe00097a0ff8: bl 0xfffffe00097af550
- 0xfffffe00097a0ffc: str x0, [x19, #0x17f8]
+ 0xfffffe00097974d4: str x0, [x19, #0x1808]
  0xfffffe00097a100c: bl 0xfffffe00097af550
- 0xfffffe00097a1010: str x0, [x19, #0x1800]
+ 0xfffffe00097974e8: str x0, [x19, #0x1810]
  0xfffffe00097a1020: bl 0xfffffe00097af550
- 0xfffffe00097a1024: str x0, [x19, #0x1808]
+ 0xfffffe00097974fc: str x0, [x19, #0x1818]
  0xfffffe00097a1034: bl 0xfffffe00097af550
- 0xfffffe00097a1038: str x0, [x19, #0x1810]
+ 0xfffffe0009797510: str x0, [x19, #0x1820]
  0xfffffe00097a1048: bl 0xfffffe00097af550
- 0xfffffe00097a104c: str x0, [x19, #0x1818]
+ 0xfffffe0009797524: str x0, [x19, #0x1828]
  0xfffffe00097a105c: bl 0xfffffe00097af550
- 0xfffffe00097a1060: str x0, [x19, #0x1820]
+ 0xfffffe0009797538: str x0, [x19, #0x1830]
  0xfffffe00097a1070: bl 0xfffffe00097af550
- 0xfffffe00097a1074: str x0, [x19, #0x1828]
+ 0xfffffe000979754c: str x0, [x19, #0x1838]
  ... (14 changed ops total, truncated)
```
##### `0xfffffe00097a772c` → `0xfffffe000979de58` (416 → 416 instrs — refs: 'SMMU', 'DART', ' after shutdown')
```diff
  0xfffffe00097a78d8: mov w9, #0x4000
- 0xfffffe00097a78dc: mov w10, #0x1890
+ 0xfffffe000979e008: mov w10, #0x18a0
  0xfffffe00097a7910: mov w9, #0x1
- 0xfffffe00097a7914: mov w10, #0x1818
+ 0xfffffe000979e040: mov w10, #0x1828
  0xfffffe00097a7934: mov w9, #0x2
- 0xfffffe00097a7938: mov w10, #0x1820
+ 0xfffffe000979e064: mov w10, #0x1830
  0xfffffe00097a7958: mov w9, #0x4
- 0xfffffe00097a795c: mov w10, #0x1828
+ 0xfffffe000979e088: mov w10, #0x1838
  0xfffffe00097a797c: mov w8, #0x1
- 0xfffffe00097a7980: mov w10, #0x1830
+ 0xfffffe000979e0ac: mov w10, #0x1840
  0xfffffe00097a7a4c: add sp, sp, #0xc0
- 0xfffffe00097a7a50: retabsppc 0xfffffe00097a7730
+ 0xfffffe000979e17c: retabsppc 0xfffffe000979de5c
  0xfffffe00097a7a64: mov w8, #0x1
- 0xfffffe00097a7a68: mov w10, #0x1838
+ 0xfffffe000979e194: mov w10, #0x1848
  0xfffffe00097a7a84: ldrsw x16, [x17, x16, lsl #2]
- 0xfffffe00097a7a88: adr x17, 0xfffffe00097a7a88
+ 0xfffffe000979e1b4: adr x17, 0xfffffe000979e1b4
  0xfffffe00097a7a98: mov w9, #0x20
- 0xfffffe00097a7a9c: mov w10, #0x1840
+ 0xfffffe000979e1c8: mov w10, #0x1850
  0xfffffe00097a7ab0: mov w9, #0x2000
- 0xfffffe00097a7ab4: mov w10, #0x1888
+ 0xfffffe000979e1e0: mov w10, #0x1898
  0xfffffe00097a7ac8: mov w9, #0x800
- 0xfffffe00097a7acc: mov w10, #0x1878
+ 0xfffffe000979e1f8: mov w10, #0x1888
  0xfffffe00097a7af4: mov w9, #0x100000
- 0xfffffe00097a7af8: mov w10, #0x18a8
+ 0xfffffe000979e224: mov w10, #0x18b8
  0xfffffe00097a7b0c: mov w9, #0x1000
- 0xfffffe00097a7b10: mov w10, #0x1880
+ 0xfffffe000979e23c: mov w10, #0x1890
  0xfffffe00097a7b28: mov w9, #0x400
- 0xfffffe00097a7b2c: mov w10, #0x1870
+ 0xfffffe000979e258: mov w10, #0x1880
  ... (14 changed ops total, truncated)
```
##### `0xfffffe00097ada8c` → `0xfffffe00097a41b8` (7 → 15 instrs)
```diff
  0xfffffe00097ada98: adrp x8, 0xfffffe000b975000
- 0xfffffe00097ada9c: ldr x0, [x8, #0xcd0]
+ 0xfffffe00097a41c8: add x8, x8, #0xbf0
+ 0xfffffe00097a41cc: b 0xfffffe00097a41e8
+ 0xfffffe00097a41d0: mov w8, #0x16a0
+ 0xfffffe00097a41d4: add x8, x0, x8
+ 0xfffffe00097a41d8: ldrb w8, [x8]
+ 0xfffffe00097a41dc: tbz w8, #0x0, 0xfffffe00097a41f0
+ 0xfffffe00097a41e0: mov w8, #0x16a8
+ 0xfffffe00097a41e4: add x8, x0, x8
+ 0xfffffe00097a41e8: ldr x0, [x8]
```
##### `0xfffffe00097adaa8` → `0xfffffe00097a41f4` (7 → 15 instrs)
```diff
  0xfffffe00097adab4: adrp x8, 0xfffffe000b975000
- 0xfffffe00097adab8: ldr x0, [x8, #0xcd0]
+ 0xfffffe00097a4204: add x8, x8, #0xbf0
+ 0xfffffe00097a4208: b 0xfffffe00097a4224
+ 0xfffffe00097a420c: mov w8, #0x16a0
+ 0xfffffe00097a4210: add x8, x0, x8
+ 0xfffffe00097a4214: ldrb w8, [x8]
+ 0xfffffe00097a4218: tbz w8, #0x0, 0xfffffe00097a422c
+ 0xfffffe00097a421c: mov w8, #0x16a8
+ 0xfffffe00097a4220: add x8, x0, x8
+ 0xfffffe00097a4224: ldr x0, [x8]
```
##### `0xfffffe00097ad0e8` → `0xfffffe00097a3814` (230 → 230 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed', '/AppleT8110DART.cpp')
```diff
  0xfffffe00097ad0f8: add x29, sp, #0x20
- 0xfffffe00097ad0fc: mov w8, #0x1730
+ 0xfffffe00097a3828: mov w8, #0x1740
  0xfffffe00097ad1a4: mov w14, #0x70
- 0xfffffe00097ad1a8: ldr w16, [x0, #0x1728]
+ 0xfffffe00097a38d4: ldr w16, [x0, #0x1738]
  0xfffffe00097ad208: mov x3, x9
- 0xfffffe00097ad20c: ldr w16, [x0, #0x1728]
+ 0xfffffe00097a3938: ldr w16, [x0, #0x1738]
  0xfffffe00097ad268: mov x3, x9
- 0xfffffe00097ad26c: ldr w16, [x0, #0x1728]
+ 0xfffffe00097a3998: ldr w16, [x0, #0x1738]
  0xfffffe00097ad2c8: mov x3, x9
- 0xfffffe00097ad2cc: ldr w16, [x0, #0x1728]
+ 0xfffffe00097a39f8: ldr w16, [x0, #0x1738]
  0xfffffe00097ad328: mov x3, x9
- 0xfffffe00097ad32c: ldr w16, [x0, #0x1728]
+ 0xfffffe00097a3a58: ldr w16, [x0, #0x1738]
  0xfffffe00097ad394: orr x4, x15, x14, lsl #4
- 0xfffffe00097ad398: ldr w16, [x0, #0x1728]
+ 0xfffffe00097a3ac4: ldr w16, [x0, #0x1738]
  0xfffffe00097ad3f8: add sp, sp, #0x30
- 0xfffffe00097ad3fc: retabsppc 0xfffffe00097ad0ec
+ 0xfffffe00097a3b28: retabsppc 0xfffffe00097a3818
```
##### `0xfffffe00097a3880` → `0xfffffe0009799d58` (128 → 128 instrs — refs: 'clock-protection-slice-index', 'dart-ungang-shared-ps', '/AppleT8110DART.cpp')
```diff
  0xfffffe00097a389c: movi.2d v0, #0000000000000000
+ 0xfffffe0009799d78: str q0, [x0, #0x17f0]
  0xfffffe00097a38a4: str q0, [x0, #0x17d0]
- 0xfffffe00097a38a8: str q0, [x0, #0x17c0]
  0xfffffe00097a38b8: mov x19, x0
- 0xfffffe00097a38bc: ldr w8, [x0, #0x17b0]
+ 0xfffffe0009799d94: ldr w8, [x0, #0x17c0]
  0xfffffe00097a3930: ldr w9, [x19, #0x14d8]
- 0xfffffe00097a3934: ldr w10, [x19, #0x17b0]
+ 0xfffffe0009799e0c: ldr w10, [x19, #0x17c0]
  0xfffffe00097a3960: blraa x8, x16
- 0xfffffe00097a3964: ldr w14, [x19, #0x17b0]
+ 0xfffffe0009799e3c: ldr w14, [x19, #0x17c0]
  0xfffffe00097a39d0: b.ne 0xfffffe00097a399c
- 0xfffffe00097a39d4: ldr w14, [x19, #0x17b0]
+ 0xfffffe0009799eac: ldr w14, [x19, #0x17c0]
  0xfffffe00097a3a40: add sp, sp, #0x50
- 0xfffffe00097a3a44: retabsppc 0xfffffe00097a3884
+ 0xfffffe0009799f1c: retabsppc 0xfffffe0009799d5c
```
##### `0xfffffe00097a9bc8` → `0xfffffe00097a02f4` (47 → 47 instrs)
```diff
  0xfffffe00097a9c04: b.lo 0xfffffe00097a9bec
- 0xfffffe00097a9c08: ldr w8, [x19, #0x16a4]
+ 0xfffffe00097a0334: ldr w8, [x19, #0x16b0]
  0xfffffe00097a9c10: mov x20, #0x0
- 0xfffffe00097a9c14: mov w9, #0x16a8
+ 0xfffffe00097a0340: mov w9, #0x16b8
  0xfffffe00097a9c34: str w0, [x22]
- 0xfffffe00097a9c38: ldr w8, [x19, #0x16a4]
+ 0xfffffe00097a0364: ldr w8, [x19, #0x16b0]
  0xfffffe00097a9c44: b.lo 0xfffffe00097a9c1c
- 0xfffffe00097a9c48: ldr w8, [x19, #0x1728]
+ 0xfffffe00097a0374: ldr w8, [x19, #0x1738]
  0xfffffe00097a9c60: add w20, w20, #0x1
- 0xfffffe00097a9c64: ldr w8, [x19, #0x1728]
+ 0xfffffe00097a0390: ldr w8, [x19, #0x1738]
  0xfffffe00097a9c78: ldp x22, x21, [sp], #0x30
- 0xfffffe00097a9c7c: autibsppc 0xfffffe00097a9bc8
+ 0xfffffe00097a03a8: autibsppc 0xfffffe00097a02f4
```
##### `0xfffffe00097aa3a8` → `0xfffffe00097a0ad4` (166 → 166 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed', '/AppleT8110DART.cpp')
```diff
  0xfffffe00097aa3e8: stp q0, q0, [sp, #0x20]
- 0xfffffe00097aa3ec: ldr w8, [x0, #0x16a4]
+ 0xfffffe00097a0b18: ldr w8, [x0, #0x16b0]
  0xfffffe00097aa3f4: mov x9, #0x0
- 0xfffffe00097aa3f8: mov w10, #0x16a8
+ 0xfffffe00097a0b24: mov w10, #0x16b8
  0xfffffe00097aa438: mov x20, #0x0
- 0xfffffe00097aa43c: mov w8, #0x16a8
+ 0xfffffe00097a0b68: mov w8, #0x16b8
  0xfffffe00097aa464: cbnz w0, 0xfffffe00097aa628
- 0xfffffe00097aa468: ldr w8, [x19, #0x16a4]
+ 0xfffffe00097a0b94: ldr w8, [x19, #0x16b0]
  0xfffffe00097aa580: str x8, [x9, #0x8]
- 0xfffffe00097aa584: ldr w8, [x19, #0x16a4]
+ 0xfffffe00097a0cb0: ldr w8, [x19, #0x16b0]
  0xfffffe00097aa5d8: add sp, sp, #0xb0
- 0xfffffe00097aa5dc: retabsppc 0xfffffe00097aa3ac
+ 0xfffffe00097a0d08: retabsppc 0xfffffe00097a0ad8
```
##### `0xfffffe00097a50e8` → `0xfffffe000979b7d4` (154 → 154 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe00097a51ec: b.lo 0xfffffe00097a51d4
- 0xfffffe00097a51f0: ldr w8, [x19, #0x16a4]
+ 0xfffffe000979b8dc: ldr w8, [x19, #0x16b0]
  0xfffffe00097a5208: add w20, w20, #0x1
- 0xfffffe00097a520c: ldr w8, [x19, #0x16a4]
+ 0xfffffe000979b8f8: ldr w8, [x19, #0x16b0]
  0xfffffe00097a5214: b.lo 0xfffffe00097a51fc
- 0xfffffe00097a5218: ldr w8, [x19, #0x1728]
+ 0xfffffe000979b904: ldr w8, [x19, #0x1738]
  0xfffffe00097a5230: add w20, w20, #0x1
- 0xfffffe00097a5234: ldr w8, [x19, #0x1728]
+ 0xfffffe000979b920: ldr w8, [x19, #0x1738]
  0xfffffe00097a5318: add sp, sp, #0x50
- 0xfffffe00097a531c: retabsppc 0xfffffe00097a50ec
+ 0xfffffe000979ba08: retabsppc 0xfffffe000979b7d8
```
##### `0xfffffe00097a2f24` → `0xfffffe00097993fc` (599 → 599 instrs — refs: 'dual-vc-llt-workaround-%d', 'filter-data-instance-%d', 'dapf-instance-%d')
```diff
  0xfffffe00097a2f98: mov x8, #0x0
- 0xfffffe00097a2f9c: mov w9, #0x1730
+ 0xfffffe0009799474: mov w9, #0x1740
  0xfffffe00097a3020: mov x21, x0
- 0xfffffe00097a3024: ldr w8, [x19, #0x1728]
+ 0xfffffe00097994fc: ldr w8, [x19, #0x1738]
  0xfffffe00097a321c: bl 0xfffffe00097af550
- 0xfffffe00097a3220: mov w8, #0x1730
+ 0xfffffe00097996f8: mov w8, #0x1740
  0xfffffe00097a36ec: ldp x28, x27, [sp], #0x60
- 0xfffffe00097a36f0: retabsppc 0xfffffe00097a2f28
+ 0xfffffe0009799bc8: retabsppc 0xfffffe0009799400
```
##### `0xfffffe00097a9d40` → `0xfffffe00097a046c` (44 → 44 instrs)
```diff
  0xfffffe00097a9da4: b.ne 0xfffffe00097a9ddc
- 0xfffffe00097a9da8: ldr w8, [x19, #0x16a4]
+ 0xfffffe00097a04d4: ldr w8, [x19, #0x16b0]
  0xfffffe00097a9dc0: add w20, w20, #0x1
- 0xfffffe00097a9dc4: ldr w8, [x19, #0x16a4]
+ 0xfffffe00097a04f0: ldr w8, [x19, #0x16b0]
  0xfffffe00097a9dd4: ldp x20, x19, [sp], #0x20
- 0xfffffe00097a9dd8: retabsppc 0xfffffe00097a9d44
+ 0xfffffe00097a0504: retabsppc 0xfffffe00097a0470
  0xfffffe00097a9de4: ldp x20, x19, [sp], #0x20
- 0xfffffe00097a9de8: autibsppc 0xfffffe00097a9d44
+ 0xfffffe00097a0514: autibsppc 0xfffffe00097a0470
```
##### `0xfffffe00097adac4` → `0xfffffe00097a4230` (140 → 140 instrs — refs: 'still', 'not', '_gapfAssertState')
```diff
  0xfffffe00097adaf8: mov x19, x0
- 0xfffffe00097adafc: ldr w8, [x0, #0x17b0]
+ 0xfffffe00097a4268: ldr w8, [x0, #0x17c0]
  0xfffffe00097adb1c: add x25, x19, x9
- 0xfffffe00097adb20: mov w9, #0x17c0
+ 0xfffffe00097a428c: mov w9, #0x17d0
  0xfffffe00097adc4c: b.lo 0xfffffe00097adb6c
- 0xfffffe00097adc50: ldr w8, [x19, #0x17b0]
+ 0xfffffe00097a43bc: ldr w8, [x19, #0x17c0]
  0xfffffe00097adc78: add sp, sp, #0xc0
- 0xfffffe00097adc7c: retabsppc 0xfffffe00097adac8
+ 0xfffffe00097a43e8: retabsppc 0xfffffe00097a4234
```
##### `0xfffffe00097a2da8` → `0xfffffe0009799280` (95 → 95 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe00097a2de8: mov x8, #0x0
- 0xfffffe00097a2dec: mov w9, #0x16a8
+ 0xfffffe00097992c4: mov w9, #0x16b8
  0xfffffe00097a2e28: bl 0xfffffe00097af550
- 0xfffffe00097a2e2c: mov w8, #0x16a8
+ 0xfffffe0009799304: mov w8, #0x16b8
  0xfffffe00097a2ee0: add sp, sp, #0x60
- 0xfffffe00097a2ee4: retabsppc 0xfffffe00097a2dac
+ 0xfffffe00097993bc: retabsppc 0xfffffe0009799284
```
##### `0xfffffe00097a8a80` → `0xfffffe000979f1ac` (139 → 139 instrs)
```diff
  0xfffffe00097a8c54: str xzr, [x19, #0x68]
- 0xfffffe00097a8c58: ldr w8, [x22, #0x16a4]
+ 0xfffffe000979f384: ldr w8, [x22, #0x16b0]
  0xfffffe00097a8c60: mov x9, #0x0
- 0xfffffe00097a8c64: mov w10, #0x16a8
+ 0xfffffe000979f390: mov w10, #0x16b8
  0xfffffe00097a8ca4: ldp x24, x23, [sp], #0x40
- 0xfffffe00097a8ca8: retabsppc 0xfffffe00097a8a84
+ 0xfffffe000979f3d4: retabsppc 0xfffffe000979f1b0
```
##### `0xfffffe00097a8cac` → `0xfffffe000979f3d8` (224 → 224 instrs)
```diff
  0xfffffe00097a8f98: str xzr, [x19, #0x68]
- 0xfffffe00097a8f9c: ldr w8, [x22, #0x16a4]
+ 0xfffffe000979f6c8: ldr w8, [x22, #0x16b0]
  0xfffffe00097a8fa4: mov x9, #0x0
- 0xfffffe00097a8fa8: mov w10, #0x16a8
+ 0xfffffe000979f6d4: mov w10, #0x16b8
  0xfffffe00097a9024: ldp x26, x25, [sp], #0x50
- 0xfffffe00097a9028: retabsppc 0xfffffe00097a8cb0
+ 0xfffffe000979f754: retabsppc 0xfffffe000979f3dc
```
##### `0xfffffe00097aa640` → `0xfffffe00097a0d6c` (2709 → 2709 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe00097aa698: ldr x23, [x10]
- 0xfffffe00097aa69c: ldr w10, [x0, #0x16a4]
+ 0xfffffe00097a0dc8: ldr w10, [x0, #0x16b0]
  0xfffffe00097aa6a4: mov x8, #0x0
- 0xfffffe00097aa6a8: mov w9, #0x16a8
+ 0xfffffe00097a0dd4: mov w9, #0x16b8
  0xfffffe00097ac174: add sp, sp, #0x90
- 0xfffffe00097ac178: retabsppc 0xfffffe00097aa644
+ 0xfffffe00097a28a4: retabsppc 0xfffffe00097a0d70
```
##### `0xfffffe000979f760` → `0xfffffe0009795c30` (19 → 19 instrs — refs: 'AppleT8110DART')
```diff
  0xfffffe000979f77c: ldr x2, [x2, #0x4a8]
- 0xfffffe000979f780: mov w3, #0x1968
+ 0xfffffe0009795c50: mov w3, #0x1978
  0xfffffe000979f7a4: ldp x29, x30, [sp], #0x10
- 0xfffffe000979f7a8: retabsppc 0xfffffe000979f764
+ 0xfffffe0009795c78: retabsppc 0xfffffe0009795c34
```
##### `0xfffffe000979f834` → `0xfffffe0009795d04` (15 → 15 instrs)
```diff
  0xfffffe000979f858: mov x1, x19
- 0xfffffe000979f85c: mov w2, #0x1968
+ 0xfffffe0009795d2c: mov w2, #0x1978
  0xfffffe000979f864: ldp x20, x19, [sp], #0x20
- 0xfffffe000979f868: autibsppc 0xfffffe000979f838
+ 0xfffffe0009795d38: autibsppc 0xfffffe0009795d08
```
##### `0xfffffe000979f898` → `0xfffffe0009795d68` (19 → 19 instrs — refs: 'AppleT8110DART')
```diff
  0xfffffe000979f8b4: ldr x2, [x2, #0x4a8]
- 0xfffffe000979f8b8: mov w3, #0x1968
+ 0xfffffe0009795d88: mov w3, #0x1978
  0xfffffe000979f8dc: ldp x29, x30, [sp], #0x10
- 0xfffffe000979f8e0: retabsppc 0xfffffe000979f89c
+ 0xfffffe0009795db0: retabsppc 0xfffffe0009795d6c
```
##### `0xfffffe000979f8e4` → `0xfffffe0009795db4` (27 → 27 instrs)
```diff
  0xfffffe000979f8fc: add x0, x0, #0xc40
- 0xfffffe000979f900: mov w1, #0x1968
+ 0xfffffe0009795dd0: mov w1, #0x1978
  0xfffffe000979f948: ldp x20, x19, [sp], #0x20
- 0xfffffe000979f94c: retabsppc 0xfffffe000979f8e8
+ 0xfffffe0009795e1c: retabsppc 0xfffffe0009795db8
```
##### `0xfffffe00097a2d34` → `0xfffffe000979920c` (16 → 16 instrs)
```diff
  0xfffffe00097a2d34: bti c
- 0xfffffe00097a2d38: mov w8, #0x16a8
+ 0xfffffe0009799210: mov w8, #0x16b8
  0xfffffe00097a2d50: stp q0, q0, [x8]
- 0xfffffe00097a2d54: ldr w8, [x0, #0x16a4]
+ 0xfffffe000979922c: ldr w8, [x0, #0x16b0]
```
##### `0xfffffe00097a3a80` → `0xfffffe0009799f58` (72 → 72 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe00097a3acc: bl 0xfffffe00097af550
- 0xfffffe00097a3ad0: mov w8, #0x17c0
+ 0xfffffe0009799fa8: mov w8, #0x17d0
  0xfffffe00097a3b5c: add sp, sp, #0x50
- 0xfffffe00097a3b60: retabsppc 0xfffffe00097a3a84
+ 0xfffffe000979a038: retabsppc 0xfffffe0009799f5c
```
##### `0xfffffe00097a3c18` → `0xfffffe000979a2c4` (71 → 71 instrs)
```diff
  0xfffffe00097a3c64: ldp x22, x21, [sp], #0x30
- 0xfffffe00097a3c68: autibsppc 0xfffffe00097a3c1c
+ 0xfffffe000979a314: autibsppc 0xfffffe000979a2c8
  0xfffffe00097a3d24: ldp x22, x21, [sp], #0x30
- 0xfffffe00097a3d28: retabsppc 0xfffffe00097a3c1c
+ 0xfffffe000979a3d4: retabsppc 0xfffffe000979a2c8
```
##### `0xfffffe00097a41a0` → `0xfffffe000979a88c` (53 → 53 instrs)
```diff
  0xfffffe00097a41f8: mov w10, #0x100
- 0xfffffe00097a41fc: ldr w11, [x19, #0x16a4]
+ 0xfffffe000979a8e8: ldr w11, [x19, #0x16b0]
  0xfffffe00097a426c: ldp x20, x19, [sp], #0x20
- 0xfffffe00097a4270: retabsppc 0xfffffe00097a41a4
+ 0xfffffe000979a95c: retabsppc 0xfffffe000979a890
```
##### `0xfffffe00097a5350` → `0xfffffe000979ba3c` (69 → 69 instrs)
```diff
  0xfffffe00097a53e4: ldp x22, x21, [sp], #0x30
- 0xfffffe00097a53e8: retabsppc 0xfffffe00097a5354
+ 0xfffffe000979bad4: retabsppc 0xfffffe000979ba40
  0xfffffe00097a5450: ldp x22, x21, [sp], #0x30
- 0xfffffe00097a5454: autibsppc 0xfffffe00097a5354
+ 0xfffffe000979bb40: autibsppc 0xfffffe000979ba40
```
##### `0xfffffe00097a6578` → `0xfffffe000979cc64` (19 → 19 instrs)
```diff
  0xfffffe00097a65a4: ldp x20, x19, [sp], #0x20
- 0xfffffe00097a65a8: autibsppc 0xfffffe00097a657c
+ 0xfffffe000979cc94: autibsppc 0xfffffe000979cc68
  0xfffffe00097a65b8: ldp x20, x19, [sp], #0x20
- 0xfffffe00097a65bc: autibsppc 0xfffffe00097a657c
+ 0xfffffe000979cca8: autibsppc 0xfffffe000979cc68
```
##### `0xfffffe00097aa204` → `0xfffffe00097a0930` (105 → 105 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed', '/AppleT8110DART.cpp')
```diff
  0xfffffe00097aa228: add x29, sp, #0x70
- 0xfffffe00097aa22c: mov w8, #0x16a8
+ 0xfffffe00097a0958: mov w8, #0x16b8
  0xfffffe00097aa368: add sp, sp, #0x80
- 0xfffffe00097aa36c: retabsppc 0xfffffe00097aa208
+ 0xfffffe00097a0a98: retabsppc 0xfffffe00097a0934
```
##### `0xfffffe00097ad094` → `0xfffffe00097a37c0` (21 → 21 instrs)
```diff
  0xfffffe00097ad0a4: add x29, sp, #0x10
- 0xfffffe00097ad0a8: mov w8, #0x16a8
+ 0xfffffe00097a37d4: mov w8, #0x16b8
  0xfffffe00097ad0e0: ldp x20, x19, [sp], #0x20
- 0xfffffe00097ad0e4: retabsppc 0xfffffe00097ad098
+ 0xfffffe00097a3810: retabsppc 0xfffffe00097a37c4
```
##### `0xfffffe00097ad7d4` → `0xfffffe00097a3f00` (124 → 124 instrs — refs: '_smmuInitializeStateCapture', 'AppleT8110DART', '(%s) %s::%s: SMMU state capture %p\n')
```diff
  0xfffffe00097ad7f8: mov x19, x0
- 0xfffffe00097ad7fc: mov w8, #0x16a8
+ 0xfffffe00097a3f28: mov w8, #0x16b8
  0xfffffe00097ad978: add sp, sp, #0x50
- 0xfffffe00097ad97c: retabsppc 0xfffffe00097ad7d8
+ 0xfffffe00097a40a8: retabsppc 0xfffffe00097a3f04
```
##### `0xfffffe00097ad9c4` → `0xfffffe00097a40f0` (50 → 50 instrs — refs: '_apfInitializeStateCapture', 'AppleT8110DART', '(%s) %s::%s: APF state capture %p\n')
```diff
  0xfffffe00097ad9e8: mov x19, x0
- 0xfffffe00097ad9ec: mov w8, #0x1730
+ 0xfffffe00097a4118: mov w8, #0x1740
  0xfffffe00097ada84: add sp, sp, #0x50
- 0xfffffe00097ada88: retabsppc 0xfffffe00097ad9c8
+ 0xfffffe00097a41b4: retabsppc 0xfffffe00097a40f4
```
##### `0xfffffe00097ae804` → `0xfffffe00097a4f70` (19 → 19 instrs)
```diff
  0xfffffe00097ae804: bti c
- 0xfffffe00097ae808: ldr w10, [x0, #0x16a4]
+ 0xfffffe00097a4f74: ldr w10, [x0, #0x16b0]
  0xfffffe00097ae810: mov x8, #0x0
- 0xfffffe00097ae814: mov w9, #0x16a8
+ 0xfffffe00097a4f80: mov w9, #0x16b8
```
##### `0xfffffe00097aebd0` → `0xfffffe00097a533c` (21 → 21 instrs — refs: 'AppleT8110DART')
```diff
  0xfffffe00097aebf4: ldr x2, [x2, #0x4a8]
- 0xfffffe00097aebf8: mov w3, #0x1968
+ 0xfffffe00097a5364: mov w3, #0x1978
  0xfffffe00097aec1c: ldp x29, x30, [sp], #0x10
- 0xfffffe00097aec20: retabsppc 0xfffffe00097aebd4
+ 0xfffffe00097a538c: retabsppc 0xfffffe00097a5340
```
##### `0xfffffe000979f7b4` → `0xfffffe0009795c84` (14 → 14 instrs)
```diff
  0xfffffe000979f7e4: ldp x29, x30, [sp], #0x10
- 0xfffffe000979f7e8: retabsppc 0xfffffe000979f7b8
+ 0xfffffe0009795cb8: retabsppc 0xfffffe0009795c88
```
##### `0xfffffe000979f7ec` → `0xfffffe0009795cbc` (14 → 14 instrs)
```diff
  0xfffffe000979f81c: ldp x29, x30, [sp], #0x10
- 0xfffffe000979f820: retabsppc 0xfffffe000979f7f0
+ 0xfffffe0009795cf0: retabsppc 0xfffffe0009795cc0
```
##### `0xfffffe000979f964` → `0xfffffe0009795e34` (23 → 23 instrs)
```diff
  0xfffffe000979f9b8: ldp x20, x19, [sp], #0x20
- 0xfffffe000979f9bc: retabsppc 0xfffffe000979f968
+ 0xfffffe0009795e8c: retabsppc 0xfffffe0009795e38
```
##### `0xfffffe000979f9c0` → `0xfffffe0009795e90` (23 → 23 instrs)
```diff
  0xfffffe000979fa14: ldp x20, x19, [sp], #0x20
- 0xfffffe000979fa18: retabsppc 0xfffffe000979f9c4
+ 0xfffffe0009795ee8: retabsppc 0xfffffe0009795e94
```
</details>

#### Added Functions (1)

| New VA | Instrs | Referenced Strings |
| :--- | ---: | :--- |
| `0xfffffe000979a078` | `117` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |

## `com.apple.driver.AudioSharedDARTMapperProxy` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe0007daa060` → `0xfffffe0007da4c10`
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
| `0xfffffe000a950e60` | `0xfffffe000a9478c0` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a950eb4` | `0xfffffe000a947914` | `15 → 15` | `1` | — |
| `0xfffffe000a950ef0` | `0xfffffe000a947950` | `15 → 15` | `1` | — |
| `0xfffffe000a950f2c` | `0xfffffe000a94798c` | `38 → 38` | `1` | — |
| `0xfffffe000a950fc4` | `0xfffffe000a947a24` | `38 → 38` | `1` | — |
| `0xfffffe000a95105c` | `0xfffffe000a947abc` | `15 → 15` | `1` | — |
| `0xfffffe000a9510c0` | `0xfffffe000a947b20` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a95110c` | `0xfffffe000a947b6c` | `28 → 28` | `1` | — |
| `0xfffffe000a951190` | `0xfffffe000a947bf0` | `24 → 24` | `1` | — |
| `0xfffffe000a9511f0` | `0xfffffe000a947c50` | `24 → 24` | `1` | — |
| `0xfffffe000a951250` | `0xfffffe000a947cb0` | `156 → 156` | `1` | — |
| `0xfffffe000a9514c0` | `0xfffffe000a947f20` | `56 → 56` | `1` | — |
| `0xfffffe000a9515a0` | `0xfffffe000a948000` | `106 → 106` | `1` | — |
| `0xfffffe000a951748` | `0xfffffe000a9481a8` | `21 → 21` | `1` | — |
| `0xfffffe000a9517c0` | `0xfffffe000a948220` | `21 → 21` | `1` | — |
| `0xfffffe000a951814` | `0xfffffe000a948274` | `18 → 18` | `1` | — |
| `0xfffffe000a95185c` | `0xfffffe000a9482bc` | `15 → 15` | `1` | — |
| `0xfffffe000a9518a0` | `0xfffffe000a948300` | `21 → 21` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a951904` | `0xfffffe000a948364` | `7 → 7` | `1` | `/Library/Caches/com.apple.xbs/E09B40F7-0D75-4ECD-B640-2994ACE89F…`, `/Library/Caches/com.apple.xbs/9DD2EDF3-46B9-4C98-9D11-A0FF7DA020…` |
| `0xfffffe000a951950` | `0xfffffe000a9483b0` | `51 → 51` | `1` | — |
| `0xfffffe000a951a1c` | `0xfffffe000a94847c` | `65 → 65` | `1` | — |
| `0xfffffe000a951f0c` | `0xfffffe000a94896c` | `230 → 230` | `1` | — |
| `0xfffffe000a952618` | `0xfffffe000a949078` | `210 → 210` | `1` | — |
| `0xfffffe000a952960` | `0xfffffe000a9493c0` | `210 → 210` | `1` | — |
| `0xfffffe000a952ca8` | `0xfffffe000a949708` | `22 → 22` | `1` | — |
| `0xfffffe000a952d00` | `0xfffffe000a949760` | `29 → 29` | `1` | — |
| `0xfffffe000a952d90` | `0xfffffe000a9497f0` | `11 → 11` | `1` | — |
| `0xfffffe000a952dbc` | `0xfffffe000a94981c` | `47 → 47` | `1` | — |
| `0xfffffe000a952e78` | `0xfffffe000a9498d8` | `407 → 407` | `1` | — |
| `0xfffffe000a9534d4` | `0xfffffe000a949f34` | `174 → 174` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a95378c` | `0xfffffe000a94a1ec` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a953a1c` | `0xfffffe000a94a47c` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a953cb8` | `0xfffffe000a94a718` | `139 → 139` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a953ee4` | `0xfffffe000a94a944` | `152 → 152` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a954250` | `0xfffffe000a94acb0` | `151 → 151` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9544ac` | `0xfffffe000a94af0c` | `170 → 170` | `1` | — |
| `0xfffffe000a954760` | `0xfffffe000a94b1c0` | `95 → 95` | `1` | — |
| `0xfffffe000a9548dc` | `0xfffffe000a94b33c` | `115 → 115` | `1` | — |
| `0xfffffe000a954ab4` | `0xfffffe000a94b514` | `93 → 93` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a954c28` | `0xfffffe000a94b688` | `102 → 102` | `1` | — |
| `0xfffffe000a954dc0` | `0xfffffe000a94b820` | `57 → 57` | `1` | — |
| `0xfffffe000a954ea4` | `0xfffffe000a94b904` | `285 → 285` | `1` | — |
| `0xfffffe000a955318` | `0xfffffe000a94bd78` | `145 → 145` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a95555c` | `0xfffffe000a94bfbc` | `90 → 90` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a9556d0` | `0xfffffe000a94c130` | `142 → 142` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a955908` | `0xfffffe000a94c368` | `89 → 89` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a955a78` | `0xfffffe000a94c4d8` | `64 → 64` | `1` | — |
| `0xfffffe000a955b78` | `0xfffffe000a94c5d8` | `89 → 89` | `1` | — |
| `0xfffffe000a955cdc` | `0xfffffe000a94c73c` | `102 → 102` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a955e74` | `0xfffffe000a94c8d4` | `101 → 101` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a956008` | `0xfffffe000a94ca68` | `81 → 81` | `1` | — |
| `0xfffffe000a956238` | `0xfffffe000a94cc98` | `26 → 26` | `1` | `started` |
| `0xfffffe000a9562a0` | `0xfffffe000a94cd00` | `24 → 24` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a956300` | `0xfffffe000a94cd60` | `25 → 25` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a956364` | `0xfffffe000a94cdc4` | `26 → 26` | `1` | `!((mExclaveCommsEndpoint) == nullptr)` |
| `0xfffffe000a9563cc` | `0xfffffe000a94ce2c` | `26 → 26` | `1` | `!((mWorkLoop) == nullptr)` |
| `0xfffffe000a956434` | `0xfffffe000a94ce94` | `26 → 26` | `1` | `!((provider) == nullptr)` |
| `0xfffffe000a95649c` | `0xfffffe000a94cefc` | `26 → 26` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a956504` | `0xfffffe000a94cf64` | `26 → 26` | `1` | `ret = ret == 0 ` |

<details>
<summary><i>View normalized instruction diffs (top 40 of 59)</i></summary>

##### `0xfffffe000a950e60` → `0xfffffe000a9478c0` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a950ea4: ldp x29, x30, [sp], #0x10
- 0xfffffe000a950ea8: retabsppc 0xfffffe000a950e64
+ 0xfffffe000a947908: retabsppc 0xfffffe000a9478c4
```
##### `0xfffffe000a950eb4` → `0xfffffe000a947914` (15 → 15 instrs)
```diff
  0xfffffe000a950ee8: ldp x29, x30, [sp], #0x10
- 0xfffffe000a950eec: retabsppc 0xfffffe000a950eb8
+ 0xfffffe000a94794c: retabsppc 0xfffffe000a947918
```
##### `0xfffffe000a950ef0` → `0xfffffe000a947950` (15 → 15 instrs)
```diff
  0xfffffe000a950f24: ldp x29, x30, [sp], #0x10
- 0xfffffe000a950f28: retabsppc 0xfffffe000a950ef4
+ 0xfffffe000a947988: retabsppc 0xfffffe000a947954
```
##### `0xfffffe000a950f2c` → `0xfffffe000a94798c` (38 → 38 instrs)
```diff
  0xfffffe000a950fb8: ldp x20, x19, [sp], #0x20
- 0xfffffe000a950fbc: autibsppc 0xfffffe000a950f30
+ 0xfffffe000a947a1c: autibsppc 0xfffffe000a947990
```
##### `0xfffffe000a950fc4` → `0xfffffe000a947a24` (38 → 38 instrs)
```diff
  0xfffffe000a951050: ldp x20, x19, [sp], #0x20
- 0xfffffe000a951054: autibsppc 0xfffffe000a950fc8
+ 0xfffffe000a947ab4: autibsppc 0xfffffe000a947a28
```
##### `0xfffffe000a95105c` → `0xfffffe000a947abc` (15 → 15 instrs)
```diff
  0xfffffe000a95108c: ldp x20, x19, [sp], #0x20
- 0xfffffe000a951090: autibsppc 0xfffffe000a951060
+ 0xfffffe000a947af0: autibsppc 0xfffffe000a947ac0
```
##### `0xfffffe000a9510c0` → `0xfffffe000a947b20` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a951104: ldp x29, x30, [sp], #0x10
- 0xfffffe000a951108: retabsppc 0xfffffe000a9510c4
+ 0xfffffe000a947b68: retabsppc 0xfffffe000a947b24
```
##### `0xfffffe000a95110c` → `0xfffffe000a947b6c` (28 → 28 instrs)
```diff
  0xfffffe000a951174: ldp x20, x19, [sp], #0x20
- 0xfffffe000a951178: retabsppc 0xfffffe000a951110
+ 0xfffffe000a947bd8: retabsppc 0xfffffe000a947b70
```
##### `0xfffffe000a951190` → `0xfffffe000a947bf0` (24 → 24 instrs)
```diff
  0xfffffe000a9511e8: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9511ec: retabsppc 0xfffffe000a951194
+ 0xfffffe000a947c4c: retabsppc 0xfffffe000a947bf4
```
##### `0xfffffe000a9511f0` → `0xfffffe000a947c50` (24 → 24 instrs)
```diff
  0xfffffe000a951248: ldp x20, x19, [sp], #0x20
- 0xfffffe000a95124c: retabsppc 0xfffffe000a9511f4
+ 0xfffffe000a947cac: retabsppc 0xfffffe000a947c54
```
##### `0xfffffe000a951250` → `0xfffffe000a947cb0` (156 → 156 instrs)
```diff
  0xfffffe000a9514b8: add sp, sp, #0x40
- 0xfffffe000a9514bc: retabsppc 0xfffffe000a951254
+ 0xfffffe000a947f1c: retabsppc 0xfffffe000a947cb4
```
##### `0xfffffe000a9514c0` → `0xfffffe000a947f20` (56 → 56 instrs)
```diff
  0xfffffe000a951598: add sp, sp, #0xa0
- 0xfffffe000a95159c: retabsppc 0xfffffe000a9514c4
+ 0xfffffe000a947ffc: retabsppc 0xfffffe000a947f24
```
##### `0xfffffe000a9515a0` → `0xfffffe000a948000` (106 → 106 instrs)
```diff
  0xfffffe000a951718: add sp, sp, #0x70
- 0xfffffe000a95171c: retabsppc 0xfffffe000a9515a4
+ 0xfffffe000a94817c: retabsppc 0xfffffe000a948004
```
##### `0xfffffe000a951748` → `0xfffffe000a9481a8` (21 → 21 instrs)
```diff
  0xfffffe000a951794: add sp, sp, #0x30
- 0xfffffe000a951798: retabsppc 0xfffffe000a95174c
+ 0xfffffe000a9481f8: retabsppc 0xfffffe000a9481ac
```
##### `0xfffffe000a9517c0` → `0xfffffe000a948220` (21 → 21 instrs)
```diff
  0xfffffe000a95180c: add sp, sp, #0x30
- 0xfffffe000a951810: retabsppc 0xfffffe000a9517c4
+ 0xfffffe000a948270: retabsppc 0xfffffe000a948224
```
##### `0xfffffe000a951814` → `0xfffffe000a948274` (18 → 18 instrs)
```diff
  0xfffffe000a951850: ldp x20, x19, [sp], #0x20
- 0xfffffe000a951854: autibsppc 0xfffffe000a951818
+ 0xfffffe000a9482b4: autibsppc 0xfffffe000a948278
```
##### `0xfffffe000a95185c` → `0xfffffe000a9482bc` (15 → 15 instrs)
```diff
  0xfffffe000a95188c: ldp x20, x19, [sp], #0x20
- 0xfffffe000a951890: autibsppc 0xfffffe000a951860
+ 0xfffffe000a9482f0: autibsppc 0xfffffe000a9482c0
```
##### `0xfffffe000a9518a0` → `0xfffffe000a948300` (21 → 21 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a9518ec: ldp x29, x30, [sp], #0x10
- 0xfffffe000a9518f0: retabsppc 0xfffffe000a9518a4
+ 0xfffffe000a948350: retabsppc 0xfffffe000a948304
```
##### `0xfffffe000a951904` → `0xfffffe000a948364` (7 → 7 instrs — refs: '/Library/Caches/com.apple.xbs/E09B40F7-0D75-4ECD-B640-2994AC', '/Library/Caches/com.apple.xbs/9DD2EDF3-46B9-4C98-9D11-A0FF7D')
```diff
  0xfffffe000a951908: adrp x8, 0xfffffe0007daa000
- 0xfffffe000a95190c: add x8, x8, #0x75a
+ 0xfffffe000a94836c: add x8, x8, #0x30a
```
##### `0xfffffe000a951950` → `0xfffffe000a9483b0` (51 → 51 instrs)
```diff
  0xfffffe000a951a10: add sp, sp, #0xf0
- 0xfffffe000a951a14: retabsppc 0xfffffe000a951954
+ 0xfffffe000a948474: retabsppc 0xfffffe000a9483b4
```
##### `0xfffffe000a951a1c` → `0xfffffe000a94847c` (65 → 65 instrs)
```diff
  0xfffffe000a951b14: add sp, sp, #0x110
- 0xfffffe000a951b18: retabsppc 0xfffffe000a951a20
+ 0xfffffe000a948578: retabsppc 0xfffffe000a948480
```
##### `0xfffffe000a951f0c` → `0xfffffe000a94896c` (230 → 230 instrs)
```diff
  0xfffffe000a952294: add sp, sp, #0x150
- 0xfffffe000a952298: retabsppc 0xfffffe000a951f10
+ 0xfffffe000a948cf8: retabsppc 0xfffffe000a948970
```
##### `0xfffffe000a952618` → `0xfffffe000a949078` (210 → 210 instrs)
```diff
  0xfffffe000a952950: add sp, sp, #0x130
- 0xfffffe000a952954: retabsppc 0xfffffe000a95261c
+ 0xfffffe000a9493b4: retabsppc 0xfffffe000a94907c
```
##### `0xfffffe000a952960` → `0xfffffe000a9493c0` (210 → 210 instrs)
```diff
  0xfffffe000a952c98: add sp, sp, #0x130
- 0xfffffe000a952c9c: retabsppc 0xfffffe000a952964
+ 0xfffffe000a9496fc: retabsppc 0xfffffe000a9493c4
```
##### `0xfffffe000a952ca8` → `0xfffffe000a949708` (22 → 22 instrs)
```diff
  0xfffffe000a952cf8: ldp x20, x19, [sp], #0x20
- 0xfffffe000a952cfc: retabsppc 0xfffffe000a952cac
+ 0xfffffe000a94975c: retabsppc 0xfffffe000a94970c
```
##### `0xfffffe000a952d00` → `0xfffffe000a949760` (29 → 29 instrs)
```diff
  0xfffffe000a952d6c: ldp x22, x21, [sp], #0x30
- 0xfffffe000a952d70: retabsppc 0xfffffe000a952d04
+ 0xfffffe000a9497d0: retabsppc 0xfffffe000a949764
```
##### `0xfffffe000a952d90` → `0xfffffe000a9497f0` (11 → 11 instrs)
```diff
  0xfffffe000a952db4: add sp, sp, #0x20
- 0xfffffe000a952db8: retabsppc 0xfffffe000a952d94
+ 0xfffffe000a949818: retabsppc 0xfffffe000a9497f4
```
##### `0xfffffe000a952dbc` → `0xfffffe000a94981c` (47 → 47 instrs)
```diff
  0xfffffe000a952e70: add sp, sp, #0x60
- 0xfffffe000a952e74: retabsppc 0xfffffe000a952dc0
+ 0xfffffe000a9498d4: retabsppc 0xfffffe000a949820
```
##### `0xfffffe000a952e78` → `0xfffffe000a9498d8` (407 → 407 instrs)
```diff
  0xfffffe000a9534a0: add sp, sp, #0xf0
- 0xfffffe000a9534a4: retabsppc 0xfffffe000a952e7c
+ 0xfffffe000a949f04: retabsppc 0xfffffe000a9498dc
```
##### `0xfffffe000a9534d4` → `0xfffffe000a949f34` (174 → 174 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a953760: add sp, sp, #0x60
- 0xfffffe000a953764: retabsppc 0xfffffe000a9534d8
+ 0xfffffe000a94a1c4: retabsppc 0xfffffe000a949f38
```
##### `0xfffffe000a95378c` → `0xfffffe000a94a1ec` (164 → 164 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a9539f0: add sp, sp, #0x60
- 0xfffffe000a9539f4: retabsppc 0xfffffe000a953790
+ 0xfffffe000a94a454: retabsppc 0xfffffe000a94a1f0
```
##### `0xfffffe000a953a1c` → `0xfffffe000a94a47c` (164 → 164 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a953c80: add sp, sp, #0x60
- 0xfffffe000a953c84: retabsppc 0xfffffe000a953a20
+ 0xfffffe000a94a6e4: retabsppc 0xfffffe000a94a480
```
##### `0xfffffe000a953cb8` → `0xfffffe000a94a718` (139 → 139 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a953e78: add sp, sp, #0x120
- 0xfffffe000a953e7c: retabsppc 0xfffffe000a953cbc
+ 0xfffffe000a94a8dc: retabsppc 0xfffffe000a94a71c
```
##### `0xfffffe000a953ee4` → `0xfffffe000a94a944` (152 → 152 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffe000a954100: add sp, sp, #0x130
- 0xfffffe000a954104: retabsppc 0xfffffe000a953ee8
+ 0xfffffe000a94ab64: retabsppc 0xfffffe000a94a948
```
##### `0xfffffe000a954250` → `0xfffffe000a94acb0` (151 → 151 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a954470: add sp, sp, #0x120
- 0xfffffe000a954474: retabsppc 0xfffffe000a954254
+ 0xfffffe000a94aed4: retabsppc 0xfffffe000a94acb4
```
##### `0xfffffe000a9544ac` → `0xfffffe000a94af0c` (170 → 170 instrs)
```diff
  0xfffffe000a954730: add sp, sp, #0x140
- 0xfffffe000a954734: retabsppc 0xfffffe000a9544b0
+ 0xfffffe000a94b194: retabsppc 0xfffffe000a94af10
```
##### `0xfffffe000a954760` → `0xfffffe000a94b1c0` (95 → 95 instrs)
```diff
  0xfffffe000a9548c8: add sp, sp, #0xf0
- 0xfffffe000a9548cc: retabsppc 0xfffffe000a954764
+ 0xfffffe000a94b32c: retabsppc 0xfffffe000a94b1c4
```
##### `0xfffffe000a9548dc` → `0xfffffe000a94b33c` (115 → 115 instrs)
```diff
  0xfffffe000a954a9c: add sp, sp, #0x160
- 0xfffffe000a954aa0: retabsppc 0xfffffe000a9548e0
+ 0xfffffe000a94b500: retabsppc 0xfffffe000a94b340
```
##### `0xfffffe000a954ab4` → `0xfffffe000a94b514` (93 → 93 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a954bfc: add sp, sp, #0x120
- 0xfffffe000a954c00: retabsppc 0xfffffe000a954ab8
+ 0xfffffe000a94b660: retabsppc 0xfffffe000a94b518
```
##### `0xfffffe000a954c28` → `0xfffffe000a94b688` (102 → 102 instrs)
```diff
  0xfffffe000a954dac: add sp, sp, #0x110
- 0xfffffe000a954db0: retabsppc 0xfffffe000a954c2c
+ 0xfffffe000a94b810: retabsppc 0xfffffe000a94b68c
```
</details>

## `com.apple.driver.IODARTFamily` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe00079c9860` → `0xfffffe00079c53b0`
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
| `0xfffffe000a043040` | `0xfffffe000a039a50` | `280 → 280` | `7` | — |
| `0xfffffe000a04dd54` | `0xfffffe000a044764` | `375 → 375` | `4` | `callPlatformFunction`, `IODARTMapper`, `(%s) %s::%s: passed object %p is not IODARTVMAllocator\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a043ee0` | `0xfffffe000a03a8f0` | `30 → 30` | `2` | — |
| `0xfffffe000a048f10` | `0xfffffe000a03f920` | `95 → 95` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0494c4` | `0xfffffe000a03fed4` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a049548` | `0xfffffe000a03ff58` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a049a54` | `0xfffffe000a040464` | `78 → 78` | `2` | `_iomdCacheReclaimStop`, `IODARTMapper`, `(%s) %s::%s: result=%d,_reclaimScheduled=%d\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a04c010` | `0xfffffe000a042a20` | `112 → 112` | `2` | `_iovmFree`, `IODARTMapper`, `(%s) %s::%s: free request at 0x%08x has different number of clie…`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a052534` | `0xfffffe000a048f44` | `388 → 388` | `2` | `retrieveVMLimits`, `externalMethod`, `IODARTMapperClient`, `(%s) %s::%s: GetAllocations: no structure or descriptor\n` |
| `0xfffffe000a040ec0` | `0xfffffe000a0378d0` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a040f14` | `0xfffffe000a037924` | `17 → 17` | `1` | `dead-mappings` |
| `0xfffffe000a040f70` | `0xfffffe000a037980` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a040ff4` | `0xfffffe000a037a04` | `367 → 367` | `1` | `dart-options`, `smmu-options`, `manual-availability`, `relaxed-rw-protections`, +12 more |
| `0xfffffe000a0415b0` | `0xfffffe000a037fc0` | `31 → 31` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a04162c` | `0xfffffe000a03803c` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a041790` | `0xfffffe000a0381a0` | `45 → 45` | `1` | — |
| `0xfffffe000a041844` | `0xfffffe000a038254` | `13 → 13` | `1` | — |
| `0xfffffe000a041894` | `0xfffffe000a0382a4` | `39 → 39` | `1` | — |
| `0xfffffe000a041930` | `0xfffffe000a038340` | `60 → 60` | `1` | — |
| `0xfffffe000a041a20` | `0xfffffe000a038430` | `39 → 39` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a041aec` | `0xfffffe000a0384fc` | `209 → 209` | `1` | `pt-region-%d`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a041e30` | `0xfffffe000a038840` | `83 → 83` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a041f7c` | `0xfffffe000a03898c` | `77 → 77` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a0420b0` | `0xfffffe000a038ac0` | `109 → 109` | `1` | `%s(%d): L%u(%d) page table @ %p:\n`, `  %016llx`, `%s L%u(%d): %04X:`, `%s\n` |
| `0xfffffe000a042264` | `0xfffffe000a038c74` | `50 → 50` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a04232c` | `0xfffffe000a038d3c` | `648 → 648` | `1` | `real-time`, `l%u-tt-%u`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, +3 more |
| `0xfffffe000a042d98` | `0xfffffe000a0397a8` | `57 → 57` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a042ec8` | `0xfffffe000a0398d8` | `43 → 43` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a042f98` | `0xfffffe000a0399a8` | `42 → 42` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0434a0` | `0xfffffe000a039eb0` | `40 → 40` | `1` | — |
| `0xfffffe000a043558` | `0xfffffe000a039f68` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0436bc` | `0xfffffe000a03a0cc` | `171 → 171` | `1` | `_errorHandlerUnregister`, `IODART`, `(%s) %s::%s: client_function=%p,%p clientObject=%p,%p clientOpti…`, `/IODART.cpp`, +1 more |
| `0xfffffe000a0439a4` | `0xfffffe000a03a3b4` | `13 → 13` | `1` | — |
| `0xfffffe000a0439d8` | `0xfffffe000a03a3e8` | `19 → 19` | `1` | — |
| `0xfffffe000a043aac` | `0xfffffe000a03a4bc` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a043b00` | `0xfffffe000a03a510` | `14 → 14` | `1` | — |
| `0xfffffe000a043b38` | `0xfffffe000a03a548` | `14 → 14` | `1` | — |
| `0xfffffe000a043b80` | `0xfffffe000a03a590` | `15 → 15` | `1` | — |
| `0xfffffe000a043be4` | `0xfffffe000a03a5f4` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a043c30` | `0xfffffe000a03a640` | `27 → 27` | `1` | — |
| `0xfffffe000a043cb0` | `0xfffffe000a03a6c0` | `23 → 23` | `1` | — |
| `0xfffffe000a043d0c` | `0xfffffe000a03a71c` | `23 → 23` | `1` | — |
| `0xfffffe000a043d68` | `0xfffffe000a03a778` | `27 → 27` | `1` | — |
| `0xfffffe000a043dd4` | `0xfffffe000a03a7e4` | `45 → 45` | `1` | — |
| `0xfffffe000a043e88` | `0xfffffe000a03a898` | `22 → 22` | `1` | — |
| `0xfffffe000a044028` | `0xfffffe000a03aa38` | `38 → 38` | `1` | `IODART`, `IODARTMapperNub` |
| `0xfffffe000a0440c0` | `0xfffffe000a03aad0` | `12 → 12` | `1` | — |
| `0xfffffe000a04410c` | `0xfffffe000a03ab1c` | `19 → 19` | `1` | `IODARTClient` |
| `0xfffffe000a044160` | `0xfffffe000a03ab70` | `14 → 14` | `1` | — |
| `0xfffffe000a044198` | `0xfffffe000a03aba8` | `14 → 14` | `1` | — |
| `0xfffffe000a0441e0` | `0xfffffe000a03abf0` | `15 → 15` | `1` | — |
| `0xfffffe000a044244` | `0xfffffe000a03ac54` | `19 → 19` | `1` | `IODARTClient` |
| `0xfffffe000a044290` | `0xfffffe000a03aca0` | `27 → 27` | `1` | — |
| `0xfffffe000a044310` | `0xfffffe000a03ad20` | `23 → 23` | `1` | — |
| `0xfffffe000a04436c` | `0xfffffe000a03ad7c` | `23 → 23` | `1` | — |
| `0xfffffe000a0443d0` | `0xfffffe000a03ade0` | `33 → 33` | `1` | — |
| `0xfffffe000a044454` | `0xfffffe000a03ae64` | `77 → 77` | `1` | `destroyMapper` |
| `0xfffffe000a044588` | `0xfffffe000a03af98` | `32 → 32` | `1` | — |
| `0xfffffe000a044608` | `0xfffffe000a03b018` | `96 → 96` | `1` | `_mapClientBuffer`, `IODARTClient`, `(%s) %s::%s: descriptor map failed\n`, `/IODARTClient.cpp`, +1 more |
| `0xfffffe000a044788` | `0xfffffe000a03b198` | `62 → 62` | `1` | — |
| … | … | … | … | _154 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 214)</i></summary>

##### `0xfffffe000a043040` → `0xfffffe000a039a50` (280 → 280 instrs)
```diff
  0xfffffe000a0430ec: ldp x26, x25, [sp], #0x50
- 0xfffffe000a0430f0: autibsppc 0xfffffe000a043044
+ 0xfffffe000a039b00: autibsppc 0xfffffe000a039a54
  0xfffffe000a043138: ldp x26, x25, [sp], #0x50
- 0xfffffe000a04313c: autibsppc 0xfffffe000a043044
+ 0xfffffe000a039b4c: autibsppc 0xfffffe000a039a54
  0xfffffe000a043170: ldp x26, x25, [sp], #0x50
- 0xfffffe000a043174: retabsppc 0xfffffe000a043044
+ 0xfffffe000a039b84: retabsppc 0xfffffe000a039a54
  0xfffffe000a04325c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a043260: autibsppc 0xfffffe000a043044
+ 0xfffffe000a039c70: autibsppc 0xfffffe000a039a54
  0xfffffe000a043330: ldp x26, x25, [sp], #0x50
- 0xfffffe000a043334: autibsppc 0xfffffe000a043044
+ 0xfffffe000a039d44: autibsppc 0xfffffe000a039a54
  0xfffffe000a0433d8: ldp x26, x25, [sp], #0x50
- 0xfffffe000a0433dc: autibsppc 0xfffffe000a043044
+ 0xfffffe000a039dec: autibsppc 0xfffffe000a039a54
  0xfffffe000a04348c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a043490: autibsppc 0xfffffe000a043044
+ 0xfffffe000a039ea0: autibsppc 0xfffffe000a039a54
```
##### `0xfffffe000a04dd54` → `0xfffffe000a044764` (375 → 375 instrs — refs: 'callPlatformFunction', 'IODARTMapper', '(%s) %s::%s: passed object %p is not IODARTVMAllocator\n')
```diff
  0xfffffe000a04dfb8: add sp, sp, #0x90
- 0xfffffe000a04dfbc: autibsppc 0xfffffe000a04dd58
+ 0xfffffe000a0449cc: autibsppc 0xfffffe000a044768
  0xfffffe000a04e050: add sp, sp, #0x90
- 0xfffffe000a04e054: autibsppc 0xfffffe000a04dd58
+ 0xfffffe000a044a64: autibsppc 0xfffffe000a044768
  0xfffffe000a04e15c: add sp, sp, #0x90
- 0xfffffe000a04e160: retabsppc 0xfffffe000a04dd58
+ 0xfffffe000a044b70: retabsppc 0xfffffe000a044768
  0xfffffe000a04e1a0: add sp, sp, #0x90
- 0xfffffe000a04e1a4: autibsppc 0xfffffe000a04dd58
+ 0xfffffe000a044bb4: autibsppc 0xfffffe000a044768
```
##### `0xfffffe000a043ee0` → `0xfffffe000a03a8f0` (30 → 30 instrs)
```diff
  0xfffffe000a043f18: ldp x22, x21, [sp], #0x30
- 0xfffffe000a043f1c: retabsppc 0xfffffe000a043ee4
+ 0xfffffe000a03a92c: retabsppc 0xfffffe000a03a8f4
  0xfffffe000a043f44: ldp x22, x21, [sp], #0x30
- 0xfffffe000a043f48: autibsppc 0xfffffe000a043ee4
+ 0xfffffe000a03a958: autibsppc 0xfffffe000a03a8f4
```
##### `0xfffffe000a048f10` → `0xfffffe000a03f920` (95 → 95 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a048f5c: add sp, sp, #0x40
- 0xfffffe000a048f60: retabsppc 0xfffffe000a048f14
+ 0xfffffe000a03f970: retabsppc 0xfffffe000a03f924
  0xfffffe000a049028: add sp, sp, #0x40
- 0xfffffe000a04902c: autibsppc 0xfffffe000a048f14
+ 0xfffffe000a03fa3c: autibsppc 0xfffffe000a03f924
```
##### `0xfffffe000a0494c4` → `0xfffffe000a03fed4` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a049508: add sp, sp, #0x40
- 0xfffffe000a04950c: autibsppc 0xfffffe000a0494c8
+ 0xfffffe000a03ff1c: autibsppc 0xfffffe000a03fed8
  0xfffffe000a04951c: add sp, sp, #0x40
- 0xfffffe000a049520: retabsppc 0xfffffe000a0494c8
+ 0xfffffe000a03ff30: retabsppc 0xfffffe000a03fed8
```
##### `0xfffffe000a049548` → `0xfffffe000a03ff58` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a04958c: add sp, sp, #0x40
- 0xfffffe000a049590: autibsppc 0xfffffe000a04954c
+ 0xfffffe000a03ffa0: autibsppc 0xfffffe000a03ff5c
  0xfffffe000a0495a0: add sp, sp, #0x40
- 0xfffffe000a0495a4: retabsppc 0xfffffe000a04954c
+ 0xfffffe000a03ffb4: retabsppc 0xfffffe000a03ff5c
```
##### `0xfffffe000a049a54` → `0xfffffe000a040464` (78 → 78 instrs — refs: '_iomdCacheReclaimStop', 'IODARTMapper', '(%s) %s::%s: result=%d,_reclaimScheduled=%d\n')
```diff
  0xfffffe000a049b1c: add sp, sp, #0x50
- 0xfffffe000a049b20: retabsppc 0xfffffe000a049a58
+ 0xfffffe000a040530: retabsppc 0xfffffe000a040468
  0xfffffe000a049b5c: add sp, sp, #0x50
- 0xfffffe000a049b60: autibsppc 0xfffffe000a049a58
+ 0xfffffe000a040570: autibsppc 0xfffffe000a040468
```
##### `0xfffffe000a04c010` → `0xfffffe000a042a20` (112 → 112 instrs — refs: '_iovmFree', 'IODARTMapper', '(%s) %s::%s: free request at 0x%08x has different number of ')
```diff
  0xfffffe000a04c0e8: add sp, sp, #0xa0
- 0xfffffe000a04c0ec: autibsppc 0xfffffe000a04c014
+ 0xfffffe000a042afc: autibsppc 0xfffffe000a042a24
  0xfffffe000a04c1a4: add sp, sp, #0xa0
- 0xfffffe000a04c1a8: retabsppc 0xfffffe000a04c014
+ 0xfffffe000a042bb8: retabsppc 0xfffffe000a042a24
```
##### `0xfffffe000a052534` → `0xfffffe000a048f44` (388 → 388 instrs — refs: 'retrieveVMLimits', 'externalMethod', 'IODARTMapperClient')
```diff
  0xfffffe000a052950: add sp, sp, #0xa0
- 0xfffffe000a052954: autibsppc 0xfffffe000a052538
+ 0xfffffe000a049364: autibsppc 0xfffffe000a048f48
  0xfffffe000a05299c: add sp, sp, #0xa0
- 0xfffffe000a0529a0: retabsppc 0xfffffe000a052538
+ 0xfffffe000a0493b0: retabsppc 0xfffffe000a048f48
```
##### `0xfffffe000a040ec0` → `0xfffffe000a0378d0` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a040f04: ldp x29, x30, [sp], #0x10
- 0xfffffe000a040f08: retabsppc 0xfffffe000a040ec4
+ 0xfffffe000a037918: retabsppc 0xfffffe000a0378d4
```
##### `0xfffffe000a040f14` → `0xfffffe000a037924` (17 → 17 instrs — refs: 'dead-mappings')
```diff
  0xfffffe000a040f50: ldp x29, x30, [sp], #0x10
- 0xfffffe000a040f54: retabsppc 0xfffffe000a040f18
+ 0xfffffe000a037964: retabsppc 0xfffffe000a037928
```
##### `0xfffffe000a040f70` → `0xfffffe000a037980` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a040fb4: ldp x29, x30, [sp], #0x10
- 0xfffffe000a040fb8: retabsppc 0xfffffe000a040f74
+ 0xfffffe000a0379c8: retabsppc 0xfffffe000a037984
```
##### `0xfffffe000a040ff4` → `0xfffffe000a037a04` (367 → 367 instrs — refs: 'dart-options', 'smmu-options', 'manual-availability')
```diff
  0xfffffe000a041504: add sp, sp, #0x60
- 0xfffffe000a041508: retabsppc 0xfffffe000a040ff8
+ 0xfffffe000a037f18: retabsppc 0xfffffe000a037a08
```
##### `0xfffffe000a0415b0` → `0xfffffe000a037fc0` (31 → 31 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0415f4: add sp, sp, #0x30
- 0xfffffe000a0415f8: retabsppc 0xfffffe000a0415b4
+ 0xfffffe000a038008: retabsppc 0xfffffe000a037fc4
```
##### `0xfffffe000a04162c` → `0xfffffe000a03803c` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a041758: add sp, sp, #0x50
- 0xfffffe000a04175c: autibsppc 0xfffffe000a041630
+ 0xfffffe000a03816c: autibsppc 0xfffffe000a038040
```
##### `0xfffffe000a041790` → `0xfffffe000a0381a0` (45 → 45 instrs)
```diff
  0xfffffe000a04183c: ldp x22, x21, [sp], #0x30
- 0xfffffe000a041840: retabsppc 0xfffffe000a041794
+ 0xfffffe000a038250: retabsppc 0xfffffe000a0381a4
```
##### `0xfffffe000a041844` → `0xfffffe000a038254` (13 → 13 instrs)
```diff
  0xfffffe000a041870: ldp x20, x19, [sp], #0x20
- 0xfffffe000a041874: retabsppc 0xfffffe000a041848
+ 0xfffffe000a038284: retabsppc 0xfffffe000a038258
```
##### `0xfffffe000a041894` → `0xfffffe000a0382a4` (39 → 39 instrs)
```diff
  0xfffffe000a041924: ldp x22, x21, [sp], #0x30
- 0xfffffe000a041928: autibsppc 0xfffffe000a041894
+ 0xfffffe000a038338: autibsppc 0xfffffe000a0382a4
```
##### `0xfffffe000a041930` → `0xfffffe000a038340` (60 → 60 instrs)
```diff
  0xfffffe000a041a18: ldp x22, x21, [sp], #0x30
- 0xfffffe000a041a1c: retabsppc 0xfffffe000a041934
+ 0xfffffe000a03842c: retabsppc 0xfffffe000a038344
```
##### `0xfffffe000a041a20` → `0xfffffe000a038430` (39 → 39 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a041a90: add sp, sp, #0x40
- 0xfffffe000a041a94: retabsppc 0xfffffe000a041a24
+ 0xfffffe000a0384a4: retabsppc 0xfffffe000a038434
```
##### `0xfffffe000a041aec` → `0xfffffe000a0384fc` (209 → 209 instrs — refs: 'pt-region-%d', '/IODART.cpp', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a041d94: add sp, sp, #0x110
- 0xfffffe000a041d98: retabsppc 0xfffffe000a041af0
+ 0xfffffe000a0387a8: retabsppc 0xfffffe000a038500
```
##### `0xfffffe000a041e30` → `0xfffffe000a038840` (83 → 83 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a041f44: add sp, sp, #0x30
- 0xfffffe000a041f48: retabsppc 0xfffffe000a041e34
+ 0xfffffe000a038958: retabsppc 0xfffffe000a038844
```
##### `0xfffffe000a041f7c` → `0xfffffe000a03898c` (77 → 77 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a042054: add sp, sp, #0x70
- 0xfffffe000a042058: retabsppc 0xfffffe000a041f80
+ 0xfffffe000a038a68: retabsppc 0xfffffe000a038990
```
##### `0xfffffe000a0420b0` → `0xfffffe000a038ac0` (109 → 109 instrs — refs: '%s(%d): L%u(%d) page table @ %p:\n', '  %016llx', '%s L%u(%d): %04X:')
```diff
  0xfffffe000a042178: add sp, sp, #0x1a0
- 0xfffffe000a04217c: retabsppc 0xfffffe000a0420b4
+ 0xfffffe000a038b8c: retabsppc 0xfffffe000a038ac4
```
##### `0xfffffe000a042264` → `0xfffffe000a038c74` (50 → 50 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a0422dc: add sp, sp, #0x30
- 0xfffffe000a0422e0: retabsppc 0xfffffe000a042268
+ 0xfffffe000a038cf0: retabsppc 0xfffffe000a038c78
```
##### `0xfffffe000a04232c` → `0xfffffe000a038d3c` (648 → 648 instrs — refs: 'real-time', 'l%u-tt-%u', '/IODART.cpp')
```diff
  0xfffffe000a042c80: add sp, sp, #0x130
- 0xfffffe000a042c84: retabsppc 0xfffffe000a042330
+ 0xfffffe000a039694: retabsppc 0xfffffe000a038d40
```
##### `0xfffffe000a042d98` → `0xfffffe000a0397a8` (57 → 57 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a042e2c: add sp, sp, #0x30
- 0xfffffe000a042e30: retabsppc 0xfffffe000a042d9c
+ 0xfffffe000a039840: retabsppc 0xfffffe000a0397ac
```
##### `0xfffffe000a042ec8` → `0xfffffe000a0398d8` (43 → 43 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a042f48: add sp, sp, #0x40
- 0xfffffe000a042f4c: retabsppc 0xfffffe000a042ecc
+ 0xfffffe000a03995c: retabsppc 0xfffffe000a0398dc
```
##### `0xfffffe000a042f98` → `0xfffffe000a0399a8` (42 → 42 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a043008: add sp, sp, #0x40
- 0xfffffe000a04300c: autibsppc 0xfffffe000a042f9c
+ 0xfffffe000a039a1c: autibsppc 0xfffffe000a0399ac
```
##### `0xfffffe000a0434a0` → `0xfffffe000a039eb0` (40 → 40 instrs)
```diff
  0xfffffe000a043538: ldp x24, x23, [sp], #0x40
- 0xfffffe000a04353c: retabsppc 0xfffffe000a0434a4
+ 0xfffffe000a039f4c: retabsppc 0xfffffe000a039eb4
```
##### `0xfffffe000a043558` → `0xfffffe000a039f68` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a043690: add sp, sp, #0x70
- 0xfffffe000a043694: retabsppc 0xfffffe000a04355c
+ 0xfffffe000a03a0a4: retabsppc 0xfffffe000a039f6c
```
##### `0xfffffe000a0436bc` → `0xfffffe000a03a0cc` (171 → 171 instrs — refs: '_errorHandlerUnregister', 'IODART', '(%s) %s::%s: client_function=%p,%p clientObject=%p,%p client')
```diff
  0xfffffe000a04392c: add sp, sp, #0xd0
- 0xfffffe000a043930: retabsppc 0xfffffe000a0436c0
+ 0xfffffe000a03a340: retabsppc 0xfffffe000a03a0d0
```
##### `0xfffffe000a0439a4` → `0xfffffe000a03a3b4` (13 → 13 instrs)
```diff
  0xfffffe000a0439d0: add sp, sp, #0x20
- 0xfffffe000a0439d4: retabsppc 0xfffffe000a0439a8
+ 0xfffffe000a03a3e4: retabsppc 0xfffffe000a03a3b8
```
##### `0xfffffe000a0439d8` → `0xfffffe000a03a3e8` (19 → 19 instrs)
```diff
  0xfffffe000a043a1c: ldp x20, x19, [sp], #0x20
- 0xfffffe000a043a20: retabsppc 0xfffffe000a0439dc
+ 0xfffffe000a03a430: retabsppc 0xfffffe000a03a3ec
```
##### `0xfffffe000a043aac` → `0xfffffe000a03a4bc` (19 → 19 instrs — refs: 'IODARTMapperNub')
```diff
  0xfffffe000a043af0: ldp x29, x30, [sp], #0x10
- 0xfffffe000a043af4: retabsppc 0xfffffe000a043ab0
+ 0xfffffe000a03a504: retabsppc 0xfffffe000a03a4c0
```
##### `0xfffffe000a043b00` → `0xfffffe000a03a510` (14 → 14 instrs)
```diff
  0xfffffe000a043b30: ldp x29, x30, [sp], #0x10
- 0xfffffe000a043b34: retabsppc 0xfffffe000a043b04
+ 0xfffffe000a03a544: retabsppc 0xfffffe000a03a514
```
##### `0xfffffe000a043b38` → `0xfffffe000a03a548` (14 → 14 instrs)
```diff
  0xfffffe000a043b68: ldp x29, x30, [sp], #0x10
- 0xfffffe000a043b6c: retabsppc 0xfffffe000a043b3c
+ 0xfffffe000a03a57c: retabsppc 0xfffffe000a03a54c
```
##### `0xfffffe000a043b80` → `0xfffffe000a03a590` (15 → 15 instrs)
```diff
  0xfffffe000a043bb0: ldp x20, x19, [sp], #0x20
- 0xfffffe000a043bb4: autibsppc 0xfffffe000a043b84
+ 0xfffffe000a03a5c4: autibsppc 0xfffffe000a03a594
```
##### `0xfffffe000a043be4` → `0xfffffe000a03a5f4` (19 → 19 instrs — refs: 'IODARTMapperNub')
```diff
  0xfffffe000a043c28: ldp x29, x30, [sp], #0x10
- 0xfffffe000a043c2c: retabsppc 0xfffffe000a043be8
+ 0xfffffe000a03a63c: retabsppc 0xfffffe000a03a5f8
```
##### `0xfffffe000a043c30` → `0xfffffe000a03a640` (27 → 27 instrs)
```diff
  0xfffffe000a043c94: ldp x20, x19, [sp], #0x20
- 0xfffffe000a043c98: retabsppc 0xfffffe000a043c34
+ 0xfffffe000a03a6a8: retabsppc 0xfffffe000a03a644
```
</details>
