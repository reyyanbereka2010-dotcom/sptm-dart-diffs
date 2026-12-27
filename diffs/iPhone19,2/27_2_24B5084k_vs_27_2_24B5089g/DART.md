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
| `0xfffffe00098355e8` | `0xfffffe0009816fb8` | `71 → 71` | `2` | — |
| `0xfffffe0009836d20` | `0xfffffe00098186f0` | `69 → 69` | `2` | — |
| `0xfffffe0009837f48` | `0xfffffe0009819918` | `19 → 19` | `2` | — |
| `0xfffffe00098390fc` | `0xfffffe000981aacc` | `416 → 416` | `2` | `SMMU`, `DART`, ` after shutdown`, `_fatalException`, +28 more |
| `0xfffffe000983b710` | `0xfffffe000981d0e0` | `44 → 44` | `2` | — |
| `0xfffffe0009831130` | `0xfffffe0009812b00` | `19 → 19` | `1` | `AppleT8110DART` |
| `0xfffffe0009831184` | `0xfffffe0009812b54` | `14 → 14` | `1` | — |
| `0xfffffe00098311bc` | `0xfffffe0009812b8c` | `14 → 14` | `1` | — |
| `0xfffffe0009831204` | `0xfffffe0009812bd4` | `15 → 15` | `1` | — |
| `0xfffffe0009831268` | `0xfffffe0009812c38` | `19 → 19` | `1` | `AppleT8110DART` |
| `0xfffffe00098312b4` | `0xfffffe0009812c84` | `27 → 27` | `1` | — |
| `0xfffffe0009831334` | `0xfffffe0009812d04` | `23 → 23` | `1` | — |
| `0xfffffe0009831390` | `0xfffffe0009812d60` | `23 → 23` | `1` | — |
| `0xfffffe00098313ec` | `0xfffffe0009812dbc` | `638 → 638` | `1` | `start`, `AppleT8110DART`, `(%s) %s::%s: Full state capture log option ignored -- requires l…`, `dart-id`, +8 more |
| `0xfffffe0009831de4` | `0xfffffe00098137b4` | `1034 → 1034` | `1` | `sids`, `bypass`, `bypass-address`, `pio-granularity`, +53 more |
| `0xfffffe0009832e0c` | `0xfffffe00098147dc` | `1446 → 1446` | `1` | `protection-granularity`, `vm-size`, `vm-base`, `vm-alignment`, +23 more |
| `0xfffffe00098344a4` | `0xfffffe0009815e74` | `152 → 152` | `1` | `dart-tunables-instance-%d`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009834778` | `0xfffffe0009816148` | `95 → 95` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00098348f4` | `0xfffffe00098162c4` | `599 → 599` | `1` | `dual-vc-llt-workaround-%d`, `filter-data-instance-%d`, `dapf-instance-%d`, `allow-dram-apf-slices-%d`, +7 more |
| `0xfffffe0009835250` | `0xfffffe0009816c20` | `128 → 128` | `1` | `clock-protection-slice-index`, `dart-ungang-shared-ps`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009835450` | `0xfffffe0009816e20` | `72 → 72` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009835584` | `0xfffffe0009816f54` | `25 → 25` | `1` | — |
| `0xfffffe0009835704` | `0xfffffe00098170d4` | `255 → 255` | `1` | `_prepareForPowerDown`, `AppleT8110DART`, `(%s) %s::%s: TLIMITs clamped. Client reset required!\n`, `/AppleT8110DART.h`, +4 more |
| `0xfffffe0009835b00` | `0xfffffe00098174d0` | `28 → 28` | `1` | — |
| `0xfffffe0009835b70` | `0xfffffe0009817540` | `53 → 53` | `1` | — |
| `0xfffffe0009835c44` | `0xfffffe0009817614` | `85 → 85` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009835fdc` | `0xfffffe00098179ac` | `74 → 74` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009836104` | `0xfffffe0009817ad4` | `168 → 168` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00098363a4` | `0xfffffe0009817d74` | `90 → 90` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000983650c` | `0xfffffe0009817edc` | `109 → 109` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `"%s: failed to create dynamic SID %u for mapper %p: 0x%x" @%s:%d` |
| `0xfffffe00098366c0` | `0xfffffe0009818090` | `140 → 140` | `1` | `AppleT8110DART.cpp`, `"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffe00098368f0` | `0xfffffe00098182c0` | `43 → 43` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `"%s: Unsupported DART version %x" @%s:%d` |
| `0xfffffe00098369b0` | `0xfffffe0009818380` | `35 → 35` | `1` | — |
| `0xfffffe0009836a3c` | `0xfffffe000981840c` | `31 → 31` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009836ab8` | `0xfffffe0009818488` | `154 → 154` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009836e34` | `0xfffffe0009818804` | `40 → 40` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009836ed4` | `0xfffffe00098188a4` | `144 → 144` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0009837178` | `0xfffffe0009818b48` | `177 → 177` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000983743c` | `0xfffffe0009818e0c` | `189 → 189` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `(%s) %s:%u: VERIFY failed`, +2 more |
| `0xfffffe0009837730` | `0xfffffe0009819100` | `110 → 110` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe00098378e8` | `0xfffffe00098192b8` | `65 → 65` | `1` | — |
| `0xfffffe0009837a08` | `0xfffffe00098193d8` | `75 → 75` | `1` | `%s-%d`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009837b34` | `0xfffffe0009819504` | `261 → 261` | `1` | `_interruptAction`, `AppleT8110DART`, `(%s) %s::%s: DART interrupt while dirty shutdown is in progress\…`, `(%s) %s::%s: Spurious DART/SMMU interrupt: interrupt index %d\n`, +2 more |
| `0xfffffe0009837f94` | `0xfffffe0009819964` | `64 → 64` | `1` | — |
| `0xfffffe0009838094` | `0xfffffe0009819a64` | `125 → 125` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009838288` | `0xfffffe0009819c58` | `216 → 216` | `1` | `AppleT8110DART.cpp`, `"%s (%p): Segment table changed: md %p page %#x segmentRefs[%#ll…`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffe00098385f0` | `0xfffffe0009819fc0` | `81 → 81` | `1` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009838734` | `0xfffffe000981a104` | `290 → 290` | `1` | `SMMU`, `DART`, ` after shutdown`, `_fatalExceptionPreGen2_2`, +26 more |
| `0xfffffe0009838bbc` | `0xfffffe000981a58c` | `336 → 336` | `1` | `write`, `read`, ` after shutdown`, ` when unavailable`, +15 more |
| `0xfffffe000983977c` | `0xfffffe000981b14c` | `250 → 250` | `1` | `read`, `write`, ` after shutdown`, ` when unavailable`, +11 more |
| `0xfffffe0009839c60` | `0xfffffe000981b630` | `498 → 498` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `unknown`, +1 more |
| `0xfffffe000983a428` | `0xfffffe000981bdf8` | `10 → 10` | `1` | — |
| `0xfffffe000983a450` | `0xfffffe000981be20` | `139 → 139` | `1` | — |
| `0xfffffe000983a67c` | `0xfffffe000981c04c` | `224 → 224` | `1` | — |
| `0xfffffe000983a9fc` | `0xfffffe000981c3cc` | `54 → 54` | `1` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000983aad4` | `0xfffffe000981c4a4` | `54 → 54` | `1` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000983abac` | `0xfffffe000981c57c` | `339 → 339` | `1` | `AppleT8110DART.cpp`, `no `, `"%s (%p): Secondary exception DART instance %u %sSID %d" @%s:%d`, `_secondaryException`, +9 more |
| `0xfffffe000983b0f8` | `0xfffffe000981cac8` | `117 → 117` | `1` | `_interruptHandlerPreGen2_2`, `AppleT8110DART`, `(%s) %s::%s: DART interrupt while disabled by the client\n` |
| `0xfffffe000983b2cc` | `0xfffffe000981cc9c` | `176 → 176` | `1` | `_handleInterrupt`, `AppleT8110DART`, `(%s) %s::%s: DART interrupt while disabled by the client\n` |
| `0xfffffe000983b598` | `0xfffffe000981cf68` | `47 → 47` | `1` | — |
| … | … | … | … | _21 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 81)</i></summary>

##### `0xfffffe00098355e8` → `0xfffffe0009816fb8` (71 → 71 instrs)
```diff
  0xfffffe0009835634: ldp x22, x21, [sp], #0x30
- 0xfffffe0009835638: autibsppc 0xfffffe00098355ec
+ 0xfffffe0009817008: autibsppc 0xfffffe0009816fbc
  0xfffffe00098356f4: ldp x22, x21, [sp], #0x30
- 0xfffffe00098356f8: retabsppc 0xfffffe00098355ec
+ 0xfffffe00098170c8: retabsppc 0xfffffe0009816fbc
```
##### `0xfffffe0009836d20` → `0xfffffe00098186f0` (69 → 69 instrs)
```diff
  0xfffffe0009836db4: ldp x22, x21, [sp], #0x30
- 0xfffffe0009836db8: retabsppc 0xfffffe0009836d24
+ 0xfffffe0009818788: retabsppc 0xfffffe00098186f4
  0xfffffe0009836e20: ldp x22, x21, [sp], #0x30
- 0xfffffe0009836e24: autibsppc 0xfffffe0009836d24
+ 0xfffffe00098187f4: autibsppc 0xfffffe00098186f4
```
##### `0xfffffe0009837f48` → `0xfffffe0009819918` (19 → 19 instrs)
```diff
  0xfffffe0009837f74: ldp x20, x19, [sp], #0x20
- 0xfffffe0009837f78: autibsppc 0xfffffe0009837f4c
+ 0xfffffe0009819948: autibsppc 0xfffffe000981991c
  0xfffffe0009837f88: ldp x20, x19, [sp], #0x20
- 0xfffffe0009837f8c: autibsppc 0xfffffe0009837f4c
+ 0xfffffe000981995c: autibsppc 0xfffffe000981991c
```
##### `0xfffffe00098390fc` → `0xfffffe000981aacc` (416 → 416 instrs — refs: 'SMMU', 'DART', ' after shutdown')
```diff
  0xfffffe000983941c: add sp, sp, #0xc0
- 0xfffffe0009839420: retabsppc 0xfffffe0009839100
+ 0xfffffe000981adf0: retabsppc 0xfffffe000981aad0
  0xfffffe0009839454: ldrsw x16, [x17, x16, lsl #2]
- 0xfffffe0009839458: adr x17, 0xfffffe0009839458
+ 0xfffffe000981ae28: adr x17, 0xfffffe000981ae28
```
##### `0xfffffe000983b710` → `0xfffffe000981d0e0` (44 → 44 instrs)
```diff
  0xfffffe000983b7a4: ldp x20, x19, [sp], #0x20
- 0xfffffe000983b7a8: retabsppc 0xfffffe000983b714
+ 0xfffffe000981d178: retabsppc 0xfffffe000981d0e4
  0xfffffe000983b7b4: ldp x20, x19, [sp], #0x20
- 0xfffffe000983b7b8: autibsppc 0xfffffe000983b714
+ 0xfffffe000981d188: autibsppc 0xfffffe000981d0e4
```
##### `0xfffffe0009831130` → `0xfffffe0009812b00` (19 → 19 instrs — refs: 'AppleT8110DART')
```diff
  0xfffffe0009831174: ldp x29, x30, [sp], #0x10
- 0xfffffe0009831178: retabsppc 0xfffffe0009831134
+ 0xfffffe0009812b48: retabsppc 0xfffffe0009812b04
```
##### `0xfffffe0009831184` → `0xfffffe0009812b54` (14 → 14 instrs)
```diff
  0xfffffe00098311b4: ldp x29, x30, [sp], #0x10
- 0xfffffe00098311b8: retabsppc 0xfffffe0009831188
+ 0xfffffe0009812b88: retabsppc 0xfffffe0009812b58
```
##### `0xfffffe00098311bc` → `0xfffffe0009812b8c` (14 → 14 instrs)
```diff
  0xfffffe00098311ec: ldp x29, x30, [sp], #0x10
- 0xfffffe00098311f0: retabsppc 0xfffffe00098311c0
+ 0xfffffe0009812bc0: retabsppc 0xfffffe0009812b90
```
##### `0xfffffe0009831204` → `0xfffffe0009812bd4` (15 → 15 instrs)
```diff
  0xfffffe0009831234: ldp x20, x19, [sp], #0x20
- 0xfffffe0009831238: autibsppc 0xfffffe0009831208
+ 0xfffffe0009812c08: autibsppc 0xfffffe0009812bd8
```
##### `0xfffffe0009831268` → `0xfffffe0009812c38` (19 → 19 instrs — refs: 'AppleT8110DART')
```diff
  0xfffffe00098312ac: ldp x29, x30, [sp], #0x10
- 0xfffffe00098312b0: retabsppc 0xfffffe000983126c
+ 0xfffffe0009812c80: retabsppc 0xfffffe0009812c3c
```
##### `0xfffffe00098312b4` → `0xfffffe0009812c84` (27 → 27 instrs)
```diff
  0xfffffe0009831318: ldp x20, x19, [sp], #0x20
- 0xfffffe000983131c: retabsppc 0xfffffe00098312b8
+ 0xfffffe0009812cec: retabsppc 0xfffffe0009812c88
```
##### `0xfffffe0009831334` → `0xfffffe0009812d04` (23 → 23 instrs)
```diff
  0xfffffe0009831388: ldp x20, x19, [sp], #0x20
- 0xfffffe000983138c: retabsppc 0xfffffe0009831338
+ 0xfffffe0009812d5c: retabsppc 0xfffffe0009812d08
```
##### `0xfffffe0009831390` → `0xfffffe0009812d60` (23 → 23 instrs)
```diff
  0xfffffe00098313e4: ldp x20, x19, [sp], #0x20
- 0xfffffe00098313e8: retabsppc 0xfffffe0009831394
+ 0xfffffe0009812db8: retabsppc 0xfffffe0009812d64
```
##### `0xfffffe00098313ec` → `0xfffffe0009812dbc` (638 → 638 instrs — refs: 'start', 'AppleT8110DART', '(%s) %s::%s: Full state capture log option ignored -- requir')
```diff
  0xfffffe0009831cfc: ldp x28, x27, [sp], #0x60
- 0xfffffe0009831d00: retabsppc 0xfffffe00098313f0
+ 0xfffffe00098136d0: retabsppc 0xfffffe0009812dc0
```
##### `0xfffffe0009831de4` → `0xfffffe00098137b4` (1034 → 1034 instrs — refs: 'sids', 'bypass', 'bypass-address')
```diff
  0xfffffe0009832ce4: add sp, sp, #0x60
- 0xfffffe0009832ce8: retabsppc 0xfffffe0009831de8
+ 0xfffffe00098146b8: retabsppc 0xfffffe00098137b8
```
##### `0xfffffe0009832e0c` → `0xfffffe00098147dc` (1446 → 1446 instrs — refs: 'protection-granularity', 'vm-size', 'vm-base')
```diff
  0xfffffe000983415c: add sp, sp, #0x150
- 0xfffffe0009834160: retabsppc 0xfffffe0009832e10
+ 0xfffffe0009815b30: retabsppc 0xfffffe00098147e0
```
##### `0xfffffe00098344a4` → `0xfffffe0009815e74` (152 → 152 instrs — refs: 'dart-tunables-instance-%d', '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe00098346bc: add sp, sp, #0x90
- 0xfffffe00098346c0: retabsppc 0xfffffe00098344a8
+ 0xfffffe0009816090: retabsppc 0xfffffe0009815e78
```
##### `0xfffffe0009834778` → `0xfffffe0009816148` (95 → 95 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe00098348b0: add sp, sp, #0x60
- 0xfffffe00098348b4: retabsppc 0xfffffe000983477c
+ 0xfffffe0009816284: retabsppc 0xfffffe000981614c
```
##### `0xfffffe00098348f4` → `0xfffffe00098162c4` (599 → 599 instrs — refs: 'dual-vc-llt-workaround-%d', 'filter-data-instance-%d', 'dapf-instance-%d')
```diff
  0xfffffe00098350bc: ldp x28, x27, [sp], #0x60
- 0xfffffe00098350c0: retabsppc 0xfffffe00098348f8
+ 0xfffffe0009816a90: retabsppc 0xfffffe00098162c8
```
##### `0xfffffe0009835250` → `0xfffffe0009816c20` (128 → 128 instrs — refs: 'clock-protection-slice-index', 'dart-ungang-shared-ps', '/AppleT8110DART.cpp')
```diff
  0xfffffe0009835410: add sp, sp, #0x50
- 0xfffffe0009835414: retabsppc 0xfffffe0009835254
+ 0xfffffe0009816de4: retabsppc 0xfffffe0009816c24
```
##### `0xfffffe0009835450` → `0xfffffe0009816e20` (72 → 72 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000983552c: add sp, sp, #0x50
- 0xfffffe0009835530: retabsppc 0xfffffe0009835454
+ 0xfffffe0009816f00: retabsppc 0xfffffe0009816e24
```
##### `0xfffffe0009835584` → `0xfffffe0009816f54` (25 → 25 instrs)
```diff
  0xfffffe00098355dc: ldp x22, x21, [sp], #0x30
- 0xfffffe00098355e0: autibsppc 0xfffffe0009835584
+ 0xfffffe0009816fb0: autibsppc 0xfffffe0009816f54
```
##### `0xfffffe0009835704` → `0xfffffe00098170d4` (255 → 255 instrs — refs: '_prepareForPowerDown', 'AppleT8110DART', '(%s) %s::%s: TLIMITs clamped. Client reset required!\n')
```diff
  0xfffffe0009835a48: add sp, sp, #0xb0
- 0xfffffe0009835a4c: retabsppc 0xfffffe0009835708
+ 0xfffffe000981741c: retabsppc 0xfffffe00098170d8
```
##### `0xfffffe0009835b00` → `0xfffffe00098174d0` (28 → 28 instrs)
```diff
  0xfffffe0009835b68: ldp x22, x21, [sp], #0x30
- 0xfffffe0009835b6c: retabsppc 0xfffffe0009835b04
+ 0xfffffe000981753c: retabsppc 0xfffffe00098174d4
```
##### `0xfffffe0009835b70` → `0xfffffe0009817540` (53 → 53 instrs)
```diff
  0xfffffe0009835c3c: ldp x20, x19, [sp], #0x20
- 0xfffffe0009835c40: retabsppc 0xfffffe0009835b74
+ 0xfffffe0009817610: retabsppc 0xfffffe0009817544
```
##### `0xfffffe0009835c44` → `0xfffffe0009817614` (85 → 85 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009835d60: add sp, sp, #0x50
- 0xfffffe0009835d64: retabsppc 0xfffffe0009835c48
+ 0xfffffe0009817734: retabsppc 0xfffffe0009817618
```
##### `0xfffffe0009835fdc` → `0xfffffe00098179ac` (74 → 74 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe00098360b4: add sp, sp, #0x60
- 0xfffffe00098360b8: retabsppc 0xfffffe0009835fe0
+ 0xfffffe0009817a88: retabsppc 0xfffffe00098179b0
```
##### `0xfffffe0009836104` → `0xfffffe0009817ad4` (168 → 168 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009836360: add sp, sp, #0x60
- 0xfffffe0009836364: retabsppc 0xfffffe0009836108
+ 0xfffffe0009817d34: retabsppc 0xfffffe0009817ad8
```
##### `0xfffffe00098363a4` → `0xfffffe0009817d74` (90 → 90 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe00098364d4: add sp, sp, #0x50
- 0xfffffe00098364d8: retabsppc 0xfffffe00098363a8
+ 0xfffffe0009817ea8: retabsppc 0xfffffe0009817d78
```
##### `0xfffffe000983650c` → `0xfffffe0009817edc` (109 → 109 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffe0009836648: add sp, sp, #0x60
- 0xfffffe000983664c: retabsppc 0xfffffe0009836510
+ 0xfffffe000981801c: retabsppc 0xfffffe0009817ee0
```
##### `0xfffffe00098366c0` → `0xfffffe0009818090` (140 → 140 instrs — refs: 'AppleT8110DART.cpp', '"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d', '/AppleT8110DART.cpp')
```diff
  0xfffffe0009836890: add sp, sp, #0x60
- 0xfffffe0009836894: retabsppc 0xfffffe00098366c4
+ 0xfffffe0009818264: retabsppc 0xfffffe0009818094
```
##### `0xfffffe00098368f0` → `0xfffffe00098182c0` (43 → 43 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffe000983694c: add sp, sp, #0x30
- 0xfffffe0009836950: retabsppc 0xfffffe00098368f4
+ 0xfffffe0009818320: retabsppc 0xfffffe00098182c4
```
##### `0xfffffe00098369b0` → `0xfffffe0009818380` (35 → 35 instrs)
```diff
  0xfffffe0009836a34: ldp x20, x19, [sp], #0x20
- 0xfffffe0009836a38: retabsppc 0xfffffe00098369b4
+ 0xfffffe0009818408: retabsppc 0xfffffe0009818384
```
##### `0xfffffe0009836a3c` → `0xfffffe000981840c` (31 → 31 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009836a8c: add sp, sp, #0x40
- 0xfffffe0009836a90: retabsppc 0xfffffe0009836a40
+ 0xfffffe0009818460: retabsppc 0xfffffe0009818410
```
##### `0xfffffe0009836ab8` → `0xfffffe0009818488` (154 → 154 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009836ce8: add sp, sp, #0x50
- 0xfffffe0009836cec: retabsppc 0xfffffe0009836abc
+ 0xfffffe00098186bc: retabsppc 0xfffffe000981848c
```
##### `0xfffffe0009836e34` → `0xfffffe0009818804` (40 → 40 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009836e9c: add sp, sp, #0x40
- 0xfffffe0009836ea0: autibsppc 0xfffffe0009836e38
+ 0xfffffe0009818870: autibsppc 0xfffffe0009818808
```
##### `0xfffffe0009836ed4` → `0xfffffe00098188a4` (144 → 144 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0009837090: add sp, sp, #0x90
- 0xfffffe0009837094: retabsppc 0xfffffe0009836ed8
+ 0xfffffe0009818a64: retabsppc 0xfffffe00098188a8
```
##### `0xfffffe0009837178` → `0xfffffe0009818b48` (177 → 177 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0009837394: add sp, sp, #0xa0
- 0xfffffe0009837398: retabsppc 0xfffffe000983717c
+ 0xfffffe0009818d68: retabsppc 0xfffffe0009818b4c
```
##### `0xfffffe000983743c` → `0xfffffe0009818e0c` (189 → 189 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffe0009837630: add sp, sp, #0xd0
- 0xfffffe0009837634: retabsppc 0xfffffe0009837440
+ 0xfffffe0009819004: retabsppc 0xfffffe0009818e10
```
##### `0xfffffe0009837730` → `0xfffffe0009819100` (110 → 110 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0009837870: add sp, sp, #0x60
- 0xfffffe0009837874: retabsppc 0xfffffe0009837734
+ 0xfffffe0009819244: retabsppc 0xfffffe0009819104
```
</details>

## `com.apple.driver.AudioSharedDARTMapperProxy` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe0007ddb490` → `0xfffffe0007dd16d0`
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
| `0xfffffe000aaf66f0` | `0xfffffe000aa82170` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000aaf6744` | `0xfffffe000aa821c4` | `15 → 15` | `1` | — |
| `0xfffffe000aaf6780` | `0xfffffe000aa82200` | `15 → 15` | `1` | — |
| `0xfffffe000aaf67bc` | `0xfffffe000aa8223c` | `38 → 38` | `1` | — |
| `0xfffffe000aaf6854` | `0xfffffe000aa822d4` | `38 → 38` | `1` | — |
| `0xfffffe000aaf68ec` | `0xfffffe000aa8236c` | `15 → 15` | `1` | — |
| `0xfffffe000aaf6950` | `0xfffffe000aa823d0` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000aaf699c` | `0xfffffe000aa8241c` | `28 → 28` | `1` | — |
| `0xfffffe000aaf6a20` | `0xfffffe000aa824a0` | `24 → 24` | `1` | — |
| `0xfffffe000aaf6a80` | `0xfffffe000aa82500` | `24 → 24` | `1` | — |
| `0xfffffe000aaf6ae0` | `0xfffffe000aa82560` | `156 → 156` | `1` | — |
| `0xfffffe000aaf6d50` | `0xfffffe000aa827d0` | `56 → 56` | `1` | — |
| `0xfffffe000aaf6e30` | `0xfffffe000aa828b0` | `106 → 106` | `1` | — |
| `0xfffffe000aaf6fd8` | `0xfffffe000aa82a58` | `21 → 21` | `1` | — |
| `0xfffffe000aaf7050` | `0xfffffe000aa82ad0` | `21 → 21` | `1` | — |
| `0xfffffe000aaf70a4` | `0xfffffe000aa82b24` | `18 → 18` | `1` | — |
| `0xfffffe000aaf70ec` | `0xfffffe000aa82b6c` | `15 → 15` | `1` | — |
| `0xfffffe000aaf7130` | `0xfffffe000aa82bb0` | `21 → 21` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000aaf7194` | `0xfffffe000aa82c14` | `7 → 7` | `1` | `/Library/Caches/com.apple.xbs/C80A3354-E76F-4683-ACEB-2870843A3E…`, `/Library/Caches/com.apple.xbs/3EC75FF0-2A04-4C80-98B5-2476C83B4F…` |
| `0xfffffe000aaf71e0` | `0xfffffe000aa82c60` | `51 → 51` | `1` | — |
| `0xfffffe000aaf72ac` | `0xfffffe000aa82d2c` | `65 → 65` | `1` | — |
| `0xfffffe000aaf779c` | `0xfffffe000aa8321c` | `230 → 230` | `1` | — |
| `0xfffffe000aaf7ea8` | `0xfffffe000aa83928` | `210 → 210` | `1` | — |
| `0xfffffe000aaf81f0` | `0xfffffe000aa83c70` | `210 → 210` | `1` | — |
| `0xfffffe000aaf8538` | `0xfffffe000aa83fb8` | `22 → 22` | `1` | — |
| `0xfffffe000aaf8590` | `0xfffffe000aa84010` | `29 → 29` | `1` | — |
| `0xfffffe000aaf8620` | `0xfffffe000aa840a0` | `11 → 11` | `1` | — |
| `0xfffffe000aaf864c` | `0xfffffe000aa840cc` | `47 → 47` | `1` | — |
| `0xfffffe000aaf8708` | `0xfffffe000aa84188` | `407 → 407` | `1` | — |
| `0xfffffe000aaf8d64` | `0xfffffe000aa847e4` | `174 → 174` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aaf901c` | `0xfffffe000aa84a9c` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aaf92ac` | `0xfffffe000aa84d2c` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aaf9548` | `0xfffffe000aa84fc8` | `139 → 139` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aaf9774` | `0xfffffe000aa851f4` | `152 → 152` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000aaf9ae0` | `0xfffffe000aa85560` | `151 → 151` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aaf9d3c` | `0xfffffe000aa857bc` | `170 → 170` | `1` | — |
| `0xfffffe000aaf9ff0` | `0xfffffe000aa85a70` | `95 → 95` | `1` | — |
| `0xfffffe000aafa16c` | `0xfffffe000aa85bec` | `115 → 115` | `1` | — |
| `0xfffffe000aafa344` | `0xfffffe000aa85dc4` | `93 → 93` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aafa4b8` | `0xfffffe000aa85f38` | `102 → 102` | `1` | — |
| `0xfffffe000aafa650` | `0xfffffe000aa860d0` | `57 → 57` | `1` | — |
| `0xfffffe000aafa734` | `0xfffffe000aa861b4` | `285 → 285` | `1` | — |
| `0xfffffe000aafaba8` | `0xfffffe000aa86628` | `145 → 145` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aafadec` | `0xfffffe000aa8686c` | `90 → 90` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000aafaf60` | `0xfffffe000aa869e0` | `142 → 142` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aafb198` | `0xfffffe000aa86c18` | `89 → 89` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000aafb308` | `0xfffffe000aa86d88` | `64 → 64` | `1` | — |
| `0xfffffe000aafb408` | `0xfffffe000aa86e88` | `89 → 89` | `1` | — |
| `0xfffffe000aafb56c` | `0xfffffe000aa86fec` | `102 → 102` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aafb704` | `0xfffffe000aa87184` | `101 → 101` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000aafb898` | `0xfffffe000aa87318` | `81 → 81` | `1` | — |
| `0xfffffe000aafbac8` | `0xfffffe000aa87548` | `26 → 26` | `1` | `started` |
| `0xfffffe000aafbb30` | `0xfffffe000aa875b0` | `24 → 24` | `1` | `ret = ret == 0 ` |
| `0xfffffe000aafbb90` | `0xfffffe000aa87610` | `25 → 25` | `1` | `ret = ret == 0 ` |
| `0xfffffe000aafbbf4` | `0xfffffe000aa87674` | `26 → 26` | `1` | `!((mExclaveCommsEndpoint) == nullptr)` |
| `0xfffffe000aafbc5c` | `0xfffffe000aa876dc` | `26 → 26` | `1` | `!((mWorkLoop) == nullptr)` |
| `0xfffffe000aafbcc4` | `0xfffffe000aa87744` | `26 → 26` | `1` | `!((provider) == nullptr)` |
| `0xfffffe000aafbd2c` | `0xfffffe000aa877ac` | `26 → 26` | `1` | `ret = ret == 0 ` |
| `0xfffffe000aafbd94` | `0xfffffe000aa87814` | `26 → 26` | `1` | `ret = ret == 0 ` |

<details>
<summary><i>View normalized instruction diffs (top 40 of 59)</i></summary>

##### `0xfffffe000aaf66f0` → `0xfffffe000aa82170` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000aaf6734: ldp x29, x30, [sp], #0x10
- 0xfffffe000aaf6738: retabsppc 0xfffffe000aaf66f4
+ 0xfffffe000aa821b8: retabsppc 0xfffffe000aa82174
```
##### `0xfffffe000aaf6744` → `0xfffffe000aa821c4` (15 → 15 instrs)
```diff
  0xfffffe000aaf6778: ldp x29, x30, [sp], #0x10
- 0xfffffe000aaf677c: retabsppc 0xfffffe000aaf6748
+ 0xfffffe000aa821fc: retabsppc 0xfffffe000aa821c8
```
##### `0xfffffe000aaf6780` → `0xfffffe000aa82200` (15 → 15 instrs)
```diff
  0xfffffe000aaf67b4: ldp x29, x30, [sp], #0x10
- 0xfffffe000aaf67b8: retabsppc 0xfffffe000aaf6784
+ 0xfffffe000aa82238: retabsppc 0xfffffe000aa82204
```
##### `0xfffffe000aaf67bc` → `0xfffffe000aa8223c` (38 → 38 instrs)
```diff
  0xfffffe000aaf6848: ldp x20, x19, [sp], #0x20
- 0xfffffe000aaf684c: autibsppc 0xfffffe000aaf67c0
+ 0xfffffe000aa822cc: autibsppc 0xfffffe000aa82240
```
##### `0xfffffe000aaf6854` → `0xfffffe000aa822d4` (38 → 38 instrs)
```diff
  0xfffffe000aaf68e0: ldp x20, x19, [sp], #0x20
- 0xfffffe000aaf68e4: autibsppc 0xfffffe000aaf6858
+ 0xfffffe000aa82364: autibsppc 0xfffffe000aa822d8
```
##### `0xfffffe000aaf68ec` → `0xfffffe000aa8236c` (15 → 15 instrs)
```diff
  0xfffffe000aaf691c: ldp x20, x19, [sp], #0x20
- 0xfffffe000aaf6920: autibsppc 0xfffffe000aaf68f0
+ 0xfffffe000aa823a0: autibsppc 0xfffffe000aa82370
```
##### `0xfffffe000aaf6950` → `0xfffffe000aa823d0` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000aaf6994: ldp x29, x30, [sp], #0x10
- 0xfffffe000aaf6998: retabsppc 0xfffffe000aaf6954
+ 0xfffffe000aa82418: retabsppc 0xfffffe000aa823d4
```
##### `0xfffffe000aaf699c` → `0xfffffe000aa8241c` (28 → 28 instrs)
```diff
  0xfffffe000aaf6a04: ldp x20, x19, [sp], #0x20
- 0xfffffe000aaf6a08: retabsppc 0xfffffe000aaf69a0
+ 0xfffffe000aa82488: retabsppc 0xfffffe000aa82420
```
##### `0xfffffe000aaf6a20` → `0xfffffe000aa824a0` (24 → 24 instrs)
```diff
  0xfffffe000aaf6a78: ldp x20, x19, [sp], #0x20
- 0xfffffe000aaf6a7c: retabsppc 0xfffffe000aaf6a24
+ 0xfffffe000aa824fc: retabsppc 0xfffffe000aa824a4
```
##### `0xfffffe000aaf6a80` → `0xfffffe000aa82500` (24 → 24 instrs)
```diff
  0xfffffe000aaf6ad8: ldp x20, x19, [sp], #0x20
- 0xfffffe000aaf6adc: retabsppc 0xfffffe000aaf6a84
+ 0xfffffe000aa8255c: retabsppc 0xfffffe000aa82504
```
##### `0xfffffe000aaf6ae0` → `0xfffffe000aa82560` (156 → 156 instrs)
```diff
  0xfffffe000aaf6d48: add sp, sp, #0x40
- 0xfffffe000aaf6d4c: retabsppc 0xfffffe000aaf6ae4
+ 0xfffffe000aa827cc: retabsppc 0xfffffe000aa82564
```
##### `0xfffffe000aaf6d50` → `0xfffffe000aa827d0` (56 → 56 instrs)
```diff
  0xfffffe000aaf6e28: add sp, sp, #0xa0
- 0xfffffe000aaf6e2c: retabsppc 0xfffffe000aaf6d54
+ 0xfffffe000aa828ac: retabsppc 0xfffffe000aa827d4
```
##### `0xfffffe000aaf6e30` → `0xfffffe000aa828b0` (106 → 106 instrs)
```diff
  0xfffffe000aaf6fa8: add sp, sp, #0x70
- 0xfffffe000aaf6fac: retabsppc 0xfffffe000aaf6e34
+ 0xfffffe000aa82a2c: retabsppc 0xfffffe000aa828b4
```
##### `0xfffffe000aaf6fd8` → `0xfffffe000aa82a58` (21 → 21 instrs)
```diff
  0xfffffe000aaf7024: add sp, sp, #0x30
- 0xfffffe000aaf7028: retabsppc 0xfffffe000aaf6fdc
+ 0xfffffe000aa82aa8: retabsppc 0xfffffe000aa82a5c
```
##### `0xfffffe000aaf7050` → `0xfffffe000aa82ad0` (21 → 21 instrs)
```diff
  0xfffffe000aaf709c: add sp, sp, #0x30
- 0xfffffe000aaf70a0: retabsppc 0xfffffe000aaf7054
+ 0xfffffe000aa82b20: retabsppc 0xfffffe000aa82ad4
```
##### `0xfffffe000aaf70a4` → `0xfffffe000aa82b24` (18 → 18 instrs)
```diff
  0xfffffe000aaf70e0: ldp x20, x19, [sp], #0x20
- 0xfffffe000aaf70e4: autibsppc 0xfffffe000aaf70a8
+ 0xfffffe000aa82b64: autibsppc 0xfffffe000aa82b28
```
##### `0xfffffe000aaf70ec` → `0xfffffe000aa82b6c` (15 → 15 instrs)
```diff
  0xfffffe000aaf711c: ldp x20, x19, [sp], #0x20
- 0xfffffe000aaf7120: autibsppc 0xfffffe000aaf70f0
+ 0xfffffe000aa82ba0: autibsppc 0xfffffe000aa82b70
```
##### `0xfffffe000aaf7130` → `0xfffffe000aa82bb0` (21 → 21 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000aaf717c: ldp x29, x30, [sp], #0x10
- 0xfffffe000aaf7180: retabsppc 0xfffffe000aaf7134
+ 0xfffffe000aa82c00: retabsppc 0xfffffe000aa82bb4
```
##### `0xfffffe000aaf7194` → `0xfffffe000aa82c14` (7 → 7 instrs — refs: '/Library/Caches/com.apple.xbs/C80A3354-E76F-4683-ACEB-287084', '/Library/Caches/com.apple.xbs/3EC75FF0-2A04-4C80-98B5-2476C8')
```diff
  0xfffffe000aaf7198: adrp x8, 0xfffffe0007ddb000
- 0xfffffe000aaf719c: add x8, x8, #0xb8a
+ 0xfffffe000aa82c1c: add x8, x8, #0xdca
```
##### `0xfffffe000aaf71e0` → `0xfffffe000aa82c60` (51 → 51 instrs)
```diff
  0xfffffe000aaf72a0: add sp, sp, #0xf0
- 0xfffffe000aaf72a4: retabsppc 0xfffffe000aaf71e4
+ 0xfffffe000aa82d24: retabsppc 0xfffffe000aa82c64
```
##### `0xfffffe000aaf72ac` → `0xfffffe000aa82d2c` (65 → 65 instrs)
```diff
  0xfffffe000aaf73a4: add sp, sp, #0x110
- 0xfffffe000aaf73a8: retabsppc 0xfffffe000aaf72b0
+ 0xfffffe000aa82e28: retabsppc 0xfffffe000aa82d30
```
##### `0xfffffe000aaf779c` → `0xfffffe000aa8321c` (230 → 230 instrs)
```diff
  0xfffffe000aaf7b24: add sp, sp, #0x150
- 0xfffffe000aaf7b28: retabsppc 0xfffffe000aaf77a0
+ 0xfffffe000aa835a8: retabsppc 0xfffffe000aa83220
```
##### `0xfffffe000aaf7ea8` → `0xfffffe000aa83928` (210 → 210 instrs)
```diff
  0xfffffe000aaf81e0: add sp, sp, #0x130
- 0xfffffe000aaf81e4: retabsppc 0xfffffe000aaf7eac
+ 0xfffffe000aa83c64: retabsppc 0xfffffe000aa8392c
```
##### `0xfffffe000aaf81f0` → `0xfffffe000aa83c70` (210 → 210 instrs)
```diff
  0xfffffe000aaf8528: add sp, sp, #0x130
- 0xfffffe000aaf852c: retabsppc 0xfffffe000aaf81f4
+ 0xfffffe000aa83fac: retabsppc 0xfffffe000aa83c74
```
##### `0xfffffe000aaf8538` → `0xfffffe000aa83fb8` (22 → 22 instrs)
```diff
  0xfffffe000aaf8588: ldp x20, x19, [sp], #0x20
- 0xfffffe000aaf858c: retabsppc 0xfffffe000aaf853c
+ 0xfffffe000aa8400c: retabsppc 0xfffffe000aa83fbc
```
##### `0xfffffe000aaf8590` → `0xfffffe000aa84010` (29 → 29 instrs)
```diff
  0xfffffe000aaf85fc: ldp x22, x21, [sp], #0x30
- 0xfffffe000aaf8600: retabsppc 0xfffffe000aaf8594
+ 0xfffffe000aa84080: retabsppc 0xfffffe000aa84014
```
##### `0xfffffe000aaf8620` → `0xfffffe000aa840a0` (11 → 11 instrs)
```diff
  0xfffffe000aaf8644: add sp, sp, #0x20
- 0xfffffe000aaf8648: retabsppc 0xfffffe000aaf8624
+ 0xfffffe000aa840c8: retabsppc 0xfffffe000aa840a4
```
##### `0xfffffe000aaf864c` → `0xfffffe000aa840cc` (47 → 47 instrs)
```diff
  0xfffffe000aaf8700: add sp, sp, #0x60
- 0xfffffe000aaf8704: retabsppc 0xfffffe000aaf8650
+ 0xfffffe000aa84184: retabsppc 0xfffffe000aa840d0
```
##### `0xfffffe000aaf8708` → `0xfffffe000aa84188` (407 → 407 instrs)
```diff
  0xfffffe000aaf8d30: add sp, sp, #0xf0
- 0xfffffe000aaf8d34: retabsppc 0xfffffe000aaf870c
+ 0xfffffe000aa847b4: retabsppc 0xfffffe000aa8418c
```
##### `0xfffffe000aaf8d64` → `0xfffffe000aa847e4` (174 → 174 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aaf8ff0: add sp, sp, #0x60
- 0xfffffe000aaf8ff4: retabsppc 0xfffffe000aaf8d68
+ 0xfffffe000aa84a74: retabsppc 0xfffffe000aa847e8
```
##### `0xfffffe000aaf901c` → `0xfffffe000aa84a9c` (164 → 164 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aaf9280: add sp, sp, #0x60
- 0xfffffe000aaf9284: retabsppc 0xfffffe000aaf9020
+ 0xfffffe000aa84d04: retabsppc 0xfffffe000aa84aa0
```
##### `0xfffffe000aaf92ac` → `0xfffffe000aa84d2c` (164 → 164 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aaf9510: add sp, sp, #0x60
- 0xfffffe000aaf9514: retabsppc 0xfffffe000aaf92b0
+ 0xfffffe000aa84f94: retabsppc 0xfffffe000aa84d30
```
##### `0xfffffe000aaf9548` → `0xfffffe000aa84fc8` (139 → 139 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aaf9708: add sp, sp, #0x120
- 0xfffffe000aaf970c: retabsppc 0xfffffe000aaf954c
+ 0xfffffe000aa8518c: retabsppc 0xfffffe000aa84fcc
```
##### `0xfffffe000aaf9774` → `0xfffffe000aa851f4` (152 → 152 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffe000aaf9990: add sp, sp, #0x130
- 0xfffffe000aaf9994: retabsppc 0xfffffe000aaf9778
+ 0xfffffe000aa85414: retabsppc 0xfffffe000aa851f8
```
##### `0xfffffe000aaf9ae0` → `0xfffffe000aa85560` (151 → 151 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aaf9d00: add sp, sp, #0x120
- 0xfffffe000aaf9d04: retabsppc 0xfffffe000aaf9ae4
+ 0xfffffe000aa85784: retabsppc 0xfffffe000aa85564
```
##### `0xfffffe000aaf9d3c` → `0xfffffe000aa857bc` (170 → 170 instrs)
```diff
  0xfffffe000aaf9fc0: add sp, sp, #0x140
- 0xfffffe000aaf9fc4: retabsppc 0xfffffe000aaf9d40
+ 0xfffffe000aa85a44: retabsppc 0xfffffe000aa857c0
```
##### `0xfffffe000aaf9ff0` → `0xfffffe000aa85a70` (95 → 95 instrs)
```diff
  0xfffffe000aafa158: add sp, sp, #0xf0
- 0xfffffe000aafa15c: retabsppc 0xfffffe000aaf9ff4
+ 0xfffffe000aa85bdc: retabsppc 0xfffffe000aa85a74
```
##### `0xfffffe000aafa16c` → `0xfffffe000aa85bec` (115 → 115 instrs)
```diff
  0xfffffe000aafa32c: add sp, sp, #0x160
- 0xfffffe000aafa330: retabsppc 0xfffffe000aafa170
+ 0xfffffe000aa85db0: retabsppc 0xfffffe000aa85bf0
```
##### `0xfffffe000aafa344` → `0xfffffe000aa85dc4` (93 → 93 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aafa48c: add sp, sp, #0x120
- 0xfffffe000aafa490: retabsppc 0xfffffe000aafa348
+ 0xfffffe000aa85f10: retabsppc 0xfffffe000aa85dc8
```
##### `0xfffffe000aafa4b8` → `0xfffffe000aa85f38` (102 → 102 instrs)
```diff
  0xfffffe000aafa63c: add sp, sp, #0x110
- 0xfffffe000aafa640: retabsppc 0xfffffe000aafa4bc
+ 0xfffffe000aa860c0: retabsppc 0xfffffe000aa85f3c
```
</details>

## `com.apple.driver.IODARTFamily` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe00079fbe80` → `0xfffffe00079f24a0`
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
| `0xfffffe000a1ee5fc` | `0xfffffe000a17b05c` | `116 → 119` | `15` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a1e8070` | `0xfffffe000a174ad0` | `280 → 280` | `7` | — |
| `0xfffffe000a1ef1ac` | `0xfffffe000a17bc18` | `429 → 429` | `7` | `_iovmAllocDMACommand`, `IODARTMapper`, `(%s) %s::%s: Zero-length IODC %p at offset 0x%llx\n`, `(%s) %s::%s: VM Space not found for remap %#x\n`, +3 more |
| `0xfffffe000a1f0474` | `0xfffffe000a17cee0` | `189 → 189` | `7` | `_addBatchSegment`, `IODARTMapper`, `(%s) %s::%s: Failed to increase batch segment allocation, max se…`, `/IODARTMapper.cpp`, +2 more |
| `0xfffffe000a1f0d38` | `0xfffffe000a17d7a4` | `191 → 191` | `7` | `_iovmFreeDMACommand`, `IODARTMapper`, `(%s) %s::%s: _iomdCacheReclaimImmediate() failed!\n`, `/IODARTMapper.cpp`, +2 more |
| `0xfffffe000a1f16d8` | `0xfffffe000a17e144` | `237 → 237` | `7` | `iommu-parent`, `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed`, +2 more |
| `0xfffffe000a1ee128` | `0xfffffe000a17ab88` | `186 → 186` | `6` | `_iovmFree`, `IODARTMapper`, `(%s) %s::%s: mapper has no allocations\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a1f2d78` | `0xfffffe000a17f7e4` | `375 → 375` | `6` | `callPlatformFunction`, `IODARTMapper`, `(%s) %s::%s: passed object %p is not IODARTVMAllocator\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a1eebc8` | `0xfffffe000a17b634` | `377 → 377` | `5` | `iovmMapMemory`, `IODARTMapper`, `(%s) %s::%s: Rejecting map request iodc=%p, iomd=%p, seglength=0…`, `(%s) %s::%s: Map request failed (0x%08x) iodc=%p, iomd=%p, lengt…`, +2 more |
| `0xfffffe000a1eb830` | `0xfffffe000a178290` | `171 → 171` | `4` | `IODARTMapper.cpp`, `"%s: Mapper not registered: 0x%08x" @%s:%d`, `iommu-dart-translation`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a1f0768` | `0xfffffe000a17d1d4` | `141 → 141` | `4` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a1f0a04` | `0xfffffe000a17d470` | `205 → 205` | `4` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a1eea78` | `0xfffffe000a17b4e4` | `78 → 78` | `3` | `_iomdCacheReclaimStop`, `IODARTMapper`, `(%s) %s::%s: result=%d,_reclaimScheduled=%d\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a1ef860` | `0xfffffe000a17c2cc` | `328 → 328` | `3` | `_iovmAlloc`, `IODARTMapper`, `(%s) %s::%s: allocation request for inactive DART: %d pages IODC…`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a1efda0` | `0xfffffe000a17c80c` | `437 → 437` | `3` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a1f1034` | `0xfffffe000a17daa0` | `112 → 112` | `3` | `_iovmFree`, `IODARTMapper`, `(%s) %s::%s: free request at 0x%08x has different number of clie…`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a1f127c` | `0xfffffe000a17dce8` | `72 → 72` | `3` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a1f2648` | `0xfffffe000a17f0b4` | `89 → 89` | `3` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a1f3354` | `0xfffffe000a17fdc0` | `822 → 822` | `3` | `iommu-parent`, `NewIODARTMapper`, `IODARTMapper`, `(%s) %s::%s: %s: device %p already has an iommu-parent %p\n`, +19 more |
| `0xfffffe000a1e8f10` | `0xfffffe000a175970` | `30 → 30` | `2` | — |
| `0xfffffe000a1ec420` | `0xfffffe000a178e80` | `123 → 123` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed`, `_findVMSpace`, `IODARTMapper`, +3 more |
| `0xfffffe000a1edf40` | `0xfffffe000a17a9a0` | `95 → 95` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a1ee4f4` | `0xfffffe000a17af54` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a1ee578` | `0xfffffe000a17afd8` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a1f1cac` | `0xfffffe000a17e718` | `97 → 97` | `2` | `IODARTMapper.cpp`, `"%s: Request begin/end (0x%llx/0x%llx) not page aligned" @%s:%d` |
| `0xfffffe000a1f1e30` | `0xfffffe000a17e89c` | `147 → 147` | `2` | `_iovmInsertBatch`, `IODARTMapper`, `(%s) %s::%s: VM insert does not fit in VM Space %p - vsPageCount…`, `(%s) %s::%s: No VMSpace found for startAddress(%p)\n`, +2 more |
| `0xfffffe000a1f207c` | `0xfffffe000a17eae8` | `140 → 140` | `2` | `_findVMSpaceReserved`, `IODARTMapper`, `(%s) %s::%s: Allocated %d pages from page 0x%x in reserved DVA r…`, `(%s) %s::%s: Failed to allocate %d pages from page 0x%x in reser…`, +2 more |
| `0xfffffe000a1f22ac` | `0xfffffe000a17ed18` | `90 → 90` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a1f294c` | `0xfffffe000a17f3b8` | `152 → 152` | `2` | `_setParameter`, `IODARTMapper`, `(%s) %s::%s: Logging options changed: 0x%08X\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a1f41a8` | `0xfffffe000a180c14` | `32 → 32` | `2` | `IODARTMapper.cpp`, `"%s: dynamic mapper dictionary contains reserved '%s' property" …` |
| `0xfffffe000a1f7558` | `0xfffffe000a183fc4` | `388 → 388` | `2` | `retrieveVMLimits`, `externalMethod`, `IODARTMapperClient`, `(%s) %s::%s: GetAllocations: no structure or descriptor\n` |
| `0xfffffe000a1f93fc` | `0xfffffe000a185e68` | `26 → 26` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a1e5ef0` | `0xfffffe000a172950` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a1e5f44` | `0xfffffe000a1729a4` | `17 → 17` | `1` | `dead-mappings` |
| `0xfffffe000a1e5fa0` | `0xfffffe000a172a00` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a1e6024` | `0xfffffe000a172a84` | `367 → 367` | `1` | `dart-options`, `smmu-options`, `manual-availability`, `relaxed-rw-protections`, +12 more |
| `0xfffffe000a1e65e0` | `0xfffffe000a173040` | `31 → 31` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a1e665c` | `0xfffffe000a1730bc` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a1e67c0` | `0xfffffe000a173220` | `45 → 45` | `1` | — |
| `0xfffffe000a1e6874` | `0xfffffe000a1732d4` | `13 → 13` | `1` | — |
| `0xfffffe000a1e68c4` | `0xfffffe000a173324` | `39 → 39` | `1` | — |
| `0xfffffe000a1e6960` | `0xfffffe000a1733c0` | `60 → 60` | `1` | — |
| `0xfffffe000a1e6a50` | `0xfffffe000a1734b0` | `39 → 39` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a1e6b1c` | `0xfffffe000a17357c` | `209 → 209` | `1` | `pt-region-%d`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a1e6e60` | `0xfffffe000a1738c0` | `83 → 83` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a1e6fac` | `0xfffffe000a173a0c` | `77 → 77` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a1e70e0` | `0xfffffe000a173b40` | `109 → 109` | `1` | `%s(%d): L%u(%d) page table @ %p:\n`, `  %016llx`, `%s L%u(%d): %04X:`, `%s\n` |
| `0xfffffe000a1e7294` | `0xfffffe000a173cf4` | `50 → 50` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a1e735c` | `0xfffffe000a173dbc` | `648 → 648` | `1` | `real-time`, `l%u-tt-%u`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, +3 more |
| `0xfffffe000a1e7dc8` | `0xfffffe000a174828` | `57 → 57` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a1e7ef8` | `0xfffffe000a174958` | `43 → 43` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a1e7fc8` | `0xfffffe000a174a28` | `42 → 42` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a1e84d0` | `0xfffffe000a174f30` | `40 → 40` | `1` | — |
| `0xfffffe000a1e8588` | `0xfffffe000a174fe8` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a1e86ec` | `0xfffffe000a17514c` | `171 → 171` | `1` | `_errorHandlerUnregister`, `IODART`, `(%s) %s::%s: client_function=%p,%p clientObject=%p,%p clientOpti…`, `/IODART.cpp`, +1 more |
| `0xfffffe000a1e89d4` | `0xfffffe000a175434` | `13 → 13` | `1` | — |
| `0xfffffe000a1e8a08` | `0xfffffe000a175468` | `19 → 19` | `1` | — |
| `0xfffffe000a1e8adc` | `0xfffffe000a17553c` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a1e8b30` | `0xfffffe000a175590` | `14 → 14` | `1` | — |
| `0xfffffe000a1e8b68` | `0xfffffe000a1755c8` | `14 → 14` | `1` | — |
| … | … | … | … | _162 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 222)</i></summary>

##### `0xfffffe000a1ee5fc` → `0xfffffe000a17b05c` (116 → 119 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a1ee628: casalb w8, w10, [x9]
- 0xfffffe000a1ee62c: cbnz w8, 0xfffffe000a1ee788
+ 0xfffffe000a17b08c: cbnz w8, 0xfffffe000a17b1f4
  0xfffffe000a1ee728: cmp w9, #0x1
- 0xfffffe000a1ee72c: b.ne 0xfffffe000a1ee79c
+ 0xfffffe000a17b18c: b.ne 0xfffffe000a17b208
  0xfffffe000a1ee744: ldr w8, [x8, #0x8]
- 0xfffffe000a1ee748: tbnz w8, #0x1f, 0xfffffe000a1ee788
+ 0xfffffe000a17b1a8: tbnz w8, #0x1f, 0xfffffe000a17b1f4
  0xfffffe000a1ee75c: cmp w8, w9
- 0xfffffe000a1ee760: b.ne 0xfffffe000a1ee780
+ 0xfffffe000a17b1c0: b.ne 0xfffffe000a17b1ec
+ 0xfffffe000a17b1c4: mov x0, x19
+ 0xfffffe000a17b1c8: bl 0xfffffe000a17b294
+ 0xfffffe000a17b1cc: tbnz w0, #0x0, 0xfffffe000a17b1ec
  0xfffffe000a1ee778: ldrb w8, [x19, #0x1e0]
- 0xfffffe000a1ee77c: tbnz w8, #0x0, 0xfffffe000a1ee7a8
+ 0xfffffe000a17b1e8: tbnz w8, #0x0, 0xfffffe000a17b22c
  0xfffffe000a1ee794: add sp, sp, #0x50
- 0xfffffe000a1ee798: retabsppc 0xfffffe000a1ee600
+ 0xfffffe000a17b204: retabsppc 0xfffffe000a17b060
  0xfffffe000a1ee7a0: mov w9, #0x8a3
- 0xfffffe000a1ee7a4: b 0xfffffe000a1ee7b0
- 0xfffffe000a1ee7a8: ldr x8, [x19, #0xd8]
- 0xfffffe000a1ee7ac: mov w9, #0x8b4
  0xfffffe000a1ee7c8: bl 0xfffffe000a1f9abc
+ 0xfffffe000a17b22c: ldr x8, [x19, #0xd8]
+ 0xfffffe000a17b230: mov w9, #0x8b7
+ 0xfffffe000a17b234: b 0xfffffe000a17b210
```
##### `0xfffffe000a1e8070` → `0xfffffe000a174ad0` (280 → 280 instrs)
```diff
  0xfffffe000a1e811c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a1e8120: autibsppc 0xfffffe000a1e8074
+ 0xfffffe000a174b80: autibsppc 0xfffffe000a174ad4
  0xfffffe000a1e8168: ldp x26, x25, [sp], #0x50
- 0xfffffe000a1e816c: autibsppc 0xfffffe000a1e8074
+ 0xfffffe000a174bcc: autibsppc 0xfffffe000a174ad4
  0xfffffe000a1e81a0: ldp x26, x25, [sp], #0x50
- 0xfffffe000a1e81a4: retabsppc 0xfffffe000a1e8074
+ 0xfffffe000a174c04: retabsppc 0xfffffe000a174ad4
  0xfffffe000a1e828c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a1e8290: autibsppc 0xfffffe000a1e8074
+ 0xfffffe000a174cf0: autibsppc 0xfffffe000a174ad4
  0xfffffe000a1e8360: ldp x26, x25, [sp], #0x50
- 0xfffffe000a1e8364: autibsppc 0xfffffe000a1e8074
+ 0xfffffe000a174dc4: autibsppc 0xfffffe000a174ad4
  0xfffffe000a1e8408: ldp x26, x25, [sp], #0x50
- 0xfffffe000a1e840c: autibsppc 0xfffffe000a1e8074
+ 0xfffffe000a174e6c: autibsppc 0xfffffe000a174ad4
  0xfffffe000a1e84bc: ldp x26, x25, [sp], #0x50
- 0xfffffe000a1e84c0: autibsppc 0xfffffe000a1e8074
+ 0xfffffe000a174f20: autibsppc 0xfffffe000a174ad4
```
##### `0xfffffe000a1ef1ac` → `0xfffffe000a17bc18` (429 → 429 instrs — refs: '_iovmAllocDMACommand', 'IODARTMapper', '(%s) %s::%s: Zero-length IODC %p at offset 0x%llx\n')
```diff
  0xfffffe000a1ef238: add sp, sp, #0xe0
- 0xfffffe000a1ef23c: retabsppc 0xfffffe000a1ef1b0
+ 0xfffffe000a17bca8: retabsppc 0xfffffe000a17bc1c
  0xfffffe000a1ef4f4: ldr x8, [x19, #0xd8]
- 0xfffffe000a1ef4f8: mov w9, #0xc04
+ 0xfffffe000a17bf64: mov w9, #0xc07
  0xfffffe000a1ef7f4: ldr x8, [x19, #0xd8]
- 0xfffffe000a1ef7f8: mov w9, #0xb9a
+ 0xfffffe000a17c264: mov w9, #0xb9d
  0xfffffe000a1ef818: ldr x8, [x19, #0xd8]
- 0xfffffe000a1ef81c: mov w9, #0xb9c
+ 0xfffffe000a17c288: mov w9, #0xb9f
  0xfffffe000a1ef824: ldr x8, [x19, #0xd8]
- 0xfffffe000a1ef828: mov w9, #0xba0
+ 0xfffffe000a17c294: mov w9, #0xba3
  0xfffffe000a1ef848: ldr x8, [x19, #0xd8]
- 0xfffffe000a1ef84c: mov w9, #0xc02
+ 0xfffffe000a17c2b8: mov w9, #0xc05
  0xfffffe000a1ef854: ldr x8, [x19, #0xd8]
- 0xfffffe000a1ef858: mov w9, #0xc23
+ 0xfffffe000a17c2c4: mov w9, #0xc26
```
##### `0xfffffe000a1f0474` → `0xfffffe000a17cee0` (189 → 189 instrs — refs: '_addBatchSegment', 'IODARTMapper', '(%s) %s::%s: Failed to increase batch segment allocation, ma')
```diff
  0xfffffe000a1f05d8: ldr x8, [x19, #0xd8]
- 0xfffffe000a1f05dc: mov w9, #0xf74
+ 0xfffffe000a17d048: mov w9, #0xf77
  0xfffffe000a1f06f4: add sp, sp, #0x70
- 0xfffffe000a1f06f8: retabsppc 0xfffffe000a1f0478
+ 0xfffffe000a17d164: retabsppc 0xfffffe000a17cee4
  0xfffffe000a1f06fc: ldr x8, [x19, #0xd8]
- 0xfffffe000a1f0700: mov w9, #0xf58
+ 0xfffffe000a17d16c: mov w9, #0xf5b
  0xfffffe000a1f0708: ldr x8, [x19, #0xd8]
- 0xfffffe000a1f070c: mov w9, #0xf59
+ 0xfffffe000a17d178: mov w9, #0xf5c
  0xfffffe000a1f0714: ldr x8, [x19, #0xd8]
- 0xfffffe000a1f0718: mov w9, #0xf5a
+ 0xfffffe000a17d184: mov w9, #0xf5d
  0xfffffe000a1f0720: ldr x8, [x19, #0xd8]
- 0xfffffe000a1f0724: mov w9, #0xf5b
+ 0xfffffe000a17d190: mov w9, #0xf5e
  0xfffffe000a1f0744: ldr x8, [x19, #0xd8]
- 0xfffffe000a1f0748: mov w9, #0xf7b
+ 0xfffffe000a17d1b4: mov w9, #0xf7e
```
##### `0xfffffe000a1f0d38` → `0xfffffe000a17d7a4` (191 → 191 instrs — refs: '_iovmFreeDMACommand', 'IODARTMapper', '(%s) %s::%s: _iomdCacheReclaimImmediate() failed!\n')
```diff
  0xfffffe000a1f0d88: add sp, sp, #0x60
- 0xfffffe000a1f0d8c: retabsppc 0xfffffe000a1f0d3c
+ 0xfffffe000a17d7f8: retabsppc 0xfffffe000a17d7a8
  0xfffffe000a1f0ee8: ldr x8, [x19, #0xd8]
- 0xfffffe000a1f0eec: mov w9, #0xcd2
+ 0xfffffe000a17d958: mov w9, #0xcd5
  0xfffffe000a1f0fc8: ldr x8, [x19, #0xd8]
- 0xfffffe000a1f0fcc: mov w9, #0xc89
+ 0xfffffe000a17da38: mov w9, #0xc8c
  0xfffffe000a1f0fd4: ldr x8, [x19, #0xd8]
- 0xfffffe000a1f0fd8: mov w9, #0xc8d
+ 0xfffffe000a17da44: mov w9, #0xc90
  0xfffffe000a1f0ff8: ldr x8, [x19, #0xd8]
- 0xfffffe000a1f0ffc: mov w9, #0xca9
+ 0xfffffe000a17da68: mov w9, #0xcac
  0xfffffe000a1f1004: ldr x8, [x19, #0xd8]
- 0xfffffe000a1f1008: mov w9, #0xcaa
+ 0xfffffe000a17da74: mov w9, #0xcad
  0xfffffe000a1f1010: ldr x8, [x19, #0xd8]
- 0xfffffe000a1f1014: mov w9, #0xcab
+ 0xfffffe000a17da80: mov w9, #0xcae
```
##### `0xfffffe000a1f16d8` → `0xfffffe000a17e144` (237 → 237 instrs — refs: 'iommu-parent', '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a1f19f0: add sp, sp, #0x50
- 0xfffffe000a1f19f4: retabsppc 0xfffffe000a1f16dc
+ 0xfffffe000a17e460: retabsppc 0xfffffe000a17e148
  0xfffffe000a1f19f8: ldr x8, [x19, #0xd8]
- 0xfffffe000a1f19fc: mov w9, #0xd0e
+ 0xfffffe000a17e468: mov w9, #0xd11
  0xfffffe000a1f1a1c: ldr x8, [x19, #0xd8]
- 0xfffffe000a1f1a20: mov w9, #0xd16
+ 0xfffffe000a17e48c: mov w9, #0xd19
  0xfffffe000a1f1a28: ldr x8, [x19, #0xd8]
- 0xfffffe000a1f1a2c: mov w9, #0xd25
+ 0xfffffe000a17e498: mov w9, #0xd28
  0xfffffe000a1f1a34: ldr x8, [x19, #0xd8]
- 0xfffffe000a1f1a38: mov w9, #0xd2f
+ 0xfffffe000a17e4a4: mov w9, #0xd32
  0xfffffe000a1f1a40: ldr x8, [x19, #0xd8]
- 0xfffffe000a1f1a44: mov w9, #0xd32
+ 0xfffffe000a17e4b0: mov w9, #0xd35
  0xfffffe000a1f1a68: ldr w9, [x19, #0x110]
- 0xfffffe000a1f1a6c: mov w10, #0xcf6
+ 0xfffffe000a17e4d8: mov w10, #0xcf9
```
##### `0xfffffe000a1ee128` → `0xfffffe000a17ab88` (186 → 186 instrs — refs: '_iovmFree', 'IODARTMapper', '(%s) %s::%s: mapper has no allocations\n')
```diff
  0xfffffe000a1ee220: add sp, sp, #0x80
- 0xfffffe000a1ee224: retabsppc 0xfffffe000a1ee12c
+ 0xfffffe000a17ac84: retabsppc 0xfffffe000a17ab8c
  0xfffffe000a1ee3bc: ldr x8, [x19, #0xd8]
- 0xfffffe000a1ee3c0: mov w9, #0x100d
+ 0xfffffe000a17ae20: mov w9, #0x1010
  0xfffffe000a1ee3c8: ldr x8, [x19, #0xd8]
- 0xfffffe000a1ee3cc: mov w9, #0x100b
+ 0xfffffe000a17ae2c: mov w9, #0x100e
  0xfffffe000a1ee3ec: ldr x8, [x19, #0xd8]
- 0xfffffe000a1ee3f0: mov w9, #0x1032
+ 0xfffffe000a17ae50: mov w9, #0x1035
  0xfffffe000a1ee3f8: ldr x8, [x19, #0xd8]
- 0xfffffe000a1ee3fc: mov w9, #0x1051
+ 0xfffffe000a17ae5c: mov w9, #0x1054
  0xfffffe000a1ee404: ldr x8, [x19, #0xd8]
- 0xfffffe000a1ee408: mov w9, #0x1057
+ 0xfffffe000a17ae68: mov w9, #0x105a
```
##### `0xfffffe000a1f2d78` → `0xfffffe000a17f7e4` (375 → 375 instrs — refs: 'callPlatformFunction', 'IODARTMapper', '(%s) %s::%s: passed object %p is not IODARTVMAllocator\n')
```diff
  0xfffffe000a1f2fdc: add sp, sp, #0x90
- 0xfffffe000a1f2fe0: autibsppc 0xfffffe000a1f2d7c
+ 0xfffffe000a17fa4c: autibsppc 0xfffffe000a17f7e8
  0xfffffe000a1f3074: add sp, sp, #0x90
- 0xfffffe000a1f3078: autibsppc 0xfffffe000a1f2d7c
+ 0xfffffe000a17fae4: autibsppc 0xfffffe000a17f7e8
  0xfffffe000a1f3180: add sp, sp, #0x90
- 0xfffffe000a1f3184: retabsppc 0xfffffe000a1f2d7c
+ 0xfffffe000a17fbf0: retabsppc 0xfffffe000a17f7e8
  0xfffffe000a1f31c4: add sp, sp, #0x90
- 0xfffffe000a1f31c8: autibsppc 0xfffffe000a1f2d7c
+ 0xfffffe000a17fc34: autibsppc 0xfffffe000a17f7e8
  0xfffffe000a1f3324: ldr x8, [x20, #0xd8]
- 0xfffffe000a1f3328: mov w9, #0x1320
+ 0xfffffe000a17fd94: mov w9, #0x1323
  0xfffffe000a1f3330: ldr x8, [x20, #0xd8]
- 0xfffffe000a1f3334: mov w9, #0x13b4
+ 0xfffffe000a17fda0: mov w9, #0x13b7
```
##### `0xfffffe000a1eebc8` → `0xfffffe000a17b634` (377 → 377 instrs — refs: 'iovmMapMemory', 'IODARTMapper', '(%s) %s::%s: Rejecting map request iodc=%p, iomd=%p, segleng')
```diff
  0xfffffe000a1ef150: add sp, sp, #0x130
- 0xfffffe000a1ef154: retabsppc 0xfffffe000a1eebcc
+ 0xfffffe000a17bbc0: retabsppc 0xfffffe000a17b638
  0xfffffe000a1ef158: ldr x8, [x19, #0xd8]
- 0xfffffe000a1ef15c: mov w9, #0x976
+ 0xfffffe000a17bbc8: mov w9, #0x979
  0xfffffe000a1ef17c: ldr x8, [x19, #0xd8]
- 0xfffffe000a1ef180: mov w9, #0x9e2
+ 0xfffffe000a17bbec: mov w9, #0x9e5
  0xfffffe000a1ef188: ldr x8, [x19, #0xd8]
- 0xfffffe000a1ef18c: mov w9, #0x9e3
+ 0xfffffe000a17bbf8: mov w9, #0x9e6
  0xfffffe000a1ef194: ldr x8, [x19, #0xd8]
- 0xfffffe000a1ef198: mov w9, #0x990
+ 0xfffffe000a17bc04: mov w9, #0x993
```
##### `0xfffffe000a1eb830` → `0xfffffe000a178290` (171 → 171 instrs — refs: 'IODARTMapper.cpp', '"%s: Mapper not registered: 0x%08x" @%s:%d', 'iommu-dart-translation')
```diff
  0xfffffe000a1eb96c: ldr x8, [x19, #0xd8]
- 0xfffffe000a1eb970: mov w9, #0x12b6
+ 0xfffffe000a1783d0: mov w9, #0x12b9
  0xfffffe000a1ebaa4: add sp, sp, #0x80
- 0xfffffe000a1ebaa8: retabsppc 0xfffffe000a1eb834
+ 0xfffffe000a178508: retabsppc 0xfffffe000a178294
  0xfffffe000a1ebaac: ldr x8, [x19, #0xd8]
- 0xfffffe000a1ebab0: mov w9, #0x127f
+ 0xfffffe000a178510: mov w9, #0x1282
  0xfffffe000a1ebad0: ldr x8, [x19, #0xd8]
- 0xfffffe000a1ebad4: mov w9, #0x12aa
+ 0xfffffe000a178534: mov w9, #0x12ad
```
##### `0xfffffe000a1f0768` → `0xfffffe000a17d1d4` (141 → 141 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a1f08f0: add sp, sp, #0x70
- 0xfffffe000a1f08f4: retabsppc 0xfffffe000a1f076c
+ 0xfffffe000a17d360: retabsppc 0xfffffe000a17d1d8
  0xfffffe000a1f08f8: ldr x8, [x19, #0xd8]
- 0xfffffe000a1f08fc: mov w9, #0xf97
+ 0xfffffe000a17d368: mov w9, #0xf9a
  0xfffffe000a1f0904: ldr x8, [x19, #0xd8]
- 0xfffffe000a1f0908: mov w9, #0xf98
+ 0xfffffe000a17d374: mov w9, #0xf9b
  0xfffffe000a1f0910: ldr x8, [x19, #0xd8]
- 0xfffffe000a1f0914: mov w9, #0xf99
+ 0xfffffe000a17d380: mov w9, #0xf9c
```
##### `0xfffffe000a1f0a04` → `0xfffffe000a17d470` (205 → 205 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a1f0c74: ldr x8, [x19, #0xd8]
- 0xfffffe000a1f0c78: mov w9, #0xb37
+ 0xfffffe000a17d6e4: mov w9, #0xb3a
  0xfffffe000a1f0ce0: add sp, sp, #0x60
- 0xfffffe000a1f0ce4: retabsppc 0xfffffe000a1f0a08
+ 0xfffffe000a17d750: retabsppc 0xfffffe000a17d474
  0xfffffe000a1f0ce8: ldr x8, [x19, #0xd8]
- 0xfffffe000a1f0cec: mov w9, #0xb2a
+ 0xfffffe000a17d758: mov w9, #0xb2d
  0xfffffe000a1f0d0c: ldr x8, [x19, #0xd8]
- 0xfffffe000a1f0d10: mov w9, #0xb02
+ 0xfffffe000a17d77c: mov w9, #0xb05
```
##### `0xfffffe000a1eea78` → `0xfffffe000a17b4e4` (78 → 78 instrs — refs: '_iomdCacheReclaimStop', 'IODARTMapper', '(%s) %s::%s: result=%d,_reclaimScheduled=%d\n')
```diff
  0xfffffe000a1eeb40: add sp, sp, #0x50
- 0xfffffe000a1eeb44: retabsppc 0xfffffe000a1eea7c
+ 0xfffffe000a17b5b0: retabsppc 0xfffffe000a17b4e8
  0xfffffe000a1eeb80: add sp, sp, #0x50
- 0xfffffe000a1eeb84: autibsppc 0xfffffe000a1eea7c
+ 0xfffffe000a17b5f0: autibsppc 0xfffffe000a17b4e8
  0xfffffe000a1eeb8c: ldr x8, [x19, #0xd8]
- 0xfffffe000a1eeb90: mov w9, #0x925
+ 0xfffffe000a17b5fc: mov w9, #0x928
```
##### `0xfffffe000a1ef860` → `0xfffffe000a17c2cc` (328 → 328 instrs — refs: '_iovmAlloc', 'IODARTMapper', '(%s) %s::%s: allocation request for inactive DART: %d pages ')
```diff
  0xfffffe000a1efb88: add sp, sp, #0xa0
- 0xfffffe000a1efb8c: retabsppc 0xfffffe000a1ef864
+ 0xfffffe000a17c5f8: retabsppc 0xfffffe000a17c2d0
  0xfffffe000a1efd50: ldr x8, [x19, #0xd8]
- 0xfffffe000a1efd54: mov w9, #0xe02
+ 0xfffffe000a17c7c0: mov w9, #0xe05
  0xfffffe000a1efd74: ldr x8, [x19, #0xd8]
- 0xfffffe000a1efd78: mov w9, #0xdc3
+ 0xfffffe000a17c7e4: mov w9, #0xdc6
```
##### `0xfffffe000a1efda0` → `0xfffffe000a17c80c` (437 → 437 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a1f0410: add sp, sp, #0x1a0
- 0xfffffe000a1f0414: retabsppc 0xfffffe000a1efda4
+ 0xfffffe000a17ce80: retabsppc 0xfffffe000a17c810
  0xfffffe000a1f0418: ldr x8, [x23, #0xd8]
- 0xfffffe000a1f041c: mov w9, #0xa3f
+ 0xfffffe000a17ce88: mov w9, #0xa42
  0xfffffe000a1f043c: ldr x8, [x23, #0xd8]
- 0xfffffe000a1f0440: mov w9, #0xae1
+ 0xfffffe000a17ceac: mov w9, #0xae4
```
##### `0xfffffe000a1f1034` → `0xfffffe000a17daa0` (112 → 112 instrs — refs: '_iovmFree', 'IODARTMapper', '(%s) %s::%s: free request at 0x%08x has different number of ')
```diff
  0xfffffe000a1f110c: add sp, sp, #0xa0
- 0xfffffe000a1f1110: autibsppc 0xfffffe000a1f1038
+ 0xfffffe000a17db7c: autibsppc 0xfffffe000a17daa4
  0xfffffe000a1f11c8: add sp, sp, #0xa0
- 0xfffffe000a1f11cc: retabsppc 0xfffffe000a1f1038
+ 0xfffffe000a17dc38: retabsppc 0xfffffe000a17daa4
  0xfffffe000a1f11d0: ldr x8, [x20, #0xd8]
- 0xfffffe000a1f11d4: mov w9, #0xfcb
+ 0xfffffe000a17dc40: mov w9, #0xfce
```
##### `0xfffffe000a1f127c` → `0xfffffe000a17dce8` (72 → 72 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a1f1364: add sp, sp, #0x70
- 0xfffffe000a1f1368: retabsppc 0xfffffe000a1f1280
+ 0xfffffe000a17ddd4: retabsppc 0xfffffe000a17dcec
  0xfffffe000a1f136c: ldr x8, [x19, #0xd8]
- 0xfffffe000a1f1370: mov w9, #0xc4e
+ 0xfffffe000a17dddc: mov w9, #0xc51
  0xfffffe000a1f1378: ldr x8, [x19, #0xd8]
- 0xfffffe000a1f137c: mov w9, #0xc5d
+ 0xfffffe000a17dde8: mov w9, #0xc60
```
##### `0xfffffe000a1f2648` → `0xfffffe000a17f0b4` (89 → 89 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a1f2774: add sp, sp, #0x50
- 0xfffffe000a1f2778: retabsppc 0xfffffe000a1f264c
+ 0xfffffe000a17f1e4: retabsppc 0xfffffe000a17f0b8
  0xfffffe000a1f277c: ldr x8, [x19, #0xd8]
- 0xfffffe000a1f2780: mov w9, #0x1111
+ 0xfffffe000a17f1ec: mov w9, #0x1114
  0xfffffe000a1f2788: ldr x8, [x19, #0xd8]
- 0xfffffe000a1f278c: mov w9, #0x111a
+ 0xfffffe000a17f1f8: mov w9, #0x111d
```
##### `0xfffffe000a1f3354` → `0xfffffe000a17fdc0` (822 → 822 instrs — refs: 'iommu-parent', 'NewIODARTMapper', 'IODARTMapper')
```diff
  0xfffffe000a1f3a1c: add sp, sp, #0xb0
- 0xfffffe000a1f3a20: retabsppc 0xfffffe000a1f3358
+ 0xfffffe000a18048c: retabsppc 0xfffffe000a17fdc4
  0xfffffe000a1f3fd8: ldr x8, [x26, #0xd8]
- 0xfffffe000a1f3fdc: mov w9, #0x12ee
+ 0xfffffe000a180a48: mov w9, #0x12f1
  0xfffffe000a1f4008: bl 0xfffffe000a1f9514
- 0xfffffe000a1f400c: mov w8, #0x14d8
+ 0xfffffe000a180a78: mov w8, #0x14db
```
##### `0xfffffe000a1e8f10` → `0xfffffe000a175970` (30 → 30 instrs)
```diff
  0xfffffe000a1e8f48: ldp x22, x21, [sp], #0x30
- 0xfffffe000a1e8f4c: retabsppc 0xfffffe000a1e8f14
+ 0xfffffe000a1759ac: retabsppc 0xfffffe000a175974
  0xfffffe000a1e8f74: ldp x22, x21, [sp], #0x30
- 0xfffffe000a1e8f78: autibsppc 0xfffffe000a1e8f14
+ 0xfffffe000a1759d8: autibsppc 0xfffffe000a175974
```
##### `0xfffffe000a1ec420` → `0xfffffe000a178e80` (123 → 123 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed', '_findVMSpace')
```diff
  0xfffffe000a1ec48c: ldr x8, [x21, #0xd8]
- 0xfffffe000a1ec490: mov w9, #0xd64
+ 0xfffffe000a178ef0: mov w9, #0xd67
  0xfffffe000a1ec604: add sp, sp, #0x80
- 0xfffffe000a1ec608: retabsppc 0xfffffe000a1ec424
+ 0xfffffe000a179068: retabsppc 0xfffffe000a178e84
```
##### `0xfffffe000a1edf40` → `0xfffffe000a17a9a0` (95 → 95 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a1edf8c: add sp, sp, #0x40
- 0xfffffe000a1edf90: retabsppc 0xfffffe000a1edf44
+ 0xfffffe000a17a9f0: retabsppc 0xfffffe000a17a9a4
  0xfffffe000a1ee058: add sp, sp, #0x40
- 0xfffffe000a1ee05c: autibsppc 0xfffffe000a1edf44
+ 0xfffffe000a17aabc: autibsppc 0xfffffe000a17a9a4
```
##### `0xfffffe000a1ee4f4` → `0xfffffe000a17af54` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a1ee538: add sp, sp, #0x40
- 0xfffffe000a1ee53c: autibsppc 0xfffffe000a1ee4f8
+ 0xfffffe000a17af9c: autibsppc 0xfffffe000a17af58
  0xfffffe000a1ee54c: add sp, sp, #0x40
- 0xfffffe000a1ee550: retabsppc 0xfffffe000a1ee4f8
+ 0xfffffe000a17afb0: retabsppc 0xfffffe000a17af58
```
##### `0xfffffe000a1ee578` → `0xfffffe000a17afd8` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a1ee5bc: add sp, sp, #0x40
- 0xfffffe000a1ee5c0: autibsppc 0xfffffe000a1ee57c
+ 0xfffffe000a17b020: autibsppc 0xfffffe000a17afdc
  0xfffffe000a1ee5d0: add sp, sp, #0x40
- 0xfffffe000a1ee5d4: retabsppc 0xfffffe000a1ee57c
+ 0xfffffe000a17b034: retabsppc 0xfffffe000a17afdc
```
##### `0xfffffe000a1f1cac` → `0xfffffe000a17e718` (97 → 97 instrs — refs: 'IODARTMapper.cpp', '"%s: Request begin/end (0x%llx/0x%llx) not page aligned" @%s')
```diff
  0xfffffe000a1f1e00: add sp, sp, #0x90
- 0xfffffe000a1f1e04: retabsppc 0xfffffe000a1f1cb0
+ 0xfffffe000a17e870: retabsppc 0xfffffe000a17e71c
  0xfffffe000a1f1e08: ldr x9, [x19, #0xd8]
- 0xfffffe000a1f1e0c: mov w10, #0xe90
+ 0xfffffe000a17e878: mov w10, #0xe93
```
##### `0xfffffe000a1f1e30` → `0xfffffe000a17e89c` (147 → 147 instrs — refs: '_iovmInsertBatch', 'IODARTMapper', '(%s) %s::%s: VM insert does not fit in VM Space %p - vsPageC')
```diff
  0xfffffe000a1f2050: add sp, sp, #0x90
- 0xfffffe000a1f2054: retabsppc 0xfffffe000a1f1e34
+ 0xfffffe000a17eac0: retabsppc 0xfffffe000a17e8a0
  0xfffffe000a1f2058: ldr x8, [x19, #0xd8]
- 0xfffffe000a1f205c: mov w9, #0xef0
+ 0xfffffe000a17eac8: mov w9, #0xef3
```
##### `0xfffffe000a1f207c` → `0xfffffe000a17eae8` (140 → 140 instrs — refs: '_findVMSpaceReserved', 'IODARTMapper', '(%s) %s::%s: Allocated %d pages from page 0x%x in reserved D')
```diff
  0xfffffe000a1f216c: add sp, sp, #0x80
- 0xfffffe000a1f2170: retabsppc 0xfffffe000a1f2080
+ 0xfffffe000a17ebdc: retabsppc 0xfffffe000a17eaec
  0xfffffe000a1f2288: ldr x8, [x21, #0xd8]
- 0xfffffe000a1f228c: mov w9, #0xed1
+ 0xfffffe000a17ecf8: mov w9, #0xed4
```
##### `0xfffffe000a1f22ac` → `0xfffffe000a17ed18` (90 → 90 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a1f23e8: add sp, sp, #0x60
- 0xfffffe000a1f23ec: retabsppc 0xfffffe000a1f22b0
+ 0xfffffe000a17ee58: retabsppc 0xfffffe000a17ed1c
  0xfffffe000a1f23f0: ldr x8, [x19, #0xd8]
- 0xfffffe000a1f23f4: mov w9, #0x1071
+ 0xfffffe000a17ee60: mov w9, #0x1074
```
##### `0xfffffe000a1f294c` → `0xfffffe000a17f3b8` (152 → 152 instrs — refs: '_setParameter', 'IODARTMapper', '(%s) %s::%s: Logging options changed: 0x%08X\n')
```diff
  0xfffffe000a1f2b80: add sp, sp, #0x60
- 0xfffffe000a1f2b84: retabsppc 0xfffffe000a1f2950
+ 0xfffffe000a17f5f0: retabsppc 0xfffffe000a17f3bc
  0xfffffe000a1f2b88: ldr x8, [x19, #0xd8]
- 0xfffffe000a1f2b8c: mov w9, #0x11ed
+ 0xfffffe000a17f5f8: mov w9, #0x11f0
```
##### `0xfffffe000a1f41a8` → `0xfffffe000a180c14` (32 → 32 instrs — refs: 'IODARTMapper.cpp', '"%s: dynamic mapper dictionary contains reserved \'%s\' proper')
```diff
  0xfffffe000a1f4200: add sp, sp, #0x40
- 0xfffffe000a1f4204: retabsppc 0xfffffe000a1f41ac
- 0xfffffe000a1f4208: mov w8, #0x145f
+ 0xfffffe000a180c70: retabsppc 0xfffffe000a180c18
+ 0xfffffe000a180c74: mov w8, #0x1462
```
##### `0xfffffe000a1f7558` → `0xfffffe000a183fc4` (388 → 388 instrs — refs: 'retrieveVMLimits', 'externalMethod', 'IODARTMapperClient')
```diff
  0xfffffe000a1f7974: add sp, sp, #0xa0
- 0xfffffe000a1f7978: autibsppc 0xfffffe000a1f755c
+ 0xfffffe000a1843e4: autibsppc 0xfffffe000a183fc8
  0xfffffe000a1f79c0: add sp, sp, #0xa0
- 0xfffffe000a1f79c4: retabsppc 0xfffffe000a1f755c
+ 0xfffffe000a184430: retabsppc 0xfffffe000a183fc8
```
##### `0xfffffe000a1f93fc` → `0xfffffe000a185e68` (26 → 26 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a1f9438: add sp, sp, #0x40
- 0xfffffe000a1f943c: retabsppc 0xfffffe000a1f9400
+ 0xfffffe000a185ea8: retabsppc 0xfffffe000a185e6c
  0xfffffe000a1f9440: ldr x8, [x19, #0xd8]
- 0xfffffe000a1f9444: mov w9, #0x1009
+ 0xfffffe000a185eb0: mov w9, #0x100c
```
##### `0xfffffe000a1e5ef0` → `0xfffffe000a172950` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a1e5f34: ldp x29, x30, [sp], #0x10
- 0xfffffe000a1e5f38: retabsppc 0xfffffe000a1e5ef4
+ 0xfffffe000a172998: retabsppc 0xfffffe000a172954
```
##### `0xfffffe000a1e5f44` → `0xfffffe000a1729a4` (17 → 17 instrs — refs: 'dead-mappings')
```diff
  0xfffffe000a1e5f80: ldp x29, x30, [sp], #0x10
- 0xfffffe000a1e5f84: retabsppc 0xfffffe000a1e5f48
+ 0xfffffe000a1729e4: retabsppc 0xfffffe000a1729a8
```
##### `0xfffffe000a1e5fa0` → `0xfffffe000a172a00` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a1e5fe4: ldp x29, x30, [sp], #0x10
- 0xfffffe000a1e5fe8: retabsppc 0xfffffe000a1e5fa4
+ 0xfffffe000a172a48: retabsppc 0xfffffe000a172a04
```
##### `0xfffffe000a1e6024` → `0xfffffe000a172a84` (367 → 367 instrs — refs: 'dart-options', 'smmu-options', 'manual-availability')
```diff
  0xfffffe000a1e6534: add sp, sp, #0x60
- 0xfffffe000a1e6538: retabsppc 0xfffffe000a1e6028
+ 0xfffffe000a172f98: retabsppc 0xfffffe000a172a88
```
##### `0xfffffe000a1e65e0` → `0xfffffe000a173040` (31 → 31 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a1e6624: add sp, sp, #0x30
- 0xfffffe000a1e6628: retabsppc 0xfffffe000a1e65e4
+ 0xfffffe000a173088: retabsppc 0xfffffe000a173044
```
##### `0xfffffe000a1e665c` → `0xfffffe000a1730bc` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a1e6788: add sp, sp, #0x50
- 0xfffffe000a1e678c: autibsppc 0xfffffe000a1e6660
+ 0xfffffe000a1731ec: autibsppc 0xfffffe000a1730c0
```
##### `0xfffffe000a1e67c0` → `0xfffffe000a173220` (45 → 45 instrs)
```diff
  0xfffffe000a1e686c: ldp x22, x21, [sp], #0x30
- 0xfffffe000a1e6870: retabsppc 0xfffffe000a1e67c4
+ 0xfffffe000a1732d0: retabsppc 0xfffffe000a173224
```
##### `0xfffffe000a1e6874` → `0xfffffe000a1732d4` (13 → 13 instrs)
```diff
  0xfffffe000a1e68a0: ldp x20, x19, [sp], #0x20
- 0xfffffe000a1e68a4: retabsppc 0xfffffe000a1e6878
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
| `0xfffffe000a1ee8d4` | `50` | `_iomdCacheReclaimIsRunning`, `IODARTMapper`, `(%s) %s::%s: result=%d,_reclaimScheduled=%d\n` |
