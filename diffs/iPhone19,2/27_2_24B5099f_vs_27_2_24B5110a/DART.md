# DART High-Level Diff: 27.2 beta 3 (24B5099f) → 27.2 beta 4 (24B5110a)

## Kext Overview

| Kext | Status | Functions (Old → New) | Changed / Added / Removed | Strings (+/-) |
| :--- | :--- | :---: | :---: | :---: |
| `com.apple.driver.AppleT8110DART` | `changed` | `171 → 171` | `81 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.AudioSharedDARTMapperProxy` | `changed` | `158 → 158` | `59 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.IODARTFamily` | `changed` | `398 → 398` | `214 / +0 / -0` | `+0 / -0` |

## `com.apple.driver.AppleT8110DART` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe00077b2730` → `0xfffffe00077b2ba0`
- **Semantic Strings**: `235` → `235` (+0 / -0)

### Section Deltas

| Section | Old Size | New Size | Delta |
| :--- | ---: | ---: | ---: |
| `__TEXT.__const` | `0x60` (96) | `0x60` (96) | `0` |
| `__TEXT.__cstring` | `0x2961` (10593) | `0x2961` (10593) | `0` |
| `__TEXT_EXEC.__text` | `0xfc10` (64528) | `0xfc10` (64528) | `0` |
| `__TEXT_EXEC.__auth_stubs` | `0x320` (800) | `0x320` (800) | `0` |
| `__DATA.__data` | `0xc8` (200) | `0xc8` (200) | `0` |
| `__DATA.__common` | `0x38` (56) | `0x38` (56) | `0` |
| `__DATA.__bss` | `0x8` (8) | `0x8` (8) | `0` |
| `__DATA_CONST.__mod_init_func` | `0x8` (8) | `0x8` (8) | `0` |
| `__DATA_CONST.__mod_term_func` | `0x8` (8) | `0x8` (8) | `0` |
| `__DATA_CONST.__const` | `0x790` (1936) | `0x790` (1936) | `0` |
| `__DATA_CONST.__kalloc_type` | `0x2c0` (704) | `0x2c0` (704) | `0` |
| `__DATA_CONST.__kalloc_var` | `0x410` (1040) | `0x410` (1040) | `0` |
| `__DATA_CONST.__auth_got` | `0x190` (400) | `0x190` (400) | `0` |
| `__DATA_CONST.__got` | `0x40` (64) | `0x40` (64) | `0` |

### String Deltas

_No semantic string changes._
### Function Diff

- **Functions**: `171` → `171` (`identical=90`, `changed=81`, `added=0`, `removed=0`)

#### Changed Functions

| Old VA | New VA | Instrs (Old → New) | Changed Ops | Referenced Strings |
| :--- | :--- | :---: | ---: | :--- |
| `0xfffffe0009814688` | `0xfffffe0009816738` | `71 → 71` | `2` | — |
| `0xfffffe0009815dc0` | `0xfffffe0009817e70` | `69 → 69` | `2` | — |
| `0xfffffe0009816fe8` | `0xfffffe0009819098` | `19 → 19` | `2` | — |
| `0xfffffe000981819c` | `0xfffffe000981a24c` | `416 → 416` | `2` | `SMMU`, `DART`, ` after shutdown`, `_fatalException`, +28 more |
| `0xfffffe000981a7b0` | `0xfffffe000981c860` | `44 → 44` | `2` | — |
| `0xfffffe00098101d0` | `0xfffffe0009812280` | `19 → 19` | `1` | `AppleT8110DART` |
| `0xfffffe0009810224` | `0xfffffe00098122d4` | `14 → 14` | `1` | — |
| `0xfffffe000981025c` | `0xfffffe000981230c` | `14 → 14` | `1` | — |
| `0xfffffe00098102a4` | `0xfffffe0009812354` | `15 → 15` | `1` | — |
| `0xfffffe0009810308` | `0xfffffe00098123b8` | `19 → 19` | `1` | `AppleT8110DART` |
| `0xfffffe0009810354` | `0xfffffe0009812404` | `27 → 27` | `1` | — |
| `0xfffffe00098103d4` | `0xfffffe0009812484` | `23 → 23` | `1` | — |
| `0xfffffe0009810430` | `0xfffffe00098124e0` | `23 → 23` | `1` | — |
| `0xfffffe000981048c` | `0xfffffe000981253c` | `638 → 638` | `1` | `start`, `AppleT8110DART`, `(%s) %s::%s: Full state capture log option ignored -- requires l…`, `dart-id`, +8 more |
| `0xfffffe0009810e84` | `0xfffffe0009812f34` | `1034 → 1034` | `1` | `sids`, `bypass`, `bypass-address`, `pio-granularity`, +53 more |
| `0xfffffe0009811eac` | `0xfffffe0009813f5c` | `1446 → 1446` | `1` | `protection-granularity`, `vm-size`, `vm-base`, `vm-alignment`, +23 more |
| `0xfffffe0009813544` | `0xfffffe00098155f4` | `152 → 152` | `1` | `dart-tunables-instance-%d`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009813818` | `0xfffffe00098158c8` | `95 → 95` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009813994` | `0xfffffe0009815a44` | `599 → 599` | `1` | `dual-vc-llt-workaround-%d`, `filter-data-instance-%d`, `dapf-instance-%d`, `allow-dram-apf-slices-%d`, +7 more |
| `0xfffffe00098142f0` | `0xfffffe00098163a0` | `128 → 128` | `1` | `clock-protection-slice-index`, `dart-ungang-shared-ps`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00098144f0` | `0xfffffe00098165a0` | `72 → 72` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009814624` | `0xfffffe00098166d4` | `25 → 25` | `1` | — |
| `0xfffffe00098147a4` | `0xfffffe0009816854` | `255 → 255` | `1` | `_prepareForPowerDown`, `AppleT8110DART`, `(%s) %s::%s: TLIMITs clamped. Client reset required!\n`, `/AppleT8110DART.h`, +4 more |
| `0xfffffe0009814ba0` | `0xfffffe0009816c50` | `28 → 28` | `1` | — |
| `0xfffffe0009814c10` | `0xfffffe0009816cc0` | `53 → 53` | `1` | — |
| `0xfffffe0009814ce4` | `0xfffffe0009816d94` | `85 → 85` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000981507c` | `0xfffffe000981712c` | `74 → 74` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00098151a4` | `0xfffffe0009817254` | `168 → 168` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009815444` | `0xfffffe00098174f4` | `90 → 90` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00098155ac` | `0xfffffe000981765c` | `109 → 109` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `"%s: failed to create dynamic SID %u for mapper %p: 0x%x" @%s:%d` |
| `0xfffffe0009815760` | `0xfffffe0009817810` | `140 → 140` | `1` | `AppleT8110DART.cpp`, `"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffe0009815990` | `0xfffffe0009817a40` | `43 → 43` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `"%s: Unsupported DART version %x" @%s:%d` |
| `0xfffffe0009815a50` | `0xfffffe0009817b00` | `35 → 35` | `1` | — |
| `0xfffffe0009815adc` | `0xfffffe0009817b8c` | `31 → 31` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009815b58` | `0xfffffe0009817c08` | `154 → 154` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009815ed4` | `0xfffffe0009817f84` | `40 → 40` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009815f74` | `0xfffffe0009818024` | `144 → 144` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0009816218` | `0xfffffe00098182c8` | `177 → 177` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe00098164dc` | `0xfffffe000981858c` | `189 → 189` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `(%s) %s:%u: VERIFY failed`, +2 more |
| `0xfffffe00098167d0` | `0xfffffe0009818880` | `110 → 110` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0009816988` | `0xfffffe0009818a38` | `65 → 65` | `1` | — |
| `0xfffffe0009816aa8` | `0xfffffe0009818b58` | `75 → 75` | `1` | `%s-%d`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009816bd4` | `0xfffffe0009818c84` | `261 → 261` | `1` | `_interruptAction`, `AppleT8110DART`, `(%s) %s::%s: DART interrupt while dirty shutdown is in progress\…`, `(%s) %s::%s: Spurious DART/SMMU interrupt: interrupt index %d\n`, +2 more |
| `0xfffffe0009817034` | `0xfffffe00098190e4` | `64 → 64` | `1` | — |
| `0xfffffe0009817134` | `0xfffffe00098191e4` | `125 → 125` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009817328` | `0xfffffe00098193d8` | `216 → 216` | `1` | `AppleT8110DART.cpp`, `"%s (%p): Segment table changed: md %p page %#x segmentRefs[%#ll…`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffe0009817690` | `0xfffffe0009819740` | `81 → 81` | `1` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00098177d4` | `0xfffffe0009819884` | `290 → 290` | `1` | `SMMU`, `DART`, ` after shutdown`, `_fatalExceptionPreGen2_2`, +26 more |
| `0xfffffe0009817c5c` | `0xfffffe0009819d0c` | `336 → 336` | `1` | `write`, `read`, ` after shutdown`, ` when unavailable`, +15 more |
| `0xfffffe000981881c` | `0xfffffe000981a8cc` | `250 → 250` | `1` | `read`, `write`, ` after shutdown`, ` when unavailable`, +11 more |
| `0xfffffe0009818d00` | `0xfffffe000981adb0` | `498 → 498` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `unknown`, +1 more |
| `0xfffffe00098194c8` | `0xfffffe000981b578` | `10 → 10` | `1` | — |
| `0xfffffe00098194f0` | `0xfffffe000981b5a0` | `139 → 139` | `1` | — |
| `0xfffffe000981971c` | `0xfffffe000981b7cc` | `224 → 224` | `1` | — |
| `0xfffffe0009819a9c` | `0xfffffe000981bb4c` | `54 → 54` | `1` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009819b74` | `0xfffffe000981bc24` | `54 → 54` | `1` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009819c4c` | `0xfffffe000981bcfc` | `339 → 339` | `1` | `AppleT8110DART.cpp`, `no `, `"%s (%p): Secondary exception DART instance %u %sSID %d" @%s:%d`, `_secondaryException`, +9 more |
| `0xfffffe000981a198` | `0xfffffe000981c248` | `117 → 117` | `1` | `_interruptHandlerPreGen2_2`, `AppleT8110DART`, `(%s) %s::%s: DART interrupt while disabled by the client\n` |
| `0xfffffe000981a36c` | `0xfffffe000981c41c` | `176 → 176` | `1` | `_handleInterrupt`, `AppleT8110DART`, `(%s) %s::%s: DART interrupt while disabled by the client\n` |
| `0xfffffe000981a638` | `0xfffffe000981c6e8` | `47 → 47` | `1` | — |
| … | … | … | … | _21 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 81)</i></summary>

##### `0xfffffe0009814688` → `0xfffffe0009816738` (71 → 71 instrs)
```diff
  0xfffffe00098146d4: ldp x22, x21, [sp], #0x30
- 0xfffffe00098146d8: autibsppc 0xfffffe000981468c
+ 0xfffffe0009816788: autibsppc 0xfffffe000981673c
  0xfffffe0009814794: ldp x22, x21, [sp], #0x30
- 0xfffffe0009814798: retabsppc 0xfffffe000981468c
+ 0xfffffe0009816848: retabsppc 0xfffffe000981673c
```
##### `0xfffffe0009815dc0` → `0xfffffe0009817e70` (69 → 69 instrs)
```diff
  0xfffffe0009815e54: ldp x22, x21, [sp], #0x30
- 0xfffffe0009815e58: retabsppc 0xfffffe0009815dc4
+ 0xfffffe0009817f08: retabsppc 0xfffffe0009817e74
  0xfffffe0009815ec0: ldp x22, x21, [sp], #0x30
- 0xfffffe0009815ec4: autibsppc 0xfffffe0009815dc4
+ 0xfffffe0009817f74: autibsppc 0xfffffe0009817e74
```
##### `0xfffffe0009816fe8` → `0xfffffe0009819098` (19 → 19 instrs)
```diff
  0xfffffe0009817014: ldp x20, x19, [sp], #0x20
- 0xfffffe0009817018: autibsppc 0xfffffe0009816fec
+ 0xfffffe00098190c8: autibsppc 0xfffffe000981909c
  0xfffffe0009817028: ldp x20, x19, [sp], #0x20
- 0xfffffe000981702c: autibsppc 0xfffffe0009816fec
+ 0xfffffe00098190dc: autibsppc 0xfffffe000981909c
```
##### `0xfffffe000981819c` → `0xfffffe000981a24c` (416 → 416 instrs — refs: 'SMMU', 'DART', ' after shutdown')
```diff
  0xfffffe00098184bc: add sp, sp, #0xc0
- 0xfffffe00098184c0: retabsppc 0xfffffe00098181a0
+ 0xfffffe000981a570: retabsppc 0xfffffe000981a250
  0xfffffe00098184f4: ldrsw x16, [x17, x16, lsl #2]
- 0xfffffe00098184f8: adr x17, 0xfffffe00098184f8
+ 0xfffffe000981a5a8: adr x17, 0xfffffe000981a5a8
```
##### `0xfffffe000981a7b0` → `0xfffffe000981c860` (44 → 44 instrs)
```diff
  0xfffffe000981a844: ldp x20, x19, [sp], #0x20
- 0xfffffe000981a848: retabsppc 0xfffffe000981a7b4
+ 0xfffffe000981c8f8: retabsppc 0xfffffe000981c864
  0xfffffe000981a854: ldp x20, x19, [sp], #0x20
- 0xfffffe000981a858: autibsppc 0xfffffe000981a7b4
+ 0xfffffe000981c908: autibsppc 0xfffffe000981c864
```
##### `0xfffffe00098101d0` → `0xfffffe0009812280` (19 → 19 instrs — refs: 'AppleT8110DART')
```diff
  0xfffffe0009810214: ldp x29, x30, [sp], #0x10
- 0xfffffe0009810218: retabsppc 0xfffffe00098101d4
+ 0xfffffe00098122c8: retabsppc 0xfffffe0009812284
```
##### `0xfffffe0009810224` → `0xfffffe00098122d4` (14 → 14 instrs)
```diff
  0xfffffe0009810254: ldp x29, x30, [sp], #0x10
- 0xfffffe0009810258: retabsppc 0xfffffe0009810228
+ 0xfffffe0009812308: retabsppc 0xfffffe00098122d8
```
##### `0xfffffe000981025c` → `0xfffffe000981230c` (14 → 14 instrs)
```diff
  0xfffffe000981028c: ldp x29, x30, [sp], #0x10
- 0xfffffe0009810290: retabsppc 0xfffffe0009810260
+ 0xfffffe0009812340: retabsppc 0xfffffe0009812310
```
##### `0xfffffe00098102a4` → `0xfffffe0009812354` (15 → 15 instrs)
```diff
  0xfffffe00098102d4: ldp x20, x19, [sp], #0x20
- 0xfffffe00098102d8: autibsppc 0xfffffe00098102a8
+ 0xfffffe0009812388: autibsppc 0xfffffe0009812358
```
##### `0xfffffe0009810308` → `0xfffffe00098123b8` (19 → 19 instrs — refs: 'AppleT8110DART')
```diff
  0xfffffe000981034c: ldp x29, x30, [sp], #0x10
- 0xfffffe0009810350: retabsppc 0xfffffe000981030c
+ 0xfffffe0009812400: retabsppc 0xfffffe00098123bc
```
##### `0xfffffe0009810354` → `0xfffffe0009812404` (27 → 27 instrs)
```diff
  0xfffffe00098103b8: ldp x20, x19, [sp], #0x20
- 0xfffffe00098103bc: retabsppc 0xfffffe0009810358
+ 0xfffffe000981246c: retabsppc 0xfffffe0009812408
```
##### `0xfffffe00098103d4` → `0xfffffe0009812484` (23 → 23 instrs)
```diff
  0xfffffe0009810428: ldp x20, x19, [sp], #0x20
- 0xfffffe000981042c: retabsppc 0xfffffe00098103d8
+ 0xfffffe00098124dc: retabsppc 0xfffffe0009812488
```
##### `0xfffffe0009810430` → `0xfffffe00098124e0` (23 → 23 instrs)
```diff
  0xfffffe0009810484: ldp x20, x19, [sp], #0x20
- 0xfffffe0009810488: retabsppc 0xfffffe0009810434
+ 0xfffffe0009812538: retabsppc 0xfffffe00098124e4
```
##### `0xfffffe000981048c` → `0xfffffe000981253c` (638 → 638 instrs — refs: 'start', 'AppleT8110DART', '(%s) %s::%s: Full state capture log option ignored -- requir')
```diff
  0xfffffe0009810d9c: ldp x28, x27, [sp], #0x60
- 0xfffffe0009810da0: retabsppc 0xfffffe0009810490
+ 0xfffffe0009812e50: retabsppc 0xfffffe0009812540
```
##### `0xfffffe0009810e84` → `0xfffffe0009812f34` (1034 → 1034 instrs — refs: 'sids', 'bypass', 'bypass-address')
```diff
  0xfffffe0009811d84: add sp, sp, #0x60
- 0xfffffe0009811d88: retabsppc 0xfffffe0009810e88
+ 0xfffffe0009813e38: retabsppc 0xfffffe0009812f38
```
##### `0xfffffe0009811eac` → `0xfffffe0009813f5c` (1446 → 1446 instrs — refs: 'protection-granularity', 'vm-size', 'vm-base')
```diff
  0xfffffe00098131fc: add sp, sp, #0x150
- 0xfffffe0009813200: retabsppc 0xfffffe0009811eb0
+ 0xfffffe00098152b0: retabsppc 0xfffffe0009813f60
```
##### `0xfffffe0009813544` → `0xfffffe00098155f4` (152 → 152 instrs — refs: 'dart-tunables-instance-%d', '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000981375c: add sp, sp, #0x90
- 0xfffffe0009813760: retabsppc 0xfffffe0009813548
+ 0xfffffe0009815810: retabsppc 0xfffffe00098155f8
```
##### `0xfffffe0009813818` → `0xfffffe00098158c8` (95 → 95 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009813950: add sp, sp, #0x60
- 0xfffffe0009813954: retabsppc 0xfffffe000981381c
+ 0xfffffe0009815a04: retabsppc 0xfffffe00098158cc
```
##### `0xfffffe0009813994` → `0xfffffe0009815a44` (599 → 599 instrs — refs: 'dual-vc-llt-workaround-%d', 'filter-data-instance-%d', 'dapf-instance-%d')
```diff
  0xfffffe000981415c: ldp x28, x27, [sp], #0x60
- 0xfffffe0009814160: retabsppc 0xfffffe0009813998
+ 0xfffffe0009816210: retabsppc 0xfffffe0009815a48
```
##### `0xfffffe00098142f0` → `0xfffffe00098163a0` (128 → 128 instrs — refs: 'clock-protection-slice-index', 'dart-ungang-shared-ps', '/AppleT8110DART.cpp')
```diff
  0xfffffe00098144b0: add sp, sp, #0x50
- 0xfffffe00098144b4: retabsppc 0xfffffe00098142f4
+ 0xfffffe0009816564: retabsppc 0xfffffe00098163a4
```
##### `0xfffffe00098144f0` → `0xfffffe00098165a0` (72 → 72 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe00098145cc: add sp, sp, #0x50
- 0xfffffe00098145d0: retabsppc 0xfffffe00098144f4
+ 0xfffffe0009816680: retabsppc 0xfffffe00098165a4
```
##### `0xfffffe0009814624` → `0xfffffe00098166d4` (25 → 25 instrs)
```diff
  0xfffffe000981467c: ldp x22, x21, [sp], #0x30
- 0xfffffe0009814680: autibsppc 0xfffffe0009814624
+ 0xfffffe0009816730: autibsppc 0xfffffe00098166d4
```
##### `0xfffffe00098147a4` → `0xfffffe0009816854` (255 → 255 instrs — refs: '_prepareForPowerDown', 'AppleT8110DART', '(%s) %s::%s: TLIMITs clamped. Client reset required!\n')
```diff
  0xfffffe0009814ae8: add sp, sp, #0xb0
- 0xfffffe0009814aec: retabsppc 0xfffffe00098147a8
+ 0xfffffe0009816b9c: retabsppc 0xfffffe0009816858
```
##### `0xfffffe0009814ba0` → `0xfffffe0009816c50` (28 → 28 instrs)
```diff
  0xfffffe0009814c08: ldp x22, x21, [sp], #0x30
- 0xfffffe0009814c0c: retabsppc 0xfffffe0009814ba4
+ 0xfffffe0009816cbc: retabsppc 0xfffffe0009816c54
```
##### `0xfffffe0009814c10` → `0xfffffe0009816cc0` (53 → 53 instrs)
```diff
  0xfffffe0009814cdc: ldp x20, x19, [sp], #0x20
- 0xfffffe0009814ce0: retabsppc 0xfffffe0009814c14
+ 0xfffffe0009816d90: retabsppc 0xfffffe0009816cc4
```
##### `0xfffffe0009814ce4` → `0xfffffe0009816d94` (85 → 85 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009814e00: add sp, sp, #0x50
- 0xfffffe0009814e04: retabsppc 0xfffffe0009814ce8
+ 0xfffffe0009816eb4: retabsppc 0xfffffe0009816d98
```
##### `0xfffffe000981507c` → `0xfffffe000981712c` (74 → 74 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009815154: add sp, sp, #0x60
- 0xfffffe0009815158: retabsppc 0xfffffe0009815080
+ 0xfffffe0009817208: retabsppc 0xfffffe0009817130
```
##### `0xfffffe00098151a4` → `0xfffffe0009817254` (168 → 168 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009815400: add sp, sp, #0x60
- 0xfffffe0009815404: retabsppc 0xfffffe00098151a8
+ 0xfffffe00098174b4: retabsppc 0xfffffe0009817258
```
##### `0xfffffe0009815444` → `0xfffffe00098174f4` (90 → 90 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009815574: add sp, sp, #0x50
- 0xfffffe0009815578: retabsppc 0xfffffe0009815448
+ 0xfffffe0009817628: retabsppc 0xfffffe00098174f8
```
##### `0xfffffe00098155ac` → `0xfffffe000981765c` (109 → 109 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffe00098156e8: add sp, sp, #0x60
- 0xfffffe00098156ec: retabsppc 0xfffffe00098155b0
+ 0xfffffe000981779c: retabsppc 0xfffffe0009817660
```
##### `0xfffffe0009815760` → `0xfffffe0009817810` (140 → 140 instrs — refs: 'AppleT8110DART.cpp', '"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d', '/AppleT8110DART.cpp')
```diff
  0xfffffe0009815930: add sp, sp, #0x60
- 0xfffffe0009815934: retabsppc 0xfffffe0009815764
+ 0xfffffe00098179e4: retabsppc 0xfffffe0009817814
```
##### `0xfffffe0009815990` → `0xfffffe0009817a40` (43 → 43 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffe00098159ec: add sp, sp, #0x30
- 0xfffffe00098159f0: retabsppc 0xfffffe0009815994
+ 0xfffffe0009817aa0: retabsppc 0xfffffe0009817a44
```
##### `0xfffffe0009815a50` → `0xfffffe0009817b00` (35 → 35 instrs)
```diff
  0xfffffe0009815ad4: ldp x20, x19, [sp], #0x20
- 0xfffffe0009815ad8: retabsppc 0xfffffe0009815a54
+ 0xfffffe0009817b88: retabsppc 0xfffffe0009817b04
```
##### `0xfffffe0009815adc` → `0xfffffe0009817b8c` (31 → 31 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009815b2c: add sp, sp, #0x40
- 0xfffffe0009815b30: retabsppc 0xfffffe0009815ae0
+ 0xfffffe0009817be0: retabsppc 0xfffffe0009817b90
```
##### `0xfffffe0009815b58` → `0xfffffe0009817c08` (154 → 154 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009815d88: add sp, sp, #0x50
- 0xfffffe0009815d8c: retabsppc 0xfffffe0009815b5c
+ 0xfffffe0009817e3c: retabsppc 0xfffffe0009817c0c
```
##### `0xfffffe0009815ed4` → `0xfffffe0009817f84` (40 → 40 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009815f3c: add sp, sp, #0x40
- 0xfffffe0009815f40: autibsppc 0xfffffe0009815ed8
+ 0xfffffe0009817ff0: autibsppc 0xfffffe0009817f88
```
##### `0xfffffe0009815f74` → `0xfffffe0009818024` (144 → 144 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0009816130: add sp, sp, #0x90
- 0xfffffe0009816134: retabsppc 0xfffffe0009815f78
+ 0xfffffe00098181e4: retabsppc 0xfffffe0009818028
```
##### `0xfffffe0009816218` → `0xfffffe00098182c8` (177 → 177 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0009816434: add sp, sp, #0xa0
- 0xfffffe0009816438: retabsppc 0xfffffe000981621c
+ 0xfffffe00098184e8: retabsppc 0xfffffe00098182cc
```
##### `0xfffffe00098164dc` → `0xfffffe000981858c` (189 → 189 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffe00098166d0: add sp, sp, #0xd0
- 0xfffffe00098166d4: retabsppc 0xfffffe00098164e0
+ 0xfffffe0009818784: retabsppc 0xfffffe0009818590
```
##### `0xfffffe00098167d0` → `0xfffffe0009818880` (110 → 110 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0009816910: add sp, sp, #0x60
- 0xfffffe0009816914: retabsppc 0xfffffe00098167d4
+ 0xfffffe00098189c4: retabsppc 0xfffffe0009818884
```
</details>

## `com.apple.driver.AudioSharedDARTMapperProxy` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe0007db79d0` → `0xfffffe0007db7f60`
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
| `0xfffffe000aa15830` | `0xfffffe000aa17b20` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000aa15884` | `0xfffffe000aa17b74` | `15 → 15` | `1` | — |
| `0xfffffe000aa158c0` | `0xfffffe000aa17bb0` | `15 → 15` | `1` | — |
| `0xfffffe000aa158fc` | `0xfffffe000aa17bec` | `38 → 38` | `1` | — |
| `0xfffffe000aa15994` | `0xfffffe000aa17c84` | `38 → 38` | `1` | — |
| `0xfffffe000aa15a2c` | `0xfffffe000aa17d1c` | `15 → 15` | `1` | — |
| `0xfffffe000aa15a90` | `0xfffffe000aa17d80` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000aa15adc` | `0xfffffe000aa17dcc` | `28 → 28` | `1` | — |
| `0xfffffe000aa15b60` | `0xfffffe000aa17e50` | `24 → 24` | `1` | — |
| `0xfffffe000aa15bc0` | `0xfffffe000aa17eb0` | `24 → 24` | `1` | — |
| `0xfffffe000aa15c20` | `0xfffffe000aa17f10` | `156 → 156` | `1` | — |
| `0xfffffe000aa15e90` | `0xfffffe000aa18180` | `56 → 56` | `1` | — |
| `0xfffffe000aa15f70` | `0xfffffe000aa18260` | `106 → 106` | `1` | — |
| `0xfffffe000aa16118` | `0xfffffe000aa18408` | `21 → 21` | `1` | — |
| `0xfffffe000aa16190` | `0xfffffe000aa18480` | `21 → 21` | `1` | — |
| `0xfffffe000aa161e4` | `0xfffffe000aa184d4` | `18 → 18` | `1` | — |
| `0xfffffe000aa1622c` | `0xfffffe000aa1851c` | `15 → 15` | `1` | — |
| `0xfffffe000aa16270` | `0xfffffe000aa18560` | `21 → 21` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000aa162d4` | `0xfffffe000aa185c4` | `7 → 7` | `1` | `/Library/Caches/com.apple.xbs/9DD2EDF3-46B9-4C98-9D11-A0FF7DA020…`, `/Library/Caches/com.apple.xbs/58AF0CA6-0167-4385-9E06-3D71E2FB31…` |
| `0xfffffe000aa16320` | `0xfffffe000aa18610` | `51 → 51` | `1` | — |
| `0xfffffe000aa163ec` | `0xfffffe000aa186dc` | `65 → 65` | `1` | — |
| `0xfffffe000aa168dc` | `0xfffffe000aa18bcc` | `230 → 230` | `1` | — |
| `0xfffffe000aa16fe8` | `0xfffffe000aa192d8` | `210 → 210` | `1` | — |
| `0xfffffe000aa17330` | `0xfffffe000aa19620` | `210 → 210` | `1` | — |
| `0xfffffe000aa17678` | `0xfffffe000aa19968` | `22 → 22` | `1` | — |
| `0xfffffe000aa176d0` | `0xfffffe000aa199c0` | `29 → 29` | `1` | — |
| `0xfffffe000aa17760` | `0xfffffe000aa19a50` | `11 → 11` | `1` | — |
| `0xfffffe000aa1778c` | `0xfffffe000aa19a7c` | `47 → 47` | `1` | — |
| `0xfffffe000aa17848` | `0xfffffe000aa19b38` | `407 → 407` | `1` | — |
| `0xfffffe000aa17ea4` | `0xfffffe000aa1a194` | `174 → 174` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa1815c` | `0xfffffe000aa1a44c` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa183ec` | `0xfffffe000aa1a6dc` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa18688` | `0xfffffe000aa1a978` | `139 → 139` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa188b4` | `0xfffffe000aa1aba4` | `152 → 152` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000aa18c20` | `0xfffffe000aa1af10` | `151 → 151` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa18e7c` | `0xfffffe000aa1b16c` | `170 → 170` | `1` | — |
| `0xfffffe000aa19130` | `0xfffffe000aa1b420` | `95 → 95` | `1` | — |
| `0xfffffe000aa192ac` | `0xfffffe000aa1b59c` | `115 → 115` | `1` | — |
| `0xfffffe000aa19484` | `0xfffffe000aa1b774` | `93 → 93` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa195f8` | `0xfffffe000aa1b8e8` | `102 → 102` | `1` | — |
| `0xfffffe000aa19790` | `0xfffffe000aa1ba80` | `57 → 57` | `1` | — |
| `0xfffffe000aa19874` | `0xfffffe000aa1bb64` | `285 → 285` | `1` | — |
| `0xfffffe000aa19ce8` | `0xfffffe000aa1bfd8` | `145 → 145` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa19f2c` | `0xfffffe000aa1c21c` | `90 → 90` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000aa1a0a0` | `0xfffffe000aa1c390` | `142 → 142` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa1a2d8` | `0xfffffe000aa1c5c8` | `89 → 89` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000aa1a448` | `0xfffffe000aa1c738` | `64 → 64` | `1` | — |
| `0xfffffe000aa1a548` | `0xfffffe000aa1c838` | `89 → 89` | `1` | — |
| `0xfffffe000aa1a6ac` | `0xfffffe000aa1c99c` | `102 → 102` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa1a844` | `0xfffffe000aa1cb34` | `101 → 101` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000aa1a9d8` | `0xfffffe000aa1ccc8` | `81 → 81` | `1` | — |
| `0xfffffe000aa1ac08` | `0xfffffe000aa1cef8` | `26 → 26` | `1` | `started` |
| `0xfffffe000aa1ac70` | `0xfffffe000aa1cf60` | `24 → 24` | `1` | `ret = ret == 0 ` |
| `0xfffffe000aa1acd0` | `0xfffffe000aa1cfc0` | `25 → 25` | `1` | `ret = ret == 0 ` |
| `0xfffffe000aa1ad34` | `0xfffffe000aa1d024` | `26 → 26` | `1` | `!((mExclaveCommsEndpoint) == nullptr)` |
| `0xfffffe000aa1ad9c` | `0xfffffe000aa1d08c` | `26 → 26` | `1` | `!((mWorkLoop) == nullptr)` |
| `0xfffffe000aa1ae04` | `0xfffffe000aa1d0f4` | `26 → 26` | `1` | `!((provider) == nullptr)` |
| `0xfffffe000aa1ae6c` | `0xfffffe000aa1d15c` | `26 → 26` | `1` | `ret = ret == 0 ` |
| `0xfffffe000aa1aed4` | `0xfffffe000aa1d1c4` | `26 → 26` | `1` | `ret = ret == 0 ` |

<details>
<summary><i>View normalized instruction diffs (top 40 of 59)</i></summary>

##### `0xfffffe000aa15830` → `0xfffffe000aa17b20` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000aa15874: ldp x29, x30, [sp], #0x10
- 0xfffffe000aa15878: retabsppc 0xfffffe000aa15834
+ 0xfffffe000aa17b68: retabsppc 0xfffffe000aa17b24
```
##### `0xfffffe000aa15884` → `0xfffffe000aa17b74` (15 → 15 instrs)
```diff
  0xfffffe000aa158b8: ldp x29, x30, [sp], #0x10
- 0xfffffe000aa158bc: retabsppc 0xfffffe000aa15888
+ 0xfffffe000aa17bac: retabsppc 0xfffffe000aa17b78
```
##### `0xfffffe000aa158c0` → `0xfffffe000aa17bb0` (15 → 15 instrs)
```diff
  0xfffffe000aa158f4: ldp x29, x30, [sp], #0x10
- 0xfffffe000aa158f8: retabsppc 0xfffffe000aa158c4
+ 0xfffffe000aa17be8: retabsppc 0xfffffe000aa17bb4
```
##### `0xfffffe000aa158fc` → `0xfffffe000aa17bec` (38 → 38 instrs)
```diff
  0xfffffe000aa15988: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa1598c: autibsppc 0xfffffe000aa15900
+ 0xfffffe000aa17c7c: autibsppc 0xfffffe000aa17bf0
```
##### `0xfffffe000aa15994` → `0xfffffe000aa17c84` (38 → 38 instrs)
```diff
  0xfffffe000aa15a20: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa15a24: autibsppc 0xfffffe000aa15998
+ 0xfffffe000aa17d14: autibsppc 0xfffffe000aa17c88
```
##### `0xfffffe000aa15a2c` → `0xfffffe000aa17d1c` (15 → 15 instrs)
```diff
  0xfffffe000aa15a5c: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa15a60: autibsppc 0xfffffe000aa15a30
+ 0xfffffe000aa17d50: autibsppc 0xfffffe000aa17d20
```
##### `0xfffffe000aa15a90` → `0xfffffe000aa17d80` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000aa15ad4: ldp x29, x30, [sp], #0x10
- 0xfffffe000aa15ad8: retabsppc 0xfffffe000aa15a94
+ 0xfffffe000aa17dc8: retabsppc 0xfffffe000aa17d84
```
##### `0xfffffe000aa15adc` → `0xfffffe000aa17dcc` (28 → 28 instrs)
```diff
  0xfffffe000aa15b44: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa15b48: retabsppc 0xfffffe000aa15ae0
+ 0xfffffe000aa17e38: retabsppc 0xfffffe000aa17dd0
```
##### `0xfffffe000aa15b60` → `0xfffffe000aa17e50` (24 → 24 instrs)
```diff
  0xfffffe000aa15bb8: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa15bbc: retabsppc 0xfffffe000aa15b64
+ 0xfffffe000aa17eac: retabsppc 0xfffffe000aa17e54
```
##### `0xfffffe000aa15bc0` → `0xfffffe000aa17eb0` (24 → 24 instrs)
```diff
  0xfffffe000aa15c18: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa15c1c: retabsppc 0xfffffe000aa15bc4
+ 0xfffffe000aa17f0c: retabsppc 0xfffffe000aa17eb4
```
##### `0xfffffe000aa15c20` → `0xfffffe000aa17f10` (156 → 156 instrs)
```diff
  0xfffffe000aa15e88: add sp, sp, #0x40
- 0xfffffe000aa15e8c: retabsppc 0xfffffe000aa15c24
+ 0xfffffe000aa1817c: retabsppc 0xfffffe000aa17f14
```
##### `0xfffffe000aa15e90` → `0xfffffe000aa18180` (56 → 56 instrs)
```diff
  0xfffffe000aa15f68: add sp, sp, #0xa0
- 0xfffffe000aa15f6c: retabsppc 0xfffffe000aa15e94
+ 0xfffffe000aa1825c: retabsppc 0xfffffe000aa18184
```
##### `0xfffffe000aa15f70` → `0xfffffe000aa18260` (106 → 106 instrs)
```diff
  0xfffffe000aa160e8: add sp, sp, #0x70
- 0xfffffe000aa160ec: retabsppc 0xfffffe000aa15f74
+ 0xfffffe000aa183dc: retabsppc 0xfffffe000aa18264
```
##### `0xfffffe000aa16118` → `0xfffffe000aa18408` (21 → 21 instrs)
```diff
  0xfffffe000aa16164: add sp, sp, #0x30
- 0xfffffe000aa16168: retabsppc 0xfffffe000aa1611c
+ 0xfffffe000aa18458: retabsppc 0xfffffe000aa1840c
```
##### `0xfffffe000aa16190` → `0xfffffe000aa18480` (21 → 21 instrs)
```diff
  0xfffffe000aa161dc: add sp, sp, #0x30
- 0xfffffe000aa161e0: retabsppc 0xfffffe000aa16194
+ 0xfffffe000aa184d0: retabsppc 0xfffffe000aa18484
```
##### `0xfffffe000aa161e4` → `0xfffffe000aa184d4` (18 → 18 instrs)
```diff
  0xfffffe000aa16220: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa16224: autibsppc 0xfffffe000aa161e8
+ 0xfffffe000aa18514: autibsppc 0xfffffe000aa184d8
```
##### `0xfffffe000aa1622c` → `0xfffffe000aa1851c` (15 → 15 instrs)
```diff
  0xfffffe000aa1625c: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa16260: autibsppc 0xfffffe000aa16230
+ 0xfffffe000aa18550: autibsppc 0xfffffe000aa18520
```
##### `0xfffffe000aa16270` → `0xfffffe000aa18560` (21 → 21 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000aa162bc: ldp x29, x30, [sp], #0x10
- 0xfffffe000aa162c0: retabsppc 0xfffffe000aa16274
+ 0xfffffe000aa185b0: retabsppc 0xfffffe000aa18564
```
##### `0xfffffe000aa162d4` → `0xfffffe000aa185c4` (7 → 7 instrs — refs: '/Library/Caches/com.apple.xbs/9DD2EDF3-46B9-4C98-9D11-A0FF7D', '/Library/Caches/com.apple.xbs/58AF0CA6-0167-4385-9E06-3D71E2')
```diff
  0xfffffe000aa162d8: adrp x8, 0xfffffe0007db8000
- 0xfffffe000aa162dc: add x8, x8, #0xca
+ 0xfffffe000aa185cc: add x8, x8, #0x65a
```
##### `0xfffffe000aa16320` → `0xfffffe000aa18610` (51 → 51 instrs)
```diff
  0xfffffe000aa163e0: add sp, sp, #0xf0
- 0xfffffe000aa163e4: retabsppc 0xfffffe000aa16324
+ 0xfffffe000aa186d4: retabsppc 0xfffffe000aa18614
```
##### `0xfffffe000aa163ec` → `0xfffffe000aa186dc` (65 → 65 instrs)
```diff
  0xfffffe000aa164e4: add sp, sp, #0x110
- 0xfffffe000aa164e8: retabsppc 0xfffffe000aa163f0
+ 0xfffffe000aa187d8: retabsppc 0xfffffe000aa186e0
```
##### `0xfffffe000aa168dc` → `0xfffffe000aa18bcc` (230 → 230 instrs)
```diff
  0xfffffe000aa16c64: add sp, sp, #0x150
- 0xfffffe000aa16c68: retabsppc 0xfffffe000aa168e0
+ 0xfffffe000aa18f58: retabsppc 0xfffffe000aa18bd0
```
##### `0xfffffe000aa16fe8` → `0xfffffe000aa192d8` (210 → 210 instrs)
```diff
  0xfffffe000aa17320: add sp, sp, #0x130
- 0xfffffe000aa17324: retabsppc 0xfffffe000aa16fec
+ 0xfffffe000aa19614: retabsppc 0xfffffe000aa192dc
```
##### `0xfffffe000aa17330` → `0xfffffe000aa19620` (210 → 210 instrs)
```diff
  0xfffffe000aa17668: add sp, sp, #0x130
- 0xfffffe000aa1766c: retabsppc 0xfffffe000aa17334
+ 0xfffffe000aa1995c: retabsppc 0xfffffe000aa19624
```
##### `0xfffffe000aa17678` → `0xfffffe000aa19968` (22 → 22 instrs)
```diff
  0xfffffe000aa176c8: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa176cc: retabsppc 0xfffffe000aa1767c
+ 0xfffffe000aa199bc: retabsppc 0xfffffe000aa1996c
```
##### `0xfffffe000aa176d0` → `0xfffffe000aa199c0` (29 → 29 instrs)
```diff
  0xfffffe000aa1773c: ldp x22, x21, [sp], #0x30
- 0xfffffe000aa17740: retabsppc 0xfffffe000aa176d4
+ 0xfffffe000aa19a30: retabsppc 0xfffffe000aa199c4
```
##### `0xfffffe000aa17760` → `0xfffffe000aa19a50` (11 → 11 instrs)
```diff
  0xfffffe000aa17784: add sp, sp, #0x20
- 0xfffffe000aa17788: retabsppc 0xfffffe000aa17764
+ 0xfffffe000aa19a78: retabsppc 0xfffffe000aa19a54
```
##### `0xfffffe000aa1778c` → `0xfffffe000aa19a7c` (47 → 47 instrs)
```diff
  0xfffffe000aa17840: add sp, sp, #0x60
- 0xfffffe000aa17844: retabsppc 0xfffffe000aa17790
+ 0xfffffe000aa19b34: retabsppc 0xfffffe000aa19a80
```
##### `0xfffffe000aa17848` → `0xfffffe000aa19b38` (407 → 407 instrs)
```diff
  0xfffffe000aa17e70: add sp, sp, #0xf0
- 0xfffffe000aa17e74: retabsppc 0xfffffe000aa1784c
+ 0xfffffe000aa1a164: retabsppc 0xfffffe000aa19b3c
```
##### `0xfffffe000aa17ea4` → `0xfffffe000aa1a194` (174 → 174 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aa18130: add sp, sp, #0x60
- 0xfffffe000aa18134: retabsppc 0xfffffe000aa17ea8
+ 0xfffffe000aa1a424: retabsppc 0xfffffe000aa1a198
```
##### `0xfffffe000aa1815c` → `0xfffffe000aa1a44c` (164 → 164 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aa183c0: add sp, sp, #0x60
- 0xfffffe000aa183c4: retabsppc 0xfffffe000aa18160
+ 0xfffffe000aa1a6b4: retabsppc 0xfffffe000aa1a450
```
##### `0xfffffe000aa183ec` → `0xfffffe000aa1a6dc` (164 → 164 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aa18650: add sp, sp, #0x60
- 0xfffffe000aa18654: retabsppc 0xfffffe000aa183f0
+ 0xfffffe000aa1a944: retabsppc 0xfffffe000aa1a6e0
```
##### `0xfffffe000aa18688` → `0xfffffe000aa1a978` (139 → 139 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aa18848: add sp, sp, #0x120
- 0xfffffe000aa1884c: retabsppc 0xfffffe000aa1868c
+ 0xfffffe000aa1ab3c: retabsppc 0xfffffe000aa1a97c
```
##### `0xfffffe000aa188b4` → `0xfffffe000aa1aba4` (152 → 152 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffe000aa18ad0: add sp, sp, #0x130
- 0xfffffe000aa18ad4: retabsppc 0xfffffe000aa188b8
+ 0xfffffe000aa1adc4: retabsppc 0xfffffe000aa1aba8
```
##### `0xfffffe000aa18c20` → `0xfffffe000aa1af10` (151 → 151 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aa18e40: add sp, sp, #0x120
- 0xfffffe000aa18e44: retabsppc 0xfffffe000aa18c24
+ 0xfffffe000aa1b134: retabsppc 0xfffffe000aa1af14
```
##### `0xfffffe000aa18e7c` → `0xfffffe000aa1b16c` (170 → 170 instrs)
```diff
  0xfffffe000aa19100: add sp, sp, #0x140
- 0xfffffe000aa19104: retabsppc 0xfffffe000aa18e80
+ 0xfffffe000aa1b3f4: retabsppc 0xfffffe000aa1b170
```
##### `0xfffffe000aa19130` → `0xfffffe000aa1b420` (95 → 95 instrs)
```diff
  0xfffffe000aa19298: add sp, sp, #0xf0
- 0xfffffe000aa1929c: retabsppc 0xfffffe000aa19134
+ 0xfffffe000aa1b58c: retabsppc 0xfffffe000aa1b424
```
##### `0xfffffe000aa192ac` → `0xfffffe000aa1b59c` (115 → 115 instrs)
```diff
  0xfffffe000aa1946c: add sp, sp, #0x160
- 0xfffffe000aa19470: retabsppc 0xfffffe000aa192b0
+ 0xfffffe000aa1b760: retabsppc 0xfffffe000aa1b5a0
```
##### `0xfffffe000aa19484` → `0xfffffe000aa1b774` (93 → 93 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aa195cc: add sp, sp, #0x120
- 0xfffffe000aa195d0: retabsppc 0xfffffe000aa19488
+ 0xfffffe000aa1b8c0: retabsppc 0xfffffe000aa1b778
```
##### `0xfffffe000aa195f8` → `0xfffffe000aa1b8e8` (102 → 102 instrs)
```diff
  0xfffffe000aa1977c: add sp, sp, #0x110
- 0xfffffe000aa19780: retabsppc 0xfffffe000aa195fc
+ 0xfffffe000aa1ba70: retabsppc 0xfffffe000aa1b8ec
```
</details>

## `com.apple.driver.IODARTFamily` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe00079d72f0` → `0xfffffe00079d7760`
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
| `0xfffffe000a107ca0` | `0xfffffe000a109d20` | `280 → 280` | `7` | — |
| `0xfffffe000a1129b4` | `0xfffffe000a114a34` | `375 → 375` | `4` | `callPlatformFunction`, `IODARTMapper`, `(%s) %s::%s: passed object %p is not IODARTVMAllocator\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a108b40` | `0xfffffe000a10abc0` | `30 → 30` | `2` | — |
| `0xfffffe000a10db70` | `0xfffffe000a10fbf0` | `95 → 95` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a10e124` | `0xfffffe000a1101a4` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a10e1a8` | `0xfffffe000a110228` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a10e6b4` | `0xfffffe000a110734` | `78 → 78` | `2` | `_iomdCacheReclaimStop`, `IODARTMapper`, `(%s) %s::%s: result=%d,_reclaimScheduled=%d\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a110c70` | `0xfffffe000a112cf0` | `112 → 112` | `2` | `_iovmFree`, `IODARTMapper`, `(%s) %s::%s: free request at 0x%08x has different number of clie…`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a117194` | `0xfffffe000a119214` | `388 → 388` | `2` | `retrieveVMLimits`, `externalMethod`, `IODARTMapperClient`, `(%s) %s::%s: GetAllocations: no structure or descriptor\n` |
| `0xfffffe000a105b20` | `0xfffffe000a107ba0` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a105b74` | `0xfffffe000a107bf4` | `17 → 17` | `1` | `dead-mappings` |
| `0xfffffe000a105bd0` | `0xfffffe000a107c50` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a105c54` | `0xfffffe000a107cd4` | `367 → 367` | `1` | `dart-options`, `smmu-options`, `manual-availability`, `relaxed-rw-protections`, +12 more |
| `0xfffffe000a106210` | `0xfffffe000a108290` | `31 → 31` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a10628c` | `0xfffffe000a10830c` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a1063f0` | `0xfffffe000a108470` | `45 → 45` | `1` | — |
| `0xfffffe000a1064a4` | `0xfffffe000a108524` | `13 → 13` | `1` | — |
| `0xfffffe000a1064f4` | `0xfffffe000a108574` | `39 → 39` | `1` | — |
| `0xfffffe000a106590` | `0xfffffe000a108610` | `60 → 60` | `1` | — |
| `0xfffffe000a106680` | `0xfffffe000a108700` | `39 → 39` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a10674c` | `0xfffffe000a1087cc` | `209 → 209` | `1` | `pt-region-%d`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a106a90` | `0xfffffe000a108b10` | `83 → 83` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a106bdc` | `0xfffffe000a108c5c` | `77 → 77` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a106d10` | `0xfffffe000a108d90` | `109 → 109` | `1` | `%s(%d): L%u(%d) page table @ %p:\n`, `  %016llx`, `%s L%u(%d): %04X:`, `%s\n` |
| `0xfffffe000a106ec4` | `0xfffffe000a108f44` | `50 → 50` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a106f8c` | `0xfffffe000a10900c` | `648 → 648` | `1` | `real-time`, `l%u-tt-%u`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, +3 more |
| `0xfffffe000a1079f8` | `0xfffffe000a109a78` | `57 → 57` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a107b28` | `0xfffffe000a109ba8` | `43 → 43` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a107bf8` | `0xfffffe000a109c78` | `42 → 42` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a108100` | `0xfffffe000a10a180` | `40 → 40` | `1` | — |
| `0xfffffe000a1081b8` | `0xfffffe000a10a238` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a10831c` | `0xfffffe000a10a39c` | `171 → 171` | `1` | `_errorHandlerUnregister`, `IODART`, `(%s) %s::%s: client_function=%p,%p clientObject=%p,%p clientOpti…`, `/IODART.cpp`, +1 more |
| `0xfffffe000a108604` | `0xfffffe000a10a684` | `13 → 13` | `1` | — |
| `0xfffffe000a108638` | `0xfffffe000a10a6b8` | `19 → 19` | `1` | — |
| `0xfffffe000a10870c` | `0xfffffe000a10a78c` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a108760` | `0xfffffe000a10a7e0` | `14 → 14` | `1` | — |
| `0xfffffe000a108798` | `0xfffffe000a10a818` | `14 → 14` | `1` | — |
| `0xfffffe000a1087e0` | `0xfffffe000a10a860` | `15 → 15` | `1` | — |
| `0xfffffe000a108844` | `0xfffffe000a10a8c4` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a108890` | `0xfffffe000a10a910` | `27 → 27` | `1` | — |
| `0xfffffe000a108910` | `0xfffffe000a10a990` | `23 → 23` | `1` | — |
| `0xfffffe000a10896c` | `0xfffffe000a10a9ec` | `23 → 23` | `1` | — |
| `0xfffffe000a1089c8` | `0xfffffe000a10aa48` | `27 → 27` | `1` | — |
| `0xfffffe000a108a34` | `0xfffffe000a10aab4` | `45 → 45` | `1` | — |
| `0xfffffe000a108ae8` | `0xfffffe000a10ab68` | `22 → 22` | `1` | — |
| `0xfffffe000a108c88` | `0xfffffe000a10ad08` | `38 → 38` | `1` | `IODART`, `IODARTMapperNub` |
| `0xfffffe000a108d20` | `0xfffffe000a10ada0` | `12 → 12` | `1` | — |
| `0xfffffe000a108d6c` | `0xfffffe000a10adec` | `19 → 19` | `1` | `IODARTClient` |
| `0xfffffe000a108dc0` | `0xfffffe000a10ae40` | `14 → 14` | `1` | — |
| `0xfffffe000a108df8` | `0xfffffe000a10ae78` | `14 → 14` | `1` | — |
| `0xfffffe000a108e40` | `0xfffffe000a10aec0` | `15 → 15` | `1` | — |
| `0xfffffe000a108ea4` | `0xfffffe000a10af24` | `19 → 19` | `1` | `IODARTClient` |
| `0xfffffe000a108ef0` | `0xfffffe000a10af70` | `27 → 27` | `1` | — |
| `0xfffffe000a108f70` | `0xfffffe000a10aff0` | `23 → 23` | `1` | — |
| `0xfffffe000a108fcc` | `0xfffffe000a10b04c` | `23 → 23` | `1` | — |
| `0xfffffe000a109030` | `0xfffffe000a10b0b0` | `33 → 33` | `1` | — |
| `0xfffffe000a1090b4` | `0xfffffe000a10b134` | `77 → 77` | `1` | `destroyMapper` |
| `0xfffffe000a1091e8` | `0xfffffe000a10b268` | `32 → 32` | `1` | — |
| `0xfffffe000a109268` | `0xfffffe000a10b2e8` | `96 → 96` | `1` | `_mapClientBuffer`, `IODARTClient`, `(%s) %s::%s: descriptor map failed\n`, `/IODARTClient.cpp`, +1 more |
| `0xfffffe000a1093e8` | `0xfffffe000a10b468` | `62 → 62` | `1` | — |
| … | … | … | … | _154 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 214)</i></summary>

##### `0xfffffe000a107ca0` → `0xfffffe000a109d20` (280 → 280 instrs)
```diff
  0xfffffe000a107d4c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a107d50: autibsppc 0xfffffe000a107ca4
+ 0xfffffe000a109dd0: autibsppc 0xfffffe000a109d24
  0xfffffe000a107d98: ldp x26, x25, [sp], #0x50
- 0xfffffe000a107d9c: autibsppc 0xfffffe000a107ca4
+ 0xfffffe000a109e1c: autibsppc 0xfffffe000a109d24
  0xfffffe000a107dd0: ldp x26, x25, [sp], #0x50
- 0xfffffe000a107dd4: retabsppc 0xfffffe000a107ca4
+ 0xfffffe000a109e54: retabsppc 0xfffffe000a109d24
  0xfffffe000a107ebc: ldp x26, x25, [sp], #0x50
- 0xfffffe000a107ec0: autibsppc 0xfffffe000a107ca4
+ 0xfffffe000a109f40: autibsppc 0xfffffe000a109d24
  0xfffffe000a107f90: ldp x26, x25, [sp], #0x50
- 0xfffffe000a107f94: autibsppc 0xfffffe000a107ca4
+ 0xfffffe000a10a014: autibsppc 0xfffffe000a109d24
  0xfffffe000a108038: ldp x26, x25, [sp], #0x50
- 0xfffffe000a10803c: autibsppc 0xfffffe000a107ca4
+ 0xfffffe000a10a0bc: autibsppc 0xfffffe000a109d24
  0xfffffe000a1080ec: ldp x26, x25, [sp], #0x50
- 0xfffffe000a1080f0: autibsppc 0xfffffe000a107ca4
+ 0xfffffe000a10a170: autibsppc 0xfffffe000a109d24
```
##### `0xfffffe000a1129b4` → `0xfffffe000a114a34` (375 → 375 instrs — refs: 'callPlatformFunction', 'IODARTMapper', '(%s) %s::%s: passed object %p is not IODARTVMAllocator\n')
```diff
  0xfffffe000a112c18: add sp, sp, #0x90
- 0xfffffe000a112c1c: autibsppc 0xfffffe000a1129b8
+ 0xfffffe000a114c9c: autibsppc 0xfffffe000a114a38
  0xfffffe000a112cb0: add sp, sp, #0x90
- 0xfffffe000a112cb4: autibsppc 0xfffffe000a1129b8
+ 0xfffffe000a114d34: autibsppc 0xfffffe000a114a38
  0xfffffe000a112dbc: add sp, sp, #0x90
- 0xfffffe000a112dc0: retabsppc 0xfffffe000a1129b8
+ 0xfffffe000a114e40: retabsppc 0xfffffe000a114a38
  0xfffffe000a112e00: add sp, sp, #0x90
- 0xfffffe000a112e04: autibsppc 0xfffffe000a1129b8
+ 0xfffffe000a114e84: autibsppc 0xfffffe000a114a38
```
##### `0xfffffe000a108b40` → `0xfffffe000a10abc0` (30 → 30 instrs)
```diff
  0xfffffe000a108b78: ldp x22, x21, [sp], #0x30
- 0xfffffe000a108b7c: retabsppc 0xfffffe000a108b44
+ 0xfffffe000a10abfc: retabsppc 0xfffffe000a10abc4
  0xfffffe000a108ba4: ldp x22, x21, [sp], #0x30
- 0xfffffe000a108ba8: autibsppc 0xfffffe000a108b44
+ 0xfffffe000a10ac28: autibsppc 0xfffffe000a10abc4
```
##### `0xfffffe000a10db70` → `0xfffffe000a10fbf0` (95 → 95 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a10dbbc: add sp, sp, #0x40
- 0xfffffe000a10dbc0: retabsppc 0xfffffe000a10db74
+ 0xfffffe000a10fc40: retabsppc 0xfffffe000a10fbf4
  0xfffffe000a10dc88: add sp, sp, #0x40
- 0xfffffe000a10dc8c: autibsppc 0xfffffe000a10db74
+ 0xfffffe000a10fd0c: autibsppc 0xfffffe000a10fbf4
```
##### `0xfffffe000a10e124` → `0xfffffe000a1101a4` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a10e168: add sp, sp, #0x40
- 0xfffffe000a10e16c: autibsppc 0xfffffe000a10e128
+ 0xfffffe000a1101ec: autibsppc 0xfffffe000a1101a8
  0xfffffe000a10e17c: add sp, sp, #0x40
- 0xfffffe000a10e180: retabsppc 0xfffffe000a10e128
+ 0xfffffe000a110200: retabsppc 0xfffffe000a1101a8
```
##### `0xfffffe000a10e1a8` → `0xfffffe000a110228` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a10e1ec: add sp, sp, #0x40
- 0xfffffe000a10e1f0: autibsppc 0xfffffe000a10e1ac
+ 0xfffffe000a110270: autibsppc 0xfffffe000a11022c
  0xfffffe000a10e200: add sp, sp, #0x40
- 0xfffffe000a10e204: retabsppc 0xfffffe000a10e1ac
+ 0xfffffe000a110284: retabsppc 0xfffffe000a11022c
```
##### `0xfffffe000a10e6b4` → `0xfffffe000a110734` (78 → 78 instrs — refs: '_iomdCacheReclaimStop', 'IODARTMapper', '(%s) %s::%s: result=%d,_reclaimScheduled=%d\n')
```diff
  0xfffffe000a10e77c: add sp, sp, #0x50
- 0xfffffe000a10e780: retabsppc 0xfffffe000a10e6b8
+ 0xfffffe000a110800: retabsppc 0xfffffe000a110738
  0xfffffe000a10e7bc: add sp, sp, #0x50
- 0xfffffe000a10e7c0: autibsppc 0xfffffe000a10e6b8
+ 0xfffffe000a110840: autibsppc 0xfffffe000a110738
```
##### `0xfffffe000a110c70` → `0xfffffe000a112cf0` (112 → 112 instrs — refs: '_iovmFree', 'IODARTMapper', '(%s) %s::%s: free request at 0x%08x has different number of ')
```diff
  0xfffffe000a110d48: add sp, sp, #0xa0
- 0xfffffe000a110d4c: autibsppc 0xfffffe000a110c74
+ 0xfffffe000a112dcc: autibsppc 0xfffffe000a112cf4
  0xfffffe000a110e04: add sp, sp, #0xa0
- 0xfffffe000a110e08: retabsppc 0xfffffe000a110c74
+ 0xfffffe000a112e88: retabsppc 0xfffffe000a112cf4
```
##### `0xfffffe000a117194` → `0xfffffe000a119214` (388 → 388 instrs — refs: 'retrieveVMLimits', 'externalMethod', 'IODARTMapperClient')
```diff
  0xfffffe000a1175b0: add sp, sp, #0xa0
- 0xfffffe000a1175b4: autibsppc 0xfffffe000a117198
+ 0xfffffe000a119634: autibsppc 0xfffffe000a119218
  0xfffffe000a1175fc: add sp, sp, #0xa0
- 0xfffffe000a117600: retabsppc 0xfffffe000a117198
+ 0xfffffe000a119680: retabsppc 0xfffffe000a119218
```
##### `0xfffffe000a105b20` → `0xfffffe000a107ba0` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a105b64: ldp x29, x30, [sp], #0x10
- 0xfffffe000a105b68: retabsppc 0xfffffe000a105b24
+ 0xfffffe000a107be8: retabsppc 0xfffffe000a107ba4
```
##### `0xfffffe000a105b74` → `0xfffffe000a107bf4` (17 → 17 instrs — refs: 'dead-mappings')
```diff
  0xfffffe000a105bb0: ldp x29, x30, [sp], #0x10
- 0xfffffe000a105bb4: retabsppc 0xfffffe000a105b78
+ 0xfffffe000a107c34: retabsppc 0xfffffe000a107bf8
```
##### `0xfffffe000a105bd0` → `0xfffffe000a107c50` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a105c14: ldp x29, x30, [sp], #0x10
- 0xfffffe000a105c18: retabsppc 0xfffffe000a105bd4
+ 0xfffffe000a107c98: retabsppc 0xfffffe000a107c54
```
##### `0xfffffe000a105c54` → `0xfffffe000a107cd4` (367 → 367 instrs — refs: 'dart-options', 'smmu-options', 'manual-availability')
```diff
  0xfffffe000a106164: add sp, sp, #0x60
- 0xfffffe000a106168: retabsppc 0xfffffe000a105c58
+ 0xfffffe000a1081e8: retabsppc 0xfffffe000a107cd8
```
##### `0xfffffe000a106210` → `0xfffffe000a108290` (31 → 31 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a106254: add sp, sp, #0x30
- 0xfffffe000a106258: retabsppc 0xfffffe000a106214
+ 0xfffffe000a1082d8: retabsppc 0xfffffe000a108294
```
##### `0xfffffe000a10628c` → `0xfffffe000a10830c` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a1063b8: add sp, sp, #0x50
- 0xfffffe000a1063bc: autibsppc 0xfffffe000a106290
+ 0xfffffe000a10843c: autibsppc 0xfffffe000a108310
```
##### `0xfffffe000a1063f0` → `0xfffffe000a108470` (45 → 45 instrs)
```diff
  0xfffffe000a10649c: ldp x22, x21, [sp], #0x30
- 0xfffffe000a1064a0: retabsppc 0xfffffe000a1063f4
+ 0xfffffe000a108520: retabsppc 0xfffffe000a108474
```
##### `0xfffffe000a1064a4` → `0xfffffe000a108524` (13 → 13 instrs)
```diff
  0xfffffe000a1064d0: ldp x20, x19, [sp], #0x20
- 0xfffffe000a1064d4: retabsppc 0xfffffe000a1064a8
+ 0xfffffe000a108554: retabsppc 0xfffffe000a108528
```
##### `0xfffffe000a1064f4` → `0xfffffe000a108574` (39 → 39 instrs)
```diff
  0xfffffe000a106584: ldp x22, x21, [sp], #0x30
- 0xfffffe000a106588: autibsppc 0xfffffe000a1064f4
+ 0xfffffe000a108608: autibsppc 0xfffffe000a108574
```
##### `0xfffffe000a106590` → `0xfffffe000a108610` (60 → 60 instrs)
```diff
  0xfffffe000a106678: ldp x22, x21, [sp], #0x30
- 0xfffffe000a10667c: retabsppc 0xfffffe000a106594
+ 0xfffffe000a1086fc: retabsppc 0xfffffe000a108614
```
##### `0xfffffe000a106680` → `0xfffffe000a108700` (39 → 39 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a1066f0: add sp, sp, #0x40
- 0xfffffe000a1066f4: retabsppc 0xfffffe000a106684
+ 0xfffffe000a108774: retabsppc 0xfffffe000a108704
```
##### `0xfffffe000a10674c` → `0xfffffe000a1087cc` (209 → 209 instrs — refs: 'pt-region-%d', '/IODART.cpp', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a1069f4: add sp, sp, #0x110
- 0xfffffe000a1069f8: retabsppc 0xfffffe000a106750
+ 0xfffffe000a108a78: retabsppc 0xfffffe000a1087d0
```
##### `0xfffffe000a106a90` → `0xfffffe000a108b10` (83 → 83 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a106ba4: add sp, sp, #0x30
- 0xfffffe000a106ba8: retabsppc 0xfffffe000a106a94
+ 0xfffffe000a108c28: retabsppc 0xfffffe000a108b14
```
##### `0xfffffe000a106bdc` → `0xfffffe000a108c5c` (77 → 77 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a106cb4: add sp, sp, #0x70
- 0xfffffe000a106cb8: retabsppc 0xfffffe000a106be0
+ 0xfffffe000a108d38: retabsppc 0xfffffe000a108c60
```
##### `0xfffffe000a106d10` → `0xfffffe000a108d90` (109 → 109 instrs — refs: '%s(%d): L%u(%d) page table @ %p:\n', '  %016llx', '%s L%u(%d): %04X:')
```diff
  0xfffffe000a106dd8: add sp, sp, #0x1a0
- 0xfffffe000a106ddc: retabsppc 0xfffffe000a106d14
+ 0xfffffe000a108e5c: retabsppc 0xfffffe000a108d94
```
##### `0xfffffe000a106ec4` → `0xfffffe000a108f44` (50 → 50 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a106f3c: add sp, sp, #0x30
- 0xfffffe000a106f40: retabsppc 0xfffffe000a106ec8
+ 0xfffffe000a108fc0: retabsppc 0xfffffe000a108f48
```
##### `0xfffffe000a106f8c` → `0xfffffe000a10900c` (648 → 648 instrs — refs: 'real-time', 'l%u-tt-%u', '/IODART.cpp')
```diff
  0xfffffe000a1078e0: add sp, sp, #0x130
- 0xfffffe000a1078e4: retabsppc 0xfffffe000a106f90
+ 0xfffffe000a109964: retabsppc 0xfffffe000a109010
```
##### `0xfffffe000a1079f8` → `0xfffffe000a109a78` (57 → 57 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a107a8c: add sp, sp, #0x30
- 0xfffffe000a107a90: retabsppc 0xfffffe000a1079fc
+ 0xfffffe000a109b10: retabsppc 0xfffffe000a109a7c
```
##### `0xfffffe000a107b28` → `0xfffffe000a109ba8` (43 → 43 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a107ba8: add sp, sp, #0x40
- 0xfffffe000a107bac: retabsppc 0xfffffe000a107b2c
+ 0xfffffe000a109c2c: retabsppc 0xfffffe000a109bac
```
##### `0xfffffe000a107bf8` → `0xfffffe000a109c78` (42 → 42 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a107c68: add sp, sp, #0x40
- 0xfffffe000a107c6c: autibsppc 0xfffffe000a107bfc
+ 0xfffffe000a109cec: autibsppc 0xfffffe000a109c7c
```
##### `0xfffffe000a108100` → `0xfffffe000a10a180` (40 → 40 instrs)
```diff
  0xfffffe000a108198: ldp x24, x23, [sp], #0x40
- 0xfffffe000a10819c: retabsppc 0xfffffe000a108104
+ 0xfffffe000a10a21c: retabsppc 0xfffffe000a10a184
```
##### `0xfffffe000a1081b8` → `0xfffffe000a10a238` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a1082f0: add sp, sp, #0x70
- 0xfffffe000a1082f4: retabsppc 0xfffffe000a1081bc
+ 0xfffffe000a10a374: retabsppc 0xfffffe000a10a23c
```
##### `0xfffffe000a10831c` → `0xfffffe000a10a39c` (171 → 171 instrs — refs: '_errorHandlerUnregister', 'IODART', '(%s) %s::%s: client_function=%p,%p clientObject=%p,%p client')
```diff
  0xfffffe000a10858c: add sp, sp, #0xd0
- 0xfffffe000a108590: retabsppc 0xfffffe000a108320
+ 0xfffffe000a10a610: retabsppc 0xfffffe000a10a3a0
```
##### `0xfffffe000a108604` → `0xfffffe000a10a684` (13 → 13 instrs)
```diff
  0xfffffe000a108630: add sp, sp, #0x20
- 0xfffffe000a108634: retabsppc 0xfffffe000a108608
+ 0xfffffe000a10a6b4: retabsppc 0xfffffe000a10a688
```
##### `0xfffffe000a108638` → `0xfffffe000a10a6b8` (19 → 19 instrs)
```diff
  0xfffffe000a10867c: ldp x20, x19, [sp], #0x20
- 0xfffffe000a108680: retabsppc 0xfffffe000a10863c
+ 0xfffffe000a10a700: retabsppc 0xfffffe000a10a6bc
```
##### `0xfffffe000a10870c` → `0xfffffe000a10a78c` (19 → 19 instrs — refs: 'IODARTMapperNub')
```diff
  0xfffffe000a108750: ldp x29, x30, [sp], #0x10
- 0xfffffe000a108754: retabsppc 0xfffffe000a108710
+ 0xfffffe000a10a7d4: retabsppc 0xfffffe000a10a790
```
##### `0xfffffe000a108760` → `0xfffffe000a10a7e0` (14 → 14 instrs)
```diff
  0xfffffe000a108790: ldp x29, x30, [sp], #0x10
- 0xfffffe000a108794: retabsppc 0xfffffe000a108764
+ 0xfffffe000a10a814: retabsppc 0xfffffe000a10a7e4
```
##### `0xfffffe000a108798` → `0xfffffe000a10a818` (14 → 14 instrs)
```diff
  0xfffffe000a1087c8: ldp x29, x30, [sp], #0x10
- 0xfffffe000a1087cc: retabsppc 0xfffffe000a10879c
+ 0xfffffe000a10a84c: retabsppc 0xfffffe000a10a81c
```
##### `0xfffffe000a1087e0` → `0xfffffe000a10a860` (15 → 15 instrs)
```diff
  0xfffffe000a108810: ldp x20, x19, [sp], #0x20
- 0xfffffe000a108814: autibsppc 0xfffffe000a1087e4
+ 0xfffffe000a10a894: autibsppc 0xfffffe000a10a864
```
##### `0xfffffe000a108844` → `0xfffffe000a10a8c4` (19 → 19 instrs — refs: 'IODARTMapperNub')
```diff
  0xfffffe000a108888: ldp x29, x30, [sp], #0x10
- 0xfffffe000a10888c: retabsppc 0xfffffe000a108848
+ 0xfffffe000a10a90c: retabsppc 0xfffffe000a10a8c8
```
##### `0xfffffe000a108890` → `0xfffffe000a10a910` (27 → 27 instrs)
```diff
  0xfffffe000a1088f4: ldp x20, x19, [sp], #0x20
- 0xfffffe000a1088f8: retabsppc 0xfffffe000a108894
+ 0xfffffe000a10a978: retabsppc 0xfffffe000a10a914
```
</details>
