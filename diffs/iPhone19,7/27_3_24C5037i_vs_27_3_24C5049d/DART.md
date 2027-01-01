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
| `0xfffffe0008db2b30` | `0xfffffe0008d1c200` | `69 → 69` | `2` | — |
| `0xfffffe0008db4ca4` | `0xfffffe0008d1e374` | `99 → 99` | `2` | `_interruptAction`, `AppleGen3DART`, `(%s) %s::%s: DART interrupt while dirty shutdown is in progress\…`, `(%s) %s::%s: Spurious DART/SMMU interrupt: interrupt index %d\n` |
| `0xfffffe0008db5548` | `0xfffffe0008d1ec18` | `415 → 415` | `2` | `SMMU`, `DART`, ` after shutdown`, `_fatalException`, +28 more |
| `0xfffffe0008db6e0c` | `0xfffffe0008d204dc` | `28 → 28` | `2` | — |
| `0xfffffe0008dba5bc` | `0xfffffe0008d23c8c` | `698 → 698` | `2` | `AppleHxDARTSPTM.cpp`, `"dart (%s): remapping allowed only for read-only mapping, iova %…`, `"dart (%s): map_idx oob %zu" @%s:%d`, `"dart (%s): pa %#llx len %#lx wraps around" @%s:%d`, +8 more |
| `0xfffffe0008daf440` | `0xfffffe0008d18b10` | `19 → 19` | `1` | `AppleGen3DART` |
| `0xfffffe0008daf494` | `0xfffffe0008d18b64` | `14 → 14` | `1` | — |
| `0xfffffe0008daf4cc` | `0xfffffe0008d18b9c` | `14 → 14` | `1` | — |
| `0xfffffe0008daf514` | `0xfffffe0008d18be4` | `15 → 15` | `1` | — |
| `0xfffffe0008daf578` | `0xfffffe0008d18c48` | `19 → 19` | `1` | `AppleGen3DART` |
| `0xfffffe0008daf5c4` | `0xfffffe0008d18c94` | `27 → 27` | `1` | — |
| `0xfffffe0008daf644` | `0xfffffe0008d18d14` | `23 → 23` | `1` | — |
| `0xfffffe0008daf6a0` | `0xfffffe0008d18d70` | `23 → 23` | `1` | — |
| `0xfffffe0008daf6fc` | `0xfffffe0008d18dcc` | `539 → 539` | `1` | `start`, `AppleGen3DART`, `(%s) %s::%s: Full state capture log option ignored -- requires l…`, `dart-id`, +10 more |
| `0xfffffe0008daff68` | `0xfffffe0008d19638` | `763 → 763` | `1` | `sids`, `bypass`, `bypass-address`, `pio-granularity`, +46 more |
| `0xfffffe0008db0b54` | `0xfffffe0008d1a224` | `1295 → 1295` | `1` | `protection-granularity`, `vm-size`, `vm-base`, `vm-alignment`, +20 more |
| `0xfffffe0008db1f90` | `0xfffffe0008d1b660` | `74 → 74` | `1` | `_dartSetupInstance`, ` %s completed for %s instance %d`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008db20b8` | `0xfffffe0008d1b788` | `42 → 42` | `1` | `_smmuSetup`, ` %s completed for %s`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008db2160` | `0xfffffe0008d1b830` | `96 → 96` | `1` | `_smmuSetupInstance`, ` %s completed for %s instance %d`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008db22e0` | `0xfffffe0008d1b9b0` | `501 → 501` | `1` | `dual-vc-llt-workaround-%d`, `filter-data-instance-%d`, `dapf-instance-%d`, `allow-dram-apf-slices-%d`, +8 more |
| `0xfffffe0008db2ac8` | `0xfffffe0008d1c198` | `26 → 26` | `1` | — |
| `0xfffffe0008db2c44` | `0xfffffe0008d1c314` | `65 → 65` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008db2d48` | `0xfffffe0008d1c418` | `29 → 29` | `1` | — |
| `0xfffffe0008db2dbc` | `0xfffffe0008d1c48c` | `50 → 50` | `1` | — |
| `0xfffffe0008db2e84` | `0xfffffe0008d1c554` | `80 → 80` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008db32c4` | `0xfffffe0008d1c994` | `64 → 64` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008db33c4` | `0xfffffe0008d1ca94` | `140 → 140` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008db35f4` | `0xfffffe0008d1ccc4` | `85 → 85` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008db3748` | `0xfffffe0008d1ce18` | `65 → 65` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0008db384c` | `0xfffffe0008d1cf1c` | `113 → 113` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleGen3DART.cpp`, `"%s: failed to create dynamic SID %u for mapper %p: 0x%x" @%s:%d` |
| `0xfffffe0008db3a10` | `0xfffffe0008d1d0e0` | `142 → 142` | `1` | `AppleGen3DART.cpp`, `"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffe0008db3c64` | `0xfffffe0008d1d334` | `35 → 35` | `1` | — |
| `0xfffffe0008db3cf0` | `0xfffffe0008d1d3c0` | `23 → 23` | `1` | — |
| `0xfffffe0008db3d4c` | `0xfffffe0008d1d41c` | `123 → 123` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008db3f38` | `0xfffffe0008d1d608` | `43 → 43` | `1` | — |
| `0xfffffe0008db3fe4` | `0xfffffe0008d1d6b4` | `26 → 26` | `1` | — |
| `0xfffffe0008db404c` | `0xfffffe0008d1d71c` | `143 → 143` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0008db42e8` | `0xfffffe0008d1d9b8` | `176 → 176` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0008db45a8` | `0xfffffe0008d1dc78` | `190 → 190` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleGen3DART.cpp`, `(%s) %s:%u: VERIFY failed`, +2 more |
| `0xfffffe0008db48a0` | `0xfffffe0008d1df70` | `109 → 109` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0008db4a54` | `0xfffffe0008d1e124` | `65 → 65` | `1` | — |
| `0xfffffe0008db4b78` | `0xfffffe0008d1e248` | `75 → 75` | `1` | `%s-%d`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008db4e38` | `0xfffffe0008d1e508` | `62 → 62` | `1` | — |
| `0xfffffe0008db4f30` | `0xfffffe0008d1e600` | `114 → 114` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleGen3DART.cpp`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0008db50f8` | `0xfffffe0008d1e7c8` | `215 → 215` | `1` | `AppleGen3DART.cpp`, `"%s (%p): Segment table changed: md %p page %#x segmentRefs[%#ll…`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffe0008db545c` | `0xfffffe0008d1eb2c` | `59 → 59` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008db5bc4` | `0xfffffe0008d1f294` | `255 → 255` | `1` | `read`, `write`, ` after shutdown`, ` when unavailable`, +11 more |
| `0xfffffe0008db6000` | `0xfffffe0008d1f6d0` | `304 → 304` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008db64c0` | `0xfffffe0008d1fb90` | `231 → 231` | `1` | — |
| `0xfffffe0008db685c` | `0xfffffe0008d1ff2c` | `55 → 55` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008db6938` | `0xfffffe0008d20008` | `55 → 55` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008db6a14` | `0xfffffe0008d200e4` | `175 → 175` | `1` | `_handleInterrupt`, `AppleGen3DART`, `(%s) %s::%s: DART interrupt while disabled by the client\n` |
| `0xfffffe0008db6cdc` | `0xfffffe0008d203ac` | `29 → 29` | `1` | — |
| `0xfffffe0008db6d50` | `0xfffffe0008d20420` | `47 → 47` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008db6e7c` | `0xfffffe0008d2054c` | `97 → 97` | `1` | — |
| `0xfffffe0008db7010` | `0xfffffe0008d206e0` | `123 → 123` | `1` | — |
| `0xfffffe0008db71fc` | `0xfffffe0008d208cc` | `86 → 86` | `1` | — |
| `0xfffffe0008db7354` | `0xfffffe0008d20a24` | `644 → 644` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008db7d6c` | `0xfffffe0008d2143c` | `170 → 170` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleGen3DART.cpp` |
| `0xfffffe0008db8014` | `0xfffffe0008d216e4` | `44 → 44` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| … | … | … | … | _33 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 93)</i></summary>

##### `0xfffffe0008db2b30` → `0xfffffe0008d1c200` (69 → 69 instrs)
```diff
  0xfffffe0008db2b7c: ldp x22, x21, [sp], #0x30
- 0xfffffe0008db2b80: autibsppc 0xfffffe0008db2b34
+ 0xfffffe0008d1c250: autibsppc 0xfffffe0008d1c204
  0xfffffe0008db2c34: ldp x22, x21, [sp], #0x30
- 0xfffffe0008db2c38: retabsppc 0xfffffe0008db2b34
+ 0xfffffe0008d1c308: retabsppc 0xfffffe0008d1c204
```
##### `0xfffffe0008db4ca4` → `0xfffffe0008d1e374` (99 → 99 instrs — refs: '_interruptAction', 'AppleGen3DART', '(%s) %s::%s: DART interrupt while dirty shutdown is in progr')
```diff
  0xfffffe0008db4dcc: add sp, sp, #0x50
- 0xfffffe0008db4dd0: retabsppc 0xfffffe0008db4ca8
+ 0xfffffe0008d1e4a0: retabsppc 0xfffffe0008d1e378
  0xfffffe0008db4e18: add sp, sp, #0x50
- 0xfffffe0008db4e1c: autibsppc 0xfffffe0008db4ca8
+ 0xfffffe0008d1e4ec: autibsppc 0xfffffe0008d1e378
```
##### `0xfffffe0008db5548` → `0xfffffe0008d1ec18` (415 → 415 instrs — refs: 'SMMU', 'DART', ' after shutdown')
```diff
  0xfffffe0008db5874: add sp, sp, #0xc0
- 0xfffffe0008db5878: retabsppc 0xfffffe0008db554c
+ 0xfffffe0008d1ef48: retabsppc 0xfffffe0008d1ec1c
  0xfffffe0008db58ac: ldrsw x16, [x17, x16, lsl #2]
- 0xfffffe0008db58b0: adr x17, 0xfffffe0008db58b0
+ 0xfffffe0008d1ef80: adr x17, 0xfffffe0008d1ef80
```
##### `0xfffffe0008db6e0c` → `0xfffffe0008d204dc` (28 → 28 instrs)
```diff
  0xfffffe0008db6e64: ldp x20, x19, [sp], #0x20
- 0xfffffe0008db6e68: autibsppc 0xfffffe0008db6e10
+ 0xfffffe0008d20538: autibsppc 0xfffffe0008d204e0
  0xfffffe0008db6e74: ldp x20, x19, [sp], #0x20
- 0xfffffe0008db6e78: retabsppc 0xfffffe0008db6e10
+ 0xfffffe0008d20548: retabsppc 0xfffffe0008d204e0
```
##### `0xfffffe0008dba5bc` → `0xfffffe0008d23c8c` (698 → 698 instrs — refs: 'AppleHxDARTSPTM.cpp', '"dart (%s): remapping allowed only for read-only mapping, io', '"dart (%s): map_idx oob %zu" @%s:%d')
```diff
  0xfffffe0008dba618: add sp, sp, #0x140
- 0xfffffe0008dba61c: autibsppc 0xfffffe0008dba5c0
+ 0xfffffe0008d23cec: autibsppc 0xfffffe0008d23c90
  0xfffffe0008dba6e8: add sp, sp, #0x140
- 0xfffffe0008dba6ec: retabsppc 0xfffffe0008dba5c0
+ 0xfffffe0008d23dbc: retabsppc 0xfffffe0008d23c90
```
##### `0xfffffe0008daf440` → `0xfffffe0008d18b10` (19 → 19 instrs — refs: 'AppleGen3DART')
```diff
  0xfffffe0008daf484: ldp x29, x30, [sp], #0x10
- 0xfffffe0008daf488: retabsppc 0xfffffe0008daf444
+ 0xfffffe0008d18b58: retabsppc 0xfffffe0008d18b14
```
##### `0xfffffe0008daf494` → `0xfffffe0008d18b64` (14 → 14 instrs)
```diff
  0xfffffe0008daf4c4: ldp x29, x30, [sp], #0x10
- 0xfffffe0008daf4c8: retabsppc 0xfffffe0008daf498
+ 0xfffffe0008d18b98: retabsppc 0xfffffe0008d18b68
```
##### `0xfffffe0008daf4cc` → `0xfffffe0008d18b9c` (14 → 14 instrs)
```diff
  0xfffffe0008daf4fc: ldp x29, x30, [sp], #0x10
- 0xfffffe0008daf500: retabsppc 0xfffffe0008daf4d0
+ 0xfffffe0008d18bd0: retabsppc 0xfffffe0008d18ba0
```
##### `0xfffffe0008daf514` → `0xfffffe0008d18be4` (15 → 15 instrs)
```diff
  0xfffffe0008daf544: ldp x20, x19, [sp], #0x20
- 0xfffffe0008daf548: autibsppc 0xfffffe0008daf518
+ 0xfffffe0008d18c18: autibsppc 0xfffffe0008d18be8
```
##### `0xfffffe0008daf578` → `0xfffffe0008d18c48` (19 → 19 instrs — refs: 'AppleGen3DART')
```diff
  0xfffffe0008daf5bc: ldp x29, x30, [sp], #0x10
- 0xfffffe0008daf5c0: retabsppc 0xfffffe0008daf57c
+ 0xfffffe0008d18c90: retabsppc 0xfffffe0008d18c4c
```
##### `0xfffffe0008daf5c4` → `0xfffffe0008d18c94` (27 → 27 instrs)
```diff
  0xfffffe0008daf628: ldp x20, x19, [sp], #0x20
- 0xfffffe0008daf62c: retabsppc 0xfffffe0008daf5c8
+ 0xfffffe0008d18cfc: retabsppc 0xfffffe0008d18c98
```
##### `0xfffffe0008daf644` → `0xfffffe0008d18d14` (23 → 23 instrs)
```diff
  0xfffffe0008daf698: ldp x20, x19, [sp], #0x20
- 0xfffffe0008daf69c: retabsppc 0xfffffe0008daf648
+ 0xfffffe0008d18d6c: retabsppc 0xfffffe0008d18d18
```
##### `0xfffffe0008daf6a0` → `0xfffffe0008d18d70` (23 → 23 instrs)
```diff
  0xfffffe0008daf6f4: ldp x20, x19, [sp], #0x20
- 0xfffffe0008daf6f8: retabsppc 0xfffffe0008daf6a4
+ 0xfffffe0008d18dc8: retabsppc 0xfffffe0008d18d74
```
##### `0xfffffe0008daf6fc` → `0xfffffe0008d18dcc` (539 → 539 instrs — refs: 'start', 'AppleGen3DART', '(%s) %s::%s: Full state capture log option ignored -- requir')
```diff
  0xfffffe0008dafe9c: ldp x28, x27, [sp], #0x60
- 0xfffffe0008dafea0: retabsppc 0xfffffe0008daf700
+ 0xfffffe0008d19570: retabsppc 0xfffffe0008d18dd0
```
##### `0xfffffe0008daff68` → `0xfffffe0008d19638` (763 → 763 instrs — refs: 'sids', 'bypass', 'bypass-address')
```diff
  0xfffffe0008db0a7c: add sp, sp, #0x70
- 0xfffffe0008db0a80: retabsppc 0xfffffe0008daff6c
+ 0xfffffe0008d1a150: retabsppc 0xfffffe0008d1963c
```
##### `0xfffffe0008db0b54` → `0xfffffe0008d1a224` (1295 → 1295 instrs — refs: 'protection-granularity', 'vm-size', 'vm-base')
```diff
  0xfffffe0008db1c58: add sp, sp, #0x190
- 0xfffffe0008db1c5c: retabsppc 0xfffffe0008db0b58
+ 0xfffffe0008d1b32c: retabsppc 0xfffffe0008d1a228
```
##### `0xfffffe0008db1f90` → `0xfffffe0008d1b660` (74 → 74 instrs — refs: '_dartSetupInstance', ' %s completed for %s instance %d', '/AppleGen3DART.cpp')
```diff
  0xfffffe0008db2080: add sp, sp, #0x50
- 0xfffffe0008db2084: retabsppc 0xfffffe0008db1f94
+ 0xfffffe0008d1b754: retabsppc 0xfffffe0008d1b664
```
##### `0xfffffe0008db20b8` → `0xfffffe0008d1b788` (42 → 42 instrs — refs: '_smmuSetup', ' %s completed for %s', '/AppleGen3DART.cpp')
```diff
  0xfffffe0008db2134: add sp, sp, #0x30
- 0xfffffe0008db2138: retabsppc 0xfffffe0008db20bc
+ 0xfffffe0008d1b808: retabsppc 0xfffffe0008d1b78c
```
##### `0xfffffe0008db2160` → `0xfffffe0008d1b830` (96 → 96 instrs — refs: '_smmuSetupInstance', ' %s completed for %s instance %d', '/AppleGen3DART.cpp')
```diff
  0xfffffe0008db229c: add sp, sp, #0x60
- 0xfffffe0008db22a0: retabsppc 0xfffffe0008db2164
+ 0xfffffe0008d1b970: retabsppc 0xfffffe0008d1b834
```
##### `0xfffffe0008db22e0` → `0xfffffe0008d1b9b0` (501 → 501 instrs — refs: 'dual-vc-llt-workaround-%d', 'filter-data-instance-%d', 'dapf-instance-%d')
```diff
  0xfffffe0008db297c: ldp x28, x27, [sp], #0x60
- 0xfffffe0008db2980: retabsppc 0xfffffe0008db22e4
+ 0xfffffe0008d1c050: retabsppc 0xfffffe0008d1b9b4
```
##### `0xfffffe0008db2ac8` → `0xfffffe0008d1c198` (26 → 26 instrs)
```diff
  0xfffffe0008db2b24: ldp x22, x21, [sp], #0x30
- 0xfffffe0008db2b28: autibsppc 0xfffffe0008db2ac8
+ 0xfffffe0008d1c1f8: autibsppc 0xfffffe0008d1c198
```
##### `0xfffffe0008db2c44` → `0xfffffe0008d1c314` (65 → 65 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008db2d10: add sp, sp, #0x50
- 0xfffffe0008db2d14: retabsppc 0xfffffe0008db2c48
+ 0xfffffe0008d1c3e4: retabsppc 0xfffffe0008d1c318
```
##### `0xfffffe0008db2d48` → `0xfffffe0008d1c418` (29 → 29 instrs)
```diff
  0xfffffe0008db2db4: ldp x22, x21, [sp], #0x30
- 0xfffffe0008db2db8: retabsppc 0xfffffe0008db2d4c
+ 0xfffffe0008d1c488: retabsppc 0xfffffe0008d1c41c
```
##### `0xfffffe0008db2dbc` → `0xfffffe0008d1c48c` (50 → 50 instrs)
```diff
  0xfffffe0008db2e7c: ldp x20, x19, [sp], #0x20
- 0xfffffe0008db2e80: retabsppc 0xfffffe0008db2dc0
+ 0xfffffe0008d1c550: retabsppc 0xfffffe0008d1c490
```
##### `0xfffffe0008db2e84` → `0xfffffe0008d1c554` (80 → 80 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008db2f98: add sp, sp, #0x50
- 0xfffffe0008db2f9c: retabsppc 0xfffffe0008db2e88
+ 0xfffffe0008d1c66c: retabsppc 0xfffffe0008d1c558
```
##### `0xfffffe0008db32c4` → `0xfffffe0008d1c994` (64 → 64 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008db3380: add sp, sp, #0x60
- 0xfffffe0008db3384: retabsppc 0xfffffe0008db32c8
+ 0xfffffe0008d1ca54: retabsppc 0xfffffe0008d1c998
```
##### `0xfffffe0008db33c4` → `0xfffffe0008d1ca94` (140 → 140 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008db35bc: add sp, sp, #0x60
- 0xfffffe0008db35c0: retabsppc 0xfffffe0008db33c8
+ 0xfffffe0008d1cc90: retabsppc 0xfffffe0008d1ca98
```
##### `0xfffffe0008db35f4` → `0xfffffe0008d1ccc4` (85 → 85 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008db371c: add sp, sp, #0x60
- 0xfffffe0008db3720: retabsppc 0xfffffe0008db35f8
+ 0xfffffe0008d1cdf0: retabsppc 0xfffffe0008d1ccc8
```
##### `0xfffffe0008db3748` → `0xfffffe0008d1ce18` (65 → 65 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0008db37f0: add sp, sp, #0x50
- 0xfffffe0008db37f4: retabsppc 0xfffffe0008db374c
+ 0xfffffe0008d1cec4: retabsppc 0xfffffe0008d1ce1c
```
##### `0xfffffe0008db384c` → `0xfffffe0008d1cf1c` (113 → 113 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleGen3DART.cpp')
```diff
  0xfffffe0008db3998: add sp, sp, #0x60
- 0xfffffe0008db399c: retabsppc 0xfffffe0008db3850
+ 0xfffffe0008d1d06c: retabsppc 0xfffffe0008d1cf20
```
##### `0xfffffe0008db3a10` → `0xfffffe0008d1d0e0` (142 → 142 instrs — refs: 'AppleGen3DART.cpp', '"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d', '/AppleGen3DART.cpp')
```diff
  0xfffffe0008db3bf4: add sp, sp, #0x70
- 0xfffffe0008db3bf8: retabsppc 0xfffffe0008db3a14
+ 0xfffffe0008d1d2c8: retabsppc 0xfffffe0008d1d0e4
```
##### `0xfffffe0008db3c64` → `0xfffffe0008d1d334` (35 → 35 instrs)
```diff
  0xfffffe0008db3ce8: ldp x20, x19, [sp], #0x20
- 0xfffffe0008db3cec: retabsppc 0xfffffe0008db3c68
+ 0xfffffe0008d1d3bc: retabsppc 0xfffffe0008d1d338
```
##### `0xfffffe0008db3cf0` → `0xfffffe0008d1d3c0` (23 → 23 instrs)
```diff
  0xfffffe0008db3d40: ldp x22, x21, [sp], #0x30
- 0xfffffe0008db3d44: autibsppc 0xfffffe0008db3cf4
+ 0xfffffe0008d1d414: autibsppc 0xfffffe0008d1d3c4
```
##### `0xfffffe0008db3d4c` → `0xfffffe0008d1d41c` (123 → 123 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008db3f0c: add sp, sp, #0x50
- 0xfffffe0008db3f10: retabsppc 0xfffffe0008db3d50
+ 0xfffffe0008d1d5e0: retabsppc 0xfffffe0008d1d420
```
##### `0xfffffe0008db3f38` → `0xfffffe0008d1d608` (43 → 43 instrs)
```diff
  0xfffffe0008db3fdc: ldp x24, x23, [sp], #0x40
- 0xfffffe0008db3fe0: retabsppc 0xfffffe0008db3f3c
+ 0xfffffe0008d1d6b0: retabsppc 0xfffffe0008d1d60c
```
##### `0xfffffe0008db3fe4` → `0xfffffe0008d1d6b4` (26 → 26 instrs)
```diff
  0xfffffe0008db4038: ldp x20, x19, [sp], #0x20
- 0xfffffe0008db403c: autibsppc 0xfffffe0008db3fe8
+ 0xfffffe0008d1d70c: autibsppc 0xfffffe0008d1d6b8
```
##### `0xfffffe0008db404c` → `0xfffffe0008d1d71c` (143 → 143 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0008db4204: add sp, sp, #0x90
- 0xfffffe0008db4208: retabsppc 0xfffffe0008db4050
+ 0xfffffe0008d1d8d8: retabsppc 0xfffffe0008d1d720
```
##### `0xfffffe0008db42e8` → `0xfffffe0008d1d9b8` (176 → 176 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0008db4500: add sp, sp, #0xa0
- 0xfffffe0008db4504: retabsppc 0xfffffe0008db42ec
+ 0xfffffe0008d1dbd4: retabsppc 0xfffffe0008d1d9bc
```
##### `0xfffffe0008db45a8` → `0xfffffe0008d1dc78` (190 → 190 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleGen3DART.cpp')
```diff
  0xfffffe0008db47a0: add sp, sp, #0xd0
- 0xfffffe0008db47a4: retabsppc 0xfffffe0008db45ac
+ 0xfffffe0008d1de74: retabsppc 0xfffffe0008d1dc7c
```
##### `0xfffffe0008db48a0` → `0xfffffe0008d1df70` (109 → 109 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0008db49dc: add sp, sp, #0x60
- 0xfffffe0008db49e0: retabsppc 0xfffffe0008db48a4
+ 0xfffffe0008d1e0b0: retabsppc 0xfffffe0008d1df74
```
</details>

## `com.apple.driver.AudioSharedDARTMapperProxy` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe0007de2a20` → `0xfffffe0007dbbea0`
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
| `0xfffffe000aac8e64` | `0xfffffe000a9cdacc` | `285 → 279` | `107` | — |
| `0xfffffe000aac6264` | `0xfffffe000a9caf34` | `208 → 202` | `106` | — |
| `0xfffffe000aac951c` | `0xfffffe000a9ce148` | `90 → 151` | `61` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000aac98c8` | `0xfffffe000a9ce5c4` | `89 → 150` | `61` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000aac92d8` | `0xfffffe000a9cdf28` | `145 → 136` | `30` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aac9690` | `0xfffffe000a9ce3b0` | `142 → 133` | `30` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aac6e38` | `0xfffffe000a9cbaf0` | `407 → 401` | `27` | — |
| `0xfffffe000aac8210` | `0xfffffe000a9cceb0` | `151 → 144` | `16` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aac846c` | `0xfffffe000a9cd0f0` | `170 → 163` | `13` | — |
| `0xfffffe000aac6c68` | `0xfffffe000a9cb920` | `22 → 22` | `5` | — |
| `0xfffffe000aac6cc0` | `0xfffffe000a9cb978` | `29 → 29` | `5` | — |
| `0xfffffe000aac6d7c` | `0xfffffe000a9cba34` | `47 → 47` | `5` | — |
| `0xfffffe000aac7c78` | `0xfffffe000a9cc918` | `139 → 139` | `5` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aac9c9c` | `0xfffffe000a9cea8c` | `102 → 102` | `5` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aac7ea4` | `0xfffffe000a9ccb44` | `152 → 152` | `2` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000aac8a74` | `0xfffffe000a9cd6dc` | `93 → 93` | `2` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aac9e34` | `0xfffffe000a9cec24` | `101 → 101` | `2` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000aac4e20` | `0xfffffe000a9c9af0` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000aac4e74` | `0xfffffe000a9c9b44` | `15 → 15` | `1` | — |
| `0xfffffe000aac4eb0` | `0xfffffe000a9c9b80` | `15 → 15` | `1` | — |
| `0xfffffe000aac4eec` | `0xfffffe000a9c9bbc` | `38 → 38` | `1` | — |
| `0xfffffe000aac4f84` | `0xfffffe000a9c9c54` | `38 → 38` | `1` | — |
| `0xfffffe000aac501c` | `0xfffffe000a9c9cec` | `15 → 15` | `1` | — |
| `0xfffffe000aac5080` | `0xfffffe000a9c9d50` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000aac50cc` | `0xfffffe000a9c9d9c` | `28 → 28` | `1` | — |
| `0xfffffe000aac5150` | `0xfffffe000a9c9e20` | `24 → 24` | `1` | — |
| `0xfffffe000aac51b0` | `0xfffffe000a9c9e80` | `24 → 24` | `1` | — |
| `0xfffffe000aac5210` | `0xfffffe000a9c9ee0` | `156 → 156` | `1` | — |
| `0xfffffe000aac5480` | `0xfffffe000a9ca150` | `56 → 56` | `1` | — |
| `0xfffffe000aac5560` | `0xfffffe000a9ca230` | `106 → 106` | `1` | — |
| `0xfffffe000aac5708` | `0xfffffe000a9ca3d8` | `21 → 21` | `1` | — |
| `0xfffffe000aac5780` | `0xfffffe000a9ca450` | `21 → 21` | `1` | — |
| `0xfffffe000aac57d4` | `0xfffffe000a9ca4a4` | `18 → 18` | `1` | — |
| `0xfffffe000aac581c` | `0xfffffe000a9ca4ec` | `15 → 15` | `1` | — |
| `0xfffffe000aac5860` | `0xfffffe000a9ca530` | `21 → 21` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000aac58c4` | `0xfffffe000a9ca594` | `7 → 7` | `1` | `/Library/Caches/com.apple.xbs/3C673598-3FEA-4BC4-8B07-1A4970AAF8…`, `/Library/Caches/com.apple.xbs/86B9E49E-EFB2-46FD-94DF-72AE05725D…` |
| `0xfffffe000aac5910` | `0xfffffe000a9ca5e0` | `51 → 51` | `1` | — |
| `0xfffffe000aac59dc` | `0xfffffe000a9ca6ac` | `65 → 65` | `1` | — |
| `0xfffffe000aac5ecc` | `0xfffffe000a9cab9c` | `230 → 230` | `1` | — |
| `0xfffffe000aac65a4` | `0xfffffe000a9cb25c` | `13 → 13` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aac65d8` | `0xfffffe000a9cb290` | `210 → 210` | `1` | — |
| `0xfffffe000aac6920` | `0xfffffe000a9cb5d8` | `210 → 210` | `1` | — |
| `0xfffffe000aac6d50` | `0xfffffe000a9cba08` | `11 → 11` | `1` | — |
| `0xfffffe000aac7494` | `0xfffffe000a9cc134` | `174 → 174` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aac774c` | `0xfffffe000a9cc3ec` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aac79dc` | `0xfffffe000a9cc67c` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aac8720` | `0xfffffe000a9cd388` | `95 → 95` | `1` | — |
| `0xfffffe000aac889c` | `0xfffffe000a9cd504` | `115 → 115` | `1` | — |
| `0xfffffe000aac8be8` | `0xfffffe000a9cd850` | `102 → 102` | `1` | — |
| `0xfffffe000aac8d80` | `0xfffffe000a9cd9e8` | `57 → 57` | `1` | — |
| `0xfffffe000aac9a38` | `0xfffffe000a9ce828` | `64 → 64` | `1` | — |
| `0xfffffe000aac9b38` | `0xfffffe000a9ce928` | `89 → 89` | `1` | — |
| `0xfffffe000aaca1f8` | `0xfffffe000a9ceea4` | `26 → 26` | `1` | `started` |
| `0xfffffe000aaca260` | `0xfffffe000a9cef0c` | `24 → 24` | `1` | `ret = ret == 0 ` |
| `0xfffffe000aaca2c0` | `0xfffffe000a9cef6c` | `25 → 25` | `1` | `ret = ret == 0 ` |
| `0xfffffe000aaca324` | `0xfffffe000a9cefd0` | `26 → 26` | `1` | `!((mExclaveCommsEndpoint) == nullptr)` |
| `0xfffffe000aaca38c` | `0xfffffe000a9cf038` | `26 → 26` | `1` | `!((mWorkLoop) == nullptr)` |
| `0xfffffe000aaca3f4` | `0xfffffe000a9cf0a0` | `26 → 26` | `1` | `!((provider) == nullptr)` |
| `0xfffffe000aaca45c` | `0xfffffe000a9cf108` | `26 → 26` | `1` | `ret = ret == 0 ` |
| `0xfffffe000aaca4c4` | `0xfffffe000a9cf170` | `26 → 26` | `1` | `ret = ret == 0 ` |
| … | … | … | … | _27 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 87)</i></summary>

##### `0xfffffe000aac8e64` → `0xfffffe000a9cdacc` (285 → 279 instrs)
```diff
  0xfffffe000aac8ed8: mov x20, x0
- 0xfffffe000aac8edc: cbnz w0, 0xfffffe000aac929c
+ 0xfffffe000a9cdb44: cbnz w0, 0xfffffe000a9cdeec
  0xfffffe000aac8f10: ldr w8, [sp]
- 0xfffffe000aac8f14: mov w9, #0x7472
+ 0xfffffe000a9cdb7c: mov w9, #0x6168
  0xfffffe000aac8f1c: cmp w8, w9
- 0xfffffe000aac8f20: b.gt 0xfffffe000aac8f80
- 0xfffffe000aac8f24: mov w9, #0x6b43
+ 0xfffffe000a9cdb88: b.le 0xfffffe000a9cdbf0
+ 0xfffffe000a9cdb8c: mov w9, #0x736f
+ 0xfffffe000a9cdb90: movk w9, #0x7364, lsl #16
+ 0xfffffe000a9cdb94: cmp w8, w9
+ 0xfffffe000a9cdb98: b.le 0xfffffe000a9cdc9c
+ 0xfffffe000a9cdb9c: mov w9, #0x6460
+ 0xfffffe000a9cdba0: movk w9, #0x736e, lsl #16
+ 0xfffffe000a9cdba4: cmp w8, w9
+ 0xfffffe000a9cdba8: b.le 0xfffffe000a9cdd5c
+ 0xfffffe000a9cdbac: mov w9, #0x7663
+ 0xfffffe000a9cdbb0: movk w9, #0x7370, lsl #16
+ 0xfffffe000a9cdbb4: cmp w8, w9
+ 0xfffffe000a9cdbb8: b.gt 0xfffffe000a9cde7c
+ 0xfffffe000a9cdbbc: mov w9, #0x94bc
+ 0xfffffe000a9cdbc0: movk w9, #0x8c8f, lsl #16
+ 0xfffffe000a9cdbc4: add w9, w8, w9
+ 0xfffffe000a9cdbc8: cmp w9, #0xe
+ 0xfffffe000a9cdbcc: b.hi 0xfffffe000a9cdbe4
+ 0xfffffe000a9cdbd0: mov w10, #0x1
+ 0xfffffe000a9cdbd4: lsl w9, w10, w9
+ 0xfffffe000a9cdbd8: mov w10, #0x4801
+ 0xfffffe000a9cdbdc: tst w9, w10
+ 0xfffffe000a9cdbe0: b.ne 0xfffffe000a9cde9c
+ 0xfffffe000a9cdbe4: mov w9, #0x6461
+ 0xfffffe000a9cdbe8: movk w9, #0x736e, lsl #16
+ 0xfffffe000a9cdbec: b 0xfffffe000a9cde94
+ 0xfffffe000a9cdbf0: mov w9, #0x636a
  0xfffffe000aac8f2c: cmp w8, w9
- 0xfffffe000aac8f30: b.gt 0xfffffe000aac8fdc
+ 0xfffffe000a9cdbfc: b.gt 0xfffffe000a9cdc54
  0xfffffe000aac8f3c: cmp w8, w9
- 0xfffffe000aac8f40: b.le 0xfffffe000aac9074
- 0xfffffe000aac8f44: mov w9, #0x7467
- 0xfffffe000aac8f48: movk w9, #0x6578, lsl #16
- 0xfffffe000aac8f4c: cmp w8, w9
- 0xfffffe000aac8f50: b.gt 0xfffffe000aac9160
- 0xfffffe000aac8f54: mov w9, #0x7078
- 0xfffffe000aac8f58: movk w9, #0x6164, lsl #16
- 0xfffffe000aac8f5c: cmp w8, w9
- 0xfffffe000aac8f60: b.eq 0xfffffe000aac924c
- 0xfffffe000aac8f64: mov w9, #0x744f
- 0xfffffe000aac8f68: movk w9, #0x616c, lsl #16
- 0xfffffe000aac8f6c: cmp w8, w9
- 0xfffffe000aac8f70: b.eq 0xfffffe000aac924c
- 0xfffffe000aac8f74: mov w9, #0x6820
- 0xfffffe000aac8f78: movk w9, #0x6170, lsl #16
- 0xfffffe000aac8f7c: b 0xfffffe000aac9244
- 0xfffffe000aac8f80: mov w9, #0x7268
- 0xfffffe000aac8f84: movk w9, #0x7369, lsl #16
- 0xfffffe000aac8f88: cmp w8, w9
- 0xfffffe000aac8f8c: b.gt 0xfffffe000aac9028
- 0xfffffe000aac8f90: mov w9, #0x7262
- 0xfffffe000aac8f94: movk w9, #0x7065, lsl #16
- 0xfffffe000aac8f98: cmp w8, w9
- 0xfffffe000aac8f9c: b.le 0xfffffe000aac90b8
- 0xfffffe000aac8fa0: mov w9, #0x736f
- 0xfffffe000aac8fa4: movk w9, #0x7364, lsl #16
- 0xfffffe000aac8fa8: cmp w8, w9
- 0xfffffe000aac8fac: b.gt 0xfffffe000aac918c
- 0xfffffe000aac8fb0: mov w9, #0x7263
- 0xfffffe000aac8fb4: movk w9, #0x7065, lsl #16
- 0xfffffe000aac8fb8: cmp w8, w9
- 0xfffffe000aac8fbc: b.eq 0xfffffe000aac924c
- 0xfffffe000aac8fc0: mov w9, #0x6376
- 0xfffffe000aac8fc4: movk w9, #0x7265, lsl #16
- 0xfffffe000aac8fc8: cmp w8, w9
- 0xfffffe000aac8fcc: b.eq 0xfffffe000aac924c
- 0xfffffe000aac8fd0: mov w9, #0x6641
- 0xfffffe000aac8fd4: movk w9, #0x7265, lsl #16
- 0xfffffe000aac8fd8: b 0xfffffe000aac9244
- 0xfffffe000aac8fdc: mov w9, #0x7472
- 0xfffffe000aac8fe0: movk w9, #0x6870, lsl #16
- 0xfffffe000aac8fe4: cmp w8, w9
- 0xfffffe000aac8fe8: b.le 0xfffffe000aac90f4
- 0xfffffe000aac8fec: mov w9, #0x6143
- 0xfffffe000aac8ff0: movk w9, #0x6c70, lsl #16
- 0xfffffe000aac8ff4: cmp w8, w9
- 0xfffffe000aac8ff8: b.gt 0xfffffe000aac91b8
- 0xfffffe000aac8ffc: mov w9, #0x7473
- 0xfffffe000aac9000: movk w9, #0x6870, lsl #16
- 0xfffffe000aac9004: cmp w8, w9
- 0xfffffe000aac9008: b.eq 0xfffffe000aac924c
- 0xfffffe000aac900c: mov w9, #0x6920
- 0xfffffe000aac9010: movk w9, #0x6c61, lsl #16
- 0xfffffe000aac9014: cmp w8, w9
- 0xfffffe000aac9018: b.eq 0xfffffe000aac924c
- 0xfffffe000aac901c: mov w9, #0x6f70
- 0xfffffe000aac9020: movk w9, #0x6c6f, lsl #16
- 0xfffffe000aac9024: b 0xfffffe000aac9244
- 0xfffffe000aac9028: mov w9, #0x7663
- 0xfffffe000aac902c: movk w9, #0x7370, lsl #16
- 0xfffffe000aac9030: cmp w8, w9
- 0xfffffe000aac9034: b.gt 0xfffffe000aac9130
- 0xfffffe000aac9038: mov w9, #0x6b43
- 0xfffffe000aac903c: movk w9, #0x7370, lsl #16
- 0xfffffe000aac9040: cmp w8, w9
- 0xfffffe000aac9044: b.gt 0xfffffe000aac91e4
- 0xfffffe000aac9048: mov w9, #0x7269
- 0xfffffe000aac904c: movk w9, #0x7369, lsl #16
- 0xfffffe000aac9050: cmp w8, w9
- 0xfffffe000aac9054: b.eq 0xfffffe000aac924c
- 0xfffffe000aac9058: mov w9, #0x6c62
- 0xfffffe000aac905c: movk w9, #0x736c, lsl #16
- 0xfffffe000aac9060: cmp w8, w9
- 0xfffffe000aac9064: b.eq 0xfffffe000aac924c
- 0xfffffe000aac9068: mov w9, #0x6461
- 0xfffffe000aac906c: movk w9, #0x736e, lsl #16
- 0xfffffe000aac9070: b 0xfffffe000aac9244
+ 0xfffffe000a9cdc0c: b.gt 0xfffffe000a9cdce8
  ... (107 changed ops total, truncated)
```
##### `0xfffffe000aac6264` → `0xfffffe000a9caf34` (208 → 202 instrs)
```diff
  0xfffffe000aac6264: bti c
- 0xfffffe000aac6268: mov w8, #0x7472
+ 0xfffffe000a9caf38: mov w8, #0x6168
  0xfffffe000aac6270: cmp w1, w8
- 0xfffffe000aac6274: b.gt 0xfffffe000aac62d4
- 0xfffffe000aac6278: mov w8, #0x6b43
+ 0xfffffe000a9caf44: b.le 0xfffffe000a9cafac
+ 0xfffffe000a9caf48: mov w8, #0x736f
+ 0xfffffe000a9caf4c: movk w8, #0x7364, lsl #16
+ 0xfffffe000a9caf50: cmp w1, w8
+ 0xfffffe000a9caf54: b.le 0xfffffe000a9cb058
+ 0xfffffe000a9caf58: mov w8, #0x6460
+ 0xfffffe000a9caf5c: movk w8, #0x736e, lsl #16
+ 0xfffffe000a9caf60: cmp w1, w8
+ 0xfffffe000a9caf64: b.le 0xfffffe000a9cb118
+ 0xfffffe000a9caf68: mov w8, #0x7663
+ 0xfffffe000a9caf6c: movk w8, #0x7370, lsl #16
+ 0xfffffe000a9caf70: cmp w1, w8
+ 0xfffffe000a9caf74: b.gt 0xfffffe000a9cb238
+ 0xfffffe000a9caf78: mov w8, #0x94bc
+ 0xfffffe000a9caf7c: movk w8, #0x8c8f, lsl #16
+ 0xfffffe000a9caf80: add w8, w1, w8
+ 0xfffffe000a9caf84: cmp w8, #0xe
+ 0xfffffe000a9caf88: b.hi 0xfffffe000a9cafa0
+ 0xfffffe000a9caf8c: mov w9, #0x1
+ 0xfffffe000a9caf90: lsl w8, w9, w8
+ 0xfffffe000a9caf94: mov w9, #0x4801
+ 0xfffffe000a9caf98: tst w8, w9
+ 0xfffffe000a9caf9c: b.ne 0xfffffe000a9cb258
+ 0xfffffe000a9cafa0: mov w8, #0x6461
+ 0xfffffe000a9cafa4: movk w8, #0x736e, lsl #16
+ 0xfffffe000a9cafa8: b 0xfffffe000a9cb250
+ 0xfffffe000a9cafac: mov w8, #0x636a
  0xfffffe000aac6280: cmp w1, w8
- 0xfffffe000aac6284: b.gt 0xfffffe000aac6330
+ 0xfffffe000a9cafb8: b.gt 0xfffffe000a9cb010
  0xfffffe000aac6290: cmp w1, w8
- 0xfffffe000aac6294: b.le 0xfffffe000aac63c8
- 0xfffffe000aac6298: mov w8, #0x7467
- 0xfffffe000aac629c: movk w8, #0x6578, lsl #16
- 0xfffffe000aac62a0: cmp w1, w8
- 0xfffffe000aac62a4: b.gt 0xfffffe000aac64b4
- 0xfffffe000aac62a8: mov w8, #0x7078
- 0xfffffe000aac62ac: movk w8, #0x6164, lsl #16
- 0xfffffe000aac62b0: cmp w1, w8
- 0xfffffe000aac62b4: b.eq 0xfffffe000aac65a0
- 0xfffffe000aac62b8: mov w8, #0x744f
- 0xfffffe000aac62bc: movk w8, #0x616c, lsl #16
- 0xfffffe000aac62c0: cmp w1, w8
- 0xfffffe000aac62c4: b.eq 0xfffffe000aac65a0
- 0xfffffe000aac62c8: mov w8, #0x6820
- 0xfffffe000aac62cc: movk w8, #0x6170, lsl #16
- 0xfffffe000aac62d0: b 0xfffffe000aac6598
- 0xfffffe000aac62d4: mov w8, #0x7268
- 0xfffffe000aac62d8: movk w8, #0x7369, lsl #16
- 0xfffffe000aac62dc: cmp w1, w8
- 0xfffffe000aac62e0: b.gt 0xfffffe000aac637c
- 0xfffffe000aac62e4: mov w8, #0x7262
- 0xfffffe000aac62e8: movk w8, #0x7065, lsl #16
- 0xfffffe000aac62ec: cmp w1, w8
- 0xfffffe000aac62f0: b.le 0xfffffe000aac640c
- 0xfffffe000aac62f4: mov w8, #0x736f
- 0xfffffe000aac62f8: movk w8, #0x7364, lsl #16
- 0xfffffe000aac62fc: cmp w1, w8
- 0xfffffe000aac6300: b.gt 0xfffffe000aac64e0
- 0xfffffe000aac6304: mov w8, #0x7263
- 0xfffffe000aac6308: movk w8, #0x7065, lsl #16
- 0xfffffe000aac630c: cmp w1, w8
- 0xfffffe000aac6310: b.eq 0xfffffe000aac65a0
- 0xfffffe000aac6314: mov w8, #0x6376
- 0xfffffe000aac6318: movk w8, #0x7265, lsl #16
- 0xfffffe000aac631c: cmp w1, w8
- 0xfffffe000aac6320: b.eq 0xfffffe000aac65a0
- 0xfffffe000aac6324: mov w8, #0x6641
- 0xfffffe000aac6328: movk w8, #0x7265, lsl #16
- 0xfffffe000aac632c: b 0xfffffe000aac6598
- 0xfffffe000aac6330: mov w8, #0x7472
- 0xfffffe000aac6334: movk w8, #0x6870, lsl #16
- 0xfffffe000aac6338: cmp w1, w8
- 0xfffffe000aac633c: b.le 0xfffffe000aac6448
- 0xfffffe000aac6340: mov w8, #0x6143
- 0xfffffe000aac6344: movk w8, #0x6c70, lsl #16
- 0xfffffe000aac6348: cmp w1, w8
- 0xfffffe000aac634c: b.gt 0xfffffe000aac650c
- 0xfffffe000aac6350: mov w8, #0x7473
- 0xfffffe000aac6354: movk w8, #0x6870, lsl #16
- 0xfffffe000aac6358: cmp w1, w8
- 0xfffffe000aac635c: b.eq 0xfffffe000aac65a0
- 0xfffffe000aac6360: mov w8, #0x6920
- 0xfffffe000aac6364: movk w8, #0x6c61, lsl #16
- 0xfffffe000aac6368: cmp w1, w8
- 0xfffffe000aac636c: b.eq 0xfffffe000aac65a0
- 0xfffffe000aac6370: mov w8, #0x6f70
- 0xfffffe000aac6374: movk w8, #0x6c6f, lsl #16
- 0xfffffe000aac6378: b 0xfffffe000aac6598
- 0xfffffe000aac637c: mov w8, #0x7663
- 0xfffffe000aac6380: movk w8, #0x7370, lsl #16
- 0xfffffe000aac6384: cmp w1, w8
- 0xfffffe000aac6388: b.gt 0xfffffe000aac6484
- 0xfffffe000aac638c: mov w8, #0x6b43
- 0xfffffe000aac6390: movk w8, #0x7370, lsl #16
- 0xfffffe000aac6394: cmp w1, w8
- 0xfffffe000aac6398: b.gt 0xfffffe000aac6538
- 0xfffffe000aac639c: mov w8, #0x7269
- 0xfffffe000aac63a0: movk w8, #0x7369, lsl #16
- 0xfffffe000aac63a4: cmp w1, w8
- 0xfffffe000aac63a8: b.eq 0xfffffe000aac65a0
- 0xfffffe000aac63ac: mov w8, #0x6c62
- 0xfffffe000aac63b0: movk w8, #0x736c, lsl #16
- 0xfffffe000aac63b4: cmp w1, w8
- 0xfffffe000aac63b8: b.eq 0xfffffe000aac65a0
- 0xfffffe000aac63bc: mov w8, #0x6461
- 0xfffffe000aac63c0: movk w8, #0x736e, lsl #16
- 0xfffffe000aac63c4: b 0xfffffe000aac6598
+ 0xfffffe000a9cafc8: b.gt 0xfffffe000a9cb0a4
  ... (106 changed ops total, truncated)
```
##### `0xfffffe000aac951c` → `0xfffffe000a9ce148` (90 → 151 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffe000aac9590: mov x20, x0
- 0xfffffe000aac9594: cbnz w0, 0xfffffe000aac9630
+ 0xfffffe000a9ce1c0: cbnz w0, 0xfffffe000a9ce348
  0xfffffe000aac95dc: bl 0xfffffe000aacabec
+ 0xfffffe000a9ce20c: str wzr, [sp, #0x20]
  0xfffffe000aac95e0: add x0, sp, #0x60
- 0xfffffe000aac95e4: add x1, x21, #0x14
+ 0xfffffe000a9ce214: add x1, sp, #0x20
  0xfffffe000aac95e8: bl 0xfffffe000aac9fc8
+ 0xfffffe000a9ce21c: ldr w8, [sp, #0x20]
+ 0xfffffe000a9ce220: mov w9, #0x4c52
+ 0xfffffe000a9ce224: movk w9, #0x6164, lsl #16
+ 0xfffffe000a9ce228: cmp w8, w9
+ 0xfffffe000a9ce22c: b.gt 0xfffffe000a9ce270
+ 0xfffffe000a9ce230: mov w9, #0x424d
+ 0xfffffe000a9ce234: movk w9, #0x6164, lsl #16
+ 0xfffffe000a9ce238: cmp w8, w9
+ 0xfffffe000a9ce23c: b.gt 0xfffffe000a9ce2b4
+ 0xfffffe000a9ce240: mov w9, #0x9cac
+ 0xfffffe000a9ce244: movk w9, #0x9e9c, lsl #16
+ 0xfffffe000a9ce248: add w9, w8, w9
+ 0xfffffe000a9ce24c: cmp w9, #0x2
+ 0xfffffe000a9ce250: b.lo 0xfffffe000a9ce300
+ 0xfffffe000a9ce254: mov w9, #0x8fac
+ 0xfffffe000a9ce258: movk w9, #0x9e9c, lsl #16
+ 0xfffffe000a9ce25c: add w9, w8, w9
+ 0xfffffe000a9ce260: cmp w9, #0x2
+ 0xfffffe000a9ce264: b.lo 0xfffffe000a9ce300
+ 0xfffffe000a9ce268: cbz w8, 0xfffffe000a9ce300
+ 0xfffffe000a9ce26c: b 0xfffffe000a9ce39c
+ 0xfffffe000a9ce270: mov w9, #0x7053
+ 0xfffffe000a9ce274: movk w9, #0x616f, lsl #16
+ 0xfffffe000a9ce278: cmp w8, w9
+ 0xfffffe000a9ce27c: b.le 0xfffffe000a9ce2dc
+ 0xfffffe000a9ce280: mov w9, #0x8fac
+ 0xfffffe000a9ce284: movk w9, #0x9e90, lsl #16
+ 0xfffffe000a9ce288: add w9, w8, w9
+ 0xfffffe000a9ce28c: cmp w9, #0x2
+ 0xfffffe000a9ce290: b.lo 0xfffffe000a9ce300
+ 0xfffffe000a9ce294: mov w9, #0x8bac
+ 0xfffffe000a9ce298: movk w9, #0x96bd, lsl #16
+ 0xfffffe000a9ce29c: add w9, w8, w9
+ 0xfffffe000a9ce2a0: cmp w9, #0x2
+ 0xfffffe000a9ce2a4: b.lo 0xfffffe000a9ce300
+ 0xfffffe000a9ce2a8: mov w9, #0x5641
+ 0xfffffe000a9ce2ac: movk w9, #0x6c63, lsl #16
+ 0xfffffe000a9ce2b0: b 0xfffffe000a9ce2f8
+ 0xfffffe000a9ce2b4: mov w9, #0x424e
+ 0xfffffe000a9ce2b8: movk w9, #0x6164, lsl #16
+ 0xfffffe000a9ce2bc: cmp w8, w9
+ 0xfffffe000a9ce2c0: b.eq 0xfffffe000a9ce300
+ 0xfffffe000a9ce2c4: mov w9, #0x4253
+ 0xfffffe000a9ce2c8: movk w9, #0x6164, lsl #16
+ 0xfffffe000a9ce2cc: cmp w8, w9
+ 0xfffffe000a9ce2d0: b.eq 0xfffffe000a9ce300
+ 0xfffffe000a9ce2d4: mov w9, #0x4c4e
+ 0xfffffe000a9ce2d8: b 0xfffffe000a9ce2f4
+ 0xfffffe000a9ce2dc: mov w9, #0xcdac
+ 0xfffffe000a9ce2e0: movk w9, #0x9e90, lsl #16
+ 0xfffffe000a9ce2e4: add w9, w8, w9
+ 0xfffffe000a9ce2e8: cmp w9, #0x2
+ 0xfffffe000a9ce2ec: b.lo 0xfffffe000a9ce300
+ 0xfffffe000a9ce2f0: mov w9, #0x4c53
+ 0xfffffe000a9ce2f4: movk w9, #0x6164, lsl #16
+ 0xfffffe000a9ce2f8: cmp w8, w9
+ 0xfffffe000a9ce2fc: b.ne 0xfffffe000a9ce39c
+ 0xfffffe000a9ce300: str w8, [sp, #0x54]
  ... (61 changed ops total, truncated)
```
##### `0xfffffe000aac98c8` → `0xfffffe000a9ce5c4` (89 → 150 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffe000aac993c: mov x20, x0
- 0xfffffe000aac9940: cbnz w0, 0xfffffe000aac99d8
+ 0xfffffe000a9ce63c: cbnz w0, 0xfffffe000a9ce7c0
  0xfffffe000aac997c: bl 0xfffffe000aacabec
+ 0xfffffe000a9ce67c: str wzr, [sp, #0x20]
  0xfffffe000aac9980: add x0, sp, #0x50
- 0xfffffe000aac9984: add x1, x21, #0xc
+ 0xfffffe000a9ce684: add x1, sp, #0x20
  0xfffffe000aac9988: bl 0xfffffe000aac9fc8
+ 0xfffffe000a9ce68c: ldr w8, [sp, #0x20]
+ 0xfffffe000a9ce690: mov w9, #0x4c52
+ 0xfffffe000a9ce694: movk w9, #0x6164, lsl #16
+ 0xfffffe000a9ce698: cmp w8, w9
+ 0xfffffe000a9ce69c: b.gt 0xfffffe000a9ce6e0
+ 0xfffffe000a9ce6a0: mov w9, #0x424d
+ 0xfffffe000a9ce6a4: movk w9, #0x6164, lsl #16
+ 0xfffffe000a9ce6a8: cmp w8, w9
+ 0xfffffe000a9ce6ac: b.gt 0xfffffe000a9ce724
+ 0xfffffe000a9ce6b0: mov w9, #0x9cac
+ 0xfffffe000a9ce6b4: movk w9, #0x9e9c, lsl #16
+ 0xfffffe000a9ce6b8: add w9, w8, w9
+ 0xfffffe000a9ce6bc: cmp w9, #0x2
+ 0xfffffe000a9ce6c0: b.lo 0xfffffe000a9ce770
+ 0xfffffe000a9ce6c4: mov w9, #0x8fac
+ 0xfffffe000a9ce6c8: movk w9, #0x9e9c, lsl #16
+ 0xfffffe000a9ce6cc: add w9, w8, w9
+ 0xfffffe000a9ce6d0: cmp w9, #0x2
+ 0xfffffe000a9ce6d4: b.lo 0xfffffe000a9ce770
+ 0xfffffe000a9ce6d8: cbz w8, 0xfffffe000a9ce770
+ 0xfffffe000a9ce6dc: b 0xfffffe000a9ce814
+ 0xfffffe000a9ce6e0: mov w9, #0x7053
+ 0xfffffe000a9ce6e4: movk w9, #0x616f, lsl #16
+ 0xfffffe000a9ce6e8: cmp w8, w9
+ 0xfffffe000a9ce6ec: b.le 0xfffffe000a9ce74c
+ 0xfffffe000a9ce6f0: mov w9, #0x8fac
+ 0xfffffe000a9ce6f4: movk w9, #0x9e90, lsl #16
+ 0xfffffe000a9ce6f8: add w9, w8, w9
+ 0xfffffe000a9ce6fc: cmp w9, #0x2
+ 0xfffffe000a9ce700: b.lo 0xfffffe000a9ce770
+ 0xfffffe000a9ce704: mov w9, #0x8bac
+ 0xfffffe000a9ce708: movk w9, #0x96bd, lsl #16
+ 0xfffffe000a9ce70c: add w9, w8, w9
+ 0xfffffe000a9ce710: cmp w9, #0x2
+ 0xfffffe000a9ce714: b.lo 0xfffffe000a9ce770
+ 0xfffffe000a9ce718: mov w9, #0x5641
+ 0xfffffe000a9ce71c: movk w9, #0x6c63, lsl #16
+ 0xfffffe000a9ce720: b 0xfffffe000a9ce768
+ 0xfffffe000a9ce724: mov w9, #0x424e
+ 0xfffffe000a9ce728: movk w9, #0x6164, lsl #16
+ 0xfffffe000a9ce72c: cmp w8, w9
+ 0xfffffe000a9ce730: b.eq 0xfffffe000a9ce770
+ 0xfffffe000a9ce734: mov w9, #0x4253
+ 0xfffffe000a9ce738: movk w9, #0x6164, lsl #16
+ 0xfffffe000a9ce73c: cmp w8, w9
+ 0xfffffe000a9ce740: b.eq 0xfffffe000a9ce770
+ 0xfffffe000a9ce744: mov w9, #0x4c4e
+ 0xfffffe000a9ce748: b 0xfffffe000a9ce764
+ 0xfffffe000a9ce74c: mov w9, #0xcdac
+ 0xfffffe000a9ce750: movk w9, #0x9e90, lsl #16
+ 0xfffffe000a9ce754: add w9, w8, w9
+ 0xfffffe000a9ce758: cmp w9, #0x2
+ 0xfffffe000a9ce75c: b.lo 0xfffffe000a9ce770
+ 0xfffffe000a9ce760: mov w9, #0x4c53
+ 0xfffffe000a9ce764: movk w9, #0x6164, lsl #16
+ 0xfffffe000a9ce768: cmp w8, w9
+ 0xfffffe000a9ce76c: b.ne 0xfffffe000a9ce814
+ 0xfffffe000a9ce770: str w8, [sp, #0x44]
  ... (61 changed ops total, truncated)
```
##### `0xfffffe000aac92d8` → `0xfffffe000a9cdf28` (145 → 136 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aac9344: mov x20, x0
- 0xfffffe000aac9348: cbnz w0, 0xfffffe000aac94a8
+ 0xfffffe000a9cdf98: cbnz w0, 0xfffffe000a9ce0d4
  0xfffffe000aac9388: cmp w1, w8
- 0xfffffe000aac938c: b.gt 0xfffffe000aac93cc
- 0xfffffe000aac9390: mov w8, #0x7053
- 0xfffffe000aac9394: movk w8, #0x6163, lsl #16
- 0xfffffe000aac9398: cmp w1, w8
- 0xfffffe000aac939c: b.le 0xfffffe000aac9410
- 0xfffffe000aac93a0: mov w8, #0x4252
+ 0xfffffe000a9cdfdc: b.gt 0xfffffe000a9ce020
+ 0xfffffe000a9cdfe0: mov w8, #0x424d
  0xfffffe000aac93a8: cmp w1, w8
- 0xfffffe000aac93ac: b.gt 0xfffffe000aac9464
+ 0xfffffe000a9cdfec: b.gt 0xfffffe000a9ce064
+ 0xfffffe000a9cdff0: mov w8, #0x9cac
+ 0xfffffe000a9cdff4: movk w8, #0x9e9c, lsl #16
+ 0xfffffe000a9cdff8: add w8, w1, w8
+ 0xfffffe000a9cdffc: cmp w8, #0x2
+ 0xfffffe000a9ce000: b.lo 0xfffffe000a9ce0b0
  0xfffffe000aac93bc: cmp w8, #0x2
- 0xfffffe000aac93c0: b.lo 0xfffffe000aac9484
- 0xfffffe000aac93c4: mov w8, #0x424e
- 0xfffffe000aac93c8: b 0xfffffe000aac9478
+ 0xfffffe000a9ce014: b.lo 0xfffffe000a9ce0b0
+ 0xfffffe000a9ce018: cbz w1, 0xfffffe000a9ce0b0
+ 0xfffffe000a9ce01c: b 0xfffffe000a9ce128
  0xfffffe000aac93d4: cmp w1, w8
- 0xfffffe000aac93d8: b.le 0xfffffe000aac9434
+ 0xfffffe000a9ce02c: b.le 0xfffffe000a9ce08c
  0xfffffe000aac93e8: cmp w8, #0x2
- 0xfffffe000aac93ec: b.lo 0xfffffe000aac9484
+ 0xfffffe000a9ce040: b.lo 0xfffffe000a9ce0b0
  0xfffffe000aac93fc: cmp w8, #0x2
- 0xfffffe000aac9400: b.lo 0xfffffe000aac9484
+ 0xfffffe000a9ce054: b.lo 0xfffffe000a9ce0b0
  0xfffffe000aac9408: movk w8, #0x6c63, lsl #16
- 0xfffffe000aac940c: b 0xfffffe000aac947c
- 0xfffffe000aac9410: mov w8, #0x9cac
- 0xfffffe000aac9414: movk w8, #0x9e9c, lsl #16
- 0xfffffe000aac9418: add w8, w1, w8
- 0xfffffe000aac941c: cmp w8, #0x2
- 0xfffffe000aac9420: b.lo 0xfffffe000aac9484
- 0xfffffe000aac9424: cbz w1, 0xfffffe000aac9484
- 0xfffffe000aac9428: mov w8, #0x5565
- 0xfffffe000aac942c: movk w8, #0x6163, lsl #16
- 0xfffffe000aac9430: b 0xfffffe000aac947c
+ 0xfffffe000a9ce060: b 0xfffffe000a9ce0a8
+ 0xfffffe000a9ce064: mov w8, #0x424e
+ 0xfffffe000a9ce068: movk w8, #0x6164, lsl #16
+ 0xfffffe000a9ce06c: cmp w1, w8
+ 0xfffffe000a9ce070: b.eq 0xfffffe000a9ce0b0
+ 0xfffffe000a9ce074: mov w8, #0x4253
+ 0xfffffe000a9ce078: movk w8, #0x6164, lsl #16
+ 0xfffffe000a9ce07c: cmp w1, w8
+ 0xfffffe000a9ce080: b.eq 0xfffffe000a9ce0b0
+ 0xfffffe000a9ce084: mov w8, #0x4c4e
+ 0xfffffe000a9ce088: b 0xfffffe000a9ce0a4
  ... (30 changed ops total, truncated)
```
##### `0xfffffe000aac9690` → `0xfffffe000a9ce3b0` (142 → 133 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aac96fc: mov x20, x0
- 0xfffffe000aac9700: cbnz w0, 0xfffffe000aac9854
+ 0xfffffe000a9ce420: cbnz w0, 0xfffffe000a9ce550
  0xfffffe000aac9734: cmp w1, w8
- 0xfffffe000aac9738: b.gt 0xfffffe000aac9778
- 0xfffffe000aac973c: mov w8, #0x7053
- 0xfffffe000aac9740: movk w8, #0x6163, lsl #16
- 0xfffffe000aac9744: cmp w1, w8
- 0xfffffe000aac9748: b.le 0xfffffe000aac97bc
- 0xfffffe000aac974c: mov w8, #0x4252
+ 0xfffffe000a9ce458: b.gt 0xfffffe000a9ce49c
+ 0xfffffe000a9ce45c: mov w8, #0x424d
  0xfffffe000aac9754: cmp w1, w8
- 0xfffffe000aac9758: b.gt 0xfffffe000aac9810
+ 0xfffffe000a9ce468: b.gt 0xfffffe000a9ce4e0
+ 0xfffffe000a9ce46c: mov w8, #0x9cac
+ 0xfffffe000a9ce470: movk w8, #0x9e9c, lsl #16
+ 0xfffffe000a9ce474: add w8, w1, w8
+ 0xfffffe000a9ce478: cmp w8, #0x2
+ 0xfffffe000a9ce47c: b.lo 0xfffffe000a9ce52c
  0xfffffe000aac9768: cmp w8, #0x2
- 0xfffffe000aac976c: b.lo 0xfffffe000aac9830
- 0xfffffe000aac9770: mov w8, #0x424e
- 0xfffffe000aac9774: b 0xfffffe000aac9824
+ 0xfffffe000a9ce490: b.lo 0xfffffe000a9ce52c
+ 0xfffffe000a9ce494: cbz w1, 0xfffffe000a9ce52c
+ 0xfffffe000a9ce498: b 0xfffffe000a9ce5a4
  0xfffffe000aac9780: cmp w1, w8
- 0xfffffe000aac9784: b.le 0xfffffe000aac97e0
+ 0xfffffe000a9ce4a8: b.le 0xfffffe000a9ce508
  0xfffffe000aac9794: cmp w8, #0x2
- 0xfffffe000aac9798: b.lo 0xfffffe000aac9830
+ 0xfffffe000a9ce4bc: b.lo 0xfffffe000a9ce52c
  0xfffffe000aac97a8: cmp w8, #0x2
- 0xfffffe000aac97ac: b.lo 0xfffffe000aac9830
+ 0xfffffe000a9ce4d0: b.lo 0xfffffe000a9ce52c
  0xfffffe000aac97b4: movk w8, #0x6c63, lsl #16
- 0xfffffe000aac97b8: b 0xfffffe000aac9828
- 0xfffffe000aac97bc: mov w8, #0x9cac
- 0xfffffe000aac97c0: movk w8, #0x9e9c, lsl #16
- 0xfffffe000aac97c4: add w8, w1, w8
- 0xfffffe000aac97c8: cmp w8, #0x2
- 0xfffffe000aac97cc: b.lo 0xfffffe000aac9830
- 0xfffffe000aac97d0: cbz w1, 0xfffffe000aac9830
- 0xfffffe000aac97d4: mov w8, #0x5565
- 0xfffffe000aac97d8: movk w8, #0x6163, lsl #16
- 0xfffffe000aac97dc: b 0xfffffe000aac9828
+ 0xfffffe000a9ce4dc: b 0xfffffe000a9ce524
+ 0xfffffe000a9ce4e0: mov w8, #0x424e
+ 0xfffffe000a9ce4e4: movk w8, #0x6164, lsl #16
+ 0xfffffe000a9ce4e8: cmp w1, w8
+ 0xfffffe000a9ce4ec: b.eq 0xfffffe000a9ce52c
+ 0xfffffe000a9ce4f0: mov w8, #0x4253
+ 0xfffffe000a9ce4f4: movk w8, #0x6164, lsl #16
+ 0xfffffe000a9ce4f8: cmp w1, w8
+ 0xfffffe000a9ce4fc: b.eq 0xfffffe000a9ce52c
+ 0xfffffe000a9ce500: mov w8, #0x4c4e
+ 0xfffffe000a9ce504: b 0xfffffe000a9ce520
  ... (30 changed ops total, truncated)
```
##### `0xfffffe000aac6e38` → `0xfffffe000a9cbaf0` (407 → 401 instrs)
```diff
  0xfffffe000aac6e84: cmp x8, x9
- 0xfffffe000aac6e88: b.eq 0xfffffe000aac700c
+ 0xfffffe000a9cbb40: b.eq 0xfffffe000a9cbccc
  0xfffffe000aac6e9c: cmp x8, x9
- 0xfffffe000aac6ea0: b.eq 0xfffffe000aac6f58
+ 0xfffffe000a9cbb58: b.eq 0xfffffe000a9cbc18
  0xfffffe000aac6eb4: cmp x8, x9
- 0xfffffe000aac6eb8: b.ne 0xfffffe000aac7468
+ 0xfffffe000a9cbb70: b.ne 0xfffffe000a9cc108
  0xfffffe000aac6ee8: ldur w21, [x29, #-0x60]
- 0xfffffe000aac6eec: mov w8, #0x7472
+ 0xfffffe000a9cbba4: mov w8, #0x6168
  0xfffffe000aac6ef4: cmp w21, w8
- 0xfffffe000aac6ef8: b.gt 0xfffffe000aac70c0
- 0xfffffe000aac6efc: mov w8, #0x6b43
- 0xfffffe000aac6f00: movk w8, #0x666c, lsl #16
+ 0xfffffe000a9cbbb0: b.le 0xfffffe000a9cbd80
+ 0xfffffe000a9cbbb4: mov w8, #0x736f
+ 0xfffffe000a9cbbb8: movk w8, #0x7364, lsl #16
  0xfffffe000aac6f04: cmp w21, w8
- 0xfffffe000aac6f08: b.gt 0xfffffe000aac711c
- 0xfffffe000aac6f0c: mov w8, #0x7077
- 0xfffffe000aac6f10: movk w8, #0x6164, lsl #16
+ 0xfffffe000a9cbbc0: b.le 0xfffffe000a9cbe2c
+ 0xfffffe000a9cbbc4: mov w8, #0x6460
+ 0xfffffe000a9cbbc8: movk w8, #0x736e, lsl #16
  0xfffffe000aac6f14: cmp w21, w8
- 0xfffffe000aac6f18: b.le 0xfffffe000aac71b4
- 0xfffffe000aac6f1c: mov w8, #0x7467
- 0xfffffe000aac6f20: movk w8, #0x6578, lsl #16
+ 0xfffffe000a9cbbd0: b.le 0xfffffe000a9cbeec
+ 0xfffffe000a9cbbd4: mov w8, #0x7663
+ 0xfffffe000a9cbbd8: movk w8, #0x7370, lsl #16
  0xfffffe000aac6f24: cmp w21, w8
- 0xfffffe000aac6f28: b.gt 0xfffffe000aac72a0
- 0xfffffe000aac6f2c: mov w8, #0x7078
- 0xfffffe000aac6f30: movk w8, #0x6164, lsl #16
- 0xfffffe000aac6f34: cmp w21, w8
- 0xfffffe000aac6f38: b.eq 0xfffffe000aac738c
- 0xfffffe000aac6f3c: mov w8, #0x744f
- 0xfffffe000aac6f40: movk w8, #0x616c, lsl #16
- 0xfffffe000aac6f44: cmp w21, w8
- 0xfffffe000aac6f48: b.eq 0xfffffe000aac738c
- 0xfffffe000aac6f4c: mov w8, #0x6820
- 0xfffffe000aac6f50: movk w8, #0x6170, lsl #16
- 0xfffffe000aac6f54: b 0xfffffe000aac7384
+ 0xfffffe000a9cbbe0: b.gt 0xfffffe000a9cc00c
+ 0xfffffe000a9cbbe4: mov w8, #0x94bc
+ 0xfffffe000a9cbbe8: movk w8, #0x8c8f, lsl #16
+ 0xfffffe000a9cbbec: add w8, w21, w8
+ 0xfffffe000a9cbbf0: cmp w8, #0xe
+ 0xfffffe000a9cbbf4: b.hi 0xfffffe000a9cbc0c
+ 0xfffffe000a9cbbf8: mov w9, #0x1
+ 0xfffffe000a9cbbfc: lsl w8, w9, w8
+ 0xfffffe000a9cbc00: mov w9, #0x4801
+ 0xfffffe000a9cbc04: tst w8, w9
+ 0xfffffe000a9cbc08: b.ne 0xfffffe000a9cc02c
+ 0xfffffe000a9cbc0c: mov w8, #0x6461
+ 0xfffffe000a9cbc10: movk w8, #0x736e, lsl #16
+ 0xfffffe000a9cbc14: b 0xfffffe000a9cc024
  ... (27 changed ops total, truncated)
```
##### `0xfffffe000aac8210` → `0xfffffe000a9cceb0` (151 → 144 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aac827c: mov x20, x0
- 0xfffffe000aac8280: cbnz w0, 0xfffffe000aac8408
+ 0xfffffe000a9ccf20: cbnz w0, 0xfffffe000a9cd08c
  0xfffffe000aac82d8: cmp w1, w8
- 0xfffffe000aac82dc: b.ne 0xfffffe000aac843c
+ 0xfffffe000a9ccf7c: b.ne 0xfffffe000a9cd0c8
  0xfffffe000aac838c: cmp w1, w8
- 0xfffffe000aac8390: b.ne 0xfffffe000aac844c
+ 0xfffffe000a9cd030: b.ne 0xfffffe000a9cd0d0
  0xfffffe000aac839c: ldr w1, [x19, #0x8]
- 0xfffffe000aac83a0: mov w8, #0x5041
- 0xfffffe000aac83a4: movk w8, #0x6961, lsl #16
- 0xfffffe000aac83a8: cmp w1, w8
- 0xfffffe000aac83ac: b.gt 0xfffffe000aac83cc
  0xfffffe000aac83b8: cmp w1, w8
- 0xfffffe000aac83bc: b.eq 0xfffffe000aac83ec
- 0xfffffe000aac83c0: mov w8, #0x4d41
- 0xfffffe000aac83c4: movk w8, #0x6961, lsl #16
- 0xfffffe000aac83c8: b 0xfffffe000aac83e4
+ 0xfffffe000a9cd04c: b.eq 0xfffffe000a9cd070
  0xfffffe000aac83e4: cmp w1, w8
- 0xfffffe000aac83e8: b.ne 0xfffffe000aac8444
+ 0xfffffe000a9cd06c: b.ne 0xfffffe000a9cd0c0
  0xfffffe000aac8430: add sp, sp, #0x120
- 0xfffffe000aac8434: retabsppc 0xfffffe000aac8214
+ 0xfffffe000a9cd0b8: retabsppc 0xfffffe000a9cceb4
  0xfffffe000aac8438: bl 0xfffffe000aacaa3c
- 0xfffffe000aac843c: mov w8, #0xa87
+ 0xfffffe000a9cd0c0: mov w8, #0xb76
  0xfffffe000aac8440: b 0xfffffe000aac8450
- 0xfffffe000aac8444: mov w8, #0xb9a
+ 0xfffffe000a9cd0c8: mov w8, #0xa66
  0xfffffe000aac8448: b 0xfffffe000aac8450
- 0xfffffe000aac844c: mov w8, #0xb04
+ 0xfffffe000a9cd0d0: mov w8, #0xae3
```
##### `0xfffffe000aac846c` → `0xfffffe000a9cd0f0` (170 → 163 instrs)
```diff
  0xfffffe000aac84e0: mov x20, x0
- 0xfffffe000aac84e4: cbnz w0, 0xfffffe000aac86c8
+ 0xfffffe000a9cd168: cbnz w0, 0xfffffe000a9cd330
  0xfffffe000aac855c: cmp w8, w9
- 0xfffffe000aac8560: b.ne 0xfffffe000aac86fc
+ 0xfffffe000a9cd1e4: b.ne 0xfffffe000a9cd36c
  0xfffffe000aac861c: cmp w8, w9
- 0xfffffe000aac8620: b.ne 0xfffffe000aac870c
+ 0xfffffe000a9cd2a4: b.ne 0xfffffe000a9cd374
  0xfffffe000aac8638: ldr w8, [sp]
- 0xfffffe000aac863c: mov w9, #0x5041
- 0xfffffe000aac8640: movk w9, #0x6961, lsl #16
- 0xfffffe000aac8644: cmp w8, w9
- 0xfffffe000aac8648: b.gt 0xfffffe000aac8668
  0xfffffe000aac8654: cmp w8, w9
- 0xfffffe000aac8658: b.eq 0xfffffe000aac8688
- 0xfffffe000aac865c: mov w9, #0x4d41
- 0xfffffe000aac8660: movk w9, #0x6961, lsl #16
- 0xfffffe000aac8664: b 0xfffffe000aac8680
+ 0xfffffe000a9cd2cc: b.eq 0xfffffe000a9cd2f0
  0xfffffe000aac8680: cmp w8, w9
- 0xfffffe000aac8684: b.ne 0xfffffe000aac8704
+ 0xfffffe000a9cd2ec: b.ne 0xfffffe000a9cd364
  0xfffffe000aac86f0: add sp, sp, #0x140
- 0xfffffe000aac86f4: retabsppc 0xfffffe000aac8470
+ 0xfffffe000a9cd35c: retabsppc 0xfffffe000a9cd0f4
```
##### `0xfffffe000aac6c68` → `0xfffffe000a9cb920` (22 → 22 instrs)
```diff
  0xfffffe000aac6c80: mov x19, x0
- 0xfffffe000aac6c84: mov x1, #0xd12d
- 0xfffffe000aac6c88: movk x1, #0x5e1c, lsl #16
- 0xfffffe000aac6c8c: movk x1, #0x9c2b, lsl #32
- 0xfffffe000aac6c90: movk x1, #0xfcc, lsl #48
+ 0xfffffe000a9cb93c: mov x1, #0x20f2
+ 0xfffffe000a9cb940: movk x1, #0x352e, lsl #16
+ 0xfffffe000a9cb944: movk x1, #0x2a5e, lsl #32
+ 0xfffffe000a9cb948: movk x1, #0xad89, lsl #48
  0xfffffe000aac6cb8: ldp x20, x19, [sp], #0x20
- 0xfffffe000aac6cbc: retabsppc 0xfffffe000aac6c6c
+ 0xfffffe000a9cb974: retabsppc 0xfffffe000a9cb924
```
##### `0xfffffe000aac6cc0` → `0xfffffe000a9cb978` (29 → 29 instrs)
```diff
  0xfffffe000aac6ce4: mov x20, x0
- 0xfffffe000aac6ce8: mov x1, #0xd12d
- 0xfffffe000aac6cec: movk x1, #0x5e1c, lsl #16
- 0xfffffe000aac6cf0: movk x1, #0x9c2b, lsl #32
- 0xfffffe000aac6cf4: movk x1, #0xfcc, lsl #48
+ 0xfffffe000a9cb9a0: mov x1, #0x20f2
+ 0xfffffe000a9cb9a4: movk x1, #0x352e, lsl #16
+ 0xfffffe000a9cb9a8: movk x1, #0x2a5e, lsl #32
+ 0xfffffe000a9cb9ac: movk x1, #0xad89, lsl #48
  0xfffffe000aac6d2c: ldp x22, x21, [sp], #0x30
- 0xfffffe000aac6d30: retabsppc 0xfffffe000aac6cc4
+ 0xfffffe000a9cb9e8: retabsppc 0xfffffe000a9cb97c
```
##### `0xfffffe000aac6d7c` → `0xfffffe000a9cba34` (47 → 47 instrs)
```diff
  0xfffffe000aac6da0: mov x21, x0
- 0xfffffe000aac6da4: mov x1, #0xd12d
- 0xfffffe000aac6da8: movk x1, #0x5e1c, lsl #16
- 0xfffffe000aac6dac: movk x1, #0x9c2b, lsl #32
- 0xfffffe000aac6db0: movk x1, #0xfcc, lsl #48
+ 0xfffffe000a9cba5c: mov x1, #0x20f2
+ 0xfffffe000a9cba60: movk x1, #0x352e, lsl #16
+ 0xfffffe000a9cba64: movk x1, #0x2a5e, lsl #32
+ 0xfffffe000a9cba68: movk x1, #0xad89, lsl #48
  0xfffffe000aac6e30: add sp, sp, #0x60
- 0xfffffe000aac6e34: retabsppc 0xfffffe000aac6d80
+ 0xfffffe000a9cbaec: retabsppc 0xfffffe000a9cba38
```
##### `0xfffffe000aac7c78` → `0xfffffe000a9cc918` (139 → 139 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aac7e38: add sp, sp, #0x120
- 0xfffffe000aac7e3c: retabsppc 0xfffffe000aac7c7c
+ 0xfffffe000a9ccadc: retabsppc 0xfffffe000a9cc91c
  0xfffffe000aac7e40: bl 0xfffffe000aacaa3c
- 0xfffffe000aac7e44: mov w9, #0x919
+ 0xfffffe000a9ccae4: mov w9, #0x8f8
  0xfffffe000aac7e58: b 0xfffffe000aac7e98
- 0xfffffe000aac7e5c: mov w9, #0x961
+ 0xfffffe000a9ccafc: mov w9, #0x940
  0xfffffe000aac7e78: bl 0xfffffe000aacaa7c
- 0xfffffe000aac7e7c: mov w8, #0x8bc
+ 0xfffffe000a9ccb1c: mov w8, #0x89b
  0xfffffe000aac7e80: b 0xfffffe000aac7e88
- 0xfffffe000aac7e84: mov w8, #0x831
+ 0xfffffe000a9ccb24: mov w8, #0x810
```
##### `0xfffffe000aac9c9c` → `0xfffffe000a9cea8c` (102 → 102 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aac9dc8: add sp, sp, #0x50
- 0xfffffe000aac9dcc: autibsppc 0xfffffe000aac9ca0
+ 0xfffffe000a9cebbc: autibsppc 0xfffffe000a9cea90
  0xfffffe000aac9dd0: b 0xfffffe000aacac5c
- 0xfffffe000aac9dd4: mov w9, #0x919
+ 0xfffffe000a9cebc4: mov w9, #0x8f8
  0xfffffe000aac9de8: b 0xfffffe000aac9e28
- 0xfffffe000aac9dec: mov w9, #0x961
+ 0xfffffe000a9cebdc: mov w9, #0x940
  0xfffffe000aac9e08: bl 0xfffffe000aacaa7c
- 0xfffffe000aac9e0c: mov w8, #0x8bc
+ 0xfffffe000a9cebfc: mov w8, #0x89b
  0xfffffe000aac9e10: b 0xfffffe000aac9e18
- 0xfffffe000aac9e14: mov w8, #0x831
+ 0xfffffe000a9cec04: mov w8, #0x810
```
##### `0xfffffe000aac7ea4` → `0xfffffe000a9ccb44` (152 → 152 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffe000aac80c0: add sp, sp, #0x130
- 0xfffffe000aac80c4: retabsppc 0xfffffe000aac7ea8
+ 0xfffffe000a9ccd64: retabsppc 0xfffffe000a9ccb48
  0xfffffe000aac80d0: bl 0xfffffe000aaca7dc
- 0xfffffe000aac80d4: mov w9, #0x979
+ 0xfffffe000a9ccd74: mov w9, #0x958
```
##### `0xfffffe000aac8a74` → `0xfffffe000a9cd6dc` (93 → 93 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aac8bbc: add sp, sp, #0x120
- 0xfffffe000aac8bc0: retabsppc 0xfffffe000aac8a78
+ 0xfffffe000a9cd828: retabsppc 0xfffffe000a9cd6e0
  0xfffffe000aac8bc4: bl 0xfffffe000aacaa3c
- 0xfffffe000aac8bc8: mov w8, #0xe53
+ 0xfffffe000a9cd830: mov w8, #0xe27
```
##### `0xfffffe000aac9e34` → `0xfffffe000a9cec24` (101 → 101 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffe000aac9f88: add sp, sp, #0x60
- 0xfffffe000aac9f8c: retabsppc 0xfffffe000aac9e38
+ 0xfffffe000a9ced7c: retabsppc 0xfffffe000a9cec28
  0xfffffe000aac9f94: bl 0xfffffe000aaca7dc
- 0xfffffe000aac9f98: mov w9, #0x979
+ 0xfffffe000a9ced88: mov w9, #0x958
```
##### `0xfffffe000aac4e20` → `0xfffffe000a9c9af0` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000aac4e64: ldp x29, x30, [sp], #0x10
- 0xfffffe000aac4e68: retabsppc 0xfffffe000aac4e24
+ 0xfffffe000a9c9b38: retabsppc 0xfffffe000a9c9af4
```
##### `0xfffffe000aac4e74` → `0xfffffe000a9c9b44` (15 → 15 instrs)
```diff
  0xfffffe000aac4ea8: ldp x29, x30, [sp], #0x10
- 0xfffffe000aac4eac: retabsppc 0xfffffe000aac4e78
+ 0xfffffe000a9c9b7c: retabsppc 0xfffffe000a9c9b48
```
##### `0xfffffe000aac4eb0` → `0xfffffe000a9c9b80` (15 → 15 instrs)
```diff
  0xfffffe000aac4ee4: ldp x29, x30, [sp], #0x10
- 0xfffffe000aac4ee8: retabsppc 0xfffffe000aac4eb4
+ 0xfffffe000a9c9bb8: retabsppc 0xfffffe000a9c9b84
```
##### `0xfffffe000aac4eec` → `0xfffffe000a9c9bbc` (38 → 38 instrs)
```diff
  0xfffffe000aac4f78: ldp x20, x19, [sp], #0x20
- 0xfffffe000aac4f7c: autibsppc 0xfffffe000aac4ef0
+ 0xfffffe000a9c9c4c: autibsppc 0xfffffe000a9c9bc0
```
##### `0xfffffe000aac4f84` → `0xfffffe000a9c9c54` (38 → 38 instrs)
```diff
  0xfffffe000aac5010: ldp x20, x19, [sp], #0x20
- 0xfffffe000aac5014: autibsppc 0xfffffe000aac4f88
+ 0xfffffe000a9c9ce4: autibsppc 0xfffffe000a9c9c58
```
##### `0xfffffe000aac501c` → `0xfffffe000a9c9cec` (15 → 15 instrs)
```diff
  0xfffffe000aac504c: ldp x20, x19, [sp], #0x20
- 0xfffffe000aac5050: autibsppc 0xfffffe000aac5020
+ 0xfffffe000a9c9d20: autibsppc 0xfffffe000a9c9cf0
```
##### `0xfffffe000aac5080` → `0xfffffe000a9c9d50` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000aac50c4: ldp x29, x30, [sp], #0x10
- 0xfffffe000aac50c8: retabsppc 0xfffffe000aac5084
+ 0xfffffe000a9c9d98: retabsppc 0xfffffe000a9c9d54
```
##### `0xfffffe000aac50cc` → `0xfffffe000a9c9d9c` (28 → 28 instrs)
```diff
  0xfffffe000aac5134: ldp x20, x19, [sp], #0x20
- 0xfffffe000aac5138: retabsppc 0xfffffe000aac50d0
+ 0xfffffe000a9c9e08: retabsppc 0xfffffe000a9c9da0
```
##### `0xfffffe000aac5150` → `0xfffffe000a9c9e20` (24 → 24 instrs)
```diff
  0xfffffe000aac51a8: ldp x20, x19, [sp], #0x20
- 0xfffffe000aac51ac: retabsppc 0xfffffe000aac5154
+ 0xfffffe000a9c9e7c: retabsppc 0xfffffe000a9c9e24
```
##### `0xfffffe000aac51b0` → `0xfffffe000a9c9e80` (24 → 24 instrs)
```diff
  0xfffffe000aac5208: ldp x20, x19, [sp], #0x20
- 0xfffffe000aac520c: retabsppc 0xfffffe000aac51b4
+ 0xfffffe000a9c9edc: retabsppc 0xfffffe000a9c9e84
```
##### `0xfffffe000aac5210` → `0xfffffe000a9c9ee0` (156 → 156 instrs)
```diff
  0xfffffe000aac5478: add sp, sp, #0x40
- 0xfffffe000aac547c: retabsppc 0xfffffe000aac5214
+ 0xfffffe000a9ca14c: retabsppc 0xfffffe000a9c9ee4
```
##### `0xfffffe000aac5480` → `0xfffffe000a9ca150` (56 → 56 instrs)
```diff
  0xfffffe000aac5558: add sp, sp, #0xa0
- 0xfffffe000aac555c: retabsppc 0xfffffe000aac5484
+ 0xfffffe000a9ca22c: retabsppc 0xfffffe000a9ca154
```
##### `0xfffffe000aac5560` → `0xfffffe000a9ca230` (106 → 106 instrs)
```diff
  0xfffffe000aac56d8: add sp, sp, #0x70
- 0xfffffe000aac56dc: retabsppc 0xfffffe000aac5564
+ 0xfffffe000a9ca3ac: retabsppc 0xfffffe000a9ca234
```
##### `0xfffffe000aac5708` → `0xfffffe000a9ca3d8` (21 → 21 instrs)
```diff
  0xfffffe000aac5754: add sp, sp, #0x30
- 0xfffffe000aac5758: retabsppc 0xfffffe000aac570c
+ 0xfffffe000a9ca428: retabsppc 0xfffffe000a9ca3dc
```
##### `0xfffffe000aac5780` → `0xfffffe000a9ca450` (21 → 21 instrs)
```diff
  0xfffffe000aac57cc: add sp, sp, #0x30
- 0xfffffe000aac57d0: retabsppc 0xfffffe000aac5784
+ 0xfffffe000a9ca4a0: retabsppc 0xfffffe000a9ca454
```
##### `0xfffffe000aac57d4` → `0xfffffe000a9ca4a4` (18 → 18 instrs)
```diff
  0xfffffe000aac5810: ldp x20, x19, [sp], #0x20
- 0xfffffe000aac5814: autibsppc 0xfffffe000aac57d8
+ 0xfffffe000a9ca4e4: autibsppc 0xfffffe000a9ca4a8
```
##### `0xfffffe000aac581c` → `0xfffffe000a9ca4ec` (15 → 15 instrs)
```diff
  0xfffffe000aac584c: ldp x20, x19, [sp], #0x20
- 0xfffffe000aac5850: autibsppc 0xfffffe000aac5820
+ 0xfffffe000a9ca520: autibsppc 0xfffffe000a9ca4f0
```
##### `0xfffffe000aac5860` → `0xfffffe000a9ca530` (21 → 21 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000aac58ac: ldp x29, x30, [sp], #0x10
- 0xfffffe000aac58b0: retabsppc 0xfffffe000aac5864
+ 0xfffffe000a9ca580: retabsppc 0xfffffe000a9ca534
```
##### `0xfffffe000aac58c4` → `0xfffffe000a9ca594` (7 → 7 instrs — refs: '/Library/Caches/com.apple.xbs/3C673598-3FEA-4BC4-8B07-1A4970', '/Library/Caches/com.apple.xbs/86B9E49E-EFB2-46FD-94DF-72AE05')
```diff
  0xfffffe000aac58c8: adrp x8, 0xfffffe0007de3000
- 0xfffffe000aac58cc: add x8, x8, #0x11a
+ 0xfffffe000a9ca59c: add x8, x8, #0x59a
```
##### `0xfffffe000aac5910` → `0xfffffe000a9ca5e0` (51 → 51 instrs)
```diff
  0xfffffe000aac59d0: add sp, sp, #0xf0
- 0xfffffe000aac59d4: retabsppc 0xfffffe000aac5914
+ 0xfffffe000a9ca6a4: retabsppc 0xfffffe000a9ca5e4
```
##### `0xfffffe000aac59dc` → `0xfffffe000a9ca6ac` (65 → 65 instrs)
```diff
  0xfffffe000aac5ad4: add sp, sp, #0x110
- 0xfffffe000aac5ad8: retabsppc 0xfffffe000aac59e0
+ 0xfffffe000a9ca7a8: retabsppc 0xfffffe000a9ca6b0
```
##### `0xfffffe000aac5ecc` → `0xfffffe000a9cab9c` (230 → 230 instrs)
```diff
  0xfffffe000aac6254: add sp, sp, #0x150
- 0xfffffe000aac6258: retabsppc 0xfffffe000aac5ed0
+ 0xfffffe000a9caf28: retabsppc 0xfffffe000a9caba0
```
##### `0xfffffe000aac65a4` → `0xfffffe000a9cb25c` (13 → 13 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aac65b4: mov w8, w1
- 0xfffffe000aac65b8: mov w9, #0x33f
+ 0xfffffe000a9cb270: mov w9, #0x336
```
</details>

#### Removed Functions (1)

| Old VA | Instrs | Referenced Strings |
| :--- | ---: | :--- |
| `0xfffffe000aac9fc8` | `81` | — |

## `com.apple.driver.IODARTFamily` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe00079ff0f0` → `0xfffffe00079d76c0`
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
| `0xfffffe000a1b4440` | `0xfffffe000a0b7e70` | `280 → 280` | `7` | — |
| `0xfffffe000a1bf154` | `0xfffffe000a0c2b84` | `375 → 375` | `4` | `callPlatformFunction`, `IODARTMapper`, `(%s) %s::%s: passed object %p is not IODARTVMAllocator\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a1b52e0` | `0xfffffe000a0b8d10` | `30 → 30` | `2` | — |
| `0xfffffe000a1ba310` | `0xfffffe000a0bdd40` | `95 → 95` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a1ba8c4` | `0xfffffe000a0be2f4` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a1ba948` | `0xfffffe000a0be378` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a1bae54` | `0xfffffe000a0be884` | `78 → 78` | `2` | `_iomdCacheReclaimStop`, `IODARTMapper`, `(%s) %s::%s: result=%d,_reclaimScheduled=%d\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a1bd410` | `0xfffffe000a0c0e40` | `112 → 112` | `2` | `_iovmFree`, `IODARTMapper`, `(%s) %s::%s: free request at 0x%08x has different number of clie…`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a1c3934` | `0xfffffe000a0c7364` | `388 → 388` | `2` | `retrieveVMLimits`, `externalMethod`, `IODARTMapperClient`, `(%s) %s::%s: GetAllocations: no structure or descriptor\n` |
| `0xfffffe000a1b22c0` | `0xfffffe000a0b5cf0` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a1b2314` | `0xfffffe000a0b5d44` | `17 → 17` | `1` | `dead-mappings` |
| `0xfffffe000a1b2370` | `0xfffffe000a0b5da0` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a1b23f4` | `0xfffffe000a0b5e24` | `367 → 367` | `1` | `dart-options`, `smmu-options`, `manual-availability`, `relaxed-rw-protections`, +12 more |
| `0xfffffe000a1b29b0` | `0xfffffe000a0b63e0` | `31 → 31` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a1b2a2c` | `0xfffffe000a0b645c` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a1b2b90` | `0xfffffe000a0b65c0` | `45 → 45` | `1` | — |
| `0xfffffe000a1b2c44` | `0xfffffe000a0b6674` | `13 → 13` | `1` | — |
| `0xfffffe000a1b2c94` | `0xfffffe000a0b66c4` | `39 → 39` | `1` | — |
| `0xfffffe000a1b2d30` | `0xfffffe000a0b6760` | `60 → 60` | `1` | — |
| `0xfffffe000a1b2e20` | `0xfffffe000a0b6850` | `39 → 39` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a1b2eec` | `0xfffffe000a0b691c` | `209 → 209` | `1` | `pt-region-%d`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a1b3230` | `0xfffffe000a0b6c60` | `83 → 83` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a1b337c` | `0xfffffe000a0b6dac` | `77 → 77` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a1b34b0` | `0xfffffe000a0b6ee0` | `109 → 109` | `1` | `%s(%d): L%u(%d) page table @ %p:\n`, `  %016llx`, `%s L%u(%d): %04X:`, `%s\n` |
| `0xfffffe000a1b3664` | `0xfffffe000a0b7094` | `50 → 50` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a1b372c` | `0xfffffe000a0b715c` | `648 → 648` | `1` | `real-time`, `l%u-tt-%u`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, +3 more |
| `0xfffffe000a1b4198` | `0xfffffe000a0b7bc8` | `57 → 57` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a1b42c8` | `0xfffffe000a0b7cf8` | `43 → 43` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a1b4398` | `0xfffffe000a0b7dc8` | `42 → 42` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a1b48a0` | `0xfffffe000a0b82d0` | `40 → 40` | `1` | — |
| `0xfffffe000a1b4958` | `0xfffffe000a0b8388` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a1b4abc` | `0xfffffe000a0b84ec` | `171 → 171` | `1` | `_errorHandlerUnregister`, `IODART`, `(%s) %s::%s: client_function=%p,%p clientObject=%p,%p clientOpti…`, `/IODART.cpp`, +1 more |
| `0xfffffe000a1b4da4` | `0xfffffe000a0b87d4` | `13 → 13` | `1` | — |
| `0xfffffe000a1b4dd8` | `0xfffffe000a0b8808` | `19 → 19` | `1` | — |
| `0xfffffe000a1b4eac` | `0xfffffe000a0b88dc` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a1b4f00` | `0xfffffe000a0b8930` | `14 → 14` | `1` | — |
| `0xfffffe000a1b4f38` | `0xfffffe000a0b8968` | `14 → 14` | `1` | — |
| `0xfffffe000a1b4f80` | `0xfffffe000a0b89b0` | `15 → 15` | `1` | — |
| `0xfffffe000a1b4fe4` | `0xfffffe000a0b8a14` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a1b5030` | `0xfffffe000a0b8a60` | `27 → 27` | `1` | — |
| `0xfffffe000a1b50b0` | `0xfffffe000a0b8ae0` | `23 → 23` | `1` | — |
| `0xfffffe000a1b510c` | `0xfffffe000a0b8b3c` | `23 → 23` | `1` | — |
| `0xfffffe000a1b5168` | `0xfffffe000a0b8b98` | `27 → 27` | `1` | — |
| `0xfffffe000a1b51d4` | `0xfffffe000a0b8c04` | `45 → 45` | `1` | — |
| `0xfffffe000a1b5288` | `0xfffffe000a0b8cb8` | `22 → 22` | `1` | — |
| `0xfffffe000a1b5428` | `0xfffffe000a0b8e58` | `38 → 38` | `1` | `IODART`, `IODARTMapperNub` |
| `0xfffffe000a1b54c0` | `0xfffffe000a0b8ef0` | `12 → 12` | `1` | — |
| `0xfffffe000a1b550c` | `0xfffffe000a0b8f3c` | `19 → 19` | `1` | `IODARTClient` |
| `0xfffffe000a1b5560` | `0xfffffe000a0b8f90` | `14 → 14` | `1` | — |
| `0xfffffe000a1b5598` | `0xfffffe000a0b8fc8` | `14 → 14` | `1` | — |
| `0xfffffe000a1b55e0` | `0xfffffe000a0b9010` | `15 → 15` | `1` | — |
| `0xfffffe000a1b5644` | `0xfffffe000a0b9074` | `19 → 19` | `1` | `IODARTClient` |
| `0xfffffe000a1b5690` | `0xfffffe000a0b90c0` | `27 → 27` | `1` | — |
| `0xfffffe000a1b5710` | `0xfffffe000a0b9140` | `23 → 23` | `1` | — |
| `0xfffffe000a1b576c` | `0xfffffe000a0b919c` | `23 → 23` | `1` | — |
| `0xfffffe000a1b57d0` | `0xfffffe000a0b9200` | `33 → 33` | `1` | — |
| `0xfffffe000a1b5854` | `0xfffffe000a0b9284` | `77 → 77` | `1` | `destroyMapper` |
| `0xfffffe000a1b5988` | `0xfffffe000a0b93b8` | `32 → 32` | `1` | — |
| `0xfffffe000a1b5a08` | `0xfffffe000a0b9438` | `96 → 96` | `1` | `_mapClientBuffer`, `IODARTClient`, `(%s) %s::%s: descriptor map failed\n`, `/IODARTClient.cpp`, +1 more |
| `0xfffffe000a1b5b88` | `0xfffffe000a0b95b8` | `62 → 62` | `1` | — |
| … | … | … | … | _154 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 214)</i></summary>

##### `0xfffffe000a1b4440` → `0xfffffe000a0b7e70` (280 → 280 instrs)
```diff
  0xfffffe000a1b44ec: ldp x26, x25, [sp], #0x50
- 0xfffffe000a1b44f0: autibsppc 0xfffffe000a1b4444
+ 0xfffffe000a0b7f20: autibsppc 0xfffffe000a0b7e74
  0xfffffe000a1b4538: ldp x26, x25, [sp], #0x50
- 0xfffffe000a1b453c: autibsppc 0xfffffe000a1b4444
+ 0xfffffe000a0b7f6c: autibsppc 0xfffffe000a0b7e74
  0xfffffe000a1b4570: ldp x26, x25, [sp], #0x50
- 0xfffffe000a1b4574: retabsppc 0xfffffe000a1b4444
+ 0xfffffe000a0b7fa4: retabsppc 0xfffffe000a0b7e74
  0xfffffe000a1b465c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a1b4660: autibsppc 0xfffffe000a1b4444
+ 0xfffffe000a0b8090: autibsppc 0xfffffe000a0b7e74
  0xfffffe000a1b4730: ldp x26, x25, [sp], #0x50
- 0xfffffe000a1b4734: autibsppc 0xfffffe000a1b4444
+ 0xfffffe000a0b8164: autibsppc 0xfffffe000a0b7e74
  0xfffffe000a1b47d8: ldp x26, x25, [sp], #0x50
- 0xfffffe000a1b47dc: autibsppc 0xfffffe000a1b4444
+ 0xfffffe000a0b820c: autibsppc 0xfffffe000a0b7e74
  0xfffffe000a1b488c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a1b4890: autibsppc 0xfffffe000a1b4444
+ 0xfffffe000a0b82c0: autibsppc 0xfffffe000a0b7e74
```
##### `0xfffffe000a1bf154` → `0xfffffe000a0c2b84` (375 → 375 instrs — refs: 'callPlatformFunction', 'IODARTMapper', '(%s) %s::%s: passed object %p is not IODARTVMAllocator\n')
```diff
  0xfffffe000a1bf3b8: add sp, sp, #0x90
- 0xfffffe000a1bf3bc: autibsppc 0xfffffe000a1bf158
+ 0xfffffe000a0c2dec: autibsppc 0xfffffe000a0c2b88
  0xfffffe000a1bf450: add sp, sp, #0x90
- 0xfffffe000a1bf454: autibsppc 0xfffffe000a1bf158
+ 0xfffffe000a0c2e84: autibsppc 0xfffffe000a0c2b88
  0xfffffe000a1bf55c: add sp, sp, #0x90
- 0xfffffe000a1bf560: retabsppc 0xfffffe000a1bf158
+ 0xfffffe000a0c2f90: retabsppc 0xfffffe000a0c2b88
  0xfffffe000a1bf5a0: add sp, sp, #0x90
- 0xfffffe000a1bf5a4: autibsppc 0xfffffe000a1bf158
+ 0xfffffe000a0c2fd4: autibsppc 0xfffffe000a0c2b88
```
##### `0xfffffe000a1b52e0` → `0xfffffe000a0b8d10` (30 → 30 instrs)
```diff
  0xfffffe000a1b5318: ldp x22, x21, [sp], #0x30
- 0xfffffe000a1b531c: retabsppc 0xfffffe000a1b52e4
+ 0xfffffe000a0b8d4c: retabsppc 0xfffffe000a0b8d14
  0xfffffe000a1b5344: ldp x22, x21, [sp], #0x30
- 0xfffffe000a1b5348: autibsppc 0xfffffe000a1b52e4
+ 0xfffffe000a0b8d78: autibsppc 0xfffffe000a0b8d14
```
##### `0xfffffe000a1ba310` → `0xfffffe000a0bdd40` (95 → 95 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a1ba35c: add sp, sp, #0x40
- 0xfffffe000a1ba360: retabsppc 0xfffffe000a1ba314
+ 0xfffffe000a0bdd90: retabsppc 0xfffffe000a0bdd44
  0xfffffe000a1ba428: add sp, sp, #0x40
- 0xfffffe000a1ba42c: autibsppc 0xfffffe000a1ba314
+ 0xfffffe000a0bde5c: autibsppc 0xfffffe000a0bdd44
```
##### `0xfffffe000a1ba8c4` → `0xfffffe000a0be2f4` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a1ba908: add sp, sp, #0x40
- 0xfffffe000a1ba90c: autibsppc 0xfffffe000a1ba8c8
+ 0xfffffe000a0be33c: autibsppc 0xfffffe000a0be2f8
  0xfffffe000a1ba91c: add sp, sp, #0x40
- 0xfffffe000a1ba920: retabsppc 0xfffffe000a1ba8c8
+ 0xfffffe000a0be350: retabsppc 0xfffffe000a0be2f8
```
##### `0xfffffe000a1ba948` → `0xfffffe000a0be378` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a1ba98c: add sp, sp, #0x40
- 0xfffffe000a1ba990: autibsppc 0xfffffe000a1ba94c
+ 0xfffffe000a0be3c0: autibsppc 0xfffffe000a0be37c
  0xfffffe000a1ba9a0: add sp, sp, #0x40
- 0xfffffe000a1ba9a4: retabsppc 0xfffffe000a1ba94c
+ 0xfffffe000a0be3d4: retabsppc 0xfffffe000a0be37c
```
##### `0xfffffe000a1bae54` → `0xfffffe000a0be884` (78 → 78 instrs — refs: '_iomdCacheReclaimStop', 'IODARTMapper', '(%s) %s::%s: result=%d,_reclaimScheduled=%d\n')
```diff
  0xfffffe000a1baf1c: add sp, sp, #0x50
- 0xfffffe000a1baf20: retabsppc 0xfffffe000a1bae58
+ 0xfffffe000a0be950: retabsppc 0xfffffe000a0be888
  0xfffffe000a1baf5c: add sp, sp, #0x50
- 0xfffffe000a1baf60: autibsppc 0xfffffe000a1bae58
+ 0xfffffe000a0be990: autibsppc 0xfffffe000a0be888
```
##### `0xfffffe000a1bd410` → `0xfffffe000a0c0e40` (112 → 112 instrs — refs: '_iovmFree', 'IODARTMapper', '(%s) %s::%s: free request at 0x%08x has different number of ')
```diff
  0xfffffe000a1bd4e8: add sp, sp, #0xa0
- 0xfffffe000a1bd4ec: autibsppc 0xfffffe000a1bd414
+ 0xfffffe000a0c0f1c: autibsppc 0xfffffe000a0c0e44
  0xfffffe000a1bd5a4: add sp, sp, #0xa0
- 0xfffffe000a1bd5a8: retabsppc 0xfffffe000a1bd414
+ 0xfffffe000a0c0fd8: retabsppc 0xfffffe000a0c0e44
```
##### `0xfffffe000a1c3934` → `0xfffffe000a0c7364` (388 → 388 instrs — refs: 'retrieveVMLimits', 'externalMethod', 'IODARTMapperClient')
```diff
  0xfffffe000a1c3d50: add sp, sp, #0xa0
- 0xfffffe000a1c3d54: autibsppc 0xfffffe000a1c3938
+ 0xfffffe000a0c7784: autibsppc 0xfffffe000a0c7368
  0xfffffe000a1c3d9c: add sp, sp, #0xa0
- 0xfffffe000a1c3da0: retabsppc 0xfffffe000a1c3938
+ 0xfffffe000a0c77d0: retabsppc 0xfffffe000a0c7368
```
##### `0xfffffe000a1b22c0` → `0xfffffe000a0b5cf0` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a1b2304: ldp x29, x30, [sp], #0x10
- 0xfffffe000a1b2308: retabsppc 0xfffffe000a1b22c4
+ 0xfffffe000a0b5d38: retabsppc 0xfffffe000a0b5cf4
```
##### `0xfffffe000a1b2314` → `0xfffffe000a0b5d44` (17 → 17 instrs — refs: 'dead-mappings')
```diff
  0xfffffe000a1b2350: ldp x29, x30, [sp], #0x10
- 0xfffffe000a1b2354: retabsppc 0xfffffe000a1b2318
+ 0xfffffe000a0b5d84: retabsppc 0xfffffe000a0b5d48
```
##### `0xfffffe000a1b2370` → `0xfffffe000a0b5da0` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a1b23b4: ldp x29, x30, [sp], #0x10
- 0xfffffe000a1b23b8: retabsppc 0xfffffe000a1b2374
+ 0xfffffe000a0b5de8: retabsppc 0xfffffe000a0b5da4
```
##### `0xfffffe000a1b23f4` → `0xfffffe000a0b5e24` (367 → 367 instrs — refs: 'dart-options', 'smmu-options', 'manual-availability')
```diff
  0xfffffe000a1b2904: add sp, sp, #0x60
- 0xfffffe000a1b2908: retabsppc 0xfffffe000a1b23f8
+ 0xfffffe000a0b6338: retabsppc 0xfffffe000a0b5e28
```
##### `0xfffffe000a1b29b0` → `0xfffffe000a0b63e0` (31 → 31 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a1b29f4: add sp, sp, #0x30
- 0xfffffe000a1b29f8: retabsppc 0xfffffe000a1b29b4
+ 0xfffffe000a0b6428: retabsppc 0xfffffe000a0b63e4
```
##### `0xfffffe000a1b2a2c` → `0xfffffe000a0b645c` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a1b2b58: add sp, sp, #0x50
- 0xfffffe000a1b2b5c: autibsppc 0xfffffe000a1b2a30
+ 0xfffffe000a0b658c: autibsppc 0xfffffe000a0b6460
```
##### `0xfffffe000a1b2b90` → `0xfffffe000a0b65c0` (45 → 45 instrs)
```diff
  0xfffffe000a1b2c3c: ldp x22, x21, [sp], #0x30
- 0xfffffe000a1b2c40: retabsppc 0xfffffe000a1b2b94
+ 0xfffffe000a0b6670: retabsppc 0xfffffe000a0b65c4
```
##### `0xfffffe000a1b2c44` → `0xfffffe000a0b6674` (13 → 13 instrs)
```diff
  0xfffffe000a1b2c70: ldp x20, x19, [sp], #0x20
- 0xfffffe000a1b2c74: retabsppc 0xfffffe000a1b2c48
+ 0xfffffe000a0b66a4: retabsppc 0xfffffe000a0b6678
```
##### `0xfffffe000a1b2c94` → `0xfffffe000a0b66c4` (39 → 39 instrs)
```diff
  0xfffffe000a1b2d24: ldp x22, x21, [sp], #0x30
- 0xfffffe000a1b2d28: autibsppc 0xfffffe000a1b2c94
+ 0xfffffe000a0b6758: autibsppc 0xfffffe000a0b66c4
```
##### `0xfffffe000a1b2d30` → `0xfffffe000a0b6760` (60 → 60 instrs)
```diff
  0xfffffe000a1b2e18: ldp x22, x21, [sp], #0x30
- 0xfffffe000a1b2e1c: retabsppc 0xfffffe000a1b2d34
+ 0xfffffe000a0b684c: retabsppc 0xfffffe000a0b6764
```
##### `0xfffffe000a1b2e20` → `0xfffffe000a0b6850` (39 → 39 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a1b2e90: add sp, sp, #0x40
- 0xfffffe000a1b2e94: retabsppc 0xfffffe000a1b2e24
+ 0xfffffe000a0b68c4: retabsppc 0xfffffe000a0b6854
```
##### `0xfffffe000a1b2eec` → `0xfffffe000a0b691c` (209 → 209 instrs — refs: 'pt-region-%d', '/IODART.cpp', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a1b3194: add sp, sp, #0x110
- 0xfffffe000a1b3198: retabsppc 0xfffffe000a1b2ef0
+ 0xfffffe000a0b6bc8: retabsppc 0xfffffe000a0b6920
```
##### `0xfffffe000a1b3230` → `0xfffffe000a0b6c60` (83 → 83 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a1b3344: add sp, sp, #0x30
- 0xfffffe000a1b3348: retabsppc 0xfffffe000a1b3234
+ 0xfffffe000a0b6d78: retabsppc 0xfffffe000a0b6c64
```
##### `0xfffffe000a1b337c` → `0xfffffe000a0b6dac` (77 → 77 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a1b3454: add sp, sp, #0x70
- 0xfffffe000a1b3458: retabsppc 0xfffffe000a1b3380
+ 0xfffffe000a0b6e88: retabsppc 0xfffffe000a0b6db0
```
##### `0xfffffe000a1b34b0` → `0xfffffe000a0b6ee0` (109 → 109 instrs — refs: '%s(%d): L%u(%d) page table @ %p:\n', '  %016llx', '%s L%u(%d): %04X:')
```diff
  0xfffffe000a1b3578: add sp, sp, #0x1a0
- 0xfffffe000a1b357c: retabsppc 0xfffffe000a1b34b4
+ 0xfffffe000a0b6fac: retabsppc 0xfffffe000a0b6ee4
```
##### `0xfffffe000a1b3664` → `0xfffffe000a0b7094` (50 → 50 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a1b36dc: add sp, sp, #0x30
- 0xfffffe000a1b36e0: retabsppc 0xfffffe000a1b3668
+ 0xfffffe000a0b7110: retabsppc 0xfffffe000a0b7098
```
##### `0xfffffe000a1b372c` → `0xfffffe000a0b715c` (648 → 648 instrs — refs: 'real-time', 'l%u-tt-%u', '/IODART.cpp')
```diff
  0xfffffe000a1b4080: add sp, sp, #0x130
- 0xfffffe000a1b4084: retabsppc 0xfffffe000a1b3730
+ 0xfffffe000a0b7ab4: retabsppc 0xfffffe000a0b7160
```
##### `0xfffffe000a1b4198` → `0xfffffe000a0b7bc8` (57 → 57 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a1b422c: add sp, sp, #0x30
- 0xfffffe000a1b4230: retabsppc 0xfffffe000a1b419c
+ 0xfffffe000a0b7c60: retabsppc 0xfffffe000a0b7bcc
```
##### `0xfffffe000a1b42c8` → `0xfffffe000a0b7cf8` (43 → 43 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a1b4348: add sp, sp, #0x40
- 0xfffffe000a1b434c: retabsppc 0xfffffe000a1b42cc
+ 0xfffffe000a0b7d7c: retabsppc 0xfffffe000a0b7cfc
```
##### `0xfffffe000a1b4398` → `0xfffffe000a0b7dc8` (42 → 42 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a1b4408: add sp, sp, #0x40
- 0xfffffe000a1b440c: autibsppc 0xfffffe000a1b439c
+ 0xfffffe000a0b7e3c: autibsppc 0xfffffe000a0b7dcc
```
##### `0xfffffe000a1b48a0` → `0xfffffe000a0b82d0` (40 → 40 instrs)
```diff
  0xfffffe000a1b4938: ldp x24, x23, [sp], #0x40
- 0xfffffe000a1b493c: retabsppc 0xfffffe000a1b48a4
+ 0xfffffe000a0b836c: retabsppc 0xfffffe000a0b82d4
```
##### `0xfffffe000a1b4958` → `0xfffffe000a0b8388` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a1b4a90: add sp, sp, #0x70
- 0xfffffe000a1b4a94: retabsppc 0xfffffe000a1b495c
+ 0xfffffe000a0b84c4: retabsppc 0xfffffe000a0b838c
```
##### `0xfffffe000a1b4abc` → `0xfffffe000a0b84ec` (171 → 171 instrs — refs: '_errorHandlerUnregister', 'IODART', '(%s) %s::%s: client_function=%p,%p clientObject=%p,%p client')
```diff
  0xfffffe000a1b4d2c: add sp, sp, #0xd0
- 0xfffffe000a1b4d30: retabsppc 0xfffffe000a1b4ac0
+ 0xfffffe000a0b8760: retabsppc 0xfffffe000a0b84f0
```
##### `0xfffffe000a1b4da4` → `0xfffffe000a0b87d4` (13 → 13 instrs)
```diff
  0xfffffe000a1b4dd0: add sp, sp, #0x20
- 0xfffffe000a1b4dd4: retabsppc 0xfffffe000a1b4da8
+ 0xfffffe000a0b8804: retabsppc 0xfffffe000a0b87d8
```
##### `0xfffffe000a1b4dd8` → `0xfffffe000a0b8808` (19 → 19 instrs)
```diff
  0xfffffe000a1b4e1c: ldp x20, x19, [sp], #0x20
- 0xfffffe000a1b4e20: retabsppc 0xfffffe000a1b4ddc
+ 0xfffffe000a0b8850: retabsppc 0xfffffe000a0b880c
```
##### `0xfffffe000a1b4eac` → `0xfffffe000a0b88dc` (19 → 19 instrs — refs: 'IODARTMapperNub')
```diff
  0xfffffe000a1b4ef0: ldp x29, x30, [sp], #0x10
- 0xfffffe000a1b4ef4: retabsppc 0xfffffe000a1b4eb0
+ 0xfffffe000a0b8924: retabsppc 0xfffffe000a0b88e0
```
##### `0xfffffe000a1b4f00` → `0xfffffe000a0b8930` (14 → 14 instrs)
```diff
  0xfffffe000a1b4f30: ldp x29, x30, [sp], #0x10
- 0xfffffe000a1b4f34: retabsppc 0xfffffe000a1b4f04
+ 0xfffffe000a0b8964: retabsppc 0xfffffe000a0b8934
```
##### `0xfffffe000a1b4f38` → `0xfffffe000a0b8968` (14 → 14 instrs)
```diff
  0xfffffe000a1b4f68: ldp x29, x30, [sp], #0x10
- 0xfffffe000a1b4f6c: retabsppc 0xfffffe000a1b4f3c
+ 0xfffffe000a0b899c: retabsppc 0xfffffe000a0b896c
```
##### `0xfffffe000a1b4f80` → `0xfffffe000a0b89b0` (15 → 15 instrs)
```diff
  0xfffffe000a1b4fb0: ldp x20, x19, [sp], #0x20
- 0xfffffe000a1b4fb4: autibsppc 0xfffffe000a1b4f84
+ 0xfffffe000a0b89e4: autibsppc 0xfffffe000a0b89b4
```
##### `0xfffffe000a1b4fe4` → `0xfffffe000a0b8a14` (19 → 19 instrs — refs: 'IODARTMapperNub')
```diff
  0xfffffe000a1b5028: ldp x29, x30, [sp], #0x10
- 0xfffffe000a1b502c: retabsppc 0xfffffe000a1b4fe8
+ 0xfffffe000a0b8a5c: retabsppc 0xfffffe000a0b8a18
```
##### `0xfffffe000a1b5030` → `0xfffffe000a0b8a60` (27 → 27 instrs)
```diff
  0xfffffe000a1b5094: ldp x20, x19, [sp], #0x20
- 0xfffffe000a1b5098: retabsppc 0xfffffe000a1b5034
+ 0xfffffe000a0b8ac8: retabsppc 0xfffffe000a0b8a64
```
</details>
