# DART High-Level Diff: 27.3 beta 3 (24C5058a) → 27.3 RC (24C65)

## Kext Overview

| Kext | Status | Functions (Old → New) | Changed / Added / Removed | Strings (+/-) |
| :--- | :--- | :---: | :---: | :---: |
| `com.apple.driver.AppleGen3DART` | `changed` | `187 → 187` | `93 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.AudioSharedDARTMapperProxy` | `changed` | `157 → 157` | `58 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.IODARTFamily` | `changed` | `398 → 398` | `214 / +0 / -0` | `+0 / -0` |

## `com.apple.driver.AppleGen3DART` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe000747ea10` → `0xfffffe000747a4f0`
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
| `0xfffffe0008d18f20` | `0xfffffe0008d133a0` | `69 → 69` | `2` | — |
| `0xfffffe0008d1b094` | `0xfffffe0008d15514` | `99 → 99` | `2` | `_interruptAction`, `AppleGen3DART`, `(%s) %s::%s: DART interrupt while dirty shutdown is in progress\…`, `(%s) %s::%s: Spurious DART/SMMU interrupt: interrupt index %d\n` |
| `0xfffffe0008d1b938` | `0xfffffe0008d15db8` | `415 → 415` | `2` | `SMMU`, `DART`, ` after shutdown`, `_fatalException`, +28 more |
| `0xfffffe0008d1d1fc` | `0xfffffe0008d1767c` | `28 → 28` | `2` | — |
| `0xfffffe0008d209ac` | `0xfffffe0008d1ae2c` | `698 → 698` | `2` | `AppleHxDARTSPTM.cpp`, `"dart (%s): remapping allowed only for read-only mapping, iova %…`, `"dart (%s): map_idx oob %zu" @%s:%d`, `"dart (%s): pa %#llx len %#lx wraps around" @%s:%d`, +8 more |
| `0xfffffe0008d15830` | `0xfffffe0008d0fcb0` | `19 → 19` | `1` | `AppleGen3DART` |
| `0xfffffe0008d15884` | `0xfffffe0008d0fd04` | `14 → 14` | `1` | — |
| `0xfffffe0008d158bc` | `0xfffffe0008d0fd3c` | `14 → 14` | `1` | — |
| `0xfffffe0008d15904` | `0xfffffe0008d0fd84` | `15 → 15` | `1` | — |
| `0xfffffe0008d15968` | `0xfffffe0008d0fde8` | `19 → 19` | `1` | `AppleGen3DART` |
| `0xfffffe0008d159b4` | `0xfffffe0008d0fe34` | `27 → 27` | `1` | — |
| `0xfffffe0008d15a34` | `0xfffffe0008d0feb4` | `23 → 23` | `1` | — |
| `0xfffffe0008d15a90` | `0xfffffe0008d0ff10` | `23 → 23` | `1` | — |
| `0xfffffe0008d15aec` | `0xfffffe0008d0ff6c` | `539 → 539` | `1` | `start`, `AppleGen3DART`, `(%s) %s::%s: Full state capture log option ignored -- requires l…`, `dart-id`, +10 more |
| `0xfffffe0008d16358` | `0xfffffe0008d107d8` | `763 → 763` | `1` | `sids`, `bypass`, `bypass-address`, `pio-granularity`, +46 more |
| `0xfffffe0008d16f44` | `0xfffffe0008d113c4` | `1295 → 1295` | `1` | `protection-granularity`, `vm-size`, `vm-base`, `vm-alignment`, +20 more |
| `0xfffffe0008d18380` | `0xfffffe0008d12800` | `74 → 74` | `1` | `_dartSetupInstance`, ` %s completed for %s instance %d`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d184a8` | `0xfffffe0008d12928` | `42 → 42` | `1` | `_smmuSetup`, ` %s completed for %s`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d18550` | `0xfffffe0008d129d0` | `96 → 96` | `1` | `_smmuSetupInstance`, ` %s completed for %s instance %d`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d186d0` | `0xfffffe0008d12b50` | `501 → 501` | `1` | `dual-vc-llt-workaround-%d`, `filter-data-instance-%d`, `dapf-instance-%d`, `allow-dram-apf-slices-%d`, +8 more |
| `0xfffffe0008d18eb8` | `0xfffffe0008d13338` | `26 → 26` | `1` | — |
| `0xfffffe0008d19034` | `0xfffffe0008d134b4` | `65 → 65` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d19138` | `0xfffffe0008d135b8` | `29 → 29` | `1` | — |
| `0xfffffe0008d191ac` | `0xfffffe0008d1362c` | `50 → 50` | `1` | — |
| `0xfffffe0008d19274` | `0xfffffe0008d136f4` | `80 → 80` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d196b4` | `0xfffffe0008d13b34` | `64 → 64` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d197b4` | `0xfffffe0008d13c34` | `140 → 140` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d199e4` | `0xfffffe0008d13e64` | `85 → 85` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d19b38` | `0xfffffe0008d13fb8` | `65 → 65` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0008d19c3c` | `0xfffffe0008d140bc` | `113 → 113` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleGen3DART.cpp`, `"%s: failed to create dynamic SID %u for mapper %p: 0x%x" @%s:%d` |
| `0xfffffe0008d19e00` | `0xfffffe0008d14280` | `142 → 142` | `1` | `AppleGen3DART.cpp`, `"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffe0008d1a054` | `0xfffffe0008d144d4` | `35 → 35` | `1` | — |
| `0xfffffe0008d1a0e0` | `0xfffffe0008d14560` | `23 → 23` | `1` | — |
| `0xfffffe0008d1a13c` | `0xfffffe0008d145bc` | `123 → 123` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d1a328` | `0xfffffe0008d147a8` | `43 → 43` | `1` | — |
| `0xfffffe0008d1a3d4` | `0xfffffe0008d14854` | `26 → 26` | `1` | — |
| `0xfffffe0008d1a43c` | `0xfffffe0008d148bc` | `143 → 143` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0008d1a6d8` | `0xfffffe0008d14b58` | `176 → 176` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0008d1a998` | `0xfffffe0008d14e18` | `190 → 190` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleGen3DART.cpp`, `(%s) %s:%u: VERIFY failed`, +2 more |
| `0xfffffe0008d1ac90` | `0xfffffe0008d15110` | `109 → 109` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0008d1ae44` | `0xfffffe0008d152c4` | `65 → 65` | `1` | — |
| `0xfffffe0008d1af68` | `0xfffffe0008d153e8` | `75 → 75` | `1` | `%s-%d`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d1b228` | `0xfffffe0008d156a8` | `62 → 62` | `1` | — |
| `0xfffffe0008d1b320` | `0xfffffe0008d157a0` | `114 → 114` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleGen3DART.cpp`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0008d1b4e8` | `0xfffffe0008d15968` | `215 → 215` | `1` | `AppleGen3DART.cpp`, `"%s (%p): Segment table changed: md %p page %#x segmentRefs[%#ll…`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffe0008d1b84c` | `0xfffffe0008d15ccc` | `59 → 59` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d1bfb4` | `0xfffffe0008d16434` | `255 → 255` | `1` | `read`, `write`, ` after shutdown`, ` when unavailable`, +11 more |
| `0xfffffe0008d1c3f0` | `0xfffffe0008d16870` | `304 → 304` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d1c8b0` | `0xfffffe0008d16d30` | `231 → 231` | `1` | — |
| `0xfffffe0008d1cc4c` | `0xfffffe0008d170cc` | `55 → 55` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d1cd28` | `0xfffffe0008d171a8` | `55 → 55` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d1ce04` | `0xfffffe0008d17284` | `175 → 175` | `1` | `_handleInterrupt`, `AppleGen3DART`, `(%s) %s::%s: DART interrupt while disabled by the client\n` |
| `0xfffffe0008d1d0cc` | `0xfffffe0008d1754c` | `29 → 29` | `1` | — |
| `0xfffffe0008d1d140` | `0xfffffe0008d175c0` | `47 → 47` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d1d26c` | `0xfffffe0008d176ec` | `97 → 97` | `1` | — |
| `0xfffffe0008d1d400` | `0xfffffe0008d17880` | `123 → 123` | `1` | — |
| `0xfffffe0008d1d5ec` | `0xfffffe0008d17a6c` | `86 → 86` | `1` | — |
| `0xfffffe0008d1d744` | `0xfffffe0008d17bc4` | `644 → 644` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d1e15c` | `0xfffffe0008d185dc` | `170 → 170` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleGen3DART.cpp` |
| `0xfffffe0008d1e404` | `0xfffffe0008d18884` | `44 → 44` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| … | … | … | … | _33 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 93)</i></summary>

##### `0xfffffe0008d18f20` → `0xfffffe0008d133a0` (69 → 69 instrs)
```diff
  0xfffffe0008d18f6c: ldp x22, x21, [sp], #0x30
- 0xfffffe0008d18f70: autibsppc 0xfffffe0008d18f24
+ 0xfffffe0008d133f0: autibsppc 0xfffffe0008d133a4
  0xfffffe0008d19024: ldp x22, x21, [sp], #0x30
- 0xfffffe0008d19028: retabsppc 0xfffffe0008d18f24
+ 0xfffffe0008d134a8: retabsppc 0xfffffe0008d133a4
```
##### `0xfffffe0008d1b094` → `0xfffffe0008d15514` (99 → 99 instrs — refs: '_interruptAction', 'AppleGen3DART', '(%s) %s::%s: DART interrupt while dirty shutdown is in progr')
```diff
  0xfffffe0008d1b1bc: add sp, sp, #0x50
- 0xfffffe0008d1b1c0: retabsppc 0xfffffe0008d1b098
+ 0xfffffe0008d15640: retabsppc 0xfffffe0008d15518
  0xfffffe0008d1b208: add sp, sp, #0x50
- 0xfffffe0008d1b20c: autibsppc 0xfffffe0008d1b098
+ 0xfffffe0008d1568c: autibsppc 0xfffffe0008d15518
```
##### `0xfffffe0008d1b938` → `0xfffffe0008d15db8` (415 → 415 instrs — refs: 'SMMU', 'DART', ' after shutdown')
```diff
  0xfffffe0008d1bc64: add sp, sp, #0xc0
- 0xfffffe0008d1bc68: retabsppc 0xfffffe0008d1b93c
+ 0xfffffe0008d160e8: retabsppc 0xfffffe0008d15dbc
  0xfffffe0008d1bc9c: ldrsw x16, [x17, x16, lsl #2]
- 0xfffffe0008d1bca0: adr x17, 0xfffffe0008d1bca0
+ 0xfffffe0008d16120: adr x17, 0xfffffe0008d16120
```
##### `0xfffffe0008d1d1fc` → `0xfffffe0008d1767c` (28 → 28 instrs)
```diff
  0xfffffe0008d1d254: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d1d258: autibsppc 0xfffffe0008d1d200
+ 0xfffffe0008d176d8: autibsppc 0xfffffe0008d17680
  0xfffffe0008d1d264: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d1d268: retabsppc 0xfffffe0008d1d200
+ 0xfffffe0008d176e8: retabsppc 0xfffffe0008d17680
```
##### `0xfffffe0008d209ac` → `0xfffffe0008d1ae2c` (698 → 698 instrs — refs: 'AppleHxDARTSPTM.cpp', '"dart (%s): remapping allowed only for read-only mapping, io', '"dart (%s): map_idx oob %zu" @%s:%d')
```diff
  0xfffffe0008d20a08: add sp, sp, #0x140
- 0xfffffe0008d20a0c: autibsppc 0xfffffe0008d209b0
+ 0xfffffe0008d1ae8c: autibsppc 0xfffffe0008d1ae30
  0xfffffe0008d20ad8: add sp, sp, #0x140
- 0xfffffe0008d20adc: retabsppc 0xfffffe0008d209b0
+ 0xfffffe0008d1af5c: retabsppc 0xfffffe0008d1ae30
```
##### `0xfffffe0008d15830` → `0xfffffe0008d0fcb0` (19 → 19 instrs — refs: 'AppleGen3DART')
```diff
  0xfffffe0008d15874: ldp x29, x30, [sp], #0x10
- 0xfffffe0008d15878: retabsppc 0xfffffe0008d15834
+ 0xfffffe0008d0fcf8: retabsppc 0xfffffe0008d0fcb4
```
##### `0xfffffe0008d15884` → `0xfffffe0008d0fd04` (14 → 14 instrs)
```diff
  0xfffffe0008d158b4: ldp x29, x30, [sp], #0x10
- 0xfffffe0008d158b8: retabsppc 0xfffffe0008d15888
+ 0xfffffe0008d0fd38: retabsppc 0xfffffe0008d0fd08
```
##### `0xfffffe0008d158bc` → `0xfffffe0008d0fd3c` (14 → 14 instrs)
```diff
  0xfffffe0008d158ec: ldp x29, x30, [sp], #0x10
- 0xfffffe0008d158f0: retabsppc 0xfffffe0008d158c0
+ 0xfffffe0008d0fd70: retabsppc 0xfffffe0008d0fd40
```
##### `0xfffffe0008d15904` → `0xfffffe0008d0fd84` (15 → 15 instrs)
```diff
  0xfffffe0008d15934: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d15938: autibsppc 0xfffffe0008d15908
+ 0xfffffe0008d0fdb8: autibsppc 0xfffffe0008d0fd88
```
##### `0xfffffe0008d15968` → `0xfffffe0008d0fde8` (19 → 19 instrs — refs: 'AppleGen3DART')
```diff
  0xfffffe0008d159ac: ldp x29, x30, [sp], #0x10
- 0xfffffe0008d159b0: retabsppc 0xfffffe0008d1596c
+ 0xfffffe0008d0fe30: retabsppc 0xfffffe0008d0fdec
```
##### `0xfffffe0008d159b4` → `0xfffffe0008d0fe34` (27 → 27 instrs)
```diff
  0xfffffe0008d15a18: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d15a1c: retabsppc 0xfffffe0008d159b8
+ 0xfffffe0008d0fe9c: retabsppc 0xfffffe0008d0fe38
```
##### `0xfffffe0008d15a34` → `0xfffffe0008d0feb4` (23 → 23 instrs)
```diff
  0xfffffe0008d15a88: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d15a8c: retabsppc 0xfffffe0008d15a38
+ 0xfffffe0008d0ff0c: retabsppc 0xfffffe0008d0feb8
```
##### `0xfffffe0008d15a90` → `0xfffffe0008d0ff10` (23 → 23 instrs)
```diff
  0xfffffe0008d15ae4: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d15ae8: retabsppc 0xfffffe0008d15a94
+ 0xfffffe0008d0ff68: retabsppc 0xfffffe0008d0ff14
```
##### `0xfffffe0008d15aec` → `0xfffffe0008d0ff6c` (539 → 539 instrs — refs: 'start', 'AppleGen3DART', '(%s) %s::%s: Full state capture log option ignored -- requir')
```diff
  0xfffffe0008d1628c: ldp x28, x27, [sp], #0x60
- 0xfffffe0008d16290: retabsppc 0xfffffe0008d15af0
+ 0xfffffe0008d10710: retabsppc 0xfffffe0008d0ff70
```
##### `0xfffffe0008d16358` → `0xfffffe0008d107d8` (763 → 763 instrs — refs: 'sids', 'bypass', 'bypass-address')
```diff
  0xfffffe0008d16e6c: add sp, sp, #0x70
- 0xfffffe0008d16e70: retabsppc 0xfffffe0008d1635c
+ 0xfffffe0008d112f0: retabsppc 0xfffffe0008d107dc
```
##### `0xfffffe0008d16f44` → `0xfffffe0008d113c4` (1295 → 1295 instrs — refs: 'protection-granularity', 'vm-size', 'vm-base')
```diff
  0xfffffe0008d18048: add sp, sp, #0x190
- 0xfffffe0008d1804c: retabsppc 0xfffffe0008d16f48
+ 0xfffffe0008d124cc: retabsppc 0xfffffe0008d113c8
```
##### `0xfffffe0008d18380` → `0xfffffe0008d12800` (74 → 74 instrs — refs: '_dartSetupInstance', ' %s completed for %s instance %d', '/AppleGen3DART.cpp')
```diff
  0xfffffe0008d18470: add sp, sp, #0x50
- 0xfffffe0008d18474: retabsppc 0xfffffe0008d18384
+ 0xfffffe0008d128f4: retabsppc 0xfffffe0008d12804
```
##### `0xfffffe0008d184a8` → `0xfffffe0008d12928` (42 → 42 instrs — refs: '_smmuSetup', ' %s completed for %s', '/AppleGen3DART.cpp')
```diff
  0xfffffe0008d18524: add sp, sp, #0x30
- 0xfffffe0008d18528: retabsppc 0xfffffe0008d184ac
+ 0xfffffe0008d129a8: retabsppc 0xfffffe0008d1292c
```
##### `0xfffffe0008d18550` → `0xfffffe0008d129d0` (96 → 96 instrs — refs: '_smmuSetupInstance', ' %s completed for %s instance %d', '/AppleGen3DART.cpp')
```diff
  0xfffffe0008d1868c: add sp, sp, #0x60
- 0xfffffe0008d18690: retabsppc 0xfffffe0008d18554
+ 0xfffffe0008d12b10: retabsppc 0xfffffe0008d129d4
```
##### `0xfffffe0008d186d0` → `0xfffffe0008d12b50` (501 → 501 instrs — refs: 'dual-vc-llt-workaround-%d', 'filter-data-instance-%d', 'dapf-instance-%d')
```diff
  0xfffffe0008d18d6c: ldp x28, x27, [sp], #0x60
- 0xfffffe0008d18d70: retabsppc 0xfffffe0008d186d4
+ 0xfffffe0008d131f0: retabsppc 0xfffffe0008d12b54
```
##### `0xfffffe0008d18eb8` → `0xfffffe0008d13338` (26 → 26 instrs)
```diff
  0xfffffe0008d18f14: ldp x22, x21, [sp], #0x30
- 0xfffffe0008d18f18: autibsppc 0xfffffe0008d18eb8
+ 0xfffffe0008d13398: autibsppc 0xfffffe0008d13338
```
##### `0xfffffe0008d19034` → `0xfffffe0008d134b4` (65 → 65 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008d19100: add sp, sp, #0x50
- 0xfffffe0008d19104: retabsppc 0xfffffe0008d19038
+ 0xfffffe0008d13584: retabsppc 0xfffffe0008d134b8
```
##### `0xfffffe0008d19138` → `0xfffffe0008d135b8` (29 → 29 instrs)
```diff
  0xfffffe0008d191a4: ldp x22, x21, [sp], #0x30
- 0xfffffe0008d191a8: retabsppc 0xfffffe0008d1913c
+ 0xfffffe0008d13628: retabsppc 0xfffffe0008d135bc
```
##### `0xfffffe0008d191ac` → `0xfffffe0008d1362c` (50 → 50 instrs)
```diff
  0xfffffe0008d1926c: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d19270: retabsppc 0xfffffe0008d191b0
+ 0xfffffe0008d136f0: retabsppc 0xfffffe0008d13630
```
##### `0xfffffe0008d19274` → `0xfffffe0008d136f4` (80 → 80 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008d19388: add sp, sp, #0x50
- 0xfffffe0008d1938c: retabsppc 0xfffffe0008d19278
+ 0xfffffe0008d1380c: retabsppc 0xfffffe0008d136f8
```
##### `0xfffffe0008d196b4` → `0xfffffe0008d13b34` (64 → 64 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008d19770: add sp, sp, #0x60
- 0xfffffe0008d19774: retabsppc 0xfffffe0008d196b8
+ 0xfffffe0008d13bf4: retabsppc 0xfffffe0008d13b38
```
##### `0xfffffe0008d197b4` → `0xfffffe0008d13c34` (140 → 140 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008d199ac: add sp, sp, #0x60
- 0xfffffe0008d199b0: retabsppc 0xfffffe0008d197b8
+ 0xfffffe0008d13e30: retabsppc 0xfffffe0008d13c38
```
##### `0xfffffe0008d199e4` → `0xfffffe0008d13e64` (85 → 85 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008d19b0c: add sp, sp, #0x60
- 0xfffffe0008d19b10: retabsppc 0xfffffe0008d199e8
+ 0xfffffe0008d13f90: retabsppc 0xfffffe0008d13e68
```
##### `0xfffffe0008d19b38` → `0xfffffe0008d13fb8` (65 → 65 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0008d19be0: add sp, sp, #0x50
- 0xfffffe0008d19be4: retabsppc 0xfffffe0008d19b3c
+ 0xfffffe0008d14064: retabsppc 0xfffffe0008d13fbc
```
##### `0xfffffe0008d19c3c` → `0xfffffe0008d140bc` (113 → 113 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleGen3DART.cpp')
```diff
  0xfffffe0008d19d88: add sp, sp, #0x60
- 0xfffffe0008d19d8c: retabsppc 0xfffffe0008d19c40
+ 0xfffffe0008d1420c: retabsppc 0xfffffe0008d140c0
```
##### `0xfffffe0008d19e00` → `0xfffffe0008d14280` (142 → 142 instrs — refs: 'AppleGen3DART.cpp', '"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d', '/AppleGen3DART.cpp')
```diff
  0xfffffe0008d19fe4: add sp, sp, #0x70
- 0xfffffe0008d19fe8: retabsppc 0xfffffe0008d19e04
+ 0xfffffe0008d14468: retabsppc 0xfffffe0008d14284
```
##### `0xfffffe0008d1a054` → `0xfffffe0008d144d4` (35 → 35 instrs)
```diff
  0xfffffe0008d1a0d8: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d1a0dc: retabsppc 0xfffffe0008d1a058
+ 0xfffffe0008d1455c: retabsppc 0xfffffe0008d144d8
```
##### `0xfffffe0008d1a0e0` → `0xfffffe0008d14560` (23 → 23 instrs)
```diff
  0xfffffe0008d1a130: ldp x22, x21, [sp], #0x30
- 0xfffffe0008d1a134: autibsppc 0xfffffe0008d1a0e4
+ 0xfffffe0008d145b4: autibsppc 0xfffffe0008d14564
```
##### `0xfffffe0008d1a13c` → `0xfffffe0008d145bc` (123 → 123 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008d1a2fc: add sp, sp, #0x50
- 0xfffffe0008d1a300: retabsppc 0xfffffe0008d1a140
+ 0xfffffe0008d14780: retabsppc 0xfffffe0008d145c0
```
##### `0xfffffe0008d1a328` → `0xfffffe0008d147a8` (43 → 43 instrs)
```diff
  0xfffffe0008d1a3cc: ldp x24, x23, [sp], #0x40
- 0xfffffe0008d1a3d0: retabsppc 0xfffffe0008d1a32c
+ 0xfffffe0008d14850: retabsppc 0xfffffe0008d147ac
```
##### `0xfffffe0008d1a3d4` → `0xfffffe0008d14854` (26 → 26 instrs)
```diff
  0xfffffe0008d1a428: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d1a42c: autibsppc 0xfffffe0008d1a3d8
+ 0xfffffe0008d148ac: autibsppc 0xfffffe0008d14858
```
##### `0xfffffe0008d1a43c` → `0xfffffe0008d148bc` (143 → 143 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0008d1a5f4: add sp, sp, #0x90
- 0xfffffe0008d1a5f8: retabsppc 0xfffffe0008d1a440
+ 0xfffffe0008d14a78: retabsppc 0xfffffe0008d148c0
```
##### `0xfffffe0008d1a6d8` → `0xfffffe0008d14b58` (176 → 176 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0008d1a8f0: add sp, sp, #0xa0
- 0xfffffe0008d1a8f4: retabsppc 0xfffffe0008d1a6dc
+ 0xfffffe0008d14d74: retabsppc 0xfffffe0008d14b5c
```
##### `0xfffffe0008d1a998` → `0xfffffe0008d14e18` (190 → 190 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleGen3DART.cpp')
```diff
  0xfffffe0008d1ab90: add sp, sp, #0xd0
- 0xfffffe0008d1ab94: retabsppc 0xfffffe0008d1a99c
+ 0xfffffe0008d15014: retabsppc 0xfffffe0008d14e1c
```
##### `0xfffffe0008d1ac90` → `0xfffffe0008d15110` (109 → 109 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0008d1adcc: add sp, sp, #0x60
- 0xfffffe0008d1add0: retabsppc 0xfffffe0008d1ac94
+ 0xfffffe0008d15250: retabsppc 0xfffffe0008d15114
```
</details>

## `com.apple.driver.AudioSharedDARTMapperProxy` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe0007db8890` → `0xfffffe0007db33b0`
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
| `0xfffffe000a972a60` | `0xfffffe000a96cfa0` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a972ab4` | `0xfffffe000a96cff4` | `15 → 15` | `1` | — |
| `0xfffffe000a972af0` | `0xfffffe000a96d030` | `15 → 15` | `1` | — |
| `0xfffffe000a972b2c` | `0xfffffe000a96d06c` | `38 → 38` | `1` | — |
| `0xfffffe000a972bc4` | `0xfffffe000a96d104` | `38 → 38` | `1` | — |
| `0xfffffe000a972c5c` | `0xfffffe000a96d19c` | `15 → 15` | `1` | — |
| `0xfffffe000a972cc0` | `0xfffffe000a96d200` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a972d0c` | `0xfffffe000a96d24c` | `28 → 28` | `1` | — |
| `0xfffffe000a972d90` | `0xfffffe000a96d2d0` | `24 → 24` | `1` | — |
| `0xfffffe000a972df0` | `0xfffffe000a96d330` | `24 → 24` | `1` | — |
| `0xfffffe000a972e50` | `0xfffffe000a96d390` | `156 → 156` | `1` | — |
| `0xfffffe000a9730c0` | `0xfffffe000a96d600` | `56 → 56` | `1` | — |
| `0xfffffe000a9731a0` | `0xfffffe000a96d6e0` | `106 → 106` | `1` | — |
| `0xfffffe000a973348` | `0xfffffe000a96d888` | `21 → 21` | `1` | — |
| `0xfffffe000a9733c0` | `0xfffffe000a96d900` | `21 → 21` | `1` | — |
| `0xfffffe000a973414` | `0xfffffe000a96d954` | `18 → 18` | `1` | — |
| `0xfffffe000a97345c` | `0xfffffe000a96d99c` | `15 → 15` | `1` | — |
| `0xfffffe000a9734a0` | `0xfffffe000a96d9e0` | `21 → 21` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a973504` | `0xfffffe000a96da44` | `7 → 7` | `1` | `/Library/Caches/com.apple.xbs/FC30A6DA-7908-478A-BB11-968B807056…`, `/Library/Caches/com.apple.xbs/2EA5A346-17C9-47F9-B75D-F9CBAF3409…` |
| `0xfffffe000a973550` | `0xfffffe000a96da90` | `51 → 51` | `1` | — |
| `0xfffffe000a97361c` | `0xfffffe000a96db5c` | `65 → 65` | `1` | — |
| `0xfffffe000a973b0c` | `0xfffffe000a96e04c` | `230 → 230` | `1` | — |
| `0xfffffe000a974200` | `0xfffffe000a96e740` | `210 → 210` | `1` | — |
| `0xfffffe000a974548` | `0xfffffe000a96ea88` | `210 → 210` | `1` | — |
| `0xfffffe000a974890` | `0xfffffe000a96edd0` | `22 → 22` | `1` | — |
| `0xfffffe000a9748e8` | `0xfffffe000a96ee28` | `29 → 29` | `1` | — |
| `0xfffffe000a974978` | `0xfffffe000a96eeb8` | `11 → 11` | `1` | — |
| `0xfffffe000a9749a4` | `0xfffffe000a96eee4` | `47 → 47` | `1` | — |
| `0xfffffe000a974a60` | `0xfffffe000a96efa0` | `401 → 401` | `1` | — |
| `0xfffffe000a9750a4` | `0xfffffe000a96f5e4` | `174 → 174` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a97535c` | `0xfffffe000a96f89c` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9755ec` | `0xfffffe000a96fb2c` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a975888` | `0xfffffe000a96fdc8` | `139 → 139` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a975ab4` | `0xfffffe000a96fff4` | `152 → 152` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a975e20` | `0xfffffe000a970360` | `144 → 144` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a976060` | `0xfffffe000a9705a0` | `163 → 163` | `1` | — |
| `0xfffffe000a9762f8` | `0xfffffe000a970838` | `95 → 95` | `1` | — |
| `0xfffffe000a976474` | `0xfffffe000a9709b4` | `115 → 115` | `1` | — |
| `0xfffffe000a97664c` | `0xfffffe000a970b8c` | `93 → 93` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9767c0` | `0xfffffe000a970d00` | `102 → 102` | `1` | — |
| `0xfffffe000a976958` | `0xfffffe000a970e98` | `57 → 57` | `1` | — |
| `0xfffffe000a976a3c` | `0xfffffe000a970f7c` | `279 → 279` | `1` | — |
| `0xfffffe000a976e98` | `0xfffffe000a9713d8` | `136 → 136` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9770b8` | `0xfffffe000a9715f8` | `151 → 151` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a977320` | `0xfffffe000a971860` | `133 → 133` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a977534` | `0xfffffe000a971a74` | `150 → 150` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a977798` | `0xfffffe000a971cd8` | `64 → 64` | `1` | — |
| `0xfffffe000a977898` | `0xfffffe000a971dd8` | `89 → 89` | `1` | — |
| `0xfffffe000a9779fc` | `0xfffffe000a971f3c` | `102 → 102` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a977b94` | `0xfffffe000a9720d4` | `101 → 101` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a977e14` | `0xfffffe000a972354` | `26 → 26` | `1` | `started` |
| `0xfffffe000a977e7c` | `0xfffffe000a9723bc` | `24 → 24` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a977edc` | `0xfffffe000a97241c` | `25 → 25` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a977f40` | `0xfffffe000a972480` | `26 → 26` | `1` | `!((mExclaveCommsEndpoint) == nullptr)` |
| `0xfffffe000a977fa8` | `0xfffffe000a9724e8` | `26 → 26` | `1` | `!((mWorkLoop) == nullptr)` |
| `0xfffffe000a978010` | `0xfffffe000a972550` | `26 → 26` | `1` | `!((provider) == nullptr)` |
| `0xfffffe000a978078` | `0xfffffe000a9725b8` | `26 → 26` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a9780e0` | `0xfffffe000a972620` | `26 → 26` | `1` | `ret = ret == 0 ` |

<details>
<summary><i>View normalized instruction diffs (top 40 of 58)</i></summary>

##### `0xfffffe000a972a60` → `0xfffffe000a96cfa0` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a972aa4: ldp x29, x30, [sp], #0x10
- 0xfffffe000a972aa8: retabsppc 0xfffffe000a972a64
+ 0xfffffe000a96cfe8: retabsppc 0xfffffe000a96cfa4
```
##### `0xfffffe000a972ab4` → `0xfffffe000a96cff4` (15 → 15 instrs)
```diff
  0xfffffe000a972ae8: ldp x29, x30, [sp], #0x10
- 0xfffffe000a972aec: retabsppc 0xfffffe000a972ab8
+ 0xfffffe000a96d02c: retabsppc 0xfffffe000a96cff8
```
##### `0xfffffe000a972af0` → `0xfffffe000a96d030` (15 → 15 instrs)
```diff
  0xfffffe000a972b24: ldp x29, x30, [sp], #0x10
- 0xfffffe000a972b28: retabsppc 0xfffffe000a972af4
+ 0xfffffe000a96d068: retabsppc 0xfffffe000a96d034
```
##### `0xfffffe000a972b2c` → `0xfffffe000a96d06c` (38 → 38 instrs)
```diff
  0xfffffe000a972bb8: ldp x20, x19, [sp], #0x20
- 0xfffffe000a972bbc: autibsppc 0xfffffe000a972b30
+ 0xfffffe000a96d0fc: autibsppc 0xfffffe000a96d070
```
##### `0xfffffe000a972bc4` → `0xfffffe000a96d104` (38 → 38 instrs)
```diff
  0xfffffe000a972c50: ldp x20, x19, [sp], #0x20
- 0xfffffe000a972c54: autibsppc 0xfffffe000a972bc8
+ 0xfffffe000a96d194: autibsppc 0xfffffe000a96d108
```
##### `0xfffffe000a972c5c` → `0xfffffe000a96d19c` (15 → 15 instrs)
```diff
  0xfffffe000a972c8c: ldp x20, x19, [sp], #0x20
- 0xfffffe000a972c90: autibsppc 0xfffffe000a972c60
+ 0xfffffe000a96d1d0: autibsppc 0xfffffe000a96d1a0
```
##### `0xfffffe000a972cc0` → `0xfffffe000a96d200` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a972d04: ldp x29, x30, [sp], #0x10
- 0xfffffe000a972d08: retabsppc 0xfffffe000a972cc4
+ 0xfffffe000a96d248: retabsppc 0xfffffe000a96d204
```
##### `0xfffffe000a972d0c` → `0xfffffe000a96d24c` (28 → 28 instrs)
```diff
  0xfffffe000a972d74: ldp x20, x19, [sp], #0x20
- 0xfffffe000a972d78: retabsppc 0xfffffe000a972d10
+ 0xfffffe000a96d2b8: retabsppc 0xfffffe000a96d250
```
##### `0xfffffe000a972d90` → `0xfffffe000a96d2d0` (24 → 24 instrs)
```diff
  0xfffffe000a972de8: ldp x20, x19, [sp], #0x20
- 0xfffffe000a972dec: retabsppc 0xfffffe000a972d94
+ 0xfffffe000a96d32c: retabsppc 0xfffffe000a96d2d4
```
##### `0xfffffe000a972df0` → `0xfffffe000a96d330` (24 → 24 instrs)
```diff
  0xfffffe000a972e48: ldp x20, x19, [sp], #0x20
- 0xfffffe000a972e4c: retabsppc 0xfffffe000a972df4
+ 0xfffffe000a96d38c: retabsppc 0xfffffe000a96d334
```
##### `0xfffffe000a972e50` → `0xfffffe000a96d390` (156 → 156 instrs)
```diff
  0xfffffe000a9730b8: add sp, sp, #0x40
- 0xfffffe000a9730bc: retabsppc 0xfffffe000a972e54
+ 0xfffffe000a96d5fc: retabsppc 0xfffffe000a96d394
```
##### `0xfffffe000a9730c0` → `0xfffffe000a96d600` (56 → 56 instrs)
```diff
  0xfffffe000a973198: add sp, sp, #0xa0
- 0xfffffe000a97319c: retabsppc 0xfffffe000a9730c4
+ 0xfffffe000a96d6dc: retabsppc 0xfffffe000a96d604
```
##### `0xfffffe000a9731a0` → `0xfffffe000a96d6e0` (106 → 106 instrs)
```diff
  0xfffffe000a973318: add sp, sp, #0x70
- 0xfffffe000a97331c: retabsppc 0xfffffe000a9731a4
+ 0xfffffe000a96d85c: retabsppc 0xfffffe000a96d6e4
```
##### `0xfffffe000a973348` → `0xfffffe000a96d888` (21 → 21 instrs)
```diff
  0xfffffe000a973394: add sp, sp, #0x30
- 0xfffffe000a973398: retabsppc 0xfffffe000a97334c
+ 0xfffffe000a96d8d8: retabsppc 0xfffffe000a96d88c
```
##### `0xfffffe000a9733c0` → `0xfffffe000a96d900` (21 → 21 instrs)
```diff
  0xfffffe000a97340c: add sp, sp, #0x30
- 0xfffffe000a973410: retabsppc 0xfffffe000a9733c4
+ 0xfffffe000a96d950: retabsppc 0xfffffe000a96d904
```
##### `0xfffffe000a973414` → `0xfffffe000a96d954` (18 → 18 instrs)
```diff
  0xfffffe000a973450: ldp x20, x19, [sp], #0x20
- 0xfffffe000a973454: autibsppc 0xfffffe000a973418
+ 0xfffffe000a96d994: autibsppc 0xfffffe000a96d958
```
##### `0xfffffe000a97345c` → `0xfffffe000a96d99c` (15 → 15 instrs)
```diff
  0xfffffe000a97348c: ldp x20, x19, [sp], #0x20
- 0xfffffe000a973490: autibsppc 0xfffffe000a973460
+ 0xfffffe000a96d9d0: autibsppc 0xfffffe000a96d9a0
```
##### `0xfffffe000a9734a0` → `0xfffffe000a96d9e0` (21 → 21 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a9734ec: ldp x29, x30, [sp], #0x10
- 0xfffffe000a9734f0: retabsppc 0xfffffe000a9734a4
+ 0xfffffe000a96da30: retabsppc 0xfffffe000a96d9e4
```
##### `0xfffffe000a973504` → `0xfffffe000a96da44` (7 → 7 instrs — refs: '/Library/Caches/com.apple.xbs/FC30A6DA-7908-478A-BB11-968B80', '/Library/Caches/com.apple.xbs/2EA5A346-17C9-47F9-B75D-F9CBAF')
```diff
  0xfffffe000a973508: adrp x8, 0xfffffe0007db8000
- 0xfffffe000a97350c: add x8, x8, #0xf8a
+ 0xfffffe000a96da4c: add x8, x8, #0xaaa
```
##### `0xfffffe000a973550` → `0xfffffe000a96da90` (51 → 51 instrs)
```diff
  0xfffffe000a973610: add sp, sp, #0xf0
- 0xfffffe000a973614: retabsppc 0xfffffe000a973554
+ 0xfffffe000a96db54: retabsppc 0xfffffe000a96da94
```
##### `0xfffffe000a97361c` → `0xfffffe000a96db5c` (65 → 65 instrs)
```diff
  0xfffffe000a973714: add sp, sp, #0x110
- 0xfffffe000a973718: retabsppc 0xfffffe000a973620
+ 0xfffffe000a96dc58: retabsppc 0xfffffe000a96db60
```
##### `0xfffffe000a973b0c` → `0xfffffe000a96e04c` (230 → 230 instrs)
```diff
  0xfffffe000a973e94: add sp, sp, #0x150
- 0xfffffe000a973e98: retabsppc 0xfffffe000a973b10
+ 0xfffffe000a96e3d8: retabsppc 0xfffffe000a96e050
```
##### `0xfffffe000a974200` → `0xfffffe000a96e740` (210 → 210 instrs)
```diff
  0xfffffe000a974538: add sp, sp, #0x130
- 0xfffffe000a97453c: retabsppc 0xfffffe000a974204
+ 0xfffffe000a96ea7c: retabsppc 0xfffffe000a96e744
```
##### `0xfffffe000a974548` → `0xfffffe000a96ea88` (210 → 210 instrs)
```diff
  0xfffffe000a974880: add sp, sp, #0x130
- 0xfffffe000a974884: retabsppc 0xfffffe000a97454c
+ 0xfffffe000a96edc4: retabsppc 0xfffffe000a96ea8c
```
##### `0xfffffe000a974890` → `0xfffffe000a96edd0` (22 → 22 instrs)
```diff
  0xfffffe000a9748e0: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9748e4: retabsppc 0xfffffe000a974894
+ 0xfffffe000a96ee24: retabsppc 0xfffffe000a96edd4
```
##### `0xfffffe000a9748e8` → `0xfffffe000a96ee28` (29 → 29 instrs)
```diff
  0xfffffe000a974954: ldp x22, x21, [sp], #0x30
- 0xfffffe000a974958: retabsppc 0xfffffe000a9748ec
+ 0xfffffe000a96ee98: retabsppc 0xfffffe000a96ee2c
```
##### `0xfffffe000a974978` → `0xfffffe000a96eeb8` (11 → 11 instrs)
```diff
  0xfffffe000a97499c: add sp, sp, #0x20
- 0xfffffe000a9749a0: retabsppc 0xfffffe000a97497c
+ 0xfffffe000a96eee0: retabsppc 0xfffffe000a96eebc
```
##### `0xfffffe000a9749a4` → `0xfffffe000a96eee4` (47 → 47 instrs)
```diff
  0xfffffe000a974a58: add sp, sp, #0x60
- 0xfffffe000a974a5c: retabsppc 0xfffffe000a9749a8
+ 0xfffffe000a96ef9c: retabsppc 0xfffffe000a96eee8
```
##### `0xfffffe000a974a60` → `0xfffffe000a96efa0` (401 → 401 instrs)
```diff
  0xfffffe000a975070: add sp, sp, #0xf0
- 0xfffffe000a975074: retabsppc 0xfffffe000a974a64
+ 0xfffffe000a96f5b4: retabsppc 0xfffffe000a96efa4
```
##### `0xfffffe000a9750a4` → `0xfffffe000a96f5e4` (174 → 174 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a975330: add sp, sp, #0x60
- 0xfffffe000a975334: retabsppc 0xfffffe000a9750a8
+ 0xfffffe000a96f874: retabsppc 0xfffffe000a96f5e8
```
##### `0xfffffe000a97535c` → `0xfffffe000a96f89c` (164 → 164 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a9755c0: add sp, sp, #0x60
- 0xfffffe000a9755c4: retabsppc 0xfffffe000a975360
+ 0xfffffe000a96fb04: retabsppc 0xfffffe000a96f8a0
```
##### `0xfffffe000a9755ec` → `0xfffffe000a96fb2c` (164 → 164 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a975850: add sp, sp, #0x60
- 0xfffffe000a975854: retabsppc 0xfffffe000a9755f0
+ 0xfffffe000a96fd94: retabsppc 0xfffffe000a96fb30
```
##### `0xfffffe000a975888` → `0xfffffe000a96fdc8` (139 → 139 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a975a48: add sp, sp, #0x120
- 0xfffffe000a975a4c: retabsppc 0xfffffe000a97588c
+ 0xfffffe000a96ff8c: retabsppc 0xfffffe000a96fdcc
```
##### `0xfffffe000a975ab4` → `0xfffffe000a96fff4` (152 → 152 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffe000a975cd0: add sp, sp, #0x130
- 0xfffffe000a975cd4: retabsppc 0xfffffe000a975ab8
+ 0xfffffe000a970214: retabsppc 0xfffffe000a96fff8
```
##### `0xfffffe000a975e20` → `0xfffffe000a970360` (144 → 144 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a976024: add sp, sp, #0x120
- 0xfffffe000a976028: retabsppc 0xfffffe000a975e24
+ 0xfffffe000a970568: retabsppc 0xfffffe000a970364
```
##### `0xfffffe000a976060` → `0xfffffe000a9705a0` (163 → 163 instrs)
```diff
  0xfffffe000a9762c8: add sp, sp, #0x140
- 0xfffffe000a9762cc: retabsppc 0xfffffe000a976064
+ 0xfffffe000a97080c: retabsppc 0xfffffe000a9705a4
```
##### `0xfffffe000a9762f8` → `0xfffffe000a970838` (95 → 95 instrs)
```diff
  0xfffffe000a976460: add sp, sp, #0xf0
- 0xfffffe000a976464: retabsppc 0xfffffe000a9762fc
+ 0xfffffe000a9709a4: retabsppc 0xfffffe000a97083c
```
##### `0xfffffe000a976474` → `0xfffffe000a9709b4` (115 → 115 instrs)
```diff
  0xfffffe000a976634: add sp, sp, #0x160
- 0xfffffe000a976638: retabsppc 0xfffffe000a976478
+ 0xfffffe000a970b78: retabsppc 0xfffffe000a9709b8
```
##### `0xfffffe000a97664c` → `0xfffffe000a970b8c` (93 → 93 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a976794: add sp, sp, #0x120
- 0xfffffe000a976798: retabsppc 0xfffffe000a976650
+ 0xfffffe000a970cd8: retabsppc 0xfffffe000a970b90
```
##### `0xfffffe000a9767c0` → `0xfffffe000a970d00` (102 → 102 instrs)
```diff
  0xfffffe000a976944: add sp, sp, #0x110
- 0xfffffe000a976948: retabsppc 0xfffffe000a9767c4
+ 0xfffffe000a970e88: retabsppc 0xfffffe000a970d04
```
</details>

## `com.apple.driver.IODARTFamily` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe00079d3fc0` → `0xfffffe00079cfaa0`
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
| `0xfffffe000a060be0` | `0xfffffe000a05b120` | `280 → 280` | `7` | — |
| `0xfffffe000a06b8f4` | `0xfffffe000a065e34` | `375 → 375` | `4` | `callPlatformFunction`, `IODARTMapper`, `(%s) %s::%s: passed object %p is not IODARTVMAllocator\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a061a80` | `0xfffffe000a05bfc0` | `30 → 30` | `2` | — |
| `0xfffffe000a066ab0` | `0xfffffe000a060ff0` | `95 → 95` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a067064` | `0xfffffe000a0615a4` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0670e8` | `0xfffffe000a061628` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0675f4` | `0xfffffe000a061b34` | `78 → 78` | `2` | `_iomdCacheReclaimStop`, `IODARTMapper`, `(%s) %s::%s: result=%d,_reclaimScheduled=%d\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a069bb0` | `0xfffffe000a0640f0` | `112 → 112` | `2` | `_iovmFree`, `IODARTMapper`, `(%s) %s::%s: free request at 0x%08x has different number of clie…`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a0700d4` | `0xfffffe000a06a614` | `388 → 388` | `2` | `retrieveVMLimits`, `externalMethod`, `IODARTMapperClient`, `(%s) %s::%s: GetAllocations: no structure or descriptor\n` |
| `0xfffffe000a05ea60` | `0xfffffe000a058fa0` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a05eab4` | `0xfffffe000a058ff4` | `17 → 17` | `1` | `dead-mappings` |
| `0xfffffe000a05eb10` | `0xfffffe000a059050` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a05eb94` | `0xfffffe000a0590d4` | `367 → 367` | `1` | `dart-options`, `smmu-options`, `manual-availability`, `relaxed-rw-protections`, +12 more |
| `0xfffffe000a05f150` | `0xfffffe000a059690` | `31 → 31` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a05f1cc` | `0xfffffe000a05970c` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a05f330` | `0xfffffe000a059870` | `45 → 45` | `1` | — |
| `0xfffffe000a05f3e4` | `0xfffffe000a059924` | `13 → 13` | `1` | — |
| `0xfffffe000a05f434` | `0xfffffe000a059974` | `39 → 39` | `1` | — |
| `0xfffffe000a05f4d0` | `0xfffffe000a059a10` | `60 → 60` | `1` | — |
| `0xfffffe000a05f5c0` | `0xfffffe000a059b00` | `39 → 39` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a05f68c` | `0xfffffe000a059bcc` | `209 → 209` | `1` | `pt-region-%d`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a05f9d0` | `0xfffffe000a059f10` | `83 → 83` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a05fb1c` | `0xfffffe000a05a05c` | `77 → 77` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a05fc50` | `0xfffffe000a05a190` | `109 → 109` | `1` | `%s(%d): L%u(%d) page table @ %p:\n`, `  %016llx`, `%s L%u(%d): %04X:`, `%s\n` |
| `0xfffffe000a05fe04` | `0xfffffe000a05a344` | `50 → 50` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a05fecc` | `0xfffffe000a05a40c` | `648 → 648` | `1` | `real-time`, `l%u-tt-%u`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, +3 more |
| `0xfffffe000a060938` | `0xfffffe000a05ae78` | `57 → 57` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a060a68` | `0xfffffe000a05afa8` | `43 → 43` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a060b38` | `0xfffffe000a05b078` | `42 → 42` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a061040` | `0xfffffe000a05b580` | `40 → 40` | `1` | — |
| `0xfffffe000a0610f8` | `0xfffffe000a05b638` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a06125c` | `0xfffffe000a05b79c` | `171 → 171` | `1` | `_errorHandlerUnregister`, `IODART`, `(%s) %s::%s: client_function=%p,%p clientObject=%p,%p clientOpti…`, `/IODART.cpp`, +1 more |
| `0xfffffe000a061544` | `0xfffffe000a05ba84` | `13 → 13` | `1` | — |
| `0xfffffe000a061578` | `0xfffffe000a05bab8` | `19 → 19` | `1` | — |
| `0xfffffe000a06164c` | `0xfffffe000a05bb8c` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a0616a0` | `0xfffffe000a05bbe0` | `14 → 14` | `1` | — |
| `0xfffffe000a0616d8` | `0xfffffe000a05bc18` | `14 → 14` | `1` | — |
| `0xfffffe000a061720` | `0xfffffe000a05bc60` | `15 → 15` | `1` | — |
| `0xfffffe000a061784` | `0xfffffe000a05bcc4` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a0617d0` | `0xfffffe000a05bd10` | `27 → 27` | `1` | — |
| `0xfffffe000a061850` | `0xfffffe000a05bd90` | `23 → 23` | `1` | — |
| `0xfffffe000a0618ac` | `0xfffffe000a05bdec` | `23 → 23` | `1` | — |
| `0xfffffe000a061908` | `0xfffffe000a05be48` | `27 → 27` | `1` | — |
| `0xfffffe000a061974` | `0xfffffe000a05beb4` | `45 → 45` | `1` | — |
| `0xfffffe000a061a28` | `0xfffffe000a05bf68` | `22 → 22` | `1` | — |
| `0xfffffe000a061bc8` | `0xfffffe000a05c108` | `38 → 38` | `1` | `IODART`, `IODARTMapperNub` |
| `0xfffffe000a061c60` | `0xfffffe000a05c1a0` | `12 → 12` | `1` | — |
| `0xfffffe000a061cac` | `0xfffffe000a05c1ec` | `19 → 19` | `1` | `IODARTClient` |
| `0xfffffe000a061d00` | `0xfffffe000a05c240` | `14 → 14` | `1` | — |
| `0xfffffe000a061d38` | `0xfffffe000a05c278` | `14 → 14` | `1` | — |
| `0xfffffe000a061d80` | `0xfffffe000a05c2c0` | `15 → 15` | `1` | — |
| `0xfffffe000a061de4` | `0xfffffe000a05c324` | `19 → 19` | `1` | `IODARTClient` |
| `0xfffffe000a061e30` | `0xfffffe000a05c370` | `27 → 27` | `1` | — |
| `0xfffffe000a061eb0` | `0xfffffe000a05c3f0` | `23 → 23` | `1` | — |
| `0xfffffe000a061f0c` | `0xfffffe000a05c44c` | `23 → 23` | `1` | — |
| `0xfffffe000a061f70` | `0xfffffe000a05c4b0` | `33 → 33` | `1` | — |
| `0xfffffe000a061ff4` | `0xfffffe000a05c534` | `77 → 77` | `1` | `destroyMapper` |
| `0xfffffe000a062128` | `0xfffffe000a05c668` | `32 → 32` | `1` | — |
| `0xfffffe000a0621a8` | `0xfffffe000a05c6e8` | `96 → 96` | `1` | `_mapClientBuffer`, `IODARTClient`, `(%s) %s::%s: descriptor map failed\n`, `/IODARTClient.cpp`, +1 more |
| `0xfffffe000a062328` | `0xfffffe000a05c868` | `62 → 62` | `1` | — |
| … | … | … | … | _154 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 214)</i></summary>

##### `0xfffffe000a060be0` → `0xfffffe000a05b120` (280 → 280 instrs)
```diff
  0xfffffe000a060c8c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a060c90: autibsppc 0xfffffe000a060be4
+ 0xfffffe000a05b1d0: autibsppc 0xfffffe000a05b124
  0xfffffe000a060cd8: ldp x26, x25, [sp], #0x50
- 0xfffffe000a060cdc: autibsppc 0xfffffe000a060be4
+ 0xfffffe000a05b21c: autibsppc 0xfffffe000a05b124
  0xfffffe000a060d10: ldp x26, x25, [sp], #0x50
- 0xfffffe000a060d14: retabsppc 0xfffffe000a060be4
+ 0xfffffe000a05b254: retabsppc 0xfffffe000a05b124
  0xfffffe000a060dfc: ldp x26, x25, [sp], #0x50
- 0xfffffe000a060e00: autibsppc 0xfffffe000a060be4
+ 0xfffffe000a05b340: autibsppc 0xfffffe000a05b124
  0xfffffe000a060ed0: ldp x26, x25, [sp], #0x50
- 0xfffffe000a060ed4: autibsppc 0xfffffe000a060be4
+ 0xfffffe000a05b414: autibsppc 0xfffffe000a05b124
  0xfffffe000a060f78: ldp x26, x25, [sp], #0x50
- 0xfffffe000a060f7c: autibsppc 0xfffffe000a060be4
+ 0xfffffe000a05b4bc: autibsppc 0xfffffe000a05b124
  0xfffffe000a06102c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a061030: autibsppc 0xfffffe000a060be4
+ 0xfffffe000a05b570: autibsppc 0xfffffe000a05b124
```
##### `0xfffffe000a06b8f4` → `0xfffffe000a065e34` (375 → 375 instrs — refs: 'callPlatformFunction', 'IODARTMapper', '(%s) %s::%s: passed object %p is not IODARTVMAllocator\n')
```diff
  0xfffffe000a06bb58: add sp, sp, #0x90
- 0xfffffe000a06bb5c: autibsppc 0xfffffe000a06b8f8
+ 0xfffffe000a06609c: autibsppc 0xfffffe000a065e38
  0xfffffe000a06bbf0: add sp, sp, #0x90
- 0xfffffe000a06bbf4: autibsppc 0xfffffe000a06b8f8
+ 0xfffffe000a066134: autibsppc 0xfffffe000a065e38
  0xfffffe000a06bcfc: add sp, sp, #0x90
- 0xfffffe000a06bd00: retabsppc 0xfffffe000a06b8f8
+ 0xfffffe000a066240: retabsppc 0xfffffe000a065e38
  0xfffffe000a06bd40: add sp, sp, #0x90
- 0xfffffe000a06bd44: autibsppc 0xfffffe000a06b8f8
+ 0xfffffe000a066284: autibsppc 0xfffffe000a065e38
```
##### `0xfffffe000a061a80` → `0xfffffe000a05bfc0` (30 → 30 instrs)
```diff
  0xfffffe000a061ab8: ldp x22, x21, [sp], #0x30
- 0xfffffe000a061abc: retabsppc 0xfffffe000a061a84
+ 0xfffffe000a05bffc: retabsppc 0xfffffe000a05bfc4
  0xfffffe000a061ae4: ldp x22, x21, [sp], #0x30
- 0xfffffe000a061ae8: autibsppc 0xfffffe000a061a84
+ 0xfffffe000a05c028: autibsppc 0xfffffe000a05bfc4
```
##### `0xfffffe000a066ab0` → `0xfffffe000a060ff0` (95 → 95 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a066afc: add sp, sp, #0x40
- 0xfffffe000a066b00: retabsppc 0xfffffe000a066ab4
+ 0xfffffe000a061040: retabsppc 0xfffffe000a060ff4
  0xfffffe000a066bc8: add sp, sp, #0x40
- 0xfffffe000a066bcc: autibsppc 0xfffffe000a066ab4
+ 0xfffffe000a06110c: autibsppc 0xfffffe000a060ff4
```
##### `0xfffffe000a067064` → `0xfffffe000a0615a4` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0670a8: add sp, sp, #0x40
- 0xfffffe000a0670ac: autibsppc 0xfffffe000a067068
+ 0xfffffe000a0615ec: autibsppc 0xfffffe000a0615a8
  0xfffffe000a0670bc: add sp, sp, #0x40
- 0xfffffe000a0670c0: retabsppc 0xfffffe000a067068
+ 0xfffffe000a061600: retabsppc 0xfffffe000a0615a8
```
##### `0xfffffe000a0670e8` → `0xfffffe000a061628` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a06712c: add sp, sp, #0x40
- 0xfffffe000a067130: autibsppc 0xfffffe000a0670ec
+ 0xfffffe000a061670: autibsppc 0xfffffe000a06162c
  0xfffffe000a067140: add sp, sp, #0x40
- 0xfffffe000a067144: retabsppc 0xfffffe000a0670ec
+ 0xfffffe000a061684: retabsppc 0xfffffe000a06162c
```
##### `0xfffffe000a0675f4` → `0xfffffe000a061b34` (78 → 78 instrs — refs: '_iomdCacheReclaimStop', 'IODARTMapper', '(%s) %s::%s: result=%d,_reclaimScheduled=%d\n')
```diff
  0xfffffe000a0676bc: add sp, sp, #0x50
- 0xfffffe000a0676c0: retabsppc 0xfffffe000a0675f8
+ 0xfffffe000a061c00: retabsppc 0xfffffe000a061b38
  0xfffffe000a0676fc: add sp, sp, #0x50
- 0xfffffe000a067700: autibsppc 0xfffffe000a0675f8
+ 0xfffffe000a061c40: autibsppc 0xfffffe000a061b38
```
##### `0xfffffe000a069bb0` → `0xfffffe000a0640f0` (112 → 112 instrs — refs: '_iovmFree', 'IODARTMapper', '(%s) %s::%s: free request at 0x%08x has different number of ')
```diff
  0xfffffe000a069c88: add sp, sp, #0xa0
- 0xfffffe000a069c8c: autibsppc 0xfffffe000a069bb4
+ 0xfffffe000a0641cc: autibsppc 0xfffffe000a0640f4
  0xfffffe000a069d44: add sp, sp, #0xa0
- 0xfffffe000a069d48: retabsppc 0xfffffe000a069bb4
+ 0xfffffe000a064288: retabsppc 0xfffffe000a0640f4
```
##### `0xfffffe000a0700d4` → `0xfffffe000a06a614` (388 → 388 instrs — refs: 'retrieveVMLimits', 'externalMethod', 'IODARTMapperClient')
```diff
  0xfffffe000a0704f0: add sp, sp, #0xa0
- 0xfffffe000a0704f4: autibsppc 0xfffffe000a0700d8
+ 0xfffffe000a06aa34: autibsppc 0xfffffe000a06a618
  0xfffffe000a07053c: add sp, sp, #0xa0
- 0xfffffe000a070540: retabsppc 0xfffffe000a0700d8
+ 0xfffffe000a06aa80: retabsppc 0xfffffe000a06a618
```
##### `0xfffffe000a05ea60` → `0xfffffe000a058fa0` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a05eaa4: ldp x29, x30, [sp], #0x10
- 0xfffffe000a05eaa8: retabsppc 0xfffffe000a05ea64
+ 0xfffffe000a058fe8: retabsppc 0xfffffe000a058fa4
```
##### `0xfffffe000a05eab4` → `0xfffffe000a058ff4` (17 → 17 instrs — refs: 'dead-mappings')
```diff
  0xfffffe000a05eaf0: ldp x29, x30, [sp], #0x10
- 0xfffffe000a05eaf4: retabsppc 0xfffffe000a05eab8
+ 0xfffffe000a059034: retabsppc 0xfffffe000a058ff8
```
##### `0xfffffe000a05eb10` → `0xfffffe000a059050` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a05eb54: ldp x29, x30, [sp], #0x10
- 0xfffffe000a05eb58: retabsppc 0xfffffe000a05eb14
+ 0xfffffe000a059098: retabsppc 0xfffffe000a059054
```
##### `0xfffffe000a05eb94` → `0xfffffe000a0590d4` (367 → 367 instrs — refs: 'dart-options', 'smmu-options', 'manual-availability')
```diff
  0xfffffe000a05f0a4: add sp, sp, #0x60
- 0xfffffe000a05f0a8: retabsppc 0xfffffe000a05eb98
+ 0xfffffe000a0595e8: retabsppc 0xfffffe000a0590d8
```
##### `0xfffffe000a05f150` → `0xfffffe000a059690` (31 → 31 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a05f194: add sp, sp, #0x30
- 0xfffffe000a05f198: retabsppc 0xfffffe000a05f154
+ 0xfffffe000a0596d8: retabsppc 0xfffffe000a059694
```
##### `0xfffffe000a05f1cc` → `0xfffffe000a05970c` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a05f2f8: add sp, sp, #0x50
- 0xfffffe000a05f2fc: autibsppc 0xfffffe000a05f1d0
+ 0xfffffe000a05983c: autibsppc 0xfffffe000a059710
```
##### `0xfffffe000a05f330` → `0xfffffe000a059870` (45 → 45 instrs)
```diff
  0xfffffe000a05f3dc: ldp x22, x21, [sp], #0x30
- 0xfffffe000a05f3e0: retabsppc 0xfffffe000a05f334
+ 0xfffffe000a059920: retabsppc 0xfffffe000a059874
```
##### `0xfffffe000a05f3e4` → `0xfffffe000a059924` (13 → 13 instrs)
```diff
  0xfffffe000a05f410: ldp x20, x19, [sp], #0x20
- 0xfffffe000a05f414: retabsppc 0xfffffe000a05f3e8
+ 0xfffffe000a059954: retabsppc 0xfffffe000a059928
```
##### `0xfffffe000a05f434` → `0xfffffe000a059974` (39 → 39 instrs)
```diff
  0xfffffe000a05f4c4: ldp x22, x21, [sp], #0x30
- 0xfffffe000a05f4c8: autibsppc 0xfffffe000a05f434
+ 0xfffffe000a059a08: autibsppc 0xfffffe000a059974
```
##### `0xfffffe000a05f4d0` → `0xfffffe000a059a10` (60 → 60 instrs)
```diff
  0xfffffe000a05f5b8: ldp x22, x21, [sp], #0x30
- 0xfffffe000a05f5bc: retabsppc 0xfffffe000a05f4d4
+ 0xfffffe000a059afc: retabsppc 0xfffffe000a059a14
```
##### `0xfffffe000a05f5c0` → `0xfffffe000a059b00` (39 → 39 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a05f630: add sp, sp, #0x40
- 0xfffffe000a05f634: retabsppc 0xfffffe000a05f5c4
+ 0xfffffe000a059b74: retabsppc 0xfffffe000a059b04
```
##### `0xfffffe000a05f68c` → `0xfffffe000a059bcc` (209 → 209 instrs — refs: 'pt-region-%d', '/IODART.cpp', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a05f934: add sp, sp, #0x110
- 0xfffffe000a05f938: retabsppc 0xfffffe000a05f690
+ 0xfffffe000a059e78: retabsppc 0xfffffe000a059bd0
```
##### `0xfffffe000a05f9d0` → `0xfffffe000a059f10` (83 → 83 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a05fae4: add sp, sp, #0x30
- 0xfffffe000a05fae8: retabsppc 0xfffffe000a05f9d4
+ 0xfffffe000a05a028: retabsppc 0xfffffe000a059f14
```
##### `0xfffffe000a05fb1c` → `0xfffffe000a05a05c` (77 → 77 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a05fbf4: add sp, sp, #0x70
- 0xfffffe000a05fbf8: retabsppc 0xfffffe000a05fb20
+ 0xfffffe000a05a138: retabsppc 0xfffffe000a05a060
```
##### `0xfffffe000a05fc50` → `0xfffffe000a05a190` (109 → 109 instrs — refs: '%s(%d): L%u(%d) page table @ %p:\n', '  %016llx', '%s L%u(%d): %04X:')
```diff
  0xfffffe000a05fd18: add sp, sp, #0x1a0
- 0xfffffe000a05fd1c: retabsppc 0xfffffe000a05fc54
+ 0xfffffe000a05a25c: retabsppc 0xfffffe000a05a194
```
##### `0xfffffe000a05fe04` → `0xfffffe000a05a344` (50 → 50 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a05fe7c: add sp, sp, #0x30
- 0xfffffe000a05fe80: retabsppc 0xfffffe000a05fe08
+ 0xfffffe000a05a3c0: retabsppc 0xfffffe000a05a348
```
##### `0xfffffe000a05fecc` → `0xfffffe000a05a40c` (648 → 648 instrs — refs: 'real-time', 'l%u-tt-%u', '/IODART.cpp')
```diff
  0xfffffe000a060820: add sp, sp, #0x130
- 0xfffffe000a060824: retabsppc 0xfffffe000a05fed0
+ 0xfffffe000a05ad64: retabsppc 0xfffffe000a05a410
```
##### `0xfffffe000a060938` → `0xfffffe000a05ae78` (57 → 57 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a0609cc: add sp, sp, #0x30
- 0xfffffe000a0609d0: retabsppc 0xfffffe000a06093c
+ 0xfffffe000a05af10: retabsppc 0xfffffe000a05ae7c
```
##### `0xfffffe000a060a68` → `0xfffffe000a05afa8` (43 → 43 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a060ae8: add sp, sp, #0x40
- 0xfffffe000a060aec: retabsppc 0xfffffe000a060a6c
+ 0xfffffe000a05b02c: retabsppc 0xfffffe000a05afac
```
##### `0xfffffe000a060b38` → `0xfffffe000a05b078` (42 → 42 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a060ba8: add sp, sp, #0x40
- 0xfffffe000a060bac: autibsppc 0xfffffe000a060b3c
+ 0xfffffe000a05b0ec: autibsppc 0xfffffe000a05b07c
```
##### `0xfffffe000a061040` → `0xfffffe000a05b580` (40 → 40 instrs)
```diff
  0xfffffe000a0610d8: ldp x24, x23, [sp], #0x40
- 0xfffffe000a0610dc: retabsppc 0xfffffe000a061044
+ 0xfffffe000a05b61c: retabsppc 0xfffffe000a05b584
```
##### `0xfffffe000a0610f8` → `0xfffffe000a05b638` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a061230: add sp, sp, #0x70
- 0xfffffe000a061234: retabsppc 0xfffffe000a0610fc
+ 0xfffffe000a05b774: retabsppc 0xfffffe000a05b63c
```
##### `0xfffffe000a06125c` → `0xfffffe000a05b79c` (171 → 171 instrs — refs: '_errorHandlerUnregister', 'IODART', '(%s) %s::%s: client_function=%p,%p clientObject=%p,%p client')
```diff
  0xfffffe000a0614cc: add sp, sp, #0xd0
- 0xfffffe000a0614d0: retabsppc 0xfffffe000a061260
+ 0xfffffe000a05ba10: retabsppc 0xfffffe000a05b7a0
```
##### `0xfffffe000a061544` → `0xfffffe000a05ba84` (13 → 13 instrs)
```diff
  0xfffffe000a061570: add sp, sp, #0x20
- 0xfffffe000a061574: retabsppc 0xfffffe000a061548
+ 0xfffffe000a05bab4: retabsppc 0xfffffe000a05ba88
```
##### `0xfffffe000a061578` → `0xfffffe000a05bab8` (19 → 19 instrs)
```diff
  0xfffffe000a0615bc: ldp x20, x19, [sp], #0x20
- 0xfffffe000a0615c0: retabsppc 0xfffffe000a06157c
+ 0xfffffe000a05bb00: retabsppc 0xfffffe000a05babc
```
##### `0xfffffe000a06164c` → `0xfffffe000a05bb8c` (19 → 19 instrs — refs: 'IODARTMapperNub')
```diff
  0xfffffe000a061690: ldp x29, x30, [sp], #0x10
- 0xfffffe000a061694: retabsppc 0xfffffe000a061650
+ 0xfffffe000a05bbd4: retabsppc 0xfffffe000a05bb90
```
##### `0xfffffe000a0616a0` → `0xfffffe000a05bbe0` (14 → 14 instrs)
```diff
  0xfffffe000a0616d0: ldp x29, x30, [sp], #0x10
- 0xfffffe000a0616d4: retabsppc 0xfffffe000a0616a4
+ 0xfffffe000a05bc14: retabsppc 0xfffffe000a05bbe4
```
##### `0xfffffe000a0616d8` → `0xfffffe000a05bc18` (14 → 14 instrs)
```diff
  0xfffffe000a061708: ldp x29, x30, [sp], #0x10
- 0xfffffe000a06170c: retabsppc 0xfffffe000a0616dc
+ 0xfffffe000a05bc4c: retabsppc 0xfffffe000a05bc1c
```
##### `0xfffffe000a061720` → `0xfffffe000a05bc60` (15 → 15 instrs)
```diff
  0xfffffe000a061750: ldp x20, x19, [sp], #0x20
- 0xfffffe000a061754: autibsppc 0xfffffe000a061724
+ 0xfffffe000a05bc94: autibsppc 0xfffffe000a05bc64
```
##### `0xfffffe000a061784` → `0xfffffe000a05bcc4` (19 → 19 instrs — refs: 'IODARTMapperNub')
```diff
  0xfffffe000a0617c8: ldp x29, x30, [sp], #0x10
- 0xfffffe000a0617cc: retabsppc 0xfffffe000a061788
+ 0xfffffe000a05bd0c: retabsppc 0xfffffe000a05bcc8
```
##### `0xfffffe000a0617d0` → `0xfffffe000a05bd10` (27 → 27 instrs)
```diff
  0xfffffe000a061834: ldp x20, x19, [sp], #0x20
- 0xfffffe000a061838: retabsppc 0xfffffe000a0617d4
+ 0xfffffe000a05bd78: retabsppc 0xfffffe000a05bd14
```
</details>
