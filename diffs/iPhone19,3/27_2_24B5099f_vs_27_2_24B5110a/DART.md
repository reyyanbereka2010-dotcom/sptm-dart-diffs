# DART High-Level Diff: 27.2 beta 3 (24B5099f) → 27.2 beta 4 (24B5110a)

## Kext Overview

| Kext | Status | Functions (Old → New) | Changed / Added / Removed | Strings (+/-) |
| :--- | :--- | :---: | :---: | :---: |
| `com.apple.driver.AppleT8110DART` | `changed` | `171 → 171` | `81 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.AudioSharedDARTMapperProxy` | `changed` | `158 → 158` | `59 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.IODARTFamily` | `changed` | `398 → 398` | `214 / +0 / -0` | `+0 / -0` |

## `com.apple.driver.AppleT8110DART` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe00077a8570` → `0xfffffe00077a89e0`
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
| `0xfffffe00097a1b68` | `0xfffffe00097a3c18` | `71 → 71` | `2` | — |
| `0xfffffe00097a32a0` | `0xfffffe00097a5350` | `69 → 69` | `2` | — |
| `0xfffffe00097a44c8` | `0xfffffe00097a6578` | `19 → 19` | `2` | — |
| `0xfffffe00097a567c` | `0xfffffe00097a772c` | `416 → 416` | `2` | `SMMU`, `DART`, ` after shutdown`, `_fatalException`, +28 more |
| `0xfffffe00097a7c90` | `0xfffffe00097a9d40` | `44 → 44` | `2` | — |
| `0xfffffe000979d6b0` | `0xfffffe000979f760` | `19 → 19` | `1` | `AppleT8110DART` |
| `0xfffffe000979d704` | `0xfffffe000979f7b4` | `14 → 14` | `1` | — |
| `0xfffffe000979d73c` | `0xfffffe000979f7ec` | `14 → 14` | `1` | — |
| `0xfffffe000979d784` | `0xfffffe000979f834` | `15 → 15` | `1` | — |
| `0xfffffe000979d7e8` | `0xfffffe000979f898` | `19 → 19` | `1` | `AppleT8110DART` |
| `0xfffffe000979d834` | `0xfffffe000979f8e4` | `27 → 27` | `1` | — |
| `0xfffffe000979d8b4` | `0xfffffe000979f964` | `23 → 23` | `1` | — |
| `0xfffffe000979d910` | `0xfffffe000979f9c0` | `23 → 23` | `1` | — |
| `0xfffffe000979d96c` | `0xfffffe000979fa1c` | `638 → 638` | `1` | `start`, `AppleT8110DART`, `(%s) %s::%s: Full state capture log option ignored -- requires l…`, `dart-id`, +8 more |
| `0xfffffe000979e364` | `0xfffffe00097a0414` | `1034 → 1034` | `1` | `sids`, `bypass`, `bypass-address`, `pio-granularity`, +53 more |
| `0xfffffe000979f38c` | `0xfffffe00097a143c` | `1446 → 1446` | `1` | `protection-granularity`, `vm-size`, `vm-base`, `vm-alignment`, +23 more |
| `0xfffffe00097a0a24` | `0xfffffe00097a2ad4` | `152 → 152` | `1` | `dart-tunables-instance-%d`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097a0cf8` | `0xfffffe00097a2da8` | `95 → 95` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097a0e74` | `0xfffffe00097a2f24` | `599 → 599` | `1` | `dual-vc-llt-workaround-%d`, `filter-data-instance-%d`, `dapf-instance-%d`, `allow-dram-apf-slices-%d`, +7 more |
| `0xfffffe00097a17d0` | `0xfffffe00097a3880` | `128 → 128` | `1` | `clock-protection-slice-index`, `dart-ungang-shared-ps`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097a19d0` | `0xfffffe00097a3a80` | `72 → 72` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097a1b04` | `0xfffffe00097a3bb4` | `25 → 25` | `1` | — |
| `0xfffffe00097a1c84` | `0xfffffe00097a3d34` | `255 → 255` | `1` | `_prepareForPowerDown`, `AppleT8110DART`, `(%s) %s::%s: TLIMITs clamped. Client reset required!\n`, `/AppleT8110DART.h`, +4 more |
| `0xfffffe00097a2080` | `0xfffffe00097a4130` | `28 → 28` | `1` | — |
| `0xfffffe00097a20f0` | `0xfffffe00097a41a0` | `53 → 53` | `1` | — |
| `0xfffffe00097a21c4` | `0xfffffe00097a4274` | `85 → 85` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097a255c` | `0xfffffe00097a460c` | `74 → 74` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097a2684` | `0xfffffe00097a4734` | `168 → 168` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097a2924` | `0xfffffe00097a49d4` | `90 → 90` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097a2a8c` | `0xfffffe00097a4b3c` | `109 → 109` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `"%s: failed to create dynamic SID %u for mapper %p: 0x%x" @%s:%d` |
| `0xfffffe00097a2c40` | `0xfffffe00097a4cf0` | `140 → 140` | `1` | `AppleT8110DART.cpp`, `"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffe00097a2e70` | `0xfffffe00097a4f20` | `43 → 43` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `"%s: Unsupported DART version %x" @%s:%d` |
| `0xfffffe00097a2f30` | `0xfffffe00097a4fe0` | `35 → 35` | `1` | — |
| `0xfffffe00097a2fbc` | `0xfffffe00097a506c` | `31 → 31` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097a3038` | `0xfffffe00097a50e8` | `154 → 154` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097a33b4` | `0xfffffe00097a5464` | `40 → 40` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097a3454` | `0xfffffe00097a5504` | `144 → 144` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe00097a36f8` | `0xfffffe00097a57a8` | `177 → 177` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe00097a39bc` | `0xfffffe00097a5a6c` | `189 → 189` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `(%s) %s:%u: VERIFY failed`, +2 more |
| `0xfffffe00097a3cb0` | `0xfffffe00097a5d60` | `110 → 110` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe00097a3e68` | `0xfffffe00097a5f18` | `65 → 65` | `1` | — |
| `0xfffffe00097a3f88` | `0xfffffe00097a6038` | `75 → 75` | `1` | `%s-%d`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097a40b4` | `0xfffffe00097a6164` | `261 → 261` | `1` | `_interruptAction`, `AppleT8110DART`, `(%s) %s::%s: DART interrupt while dirty shutdown is in progress\…`, `(%s) %s::%s: Spurious DART/SMMU interrupt: interrupt index %d\n`, +2 more |
| `0xfffffe00097a4514` | `0xfffffe00097a65c4` | `64 → 64` | `1` | — |
| `0xfffffe00097a4614` | `0xfffffe00097a66c4` | `125 → 125` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097a4808` | `0xfffffe00097a68b8` | `216 → 216` | `1` | `AppleT8110DART.cpp`, `"%s (%p): Segment table changed: md %p page %#x segmentRefs[%#ll…`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffe00097a4b70` | `0xfffffe00097a6c20` | `81 → 81` | `1` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097a4cb4` | `0xfffffe00097a6d64` | `290 → 290` | `1` | `SMMU`, `DART`, ` after shutdown`, `_fatalExceptionPreGen2_2`, +26 more |
| `0xfffffe00097a513c` | `0xfffffe00097a71ec` | `336 → 336` | `1` | `write`, `read`, ` after shutdown`, ` when unavailable`, +15 more |
| `0xfffffe00097a5cfc` | `0xfffffe00097a7dac` | `250 → 250` | `1` | `read`, `write`, ` after shutdown`, ` when unavailable`, +11 more |
| `0xfffffe00097a61e0` | `0xfffffe00097a8290` | `498 → 498` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `unknown`, +1 more |
| `0xfffffe00097a69a8` | `0xfffffe00097a8a58` | `10 → 10` | `1` | — |
| `0xfffffe00097a69d0` | `0xfffffe00097a8a80` | `139 → 139` | `1` | — |
| `0xfffffe00097a6bfc` | `0xfffffe00097a8cac` | `224 → 224` | `1` | — |
| `0xfffffe00097a6f7c` | `0xfffffe00097a902c` | `54 → 54` | `1` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097a7054` | `0xfffffe00097a9104` | `54 → 54` | `1` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097a712c` | `0xfffffe00097a91dc` | `339 → 339` | `1` | `AppleT8110DART.cpp`, `no `, `"%s (%p): Secondary exception DART instance %u %sSID %d" @%s:%d`, `_secondaryException`, +9 more |
| `0xfffffe00097a7678` | `0xfffffe00097a9728` | `117 → 117` | `1` | `_interruptHandlerPreGen2_2`, `AppleT8110DART`, `(%s) %s::%s: DART interrupt while disabled by the client\n` |
| `0xfffffe00097a784c` | `0xfffffe00097a98fc` | `176 → 176` | `1` | `_handleInterrupt`, `AppleT8110DART`, `(%s) %s::%s: DART interrupt while disabled by the client\n` |
| `0xfffffe00097a7b18` | `0xfffffe00097a9bc8` | `47 → 47` | `1` | — |
| … | … | … | … | _21 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 81)</i></summary>

##### `0xfffffe00097a1b68` → `0xfffffe00097a3c18` (71 → 71 instrs)
```diff
  0xfffffe00097a1bb4: ldp x22, x21, [sp], #0x30
- 0xfffffe00097a1bb8: autibsppc 0xfffffe00097a1b6c
+ 0xfffffe00097a3c68: autibsppc 0xfffffe00097a3c1c
  0xfffffe00097a1c74: ldp x22, x21, [sp], #0x30
- 0xfffffe00097a1c78: retabsppc 0xfffffe00097a1b6c
+ 0xfffffe00097a3d28: retabsppc 0xfffffe00097a3c1c
```
##### `0xfffffe00097a32a0` → `0xfffffe00097a5350` (69 → 69 instrs)
```diff
  0xfffffe00097a3334: ldp x22, x21, [sp], #0x30
- 0xfffffe00097a3338: retabsppc 0xfffffe00097a32a4
+ 0xfffffe00097a53e8: retabsppc 0xfffffe00097a5354
  0xfffffe00097a33a0: ldp x22, x21, [sp], #0x30
- 0xfffffe00097a33a4: autibsppc 0xfffffe00097a32a4
+ 0xfffffe00097a5454: autibsppc 0xfffffe00097a5354
```
##### `0xfffffe00097a44c8` → `0xfffffe00097a6578` (19 → 19 instrs)
```diff
  0xfffffe00097a44f4: ldp x20, x19, [sp], #0x20
- 0xfffffe00097a44f8: autibsppc 0xfffffe00097a44cc
+ 0xfffffe00097a65a8: autibsppc 0xfffffe00097a657c
  0xfffffe00097a4508: ldp x20, x19, [sp], #0x20
- 0xfffffe00097a450c: autibsppc 0xfffffe00097a44cc
+ 0xfffffe00097a65bc: autibsppc 0xfffffe00097a657c
```
##### `0xfffffe00097a567c` → `0xfffffe00097a772c` (416 → 416 instrs — refs: 'SMMU', 'DART', ' after shutdown')
```diff
  0xfffffe00097a599c: add sp, sp, #0xc0
- 0xfffffe00097a59a0: retabsppc 0xfffffe00097a5680
+ 0xfffffe00097a7a50: retabsppc 0xfffffe00097a7730
  0xfffffe00097a59d4: ldrsw x16, [x17, x16, lsl #2]
- 0xfffffe00097a59d8: adr x17, 0xfffffe00097a59d8
+ 0xfffffe00097a7a88: adr x17, 0xfffffe00097a7a88
```
##### `0xfffffe00097a7c90` → `0xfffffe00097a9d40` (44 → 44 instrs)
```diff
  0xfffffe00097a7d24: ldp x20, x19, [sp], #0x20
- 0xfffffe00097a7d28: retabsppc 0xfffffe00097a7c94
+ 0xfffffe00097a9dd8: retabsppc 0xfffffe00097a9d44
  0xfffffe00097a7d34: ldp x20, x19, [sp], #0x20
- 0xfffffe00097a7d38: autibsppc 0xfffffe00097a7c94
+ 0xfffffe00097a9de8: autibsppc 0xfffffe00097a9d44
```
##### `0xfffffe000979d6b0` → `0xfffffe000979f760` (19 → 19 instrs — refs: 'AppleT8110DART')
```diff
  0xfffffe000979d6f4: ldp x29, x30, [sp], #0x10
- 0xfffffe000979d6f8: retabsppc 0xfffffe000979d6b4
+ 0xfffffe000979f7a8: retabsppc 0xfffffe000979f764
```
##### `0xfffffe000979d704` → `0xfffffe000979f7b4` (14 → 14 instrs)
```diff
  0xfffffe000979d734: ldp x29, x30, [sp], #0x10
- 0xfffffe000979d738: retabsppc 0xfffffe000979d708
+ 0xfffffe000979f7e8: retabsppc 0xfffffe000979f7b8
```
##### `0xfffffe000979d73c` → `0xfffffe000979f7ec` (14 → 14 instrs)
```diff
  0xfffffe000979d76c: ldp x29, x30, [sp], #0x10
- 0xfffffe000979d770: retabsppc 0xfffffe000979d740
+ 0xfffffe000979f820: retabsppc 0xfffffe000979f7f0
```
##### `0xfffffe000979d784` → `0xfffffe000979f834` (15 → 15 instrs)
```diff
  0xfffffe000979d7b4: ldp x20, x19, [sp], #0x20
- 0xfffffe000979d7b8: autibsppc 0xfffffe000979d788
+ 0xfffffe000979f868: autibsppc 0xfffffe000979f838
```
##### `0xfffffe000979d7e8` → `0xfffffe000979f898` (19 → 19 instrs — refs: 'AppleT8110DART')
```diff
  0xfffffe000979d82c: ldp x29, x30, [sp], #0x10
- 0xfffffe000979d830: retabsppc 0xfffffe000979d7ec
+ 0xfffffe000979f8e0: retabsppc 0xfffffe000979f89c
```
##### `0xfffffe000979d834` → `0xfffffe000979f8e4` (27 → 27 instrs)
```diff
  0xfffffe000979d898: ldp x20, x19, [sp], #0x20
- 0xfffffe000979d89c: retabsppc 0xfffffe000979d838
+ 0xfffffe000979f94c: retabsppc 0xfffffe000979f8e8
```
##### `0xfffffe000979d8b4` → `0xfffffe000979f964` (23 → 23 instrs)
```diff
  0xfffffe000979d908: ldp x20, x19, [sp], #0x20
- 0xfffffe000979d90c: retabsppc 0xfffffe000979d8b8
+ 0xfffffe000979f9bc: retabsppc 0xfffffe000979f968
```
##### `0xfffffe000979d910` → `0xfffffe000979f9c0` (23 → 23 instrs)
```diff
  0xfffffe000979d964: ldp x20, x19, [sp], #0x20
- 0xfffffe000979d968: retabsppc 0xfffffe000979d914
+ 0xfffffe000979fa18: retabsppc 0xfffffe000979f9c4
```
##### `0xfffffe000979d96c` → `0xfffffe000979fa1c` (638 → 638 instrs — refs: 'start', 'AppleT8110DART', '(%s) %s::%s: Full state capture log option ignored -- requir')
```diff
  0xfffffe000979e27c: ldp x28, x27, [sp], #0x60
- 0xfffffe000979e280: retabsppc 0xfffffe000979d970
+ 0xfffffe00097a0330: retabsppc 0xfffffe000979fa20
```
##### `0xfffffe000979e364` → `0xfffffe00097a0414` (1034 → 1034 instrs — refs: 'sids', 'bypass', 'bypass-address')
```diff
  0xfffffe000979f264: add sp, sp, #0x60
- 0xfffffe000979f268: retabsppc 0xfffffe000979e368
+ 0xfffffe00097a1318: retabsppc 0xfffffe00097a0418
```
##### `0xfffffe000979f38c` → `0xfffffe00097a143c` (1446 → 1446 instrs — refs: 'protection-granularity', 'vm-size', 'vm-base')
```diff
  0xfffffe00097a06dc: add sp, sp, #0x150
- 0xfffffe00097a06e0: retabsppc 0xfffffe000979f390
+ 0xfffffe00097a2790: retabsppc 0xfffffe00097a1440
```
##### `0xfffffe00097a0a24` → `0xfffffe00097a2ad4` (152 → 152 instrs — refs: 'dart-tunables-instance-%d', '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe00097a0c3c: add sp, sp, #0x90
- 0xfffffe00097a0c40: retabsppc 0xfffffe00097a0a28
+ 0xfffffe00097a2cf0: retabsppc 0xfffffe00097a2ad8
```
##### `0xfffffe00097a0cf8` → `0xfffffe00097a2da8` (95 → 95 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe00097a0e30: add sp, sp, #0x60
- 0xfffffe00097a0e34: retabsppc 0xfffffe00097a0cfc
+ 0xfffffe00097a2ee4: retabsppc 0xfffffe00097a2dac
```
##### `0xfffffe00097a0e74` → `0xfffffe00097a2f24` (599 → 599 instrs — refs: 'dual-vc-llt-workaround-%d', 'filter-data-instance-%d', 'dapf-instance-%d')
```diff
  0xfffffe00097a163c: ldp x28, x27, [sp], #0x60
- 0xfffffe00097a1640: retabsppc 0xfffffe00097a0e78
+ 0xfffffe00097a36f0: retabsppc 0xfffffe00097a2f28
```
##### `0xfffffe00097a17d0` → `0xfffffe00097a3880` (128 → 128 instrs — refs: 'clock-protection-slice-index', 'dart-ungang-shared-ps', '/AppleT8110DART.cpp')
```diff
  0xfffffe00097a1990: add sp, sp, #0x50
- 0xfffffe00097a1994: retabsppc 0xfffffe00097a17d4
+ 0xfffffe00097a3a44: retabsppc 0xfffffe00097a3884
```
##### `0xfffffe00097a19d0` → `0xfffffe00097a3a80` (72 → 72 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe00097a1aac: add sp, sp, #0x50
- 0xfffffe00097a1ab0: retabsppc 0xfffffe00097a19d4
+ 0xfffffe00097a3b60: retabsppc 0xfffffe00097a3a84
```
##### `0xfffffe00097a1b04` → `0xfffffe00097a3bb4` (25 → 25 instrs)
```diff
  0xfffffe00097a1b5c: ldp x22, x21, [sp], #0x30
- 0xfffffe00097a1b60: autibsppc 0xfffffe00097a1b04
+ 0xfffffe00097a3c10: autibsppc 0xfffffe00097a3bb4
```
##### `0xfffffe00097a1c84` → `0xfffffe00097a3d34` (255 → 255 instrs — refs: '_prepareForPowerDown', 'AppleT8110DART', '(%s) %s::%s: TLIMITs clamped. Client reset required!\n')
```diff
  0xfffffe00097a1fc8: add sp, sp, #0xb0
- 0xfffffe00097a1fcc: retabsppc 0xfffffe00097a1c88
+ 0xfffffe00097a407c: retabsppc 0xfffffe00097a3d38
```
##### `0xfffffe00097a2080` → `0xfffffe00097a4130` (28 → 28 instrs)
```diff
  0xfffffe00097a20e8: ldp x22, x21, [sp], #0x30
- 0xfffffe00097a20ec: retabsppc 0xfffffe00097a2084
+ 0xfffffe00097a419c: retabsppc 0xfffffe00097a4134
```
##### `0xfffffe00097a20f0` → `0xfffffe00097a41a0` (53 → 53 instrs)
```diff
  0xfffffe00097a21bc: ldp x20, x19, [sp], #0x20
- 0xfffffe00097a21c0: retabsppc 0xfffffe00097a20f4
+ 0xfffffe00097a4270: retabsppc 0xfffffe00097a41a4
```
##### `0xfffffe00097a21c4` → `0xfffffe00097a4274` (85 → 85 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe00097a22e0: add sp, sp, #0x50
- 0xfffffe00097a22e4: retabsppc 0xfffffe00097a21c8
+ 0xfffffe00097a4394: retabsppc 0xfffffe00097a4278
```
##### `0xfffffe00097a255c` → `0xfffffe00097a460c` (74 → 74 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe00097a2634: add sp, sp, #0x60
- 0xfffffe00097a2638: retabsppc 0xfffffe00097a2560
+ 0xfffffe00097a46e8: retabsppc 0xfffffe00097a4610
```
##### `0xfffffe00097a2684` → `0xfffffe00097a4734` (168 → 168 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe00097a28e0: add sp, sp, #0x60
- 0xfffffe00097a28e4: retabsppc 0xfffffe00097a2688
+ 0xfffffe00097a4994: retabsppc 0xfffffe00097a4738
```
##### `0xfffffe00097a2924` → `0xfffffe00097a49d4` (90 → 90 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe00097a2a54: add sp, sp, #0x50
- 0xfffffe00097a2a58: retabsppc 0xfffffe00097a2928
+ 0xfffffe00097a4b08: retabsppc 0xfffffe00097a49d8
```
##### `0xfffffe00097a2a8c` → `0xfffffe00097a4b3c` (109 → 109 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffe00097a2bc8: add sp, sp, #0x60
- 0xfffffe00097a2bcc: retabsppc 0xfffffe00097a2a90
+ 0xfffffe00097a4c7c: retabsppc 0xfffffe00097a4b40
```
##### `0xfffffe00097a2c40` → `0xfffffe00097a4cf0` (140 → 140 instrs — refs: 'AppleT8110DART.cpp', '"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d', '/AppleT8110DART.cpp')
```diff
  0xfffffe00097a2e10: add sp, sp, #0x60
- 0xfffffe00097a2e14: retabsppc 0xfffffe00097a2c44
+ 0xfffffe00097a4ec4: retabsppc 0xfffffe00097a4cf4
```
##### `0xfffffe00097a2e70` → `0xfffffe00097a4f20` (43 → 43 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffe00097a2ecc: add sp, sp, #0x30
- 0xfffffe00097a2ed0: retabsppc 0xfffffe00097a2e74
+ 0xfffffe00097a4f80: retabsppc 0xfffffe00097a4f24
```
##### `0xfffffe00097a2f30` → `0xfffffe00097a4fe0` (35 → 35 instrs)
```diff
  0xfffffe00097a2fb4: ldp x20, x19, [sp], #0x20
- 0xfffffe00097a2fb8: retabsppc 0xfffffe00097a2f34
+ 0xfffffe00097a5068: retabsppc 0xfffffe00097a4fe4
```
##### `0xfffffe00097a2fbc` → `0xfffffe00097a506c` (31 → 31 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe00097a300c: add sp, sp, #0x40
- 0xfffffe00097a3010: retabsppc 0xfffffe00097a2fc0
+ 0xfffffe00097a50c0: retabsppc 0xfffffe00097a5070
```
##### `0xfffffe00097a3038` → `0xfffffe00097a50e8` (154 → 154 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe00097a3268: add sp, sp, #0x50
- 0xfffffe00097a326c: retabsppc 0xfffffe00097a303c
+ 0xfffffe00097a531c: retabsppc 0xfffffe00097a50ec
```
##### `0xfffffe00097a33b4` → `0xfffffe00097a5464` (40 → 40 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe00097a341c: add sp, sp, #0x40
- 0xfffffe00097a3420: autibsppc 0xfffffe00097a33b8
+ 0xfffffe00097a54d0: autibsppc 0xfffffe00097a5468
```
##### `0xfffffe00097a3454` → `0xfffffe00097a5504` (144 → 144 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe00097a3610: add sp, sp, #0x90
- 0xfffffe00097a3614: retabsppc 0xfffffe00097a3458
+ 0xfffffe00097a56c4: retabsppc 0xfffffe00097a5508
```
##### `0xfffffe00097a36f8` → `0xfffffe00097a57a8` (177 → 177 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe00097a3914: add sp, sp, #0xa0
- 0xfffffe00097a3918: retabsppc 0xfffffe00097a36fc
+ 0xfffffe00097a59c8: retabsppc 0xfffffe00097a57ac
```
##### `0xfffffe00097a39bc` → `0xfffffe00097a5a6c` (189 → 189 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffe00097a3bb0: add sp, sp, #0xd0
- 0xfffffe00097a3bb4: retabsppc 0xfffffe00097a39c0
+ 0xfffffe00097a5c64: retabsppc 0xfffffe00097a5a70
```
##### `0xfffffe00097a3cb0` → `0xfffffe00097a5d60` (110 → 110 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe00097a3df0: add sp, sp, #0x60
- 0xfffffe00097a3df4: retabsppc 0xfffffe00097a3cb4
+ 0xfffffe00097a5ea4: retabsppc 0xfffffe00097a5d64
```
</details>

## `com.apple.driver.AudioSharedDARTMapperProxy` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe0007da9ad0` → `0xfffffe0007daa060`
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
| `0xfffffe000a94eb30` | `0xfffffe000a950e60` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a94eb84` | `0xfffffe000a950eb4` | `15 → 15` | `1` | — |
| `0xfffffe000a94ebc0` | `0xfffffe000a950ef0` | `15 → 15` | `1` | — |
| `0xfffffe000a94ebfc` | `0xfffffe000a950f2c` | `38 → 38` | `1` | — |
| `0xfffffe000a94ec94` | `0xfffffe000a950fc4` | `38 → 38` | `1` | — |
| `0xfffffe000a94ed2c` | `0xfffffe000a95105c` | `15 → 15` | `1` | — |
| `0xfffffe000a94ed90` | `0xfffffe000a9510c0` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a94eddc` | `0xfffffe000a95110c` | `28 → 28` | `1` | — |
| `0xfffffe000a94ee60` | `0xfffffe000a951190` | `24 → 24` | `1` | — |
| `0xfffffe000a94eec0` | `0xfffffe000a9511f0` | `24 → 24` | `1` | — |
| `0xfffffe000a94ef20` | `0xfffffe000a951250` | `156 → 156` | `1` | — |
| `0xfffffe000a94f190` | `0xfffffe000a9514c0` | `56 → 56` | `1` | — |
| `0xfffffe000a94f270` | `0xfffffe000a9515a0` | `106 → 106` | `1` | — |
| `0xfffffe000a94f418` | `0xfffffe000a951748` | `21 → 21` | `1` | — |
| `0xfffffe000a94f490` | `0xfffffe000a9517c0` | `21 → 21` | `1` | — |
| `0xfffffe000a94f4e4` | `0xfffffe000a951814` | `18 → 18` | `1` | — |
| `0xfffffe000a94f52c` | `0xfffffe000a95185c` | `15 → 15` | `1` | — |
| `0xfffffe000a94f570` | `0xfffffe000a9518a0` | `21 → 21` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a94f5d4` | `0xfffffe000a951904` | `7 → 7` | `1` | `/Library/Caches/com.apple.xbs/9DD2EDF3-46B9-4C98-9D11-A0FF7DA020…`, `/Library/Caches/com.apple.xbs/58AF0CA6-0167-4385-9E06-3D71E2FB31…` |
| `0xfffffe000a94f620` | `0xfffffe000a951950` | `51 → 51` | `1` | — |
| `0xfffffe000a94f6ec` | `0xfffffe000a951a1c` | `65 → 65` | `1` | — |
| `0xfffffe000a94fbdc` | `0xfffffe000a951f0c` | `230 → 230` | `1` | — |
| `0xfffffe000a9502e8` | `0xfffffe000a952618` | `210 → 210` | `1` | — |
| `0xfffffe000a950630` | `0xfffffe000a952960` | `210 → 210` | `1` | — |
| `0xfffffe000a950978` | `0xfffffe000a952ca8` | `22 → 22` | `1` | — |
| `0xfffffe000a9509d0` | `0xfffffe000a952d00` | `29 → 29` | `1` | — |
| `0xfffffe000a950a60` | `0xfffffe000a952d90` | `11 → 11` | `1` | — |
| `0xfffffe000a950a8c` | `0xfffffe000a952dbc` | `47 → 47` | `1` | — |
| `0xfffffe000a950b48` | `0xfffffe000a952e78` | `407 → 407` | `1` | — |
| `0xfffffe000a9511a4` | `0xfffffe000a9534d4` | `174 → 174` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a95145c` | `0xfffffe000a95378c` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9516ec` | `0xfffffe000a953a1c` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a951988` | `0xfffffe000a953cb8` | `139 → 139` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a951bb4` | `0xfffffe000a953ee4` | `152 → 152` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a951f20` | `0xfffffe000a954250` | `151 → 151` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a95217c` | `0xfffffe000a9544ac` | `170 → 170` | `1` | — |
| `0xfffffe000a952430` | `0xfffffe000a954760` | `95 → 95` | `1` | — |
| `0xfffffe000a9525ac` | `0xfffffe000a9548dc` | `115 → 115` | `1` | — |
| `0xfffffe000a952784` | `0xfffffe000a954ab4` | `93 → 93` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9528f8` | `0xfffffe000a954c28` | `102 → 102` | `1` | — |
| `0xfffffe000a952a90` | `0xfffffe000a954dc0` | `57 → 57` | `1` | — |
| `0xfffffe000a952b74` | `0xfffffe000a954ea4` | `285 → 285` | `1` | — |
| `0xfffffe000a952fe8` | `0xfffffe000a955318` | `145 → 145` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a95322c` | `0xfffffe000a95555c` | `90 → 90` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a9533a0` | `0xfffffe000a9556d0` | `142 → 142` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9535d8` | `0xfffffe000a955908` | `89 → 89` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a953748` | `0xfffffe000a955a78` | `64 → 64` | `1` | — |
| `0xfffffe000a953848` | `0xfffffe000a955b78` | `89 → 89` | `1` | — |
| `0xfffffe000a9539ac` | `0xfffffe000a955cdc` | `102 → 102` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a953b44` | `0xfffffe000a955e74` | `101 → 101` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a953cd8` | `0xfffffe000a956008` | `81 → 81` | `1` | — |
| `0xfffffe000a953f08` | `0xfffffe000a956238` | `26 → 26` | `1` | `started` |
| `0xfffffe000a953f70` | `0xfffffe000a9562a0` | `24 → 24` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a953fd0` | `0xfffffe000a956300` | `25 → 25` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a954034` | `0xfffffe000a956364` | `26 → 26` | `1` | `!((mExclaveCommsEndpoint) == nullptr)` |
| `0xfffffe000a95409c` | `0xfffffe000a9563cc` | `26 → 26` | `1` | `!((mWorkLoop) == nullptr)` |
| `0xfffffe000a954104` | `0xfffffe000a956434` | `26 → 26` | `1` | `!((provider) == nullptr)` |
| `0xfffffe000a95416c` | `0xfffffe000a95649c` | `26 → 26` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a9541d4` | `0xfffffe000a956504` | `26 → 26` | `1` | `ret = ret == 0 ` |

<details>
<summary><i>View normalized instruction diffs (top 40 of 59)</i></summary>

##### `0xfffffe000a94eb30` → `0xfffffe000a950e60` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a94eb74: ldp x29, x30, [sp], #0x10
- 0xfffffe000a94eb78: retabsppc 0xfffffe000a94eb34
+ 0xfffffe000a950ea8: retabsppc 0xfffffe000a950e64
```
##### `0xfffffe000a94eb84` → `0xfffffe000a950eb4` (15 → 15 instrs)
```diff
  0xfffffe000a94ebb8: ldp x29, x30, [sp], #0x10
- 0xfffffe000a94ebbc: retabsppc 0xfffffe000a94eb88
+ 0xfffffe000a950eec: retabsppc 0xfffffe000a950eb8
```
##### `0xfffffe000a94ebc0` → `0xfffffe000a950ef0` (15 → 15 instrs)
```diff
  0xfffffe000a94ebf4: ldp x29, x30, [sp], #0x10
- 0xfffffe000a94ebf8: retabsppc 0xfffffe000a94ebc4
+ 0xfffffe000a950f28: retabsppc 0xfffffe000a950ef4
```
##### `0xfffffe000a94ebfc` → `0xfffffe000a950f2c` (38 → 38 instrs)
```diff
  0xfffffe000a94ec88: ldp x20, x19, [sp], #0x20
- 0xfffffe000a94ec8c: autibsppc 0xfffffe000a94ec00
+ 0xfffffe000a950fbc: autibsppc 0xfffffe000a950f30
```
##### `0xfffffe000a94ec94` → `0xfffffe000a950fc4` (38 → 38 instrs)
```diff
  0xfffffe000a94ed20: ldp x20, x19, [sp], #0x20
- 0xfffffe000a94ed24: autibsppc 0xfffffe000a94ec98
+ 0xfffffe000a951054: autibsppc 0xfffffe000a950fc8
```
##### `0xfffffe000a94ed2c` → `0xfffffe000a95105c` (15 → 15 instrs)
```diff
  0xfffffe000a94ed5c: ldp x20, x19, [sp], #0x20
- 0xfffffe000a94ed60: autibsppc 0xfffffe000a94ed30
+ 0xfffffe000a951090: autibsppc 0xfffffe000a951060
```
##### `0xfffffe000a94ed90` → `0xfffffe000a9510c0` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a94edd4: ldp x29, x30, [sp], #0x10
- 0xfffffe000a94edd8: retabsppc 0xfffffe000a94ed94
+ 0xfffffe000a951108: retabsppc 0xfffffe000a9510c4
```
##### `0xfffffe000a94eddc` → `0xfffffe000a95110c` (28 → 28 instrs)
```diff
  0xfffffe000a94ee44: ldp x20, x19, [sp], #0x20
- 0xfffffe000a94ee48: retabsppc 0xfffffe000a94ede0
+ 0xfffffe000a951178: retabsppc 0xfffffe000a951110
```
##### `0xfffffe000a94ee60` → `0xfffffe000a951190` (24 → 24 instrs)
```diff
  0xfffffe000a94eeb8: ldp x20, x19, [sp], #0x20
- 0xfffffe000a94eebc: retabsppc 0xfffffe000a94ee64
+ 0xfffffe000a9511ec: retabsppc 0xfffffe000a951194
```
##### `0xfffffe000a94eec0` → `0xfffffe000a9511f0` (24 → 24 instrs)
```diff
  0xfffffe000a94ef18: ldp x20, x19, [sp], #0x20
- 0xfffffe000a94ef1c: retabsppc 0xfffffe000a94eec4
+ 0xfffffe000a95124c: retabsppc 0xfffffe000a9511f4
```
##### `0xfffffe000a94ef20` → `0xfffffe000a951250` (156 → 156 instrs)
```diff
  0xfffffe000a94f188: add sp, sp, #0x40
- 0xfffffe000a94f18c: retabsppc 0xfffffe000a94ef24
+ 0xfffffe000a9514bc: retabsppc 0xfffffe000a951254
```
##### `0xfffffe000a94f190` → `0xfffffe000a9514c0` (56 → 56 instrs)
```diff
  0xfffffe000a94f268: add sp, sp, #0xa0
- 0xfffffe000a94f26c: retabsppc 0xfffffe000a94f194
+ 0xfffffe000a95159c: retabsppc 0xfffffe000a9514c4
```
##### `0xfffffe000a94f270` → `0xfffffe000a9515a0` (106 → 106 instrs)
```diff
  0xfffffe000a94f3e8: add sp, sp, #0x70
- 0xfffffe000a94f3ec: retabsppc 0xfffffe000a94f274
+ 0xfffffe000a95171c: retabsppc 0xfffffe000a9515a4
```
##### `0xfffffe000a94f418` → `0xfffffe000a951748` (21 → 21 instrs)
```diff
  0xfffffe000a94f464: add sp, sp, #0x30
- 0xfffffe000a94f468: retabsppc 0xfffffe000a94f41c
+ 0xfffffe000a951798: retabsppc 0xfffffe000a95174c
```
##### `0xfffffe000a94f490` → `0xfffffe000a9517c0` (21 → 21 instrs)
```diff
  0xfffffe000a94f4dc: add sp, sp, #0x30
- 0xfffffe000a94f4e0: retabsppc 0xfffffe000a94f494
+ 0xfffffe000a951810: retabsppc 0xfffffe000a9517c4
```
##### `0xfffffe000a94f4e4` → `0xfffffe000a951814` (18 → 18 instrs)
```diff
  0xfffffe000a94f520: ldp x20, x19, [sp], #0x20
- 0xfffffe000a94f524: autibsppc 0xfffffe000a94f4e8
+ 0xfffffe000a951854: autibsppc 0xfffffe000a951818
```
##### `0xfffffe000a94f52c` → `0xfffffe000a95185c` (15 → 15 instrs)
```diff
  0xfffffe000a94f55c: ldp x20, x19, [sp], #0x20
- 0xfffffe000a94f560: autibsppc 0xfffffe000a94f530
+ 0xfffffe000a951890: autibsppc 0xfffffe000a951860
```
##### `0xfffffe000a94f570` → `0xfffffe000a9518a0` (21 → 21 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a94f5bc: ldp x29, x30, [sp], #0x10
- 0xfffffe000a94f5c0: retabsppc 0xfffffe000a94f574
+ 0xfffffe000a9518f0: retabsppc 0xfffffe000a9518a4
```
##### `0xfffffe000a94f5d4` → `0xfffffe000a951904` (7 → 7 instrs — refs: '/Library/Caches/com.apple.xbs/9DD2EDF3-46B9-4C98-9D11-A0FF7D', '/Library/Caches/com.apple.xbs/58AF0CA6-0167-4385-9E06-3D71E2')
```diff
  0xfffffe000a94f5d8: adrp x8, 0xfffffe0007daa000
- 0xfffffe000a94f5dc: add x8, x8, #0x1ca
+ 0xfffffe000a95190c: add x8, x8, #0x75a
```
##### `0xfffffe000a94f620` → `0xfffffe000a951950` (51 → 51 instrs)
```diff
  0xfffffe000a94f6e0: add sp, sp, #0xf0
- 0xfffffe000a94f6e4: retabsppc 0xfffffe000a94f624
+ 0xfffffe000a951a14: retabsppc 0xfffffe000a951954
```
##### `0xfffffe000a94f6ec` → `0xfffffe000a951a1c` (65 → 65 instrs)
```diff
  0xfffffe000a94f7e4: add sp, sp, #0x110
- 0xfffffe000a94f7e8: retabsppc 0xfffffe000a94f6f0
+ 0xfffffe000a951b18: retabsppc 0xfffffe000a951a20
```
##### `0xfffffe000a94fbdc` → `0xfffffe000a951f0c` (230 → 230 instrs)
```diff
  0xfffffe000a94ff64: add sp, sp, #0x150
- 0xfffffe000a94ff68: retabsppc 0xfffffe000a94fbe0
+ 0xfffffe000a952298: retabsppc 0xfffffe000a951f10
```
##### `0xfffffe000a9502e8` → `0xfffffe000a952618` (210 → 210 instrs)
```diff
  0xfffffe000a950620: add sp, sp, #0x130
- 0xfffffe000a950624: retabsppc 0xfffffe000a9502ec
+ 0xfffffe000a952954: retabsppc 0xfffffe000a95261c
```
##### `0xfffffe000a950630` → `0xfffffe000a952960` (210 → 210 instrs)
```diff
  0xfffffe000a950968: add sp, sp, #0x130
- 0xfffffe000a95096c: retabsppc 0xfffffe000a950634
+ 0xfffffe000a952c9c: retabsppc 0xfffffe000a952964
```
##### `0xfffffe000a950978` → `0xfffffe000a952ca8` (22 → 22 instrs)
```diff
  0xfffffe000a9509c8: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9509cc: retabsppc 0xfffffe000a95097c
+ 0xfffffe000a952cfc: retabsppc 0xfffffe000a952cac
```
##### `0xfffffe000a9509d0` → `0xfffffe000a952d00` (29 → 29 instrs)
```diff
  0xfffffe000a950a3c: ldp x22, x21, [sp], #0x30
- 0xfffffe000a950a40: retabsppc 0xfffffe000a9509d4
+ 0xfffffe000a952d70: retabsppc 0xfffffe000a952d04
```
##### `0xfffffe000a950a60` → `0xfffffe000a952d90` (11 → 11 instrs)
```diff
  0xfffffe000a950a84: add sp, sp, #0x20
- 0xfffffe000a950a88: retabsppc 0xfffffe000a950a64
+ 0xfffffe000a952db8: retabsppc 0xfffffe000a952d94
```
##### `0xfffffe000a950a8c` → `0xfffffe000a952dbc` (47 → 47 instrs)
```diff
  0xfffffe000a950b40: add sp, sp, #0x60
- 0xfffffe000a950b44: retabsppc 0xfffffe000a950a90
+ 0xfffffe000a952e74: retabsppc 0xfffffe000a952dc0
```
##### `0xfffffe000a950b48` → `0xfffffe000a952e78` (407 → 407 instrs)
```diff
  0xfffffe000a951170: add sp, sp, #0xf0
- 0xfffffe000a951174: retabsppc 0xfffffe000a950b4c
+ 0xfffffe000a9534a4: retabsppc 0xfffffe000a952e7c
```
##### `0xfffffe000a9511a4` → `0xfffffe000a9534d4` (174 → 174 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a951430: add sp, sp, #0x60
- 0xfffffe000a951434: retabsppc 0xfffffe000a9511a8
+ 0xfffffe000a953764: retabsppc 0xfffffe000a9534d8
```
##### `0xfffffe000a95145c` → `0xfffffe000a95378c` (164 → 164 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a9516c0: add sp, sp, #0x60
- 0xfffffe000a9516c4: retabsppc 0xfffffe000a951460
+ 0xfffffe000a9539f4: retabsppc 0xfffffe000a953790
```
##### `0xfffffe000a9516ec` → `0xfffffe000a953a1c` (164 → 164 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a951950: add sp, sp, #0x60
- 0xfffffe000a951954: retabsppc 0xfffffe000a9516f0
+ 0xfffffe000a953c84: retabsppc 0xfffffe000a953a20
```
##### `0xfffffe000a951988` → `0xfffffe000a953cb8` (139 → 139 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a951b48: add sp, sp, #0x120
- 0xfffffe000a951b4c: retabsppc 0xfffffe000a95198c
+ 0xfffffe000a953e7c: retabsppc 0xfffffe000a953cbc
```
##### `0xfffffe000a951bb4` → `0xfffffe000a953ee4` (152 → 152 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffe000a951dd0: add sp, sp, #0x130
- 0xfffffe000a951dd4: retabsppc 0xfffffe000a951bb8
+ 0xfffffe000a954104: retabsppc 0xfffffe000a953ee8
```
##### `0xfffffe000a951f20` → `0xfffffe000a954250` (151 → 151 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a952140: add sp, sp, #0x120
- 0xfffffe000a952144: retabsppc 0xfffffe000a951f24
+ 0xfffffe000a954474: retabsppc 0xfffffe000a954254
```
##### `0xfffffe000a95217c` → `0xfffffe000a9544ac` (170 → 170 instrs)
```diff
  0xfffffe000a952400: add sp, sp, #0x140
- 0xfffffe000a952404: retabsppc 0xfffffe000a952180
+ 0xfffffe000a954734: retabsppc 0xfffffe000a9544b0
```
##### `0xfffffe000a952430` → `0xfffffe000a954760` (95 → 95 instrs)
```diff
  0xfffffe000a952598: add sp, sp, #0xf0
- 0xfffffe000a95259c: retabsppc 0xfffffe000a952434
+ 0xfffffe000a9548cc: retabsppc 0xfffffe000a954764
```
##### `0xfffffe000a9525ac` → `0xfffffe000a9548dc` (115 → 115 instrs)
```diff
  0xfffffe000a95276c: add sp, sp, #0x160
- 0xfffffe000a952770: retabsppc 0xfffffe000a9525b0
+ 0xfffffe000a954aa0: retabsppc 0xfffffe000a9548e0
```
##### `0xfffffe000a952784` → `0xfffffe000a954ab4` (93 → 93 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a9528cc: add sp, sp, #0x120
- 0xfffffe000a9528d0: retabsppc 0xfffffe000a952788
+ 0xfffffe000a954c00: retabsppc 0xfffffe000a954ab8
```
##### `0xfffffe000a9528f8` → `0xfffffe000a954c28` (102 → 102 instrs)
```diff
  0xfffffe000a952a7c: add sp, sp, #0x110
- 0xfffffe000a952a80: retabsppc 0xfffffe000a9528fc
+ 0xfffffe000a954db0: retabsppc 0xfffffe000a954c2c
```
</details>

## `com.apple.driver.IODARTFamily` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe00079c93f0` → `0xfffffe00079c9860`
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
| `0xfffffe000a040f80` | `0xfffffe000a043040` | `280 → 280` | `7` | — |
| `0xfffffe000a04bc94` | `0xfffffe000a04dd54` | `375 → 375` | `4` | `callPlatformFunction`, `IODARTMapper`, `(%s) %s::%s: passed object %p is not IODARTVMAllocator\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a041e20` | `0xfffffe000a043ee0` | `30 → 30` | `2` | — |
| `0xfffffe000a046e50` | `0xfffffe000a048f10` | `95 → 95` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a047404` | `0xfffffe000a0494c4` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a047488` | `0xfffffe000a049548` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a047994` | `0xfffffe000a049a54` | `78 → 78` | `2` | `_iomdCacheReclaimStop`, `IODARTMapper`, `(%s) %s::%s: result=%d,_reclaimScheduled=%d\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a049f50` | `0xfffffe000a04c010` | `112 → 112` | `2` | `_iovmFree`, `IODARTMapper`, `(%s) %s::%s: free request at 0x%08x has different number of clie…`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a050474` | `0xfffffe000a052534` | `388 → 388` | `2` | `retrieveVMLimits`, `externalMethod`, `IODARTMapperClient`, `(%s) %s::%s: GetAllocations: no structure or descriptor\n` |
| `0xfffffe000a03ee00` | `0xfffffe000a040ec0` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a03ee54` | `0xfffffe000a040f14` | `17 → 17` | `1` | `dead-mappings` |
| `0xfffffe000a03eeb0` | `0xfffffe000a040f70` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a03ef34` | `0xfffffe000a040ff4` | `367 → 367` | `1` | `dart-options`, `smmu-options`, `manual-availability`, `relaxed-rw-protections`, +12 more |
| `0xfffffe000a03f4f0` | `0xfffffe000a0415b0` | `31 → 31` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a03f56c` | `0xfffffe000a04162c` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a03f6d0` | `0xfffffe000a041790` | `45 → 45` | `1` | — |
| `0xfffffe000a03f784` | `0xfffffe000a041844` | `13 → 13` | `1` | — |
| `0xfffffe000a03f7d4` | `0xfffffe000a041894` | `39 → 39` | `1` | — |
| `0xfffffe000a03f870` | `0xfffffe000a041930` | `60 → 60` | `1` | — |
| `0xfffffe000a03f960` | `0xfffffe000a041a20` | `39 → 39` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a03fa2c` | `0xfffffe000a041aec` | `209 → 209` | `1` | `pt-region-%d`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a03fd70` | `0xfffffe000a041e30` | `83 → 83` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a03febc` | `0xfffffe000a041f7c` | `77 → 77` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a03fff0` | `0xfffffe000a0420b0` | `109 → 109` | `1` | `%s(%d): L%u(%d) page table @ %p:\n`, `  %016llx`, `%s L%u(%d): %04X:`, `%s\n` |
| `0xfffffe000a0401a4` | `0xfffffe000a042264` | `50 → 50` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a04026c` | `0xfffffe000a04232c` | `648 → 648` | `1` | `real-time`, `l%u-tt-%u`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, +3 more |
| `0xfffffe000a040cd8` | `0xfffffe000a042d98` | `57 → 57` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a040e08` | `0xfffffe000a042ec8` | `43 → 43` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a040ed8` | `0xfffffe000a042f98` | `42 → 42` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0413e0` | `0xfffffe000a0434a0` | `40 → 40` | `1` | — |
| `0xfffffe000a041498` | `0xfffffe000a043558` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0415fc` | `0xfffffe000a0436bc` | `171 → 171` | `1` | `_errorHandlerUnregister`, `IODART`, `(%s) %s::%s: client_function=%p,%p clientObject=%p,%p clientOpti…`, `/IODART.cpp`, +1 more |
| `0xfffffe000a0418e4` | `0xfffffe000a0439a4` | `13 → 13` | `1` | — |
| `0xfffffe000a041918` | `0xfffffe000a0439d8` | `19 → 19` | `1` | — |
| `0xfffffe000a0419ec` | `0xfffffe000a043aac` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a041a40` | `0xfffffe000a043b00` | `14 → 14` | `1` | — |
| `0xfffffe000a041a78` | `0xfffffe000a043b38` | `14 → 14` | `1` | — |
| `0xfffffe000a041ac0` | `0xfffffe000a043b80` | `15 → 15` | `1` | — |
| `0xfffffe000a041b24` | `0xfffffe000a043be4` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a041b70` | `0xfffffe000a043c30` | `27 → 27` | `1` | — |
| `0xfffffe000a041bf0` | `0xfffffe000a043cb0` | `23 → 23` | `1` | — |
| `0xfffffe000a041c4c` | `0xfffffe000a043d0c` | `23 → 23` | `1` | — |
| `0xfffffe000a041ca8` | `0xfffffe000a043d68` | `27 → 27` | `1` | — |
| `0xfffffe000a041d14` | `0xfffffe000a043dd4` | `45 → 45` | `1` | — |
| `0xfffffe000a041dc8` | `0xfffffe000a043e88` | `22 → 22` | `1` | — |
| `0xfffffe000a041f68` | `0xfffffe000a044028` | `38 → 38` | `1` | `IODART`, `IODARTMapperNub` |
| `0xfffffe000a042000` | `0xfffffe000a0440c0` | `12 → 12` | `1` | — |
| `0xfffffe000a04204c` | `0xfffffe000a04410c` | `19 → 19` | `1` | `IODARTClient` |
| `0xfffffe000a0420a0` | `0xfffffe000a044160` | `14 → 14` | `1` | — |
| `0xfffffe000a0420d8` | `0xfffffe000a044198` | `14 → 14` | `1` | — |
| `0xfffffe000a042120` | `0xfffffe000a0441e0` | `15 → 15` | `1` | — |
| `0xfffffe000a042184` | `0xfffffe000a044244` | `19 → 19` | `1` | `IODARTClient` |
| `0xfffffe000a0421d0` | `0xfffffe000a044290` | `27 → 27` | `1` | — |
| `0xfffffe000a042250` | `0xfffffe000a044310` | `23 → 23` | `1` | — |
| `0xfffffe000a0422ac` | `0xfffffe000a04436c` | `23 → 23` | `1` | — |
| `0xfffffe000a042310` | `0xfffffe000a0443d0` | `33 → 33` | `1` | — |
| `0xfffffe000a042394` | `0xfffffe000a044454` | `77 → 77` | `1` | `destroyMapper` |
| `0xfffffe000a0424c8` | `0xfffffe000a044588` | `32 → 32` | `1` | — |
| `0xfffffe000a042548` | `0xfffffe000a044608` | `96 → 96` | `1` | `_mapClientBuffer`, `IODARTClient`, `(%s) %s::%s: descriptor map failed\n`, `/IODARTClient.cpp`, +1 more |
| `0xfffffe000a0426c8` | `0xfffffe000a044788` | `62 → 62` | `1` | — |
| … | … | … | … | _154 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 214)</i></summary>

##### `0xfffffe000a040f80` → `0xfffffe000a043040` (280 → 280 instrs)
```diff
  0xfffffe000a04102c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a041030: autibsppc 0xfffffe000a040f84
+ 0xfffffe000a0430f0: autibsppc 0xfffffe000a043044
  0xfffffe000a041078: ldp x26, x25, [sp], #0x50
- 0xfffffe000a04107c: autibsppc 0xfffffe000a040f84
+ 0xfffffe000a04313c: autibsppc 0xfffffe000a043044
  0xfffffe000a0410b0: ldp x26, x25, [sp], #0x50
- 0xfffffe000a0410b4: retabsppc 0xfffffe000a040f84
+ 0xfffffe000a043174: retabsppc 0xfffffe000a043044
  0xfffffe000a04119c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a0411a0: autibsppc 0xfffffe000a040f84
+ 0xfffffe000a043260: autibsppc 0xfffffe000a043044
  0xfffffe000a041270: ldp x26, x25, [sp], #0x50
- 0xfffffe000a041274: autibsppc 0xfffffe000a040f84
+ 0xfffffe000a043334: autibsppc 0xfffffe000a043044
  0xfffffe000a041318: ldp x26, x25, [sp], #0x50
- 0xfffffe000a04131c: autibsppc 0xfffffe000a040f84
+ 0xfffffe000a0433dc: autibsppc 0xfffffe000a043044
  0xfffffe000a0413cc: ldp x26, x25, [sp], #0x50
- 0xfffffe000a0413d0: autibsppc 0xfffffe000a040f84
+ 0xfffffe000a043490: autibsppc 0xfffffe000a043044
```
##### `0xfffffe000a04bc94` → `0xfffffe000a04dd54` (375 → 375 instrs — refs: 'callPlatformFunction', 'IODARTMapper', '(%s) %s::%s: passed object %p is not IODARTVMAllocator\n')
```diff
  0xfffffe000a04bef8: add sp, sp, #0x90
- 0xfffffe000a04befc: autibsppc 0xfffffe000a04bc98
+ 0xfffffe000a04dfbc: autibsppc 0xfffffe000a04dd58
  0xfffffe000a04bf90: add sp, sp, #0x90
- 0xfffffe000a04bf94: autibsppc 0xfffffe000a04bc98
+ 0xfffffe000a04e054: autibsppc 0xfffffe000a04dd58
  0xfffffe000a04c09c: add sp, sp, #0x90
- 0xfffffe000a04c0a0: retabsppc 0xfffffe000a04bc98
+ 0xfffffe000a04e160: retabsppc 0xfffffe000a04dd58
  0xfffffe000a04c0e0: add sp, sp, #0x90
- 0xfffffe000a04c0e4: autibsppc 0xfffffe000a04bc98
+ 0xfffffe000a04e1a4: autibsppc 0xfffffe000a04dd58
```
##### `0xfffffe000a041e20` → `0xfffffe000a043ee0` (30 → 30 instrs)
```diff
  0xfffffe000a041e58: ldp x22, x21, [sp], #0x30
- 0xfffffe000a041e5c: retabsppc 0xfffffe000a041e24
+ 0xfffffe000a043f1c: retabsppc 0xfffffe000a043ee4
  0xfffffe000a041e84: ldp x22, x21, [sp], #0x30
- 0xfffffe000a041e88: autibsppc 0xfffffe000a041e24
+ 0xfffffe000a043f48: autibsppc 0xfffffe000a043ee4
```
##### `0xfffffe000a046e50` → `0xfffffe000a048f10` (95 → 95 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a046e9c: add sp, sp, #0x40
- 0xfffffe000a046ea0: retabsppc 0xfffffe000a046e54
+ 0xfffffe000a048f60: retabsppc 0xfffffe000a048f14
  0xfffffe000a046f68: add sp, sp, #0x40
- 0xfffffe000a046f6c: autibsppc 0xfffffe000a046e54
+ 0xfffffe000a04902c: autibsppc 0xfffffe000a048f14
```
##### `0xfffffe000a047404` → `0xfffffe000a0494c4` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a047448: add sp, sp, #0x40
- 0xfffffe000a04744c: autibsppc 0xfffffe000a047408
+ 0xfffffe000a04950c: autibsppc 0xfffffe000a0494c8
  0xfffffe000a04745c: add sp, sp, #0x40
- 0xfffffe000a047460: retabsppc 0xfffffe000a047408
+ 0xfffffe000a049520: retabsppc 0xfffffe000a0494c8
```
##### `0xfffffe000a047488` → `0xfffffe000a049548` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0474cc: add sp, sp, #0x40
- 0xfffffe000a0474d0: autibsppc 0xfffffe000a04748c
+ 0xfffffe000a049590: autibsppc 0xfffffe000a04954c
  0xfffffe000a0474e0: add sp, sp, #0x40
- 0xfffffe000a0474e4: retabsppc 0xfffffe000a04748c
+ 0xfffffe000a0495a4: retabsppc 0xfffffe000a04954c
```
##### `0xfffffe000a047994` → `0xfffffe000a049a54` (78 → 78 instrs — refs: '_iomdCacheReclaimStop', 'IODARTMapper', '(%s) %s::%s: result=%d,_reclaimScheduled=%d\n')
```diff
  0xfffffe000a047a5c: add sp, sp, #0x50
- 0xfffffe000a047a60: retabsppc 0xfffffe000a047998
+ 0xfffffe000a049b20: retabsppc 0xfffffe000a049a58
  0xfffffe000a047a9c: add sp, sp, #0x50
- 0xfffffe000a047aa0: autibsppc 0xfffffe000a047998
+ 0xfffffe000a049b60: autibsppc 0xfffffe000a049a58
```
##### `0xfffffe000a049f50` → `0xfffffe000a04c010` (112 → 112 instrs — refs: '_iovmFree', 'IODARTMapper', '(%s) %s::%s: free request at 0x%08x has different number of ')
```diff
  0xfffffe000a04a028: add sp, sp, #0xa0
- 0xfffffe000a04a02c: autibsppc 0xfffffe000a049f54
+ 0xfffffe000a04c0ec: autibsppc 0xfffffe000a04c014
  0xfffffe000a04a0e4: add sp, sp, #0xa0
- 0xfffffe000a04a0e8: retabsppc 0xfffffe000a049f54
+ 0xfffffe000a04c1a8: retabsppc 0xfffffe000a04c014
```
##### `0xfffffe000a050474` → `0xfffffe000a052534` (388 → 388 instrs — refs: 'retrieveVMLimits', 'externalMethod', 'IODARTMapperClient')
```diff
  0xfffffe000a050890: add sp, sp, #0xa0
- 0xfffffe000a050894: autibsppc 0xfffffe000a050478
+ 0xfffffe000a052954: autibsppc 0xfffffe000a052538
  0xfffffe000a0508dc: add sp, sp, #0xa0
- 0xfffffe000a0508e0: retabsppc 0xfffffe000a050478
+ 0xfffffe000a0529a0: retabsppc 0xfffffe000a052538
```
##### `0xfffffe000a03ee00` → `0xfffffe000a040ec0` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a03ee44: ldp x29, x30, [sp], #0x10
- 0xfffffe000a03ee48: retabsppc 0xfffffe000a03ee04
+ 0xfffffe000a040f08: retabsppc 0xfffffe000a040ec4
```
##### `0xfffffe000a03ee54` → `0xfffffe000a040f14` (17 → 17 instrs — refs: 'dead-mappings')
```diff
  0xfffffe000a03ee90: ldp x29, x30, [sp], #0x10
- 0xfffffe000a03ee94: retabsppc 0xfffffe000a03ee58
+ 0xfffffe000a040f54: retabsppc 0xfffffe000a040f18
```
##### `0xfffffe000a03eeb0` → `0xfffffe000a040f70` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a03eef4: ldp x29, x30, [sp], #0x10
- 0xfffffe000a03eef8: retabsppc 0xfffffe000a03eeb4
+ 0xfffffe000a040fb8: retabsppc 0xfffffe000a040f74
```
##### `0xfffffe000a03ef34` → `0xfffffe000a040ff4` (367 → 367 instrs — refs: 'dart-options', 'smmu-options', 'manual-availability')
```diff
  0xfffffe000a03f444: add sp, sp, #0x60
- 0xfffffe000a03f448: retabsppc 0xfffffe000a03ef38
+ 0xfffffe000a041508: retabsppc 0xfffffe000a040ff8
```
##### `0xfffffe000a03f4f0` → `0xfffffe000a0415b0` (31 → 31 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a03f534: add sp, sp, #0x30
- 0xfffffe000a03f538: retabsppc 0xfffffe000a03f4f4
+ 0xfffffe000a0415f8: retabsppc 0xfffffe000a0415b4
```
##### `0xfffffe000a03f56c` → `0xfffffe000a04162c` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a03f698: add sp, sp, #0x50
- 0xfffffe000a03f69c: autibsppc 0xfffffe000a03f570
+ 0xfffffe000a04175c: autibsppc 0xfffffe000a041630
```
##### `0xfffffe000a03f6d0` → `0xfffffe000a041790` (45 → 45 instrs)
```diff
  0xfffffe000a03f77c: ldp x22, x21, [sp], #0x30
- 0xfffffe000a03f780: retabsppc 0xfffffe000a03f6d4
+ 0xfffffe000a041840: retabsppc 0xfffffe000a041794
```
##### `0xfffffe000a03f784` → `0xfffffe000a041844` (13 → 13 instrs)
```diff
  0xfffffe000a03f7b0: ldp x20, x19, [sp], #0x20
- 0xfffffe000a03f7b4: retabsppc 0xfffffe000a03f788
+ 0xfffffe000a041874: retabsppc 0xfffffe000a041848
```
##### `0xfffffe000a03f7d4` → `0xfffffe000a041894` (39 → 39 instrs)
```diff
  0xfffffe000a03f864: ldp x22, x21, [sp], #0x30
- 0xfffffe000a03f868: autibsppc 0xfffffe000a03f7d4
+ 0xfffffe000a041928: autibsppc 0xfffffe000a041894
```
##### `0xfffffe000a03f870` → `0xfffffe000a041930` (60 → 60 instrs)
```diff
  0xfffffe000a03f958: ldp x22, x21, [sp], #0x30
- 0xfffffe000a03f95c: retabsppc 0xfffffe000a03f874
+ 0xfffffe000a041a1c: retabsppc 0xfffffe000a041934
```
##### `0xfffffe000a03f960` → `0xfffffe000a041a20` (39 → 39 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a03f9d0: add sp, sp, #0x40
- 0xfffffe000a03f9d4: retabsppc 0xfffffe000a03f964
+ 0xfffffe000a041a94: retabsppc 0xfffffe000a041a24
```
##### `0xfffffe000a03fa2c` → `0xfffffe000a041aec` (209 → 209 instrs — refs: 'pt-region-%d', '/IODART.cpp', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a03fcd4: add sp, sp, #0x110
- 0xfffffe000a03fcd8: retabsppc 0xfffffe000a03fa30
+ 0xfffffe000a041d98: retabsppc 0xfffffe000a041af0
```
##### `0xfffffe000a03fd70` → `0xfffffe000a041e30` (83 → 83 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a03fe84: add sp, sp, #0x30
- 0xfffffe000a03fe88: retabsppc 0xfffffe000a03fd74
+ 0xfffffe000a041f48: retabsppc 0xfffffe000a041e34
```
##### `0xfffffe000a03febc` → `0xfffffe000a041f7c` (77 → 77 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a03ff94: add sp, sp, #0x70
- 0xfffffe000a03ff98: retabsppc 0xfffffe000a03fec0
+ 0xfffffe000a042058: retabsppc 0xfffffe000a041f80
```
##### `0xfffffe000a03fff0` → `0xfffffe000a0420b0` (109 → 109 instrs — refs: '%s(%d): L%u(%d) page table @ %p:\n', '  %016llx', '%s L%u(%d): %04X:')
```diff
  0xfffffe000a0400b8: add sp, sp, #0x1a0
- 0xfffffe000a0400bc: retabsppc 0xfffffe000a03fff4
+ 0xfffffe000a04217c: retabsppc 0xfffffe000a0420b4
```
##### `0xfffffe000a0401a4` → `0xfffffe000a042264` (50 → 50 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a04021c: add sp, sp, #0x30
- 0xfffffe000a040220: retabsppc 0xfffffe000a0401a8
+ 0xfffffe000a0422e0: retabsppc 0xfffffe000a042268
```
##### `0xfffffe000a04026c` → `0xfffffe000a04232c` (648 → 648 instrs — refs: 'real-time', 'l%u-tt-%u', '/IODART.cpp')
```diff
  0xfffffe000a040bc0: add sp, sp, #0x130
- 0xfffffe000a040bc4: retabsppc 0xfffffe000a040270
+ 0xfffffe000a042c84: retabsppc 0xfffffe000a042330
```
##### `0xfffffe000a040cd8` → `0xfffffe000a042d98` (57 → 57 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a040d6c: add sp, sp, #0x30
- 0xfffffe000a040d70: retabsppc 0xfffffe000a040cdc
+ 0xfffffe000a042e30: retabsppc 0xfffffe000a042d9c
```
##### `0xfffffe000a040e08` → `0xfffffe000a042ec8` (43 → 43 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a040e88: add sp, sp, #0x40
- 0xfffffe000a040e8c: retabsppc 0xfffffe000a040e0c
+ 0xfffffe000a042f4c: retabsppc 0xfffffe000a042ecc
```
##### `0xfffffe000a040ed8` → `0xfffffe000a042f98` (42 → 42 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a040f48: add sp, sp, #0x40
- 0xfffffe000a040f4c: autibsppc 0xfffffe000a040edc
+ 0xfffffe000a04300c: autibsppc 0xfffffe000a042f9c
```
##### `0xfffffe000a0413e0` → `0xfffffe000a0434a0` (40 → 40 instrs)
```diff
  0xfffffe000a041478: ldp x24, x23, [sp], #0x40
- 0xfffffe000a04147c: retabsppc 0xfffffe000a0413e4
+ 0xfffffe000a04353c: retabsppc 0xfffffe000a0434a4
```
##### `0xfffffe000a041498` → `0xfffffe000a043558` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0415d0: add sp, sp, #0x70
- 0xfffffe000a0415d4: retabsppc 0xfffffe000a04149c
+ 0xfffffe000a043694: retabsppc 0xfffffe000a04355c
```
##### `0xfffffe000a0415fc` → `0xfffffe000a0436bc` (171 → 171 instrs — refs: '_errorHandlerUnregister', 'IODART', '(%s) %s::%s: client_function=%p,%p clientObject=%p,%p client')
```diff
  0xfffffe000a04186c: add sp, sp, #0xd0
- 0xfffffe000a041870: retabsppc 0xfffffe000a041600
+ 0xfffffe000a043930: retabsppc 0xfffffe000a0436c0
```
##### `0xfffffe000a0418e4` → `0xfffffe000a0439a4` (13 → 13 instrs)
```diff
  0xfffffe000a041910: add sp, sp, #0x20
- 0xfffffe000a041914: retabsppc 0xfffffe000a0418e8
+ 0xfffffe000a0439d4: retabsppc 0xfffffe000a0439a8
```
##### `0xfffffe000a041918` → `0xfffffe000a0439d8` (19 → 19 instrs)
```diff
  0xfffffe000a04195c: ldp x20, x19, [sp], #0x20
- 0xfffffe000a041960: retabsppc 0xfffffe000a04191c
+ 0xfffffe000a043a20: retabsppc 0xfffffe000a0439dc
```
##### `0xfffffe000a0419ec` → `0xfffffe000a043aac` (19 → 19 instrs — refs: 'IODARTMapperNub')
```diff
  0xfffffe000a041a30: ldp x29, x30, [sp], #0x10
- 0xfffffe000a041a34: retabsppc 0xfffffe000a0419f0
+ 0xfffffe000a043af4: retabsppc 0xfffffe000a043ab0
```
##### `0xfffffe000a041a40` → `0xfffffe000a043b00` (14 → 14 instrs)
```diff
  0xfffffe000a041a70: ldp x29, x30, [sp], #0x10
- 0xfffffe000a041a74: retabsppc 0xfffffe000a041a44
+ 0xfffffe000a043b34: retabsppc 0xfffffe000a043b04
```
##### `0xfffffe000a041a78` → `0xfffffe000a043b38` (14 → 14 instrs)
```diff
  0xfffffe000a041aa8: ldp x29, x30, [sp], #0x10
- 0xfffffe000a041aac: retabsppc 0xfffffe000a041a7c
+ 0xfffffe000a043b6c: retabsppc 0xfffffe000a043b3c
```
##### `0xfffffe000a041ac0` → `0xfffffe000a043b80` (15 → 15 instrs)
```diff
  0xfffffe000a041af0: ldp x20, x19, [sp], #0x20
- 0xfffffe000a041af4: autibsppc 0xfffffe000a041ac4
+ 0xfffffe000a043bb4: autibsppc 0xfffffe000a043b84
```
##### `0xfffffe000a041b24` → `0xfffffe000a043be4` (19 → 19 instrs — refs: 'IODARTMapperNub')
```diff
  0xfffffe000a041b68: ldp x29, x30, [sp], #0x10
- 0xfffffe000a041b6c: retabsppc 0xfffffe000a041b28
+ 0xfffffe000a043c2c: retabsppc 0xfffffe000a043be8
```
##### `0xfffffe000a041b70` → `0xfffffe000a043c30` (27 → 27 instrs)
```diff
  0xfffffe000a041bd4: ldp x20, x19, [sp], #0x20
- 0xfffffe000a041bd8: retabsppc 0xfffffe000a041b74
+ 0xfffffe000a043c98: retabsppc 0xfffffe000a043c34
```
</details>
