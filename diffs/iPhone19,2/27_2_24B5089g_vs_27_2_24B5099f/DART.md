# DART High-Level Diff: 27.2 beta 2 (24B5089g) → 27.2 beta 3 (24B5099f)

## Kext Overview

| Kext | Status | Functions (Old → New) | Changed / Added / Removed | Strings (+/-) |
| :--- | :--- | :---: | :---: | :---: |
| `com.apple.driver.AppleT8110DART` | `changed` | `171 → 171` | `81 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.AudioSharedDARTMapperProxy` | `changed` | `158 → 158` | `59 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.IODARTFamily` | `changed` | `398 → 398` | `214 / +0 / -0` | `+0 / -0` |

## `com.apple.driver.AppleT8110DART` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe00077b2e30` → `0xfffffe00077b2730`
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
| `0xfffffe0009816fb8` | `0xfffffe0009814688` | `71 → 71` | `2` | — |
| `0xfffffe00098186f0` | `0xfffffe0009815dc0` | `69 → 69` | `2` | — |
| `0xfffffe0009819918` | `0xfffffe0009816fe8` | `19 → 19` | `2` | — |
| `0xfffffe000981aacc` | `0xfffffe000981819c` | `416 → 416` | `2` | `SMMU`, `DART`, ` after shutdown`, `_fatalException`, +28 more |
| `0xfffffe000981d0e0` | `0xfffffe000981a7b0` | `44 → 44` | `2` | — |
| `0xfffffe0009812b00` | `0xfffffe00098101d0` | `19 → 19` | `1` | `AppleT8110DART` |
| `0xfffffe0009812b54` | `0xfffffe0009810224` | `14 → 14` | `1` | — |
| `0xfffffe0009812b8c` | `0xfffffe000981025c` | `14 → 14` | `1` | — |
| `0xfffffe0009812bd4` | `0xfffffe00098102a4` | `15 → 15` | `1` | — |
| `0xfffffe0009812c38` | `0xfffffe0009810308` | `19 → 19` | `1` | `AppleT8110DART` |
| `0xfffffe0009812c84` | `0xfffffe0009810354` | `27 → 27` | `1` | — |
| `0xfffffe0009812d04` | `0xfffffe00098103d4` | `23 → 23` | `1` | — |
| `0xfffffe0009812d60` | `0xfffffe0009810430` | `23 → 23` | `1` | — |
| `0xfffffe0009812dbc` | `0xfffffe000981048c` | `638 → 638` | `1` | `start`, `AppleT8110DART`, `(%s) %s::%s: Full state capture log option ignored -- requires l…`, `dart-id`, +8 more |
| `0xfffffe00098137b4` | `0xfffffe0009810e84` | `1034 → 1034` | `1` | `sids`, `bypass`, `bypass-address`, `pio-granularity`, +53 more |
| `0xfffffe00098147dc` | `0xfffffe0009811eac` | `1446 → 1446` | `1` | `protection-granularity`, `vm-size`, `vm-base`, `vm-alignment`, +23 more |
| `0xfffffe0009815e74` | `0xfffffe0009813544` | `152 → 152` | `1` | `dart-tunables-instance-%d`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009816148` | `0xfffffe0009813818` | `95 → 95` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00098162c4` | `0xfffffe0009813994` | `599 → 599` | `1` | `dual-vc-llt-workaround-%d`, `filter-data-instance-%d`, `dapf-instance-%d`, `allow-dram-apf-slices-%d`, +7 more |
| `0xfffffe0009816c20` | `0xfffffe00098142f0` | `128 → 128` | `1` | `clock-protection-slice-index`, `dart-ungang-shared-ps`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009816e20` | `0xfffffe00098144f0` | `72 → 72` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009816f54` | `0xfffffe0009814624` | `25 → 25` | `1` | — |
| `0xfffffe00098170d4` | `0xfffffe00098147a4` | `255 → 255` | `1` | `_prepareForPowerDown`, `AppleT8110DART`, `(%s) %s::%s: TLIMITs clamped. Client reset required!\n`, `/AppleT8110DART.h`, +4 more |
| `0xfffffe00098174d0` | `0xfffffe0009814ba0` | `28 → 28` | `1` | — |
| `0xfffffe0009817540` | `0xfffffe0009814c10` | `53 → 53` | `1` | — |
| `0xfffffe0009817614` | `0xfffffe0009814ce4` | `85 → 85` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00098179ac` | `0xfffffe000981507c` | `74 → 74` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009817ad4` | `0xfffffe00098151a4` | `168 → 168` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009817d74` | `0xfffffe0009815444` | `90 → 90` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009817edc` | `0xfffffe00098155ac` | `109 → 109` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `"%s: failed to create dynamic SID %u for mapper %p: 0x%x" @%s:%d` |
| `0xfffffe0009818090` | `0xfffffe0009815760` | `140 → 140` | `1` | `AppleT8110DART.cpp`, `"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffe00098182c0` | `0xfffffe0009815990` | `43 → 43` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `"%s: Unsupported DART version %x" @%s:%d` |
| `0xfffffe0009818380` | `0xfffffe0009815a50` | `35 → 35` | `1` | — |
| `0xfffffe000981840c` | `0xfffffe0009815adc` | `31 → 31` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009818488` | `0xfffffe0009815b58` | `154 → 154` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009818804` | `0xfffffe0009815ed4` | `40 → 40` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00098188a4` | `0xfffffe0009815f74` | `144 → 144` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0009818b48` | `0xfffffe0009816218` | `177 → 177` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0009818e0c` | `0xfffffe00098164dc` | `189 → 189` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `(%s) %s:%u: VERIFY failed`, +2 more |
| `0xfffffe0009819100` | `0xfffffe00098167d0` | `110 → 110` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe00098192b8` | `0xfffffe0009816988` | `65 → 65` | `1` | — |
| `0xfffffe00098193d8` | `0xfffffe0009816aa8` | `75 → 75` | `1` | `%s-%d`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009819504` | `0xfffffe0009816bd4` | `261 → 261` | `1` | `_interruptAction`, `AppleT8110DART`, `(%s) %s::%s: DART interrupt while dirty shutdown is in progress\…`, `(%s) %s::%s: Spurious DART/SMMU interrupt: interrupt index %d\n`, +2 more |
| `0xfffffe0009819964` | `0xfffffe0009817034` | `64 → 64` | `1` | — |
| `0xfffffe0009819a64` | `0xfffffe0009817134` | `125 → 125` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009819c58` | `0xfffffe0009817328` | `216 → 216` | `1` | `AppleT8110DART.cpp`, `"%s (%p): Segment table changed: md %p page %#x segmentRefs[%#ll…`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffe0009819fc0` | `0xfffffe0009817690` | `81 → 81` | `1` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000981a104` | `0xfffffe00098177d4` | `290 → 290` | `1` | `SMMU`, `DART`, ` after shutdown`, `_fatalExceptionPreGen2_2`, +26 more |
| `0xfffffe000981a58c` | `0xfffffe0009817c5c` | `336 → 336` | `1` | `write`, `read`, ` after shutdown`, ` when unavailable`, +15 more |
| `0xfffffe000981b14c` | `0xfffffe000981881c` | `250 → 250` | `1` | `read`, `write`, ` after shutdown`, ` when unavailable`, +11 more |
| `0xfffffe000981b630` | `0xfffffe0009818d00` | `498 → 498` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `unknown`, +1 more |
| `0xfffffe000981bdf8` | `0xfffffe00098194c8` | `10 → 10` | `1` | — |
| `0xfffffe000981be20` | `0xfffffe00098194f0` | `139 → 139` | `1` | — |
| `0xfffffe000981c04c` | `0xfffffe000981971c` | `224 → 224` | `1` | — |
| `0xfffffe000981c3cc` | `0xfffffe0009819a9c` | `54 → 54` | `1` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000981c4a4` | `0xfffffe0009819b74` | `54 → 54` | `1` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000981c57c` | `0xfffffe0009819c4c` | `339 → 339` | `1` | `AppleT8110DART.cpp`, `no `, `"%s (%p): Secondary exception DART instance %u %sSID %d" @%s:%d`, `_secondaryException`, +9 more |
| `0xfffffe000981cac8` | `0xfffffe000981a198` | `117 → 117` | `1` | `_interruptHandlerPreGen2_2`, `AppleT8110DART`, `(%s) %s::%s: DART interrupt while disabled by the client\n` |
| `0xfffffe000981cc9c` | `0xfffffe000981a36c` | `176 → 176` | `1` | `_handleInterrupt`, `AppleT8110DART`, `(%s) %s::%s: DART interrupt while disabled by the client\n` |
| `0xfffffe000981cf68` | `0xfffffe000981a638` | `47 → 47` | `1` | — |
| … | … | … | … | _21 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 81)</i></summary>

##### `0xfffffe0009816fb8` → `0xfffffe0009814688` (71 → 71 instrs)
```diff
  0xfffffe0009817004: ldp x22, x21, [sp], #0x30
- 0xfffffe0009817008: autibsppc 0xfffffe0009816fbc
+ 0xfffffe00098146d8: autibsppc 0xfffffe000981468c
  0xfffffe00098170c4: ldp x22, x21, [sp], #0x30
- 0xfffffe00098170c8: retabsppc 0xfffffe0009816fbc
+ 0xfffffe0009814798: retabsppc 0xfffffe000981468c
```
##### `0xfffffe00098186f0` → `0xfffffe0009815dc0` (69 → 69 instrs)
```diff
  0xfffffe0009818784: ldp x22, x21, [sp], #0x30
- 0xfffffe0009818788: retabsppc 0xfffffe00098186f4
+ 0xfffffe0009815e58: retabsppc 0xfffffe0009815dc4
  0xfffffe00098187f0: ldp x22, x21, [sp], #0x30
- 0xfffffe00098187f4: autibsppc 0xfffffe00098186f4
+ 0xfffffe0009815ec4: autibsppc 0xfffffe0009815dc4
```
##### `0xfffffe0009819918` → `0xfffffe0009816fe8` (19 → 19 instrs)
```diff
  0xfffffe0009819944: ldp x20, x19, [sp], #0x20
- 0xfffffe0009819948: autibsppc 0xfffffe000981991c
+ 0xfffffe0009817018: autibsppc 0xfffffe0009816fec
  0xfffffe0009819958: ldp x20, x19, [sp], #0x20
- 0xfffffe000981995c: autibsppc 0xfffffe000981991c
+ 0xfffffe000981702c: autibsppc 0xfffffe0009816fec
```
##### `0xfffffe000981aacc` → `0xfffffe000981819c` (416 → 416 instrs — refs: 'SMMU', 'DART', ' after shutdown')
```diff
  0xfffffe000981adec: add sp, sp, #0xc0
- 0xfffffe000981adf0: retabsppc 0xfffffe000981aad0
+ 0xfffffe00098184c0: retabsppc 0xfffffe00098181a0
  0xfffffe000981ae24: ldrsw x16, [x17, x16, lsl #2]
- 0xfffffe000981ae28: adr x17, 0xfffffe000981ae28
+ 0xfffffe00098184f8: adr x17, 0xfffffe00098184f8
```
##### `0xfffffe000981d0e0` → `0xfffffe000981a7b0` (44 → 44 instrs)
```diff
  0xfffffe000981d174: ldp x20, x19, [sp], #0x20
- 0xfffffe000981d178: retabsppc 0xfffffe000981d0e4
+ 0xfffffe000981a848: retabsppc 0xfffffe000981a7b4
  0xfffffe000981d184: ldp x20, x19, [sp], #0x20
- 0xfffffe000981d188: autibsppc 0xfffffe000981d0e4
+ 0xfffffe000981a858: autibsppc 0xfffffe000981a7b4
```
##### `0xfffffe0009812b00` → `0xfffffe00098101d0` (19 → 19 instrs — refs: 'AppleT8110DART')
```diff
  0xfffffe0009812b44: ldp x29, x30, [sp], #0x10
- 0xfffffe0009812b48: retabsppc 0xfffffe0009812b04
+ 0xfffffe0009810218: retabsppc 0xfffffe00098101d4
```
##### `0xfffffe0009812b54` → `0xfffffe0009810224` (14 → 14 instrs)
```diff
  0xfffffe0009812b84: ldp x29, x30, [sp], #0x10
- 0xfffffe0009812b88: retabsppc 0xfffffe0009812b58
+ 0xfffffe0009810258: retabsppc 0xfffffe0009810228
```
##### `0xfffffe0009812b8c` → `0xfffffe000981025c` (14 → 14 instrs)
```diff
  0xfffffe0009812bbc: ldp x29, x30, [sp], #0x10
- 0xfffffe0009812bc0: retabsppc 0xfffffe0009812b90
+ 0xfffffe0009810290: retabsppc 0xfffffe0009810260
```
##### `0xfffffe0009812bd4` → `0xfffffe00098102a4` (15 → 15 instrs)
```diff
  0xfffffe0009812c04: ldp x20, x19, [sp], #0x20
- 0xfffffe0009812c08: autibsppc 0xfffffe0009812bd8
+ 0xfffffe00098102d8: autibsppc 0xfffffe00098102a8
```
##### `0xfffffe0009812c38` → `0xfffffe0009810308` (19 → 19 instrs — refs: 'AppleT8110DART')
```diff
  0xfffffe0009812c7c: ldp x29, x30, [sp], #0x10
- 0xfffffe0009812c80: retabsppc 0xfffffe0009812c3c
+ 0xfffffe0009810350: retabsppc 0xfffffe000981030c
```
##### `0xfffffe0009812c84` → `0xfffffe0009810354` (27 → 27 instrs)
```diff
  0xfffffe0009812ce8: ldp x20, x19, [sp], #0x20
- 0xfffffe0009812cec: retabsppc 0xfffffe0009812c88
+ 0xfffffe00098103bc: retabsppc 0xfffffe0009810358
```
##### `0xfffffe0009812d04` → `0xfffffe00098103d4` (23 → 23 instrs)
```diff
  0xfffffe0009812d58: ldp x20, x19, [sp], #0x20
- 0xfffffe0009812d5c: retabsppc 0xfffffe0009812d08
+ 0xfffffe000981042c: retabsppc 0xfffffe00098103d8
```
##### `0xfffffe0009812d60` → `0xfffffe0009810430` (23 → 23 instrs)
```diff
  0xfffffe0009812db4: ldp x20, x19, [sp], #0x20
- 0xfffffe0009812db8: retabsppc 0xfffffe0009812d64
+ 0xfffffe0009810488: retabsppc 0xfffffe0009810434
```
##### `0xfffffe0009812dbc` → `0xfffffe000981048c` (638 → 638 instrs — refs: 'start', 'AppleT8110DART', '(%s) %s::%s: Full state capture log option ignored -- requir')
```diff
  0xfffffe00098136cc: ldp x28, x27, [sp], #0x60
- 0xfffffe00098136d0: retabsppc 0xfffffe0009812dc0
+ 0xfffffe0009810da0: retabsppc 0xfffffe0009810490
```
##### `0xfffffe00098137b4` → `0xfffffe0009810e84` (1034 → 1034 instrs — refs: 'sids', 'bypass', 'bypass-address')
```diff
  0xfffffe00098146b4: add sp, sp, #0x60
- 0xfffffe00098146b8: retabsppc 0xfffffe00098137b8
+ 0xfffffe0009811d88: retabsppc 0xfffffe0009810e88
```
##### `0xfffffe00098147dc` → `0xfffffe0009811eac` (1446 → 1446 instrs — refs: 'protection-granularity', 'vm-size', 'vm-base')
```diff
  0xfffffe0009815b2c: add sp, sp, #0x150
- 0xfffffe0009815b30: retabsppc 0xfffffe00098147e0
+ 0xfffffe0009813200: retabsppc 0xfffffe0009811eb0
```
##### `0xfffffe0009815e74` → `0xfffffe0009813544` (152 → 152 instrs — refs: 'dart-tunables-instance-%d', '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000981608c: add sp, sp, #0x90
- 0xfffffe0009816090: retabsppc 0xfffffe0009815e78
+ 0xfffffe0009813760: retabsppc 0xfffffe0009813548
```
##### `0xfffffe0009816148` → `0xfffffe0009813818` (95 → 95 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009816280: add sp, sp, #0x60
- 0xfffffe0009816284: retabsppc 0xfffffe000981614c
+ 0xfffffe0009813954: retabsppc 0xfffffe000981381c
```
##### `0xfffffe00098162c4` → `0xfffffe0009813994` (599 → 599 instrs — refs: 'dual-vc-llt-workaround-%d', 'filter-data-instance-%d', 'dapf-instance-%d')
```diff
  0xfffffe0009816a8c: ldp x28, x27, [sp], #0x60
- 0xfffffe0009816a90: retabsppc 0xfffffe00098162c8
+ 0xfffffe0009814160: retabsppc 0xfffffe0009813998
```
##### `0xfffffe0009816c20` → `0xfffffe00098142f0` (128 → 128 instrs — refs: 'clock-protection-slice-index', 'dart-ungang-shared-ps', '/AppleT8110DART.cpp')
```diff
  0xfffffe0009816de0: add sp, sp, #0x50
- 0xfffffe0009816de4: retabsppc 0xfffffe0009816c24
+ 0xfffffe00098144b4: retabsppc 0xfffffe00098142f4
```
##### `0xfffffe0009816e20` → `0xfffffe00098144f0` (72 → 72 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009816efc: add sp, sp, #0x50
- 0xfffffe0009816f00: retabsppc 0xfffffe0009816e24
+ 0xfffffe00098145d0: retabsppc 0xfffffe00098144f4
```
##### `0xfffffe0009816f54` → `0xfffffe0009814624` (25 → 25 instrs)
```diff
  0xfffffe0009816fac: ldp x22, x21, [sp], #0x30
- 0xfffffe0009816fb0: autibsppc 0xfffffe0009816f54
+ 0xfffffe0009814680: autibsppc 0xfffffe0009814624
```
##### `0xfffffe00098170d4` → `0xfffffe00098147a4` (255 → 255 instrs — refs: '_prepareForPowerDown', 'AppleT8110DART', '(%s) %s::%s: TLIMITs clamped. Client reset required!\n')
```diff
  0xfffffe0009817418: add sp, sp, #0xb0
- 0xfffffe000981741c: retabsppc 0xfffffe00098170d8
+ 0xfffffe0009814aec: retabsppc 0xfffffe00098147a8
```
##### `0xfffffe00098174d0` → `0xfffffe0009814ba0` (28 → 28 instrs)
```diff
  0xfffffe0009817538: ldp x22, x21, [sp], #0x30
- 0xfffffe000981753c: retabsppc 0xfffffe00098174d4
+ 0xfffffe0009814c0c: retabsppc 0xfffffe0009814ba4
```
##### `0xfffffe0009817540` → `0xfffffe0009814c10` (53 → 53 instrs)
```diff
  0xfffffe000981760c: ldp x20, x19, [sp], #0x20
- 0xfffffe0009817610: retabsppc 0xfffffe0009817544
+ 0xfffffe0009814ce0: retabsppc 0xfffffe0009814c14
```
##### `0xfffffe0009817614` → `0xfffffe0009814ce4` (85 → 85 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009817730: add sp, sp, #0x50
- 0xfffffe0009817734: retabsppc 0xfffffe0009817618
+ 0xfffffe0009814e04: retabsppc 0xfffffe0009814ce8
```
##### `0xfffffe00098179ac` → `0xfffffe000981507c` (74 → 74 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009817a84: add sp, sp, #0x60
- 0xfffffe0009817a88: retabsppc 0xfffffe00098179b0
+ 0xfffffe0009815158: retabsppc 0xfffffe0009815080
```
##### `0xfffffe0009817ad4` → `0xfffffe00098151a4` (168 → 168 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009817d30: add sp, sp, #0x60
- 0xfffffe0009817d34: retabsppc 0xfffffe0009817ad8
+ 0xfffffe0009815404: retabsppc 0xfffffe00098151a8
```
##### `0xfffffe0009817d74` → `0xfffffe0009815444` (90 → 90 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009817ea4: add sp, sp, #0x50
- 0xfffffe0009817ea8: retabsppc 0xfffffe0009817d78
+ 0xfffffe0009815578: retabsppc 0xfffffe0009815448
```
##### `0xfffffe0009817edc` → `0xfffffe00098155ac` (109 → 109 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffe0009818018: add sp, sp, #0x60
- 0xfffffe000981801c: retabsppc 0xfffffe0009817ee0
+ 0xfffffe00098156ec: retabsppc 0xfffffe00098155b0
```
##### `0xfffffe0009818090` → `0xfffffe0009815760` (140 → 140 instrs — refs: 'AppleT8110DART.cpp', '"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d', '/AppleT8110DART.cpp')
```diff
  0xfffffe0009818260: add sp, sp, #0x60
- 0xfffffe0009818264: retabsppc 0xfffffe0009818094
+ 0xfffffe0009815934: retabsppc 0xfffffe0009815764
```
##### `0xfffffe00098182c0` → `0xfffffe0009815990` (43 → 43 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffe000981831c: add sp, sp, #0x30
- 0xfffffe0009818320: retabsppc 0xfffffe00098182c4
+ 0xfffffe00098159f0: retabsppc 0xfffffe0009815994
```
##### `0xfffffe0009818380` → `0xfffffe0009815a50` (35 → 35 instrs)
```diff
  0xfffffe0009818404: ldp x20, x19, [sp], #0x20
- 0xfffffe0009818408: retabsppc 0xfffffe0009818384
+ 0xfffffe0009815ad8: retabsppc 0xfffffe0009815a54
```
##### `0xfffffe000981840c` → `0xfffffe0009815adc` (31 → 31 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000981845c: add sp, sp, #0x40
- 0xfffffe0009818460: retabsppc 0xfffffe0009818410
+ 0xfffffe0009815b30: retabsppc 0xfffffe0009815ae0
```
##### `0xfffffe0009818488` → `0xfffffe0009815b58` (154 → 154 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe00098186b8: add sp, sp, #0x50
- 0xfffffe00098186bc: retabsppc 0xfffffe000981848c
+ 0xfffffe0009815d8c: retabsppc 0xfffffe0009815b5c
```
##### `0xfffffe0009818804` → `0xfffffe0009815ed4` (40 → 40 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000981886c: add sp, sp, #0x40
- 0xfffffe0009818870: autibsppc 0xfffffe0009818808
+ 0xfffffe0009815f40: autibsppc 0xfffffe0009815ed8
```
##### `0xfffffe00098188a4` → `0xfffffe0009815f74` (144 → 144 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0009818a60: add sp, sp, #0x90
- 0xfffffe0009818a64: retabsppc 0xfffffe00098188a8
+ 0xfffffe0009816134: retabsppc 0xfffffe0009815f78
```
##### `0xfffffe0009818b48` → `0xfffffe0009816218` (177 → 177 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0009818d64: add sp, sp, #0xa0
- 0xfffffe0009818d68: retabsppc 0xfffffe0009818b4c
+ 0xfffffe0009816438: retabsppc 0xfffffe000981621c
```
##### `0xfffffe0009818e0c` → `0xfffffe00098164dc` (189 → 189 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffe0009819000: add sp, sp, #0xd0
- 0xfffffe0009819004: retabsppc 0xfffffe0009818e10
+ 0xfffffe00098166d4: retabsppc 0xfffffe00098164e0
```
##### `0xfffffe0009819100` → `0xfffffe00098167d0` (110 → 110 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0009819240: add sp, sp, #0x60
- 0xfffffe0009819244: retabsppc 0xfffffe0009819104
+ 0xfffffe0009816914: retabsppc 0xfffffe00098167d4
```
</details>

## `com.apple.driver.AudioSharedDARTMapperProxy` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe0007dd16d0` → `0xfffffe0007db79d0`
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
| `0xfffffe000aa82170` | `0xfffffe000aa15830` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000aa821c4` | `0xfffffe000aa15884` | `15 → 15` | `1` | — |
| `0xfffffe000aa82200` | `0xfffffe000aa158c0` | `15 → 15` | `1` | — |
| `0xfffffe000aa8223c` | `0xfffffe000aa158fc` | `38 → 38` | `1` | — |
| `0xfffffe000aa822d4` | `0xfffffe000aa15994` | `38 → 38` | `1` | — |
| `0xfffffe000aa8236c` | `0xfffffe000aa15a2c` | `15 → 15` | `1` | — |
| `0xfffffe000aa823d0` | `0xfffffe000aa15a90` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000aa8241c` | `0xfffffe000aa15adc` | `28 → 28` | `1` | — |
| `0xfffffe000aa824a0` | `0xfffffe000aa15b60` | `24 → 24` | `1` | — |
| `0xfffffe000aa82500` | `0xfffffe000aa15bc0` | `24 → 24` | `1` | — |
| `0xfffffe000aa82560` | `0xfffffe000aa15c20` | `156 → 156` | `1` | — |
| `0xfffffe000aa827d0` | `0xfffffe000aa15e90` | `56 → 56` | `1` | — |
| `0xfffffe000aa828b0` | `0xfffffe000aa15f70` | `106 → 106` | `1` | — |
| `0xfffffe000aa82a58` | `0xfffffe000aa16118` | `21 → 21` | `1` | — |
| `0xfffffe000aa82ad0` | `0xfffffe000aa16190` | `21 → 21` | `1` | — |
| `0xfffffe000aa82b24` | `0xfffffe000aa161e4` | `18 → 18` | `1` | — |
| `0xfffffe000aa82b6c` | `0xfffffe000aa1622c` | `15 → 15` | `1` | — |
| `0xfffffe000aa82bb0` | `0xfffffe000aa16270` | `21 → 21` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000aa82c14` | `0xfffffe000aa162d4` | `7 → 7` | `1` | `/Library/Caches/com.apple.xbs/58AF0CA6-0167-4385-9E06-3D71E2FB31…`, `/Library/Caches/com.apple.xbs/C80A3354-E76F-4683-ACEB-2870843A3E…` |
| `0xfffffe000aa82c60` | `0xfffffe000aa16320` | `51 → 51` | `1` | — |
| `0xfffffe000aa82d2c` | `0xfffffe000aa163ec` | `65 → 65` | `1` | — |
| `0xfffffe000aa8321c` | `0xfffffe000aa168dc` | `230 → 230` | `1` | — |
| `0xfffffe000aa83928` | `0xfffffe000aa16fe8` | `210 → 210` | `1` | — |
| `0xfffffe000aa83c70` | `0xfffffe000aa17330` | `210 → 210` | `1` | — |
| `0xfffffe000aa83fb8` | `0xfffffe000aa17678` | `22 → 22` | `1` | — |
| `0xfffffe000aa84010` | `0xfffffe000aa176d0` | `29 → 29` | `1` | — |
| `0xfffffe000aa840a0` | `0xfffffe000aa17760` | `11 → 11` | `1` | — |
| `0xfffffe000aa840cc` | `0xfffffe000aa1778c` | `47 → 47` | `1` | — |
| `0xfffffe000aa84188` | `0xfffffe000aa17848` | `407 → 407` | `1` | — |
| `0xfffffe000aa847e4` | `0xfffffe000aa17ea4` | `174 → 174` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa84a9c` | `0xfffffe000aa1815c` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa84d2c` | `0xfffffe000aa183ec` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa84fc8` | `0xfffffe000aa18688` | `139 → 139` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa851f4` | `0xfffffe000aa188b4` | `152 → 152` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000aa85560` | `0xfffffe000aa18c20` | `151 → 151` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa857bc` | `0xfffffe000aa18e7c` | `170 → 170` | `1` | — |
| `0xfffffe000aa85a70` | `0xfffffe000aa19130` | `95 → 95` | `1` | — |
| `0xfffffe000aa85bec` | `0xfffffe000aa192ac` | `115 → 115` | `1` | — |
| `0xfffffe000aa85dc4` | `0xfffffe000aa19484` | `93 → 93` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa85f38` | `0xfffffe000aa195f8` | `102 → 102` | `1` | — |
| `0xfffffe000aa860d0` | `0xfffffe000aa19790` | `57 → 57` | `1` | — |
| `0xfffffe000aa861b4` | `0xfffffe000aa19874` | `285 → 285` | `1` | — |
| `0xfffffe000aa86628` | `0xfffffe000aa19ce8` | `145 → 145` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa8686c` | `0xfffffe000aa19f2c` | `90 → 90` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000aa869e0` | `0xfffffe000aa1a0a0` | `142 → 142` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa86c18` | `0xfffffe000aa1a2d8` | `89 → 89` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000aa86d88` | `0xfffffe000aa1a448` | `64 → 64` | `1` | — |
| `0xfffffe000aa86e88` | `0xfffffe000aa1a548` | `89 → 89` | `1` | — |
| `0xfffffe000aa86fec` | `0xfffffe000aa1a6ac` | `102 → 102` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa87184` | `0xfffffe000aa1a844` | `101 → 101` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000aa87318` | `0xfffffe000aa1a9d8` | `81 → 81` | `1` | — |
| `0xfffffe000aa87548` | `0xfffffe000aa1ac08` | `26 → 26` | `1` | `started` |
| `0xfffffe000aa875b0` | `0xfffffe000aa1ac70` | `24 → 24` | `1` | `ret = ret == 0 ` |
| `0xfffffe000aa87610` | `0xfffffe000aa1acd0` | `25 → 25` | `1` | `ret = ret == 0 ` |
| `0xfffffe000aa87674` | `0xfffffe000aa1ad34` | `26 → 26` | `1` | `!((mExclaveCommsEndpoint) == nullptr)` |
| `0xfffffe000aa876dc` | `0xfffffe000aa1ad9c` | `26 → 26` | `1` | `!((mWorkLoop) == nullptr)` |
| `0xfffffe000aa87744` | `0xfffffe000aa1ae04` | `26 → 26` | `1` | `!((provider) == nullptr)` |
| `0xfffffe000aa877ac` | `0xfffffe000aa1ae6c` | `26 → 26` | `1` | `ret = ret == 0 ` |
| `0xfffffe000aa87814` | `0xfffffe000aa1aed4` | `26 → 26` | `1` | `ret = ret == 0 ` |

<details>
<summary><i>View normalized instruction diffs (top 40 of 59)</i></summary>

##### `0xfffffe000aa82170` → `0xfffffe000aa15830` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000aa821b4: ldp x29, x30, [sp], #0x10
- 0xfffffe000aa821b8: retabsppc 0xfffffe000aa82174
+ 0xfffffe000aa15878: retabsppc 0xfffffe000aa15834
```
##### `0xfffffe000aa821c4` → `0xfffffe000aa15884` (15 → 15 instrs)
```diff
  0xfffffe000aa821f8: ldp x29, x30, [sp], #0x10
- 0xfffffe000aa821fc: retabsppc 0xfffffe000aa821c8
+ 0xfffffe000aa158bc: retabsppc 0xfffffe000aa15888
```
##### `0xfffffe000aa82200` → `0xfffffe000aa158c0` (15 → 15 instrs)
```diff
  0xfffffe000aa82234: ldp x29, x30, [sp], #0x10
- 0xfffffe000aa82238: retabsppc 0xfffffe000aa82204
+ 0xfffffe000aa158f8: retabsppc 0xfffffe000aa158c4
```
##### `0xfffffe000aa8223c` → `0xfffffe000aa158fc` (38 → 38 instrs)
```diff
  0xfffffe000aa822c8: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa822cc: autibsppc 0xfffffe000aa82240
+ 0xfffffe000aa1598c: autibsppc 0xfffffe000aa15900
```
##### `0xfffffe000aa822d4` → `0xfffffe000aa15994` (38 → 38 instrs)
```diff
  0xfffffe000aa82360: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa82364: autibsppc 0xfffffe000aa822d8
+ 0xfffffe000aa15a24: autibsppc 0xfffffe000aa15998
```
##### `0xfffffe000aa8236c` → `0xfffffe000aa15a2c` (15 → 15 instrs)
```diff
  0xfffffe000aa8239c: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa823a0: autibsppc 0xfffffe000aa82370
+ 0xfffffe000aa15a60: autibsppc 0xfffffe000aa15a30
```
##### `0xfffffe000aa823d0` → `0xfffffe000aa15a90` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000aa82414: ldp x29, x30, [sp], #0x10
- 0xfffffe000aa82418: retabsppc 0xfffffe000aa823d4
+ 0xfffffe000aa15ad8: retabsppc 0xfffffe000aa15a94
```
##### `0xfffffe000aa8241c` → `0xfffffe000aa15adc` (28 → 28 instrs)
```diff
  0xfffffe000aa82484: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa82488: retabsppc 0xfffffe000aa82420
+ 0xfffffe000aa15b48: retabsppc 0xfffffe000aa15ae0
```
##### `0xfffffe000aa824a0` → `0xfffffe000aa15b60` (24 → 24 instrs)
```diff
  0xfffffe000aa824f8: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa824fc: retabsppc 0xfffffe000aa824a4
+ 0xfffffe000aa15bbc: retabsppc 0xfffffe000aa15b64
```
##### `0xfffffe000aa82500` → `0xfffffe000aa15bc0` (24 → 24 instrs)
```diff
  0xfffffe000aa82558: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa8255c: retabsppc 0xfffffe000aa82504
+ 0xfffffe000aa15c1c: retabsppc 0xfffffe000aa15bc4
```
##### `0xfffffe000aa82560` → `0xfffffe000aa15c20` (156 → 156 instrs)
```diff
  0xfffffe000aa827c8: add sp, sp, #0x40
- 0xfffffe000aa827cc: retabsppc 0xfffffe000aa82564
+ 0xfffffe000aa15e8c: retabsppc 0xfffffe000aa15c24
```
##### `0xfffffe000aa827d0` → `0xfffffe000aa15e90` (56 → 56 instrs)
```diff
  0xfffffe000aa828a8: add sp, sp, #0xa0
- 0xfffffe000aa828ac: retabsppc 0xfffffe000aa827d4
+ 0xfffffe000aa15f6c: retabsppc 0xfffffe000aa15e94
```
##### `0xfffffe000aa828b0` → `0xfffffe000aa15f70` (106 → 106 instrs)
```diff
  0xfffffe000aa82a28: add sp, sp, #0x70
- 0xfffffe000aa82a2c: retabsppc 0xfffffe000aa828b4
+ 0xfffffe000aa160ec: retabsppc 0xfffffe000aa15f74
```
##### `0xfffffe000aa82a58` → `0xfffffe000aa16118` (21 → 21 instrs)
```diff
  0xfffffe000aa82aa4: add sp, sp, #0x30
- 0xfffffe000aa82aa8: retabsppc 0xfffffe000aa82a5c
+ 0xfffffe000aa16168: retabsppc 0xfffffe000aa1611c
```
##### `0xfffffe000aa82ad0` → `0xfffffe000aa16190` (21 → 21 instrs)
```diff
  0xfffffe000aa82b1c: add sp, sp, #0x30
- 0xfffffe000aa82b20: retabsppc 0xfffffe000aa82ad4
+ 0xfffffe000aa161e0: retabsppc 0xfffffe000aa16194
```
##### `0xfffffe000aa82b24` → `0xfffffe000aa161e4` (18 → 18 instrs)
```diff
  0xfffffe000aa82b60: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa82b64: autibsppc 0xfffffe000aa82b28
+ 0xfffffe000aa16224: autibsppc 0xfffffe000aa161e8
```
##### `0xfffffe000aa82b6c` → `0xfffffe000aa1622c` (15 → 15 instrs)
```diff
  0xfffffe000aa82b9c: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa82ba0: autibsppc 0xfffffe000aa82b70
+ 0xfffffe000aa16260: autibsppc 0xfffffe000aa16230
```
##### `0xfffffe000aa82bb0` → `0xfffffe000aa16270` (21 → 21 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000aa82bfc: ldp x29, x30, [sp], #0x10
- 0xfffffe000aa82c00: retabsppc 0xfffffe000aa82bb4
+ 0xfffffe000aa162c0: retabsppc 0xfffffe000aa16274
```
##### `0xfffffe000aa82c14` → `0xfffffe000aa162d4` (7 → 7 instrs — refs: '/Library/Caches/com.apple.xbs/58AF0CA6-0167-4385-9E06-3D71E2', '/Library/Caches/com.apple.xbs/C80A3354-E76F-4683-ACEB-287084')
```diff
  0xfffffe000aa82c18: adrp x8, 0xfffffe0007dd1000
- 0xfffffe000aa82c1c: add x8, x8, #0xdca
+ 0xfffffe000aa162dc: add x8, x8, #0xca
```
##### `0xfffffe000aa82c60` → `0xfffffe000aa16320` (51 → 51 instrs)
```diff
  0xfffffe000aa82d20: add sp, sp, #0xf0
- 0xfffffe000aa82d24: retabsppc 0xfffffe000aa82c64
+ 0xfffffe000aa163e4: retabsppc 0xfffffe000aa16324
```
##### `0xfffffe000aa82d2c` → `0xfffffe000aa163ec` (65 → 65 instrs)
```diff
  0xfffffe000aa82e24: add sp, sp, #0x110
- 0xfffffe000aa82e28: retabsppc 0xfffffe000aa82d30
+ 0xfffffe000aa164e8: retabsppc 0xfffffe000aa163f0
```
##### `0xfffffe000aa8321c` → `0xfffffe000aa168dc` (230 → 230 instrs)
```diff
  0xfffffe000aa835a4: add sp, sp, #0x150
- 0xfffffe000aa835a8: retabsppc 0xfffffe000aa83220
+ 0xfffffe000aa16c68: retabsppc 0xfffffe000aa168e0
```
##### `0xfffffe000aa83928` → `0xfffffe000aa16fe8` (210 → 210 instrs)
```diff
  0xfffffe000aa83c60: add sp, sp, #0x130
- 0xfffffe000aa83c64: retabsppc 0xfffffe000aa8392c
+ 0xfffffe000aa17324: retabsppc 0xfffffe000aa16fec
```
##### `0xfffffe000aa83c70` → `0xfffffe000aa17330` (210 → 210 instrs)
```diff
  0xfffffe000aa83fa8: add sp, sp, #0x130
- 0xfffffe000aa83fac: retabsppc 0xfffffe000aa83c74
+ 0xfffffe000aa1766c: retabsppc 0xfffffe000aa17334
```
##### `0xfffffe000aa83fb8` → `0xfffffe000aa17678` (22 → 22 instrs)
```diff
  0xfffffe000aa84008: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa8400c: retabsppc 0xfffffe000aa83fbc
+ 0xfffffe000aa176cc: retabsppc 0xfffffe000aa1767c
```
##### `0xfffffe000aa84010` → `0xfffffe000aa176d0` (29 → 29 instrs)
```diff
  0xfffffe000aa8407c: ldp x22, x21, [sp], #0x30
- 0xfffffe000aa84080: retabsppc 0xfffffe000aa84014
+ 0xfffffe000aa17740: retabsppc 0xfffffe000aa176d4
```
##### `0xfffffe000aa840a0` → `0xfffffe000aa17760` (11 → 11 instrs)
```diff
  0xfffffe000aa840c4: add sp, sp, #0x20
- 0xfffffe000aa840c8: retabsppc 0xfffffe000aa840a4
+ 0xfffffe000aa17788: retabsppc 0xfffffe000aa17764
```
##### `0xfffffe000aa840cc` → `0xfffffe000aa1778c` (47 → 47 instrs)
```diff
  0xfffffe000aa84180: add sp, sp, #0x60
- 0xfffffe000aa84184: retabsppc 0xfffffe000aa840d0
+ 0xfffffe000aa17844: retabsppc 0xfffffe000aa17790
```
##### `0xfffffe000aa84188` → `0xfffffe000aa17848` (407 → 407 instrs)
```diff
  0xfffffe000aa847b0: add sp, sp, #0xf0
- 0xfffffe000aa847b4: retabsppc 0xfffffe000aa8418c
+ 0xfffffe000aa17e74: retabsppc 0xfffffe000aa1784c
```
##### `0xfffffe000aa847e4` → `0xfffffe000aa17ea4` (174 → 174 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aa84a70: add sp, sp, #0x60
- 0xfffffe000aa84a74: retabsppc 0xfffffe000aa847e8
+ 0xfffffe000aa18134: retabsppc 0xfffffe000aa17ea8
```
##### `0xfffffe000aa84a9c` → `0xfffffe000aa1815c` (164 → 164 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aa84d00: add sp, sp, #0x60
- 0xfffffe000aa84d04: retabsppc 0xfffffe000aa84aa0
+ 0xfffffe000aa183c4: retabsppc 0xfffffe000aa18160
```
##### `0xfffffe000aa84d2c` → `0xfffffe000aa183ec` (164 → 164 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aa84f90: add sp, sp, #0x60
- 0xfffffe000aa84f94: retabsppc 0xfffffe000aa84d30
+ 0xfffffe000aa18654: retabsppc 0xfffffe000aa183f0
```
##### `0xfffffe000aa84fc8` → `0xfffffe000aa18688` (139 → 139 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aa85188: add sp, sp, #0x120
- 0xfffffe000aa8518c: retabsppc 0xfffffe000aa84fcc
+ 0xfffffe000aa1884c: retabsppc 0xfffffe000aa1868c
```
##### `0xfffffe000aa851f4` → `0xfffffe000aa188b4` (152 → 152 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffe000aa85410: add sp, sp, #0x130
- 0xfffffe000aa85414: retabsppc 0xfffffe000aa851f8
+ 0xfffffe000aa18ad4: retabsppc 0xfffffe000aa188b8
```
##### `0xfffffe000aa85560` → `0xfffffe000aa18c20` (151 → 151 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aa85780: add sp, sp, #0x120
- 0xfffffe000aa85784: retabsppc 0xfffffe000aa85564
+ 0xfffffe000aa18e44: retabsppc 0xfffffe000aa18c24
```
##### `0xfffffe000aa857bc` → `0xfffffe000aa18e7c` (170 → 170 instrs)
```diff
  0xfffffe000aa85a40: add sp, sp, #0x140
- 0xfffffe000aa85a44: retabsppc 0xfffffe000aa857c0
+ 0xfffffe000aa19104: retabsppc 0xfffffe000aa18e80
```
##### `0xfffffe000aa85a70` → `0xfffffe000aa19130` (95 → 95 instrs)
```diff
  0xfffffe000aa85bd8: add sp, sp, #0xf0
- 0xfffffe000aa85bdc: retabsppc 0xfffffe000aa85a74
+ 0xfffffe000aa1929c: retabsppc 0xfffffe000aa19134
```
##### `0xfffffe000aa85bec` → `0xfffffe000aa192ac` (115 → 115 instrs)
```diff
  0xfffffe000aa85dac: add sp, sp, #0x160
- 0xfffffe000aa85db0: retabsppc 0xfffffe000aa85bf0
+ 0xfffffe000aa19470: retabsppc 0xfffffe000aa192b0
```
##### `0xfffffe000aa85dc4` → `0xfffffe000aa19484` (93 → 93 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aa85f0c: add sp, sp, #0x120
- 0xfffffe000aa85f10: retabsppc 0xfffffe000aa85dc8
+ 0xfffffe000aa195d0: retabsppc 0xfffffe000aa19488
```
##### `0xfffffe000aa85f38` → `0xfffffe000aa195f8` (102 → 102 instrs)
```diff
  0xfffffe000aa860bc: add sp, sp, #0x110
- 0xfffffe000aa860c0: retabsppc 0xfffffe000aa85f3c
+ 0xfffffe000aa19780: retabsppc 0xfffffe000aa195fc
```
</details>

## `com.apple.driver.IODARTFamily` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe00079f24a0` → `0xfffffe00079d72f0`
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
| `0xfffffe000a174ad0` | `0xfffffe000a107ca0` | `280 → 280` | `7` | — |
| `0xfffffe000a17f7e4` | `0xfffffe000a1129b4` | `375 → 375` | `4` | `callPlatformFunction`, `IODARTMapper`, `(%s) %s::%s: passed object %p is not IODARTVMAllocator\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a175970` | `0xfffffe000a108b40` | `30 → 30` | `2` | — |
| `0xfffffe000a17a9a0` | `0xfffffe000a10db70` | `95 → 95` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a17af54` | `0xfffffe000a10e124` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a17afd8` | `0xfffffe000a10e1a8` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a17b4e4` | `0xfffffe000a10e6b4` | `78 → 78` | `2` | `_iomdCacheReclaimStop`, `IODARTMapper`, `(%s) %s::%s: result=%d,_reclaimScheduled=%d\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a17daa0` | `0xfffffe000a110c70` | `112 → 112` | `2` | `_iovmFree`, `IODARTMapper`, `(%s) %s::%s: free request at 0x%08x has different number of clie…`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a183fc4` | `0xfffffe000a117194` | `388 → 388` | `2` | `retrieveVMLimits`, `externalMethod`, `IODARTMapperClient`, `(%s) %s::%s: GetAllocations: no structure or descriptor\n` |
| `0xfffffe000a172950` | `0xfffffe000a105b20` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a1729a4` | `0xfffffe000a105b74` | `17 → 17` | `1` | `dead-mappings` |
| `0xfffffe000a172a00` | `0xfffffe000a105bd0` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a172a84` | `0xfffffe000a105c54` | `367 → 367` | `1` | `dart-options`, `smmu-options`, `manual-availability`, `relaxed-rw-protections`, +12 more |
| `0xfffffe000a173040` | `0xfffffe000a106210` | `31 → 31` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a1730bc` | `0xfffffe000a10628c` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a173220` | `0xfffffe000a1063f0` | `45 → 45` | `1` | — |
| `0xfffffe000a1732d4` | `0xfffffe000a1064a4` | `13 → 13` | `1` | — |
| `0xfffffe000a173324` | `0xfffffe000a1064f4` | `39 → 39` | `1` | — |
| `0xfffffe000a1733c0` | `0xfffffe000a106590` | `60 → 60` | `1` | — |
| `0xfffffe000a1734b0` | `0xfffffe000a106680` | `39 → 39` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a17357c` | `0xfffffe000a10674c` | `209 → 209` | `1` | `pt-region-%d`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a1738c0` | `0xfffffe000a106a90` | `83 → 83` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a173a0c` | `0xfffffe000a106bdc` | `77 → 77` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a173b40` | `0xfffffe000a106d10` | `109 → 109` | `1` | `%s(%d): L%u(%d) page table @ %p:\n`, `  %016llx`, `%s L%u(%d): %04X:`, `%s\n` |
| `0xfffffe000a173cf4` | `0xfffffe000a106ec4` | `50 → 50` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a173dbc` | `0xfffffe000a106f8c` | `648 → 648` | `1` | `real-time`, `l%u-tt-%u`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, +3 more |
| `0xfffffe000a174828` | `0xfffffe000a1079f8` | `57 → 57` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a174958` | `0xfffffe000a107b28` | `43 → 43` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a174a28` | `0xfffffe000a107bf8` | `42 → 42` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a174f30` | `0xfffffe000a108100` | `40 → 40` | `1` | — |
| `0xfffffe000a174fe8` | `0xfffffe000a1081b8` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a17514c` | `0xfffffe000a10831c` | `171 → 171` | `1` | `_errorHandlerUnregister`, `IODART`, `(%s) %s::%s: client_function=%p,%p clientObject=%p,%p clientOpti…`, `/IODART.cpp`, +1 more |
| `0xfffffe000a175434` | `0xfffffe000a108604` | `13 → 13` | `1` | — |
| `0xfffffe000a175468` | `0xfffffe000a108638` | `19 → 19` | `1` | — |
| `0xfffffe000a17553c` | `0xfffffe000a10870c` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a175590` | `0xfffffe000a108760` | `14 → 14` | `1` | — |
| `0xfffffe000a1755c8` | `0xfffffe000a108798` | `14 → 14` | `1` | — |
| `0xfffffe000a175610` | `0xfffffe000a1087e0` | `15 → 15` | `1` | — |
| `0xfffffe000a175674` | `0xfffffe000a108844` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a1756c0` | `0xfffffe000a108890` | `27 → 27` | `1` | — |
| `0xfffffe000a175740` | `0xfffffe000a108910` | `23 → 23` | `1` | — |
| `0xfffffe000a17579c` | `0xfffffe000a10896c` | `23 → 23` | `1` | — |
| `0xfffffe000a1757f8` | `0xfffffe000a1089c8` | `27 → 27` | `1` | — |
| `0xfffffe000a175864` | `0xfffffe000a108a34` | `45 → 45` | `1` | — |
| `0xfffffe000a175918` | `0xfffffe000a108ae8` | `22 → 22` | `1` | — |
| `0xfffffe000a175ab8` | `0xfffffe000a108c88` | `38 → 38` | `1` | `IODART`, `IODARTMapperNub` |
| `0xfffffe000a175b50` | `0xfffffe000a108d20` | `12 → 12` | `1` | — |
| `0xfffffe000a175b9c` | `0xfffffe000a108d6c` | `19 → 19` | `1` | `IODARTClient` |
| `0xfffffe000a175bf0` | `0xfffffe000a108dc0` | `14 → 14` | `1` | — |
| `0xfffffe000a175c28` | `0xfffffe000a108df8` | `14 → 14` | `1` | — |
| `0xfffffe000a175c70` | `0xfffffe000a108e40` | `15 → 15` | `1` | — |
| `0xfffffe000a175cd4` | `0xfffffe000a108ea4` | `19 → 19` | `1` | `IODARTClient` |
| `0xfffffe000a175d20` | `0xfffffe000a108ef0` | `27 → 27` | `1` | — |
| `0xfffffe000a175da0` | `0xfffffe000a108f70` | `23 → 23` | `1` | — |
| `0xfffffe000a175dfc` | `0xfffffe000a108fcc` | `23 → 23` | `1` | — |
| `0xfffffe000a175e60` | `0xfffffe000a109030` | `33 → 33` | `1` | — |
| `0xfffffe000a175ee4` | `0xfffffe000a1090b4` | `77 → 77` | `1` | `destroyMapper` |
| `0xfffffe000a176018` | `0xfffffe000a1091e8` | `32 → 32` | `1` | — |
| `0xfffffe000a176098` | `0xfffffe000a109268` | `96 → 96` | `1` | `_mapClientBuffer`, `IODARTClient`, `(%s) %s::%s: descriptor map failed\n`, `/IODARTClient.cpp`, +1 more |
| `0xfffffe000a176218` | `0xfffffe000a1093e8` | `62 → 62` | `1` | — |
| … | … | … | … | _154 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 214)</i></summary>

##### `0xfffffe000a174ad0` → `0xfffffe000a107ca0` (280 → 280 instrs)
```diff
  0xfffffe000a174b7c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a174b80: autibsppc 0xfffffe000a174ad4
+ 0xfffffe000a107d50: autibsppc 0xfffffe000a107ca4
  0xfffffe000a174bc8: ldp x26, x25, [sp], #0x50
- 0xfffffe000a174bcc: autibsppc 0xfffffe000a174ad4
+ 0xfffffe000a107d9c: autibsppc 0xfffffe000a107ca4
  0xfffffe000a174c00: ldp x26, x25, [sp], #0x50
- 0xfffffe000a174c04: retabsppc 0xfffffe000a174ad4
+ 0xfffffe000a107dd4: retabsppc 0xfffffe000a107ca4
  0xfffffe000a174cec: ldp x26, x25, [sp], #0x50
- 0xfffffe000a174cf0: autibsppc 0xfffffe000a174ad4
+ 0xfffffe000a107ec0: autibsppc 0xfffffe000a107ca4
  0xfffffe000a174dc0: ldp x26, x25, [sp], #0x50
- 0xfffffe000a174dc4: autibsppc 0xfffffe000a174ad4
+ 0xfffffe000a107f94: autibsppc 0xfffffe000a107ca4
  0xfffffe000a174e68: ldp x26, x25, [sp], #0x50
- 0xfffffe000a174e6c: autibsppc 0xfffffe000a174ad4
+ 0xfffffe000a10803c: autibsppc 0xfffffe000a107ca4
  0xfffffe000a174f1c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a174f20: autibsppc 0xfffffe000a174ad4
+ 0xfffffe000a1080f0: autibsppc 0xfffffe000a107ca4
```
##### `0xfffffe000a17f7e4` → `0xfffffe000a1129b4` (375 → 375 instrs — refs: 'callPlatformFunction', 'IODARTMapper', '(%s) %s::%s: passed object %p is not IODARTVMAllocator\n')
```diff
  0xfffffe000a17fa48: add sp, sp, #0x90
- 0xfffffe000a17fa4c: autibsppc 0xfffffe000a17f7e8
+ 0xfffffe000a112c1c: autibsppc 0xfffffe000a1129b8
  0xfffffe000a17fae0: add sp, sp, #0x90
- 0xfffffe000a17fae4: autibsppc 0xfffffe000a17f7e8
+ 0xfffffe000a112cb4: autibsppc 0xfffffe000a1129b8
  0xfffffe000a17fbec: add sp, sp, #0x90
- 0xfffffe000a17fbf0: retabsppc 0xfffffe000a17f7e8
+ 0xfffffe000a112dc0: retabsppc 0xfffffe000a1129b8
  0xfffffe000a17fc30: add sp, sp, #0x90
- 0xfffffe000a17fc34: autibsppc 0xfffffe000a17f7e8
+ 0xfffffe000a112e04: autibsppc 0xfffffe000a1129b8
```
##### `0xfffffe000a175970` → `0xfffffe000a108b40` (30 → 30 instrs)
```diff
  0xfffffe000a1759a8: ldp x22, x21, [sp], #0x30
- 0xfffffe000a1759ac: retabsppc 0xfffffe000a175974
+ 0xfffffe000a108b7c: retabsppc 0xfffffe000a108b44
  0xfffffe000a1759d4: ldp x22, x21, [sp], #0x30
- 0xfffffe000a1759d8: autibsppc 0xfffffe000a175974
+ 0xfffffe000a108ba8: autibsppc 0xfffffe000a108b44
```
##### `0xfffffe000a17a9a0` → `0xfffffe000a10db70` (95 → 95 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a17a9ec: add sp, sp, #0x40
- 0xfffffe000a17a9f0: retabsppc 0xfffffe000a17a9a4
+ 0xfffffe000a10dbc0: retabsppc 0xfffffe000a10db74
  0xfffffe000a17aab8: add sp, sp, #0x40
- 0xfffffe000a17aabc: autibsppc 0xfffffe000a17a9a4
+ 0xfffffe000a10dc8c: autibsppc 0xfffffe000a10db74
```
##### `0xfffffe000a17af54` → `0xfffffe000a10e124` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a17af98: add sp, sp, #0x40
- 0xfffffe000a17af9c: autibsppc 0xfffffe000a17af58
+ 0xfffffe000a10e16c: autibsppc 0xfffffe000a10e128
  0xfffffe000a17afac: add sp, sp, #0x40
- 0xfffffe000a17afb0: retabsppc 0xfffffe000a17af58
+ 0xfffffe000a10e180: retabsppc 0xfffffe000a10e128
```
##### `0xfffffe000a17afd8` → `0xfffffe000a10e1a8` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a17b01c: add sp, sp, #0x40
- 0xfffffe000a17b020: autibsppc 0xfffffe000a17afdc
+ 0xfffffe000a10e1f0: autibsppc 0xfffffe000a10e1ac
  0xfffffe000a17b030: add sp, sp, #0x40
- 0xfffffe000a17b034: retabsppc 0xfffffe000a17afdc
+ 0xfffffe000a10e204: retabsppc 0xfffffe000a10e1ac
```
##### `0xfffffe000a17b4e4` → `0xfffffe000a10e6b4` (78 → 78 instrs — refs: '_iomdCacheReclaimStop', 'IODARTMapper', '(%s) %s::%s: result=%d,_reclaimScheduled=%d\n')
```diff
  0xfffffe000a17b5ac: add sp, sp, #0x50
- 0xfffffe000a17b5b0: retabsppc 0xfffffe000a17b4e8
+ 0xfffffe000a10e780: retabsppc 0xfffffe000a10e6b8
  0xfffffe000a17b5ec: add sp, sp, #0x50
- 0xfffffe000a17b5f0: autibsppc 0xfffffe000a17b4e8
+ 0xfffffe000a10e7c0: autibsppc 0xfffffe000a10e6b8
```
##### `0xfffffe000a17daa0` → `0xfffffe000a110c70` (112 → 112 instrs — refs: '_iovmFree', 'IODARTMapper', '(%s) %s::%s: free request at 0x%08x has different number of ')
```diff
  0xfffffe000a17db78: add sp, sp, #0xa0
- 0xfffffe000a17db7c: autibsppc 0xfffffe000a17daa4
+ 0xfffffe000a110d4c: autibsppc 0xfffffe000a110c74
  0xfffffe000a17dc34: add sp, sp, #0xa0
- 0xfffffe000a17dc38: retabsppc 0xfffffe000a17daa4
+ 0xfffffe000a110e08: retabsppc 0xfffffe000a110c74
```
##### `0xfffffe000a183fc4` → `0xfffffe000a117194` (388 → 388 instrs — refs: 'retrieveVMLimits', 'externalMethod', 'IODARTMapperClient')
```diff
  0xfffffe000a1843e0: add sp, sp, #0xa0
- 0xfffffe000a1843e4: autibsppc 0xfffffe000a183fc8
+ 0xfffffe000a1175b4: autibsppc 0xfffffe000a117198
  0xfffffe000a18442c: add sp, sp, #0xa0
- 0xfffffe000a184430: retabsppc 0xfffffe000a183fc8
+ 0xfffffe000a117600: retabsppc 0xfffffe000a117198
```
##### `0xfffffe000a172950` → `0xfffffe000a105b20` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a172994: ldp x29, x30, [sp], #0x10
- 0xfffffe000a172998: retabsppc 0xfffffe000a172954
+ 0xfffffe000a105b68: retabsppc 0xfffffe000a105b24
```
##### `0xfffffe000a1729a4` → `0xfffffe000a105b74` (17 → 17 instrs — refs: 'dead-mappings')
```diff
  0xfffffe000a1729e0: ldp x29, x30, [sp], #0x10
- 0xfffffe000a1729e4: retabsppc 0xfffffe000a1729a8
+ 0xfffffe000a105bb4: retabsppc 0xfffffe000a105b78
```
##### `0xfffffe000a172a00` → `0xfffffe000a105bd0` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a172a44: ldp x29, x30, [sp], #0x10
- 0xfffffe000a172a48: retabsppc 0xfffffe000a172a04
+ 0xfffffe000a105c18: retabsppc 0xfffffe000a105bd4
```
##### `0xfffffe000a172a84` → `0xfffffe000a105c54` (367 → 367 instrs — refs: 'dart-options', 'smmu-options', 'manual-availability')
```diff
  0xfffffe000a172f94: add sp, sp, #0x60
- 0xfffffe000a172f98: retabsppc 0xfffffe000a172a88
+ 0xfffffe000a106168: retabsppc 0xfffffe000a105c58
```
##### `0xfffffe000a173040` → `0xfffffe000a106210` (31 → 31 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a173084: add sp, sp, #0x30
- 0xfffffe000a173088: retabsppc 0xfffffe000a173044
+ 0xfffffe000a106258: retabsppc 0xfffffe000a106214
```
##### `0xfffffe000a1730bc` → `0xfffffe000a10628c` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a1731e8: add sp, sp, #0x50
- 0xfffffe000a1731ec: autibsppc 0xfffffe000a1730c0
+ 0xfffffe000a1063bc: autibsppc 0xfffffe000a106290
```
##### `0xfffffe000a173220` → `0xfffffe000a1063f0` (45 → 45 instrs)
```diff
  0xfffffe000a1732cc: ldp x22, x21, [sp], #0x30
- 0xfffffe000a1732d0: retabsppc 0xfffffe000a173224
+ 0xfffffe000a1064a0: retabsppc 0xfffffe000a1063f4
```
##### `0xfffffe000a1732d4` → `0xfffffe000a1064a4` (13 → 13 instrs)
```diff
  0xfffffe000a173300: ldp x20, x19, [sp], #0x20
- 0xfffffe000a173304: retabsppc 0xfffffe000a1732d8
+ 0xfffffe000a1064d4: retabsppc 0xfffffe000a1064a8
```
##### `0xfffffe000a173324` → `0xfffffe000a1064f4` (39 → 39 instrs)
```diff
  0xfffffe000a1733b4: ldp x22, x21, [sp], #0x30
- 0xfffffe000a1733b8: autibsppc 0xfffffe000a173324
+ 0xfffffe000a106588: autibsppc 0xfffffe000a1064f4
```
##### `0xfffffe000a1733c0` → `0xfffffe000a106590` (60 → 60 instrs)
```diff
  0xfffffe000a1734a8: ldp x22, x21, [sp], #0x30
- 0xfffffe000a1734ac: retabsppc 0xfffffe000a1733c4
+ 0xfffffe000a10667c: retabsppc 0xfffffe000a106594
```
##### `0xfffffe000a1734b0` → `0xfffffe000a106680` (39 → 39 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a173520: add sp, sp, #0x40
- 0xfffffe000a173524: retabsppc 0xfffffe000a1734b4
+ 0xfffffe000a1066f4: retabsppc 0xfffffe000a106684
```
##### `0xfffffe000a17357c` → `0xfffffe000a10674c` (209 → 209 instrs — refs: 'pt-region-%d', '/IODART.cpp', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a173824: add sp, sp, #0x110
- 0xfffffe000a173828: retabsppc 0xfffffe000a173580
+ 0xfffffe000a1069f8: retabsppc 0xfffffe000a106750
```
##### `0xfffffe000a1738c0` → `0xfffffe000a106a90` (83 → 83 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a1739d4: add sp, sp, #0x30
- 0xfffffe000a1739d8: retabsppc 0xfffffe000a1738c4
+ 0xfffffe000a106ba8: retabsppc 0xfffffe000a106a94
```
##### `0xfffffe000a173a0c` → `0xfffffe000a106bdc` (77 → 77 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a173ae4: add sp, sp, #0x70
- 0xfffffe000a173ae8: retabsppc 0xfffffe000a173a10
+ 0xfffffe000a106cb8: retabsppc 0xfffffe000a106be0
```
##### `0xfffffe000a173b40` → `0xfffffe000a106d10` (109 → 109 instrs — refs: '%s(%d): L%u(%d) page table @ %p:\n', '  %016llx', '%s L%u(%d): %04X:')
```diff
  0xfffffe000a173c08: add sp, sp, #0x1a0
- 0xfffffe000a173c0c: retabsppc 0xfffffe000a173b44
+ 0xfffffe000a106ddc: retabsppc 0xfffffe000a106d14
```
##### `0xfffffe000a173cf4` → `0xfffffe000a106ec4` (50 → 50 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a173d6c: add sp, sp, #0x30
- 0xfffffe000a173d70: retabsppc 0xfffffe000a173cf8
+ 0xfffffe000a106f40: retabsppc 0xfffffe000a106ec8
```
##### `0xfffffe000a173dbc` → `0xfffffe000a106f8c` (648 → 648 instrs — refs: 'real-time', 'l%u-tt-%u', '/IODART.cpp')
```diff
  0xfffffe000a174710: add sp, sp, #0x130
- 0xfffffe000a174714: retabsppc 0xfffffe000a173dc0
+ 0xfffffe000a1078e4: retabsppc 0xfffffe000a106f90
```
##### `0xfffffe000a174828` → `0xfffffe000a1079f8` (57 → 57 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a1748bc: add sp, sp, #0x30
- 0xfffffe000a1748c0: retabsppc 0xfffffe000a17482c
+ 0xfffffe000a107a90: retabsppc 0xfffffe000a1079fc
```
##### `0xfffffe000a174958` → `0xfffffe000a107b28` (43 → 43 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a1749d8: add sp, sp, #0x40
- 0xfffffe000a1749dc: retabsppc 0xfffffe000a17495c
+ 0xfffffe000a107bac: retabsppc 0xfffffe000a107b2c
```
##### `0xfffffe000a174a28` → `0xfffffe000a107bf8` (42 → 42 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a174a98: add sp, sp, #0x40
- 0xfffffe000a174a9c: autibsppc 0xfffffe000a174a2c
+ 0xfffffe000a107c6c: autibsppc 0xfffffe000a107bfc
```
##### `0xfffffe000a174f30` → `0xfffffe000a108100` (40 → 40 instrs)
```diff
  0xfffffe000a174fc8: ldp x24, x23, [sp], #0x40
- 0xfffffe000a174fcc: retabsppc 0xfffffe000a174f34
+ 0xfffffe000a10819c: retabsppc 0xfffffe000a108104
```
##### `0xfffffe000a174fe8` → `0xfffffe000a1081b8` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a175120: add sp, sp, #0x70
- 0xfffffe000a175124: retabsppc 0xfffffe000a174fec
+ 0xfffffe000a1082f4: retabsppc 0xfffffe000a1081bc
```
##### `0xfffffe000a17514c` → `0xfffffe000a10831c` (171 → 171 instrs — refs: '_errorHandlerUnregister', 'IODART', '(%s) %s::%s: client_function=%p,%p clientObject=%p,%p client')
```diff
  0xfffffe000a1753bc: add sp, sp, #0xd0
- 0xfffffe000a1753c0: retabsppc 0xfffffe000a175150
+ 0xfffffe000a108590: retabsppc 0xfffffe000a108320
```
##### `0xfffffe000a175434` → `0xfffffe000a108604` (13 → 13 instrs)
```diff
  0xfffffe000a175460: add sp, sp, #0x20
- 0xfffffe000a175464: retabsppc 0xfffffe000a175438
+ 0xfffffe000a108634: retabsppc 0xfffffe000a108608
```
##### `0xfffffe000a175468` → `0xfffffe000a108638` (19 → 19 instrs)
```diff
  0xfffffe000a1754ac: ldp x20, x19, [sp], #0x20
- 0xfffffe000a1754b0: retabsppc 0xfffffe000a17546c
+ 0xfffffe000a108680: retabsppc 0xfffffe000a10863c
```
##### `0xfffffe000a17553c` → `0xfffffe000a10870c` (19 → 19 instrs — refs: 'IODARTMapperNub')
```diff
  0xfffffe000a175580: ldp x29, x30, [sp], #0x10
- 0xfffffe000a175584: retabsppc 0xfffffe000a175540
+ 0xfffffe000a108754: retabsppc 0xfffffe000a108710
```
##### `0xfffffe000a175590` → `0xfffffe000a108760` (14 → 14 instrs)
```diff
  0xfffffe000a1755c0: ldp x29, x30, [sp], #0x10
- 0xfffffe000a1755c4: retabsppc 0xfffffe000a175594
+ 0xfffffe000a108794: retabsppc 0xfffffe000a108764
```
##### `0xfffffe000a1755c8` → `0xfffffe000a108798` (14 → 14 instrs)
```diff
  0xfffffe000a1755f8: ldp x29, x30, [sp], #0x10
- 0xfffffe000a1755fc: retabsppc 0xfffffe000a1755cc
+ 0xfffffe000a1087cc: retabsppc 0xfffffe000a10879c
```
##### `0xfffffe000a175610` → `0xfffffe000a1087e0` (15 → 15 instrs)
```diff
  0xfffffe000a175640: ldp x20, x19, [sp], #0x20
- 0xfffffe000a175644: autibsppc 0xfffffe000a175614
+ 0xfffffe000a108814: autibsppc 0xfffffe000a1087e4
```
##### `0xfffffe000a175674` → `0xfffffe000a108844` (19 → 19 instrs — refs: 'IODARTMapperNub')
```diff
  0xfffffe000a1756b8: ldp x29, x30, [sp], #0x10
- 0xfffffe000a1756bc: retabsppc 0xfffffe000a175678
+ 0xfffffe000a10888c: retabsppc 0xfffffe000a108848
```
##### `0xfffffe000a1756c0` → `0xfffffe000a108890` (27 → 27 instrs)
```diff
  0xfffffe000a175724: ldp x20, x19, [sp], #0x20
- 0xfffffe000a175728: retabsppc 0xfffffe000a1756c4
+ 0xfffffe000a1088f8: retabsppc 0xfffffe000a108894
```
</details>
