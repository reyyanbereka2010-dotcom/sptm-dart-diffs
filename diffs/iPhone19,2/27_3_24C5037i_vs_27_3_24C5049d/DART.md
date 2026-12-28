# DART High-Level Diff: 27.3 beta (24C5037i) → 27.3 beta 2 (24C5049d)

## Kext Overview

| Kext | Status | Functions (Old → New) | Changed / Added / Removed | Strings (+/-) |
| :--- | :--- | :---: | :---: | :---: |
| `com.apple.driver.AppleGen3DART` | `changed` | `187 → 187` | `93 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.AudioSharedDARTMapperProxy` | `changed` | `158 → 157` | `87 / +0 / -1` | `+0 / -0` |
| `com.apple.driver.IODARTFamily` | `changed` | `398 → 398` | `214 / +0 / -0` | `+0 / -0` |

## `com.apple.driver.AppleGen3DART` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe000748c570` → `0xfffffe000747e3d0`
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
| `0xfffffe0008dd2b30` | `0xfffffe0008d3c200` | `69 → 69` | `2` | — |
| `0xfffffe0008dd4ca4` | `0xfffffe0008d3e374` | `99 → 99` | `2` | `_interruptAction`, `AppleGen3DART`, `(%s) %s::%s: DART interrupt while dirty shutdown is in progress\…`, `(%s) %s::%s: Spurious DART/SMMU interrupt: interrupt index %d\n` |
| `0xfffffe0008dd5548` | `0xfffffe0008d3ec18` | `415 → 415` | `2` | `SMMU`, `DART`, ` after shutdown`, `_fatalException`, +28 more |
| `0xfffffe0008dd6e0c` | `0xfffffe0008d404dc` | `28 → 28` | `2` | — |
| `0xfffffe0008dda5bc` | `0xfffffe0008d43c8c` | `698 → 698` | `2` | `AppleHxDARTSPTM.cpp`, `"dart (%s): remapping allowed only for read-only mapping, iova %…`, `"dart (%s): map_idx oob %zu" @%s:%d`, `"dart (%s): pa %#llx len %#lx wraps around" @%s:%d`, +8 more |
| `0xfffffe0008dcf440` | `0xfffffe0008d38b10` | `19 → 19` | `1` | `AppleGen3DART` |
| `0xfffffe0008dcf494` | `0xfffffe0008d38b64` | `14 → 14` | `1` | — |
| `0xfffffe0008dcf4cc` | `0xfffffe0008d38b9c` | `14 → 14` | `1` | — |
| `0xfffffe0008dcf514` | `0xfffffe0008d38be4` | `15 → 15` | `1` | — |
| `0xfffffe0008dcf578` | `0xfffffe0008d38c48` | `19 → 19` | `1` | `AppleGen3DART` |
| `0xfffffe0008dcf5c4` | `0xfffffe0008d38c94` | `27 → 27` | `1` | — |
| `0xfffffe0008dcf644` | `0xfffffe0008d38d14` | `23 → 23` | `1` | — |
| `0xfffffe0008dcf6a0` | `0xfffffe0008d38d70` | `23 → 23` | `1` | — |
| `0xfffffe0008dcf6fc` | `0xfffffe0008d38dcc` | `539 → 539` | `1` | `start`, `AppleGen3DART`, `(%s) %s::%s: Full state capture log option ignored -- requires l…`, `dart-id`, +10 more |
| `0xfffffe0008dcff68` | `0xfffffe0008d39638` | `763 → 763` | `1` | `sids`, `bypass`, `bypass-address`, `pio-granularity`, +46 more |
| `0xfffffe0008dd0b54` | `0xfffffe0008d3a224` | `1295 → 1295` | `1` | `protection-granularity`, `vm-size`, `vm-base`, `vm-alignment`, +20 more |
| `0xfffffe0008dd1f90` | `0xfffffe0008d3b660` | `74 → 74` | `1` | `_dartSetupInstance`, ` %s completed for %s instance %d`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008dd20b8` | `0xfffffe0008d3b788` | `42 → 42` | `1` | `_smmuSetup`, ` %s completed for %s`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008dd2160` | `0xfffffe0008d3b830` | `96 → 96` | `1` | `_smmuSetupInstance`, ` %s completed for %s instance %d`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008dd22e0` | `0xfffffe0008d3b9b0` | `501 → 501` | `1` | `dual-vc-llt-workaround-%d`, `filter-data-instance-%d`, `dapf-instance-%d`, `allow-dram-apf-slices-%d`, +8 more |
| `0xfffffe0008dd2ac8` | `0xfffffe0008d3c198` | `26 → 26` | `1` | — |
| `0xfffffe0008dd2c44` | `0xfffffe0008d3c314` | `65 → 65` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008dd2d48` | `0xfffffe0008d3c418` | `29 → 29` | `1` | — |
| `0xfffffe0008dd2dbc` | `0xfffffe0008d3c48c` | `50 → 50` | `1` | — |
| `0xfffffe0008dd2e84` | `0xfffffe0008d3c554` | `80 → 80` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008dd32c4` | `0xfffffe0008d3c994` | `64 → 64` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008dd33c4` | `0xfffffe0008d3ca94` | `140 → 140` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008dd35f4` | `0xfffffe0008d3ccc4` | `85 → 85` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008dd3748` | `0xfffffe0008d3ce18` | `65 → 65` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0008dd384c` | `0xfffffe0008d3cf1c` | `113 → 113` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleGen3DART.cpp`, `"%s: failed to create dynamic SID %u for mapper %p: 0x%x" @%s:%d` |
| `0xfffffe0008dd3a10` | `0xfffffe0008d3d0e0` | `142 → 142` | `1` | `AppleGen3DART.cpp`, `"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffe0008dd3c64` | `0xfffffe0008d3d334` | `35 → 35` | `1` | — |
| `0xfffffe0008dd3cf0` | `0xfffffe0008d3d3c0` | `23 → 23` | `1` | — |
| `0xfffffe0008dd3d4c` | `0xfffffe0008d3d41c` | `123 → 123` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008dd3f38` | `0xfffffe0008d3d608` | `43 → 43` | `1` | — |
| `0xfffffe0008dd3fe4` | `0xfffffe0008d3d6b4` | `26 → 26` | `1` | — |
| `0xfffffe0008dd404c` | `0xfffffe0008d3d71c` | `143 → 143` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0008dd42e8` | `0xfffffe0008d3d9b8` | `176 → 176` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0008dd45a8` | `0xfffffe0008d3dc78` | `190 → 190` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleGen3DART.cpp`, `(%s) %s:%u: VERIFY failed`, +2 more |
| `0xfffffe0008dd48a0` | `0xfffffe0008d3df70` | `109 → 109` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0008dd4a54` | `0xfffffe0008d3e124` | `65 → 65` | `1` | — |
| `0xfffffe0008dd4b78` | `0xfffffe0008d3e248` | `75 → 75` | `1` | `%s-%d`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008dd4e38` | `0xfffffe0008d3e508` | `62 → 62` | `1` | — |
| `0xfffffe0008dd4f30` | `0xfffffe0008d3e600` | `114 → 114` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleGen3DART.cpp`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0008dd50f8` | `0xfffffe0008d3e7c8` | `215 → 215` | `1` | `AppleGen3DART.cpp`, `"%s (%p): Segment table changed: md %p page %#x segmentRefs[%#ll…`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffe0008dd545c` | `0xfffffe0008d3eb2c` | `59 → 59` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008dd5bc4` | `0xfffffe0008d3f294` | `255 → 255` | `1` | `read`, `write`, ` after shutdown`, ` when unavailable`, +11 more |
| `0xfffffe0008dd6000` | `0xfffffe0008d3f6d0` | `304 → 304` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008dd64c0` | `0xfffffe0008d3fb90` | `231 → 231` | `1` | — |
| `0xfffffe0008dd685c` | `0xfffffe0008d3ff2c` | `55 → 55` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008dd6938` | `0xfffffe0008d40008` | `55 → 55` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008dd6a14` | `0xfffffe0008d400e4` | `175 → 175` | `1` | `_handleInterrupt`, `AppleGen3DART`, `(%s) %s::%s: DART interrupt while disabled by the client\n` |
| `0xfffffe0008dd6cdc` | `0xfffffe0008d403ac` | `29 → 29` | `1` | — |
| `0xfffffe0008dd6d50` | `0xfffffe0008d40420` | `47 → 47` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008dd6e7c` | `0xfffffe0008d4054c` | `97 → 97` | `1` | — |
| `0xfffffe0008dd7010` | `0xfffffe0008d406e0` | `123 → 123` | `1` | — |
| `0xfffffe0008dd71fc` | `0xfffffe0008d408cc` | `86 → 86` | `1` | — |
| `0xfffffe0008dd7354` | `0xfffffe0008d40a24` | `644 → 644` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008dd7d6c` | `0xfffffe0008d4143c` | `170 → 170` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleGen3DART.cpp` |
| `0xfffffe0008dd8014` | `0xfffffe0008d416e4` | `44 → 44` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| … | … | … | … | _33 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 93)</i></summary>

##### `0xfffffe0008dd2b30` → `0xfffffe0008d3c200` (69 → 69 instrs)
```diff
  0xfffffe0008dd2b7c: ldp x22, x21, [sp], #0x30
- 0xfffffe0008dd2b80: autibsppc 0xfffffe0008dd2b34
+ 0xfffffe0008d3c250: autibsppc 0xfffffe0008d3c204
  0xfffffe0008dd2c34: ldp x22, x21, [sp], #0x30
- 0xfffffe0008dd2c38: retabsppc 0xfffffe0008dd2b34
+ 0xfffffe0008d3c308: retabsppc 0xfffffe0008d3c204
```
##### `0xfffffe0008dd4ca4` → `0xfffffe0008d3e374` (99 → 99 instrs — refs: '_interruptAction', 'AppleGen3DART', '(%s) %s::%s: DART interrupt while dirty shutdown is in progr')
```diff
  0xfffffe0008dd4dcc: add sp, sp, #0x50
- 0xfffffe0008dd4dd0: retabsppc 0xfffffe0008dd4ca8
+ 0xfffffe0008d3e4a0: retabsppc 0xfffffe0008d3e378
  0xfffffe0008dd4e18: add sp, sp, #0x50
- 0xfffffe0008dd4e1c: autibsppc 0xfffffe0008dd4ca8
+ 0xfffffe0008d3e4ec: autibsppc 0xfffffe0008d3e378
```
##### `0xfffffe0008dd5548` → `0xfffffe0008d3ec18` (415 → 415 instrs — refs: 'SMMU', 'DART', ' after shutdown')
```diff
  0xfffffe0008dd5874: add sp, sp, #0xc0
- 0xfffffe0008dd5878: retabsppc 0xfffffe0008dd554c
+ 0xfffffe0008d3ef48: retabsppc 0xfffffe0008d3ec1c
  0xfffffe0008dd58ac: ldrsw x16, [x17, x16, lsl #2]
- 0xfffffe0008dd58b0: adr x17, 0xfffffe0008dd58b0
+ 0xfffffe0008d3ef80: adr x17, 0xfffffe0008d3ef80
```
##### `0xfffffe0008dd6e0c` → `0xfffffe0008d404dc` (28 → 28 instrs)
```diff
  0xfffffe0008dd6e64: ldp x20, x19, [sp], #0x20
- 0xfffffe0008dd6e68: autibsppc 0xfffffe0008dd6e10
+ 0xfffffe0008d40538: autibsppc 0xfffffe0008d404e0
  0xfffffe0008dd6e74: ldp x20, x19, [sp], #0x20
- 0xfffffe0008dd6e78: retabsppc 0xfffffe0008dd6e10
+ 0xfffffe0008d40548: retabsppc 0xfffffe0008d404e0
```
##### `0xfffffe0008dda5bc` → `0xfffffe0008d43c8c` (698 → 698 instrs — refs: 'AppleHxDARTSPTM.cpp', '"dart (%s): remapping allowed only for read-only mapping, io', '"dart (%s): map_idx oob %zu" @%s:%d')
```diff
  0xfffffe0008dda618: add sp, sp, #0x140
- 0xfffffe0008dda61c: autibsppc 0xfffffe0008dda5c0
+ 0xfffffe0008d43cec: autibsppc 0xfffffe0008d43c90
  0xfffffe0008dda6e8: add sp, sp, #0x140
- 0xfffffe0008dda6ec: retabsppc 0xfffffe0008dda5c0
+ 0xfffffe0008d43dbc: retabsppc 0xfffffe0008d43c90
```
##### `0xfffffe0008dcf440` → `0xfffffe0008d38b10` (19 → 19 instrs — refs: 'AppleGen3DART')
```diff
  0xfffffe0008dcf484: ldp x29, x30, [sp], #0x10
- 0xfffffe0008dcf488: retabsppc 0xfffffe0008dcf444
+ 0xfffffe0008d38b58: retabsppc 0xfffffe0008d38b14
```
##### `0xfffffe0008dcf494` → `0xfffffe0008d38b64` (14 → 14 instrs)
```diff
  0xfffffe0008dcf4c4: ldp x29, x30, [sp], #0x10
- 0xfffffe0008dcf4c8: retabsppc 0xfffffe0008dcf498
+ 0xfffffe0008d38b98: retabsppc 0xfffffe0008d38b68
```
##### `0xfffffe0008dcf4cc` → `0xfffffe0008d38b9c` (14 → 14 instrs)
```diff
  0xfffffe0008dcf4fc: ldp x29, x30, [sp], #0x10
- 0xfffffe0008dcf500: retabsppc 0xfffffe0008dcf4d0
+ 0xfffffe0008d38bd0: retabsppc 0xfffffe0008d38ba0
```
##### `0xfffffe0008dcf514` → `0xfffffe0008d38be4` (15 → 15 instrs)
```diff
  0xfffffe0008dcf544: ldp x20, x19, [sp], #0x20
- 0xfffffe0008dcf548: autibsppc 0xfffffe0008dcf518
+ 0xfffffe0008d38c18: autibsppc 0xfffffe0008d38be8
```
##### `0xfffffe0008dcf578` → `0xfffffe0008d38c48` (19 → 19 instrs — refs: 'AppleGen3DART')
```diff
  0xfffffe0008dcf5bc: ldp x29, x30, [sp], #0x10
- 0xfffffe0008dcf5c0: retabsppc 0xfffffe0008dcf57c
+ 0xfffffe0008d38c90: retabsppc 0xfffffe0008d38c4c
```
##### `0xfffffe0008dcf5c4` → `0xfffffe0008d38c94` (27 → 27 instrs)
```diff
  0xfffffe0008dcf628: ldp x20, x19, [sp], #0x20
- 0xfffffe0008dcf62c: retabsppc 0xfffffe0008dcf5c8
+ 0xfffffe0008d38cfc: retabsppc 0xfffffe0008d38c98
```
##### `0xfffffe0008dcf644` → `0xfffffe0008d38d14` (23 → 23 instrs)
```diff
  0xfffffe0008dcf698: ldp x20, x19, [sp], #0x20
- 0xfffffe0008dcf69c: retabsppc 0xfffffe0008dcf648
+ 0xfffffe0008d38d6c: retabsppc 0xfffffe0008d38d18
```
##### `0xfffffe0008dcf6a0` → `0xfffffe0008d38d70` (23 → 23 instrs)
```diff
  0xfffffe0008dcf6f4: ldp x20, x19, [sp], #0x20
- 0xfffffe0008dcf6f8: retabsppc 0xfffffe0008dcf6a4
+ 0xfffffe0008d38dc8: retabsppc 0xfffffe0008d38d74
```
##### `0xfffffe0008dcf6fc` → `0xfffffe0008d38dcc` (539 → 539 instrs — refs: 'start', 'AppleGen3DART', '(%s) %s::%s: Full state capture log option ignored -- requir')
```diff
  0xfffffe0008dcfe9c: ldp x28, x27, [sp], #0x60
- 0xfffffe0008dcfea0: retabsppc 0xfffffe0008dcf700
+ 0xfffffe0008d39570: retabsppc 0xfffffe0008d38dd0
```
##### `0xfffffe0008dcff68` → `0xfffffe0008d39638` (763 → 763 instrs — refs: 'sids', 'bypass', 'bypass-address')
```diff
  0xfffffe0008dd0a7c: add sp, sp, #0x70
- 0xfffffe0008dd0a80: retabsppc 0xfffffe0008dcff6c
+ 0xfffffe0008d3a150: retabsppc 0xfffffe0008d3963c
```
##### `0xfffffe0008dd0b54` → `0xfffffe0008d3a224` (1295 → 1295 instrs — refs: 'protection-granularity', 'vm-size', 'vm-base')
```diff
  0xfffffe0008dd1c58: add sp, sp, #0x190
- 0xfffffe0008dd1c5c: retabsppc 0xfffffe0008dd0b58
+ 0xfffffe0008d3b32c: retabsppc 0xfffffe0008d3a228
```
##### `0xfffffe0008dd1f90` → `0xfffffe0008d3b660` (74 → 74 instrs — refs: '_dartSetupInstance', ' %s completed for %s instance %d', '/AppleGen3DART.cpp')
```diff
  0xfffffe0008dd2080: add sp, sp, #0x50
- 0xfffffe0008dd2084: retabsppc 0xfffffe0008dd1f94
+ 0xfffffe0008d3b754: retabsppc 0xfffffe0008d3b664
```
##### `0xfffffe0008dd20b8` → `0xfffffe0008d3b788` (42 → 42 instrs — refs: '_smmuSetup', ' %s completed for %s', '/AppleGen3DART.cpp')
```diff
  0xfffffe0008dd2134: add sp, sp, #0x30
- 0xfffffe0008dd2138: retabsppc 0xfffffe0008dd20bc
+ 0xfffffe0008d3b808: retabsppc 0xfffffe0008d3b78c
```
##### `0xfffffe0008dd2160` → `0xfffffe0008d3b830` (96 → 96 instrs — refs: '_smmuSetupInstance', ' %s completed for %s instance %d', '/AppleGen3DART.cpp')
```diff
  0xfffffe0008dd229c: add sp, sp, #0x60
- 0xfffffe0008dd22a0: retabsppc 0xfffffe0008dd2164
+ 0xfffffe0008d3b970: retabsppc 0xfffffe0008d3b834
```
##### `0xfffffe0008dd22e0` → `0xfffffe0008d3b9b0` (501 → 501 instrs — refs: 'dual-vc-llt-workaround-%d', 'filter-data-instance-%d', 'dapf-instance-%d')
```diff
  0xfffffe0008dd297c: ldp x28, x27, [sp], #0x60
- 0xfffffe0008dd2980: retabsppc 0xfffffe0008dd22e4
+ 0xfffffe0008d3c050: retabsppc 0xfffffe0008d3b9b4
```
##### `0xfffffe0008dd2ac8` → `0xfffffe0008d3c198` (26 → 26 instrs)
```diff
  0xfffffe0008dd2b24: ldp x22, x21, [sp], #0x30
- 0xfffffe0008dd2b28: autibsppc 0xfffffe0008dd2ac8
+ 0xfffffe0008d3c1f8: autibsppc 0xfffffe0008d3c198
```
##### `0xfffffe0008dd2c44` → `0xfffffe0008d3c314` (65 → 65 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008dd2d10: add sp, sp, #0x50
- 0xfffffe0008dd2d14: retabsppc 0xfffffe0008dd2c48
+ 0xfffffe0008d3c3e4: retabsppc 0xfffffe0008d3c318
```
##### `0xfffffe0008dd2d48` → `0xfffffe0008d3c418` (29 → 29 instrs)
```diff
  0xfffffe0008dd2db4: ldp x22, x21, [sp], #0x30
- 0xfffffe0008dd2db8: retabsppc 0xfffffe0008dd2d4c
+ 0xfffffe0008d3c488: retabsppc 0xfffffe0008d3c41c
```
##### `0xfffffe0008dd2dbc` → `0xfffffe0008d3c48c` (50 → 50 instrs)
```diff
  0xfffffe0008dd2e7c: ldp x20, x19, [sp], #0x20
- 0xfffffe0008dd2e80: retabsppc 0xfffffe0008dd2dc0
+ 0xfffffe0008d3c550: retabsppc 0xfffffe0008d3c490
```
##### `0xfffffe0008dd2e84` → `0xfffffe0008d3c554` (80 → 80 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008dd2f98: add sp, sp, #0x50
- 0xfffffe0008dd2f9c: retabsppc 0xfffffe0008dd2e88
+ 0xfffffe0008d3c66c: retabsppc 0xfffffe0008d3c558
```
##### `0xfffffe0008dd32c4` → `0xfffffe0008d3c994` (64 → 64 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008dd3380: add sp, sp, #0x60
- 0xfffffe0008dd3384: retabsppc 0xfffffe0008dd32c8
+ 0xfffffe0008d3ca54: retabsppc 0xfffffe0008d3c998
```
##### `0xfffffe0008dd33c4` → `0xfffffe0008d3ca94` (140 → 140 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008dd35bc: add sp, sp, #0x60
- 0xfffffe0008dd35c0: retabsppc 0xfffffe0008dd33c8
+ 0xfffffe0008d3cc90: retabsppc 0xfffffe0008d3ca98
```
##### `0xfffffe0008dd35f4` → `0xfffffe0008d3ccc4` (85 → 85 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008dd371c: add sp, sp, #0x60
- 0xfffffe0008dd3720: retabsppc 0xfffffe0008dd35f8
+ 0xfffffe0008d3cdf0: retabsppc 0xfffffe0008d3ccc8
```
##### `0xfffffe0008dd3748` → `0xfffffe0008d3ce18` (65 → 65 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0008dd37f0: add sp, sp, #0x50
- 0xfffffe0008dd37f4: retabsppc 0xfffffe0008dd374c
+ 0xfffffe0008d3cec4: retabsppc 0xfffffe0008d3ce1c
```
##### `0xfffffe0008dd384c` → `0xfffffe0008d3cf1c` (113 → 113 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleGen3DART.cpp')
```diff
  0xfffffe0008dd3998: add sp, sp, #0x60
- 0xfffffe0008dd399c: retabsppc 0xfffffe0008dd3850
+ 0xfffffe0008d3d06c: retabsppc 0xfffffe0008d3cf20
```
##### `0xfffffe0008dd3a10` → `0xfffffe0008d3d0e0` (142 → 142 instrs — refs: 'AppleGen3DART.cpp', '"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d', '/AppleGen3DART.cpp')
```diff
  0xfffffe0008dd3bf4: add sp, sp, #0x70
- 0xfffffe0008dd3bf8: retabsppc 0xfffffe0008dd3a14
+ 0xfffffe0008d3d2c8: retabsppc 0xfffffe0008d3d0e4
```
##### `0xfffffe0008dd3c64` → `0xfffffe0008d3d334` (35 → 35 instrs)
```diff
  0xfffffe0008dd3ce8: ldp x20, x19, [sp], #0x20
- 0xfffffe0008dd3cec: retabsppc 0xfffffe0008dd3c68
+ 0xfffffe0008d3d3bc: retabsppc 0xfffffe0008d3d338
```
##### `0xfffffe0008dd3cf0` → `0xfffffe0008d3d3c0` (23 → 23 instrs)
```diff
  0xfffffe0008dd3d40: ldp x22, x21, [sp], #0x30
- 0xfffffe0008dd3d44: autibsppc 0xfffffe0008dd3cf4
+ 0xfffffe0008d3d414: autibsppc 0xfffffe0008d3d3c4
```
##### `0xfffffe0008dd3d4c` → `0xfffffe0008d3d41c` (123 → 123 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008dd3f0c: add sp, sp, #0x50
- 0xfffffe0008dd3f10: retabsppc 0xfffffe0008dd3d50
+ 0xfffffe0008d3d5e0: retabsppc 0xfffffe0008d3d420
```
##### `0xfffffe0008dd3f38` → `0xfffffe0008d3d608` (43 → 43 instrs)
```diff
  0xfffffe0008dd3fdc: ldp x24, x23, [sp], #0x40
- 0xfffffe0008dd3fe0: retabsppc 0xfffffe0008dd3f3c
+ 0xfffffe0008d3d6b0: retabsppc 0xfffffe0008d3d60c
```
##### `0xfffffe0008dd3fe4` → `0xfffffe0008d3d6b4` (26 → 26 instrs)
```diff
  0xfffffe0008dd4038: ldp x20, x19, [sp], #0x20
- 0xfffffe0008dd403c: autibsppc 0xfffffe0008dd3fe8
+ 0xfffffe0008d3d70c: autibsppc 0xfffffe0008d3d6b8
```
##### `0xfffffe0008dd404c` → `0xfffffe0008d3d71c` (143 → 143 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0008dd4204: add sp, sp, #0x90
- 0xfffffe0008dd4208: retabsppc 0xfffffe0008dd4050
+ 0xfffffe0008d3d8d8: retabsppc 0xfffffe0008d3d720
```
##### `0xfffffe0008dd42e8` → `0xfffffe0008d3d9b8` (176 → 176 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0008dd4500: add sp, sp, #0xa0
- 0xfffffe0008dd4504: retabsppc 0xfffffe0008dd42ec
+ 0xfffffe0008d3dbd4: retabsppc 0xfffffe0008d3d9bc
```
##### `0xfffffe0008dd45a8` → `0xfffffe0008d3dc78` (190 → 190 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleGen3DART.cpp')
```diff
  0xfffffe0008dd47a0: add sp, sp, #0xd0
- 0xfffffe0008dd47a4: retabsppc 0xfffffe0008dd45ac
+ 0xfffffe0008d3de74: retabsppc 0xfffffe0008d3dc7c
```
##### `0xfffffe0008dd48a0` → `0xfffffe0008d3df70` (109 → 109 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0008dd49dc: add sp, sp, #0x60
- 0xfffffe0008dd49e0: retabsppc 0xfffffe0008dd48a4
+ 0xfffffe0008d3e0b0: retabsppc 0xfffffe0008d3df74
```
</details>

## `com.apple.driver.AudioSharedDARTMapperProxy` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe0007deda80` → `0xfffffe0007dc6f00`
- **Semantic Strings**: `32` → `32` (+0 / -0)

### Section Deltas

| Section | Old Size | New Size | Delta |
| :--- | ---: | ---: | ---: |
| `__TEXT.__const` | `0x20` (32) | `0x20` (32) | `0` |
| `__TEXT.__cstring` | `0x8e9` (2281) | `0x8e9` (2281) | `0` |
| `__TEXT.__os_log` | `0xf8` (248) | `0xf8` (248) | `0` |
| `__TEXT_EXEC.__text` | `0x5afc` (23292) | `0x5ad8` (23256) | `-36` |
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

- **Functions**: `158` → `157` (`identical=70`, `changed=87`, `added=0`, `removed=1`)

#### Changed Functions

| Old VA | New VA | Instrs (Old → New) | Changed Ops | Referenced Strings |
| :--- | :--- | :---: | ---: | :--- |
| `0xfffffe000ab37724` | `0xfffffe000aa3c34c` | `285 → 279` | `107` | — |
| `0xfffffe000ab34b24` | `0xfffffe000aa397b4` | `208 → 202` | `106` | — |
| `0xfffffe000ab37ddc` | `0xfffffe000aa3c9c8` | `90 → 151` | `61` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000ab38188` | `0xfffffe000aa3ce44` | `89 → 150` | `61` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000ab37b98` | `0xfffffe000aa3c7a8` | `145 → 136` | `30` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000ab37f50` | `0xfffffe000aa3cc30` | `142 → 133` | `30` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000ab356f8` | `0xfffffe000aa3a370` | `407 → 401` | `27` | — |
| `0xfffffe000ab36ad0` | `0xfffffe000aa3b730` | `151 → 144` | `16` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000ab36d2c` | `0xfffffe000aa3b970` | `170 → 163` | `13` | — |
| `0xfffffe000ab35528` | `0xfffffe000aa3a1a0` | `22 → 22` | `5` | — |
| `0xfffffe000ab35580` | `0xfffffe000aa3a1f8` | `29 → 29` | `5` | — |
| `0xfffffe000ab3563c` | `0xfffffe000aa3a2b4` | `47 → 47` | `5` | — |
| `0xfffffe000ab36538` | `0xfffffe000aa3b198` | `139 → 139` | `5` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000ab3855c` | `0xfffffe000aa3d30c` | `102 → 102` | `5` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000ab36764` | `0xfffffe000aa3b3c4` | `152 → 152` | `2` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000ab37334` | `0xfffffe000aa3bf5c` | `93 → 93` | `2` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000ab386f4` | `0xfffffe000aa3d4a4` | `101 → 101` | `2` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000ab336e0` | `0xfffffe000aa38370` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000ab33734` | `0xfffffe000aa383c4` | `15 → 15` | `1` | — |
| `0xfffffe000ab33770` | `0xfffffe000aa38400` | `15 → 15` | `1` | — |
| `0xfffffe000ab337ac` | `0xfffffe000aa3843c` | `38 → 38` | `1` | — |
| `0xfffffe000ab33844` | `0xfffffe000aa384d4` | `38 → 38` | `1` | — |
| `0xfffffe000ab338dc` | `0xfffffe000aa3856c` | `15 → 15` | `1` | — |
| `0xfffffe000ab33940` | `0xfffffe000aa385d0` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000ab3398c` | `0xfffffe000aa3861c` | `28 → 28` | `1` | — |
| `0xfffffe000ab33a10` | `0xfffffe000aa386a0` | `24 → 24` | `1` | — |
| `0xfffffe000ab33a70` | `0xfffffe000aa38700` | `24 → 24` | `1` | — |
| `0xfffffe000ab33ad0` | `0xfffffe000aa38760` | `156 → 156` | `1` | — |
| `0xfffffe000ab33d40` | `0xfffffe000aa389d0` | `56 → 56` | `1` | — |
| `0xfffffe000ab33e20` | `0xfffffe000aa38ab0` | `106 → 106` | `1` | — |
| `0xfffffe000ab33fc8` | `0xfffffe000aa38c58` | `21 → 21` | `1` | — |
| `0xfffffe000ab34040` | `0xfffffe000aa38cd0` | `21 → 21` | `1` | — |
| `0xfffffe000ab34094` | `0xfffffe000aa38d24` | `18 → 18` | `1` | — |
| `0xfffffe000ab340dc` | `0xfffffe000aa38d6c` | `15 → 15` | `1` | — |
| `0xfffffe000ab34120` | `0xfffffe000aa38db0` | `21 → 21` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000ab34184` | `0xfffffe000aa38e14` | `7 → 7` | `1` | `/Library/Caches/com.apple.xbs/3C673598-3FEA-4BC4-8B07-1A4970AAF8…`, `/Library/Caches/com.apple.xbs/86B9E49E-EFB2-46FD-94DF-72AE05725D…` |
| `0xfffffe000ab341d0` | `0xfffffe000aa38e60` | `51 → 51` | `1` | — |
| `0xfffffe000ab3429c` | `0xfffffe000aa38f2c` | `65 → 65` | `1` | — |
| `0xfffffe000ab3478c` | `0xfffffe000aa3941c` | `230 → 230` | `1` | — |
| `0xfffffe000ab34e64` | `0xfffffe000aa39adc` | `13 → 13` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000ab34e98` | `0xfffffe000aa39b10` | `210 → 210` | `1` | — |
| `0xfffffe000ab351e0` | `0xfffffe000aa39e58` | `210 → 210` | `1` | — |
| `0xfffffe000ab35610` | `0xfffffe000aa3a288` | `11 → 11` | `1` | — |
| `0xfffffe000ab35d54` | `0xfffffe000aa3a9b4` | `174 → 174` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000ab3600c` | `0xfffffe000aa3ac6c` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000ab3629c` | `0xfffffe000aa3aefc` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000ab36fe0` | `0xfffffe000aa3bc08` | `95 → 95` | `1` | — |
| `0xfffffe000ab3715c` | `0xfffffe000aa3bd84` | `115 → 115` | `1` | — |
| `0xfffffe000ab374a8` | `0xfffffe000aa3c0d0` | `102 → 102` | `1` | — |
| `0xfffffe000ab37640` | `0xfffffe000aa3c268` | `57 → 57` | `1` | — |
| `0xfffffe000ab382f8` | `0xfffffe000aa3d0a8` | `64 → 64` | `1` | — |
| `0xfffffe000ab383f8` | `0xfffffe000aa3d1a8` | `89 → 89` | `1` | — |
| `0xfffffe000ab38ab8` | `0xfffffe000aa3d724` | `26 → 26` | `1` | `started` |
| `0xfffffe000ab38b20` | `0xfffffe000aa3d78c` | `24 → 24` | `1` | `ret = ret == 0 ` |
| `0xfffffe000ab38b80` | `0xfffffe000aa3d7ec` | `25 → 25` | `1` | `ret = ret == 0 ` |
| `0xfffffe000ab38be4` | `0xfffffe000aa3d850` | `26 → 26` | `1` | `!((mExclaveCommsEndpoint) == nullptr)` |
| `0xfffffe000ab38c4c` | `0xfffffe000aa3d8b8` | `26 → 26` | `1` | `!((mWorkLoop) == nullptr)` |
| `0xfffffe000ab38cb4` | `0xfffffe000aa3d920` | `26 → 26` | `1` | `!((provider) == nullptr)` |
| `0xfffffe000ab38d1c` | `0xfffffe000aa3d988` | `26 → 26` | `1` | `ret = ret == 0 ` |
| `0xfffffe000ab38d84` | `0xfffffe000aa3d9f0` | `26 → 26` | `1` | `ret = ret == 0 ` |
| … | … | … | … | _27 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 87)</i></summary>

##### `0xfffffe000ab37724` → `0xfffffe000aa3c34c` (285 → 279 instrs)
```diff
  0xfffffe000ab37798: mov x20, x0
- 0xfffffe000ab3779c: cbnz w0, 0xfffffe000ab37b5c
+ 0xfffffe000aa3c3c4: cbnz w0, 0xfffffe000aa3c76c
  0xfffffe000ab377d0: ldr w8, [sp]
- 0xfffffe000ab377d4: mov w9, #0x7472
+ 0xfffffe000aa3c3fc: mov w9, #0x6168
  0xfffffe000ab377dc: cmp w8, w9
- 0xfffffe000ab377e0: b.gt 0xfffffe000ab37840
- 0xfffffe000ab377e4: mov w9, #0x6b43
+ 0xfffffe000aa3c408: b.le 0xfffffe000aa3c470
+ 0xfffffe000aa3c40c: mov w9, #0x736f
+ 0xfffffe000aa3c410: movk w9, #0x7364, lsl #16
+ 0xfffffe000aa3c414: cmp w8, w9
+ 0xfffffe000aa3c418: b.le 0xfffffe000aa3c51c
+ 0xfffffe000aa3c41c: mov w9, #0x6460
+ 0xfffffe000aa3c420: movk w9, #0x736e, lsl #16
+ 0xfffffe000aa3c424: cmp w8, w9
+ 0xfffffe000aa3c428: b.le 0xfffffe000aa3c5dc
+ 0xfffffe000aa3c42c: mov w9, #0x7663
+ 0xfffffe000aa3c430: movk w9, #0x7370, lsl #16
+ 0xfffffe000aa3c434: cmp w8, w9
+ 0xfffffe000aa3c438: b.gt 0xfffffe000aa3c6fc
+ 0xfffffe000aa3c43c: mov w9, #0x94bc
+ 0xfffffe000aa3c440: movk w9, #0x8c8f, lsl #16
+ 0xfffffe000aa3c444: add w9, w8, w9
+ 0xfffffe000aa3c448: cmp w9, #0xe
+ 0xfffffe000aa3c44c: b.hi 0xfffffe000aa3c464
+ 0xfffffe000aa3c450: mov w10, #0x1
+ 0xfffffe000aa3c454: lsl w9, w10, w9
+ 0xfffffe000aa3c458: mov w10, #0x4801
+ 0xfffffe000aa3c45c: tst w9, w10
+ 0xfffffe000aa3c460: b.ne 0xfffffe000aa3c71c
+ 0xfffffe000aa3c464: mov w9, #0x6461
+ 0xfffffe000aa3c468: movk w9, #0x736e, lsl #16
+ 0xfffffe000aa3c46c: b 0xfffffe000aa3c714
+ 0xfffffe000aa3c470: mov w9, #0x636a
  0xfffffe000ab377ec: cmp w8, w9
- 0xfffffe000ab377f0: b.gt 0xfffffe000ab3789c
+ 0xfffffe000aa3c47c: b.gt 0xfffffe000aa3c4d4
  0xfffffe000ab377fc: cmp w8, w9
- 0xfffffe000ab37800: b.le 0xfffffe000ab37934
- 0xfffffe000ab37804: mov w9, #0x7467
- 0xfffffe000ab37808: movk w9, #0x6578, lsl #16
- 0xfffffe000ab3780c: cmp w8, w9
- 0xfffffe000ab37810: b.gt 0xfffffe000ab37a20
- 0xfffffe000ab37814: mov w9, #0x7078
- 0xfffffe000ab37818: movk w9, #0x6164, lsl #16
- 0xfffffe000ab3781c: cmp w8, w9
- 0xfffffe000ab37820: b.eq 0xfffffe000ab37b0c
- 0xfffffe000ab37824: mov w9, #0x744f
- 0xfffffe000ab37828: movk w9, #0x616c, lsl #16
- 0xfffffe000ab3782c: cmp w8, w9
- 0xfffffe000ab37830: b.eq 0xfffffe000ab37b0c
- 0xfffffe000ab37834: mov w9, #0x6820
- 0xfffffe000ab37838: movk w9, #0x6170, lsl #16
- 0xfffffe000ab3783c: b 0xfffffe000ab37b04
- 0xfffffe000ab37840: mov w9, #0x7268
- 0xfffffe000ab37844: movk w9, #0x7369, lsl #16
- 0xfffffe000ab37848: cmp w8, w9
- 0xfffffe000ab3784c: b.gt 0xfffffe000ab378e8
- 0xfffffe000ab37850: mov w9, #0x7262
- 0xfffffe000ab37854: movk w9, #0x7065, lsl #16
- 0xfffffe000ab37858: cmp w8, w9
- 0xfffffe000ab3785c: b.le 0xfffffe000ab37978
- 0xfffffe000ab37860: mov w9, #0x736f
- 0xfffffe000ab37864: movk w9, #0x7364, lsl #16
- 0xfffffe000ab37868: cmp w8, w9
- 0xfffffe000ab3786c: b.gt 0xfffffe000ab37a4c
- 0xfffffe000ab37870: mov w9, #0x7263
- 0xfffffe000ab37874: movk w9, #0x7065, lsl #16
- 0xfffffe000ab37878: cmp w8, w9
- 0xfffffe000ab3787c: b.eq 0xfffffe000ab37b0c
- 0xfffffe000ab37880: mov w9, #0x6376
- 0xfffffe000ab37884: movk w9, #0x7265, lsl #16
- 0xfffffe000ab37888: cmp w8, w9
- 0xfffffe000ab3788c: b.eq 0xfffffe000ab37b0c
- 0xfffffe000ab37890: mov w9, #0x6641
- 0xfffffe000ab37894: movk w9, #0x7265, lsl #16
- 0xfffffe000ab37898: b 0xfffffe000ab37b04
- 0xfffffe000ab3789c: mov w9, #0x7472
- 0xfffffe000ab378a0: movk w9, #0x6870, lsl #16
- 0xfffffe000ab378a4: cmp w8, w9
- 0xfffffe000ab378a8: b.le 0xfffffe000ab379b4
- 0xfffffe000ab378ac: mov w9, #0x6143
- 0xfffffe000ab378b0: movk w9, #0x6c70, lsl #16
- 0xfffffe000ab378b4: cmp w8, w9
- 0xfffffe000ab378b8: b.gt 0xfffffe000ab37a78
- 0xfffffe000ab378bc: mov w9, #0x7473
- 0xfffffe000ab378c0: movk w9, #0x6870, lsl #16
- 0xfffffe000ab378c4: cmp w8, w9
- 0xfffffe000ab378c8: b.eq 0xfffffe000ab37b0c
- 0xfffffe000ab378cc: mov w9, #0x6920
- 0xfffffe000ab378d0: movk w9, #0x6c61, lsl #16
- 0xfffffe000ab378d4: cmp w8, w9
- 0xfffffe000ab378d8: b.eq 0xfffffe000ab37b0c
- 0xfffffe000ab378dc: mov w9, #0x6f70
- 0xfffffe000ab378e0: movk w9, #0x6c6f, lsl #16
- 0xfffffe000ab378e4: b 0xfffffe000ab37b04
- 0xfffffe000ab378e8: mov w9, #0x7663
- 0xfffffe000ab378ec: movk w9, #0x7370, lsl #16
- 0xfffffe000ab378f0: cmp w8, w9
- 0xfffffe000ab378f4: b.gt 0xfffffe000ab379f0
- 0xfffffe000ab378f8: mov w9, #0x6b43
- 0xfffffe000ab378fc: movk w9, #0x7370, lsl #16
- 0xfffffe000ab37900: cmp w8, w9
- 0xfffffe000ab37904: b.gt 0xfffffe000ab37aa4
- 0xfffffe000ab37908: mov w9, #0x7269
- 0xfffffe000ab3790c: movk w9, #0x7369, lsl #16
- 0xfffffe000ab37910: cmp w8, w9
- 0xfffffe000ab37914: b.eq 0xfffffe000ab37b0c
- 0xfffffe000ab37918: mov w9, #0x6c62
- 0xfffffe000ab3791c: movk w9, #0x736c, lsl #16
- 0xfffffe000ab37920: cmp w8, w9
- 0xfffffe000ab37924: b.eq 0xfffffe000ab37b0c
- 0xfffffe000ab37928: mov w9, #0x6461
- 0xfffffe000ab3792c: movk w9, #0x736e, lsl #16
- 0xfffffe000ab37930: b 0xfffffe000ab37b04
+ 0xfffffe000aa3c48c: b.gt 0xfffffe000aa3c568
  ... (107 changed ops total, truncated)
```
##### `0xfffffe000ab34b24` → `0xfffffe000aa397b4` (208 → 202 instrs)
```diff
  0xfffffe000ab34b24: bti c
- 0xfffffe000ab34b28: mov w8, #0x7472
+ 0xfffffe000aa397b8: mov w8, #0x6168
  0xfffffe000ab34b30: cmp w1, w8
- 0xfffffe000ab34b34: b.gt 0xfffffe000ab34b94
- 0xfffffe000ab34b38: mov w8, #0x6b43
+ 0xfffffe000aa397c4: b.le 0xfffffe000aa3982c
+ 0xfffffe000aa397c8: mov w8, #0x736f
+ 0xfffffe000aa397cc: movk w8, #0x7364, lsl #16
+ 0xfffffe000aa397d0: cmp w1, w8
+ 0xfffffe000aa397d4: b.le 0xfffffe000aa398d8
+ 0xfffffe000aa397d8: mov w8, #0x6460
+ 0xfffffe000aa397dc: movk w8, #0x736e, lsl #16
+ 0xfffffe000aa397e0: cmp w1, w8
+ 0xfffffe000aa397e4: b.le 0xfffffe000aa39998
+ 0xfffffe000aa397e8: mov w8, #0x7663
+ 0xfffffe000aa397ec: movk w8, #0x7370, lsl #16
+ 0xfffffe000aa397f0: cmp w1, w8
+ 0xfffffe000aa397f4: b.gt 0xfffffe000aa39ab8
+ 0xfffffe000aa397f8: mov w8, #0x94bc
+ 0xfffffe000aa397fc: movk w8, #0x8c8f, lsl #16
+ 0xfffffe000aa39800: add w8, w1, w8
+ 0xfffffe000aa39804: cmp w8, #0xe
+ 0xfffffe000aa39808: b.hi 0xfffffe000aa39820
+ 0xfffffe000aa3980c: mov w9, #0x1
+ 0xfffffe000aa39810: lsl w8, w9, w8
+ 0xfffffe000aa39814: mov w9, #0x4801
+ 0xfffffe000aa39818: tst w8, w9
+ 0xfffffe000aa3981c: b.ne 0xfffffe000aa39ad8
+ 0xfffffe000aa39820: mov w8, #0x6461
+ 0xfffffe000aa39824: movk w8, #0x736e, lsl #16
+ 0xfffffe000aa39828: b 0xfffffe000aa39ad0
+ 0xfffffe000aa3982c: mov w8, #0x636a
  0xfffffe000ab34b40: cmp w1, w8
- 0xfffffe000ab34b44: b.gt 0xfffffe000ab34bf0
+ 0xfffffe000aa39838: b.gt 0xfffffe000aa39890
  0xfffffe000ab34b50: cmp w1, w8
- 0xfffffe000ab34b54: b.le 0xfffffe000ab34c88
- 0xfffffe000ab34b58: mov w8, #0x7467
- 0xfffffe000ab34b5c: movk w8, #0x6578, lsl #16
- 0xfffffe000ab34b60: cmp w1, w8
- 0xfffffe000ab34b64: b.gt 0xfffffe000ab34d74
- 0xfffffe000ab34b68: mov w8, #0x7078
- 0xfffffe000ab34b6c: movk w8, #0x6164, lsl #16
- 0xfffffe000ab34b70: cmp w1, w8
- 0xfffffe000ab34b74: b.eq 0xfffffe000ab34e60
- 0xfffffe000ab34b78: mov w8, #0x744f
- 0xfffffe000ab34b7c: movk w8, #0x616c, lsl #16
- 0xfffffe000ab34b80: cmp w1, w8
- 0xfffffe000ab34b84: b.eq 0xfffffe000ab34e60
- 0xfffffe000ab34b88: mov w8, #0x6820
- 0xfffffe000ab34b8c: movk w8, #0x6170, lsl #16
- 0xfffffe000ab34b90: b 0xfffffe000ab34e58
- 0xfffffe000ab34b94: mov w8, #0x7268
- 0xfffffe000ab34b98: movk w8, #0x7369, lsl #16
- 0xfffffe000ab34b9c: cmp w1, w8
- 0xfffffe000ab34ba0: b.gt 0xfffffe000ab34c3c
- 0xfffffe000ab34ba4: mov w8, #0x7262
- 0xfffffe000ab34ba8: movk w8, #0x7065, lsl #16
- 0xfffffe000ab34bac: cmp w1, w8
- 0xfffffe000ab34bb0: b.le 0xfffffe000ab34ccc
- 0xfffffe000ab34bb4: mov w8, #0x736f
- 0xfffffe000ab34bb8: movk w8, #0x7364, lsl #16
- 0xfffffe000ab34bbc: cmp w1, w8
- 0xfffffe000ab34bc0: b.gt 0xfffffe000ab34da0
- 0xfffffe000ab34bc4: mov w8, #0x7263
- 0xfffffe000ab34bc8: movk w8, #0x7065, lsl #16
- 0xfffffe000ab34bcc: cmp w1, w8
- 0xfffffe000ab34bd0: b.eq 0xfffffe000ab34e60
- 0xfffffe000ab34bd4: mov w8, #0x6376
- 0xfffffe000ab34bd8: movk w8, #0x7265, lsl #16
- 0xfffffe000ab34bdc: cmp w1, w8
- 0xfffffe000ab34be0: b.eq 0xfffffe000ab34e60
- 0xfffffe000ab34be4: mov w8, #0x6641
- 0xfffffe000ab34be8: movk w8, #0x7265, lsl #16
- 0xfffffe000ab34bec: b 0xfffffe000ab34e58
- 0xfffffe000ab34bf0: mov w8, #0x7472
- 0xfffffe000ab34bf4: movk w8, #0x6870, lsl #16
- 0xfffffe000ab34bf8: cmp w1, w8
- 0xfffffe000ab34bfc: b.le 0xfffffe000ab34d08
- 0xfffffe000ab34c00: mov w8, #0x6143
- 0xfffffe000ab34c04: movk w8, #0x6c70, lsl #16
- 0xfffffe000ab34c08: cmp w1, w8
- 0xfffffe000ab34c0c: b.gt 0xfffffe000ab34dcc
- 0xfffffe000ab34c10: mov w8, #0x7473
- 0xfffffe000ab34c14: movk w8, #0x6870, lsl #16
- 0xfffffe000ab34c18: cmp w1, w8
- 0xfffffe000ab34c1c: b.eq 0xfffffe000ab34e60
- 0xfffffe000ab34c20: mov w8, #0x6920
- 0xfffffe000ab34c24: movk w8, #0x6c61, lsl #16
- 0xfffffe000ab34c28: cmp w1, w8
- 0xfffffe000ab34c2c: b.eq 0xfffffe000ab34e60
- 0xfffffe000ab34c30: mov w8, #0x6f70
- 0xfffffe000ab34c34: movk w8, #0x6c6f, lsl #16
- 0xfffffe000ab34c38: b 0xfffffe000ab34e58
- 0xfffffe000ab34c3c: mov w8, #0x7663
- 0xfffffe000ab34c40: movk w8, #0x7370, lsl #16
- 0xfffffe000ab34c44: cmp w1, w8
- 0xfffffe000ab34c48: b.gt 0xfffffe000ab34d44
- 0xfffffe000ab34c4c: mov w8, #0x6b43
- 0xfffffe000ab34c50: movk w8, #0x7370, lsl #16
- 0xfffffe000ab34c54: cmp w1, w8
- 0xfffffe000ab34c58: b.gt 0xfffffe000ab34df8
- 0xfffffe000ab34c5c: mov w8, #0x7269
- 0xfffffe000ab34c60: movk w8, #0x7369, lsl #16
- 0xfffffe000ab34c64: cmp w1, w8
- 0xfffffe000ab34c68: b.eq 0xfffffe000ab34e60
- 0xfffffe000ab34c6c: mov w8, #0x6c62
- 0xfffffe000ab34c70: movk w8, #0x736c, lsl #16
- 0xfffffe000ab34c74: cmp w1, w8
- 0xfffffe000ab34c78: b.eq 0xfffffe000ab34e60
- 0xfffffe000ab34c7c: mov w8, #0x6461
- 0xfffffe000ab34c80: movk w8, #0x736e, lsl #16
- 0xfffffe000ab34c84: b 0xfffffe000ab34e58
+ 0xfffffe000aa39848: b.gt 0xfffffe000aa39924
  ... (106 changed ops total, truncated)
```
##### `0xfffffe000ab37ddc` → `0xfffffe000aa3c9c8` (90 → 151 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffe000ab37e50: mov x20, x0
- 0xfffffe000ab37e54: cbnz w0, 0xfffffe000ab37ef0
+ 0xfffffe000aa3ca40: cbnz w0, 0xfffffe000aa3cbc8
  0xfffffe000ab37e9c: bl 0xfffffe000ab394ac
+ 0xfffffe000aa3ca8c: str wzr, [sp, #0x20]
  0xfffffe000ab37ea0: add x0, sp, #0x60
- 0xfffffe000ab37ea4: add x1, x21, #0x14
+ 0xfffffe000aa3ca94: add x1, sp, #0x20
  0xfffffe000ab37ea8: bl 0xfffffe000ab38888
+ 0xfffffe000aa3ca9c: ldr w8, [sp, #0x20]
+ 0xfffffe000aa3caa0: mov w9, #0x4c52
+ 0xfffffe000aa3caa4: movk w9, #0x6164, lsl #16
+ 0xfffffe000aa3caa8: cmp w8, w9
+ 0xfffffe000aa3caac: b.gt 0xfffffe000aa3caf0
+ 0xfffffe000aa3cab0: mov w9, #0x424d
+ 0xfffffe000aa3cab4: movk w9, #0x6164, lsl #16
+ 0xfffffe000aa3cab8: cmp w8, w9
+ 0xfffffe000aa3cabc: b.gt 0xfffffe000aa3cb34
+ 0xfffffe000aa3cac0: mov w9, #0x9cac
+ 0xfffffe000aa3cac4: movk w9, #0x9e9c, lsl #16
+ 0xfffffe000aa3cac8: add w9, w8, w9
+ 0xfffffe000aa3cacc: cmp w9, #0x2
+ 0xfffffe000aa3cad0: b.lo 0xfffffe000aa3cb80
+ 0xfffffe000aa3cad4: mov w9, #0x8fac
+ 0xfffffe000aa3cad8: movk w9, #0x9e9c, lsl #16
+ 0xfffffe000aa3cadc: add w9, w8, w9
+ 0xfffffe000aa3cae0: cmp w9, #0x2
+ 0xfffffe000aa3cae4: b.lo 0xfffffe000aa3cb80
+ 0xfffffe000aa3cae8: cbz w8, 0xfffffe000aa3cb80
+ 0xfffffe000aa3caec: b 0xfffffe000aa3cc1c
+ 0xfffffe000aa3caf0: mov w9, #0x7053
+ 0xfffffe000aa3caf4: movk w9, #0x616f, lsl #16
+ 0xfffffe000aa3caf8: cmp w8, w9
+ 0xfffffe000aa3cafc: b.le 0xfffffe000aa3cb5c
+ 0xfffffe000aa3cb00: mov w9, #0x8fac
+ 0xfffffe000aa3cb04: movk w9, #0x9e90, lsl #16
+ 0xfffffe000aa3cb08: add w9, w8, w9
+ 0xfffffe000aa3cb0c: cmp w9, #0x2
+ 0xfffffe000aa3cb10: b.lo 0xfffffe000aa3cb80
+ 0xfffffe000aa3cb14: mov w9, #0x8bac
+ 0xfffffe000aa3cb18: movk w9, #0x96bd, lsl #16
+ 0xfffffe000aa3cb1c: add w9, w8, w9
+ 0xfffffe000aa3cb20: cmp w9, #0x2
+ 0xfffffe000aa3cb24: b.lo 0xfffffe000aa3cb80
+ 0xfffffe000aa3cb28: mov w9, #0x5641
+ 0xfffffe000aa3cb2c: movk w9, #0x6c63, lsl #16
+ 0xfffffe000aa3cb30: b 0xfffffe000aa3cb78
+ 0xfffffe000aa3cb34: mov w9, #0x424e
+ 0xfffffe000aa3cb38: movk w9, #0x6164, lsl #16
+ 0xfffffe000aa3cb3c: cmp w8, w9
+ 0xfffffe000aa3cb40: b.eq 0xfffffe000aa3cb80
+ 0xfffffe000aa3cb44: mov w9, #0x4253
+ 0xfffffe000aa3cb48: movk w9, #0x6164, lsl #16
+ 0xfffffe000aa3cb4c: cmp w8, w9
+ 0xfffffe000aa3cb50: b.eq 0xfffffe000aa3cb80
+ 0xfffffe000aa3cb54: mov w9, #0x4c4e
+ 0xfffffe000aa3cb58: b 0xfffffe000aa3cb74
+ 0xfffffe000aa3cb5c: mov w9, #0xcdac
+ 0xfffffe000aa3cb60: movk w9, #0x9e90, lsl #16
+ 0xfffffe000aa3cb64: add w9, w8, w9
+ 0xfffffe000aa3cb68: cmp w9, #0x2
+ 0xfffffe000aa3cb6c: b.lo 0xfffffe000aa3cb80
+ 0xfffffe000aa3cb70: mov w9, #0x4c53
+ 0xfffffe000aa3cb74: movk w9, #0x6164, lsl #16
+ 0xfffffe000aa3cb78: cmp w8, w9
+ 0xfffffe000aa3cb7c: b.ne 0xfffffe000aa3cc1c
+ 0xfffffe000aa3cb80: str w8, [sp, #0x54]
  ... (61 changed ops total, truncated)
```
##### `0xfffffe000ab38188` → `0xfffffe000aa3ce44` (89 → 150 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffe000ab381fc: mov x20, x0
- 0xfffffe000ab38200: cbnz w0, 0xfffffe000ab38298
+ 0xfffffe000aa3cebc: cbnz w0, 0xfffffe000aa3d040
  0xfffffe000ab3823c: bl 0xfffffe000ab394ac
+ 0xfffffe000aa3cefc: str wzr, [sp, #0x20]
  0xfffffe000ab38240: add x0, sp, #0x50
- 0xfffffe000ab38244: add x1, x21, #0xc
+ 0xfffffe000aa3cf04: add x1, sp, #0x20
  0xfffffe000ab38248: bl 0xfffffe000ab38888
+ 0xfffffe000aa3cf0c: ldr w8, [sp, #0x20]
+ 0xfffffe000aa3cf10: mov w9, #0x4c52
+ 0xfffffe000aa3cf14: movk w9, #0x6164, lsl #16
+ 0xfffffe000aa3cf18: cmp w8, w9
+ 0xfffffe000aa3cf1c: b.gt 0xfffffe000aa3cf60
+ 0xfffffe000aa3cf20: mov w9, #0x424d
+ 0xfffffe000aa3cf24: movk w9, #0x6164, lsl #16
+ 0xfffffe000aa3cf28: cmp w8, w9
+ 0xfffffe000aa3cf2c: b.gt 0xfffffe000aa3cfa4
+ 0xfffffe000aa3cf30: mov w9, #0x9cac
+ 0xfffffe000aa3cf34: movk w9, #0x9e9c, lsl #16
+ 0xfffffe000aa3cf38: add w9, w8, w9
+ 0xfffffe000aa3cf3c: cmp w9, #0x2
+ 0xfffffe000aa3cf40: b.lo 0xfffffe000aa3cff0
+ 0xfffffe000aa3cf44: mov w9, #0x8fac
+ 0xfffffe000aa3cf48: movk w9, #0x9e9c, lsl #16
+ 0xfffffe000aa3cf4c: add w9, w8, w9
+ 0xfffffe000aa3cf50: cmp w9, #0x2
+ 0xfffffe000aa3cf54: b.lo 0xfffffe000aa3cff0
+ 0xfffffe000aa3cf58: cbz w8, 0xfffffe000aa3cff0
+ 0xfffffe000aa3cf5c: b 0xfffffe000aa3d094
+ 0xfffffe000aa3cf60: mov w9, #0x7053
+ 0xfffffe000aa3cf64: movk w9, #0x616f, lsl #16
+ 0xfffffe000aa3cf68: cmp w8, w9
+ 0xfffffe000aa3cf6c: b.le 0xfffffe000aa3cfcc
+ 0xfffffe000aa3cf70: mov w9, #0x8fac
+ 0xfffffe000aa3cf74: movk w9, #0x9e90, lsl #16
+ 0xfffffe000aa3cf78: add w9, w8, w9
+ 0xfffffe000aa3cf7c: cmp w9, #0x2
+ 0xfffffe000aa3cf80: b.lo 0xfffffe000aa3cff0
+ 0xfffffe000aa3cf84: mov w9, #0x8bac
+ 0xfffffe000aa3cf88: movk w9, #0x96bd, lsl #16
+ 0xfffffe000aa3cf8c: add w9, w8, w9
+ 0xfffffe000aa3cf90: cmp w9, #0x2
+ 0xfffffe000aa3cf94: b.lo 0xfffffe000aa3cff0
+ 0xfffffe000aa3cf98: mov w9, #0x5641
+ 0xfffffe000aa3cf9c: movk w9, #0x6c63, lsl #16
+ 0xfffffe000aa3cfa0: b 0xfffffe000aa3cfe8
+ 0xfffffe000aa3cfa4: mov w9, #0x424e
+ 0xfffffe000aa3cfa8: movk w9, #0x6164, lsl #16
+ 0xfffffe000aa3cfac: cmp w8, w9
+ 0xfffffe000aa3cfb0: b.eq 0xfffffe000aa3cff0
+ 0xfffffe000aa3cfb4: mov w9, #0x4253
+ 0xfffffe000aa3cfb8: movk w9, #0x6164, lsl #16
+ 0xfffffe000aa3cfbc: cmp w8, w9
+ 0xfffffe000aa3cfc0: b.eq 0xfffffe000aa3cff0
+ 0xfffffe000aa3cfc4: mov w9, #0x4c4e
+ 0xfffffe000aa3cfc8: b 0xfffffe000aa3cfe4
+ 0xfffffe000aa3cfcc: mov w9, #0xcdac
+ 0xfffffe000aa3cfd0: movk w9, #0x9e90, lsl #16
+ 0xfffffe000aa3cfd4: add w9, w8, w9
+ 0xfffffe000aa3cfd8: cmp w9, #0x2
+ 0xfffffe000aa3cfdc: b.lo 0xfffffe000aa3cff0
+ 0xfffffe000aa3cfe0: mov w9, #0x4c53
+ 0xfffffe000aa3cfe4: movk w9, #0x6164, lsl #16
+ 0xfffffe000aa3cfe8: cmp w8, w9
+ 0xfffffe000aa3cfec: b.ne 0xfffffe000aa3d094
+ 0xfffffe000aa3cff0: str w8, [sp, #0x44]
  ... (61 changed ops total, truncated)
```
##### `0xfffffe000ab37b98` → `0xfffffe000aa3c7a8` (145 → 136 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000ab37c04: mov x20, x0
- 0xfffffe000ab37c08: cbnz w0, 0xfffffe000ab37d68
+ 0xfffffe000aa3c818: cbnz w0, 0xfffffe000aa3c954
  0xfffffe000ab37c48: cmp w1, w8
- 0xfffffe000ab37c4c: b.gt 0xfffffe000ab37c8c
- 0xfffffe000ab37c50: mov w8, #0x7053
- 0xfffffe000ab37c54: movk w8, #0x6163, lsl #16
- 0xfffffe000ab37c58: cmp w1, w8
- 0xfffffe000ab37c5c: b.le 0xfffffe000ab37cd0
- 0xfffffe000ab37c60: mov w8, #0x4252
+ 0xfffffe000aa3c85c: b.gt 0xfffffe000aa3c8a0
+ 0xfffffe000aa3c860: mov w8, #0x424d
  0xfffffe000ab37c68: cmp w1, w8
- 0xfffffe000ab37c6c: b.gt 0xfffffe000ab37d24
+ 0xfffffe000aa3c86c: b.gt 0xfffffe000aa3c8e4
+ 0xfffffe000aa3c870: mov w8, #0x9cac
+ 0xfffffe000aa3c874: movk w8, #0x9e9c, lsl #16
+ 0xfffffe000aa3c878: add w8, w1, w8
+ 0xfffffe000aa3c87c: cmp w8, #0x2
+ 0xfffffe000aa3c880: b.lo 0xfffffe000aa3c930
  0xfffffe000ab37c7c: cmp w8, #0x2
- 0xfffffe000ab37c80: b.lo 0xfffffe000ab37d44
- 0xfffffe000ab37c84: mov w8, #0x424e
- 0xfffffe000ab37c88: b 0xfffffe000ab37d38
+ 0xfffffe000aa3c894: b.lo 0xfffffe000aa3c930
+ 0xfffffe000aa3c898: cbz w1, 0xfffffe000aa3c930
+ 0xfffffe000aa3c89c: b 0xfffffe000aa3c9a8
  0xfffffe000ab37c94: cmp w1, w8
- 0xfffffe000ab37c98: b.le 0xfffffe000ab37cf4
+ 0xfffffe000aa3c8ac: b.le 0xfffffe000aa3c90c
  0xfffffe000ab37ca8: cmp w8, #0x2
- 0xfffffe000ab37cac: b.lo 0xfffffe000ab37d44
+ 0xfffffe000aa3c8c0: b.lo 0xfffffe000aa3c930
  0xfffffe000ab37cbc: cmp w8, #0x2
- 0xfffffe000ab37cc0: b.lo 0xfffffe000ab37d44
+ 0xfffffe000aa3c8d4: b.lo 0xfffffe000aa3c930
  0xfffffe000ab37cc8: movk w8, #0x6c63, lsl #16
- 0xfffffe000ab37ccc: b 0xfffffe000ab37d3c
- 0xfffffe000ab37cd0: mov w8, #0x9cac
- 0xfffffe000ab37cd4: movk w8, #0x9e9c, lsl #16
- 0xfffffe000ab37cd8: add w8, w1, w8
- 0xfffffe000ab37cdc: cmp w8, #0x2
- 0xfffffe000ab37ce0: b.lo 0xfffffe000ab37d44
- 0xfffffe000ab37ce4: cbz w1, 0xfffffe000ab37d44
- 0xfffffe000ab37ce8: mov w8, #0x5565
- 0xfffffe000ab37cec: movk w8, #0x6163, lsl #16
- 0xfffffe000ab37cf0: b 0xfffffe000ab37d3c
+ 0xfffffe000aa3c8e0: b 0xfffffe000aa3c928
+ 0xfffffe000aa3c8e4: mov w8, #0x424e
+ 0xfffffe000aa3c8e8: movk w8, #0x6164, lsl #16
+ 0xfffffe000aa3c8ec: cmp w1, w8
+ 0xfffffe000aa3c8f0: b.eq 0xfffffe000aa3c930
+ 0xfffffe000aa3c8f4: mov w8, #0x4253
+ 0xfffffe000aa3c8f8: movk w8, #0x6164, lsl #16
+ 0xfffffe000aa3c8fc: cmp w1, w8
+ 0xfffffe000aa3c900: b.eq 0xfffffe000aa3c930
+ 0xfffffe000aa3c904: mov w8, #0x4c4e
+ 0xfffffe000aa3c908: b 0xfffffe000aa3c924
  ... (30 changed ops total, truncated)
```
##### `0xfffffe000ab37f50` → `0xfffffe000aa3cc30` (142 → 133 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000ab37fbc: mov x20, x0
- 0xfffffe000ab37fc0: cbnz w0, 0xfffffe000ab38114
+ 0xfffffe000aa3cca0: cbnz w0, 0xfffffe000aa3cdd0
  0xfffffe000ab37ff4: cmp w1, w8
- 0xfffffe000ab37ff8: b.gt 0xfffffe000ab38038
- 0xfffffe000ab37ffc: mov w8, #0x7053
- 0xfffffe000ab38000: movk w8, #0x6163, lsl #16
- 0xfffffe000ab38004: cmp w1, w8
- 0xfffffe000ab38008: b.le 0xfffffe000ab3807c
- 0xfffffe000ab3800c: mov w8, #0x4252
+ 0xfffffe000aa3ccd8: b.gt 0xfffffe000aa3cd1c
+ 0xfffffe000aa3ccdc: mov w8, #0x424d
  0xfffffe000ab38014: cmp w1, w8
- 0xfffffe000ab38018: b.gt 0xfffffe000ab380d0
+ 0xfffffe000aa3cce8: b.gt 0xfffffe000aa3cd60
+ 0xfffffe000aa3ccec: mov w8, #0x9cac
+ 0xfffffe000aa3ccf0: movk w8, #0x9e9c, lsl #16
+ 0xfffffe000aa3ccf4: add w8, w1, w8
+ 0xfffffe000aa3ccf8: cmp w8, #0x2
+ 0xfffffe000aa3ccfc: b.lo 0xfffffe000aa3cdac
  0xfffffe000ab38028: cmp w8, #0x2
- 0xfffffe000ab3802c: b.lo 0xfffffe000ab380f0
- 0xfffffe000ab38030: mov w8, #0x424e
- 0xfffffe000ab38034: b 0xfffffe000ab380e4
+ 0xfffffe000aa3cd10: b.lo 0xfffffe000aa3cdac
+ 0xfffffe000aa3cd14: cbz w1, 0xfffffe000aa3cdac
+ 0xfffffe000aa3cd18: b 0xfffffe000aa3ce24
  0xfffffe000ab38040: cmp w1, w8
- 0xfffffe000ab38044: b.le 0xfffffe000ab380a0
+ 0xfffffe000aa3cd28: b.le 0xfffffe000aa3cd88
  0xfffffe000ab38054: cmp w8, #0x2
- 0xfffffe000ab38058: b.lo 0xfffffe000ab380f0
+ 0xfffffe000aa3cd3c: b.lo 0xfffffe000aa3cdac
  0xfffffe000ab38068: cmp w8, #0x2
- 0xfffffe000ab3806c: b.lo 0xfffffe000ab380f0
+ 0xfffffe000aa3cd50: b.lo 0xfffffe000aa3cdac
  0xfffffe000ab38074: movk w8, #0x6c63, lsl #16
- 0xfffffe000ab38078: b 0xfffffe000ab380e8
- 0xfffffe000ab3807c: mov w8, #0x9cac
- 0xfffffe000ab38080: movk w8, #0x9e9c, lsl #16
- 0xfffffe000ab38084: add w8, w1, w8
- 0xfffffe000ab38088: cmp w8, #0x2
- 0xfffffe000ab3808c: b.lo 0xfffffe000ab380f0
- 0xfffffe000ab38090: cbz w1, 0xfffffe000ab380f0
- 0xfffffe000ab38094: mov w8, #0x5565
- 0xfffffe000ab38098: movk w8, #0x6163, lsl #16
- 0xfffffe000ab3809c: b 0xfffffe000ab380e8
+ 0xfffffe000aa3cd5c: b 0xfffffe000aa3cda4
+ 0xfffffe000aa3cd60: mov w8, #0x424e
+ 0xfffffe000aa3cd64: movk w8, #0x6164, lsl #16
+ 0xfffffe000aa3cd68: cmp w1, w8
+ 0xfffffe000aa3cd6c: b.eq 0xfffffe000aa3cdac
+ 0xfffffe000aa3cd70: mov w8, #0x4253
+ 0xfffffe000aa3cd74: movk w8, #0x6164, lsl #16
+ 0xfffffe000aa3cd78: cmp w1, w8
+ 0xfffffe000aa3cd7c: b.eq 0xfffffe000aa3cdac
+ 0xfffffe000aa3cd80: mov w8, #0x4c4e
+ 0xfffffe000aa3cd84: b 0xfffffe000aa3cda0
  ... (30 changed ops total, truncated)
```
##### `0xfffffe000ab356f8` → `0xfffffe000aa3a370` (407 → 401 instrs)
```diff
  0xfffffe000ab35744: cmp x8, x9
- 0xfffffe000ab35748: b.eq 0xfffffe000ab358cc
+ 0xfffffe000aa3a3c0: b.eq 0xfffffe000aa3a54c
  0xfffffe000ab3575c: cmp x8, x9
- 0xfffffe000ab35760: b.eq 0xfffffe000ab35818
+ 0xfffffe000aa3a3d8: b.eq 0xfffffe000aa3a498
  0xfffffe000ab35774: cmp x8, x9
- 0xfffffe000ab35778: b.ne 0xfffffe000ab35d28
+ 0xfffffe000aa3a3f0: b.ne 0xfffffe000aa3a988
  0xfffffe000ab357a8: ldur w21, [x29, #-0x60]
- 0xfffffe000ab357ac: mov w8, #0x7472
+ 0xfffffe000aa3a424: mov w8, #0x6168
  0xfffffe000ab357b4: cmp w21, w8
- 0xfffffe000ab357b8: b.gt 0xfffffe000ab35980
- 0xfffffe000ab357bc: mov w8, #0x6b43
- 0xfffffe000ab357c0: movk w8, #0x666c, lsl #16
+ 0xfffffe000aa3a430: b.le 0xfffffe000aa3a600
+ 0xfffffe000aa3a434: mov w8, #0x736f
+ 0xfffffe000aa3a438: movk w8, #0x7364, lsl #16
  0xfffffe000ab357c4: cmp w21, w8
- 0xfffffe000ab357c8: b.gt 0xfffffe000ab359dc
- 0xfffffe000ab357cc: mov w8, #0x7077
- 0xfffffe000ab357d0: movk w8, #0x6164, lsl #16
+ 0xfffffe000aa3a440: b.le 0xfffffe000aa3a6ac
+ 0xfffffe000aa3a444: mov w8, #0x6460
+ 0xfffffe000aa3a448: movk w8, #0x736e, lsl #16
  0xfffffe000ab357d4: cmp w21, w8
- 0xfffffe000ab357d8: b.le 0xfffffe000ab35a74
- 0xfffffe000ab357dc: mov w8, #0x7467
- 0xfffffe000ab357e0: movk w8, #0x6578, lsl #16
+ 0xfffffe000aa3a450: b.le 0xfffffe000aa3a76c
+ 0xfffffe000aa3a454: mov w8, #0x7663
+ 0xfffffe000aa3a458: movk w8, #0x7370, lsl #16
  0xfffffe000ab357e4: cmp w21, w8
- 0xfffffe000ab357e8: b.gt 0xfffffe000ab35b60
- 0xfffffe000ab357ec: mov w8, #0x7078
- 0xfffffe000ab357f0: movk w8, #0x6164, lsl #16
- 0xfffffe000ab357f4: cmp w21, w8
- 0xfffffe000ab357f8: b.eq 0xfffffe000ab35c4c
- 0xfffffe000ab357fc: mov w8, #0x744f
- 0xfffffe000ab35800: movk w8, #0x616c, lsl #16
- 0xfffffe000ab35804: cmp w21, w8
- 0xfffffe000ab35808: b.eq 0xfffffe000ab35c4c
- 0xfffffe000ab3580c: mov w8, #0x6820
- 0xfffffe000ab35810: movk w8, #0x6170, lsl #16
- 0xfffffe000ab35814: b 0xfffffe000ab35c44
+ 0xfffffe000aa3a460: b.gt 0xfffffe000aa3a88c
+ 0xfffffe000aa3a464: mov w8, #0x94bc
+ 0xfffffe000aa3a468: movk w8, #0x8c8f, lsl #16
+ 0xfffffe000aa3a46c: add w8, w21, w8
+ 0xfffffe000aa3a470: cmp w8, #0xe
+ 0xfffffe000aa3a474: b.hi 0xfffffe000aa3a48c
+ 0xfffffe000aa3a478: mov w9, #0x1
+ 0xfffffe000aa3a47c: lsl w8, w9, w8
+ 0xfffffe000aa3a480: mov w9, #0x4801
+ 0xfffffe000aa3a484: tst w8, w9
+ 0xfffffe000aa3a488: b.ne 0xfffffe000aa3a8ac
+ 0xfffffe000aa3a48c: mov w8, #0x6461
+ 0xfffffe000aa3a490: movk w8, #0x736e, lsl #16
+ 0xfffffe000aa3a494: b 0xfffffe000aa3a8a4
  ... (27 changed ops total, truncated)
```
##### `0xfffffe000ab36ad0` → `0xfffffe000aa3b730` (151 → 144 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000ab36b3c: mov x20, x0
- 0xfffffe000ab36b40: cbnz w0, 0xfffffe000ab36cc8
+ 0xfffffe000aa3b7a0: cbnz w0, 0xfffffe000aa3b90c
  0xfffffe000ab36b98: cmp w1, w8
- 0xfffffe000ab36b9c: b.ne 0xfffffe000ab36cfc
+ 0xfffffe000aa3b7fc: b.ne 0xfffffe000aa3b948
  0xfffffe000ab36c4c: cmp w1, w8
- 0xfffffe000ab36c50: b.ne 0xfffffe000ab36d0c
+ 0xfffffe000aa3b8b0: b.ne 0xfffffe000aa3b950
  0xfffffe000ab36c5c: ldr w1, [x19, #0x8]
- 0xfffffe000ab36c60: mov w8, #0x5041
- 0xfffffe000ab36c64: movk w8, #0x6961, lsl #16
- 0xfffffe000ab36c68: cmp w1, w8
- 0xfffffe000ab36c6c: b.gt 0xfffffe000ab36c8c
  0xfffffe000ab36c78: cmp w1, w8
- 0xfffffe000ab36c7c: b.eq 0xfffffe000ab36cac
- 0xfffffe000ab36c80: mov w8, #0x4d41
- 0xfffffe000ab36c84: movk w8, #0x6961, lsl #16
- 0xfffffe000ab36c88: b 0xfffffe000ab36ca4
+ 0xfffffe000aa3b8cc: b.eq 0xfffffe000aa3b8f0
  0xfffffe000ab36ca4: cmp w1, w8
- 0xfffffe000ab36ca8: b.ne 0xfffffe000ab36d04
+ 0xfffffe000aa3b8ec: b.ne 0xfffffe000aa3b940
  0xfffffe000ab36cf0: add sp, sp, #0x120
- 0xfffffe000ab36cf4: retabsppc 0xfffffe000ab36ad4
+ 0xfffffe000aa3b938: retabsppc 0xfffffe000aa3b734
  0xfffffe000ab36cf8: bl 0xfffffe000ab392fc
- 0xfffffe000ab36cfc: mov w8, #0xa87
+ 0xfffffe000aa3b940: mov w8, #0xb76
  0xfffffe000ab36d00: b 0xfffffe000ab36d10
- 0xfffffe000ab36d04: mov w8, #0xb9a
+ 0xfffffe000aa3b948: mov w8, #0xa66
  0xfffffe000ab36d08: b 0xfffffe000ab36d10
- 0xfffffe000ab36d0c: mov w8, #0xb04
+ 0xfffffe000aa3b950: mov w8, #0xae3
```
##### `0xfffffe000ab36d2c` → `0xfffffe000aa3b970` (170 → 163 instrs)
```diff
  0xfffffe000ab36da0: mov x20, x0
- 0xfffffe000ab36da4: cbnz w0, 0xfffffe000ab36f88
+ 0xfffffe000aa3b9e8: cbnz w0, 0xfffffe000aa3bbb0
  0xfffffe000ab36e1c: cmp w8, w9
- 0xfffffe000ab36e20: b.ne 0xfffffe000ab36fbc
+ 0xfffffe000aa3ba64: b.ne 0xfffffe000aa3bbec
  0xfffffe000ab36edc: cmp w8, w9
- 0xfffffe000ab36ee0: b.ne 0xfffffe000ab36fcc
+ 0xfffffe000aa3bb24: b.ne 0xfffffe000aa3bbf4
  0xfffffe000ab36ef8: ldr w8, [sp]
- 0xfffffe000ab36efc: mov w9, #0x5041
- 0xfffffe000ab36f00: movk w9, #0x6961, lsl #16
- 0xfffffe000ab36f04: cmp w8, w9
- 0xfffffe000ab36f08: b.gt 0xfffffe000ab36f28
  0xfffffe000ab36f14: cmp w8, w9
- 0xfffffe000ab36f18: b.eq 0xfffffe000ab36f48
- 0xfffffe000ab36f1c: mov w9, #0x4d41
- 0xfffffe000ab36f20: movk w9, #0x6961, lsl #16
- 0xfffffe000ab36f24: b 0xfffffe000ab36f40
+ 0xfffffe000aa3bb4c: b.eq 0xfffffe000aa3bb70
  0xfffffe000ab36f40: cmp w8, w9
- 0xfffffe000ab36f44: b.ne 0xfffffe000ab36fc4
+ 0xfffffe000aa3bb6c: b.ne 0xfffffe000aa3bbe4
  0xfffffe000ab36fb0: add sp, sp, #0x140
- 0xfffffe000ab36fb4: retabsppc 0xfffffe000ab36d30
+ 0xfffffe000aa3bbdc: retabsppc 0xfffffe000aa3b974
```
##### `0xfffffe000ab35528` → `0xfffffe000aa3a1a0` (22 → 22 instrs)
```diff
  0xfffffe000ab35540: mov x19, x0
- 0xfffffe000ab35544: mov x1, #0xd12d
- 0xfffffe000ab35548: movk x1, #0x5e1c, lsl #16
- 0xfffffe000ab3554c: movk x1, #0x9c2b, lsl #32
- 0xfffffe000ab35550: movk x1, #0xfcc, lsl #48
+ 0xfffffe000aa3a1bc: mov x1, #0x20f2
+ 0xfffffe000aa3a1c0: movk x1, #0x352e, lsl #16
+ 0xfffffe000aa3a1c4: movk x1, #0x2a5e, lsl #32
+ 0xfffffe000aa3a1c8: movk x1, #0xad89, lsl #48
  0xfffffe000ab35578: ldp x20, x19, [sp], #0x20
- 0xfffffe000ab3557c: retabsppc 0xfffffe000ab3552c
+ 0xfffffe000aa3a1f4: retabsppc 0xfffffe000aa3a1a4
```
##### `0xfffffe000ab35580` → `0xfffffe000aa3a1f8` (29 → 29 instrs)
```diff
  0xfffffe000ab355a4: mov x20, x0
- 0xfffffe000ab355a8: mov x1, #0xd12d
- 0xfffffe000ab355ac: movk x1, #0x5e1c, lsl #16
- 0xfffffe000ab355b0: movk x1, #0x9c2b, lsl #32
- 0xfffffe000ab355b4: movk x1, #0xfcc, lsl #48
+ 0xfffffe000aa3a220: mov x1, #0x20f2
+ 0xfffffe000aa3a224: movk x1, #0x352e, lsl #16
+ 0xfffffe000aa3a228: movk x1, #0x2a5e, lsl #32
+ 0xfffffe000aa3a22c: movk x1, #0xad89, lsl #48
  0xfffffe000ab355ec: ldp x22, x21, [sp], #0x30
- 0xfffffe000ab355f0: retabsppc 0xfffffe000ab35584
+ 0xfffffe000aa3a268: retabsppc 0xfffffe000aa3a1fc
```
##### `0xfffffe000ab3563c` → `0xfffffe000aa3a2b4` (47 → 47 instrs)
```diff
  0xfffffe000ab35660: mov x21, x0
- 0xfffffe000ab35664: mov x1, #0xd12d
- 0xfffffe000ab35668: movk x1, #0x5e1c, lsl #16
- 0xfffffe000ab3566c: movk x1, #0x9c2b, lsl #32
- 0xfffffe000ab35670: movk x1, #0xfcc, lsl #48
+ 0xfffffe000aa3a2dc: mov x1, #0x20f2
+ 0xfffffe000aa3a2e0: movk x1, #0x352e, lsl #16
+ 0xfffffe000aa3a2e4: movk x1, #0x2a5e, lsl #32
+ 0xfffffe000aa3a2e8: movk x1, #0xad89, lsl #48
  0xfffffe000ab356f0: add sp, sp, #0x60
- 0xfffffe000ab356f4: retabsppc 0xfffffe000ab35640
+ 0xfffffe000aa3a36c: retabsppc 0xfffffe000aa3a2b8
```
##### `0xfffffe000ab36538` → `0xfffffe000aa3b198` (139 → 139 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000ab366f8: add sp, sp, #0x120
- 0xfffffe000ab366fc: retabsppc 0xfffffe000ab3653c
+ 0xfffffe000aa3b35c: retabsppc 0xfffffe000aa3b19c
  0xfffffe000ab36700: bl 0xfffffe000ab392fc
- 0xfffffe000ab36704: mov w9, #0x919
+ 0xfffffe000aa3b364: mov w9, #0x8f8
  0xfffffe000ab36718: b 0xfffffe000ab36758
- 0xfffffe000ab3671c: mov w9, #0x961
+ 0xfffffe000aa3b37c: mov w9, #0x940
  0xfffffe000ab36738: bl 0xfffffe000ab3933c
- 0xfffffe000ab3673c: mov w8, #0x8bc
+ 0xfffffe000aa3b39c: mov w8, #0x89b
  0xfffffe000ab36740: b 0xfffffe000ab36748
- 0xfffffe000ab36744: mov w8, #0x831
+ 0xfffffe000aa3b3a4: mov w8, #0x810
```
##### `0xfffffe000ab3855c` → `0xfffffe000aa3d30c` (102 → 102 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000ab38688: add sp, sp, #0x50
- 0xfffffe000ab3868c: autibsppc 0xfffffe000ab38560
+ 0xfffffe000aa3d43c: autibsppc 0xfffffe000aa3d310
  0xfffffe000ab38690: b 0xfffffe000ab3951c
- 0xfffffe000ab38694: mov w9, #0x919
+ 0xfffffe000aa3d444: mov w9, #0x8f8
  0xfffffe000ab386a8: b 0xfffffe000ab386e8
- 0xfffffe000ab386ac: mov w9, #0x961
+ 0xfffffe000aa3d45c: mov w9, #0x940
  0xfffffe000ab386c8: bl 0xfffffe000ab3933c
- 0xfffffe000ab386cc: mov w8, #0x8bc
+ 0xfffffe000aa3d47c: mov w8, #0x89b
  0xfffffe000ab386d0: b 0xfffffe000ab386d8
- 0xfffffe000ab386d4: mov w8, #0x831
+ 0xfffffe000aa3d484: mov w8, #0x810
```
##### `0xfffffe000ab36764` → `0xfffffe000aa3b3c4` (152 → 152 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffe000ab36980: add sp, sp, #0x130
- 0xfffffe000ab36984: retabsppc 0xfffffe000ab36768
+ 0xfffffe000aa3b5e4: retabsppc 0xfffffe000aa3b3c8
  0xfffffe000ab36990: bl 0xfffffe000ab3909c
- 0xfffffe000ab36994: mov w9, #0x979
+ 0xfffffe000aa3b5f4: mov w9, #0x958
```
##### `0xfffffe000ab37334` → `0xfffffe000aa3bf5c` (93 → 93 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000ab3747c: add sp, sp, #0x120
- 0xfffffe000ab37480: retabsppc 0xfffffe000ab37338
+ 0xfffffe000aa3c0a8: retabsppc 0xfffffe000aa3bf60
  0xfffffe000ab37484: bl 0xfffffe000ab392fc
- 0xfffffe000ab37488: mov w8, #0xe53
+ 0xfffffe000aa3c0b0: mov w8, #0xe27
```
##### `0xfffffe000ab386f4` → `0xfffffe000aa3d4a4` (101 → 101 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffe000ab38848: add sp, sp, #0x60
- 0xfffffe000ab3884c: retabsppc 0xfffffe000ab386f8
+ 0xfffffe000aa3d5fc: retabsppc 0xfffffe000aa3d4a8
  0xfffffe000ab38854: bl 0xfffffe000ab3909c
- 0xfffffe000ab38858: mov w9, #0x979
+ 0xfffffe000aa3d608: mov w9, #0x958
```
##### `0xfffffe000ab336e0` → `0xfffffe000aa38370` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000ab33724: ldp x29, x30, [sp], #0x10
- 0xfffffe000ab33728: retabsppc 0xfffffe000ab336e4
+ 0xfffffe000aa383b8: retabsppc 0xfffffe000aa38374
```
##### `0xfffffe000ab33734` → `0xfffffe000aa383c4` (15 → 15 instrs)
```diff
  0xfffffe000ab33768: ldp x29, x30, [sp], #0x10
- 0xfffffe000ab3376c: retabsppc 0xfffffe000ab33738
+ 0xfffffe000aa383fc: retabsppc 0xfffffe000aa383c8
```
##### `0xfffffe000ab33770` → `0xfffffe000aa38400` (15 → 15 instrs)
```diff
  0xfffffe000ab337a4: ldp x29, x30, [sp], #0x10
- 0xfffffe000ab337a8: retabsppc 0xfffffe000ab33774
+ 0xfffffe000aa38438: retabsppc 0xfffffe000aa38404
```
##### `0xfffffe000ab337ac` → `0xfffffe000aa3843c` (38 → 38 instrs)
```diff
  0xfffffe000ab33838: ldp x20, x19, [sp], #0x20
- 0xfffffe000ab3383c: autibsppc 0xfffffe000ab337b0
+ 0xfffffe000aa384cc: autibsppc 0xfffffe000aa38440
```
##### `0xfffffe000ab33844` → `0xfffffe000aa384d4` (38 → 38 instrs)
```diff
  0xfffffe000ab338d0: ldp x20, x19, [sp], #0x20
- 0xfffffe000ab338d4: autibsppc 0xfffffe000ab33848
+ 0xfffffe000aa38564: autibsppc 0xfffffe000aa384d8
```
##### `0xfffffe000ab338dc` → `0xfffffe000aa3856c` (15 → 15 instrs)
```diff
  0xfffffe000ab3390c: ldp x20, x19, [sp], #0x20
- 0xfffffe000ab33910: autibsppc 0xfffffe000ab338e0
+ 0xfffffe000aa385a0: autibsppc 0xfffffe000aa38570
```
##### `0xfffffe000ab33940` → `0xfffffe000aa385d0` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000ab33984: ldp x29, x30, [sp], #0x10
- 0xfffffe000ab33988: retabsppc 0xfffffe000ab33944
+ 0xfffffe000aa38618: retabsppc 0xfffffe000aa385d4
```
##### `0xfffffe000ab3398c` → `0xfffffe000aa3861c` (28 → 28 instrs)
```diff
  0xfffffe000ab339f4: ldp x20, x19, [sp], #0x20
- 0xfffffe000ab339f8: retabsppc 0xfffffe000ab33990
+ 0xfffffe000aa38688: retabsppc 0xfffffe000aa38620
```
##### `0xfffffe000ab33a10` → `0xfffffe000aa386a0` (24 → 24 instrs)
```diff
  0xfffffe000ab33a68: ldp x20, x19, [sp], #0x20
- 0xfffffe000ab33a6c: retabsppc 0xfffffe000ab33a14
+ 0xfffffe000aa386fc: retabsppc 0xfffffe000aa386a4
```
##### `0xfffffe000ab33a70` → `0xfffffe000aa38700` (24 → 24 instrs)
```diff
  0xfffffe000ab33ac8: ldp x20, x19, [sp], #0x20
- 0xfffffe000ab33acc: retabsppc 0xfffffe000ab33a74
+ 0xfffffe000aa3875c: retabsppc 0xfffffe000aa38704
```
##### `0xfffffe000ab33ad0` → `0xfffffe000aa38760` (156 → 156 instrs)
```diff
  0xfffffe000ab33d38: add sp, sp, #0x40
- 0xfffffe000ab33d3c: retabsppc 0xfffffe000ab33ad4
+ 0xfffffe000aa389cc: retabsppc 0xfffffe000aa38764
```
##### `0xfffffe000ab33d40` → `0xfffffe000aa389d0` (56 → 56 instrs)
```diff
  0xfffffe000ab33e18: add sp, sp, #0xa0
- 0xfffffe000ab33e1c: retabsppc 0xfffffe000ab33d44
+ 0xfffffe000aa38aac: retabsppc 0xfffffe000aa389d4
```
##### `0xfffffe000ab33e20` → `0xfffffe000aa38ab0` (106 → 106 instrs)
```diff
  0xfffffe000ab33f98: add sp, sp, #0x70
- 0xfffffe000ab33f9c: retabsppc 0xfffffe000ab33e24
+ 0xfffffe000aa38c2c: retabsppc 0xfffffe000aa38ab4
```
##### `0xfffffe000ab33fc8` → `0xfffffe000aa38c58` (21 → 21 instrs)
```diff
  0xfffffe000ab34014: add sp, sp, #0x30
- 0xfffffe000ab34018: retabsppc 0xfffffe000ab33fcc
+ 0xfffffe000aa38ca8: retabsppc 0xfffffe000aa38c5c
```
##### `0xfffffe000ab34040` → `0xfffffe000aa38cd0` (21 → 21 instrs)
```diff
  0xfffffe000ab3408c: add sp, sp, #0x30
- 0xfffffe000ab34090: retabsppc 0xfffffe000ab34044
+ 0xfffffe000aa38d20: retabsppc 0xfffffe000aa38cd4
```
##### `0xfffffe000ab34094` → `0xfffffe000aa38d24` (18 → 18 instrs)
```diff
  0xfffffe000ab340d0: ldp x20, x19, [sp], #0x20
- 0xfffffe000ab340d4: autibsppc 0xfffffe000ab34098
+ 0xfffffe000aa38d64: autibsppc 0xfffffe000aa38d28
```
##### `0xfffffe000ab340dc` → `0xfffffe000aa38d6c` (15 → 15 instrs)
```diff
  0xfffffe000ab3410c: ldp x20, x19, [sp], #0x20
- 0xfffffe000ab34110: autibsppc 0xfffffe000ab340e0
+ 0xfffffe000aa38da0: autibsppc 0xfffffe000aa38d70
```
##### `0xfffffe000ab34120` → `0xfffffe000aa38db0` (21 → 21 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000ab3416c: ldp x29, x30, [sp], #0x10
- 0xfffffe000ab34170: retabsppc 0xfffffe000ab34124
+ 0xfffffe000aa38e00: retabsppc 0xfffffe000aa38db4
```
##### `0xfffffe000ab34184` → `0xfffffe000aa38e14` (7 → 7 instrs — refs: '/Library/Caches/com.apple.xbs/3C673598-3FEA-4BC4-8B07-1A4970', '/Library/Caches/com.apple.xbs/86B9E49E-EFB2-46FD-94DF-72AE05')
```diff
  0xfffffe000ab34188: adrp x8, 0xfffffe0007dee000
- 0xfffffe000ab3418c: add x8, x8, #0x17a
+ 0xfffffe000aa38e1c: add x8, x8, #0x5fa
```
##### `0xfffffe000ab341d0` → `0xfffffe000aa38e60` (51 → 51 instrs)
```diff
  0xfffffe000ab34290: add sp, sp, #0xf0
- 0xfffffe000ab34294: retabsppc 0xfffffe000ab341d4
+ 0xfffffe000aa38f24: retabsppc 0xfffffe000aa38e64
```
##### `0xfffffe000ab3429c` → `0xfffffe000aa38f2c` (65 → 65 instrs)
```diff
  0xfffffe000ab34394: add sp, sp, #0x110
- 0xfffffe000ab34398: retabsppc 0xfffffe000ab342a0
+ 0xfffffe000aa39028: retabsppc 0xfffffe000aa38f30
```
##### `0xfffffe000ab3478c` → `0xfffffe000aa3941c` (230 → 230 instrs)
```diff
  0xfffffe000ab34b14: add sp, sp, #0x150
- 0xfffffe000ab34b18: retabsppc 0xfffffe000ab34790
+ 0xfffffe000aa397a8: retabsppc 0xfffffe000aa39420
```
##### `0xfffffe000ab34e64` → `0xfffffe000aa39adc` (13 → 13 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000ab34e74: mov w8, w1
- 0xfffffe000ab34e78: mov w9, #0x33f
+ 0xfffffe000aa39af0: mov w9, #0x336
```
</details>

#### Removed Functions (1)

| Old VA | Instrs | Referenced Strings |
| :--- | ---: | :--- |
| `0xfffffe000ab38888` | `81` | — |

## `com.apple.driver.IODARTFamily` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe0007a0a150` → `0xfffffe00079e2720`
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
| `0xfffffe000a222d00` | `0xfffffe000a1266f0` | `280 → 280` | `7` | — |
| `0xfffffe000a22da14` | `0xfffffe000a131404` | `375 → 375` | `4` | `callPlatformFunction`, `IODARTMapper`, `(%s) %s::%s: passed object %p is not IODARTVMAllocator\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a223ba0` | `0xfffffe000a127590` | `30 → 30` | `2` | — |
| `0xfffffe000a228bd0` | `0xfffffe000a12c5c0` | `95 → 95` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a229184` | `0xfffffe000a12cb74` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a229208` | `0xfffffe000a12cbf8` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a229714` | `0xfffffe000a12d104` | `78 → 78` | `2` | `_iomdCacheReclaimStop`, `IODARTMapper`, `(%s) %s::%s: result=%d,_reclaimScheduled=%d\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a22bcd0` | `0xfffffe000a12f6c0` | `112 → 112` | `2` | `_iovmFree`, `IODARTMapper`, `(%s) %s::%s: free request at 0x%08x has different number of clie…`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a2321f4` | `0xfffffe000a135be4` | `388 → 388` | `2` | `retrieveVMLimits`, `externalMethod`, `IODARTMapperClient`, `(%s) %s::%s: GetAllocations: no structure or descriptor\n` |
| `0xfffffe000a220b80` | `0xfffffe000a124570` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a220bd4` | `0xfffffe000a1245c4` | `17 → 17` | `1` | `dead-mappings` |
| `0xfffffe000a220c30` | `0xfffffe000a124620` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a220cb4` | `0xfffffe000a1246a4` | `367 → 367` | `1` | `dart-options`, `smmu-options`, `manual-availability`, `relaxed-rw-protections`, +12 more |
| `0xfffffe000a221270` | `0xfffffe000a124c60` | `31 → 31` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a2212ec` | `0xfffffe000a124cdc` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a221450` | `0xfffffe000a124e40` | `45 → 45` | `1` | — |
| `0xfffffe000a221504` | `0xfffffe000a124ef4` | `13 → 13` | `1` | — |
| `0xfffffe000a221554` | `0xfffffe000a124f44` | `39 → 39` | `1` | — |
| `0xfffffe000a2215f0` | `0xfffffe000a124fe0` | `60 → 60` | `1` | — |
| `0xfffffe000a2216e0` | `0xfffffe000a1250d0` | `39 → 39` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a2217ac` | `0xfffffe000a12519c` | `209 → 209` | `1` | `pt-region-%d`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a221af0` | `0xfffffe000a1254e0` | `83 → 83` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a221c3c` | `0xfffffe000a12562c` | `77 → 77` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a221d70` | `0xfffffe000a125760` | `109 → 109` | `1` | `%s(%d): L%u(%d) page table @ %p:\n`, `  %016llx`, `%s L%u(%d): %04X:`, `%s\n` |
| `0xfffffe000a221f24` | `0xfffffe000a125914` | `50 → 50` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a221fec` | `0xfffffe000a1259dc` | `648 → 648` | `1` | `real-time`, `l%u-tt-%u`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, +3 more |
| `0xfffffe000a222a58` | `0xfffffe000a126448` | `57 → 57` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a222b88` | `0xfffffe000a126578` | `43 → 43` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a222c58` | `0xfffffe000a126648` | `42 → 42` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a223160` | `0xfffffe000a126b50` | `40 → 40` | `1` | — |
| `0xfffffe000a223218` | `0xfffffe000a126c08` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a22337c` | `0xfffffe000a126d6c` | `171 → 171` | `1` | `_errorHandlerUnregister`, `IODART`, `(%s) %s::%s: client_function=%p,%p clientObject=%p,%p clientOpti…`, `/IODART.cpp`, +1 more |
| `0xfffffe000a223664` | `0xfffffe000a127054` | `13 → 13` | `1` | — |
| `0xfffffe000a223698` | `0xfffffe000a127088` | `19 → 19` | `1` | — |
| `0xfffffe000a22376c` | `0xfffffe000a12715c` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a2237c0` | `0xfffffe000a1271b0` | `14 → 14` | `1` | — |
| `0xfffffe000a2237f8` | `0xfffffe000a1271e8` | `14 → 14` | `1` | — |
| `0xfffffe000a223840` | `0xfffffe000a127230` | `15 → 15` | `1` | — |
| `0xfffffe000a2238a4` | `0xfffffe000a127294` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a2238f0` | `0xfffffe000a1272e0` | `27 → 27` | `1` | — |
| `0xfffffe000a223970` | `0xfffffe000a127360` | `23 → 23` | `1` | — |
| `0xfffffe000a2239cc` | `0xfffffe000a1273bc` | `23 → 23` | `1` | — |
| `0xfffffe000a223a28` | `0xfffffe000a127418` | `27 → 27` | `1` | — |
| `0xfffffe000a223a94` | `0xfffffe000a127484` | `45 → 45` | `1` | — |
| `0xfffffe000a223b48` | `0xfffffe000a127538` | `22 → 22` | `1` | — |
| `0xfffffe000a223ce8` | `0xfffffe000a1276d8` | `38 → 38` | `1` | `IODART`, `IODARTMapperNub` |
| `0xfffffe000a223d80` | `0xfffffe000a127770` | `12 → 12` | `1` | — |
| `0xfffffe000a223dcc` | `0xfffffe000a1277bc` | `19 → 19` | `1` | `IODARTClient` |
| `0xfffffe000a223e20` | `0xfffffe000a127810` | `14 → 14` | `1` | — |
| `0xfffffe000a223e58` | `0xfffffe000a127848` | `14 → 14` | `1` | — |
| `0xfffffe000a223ea0` | `0xfffffe000a127890` | `15 → 15` | `1` | — |
| `0xfffffe000a223f04` | `0xfffffe000a1278f4` | `19 → 19` | `1` | `IODARTClient` |
| `0xfffffe000a223f50` | `0xfffffe000a127940` | `27 → 27` | `1` | — |
| `0xfffffe000a223fd0` | `0xfffffe000a1279c0` | `23 → 23` | `1` | — |
| `0xfffffe000a22402c` | `0xfffffe000a127a1c` | `23 → 23` | `1` | — |
| `0xfffffe000a224090` | `0xfffffe000a127a80` | `33 → 33` | `1` | — |
| `0xfffffe000a224114` | `0xfffffe000a127b04` | `77 → 77` | `1` | `destroyMapper` |
| `0xfffffe000a224248` | `0xfffffe000a127c38` | `32 → 32` | `1` | — |
| `0xfffffe000a2242c8` | `0xfffffe000a127cb8` | `96 → 96` | `1` | `_mapClientBuffer`, `IODARTClient`, `(%s) %s::%s: descriptor map failed\n`, `/IODARTClient.cpp`, +1 more |
| `0xfffffe000a224448` | `0xfffffe000a127e38` | `62 → 62` | `1` | — |
| … | … | … | … | _154 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 214)</i></summary>

##### `0xfffffe000a222d00` → `0xfffffe000a1266f0` (280 → 280 instrs)
```diff
  0xfffffe000a222dac: ldp x26, x25, [sp], #0x50
- 0xfffffe000a222db0: autibsppc 0xfffffe000a222d04
+ 0xfffffe000a1267a0: autibsppc 0xfffffe000a1266f4
  0xfffffe000a222df8: ldp x26, x25, [sp], #0x50
- 0xfffffe000a222dfc: autibsppc 0xfffffe000a222d04
+ 0xfffffe000a1267ec: autibsppc 0xfffffe000a1266f4
  0xfffffe000a222e30: ldp x26, x25, [sp], #0x50
- 0xfffffe000a222e34: retabsppc 0xfffffe000a222d04
+ 0xfffffe000a126824: retabsppc 0xfffffe000a1266f4
  0xfffffe000a222f1c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a222f20: autibsppc 0xfffffe000a222d04
+ 0xfffffe000a126910: autibsppc 0xfffffe000a1266f4
  0xfffffe000a222ff0: ldp x26, x25, [sp], #0x50
- 0xfffffe000a222ff4: autibsppc 0xfffffe000a222d04
+ 0xfffffe000a1269e4: autibsppc 0xfffffe000a1266f4
  0xfffffe000a223098: ldp x26, x25, [sp], #0x50
- 0xfffffe000a22309c: autibsppc 0xfffffe000a222d04
+ 0xfffffe000a126a8c: autibsppc 0xfffffe000a1266f4
  0xfffffe000a22314c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a223150: autibsppc 0xfffffe000a222d04
+ 0xfffffe000a126b40: autibsppc 0xfffffe000a1266f4
```
##### `0xfffffe000a22da14` → `0xfffffe000a131404` (375 → 375 instrs — refs: 'callPlatformFunction', 'IODARTMapper', '(%s) %s::%s: passed object %p is not IODARTVMAllocator\n')
```diff
  0xfffffe000a22dc78: add sp, sp, #0x90
- 0xfffffe000a22dc7c: autibsppc 0xfffffe000a22da18
+ 0xfffffe000a13166c: autibsppc 0xfffffe000a131408
  0xfffffe000a22dd10: add sp, sp, #0x90
- 0xfffffe000a22dd14: autibsppc 0xfffffe000a22da18
+ 0xfffffe000a131704: autibsppc 0xfffffe000a131408
  0xfffffe000a22de1c: add sp, sp, #0x90
- 0xfffffe000a22de20: retabsppc 0xfffffe000a22da18
+ 0xfffffe000a131810: retabsppc 0xfffffe000a131408
  0xfffffe000a22de60: add sp, sp, #0x90
- 0xfffffe000a22de64: autibsppc 0xfffffe000a22da18
+ 0xfffffe000a131854: autibsppc 0xfffffe000a131408
```
##### `0xfffffe000a223ba0` → `0xfffffe000a127590` (30 → 30 instrs)
```diff
  0xfffffe000a223bd8: ldp x22, x21, [sp], #0x30
- 0xfffffe000a223bdc: retabsppc 0xfffffe000a223ba4
+ 0xfffffe000a1275cc: retabsppc 0xfffffe000a127594
  0xfffffe000a223c04: ldp x22, x21, [sp], #0x30
- 0xfffffe000a223c08: autibsppc 0xfffffe000a223ba4
+ 0xfffffe000a1275f8: autibsppc 0xfffffe000a127594
```
##### `0xfffffe000a228bd0` → `0xfffffe000a12c5c0` (95 → 95 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a228c1c: add sp, sp, #0x40
- 0xfffffe000a228c20: retabsppc 0xfffffe000a228bd4
+ 0xfffffe000a12c610: retabsppc 0xfffffe000a12c5c4
  0xfffffe000a228ce8: add sp, sp, #0x40
- 0xfffffe000a228cec: autibsppc 0xfffffe000a228bd4
+ 0xfffffe000a12c6dc: autibsppc 0xfffffe000a12c5c4
```
##### `0xfffffe000a229184` → `0xfffffe000a12cb74` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a2291c8: add sp, sp, #0x40
- 0xfffffe000a2291cc: autibsppc 0xfffffe000a229188
+ 0xfffffe000a12cbbc: autibsppc 0xfffffe000a12cb78
  0xfffffe000a2291dc: add sp, sp, #0x40
- 0xfffffe000a2291e0: retabsppc 0xfffffe000a229188
+ 0xfffffe000a12cbd0: retabsppc 0xfffffe000a12cb78
```
##### `0xfffffe000a229208` → `0xfffffe000a12cbf8` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a22924c: add sp, sp, #0x40
- 0xfffffe000a229250: autibsppc 0xfffffe000a22920c
+ 0xfffffe000a12cc40: autibsppc 0xfffffe000a12cbfc
  0xfffffe000a229260: add sp, sp, #0x40
- 0xfffffe000a229264: retabsppc 0xfffffe000a22920c
+ 0xfffffe000a12cc54: retabsppc 0xfffffe000a12cbfc
```
##### `0xfffffe000a229714` → `0xfffffe000a12d104` (78 → 78 instrs — refs: '_iomdCacheReclaimStop', 'IODARTMapper', '(%s) %s::%s: result=%d,_reclaimScheduled=%d\n')
```diff
  0xfffffe000a2297dc: add sp, sp, #0x50
- 0xfffffe000a2297e0: retabsppc 0xfffffe000a229718
+ 0xfffffe000a12d1d0: retabsppc 0xfffffe000a12d108
  0xfffffe000a22981c: add sp, sp, #0x50
- 0xfffffe000a229820: autibsppc 0xfffffe000a229718
+ 0xfffffe000a12d210: autibsppc 0xfffffe000a12d108
```
##### `0xfffffe000a22bcd0` → `0xfffffe000a12f6c0` (112 → 112 instrs — refs: '_iovmFree', 'IODARTMapper', '(%s) %s::%s: free request at 0x%08x has different number of ')
```diff
  0xfffffe000a22bda8: add sp, sp, #0xa0
- 0xfffffe000a22bdac: autibsppc 0xfffffe000a22bcd4
+ 0xfffffe000a12f79c: autibsppc 0xfffffe000a12f6c4
  0xfffffe000a22be64: add sp, sp, #0xa0
- 0xfffffe000a22be68: retabsppc 0xfffffe000a22bcd4
+ 0xfffffe000a12f858: retabsppc 0xfffffe000a12f6c4
```
##### `0xfffffe000a2321f4` → `0xfffffe000a135be4` (388 → 388 instrs — refs: 'retrieveVMLimits', 'externalMethod', 'IODARTMapperClient')
```diff
  0xfffffe000a232610: add sp, sp, #0xa0
- 0xfffffe000a232614: autibsppc 0xfffffe000a2321f8
+ 0xfffffe000a136004: autibsppc 0xfffffe000a135be8
  0xfffffe000a23265c: add sp, sp, #0xa0
- 0xfffffe000a232660: retabsppc 0xfffffe000a2321f8
+ 0xfffffe000a136050: retabsppc 0xfffffe000a135be8
```
##### `0xfffffe000a220b80` → `0xfffffe000a124570` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a220bc4: ldp x29, x30, [sp], #0x10
- 0xfffffe000a220bc8: retabsppc 0xfffffe000a220b84
+ 0xfffffe000a1245b8: retabsppc 0xfffffe000a124574
```
##### `0xfffffe000a220bd4` → `0xfffffe000a1245c4` (17 → 17 instrs — refs: 'dead-mappings')
```diff
  0xfffffe000a220c10: ldp x29, x30, [sp], #0x10
- 0xfffffe000a220c14: retabsppc 0xfffffe000a220bd8
+ 0xfffffe000a124604: retabsppc 0xfffffe000a1245c8
```
##### `0xfffffe000a220c30` → `0xfffffe000a124620` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a220c74: ldp x29, x30, [sp], #0x10
- 0xfffffe000a220c78: retabsppc 0xfffffe000a220c34
+ 0xfffffe000a124668: retabsppc 0xfffffe000a124624
```
##### `0xfffffe000a220cb4` → `0xfffffe000a1246a4` (367 → 367 instrs — refs: 'dart-options', 'smmu-options', 'manual-availability')
```diff
  0xfffffe000a2211c4: add sp, sp, #0x60
- 0xfffffe000a2211c8: retabsppc 0xfffffe000a220cb8
+ 0xfffffe000a124bb8: retabsppc 0xfffffe000a1246a8
```
##### `0xfffffe000a221270` → `0xfffffe000a124c60` (31 → 31 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a2212b4: add sp, sp, #0x30
- 0xfffffe000a2212b8: retabsppc 0xfffffe000a221274
+ 0xfffffe000a124ca8: retabsppc 0xfffffe000a124c64
```
##### `0xfffffe000a2212ec` → `0xfffffe000a124cdc` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a221418: add sp, sp, #0x50
- 0xfffffe000a22141c: autibsppc 0xfffffe000a2212f0
+ 0xfffffe000a124e0c: autibsppc 0xfffffe000a124ce0
```
##### `0xfffffe000a221450` → `0xfffffe000a124e40` (45 → 45 instrs)
```diff
  0xfffffe000a2214fc: ldp x22, x21, [sp], #0x30
- 0xfffffe000a221500: retabsppc 0xfffffe000a221454
+ 0xfffffe000a124ef0: retabsppc 0xfffffe000a124e44
```
##### `0xfffffe000a221504` → `0xfffffe000a124ef4` (13 → 13 instrs)
```diff
  0xfffffe000a221530: ldp x20, x19, [sp], #0x20
- 0xfffffe000a221534: retabsppc 0xfffffe000a221508
+ 0xfffffe000a124f24: retabsppc 0xfffffe000a124ef8
```
##### `0xfffffe000a221554` → `0xfffffe000a124f44` (39 → 39 instrs)
```diff
  0xfffffe000a2215e4: ldp x22, x21, [sp], #0x30
- 0xfffffe000a2215e8: autibsppc 0xfffffe000a221554
+ 0xfffffe000a124fd8: autibsppc 0xfffffe000a124f44
```
##### `0xfffffe000a2215f0` → `0xfffffe000a124fe0` (60 → 60 instrs)
```diff
  0xfffffe000a2216d8: ldp x22, x21, [sp], #0x30
- 0xfffffe000a2216dc: retabsppc 0xfffffe000a2215f4
+ 0xfffffe000a1250cc: retabsppc 0xfffffe000a124fe4
```
##### `0xfffffe000a2216e0` → `0xfffffe000a1250d0` (39 → 39 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a221750: add sp, sp, #0x40
- 0xfffffe000a221754: retabsppc 0xfffffe000a2216e4
+ 0xfffffe000a125144: retabsppc 0xfffffe000a1250d4
```
##### `0xfffffe000a2217ac` → `0xfffffe000a12519c` (209 → 209 instrs — refs: 'pt-region-%d', '/IODART.cpp', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a221a54: add sp, sp, #0x110
- 0xfffffe000a221a58: retabsppc 0xfffffe000a2217b0
+ 0xfffffe000a125448: retabsppc 0xfffffe000a1251a0
```
##### `0xfffffe000a221af0` → `0xfffffe000a1254e0` (83 → 83 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a221c04: add sp, sp, #0x30
- 0xfffffe000a221c08: retabsppc 0xfffffe000a221af4
+ 0xfffffe000a1255f8: retabsppc 0xfffffe000a1254e4
```
##### `0xfffffe000a221c3c` → `0xfffffe000a12562c` (77 → 77 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a221d14: add sp, sp, #0x70
- 0xfffffe000a221d18: retabsppc 0xfffffe000a221c40
+ 0xfffffe000a125708: retabsppc 0xfffffe000a125630
```
##### `0xfffffe000a221d70` → `0xfffffe000a125760` (109 → 109 instrs — refs: '%s(%d): L%u(%d) page table @ %p:\n', '  %016llx', '%s L%u(%d): %04X:')
```diff
  0xfffffe000a221e38: add sp, sp, #0x1a0
- 0xfffffe000a221e3c: retabsppc 0xfffffe000a221d74
+ 0xfffffe000a12582c: retabsppc 0xfffffe000a125764
```
##### `0xfffffe000a221f24` → `0xfffffe000a125914` (50 → 50 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a221f9c: add sp, sp, #0x30
- 0xfffffe000a221fa0: retabsppc 0xfffffe000a221f28
+ 0xfffffe000a125990: retabsppc 0xfffffe000a125918
```
##### `0xfffffe000a221fec` → `0xfffffe000a1259dc` (648 → 648 instrs — refs: 'real-time', 'l%u-tt-%u', '/IODART.cpp')
```diff
  0xfffffe000a222940: add sp, sp, #0x130
- 0xfffffe000a222944: retabsppc 0xfffffe000a221ff0
+ 0xfffffe000a126334: retabsppc 0xfffffe000a1259e0
```
##### `0xfffffe000a222a58` → `0xfffffe000a126448` (57 → 57 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a222aec: add sp, sp, #0x30
- 0xfffffe000a222af0: retabsppc 0xfffffe000a222a5c
+ 0xfffffe000a1264e0: retabsppc 0xfffffe000a12644c
```
##### `0xfffffe000a222b88` → `0xfffffe000a126578` (43 → 43 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a222c08: add sp, sp, #0x40
- 0xfffffe000a222c0c: retabsppc 0xfffffe000a222b8c
+ 0xfffffe000a1265fc: retabsppc 0xfffffe000a12657c
```
##### `0xfffffe000a222c58` → `0xfffffe000a126648` (42 → 42 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a222cc8: add sp, sp, #0x40
- 0xfffffe000a222ccc: autibsppc 0xfffffe000a222c5c
+ 0xfffffe000a1266bc: autibsppc 0xfffffe000a12664c
```
##### `0xfffffe000a223160` → `0xfffffe000a126b50` (40 → 40 instrs)
```diff
  0xfffffe000a2231f8: ldp x24, x23, [sp], #0x40
- 0xfffffe000a2231fc: retabsppc 0xfffffe000a223164
+ 0xfffffe000a126bec: retabsppc 0xfffffe000a126b54
```
##### `0xfffffe000a223218` → `0xfffffe000a126c08` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a223350: add sp, sp, #0x70
- 0xfffffe000a223354: retabsppc 0xfffffe000a22321c
+ 0xfffffe000a126d44: retabsppc 0xfffffe000a126c0c
```
##### `0xfffffe000a22337c` → `0xfffffe000a126d6c` (171 → 171 instrs — refs: '_errorHandlerUnregister', 'IODART', '(%s) %s::%s: client_function=%p,%p clientObject=%p,%p client')
```diff
  0xfffffe000a2235ec: add sp, sp, #0xd0
- 0xfffffe000a2235f0: retabsppc 0xfffffe000a223380
+ 0xfffffe000a126fe0: retabsppc 0xfffffe000a126d70
```
##### `0xfffffe000a223664` → `0xfffffe000a127054` (13 → 13 instrs)
```diff
  0xfffffe000a223690: add sp, sp, #0x20
- 0xfffffe000a223694: retabsppc 0xfffffe000a223668
+ 0xfffffe000a127084: retabsppc 0xfffffe000a127058
```
##### `0xfffffe000a223698` → `0xfffffe000a127088` (19 → 19 instrs)
```diff
  0xfffffe000a2236dc: ldp x20, x19, [sp], #0x20
- 0xfffffe000a2236e0: retabsppc 0xfffffe000a22369c
+ 0xfffffe000a1270d0: retabsppc 0xfffffe000a12708c
```
##### `0xfffffe000a22376c` → `0xfffffe000a12715c` (19 → 19 instrs — refs: 'IODARTMapperNub')
```diff
  0xfffffe000a2237b0: ldp x29, x30, [sp], #0x10
- 0xfffffe000a2237b4: retabsppc 0xfffffe000a223770
+ 0xfffffe000a1271a4: retabsppc 0xfffffe000a127160
```
##### `0xfffffe000a2237c0` → `0xfffffe000a1271b0` (14 → 14 instrs)
```diff
  0xfffffe000a2237f0: ldp x29, x30, [sp], #0x10
- 0xfffffe000a2237f4: retabsppc 0xfffffe000a2237c4
+ 0xfffffe000a1271e4: retabsppc 0xfffffe000a1271b4
```
##### `0xfffffe000a2237f8` → `0xfffffe000a1271e8` (14 → 14 instrs)
```diff
  0xfffffe000a223828: ldp x29, x30, [sp], #0x10
- 0xfffffe000a22382c: retabsppc 0xfffffe000a2237fc
+ 0xfffffe000a12721c: retabsppc 0xfffffe000a1271ec
```
##### `0xfffffe000a223840` → `0xfffffe000a127230` (15 → 15 instrs)
```diff
  0xfffffe000a223870: ldp x20, x19, [sp], #0x20
- 0xfffffe000a223874: autibsppc 0xfffffe000a223844
+ 0xfffffe000a127264: autibsppc 0xfffffe000a127234
```
##### `0xfffffe000a2238a4` → `0xfffffe000a127294` (19 → 19 instrs — refs: 'IODARTMapperNub')
```diff
  0xfffffe000a2238e8: ldp x29, x30, [sp], #0x10
- 0xfffffe000a2238ec: retabsppc 0xfffffe000a2238a8
+ 0xfffffe000a1272dc: retabsppc 0xfffffe000a127298
```
##### `0xfffffe000a2238f0` → `0xfffffe000a1272e0` (27 → 27 instrs)
```diff
  0xfffffe000a223954: ldp x20, x19, [sp], #0x20
- 0xfffffe000a223958: retabsppc 0xfffffe000a2238f4
+ 0xfffffe000a127348: retabsppc 0xfffffe000a1272e4
```
</details>
