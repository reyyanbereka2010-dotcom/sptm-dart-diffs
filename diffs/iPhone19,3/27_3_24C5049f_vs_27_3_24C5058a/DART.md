# DART High-Level Diff: 27.3 beta 2 (24C5049f) → 27.3 beta 3 (24C5058a)

## Kext Overview

| Kext | Status | Functions (Old → New) | Changed / Added / Removed | Strings (+/-) |
| :--- | :--- | :---: | :---: | :---: |
| `com.apple.driver.AppleGen3DART` | `changed` | `187 → 187` | `93 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.AudioSharedDARTMapperProxy` | `changed` | `157 → 157` | `58 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.IODARTFamily` | `changed` | `398 → 398` | `214 / +0 / -0` | `+0 / -0` |

## `com.apple.driver.AppleGen3DART` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe000747ea10` → `0xfffffe000747ea10`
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
| `0xfffffe0008d18ec0` | `0xfffffe0008d18f20` | `69 → 69` | `2` | — |
| `0xfffffe0008d1b034` | `0xfffffe0008d1b094` | `99 → 99` | `2` | `_interruptAction`, `AppleGen3DART`, `(%s) %s::%s: DART interrupt while dirty shutdown is in progress\…`, `(%s) %s::%s: Spurious DART/SMMU interrupt: interrupt index %d\n` |
| `0xfffffe0008d1b8d8` | `0xfffffe0008d1b938` | `415 → 415` | `2` | `SMMU`, `DART`, ` after shutdown`, `_fatalException`, +28 more |
| `0xfffffe0008d1d19c` | `0xfffffe0008d1d1fc` | `28 → 28` | `2` | — |
| `0xfffffe0008d2094c` | `0xfffffe0008d209ac` | `698 → 698` | `2` | `AppleHxDARTSPTM.cpp`, `"dart (%s): remapping allowed only for read-only mapping, iova %…`, `"dart (%s): map_idx oob %zu" @%s:%d`, `"dart (%s): pa %#llx len %#lx wraps around" @%s:%d`, +8 more |
| `0xfffffe0008d157d0` | `0xfffffe0008d15830` | `19 → 19` | `1` | `AppleGen3DART` |
| `0xfffffe0008d15824` | `0xfffffe0008d15884` | `14 → 14` | `1` | — |
| `0xfffffe0008d1585c` | `0xfffffe0008d158bc` | `14 → 14` | `1` | — |
| `0xfffffe0008d158a4` | `0xfffffe0008d15904` | `15 → 15` | `1` | — |
| `0xfffffe0008d15908` | `0xfffffe0008d15968` | `19 → 19` | `1` | `AppleGen3DART` |
| `0xfffffe0008d15954` | `0xfffffe0008d159b4` | `27 → 27` | `1` | — |
| `0xfffffe0008d159d4` | `0xfffffe0008d15a34` | `23 → 23` | `1` | — |
| `0xfffffe0008d15a30` | `0xfffffe0008d15a90` | `23 → 23` | `1` | — |
| `0xfffffe0008d15a8c` | `0xfffffe0008d15aec` | `539 → 539` | `1` | `start`, `AppleGen3DART`, `(%s) %s::%s: Full state capture log option ignored -- requires l…`, `dart-id`, +10 more |
| `0xfffffe0008d162f8` | `0xfffffe0008d16358` | `763 → 763` | `1` | `sids`, `bypass`, `bypass-address`, `pio-granularity`, +46 more |
| `0xfffffe0008d16ee4` | `0xfffffe0008d16f44` | `1295 → 1295` | `1` | `protection-granularity`, `vm-size`, `vm-base`, `vm-alignment`, +20 more |
| `0xfffffe0008d18320` | `0xfffffe0008d18380` | `74 → 74` | `1` | `_dartSetupInstance`, ` %s completed for %s instance %d`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d18448` | `0xfffffe0008d184a8` | `42 → 42` | `1` | `_smmuSetup`, ` %s completed for %s`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d184f0` | `0xfffffe0008d18550` | `96 → 96` | `1` | `_smmuSetupInstance`, ` %s completed for %s instance %d`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d18670` | `0xfffffe0008d186d0` | `501 → 501` | `1` | `dual-vc-llt-workaround-%d`, `filter-data-instance-%d`, `dapf-instance-%d`, `allow-dram-apf-slices-%d`, +8 more |
| `0xfffffe0008d18e58` | `0xfffffe0008d18eb8` | `26 → 26` | `1` | — |
| `0xfffffe0008d18fd4` | `0xfffffe0008d19034` | `65 → 65` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d190d8` | `0xfffffe0008d19138` | `29 → 29` | `1` | — |
| `0xfffffe0008d1914c` | `0xfffffe0008d191ac` | `50 → 50` | `1` | — |
| `0xfffffe0008d19214` | `0xfffffe0008d19274` | `80 → 80` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d19654` | `0xfffffe0008d196b4` | `64 → 64` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d19754` | `0xfffffe0008d197b4` | `140 → 140` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d19984` | `0xfffffe0008d199e4` | `85 → 85` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d19ad8` | `0xfffffe0008d19b38` | `65 → 65` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0008d19bdc` | `0xfffffe0008d19c3c` | `113 → 113` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleGen3DART.cpp`, `"%s: failed to create dynamic SID %u for mapper %p: 0x%x" @%s:%d` |
| `0xfffffe0008d19da0` | `0xfffffe0008d19e00` | `142 → 142` | `1` | `AppleGen3DART.cpp`, `"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffe0008d19ff4` | `0xfffffe0008d1a054` | `35 → 35` | `1` | — |
| `0xfffffe0008d1a080` | `0xfffffe0008d1a0e0` | `23 → 23` | `1` | — |
| `0xfffffe0008d1a0dc` | `0xfffffe0008d1a13c` | `123 → 123` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d1a2c8` | `0xfffffe0008d1a328` | `43 → 43` | `1` | — |
| `0xfffffe0008d1a374` | `0xfffffe0008d1a3d4` | `26 → 26` | `1` | — |
| `0xfffffe0008d1a3dc` | `0xfffffe0008d1a43c` | `143 → 143` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0008d1a678` | `0xfffffe0008d1a6d8` | `176 → 176` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0008d1a938` | `0xfffffe0008d1a998` | `190 → 190` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleGen3DART.cpp`, `(%s) %s:%u: VERIFY failed`, +2 more |
| `0xfffffe0008d1ac30` | `0xfffffe0008d1ac90` | `109 → 109` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0008d1ade4` | `0xfffffe0008d1ae44` | `65 → 65` | `1` | — |
| `0xfffffe0008d1af08` | `0xfffffe0008d1af68` | `75 → 75` | `1` | `%s-%d`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d1b1c8` | `0xfffffe0008d1b228` | `62 → 62` | `1` | — |
| `0xfffffe0008d1b2c0` | `0xfffffe0008d1b320` | `114 → 114` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleGen3DART.cpp`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0008d1b488` | `0xfffffe0008d1b4e8` | `215 → 215` | `1` | `AppleGen3DART.cpp`, `"%s (%p): Segment table changed: md %p page %#x segmentRefs[%#ll…`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffe0008d1b7ec` | `0xfffffe0008d1b84c` | `59 → 59` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d1bf54` | `0xfffffe0008d1bfb4` | `255 → 255` | `1` | `read`, `write`, ` after shutdown`, ` when unavailable`, +11 more |
| `0xfffffe0008d1c390` | `0xfffffe0008d1c3f0` | `304 → 304` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d1c850` | `0xfffffe0008d1c8b0` | `231 → 231` | `1` | — |
| `0xfffffe0008d1cbec` | `0xfffffe0008d1cc4c` | `55 → 55` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d1ccc8` | `0xfffffe0008d1cd28` | `55 → 55` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d1cda4` | `0xfffffe0008d1ce04` | `175 → 175` | `1` | `_handleInterrupt`, `AppleGen3DART`, `(%s) %s::%s: DART interrupt while disabled by the client\n` |
| `0xfffffe0008d1d06c` | `0xfffffe0008d1d0cc` | `29 → 29` | `1` | — |
| `0xfffffe0008d1d0e0` | `0xfffffe0008d1d140` | `47 → 47` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d1d20c` | `0xfffffe0008d1d26c` | `97 → 97` | `1` | — |
| `0xfffffe0008d1d3a0` | `0xfffffe0008d1d400` | `123 → 123` | `1` | — |
| `0xfffffe0008d1d58c` | `0xfffffe0008d1d5ec` | `86 → 86` | `1` | — |
| `0xfffffe0008d1d6e4` | `0xfffffe0008d1d744` | `644 → 644` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d1e0fc` | `0xfffffe0008d1e15c` | `170 → 170` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleGen3DART.cpp` |
| `0xfffffe0008d1e3a4` | `0xfffffe0008d1e404` | `44 → 44` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| … | … | … | … | _33 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 93)</i></summary>

##### `0xfffffe0008d18ec0` → `0xfffffe0008d18f20` (69 → 69 instrs)
```diff
  0xfffffe0008d18f0c: ldp x22, x21, [sp], #0x30
- 0xfffffe0008d18f10: autibsppc 0xfffffe0008d18ec4
+ 0xfffffe0008d18f70: autibsppc 0xfffffe0008d18f24
  0xfffffe0008d18fc4: ldp x22, x21, [sp], #0x30
- 0xfffffe0008d18fc8: retabsppc 0xfffffe0008d18ec4
+ 0xfffffe0008d19028: retabsppc 0xfffffe0008d18f24
```
##### `0xfffffe0008d1b034` → `0xfffffe0008d1b094` (99 → 99 instrs — refs: '_interruptAction', 'AppleGen3DART', '(%s) %s::%s: DART interrupt while dirty shutdown is in progr')
```diff
  0xfffffe0008d1b15c: add sp, sp, #0x50
- 0xfffffe0008d1b160: retabsppc 0xfffffe0008d1b038
+ 0xfffffe0008d1b1c0: retabsppc 0xfffffe0008d1b098
  0xfffffe0008d1b1a8: add sp, sp, #0x50
- 0xfffffe0008d1b1ac: autibsppc 0xfffffe0008d1b038
+ 0xfffffe0008d1b20c: autibsppc 0xfffffe0008d1b098
```
##### `0xfffffe0008d1b8d8` → `0xfffffe0008d1b938` (415 → 415 instrs — refs: 'SMMU', 'DART', ' after shutdown')
```diff
  0xfffffe0008d1bc04: add sp, sp, #0xc0
- 0xfffffe0008d1bc08: retabsppc 0xfffffe0008d1b8dc
+ 0xfffffe0008d1bc68: retabsppc 0xfffffe0008d1b93c
  0xfffffe0008d1bc3c: ldrsw x16, [x17, x16, lsl #2]
- 0xfffffe0008d1bc40: adr x17, 0xfffffe0008d1bc40
+ 0xfffffe0008d1bca0: adr x17, 0xfffffe0008d1bca0
```
##### `0xfffffe0008d1d19c` → `0xfffffe0008d1d1fc` (28 → 28 instrs)
```diff
  0xfffffe0008d1d1f4: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d1d1f8: autibsppc 0xfffffe0008d1d1a0
+ 0xfffffe0008d1d258: autibsppc 0xfffffe0008d1d200
  0xfffffe0008d1d204: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d1d208: retabsppc 0xfffffe0008d1d1a0
+ 0xfffffe0008d1d268: retabsppc 0xfffffe0008d1d200
```
##### `0xfffffe0008d2094c` → `0xfffffe0008d209ac` (698 → 698 instrs — refs: 'AppleHxDARTSPTM.cpp', '"dart (%s): remapping allowed only for read-only mapping, io', '"dart (%s): map_idx oob %zu" @%s:%d')
```diff
  0xfffffe0008d209a8: add sp, sp, #0x140
- 0xfffffe0008d209ac: autibsppc 0xfffffe0008d20950
+ 0xfffffe0008d20a0c: autibsppc 0xfffffe0008d209b0
  0xfffffe0008d20a78: add sp, sp, #0x140
- 0xfffffe0008d20a7c: retabsppc 0xfffffe0008d20950
+ 0xfffffe0008d20adc: retabsppc 0xfffffe0008d209b0
```
##### `0xfffffe0008d157d0` → `0xfffffe0008d15830` (19 → 19 instrs — refs: 'AppleGen3DART')
```diff
  0xfffffe0008d15814: ldp x29, x30, [sp], #0x10
- 0xfffffe0008d15818: retabsppc 0xfffffe0008d157d4
+ 0xfffffe0008d15878: retabsppc 0xfffffe0008d15834
```
##### `0xfffffe0008d15824` → `0xfffffe0008d15884` (14 → 14 instrs)
```diff
  0xfffffe0008d15854: ldp x29, x30, [sp], #0x10
- 0xfffffe0008d15858: retabsppc 0xfffffe0008d15828
+ 0xfffffe0008d158b8: retabsppc 0xfffffe0008d15888
```
##### `0xfffffe0008d1585c` → `0xfffffe0008d158bc` (14 → 14 instrs)
```diff
  0xfffffe0008d1588c: ldp x29, x30, [sp], #0x10
- 0xfffffe0008d15890: retabsppc 0xfffffe0008d15860
+ 0xfffffe0008d158f0: retabsppc 0xfffffe0008d158c0
```
##### `0xfffffe0008d158a4` → `0xfffffe0008d15904` (15 → 15 instrs)
```diff
  0xfffffe0008d158d4: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d158d8: autibsppc 0xfffffe0008d158a8
+ 0xfffffe0008d15938: autibsppc 0xfffffe0008d15908
```
##### `0xfffffe0008d15908` → `0xfffffe0008d15968` (19 → 19 instrs — refs: 'AppleGen3DART')
```diff
  0xfffffe0008d1594c: ldp x29, x30, [sp], #0x10
- 0xfffffe0008d15950: retabsppc 0xfffffe0008d1590c
+ 0xfffffe0008d159b0: retabsppc 0xfffffe0008d1596c
```
##### `0xfffffe0008d15954` → `0xfffffe0008d159b4` (27 → 27 instrs)
```diff
  0xfffffe0008d159b8: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d159bc: retabsppc 0xfffffe0008d15958
+ 0xfffffe0008d15a1c: retabsppc 0xfffffe0008d159b8
```
##### `0xfffffe0008d159d4` → `0xfffffe0008d15a34` (23 → 23 instrs)
```diff
  0xfffffe0008d15a28: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d15a2c: retabsppc 0xfffffe0008d159d8
+ 0xfffffe0008d15a8c: retabsppc 0xfffffe0008d15a38
```
##### `0xfffffe0008d15a30` → `0xfffffe0008d15a90` (23 → 23 instrs)
```diff
  0xfffffe0008d15a84: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d15a88: retabsppc 0xfffffe0008d15a34
+ 0xfffffe0008d15ae8: retabsppc 0xfffffe0008d15a94
```
##### `0xfffffe0008d15a8c` → `0xfffffe0008d15aec` (539 → 539 instrs — refs: 'start', 'AppleGen3DART', '(%s) %s::%s: Full state capture log option ignored -- requir')
```diff
  0xfffffe0008d1622c: ldp x28, x27, [sp], #0x60
- 0xfffffe0008d16230: retabsppc 0xfffffe0008d15a90
+ 0xfffffe0008d16290: retabsppc 0xfffffe0008d15af0
```
##### `0xfffffe0008d162f8` → `0xfffffe0008d16358` (763 → 763 instrs — refs: 'sids', 'bypass', 'bypass-address')
```diff
  0xfffffe0008d16e0c: add sp, sp, #0x70
- 0xfffffe0008d16e10: retabsppc 0xfffffe0008d162fc
+ 0xfffffe0008d16e70: retabsppc 0xfffffe0008d1635c
```
##### `0xfffffe0008d16ee4` → `0xfffffe0008d16f44` (1295 → 1295 instrs — refs: 'protection-granularity', 'vm-size', 'vm-base')
```diff
  0xfffffe0008d17fe8: add sp, sp, #0x190
- 0xfffffe0008d17fec: retabsppc 0xfffffe0008d16ee8
+ 0xfffffe0008d1804c: retabsppc 0xfffffe0008d16f48
```
##### `0xfffffe0008d18320` → `0xfffffe0008d18380` (74 → 74 instrs — refs: '_dartSetupInstance', ' %s completed for %s instance %d', '/AppleGen3DART.cpp')
```diff
  0xfffffe0008d18410: add sp, sp, #0x50
- 0xfffffe0008d18414: retabsppc 0xfffffe0008d18324
+ 0xfffffe0008d18474: retabsppc 0xfffffe0008d18384
```
##### `0xfffffe0008d18448` → `0xfffffe0008d184a8` (42 → 42 instrs — refs: '_smmuSetup', ' %s completed for %s', '/AppleGen3DART.cpp')
```diff
  0xfffffe0008d184c4: add sp, sp, #0x30
- 0xfffffe0008d184c8: retabsppc 0xfffffe0008d1844c
+ 0xfffffe0008d18528: retabsppc 0xfffffe0008d184ac
```
##### `0xfffffe0008d184f0` → `0xfffffe0008d18550` (96 → 96 instrs — refs: '_smmuSetupInstance', ' %s completed for %s instance %d', '/AppleGen3DART.cpp')
```diff
  0xfffffe0008d1862c: add sp, sp, #0x60
- 0xfffffe0008d18630: retabsppc 0xfffffe0008d184f4
+ 0xfffffe0008d18690: retabsppc 0xfffffe0008d18554
```
##### `0xfffffe0008d18670` → `0xfffffe0008d186d0` (501 → 501 instrs — refs: 'dual-vc-llt-workaround-%d', 'filter-data-instance-%d', 'dapf-instance-%d')
```diff
  0xfffffe0008d18d0c: ldp x28, x27, [sp], #0x60
- 0xfffffe0008d18d10: retabsppc 0xfffffe0008d18674
+ 0xfffffe0008d18d70: retabsppc 0xfffffe0008d186d4
```
##### `0xfffffe0008d18e58` → `0xfffffe0008d18eb8` (26 → 26 instrs)
```diff
  0xfffffe0008d18eb4: ldp x22, x21, [sp], #0x30
- 0xfffffe0008d18eb8: autibsppc 0xfffffe0008d18e58
+ 0xfffffe0008d18f18: autibsppc 0xfffffe0008d18eb8
```
##### `0xfffffe0008d18fd4` → `0xfffffe0008d19034` (65 → 65 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008d190a0: add sp, sp, #0x50
- 0xfffffe0008d190a4: retabsppc 0xfffffe0008d18fd8
+ 0xfffffe0008d19104: retabsppc 0xfffffe0008d19038
```
##### `0xfffffe0008d190d8` → `0xfffffe0008d19138` (29 → 29 instrs)
```diff
  0xfffffe0008d19144: ldp x22, x21, [sp], #0x30
- 0xfffffe0008d19148: retabsppc 0xfffffe0008d190dc
+ 0xfffffe0008d191a8: retabsppc 0xfffffe0008d1913c
```
##### `0xfffffe0008d1914c` → `0xfffffe0008d191ac` (50 → 50 instrs)
```diff
  0xfffffe0008d1920c: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d19210: retabsppc 0xfffffe0008d19150
+ 0xfffffe0008d19270: retabsppc 0xfffffe0008d191b0
```
##### `0xfffffe0008d19214` → `0xfffffe0008d19274` (80 → 80 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008d19328: add sp, sp, #0x50
- 0xfffffe0008d1932c: retabsppc 0xfffffe0008d19218
+ 0xfffffe0008d1938c: retabsppc 0xfffffe0008d19278
```
##### `0xfffffe0008d19654` → `0xfffffe0008d196b4` (64 → 64 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008d19710: add sp, sp, #0x60
- 0xfffffe0008d19714: retabsppc 0xfffffe0008d19658
+ 0xfffffe0008d19774: retabsppc 0xfffffe0008d196b8
```
##### `0xfffffe0008d19754` → `0xfffffe0008d197b4` (140 → 140 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008d1994c: add sp, sp, #0x60
- 0xfffffe0008d19950: retabsppc 0xfffffe0008d19758
+ 0xfffffe0008d199b0: retabsppc 0xfffffe0008d197b8
```
##### `0xfffffe0008d19984` → `0xfffffe0008d199e4` (85 → 85 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008d19aac: add sp, sp, #0x60
- 0xfffffe0008d19ab0: retabsppc 0xfffffe0008d19988
+ 0xfffffe0008d19b10: retabsppc 0xfffffe0008d199e8
```
##### `0xfffffe0008d19ad8` → `0xfffffe0008d19b38` (65 → 65 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0008d19b80: add sp, sp, #0x50
- 0xfffffe0008d19b84: retabsppc 0xfffffe0008d19adc
+ 0xfffffe0008d19be4: retabsppc 0xfffffe0008d19b3c
```
##### `0xfffffe0008d19bdc` → `0xfffffe0008d19c3c` (113 → 113 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleGen3DART.cpp')
```diff
  0xfffffe0008d19d28: add sp, sp, #0x60
- 0xfffffe0008d19d2c: retabsppc 0xfffffe0008d19be0
+ 0xfffffe0008d19d8c: retabsppc 0xfffffe0008d19c40
```
##### `0xfffffe0008d19da0` → `0xfffffe0008d19e00` (142 → 142 instrs — refs: 'AppleGen3DART.cpp', '"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d', '/AppleGen3DART.cpp')
```diff
  0xfffffe0008d19f84: add sp, sp, #0x70
- 0xfffffe0008d19f88: retabsppc 0xfffffe0008d19da4
+ 0xfffffe0008d19fe8: retabsppc 0xfffffe0008d19e04
```
##### `0xfffffe0008d19ff4` → `0xfffffe0008d1a054` (35 → 35 instrs)
```diff
  0xfffffe0008d1a078: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d1a07c: retabsppc 0xfffffe0008d19ff8
+ 0xfffffe0008d1a0dc: retabsppc 0xfffffe0008d1a058
```
##### `0xfffffe0008d1a080` → `0xfffffe0008d1a0e0` (23 → 23 instrs)
```diff
  0xfffffe0008d1a0d0: ldp x22, x21, [sp], #0x30
- 0xfffffe0008d1a0d4: autibsppc 0xfffffe0008d1a084
+ 0xfffffe0008d1a134: autibsppc 0xfffffe0008d1a0e4
```
##### `0xfffffe0008d1a0dc` → `0xfffffe0008d1a13c` (123 → 123 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008d1a29c: add sp, sp, #0x50
- 0xfffffe0008d1a2a0: retabsppc 0xfffffe0008d1a0e0
+ 0xfffffe0008d1a300: retabsppc 0xfffffe0008d1a140
```
##### `0xfffffe0008d1a2c8` → `0xfffffe0008d1a328` (43 → 43 instrs)
```diff
  0xfffffe0008d1a36c: ldp x24, x23, [sp], #0x40
- 0xfffffe0008d1a370: retabsppc 0xfffffe0008d1a2cc
+ 0xfffffe0008d1a3d0: retabsppc 0xfffffe0008d1a32c
```
##### `0xfffffe0008d1a374` → `0xfffffe0008d1a3d4` (26 → 26 instrs)
```diff
  0xfffffe0008d1a3c8: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d1a3cc: autibsppc 0xfffffe0008d1a378
+ 0xfffffe0008d1a42c: autibsppc 0xfffffe0008d1a3d8
```
##### `0xfffffe0008d1a3dc` → `0xfffffe0008d1a43c` (143 → 143 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0008d1a594: add sp, sp, #0x90
- 0xfffffe0008d1a598: retabsppc 0xfffffe0008d1a3e0
+ 0xfffffe0008d1a5f8: retabsppc 0xfffffe0008d1a440
```
##### `0xfffffe0008d1a678` → `0xfffffe0008d1a6d8` (176 → 176 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0008d1a890: add sp, sp, #0xa0
- 0xfffffe0008d1a894: retabsppc 0xfffffe0008d1a67c
+ 0xfffffe0008d1a8f4: retabsppc 0xfffffe0008d1a6dc
```
##### `0xfffffe0008d1a938` → `0xfffffe0008d1a998` (190 → 190 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleGen3DART.cpp')
```diff
  0xfffffe0008d1ab30: add sp, sp, #0xd0
- 0xfffffe0008d1ab34: retabsppc 0xfffffe0008d1a93c
+ 0xfffffe0008d1ab94: retabsppc 0xfffffe0008d1a99c
```
##### `0xfffffe0008d1ac30` → `0xfffffe0008d1ac90` (109 → 109 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0008d1ad6c: add sp, sp, #0x60
- 0xfffffe0008d1ad70: retabsppc 0xfffffe0008d1ac34
+ 0xfffffe0008d1add0: retabsppc 0xfffffe0008d1ac94
```
</details>

## `com.apple.driver.AudioSharedDARTMapperProxy` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe0007db87a0` → `0xfffffe0007db8890`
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
| `0xfffffe000a9725b0` | `0xfffffe000a972a60` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a972604` | `0xfffffe000a972ab4` | `15 → 15` | `1` | — |
| `0xfffffe000a972640` | `0xfffffe000a972af0` | `15 → 15` | `1` | — |
| `0xfffffe000a97267c` | `0xfffffe000a972b2c` | `38 → 38` | `1` | — |
| `0xfffffe000a972714` | `0xfffffe000a972bc4` | `38 → 38` | `1` | — |
| `0xfffffe000a9727ac` | `0xfffffe000a972c5c` | `15 → 15` | `1` | — |
| `0xfffffe000a972810` | `0xfffffe000a972cc0` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a97285c` | `0xfffffe000a972d0c` | `28 → 28` | `1` | — |
| `0xfffffe000a9728e0` | `0xfffffe000a972d90` | `24 → 24` | `1` | — |
| `0xfffffe000a972940` | `0xfffffe000a972df0` | `24 → 24` | `1` | — |
| `0xfffffe000a9729a0` | `0xfffffe000a972e50` | `156 → 156` | `1` | — |
| `0xfffffe000a972c10` | `0xfffffe000a9730c0` | `56 → 56` | `1` | — |
| `0xfffffe000a972cf0` | `0xfffffe000a9731a0` | `106 → 106` | `1` | — |
| `0xfffffe000a972e98` | `0xfffffe000a973348` | `21 → 21` | `1` | — |
| `0xfffffe000a972f10` | `0xfffffe000a9733c0` | `21 → 21` | `1` | — |
| `0xfffffe000a972f64` | `0xfffffe000a973414` | `18 → 18` | `1` | — |
| `0xfffffe000a972fac` | `0xfffffe000a97345c` | `15 → 15` | `1` | — |
| `0xfffffe000a972ff0` | `0xfffffe000a9734a0` | `21 → 21` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a973054` | `0xfffffe000a973504` | `7 → 7` | `1` | `/Library/Caches/com.apple.xbs/2EA5A346-17C9-47F9-B75D-F9CBAF3409…`, `/Library/Caches/com.apple.xbs/3C673598-3FEA-4BC4-8B07-1A4970AAF8…` |
| `0xfffffe000a9730a0` | `0xfffffe000a973550` | `51 → 51` | `1` | — |
| `0xfffffe000a97316c` | `0xfffffe000a97361c` | `65 → 65` | `1` | — |
| `0xfffffe000a97365c` | `0xfffffe000a973b0c` | `230 → 230` | `1` | — |
| `0xfffffe000a973d50` | `0xfffffe000a974200` | `210 → 210` | `1` | — |
| `0xfffffe000a974098` | `0xfffffe000a974548` | `210 → 210` | `1` | — |
| `0xfffffe000a9743e0` | `0xfffffe000a974890` | `22 → 22` | `1` | — |
| `0xfffffe000a974438` | `0xfffffe000a9748e8` | `29 → 29` | `1` | — |
| `0xfffffe000a9744c8` | `0xfffffe000a974978` | `11 → 11` | `1` | — |
| `0xfffffe000a9744f4` | `0xfffffe000a9749a4` | `47 → 47` | `1` | — |
| `0xfffffe000a9745b0` | `0xfffffe000a974a60` | `401 → 401` | `1` | — |
| `0xfffffe000a974bf4` | `0xfffffe000a9750a4` | `174 → 174` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a974eac` | `0xfffffe000a97535c` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a97513c` | `0xfffffe000a9755ec` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9753d8` | `0xfffffe000a975888` | `139 → 139` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a975604` | `0xfffffe000a975ab4` | `152 → 152` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a975970` | `0xfffffe000a975e20` | `144 → 144` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a975bb0` | `0xfffffe000a976060` | `163 → 163` | `1` | — |
| `0xfffffe000a975e48` | `0xfffffe000a9762f8` | `95 → 95` | `1` | — |
| `0xfffffe000a975fc4` | `0xfffffe000a976474` | `115 → 115` | `1` | — |
| `0xfffffe000a97619c` | `0xfffffe000a97664c` | `93 → 93` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a976310` | `0xfffffe000a9767c0` | `102 → 102` | `1` | — |
| `0xfffffe000a9764a8` | `0xfffffe000a976958` | `57 → 57` | `1` | — |
| `0xfffffe000a97658c` | `0xfffffe000a976a3c` | `279 → 279` | `1` | — |
| `0xfffffe000a9769e8` | `0xfffffe000a976e98` | `136 → 136` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a976c08` | `0xfffffe000a9770b8` | `151 → 151` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a976e70` | `0xfffffe000a977320` | `133 → 133` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a977084` | `0xfffffe000a977534` | `150 → 150` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a9772e8` | `0xfffffe000a977798` | `64 → 64` | `1` | — |
| `0xfffffe000a9773e8` | `0xfffffe000a977898` | `89 → 89` | `1` | — |
| `0xfffffe000a97754c` | `0xfffffe000a9779fc` | `102 → 102` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9776e4` | `0xfffffe000a977b94` | `101 → 101` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a977964` | `0xfffffe000a977e14` | `26 → 26` | `1` | `started` |
| `0xfffffe000a9779cc` | `0xfffffe000a977e7c` | `24 → 24` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a977a2c` | `0xfffffe000a977edc` | `25 → 25` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a977a90` | `0xfffffe000a977f40` | `26 → 26` | `1` | `!((mExclaveCommsEndpoint) == nullptr)` |
| `0xfffffe000a977af8` | `0xfffffe000a977fa8` | `26 → 26` | `1` | `!((mWorkLoop) == nullptr)` |
| `0xfffffe000a977b60` | `0xfffffe000a978010` | `26 → 26` | `1` | `!((provider) == nullptr)` |
| `0xfffffe000a977bc8` | `0xfffffe000a978078` | `26 → 26` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a977c30` | `0xfffffe000a9780e0` | `26 → 26` | `1` | `ret = ret == 0 ` |

<details>
<summary><i>View normalized instruction diffs (top 40 of 58)</i></summary>

##### `0xfffffe000a9725b0` → `0xfffffe000a972a60` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a9725f4: ldp x29, x30, [sp], #0x10
- 0xfffffe000a9725f8: retabsppc 0xfffffe000a9725b4
+ 0xfffffe000a972aa8: retabsppc 0xfffffe000a972a64
```
##### `0xfffffe000a972604` → `0xfffffe000a972ab4` (15 → 15 instrs)
```diff
  0xfffffe000a972638: ldp x29, x30, [sp], #0x10
- 0xfffffe000a97263c: retabsppc 0xfffffe000a972608
+ 0xfffffe000a972aec: retabsppc 0xfffffe000a972ab8
```
##### `0xfffffe000a972640` → `0xfffffe000a972af0` (15 → 15 instrs)
```diff
  0xfffffe000a972674: ldp x29, x30, [sp], #0x10
- 0xfffffe000a972678: retabsppc 0xfffffe000a972644
+ 0xfffffe000a972b28: retabsppc 0xfffffe000a972af4
```
##### `0xfffffe000a97267c` → `0xfffffe000a972b2c` (38 → 38 instrs)
```diff
  0xfffffe000a972708: ldp x20, x19, [sp], #0x20
- 0xfffffe000a97270c: autibsppc 0xfffffe000a972680
+ 0xfffffe000a972bbc: autibsppc 0xfffffe000a972b30
```
##### `0xfffffe000a972714` → `0xfffffe000a972bc4` (38 → 38 instrs)
```diff
  0xfffffe000a9727a0: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9727a4: autibsppc 0xfffffe000a972718
+ 0xfffffe000a972c54: autibsppc 0xfffffe000a972bc8
```
##### `0xfffffe000a9727ac` → `0xfffffe000a972c5c` (15 → 15 instrs)
```diff
  0xfffffe000a9727dc: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9727e0: autibsppc 0xfffffe000a9727b0
+ 0xfffffe000a972c90: autibsppc 0xfffffe000a972c60
```
##### `0xfffffe000a972810` → `0xfffffe000a972cc0` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a972854: ldp x29, x30, [sp], #0x10
- 0xfffffe000a972858: retabsppc 0xfffffe000a972814
+ 0xfffffe000a972d08: retabsppc 0xfffffe000a972cc4
```
##### `0xfffffe000a97285c` → `0xfffffe000a972d0c` (28 → 28 instrs)
```diff
  0xfffffe000a9728c4: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9728c8: retabsppc 0xfffffe000a972860
+ 0xfffffe000a972d78: retabsppc 0xfffffe000a972d10
```
##### `0xfffffe000a9728e0` → `0xfffffe000a972d90` (24 → 24 instrs)
```diff
  0xfffffe000a972938: ldp x20, x19, [sp], #0x20
- 0xfffffe000a97293c: retabsppc 0xfffffe000a9728e4
+ 0xfffffe000a972dec: retabsppc 0xfffffe000a972d94
```
##### `0xfffffe000a972940` → `0xfffffe000a972df0` (24 → 24 instrs)
```diff
  0xfffffe000a972998: ldp x20, x19, [sp], #0x20
- 0xfffffe000a97299c: retabsppc 0xfffffe000a972944
+ 0xfffffe000a972e4c: retabsppc 0xfffffe000a972df4
```
##### `0xfffffe000a9729a0` → `0xfffffe000a972e50` (156 → 156 instrs)
```diff
  0xfffffe000a972c08: add sp, sp, #0x40
- 0xfffffe000a972c0c: retabsppc 0xfffffe000a9729a4
+ 0xfffffe000a9730bc: retabsppc 0xfffffe000a972e54
```
##### `0xfffffe000a972c10` → `0xfffffe000a9730c0` (56 → 56 instrs)
```diff
  0xfffffe000a972ce8: add sp, sp, #0xa0
- 0xfffffe000a972cec: retabsppc 0xfffffe000a972c14
+ 0xfffffe000a97319c: retabsppc 0xfffffe000a9730c4
```
##### `0xfffffe000a972cf0` → `0xfffffe000a9731a0` (106 → 106 instrs)
```diff
  0xfffffe000a972e68: add sp, sp, #0x70
- 0xfffffe000a972e6c: retabsppc 0xfffffe000a972cf4
+ 0xfffffe000a97331c: retabsppc 0xfffffe000a9731a4
```
##### `0xfffffe000a972e98` → `0xfffffe000a973348` (21 → 21 instrs)
```diff
  0xfffffe000a972ee4: add sp, sp, #0x30
- 0xfffffe000a972ee8: retabsppc 0xfffffe000a972e9c
+ 0xfffffe000a973398: retabsppc 0xfffffe000a97334c
```
##### `0xfffffe000a972f10` → `0xfffffe000a9733c0` (21 → 21 instrs)
```diff
  0xfffffe000a972f5c: add sp, sp, #0x30
- 0xfffffe000a972f60: retabsppc 0xfffffe000a972f14
+ 0xfffffe000a973410: retabsppc 0xfffffe000a9733c4
```
##### `0xfffffe000a972f64` → `0xfffffe000a973414` (18 → 18 instrs)
```diff
  0xfffffe000a972fa0: ldp x20, x19, [sp], #0x20
- 0xfffffe000a972fa4: autibsppc 0xfffffe000a972f68
+ 0xfffffe000a973454: autibsppc 0xfffffe000a973418
```
##### `0xfffffe000a972fac` → `0xfffffe000a97345c` (15 → 15 instrs)
```diff
  0xfffffe000a972fdc: ldp x20, x19, [sp], #0x20
- 0xfffffe000a972fe0: autibsppc 0xfffffe000a972fb0
+ 0xfffffe000a973490: autibsppc 0xfffffe000a973460
```
##### `0xfffffe000a972ff0` → `0xfffffe000a9734a0` (21 → 21 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a97303c: ldp x29, x30, [sp], #0x10
- 0xfffffe000a973040: retabsppc 0xfffffe000a972ff4
+ 0xfffffe000a9734f0: retabsppc 0xfffffe000a9734a4
```
##### `0xfffffe000a973054` → `0xfffffe000a973504` (7 → 7 instrs — refs: '/Library/Caches/com.apple.xbs/2EA5A346-17C9-47F9-B75D-F9CBAF', '/Library/Caches/com.apple.xbs/3C673598-3FEA-4BC4-8B07-1A4970')
```diff
  0xfffffe000a973058: adrp x8, 0xfffffe0007db8000
- 0xfffffe000a97305c: add x8, x8, #0xe9a
+ 0xfffffe000a97350c: add x8, x8, #0xf8a
```
##### `0xfffffe000a9730a0` → `0xfffffe000a973550` (51 → 51 instrs)
```diff
  0xfffffe000a973160: add sp, sp, #0xf0
- 0xfffffe000a973164: retabsppc 0xfffffe000a9730a4
+ 0xfffffe000a973614: retabsppc 0xfffffe000a973554
```
##### `0xfffffe000a97316c` → `0xfffffe000a97361c` (65 → 65 instrs)
```diff
  0xfffffe000a973264: add sp, sp, #0x110
- 0xfffffe000a973268: retabsppc 0xfffffe000a973170
+ 0xfffffe000a973718: retabsppc 0xfffffe000a973620
```
##### `0xfffffe000a97365c` → `0xfffffe000a973b0c` (230 → 230 instrs)
```diff
  0xfffffe000a9739e4: add sp, sp, #0x150
- 0xfffffe000a9739e8: retabsppc 0xfffffe000a973660
+ 0xfffffe000a973e98: retabsppc 0xfffffe000a973b10
```
##### `0xfffffe000a973d50` → `0xfffffe000a974200` (210 → 210 instrs)
```diff
  0xfffffe000a974088: add sp, sp, #0x130
- 0xfffffe000a97408c: retabsppc 0xfffffe000a973d54
+ 0xfffffe000a97453c: retabsppc 0xfffffe000a974204
```
##### `0xfffffe000a974098` → `0xfffffe000a974548` (210 → 210 instrs)
```diff
  0xfffffe000a9743d0: add sp, sp, #0x130
- 0xfffffe000a9743d4: retabsppc 0xfffffe000a97409c
+ 0xfffffe000a974884: retabsppc 0xfffffe000a97454c
```
##### `0xfffffe000a9743e0` → `0xfffffe000a974890` (22 → 22 instrs)
```diff
  0xfffffe000a974430: ldp x20, x19, [sp], #0x20
- 0xfffffe000a974434: retabsppc 0xfffffe000a9743e4
+ 0xfffffe000a9748e4: retabsppc 0xfffffe000a974894
```
##### `0xfffffe000a974438` → `0xfffffe000a9748e8` (29 → 29 instrs)
```diff
  0xfffffe000a9744a4: ldp x22, x21, [sp], #0x30
- 0xfffffe000a9744a8: retabsppc 0xfffffe000a97443c
+ 0xfffffe000a974958: retabsppc 0xfffffe000a9748ec
```
##### `0xfffffe000a9744c8` → `0xfffffe000a974978` (11 → 11 instrs)
```diff
  0xfffffe000a9744ec: add sp, sp, #0x20
- 0xfffffe000a9744f0: retabsppc 0xfffffe000a9744cc
+ 0xfffffe000a9749a0: retabsppc 0xfffffe000a97497c
```
##### `0xfffffe000a9744f4` → `0xfffffe000a9749a4` (47 → 47 instrs)
```diff
  0xfffffe000a9745a8: add sp, sp, #0x60
- 0xfffffe000a9745ac: retabsppc 0xfffffe000a9744f8
+ 0xfffffe000a974a5c: retabsppc 0xfffffe000a9749a8
```
##### `0xfffffe000a9745b0` → `0xfffffe000a974a60` (401 → 401 instrs)
```diff
  0xfffffe000a974bc0: add sp, sp, #0xf0
- 0xfffffe000a974bc4: retabsppc 0xfffffe000a9745b4
+ 0xfffffe000a975074: retabsppc 0xfffffe000a974a64
```
##### `0xfffffe000a974bf4` → `0xfffffe000a9750a4` (174 → 174 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a974e80: add sp, sp, #0x60
- 0xfffffe000a974e84: retabsppc 0xfffffe000a974bf8
+ 0xfffffe000a975334: retabsppc 0xfffffe000a9750a8
```
##### `0xfffffe000a974eac` → `0xfffffe000a97535c` (164 → 164 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a975110: add sp, sp, #0x60
- 0xfffffe000a975114: retabsppc 0xfffffe000a974eb0
+ 0xfffffe000a9755c4: retabsppc 0xfffffe000a975360
```
##### `0xfffffe000a97513c` → `0xfffffe000a9755ec` (164 → 164 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a9753a0: add sp, sp, #0x60
- 0xfffffe000a9753a4: retabsppc 0xfffffe000a975140
+ 0xfffffe000a975854: retabsppc 0xfffffe000a9755f0
```
##### `0xfffffe000a9753d8` → `0xfffffe000a975888` (139 → 139 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a975598: add sp, sp, #0x120
- 0xfffffe000a97559c: retabsppc 0xfffffe000a9753dc
+ 0xfffffe000a975a4c: retabsppc 0xfffffe000a97588c
```
##### `0xfffffe000a975604` → `0xfffffe000a975ab4` (152 → 152 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffe000a975820: add sp, sp, #0x130
- 0xfffffe000a975824: retabsppc 0xfffffe000a975608
+ 0xfffffe000a975cd4: retabsppc 0xfffffe000a975ab8
```
##### `0xfffffe000a975970` → `0xfffffe000a975e20` (144 → 144 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a975b74: add sp, sp, #0x120
- 0xfffffe000a975b78: retabsppc 0xfffffe000a975974
+ 0xfffffe000a976028: retabsppc 0xfffffe000a975e24
```
##### `0xfffffe000a975bb0` → `0xfffffe000a976060` (163 → 163 instrs)
```diff
  0xfffffe000a975e18: add sp, sp, #0x140
- 0xfffffe000a975e1c: retabsppc 0xfffffe000a975bb4
+ 0xfffffe000a9762cc: retabsppc 0xfffffe000a976064
```
##### `0xfffffe000a975e48` → `0xfffffe000a9762f8` (95 → 95 instrs)
```diff
  0xfffffe000a975fb0: add sp, sp, #0xf0
- 0xfffffe000a975fb4: retabsppc 0xfffffe000a975e4c
+ 0xfffffe000a976464: retabsppc 0xfffffe000a9762fc
```
##### `0xfffffe000a975fc4` → `0xfffffe000a976474` (115 → 115 instrs)
```diff
  0xfffffe000a976184: add sp, sp, #0x160
- 0xfffffe000a976188: retabsppc 0xfffffe000a975fc8
+ 0xfffffe000a976638: retabsppc 0xfffffe000a976478
```
##### `0xfffffe000a97619c` → `0xfffffe000a97664c` (93 → 93 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a9762e4: add sp, sp, #0x120
- 0xfffffe000a9762e8: retabsppc 0xfffffe000a9761a0
+ 0xfffffe000a976798: retabsppc 0xfffffe000a976650
```
##### `0xfffffe000a976310` → `0xfffffe000a9767c0` (102 → 102 instrs)
```diff
  0xfffffe000a976494: add sp, sp, #0x110
- 0xfffffe000a976498: retabsppc 0xfffffe000a976314
+ 0xfffffe000a976948: retabsppc 0xfffffe000a9767c4
```
</details>

## `com.apple.driver.IODARTFamily` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe00079d3fc0` → `0xfffffe00079d3fc0`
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
| `0xfffffe000a060950` | `0xfffffe000a060be0` | `280 → 280` | `7` | — |
| `0xfffffe000a06b664` | `0xfffffe000a06b8f4` | `375 → 375` | `4` | `callPlatformFunction`, `IODARTMapper`, `(%s) %s::%s: passed object %p is not IODARTVMAllocator\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a0617f0` | `0xfffffe000a061a80` | `30 → 30` | `2` | — |
| `0xfffffe000a066820` | `0xfffffe000a066ab0` | `95 → 95` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a066dd4` | `0xfffffe000a067064` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a066e58` | `0xfffffe000a0670e8` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a067364` | `0xfffffe000a0675f4` | `78 → 78` | `2` | `_iomdCacheReclaimStop`, `IODARTMapper`, `(%s) %s::%s: result=%d,_reclaimScheduled=%d\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a069920` | `0xfffffe000a069bb0` | `112 → 112` | `2` | `_iovmFree`, `IODARTMapper`, `(%s) %s::%s: free request at 0x%08x has different number of clie…`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a06fe44` | `0xfffffe000a0700d4` | `388 → 388` | `2` | `retrieveVMLimits`, `externalMethod`, `IODARTMapperClient`, `(%s) %s::%s: GetAllocations: no structure or descriptor\n` |
| `0xfffffe000a05e7d0` | `0xfffffe000a05ea60` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a05e824` | `0xfffffe000a05eab4` | `17 → 17` | `1` | `dead-mappings` |
| `0xfffffe000a05e880` | `0xfffffe000a05eb10` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a05e904` | `0xfffffe000a05eb94` | `367 → 367` | `1` | `dart-options`, `smmu-options`, `manual-availability`, `relaxed-rw-protections`, +12 more |
| `0xfffffe000a05eec0` | `0xfffffe000a05f150` | `31 → 31` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a05ef3c` | `0xfffffe000a05f1cc` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a05f0a0` | `0xfffffe000a05f330` | `45 → 45` | `1` | — |
| `0xfffffe000a05f154` | `0xfffffe000a05f3e4` | `13 → 13` | `1` | — |
| `0xfffffe000a05f1a4` | `0xfffffe000a05f434` | `39 → 39` | `1` | — |
| `0xfffffe000a05f240` | `0xfffffe000a05f4d0` | `60 → 60` | `1` | — |
| `0xfffffe000a05f330` | `0xfffffe000a05f5c0` | `39 → 39` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a05f3fc` | `0xfffffe000a05f68c` | `209 → 209` | `1` | `pt-region-%d`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a05f740` | `0xfffffe000a05f9d0` | `83 → 83` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a05f88c` | `0xfffffe000a05fb1c` | `77 → 77` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a05f9c0` | `0xfffffe000a05fc50` | `109 → 109` | `1` | `%s(%d): L%u(%d) page table @ %p:\n`, `  %016llx`, `%s L%u(%d): %04X:`, `%s\n` |
| `0xfffffe000a05fb74` | `0xfffffe000a05fe04` | `50 → 50` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a05fc3c` | `0xfffffe000a05fecc` | `648 → 648` | `1` | `real-time`, `l%u-tt-%u`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, +3 more |
| `0xfffffe000a0606a8` | `0xfffffe000a060938` | `57 → 57` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a0607d8` | `0xfffffe000a060a68` | `43 → 43` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0608a8` | `0xfffffe000a060b38` | `42 → 42` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a060db0` | `0xfffffe000a061040` | `40 → 40` | `1` | — |
| `0xfffffe000a060e68` | `0xfffffe000a0610f8` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a060fcc` | `0xfffffe000a06125c` | `171 → 171` | `1` | `_errorHandlerUnregister`, `IODART`, `(%s) %s::%s: client_function=%p,%p clientObject=%p,%p clientOpti…`, `/IODART.cpp`, +1 more |
| `0xfffffe000a0612b4` | `0xfffffe000a061544` | `13 → 13` | `1` | — |
| `0xfffffe000a0612e8` | `0xfffffe000a061578` | `19 → 19` | `1` | — |
| `0xfffffe000a0613bc` | `0xfffffe000a06164c` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a061410` | `0xfffffe000a0616a0` | `14 → 14` | `1` | — |
| `0xfffffe000a061448` | `0xfffffe000a0616d8` | `14 → 14` | `1` | — |
| `0xfffffe000a061490` | `0xfffffe000a061720` | `15 → 15` | `1` | — |
| `0xfffffe000a0614f4` | `0xfffffe000a061784` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a061540` | `0xfffffe000a0617d0` | `27 → 27` | `1` | — |
| `0xfffffe000a0615c0` | `0xfffffe000a061850` | `23 → 23` | `1` | — |
| `0xfffffe000a06161c` | `0xfffffe000a0618ac` | `23 → 23` | `1` | — |
| `0xfffffe000a061678` | `0xfffffe000a061908` | `27 → 27` | `1` | — |
| `0xfffffe000a0616e4` | `0xfffffe000a061974` | `45 → 45` | `1` | — |
| `0xfffffe000a061798` | `0xfffffe000a061a28` | `22 → 22` | `1` | — |
| `0xfffffe000a061938` | `0xfffffe000a061bc8` | `38 → 38` | `1` | `IODART`, `IODARTMapperNub` |
| `0xfffffe000a0619d0` | `0xfffffe000a061c60` | `12 → 12` | `1` | — |
| `0xfffffe000a061a1c` | `0xfffffe000a061cac` | `19 → 19` | `1` | `IODARTClient` |
| `0xfffffe000a061a70` | `0xfffffe000a061d00` | `14 → 14` | `1` | — |
| `0xfffffe000a061aa8` | `0xfffffe000a061d38` | `14 → 14` | `1` | — |
| `0xfffffe000a061af0` | `0xfffffe000a061d80` | `15 → 15` | `1` | — |
| `0xfffffe000a061b54` | `0xfffffe000a061de4` | `19 → 19` | `1` | `IODARTClient` |
| `0xfffffe000a061ba0` | `0xfffffe000a061e30` | `27 → 27` | `1` | — |
| `0xfffffe000a061c20` | `0xfffffe000a061eb0` | `23 → 23` | `1` | — |
| `0xfffffe000a061c7c` | `0xfffffe000a061f0c` | `23 → 23` | `1` | — |
| `0xfffffe000a061ce0` | `0xfffffe000a061f70` | `33 → 33` | `1` | — |
| `0xfffffe000a061d64` | `0xfffffe000a061ff4` | `77 → 77` | `1` | `destroyMapper` |
| `0xfffffe000a061e98` | `0xfffffe000a062128` | `32 → 32` | `1` | — |
| `0xfffffe000a061f18` | `0xfffffe000a0621a8` | `96 → 96` | `1` | `_mapClientBuffer`, `IODARTClient`, `(%s) %s::%s: descriptor map failed\n`, `/IODARTClient.cpp`, +1 more |
| `0xfffffe000a062098` | `0xfffffe000a062328` | `62 → 62` | `1` | — |
| … | … | … | … | _154 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 214)</i></summary>

##### `0xfffffe000a060950` → `0xfffffe000a060be0` (280 → 280 instrs)
```diff
  0xfffffe000a0609fc: ldp x26, x25, [sp], #0x50
- 0xfffffe000a060a00: autibsppc 0xfffffe000a060954
+ 0xfffffe000a060c90: autibsppc 0xfffffe000a060be4
  0xfffffe000a060a48: ldp x26, x25, [sp], #0x50
- 0xfffffe000a060a4c: autibsppc 0xfffffe000a060954
+ 0xfffffe000a060cdc: autibsppc 0xfffffe000a060be4
  0xfffffe000a060a80: ldp x26, x25, [sp], #0x50
- 0xfffffe000a060a84: retabsppc 0xfffffe000a060954
+ 0xfffffe000a060d14: retabsppc 0xfffffe000a060be4
  0xfffffe000a060b6c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a060b70: autibsppc 0xfffffe000a060954
+ 0xfffffe000a060e00: autibsppc 0xfffffe000a060be4
  0xfffffe000a060c40: ldp x26, x25, [sp], #0x50
- 0xfffffe000a060c44: autibsppc 0xfffffe000a060954
+ 0xfffffe000a060ed4: autibsppc 0xfffffe000a060be4
  0xfffffe000a060ce8: ldp x26, x25, [sp], #0x50
- 0xfffffe000a060cec: autibsppc 0xfffffe000a060954
+ 0xfffffe000a060f7c: autibsppc 0xfffffe000a060be4
  0xfffffe000a060d9c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a060da0: autibsppc 0xfffffe000a060954
+ 0xfffffe000a061030: autibsppc 0xfffffe000a060be4
```
##### `0xfffffe000a06b664` → `0xfffffe000a06b8f4` (375 → 375 instrs — refs: 'callPlatformFunction', 'IODARTMapper', '(%s) %s::%s: passed object %p is not IODARTVMAllocator\n')
```diff
  0xfffffe000a06b8c8: add sp, sp, #0x90
- 0xfffffe000a06b8cc: autibsppc 0xfffffe000a06b668
+ 0xfffffe000a06bb5c: autibsppc 0xfffffe000a06b8f8
  0xfffffe000a06b960: add sp, sp, #0x90
- 0xfffffe000a06b964: autibsppc 0xfffffe000a06b668
+ 0xfffffe000a06bbf4: autibsppc 0xfffffe000a06b8f8
  0xfffffe000a06ba6c: add sp, sp, #0x90
- 0xfffffe000a06ba70: retabsppc 0xfffffe000a06b668
+ 0xfffffe000a06bd00: retabsppc 0xfffffe000a06b8f8
  0xfffffe000a06bab0: add sp, sp, #0x90
- 0xfffffe000a06bab4: autibsppc 0xfffffe000a06b668
+ 0xfffffe000a06bd44: autibsppc 0xfffffe000a06b8f8
```
##### `0xfffffe000a0617f0` → `0xfffffe000a061a80` (30 → 30 instrs)
```diff
  0xfffffe000a061828: ldp x22, x21, [sp], #0x30
- 0xfffffe000a06182c: retabsppc 0xfffffe000a0617f4
+ 0xfffffe000a061abc: retabsppc 0xfffffe000a061a84
  0xfffffe000a061854: ldp x22, x21, [sp], #0x30
- 0xfffffe000a061858: autibsppc 0xfffffe000a0617f4
+ 0xfffffe000a061ae8: autibsppc 0xfffffe000a061a84
```
##### `0xfffffe000a066820` → `0xfffffe000a066ab0` (95 → 95 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a06686c: add sp, sp, #0x40
- 0xfffffe000a066870: retabsppc 0xfffffe000a066824
+ 0xfffffe000a066b00: retabsppc 0xfffffe000a066ab4
  0xfffffe000a066938: add sp, sp, #0x40
- 0xfffffe000a06693c: autibsppc 0xfffffe000a066824
+ 0xfffffe000a066bcc: autibsppc 0xfffffe000a066ab4
```
##### `0xfffffe000a066dd4` → `0xfffffe000a067064` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a066e18: add sp, sp, #0x40
- 0xfffffe000a066e1c: autibsppc 0xfffffe000a066dd8
+ 0xfffffe000a0670ac: autibsppc 0xfffffe000a067068
  0xfffffe000a066e2c: add sp, sp, #0x40
- 0xfffffe000a066e30: retabsppc 0xfffffe000a066dd8
+ 0xfffffe000a0670c0: retabsppc 0xfffffe000a067068
```
##### `0xfffffe000a066e58` → `0xfffffe000a0670e8` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a066e9c: add sp, sp, #0x40
- 0xfffffe000a066ea0: autibsppc 0xfffffe000a066e5c
+ 0xfffffe000a067130: autibsppc 0xfffffe000a0670ec
  0xfffffe000a066eb0: add sp, sp, #0x40
- 0xfffffe000a066eb4: retabsppc 0xfffffe000a066e5c
+ 0xfffffe000a067144: retabsppc 0xfffffe000a0670ec
```
##### `0xfffffe000a067364` → `0xfffffe000a0675f4` (78 → 78 instrs — refs: '_iomdCacheReclaimStop', 'IODARTMapper', '(%s) %s::%s: result=%d,_reclaimScheduled=%d\n')
```diff
  0xfffffe000a06742c: add sp, sp, #0x50
- 0xfffffe000a067430: retabsppc 0xfffffe000a067368
+ 0xfffffe000a0676c0: retabsppc 0xfffffe000a0675f8
  0xfffffe000a06746c: add sp, sp, #0x50
- 0xfffffe000a067470: autibsppc 0xfffffe000a067368
+ 0xfffffe000a067700: autibsppc 0xfffffe000a0675f8
```
##### `0xfffffe000a069920` → `0xfffffe000a069bb0` (112 → 112 instrs — refs: '_iovmFree', 'IODARTMapper', '(%s) %s::%s: free request at 0x%08x has different number of ')
```diff
  0xfffffe000a0699f8: add sp, sp, #0xa0
- 0xfffffe000a0699fc: autibsppc 0xfffffe000a069924
+ 0xfffffe000a069c8c: autibsppc 0xfffffe000a069bb4
  0xfffffe000a069ab4: add sp, sp, #0xa0
- 0xfffffe000a069ab8: retabsppc 0xfffffe000a069924
+ 0xfffffe000a069d48: retabsppc 0xfffffe000a069bb4
```
##### `0xfffffe000a06fe44` → `0xfffffe000a0700d4` (388 → 388 instrs — refs: 'retrieveVMLimits', 'externalMethod', 'IODARTMapperClient')
```diff
  0xfffffe000a070260: add sp, sp, #0xa0
- 0xfffffe000a070264: autibsppc 0xfffffe000a06fe48
+ 0xfffffe000a0704f4: autibsppc 0xfffffe000a0700d8
  0xfffffe000a0702ac: add sp, sp, #0xa0
- 0xfffffe000a0702b0: retabsppc 0xfffffe000a06fe48
+ 0xfffffe000a070540: retabsppc 0xfffffe000a0700d8
```
##### `0xfffffe000a05e7d0` → `0xfffffe000a05ea60` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a05e814: ldp x29, x30, [sp], #0x10
- 0xfffffe000a05e818: retabsppc 0xfffffe000a05e7d4
+ 0xfffffe000a05eaa8: retabsppc 0xfffffe000a05ea64
```
##### `0xfffffe000a05e824` → `0xfffffe000a05eab4` (17 → 17 instrs — refs: 'dead-mappings')
```diff
  0xfffffe000a05e860: ldp x29, x30, [sp], #0x10
- 0xfffffe000a05e864: retabsppc 0xfffffe000a05e828
+ 0xfffffe000a05eaf4: retabsppc 0xfffffe000a05eab8
```
##### `0xfffffe000a05e880` → `0xfffffe000a05eb10` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a05e8c4: ldp x29, x30, [sp], #0x10
- 0xfffffe000a05e8c8: retabsppc 0xfffffe000a05e884
+ 0xfffffe000a05eb58: retabsppc 0xfffffe000a05eb14
```
##### `0xfffffe000a05e904` → `0xfffffe000a05eb94` (367 → 367 instrs — refs: 'dart-options', 'smmu-options', 'manual-availability')
```diff
  0xfffffe000a05ee14: add sp, sp, #0x60
- 0xfffffe000a05ee18: retabsppc 0xfffffe000a05e908
+ 0xfffffe000a05f0a8: retabsppc 0xfffffe000a05eb98
```
##### `0xfffffe000a05eec0` → `0xfffffe000a05f150` (31 → 31 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a05ef04: add sp, sp, #0x30
- 0xfffffe000a05ef08: retabsppc 0xfffffe000a05eec4
+ 0xfffffe000a05f198: retabsppc 0xfffffe000a05f154
```
##### `0xfffffe000a05ef3c` → `0xfffffe000a05f1cc` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a05f068: add sp, sp, #0x50
- 0xfffffe000a05f06c: autibsppc 0xfffffe000a05ef40
+ 0xfffffe000a05f2fc: autibsppc 0xfffffe000a05f1d0
```
##### `0xfffffe000a05f0a0` → `0xfffffe000a05f330` (45 → 45 instrs)
```diff
  0xfffffe000a05f14c: ldp x22, x21, [sp], #0x30
- 0xfffffe000a05f150: retabsppc 0xfffffe000a05f0a4
+ 0xfffffe000a05f3e0: retabsppc 0xfffffe000a05f334
```
##### `0xfffffe000a05f154` → `0xfffffe000a05f3e4` (13 → 13 instrs)
```diff
  0xfffffe000a05f180: ldp x20, x19, [sp], #0x20
- 0xfffffe000a05f184: retabsppc 0xfffffe000a05f158
+ 0xfffffe000a05f414: retabsppc 0xfffffe000a05f3e8
```
##### `0xfffffe000a05f1a4` → `0xfffffe000a05f434` (39 → 39 instrs)
```diff
  0xfffffe000a05f234: ldp x22, x21, [sp], #0x30
- 0xfffffe000a05f238: autibsppc 0xfffffe000a05f1a4
+ 0xfffffe000a05f4c8: autibsppc 0xfffffe000a05f434
```
##### `0xfffffe000a05f240` → `0xfffffe000a05f4d0` (60 → 60 instrs)
```diff
  0xfffffe000a05f328: ldp x22, x21, [sp], #0x30
- 0xfffffe000a05f32c: retabsppc 0xfffffe000a05f244
+ 0xfffffe000a05f5bc: retabsppc 0xfffffe000a05f4d4
```
##### `0xfffffe000a05f330` → `0xfffffe000a05f5c0` (39 → 39 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a05f3a0: add sp, sp, #0x40
- 0xfffffe000a05f3a4: retabsppc 0xfffffe000a05f334
+ 0xfffffe000a05f634: retabsppc 0xfffffe000a05f5c4
```
##### `0xfffffe000a05f3fc` → `0xfffffe000a05f68c` (209 → 209 instrs — refs: 'pt-region-%d', '/IODART.cpp', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a05f6a4: add sp, sp, #0x110
- 0xfffffe000a05f6a8: retabsppc 0xfffffe000a05f400
+ 0xfffffe000a05f938: retabsppc 0xfffffe000a05f690
```
##### `0xfffffe000a05f740` → `0xfffffe000a05f9d0` (83 → 83 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a05f854: add sp, sp, #0x30
- 0xfffffe000a05f858: retabsppc 0xfffffe000a05f744
+ 0xfffffe000a05fae8: retabsppc 0xfffffe000a05f9d4
```
##### `0xfffffe000a05f88c` → `0xfffffe000a05fb1c` (77 → 77 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a05f964: add sp, sp, #0x70
- 0xfffffe000a05f968: retabsppc 0xfffffe000a05f890
+ 0xfffffe000a05fbf8: retabsppc 0xfffffe000a05fb20
```
##### `0xfffffe000a05f9c0` → `0xfffffe000a05fc50` (109 → 109 instrs — refs: '%s(%d): L%u(%d) page table @ %p:\n', '  %016llx', '%s L%u(%d): %04X:')
```diff
  0xfffffe000a05fa88: add sp, sp, #0x1a0
- 0xfffffe000a05fa8c: retabsppc 0xfffffe000a05f9c4
+ 0xfffffe000a05fd1c: retabsppc 0xfffffe000a05fc54
```
##### `0xfffffe000a05fb74` → `0xfffffe000a05fe04` (50 → 50 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a05fbec: add sp, sp, #0x30
- 0xfffffe000a05fbf0: retabsppc 0xfffffe000a05fb78
+ 0xfffffe000a05fe80: retabsppc 0xfffffe000a05fe08
```
##### `0xfffffe000a05fc3c` → `0xfffffe000a05fecc` (648 → 648 instrs — refs: 'real-time', 'l%u-tt-%u', '/IODART.cpp')
```diff
  0xfffffe000a060590: add sp, sp, #0x130
- 0xfffffe000a060594: retabsppc 0xfffffe000a05fc40
+ 0xfffffe000a060824: retabsppc 0xfffffe000a05fed0
```
##### `0xfffffe000a0606a8` → `0xfffffe000a060938` (57 → 57 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a06073c: add sp, sp, #0x30
- 0xfffffe000a060740: retabsppc 0xfffffe000a0606ac
+ 0xfffffe000a0609d0: retabsppc 0xfffffe000a06093c
```
##### `0xfffffe000a0607d8` → `0xfffffe000a060a68` (43 → 43 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a060858: add sp, sp, #0x40
- 0xfffffe000a06085c: retabsppc 0xfffffe000a0607dc
+ 0xfffffe000a060aec: retabsppc 0xfffffe000a060a6c
```
##### `0xfffffe000a0608a8` → `0xfffffe000a060b38` (42 → 42 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a060918: add sp, sp, #0x40
- 0xfffffe000a06091c: autibsppc 0xfffffe000a0608ac
+ 0xfffffe000a060bac: autibsppc 0xfffffe000a060b3c
```
##### `0xfffffe000a060db0` → `0xfffffe000a061040` (40 → 40 instrs)
```diff
  0xfffffe000a060e48: ldp x24, x23, [sp], #0x40
- 0xfffffe000a060e4c: retabsppc 0xfffffe000a060db4
+ 0xfffffe000a0610dc: retabsppc 0xfffffe000a061044
```
##### `0xfffffe000a060e68` → `0xfffffe000a0610f8` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a060fa0: add sp, sp, #0x70
- 0xfffffe000a060fa4: retabsppc 0xfffffe000a060e6c
+ 0xfffffe000a061234: retabsppc 0xfffffe000a0610fc
```
##### `0xfffffe000a060fcc` → `0xfffffe000a06125c` (171 → 171 instrs — refs: '_errorHandlerUnregister', 'IODART', '(%s) %s::%s: client_function=%p,%p clientObject=%p,%p client')
```diff
  0xfffffe000a06123c: add sp, sp, #0xd0
- 0xfffffe000a061240: retabsppc 0xfffffe000a060fd0
+ 0xfffffe000a0614d0: retabsppc 0xfffffe000a061260
```
##### `0xfffffe000a0612b4` → `0xfffffe000a061544` (13 → 13 instrs)
```diff
  0xfffffe000a0612e0: add sp, sp, #0x20
- 0xfffffe000a0612e4: retabsppc 0xfffffe000a0612b8
+ 0xfffffe000a061574: retabsppc 0xfffffe000a061548
```
##### `0xfffffe000a0612e8` → `0xfffffe000a061578` (19 → 19 instrs)
```diff
  0xfffffe000a06132c: ldp x20, x19, [sp], #0x20
- 0xfffffe000a061330: retabsppc 0xfffffe000a0612ec
+ 0xfffffe000a0615c0: retabsppc 0xfffffe000a06157c
```
##### `0xfffffe000a0613bc` → `0xfffffe000a06164c` (19 → 19 instrs — refs: 'IODARTMapperNub')
```diff
  0xfffffe000a061400: ldp x29, x30, [sp], #0x10
- 0xfffffe000a061404: retabsppc 0xfffffe000a0613c0
+ 0xfffffe000a061694: retabsppc 0xfffffe000a061650
```
##### `0xfffffe000a061410` → `0xfffffe000a0616a0` (14 → 14 instrs)
```diff
  0xfffffe000a061440: ldp x29, x30, [sp], #0x10
- 0xfffffe000a061444: retabsppc 0xfffffe000a061414
+ 0xfffffe000a0616d4: retabsppc 0xfffffe000a0616a4
```
##### `0xfffffe000a061448` → `0xfffffe000a0616d8` (14 → 14 instrs)
```diff
  0xfffffe000a061478: ldp x29, x30, [sp], #0x10
- 0xfffffe000a06147c: retabsppc 0xfffffe000a06144c
+ 0xfffffe000a06170c: retabsppc 0xfffffe000a0616dc
```
##### `0xfffffe000a061490` → `0xfffffe000a061720` (15 → 15 instrs)
```diff
  0xfffffe000a0614c0: ldp x20, x19, [sp], #0x20
- 0xfffffe000a0614c4: autibsppc 0xfffffe000a061494
+ 0xfffffe000a061754: autibsppc 0xfffffe000a061724
```
##### `0xfffffe000a0614f4` → `0xfffffe000a061784` (19 → 19 instrs — refs: 'IODARTMapperNub')
```diff
  0xfffffe000a061538: ldp x29, x30, [sp], #0x10
- 0xfffffe000a06153c: retabsppc 0xfffffe000a0614f8
+ 0xfffffe000a0617cc: retabsppc 0xfffffe000a061788
```
##### `0xfffffe000a061540` → `0xfffffe000a0617d0` (27 → 27 instrs)
```diff
  0xfffffe000a0615a4: ldp x20, x19, [sp], #0x20
- 0xfffffe000a0615a8: retabsppc 0xfffffe000a061544
+ 0xfffffe000a061838: retabsppc 0xfffffe000a0617d4
```
</details>
