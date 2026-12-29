# DART High-Level Diff: 27.2 beta 2 (24B5089g) → 27.2 beta 3 (24B5099f)

## Kext Overview

| Kext | Status | Functions (Old → New) | Changed / Added / Removed | Strings (+/-) |
| :--- | :--- | :---: | :---: | :---: |
| `com.apple.driver.AppleT8110DART` | `changed` | `171 → 171` | `81 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.AudioSharedDARTMapperProxy` | `changed` | `158 → 158` | `59 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.IODARTFamily` | `changed` | `398 → 398` | `214 / +0 / -0` | `+0 / -0` |

## `com.apple.driver.AppleT8110DART` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe00077b7280` → `0xfffffe00077a8570`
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
| `0xfffffe000980bb78` | `0xfffffe00097a1b68` | `71 → 71` | `2` | — |
| `0xfffffe000980d2b0` | `0xfffffe00097a32a0` | `69 → 69` | `2` | — |
| `0xfffffe000980e4d8` | `0xfffffe00097a44c8` | `19 → 19` | `2` | — |
| `0xfffffe000980f68c` | `0xfffffe00097a567c` | `416 → 416` | `2` | `SMMU`, `DART`, ` after shutdown`, `_fatalException`, +28 more |
| `0xfffffe0009811ca0` | `0xfffffe00097a7c90` | `44 → 44` | `2` | — |
| `0xfffffe00098076c0` | `0xfffffe000979d6b0` | `19 → 19` | `1` | `AppleT8110DART` |
| `0xfffffe0009807714` | `0xfffffe000979d704` | `14 → 14` | `1` | — |
| `0xfffffe000980774c` | `0xfffffe000979d73c` | `14 → 14` | `1` | — |
| `0xfffffe0009807794` | `0xfffffe000979d784` | `15 → 15` | `1` | — |
| `0xfffffe00098077f8` | `0xfffffe000979d7e8` | `19 → 19` | `1` | `AppleT8110DART` |
| `0xfffffe0009807844` | `0xfffffe000979d834` | `27 → 27` | `1` | — |
| `0xfffffe00098078c4` | `0xfffffe000979d8b4` | `23 → 23` | `1` | — |
| `0xfffffe0009807920` | `0xfffffe000979d910` | `23 → 23` | `1` | — |
| `0xfffffe000980797c` | `0xfffffe000979d96c` | `638 → 638` | `1` | `start`, `AppleT8110DART`, `(%s) %s::%s: Full state capture log option ignored -- requires l…`, `dart-id`, +8 more |
| `0xfffffe0009808374` | `0xfffffe000979e364` | `1034 → 1034` | `1` | `sids`, `bypass`, `bypass-address`, `pio-granularity`, +53 more |
| `0xfffffe000980939c` | `0xfffffe000979f38c` | `1446 → 1446` | `1` | `protection-granularity`, `vm-size`, `vm-base`, `vm-alignment`, +23 more |
| `0xfffffe000980aa34` | `0xfffffe00097a0a24` | `152 → 152` | `1` | `dart-tunables-instance-%d`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000980ad08` | `0xfffffe00097a0cf8` | `95 → 95` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000980ae84` | `0xfffffe00097a0e74` | `599 → 599` | `1` | `dual-vc-llt-workaround-%d`, `filter-data-instance-%d`, `dapf-instance-%d`, `allow-dram-apf-slices-%d`, +7 more |
| `0xfffffe000980b7e0` | `0xfffffe00097a17d0` | `128 → 128` | `1` | `clock-protection-slice-index`, `dart-ungang-shared-ps`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000980b9e0` | `0xfffffe00097a19d0` | `72 → 72` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000980bb14` | `0xfffffe00097a1b04` | `25 → 25` | `1` | — |
| `0xfffffe000980bc94` | `0xfffffe00097a1c84` | `255 → 255` | `1` | `_prepareForPowerDown`, `AppleT8110DART`, `(%s) %s::%s: TLIMITs clamped. Client reset required!\n`, `/AppleT8110DART.h`, +4 more |
| `0xfffffe000980c090` | `0xfffffe00097a2080` | `28 → 28` | `1` | — |
| `0xfffffe000980c100` | `0xfffffe00097a20f0` | `53 → 53` | `1` | — |
| `0xfffffe000980c1d4` | `0xfffffe00097a21c4` | `85 → 85` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000980c56c` | `0xfffffe00097a255c` | `74 → 74` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000980c694` | `0xfffffe00097a2684` | `168 → 168` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000980c934` | `0xfffffe00097a2924` | `90 → 90` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000980ca9c` | `0xfffffe00097a2a8c` | `109 → 109` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `"%s: failed to create dynamic SID %u for mapper %p: 0x%x" @%s:%d` |
| `0xfffffe000980cc50` | `0xfffffe00097a2c40` | `140 → 140` | `1` | `AppleT8110DART.cpp`, `"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffe000980ce80` | `0xfffffe00097a2e70` | `43 → 43` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `"%s: Unsupported DART version %x" @%s:%d` |
| `0xfffffe000980cf40` | `0xfffffe00097a2f30` | `35 → 35` | `1` | — |
| `0xfffffe000980cfcc` | `0xfffffe00097a2fbc` | `31 → 31` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000980d048` | `0xfffffe00097a3038` | `154 → 154` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000980d3c4` | `0xfffffe00097a33b4` | `40 → 40` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000980d464` | `0xfffffe00097a3454` | `144 → 144` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000980d708` | `0xfffffe00097a36f8` | `177 → 177` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000980d9cc` | `0xfffffe00097a39bc` | `189 → 189` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `(%s) %s:%u: VERIFY failed`, +2 more |
| `0xfffffe000980dcc0` | `0xfffffe00097a3cb0` | `110 → 110` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000980de78` | `0xfffffe00097a3e68` | `65 → 65` | `1` | — |
| `0xfffffe000980df98` | `0xfffffe00097a3f88` | `75 → 75` | `1` | `%s-%d`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000980e0c4` | `0xfffffe00097a40b4` | `261 → 261` | `1` | `_interruptAction`, `AppleT8110DART`, `(%s) %s::%s: DART interrupt while dirty shutdown is in progress\…`, `(%s) %s::%s: Spurious DART/SMMU interrupt: interrupt index %d\n`, +2 more |
| `0xfffffe000980e524` | `0xfffffe00097a4514` | `64 → 64` | `1` | — |
| `0xfffffe000980e624` | `0xfffffe00097a4614` | `125 → 125` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000980e818` | `0xfffffe00097a4808` | `216 → 216` | `1` | `AppleT8110DART.cpp`, `"%s (%p): Segment table changed: md %p page %#x segmentRefs[%#ll…`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffe000980eb80` | `0xfffffe00097a4b70` | `81 → 81` | `1` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000980ecc4` | `0xfffffe00097a4cb4` | `290 → 290` | `1` | `SMMU`, `DART`, ` after shutdown`, `_fatalExceptionPreGen2_2`, +26 more |
| `0xfffffe000980f14c` | `0xfffffe00097a513c` | `336 → 336` | `1` | `write`, `read`, ` after shutdown`, ` when unavailable`, +15 more |
| `0xfffffe000980fd0c` | `0xfffffe00097a5cfc` | `250 → 250` | `1` | `read`, `write`, ` after shutdown`, ` when unavailable`, +11 more |
| `0xfffffe00098101f0` | `0xfffffe00097a61e0` | `498 → 498` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `unknown`, +1 more |
| `0xfffffe00098109b8` | `0xfffffe00097a69a8` | `10 → 10` | `1` | — |
| `0xfffffe00098109e0` | `0xfffffe00097a69d0` | `139 → 139` | `1` | — |
| `0xfffffe0009810c0c` | `0xfffffe00097a6bfc` | `224 → 224` | `1` | — |
| `0xfffffe0009810f8c` | `0xfffffe00097a6f7c` | `54 → 54` | `1` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009811064` | `0xfffffe00097a7054` | `54 → 54` | `1` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000981113c` | `0xfffffe00097a712c` | `339 → 339` | `1` | `AppleT8110DART.cpp`, `no `, `"%s (%p): Secondary exception DART instance %u %sSID %d" @%s:%d`, `_secondaryException`, +9 more |
| `0xfffffe0009811688` | `0xfffffe00097a7678` | `117 → 117` | `1` | `_interruptHandlerPreGen2_2`, `AppleT8110DART`, `(%s) %s::%s: DART interrupt while disabled by the client\n` |
| `0xfffffe000981185c` | `0xfffffe00097a784c` | `176 → 176` | `1` | `_handleInterrupt`, `AppleT8110DART`, `(%s) %s::%s: DART interrupt while disabled by the client\n` |
| `0xfffffe0009811b28` | `0xfffffe00097a7b18` | `47 → 47` | `1` | — |
| … | … | … | … | _21 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 81)</i></summary>

##### `0xfffffe000980bb78` → `0xfffffe00097a1b68` (71 → 71 instrs)
```diff
  0xfffffe000980bbc4: ldp x22, x21, [sp], #0x30
- 0xfffffe000980bbc8: autibsppc 0xfffffe000980bb7c
+ 0xfffffe00097a1bb8: autibsppc 0xfffffe00097a1b6c
  0xfffffe000980bc84: ldp x22, x21, [sp], #0x30
- 0xfffffe000980bc88: retabsppc 0xfffffe000980bb7c
+ 0xfffffe00097a1c78: retabsppc 0xfffffe00097a1b6c
```
##### `0xfffffe000980d2b0` → `0xfffffe00097a32a0` (69 → 69 instrs)
```diff
  0xfffffe000980d344: ldp x22, x21, [sp], #0x30
- 0xfffffe000980d348: retabsppc 0xfffffe000980d2b4
+ 0xfffffe00097a3338: retabsppc 0xfffffe00097a32a4
  0xfffffe000980d3b0: ldp x22, x21, [sp], #0x30
- 0xfffffe000980d3b4: autibsppc 0xfffffe000980d2b4
+ 0xfffffe00097a33a4: autibsppc 0xfffffe00097a32a4
```
##### `0xfffffe000980e4d8` → `0xfffffe00097a44c8` (19 → 19 instrs)
```diff
  0xfffffe000980e504: ldp x20, x19, [sp], #0x20
- 0xfffffe000980e508: autibsppc 0xfffffe000980e4dc
+ 0xfffffe00097a44f8: autibsppc 0xfffffe00097a44cc
  0xfffffe000980e518: ldp x20, x19, [sp], #0x20
- 0xfffffe000980e51c: autibsppc 0xfffffe000980e4dc
+ 0xfffffe00097a450c: autibsppc 0xfffffe00097a44cc
```
##### `0xfffffe000980f68c` → `0xfffffe00097a567c` (416 → 416 instrs — refs: 'SMMU', 'DART', ' after shutdown')
```diff
  0xfffffe000980f9ac: add sp, sp, #0xc0
- 0xfffffe000980f9b0: retabsppc 0xfffffe000980f690
+ 0xfffffe00097a59a0: retabsppc 0xfffffe00097a5680
  0xfffffe000980f9e4: ldrsw x16, [x17, x16, lsl #2]
- 0xfffffe000980f9e8: adr x17, 0xfffffe000980f9e8
+ 0xfffffe00097a59d8: adr x17, 0xfffffe00097a59d8
```
##### `0xfffffe0009811ca0` → `0xfffffe00097a7c90` (44 → 44 instrs)
```diff
  0xfffffe0009811d34: ldp x20, x19, [sp], #0x20
- 0xfffffe0009811d38: retabsppc 0xfffffe0009811ca4
+ 0xfffffe00097a7d28: retabsppc 0xfffffe00097a7c94
  0xfffffe0009811d44: ldp x20, x19, [sp], #0x20
- 0xfffffe0009811d48: autibsppc 0xfffffe0009811ca4
+ 0xfffffe00097a7d38: autibsppc 0xfffffe00097a7c94
```
##### `0xfffffe00098076c0` → `0xfffffe000979d6b0` (19 → 19 instrs — refs: 'AppleT8110DART')
```diff
  0xfffffe0009807704: ldp x29, x30, [sp], #0x10
- 0xfffffe0009807708: retabsppc 0xfffffe00098076c4
+ 0xfffffe000979d6f8: retabsppc 0xfffffe000979d6b4
```
##### `0xfffffe0009807714` → `0xfffffe000979d704` (14 → 14 instrs)
```diff
  0xfffffe0009807744: ldp x29, x30, [sp], #0x10
- 0xfffffe0009807748: retabsppc 0xfffffe0009807718
+ 0xfffffe000979d738: retabsppc 0xfffffe000979d708
```
##### `0xfffffe000980774c` → `0xfffffe000979d73c` (14 → 14 instrs)
```diff
  0xfffffe000980777c: ldp x29, x30, [sp], #0x10
- 0xfffffe0009807780: retabsppc 0xfffffe0009807750
+ 0xfffffe000979d770: retabsppc 0xfffffe000979d740
```
##### `0xfffffe0009807794` → `0xfffffe000979d784` (15 → 15 instrs)
```diff
  0xfffffe00098077c4: ldp x20, x19, [sp], #0x20
- 0xfffffe00098077c8: autibsppc 0xfffffe0009807798
+ 0xfffffe000979d7b8: autibsppc 0xfffffe000979d788
```
##### `0xfffffe00098077f8` → `0xfffffe000979d7e8` (19 → 19 instrs — refs: 'AppleT8110DART')
```diff
  0xfffffe000980783c: ldp x29, x30, [sp], #0x10
- 0xfffffe0009807840: retabsppc 0xfffffe00098077fc
+ 0xfffffe000979d830: retabsppc 0xfffffe000979d7ec
```
##### `0xfffffe0009807844` → `0xfffffe000979d834` (27 → 27 instrs)
```diff
  0xfffffe00098078a8: ldp x20, x19, [sp], #0x20
- 0xfffffe00098078ac: retabsppc 0xfffffe0009807848
+ 0xfffffe000979d89c: retabsppc 0xfffffe000979d838
```
##### `0xfffffe00098078c4` → `0xfffffe000979d8b4` (23 → 23 instrs)
```diff
  0xfffffe0009807918: ldp x20, x19, [sp], #0x20
- 0xfffffe000980791c: retabsppc 0xfffffe00098078c8
+ 0xfffffe000979d90c: retabsppc 0xfffffe000979d8b8
```
##### `0xfffffe0009807920` → `0xfffffe000979d910` (23 → 23 instrs)
```diff
  0xfffffe0009807974: ldp x20, x19, [sp], #0x20
- 0xfffffe0009807978: retabsppc 0xfffffe0009807924
+ 0xfffffe000979d968: retabsppc 0xfffffe000979d914
```
##### `0xfffffe000980797c` → `0xfffffe000979d96c` (638 → 638 instrs — refs: 'start', 'AppleT8110DART', '(%s) %s::%s: Full state capture log option ignored -- requir')
```diff
  0xfffffe000980828c: ldp x28, x27, [sp], #0x60
- 0xfffffe0009808290: retabsppc 0xfffffe0009807980
+ 0xfffffe000979e280: retabsppc 0xfffffe000979d970
```
##### `0xfffffe0009808374` → `0xfffffe000979e364` (1034 → 1034 instrs — refs: 'sids', 'bypass', 'bypass-address')
```diff
  0xfffffe0009809274: add sp, sp, #0x60
- 0xfffffe0009809278: retabsppc 0xfffffe0009808378
+ 0xfffffe000979f268: retabsppc 0xfffffe000979e368
```
##### `0xfffffe000980939c` → `0xfffffe000979f38c` (1446 → 1446 instrs — refs: 'protection-granularity', 'vm-size', 'vm-base')
```diff
  0xfffffe000980a6ec: add sp, sp, #0x150
- 0xfffffe000980a6f0: retabsppc 0xfffffe00098093a0
+ 0xfffffe00097a06e0: retabsppc 0xfffffe000979f390
```
##### `0xfffffe000980aa34` → `0xfffffe00097a0a24` (152 → 152 instrs — refs: 'dart-tunables-instance-%d', '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000980ac4c: add sp, sp, #0x90
- 0xfffffe000980ac50: retabsppc 0xfffffe000980aa38
+ 0xfffffe00097a0c40: retabsppc 0xfffffe00097a0a28
```
##### `0xfffffe000980ad08` → `0xfffffe00097a0cf8` (95 → 95 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000980ae40: add sp, sp, #0x60
- 0xfffffe000980ae44: retabsppc 0xfffffe000980ad0c
+ 0xfffffe00097a0e34: retabsppc 0xfffffe00097a0cfc
```
##### `0xfffffe000980ae84` → `0xfffffe00097a0e74` (599 → 599 instrs — refs: 'dual-vc-llt-workaround-%d', 'filter-data-instance-%d', 'dapf-instance-%d')
```diff
  0xfffffe000980b64c: ldp x28, x27, [sp], #0x60
- 0xfffffe000980b650: retabsppc 0xfffffe000980ae88
+ 0xfffffe00097a1640: retabsppc 0xfffffe00097a0e78
```
##### `0xfffffe000980b7e0` → `0xfffffe00097a17d0` (128 → 128 instrs — refs: 'clock-protection-slice-index', 'dart-ungang-shared-ps', '/AppleT8110DART.cpp')
```diff
  0xfffffe000980b9a0: add sp, sp, #0x50
- 0xfffffe000980b9a4: retabsppc 0xfffffe000980b7e4
+ 0xfffffe00097a1994: retabsppc 0xfffffe00097a17d4
```
##### `0xfffffe000980b9e0` → `0xfffffe00097a19d0` (72 → 72 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000980babc: add sp, sp, #0x50
- 0xfffffe000980bac0: retabsppc 0xfffffe000980b9e4
+ 0xfffffe00097a1ab0: retabsppc 0xfffffe00097a19d4
```
##### `0xfffffe000980bb14` → `0xfffffe00097a1b04` (25 → 25 instrs)
```diff
  0xfffffe000980bb6c: ldp x22, x21, [sp], #0x30
- 0xfffffe000980bb70: autibsppc 0xfffffe000980bb14
+ 0xfffffe00097a1b60: autibsppc 0xfffffe00097a1b04
```
##### `0xfffffe000980bc94` → `0xfffffe00097a1c84` (255 → 255 instrs — refs: '_prepareForPowerDown', 'AppleT8110DART', '(%s) %s::%s: TLIMITs clamped. Client reset required!\n')
```diff
  0xfffffe000980bfd8: add sp, sp, #0xb0
- 0xfffffe000980bfdc: retabsppc 0xfffffe000980bc98
+ 0xfffffe00097a1fcc: retabsppc 0xfffffe00097a1c88
```
##### `0xfffffe000980c090` → `0xfffffe00097a2080` (28 → 28 instrs)
```diff
  0xfffffe000980c0f8: ldp x22, x21, [sp], #0x30
- 0xfffffe000980c0fc: retabsppc 0xfffffe000980c094
+ 0xfffffe00097a20ec: retabsppc 0xfffffe00097a2084
```
##### `0xfffffe000980c100` → `0xfffffe00097a20f0` (53 → 53 instrs)
```diff
  0xfffffe000980c1cc: ldp x20, x19, [sp], #0x20
- 0xfffffe000980c1d0: retabsppc 0xfffffe000980c104
+ 0xfffffe00097a21c0: retabsppc 0xfffffe00097a20f4
```
##### `0xfffffe000980c1d4` → `0xfffffe00097a21c4` (85 → 85 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000980c2f0: add sp, sp, #0x50
- 0xfffffe000980c2f4: retabsppc 0xfffffe000980c1d8
+ 0xfffffe00097a22e4: retabsppc 0xfffffe00097a21c8
```
##### `0xfffffe000980c56c` → `0xfffffe00097a255c` (74 → 74 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000980c644: add sp, sp, #0x60
- 0xfffffe000980c648: retabsppc 0xfffffe000980c570
+ 0xfffffe00097a2638: retabsppc 0xfffffe00097a2560
```
##### `0xfffffe000980c694` → `0xfffffe00097a2684` (168 → 168 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000980c8f0: add sp, sp, #0x60
- 0xfffffe000980c8f4: retabsppc 0xfffffe000980c698
+ 0xfffffe00097a28e4: retabsppc 0xfffffe00097a2688
```
##### `0xfffffe000980c934` → `0xfffffe00097a2924` (90 → 90 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000980ca64: add sp, sp, #0x50
- 0xfffffe000980ca68: retabsppc 0xfffffe000980c938
+ 0xfffffe00097a2a58: retabsppc 0xfffffe00097a2928
```
##### `0xfffffe000980ca9c` → `0xfffffe00097a2a8c` (109 → 109 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffe000980cbd8: add sp, sp, #0x60
- 0xfffffe000980cbdc: retabsppc 0xfffffe000980caa0
+ 0xfffffe00097a2bcc: retabsppc 0xfffffe00097a2a90
```
##### `0xfffffe000980cc50` → `0xfffffe00097a2c40` (140 → 140 instrs — refs: 'AppleT8110DART.cpp', '"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d', '/AppleT8110DART.cpp')
```diff
  0xfffffe000980ce20: add sp, sp, #0x60
- 0xfffffe000980ce24: retabsppc 0xfffffe000980cc54
+ 0xfffffe00097a2e14: retabsppc 0xfffffe00097a2c44
```
##### `0xfffffe000980ce80` → `0xfffffe00097a2e70` (43 → 43 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffe000980cedc: add sp, sp, #0x30
- 0xfffffe000980cee0: retabsppc 0xfffffe000980ce84
+ 0xfffffe00097a2ed0: retabsppc 0xfffffe00097a2e74
```
##### `0xfffffe000980cf40` → `0xfffffe00097a2f30` (35 → 35 instrs)
```diff
  0xfffffe000980cfc4: ldp x20, x19, [sp], #0x20
- 0xfffffe000980cfc8: retabsppc 0xfffffe000980cf44
+ 0xfffffe00097a2fb8: retabsppc 0xfffffe00097a2f34
```
##### `0xfffffe000980cfcc` → `0xfffffe00097a2fbc` (31 → 31 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000980d01c: add sp, sp, #0x40
- 0xfffffe000980d020: retabsppc 0xfffffe000980cfd0
+ 0xfffffe00097a3010: retabsppc 0xfffffe00097a2fc0
```
##### `0xfffffe000980d048` → `0xfffffe00097a3038` (154 → 154 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000980d278: add sp, sp, #0x50
- 0xfffffe000980d27c: retabsppc 0xfffffe000980d04c
+ 0xfffffe00097a326c: retabsppc 0xfffffe00097a303c
```
##### `0xfffffe000980d3c4` → `0xfffffe00097a33b4` (40 → 40 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000980d42c: add sp, sp, #0x40
- 0xfffffe000980d430: autibsppc 0xfffffe000980d3c8
+ 0xfffffe00097a3420: autibsppc 0xfffffe00097a33b8
```
##### `0xfffffe000980d464` → `0xfffffe00097a3454` (144 → 144 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000980d620: add sp, sp, #0x90
- 0xfffffe000980d624: retabsppc 0xfffffe000980d468
+ 0xfffffe00097a3614: retabsppc 0xfffffe00097a3458
```
##### `0xfffffe000980d708` → `0xfffffe00097a36f8` (177 → 177 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000980d924: add sp, sp, #0xa0
- 0xfffffe000980d928: retabsppc 0xfffffe000980d70c
+ 0xfffffe00097a3918: retabsppc 0xfffffe00097a36fc
```
##### `0xfffffe000980d9cc` → `0xfffffe00097a39bc` (189 → 189 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffe000980dbc0: add sp, sp, #0xd0
- 0xfffffe000980dbc4: retabsppc 0xfffffe000980d9d0
+ 0xfffffe00097a3bb4: retabsppc 0xfffffe00097a39c0
```
##### `0xfffffe000980dcc0` → `0xfffffe00097a3cb0` (110 → 110 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000980de00: add sp, sp, #0x60
- 0xfffffe000980de04: retabsppc 0xfffffe000980dcc4
+ 0xfffffe00097a3df4: retabsppc 0xfffffe00097a3cb4
```
</details>

## `com.apple.driver.AudioSharedDARTMapperProxy` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe0007db6f10` → `0xfffffe0007da9ad0`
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
| `0xfffffe000a9b7af0` | `0xfffffe000a94eb30` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a9b7b44` | `0xfffffe000a94eb84` | `15 → 15` | `1` | — |
| `0xfffffe000a9b7b80` | `0xfffffe000a94ebc0` | `15 → 15` | `1` | — |
| `0xfffffe000a9b7bbc` | `0xfffffe000a94ebfc` | `38 → 38` | `1` | — |
| `0xfffffe000a9b7c54` | `0xfffffe000a94ec94` | `38 → 38` | `1` | — |
| `0xfffffe000a9b7cec` | `0xfffffe000a94ed2c` | `15 → 15` | `1` | — |
| `0xfffffe000a9b7d50` | `0xfffffe000a94ed90` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a9b7d9c` | `0xfffffe000a94eddc` | `28 → 28` | `1` | — |
| `0xfffffe000a9b7e20` | `0xfffffe000a94ee60` | `24 → 24` | `1` | — |
| `0xfffffe000a9b7e80` | `0xfffffe000a94eec0` | `24 → 24` | `1` | — |
| `0xfffffe000a9b7ee0` | `0xfffffe000a94ef20` | `156 → 156` | `1` | — |
| `0xfffffe000a9b8150` | `0xfffffe000a94f190` | `56 → 56` | `1` | — |
| `0xfffffe000a9b8230` | `0xfffffe000a94f270` | `106 → 106` | `1` | — |
| `0xfffffe000a9b83d8` | `0xfffffe000a94f418` | `21 → 21` | `1` | — |
| `0xfffffe000a9b8450` | `0xfffffe000a94f490` | `21 → 21` | `1` | — |
| `0xfffffe000a9b84a4` | `0xfffffe000a94f4e4` | `18 → 18` | `1` | — |
| `0xfffffe000a9b84ec` | `0xfffffe000a94f52c` | `15 → 15` | `1` | — |
| `0xfffffe000a9b8530` | `0xfffffe000a94f570` | `21 → 21` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a9b8594` | `0xfffffe000a94f5d4` | `7 → 7` | `1` | `/Library/Caches/com.apple.xbs/58AF0CA6-0167-4385-9E06-3D71E2FB31…`, `/Library/Caches/com.apple.xbs/C80A3354-E76F-4683-ACEB-2870843A3E…` |
| `0xfffffe000a9b85e0` | `0xfffffe000a94f620` | `51 → 51` | `1` | — |
| `0xfffffe000a9b86ac` | `0xfffffe000a94f6ec` | `65 → 65` | `1` | — |
| `0xfffffe000a9b8b9c` | `0xfffffe000a94fbdc` | `230 → 230` | `1` | — |
| `0xfffffe000a9b92a8` | `0xfffffe000a9502e8` | `210 → 210` | `1` | — |
| `0xfffffe000a9b95f0` | `0xfffffe000a950630` | `210 → 210` | `1` | — |
| `0xfffffe000a9b9938` | `0xfffffe000a950978` | `22 → 22` | `1` | — |
| `0xfffffe000a9b9990` | `0xfffffe000a9509d0` | `29 → 29` | `1` | — |
| `0xfffffe000a9b9a20` | `0xfffffe000a950a60` | `11 → 11` | `1` | — |
| `0xfffffe000a9b9a4c` | `0xfffffe000a950a8c` | `47 → 47` | `1` | — |
| `0xfffffe000a9b9b08` | `0xfffffe000a950b48` | `407 → 407` | `1` | — |
| `0xfffffe000a9ba164` | `0xfffffe000a9511a4` | `174 → 174` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9ba41c` | `0xfffffe000a95145c` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9ba6ac` | `0xfffffe000a9516ec` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9ba948` | `0xfffffe000a951988` | `139 → 139` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9bab74` | `0xfffffe000a951bb4` | `152 → 152` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a9baee0` | `0xfffffe000a951f20` | `151 → 151` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9bb13c` | `0xfffffe000a95217c` | `170 → 170` | `1` | — |
| `0xfffffe000a9bb3f0` | `0xfffffe000a952430` | `95 → 95` | `1` | — |
| `0xfffffe000a9bb56c` | `0xfffffe000a9525ac` | `115 → 115` | `1` | — |
| `0xfffffe000a9bb744` | `0xfffffe000a952784` | `93 → 93` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9bb8b8` | `0xfffffe000a9528f8` | `102 → 102` | `1` | — |
| `0xfffffe000a9bba50` | `0xfffffe000a952a90` | `57 → 57` | `1` | — |
| `0xfffffe000a9bbb34` | `0xfffffe000a952b74` | `285 → 285` | `1` | — |
| `0xfffffe000a9bbfa8` | `0xfffffe000a952fe8` | `145 → 145` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9bc1ec` | `0xfffffe000a95322c` | `90 → 90` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a9bc360` | `0xfffffe000a9533a0` | `142 → 142` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9bc598` | `0xfffffe000a9535d8` | `89 → 89` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a9bc708` | `0xfffffe000a953748` | `64 → 64` | `1` | — |
| `0xfffffe000a9bc808` | `0xfffffe000a953848` | `89 → 89` | `1` | — |
| `0xfffffe000a9bc96c` | `0xfffffe000a9539ac` | `102 → 102` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9bcb04` | `0xfffffe000a953b44` | `101 → 101` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a9bcc98` | `0xfffffe000a953cd8` | `81 → 81` | `1` | — |
| `0xfffffe000a9bcec8` | `0xfffffe000a953f08` | `26 → 26` | `1` | `started` |
| `0xfffffe000a9bcf30` | `0xfffffe000a953f70` | `24 → 24` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a9bcf90` | `0xfffffe000a953fd0` | `25 → 25` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a9bcff4` | `0xfffffe000a954034` | `26 → 26` | `1` | `!((mExclaveCommsEndpoint) == nullptr)` |
| `0xfffffe000a9bd05c` | `0xfffffe000a95409c` | `26 → 26` | `1` | `!((mWorkLoop) == nullptr)` |
| `0xfffffe000a9bd0c4` | `0xfffffe000a954104` | `26 → 26` | `1` | `!((provider) == nullptr)` |
| `0xfffffe000a9bd12c` | `0xfffffe000a95416c` | `26 → 26` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a9bd194` | `0xfffffe000a9541d4` | `26 → 26` | `1` | `ret = ret == 0 ` |

<details>
<summary><i>View normalized instruction diffs (top 40 of 59)</i></summary>

##### `0xfffffe000a9b7af0` → `0xfffffe000a94eb30` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a9b7b34: ldp x29, x30, [sp], #0x10
- 0xfffffe000a9b7b38: retabsppc 0xfffffe000a9b7af4
+ 0xfffffe000a94eb78: retabsppc 0xfffffe000a94eb34
```
##### `0xfffffe000a9b7b44` → `0xfffffe000a94eb84` (15 → 15 instrs)
```diff
  0xfffffe000a9b7b78: ldp x29, x30, [sp], #0x10
- 0xfffffe000a9b7b7c: retabsppc 0xfffffe000a9b7b48
+ 0xfffffe000a94ebbc: retabsppc 0xfffffe000a94eb88
```
##### `0xfffffe000a9b7b80` → `0xfffffe000a94ebc0` (15 → 15 instrs)
```diff
  0xfffffe000a9b7bb4: ldp x29, x30, [sp], #0x10
- 0xfffffe000a9b7bb8: retabsppc 0xfffffe000a9b7b84
+ 0xfffffe000a94ebf8: retabsppc 0xfffffe000a94ebc4
```
##### `0xfffffe000a9b7bbc` → `0xfffffe000a94ebfc` (38 → 38 instrs)
```diff
  0xfffffe000a9b7c48: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9b7c4c: autibsppc 0xfffffe000a9b7bc0
+ 0xfffffe000a94ec8c: autibsppc 0xfffffe000a94ec00
```
##### `0xfffffe000a9b7c54` → `0xfffffe000a94ec94` (38 → 38 instrs)
```diff
  0xfffffe000a9b7ce0: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9b7ce4: autibsppc 0xfffffe000a9b7c58
+ 0xfffffe000a94ed24: autibsppc 0xfffffe000a94ec98
```
##### `0xfffffe000a9b7cec` → `0xfffffe000a94ed2c` (15 → 15 instrs)
```diff
  0xfffffe000a9b7d1c: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9b7d20: autibsppc 0xfffffe000a9b7cf0
+ 0xfffffe000a94ed60: autibsppc 0xfffffe000a94ed30
```
##### `0xfffffe000a9b7d50` → `0xfffffe000a94ed90` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a9b7d94: ldp x29, x30, [sp], #0x10
- 0xfffffe000a9b7d98: retabsppc 0xfffffe000a9b7d54
+ 0xfffffe000a94edd8: retabsppc 0xfffffe000a94ed94
```
##### `0xfffffe000a9b7d9c` → `0xfffffe000a94eddc` (28 → 28 instrs)
```diff
  0xfffffe000a9b7e04: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9b7e08: retabsppc 0xfffffe000a9b7da0
+ 0xfffffe000a94ee48: retabsppc 0xfffffe000a94ede0
```
##### `0xfffffe000a9b7e20` → `0xfffffe000a94ee60` (24 → 24 instrs)
```diff
  0xfffffe000a9b7e78: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9b7e7c: retabsppc 0xfffffe000a9b7e24
+ 0xfffffe000a94eebc: retabsppc 0xfffffe000a94ee64
```
##### `0xfffffe000a9b7e80` → `0xfffffe000a94eec0` (24 → 24 instrs)
```diff
  0xfffffe000a9b7ed8: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9b7edc: retabsppc 0xfffffe000a9b7e84
+ 0xfffffe000a94ef1c: retabsppc 0xfffffe000a94eec4
```
##### `0xfffffe000a9b7ee0` → `0xfffffe000a94ef20` (156 → 156 instrs)
```diff
  0xfffffe000a9b8148: add sp, sp, #0x40
- 0xfffffe000a9b814c: retabsppc 0xfffffe000a9b7ee4
+ 0xfffffe000a94f18c: retabsppc 0xfffffe000a94ef24
```
##### `0xfffffe000a9b8150` → `0xfffffe000a94f190` (56 → 56 instrs)
```diff
  0xfffffe000a9b8228: add sp, sp, #0xa0
- 0xfffffe000a9b822c: retabsppc 0xfffffe000a9b8154
+ 0xfffffe000a94f26c: retabsppc 0xfffffe000a94f194
```
##### `0xfffffe000a9b8230` → `0xfffffe000a94f270` (106 → 106 instrs)
```diff
  0xfffffe000a9b83a8: add sp, sp, #0x70
- 0xfffffe000a9b83ac: retabsppc 0xfffffe000a9b8234
+ 0xfffffe000a94f3ec: retabsppc 0xfffffe000a94f274
```
##### `0xfffffe000a9b83d8` → `0xfffffe000a94f418` (21 → 21 instrs)
```diff
  0xfffffe000a9b8424: add sp, sp, #0x30
- 0xfffffe000a9b8428: retabsppc 0xfffffe000a9b83dc
+ 0xfffffe000a94f468: retabsppc 0xfffffe000a94f41c
```
##### `0xfffffe000a9b8450` → `0xfffffe000a94f490` (21 → 21 instrs)
```diff
  0xfffffe000a9b849c: add sp, sp, #0x30
- 0xfffffe000a9b84a0: retabsppc 0xfffffe000a9b8454
+ 0xfffffe000a94f4e0: retabsppc 0xfffffe000a94f494
```
##### `0xfffffe000a9b84a4` → `0xfffffe000a94f4e4` (18 → 18 instrs)
```diff
  0xfffffe000a9b84e0: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9b84e4: autibsppc 0xfffffe000a9b84a8
+ 0xfffffe000a94f524: autibsppc 0xfffffe000a94f4e8
```
##### `0xfffffe000a9b84ec` → `0xfffffe000a94f52c` (15 → 15 instrs)
```diff
  0xfffffe000a9b851c: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9b8520: autibsppc 0xfffffe000a9b84f0
+ 0xfffffe000a94f560: autibsppc 0xfffffe000a94f530
```
##### `0xfffffe000a9b8530` → `0xfffffe000a94f570` (21 → 21 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a9b857c: ldp x29, x30, [sp], #0x10
- 0xfffffe000a9b8580: retabsppc 0xfffffe000a9b8534
+ 0xfffffe000a94f5c0: retabsppc 0xfffffe000a94f574
```
##### `0xfffffe000a9b8594` → `0xfffffe000a94f5d4` (7 → 7 instrs — refs: '/Library/Caches/com.apple.xbs/58AF0CA6-0167-4385-9E06-3D71E2', '/Library/Caches/com.apple.xbs/C80A3354-E76F-4683-ACEB-287084')
```diff
  0xfffffe000a9b8598: adrp x8, 0xfffffe0007db7000
- 0xfffffe000a9b859c: add x8, x8, #0x60a
+ 0xfffffe000a94f5dc: add x8, x8, #0x1ca
```
##### `0xfffffe000a9b85e0` → `0xfffffe000a94f620` (51 → 51 instrs)
```diff
  0xfffffe000a9b86a0: add sp, sp, #0xf0
- 0xfffffe000a9b86a4: retabsppc 0xfffffe000a9b85e4
+ 0xfffffe000a94f6e4: retabsppc 0xfffffe000a94f624
```
##### `0xfffffe000a9b86ac` → `0xfffffe000a94f6ec` (65 → 65 instrs)
```diff
  0xfffffe000a9b87a4: add sp, sp, #0x110
- 0xfffffe000a9b87a8: retabsppc 0xfffffe000a9b86b0
+ 0xfffffe000a94f7e8: retabsppc 0xfffffe000a94f6f0
```
##### `0xfffffe000a9b8b9c` → `0xfffffe000a94fbdc` (230 → 230 instrs)
```diff
  0xfffffe000a9b8f24: add sp, sp, #0x150
- 0xfffffe000a9b8f28: retabsppc 0xfffffe000a9b8ba0
+ 0xfffffe000a94ff68: retabsppc 0xfffffe000a94fbe0
```
##### `0xfffffe000a9b92a8` → `0xfffffe000a9502e8` (210 → 210 instrs)
```diff
  0xfffffe000a9b95e0: add sp, sp, #0x130
- 0xfffffe000a9b95e4: retabsppc 0xfffffe000a9b92ac
+ 0xfffffe000a950624: retabsppc 0xfffffe000a9502ec
```
##### `0xfffffe000a9b95f0` → `0xfffffe000a950630` (210 → 210 instrs)
```diff
  0xfffffe000a9b9928: add sp, sp, #0x130
- 0xfffffe000a9b992c: retabsppc 0xfffffe000a9b95f4
+ 0xfffffe000a95096c: retabsppc 0xfffffe000a950634
```
##### `0xfffffe000a9b9938` → `0xfffffe000a950978` (22 → 22 instrs)
```diff
  0xfffffe000a9b9988: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9b998c: retabsppc 0xfffffe000a9b993c
+ 0xfffffe000a9509cc: retabsppc 0xfffffe000a95097c
```
##### `0xfffffe000a9b9990` → `0xfffffe000a9509d0` (29 → 29 instrs)
```diff
  0xfffffe000a9b99fc: ldp x22, x21, [sp], #0x30
- 0xfffffe000a9b9a00: retabsppc 0xfffffe000a9b9994
+ 0xfffffe000a950a40: retabsppc 0xfffffe000a9509d4
```
##### `0xfffffe000a9b9a20` → `0xfffffe000a950a60` (11 → 11 instrs)
```diff
  0xfffffe000a9b9a44: add sp, sp, #0x20
- 0xfffffe000a9b9a48: retabsppc 0xfffffe000a9b9a24
+ 0xfffffe000a950a88: retabsppc 0xfffffe000a950a64
```
##### `0xfffffe000a9b9a4c` → `0xfffffe000a950a8c` (47 → 47 instrs)
```diff
  0xfffffe000a9b9b00: add sp, sp, #0x60
- 0xfffffe000a9b9b04: retabsppc 0xfffffe000a9b9a50
+ 0xfffffe000a950b44: retabsppc 0xfffffe000a950a90
```
##### `0xfffffe000a9b9b08` → `0xfffffe000a950b48` (407 → 407 instrs)
```diff
  0xfffffe000a9ba130: add sp, sp, #0xf0
- 0xfffffe000a9ba134: retabsppc 0xfffffe000a9b9b0c
+ 0xfffffe000a951174: retabsppc 0xfffffe000a950b4c
```
##### `0xfffffe000a9ba164` → `0xfffffe000a9511a4` (174 → 174 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a9ba3f0: add sp, sp, #0x60
- 0xfffffe000a9ba3f4: retabsppc 0xfffffe000a9ba168
+ 0xfffffe000a951434: retabsppc 0xfffffe000a9511a8
```
##### `0xfffffe000a9ba41c` → `0xfffffe000a95145c` (164 → 164 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a9ba680: add sp, sp, #0x60
- 0xfffffe000a9ba684: retabsppc 0xfffffe000a9ba420
+ 0xfffffe000a9516c4: retabsppc 0xfffffe000a951460
```
##### `0xfffffe000a9ba6ac` → `0xfffffe000a9516ec` (164 → 164 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a9ba910: add sp, sp, #0x60
- 0xfffffe000a9ba914: retabsppc 0xfffffe000a9ba6b0
+ 0xfffffe000a951954: retabsppc 0xfffffe000a9516f0
```
##### `0xfffffe000a9ba948` → `0xfffffe000a951988` (139 → 139 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a9bab08: add sp, sp, #0x120
- 0xfffffe000a9bab0c: retabsppc 0xfffffe000a9ba94c
+ 0xfffffe000a951b4c: retabsppc 0xfffffe000a95198c
```
##### `0xfffffe000a9bab74` → `0xfffffe000a951bb4` (152 → 152 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffe000a9bad90: add sp, sp, #0x130
- 0xfffffe000a9bad94: retabsppc 0xfffffe000a9bab78
+ 0xfffffe000a951dd4: retabsppc 0xfffffe000a951bb8
```
##### `0xfffffe000a9baee0` → `0xfffffe000a951f20` (151 → 151 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a9bb100: add sp, sp, #0x120
- 0xfffffe000a9bb104: retabsppc 0xfffffe000a9baee4
+ 0xfffffe000a952144: retabsppc 0xfffffe000a951f24
```
##### `0xfffffe000a9bb13c` → `0xfffffe000a95217c` (170 → 170 instrs)
```diff
  0xfffffe000a9bb3c0: add sp, sp, #0x140
- 0xfffffe000a9bb3c4: retabsppc 0xfffffe000a9bb140
+ 0xfffffe000a952404: retabsppc 0xfffffe000a952180
```
##### `0xfffffe000a9bb3f0` → `0xfffffe000a952430` (95 → 95 instrs)
```diff
  0xfffffe000a9bb558: add sp, sp, #0xf0
- 0xfffffe000a9bb55c: retabsppc 0xfffffe000a9bb3f4
+ 0xfffffe000a95259c: retabsppc 0xfffffe000a952434
```
##### `0xfffffe000a9bb56c` → `0xfffffe000a9525ac` (115 → 115 instrs)
```diff
  0xfffffe000a9bb72c: add sp, sp, #0x160
- 0xfffffe000a9bb730: retabsppc 0xfffffe000a9bb570
+ 0xfffffe000a952770: retabsppc 0xfffffe000a9525b0
```
##### `0xfffffe000a9bb744` → `0xfffffe000a952784` (93 → 93 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a9bb88c: add sp, sp, #0x120
- 0xfffffe000a9bb890: retabsppc 0xfffffe000a9bb748
+ 0xfffffe000a9528d0: retabsppc 0xfffffe000a952788
```
##### `0xfffffe000a9bb8b8` → `0xfffffe000a9528f8` (102 → 102 instrs)
```diff
  0xfffffe000a9bba3c: add sp, sp, #0x110
- 0xfffffe000a9bba40: retabsppc 0xfffffe000a9bb8bc
+ 0xfffffe000a952a80: retabsppc 0xfffffe000a9528fc
```
</details>

## `com.apple.driver.IODARTFamily` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe00079d7ce0` → `0xfffffe00079c93f0`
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
| `0xfffffe000a0aa460` | `0xfffffe000a040f80` | `280 → 280` | `7` | — |
| `0xfffffe000a0b5174` | `0xfffffe000a04bc94` | `375 → 375` | `4` | `callPlatformFunction`, `IODARTMapper`, `(%s) %s::%s: passed object %p is not IODARTVMAllocator\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a0ab300` | `0xfffffe000a041e20` | `30 → 30` | `2` | — |
| `0xfffffe000a0b0330` | `0xfffffe000a046e50` | `95 → 95` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0b08e4` | `0xfffffe000a047404` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0b0968` | `0xfffffe000a047488` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0b0e74` | `0xfffffe000a047994` | `78 → 78` | `2` | `_iomdCacheReclaimStop`, `IODARTMapper`, `(%s) %s::%s: result=%d,_reclaimScheduled=%d\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a0b3430` | `0xfffffe000a049f50` | `112 → 112` | `2` | `_iovmFree`, `IODARTMapper`, `(%s) %s::%s: free request at 0x%08x has different number of clie…`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a0b9954` | `0xfffffe000a050474` | `388 → 388` | `2` | `retrieveVMLimits`, `externalMethod`, `IODARTMapperClient`, `(%s) %s::%s: GetAllocations: no structure or descriptor\n` |
| `0xfffffe000a0a82e0` | `0xfffffe000a03ee00` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a0a8334` | `0xfffffe000a03ee54` | `17 → 17` | `1` | `dead-mappings` |
| `0xfffffe000a0a8390` | `0xfffffe000a03eeb0` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a0a8414` | `0xfffffe000a03ef34` | `367 → 367` | `1` | `dart-options`, `smmu-options`, `manual-availability`, `relaxed-rw-protections`, +12 more |
| `0xfffffe000a0a89d0` | `0xfffffe000a03f4f0` | `31 → 31` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0a8a4c` | `0xfffffe000a03f56c` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0a8bb0` | `0xfffffe000a03f6d0` | `45 → 45` | `1` | — |
| `0xfffffe000a0a8c64` | `0xfffffe000a03f784` | `13 → 13` | `1` | — |
| `0xfffffe000a0a8cb4` | `0xfffffe000a03f7d4` | `39 → 39` | `1` | — |
| `0xfffffe000a0a8d50` | `0xfffffe000a03f870` | `60 → 60` | `1` | — |
| `0xfffffe000a0a8e40` | `0xfffffe000a03f960` | `39 → 39` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0a8f0c` | `0xfffffe000a03fa2c` | `209 → 209` | `1` | `pt-region-%d`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0a9250` | `0xfffffe000a03fd70` | `83 → 83` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0a939c` | `0xfffffe000a03febc` | `77 → 77` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a0a94d0` | `0xfffffe000a03fff0` | `109 → 109` | `1` | `%s(%d): L%u(%d) page table @ %p:\n`, `  %016llx`, `%s L%u(%d): %04X:`, `%s\n` |
| `0xfffffe000a0a9684` | `0xfffffe000a0401a4` | `50 → 50` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a0a974c` | `0xfffffe000a04026c` | `648 → 648` | `1` | `real-time`, `l%u-tt-%u`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, +3 more |
| `0xfffffe000a0aa1b8` | `0xfffffe000a040cd8` | `57 → 57` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a0aa2e8` | `0xfffffe000a040e08` | `43 → 43` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0aa3b8` | `0xfffffe000a040ed8` | `42 → 42` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0aa8c0` | `0xfffffe000a0413e0` | `40 → 40` | `1` | — |
| `0xfffffe000a0aa978` | `0xfffffe000a041498` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0aaadc` | `0xfffffe000a0415fc` | `171 → 171` | `1` | `_errorHandlerUnregister`, `IODART`, `(%s) %s::%s: client_function=%p,%p clientObject=%p,%p clientOpti…`, `/IODART.cpp`, +1 more |
| `0xfffffe000a0aadc4` | `0xfffffe000a0418e4` | `13 → 13` | `1` | — |
| `0xfffffe000a0aadf8` | `0xfffffe000a041918` | `19 → 19` | `1` | — |
| `0xfffffe000a0aaecc` | `0xfffffe000a0419ec` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a0aaf20` | `0xfffffe000a041a40` | `14 → 14` | `1` | — |
| `0xfffffe000a0aaf58` | `0xfffffe000a041a78` | `14 → 14` | `1` | — |
| `0xfffffe000a0aafa0` | `0xfffffe000a041ac0` | `15 → 15` | `1` | — |
| `0xfffffe000a0ab004` | `0xfffffe000a041b24` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a0ab050` | `0xfffffe000a041b70` | `27 → 27` | `1` | — |
| `0xfffffe000a0ab0d0` | `0xfffffe000a041bf0` | `23 → 23` | `1` | — |
| `0xfffffe000a0ab12c` | `0xfffffe000a041c4c` | `23 → 23` | `1` | — |
| `0xfffffe000a0ab188` | `0xfffffe000a041ca8` | `27 → 27` | `1` | — |
| `0xfffffe000a0ab1f4` | `0xfffffe000a041d14` | `45 → 45` | `1` | — |
| `0xfffffe000a0ab2a8` | `0xfffffe000a041dc8` | `22 → 22` | `1` | — |
| `0xfffffe000a0ab448` | `0xfffffe000a041f68` | `38 → 38` | `1` | `IODART`, `IODARTMapperNub` |
| `0xfffffe000a0ab4e0` | `0xfffffe000a042000` | `12 → 12` | `1` | — |
| `0xfffffe000a0ab52c` | `0xfffffe000a04204c` | `19 → 19` | `1` | `IODARTClient` |
| `0xfffffe000a0ab580` | `0xfffffe000a0420a0` | `14 → 14` | `1` | — |
| `0xfffffe000a0ab5b8` | `0xfffffe000a0420d8` | `14 → 14` | `1` | — |
| `0xfffffe000a0ab600` | `0xfffffe000a042120` | `15 → 15` | `1` | — |
| `0xfffffe000a0ab664` | `0xfffffe000a042184` | `19 → 19` | `1` | `IODARTClient` |
| `0xfffffe000a0ab6b0` | `0xfffffe000a0421d0` | `27 → 27` | `1` | — |
| `0xfffffe000a0ab730` | `0xfffffe000a042250` | `23 → 23` | `1` | — |
| `0xfffffe000a0ab78c` | `0xfffffe000a0422ac` | `23 → 23` | `1` | — |
| `0xfffffe000a0ab7f0` | `0xfffffe000a042310` | `33 → 33` | `1` | — |
| `0xfffffe000a0ab874` | `0xfffffe000a042394` | `77 → 77` | `1` | `destroyMapper` |
| `0xfffffe000a0ab9a8` | `0xfffffe000a0424c8` | `32 → 32` | `1` | — |
| `0xfffffe000a0aba28` | `0xfffffe000a042548` | `96 → 96` | `1` | `_mapClientBuffer`, `IODARTClient`, `(%s) %s::%s: descriptor map failed\n`, `/IODARTClient.cpp`, +1 more |
| `0xfffffe000a0abba8` | `0xfffffe000a0426c8` | `62 → 62` | `1` | — |
| … | … | … | … | _154 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 214)</i></summary>

##### `0xfffffe000a0aa460` → `0xfffffe000a040f80` (280 → 280 instrs)
```diff
  0xfffffe000a0aa50c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a0aa510: autibsppc 0xfffffe000a0aa464
+ 0xfffffe000a041030: autibsppc 0xfffffe000a040f84
  0xfffffe000a0aa558: ldp x26, x25, [sp], #0x50
- 0xfffffe000a0aa55c: autibsppc 0xfffffe000a0aa464
+ 0xfffffe000a04107c: autibsppc 0xfffffe000a040f84
  0xfffffe000a0aa590: ldp x26, x25, [sp], #0x50
- 0xfffffe000a0aa594: retabsppc 0xfffffe000a0aa464
+ 0xfffffe000a0410b4: retabsppc 0xfffffe000a040f84
  0xfffffe000a0aa67c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a0aa680: autibsppc 0xfffffe000a0aa464
+ 0xfffffe000a0411a0: autibsppc 0xfffffe000a040f84
  0xfffffe000a0aa750: ldp x26, x25, [sp], #0x50
- 0xfffffe000a0aa754: autibsppc 0xfffffe000a0aa464
+ 0xfffffe000a041274: autibsppc 0xfffffe000a040f84
  0xfffffe000a0aa7f8: ldp x26, x25, [sp], #0x50
- 0xfffffe000a0aa7fc: autibsppc 0xfffffe000a0aa464
+ 0xfffffe000a04131c: autibsppc 0xfffffe000a040f84
  0xfffffe000a0aa8ac: ldp x26, x25, [sp], #0x50
- 0xfffffe000a0aa8b0: autibsppc 0xfffffe000a0aa464
+ 0xfffffe000a0413d0: autibsppc 0xfffffe000a040f84
```
##### `0xfffffe000a0b5174` → `0xfffffe000a04bc94` (375 → 375 instrs — refs: 'callPlatformFunction', 'IODARTMapper', '(%s) %s::%s: passed object %p is not IODARTVMAllocator\n')
```diff
  0xfffffe000a0b53d8: add sp, sp, #0x90
- 0xfffffe000a0b53dc: autibsppc 0xfffffe000a0b5178
+ 0xfffffe000a04befc: autibsppc 0xfffffe000a04bc98
  0xfffffe000a0b5470: add sp, sp, #0x90
- 0xfffffe000a0b5474: autibsppc 0xfffffe000a0b5178
+ 0xfffffe000a04bf94: autibsppc 0xfffffe000a04bc98
  0xfffffe000a0b557c: add sp, sp, #0x90
- 0xfffffe000a0b5580: retabsppc 0xfffffe000a0b5178
+ 0xfffffe000a04c0a0: retabsppc 0xfffffe000a04bc98
  0xfffffe000a0b55c0: add sp, sp, #0x90
- 0xfffffe000a0b55c4: autibsppc 0xfffffe000a0b5178
+ 0xfffffe000a04c0e4: autibsppc 0xfffffe000a04bc98
```
##### `0xfffffe000a0ab300` → `0xfffffe000a041e20` (30 → 30 instrs)
```diff
  0xfffffe000a0ab338: ldp x22, x21, [sp], #0x30
- 0xfffffe000a0ab33c: retabsppc 0xfffffe000a0ab304
+ 0xfffffe000a041e5c: retabsppc 0xfffffe000a041e24
  0xfffffe000a0ab364: ldp x22, x21, [sp], #0x30
- 0xfffffe000a0ab368: autibsppc 0xfffffe000a0ab304
+ 0xfffffe000a041e88: autibsppc 0xfffffe000a041e24
```
##### `0xfffffe000a0b0330` → `0xfffffe000a046e50` (95 → 95 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0b037c: add sp, sp, #0x40
- 0xfffffe000a0b0380: retabsppc 0xfffffe000a0b0334
+ 0xfffffe000a046ea0: retabsppc 0xfffffe000a046e54
  0xfffffe000a0b0448: add sp, sp, #0x40
- 0xfffffe000a0b044c: autibsppc 0xfffffe000a0b0334
+ 0xfffffe000a046f6c: autibsppc 0xfffffe000a046e54
```
##### `0xfffffe000a0b08e4` → `0xfffffe000a047404` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0b0928: add sp, sp, #0x40
- 0xfffffe000a0b092c: autibsppc 0xfffffe000a0b08e8
+ 0xfffffe000a04744c: autibsppc 0xfffffe000a047408
  0xfffffe000a0b093c: add sp, sp, #0x40
- 0xfffffe000a0b0940: retabsppc 0xfffffe000a0b08e8
+ 0xfffffe000a047460: retabsppc 0xfffffe000a047408
```
##### `0xfffffe000a0b0968` → `0xfffffe000a047488` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0b09ac: add sp, sp, #0x40
- 0xfffffe000a0b09b0: autibsppc 0xfffffe000a0b096c
+ 0xfffffe000a0474d0: autibsppc 0xfffffe000a04748c
  0xfffffe000a0b09c0: add sp, sp, #0x40
- 0xfffffe000a0b09c4: retabsppc 0xfffffe000a0b096c
+ 0xfffffe000a0474e4: retabsppc 0xfffffe000a04748c
```
##### `0xfffffe000a0b0e74` → `0xfffffe000a047994` (78 → 78 instrs — refs: '_iomdCacheReclaimStop', 'IODARTMapper', '(%s) %s::%s: result=%d,_reclaimScheduled=%d\n')
```diff
  0xfffffe000a0b0f3c: add sp, sp, #0x50
- 0xfffffe000a0b0f40: retabsppc 0xfffffe000a0b0e78
+ 0xfffffe000a047a60: retabsppc 0xfffffe000a047998
  0xfffffe000a0b0f7c: add sp, sp, #0x50
- 0xfffffe000a0b0f80: autibsppc 0xfffffe000a0b0e78
+ 0xfffffe000a047aa0: autibsppc 0xfffffe000a047998
```
##### `0xfffffe000a0b3430` → `0xfffffe000a049f50` (112 → 112 instrs — refs: '_iovmFree', 'IODARTMapper', '(%s) %s::%s: free request at 0x%08x has different number of ')
```diff
  0xfffffe000a0b3508: add sp, sp, #0xa0
- 0xfffffe000a0b350c: autibsppc 0xfffffe000a0b3434
+ 0xfffffe000a04a02c: autibsppc 0xfffffe000a049f54
  0xfffffe000a0b35c4: add sp, sp, #0xa0
- 0xfffffe000a0b35c8: retabsppc 0xfffffe000a0b3434
+ 0xfffffe000a04a0e8: retabsppc 0xfffffe000a049f54
```
##### `0xfffffe000a0b9954` → `0xfffffe000a050474` (388 → 388 instrs — refs: 'retrieveVMLimits', 'externalMethod', 'IODARTMapperClient')
```diff
  0xfffffe000a0b9d70: add sp, sp, #0xa0
- 0xfffffe000a0b9d74: autibsppc 0xfffffe000a0b9958
+ 0xfffffe000a050894: autibsppc 0xfffffe000a050478
  0xfffffe000a0b9dbc: add sp, sp, #0xa0
- 0xfffffe000a0b9dc0: retabsppc 0xfffffe000a0b9958
+ 0xfffffe000a0508e0: retabsppc 0xfffffe000a050478
```
##### `0xfffffe000a0a82e0` → `0xfffffe000a03ee00` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a0a8324: ldp x29, x30, [sp], #0x10
- 0xfffffe000a0a8328: retabsppc 0xfffffe000a0a82e4
+ 0xfffffe000a03ee48: retabsppc 0xfffffe000a03ee04
```
##### `0xfffffe000a0a8334` → `0xfffffe000a03ee54` (17 → 17 instrs — refs: 'dead-mappings')
```diff
  0xfffffe000a0a8370: ldp x29, x30, [sp], #0x10
- 0xfffffe000a0a8374: retabsppc 0xfffffe000a0a8338
+ 0xfffffe000a03ee94: retabsppc 0xfffffe000a03ee58
```
##### `0xfffffe000a0a8390` → `0xfffffe000a03eeb0` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a0a83d4: ldp x29, x30, [sp], #0x10
- 0xfffffe000a0a83d8: retabsppc 0xfffffe000a0a8394
+ 0xfffffe000a03eef8: retabsppc 0xfffffe000a03eeb4
```
##### `0xfffffe000a0a8414` → `0xfffffe000a03ef34` (367 → 367 instrs — refs: 'dart-options', 'smmu-options', 'manual-availability')
```diff
  0xfffffe000a0a8924: add sp, sp, #0x60
- 0xfffffe000a0a8928: retabsppc 0xfffffe000a0a8418
+ 0xfffffe000a03f448: retabsppc 0xfffffe000a03ef38
```
##### `0xfffffe000a0a89d0` → `0xfffffe000a03f4f0` (31 → 31 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0a8a14: add sp, sp, #0x30
- 0xfffffe000a0a8a18: retabsppc 0xfffffe000a0a89d4
+ 0xfffffe000a03f538: retabsppc 0xfffffe000a03f4f4
```
##### `0xfffffe000a0a8a4c` → `0xfffffe000a03f56c` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0a8b78: add sp, sp, #0x50
- 0xfffffe000a0a8b7c: autibsppc 0xfffffe000a0a8a50
+ 0xfffffe000a03f69c: autibsppc 0xfffffe000a03f570
```
##### `0xfffffe000a0a8bb0` → `0xfffffe000a03f6d0` (45 → 45 instrs)
```diff
  0xfffffe000a0a8c5c: ldp x22, x21, [sp], #0x30
- 0xfffffe000a0a8c60: retabsppc 0xfffffe000a0a8bb4
+ 0xfffffe000a03f780: retabsppc 0xfffffe000a03f6d4
```
##### `0xfffffe000a0a8c64` → `0xfffffe000a03f784` (13 → 13 instrs)
```diff
  0xfffffe000a0a8c90: ldp x20, x19, [sp], #0x20
- 0xfffffe000a0a8c94: retabsppc 0xfffffe000a0a8c68
+ 0xfffffe000a03f7b4: retabsppc 0xfffffe000a03f788
```
##### `0xfffffe000a0a8cb4` → `0xfffffe000a03f7d4` (39 → 39 instrs)
```diff
  0xfffffe000a0a8d44: ldp x22, x21, [sp], #0x30
- 0xfffffe000a0a8d48: autibsppc 0xfffffe000a0a8cb4
+ 0xfffffe000a03f868: autibsppc 0xfffffe000a03f7d4
```
##### `0xfffffe000a0a8d50` → `0xfffffe000a03f870` (60 → 60 instrs)
```diff
  0xfffffe000a0a8e38: ldp x22, x21, [sp], #0x30
- 0xfffffe000a0a8e3c: retabsppc 0xfffffe000a0a8d54
+ 0xfffffe000a03f95c: retabsppc 0xfffffe000a03f874
```
##### `0xfffffe000a0a8e40` → `0xfffffe000a03f960` (39 → 39 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0a8eb0: add sp, sp, #0x40
- 0xfffffe000a0a8eb4: retabsppc 0xfffffe000a0a8e44
+ 0xfffffe000a03f9d4: retabsppc 0xfffffe000a03f964
```
##### `0xfffffe000a0a8f0c` → `0xfffffe000a03fa2c` (209 → 209 instrs — refs: 'pt-region-%d', '/IODART.cpp', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a0a91b4: add sp, sp, #0x110
- 0xfffffe000a0a91b8: retabsppc 0xfffffe000a0a8f10
+ 0xfffffe000a03fcd8: retabsppc 0xfffffe000a03fa30
```
##### `0xfffffe000a0a9250` → `0xfffffe000a03fd70` (83 → 83 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0a9364: add sp, sp, #0x30
- 0xfffffe000a0a9368: retabsppc 0xfffffe000a0a9254
+ 0xfffffe000a03fe88: retabsppc 0xfffffe000a03fd74
```
##### `0xfffffe000a0a939c` → `0xfffffe000a03febc` (77 → 77 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a0a9474: add sp, sp, #0x70
- 0xfffffe000a0a9478: retabsppc 0xfffffe000a0a93a0
+ 0xfffffe000a03ff98: retabsppc 0xfffffe000a03fec0
```
##### `0xfffffe000a0a94d0` → `0xfffffe000a03fff0` (109 → 109 instrs — refs: '%s(%d): L%u(%d) page table @ %p:\n', '  %016llx', '%s L%u(%d): %04X:')
```diff
  0xfffffe000a0a9598: add sp, sp, #0x1a0
- 0xfffffe000a0a959c: retabsppc 0xfffffe000a0a94d4
+ 0xfffffe000a0400bc: retabsppc 0xfffffe000a03fff4
```
##### `0xfffffe000a0a9684` → `0xfffffe000a0401a4` (50 → 50 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a0a96fc: add sp, sp, #0x30
- 0xfffffe000a0a9700: retabsppc 0xfffffe000a0a9688
+ 0xfffffe000a040220: retabsppc 0xfffffe000a0401a8
```
##### `0xfffffe000a0a974c` → `0xfffffe000a04026c` (648 → 648 instrs — refs: 'real-time', 'l%u-tt-%u', '/IODART.cpp')
```diff
  0xfffffe000a0aa0a0: add sp, sp, #0x130
- 0xfffffe000a0aa0a4: retabsppc 0xfffffe000a0a9750
+ 0xfffffe000a040bc4: retabsppc 0xfffffe000a040270
```
##### `0xfffffe000a0aa1b8` → `0xfffffe000a040cd8` (57 → 57 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a0aa24c: add sp, sp, #0x30
- 0xfffffe000a0aa250: retabsppc 0xfffffe000a0aa1bc
+ 0xfffffe000a040d70: retabsppc 0xfffffe000a040cdc
```
##### `0xfffffe000a0aa2e8` → `0xfffffe000a040e08` (43 → 43 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0aa368: add sp, sp, #0x40
- 0xfffffe000a0aa36c: retabsppc 0xfffffe000a0aa2ec
+ 0xfffffe000a040e8c: retabsppc 0xfffffe000a040e0c
```
##### `0xfffffe000a0aa3b8` → `0xfffffe000a040ed8` (42 → 42 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0aa428: add sp, sp, #0x40
- 0xfffffe000a0aa42c: autibsppc 0xfffffe000a0aa3bc
+ 0xfffffe000a040f4c: autibsppc 0xfffffe000a040edc
```
##### `0xfffffe000a0aa8c0` → `0xfffffe000a0413e0` (40 → 40 instrs)
```diff
  0xfffffe000a0aa958: ldp x24, x23, [sp], #0x40
- 0xfffffe000a0aa95c: retabsppc 0xfffffe000a0aa8c4
+ 0xfffffe000a04147c: retabsppc 0xfffffe000a0413e4
```
##### `0xfffffe000a0aa978` → `0xfffffe000a041498` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0aaab0: add sp, sp, #0x70
- 0xfffffe000a0aaab4: retabsppc 0xfffffe000a0aa97c
+ 0xfffffe000a0415d4: retabsppc 0xfffffe000a04149c
```
##### `0xfffffe000a0aaadc` → `0xfffffe000a0415fc` (171 → 171 instrs — refs: '_errorHandlerUnregister', 'IODART', '(%s) %s::%s: client_function=%p,%p clientObject=%p,%p client')
```diff
  0xfffffe000a0aad4c: add sp, sp, #0xd0
- 0xfffffe000a0aad50: retabsppc 0xfffffe000a0aaae0
+ 0xfffffe000a041870: retabsppc 0xfffffe000a041600
```
##### `0xfffffe000a0aadc4` → `0xfffffe000a0418e4` (13 → 13 instrs)
```diff
  0xfffffe000a0aadf0: add sp, sp, #0x20
- 0xfffffe000a0aadf4: retabsppc 0xfffffe000a0aadc8
+ 0xfffffe000a041914: retabsppc 0xfffffe000a0418e8
```
##### `0xfffffe000a0aadf8` → `0xfffffe000a041918` (19 → 19 instrs)
```diff
  0xfffffe000a0aae3c: ldp x20, x19, [sp], #0x20
- 0xfffffe000a0aae40: retabsppc 0xfffffe000a0aadfc
+ 0xfffffe000a041960: retabsppc 0xfffffe000a04191c
```
##### `0xfffffe000a0aaecc` → `0xfffffe000a0419ec` (19 → 19 instrs — refs: 'IODARTMapperNub')
```diff
  0xfffffe000a0aaf10: ldp x29, x30, [sp], #0x10
- 0xfffffe000a0aaf14: retabsppc 0xfffffe000a0aaed0
+ 0xfffffe000a041a34: retabsppc 0xfffffe000a0419f0
```
##### `0xfffffe000a0aaf20` → `0xfffffe000a041a40` (14 → 14 instrs)
```diff
  0xfffffe000a0aaf50: ldp x29, x30, [sp], #0x10
- 0xfffffe000a0aaf54: retabsppc 0xfffffe000a0aaf24
+ 0xfffffe000a041a74: retabsppc 0xfffffe000a041a44
```
##### `0xfffffe000a0aaf58` → `0xfffffe000a041a78` (14 → 14 instrs)
```diff
  0xfffffe000a0aaf88: ldp x29, x30, [sp], #0x10
- 0xfffffe000a0aaf8c: retabsppc 0xfffffe000a0aaf5c
+ 0xfffffe000a041aac: retabsppc 0xfffffe000a041a7c
```
##### `0xfffffe000a0aafa0` → `0xfffffe000a041ac0` (15 → 15 instrs)
```diff
  0xfffffe000a0aafd0: ldp x20, x19, [sp], #0x20
- 0xfffffe000a0aafd4: autibsppc 0xfffffe000a0aafa4
+ 0xfffffe000a041af4: autibsppc 0xfffffe000a041ac4
```
##### `0xfffffe000a0ab004` → `0xfffffe000a041b24` (19 → 19 instrs — refs: 'IODARTMapperNub')
```diff
  0xfffffe000a0ab048: ldp x29, x30, [sp], #0x10
- 0xfffffe000a0ab04c: retabsppc 0xfffffe000a0ab008
+ 0xfffffe000a041b6c: retabsppc 0xfffffe000a041b28
```
##### `0xfffffe000a0ab050` → `0xfffffe000a041b70` (27 → 27 instrs)
```diff
  0xfffffe000a0ab0b4: ldp x20, x19, [sp], #0x20
- 0xfffffe000a0ab0b8: retabsppc 0xfffffe000a0ab054
+ 0xfffffe000a041bd8: retabsppc 0xfffffe000a041b74
```
</details>
