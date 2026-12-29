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
| `0xfffffe0008d3c260` | `0xfffffe0008d366e0` | `69 → 69` | `2` | — |
| `0xfffffe0008d3e3d4` | `0xfffffe0008d38854` | `99 → 99` | `2` | `_interruptAction`, `AppleGen3DART`, `(%s) %s::%s: DART interrupt while dirty shutdown is in progress\…`, `(%s) %s::%s: Spurious DART/SMMU interrupt: interrupt index %d\n` |
| `0xfffffe0008d3ec78` | `0xfffffe0008d390f8` | `415 → 415` | `2` | `SMMU`, `DART`, ` after shutdown`, `_fatalException`, +28 more |
| `0xfffffe0008d4053c` | `0xfffffe0008d3a9bc` | `28 → 28` | `2` | — |
| `0xfffffe0008d43cec` | `0xfffffe0008d3e16c` | `698 → 698` | `2` | `AppleHxDARTSPTM.cpp`, `"dart (%s): remapping allowed only for read-only mapping, iova %…`, `"dart (%s): map_idx oob %zu" @%s:%d`, `"dart (%s): pa %#llx len %#lx wraps around" @%s:%d`, +8 more |
| `0xfffffe0008d38b70` | `0xfffffe0008d32ff0` | `19 → 19` | `1` | `AppleGen3DART` |
| `0xfffffe0008d38bc4` | `0xfffffe0008d33044` | `14 → 14` | `1` | — |
| `0xfffffe0008d38bfc` | `0xfffffe0008d3307c` | `14 → 14` | `1` | — |
| `0xfffffe0008d38c44` | `0xfffffe0008d330c4` | `15 → 15` | `1` | — |
| `0xfffffe0008d38ca8` | `0xfffffe0008d33128` | `19 → 19` | `1` | `AppleGen3DART` |
| `0xfffffe0008d38cf4` | `0xfffffe0008d33174` | `27 → 27` | `1` | — |
| `0xfffffe0008d38d74` | `0xfffffe0008d331f4` | `23 → 23` | `1` | — |
| `0xfffffe0008d38dd0` | `0xfffffe0008d33250` | `23 → 23` | `1` | — |
| `0xfffffe0008d38e2c` | `0xfffffe0008d332ac` | `539 → 539` | `1` | `start`, `AppleGen3DART`, `(%s) %s::%s: Full state capture log option ignored -- requires l…`, `dart-id`, +10 more |
| `0xfffffe0008d39698` | `0xfffffe0008d33b18` | `763 → 763` | `1` | `sids`, `bypass`, `bypass-address`, `pio-granularity`, +46 more |
| `0xfffffe0008d3a284` | `0xfffffe0008d34704` | `1295 → 1295` | `1` | `protection-granularity`, `vm-size`, `vm-base`, `vm-alignment`, +20 more |
| `0xfffffe0008d3b6c0` | `0xfffffe0008d35b40` | `74 → 74` | `1` | `_dartSetupInstance`, ` %s completed for %s instance %d`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d3b7e8` | `0xfffffe0008d35c68` | `42 → 42` | `1` | `_smmuSetup`, ` %s completed for %s`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d3b890` | `0xfffffe0008d35d10` | `96 → 96` | `1` | `_smmuSetupInstance`, ` %s completed for %s instance %d`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d3ba10` | `0xfffffe0008d35e90` | `501 → 501` | `1` | `dual-vc-llt-workaround-%d`, `filter-data-instance-%d`, `dapf-instance-%d`, `allow-dram-apf-slices-%d`, +8 more |
| `0xfffffe0008d3c1f8` | `0xfffffe0008d36678` | `26 → 26` | `1` | — |
| `0xfffffe0008d3c374` | `0xfffffe0008d367f4` | `65 → 65` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d3c478` | `0xfffffe0008d368f8` | `29 → 29` | `1` | — |
| `0xfffffe0008d3c4ec` | `0xfffffe0008d3696c` | `50 → 50` | `1` | — |
| `0xfffffe0008d3c5b4` | `0xfffffe0008d36a34` | `80 → 80` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d3c9f4` | `0xfffffe0008d36e74` | `64 → 64` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d3caf4` | `0xfffffe0008d36f74` | `140 → 140` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d3cd24` | `0xfffffe0008d371a4` | `85 → 85` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d3ce78` | `0xfffffe0008d372f8` | `65 → 65` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0008d3cf7c` | `0xfffffe0008d373fc` | `113 → 113` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleGen3DART.cpp`, `"%s: failed to create dynamic SID %u for mapper %p: 0x%x" @%s:%d` |
| `0xfffffe0008d3d140` | `0xfffffe0008d375c0` | `142 → 142` | `1` | `AppleGen3DART.cpp`, `"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffe0008d3d394` | `0xfffffe0008d37814` | `35 → 35` | `1` | — |
| `0xfffffe0008d3d420` | `0xfffffe0008d378a0` | `23 → 23` | `1` | — |
| `0xfffffe0008d3d47c` | `0xfffffe0008d378fc` | `123 → 123` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d3d668` | `0xfffffe0008d37ae8` | `43 → 43` | `1` | — |
| `0xfffffe0008d3d714` | `0xfffffe0008d37b94` | `26 → 26` | `1` | — |
| `0xfffffe0008d3d77c` | `0xfffffe0008d37bfc` | `143 → 143` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0008d3da18` | `0xfffffe0008d37e98` | `176 → 176` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0008d3dcd8` | `0xfffffe0008d38158` | `190 → 190` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleGen3DART.cpp`, `(%s) %s:%u: VERIFY failed`, +2 more |
| `0xfffffe0008d3dfd0` | `0xfffffe0008d38450` | `109 → 109` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0008d3e184` | `0xfffffe0008d38604` | `65 → 65` | `1` | — |
| `0xfffffe0008d3e2a8` | `0xfffffe0008d38728` | `75 → 75` | `1` | `%s-%d`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d3e568` | `0xfffffe0008d389e8` | `62 → 62` | `1` | — |
| `0xfffffe0008d3e660` | `0xfffffe0008d38ae0` | `114 → 114` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleGen3DART.cpp`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0008d3e828` | `0xfffffe0008d38ca8` | `215 → 215` | `1` | `AppleGen3DART.cpp`, `"%s (%p): Segment table changed: md %p page %#x segmentRefs[%#ll…`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffe0008d3eb8c` | `0xfffffe0008d3900c` | `59 → 59` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d3f2f4` | `0xfffffe0008d39774` | `255 → 255` | `1` | `read`, `write`, ` after shutdown`, ` when unavailable`, +11 more |
| `0xfffffe0008d3f730` | `0xfffffe0008d39bb0` | `304 → 304` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d3fbf0` | `0xfffffe0008d3a070` | `231 → 231` | `1` | — |
| `0xfffffe0008d3ff8c` | `0xfffffe0008d3a40c` | `55 → 55` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d40068` | `0xfffffe0008d3a4e8` | `55 → 55` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d40144` | `0xfffffe0008d3a5c4` | `175 → 175` | `1` | `_handleInterrupt`, `AppleGen3DART`, `(%s) %s::%s: DART interrupt while disabled by the client\n` |
| `0xfffffe0008d4040c` | `0xfffffe0008d3a88c` | `29 → 29` | `1` | — |
| `0xfffffe0008d40480` | `0xfffffe0008d3a900` | `47 → 47` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d405ac` | `0xfffffe0008d3aa2c` | `97 → 97` | `1` | — |
| `0xfffffe0008d40740` | `0xfffffe0008d3abc0` | `123 → 123` | `1` | — |
| `0xfffffe0008d4092c` | `0xfffffe0008d3adac` | `86 → 86` | `1` | — |
| `0xfffffe0008d40a84` | `0xfffffe0008d3af04` | `644 → 644` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d4149c` | `0xfffffe0008d3b91c` | `170 → 170` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleGen3DART.cpp` |
| `0xfffffe0008d41744` | `0xfffffe0008d3bbc4` | `44 → 44` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| … | … | … | … | _33 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 93)</i></summary>

##### `0xfffffe0008d3c260` → `0xfffffe0008d366e0` (69 → 69 instrs)
```diff
  0xfffffe0008d3c2ac: ldp x22, x21, [sp], #0x30
- 0xfffffe0008d3c2b0: autibsppc 0xfffffe0008d3c264
+ 0xfffffe0008d36730: autibsppc 0xfffffe0008d366e4
  0xfffffe0008d3c364: ldp x22, x21, [sp], #0x30
- 0xfffffe0008d3c368: retabsppc 0xfffffe0008d3c264
+ 0xfffffe0008d367e8: retabsppc 0xfffffe0008d366e4
```
##### `0xfffffe0008d3e3d4` → `0xfffffe0008d38854` (99 → 99 instrs — refs: '_interruptAction', 'AppleGen3DART', '(%s) %s::%s: DART interrupt while dirty shutdown is in progr')
```diff
  0xfffffe0008d3e4fc: add sp, sp, #0x50
- 0xfffffe0008d3e500: retabsppc 0xfffffe0008d3e3d8
+ 0xfffffe0008d38980: retabsppc 0xfffffe0008d38858
  0xfffffe0008d3e548: add sp, sp, #0x50
- 0xfffffe0008d3e54c: autibsppc 0xfffffe0008d3e3d8
+ 0xfffffe0008d389cc: autibsppc 0xfffffe0008d38858
```
##### `0xfffffe0008d3ec78` → `0xfffffe0008d390f8` (415 → 415 instrs — refs: 'SMMU', 'DART', ' after shutdown')
```diff
  0xfffffe0008d3efa4: add sp, sp, #0xc0
- 0xfffffe0008d3efa8: retabsppc 0xfffffe0008d3ec7c
+ 0xfffffe0008d39428: retabsppc 0xfffffe0008d390fc
  0xfffffe0008d3efdc: ldrsw x16, [x17, x16, lsl #2]
- 0xfffffe0008d3efe0: adr x17, 0xfffffe0008d3efe0
+ 0xfffffe0008d39460: adr x17, 0xfffffe0008d39460
```
##### `0xfffffe0008d4053c` → `0xfffffe0008d3a9bc` (28 → 28 instrs)
```diff
  0xfffffe0008d40594: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d40598: autibsppc 0xfffffe0008d40540
+ 0xfffffe0008d3aa18: autibsppc 0xfffffe0008d3a9c0
  0xfffffe0008d405a4: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d405a8: retabsppc 0xfffffe0008d40540
+ 0xfffffe0008d3aa28: retabsppc 0xfffffe0008d3a9c0
```
##### `0xfffffe0008d43cec` → `0xfffffe0008d3e16c` (698 → 698 instrs — refs: 'AppleHxDARTSPTM.cpp', '"dart (%s): remapping allowed only for read-only mapping, io', '"dart (%s): map_idx oob %zu" @%s:%d')
```diff
  0xfffffe0008d43d48: add sp, sp, #0x140
- 0xfffffe0008d43d4c: autibsppc 0xfffffe0008d43cf0
+ 0xfffffe0008d3e1cc: autibsppc 0xfffffe0008d3e170
  0xfffffe0008d43e18: add sp, sp, #0x140
- 0xfffffe0008d43e1c: retabsppc 0xfffffe0008d43cf0
+ 0xfffffe0008d3e29c: retabsppc 0xfffffe0008d3e170
```
##### `0xfffffe0008d38b70` → `0xfffffe0008d32ff0` (19 → 19 instrs — refs: 'AppleGen3DART')
```diff
  0xfffffe0008d38bb4: ldp x29, x30, [sp], #0x10
- 0xfffffe0008d38bb8: retabsppc 0xfffffe0008d38b74
+ 0xfffffe0008d33038: retabsppc 0xfffffe0008d32ff4
```
##### `0xfffffe0008d38bc4` → `0xfffffe0008d33044` (14 → 14 instrs)
```diff
  0xfffffe0008d38bf4: ldp x29, x30, [sp], #0x10
- 0xfffffe0008d38bf8: retabsppc 0xfffffe0008d38bc8
+ 0xfffffe0008d33078: retabsppc 0xfffffe0008d33048
```
##### `0xfffffe0008d38bfc` → `0xfffffe0008d3307c` (14 → 14 instrs)
```diff
  0xfffffe0008d38c2c: ldp x29, x30, [sp], #0x10
- 0xfffffe0008d38c30: retabsppc 0xfffffe0008d38c00
+ 0xfffffe0008d330b0: retabsppc 0xfffffe0008d33080
```
##### `0xfffffe0008d38c44` → `0xfffffe0008d330c4` (15 → 15 instrs)
```diff
  0xfffffe0008d38c74: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d38c78: autibsppc 0xfffffe0008d38c48
+ 0xfffffe0008d330f8: autibsppc 0xfffffe0008d330c8
```
##### `0xfffffe0008d38ca8` → `0xfffffe0008d33128` (19 → 19 instrs — refs: 'AppleGen3DART')
```diff
  0xfffffe0008d38cec: ldp x29, x30, [sp], #0x10
- 0xfffffe0008d38cf0: retabsppc 0xfffffe0008d38cac
+ 0xfffffe0008d33170: retabsppc 0xfffffe0008d3312c
```
##### `0xfffffe0008d38cf4` → `0xfffffe0008d33174` (27 → 27 instrs)
```diff
  0xfffffe0008d38d58: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d38d5c: retabsppc 0xfffffe0008d38cf8
+ 0xfffffe0008d331dc: retabsppc 0xfffffe0008d33178
```
##### `0xfffffe0008d38d74` → `0xfffffe0008d331f4` (23 → 23 instrs)
```diff
  0xfffffe0008d38dc8: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d38dcc: retabsppc 0xfffffe0008d38d78
+ 0xfffffe0008d3324c: retabsppc 0xfffffe0008d331f8
```
##### `0xfffffe0008d38dd0` → `0xfffffe0008d33250` (23 → 23 instrs)
```diff
  0xfffffe0008d38e24: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d38e28: retabsppc 0xfffffe0008d38dd4
+ 0xfffffe0008d332a8: retabsppc 0xfffffe0008d33254
```
##### `0xfffffe0008d38e2c` → `0xfffffe0008d332ac` (539 → 539 instrs — refs: 'start', 'AppleGen3DART', '(%s) %s::%s: Full state capture log option ignored -- requir')
```diff
  0xfffffe0008d395cc: ldp x28, x27, [sp], #0x60
- 0xfffffe0008d395d0: retabsppc 0xfffffe0008d38e30
+ 0xfffffe0008d33a50: retabsppc 0xfffffe0008d332b0
```
##### `0xfffffe0008d39698` → `0xfffffe0008d33b18` (763 → 763 instrs — refs: 'sids', 'bypass', 'bypass-address')
```diff
  0xfffffe0008d3a1ac: add sp, sp, #0x70
- 0xfffffe0008d3a1b0: retabsppc 0xfffffe0008d3969c
+ 0xfffffe0008d34630: retabsppc 0xfffffe0008d33b1c
```
##### `0xfffffe0008d3a284` → `0xfffffe0008d34704` (1295 → 1295 instrs — refs: 'protection-granularity', 'vm-size', 'vm-base')
```diff
  0xfffffe0008d3b388: add sp, sp, #0x190
- 0xfffffe0008d3b38c: retabsppc 0xfffffe0008d3a288
+ 0xfffffe0008d3580c: retabsppc 0xfffffe0008d34708
```
##### `0xfffffe0008d3b6c0` → `0xfffffe0008d35b40` (74 → 74 instrs — refs: '_dartSetupInstance', ' %s completed for %s instance %d', '/AppleGen3DART.cpp')
```diff
  0xfffffe0008d3b7b0: add sp, sp, #0x50
- 0xfffffe0008d3b7b4: retabsppc 0xfffffe0008d3b6c4
+ 0xfffffe0008d35c34: retabsppc 0xfffffe0008d35b44
```
##### `0xfffffe0008d3b7e8` → `0xfffffe0008d35c68` (42 → 42 instrs — refs: '_smmuSetup', ' %s completed for %s', '/AppleGen3DART.cpp')
```diff
  0xfffffe0008d3b864: add sp, sp, #0x30
- 0xfffffe0008d3b868: retabsppc 0xfffffe0008d3b7ec
+ 0xfffffe0008d35ce8: retabsppc 0xfffffe0008d35c6c
```
##### `0xfffffe0008d3b890` → `0xfffffe0008d35d10` (96 → 96 instrs — refs: '_smmuSetupInstance', ' %s completed for %s instance %d', '/AppleGen3DART.cpp')
```diff
  0xfffffe0008d3b9cc: add sp, sp, #0x60
- 0xfffffe0008d3b9d0: retabsppc 0xfffffe0008d3b894
+ 0xfffffe0008d35e50: retabsppc 0xfffffe0008d35d14
```
##### `0xfffffe0008d3ba10` → `0xfffffe0008d35e90` (501 → 501 instrs — refs: 'dual-vc-llt-workaround-%d', 'filter-data-instance-%d', 'dapf-instance-%d')
```diff
  0xfffffe0008d3c0ac: ldp x28, x27, [sp], #0x60
- 0xfffffe0008d3c0b0: retabsppc 0xfffffe0008d3ba14
+ 0xfffffe0008d36530: retabsppc 0xfffffe0008d35e94
```
##### `0xfffffe0008d3c1f8` → `0xfffffe0008d36678` (26 → 26 instrs)
```diff
  0xfffffe0008d3c254: ldp x22, x21, [sp], #0x30
- 0xfffffe0008d3c258: autibsppc 0xfffffe0008d3c1f8
+ 0xfffffe0008d366d8: autibsppc 0xfffffe0008d36678
```
##### `0xfffffe0008d3c374` → `0xfffffe0008d367f4` (65 → 65 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008d3c440: add sp, sp, #0x50
- 0xfffffe0008d3c444: retabsppc 0xfffffe0008d3c378
+ 0xfffffe0008d368c4: retabsppc 0xfffffe0008d367f8
```
##### `0xfffffe0008d3c478` → `0xfffffe0008d368f8` (29 → 29 instrs)
```diff
  0xfffffe0008d3c4e4: ldp x22, x21, [sp], #0x30
- 0xfffffe0008d3c4e8: retabsppc 0xfffffe0008d3c47c
+ 0xfffffe0008d36968: retabsppc 0xfffffe0008d368fc
```
##### `0xfffffe0008d3c4ec` → `0xfffffe0008d3696c` (50 → 50 instrs)
```diff
  0xfffffe0008d3c5ac: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d3c5b0: retabsppc 0xfffffe0008d3c4f0
+ 0xfffffe0008d36a30: retabsppc 0xfffffe0008d36970
```
##### `0xfffffe0008d3c5b4` → `0xfffffe0008d36a34` (80 → 80 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008d3c6c8: add sp, sp, #0x50
- 0xfffffe0008d3c6cc: retabsppc 0xfffffe0008d3c5b8
+ 0xfffffe0008d36b4c: retabsppc 0xfffffe0008d36a38
```
##### `0xfffffe0008d3c9f4` → `0xfffffe0008d36e74` (64 → 64 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008d3cab0: add sp, sp, #0x60
- 0xfffffe0008d3cab4: retabsppc 0xfffffe0008d3c9f8
+ 0xfffffe0008d36f34: retabsppc 0xfffffe0008d36e78
```
##### `0xfffffe0008d3caf4` → `0xfffffe0008d36f74` (140 → 140 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008d3ccec: add sp, sp, #0x60
- 0xfffffe0008d3ccf0: retabsppc 0xfffffe0008d3caf8
+ 0xfffffe0008d37170: retabsppc 0xfffffe0008d36f78
```
##### `0xfffffe0008d3cd24` → `0xfffffe0008d371a4` (85 → 85 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008d3ce4c: add sp, sp, #0x60
- 0xfffffe0008d3ce50: retabsppc 0xfffffe0008d3cd28
+ 0xfffffe0008d372d0: retabsppc 0xfffffe0008d371a8
```
##### `0xfffffe0008d3ce78` → `0xfffffe0008d372f8` (65 → 65 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0008d3cf20: add sp, sp, #0x50
- 0xfffffe0008d3cf24: retabsppc 0xfffffe0008d3ce7c
+ 0xfffffe0008d373a4: retabsppc 0xfffffe0008d372fc
```
##### `0xfffffe0008d3cf7c` → `0xfffffe0008d373fc` (113 → 113 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleGen3DART.cpp')
```diff
  0xfffffe0008d3d0c8: add sp, sp, #0x60
- 0xfffffe0008d3d0cc: retabsppc 0xfffffe0008d3cf80
+ 0xfffffe0008d3754c: retabsppc 0xfffffe0008d37400
```
##### `0xfffffe0008d3d140` → `0xfffffe0008d375c0` (142 → 142 instrs — refs: 'AppleGen3DART.cpp', '"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d', '/AppleGen3DART.cpp')
```diff
  0xfffffe0008d3d324: add sp, sp, #0x70
- 0xfffffe0008d3d328: retabsppc 0xfffffe0008d3d144
+ 0xfffffe0008d377a8: retabsppc 0xfffffe0008d375c4
```
##### `0xfffffe0008d3d394` → `0xfffffe0008d37814` (35 → 35 instrs)
```diff
  0xfffffe0008d3d418: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d3d41c: retabsppc 0xfffffe0008d3d398
+ 0xfffffe0008d3789c: retabsppc 0xfffffe0008d37818
```
##### `0xfffffe0008d3d420` → `0xfffffe0008d378a0` (23 → 23 instrs)
```diff
  0xfffffe0008d3d470: ldp x22, x21, [sp], #0x30
- 0xfffffe0008d3d474: autibsppc 0xfffffe0008d3d424
+ 0xfffffe0008d378f4: autibsppc 0xfffffe0008d378a4
```
##### `0xfffffe0008d3d47c` → `0xfffffe0008d378fc` (123 → 123 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008d3d63c: add sp, sp, #0x50
- 0xfffffe0008d3d640: retabsppc 0xfffffe0008d3d480
+ 0xfffffe0008d37ac0: retabsppc 0xfffffe0008d37900
```
##### `0xfffffe0008d3d668` → `0xfffffe0008d37ae8` (43 → 43 instrs)
```diff
  0xfffffe0008d3d70c: ldp x24, x23, [sp], #0x40
- 0xfffffe0008d3d710: retabsppc 0xfffffe0008d3d66c
+ 0xfffffe0008d37b90: retabsppc 0xfffffe0008d37aec
```
##### `0xfffffe0008d3d714` → `0xfffffe0008d37b94` (26 → 26 instrs)
```diff
  0xfffffe0008d3d768: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d3d76c: autibsppc 0xfffffe0008d3d718
+ 0xfffffe0008d37bec: autibsppc 0xfffffe0008d37b98
```
##### `0xfffffe0008d3d77c` → `0xfffffe0008d37bfc` (143 → 143 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0008d3d934: add sp, sp, #0x90
- 0xfffffe0008d3d938: retabsppc 0xfffffe0008d3d780
+ 0xfffffe0008d37db8: retabsppc 0xfffffe0008d37c00
```
##### `0xfffffe0008d3da18` → `0xfffffe0008d37e98` (176 → 176 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0008d3dc30: add sp, sp, #0xa0
- 0xfffffe0008d3dc34: retabsppc 0xfffffe0008d3da1c
+ 0xfffffe0008d380b4: retabsppc 0xfffffe0008d37e9c
```
##### `0xfffffe0008d3dcd8` → `0xfffffe0008d38158` (190 → 190 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleGen3DART.cpp')
```diff
  0xfffffe0008d3ded0: add sp, sp, #0xd0
- 0xfffffe0008d3ded4: retabsppc 0xfffffe0008d3dcdc
+ 0xfffffe0008d38354: retabsppc 0xfffffe0008d3815c
```
##### `0xfffffe0008d3dfd0` → `0xfffffe0008d38450` (109 → 109 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0008d3e10c: add sp, sp, #0x60
- 0xfffffe0008d3e110: retabsppc 0xfffffe0008d3dfd4
+ 0xfffffe0008d38590: retabsppc 0xfffffe0008d38454
```
</details>

## `com.apple.driver.AudioSharedDARTMapperProxy` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe0007dc6ff0` → `0xfffffe0007dc1b10`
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
| `0xfffffe000aa38860` | `0xfffffe000aa32d60` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000aa388b4` | `0xfffffe000aa32db4` | `15 → 15` | `1` | — |
| `0xfffffe000aa388f0` | `0xfffffe000aa32df0` | `15 → 15` | `1` | — |
| `0xfffffe000aa3892c` | `0xfffffe000aa32e2c` | `38 → 38` | `1` | — |
| `0xfffffe000aa389c4` | `0xfffffe000aa32ec4` | `38 → 38` | `1` | — |
| `0xfffffe000aa38a5c` | `0xfffffe000aa32f5c` | `15 → 15` | `1` | — |
| `0xfffffe000aa38ac0` | `0xfffffe000aa32fc0` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000aa38b0c` | `0xfffffe000aa3300c` | `28 → 28` | `1` | — |
| `0xfffffe000aa38b90` | `0xfffffe000aa33090` | `24 → 24` | `1` | — |
| `0xfffffe000aa38bf0` | `0xfffffe000aa330f0` | `24 → 24` | `1` | — |
| `0xfffffe000aa38c50` | `0xfffffe000aa33150` | `156 → 156` | `1` | — |
| `0xfffffe000aa38ec0` | `0xfffffe000aa333c0` | `56 → 56` | `1` | — |
| `0xfffffe000aa38fa0` | `0xfffffe000aa334a0` | `106 → 106` | `1` | — |
| `0xfffffe000aa39148` | `0xfffffe000aa33648` | `21 → 21` | `1` | — |
| `0xfffffe000aa391c0` | `0xfffffe000aa336c0` | `21 → 21` | `1` | — |
| `0xfffffe000aa39214` | `0xfffffe000aa33714` | `18 → 18` | `1` | — |
| `0xfffffe000aa3925c` | `0xfffffe000aa3375c` | `15 → 15` | `1` | — |
| `0xfffffe000aa392a0` | `0xfffffe000aa337a0` | `21 → 21` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000aa39304` | `0xfffffe000aa33804` | `7 → 7` | `1` | `/Library/Caches/com.apple.xbs/FC30A6DA-7908-478A-BB11-968B807056…`, `/Library/Caches/com.apple.xbs/2EA5A346-17C9-47F9-B75D-F9CBAF3409…` |
| `0xfffffe000aa39350` | `0xfffffe000aa33850` | `51 → 51` | `1` | — |
| `0xfffffe000aa3941c` | `0xfffffe000aa3391c` | `65 → 65` | `1` | — |
| `0xfffffe000aa3990c` | `0xfffffe000aa33e0c` | `230 → 230` | `1` | — |
| `0xfffffe000aa3a000` | `0xfffffe000aa34500` | `210 → 210` | `1` | — |
| `0xfffffe000aa3a348` | `0xfffffe000aa34848` | `210 → 210` | `1` | — |
| `0xfffffe000aa3a690` | `0xfffffe000aa34b90` | `22 → 22` | `1` | — |
| `0xfffffe000aa3a6e8` | `0xfffffe000aa34be8` | `29 → 29` | `1` | — |
| `0xfffffe000aa3a778` | `0xfffffe000aa34c78` | `11 → 11` | `1` | — |
| `0xfffffe000aa3a7a4` | `0xfffffe000aa34ca4` | `47 → 47` | `1` | — |
| `0xfffffe000aa3a860` | `0xfffffe000aa34d60` | `401 → 401` | `1` | — |
| `0xfffffe000aa3aea4` | `0xfffffe000aa353a4` | `174 → 174` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa3b15c` | `0xfffffe000aa3565c` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa3b3ec` | `0xfffffe000aa358ec` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa3b688` | `0xfffffe000aa35b88` | `139 → 139` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa3b8b4` | `0xfffffe000aa35db4` | `152 → 152` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000aa3bc20` | `0xfffffe000aa36120` | `144 → 144` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa3be60` | `0xfffffe000aa36360` | `163 → 163` | `1` | — |
| `0xfffffe000aa3c0f8` | `0xfffffe000aa365f8` | `95 → 95` | `1` | — |
| `0xfffffe000aa3c274` | `0xfffffe000aa36774` | `115 → 115` | `1` | — |
| `0xfffffe000aa3c44c` | `0xfffffe000aa3694c` | `93 → 93` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa3c5c0` | `0xfffffe000aa36ac0` | `102 → 102` | `1` | — |
| `0xfffffe000aa3c758` | `0xfffffe000aa36c58` | `57 → 57` | `1` | — |
| `0xfffffe000aa3c83c` | `0xfffffe000aa36d3c` | `279 → 279` | `1` | — |
| `0xfffffe000aa3cc98` | `0xfffffe000aa37198` | `136 → 136` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa3ceb8` | `0xfffffe000aa373b8` | `151 → 151` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000aa3d120` | `0xfffffe000aa37620` | `133 → 133` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa3d334` | `0xfffffe000aa37834` | `150 → 150` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000aa3d598` | `0xfffffe000aa37a98` | `64 → 64` | `1` | — |
| `0xfffffe000aa3d698` | `0xfffffe000aa37b98` | `89 → 89` | `1` | — |
| `0xfffffe000aa3d7fc` | `0xfffffe000aa37cfc` | `102 → 102` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa3d994` | `0xfffffe000aa37e94` | `101 → 101` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000aa3dc14` | `0xfffffe000aa38114` | `26 → 26` | `1` | `started` |
| `0xfffffe000aa3dc7c` | `0xfffffe000aa3817c` | `24 → 24` | `1` | `ret = ret == 0 ` |
| `0xfffffe000aa3dcdc` | `0xfffffe000aa381dc` | `25 → 25` | `1` | `ret = ret == 0 ` |
| `0xfffffe000aa3dd40` | `0xfffffe000aa38240` | `26 → 26` | `1` | `!((mExclaveCommsEndpoint) == nullptr)` |
| `0xfffffe000aa3dda8` | `0xfffffe000aa382a8` | `26 → 26` | `1` | `!((mWorkLoop) == nullptr)` |
| `0xfffffe000aa3de10` | `0xfffffe000aa38310` | `26 → 26` | `1` | `!((provider) == nullptr)` |
| `0xfffffe000aa3de78` | `0xfffffe000aa38378` | `26 → 26` | `1` | `ret = ret == 0 ` |
| `0xfffffe000aa3dee0` | `0xfffffe000aa383e0` | `26 → 26` | `1` | `ret = ret == 0 ` |

<details>
<summary><i>View normalized instruction diffs (top 40 of 58)</i></summary>

##### `0xfffffe000aa38860` → `0xfffffe000aa32d60` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000aa388a4: ldp x29, x30, [sp], #0x10
- 0xfffffe000aa388a8: retabsppc 0xfffffe000aa38864
+ 0xfffffe000aa32da8: retabsppc 0xfffffe000aa32d64
```
##### `0xfffffe000aa388b4` → `0xfffffe000aa32db4` (15 → 15 instrs)
```diff
  0xfffffe000aa388e8: ldp x29, x30, [sp], #0x10
- 0xfffffe000aa388ec: retabsppc 0xfffffe000aa388b8
+ 0xfffffe000aa32dec: retabsppc 0xfffffe000aa32db8
```
##### `0xfffffe000aa388f0` → `0xfffffe000aa32df0` (15 → 15 instrs)
```diff
  0xfffffe000aa38924: ldp x29, x30, [sp], #0x10
- 0xfffffe000aa38928: retabsppc 0xfffffe000aa388f4
+ 0xfffffe000aa32e28: retabsppc 0xfffffe000aa32df4
```
##### `0xfffffe000aa3892c` → `0xfffffe000aa32e2c` (38 → 38 instrs)
```diff
  0xfffffe000aa389b8: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa389bc: autibsppc 0xfffffe000aa38930
+ 0xfffffe000aa32ebc: autibsppc 0xfffffe000aa32e30
```
##### `0xfffffe000aa389c4` → `0xfffffe000aa32ec4` (38 → 38 instrs)
```diff
  0xfffffe000aa38a50: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa38a54: autibsppc 0xfffffe000aa389c8
+ 0xfffffe000aa32f54: autibsppc 0xfffffe000aa32ec8
```
##### `0xfffffe000aa38a5c` → `0xfffffe000aa32f5c` (15 → 15 instrs)
```diff
  0xfffffe000aa38a8c: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa38a90: autibsppc 0xfffffe000aa38a60
+ 0xfffffe000aa32f90: autibsppc 0xfffffe000aa32f60
```
##### `0xfffffe000aa38ac0` → `0xfffffe000aa32fc0` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000aa38b04: ldp x29, x30, [sp], #0x10
- 0xfffffe000aa38b08: retabsppc 0xfffffe000aa38ac4
+ 0xfffffe000aa33008: retabsppc 0xfffffe000aa32fc4
```
##### `0xfffffe000aa38b0c` → `0xfffffe000aa3300c` (28 → 28 instrs)
```diff
  0xfffffe000aa38b74: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa38b78: retabsppc 0xfffffe000aa38b10
+ 0xfffffe000aa33078: retabsppc 0xfffffe000aa33010
```
##### `0xfffffe000aa38b90` → `0xfffffe000aa33090` (24 → 24 instrs)
```diff
  0xfffffe000aa38be8: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa38bec: retabsppc 0xfffffe000aa38b94
+ 0xfffffe000aa330ec: retabsppc 0xfffffe000aa33094
```
##### `0xfffffe000aa38bf0` → `0xfffffe000aa330f0` (24 → 24 instrs)
```diff
  0xfffffe000aa38c48: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa38c4c: retabsppc 0xfffffe000aa38bf4
+ 0xfffffe000aa3314c: retabsppc 0xfffffe000aa330f4
```
##### `0xfffffe000aa38c50` → `0xfffffe000aa33150` (156 → 156 instrs)
```diff
  0xfffffe000aa38eb8: add sp, sp, #0x40
- 0xfffffe000aa38ebc: retabsppc 0xfffffe000aa38c54
+ 0xfffffe000aa333bc: retabsppc 0xfffffe000aa33154
```
##### `0xfffffe000aa38ec0` → `0xfffffe000aa333c0` (56 → 56 instrs)
```diff
  0xfffffe000aa38f98: add sp, sp, #0xa0
- 0xfffffe000aa38f9c: retabsppc 0xfffffe000aa38ec4
+ 0xfffffe000aa3349c: retabsppc 0xfffffe000aa333c4
```
##### `0xfffffe000aa38fa0` → `0xfffffe000aa334a0` (106 → 106 instrs)
```diff
  0xfffffe000aa39118: add sp, sp, #0x70
- 0xfffffe000aa3911c: retabsppc 0xfffffe000aa38fa4
+ 0xfffffe000aa3361c: retabsppc 0xfffffe000aa334a4
```
##### `0xfffffe000aa39148` → `0xfffffe000aa33648` (21 → 21 instrs)
```diff
  0xfffffe000aa39194: add sp, sp, #0x30
- 0xfffffe000aa39198: retabsppc 0xfffffe000aa3914c
+ 0xfffffe000aa33698: retabsppc 0xfffffe000aa3364c
```
##### `0xfffffe000aa391c0` → `0xfffffe000aa336c0` (21 → 21 instrs)
```diff
  0xfffffe000aa3920c: add sp, sp, #0x30
- 0xfffffe000aa39210: retabsppc 0xfffffe000aa391c4
+ 0xfffffe000aa33710: retabsppc 0xfffffe000aa336c4
```
##### `0xfffffe000aa39214` → `0xfffffe000aa33714` (18 → 18 instrs)
```diff
  0xfffffe000aa39250: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa39254: autibsppc 0xfffffe000aa39218
+ 0xfffffe000aa33754: autibsppc 0xfffffe000aa33718
```
##### `0xfffffe000aa3925c` → `0xfffffe000aa3375c` (15 → 15 instrs)
```diff
  0xfffffe000aa3928c: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa39290: autibsppc 0xfffffe000aa39260
+ 0xfffffe000aa33790: autibsppc 0xfffffe000aa33760
```
##### `0xfffffe000aa392a0` → `0xfffffe000aa337a0` (21 → 21 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000aa392ec: ldp x29, x30, [sp], #0x10
- 0xfffffe000aa392f0: retabsppc 0xfffffe000aa392a4
+ 0xfffffe000aa337f0: retabsppc 0xfffffe000aa337a4
```
##### `0xfffffe000aa39304` → `0xfffffe000aa33804` (7 → 7 instrs — refs: '/Library/Caches/com.apple.xbs/FC30A6DA-7908-478A-BB11-968B80', '/Library/Caches/com.apple.xbs/2EA5A346-17C9-47F9-B75D-F9CBAF')
```diff
  0xfffffe000aa39308: adrp x8, 0xfffffe0007dc7000
- 0xfffffe000aa3930c: add x8, x8, #0x6ea
+ 0xfffffe000aa3380c: add x8, x8, #0x20a
```
##### `0xfffffe000aa39350` → `0xfffffe000aa33850` (51 → 51 instrs)
```diff
  0xfffffe000aa39410: add sp, sp, #0xf0
- 0xfffffe000aa39414: retabsppc 0xfffffe000aa39354
+ 0xfffffe000aa33914: retabsppc 0xfffffe000aa33854
```
##### `0xfffffe000aa3941c` → `0xfffffe000aa3391c` (65 → 65 instrs)
```diff
  0xfffffe000aa39514: add sp, sp, #0x110
- 0xfffffe000aa39518: retabsppc 0xfffffe000aa39420
+ 0xfffffe000aa33a18: retabsppc 0xfffffe000aa33920
```
##### `0xfffffe000aa3990c` → `0xfffffe000aa33e0c` (230 → 230 instrs)
```diff
  0xfffffe000aa39c94: add sp, sp, #0x150
- 0xfffffe000aa39c98: retabsppc 0xfffffe000aa39910
+ 0xfffffe000aa34198: retabsppc 0xfffffe000aa33e10
```
##### `0xfffffe000aa3a000` → `0xfffffe000aa34500` (210 → 210 instrs)
```diff
  0xfffffe000aa3a338: add sp, sp, #0x130
- 0xfffffe000aa3a33c: retabsppc 0xfffffe000aa3a004
+ 0xfffffe000aa3483c: retabsppc 0xfffffe000aa34504
```
##### `0xfffffe000aa3a348` → `0xfffffe000aa34848` (210 → 210 instrs)
```diff
  0xfffffe000aa3a680: add sp, sp, #0x130
- 0xfffffe000aa3a684: retabsppc 0xfffffe000aa3a34c
+ 0xfffffe000aa34b84: retabsppc 0xfffffe000aa3484c
```
##### `0xfffffe000aa3a690` → `0xfffffe000aa34b90` (22 → 22 instrs)
```diff
  0xfffffe000aa3a6e0: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa3a6e4: retabsppc 0xfffffe000aa3a694
+ 0xfffffe000aa34be4: retabsppc 0xfffffe000aa34b94
```
##### `0xfffffe000aa3a6e8` → `0xfffffe000aa34be8` (29 → 29 instrs)
```diff
  0xfffffe000aa3a754: ldp x22, x21, [sp], #0x30
- 0xfffffe000aa3a758: retabsppc 0xfffffe000aa3a6ec
+ 0xfffffe000aa34c58: retabsppc 0xfffffe000aa34bec
```
##### `0xfffffe000aa3a778` → `0xfffffe000aa34c78` (11 → 11 instrs)
```diff
  0xfffffe000aa3a79c: add sp, sp, #0x20
- 0xfffffe000aa3a7a0: retabsppc 0xfffffe000aa3a77c
+ 0xfffffe000aa34ca0: retabsppc 0xfffffe000aa34c7c
```
##### `0xfffffe000aa3a7a4` → `0xfffffe000aa34ca4` (47 → 47 instrs)
```diff
  0xfffffe000aa3a858: add sp, sp, #0x60
- 0xfffffe000aa3a85c: retabsppc 0xfffffe000aa3a7a8
+ 0xfffffe000aa34d5c: retabsppc 0xfffffe000aa34ca8
```
##### `0xfffffe000aa3a860` → `0xfffffe000aa34d60` (401 → 401 instrs)
```diff
  0xfffffe000aa3ae70: add sp, sp, #0xf0
- 0xfffffe000aa3ae74: retabsppc 0xfffffe000aa3a864
+ 0xfffffe000aa35374: retabsppc 0xfffffe000aa34d64
```
##### `0xfffffe000aa3aea4` → `0xfffffe000aa353a4` (174 → 174 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aa3b130: add sp, sp, #0x60
- 0xfffffe000aa3b134: retabsppc 0xfffffe000aa3aea8
+ 0xfffffe000aa35634: retabsppc 0xfffffe000aa353a8
```
##### `0xfffffe000aa3b15c` → `0xfffffe000aa3565c` (164 → 164 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aa3b3c0: add sp, sp, #0x60
- 0xfffffe000aa3b3c4: retabsppc 0xfffffe000aa3b160
+ 0xfffffe000aa358c4: retabsppc 0xfffffe000aa35660
```
##### `0xfffffe000aa3b3ec` → `0xfffffe000aa358ec` (164 → 164 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aa3b650: add sp, sp, #0x60
- 0xfffffe000aa3b654: retabsppc 0xfffffe000aa3b3f0
+ 0xfffffe000aa35b54: retabsppc 0xfffffe000aa358f0
```
##### `0xfffffe000aa3b688` → `0xfffffe000aa35b88` (139 → 139 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aa3b848: add sp, sp, #0x120
- 0xfffffe000aa3b84c: retabsppc 0xfffffe000aa3b68c
+ 0xfffffe000aa35d4c: retabsppc 0xfffffe000aa35b8c
```
##### `0xfffffe000aa3b8b4` → `0xfffffe000aa35db4` (152 → 152 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffe000aa3bad0: add sp, sp, #0x130
- 0xfffffe000aa3bad4: retabsppc 0xfffffe000aa3b8b8
+ 0xfffffe000aa35fd4: retabsppc 0xfffffe000aa35db8
```
##### `0xfffffe000aa3bc20` → `0xfffffe000aa36120` (144 → 144 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aa3be24: add sp, sp, #0x120
- 0xfffffe000aa3be28: retabsppc 0xfffffe000aa3bc24
+ 0xfffffe000aa36328: retabsppc 0xfffffe000aa36124
```
##### `0xfffffe000aa3be60` → `0xfffffe000aa36360` (163 → 163 instrs)
```diff
  0xfffffe000aa3c0c8: add sp, sp, #0x140
- 0xfffffe000aa3c0cc: retabsppc 0xfffffe000aa3be64
+ 0xfffffe000aa365cc: retabsppc 0xfffffe000aa36364
```
##### `0xfffffe000aa3c0f8` → `0xfffffe000aa365f8` (95 → 95 instrs)
```diff
  0xfffffe000aa3c260: add sp, sp, #0xf0
- 0xfffffe000aa3c264: retabsppc 0xfffffe000aa3c0fc
+ 0xfffffe000aa36764: retabsppc 0xfffffe000aa365fc
```
##### `0xfffffe000aa3c274` → `0xfffffe000aa36774` (115 → 115 instrs)
```diff
  0xfffffe000aa3c434: add sp, sp, #0x160
- 0xfffffe000aa3c438: retabsppc 0xfffffe000aa3c278
+ 0xfffffe000aa36938: retabsppc 0xfffffe000aa36778
```
##### `0xfffffe000aa3c44c` → `0xfffffe000aa3694c` (93 → 93 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aa3c594: add sp, sp, #0x120
- 0xfffffe000aa3c598: retabsppc 0xfffffe000aa3c450
+ 0xfffffe000aa36a98: retabsppc 0xfffffe000aa36950
```
##### `0xfffffe000aa3c5c0` → `0xfffffe000aa36ac0` (102 → 102 instrs)
```diff
  0xfffffe000aa3c744: add sp, sp, #0x110
- 0xfffffe000aa3c748: retabsppc 0xfffffe000aa3c5c4
+ 0xfffffe000aa36c48: retabsppc 0xfffffe000aa36ac4
```
</details>

## `com.apple.driver.IODARTFamily` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe00079e2720` → `0xfffffe00079de200`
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
| `0xfffffe000a1269c0` | `0xfffffe000a120ec0` | `280 → 280` | `7` | — |
| `0xfffffe000a1316d4` | `0xfffffe000a12bbd4` | `375 → 375` | `4` | `callPlatformFunction`, `IODARTMapper`, `(%s) %s::%s: passed object %p is not IODARTVMAllocator\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a127860` | `0xfffffe000a121d60` | `30 → 30` | `2` | — |
| `0xfffffe000a12c890` | `0xfffffe000a126d90` | `95 → 95` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a12ce44` | `0xfffffe000a127344` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a12cec8` | `0xfffffe000a1273c8` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a12d3d4` | `0xfffffe000a1278d4` | `78 → 78` | `2` | `_iomdCacheReclaimStop`, `IODARTMapper`, `(%s) %s::%s: result=%d,_reclaimScheduled=%d\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a12f990` | `0xfffffe000a129e90` | `112 → 112` | `2` | `_iovmFree`, `IODARTMapper`, `(%s) %s::%s: free request at 0x%08x has different number of clie…`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a135eb4` | `0xfffffe000a1303b4` | `388 → 388` | `2` | `retrieveVMLimits`, `externalMethod`, `IODARTMapperClient`, `(%s) %s::%s: GetAllocations: no structure or descriptor\n` |
| `0xfffffe000a124840` | `0xfffffe000a11ed40` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a124894` | `0xfffffe000a11ed94` | `17 → 17` | `1` | `dead-mappings` |
| `0xfffffe000a1248f0` | `0xfffffe000a11edf0` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a124974` | `0xfffffe000a11ee74` | `367 → 367` | `1` | `dart-options`, `smmu-options`, `manual-availability`, `relaxed-rw-protections`, +12 more |
| `0xfffffe000a124f30` | `0xfffffe000a11f430` | `31 → 31` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a124fac` | `0xfffffe000a11f4ac` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a125110` | `0xfffffe000a11f610` | `45 → 45` | `1` | — |
| `0xfffffe000a1251c4` | `0xfffffe000a11f6c4` | `13 → 13` | `1` | — |
| `0xfffffe000a125214` | `0xfffffe000a11f714` | `39 → 39` | `1` | — |
| `0xfffffe000a1252b0` | `0xfffffe000a11f7b0` | `60 → 60` | `1` | — |
| `0xfffffe000a1253a0` | `0xfffffe000a11f8a0` | `39 → 39` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a12546c` | `0xfffffe000a11f96c` | `209 → 209` | `1` | `pt-region-%d`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a1257b0` | `0xfffffe000a11fcb0` | `83 → 83` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a1258fc` | `0xfffffe000a11fdfc` | `77 → 77` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a125a30` | `0xfffffe000a11ff30` | `109 → 109` | `1` | `%s(%d): L%u(%d) page table @ %p:\n`, `  %016llx`, `%s L%u(%d): %04X:`, `%s\n` |
| `0xfffffe000a125be4` | `0xfffffe000a1200e4` | `50 → 50` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a125cac` | `0xfffffe000a1201ac` | `648 → 648` | `1` | `real-time`, `l%u-tt-%u`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, +3 more |
| `0xfffffe000a126718` | `0xfffffe000a120c18` | `57 → 57` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a126848` | `0xfffffe000a120d48` | `43 → 43` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a126918` | `0xfffffe000a120e18` | `42 → 42` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a126e20` | `0xfffffe000a121320` | `40 → 40` | `1` | — |
| `0xfffffe000a126ed8` | `0xfffffe000a1213d8` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a12703c` | `0xfffffe000a12153c` | `171 → 171` | `1` | `_errorHandlerUnregister`, `IODART`, `(%s) %s::%s: client_function=%p,%p clientObject=%p,%p clientOpti…`, `/IODART.cpp`, +1 more |
| `0xfffffe000a127324` | `0xfffffe000a121824` | `13 → 13` | `1` | — |
| `0xfffffe000a127358` | `0xfffffe000a121858` | `19 → 19` | `1` | — |
| `0xfffffe000a12742c` | `0xfffffe000a12192c` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a127480` | `0xfffffe000a121980` | `14 → 14` | `1` | — |
| `0xfffffe000a1274b8` | `0xfffffe000a1219b8` | `14 → 14` | `1` | — |
| `0xfffffe000a127500` | `0xfffffe000a121a00` | `15 → 15` | `1` | — |
| `0xfffffe000a127564` | `0xfffffe000a121a64` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a1275b0` | `0xfffffe000a121ab0` | `27 → 27` | `1` | — |
| `0xfffffe000a127630` | `0xfffffe000a121b30` | `23 → 23` | `1` | — |
| `0xfffffe000a12768c` | `0xfffffe000a121b8c` | `23 → 23` | `1` | — |
| `0xfffffe000a1276e8` | `0xfffffe000a121be8` | `27 → 27` | `1` | — |
| `0xfffffe000a127754` | `0xfffffe000a121c54` | `45 → 45` | `1` | — |
| `0xfffffe000a127808` | `0xfffffe000a121d08` | `22 → 22` | `1` | — |
| `0xfffffe000a1279a8` | `0xfffffe000a121ea8` | `38 → 38` | `1` | `IODART`, `IODARTMapperNub` |
| `0xfffffe000a127a40` | `0xfffffe000a121f40` | `12 → 12` | `1` | — |
| `0xfffffe000a127a8c` | `0xfffffe000a121f8c` | `19 → 19` | `1` | `IODARTClient` |
| `0xfffffe000a127ae0` | `0xfffffe000a121fe0` | `14 → 14` | `1` | — |
| `0xfffffe000a127b18` | `0xfffffe000a122018` | `14 → 14` | `1` | — |
| `0xfffffe000a127b60` | `0xfffffe000a122060` | `15 → 15` | `1` | — |
| `0xfffffe000a127bc4` | `0xfffffe000a1220c4` | `19 → 19` | `1` | `IODARTClient` |
| `0xfffffe000a127c10` | `0xfffffe000a122110` | `27 → 27` | `1` | — |
| `0xfffffe000a127c90` | `0xfffffe000a122190` | `23 → 23` | `1` | — |
| `0xfffffe000a127cec` | `0xfffffe000a1221ec` | `23 → 23` | `1` | — |
| `0xfffffe000a127d50` | `0xfffffe000a122250` | `33 → 33` | `1` | — |
| `0xfffffe000a127dd4` | `0xfffffe000a1222d4` | `77 → 77` | `1` | `destroyMapper` |
| `0xfffffe000a127f08` | `0xfffffe000a122408` | `32 → 32` | `1` | — |
| `0xfffffe000a127f88` | `0xfffffe000a122488` | `96 → 96` | `1` | `_mapClientBuffer`, `IODARTClient`, `(%s) %s::%s: descriptor map failed\n`, `/IODARTClient.cpp`, +1 more |
| `0xfffffe000a128108` | `0xfffffe000a122608` | `62 → 62` | `1` | — |
| … | … | … | … | _154 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 214)</i></summary>

##### `0xfffffe000a1269c0` → `0xfffffe000a120ec0` (280 → 280 instrs)
```diff
  0xfffffe000a126a6c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a126a70: autibsppc 0xfffffe000a1269c4
+ 0xfffffe000a120f70: autibsppc 0xfffffe000a120ec4
  0xfffffe000a126ab8: ldp x26, x25, [sp], #0x50
- 0xfffffe000a126abc: autibsppc 0xfffffe000a1269c4
+ 0xfffffe000a120fbc: autibsppc 0xfffffe000a120ec4
  0xfffffe000a126af0: ldp x26, x25, [sp], #0x50
- 0xfffffe000a126af4: retabsppc 0xfffffe000a1269c4
+ 0xfffffe000a120ff4: retabsppc 0xfffffe000a120ec4
  0xfffffe000a126bdc: ldp x26, x25, [sp], #0x50
- 0xfffffe000a126be0: autibsppc 0xfffffe000a1269c4
+ 0xfffffe000a1210e0: autibsppc 0xfffffe000a120ec4
  0xfffffe000a126cb0: ldp x26, x25, [sp], #0x50
- 0xfffffe000a126cb4: autibsppc 0xfffffe000a1269c4
+ 0xfffffe000a1211b4: autibsppc 0xfffffe000a120ec4
  0xfffffe000a126d58: ldp x26, x25, [sp], #0x50
- 0xfffffe000a126d5c: autibsppc 0xfffffe000a1269c4
+ 0xfffffe000a12125c: autibsppc 0xfffffe000a120ec4
  0xfffffe000a126e0c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a126e10: autibsppc 0xfffffe000a1269c4
+ 0xfffffe000a121310: autibsppc 0xfffffe000a120ec4
```
##### `0xfffffe000a1316d4` → `0xfffffe000a12bbd4` (375 → 375 instrs — refs: 'callPlatformFunction', 'IODARTMapper', '(%s) %s::%s: passed object %p is not IODARTVMAllocator\n')
```diff
  0xfffffe000a131938: add sp, sp, #0x90
- 0xfffffe000a13193c: autibsppc 0xfffffe000a1316d8
+ 0xfffffe000a12be3c: autibsppc 0xfffffe000a12bbd8
  0xfffffe000a1319d0: add sp, sp, #0x90
- 0xfffffe000a1319d4: autibsppc 0xfffffe000a1316d8
+ 0xfffffe000a12bed4: autibsppc 0xfffffe000a12bbd8
  0xfffffe000a131adc: add sp, sp, #0x90
- 0xfffffe000a131ae0: retabsppc 0xfffffe000a1316d8
+ 0xfffffe000a12bfe0: retabsppc 0xfffffe000a12bbd8
  0xfffffe000a131b20: add sp, sp, #0x90
- 0xfffffe000a131b24: autibsppc 0xfffffe000a1316d8
+ 0xfffffe000a12c024: autibsppc 0xfffffe000a12bbd8
```
##### `0xfffffe000a127860` → `0xfffffe000a121d60` (30 → 30 instrs)
```diff
  0xfffffe000a127898: ldp x22, x21, [sp], #0x30
- 0xfffffe000a12789c: retabsppc 0xfffffe000a127864
+ 0xfffffe000a121d9c: retabsppc 0xfffffe000a121d64
  0xfffffe000a1278c4: ldp x22, x21, [sp], #0x30
- 0xfffffe000a1278c8: autibsppc 0xfffffe000a127864
+ 0xfffffe000a121dc8: autibsppc 0xfffffe000a121d64
```
##### `0xfffffe000a12c890` → `0xfffffe000a126d90` (95 → 95 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a12c8dc: add sp, sp, #0x40
- 0xfffffe000a12c8e0: retabsppc 0xfffffe000a12c894
+ 0xfffffe000a126de0: retabsppc 0xfffffe000a126d94
  0xfffffe000a12c9a8: add sp, sp, #0x40
- 0xfffffe000a12c9ac: autibsppc 0xfffffe000a12c894
+ 0xfffffe000a126eac: autibsppc 0xfffffe000a126d94
```
##### `0xfffffe000a12ce44` → `0xfffffe000a127344` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a12ce88: add sp, sp, #0x40
- 0xfffffe000a12ce8c: autibsppc 0xfffffe000a12ce48
+ 0xfffffe000a12738c: autibsppc 0xfffffe000a127348
  0xfffffe000a12ce9c: add sp, sp, #0x40
- 0xfffffe000a12cea0: retabsppc 0xfffffe000a12ce48
+ 0xfffffe000a1273a0: retabsppc 0xfffffe000a127348
```
##### `0xfffffe000a12cec8` → `0xfffffe000a1273c8` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a12cf0c: add sp, sp, #0x40
- 0xfffffe000a12cf10: autibsppc 0xfffffe000a12cecc
+ 0xfffffe000a127410: autibsppc 0xfffffe000a1273cc
  0xfffffe000a12cf20: add sp, sp, #0x40
- 0xfffffe000a12cf24: retabsppc 0xfffffe000a12cecc
+ 0xfffffe000a127424: retabsppc 0xfffffe000a1273cc
```
##### `0xfffffe000a12d3d4` → `0xfffffe000a1278d4` (78 → 78 instrs — refs: '_iomdCacheReclaimStop', 'IODARTMapper', '(%s) %s::%s: result=%d,_reclaimScheduled=%d\n')
```diff
  0xfffffe000a12d49c: add sp, sp, #0x50
- 0xfffffe000a12d4a0: retabsppc 0xfffffe000a12d3d8
+ 0xfffffe000a1279a0: retabsppc 0xfffffe000a1278d8
  0xfffffe000a12d4dc: add sp, sp, #0x50
- 0xfffffe000a12d4e0: autibsppc 0xfffffe000a12d3d8
+ 0xfffffe000a1279e0: autibsppc 0xfffffe000a1278d8
```
##### `0xfffffe000a12f990` → `0xfffffe000a129e90` (112 → 112 instrs — refs: '_iovmFree', 'IODARTMapper', '(%s) %s::%s: free request at 0x%08x has different number of ')
```diff
  0xfffffe000a12fa68: add sp, sp, #0xa0
- 0xfffffe000a12fa6c: autibsppc 0xfffffe000a12f994
+ 0xfffffe000a129f6c: autibsppc 0xfffffe000a129e94
  0xfffffe000a12fb24: add sp, sp, #0xa0
- 0xfffffe000a12fb28: retabsppc 0xfffffe000a12f994
+ 0xfffffe000a12a028: retabsppc 0xfffffe000a129e94
```
##### `0xfffffe000a135eb4` → `0xfffffe000a1303b4` (388 → 388 instrs — refs: 'retrieveVMLimits', 'externalMethod', 'IODARTMapperClient')
```diff
  0xfffffe000a1362d0: add sp, sp, #0xa0
- 0xfffffe000a1362d4: autibsppc 0xfffffe000a135eb8
+ 0xfffffe000a1307d4: autibsppc 0xfffffe000a1303b8
  0xfffffe000a13631c: add sp, sp, #0xa0
- 0xfffffe000a136320: retabsppc 0xfffffe000a135eb8
+ 0xfffffe000a130820: retabsppc 0xfffffe000a1303b8
```
##### `0xfffffe000a124840` → `0xfffffe000a11ed40` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a124884: ldp x29, x30, [sp], #0x10
- 0xfffffe000a124888: retabsppc 0xfffffe000a124844
+ 0xfffffe000a11ed88: retabsppc 0xfffffe000a11ed44
```
##### `0xfffffe000a124894` → `0xfffffe000a11ed94` (17 → 17 instrs — refs: 'dead-mappings')
```diff
  0xfffffe000a1248d0: ldp x29, x30, [sp], #0x10
- 0xfffffe000a1248d4: retabsppc 0xfffffe000a124898
+ 0xfffffe000a11edd4: retabsppc 0xfffffe000a11ed98
```
##### `0xfffffe000a1248f0` → `0xfffffe000a11edf0` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a124934: ldp x29, x30, [sp], #0x10
- 0xfffffe000a124938: retabsppc 0xfffffe000a1248f4
+ 0xfffffe000a11ee38: retabsppc 0xfffffe000a11edf4
```
##### `0xfffffe000a124974` → `0xfffffe000a11ee74` (367 → 367 instrs — refs: 'dart-options', 'smmu-options', 'manual-availability')
```diff
  0xfffffe000a124e84: add sp, sp, #0x60
- 0xfffffe000a124e88: retabsppc 0xfffffe000a124978
+ 0xfffffe000a11f388: retabsppc 0xfffffe000a11ee78
```
##### `0xfffffe000a124f30` → `0xfffffe000a11f430` (31 → 31 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a124f74: add sp, sp, #0x30
- 0xfffffe000a124f78: retabsppc 0xfffffe000a124f34
+ 0xfffffe000a11f478: retabsppc 0xfffffe000a11f434
```
##### `0xfffffe000a124fac` → `0xfffffe000a11f4ac` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a1250d8: add sp, sp, #0x50
- 0xfffffe000a1250dc: autibsppc 0xfffffe000a124fb0
+ 0xfffffe000a11f5dc: autibsppc 0xfffffe000a11f4b0
```
##### `0xfffffe000a125110` → `0xfffffe000a11f610` (45 → 45 instrs)
```diff
  0xfffffe000a1251bc: ldp x22, x21, [sp], #0x30
- 0xfffffe000a1251c0: retabsppc 0xfffffe000a125114
+ 0xfffffe000a11f6c0: retabsppc 0xfffffe000a11f614
```
##### `0xfffffe000a1251c4` → `0xfffffe000a11f6c4` (13 → 13 instrs)
```diff
  0xfffffe000a1251f0: ldp x20, x19, [sp], #0x20
- 0xfffffe000a1251f4: retabsppc 0xfffffe000a1251c8
+ 0xfffffe000a11f6f4: retabsppc 0xfffffe000a11f6c8
```
##### `0xfffffe000a125214` → `0xfffffe000a11f714` (39 → 39 instrs)
```diff
  0xfffffe000a1252a4: ldp x22, x21, [sp], #0x30
- 0xfffffe000a1252a8: autibsppc 0xfffffe000a125214
+ 0xfffffe000a11f7a8: autibsppc 0xfffffe000a11f714
```
##### `0xfffffe000a1252b0` → `0xfffffe000a11f7b0` (60 → 60 instrs)
```diff
  0xfffffe000a125398: ldp x22, x21, [sp], #0x30
- 0xfffffe000a12539c: retabsppc 0xfffffe000a1252b4
+ 0xfffffe000a11f89c: retabsppc 0xfffffe000a11f7b4
```
##### `0xfffffe000a1253a0` → `0xfffffe000a11f8a0` (39 → 39 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a125410: add sp, sp, #0x40
- 0xfffffe000a125414: retabsppc 0xfffffe000a1253a4
+ 0xfffffe000a11f914: retabsppc 0xfffffe000a11f8a4
```
##### `0xfffffe000a12546c` → `0xfffffe000a11f96c` (209 → 209 instrs — refs: 'pt-region-%d', '/IODART.cpp', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a125714: add sp, sp, #0x110
- 0xfffffe000a125718: retabsppc 0xfffffe000a125470
+ 0xfffffe000a11fc18: retabsppc 0xfffffe000a11f970
```
##### `0xfffffe000a1257b0` → `0xfffffe000a11fcb0` (83 → 83 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a1258c4: add sp, sp, #0x30
- 0xfffffe000a1258c8: retabsppc 0xfffffe000a1257b4
+ 0xfffffe000a11fdc8: retabsppc 0xfffffe000a11fcb4
```
##### `0xfffffe000a1258fc` → `0xfffffe000a11fdfc` (77 → 77 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a1259d4: add sp, sp, #0x70
- 0xfffffe000a1259d8: retabsppc 0xfffffe000a125900
+ 0xfffffe000a11fed8: retabsppc 0xfffffe000a11fe00
```
##### `0xfffffe000a125a30` → `0xfffffe000a11ff30` (109 → 109 instrs — refs: '%s(%d): L%u(%d) page table @ %p:\n', '  %016llx', '%s L%u(%d): %04X:')
```diff
  0xfffffe000a125af8: add sp, sp, #0x1a0
- 0xfffffe000a125afc: retabsppc 0xfffffe000a125a34
+ 0xfffffe000a11fffc: retabsppc 0xfffffe000a11ff34
```
##### `0xfffffe000a125be4` → `0xfffffe000a1200e4` (50 → 50 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a125c5c: add sp, sp, #0x30
- 0xfffffe000a125c60: retabsppc 0xfffffe000a125be8
+ 0xfffffe000a120160: retabsppc 0xfffffe000a1200e8
```
##### `0xfffffe000a125cac` → `0xfffffe000a1201ac` (648 → 648 instrs — refs: 'real-time', 'l%u-tt-%u', '/IODART.cpp')
```diff
  0xfffffe000a126600: add sp, sp, #0x130
- 0xfffffe000a126604: retabsppc 0xfffffe000a125cb0
+ 0xfffffe000a120b04: retabsppc 0xfffffe000a1201b0
```
##### `0xfffffe000a126718` → `0xfffffe000a120c18` (57 → 57 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a1267ac: add sp, sp, #0x30
- 0xfffffe000a1267b0: retabsppc 0xfffffe000a12671c
+ 0xfffffe000a120cb0: retabsppc 0xfffffe000a120c1c
```
##### `0xfffffe000a126848` → `0xfffffe000a120d48` (43 → 43 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a1268c8: add sp, sp, #0x40
- 0xfffffe000a1268cc: retabsppc 0xfffffe000a12684c
+ 0xfffffe000a120dcc: retabsppc 0xfffffe000a120d4c
```
##### `0xfffffe000a126918` → `0xfffffe000a120e18` (42 → 42 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a126988: add sp, sp, #0x40
- 0xfffffe000a12698c: autibsppc 0xfffffe000a12691c
+ 0xfffffe000a120e8c: autibsppc 0xfffffe000a120e1c
```
##### `0xfffffe000a126e20` → `0xfffffe000a121320` (40 → 40 instrs)
```diff
  0xfffffe000a126eb8: ldp x24, x23, [sp], #0x40
- 0xfffffe000a126ebc: retabsppc 0xfffffe000a126e24
+ 0xfffffe000a1213bc: retabsppc 0xfffffe000a121324
```
##### `0xfffffe000a126ed8` → `0xfffffe000a1213d8` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a127010: add sp, sp, #0x70
- 0xfffffe000a127014: retabsppc 0xfffffe000a126edc
+ 0xfffffe000a121514: retabsppc 0xfffffe000a1213dc
```
##### `0xfffffe000a12703c` → `0xfffffe000a12153c` (171 → 171 instrs — refs: '_errorHandlerUnregister', 'IODART', '(%s) %s::%s: client_function=%p,%p clientObject=%p,%p client')
```diff
  0xfffffe000a1272ac: add sp, sp, #0xd0
- 0xfffffe000a1272b0: retabsppc 0xfffffe000a127040
+ 0xfffffe000a1217b0: retabsppc 0xfffffe000a121540
```
##### `0xfffffe000a127324` → `0xfffffe000a121824` (13 → 13 instrs)
```diff
  0xfffffe000a127350: add sp, sp, #0x20
- 0xfffffe000a127354: retabsppc 0xfffffe000a127328
+ 0xfffffe000a121854: retabsppc 0xfffffe000a121828
```
##### `0xfffffe000a127358` → `0xfffffe000a121858` (19 → 19 instrs)
```diff
  0xfffffe000a12739c: ldp x20, x19, [sp], #0x20
- 0xfffffe000a1273a0: retabsppc 0xfffffe000a12735c
+ 0xfffffe000a1218a0: retabsppc 0xfffffe000a12185c
```
##### `0xfffffe000a12742c` → `0xfffffe000a12192c` (19 → 19 instrs — refs: 'IODARTMapperNub')
```diff
  0xfffffe000a127470: ldp x29, x30, [sp], #0x10
- 0xfffffe000a127474: retabsppc 0xfffffe000a127430
+ 0xfffffe000a121974: retabsppc 0xfffffe000a121930
```
##### `0xfffffe000a127480` → `0xfffffe000a121980` (14 → 14 instrs)
```diff
  0xfffffe000a1274b0: ldp x29, x30, [sp], #0x10
- 0xfffffe000a1274b4: retabsppc 0xfffffe000a127484
+ 0xfffffe000a1219b4: retabsppc 0xfffffe000a121984
```
##### `0xfffffe000a1274b8` → `0xfffffe000a1219b8` (14 → 14 instrs)
```diff
  0xfffffe000a1274e8: ldp x29, x30, [sp], #0x10
- 0xfffffe000a1274ec: retabsppc 0xfffffe000a1274bc
+ 0xfffffe000a1219ec: retabsppc 0xfffffe000a1219bc
```
##### `0xfffffe000a127500` → `0xfffffe000a121a00` (15 → 15 instrs)
```diff
  0xfffffe000a127530: ldp x20, x19, [sp], #0x20
- 0xfffffe000a127534: autibsppc 0xfffffe000a127504
+ 0xfffffe000a121a34: autibsppc 0xfffffe000a121a04
```
##### `0xfffffe000a127564` → `0xfffffe000a121a64` (19 → 19 instrs — refs: 'IODARTMapperNub')
```diff
  0xfffffe000a1275a8: ldp x29, x30, [sp], #0x10
- 0xfffffe000a1275ac: retabsppc 0xfffffe000a127568
+ 0xfffffe000a121aac: retabsppc 0xfffffe000a121a68
```
##### `0xfffffe000a1275b0` → `0xfffffe000a121ab0` (27 → 27 instrs)
```diff
  0xfffffe000a127614: ldp x20, x19, [sp], #0x20
- 0xfffffe000a127618: retabsppc 0xfffffe000a1275b4
+ 0xfffffe000a121b18: retabsppc 0xfffffe000a121ab4
```
</details>
