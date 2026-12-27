# DART High-Level Diff: 27.3 beta 2 (24C5049f) → 27.3 beta 3 (24C5058a)

## Kext Overview

| Kext | Status | Functions (Old → New) | Changed / Added / Removed | Strings (+/-) |
| :--- | :--- | :---: | :---: | :---: |
| `com.apple.driver.AppleGen3DART` | `changed` | `187 → 187` | `93 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.AudioSharedDARTMapperProxy` | `changed` | `157 → 157` | `58 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.IODARTFamily` | `changed` | `398 → 398` | `214 / +0 / -0` | `+0 / -0` |

## `com.apple.driver.AppleGen3DART` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe000747e3d0` → `0xfffffe000747e3d0`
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
| `0xfffffe0008d1c200` | `0xfffffe0008d1c260` | `69 → 69` | `2` | — |
| `0xfffffe0008d1e374` | `0xfffffe0008d1e3d4` | `99 → 99` | `2` | `_interruptAction`, `AppleGen3DART`, `(%s) %s::%s: DART interrupt while dirty shutdown is in progress\…`, `(%s) %s::%s: Spurious DART/SMMU interrupt: interrupt index %d\n` |
| `0xfffffe0008d1ec18` | `0xfffffe0008d1ec78` | `415 → 415` | `2` | `SMMU`, `DART`, ` after shutdown`, `_fatalException`, +28 more |
| `0xfffffe0008d204dc` | `0xfffffe0008d2053c` | `28 → 28` | `2` | — |
| `0xfffffe0008d23c8c` | `0xfffffe0008d23cec` | `698 → 698` | `2` | `AppleHxDARTSPTM.cpp`, `"dart (%s): remapping allowed only for read-only mapping, iova %…`, `"dart (%s): map_idx oob %zu" @%s:%d`, `"dart (%s): pa %#llx len %#lx wraps around" @%s:%d`, +8 more |
| `0xfffffe0008d18b10` | `0xfffffe0008d18b70` | `19 → 19` | `1` | `AppleGen3DART` |
| `0xfffffe0008d18b64` | `0xfffffe0008d18bc4` | `14 → 14` | `1` | — |
| `0xfffffe0008d18b9c` | `0xfffffe0008d18bfc` | `14 → 14` | `1` | — |
| `0xfffffe0008d18be4` | `0xfffffe0008d18c44` | `15 → 15` | `1` | — |
| `0xfffffe0008d18c48` | `0xfffffe0008d18ca8` | `19 → 19` | `1` | `AppleGen3DART` |
| `0xfffffe0008d18c94` | `0xfffffe0008d18cf4` | `27 → 27` | `1` | — |
| `0xfffffe0008d18d14` | `0xfffffe0008d18d74` | `23 → 23` | `1` | — |
| `0xfffffe0008d18d70` | `0xfffffe0008d18dd0` | `23 → 23` | `1` | — |
| `0xfffffe0008d18dcc` | `0xfffffe0008d18e2c` | `539 → 539` | `1` | `start`, `AppleGen3DART`, `(%s) %s::%s: Full state capture log option ignored -- requires l…`, `dart-id`, +10 more |
| `0xfffffe0008d19638` | `0xfffffe0008d19698` | `763 → 763` | `1` | `sids`, `bypass`, `bypass-address`, `pio-granularity`, +46 more |
| `0xfffffe0008d1a224` | `0xfffffe0008d1a284` | `1295 → 1295` | `1` | `protection-granularity`, `vm-size`, `vm-base`, `vm-alignment`, +20 more |
| `0xfffffe0008d1b660` | `0xfffffe0008d1b6c0` | `74 → 74` | `1` | `_dartSetupInstance`, ` %s completed for %s instance %d`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d1b788` | `0xfffffe0008d1b7e8` | `42 → 42` | `1` | `_smmuSetup`, ` %s completed for %s`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d1b830` | `0xfffffe0008d1b890` | `96 → 96` | `1` | `_smmuSetupInstance`, ` %s completed for %s instance %d`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d1b9b0` | `0xfffffe0008d1ba10` | `501 → 501` | `1` | `dual-vc-llt-workaround-%d`, `filter-data-instance-%d`, `dapf-instance-%d`, `allow-dram-apf-slices-%d`, +8 more |
| `0xfffffe0008d1c198` | `0xfffffe0008d1c1f8` | `26 → 26` | `1` | — |
| `0xfffffe0008d1c314` | `0xfffffe0008d1c374` | `65 → 65` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d1c418` | `0xfffffe0008d1c478` | `29 → 29` | `1` | — |
| `0xfffffe0008d1c48c` | `0xfffffe0008d1c4ec` | `50 → 50` | `1` | — |
| `0xfffffe0008d1c554` | `0xfffffe0008d1c5b4` | `80 → 80` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d1c994` | `0xfffffe0008d1c9f4` | `64 → 64` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d1ca94` | `0xfffffe0008d1caf4` | `140 → 140` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d1ccc4` | `0xfffffe0008d1cd24` | `85 → 85` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d1ce18` | `0xfffffe0008d1ce78` | `65 → 65` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0008d1cf1c` | `0xfffffe0008d1cf7c` | `113 → 113` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleGen3DART.cpp`, `"%s: failed to create dynamic SID %u for mapper %p: 0x%x" @%s:%d` |
| `0xfffffe0008d1d0e0` | `0xfffffe0008d1d140` | `142 → 142` | `1` | `AppleGen3DART.cpp`, `"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffe0008d1d334` | `0xfffffe0008d1d394` | `35 → 35` | `1` | — |
| `0xfffffe0008d1d3c0` | `0xfffffe0008d1d420` | `23 → 23` | `1` | — |
| `0xfffffe0008d1d41c` | `0xfffffe0008d1d47c` | `123 → 123` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d1d608` | `0xfffffe0008d1d668` | `43 → 43` | `1` | — |
| `0xfffffe0008d1d6b4` | `0xfffffe0008d1d714` | `26 → 26` | `1` | — |
| `0xfffffe0008d1d71c` | `0xfffffe0008d1d77c` | `143 → 143` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0008d1d9b8` | `0xfffffe0008d1da18` | `176 → 176` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0008d1dc78` | `0xfffffe0008d1dcd8` | `190 → 190` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleGen3DART.cpp`, `(%s) %s:%u: VERIFY failed`, +2 more |
| `0xfffffe0008d1df70` | `0xfffffe0008d1dfd0` | `109 → 109` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0008d1e124` | `0xfffffe0008d1e184` | `65 → 65` | `1` | — |
| `0xfffffe0008d1e248` | `0xfffffe0008d1e2a8` | `75 → 75` | `1` | `%s-%d`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d1e508` | `0xfffffe0008d1e568` | `62 → 62` | `1` | — |
| `0xfffffe0008d1e600` | `0xfffffe0008d1e660` | `114 → 114` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleGen3DART.cpp`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0008d1e7c8` | `0xfffffe0008d1e828` | `215 → 215` | `1` | `AppleGen3DART.cpp`, `"%s (%p): Segment table changed: md %p page %#x segmentRefs[%#ll…`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffe0008d1eb2c` | `0xfffffe0008d1eb8c` | `59 → 59` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d1f294` | `0xfffffe0008d1f2f4` | `255 → 255` | `1` | `read`, `write`, ` after shutdown`, ` when unavailable`, +11 more |
| `0xfffffe0008d1f6d0` | `0xfffffe0008d1f730` | `304 → 304` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d1fb90` | `0xfffffe0008d1fbf0` | `231 → 231` | `1` | — |
| `0xfffffe0008d1ff2c` | `0xfffffe0008d1ff8c` | `55 → 55` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d20008` | `0xfffffe0008d20068` | `55 → 55` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d200e4` | `0xfffffe0008d20144` | `175 → 175` | `1` | `_handleInterrupt`, `AppleGen3DART`, `(%s) %s::%s: DART interrupt while disabled by the client\n` |
| `0xfffffe0008d203ac` | `0xfffffe0008d2040c` | `29 → 29` | `1` | — |
| `0xfffffe0008d20420` | `0xfffffe0008d20480` | `47 → 47` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d2054c` | `0xfffffe0008d205ac` | `97 → 97` | `1` | — |
| `0xfffffe0008d206e0` | `0xfffffe0008d20740` | `123 → 123` | `1` | — |
| `0xfffffe0008d208cc` | `0xfffffe0008d2092c` | `86 → 86` | `1` | — |
| `0xfffffe0008d20a24` | `0xfffffe0008d20a84` | `644 → 644` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d2143c` | `0xfffffe0008d2149c` | `170 → 170` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleGen3DART.cpp` |
| `0xfffffe0008d216e4` | `0xfffffe0008d21744` | `44 → 44` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| … | … | … | … | _33 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 93)</i></summary>

##### `0xfffffe0008d1c200` → `0xfffffe0008d1c260` (69 → 69 instrs)
```diff
  0xfffffe0008d1c24c: ldp x22, x21, [sp], #0x30
- 0xfffffe0008d1c250: autibsppc 0xfffffe0008d1c204
+ 0xfffffe0008d1c2b0: autibsppc 0xfffffe0008d1c264
  0xfffffe0008d1c304: ldp x22, x21, [sp], #0x30
- 0xfffffe0008d1c308: retabsppc 0xfffffe0008d1c204
+ 0xfffffe0008d1c368: retabsppc 0xfffffe0008d1c264
```
##### `0xfffffe0008d1e374` → `0xfffffe0008d1e3d4` (99 → 99 instrs — refs: '_interruptAction', 'AppleGen3DART', '(%s) %s::%s: DART interrupt while dirty shutdown is in progr')
```diff
  0xfffffe0008d1e49c: add sp, sp, #0x50
- 0xfffffe0008d1e4a0: retabsppc 0xfffffe0008d1e378
+ 0xfffffe0008d1e500: retabsppc 0xfffffe0008d1e3d8
  0xfffffe0008d1e4e8: add sp, sp, #0x50
- 0xfffffe0008d1e4ec: autibsppc 0xfffffe0008d1e378
+ 0xfffffe0008d1e54c: autibsppc 0xfffffe0008d1e3d8
```
##### `0xfffffe0008d1ec18` → `0xfffffe0008d1ec78` (415 → 415 instrs — refs: 'SMMU', 'DART', ' after shutdown')
```diff
  0xfffffe0008d1ef44: add sp, sp, #0xc0
- 0xfffffe0008d1ef48: retabsppc 0xfffffe0008d1ec1c
+ 0xfffffe0008d1efa8: retabsppc 0xfffffe0008d1ec7c
  0xfffffe0008d1ef7c: ldrsw x16, [x17, x16, lsl #2]
- 0xfffffe0008d1ef80: adr x17, 0xfffffe0008d1ef80
+ 0xfffffe0008d1efe0: adr x17, 0xfffffe0008d1efe0
```
##### `0xfffffe0008d204dc` → `0xfffffe0008d2053c` (28 → 28 instrs)
```diff
  0xfffffe0008d20534: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d20538: autibsppc 0xfffffe0008d204e0
+ 0xfffffe0008d20598: autibsppc 0xfffffe0008d20540
  0xfffffe0008d20544: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d20548: retabsppc 0xfffffe0008d204e0
+ 0xfffffe0008d205a8: retabsppc 0xfffffe0008d20540
```
##### `0xfffffe0008d23c8c` → `0xfffffe0008d23cec` (698 → 698 instrs — refs: 'AppleHxDARTSPTM.cpp', '"dart (%s): remapping allowed only for read-only mapping, io', '"dart (%s): map_idx oob %zu" @%s:%d')
```diff
  0xfffffe0008d23ce8: add sp, sp, #0x140
- 0xfffffe0008d23cec: autibsppc 0xfffffe0008d23c90
+ 0xfffffe0008d23d4c: autibsppc 0xfffffe0008d23cf0
  0xfffffe0008d23db8: add sp, sp, #0x140
- 0xfffffe0008d23dbc: retabsppc 0xfffffe0008d23c90
+ 0xfffffe0008d23e1c: retabsppc 0xfffffe0008d23cf0
```
##### `0xfffffe0008d18b10` → `0xfffffe0008d18b70` (19 → 19 instrs — refs: 'AppleGen3DART')
```diff
  0xfffffe0008d18b54: ldp x29, x30, [sp], #0x10
- 0xfffffe0008d18b58: retabsppc 0xfffffe0008d18b14
+ 0xfffffe0008d18bb8: retabsppc 0xfffffe0008d18b74
```
##### `0xfffffe0008d18b64` → `0xfffffe0008d18bc4` (14 → 14 instrs)
```diff
  0xfffffe0008d18b94: ldp x29, x30, [sp], #0x10
- 0xfffffe0008d18b98: retabsppc 0xfffffe0008d18b68
+ 0xfffffe0008d18bf8: retabsppc 0xfffffe0008d18bc8
```
##### `0xfffffe0008d18b9c` → `0xfffffe0008d18bfc` (14 → 14 instrs)
```diff
  0xfffffe0008d18bcc: ldp x29, x30, [sp], #0x10
- 0xfffffe0008d18bd0: retabsppc 0xfffffe0008d18ba0
+ 0xfffffe0008d18c30: retabsppc 0xfffffe0008d18c00
```
##### `0xfffffe0008d18be4` → `0xfffffe0008d18c44` (15 → 15 instrs)
```diff
  0xfffffe0008d18c14: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d18c18: autibsppc 0xfffffe0008d18be8
+ 0xfffffe0008d18c78: autibsppc 0xfffffe0008d18c48
```
##### `0xfffffe0008d18c48` → `0xfffffe0008d18ca8` (19 → 19 instrs — refs: 'AppleGen3DART')
```diff
  0xfffffe0008d18c8c: ldp x29, x30, [sp], #0x10
- 0xfffffe0008d18c90: retabsppc 0xfffffe0008d18c4c
+ 0xfffffe0008d18cf0: retabsppc 0xfffffe0008d18cac
```
##### `0xfffffe0008d18c94` → `0xfffffe0008d18cf4` (27 → 27 instrs)
```diff
  0xfffffe0008d18cf8: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d18cfc: retabsppc 0xfffffe0008d18c98
+ 0xfffffe0008d18d5c: retabsppc 0xfffffe0008d18cf8
```
##### `0xfffffe0008d18d14` → `0xfffffe0008d18d74` (23 → 23 instrs)
```diff
  0xfffffe0008d18d68: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d18d6c: retabsppc 0xfffffe0008d18d18
+ 0xfffffe0008d18dcc: retabsppc 0xfffffe0008d18d78
```
##### `0xfffffe0008d18d70` → `0xfffffe0008d18dd0` (23 → 23 instrs)
```diff
  0xfffffe0008d18dc4: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d18dc8: retabsppc 0xfffffe0008d18d74
+ 0xfffffe0008d18e28: retabsppc 0xfffffe0008d18dd4
```
##### `0xfffffe0008d18dcc` → `0xfffffe0008d18e2c` (539 → 539 instrs — refs: 'start', 'AppleGen3DART', '(%s) %s::%s: Full state capture log option ignored -- requir')
```diff
  0xfffffe0008d1956c: ldp x28, x27, [sp], #0x60
- 0xfffffe0008d19570: retabsppc 0xfffffe0008d18dd0
+ 0xfffffe0008d195d0: retabsppc 0xfffffe0008d18e30
```
##### `0xfffffe0008d19638` → `0xfffffe0008d19698` (763 → 763 instrs — refs: 'sids', 'bypass', 'bypass-address')
```diff
  0xfffffe0008d1a14c: add sp, sp, #0x70
- 0xfffffe0008d1a150: retabsppc 0xfffffe0008d1963c
+ 0xfffffe0008d1a1b0: retabsppc 0xfffffe0008d1969c
```
##### `0xfffffe0008d1a224` → `0xfffffe0008d1a284` (1295 → 1295 instrs — refs: 'protection-granularity', 'vm-size', 'vm-base')
```diff
  0xfffffe0008d1b328: add sp, sp, #0x190
- 0xfffffe0008d1b32c: retabsppc 0xfffffe0008d1a228
+ 0xfffffe0008d1b38c: retabsppc 0xfffffe0008d1a288
```
##### `0xfffffe0008d1b660` → `0xfffffe0008d1b6c0` (74 → 74 instrs — refs: '_dartSetupInstance', ' %s completed for %s instance %d', '/AppleGen3DART.cpp')
```diff
  0xfffffe0008d1b750: add sp, sp, #0x50
- 0xfffffe0008d1b754: retabsppc 0xfffffe0008d1b664
+ 0xfffffe0008d1b7b4: retabsppc 0xfffffe0008d1b6c4
```
##### `0xfffffe0008d1b788` → `0xfffffe0008d1b7e8` (42 → 42 instrs — refs: '_smmuSetup', ' %s completed for %s', '/AppleGen3DART.cpp')
```diff
  0xfffffe0008d1b804: add sp, sp, #0x30
- 0xfffffe0008d1b808: retabsppc 0xfffffe0008d1b78c
+ 0xfffffe0008d1b868: retabsppc 0xfffffe0008d1b7ec
```
##### `0xfffffe0008d1b830` → `0xfffffe0008d1b890` (96 → 96 instrs — refs: '_smmuSetupInstance', ' %s completed for %s instance %d', '/AppleGen3DART.cpp')
```diff
  0xfffffe0008d1b96c: add sp, sp, #0x60
- 0xfffffe0008d1b970: retabsppc 0xfffffe0008d1b834
+ 0xfffffe0008d1b9d0: retabsppc 0xfffffe0008d1b894
```
##### `0xfffffe0008d1b9b0` → `0xfffffe0008d1ba10` (501 → 501 instrs — refs: 'dual-vc-llt-workaround-%d', 'filter-data-instance-%d', 'dapf-instance-%d')
```diff
  0xfffffe0008d1c04c: ldp x28, x27, [sp], #0x60
- 0xfffffe0008d1c050: retabsppc 0xfffffe0008d1b9b4
+ 0xfffffe0008d1c0b0: retabsppc 0xfffffe0008d1ba14
```
##### `0xfffffe0008d1c198` → `0xfffffe0008d1c1f8` (26 → 26 instrs)
```diff
  0xfffffe0008d1c1f4: ldp x22, x21, [sp], #0x30
- 0xfffffe0008d1c1f8: autibsppc 0xfffffe0008d1c198
+ 0xfffffe0008d1c258: autibsppc 0xfffffe0008d1c1f8
```
##### `0xfffffe0008d1c314` → `0xfffffe0008d1c374` (65 → 65 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008d1c3e0: add sp, sp, #0x50
- 0xfffffe0008d1c3e4: retabsppc 0xfffffe0008d1c318
+ 0xfffffe0008d1c444: retabsppc 0xfffffe0008d1c378
```
##### `0xfffffe0008d1c418` → `0xfffffe0008d1c478` (29 → 29 instrs)
```diff
  0xfffffe0008d1c484: ldp x22, x21, [sp], #0x30
- 0xfffffe0008d1c488: retabsppc 0xfffffe0008d1c41c
+ 0xfffffe0008d1c4e8: retabsppc 0xfffffe0008d1c47c
```
##### `0xfffffe0008d1c48c` → `0xfffffe0008d1c4ec` (50 → 50 instrs)
```diff
  0xfffffe0008d1c54c: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d1c550: retabsppc 0xfffffe0008d1c490
+ 0xfffffe0008d1c5b0: retabsppc 0xfffffe0008d1c4f0
```
##### `0xfffffe0008d1c554` → `0xfffffe0008d1c5b4` (80 → 80 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008d1c668: add sp, sp, #0x50
- 0xfffffe0008d1c66c: retabsppc 0xfffffe0008d1c558
+ 0xfffffe0008d1c6cc: retabsppc 0xfffffe0008d1c5b8
```
##### `0xfffffe0008d1c994` → `0xfffffe0008d1c9f4` (64 → 64 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008d1ca50: add sp, sp, #0x60
- 0xfffffe0008d1ca54: retabsppc 0xfffffe0008d1c998
+ 0xfffffe0008d1cab4: retabsppc 0xfffffe0008d1c9f8
```
##### `0xfffffe0008d1ca94` → `0xfffffe0008d1caf4` (140 → 140 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008d1cc8c: add sp, sp, #0x60
- 0xfffffe0008d1cc90: retabsppc 0xfffffe0008d1ca98
+ 0xfffffe0008d1ccf0: retabsppc 0xfffffe0008d1caf8
```
##### `0xfffffe0008d1ccc4` → `0xfffffe0008d1cd24` (85 → 85 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008d1cdec: add sp, sp, #0x60
- 0xfffffe0008d1cdf0: retabsppc 0xfffffe0008d1ccc8
+ 0xfffffe0008d1ce50: retabsppc 0xfffffe0008d1cd28
```
##### `0xfffffe0008d1ce18` → `0xfffffe0008d1ce78` (65 → 65 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0008d1cec0: add sp, sp, #0x50
- 0xfffffe0008d1cec4: retabsppc 0xfffffe0008d1ce1c
+ 0xfffffe0008d1cf24: retabsppc 0xfffffe0008d1ce7c
```
##### `0xfffffe0008d1cf1c` → `0xfffffe0008d1cf7c` (113 → 113 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleGen3DART.cpp')
```diff
  0xfffffe0008d1d068: add sp, sp, #0x60
- 0xfffffe0008d1d06c: retabsppc 0xfffffe0008d1cf20
+ 0xfffffe0008d1d0cc: retabsppc 0xfffffe0008d1cf80
```
##### `0xfffffe0008d1d0e0` → `0xfffffe0008d1d140` (142 → 142 instrs — refs: 'AppleGen3DART.cpp', '"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d', '/AppleGen3DART.cpp')
```diff
  0xfffffe0008d1d2c4: add sp, sp, #0x70
- 0xfffffe0008d1d2c8: retabsppc 0xfffffe0008d1d0e4
+ 0xfffffe0008d1d328: retabsppc 0xfffffe0008d1d144
```
##### `0xfffffe0008d1d334` → `0xfffffe0008d1d394` (35 → 35 instrs)
```diff
  0xfffffe0008d1d3b8: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d1d3bc: retabsppc 0xfffffe0008d1d338
+ 0xfffffe0008d1d41c: retabsppc 0xfffffe0008d1d398
```
##### `0xfffffe0008d1d3c0` → `0xfffffe0008d1d420` (23 → 23 instrs)
```diff
  0xfffffe0008d1d410: ldp x22, x21, [sp], #0x30
- 0xfffffe0008d1d414: autibsppc 0xfffffe0008d1d3c4
+ 0xfffffe0008d1d474: autibsppc 0xfffffe0008d1d424
```
##### `0xfffffe0008d1d41c` → `0xfffffe0008d1d47c` (123 → 123 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008d1d5dc: add sp, sp, #0x50
- 0xfffffe0008d1d5e0: retabsppc 0xfffffe0008d1d420
+ 0xfffffe0008d1d640: retabsppc 0xfffffe0008d1d480
```
##### `0xfffffe0008d1d608` → `0xfffffe0008d1d668` (43 → 43 instrs)
```diff
  0xfffffe0008d1d6ac: ldp x24, x23, [sp], #0x40
- 0xfffffe0008d1d6b0: retabsppc 0xfffffe0008d1d60c
+ 0xfffffe0008d1d710: retabsppc 0xfffffe0008d1d66c
```
##### `0xfffffe0008d1d6b4` → `0xfffffe0008d1d714` (26 → 26 instrs)
```diff
  0xfffffe0008d1d708: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d1d70c: autibsppc 0xfffffe0008d1d6b8
+ 0xfffffe0008d1d76c: autibsppc 0xfffffe0008d1d718
```
##### `0xfffffe0008d1d71c` → `0xfffffe0008d1d77c` (143 → 143 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0008d1d8d4: add sp, sp, #0x90
- 0xfffffe0008d1d8d8: retabsppc 0xfffffe0008d1d720
+ 0xfffffe0008d1d938: retabsppc 0xfffffe0008d1d780
```
##### `0xfffffe0008d1d9b8` → `0xfffffe0008d1da18` (176 → 176 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0008d1dbd0: add sp, sp, #0xa0
- 0xfffffe0008d1dbd4: retabsppc 0xfffffe0008d1d9bc
+ 0xfffffe0008d1dc34: retabsppc 0xfffffe0008d1da1c
```
##### `0xfffffe0008d1dc78` → `0xfffffe0008d1dcd8` (190 → 190 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleGen3DART.cpp')
```diff
  0xfffffe0008d1de70: add sp, sp, #0xd0
- 0xfffffe0008d1de74: retabsppc 0xfffffe0008d1dc7c
+ 0xfffffe0008d1ded4: retabsppc 0xfffffe0008d1dcdc
```
##### `0xfffffe0008d1df70` → `0xfffffe0008d1dfd0` (109 → 109 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0008d1e0ac: add sp, sp, #0x60
- 0xfffffe0008d1e0b0: retabsppc 0xfffffe0008d1df74
+ 0xfffffe0008d1e110: retabsppc 0xfffffe0008d1dfd4
```
</details>

## `com.apple.driver.AudioSharedDARTMapperProxy` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe0007dbbea0` → `0xfffffe0007dbbf90`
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
| `0xfffffe000a9c9af0` | `0xfffffe000a9c9fa0` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a9c9b44` | `0xfffffe000a9c9ff4` | `15 → 15` | `1` | — |
| `0xfffffe000a9c9b80` | `0xfffffe000a9ca030` | `15 → 15` | `1` | — |
| `0xfffffe000a9c9bbc` | `0xfffffe000a9ca06c` | `38 → 38` | `1` | — |
| `0xfffffe000a9c9c54` | `0xfffffe000a9ca104` | `38 → 38` | `1` | — |
| `0xfffffe000a9c9cec` | `0xfffffe000a9ca19c` | `15 → 15` | `1` | — |
| `0xfffffe000a9c9d50` | `0xfffffe000a9ca200` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a9c9d9c` | `0xfffffe000a9ca24c` | `28 → 28` | `1` | — |
| `0xfffffe000a9c9e20` | `0xfffffe000a9ca2d0` | `24 → 24` | `1` | — |
| `0xfffffe000a9c9e80` | `0xfffffe000a9ca330` | `24 → 24` | `1` | — |
| `0xfffffe000a9c9ee0` | `0xfffffe000a9ca390` | `156 → 156` | `1` | — |
| `0xfffffe000a9ca150` | `0xfffffe000a9ca600` | `56 → 56` | `1` | — |
| `0xfffffe000a9ca230` | `0xfffffe000a9ca6e0` | `106 → 106` | `1` | — |
| `0xfffffe000a9ca3d8` | `0xfffffe000a9ca888` | `21 → 21` | `1` | — |
| `0xfffffe000a9ca450` | `0xfffffe000a9ca900` | `21 → 21` | `1` | — |
| `0xfffffe000a9ca4a4` | `0xfffffe000a9ca954` | `18 → 18` | `1` | — |
| `0xfffffe000a9ca4ec` | `0xfffffe000a9ca99c` | `15 → 15` | `1` | — |
| `0xfffffe000a9ca530` | `0xfffffe000a9ca9e0` | `21 → 21` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a9ca594` | `0xfffffe000a9caa44` | `7 → 7` | `1` | `/Library/Caches/com.apple.xbs/2EA5A346-17C9-47F9-B75D-F9CBAF3409…`, `/Library/Caches/com.apple.xbs/3C673598-3FEA-4BC4-8B07-1A4970AAF8…` |
| `0xfffffe000a9ca5e0` | `0xfffffe000a9caa90` | `51 → 51` | `1` | — |
| `0xfffffe000a9ca6ac` | `0xfffffe000a9cab5c` | `65 → 65` | `1` | — |
| `0xfffffe000a9cab9c` | `0xfffffe000a9cb04c` | `230 → 230` | `1` | — |
| `0xfffffe000a9cb290` | `0xfffffe000a9cb740` | `210 → 210` | `1` | — |
| `0xfffffe000a9cb5d8` | `0xfffffe000a9cba88` | `210 → 210` | `1` | — |
| `0xfffffe000a9cb920` | `0xfffffe000a9cbdd0` | `22 → 22` | `1` | — |
| `0xfffffe000a9cb978` | `0xfffffe000a9cbe28` | `29 → 29` | `1` | — |
| `0xfffffe000a9cba08` | `0xfffffe000a9cbeb8` | `11 → 11` | `1` | — |
| `0xfffffe000a9cba34` | `0xfffffe000a9cbee4` | `47 → 47` | `1` | — |
| `0xfffffe000a9cbaf0` | `0xfffffe000a9cbfa0` | `401 → 401` | `1` | — |
| `0xfffffe000a9cc134` | `0xfffffe000a9cc5e4` | `174 → 174` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9cc3ec` | `0xfffffe000a9cc89c` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9cc67c` | `0xfffffe000a9ccb2c` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9cc918` | `0xfffffe000a9ccdc8` | `139 → 139` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9ccb44` | `0xfffffe000a9ccff4` | `152 → 152` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a9cceb0` | `0xfffffe000a9cd360` | `144 → 144` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9cd0f0` | `0xfffffe000a9cd5a0` | `163 → 163` | `1` | — |
| `0xfffffe000a9cd388` | `0xfffffe000a9cd838` | `95 → 95` | `1` | — |
| `0xfffffe000a9cd504` | `0xfffffe000a9cd9b4` | `115 → 115` | `1` | — |
| `0xfffffe000a9cd6dc` | `0xfffffe000a9cdb8c` | `93 → 93` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9cd850` | `0xfffffe000a9cdd00` | `102 → 102` | `1` | — |
| `0xfffffe000a9cd9e8` | `0xfffffe000a9cde98` | `57 → 57` | `1` | — |
| `0xfffffe000a9cdacc` | `0xfffffe000a9cdf7c` | `279 → 279` | `1` | — |
| `0xfffffe000a9cdf28` | `0xfffffe000a9ce3d8` | `136 → 136` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9ce148` | `0xfffffe000a9ce5f8` | `151 → 151` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a9ce3b0` | `0xfffffe000a9ce860` | `133 → 133` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9ce5c4` | `0xfffffe000a9cea74` | `150 → 150` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a9ce828` | `0xfffffe000a9cecd8` | `64 → 64` | `1` | — |
| `0xfffffe000a9ce928` | `0xfffffe000a9cedd8` | `89 → 89` | `1` | — |
| `0xfffffe000a9cea8c` | `0xfffffe000a9cef3c` | `102 → 102` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9cec24` | `0xfffffe000a9cf0d4` | `101 → 101` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a9ceea4` | `0xfffffe000a9cf354` | `26 → 26` | `1` | `started` |
| `0xfffffe000a9cef0c` | `0xfffffe000a9cf3bc` | `24 → 24` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a9cef6c` | `0xfffffe000a9cf41c` | `25 → 25` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a9cefd0` | `0xfffffe000a9cf480` | `26 → 26` | `1` | `!((mExclaveCommsEndpoint) == nullptr)` |
| `0xfffffe000a9cf038` | `0xfffffe000a9cf4e8` | `26 → 26` | `1` | `!((mWorkLoop) == nullptr)` |
| `0xfffffe000a9cf0a0` | `0xfffffe000a9cf550` | `26 → 26` | `1` | `!((provider) == nullptr)` |
| `0xfffffe000a9cf108` | `0xfffffe000a9cf5b8` | `26 → 26` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a9cf170` | `0xfffffe000a9cf620` | `26 → 26` | `1` | `ret = ret == 0 ` |

<details>
<summary><i>View normalized instruction diffs (top 40 of 58)</i></summary>

##### `0xfffffe000a9c9af0` → `0xfffffe000a9c9fa0` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a9c9b34: ldp x29, x30, [sp], #0x10
- 0xfffffe000a9c9b38: retabsppc 0xfffffe000a9c9af4
+ 0xfffffe000a9c9fe8: retabsppc 0xfffffe000a9c9fa4
```
##### `0xfffffe000a9c9b44` → `0xfffffe000a9c9ff4` (15 → 15 instrs)
```diff
  0xfffffe000a9c9b78: ldp x29, x30, [sp], #0x10
- 0xfffffe000a9c9b7c: retabsppc 0xfffffe000a9c9b48
+ 0xfffffe000a9ca02c: retabsppc 0xfffffe000a9c9ff8
```
##### `0xfffffe000a9c9b80` → `0xfffffe000a9ca030` (15 → 15 instrs)
```diff
  0xfffffe000a9c9bb4: ldp x29, x30, [sp], #0x10
- 0xfffffe000a9c9bb8: retabsppc 0xfffffe000a9c9b84
+ 0xfffffe000a9ca068: retabsppc 0xfffffe000a9ca034
```
##### `0xfffffe000a9c9bbc` → `0xfffffe000a9ca06c` (38 → 38 instrs)
```diff
  0xfffffe000a9c9c48: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9c9c4c: autibsppc 0xfffffe000a9c9bc0
+ 0xfffffe000a9ca0fc: autibsppc 0xfffffe000a9ca070
```
##### `0xfffffe000a9c9c54` → `0xfffffe000a9ca104` (38 → 38 instrs)
```diff
  0xfffffe000a9c9ce0: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9c9ce4: autibsppc 0xfffffe000a9c9c58
+ 0xfffffe000a9ca194: autibsppc 0xfffffe000a9ca108
```
##### `0xfffffe000a9c9cec` → `0xfffffe000a9ca19c` (15 → 15 instrs)
```diff
  0xfffffe000a9c9d1c: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9c9d20: autibsppc 0xfffffe000a9c9cf0
+ 0xfffffe000a9ca1d0: autibsppc 0xfffffe000a9ca1a0
```
##### `0xfffffe000a9c9d50` → `0xfffffe000a9ca200` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a9c9d94: ldp x29, x30, [sp], #0x10
- 0xfffffe000a9c9d98: retabsppc 0xfffffe000a9c9d54
+ 0xfffffe000a9ca248: retabsppc 0xfffffe000a9ca204
```
##### `0xfffffe000a9c9d9c` → `0xfffffe000a9ca24c` (28 → 28 instrs)
```diff
  0xfffffe000a9c9e04: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9c9e08: retabsppc 0xfffffe000a9c9da0
+ 0xfffffe000a9ca2b8: retabsppc 0xfffffe000a9ca250
```
##### `0xfffffe000a9c9e20` → `0xfffffe000a9ca2d0` (24 → 24 instrs)
```diff
  0xfffffe000a9c9e78: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9c9e7c: retabsppc 0xfffffe000a9c9e24
+ 0xfffffe000a9ca32c: retabsppc 0xfffffe000a9ca2d4
```
##### `0xfffffe000a9c9e80` → `0xfffffe000a9ca330` (24 → 24 instrs)
```diff
  0xfffffe000a9c9ed8: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9c9edc: retabsppc 0xfffffe000a9c9e84
+ 0xfffffe000a9ca38c: retabsppc 0xfffffe000a9ca334
```
##### `0xfffffe000a9c9ee0` → `0xfffffe000a9ca390` (156 → 156 instrs)
```diff
  0xfffffe000a9ca148: add sp, sp, #0x40
- 0xfffffe000a9ca14c: retabsppc 0xfffffe000a9c9ee4
+ 0xfffffe000a9ca5fc: retabsppc 0xfffffe000a9ca394
```
##### `0xfffffe000a9ca150` → `0xfffffe000a9ca600` (56 → 56 instrs)
```diff
  0xfffffe000a9ca228: add sp, sp, #0xa0
- 0xfffffe000a9ca22c: retabsppc 0xfffffe000a9ca154
+ 0xfffffe000a9ca6dc: retabsppc 0xfffffe000a9ca604
```
##### `0xfffffe000a9ca230` → `0xfffffe000a9ca6e0` (106 → 106 instrs)
```diff
  0xfffffe000a9ca3a8: add sp, sp, #0x70
- 0xfffffe000a9ca3ac: retabsppc 0xfffffe000a9ca234
+ 0xfffffe000a9ca85c: retabsppc 0xfffffe000a9ca6e4
```
##### `0xfffffe000a9ca3d8` → `0xfffffe000a9ca888` (21 → 21 instrs)
```diff
  0xfffffe000a9ca424: add sp, sp, #0x30
- 0xfffffe000a9ca428: retabsppc 0xfffffe000a9ca3dc
+ 0xfffffe000a9ca8d8: retabsppc 0xfffffe000a9ca88c
```
##### `0xfffffe000a9ca450` → `0xfffffe000a9ca900` (21 → 21 instrs)
```diff
  0xfffffe000a9ca49c: add sp, sp, #0x30
- 0xfffffe000a9ca4a0: retabsppc 0xfffffe000a9ca454
+ 0xfffffe000a9ca950: retabsppc 0xfffffe000a9ca904
```
##### `0xfffffe000a9ca4a4` → `0xfffffe000a9ca954` (18 → 18 instrs)
```diff
  0xfffffe000a9ca4e0: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9ca4e4: autibsppc 0xfffffe000a9ca4a8
+ 0xfffffe000a9ca994: autibsppc 0xfffffe000a9ca958
```
##### `0xfffffe000a9ca4ec` → `0xfffffe000a9ca99c` (15 → 15 instrs)
```diff
  0xfffffe000a9ca51c: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9ca520: autibsppc 0xfffffe000a9ca4f0
+ 0xfffffe000a9ca9d0: autibsppc 0xfffffe000a9ca9a0
```
##### `0xfffffe000a9ca530` → `0xfffffe000a9ca9e0` (21 → 21 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a9ca57c: ldp x29, x30, [sp], #0x10
- 0xfffffe000a9ca580: retabsppc 0xfffffe000a9ca534
+ 0xfffffe000a9caa30: retabsppc 0xfffffe000a9ca9e4
```
##### `0xfffffe000a9ca594` → `0xfffffe000a9caa44` (7 → 7 instrs — refs: '/Library/Caches/com.apple.xbs/2EA5A346-17C9-47F9-B75D-F9CBAF', '/Library/Caches/com.apple.xbs/3C673598-3FEA-4BC4-8B07-1A4970')
```diff
  0xfffffe000a9ca598: adrp x8, 0xfffffe0007dbc000
- 0xfffffe000a9ca59c: add x8, x8, #0x59a
+ 0xfffffe000a9caa4c: add x8, x8, #0x68a
```
##### `0xfffffe000a9ca5e0` → `0xfffffe000a9caa90` (51 → 51 instrs)
```diff
  0xfffffe000a9ca6a0: add sp, sp, #0xf0
- 0xfffffe000a9ca6a4: retabsppc 0xfffffe000a9ca5e4
+ 0xfffffe000a9cab54: retabsppc 0xfffffe000a9caa94
```
##### `0xfffffe000a9ca6ac` → `0xfffffe000a9cab5c` (65 → 65 instrs)
```diff
  0xfffffe000a9ca7a4: add sp, sp, #0x110
- 0xfffffe000a9ca7a8: retabsppc 0xfffffe000a9ca6b0
+ 0xfffffe000a9cac58: retabsppc 0xfffffe000a9cab60
```
##### `0xfffffe000a9cab9c` → `0xfffffe000a9cb04c` (230 → 230 instrs)
```diff
  0xfffffe000a9caf24: add sp, sp, #0x150
- 0xfffffe000a9caf28: retabsppc 0xfffffe000a9caba0
+ 0xfffffe000a9cb3d8: retabsppc 0xfffffe000a9cb050
```
##### `0xfffffe000a9cb290` → `0xfffffe000a9cb740` (210 → 210 instrs)
```diff
  0xfffffe000a9cb5c8: add sp, sp, #0x130
- 0xfffffe000a9cb5cc: retabsppc 0xfffffe000a9cb294
+ 0xfffffe000a9cba7c: retabsppc 0xfffffe000a9cb744
```
##### `0xfffffe000a9cb5d8` → `0xfffffe000a9cba88` (210 → 210 instrs)
```diff
  0xfffffe000a9cb910: add sp, sp, #0x130
- 0xfffffe000a9cb914: retabsppc 0xfffffe000a9cb5dc
+ 0xfffffe000a9cbdc4: retabsppc 0xfffffe000a9cba8c
```
##### `0xfffffe000a9cb920` → `0xfffffe000a9cbdd0` (22 → 22 instrs)
```diff
  0xfffffe000a9cb970: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9cb974: retabsppc 0xfffffe000a9cb924
+ 0xfffffe000a9cbe24: retabsppc 0xfffffe000a9cbdd4
```
##### `0xfffffe000a9cb978` → `0xfffffe000a9cbe28` (29 → 29 instrs)
```diff
  0xfffffe000a9cb9e4: ldp x22, x21, [sp], #0x30
- 0xfffffe000a9cb9e8: retabsppc 0xfffffe000a9cb97c
+ 0xfffffe000a9cbe98: retabsppc 0xfffffe000a9cbe2c
```
##### `0xfffffe000a9cba08` → `0xfffffe000a9cbeb8` (11 → 11 instrs)
```diff
  0xfffffe000a9cba2c: add sp, sp, #0x20
- 0xfffffe000a9cba30: retabsppc 0xfffffe000a9cba0c
+ 0xfffffe000a9cbee0: retabsppc 0xfffffe000a9cbebc
```
##### `0xfffffe000a9cba34` → `0xfffffe000a9cbee4` (47 → 47 instrs)
```diff
  0xfffffe000a9cbae8: add sp, sp, #0x60
- 0xfffffe000a9cbaec: retabsppc 0xfffffe000a9cba38
+ 0xfffffe000a9cbf9c: retabsppc 0xfffffe000a9cbee8
```
##### `0xfffffe000a9cbaf0` → `0xfffffe000a9cbfa0` (401 → 401 instrs)
```diff
  0xfffffe000a9cc100: add sp, sp, #0xf0
- 0xfffffe000a9cc104: retabsppc 0xfffffe000a9cbaf4
+ 0xfffffe000a9cc5b4: retabsppc 0xfffffe000a9cbfa4
```
##### `0xfffffe000a9cc134` → `0xfffffe000a9cc5e4` (174 → 174 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a9cc3c0: add sp, sp, #0x60
- 0xfffffe000a9cc3c4: retabsppc 0xfffffe000a9cc138
+ 0xfffffe000a9cc874: retabsppc 0xfffffe000a9cc5e8
```
##### `0xfffffe000a9cc3ec` → `0xfffffe000a9cc89c` (164 → 164 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a9cc650: add sp, sp, #0x60
- 0xfffffe000a9cc654: retabsppc 0xfffffe000a9cc3f0
+ 0xfffffe000a9ccb04: retabsppc 0xfffffe000a9cc8a0
```
##### `0xfffffe000a9cc67c` → `0xfffffe000a9ccb2c` (164 → 164 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a9cc8e0: add sp, sp, #0x60
- 0xfffffe000a9cc8e4: retabsppc 0xfffffe000a9cc680
+ 0xfffffe000a9ccd94: retabsppc 0xfffffe000a9ccb30
```
##### `0xfffffe000a9cc918` → `0xfffffe000a9ccdc8` (139 → 139 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a9ccad8: add sp, sp, #0x120
- 0xfffffe000a9ccadc: retabsppc 0xfffffe000a9cc91c
+ 0xfffffe000a9ccf8c: retabsppc 0xfffffe000a9ccdcc
```
##### `0xfffffe000a9ccb44` → `0xfffffe000a9ccff4` (152 → 152 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffe000a9ccd60: add sp, sp, #0x130
- 0xfffffe000a9ccd64: retabsppc 0xfffffe000a9ccb48
+ 0xfffffe000a9cd214: retabsppc 0xfffffe000a9ccff8
```
##### `0xfffffe000a9cceb0` → `0xfffffe000a9cd360` (144 → 144 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a9cd0b4: add sp, sp, #0x120
- 0xfffffe000a9cd0b8: retabsppc 0xfffffe000a9cceb4
+ 0xfffffe000a9cd568: retabsppc 0xfffffe000a9cd364
```
##### `0xfffffe000a9cd0f0` → `0xfffffe000a9cd5a0` (163 → 163 instrs)
```diff
  0xfffffe000a9cd358: add sp, sp, #0x140
- 0xfffffe000a9cd35c: retabsppc 0xfffffe000a9cd0f4
+ 0xfffffe000a9cd80c: retabsppc 0xfffffe000a9cd5a4
```
##### `0xfffffe000a9cd388` → `0xfffffe000a9cd838` (95 → 95 instrs)
```diff
  0xfffffe000a9cd4f0: add sp, sp, #0xf0
- 0xfffffe000a9cd4f4: retabsppc 0xfffffe000a9cd38c
+ 0xfffffe000a9cd9a4: retabsppc 0xfffffe000a9cd83c
```
##### `0xfffffe000a9cd504` → `0xfffffe000a9cd9b4` (115 → 115 instrs)
```diff
  0xfffffe000a9cd6c4: add sp, sp, #0x160
- 0xfffffe000a9cd6c8: retabsppc 0xfffffe000a9cd508
+ 0xfffffe000a9cdb78: retabsppc 0xfffffe000a9cd9b8
```
##### `0xfffffe000a9cd6dc` → `0xfffffe000a9cdb8c` (93 → 93 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a9cd824: add sp, sp, #0x120
- 0xfffffe000a9cd828: retabsppc 0xfffffe000a9cd6e0
+ 0xfffffe000a9cdcd8: retabsppc 0xfffffe000a9cdb90
```
##### `0xfffffe000a9cd850` → `0xfffffe000a9cdd00` (102 → 102 instrs)
```diff
  0xfffffe000a9cd9d4: add sp, sp, #0x110
- 0xfffffe000a9cd9d8: retabsppc 0xfffffe000a9cd854
+ 0xfffffe000a9cde88: retabsppc 0xfffffe000a9cdd04
```
</details>

## `com.apple.driver.IODARTFamily` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe00079d76c0` → `0xfffffe00079d76c0`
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
| `0xfffffe000a0b7e70` | `0xfffffe000a0b8100` | `280 → 280` | `7` | — |
| `0xfffffe000a0c2b84` | `0xfffffe000a0c2e14` | `375 → 375` | `4` | `callPlatformFunction`, `IODARTMapper`, `(%s) %s::%s: passed object %p is not IODARTVMAllocator\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a0b8d10` | `0xfffffe000a0b8fa0` | `30 → 30` | `2` | — |
| `0xfffffe000a0bdd40` | `0xfffffe000a0bdfd0` | `95 → 95` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0be2f4` | `0xfffffe000a0be584` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0be378` | `0xfffffe000a0be608` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0be884` | `0xfffffe000a0beb14` | `78 → 78` | `2` | `_iomdCacheReclaimStop`, `IODARTMapper`, `(%s) %s::%s: result=%d,_reclaimScheduled=%d\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a0c0e40` | `0xfffffe000a0c10d0` | `112 → 112` | `2` | `_iovmFree`, `IODARTMapper`, `(%s) %s::%s: free request at 0x%08x has different number of clie…`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a0c7364` | `0xfffffe000a0c75f4` | `388 → 388` | `2` | `retrieveVMLimits`, `externalMethod`, `IODARTMapperClient`, `(%s) %s::%s: GetAllocations: no structure or descriptor\n` |
| `0xfffffe000a0b5cf0` | `0xfffffe000a0b5f80` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a0b5d44` | `0xfffffe000a0b5fd4` | `17 → 17` | `1` | `dead-mappings` |
| `0xfffffe000a0b5da0` | `0xfffffe000a0b6030` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a0b5e24` | `0xfffffe000a0b60b4` | `367 → 367` | `1` | `dart-options`, `smmu-options`, `manual-availability`, `relaxed-rw-protections`, +12 more |
| `0xfffffe000a0b63e0` | `0xfffffe000a0b6670` | `31 → 31` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0b645c` | `0xfffffe000a0b66ec` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0b65c0` | `0xfffffe000a0b6850` | `45 → 45` | `1` | — |
| `0xfffffe000a0b6674` | `0xfffffe000a0b6904` | `13 → 13` | `1` | — |
| `0xfffffe000a0b66c4` | `0xfffffe000a0b6954` | `39 → 39` | `1` | — |
| `0xfffffe000a0b6760` | `0xfffffe000a0b69f0` | `60 → 60` | `1` | — |
| `0xfffffe000a0b6850` | `0xfffffe000a0b6ae0` | `39 → 39` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0b691c` | `0xfffffe000a0b6bac` | `209 → 209` | `1` | `pt-region-%d`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0b6c60` | `0xfffffe000a0b6ef0` | `83 → 83` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0b6dac` | `0xfffffe000a0b703c` | `77 → 77` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a0b6ee0` | `0xfffffe000a0b7170` | `109 → 109` | `1` | `%s(%d): L%u(%d) page table @ %p:\n`, `  %016llx`, `%s L%u(%d): %04X:`, `%s\n` |
| `0xfffffe000a0b7094` | `0xfffffe000a0b7324` | `50 → 50` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a0b715c` | `0xfffffe000a0b73ec` | `648 → 648` | `1` | `real-time`, `l%u-tt-%u`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, +3 more |
| `0xfffffe000a0b7bc8` | `0xfffffe000a0b7e58` | `57 → 57` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a0b7cf8` | `0xfffffe000a0b7f88` | `43 → 43` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0b7dc8` | `0xfffffe000a0b8058` | `42 → 42` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0b82d0` | `0xfffffe000a0b8560` | `40 → 40` | `1` | — |
| `0xfffffe000a0b8388` | `0xfffffe000a0b8618` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0b84ec` | `0xfffffe000a0b877c` | `171 → 171` | `1` | `_errorHandlerUnregister`, `IODART`, `(%s) %s::%s: client_function=%p,%p clientObject=%p,%p clientOpti…`, `/IODART.cpp`, +1 more |
| `0xfffffe000a0b87d4` | `0xfffffe000a0b8a64` | `13 → 13` | `1` | — |
| `0xfffffe000a0b8808` | `0xfffffe000a0b8a98` | `19 → 19` | `1` | — |
| `0xfffffe000a0b88dc` | `0xfffffe000a0b8b6c` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a0b8930` | `0xfffffe000a0b8bc0` | `14 → 14` | `1` | — |
| `0xfffffe000a0b8968` | `0xfffffe000a0b8bf8` | `14 → 14` | `1` | — |
| `0xfffffe000a0b89b0` | `0xfffffe000a0b8c40` | `15 → 15` | `1` | — |
| `0xfffffe000a0b8a14` | `0xfffffe000a0b8ca4` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a0b8a60` | `0xfffffe000a0b8cf0` | `27 → 27` | `1` | — |
| `0xfffffe000a0b8ae0` | `0xfffffe000a0b8d70` | `23 → 23` | `1` | — |
| `0xfffffe000a0b8b3c` | `0xfffffe000a0b8dcc` | `23 → 23` | `1` | — |
| `0xfffffe000a0b8b98` | `0xfffffe000a0b8e28` | `27 → 27` | `1` | — |
| `0xfffffe000a0b8c04` | `0xfffffe000a0b8e94` | `45 → 45` | `1` | — |
| `0xfffffe000a0b8cb8` | `0xfffffe000a0b8f48` | `22 → 22` | `1` | — |
| `0xfffffe000a0b8e58` | `0xfffffe000a0b90e8` | `38 → 38` | `1` | `IODART`, `IODARTMapperNub` |
| `0xfffffe000a0b8ef0` | `0xfffffe000a0b9180` | `12 → 12` | `1` | — |
| `0xfffffe000a0b8f3c` | `0xfffffe000a0b91cc` | `19 → 19` | `1` | `IODARTClient` |
| `0xfffffe000a0b8f90` | `0xfffffe000a0b9220` | `14 → 14` | `1` | — |
| `0xfffffe000a0b8fc8` | `0xfffffe000a0b9258` | `14 → 14` | `1` | — |
| `0xfffffe000a0b9010` | `0xfffffe000a0b92a0` | `15 → 15` | `1` | — |
| `0xfffffe000a0b9074` | `0xfffffe000a0b9304` | `19 → 19` | `1` | `IODARTClient` |
| `0xfffffe000a0b90c0` | `0xfffffe000a0b9350` | `27 → 27` | `1` | — |
| `0xfffffe000a0b9140` | `0xfffffe000a0b93d0` | `23 → 23` | `1` | — |
| `0xfffffe000a0b919c` | `0xfffffe000a0b942c` | `23 → 23` | `1` | — |
| `0xfffffe000a0b9200` | `0xfffffe000a0b9490` | `33 → 33` | `1` | — |
| `0xfffffe000a0b9284` | `0xfffffe000a0b9514` | `77 → 77` | `1` | `destroyMapper` |
| `0xfffffe000a0b93b8` | `0xfffffe000a0b9648` | `32 → 32` | `1` | — |
| `0xfffffe000a0b9438` | `0xfffffe000a0b96c8` | `96 → 96` | `1` | `_mapClientBuffer`, `IODARTClient`, `(%s) %s::%s: descriptor map failed\n`, `/IODARTClient.cpp`, +1 more |
| `0xfffffe000a0b95b8` | `0xfffffe000a0b9848` | `62 → 62` | `1` | — |
| … | … | … | … | _154 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 214)</i></summary>

##### `0xfffffe000a0b7e70` → `0xfffffe000a0b8100` (280 → 280 instrs)
```diff
  0xfffffe000a0b7f1c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a0b7f20: autibsppc 0xfffffe000a0b7e74
+ 0xfffffe000a0b81b0: autibsppc 0xfffffe000a0b8104
  0xfffffe000a0b7f68: ldp x26, x25, [sp], #0x50
- 0xfffffe000a0b7f6c: autibsppc 0xfffffe000a0b7e74
+ 0xfffffe000a0b81fc: autibsppc 0xfffffe000a0b8104
  0xfffffe000a0b7fa0: ldp x26, x25, [sp], #0x50
- 0xfffffe000a0b7fa4: retabsppc 0xfffffe000a0b7e74
+ 0xfffffe000a0b8234: retabsppc 0xfffffe000a0b8104
  0xfffffe000a0b808c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a0b8090: autibsppc 0xfffffe000a0b7e74
+ 0xfffffe000a0b8320: autibsppc 0xfffffe000a0b8104
  0xfffffe000a0b8160: ldp x26, x25, [sp], #0x50
- 0xfffffe000a0b8164: autibsppc 0xfffffe000a0b7e74
+ 0xfffffe000a0b83f4: autibsppc 0xfffffe000a0b8104
  0xfffffe000a0b8208: ldp x26, x25, [sp], #0x50
- 0xfffffe000a0b820c: autibsppc 0xfffffe000a0b7e74
+ 0xfffffe000a0b849c: autibsppc 0xfffffe000a0b8104
  0xfffffe000a0b82bc: ldp x26, x25, [sp], #0x50
- 0xfffffe000a0b82c0: autibsppc 0xfffffe000a0b7e74
+ 0xfffffe000a0b8550: autibsppc 0xfffffe000a0b8104
```
##### `0xfffffe000a0c2b84` → `0xfffffe000a0c2e14` (375 → 375 instrs — refs: 'callPlatformFunction', 'IODARTMapper', '(%s) %s::%s: passed object %p is not IODARTVMAllocator\n')
```diff
  0xfffffe000a0c2de8: add sp, sp, #0x90
- 0xfffffe000a0c2dec: autibsppc 0xfffffe000a0c2b88
+ 0xfffffe000a0c307c: autibsppc 0xfffffe000a0c2e18
  0xfffffe000a0c2e80: add sp, sp, #0x90
- 0xfffffe000a0c2e84: autibsppc 0xfffffe000a0c2b88
+ 0xfffffe000a0c3114: autibsppc 0xfffffe000a0c2e18
  0xfffffe000a0c2f8c: add sp, sp, #0x90
- 0xfffffe000a0c2f90: retabsppc 0xfffffe000a0c2b88
+ 0xfffffe000a0c3220: retabsppc 0xfffffe000a0c2e18
  0xfffffe000a0c2fd0: add sp, sp, #0x90
- 0xfffffe000a0c2fd4: autibsppc 0xfffffe000a0c2b88
+ 0xfffffe000a0c3264: autibsppc 0xfffffe000a0c2e18
```
##### `0xfffffe000a0b8d10` → `0xfffffe000a0b8fa0` (30 → 30 instrs)
```diff
  0xfffffe000a0b8d48: ldp x22, x21, [sp], #0x30
- 0xfffffe000a0b8d4c: retabsppc 0xfffffe000a0b8d14
+ 0xfffffe000a0b8fdc: retabsppc 0xfffffe000a0b8fa4
  0xfffffe000a0b8d74: ldp x22, x21, [sp], #0x30
- 0xfffffe000a0b8d78: autibsppc 0xfffffe000a0b8d14
+ 0xfffffe000a0b9008: autibsppc 0xfffffe000a0b8fa4
```
##### `0xfffffe000a0bdd40` → `0xfffffe000a0bdfd0` (95 → 95 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0bdd8c: add sp, sp, #0x40
- 0xfffffe000a0bdd90: retabsppc 0xfffffe000a0bdd44
+ 0xfffffe000a0be020: retabsppc 0xfffffe000a0bdfd4
  0xfffffe000a0bde58: add sp, sp, #0x40
- 0xfffffe000a0bde5c: autibsppc 0xfffffe000a0bdd44
+ 0xfffffe000a0be0ec: autibsppc 0xfffffe000a0bdfd4
```
##### `0xfffffe000a0be2f4` → `0xfffffe000a0be584` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0be338: add sp, sp, #0x40
- 0xfffffe000a0be33c: autibsppc 0xfffffe000a0be2f8
+ 0xfffffe000a0be5cc: autibsppc 0xfffffe000a0be588
  0xfffffe000a0be34c: add sp, sp, #0x40
- 0xfffffe000a0be350: retabsppc 0xfffffe000a0be2f8
+ 0xfffffe000a0be5e0: retabsppc 0xfffffe000a0be588
```
##### `0xfffffe000a0be378` → `0xfffffe000a0be608` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0be3bc: add sp, sp, #0x40
- 0xfffffe000a0be3c0: autibsppc 0xfffffe000a0be37c
+ 0xfffffe000a0be650: autibsppc 0xfffffe000a0be60c
  0xfffffe000a0be3d0: add sp, sp, #0x40
- 0xfffffe000a0be3d4: retabsppc 0xfffffe000a0be37c
+ 0xfffffe000a0be664: retabsppc 0xfffffe000a0be60c
```
##### `0xfffffe000a0be884` → `0xfffffe000a0beb14` (78 → 78 instrs — refs: '_iomdCacheReclaimStop', 'IODARTMapper', '(%s) %s::%s: result=%d,_reclaimScheduled=%d\n')
```diff
  0xfffffe000a0be94c: add sp, sp, #0x50
- 0xfffffe000a0be950: retabsppc 0xfffffe000a0be888
+ 0xfffffe000a0bebe0: retabsppc 0xfffffe000a0beb18
  0xfffffe000a0be98c: add sp, sp, #0x50
- 0xfffffe000a0be990: autibsppc 0xfffffe000a0be888
+ 0xfffffe000a0bec20: autibsppc 0xfffffe000a0beb18
```
##### `0xfffffe000a0c0e40` → `0xfffffe000a0c10d0` (112 → 112 instrs — refs: '_iovmFree', 'IODARTMapper', '(%s) %s::%s: free request at 0x%08x has different number of ')
```diff
  0xfffffe000a0c0f18: add sp, sp, #0xa0
- 0xfffffe000a0c0f1c: autibsppc 0xfffffe000a0c0e44
+ 0xfffffe000a0c11ac: autibsppc 0xfffffe000a0c10d4
  0xfffffe000a0c0fd4: add sp, sp, #0xa0
- 0xfffffe000a0c0fd8: retabsppc 0xfffffe000a0c0e44
+ 0xfffffe000a0c1268: retabsppc 0xfffffe000a0c10d4
```
##### `0xfffffe000a0c7364` → `0xfffffe000a0c75f4` (388 → 388 instrs — refs: 'retrieveVMLimits', 'externalMethod', 'IODARTMapperClient')
```diff
  0xfffffe000a0c7780: add sp, sp, #0xa0
- 0xfffffe000a0c7784: autibsppc 0xfffffe000a0c7368
+ 0xfffffe000a0c7a14: autibsppc 0xfffffe000a0c75f8
  0xfffffe000a0c77cc: add sp, sp, #0xa0
- 0xfffffe000a0c77d0: retabsppc 0xfffffe000a0c7368
+ 0xfffffe000a0c7a60: retabsppc 0xfffffe000a0c75f8
```
##### `0xfffffe000a0b5cf0` → `0xfffffe000a0b5f80` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a0b5d34: ldp x29, x30, [sp], #0x10
- 0xfffffe000a0b5d38: retabsppc 0xfffffe000a0b5cf4
+ 0xfffffe000a0b5fc8: retabsppc 0xfffffe000a0b5f84
```
##### `0xfffffe000a0b5d44` → `0xfffffe000a0b5fd4` (17 → 17 instrs — refs: 'dead-mappings')
```diff
  0xfffffe000a0b5d80: ldp x29, x30, [sp], #0x10
- 0xfffffe000a0b5d84: retabsppc 0xfffffe000a0b5d48
+ 0xfffffe000a0b6014: retabsppc 0xfffffe000a0b5fd8
```
##### `0xfffffe000a0b5da0` → `0xfffffe000a0b6030` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a0b5de4: ldp x29, x30, [sp], #0x10
- 0xfffffe000a0b5de8: retabsppc 0xfffffe000a0b5da4
+ 0xfffffe000a0b6078: retabsppc 0xfffffe000a0b6034
```
##### `0xfffffe000a0b5e24` → `0xfffffe000a0b60b4` (367 → 367 instrs — refs: 'dart-options', 'smmu-options', 'manual-availability')
```diff
  0xfffffe000a0b6334: add sp, sp, #0x60
- 0xfffffe000a0b6338: retabsppc 0xfffffe000a0b5e28
+ 0xfffffe000a0b65c8: retabsppc 0xfffffe000a0b60b8
```
##### `0xfffffe000a0b63e0` → `0xfffffe000a0b6670` (31 → 31 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0b6424: add sp, sp, #0x30
- 0xfffffe000a0b6428: retabsppc 0xfffffe000a0b63e4
+ 0xfffffe000a0b66b8: retabsppc 0xfffffe000a0b6674
```
##### `0xfffffe000a0b645c` → `0xfffffe000a0b66ec` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0b6588: add sp, sp, #0x50
- 0xfffffe000a0b658c: autibsppc 0xfffffe000a0b6460
+ 0xfffffe000a0b681c: autibsppc 0xfffffe000a0b66f0
```
##### `0xfffffe000a0b65c0` → `0xfffffe000a0b6850` (45 → 45 instrs)
```diff
  0xfffffe000a0b666c: ldp x22, x21, [sp], #0x30
- 0xfffffe000a0b6670: retabsppc 0xfffffe000a0b65c4
+ 0xfffffe000a0b6900: retabsppc 0xfffffe000a0b6854
```
##### `0xfffffe000a0b6674` → `0xfffffe000a0b6904` (13 → 13 instrs)
```diff
  0xfffffe000a0b66a0: ldp x20, x19, [sp], #0x20
- 0xfffffe000a0b66a4: retabsppc 0xfffffe000a0b6678
+ 0xfffffe000a0b6934: retabsppc 0xfffffe000a0b6908
```
##### `0xfffffe000a0b66c4` → `0xfffffe000a0b6954` (39 → 39 instrs)
```diff
  0xfffffe000a0b6754: ldp x22, x21, [sp], #0x30
- 0xfffffe000a0b6758: autibsppc 0xfffffe000a0b66c4
+ 0xfffffe000a0b69e8: autibsppc 0xfffffe000a0b6954
```
##### `0xfffffe000a0b6760` → `0xfffffe000a0b69f0` (60 → 60 instrs)
```diff
  0xfffffe000a0b6848: ldp x22, x21, [sp], #0x30
- 0xfffffe000a0b684c: retabsppc 0xfffffe000a0b6764
+ 0xfffffe000a0b6adc: retabsppc 0xfffffe000a0b69f4
```
##### `0xfffffe000a0b6850` → `0xfffffe000a0b6ae0` (39 → 39 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0b68c0: add sp, sp, #0x40
- 0xfffffe000a0b68c4: retabsppc 0xfffffe000a0b6854
+ 0xfffffe000a0b6b54: retabsppc 0xfffffe000a0b6ae4
```
##### `0xfffffe000a0b691c` → `0xfffffe000a0b6bac` (209 → 209 instrs — refs: 'pt-region-%d', '/IODART.cpp', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a0b6bc4: add sp, sp, #0x110
- 0xfffffe000a0b6bc8: retabsppc 0xfffffe000a0b6920
+ 0xfffffe000a0b6e58: retabsppc 0xfffffe000a0b6bb0
```
##### `0xfffffe000a0b6c60` → `0xfffffe000a0b6ef0` (83 → 83 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0b6d74: add sp, sp, #0x30
- 0xfffffe000a0b6d78: retabsppc 0xfffffe000a0b6c64
+ 0xfffffe000a0b7008: retabsppc 0xfffffe000a0b6ef4
```
##### `0xfffffe000a0b6dac` → `0xfffffe000a0b703c` (77 → 77 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a0b6e84: add sp, sp, #0x70
- 0xfffffe000a0b6e88: retabsppc 0xfffffe000a0b6db0
+ 0xfffffe000a0b7118: retabsppc 0xfffffe000a0b7040
```
##### `0xfffffe000a0b6ee0` → `0xfffffe000a0b7170` (109 → 109 instrs — refs: '%s(%d): L%u(%d) page table @ %p:\n', '  %016llx', '%s L%u(%d): %04X:')
```diff
  0xfffffe000a0b6fa8: add sp, sp, #0x1a0
- 0xfffffe000a0b6fac: retabsppc 0xfffffe000a0b6ee4
+ 0xfffffe000a0b723c: retabsppc 0xfffffe000a0b7174
```
##### `0xfffffe000a0b7094` → `0xfffffe000a0b7324` (50 → 50 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a0b710c: add sp, sp, #0x30
- 0xfffffe000a0b7110: retabsppc 0xfffffe000a0b7098
+ 0xfffffe000a0b73a0: retabsppc 0xfffffe000a0b7328
```
##### `0xfffffe000a0b715c` → `0xfffffe000a0b73ec` (648 → 648 instrs — refs: 'real-time', 'l%u-tt-%u', '/IODART.cpp')
```diff
  0xfffffe000a0b7ab0: add sp, sp, #0x130
- 0xfffffe000a0b7ab4: retabsppc 0xfffffe000a0b7160
+ 0xfffffe000a0b7d44: retabsppc 0xfffffe000a0b73f0
```
##### `0xfffffe000a0b7bc8` → `0xfffffe000a0b7e58` (57 → 57 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a0b7c5c: add sp, sp, #0x30
- 0xfffffe000a0b7c60: retabsppc 0xfffffe000a0b7bcc
+ 0xfffffe000a0b7ef0: retabsppc 0xfffffe000a0b7e5c
```
##### `0xfffffe000a0b7cf8` → `0xfffffe000a0b7f88` (43 → 43 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0b7d78: add sp, sp, #0x40
- 0xfffffe000a0b7d7c: retabsppc 0xfffffe000a0b7cfc
+ 0xfffffe000a0b800c: retabsppc 0xfffffe000a0b7f8c
```
##### `0xfffffe000a0b7dc8` → `0xfffffe000a0b8058` (42 → 42 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0b7e38: add sp, sp, #0x40
- 0xfffffe000a0b7e3c: autibsppc 0xfffffe000a0b7dcc
+ 0xfffffe000a0b80cc: autibsppc 0xfffffe000a0b805c
```
##### `0xfffffe000a0b82d0` → `0xfffffe000a0b8560` (40 → 40 instrs)
```diff
  0xfffffe000a0b8368: ldp x24, x23, [sp], #0x40
- 0xfffffe000a0b836c: retabsppc 0xfffffe000a0b82d4
+ 0xfffffe000a0b85fc: retabsppc 0xfffffe000a0b8564
```
##### `0xfffffe000a0b8388` → `0xfffffe000a0b8618` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0b84c0: add sp, sp, #0x70
- 0xfffffe000a0b84c4: retabsppc 0xfffffe000a0b838c
+ 0xfffffe000a0b8754: retabsppc 0xfffffe000a0b861c
```
##### `0xfffffe000a0b84ec` → `0xfffffe000a0b877c` (171 → 171 instrs — refs: '_errorHandlerUnregister', 'IODART', '(%s) %s::%s: client_function=%p,%p clientObject=%p,%p client')
```diff
  0xfffffe000a0b875c: add sp, sp, #0xd0
- 0xfffffe000a0b8760: retabsppc 0xfffffe000a0b84f0
+ 0xfffffe000a0b89f0: retabsppc 0xfffffe000a0b8780
```
##### `0xfffffe000a0b87d4` → `0xfffffe000a0b8a64` (13 → 13 instrs)
```diff
  0xfffffe000a0b8800: add sp, sp, #0x20
- 0xfffffe000a0b8804: retabsppc 0xfffffe000a0b87d8
+ 0xfffffe000a0b8a94: retabsppc 0xfffffe000a0b8a68
```
##### `0xfffffe000a0b8808` → `0xfffffe000a0b8a98` (19 → 19 instrs)
```diff
  0xfffffe000a0b884c: ldp x20, x19, [sp], #0x20
- 0xfffffe000a0b8850: retabsppc 0xfffffe000a0b880c
+ 0xfffffe000a0b8ae0: retabsppc 0xfffffe000a0b8a9c
```
##### `0xfffffe000a0b88dc` → `0xfffffe000a0b8b6c` (19 → 19 instrs — refs: 'IODARTMapperNub')
```diff
  0xfffffe000a0b8920: ldp x29, x30, [sp], #0x10
- 0xfffffe000a0b8924: retabsppc 0xfffffe000a0b88e0
+ 0xfffffe000a0b8bb4: retabsppc 0xfffffe000a0b8b70
```
##### `0xfffffe000a0b8930` → `0xfffffe000a0b8bc0` (14 → 14 instrs)
```diff
  0xfffffe000a0b8960: ldp x29, x30, [sp], #0x10
- 0xfffffe000a0b8964: retabsppc 0xfffffe000a0b8934
+ 0xfffffe000a0b8bf4: retabsppc 0xfffffe000a0b8bc4
```
##### `0xfffffe000a0b8968` → `0xfffffe000a0b8bf8` (14 → 14 instrs)
```diff
  0xfffffe000a0b8998: ldp x29, x30, [sp], #0x10
- 0xfffffe000a0b899c: retabsppc 0xfffffe000a0b896c
+ 0xfffffe000a0b8c2c: retabsppc 0xfffffe000a0b8bfc
```
##### `0xfffffe000a0b89b0` → `0xfffffe000a0b8c40` (15 → 15 instrs)
```diff
  0xfffffe000a0b89e0: ldp x20, x19, [sp], #0x20
- 0xfffffe000a0b89e4: autibsppc 0xfffffe000a0b89b4
+ 0xfffffe000a0b8c74: autibsppc 0xfffffe000a0b8c44
```
##### `0xfffffe000a0b8a14` → `0xfffffe000a0b8ca4` (19 → 19 instrs — refs: 'IODARTMapperNub')
```diff
  0xfffffe000a0b8a58: ldp x29, x30, [sp], #0x10
- 0xfffffe000a0b8a5c: retabsppc 0xfffffe000a0b8a18
+ 0xfffffe000a0b8cec: retabsppc 0xfffffe000a0b8ca8
```
##### `0xfffffe000a0b8a60` → `0xfffffe000a0b8cf0` (27 → 27 instrs)
```diff
  0xfffffe000a0b8ac4: ldp x20, x19, [sp], #0x20
- 0xfffffe000a0b8ac8: retabsppc 0xfffffe000a0b8a64
+ 0xfffffe000a0b8d58: retabsppc 0xfffffe000a0b8cf4
```
</details>
