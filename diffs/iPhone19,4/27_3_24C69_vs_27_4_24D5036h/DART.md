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
| `0xfffffe0008d166e0` | `0xfffffe0008db94d0` | `69 → 69` | `2` | — |
| `0xfffffe0008d18854` | `0xfffffe0008dbb644` | `99 → 99` | `2` | `_interruptAction`, `AppleGen3DART`, `(%s) %s::%s: DART interrupt while dirty shutdown is in progress\…`, `(%s) %s::%s: Spurious DART/SMMU interrupt: interrupt index %d\n` |
| `0xfffffe0008d190f8` | `0xfffffe0008dbbee8` | `415 → 415` | `2` | `SMMU`, `DART`, ` after shutdown`, `_fatalException`, +28 more |
| `0xfffffe0008d1a9bc` | `0xfffffe0008dbd7ac` | `28 → 28` | `2` | — |
| `0xfffffe0008d1e16c` | `0xfffffe0008dc0f5c` | `698 → 698` | `2` | `AppleHxDARTSPTM.cpp`, `"dart (%s): remapping allowed only for read-only mapping, iova %…`, `"dart (%s): map_idx oob %zu" @%s:%d`, `"dart (%s): pa %#llx len %#lx wraps around" @%s:%d`, +8 more |
| `0xfffffe0008d12ff0` | `0xfffffe0008db5de0` | `19 → 19` | `1` | `AppleGen3DART` |
| `0xfffffe0008d13044` | `0xfffffe0008db5e34` | `14 → 14` | `1` | — |
| `0xfffffe0008d1307c` | `0xfffffe0008db5e6c` | `14 → 14` | `1` | — |
| `0xfffffe0008d130c4` | `0xfffffe0008db5eb4` | `15 → 15` | `1` | — |
| `0xfffffe0008d13128` | `0xfffffe0008db5f18` | `19 → 19` | `1` | `AppleGen3DART` |
| `0xfffffe0008d13174` | `0xfffffe0008db5f64` | `27 → 27` | `1` | — |
| `0xfffffe0008d131f4` | `0xfffffe0008db5fe4` | `23 → 23` | `1` | — |
| `0xfffffe0008d13250` | `0xfffffe0008db6040` | `23 → 23` | `1` | — |
| `0xfffffe0008d132ac` | `0xfffffe0008db609c` | `539 → 539` | `1` | `start`, `AppleGen3DART`, `(%s) %s::%s: Full state capture log option ignored -- requires l…`, `dart-id`, +10 more |
| `0xfffffe0008d13b18` | `0xfffffe0008db6908` | `763 → 763` | `1` | `sids`, `bypass`, `bypass-address`, `pio-granularity`, +46 more |
| `0xfffffe0008d14704` | `0xfffffe0008db74f4` | `1295 → 1295` | `1` | `protection-granularity`, `vm-size`, `vm-base`, `vm-alignment`, +20 more |
| `0xfffffe0008d15b40` | `0xfffffe0008db8930` | `74 → 74` | `1` | `_dartSetupInstance`, ` %s completed for %s instance %d`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d15c68` | `0xfffffe0008db8a58` | `42 → 42` | `1` | `_smmuSetup`, ` %s completed for %s`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d15d10` | `0xfffffe0008db8b00` | `96 → 96` | `1` | `_smmuSetupInstance`, ` %s completed for %s instance %d`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d15e90` | `0xfffffe0008db8c80` | `501 → 501` | `1` | `dual-vc-llt-workaround-%d`, `filter-data-instance-%d`, `dapf-instance-%d`, `allow-dram-apf-slices-%d`, +8 more |
| `0xfffffe0008d16678` | `0xfffffe0008db9468` | `26 → 26` | `1` | — |
| `0xfffffe0008d167f4` | `0xfffffe0008db95e4` | `65 → 65` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d168f8` | `0xfffffe0008db96e8` | `29 → 29` | `1` | — |
| `0xfffffe0008d1696c` | `0xfffffe0008db975c` | `50 → 50` | `1` | — |
| `0xfffffe0008d16a34` | `0xfffffe0008db9824` | `80 → 80` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d16e74` | `0xfffffe0008db9c64` | `64 → 64` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d16f74` | `0xfffffe0008db9d64` | `140 → 140` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d171a4` | `0xfffffe0008db9f94` | `85 → 85` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d172f8` | `0xfffffe0008dba0e8` | `65 → 65` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0008d173fc` | `0xfffffe0008dba1ec` | `113 → 113` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleGen3DART.cpp`, `"%s: failed to create dynamic SID %u for mapper %p: 0x%x" @%s:%d` |
| `0xfffffe0008d175c0` | `0xfffffe0008dba3b0` | `142 → 142` | `1` | `AppleGen3DART.cpp`, `"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffe0008d17814` | `0xfffffe0008dba604` | `35 → 35` | `1` | — |
| `0xfffffe0008d178a0` | `0xfffffe0008dba690` | `23 → 23` | `1` | — |
| `0xfffffe0008d178fc` | `0xfffffe0008dba6ec` | `123 → 123` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d17ae8` | `0xfffffe0008dba8d8` | `43 → 43` | `1` | — |
| `0xfffffe0008d17b94` | `0xfffffe0008dba984` | `26 → 26` | `1` | — |
| `0xfffffe0008d17bfc` | `0xfffffe0008dba9ec` | `143 → 143` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0008d17e98` | `0xfffffe0008dbac88` | `176 → 176` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0008d18158` | `0xfffffe0008dbaf48` | `190 → 190` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleGen3DART.cpp`, `(%s) %s:%u: VERIFY failed`, +2 more |
| `0xfffffe0008d18450` | `0xfffffe0008dbb240` | `109 → 109` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0008d18604` | `0xfffffe0008dbb3f4` | `65 → 65` | `1` | — |
| `0xfffffe0008d18728` | `0xfffffe0008dbb518` | `75 → 75` | `1` | `%s-%d`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d189e8` | `0xfffffe0008dbb7d8` | `62 → 62` | `1` | — |
| `0xfffffe0008d18ae0` | `0xfffffe0008dbb8d0` | `114 → 114` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleGen3DART.cpp`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0008d18ca8` | `0xfffffe0008dbba98` | `215 → 215` | `1` | `AppleGen3DART.cpp`, `"%s (%p): Segment table changed: md %p page %#x segmentRefs[%#ll…`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffe0008d1900c` | `0xfffffe0008dbbdfc` | `59 → 59` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d19774` | `0xfffffe0008dbc564` | `255 → 255` | `1` | `read`, `write`, ` after shutdown`, ` when unavailable`, +11 more |
| `0xfffffe0008d19bb0` | `0xfffffe0008dbc9a0` | `304 → 304` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d1a070` | `0xfffffe0008dbce60` | `231 → 231` | `1` | — |
| `0xfffffe0008d1a40c` | `0xfffffe0008dbd1fc` | `55 → 55` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d1a4e8` | `0xfffffe0008dbd2d8` | `55 → 55` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d1a5c4` | `0xfffffe0008dbd3b4` | `175 → 175` | `1` | `_handleInterrupt`, `AppleGen3DART`, `(%s) %s::%s: DART interrupt while disabled by the client\n` |
| `0xfffffe0008d1a88c` | `0xfffffe0008dbd67c` | `29 → 29` | `1` | — |
| `0xfffffe0008d1a900` | `0xfffffe0008dbd6f0` | `47 → 47` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d1aa2c` | `0xfffffe0008dbd81c` | `97 → 97` | `1` | — |
| `0xfffffe0008d1abc0` | `0xfffffe0008dbd9b0` | `123 → 123` | `1` | — |
| `0xfffffe0008d1adac` | `0xfffffe0008dbdb9c` | `86 → 86` | `1` | — |
| `0xfffffe0008d1af04` | `0xfffffe0008dbdcf4` | `644 → 644` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d1b91c` | `0xfffffe0008dbe70c` | `170 → 170` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleGen3DART.cpp` |
| `0xfffffe0008d1bbc4` | `0xfffffe0008dbe9b4` | `44 → 44` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| … | … | … | … | _33 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 93)</i></summary>

##### `0xfffffe0008d166e0` → `0xfffffe0008db94d0` (69 → 69 instrs)
```diff
  0xfffffe0008d1672c: ldp x22, x21, [sp], #0x30
- 0xfffffe0008d16730: autibsppc 0xfffffe0008d166e4
+ 0xfffffe0008db9520: autibsppc 0xfffffe0008db94d4
  0xfffffe0008d167e4: ldp x22, x21, [sp], #0x30
- 0xfffffe0008d167e8: retabsppc 0xfffffe0008d166e4
+ 0xfffffe0008db95d8: retabsppc 0xfffffe0008db94d4
```
##### `0xfffffe0008d18854` → `0xfffffe0008dbb644` (99 → 99 instrs — refs: '_interruptAction', 'AppleGen3DART', '(%s) %s::%s: DART interrupt while dirty shutdown is in progr')
```diff
  0xfffffe0008d1897c: add sp, sp, #0x50
- 0xfffffe0008d18980: retabsppc 0xfffffe0008d18858
+ 0xfffffe0008dbb770: retabsppc 0xfffffe0008dbb648
  0xfffffe0008d189c8: add sp, sp, #0x50
- 0xfffffe0008d189cc: autibsppc 0xfffffe0008d18858
+ 0xfffffe0008dbb7bc: autibsppc 0xfffffe0008dbb648
```
##### `0xfffffe0008d190f8` → `0xfffffe0008dbbee8` (415 → 415 instrs — refs: 'SMMU', 'DART', ' after shutdown')
```diff
  0xfffffe0008d19424: add sp, sp, #0xc0
- 0xfffffe0008d19428: retabsppc 0xfffffe0008d190fc
+ 0xfffffe0008dbc218: retabsppc 0xfffffe0008dbbeec
  0xfffffe0008d1945c: ldrsw x16, [x17, x16, lsl #2]
- 0xfffffe0008d19460: adr x17, 0xfffffe0008d19460
+ 0xfffffe0008dbc250: adr x17, 0xfffffe0008dbc250
```
##### `0xfffffe0008d1a9bc` → `0xfffffe0008dbd7ac` (28 → 28 instrs)
```diff
  0xfffffe0008d1aa14: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d1aa18: autibsppc 0xfffffe0008d1a9c0
+ 0xfffffe0008dbd808: autibsppc 0xfffffe0008dbd7b0
  0xfffffe0008d1aa24: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d1aa28: retabsppc 0xfffffe0008d1a9c0
+ 0xfffffe0008dbd818: retabsppc 0xfffffe0008dbd7b0
```
##### `0xfffffe0008d1e16c` → `0xfffffe0008dc0f5c` (698 → 698 instrs — refs: 'AppleHxDARTSPTM.cpp', '"dart (%s): remapping allowed only for read-only mapping, io', '"dart (%s): map_idx oob %zu" @%s:%d')
```diff
  0xfffffe0008d1e1c8: add sp, sp, #0x140
- 0xfffffe0008d1e1cc: autibsppc 0xfffffe0008d1e170
+ 0xfffffe0008dc0fbc: autibsppc 0xfffffe0008dc0f60
  0xfffffe0008d1e298: add sp, sp, #0x140
- 0xfffffe0008d1e29c: retabsppc 0xfffffe0008d1e170
+ 0xfffffe0008dc108c: retabsppc 0xfffffe0008dc0f60
```
##### `0xfffffe0008d12ff0` → `0xfffffe0008db5de0` (19 → 19 instrs — refs: 'AppleGen3DART')
```diff
  0xfffffe0008d13034: ldp x29, x30, [sp], #0x10
- 0xfffffe0008d13038: retabsppc 0xfffffe0008d12ff4
+ 0xfffffe0008db5e28: retabsppc 0xfffffe0008db5de4
```
##### `0xfffffe0008d13044` → `0xfffffe0008db5e34` (14 → 14 instrs)
```diff
  0xfffffe0008d13074: ldp x29, x30, [sp], #0x10
- 0xfffffe0008d13078: retabsppc 0xfffffe0008d13048
+ 0xfffffe0008db5e68: retabsppc 0xfffffe0008db5e38
```
##### `0xfffffe0008d1307c` → `0xfffffe0008db5e6c` (14 → 14 instrs)
```diff
  0xfffffe0008d130ac: ldp x29, x30, [sp], #0x10
- 0xfffffe0008d130b0: retabsppc 0xfffffe0008d13080
+ 0xfffffe0008db5ea0: retabsppc 0xfffffe0008db5e70
```
##### `0xfffffe0008d130c4` → `0xfffffe0008db5eb4` (15 → 15 instrs)
```diff
  0xfffffe0008d130f4: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d130f8: autibsppc 0xfffffe0008d130c8
+ 0xfffffe0008db5ee8: autibsppc 0xfffffe0008db5eb8
```
##### `0xfffffe0008d13128` → `0xfffffe0008db5f18` (19 → 19 instrs — refs: 'AppleGen3DART')
```diff
  0xfffffe0008d1316c: ldp x29, x30, [sp], #0x10
- 0xfffffe0008d13170: retabsppc 0xfffffe0008d1312c
+ 0xfffffe0008db5f60: retabsppc 0xfffffe0008db5f1c
```
##### `0xfffffe0008d13174` → `0xfffffe0008db5f64` (27 → 27 instrs)
```diff
  0xfffffe0008d131d8: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d131dc: retabsppc 0xfffffe0008d13178
+ 0xfffffe0008db5fcc: retabsppc 0xfffffe0008db5f68
```
##### `0xfffffe0008d131f4` → `0xfffffe0008db5fe4` (23 → 23 instrs)
```diff
  0xfffffe0008d13248: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d1324c: retabsppc 0xfffffe0008d131f8
+ 0xfffffe0008db603c: retabsppc 0xfffffe0008db5fe8
```
##### `0xfffffe0008d13250` → `0xfffffe0008db6040` (23 → 23 instrs)
```diff
  0xfffffe0008d132a4: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d132a8: retabsppc 0xfffffe0008d13254
+ 0xfffffe0008db6098: retabsppc 0xfffffe0008db6044
```
##### `0xfffffe0008d132ac` → `0xfffffe0008db609c` (539 → 539 instrs — refs: 'start', 'AppleGen3DART', '(%s) %s::%s: Full state capture log option ignored -- requir')
```diff
  0xfffffe0008d13a4c: ldp x28, x27, [sp], #0x60
- 0xfffffe0008d13a50: retabsppc 0xfffffe0008d132b0
+ 0xfffffe0008db6840: retabsppc 0xfffffe0008db60a0
```
##### `0xfffffe0008d13b18` → `0xfffffe0008db6908` (763 → 763 instrs — refs: 'sids', 'bypass', 'bypass-address')
```diff
  0xfffffe0008d1462c: add sp, sp, #0x70
- 0xfffffe0008d14630: retabsppc 0xfffffe0008d13b1c
+ 0xfffffe0008db7420: retabsppc 0xfffffe0008db690c
```
##### `0xfffffe0008d14704` → `0xfffffe0008db74f4` (1295 → 1295 instrs — refs: 'protection-granularity', 'vm-size', 'vm-base')
```diff
  0xfffffe0008d15808: add sp, sp, #0x190
- 0xfffffe0008d1580c: retabsppc 0xfffffe0008d14708
+ 0xfffffe0008db85fc: retabsppc 0xfffffe0008db74f8
```
##### `0xfffffe0008d15b40` → `0xfffffe0008db8930` (74 → 74 instrs — refs: '_dartSetupInstance', ' %s completed for %s instance %d', '/AppleGen3DART.cpp')
```diff
  0xfffffe0008d15c30: add sp, sp, #0x50
- 0xfffffe0008d15c34: retabsppc 0xfffffe0008d15b44
+ 0xfffffe0008db8a24: retabsppc 0xfffffe0008db8934
```
##### `0xfffffe0008d15c68` → `0xfffffe0008db8a58` (42 → 42 instrs — refs: '_smmuSetup', ' %s completed for %s', '/AppleGen3DART.cpp')
```diff
  0xfffffe0008d15ce4: add sp, sp, #0x30
- 0xfffffe0008d15ce8: retabsppc 0xfffffe0008d15c6c
+ 0xfffffe0008db8ad8: retabsppc 0xfffffe0008db8a5c
```
##### `0xfffffe0008d15d10` → `0xfffffe0008db8b00` (96 → 96 instrs — refs: '_smmuSetupInstance', ' %s completed for %s instance %d', '/AppleGen3DART.cpp')
```diff
  0xfffffe0008d15e4c: add sp, sp, #0x60
- 0xfffffe0008d15e50: retabsppc 0xfffffe0008d15d14
+ 0xfffffe0008db8c40: retabsppc 0xfffffe0008db8b04
```
##### `0xfffffe0008d15e90` → `0xfffffe0008db8c80` (501 → 501 instrs — refs: 'dual-vc-llt-workaround-%d', 'filter-data-instance-%d', 'dapf-instance-%d')
```diff
  0xfffffe0008d1652c: ldp x28, x27, [sp], #0x60
- 0xfffffe0008d16530: retabsppc 0xfffffe0008d15e94
+ 0xfffffe0008db9320: retabsppc 0xfffffe0008db8c84
```
##### `0xfffffe0008d16678` → `0xfffffe0008db9468` (26 → 26 instrs)
```diff
  0xfffffe0008d166d4: ldp x22, x21, [sp], #0x30
- 0xfffffe0008d166d8: autibsppc 0xfffffe0008d16678
+ 0xfffffe0008db94c8: autibsppc 0xfffffe0008db9468
```
##### `0xfffffe0008d167f4` → `0xfffffe0008db95e4` (65 → 65 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008d168c0: add sp, sp, #0x50
- 0xfffffe0008d168c4: retabsppc 0xfffffe0008d167f8
+ 0xfffffe0008db96b4: retabsppc 0xfffffe0008db95e8
```
##### `0xfffffe0008d168f8` → `0xfffffe0008db96e8` (29 → 29 instrs)
```diff
  0xfffffe0008d16964: ldp x22, x21, [sp], #0x30
- 0xfffffe0008d16968: retabsppc 0xfffffe0008d168fc
+ 0xfffffe0008db9758: retabsppc 0xfffffe0008db96ec
```
##### `0xfffffe0008d1696c` → `0xfffffe0008db975c` (50 → 50 instrs)
```diff
  0xfffffe0008d16a2c: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d16a30: retabsppc 0xfffffe0008d16970
+ 0xfffffe0008db9820: retabsppc 0xfffffe0008db9760
```
##### `0xfffffe0008d16a34` → `0xfffffe0008db9824` (80 → 80 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008d16b48: add sp, sp, #0x50
- 0xfffffe0008d16b4c: retabsppc 0xfffffe0008d16a38
+ 0xfffffe0008db993c: retabsppc 0xfffffe0008db9828
```
##### `0xfffffe0008d16e74` → `0xfffffe0008db9c64` (64 → 64 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008d16f30: add sp, sp, #0x60
- 0xfffffe0008d16f34: retabsppc 0xfffffe0008d16e78
+ 0xfffffe0008db9d24: retabsppc 0xfffffe0008db9c68
```
##### `0xfffffe0008d16f74` → `0xfffffe0008db9d64` (140 → 140 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008d1716c: add sp, sp, #0x60
- 0xfffffe0008d17170: retabsppc 0xfffffe0008d16f78
+ 0xfffffe0008db9f60: retabsppc 0xfffffe0008db9d68
```
##### `0xfffffe0008d171a4` → `0xfffffe0008db9f94` (85 → 85 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008d172cc: add sp, sp, #0x60
- 0xfffffe0008d172d0: retabsppc 0xfffffe0008d171a8
+ 0xfffffe0008dba0c0: retabsppc 0xfffffe0008db9f98
```
##### `0xfffffe0008d172f8` → `0xfffffe0008dba0e8` (65 → 65 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0008d173a0: add sp, sp, #0x50
- 0xfffffe0008d173a4: retabsppc 0xfffffe0008d172fc
+ 0xfffffe0008dba194: retabsppc 0xfffffe0008dba0ec
```
##### `0xfffffe0008d173fc` → `0xfffffe0008dba1ec` (113 → 113 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleGen3DART.cpp')
```diff
  0xfffffe0008d17548: add sp, sp, #0x60
- 0xfffffe0008d1754c: retabsppc 0xfffffe0008d17400
+ 0xfffffe0008dba33c: retabsppc 0xfffffe0008dba1f0
```
##### `0xfffffe0008d175c0` → `0xfffffe0008dba3b0` (142 → 142 instrs — refs: 'AppleGen3DART.cpp', '"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d', '/AppleGen3DART.cpp')
```diff
  0xfffffe0008d177a4: add sp, sp, #0x70
- 0xfffffe0008d177a8: retabsppc 0xfffffe0008d175c4
+ 0xfffffe0008dba598: retabsppc 0xfffffe0008dba3b4
```
##### `0xfffffe0008d17814` → `0xfffffe0008dba604` (35 → 35 instrs)
```diff
  0xfffffe0008d17898: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d1789c: retabsppc 0xfffffe0008d17818
+ 0xfffffe0008dba68c: retabsppc 0xfffffe0008dba608
```
##### `0xfffffe0008d178a0` → `0xfffffe0008dba690` (23 → 23 instrs)
```diff
  0xfffffe0008d178f0: ldp x22, x21, [sp], #0x30
- 0xfffffe0008d178f4: autibsppc 0xfffffe0008d178a4
+ 0xfffffe0008dba6e4: autibsppc 0xfffffe0008dba694
```
##### `0xfffffe0008d178fc` → `0xfffffe0008dba6ec` (123 → 123 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008d17abc: add sp, sp, #0x50
- 0xfffffe0008d17ac0: retabsppc 0xfffffe0008d17900
+ 0xfffffe0008dba8b0: retabsppc 0xfffffe0008dba6f0
```
##### `0xfffffe0008d17ae8` → `0xfffffe0008dba8d8` (43 → 43 instrs)
```diff
  0xfffffe0008d17b8c: ldp x24, x23, [sp], #0x40
- 0xfffffe0008d17b90: retabsppc 0xfffffe0008d17aec
+ 0xfffffe0008dba980: retabsppc 0xfffffe0008dba8dc
```
##### `0xfffffe0008d17b94` → `0xfffffe0008dba984` (26 → 26 instrs)
```diff
  0xfffffe0008d17be8: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d17bec: autibsppc 0xfffffe0008d17b98
+ 0xfffffe0008dba9dc: autibsppc 0xfffffe0008dba988
```
##### `0xfffffe0008d17bfc` → `0xfffffe0008dba9ec` (143 → 143 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0008d17db4: add sp, sp, #0x90
- 0xfffffe0008d17db8: retabsppc 0xfffffe0008d17c00
+ 0xfffffe0008dbaba8: retabsppc 0xfffffe0008dba9f0
```
##### `0xfffffe0008d17e98` → `0xfffffe0008dbac88` (176 → 176 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0008d180b0: add sp, sp, #0xa0
- 0xfffffe0008d180b4: retabsppc 0xfffffe0008d17e9c
+ 0xfffffe0008dbaea4: retabsppc 0xfffffe0008dbac8c
```
##### `0xfffffe0008d18158` → `0xfffffe0008dbaf48` (190 → 190 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleGen3DART.cpp')
```diff
  0xfffffe0008d18350: add sp, sp, #0xd0
- 0xfffffe0008d18354: retabsppc 0xfffffe0008d1815c
+ 0xfffffe0008dbb144: retabsppc 0xfffffe0008dbaf4c
```
##### `0xfffffe0008d18450` → `0xfffffe0008dbb240` (109 → 109 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0008d1858c: add sp, sp, #0x60
- 0xfffffe0008d18590: retabsppc 0xfffffe0008d18454
+ 0xfffffe0008dbb380: retabsppc 0xfffffe0008dbb244
```
</details>

## `com.apple.driver.AudioSharedDARTMapperProxy` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe0007db6ab0` → `0xfffffe0007de7c80`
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
| `0xfffffe000a9c44e0` | `0xfffffe000aad3930` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a9c4534` | `0xfffffe000aad3984` | `15 → 15` | `1` | — |
| `0xfffffe000a9c4570` | `0xfffffe000aad39c0` | `15 → 15` | `1` | — |
| `0xfffffe000a9c45ac` | `0xfffffe000aad39fc` | `38 → 38` | `1` | — |
| `0xfffffe000a9c4644` | `0xfffffe000aad3a94` | `38 → 38` | `1` | — |
| `0xfffffe000a9c46dc` | `0xfffffe000aad3b2c` | `15 → 15` | `1` | — |
| `0xfffffe000a9c4740` | `0xfffffe000aad3b90` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a9c478c` | `0xfffffe000aad3bdc` | `28 → 28` | `1` | — |
| `0xfffffe000a9c4810` | `0xfffffe000aad3c60` | `24 → 24` | `1` | — |
| `0xfffffe000a9c4870` | `0xfffffe000aad3cc0` | `24 → 24` | `1` | — |
| `0xfffffe000a9c48d0` | `0xfffffe000aad3d20` | `156 → 156` | `1` | — |
| `0xfffffe000a9c4b40` | `0xfffffe000aad3f90` | `56 → 56` | `1` | — |
| `0xfffffe000a9c4c20` | `0xfffffe000aad4070` | `106 → 106` | `1` | — |
| `0xfffffe000a9c4dc8` | `0xfffffe000aad4218` | `21 → 21` | `1` | — |
| `0xfffffe000a9c4e40` | `0xfffffe000aad4290` | `21 → 21` | `1` | — |
| `0xfffffe000a9c4e94` | `0xfffffe000aad42e4` | `18 → 18` | `1` | — |
| `0xfffffe000a9c4edc` | `0xfffffe000aad432c` | `15 → 15` | `1` | — |
| `0xfffffe000a9c4f20` | `0xfffffe000aad4370` | `21 → 21` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a9c4f84` | `0xfffffe000aad43d4` | `7 → 7` | `1` | `/Library/Caches/com.apple.xbs/9C4405D7-DC7C-41EB-84C3-07D830BF2E…`, `/Library/Caches/com.apple.xbs/FC30A6DA-7908-478A-BB11-968B807056…` |
| `0xfffffe000a9c4fd0` | `0xfffffe000aad4420` | `51 → 51` | `1` | — |
| `0xfffffe000a9c509c` | `0xfffffe000aad44ec` | `65 → 65` | `1` | — |
| `0xfffffe000a9c558c` | `0xfffffe000aad49dc` | `230 → 230` | `1` | — |
| `0xfffffe000a9c5c80` | `0xfffffe000aad50d0` | `210 → 210` | `1` | — |
| `0xfffffe000a9c5fc8` | `0xfffffe000aad5418` | `210 → 210` | `1` | — |
| `0xfffffe000a9c6310` | `0xfffffe000aad5760` | `22 → 22` | `1` | — |
| `0xfffffe000a9c6368` | `0xfffffe000aad57b8` | `29 → 29` | `1` | — |
| `0xfffffe000a9c63f8` | `0xfffffe000aad5848` | `11 → 11` | `1` | — |
| `0xfffffe000a9c6424` | `0xfffffe000aad5874` | `47 → 47` | `1` | — |
| `0xfffffe000a9c64e0` | `0xfffffe000aad5930` | `401 → 401` | `1` | — |
| `0xfffffe000a9c6b24` | `0xfffffe000aad5f74` | `174 → 174` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9c6ddc` | `0xfffffe000aad622c` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9c706c` | `0xfffffe000aad64bc` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9c7308` | `0xfffffe000aad6758` | `139 → 139` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9c7534` | `0xfffffe000aad6984` | `152 → 152` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a9c78a0` | `0xfffffe000aad6cf0` | `144 → 144` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9c7ae0` | `0xfffffe000aad6f30` | `163 → 163` | `1` | — |
| `0xfffffe000a9c7d78` | `0xfffffe000aad71c8` | `95 → 95` | `1` | — |
| `0xfffffe000a9c7ef4` | `0xfffffe000aad7344` | `115 → 115` | `1` | — |
| `0xfffffe000a9c80cc` | `0xfffffe000aad751c` | `93 → 93` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9c8240` | `0xfffffe000aad7690` | `102 → 102` | `1` | — |
| `0xfffffe000a9c83d8` | `0xfffffe000aad7828` | `57 → 57` | `1` | — |
| `0xfffffe000a9c84bc` | `0xfffffe000aad790c` | `279 → 279` | `1` | — |
| `0xfffffe000a9c8918` | `0xfffffe000aad7d68` | `136 → 136` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9c8b38` | `0xfffffe000aad7f88` | `151 → 151` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a9c8da0` | `0xfffffe000aad81f0` | `133 → 133` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9c8fb4` | `0xfffffe000aad8404` | `150 → 150` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a9c9218` | `0xfffffe000aad8668` | `64 → 64` | `1` | — |
| `0xfffffe000a9c9318` | `0xfffffe000aad8768` | `89 → 89` | `1` | — |
| `0xfffffe000a9c947c` | `0xfffffe000aad88cc` | `102 → 102` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9c9614` | `0xfffffe000aad8a64` | `101 → 101` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a9c9894` | `0xfffffe000aad8ce4` | `26 → 26` | `1` | `started` |
| `0xfffffe000a9c98fc` | `0xfffffe000aad8d4c` | `24 → 24` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a9c995c` | `0xfffffe000aad8dac` | `25 → 25` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a9c99c0` | `0xfffffe000aad8e10` | `26 → 26` | `1` | `!((mExclaveCommsEndpoint) == nullptr)` |
| `0xfffffe000a9c9a28` | `0xfffffe000aad8e78` | `26 → 26` | `1` | `!((mWorkLoop) == nullptr)` |
| `0xfffffe000a9c9a90` | `0xfffffe000aad8ee0` | `26 → 26` | `1` | `!((provider) == nullptr)` |
| `0xfffffe000a9c9af8` | `0xfffffe000aad8f48` | `26 → 26` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a9c9b60` | `0xfffffe000aad8fb0` | `26 → 26` | `1` | `ret = ret == 0 ` |

<details>
<summary><i>View normalized instruction diffs (top 40 of 58)</i></summary>

##### `0xfffffe000a9c44e0` → `0xfffffe000aad3930` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a9c4524: ldp x29, x30, [sp], #0x10
- 0xfffffe000a9c4528: retabsppc 0xfffffe000a9c44e4
+ 0xfffffe000aad3978: retabsppc 0xfffffe000aad3934
```
##### `0xfffffe000a9c4534` → `0xfffffe000aad3984` (15 → 15 instrs)
```diff
  0xfffffe000a9c4568: ldp x29, x30, [sp], #0x10
- 0xfffffe000a9c456c: retabsppc 0xfffffe000a9c4538
+ 0xfffffe000aad39bc: retabsppc 0xfffffe000aad3988
```
##### `0xfffffe000a9c4570` → `0xfffffe000aad39c0` (15 → 15 instrs)
```diff
  0xfffffe000a9c45a4: ldp x29, x30, [sp], #0x10
- 0xfffffe000a9c45a8: retabsppc 0xfffffe000a9c4574
+ 0xfffffe000aad39f8: retabsppc 0xfffffe000aad39c4
```
##### `0xfffffe000a9c45ac` → `0xfffffe000aad39fc` (38 → 38 instrs)
```diff
  0xfffffe000a9c4638: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9c463c: autibsppc 0xfffffe000a9c45b0
+ 0xfffffe000aad3a8c: autibsppc 0xfffffe000aad3a00
```
##### `0xfffffe000a9c4644` → `0xfffffe000aad3a94` (38 → 38 instrs)
```diff
  0xfffffe000a9c46d0: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9c46d4: autibsppc 0xfffffe000a9c4648
+ 0xfffffe000aad3b24: autibsppc 0xfffffe000aad3a98
```
##### `0xfffffe000a9c46dc` → `0xfffffe000aad3b2c` (15 → 15 instrs)
```diff
  0xfffffe000a9c470c: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9c4710: autibsppc 0xfffffe000a9c46e0
+ 0xfffffe000aad3b60: autibsppc 0xfffffe000aad3b30
```
##### `0xfffffe000a9c4740` → `0xfffffe000aad3b90` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a9c4784: ldp x29, x30, [sp], #0x10
- 0xfffffe000a9c4788: retabsppc 0xfffffe000a9c4744
+ 0xfffffe000aad3bd8: retabsppc 0xfffffe000aad3b94
```
##### `0xfffffe000a9c478c` → `0xfffffe000aad3bdc` (28 → 28 instrs)
```diff
  0xfffffe000a9c47f4: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9c47f8: retabsppc 0xfffffe000a9c4790
+ 0xfffffe000aad3c48: retabsppc 0xfffffe000aad3be0
```
##### `0xfffffe000a9c4810` → `0xfffffe000aad3c60` (24 → 24 instrs)
```diff
  0xfffffe000a9c4868: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9c486c: retabsppc 0xfffffe000a9c4814
+ 0xfffffe000aad3cbc: retabsppc 0xfffffe000aad3c64
```
##### `0xfffffe000a9c4870` → `0xfffffe000aad3cc0` (24 → 24 instrs)
```diff
  0xfffffe000a9c48c8: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9c48cc: retabsppc 0xfffffe000a9c4874
+ 0xfffffe000aad3d1c: retabsppc 0xfffffe000aad3cc4
```
##### `0xfffffe000a9c48d0` → `0xfffffe000aad3d20` (156 → 156 instrs)
```diff
  0xfffffe000a9c4b38: add sp, sp, #0x40
- 0xfffffe000a9c4b3c: retabsppc 0xfffffe000a9c48d4
+ 0xfffffe000aad3f8c: retabsppc 0xfffffe000aad3d24
```
##### `0xfffffe000a9c4b40` → `0xfffffe000aad3f90` (56 → 56 instrs)
```diff
  0xfffffe000a9c4c18: add sp, sp, #0xa0
- 0xfffffe000a9c4c1c: retabsppc 0xfffffe000a9c4b44
+ 0xfffffe000aad406c: retabsppc 0xfffffe000aad3f94
```
##### `0xfffffe000a9c4c20` → `0xfffffe000aad4070` (106 → 106 instrs)
```diff
  0xfffffe000a9c4d98: add sp, sp, #0x70
- 0xfffffe000a9c4d9c: retabsppc 0xfffffe000a9c4c24
+ 0xfffffe000aad41ec: retabsppc 0xfffffe000aad4074
```
##### `0xfffffe000a9c4dc8` → `0xfffffe000aad4218` (21 → 21 instrs)
```diff
  0xfffffe000a9c4e14: add sp, sp, #0x30
- 0xfffffe000a9c4e18: retabsppc 0xfffffe000a9c4dcc
+ 0xfffffe000aad4268: retabsppc 0xfffffe000aad421c
```
##### `0xfffffe000a9c4e40` → `0xfffffe000aad4290` (21 → 21 instrs)
```diff
  0xfffffe000a9c4e8c: add sp, sp, #0x30
- 0xfffffe000a9c4e90: retabsppc 0xfffffe000a9c4e44
+ 0xfffffe000aad42e0: retabsppc 0xfffffe000aad4294
```
##### `0xfffffe000a9c4e94` → `0xfffffe000aad42e4` (18 → 18 instrs)
```diff
  0xfffffe000a9c4ed0: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9c4ed4: autibsppc 0xfffffe000a9c4e98
+ 0xfffffe000aad4324: autibsppc 0xfffffe000aad42e8
```
##### `0xfffffe000a9c4edc` → `0xfffffe000aad432c` (15 → 15 instrs)
```diff
  0xfffffe000a9c4f0c: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9c4f10: autibsppc 0xfffffe000a9c4ee0
+ 0xfffffe000aad4360: autibsppc 0xfffffe000aad4330
```
##### `0xfffffe000a9c4f20` → `0xfffffe000aad4370` (21 → 21 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a9c4f6c: ldp x29, x30, [sp], #0x10
- 0xfffffe000a9c4f70: retabsppc 0xfffffe000a9c4f24
+ 0xfffffe000aad43c0: retabsppc 0xfffffe000aad4374
```
##### `0xfffffe000a9c4f84` → `0xfffffe000aad43d4` (7 → 7 instrs — refs: '/Library/Caches/com.apple.xbs/9C4405D7-DC7C-41EB-84C3-07D830', '/Library/Caches/com.apple.xbs/FC30A6DA-7908-478A-BB11-968B80')
```diff
  0xfffffe000a9c4f88: adrp x8, 0xfffffe0007db7000
- 0xfffffe000a9c4f8c: add x8, x8, #0x1aa
+ 0xfffffe000aad43dc: add x8, x8, #0x37a
```
##### `0xfffffe000a9c4fd0` → `0xfffffe000aad4420` (51 → 51 instrs)
```diff
  0xfffffe000a9c5090: add sp, sp, #0xf0
- 0xfffffe000a9c5094: retabsppc 0xfffffe000a9c4fd4
+ 0xfffffe000aad44e4: retabsppc 0xfffffe000aad4424
```
##### `0xfffffe000a9c509c` → `0xfffffe000aad44ec` (65 → 65 instrs)
```diff
  0xfffffe000a9c5194: add sp, sp, #0x110
- 0xfffffe000a9c5198: retabsppc 0xfffffe000a9c50a0
+ 0xfffffe000aad45e8: retabsppc 0xfffffe000aad44f0
```
##### `0xfffffe000a9c558c` → `0xfffffe000aad49dc` (230 → 230 instrs)
```diff
  0xfffffe000a9c5914: add sp, sp, #0x150
- 0xfffffe000a9c5918: retabsppc 0xfffffe000a9c5590
+ 0xfffffe000aad4d68: retabsppc 0xfffffe000aad49e0
```
##### `0xfffffe000a9c5c80` → `0xfffffe000aad50d0` (210 → 210 instrs)
```diff
  0xfffffe000a9c5fb8: add sp, sp, #0x130
- 0xfffffe000a9c5fbc: retabsppc 0xfffffe000a9c5c84
+ 0xfffffe000aad540c: retabsppc 0xfffffe000aad50d4
```
##### `0xfffffe000a9c5fc8` → `0xfffffe000aad5418` (210 → 210 instrs)
```diff
  0xfffffe000a9c6300: add sp, sp, #0x130
- 0xfffffe000a9c6304: retabsppc 0xfffffe000a9c5fcc
+ 0xfffffe000aad5754: retabsppc 0xfffffe000aad541c
```
##### `0xfffffe000a9c6310` → `0xfffffe000aad5760` (22 → 22 instrs)
```diff
  0xfffffe000a9c6360: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9c6364: retabsppc 0xfffffe000a9c6314
+ 0xfffffe000aad57b4: retabsppc 0xfffffe000aad5764
```
##### `0xfffffe000a9c6368` → `0xfffffe000aad57b8` (29 → 29 instrs)
```diff
  0xfffffe000a9c63d4: ldp x22, x21, [sp], #0x30
- 0xfffffe000a9c63d8: retabsppc 0xfffffe000a9c636c
+ 0xfffffe000aad5828: retabsppc 0xfffffe000aad57bc
```
##### `0xfffffe000a9c63f8` → `0xfffffe000aad5848` (11 → 11 instrs)
```diff
  0xfffffe000a9c641c: add sp, sp, #0x20
- 0xfffffe000a9c6420: retabsppc 0xfffffe000a9c63fc
+ 0xfffffe000aad5870: retabsppc 0xfffffe000aad584c
```
##### `0xfffffe000a9c6424` → `0xfffffe000aad5874` (47 → 47 instrs)
```diff
  0xfffffe000a9c64d8: add sp, sp, #0x60
- 0xfffffe000a9c64dc: retabsppc 0xfffffe000a9c6428
+ 0xfffffe000aad592c: retabsppc 0xfffffe000aad5878
```
##### `0xfffffe000a9c64e0` → `0xfffffe000aad5930` (401 → 401 instrs)
```diff
  0xfffffe000a9c6af0: add sp, sp, #0xf0
- 0xfffffe000a9c6af4: retabsppc 0xfffffe000a9c64e4
+ 0xfffffe000aad5f44: retabsppc 0xfffffe000aad5934
```
##### `0xfffffe000a9c6b24` → `0xfffffe000aad5f74` (174 → 174 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a9c6db0: add sp, sp, #0x60
- 0xfffffe000a9c6db4: retabsppc 0xfffffe000a9c6b28
+ 0xfffffe000aad6204: retabsppc 0xfffffe000aad5f78
```
##### `0xfffffe000a9c6ddc` → `0xfffffe000aad622c` (164 → 164 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a9c7040: add sp, sp, #0x60
- 0xfffffe000a9c7044: retabsppc 0xfffffe000a9c6de0
+ 0xfffffe000aad6494: retabsppc 0xfffffe000aad6230
```
##### `0xfffffe000a9c706c` → `0xfffffe000aad64bc` (164 → 164 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a9c72d0: add sp, sp, #0x60
- 0xfffffe000a9c72d4: retabsppc 0xfffffe000a9c7070
+ 0xfffffe000aad6724: retabsppc 0xfffffe000aad64c0
```
##### `0xfffffe000a9c7308` → `0xfffffe000aad6758` (139 → 139 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a9c74c8: add sp, sp, #0x120
- 0xfffffe000a9c74cc: retabsppc 0xfffffe000a9c730c
+ 0xfffffe000aad691c: retabsppc 0xfffffe000aad675c
```
##### `0xfffffe000a9c7534` → `0xfffffe000aad6984` (152 → 152 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffe000a9c7750: add sp, sp, #0x130
- 0xfffffe000a9c7754: retabsppc 0xfffffe000a9c7538
+ 0xfffffe000aad6ba4: retabsppc 0xfffffe000aad6988
```
##### `0xfffffe000a9c78a0` → `0xfffffe000aad6cf0` (144 → 144 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a9c7aa4: add sp, sp, #0x120
- 0xfffffe000a9c7aa8: retabsppc 0xfffffe000a9c78a4
+ 0xfffffe000aad6ef8: retabsppc 0xfffffe000aad6cf4
```
##### `0xfffffe000a9c7ae0` → `0xfffffe000aad6f30` (163 → 163 instrs)
```diff
  0xfffffe000a9c7d48: add sp, sp, #0x140
- 0xfffffe000a9c7d4c: retabsppc 0xfffffe000a9c7ae4
+ 0xfffffe000aad719c: retabsppc 0xfffffe000aad6f34
```
##### `0xfffffe000a9c7d78` → `0xfffffe000aad71c8` (95 → 95 instrs)
```diff
  0xfffffe000a9c7ee0: add sp, sp, #0xf0
- 0xfffffe000a9c7ee4: retabsppc 0xfffffe000a9c7d7c
+ 0xfffffe000aad7334: retabsppc 0xfffffe000aad71cc
```
##### `0xfffffe000a9c7ef4` → `0xfffffe000aad7344` (115 → 115 instrs)
```diff
  0xfffffe000a9c80b4: add sp, sp, #0x160
- 0xfffffe000a9c80b8: retabsppc 0xfffffe000a9c7ef8
+ 0xfffffe000aad7508: retabsppc 0xfffffe000aad7348
```
##### `0xfffffe000a9c80cc` → `0xfffffe000aad751c` (93 → 93 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a9c8214: add sp, sp, #0x120
- 0xfffffe000a9c8218: retabsppc 0xfffffe000a9c80d0
+ 0xfffffe000aad7668: retabsppc 0xfffffe000aad7520
```
##### `0xfffffe000a9c8240` → `0xfffffe000aad7690` (102 → 102 instrs)
```diff
  0xfffffe000a9c83c4: add sp, sp, #0x110
- 0xfffffe000a9c83c8: retabsppc 0xfffffe000a9c8244
+ 0xfffffe000aad7818: retabsppc 0xfffffe000aad7694
```
</details>

## `com.apple.driver.IODARTFamily` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe00079d31a0` → `0xfffffe0007a01f20`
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
| `0xfffffe000a0b2640` | `0xfffffe000a1c0d00` | `280 → 280` | `7` | — |
| `0xfffffe000a0bd354` | `0xfffffe000a1cba14` | `375 → 375` | `4` | `callPlatformFunction`, `IODARTMapper`, `(%s) %s::%s: passed object %p is not IODARTVMAllocator\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a0b34e0` | `0xfffffe000a1c1ba0` | `30 → 30` | `2` | — |
| `0xfffffe000a0b8510` | `0xfffffe000a1c6bd0` | `95 → 95` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0b8ac4` | `0xfffffe000a1c7184` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0b8b48` | `0xfffffe000a1c7208` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0b9054` | `0xfffffe000a1c7714` | `78 → 78` | `2` | `_iomdCacheReclaimStop`, `IODARTMapper`, `(%s) %s::%s: result=%d,_reclaimScheduled=%d\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a0bb610` | `0xfffffe000a1c9cd0` | `112 → 112` | `2` | `_iovmFree`, `IODARTMapper`, `(%s) %s::%s: free request at 0x%08x has different number of clie…`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a0c1b34` | `0xfffffe000a1d01f4` | `388 → 388` | `2` | `retrieveVMLimits`, `externalMethod`, `IODARTMapperClient`, `(%s) %s::%s: GetAllocations: no structure or descriptor\n` |
| `0xfffffe000a0b04c0` | `0xfffffe000a1beb80` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a0b0514` | `0xfffffe000a1bebd4` | `17 → 17` | `1` | `dead-mappings` |
| `0xfffffe000a0b0570` | `0xfffffe000a1bec30` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a0b05f4` | `0xfffffe000a1becb4` | `367 → 367` | `1` | `dart-options`, `smmu-options`, `manual-availability`, `relaxed-rw-protections`, +12 more |
| `0xfffffe000a0b0bb0` | `0xfffffe000a1bf270` | `31 → 31` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0b0c2c` | `0xfffffe000a1bf2ec` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0b0d90` | `0xfffffe000a1bf450` | `45 → 45` | `1` | — |
| `0xfffffe000a0b0e44` | `0xfffffe000a1bf504` | `13 → 13` | `1` | — |
| `0xfffffe000a0b0e94` | `0xfffffe000a1bf554` | `39 → 39` | `1` | — |
| `0xfffffe000a0b0f30` | `0xfffffe000a1bf5f0` | `60 → 60` | `1` | — |
| `0xfffffe000a0b1020` | `0xfffffe000a1bf6e0` | `39 → 39` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0b10ec` | `0xfffffe000a1bf7ac` | `209 → 209` | `1` | `pt-region-%d`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0b1430` | `0xfffffe000a1bfaf0` | `83 → 83` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0b157c` | `0xfffffe000a1bfc3c` | `77 → 77` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a0b16b0` | `0xfffffe000a1bfd70` | `109 → 109` | `1` | `%s(%d): L%u(%d) page table @ %p:\n`, `  %016llx`, `%s L%u(%d): %04X:`, `%s\n` |
| `0xfffffe000a0b1864` | `0xfffffe000a1bff24` | `50 → 50` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a0b192c` | `0xfffffe000a1bffec` | `648 → 648` | `1` | `real-time`, `l%u-tt-%u`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, +3 more |
| `0xfffffe000a0b2398` | `0xfffffe000a1c0a58` | `57 → 57` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a0b24c8` | `0xfffffe000a1c0b88` | `43 → 43` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0b2598` | `0xfffffe000a1c0c58` | `42 → 42` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0b2aa0` | `0xfffffe000a1c1160` | `40 → 40` | `1` | — |
| `0xfffffe000a0b2b58` | `0xfffffe000a1c1218` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0b2cbc` | `0xfffffe000a1c137c` | `171 → 171` | `1` | `_errorHandlerUnregister`, `IODART`, `(%s) %s::%s: client_function=%p,%p clientObject=%p,%p clientOpti…`, `/IODART.cpp`, +1 more |
| `0xfffffe000a0b2fa4` | `0xfffffe000a1c1664` | `13 → 13` | `1` | — |
| `0xfffffe000a0b2fd8` | `0xfffffe000a1c1698` | `19 → 19` | `1` | — |
| `0xfffffe000a0b30ac` | `0xfffffe000a1c176c` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a0b3100` | `0xfffffe000a1c17c0` | `14 → 14` | `1` | — |
| `0xfffffe000a0b3138` | `0xfffffe000a1c17f8` | `14 → 14` | `1` | — |
| `0xfffffe000a0b3180` | `0xfffffe000a1c1840` | `15 → 15` | `1` | — |
| `0xfffffe000a0b31e4` | `0xfffffe000a1c18a4` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a0b3230` | `0xfffffe000a1c18f0` | `27 → 27` | `1` | — |
| `0xfffffe000a0b32b0` | `0xfffffe000a1c1970` | `23 → 23` | `1` | — |
| `0xfffffe000a0b330c` | `0xfffffe000a1c19cc` | `23 → 23` | `1` | — |
| `0xfffffe000a0b3368` | `0xfffffe000a1c1a28` | `27 → 27` | `1` | — |
| `0xfffffe000a0b33d4` | `0xfffffe000a1c1a94` | `45 → 45` | `1` | — |
| `0xfffffe000a0b3488` | `0xfffffe000a1c1b48` | `22 → 22` | `1` | — |
| `0xfffffe000a0b3628` | `0xfffffe000a1c1ce8` | `38 → 38` | `1` | `IODART`, `IODARTMapperNub` |
| `0xfffffe000a0b36c0` | `0xfffffe000a1c1d80` | `12 → 12` | `1` | — |
| `0xfffffe000a0b370c` | `0xfffffe000a1c1dcc` | `19 → 19` | `1` | `IODARTClient` |
| `0xfffffe000a0b3760` | `0xfffffe000a1c1e20` | `14 → 14` | `1` | — |
| `0xfffffe000a0b3798` | `0xfffffe000a1c1e58` | `14 → 14` | `1` | — |
| `0xfffffe000a0b37e0` | `0xfffffe000a1c1ea0` | `15 → 15` | `1` | — |
| `0xfffffe000a0b3844` | `0xfffffe000a1c1f04` | `19 → 19` | `1` | `IODARTClient` |
| `0xfffffe000a0b3890` | `0xfffffe000a1c1f50` | `27 → 27` | `1` | — |
| `0xfffffe000a0b3910` | `0xfffffe000a1c1fd0` | `23 → 23` | `1` | — |
| `0xfffffe000a0b396c` | `0xfffffe000a1c202c` | `23 → 23` | `1` | — |
| `0xfffffe000a0b39d0` | `0xfffffe000a1c2090` | `33 → 33` | `1` | — |
| `0xfffffe000a0b3a54` | `0xfffffe000a1c2114` | `77 → 77` | `1` | `destroyMapper` |
| `0xfffffe000a0b3b88` | `0xfffffe000a1c2248` | `32 → 32` | `1` | — |
| `0xfffffe000a0b3c08` | `0xfffffe000a1c22c8` | `96 → 96` | `1` | `_mapClientBuffer`, `IODARTClient`, `(%s) %s::%s: descriptor map failed\n`, `/IODARTClient.cpp`, +1 more |
| `0xfffffe000a0b3d88` | `0xfffffe000a1c2448` | `62 → 62` | `1` | — |
| … | … | … | … | _154 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 214)</i></summary>

##### `0xfffffe000a0b2640` → `0xfffffe000a1c0d00` (280 → 280 instrs)
```diff
  0xfffffe000a0b26ec: ldp x26, x25, [sp], #0x50
- 0xfffffe000a0b26f0: autibsppc 0xfffffe000a0b2644
+ 0xfffffe000a1c0db0: autibsppc 0xfffffe000a1c0d04
  0xfffffe000a0b2738: ldp x26, x25, [sp], #0x50
- 0xfffffe000a0b273c: autibsppc 0xfffffe000a0b2644
+ 0xfffffe000a1c0dfc: autibsppc 0xfffffe000a1c0d04
  0xfffffe000a0b2770: ldp x26, x25, [sp], #0x50
- 0xfffffe000a0b2774: retabsppc 0xfffffe000a0b2644
+ 0xfffffe000a1c0e34: retabsppc 0xfffffe000a1c0d04
  0xfffffe000a0b285c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a0b2860: autibsppc 0xfffffe000a0b2644
+ 0xfffffe000a1c0f20: autibsppc 0xfffffe000a1c0d04
  0xfffffe000a0b2930: ldp x26, x25, [sp], #0x50
- 0xfffffe000a0b2934: autibsppc 0xfffffe000a0b2644
+ 0xfffffe000a1c0ff4: autibsppc 0xfffffe000a1c0d04
  0xfffffe000a0b29d8: ldp x26, x25, [sp], #0x50
- 0xfffffe000a0b29dc: autibsppc 0xfffffe000a0b2644
+ 0xfffffe000a1c109c: autibsppc 0xfffffe000a1c0d04
  0xfffffe000a0b2a8c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a0b2a90: autibsppc 0xfffffe000a0b2644
+ 0xfffffe000a1c1150: autibsppc 0xfffffe000a1c0d04
```
##### `0xfffffe000a0bd354` → `0xfffffe000a1cba14` (375 → 375 instrs — refs: 'callPlatformFunction', 'IODARTMapper', '(%s) %s::%s: passed object %p is not IODARTVMAllocator\n')
```diff
  0xfffffe000a0bd5b8: add sp, sp, #0x90
- 0xfffffe000a0bd5bc: autibsppc 0xfffffe000a0bd358
+ 0xfffffe000a1cbc7c: autibsppc 0xfffffe000a1cba18
  0xfffffe000a0bd650: add sp, sp, #0x90
- 0xfffffe000a0bd654: autibsppc 0xfffffe000a0bd358
+ 0xfffffe000a1cbd14: autibsppc 0xfffffe000a1cba18
  0xfffffe000a0bd75c: add sp, sp, #0x90
- 0xfffffe000a0bd760: retabsppc 0xfffffe000a0bd358
+ 0xfffffe000a1cbe20: retabsppc 0xfffffe000a1cba18
  0xfffffe000a0bd7a0: add sp, sp, #0x90
- 0xfffffe000a0bd7a4: autibsppc 0xfffffe000a0bd358
+ 0xfffffe000a1cbe64: autibsppc 0xfffffe000a1cba18
```
##### `0xfffffe000a0b34e0` → `0xfffffe000a1c1ba0` (30 → 30 instrs)
```diff
  0xfffffe000a0b3518: ldp x22, x21, [sp], #0x30
- 0xfffffe000a0b351c: retabsppc 0xfffffe000a0b34e4
+ 0xfffffe000a1c1bdc: retabsppc 0xfffffe000a1c1ba4
  0xfffffe000a0b3544: ldp x22, x21, [sp], #0x30
- 0xfffffe000a0b3548: autibsppc 0xfffffe000a0b34e4
+ 0xfffffe000a1c1c08: autibsppc 0xfffffe000a1c1ba4
```
##### `0xfffffe000a0b8510` → `0xfffffe000a1c6bd0` (95 → 95 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0b855c: add sp, sp, #0x40
- 0xfffffe000a0b8560: retabsppc 0xfffffe000a0b8514
+ 0xfffffe000a1c6c20: retabsppc 0xfffffe000a1c6bd4
  0xfffffe000a0b8628: add sp, sp, #0x40
- 0xfffffe000a0b862c: autibsppc 0xfffffe000a0b8514
+ 0xfffffe000a1c6cec: autibsppc 0xfffffe000a1c6bd4
```
##### `0xfffffe000a0b8ac4` → `0xfffffe000a1c7184` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0b8b08: add sp, sp, #0x40
- 0xfffffe000a0b8b0c: autibsppc 0xfffffe000a0b8ac8
+ 0xfffffe000a1c71cc: autibsppc 0xfffffe000a1c7188
  0xfffffe000a0b8b1c: add sp, sp, #0x40
- 0xfffffe000a0b8b20: retabsppc 0xfffffe000a0b8ac8
+ 0xfffffe000a1c71e0: retabsppc 0xfffffe000a1c7188
```
##### `0xfffffe000a0b8b48` → `0xfffffe000a1c7208` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0b8b8c: add sp, sp, #0x40
- 0xfffffe000a0b8b90: autibsppc 0xfffffe000a0b8b4c
+ 0xfffffe000a1c7250: autibsppc 0xfffffe000a1c720c
  0xfffffe000a0b8ba0: add sp, sp, #0x40
- 0xfffffe000a0b8ba4: retabsppc 0xfffffe000a0b8b4c
+ 0xfffffe000a1c7264: retabsppc 0xfffffe000a1c720c
```
##### `0xfffffe000a0b9054` → `0xfffffe000a1c7714` (78 → 78 instrs — refs: '_iomdCacheReclaimStop', 'IODARTMapper', '(%s) %s::%s: result=%d,_reclaimScheduled=%d\n')
```diff
  0xfffffe000a0b911c: add sp, sp, #0x50
- 0xfffffe000a0b9120: retabsppc 0xfffffe000a0b9058
+ 0xfffffe000a1c77e0: retabsppc 0xfffffe000a1c7718
  0xfffffe000a0b915c: add sp, sp, #0x50
- 0xfffffe000a0b9160: autibsppc 0xfffffe000a0b9058
+ 0xfffffe000a1c7820: autibsppc 0xfffffe000a1c7718
```
##### `0xfffffe000a0bb610` → `0xfffffe000a1c9cd0` (112 → 112 instrs — refs: '_iovmFree', 'IODARTMapper', '(%s) %s::%s: free request at 0x%08x has different number of ')
```diff
  0xfffffe000a0bb6e8: add sp, sp, #0xa0
- 0xfffffe000a0bb6ec: autibsppc 0xfffffe000a0bb614
+ 0xfffffe000a1c9dac: autibsppc 0xfffffe000a1c9cd4
  0xfffffe000a0bb7a4: add sp, sp, #0xa0
- 0xfffffe000a0bb7a8: retabsppc 0xfffffe000a0bb614
+ 0xfffffe000a1c9e68: retabsppc 0xfffffe000a1c9cd4
```
##### `0xfffffe000a0c1b34` → `0xfffffe000a1d01f4` (388 → 388 instrs — refs: 'retrieveVMLimits', 'externalMethod', 'IODARTMapperClient')
```diff
  0xfffffe000a0c1f50: add sp, sp, #0xa0
- 0xfffffe000a0c1f54: autibsppc 0xfffffe000a0c1b38
+ 0xfffffe000a1d0614: autibsppc 0xfffffe000a1d01f8
  0xfffffe000a0c1f9c: add sp, sp, #0xa0
- 0xfffffe000a0c1fa0: retabsppc 0xfffffe000a0c1b38
+ 0xfffffe000a1d0660: retabsppc 0xfffffe000a1d01f8
```
##### `0xfffffe000a0b04c0` → `0xfffffe000a1beb80` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a0b0504: ldp x29, x30, [sp], #0x10
- 0xfffffe000a0b0508: retabsppc 0xfffffe000a0b04c4
+ 0xfffffe000a1bebc8: retabsppc 0xfffffe000a1beb84
```
##### `0xfffffe000a0b0514` → `0xfffffe000a1bebd4` (17 → 17 instrs — refs: 'dead-mappings')
```diff
  0xfffffe000a0b0550: ldp x29, x30, [sp], #0x10
- 0xfffffe000a0b0554: retabsppc 0xfffffe000a0b0518
+ 0xfffffe000a1bec14: retabsppc 0xfffffe000a1bebd8
```
##### `0xfffffe000a0b0570` → `0xfffffe000a1bec30` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a0b05b4: ldp x29, x30, [sp], #0x10
- 0xfffffe000a0b05b8: retabsppc 0xfffffe000a0b0574
+ 0xfffffe000a1bec78: retabsppc 0xfffffe000a1bec34
```
##### `0xfffffe000a0b05f4` → `0xfffffe000a1becb4` (367 → 367 instrs — refs: 'dart-options', 'smmu-options', 'manual-availability')
```diff
  0xfffffe000a0b0b04: add sp, sp, #0x60
- 0xfffffe000a0b0b08: retabsppc 0xfffffe000a0b05f8
+ 0xfffffe000a1bf1c8: retabsppc 0xfffffe000a1becb8
```
##### `0xfffffe000a0b0bb0` → `0xfffffe000a1bf270` (31 → 31 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0b0bf4: add sp, sp, #0x30
- 0xfffffe000a0b0bf8: retabsppc 0xfffffe000a0b0bb4
+ 0xfffffe000a1bf2b8: retabsppc 0xfffffe000a1bf274
```
##### `0xfffffe000a0b0c2c` → `0xfffffe000a1bf2ec` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0b0d58: add sp, sp, #0x50
- 0xfffffe000a0b0d5c: autibsppc 0xfffffe000a0b0c30
+ 0xfffffe000a1bf41c: autibsppc 0xfffffe000a1bf2f0
```
##### `0xfffffe000a0b0d90` → `0xfffffe000a1bf450` (45 → 45 instrs)
```diff
  0xfffffe000a0b0e3c: ldp x22, x21, [sp], #0x30
- 0xfffffe000a0b0e40: retabsppc 0xfffffe000a0b0d94
+ 0xfffffe000a1bf500: retabsppc 0xfffffe000a1bf454
```
##### `0xfffffe000a0b0e44` → `0xfffffe000a1bf504` (13 → 13 instrs)
```diff
  0xfffffe000a0b0e70: ldp x20, x19, [sp], #0x20
- 0xfffffe000a0b0e74: retabsppc 0xfffffe000a0b0e48
+ 0xfffffe000a1bf534: retabsppc 0xfffffe000a1bf508
```
##### `0xfffffe000a0b0e94` → `0xfffffe000a1bf554` (39 → 39 instrs)
```diff
  0xfffffe000a0b0f24: ldp x22, x21, [sp], #0x30
- 0xfffffe000a0b0f28: autibsppc 0xfffffe000a0b0e94
+ 0xfffffe000a1bf5e8: autibsppc 0xfffffe000a1bf554
```
##### `0xfffffe000a0b0f30` → `0xfffffe000a1bf5f0` (60 → 60 instrs)
```diff
  0xfffffe000a0b1018: ldp x22, x21, [sp], #0x30
- 0xfffffe000a0b101c: retabsppc 0xfffffe000a0b0f34
+ 0xfffffe000a1bf6dc: retabsppc 0xfffffe000a1bf5f4
```
##### `0xfffffe000a0b1020` → `0xfffffe000a1bf6e0` (39 → 39 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0b1090: add sp, sp, #0x40
- 0xfffffe000a0b1094: retabsppc 0xfffffe000a0b1024
+ 0xfffffe000a1bf754: retabsppc 0xfffffe000a1bf6e4
```
##### `0xfffffe000a0b10ec` → `0xfffffe000a1bf7ac` (209 → 209 instrs — refs: 'pt-region-%d', '/IODART.cpp', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a0b1394: add sp, sp, #0x110
- 0xfffffe000a0b1398: retabsppc 0xfffffe000a0b10f0
+ 0xfffffe000a1bfa58: retabsppc 0xfffffe000a1bf7b0
```
##### `0xfffffe000a0b1430` → `0xfffffe000a1bfaf0` (83 → 83 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0b1544: add sp, sp, #0x30
- 0xfffffe000a0b1548: retabsppc 0xfffffe000a0b1434
+ 0xfffffe000a1bfc08: retabsppc 0xfffffe000a1bfaf4
```
##### `0xfffffe000a0b157c` → `0xfffffe000a1bfc3c` (77 → 77 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a0b1654: add sp, sp, #0x70
- 0xfffffe000a0b1658: retabsppc 0xfffffe000a0b1580
+ 0xfffffe000a1bfd18: retabsppc 0xfffffe000a1bfc40
```
##### `0xfffffe000a0b16b0` → `0xfffffe000a1bfd70` (109 → 109 instrs — refs: '%s(%d): L%u(%d) page table @ %p:\n', '  %016llx', '%s L%u(%d): %04X:')
```diff
  0xfffffe000a0b1778: add sp, sp, #0x1a0
- 0xfffffe000a0b177c: retabsppc 0xfffffe000a0b16b4
+ 0xfffffe000a1bfe3c: retabsppc 0xfffffe000a1bfd74
```
##### `0xfffffe000a0b1864` → `0xfffffe000a1bff24` (50 → 50 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a0b18dc: add sp, sp, #0x30
- 0xfffffe000a0b18e0: retabsppc 0xfffffe000a0b1868
+ 0xfffffe000a1bffa0: retabsppc 0xfffffe000a1bff28
```
##### `0xfffffe000a0b192c` → `0xfffffe000a1bffec` (648 → 648 instrs — refs: 'real-time', 'l%u-tt-%u', '/IODART.cpp')
```diff
  0xfffffe000a0b2280: add sp, sp, #0x130
- 0xfffffe000a0b2284: retabsppc 0xfffffe000a0b1930
+ 0xfffffe000a1c0944: retabsppc 0xfffffe000a1bfff0
```
##### `0xfffffe000a0b2398` → `0xfffffe000a1c0a58` (57 → 57 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a0b242c: add sp, sp, #0x30
- 0xfffffe000a0b2430: retabsppc 0xfffffe000a0b239c
+ 0xfffffe000a1c0af0: retabsppc 0xfffffe000a1c0a5c
```
##### `0xfffffe000a0b24c8` → `0xfffffe000a1c0b88` (43 → 43 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0b2548: add sp, sp, #0x40
- 0xfffffe000a0b254c: retabsppc 0xfffffe000a0b24cc
+ 0xfffffe000a1c0c0c: retabsppc 0xfffffe000a1c0b8c
```
##### `0xfffffe000a0b2598` → `0xfffffe000a1c0c58` (42 → 42 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0b2608: add sp, sp, #0x40
- 0xfffffe000a0b260c: autibsppc 0xfffffe000a0b259c
+ 0xfffffe000a1c0ccc: autibsppc 0xfffffe000a1c0c5c
```
##### `0xfffffe000a0b2aa0` → `0xfffffe000a1c1160` (40 → 40 instrs)
```diff
  0xfffffe000a0b2b38: ldp x24, x23, [sp], #0x40
- 0xfffffe000a0b2b3c: retabsppc 0xfffffe000a0b2aa4
+ 0xfffffe000a1c11fc: retabsppc 0xfffffe000a1c1164
```
##### `0xfffffe000a0b2b58` → `0xfffffe000a1c1218` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0b2c90: add sp, sp, #0x70
- 0xfffffe000a0b2c94: retabsppc 0xfffffe000a0b2b5c
+ 0xfffffe000a1c1354: retabsppc 0xfffffe000a1c121c
```
##### `0xfffffe000a0b2cbc` → `0xfffffe000a1c137c` (171 → 171 instrs — refs: '_errorHandlerUnregister', 'IODART', '(%s) %s::%s: client_function=%p,%p clientObject=%p,%p client')
```diff
  0xfffffe000a0b2f2c: add sp, sp, #0xd0
- 0xfffffe000a0b2f30: retabsppc 0xfffffe000a0b2cc0
+ 0xfffffe000a1c15f0: retabsppc 0xfffffe000a1c1380
```
##### `0xfffffe000a0b2fa4` → `0xfffffe000a1c1664` (13 → 13 instrs)
```diff
  0xfffffe000a0b2fd0: add sp, sp, #0x20
- 0xfffffe000a0b2fd4: retabsppc 0xfffffe000a0b2fa8
+ 0xfffffe000a1c1694: retabsppc 0xfffffe000a1c1668
```
##### `0xfffffe000a0b2fd8` → `0xfffffe000a1c1698` (19 → 19 instrs)
```diff
  0xfffffe000a0b301c: ldp x20, x19, [sp], #0x20
- 0xfffffe000a0b3020: retabsppc 0xfffffe000a0b2fdc
+ 0xfffffe000a1c16e0: retabsppc 0xfffffe000a1c169c
```
##### `0xfffffe000a0b30ac` → `0xfffffe000a1c176c` (19 → 19 instrs — refs: 'IODARTMapperNub')
```diff
  0xfffffe000a0b30f0: ldp x29, x30, [sp], #0x10
- 0xfffffe000a0b30f4: retabsppc 0xfffffe000a0b30b0
+ 0xfffffe000a1c17b4: retabsppc 0xfffffe000a1c1770
```
##### `0xfffffe000a0b3100` → `0xfffffe000a1c17c0` (14 → 14 instrs)
```diff
  0xfffffe000a0b3130: ldp x29, x30, [sp], #0x10
- 0xfffffe000a0b3134: retabsppc 0xfffffe000a0b3104
+ 0xfffffe000a1c17f4: retabsppc 0xfffffe000a1c17c4
```
##### `0xfffffe000a0b3138` → `0xfffffe000a1c17f8` (14 → 14 instrs)
```diff
  0xfffffe000a0b3168: ldp x29, x30, [sp], #0x10
- 0xfffffe000a0b316c: retabsppc 0xfffffe000a0b313c
+ 0xfffffe000a1c182c: retabsppc 0xfffffe000a1c17fc
```
##### `0xfffffe000a0b3180` → `0xfffffe000a1c1840` (15 → 15 instrs)
```diff
  0xfffffe000a0b31b0: ldp x20, x19, [sp], #0x20
- 0xfffffe000a0b31b4: autibsppc 0xfffffe000a0b3184
+ 0xfffffe000a1c1874: autibsppc 0xfffffe000a1c1844
```
##### `0xfffffe000a0b31e4` → `0xfffffe000a1c18a4` (19 → 19 instrs — refs: 'IODARTMapperNub')
```diff
  0xfffffe000a0b3228: ldp x29, x30, [sp], #0x10
- 0xfffffe000a0b322c: retabsppc 0xfffffe000a0b31e8
+ 0xfffffe000a1c18ec: retabsppc 0xfffffe000a1c18a8
```
##### `0xfffffe000a0b3230` → `0xfffffe000a1c18f0` (27 → 27 instrs)
```diff
  0xfffffe000a0b3294: ldp x20, x19, [sp], #0x20
- 0xfffffe000a0b3298: retabsppc 0xfffffe000a0b3234
+ 0xfffffe000a1c1958: retabsppc 0xfffffe000a1c18f4
```
</details>
