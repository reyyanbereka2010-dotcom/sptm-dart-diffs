# DART High-Level Diff: 27.3 (24C69) → 27.4 beta (24D5036h)

## Kext Overview

| Kext | Status | Functions (Old → New) | Changed / Added / Removed | Strings (+/-) |
| :--- | :--- | :---: | :---: | :---: |
| `com.apple.driver.AppleGen3DART` | `changed` | `187 → 187` | `93 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.AudioSharedDARTMapperProxy` | `changed` | `157 → 157` | `58 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.IODARTFamily` | `changed` | `398 → 398` | `214 / +0 / -0` | `+0 / -0` |

## `com.apple.driver.AppleGen3DART` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe0007479eb0` → `0xfffffe000748dc10`
- **Semantic Strings**: `226` → `226` (+0 / -0)

### Section Deltas

| Section | Old Size | New Size | Delta |
| :--- | ---: | ---: | ---: |
| `__TEXT.__const` | `0x70` (112) | `0x70` (112) | `0` |
| `__TEXT.__cstring` | `0x29fd` (10749) | `0x29fd` (10749) | `0` |
| `__TEXT_EXEC.__text` | `0xcb44` (52036) | `0xcb44` (52036) | `0` |
| `__TEXT_EXEC.__auth_stubs` | `0x450` (1104) | `0x450` (1104) | `0` |
| `__DATA.__data` | `0xc8` (200) | `0xc8` (200) | `0` |
| `__DATA.__common` | `0x68` (104) | `0x68` (104) | `0` |
| `__DATA_CONST.__mod_init_func` | `0x10` (16) | `0x10` (16) | `0` |
| `__DATA_CONST.__mod_term_func` | `0x10` (16) | `0x10` (16) | `0` |
| `__DATA_CONST.__const` | `0x8b8` (2232) | `0x8b8` (2232) | `0` |
| `__DATA_CONST.__kalloc_type` | `0x4c0` (1216) | `0x4c0` (1216) | `0` |
| `__DATA_CONST.__kalloc_var` | `0x3c0` (960) | `0x3c0` (960) | `0` |
| `__DATA_CONST.__auth_got` | `0x228` (552) | `0x228` (552) | `0` |
| `__DATA_CONST.__got` | `0x48` (72) | `0x48` (72) | `0` |
| `__DATA_CONST.__auth_ptr` | `0x8` (8) | `0x8` (8) | `0` |

### String Deltas

_No semantic string changes._
### Function Diff

- **Functions**: `187` → `187` (`identical=94`, `changed=93`, `added=0`, `removed=0`)

#### Changed Functions

| Old VA | New VA | Instrs (Old → New) | Changed Ops | Referenced Strings |
| :--- | :--- | :---: | ---: | :--- |
| `0xfffffe0008d366e0` | `0xfffffe0008dd94d0` | `69 → 69` | `2` | — |
| `0xfffffe0008d38854` | `0xfffffe0008ddb644` | `99 → 99` | `2` | `_interruptAction`, `AppleGen3DART`, `(%s) %s::%s: DART interrupt while dirty shutdown is in progress\…`, `(%s) %s::%s: Spurious DART/SMMU interrupt: interrupt index %d\n` |
| `0xfffffe0008d390f8` | `0xfffffe0008ddbee8` | `415 → 415` | `2` | `SMMU`, `DART`, ` after shutdown`, `_fatalException`, +28 more |
| `0xfffffe0008d3a9bc` | `0xfffffe0008ddd7ac` | `28 → 28` | `2` | — |
| `0xfffffe0008d3e16c` | `0xfffffe0008de0f5c` | `698 → 698` | `2` | `AppleHxDARTSPTM.cpp`, `"dart (%s): remapping allowed only for read-only mapping, iova %…`, `"dart (%s): map_idx oob %zu" @%s:%d`, `"dart (%s): pa %#llx len %#lx wraps around" @%s:%d`, +8 more |
| `0xfffffe0008d32ff0` | `0xfffffe0008dd5de0` | `19 → 19` | `1` | `AppleGen3DART` |
| `0xfffffe0008d33044` | `0xfffffe0008dd5e34` | `14 → 14` | `1` | — |
| `0xfffffe0008d3307c` | `0xfffffe0008dd5e6c` | `14 → 14` | `1` | — |
| `0xfffffe0008d330c4` | `0xfffffe0008dd5eb4` | `15 → 15` | `1` | — |
| `0xfffffe0008d33128` | `0xfffffe0008dd5f18` | `19 → 19` | `1` | `AppleGen3DART` |
| `0xfffffe0008d33174` | `0xfffffe0008dd5f64` | `27 → 27` | `1` | — |
| `0xfffffe0008d331f4` | `0xfffffe0008dd5fe4` | `23 → 23` | `1` | — |
| `0xfffffe0008d33250` | `0xfffffe0008dd6040` | `23 → 23` | `1` | — |
| `0xfffffe0008d332ac` | `0xfffffe0008dd609c` | `539 → 539` | `1` | `start`, `AppleGen3DART`, `(%s) %s::%s: Full state capture log option ignored -- requires l…`, `dart-id`, +10 more |
| `0xfffffe0008d33b18` | `0xfffffe0008dd6908` | `763 → 763` | `1` | `sids`, `bypass`, `bypass-address`, `pio-granularity`, +46 more |
| `0xfffffe0008d34704` | `0xfffffe0008dd74f4` | `1295 → 1295` | `1` | `protection-granularity`, `vm-size`, `vm-base`, `vm-alignment`, +20 more |
| `0xfffffe0008d35b40` | `0xfffffe0008dd8930` | `74 → 74` | `1` | `_dartSetupInstance`, ` %s completed for %s instance %d`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d35c68` | `0xfffffe0008dd8a58` | `42 → 42` | `1` | `_smmuSetup`, ` %s completed for %s`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d35d10` | `0xfffffe0008dd8b00` | `96 → 96` | `1` | `_smmuSetupInstance`, ` %s completed for %s instance %d`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d35e90` | `0xfffffe0008dd8c80` | `501 → 501` | `1` | `dual-vc-llt-workaround-%d`, `filter-data-instance-%d`, `dapf-instance-%d`, `allow-dram-apf-slices-%d`, +8 more |
| `0xfffffe0008d36678` | `0xfffffe0008dd9468` | `26 → 26` | `1` | — |
| `0xfffffe0008d367f4` | `0xfffffe0008dd95e4` | `65 → 65` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d368f8` | `0xfffffe0008dd96e8` | `29 → 29` | `1` | — |
| `0xfffffe0008d3696c` | `0xfffffe0008dd975c` | `50 → 50` | `1` | — |
| `0xfffffe0008d36a34` | `0xfffffe0008dd9824` | `80 → 80` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d36e74` | `0xfffffe0008dd9c64` | `64 → 64` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d36f74` | `0xfffffe0008dd9d64` | `140 → 140` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d371a4` | `0xfffffe0008dd9f94` | `85 → 85` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d372f8` | `0xfffffe0008dda0e8` | `65 → 65` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0008d373fc` | `0xfffffe0008dda1ec` | `113 → 113` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleGen3DART.cpp`, `"%s: failed to create dynamic SID %u for mapper %p: 0x%x" @%s:%d` |
| `0xfffffe0008d375c0` | `0xfffffe0008dda3b0` | `142 → 142` | `1` | `AppleGen3DART.cpp`, `"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffe0008d37814` | `0xfffffe0008dda604` | `35 → 35` | `1` | — |
| `0xfffffe0008d378a0` | `0xfffffe0008dda690` | `23 → 23` | `1` | — |
| `0xfffffe0008d378fc` | `0xfffffe0008dda6ec` | `123 → 123` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d37ae8` | `0xfffffe0008dda8d8` | `43 → 43` | `1` | — |
| `0xfffffe0008d37b94` | `0xfffffe0008dda984` | `26 → 26` | `1` | — |
| `0xfffffe0008d37bfc` | `0xfffffe0008dda9ec` | `143 → 143` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0008d37e98` | `0xfffffe0008ddac88` | `176 → 176` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0008d38158` | `0xfffffe0008ddaf48` | `190 → 190` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleGen3DART.cpp`, `(%s) %s:%u: VERIFY failed`, +2 more |
| `0xfffffe0008d38450` | `0xfffffe0008ddb240` | `109 → 109` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0008d38604` | `0xfffffe0008ddb3f4` | `65 → 65` | `1` | — |
| `0xfffffe0008d38728` | `0xfffffe0008ddb518` | `75 → 75` | `1` | `%s-%d`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d389e8` | `0xfffffe0008ddb7d8` | `62 → 62` | `1` | — |
| `0xfffffe0008d38ae0` | `0xfffffe0008ddb8d0` | `114 → 114` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleGen3DART.cpp`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0008d38ca8` | `0xfffffe0008ddba98` | `215 → 215` | `1` | `AppleGen3DART.cpp`, `"%s (%p): Segment table changed: md %p page %#x segmentRefs[%#ll…`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffe0008d3900c` | `0xfffffe0008ddbdfc` | `59 → 59` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d39774` | `0xfffffe0008ddc564` | `255 → 255` | `1` | `read`, `write`, ` after shutdown`, ` when unavailable`, +11 more |
| `0xfffffe0008d39bb0` | `0xfffffe0008ddc9a0` | `304 → 304` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d3a070` | `0xfffffe0008ddce60` | `231 → 231` | `1` | — |
| `0xfffffe0008d3a40c` | `0xfffffe0008ddd1fc` | `55 → 55` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d3a4e8` | `0xfffffe0008ddd2d8` | `55 → 55` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d3a5c4` | `0xfffffe0008ddd3b4` | `175 → 175` | `1` | `_handleInterrupt`, `AppleGen3DART`, `(%s) %s::%s: DART interrupt while disabled by the client\n` |
| `0xfffffe0008d3a88c` | `0xfffffe0008ddd67c` | `29 → 29` | `1` | — |
| `0xfffffe0008d3a900` | `0xfffffe0008ddd6f0` | `47 → 47` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d3aa2c` | `0xfffffe0008ddd81c` | `97 → 97` | `1` | — |
| `0xfffffe0008d3abc0` | `0xfffffe0008ddd9b0` | `123 → 123` | `1` | — |
| `0xfffffe0008d3adac` | `0xfffffe0008dddb9c` | `86 → 86` | `1` | — |
| `0xfffffe0008d3af04` | `0xfffffe0008dddcf4` | `644 → 644` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d3b91c` | `0xfffffe0008dde70c` | `170 → 170` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleGen3DART.cpp` |
| `0xfffffe0008d3bbc4` | `0xfffffe0008dde9b4` | `44 → 44` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| … | … | … | … | _33 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 93)</i></summary>

##### `0xfffffe0008d366e0` → `0xfffffe0008dd94d0` (69 → 69 instrs)
```diff
  0xfffffe0008d3672c: ldp x22, x21, [sp], #0x30
- 0xfffffe0008d36730: autibsppc 0xfffffe0008d366e4
+ 0xfffffe0008dd9520: autibsppc 0xfffffe0008dd94d4
  0xfffffe0008d367e4: ldp x22, x21, [sp], #0x30
- 0xfffffe0008d367e8: retabsppc 0xfffffe0008d366e4
+ 0xfffffe0008dd95d8: retabsppc 0xfffffe0008dd94d4
```
##### `0xfffffe0008d38854` → `0xfffffe0008ddb644` (99 → 99 instrs — refs: '_interruptAction', 'AppleGen3DART', '(%s) %s::%s: DART interrupt while dirty shutdown is in progr')
```diff
  0xfffffe0008d3897c: add sp, sp, #0x50
- 0xfffffe0008d38980: retabsppc 0xfffffe0008d38858
+ 0xfffffe0008ddb770: retabsppc 0xfffffe0008ddb648
  0xfffffe0008d389c8: add sp, sp, #0x50
- 0xfffffe0008d389cc: autibsppc 0xfffffe0008d38858
+ 0xfffffe0008ddb7bc: autibsppc 0xfffffe0008ddb648
```
##### `0xfffffe0008d390f8` → `0xfffffe0008ddbee8` (415 → 415 instrs — refs: 'SMMU', 'DART', ' after shutdown')
```diff
  0xfffffe0008d39424: add sp, sp, #0xc0
- 0xfffffe0008d39428: retabsppc 0xfffffe0008d390fc
+ 0xfffffe0008ddc218: retabsppc 0xfffffe0008ddbeec
  0xfffffe0008d3945c: ldrsw x16, [x17, x16, lsl #2]
- 0xfffffe0008d39460: adr x17, 0xfffffe0008d39460
+ 0xfffffe0008ddc250: adr x17, 0xfffffe0008ddc250
```
##### `0xfffffe0008d3a9bc` → `0xfffffe0008ddd7ac` (28 → 28 instrs)
```diff
  0xfffffe0008d3aa14: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d3aa18: autibsppc 0xfffffe0008d3a9c0
+ 0xfffffe0008ddd808: autibsppc 0xfffffe0008ddd7b0
  0xfffffe0008d3aa24: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d3aa28: retabsppc 0xfffffe0008d3a9c0
+ 0xfffffe0008ddd818: retabsppc 0xfffffe0008ddd7b0
```
##### `0xfffffe0008d3e16c` → `0xfffffe0008de0f5c` (698 → 698 instrs — refs: 'AppleHxDARTSPTM.cpp', '"dart (%s): remapping allowed only for read-only mapping, io', '"dart (%s): map_idx oob %zu" @%s:%d')
```diff
  0xfffffe0008d3e1c8: add sp, sp, #0x140
- 0xfffffe0008d3e1cc: autibsppc 0xfffffe0008d3e170
+ 0xfffffe0008de0fbc: autibsppc 0xfffffe0008de0f60
  0xfffffe0008d3e298: add sp, sp, #0x140
- 0xfffffe0008d3e29c: retabsppc 0xfffffe0008d3e170
+ 0xfffffe0008de108c: retabsppc 0xfffffe0008de0f60
```
##### `0xfffffe0008d32ff0` → `0xfffffe0008dd5de0` (19 → 19 instrs — refs: 'AppleGen3DART')
```diff
  0xfffffe0008d33034: ldp x29, x30, [sp], #0x10
- 0xfffffe0008d33038: retabsppc 0xfffffe0008d32ff4
+ 0xfffffe0008dd5e28: retabsppc 0xfffffe0008dd5de4
```
##### `0xfffffe0008d33044` → `0xfffffe0008dd5e34` (14 → 14 instrs)
```diff
  0xfffffe0008d33074: ldp x29, x30, [sp], #0x10
- 0xfffffe0008d33078: retabsppc 0xfffffe0008d33048
+ 0xfffffe0008dd5e68: retabsppc 0xfffffe0008dd5e38
```
##### `0xfffffe0008d3307c` → `0xfffffe0008dd5e6c` (14 → 14 instrs)
```diff
  0xfffffe0008d330ac: ldp x29, x30, [sp], #0x10
- 0xfffffe0008d330b0: retabsppc 0xfffffe0008d33080
+ 0xfffffe0008dd5ea0: retabsppc 0xfffffe0008dd5e70
```
##### `0xfffffe0008d330c4` → `0xfffffe0008dd5eb4` (15 → 15 instrs)
```diff
  0xfffffe0008d330f4: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d330f8: autibsppc 0xfffffe0008d330c8
+ 0xfffffe0008dd5ee8: autibsppc 0xfffffe0008dd5eb8
```
##### `0xfffffe0008d33128` → `0xfffffe0008dd5f18` (19 → 19 instrs — refs: 'AppleGen3DART')
```diff
  0xfffffe0008d3316c: ldp x29, x30, [sp], #0x10
- 0xfffffe0008d33170: retabsppc 0xfffffe0008d3312c
+ 0xfffffe0008dd5f60: retabsppc 0xfffffe0008dd5f1c
```
##### `0xfffffe0008d33174` → `0xfffffe0008dd5f64` (27 → 27 instrs)
```diff
  0xfffffe0008d331d8: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d331dc: retabsppc 0xfffffe0008d33178
+ 0xfffffe0008dd5fcc: retabsppc 0xfffffe0008dd5f68
```
##### `0xfffffe0008d331f4` → `0xfffffe0008dd5fe4` (23 → 23 instrs)
```diff
  0xfffffe0008d33248: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d3324c: retabsppc 0xfffffe0008d331f8
+ 0xfffffe0008dd603c: retabsppc 0xfffffe0008dd5fe8
```
##### `0xfffffe0008d33250` → `0xfffffe0008dd6040` (23 → 23 instrs)
```diff
  0xfffffe0008d332a4: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d332a8: retabsppc 0xfffffe0008d33254
+ 0xfffffe0008dd6098: retabsppc 0xfffffe0008dd6044
```
##### `0xfffffe0008d332ac` → `0xfffffe0008dd609c` (539 → 539 instrs — refs: 'start', 'AppleGen3DART', '(%s) %s::%s: Full state capture log option ignored -- requir')
```diff
  0xfffffe0008d33a4c: ldp x28, x27, [sp], #0x60
- 0xfffffe0008d33a50: retabsppc 0xfffffe0008d332b0
+ 0xfffffe0008dd6840: retabsppc 0xfffffe0008dd60a0
```
##### `0xfffffe0008d33b18` → `0xfffffe0008dd6908` (763 → 763 instrs — refs: 'sids', 'bypass', 'bypass-address')
```diff
  0xfffffe0008d3462c: add sp, sp, #0x70
- 0xfffffe0008d34630: retabsppc 0xfffffe0008d33b1c
+ 0xfffffe0008dd7420: retabsppc 0xfffffe0008dd690c
```
##### `0xfffffe0008d34704` → `0xfffffe0008dd74f4` (1295 → 1295 instrs — refs: 'protection-granularity', 'vm-size', 'vm-base')
```diff
  0xfffffe0008d35808: add sp, sp, #0x190
- 0xfffffe0008d3580c: retabsppc 0xfffffe0008d34708
+ 0xfffffe0008dd85fc: retabsppc 0xfffffe0008dd74f8
```
##### `0xfffffe0008d35b40` → `0xfffffe0008dd8930` (74 → 74 instrs — refs: '_dartSetupInstance', ' %s completed for %s instance %d', '/AppleGen3DART.cpp')
```diff
  0xfffffe0008d35c30: add sp, sp, #0x50
- 0xfffffe0008d35c34: retabsppc 0xfffffe0008d35b44
+ 0xfffffe0008dd8a24: retabsppc 0xfffffe0008dd8934
```
##### `0xfffffe0008d35c68` → `0xfffffe0008dd8a58` (42 → 42 instrs — refs: '_smmuSetup', ' %s completed for %s', '/AppleGen3DART.cpp')
```diff
  0xfffffe0008d35ce4: add sp, sp, #0x30
- 0xfffffe0008d35ce8: retabsppc 0xfffffe0008d35c6c
+ 0xfffffe0008dd8ad8: retabsppc 0xfffffe0008dd8a5c
```
##### `0xfffffe0008d35d10` → `0xfffffe0008dd8b00` (96 → 96 instrs — refs: '_smmuSetupInstance', ' %s completed for %s instance %d', '/AppleGen3DART.cpp')
```diff
  0xfffffe0008d35e4c: add sp, sp, #0x60
- 0xfffffe0008d35e50: retabsppc 0xfffffe0008d35d14
+ 0xfffffe0008dd8c40: retabsppc 0xfffffe0008dd8b04
```
##### `0xfffffe0008d35e90` → `0xfffffe0008dd8c80` (501 → 501 instrs — refs: 'dual-vc-llt-workaround-%d', 'filter-data-instance-%d', 'dapf-instance-%d')
```diff
  0xfffffe0008d3652c: ldp x28, x27, [sp], #0x60
- 0xfffffe0008d36530: retabsppc 0xfffffe0008d35e94
+ 0xfffffe0008dd9320: retabsppc 0xfffffe0008dd8c84
```
##### `0xfffffe0008d36678` → `0xfffffe0008dd9468` (26 → 26 instrs)
```diff
  0xfffffe0008d366d4: ldp x22, x21, [sp], #0x30
- 0xfffffe0008d366d8: autibsppc 0xfffffe0008d36678
+ 0xfffffe0008dd94c8: autibsppc 0xfffffe0008dd9468
```
##### `0xfffffe0008d367f4` → `0xfffffe0008dd95e4` (65 → 65 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008d368c0: add sp, sp, #0x50
- 0xfffffe0008d368c4: retabsppc 0xfffffe0008d367f8
+ 0xfffffe0008dd96b4: retabsppc 0xfffffe0008dd95e8
```
##### `0xfffffe0008d368f8` → `0xfffffe0008dd96e8` (29 → 29 instrs)
```diff
  0xfffffe0008d36964: ldp x22, x21, [sp], #0x30
- 0xfffffe0008d36968: retabsppc 0xfffffe0008d368fc
+ 0xfffffe0008dd9758: retabsppc 0xfffffe0008dd96ec
```
##### `0xfffffe0008d3696c` → `0xfffffe0008dd975c` (50 → 50 instrs)
```diff
  0xfffffe0008d36a2c: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d36a30: retabsppc 0xfffffe0008d36970
+ 0xfffffe0008dd9820: retabsppc 0xfffffe0008dd9760
```
##### `0xfffffe0008d36a34` → `0xfffffe0008dd9824` (80 → 80 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008d36b48: add sp, sp, #0x50
- 0xfffffe0008d36b4c: retabsppc 0xfffffe0008d36a38
+ 0xfffffe0008dd993c: retabsppc 0xfffffe0008dd9828
```
##### `0xfffffe0008d36e74` → `0xfffffe0008dd9c64` (64 → 64 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008d36f30: add sp, sp, #0x60
- 0xfffffe0008d36f34: retabsppc 0xfffffe0008d36e78
+ 0xfffffe0008dd9d24: retabsppc 0xfffffe0008dd9c68
```
##### `0xfffffe0008d36f74` → `0xfffffe0008dd9d64` (140 → 140 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008d3716c: add sp, sp, #0x60
- 0xfffffe0008d37170: retabsppc 0xfffffe0008d36f78
+ 0xfffffe0008dd9f60: retabsppc 0xfffffe0008dd9d68
```
##### `0xfffffe0008d371a4` → `0xfffffe0008dd9f94` (85 → 85 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008d372cc: add sp, sp, #0x60
- 0xfffffe0008d372d0: retabsppc 0xfffffe0008d371a8
+ 0xfffffe0008dda0c0: retabsppc 0xfffffe0008dd9f98
```
##### `0xfffffe0008d372f8` → `0xfffffe0008dda0e8` (65 → 65 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0008d373a0: add sp, sp, #0x50
- 0xfffffe0008d373a4: retabsppc 0xfffffe0008d372fc
+ 0xfffffe0008dda194: retabsppc 0xfffffe0008dda0ec
```
##### `0xfffffe0008d373fc` → `0xfffffe0008dda1ec` (113 → 113 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleGen3DART.cpp')
```diff
  0xfffffe0008d37548: add sp, sp, #0x60
- 0xfffffe0008d3754c: retabsppc 0xfffffe0008d37400
+ 0xfffffe0008dda33c: retabsppc 0xfffffe0008dda1f0
```
##### `0xfffffe0008d375c0` → `0xfffffe0008dda3b0` (142 → 142 instrs — refs: 'AppleGen3DART.cpp', '"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d', '/AppleGen3DART.cpp')
```diff
  0xfffffe0008d377a4: add sp, sp, #0x70
- 0xfffffe0008d377a8: retabsppc 0xfffffe0008d375c4
+ 0xfffffe0008dda598: retabsppc 0xfffffe0008dda3b4
```
##### `0xfffffe0008d37814` → `0xfffffe0008dda604` (35 → 35 instrs)
```diff
  0xfffffe0008d37898: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d3789c: retabsppc 0xfffffe0008d37818
+ 0xfffffe0008dda68c: retabsppc 0xfffffe0008dda608
```
##### `0xfffffe0008d378a0` → `0xfffffe0008dda690` (23 → 23 instrs)
```diff
  0xfffffe0008d378f0: ldp x22, x21, [sp], #0x30
- 0xfffffe0008d378f4: autibsppc 0xfffffe0008d378a4
+ 0xfffffe0008dda6e4: autibsppc 0xfffffe0008dda694
```
##### `0xfffffe0008d378fc` → `0xfffffe0008dda6ec` (123 → 123 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008d37abc: add sp, sp, #0x50
- 0xfffffe0008d37ac0: retabsppc 0xfffffe0008d37900
+ 0xfffffe0008dda8b0: retabsppc 0xfffffe0008dda6f0
```
##### `0xfffffe0008d37ae8` → `0xfffffe0008dda8d8` (43 → 43 instrs)
```diff
  0xfffffe0008d37b8c: ldp x24, x23, [sp], #0x40
- 0xfffffe0008d37b90: retabsppc 0xfffffe0008d37aec
+ 0xfffffe0008dda980: retabsppc 0xfffffe0008dda8dc
```
##### `0xfffffe0008d37b94` → `0xfffffe0008dda984` (26 → 26 instrs)
```diff
  0xfffffe0008d37be8: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d37bec: autibsppc 0xfffffe0008d37b98
+ 0xfffffe0008dda9dc: autibsppc 0xfffffe0008dda988
```
##### `0xfffffe0008d37bfc` → `0xfffffe0008dda9ec` (143 → 143 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0008d37db4: add sp, sp, #0x90
- 0xfffffe0008d37db8: retabsppc 0xfffffe0008d37c00
+ 0xfffffe0008ddaba8: retabsppc 0xfffffe0008dda9f0
```
##### `0xfffffe0008d37e98` → `0xfffffe0008ddac88` (176 → 176 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0008d380b0: add sp, sp, #0xa0
- 0xfffffe0008d380b4: retabsppc 0xfffffe0008d37e9c
+ 0xfffffe0008ddaea4: retabsppc 0xfffffe0008ddac8c
```
##### `0xfffffe0008d38158` → `0xfffffe0008ddaf48` (190 → 190 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleGen3DART.cpp')
```diff
  0xfffffe0008d38350: add sp, sp, #0xd0
- 0xfffffe0008d38354: retabsppc 0xfffffe0008d3815c
+ 0xfffffe0008ddb144: retabsppc 0xfffffe0008ddaf4c
```
##### `0xfffffe0008d38450` → `0xfffffe0008ddb240` (109 → 109 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0008d3858c: add sp, sp, #0x60
- 0xfffffe0008d38590: retabsppc 0xfffffe0008d38454
+ 0xfffffe0008ddb380: retabsppc 0xfffffe0008ddb244
```
</details>

## `com.apple.driver.AudioSharedDARTMapperProxy` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe0007dc1b10` → `0xfffffe0007df2e10`
- **Semantic Strings**: `32` → `32` (+0 / -0)

### Section Deltas

| Section | Old Size | New Size | Delta |
| :--- | ---: | ---: | ---: |
| `__TEXT.__const` | `0x20` (32) | `0x20` (32) | `0` |
| `__TEXT.__cstring` | `0x8e9` (2281) | `0x8e9` (2281) | `0` |
| `__TEXT.__os_log` | `0xf8` (248) | `0xf8` (248) | `0` |
| `__TEXT_EXEC.__text` | `0x5ad8` (23256) | `0x5ad8` (23256) | `0` |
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

- **Functions**: `157` → `157` (`identical=99`, `changed=58`, `added=0`, `removed=0`)

#### Changed Functions

| Old VA | New VA | Instrs (Old → New) | Changed Ops | Referenced Strings |
| :--- | :--- | :---: | ---: | :--- |
| `0xfffffe000aa32d60` | `0xfffffe000ab43270` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000aa32db4` | `0xfffffe000ab432c4` | `15 → 15` | `1` | — |
| `0xfffffe000aa32df0` | `0xfffffe000ab43300` | `15 → 15` | `1` | — |
| `0xfffffe000aa32e2c` | `0xfffffe000ab4333c` | `38 → 38` | `1` | — |
| `0xfffffe000aa32ec4` | `0xfffffe000ab433d4` | `38 → 38` | `1` | — |
| `0xfffffe000aa32f5c` | `0xfffffe000ab4346c` | `15 → 15` | `1` | — |
| `0xfffffe000aa32fc0` | `0xfffffe000ab434d0` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000aa3300c` | `0xfffffe000ab4351c` | `28 → 28` | `1` | — |
| `0xfffffe000aa33090` | `0xfffffe000ab435a0` | `24 → 24` | `1` | — |
| `0xfffffe000aa330f0` | `0xfffffe000ab43600` | `24 → 24` | `1` | — |
| `0xfffffe000aa33150` | `0xfffffe000ab43660` | `156 → 156` | `1` | — |
| `0xfffffe000aa333c0` | `0xfffffe000ab438d0` | `56 → 56` | `1` | — |
| `0xfffffe000aa334a0` | `0xfffffe000ab439b0` | `106 → 106` | `1` | — |
| `0xfffffe000aa33648` | `0xfffffe000ab43b58` | `21 → 21` | `1` | — |
| `0xfffffe000aa336c0` | `0xfffffe000ab43bd0` | `21 → 21` | `1` | — |
| `0xfffffe000aa33714` | `0xfffffe000ab43c24` | `18 → 18` | `1` | — |
| `0xfffffe000aa3375c` | `0xfffffe000ab43c6c` | `15 → 15` | `1` | — |
| `0xfffffe000aa337a0` | `0xfffffe000ab43cb0` | `21 → 21` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000aa33804` | `0xfffffe000ab43d14` | `7 → 7` | `1` | `/Library/Caches/com.apple.xbs/9C4405D7-DC7C-41EB-84C3-07D830BF2E…`, `/Library/Caches/com.apple.xbs/FC30A6DA-7908-478A-BB11-968B807056…` |
| `0xfffffe000aa33850` | `0xfffffe000ab43d60` | `51 → 51` | `1` | — |
| `0xfffffe000aa3391c` | `0xfffffe000ab43e2c` | `65 → 65` | `1` | — |
| `0xfffffe000aa33e0c` | `0xfffffe000ab4431c` | `230 → 230` | `1` | — |
| `0xfffffe000aa34500` | `0xfffffe000ab44a10` | `210 → 210` | `1` | — |
| `0xfffffe000aa34848` | `0xfffffe000ab44d58` | `210 → 210` | `1` | — |
| `0xfffffe000aa34b90` | `0xfffffe000ab450a0` | `22 → 22` | `1` | — |
| `0xfffffe000aa34be8` | `0xfffffe000ab450f8` | `29 → 29` | `1` | — |
| `0xfffffe000aa34c78` | `0xfffffe000ab45188` | `11 → 11` | `1` | — |
| `0xfffffe000aa34ca4` | `0xfffffe000ab451b4` | `47 → 47` | `1` | — |
| `0xfffffe000aa34d60` | `0xfffffe000ab45270` | `401 → 401` | `1` | — |
| `0xfffffe000aa353a4` | `0xfffffe000ab458b4` | `174 → 174` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa3565c` | `0xfffffe000ab45b6c` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa358ec` | `0xfffffe000ab45dfc` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa35b88` | `0xfffffe000ab46098` | `139 → 139` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa35db4` | `0xfffffe000ab462c4` | `152 → 152` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000aa36120` | `0xfffffe000ab46630` | `144 → 144` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa36360` | `0xfffffe000ab46870` | `163 → 163` | `1` | — |
| `0xfffffe000aa365f8` | `0xfffffe000ab46b08` | `95 → 95` | `1` | — |
| `0xfffffe000aa36774` | `0xfffffe000ab46c84` | `115 → 115` | `1` | — |
| `0xfffffe000aa3694c` | `0xfffffe000ab46e5c` | `93 → 93` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa36ac0` | `0xfffffe000ab46fd0` | `102 → 102` | `1` | — |
| `0xfffffe000aa36c58` | `0xfffffe000ab47168` | `57 → 57` | `1` | — |
| `0xfffffe000aa36d3c` | `0xfffffe000ab4724c` | `279 → 279` | `1` | — |
| `0xfffffe000aa37198` | `0xfffffe000ab476a8` | `136 → 136` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa373b8` | `0xfffffe000ab478c8` | `151 → 151` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000aa37620` | `0xfffffe000ab47b30` | `133 → 133` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa37834` | `0xfffffe000ab47d44` | `150 → 150` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000aa37a98` | `0xfffffe000ab47fa8` | `64 → 64` | `1` | — |
| `0xfffffe000aa37b98` | `0xfffffe000ab480a8` | `89 → 89` | `1` | — |
| `0xfffffe000aa37cfc` | `0xfffffe000ab4820c` | `102 → 102` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa37e94` | `0xfffffe000ab483a4` | `101 → 101` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000aa38114` | `0xfffffe000ab48624` | `26 → 26` | `1` | `started` |
| `0xfffffe000aa3817c` | `0xfffffe000ab4868c` | `24 → 24` | `1` | `ret = ret == 0 ` |
| `0xfffffe000aa381dc` | `0xfffffe000ab486ec` | `25 → 25` | `1` | `ret = ret == 0 ` |
| `0xfffffe000aa38240` | `0xfffffe000ab48750` | `26 → 26` | `1` | `!((mExclaveCommsEndpoint) == nullptr)` |
| `0xfffffe000aa382a8` | `0xfffffe000ab487b8` | `26 → 26` | `1` | `!((mWorkLoop) == nullptr)` |
| `0xfffffe000aa38310` | `0xfffffe000ab48820` | `26 → 26` | `1` | `!((provider) == nullptr)` |
| `0xfffffe000aa38378` | `0xfffffe000ab48888` | `26 → 26` | `1` | `ret = ret == 0 ` |
| `0xfffffe000aa383e0` | `0xfffffe000ab488f0` | `26 → 26` | `1` | `ret = ret == 0 ` |

<details>
<summary><i>View normalized instruction diffs (top 40 of 58)</i></summary>

##### `0xfffffe000aa32d60` → `0xfffffe000ab43270` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000aa32da4: ldp x29, x30, [sp], #0x10
- 0xfffffe000aa32da8: retabsppc 0xfffffe000aa32d64
+ 0xfffffe000ab432b8: retabsppc 0xfffffe000ab43274
```
##### `0xfffffe000aa32db4` → `0xfffffe000ab432c4` (15 → 15 instrs)
```diff
  0xfffffe000aa32de8: ldp x29, x30, [sp], #0x10
- 0xfffffe000aa32dec: retabsppc 0xfffffe000aa32db8
+ 0xfffffe000ab432fc: retabsppc 0xfffffe000ab432c8
```
##### `0xfffffe000aa32df0` → `0xfffffe000ab43300` (15 → 15 instrs)
```diff
  0xfffffe000aa32e24: ldp x29, x30, [sp], #0x10
- 0xfffffe000aa32e28: retabsppc 0xfffffe000aa32df4
+ 0xfffffe000ab43338: retabsppc 0xfffffe000ab43304
```
##### `0xfffffe000aa32e2c` → `0xfffffe000ab4333c` (38 → 38 instrs)
```diff
  0xfffffe000aa32eb8: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa32ebc: autibsppc 0xfffffe000aa32e30
+ 0xfffffe000ab433cc: autibsppc 0xfffffe000ab43340
```
##### `0xfffffe000aa32ec4` → `0xfffffe000ab433d4` (38 → 38 instrs)
```diff
  0xfffffe000aa32f50: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa32f54: autibsppc 0xfffffe000aa32ec8
+ 0xfffffe000ab43464: autibsppc 0xfffffe000ab433d8
```
##### `0xfffffe000aa32f5c` → `0xfffffe000ab4346c` (15 → 15 instrs)
```diff
  0xfffffe000aa32f8c: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa32f90: autibsppc 0xfffffe000aa32f60
+ 0xfffffe000ab434a0: autibsppc 0xfffffe000ab43470
```
##### `0xfffffe000aa32fc0` → `0xfffffe000ab434d0` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000aa33004: ldp x29, x30, [sp], #0x10
- 0xfffffe000aa33008: retabsppc 0xfffffe000aa32fc4
+ 0xfffffe000ab43518: retabsppc 0xfffffe000ab434d4
```
##### `0xfffffe000aa3300c` → `0xfffffe000ab4351c` (28 → 28 instrs)
```diff
  0xfffffe000aa33074: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa33078: retabsppc 0xfffffe000aa33010
+ 0xfffffe000ab43588: retabsppc 0xfffffe000ab43520
```
##### `0xfffffe000aa33090` → `0xfffffe000ab435a0` (24 → 24 instrs)
```diff
  0xfffffe000aa330e8: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa330ec: retabsppc 0xfffffe000aa33094
+ 0xfffffe000ab435fc: retabsppc 0xfffffe000ab435a4
```
##### `0xfffffe000aa330f0` → `0xfffffe000ab43600` (24 → 24 instrs)
```diff
  0xfffffe000aa33148: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa3314c: retabsppc 0xfffffe000aa330f4
+ 0xfffffe000ab4365c: retabsppc 0xfffffe000ab43604
```
##### `0xfffffe000aa33150` → `0xfffffe000ab43660` (156 → 156 instrs)
```diff
  0xfffffe000aa333b8: add sp, sp, #0x40
- 0xfffffe000aa333bc: retabsppc 0xfffffe000aa33154
+ 0xfffffe000ab438cc: retabsppc 0xfffffe000ab43664
```
##### `0xfffffe000aa333c0` → `0xfffffe000ab438d0` (56 → 56 instrs)
```diff
  0xfffffe000aa33498: add sp, sp, #0xa0
- 0xfffffe000aa3349c: retabsppc 0xfffffe000aa333c4
+ 0xfffffe000ab439ac: retabsppc 0xfffffe000ab438d4
```
##### `0xfffffe000aa334a0` → `0xfffffe000ab439b0` (106 → 106 instrs)
```diff
  0xfffffe000aa33618: add sp, sp, #0x70
- 0xfffffe000aa3361c: retabsppc 0xfffffe000aa334a4
+ 0xfffffe000ab43b2c: retabsppc 0xfffffe000ab439b4
```
##### `0xfffffe000aa33648` → `0xfffffe000ab43b58` (21 → 21 instrs)
```diff
  0xfffffe000aa33694: add sp, sp, #0x30
- 0xfffffe000aa33698: retabsppc 0xfffffe000aa3364c
+ 0xfffffe000ab43ba8: retabsppc 0xfffffe000ab43b5c
```
##### `0xfffffe000aa336c0` → `0xfffffe000ab43bd0` (21 → 21 instrs)
```diff
  0xfffffe000aa3370c: add sp, sp, #0x30
- 0xfffffe000aa33710: retabsppc 0xfffffe000aa336c4
+ 0xfffffe000ab43c20: retabsppc 0xfffffe000ab43bd4
```
##### `0xfffffe000aa33714` → `0xfffffe000ab43c24` (18 → 18 instrs)
```diff
  0xfffffe000aa33750: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa33754: autibsppc 0xfffffe000aa33718
+ 0xfffffe000ab43c64: autibsppc 0xfffffe000ab43c28
```
##### `0xfffffe000aa3375c` → `0xfffffe000ab43c6c` (15 → 15 instrs)
```diff
  0xfffffe000aa3378c: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa33790: autibsppc 0xfffffe000aa33760
+ 0xfffffe000ab43ca0: autibsppc 0xfffffe000ab43c70
```
##### `0xfffffe000aa337a0` → `0xfffffe000ab43cb0` (21 → 21 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000aa337ec: ldp x29, x30, [sp], #0x10
- 0xfffffe000aa337f0: retabsppc 0xfffffe000aa337a4
+ 0xfffffe000ab43d00: retabsppc 0xfffffe000ab43cb4
```
##### `0xfffffe000aa33804` → `0xfffffe000ab43d14` (7 → 7 instrs — refs: '/Library/Caches/com.apple.xbs/9C4405D7-DC7C-41EB-84C3-07D830', '/Library/Caches/com.apple.xbs/FC30A6DA-7908-478A-BB11-968B80')
```diff
  0xfffffe000aa33808: adrp x8, 0xfffffe0007dc2000
- 0xfffffe000aa3380c: add x8, x8, #0x20a
+ 0xfffffe000ab43d1c: add x8, x8, #0x50a
```
##### `0xfffffe000aa33850` → `0xfffffe000ab43d60` (51 → 51 instrs)
```diff
  0xfffffe000aa33910: add sp, sp, #0xf0
- 0xfffffe000aa33914: retabsppc 0xfffffe000aa33854
+ 0xfffffe000ab43e24: retabsppc 0xfffffe000ab43d64
```
##### `0xfffffe000aa3391c` → `0xfffffe000ab43e2c` (65 → 65 instrs)
```diff
  0xfffffe000aa33a14: add sp, sp, #0x110
- 0xfffffe000aa33a18: retabsppc 0xfffffe000aa33920
+ 0xfffffe000ab43f28: retabsppc 0xfffffe000ab43e30
```
##### `0xfffffe000aa33e0c` → `0xfffffe000ab4431c` (230 → 230 instrs)
```diff
  0xfffffe000aa34194: add sp, sp, #0x150
- 0xfffffe000aa34198: retabsppc 0xfffffe000aa33e10
+ 0xfffffe000ab446a8: retabsppc 0xfffffe000ab44320
```
##### `0xfffffe000aa34500` → `0xfffffe000ab44a10` (210 → 210 instrs)
```diff
  0xfffffe000aa34838: add sp, sp, #0x130
- 0xfffffe000aa3483c: retabsppc 0xfffffe000aa34504
+ 0xfffffe000ab44d4c: retabsppc 0xfffffe000ab44a14
```
##### `0xfffffe000aa34848` → `0xfffffe000ab44d58` (210 → 210 instrs)
```diff
  0xfffffe000aa34b80: add sp, sp, #0x130
- 0xfffffe000aa34b84: retabsppc 0xfffffe000aa3484c
+ 0xfffffe000ab45094: retabsppc 0xfffffe000ab44d5c
```
##### `0xfffffe000aa34b90` → `0xfffffe000ab450a0` (22 → 22 instrs)
```diff
  0xfffffe000aa34be0: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa34be4: retabsppc 0xfffffe000aa34b94
+ 0xfffffe000ab450f4: retabsppc 0xfffffe000ab450a4
```
##### `0xfffffe000aa34be8` → `0xfffffe000ab450f8` (29 → 29 instrs)
```diff
  0xfffffe000aa34c54: ldp x22, x21, [sp], #0x30
- 0xfffffe000aa34c58: retabsppc 0xfffffe000aa34bec
+ 0xfffffe000ab45168: retabsppc 0xfffffe000ab450fc
```
##### `0xfffffe000aa34c78` → `0xfffffe000ab45188` (11 → 11 instrs)
```diff
  0xfffffe000aa34c9c: add sp, sp, #0x20
- 0xfffffe000aa34ca0: retabsppc 0xfffffe000aa34c7c
+ 0xfffffe000ab451b0: retabsppc 0xfffffe000ab4518c
```
##### `0xfffffe000aa34ca4` → `0xfffffe000ab451b4` (47 → 47 instrs)
```diff
  0xfffffe000aa34d58: add sp, sp, #0x60
- 0xfffffe000aa34d5c: retabsppc 0xfffffe000aa34ca8
+ 0xfffffe000ab4526c: retabsppc 0xfffffe000ab451b8
```
##### `0xfffffe000aa34d60` → `0xfffffe000ab45270` (401 → 401 instrs)
```diff
  0xfffffe000aa35370: add sp, sp, #0xf0
- 0xfffffe000aa35374: retabsppc 0xfffffe000aa34d64
+ 0xfffffe000ab45884: retabsppc 0xfffffe000ab45274
```
##### `0xfffffe000aa353a4` → `0xfffffe000ab458b4` (174 → 174 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aa35630: add sp, sp, #0x60
- 0xfffffe000aa35634: retabsppc 0xfffffe000aa353a8
+ 0xfffffe000ab45b44: retabsppc 0xfffffe000ab458b8
```
##### `0xfffffe000aa3565c` → `0xfffffe000ab45b6c` (164 → 164 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aa358c0: add sp, sp, #0x60
- 0xfffffe000aa358c4: retabsppc 0xfffffe000aa35660
+ 0xfffffe000ab45dd4: retabsppc 0xfffffe000ab45b70
```
##### `0xfffffe000aa358ec` → `0xfffffe000ab45dfc` (164 → 164 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aa35b50: add sp, sp, #0x60
- 0xfffffe000aa35b54: retabsppc 0xfffffe000aa358f0
+ 0xfffffe000ab46064: retabsppc 0xfffffe000ab45e00
```
##### `0xfffffe000aa35b88` → `0xfffffe000ab46098` (139 → 139 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aa35d48: add sp, sp, #0x120
- 0xfffffe000aa35d4c: retabsppc 0xfffffe000aa35b8c
+ 0xfffffe000ab4625c: retabsppc 0xfffffe000ab4609c
```
##### `0xfffffe000aa35db4` → `0xfffffe000ab462c4` (152 → 152 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffe000aa35fd0: add sp, sp, #0x130
- 0xfffffe000aa35fd4: retabsppc 0xfffffe000aa35db8
+ 0xfffffe000ab464e4: retabsppc 0xfffffe000ab462c8
```
##### `0xfffffe000aa36120` → `0xfffffe000ab46630` (144 → 144 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aa36324: add sp, sp, #0x120
- 0xfffffe000aa36328: retabsppc 0xfffffe000aa36124
+ 0xfffffe000ab46838: retabsppc 0xfffffe000ab46634
```
##### `0xfffffe000aa36360` → `0xfffffe000ab46870` (163 → 163 instrs)
```diff
  0xfffffe000aa365c8: add sp, sp, #0x140
- 0xfffffe000aa365cc: retabsppc 0xfffffe000aa36364
+ 0xfffffe000ab46adc: retabsppc 0xfffffe000ab46874
```
##### `0xfffffe000aa365f8` → `0xfffffe000ab46b08` (95 → 95 instrs)
```diff
  0xfffffe000aa36760: add sp, sp, #0xf0
- 0xfffffe000aa36764: retabsppc 0xfffffe000aa365fc
+ 0xfffffe000ab46c74: retabsppc 0xfffffe000ab46b0c
```
##### `0xfffffe000aa36774` → `0xfffffe000ab46c84` (115 → 115 instrs)
```diff
  0xfffffe000aa36934: add sp, sp, #0x160
- 0xfffffe000aa36938: retabsppc 0xfffffe000aa36778
+ 0xfffffe000ab46e48: retabsppc 0xfffffe000ab46c88
```
##### `0xfffffe000aa3694c` → `0xfffffe000ab46e5c` (93 → 93 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aa36a94: add sp, sp, #0x120
- 0xfffffe000aa36a98: retabsppc 0xfffffe000aa36950
+ 0xfffffe000ab46fa8: retabsppc 0xfffffe000ab46e60
```
##### `0xfffffe000aa36ac0` → `0xfffffe000ab46fd0` (102 → 102 instrs)
```diff
  0xfffffe000aa36c44: add sp, sp, #0x110
- 0xfffffe000aa36c48: retabsppc 0xfffffe000aa36ac4
+ 0xfffffe000ab47158: retabsppc 0xfffffe000ab46fd4
```
</details>

## `com.apple.driver.IODARTFamily` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe00079de200` → `0xfffffe0007a0d0b0`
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
| `0xfffffe000a120ec0` | `0xfffffe000a230640` | `280 → 280` | `7` | — |
| `0xfffffe000a12bbd4` | `0xfffffe000a23b354` | `375 → 375` | `4` | `callPlatformFunction`, `IODARTMapper`, `(%s) %s::%s: passed object %p is not IODARTVMAllocator\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a121d60` | `0xfffffe000a2314e0` | `30 → 30` | `2` | — |
| `0xfffffe000a126d90` | `0xfffffe000a236510` | `95 → 95` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a127344` | `0xfffffe000a236ac4` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a1273c8` | `0xfffffe000a236b48` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a1278d4` | `0xfffffe000a237054` | `78 → 78` | `2` | `_iomdCacheReclaimStop`, `IODARTMapper`, `(%s) %s::%s: result=%d,_reclaimScheduled=%d\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a129e90` | `0xfffffe000a239610` | `112 → 112` | `2` | `_iovmFree`, `IODARTMapper`, `(%s) %s::%s: free request at 0x%08x has different number of clie…`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a1303b4` | `0xfffffe000a23fb34` | `388 → 388` | `2` | `retrieveVMLimits`, `externalMethod`, `IODARTMapperClient`, `(%s) %s::%s: GetAllocations: no structure or descriptor\n` |
| `0xfffffe000a11ed40` | `0xfffffe000a22e4c0` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a11ed94` | `0xfffffe000a22e514` | `17 → 17` | `1` | `dead-mappings` |
| `0xfffffe000a11edf0` | `0xfffffe000a22e570` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a11ee74` | `0xfffffe000a22e5f4` | `367 → 367` | `1` | `dart-options`, `smmu-options`, `manual-availability`, `relaxed-rw-protections`, +12 more |
| `0xfffffe000a11f430` | `0xfffffe000a22ebb0` | `31 → 31` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a11f4ac` | `0xfffffe000a22ec2c` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a11f610` | `0xfffffe000a22ed90` | `45 → 45` | `1` | — |
| `0xfffffe000a11f6c4` | `0xfffffe000a22ee44` | `13 → 13` | `1` | — |
| `0xfffffe000a11f714` | `0xfffffe000a22ee94` | `39 → 39` | `1` | — |
| `0xfffffe000a11f7b0` | `0xfffffe000a22ef30` | `60 → 60` | `1` | — |
| `0xfffffe000a11f8a0` | `0xfffffe000a22f020` | `39 → 39` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a11f96c` | `0xfffffe000a22f0ec` | `209 → 209` | `1` | `pt-region-%d`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a11fcb0` | `0xfffffe000a22f430` | `83 → 83` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a11fdfc` | `0xfffffe000a22f57c` | `77 → 77` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a11ff30` | `0xfffffe000a22f6b0` | `109 → 109` | `1` | `%s(%d): L%u(%d) page table @ %p:\n`, `  %016llx`, `%s L%u(%d): %04X:`, `%s\n` |
| `0xfffffe000a1200e4` | `0xfffffe000a22f864` | `50 → 50` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a1201ac` | `0xfffffe000a22f92c` | `648 → 648` | `1` | `real-time`, `l%u-tt-%u`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, +3 more |
| `0xfffffe000a120c18` | `0xfffffe000a230398` | `57 → 57` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a120d48` | `0xfffffe000a2304c8` | `43 → 43` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a120e18` | `0xfffffe000a230598` | `42 → 42` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a121320` | `0xfffffe000a230aa0` | `40 → 40` | `1` | — |
| `0xfffffe000a1213d8` | `0xfffffe000a230b58` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a12153c` | `0xfffffe000a230cbc` | `171 → 171` | `1` | `_errorHandlerUnregister`, `IODART`, `(%s) %s::%s: client_function=%p,%p clientObject=%p,%p clientOpti…`, `/IODART.cpp`, +1 more |
| `0xfffffe000a121824` | `0xfffffe000a230fa4` | `13 → 13` | `1` | — |
| `0xfffffe000a121858` | `0xfffffe000a230fd8` | `19 → 19` | `1` | — |
| `0xfffffe000a12192c` | `0xfffffe000a2310ac` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a121980` | `0xfffffe000a231100` | `14 → 14` | `1` | — |
| `0xfffffe000a1219b8` | `0xfffffe000a231138` | `14 → 14` | `1` | — |
| `0xfffffe000a121a00` | `0xfffffe000a231180` | `15 → 15` | `1` | — |
| `0xfffffe000a121a64` | `0xfffffe000a2311e4` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a121ab0` | `0xfffffe000a231230` | `27 → 27` | `1` | — |
| `0xfffffe000a121b30` | `0xfffffe000a2312b0` | `23 → 23` | `1` | — |
| `0xfffffe000a121b8c` | `0xfffffe000a23130c` | `23 → 23` | `1` | — |
| `0xfffffe000a121be8` | `0xfffffe000a231368` | `27 → 27` | `1` | — |
| `0xfffffe000a121c54` | `0xfffffe000a2313d4` | `45 → 45` | `1` | — |
| `0xfffffe000a121d08` | `0xfffffe000a231488` | `22 → 22` | `1` | — |
| `0xfffffe000a121ea8` | `0xfffffe000a231628` | `38 → 38` | `1` | `IODART`, `IODARTMapperNub` |
| `0xfffffe000a121f40` | `0xfffffe000a2316c0` | `12 → 12` | `1` | — |
| `0xfffffe000a121f8c` | `0xfffffe000a23170c` | `19 → 19` | `1` | `IODARTClient` |
| `0xfffffe000a121fe0` | `0xfffffe000a231760` | `14 → 14` | `1` | — |
| `0xfffffe000a122018` | `0xfffffe000a231798` | `14 → 14` | `1` | — |
| `0xfffffe000a122060` | `0xfffffe000a2317e0` | `15 → 15` | `1` | — |
| `0xfffffe000a1220c4` | `0xfffffe000a231844` | `19 → 19` | `1` | `IODARTClient` |
| `0xfffffe000a122110` | `0xfffffe000a231890` | `27 → 27` | `1` | — |
| `0xfffffe000a122190` | `0xfffffe000a231910` | `23 → 23` | `1` | — |
| `0xfffffe000a1221ec` | `0xfffffe000a23196c` | `23 → 23` | `1` | — |
| `0xfffffe000a122250` | `0xfffffe000a2319d0` | `33 → 33` | `1` | — |
| `0xfffffe000a1222d4` | `0xfffffe000a231a54` | `77 → 77` | `1` | `destroyMapper` |
| `0xfffffe000a122408` | `0xfffffe000a231b88` | `32 → 32` | `1` | — |
| `0xfffffe000a122488` | `0xfffffe000a231c08` | `96 → 96` | `1` | `_mapClientBuffer`, `IODARTClient`, `(%s) %s::%s: descriptor map failed\n`, `/IODARTClient.cpp`, +1 more |
| `0xfffffe000a122608` | `0xfffffe000a231d88` | `62 → 62` | `1` | — |
| … | … | … | … | _154 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 214)</i></summary>

##### `0xfffffe000a120ec0` → `0xfffffe000a230640` (280 → 280 instrs)
```diff
  0xfffffe000a120f6c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a120f70: autibsppc 0xfffffe000a120ec4
+ 0xfffffe000a2306f0: autibsppc 0xfffffe000a230644
  0xfffffe000a120fb8: ldp x26, x25, [sp], #0x50
- 0xfffffe000a120fbc: autibsppc 0xfffffe000a120ec4
+ 0xfffffe000a23073c: autibsppc 0xfffffe000a230644
  0xfffffe000a120ff0: ldp x26, x25, [sp], #0x50
- 0xfffffe000a120ff4: retabsppc 0xfffffe000a120ec4
+ 0xfffffe000a230774: retabsppc 0xfffffe000a230644
  0xfffffe000a1210dc: ldp x26, x25, [sp], #0x50
- 0xfffffe000a1210e0: autibsppc 0xfffffe000a120ec4
+ 0xfffffe000a230860: autibsppc 0xfffffe000a230644
  0xfffffe000a1211b0: ldp x26, x25, [sp], #0x50
- 0xfffffe000a1211b4: autibsppc 0xfffffe000a120ec4
+ 0xfffffe000a230934: autibsppc 0xfffffe000a230644
  0xfffffe000a121258: ldp x26, x25, [sp], #0x50
- 0xfffffe000a12125c: autibsppc 0xfffffe000a120ec4
+ 0xfffffe000a2309dc: autibsppc 0xfffffe000a230644
  0xfffffe000a12130c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a121310: autibsppc 0xfffffe000a120ec4
+ 0xfffffe000a230a90: autibsppc 0xfffffe000a230644
```
##### `0xfffffe000a12bbd4` → `0xfffffe000a23b354` (375 → 375 instrs — refs: 'callPlatformFunction', 'IODARTMapper', '(%s) %s::%s: passed object %p is not IODARTVMAllocator\n')
```diff
  0xfffffe000a12be38: add sp, sp, #0x90
- 0xfffffe000a12be3c: autibsppc 0xfffffe000a12bbd8
+ 0xfffffe000a23b5bc: autibsppc 0xfffffe000a23b358
  0xfffffe000a12bed0: add sp, sp, #0x90
- 0xfffffe000a12bed4: autibsppc 0xfffffe000a12bbd8
+ 0xfffffe000a23b654: autibsppc 0xfffffe000a23b358
  0xfffffe000a12bfdc: add sp, sp, #0x90
- 0xfffffe000a12bfe0: retabsppc 0xfffffe000a12bbd8
+ 0xfffffe000a23b760: retabsppc 0xfffffe000a23b358
  0xfffffe000a12c020: add sp, sp, #0x90
- 0xfffffe000a12c024: autibsppc 0xfffffe000a12bbd8
+ 0xfffffe000a23b7a4: autibsppc 0xfffffe000a23b358
```
##### `0xfffffe000a121d60` → `0xfffffe000a2314e0` (30 → 30 instrs)
```diff
  0xfffffe000a121d98: ldp x22, x21, [sp], #0x30
- 0xfffffe000a121d9c: retabsppc 0xfffffe000a121d64
+ 0xfffffe000a23151c: retabsppc 0xfffffe000a2314e4
  0xfffffe000a121dc4: ldp x22, x21, [sp], #0x30
- 0xfffffe000a121dc8: autibsppc 0xfffffe000a121d64
+ 0xfffffe000a231548: autibsppc 0xfffffe000a2314e4
```
##### `0xfffffe000a126d90` → `0xfffffe000a236510` (95 → 95 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a126ddc: add sp, sp, #0x40
- 0xfffffe000a126de0: retabsppc 0xfffffe000a126d94
+ 0xfffffe000a236560: retabsppc 0xfffffe000a236514
  0xfffffe000a126ea8: add sp, sp, #0x40
- 0xfffffe000a126eac: autibsppc 0xfffffe000a126d94
+ 0xfffffe000a23662c: autibsppc 0xfffffe000a236514
```
##### `0xfffffe000a127344` → `0xfffffe000a236ac4` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a127388: add sp, sp, #0x40
- 0xfffffe000a12738c: autibsppc 0xfffffe000a127348
+ 0xfffffe000a236b0c: autibsppc 0xfffffe000a236ac8
  0xfffffe000a12739c: add sp, sp, #0x40
- 0xfffffe000a1273a0: retabsppc 0xfffffe000a127348
+ 0xfffffe000a236b20: retabsppc 0xfffffe000a236ac8
```
##### `0xfffffe000a1273c8` → `0xfffffe000a236b48` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a12740c: add sp, sp, #0x40
- 0xfffffe000a127410: autibsppc 0xfffffe000a1273cc
+ 0xfffffe000a236b90: autibsppc 0xfffffe000a236b4c
  0xfffffe000a127420: add sp, sp, #0x40
- 0xfffffe000a127424: retabsppc 0xfffffe000a1273cc
+ 0xfffffe000a236ba4: retabsppc 0xfffffe000a236b4c
```
##### `0xfffffe000a1278d4` → `0xfffffe000a237054` (78 → 78 instrs — refs: '_iomdCacheReclaimStop', 'IODARTMapper', '(%s) %s::%s: result=%d,_reclaimScheduled=%d\n')
```diff
  0xfffffe000a12799c: add sp, sp, #0x50
- 0xfffffe000a1279a0: retabsppc 0xfffffe000a1278d8
+ 0xfffffe000a237120: retabsppc 0xfffffe000a237058
  0xfffffe000a1279dc: add sp, sp, #0x50
- 0xfffffe000a1279e0: autibsppc 0xfffffe000a1278d8
+ 0xfffffe000a237160: autibsppc 0xfffffe000a237058
```
##### `0xfffffe000a129e90` → `0xfffffe000a239610` (112 → 112 instrs — refs: '_iovmFree', 'IODARTMapper', '(%s) %s::%s: free request at 0x%08x has different number of ')
```diff
  0xfffffe000a129f68: add sp, sp, #0xa0
- 0xfffffe000a129f6c: autibsppc 0xfffffe000a129e94
+ 0xfffffe000a2396ec: autibsppc 0xfffffe000a239614
  0xfffffe000a12a024: add sp, sp, #0xa0
- 0xfffffe000a12a028: retabsppc 0xfffffe000a129e94
+ 0xfffffe000a2397a8: retabsppc 0xfffffe000a239614
```
##### `0xfffffe000a1303b4` → `0xfffffe000a23fb34` (388 → 388 instrs — refs: 'retrieveVMLimits', 'externalMethod', 'IODARTMapperClient')
```diff
  0xfffffe000a1307d0: add sp, sp, #0xa0
- 0xfffffe000a1307d4: autibsppc 0xfffffe000a1303b8
+ 0xfffffe000a23ff54: autibsppc 0xfffffe000a23fb38
  0xfffffe000a13081c: add sp, sp, #0xa0
- 0xfffffe000a130820: retabsppc 0xfffffe000a1303b8
+ 0xfffffe000a23ffa0: retabsppc 0xfffffe000a23fb38
```
##### `0xfffffe000a11ed40` → `0xfffffe000a22e4c0` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a11ed84: ldp x29, x30, [sp], #0x10
- 0xfffffe000a11ed88: retabsppc 0xfffffe000a11ed44
+ 0xfffffe000a22e508: retabsppc 0xfffffe000a22e4c4
```
##### `0xfffffe000a11ed94` → `0xfffffe000a22e514` (17 → 17 instrs — refs: 'dead-mappings')
```diff
  0xfffffe000a11edd0: ldp x29, x30, [sp], #0x10
- 0xfffffe000a11edd4: retabsppc 0xfffffe000a11ed98
+ 0xfffffe000a22e554: retabsppc 0xfffffe000a22e518
```
##### `0xfffffe000a11edf0` → `0xfffffe000a22e570` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a11ee34: ldp x29, x30, [sp], #0x10
- 0xfffffe000a11ee38: retabsppc 0xfffffe000a11edf4
+ 0xfffffe000a22e5b8: retabsppc 0xfffffe000a22e574
```
##### `0xfffffe000a11ee74` → `0xfffffe000a22e5f4` (367 → 367 instrs — refs: 'dart-options', 'smmu-options', 'manual-availability')
```diff
  0xfffffe000a11f384: add sp, sp, #0x60
- 0xfffffe000a11f388: retabsppc 0xfffffe000a11ee78
+ 0xfffffe000a22eb08: retabsppc 0xfffffe000a22e5f8
```
##### `0xfffffe000a11f430` → `0xfffffe000a22ebb0` (31 → 31 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a11f474: add sp, sp, #0x30
- 0xfffffe000a11f478: retabsppc 0xfffffe000a11f434
+ 0xfffffe000a22ebf8: retabsppc 0xfffffe000a22ebb4
```
##### `0xfffffe000a11f4ac` → `0xfffffe000a22ec2c` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a11f5d8: add sp, sp, #0x50
- 0xfffffe000a11f5dc: autibsppc 0xfffffe000a11f4b0
+ 0xfffffe000a22ed5c: autibsppc 0xfffffe000a22ec30
```
##### `0xfffffe000a11f610` → `0xfffffe000a22ed90` (45 → 45 instrs)
```diff
  0xfffffe000a11f6bc: ldp x22, x21, [sp], #0x30
- 0xfffffe000a11f6c0: retabsppc 0xfffffe000a11f614
+ 0xfffffe000a22ee40: retabsppc 0xfffffe000a22ed94
```
##### `0xfffffe000a11f6c4` → `0xfffffe000a22ee44` (13 → 13 instrs)
```diff
  0xfffffe000a11f6f0: ldp x20, x19, [sp], #0x20
- 0xfffffe000a11f6f4: retabsppc 0xfffffe000a11f6c8
+ 0xfffffe000a22ee74: retabsppc 0xfffffe000a22ee48
```
##### `0xfffffe000a11f714` → `0xfffffe000a22ee94` (39 → 39 instrs)
```diff
  0xfffffe000a11f7a4: ldp x22, x21, [sp], #0x30
- 0xfffffe000a11f7a8: autibsppc 0xfffffe000a11f714
+ 0xfffffe000a22ef28: autibsppc 0xfffffe000a22ee94
```
##### `0xfffffe000a11f7b0` → `0xfffffe000a22ef30` (60 → 60 instrs)
```diff
  0xfffffe000a11f898: ldp x22, x21, [sp], #0x30
- 0xfffffe000a11f89c: retabsppc 0xfffffe000a11f7b4
+ 0xfffffe000a22f01c: retabsppc 0xfffffe000a22ef34
```
##### `0xfffffe000a11f8a0` → `0xfffffe000a22f020` (39 → 39 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a11f910: add sp, sp, #0x40
- 0xfffffe000a11f914: retabsppc 0xfffffe000a11f8a4
+ 0xfffffe000a22f094: retabsppc 0xfffffe000a22f024
```
##### `0xfffffe000a11f96c` → `0xfffffe000a22f0ec` (209 → 209 instrs — refs: 'pt-region-%d', '/IODART.cpp', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a11fc14: add sp, sp, #0x110
- 0xfffffe000a11fc18: retabsppc 0xfffffe000a11f970
+ 0xfffffe000a22f398: retabsppc 0xfffffe000a22f0f0
```
##### `0xfffffe000a11fcb0` → `0xfffffe000a22f430` (83 → 83 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a11fdc4: add sp, sp, #0x30
- 0xfffffe000a11fdc8: retabsppc 0xfffffe000a11fcb4
+ 0xfffffe000a22f548: retabsppc 0xfffffe000a22f434
```
##### `0xfffffe000a11fdfc` → `0xfffffe000a22f57c` (77 → 77 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a11fed4: add sp, sp, #0x70
- 0xfffffe000a11fed8: retabsppc 0xfffffe000a11fe00
+ 0xfffffe000a22f658: retabsppc 0xfffffe000a22f580
```
##### `0xfffffe000a11ff30` → `0xfffffe000a22f6b0` (109 → 109 instrs — refs: '%s(%d): L%u(%d) page table @ %p:\n', '  %016llx', '%s L%u(%d): %04X:')
```diff
  0xfffffe000a11fff8: add sp, sp, #0x1a0
- 0xfffffe000a11fffc: retabsppc 0xfffffe000a11ff34
+ 0xfffffe000a22f77c: retabsppc 0xfffffe000a22f6b4
```
##### `0xfffffe000a1200e4` → `0xfffffe000a22f864` (50 → 50 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a12015c: add sp, sp, #0x30
- 0xfffffe000a120160: retabsppc 0xfffffe000a1200e8
+ 0xfffffe000a22f8e0: retabsppc 0xfffffe000a22f868
```
##### `0xfffffe000a1201ac` → `0xfffffe000a22f92c` (648 → 648 instrs — refs: 'real-time', 'l%u-tt-%u', '/IODART.cpp')
```diff
  0xfffffe000a120b00: add sp, sp, #0x130
- 0xfffffe000a120b04: retabsppc 0xfffffe000a1201b0
+ 0xfffffe000a230284: retabsppc 0xfffffe000a22f930
```
##### `0xfffffe000a120c18` → `0xfffffe000a230398` (57 → 57 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a120cac: add sp, sp, #0x30
- 0xfffffe000a120cb0: retabsppc 0xfffffe000a120c1c
+ 0xfffffe000a230430: retabsppc 0xfffffe000a23039c
```
##### `0xfffffe000a120d48` → `0xfffffe000a2304c8` (43 → 43 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a120dc8: add sp, sp, #0x40
- 0xfffffe000a120dcc: retabsppc 0xfffffe000a120d4c
+ 0xfffffe000a23054c: retabsppc 0xfffffe000a2304cc
```
##### `0xfffffe000a120e18` → `0xfffffe000a230598` (42 → 42 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a120e88: add sp, sp, #0x40
- 0xfffffe000a120e8c: autibsppc 0xfffffe000a120e1c
+ 0xfffffe000a23060c: autibsppc 0xfffffe000a23059c
```
##### `0xfffffe000a121320` → `0xfffffe000a230aa0` (40 → 40 instrs)
```diff
  0xfffffe000a1213b8: ldp x24, x23, [sp], #0x40
- 0xfffffe000a1213bc: retabsppc 0xfffffe000a121324
+ 0xfffffe000a230b3c: retabsppc 0xfffffe000a230aa4
```
##### `0xfffffe000a1213d8` → `0xfffffe000a230b58` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a121510: add sp, sp, #0x70
- 0xfffffe000a121514: retabsppc 0xfffffe000a1213dc
+ 0xfffffe000a230c94: retabsppc 0xfffffe000a230b5c
```
##### `0xfffffe000a12153c` → `0xfffffe000a230cbc` (171 → 171 instrs — refs: '_errorHandlerUnregister', 'IODART', '(%s) %s::%s: client_function=%p,%p clientObject=%p,%p client')
```diff
  0xfffffe000a1217ac: add sp, sp, #0xd0
- 0xfffffe000a1217b0: retabsppc 0xfffffe000a121540
+ 0xfffffe000a230f30: retabsppc 0xfffffe000a230cc0
```
##### `0xfffffe000a121824` → `0xfffffe000a230fa4` (13 → 13 instrs)
```diff
  0xfffffe000a121850: add sp, sp, #0x20
- 0xfffffe000a121854: retabsppc 0xfffffe000a121828
+ 0xfffffe000a230fd4: retabsppc 0xfffffe000a230fa8
```
##### `0xfffffe000a121858` → `0xfffffe000a230fd8` (19 → 19 instrs)
```diff
  0xfffffe000a12189c: ldp x20, x19, [sp], #0x20
- 0xfffffe000a1218a0: retabsppc 0xfffffe000a12185c
+ 0xfffffe000a231020: retabsppc 0xfffffe000a230fdc
```
##### `0xfffffe000a12192c` → `0xfffffe000a2310ac` (19 → 19 instrs — refs: 'IODARTMapperNub')
```diff
  0xfffffe000a121970: ldp x29, x30, [sp], #0x10
- 0xfffffe000a121974: retabsppc 0xfffffe000a121930
+ 0xfffffe000a2310f4: retabsppc 0xfffffe000a2310b0
```
##### `0xfffffe000a121980` → `0xfffffe000a231100` (14 → 14 instrs)
```diff
  0xfffffe000a1219b0: ldp x29, x30, [sp], #0x10
- 0xfffffe000a1219b4: retabsppc 0xfffffe000a121984
+ 0xfffffe000a231134: retabsppc 0xfffffe000a231104
```
##### `0xfffffe000a1219b8` → `0xfffffe000a231138` (14 → 14 instrs)
```diff
  0xfffffe000a1219e8: ldp x29, x30, [sp], #0x10
- 0xfffffe000a1219ec: retabsppc 0xfffffe000a1219bc
+ 0xfffffe000a23116c: retabsppc 0xfffffe000a23113c
```
##### `0xfffffe000a121a00` → `0xfffffe000a231180` (15 → 15 instrs)
```diff
  0xfffffe000a121a30: ldp x20, x19, [sp], #0x20
- 0xfffffe000a121a34: autibsppc 0xfffffe000a121a04
+ 0xfffffe000a2311b4: autibsppc 0xfffffe000a231184
```
##### `0xfffffe000a121a64` → `0xfffffe000a2311e4` (19 → 19 instrs — refs: 'IODARTMapperNub')
```diff
  0xfffffe000a121aa8: ldp x29, x30, [sp], #0x10
- 0xfffffe000a121aac: retabsppc 0xfffffe000a121a68
+ 0xfffffe000a23122c: retabsppc 0xfffffe000a2311e8
```
##### `0xfffffe000a121ab0` → `0xfffffe000a231230` (27 → 27 instrs)
```diff
  0xfffffe000a121b14: ldp x20, x19, [sp], #0x20
- 0xfffffe000a121b18: retabsppc 0xfffffe000a121ab4
+ 0xfffffe000a231298: retabsppc 0xfffffe000a231234
```
</details>
