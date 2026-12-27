# DART High-Level Diff: 27.3 beta 3 (24C5058a) → 27.3 RC (24C65)

## Kext Overview

| Kext | Status | Functions (Old → New) | Changed / Added / Removed | Strings (+/-) |
| :--- | :--- | :---: | :---: | :---: |
| `com.apple.driver.AppleGen3DART` | `changed` | `187 → 187` | `93 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.AudioSharedDARTMapperProxy` | `changed` | `157 → 157` | `58 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.IODARTFamily` | `changed` | `398 → 398` | `214 / +0 / -0` | `+0 / -0` |

## `com.apple.driver.AppleGen3DART` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe000747e3d0` → `0xfffffe0007479eb0`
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
| `0xfffffe0008d1c260` | `0xfffffe0008d166e0` | `69 → 69` | `2` | — |
| `0xfffffe0008d1e3d4` | `0xfffffe0008d18854` | `99 → 99` | `2` | `_interruptAction`, `AppleGen3DART`, `(%s) %s::%s: DART interrupt while dirty shutdown is in progress\…`, `(%s) %s::%s: Spurious DART/SMMU interrupt: interrupt index %d\n` |
| `0xfffffe0008d1ec78` | `0xfffffe0008d190f8` | `415 → 415` | `2` | `SMMU`, `DART`, ` after shutdown`, `_fatalException`, +28 more |
| `0xfffffe0008d2053c` | `0xfffffe0008d1a9bc` | `28 → 28` | `2` | — |
| `0xfffffe0008d23cec` | `0xfffffe0008d1e16c` | `698 → 698` | `2` | `AppleHxDARTSPTM.cpp`, `"dart (%s): remapping allowed only for read-only mapping, iova %…`, `"dart (%s): map_idx oob %zu" @%s:%d`, `"dart (%s): pa %#llx len %#lx wraps around" @%s:%d`, +8 more |
| `0xfffffe0008d18b70` | `0xfffffe0008d12ff0` | `19 → 19` | `1` | `AppleGen3DART` |
| `0xfffffe0008d18bc4` | `0xfffffe0008d13044` | `14 → 14` | `1` | — |
| `0xfffffe0008d18bfc` | `0xfffffe0008d1307c` | `14 → 14` | `1` | — |
| `0xfffffe0008d18c44` | `0xfffffe0008d130c4` | `15 → 15` | `1` | — |
| `0xfffffe0008d18ca8` | `0xfffffe0008d13128` | `19 → 19` | `1` | `AppleGen3DART` |
| `0xfffffe0008d18cf4` | `0xfffffe0008d13174` | `27 → 27` | `1` | — |
| `0xfffffe0008d18d74` | `0xfffffe0008d131f4` | `23 → 23` | `1` | — |
| `0xfffffe0008d18dd0` | `0xfffffe0008d13250` | `23 → 23` | `1` | — |
| `0xfffffe0008d18e2c` | `0xfffffe0008d132ac` | `539 → 539` | `1` | `start`, `AppleGen3DART`, `(%s) %s::%s: Full state capture log option ignored -- requires l…`, `dart-id`, +10 more |
| `0xfffffe0008d19698` | `0xfffffe0008d13b18` | `763 → 763` | `1` | `sids`, `bypass`, `bypass-address`, `pio-granularity`, +46 more |
| `0xfffffe0008d1a284` | `0xfffffe0008d14704` | `1295 → 1295` | `1` | `protection-granularity`, `vm-size`, `vm-base`, `vm-alignment`, +20 more |
| `0xfffffe0008d1b6c0` | `0xfffffe0008d15b40` | `74 → 74` | `1` | `_dartSetupInstance`, ` %s completed for %s instance %d`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d1b7e8` | `0xfffffe0008d15c68` | `42 → 42` | `1` | `_smmuSetup`, ` %s completed for %s`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d1b890` | `0xfffffe0008d15d10` | `96 → 96` | `1` | `_smmuSetupInstance`, ` %s completed for %s instance %d`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d1ba10` | `0xfffffe0008d15e90` | `501 → 501` | `1` | `dual-vc-llt-workaround-%d`, `filter-data-instance-%d`, `dapf-instance-%d`, `allow-dram-apf-slices-%d`, +8 more |
| `0xfffffe0008d1c1f8` | `0xfffffe0008d16678` | `26 → 26` | `1` | — |
| `0xfffffe0008d1c374` | `0xfffffe0008d167f4` | `65 → 65` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d1c478` | `0xfffffe0008d168f8` | `29 → 29` | `1` | — |
| `0xfffffe0008d1c4ec` | `0xfffffe0008d1696c` | `50 → 50` | `1` | — |
| `0xfffffe0008d1c5b4` | `0xfffffe0008d16a34` | `80 → 80` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d1c9f4` | `0xfffffe0008d16e74` | `64 → 64` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d1caf4` | `0xfffffe0008d16f74` | `140 → 140` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d1cd24` | `0xfffffe0008d171a4` | `85 → 85` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d1ce78` | `0xfffffe0008d172f8` | `65 → 65` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0008d1cf7c` | `0xfffffe0008d173fc` | `113 → 113` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleGen3DART.cpp`, `"%s: failed to create dynamic SID %u for mapper %p: 0x%x" @%s:%d` |
| `0xfffffe0008d1d140` | `0xfffffe0008d175c0` | `142 → 142` | `1` | `AppleGen3DART.cpp`, `"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffe0008d1d394` | `0xfffffe0008d17814` | `35 → 35` | `1` | — |
| `0xfffffe0008d1d420` | `0xfffffe0008d178a0` | `23 → 23` | `1` | — |
| `0xfffffe0008d1d47c` | `0xfffffe0008d178fc` | `123 → 123` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d1d668` | `0xfffffe0008d17ae8` | `43 → 43` | `1` | — |
| `0xfffffe0008d1d714` | `0xfffffe0008d17b94` | `26 → 26` | `1` | — |
| `0xfffffe0008d1d77c` | `0xfffffe0008d17bfc` | `143 → 143` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0008d1da18` | `0xfffffe0008d17e98` | `176 → 176` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0008d1dcd8` | `0xfffffe0008d18158` | `190 → 190` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleGen3DART.cpp`, `(%s) %s:%u: VERIFY failed`, +2 more |
| `0xfffffe0008d1dfd0` | `0xfffffe0008d18450` | `109 → 109` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0008d1e184` | `0xfffffe0008d18604` | `65 → 65` | `1` | — |
| `0xfffffe0008d1e2a8` | `0xfffffe0008d18728` | `75 → 75` | `1` | `%s-%d`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d1e568` | `0xfffffe0008d189e8` | `62 → 62` | `1` | — |
| `0xfffffe0008d1e660` | `0xfffffe0008d18ae0` | `114 → 114` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleGen3DART.cpp`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0008d1e828` | `0xfffffe0008d18ca8` | `215 → 215` | `1` | `AppleGen3DART.cpp`, `"%s (%p): Segment table changed: md %p page %#x segmentRefs[%#ll…`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffe0008d1eb8c` | `0xfffffe0008d1900c` | `59 → 59` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d1f2f4` | `0xfffffe0008d19774` | `255 → 255` | `1` | `read`, `write`, ` after shutdown`, ` when unavailable`, +11 more |
| `0xfffffe0008d1f730` | `0xfffffe0008d19bb0` | `304 → 304` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d1fbf0` | `0xfffffe0008d1a070` | `231 → 231` | `1` | — |
| `0xfffffe0008d1ff8c` | `0xfffffe0008d1a40c` | `55 → 55` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d20068` | `0xfffffe0008d1a4e8` | `55 → 55` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d20144` | `0xfffffe0008d1a5c4` | `175 → 175` | `1` | `_handleInterrupt`, `AppleGen3DART`, `(%s) %s::%s: DART interrupt while disabled by the client\n` |
| `0xfffffe0008d2040c` | `0xfffffe0008d1a88c` | `29 → 29` | `1` | — |
| `0xfffffe0008d20480` | `0xfffffe0008d1a900` | `47 → 47` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d205ac` | `0xfffffe0008d1aa2c` | `97 → 97` | `1` | — |
| `0xfffffe0008d20740` | `0xfffffe0008d1abc0` | `123 → 123` | `1` | — |
| `0xfffffe0008d2092c` | `0xfffffe0008d1adac` | `86 → 86` | `1` | — |
| `0xfffffe0008d20a84` | `0xfffffe0008d1af04` | `644 → 644` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d2149c` | `0xfffffe0008d1b91c` | `170 → 170` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleGen3DART.cpp` |
| `0xfffffe0008d21744` | `0xfffffe0008d1bbc4` | `44 → 44` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| … | … | … | … | _33 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 93)</i></summary>

##### `0xfffffe0008d1c260` → `0xfffffe0008d166e0` (69 → 69 instrs)
```diff
  0xfffffe0008d1c2ac: ldp x22, x21, [sp], #0x30
- 0xfffffe0008d1c2b0: autibsppc 0xfffffe0008d1c264
+ 0xfffffe0008d16730: autibsppc 0xfffffe0008d166e4
  0xfffffe0008d1c364: ldp x22, x21, [sp], #0x30
- 0xfffffe0008d1c368: retabsppc 0xfffffe0008d1c264
+ 0xfffffe0008d167e8: retabsppc 0xfffffe0008d166e4
```
##### `0xfffffe0008d1e3d4` → `0xfffffe0008d18854` (99 → 99 instrs — refs: '_interruptAction', 'AppleGen3DART', '(%s) %s::%s: DART interrupt while dirty shutdown is in progr')
```diff
  0xfffffe0008d1e4fc: add sp, sp, #0x50
- 0xfffffe0008d1e500: retabsppc 0xfffffe0008d1e3d8
+ 0xfffffe0008d18980: retabsppc 0xfffffe0008d18858
  0xfffffe0008d1e548: add sp, sp, #0x50
- 0xfffffe0008d1e54c: autibsppc 0xfffffe0008d1e3d8
+ 0xfffffe0008d189cc: autibsppc 0xfffffe0008d18858
```
##### `0xfffffe0008d1ec78` → `0xfffffe0008d190f8` (415 → 415 instrs — refs: 'SMMU', 'DART', ' after shutdown')
```diff
  0xfffffe0008d1efa4: add sp, sp, #0xc0
- 0xfffffe0008d1efa8: retabsppc 0xfffffe0008d1ec7c
+ 0xfffffe0008d19428: retabsppc 0xfffffe0008d190fc
  0xfffffe0008d1efdc: ldrsw x16, [x17, x16, lsl #2]
- 0xfffffe0008d1efe0: adr x17, 0xfffffe0008d1efe0
+ 0xfffffe0008d19460: adr x17, 0xfffffe0008d19460
```
##### `0xfffffe0008d2053c` → `0xfffffe0008d1a9bc` (28 → 28 instrs)
```diff
  0xfffffe0008d20594: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d20598: autibsppc 0xfffffe0008d20540
+ 0xfffffe0008d1aa18: autibsppc 0xfffffe0008d1a9c0
  0xfffffe0008d205a4: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d205a8: retabsppc 0xfffffe0008d20540
+ 0xfffffe0008d1aa28: retabsppc 0xfffffe0008d1a9c0
```
##### `0xfffffe0008d23cec` → `0xfffffe0008d1e16c` (698 → 698 instrs — refs: 'AppleHxDARTSPTM.cpp', '"dart (%s): remapping allowed only for read-only mapping, io', '"dart (%s): map_idx oob %zu" @%s:%d')
```diff
  0xfffffe0008d23d48: add sp, sp, #0x140
- 0xfffffe0008d23d4c: autibsppc 0xfffffe0008d23cf0
+ 0xfffffe0008d1e1cc: autibsppc 0xfffffe0008d1e170
  0xfffffe0008d23e18: add sp, sp, #0x140
- 0xfffffe0008d23e1c: retabsppc 0xfffffe0008d23cf0
+ 0xfffffe0008d1e29c: retabsppc 0xfffffe0008d1e170
```
##### `0xfffffe0008d18b70` → `0xfffffe0008d12ff0` (19 → 19 instrs — refs: 'AppleGen3DART')
```diff
  0xfffffe0008d18bb4: ldp x29, x30, [sp], #0x10
- 0xfffffe0008d18bb8: retabsppc 0xfffffe0008d18b74
+ 0xfffffe0008d13038: retabsppc 0xfffffe0008d12ff4
```
##### `0xfffffe0008d18bc4` → `0xfffffe0008d13044` (14 → 14 instrs)
```diff
  0xfffffe0008d18bf4: ldp x29, x30, [sp], #0x10
- 0xfffffe0008d18bf8: retabsppc 0xfffffe0008d18bc8
+ 0xfffffe0008d13078: retabsppc 0xfffffe0008d13048
```
##### `0xfffffe0008d18bfc` → `0xfffffe0008d1307c` (14 → 14 instrs)
```diff
  0xfffffe0008d18c2c: ldp x29, x30, [sp], #0x10
- 0xfffffe0008d18c30: retabsppc 0xfffffe0008d18c00
+ 0xfffffe0008d130b0: retabsppc 0xfffffe0008d13080
```
##### `0xfffffe0008d18c44` → `0xfffffe0008d130c4` (15 → 15 instrs)
```diff
  0xfffffe0008d18c74: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d18c78: autibsppc 0xfffffe0008d18c48
+ 0xfffffe0008d130f8: autibsppc 0xfffffe0008d130c8
```
##### `0xfffffe0008d18ca8` → `0xfffffe0008d13128` (19 → 19 instrs — refs: 'AppleGen3DART')
```diff
  0xfffffe0008d18cec: ldp x29, x30, [sp], #0x10
- 0xfffffe0008d18cf0: retabsppc 0xfffffe0008d18cac
+ 0xfffffe0008d13170: retabsppc 0xfffffe0008d1312c
```
##### `0xfffffe0008d18cf4` → `0xfffffe0008d13174` (27 → 27 instrs)
```diff
  0xfffffe0008d18d58: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d18d5c: retabsppc 0xfffffe0008d18cf8
+ 0xfffffe0008d131dc: retabsppc 0xfffffe0008d13178
```
##### `0xfffffe0008d18d74` → `0xfffffe0008d131f4` (23 → 23 instrs)
```diff
  0xfffffe0008d18dc8: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d18dcc: retabsppc 0xfffffe0008d18d78
+ 0xfffffe0008d1324c: retabsppc 0xfffffe0008d131f8
```
##### `0xfffffe0008d18dd0` → `0xfffffe0008d13250` (23 → 23 instrs)
```diff
  0xfffffe0008d18e24: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d18e28: retabsppc 0xfffffe0008d18dd4
+ 0xfffffe0008d132a8: retabsppc 0xfffffe0008d13254
```
##### `0xfffffe0008d18e2c` → `0xfffffe0008d132ac` (539 → 539 instrs — refs: 'start', 'AppleGen3DART', '(%s) %s::%s: Full state capture log option ignored -- requir')
```diff
  0xfffffe0008d195cc: ldp x28, x27, [sp], #0x60
- 0xfffffe0008d195d0: retabsppc 0xfffffe0008d18e30
+ 0xfffffe0008d13a50: retabsppc 0xfffffe0008d132b0
```
##### `0xfffffe0008d19698` → `0xfffffe0008d13b18` (763 → 763 instrs — refs: 'sids', 'bypass', 'bypass-address')
```diff
  0xfffffe0008d1a1ac: add sp, sp, #0x70
- 0xfffffe0008d1a1b0: retabsppc 0xfffffe0008d1969c
+ 0xfffffe0008d14630: retabsppc 0xfffffe0008d13b1c
```
##### `0xfffffe0008d1a284` → `0xfffffe0008d14704` (1295 → 1295 instrs — refs: 'protection-granularity', 'vm-size', 'vm-base')
```diff
  0xfffffe0008d1b388: add sp, sp, #0x190
- 0xfffffe0008d1b38c: retabsppc 0xfffffe0008d1a288
+ 0xfffffe0008d1580c: retabsppc 0xfffffe0008d14708
```
##### `0xfffffe0008d1b6c0` → `0xfffffe0008d15b40` (74 → 74 instrs — refs: '_dartSetupInstance', ' %s completed for %s instance %d', '/AppleGen3DART.cpp')
```diff
  0xfffffe0008d1b7b0: add sp, sp, #0x50
- 0xfffffe0008d1b7b4: retabsppc 0xfffffe0008d1b6c4
+ 0xfffffe0008d15c34: retabsppc 0xfffffe0008d15b44
```
##### `0xfffffe0008d1b7e8` → `0xfffffe0008d15c68` (42 → 42 instrs — refs: '_smmuSetup', ' %s completed for %s', '/AppleGen3DART.cpp')
```diff
  0xfffffe0008d1b864: add sp, sp, #0x30
- 0xfffffe0008d1b868: retabsppc 0xfffffe0008d1b7ec
+ 0xfffffe0008d15ce8: retabsppc 0xfffffe0008d15c6c
```
##### `0xfffffe0008d1b890` → `0xfffffe0008d15d10` (96 → 96 instrs — refs: '_smmuSetupInstance', ' %s completed for %s instance %d', '/AppleGen3DART.cpp')
```diff
  0xfffffe0008d1b9cc: add sp, sp, #0x60
- 0xfffffe0008d1b9d0: retabsppc 0xfffffe0008d1b894
+ 0xfffffe0008d15e50: retabsppc 0xfffffe0008d15d14
```
##### `0xfffffe0008d1ba10` → `0xfffffe0008d15e90` (501 → 501 instrs — refs: 'dual-vc-llt-workaround-%d', 'filter-data-instance-%d', 'dapf-instance-%d')
```diff
  0xfffffe0008d1c0ac: ldp x28, x27, [sp], #0x60
- 0xfffffe0008d1c0b0: retabsppc 0xfffffe0008d1ba14
+ 0xfffffe0008d16530: retabsppc 0xfffffe0008d15e94
```
##### `0xfffffe0008d1c1f8` → `0xfffffe0008d16678` (26 → 26 instrs)
```diff
  0xfffffe0008d1c254: ldp x22, x21, [sp], #0x30
- 0xfffffe0008d1c258: autibsppc 0xfffffe0008d1c1f8
+ 0xfffffe0008d166d8: autibsppc 0xfffffe0008d16678
```
##### `0xfffffe0008d1c374` → `0xfffffe0008d167f4` (65 → 65 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008d1c440: add sp, sp, #0x50
- 0xfffffe0008d1c444: retabsppc 0xfffffe0008d1c378
+ 0xfffffe0008d168c4: retabsppc 0xfffffe0008d167f8
```
##### `0xfffffe0008d1c478` → `0xfffffe0008d168f8` (29 → 29 instrs)
```diff
  0xfffffe0008d1c4e4: ldp x22, x21, [sp], #0x30
- 0xfffffe0008d1c4e8: retabsppc 0xfffffe0008d1c47c
+ 0xfffffe0008d16968: retabsppc 0xfffffe0008d168fc
```
##### `0xfffffe0008d1c4ec` → `0xfffffe0008d1696c` (50 → 50 instrs)
```diff
  0xfffffe0008d1c5ac: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d1c5b0: retabsppc 0xfffffe0008d1c4f0
+ 0xfffffe0008d16a30: retabsppc 0xfffffe0008d16970
```
##### `0xfffffe0008d1c5b4` → `0xfffffe0008d16a34` (80 → 80 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008d1c6c8: add sp, sp, #0x50
- 0xfffffe0008d1c6cc: retabsppc 0xfffffe0008d1c5b8
+ 0xfffffe0008d16b4c: retabsppc 0xfffffe0008d16a38
```
##### `0xfffffe0008d1c9f4` → `0xfffffe0008d16e74` (64 → 64 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008d1cab0: add sp, sp, #0x60
- 0xfffffe0008d1cab4: retabsppc 0xfffffe0008d1c9f8
+ 0xfffffe0008d16f34: retabsppc 0xfffffe0008d16e78
```
##### `0xfffffe0008d1caf4` → `0xfffffe0008d16f74` (140 → 140 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008d1ccec: add sp, sp, #0x60
- 0xfffffe0008d1ccf0: retabsppc 0xfffffe0008d1caf8
+ 0xfffffe0008d17170: retabsppc 0xfffffe0008d16f78
```
##### `0xfffffe0008d1cd24` → `0xfffffe0008d171a4` (85 → 85 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008d1ce4c: add sp, sp, #0x60
- 0xfffffe0008d1ce50: retabsppc 0xfffffe0008d1cd28
+ 0xfffffe0008d172d0: retabsppc 0xfffffe0008d171a8
```
##### `0xfffffe0008d1ce78` → `0xfffffe0008d172f8` (65 → 65 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0008d1cf20: add sp, sp, #0x50
- 0xfffffe0008d1cf24: retabsppc 0xfffffe0008d1ce7c
+ 0xfffffe0008d173a4: retabsppc 0xfffffe0008d172fc
```
##### `0xfffffe0008d1cf7c` → `0xfffffe0008d173fc` (113 → 113 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleGen3DART.cpp')
```diff
  0xfffffe0008d1d0c8: add sp, sp, #0x60
- 0xfffffe0008d1d0cc: retabsppc 0xfffffe0008d1cf80
+ 0xfffffe0008d1754c: retabsppc 0xfffffe0008d17400
```
##### `0xfffffe0008d1d140` → `0xfffffe0008d175c0` (142 → 142 instrs — refs: 'AppleGen3DART.cpp', '"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d', '/AppleGen3DART.cpp')
```diff
  0xfffffe0008d1d324: add sp, sp, #0x70
- 0xfffffe0008d1d328: retabsppc 0xfffffe0008d1d144
+ 0xfffffe0008d177a8: retabsppc 0xfffffe0008d175c4
```
##### `0xfffffe0008d1d394` → `0xfffffe0008d17814` (35 → 35 instrs)
```diff
  0xfffffe0008d1d418: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d1d41c: retabsppc 0xfffffe0008d1d398
+ 0xfffffe0008d1789c: retabsppc 0xfffffe0008d17818
```
##### `0xfffffe0008d1d420` → `0xfffffe0008d178a0` (23 → 23 instrs)
```diff
  0xfffffe0008d1d470: ldp x22, x21, [sp], #0x30
- 0xfffffe0008d1d474: autibsppc 0xfffffe0008d1d424
+ 0xfffffe0008d178f4: autibsppc 0xfffffe0008d178a4
```
##### `0xfffffe0008d1d47c` → `0xfffffe0008d178fc` (123 → 123 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008d1d63c: add sp, sp, #0x50
- 0xfffffe0008d1d640: retabsppc 0xfffffe0008d1d480
+ 0xfffffe0008d17ac0: retabsppc 0xfffffe0008d17900
```
##### `0xfffffe0008d1d668` → `0xfffffe0008d17ae8` (43 → 43 instrs)
```diff
  0xfffffe0008d1d70c: ldp x24, x23, [sp], #0x40
- 0xfffffe0008d1d710: retabsppc 0xfffffe0008d1d66c
+ 0xfffffe0008d17b90: retabsppc 0xfffffe0008d17aec
```
##### `0xfffffe0008d1d714` → `0xfffffe0008d17b94` (26 → 26 instrs)
```diff
  0xfffffe0008d1d768: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d1d76c: autibsppc 0xfffffe0008d1d718
+ 0xfffffe0008d17bec: autibsppc 0xfffffe0008d17b98
```
##### `0xfffffe0008d1d77c` → `0xfffffe0008d17bfc` (143 → 143 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0008d1d934: add sp, sp, #0x90
- 0xfffffe0008d1d938: retabsppc 0xfffffe0008d1d780
+ 0xfffffe0008d17db8: retabsppc 0xfffffe0008d17c00
```
##### `0xfffffe0008d1da18` → `0xfffffe0008d17e98` (176 → 176 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0008d1dc30: add sp, sp, #0xa0
- 0xfffffe0008d1dc34: retabsppc 0xfffffe0008d1da1c
+ 0xfffffe0008d180b4: retabsppc 0xfffffe0008d17e9c
```
##### `0xfffffe0008d1dcd8` → `0xfffffe0008d18158` (190 → 190 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleGen3DART.cpp')
```diff
  0xfffffe0008d1ded0: add sp, sp, #0xd0
- 0xfffffe0008d1ded4: retabsppc 0xfffffe0008d1dcdc
+ 0xfffffe0008d18354: retabsppc 0xfffffe0008d1815c
```
##### `0xfffffe0008d1dfd0` → `0xfffffe0008d18450` (109 → 109 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0008d1e10c: add sp, sp, #0x60
- 0xfffffe0008d1e110: retabsppc 0xfffffe0008d1dfd4
+ 0xfffffe0008d18590: retabsppc 0xfffffe0008d18454
```
</details>

## `com.apple.driver.AudioSharedDARTMapperProxy` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe0007dbbf90` → `0xfffffe0007db6ab0`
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
| `0xfffffe000a9c9fa0` | `0xfffffe000a9c44e0` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a9c9ff4` | `0xfffffe000a9c4534` | `15 → 15` | `1` | — |
| `0xfffffe000a9ca030` | `0xfffffe000a9c4570` | `15 → 15` | `1` | — |
| `0xfffffe000a9ca06c` | `0xfffffe000a9c45ac` | `38 → 38` | `1` | — |
| `0xfffffe000a9ca104` | `0xfffffe000a9c4644` | `38 → 38` | `1` | — |
| `0xfffffe000a9ca19c` | `0xfffffe000a9c46dc` | `15 → 15` | `1` | — |
| `0xfffffe000a9ca200` | `0xfffffe000a9c4740` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a9ca24c` | `0xfffffe000a9c478c` | `28 → 28` | `1` | — |
| `0xfffffe000a9ca2d0` | `0xfffffe000a9c4810` | `24 → 24` | `1` | — |
| `0xfffffe000a9ca330` | `0xfffffe000a9c4870` | `24 → 24` | `1` | — |
| `0xfffffe000a9ca390` | `0xfffffe000a9c48d0` | `156 → 156` | `1` | — |
| `0xfffffe000a9ca600` | `0xfffffe000a9c4b40` | `56 → 56` | `1` | — |
| `0xfffffe000a9ca6e0` | `0xfffffe000a9c4c20` | `106 → 106` | `1` | — |
| `0xfffffe000a9ca888` | `0xfffffe000a9c4dc8` | `21 → 21` | `1` | — |
| `0xfffffe000a9ca900` | `0xfffffe000a9c4e40` | `21 → 21` | `1` | — |
| `0xfffffe000a9ca954` | `0xfffffe000a9c4e94` | `18 → 18` | `1` | — |
| `0xfffffe000a9ca99c` | `0xfffffe000a9c4edc` | `15 → 15` | `1` | — |
| `0xfffffe000a9ca9e0` | `0xfffffe000a9c4f20` | `21 → 21` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a9caa44` | `0xfffffe000a9c4f84` | `7 → 7` | `1` | `/Library/Caches/com.apple.xbs/FC30A6DA-7908-478A-BB11-968B807056…`, `/Library/Caches/com.apple.xbs/2EA5A346-17C9-47F9-B75D-F9CBAF3409…` |
| `0xfffffe000a9caa90` | `0xfffffe000a9c4fd0` | `51 → 51` | `1` | — |
| `0xfffffe000a9cab5c` | `0xfffffe000a9c509c` | `65 → 65` | `1` | — |
| `0xfffffe000a9cb04c` | `0xfffffe000a9c558c` | `230 → 230` | `1` | — |
| `0xfffffe000a9cb740` | `0xfffffe000a9c5c80` | `210 → 210` | `1` | — |
| `0xfffffe000a9cba88` | `0xfffffe000a9c5fc8` | `210 → 210` | `1` | — |
| `0xfffffe000a9cbdd0` | `0xfffffe000a9c6310` | `22 → 22` | `1` | — |
| `0xfffffe000a9cbe28` | `0xfffffe000a9c6368` | `29 → 29` | `1` | — |
| `0xfffffe000a9cbeb8` | `0xfffffe000a9c63f8` | `11 → 11` | `1` | — |
| `0xfffffe000a9cbee4` | `0xfffffe000a9c6424` | `47 → 47` | `1` | — |
| `0xfffffe000a9cbfa0` | `0xfffffe000a9c64e0` | `401 → 401` | `1` | — |
| `0xfffffe000a9cc5e4` | `0xfffffe000a9c6b24` | `174 → 174` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9cc89c` | `0xfffffe000a9c6ddc` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9ccb2c` | `0xfffffe000a9c706c` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9ccdc8` | `0xfffffe000a9c7308` | `139 → 139` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9ccff4` | `0xfffffe000a9c7534` | `152 → 152` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a9cd360` | `0xfffffe000a9c78a0` | `144 → 144` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9cd5a0` | `0xfffffe000a9c7ae0` | `163 → 163` | `1` | — |
| `0xfffffe000a9cd838` | `0xfffffe000a9c7d78` | `95 → 95` | `1` | — |
| `0xfffffe000a9cd9b4` | `0xfffffe000a9c7ef4` | `115 → 115` | `1` | — |
| `0xfffffe000a9cdb8c` | `0xfffffe000a9c80cc` | `93 → 93` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9cdd00` | `0xfffffe000a9c8240` | `102 → 102` | `1` | — |
| `0xfffffe000a9cde98` | `0xfffffe000a9c83d8` | `57 → 57` | `1` | — |
| `0xfffffe000a9cdf7c` | `0xfffffe000a9c84bc` | `279 → 279` | `1` | — |
| `0xfffffe000a9ce3d8` | `0xfffffe000a9c8918` | `136 → 136` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9ce5f8` | `0xfffffe000a9c8b38` | `151 → 151` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a9ce860` | `0xfffffe000a9c8da0` | `133 → 133` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9cea74` | `0xfffffe000a9c8fb4` | `150 → 150` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a9cecd8` | `0xfffffe000a9c9218` | `64 → 64` | `1` | — |
| `0xfffffe000a9cedd8` | `0xfffffe000a9c9318` | `89 → 89` | `1` | — |
| `0xfffffe000a9cef3c` | `0xfffffe000a9c947c` | `102 → 102` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9cf0d4` | `0xfffffe000a9c9614` | `101 → 101` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a9cf354` | `0xfffffe000a9c9894` | `26 → 26` | `1` | `started` |
| `0xfffffe000a9cf3bc` | `0xfffffe000a9c98fc` | `24 → 24` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a9cf41c` | `0xfffffe000a9c995c` | `25 → 25` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a9cf480` | `0xfffffe000a9c99c0` | `26 → 26` | `1` | `!((mExclaveCommsEndpoint) == nullptr)` |
| `0xfffffe000a9cf4e8` | `0xfffffe000a9c9a28` | `26 → 26` | `1` | `!((mWorkLoop) == nullptr)` |
| `0xfffffe000a9cf550` | `0xfffffe000a9c9a90` | `26 → 26` | `1` | `!((provider) == nullptr)` |
| `0xfffffe000a9cf5b8` | `0xfffffe000a9c9af8` | `26 → 26` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a9cf620` | `0xfffffe000a9c9b60` | `26 → 26` | `1` | `ret = ret == 0 ` |

<details>
<summary><i>View normalized instruction diffs (top 40 of 58)</i></summary>

##### `0xfffffe000a9c9fa0` → `0xfffffe000a9c44e0` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a9c9fe4: ldp x29, x30, [sp], #0x10
- 0xfffffe000a9c9fe8: retabsppc 0xfffffe000a9c9fa4
+ 0xfffffe000a9c4528: retabsppc 0xfffffe000a9c44e4
```
##### `0xfffffe000a9c9ff4` → `0xfffffe000a9c4534` (15 → 15 instrs)
```diff
  0xfffffe000a9ca028: ldp x29, x30, [sp], #0x10
- 0xfffffe000a9ca02c: retabsppc 0xfffffe000a9c9ff8
+ 0xfffffe000a9c456c: retabsppc 0xfffffe000a9c4538
```
##### `0xfffffe000a9ca030` → `0xfffffe000a9c4570` (15 → 15 instrs)
```diff
  0xfffffe000a9ca064: ldp x29, x30, [sp], #0x10
- 0xfffffe000a9ca068: retabsppc 0xfffffe000a9ca034
+ 0xfffffe000a9c45a8: retabsppc 0xfffffe000a9c4574
```
##### `0xfffffe000a9ca06c` → `0xfffffe000a9c45ac` (38 → 38 instrs)
```diff
  0xfffffe000a9ca0f8: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9ca0fc: autibsppc 0xfffffe000a9ca070
+ 0xfffffe000a9c463c: autibsppc 0xfffffe000a9c45b0
```
##### `0xfffffe000a9ca104` → `0xfffffe000a9c4644` (38 → 38 instrs)
```diff
  0xfffffe000a9ca190: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9ca194: autibsppc 0xfffffe000a9ca108
+ 0xfffffe000a9c46d4: autibsppc 0xfffffe000a9c4648
```
##### `0xfffffe000a9ca19c` → `0xfffffe000a9c46dc` (15 → 15 instrs)
```diff
  0xfffffe000a9ca1cc: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9ca1d0: autibsppc 0xfffffe000a9ca1a0
+ 0xfffffe000a9c4710: autibsppc 0xfffffe000a9c46e0
```
##### `0xfffffe000a9ca200` → `0xfffffe000a9c4740` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a9ca244: ldp x29, x30, [sp], #0x10
- 0xfffffe000a9ca248: retabsppc 0xfffffe000a9ca204
+ 0xfffffe000a9c4788: retabsppc 0xfffffe000a9c4744
```
##### `0xfffffe000a9ca24c` → `0xfffffe000a9c478c` (28 → 28 instrs)
```diff
  0xfffffe000a9ca2b4: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9ca2b8: retabsppc 0xfffffe000a9ca250
+ 0xfffffe000a9c47f8: retabsppc 0xfffffe000a9c4790
```
##### `0xfffffe000a9ca2d0` → `0xfffffe000a9c4810` (24 → 24 instrs)
```diff
  0xfffffe000a9ca328: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9ca32c: retabsppc 0xfffffe000a9ca2d4
+ 0xfffffe000a9c486c: retabsppc 0xfffffe000a9c4814
```
##### `0xfffffe000a9ca330` → `0xfffffe000a9c4870` (24 → 24 instrs)
```diff
  0xfffffe000a9ca388: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9ca38c: retabsppc 0xfffffe000a9ca334
+ 0xfffffe000a9c48cc: retabsppc 0xfffffe000a9c4874
```
##### `0xfffffe000a9ca390` → `0xfffffe000a9c48d0` (156 → 156 instrs)
```diff
  0xfffffe000a9ca5f8: add sp, sp, #0x40
- 0xfffffe000a9ca5fc: retabsppc 0xfffffe000a9ca394
+ 0xfffffe000a9c4b3c: retabsppc 0xfffffe000a9c48d4
```
##### `0xfffffe000a9ca600` → `0xfffffe000a9c4b40` (56 → 56 instrs)
```diff
  0xfffffe000a9ca6d8: add sp, sp, #0xa0
- 0xfffffe000a9ca6dc: retabsppc 0xfffffe000a9ca604
+ 0xfffffe000a9c4c1c: retabsppc 0xfffffe000a9c4b44
```
##### `0xfffffe000a9ca6e0` → `0xfffffe000a9c4c20` (106 → 106 instrs)
```diff
  0xfffffe000a9ca858: add sp, sp, #0x70
- 0xfffffe000a9ca85c: retabsppc 0xfffffe000a9ca6e4
+ 0xfffffe000a9c4d9c: retabsppc 0xfffffe000a9c4c24
```
##### `0xfffffe000a9ca888` → `0xfffffe000a9c4dc8` (21 → 21 instrs)
```diff
  0xfffffe000a9ca8d4: add sp, sp, #0x30
- 0xfffffe000a9ca8d8: retabsppc 0xfffffe000a9ca88c
+ 0xfffffe000a9c4e18: retabsppc 0xfffffe000a9c4dcc
```
##### `0xfffffe000a9ca900` → `0xfffffe000a9c4e40` (21 → 21 instrs)
```diff
  0xfffffe000a9ca94c: add sp, sp, #0x30
- 0xfffffe000a9ca950: retabsppc 0xfffffe000a9ca904
+ 0xfffffe000a9c4e90: retabsppc 0xfffffe000a9c4e44
```
##### `0xfffffe000a9ca954` → `0xfffffe000a9c4e94` (18 → 18 instrs)
```diff
  0xfffffe000a9ca990: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9ca994: autibsppc 0xfffffe000a9ca958
+ 0xfffffe000a9c4ed4: autibsppc 0xfffffe000a9c4e98
```
##### `0xfffffe000a9ca99c` → `0xfffffe000a9c4edc` (15 → 15 instrs)
```diff
  0xfffffe000a9ca9cc: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9ca9d0: autibsppc 0xfffffe000a9ca9a0
+ 0xfffffe000a9c4f10: autibsppc 0xfffffe000a9c4ee0
```
##### `0xfffffe000a9ca9e0` → `0xfffffe000a9c4f20` (21 → 21 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a9caa2c: ldp x29, x30, [sp], #0x10
- 0xfffffe000a9caa30: retabsppc 0xfffffe000a9ca9e4
+ 0xfffffe000a9c4f70: retabsppc 0xfffffe000a9c4f24
```
##### `0xfffffe000a9caa44` → `0xfffffe000a9c4f84` (7 → 7 instrs — refs: '/Library/Caches/com.apple.xbs/FC30A6DA-7908-478A-BB11-968B80', '/Library/Caches/com.apple.xbs/2EA5A346-17C9-47F9-B75D-F9CBAF')
```diff
  0xfffffe000a9caa48: adrp x8, 0xfffffe0007dbc000
- 0xfffffe000a9caa4c: add x8, x8, #0x68a
+ 0xfffffe000a9c4f8c: add x8, x8, #0x1aa
```
##### `0xfffffe000a9caa90` → `0xfffffe000a9c4fd0` (51 → 51 instrs)
```diff
  0xfffffe000a9cab50: add sp, sp, #0xf0
- 0xfffffe000a9cab54: retabsppc 0xfffffe000a9caa94
+ 0xfffffe000a9c5094: retabsppc 0xfffffe000a9c4fd4
```
##### `0xfffffe000a9cab5c` → `0xfffffe000a9c509c` (65 → 65 instrs)
```diff
  0xfffffe000a9cac54: add sp, sp, #0x110
- 0xfffffe000a9cac58: retabsppc 0xfffffe000a9cab60
+ 0xfffffe000a9c5198: retabsppc 0xfffffe000a9c50a0
```
##### `0xfffffe000a9cb04c` → `0xfffffe000a9c558c` (230 → 230 instrs)
```diff
  0xfffffe000a9cb3d4: add sp, sp, #0x150
- 0xfffffe000a9cb3d8: retabsppc 0xfffffe000a9cb050
+ 0xfffffe000a9c5918: retabsppc 0xfffffe000a9c5590
```
##### `0xfffffe000a9cb740` → `0xfffffe000a9c5c80` (210 → 210 instrs)
```diff
  0xfffffe000a9cba78: add sp, sp, #0x130
- 0xfffffe000a9cba7c: retabsppc 0xfffffe000a9cb744
+ 0xfffffe000a9c5fbc: retabsppc 0xfffffe000a9c5c84
```
##### `0xfffffe000a9cba88` → `0xfffffe000a9c5fc8` (210 → 210 instrs)
```diff
  0xfffffe000a9cbdc0: add sp, sp, #0x130
- 0xfffffe000a9cbdc4: retabsppc 0xfffffe000a9cba8c
+ 0xfffffe000a9c6304: retabsppc 0xfffffe000a9c5fcc
```
##### `0xfffffe000a9cbdd0` → `0xfffffe000a9c6310` (22 → 22 instrs)
```diff
  0xfffffe000a9cbe20: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9cbe24: retabsppc 0xfffffe000a9cbdd4
+ 0xfffffe000a9c6364: retabsppc 0xfffffe000a9c6314
```
##### `0xfffffe000a9cbe28` → `0xfffffe000a9c6368` (29 → 29 instrs)
```diff
  0xfffffe000a9cbe94: ldp x22, x21, [sp], #0x30
- 0xfffffe000a9cbe98: retabsppc 0xfffffe000a9cbe2c
+ 0xfffffe000a9c63d8: retabsppc 0xfffffe000a9c636c
```
##### `0xfffffe000a9cbeb8` → `0xfffffe000a9c63f8` (11 → 11 instrs)
```diff
  0xfffffe000a9cbedc: add sp, sp, #0x20
- 0xfffffe000a9cbee0: retabsppc 0xfffffe000a9cbebc
+ 0xfffffe000a9c6420: retabsppc 0xfffffe000a9c63fc
```
##### `0xfffffe000a9cbee4` → `0xfffffe000a9c6424` (47 → 47 instrs)
```diff
  0xfffffe000a9cbf98: add sp, sp, #0x60
- 0xfffffe000a9cbf9c: retabsppc 0xfffffe000a9cbee8
+ 0xfffffe000a9c64dc: retabsppc 0xfffffe000a9c6428
```
##### `0xfffffe000a9cbfa0` → `0xfffffe000a9c64e0` (401 → 401 instrs)
```diff
  0xfffffe000a9cc5b0: add sp, sp, #0xf0
- 0xfffffe000a9cc5b4: retabsppc 0xfffffe000a9cbfa4
+ 0xfffffe000a9c6af4: retabsppc 0xfffffe000a9c64e4
```
##### `0xfffffe000a9cc5e4` → `0xfffffe000a9c6b24` (174 → 174 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a9cc870: add sp, sp, #0x60
- 0xfffffe000a9cc874: retabsppc 0xfffffe000a9cc5e8
+ 0xfffffe000a9c6db4: retabsppc 0xfffffe000a9c6b28
```
##### `0xfffffe000a9cc89c` → `0xfffffe000a9c6ddc` (164 → 164 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a9ccb00: add sp, sp, #0x60
- 0xfffffe000a9ccb04: retabsppc 0xfffffe000a9cc8a0
+ 0xfffffe000a9c7044: retabsppc 0xfffffe000a9c6de0
```
##### `0xfffffe000a9ccb2c` → `0xfffffe000a9c706c` (164 → 164 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a9ccd90: add sp, sp, #0x60
- 0xfffffe000a9ccd94: retabsppc 0xfffffe000a9ccb30
+ 0xfffffe000a9c72d4: retabsppc 0xfffffe000a9c7070
```
##### `0xfffffe000a9ccdc8` → `0xfffffe000a9c7308` (139 → 139 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a9ccf88: add sp, sp, #0x120
- 0xfffffe000a9ccf8c: retabsppc 0xfffffe000a9ccdcc
+ 0xfffffe000a9c74cc: retabsppc 0xfffffe000a9c730c
```
##### `0xfffffe000a9ccff4` → `0xfffffe000a9c7534` (152 → 152 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffe000a9cd210: add sp, sp, #0x130
- 0xfffffe000a9cd214: retabsppc 0xfffffe000a9ccff8
+ 0xfffffe000a9c7754: retabsppc 0xfffffe000a9c7538
```
##### `0xfffffe000a9cd360` → `0xfffffe000a9c78a0` (144 → 144 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a9cd564: add sp, sp, #0x120
- 0xfffffe000a9cd568: retabsppc 0xfffffe000a9cd364
+ 0xfffffe000a9c7aa8: retabsppc 0xfffffe000a9c78a4
```
##### `0xfffffe000a9cd5a0` → `0xfffffe000a9c7ae0` (163 → 163 instrs)
```diff
  0xfffffe000a9cd808: add sp, sp, #0x140
- 0xfffffe000a9cd80c: retabsppc 0xfffffe000a9cd5a4
+ 0xfffffe000a9c7d4c: retabsppc 0xfffffe000a9c7ae4
```
##### `0xfffffe000a9cd838` → `0xfffffe000a9c7d78` (95 → 95 instrs)
```diff
  0xfffffe000a9cd9a0: add sp, sp, #0xf0
- 0xfffffe000a9cd9a4: retabsppc 0xfffffe000a9cd83c
+ 0xfffffe000a9c7ee4: retabsppc 0xfffffe000a9c7d7c
```
##### `0xfffffe000a9cd9b4` → `0xfffffe000a9c7ef4` (115 → 115 instrs)
```diff
  0xfffffe000a9cdb74: add sp, sp, #0x160
- 0xfffffe000a9cdb78: retabsppc 0xfffffe000a9cd9b8
+ 0xfffffe000a9c80b8: retabsppc 0xfffffe000a9c7ef8
```
##### `0xfffffe000a9cdb8c` → `0xfffffe000a9c80cc` (93 → 93 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a9cdcd4: add sp, sp, #0x120
- 0xfffffe000a9cdcd8: retabsppc 0xfffffe000a9cdb90
+ 0xfffffe000a9c8218: retabsppc 0xfffffe000a9c80d0
```
##### `0xfffffe000a9cdd00` → `0xfffffe000a9c8240` (102 → 102 instrs)
```diff
  0xfffffe000a9cde84: add sp, sp, #0x110
- 0xfffffe000a9cde88: retabsppc 0xfffffe000a9cdd04
+ 0xfffffe000a9c83c8: retabsppc 0xfffffe000a9c8244
```
</details>

## `com.apple.driver.IODARTFamily` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe00079d76c0` → `0xfffffe00079d31a0`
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
| `0xfffffe000a0b8100` | `0xfffffe000a0b2640` | `280 → 280` | `7` | — |
| `0xfffffe000a0c2e14` | `0xfffffe000a0bd354` | `375 → 375` | `4` | `callPlatformFunction`, `IODARTMapper`, `(%s) %s::%s: passed object %p is not IODARTVMAllocator\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a0b8fa0` | `0xfffffe000a0b34e0` | `30 → 30` | `2` | — |
| `0xfffffe000a0bdfd0` | `0xfffffe000a0b8510` | `95 → 95` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0be584` | `0xfffffe000a0b8ac4` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0be608` | `0xfffffe000a0b8b48` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0beb14` | `0xfffffe000a0b9054` | `78 → 78` | `2` | `_iomdCacheReclaimStop`, `IODARTMapper`, `(%s) %s::%s: result=%d,_reclaimScheduled=%d\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a0c10d0` | `0xfffffe000a0bb610` | `112 → 112` | `2` | `_iovmFree`, `IODARTMapper`, `(%s) %s::%s: free request at 0x%08x has different number of clie…`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a0c75f4` | `0xfffffe000a0c1b34` | `388 → 388` | `2` | `retrieveVMLimits`, `externalMethod`, `IODARTMapperClient`, `(%s) %s::%s: GetAllocations: no structure or descriptor\n` |
| `0xfffffe000a0b5f80` | `0xfffffe000a0b04c0` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a0b5fd4` | `0xfffffe000a0b0514` | `17 → 17` | `1` | `dead-mappings` |
| `0xfffffe000a0b6030` | `0xfffffe000a0b0570` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a0b60b4` | `0xfffffe000a0b05f4` | `367 → 367` | `1` | `dart-options`, `smmu-options`, `manual-availability`, `relaxed-rw-protections`, +12 more |
| `0xfffffe000a0b6670` | `0xfffffe000a0b0bb0` | `31 → 31` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0b66ec` | `0xfffffe000a0b0c2c` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0b6850` | `0xfffffe000a0b0d90` | `45 → 45` | `1` | — |
| `0xfffffe000a0b6904` | `0xfffffe000a0b0e44` | `13 → 13` | `1` | — |
| `0xfffffe000a0b6954` | `0xfffffe000a0b0e94` | `39 → 39` | `1` | — |
| `0xfffffe000a0b69f0` | `0xfffffe000a0b0f30` | `60 → 60` | `1` | — |
| `0xfffffe000a0b6ae0` | `0xfffffe000a0b1020` | `39 → 39` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0b6bac` | `0xfffffe000a0b10ec` | `209 → 209` | `1` | `pt-region-%d`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0b6ef0` | `0xfffffe000a0b1430` | `83 → 83` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0b703c` | `0xfffffe000a0b157c` | `77 → 77` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a0b7170` | `0xfffffe000a0b16b0` | `109 → 109` | `1` | `%s(%d): L%u(%d) page table @ %p:\n`, `  %016llx`, `%s L%u(%d): %04X:`, `%s\n` |
| `0xfffffe000a0b7324` | `0xfffffe000a0b1864` | `50 → 50` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a0b73ec` | `0xfffffe000a0b192c` | `648 → 648` | `1` | `real-time`, `l%u-tt-%u`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, +3 more |
| `0xfffffe000a0b7e58` | `0xfffffe000a0b2398` | `57 → 57` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a0b7f88` | `0xfffffe000a0b24c8` | `43 → 43` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0b8058` | `0xfffffe000a0b2598` | `42 → 42` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0b8560` | `0xfffffe000a0b2aa0` | `40 → 40` | `1` | — |
| `0xfffffe000a0b8618` | `0xfffffe000a0b2b58` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0b877c` | `0xfffffe000a0b2cbc` | `171 → 171` | `1` | `_errorHandlerUnregister`, `IODART`, `(%s) %s::%s: client_function=%p,%p clientObject=%p,%p clientOpti…`, `/IODART.cpp`, +1 more |
| `0xfffffe000a0b8a64` | `0xfffffe000a0b2fa4` | `13 → 13` | `1` | — |
| `0xfffffe000a0b8a98` | `0xfffffe000a0b2fd8` | `19 → 19` | `1` | — |
| `0xfffffe000a0b8b6c` | `0xfffffe000a0b30ac` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a0b8bc0` | `0xfffffe000a0b3100` | `14 → 14` | `1` | — |
| `0xfffffe000a0b8bf8` | `0xfffffe000a0b3138` | `14 → 14` | `1` | — |
| `0xfffffe000a0b8c40` | `0xfffffe000a0b3180` | `15 → 15` | `1` | — |
| `0xfffffe000a0b8ca4` | `0xfffffe000a0b31e4` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a0b8cf0` | `0xfffffe000a0b3230` | `27 → 27` | `1` | — |
| `0xfffffe000a0b8d70` | `0xfffffe000a0b32b0` | `23 → 23` | `1` | — |
| `0xfffffe000a0b8dcc` | `0xfffffe000a0b330c` | `23 → 23` | `1` | — |
| `0xfffffe000a0b8e28` | `0xfffffe000a0b3368` | `27 → 27` | `1` | — |
| `0xfffffe000a0b8e94` | `0xfffffe000a0b33d4` | `45 → 45` | `1` | — |
| `0xfffffe000a0b8f48` | `0xfffffe000a0b3488` | `22 → 22` | `1` | — |
| `0xfffffe000a0b90e8` | `0xfffffe000a0b3628` | `38 → 38` | `1` | `IODART`, `IODARTMapperNub` |
| `0xfffffe000a0b9180` | `0xfffffe000a0b36c0` | `12 → 12` | `1` | — |
| `0xfffffe000a0b91cc` | `0xfffffe000a0b370c` | `19 → 19` | `1` | `IODARTClient` |
| `0xfffffe000a0b9220` | `0xfffffe000a0b3760` | `14 → 14` | `1` | — |
| `0xfffffe000a0b9258` | `0xfffffe000a0b3798` | `14 → 14` | `1` | — |
| `0xfffffe000a0b92a0` | `0xfffffe000a0b37e0` | `15 → 15` | `1` | — |
| `0xfffffe000a0b9304` | `0xfffffe000a0b3844` | `19 → 19` | `1` | `IODARTClient` |
| `0xfffffe000a0b9350` | `0xfffffe000a0b3890` | `27 → 27` | `1` | — |
| `0xfffffe000a0b93d0` | `0xfffffe000a0b3910` | `23 → 23` | `1` | — |
| `0xfffffe000a0b942c` | `0xfffffe000a0b396c` | `23 → 23` | `1` | — |
| `0xfffffe000a0b9490` | `0xfffffe000a0b39d0` | `33 → 33` | `1` | — |
| `0xfffffe000a0b9514` | `0xfffffe000a0b3a54` | `77 → 77` | `1` | `destroyMapper` |
| `0xfffffe000a0b9648` | `0xfffffe000a0b3b88` | `32 → 32` | `1` | — |
| `0xfffffe000a0b96c8` | `0xfffffe000a0b3c08` | `96 → 96` | `1` | `_mapClientBuffer`, `IODARTClient`, `(%s) %s::%s: descriptor map failed\n`, `/IODARTClient.cpp`, +1 more |
| `0xfffffe000a0b9848` | `0xfffffe000a0b3d88` | `62 → 62` | `1` | — |
| … | … | … | … | _154 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 214)</i></summary>

##### `0xfffffe000a0b8100` → `0xfffffe000a0b2640` (280 → 280 instrs)
```diff
  0xfffffe000a0b81ac: ldp x26, x25, [sp], #0x50
- 0xfffffe000a0b81b0: autibsppc 0xfffffe000a0b8104
+ 0xfffffe000a0b26f0: autibsppc 0xfffffe000a0b2644
  0xfffffe000a0b81f8: ldp x26, x25, [sp], #0x50
- 0xfffffe000a0b81fc: autibsppc 0xfffffe000a0b8104
+ 0xfffffe000a0b273c: autibsppc 0xfffffe000a0b2644
  0xfffffe000a0b8230: ldp x26, x25, [sp], #0x50
- 0xfffffe000a0b8234: retabsppc 0xfffffe000a0b8104
+ 0xfffffe000a0b2774: retabsppc 0xfffffe000a0b2644
  0xfffffe000a0b831c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a0b8320: autibsppc 0xfffffe000a0b8104
+ 0xfffffe000a0b2860: autibsppc 0xfffffe000a0b2644
  0xfffffe000a0b83f0: ldp x26, x25, [sp], #0x50
- 0xfffffe000a0b83f4: autibsppc 0xfffffe000a0b8104
+ 0xfffffe000a0b2934: autibsppc 0xfffffe000a0b2644
  0xfffffe000a0b8498: ldp x26, x25, [sp], #0x50
- 0xfffffe000a0b849c: autibsppc 0xfffffe000a0b8104
+ 0xfffffe000a0b29dc: autibsppc 0xfffffe000a0b2644
  0xfffffe000a0b854c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a0b8550: autibsppc 0xfffffe000a0b8104
+ 0xfffffe000a0b2a90: autibsppc 0xfffffe000a0b2644
```
##### `0xfffffe000a0c2e14` → `0xfffffe000a0bd354` (375 → 375 instrs — refs: 'callPlatformFunction', 'IODARTMapper', '(%s) %s::%s: passed object %p is not IODARTVMAllocator\n')
```diff
  0xfffffe000a0c3078: add sp, sp, #0x90
- 0xfffffe000a0c307c: autibsppc 0xfffffe000a0c2e18
+ 0xfffffe000a0bd5bc: autibsppc 0xfffffe000a0bd358
  0xfffffe000a0c3110: add sp, sp, #0x90
- 0xfffffe000a0c3114: autibsppc 0xfffffe000a0c2e18
+ 0xfffffe000a0bd654: autibsppc 0xfffffe000a0bd358
  0xfffffe000a0c321c: add sp, sp, #0x90
- 0xfffffe000a0c3220: retabsppc 0xfffffe000a0c2e18
+ 0xfffffe000a0bd760: retabsppc 0xfffffe000a0bd358
  0xfffffe000a0c3260: add sp, sp, #0x90
- 0xfffffe000a0c3264: autibsppc 0xfffffe000a0c2e18
+ 0xfffffe000a0bd7a4: autibsppc 0xfffffe000a0bd358
```
##### `0xfffffe000a0b8fa0` → `0xfffffe000a0b34e0` (30 → 30 instrs)
```diff
  0xfffffe000a0b8fd8: ldp x22, x21, [sp], #0x30
- 0xfffffe000a0b8fdc: retabsppc 0xfffffe000a0b8fa4
+ 0xfffffe000a0b351c: retabsppc 0xfffffe000a0b34e4
  0xfffffe000a0b9004: ldp x22, x21, [sp], #0x30
- 0xfffffe000a0b9008: autibsppc 0xfffffe000a0b8fa4
+ 0xfffffe000a0b3548: autibsppc 0xfffffe000a0b34e4
```
##### `0xfffffe000a0bdfd0` → `0xfffffe000a0b8510` (95 → 95 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0be01c: add sp, sp, #0x40
- 0xfffffe000a0be020: retabsppc 0xfffffe000a0bdfd4
+ 0xfffffe000a0b8560: retabsppc 0xfffffe000a0b8514
  0xfffffe000a0be0e8: add sp, sp, #0x40
- 0xfffffe000a0be0ec: autibsppc 0xfffffe000a0bdfd4
+ 0xfffffe000a0b862c: autibsppc 0xfffffe000a0b8514
```
##### `0xfffffe000a0be584` → `0xfffffe000a0b8ac4` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0be5c8: add sp, sp, #0x40
- 0xfffffe000a0be5cc: autibsppc 0xfffffe000a0be588
+ 0xfffffe000a0b8b0c: autibsppc 0xfffffe000a0b8ac8
  0xfffffe000a0be5dc: add sp, sp, #0x40
- 0xfffffe000a0be5e0: retabsppc 0xfffffe000a0be588
+ 0xfffffe000a0b8b20: retabsppc 0xfffffe000a0b8ac8
```
##### `0xfffffe000a0be608` → `0xfffffe000a0b8b48` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0be64c: add sp, sp, #0x40
- 0xfffffe000a0be650: autibsppc 0xfffffe000a0be60c
+ 0xfffffe000a0b8b90: autibsppc 0xfffffe000a0b8b4c
  0xfffffe000a0be660: add sp, sp, #0x40
- 0xfffffe000a0be664: retabsppc 0xfffffe000a0be60c
+ 0xfffffe000a0b8ba4: retabsppc 0xfffffe000a0b8b4c
```
##### `0xfffffe000a0beb14` → `0xfffffe000a0b9054` (78 → 78 instrs — refs: '_iomdCacheReclaimStop', 'IODARTMapper', '(%s) %s::%s: result=%d,_reclaimScheduled=%d\n')
```diff
  0xfffffe000a0bebdc: add sp, sp, #0x50
- 0xfffffe000a0bebe0: retabsppc 0xfffffe000a0beb18
+ 0xfffffe000a0b9120: retabsppc 0xfffffe000a0b9058
  0xfffffe000a0bec1c: add sp, sp, #0x50
- 0xfffffe000a0bec20: autibsppc 0xfffffe000a0beb18
+ 0xfffffe000a0b9160: autibsppc 0xfffffe000a0b9058
```
##### `0xfffffe000a0c10d0` → `0xfffffe000a0bb610` (112 → 112 instrs — refs: '_iovmFree', 'IODARTMapper', '(%s) %s::%s: free request at 0x%08x has different number of ')
```diff
  0xfffffe000a0c11a8: add sp, sp, #0xa0
- 0xfffffe000a0c11ac: autibsppc 0xfffffe000a0c10d4
+ 0xfffffe000a0bb6ec: autibsppc 0xfffffe000a0bb614
  0xfffffe000a0c1264: add sp, sp, #0xa0
- 0xfffffe000a0c1268: retabsppc 0xfffffe000a0c10d4
+ 0xfffffe000a0bb7a8: retabsppc 0xfffffe000a0bb614
```
##### `0xfffffe000a0c75f4` → `0xfffffe000a0c1b34` (388 → 388 instrs — refs: 'retrieveVMLimits', 'externalMethod', 'IODARTMapperClient')
```diff
  0xfffffe000a0c7a10: add sp, sp, #0xa0
- 0xfffffe000a0c7a14: autibsppc 0xfffffe000a0c75f8
+ 0xfffffe000a0c1f54: autibsppc 0xfffffe000a0c1b38
  0xfffffe000a0c7a5c: add sp, sp, #0xa0
- 0xfffffe000a0c7a60: retabsppc 0xfffffe000a0c75f8
+ 0xfffffe000a0c1fa0: retabsppc 0xfffffe000a0c1b38
```
##### `0xfffffe000a0b5f80` → `0xfffffe000a0b04c0` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a0b5fc4: ldp x29, x30, [sp], #0x10
- 0xfffffe000a0b5fc8: retabsppc 0xfffffe000a0b5f84
+ 0xfffffe000a0b0508: retabsppc 0xfffffe000a0b04c4
```
##### `0xfffffe000a0b5fd4` → `0xfffffe000a0b0514` (17 → 17 instrs — refs: 'dead-mappings')
```diff
  0xfffffe000a0b6010: ldp x29, x30, [sp], #0x10
- 0xfffffe000a0b6014: retabsppc 0xfffffe000a0b5fd8
+ 0xfffffe000a0b0554: retabsppc 0xfffffe000a0b0518
```
##### `0xfffffe000a0b6030` → `0xfffffe000a0b0570` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a0b6074: ldp x29, x30, [sp], #0x10
- 0xfffffe000a0b6078: retabsppc 0xfffffe000a0b6034
+ 0xfffffe000a0b05b8: retabsppc 0xfffffe000a0b0574
```
##### `0xfffffe000a0b60b4` → `0xfffffe000a0b05f4` (367 → 367 instrs — refs: 'dart-options', 'smmu-options', 'manual-availability')
```diff
  0xfffffe000a0b65c4: add sp, sp, #0x60
- 0xfffffe000a0b65c8: retabsppc 0xfffffe000a0b60b8
+ 0xfffffe000a0b0b08: retabsppc 0xfffffe000a0b05f8
```
##### `0xfffffe000a0b6670` → `0xfffffe000a0b0bb0` (31 → 31 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0b66b4: add sp, sp, #0x30
- 0xfffffe000a0b66b8: retabsppc 0xfffffe000a0b6674
+ 0xfffffe000a0b0bf8: retabsppc 0xfffffe000a0b0bb4
```
##### `0xfffffe000a0b66ec` → `0xfffffe000a0b0c2c` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0b6818: add sp, sp, #0x50
- 0xfffffe000a0b681c: autibsppc 0xfffffe000a0b66f0
+ 0xfffffe000a0b0d5c: autibsppc 0xfffffe000a0b0c30
```
##### `0xfffffe000a0b6850` → `0xfffffe000a0b0d90` (45 → 45 instrs)
```diff
  0xfffffe000a0b68fc: ldp x22, x21, [sp], #0x30
- 0xfffffe000a0b6900: retabsppc 0xfffffe000a0b6854
+ 0xfffffe000a0b0e40: retabsppc 0xfffffe000a0b0d94
```
##### `0xfffffe000a0b6904` → `0xfffffe000a0b0e44` (13 → 13 instrs)
```diff
  0xfffffe000a0b6930: ldp x20, x19, [sp], #0x20
- 0xfffffe000a0b6934: retabsppc 0xfffffe000a0b6908
+ 0xfffffe000a0b0e74: retabsppc 0xfffffe000a0b0e48
```
##### `0xfffffe000a0b6954` → `0xfffffe000a0b0e94` (39 → 39 instrs)
```diff
  0xfffffe000a0b69e4: ldp x22, x21, [sp], #0x30
- 0xfffffe000a0b69e8: autibsppc 0xfffffe000a0b6954
+ 0xfffffe000a0b0f28: autibsppc 0xfffffe000a0b0e94
```
##### `0xfffffe000a0b69f0` → `0xfffffe000a0b0f30` (60 → 60 instrs)
```diff
  0xfffffe000a0b6ad8: ldp x22, x21, [sp], #0x30
- 0xfffffe000a0b6adc: retabsppc 0xfffffe000a0b69f4
+ 0xfffffe000a0b101c: retabsppc 0xfffffe000a0b0f34
```
##### `0xfffffe000a0b6ae0` → `0xfffffe000a0b1020` (39 → 39 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0b6b50: add sp, sp, #0x40
- 0xfffffe000a0b6b54: retabsppc 0xfffffe000a0b6ae4
+ 0xfffffe000a0b1094: retabsppc 0xfffffe000a0b1024
```
##### `0xfffffe000a0b6bac` → `0xfffffe000a0b10ec` (209 → 209 instrs — refs: 'pt-region-%d', '/IODART.cpp', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a0b6e54: add sp, sp, #0x110
- 0xfffffe000a0b6e58: retabsppc 0xfffffe000a0b6bb0
+ 0xfffffe000a0b1398: retabsppc 0xfffffe000a0b10f0
```
##### `0xfffffe000a0b6ef0` → `0xfffffe000a0b1430` (83 → 83 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0b7004: add sp, sp, #0x30
- 0xfffffe000a0b7008: retabsppc 0xfffffe000a0b6ef4
+ 0xfffffe000a0b1548: retabsppc 0xfffffe000a0b1434
```
##### `0xfffffe000a0b703c` → `0xfffffe000a0b157c` (77 → 77 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a0b7114: add sp, sp, #0x70
- 0xfffffe000a0b7118: retabsppc 0xfffffe000a0b7040
+ 0xfffffe000a0b1658: retabsppc 0xfffffe000a0b1580
```
##### `0xfffffe000a0b7170` → `0xfffffe000a0b16b0` (109 → 109 instrs — refs: '%s(%d): L%u(%d) page table @ %p:\n', '  %016llx', '%s L%u(%d): %04X:')
```diff
  0xfffffe000a0b7238: add sp, sp, #0x1a0
- 0xfffffe000a0b723c: retabsppc 0xfffffe000a0b7174
+ 0xfffffe000a0b177c: retabsppc 0xfffffe000a0b16b4
```
##### `0xfffffe000a0b7324` → `0xfffffe000a0b1864` (50 → 50 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a0b739c: add sp, sp, #0x30
- 0xfffffe000a0b73a0: retabsppc 0xfffffe000a0b7328
+ 0xfffffe000a0b18e0: retabsppc 0xfffffe000a0b1868
```
##### `0xfffffe000a0b73ec` → `0xfffffe000a0b192c` (648 → 648 instrs — refs: 'real-time', 'l%u-tt-%u', '/IODART.cpp')
```diff
  0xfffffe000a0b7d40: add sp, sp, #0x130
- 0xfffffe000a0b7d44: retabsppc 0xfffffe000a0b73f0
+ 0xfffffe000a0b2284: retabsppc 0xfffffe000a0b1930
```
##### `0xfffffe000a0b7e58` → `0xfffffe000a0b2398` (57 → 57 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a0b7eec: add sp, sp, #0x30
- 0xfffffe000a0b7ef0: retabsppc 0xfffffe000a0b7e5c
+ 0xfffffe000a0b2430: retabsppc 0xfffffe000a0b239c
```
##### `0xfffffe000a0b7f88` → `0xfffffe000a0b24c8` (43 → 43 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0b8008: add sp, sp, #0x40
- 0xfffffe000a0b800c: retabsppc 0xfffffe000a0b7f8c
+ 0xfffffe000a0b254c: retabsppc 0xfffffe000a0b24cc
```
##### `0xfffffe000a0b8058` → `0xfffffe000a0b2598` (42 → 42 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0b80c8: add sp, sp, #0x40
- 0xfffffe000a0b80cc: autibsppc 0xfffffe000a0b805c
+ 0xfffffe000a0b260c: autibsppc 0xfffffe000a0b259c
```
##### `0xfffffe000a0b8560` → `0xfffffe000a0b2aa0` (40 → 40 instrs)
```diff
  0xfffffe000a0b85f8: ldp x24, x23, [sp], #0x40
- 0xfffffe000a0b85fc: retabsppc 0xfffffe000a0b8564
+ 0xfffffe000a0b2b3c: retabsppc 0xfffffe000a0b2aa4
```
##### `0xfffffe000a0b8618` → `0xfffffe000a0b2b58` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0b8750: add sp, sp, #0x70
- 0xfffffe000a0b8754: retabsppc 0xfffffe000a0b861c
+ 0xfffffe000a0b2c94: retabsppc 0xfffffe000a0b2b5c
```
##### `0xfffffe000a0b877c` → `0xfffffe000a0b2cbc` (171 → 171 instrs — refs: '_errorHandlerUnregister', 'IODART', '(%s) %s::%s: client_function=%p,%p clientObject=%p,%p client')
```diff
  0xfffffe000a0b89ec: add sp, sp, #0xd0
- 0xfffffe000a0b89f0: retabsppc 0xfffffe000a0b8780
+ 0xfffffe000a0b2f30: retabsppc 0xfffffe000a0b2cc0
```
##### `0xfffffe000a0b8a64` → `0xfffffe000a0b2fa4` (13 → 13 instrs)
```diff
  0xfffffe000a0b8a90: add sp, sp, #0x20
- 0xfffffe000a0b8a94: retabsppc 0xfffffe000a0b8a68
+ 0xfffffe000a0b2fd4: retabsppc 0xfffffe000a0b2fa8
```
##### `0xfffffe000a0b8a98` → `0xfffffe000a0b2fd8` (19 → 19 instrs)
```diff
  0xfffffe000a0b8adc: ldp x20, x19, [sp], #0x20
- 0xfffffe000a0b8ae0: retabsppc 0xfffffe000a0b8a9c
+ 0xfffffe000a0b3020: retabsppc 0xfffffe000a0b2fdc
```
##### `0xfffffe000a0b8b6c` → `0xfffffe000a0b30ac` (19 → 19 instrs — refs: 'IODARTMapperNub')
```diff
  0xfffffe000a0b8bb0: ldp x29, x30, [sp], #0x10
- 0xfffffe000a0b8bb4: retabsppc 0xfffffe000a0b8b70
+ 0xfffffe000a0b30f4: retabsppc 0xfffffe000a0b30b0
```
##### `0xfffffe000a0b8bc0` → `0xfffffe000a0b3100` (14 → 14 instrs)
```diff
  0xfffffe000a0b8bf0: ldp x29, x30, [sp], #0x10
- 0xfffffe000a0b8bf4: retabsppc 0xfffffe000a0b8bc4
+ 0xfffffe000a0b3134: retabsppc 0xfffffe000a0b3104
```
##### `0xfffffe000a0b8bf8` → `0xfffffe000a0b3138` (14 → 14 instrs)
```diff
  0xfffffe000a0b8c28: ldp x29, x30, [sp], #0x10
- 0xfffffe000a0b8c2c: retabsppc 0xfffffe000a0b8bfc
+ 0xfffffe000a0b316c: retabsppc 0xfffffe000a0b313c
```
##### `0xfffffe000a0b8c40` → `0xfffffe000a0b3180` (15 → 15 instrs)
```diff
  0xfffffe000a0b8c70: ldp x20, x19, [sp], #0x20
- 0xfffffe000a0b8c74: autibsppc 0xfffffe000a0b8c44
+ 0xfffffe000a0b31b4: autibsppc 0xfffffe000a0b3184
```
##### `0xfffffe000a0b8ca4` → `0xfffffe000a0b31e4` (19 → 19 instrs — refs: 'IODARTMapperNub')
```diff
  0xfffffe000a0b8ce8: ldp x29, x30, [sp], #0x10
- 0xfffffe000a0b8cec: retabsppc 0xfffffe000a0b8ca8
+ 0xfffffe000a0b322c: retabsppc 0xfffffe000a0b31e8
```
##### `0xfffffe000a0b8cf0` → `0xfffffe000a0b3230` (27 → 27 instrs)
```diff
  0xfffffe000a0b8d54: ldp x20, x19, [sp], #0x20
- 0xfffffe000a0b8d58: retabsppc 0xfffffe000a0b8cf4
+ 0xfffffe000a0b3298: retabsppc 0xfffffe000a0b3234
```
</details>
