# DART High-Level Diff: 27.2 beta 4 (24B5110a) → 27.2 RC (24B115)

## Kext Overview

| Kext | Status | Functions (Old → New) | Changed / Added / Removed | Strings (+/-) |
| :--- | :--- | :---: | :---: | :---: |
| `com.apple.driver.AppleT8110DART` | `changed` | `171 → 172` | `85 / +1 / -0` | `+1 / -1` |
| `com.apple.driver.AudioSharedDARTMapperProxy` | `changed` | `158 → 158` | `59 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.IODARTFamily` | `changed` | `398 → 398` | `214 / +0 / -0` | `+0 / -0` |

## `com.apple.driver.AppleT8110DART` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe00077b2ba0` → `0xfffffe00077ae680`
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
| `0xfffffe00098191e4` | `0xfffffe00098138d0` | `125 → 141` | `24` | `/AppleT8110DART.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000981adb0` | `0xfffffe00098154dc` | `498 → 498` | `23` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `unknown`, +1 more |
| `0xfffffe0009816854` | `0xfffffe0009810f00` | `255 → 271` | `19` | `_prepareForPowerDown`, `AppleT8110DART`, `(%s) %s::%s: TLIMITs clamped. Client reset required!\n`, `/AppleT8110DART.h`, +4 more |
| `0xfffffe000981253c` | `0xfffffe000980ca0c` | `638 → 640` | `14` | `start`, `AppleT8110DART`, `(%s) %s::%s: Full state capture log option ignored -- requires l…`, `dart-id`, +8 more |
| `0xfffffe0009812f34` | `0xfffffe000980d40c` | `1034 → 1034` | `14` | `sids`, `bypass`, `bypass-address`, `pio-granularity`, +53 more |
| `0xfffffe000981a24c` | `0xfffffe0009814978` | `416 → 416` | `14` | `SMMU`, `DART`, ` after shutdown`, `_fatalException`, +28 more |
| `0xfffffe00098205ac` | `0xfffffe000981acd8` | `7 → 15` | `9` | — |
| `0xfffffe00098205c8` | `0xfffffe000981ad14` | `7 → 15` | `9` | — |
| `0xfffffe000981fc08` | `0xfffffe000981a334` | `230 → 230` | `8` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleT8110DART.cpp` |
| `0xfffffe00098163a0` | `0xfffffe0009810878` | `128 → 128` | `7` | `clock-protection-slice-index`, `dart-ungang-shared-ps`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000981c6e8` | `0xfffffe0009816e14` | `47 → 47` | `6` | — |
| `0xfffffe000981cec8` | `0xfffffe00098175f4` | `166 → 166` | `6` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleT8110DART.cpp` |
| `0xfffffe0009817c08` | `0xfffffe00098122f4` | `154 → 154` | `5` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009815a44` | `0xfffffe000980ff1c` | `599 → 599` | `4` | `dual-vc-llt-workaround-%d`, `filter-data-instance-%d`, `dapf-instance-%d`, `allow-dram-apf-slices-%d`, +7 more |
| `0xfffffe000981c860` | `0xfffffe0009816f8c` | `44 → 44` | `4` | — |
| `0xfffffe00098205e4` | `0xfffffe000981ad50` | `140 → 140` | `4` | `still`, `not`, `_gapfAssertState`, `AppleT8110DART`, +5 more |
| `0xfffffe00098158c8` | `0xfffffe000980fda0` | `95 → 95` | `3` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000981b5a0` | `0xfffffe0009815ccc` | `139 → 139` | `3` | — |
| `0xfffffe000981b7cc` | `0xfffffe0009815ef8` | `224 → 224` | `3` | — |
| `0xfffffe000981d160` | `0xfffffe000981788c` | `2709 → 2709` | `3` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009812280` | `0xfffffe000980c750` | `19 → 19` | `2` | `AppleT8110DART` |
| `0xfffffe0009812354` | `0xfffffe000980c824` | `15 → 15` | `2` | — |
| `0xfffffe00098123b8` | `0xfffffe000980c888` | `19 → 19` | `2` | `AppleT8110DART` |
| `0xfffffe0009812404` | `0xfffffe000980c8d4` | `27 → 27` | `2` | — |
| `0xfffffe0009815854` | `0xfffffe000980fd2c` | `16 → 16` | `2` | — |
| `0xfffffe00098165a0` | `0xfffffe0009810a78` | `72 → 72` | `2` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009816738` | `0xfffffe0009810de4` | `71 → 71` | `2` | — |
| `0xfffffe0009816cc0` | `0xfffffe00098113ac` | `53 → 53` | `2` | — |
| `0xfffffe0009817e70` | `0xfffffe000981255c` | `69 → 69` | `2` | — |
| `0xfffffe0009819098` | `0xfffffe0009813784` | `19 → 19` | `2` | — |
| `0xfffffe000981cd24` | `0xfffffe0009817450` | `105 → 105` | `2` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleT8110DART.cpp` |
| `0xfffffe000981fbb4` | `0xfffffe000981a2e0` | `21 → 21` | `2` | — |
| `0xfffffe00098202f4` | `0xfffffe000981aa20` | `124 → 124` | `2` | `_smmuInitializeStateCapture`, `AppleT8110DART`, `(%s) %s::%s: SMMU state capture %p\n`, `/AppleT8110DART.cpp`, +1 more |
| `0xfffffe00098204e4` | `0xfffffe000981ac10` | `50 → 50` | `2` | `_apfInitializeStateCapture`, `AppleT8110DART`, `(%s) %s::%s: APF state capture %p\n` |
| `0xfffffe0009821324` | `0xfffffe000981ba90` | `19 → 19` | `2` | — |
| `0xfffffe00098216f0` | `0xfffffe000981be5c` | `21 → 21` | `2` | `AppleT8110DART` |
| `0xfffffe00098122d4` | `0xfffffe000980c7a4` | `14 → 14` | `1` | — |
| `0xfffffe000981230c` | `0xfffffe000980c7dc` | `14 → 14` | `1` | — |
| `0xfffffe0009812484` | `0xfffffe000980c954` | `23 → 23` | `1` | — |
| `0xfffffe00098124e0` | `0xfffffe000980c9b0` | `23 → 23` | `1` | — |
| `0xfffffe0009813f5c` | `0xfffffe000980e434` | `1446 → 1446` | `1` | `protection-granularity`, `vm-size`, `vm-base`, `vm-alignment`, +23 more |
| `0xfffffe00098155f4` | `0xfffffe000980facc` | `152 → 152` | `1` | `dart-tunables-instance-%d`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00098166d4` | `0xfffffe0009810d80` | `25 → 25` | `1` | — |
| `0xfffffe0009816c50` | `0xfffffe000981133c` | `28 → 28` | `1` | — |
| `0xfffffe0009816d94` | `0xfffffe0009811480` | `85 → 85` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000981712c` | `0xfffffe0009811818` | `74 → 74` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009817254` | `0xfffffe0009811940` | `168 → 168` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00098174f4` | `0xfffffe0009811be0` | `90 → 90` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000981765c` | `0xfffffe0009811d48` | `109 → 109` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `"%s: failed to create dynamic SID %u for mapper %p: 0x%x" @%s:%d` |
| `0xfffffe0009817810` | `0xfffffe0009811efc` | `140 → 140` | `1` | `AppleT8110DART.cpp`, `"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffe0009817a40` | `0xfffffe000981212c` | `43 → 43` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `"%s: Unsupported DART version %x" @%s:%d` |
| `0xfffffe0009817b00` | `0xfffffe00098121ec` | `35 → 35` | `1` | — |
| `0xfffffe0009817b8c` | `0xfffffe0009812278` | `31 → 31` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009817f84` | `0xfffffe0009812670` | `40 → 40` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009818024` | `0xfffffe0009812710` | `144 → 144` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe00098182c8` | `0xfffffe00098129b4` | `177 → 177` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000981858c` | `0xfffffe0009812c78` | `189 → 189` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `(%s) %s:%u: VERIFY failed`, +2 more |
| `0xfffffe0009818880` | `0xfffffe0009812f6c` | `110 → 110` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0009818a38` | `0xfffffe0009813124` | `65 → 65` | `1` | — |
| `0xfffffe0009818b58` | `0xfffffe0009813244` | `75 → 75` | `1` | `%s-%d`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| … | … | … | … | _25 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 85)</i></summary>

##### `0xfffffe00098191e4` → `0xfffffe00098138d0` (125 → 141 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: VERIFY failed', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009819208: ldrb w8, [x0, #0xc60]
- 0xfffffe000981920c: tbz w8, #0x0, 0xfffffe0009819390
+ 0xfffffe00098138f8: tbz w8, #0x0, 0xfffffe0009813abc
  0xfffffe0009819214: bl 0xfffffe0009822010
- 0xfffffe0009819218: tbz w0, #0x0, 0xfffffe000981939c
+ 0xfffffe0009813904: tbz w0, #0x0, 0xfffffe0009813ac8
  0xfffffe000981921c: ldrb w8, [x19, #0xc66]
- 0xfffffe0009819220: tbz w8, #0x0, 0xfffffe00098193a8
+ 0xfffffe000981390c: tbz w8, #0x0, 0xfffffe0009813ad4
  0xfffffe0009819230: ldrb w8, [x19, #0xc64]
- 0xfffffe0009819234: tbz w8, #0x0, 0xfffffe000981934c
+ 0xfffffe0009813920: tbz w8, #0x0, 0xfffffe0009813a78
  0xfffffe0009819238: ldrb w8, [x19, #0xc6d]
- 0xfffffe000981923c: tbz w8, #0x0, 0xfffffe0009819250
+ 0xfffffe0009813928: tbz w8, #0x0, 0xfffffe0009813938
  0xfffffe0009819240: adrp x8, 0xfffffe000ba39000
- 0xfffffe0009819244: ldr x0, [x8, #0xfa0]
+ 0xfffffe0009813930: add x8, x8, #0xec0
+ 0xfffffe0009813934: b 0xfffffe0009813950
+ 0xfffffe0009813938: mov w8, #0x16a0
+ 0xfffffe000981393c: add x8, x19, x8
+ 0xfffffe0009813940: ldrb w8, [x8]
+ 0xfffffe0009813944: tbz w8, #0x0, 0xfffffe000981395c
+ 0xfffffe0009813948: mov w8, #0x16a8
+ 0xfffffe000981394c: add x8, x19, x8
+ 0xfffffe0009813950: ldr x0, [x8]
  0xfffffe0009819264: bl 0xfffffe0009822110
- 0xfffffe0009819268: cbnz w0, 0xfffffe00098193b4
+ 0xfffffe0009813974: cbnz w0, 0xfffffe0009813ae0
  0xfffffe0009819274: adrp x8, 0xfffffe000ba39000
- 0xfffffe0009819278: ldr x0, [x8, #0xfa0]
+ 0xfffffe0009813984: add x8, x8, #0xec0
+ 0xfffffe0009813988: b 0xfffffe00098139a4
+ 0xfffffe000981398c: mov w8, #0x16a0
+ 0xfffffe0009813990: add x8, x19, x8
+ 0xfffffe0009813994: ldrb w8, [x8]
+ 0xfffffe0009813998: tbz w8, #0x0, 0xfffffe00098139ac
+ 0xfffffe000981399c: mov w8, #0x16a8
+ 0xfffffe00098139a0: add x8, x19, x8
+ 0xfffffe00098139a4: ldr x0, [x8]
  ... (24 changed ops total, truncated)
```
##### `0xfffffe000981adb0` → `0xfffffe00098154dc` (498 → 498 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffe000981ae3c: lsr x13, x9, #14
- 0xfffffe000981ae40: add x10, x8, #0x8e8
+ 0xfffffe000981556c: add x10, x8, #0x8f8
  0xfffffe000981ae48: stp x9, x10, [x29, #-0x90]
- 0xfffffe000981ae4c: add x9, x8, #0x8c8
- 0xfffffe000981ae50: add x8, x8, #0x8d8
+ 0xfffffe0009815578: add x9, x8, #0x8d8
+ 0xfffffe000981557c: add x8, x8, #0x8e8
  0xfffffe000981ae54: stp x8, x9, [x29, #-0xa0]
- 0xfffffe000981ae58: mov w8, #0x1908
+ 0xfffffe0009815584: mov w8, #0x1918
  0xfffffe000981ae60: add x23, x21, #0x20
- 0xfffffe000981ae64: mov w8, #0x1928
+ 0xfffffe0009815590: mov w8, #0x1938
  0xfffffe000981ae6c: add x28, x21, #0x30
- 0xfffffe000981ae70: mov w8, #0x1890
+ 0xfffffe000981559c: mov w8, #0x18a0
  0xfffffe000981ae74: add x8, x19, x8
- 0xfffffe000981ae78: mov w9, #0x1848
+ 0xfffffe00098155a4: mov w9, #0x1858
  0xfffffe000981ae8c: str w9, [sp, #0x94]
- 0xfffffe000981ae90: mov w9, #0x1850
+ 0xfffffe00098155bc: mov w9, #0x1860
  0xfffffe000981ae98: str x9, [sp, #0x78]
- 0xfffffe000981ae9c: mov w9, #0x1858
+ 0xfffffe00098155c8: mov w9, #0x1868
  0xfffffe000981aea4: str x9, [sp, #0x80]
- 0xfffffe000981aea8: mov w9, #0x1810
+ 0xfffffe00098155d4: mov w9, #0x1820
  0xfffffe000981aed4: tst w12, #0x8
- 0xfffffe000981aed8: mov w9, #0x1830
+ 0xfffffe0009815604: mov w9, #0x1840
+ 0xfffffe0009815608: mov w10, #0x1838
+ 0xfffffe000981560c: csel x9, x10, x9, eq
+ 0xfffffe0009815610: tst w12, #0xc
+ 0xfffffe0009815614: mov w10, #0x1830
+ 0xfffffe0009815618: csel x9, x10, x9, eq
+ 0xfffffe000981561c: tst w12, #0xe
  0xfffffe000981aee0: csel x9, x10, x9, eq
- 0xfffffe000981aee4: tst w12, #0xc
- 0xfffffe000981aee8: mov w10, #0x1820
- 0xfffffe000981aeec: csel x9, x10, x9, eq
- 0xfffffe000981aef0: tst w12, #0xe
- 0xfffffe000981aef4: mov w10, #0x1818
- 0xfffffe000981aef8: csel x9, x10, x9, eq
  ... (23 changed ops total, truncated)
```
##### `0xfffffe0009816854` → `0xfffffe0009810f00` (255 → 271 instrs — refs: '_prepareForPowerDown', 'AppleT8110DART', '(%s) %s::%s: TLIMITs clamped. Client reset required!\n')
```diff
  0xfffffe000981688c: bl 0xfffffe0009822010
- 0xfffffe0009816890: tbz w0, #0x0, 0xfffffe0009816bdc
+ 0xfffffe0009810f3c: tbz w0, #0x0, 0xfffffe00098112c8
  0xfffffe0009816894: ldrb w8, [x19, #0xc60]
- 0xfffffe0009816898: tbz w8, #0x0, 0xfffffe0009816be8
+ 0xfffffe0009810f44: tbz w8, #0x0, 0xfffffe00098112d4
  0xfffffe00098168a4: ldrb w8, [x19, #0xc67]
- 0xfffffe00098168a8: tbnz w8, #0x0, 0xfffffe0009816bf4
+ 0xfffffe0009810f54: tbnz w8, #0x0, 0xfffffe00098112e0
  0xfffffe00098168d0: bl 0xfffffe0009822110
- 0xfffffe00098168d4: cbnz w0, 0xfffffe0009816c3c
+ 0xfffffe0009810f80: cbnz w0, 0xfffffe0009811328
  0xfffffe0009816974: cmp x24, #0x4
- 0xfffffe0009816978: b.hs 0xfffffe0009816bac
+ 0xfffffe0009811024: b.hs 0xfffffe0009811298
  0xfffffe00098169a0: cmp x24, #0x2
- 0xfffffe00098169a4: b.hs 0xfffffe0009816ba0
+ 0xfffffe0009811050: b.hs 0xfffffe000981128c
  0xfffffe00098169dc: b 0xfffffe00098169f8
- 0xfffffe00098169e0: cbnz x24, 0xfffffe0009816bb8
+ 0xfffffe000981108c: cbnz x24, 0xfffffe00098112a4
  0xfffffe0009816ac4: mov w9, #0xd46
- 0xfffffe0009816ac8: b 0xfffffe0009816c44
+ 0xfffffe0009811174: b 0xfffffe0009811330
  0xfffffe0009816ad0: cmp w21, w8
- 0xfffffe0009816ad4: b.hs 0xfffffe0009816c0c
+ 0xfffffe0009811180: b.hs 0xfffffe00098112f8
  0xfffffe0009816ad8: ldrb w8, [x19, #0xc69]
- 0xfffffe0009816adc: tbnz w8, #0x0, 0xfffffe0009816b6c
+ 0xfffffe0009811188: tbnz w8, #0x0, 0xfffffe0009811258
  0xfffffe0009816ae8: adrp x8, 0xfffffe000ba39000
- 0xfffffe0009816aec: ldr x0, [x8, #0xfa0]
+ 0xfffffe0009811198: add x8, x8, #0xec0
+ 0xfffffe000981119c: b 0xfffffe00098111b8
+ 0xfffffe00098111a0: mov w8, #0x16a0
+ 0xfffffe00098111a4: add x8, x19, x8
+ 0xfffffe00098111a8: ldrb w8, [x8]
+ 0xfffffe00098111ac: tbz w8, #0x0, 0xfffffe00098111c0
+ 0xfffffe00098111b0: mov w8, #0x16a8
+ 0xfffffe00098111b4: add x8, x19, x8
+ 0xfffffe00098111b8: ldr x0, [x8]
  ... (19 changed ops total, truncated)
```
##### `0xfffffe000981253c` → `0xfffffe000980ca0c` (638 → 640 instrs — refs: 'start', 'AppleT8110DART', '(%s) %s::%s: Full state capture log option ignored -- requir')
```diff
  0xfffffe00098125d4: blraa x8, x17
- 0xfffffe00098125d8: tbz w0, #0x0, 0xfffffe0009812ec4
+ 0xfffffe000980caa8: tbz w0, #0x0, 0xfffffe000980d39c
  0xfffffe0009812668: str x0, [x19, #0xc28]
- 0xfffffe000981266c: cbz x0, 0xfffffe0009812ed0
+ 0xfffffe000980cb3c: cbz x0, 0xfffffe000980d3a8
  0xfffffe00098126b8: bl 0xfffffe0009821fc0
- 0xfffffe00098126bc: cbz x0, 0xfffffe0009812edc
+ 0xfffffe000980cb8c: cbz x0, 0xfffffe000980d3b4
  0xfffffe00098126e0: cmp w0, #0x4
- 0xfffffe00098126e4: b.ne 0xfffffe0009812ee8
+ 0xfffffe000980cbb4: b.ne 0xfffffe000980d3c0
  0xfffffe0009812744: bl 0xfffffe0009821fc0
- 0xfffffe0009812748: cbz x0, 0xfffffe0009812ef4
+ 0xfffffe000980cc18: cbz x0, 0xfffffe000980d3cc
  0xfffffe0009812778: ccmp w9, #0x0, #0x0, ls
- 0xfffffe000981277c: b.ne 0xfffffe0009812f00
+ 0xfffffe000980cc4c: b.ne 0xfffffe000980d3d8
  0xfffffe0009812814: cmp w16, w14
- 0xfffffe0009812818: b.ne 0xfffffe0009812e84
- 0xfffffe000981281c: ldr w16, [x19, #0x17b0]
+ 0xfffffe000980cce8: b.ne 0xfffffe000980d35c
+ 0xfffffe000980ccec: ldr w16, [x19, #0x17c0]
  0xfffffe0009812820: cmp w16, #0x2
- 0xfffffe0009812824: b.hs 0xfffffe0009812e6c
+ 0xfffffe000980ccf4: b.hs 0xfffffe000980d344
  0xfffffe0009812828: add w3, w16, #0x1
- 0xfffffe000981282c: str w3, [x19, #0x17b0]
+ 0xfffffe000980ccfc: str w3, [x19, #0x17c0]
  0xfffffe000981285c: cmp w16, w1
- 0xfffffe0009812860: b.ne 0xfffffe0009812e84
- 0xfffffe0009812864: ldr w16, [x19, #0x16a4]
+ 0xfffffe000980cd30: b.ne 0xfffffe000980d35c
+ 0xfffffe000980cd34: ldr w16, [x19, #0x16b0]
  0xfffffe0009812868: cmp w16, #0x4
- 0xfffffe000981286c: b.hs 0xfffffe0009812e54
+ 0xfffffe000980cd3c: b.hs 0xfffffe000980d32c
  0xfffffe0009812870: add w3, w16, #0x1
- 0xfffffe0009812874: str w3, [x19, #0x16a4]
+ 0xfffffe000980cd44: str w3, [x19, #0x16b0]
  ... (14 changed ops total, truncated)
```
##### `0xfffffe0009812f34` → `0xfffffe000980d40c` (1034 → 1034 instrs — refs: 'sids', 'bypass', 'bypass-address')
```diff
  0xfffffe00098135fc: cbz x0, 0xfffffe0009813608
- 0xfffffe0009813600: ldr w8, [x19, #0x16a4]
+ 0xfffffe000980dad8: ldr w8, [x19, #0x16b0]
  0xfffffe00098136d0: ldr w8, [x19, #0x14d8]
- 0xfffffe00098136d4: ldr w9, [x19, #0x16a4]
+ 0xfffffe000980dbac: ldr w9, [x19, #0x16b0]
  0xfffffe00098136d8: add w8, w9, w8
- 0xfffffe00098136dc: ldr w9, [x19, #0x1728]
- 0xfffffe00098136e0: ldr w10, [x19, #0x17b0]
+ 0xfffffe000980dbb4: ldr w9, [x19, #0x1738]
+ 0xfffffe000980dbb8: ldr w10, [x19, #0x17c0]
  0xfffffe00098136e8: add w8, w8, w9
- 0xfffffe00098136ec: ldr w9, [x19, #0x17b4]
- 0xfffffe00098136f0: ldr w10, [x19, #0x17b8]
+ 0xfffffe000980dbc4: ldr w9, [x19, #0x17c4]
+ 0xfffffe000980dbc8: ldr w10, [x19, #0x17c8]
  0xfffffe0009813b04: bl 0xfffffe0009822070
- 0xfffffe0009813b08: str x0, [x19, #0x17f0]
+ 0xfffffe000980dfe0: str x0, [x19, #0x1800]
  0xfffffe0009813b18: bl 0xfffffe0009822070
- 0xfffffe0009813b1c: str x0, [x19, #0x17f8]
+ 0xfffffe000980dff4: str x0, [x19, #0x1808]
  0xfffffe0009813b2c: bl 0xfffffe0009822070
- 0xfffffe0009813b30: str x0, [x19, #0x1800]
+ 0xfffffe000980e008: str x0, [x19, #0x1810]
  0xfffffe0009813b40: bl 0xfffffe0009822070
- 0xfffffe0009813b44: str x0, [x19, #0x1808]
+ 0xfffffe000980e01c: str x0, [x19, #0x1818]
  0xfffffe0009813b54: bl 0xfffffe0009822070
- 0xfffffe0009813b58: str x0, [x19, #0x1810]
+ 0xfffffe000980e030: str x0, [x19, #0x1820]
  0xfffffe0009813b68: bl 0xfffffe0009822070
- 0xfffffe0009813b6c: str x0, [x19, #0x1818]
+ 0xfffffe000980e044: str x0, [x19, #0x1828]
  0xfffffe0009813b7c: bl 0xfffffe0009822070
- 0xfffffe0009813b80: str x0, [x19, #0x1820]
+ 0xfffffe000980e058: str x0, [x19, #0x1830]
  0xfffffe0009813b90: bl 0xfffffe0009822070
- 0xfffffe0009813b94: str x0, [x19, #0x1828]
+ 0xfffffe000980e06c: str x0, [x19, #0x1838]
  ... (14 changed ops total, truncated)
```
##### `0xfffffe000981a24c` → `0xfffffe0009814978` (416 → 416 instrs — refs: 'SMMU', 'DART', ' after shutdown')
```diff
  0xfffffe000981a3f8: mov w9, #0x4000
- 0xfffffe000981a3fc: mov w10, #0x1890
+ 0xfffffe0009814b28: mov w10, #0x18a0
  0xfffffe000981a430: mov w9, #0x1
- 0xfffffe000981a434: mov w10, #0x1818
+ 0xfffffe0009814b60: mov w10, #0x1828
  0xfffffe000981a454: mov w9, #0x2
- 0xfffffe000981a458: mov w10, #0x1820
+ 0xfffffe0009814b84: mov w10, #0x1830
  0xfffffe000981a478: mov w9, #0x4
- 0xfffffe000981a47c: mov w10, #0x1828
+ 0xfffffe0009814ba8: mov w10, #0x1838
  0xfffffe000981a49c: mov w8, #0x1
- 0xfffffe000981a4a0: mov w10, #0x1830
+ 0xfffffe0009814bcc: mov w10, #0x1840
  0xfffffe000981a56c: add sp, sp, #0xc0
- 0xfffffe000981a570: retabsppc 0xfffffe000981a250
+ 0xfffffe0009814c9c: retabsppc 0xfffffe000981497c
  0xfffffe000981a584: mov w8, #0x1
- 0xfffffe000981a588: mov w10, #0x1838
+ 0xfffffe0009814cb4: mov w10, #0x1848
  0xfffffe000981a5a4: ldrsw x16, [x17, x16, lsl #2]
- 0xfffffe000981a5a8: adr x17, 0xfffffe000981a5a8
+ 0xfffffe0009814cd4: adr x17, 0xfffffe0009814cd4
  0xfffffe000981a5b8: mov w9, #0x20
- 0xfffffe000981a5bc: mov w10, #0x1840
+ 0xfffffe0009814ce8: mov w10, #0x1850
  0xfffffe000981a5d0: mov w9, #0x2000
- 0xfffffe000981a5d4: mov w10, #0x1888
+ 0xfffffe0009814d00: mov w10, #0x1898
  0xfffffe000981a5e8: mov w9, #0x800
- 0xfffffe000981a5ec: mov w10, #0x1878
+ 0xfffffe0009814d18: mov w10, #0x1888
  0xfffffe000981a614: mov w9, #0x100000
- 0xfffffe000981a618: mov w10, #0x18a8
+ 0xfffffe0009814d44: mov w10, #0x18b8
  0xfffffe000981a62c: mov w9, #0x1000
- 0xfffffe000981a630: mov w10, #0x1880
+ 0xfffffe0009814d5c: mov w10, #0x1890
  0xfffffe000981a648: mov w9, #0x400
- 0xfffffe000981a64c: mov w10, #0x1870
+ 0xfffffe0009814d78: mov w10, #0x1880
  ... (14 changed ops total, truncated)
```
##### `0xfffffe00098205ac` → `0xfffffe000981acd8` (7 → 15 instrs)
```diff
  0xfffffe00098205b8: adrp x8, 0xfffffe000ba39000
- 0xfffffe00098205bc: ldr x0, [x8, #0xfa0]
+ 0xfffffe000981ace8: add x8, x8, #0xec0
+ 0xfffffe000981acec: b 0xfffffe000981ad08
+ 0xfffffe000981acf0: mov w8, #0x16a0
+ 0xfffffe000981acf4: add x8, x0, x8
+ 0xfffffe000981acf8: ldrb w8, [x8]
+ 0xfffffe000981acfc: tbz w8, #0x0, 0xfffffe000981ad10
+ 0xfffffe000981ad00: mov w8, #0x16a8
+ 0xfffffe000981ad04: add x8, x0, x8
+ 0xfffffe000981ad08: ldr x0, [x8]
```
##### `0xfffffe00098205c8` → `0xfffffe000981ad14` (7 → 15 instrs)
```diff
  0xfffffe00098205d4: adrp x8, 0xfffffe000ba39000
- 0xfffffe00098205d8: ldr x0, [x8, #0xfa0]
+ 0xfffffe000981ad24: add x8, x8, #0xec0
+ 0xfffffe000981ad28: b 0xfffffe000981ad44
+ 0xfffffe000981ad2c: mov w8, #0x16a0
+ 0xfffffe000981ad30: add x8, x0, x8
+ 0xfffffe000981ad34: ldrb w8, [x8]
+ 0xfffffe000981ad38: tbz w8, #0x0, 0xfffffe000981ad4c
+ 0xfffffe000981ad3c: mov w8, #0x16a8
+ 0xfffffe000981ad40: add x8, x0, x8
+ 0xfffffe000981ad44: ldr x0, [x8]
```
##### `0xfffffe000981fc08` → `0xfffffe000981a334` (230 → 230 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed', '/AppleT8110DART.cpp')
```diff
  0xfffffe000981fc18: add x29, sp, #0x20
- 0xfffffe000981fc1c: mov w8, #0x1730
+ 0xfffffe000981a348: mov w8, #0x1740
  0xfffffe000981fcc4: mov w14, #0x70
- 0xfffffe000981fcc8: ldr w16, [x0, #0x1728]
+ 0xfffffe000981a3f4: ldr w16, [x0, #0x1738]
  0xfffffe000981fd28: mov x3, x9
- 0xfffffe000981fd2c: ldr w16, [x0, #0x1728]
+ 0xfffffe000981a458: ldr w16, [x0, #0x1738]
  0xfffffe000981fd88: mov x3, x9
- 0xfffffe000981fd8c: ldr w16, [x0, #0x1728]
+ 0xfffffe000981a4b8: ldr w16, [x0, #0x1738]
  0xfffffe000981fde8: mov x3, x9
- 0xfffffe000981fdec: ldr w16, [x0, #0x1728]
+ 0xfffffe000981a518: ldr w16, [x0, #0x1738]
  0xfffffe000981fe48: mov x3, x9
- 0xfffffe000981fe4c: ldr w16, [x0, #0x1728]
+ 0xfffffe000981a578: ldr w16, [x0, #0x1738]
  0xfffffe000981feb4: orr x4, x15, x14, lsl #4
- 0xfffffe000981feb8: ldr w16, [x0, #0x1728]
+ 0xfffffe000981a5e4: ldr w16, [x0, #0x1738]
  0xfffffe000981ff18: add sp, sp, #0x30
- 0xfffffe000981ff1c: retabsppc 0xfffffe000981fc0c
+ 0xfffffe000981a648: retabsppc 0xfffffe000981a338
```
##### `0xfffffe00098163a0` → `0xfffffe0009810878` (128 → 128 instrs — refs: 'clock-protection-slice-index', 'dart-ungang-shared-ps', '/AppleT8110DART.cpp')
```diff
  0xfffffe00098163bc: movi.2d v0, #0000000000000000
+ 0xfffffe0009810898: str q0, [x0, #0x17f0]
  0xfffffe00098163c4: str q0, [x0, #0x17d0]
- 0xfffffe00098163c8: str q0, [x0, #0x17c0]
  0xfffffe00098163d8: mov x19, x0
- 0xfffffe00098163dc: ldr w8, [x0, #0x17b0]
+ 0xfffffe00098108b4: ldr w8, [x0, #0x17c0]
  0xfffffe0009816450: ldr w9, [x19, #0x14d8]
- 0xfffffe0009816454: ldr w10, [x19, #0x17b0]
+ 0xfffffe000981092c: ldr w10, [x19, #0x17c0]
  0xfffffe0009816480: blraa x8, x16
- 0xfffffe0009816484: ldr w14, [x19, #0x17b0]
+ 0xfffffe000981095c: ldr w14, [x19, #0x17c0]
  0xfffffe00098164f0: b.ne 0xfffffe00098164bc
- 0xfffffe00098164f4: ldr w14, [x19, #0x17b0]
+ 0xfffffe00098109cc: ldr w14, [x19, #0x17c0]
  0xfffffe0009816560: add sp, sp, #0x50
- 0xfffffe0009816564: retabsppc 0xfffffe00098163a4
+ 0xfffffe0009810a3c: retabsppc 0xfffffe000981087c
```
##### `0xfffffe000981c6e8` → `0xfffffe0009816e14` (47 → 47 instrs)
```diff
  0xfffffe000981c724: b.lo 0xfffffe000981c70c
- 0xfffffe000981c728: ldr w8, [x19, #0x16a4]
+ 0xfffffe0009816e54: ldr w8, [x19, #0x16b0]
  0xfffffe000981c730: mov x20, #0x0
- 0xfffffe000981c734: mov w9, #0x16a8
+ 0xfffffe0009816e60: mov w9, #0x16b8
  0xfffffe000981c754: str w0, [x22]
- 0xfffffe000981c758: ldr w8, [x19, #0x16a4]
+ 0xfffffe0009816e84: ldr w8, [x19, #0x16b0]
  0xfffffe000981c764: b.lo 0xfffffe000981c73c
- 0xfffffe000981c768: ldr w8, [x19, #0x1728]
+ 0xfffffe0009816e94: ldr w8, [x19, #0x1738]
  0xfffffe000981c780: add w20, w20, #0x1
- 0xfffffe000981c784: ldr w8, [x19, #0x1728]
+ 0xfffffe0009816eb0: ldr w8, [x19, #0x1738]
  0xfffffe000981c798: ldp x22, x21, [sp], #0x30
- 0xfffffe000981c79c: autibsppc 0xfffffe000981c6e8
+ 0xfffffe0009816ec8: autibsppc 0xfffffe0009816e14
```
##### `0xfffffe000981cec8` → `0xfffffe00098175f4` (166 → 166 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed', '/AppleT8110DART.cpp')
```diff
  0xfffffe000981cf08: stp q0, q0, [sp, #0x20]
- 0xfffffe000981cf0c: ldr w8, [x0, #0x16a4]
+ 0xfffffe0009817638: ldr w8, [x0, #0x16b0]
  0xfffffe000981cf14: mov x9, #0x0
- 0xfffffe000981cf18: mov w10, #0x16a8
+ 0xfffffe0009817644: mov w10, #0x16b8
  0xfffffe000981cf58: mov x20, #0x0
- 0xfffffe000981cf5c: mov w8, #0x16a8
+ 0xfffffe0009817688: mov w8, #0x16b8
  0xfffffe000981cf84: cbnz w0, 0xfffffe000981d148
- 0xfffffe000981cf88: ldr w8, [x19, #0x16a4]
+ 0xfffffe00098176b4: ldr w8, [x19, #0x16b0]
  0xfffffe000981d0a0: str x8, [x9, #0x8]
- 0xfffffe000981d0a4: ldr w8, [x19, #0x16a4]
+ 0xfffffe00098177d0: ldr w8, [x19, #0x16b0]
  0xfffffe000981d0f8: add sp, sp, #0xb0
- 0xfffffe000981d0fc: retabsppc 0xfffffe000981cecc
+ 0xfffffe0009817828: retabsppc 0xfffffe00098175f8
```
##### `0xfffffe0009817c08` → `0xfffffe00098122f4` (154 → 154 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009817d0c: b.lo 0xfffffe0009817cf4
- 0xfffffe0009817d10: ldr w8, [x19, #0x16a4]
+ 0xfffffe00098123fc: ldr w8, [x19, #0x16b0]
  0xfffffe0009817d28: add w20, w20, #0x1
- 0xfffffe0009817d2c: ldr w8, [x19, #0x16a4]
+ 0xfffffe0009812418: ldr w8, [x19, #0x16b0]
  0xfffffe0009817d34: b.lo 0xfffffe0009817d1c
- 0xfffffe0009817d38: ldr w8, [x19, #0x1728]
+ 0xfffffe0009812424: ldr w8, [x19, #0x1738]
  0xfffffe0009817d50: add w20, w20, #0x1
- 0xfffffe0009817d54: ldr w8, [x19, #0x1728]
+ 0xfffffe0009812440: ldr w8, [x19, #0x1738]
  0xfffffe0009817e38: add sp, sp, #0x50
- 0xfffffe0009817e3c: retabsppc 0xfffffe0009817c0c
+ 0xfffffe0009812528: retabsppc 0xfffffe00098122f8
```
##### `0xfffffe0009815a44` → `0xfffffe000980ff1c` (599 → 599 instrs — refs: 'dual-vc-llt-workaround-%d', 'filter-data-instance-%d', 'dapf-instance-%d')
```diff
  0xfffffe0009815ab8: mov x8, #0x0
- 0xfffffe0009815abc: mov w9, #0x1730
+ 0xfffffe000980ff94: mov w9, #0x1740
  0xfffffe0009815b40: mov x21, x0
- 0xfffffe0009815b44: ldr w8, [x19, #0x1728]
+ 0xfffffe000981001c: ldr w8, [x19, #0x1738]
  0xfffffe0009815d3c: bl 0xfffffe0009822070
- 0xfffffe0009815d40: mov w8, #0x1730
+ 0xfffffe0009810218: mov w8, #0x1740
  0xfffffe000981620c: ldp x28, x27, [sp], #0x60
- 0xfffffe0009816210: retabsppc 0xfffffe0009815a48
+ 0xfffffe00098106e8: retabsppc 0xfffffe000980ff20
```
##### `0xfffffe000981c860` → `0xfffffe0009816f8c` (44 → 44 instrs)
```diff
  0xfffffe000981c8c4: b.ne 0xfffffe000981c8fc
- 0xfffffe000981c8c8: ldr w8, [x19, #0x16a4]
+ 0xfffffe0009816ff4: ldr w8, [x19, #0x16b0]
  0xfffffe000981c8e0: add w20, w20, #0x1
- 0xfffffe000981c8e4: ldr w8, [x19, #0x16a4]
+ 0xfffffe0009817010: ldr w8, [x19, #0x16b0]
  0xfffffe000981c8f4: ldp x20, x19, [sp], #0x20
- 0xfffffe000981c8f8: retabsppc 0xfffffe000981c864
+ 0xfffffe0009817024: retabsppc 0xfffffe0009816f90
  0xfffffe000981c904: ldp x20, x19, [sp], #0x20
- 0xfffffe000981c908: autibsppc 0xfffffe000981c864
+ 0xfffffe0009817034: autibsppc 0xfffffe0009816f90
```
##### `0xfffffe00098205e4` → `0xfffffe000981ad50` (140 → 140 instrs — refs: 'still', 'not', '_gapfAssertState')
```diff
  0xfffffe0009820618: mov x19, x0
- 0xfffffe000982061c: ldr w8, [x0, #0x17b0]
+ 0xfffffe000981ad88: ldr w8, [x0, #0x17c0]
  0xfffffe000982063c: add x25, x19, x9
- 0xfffffe0009820640: mov w9, #0x17c0
+ 0xfffffe000981adac: mov w9, #0x17d0
  0xfffffe000982076c: b.lo 0xfffffe000982068c
- 0xfffffe0009820770: ldr w8, [x19, #0x17b0]
+ 0xfffffe000981aedc: ldr w8, [x19, #0x17c0]
  0xfffffe0009820798: add sp, sp, #0xc0
- 0xfffffe000982079c: retabsppc 0xfffffe00098205e8
+ 0xfffffe000981af08: retabsppc 0xfffffe000981ad54
```
##### `0xfffffe00098158c8` → `0xfffffe000980fda0` (95 → 95 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009815908: mov x8, #0x0
- 0xfffffe000981590c: mov w9, #0x16a8
+ 0xfffffe000980fde4: mov w9, #0x16b8
  0xfffffe0009815948: bl 0xfffffe0009822070
- 0xfffffe000981594c: mov w8, #0x16a8
+ 0xfffffe000980fe24: mov w8, #0x16b8
  0xfffffe0009815a00: add sp, sp, #0x60
- 0xfffffe0009815a04: retabsppc 0xfffffe00098158cc
+ 0xfffffe000980fedc: retabsppc 0xfffffe000980fda4
```
##### `0xfffffe000981b5a0` → `0xfffffe0009815ccc` (139 → 139 instrs)
```diff
  0xfffffe000981b774: str xzr, [x19, #0x68]
- 0xfffffe000981b778: ldr w8, [x22, #0x16a4]
+ 0xfffffe0009815ea4: ldr w8, [x22, #0x16b0]
  0xfffffe000981b780: mov x9, #0x0
- 0xfffffe000981b784: mov w10, #0x16a8
+ 0xfffffe0009815eb0: mov w10, #0x16b8
  0xfffffe000981b7c4: ldp x24, x23, [sp], #0x40
- 0xfffffe000981b7c8: retabsppc 0xfffffe000981b5a4
+ 0xfffffe0009815ef4: retabsppc 0xfffffe0009815cd0
```
##### `0xfffffe000981b7cc` → `0xfffffe0009815ef8` (224 → 224 instrs)
```diff
  0xfffffe000981bab8: str xzr, [x19, #0x68]
- 0xfffffe000981babc: ldr w8, [x22, #0x16a4]
+ 0xfffffe00098161e8: ldr w8, [x22, #0x16b0]
  0xfffffe000981bac4: mov x9, #0x0
- 0xfffffe000981bac8: mov w10, #0x16a8
+ 0xfffffe00098161f4: mov w10, #0x16b8
  0xfffffe000981bb44: ldp x26, x25, [sp], #0x50
- 0xfffffe000981bb48: retabsppc 0xfffffe000981b7d0
+ 0xfffffe0009816274: retabsppc 0xfffffe0009815efc
```
##### `0xfffffe000981d160` → `0xfffffe000981788c` (2709 → 2709 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000981d1b8: ldr x23, [x10]
- 0xfffffe000981d1bc: ldr w10, [x0, #0x16a4]
+ 0xfffffe00098178e8: ldr w10, [x0, #0x16b0]
  0xfffffe000981d1c4: mov x8, #0x0
- 0xfffffe000981d1c8: mov w9, #0x16a8
+ 0xfffffe00098178f4: mov w9, #0x16b8
  0xfffffe000981ec94: add sp, sp, #0x90
- 0xfffffe000981ec98: retabsppc 0xfffffe000981d164
+ 0xfffffe00098193c4: retabsppc 0xfffffe0009817890
```
##### `0xfffffe0009812280` → `0xfffffe000980c750` (19 → 19 instrs — refs: 'AppleT8110DART')
```diff
  0xfffffe000981229c: ldr x2, [x2, #0x878]
- 0xfffffe00098122a0: mov w3, #0x1968
+ 0xfffffe000980c770: mov w3, #0x1978
  0xfffffe00098122c4: ldp x29, x30, [sp], #0x10
- 0xfffffe00098122c8: retabsppc 0xfffffe0009812284
+ 0xfffffe000980c798: retabsppc 0xfffffe000980c754
```
##### `0xfffffe0009812354` → `0xfffffe000980c824` (15 → 15 instrs)
```diff
  0xfffffe0009812378: mov x1, x19
- 0xfffffe000981237c: mov w2, #0x1968
+ 0xfffffe000980c84c: mov w2, #0x1978
  0xfffffe0009812384: ldp x20, x19, [sp], #0x20
- 0xfffffe0009812388: autibsppc 0xfffffe0009812358
+ 0xfffffe000980c858: autibsppc 0xfffffe000980c828
```
##### `0xfffffe00098123b8` → `0xfffffe000980c888` (19 → 19 instrs — refs: 'AppleT8110DART')
```diff
  0xfffffe00098123d4: ldr x2, [x2, #0x878]
- 0xfffffe00098123d8: mov w3, #0x1968
+ 0xfffffe000980c8a8: mov w3, #0x1978
  0xfffffe00098123fc: ldp x29, x30, [sp], #0x10
- 0xfffffe0009812400: retabsppc 0xfffffe00098123bc
+ 0xfffffe000980c8d0: retabsppc 0xfffffe000980c88c
```
##### `0xfffffe0009812404` → `0xfffffe000980c8d4` (27 → 27 instrs)
```diff
  0xfffffe000981241c: add x0, x0, #0x10
- 0xfffffe0009812420: mov w1, #0x1968
+ 0xfffffe000980c8f0: mov w1, #0x1978
  0xfffffe0009812468: ldp x20, x19, [sp], #0x20
- 0xfffffe000981246c: retabsppc 0xfffffe0009812408
+ 0xfffffe000980c93c: retabsppc 0xfffffe000980c8d8
```
##### `0xfffffe0009815854` → `0xfffffe000980fd2c` (16 → 16 instrs)
```diff
  0xfffffe0009815854: bti c
- 0xfffffe0009815858: mov w8, #0x16a8
+ 0xfffffe000980fd30: mov w8, #0x16b8
  0xfffffe0009815870: stp q0, q0, [x8]
- 0xfffffe0009815874: ldr w8, [x0, #0x16a4]
+ 0xfffffe000980fd4c: ldr w8, [x0, #0x16b0]
```
##### `0xfffffe00098165a0` → `0xfffffe0009810a78` (72 → 72 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe00098165ec: bl 0xfffffe0009822070
- 0xfffffe00098165f0: mov w8, #0x17c0
+ 0xfffffe0009810ac8: mov w8, #0x17d0
  0xfffffe000981667c: add sp, sp, #0x50
- 0xfffffe0009816680: retabsppc 0xfffffe00098165a4
+ 0xfffffe0009810b58: retabsppc 0xfffffe0009810a7c
```
##### `0xfffffe0009816738` → `0xfffffe0009810de4` (71 → 71 instrs)
```diff
  0xfffffe0009816784: ldp x22, x21, [sp], #0x30
- 0xfffffe0009816788: autibsppc 0xfffffe000981673c
+ 0xfffffe0009810e34: autibsppc 0xfffffe0009810de8
  0xfffffe0009816844: ldp x22, x21, [sp], #0x30
- 0xfffffe0009816848: retabsppc 0xfffffe000981673c
+ 0xfffffe0009810ef4: retabsppc 0xfffffe0009810de8
```
##### `0xfffffe0009816cc0` → `0xfffffe00098113ac` (53 → 53 instrs)
```diff
  0xfffffe0009816d18: mov w10, #0x100
- 0xfffffe0009816d1c: ldr w11, [x19, #0x16a4]
+ 0xfffffe0009811408: ldr w11, [x19, #0x16b0]
  0xfffffe0009816d8c: ldp x20, x19, [sp], #0x20
- 0xfffffe0009816d90: retabsppc 0xfffffe0009816cc4
+ 0xfffffe000981147c: retabsppc 0xfffffe00098113b0
```
##### `0xfffffe0009817e70` → `0xfffffe000981255c` (69 → 69 instrs)
```diff
  0xfffffe0009817f04: ldp x22, x21, [sp], #0x30
- 0xfffffe0009817f08: retabsppc 0xfffffe0009817e74
+ 0xfffffe00098125f4: retabsppc 0xfffffe0009812560
  0xfffffe0009817f70: ldp x22, x21, [sp], #0x30
- 0xfffffe0009817f74: autibsppc 0xfffffe0009817e74
+ 0xfffffe0009812660: autibsppc 0xfffffe0009812560
```
##### `0xfffffe0009819098` → `0xfffffe0009813784` (19 → 19 instrs)
```diff
  0xfffffe00098190c4: ldp x20, x19, [sp], #0x20
- 0xfffffe00098190c8: autibsppc 0xfffffe000981909c
+ 0xfffffe00098137b4: autibsppc 0xfffffe0009813788
  0xfffffe00098190d8: ldp x20, x19, [sp], #0x20
- 0xfffffe00098190dc: autibsppc 0xfffffe000981909c
+ 0xfffffe00098137c8: autibsppc 0xfffffe0009813788
```
##### `0xfffffe000981cd24` → `0xfffffe0009817450` (105 → 105 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed', '/AppleT8110DART.cpp')
```diff
  0xfffffe000981cd48: add x29, sp, #0x70
- 0xfffffe000981cd4c: mov w8, #0x16a8
+ 0xfffffe0009817478: mov w8, #0x16b8
  0xfffffe000981ce88: add sp, sp, #0x80
- 0xfffffe000981ce8c: retabsppc 0xfffffe000981cd28
+ 0xfffffe00098175b8: retabsppc 0xfffffe0009817454
```
##### `0xfffffe000981fbb4` → `0xfffffe000981a2e0` (21 → 21 instrs)
```diff
  0xfffffe000981fbc4: add x29, sp, #0x10
- 0xfffffe000981fbc8: mov w8, #0x16a8
+ 0xfffffe000981a2f4: mov w8, #0x16b8
  0xfffffe000981fc00: ldp x20, x19, [sp], #0x20
- 0xfffffe000981fc04: retabsppc 0xfffffe000981fbb8
+ 0xfffffe000981a330: retabsppc 0xfffffe000981a2e4
```
##### `0xfffffe00098202f4` → `0xfffffe000981aa20` (124 → 124 instrs — refs: '_smmuInitializeStateCapture', 'AppleT8110DART', '(%s) %s::%s: SMMU state capture %p\n')
```diff
  0xfffffe0009820318: mov x19, x0
- 0xfffffe000982031c: mov w8, #0x16a8
+ 0xfffffe000981aa48: mov w8, #0x16b8
  0xfffffe0009820498: add sp, sp, #0x50
- 0xfffffe000982049c: retabsppc 0xfffffe00098202f8
+ 0xfffffe000981abc8: retabsppc 0xfffffe000981aa24
```
##### `0xfffffe00098204e4` → `0xfffffe000981ac10` (50 → 50 instrs — refs: '_apfInitializeStateCapture', 'AppleT8110DART', '(%s) %s::%s: APF state capture %p\n')
```diff
  0xfffffe0009820508: mov x19, x0
- 0xfffffe000982050c: mov w8, #0x1730
+ 0xfffffe000981ac38: mov w8, #0x1740
  0xfffffe00098205a4: add sp, sp, #0x50
- 0xfffffe00098205a8: retabsppc 0xfffffe00098204e8
+ 0xfffffe000981acd4: retabsppc 0xfffffe000981ac14
```
##### `0xfffffe0009821324` → `0xfffffe000981ba90` (19 → 19 instrs)
```diff
  0xfffffe0009821324: bti c
- 0xfffffe0009821328: ldr w10, [x0, #0x16a4]
+ 0xfffffe000981ba94: ldr w10, [x0, #0x16b0]
  0xfffffe0009821330: mov x8, #0x0
- 0xfffffe0009821334: mov w9, #0x16a8
+ 0xfffffe000981baa0: mov w9, #0x16b8
```
##### `0xfffffe00098216f0` → `0xfffffe000981be5c` (21 → 21 instrs — refs: 'AppleT8110DART')
```diff
  0xfffffe0009821714: ldr x2, [x2, #0x878]
- 0xfffffe0009821718: mov w3, #0x1968
+ 0xfffffe000981be84: mov w3, #0x1978
  0xfffffe000982173c: ldp x29, x30, [sp], #0x10
- 0xfffffe0009821740: retabsppc 0xfffffe00098216f4
+ 0xfffffe000981beac: retabsppc 0xfffffe000981be60
```
##### `0xfffffe00098122d4` → `0xfffffe000980c7a4` (14 → 14 instrs)
```diff
  0xfffffe0009812304: ldp x29, x30, [sp], #0x10
- 0xfffffe0009812308: retabsppc 0xfffffe00098122d8
+ 0xfffffe000980c7d8: retabsppc 0xfffffe000980c7a8
```
##### `0xfffffe000981230c` → `0xfffffe000980c7dc` (14 → 14 instrs)
```diff
  0xfffffe000981233c: ldp x29, x30, [sp], #0x10
- 0xfffffe0009812340: retabsppc 0xfffffe0009812310
+ 0xfffffe000980c810: retabsppc 0xfffffe000980c7e0
```
##### `0xfffffe0009812484` → `0xfffffe000980c954` (23 → 23 instrs)
```diff
  0xfffffe00098124d8: ldp x20, x19, [sp], #0x20
- 0xfffffe00098124dc: retabsppc 0xfffffe0009812488
+ 0xfffffe000980c9ac: retabsppc 0xfffffe000980c958
```
##### `0xfffffe00098124e0` → `0xfffffe000980c9b0` (23 → 23 instrs)
```diff
  0xfffffe0009812534: ldp x20, x19, [sp], #0x20
- 0xfffffe0009812538: retabsppc 0xfffffe00098124e4
+ 0xfffffe000980ca08: retabsppc 0xfffffe000980c9b4
```
</details>

#### Added Functions (1)

| New VA | Instrs | Referenced Strings |
| :--- | ---: | :--- |
| `0xfffffe0009810b98` | `117` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |

## `com.apple.driver.AudioSharedDARTMapperProxy` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe0007db7f60` → `0xfffffe0007db2b10`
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
| `0xfffffe000aa17b20` | `0xfffffe000aa125c0` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000aa17b74` | `0xfffffe000aa12614` | `15 → 15` | `1` | — |
| `0xfffffe000aa17bb0` | `0xfffffe000aa12650` | `15 → 15` | `1` | — |
| `0xfffffe000aa17bec` | `0xfffffe000aa1268c` | `38 → 38` | `1` | — |
| `0xfffffe000aa17c84` | `0xfffffe000aa12724` | `38 → 38` | `1` | — |
| `0xfffffe000aa17d1c` | `0xfffffe000aa127bc` | `15 → 15` | `1` | — |
| `0xfffffe000aa17d80` | `0xfffffe000aa12820` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000aa17dcc` | `0xfffffe000aa1286c` | `28 → 28` | `1` | — |
| `0xfffffe000aa17e50` | `0xfffffe000aa128f0` | `24 → 24` | `1` | — |
| `0xfffffe000aa17eb0` | `0xfffffe000aa12950` | `24 → 24` | `1` | — |
| `0xfffffe000aa17f10` | `0xfffffe000aa129b0` | `156 → 156` | `1` | — |
| `0xfffffe000aa18180` | `0xfffffe000aa12c20` | `56 → 56` | `1` | — |
| `0xfffffe000aa18260` | `0xfffffe000aa12d00` | `106 → 106` | `1` | — |
| `0xfffffe000aa18408` | `0xfffffe000aa12ea8` | `21 → 21` | `1` | — |
| `0xfffffe000aa18480` | `0xfffffe000aa12f20` | `21 → 21` | `1` | — |
| `0xfffffe000aa184d4` | `0xfffffe000aa12f74` | `18 → 18` | `1` | — |
| `0xfffffe000aa1851c` | `0xfffffe000aa12fbc` | `15 → 15` | `1` | — |
| `0xfffffe000aa18560` | `0xfffffe000aa13000` | `21 → 21` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000aa185c4` | `0xfffffe000aa13064` | `7 → 7` | `1` | `/Library/Caches/com.apple.xbs/E09B40F7-0D75-4ECD-B640-2994ACE89F…`, `/Library/Caches/com.apple.xbs/9DD2EDF3-46B9-4C98-9D11-A0FF7DA020…` |
| `0xfffffe000aa18610` | `0xfffffe000aa130b0` | `51 → 51` | `1` | — |
| `0xfffffe000aa186dc` | `0xfffffe000aa1317c` | `65 → 65` | `1` | — |
| `0xfffffe000aa18bcc` | `0xfffffe000aa1366c` | `230 → 230` | `1` | — |
| `0xfffffe000aa192d8` | `0xfffffe000aa13d78` | `210 → 210` | `1` | — |
| `0xfffffe000aa19620` | `0xfffffe000aa140c0` | `210 → 210` | `1` | — |
| `0xfffffe000aa19968` | `0xfffffe000aa14408` | `22 → 22` | `1` | — |
| `0xfffffe000aa199c0` | `0xfffffe000aa14460` | `29 → 29` | `1` | — |
| `0xfffffe000aa19a50` | `0xfffffe000aa144f0` | `11 → 11` | `1` | — |
| `0xfffffe000aa19a7c` | `0xfffffe000aa1451c` | `47 → 47` | `1` | — |
| `0xfffffe000aa19b38` | `0xfffffe000aa145d8` | `407 → 407` | `1` | — |
| `0xfffffe000aa1a194` | `0xfffffe000aa14c34` | `174 → 174` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa1a44c` | `0xfffffe000aa14eec` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa1a6dc` | `0xfffffe000aa1517c` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa1a978` | `0xfffffe000aa15418` | `139 → 139` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa1aba4` | `0xfffffe000aa15644` | `152 → 152` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000aa1af10` | `0xfffffe000aa159b0` | `151 → 151` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa1b16c` | `0xfffffe000aa15c0c` | `170 → 170` | `1` | — |
| `0xfffffe000aa1b420` | `0xfffffe000aa15ec0` | `95 → 95` | `1` | — |
| `0xfffffe000aa1b59c` | `0xfffffe000aa1603c` | `115 → 115` | `1` | — |
| `0xfffffe000aa1b774` | `0xfffffe000aa16214` | `93 → 93` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa1b8e8` | `0xfffffe000aa16388` | `102 → 102` | `1` | — |
| `0xfffffe000aa1ba80` | `0xfffffe000aa16520` | `57 → 57` | `1` | — |
| `0xfffffe000aa1bb64` | `0xfffffe000aa16604` | `285 → 285` | `1` | — |
| `0xfffffe000aa1bfd8` | `0xfffffe000aa16a78` | `145 → 145` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa1c21c` | `0xfffffe000aa16cbc` | `90 → 90` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000aa1c390` | `0xfffffe000aa16e30` | `142 → 142` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa1c5c8` | `0xfffffe000aa17068` | `89 → 89` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000aa1c738` | `0xfffffe000aa171d8` | `64 → 64` | `1` | — |
| `0xfffffe000aa1c838` | `0xfffffe000aa172d8` | `89 → 89` | `1` | — |
| `0xfffffe000aa1c99c` | `0xfffffe000aa1743c` | `102 → 102` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa1cb34` | `0xfffffe000aa175d4` | `101 → 101` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000aa1ccc8` | `0xfffffe000aa17768` | `81 → 81` | `1` | — |
| `0xfffffe000aa1cef8` | `0xfffffe000aa17998` | `26 → 26` | `1` | `started` |
| `0xfffffe000aa1cf60` | `0xfffffe000aa17a00` | `24 → 24` | `1` | `ret = ret == 0 ` |
| `0xfffffe000aa1cfc0` | `0xfffffe000aa17a60` | `25 → 25` | `1` | `ret = ret == 0 ` |
| `0xfffffe000aa1d024` | `0xfffffe000aa17ac4` | `26 → 26` | `1` | `!((mExclaveCommsEndpoint) == nullptr)` |
| `0xfffffe000aa1d08c` | `0xfffffe000aa17b2c` | `26 → 26` | `1` | `!((mWorkLoop) == nullptr)` |
| `0xfffffe000aa1d0f4` | `0xfffffe000aa17b94` | `26 → 26` | `1` | `!((provider) == nullptr)` |
| `0xfffffe000aa1d15c` | `0xfffffe000aa17bfc` | `26 → 26` | `1` | `ret = ret == 0 ` |
| `0xfffffe000aa1d1c4` | `0xfffffe000aa17c64` | `26 → 26` | `1` | `ret = ret == 0 ` |

<details>
<summary><i>View normalized instruction diffs (top 40 of 59)</i></summary>

##### `0xfffffe000aa17b20` → `0xfffffe000aa125c0` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000aa17b64: ldp x29, x30, [sp], #0x10
- 0xfffffe000aa17b68: retabsppc 0xfffffe000aa17b24
+ 0xfffffe000aa12608: retabsppc 0xfffffe000aa125c4
```
##### `0xfffffe000aa17b74` → `0xfffffe000aa12614` (15 → 15 instrs)
```diff
  0xfffffe000aa17ba8: ldp x29, x30, [sp], #0x10
- 0xfffffe000aa17bac: retabsppc 0xfffffe000aa17b78
+ 0xfffffe000aa1264c: retabsppc 0xfffffe000aa12618
```
##### `0xfffffe000aa17bb0` → `0xfffffe000aa12650` (15 → 15 instrs)
```diff
  0xfffffe000aa17be4: ldp x29, x30, [sp], #0x10
- 0xfffffe000aa17be8: retabsppc 0xfffffe000aa17bb4
+ 0xfffffe000aa12688: retabsppc 0xfffffe000aa12654
```
##### `0xfffffe000aa17bec` → `0xfffffe000aa1268c` (38 → 38 instrs)
```diff
  0xfffffe000aa17c78: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa17c7c: autibsppc 0xfffffe000aa17bf0
+ 0xfffffe000aa1271c: autibsppc 0xfffffe000aa12690
```
##### `0xfffffe000aa17c84` → `0xfffffe000aa12724` (38 → 38 instrs)
```diff
  0xfffffe000aa17d10: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa17d14: autibsppc 0xfffffe000aa17c88
+ 0xfffffe000aa127b4: autibsppc 0xfffffe000aa12728
```
##### `0xfffffe000aa17d1c` → `0xfffffe000aa127bc` (15 → 15 instrs)
```diff
  0xfffffe000aa17d4c: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa17d50: autibsppc 0xfffffe000aa17d20
+ 0xfffffe000aa127f0: autibsppc 0xfffffe000aa127c0
```
##### `0xfffffe000aa17d80` → `0xfffffe000aa12820` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000aa17dc4: ldp x29, x30, [sp], #0x10
- 0xfffffe000aa17dc8: retabsppc 0xfffffe000aa17d84
+ 0xfffffe000aa12868: retabsppc 0xfffffe000aa12824
```
##### `0xfffffe000aa17dcc` → `0xfffffe000aa1286c` (28 → 28 instrs)
```diff
  0xfffffe000aa17e34: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa17e38: retabsppc 0xfffffe000aa17dd0
+ 0xfffffe000aa128d8: retabsppc 0xfffffe000aa12870
```
##### `0xfffffe000aa17e50` → `0xfffffe000aa128f0` (24 → 24 instrs)
```diff
  0xfffffe000aa17ea8: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa17eac: retabsppc 0xfffffe000aa17e54
+ 0xfffffe000aa1294c: retabsppc 0xfffffe000aa128f4
```
##### `0xfffffe000aa17eb0` → `0xfffffe000aa12950` (24 → 24 instrs)
```diff
  0xfffffe000aa17f08: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa17f0c: retabsppc 0xfffffe000aa17eb4
+ 0xfffffe000aa129ac: retabsppc 0xfffffe000aa12954
```
##### `0xfffffe000aa17f10` → `0xfffffe000aa129b0` (156 → 156 instrs)
```diff
  0xfffffe000aa18178: add sp, sp, #0x40
- 0xfffffe000aa1817c: retabsppc 0xfffffe000aa17f14
+ 0xfffffe000aa12c1c: retabsppc 0xfffffe000aa129b4
```
##### `0xfffffe000aa18180` → `0xfffffe000aa12c20` (56 → 56 instrs)
```diff
  0xfffffe000aa18258: add sp, sp, #0xa0
- 0xfffffe000aa1825c: retabsppc 0xfffffe000aa18184
+ 0xfffffe000aa12cfc: retabsppc 0xfffffe000aa12c24
```
##### `0xfffffe000aa18260` → `0xfffffe000aa12d00` (106 → 106 instrs)
```diff
  0xfffffe000aa183d8: add sp, sp, #0x70
- 0xfffffe000aa183dc: retabsppc 0xfffffe000aa18264
+ 0xfffffe000aa12e7c: retabsppc 0xfffffe000aa12d04
```
##### `0xfffffe000aa18408` → `0xfffffe000aa12ea8` (21 → 21 instrs)
```diff
  0xfffffe000aa18454: add sp, sp, #0x30
- 0xfffffe000aa18458: retabsppc 0xfffffe000aa1840c
+ 0xfffffe000aa12ef8: retabsppc 0xfffffe000aa12eac
```
##### `0xfffffe000aa18480` → `0xfffffe000aa12f20` (21 → 21 instrs)
```diff
  0xfffffe000aa184cc: add sp, sp, #0x30
- 0xfffffe000aa184d0: retabsppc 0xfffffe000aa18484
+ 0xfffffe000aa12f70: retabsppc 0xfffffe000aa12f24
```
##### `0xfffffe000aa184d4` → `0xfffffe000aa12f74` (18 → 18 instrs)
```diff
  0xfffffe000aa18510: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa18514: autibsppc 0xfffffe000aa184d8
+ 0xfffffe000aa12fb4: autibsppc 0xfffffe000aa12f78
```
##### `0xfffffe000aa1851c` → `0xfffffe000aa12fbc` (15 → 15 instrs)
```diff
  0xfffffe000aa1854c: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa18550: autibsppc 0xfffffe000aa18520
+ 0xfffffe000aa12ff0: autibsppc 0xfffffe000aa12fc0
```
##### `0xfffffe000aa18560` → `0xfffffe000aa13000` (21 → 21 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000aa185ac: ldp x29, x30, [sp], #0x10
- 0xfffffe000aa185b0: retabsppc 0xfffffe000aa18564
+ 0xfffffe000aa13050: retabsppc 0xfffffe000aa13004
```
##### `0xfffffe000aa185c4` → `0xfffffe000aa13064` (7 → 7 instrs — refs: '/Library/Caches/com.apple.xbs/E09B40F7-0D75-4ECD-B640-2994AC', '/Library/Caches/com.apple.xbs/9DD2EDF3-46B9-4C98-9D11-A0FF7D')
```diff
  0xfffffe000aa185c8: adrp x8, 0xfffffe0007db8000
- 0xfffffe000aa185cc: add x8, x8, #0x65a
+ 0xfffffe000aa1306c: add x8, x8, #0x20a
```
##### `0xfffffe000aa18610` → `0xfffffe000aa130b0` (51 → 51 instrs)
```diff
  0xfffffe000aa186d0: add sp, sp, #0xf0
- 0xfffffe000aa186d4: retabsppc 0xfffffe000aa18614
+ 0xfffffe000aa13174: retabsppc 0xfffffe000aa130b4
```
##### `0xfffffe000aa186dc` → `0xfffffe000aa1317c` (65 → 65 instrs)
```diff
  0xfffffe000aa187d4: add sp, sp, #0x110
- 0xfffffe000aa187d8: retabsppc 0xfffffe000aa186e0
+ 0xfffffe000aa13278: retabsppc 0xfffffe000aa13180
```
##### `0xfffffe000aa18bcc` → `0xfffffe000aa1366c` (230 → 230 instrs)
```diff
  0xfffffe000aa18f54: add sp, sp, #0x150
- 0xfffffe000aa18f58: retabsppc 0xfffffe000aa18bd0
+ 0xfffffe000aa139f8: retabsppc 0xfffffe000aa13670
```
##### `0xfffffe000aa192d8` → `0xfffffe000aa13d78` (210 → 210 instrs)
```diff
  0xfffffe000aa19610: add sp, sp, #0x130
- 0xfffffe000aa19614: retabsppc 0xfffffe000aa192dc
+ 0xfffffe000aa140b4: retabsppc 0xfffffe000aa13d7c
```
##### `0xfffffe000aa19620` → `0xfffffe000aa140c0` (210 → 210 instrs)
```diff
  0xfffffe000aa19958: add sp, sp, #0x130
- 0xfffffe000aa1995c: retabsppc 0xfffffe000aa19624
+ 0xfffffe000aa143fc: retabsppc 0xfffffe000aa140c4
```
##### `0xfffffe000aa19968` → `0xfffffe000aa14408` (22 → 22 instrs)
```diff
  0xfffffe000aa199b8: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa199bc: retabsppc 0xfffffe000aa1996c
+ 0xfffffe000aa1445c: retabsppc 0xfffffe000aa1440c
```
##### `0xfffffe000aa199c0` → `0xfffffe000aa14460` (29 → 29 instrs)
```diff
  0xfffffe000aa19a2c: ldp x22, x21, [sp], #0x30
- 0xfffffe000aa19a30: retabsppc 0xfffffe000aa199c4
+ 0xfffffe000aa144d0: retabsppc 0xfffffe000aa14464
```
##### `0xfffffe000aa19a50` → `0xfffffe000aa144f0` (11 → 11 instrs)
```diff
  0xfffffe000aa19a74: add sp, sp, #0x20
- 0xfffffe000aa19a78: retabsppc 0xfffffe000aa19a54
+ 0xfffffe000aa14518: retabsppc 0xfffffe000aa144f4
```
##### `0xfffffe000aa19a7c` → `0xfffffe000aa1451c` (47 → 47 instrs)
```diff
  0xfffffe000aa19b30: add sp, sp, #0x60
- 0xfffffe000aa19b34: retabsppc 0xfffffe000aa19a80
+ 0xfffffe000aa145d4: retabsppc 0xfffffe000aa14520
```
##### `0xfffffe000aa19b38` → `0xfffffe000aa145d8` (407 → 407 instrs)
```diff
  0xfffffe000aa1a160: add sp, sp, #0xf0
- 0xfffffe000aa1a164: retabsppc 0xfffffe000aa19b3c
+ 0xfffffe000aa14c04: retabsppc 0xfffffe000aa145dc
```
##### `0xfffffe000aa1a194` → `0xfffffe000aa14c34` (174 → 174 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aa1a420: add sp, sp, #0x60
- 0xfffffe000aa1a424: retabsppc 0xfffffe000aa1a198
+ 0xfffffe000aa14ec4: retabsppc 0xfffffe000aa14c38
```
##### `0xfffffe000aa1a44c` → `0xfffffe000aa14eec` (164 → 164 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aa1a6b0: add sp, sp, #0x60
- 0xfffffe000aa1a6b4: retabsppc 0xfffffe000aa1a450
+ 0xfffffe000aa15154: retabsppc 0xfffffe000aa14ef0
```
##### `0xfffffe000aa1a6dc` → `0xfffffe000aa1517c` (164 → 164 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aa1a940: add sp, sp, #0x60
- 0xfffffe000aa1a944: retabsppc 0xfffffe000aa1a6e0
+ 0xfffffe000aa153e4: retabsppc 0xfffffe000aa15180
```
##### `0xfffffe000aa1a978` → `0xfffffe000aa15418` (139 → 139 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aa1ab38: add sp, sp, #0x120
- 0xfffffe000aa1ab3c: retabsppc 0xfffffe000aa1a97c
+ 0xfffffe000aa155dc: retabsppc 0xfffffe000aa1541c
```
##### `0xfffffe000aa1aba4` → `0xfffffe000aa15644` (152 → 152 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffe000aa1adc0: add sp, sp, #0x130
- 0xfffffe000aa1adc4: retabsppc 0xfffffe000aa1aba8
+ 0xfffffe000aa15864: retabsppc 0xfffffe000aa15648
```
##### `0xfffffe000aa1af10` → `0xfffffe000aa159b0` (151 → 151 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aa1b130: add sp, sp, #0x120
- 0xfffffe000aa1b134: retabsppc 0xfffffe000aa1af14
+ 0xfffffe000aa15bd4: retabsppc 0xfffffe000aa159b4
```
##### `0xfffffe000aa1b16c` → `0xfffffe000aa15c0c` (170 → 170 instrs)
```diff
  0xfffffe000aa1b3f0: add sp, sp, #0x140
- 0xfffffe000aa1b3f4: retabsppc 0xfffffe000aa1b170
+ 0xfffffe000aa15e94: retabsppc 0xfffffe000aa15c10
```
##### `0xfffffe000aa1b420` → `0xfffffe000aa15ec0` (95 → 95 instrs)
```diff
  0xfffffe000aa1b588: add sp, sp, #0xf0
- 0xfffffe000aa1b58c: retabsppc 0xfffffe000aa1b424
+ 0xfffffe000aa1602c: retabsppc 0xfffffe000aa15ec4
```
##### `0xfffffe000aa1b59c` → `0xfffffe000aa1603c` (115 → 115 instrs)
```diff
  0xfffffe000aa1b75c: add sp, sp, #0x160
- 0xfffffe000aa1b760: retabsppc 0xfffffe000aa1b5a0
+ 0xfffffe000aa16200: retabsppc 0xfffffe000aa16040
```
##### `0xfffffe000aa1b774` → `0xfffffe000aa16214` (93 → 93 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aa1b8bc: add sp, sp, #0x120
- 0xfffffe000aa1b8c0: retabsppc 0xfffffe000aa1b778
+ 0xfffffe000aa16360: retabsppc 0xfffffe000aa16218
```
##### `0xfffffe000aa1b8e8` → `0xfffffe000aa16388` (102 → 102 instrs)
```diff
  0xfffffe000aa1ba6c: add sp, sp, #0x110
- 0xfffffe000aa1ba70: retabsppc 0xfffffe000aa1b8ec
+ 0xfffffe000aa16510: retabsppc 0xfffffe000aa1638c
```
</details>

## `com.apple.driver.IODARTFamily` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe00079d7760` → `0xfffffe00079d32b0`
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
| `0xfffffe000a109d20` | `0xfffffe000a104770` | `280 → 280` | `7` | — |
| `0xfffffe000a114a34` | `0xfffffe000a10f484` | `375 → 375` | `4` | `callPlatformFunction`, `IODARTMapper`, `(%s) %s::%s: passed object %p is not IODARTVMAllocator\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a10abc0` | `0xfffffe000a105610` | `30 → 30` | `2` | — |
| `0xfffffe000a10fbf0` | `0xfffffe000a10a640` | `95 → 95` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a1101a4` | `0xfffffe000a10abf4` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a110228` | `0xfffffe000a10ac78` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a110734` | `0xfffffe000a10b184` | `78 → 78` | `2` | `_iomdCacheReclaimStop`, `IODARTMapper`, `(%s) %s::%s: result=%d,_reclaimScheduled=%d\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a112cf0` | `0xfffffe000a10d740` | `112 → 112` | `2` | `_iovmFree`, `IODARTMapper`, `(%s) %s::%s: free request at 0x%08x has different number of clie…`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a119214` | `0xfffffe000a113c64` | `388 → 388` | `2` | `retrieveVMLimits`, `externalMethod`, `IODARTMapperClient`, `(%s) %s::%s: GetAllocations: no structure or descriptor\n` |
| `0xfffffe000a107ba0` | `0xfffffe000a1025f0` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a107bf4` | `0xfffffe000a102644` | `17 → 17` | `1` | `dead-mappings` |
| `0xfffffe000a107c50` | `0xfffffe000a1026a0` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a107cd4` | `0xfffffe000a102724` | `367 → 367` | `1` | `dart-options`, `smmu-options`, `manual-availability`, `relaxed-rw-protections`, +12 more |
| `0xfffffe000a108290` | `0xfffffe000a102ce0` | `31 → 31` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a10830c` | `0xfffffe000a102d5c` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a108470` | `0xfffffe000a102ec0` | `45 → 45` | `1` | — |
| `0xfffffe000a108524` | `0xfffffe000a102f74` | `13 → 13` | `1` | — |
| `0xfffffe000a108574` | `0xfffffe000a102fc4` | `39 → 39` | `1` | — |
| `0xfffffe000a108610` | `0xfffffe000a103060` | `60 → 60` | `1` | — |
| `0xfffffe000a108700` | `0xfffffe000a103150` | `39 → 39` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a1087cc` | `0xfffffe000a10321c` | `209 → 209` | `1` | `pt-region-%d`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a108b10` | `0xfffffe000a103560` | `83 → 83` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a108c5c` | `0xfffffe000a1036ac` | `77 → 77` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a108d90` | `0xfffffe000a1037e0` | `109 → 109` | `1` | `%s(%d): L%u(%d) page table @ %p:\n`, `  %016llx`, `%s L%u(%d): %04X:`, `%s\n` |
| `0xfffffe000a108f44` | `0xfffffe000a103994` | `50 → 50` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a10900c` | `0xfffffe000a103a5c` | `648 → 648` | `1` | `real-time`, `l%u-tt-%u`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, +3 more |
| `0xfffffe000a109a78` | `0xfffffe000a1044c8` | `57 → 57` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a109ba8` | `0xfffffe000a1045f8` | `43 → 43` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a109c78` | `0xfffffe000a1046c8` | `42 → 42` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a10a180` | `0xfffffe000a104bd0` | `40 → 40` | `1` | — |
| `0xfffffe000a10a238` | `0xfffffe000a104c88` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a10a39c` | `0xfffffe000a104dec` | `171 → 171` | `1` | `_errorHandlerUnregister`, `IODART`, `(%s) %s::%s: client_function=%p,%p clientObject=%p,%p clientOpti…`, `/IODART.cpp`, +1 more |
| `0xfffffe000a10a684` | `0xfffffe000a1050d4` | `13 → 13` | `1` | — |
| `0xfffffe000a10a6b8` | `0xfffffe000a105108` | `19 → 19` | `1` | — |
| `0xfffffe000a10a78c` | `0xfffffe000a1051dc` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a10a7e0` | `0xfffffe000a105230` | `14 → 14` | `1` | — |
| `0xfffffe000a10a818` | `0xfffffe000a105268` | `14 → 14` | `1` | — |
| `0xfffffe000a10a860` | `0xfffffe000a1052b0` | `15 → 15` | `1` | — |
| `0xfffffe000a10a8c4` | `0xfffffe000a105314` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a10a910` | `0xfffffe000a105360` | `27 → 27` | `1` | — |
| `0xfffffe000a10a990` | `0xfffffe000a1053e0` | `23 → 23` | `1` | — |
| `0xfffffe000a10a9ec` | `0xfffffe000a10543c` | `23 → 23` | `1` | — |
| `0xfffffe000a10aa48` | `0xfffffe000a105498` | `27 → 27` | `1` | — |
| `0xfffffe000a10aab4` | `0xfffffe000a105504` | `45 → 45` | `1` | — |
| `0xfffffe000a10ab68` | `0xfffffe000a1055b8` | `22 → 22` | `1` | — |
| `0xfffffe000a10ad08` | `0xfffffe000a105758` | `38 → 38` | `1` | `IODART`, `IODARTMapperNub` |
| `0xfffffe000a10ada0` | `0xfffffe000a1057f0` | `12 → 12` | `1` | — |
| `0xfffffe000a10adec` | `0xfffffe000a10583c` | `19 → 19` | `1` | `IODARTClient` |
| `0xfffffe000a10ae40` | `0xfffffe000a105890` | `14 → 14` | `1` | — |
| `0xfffffe000a10ae78` | `0xfffffe000a1058c8` | `14 → 14` | `1` | — |
| `0xfffffe000a10aec0` | `0xfffffe000a105910` | `15 → 15` | `1` | — |
| `0xfffffe000a10af24` | `0xfffffe000a105974` | `19 → 19` | `1` | `IODARTClient` |
| `0xfffffe000a10af70` | `0xfffffe000a1059c0` | `27 → 27` | `1` | — |
| `0xfffffe000a10aff0` | `0xfffffe000a105a40` | `23 → 23` | `1` | — |
| `0xfffffe000a10b04c` | `0xfffffe000a105a9c` | `23 → 23` | `1` | — |
| `0xfffffe000a10b0b0` | `0xfffffe000a105b00` | `33 → 33` | `1` | — |
| `0xfffffe000a10b134` | `0xfffffe000a105b84` | `77 → 77` | `1` | `destroyMapper` |
| `0xfffffe000a10b268` | `0xfffffe000a105cb8` | `32 → 32` | `1` | — |
| `0xfffffe000a10b2e8` | `0xfffffe000a105d38` | `96 → 96` | `1` | `_mapClientBuffer`, `IODARTClient`, `(%s) %s::%s: descriptor map failed\n`, `/IODARTClient.cpp`, +1 more |
| `0xfffffe000a10b468` | `0xfffffe000a105eb8` | `62 → 62` | `1` | — |
| … | … | … | … | _154 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 214)</i></summary>

##### `0xfffffe000a109d20` → `0xfffffe000a104770` (280 → 280 instrs)
```diff
  0xfffffe000a109dcc: ldp x26, x25, [sp], #0x50
- 0xfffffe000a109dd0: autibsppc 0xfffffe000a109d24
+ 0xfffffe000a104820: autibsppc 0xfffffe000a104774
  0xfffffe000a109e18: ldp x26, x25, [sp], #0x50
- 0xfffffe000a109e1c: autibsppc 0xfffffe000a109d24
+ 0xfffffe000a10486c: autibsppc 0xfffffe000a104774
  0xfffffe000a109e50: ldp x26, x25, [sp], #0x50
- 0xfffffe000a109e54: retabsppc 0xfffffe000a109d24
+ 0xfffffe000a1048a4: retabsppc 0xfffffe000a104774
  0xfffffe000a109f3c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a109f40: autibsppc 0xfffffe000a109d24
+ 0xfffffe000a104990: autibsppc 0xfffffe000a104774
  0xfffffe000a10a010: ldp x26, x25, [sp], #0x50
- 0xfffffe000a10a014: autibsppc 0xfffffe000a109d24
+ 0xfffffe000a104a64: autibsppc 0xfffffe000a104774
  0xfffffe000a10a0b8: ldp x26, x25, [sp], #0x50
- 0xfffffe000a10a0bc: autibsppc 0xfffffe000a109d24
+ 0xfffffe000a104b0c: autibsppc 0xfffffe000a104774
  0xfffffe000a10a16c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a10a170: autibsppc 0xfffffe000a109d24
+ 0xfffffe000a104bc0: autibsppc 0xfffffe000a104774
```
##### `0xfffffe000a114a34` → `0xfffffe000a10f484` (375 → 375 instrs — refs: 'callPlatformFunction', 'IODARTMapper', '(%s) %s::%s: passed object %p is not IODARTVMAllocator\n')
```diff
  0xfffffe000a114c98: add sp, sp, #0x90
- 0xfffffe000a114c9c: autibsppc 0xfffffe000a114a38
+ 0xfffffe000a10f6ec: autibsppc 0xfffffe000a10f488
  0xfffffe000a114d30: add sp, sp, #0x90
- 0xfffffe000a114d34: autibsppc 0xfffffe000a114a38
+ 0xfffffe000a10f784: autibsppc 0xfffffe000a10f488
  0xfffffe000a114e3c: add sp, sp, #0x90
- 0xfffffe000a114e40: retabsppc 0xfffffe000a114a38
+ 0xfffffe000a10f890: retabsppc 0xfffffe000a10f488
  0xfffffe000a114e80: add sp, sp, #0x90
- 0xfffffe000a114e84: autibsppc 0xfffffe000a114a38
+ 0xfffffe000a10f8d4: autibsppc 0xfffffe000a10f488
```
##### `0xfffffe000a10abc0` → `0xfffffe000a105610` (30 → 30 instrs)
```diff
  0xfffffe000a10abf8: ldp x22, x21, [sp], #0x30
- 0xfffffe000a10abfc: retabsppc 0xfffffe000a10abc4
+ 0xfffffe000a10564c: retabsppc 0xfffffe000a105614
  0xfffffe000a10ac24: ldp x22, x21, [sp], #0x30
- 0xfffffe000a10ac28: autibsppc 0xfffffe000a10abc4
+ 0xfffffe000a105678: autibsppc 0xfffffe000a105614
```
##### `0xfffffe000a10fbf0` → `0xfffffe000a10a640` (95 → 95 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a10fc3c: add sp, sp, #0x40
- 0xfffffe000a10fc40: retabsppc 0xfffffe000a10fbf4
+ 0xfffffe000a10a690: retabsppc 0xfffffe000a10a644
  0xfffffe000a10fd08: add sp, sp, #0x40
- 0xfffffe000a10fd0c: autibsppc 0xfffffe000a10fbf4
+ 0xfffffe000a10a75c: autibsppc 0xfffffe000a10a644
```
##### `0xfffffe000a1101a4` → `0xfffffe000a10abf4` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a1101e8: add sp, sp, #0x40
- 0xfffffe000a1101ec: autibsppc 0xfffffe000a1101a8
+ 0xfffffe000a10ac3c: autibsppc 0xfffffe000a10abf8
  0xfffffe000a1101fc: add sp, sp, #0x40
- 0xfffffe000a110200: retabsppc 0xfffffe000a1101a8
+ 0xfffffe000a10ac50: retabsppc 0xfffffe000a10abf8
```
##### `0xfffffe000a110228` → `0xfffffe000a10ac78` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a11026c: add sp, sp, #0x40
- 0xfffffe000a110270: autibsppc 0xfffffe000a11022c
+ 0xfffffe000a10acc0: autibsppc 0xfffffe000a10ac7c
  0xfffffe000a110280: add sp, sp, #0x40
- 0xfffffe000a110284: retabsppc 0xfffffe000a11022c
+ 0xfffffe000a10acd4: retabsppc 0xfffffe000a10ac7c
```
##### `0xfffffe000a110734` → `0xfffffe000a10b184` (78 → 78 instrs — refs: '_iomdCacheReclaimStop', 'IODARTMapper', '(%s) %s::%s: result=%d,_reclaimScheduled=%d\n')
```diff
  0xfffffe000a1107fc: add sp, sp, #0x50
- 0xfffffe000a110800: retabsppc 0xfffffe000a110738
+ 0xfffffe000a10b250: retabsppc 0xfffffe000a10b188
  0xfffffe000a11083c: add sp, sp, #0x50
- 0xfffffe000a110840: autibsppc 0xfffffe000a110738
+ 0xfffffe000a10b290: autibsppc 0xfffffe000a10b188
```
##### `0xfffffe000a112cf0` → `0xfffffe000a10d740` (112 → 112 instrs — refs: '_iovmFree', 'IODARTMapper', '(%s) %s::%s: free request at 0x%08x has different number of ')
```diff
  0xfffffe000a112dc8: add sp, sp, #0xa0
- 0xfffffe000a112dcc: autibsppc 0xfffffe000a112cf4
+ 0xfffffe000a10d81c: autibsppc 0xfffffe000a10d744
  0xfffffe000a112e84: add sp, sp, #0xa0
- 0xfffffe000a112e88: retabsppc 0xfffffe000a112cf4
+ 0xfffffe000a10d8d8: retabsppc 0xfffffe000a10d744
```
##### `0xfffffe000a119214` → `0xfffffe000a113c64` (388 → 388 instrs — refs: 'retrieveVMLimits', 'externalMethod', 'IODARTMapperClient')
```diff
  0xfffffe000a119630: add sp, sp, #0xa0
- 0xfffffe000a119634: autibsppc 0xfffffe000a119218
+ 0xfffffe000a114084: autibsppc 0xfffffe000a113c68
  0xfffffe000a11967c: add sp, sp, #0xa0
- 0xfffffe000a119680: retabsppc 0xfffffe000a119218
+ 0xfffffe000a1140d0: retabsppc 0xfffffe000a113c68
```
##### `0xfffffe000a107ba0` → `0xfffffe000a1025f0` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a107be4: ldp x29, x30, [sp], #0x10
- 0xfffffe000a107be8: retabsppc 0xfffffe000a107ba4
+ 0xfffffe000a102638: retabsppc 0xfffffe000a1025f4
```
##### `0xfffffe000a107bf4` → `0xfffffe000a102644` (17 → 17 instrs — refs: 'dead-mappings')
```diff
  0xfffffe000a107c30: ldp x29, x30, [sp], #0x10
- 0xfffffe000a107c34: retabsppc 0xfffffe000a107bf8
+ 0xfffffe000a102684: retabsppc 0xfffffe000a102648
```
##### `0xfffffe000a107c50` → `0xfffffe000a1026a0` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a107c94: ldp x29, x30, [sp], #0x10
- 0xfffffe000a107c98: retabsppc 0xfffffe000a107c54
+ 0xfffffe000a1026e8: retabsppc 0xfffffe000a1026a4
```
##### `0xfffffe000a107cd4` → `0xfffffe000a102724` (367 → 367 instrs — refs: 'dart-options', 'smmu-options', 'manual-availability')
```diff
  0xfffffe000a1081e4: add sp, sp, #0x60
- 0xfffffe000a1081e8: retabsppc 0xfffffe000a107cd8
+ 0xfffffe000a102c38: retabsppc 0xfffffe000a102728
```
##### `0xfffffe000a108290` → `0xfffffe000a102ce0` (31 → 31 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a1082d4: add sp, sp, #0x30
- 0xfffffe000a1082d8: retabsppc 0xfffffe000a108294
+ 0xfffffe000a102d28: retabsppc 0xfffffe000a102ce4
```
##### `0xfffffe000a10830c` → `0xfffffe000a102d5c` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a108438: add sp, sp, #0x50
- 0xfffffe000a10843c: autibsppc 0xfffffe000a108310
+ 0xfffffe000a102e8c: autibsppc 0xfffffe000a102d60
```
##### `0xfffffe000a108470` → `0xfffffe000a102ec0` (45 → 45 instrs)
```diff
  0xfffffe000a10851c: ldp x22, x21, [sp], #0x30
- 0xfffffe000a108520: retabsppc 0xfffffe000a108474
+ 0xfffffe000a102f70: retabsppc 0xfffffe000a102ec4
```
##### `0xfffffe000a108524` → `0xfffffe000a102f74` (13 → 13 instrs)
```diff
  0xfffffe000a108550: ldp x20, x19, [sp], #0x20
- 0xfffffe000a108554: retabsppc 0xfffffe000a108528
+ 0xfffffe000a102fa4: retabsppc 0xfffffe000a102f78
```
##### `0xfffffe000a108574` → `0xfffffe000a102fc4` (39 → 39 instrs)
```diff
  0xfffffe000a108604: ldp x22, x21, [sp], #0x30
- 0xfffffe000a108608: autibsppc 0xfffffe000a108574
+ 0xfffffe000a103058: autibsppc 0xfffffe000a102fc4
```
##### `0xfffffe000a108610` → `0xfffffe000a103060` (60 → 60 instrs)
```diff
  0xfffffe000a1086f8: ldp x22, x21, [sp], #0x30
- 0xfffffe000a1086fc: retabsppc 0xfffffe000a108614
+ 0xfffffe000a10314c: retabsppc 0xfffffe000a103064
```
##### `0xfffffe000a108700` → `0xfffffe000a103150` (39 → 39 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a108770: add sp, sp, #0x40
- 0xfffffe000a108774: retabsppc 0xfffffe000a108704
+ 0xfffffe000a1031c4: retabsppc 0xfffffe000a103154
```
##### `0xfffffe000a1087cc` → `0xfffffe000a10321c` (209 → 209 instrs — refs: 'pt-region-%d', '/IODART.cpp', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a108a74: add sp, sp, #0x110
- 0xfffffe000a108a78: retabsppc 0xfffffe000a1087d0
+ 0xfffffe000a1034c8: retabsppc 0xfffffe000a103220
```
##### `0xfffffe000a108b10` → `0xfffffe000a103560` (83 → 83 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a108c24: add sp, sp, #0x30
- 0xfffffe000a108c28: retabsppc 0xfffffe000a108b14
+ 0xfffffe000a103678: retabsppc 0xfffffe000a103564
```
##### `0xfffffe000a108c5c` → `0xfffffe000a1036ac` (77 → 77 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a108d34: add sp, sp, #0x70
- 0xfffffe000a108d38: retabsppc 0xfffffe000a108c60
+ 0xfffffe000a103788: retabsppc 0xfffffe000a1036b0
```
##### `0xfffffe000a108d90` → `0xfffffe000a1037e0` (109 → 109 instrs — refs: '%s(%d): L%u(%d) page table @ %p:\n', '  %016llx', '%s L%u(%d): %04X:')
```diff
  0xfffffe000a108e58: add sp, sp, #0x1a0
- 0xfffffe000a108e5c: retabsppc 0xfffffe000a108d94
+ 0xfffffe000a1038ac: retabsppc 0xfffffe000a1037e4
```
##### `0xfffffe000a108f44` → `0xfffffe000a103994` (50 → 50 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a108fbc: add sp, sp, #0x30
- 0xfffffe000a108fc0: retabsppc 0xfffffe000a108f48
+ 0xfffffe000a103a10: retabsppc 0xfffffe000a103998
```
##### `0xfffffe000a10900c` → `0xfffffe000a103a5c` (648 → 648 instrs — refs: 'real-time', 'l%u-tt-%u', '/IODART.cpp')
```diff
  0xfffffe000a109960: add sp, sp, #0x130
- 0xfffffe000a109964: retabsppc 0xfffffe000a109010
+ 0xfffffe000a1043b4: retabsppc 0xfffffe000a103a60
```
##### `0xfffffe000a109a78` → `0xfffffe000a1044c8` (57 → 57 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a109b0c: add sp, sp, #0x30
- 0xfffffe000a109b10: retabsppc 0xfffffe000a109a7c
+ 0xfffffe000a104560: retabsppc 0xfffffe000a1044cc
```
##### `0xfffffe000a109ba8` → `0xfffffe000a1045f8` (43 → 43 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a109c28: add sp, sp, #0x40
- 0xfffffe000a109c2c: retabsppc 0xfffffe000a109bac
+ 0xfffffe000a10467c: retabsppc 0xfffffe000a1045fc
```
##### `0xfffffe000a109c78` → `0xfffffe000a1046c8` (42 → 42 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a109ce8: add sp, sp, #0x40
- 0xfffffe000a109cec: autibsppc 0xfffffe000a109c7c
+ 0xfffffe000a10473c: autibsppc 0xfffffe000a1046cc
```
##### `0xfffffe000a10a180` → `0xfffffe000a104bd0` (40 → 40 instrs)
```diff
  0xfffffe000a10a218: ldp x24, x23, [sp], #0x40
- 0xfffffe000a10a21c: retabsppc 0xfffffe000a10a184
+ 0xfffffe000a104c6c: retabsppc 0xfffffe000a104bd4
```
##### `0xfffffe000a10a238` → `0xfffffe000a104c88` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a10a370: add sp, sp, #0x70
- 0xfffffe000a10a374: retabsppc 0xfffffe000a10a23c
+ 0xfffffe000a104dc4: retabsppc 0xfffffe000a104c8c
```
##### `0xfffffe000a10a39c` → `0xfffffe000a104dec` (171 → 171 instrs — refs: '_errorHandlerUnregister', 'IODART', '(%s) %s::%s: client_function=%p,%p clientObject=%p,%p client')
```diff
  0xfffffe000a10a60c: add sp, sp, #0xd0
- 0xfffffe000a10a610: retabsppc 0xfffffe000a10a3a0
+ 0xfffffe000a105060: retabsppc 0xfffffe000a104df0
```
##### `0xfffffe000a10a684` → `0xfffffe000a1050d4` (13 → 13 instrs)
```diff
  0xfffffe000a10a6b0: add sp, sp, #0x20
- 0xfffffe000a10a6b4: retabsppc 0xfffffe000a10a688
+ 0xfffffe000a105104: retabsppc 0xfffffe000a1050d8
```
##### `0xfffffe000a10a6b8` → `0xfffffe000a105108` (19 → 19 instrs)
```diff
  0xfffffe000a10a6fc: ldp x20, x19, [sp], #0x20
- 0xfffffe000a10a700: retabsppc 0xfffffe000a10a6bc
+ 0xfffffe000a105150: retabsppc 0xfffffe000a10510c
```
##### `0xfffffe000a10a78c` → `0xfffffe000a1051dc` (19 → 19 instrs — refs: 'IODARTMapperNub')
```diff
  0xfffffe000a10a7d0: ldp x29, x30, [sp], #0x10
- 0xfffffe000a10a7d4: retabsppc 0xfffffe000a10a790
+ 0xfffffe000a105224: retabsppc 0xfffffe000a1051e0
```
##### `0xfffffe000a10a7e0` → `0xfffffe000a105230` (14 → 14 instrs)
```diff
  0xfffffe000a10a810: ldp x29, x30, [sp], #0x10
- 0xfffffe000a10a814: retabsppc 0xfffffe000a10a7e4
+ 0xfffffe000a105264: retabsppc 0xfffffe000a105234
```
##### `0xfffffe000a10a818` → `0xfffffe000a105268` (14 → 14 instrs)
```diff
  0xfffffe000a10a848: ldp x29, x30, [sp], #0x10
- 0xfffffe000a10a84c: retabsppc 0xfffffe000a10a81c
+ 0xfffffe000a10529c: retabsppc 0xfffffe000a10526c
```
##### `0xfffffe000a10a860` → `0xfffffe000a1052b0` (15 → 15 instrs)
```diff
  0xfffffe000a10a890: ldp x20, x19, [sp], #0x20
- 0xfffffe000a10a894: autibsppc 0xfffffe000a10a864
+ 0xfffffe000a1052e4: autibsppc 0xfffffe000a1052b4
```
##### `0xfffffe000a10a8c4` → `0xfffffe000a105314` (19 → 19 instrs — refs: 'IODARTMapperNub')
```diff
  0xfffffe000a10a908: ldp x29, x30, [sp], #0x10
- 0xfffffe000a10a90c: retabsppc 0xfffffe000a10a8c8
+ 0xfffffe000a10535c: retabsppc 0xfffffe000a105318
```
##### `0xfffffe000a10a910` → `0xfffffe000a105360` (27 → 27 instrs)
```diff
  0xfffffe000a10a974: ldp x20, x19, [sp], #0x20
- 0xfffffe000a10a978: retabsppc 0xfffffe000a10a914
+ 0xfffffe000a1053c8: retabsppc 0xfffffe000a105364
```
</details>
