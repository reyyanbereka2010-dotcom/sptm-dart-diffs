# DART High-Level Diff: 27.2 beta (24B5084k) → 27.2 beta 2 (24B5089g)

## Kext Overview

| Kext | Status | Functions (Old → New) | Changed / Added / Removed | Strings (+/-) |
| :--- | :--- | :---: | :---: | :---: |
| `com.apple.driver.AppleT8110DART` | `changed` | `171 → 171` | `81 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.AudioSharedDARTMapperProxy` | `changed` | `158 → 158` | `59 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.IODARTFamily` | `changed` | `398 → 398` | `222 / +1 / -1` | `+0 / -0` |

## `com.apple.driver.AppleT8110DART` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe00077b6580` → `0xfffffe00077b7280`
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
| `0xfffffe000980a1a8` | `0xfffffe000980bb78` | `71 → 71` | `2` | — |
| `0xfffffe000980b8e0` | `0xfffffe000980d2b0` | `69 → 69` | `2` | — |
| `0xfffffe000980cb08` | `0xfffffe000980e4d8` | `19 → 19` | `2` | — |
| `0xfffffe000980dcbc` | `0xfffffe000980f68c` | `416 → 416` | `2` | `SMMU`, `DART`, ` after shutdown`, `_fatalException`, +28 more |
| `0xfffffe00098102d0` | `0xfffffe0009811ca0` | `44 → 44` | `2` | — |
| `0xfffffe0009805cf0` | `0xfffffe00098076c0` | `19 → 19` | `1` | `AppleT8110DART` |
| `0xfffffe0009805d44` | `0xfffffe0009807714` | `14 → 14` | `1` | — |
| `0xfffffe0009805d7c` | `0xfffffe000980774c` | `14 → 14` | `1` | — |
| `0xfffffe0009805dc4` | `0xfffffe0009807794` | `15 → 15` | `1` | — |
| `0xfffffe0009805e28` | `0xfffffe00098077f8` | `19 → 19` | `1` | `AppleT8110DART` |
| `0xfffffe0009805e74` | `0xfffffe0009807844` | `27 → 27` | `1` | — |
| `0xfffffe0009805ef4` | `0xfffffe00098078c4` | `23 → 23` | `1` | — |
| `0xfffffe0009805f50` | `0xfffffe0009807920` | `23 → 23` | `1` | — |
| `0xfffffe0009805fac` | `0xfffffe000980797c` | `638 → 638` | `1` | `start`, `AppleT8110DART`, `(%s) %s::%s: Full state capture log option ignored -- requires l…`, `dart-id`, +8 more |
| `0xfffffe00098069a4` | `0xfffffe0009808374` | `1034 → 1034` | `1` | `sids`, `bypass`, `bypass-address`, `pio-granularity`, +53 more |
| `0xfffffe00098079cc` | `0xfffffe000980939c` | `1446 → 1446` | `1` | `protection-granularity`, `vm-size`, `vm-base`, `vm-alignment`, +23 more |
| `0xfffffe0009809064` | `0xfffffe000980aa34` | `152 → 152` | `1` | `dart-tunables-instance-%d`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009809338` | `0xfffffe000980ad08` | `95 → 95` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00098094b4` | `0xfffffe000980ae84` | `599 → 599` | `1` | `dual-vc-llt-workaround-%d`, `filter-data-instance-%d`, `dapf-instance-%d`, `allow-dram-apf-slices-%d`, +7 more |
| `0xfffffe0009809e10` | `0xfffffe000980b7e0` | `128 → 128` | `1` | `clock-protection-slice-index`, `dart-ungang-shared-ps`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000980a010` | `0xfffffe000980b9e0` | `72 → 72` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000980a144` | `0xfffffe000980bb14` | `25 → 25` | `1` | — |
| `0xfffffe000980a2c4` | `0xfffffe000980bc94` | `255 → 255` | `1` | `_prepareForPowerDown`, `AppleT8110DART`, `(%s) %s::%s: TLIMITs clamped. Client reset required!\n`, `/AppleT8110DART.h`, +4 more |
| `0xfffffe000980a6c0` | `0xfffffe000980c090` | `28 → 28` | `1` | — |
| `0xfffffe000980a730` | `0xfffffe000980c100` | `53 → 53` | `1` | — |
| `0xfffffe000980a804` | `0xfffffe000980c1d4` | `85 → 85` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000980ab9c` | `0xfffffe000980c56c` | `74 → 74` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000980acc4` | `0xfffffe000980c694` | `168 → 168` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000980af64` | `0xfffffe000980c934` | `90 → 90` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000980b0cc` | `0xfffffe000980ca9c` | `109 → 109` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `"%s: failed to create dynamic SID %u for mapper %p: 0x%x" @%s:%d` |
| `0xfffffe000980b280` | `0xfffffe000980cc50` | `140 → 140` | `1` | `AppleT8110DART.cpp`, `"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffe000980b4b0` | `0xfffffe000980ce80` | `43 → 43` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `"%s: Unsupported DART version %x" @%s:%d` |
| `0xfffffe000980b570` | `0xfffffe000980cf40` | `35 → 35` | `1` | — |
| `0xfffffe000980b5fc` | `0xfffffe000980cfcc` | `31 → 31` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000980b678` | `0xfffffe000980d048` | `154 → 154` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000980b9f4` | `0xfffffe000980d3c4` | `40 → 40` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000980ba94` | `0xfffffe000980d464` | `144 → 144` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000980bd38` | `0xfffffe000980d708` | `177 → 177` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000980bffc` | `0xfffffe000980d9cc` | `189 → 189` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `(%s) %s:%u: VERIFY failed`, +2 more |
| `0xfffffe000980c2f0` | `0xfffffe000980dcc0` | `110 → 110` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000980c4a8` | `0xfffffe000980de78` | `65 → 65` | `1` | — |
| `0xfffffe000980c5c8` | `0xfffffe000980df98` | `75 → 75` | `1` | `%s-%d`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000980c6f4` | `0xfffffe000980e0c4` | `261 → 261` | `1` | `_interruptAction`, `AppleT8110DART`, `(%s) %s::%s: DART interrupt while dirty shutdown is in progress\…`, `(%s) %s::%s: Spurious DART/SMMU interrupt: interrupt index %d\n`, +2 more |
| `0xfffffe000980cb54` | `0xfffffe000980e524` | `64 → 64` | `1` | — |
| `0xfffffe000980cc54` | `0xfffffe000980e624` | `125 → 125` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000980ce48` | `0xfffffe000980e818` | `216 → 216` | `1` | `AppleT8110DART.cpp`, `"%s (%p): Segment table changed: md %p page %#x segmentRefs[%#ll…`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffe000980d1b0` | `0xfffffe000980eb80` | `81 → 81` | `1` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000980d2f4` | `0xfffffe000980ecc4` | `290 → 290` | `1` | `SMMU`, `DART`, ` after shutdown`, `_fatalExceptionPreGen2_2`, +26 more |
| `0xfffffe000980d77c` | `0xfffffe000980f14c` | `336 → 336` | `1` | `write`, `read`, ` after shutdown`, ` when unavailable`, +15 more |
| `0xfffffe000980e33c` | `0xfffffe000980fd0c` | `250 → 250` | `1` | `read`, `write`, ` after shutdown`, ` when unavailable`, +11 more |
| `0xfffffe000980e820` | `0xfffffe00098101f0` | `498 → 498` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `unknown`, +1 more |
| `0xfffffe000980efe8` | `0xfffffe00098109b8` | `10 → 10` | `1` | — |
| `0xfffffe000980f010` | `0xfffffe00098109e0` | `139 → 139` | `1` | — |
| `0xfffffe000980f23c` | `0xfffffe0009810c0c` | `224 → 224` | `1` | — |
| `0xfffffe000980f5bc` | `0xfffffe0009810f8c` | `54 → 54` | `1` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000980f694` | `0xfffffe0009811064` | `54 → 54` | `1` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000980f76c` | `0xfffffe000981113c` | `339 → 339` | `1` | `AppleT8110DART.cpp`, `no `, `"%s (%p): Secondary exception DART instance %u %sSID %d" @%s:%d`, `_secondaryException`, +9 more |
| `0xfffffe000980fcb8` | `0xfffffe0009811688` | `117 → 117` | `1` | `_interruptHandlerPreGen2_2`, `AppleT8110DART`, `(%s) %s::%s: DART interrupt while disabled by the client\n` |
| `0xfffffe000980fe8c` | `0xfffffe000981185c` | `176 → 176` | `1` | `_handleInterrupt`, `AppleT8110DART`, `(%s) %s::%s: DART interrupt while disabled by the client\n` |
| `0xfffffe0009810158` | `0xfffffe0009811b28` | `47 → 47` | `1` | — |
| … | … | … | … | _21 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 81)</i></summary>

##### `0xfffffe000980a1a8` → `0xfffffe000980bb78` (71 → 71 instrs)
```diff
  0xfffffe000980a1f4: ldp x22, x21, [sp], #0x30
- 0xfffffe000980a1f8: autibsppc 0xfffffe000980a1ac
+ 0xfffffe000980bbc8: autibsppc 0xfffffe000980bb7c
  0xfffffe000980a2b4: ldp x22, x21, [sp], #0x30
- 0xfffffe000980a2b8: retabsppc 0xfffffe000980a1ac
+ 0xfffffe000980bc88: retabsppc 0xfffffe000980bb7c
```
##### `0xfffffe000980b8e0` → `0xfffffe000980d2b0` (69 → 69 instrs)
```diff
  0xfffffe000980b974: ldp x22, x21, [sp], #0x30
- 0xfffffe000980b978: retabsppc 0xfffffe000980b8e4
+ 0xfffffe000980d348: retabsppc 0xfffffe000980d2b4
  0xfffffe000980b9e0: ldp x22, x21, [sp], #0x30
- 0xfffffe000980b9e4: autibsppc 0xfffffe000980b8e4
+ 0xfffffe000980d3b4: autibsppc 0xfffffe000980d2b4
```
##### `0xfffffe000980cb08` → `0xfffffe000980e4d8` (19 → 19 instrs)
```diff
  0xfffffe000980cb34: ldp x20, x19, [sp], #0x20
- 0xfffffe000980cb38: autibsppc 0xfffffe000980cb0c
+ 0xfffffe000980e508: autibsppc 0xfffffe000980e4dc
  0xfffffe000980cb48: ldp x20, x19, [sp], #0x20
- 0xfffffe000980cb4c: autibsppc 0xfffffe000980cb0c
+ 0xfffffe000980e51c: autibsppc 0xfffffe000980e4dc
```
##### `0xfffffe000980dcbc` → `0xfffffe000980f68c` (416 → 416 instrs — refs: 'SMMU', 'DART', ' after shutdown')
```diff
  0xfffffe000980dfdc: add sp, sp, #0xc0
- 0xfffffe000980dfe0: retabsppc 0xfffffe000980dcc0
+ 0xfffffe000980f9b0: retabsppc 0xfffffe000980f690
  0xfffffe000980e014: ldrsw x16, [x17, x16, lsl #2]
- 0xfffffe000980e018: adr x17, 0xfffffe000980e018
+ 0xfffffe000980f9e8: adr x17, 0xfffffe000980f9e8
```
##### `0xfffffe00098102d0` → `0xfffffe0009811ca0` (44 → 44 instrs)
```diff
  0xfffffe0009810364: ldp x20, x19, [sp], #0x20
- 0xfffffe0009810368: retabsppc 0xfffffe00098102d4
+ 0xfffffe0009811d38: retabsppc 0xfffffe0009811ca4
  0xfffffe0009810374: ldp x20, x19, [sp], #0x20
- 0xfffffe0009810378: autibsppc 0xfffffe00098102d4
+ 0xfffffe0009811d48: autibsppc 0xfffffe0009811ca4
```
##### `0xfffffe0009805cf0` → `0xfffffe00098076c0` (19 → 19 instrs — refs: 'AppleT8110DART')
```diff
  0xfffffe0009805d34: ldp x29, x30, [sp], #0x10
- 0xfffffe0009805d38: retabsppc 0xfffffe0009805cf4
+ 0xfffffe0009807708: retabsppc 0xfffffe00098076c4
```
##### `0xfffffe0009805d44` → `0xfffffe0009807714` (14 → 14 instrs)
```diff
  0xfffffe0009805d74: ldp x29, x30, [sp], #0x10
- 0xfffffe0009805d78: retabsppc 0xfffffe0009805d48
+ 0xfffffe0009807748: retabsppc 0xfffffe0009807718
```
##### `0xfffffe0009805d7c` → `0xfffffe000980774c` (14 → 14 instrs)
```diff
  0xfffffe0009805dac: ldp x29, x30, [sp], #0x10
- 0xfffffe0009805db0: retabsppc 0xfffffe0009805d80
+ 0xfffffe0009807780: retabsppc 0xfffffe0009807750
```
##### `0xfffffe0009805dc4` → `0xfffffe0009807794` (15 → 15 instrs)
```diff
  0xfffffe0009805df4: ldp x20, x19, [sp], #0x20
- 0xfffffe0009805df8: autibsppc 0xfffffe0009805dc8
+ 0xfffffe00098077c8: autibsppc 0xfffffe0009807798
```
##### `0xfffffe0009805e28` → `0xfffffe00098077f8` (19 → 19 instrs — refs: 'AppleT8110DART')
```diff
  0xfffffe0009805e6c: ldp x29, x30, [sp], #0x10
- 0xfffffe0009805e70: retabsppc 0xfffffe0009805e2c
+ 0xfffffe0009807840: retabsppc 0xfffffe00098077fc
```
##### `0xfffffe0009805e74` → `0xfffffe0009807844` (27 → 27 instrs)
```diff
  0xfffffe0009805ed8: ldp x20, x19, [sp], #0x20
- 0xfffffe0009805edc: retabsppc 0xfffffe0009805e78
+ 0xfffffe00098078ac: retabsppc 0xfffffe0009807848
```
##### `0xfffffe0009805ef4` → `0xfffffe00098078c4` (23 → 23 instrs)
```diff
  0xfffffe0009805f48: ldp x20, x19, [sp], #0x20
- 0xfffffe0009805f4c: retabsppc 0xfffffe0009805ef8
+ 0xfffffe000980791c: retabsppc 0xfffffe00098078c8
```
##### `0xfffffe0009805f50` → `0xfffffe0009807920` (23 → 23 instrs)
```diff
  0xfffffe0009805fa4: ldp x20, x19, [sp], #0x20
- 0xfffffe0009805fa8: retabsppc 0xfffffe0009805f54
+ 0xfffffe0009807978: retabsppc 0xfffffe0009807924
```
##### `0xfffffe0009805fac` → `0xfffffe000980797c` (638 → 638 instrs — refs: 'start', 'AppleT8110DART', '(%s) %s::%s: Full state capture log option ignored -- requir')
```diff
  0xfffffe00098068bc: ldp x28, x27, [sp], #0x60
- 0xfffffe00098068c0: retabsppc 0xfffffe0009805fb0
+ 0xfffffe0009808290: retabsppc 0xfffffe0009807980
```
##### `0xfffffe00098069a4` → `0xfffffe0009808374` (1034 → 1034 instrs — refs: 'sids', 'bypass', 'bypass-address')
```diff
  0xfffffe00098078a4: add sp, sp, #0x60
- 0xfffffe00098078a8: retabsppc 0xfffffe00098069a8
+ 0xfffffe0009809278: retabsppc 0xfffffe0009808378
```
##### `0xfffffe00098079cc` → `0xfffffe000980939c` (1446 → 1446 instrs — refs: 'protection-granularity', 'vm-size', 'vm-base')
```diff
  0xfffffe0009808d1c: add sp, sp, #0x150
- 0xfffffe0009808d20: retabsppc 0xfffffe00098079d0
+ 0xfffffe000980a6f0: retabsppc 0xfffffe00098093a0
```
##### `0xfffffe0009809064` → `0xfffffe000980aa34` (152 → 152 instrs — refs: 'dart-tunables-instance-%d', '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000980927c: add sp, sp, #0x90
- 0xfffffe0009809280: retabsppc 0xfffffe0009809068
+ 0xfffffe000980ac50: retabsppc 0xfffffe000980aa38
```
##### `0xfffffe0009809338` → `0xfffffe000980ad08` (95 → 95 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009809470: add sp, sp, #0x60
- 0xfffffe0009809474: retabsppc 0xfffffe000980933c
+ 0xfffffe000980ae44: retabsppc 0xfffffe000980ad0c
```
##### `0xfffffe00098094b4` → `0xfffffe000980ae84` (599 → 599 instrs — refs: 'dual-vc-llt-workaround-%d', 'filter-data-instance-%d', 'dapf-instance-%d')
```diff
  0xfffffe0009809c7c: ldp x28, x27, [sp], #0x60
- 0xfffffe0009809c80: retabsppc 0xfffffe00098094b8
+ 0xfffffe000980b650: retabsppc 0xfffffe000980ae88
```
##### `0xfffffe0009809e10` → `0xfffffe000980b7e0` (128 → 128 instrs — refs: 'clock-protection-slice-index', 'dart-ungang-shared-ps', '/AppleT8110DART.cpp')
```diff
  0xfffffe0009809fd0: add sp, sp, #0x50
- 0xfffffe0009809fd4: retabsppc 0xfffffe0009809e14
+ 0xfffffe000980b9a4: retabsppc 0xfffffe000980b7e4
```
##### `0xfffffe000980a010` → `0xfffffe000980b9e0` (72 → 72 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000980a0ec: add sp, sp, #0x50
- 0xfffffe000980a0f0: retabsppc 0xfffffe000980a014
+ 0xfffffe000980bac0: retabsppc 0xfffffe000980b9e4
```
##### `0xfffffe000980a144` → `0xfffffe000980bb14` (25 → 25 instrs)
```diff
  0xfffffe000980a19c: ldp x22, x21, [sp], #0x30
- 0xfffffe000980a1a0: autibsppc 0xfffffe000980a144
+ 0xfffffe000980bb70: autibsppc 0xfffffe000980bb14
```
##### `0xfffffe000980a2c4` → `0xfffffe000980bc94` (255 → 255 instrs — refs: '_prepareForPowerDown', 'AppleT8110DART', '(%s) %s::%s: TLIMITs clamped. Client reset required!\n')
```diff
  0xfffffe000980a608: add sp, sp, #0xb0
- 0xfffffe000980a60c: retabsppc 0xfffffe000980a2c8
+ 0xfffffe000980bfdc: retabsppc 0xfffffe000980bc98
```
##### `0xfffffe000980a6c0` → `0xfffffe000980c090` (28 → 28 instrs)
```diff
  0xfffffe000980a728: ldp x22, x21, [sp], #0x30
- 0xfffffe000980a72c: retabsppc 0xfffffe000980a6c4
+ 0xfffffe000980c0fc: retabsppc 0xfffffe000980c094
```
##### `0xfffffe000980a730` → `0xfffffe000980c100` (53 → 53 instrs)
```diff
  0xfffffe000980a7fc: ldp x20, x19, [sp], #0x20
- 0xfffffe000980a800: retabsppc 0xfffffe000980a734
+ 0xfffffe000980c1d0: retabsppc 0xfffffe000980c104
```
##### `0xfffffe000980a804` → `0xfffffe000980c1d4` (85 → 85 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000980a920: add sp, sp, #0x50
- 0xfffffe000980a924: retabsppc 0xfffffe000980a808
+ 0xfffffe000980c2f4: retabsppc 0xfffffe000980c1d8
```
##### `0xfffffe000980ab9c` → `0xfffffe000980c56c` (74 → 74 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000980ac74: add sp, sp, #0x60
- 0xfffffe000980ac78: retabsppc 0xfffffe000980aba0
+ 0xfffffe000980c648: retabsppc 0xfffffe000980c570
```
##### `0xfffffe000980acc4` → `0xfffffe000980c694` (168 → 168 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000980af20: add sp, sp, #0x60
- 0xfffffe000980af24: retabsppc 0xfffffe000980acc8
+ 0xfffffe000980c8f4: retabsppc 0xfffffe000980c698
```
##### `0xfffffe000980af64` → `0xfffffe000980c934` (90 → 90 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000980b094: add sp, sp, #0x50
- 0xfffffe000980b098: retabsppc 0xfffffe000980af68
+ 0xfffffe000980ca68: retabsppc 0xfffffe000980c938
```
##### `0xfffffe000980b0cc` → `0xfffffe000980ca9c` (109 → 109 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffe000980b208: add sp, sp, #0x60
- 0xfffffe000980b20c: retabsppc 0xfffffe000980b0d0
+ 0xfffffe000980cbdc: retabsppc 0xfffffe000980caa0
```
##### `0xfffffe000980b280` → `0xfffffe000980cc50` (140 → 140 instrs — refs: 'AppleT8110DART.cpp', '"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d', '/AppleT8110DART.cpp')
```diff
  0xfffffe000980b450: add sp, sp, #0x60
- 0xfffffe000980b454: retabsppc 0xfffffe000980b284
+ 0xfffffe000980ce24: retabsppc 0xfffffe000980cc54
```
##### `0xfffffe000980b4b0` → `0xfffffe000980ce80` (43 → 43 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffe000980b50c: add sp, sp, #0x30
- 0xfffffe000980b510: retabsppc 0xfffffe000980b4b4
+ 0xfffffe000980cee0: retabsppc 0xfffffe000980ce84
```
##### `0xfffffe000980b570` → `0xfffffe000980cf40` (35 → 35 instrs)
```diff
  0xfffffe000980b5f4: ldp x20, x19, [sp], #0x20
- 0xfffffe000980b5f8: retabsppc 0xfffffe000980b574
+ 0xfffffe000980cfc8: retabsppc 0xfffffe000980cf44
```
##### `0xfffffe000980b5fc` → `0xfffffe000980cfcc` (31 → 31 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000980b64c: add sp, sp, #0x40
- 0xfffffe000980b650: retabsppc 0xfffffe000980b600
+ 0xfffffe000980d020: retabsppc 0xfffffe000980cfd0
```
##### `0xfffffe000980b678` → `0xfffffe000980d048` (154 → 154 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000980b8a8: add sp, sp, #0x50
- 0xfffffe000980b8ac: retabsppc 0xfffffe000980b67c
+ 0xfffffe000980d27c: retabsppc 0xfffffe000980d04c
```
##### `0xfffffe000980b9f4` → `0xfffffe000980d3c4` (40 → 40 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000980ba5c: add sp, sp, #0x40
- 0xfffffe000980ba60: autibsppc 0xfffffe000980b9f8
+ 0xfffffe000980d430: autibsppc 0xfffffe000980d3c8
```
##### `0xfffffe000980ba94` → `0xfffffe000980d464` (144 → 144 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000980bc50: add sp, sp, #0x90
- 0xfffffe000980bc54: retabsppc 0xfffffe000980ba98
+ 0xfffffe000980d624: retabsppc 0xfffffe000980d468
```
##### `0xfffffe000980bd38` → `0xfffffe000980d708` (177 → 177 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000980bf54: add sp, sp, #0xa0
- 0xfffffe000980bf58: retabsppc 0xfffffe000980bd3c
+ 0xfffffe000980d928: retabsppc 0xfffffe000980d70c
```
##### `0xfffffe000980bffc` → `0xfffffe000980d9cc` (189 → 189 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffe000980c1f0: add sp, sp, #0xd0
- 0xfffffe000980c1f4: retabsppc 0xfffffe000980c000
+ 0xfffffe000980dbc4: retabsppc 0xfffffe000980d9d0
```
##### `0xfffffe000980c2f0` → `0xfffffe000980dcc0` (110 → 110 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000980c430: add sp, sp, #0x60
- 0xfffffe000980c434: retabsppc 0xfffffe000980c2f4
+ 0xfffffe000980de04: retabsppc 0xfffffe000980dcc4
```
</details>

## `com.apple.driver.AudioSharedDARTMapperProxy` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe0007db6440` → `0xfffffe0007db6f10`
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
| `0xfffffe000a9b4970` | `0xfffffe000a9b7af0` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a9b49c4` | `0xfffffe000a9b7b44` | `15 → 15` | `1` | — |
| `0xfffffe000a9b4a00` | `0xfffffe000a9b7b80` | `15 → 15` | `1` | — |
| `0xfffffe000a9b4a3c` | `0xfffffe000a9b7bbc` | `38 → 38` | `1` | — |
| `0xfffffe000a9b4ad4` | `0xfffffe000a9b7c54` | `38 → 38` | `1` | — |
| `0xfffffe000a9b4b6c` | `0xfffffe000a9b7cec` | `15 → 15` | `1` | — |
| `0xfffffe000a9b4bd0` | `0xfffffe000a9b7d50` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a9b4c1c` | `0xfffffe000a9b7d9c` | `28 → 28` | `1` | — |
| `0xfffffe000a9b4ca0` | `0xfffffe000a9b7e20` | `24 → 24` | `1` | — |
| `0xfffffe000a9b4d00` | `0xfffffe000a9b7e80` | `24 → 24` | `1` | — |
| `0xfffffe000a9b4d60` | `0xfffffe000a9b7ee0` | `156 → 156` | `1` | — |
| `0xfffffe000a9b4fd0` | `0xfffffe000a9b8150` | `56 → 56` | `1` | — |
| `0xfffffe000a9b50b0` | `0xfffffe000a9b8230` | `106 → 106` | `1` | — |
| `0xfffffe000a9b5258` | `0xfffffe000a9b83d8` | `21 → 21` | `1` | — |
| `0xfffffe000a9b52d0` | `0xfffffe000a9b8450` | `21 → 21` | `1` | — |
| `0xfffffe000a9b5324` | `0xfffffe000a9b84a4` | `18 → 18` | `1` | — |
| `0xfffffe000a9b536c` | `0xfffffe000a9b84ec` | `15 → 15` | `1` | — |
| `0xfffffe000a9b53b0` | `0xfffffe000a9b8530` | `21 → 21` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a9b5414` | `0xfffffe000a9b8594` | `7 → 7` | `1` | `/Library/Caches/com.apple.xbs/C80A3354-E76F-4683-ACEB-2870843A3E…`, `/Library/Caches/com.apple.xbs/3EC75FF0-2A04-4C80-98B5-2476C83B4F…` |
| `0xfffffe000a9b5460` | `0xfffffe000a9b85e0` | `51 → 51` | `1` | — |
| `0xfffffe000a9b552c` | `0xfffffe000a9b86ac` | `65 → 65` | `1` | — |
| `0xfffffe000a9b5a1c` | `0xfffffe000a9b8b9c` | `230 → 230` | `1` | — |
| `0xfffffe000a9b6128` | `0xfffffe000a9b92a8` | `210 → 210` | `1` | — |
| `0xfffffe000a9b6470` | `0xfffffe000a9b95f0` | `210 → 210` | `1` | — |
| `0xfffffe000a9b67b8` | `0xfffffe000a9b9938` | `22 → 22` | `1` | — |
| `0xfffffe000a9b6810` | `0xfffffe000a9b9990` | `29 → 29` | `1` | — |
| `0xfffffe000a9b68a0` | `0xfffffe000a9b9a20` | `11 → 11` | `1` | — |
| `0xfffffe000a9b68cc` | `0xfffffe000a9b9a4c` | `47 → 47` | `1` | — |
| `0xfffffe000a9b6988` | `0xfffffe000a9b9b08` | `407 → 407` | `1` | — |
| `0xfffffe000a9b6fe4` | `0xfffffe000a9ba164` | `174 → 174` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9b729c` | `0xfffffe000a9ba41c` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9b752c` | `0xfffffe000a9ba6ac` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9b77c8` | `0xfffffe000a9ba948` | `139 → 139` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9b79f4` | `0xfffffe000a9bab74` | `152 → 152` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a9b7d60` | `0xfffffe000a9baee0` | `151 → 151` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9b7fbc` | `0xfffffe000a9bb13c` | `170 → 170` | `1` | — |
| `0xfffffe000a9b8270` | `0xfffffe000a9bb3f0` | `95 → 95` | `1` | — |
| `0xfffffe000a9b83ec` | `0xfffffe000a9bb56c` | `115 → 115` | `1` | — |
| `0xfffffe000a9b85c4` | `0xfffffe000a9bb744` | `93 → 93` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9b8738` | `0xfffffe000a9bb8b8` | `102 → 102` | `1` | — |
| `0xfffffe000a9b88d0` | `0xfffffe000a9bba50` | `57 → 57` | `1` | — |
| `0xfffffe000a9b89b4` | `0xfffffe000a9bbb34` | `285 → 285` | `1` | — |
| `0xfffffe000a9b8e28` | `0xfffffe000a9bbfa8` | `145 → 145` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9b906c` | `0xfffffe000a9bc1ec` | `90 → 90` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a9b91e0` | `0xfffffe000a9bc360` | `142 → 142` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9b9418` | `0xfffffe000a9bc598` | `89 → 89` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a9b9588` | `0xfffffe000a9bc708` | `64 → 64` | `1` | — |
| `0xfffffe000a9b9688` | `0xfffffe000a9bc808` | `89 → 89` | `1` | — |
| `0xfffffe000a9b97ec` | `0xfffffe000a9bc96c` | `102 → 102` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9b9984` | `0xfffffe000a9bcb04` | `101 → 101` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a9b9b18` | `0xfffffe000a9bcc98` | `81 → 81` | `1` | — |
| `0xfffffe000a9b9d48` | `0xfffffe000a9bcec8` | `26 → 26` | `1` | `started` |
| `0xfffffe000a9b9db0` | `0xfffffe000a9bcf30` | `24 → 24` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a9b9e10` | `0xfffffe000a9bcf90` | `25 → 25` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a9b9e74` | `0xfffffe000a9bcff4` | `26 → 26` | `1` | `!((mExclaveCommsEndpoint) == nullptr)` |
| `0xfffffe000a9b9edc` | `0xfffffe000a9bd05c` | `26 → 26` | `1` | `!((mWorkLoop) == nullptr)` |
| `0xfffffe000a9b9f44` | `0xfffffe000a9bd0c4` | `26 → 26` | `1` | `!((provider) == nullptr)` |
| `0xfffffe000a9b9fac` | `0xfffffe000a9bd12c` | `26 → 26` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a9ba014` | `0xfffffe000a9bd194` | `26 → 26` | `1` | `ret = ret == 0 ` |

<details>
<summary><i>View normalized instruction diffs (top 40 of 59)</i></summary>

##### `0xfffffe000a9b4970` → `0xfffffe000a9b7af0` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a9b49b4: ldp x29, x30, [sp], #0x10
- 0xfffffe000a9b49b8: retabsppc 0xfffffe000a9b4974
+ 0xfffffe000a9b7b38: retabsppc 0xfffffe000a9b7af4
```
##### `0xfffffe000a9b49c4` → `0xfffffe000a9b7b44` (15 → 15 instrs)
```diff
  0xfffffe000a9b49f8: ldp x29, x30, [sp], #0x10
- 0xfffffe000a9b49fc: retabsppc 0xfffffe000a9b49c8
+ 0xfffffe000a9b7b7c: retabsppc 0xfffffe000a9b7b48
```
##### `0xfffffe000a9b4a00` → `0xfffffe000a9b7b80` (15 → 15 instrs)
```diff
  0xfffffe000a9b4a34: ldp x29, x30, [sp], #0x10
- 0xfffffe000a9b4a38: retabsppc 0xfffffe000a9b4a04
+ 0xfffffe000a9b7bb8: retabsppc 0xfffffe000a9b7b84
```
##### `0xfffffe000a9b4a3c` → `0xfffffe000a9b7bbc` (38 → 38 instrs)
```diff
  0xfffffe000a9b4ac8: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9b4acc: autibsppc 0xfffffe000a9b4a40
+ 0xfffffe000a9b7c4c: autibsppc 0xfffffe000a9b7bc0
```
##### `0xfffffe000a9b4ad4` → `0xfffffe000a9b7c54` (38 → 38 instrs)
```diff
  0xfffffe000a9b4b60: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9b4b64: autibsppc 0xfffffe000a9b4ad8
+ 0xfffffe000a9b7ce4: autibsppc 0xfffffe000a9b7c58
```
##### `0xfffffe000a9b4b6c` → `0xfffffe000a9b7cec` (15 → 15 instrs)
```diff
  0xfffffe000a9b4b9c: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9b4ba0: autibsppc 0xfffffe000a9b4b70
+ 0xfffffe000a9b7d20: autibsppc 0xfffffe000a9b7cf0
```
##### `0xfffffe000a9b4bd0` → `0xfffffe000a9b7d50` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a9b4c14: ldp x29, x30, [sp], #0x10
- 0xfffffe000a9b4c18: retabsppc 0xfffffe000a9b4bd4
+ 0xfffffe000a9b7d98: retabsppc 0xfffffe000a9b7d54
```
##### `0xfffffe000a9b4c1c` → `0xfffffe000a9b7d9c` (28 → 28 instrs)
```diff
  0xfffffe000a9b4c84: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9b4c88: retabsppc 0xfffffe000a9b4c20
+ 0xfffffe000a9b7e08: retabsppc 0xfffffe000a9b7da0
```
##### `0xfffffe000a9b4ca0` → `0xfffffe000a9b7e20` (24 → 24 instrs)
```diff
  0xfffffe000a9b4cf8: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9b4cfc: retabsppc 0xfffffe000a9b4ca4
+ 0xfffffe000a9b7e7c: retabsppc 0xfffffe000a9b7e24
```
##### `0xfffffe000a9b4d00` → `0xfffffe000a9b7e80` (24 → 24 instrs)
```diff
  0xfffffe000a9b4d58: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9b4d5c: retabsppc 0xfffffe000a9b4d04
+ 0xfffffe000a9b7edc: retabsppc 0xfffffe000a9b7e84
```
##### `0xfffffe000a9b4d60` → `0xfffffe000a9b7ee0` (156 → 156 instrs)
```diff
  0xfffffe000a9b4fc8: add sp, sp, #0x40
- 0xfffffe000a9b4fcc: retabsppc 0xfffffe000a9b4d64
+ 0xfffffe000a9b814c: retabsppc 0xfffffe000a9b7ee4
```
##### `0xfffffe000a9b4fd0` → `0xfffffe000a9b8150` (56 → 56 instrs)
```diff
  0xfffffe000a9b50a8: add sp, sp, #0xa0
- 0xfffffe000a9b50ac: retabsppc 0xfffffe000a9b4fd4
+ 0xfffffe000a9b822c: retabsppc 0xfffffe000a9b8154
```
##### `0xfffffe000a9b50b0` → `0xfffffe000a9b8230` (106 → 106 instrs)
```diff
  0xfffffe000a9b5228: add sp, sp, #0x70
- 0xfffffe000a9b522c: retabsppc 0xfffffe000a9b50b4
+ 0xfffffe000a9b83ac: retabsppc 0xfffffe000a9b8234
```
##### `0xfffffe000a9b5258` → `0xfffffe000a9b83d8` (21 → 21 instrs)
```diff
  0xfffffe000a9b52a4: add sp, sp, #0x30
- 0xfffffe000a9b52a8: retabsppc 0xfffffe000a9b525c
+ 0xfffffe000a9b8428: retabsppc 0xfffffe000a9b83dc
```
##### `0xfffffe000a9b52d0` → `0xfffffe000a9b8450` (21 → 21 instrs)
```diff
  0xfffffe000a9b531c: add sp, sp, #0x30
- 0xfffffe000a9b5320: retabsppc 0xfffffe000a9b52d4
+ 0xfffffe000a9b84a0: retabsppc 0xfffffe000a9b8454
```
##### `0xfffffe000a9b5324` → `0xfffffe000a9b84a4` (18 → 18 instrs)
```diff
  0xfffffe000a9b5360: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9b5364: autibsppc 0xfffffe000a9b5328
+ 0xfffffe000a9b84e4: autibsppc 0xfffffe000a9b84a8
```
##### `0xfffffe000a9b536c` → `0xfffffe000a9b84ec` (15 → 15 instrs)
```diff
  0xfffffe000a9b539c: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9b53a0: autibsppc 0xfffffe000a9b5370
+ 0xfffffe000a9b8520: autibsppc 0xfffffe000a9b84f0
```
##### `0xfffffe000a9b53b0` → `0xfffffe000a9b8530` (21 → 21 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a9b53fc: ldp x29, x30, [sp], #0x10
- 0xfffffe000a9b5400: retabsppc 0xfffffe000a9b53b4
+ 0xfffffe000a9b8580: retabsppc 0xfffffe000a9b8534
```
##### `0xfffffe000a9b5414` → `0xfffffe000a9b8594` (7 → 7 instrs — refs: '/Library/Caches/com.apple.xbs/C80A3354-E76F-4683-ACEB-287084', '/Library/Caches/com.apple.xbs/3EC75FF0-2A04-4C80-98B5-2476C8')
```diff
  0xfffffe000a9b5418: adrp x8, 0xfffffe0007db6000
- 0xfffffe000a9b541c: add x8, x8, #0xb3a
+ 0xfffffe000a9b859c: add x8, x8, #0x60a
```
##### `0xfffffe000a9b5460` → `0xfffffe000a9b85e0` (51 → 51 instrs)
```diff
  0xfffffe000a9b5520: add sp, sp, #0xf0
- 0xfffffe000a9b5524: retabsppc 0xfffffe000a9b5464
+ 0xfffffe000a9b86a4: retabsppc 0xfffffe000a9b85e4
```
##### `0xfffffe000a9b552c` → `0xfffffe000a9b86ac` (65 → 65 instrs)
```diff
  0xfffffe000a9b5624: add sp, sp, #0x110
- 0xfffffe000a9b5628: retabsppc 0xfffffe000a9b5530
+ 0xfffffe000a9b87a8: retabsppc 0xfffffe000a9b86b0
```
##### `0xfffffe000a9b5a1c` → `0xfffffe000a9b8b9c` (230 → 230 instrs)
```diff
  0xfffffe000a9b5da4: add sp, sp, #0x150
- 0xfffffe000a9b5da8: retabsppc 0xfffffe000a9b5a20
+ 0xfffffe000a9b8f28: retabsppc 0xfffffe000a9b8ba0
```
##### `0xfffffe000a9b6128` → `0xfffffe000a9b92a8` (210 → 210 instrs)
```diff
  0xfffffe000a9b6460: add sp, sp, #0x130
- 0xfffffe000a9b6464: retabsppc 0xfffffe000a9b612c
+ 0xfffffe000a9b95e4: retabsppc 0xfffffe000a9b92ac
```
##### `0xfffffe000a9b6470` → `0xfffffe000a9b95f0` (210 → 210 instrs)
```diff
  0xfffffe000a9b67a8: add sp, sp, #0x130
- 0xfffffe000a9b67ac: retabsppc 0xfffffe000a9b6474
+ 0xfffffe000a9b992c: retabsppc 0xfffffe000a9b95f4
```
##### `0xfffffe000a9b67b8` → `0xfffffe000a9b9938` (22 → 22 instrs)
```diff
  0xfffffe000a9b6808: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9b680c: retabsppc 0xfffffe000a9b67bc
+ 0xfffffe000a9b998c: retabsppc 0xfffffe000a9b993c
```
##### `0xfffffe000a9b6810` → `0xfffffe000a9b9990` (29 → 29 instrs)
```diff
  0xfffffe000a9b687c: ldp x22, x21, [sp], #0x30
- 0xfffffe000a9b6880: retabsppc 0xfffffe000a9b6814
+ 0xfffffe000a9b9a00: retabsppc 0xfffffe000a9b9994
```
##### `0xfffffe000a9b68a0` → `0xfffffe000a9b9a20` (11 → 11 instrs)
```diff
  0xfffffe000a9b68c4: add sp, sp, #0x20
- 0xfffffe000a9b68c8: retabsppc 0xfffffe000a9b68a4
+ 0xfffffe000a9b9a48: retabsppc 0xfffffe000a9b9a24
```
##### `0xfffffe000a9b68cc` → `0xfffffe000a9b9a4c` (47 → 47 instrs)
```diff
  0xfffffe000a9b6980: add sp, sp, #0x60
- 0xfffffe000a9b6984: retabsppc 0xfffffe000a9b68d0
+ 0xfffffe000a9b9b04: retabsppc 0xfffffe000a9b9a50
```
##### `0xfffffe000a9b6988` → `0xfffffe000a9b9b08` (407 → 407 instrs)
```diff
  0xfffffe000a9b6fb0: add sp, sp, #0xf0
- 0xfffffe000a9b6fb4: retabsppc 0xfffffe000a9b698c
+ 0xfffffe000a9ba134: retabsppc 0xfffffe000a9b9b0c
```
##### `0xfffffe000a9b6fe4` → `0xfffffe000a9ba164` (174 → 174 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a9b7270: add sp, sp, #0x60
- 0xfffffe000a9b7274: retabsppc 0xfffffe000a9b6fe8
+ 0xfffffe000a9ba3f4: retabsppc 0xfffffe000a9ba168
```
##### `0xfffffe000a9b729c` → `0xfffffe000a9ba41c` (164 → 164 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a9b7500: add sp, sp, #0x60
- 0xfffffe000a9b7504: retabsppc 0xfffffe000a9b72a0
+ 0xfffffe000a9ba684: retabsppc 0xfffffe000a9ba420
```
##### `0xfffffe000a9b752c` → `0xfffffe000a9ba6ac` (164 → 164 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a9b7790: add sp, sp, #0x60
- 0xfffffe000a9b7794: retabsppc 0xfffffe000a9b7530
+ 0xfffffe000a9ba914: retabsppc 0xfffffe000a9ba6b0
```
##### `0xfffffe000a9b77c8` → `0xfffffe000a9ba948` (139 → 139 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a9b7988: add sp, sp, #0x120
- 0xfffffe000a9b798c: retabsppc 0xfffffe000a9b77cc
+ 0xfffffe000a9bab0c: retabsppc 0xfffffe000a9ba94c
```
##### `0xfffffe000a9b79f4` → `0xfffffe000a9bab74` (152 → 152 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffe000a9b7c10: add sp, sp, #0x130
- 0xfffffe000a9b7c14: retabsppc 0xfffffe000a9b79f8
+ 0xfffffe000a9bad94: retabsppc 0xfffffe000a9bab78
```
##### `0xfffffe000a9b7d60` → `0xfffffe000a9baee0` (151 → 151 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a9b7f80: add sp, sp, #0x120
- 0xfffffe000a9b7f84: retabsppc 0xfffffe000a9b7d64
+ 0xfffffe000a9bb104: retabsppc 0xfffffe000a9baee4
```
##### `0xfffffe000a9b7fbc` → `0xfffffe000a9bb13c` (170 → 170 instrs)
```diff
  0xfffffe000a9b8240: add sp, sp, #0x140
- 0xfffffe000a9b8244: retabsppc 0xfffffe000a9b7fc0
+ 0xfffffe000a9bb3c4: retabsppc 0xfffffe000a9bb140
```
##### `0xfffffe000a9b8270` → `0xfffffe000a9bb3f0` (95 → 95 instrs)
```diff
  0xfffffe000a9b83d8: add sp, sp, #0xf0
- 0xfffffe000a9b83dc: retabsppc 0xfffffe000a9b8274
+ 0xfffffe000a9bb55c: retabsppc 0xfffffe000a9bb3f4
```
##### `0xfffffe000a9b83ec` → `0xfffffe000a9bb56c` (115 → 115 instrs)
```diff
  0xfffffe000a9b85ac: add sp, sp, #0x160
- 0xfffffe000a9b85b0: retabsppc 0xfffffe000a9b83f0
+ 0xfffffe000a9bb730: retabsppc 0xfffffe000a9bb570
```
##### `0xfffffe000a9b85c4` → `0xfffffe000a9bb744` (93 → 93 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a9b870c: add sp, sp, #0x120
- 0xfffffe000a9b8710: retabsppc 0xfffffe000a9b85c8
+ 0xfffffe000a9bb890: retabsppc 0xfffffe000a9bb748
```
##### `0xfffffe000a9b8738` → `0xfffffe000a9bb8b8` (102 → 102 instrs)
```diff
  0xfffffe000a9b88bc: add sp, sp, #0x110
- 0xfffffe000a9b88c0: retabsppc 0xfffffe000a9b873c
+ 0xfffffe000a9bba40: retabsppc 0xfffffe000a9bb8bc
```
</details>

## `com.apple.driver.IODARTFamily` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe00079d6e30` → `0xfffffe00079d7ce0`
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
| `0xfffffe000a0ac86c` | `0xfffffe000a0b09ec` | `116 → 119` | `15` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0a62e0` | `0xfffffe000a0aa460` | `280 → 280` | `7` | — |
| `0xfffffe000a0ad41c` | `0xfffffe000a0b15a8` | `429 → 429` | `7` | `_iovmAllocDMACommand`, `IODARTMapper`, `(%s) %s::%s: Zero-length IODC %p at offset 0x%llx\n`, `(%s) %s::%s: VM Space not found for remap %#x\n`, +3 more |
| `0xfffffe000a0ae6e4` | `0xfffffe000a0b2870` | `189 → 189` | `7` | `_addBatchSegment`, `IODARTMapper`, `(%s) %s::%s: Failed to increase batch segment allocation, max se…`, `/IODARTMapper.cpp`, +2 more |
| `0xfffffe000a0aefa8` | `0xfffffe000a0b3134` | `191 → 191` | `7` | `_iovmFreeDMACommand`, `IODARTMapper`, `(%s) %s::%s: _iomdCacheReclaimImmediate() failed!\n`, `/IODARTMapper.cpp`, +2 more |
| `0xfffffe000a0af948` | `0xfffffe000a0b3ad4` | `237 → 237` | `7` | `iommu-parent`, `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed`, +2 more |
| `0xfffffe000a0ac398` | `0xfffffe000a0b0518` | `186 → 186` | `6` | `_iovmFree`, `IODARTMapper`, `(%s) %s::%s: mapper has no allocations\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a0b0fe8` | `0xfffffe000a0b5174` | `375 → 375` | `6` | `callPlatformFunction`, `IODARTMapper`, `(%s) %s::%s: passed object %p is not IODARTVMAllocator\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a0ace38` | `0xfffffe000a0b0fc4` | `377 → 377` | `5` | `iovmMapMemory`, `IODARTMapper`, `(%s) %s::%s: Rejecting map request iodc=%p, iomd=%p, seglength=0…`, `(%s) %s::%s: Map request failed (0x%08x) iodc=%p, iomd=%p, lengt…`, +2 more |
| `0xfffffe000a0a9aa0` | `0xfffffe000a0adc20` | `171 → 171` | `4` | `IODARTMapper.cpp`, `"%s: Mapper not registered: 0x%08x" @%s:%d`, `iommu-dart-translation`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a0ae9d8` | `0xfffffe000a0b2b64` | `141 → 141` | `4` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0aec74` | `0xfffffe000a0b2e00` | `205 → 205` | `4` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a0acce8` | `0xfffffe000a0b0e74` | `78 → 78` | `3` | `_iomdCacheReclaimStop`, `IODARTMapper`, `(%s) %s::%s: result=%d,_reclaimScheduled=%d\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a0adad0` | `0xfffffe000a0b1c5c` | `328 → 328` | `3` | `_iovmAlloc`, `IODARTMapper`, `(%s) %s::%s: allocation request for inactive DART: %d pages IODC…`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a0ae010` | `0xfffffe000a0b219c` | `437 → 437` | `3` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a0af2a4` | `0xfffffe000a0b3430` | `112 → 112` | `3` | `_iovmFree`, `IODARTMapper`, `(%s) %s::%s: free request at 0x%08x has different number of clie…`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a0af4ec` | `0xfffffe000a0b3678` | `72 → 72` | `3` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0b08b8` | `0xfffffe000a0b4a44` | `89 → 89` | `3` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0b15c4` | `0xfffffe000a0b5750` | `822 → 822` | `3` | `iommu-parent`, `NewIODARTMapper`, `IODARTMapper`, `(%s) %s::%s: %s: device %p already has an iommu-parent %p\n`, +19 more |
| `0xfffffe000a0a7180` | `0xfffffe000a0ab300` | `30 → 30` | `2` | — |
| `0xfffffe000a0aa690` | `0xfffffe000a0ae810` | `123 → 123` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed`, `_findVMSpace`, `IODARTMapper`, +3 more |
| `0xfffffe000a0ac1b0` | `0xfffffe000a0b0330` | `95 → 95` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0ac764` | `0xfffffe000a0b08e4` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0ac7e8` | `0xfffffe000a0b0968` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0aff1c` | `0xfffffe000a0b40a8` | `97 → 97` | `2` | `IODARTMapper.cpp`, `"%s: Request begin/end (0x%llx/0x%llx) not page aligned" @%s:%d` |
| `0xfffffe000a0b00a0` | `0xfffffe000a0b422c` | `147 → 147` | `2` | `_iovmInsertBatch`, `IODARTMapper`, `(%s) %s::%s: VM insert does not fit in VM Space %p - vsPageCount…`, `(%s) %s::%s: No VMSpace found for startAddress(%p)\n`, +2 more |
| `0xfffffe000a0b02ec` | `0xfffffe000a0b4478` | `140 → 140` | `2` | `_findVMSpaceReserved`, `IODARTMapper`, `(%s) %s::%s: Allocated %d pages from page 0x%x in reserved DVA r…`, `(%s) %s::%s: Failed to allocate %d pages from page 0x%x in reser…`, +2 more |
| `0xfffffe000a0b051c` | `0xfffffe000a0b46a8` | `90 → 90` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a0b0bbc` | `0xfffffe000a0b4d48` | `152 → 152` | `2` | `_setParameter`, `IODARTMapper`, `(%s) %s::%s: Logging options changed: 0x%08X\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a0b2418` | `0xfffffe000a0b65a4` | `32 → 32` | `2` | `IODARTMapper.cpp`, `"%s: dynamic mapper dictionary contains reserved '%s' property" …` |
| `0xfffffe000a0b57c8` | `0xfffffe000a0b9954` | `388 → 388` | `2` | `retrieveVMLimits`, `externalMethod`, `IODARTMapperClient`, `(%s) %s::%s: GetAllocations: no structure or descriptor\n` |
| `0xfffffe000a0b766c` | `0xfffffe000a0bb7f8` | `26 → 26` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0a4160` | `0xfffffe000a0a82e0` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a0a41b4` | `0xfffffe000a0a8334` | `17 → 17` | `1` | `dead-mappings` |
| `0xfffffe000a0a4210` | `0xfffffe000a0a8390` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a0a4294` | `0xfffffe000a0a8414` | `367 → 367` | `1` | `dart-options`, `smmu-options`, `manual-availability`, `relaxed-rw-protections`, +12 more |
| `0xfffffe000a0a4850` | `0xfffffe000a0a89d0` | `31 → 31` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0a48cc` | `0xfffffe000a0a8a4c` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0a4a30` | `0xfffffe000a0a8bb0` | `45 → 45` | `1` | — |
| `0xfffffe000a0a4ae4` | `0xfffffe000a0a8c64` | `13 → 13` | `1` | — |
| `0xfffffe000a0a4b34` | `0xfffffe000a0a8cb4` | `39 → 39` | `1` | — |
| `0xfffffe000a0a4bd0` | `0xfffffe000a0a8d50` | `60 → 60` | `1` | — |
| `0xfffffe000a0a4cc0` | `0xfffffe000a0a8e40` | `39 → 39` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0a4d8c` | `0xfffffe000a0a8f0c` | `209 → 209` | `1` | `pt-region-%d`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0a50d0` | `0xfffffe000a0a9250` | `83 → 83` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0a521c` | `0xfffffe000a0a939c` | `77 → 77` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a0a5350` | `0xfffffe000a0a94d0` | `109 → 109` | `1` | `%s(%d): L%u(%d) page table @ %p:\n`, `  %016llx`, `%s L%u(%d): %04X:`, `%s\n` |
| `0xfffffe000a0a5504` | `0xfffffe000a0a9684` | `50 → 50` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a0a55cc` | `0xfffffe000a0a974c` | `648 → 648` | `1` | `real-time`, `l%u-tt-%u`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, +3 more |
| `0xfffffe000a0a6038` | `0xfffffe000a0aa1b8` | `57 → 57` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a0a6168` | `0xfffffe000a0aa2e8` | `43 → 43` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0a6238` | `0xfffffe000a0aa3b8` | `42 → 42` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0a6740` | `0xfffffe000a0aa8c0` | `40 → 40` | `1` | — |
| `0xfffffe000a0a67f8` | `0xfffffe000a0aa978` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0a695c` | `0xfffffe000a0aaadc` | `171 → 171` | `1` | `_errorHandlerUnregister`, `IODART`, `(%s) %s::%s: client_function=%p,%p clientObject=%p,%p clientOpti…`, `/IODART.cpp`, +1 more |
| `0xfffffe000a0a6c44` | `0xfffffe000a0aadc4` | `13 → 13` | `1` | — |
| `0xfffffe000a0a6c78` | `0xfffffe000a0aadf8` | `19 → 19` | `1` | — |
| `0xfffffe000a0a6d4c` | `0xfffffe000a0aaecc` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a0a6da0` | `0xfffffe000a0aaf20` | `14 → 14` | `1` | — |
| `0xfffffe000a0a6dd8` | `0xfffffe000a0aaf58` | `14 → 14` | `1` | — |
| … | … | … | … | _162 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 222)</i></summary>

##### `0xfffffe000a0ac86c` → `0xfffffe000a0b09ec` (116 → 119 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0ac898: casalb w8, w10, [x9]
- 0xfffffe000a0ac89c: cbnz w8, 0xfffffe000a0ac9f8
+ 0xfffffe000a0b0a1c: cbnz w8, 0xfffffe000a0b0b84
  0xfffffe000a0ac998: cmp w9, #0x1
- 0xfffffe000a0ac99c: b.ne 0xfffffe000a0aca0c
+ 0xfffffe000a0b0b1c: b.ne 0xfffffe000a0b0b98
  0xfffffe000a0ac9b4: ldr w8, [x8, #0x8]
- 0xfffffe000a0ac9b8: tbnz w8, #0x1f, 0xfffffe000a0ac9f8
+ 0xfffffe000a0b0b38: tbnz w8, #0x1f, 0xfffffe000a0b0b84
  0xfffffe000a0ac9cc: cmp w8, w9
- 0xfffffe000a0ac9d0: b.ne 0xfffffe000a0ac9f0
+ 0xfffffe000a0b0b50: b.ne 0xfffffe000a0b0b7c
+ 0xfffffe000a0b0b54: mov x0, x19
+ 0xfffffe000a0b0b58: bl 0xfffffe000a0b0c24
+ 0xfffffe000a0b0b5c: tbnz w0, #0x0, 0xfffffe000a0b0b7c
  0xfffffe000a0ac9e8: ldrb w8, [x19, #0x1e0]
- 0xfffffe000a0ac9ec: tbnz w8, #0x0, 0xfffffe000a0aca18
+ 0xfffffe000a0b0b78: tbnz w8, #0x0, 0xfffffe000a0b0bbc
  0xfffffe000a0aca04: add sp, sp, #0x50
- 0xfffffe000a0aca08: retabsppc 0xfffffe000a0ac870
+ 0xfffffe000a0b0b94: retabsppc 0xfffffe000a0b09f0
  0xfffffe000a0aca10: mov w9, #0x8a3
- 0xfffffe000a0aca14: b 0xfffffe000a0aca20
- 0xfffffe000a0aca18: ldr x8, [x19, #0xd8]
- 0xfffffe000a0aca1c: mov w9, #0x8b4
  0xfffffe000a0aca38: bl 0xfffffe000a0b7d2c
+ 0xfffffe000a0b0bbc: ldr x8, [x19, #0xd8]
+ 0xfffffe000a0b0bc0: mov w9, #0x8b7
+ 0xfffffe000a0b0bc4: b 0xfffffe000a0b0ba0
```
##### `0xfffffe000a0a62e0` → `0xfffffe000a0aa460` (280 → 280 instrs)
```diff
  0xfffffe000a0a638c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a0a6390: autibsppc 0xfffffe000a0a62e4
+ 0xfffffe000a0aa510: autibsppc 0xfffffe000a0aa464
  0xfffffe000a0a63d8: ldp x26, x25, [sp], #0x50
- 0xfffffe000a0a63dc: autibsppc 0xfffffe000a0a62e4
+ 0xfffffe000a0aa55c: autibsppc 0xfffffe000a0aa464
  0xfffffe000a0a6410: ldp x26, x25, [sp], #0x50
- 0xfffffe000a0a6414: retabsppc 0xfffffe000a0a62e4
+ 0xfffffe000a0aa594: retabsppc 0xfffffe000a0aa464
  0xfffffe000a0a64fc: ldp x26, x25, [sp], #0x50
- 0xfffffe000a0a6500: autibsppc 0xfffffe000a0a62e4
+ 0xfffffe000a0aa680: autibsppc 0xfffffe000a0aa464
  0xfffffe000a0a65d0: ldp x26, x25, [sp], #0x50
- 0xfffffe000a0a65d4: autibsppc 0xfffffe000a0a62e4
+ 0xfffffe000a0aa754: autibsppc 0xfffffe000a0aa464
  0xfffffe000a0a6678: ldp x26, x25, [sp], #0x50
- 0xfffffe000a0a667c: autibsppc 0xfffffe000a0a62e4
+ 0xfffffe000a0aa7fc: autibsppc 0xfffffe000a0aa464
  0xfffffe000a0a672c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a0a6730: autibsppc 0xfffffe000a0a62e4
+ 0xfffffe000a0aa8b0: autibsppc 0xfffffe000a0aa464
```
##### `0xfffffe000a0ad41c` → `0xfffffe000a0b15a8` (429 → 429 instrs — refs: '_iovmAllocDMACommand', 'IODARTMapper', '(%s) %s::%s: Zero-length IODC %p at offset 0x%llx\n')
```diff
  0xfffffe000a0ad4a8: add sp, sp, #0xe0
- 0xfffffe000a0ad4ac: retabsppc 0xfffffe000a0ad420
+ 0xfffffe000a0b1638: retabsppc 0xfffffe000a0b15ac
  0xfffffe000a0ad764: ldr x8, [x19, #0xd8]
- 0xfffffe000a0ad768: mov w9, #0xc04
+ 0xfffffe000a0b18f4: mov w9, #0xc07
  0xfffffe000a0ada64: ldr x8, [x19, #0xd8]
- 0xfffffe000a0ada68: mov w9, #0xb9a
+ 0xfffffe000a0b1bf4: mov w9, #0xb9d
  0xfffffe000a0ada88: ldr x8, [x19, #0xd8]
- 0xfffffe000a0ada8c: mov w9, #0xb9c
+ 0xfffffe000a0b1c18: mov w9, #0xb9f
  0xfffffe000a0ada94: ldr x8, [x19, #0xd8]
- 0xfffffe000a0ada98: mov w9, #0xba0
+ 0xfffffe000a0b1c24: mov w9, #0xba3
  0xfffffe000a0adab8: ldr x8, [x19, #0xd8]
- 0xfffffe000a0adabc: mov w9, #0xc02
+ 0xfffffe000a0b1c48: mov w9, #0xc05
  0xfffffe000a0adac4: ldr x8, [x19, #0xd8]
- 0xfffffe000a0adac8: mov w9, #0xc23
+ 0xfffffe000a0b1c54: mov w9, #0xc26
```
##### `0xfffffe000a0ae6e4` → `0xfffffe000a0b2870` (189 → 189 instrs — refs: '_addBatchSegment', 'IODARTMapper', '(%s) %s::%s: Failed to increase batch segment allocation, ma')
```diff
  0xfffffe000a0ae848: ldr x8, [x19, #0xd8]
- 0xfffffe000a0ae84c: mov w9, #0xf74
+ 0xfffffe000a0b29d8: mov w9, #0xf77
  0xfffffe000a0ae964: add sp, sp, #0x70
- 0xfffffe000a0ae968: retabsppc 0xfffffe000a0ae6e8
+ 0xfffffe000a0b2af4: retabsppc 0xfffffe000a0b2874
  0xfffffe000a0ae96c: ldr x8, [x19, #0xd8]
- 0xfffffe000a0ae970: mov w9, #0xf58
+ 0xfffffe000a0b2afc: mov w9, #0xf5b
  0xfffffe000a0ae978: ldr x8, [x19, #0xd8]
- 0xfffffe000a0ae97c: mov w9, #0xf59
+ 0xfffffe000a0b2b08: mov w9, #0xf5c
  0xfffffe000a0ae984: ldr x8, [x19, #0xd8]
- 0xfffffe000a0ae988: mov w9, #0xf5a
+ 0xfffffe000a0b2b14: mov w9, #0xf5d
  0xfffffe000a0ae990: ldr x8, [x19, #0xd8]
- 0xfffffe000a0ae994: mov w9, #0xf5b
+ 0xfffffe000a0b2b20: mov w9, #0xf5e
  0xfffffe000a0ae9b4: ldr x8, [x19, #0xd8]
- 0xfffffe000a0ae9b8: mov w9, #0xf7b
+ 0xfffffe000a0b2b44: mov w9, #0xf7e
```
##### `0xfffffe000a0aefa8` → `0xfffffe000a0b3134` (191 → 191 instrs — refs: '_iovmFreeDMACommand', 'IODARTMapper', '(%s) %s::%s: _iomdCacheReclaimImmediate() failed!\n')
```diff
  0xfffffe000a0aeff8: add sp, sp, #0x60
- 0xfffffe000a0aeffc: retabsppc 0xfffffe000a0aefac
+ 0xfffffe000a0b3188: retabsppc 0xfffffe000a0b3138
  0xfffffe000a0af158: ldr x8, [x19, #0xd8]
- 0xfffffe000a0af15c: mov w9, #0xcd2
+ 0xfffffe000a0b32e8: mov w9, #0xcd5
  0xfffffe000a0af238: ldr x8, [x19, #0xd8]
- 0xfffffe000a0af23c: mov w9, #0xc89
+ 0xfffffe000a0b33c8: mov w9, #0xc8c
  0xfffffe000a0af244: ldr x8, [x19, #0xd8]
- 0xfffffe000a0af248: mov w9, #0xc8d
+ 0xfffffe000a0b33d4: mov w9, #0xc90
  0xfffffe000a0af268: ldr x8, [x19, #0xd8]
- 0xfffffe000a0af26c: mov w9, #0xca9
+ 0xfffffe000a0b33f8: mov w9, #0xcac
  0xfffffe000a0af274: ldr x8, [x19, #0xd8]
- 0xfffffe000a0af278: mov w9, #0xcaa
+ 0xfffffe000a0b3404: mov w9, #0xcad
  0xfffffe000a0af280: ldr x8, [x19, #0xd8]
- 0xfffffe000a0af284: mov w9, #0xcab
+ 0xfffffe000a0b3410: mov w9, #0xcae
```
##### `0xfffffe000a0af948` → `0xfffffe000a0b3ad4` (237 → 237 instrs — refs: 'iommu-parent', '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a0afc60: add sp, sp, #0x50
- 0xfffffe000a0afc64: retabsppc 0xfffffe000a0af94c
+ 0xfffffe000a0b3df0: retabsppc 0xfffffe000a0b3ad8
  0xfffffe000a0afc68: ldr x8, [x19, #0xd8]
- 0xfffffe000a0afc6c: mov w9, #0xd0e
+ 0xfffffe000a0b3df8: mov w9, #0xd11
  0xfffffe000a0afc8c: ldr x8, [x19, #0xd8]
- 0xfffffe000a0afc90: mov w9, #0xd16
+ 0xfffffe000a0b3e1c: mov w9, #0xd19
  0xfffffe000a0afc98: ldr x8, [x19, #0xd8]
- 0xfffffe000a0afc9c: mov w9, #0xd25
+ 0xfffffe000a0b3e28: mov w9, #0xd28
  0xfffffe000a0afca4: ldr x8, [x19, #0xd8]
- 0xfffffe000a0afca8: mov w9, #0xd2f
+ 0xfffffe000a0b3e34: mov w9, #0xd32
  0xfffffe000a0afcb0: ldr x8, [x19, #0xd8]
- 0xfffffe000a0afcb4: mov w9, #0xd32
+ 0xfffffe000a0b3e40: mov w9, #0xd35
  0xfffffe000a0afcd8: ldr w9, [x19, #0x110]
- 0xfffffe000a0afcdc: mov w10, #0xcf6
+ 0xfffffe000a0b3e68: mov w10, #0xcf9
```
##### `0xfffffe000a0ac398` → `0xfffffe000a0b0518` (186 → 186 instrs — refs: '_iovmFree', 'IODARTMapper', '(%s) %s::%s: mapper has no allocations\n')
```diff
  0xfffffe000a0ac490: add sp, sp, #0x80
- 0xfffffe000a0ac494: retabsppc 0xfffffe000a0ac39c
+ 0xfffffe000a0b0614: retabsppc 0xfffffe000a0b051c
  0xfffffe000a0ac62c: ldr x8, [x19, #0xd8]
- 0xfffffe000a0ac630: mov w9, #0x100d
+ 0xfffffe000a0b07b0: mov w9, #0x1010
  0xfffffe000a0ac638: ldr x8, [x19, #0xd8]
- 0xfffffe000a0ac63c: mov w9, #0x100b
+ 0xfffffe000a0b07bc: mov w9, #0x100e
  0xfffffe000a0ac65c: ldr x8, [x19, #0xd8]
- 0xfffffe000a0ac660: mov w9, #0x1032
+ 0xfffffe000a0b07e0: mov w9, #0x1035
  0xfffffe000a0ac668: ldr x8, [x19, #0xd8]
- 0xfffffe000a0ac66c: mov w9, #0x1051
+ 0xfffffe000a0b07ec: mov w9, #0x1054
  0xfffffe000a0ac674: ldr x8, [x19, #0xd8]
- 0xfffffe000a0ac678: mov w9, #0x1057
+ 0xfffffe000a0b07f8: mov w9, #0x105a
```
##### `0xfffffe000a0b0fe8` → `0xfffffe000a0b5174` (375 → 375 instrs — refs: 'callPlatformFunction', 'IODARTMapper', '(%s) %s::%s: passed object %p is not IODARTVMAllocator\n')
```diff
  0xfffffe000a0b124c: add sp, sp, #0x90
- 0xfffffe000a0b1250: autibsppc 0xfffffe000a0b0fec
+ 0xfffffe000a0b53dc: autibsppc 0xfffffe000a0b5178
  0xfffffe000a0b12e4: add sp, sp, #0x90
- 0xfffffe000a0b12e8: autibsppc 0xfffffe000a0b0fec
+ 0xfffffe000a0b5474: autibsppc 0xfffffe000a0b5178
  0xfffffe000a0b13f0: add sp, sp, #0x90
- 0xfffffe000a0b13f4: retabsppc 0xfffffe000a0b0fec
+ 0xfffffe000a0b5580: retabsppc 0xfffffe000a0b5178
  0xfffffe000a0b1434: add sp, sp, #0x90
- 0xfffffe000a0b1438: autibsppc 0xfffffe000a0b0fec
+ 0xfffffe000a0b55c4: autibsppc 0xfffffe000a0b5178
  0xfffffe000a0b1594: ldr x8, [x20, #0xd8]
- 0xfffffe000a0b1598: mov w9, #0x1320
+ 0xfffffe000a0b5724: mov w9, #0x1323
  0xfffffe000a0b15a0: ldr x8, [x20, #0xd8]
- 0xfffffe000a0b15a4: mov w9, #0x13b4
+ 0xfffffe000a0b5730: mov w9, #0x13b7
```
##### `0xfffffe000a0ace38` → `0xfffffe000a0b0fc4` (377 → 377 instrs — refs: 'iovmMapMemory', 'IODARTMapper', '(%s) %s::%s: Rejecting map request iodc=%p, iomd=%p, segleng')
```diff
  0xfffffe000a0ad3c0: add sp, sp, #0x130
- 0xfffffe000a0ad3c4: retabsppc 0xfffffe000a0ace3c
+ 0xfffffe000a0b1550: retabsppc 0xfffffe000a0b0fc8
  0xfffffe000a0ad3c8: ldr x8, [x19, #0xd8]
- 0xfffffe000a0ad3cc: mov w9, #0x976
+ 0xfffffe000a0b1558: mov w9, #0x979
  0xfffffe000a0ad3ec: ldr x8, [x19, #0xd8]
- 0xfffffe000a0ad3f0: mov w9, #0x9e2
+ 0xfffffe000a0b157c: mov w9, #0x9e5
  0xfffffe000a0ad3f8: ldr x8, [x19, #0xd8]
- 0xfffffe000a0ad3fc: mov w9, #0x9e3
+ 0xfffffe000a0b1588: mov w9, #0x9e6
  0xfffffe000a0ad404: ldr x8, [x19, #0xd8]
- 0xfffffe000a0ad408: mov w9, #0x990
+ 0xfffffe000a0b1594: mov w9, #0x993
```
##### `0xfffffe000a0a9aa0` → `0xfffffe000a0adc20` (171 → 171 instrs — refs: 'IODARTMapper.cpp', '"%s: Mapper not registered: 0x%08x" @%s:%d', 'iommu-dart-translation')
```diff
  0xfffffe000a0a9bdc: ldr x8, [x19, #0xd8]
- 0xfffffe000a0a9be0: mov w9, #0x12b6
+ 0xfffffe000a0add60: mov w9, #0x12b9
  0xfffffe000a0a9d14: add sp, sp, #0x80
- 0xfffffe000a0a9d18: retabsppc 0xfffffe000a0a9aa4
+ 0xfffffe000a0ade98: retabsppc 0xfffffe000a0adc24
  0xfffffe000a0a9d1c: ldr x8, [x19, #0xd8]
- 0xfffffe000a0a9d20: mov w9, #0x127f
+ 0xfffffe000a0adea0: mov w9, #0x1282
  0xfffffe000a0a9d40: ldr x8, [x19, #0xd8]
- 0xfffffe000a0a9d44: mov w9, #0x12aa
+ 0xfffffe000a0adec4: mov w9, #0x12ad
```
##### `0xfffffe000a0ae9d8` → `0xfffffe000a0b2b64` (141 → 141 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0aeb60: add sp, sp, #0x70
- 0xfffffe000a0aeb64: retabsppc 0xfffffe000a0ae9dc
+ 0xfffffe000a0b2cf0: retabsppc 0xfffffe000a0b2b68
  0xfffffe000a0aeb68: ldr x8, [x19, #0xd8]
- 0xfffffe000a0aeb6c: mov w9, #0xf97
+ 0xfffffe000a0b2cf8: mov w9, #0xf9a
  0xfffffe000a0aeb74: ldr x8, [x19, #0xd8]
- 0xfffffe000a0aeb78: mov w9, #0xf98
+ 0xfffffe000a0b2d04: mov w9, #0xf9b
  0xfffffe000a0aeb80: ldr x8, [x19, #0xd8]
- 0xfffffe000a0aeb84: mov w9, #0xf99
+ 0xfffffe000a0b2d10: mov w9, #0xf9c
```
##### `0xfffffe000a0aec74` → `0xfffffe000a0b2e00` (205 → 205 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a0aeee4: ldr x8, [x19, #0xd8]
- 0xfffffe000a0aeee8: mov w9, #0xb37
+ 0xfffffe000a0b3074: mov w9, #0xb3a
  0xfffffe000a0aef50: add sp, sp, #0x60
- 0xfffffe000a0aef54: retabsppc 0xfffffe000a0aec78
+ 0xfffffe000a0b30e0: retabsppc 0xfffffe000a0b2e04
  0xfffffe000a0aef58: ldr x8, [x19, #0xd8]
- 0xfffffe000a0aef5c: mov w9, #0xb2a
+ 0xfffffe000a0b30e8: mov w9, #0xb2d
  0xfffffe000a0aef7c: ldr x8, [x19, #0xd8]
- 0xfffffe000a0aef80: mov w9, #0xb02
+ 0xfffffe000a0b310c: mov w9, #0xb05
```
##### `0xfffffe000a0acce8` → `0xfffffe000a0b0e74` (78 → 78 instrs — refs: '_iomdCacheReclaimStop', 'IODARTMapper', '(%s) %s::%s: result=%d,_reclaimScheduled=%d\n')
```diff
  0xfffffe000a0acdb0: add sp, sp, #0x50
- 0xfffffe000a0acdb4: retabsppc 0xfffffe000a0accec
+ 0xfffffe000a0b0f40: retabsppc 0xfffffe000a0b0e78
  0xfffffe000a0acdf0: add sp, sp, #0x50
- 0xfffffe000a0acdf4: autibsppc 0xfffffe000a0accec
+ 0xfffffe000a0b0f80: autibsppc 0xfffffe000a0b0e78
  0xfffffe000a0acdfc: ldr x8, [x19, #0xd8]
- 0xfffffe000a0ace00: mov w9, #0x925
+ 0xfffffe000a0b0f8c: mov w9, #0x928
```
##### `0xfffffe000a0adad0` → `0xfffffe000a0b1c5c` (328 → 328 instrs — refs: '_iovmAlloc', 'IODARTMapper', '(%s) %s::%s: allocation request for inactive DART: %d pages ')
```diff
  0xfffffe000a0addf8: add sp, sp, #0xa0
- 0xfffffe000a0addfc: retabsppc 0xfffffe000a0adad4
+ 0xfffffe000a0b1f88: retabsppc 0xfffffe000a0b1c60
  0xfffffe000a0adfc0: ldr x8, [x19, #0xd8]
- 0xfffffe000a0adfc4: mov w9, #0xe02
+ 0xfffffe000a0b2150: mov w9, #0xe05
  0xfffffe000a0adfe4: ldr x8, [x19, #0xd8]
- 0xfffffe000a0adfe8: mov w9, #0xdc3
+ 0xfffffe000a0b2174: mov w9, #0xdc6
```
##### `0xfffffe000a0ae010` → `0xfffffe000a0b219c` (437 → 437 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a0ae680: add sp, sp, #0x1a0
- 0xfffffe000a0ae684: retabsppc 0xfffffe000a0ae014
+ 0xfffffe000a0b2810: retabsppc 0xfffffe000a0b21a0
  0xfffffe000a0ae688: ldr x8, [x23, #0xd8]
- 0xfffffe000a0ae68c: mov w9, #0xa3f
+ 0xfffffe000a0b2818: mov w9, #0xa42
  0xfffffe000a0ae6ac: ldr x8, [x23, #0xd8]
- 0xfffffe000a0ae6b0: mov w9, #0xae1
+ 0xfffffe000a0b283c: mov w9, #0xae4
```
##### `0xfffffe000a0af2a4` → `0xfffffe000a0b3430` (112 → 112 instrs — refs: '_iovmFree', 'IODARTMapper', '(%s) %s::%s: free request at 0x%08x has different number of ')
```diff
  0xfffffe000a0af37c: add sp, sp, #0xa0
- 0xfffffe000a0af380: autibsppc 0xfffffe000a0af2a8
+ 0xfffffe000a0b350c: autibsppc 0xfffffe000a0b3434
  0xfffffe000a0af438: add sp, sp, #0xa0
- 0xfffffe000a0af43c: retabsppc 0xfffffe000a0af2a8
+ 0xfffffe000a0b35c8: retabsppc 0xfffffe000a0b3434
  0xfffffe000a0af440: ldr x8, [x20, #0xd8]
- 0xfffffe000a0af444: mov w9, #0xfcb
+ 0xfffffe000a0b35d0: mov w9, #0xfce
```
##### `0xfffffe000a0af4ec` → `0xfffffe000a0b3678` (72 → 72 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0af5d4: add sp, sp, #0x70
- 0xfffffe000a0af5d8: retabsppc 0xfffffe000a0af4f0
+ 0xfffffe000a0b3764: retabsppc 0xfffffe000a0b367c
  0xfffffe000a0af5dc: ldr x8, [x19, #0xd8]
- 0xfffffe000a0af5e0: mov w9, #0xc4e
+ 0xfffffe000a0b376c: mov w9, #0xc51
  0xfffffe000a0af5e8: ldr x8, [x19, #0xd8]
- 0xfffffe000a0af5ec: mov w9, #0xc5d
+ 0xfffffe000a0b3778: mov w9, #0xc60
```
##### `0xfffffe000a0b08b8` → `0xfffffe000a0b4a44` (89 → 89 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0b09e4: add sp, sp, #0x50
- 0xfffffe000a0b09e8: retabsppc 0xfffffe000a0b08bc
+ 0xfffffe000a0b4b74: retabsppc 0xfffffe000a0b4a48
  0xfffffe000a0b09ec: ldr x8, [x19, #0xd8]
- 0xfffffe000a0b09f0: mov w9, #0x1111
+ 0xfffffe000a0b4b7c: mov w9, #0x1114
  0xfffffe000a0b09f8: ldr x8, [x19, #0xd8]
- 0xfffffe000a0b09fc: mov w9, #0x111a
+ 0xfffffe000a0b4b88: mov w9, #0x111d
```
##### `0xfffffe000a0b15c4` → `0xfffffe000a0b5750` (822 → 822 instrs — refs: 'iommu-parent', 'NewIODARTMapper', 'IODARTMapper')
```diff
  0xfffffe000a0b1c8c: add sp, sp, #0xb0
- 0xfffffe000a0b1c90: retabsppc 0xfffffe000a0b15c8
+ 0xfffffe000a0b5e1c: retabsppc 0xfffffe000a0b5754
  0xfffffe000a0b2248: ldr x8, [x26, #0xd8]
- 0xfffffe000a0b224c: mov w9, #0x12ee
+ 0xfffffe000a0b63d8: mov w9, #0x12f1
  0xfffffe000a0b2278: bl 0xfffffe000a0b7784
- 0xfffffe000a0b227c: mov w8, #0x14d8
+ 0xfffffe000a0b6408: mov w8, #0x14db
```
##### `0xfffffe000a0a7180` → `0xfffffe000a0ab300` (30 → 30 instrs)
```diff
  0xfffffe000a0a71b8: ldp x22, x21, [sp], #0x30
- 0xfffffe000a0a71bc: retabsppc 0xfffffe000a0a7184
+ 0xfffffe000a0ab33c: retabsppc 0xfffffe000a0ab304
  0xfffffe000a0a71e4: ldp x22, x21, [sp], #0x30
- 0xfffffe000a0a71e8: autibsppc 0xfffffe000a0a7184
+ 0xfffffe000a0ab368: autibsppc 0xfffffe000a0ab304
```
##### `0xfffffe000a0aa690` → `0xfffffe000a0ae810` (123 → 123 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed', '_findVMSpace')
```diff
  0xfffffe000a0aa6fc: ldr x8, [x21, #0xd8]
- 0xfffffe000a0aa700: mov w9, #0xd64
+ 0xfffffe000a0ae880: mov w9, #0xd67
  0xfffffe000a0aa874: add sp, sp, #0x80
- 0xfffffe000a0aa878: retabsppc 0xfffffe000a0aa694
+ 0xfffffe000a0ae9f8: retabsppc 0xfffffe000a0ae814
```
##### `0xfffffe000a0ac1b0` → `0xfffffe000a0b0330` (95 → 95 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0ac1fc: add sp, sp, #0x40
- 0xfffffe000a0ac200: retabsppc 0xfffffe000a0ac1b4
+ 0xfffffe000a0b0380: retabsppc 0xfffffe000a0b0334
  0xfffffe000a0ac2c8: add sp, sp, #0x40
- 0xfffffe000a0ac2cc: autibsppc 0xfffffe000a0ac1b4
+ 0xfffffe000a0b044c: autibsppc 0xfffffe000a0b0334
```
##### `0xfffffe000a0ac764` → `0xfffffe000a0b08e4` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0ac7a8: add sp, sp, #0x40
- 0xfffffe000a0ac7ac: autibsppc 0xfffffe000a0ac768
+ 0xfffffe000a0b092c: autibsppc 0xfffffe000a0b08e8
  0xfffffe000a0ac7bc: add sp, sp, #0x40
- 0xfffffe000a0ac7c0: retabsppc 0xfffffe000a0ac768
+ 0xfffffe000a0b0940: retabsppc 0xfffffe000a0b08e8
```
##### `0xfffffe000a0ac7e8` → `0xfffffe000a0b0968` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0ac82c: add sp, sp, #0x40
- 0xfffffe000a0ac830: autibsppc 0xfffffe000a0ac7ec
+ 0xfffffe000a0b09b0: autibsppc 0xfffffe000a0b096c
  0xfffffe000a0ac840: add sp, sp, #0x40
- 0xfffffe000a0ac844: retabsppc 0xfffffe000a0ac7ec
+ 0xfffffe000a0b09c4: retabsppc 0xfffffe000a0b096c
```
##### `0xfffffe000a0aff1c` → `0xfffffe000a0b40a8` (97 → 97 instrs — refs: 'IODARTMapper.cpp', '"%s: Request begin/end (0x%llx/0x%llx) not page aligned" @%s')
```diff
  0xfffffe000a0b0070: add sp, sp, #0x90
- 0xfffffe000a0b0074: retabsppc 0xfffffe000a0aff20
+ 0xfffffe000a0b4200: retabsppc 0xfffffe000a0b40ac
  0xfffffe000a0b0078: ldr x9, [x19, #0xd8]
- 0xfffffe000a0b007c: mov w10, #0xe90
+ 0xfffffe000a0b4208: mov w10, #0xe93
```
##### `0xfffffe000a0b00a0` → `0xfffffe000a0b422c` (147 → 147 instrs — refs: '_iovmInsertBatch', 'IODARTMapper', '(%s) %s::%s: VM insert does not fit in VM Space %p - vsPageC')
```diff
  0xfffffe000a0b02c0: add sp, sp, #0x90
- 0xfffffe000a0b02c4: retabsppc 0xfffffe000a0b00a4
+ 0xfffffe000a0b4450: retabsppc 0xfffffe000a0b4230
  0xfffffe000a0b02c8: ldr x8, [x19, #0xd8]
- 0xfffffe000a0b02cc: mov w9, #0xef0
+ 0xfffffe000a0b4458: mov w9, #0xef3
```
##### `0xfffffe000a0b02ec` → `0xfffffe000a0b4478` (140 → 140 instrs — refs: '_findVMSpaceReserved', 'IODARTMapper', '(%s) %s::%s: Allocated %d pages from page 0x%x in reserved D')
```diff
  0xfffffe000a0b03dc: add sp, sp, #0x80
- 0xfffffe000a0b03e0: retabsppc 0xfffffe000a0b02f0
+ 0xfffffe000a0b456c: retabsppc 0xfffffe000a0b447c
  0xfffffe000a0b04f8: ldr x8, [x21, #0xd8]
- 0xfffffe000a0b04fc: mov w9, #0xed1
+ 0xfffffe000a0b4688: mov w9, #0xed4
```
##### `0xfffffe000a0b051c` → `0xfffffe000a0b46a8` (90 → 90 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a0b0658: add sp, sp, #0x60
- 0xfffffe000a0b065c: retabsppc 0xfffffe000a0b0520
+ 0xfffffe000a0b47e8: retabsppc 0xfffffe000a0b46ac
  0xfffffe000a0b0660: ldr x8, [x19, #0xd8]
- 0xfffffe000a0b0664: mov w9, #0x1071
+ 0xfffffe000a0b47f0: mov w9, #0x1074
```
##### `0xfffffe000a0b0bbc` → `0xfffffe000a0b4d48` (152 → 152 instrs — refs: '_setParameter', 'IODARTMapper', '(%s) %s::%s: Logging options changed: 0x%08X\n')
```diff
  0xfffffe000a0b0df0: add sp, sp, #0x60
- 0xfffffe000a0b0df4: retabsppc 0xfffffe000a0b0bc0
+ 0xfffffe000a0b4f80: retabsppc 0xfffffe000a0b4d4c
  0xfffffe000a0b0df8: ldr x8, [x19, #0xd8]
- 0xfffffe000a0b0dfc: mov w9, #0x11ed
+ 0xfffffe000a0b4f88: mov w9, #0x11f0
```
##### `0xfffffe000a0b2418` → `0xfffffe000a0b65a4` (32 → 32 instrs — refs: 'IODARTMapper.cpp', '"%s: dynamic mapper dictionary contains reserved \'%s\' proper')
```diff
  0xfffffe000a0b2470: add sp, sp, #0x40
- 0xfffffe000a0b2474: retabsppc 0xfffffe000a0b241c
- 0xfffffe000a0b2478: mov w8, #0x145f
+ 0xfffffe000a0b6600: retabsppc 0xfffffe000a0b65a8
+ 0xfffffe000a0b6604: mov w8, #0x1462
```
##### `0xfffffe000a0b57c8` → `0xfffffe000a0b9954` (388 → 388 instrs — refs: 'retrieveVMLimits', 'externalMethod', 'IODARTMapperClient')
```diff
  0xfffffe000a0b5be4: add sp, sp, #0xa0
- 0xfffffe000a0b5be8: autibsppc 0xfffffe000a0b57cc
+ 0xfffffe000a0b9d74: autibsppc 0xfffffe000a0b9958
  0xfffffe000a0b5c30: add sp, sp, #0xa0
- 0xfffffe000a0b5c34: retabsppc 0xfffffe000a0b57cc
+ 0xfffffe000a0b9dc0: retabsppc 0xfffffe000a0b9958
```
##### `0xfffffe000a0b766c` → `0xfffffe000a0bb7f8` (26 → 26 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0b76a8: add sp, sp, #0x40
- 0xfffffe000a0b76ac: retabsppc 0xfffffe000a0b7670
+ 0xfffffe000a0bb838: retabsppc 0xfffffe000a0bb7fc
  0xfffffe000a0b76b0: ldr x8, [x19, #0xd8]
- 0xfffffe000a0b76b4: mov w9, #0x1009
+ 0xfffffe000a0bb840: mov w9, #0x100c
```
##### `0xfffffe000a0a4160` → `0xfffffe000a0a82e0` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a0a41a4: ldp x29, x30, [sp], #0x10
- 0xfffffe000a0a41a8: retabsppc 0xfffffe000a0a4164
+ 0xfffffe000a0a8328: retabsppc 0xfffffe000a0a82e4
```
##### `0xfffffe000a0a41b4` → `0xfffffe000a0a8334` (17 → 17 instrs — refs: 'dead-mappings')
```diff
  0xfffffe000a0a41f0: ldp x29, x30, [sp], #0x10
- 0xfffffe000a0a41f4: retabsppc 0xfffffe000a0a41b8
+ 0xfffffe000a0a8374: retabsppc 0xfffffe000a0a8338
```
##### `0xfffffe000a0a4210` → `0xfffffe000a0a8390` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a0a4254: ldp x29, x30, [sp], #0x10
- 0xfffffe000a0a4258: retabsppc 0xfffffe000a0a4214
+ 0xfffffe000a0a83d8: retabsppc 0xfffffe000a0a8394
```
##### `0xfffffe000a0a4294` → `0xfffffe000a0a8414` (367 → 367 instrs — refs: 'dart-options', 'smmu-options', 'manual-availability')
```diff
  0xfffffe000a0a47a4: add sp, sp, #0x60
- 0xfffffe000a0a47a8: retabsppc 0xfffffe000a0a4298
+ 0xfffffe000a0a8928: retabsppc 0xfffffe000a0a8418
```
##### `0xfffffe000a0a4850` → `0xfffffe000a0a89d0` (31 → 31 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0a4894: add sp, sp, #0x30
- 0xfffffe000a0a4898: retabsppc 0xfffffe000a0a4854
+ 0xfffffe000a0a8a18: retabsppc 0xfffffe000a0a89d4
```
##### `0xfffffe000a0a48cc` → `0xfffffe000a0a8a4c` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0a49f8: add sp, sp, #0x50
- 0xfffffe000a0a49fc: autibsppc 0xfffffe000a0a48d0
+ 0xfffffe000a0a8b7c: autibsppc 0xfffffe000a0a8a50
```
##### `0xfffffe000a0a4a30` → `0xfffffe000a0a8bb0` (45 → 45 instrs)
```diff
  0xfffffe000a0a4adc: ldp x22, x21, [sp], #0x30
- 0xfffffe000a0a4ae0: retabsppc 0xfffffe000a0a4a34
+ 0xfffffe000a0a8c60: retabsppc 0xfffffe000a0a8bb4
```
##### `0xfffffe000a0a4ae4` → `0xfffffe000a0a8c64` (13 → 13 instrs)
```diff
  0xfffffe000a0a4b10: ldp x20, x19, [sp], #0x20
- 0xfffffe000a0a4b14: retabsppc 0xfffffe000a0a4ae8
+ 0xfffffe000a0a8c94: retabsppc 0xfffffe000a0a8c68
```
</details>

#### Added Functions (1)

| New VA | Instrs | Referenced Strings |
| :--- | ---: | :--- |
| `0xfffffe000a0b0c24` | `50` | `_iomdCacheReclaimIsRunning`, `IODARTMapper`, `(%s) %s::%s: result=%d,_reclaimScheduled=%d\n` |

#### Removed Functions (1)

| Old VA | Instrs | Referenced Strings |
| :--- | ---: | :--- |
| `0xfffffe000a0acb44` | `50` | `_iomdCacheReclaimIsRunning`, `IODARTMapper`, `(%s) %s::%s: result=%d,_reclaimScheduled=%d\n` |
