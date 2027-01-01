# DART High-Level Diff: 27.2 beta 3 (24B5099f) → 27.2 beta 4 (24B5110a)

## Kext Overview

| Kext | Status | Functions (Old → New) | Changed / Added / Removed | Strings (+/-) |
| :--- | :--- | :---: | :---: | :---: |
| `com.apple.driver.AppleT8110DART` | `changed` | `171 → 171` | `81 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.AudioSharedDARTMapperProxy` | `changed` | `158 → 158` | `59 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.IODARTFamily` | `changed` | `398 → 398` | `214 / +0 / -0` | `+0 / -0` |

## `com.apple.driver.AppleT8110DART` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe00077a7e90` → `0xfffffe00077a8300`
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
| `0xfffffe000979cf68` | `0xfffffe00097a3018` | `71 → 71` | `2` | — |
| `0xfffffe000979e6a0` | `0xfffffe00097a4750` | `69 → 69` | `2` | — |
| `0xfffffe000979f8c8` | `0xfffffe00097a5978` | `19 → 19` | `2` | — |
| `0xfffffe00097a0a7c` | `0xfffffe00097a6b2c` | `416 → 416` | `2` | `SMMU`, `DART`, ` after shutdown`, `_fatalException`, +28 more |
| `0xfffffe00097a3090` | `0xfffffe00097a9140` | `44 → 44` | `2` | — |
| `0xfffffe0009798ab0` | `0xfffffe000979eb60` | `19 → 19` | `1` | `AppleT8110DART` |
| `0xfffffe0009798b04` | `0xfffffe000979ebb4` | `14 → 14` | `1` | — |
| `0xfffffe0009798b3c` | `0xfffffe000979ebec` | `14 → 14` | `1` | — |
| `0xfffffe0009798b84` | `0xfffffe000979ec34` | `15 → 15` | `1` | — |
| `0xfffffe0009798be8` | `0xfffffe000979ec98` | `19 → 19` | `1` | `AppleT8110DART` |
| `0xfffffe0009798c34` | `0xfffffe000979ece4` | `27 → 27` | `1` | — |
| `0xfffffe0009798cb4` | `0xfffffe000979ed64` | `23 → 23` | `1` | — |
| `0xfffffe0009798d10` | `0xfffffe000979edc0` | `23 → 23` | `1` | — |
| `0xfffffe0009798d6c` | `0xfffffe000979ee1c` | `638 → 638` | `1` | `start`, `AppleT8110DART`, `(%s) %s::%s: Full state capture log option ignored -- requires l…`, `dart-id`, +8 more |
| `0xfffffe0009799764` | `0xfffffe000979f814` | `1034 → 1034` | `1` | `sids`, `bypass`, `bypass-address`, `pio-granularity`, +53 more |
| `0xfffffe000979a78c` | `0xfffffe00097a083c` | `1446 → 1446` | `1` | `protection-granularity`, `vm-size`, `vm-base`, `vm-alignment`, +23 more |
| `0xfffffe000979be24` | `0xfffffe00097a1ed4` | `152 → 152` | `1` | `dart-tunables-instance-%d`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000979c0f8` | `0xfffffe00097a21a8` | `95 → 95` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000979c274` | `0xfffffe00097a2324` | `599 → 599` | `1` | `dual-vc-llt-workaround-%d`, `filter-data-instance-%d`, `dapf-instance-%d`, `allow-dram-apf-slices-%d`, +7 more |
| `0xfffffe000979cbd0` | `0xfffffe00097a2c80` | `128 → 128` | `1` | `clock-protection-slice-index`, `dart-ungang-shared-ps`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000979cdd0` | `0xfffffe00097a2e80` | `72 → 72` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000979cf04` | `0xfffffe00097a2fb4` | `25 → 25` | `1` | — |
| `0xfffffe000979d084` | `0xfffffe00097a3134` | `255 → 255` | `1` | `_prepareForPowerDown`, `AppleT8110DART`, `(%s) %s::%s: TLIMITs clamped. Client reset required!\n`, `/AppleT8110DART.h`, +4 more |
| `0xfffffe000979d480` | `0xfffffe00097a3530` | `28 → 28` | `1` | — |
| `0xfffffe000979d4f0` | `0xfffffe00097a35a0` | `53 → 53` | `1` | — |
| `0xfffffe000979d5c4` | `0xfffffe00097a3674` | `85 → 85` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000979d95c` | `0xfffffe00097a3a0c` | `74 → 74` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000979da84` | `0xfffffe00097a3b34` | `168 → 168` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000979dd24` | `0xfffffe00097a3dd4` | `90 → 90` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000979de8c` | `0xfffffe00097a3f3c` | `109 → 109` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `"%s: failed to create dynamic SID %u for mapper %p: 0x%x" @%s:%d` |
| `0xfffffe000979e040` | `0xfffffe00097a40f0` | `140 → 140` | `1` | `AppleT8110DART.cpp`, `"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffe000979e270` | `0xfffffe00097a4320` | `43 → 43` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `"%s: Unsupported DART version %x" @%s:%d` |
| `0xfffffe000979e330` | `0xfffffe00097a43e0` | `35 → 35` | `1` | — |
| `0xfffffe000979e3bc` | `0xfffffe00097a446c` | `31 → 31` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000979e438` | `0xfffffe00097a44e8` | `154 → 154` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000979e7b4` | `0xfffffe00097a4864` | `40 → 40` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000979e854` | `0xfffffe00097a4904` | `144 → 144` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000979eaf8` | `0xfffffe00097a4ba8` | `177 → 177` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000979edbc` | `0xfffffe00097a4e6c` | `189 → 189` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `(%s) %s:%u: VERIFY failed`, +2 more |
| `0xfffffe000979f0b0` | `0xfffffe00097a5160` | `110 → 110` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000979f268` | `0xfffffe00097a5318` | `65 → 65` | `1` | — |
| `0xfffffe000979f388` | `0xfffffe00097a5438` | `75 → 75` | `1` | `%s-%d`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000979f4b4` | `0xfffffe00097a5564` | `261 → 261` | `1` | `_interruptAction`, `AppleT8110DART`, `(%s) %s::%s: DART interrupt while dirty shutdown is in progress\…`, `(%s) %s::%s: Spurious DART/SMMU interrupt: interrupt index %d\n`, +2 more |
| `0xfffffe000979f914` | `0xfffffe00097a59c4` | `64 → 64` | `1` | — |
| `0xfffffe000979fa14` | `0xfffffe00097a5ac4` | `125 → 125` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000979fc08` | `0xfffffe00097a5cb8` | `216 → 216` | `1` | `AppleT8110DART.cpp`, `"%s (%p): Segment table changed: md %p page %#x segmentRefs[%#ll…`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffe000979ff70` | `0xfffffe00097a6020` | `81 → 81` | `1` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097a00b4` | `0xfffffe00097a6164` | `290 → 290` | `1` | `SMMU`, `DART`, ` after shutdown`, `_fatalExceptionPreGen2_2`, +26 more |
| `0xfffffe00097a053c` | `0xfffffe00097a65ec` | `336 → 336` | `1` | `write`, `read`, ` after shutdown`, ` when unavailable`, +15 more |
| `0xfffffe00097a10fc` | `0xfffffe00097a71ac` | `250 → 250` | `1` | `read`, `write`, ` after shutdown`, ` when unavailable`, +11 more |
| `0xfffffe00097a15e0` | `0xfffffe00097a7690` | `498 → 498` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `unknown`, +1 more |
| `0xfffffe00097a1da8` | `0xfffffe00097a7e58` | `10 → 10` | `1` | — |
| `0xfffffe00097a1dd0` | `0xfffffe00097a7e80` | `139 → 139` | `1` | — |
| `0xfffffe00097a1ffc` | `0xfffffe00097a80ac` | `224 → 224` | `1` | — |
| `0xfffffe00097a237c` | `0xfffffe00097a842c` | `54 → 54` | `1` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097a2454` | `0xfffffe00097a8504` | `54 → 54` | `1` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097a252c` | `0xfffffe00097a85dc` | `339 → 339` | `1` | `AppleT8110DART.cpp`, `no `, `"%s (%p): Secondary exception DART instance %u %sSID %d" @%s:%d`, `_secondaryException`, +9 more |
| `0xfffffe00097a2a78` | `0xfffffe00097a8b28` | `117 → 117` | `1` | `_interruptHandlerPreGen2_2`, `AppleT8110DART`, `(%s) %s::%s: DART interrupt while disabled by the client\n` |
| `0xfffffe00097a2c4c` | `0xfffffe00097a8cfc` | `176 → 176` | `1` | `_handleInterrupt`, `AppleT8110DART`, `(%s) %s::%s: DART interrupt while disabled by the client\n` |
| `0xfffffe00097a2f18` | `0xfffffe00097a8fc8` | `47 → 47` | `1` | — |
| … | … | … | … | _21 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 81)</i></summary>

##### `0xfffffe000979cf68` → `0xfffffe00097a3018` (71 → 71 instrs)
```diff
  0xfffffe000979cfb4: ldp x22, x21, [sp], #0x30
- 0xfffffe000979cfb8: autibsppc 0xfffffe000979cf6c
+ 0xfffffe00097a3068: autibsppc 0xfffffe00097a301c
  0xfffffe000979d074: ldp x22, x21, [sp], #0x30
- 0xfffffe000979d078: retabsppc 0xfffffe000979cf6c
+ 0xfffffe00097a3128: retabsppc 0xfffffe00097a301c
```
##### `0xfffffe000979e6a0` → `0xfffffe00097a4750` (69 → 69 instrs)
```diff
  0xfffffe000979e734: ldp x22, x21, [sp], #0x30
- 0xfffffe000979e738: retabsppc 0xfffffe000979e6a4
+ 0xfffffe00097a47e8: retabsppc 0xfffffe00097a4754
  0xfffffe000979e7a0: ldp x22, x21, [sp], #0x30
- 0xfffffe000979e7a4: autibsppc 0xfffffe000979e6a4
+ 0xfffffe00097a4854: autibsppc 0xfffffe00097a4754
```
##### `0xfffffe000979f8c8` → `0xfffffe00097a5978` (19 → 19 instrs)
```diff
  0xfffffe000979f8f4: ldp x20, x19, [sp], #0x20
- 0xfffffe000979f8f8: autibsppc 0xfffffe000979f8cc
+ 0xfffffe00097a59a8: autibsppc 0xfffffe00097a597c
  0xfffffe000979f908: ldp x20, x19, [sp], #0x20
- 0xfffffe000979f90c: autibsppc 0xfffffe000979f8cc
+ 0xfffffe00097a59bc: autibsppc 0xfffffe00097a597c
```
##### `0xfffffe00097a0a7c` → `0xfffffe00097a6b2c` (416 → 416 instrs — refs: 'SMMU', 'DART', ' after shutdown')
```diff
  0xfffffe00097a0d9c: add sp, sp, #0xc0
- 0xfffffe00097a0da0: retabsppc 0xfffffe00097a0a80
+ 0xfffffe00097a6e50: retabsppc 0xfffffe00097a6b30
  0xfffffe00097a0dd4: ldrsw x16, [x17, x16, lsl #2]
- 0xfffffe00097a0dd8: adr x17, 0xfffffe00097a0dd8
+ 0xfffffe00097a6e88: adr x17, 0xfffffe00097a6e88
```
##### `0xfffffe00097a3090` → `0xfffffe00097a9140` (44 → 44 instrs)
```diff
  0xfffffe00097a3124: ldp x20, x19, [sp], #0x20
- 0xfffffe00097a3128: retabsppc 0xfffffe00097a3094
+ 0xfffffe00097a91d8: retabsppc 0xfffffe00097a9144
  0xfffffe00097a3134: ldp x20, x19, [sp], #0x20
- 0xfffffe00097a3138: autibsppc 0xfffffe00097a3094
+ 0xfffffe00097a91e8: autibsppc 0xfffffe00097a9144
```
##### `0xfffffe0009798ab0` → `0xfffffe000979eb60` (19 → 19 instrs — refs: 'AppleT8110DART')
```diff
  0xfffffe0009798af4: ldp x29, x30, [sp], #0x10
- 0xfffffe0009798af8: retabsppc 0xfffffe0009798ab4
+ 0xfffffe000979eba8: retabsppc 0xfffffe000979eb64
```
##### `0xfffffe0009798b04` → `0xfffffe000979ebb4` (14 → 14 instrs)
```diff
  0xfffffe0009798b34: ldp x29, x30, [sp], #0x10
- 0xfffffe0009798b38: retabsppc 0xfffffe0009798b08
+ 0xfffffe000979ebe8: retabsppc 0xfffffe000979ebb8
```
##### `0xfffffe0009798b3c` → `0xfffffe000979ebec` (14 → 14 instrs)
```diff
  0xfffffe0009798b6c: ldp x29, x30, [sp], #0x10
- 0xfffffe0009798b70: retabsppc 0xfffffe0009798b40
+ 0xfffffe000979ec20: retabsppc 0xfffffe000979ebf0
```
##### `0xfffffe0009798b84` → `0xfffffe000979ec34` (15 → 15 instrs)
```diff
  0xfffffe0009798bb4: ldp x20, x19, [sp], #0x20
- 0xfffffe0009798bb8: autibsppc 0xfffffe0009798b88
+ 0xfffffe000979ec68: autibsppc 0xfffffe000979ec38
```
##### `0xfffffe0009798be8` → `0xfffffe000979ec98` (19 → 19 instrs — refs: 'AppleT8110DART')
```diff
  0xfffffe0009798c2c: ldp x29, x30, [sp], #0x10
- 0xfffffe0009798c30: retabsppc 0xfffffe0009798bec
+ 0xfffffe000979ece0: retabsppc 0xfffffe000979ec9c
```
##### `0xfffffe0009798c34` → `0xfffffe000979ece4` (27 → 27 instrs)
```diff
  0xfffffe0009798c98: ldp x20, x19, [sp], #0x20
- 0xfffffe0009798c9c: retabsppc 0xfffffe0009798c38
+ 0xfffffe000979ed4c: retabsppc 0xfffffe000979ece8
```
##### `0xfffffe0009798cb4` → `0xfffffe000979ed64` (23 → 23 instrs)
```diff
  0xfffffe0009798d08: ldp x20, x19, [sp], #0x20
- 0xfffffe0009798d0c: retabsppc 0xfffffe0009798cb8
+ 0xfffffe000979edbc: retabsppc 0xfffffe000979ed68
```
##### `0xfffffe0009798d10` → `0xfffffe000979edc0` (23 → 23 instrs)
```diff
  0xfffffe0009798d64: ldp x20, x19, [sp], #0x20
- 0xfffffe0009798d68: retabsppc 0xfffffe0009798d14
+ 0xfffffe000979ee18: retabsppc 0xfffffe000979edc4
```
##### `0xfffffe0009798d6c` → `0xfffffe000979ee1c` (638 → 638 instrs — refs: 'start', 'AppleT8110DART', '(%s) %s::%s: Full state capture log option ignored -- requir')
```diff
  0xfffffe000979967c: ldp x28, x27, [sp], #0x60
- 0xfffffe0009799680: retabsppc 0xfffffe0009798d70
+ 0xfffffe000979f730: retabsppc 0xfffffe000979ee20
```
##### `0xfffffe0009799764` → `0xfffffe000979f814` (1034 → 1034 instrs — refs: 'sids', 'bypass', 'bypass-address')
```diff
  0xfffffe000979a664: add sp, sp, #0x60
- 0xfffffe000979a668: retabsppc 0xfffffe0009799768
+ 0xfffffe00097a0718: retabsppc 0xfffffe000979f818
```
##### `0xfffffe000979a78c` → `0xfffffe00097a083c` (1446 → 1446 instrs — refs: 'protection-granularity', 'vm-size', 'vm-base')
```diff
  0xfffffe000979badc: add sp, sp, #0x150
- 0xfffffe000979bae0: retabsppc 0xfffffe000979a790
+ 0xfffffe00097a1b90: retabsppc 0xfffffe00097a0840
```
##### `0xfffffe000979be24` → `0xfffffe00097a1ed4` (152 → 152 instrs — refs: 'dart-tunables-instance-%d', '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000979c03c: add sp, sp, #0x90
- 0xfffffe000979c040: retabsppc 0xfffffe000979be28
+ 0xfffffe00097a20f0: retabsppc 0xfffffe00097a1ed8
```
##### `0xfffffe000979c0f8` → `0xfffffe00097a21a8` (95 → 95 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000979c230: add sp, sp, #0x60
- 0xfffffe000979c234: retabsppc 0xfffffe000979c0fc
+ 0xfffffe00097a22e4: retabsppc 0xfffffe00097a21ac
```
##### `0xfffffe000979c274` → `0xfffffe00097a2324` (599 → 599 instrs — refs: 'dual-vc-llt-workaround-%d', 'filter-data-instance-%d', 'dapf-instance-%d')
```diff
  0xfffffe000979ca3c: ldp x28, x27, [sp], #0x60
- 0xfffffe000979ca40: retabsppc 0xfffffe000979c278
+ 0xfffffe00097a2af0: retabsppc 0xfffffe00097a2328
```
##### `0xfffffe000979cbd0` → `0xfffffe00097a2c80` (128 → 128 instrs — refs: 'clock-protection-slice-index', 'dart-ungang-shared-ps', '/AppleT8110DART.cpp')
```diff
  0xfffffe000979cd90: add sp, sp, #0x50
- 0xfffffe000979cd94: retabsppc 0xfffffe000979cbd4
+ 0xfffffe00097a2e44: retabsppc 0xfffffe00097a2c84
```
##### `0xfffffe000979cdd0` → `0xfffffe00097a2e80` (72 → 72 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000979ceac: add sp, sp, #0x50
- 0xfffffe000979ceb0: retabsppc 0xfffffe000979cdd4
+ 0xfffffe00097a2f60: retabsppc 0xfffffe00097a2e84
```
##### `0xfffffe000979cf04` → `0xfffffe00097a2fb4` (25 → 25 instrs)
```diff
  0xfffffe000979cf5c: ldp x22, x21, [sp], #0x30
- 0xfffffe000979cf60: autibsppc 0xfffffe000979cf04
+ 0xfffffe00097a3010: autibsppc 0xfffffe00097a2fb4
```
##### `0xfffffe000979d084` → `0xfffffe00097a3134` (255 → 255 instrs — refs: '_prepareForPowerDown', 'AppleT8110DART', '(%s) %s::%s: TLIMITs clamped. Client reset required!\n')
```diff
  0xfffffe000979d3c8: add sp, sp, #0xb0
- 0xfffffe000979d3cc: retabsppc 0xfffffe000979d088
+ 0xfffffe00097a347c: retabsppc 0xfffffe00097a3138
```
##### `0xfffffe000979d480` → `0xfffffe00097a3530` (28 → 28 instrs)
```diff
  0xfffffe000979d4e8: ldp x22, x21, [sp], #0x30
- 0xfffffe000979d4ec: retabsppc 0xfffffe000979d484
+ 0xfffffe00097a359c: retabsppc 0xfffffe00097a3534
```
##### `0xfffffe000979d4f0` → `0xfffffe00097a35a0` (53 → 53 instrs)
```diff
  0xfffffe000979d5bc: ldp x20, x19, [sp], #0x20
- 0xfffffe000979d5c0: retabsppc 0xfffffe000979d4f4
+ 0xfffffe00097a3670: retabsppc 0xfffffe00097a35a4
```
##### `0xfffffe000979d5c4` → `0xfffffe00097a3674` (85 → 85 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000979d6e0: add sp, sp, #0x50
- 0xfffffe000979d6e4: retabsppc 0xfffffe000979d5c8
+ 0xfffffe00097a3794: retabsppc 0xfffffe00097a3678
```
##### `0xfffffe000979d95c` → `0xfffffe00097a3a0c` (74 → 74 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000979da34: add sp, sp, #0x60
- 0xfffffe000979da38: retabsppc 0xfffffe000979d960
+ 0xfffffe00097a3ae8: retabsppc 0xfffffe00097a3a10
```
##### `0xfffffe000979da84` → `0xfffffe00097a3b34` (168 → 168 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000979dce0: add sp, sp, #0x60
- 0xfffffe000979dce4: retabsppc 0xfffffe000979da88
+ 0xfffffe00097a3d94: retabsppc 0xfffffe00097a3b38
```
##### `0xfffffe000979dd24` → `0xfffffe00097a3dd4` (90 → 90 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000979de54: add sp, sp, #0x50
- 0xfffffe000979de58: retabsppc 0xfffffe000979dd28
+ 0xfffffe00097a3f08: retabsppc 0xfffffe00097a3dd8
```
##### `0xfffffe000979de8c` → `0xfffffe00097a3f3c` (109 → 109 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffe000979dfc8: add sp, sp, #0x60
- 0xfffffe000979dfcc: retabsppc 0xfffffe000979de90
+ 0xfffffe00097a407c: retabsppc 0xfffffe00097a3f40
```
##### `0xfffffe000979e040` → `0xfffffe00097a40f0` (140 → 140 instrs — refs: 'AppleT8110DART.cpp', '"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d', '/AppleT8110DART.cpp')
```diff
  0xfffffe000979e210: add sp, sp, #0x60
- 0xfffffe000979e214: retabsppc 0xfffffe000979e044
+ 0xfffffe00097a42c4: retabsppc 0xfffffe00097a40f4
```
##### `0xfffffe000979e270` → `0xfffffe00097a4320` (43 → 43 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffe000979e2cc: add sp, sp, #0x30
- 0xfffffe000979e2d0: retabsppc 0xfffffe000979e274
+ 0xfffffe00097a4380: retabsppc 0xfffffe00097a4324
```
##### `0xfffffe000979e330` → `0xfffffe00097a43e0` (35 → 35 instrs)
```diff
  0xfffffe000979e3b4: ldp x20, x19, [sp], #0x20
- 0xfffffe000979e3b8: retabsppc 0xfffffe000979e334
+ 0xfffffe00097a4468: retabsppc 0xfffffe00097a43e4
```
##### `0xfffffe000979e3bc` → `0xfffffe00097a446c` (31 → 31 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000979e40c: add sp, sp, #0x40
- 0xfffffe000979e410: retabsppc 0xfffffe000979e3c0
+ 0xfffffe00097a44c0: retabsppc 0xfffffe00097a4470
```
##### `0xfffffe000979e438` → `0xfffffe00097a44e8` (154 → 154 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000979e668: add sp, sp, #0x50
- 0xfffffe000979e66c: retabsppc 0xfffffe000979e43c
+ 0xfffffe00097a471c: retabsppc 0xfffffe00097a44ec
```
##### `0xfffffe000979e7b4` → `0xfffffe00097a4864` (40 → 40 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000979e81c: add sp, sp, #0x40
- 0xfffffe000979e820: autibsppc 0xfffffe000979e7b8
+ 0xfffffe00097a48d0: autibsppc 0xfffffe00097a4868
```
##### `0xfffffe000979e854` → `0xfffffe00097a4904` (144 → 144 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000979ea10: add sp, sp, #0x90
- 0xfffffe000979ea14: retabsppc 0xfffffe000979e858
+ 0xfffffe00097a4ac4: retabsppc 0xfffffe00097a4908
```
##### `0xfffffe000979eaf8` → `0xfffffe00097a4ba8` (177 → 177 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000979ed14: add sp, sp, #0xa0
- 0xfffffe000979ed18: retabsppc 0xfffffe000979eafc
+ 0xfffffe00097a4dc8: retabsppc 0xfffffe00097a4bac
```
##### `0xfffffe000979edbc` → `0xfffffe00097a4e6c` (189 → 189 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffe000979efb0: add sp, sp, #0xd0
- 0xfffffe000979efb4: retabsppc 0xfffffe000979edc0
+ 0xfffffe00097a5064: retabsppc 0xfffffe00097a4e70
```
##### `0xfffffe000979f0b0` → `0xfffffe00097a5160` (110 → 110 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000979f1f0: add sp, sp, #0x60
- 0xfffffe000979f1f4: retabsppc 0xfffffe000979f0b4
+ 0xfffffe00097a52a4: retabsppc 0xfffffe00097a5164
```
</details>

## `com.apple.driver.AudioSharedDARTMapperProxy` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe0007dad130` → `0xfffffe0007dad6c0`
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
| `0xfffffe000a99e0f0` | `0xfffffe000a9a4420` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a99e144` | `0xfffffe000a9a4474` | `15 → 15` | `1` | — |
| `0xfffffe000a99e180` | `0xfffffe000a9a44b0` | `15 → 15` | `1` | — |
| `0xfffffe000a99e1bc` | `0xfffffe000a9a44ec` | `38 → 38` | `1` | — |
| `0xfffffe000a99e254` | `0xfffffe000a9a4584` | `38 → 38` | `1` | — |
| `0xfffffe000a99e2ec` | `0xfffffe000a9a461c` | `15 → 15` | `1` | — |
| `0xfffffe000a99e350` | `0xfffffe000a9a4680` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a99e39c` | `0xfffffe000a9a46cc` | `28 → 28` | `1` | — |
| `0xfffffe000a99e420` | `0xfffffe000a9a4750` | `24 → 24` | `1` | — |
| `0xfffffe000a99e480` | `0xfffffe000a9a47b0` | `24 → 24` | `1` | — |
| `0xfffffe000a99e4e0` | `0xfffffe000a9a4810` | `156 → 156` | `1` | — |
| `0xfffffe000a99e750` | `0xfffffe000a9a4a80` | `56 → 56` | `1` | — |
| `0xfffffe000a99e830` | `0xfffffe000a9a4b60` | `106 → 106` | `1` | — |
| `0xfffffe000a99e9d8` | `0xfffffe000a9a4d08` | `21 → 21` | `1` | — |
| `0xfffffe000a99ea50` | `0xfffffe000a9a4d80` | `21 → 21` | `1` | — |
| `0xfffffe000a99eaa4` | `0xfffffe000a9a4dd4` | `18 → 18` | `1` | — |
| `0xfffffe000a99eaec` | `0xfffffe000a9a4e1c` | `15 → 15` | `1` | — |
| `0xfffffe000a99eb30` | `0xfffffe000a9a4e60` | `21 → 21` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a99eb94` | `0xfffffe000a9a4ec4` | `7 → 7` | `1` | `/Library/Caches/com.apple.xbs/9DD2EDF3-46B9-4C98-9D11-A0FF7DA020…`, `/Library/Caches/com.apple.xbs/58AF0CA6-0167-4385-9E06-3D71E2FB31…` |
| `0xfffffe000a99ebe0` | `0xfffffe000a9a4f10` | `51 → 51` | `1` | — |
| `0xfffffe000a99ecac` | `0xfffffe000a9a4fdc` | `65 → 65` | `1` | — |
| `0xfffffe000a99f19c` | `0xfffffe000a9a54cc` | `230 → 230` | `1` | — |
| `0xfffffe000a99f8a8` | `0xfffffe000a9a5bd8` | `210 → 210` | `1` | — |
| `0xfffffe000a99fbf0` | `0xfffffe000a9a5f20` | `210 → 210` | `1` | — |
| `0xfffffe000a99ff38` | `0xfffffe000a9a6268` | `22 → 22` | `1` | — |
| `0xfffffe000a99ff90` | `0xfffffe000a9a62c0` | `29 → 29` | `1` | — |
| `0xfffffe000a9a0020` | `0xfffffe000a9a6350` | `11 → 11` | `1` | — |
| `0xfffffe000a9a004c` | `0xfffffe000a9a637c` | `47 → 47` | `1` | — |
| `0xfffffe000a9a0108` | `0xfffffe000a9a6438` | `407 → 407` | `1` | — |
| `0xfffffe000a9a0764` | `0xfffffe000a9a6a94` | `174 → 174` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9a0a1c` | `0xfffffe000a9a6d4c` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9a0cac` | `0xfffffe000a9a6fdc` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9a0f48` | `0xfffffe000a9a7278` | `139 → 139` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9a1174` | `0xfffffe000a9a74a4` | `152 → 152` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a9a14e0` | `0xfffffe000a9a7810` | `151 → 151` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9a173c` | `0xfffffe000a9a7a6c` | `170 → 170` | `1` | — |
| `0xfffffe000a9a19f0` | `0xfffffe000a9a7d20` | `95 → 95` | `1` | — |
| `0xfffffe000a9a1b6c` | `0xfffffe000a9a7e9c` | `115 → 115` | `1` | — |
| `0xfffffe000a9a1d44` | `0xfffffe000a9a8074` | `93 → 93` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9a1eb8` | `0xfffffe000a9a81e8` | `102 → 102` | `1` | — |
| `0xfffffe000a9a2050` | `0xfffffe000a9a8380` | `57 → 57` | `1` | — |
| `0xfffffe000a9a2134` | `0xfffffe000a9a8464` | `285 → 285` | `1` | — |
| `0xfffffe000a9a25a8` | `0xfffffe000a9a88d8` | `145 → 145` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9a27ec` | `0xfffffe000a9a8b1c` | `90 → 90` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a9a2960` | `0xfffffe000a9a8c90` | `142 → 142` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9a2b98` | `0xfffffe000a9a8ec8` | `89 → 89` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a9a2d08` | `0xfffffe000a9a9038` | `64 → 64` | `1` | — |
| `0xfffffe000a9a2e08` | `0xfffffe000a9a9138` | `89 → 89` | `1` | — |
| `0xfffffe000a9a2f6c` | `0xfffffe000a9a929c` | `102 → 102` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9a3104` | `0xfffffe000a9a9434` | `101 → 101` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a9a3298` | `0xfffffe000a9a95c8` | `81 → 81` | `1` | — |
| `0xfffffe000a9a34c8` | `0xfffffe000a9a97f8` | `26 → 26` | `1` | `started` |
| `0xfffffe000a9a3530` | `0xfffffe000a9a9860` | `24 → 24` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a9a3590` | `0xfffffe000a9a98c0` | `25 → 25` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a9a35f4` | `0xfffffe000a9a9924` | `26 → 26` | `1` | `!((mExclaveCommsEndpoint) == nullptr)` |
| `0xfffffe000a9a365c` | `0xfffffe000a9a998c` | `26 → 26` | `1` | `!((mWorkLoop) == nullptr)` |
| `0xfffffe000a9a36c4` | `0xfffffe000a9a99f4` | `26 → 26` | `1` | `!((provider) == nullptr)` |
| `0xfffffe000a9a372c` | `0xfffffe000a9a9a5c` | `26 → 26` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a9a3794` | `0xfffffe000a9a9ac4` | `26 → 26` | `1` | `ret = ret == 0 ` |

<details>
<summary><i>View normalized instruction diffs (top 40 of 59)</i></summary>

##### `0xfffffe000a99e0f0` → `0xfffffe000a9a4420` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a99e134: ldp x29, x30, [sp], #0x10
- 0xfffffe000a99e138: retabsppc 0xfffffe000a99e0f4
+ 0xfffffe000a9a4468: retabsppc 0xfffffe000a9a4424
```
##### `0xfffffe000a99e144` → `0xfffffe000a9a4474` (15 → 15 instrs)
```diff
  0xfffffe000a99e178: ldp x29, x30, [sp], #0x10
- 0xfffffe000a99e17c: retabsppc 0xfffffe000a99e148
+ 0xfffffe000a9a44ac: retabsppc 0xfffffe000a9a4478
```
##### `0xfffffe000a99e180` → `0xfffffe000a9a44b0` (15 → 15 instrs)
```diff
  0xfffffe000a99e1b4: ldp x29, x30, [sp], #0x10
- 0xfffffe000a99e1b8: retabsppc 0xfffffe000a99e184
+ 0xfffffe000a9a44e8: retabsppc 0xfffffe000a9a44b4
```
##### `0xfffffe000a99e1bc` → `0xfffffe000a9a44ec` (38 → 38 instrs)
```diff
  0xfffffe000a99e248: ldp x20, x19, [sp], #0x20
- 0xfffffe000a99e24c: autibsppc 0xfffffe000a99e1c0
+ 0xfffffe000a9a457c: autibsppc 0xfffffe000a9a44f0
```
##### `0xfffffe000a99e254` → `0xfffffe000a9a4584` (38 → 38 instrs)
```diff
  0xfffffe000a99e2e0: ldp x20, x19, [sp], #0x20
- 0xfffffe000a99e2e4: autibsppc 0xfffffe000a99e258
+ 0xfffffe000a9a4614: autibsppc 0xfffffe000a9a4588
```
##### `0xfffffe000a99e2ec` → `0xfffffe000a9a461c` (15 → 15 instrs)
```diff
  0xfffffe000a99e31c: ldp x20, x19, [sp], #0x20
- 0xfffffe000a99e320: autibsppc 0xfffffe000a99e2f0
+ 0xfffffe000a9a4650: autibsppc 0xfffffe000a9a4620
```
##### `0xfffffe000a99e350` → `0xfffffe000a9a4680` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a99e394: ldp x29, x30, [sp], #0x10
- 0xfffffe000a99e398: retabsppc 0xfffffe000a99e354
+ 0xfffffe000a9a46c8: retabsppc 0xfffffe000a9a4684
```
##### `0xfffffe000a99e39c` → `0xfffffe000a9a46cc` (28 → 28 instrs)
```diff
  0xfffffe000a99e404: ldp x20, x19, [sp], #0x20
- 0xfffffe000a99e408: retabsppc 0xfffffe000a99e3a0
+ 0xfffffe000a9a4738: retabsppc 0xfffffe000a9a46d0
```
##### `0xfffffe000a99e420` → `0xfffffe000a9a4750` (24 → 24 instrs)
```diff
  0xfffffe000a99e478: ldp x20, x19, [sp], #0x20
- 0xfffffe000a99e47c: retabsppc 0xfffffe000a99e424
+ 0xfffffe000a9a47ac: retabsppc 0xfffffe000a9a4754
```
##### `0xfffffe000a99e480` → `0xfffffe000a9a47b0` (24 → 24 instrs)
```diff
  0xfffffe000a99e4d8: ldp x20, x19, [sp], #0x20
- 0xfffffe000a99e4dc: retabsppc 0xfffffe000a99e484
+ 0xfffffe000a9a480c: retabsppc 0xfffffe000a9a47b4
```
##### `0xfffffe000a99e4e0` → `0xfffffe000a9a4810` (156 → 156 instrs)
```diff
  0xfffffe000a99e748: add sp, sp, #0x40
- 0xfffffe000a99e74c: retabsppc 0xfffffe000a99e4e4
+ 0xfffffe000a9a4a7c: retabsppc 0xfffffe000a9a4814
```
##### `0xfffffe000a99e750` → `0xfffffe000a9a4a80` (56 → 56 instrs)
```diff
  0xfffffe000a99e828: add sp, sp, #0xa0
- 0xfffffe000a99e82c: retabsppc 0xfffffe000a99e754
+ 0xfffffe000a9a4b5c: retabsppc 0xfffffe000a9a4a84
```
##### `0xfffffe000a99e830` → `0xfffffe000a9a4b60` (106 → 106 instrs)
```diff
  0xfffffe000a99e9a8: add sp, sp, #0x70
- 0xfffffe000a99e9ac: retabsppc 0xfffffe000a99e834
+ 0xfffffe000a9a4cdc: retabsppc 0xfffffe000a9a4b64
```
##### `0xfffffe000a99e9d8` → `0xfffffe000a9a4d08` (21 → 21 instrs)
```diff
  0xfffffe000a99ea24: add sp, sp, #0x30
- 0xfffffe000a99ea28: retabsppc 0xfffffe000a99e9dc
+ 0xfffffe000a9a4d58: retabsppc 0xfffffe000a9a4d0c
```
##### `0xfffffe000a99ea50` → `0xfffffe000a9a4d80` (21 → 21 instrs)
```diff
  0xfffffe000a99ea9c: add sp, sp, #0x30
- 0xfffffe000a99eaa0: retabsppc 0xfffffe000a99ea54
+ 0xfffffe000a9a4dd0: retabsppc 0xfffffe000a9a4d84
```
##### `0xfffffe000a99eaa4` → `0xfffffe000a9a4dd4` (18 → 18 instrs)
```diff
  0xfffffe000a99eae0: ldp x20, x19, [sp], #0x20
- 0xfffffe000a99eae4: autibsppc 0xfffffe000a99eaa8
+ 0xfffffe000a9a4e14: autibsppc 0xfffffe000a9a4dd8
```
##### `0xfffffe000a99eaec` → `0xfffffe000a9a4e1c` (15 → 15 instrs)
```diff
  0xfffffe000a99eb1c: ldp x20, x19, [sp], #0x20
- 0xfffffe000a99eb20: autibsppc 0xfffffe000a99eaf0
+ 0xfffffe000a9a4e50: autibsppc 0xfffffe000a9a4e20
```
##### `0xfffffe000a99eb30` → `0xfffffe000a9a4e60` (21 → 21 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a99eb7c: ldp x29, x30, [sp], #0x10
- 0xfffffe000a99eb80: retabsppc 0xfffffe000a99eb34
+ 0xfffffe000a9a4eb0: retabsppc 0xfffffe000a9a4e64
```
##### `0xfffffe000a99eb94` → `0xfffffe000a9a4ec4` (7 → 7 instrs — refs: '/Library/Caches/com.apple.xbs/9DD2EDF3-46B9-4C98-9D11-A0FF7D', '/Library/Caches/com.apple.xbs/58AF0CA6-0167-4385-9E06-3D71E2')
```diff
  0xfffffe000a99eb98: adrp x8, 0xfffffe0007dad000
- 0xfffffe000a99eb9c: add x8, x8, #0x82a
+ 0xfffffe000a9a4ecc: add x8, x8, #0xdba
```
##### `0xfffffe000a99ebe0` → `0xfffffe000a9a4f10` (51 → 51 instrs)
```diff
  0xfffffe000a99eca0: add sp, sp, #0xf0
- 0xfffffe000a99eca4: retabsppc 0xfffffe000a99ebe4
+ 0xfffffe000a9a4fd4: retabsppc 0xfffffe000a9a4f14
```
##### `0xfffffe000a99ecac` → `0xfffffe000a9a4fdc` (65 → 65 instrs)
```diff
  0xfffffe000a99eda4: add sp, sp, #0x110
- 0xfffffe000a99eda8: retabsppc 0xfffffe000a99ecb0
+ 0xfffffe000a9a50d8: retabsppc 0xfffffe000a9a4fe0
```
##### `0xfffffe000a99f19c` → `0xfffffe000a9a54cc` (230 → 230 instrs)
```diff
  0xfffffe000a99f524: add sp, sp, #0x150
- 0xfffffe000a99f528: retabsppc 0xfffffe000a99f1a0
+ 0xfffffe000a9a5858: retabsppc 0xfffffe000a9a54d0
```
##### `0xfffffe000a99f8a8` → `0xfffffe000a9a5bd8` (210 → 210 instrs)
```diff
  0xfffffe000a99fbe0: add sp, sp, #0x130
- 0xfffffe000a99fbe4: retabsppc 0xfffffe000a99f8ac
+ 0xfffffe000a9a5f14: retabsppc 0xfffffe000a9a5bdc
```
##### `0xfffffe000a99fbf0` → `0xfffffe000a9a5f20` (210 → 210 instrs)
```diff
  0xfffffe000a99ff28: add sp, sp, #0x130
- 0xfffffe000a99ff2c: retabsppc 0xfffffe000a99fbf4
+ 0xfffffe000a9a625c: retabsppc 0xfffffe000a9a5f24
```
##### `0xfffffe000a99ff38` → `0xfffffe000a9a6268` (22 → 22 instrs)
```diff
  0xfffffe000a99ff88: ldp x20, x19, [sp], #0x20
- 0xfffffe000a99ff8c: retabsppc 0xfffffe000a99ff3c
+ 0xfffffe000a9a62bc: retabsppc 0xfffffe000a9a626c
```
##### `0xfffffe000a99ff90` → `0xfffffe000a9a62c0` (29 → 29 instrs)
```diff
  0xfffffe000a99fffc: ldp x22, x21, [sp], #0x30
- 0xfffffe000a9a0000: retabsppc 0xfffffe000a99ff94
+ 0xfffffe000a9a6330: retabsppc 0xfffffe000a9a62c4
```
##### `0xfffffe000a9a0020` → `0xfffffe000a9a6350` (11 → 11 instrs)
```diff
  0xfffffe000a9a0044: add sp, sp, #0x20
- 0xfffffe000a9a0048: retabsppc 0xfffffe000a9a0024
+ 0xfffffe000a9a6378: retabsppc 0xfffffe000a9a6354
```
##### `0xfffffe000a9a004c` → `0xfffffe000a9a637c` (47 → 47 instrs)
```diff
  0xfffffe000a9a0100: add sp, sp, #0x60
- 0xfffffe000a9a0104: retabsppc 0xfffffe000a9a0050
+ 0xfffffe000a9a6434: retabsppc 0xfffffe000a9a6380
```
##### `0xfffffe000a9a0108` → `0xfffffe000a9a6438` (407 → 407 instrs)
```diff
  0xfffffe000a9a0730: add sp, sp, #0xf0
- 0xfffffe000a9a0734: retabsppc 0xfffffe000a9a010c
+ 0xfffffe000a9a6a64: retabsppc 0xfffffe000a9a643c
```
##### `0xfffffe000a9a0764` → `0xfffffe000a9a6a94` (174 → 174 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a9a09f0: add sp, sp, #0x60
- 0xfffffe000a9a09f4: retabsppc 0xfffffe000a9a0768
+ 0xfffffe000a9a6d24: retabsppc 0xfffffe000a9a6a98
```
##### `0xfffffe000a9a0a1c` → `0xfffffe000a9a6d4c` (164 → 164 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a9a0c80: add sp, sp, #0x60
- 0xfffffe000a9a0c84: retabsppc 0xfffffe000a9a0a20
+ 0xfffffe000a9a6fb4: retabsppc 0xfffffe000a9a6d50
```
##### `0xfffffe000a9a0cac` → `0xfffffe000a9a6fdc` (164 → 164 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a9a0f10: add sp, sp, #0x60
- 0xfffffe000a9a0f14: retabsppc 0xfffffe000a9a0cb0
+ 0xfffffe000a9a7244: retabsppc 0xfffffe000a9a6fe0
```
##### `0xfffffe000a9a0f48` → `0xfffffe000a9a7278` (139 → 139 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a9a1108: add sp, sp, #0x120
- 0xfffffe000a9a110c: retabsppc 0xfffffe000a9a0f4c
+ 0xfffffe000a9a743c: retabsppc 0xfffffe000a9a727c
```
##### `0xfffffe000a9a1174` → `0xfffffe000a9a74a4` (152 → 152 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffe000a9a1390: add sp, sp, #0x130
- 0xfffffe000a9a1394: retabsppc 0xfffffe000a9a1178
+ 0xfffffe000a9a76c4: retabsppc 0xfffffe000a9a74a8
```
##### `0xfffffe000a9a14e0` → `0xfffffe000a9a7810` (151 → 151 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a9a1700: add sp, sp, #0x120
- 0xfffffe000a9a1704: retabsppc 0xfffffe000a9a14e4
+ 0xfffffe000a9a7a34: retabsppc 0xfffffe000a9a7814
```
##### `0xfffffe000a9a173c` → `0xfffffe000a9a7a6c` (170 → 170 instrs)
```diff
  0xfffffe000a9a19c0: add sp, sp, #0x140
- 0xfffffe000a9a19c4: retabsppc 0xfffffe000a9a1740
+ 0xfffffe000a9a7cf4: retabsppc 0xfffffe000a9a7a70
```
##### `0xfffffe000a9a19f0` → `0xfffffe000a9a7d20` (95 → 95 instrs)
```diff
  0xfffffe000a9a1b58: add sp, sp, #0xf0
- 0xfffffe000a9a1b5c: retabsppc 0xfffffe000a9a19f4
+ 0xfffffe000a9a7e8c: retabsppc 0xfffffe000a9a7d24
```
##### `0xfffffe000a9a1b6c` → `0xfffffe000a9a7e9c` (115 → 115 instrs)
```diff
  0xfffffe000a9a1d2c: add sp, sp, #0x160
- 0xfffffe000a9a1d30: retabsppc 0xfffffe000a9a1b70
+ 0xfffffe000a9a8060: retabsppc 0xfffffe000a9a7ea0
```
##### `0xfffffe000a9a1d44` → `0xfffffe000a9a8074` (93 → 93 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a9a1e8c: add sp, sp, #0x120
- 0xfffffe000a9a1e90: retabsppc 0xfffffe000a9a1d48
+ 0xfffffe000a9a81c0: retabsppc 0xfffffe000a9a8078
```
##### `0xfffffe000a9a1eb8` → `0xfffffe000a9a81e8` (102 → 102 instrs)
```diff
  0xfffffe000a9a203c: add sp, sp, #0x110
- 0xfffffe000a9a2040: retabsppc 0xfffffe000a9a1ebc
+ 0xfffffe000a9a8370: retabsppc 0xfffffe000a9a81ec
```
</details>

## `com.apple.driver.IODARTFamily` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe00079cca50` → `0xfffffe00079ccec0`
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
| `0xfffffe000a090560` | `0xfffffe000a096620` | `280 → 280` | `7` | — |
| `0xfffffe000a09b274` | `0xfffffe000a0a1334` | `375 → 375` | `4` | `callPlatformFunction`, `IODARTMapper`, `(%s) %s::%s: passed object %p is not IODARTVMAllocator\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a091400` | `0xfffffe000a0974c0` | `30 → 30` | `2` | — |
| `0xfffffe000a096430` | `0xfffffe000a09c4f0` | `95 → 95` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0969e4` | `0xfffffe000a09caa4` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a096a68` | `0xfffffe000a09cb28` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a096f74` | `0xfffffe000a09d034` | `78 → 78` | `2` | `_iomdCacheReclaimStop`, `IODARTMapper`, `(%s) %s::%s: result=%d,_reclaimScheduled=%d\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a099530` | `0xfffffe000a09f5f0` | `112 → 112` | `2` | `_iovmFree`, `IODARTMapper`, `(%s) %s::%s: free request at 0x%08x has different number of clie…`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a09fa54` | `0xfffffe000a0a5b14` | `388 → 388` | `2` | `retrieveVMLimits`, `externalMethod`, `IODARTMapperClient`, `(%s) %s::%s: GetAllocations: no structure or descriptor\n` |
| `0xfffffe000a08e3e0` | `0xfffffe000a0944a0` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a08e434` | `0xfffffe000a0944f4` | `17 → 17` | `1` | `dead-mappings` |
| `0xfffffe000a08e490` | `0xfffffe000a094550` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a08e514` | `0xfffffe000a0945d4` | `367 → 367` | `1` | `dart-options`, `smmu-options`, `manual-availability`, `relaxed-rw-protections`, +12 more |
| `0xfffffe000a08ead0` | `0xfffffe000a094b90` | `31 → 31` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a08eb4c` | `0xfffffe000a094c0c` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a08ecb0` | `0xfffffe000a094d70` | `45 → 45` | `1` | — |
| `0xfffffe000a08ed64` | `0xfffffe000a094e24` | `13 → 13` | `1` | — |
| `0xfffffe000a08edb4` | `0xfffffe000a094e74` | `39 → 39` | `1` | — |
| `0xfffffe000a08ee50` | `0xfffffe000a094f10` | `60 → 60` | `1` | — |
| `0xfffffe000a08ef40` | `0xfffffe000a095000` | `39 → 39` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a08f00c` | `0xfffffe000a0950cc` | `209 → 209` | `1` | `pt-region-%d`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a08f350` | `0xfffffe000a095410` | `83 → 83` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a08f49c` | `0xfffffe000a09555c` | `77 → 77` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a08f5d0` | `0xfffffe000a095690` | `109 → 109` | `1` | `%s(%d): L%u(%d) page table @ %p:\n`, `  %016llx`, `%s L%u(%d): %04X:`, `%s\n` |
| `0xfffffe000a08f784` | `0xfffffe000a095844` | `50 → 50` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a08f84c` | `0xfffffe000a09590c` | `648 → 648` | `1` | `real-time`, `l%u-tt-%u`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, +3 more |
| `0xfffffe000a0902b8` | `0xfffffe000a096378` | `57 → 57` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a0903e8` | `0xfffffe000a0964a8` | `43 → 43` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0904b8` | `0xfffffe000a096578` | `42 → 42` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0909c0` | `0xfffffe000a096a80` | `40 → 40` | `1` | — |
| `0xfffffe000a090a78` | `0xfffffe000a096b38` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a090bdc` | `0xfffffe000a096c9c` | `171 → 171` | `1` | `_errorHandlerUnregister`, `IODART`, `(%s) %s::%s: client_function=%p,%p clientObject=%p,%p clientOpti…`, `/IODART.cpp`, +1 more |
| `0xfffffe000a090ec4` | `0xfffffe000a096f84` | `13 → 13` | `1` | — |
| `0xfffffe000a090ef8` | `0xfffffe000a096fb8` | `19 → 19` | `1` | — |
| `0xfffffe000a090fcc` | `0xfffffe000a09708c` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a091020` | `0xfffffe000a0970e0` | `14 → 14` | `1` | — |
| `0xfffffe000a091058` | `0xfffffe000a097118` | `14 → 14` | `1` | — |
| `0xfffffe000a0910a0` | `0xfffffe000a097160` | `15 → 15` | `1` | — |
| `0xfffffe000a091104` | `0xfffffe000a0971c4` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a091150` | `0xfffffe000a097210` | `27 → 27` | `1` | — |
| `0xfffffe000a0911d0` | `0xfffffe000a097290` | `23 → 23` | `1` | — |
| `0xfffffe000a09122c` | `0xfffffe000a0972ec` | `23 → 23` | `1` | — |
| `0xfffffe000a091288` | `0xfffffe000a097348` | `27 → 27` | `1` | — |
| `0xfffffe000a0912f4` | `0xfffffe000a0973b4` | `45 → 45` | `1` | — |
| `0xfffffe000a0913a8` | `0xfffffe000a097468` | `22 → 22` | `1` | — |
| `0xfffffe000a091548` | `0xfffffe000a097608` | `38 → 38` | `1` | `IODART`, `IODARTMapperNub` |
| `0xfffffe000a0915e0` | `0xfffffe000a0976a0` | `12 → 12` | `1` | — |
| `0xfffffe000a09162c` | `0xfffffe000a0976ec` | `19 → 19` | `1` | `IODARTClient` |
| `0xfffffe000a091680` | `0xfffffe000a097740` | `14 → 14` | `1` | — |
| `0xfffffe000a0916b8` | `0xfffffe000a097778` | `14 → 14` | `1` | — |
| `0xfffffe000a091700` | `0xfffffe000a0977c0` | `15 → 15` | `1` | — |
| `0xfffffe000a091764` | `0xfffffe000a097824` | `19 → 19` | `1` | `IODARTClient` |
| `0xfffffe000a0917b0` | `0xfffffe000a097870` | `27 → 27` | `1` | — |
| `0xfffffe000a091830` | `0xfffffe000a0978f0` | `23 → 23` | `1` | — |
| `0xfffffe000a09188c` | `0xfffffe000a09794c` | `23 → 23` | `1` | — |
| `0xfffffe000a0918f0` | `0xfffffe000a0979b0` | `33 → 33` | `1` | — |
| `0xfffffe000a091974` | `0xfffffe000a097a34` | `77 → 77` | `1` | `destroyMapper` |
| `0xfffffe000a091aa8` | `0xfffffe000a097b68` | `32 → 32` | `1` | — |
| `0xfffffe000a091b28` | `0xfffffe000a097be8` | `96 → 96` | `1` | `_mapClientBuffer`, `IODARTClient`, `(%s) %s::%s: descriptor map failed\n`, `/IODARTClient.cpp`, +1 more |
| `0xfffffe000a091ca8` | `0xfffffe000a097d68` | `62 → 62` | `1` | — |
| … | … | … | … | _154 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 214)</i></summary>

##### `0xfffffe000a090560` → `0xfffffe000a096620` (280 → 280 instrs)
```diff
  0xfffffe000a09060c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a090610: autibsppc 0xfffffe000a090564
+ 0xfffffe000a0966d0: autibsppc 0xfffffe000a096624
  0xfffffe000a090658: ldp x26, x25, [sp], #0x50
- 0xfffffe000a09065c: autibsppc 0xfffffe000a090564
+ 0xfffffe000a09671c: autibsppc 0xfffffe000a096624
  0xfffffe000a090690: ldp x26, x25, [sp], #0x50
- 0xfffffe000a090694: retabsppc 0xfffffe000a090564
+ 0xfffffe000a096754: retabsppc 0xfffffe000a096624
  0xfffffe000a09077c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a090780: autibsppc 0xfffffe000a090564
+ 0xfffffe000a096840: autibsppc 0xfffffe000a096624
  0xfffffe000a090850: ldp x26, x25, [sp], #0x50
- 0xfffffe000a090854: autibsppc 0xfffffe000a090564
+ 0xfffffe000a096914: autibsppc 0xfffffe000a096624
  0xfffffe000a0908f8: ldp x26, x25, [sp], #0x50
- 0xfffffe000a0908fc: autibsppc 0xfffffe000a090564
+ 0xfffffe000a0969bc: autibsppc 0xfffffe000a096624
  0xfffffe000a0909ac: ldp x26, x25, [sp], #0x50
- 0xfffffe000a0909b0: autibsppc 0xfffffe000a090564
+ 0xfffffe000a096a70: autibsppc 0xfffffe000a096624
```
##### `0xfffffe000a09b274` → `0xfffffe000a0a1334` (375 → 375 instrs — refs: 'callPlatformFunction', 'IODARTMapper', '(%s) %s::%s: passed object %p is not IODARTVMAllocator\n')
```diff
  0xfffffe000a09b4d8: add sp, sp, #0x90
- 0xfffffe000a09b4dc: autibsppc 0xfffffe000a09b278
+ 0xfffffe000a0a159c: autibsppc 0xfffffe000a0a1338
  0xfffffe000a09b570: add sp, sp, #0x90
- 0xfffffe000a09b574: autibsppc 0xfffffe000a09b278
+ 0xfffffe000a0a1634: autibsppc 0xfffffe000a0a1338
  0xfffffe000a09b67c: add sp, sp, #0x90
- 0xfffffe000a09b680: retabsppc 0xfffffe000a09b278
+ 0xfffffe000a0a1740: retabsppc 0xfffffe000a0a1338
  0xfffffe000a09b6c0: add sp, sp, #0x90
- 0xfffffe000a09b6c4: autibsppc 0xfffffe000a09b278
+ 0xfffffe000a0a1784: autibsppc 0xfffffe000a0a1338
```
##### `0xfffffe000a091400` → `0xfffffe000a0974c0` (30 → 30 instrs)
```diff
  0xfffffe000a091438: ldp x22, x21, [sp], #0x30
- 0xfffffe000a09143c: retabsppc 0xfffffe000a091404
+ 0xfffffe000a0974fc: retabsppc 0xfffffe000a0974c4
  0xfffffe000a091464: ldp x22, x21, [sp], #0x30
- 0xfffffe000a091468: autibsppc 0xfffffe000a091404
+ 0xfffffe000a097528: autibsppc 0xfffffe000a0974c4
```
##### `0xfffffe000a096430` → `0xfffffe000a09c4f0` (95 → 95 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a09647c: add sp, sp, #0x40
- 0xfffffe000a096480: retabsppc 0xfffffe000a096434
+ 0xfffffe000a09c540: retabsppc 0xfffffe000a09c4f4
  0xfffffe000a096548: add sp, sp, #0x40
- 0xfffffe000a09654c: autibsppc 0xfffffe000a096434
+ 0xfffffe000a09c60c: autibsppc 0xfffffe000a09c4f4
```
##### `0xfffffe000a0969e4` → `0xfffffe000a09caa4` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a096a28: add sp, sp, #0x40
- 0xfffffe000a096a2c: autibsppc 0xfffffe000a0969e8
+ 0xfffffe000a09caec: autibsppc 0xfffffe000a09caa8
  0xfffffe000a096a3c: add sp, sp, #0x40
- 0xfffffe000a096a40: retabsppc 0xfffffe000a0969e8
+ 0xfffffe000a09cb00: retabsppc 0xfffffe000a09caa8
```
##### `0xfffffe000a096a68` → `0xfffffe000a09cb28` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a096aac: add sp, sp, #0x40
- 0xfffffe000a096ab0: autibsppc 0xfffffe000a096a6c
+ 0xfffffe000a09cb70: autibsppc 0xfffffe000a09cb2c
  0xfffffe000a096ac0: add sp, sp, #0x40
- 0xfffffe000a096ac4: retabsppc 0xfffffe000a096a6c
+ 0xfffffe000a09cb84: retabsppc 0xfffffe000a09cb2c
```
##### `0xfffffe000a096f74` → `0xfffffe000a09d034` (78 → 78 instrs — refs: '_iomdCacheReclaimStop', 'IODARTMapper', '(%s) %s::%s: result=%d,_reclaimScheduled=%d\n')
```diff
  0xfffffe000a09703c: add sp, sp, #0x50
- 0xfffffe000a097040: retabsppc 0xfffffe000a096f78
+ 0xfffffe000a09d100: retabsppc 0xfffffe000a09d038
  0xfffffe000a09707c: add sp, sp, #0x50
- 0xfffffe000a097080: autibsppc 0xfffffe000a096f78
+ 0xfffffe000a09d140: autibsppc 0xfffffe000a09d038
```
##### `0xfffffe000a099530` → `0xfffffe000a09f5f0` (112 → 112 instrs — refs: '_iovmFree', 'IODARTMapper', '(%s) %s::%s: free request at 0x%08x has different number of ')
```diff
  0xfffffe000a099608: add sp, sp, #0xa0
- 0xfffffe000a09960c: autibsppc 0xfffffe000a099534
+ 0xfffffe000a09f6cc: autibsppc 0xfffffe000a09f5f4
  0xfffffe000a0996c4: add sp, sp, #0xa0
- 0xfffffe000a0996c8: retabsppc 0xfffffe000a099534
+ 0xfffffe000a09f788: retabsppc 0xfffffe000a09f5f4
```
##### `0xfffffe000a09fa54` → `0xfffffe000a0a5b14` (388 → 388 instrs — refs: 'retrieveVMLimits', 'externalMethod', 'IODARTMapperClient')
```diff
  0xfffffe000a09fe70: add sp, sp, #0xa0
- 0xfffffe000a09fe74: autibsppc 0xfffffe000a09fa58
+ 0xfffffe000a0a5f34: autibsppc 0xfffffe000a0a5b18
  0xfffffe000a09febc: add sp, sp, #0xa0
- 0xfffffe000a09fec0: retabsppc 0xfffffe000a09fa58
+ 0xfffffe000a0a5f80: retabsppc 0xfffffe000a0a5b18
```
##### `0xfffffe000a08e3e0` → `0xfffffe000a0944a0` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a08e424: ldp x29, x30, [sp], #0x10
- 0xfffffe000a08e428: retabsppc 0xfffffe000a08e3e4
+ 0xfffffe000a0944e8: retabsppc 0xfffffe000a0944a4
```
##### `0xfffffe000a08e434` → `0xfffffe000a0944f4` (17 → 17 instrs — refs: 'dead-mappings')
```diff
  0xfffffe000a08e470: ldp x29, x30, [sp], #0x10
- 0xfffffe000a08e474: retabsppc 0xfffffe000a08e438
+ 0xfffffe000a094534: retabsppc 0xfffffe000a0944f8
```
##### `0xfffffe000a08e490` → `0xfffffe000a094550` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a08e4d4: ldp x29, x30, [sp], #0x10
- 0xfffffe000a08e4d8: retabsppc 0xfffffe000a08e494
+ 0xfffffe000a094598: retabsppc 0xfffffe000a094554
```
##### `0xfffffe000a08e514` → `0xfffffe000a0945d4` (367 → 367 instrs — refs: 'dart-options', 'smmu-options', 'manual-availability')
```diff
  0xfffffe000a08ea24: add sp, sp, #0x60
- 0xfffffe000a08ea28: retabsppc 0xfffffe000a08e518
+ 0xfffffe000a094ae8: retabsppc 0xfffffe000a0945d8
```
##### `0xfffffe000a08ead0` → `0xfffffe000a094b90` (31 → 31 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a08eb14: add sp, sp, #0x30
- 0xfffffe000a08eb18: retabsppc 0xfffffe000a08ead4
+ 0xfffffe000a094bd8: retabsppc 0xfffffe000a094b94
```
##### `0xfffffe000a08eb4c` → `0xfffffe000a094c0c` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a08ec78: add sp, sp, #0x50
- 0xfffffe000a08ec7c: autibsppc 0xfffffe000a08eb50
+ 0xfffffe000a094d3c: autibsppc 0xfffffe000a094c10
```
##### `0xfffffe000a08ecb0` → `0xfffffe000a094d70` (45 → 45 instrs)
```diff
  0xfffffe000a08ed5c: ldp x22, x21, [sp], #0x30
- 0xfffffe000a08ed60: retabsppc 0xfffffe000a08ecb4
+ 0xfffffe000a094e20: retabsppc 0xfffffe000a094d74
```
##### `0xfffffe000a08ed64` → `0xfffffe000a094e24` (13 → 13 instrs)
```diff
  0xfffffe000a08ed90: ldp x20, x19, [sp], #0x20
- 0xfffffe000a08ed94: retabsppc 0xfffffe000a08ed68
+ 0xfffffe000a094e54: retabsppc 0xfffffe000a094e28
```
##### `0xfffffe000a08edb4` → `0xfffffe000a094e74` (39 → 39 instrs)
```diff
  0xfffffe000a08ee44: ldp x22, x21, [sp], #0x30
- 0xfffffe000a08ee48: autibsppc 0xfffffe000a08edb4
+ 0xfffffe000a094f08: autibsppc 0xfffffe000a094e74
```
##### `0xfffffe000a08ee50` → `0xfffffe000a094f10` (60 → 60 instrs)
```diff
  0xfffffe000a08ef38: ldp x22, x21, [sp], #0x30
- 0xfffffe000a08ef3c: retabsppc 0xfffffe000a08ee54
+ 0xfffffe000a094ffc: retabsppc 0xfffffe000a094f14
```
##### `0xfffffe000a08ef40` → `0xfffffe000a095000` (39 → 39 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a08efb0: add sp, sp, #0x40
- 0xfffffe000a08efb4: retabsppc 0xfffffe000a08ef44
+ 0xfffffe000a095074: retabsppc 0xfffffe000a095004
```
##### `0xfffffe000a08f00c` → `0xfffffe000a0950cc` (209 → 209 instrs — refs: 'pt-region-%d', '/IODART.cpp', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a08f2b4: add sp, sp, #0x110
- 0xfffffe000a08f2b8: retabsppc 0xfffffe000a08f010
+ 0xfffffe000a095378: retabsppc 0xfffffe000a0950d0
```
##### `0xfffffe000a08f350` → `0xfffffe000a095410` (83 → 83 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a08f464: add sp, sp, #0x30
- 0xfffffe000a08f468: retabsppc 0xfffffe000a08f354
+ 0xfffffe000a095528: retabsppc 0xfffffe000a095414
```
##### `0xfffffe000a08f49c` → `0xfffffe000a09555c` (77 → 77 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a08f574: add sp, sp, #0x70
- 0xfffffe000a08f578: retabsppc 0xfffffe000a08f4a0
+ 0xfffffe000a095638: retabsppc 0xfffffe000a095560
```
##### `0xfffffe000a08f5d0` → `0xfffffe000a095690` (109 → 109 instrs — refs: '%s(%d): L%u(%d) page table @ %p:\n', '  %016llx', '%s L%u(%d): %04X:')
```diff
  0xfffffe000a08f698: add sp, sp, #0x1a0
- 0xfffffe000a08f69c: retabsppc 0xfffffe000a08f5d4
+ 0xfffffe000a09575c: retabsppc 0xfffffe000a095694
```
##### `0xfffffe000a08f784` → `0xfffffe000a095844` (50 → 50 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a08f7fc: add sp, sp, #0x30
- 0xfffffe000a08f800: retabsppc 0xfffffe000a08f788
+ 0xfffffe000a0958c0: retabsppc 0xfffffe000a095848
```
##### `0xfffffe000a08f84c` → `0xfffffe000a09590c` (648 → 648 instrs — refs: 'real-time', 'l%u-tt-%u', '/IODART.cpp')
```diff
  0xfffffe000a0901a0: add sp, sp, #0x130
- 0xfffffe000a0901a4: retabsppc 0xfffffe000a08f850
+ 0xfffffe000a096264: retabsppc 0xfffffe000a095910
```
##### `0xfffffe000a0902b8` → `0xfffffe000a096378` (57 → 57 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a09034c: add sp, sp, #0x30
- 0xfffffe000a090350: retabsppc 0xfffffe000a0902bc
+ 0xfffffe000a096410: retabsppc 0xfffffe000a09637c
```
##### `0xfffffe000a0903e8` → `0xfffffe000a0964a8` (43 → 43 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a090468: add sp, sp, #0x40
- 0xfffffe000a09046c: retabsppc 0xfffffe000a0903ec
+ 0xfffffe000a09652c: retabsppc 0xfffffe000a0964ac
```
##### `0xfffffe000a0904b8` → `0xfffffe000a096578` (42 → 42 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a090528: add sp, sp, #0x40
- 0xfffffe000a09052c: autibsppc 0xfffffe000a0904bc
+ 0xfffffe000a0965ec: autibsppc 0xfffffe000a09657c
```
##### `0xfffffe000a0909c0` → `0xfffffe000a096a80` (40 → 40 instrs)
```diff
  0xfffffe000a090a58: ldp x24, x23, [sp], #0x40
- 0xfffffe000a090a5c: retabsppc 0xfffffe000a0909c4
+ 0xfffffe000a096b1c: retabsppc 0xfffffe000a096a84
```
##### `0xfffffe000a090a78` → `0xfffffe000a096b38` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a090bb0: add sp, sp, #0x70
- 0xfffffe000a090bb4: retabsppc 0xfffffe000a090a7c
+ 0xfffffe000a096c74: retabsppc 0xfffffe000a096b3c
```
##### `0xfffffe000a090bdc` → `0xfffffe000a096c9c` (171 → 171 instrs — refs: '_errorHandlerUnregister', 'IODART', '(%s) %s::%s: client_function=%p,%p clientObject=%p,%p client')
```diff
  0xfffffe000a090e4c: add sp, sp, #0xd0
- 0xfffffe000a090e50: retabsppc 0xfffffe000a090be0
+ 0xfffffe000a096f10: retabsppc 0xfffffe000a096ca0
```
##### `0xfffffe000a090ec4` → `0xfffffe000a096f84` (13 → 13 instrs)
```diff
  0xfffffe000a090ef0: add sp, sp, #0x20
- 0xfffffe000a090ef4: retabsppc 0xfffffe000a090ec8
+ 0xfffffe000a096fb4: retabsppc 0xfffffe000a096f88
```
##### `0xfffffe000a090ef8` → `0xfffffe000a096fb8` (19 → 19 instrs)
```diff
  0xfffffe000a090f3c: ldp x20, x19, [sp], #0x20
- 0xfffffe000a090f40: retabsppc 0xfffffe000a090efc
+ 0xfffffe000a097000: retabsppc 0xfffffe000a096fbc
```
##### `0xfffffe000a090fcc` → `0xfffffe000a09708c` (19 → 19 instrs — refs: 'IODARTMapperNub')
```diff
  0xfffffe000a091010: ldp x29, x30, [sp], #0x10
- 0xfffffe000a091014: retabsppc 0xfffffe000a090fd0
+ 0xfffffe000a0970d4: retabsppc 0xfffffe000a097090
```
##### `0xfffffe000a091020` → `0xfffffe000a0970e0` (14 → 14 instrs)
```diff
  0xfffffe000a091050: ldp x29, x30, [sp], #0x10
- 0xfffffe000a091054: retabsppc 0xfffffe000a091024
+ 0xfffffe000a097114: retabsppc 0xfffffe000a0970e4
```
##### `0xfffffe000a091058` → `0xfffffe000a097118` (14 → 14 instrs)
```diff
  0xfffffe000a091088: ldp x29, x30, [sp], #0x10
- 0xfffffe000a09108c: retabsppc 0xfffffe000a09105c
+ 0xfffffe000a09714c: retabsppc 0xfffffe000a09711c
```
##### `0xfffffe000a0910a0` → `0xfffffe000a097160` (15 → 15 instrs)
```diff
  0xfffffe000a0910d0: ldp x20, x19, [sp], #0x20
- 0xfffffe000a0910d4: autibsppc 0xfffffe000a0910a4
+ 0xfffffe000a097194: autibsppc 0xfffffe000a097164
```
##### `0xfffffe000a091104` → `0xfffffe000a0971c4` (19 → 19 instrs — refs: 'IODARTMapperNub')
```diff
  0xfffffe000a091148: ldp x29, x30, [sp], #0x10
- 0xfffffe000a09114c: retabsppc 0xfffffe000a091108
+ 0xfffffe000a09720c: retabsppc 0xfffffe000a0971c8
```
##### `0xfffffe000a091150` → `0xfffffe000a097210` (27 → 27 instrs)
```diff
  0xfffffe000a0911b4: ldp x20, x19, [sp], #0x20
- 0xfffffe000a0911b8: retabsppc 0xfffffe000a091154
+ 0xfffffe000a097278: retabsppc 0xfffffe000a097214
```
</details>
