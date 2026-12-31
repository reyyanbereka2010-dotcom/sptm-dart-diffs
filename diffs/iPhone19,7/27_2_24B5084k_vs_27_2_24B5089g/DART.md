# DART High-Level Diff: 27.2 beta (24B5084k) → 27.2 beta 2 (24B5089g)

## Kext Overview

| Kext | Status | Functions (Old → New) | Changed / Added / Removed | Strings (+/-) |
| :--- | :--- | :---: | :---: | :---: |
| `com.apple.driver.AppleT8110DART` | `changed` | `171 → 171` | `81 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.AudioSharedDARTMapperProxy` | `changed` | `158 → 158` | `59 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.IODARTFamily` | `changed` | `398 → 398` | `222 / +1 / -1` | `+0 / -0` |

## `com.apple.driver.AppleT8110DART` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe00077b2130` → `0xfffffe00077b2e30`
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
| `0xfffffe00098155e8` | `0xfffffe0009816fb8` | `71 → 71` | `2` | — |
| `0xfffffe0009816d20` | `0xfffffe00098186f0` | `69 → 69` | `2` | — |
| `0xfffffe0009817f48` | `0xfffffe0009819918` | `19 → 19` | `2` | — |
| `0xfffffe00098190fc` | `0xfffffe000981aacc` | `416 → 416` | `2` | `SMMU`, `DART`, ` after shutdown`, `_fatalException`, +28 more |
| `0xfffffe000981b710` | `0xfffffe000981d0e0` | `44 → 44` | `2` | — |
| `0xfffffe0009811130` | `0xfffffe0009812b00` | `19 → 19` | `1` | `AppleT8110DART` |
| `0xfffffe0009811184` | `0xfffffe0009812b54` | `14 → 14` | `1` | — |
| `0xfffffe00098111bc` | `0xfffffe0009812b8c` | `14 → 14` | `1` | — |
| `0xfffffe0009811204` | `0xfffffe0009812bd4` | `15 → 15` | `1` | — |
| `0xfffffe0009811268` | `0xfffffe0009812c38` | `19 → 19` | `1` | `AppleT8110DART` |
| `0xfffffe00098112b4` | `0xfffffe0009812c84` | `27 → 27` | `1` | — |
| `0xfffffe0009811334` | `0xfffffe0009812d04` | `23 → 23` | `1` | — |
| `0xfffffe0009811390` | `0xfffffe0009812d60` | `23 → 23` | `1` | — |
| `0xfffffe00098113ec` | `0xfffffe0009812dbc` | `638 → 638` | `1` | `start`, `AppleT8110DART`, `(%s) %s::%s: Full state capture log option ignored -- requires l…`, `dart-id`, +8 more |
| `0xfffffe0009811de4` | `0xfffffe00098137b4` | `1034 → 1034` | `1` | `sids`, `bypass`, `bypass-address`, `pio-granularity`, +53 more |
| `0xfffffe0009812e0c` | `0xfffffe00098147dc` | `1446 → 1446` | `1` | `protection-granularity`, `vm-size`, `vm-base`, `vm-alignment`, +23 more |
| `0xfffffe00098144a4` | `0xfffffe0009815e74` | `152 → 152` | `1` | `dart-tunables-instance-%d`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009814778` | `0xfffffe0009816148` | `95 → 95` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00098148f4` | `0xfffffe00098162c4` | `599 → 599` | `1` | `dual-vc-llt-workaround-%d`, `filter-data-instance-%d`, `dapf-instance-%d`, `allow-dram-apf-slices-%d`, +7 more |
| `0xfffffe0009815250` | `0xfffffe0009816c20` | `128 → 128` | `1` | `clock-protection-slice-index`, `dart-ungang-shared-ps`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009815450` | `0xfffffe0009816e20` | `72 → 72` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009815584` | `0xfffffe0009816f54` | `25 → 25` | `1` | — |
| `0xfffffe0009815704` | `0xfffffe00098170d4` | `255 → 255` | `1` | `_prepareForPowerDown`, `AppleT8110DART`, `(%s) %s::%s: TLIMITs clamped. Client reset required!\n`, `/AppleT8110DART.h`, +4 more |
| `0xfffffe0009815b00` | `0xfffffe00098174d0` | `28 → 28` | `1` | — |
| `0xfffffe0009815b70` | `0xfffffe0009817540` | `53 → 53` | `1` | — |
| `0xfffffe0009815c44` | `0xfffffe0009817614` | `85 → 85` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009815fdc` | `0xfffffe00098179ac` | `74 → 74` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009816104` | `0xfffffe0009817ad4` | `168 → 168` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00098163a4` | `0xfffffe0009817d74` | `90 → 90` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000981650c` | `0xfffffe0009817edc` | `109 → 109` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `"%s: failed to create dynamic SID %u for mapper %p: 0x%x" @%s:%d` |
| `0xfffffe00098166c0` | `0xfffffe0009818090` | `140 → 140` | `1` | `AppleT8110DART.cpp`, `"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffe00098168f0` | `0xfffffe00098182c0` | `43 → 43` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `"%s: Unsupported DART version %x" @%s:%d` |
| `0xfffffe00098169b0` | `0xfffffe0009818380` | `35 → 35` | `1` | — |
| `0xfffffe0009816a3c` | `0xfffffe000981840c` | `31 → 31` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009816ab8` | `0xfffffe0009818488` | `154 → 154` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009816e34` | `0xfffffe0009818804` | `40 → 40` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009816ed4` | `0xfffffe00098188a4` | `144 → 144` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0009817178` | `0xfffffe0009818b48` | `177 → 177` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000981743c` | `0xfffffe0009818e0c` | `189 → 189` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `(%s) %s:%u: VERIFY failed`, +2 more |
| `0xfffffe0009817730` | `0xfffffe0009819100` | `110 → 110` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe00098178e8` | `0xfffffe00098192b8` | `65 → 65` | `1` | — |
| `0xfffffe0009817a08` | `0xfffffe00098193d8` | `75 → 75` | `1` | `%s-%d`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009817b34` | `0xfffffe0009819504` | `261 → 261` | `1` | `_interruptAction`, `AppleT8110DART`, `(%s) %s::%s: DART interrupt while dirty shutdown is in progress\…`, `(%s) %s::%s: Spurious DART/SMMU interrupt: interrupt index %d\n`, +2 more |
| `0xfffffe0009817f94` | `0xfffffe0009819964` | `64 → 64` | `1` | — |
| `0xfffffe0009818094` | `0xfffffe0009819a64` | `125 → 125` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009818288` | `0xfffffe0009819c58` | `216 → 216` | `1` | `AppleT8110DART.cpp`, `"%s (%p): Segment table changed: md %p page %#x segmentRefs[%#ll…`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffe00098185f0` | `0xfffffe0009819fc0` | `81 → 81` | `1` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009818734` | `0xfffffe000981a104` | `290 → 290` | `1` | `SMMU`, `DART`, ` after shutdown`, `_fatalExceptionPreGen2_2`, +26 more |
| `0xfffffe0009818bbc` | `0xfffffe000981a58c` | `336 → 336` | `1` | `write`, `read`, ` after shutdown`, ` when unavailable`, +15 more |
| `0xfffffe000981977c` | `0xfffffe000981b14c` | `250 → 250` | `1` | `read`, `write`, ` after shutdown`, ` when unavailable`, +11 more |
| `0xfffffe0009819c60` | `0xfffffe000981b630` | `498 → 498` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `unknown`, +1 more |
| `0xfffffe000981a428` | `0xfffffe000981bdf8` | `10 → 10` | `1` | — |
| `0xfffffe000981a450` | `0xfffffe000981be20` | `139 → 139` | `1` | — |
| `0xfffffe000981a67c` | `0xfffffe000981c04c` | `224 → 224` | `1` | — |
| `0xfffffe000981a9fc` | `0xfffffe000981c3cc` | `54 → 54` | `1` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000981aad4` | `0xfffffe000981c4a4` | `54 → 54` | `1` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000981abac` | `0xfffffe000981c57c` | `339 → 339` | `1` | `AppleT8110DART.cpp`, `no `, `"%s (%p): Secondary exception DART instance %u %sSID %d" @%s:%d`, `_secondaryException`, +9 more |
| `0xfffffe000981b0f8` | `0xfffffe000981cac8` | `117 → 117` | `1` | `_interruptHandlerPreGen2_2`, `AppleT8110DART`, `(%s) %s::%s: DART interrupt while disabled by the client\n` |
| `0xfffffe000981b2cc` | `0xfffffe000981cc9c` | `176 → 176` | `1` | `_handleInterrupt`, `AppleT8110DART`, `(%s) %s::%s: DART interrupt while disabled by the client\n` |
| `0xfffffe000981b598` | `0xfffffe000981cf68` | `47 → 47` | `1` | — |
| … | … | … | … | _21 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 81)</i></summary>

##### `0xfffffe00098155e8` → `0xfffffe0009816fb8` (71 → 71 instrs)
```diff
  0xfffffe0009815634: ldp x22, x21, [sp], #0x30
- 0xfffffe0009815638: autibsppc 0xfffffe00098155ec
+ 0xfffffe0009817008: autibsppc 0xfffffe0009816fbc
  0xfffffe00098156f4: ldp x22, x21, [sp], #0x30
- 0xfffffe00098156f8: retabsppc 0xfffffe00098155ec
+ 0xfffffe00098170c8: retabsppc 0xfffffe0009816fbc
```
##### `0xfffffe0009816d20` → `0xfffffe00098186f0` (69 → 69 instrs)
```diff
  0xfffffe0009816db4: ldp x22, x21, [sp], #0x30
- 0xfffffe0009816db8: retabsppc 0xfffffe0009816d24
+ 0xfffffe0009818788: retabsppc 0xfffffe00098186f4
  0xfffffe0009816e20: ldp x22, x21, [sp], #0x30
- 0xfffffe0009816e24: autibsppc 0xfffffe0009816d24
+ 0xfffffe00098187f4: autibsppc 0xfffffe00098186f4
```
##### `0xfffffe0009817f48` → `0xfffffe0009819918` (19 → 19 instrs)
```diff
  0xfffffe0009817f74: ldp x20, x19, [sp], #0x20
- 0xfffffe0009817f78: autibsppc 0xfffffe0009817f4c
+ 0xfffffe0009819948: autibsppc 0xfffffe000981991c
  0xfffffe0009817f88: ldp x20, x19, [sp], #0x20
- 0xfffffe0009817f8c: autibsppc 0xfffffe0009817f4c
+ 0xfffffe000981995c: autibsppc 0xfffffe000981991c
```
##### `0xfffffe00098190fc` → `0xfffffe000981aacc` (416 → 416 instrs — refs: 'SMMU', 'DART', ' after shutdown')
```diff
  0xfffffe000981941c: add sp, sp, #0xc0
- 0xfffffe0009819420: retabsppc 0xfffffe0009819100
+ 0xfffffe000981adf0: retabsppc 0xfffffe000981aad0
  0xfffffe0009819454: ldrsw x16, [x17, x16, lsl #2]
- 0xfffffe0009819458: adr x17, 0xfffffe0009819458
+ 0xfffffe000981ae28: adr x17, 0xfffffe000981ae28
```
##### `0xfffffe000981b710` → `0xfffffe000981d0e0` (44 → 44 instrs)
```diff
  0xfffffe000981b7a4: ldp x20, x19, [sp], #0x20
- 0xfffffe000981b7a8: retabsppc 0xfffffe000981b714
+ 0xfffffe000981d178: retabsppc 0xfffffe000981d0e4
  0xfffffe000981b7b4: ldp x20, x19, [sp], #0x20
- 0xfffffe000981b7b8: autibsppc 0xfffffe000981b714
+ 0xfffffe000981d188: autibsppc 0xfffffe000981d0e4
```
##### `0xfffffe0009811130` → `0xfffffe0009812b00` (19 → 19 instrs — refs: 'AppleT8110DART')
```diff
  0xfffffe0009811174: ldp x29, x30, [sp], #0x10
- 0xfffffe0009811178: retabsppc 0xfffffe0009811134
+ 0xfffffe0009812b48: retabsppc 0xfffffe0009812b04
```
##### `0xfffffe0009811184` → `0xfffffe0009812b54` (14 → 14 instrs)
```diff
  0xfffffe00098111b4: ldp x29, x30, [sp], #0x10
- 0xfffffe00098111b8: retabsppc 0xfffffe0009811188
+ 0xfffffe0009812b88: retabsppc 0xfffffe0009812b58
```
##### `0xfffffe00098111bc` → `0xfffffe0009812b8c` (14 → 14 instrs)
```diff
  0xfffffe00098111ec: ldp x29, x30, [sp], #0x10
- 0xfffffe00098111f0: retabsppc 0xfffffe00098111c0
+ 0xfffffe0009812bc0: retabsppc 0xfffffe0009812b90
```
##### `0xfffffe0009811204` → `0xfffffe0009812bd4` (15 → 15 instrs)
```diff
  0xfffffe0009811234: ldp x20, x19, [sp], #0x20
- 0xfffffe0009811238: autibsppc 0xfffffe0009811208
+ 0xfffffe0009812c08: autibsppc 0xfffffe0009812bd8
```
##### `0xfffffe0009811268` → `0xfffffe0009812c38` (19 → 19 instrs — refs: 'AppleT8110DART')
```diff
  0xfffffe00098112ac: ldp x29, x30, [sp], #0x10
- 0xfffffe00098112b0: retabsppc 0xfffffe000981126c
+ 0xfffffe0009812c80: retabsppc 0xfffffe0009812c3c
```
##### `0xfffffe00098112b4` → `0xfffffe0009812c84` (27 → 27 instrs)
```diff
  0xfffffe0009811318: ldp x20, x19, [sp], #0x20
- 0xfffffe000981131c: retabsppc 0xfffffe00098112b8
+ 0xfffffe0009812cec: retabsppc 0xfffffe0009812c88
```
##### `0xfffffe0009811334` → `0xfffffe0009812d04` (23 → 23 instrs)
```diff
  0xfffffe0009811388: ldp x20, x19, [sp], #0x20
- 0xfffffe000981138c: retabsppc 0xfffffe0009811338
+ 0xfffffe0009812d5c: retabsppc 0xfffffe0009812d08
```
##### `0xfffffe0009811390` → `0xfffffe0009812d60` (23 → 23 instrs)
```diff
  0xfffffe00098113e4: ldp x20, x19, [sp], #0x20
- 0xfffffe00098113e8: retabsppc 0xfffffe0009811394
+ 0xfffffe0009812db8: retabsppc 0xfffffe0009812d64
```
##### `0xfffffe00098113ec` → `0xfffffe0009812dbc` (638 → 638 instrs — refs: 'start', 'AppleT8110DART', '(%s) %s::%s: Full state capture log option ignored -- requir')
```diff
  0xfffffe0009811cfc: ldp x28, x27, [sp], #0x60
- 0xfffffe0009811d00: retabsppc 0xfffffe00098113f0
+ 0xfffffe00098136d0: retabsppc 0xfffffe0009812dc0
```
##### `0xfffffe0009811de4` → `0xfffffe00098137b4` (1034 → 1034 instrs — refs: 'sids', 'bypass', 'bypass-address')
```diff
  0xfffffe0009812ce4: add sp, sp, #0x60
- 0xfffffe0009812ce8: retabsppc 0xfffffe0009811de8
+ 0xfffffe00098146b8: retabsppc 0xfffffe00098137b8
```
##### `0xfffffe0009812e0c` → `0xfffffe00098147dc` (1446 → 1446 instrs — refs: 'protection-granularity', 'vm-size', 'vm-base')
```diff
  0xfffffe000981415c: add sp, sp, #0x150
- 0xfffffe0009814160: retabsppc 0xfffffe0009812e10
+ 0xfffffe0009815b30: retabsppc 0xfffffe00098147e0
```
##### `0xfffffe00098144a4` → `0xfffffe0009815e74` (152 → 152 instrs — refs: 'dart-tunables-instance-%d', '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe00098146bc: add sp, sp, #0x90
- 0xfffffe00098146c0: retabsppc 0xfffffe00098144a8
+ 0xfffffe0009816090: retabsppc 0xfffffe0009815e78
```
##### `0xfffffe0009814778` → `0xfffffe0009816148` (95 → 95 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe00098148b0: add sp, sp, #0x60
- 0xfffffe00098148b4: retabsppc 0xfffffe000981477c
+ 0xfffffe0009816284: retabsppc 0xfffffe000981614c
```
##### `0xfffffe00098148f4` → `0xfffffe00098162c4` (599 → 599 instrs — refs: 'dual-vc-llt-workaround-%d', 'filter-data-instance-%d', 'dapf-instance-%d')
```diff
  0xfffffe00098150bc: ldp x28, x27, [sp], #0x60
- 0xfffffe00098150c0: retabsppc 0xfffffe00098148f8
+ 0xfffffe0009816a90: retabsppc 0xfffffe00098162c8
```
##### `0xfffffe0009815250` → `0xfffffe0009816c20` (128 → 128 instrs — refs: 'clock-protection-slice-index', 'dart-ungang-shared-ps', '/AppleT8110DART.cpp')
```diff
  0xfffffe0009815410: add sp, sp, #0x50
- 0xfffffe0009815414: retabsppc 0xfffffe0009815254
+ 0xfffffe0009816de4: retabsppc 0xfffffe0009816c24
```
##### `0xfffffe0009815450` → `0xfffffe0009816e20` (72 → 72 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000981552c: add sp, sp, #0x50
- 0xfffffe0009815530: retabsppc 0xfffffe0009815454
+ 0xfffffe0009816f00: retabsppc 0xfffffe0009816e24
```
##### `0xfffffe0009815584` → `0xfffffe0009816f54` (25 → 25 instrs)
```diff
  0xfffffe00098155dc: ldp x22, x21, [sp], #0x30
- 0xfffffe00098155e0: autibsppc 0xfffffe0009815584
+ 0xfffffe0009816fb0: autibsppc 0xfffffe0009816f54
```
##### `0xfffffe0009815704` → `0xfffffe00098170d4` (255 → 255 instrs — refs: '_prepareForPowerDown', 'AppleT8110DART', '(%s) %s::%s: TLIMITs clamped. Client reset required!\n')
```diff
  0xfffffe0009815a48: add sp, sp, #0xb0
- 0xfffffe0009815a4c: retabsppc 0xfffffe0009815708
+ 0xfffffe000981741c: retabsppc 0xfffffe00098170d8
```
##### `0xfffffe0009815b00` → `0xfffffe00098174d0` (28 → 28 instrs)
```diff
  0xfffffe0009815b68: ldp x22, x21, [sp], #0x30
- 0xfffffe0009815b6c: retabsppc 0xfffffe0009815b04
+ 0xfffffe000981753c: retabsppc 0xfffffe00098174d4
```
##### `0xfffffe0009815b70` → `0xfffffe0009817540` (53 → 53 instrs)
```diff
  0xfffffe0009815c3c: ldp x20, x19, [sp], #0x20
- 0xfffffe0009815c40: retabsppc 0xfffffe0009815b74
+ 0xfffffe0009817610: retabsppc 0xfffffe0009817544
```
##### `0xfffffe0009815c44` → `0xfffffe0009817614` (85 → 85 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009815d60: add sp, sp, #0x50
- 0xfffffe0009815d64: retabsppc 0xfffffe0009815c48
+ 0xfffffe0009817734: retabsppc 0xfffffe0009817618
```
##### `0xfffffe0009815fdc` → `0xfffffe00098179ac` (74 → 74 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe00098160b4: add sp, sp, #0x60
- 0xfffffe00098160b8: retabsppc 0xfffffe0009815fe0
+ 0xfffffe0009817a88: retabsppc 0xfffffe00098179b0
```
##### `0xfffffe0009816104` → `0xfffffe0009817ad4` (168 → 168 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009816360: add sp, sp, #0x60
- 0xfffffe0009816364: retabsppc 0xfffffe0009816108
+ 0xfffffe0009817d34: retabsppc 0xfffffe0009817ad8
```
##### `0xfffffe00098163a4` → `0xfffffe0009817d74` (90 → 90 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe00098164d4: add sp, sp, #0x50
- 0xfffffe00098164d8: retabsppc 0xfffffe00098163a8
+ 0xfffffe0009817ea8: retabsppc 0xfffffe0009817d78
```
##### `0xfffffe000981650c` → `0xfffffe0009817edc` (109 → 109 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffe0009816648: add sp, sp, #0x60
- 0xfffffe000981664c: retabsppc 0xfffffe0009816510
+ 0xfffffe000981801c: retabsppc 0xfffffe0009817ee0
```
##### `0xfffffe00098166c0` → `0xfffffe0009818090` (140 → 140 instrs — refs: 'AppleT8110DART.cpp', '"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d', '/AppleT8110DART.cpp')
```diff
  0xfffffe0009816890: add sp, sp, #0x60
- 0xfffffe0009816894: retabsppc 0xfffffe00098166c4
+ 0xfffffe0009818264: retabsppc 0xfffffe0009818094
```
##### `0xfffffe00098168f0` → `0xfffffe00098182c0` (43 → 43 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffe000981694c: add sp, sp, #0x30
- 0xfffffe0009816950: retabsppc 0xfffffe00098168f4
+ 0xfffffe0009818320: retabsppc 0xfffffe00098182c4
```
##### `0xfffffe00098169b0` → `0xfffffe0009818380` (35 → 35 instrs)
```diff
  0xfffffe0009816a34: ldp x20, x19, [sp], #0x20
- 0xfffffe0009816a38: retabsppc 0xfffffe00098169b4
+ 0xfffffe0009818408: retabsppc 0xfffffe0009818384
```
##### `0xfffffe0009816a3c` → `0xfffffe000981840c` (31 → 31 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009816a8c: add sp, sp, #0x40
- 0xfffffe0009816a90: retabsppc 0xfffffe0009816a40
+ 0xfffffe0009818460: retabsppc 0xfffffe0009818410
```
##### `0xfffffe0009816ab8` → `0xfffffe0009818488` (154 → 154 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009816ce8: add sp, sp, #0x50
- 0xfffffe0009816cec: retabsppc 0xfffffe0009816abc
+ 0xfffffe00098186bc: retabsppc 0xfffffe000981848c
```
##### `0xfffffe0009816e34` → `0xfffffe0009818804` (40 → 40 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009816e9c: add sp, sp, #0x40
- 0xfffffe0009816ea0: autibsppc 0xfffffe0009816e38
+ 0xfffffe0009818870: autibsppc 0xfffffe0009818808
```
##### `0xfffffe0009816ed4` → `0xfffffe00098188a4` (144 → 144 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0009817090: add sp, sp, #0x90
- 0xfffffe0009817094: retabsppc 0xfffffe0009816ed8
+ 0xfffffe0009818a64: retabsppc 0xfffffe00098188a8
```
##### `0xfffffe0009817178` → `0xfffffe0009818b48` (177 → 177 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0009817394: add sp, sp, #0xa0
- 0xfffffe0009817398: retabsppc 0xfffffe000981717c
+ 0xfffffe0009818d68: retabsppc 0xfffffe0009818b4c
```
##### `0xfffffe000981743c` → `0xfffffe0009818e0c` (189 → 189 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffe0009817630: add sp, sp, #0xd0
- 0xfffffe0009817634: retabsppc 0xfffffe0009817440
+ 0xfffffe0009819004: retabsppc 0xfffffe0009818e10
```
##### `0xfffffe0009817730` → `0xfffffe0009819100` (110 → 110 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0009817870: add sp, sp, #0x60
- 0xfffffe0009817874: retabsppc 0xfffffe0009817734
+ 0xfffffe0009819244: retabsppc 0xfffffe0009819104
```
</details>

## `com.apple.driver.AudioSharedDARTMapperProxy` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe0007dd0c00` → `0xfffffe0007dd16d0`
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
| `0xfffffe000aa7efb0` | `0xfffffe000aa82170` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000aa7f004` | `0xfffffe000aa821c4` | `15 → 15` | `1` | — |
| `0xfffffe000aa7f040` | `0xfffffe000aa82200` | `15 → 15` | `1` | — |
| `0xfffffe000aa7f07c` | `0xfffffe000aa8223c` | `38 → 38` | `1` | — |
| `0xfffffe000aa7f114` | `0xfffffe000aa822d4` | `38 → 38` | `1` | — |
| `0xfffffe000aa7f1ac` | `0xfffffe000aa8236c` | `15 → 15` | `1` | — |
| `0xfffffe000aa7f210` | `0xfffffe000aa823d0` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000aa7f25c` | `0xfffffe000aa8241c` | `28 → 28` | `1` | — |
| `0xfffffe000aa7f2e0` | `0xfffffe000aa824a0` | `24 → 24` | `1` | — |
| `0xfffffe000aa7f340` | `0xfffffe000aa82500` | `24 → 24` | `1` | — |
| `0xfffffe000aa7f3a0` | `0xfffffe000aa82560` | `156 → 156` | `1` | — |
| `0xfffffe000aa7f610` | `0xfffffe000aa827d0` | `56 → 56` | `1` | — |
| `0xfffffe000aa7f6f0` | `0xfffffe000aa828b0` | `106 → 106` | `1` | — |
| `0xfffffe000aa7f898` | `0xfffffe000aa82a58` | `21 → 21` | `1` | — |
| `0xfffffe000aa7f910` | `0xfffffe000aa82ad0` | `21 → 21` | `1` | — |
| `0xfffffe000aa7f964` | `0xfffffe000aa82b24` | `18 → 18` | `1` | — |
| `0xfffffe000aa7f9ac` | `0xfffffe000aa82b6c` | `15 → 15` | `1` | — |
| `0xfffffe000aa7f9f0` | `0xfffffe000aa82bb0` | `21 → 21` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000aa7fa54` | `0xfffffe000aa82c14` | `7 → 7` | `1` | `/Library/Caches/com.apple.xbs/C80A3354-E76F-4683-ACEB-2870843A3E…`, `/Library/Caches/com.apple.xbs/3EC75FF0-2A04-4C80-98B5-2476C83B4F…` |
| `0xfffffe000aa7faa0` | `0xfffffe000aa82c60` | `51 → 51` | `1` | — |
| `0xfffffe000aa7fb6c` | `0xfffffe000aa82d2c` | `65 → 65` | `1` | — |
| `0xfffffe000aa8005c` | `0xfffffe000aa8321c` | `230 → 230` | `1` | — |
| `0xfffffe000aa80768` | `0xfffffe000aa83928` | `210 → 210` | `1` | — |
| `0xfffffe000aa80ab0` | `0xfffffe000aa83c70` | `210 → 210` | `1` | — |
| `0xfffffe000aa80df8` | `0xfffffe000aa83fb8` | `22 → 22` | `1` | — |
| `0xfffffe000aa80e50` | `0xfffffe000aa84010` | `29 → 29` | `1` | — |
| `0xfffffe000aa80ee0` | `0xfffffe000aa840a0` | `11 → 11` | `1` | — |
| `0xfffffe000aa80f0c` | `0xfffffe000aa840cc` | `47 → 47` | `1` | — |
| `0xfffffe000aa80fc8` | `0xfffffe000aa84188` | `407 → 407` | `1` | — |
| `0xfffffe000aa81624` | `0xfffffe000aa847e4` | `174 → 174` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa818dc` | `0xfffffe000aa84a9c` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa81b6c` | `0xfffffe000aa84d2c` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa81e08` | `0xfffffe000aa84fc8` | `139 → 139` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa82034` | `0xfffffe000aa851f4` | `152 → 152` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000aa823a0` | `0xfffffe000aa85560` | `151 → 151` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa825fc` | `0xfffffe000aa857bc` | `170 → 170` | `1` | — |
| `0xfffffe000aa828b0` | `0xfffffe000aa85a70` | `95 → 95` | `1` | — |
| `0xfffffe000aa82a2c` | `0xfffffe000aa85bec` | `115 → 115` | `1` | — |
| `0xfffffe000aa82c04` | `0xfffffe000aa85dc4` | `93 → 93` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa82d78` | `0xfffffe000aa85f38` | `102 → 102` | `1` | — |
| `0xfffffe000aa82f10` | `0xfffffe000aa860d0` | `57 → 57` | `1` | — |
| `0xfffffe000aa82ff4` | `0xfffffe000aa861b4` | `285 → 285` | `1` | — |
| `0xfffffe000aa83468` | `0xfffffe000aa86628` | `145 → 145` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa836ac` | `0xfffffe000aa8686c` | `90 → 90` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000aa83820` | `0xfffffe000aa869e0` | `142 → 142` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa83a58` | `0xfffffe000aa86c18` | `89 → 89` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000aa83bc8` | `0xfffffe000aa86d88` | `64 → 64` | `1` | — |
| `0xfffffe000aa83cc8` | `0xfffffe000aa86e88` | `89 → 89` | `1` | — |
| `0xfffffe000aa83e2c` | `0xfffffe000aa86fec` | `102 → 102` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa83fc4` | `0xfffffe000aa87184` | `101 → 101` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000aa84158` | `0xfffffe000aa87318` | `81 → 81` | `1` | — |
| `0xfffffe000aa84388` | `0xfffffe000aa87548` | `26 → 26` | `1` | `started` |
| `0xfffffe000aa843f0` | `0xfffffe000aa875b0` | `24 → 24` | `1` | `ret = ret == 0 ` |
| `0xfffffe000aa84450` | `0xfffffe000aa87610` | `25 → 25` | `1` | `ret = ret == 0 ` |
| `0xfffffe000aa844b4` | `0xfffffe000aa87674` | `26 → 26` | `1` | `!((mExclaveCommsEndpoint) == nullptr)` |
| `0xfffffe000aa8451c` | `0xfffffe000aa876dc` | `26 → 26` | `1` | `!((mWorkLoop) == nullptr)` |
| `0xfffffe000aa84584` | `0xfffffe000aa87744` | `26 → 26` | `1` | `!((provider) == nullptr)` |
| `0xfffffe000aa845ec` | `0xfffffe000aa877ac` | `26 → 26` | `1` | `ret = ret == 0 ` |
| `0xfffffe000aa84654` | `0xfffffe000aa87814` | `26 → 26` | `1` | `ret = ret == 0 ` |

<details>
<summary><i>View normalized instruction diffs (top 40 of 59)</i></summary>

##### `0xfffffe000aa7efb0` → `0xfffffe000aa82170` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000aa7eff4: ldp x29, x30, [sp], #0x10
- 0xfffffe000aa7eff8: retabsppc 0xfffffe000aa7efb4
+ 0xfffffe000aa821b8: retabsppc 0xfffffe000aa82174
```
##### `0xfffffe000aa7f004` → `0xfffffe000aa821c4` (15 → 15 instrs)
```diff
  0xfffffe000aa7f038: ldp x29, x30, [sp], #0x10
- 0xfffffe000aa7f03c: retabsppc 0xfffffe000aa7f008
+ 0xfffffe000aa821fc: retabsppc 0xfffffe000aa821c8
```
##### `0xfffffe000aa7f040` → `0xfffffe000aa82200` (15 → 15 instrs)
```diff
  0xfffffe000aa7f074: ldp x29, x30, [sp], #0x10
- 0xfffffe000aa7f078: retabsppc 0xfffffe000aa7f044
+ 0xfffffe000aa82238: retabsppc 0xfffffe000aa82204
```
##### `0xfffffe000aa7f07c` → `0xfffffe000aa8223c` (38 → 38 instrs)
```diff
  0xfffffe000aa7f108: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa7f10c: autibsppc 0xfffffe000aa7f080
+ 0xfffffe000aa822cc: autibsppc 0xfffffe000aa82240
```
##### `0xfffffe000aa7f114` → `0xfffffe000aa822d4` (38 → 38 instrs)
```diff
  0xfffffe000aa7f1a0: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa7f1a4: autibsppc 0xfffffe000aa7f118
+ 0xfffffe000aa82364: autibsppc 0xfffffe000aa822d8
```
##### `0xfffffe000aa7f1ac` → `0xfffffe000aa8236c` (15 → 15 instrs)
```diff
  0xfffffe000aa7f1dc: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa7f1e0: autibsppc 0xfffffe000aa7f1b0
+ 0xfffffe000aa823a0: autibsppc 0xfffffe000aa82370
```
##### `0xfffffe000aa7f210` → `0xfffffe000aa823d0` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000aa7f254: ldp x29, x30, [sp], #0x10
- 0xfffffe000aa7f258: retabsppc 0xfffffe000aa7f214
+ 0xfffffe000aa82418: retabsppc 0xfffffe000aa823d4
```
##### `0xfffffe000aa7f25c` → `0xfffffe000aa8241c` (28 → 28 instrs)
```diff
  0xfffffe000aa7f2c4: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa7f2c8: retabsppc 0xfffffe000aa7f260
+ 0xfffffe000aa82488: retabsppc 0xfffffe000aa82420
```
##### `0xfffffe000aa7f2e0` → `0xfffffe000aa824a0` (24 → 24 instrs)
```diff
  0xfffffe000aa7f338: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa7f33c: retabsppc 0xfffffe000aa7f2e4
+ 0xfffffe000aa824fc: retabsppc 0xfffffe000aa824a4
```
##### `0xfffffe000aa7f340` → `0xfffffe000aa82500` (24 → 24 instrs)
```diff
  0xfffffe000aa7f398: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa7f39c: retabsppc 0xfffffe000aa7f344
+ 0xfffffe000aa8255c: retabsppc 0xfffffe000aa82504
```
##### `0xfffffe000aa7f3a0` → `0xfffffe000aa82560` (156 → 156 instrs)
```diff
  0xfffffe000aa7f608: add sp, sp, #0x40
- 0xfffffe000aa7f60c: retabsppc 0xfffffe000aa7f3a4
+ 0xfffffe000aa827cc: retabsppc 0xfffffe000aa82564
```
##### `0xfffffe000aa7f610` → `0xfffffe000aa827d0` (56 → 56 instrs)
```diff
  0xfffffe000aa7f6e8: add sp, sp, #0xa0
- 0xfffffe000aa7f6ec: retabsppc 0xfffffe000aa7f614
+ 0xfffffe000aa828ac: retabsppc 0xfffffe000aa827d4
```
##### `0xfffffe000aa7f6f0` → `0xfffffe000aa828b0` (106 → 106 instrs)
```diff
  0xfffffe000aa7f868: add sp, sp, #0x70
- 0xfffffe000aa7f86c: retabsppc 0xfffffe000aa7f6f4
+ 0xfffffe000aa82a2c: retabsppc 0xfffffe000aa828b4
```
##### `0xfffffe000aa7f898` → `0xfffffe000aa82a58` (21 → 21 instrs)
```diff
  0xfffffe000aa7f8e4: add sp, sp, #0x30
- 0xfffffe000aa7f8e8: retabsppc 0xfffffe000aa7f89c
+ 0xfffffe000aa82aa8: retabsppc 0xfffffe000aa82a5c
```
##### `0xfffffe000aa7f910` → `0xfffffe000aa82ad0` (21 → 21 instrs)
```diff
  0xfffffe000aa7f95c: add sp, sp, #0x30
- 0xfffffe000aa7f960: retabsppc 0xfffffe000aa7f914
+ 0xfffffe000aa82b20: retabsppc 0xfffffe000aa82ad4
```
##### `0xfffffe000aa7f964` → `0xfffffe000aa82b24` (18 → 18 instrs)
```diff
  0xfffffe000aa7f9a0: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa7f9a4: autibsppc 0xfffffe000aa7f968
+ 0xfffffe000aa82b64: autibsppc 0xfffffe000aa82b28
```
##### `0xfffffe000aa7f9ac` → `0xfffffe000aa82b6c` (15 → 15 instrs)
```diff
  0xfffffe000aa7f9dc: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa7f9e0: autibsppc 0xfffffe000aa7f9b0
+ 0xfffffe000aa82ba0: autibsppc 0xfffffe000aa82b70
```
##### `0xfffffe000aa7f9f0` → `0xfffffe000aa82bb0` (21 → 21 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000aa7fa3c: ldp x29, x30, [sp], #0x10
- 0xfffffe000aa7fa40: retabsppc 0xfffffe000aa7f9f4
+ 0xfffffe000aa82c00: retabsppc 0xfffffe000aa82bb4
```
##### `0xfffffe000aa7fa54` → `0xfffffe000aa82c14` (7 → 7 instrs — refs: '/Library/Caches/com.apple.xbs/C80A3354-E76F-4683-ACEB-287084', '/Library/Caches/com.apple.xbs/3EC75FF0-2A04-4C80-98B5-2476C8')
```diff
  0xfffffe000aa7fa58: adrp x8, 0xfffffe0007dd1000
- 0xfffffe000aa7fa5c: add x8, x8, #0x2fa
+ 0xfffffe000aa82c1c: add x8, x8, #0xdca
```
##### `0xfffffe000aa7faa0` → `0xfffffe000aa82c60` (51 → 51 instrs)
```diff
  0xfffffe000aa7fb60: add sp, sp, #0xf0
- 0xfffffe000aa7fb64: retabsppc 0xfffffe000aa7faa4
+ 0xfffffe000aa82d24: retabsppc 0xfffffe000aa82c64
```
##### `0xfffffe000aa7fb6c` → `0xfffffe000aa82d2c` (65 → 65 instrs)
```diff
  0xfffffe000aa7fc64: add sp, sp, #0x110
- 0xfffffe000aa7fc68: retabsppc 0xfffffe000aa7fb70
+ 0xfffffe000aa82e28: retabsppc 0xfffffe000aa82d30
```
##### `0xfffffe000aa8005c` → `0xfffffe000aa8321c` (230 → 230 instrs)
```diff
  0xfffffe000aa803e4: add sp, sp, #0x150
- 0xfffffe000aa803e8: retabsppc 0xfffffe000aa80060
+ 0xfffffe000aa835a8: retabsppc 0xfffffe000aa83220
```
##### `0xfffffe000aa80768` → `0xfffffe000aa83928` (210 → 210 instrs)
```diff
  0xfffffe000aa80aa0: add sp, sp, #0x130
- 0xfffffe000aa80aa4: retabsppc 0xfffffe000aa8076c
+ 0xfffffe000aa83c64: retabsppc 0xfffffe000aa8392c
```
##### `0xfffffe000aa80ab0` → `0xfffffe000aa83c70` (210 → 210 instrs)
```diff
  0xfffffe000aa80de8: add sp, sp, #0x130
- 0xfffffe000aa80dec: retabsppc 0xfffffe000aa80ab4
+ 0xfffffe000aa83fac: retabsppc 0xfffffe000aa83c74
```
##### `0xfffffe000aa80df8` → `0xfffffe000aa83fb8` (22 → 22 instrs)
```diff
  0xfffffe000aa80e48: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa80e4c: retabsppc 0xfffffe000aa80dfc
+ 0xfffffe000aa8400c: retabsppc 0xfffffe000aa83fbc
```
##### `0xfffffe000aa80e50` → `0xfffffe000aa84010` (29 → 29 instrs)
```diff
  0xfffffe000aa80ebc: ldp x22, x21, [sp], #0x30
- 0xfffffe000aa80ec0: retabsppc 0xfffffe000aa80e54
+ 0xfffffe000aa84080: retabsppc 0xfffffe000aa84014
```
##### `0xfffffe000aa80ee0` → `0xfffffe000aa840a0` (11 → 11 instrs)
```diff
  0xfffffe000aa80f04: add sp, sp, #0x20
- 0xfffffe000aa80f08: retabsppc 0xfffffe000aa80ee4
+ 0xfffffe000aa840c8: retabsppc 0xfffffe000aa840a4
```
##### `0xfffffe000aa80f0c` → `0xfffffe000aa840cc` (47 → 47 instrs)
```diff
  0xfffffe000aa80fc0: add sp, sp, #0x60
- 0xfffffe000aa80fc4: retabsppc 0xfffffe000aa80f10
+ 0xfffffe000aa84184: retabsppc 0xfffffe000aa840d0
```
##### `0xfffffe000aa80fc8` → `0xfffffe000aa84188` (407 → 407 instrs)
```diff
  0xfffffe000aa815f0: add sp, sp, #0xf0
- 0xfffffe000aa815f4: retabsppc 0xfffffe000aa80fcc
+ 0xfffffe000aa847b4: retabsppc 0xfffffe000aa8418c
```
##### `0xfffffe000aa81624` → `0xfffffe000aa847e4` (174 → 174 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aa818b0: add sp, sp, #0x60
- 0xfffffe000aa818b4: retabsppc 0xfffffe000aa81628
+ 0xfffffe000aa84a74: retabsppc 0xfffffe000aa847e8
```
##### `0xfffffe000aa818dc` → `0xfffffe000aa84a9c` (164 → 164 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aa81b40: add sp, sp, #0x60
- 0xfffffe000aa81b44: retabsppc 0xfffffe000aa818e0
+ 0xfffffe000aa84d04: retabsppc 0xfffffe000aa84aa0
```
##### `0xfffffe000aa81b6c` → `0xfffffe000aa84d2c` (164 → 164 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aa81dd0: add sp, sp, #0x60
- 0xfffffe000aa81dd4: retabsppc 0xfffffe000aa81b70
+ 0xfffffe000aa84f94: retabsppc 0xfffffe000aa84d30
```
##### `0xfffffe000aa81e08` → `0xfffffe000aa84fc8` (139 → 139 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aa81fc8: add sp, sp, #0x120
- 0xfffffe000aa81fcc: retabsppc 0xfffffe000aa81e0c
+ 0xfffffe000aa8518c: retabsppc 0xfffffe000aa84fcc
```
##### `0xfffffe000aa82034` → `0xfffffe000aa851f4` (152 → 152 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffe000aa82250: add sp, sp, #0x130
- 0xfffffe000aa82254: retabsppc 0xfffffe000aa82038
+ 0xfffffe000aa85414: retabsppc 0xfffffe000aa851f8
```
##### `0xfffffe000aa823a0` → `0xfffffe000aa85560` (151 → 151 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aa825c0: add sp, sp, #0x120
- 0xfffffe000aa825c4: retabsppc 0xfffffe000aa823a4
+ 0xfffffe000aa85784: retabsppc 0xfffffe000aa85564
```
##### `0xfffffe000aa825fc` → `0xfffffe000aa857bc` (170 → 170 instrs)
```diff
  0xfffffe000aa82880: add sp, sp, #0x140
- 0xfffffe000aa82884: retabsppc 0xfffffe000aa82600
+ 0xfffffe000aa85a44: retabsppc 0xfffffe000aa857c0
```
##### `0xfffffe000aa828b0` → `0xfffffe000aa85a70` (95 → 95 instrs)
```diff
  0xfffffe000aa82a18: add sp, sp, #0xf0
- 0xfffffe000aa82a1c: retabsppc 0xfffffe000aa828b4
+ 0xfffffe000aa85bdc: retabsppc 0xfffffe000aa85a74
```
##### `0xfffffe000aa82a2c` → `0xfffffe000aa85bec` (115 → 115 instrs)
```diff
  0xfffffe000aa82bec: add sp, sp, #0x160
- 0xfffffe000aa82bf0: retabsppc 0xfffffe000aa82a30
+ 0xfffffe000aa85db0: retabsppc 0xfffffe000aa85bf0
```
##### `0xfffffe000aa82c04` → `0xfffffe000aa85dc4` (93 → 93 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aa82d4c: add sp, sp, #0x120
- 0xfffffe000aa82d50: retabsppc 0xfffffe000aa82c08
+ 0xfffffe000aa85f10: retabsppc 0xfffffe000aa85dc8
```
##### `0xfffffe000aa82d78` → `0xfffffe000aa85f38` (102 → 102 instrs)
```diff
  0xfffffe000aa82efc: add sp, sp, #0x110
- 0xfffffe000aa82f00: retabsppc 0xfffffe000aa82d7c
+ 0xfffffe000aa860c0: retabsppc 0xfffffe000aa85f3c
```
</details>

## `com.apple.driver.IODARTFamily` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe00079f15f0` → `0xfffffe00079f24a0`
- **Semantic Strings**: `227` → `227` (+0 / -0)

### Section Deltas

| Section | Old Size | New Size | Delta |
| :--- | ---: | ---: | ---: |
| `__TEXT.__cstring` | `0x1efb` (7931) | `0x1efb` (7931) | `0` |
| `__TEXT.__const` | `0x20` (32) | `0x20` (32) | `0` |
| `__TEXT_EXEC.__text` | `0x1380c` (79884) | `0x13818` (79896) | `+12` |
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

- **Functions**: `398` → `398` (`identical=175`, `changed=222`, `added=1`, `removed=1`)

#### Changed Functions

| Old VA | New VA | Instrs (Old → New) | Changed Ops | Referenced Strings |
| :--- | :--- | :---: | ---: | :--- |
| `0xfffffe000a176edc` | `0xfffffe000a17b05c` | `116 → 119` | `15` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a170950` | `0xfffffe000a174ad0` | `280 → 280` | `7` | — |
| `0xfffffe000a177a8c` | `0xfffffe000a17bc18` | `429 → 429` | `7` | `_iovmAllocDMACommand`, `IODARTMapper`, `(%s) %s::%s: Zero-length IODC %p at offset 0x%llx\n`, `(%s) %s::%s: VM Space not found for remap %#x\n`, +3 more |
| `0xfffffe000a178d54` | `0xfffffe000a17cee0` | `189 → 189` | `7` | `_addBatchSegment`, `IODARTMapper`, `(%s) %s::%s: Failed to increase batch segment allocation, max se…`, `/IODARTMapper.cpp`, +2 more |
| `0xfffffe000a179618` | `0xfffffe000a17d7a4` | `191 → 191` | `7` | `_iovmFreeDMACommand`, `IODARTMapper`, `(%s) %s::%s: _iomdCacheReclaimImmediate() failed!\n`, `/IODARTMapper.cpp`, +2 more |
| `0xfffffe000a179fb8` | `0xfffffe000a17e144` | `237 → 237` | `7` | `iommu-parent`, `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed`, +2 more |
| `0xfffffe000a176a08` | `0xfffffe000a17ab88` | `186 → 186` | `6` | `_iovmFree`, `IODARTMapper`, `(%s) %s::%s: mapper has no allocations\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a17b658` | `0xfffffe000a17f7e4` | `375 → 375` | `6` | `callPlatformFunction`, `IODARTMapper`, `(%s) %s::%s: passed object %p is not IODARTVMAllocator\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a1774a8` | `0xfffffe000a17b634` | `377 → 377` | `5` | `iovmMapMemory`, `IODARTMapper`, `(%s) %s::%s: Rejecting map request iodc=%p, iomd=%p, seglength=0…`, `(%s) %s::%s: Map request failed (0x%08x) iodc=%p, iomd=%p, lengt…`, +2 more |
| `0xfffffe000a174110` | `0xfffffe000a178290` | `171 → 171` | `4` | `IODARTMapper.cpp`, `"%s: Mapper not registered: 0x%08x" @%s:%d`, `iommu-dart-translation`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a179048` | `0xfffffe000a17d1d4` | `141 → 141` | `4` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a1792e4` | `0xfffffe000a17d470` | `205 → 205` | `4` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a177358` | `0xfffffe000a17b4e4` | `78 → 78` | `3` | `_iomdCacheReclaimStop`, `IODARTMapper`, `(%s) %s::%s: result=%d,_reclaimScheduled=%d\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a178140` | `0xfffffe000a17c2cc` | `328 → 328` | `3` | `_iovmAlloc`, `IODARTMapper`, `(%s) %s::%s: allocation request for inactive DART: %d pages IODC…`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a178680` | `0xfffffe000a17c80c` | `437 → 437` | `3` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a179914` | `0xfffffe000a17daa0` | `112 → 112` | `3` | `_iovmFree`, `IODARTMapper`, `(%s) %s::%s: free request at 0x%08x has different number of clie…`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a179b5c` | `0xfffffe000a17dce8` | `72 → 72` | `3` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a17af28` | `0xfffffe000a17f0b4` | `89 → 89` | `3` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a17bc34` | `0xfffffe000a17fdc0` | `822 → 822` | `3` | `iommu-parent`, `NewIODARTMapper`, `IODARTMapper`, `(%s) %s::%s: %s: device %p already has an iommu-parent %p\n`, +19 more |
| `0xfffffe000a1717f0` | `0xfffffe000a175970` | `30 → 30` | `2` | — |
| `0xfffffe000a174d00` | `0xfffffe000a178e80` | `123 → 123` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed`, `_findVMSpace`, `IODARTMapper`, +3 more |
| `0xfffffe000a176820` | `0xfffffe000a17a9a0` | `95 → 95` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a176dd4` | `0xfffffe000a17af54` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a176e58` | `0xfffffe000a17afd8` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a17a58c` | `0xfffffe000a17e718` | `97 → 97` | `2` | `IODARTMapper.cpp`, `"%s: Request begin/end (0x%llx/0x%llx) not page aligned" @%s:%d` |
| `0xfffffe000a17a710` | `0xfffffe000a17e89c` | `147 → 147` | `2` | `_iovmInsertBatch`, `IODARTMapper`, `(%s) %s::%s: VM insert does not fit in VM Space %p - vsPageCount…`, `(%s) %s::%s: No VMSpace found for startAddress(%p)\n`, +2 more |
| `0xfffffe000a17a95c` | `0xfffffe000a17eae8` | `140 → 140` | `2` | `_findVMSpaceReserved`, `IODARTMapper`, `(%s) %s::%s: Allocated %d pages from page 0x%x in reserved DVA r…`, `(%s) %s::%s: Failed to allocate %d pages from page 0x%x in reser…`, +2 more |
| `0xfffffe000a17ab8c` | `0xfffffe000a17ed18` | `90 → 90` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a17b22c` | `0xfffffe000a17f3b8` | `152 → 152` | `2` | `_setParameter`, `IODARTMapper`, `(%s) %s::%s: Logging options changed: 0x%08X\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a17ca88` | `0xfffffe000a180c14` | `32 → 32` | `2` | `IODARTMapper.cpp`, `"%s: dynamic mapper dictionary contains reserved '%s' property" …` |
| `0xfffffe000a17fe38` | `0xfffffe000a183fc4` | `388 → 388` | `2` | `retrieveVMLimits`, `externalMethod`, `IODARTMapperClient`, `(%s) %s::%s: GetAllocations: no structure or descriptor\n` |
| `0xfffffe000a181cdc` | `0xfffffe000a185e68` | `26 → 26` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a16e7d0` | `0xfffffe000a172950` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a16e824` | `0xfffffe000a1729a4` | `17 → 17` | `1` | `dead-mappings` |
| `0xfffffe000a16e880` | `0xfffffe000a172a00` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a16e904` | `0xfffffe000a172a84` | `367 → 367` | `1` | `dart-options`, `smmu-options`, `manual-availability`, `relaxed-rw-protections`, +12 more |
| `0xfffffe000a16eec0` | `0xfffffe000a173040` | `31 → 31` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a16ef3c` | `0xfffffe000a1730bc` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a16f0a0` | `0xfffffe000a173220` | `45 → 45` | `1` | — |
| `0xfffffe000a16f154` | `0xfffffe000a1732d4` | `13 → 13` | `1` | — |
| `0xfffffe000a16f1a4` | `0xfffffe000a173324` | `39 → 39` | `1` | — |
| `0xfffffe000a16f240` | `0xfffffe000a1733c0` | `60 → 60` | `1` | — |
| `0xfffffe000a16f330` | `0xfffffe000a1734b0` | `39 → 39` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a16f3fc` | `0xfffffe000a17357c` | `209 → 209` | `1` | `pt-region-%d`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a16f740` | `0xfffffe000a1738c0` | `83 → 83` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a16f88c` | `0xfffffe000a173a0c` | `77 → 77` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a16f9c0` | `0xfffffe000a173b40` | `109 → 109` | `1` | `%s(%d): L%u(%d) page table @ %p:\n`, `  %016llx`, `%s L%u(%d): %04X:`, `%s\n` |
| `0xfffffe000a16fb74` | `0xfffffe000a173cf4` | `50 → 50` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a16fc3c` | `0xfffffe000a173dbc` | `648 → 648` | `1` | `real-time`, `l%u-tt-%u`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, +3 more |
| `0xfffffe000a1706a8` | `0xfffffe000a174828` | `57 → 57` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a1707d8` | `0xfffffe000a174958` | `43 → 43` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a1708a8` | `0xfffffe000a174a28` | `42 → 42` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a170db0` | `0xfffffe000a174f30` | `40 → 40` | `1` | — |
| `0xfffffe000a170e68` | `0xfffffe000a174fe8` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a170fcc` | `0xfffffe000a17514c` | `171 → 171` | `1` | `_errorHandlerUnregister`, `IODART`, `(%s) %s::%s: client_function=%p,%p clientObject=%p,%p clientOpti…`, `/IODART.cpp`, +1 more |
| `0xfffffe000a1712b4` | `0xfffffe000a175434` | `13 → 13` | `1` | — |
| `0xfffffe000a1712e8` | `0xfffffe000a175468` | `19 → 19` | `1` | — |
| `0xfffffe000a1713bc` | `0xfffffe000a17553c` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a171410` | `0xfffffe000a175590` | `14 → 14` | `1` | — |
| `0xfffffe000a171448` | `0xfffffe000a1755c8` | `14 → 14` | `1` | — |
| … | … | … | … | _162 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 222)</i></summary>

##### `0xfffffe000a176edc` → `0xfffffe000a17b05c` (116 → 119 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a176f08: casalb w8, w10, [x9]
- 0xfffffe000a176f0c: cbnz w8, 0xfffffe000a177068
+ 0xfffffe000a17b08c: cbnz w8, 0xfffffe000a17b1f4
  0xfffffe000a177008: cmp w9, #0x1
- 0xfffffe000a17700c: b.ne 0xfffffe000a17707c
+ 0xfffffe000a17b18c: b.ne 0xfffffe000a17b208
  0xfffffe000a177024: ldr w8, [x8, #0x8]
- 0xfffffe000a177028: tbnz w8, #0x1f, 0xfffffe000a177068
+ 0xfffffe000a17b1a8: tbnz w8, #0x1f, 0xfffffe000a17b1f4
  0xfffffe000a17703c: cmp w8, w9
- 0xfffffe000a177040: b.ne 0xfffffe000a177060
+ 0xfffffe000a17b1c0: b.ne 0xfffffe000a17b1ec
+ 0xfffffe000a17b1c4: mov x0, x19
+ 0xfffffe000a17b1c8: bl 0xfffffe000a17b294
+ 0xfffffe000a17b1cc: tbnz w0, #0x0, 0xfffffe000a17b1ec
  0xfffffe000a177058: ldrb w8, [x19, #0x1e0]
- 0xfffffe000a17705c: tbnz w8, #0x0, 0xfffffe000a177088
+ 0xfffffe000a17b1e8: tbnz w8, #0x0, 0xfffffe000a17b22c
  0xfffffe000a177074: add sp, sp, #0x50
- 0xfffffe000a177078: retabsppc 0xfffffe000a176ee0
+ 0xfffffe000a17b204: retabsppc 0xfffffe000a17b060
  0xfffffe000a177080: mov w9, #0x8a3
- 0xfffffe000a177084: b 0xfffffe000a177090
- 0xfffffe000a177088: ldr x8, [x19, #0xd8]
- 0xfffffe000a17708c: mov w9, #0x8b4
  0xfffffe000a1770a8: bl 0xfffffe000a18239c
+ 0xfffffe000a17b22c: ldr x8, [x19, #0xd8]
+ 0xfffffe000a17b230: mov w9, #0x8b7
+ 0xfffffe000a17b234: b 0xfffffe000a17b210
```
##### `0xfffffe000a170950` → `0xfffffe000a174ad0` (280 → 280 instrs)
```diff
  0xfffffe000a1709fc: ldp x26, x25, [sp], #0x50
- 0xfffffe000a170a00: autibsppc 0xfffffe000a170954
+ 0xfffffe000a174b80: autibsppc 0xfffffe000a174ad4
  0xfffffe000a170a48: ldp x26, x25, [sp], #0x50
- 0xfffffe000a170a4c: autibsppc 0xfffffe000a170954
+ 0xfffffe000a174bcc: autibsppc 0xfffffe000a174ad4
  0xfffffe000a170a80: ldp x26, x25, [sp], #0x50
- 0xfffffe000a170a84: retabsppc 0xfffffe000a170954
+ 0xfffffe000a174c04: retabsppc 0xfffffe000a174ad4
  0xfffffe000a170b6c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a170b70: autibsppc 0xfffffe000a170954
+ 0xfffffe000a174cf0: autibsppc 0xfffffe000a174ad4
  0xfffffe000a170c40: ldp x26, x25, [sp], #0x50
- 0xfffffe000a170c44: autibsppc 0xfffffe000a170954
+ 0xfffffe000a174dc4: autibsppc 0xfffffe000a174ad4
  0xfffffe000a170ce8: ldp x26, x25, [sp], #0x50
- 0xfffffe000a170cec: autibsppc 0xfffffe000a170954
+ 0xfffffe000a174e6c: autibsppc 0xfffffe000a174ad4
  0xfffffe000a170d9c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a170da0: autibsppc 0xfffffe000a170954
+ 0xfffffe000a174f20: autibsppc 0xfffffe000a174ad4
```
##### `0xfffffe000a177a8c` → `0xfffffe000a17bc18` (429 → 429 instrs — refs: '_iovmAllocDMACommand', 'IODARTMapper', '(%s) %s::%s: Zero-length IODC %p at offset 0x%llx\n')
```diff
  0xfffffe000a177b18: add sp, sp, #0xe0
- 0xfffffe000a177b1c: retabsppc 0xfffffe000a177a90
+ 0xfffffe000a17bca8: retabsppc 0xfffffe000a17bc1c
  0xfffffe000a177dd4: ldr x8, [x19, #0xd8]
- 0xfffffe000a177dd8: mov w9, #0xc04
+ 0xfffffe000a17bf64: mov w9, #0xc07
  0xfffffe000a1780d4: ldr x8, [x19, #0xd8]
- 0xfffffe000a1780d8: mov w9, #0xb9a
+ 0xfffffe000a17c264: mov w9, #0xb9d
  0xfffffe000a1780f8: ldr x8, [x19, #0xd8]
- 0xfffffe000a1780fc: mov w9, #0xb9c
+ 0xfffffe000a17c288: mov w9, #0xb9f
  0xfffffe000a178104: ldr x8, [x19, #0xd8]
- 0xfffffe000a178108: mov w9, #0xba0
+ 0xfffffe000a17c294: mov w9, #0xba3
  0xfffffe000a178128: ldr x8, [x19, #0xd8]
- 0xfffffe000a17812c: mov w9, #0xc02
+ 0xfffffe000a17c2b8: mov w9, #0xc05
  0xfffffe000a178134: ldr x8, [x19, #0xd8]
- 0xfffffe000a178138: mov w9, #0xc23
+ 0xfffffe000a17c2c4: mov w9, #0xc26
```
##### `0xfffffe000a178d54` → `0xfffffe000a17cee0` (189 → 189 instrs — refs: '_addBatchSegment', 'IODARTMapper', '(%s) %s::%s: Failed to increase batch segment allocation, ma')
```diff
  0xfffffe000a178eb8: ldr x8, [x19, #0xd8]
- 0xfffffe000a178ebc: mov w9, #0xf74
+ 0xfffffe000a17d048: mov w9, #0xf77
  0xfffffe000a178fd4: add sp, sp, #0x70
- 0xfffffe000a178fd8: retabsppc 0xfffffe000a178d58
+ 0xfffffe000a17d164: retabsppc 0xfffffe000a17cee4
  0xfffffe000a178fdc: ldr x8, [x19, #0xd8]
- 0xfffffe000a178fe0: mov w9, #0xf58
+ 0xfffffe000a17d16c: mov w9, #0xf5b
  0xfffffe000a178fe8: ldr x8, [x19, #0xd8]
- 0xfffffe000a178fec: mov w9, #0xf59
+ 0xfffffe000a17d178: mov w9, #0xf5c
  0xfffffe000a178ff4: ldr x8, [x19, #0xd8]
- 0xfffffe000a178ff8: mov w9, #0xf5a
+ 0xfffffe000a17d184: mov w9, #0xf5d
  0xfffffe000a179000: ldr x8, [x19, #0xd8]
- 0xfffffe000a179004: mov w9, #0xf5b
+ 0xfffffe000a17d190: mov w9, #0xf5e
  0xfffffe000a179024: ldr x8, [x19, #0xd8]
- 0xfffffe000a179028: mov w9, #0xf7b
+ 0xfffffe000a17d1b4: mov w9, #0xf7e
```
##### `0xfffffe000a179618` → `0xfffffe000a17d7a4` (191 → 191 instrs — refs: '_iovmFreeDMACommand', 'IODARTMapper', '(%s) %s::%s: _iomdCacheReclaimImmediate() failed!\n')
```diff
  0xfffffe000a179668: add sp, sp, #0x60
- 0xfffffe000a17966c: retabsppc 0xfffffe000a17961c
+ 0xfffffe000a17d7f8: retabsppc 0xfffffe000a17d7a8
  0xfffffe000a1797c8: ldr x8, [x19, #0xd8]
- 0xfffffe000a1797cc: mov w9, #0xcd2
+ 0xfffffe000a17d958: mov w9, #0xcd5
  0xfffffe000a1798a8: ldr x8, [x19, #0xd8]
- 0xfffffe000a1798ac: mov w9, #0xc89
+ 0xfffffe000a17da38: mov w9, #0xc8c
  0xfffffe000a1798b4: ldr x8, [x19, #0xd8]
- 0xfffffe000a1798b8: mov w9, #0xc8d
+ 0xfffffe000a17da44: mov w9, #0xc90
  0xfffffe000a1798d8: ldr x8, [x19, #0xd8]
- 0xfffffe000a1798dc: mov w9, #0xca9
+ 0xfffffe000a17da68: mov w9, #0xcac
  0xfffffe000a1798e4: ldr x8, [x19, #0xd8]
- 0xfffffe000a1798e8: mov w9, #0xcaa
+ 0xfffffe000a17da74: mov w9, #0xcad
  0xfffffe000a1798f0: ldr x8, [x19, #0xd8]
- 0xfffffe000a1798f4: mov w9, #0xcab
+ 0xfffffe000a17da80: mov w9, #0xcae
```
##### `0xfffffe000a179fb8` → `0xfffffe000a17e144` (237 → 237 instrs — refs: 'iommu-parent', '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a17a2d0: add sp, sp, #0x50
- 0xfffffe000a17a2d4: retabsppc 0xfffffe000a179fbc
+ 0xfffffe000a17e460: retabsppc 0xfffffe000a17e148
  0xfffffe000a17a2d8: ldr x8, [x19, #0xd8]
- 0xfffffe000a17a2dc: mov w9, #0xd0e
+ 0xfffffe000a17e468: mov w9, #0xd11
  0xfffffe000a17a2fc: ldr x8, [x19, #0xd8]
- 0xfffffe000a17a300: mov w9, #0xd16
+ 0xfffffe000a17e48c: mov w9, #0xd19
  0xfffffe000a17a308: ldr x8, [x19, #0xd8]
- 0xfffffe000a17a30c: mov w9, #0xd25
+ 0xfffffe000a17e498: mov w9, #0xd28
  0xfffffe000a17a314: ldr x8, [x19, #0xd8]
- 0xfffffe000a17a318: mov w9, #0xd2f
+ 0xfffffe000a17e4a4: mov w9, #0xd32
  0xfffffe000a17a320: ldr x8, [x19, #0xd8]
- 0xfffffe000a17a324: mov w9, #0xd32
+ 0xfffffe000a17e4b0: mov w9, #0xd35
  0xfffffe000a17a348: ldr w9, [x19, #0x110]
- 0xfffffe000a17a34c: mov w10, #0xcf6
+ 0xfffffe000a17e4d8: mov w10, #0xcf9
```
##### `0xfffffe000a176a08` → `0xfffffe000a17ab88` (186 → 186 instrs — refs: '_iovmFree', 'IODARTMapper', '(%s) %s::%s: mapper has no allocations\n')
```diff
  0xfffffe000a176b00: add sp, sp, #0x80
- 0xfffffe000a176b04: retabsppc 0xfffffe000a176a0c
+ 0xfffffe000a17ac84: retabsppc 0xfffffe000a17ab8c
  0xfffffe000a176c9c: ldr x8, [x19, #0xd8]
- 0xfffffe000a176ca0: mov w9, #0x100d
+ 0xfffffe000a17ae20: mov w9, #0x1010
  0xfffffe000a176ca8: ldr x8, [x19, #0xd8]
- 0xfffffe000a176cac: mov w9, #0x100b
+ 0xfffffe000a17ae2c: mov w9, #0x100e
  0xfffffe000a176ccc: ldr x8, [x19, #0xd8]
- 0xfffffe000a176cd0: mov w9, #0x1032
+ 0xfffffe000a17ae50: mov w9, #0x1035
  0xfffffe000a176cd8: ldr x8, [x19, #0xd8]
- 0xfffffe000a176cdc: mov w9, #0x1051
+ 0xfffffe000a17ae5c: mov w9, #0x1054
  0xfffffe000a176ce4: ldr x8, [x19, #0xd8]
- 0xfffffe000a176ce8: mov w9, #0x1057
+ 0xfffffe000a17ae68: mov w9, #0x105a
```
##### `0xfffffe000a17b658` → `0xfffffe000a17f7e4` (375 → 375 instrs — refs: 'callPlatformFunction', 'IODARTMapper', '(%s) %s::%s: passed object %p is not IODARTVMAllocator\n')
```diff
  0xfffffe000a17b8bc: add sp, sp, #0x90
- 0xfffffe000a17b8c0: autibsppc 0xfffffe000a17b65c
+ 0xfffffe000a17fa4c: autibsppc 0xfffffe000a17f7e8
  0xfffffe000a17b954: add sp, sp, #0x90
- 0xfffffe000a17b958: autibsppc 0xfffffe000a17b65c
+ 0xfffffe000a17fae4: autibsppc 0xfffffe000a17f7e8
  0xfffffe000a17ba60: add sp, sp, #0x90
- 0xfffffe000a17ba64: retabsppc 0xfffffe000a17b65c
+ 0xfffffe000a17fbf0: retabsppc 0xfffffe000a17f7e8
  0xfffffe000a17baa4: add sp, sp, #0x90
- 0xfffffe000a17baa8: autibsppc 0xfffffe000a17b65c
+ 0xfffffe000a17fc34: autibsppc 0xfffffe000a17f7e8
  0xfffffe000a17bc04: ldr x8, [x20, #0xd8]
- 0xfffffe000a17bc08: mov w9, #0x1320
+ 0xfffffe000a17fd94: mov w9, #0x1323
  0xfffffe000a17bc10: ldr x8, [x20, #0xd8]
- 0xfffffe000a17bc14: mov w9, #0x13b4
+ 0xfffffe000a17fda0: mov w9, #0x13b7
```
##### `0xfffffe000a1774a8` → `0xfffffe000a17b634` (377 → 377 instrs — refs: 'iovmMapMemory', 'IODARTMapper', '(%s) %s::%s: Rejecting map request iodc=%p, iomd=%p, segleng')
```diff
  0xfffffe000a177a30: add sp, sp, #0x130
- 0xfffffe000a177a34: retabsppc 0xfffffe000a1774ac
+ 0xfffffe000a17bbc0: retabsppc 0xfffffe000a17b638
  0xfffffe000a177a38: ldr x8, [x19, #0xd8]
- 0xfffffe000a177a3c: mov w9, #0x976
+ 0xfffffe000a17bbc8: mov w9, #0x979
  0xfffffe000a177a5c: ldr x8, [x19, #0xd8]
- 0xfffffe000a177a60: mov w9, #0x9e2
+ 0xfffffe000a17bbec: mov w9, #0x9e5
  0xfffffe000a177a68: ldr x8, [x19, #0xd8]
- 0xfffffe000a177a6c: mov w9, #0x9e3
+ 0xfffffe000a17bbf8: mov w9, #0x9e6
  0xfffffe000a177a74: ldr x8, [x19, #0xd8]
- 0xfffffe000a177a78: mov w9, #0x990
+ 0xfffffe000a17bc04: mov w9, #0x993
```
##### `0xfffffe000a174110` → `0xfffffe000a178290` (171 → 171 instrs — refs: 'IODARTMapper.cpp', '"%s: Mapper not registered: 0x%08x" @%s:%d', 'iommu-dart-translation')
```diff
  0xfffffe000a17424c: ldr x8, [x19, #0xd8]
- 0xfffffe000a174250: mov w9, #0x12b6
+ 0xfffffe000a1783d0: mov w9, #0x12b9
  0xfffffe000a174384: add sp, sp, #0x80
- 0xfffffe000a174388: retabsppc 0xfffffe000a174114
+ 0xfffffe000a178508: retabsppc 0xfffffe000a178294
  0xfffffe000a17438c: ldr x8, [x19, #0xd8]
- 0xfffffe000a174390: mov w9, #0x127f
+ 0xfffffe000a178510: mov w9, #0x1282
  0xfffffe000a1743b0: ldr x8, [x19, #0xd8]
- 0xfffffe000a1743b4: mov w9, #0x12aa
+ 0xfffffe000a178534: mov w9, #0x12ad
```
##### `0xfffffe000a179048` → `0xfffffe000a17d1d4` (141 → 141 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a1791d0: add sp, sp, #0x70
- 0xfffffe000a1791d4: retabsppc 0xfffffe000a17904c
+ 0xfffffe000a17d360: retabsppc 0xfffffe000a17d1d8
  0xfffffe000a1791d8: ldr x8, [x19, #0xd8]
- 0xfffffe000a1791dc: mov w9, #0xf97
+ 0xfffffe000a17d368: mov w9, #0xf9a
  0xfffffe000a1791e4: ldr x8, [x19, #0xd8]
- 0xfffffe000a1791e8: mov w9, #0xf98
+ 0xfffffe000a17d374: mov w9, #0xf9b
  0xfffffe000a1791f0: ldr x8, [x19, #0xd8]
- 0xfffffe000a1791f4: mov w9, #0xf99
+ 0xfffffe000a17d380: mov w9, #0xf9c
```
##### `0xfffffe000a1792e4` → `0xfffffe000a17d470` (205 → 205 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a179554: ldr x8, [x19, #0xd8]
- 0xfffffe000a179558: mov w9, #0xb37
+ 0xfffffe000a17d6e4: mov w9, #0xb3a
  0xfffffe000a1795c0: add sp, sp, #0x60
- 0xfffffe000a1795c4: retabsppc 0xfffffe000a1792e8
+ 0xfffffe000a17d750: retabsppc 0xfffffe000a17d474
  0xfffffe000a1795c8: ldr x8, [x19, #0xd8]
- 0xfffffe000a1795cc: mov w9, #0xb2a
+ 0xfffffe000a17d758: mov w9, #0xb2d
  0xfffffe000a1795ec: ldr x8, [x19, #0xd8]
- 0xfffffe000a1795f0: mov w9, #0xb02
+ 0xfffffe000a17d77c: mov w9, #0xb05
```
##### `0xfffffe000a177358` → `0xfffffe000a17b4e4` (78 → 78 instrs — refs: '_iomdCacheReclaimStop', 'IODARTMapper', '(%s) %s::%s: result=%d,_reclaimScheduled=%d\n')
```diff
  0xfffffe000a177420: add sp, sp, #0x50
- 0xfffffe000a177424: retabsppc 0xfffffe000a17735c
+ 0xfffffe000a17b5b0: retabsppc 0xfffffe000a17b4e8
  0xfffffe000a177460: add sp, sp, #0x50
- 0xfffffe000a177464: autibsppc 0xfffffe000a17735c
+ 0xfffffe000a17b5f0: autibsppc 0xfffffe000a17b4e8
  0xfffffe000a17746c: ldr x8, [x19, #0xd8]
- 0xfffffe000a177470: mov w9, #0x925
+ 0xfffffe000a17b5fc: mov w9, #0x928
```
##### `0xfffffe000a178140` → `0xfffffe000a17c2cc` (328 → 328 instrs — refs: '_iovmAlloc', 'IODARTMapper', '(%s) %s::%s: allocation request for inactive DART: %d pages ')
```diff
  0xfffffe000a178468: add sp, sp, #0xa0
- 0xfffffe000a17846c: retabsppc 0xfffffe000a178144
+ 0xfffffe000a17c5f8: retabsppc 0xfffffe000a17c2d0
  0xfffffe000a178630: ldr x8, [x19, #0xd8]
- 0xfffffe000a178634: mov w9, #0xe02
+ 0xfffffe000a17c7c0: mov w9, #0xe05
  0xfffffe000a178654: ldr x8, [x19, #0xd8]
- 0xfffffe000a178658: mov w9, #0xdc3
+ 0xfffffe000a17c7e4: mov w9, #0xdc6
```
##### `0xfffffe000a178680` → `0xfffffe000a17c80c` (437 → 437 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a178cf0: add sp, sp, #0x1a0
- 0xfffffe000a178cf4: retabsppc 0xfffffe000a178684
+ 0xfffffe000a17ce80: retabsppc 0xfffffe000a17c810
  0xfffffe000a178cf8: ldr x8, [x23, #0xd8]
- 0xfffffe000a178cfc: mov w9, #0xa3f
+ 0xfffffe000a17ce88: mov w9, #0xa42
  0xfffffe000a178d1c: ldr x8, [x23, #0xd8]
- 0xfffffe000a178d20: mov w9, #0xae1
+ 0xfffffe000a17ceac: mov w9, #0xae4
```
##### `0xfffffe000a179914` → `0xfffffe000a17daa0` (112 → 112 instrs — refs: '_iovmFree', 'IODARTMapper', '(%s) %s::%s: free request at 0x%08x has different number of ')
```diff
  0xfffffe000a1799ec: add sp, sp, #0xa0
- 0xfffffe000a1799f0: autibsppc 0xfffffe000a179918
+ 0xfffffe000a17db7c: autibsppc 0xfffffe000a17daa4
  0xfffffe000a179aa8: add sp, sp, #0xa0
- 0xfffffe000a179aac: retabsppc 0xfffffe000a179918
+ 0xfffffe000a17dc38: retabsppc 0xfffffe000a17daa4
  0xfffffe000a179ab0: ldr x8, [x20, #0xd8]
- 0xfffffe000a179ab4: mov w9, #0xfcb
+ 0xfffffe000a17dc40: mov w9, #0xfce
```
##### `0xfffffe000a179b5c` → `0xfffffe000a17dce8` (72 → 72 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a179c44: add sp, sp, #0x70
- 0xfffffe000a179c48: retabsppc 0xfffffe000a179b60
+ 0xfffffe000a17ddd4: retabsppc 0xfffffe000a17dcec
  0xfffffe000a179c4c: ldr x8, [x19, #0xd8]
- 0xfffffe000a179c50: mov w9, #0xc4e
+ 0xfffffe000a17dddc: mov w9, #0xc51
  0xfffffe000a179c58: ldr x8, [x19, #0xd8]
- 0xfffffe000a179c5c: mov w9, #0xc5d
+ 0xfffffe000a17dde8: mov w9, #0xc60
```
##### `0xfffffe000a17af28` → `0xfffffe000a17f0b4` (89 → 89 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a17b054: add sp, sp, #0x50
- 0xfffffe000a17b058: retabsppc 0xfffffe000a17af2c
+ 0xfffffe000a17f1e4: retabsppc 0xfffffe000a17f0b8
  0xfffffe000a17b05c: ldr x8, [x19, #0xd8]
- 0xfffffe000a17b060: mov w9, #0x1111
+ 0xfffffe000a17f1ec: mov w9, #0x1114
  0xfffffe000a17b068: ldr x8, [x19, #0xd8]
- 0xfffffe000a17b06c: mov w9, #0x111a
+ 0xfffffe000a17f1f8: mov w9, #0x111d
```
##### `0xfffffe000a17bc34` → `0xfffffe000a17fdc0` (822 → 822 instrs — refs: 'iommu-parent', 'NewIODARTMapper', 'IODARTMapper')
```diff
  0xfffffe000a17c2fc: add sp, sp, #0xb0
- 0xfffffe000a17c300: retabsppc 0xfffffe000a17bc38
+ 0xfffffe000a18048c: retabsppc 0xfffffe000a17fdc4
  0xfffffe000a17c8b8: ldr x8, [x26, #0xd8]
- 0xfffffe000a17c8bc: mov w9, #0x12ee
+ 0xfffffe000a180a48: mov w9, #0x12f1
  0xfffffe000a17c8e8: bl 0xfffffe000a181df4
- 0xfffffe000a17c8ec: mov w8, #0x14d8
+ 0xfffffe000a180a78: mov w8, #0x14db
```
##### `0xfffffe000a1717f0` → `0xfffffe000a175970` (30 → 30 instrs)
```diff
  0xfffffe000a171828: ldp x22, x21, [sp], #0x30
- 0xfffffe000a17182c: retabsppc 0xfffffe000a1717f4
+ 0xfffffe000a1759ac: retabsppc 0xfffffe000a175974
  0xfffffe000a171854: ldp x22, x21, [sp], #0x30
- 0xfffffe000a171858: autibsppc 0xfffffe000a1717f4
+ 0xfffffe000a1759d8: autibsppc 0xfffffe000a175974
```
##### `0xfffffe000a174d00` → `0xfffffe000a178e80` (123 → 123 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed', '_findVMSpace')
```diff
  0xfffffe000a174d6c: ldr x8, [x21, #0xd8]
- 0xfffffe000a174d70: mov w9, #0xd64
+ 0xfffffe000a178ef0: mov w9, #0xd67
  0xfffffe000a174ee4: add sp, sp, #0x80
- 0xfffffe000a174ee8: retabsppc 0xfffffe000a174d04
+ 0xfffffe000a179068: retabsppc 0xfffffe000a178e84
```
##### `0xfffffe000a176820` → `0xfffffe000a17a9a0` (95 → 95 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a17686c: add sp, sp, #0x40
- 0xfffffe000a176870: retabsppc 0xfffffe000a176824
+ 0xfffffe000a17a9f0: retabsppc 0xfffffe000a17a9a4
  0xfffffe000a176938: add sp, sp, #0x40
- 0xfffffe000a17693c: autibsppc 0xfffffe000a176824
+ 0xfffffe000a17aabc: autibsppc 0xfffffe000a17a9a4
```
##### `0xfffffe000a176dd4` → `0xfffffe000a17af54` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a176e18: add sp, sp, #0x40
- 0xfffffe000a176e1c: autibsppc 0xfffffe000a176dd8
+ 0xfffffe000a17af9c: autibsppc 0xfffffe000a17af58
  0xfffffe000a176e2c: add sp, sp, #0x40
- 0xfffffe000a176e30: retabsppc 0xfffffe000a176dd8
+ 0xfffffe000a17afb0: retabsppc 0xfffffe000a17af58
```
##### `0xfffffe000a176e58` → `0xfffffe000a17afd8` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a176e9c: add sp, sp, #0x40
- 0xfffffe000a176ea0: autibsppc 0xfffffe000a176e5c
+ 0xfffffe000a17b020: autibsppc 0xfffffe000a17afdc
  0xfffffe000a176eb0: add sp, sp, #0x40
- 0xfffffe000a176eb4: retabsppc 0xfffffe000a176e5c
+ 0xfffffe000a17b034: retabsppc 0xfffffe000a17afdc
```
##### `0xfffffe000a17a58c` → `0xfffffe000a17e718` (97 → 97 instrs — refs: 'IODARTMapper.cpp', '"%s: Request begin/end (0x%llx/0x%llx) not page aligned" @%s')
```diff
  0xfffffe000a17a6e0: add sp, sp, #0x90
- 0xfffffe000a17a6e4: retabsppc 0xfffffe000a17a590
+ 0xfffffe000a17e870: retabsppc 0xfffffe000a17e71c
  0xfffffe000a17a6e8: ldr x9, [x19, #0xd8]
- 0xfffffe000a17a6ec: mov w10, #0xe90
+ 0xfffffe000a17e878: mov w10, #0xe93
```
##### `0xfffffe000a17a710` → `0xfffffe000a17e89c` (147 → 147 instrs — refs: '_iovmInsertBatch', 'IODARTMapper', '(%s) %s::%s: VM insert does not fit in VM Space %p - vsPageC')
```diff
  0xfffffe000a17a930: add sp, sp, #0x90
- 0xfffffe000a17a934: retabsppc 0xfffffe000a17a714
+ 0xfffffe000a17eac0: retabsppc 0xfffffe000a17e8a0
  0xfffffe000a17a938: ldr x8, [x19, #0xd8]
- 0xfffffe000a17a93c: mov w9, #0xef0
+ 0xfffffe000a17eac8: mov w9, #0xef3
```
##### `0xfffffe000a17a95c` → `0xfffffe000a17eae8` (140 → 140 instrs — refs: '_findVMSpaceReserved', 'IODARTMapper', '(%s) %s::%s: Allocated %d pages from page 0x%x in reserved D')
```diff
  0xfffffe000a17aa4c: add sp, sp, #0x80
- 0xfffffe000a17aa50: retabsppc 0xfffffe000a17a960
+ 0xfffffe000a17ebdc: retabsppc 0xfffffe000a17eaec
  0xfffffe000a17ab68: ldr x8, [x21, #0xd8]
- 0xfffffe000a17ab6c: mov w9, #0xed1
+ 0xfffffe000a17ecf8: mov w9, #0xed4
```
##### `0xfffffe000a17ab8c` → `0xfffffe000a17ed18` (90 → 90 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a17acc8: add sp, sp, #0x60
- 0xfffffe000a17accc: retabsppc 0xfffffe000a17ab90
+ 0xfffffe000a17ee58: retabsppc 0xfffffe000a17ed1c
  0xfffffe000a17acd0: ldr x8, [x19, #0xd8]
- 0xfffffe000a17acd4: mov w9, #0x1071
+ 0xfffffe000a17ee60: mov w9, #0x1074
```
##### `0xfffffe000a17b22c` → `0xfffffe000a17f3b8` (152 → 152 instrs — refs: '_setParameter', 'IODARTMapper', '(%s) %s::%s: Logging options changed: 0x%08X\n')
```diff
  0xfffffe000a17b460: add sp, sp, #0x60
- 0xfffffe000a17b464: retabsppc 0xfffffe000a17b230
+ 0xfffffe000a17f5f0: retabsppc 0xfffffe000a17f3bc
  0xfffffe000a17b468: ldr x8, [x19, #0xd8]
- 0xfffffe000a17b46c: mov w9, #0x11ed
+ 0xfffffe000a17f5f8: mov w9, #0x11f0
```
##### `0xfffffe000a17ca88` → `0xfffffe000a180c14` (32 → 32 instrs — refs: 'IODARTMapper.cpp', '"%s: dynamic mapper dictionary contains reserved \'%s\' proper')
```diff
  0xfffffe000a17cae0: add sp, sp, #0x40
- 0xfffffe000a17cae4: retabsppc 0xfffffe000a17ca8c
- 0xfffffe000a17cae8: mov w8, #0x145f
+ 0xfffffe000a180c70: retabsppc 0xfffffe000a180c18
+ 0xfffffe000a180c74: mov w8, #0x1462
```
##### `0xfffffe000a17fe38` → `0xfffffe000a183fc4` (388 → 388 instrs — refs: 'retrieveVMLimits', 'externalMethod', 'IODARTMapperClient')
```diff
  0xfffffe000a180254: add sp, sp, #0xa0
- 0xfffffe000a180258: autibsppc 0xfffffe000a17fe3c
+ 0xfffffe000a1843e4: autibsppc 0xfffffe000a183fc8
  0xfffffe000a1802a0: add sp, sp, #0xa0
- 0xfffffe000a1802a4: retabsppc 0xfffffe000a17fe3c
+ 0xfffffe000a184430: retabsppc 0xfffffe000a183fc8
```
##### `0xfffffe000a181cdc` → `0xfffffe000a185e68` (26 → 26 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a181d18: add sp, sp, #0x40
- 0xfffffe000a181d1c: retabsppc 0xfffffe000a181ce0
+ 0xfffffe000a185ea8: retabsppc 0xfffffe000a185e6c
  0xfffffe000a181d20: ldr x8, [x19, #0xd8]
- 0xfffffe000a181d24: mov w9, #0x1009
+ 0xfffffe000a185eb0: mov w9, #0x100c
```
##### `0xfffffe000a16e7d0` → `0xfffffe000a172950` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a16e814: ldp x29, x30, [sp], #0x10
- 0xfffffe000a16e818: retabsppc 0xfffffe000a16e7d4
+ 0xfffffe000a172998: retabsppc 0xfffffe000a172954
```
##### `0xfffffe000a16e824` → `0xfffffe000a1729a4` (17 → 17 instrs — refs: 'dead-mappings')
```diff
  0xfffffe000a16e860: ldp x29, x30, [sp], #0x10
- 0xfffffe000a16e864: retabsppc 0xfffffe000a16e828
+ 0xfffffe000a1729e4: retabsppc 0xfffffe000a1729a8
```
##### `0xfffffe000a16e880` → `0xfffffe000a172a00` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a16e8c4: ldp x29, x30, [sp], #0x10
- 0xfffffe000a16e8c8: retabsppc 0xfffffe000a16e884
+ 0xfffffe000a172a48: retabsppc 0xfffffe000a172a04
```
##### `0xfffffe000a16e904` → `0xfffffe000a172a84` (367 → 367 instrs — refs: 'dart-options', 'smmu-options', 'manual-availability')
```diff
  0xfffffe000a16ee14: add sp, sp, #0x60
- 0xfffffe000a16ee18: retabsppc 0xfffffe000a16e908
+ 0xfffffe000a172f98: retabsppc 0xfffffe000a172a88
```
##### `0xfffffe000a16eec0` → `0xfffffe000a173040` (31 → 31 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a16ef04: add sp, sp, #0x30
- 0xfffffe000a16ef08: retabsppc 0xfffffe000a16eec4
+ 0xfffffe000a173088: retabsppc 0xfffffe000a173044
```
##### `0xfffffe000a16ef3c` → `0xfffffe000a1730bc` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a16f068: add sp, sp, #0x50
- 0xfffffe000a16f06c: autibsppc 0xfffffe000a16ef40
+ 0xfffffe000a1731ec: autibsppc 0xfffffe000a1730c0
```
##### `0xfffffe000a16f0a0` → `0xfffffe000a173220` (45 → 45 instrs)
```diff
  0xfffffe000a16f14c: ldp x22, x21, [sp], #0x30
- 0xfffffe000a16f150: retabsppc 0xfffffe000a16f0a4
+ 0xfffffe000a1732d0: retabsppc 0xfffffe000a173224
```
##### `0xfffffe000a16f154` → `0xfffffe000a1732d4` (13 → 13 instrs)
```diff
  0xfffffe000a16f180: ldp x20, x19, [sp], #0x20
- 0xfffffe000a16f184: retabsppc 0xfffffe000a16f158
+ 0xfffffe000a173304: retabsppc 0xfffffe000a1732d8
```
</details>

#### Added Functions (1)

| New VA | Instrs | Referenced Strings |
| :--- | ---: | :--- |
| `0xfffffe000a17b294` | `50` | `_iomdCacheReclaimIsRunning`, `IODARTMapper`, `(%s) %s::%s: result=%d,_reclaimScheduled=%d\n` |

#### Removed Functions (1)

| Old VA | Instrs | Referenced Strings |
| :--- | ---: | :--- |
| `0xfffffe000a1771b4` | `50` | `_iomdCacheReclaimIsRunning`, `IODARTMapper`, `(%s) %s::%s: result=%d,_reclaimScheduled=%d\n` |
