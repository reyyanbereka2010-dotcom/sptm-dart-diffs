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
| `0xfffffe0008d3c200` | `0xfffffe0008d3c260` | `69 → 69` | `2` | — |
| `0xfffffe0008d3e374` | `0xfffffe0008d3e3d4` | `99 → 99` | `2` | `_interruptAction`, `AppleGen3DART`, `(%s) %s::%s: DART interrupt while dirty shutdown is in progress\…`, `(%s) %s::%s: Spurious DART/SMMU interrupt: interrupt index %d\n` |
| `0xfffffe0008d3ec18` | `0xfffffe0008d3ec78` | `415 → 415` | `2` | `SMMU`, `DART`, ` after shutdown`, `_fatalException`, +28 more |
| `0xfffffe0008d404dc` | `0xfffffe0008d4053c` | `28 → 28` | `2` | — |
| `0xfffffe0008d43c8c` | `0xfffffe0008d43cec` | `698 → 698` | `2` | `AppleHxDARTSPTM.cpp`, `"dart (%s): remapping allowed only for read-only mapping, iova %…`, `"dart (%s): map_idx oob %zu" @%s:%d`, `"dart (%s): pa %#llx len %#lx wraps around" @%s:%d`, +8 more |
| `0xfffffe0008d38b10` | `0xfffffe0008d38b70` | `19 → 19` | `1` | `AppleGen3DART` |
| `0xfffffe0008d38b64` | `0xfffffe0008d38bc4` | `14 → 14` | `1` | — |
| `0xfffffe0008d38b9c` | `0xfffffe0008d38bfc` | `14 → 14` | `1` | — |
| `0xfffffe0008d38be4` | `0xfffffe0008d38c44` | `15 → 15` | `1` | — |
| `0xfffffe0008d38c48` | `0xfffffe0008d38ca8` | `19 → 19` | `1` | `AppleGen3DART` |
| `0xfffffe0008d38c94` | `0xfffffe0008d38cf4` | `27 → 27` | `1` | — |
| `0xfffffe0008d38d14` | `0xfffffe0008d38d74` | `23 → 23` | `1` | — |
| `0xfffffe0008d38d70` | `0xfffffe0008d38dd0` | `23 → 23` | `1` | — |
| `0xfffffe0008d38dcc` | `0xfffffe0008d38e2c` | `539 → 539` | `1` | `start`, `AppleGen3DART`, `(%s) %s::%s: Full state capture log option ignored -- requires l…`, `dart-id`, +10 more |
| `0xfffffe0008d39638` | `0xfffffe0008d39698` | `763 → 763` | `1` | `sids`, `bypass`, `bypass-address`, `pio-granularity`, +46 more |
| `0xfffffe0008d3a224` | `0xfffffe0008d3a284` | `1295 → 1295` | `1` | `protection-granularity`, `vm-size`, `vm-base`, `vm-alignment`, +20 more |
| `0xfffffe0008d3b660` | `0xfffffe0008d3b6c0` | `74 → 74` | `1` | `_dartSetupInstance`, ` %s completed for %s instance %d`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d3b788` | `0xfffffe0008d3b7e8` | `42 → 42` | `1` | `_smmuSetup`, ` %s completed for %s`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d3b830` | `0xfffffe0008d3b890` | `96 → 96` | `1` | `_smmuSetupInstance`, ` %s completed for %s instance %d`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d3b9b0` | `0xfffffe0008d3ba10` | `501 → 501` | `1` | `dual-vc-llt-workaround-%d`, `filter-data-instance-%d`, `dapf-instance-%d`, `allow-dram-apf-slices-%d`, +8 more |
| `0xfffffe0008d3c198` | `0xfffffe0008d3c1f8` | `26 → 26` | `1` | — |
| `0xfffffe0008d3c314` | `0xfffffe0008d3c374` | `65 → 65` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d3c418` | `0xfffffe0008d3c478` | `29 → 29` | `1` | — |
| `0xfffffe0008d3c48c` | `0xfffffe0008d3c4ec` | `50 → 50` | `1` | — |
| `0xfffffe0008d3c554` | `0xfffffe0008d3c5b4` | `80 → 80` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d3c994` | `0xfffffe0008d3c9f4` | `64 → 64` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d3ca94` | `0xfffffe0008d3caf4` | `140 → 140` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d3ccc4` | `0xfffffe0008d3cd24` | `85 → 85` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d3ce18` | `0xfffffe0008d3ce78` | `65 → 65` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0008d3cf1c` | `0xfffffe0008d3cf7c` | `113 → 113` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleGen3DART.cpp`, `"%s: failed to create dynamic SID %u for mapper %p: 0x%x" @%s:%d` |
| `0xfffffe0008d3d0e0` | `0xfffffe0008d3d140` | `142 → 142` | `1` | `AppleGen3DART.cpp`, `"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffe0008d3d334` | `0xfffffe0008d3d394` | `35 → 35` | `1` | — |
| `0xfffffe0008d3d3c0` | `0xfffffe0008d3d420` | `23 → 23` | `1` | — |
| `0xfffffe0008d3d41c` | `0xfffffe0008d3d47c` | `123 → 123` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d3d608` | `0xfffffe0008d3d668` | `43 → 43` | `1` | — |
| `0xfffffe0008d3d6b4` | `0xfffffe0008d3d714` | `26 → 26` | `1` | — |
| `0xfffffe0008d3d71c` | `0xfffffe0008d3d77c` | `143 → 143` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0008d3d9b8` | `0xfffffe0008d3da18` | `176 → 176` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0008d3dc78` | `0xfffffe0008d3dcd8` | `190 → 190` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleGen3DART.cpp`, `(%s) %s:%u: VERIFY failed`, +2 more |
| `0xfffffe0008d3df70` | `0xfffffe0008d3dfd0` | `109 → 109` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0008d3e124` | `0xfffffe0008d3e184` | `65 → 65` | `1` | — |
| `0xfffffe0008d3e248` | `0xfffffe0008d3e2a8` | `75 → 75` | `1` | `%s-%d`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d3e508` | `0xfffffe0008d3e568` | `62 → 62` | `1` | — |
| `0xfffffe0008d3e600` | `0xfffffe0008d3e660` | `114 → 114` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleGen3DART.cpp`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0008d3e7c8` | `0xfffffe0008d3e828` | `215 → 215` | `1` | `AppleGen3DART.cpp`, `"%s (%p): Segment table changed: md %p page %#x segmentRefs[%#ll…`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffe0008d3eb2c` | `0xfffffe0008d3eb8c` | `59 → 59` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d3f294` | `0xfffffe0008d3f2f4` | `255 → 255` | `1` | `read`, `write`, ` after shutdown`, ` when unavailable`, +11 more |
| `0xfffffe0008d3f6d0` | `0xfffffe0008d3f730` | `304 → 304` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d3fb90` | `0xfffffe0008d3fbf0` | `231 → 231` | `1` | — |
| `0xfffffe0008d3ff2c` | `0xfffffe0008d3ff8c` | `55 → 55` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d40008` | `0xfffffe0008d40068` | `55 → 55` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d400e4` | `0xfffffe0008d40144` | `175 → 175` | `1` | `_handleInterrupt`, `AppleGen3DART`, `(%s) %s::%s: DART interrupt while disabled by the client\n` |
| `0xfffffe0008d403ac` | `0xfffffe0008d4040c` | `29 → 29` | `1` | — |
| `0xfffffe0008d40420` | `0xfffffe0008d40480` | `47 → 47` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d4054c` | `0xfffffe0008d405ac` | `97 → 97` | `1` | — |
| `0xfffffe0008d406e0` | `0xfffffe0008d40740` | `123 → 123` | `1` | — |
| `0xfffffe0008d408cc` | `0xfffffe0008d4092c` | `86 → 86` | `1` | — |
| `0xfffffe0008d40a24` | `0xfffffe0008d40a84` | `644 → 644` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d4143c` | `0xfffffe0008d4149c` | `170 → 170` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleGen3DART.cpp` |
| `0xfffffe0008d416e4` | `0xfffffe0008d41744` | `44 → 44` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| … | … | … | … | _33 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 93)</i></summary>

##### `0xfffffe0008d3c200` → `0xfffffe0008d3c260` (69 → 69 instrs)
```diff
  0xfffffe0008d3c24c: ldp x22, x21, [sp], #0x30
- 0xfffffe0008d3c250: autibsppc 0xfffffe0008d3c204
+ 0xfffffe0008d3c2b0: autibsppc 0xfffffe0008d3c264
  0xfffffe0008d3c304: ldp x22, x21, [sp], #0x30
- 0xfffffe0008d3c308: retabsppc 0xfffffe0008d3c204
+ 0xfffffe0008d3c368: retabsppc 0xfffffe0008d3c264
```
##### `0xfffffe0008d3e374` → `0xfffffe0008d3e3d4` (99 → 99 instrs — refs: '_interruptAction', 'AppleGen3DART', '(%s) %s::%s: DART interrupt while dirty shutdown is in progr')
```diff
  0xfffffe0008d3e49c: add sp, sp, #0x50
- 0xfffffe0008d3e4a0: retabsppc 0xfffffe0008d3e378
+ 0xfffffe0008d3e500: retabsppc 0xfffffe0008d3e3d8
  0xfffffe0008d3e4e8: add sp, sp, #0x50
- 0xfffffe0008d3e4ec: autibsppc 0xfffffe0008d3e378
+ 0xfffffe0008d3e54c: autibsppc 0xfffffe0008d3e3d8
```
##### `0xfffffe0008d3ec18` → `0xfffffe0008d3ec78` (415 → 415 instrs — refs: 'SMMU', 'DART', ' after shutdown')
```diff
  0xfffffe0008d3ef44: add sp, sp, #0xc0
- 0xfffffe0008d3ef48: retabsppc 0xfffffe0008d3ec1c
+ 0xfffffe0008d3efa8: retabsppc 0xfffffe0008d3ec7c
  0xfffffe0008d3ef7c: ldrsw x16, [x17, x16, lsl #2]
- 0xfffffe0008d3ef80: adr x17, 0xfffffe0008d3ef80
+ 0xfffffe0008d3efe0: adr x17, 0xfffffe0008d3efe0
```
##### `0xfffffe0008d404dc` → `0xfffffe0008d4053c` (28 → 28 instrs)
```diff
  0xfffffe0008d40534: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d40538: autibsppc 0xfffffe0008d404e0
+ 0xfffffe0008d40598: autibsppc 0xfffffe0008d40540
  0xfffffe0008d40544: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d40548: retabsppc 0xfffffe0008d404e0
+ 0xfffffe0008d405a8: retabsppc 0xfffffe0008d40540
```
##### `0xfffffe0008d43c8c` → `0xfffffe0008d43cec` (698 → 698 instrs — refs: 'AppleHxDARTSPTM.cpp', '"dart (%s): remapping allowed only for read-only mapping, io', '"dart (%s): map_idx oob %zu" @%s:%d')
```diff
  0xfffffe0008d43ce8: add sp, sp, #0x140
- 0xfffffe0008d43cec: autibsppc 0xfffffe0008d43c90
+ 0xfffffe0008d43d4c: autibsppc 0xfffffe0008d43cf0
  0xfffffe0008d43db8: add sp, sp, #0x140
- 0xfffffe0008d43dbc: retabsppc 0xfffffe0008d43c90
+ 0xfffffe0008d43e1c: retabsppc 0xfffffe0008d43cf0
```
##### `0xfffffe0008d38b10` → `0xfffffe0008d38b70` (19 → 19 instrs — refs: 'AppleGen3DART')
```diff
  0xfffffe0008d38b54: ldp x29, x30, [sp], #0x10
- 0xfffffe0008d38b58: retabsppc 0xfffffe0008d38b14
+ 0xfffffe0008d38bb8: retabsppc 0xfffffe0008d38b74
```
##### `0xfffffe0008d38b64` → `0xfffffe0008d38bc4` (14 → 14 instrs)
```diff
  0xfffffe0008d38b94: ldp x29, x30, [sp], #0x10
- 0xfffffe0008d38b98: retabsppc 0xfffffe0008d38b68
+ 0xfffffe0008d38bf8: retabsppc 0xfffffe0008d38bc8
```
##### `0xfffffe0008d38b9c` → `0xfffffe0008d38bfc` (14 → 14 instrs)
```diff
  0xfffffe0008d38bcc: ldp x29, x30, [sp], #0x10
- 0xfffffe0008d38bd0: retabsppc 0xfffffe0008d38ba0
+ 0xfffffe0008d38c30: retabsppc 0xfffffe0008d38c00
```
##### `0xfffffe0008d38be4` → `0xfffffe0008d38c44` (15 → 15 instrs)
```diff
  0xfffffe0008d38c14: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d38c18: autibsppc 0xfffffe0008d38be8
+ 0xfffffe0008d38c78: autibsppc 0xfffffe0008d38c48
```
##### `0xfffffe0008d38c48` → `0xfffffe0008d38ca8` (19 → 19 instrs — refs: 'AppleGen3DART')
```diff
  0xfffffe0008d38c8c: ldp x29, x30, [sp], #0x10
- 0xfffffe0008d38c90: retabsppc 0xfffffe0008d38c4c
+ 0xfffffe0008d38cf0: retabsppc 0xfffffe0008d38cac
```
##### `0xfffffe0008d38c94` → `0xfffffe0008d38cf4` (27 → 27 instrs)
```diff
  0xfffffe0008d38cf8: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d38cfc: retabsppc 0xfffffe0008d38c98
+ 0xfffffe0008d38d5c: retabsppc 0xfffffe0008d38cf8
```
##### `0xfffffe0008d38d14` → `0xfffffe0008d38d74` (23 → 23 instrs)
```diff
  0xfffffe0008d38d68: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d38d6c: retabsppc 0xfffffe0008d38d18
+ 0xfffffe0008d38dcc: retabsppc 0xfffffe0008d38d78
```
##### `0xfffffe0008d38d70` → `0xfffffe0008d38dd0` (23 → 23 instrs)
```diff
  0xfffffe0008d38dc4: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d38dc8: retabsppc 0xfffffe0008d38d74
+ 0xfffffe0008d38e28: retabsppc 0xfffffe0008d38dd4
```
##### `0xfffffe0008d38dcc` → `0xfffffe0008d38e2c` (539 → 539 instrs — refs: 'start', 'AppleGen3DART', '(%s) %s::%s: Full state capture log option ignored -- requir')
```diff
  0xfffffe0008d3956c: ldp x28, x27, [sp], #0x60
- 0xfffffe0008d39570: retabsppc 0xfffffe0008d38dd0
+ 0xfffffe0008d395d0: retabsppc 0xfffffe0008d38e30
```
##### `0xfffffe0008d39638` → `0xfffffe0008d39698` (763 → 763 instrs — refs: 'sids', 'bypass', 'bypass-address')
```diff
  0xfffffe0008d3a14c: add sp, sp, #0x70
- 0xfffffe0008d3a150: retabsppc 0xfffffe0008d3963c
+ 0xfffffe0008d3a1b0: retabsppc 0xfffffe0008d3969c
```
##### `0xfffffe0008d3a224` → `0xfffffe0008d3a284` (1295 → 1295 instrs — refs: 'protection-granularity', 'vm-size', 'vm-base')
```diff
  0xfffffe0008d3b328: add sp, sp, #0x190
- 0xfffffe0008d3b32c: retabsppc 0xfffffe0008d3a228
+ 0xfffffe0008d3b38c: retabsppc 0xfffffe0008d3a288
```
##### `0xfffffe0008d3b660` → `0xfffffe0008d3b6c0` (74 → 74 instrs — refs: '_dartSetupInstance', ' %s completed for %s instance %d', '/AppleGen3DART.cpp')
```diff
  0xfffffe0008d3b750: add sp, sp, #0x50
- 0xfffffe0008d3b754: retabsppc 0xfffffe0008d3b664
+ 0xfffffe0008d3b7b4: retabsppc 0xfffffe0008d3b6c4
```
##### `0xfffffe0008d3b788` → `0xfffffe0008d3b7e8` (42 → 42 instrs — refs: '_smmuSetup', ' %s completed for %s', '/AppleGen3DART.cpp')
```diff
  0xfffffe0008d3b804: add sp, sp, #0x30
- 0xfffffe0008d3b808: retabsppc 0xfffffe0008d3b78c
+ 0xfffffe0008d3b868: retabsppc 0xfffffe0008d3b7ec
```
##### `0xfffffe0008d3b830` → `0xfffffe0008d3b890` (96 → 96 instrs — refs: '_smmuSetupInstance', ' %s completed for %s instance %d', '/AppleGen3DART.cpp')
```diff
  0xfffffe0008d3b96c: add sp, sp, #0x60
- 0xfffffe0008d3b970: retabsppc 0xfffffe0008d3b834
+ 0xfffffe0008d3b9d0: retabsppc 0xfffffe0008d3b894
```
##### `0xfffffe0008d3b9b0` → `0xfffffe0008d3ba10` (501 → 501 instrs — refs: 'dual-vc-llt-workaround-%d', 'filter-data-instance-%d', 'dapf-instance-%d')
```diff
  0xfffffe0008d3c04c: ldp x28, x27, [sp], #0x60
- 0xfffffe0008d3c050: retabsppc 0xfffffe0008d3b9b4
+ 0xfffffe0008d3c0b0: retabsppc 0xfffffe0008d3ba14
```
##### `0xfffffe0008d3c198` → `0xfffffe0008d3c1f8` (26 → 26 instrs)
```diff
  0xfffffe0008d3c1f4: ldp x22, x21, [sp], #0x30
- 0xfffffe0008d3c1f8: autibsppc 0xfffffe0008d3c198
+ 0xfffffe0008d3c258: autibsppc 0xfffffe0008d3c1f8
```
##### `0xfffffe0008d3c314` → `0xfffffe0008d3c374` (65 → 65 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008d3c3e0: add sp, sp, #0x50
- 0xfffffe0008d3c3e4: retabsppc 0xfffffe0008d3c318
+ 0xfffffe0008d3c444: retabsppc 0xfffffe0008d3c378
```
##### `0xfffffe0008d3c418` → `0xfffffe0008d3c478` (29 → 29 instrs)
```diff
  0xfffffe0008d3c484: ldp x22, x21, [sp], #0x30
- 0xfffffe0008d3c488: retabsppc 0xfffffe0008d3c41c
+ 0xfffffe0008d3c4e8: retabsppc 0xfffffe0008d3c47c
```
##### `0xfffffe0008d3c48c` → `0xfffffe0008d3c4ec` (50 → 50 instrs)
```diff
  0xfffffe0008d3c54c: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d3c550: retabsppc 0xfffffe0008d3c490
+ 0xfffffe0008d3c5b0: retabsppc 0xfffffe0008d3c4f0
```
##### `0xfffffe0008d3c554` → `0xfffffe0008d3c5b4` (80 → 80 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008d3c668: add sp, sp, #0x50
- 0xfffffe0008d3c66c: retabsppc 0xfffffe0008d3c558
+ 0xfffffe0008d3c6cc: retabsppc 0xfffffe0008d3c5b8
```
##### `0xfffffe0008d3c994` → `0xfffffe0008d3c9f4` (64 → 64 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008d3ca50: add sp, sp, #0x60
- 0xfffffe0008d3ca54: retabsppc 0xfffffe0008d3c998
+ 0xfffffe0008d3cab4: retabsppc 0xfffffe0008d3c9f8
```
##### `0xfffffe0008d3ca94` → `0xfffffe0008d3caf4` (140 → 140 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008d3cc8c: add sp, sp, #0x60
- 0xfffffe0008d3cc90: retabsppc 0xfffffe0008d3ca98
+ 0xfffffe0008d3ccf0: retabsppc 0xfffffe0008d3caf8
```
##### `0xfffffe0008d3ccc4` → `0xfffffe0008d3cd24` (85 → 85 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008d3cdec: add sp, sp, #0x60
- 0xfffffe0008d3cdf0: retabsppc 0xfffffe0008d3ccc8
+ 0xfffffe0008d3ce50: retabsppc 0xfffffe0008d3cd28
```
##### `0xfffffe0008d3ce18` → `0xfffffe0008d3ce78` (65 → 65 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0008d3cec0: add sp, sp, #0x50
- 0xfffffe0008d3cec4: retabsppc 0xfffffe0008d3ce1c
+ 0xfffffe0008d3cf24: retabsppc 0xfffffe0008d3ce7c
```
##### `0xfffffe0008d3cf1c` → `0xfffffe0008d3cf7c` (113 → 113 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleGen3DART.cpp')
```diff
  0xfffffe0008d3d068: add sp, sp, #0x60
- 0xfffffe0008d3d06c: retabsppc 0xfffffe0008d3cf20
+ 0xfffffe0008d3d0cc: retabsppc 0xfffffe0008d3cf80
```
##### `0xfffffe0008d3d0e0` → `0xfffffe0008d3d140` (142 → 142 instrs — refs: 'AppleGen3DART.cpp', '"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d', '/AppleGen3DART.cpp')
```diff
  0xfffffe0008d3d2c4: add sp, sp, #0x70
- 0xfffffe0008d3d2c8: retabsppc 0xfffffe0008d3d0e4
+ 0xfffffe0008d3d328: retabsppc 0xfffffe0008d3d144
```
##### `0xfffffe0008d3d334` → `0xfffffe0008d3d394` (35 → 35 instrs)
```diff
  0xfffffe0008d3d3b8: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d3d3bc: retabsppc 0xfffffe0008d3d338
+ 0xfffffe0008d3d41c: retabsppc 0xfffffe0008d3d398
```
##### `0xfffffe0008d3d3c0` → `0xfffffe0008d3d420` (23 → 23 instrs)
```diff
  0xfffffe0008d3d410: ldp x22, x21, [sp], #0x30
- 0xfffffe0008d3d414: autibsppc 0xfffffe0008d3d3c4
+ 0xfffffe0008d3d474: autibsppc 0xfffffe0008d3d424
```
##### `0xfffffe0008d3d41c` → `0xfffffe0008d3d47c` (123 → 123 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008d3d5dc: add sp, sp, #0x50
- 0xfffffe0008d3d5e0: retabsppc 0xfffffe0008d3d420
+ 0xfffffe0008d3d640: retabsppc 0xfffffe0008d3d480
```
##### `0xfffffe0008d3d608` → `0xfffffe0008d3d668` (43 → 43 instrs)
```diff
  0xfffffe0008d3d6ac: ldp x24, x23, [sp], #0x40
- 0xfffffe0008d3d6b0: retabsppc 0xfffffe0008d3d60c
+ 0xfffffe0008d3d710: retabsppc 0xfffffe0008d3d66c
```
##### `0xfffffe0008d3d6b4` → `0xfffffe0008d3d714` (26 → 26 instrs)
```diff
  0xfffffe0008d3d708: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d3d70c: autibsppc 0xfffffe0008d3d6b8
+ 0xfffffe0008d3d76c: autibsppc 0xfffffe0008d3d718
```
##### `0xfffffe0008d3d71c` → `0xfffffe0008d3d77c` (143 → 143 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0008d3d8d4: add sp, sp, #0x90
- 0xfffffe0008d3d8d8: retabsppc 0xfffffe0008d3d720
+ 0xfffffe0008d3d938: retabsppc 0xfffffe0008d3d780
```
##### `0xfffffe0008d3d9b8` → `0xfffffe0008d3da18` (176 → 176 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0008d3dbd0: add sp, sp, #0xa0
- 0xfffffe0008d3dbd4: retabsppc 0xfffffe0008d3d9bc
+ 0xfffffe0008d3dc34: retabsppc 0xfffffe0008d3da1c
```
##### `0xfffffe0008d3dc78` → `0xfffffe0008d3dcd8` (190 → 190 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleGen3DART.cpp')
```diff
  0xfffffe0008d3de70: add sp, sp, #0xd0
- 0xfffffe0008d3de74: retabsppc 0xfffffe0008d3dc7c
+ 0xfffffe0008d3ded4: retabsppc 0xfffffe0008d3dcdc
```
##### `0xfffffe0008d3df70` → `0xfffffe0008d3dfd0` (109 → 109 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0008d3e0ac: add sp, sp, #0x60
- 0xfffffe0008d3e0b0: retabsppc 0xfffffe0008d3df74
+ 0xfffffe0008d3e110: retabsppc 0xfffffe0008d3dfd4
```
</details>

## `com.apple.driver.AudioSharedDARTMapperProxy` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe0007dc6f00` → `0xfffffe0007dc6ff0`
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
| `0xfffffe000aa38370` | `0xfffffe000aa38860` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000aa383c4` | `0xfffffe000aa388b4` | `15 → 15` | `1` | — |
| `0xfffffe000aa38400` | `0xfffffe000aa388f0` | `15 → 15` | `1` | — |
| `0xfffffe000aa3843c` | `0xfffffe000aa3892c` | `38 → 38` | `1` | — |
| `0xfffffe000aa384d4` | `0xfffffe000aa389c4` | `38 → 38` | `1` | — |
| `0xfffffe000aa3856c` | `0xfffffe000aa38a5c` | `15 → 15` | `1` | — |
| `0xfffffe000aa385d0` | `0xfffffe000aa38ac0` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000aa3861c` | `0xfffffe000aa38b0c` | `28 → 28` | `1` | — |
| `0xfffffe000aa386a0` | `0xfffffe000aa38b90` | `24 → 24` | `1` | — |
| `0xfffffe000aa38700` | `0xfffffe000aa38bf0` | `24 → 24` | `1` | — |
| `0xfffffe000aa38760` | `0xfffffe000aa38c50` | `156 → 156` | `1` | — |
| `0xfffffe000aa389d0` | `0xfffffe000aa38ec0` | `56 → 56` | `1` | — |
| `0xfffffe000aa38ab0` | `0xfffffe000aa38fa0` | `106 → 106` | `1` | — |
| `0xfffffe000aa38c58` | `0xfffffe000aa39148` | `21 → 21` | `1` | — |
| `0xfffffe000aa38cd0` | `0xfffffe000aa391c0` | `21 → 21` | `1` | — |
| `0xfffffe000aa38d24` | `0xfffffe000aa39214` | `18 → 18` | `1` | — |
| `0xfffffe000aa38d6c` | `0xfffffe000aa3925c` | `15 → 15` | `1` | — |
| `0xfffffe000aa38db0` | `0xfffffe000aa392a0` | `21 → 21` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000aa38e14` | `0xfffffe000aa39304` | `7 → 7` | `1` | `/Library/Caches/com.apple.xbs/2EA5A346-17C9-47F9-B75D-F9CBAF3409…`, `/Library/Caches/com.apple.xbs/3C673598-3FEA-4BC4-8B07-1A4970AAF8…` |
| `0xfffffe000aa38e60` | `0xfffffe000aa39350` | `51 → 51` | `1` | — |
| `0xfffffe000aa38f2c` | `0xfffffe000aa3941c` | `65 → 65` | `1` | — |
| `0xfffffe000aa3941c` | `0xfffffe000aa3990c` | `230 → 230` | `1` | — |
| `0xfffffe000aa39b10` | `0xfffffe000aa3a000` | `210 → 210` | `1` | — |
| `0xfffffe000aa39e58` | `0xfffffe000aa3a348` | `210 → 210` | `1` | — |
| `0xfffffe000aa3a1a0` | `0xfffffe000aa3a690` | `22 → 22` | `1` | — |
| `0xfffffe000aa3a1f8` | `0xfffffe000aa3a6e8` | `29 → 29` | `1` | — |
| `0xfffffe000aa3a288` | `0xfffffe000aa3a778` | `11 → 11` | `1` | — |
| `0xfffffe000aa3a2b4` | `0xfffffe000aa3a7a4` | `47 → 47` | `1` | — |
| `0xfffffe000aa3a370` | `0xfffffe000aa3a860` | `401 → 401` | `1` | — |
| `0xfffffe000aa3a9b4` | `0xfffffe000aa3aea4` | `174 → 174` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa3ac6c` | `0xfffffe000aa3b15c` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa3aefc` | `0xfffffe000aa3b3ec` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa3b198` | `0xfffffe000aa3b688` | `139 → 139` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa3b3c4` | `0xfffffe000aa3b8b4` | `152 → 152` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000aa3b730` | `0xfffffe000aa3bc20` | `144 → 144` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa3b970` | `0xfffffe000aa3be60` | `163 → 163` | `1` | — |
| `0xfffffe000aa3bc08` | `0xfffffe000aa3c0f8` | `95 → 95` | `1` | — |
| `0xfffffe000aa3bd84` | `0xfffffe000aa3c274` | `115 → 115` | `1` | — |
| `0xfffffe000aa3bf5c` | `0xfffffe000aa3c44c` | `93 → 93` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa3c0d0` | `0xfffffe000aa3c5c0` | `102 → 102` | `1` | — |
| `0xfffffe000aa3c268` | `0xfffffe000aa3c758` | `57 → 57` | `1` | — |
| `0xfffffe000aa3c34c` | `0xfffffe000aa3c83c` | `279 → 279` | `1` | — |
| `0xfffffe000aa3c7a8` | `0xfffffe000aa3cc98` | `136 → 136` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa3c9c8` | `0xfffffe000aa3ceb8` | `151 → 151` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000aa3cc30` | `0xfffffe000aa3d120` | `133 → 133` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa3ce44` | `0xfffffe000aa3d334` | `150 → 150` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000aa3d0a8` | `0xfffffe000aa3d598` | `64 → 64` | `1` | — |
| `0xfffffe000aa3d1a8` | `0xfffffe000aa3d698` | `89 → 89` | `1` | — |
| `0xfffffe000aa3d30c` | `0xfffffe000aa3d7fc` | `102 → 102` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa3d4a4` | `0xfffffe000aa3d994` | `101 → 101` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000aa3d724` | `0xfffffe000aa3dc14` | `26 → 26` | `1` | `started` |
| `0xfffffe000aa3d78c` | `0xfffffe000aa3dc7c` | `24 → 24` | `1` | `ret = ret == 0 ` |
| `0xfffffe000aa3d7ec` | `0xfffffe000aa3dcdc` | `25 → 25` | `1` | `ret = ret == 0 ` |
| `0xfffffe000aa3d850` | `0xfffffe000aa3dd40` | `26 → 26` | `1` | `!((mExclaveCommsEndpoint) == nullptr)` |
| `0xfffffe000aa3d8b8` | `0xfffffe000aa3dda8` | `26 → 26` | `1` | `!((mWorkLoop) == nullptr)` |
| `0xfffffe000aa3d920` | `0xfffffe000aa3de10` | `26 → 26` | `1` | `!((provider) == nullptr)` |
| `0xfffffe000aa3d988` | `0xfffffe000aa3de78` | `26 → 26` | `1` | `ret = ret == 0 ` |
| `0xfffffe000aa3d9f0` | `0xfffffe000aa3dee0` | `26 → 26` | `1` | `ret = ret == 0 ` |

<details>
<summary><i>View normalized instruction diffs (top 40 of 58)</i></summary>

##### `0xfffffe000aa38370` → `0xfffffe000aa38860` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000aa383b4: ldp x29, x30, [sp], #0x10
- 0xfffffe000aa383b8: retabsppc 0xfffffe000aa38374
+ 0xfffffe000aa388a8: retabsppc 0xfffffe000aa38864
```
##### `0xfffffe000aa383c4` → `0xfffffe000aa388b4` (15 → 15 instrs)
```diff
  0xfffffe000aa383f8: ldp x29, x30, [sp], #0x10
- 0xfffffe000aa383fc: retabsppc 0xfffffe000aa383c8
+ 0xfffffe000aa388ec: retabsppc 0xfffffe000aa388b8
```
##### `0xfffffe000aa38400` → `0xfffffe000aa388f0` (15 → 15 instrs)
```diff
  0xfffffe000aa38434: ldp x29, x30, [sp], #0x10
- 0xfffffe000aa38438: retabsppc 0xfffffe000aa38404
+ 0xfffffe000aa38928: retabsppc 0xfffffe000aa388f4
```
##### `0xfffffe000aa3843c` → `0xfffffe000aa3892c` (38 → 38 instrs)
```diff
  0xfffffe000aa384c8: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa384cc: autibsppc 0xfffffe000aa38440
+ 0xfffffe000aa389bc: autibsppc 0xfffffe000aa38930
```
##### `0xfffffe000aa384d4` → `0xfffffe000aa389c4` (38 → 38 instrs)
```diff
  0xfffffe000aa38560: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa38564: autibsppc 0xfffffe000aa384d8
+ 0xfffffe000aa38a54: autibsppc 0xfffffe000aa389c8
```
##### `0xfffffe000aa3856c` → `0xfffffe000aa38a5c` (15 → 15 instrs)
```diff
  0xfffffe000aa3859c: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa385a0: autibsppc 0xfffffe000aa38570
+ 0xfffffe000aa38a90: autibsppc 0xfffffe000aa38a60
```
##### `0xfffffe000aa385d0` → `0xfffffe000aa38ac0` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000aa38614: ldp x29, x30, [sp], #0x10
- 0xfffffe000aa38618: retabsppc 0xfffffe000aa385d4
+ 0xfffffe000aa38b08: retabsppc 0xfffffe000aa38ac4
```
##### `0xfffffe000aa3861c` → `0xfffffe000aa38b0c` (28 → 28 instrs)
```diff
  0xfffffe000aa38684: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa38688: retabsppc 0xfffffe000aa38620
+ 0xfffffe000aa38b78: retabsppc 0xfffffe000aa38b10
```
##### `0xfffffe000aa386a0` → `0xfffffe000aa38b90` (24 → 24 instrs)
```diff
  0xfffffe000aa386f8: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa386fc: retabsppc 0xfffffe000aa386a4
+ 0xfffffe000aa38bec: retabsppc 0xfffffe000aa38b94
```
##### `0xfffffe000aa38700` → `0xfffffe000aa38bf0` (24 → 24 instrs)
```diff
  0xfffffe000aa38758: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa3875c: retabsppc 0xfffffe000aa38704
+ 0xfffffe000aa38c4c: retabsppc 0xfffffe000aa38bf4
```
##### `0xfffffe000aa38760` → `0xfffffe000aa38c50` (156 → 156 instrs)
```diff
  0xfffffe000aa389c8: add sp, sp, #0x40
- 0xfffffe000aa389cc: retabsppc 0xfffffe000aa38764
+ 0xfffffe000aa38ebc: retabsppc 0xfffffe000aa38c54
```
##### `0xfffffe000aa389d0` → `0xfffffe000aa38ec0` (56 → 56 instrs)
```diff
  0xfffffe000aa38aa8: add sp, sp, #0xa0
- 0xfffffe000aa38aac: retabsppc 0xfffffe000aa389d4
+ 0xfffffe000aa38f9c: retabsppc 0xfffffe000aa38ec4
```
##### `0xfffffe000aa38ab0` → `0xfffffe000aa38fa0` (106 → 106 instrs)
```diff
  0xfffffe000aa38c28: add sp, sp, #0x70
- 0xfffffe000aa38c2c: retabsppc 0xfffffe000aa38ab4
+ 0xfffffe000aa3911c: retabsppc 0xfffffe000aa38fa4
```
##### `0xfffffe000aa38c58` → `0xfffffe000aa39148` (21 → 21 instrs)
```diff
  0xfffffe000aa38ca4: add sp, sp, #0x30
- 0xfffffe000aa38ca8: retabsppc 0xfffffe000aa38c5c
+ 0xfffffe000aa39198: retabsppc 0xfffffe000aa3914c
```
##### `0xfffffe000aa38cd0` → `0xfffffe000aa391c0` (21 → 21 instrs)
```diff
  0xfffffe000aa38d1c: add sp, sp, #0x30
- 0xfffffe000aa38d20: retabsppc 0xfffffe000aa38cd4
+ 0xfffffe000aa39210: retabsppc 0xfffffe000aa391c4
```
##### `0xfffffe000aa38d24` → `0xfffffe000aa39214` (18 → 18 instrs)
```diff
  0xfffffe000aa38d60: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa38d64: autibsppc 0xfffffe000aa38d28
+ 0xfffffe000aa39254: autibsppc 0xfffffe000aa39218
```
##### `0xfffffe000aa38d6c` → `0xfffffe000aa3925c` (15 → 15 instrs)
```diff
  0xfffffe000aa38d9c: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa38da0: autibsppc 0xfffffe000aa38d70
+ 0xfffffe000aa39290: autibsppc 0xfffffe000aa39260
```
##### `0xfffffe000aa38db0` → `0xfffffe000aa392a0` (21 → 21 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000aa38dfc: ldp x29, x30, [sp], #0x10
- 0xfffffe000aa38e00: retabsppc 0xfffffe000aa38db4
+ 0xfffffe000aa392f0: retabsppc 0xfffffe000aa392a4
```
##### `0xfffffe000aa38e14` → `0xfffffe000aa39304` (7 → 7 instrs — refs: '/Library/Caches/com.apple.xbs/2EA5A346-17C9-47F9-B75D-F9CBAF', '/Library/Caches/com.apple.xbs/3C673598-3FEA-4BC4-8B07-1A4970')
```diff
  0xfffffe000aa38e18: adrp x8, 0xfffffe0007dc7000
- 0xfffffe000aa38e1c: add x8, x8, #0x5fa
+ 0xfffffe000aa3930c: add x8, x8, #0x6ea
```
##### `0xfffffe000aa38e60` → `0xfffffe000aa39350` (51 → 51 instrs)
```diff
  0xfffffe000aa38f20: add sp, sp, #0xf0
- 0xfffffe000aa38f24: retabsppc 0xfffffe000aa38e64
+ 0xfffffe000aa39414: retabsppc 0xfffffe000aa39354
```
##### `0xfffffe000aa38f2c` → `0xfffffe000aa3941c` (65 → 65 instrs)
```diff
  0xfffffe000aa39024: add sp, sp, #0x110
- 0xfffffe000aa39028: retabsppc 0xfffffe000aa38f30
+ 0xfffffe000aa39518: retabsppc 0xfffffe000aa39420
```
##### `0xfffffe000aa3941c` → `0xfffffe000aa3990c` (230 → 230 instrs)
```diff
  0xfffffe000aa397a4: add sp, sp, #0x150
- 0xfffffe000aa397a8: retabsppc 0xfffffe000aa39420
+ 0xfffffe000aa39c98: retabsppc 0xfffffe000aa39910
```
##### `0xfffffe000aa39b10` → `0xfffffe000aa3a000` (210 → 210 instrs)
```diff
  0xfffffe000aa39e48: add sp, sp, #0x130
- 0xfffffe000aa39e4c: retabsppc 0xfffffe000aa39b14
+ 0xfffffe000aa3a33c: retabsppc 0xfffffe000aa3a004
```
##### `0xfffffe000aa39e58` → `0xfffffe000aa3a348` (210 → 210 instrs)
```diff
  0xfffffe000aa3a190: add sp, sp, #0x130
- 0xfffffe000aa3a194: retabsppc 0xfffffe000aa39e5c
+ 0xfffffe000aa3a684: retabsppc 0xfffffe000aa3a34c
```
##### `0xfffffe000aa3a1a0` → `0xfffffe000aa3a690` (22 → 22 instrs)
```diff
  0xfffffe000aa3a1f0: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa3a1f4: retabsppc 0xfffffe000aa3a1a4
+ 0xfffffe000aa3a6e4: retabsppc 0xfffffe000aa3a694
```
##### `0xfffffe000aa3a1f8` → `0xfffffe000aa3a6e8` (29 → 29 instrs)
```diff
  0xfffffe000aa3a264: ldp x22, x21, [sp], #0x30
- 0xfffffe000aa3a268: retabsppc 0xfffffe000aa3a1fc
+ 0xfffffe000aa3a758: retabsppc 0xfffffe000aa3a6ec
```
##### `0xfffffe000aa3a288` → `0xfffffe000aa3a778` (11 → 11 instrs)
```diff
  0xfffffe000aa3a2ac: add sp, sp, #0x20
- 0xfffffe000aa3a2b0: retabsppc 0xfffffe000aa3a28c
+ 0xfffffe000aa3a7a0: retabsppc 0xfffffe000aa3a77c
```
##### `0xfffffe000aa3a2b4` → `0xfffffe000aa3a7a4` (47 → 47 instrs)
```diff
  0xfffffe000aa3a368: add sp, sp, #0x60
- 0xfffffe000aa3a36c: retabsppc 0xfffffe000aa3a2b8
+ 0xfffffe000aa3a85c: retabsppc 0xfffffe000aa3a7a8
```
##### `0xfffffe000aa3a370` → `0xfffffe000aa3a860` (401 → 401 instrs)
```diff
  0xfffffe000aa3a980: add sp, sp, #0xf0
- 0xfffffe000aa3a984: retabsppc 0xfffffe000aa3a374
+ 0xfffffe000aa3ae74: retabsppc 0xfffffe000aa3a864
```
##### `0xfffffe000aa3a9b4` → `0xfffffe000aa3aea4` (174 → 174 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aa3ac40: add sp, sp, #0x60
- 0xfffffe000aa3ac44: retabsppc 0xfffffe000aa3a9b8
+ 0xfffffe000aa3b134: retabsppc 0xfffffe000aa3aea8
```
##### `0xfffffe000aa3ac6c` → `0xfffffe000aa3b15c` (164 → 164 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aa3aed0: add sp, sp, #0x60
- 0xfffffe000aa3aed4: retabsppc 0xfffffe000aa3ac70
+ 0xfffffe000aa3b3c4: retabsppc 0xfffffe000aa3b160
```
##### `0xfffffe000aa3aefc` → `0xfffffe000aa3b3ec` (164 → 164 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aa3b160: add sp, sp, #0x60
- 0xfffffe000aa3b164: retabsppc 0xfffffe000aa3af00
+ 0xfffffe000aa3b654: retabsppc 0xfffffe000aa3b3f0
```
##### `0xfffffe000aa3b198` → `0xfffffe000aa3b688` (139 → 139 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aa3b358: add sp, sp, #0x120
- 0xfffffe000aa3b35c: retabsppc 0xfffffe000aa3b19c
+ 0xfffffe000aa3b84c: retabsppc 0xfffffe000aa3b68c
```
##### `0xfffffe000aa3b3c4` → `0xfffffe000aa3b8b4` (152 → 152 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffe000aa3b5e0: add sp, sp, #0x130
- 0xfffffe000aa3b5e4: retabsppc 0xfffffe000aa3b3c8
+ 0xfffffe000aa3bad4: retabsppc 0xfffffe000aa3b8b8
```
##### `0xfffffe000aa3b730` → `0xfffffe000aa3bc20` (144 → 144 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aa3b934: add sp, sp, #0x120
- 0xfffffe000aa3b938: retabsppc 0xfffffe000aa3b734
+ 0xfffffe000aa3be28: retabsppc 0xfffffe000aa3bc24
```
##### `0xfffffe000aa3b970` → `0xfffffe000aa3be60` (163 → 163 instrs)
```diff
  0xfffffe000aa3bbd8: add sp, sp, #0x140
- 0xfffffe000aa3bbdc: retabsppc 0xfffffe000aa3b974
+ 0xfffffe000aa3c0cc: retabsppc 0xfffffe000aa3be64
```
##### `0xfffffe000aa3bc08` → `0xfffffe000aa3c0f8` (95 → 95 instrs)
```diff
  0xfffffe000aa3bd70: add sp, sp, #0xf0
- 0xfffffe000aa3bd74: retabsppc 0xfffffe000aa3bc0c
+ 0xfffffe000aa3c264: retabsppc 0xfffffe000aa3c0fc
```
##### `0xfffffe000aa3bd84` → `0xfffffe000aa3c274` (115 → 115 instrs)
```diff
  0xfffffe000aa3bf44: add sp, sp, #0x160
- 0xfffffe000aa3bf48: retabsppc 0xfffffe000aa3bd88
+ 0xfffffe000aa3c438: retabsppc 0xfffffe000aa3c278
```
##### `0xfffffe000aa3bf5c` → `0xfffffe000aa3c44c` (93 → 93 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aa3c0a4: add sp, sp, #0x120
- 0xfffffe000aa3c0a8: retabsppc 0xfffffe000aa3bf60
+ 0xfffffe000aa3c598: retabsppc 0xfffffe000aa3c450
```
##### `0xfffffe000aa3c0d0` → `0xfffffe000aa3c5c0` (102 → 102 instrs)
```diff
  0xfffffe000aa3c254: add sp, sp, #0x110
- 0xfffffe000aa3c258: retabsppc 0xfffffe000aa3c0d4
+ 0xfffffe000aa3c748: retabsppc 0xfffffe000aa3c5c4
```
</details>

## `com.apple.driver.IODARTFamily` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe00079e2720` → `0xfffffe00079e2720`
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
| `0xfffffe000a1266f0` | `0xfffffe000a1269c0` | `280 → 280` | `7` | — |
| `0xfffffe000a131404` | `0xfffffe000a1316d4` | `375 → 375` | `4` | `callPlatformFunction`, `IODARTMapper`, `(%s) %s::%s: passed object %p is not IODARTVMAllocator\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a127590` | `0xfffffe000a127860` | `30 → 30` | `2` | — |
| `0xfffffe000a12c5c0` | `0xfffffe000a12c890` | `95 → 95` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a12cb74` | `0xfffffe000a12ce44` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a12cbf8` | `0xfffffe000a12cec8` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a12d104` | `0xfffffe000a12d3d4` | `78 → 78` | `2` | `_iomdCacheReclaimStop`, `IODARTMapper`, `(%s) %s::%s: result=%d,_reclaimScheduled=%d\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a12f6c0` | `0xfffffe000a12f990` | `112 → 112` | `2` | `_iovmFree`, `IODARTMapper`, `(%s) %s::%s: free request at 0x%08x has different number of clie…`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a135be4` | `0xfffffe000a135eb4` | `388 → 388` | `2` | `retrieveVMLimits`, `externalMethod`, `IODARTMapperClient`, `(%s) %s::%s: GetAllocations: no structure or descriptor\n` |
| `0xfffffe000a124570` | `0xfffffe000a124840` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a1245c4` | `0xfffffe000a124894` | `17 → 17` | `1` | `dead-mappings` |
| `0xfffffe000a124620` | `0xfffffe000a1248f0` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a1246a4` | `0xfffffe000a124974` | `367 → 367` | `1` | `dart-options`, `smmu-options`, `manual-availability`, `relaxed-rw-protections`, +12 more |
| `0xfffffe000a124c60` | `0xfffffe000a124f30` | `31 → 31` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a124cdc` | `0xfffffe000a124fac` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a124e40` | `0xfffffe000a125110` | `45 → 45` | `1` | — |
| `0xfffffe000a124ef4` | `0xfffffe000a1251c4` | `13 → 13` | `1` | — |
| `0xfffffe000a124f44` | `0xfffffe000a125214` | `39 → 39` | `1` | — |
| `0xfffffe000a124fe0` | `0xfffffe000a1252b0` | `60 → 60` | `1` | — |
| `0xfffffe000a1250d0` | `0xfffffe000a1253a0` | `39 → 39` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a12519c` | `0xfffffe000a12546c` | `209 → 209` | `1` | `pt-region-%d`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a1254e0` | `0xfffffe000a1257b0` | `83 → 83` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a12562c` | `0xfffffe000a1258fc` | `77 → 77` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a125760` | `0xfffffe000a125a30` | `109 → 109` | `1` | `%s(%d): L%u(%d) page table @ %p:\n`, `  %016llx`, `%s L%u(%d): %04X:`, `%s\n` |
| `0xfffffe000a125914` | `0xfffffe000a125be4` | `50 → 50` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a1259dc` | `0xfffffe000a125cac` | `648 → 648` | `1` | `real-time`, `l%u-tt-%u`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, +3 more |
| `0xfffffe000a126448` | `0xfffffe000a126718` | `57 → 57` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a126578` | `0xfffffe000a126848` | `43 → 43` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a126648` | `0xfffffe000a126918` | `42 → 42` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a126b50` | `0xfffffe000a126e20` | `40 → 40` | `1` | — |
| `0xfffffe000a126c08` | `0xfffffe000a126ed8` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a126d6c` | `0xfffffe000a12703c` | `171 → 171` | `1` | `_errorHandlerUnregister`, `IODART`, `(%s) %s::%s: client_function=%p,%p clientObject=%p,%p clientOpti…`, `/IODART.cpp`, +1 more |
| `0xfffffe000a127054` | `0xfffffe000a127324` | `13 → 13` | `1` | — |
| `0xfffffe000a127088` | `0xfffffe000a127358` | `19 → 19` | `1` | — |
| `0xfffffe000a12715c` | `0xfffffe000a12742c` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a1271b0` | `0xfffffe000a127480` | `14 → 14` | `1` | — |
| `0xfffffe000a1271e8` | `0xfffffe000a1274b8` | `14 → 14` | `1` | — |
| `0xfffffe000a127230` | `0xfffffe000a127500` | `15 → 15` | `1` | — |
| `0xfffffe000a127294` | `0xfffffe000a127564` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a1272e0` | `0xfffffe000a1275b0` | `27 → 27` | `1` | — |
| `0xfffffe000a127360` | `0xfffffe000a127630` | `23 → 23` | `1` | — |
| `0xfffffe000a1273bc` | `0xfffffe000a12768c` | `23 → 23` | `1` | — |
| `0xfffffe000a127418` | `0xfffffe000a1276e8` | `27 → 27` | `1` | — |
| `0xfffffe000a127484` | `0xfffffe000a127754` | `45 → 45` | `1` | — |
| `0xfffffe000a127538` | `0xfffffe000a127808` | `22 → 22` | `1` | — |
| `0xfffffe000a1276d8` | `0xfffffe000a1279a8` | `38 → 38` | `1` | `IODART`, `IODARTMapperNub` |
| `0xfffffe000a127770` | `0xfffffe000a127a40` | `12 → 12` | `1` | — |
| `0xfffffe000a1277bc` | `0xfffffe000a127a8c` | `19 → 19` | `1` | `IODARTClient` |
| `0xfffffe000a127810` | `0xfffffe000a127ae0` | `14 → 14` | `1` | — |
| `0xfffffe000a127848` | `0xfffffe000a127b18` | `14 → 14` | `1` | — |
| `0xfffffe000a127890` | `0xfffffe000a127b60` | `15 → 15` | `1` | — |
| `0xfffffe000a1278f4` | `0xfffffe000a127bc4` | `19 → 19` | `1` | `IODARTClient` |
| `0xfffffe000a127940` | `0xfffffe000a127c10` | `27 → 27` | `1` | — |
| `0xfffffe000a1279c0` | `0xfffffe000a127c90` | `23 → 23` | `1` | — |
| `0xfffffe000a127a1c` | `0xfffffe000a127cec` | `23 → 23` | `1` | — |
| `0xfffffe000a127a80` | `0xfffffe000a127d50` | `33 → 33` | `1` | — |
| `0xfffffe000a127b04` | `0xfffffe000a127dd4` | `77 → 77` | `1` | `destroyMapper` |
| `0xfffffe000a127c38` | `0xfffffe000a127f08` | `32 → 32` | `1` | — |
| `0xfffffe000a127cb8` | `0xfffffe000a127f88` | `96 → 96` | `1` | `_mapClientBuffer`, `IODARTClient`, `(%s) %s::%s: descriptor map failed\n`, `/IODARTClient.cpp`, +1 more |
| `0xfffffe000a127e38` | `0xfffffe000a128108` | `62 → 62` | `1` | — |
| … | … | … | … | _154 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 214)</i></summary>

##### `0xfffffe000a1266f0` → `0xfffffe000a1269c0` (280 → 280 instrs)
```diff
  0xfffffe000a12679c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a1267a0: autibsppc 0xfffffe000a1266f4
+ 0xfffffe000a126a70: autibsppc 0xfffffe000a1269c4
  0xfffffe000a1267e8: ldp x26, x25, [sp], #0x50
- 0xfffffe000a1267ec: autibsppc 0xfffffe000a1266f4
+ 0xfffffe000a126abc: autibsppc 0xfffffe000a1269c4
  0xfffffe000a126820: ldp x26, x25, [sp], #0x50
- 0xfffffe000a126824: retabsppc 0xfffffe000a1266f4
+ 0xfffffe000a126af4: retabsppc 0xfffffe000a1269c4
  0xfffffe000a12690c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a126910: autibsppc 0xfffffe000a1266f4
+ 0xfffffe000a126be0: autibsppc 0xfffffe000a1269c4
  0xfffffe000a1269e0: ldp x26, x25, [sp], #0x50
- 0xfffffe000a1269e4: autibsppc 0xfffffe000a1266f4
+ 0xfffffe000a126cb4: autibsppc 0xfffffe000a1269c4
  0xfffffe000a126a88: ldp x26, x25, [sp], #0x50
- 0xfffffe000a126a8c: autibsppc 0xfffffe000a1266f4
+ 0xfffffe000a126d5c: autibsppc 0xfffffe000a1269c4
  0xfffffe000a126b3c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a126b40: autibsppc 0xfffffe000a1266f4
+ 0xfffffe000a126e10: autibsppc 0xfffffe000a1269c4
```
##### `0xfffffe000a131404` → `0xfffffe000a1316d4` (375 → 375 instrs — refs: 'callPlatformFunction', 'IODARTMapper', '(%s) %s::%s: passed object %p is not IODARTVMAllocator\n')
```diff
  0xfffffe000a131668: add sp, sp, #0x90
- 0xfffffe000a13166c: autibsppc 0xfffffe000a131408
+ 0xfffffe000a13193c: autibsppc 0xfffffe000a1316d8
  0xfffffe000a131700: add sp, sp, #0x90
- 0xfffffe000a131704: autibsppc 0xfffffe000a131408
+ 0xfffffe000a1319d4: autibsppc 0xfffffe000a1316d8
  0xfffffe000a13180c: add sp, sp, #0x90
- 0xfffffe000a131810: retabsppc 0xfffffe000a131408
+ 0xfffffe000a131ae0: retabsppc 0xfffffe000a1316d8
  0xfffffe000a131850: add sp, sp, #0x90
- 0xfffffe000a131854: autibsppc 0xfffffe000a131408
+ 0xfffffe000a131b24: autibsppc 0xfffffe000a1316d8
```
##### `0xfffffe000a127590` → `0xfffffe000a127860` (30 → 30 instrs)
```diff
  0xfffffe000a1275c8: ldp x22, x21, [sp], #0x30
- 0xfffffe000a1275cc: retabsppc 0xfffffe000a127594
+ 0xfffffe000a12789c: retabsppc 0xfffffe000a127864
  0xfffffe000a1275f4: ldp x22, x21, [sp], #0x30
- 0xfffffe000a1275f8: autibsppc 0xfffffe000a127594
+ 0xfffffe000a1278c8: autibsppc 0xfffffe000a127864
```
##### `0xfffffe000a12c5c0` → `0xfffffe000a12c890` (95 → 95 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a12c60c: add sp, sp, #0x40
- 0xfffffe000a12c610: retabsppc 0xfffffe000a12c5c4
+ 0xfffffe000a12c8e0: retabsppc 0xfffffe000a12c894
  0xfffffe000a12c6d8: add sp, sp, #0x40
- 0xfffffe000a12c6dc: autibsppc 0xfffffe000a12c5c4
+ 0xfffffe000a12c9ac: autibsppc 0xfffffe000a12c894
```
##### `0xfffffe000a12cb74` → `0xfffffe000a12ce44` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a12cbb8: add sp, sp, #0x40
- 0xfffffe000a12cbbc: autibsppc 0xfffffe000a12cb78
+ 0xfffffe000a12ce8c: autibsppc 0xfffffe000a12ce48
  0xfffffe000a12cbcc: add sp, sp, #0x40
- 0xfffffe000a12cbd0: retabsppc 0xfffffe000a12cb78
+ 0xfffffe000a12cea0: retabsppc 0xfffffe000a12ce48
```
##### `0xfffffe000a12cbf8` → `0xfffffe000a12cec8` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a12cc3c: add sp, sp, #0x40
- 0xfffffe000a12cc40: autibsppc 0xfffffe000a12cbfc
+ 0xfffffe000a12cf10: autibsppc 0xfffffe000a12cecc
  0xfffffe000a12cc50: add sp, sp, #0x40
- 0xfffffe000a12cc54: retabsppc 0xfffffe000a12cbfc
+ 0xfffffe000a12cf24: retabsppc 0xfffffe000a12cecc
```
##### `0xfffffe000a12d104` → `0xfffffe000a12d3d4` (78 → 78 instrs — refs: '_iomdCacheReclaimStop', 'IODARTMapper', '(%s) %s::%s: result=%d,_reclaimScheduled=%d\n')
```diff
  0xfffffe000a12d1cc: add sp, sp, #0x50
- 0xfffffe000a12d1d0: retabsppc 0xfffffe000a12d108
+ 0xfffffe000a12d4a0: retabsppc 0xfffffe000a12d3d8
  0xfffffe000a12d20c: add sp, sp, #0x50
- 0xfffffe000a12d210: autibsppc 0xfffffe000a12d108
+ 0xfffffe000a12d4e0: autibsppc 0xfffffe000a12d3d8
```
##### `0xfffffe000a12f6c0` → `0xfffffe000a12f990` (112 → 112 instrs — refs: '_iovmFree', 'IODARTMapper', '(%s) %s::%s: free request at 0x%08x has different number of ')
```diff
  0xfffffe000a12f798: add sp, sp, #0xa0
- 0xfffffe000a12f79c: autibsppc 0xfffffe000a12f6c4
+ 0xfffffe000a12fa6c: autibsppc 0xfffffe000a12f994
  0xfffffe000a12f854: add sp, sp, #0xa0
- 0xfffffe000a12f858: retabsppc 0xfffffe000a12f6c4
+ 0xfffffe000a12fb28: retabsppc 0xfffffe000a12f994
```
##### `0xfffffe000a135be4` → `0xfffffe000a135eb4` (388 → 388 instrs — refs: 'retrieveVMLimits', 'externalMethod', 'IODARTMapperClient')
```diff
  0xfffffe000a136000: add sp, sp, #0xa0
- 0xfffffe000a136004: autibsppc 0xfffffe000a135be8
+ 0xfffffe000a1362d4: autibsppc 0xfffffe000a135eb8
  0xfffffe000a13604c: add sp, sp, #0xa0
- 0xfffffe000a136050: retabsppc 0xfffffe000a135be8
+ 0xfffffe000a136320: retabsppc 0xfffffe000a135eb8
```
##### `0xfffffe000a124570` → `0xfffffe000a124840` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a1245b4: ldp x29, x30, [sp], #0x10
- 0xfffffe000a1245b8: retabsppc 0xfffffe000a124574
+ 0xfffffe000a124888: retabsppc 0xfffffe000a124844
```
##### `0xfffffe000a1245c4` → `0xfffffe000a124894` (17 → 17 instrs — refs: 'dead-mappings')
```diff
  0xfffffe000a124600: ldp x29, x30, [sp], #0x10
- 0xfffffe000a124604: retabsppc 0xfffffe000a1245c8
+ 0xfffffe000a1248d4: retabsppc 0xfffffe000a124898
```
##### `0xfffffe000a124620` → `0xfffffe000a1248f0` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a124664: ldp x29, x30, [sp], #0x10
- 0xfffffe000a124668: retabsppc 0xfffffe000a124624
+ 0xfffffe000a124938: retabsppc 0xfffffe000a1248f4
```
##### `0xfffffe000a1246a4` → `0xfffffe000a124974` (367 → 367 instrs — refs: 'dart-options', 'smmu-options', 'manual-availability')
```diff
  0xfffffe000a124bb4: add sp, sp, #0x60
- 0xfffffe000a124bb8: retabsppc 0xfffffe000a1246a8
+ 0xfffffe000a124e88: retabsppc 0xfffffe000a124978
```
##### `0xfffffe000a124c60` → `0xfffffe000a124f30` (31 → 31 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a124ca4: add sp, sp, #0x30
- 0xfffffe000a124ca8: retabsppc 0xfffffe000a124c64
+ 0xfffffe000a124f78: retabsppc 0xfffffe000a124f34
```
##### `0xfffffe000a124cdc` → `0xfffffe000a124fac` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a124e08: add sp, sp, #0x50
- 0xfffffe000a124e0c: autibsppc 0xfffffe000a124ce0
+ 0xfffffe000a1250dc: autibsppc 0xfffffe000a124fb0
```
##### `0xfffffe000a124e40` → `0xfffffe000a125110` (45 → 45 instrs)
```diff
  0xfffffe000a124eec: ldp x22, x21, [sp], #0x30
- 0xfffffe000a124ef0: retabsppc 0xfffffe000a124e44
+ 0xfffffe000a1251c0: retabsppc 0xfffffe000a125114
```
##### `0xfffffe000a124ef4` → `0xfffffe000a1251c4` (13 → 13 instrs)
```diff
  0xfffffe000a124f20: ldp x20, x19, [sp], #0x20
- 0xfffffe000a124f24: retabsppc 0xfffffe000a124ef8
+ 0xfffffe000a1251f4: retabsppc 0xfffffe000a1251c8
```
##### `0xfffffe000a124f44` → `0xfffffe000a125214` (39 → 39 instrs)
```diff
  0xfffffe000a124fd4: ldp x22, x21, [sp], #0x30
- 0xfffffe000a124fd8: autibsppc 0xfffffe000a124f44
+ 0xfffffe000a1252a8: autibsppc 0xfffffe000a125214
```
##### `0xfffffe000a124fe0` → `0xfffffe000a1252b0` (60 → 60 instrs)
```diff
  0xfffffe000a1250c8: ldp x22, x21, [sp], #0x30
- 0xfffffe000a1250cc: retabsppc 0xfffffe000a124fe4
+ 0xfffffe000a12539c: retabsppc 0xfffffe000a1252b4
```
##### `0xfffffe000a1250d0` → `0xfffffe000a1253a0` (39 → 39 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a125140: add sp, sp, #0x40
- 0xfffffe000a125144: retabsppc 0xfffffe000a1250d4
+ 0xfffffe000a125414: retabsppc 0xfffffe000a1253a4
```
##### `0xfffffe000a12519c` → `0xfffffe000a12546c` (209 → 209 instrs — refs: 'pt-region-%d', '/IODART.cpp', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a125444: add sp, sp, #0x110
- 0xfffffe000a125448: retabsppc 0xfffffe000a1251a0
+ 0xfffffe000a125718: retabsppc 0xfffffe000a125470
```
##### `0xfffffe000a1254e0` → `0xfffffe000a1257b0` (83 → 83 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a1255f4: add sp, sp, #0x30
- 0xfffffe000a1255f8: retabsppc 0xfffffe000a1254e4
+ 0xfffffe000a1258c8: retabsppc 0xfffffe000a1257b4
```
##### `0xfffffe000a12562c` → `0xfffffe000a1258fc` (77 → 77 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a125704: add sp, sp, #0x70
- 0xfffffe000a125708: retabsppc 0xfffffe000a125630
+ 0xfffffe000a1259d8: retabsppc 0xfffffe000a125900
```
##### `0xfffffe000a125760` → `0xfffffe000a125a30` (109 → 109 instrs — refs: '%s(%d): L%u(%d) page table @ %p:\n', '  %016llx', '%s L%u(%d): %04X:')
```diff
  0xfffffe000a125828: add sp, sp, #0x1a0
- 0xfffffe000a12582c: retabsppc 0xfffffe000a125764
+ 0xfffffe000a125afc: retabsppc 0xfffffe000a125a34
```
##### `0xfffffe000a125914` → `0xfffffe000a125be4` (50 → 50 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a12598c: add sp, sp, #0x30
- 0xfffffe000a125990: retabsppc 0xfffffe000a125918
+ 0xfffffe000a125c60: retabsppc 0xfffffe000a125be8
```
##### `0xfffffe000a1259dc` → `0xfffffe000a125cac` (648 → 648 instrs — refs: 'real-time', 'l%u-tt-%u', '/IODART.cpp')
```diff
  0xfffffe000a126330: add sp, sp, #0x130
- 0xfffffe000a126334: retabsppc 0xfffffe000a1259e0
+ 0xfffffe000a126604: retabsppc 0xfffffe000a125cb0
```
##### `0xfffffe000a126448` → `0xfffffe000a126718` (57 → 57 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a1264dc: add sp, sp, #0x30
- 0xfffffe000a1264e0: retabsppc 0xfffffe000a12644c
+ 0xfffffe000a1267b0: retabsppc 0xfffffe000a12671c
```
##### `0xfffffe000a126578` → `0xfffffe000a126848` (43 → 43 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a1265f8: add sp, sp, #0x40
- 0xfffffe000a1265fc: retabsppc 0xfffffe000a12657c
+ 0xfffffe000a1268cc: retabsppc 0xfffffe000a12684c
```
##### `0xfffffe000a126648` → `0xfffffe000a126918` (42 → 42 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a1266b8: add sp, sp, #0x40
- 0xfffffe000a1266bc: autibsppc 0xfffffe000a12664c
+ 0xfffffe000a12698c: autibsppc 0xfffffe000a12691c
```
##### `0xfffffe000a126b50` → `0xfffffe000a126e20` (40 → 40 instrs)
```diff
  0xfffffe000a126be8: ldp x24, x23, [sp], #0x40
- 0xfffffe000a126bec: retabsppc 0xfffffe000a126b54
+ 0xfffffe000a126ebc: retabsppc 0xfffffe000a126e24
```
##### `0xfffffe000a126c08` → `0xfffffe000a126ed8` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a126d40: add sp, sp, #0x70
- 0xfffffe000a126d44: retabsppc 0xfffffe000a126c0c
+ 0xfffffe000a127014: retabsppc 0xfffffe000a126edc
```
##### `0xfffffe000a126d6c` → `0xfffffe000a12703c` (171 → 171 instrs — refs: '_errorHandlerUnregister', 'IODART', '(%s) %s::%s: client_function=%p,%p clientObject=%p,%p client')
```diff
  0xfffffe000a126fdc: add sp, sp, #0xd0
- 0xfffffe000a126fe0: retabsppc 0xfffffe000a126d70
+ 0xfffffe000a1272b0: retabsppc 0xfffffe000a127040
```
##### `0xfffffe000a127054` → `0xfffffe000a127324` (13 → 13 instrs)
```diff
  0xfffffe000a127080: add sp, sp, #0x20
- 0xfffffe000a127084: retabsppc 0xfffffe000a127058
+ 0xfffffe000a127354: retabsppc 0xfffffe000a127328
```
##### `0xfffffe000a127088` → `0xfffffe000a127358` (19 → 19 instrs)
```diff
  0xfffffe000a1270cc: ldp x20, x19, [sp], #0x20
- 0xfffffe000a1270d0: retabsppc 0xfffffe000a12708c
+ 0xfffffe000a1273a0: retabsppc 0xfffffe000a12735c
```
##### `0xfffffe000a12715c` → `0xfffffe000a12742c` (19 → 19 instrs — refs: 'IODARTMapperNub')
```diff
  0xfffffe000a1271a0: ldp x29, x30, [sp], #0x10
- 0xfffffe000a1271a4: retabsppc 0xfffffe000a127160
+ 0xfffffe000a127474: retabsppc 0xfffffe000a127430
```
##### `0xfffffe000a1271b0` → `0xfffffe000a127480` (14 → 14 instrs)
```diff
  0xfffffe000a1271e0: ldp x29, x30, [sp], #0x10
- 0xfffffe000a1271e4: retabsppc 0xfffffe000a1271b4
+ 0xfffffe000a1274b4: retabsppc 0xfffffe000a127484
```
##### `0xfffffe000a1271e8` → `0xfffffe000a1274b8` (14 → 14 instrs)
```diff
  0xfffffe000a127218: ldp x29, x30, [sp], #0x10
- 0xfffffe000a12721c: retabsppc 0xfffffe000a1271ec
+ 0xfffffe000a1274ec: retabsppc 0xfffffe000a1274bc
```
##### `0xfffffe000a127230` → `0xfffffe000a127500` (15 → 15 instrs)
```diff
  0xfffffe000a127260: ldp x20, x19, [sp], #0x20
- 0xfffffe000a127264: autibsppc 0xfffffe000a127234
+ 0xfffffe000a127534: autibsppc 0xfffffe000a127504
```
##### `0xfffffe000a127294` → `0xfffffe000a127564` (19 → 19 instrs — refs: 'IODARTMapperNub')
```diff
  0xfffffe000a1272d8: ldp x29, x30, [sp], #0x10
- 0xfffffe000a1272dc: retabsppc 0xfffffe000a127298
+ 0xfffffe000a1275ac: retabsppc 0xfffffe000a127568
```
##### `0xfffffe000a1272e0` → `0xfffffe000a1275b0` (27 → 27 instrs)
```diff
  0xfffffe000a127344: ldp x20, x19, [sp], #0x20
- 0xfffffe000a127348: retabsppc 0xfffffe000a1272e4
+ 0xfffffe000a127618: retabsppc 0xfffffe000a1275b4
```
</details>
