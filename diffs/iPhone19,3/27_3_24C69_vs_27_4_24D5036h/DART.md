# DART High-Level Diff: 27.3 (24C69) → 27.4 beta (24D5036h)

## Kext Overview

| Kext | Status | Functions (Old → New) | Changed / Added / Removed | Strings (+/-) |
| :--- | :--- | :---: | :---: | :---: |
| `com.apple.driver.AppleGen3DART` | `changed` | `187 → 187` | `93 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.AudioSharedDARTMapperProxy` | `changed` | `157 → 157` | `58 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.IODARTFamily` | `changed` | `398 → 398` | `214 / +0 / -0` | `+0 / -0` |

## `com.apple.driver.AppleGen3DART` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe000747a4f0` → `0xfffffe00074920c0`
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
| `0xfffffe0008d133a0` | `0xfffffe0008da6610` | `69 → 69` | `2` | — |
| `0xfffffe0008d15514` | `0xfffffe0008da8784` | `99 → 99` | `2` | `_interruptAction`, `AppleGen3DART`, `(%s) %s::%s: DART interrupt while dirty shutdown is in progress\…`, `(%s) %s::%s: Spurious DART/SMMU interrupt: interrupt index %d\n` |
| `0xfffffe0008d15db8` | `0xfffffe0008da9028` | `415 → 415` | `2` | `SMMU`, `DART`, ` after shutdown`, `_fatalException`, +28 more |
| `0xfffffe0008d1767c` | `0xfffffe0008daa8ec` | `28 → 28` | `2` | — |
| `0xfffffe0008d1ae2c` | `0xfffffe0008dae09c` | `698 → 698` | `2` | `AppleHxDARTSPTM.cpp`, `"dart (%s): remapping allowed only for read-only mapping, iova %…`, `"dart (%s): map_idx oob %zu" @%s:%d`, `"dart (%s): pa %#llx len %#lx wraps around" @%s:%d`, +8 more |
| `0xfffffe0008d0fcb0` | `0xfffffe0008da2f20` | `19 → 19` | `1` | `AppleGen3DART` |
| `0xfffffe0008d0fd04` | `0xfffffe0008da2f74` | `14 → 14` | `1` | — |
| `0xfffffe0008d0fd3c` | `0xfffffe0008da2fac` | `14 → 14` | `1` | — |
| `0xfffffe0008d0fd84` | `0xfffffe0008da2ff4` | `15 → 15` | `1` | — |
| `0xfffffe0008d0fde8` | `0xfffffe0008da3058` | `19 → 19` | `1` | `AppleGen3DART` |
| `0xfffffe0008d0fe34` | `0xfffffe0008da30a4` | `27 → 27` | `1` | — |
| `0xfffffe0008d0feb4` | `0xfffffe0008da3124` | `23 → 23` | `1` | — |
| `0xfffffe0008d0ff10` | `0xfffffe0008da3180` | `23 → 23` | `1` | — |
| `0xfffffe0008d0ff6c` | `0xfffffe0008da31dc` | `539 → 539` | `1` | `start`, `AppleGen3DART`, `(%s) %s::%s: Full state capture log option ignored -- requires l…`, `dart-id`, +10 more |
| `0xfffffe0008d107d8` | `0xfffffe0008da3a48` | `763 → 763` | `1` | `sids`, `bypass`, `bypass-address`, `pio-granularity`, +46 more |
| `0xfffffe0008d113c4` | `0xfffffe0008da4634` | `1295 → 1295` | `1` | `protection-granularity`, `vm-size`, `vm-base`, `vm-alignment`, +20 more |
| `0xfffffe0008d12800` | `0xfffffe0008da5a70` | `74 → 74` | `1` | `_dartSetupInstance`, ` %s completed for %s instance %d`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d12928` | `0xfffffe0008da5b98` | `42 → 42` | `1` | `_smmuSetup`, ` %s completed for %s`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d129d0` | `0xfffffe0008da5c40` | `96 → 96` | `1` | `_smmuSetupInstance`, ` %s completed for %s instance %d`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d12b50` | `0xfffffe0008da5dc0` | `501 → 501` | `1` | `dual-vc-llt-workaround-%d`, `filter-data-instance-%d`, `dapf-instance-%d`, `allow-dram-apf-slices-%d`, +8 more |
| `0xfffffe0008d13338` | `0xfffffe0008da65a8` | `26 → 26` | `1` | — |
| `0xfffffe0008d134b4` | `0xfffffe0008da6724` | `65 → 65` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d135b8` | `0xfffffe0008da6828` | `29 → 29` | `1` | — |
| `0xfffffe0008d1362c` | `0xfffffe0008da689c` | `50 → 50` | `1` | — |
| `0xfffffe0008d136f4` | `0xfffffe0008da6964` | `80 → 80` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d13b34` | `0xfffffe0008da6da4` | `64 → 64` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d13c34` | `0xfffffe0008da6ea4` | `140 → 140` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d13e64` | `0xfffffe0008da70d4` | `85 → 85` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d13fb8` | `0xfffffe0008da7228` | `65 → 65` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0008d140bc` | `0xfffffe0008da732c` | `113 → 113` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleGen3DART.cpp`, `"%s: failed to create dynamic SID %u for mapper %p: 0x%x" @%s:%d` |
| `0xfffffe0008d14280` | `0xfffffe0008da74f0` | `142 → 142` | `1` | `AppleGen3DART.cpp`, `"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffe0008d144d4` | `0xfffffe0008da7744` | `35 → 35` | `1` | — |
| `0xfffffe0008d14560` | `0xfffffe0008da77d0` | `23 → 23` | `1` | — |
| `0xfffffe0008d145bc` | `0xfffffe0008da782c` | `123 → 123` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d147a8` | `0xfffffe0008da7a18` | `43 → 43` | `1` | — |
| `0xfffffe0008d14854` | `0xfffffe0008da7ac4` | `26 → 26` | `1` | — |
| `0xfffffe0008d148bc` | `0xfffffe0008da7b2c` | `143 → 143` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0008d14b58` | `0xfffffe0008da7dc8` | `176 → 176` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0008d14e18` | `0xfffffe0008da8088` | `190 → 190` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleGen3DART.cpp`, `(%s) %s:%u: VERIFY failed`, +2 more |
| `0xfffffe0008d15110` | `0xfffffe0008da8380` | `109 → 109` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0008d152c4` | `0xfffffe0008da8534` | `65 → 65` | `1` | — |
| `0xfffffe0008d153e8` | `0xfffffe0008da8658` | `75 → 75` | `1` | `%s-%d`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d156a8` | `0xfffffe0008da8918` | `62 → 62` | `1` | — |
| `0xfffffe0008d157a0` | `0xfffffe0008da8a10` | `114 → 114` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleGen3DART.cpp`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0008d15968` | `0xfffffe0008da8bd8` | `215 → 215` | `1` | `AppleGen3DART.cpp`, `"%s (%p): Segment table changed: md %p page %#x segmentRefs[%#ll…`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffe0008d15ccc` | `0xfffffe0008da8f3c` | `59 → 59` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d16434` | `0xfffffe0008da96a4` | `255 → 255` | `1` | `read`, `write`, ` after shutdown`, ` when unavailable`, +11 more |
| `0xfffffe0008d16870` | `0xfffffe0008da9ae0` | `304 → 304` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d16d30` | `0xfffffe0008da9fa0` | `231 → 231` | `1` | — |
| `0xfffffe0008d170cc` | `0xfffffe0008daa33c` | `55 → 55` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d171a8` | `0xfffffe0008daa418` | `55 → 55` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d17284` | `0xfffffe0008daa4f4` | `175 → 175` | `1` | `_handleInterrupt`, `AppleGen3DART`, `(%s) %s::%s: DART interrupt while disabled by the client\n` |
| `0xfffffe0008d1754c` | `0xfffffe0008daa7bc` | `29 → 29` | `1` | — |
| `0xfffffe0008d175c0` | `0xfffffe0008daa830` | `47 → 47` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d176ec` | `0xfffffe0008daa95c` | `97 → 97` | `1` | — |
| `0xfffffe0008d17880` | `0xfffffe0008daaaf0` | `123 → 123` | `1` | — |
| `0xfffffe0008d17a6c` | `0xfffffe0008daacdc` | `86 → 86` | `1` | — |
| `0xfffffe0008d17bc4` | `0xfffffe0008daae34` | `644 → 644` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d185dc` | `0xfffffe0008dab84c` | `170 → 170` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleGen3DART.cpp` |
| `0xfffffe0008d18884` | `0xfffffe0008dabaf4` | `44 → 44` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| … | … | … | … | _33 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 93)</i></summary>

##### `0xfffffe0008d133a0` → `0xfffffe0008da6610` (69 → 69 instrs)
```diff
  0xfffffe0008d133ec: ldp x22, x21, [sp], #0x30
- 0xfffffe0008d133f0: autibsppc 0xfffffe0008d133a4
+ 0xfffffe0008da6660: autibsppc 0xfffffe0008da6614
  0xfffffe0008d134a4: ldp x22, x21, [sp], #0x30
- 0xfffffe0008d134a8: retabsppc 0xfffffe0008d133a4
+ 0xfffffe0008da6718: retabsppc 0xfffffe0008da6614
```
##### `0xfffffe0008d15514` → `0xfffffe0008da8784` (99 → 99 instrs — refs: '_interruptAction', 'AppleGen3DART', '(%s) %s::%s: DART interrupt while dirty shutdown is in progr')
```diff
  0xfffffe0008d1563c: add sp, sp, #0x50
- 0xfffffe0008d15640: retabsppc 0xfffffe0008d15518
+ 0xfffffe0008da88b0: retabsppc 0xfffffe0008da8788
  0xfffffe0008d15688: add sp, sp, #0x50
- 0xfffffe0008d1568c: autibsppc 0xfffffe0008d15518
+ 0xfffffe0008da88fc: autibsppc 0xfffffe0008da8788
```
##### `0xfffffe0008d15db8` → `0xfffffe0008da9028` (415 → 415 instrs — refs: 'SMMU', 'DART', ' after shutdown')
```diff
  0xfffffe0008d160e4: add sp, sp, #0xc0
- 0xfffffe0008d160e8: retabsppc 0xfffffe0008d15dbc
+ 0xfffffe0008da9358: retabsppc 0xfffffe0008da902c
  0xfffffe0008d1611c: ldrsw x16, [x17, x16, lsl #2]
- 0xfffffe0008d16120: adr x17, 0xfffffe0008d16120
+ 0xfffffe0008da9390: adr x17, 0xfffffe0008da9390
```
##### `0xfffffe0008d1767c` → `0xfffffe0008daa8ec` (28 → 28 instrs)
```diff
  0xfffffe0008d176d4: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d176d8: autibsppc 0xfffffe0008d17680
+ 0xfffffe0008daa948: autibsppc 0xfffffe0008daa8f0
  0xfffffe0008d176e4: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d176e8: retabsppc 0xfffffe0008d17680
+ 0xfffffe0008daa958: retabsppc 0xfffffe0008daa8f0
```
##### `0xfffffe0008d1ae2c` → `0xfffffe0008dae09c` (698 → 698 instrs — refs: 'AppleHxDARTSPTM.cpp', '"dart (%s): remapping allowed only for read-only mapping, io', '"dart (%s): map_idx oob %zu" @%s:%d')
```diff
  0xfffffe0008d1ae88: add sp, sp, #0x140
- 0xfffffe0008d1ae8c: autibsppc 0xfffffe0008d1ae30
+ 0xfffffe0008dae0fc: autibsppc 0xfffffe0008dae0a0
  0xfffffe0008d1af58: add sp, sp, #0x140
- 0xfffffe0008d1af5c: retabsppc 0xfffffe0008d1ae30
+ 0xfffffe0008dae1cc: retabsppc 0xfffffe0008dae0a0
```
##### `0xfffffe0008d0fcb0` → `0xfffffe0008da2f20` (19 → 19 instrs — refs: 'AppleGen3DART')
```diff
  0xfffffe0008d0fcf4: ldp x29, x30, [sp], #0x10
- 0xfffffe0008d0fcf8: retabsppc 0xfffffe0008d0fcb4
+ 0xfffffe0008da2f68: retabsppc 0xfffffe0008da2f24
```
##### `0xfffffe0008d0fd04` → `0xfffffe0008da2f74` (14 → 14 instrs)
```diff
  0xfffffe0008d0fd34: ldp x29, x30, [sp], #0x10
- 0xfffffe0008d0fd38: retabsppc 0xfffffe0008d0fd08
+ 0xfffffe0008da2fa8: retabsppc 0xfffffe0008da2f78
```
##### `0xfffffe0008d0fd3c` → `0xfffffe0008da2fac` (14 → 14 instrs)
```diff
  0xfffffe0008d0fd6c: ldp x29, x30, [sp], #0x10
- 0xfffffe0008d0fd70: retabsppc 0xfffffe0008d0fd40
+ 0xfffffe0008da2fe0: retabsppc 0xfffffe0008da2fb0
```
##### `0xfffffe0008d0fd84` → `0xfffffe0008da2ff4` (15 → 15 instrs)
```diff
  0xfffffe0008d0fdb4: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d0fdb8: autibsppc 0xfffffe0008d0fd88
+ 0xfffffe0008da3028: autibsppc 0xfffffe0008da2ff8
```
##### `0xfffffe0008d0fde8` → `0xfffffe0008da3058` (19 → 19 instrs — refs: 'AppleGen3DART')
```diff
  0xfffffe0008d0fe2c: ldp x29, x30, [sp], #0x10
- 0xfffffe0008d0fe30: retabsppc 0xfffffe0008d0fdec
+ 0xfffffe0008da30a0: retabsppc 0xfffffe0008da305c
```
##### `0xfffffe0008d0fe34` → `0xfffffe0008da30a4` (27 → 27 instrs)
```diff
  0xfffffe0008d0fe98: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d0fe9c: retabsppc 0xfffffe0008d0fe38
+ 0xfffffe0008da310c: retabsppc 0xfffffe0008da30a8
```
##### `0xfffffe0008d0feb4` → `0xfffffe0008da3124` (23 → 23 instrs)
```diff
  0xfffffe0008d0ff08: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d0ff0c: retabsppc 0xfffffe0008d0feb8
+ 0xfffffe0008da317c: retabsppc 0xfffffe0008da3128
```
##### `0xfffffe0008d0ff10` → `0xfffffe0008da3180` (23 → 23 instrs)
```diff
  0xfffffe0008d0ff64: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d0ff68: retabsppc 0xfffffe0008d0ff14
+ 0xfffffe0008da31d8: retabsppc 0xfffffe0008da3184
```
##### `0xfffffe0008d0ff6c` → `0xfffffe0008da31dc` (539 → 539 instrs — refs: 'start', 'AppleGen3DART', '(%s) %s::%s: Full state capture log option ignored -- requir')
```diff
  0xfffffe0008d1070c: ldp x28, x27, [sp], #0x60
- 0xfffffe0008d10710: retabsppc 0xfffffe0008d0ff70
+ 0xfffffe0008da3980: retabsppc 0xfffffe0008da31e0
```
##### `0xfffffe0008d107d8` → `0xfffffe0008da3a48` (763 → 763 instrs — refs: 'sids', 'bypass', 'bypass-address')
```diff
  0xfffffe0008d112ec: add sp, sp, #0x70
- 0xfffffe0008d112f0: retabsppc 0xfffffe0008d107dc
+ 0xfffffe0008da4560: retabsppc 0xfffffe0008da3a4c
```
##### `0xfffffe0008d113c4` → `0xfffffe0008da4634` (1295 → 1295 instrs — refs: 'protection-granularity', 'vm-size', 'vm-base')
```diff
  0xfffffe0008d124c8: add sp, sp, #0x190
- 0xfffffe0008d124cc: retabsppc 0xfffffe0008d113c8
+ 0xfffffe0008da573c: retabsppc 0xfffffe0008da4638
```
##### `0xfffffe0008d12800` → `0xfffffe0008da5a70` (74 → 74 instrs — refs: '_dartSetupInstance', ' %s completed for %s instance %d', '/AppleGen3DART.cpp')
```diff
  0xfffffe0008d128f0: add sp, sp, #0x50
- 0xfffffe0008d128f4: retabsppc 0xfffffe0008d12804
+ 0xfffffe0008da5b64: retabsppc 0xfffffe0008da5a74
```
##### `0xfffffe0008d12928` → `0xfffffe0008da5b98` (42 → 42 instrs — refs: '_smmuSetup', ' %s completed for %s', '/AppleGen3DART.cpp')
```diff
  0xfffffe0008d129a4: add sp, sp, #0x30
- 0xfffffe0008d129a8: retabsppc 0xfffffe0008d1292c
+ 0xfffffe0008da5c18: retabsppc 0xfffffe0008da5b9c
```
##### `0xfffffe0008d129d0` → `0xfffffe0008da5c40` (96 → 96 instrs — refs: '_smmuSetupInstance', ' %s completed for %s instance %d', '/AppleGen3DART.cpp')
```diff
  0xfffffe0008d12b0c: add sp, sp, #0x60
- 0xfffffe0008d12b10: retabsppc 0xfffffe0008d129d4
+ 0xfffffe0008da5d80: retabsppc 0xfffffe0008da5c44
```
##### `0xfffffe0008d12b50` → `0xfffffe0008da5dc0` (501 → 501 instrs — refs: 'dual-vc-llt-workaround-%d', 'filter-data-instance-%d', 'dapf-instance-%d')
```diff
  0xfffffe0008d131ec: ldp x28, x27, [sp], #0x60
- 0xfffffe0008d131f0: retabsppc 0xfffffe0008d12b54
+ 0xfffffe0008da6460: retabsppc 0xfffffe0008da5dc4
```
##### `0xfffffe0008d13338` → `0xfffffe0008da65a8` (26 → 26 instrs)
```diff
  0xfffffe0008d13394: ldp x22, x21, [sp], #0x30
- 0xfffffe0008d13398: autibsppc 0xfffffe0008d13338
+ 0xfffffe0008da6608: autibsppc 0xfffffe0008da65a8
```
##### `0xfffffe0008d134b4` → `0xfffffe0008da6724` (65 → 65 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008d13580: add sp, sp, #0x50
- 0xfffffe0008d13584: retabsppc 0xfffffe0008d134b8
+ 0xfffffe0008da67f4: retabsppc 0xfffffe0008da6728
```
##### `0xfffffe0008d135b8` → `0xfffffe0008da6828` (29 → 29 instrs)
```diff
  0xfffffe0008d13624: ldp x22, x21, [sp], #0x30
- 0xfffffe0008d13628: retabsppc 0xfffffe0008d135bc
+ 0xfffffe0008da6898: retabsppc 0xfffffe0008da682c
```
##### `0xfffffe0008d1362c` → `0xfffffe0008da689c` (50 → 50 instrs)
```diff
  0xfffffe0008d136ec: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d136f0: retabsppc 0xfffffe0008d13630
+ 0xfffffe0008da6960: retabsppc 0xfffffe0008da68a0
```
##### `0xfffffe0008d136f4` → `0xfffffe0008da6964` (80 → 80 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008d13808: add sp, sp, #0x50
- 0xfffffe0008d1380c: retabsppc 0xfffffe0008d136f8
+ 0xfffffe0008da6a7c: retabsppc 0xfffffe0008da6968
```
##### `0xfffffe0008d13b34` → `0xfffffe0008da6da4` (64 → 64 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008d13bf0: add sp, sp, #0x60
- 0xfffffe0008d13bf4: retabsppc 0xfffffe0008d13b38
+ 0xfffffe0008da6e64: retabsppc 0xfffffe0008da6da8
```
##### `0xfffffe0008d13c34` → `0xfffffe0008da6ea4` (140 → 140 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008d13e2c: add sp, sp, #0x60
- 0xfffffe0008d13e30: retabsppc 0xfffffe0008d13c38
+ 0xfffffe0008da70a0: retabsppc 0xfffffe0008da6ea8
```
##### `0xfffffe0008d13e64` → `0xfffffe0008da70d4` (85 → 85 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008d13f8c: add sp, sp, #0x60
- 0xfffffe0008d13f90: retabsppc 0xfffffe0008d13e68
+ 0xfffffe0008da7200: retabsppc 0xfffffe0008da70d8
```
##### `0xfffffe0008d13fb8` → `0xfffffe0008da7228` (65 → 65 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0008d14060: add sp, sp, #0x50
- 0xfffffe0008d14064: retabsppc 0xfffffe0008d13fbc
+ 0xfffffe0008da72d4: retabsppc 0xfffffe0008da722c
```
##### `0xfffffe0008d140bc` → `0xfffffe0008da732c` (113 → 113 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleGen3DART.cpp')
```diff
  0xfffffe0008d14208: add sp, sp, #0x60
- 0xfffffe0008d1420c: retabsppc 0xfffffe0008d140c0
+ 0xfffffe0008da747c: retabsppc 0xfffffe0008da7330
```
##### `0xfffffe0008d14280` → `0xfffffe0008da74f0` (142 → 142 instrs — refs: 'AppleGen3DART.cpp', '"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d', '/AppleGen3DART.cpp')
```diff
  0xfffffe0008d14464: add sp, sp, #0x70
- 0xfffffe0008d14468: retabsppc 0xfffffe0008d14284
+ 0xfffffe0008da76d8: retabsppc 0xfffffe0008da74f4
```
##### `0xfffffe0008d144d4` → `0xfffffe0008da7744` (35 → 35 instrs)
```diff
  0xfffffe0008d14558: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d1455c: retabsppc 0xfffffe0008d144d8
+ 0xfffffe0008da77cc: retabsppc 0xfffffe0008da7748
```
##### `0xfffffe0008d14560` → `0xfffffe0008da77d0` (23 → 23 instrs)
```diff
  0xfffffe0008d145b0: ldp x22, x21, [sp], #0x30
- 0xfffffe0008d145b4: autibsppc 0xfffffe0008d14564
+ 0xfffffe0008da7824: autibsppc 0xfffffe0008da77d4
```
##### `0xfffffe0008d145bc` → `0xfffffe0008da782c` (123 → 123 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008d1477c: add sp, sp, #0x50
- 0xfffffe0008d14780: retabsppc 0xfffffe0008d145c0
+ 0xfffffe0008da79f0: retabsppc 0xfffffe0008da7830
```
##### `0xfffffe0008d147a8` → `0xfffffe0008da7a18` (43 → 43 instrs)
```diff
  0xfffffe0008d1484c: ldp x24, x23, [sp], #0x40
- 0xfffffe0008d14850: retabsppc 0xfffffe0008d147ac
+ 0xfffffe0008da7ac0: retabsppc 0xfffffe0008da7a1c
```
##### `0xfffffe0008d14854` → `0xfffffe0008da7ac4` (26 → 26 instrs)
```diff
  0xfffffe0008d148a8: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d148ac: autibsppc 0xfffffe0008d14858
+ 0xfffffe0008da7b1c: autibsppc 0xfffffe0008da7ac8
```
##### `0xfffffe0008d148bc` → `0xfffffe0008da7b2c` (143 → 143 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0008d14a74: add sp, sp, #0x90
- 0xfffffe0008d14a78: retabsppc 0xfffffe0008d148c0
+ 0xfffffe0008da7ce8: retabsppc 0xfffffe0008da7b30
```
##### `0xfffffe0008d14b58` → `0xfffffe0008da7dc8` (176 → 176 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0008d14d70: add sp, sp, #0xa0
- 0xfffffe0008d14d74: retabsppc 0xfffffe0008d14b5c
+ 0xfffffe0008da7fe4: retabsppc 0xfffffe0008da7dcc
```
##### `0xfffffe0008d14e18` → `0xfffffe0008da8088` (190 → 190 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleGen3DART.cpp')
```diff
  0xfffffe0008d15010: add sp, sp, #0xd0
- 0xfffffe0008d15014: retabsppc 0xfffffe0008d14e1c
+ 0xfffffe0008da8284: retabsppc 0xfffffe0008da808c
```
##### `0xfffffe0008d15110` → `0xfffffe0008da8380` (109 → 109 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0008d1524c: add sp, sp, #0x60
- 0xfffffe0008d15250: retabsppc 0xfffffe0008d15114
+ 0xfffffe0008da84c0: retabsppc 0xfffffe0008da8384
```
</details>

## `com.apple.driver.AudioSharedDARTMapperProxy` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe0007db33b0` → `0xfffffe0007dcd520`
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
| `0xfffffe000a96cfa0` | `0xfffffe000aa01830` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a96cff4` | `0xfffffe000aa01884` | `15 → 15` | `1` | — |
| `0xfffffe000a96d030` | `0xfffffe000aa018c0` | `15 → 15` | `1` | — |
| `0xfffffe000a96d06c` | `0xfffffe000aa018fc` | `38 → 38` | `1` | — |
| `0xfffffe000a96d104` | `0xfffffe000aa01994` | `38 → 38` | `1` | — |
| `0xfffffe000a96d19c` | `0xfffffe000aa01a2c` | `15 → 15` | `1` | — |
| `0xfffffe000a96d200` | `0xfffffe000aa01a90` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a96d24c` | `0xfffffe000aa01adc` | `28 → 28` | `1` | — |
| `0xfffffe000a96d2d0` | `0xfffffe000aa01b60` | `24 → 24` | `1` | — |
| `0xfffffe000a96d330` | `0xfffffe000aa01bc0` | `24 → 24` | `1` | — |
| `0xfffffe000a96d390` | `0xfffffe000aa01c20` | `156 → 156` | `1` | — |
| `0xfffffe000a96d600` | `0xfffffe000aa01e90` | `56 → 56` | `1` | — |
| `0xfffffe000a96d6e0` | `0xfffffe000aa01f70` | `106 → 106` | `1` | — |
| `0xfffffe000a96d888` | `0xfffffe000aa02118` | `21 → 21` | `1` | — |
| `0xfffffe000a96d900` | `0xfffffe000aa02190` | `21 → 21` | `1` | — |
| `0xfffffe000a96d954` | `0xfffffe000aa021e4` | `18 → 18` | `1` | — |
| `0xfffffe000a96d99c` | `0xfffffe000aa0222c` | `15 → 15` | `1` | — |
| `0xfffffe000a96d9e0` | `0xfffffe000aa02270` | `21 → 21` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a96da44` | `0xfffffe000aa022d4` | `7 → 7` | `1` | `/Library/Caches/com.apple.xbs/9C4405D7-DC7C-41EB-84C3-07D830BF2E…`, `/Library/Caches/com.apple.xbs/FC30A6DA-7908-478A-BB11-968B807056…` |
| `0xfffffe000a96da90` | `0xfffffe000aa02320` | `51 → 51` | `1` | — |
| `0xfffffe000a96db5c` | `0xfffffe000aa023ec` | `65 → 65` | `1` | — |
| `0xfffffe000a96e04c` | `0xfffffe000aa028dc` | `230 → 230` | `1` | — |
| `0xfffffe000a96e740` | `0xfffffe000aa02fd0` | `210 → 210` | `1` | — |
| `0xfffffe000a96ea88` | `0xfffffe000aa03318` | `210 → 210` | `1` | — |
| `0xfffffe000a96edd0` | `0xfffffe000aa03660` | `22 → 22` | `1` | — |
| `0xfffffe000a96ee28` | `0xfffffe000aa036b8` | `29 → 29` | `1` | — |
| `0xfffffe000a96eeb8` | `0xfffffe000aa03748` | `11 → 11` | `1` | — |
| `0xfffffe000a96eee4` | `0xfffffe000aa03774` | `47 → 47` | `1` | — |
| `0xfffffe000a96efa0` | `0xfffffe000aa03830` | `401 → 401` | `1` | — |
| `0xfffffe000a96f5e4` | `0xfffffe000aa03e74` | `174 → 174` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a96f89c` | `0xfffffe000aa0412c` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a96fb2c` | `0xfffffe000aa043bc` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a96fdc8` | `0xfffffe000aa04658` | `139 → 139` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a96fff4` | `0xfffffe000aa04884` | `152 → 152` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a970360` | `0xfffffe000aa04bf0` | `144 → 144` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9705a0` | `0xfffffe000aa04e30` | `163 → 163` | `1` | — |
| `0xfffffe000a970838` | `0xfffffe000aa050c8` | `95 → 95` | `1` | — |
| `0xfffffe000a9709b4` | `0xfffffe000aa05244` | `115 → 115` | `1` | — |
| `0xfffffe000a970b8c` | `0xfffffe000aa0541c` | `93 → 93` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a970d00` | `0xfffffe000aa05590` | `102 → 102` | `1` | — |
| `0xfffffe000a970e98` | `0xfffffe000aa05728` | `57 → 57` | `1` | — |
| `0xfffffe000a970f7c` | `0xfffffe000aa0580c` | `279 → 279` | `1` | — |
| `0xfffffe000a9713d8` | `0xfffffe000aa05c68` | `136 → 136` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9715f8` | `0xfffffe000aa05e88` | `151 → 151` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a971860` | `0xfffffe000aa060f0` | `133 → 133` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a971a74` | `0xfffffe000aa06304` | `150 → 150` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a971cd8` | `0xfffffe000aa06568` | `64 → 64` | `1` | — |
| `0xfffffe000a971dd8` | `0xfffffe000aa06668` | `89 → 89` | `1` | — |
| `0xfffffe000a971f3c` | `0xfffffe000aa067cc` | `102 → 102` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9720d4` | `0xfffffe000aa06964` | `101 → 101` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a972354` | `0xfffffe000aa06be4` | `26 → 26` | `1` | `started` |
| `0xfffffe000a9723bc` | `0xfffffe000aa06c4c` | `24 → 24` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a97241c` | `0xfffffe000aa06cac` | `25 → 25` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a972480` | `0xfffffe000aa06d10` | `26 → 26` | `1` | `!((mExclaveCommsEndpoint) == nullptr)` |
| `0xfffffe000a9724e8` | `0xfffffe000aa06d78` | `26 → 26` | `1` | `!((mWorkLoop) == nullptr)` |
| `0xfffffe000a972550` | `0xfffffe000aa06de0` | `26 → 26` | `1` | `!((provider) == nullptr)` |
| `0xfffffe000a9725b8` | `0xfffffe000aa06e48` | `26 → 26` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a972620` | `0xfffffe000aa06eb0` | `26 → 26` | `1` | `ret = ret == 0 ` |

<details>
<summary><i>View normalized instruction diffs (top 40 of 58)</i></summary>

##### `0xfffffe000a96cfa0` → `0xfffffe000aa01830` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a96cfe4: ldp x29, x30, [sp], #0x10
- 0xfffffe000a96cfe8: retabsppc 0xfffffe000a96cfa4
+ 0xfffffe000aa01878: retabsppc 0xfffffe000aa01834
```
##### `0xfffffe000a96cff4` → `0xfffffe000aa01884` (15 → 15 instrs)
```diff
  0xfffffe000a96d028: ldp x29, x30, [sp], #0x10
- 0xfffffe000a96d02c: retabsppc 0xfffffe000a96cff8
+ 0xfffffe000aa018bc: retabsppc 0xfffffe000aa01888
```
##### `0xfffffe000a96d030` → `0xfffffe000aa018c0` (15 → 15 instrs)
```diff
  0xfffffe000a96d064: ldp x29, x30, [sp], #0x10
- 0xfffffe000a96d068: retabsppc 0xfffffe000a96d034
+ 0xfffffe000aa018f8: retabsppc 0xfffffe000aa018c4
```
##### `0xfffffe000a96d06c` → `0xfffffe000aa018fc` (38 → 38 instrs)
```diff
  0xfffffe000a96d0f8: ldp x20, x19, [sp], #0x20
- 0xfffffe000a96d0fc: autibsppc 0xfffffe000a96d070
+ 0xfffffe000aa0198c: autibsppc 0xfffffe000aa01900
```
##### `0xfffffe000a96d104` → `0xfffffe000aa01994` (38 → 38 instrs)
```diff
  0xfffffe000a96d190: ldp x20, x19, [sp], #0x20
- 0xfffffe000a96d194: autibsppc 0xfffffe000a96d108
+ 0xfffffe000aa01a24: autibsppc 0xfffffe000aa01998
```
##### `0xfffffe000a96d19c` → `0xfffffe000aa01a2c` (15 → 15 instrs)
```diff
  0xfffffe000a96d1cc: ldp x20, x19, [sp], #0x20
- 0xfffffe000a96d1d0: autibsppc 0xfffffe000a96d1a0
+ 0xfffffe000aa01a60: autibsppc 0xfffffe000aa01a30
```
##### `0xfffffe000a96d200` → `0xfffffe000aa01a90` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a96d244: ldp x29, x30, [sp], #0x10
- 0xfffffe000a96d248: retabsppc 0xfffffe000a96d204
+ 0xfffffe000aa01ad8: retabsppc 0xfffffe000aa01a94
```
##### `0xfffffe000a96d24c` → `0xfffffe000aa01adc` (28 → 28 instrs)
```diff
  0xfffffe000a96d2b4: ldp x20, x19, [sp], #0x20
- 0xfffffe000a96d2b8: retabsppc 0xfffffe000a96d250
+ 0xfffffe000aa01b48: retabsppc 0xfffffe000aa01ae0
```
##### `0xfffffe000a96d2d0` → `0xfffffe000aa01b60` (24 → 24 instrs)
```diff
  0xfffffe000a96d328: ldp x20, x19, [sp], #0x20
- 0xfffffe000a96d32c: retabsppc 0xfffffe000a96d2d4
+ 0xfffffe000aa01bbc: retabsppc 0xfffffe000aa01b64
```
##### `0xfffffe000a96d330` → `0xfffffe000aa01bc0` (24 → 24 instrs)
```diff
  0xfffffe000a96d388: ldp x20, x19, [sp], #0x20
- 0xfffffe000a96d38c: retabsppc 0xfffffe000a96d334
+ 0xfffffe000aa01c1c: retabsppc 0xfffffe000aa01bc4
```
##### `0xfffffe000a96d390` → `0xfffffe000aa01c20` (156 → 156 instrs)
```diff
  0xfffffe000a96d5f8: add sp, sp, #0x40
- 0xfffffe000a96d5fc: retabsppc 0xfffffe000a96d394
+ 0xfffffe000aa01e8c: retabsppc 0xfffffe000aa01c24
```
##### `0xfffffe000a96d600` → `0xfffffe000aa01e90` (56 → 56 instrs)
```diff
  0xfffffe000a96d6d8: add sp, sp, #0xa0
- 0xfffffe000a96d6dc: retabsppc 0xfffffe000a96d604
+ 0xfffffe000aa01f6c: retabsppc 0xfffffe000aa01e94
```
##### `0xfffffe000a96d6e0` → `0xfffffe000aa01f70` (106 → 106 instrs)
```diff
  0xfffffe000a96d858: add sp, sp, #0x70
- 0xfffffe000a96d85c: retabsppc 0xfffffe000a96d6e4
+ 0xfffffe000aa020ec: retabsppc 0xfffffe000aa01f74
```
##### `0xfffffe000a96d888` → `0xfffffe000aa02118` (21 → 21 instrs)
```diff
  0xfffffe000a96d8d4: add sp, sp, #0x30
- 0xfffffe000a96d8d8: retabsppc 0xfffffe000a96d88c
+ 0xfffffe000aa02168: retabsppc 0xfffffe000aa0211c
```
##### `0xfffffe000a96d900` → `0xfffffe000aa02190` (21 → 21 instrs)
```diff
  0xfffffe000a96d94c: add sp, sp, #0x30
- 0xfffffe000a96d950: retabsppc 0xfffffe000a96d904
+ 0xfffffe000aa021e0: retabsppc 0xfffffe000aa02194
```
##### `0xfffffe000a96d954` → `0xfffffe000aa021e4` (18 → 18 instrs)
```diff
  0xfffffe000a96d990: ldp x20, x19, [sp], #0x20
- 0xfffffe000a96d994: autibsppc 0xfffffe000a96d958
+ 0xfffffe000aa02224: autibsppc 0xfffffe000aa021e8
```
##### `0xfffffe000a96d99c` → `0xfffffe000aa0222c` (15 → 15 instrs)
```diff
  0xfffffe000a96d9cc: ldp x20, x19, [sp], #0x20
- 0xfffffe000a96d9d0: autibsppc 0xfffffe000a96d9a0
+ 0xfffffe000aa02260: autibsppc 0xfffffe000aa02230
```
##### `0xfffffe000a96d9e0` → `0xfffffe000aa02270` (21 → 21 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a96da2c: ldp x29, x30, [sp], #0x10
- 0xfffffe000a96da30: retabsppc 0xfffffe000a96d9e4
+ 0xfffffe000aa022c0: retabsppc 0xfffffe000aa02274
```
##### `0xfffffe000a96da44` → `0xfffffe000aa022d4` (7 → 7 instrs — refs: '/Library/Caches/com.apple.xbs/9C4405D7-DC7C-41EB-84C3-07D830', '/Library/Caches/com.apple.xbs/FC30A6DA-7908-478A-BB11-968B80')
```diff
  0xfffffe000a96da48: adrp x8, 0xfffffe0007db3000
- 0xfffffe000a96da4c: add x8, x8, #0xaaa
+ 0xfffffe000aa022dc: add x8, x8, #0xc1a
```
##### `0xfffffe000a96da90` → `0xfffffe000aa02320` (51 → 51 instrs)
```diff
  0xfffffe000a96db50: add sp, sp, #0xf0
- 0xfffffe000a96db54: retabsppc 0xfffffe000a96da94
+ 0xfffffe000aa023e4: retabsppc 0xfffffe000aa02324
```
##### `0xfffffe000a96db5c` → `0xfffffe000aa023ec` (65 → 65 instrs)
```diff
  0xfffffe000a96dc54: add sp, sp, #0x110
- 0xfffffe000a96dc58: retabsppc 0xfffffe000a96db60
+ 0xfffffe000aa024e8: retabsppc 0xfffffe000aa023f0
```
##### `0xfffffe000a96e04c` → `0xfffffe000aa028dc` (230 → 230 instrs)
```diff
  0xfffffe000a96e3d4: add sp, sp, #0x150
- 0xfffffe000a96e3d8: retabsppc 0xfffffe000a96e050
+ 0xfffffe000aa02c68: retabsppc 0xfffffe000aa028e0
```
##### `0xfffffe000a96e740` → `0xfffffe000aa02fd0` (210 → 210 instrs)
```diff
  0xfffffe000a96ea78: add sp, sp, #0x130
- 0xfffffe000a96ea7c: retabsppc 0xfffffe000a96e744
+ 0xfffffe000aa0330c: retabsppc 0xfffffe000aa02fd4
```
##### `0xfffffe000a96ea88` → `0xfffffe000aa03318` (210 → 210 instrs)
```diff
  0xfffffe000a96edc0: add sp, sp, #0x130
- 0xfffffe000a96edc4: retabsppc 0xfffffe000a96ea8c
+ 0xfffffe000aa03654: retabsppc 0xfffffe000aa0331c
```
##### `0xfffffe000a96edd0` → `0xfffffe000aa03660` (22 → 22 instrs)
```diff
  0xfffffe000a96ee20: ldp x20, x19, [sp], #0x20
- 0xfffffe000a96ee24: retabsppc 0xfffffe000a96edd4
+ 0xfffffe000aa036b4: retabsppc 0xfffffe000aa03664
```
##### `0xfffffe000a96ee28` → `0xfffffe000aa036b8` (29 → 29 instrs)
```diff
  0xfffffe000a96ee94: ldp x22, x21, [sp], #0x30
- 0xfffffe000a96ee98: retabsppc 0xfffffe000a96ee2c
+ 0xfffffe000aa03728: retabsppc 0xfffffe000aa036bc
```
##### `0xfffffe000a96eeb8` → `0xfffffe000aa03748` (11 → 11 instrs)
```diff
  0xfffffe000a96eedc: add sp, sp, #0x20
- 0xfffffe000a96eee0: retabsppc 0xfffffe000a96eebc
+ 0xfffffe000aa03770: retabsppc 0xfffffe000aa0374c
```
##### `0xfffffe000a96eee4` → `0xfffffe000aa03774` (47 → 47 instrs)
```diff
  0xfffffe000a96ef98: add sp, sp, #0x60
- 0xfffffe000a96ef9c: retabsppc 0xfffffe000a96eee8
+ 0xfffffe000aa0382c: retabsppc 0xfffffe000aa03778
```
##### `0xfffffe000a96efa0` → `0xfffffe000aa03830` (401 → 401 instrs)
```diff
  0xfffffe000a96f5b0: add sp, sp, #0xf0
- 0xfffffe000a96f5b4: retabsppc 0xfffffe000a96efa4
+ 0xfffffe000aa03e44: retabsppc 0xfffffe000aa03834
```
##### `0xfffffe000a96f5e4` → `0xfffffe000aa03e74` (174 → 174 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a96f870: add sp, sp, #0x60
- 0xfffffe000a96f874: retabsppc 0xfffffe000a96f5e8
+ 0xfffffe000aa04104: retabsppc 0xfffffe000aa03e78
```
##### `0xfffffe000a96f89c` → `0xfffffe000aa0412c` (164 → 164 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a96fb00: add sp, sp, #0x60
- 0xfffffe000a96fb04: retabsppc 0xfffffe000a96f8a0
+ 0xfffffe000aa04394: retabsppc 0xfffffe000aa04130
```
##### `0xfffffe000a96fb2c` → `0xfffffe000aa043bc` (164 → 164 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a96fd90: add sp, sp, #0x60
- 0xfffffe000a96fd94: retabsppc 0xfffffe000a96fb30
+ 0xfffffe000aa04624: retabsppc 0xfffffe000aa043c0
```
##### `0xfffffe000a96fdc8` → `0xfffffe000aa04658` (139 → 139 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a96ff88: add sp, sp, #0x120
- 0xfffffe000a96ff8c: retabsppc 0xfffffe000a96fdcc
+ 0xfffffe000aa0481c: retabsppc 0xfffffe000aa0465c
```
##### `0xfffffe000a96fff4` → `0xfffffe000aa04884` (152 → 152 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffe000a970210: add sp, sp, #0x130
- 0xfffffe000a970214: retabsppc 0xfffffe000a96fff8
+ 0xfffffe000aa04aa4: retabsppc 0xfffffe000aa04888
```
##### `0xfffffe000a970360` → `0xfffffe000aa04bf0` (144 → 144 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a970564: add sp, sp, #0x120
- 0xfffffe000a970568: retabsppc 0xfffffe000a970364
+ 0xfffffe000aa04df8: retabsppc 0xfffffe000aa04bf4
```
##### `0xfffffe000a9705a0` → `0xfffffe000aa04e30` (163 → 163 instrs)
```diff
  0xfffffe000a970808: add sp, sp, #0x140
- 0xfffffe000a97080c: retabsppc 0xfffffe000a9705a4
+ 0xfffffe000aa0509c: retabsppc 0xfffffe000aa04e34
```
##### `0xfffffe000a970838` → `0xfffffe000aa050c8` (95 → 95 instrs)
```diff
  0xfffffe000a9709a0: add sp, sp, #0xf0
- 0xfffffe000a9709a4: retabsppc 0xfffffe000a97083c
+ 0xfffffe000aa05234: retabsppc 0xfffffe000aa050cc
```
##### `0xfffffe000a9709b4` → `0xfffffe000aa05244` (115 → 115 instrs)
```diff
  0xfffffe000a970b74: add sp, sp, #0x160
- 0xfffffe000a970b78: retabsppc 0xfffffe000a9709b8
+ 0xfffffe000aa05408: retabsppc 0xfffffe000aa05248
```
##### `0xfffffe000a970b8c` → `0xfffffe000aa0541c` (93 → 93 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a970cd4: add sp, sp, #0x120
- 0xfffffe000a970cd8: retabsppc 0xfffffe000a970b90
+ 0xfffffe000aa05568: retabsppc 0xfffffe000aa05420
```
##### `0xfffffe000a970d00` → `0xfffffe000aa05590` (102 → 102 instrs)
```diff
  0xfffffe000a970e84: add sp, sp, #0x110
- 0xfffffe000a970e88: retabsppc 0xfffffe000a970d04
+ 0xfffffe000aa05718: retabsppc 0xfffffe000aa05594
```
</details>

## `com.apple.driver.IODARTFamily` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe00079cfaa0` → `0xfffffe00079e77c0`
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
| `0xfffffe000a05b120` | `0xfffffe000a0eec10` | `280 → 280` | `7` | — |
| `0xfffffe000a065e34` | `0xfffffe000a0f9924` | `375 → 375` | `4` | `callPlatformFunction`, `IODARTMapper`, `(%s) %s::%s: passed object %p is not IODARTVMAllocator\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a05bfc0` | `0xfffffe000a0efab0` | `30 → 30` | `2` | — |
| `0xfffffe000a060ff0` | `0xfffffe000a0f4ae0` | `95 → 95` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0615a4` | `0xfffffe000a0f5094` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a061628` | `0xfffffe000a0f5118` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a061b34` | `0xfffffe000a0f5624` | `78 → 78` | `2` | `_iomdCacheReclaimStop`, `IODARTMapper`, `(%s) %s::%s: result=%d,_reclaimScheduled=%d\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a0640f0` | `0xfffffe000a0f7be0` | `112 → 112` | `2` | `_iovmFree`, `IODARTMapper`, `(%s) %s::%s: free request at 0x%08x has different number of clie…`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a06a614` | `0xfffffe000a0fe104` | `388 → 388` | `2` | `retrieveVMLimits`, `externalMethod`, `IODARTMapperClient`, `(%s) %s::%s: GetAllocations: no structure or descriptor\n` |
| `0xfffffe000a058fa0` | `0xfffffe000a0eca90` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a058ff4` | `0xfffffe000a0ecae4` | `17 → 17` | `1` | `dead-mappings` |
| `0xfffffe000a059050` | `0xfffffe000a0ecb40` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a0590d4` | `0xfffffe000a0ecbc4` | `367 → 367` | `1` | `dart-options`, `smmu-options`, `manual-availability`, `relaxed-rw-protections`, +12 more |
| `0xfffffe000a059690` | `0xfffffe000a0ed180` | `31 → 31` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a05970c` | `0xfffffe000a0ed1fc` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a059870` | `0xfffffe000a0ed360` | `45 → 45` | `1` | — |
| `0xfffffe000a059924` | `0xfffffe000a0ed414` | `13 → 13` | `1` | — |
| `0xfffffe000a059974` | `0xfffffe000a0ed464` | `39 → 39` | `1` | — |
| `0xfffffe000a059a10` | `0xfffffe000a0ed500` | `60 → 60` | `1` | — |
| `0xfffffe000a059b00` | `0xfffffe000a0ed5f0` | `39 → 39` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a059bcc` | `0xfffffe000a0ed6bc` | `209 → 209` | `1` | `pt-region-%d`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a059f10` | `0xfffffe000a0eda00` | `83 → 83` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a05a05c` | `0xfffffe000a0edb4c` | `77 → 77` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a05a190` | `0xfffffe000a0edc80` | `109 → 109` | `1` | `%s(%d): L%u(%d) page table @ %p:\n`, `  %016llx`, `%s L%u(%d): %04X:`, `%s\n` |
| `0xfffffe000a05a344` | `0xfffffe000a0ede34` | `50 → 50` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a05a40c` | `0xfffffe000a0edefc` | `648 → 648` | `1` | `real-time`, `l%u-tt-%u`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, +3 more |
| `0xfffffe000a05ae78` | `0xfffffe000a0ee968` | `57 → 57` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a05afa8` | `0xfffffe000a0eea98` | `43 → 43` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a05b078` | `0xfffffe000a0eeb68` | `42 → 42` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a05b580` | `0xfffffe000a0ef070` | `40 → 40` | `1` | — |
| `0xfffffe000a05b638` | `0xfffffe000a0ef128` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a05b79c` | `0xfffffe000a0ef28c` | `171 → 171` | `1` | `_errorHandlerUnregister`, `IODART`, `(%s) %s::%s: client_function=%p,%p clientObject=%p,%p clientOpti…`, `/IODART.cpp`, +1 more |
| `0xfffffe000a05ba84` | `0xfffffe000a0ef574` | `13 → 13` | `1` | — |
| `0xfffffe000a05bab8` | `0xfffffe000a0ef5a8` | `19 → 19` | `1` | — |
| `0xfffffe000a05bb8c` | `0xfffffe000a0ef67c` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a05bbe0` | `0xfffffe000a0ef6d0` | `14 → 14` | `1` | — |
| `0xfffffe000a05bc18` | `0xfffffe000a0ef708` | `14 → 14` | `1` | — |
| `0xfffffe000a05bc60` | `0xfffffe000a0ef750` | `15 → 15` | `1` | — |
| `0xfffffe000a05bcc4` | `0xfffffe000a0ef7b4` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a05bd10` | `0xfffffe000a0ef800` | `27 → 27` | `1` | — |
| `0xfffffe000a05bd90` | `0xfffffe000a0ef880` | `23 → 23` | `1` | — |
| `0xfffffe000a05bdec` | `0xfffffe000a0ef8dc` | `23 → 23` | `1` | — |
| `0xfffffe000a05be48` | `0xfffffe000a0ef938` | `27 → 27` | `1` | — |
| `0xfffffe000a05beb4` | `0xfffffe000a0ef9a4` | `45 → 45` | `1` | — |
| `0xfffffe000a05bf68` | `0xfffffe000a0efa58` | `22 → 22` | `1` | — |
| `0xfffffe000a05c108` | `0xfffffe000a0efbf8` | `38 → 38` | `1` | `IODART`, `IODARTMapperNub` |
| `0xfffffe000a05c1a0` | `0xfffffe000a0efc90` | `12 → 12` | `1` | — |
| `0xfffffe000a05c1ec` | `0xfffffe000a0efcdc` | `19 → 19` | `1` | `IODARTClient` |
| `0xfffffe000a05c240` | `0xfffffe000a0efd30` | `14 → 14` | `1` | — |
| `0xfffffe000a05c278` | `0xfffffe000a0efd68` | `14 → 14` | `1` | — |
| `0xfffffe000a05c2c0` | `0xfffffe000a0efdb0` | `15 → 15` | `1` | — |
| `0xfffffe000a05c324` | `0xfffffe000a0efe14` | `19 → 19` | `1` | `IODARTClient` |
| `0xfffffe000a05c370` | `0xfffffe000a0efe60` | `27 → 27` | `1` | — |
| `0xfffffe000a05c3f0` | `0xfffffe000a0efee0` | `23 → 23` | `1` | — |
| `0xfffffe000a05c44c` | `0xfffffe000a0eff3c` | `23 → 23` | `1` | — |
| `0xfffffe000a05c4b0` | `0xfffffe000a0effa0` | `33 → 33` | `1` | — |
| `0xfffffe000a05c534` | `0xfffffe000a0f0024` | `77 → 77` | `1` | `destroyMapper` |
| `0xfffffe000a05c668` | `0xfffffe000a0f0158` | `32 → 32` | `1` | — |
| `0xfffffe000a05c6e8` | `0xfffffe000a0f01d8` | `96 → 96` | `1` | `_mapClientBuffer`, `IODARTClient`, `(%s) %s::%s: descriptor map failed\n`, `/IODARTClient.cpp`, +1 more |
| `0xfffffe000a05c868` | `0xfffffe000a0f0358` | `62 → 62` | `1` | — |
| … | … | … | … | _154 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 214)</i></summary>

##### `0xfffffe000a05b120` → `0xfffffe000a0eec10` (280 → 280 instrs)
```diff
  0xfffffe000a05b1cc: ldp x26, x25, [sp], #0x50
- 0xfffffe000a05b1d0: autibsppc 0xfffffe000a05b124
+ 0xfffffe000a0eecc0: autibsppc 0xfffffe000a0eec14
  0xfffffe000a05b218: ldp x26, x25, [sp], #0x50
- 0xfffffe000a05b21c: autibsppc 0xfffffe000a05b124
+ 0xfffffe000a0eed0c: autibsppc 0xfffffe000a0eec14
  0xfffffe000a05b250: ldp x26, x25, [sp], #0x50
- 0xfffffe000a05b254: retabsppc 0xfffffe000a05b124
+ 0xfffffe000a0eed44: retabsppc 0xfffffe000a0eec14
  0xfffffe000a05b33c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a05b340: autibsppc 0xfffffe000a05b124
+ 0xfffffe000a0eee30: autibsppc 0xfffffe000a0eec14
  0xfffffe000a05b410: ldp x26, x25, [sp], #0x50
- 0xfffffe000a05b414: autibsppc 0xfffffe000a05b124
+ 0xfffffe000a0eef04: autibsppc 0xfffffe000a0eec14
  0xfffffe000a05b4b8: ldp x26, x25, [sp], #0x50
- 0xfffffe000a05b4bc: autibsppc 0xfffffe000a05b124
+ 0xfffffe000a0eefac: autibsppc 0xfffffe000a0eec14
  0xfffffe000a05b56c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a05b570: autibsppc 0xfffffe000a05b124
+ 0xfffffe000a0ef060: autibsppc 0xfffffe000a0eec14
```
##### `0xfffffe000a065e34` → `0xfffffe000a0f9924` (375 → 375 instrs — refs: 'callPlatformFunction', 'IODARTMapper', '(%s) %s::%s: passed object %p is not IODARTVMAllocator\n')
```diff
  0xfffffe000a066098: add sp, sp, #0x90
- 0xfffffe000a06609c: autibsppc 0xfffffe000a065e38
+ 0xfffffe000a0f9b8c: autibsppc 0xfffffe000a0f9928
  0xfffffe000a066130: add sp, sp, #0x90
- 0xfffffe000a066134: autibsppc 0xfffffe000a065e38
+ 0xfffffe000a0f9c24: autibsppc 0xfffffe000a0f9928
  0xfffffe000a06623c: add sp, sp, #0x90
- 0xfffffe000a066240: retabsppc 0xfffffe000a065e38
+ 0xfffffe000a0f9d30: retabsppc 0xfffffe000a0f9928
  0xfffffe000a066280: add sp, sp, #0x90
- 0xfffffe000a066284: autibsppc 0xfffffe000a065e38
+ 0xfffffe000a0f9d74: autibsppc 0xfffffe000a0f9928
```
##### `0xfffffe000a05bfc0` → `0xfffffe000a0efab0` (30 → 30 instrs)
```diff
  0xfffffe000a05bff8: ldp x22, x21, [sp], #0x30
- 0xfffffe000a05bffc: retabsppc 0xfffffe000a05bfc4
+ 0xfffffe000a0efaec: retabsppc 0xfffffe000a0efab4
  0xfffffe000a05c024: ldp x22, x21, [sp], #0x30
- 0xfffffe000a05c028: autibsppc 0xfffffe000a05bfc4
+ 0xfffffe000a0efb18: autibsppc 0xfffffe000a0efab4
```
##### `0xfffffe000a060ff0` → `0xfffffe000a0f4ae0` (95 → 95 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a06103c: add sp, sp, #0x40
- 0xfffffe000a061040: retabsppc 0xfffffe000a060ff4
+ 0xfffffe000a0f4b30: retabsppc 0xfffffe000a0f4ae4
  0xfffffe000a061108: add sp, sp, #0x40
- 0xfffffe000a06110c: autibsppc 0xfffffe000a060ff4
+ 0xfffffe000a0f4bfc: autibsppc 0xfffffe000a0f4ae4
```
##### `0xfffffe000a0615a4` → `0xfffffe000a0f5094` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0615e8: add sp, sp, #0x40
- 0xfffffe000a0615ec: autibsppc 0xfffffe000a0615a8
+ 0xfffffe000a0f50dc: autibsppc 0xfffffe000a0f5098
  0xfffffe000a0615fc: add sp, sp, #0x40
- 0xfffffe000a061600: retabsppc 0xfffffe000a0615a8
+ 0xfffffe000a0f50f0: retabsppc 0xfffffe000a0f5098
```
##### `0xfffffe000a061628` → `0xfffffe000a0f5118` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a06166c: add sp, sp, #0x40
- 0xfffffe000a061670: autibsppc 0xfffffe000a06162c
+ 0xfffffe000a0f5160: autibsppc 0xfffffe000a0f511c
  0xfffffe000a061680: add sp, sp, #0x40
- 0xfffffe000a061684: retabsppc 0xfffffe000a06162c
+ 0xfffffe000a0f5174: retabsppc 0xfffffe000a0f511c
```
##### `0xfffffe000a061b34` → `0xfffffe000a0f5624` (78 → 78 instrs — refs: '_iomdCacheReclaimStop', 'IODARTMapper', '(%s) %s::%s: result=%d,_reclaimScheduled=%d\n')
```diff
  0xfffffe000a061bfc: add sp, sp, #0x50
- 0xfffffe000a061c00: retabsppc 0xfffffe000a061b38
+ 0xfffffe000a0f56f0: retabsppc 0xfffffe000a0f5628
  0xfffffe000a061c3c: add sp, sp, #0x50
- 0xfffffe000a061c40: autibsppc 0xfffffe000a061b38
+ 0xfffffe000a0f5730: autibsppc 0xfffffe000a0f5628
```
##### `0xfffffe000a0640f0` → `0xfffffe000a0f7be0` (112 → 112 instrs — refs: '_iovmFree', 'IODARTMapper', '(%s) %s::%s: free request at 0x%08x has different number of ')
```diff
  0xfffffe000a0641c8: add sp, sp, #0xa0
- 0xfffffe000a0641cc: autibsppc 0xfffffe000a0640f4
+ 0xfffffe000a0f7cbc: autibsppc 0xfffffe000a0f7be4
  0xfffffe000a064284: add sp, sp, #0xa0
- 0xfffffe000a064288: retabsppc 0xfffffe000a0640f4
+ 0xfffffe000a0f7d78: retabsppc 0xfffffe000a0f7be4
```
##### `0xfffffe000a06a614` → `0xfffffe000a0fe104` (388 → 388 instrs — refs: 'retrieveVMLimits', 'externalMethod', 'IODARTMapperClient')
```diff
  0xfffffe000a06aa30: add sp, sp, #0xa0
- 0xfffffe000a06aa34: autibsppc 0xfffffe000a06a618
+ 0xfffffe000a0fe524: autibsppc 0xfffffe000a0fe108
  0xfffffe000a06aa7c: add sp, sp, #0xa0
- 0xfffffe000a06aa80: retabsppc 0xfffffe000a06a618
+ 0xfffffe000a0fe570: retabsppc 0xfffffe000a0fe108
```
##### `0xfffffe000a058fa0` → `0xfffffe000a0eca90` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a058fe4: ldp x29, x30, [sp], #0x10
- 0xfffffe000a058fe8: retabsppc 0xfffffe000a058fa4
+ 0xfffffe000a0ecad8: retabsppc 0xfffffe000a0eca94
```
##### `0xfffffe000a058ff4` → `0xfffffe000a0ecae4` (17 → 17 instrs — refs: 'dead-mappings')
```diff
  0xfffffe000a059030: ldp x29, x30, [sp], #0x10
- 0xfffffe000a059034: retabsppc 0xfffffe000a058ff8
+ 0xfffffe000a0ecb24: retabsppc 0xfffffe000a0ecae8
```
##### `0xfffffe000a059050` → `0xfffffe000a0ecb40` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a059094: ldp x29, x30, [sp], #0x10
- 0xfffffe000a059098: retabsppc 0xfffffe000a059054
+ 0xfffffe000a0ecb88: retabsppc 0xfffffe000a0ecb44
```
##### `0xfffffe000a0590d4` → `0xfffffe000a0ecbc4` (367 → 367 instrs — refs: 'dart-options', 'smmu-options', 'manual-availability')
```diff
  0xfffffe000a0595e4: add sp, sp, #0x60
- 0xfffffe000a0595e8: retabsppc 0xfffffe000a0590d8
+ 0xfffffe000a0ed0d8: retabsppc 0xfffffe000a0ecbc8
```
##### `0xfffffe000a059690` → `0xfffffe000a0ed180` (31 → 31 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0596d4: add sp, sp, #0x30
- 0xfffffe000a0596d8: retabsppc 0xfffffe000a059694
+ 0xfffffe000a0ed1c8: retabsppc 0xfffffe000a0ed184
```
##### `0xfffffe000a05970c` → `0xfffffe000a0ed1fc` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a059838: add sp, sp, #0x50
- 0xfffffe000a05983c: autibsppc 0xfffffe000a059710
+ 0xfffffe000a0ed32c: autibsppc 0xfffffe000a0ed200
```
##### `0xfffffe000a059870` → `0xfffffe000a0ed360` (45 → 45 instrs)
```diff
  0xfffffe000a05991c: ldp x22, x21, [sp], #0x30
- 0xfffffe000a059920: retabsppc 0xfffffe000a059874
+ 0xfffffe000a0ed410: retabsppc 0xfffffe000a0ed364
```
##### `0xfffffe000a059924` → `0xfffffe000a0ed414` (13 → 13 instrs)
```diff
  0xfffffe000a059950: ldp x20, x19, [sp], #0x20
- 0xfffffe000a059954: retabsppc 0xfffffe000a059928
+ 0xfffffe000a0ed444: retabsppc 0xfffffe000a0ed418
```
##### `0xfffffe000a059974` → `0xfffffe000a0ed464` (39 → 39 instrs)
```diff
  0xfffffe000a059a04: ldp x22, x21, [sp], #0x30
- 0xfffffe000a059a08: autibsppc 0xfffffe000a059974
+ 0xfffffe000a0ed4f8: autibsppc 0xfffffe000a0ed464
```
##### `0xfffffe000a059a10` → `0xfffffe000a0ed500` (60 → 60 instrs)
```diff
  0xfffffe000a059af8: ldp x22, x21, [sp], #0x30
- 0xfffffe000a059afc: retabsppc 0xfffffe000a059a14
+ 0xfffffe000a0ed5ec: retabsppc 0xfffffe000a0ed504
```
##### `0xfffffe000a059b00` → `0xfffffe000a0ed5f0` (39 → 39 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a059b70: add sp, sp, #0x40
- 0xfffffe000a059b74: retabsppc 0xfffffe000a059b04
+ 0xfffffe000a0ed664: retabsppc 0xfffffe000a0ed5f4
```
##### `0xfffffe000a059bcc` → `0xfffffe000a0ed6bc` (209 → 209 instrs — refs: 'pt-region-%d', '/IODART.cpp', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a059e74: add sp, sp, #0x110
- 0xfffffe000a059e78: retabsppc 0xfffffe000a059bd0
+ 0xfffffe000a0ed968: retabsppc 0xfffffe000a0ed6c0
```
##### `0xfffffe000a059f10` → `0xfffffe000a0eda00` (83 → 83 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a05a024: add sp, sp, #0x30
- 0xfffffe000a05a028: retabsppc 0xfffffe000a059f14
+ 0xfffffe000a0edb18: retabsppc 0xfffffe000a0eda04
```
##### `0xfffffe000a05a05c` → `0xfffffe000a0edb4c` (77 → 77 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a05a134: add sp, sp, #0x70
- 0xfffffe000a05a138: retabsppc 0xfffffe000a05a060
+ 0xfffffe000a0edc28: retabsppc 0xfffffe000a0edb50
```
##### `0xfffffe000a05a190` → `0xfffffe000a0edc80` (109 → 109 instrs — refs: '%s(%d): L%u(%d) page table @ %p:\n', '  %016llx', '%s L%u(%d): %04X:')
```diff
  0xfffffe000a05a258: add sp, sp, #0x1a0
- 0xfffffe000a05a25c: retabsppc 0xfffffe000a05a194
+ 0xfffffe000a0edd4c: retabsppc 0xfffffe000a0edc84
```
##### `0xfffffe000a05a344` → `0xfffffe000a0ede34` (50 → 50 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a05a3bc: add sp, sp, #0x30
- 0xfffffe000a05a3c0: retabsppc 0xfffffe000a05a348
+ 0xfffffe000a0edeb0: retabsppc 0xfffffe000a0ede38
```
##### `0xfffffe000a05a40c` → `0xfffffe000a0edefc` (648 → 648 instrs — refs: 'real-time', 'l%u-tt-%u', '/IODART.cpp')
```diff
  0xfffffe000a05ad60: add sp, sp, #0x130
- 0xfffffe000a05ad64: retabsppc 0xfffffe000a05a410
+ 0xfffffe000a0ee854: retabsppc 0xfffffe000a0edf00
```
##### `0xfffffe000a05ae78` → `0xfffffe000a0ee968` (57 → 57 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a05af0c: add sp, sp, #0x30
- 0xfffffe000a05af10: retabsppc 0xfffffe000a05ae7c
+ 0xfffffe000a0eea00: retabsppc 0xfffffe000a0ee96c
```
##### `0xfffffe000a05afa8` → `0xfffffe000a0eea98` (43 → 43 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a05b028: add sp, sp, #0x40
- 0xfffffe000a05b02c: retabsppc 0xfffffe000a05afac
+ 0xfffffe000a0eeb1c: retabsppc 0xfffffe000a0eea9c
```
##### `0xfffffe000a05b078` → `0xfffffe000a0eeb68` (42 → 42 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a05b0e8: add sp, sp, #0x40
- 0xfffffe000a05b0ec: autibsppc 0xfffffe000a05b07c
+ 0xfffffe000a0eebdc: autibsppc 0xfffffe000a0eeb6c
```
##### `0xfffffe000a05b580` → `0xfffffe000a0ef070` (40 → 40 instrs)
```diff
  0xfffffe000a05b618: ldp x24, x23, [sp], #0x40
- 0xfffffe000a05b61c: retabsppc 0xfffffe000a05b584
+ 0xfffffe000a0ef10c: retabsppc 0xfffffe000a0ef074
```
##### `0xfffffe000a05b638` → `0xfffffe000a0ef128` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a05b770: add sp, sp, #0x70
- 0xfffffe000a05b774: retabsppc 0xfffffe000a05b63c
+ 0xfffffe000a0ef264: retabsppc 0xfffffe000a0ef12c
```
##### `0xfffffe000a05b79c` → `0xfffffe000a0ef28c` (171 → 171 instrs — refs: '_errorHandlerUnregister', 'IODART', '(%s) %s::%s: client_function=%p,%p clientObject=%p,%p client')
```diff
  0xfffffe000a05ba0c: add sp, sp, #0xd0
- 0xfffffe000a05ba10: retabsppc 0xfffffe000a05b7a0
+ 0xfffffe000a0ef500: retabsppc 0xfffffe000a0ef290
```
##### `0xfffffe000a05ba84` → `0xfffffe000a0ef574` (13 → 13 instrs)
```diff
  0xfffffe000a05bab0: add sp, sp, #0x20
- 0xfffffe000a05bab4: retabsppc 0xfffffe000a05ba88
+ 0xfffffe000a0ef5a4: retabsppc 0xfffffe000a0ef578
```
##### `0xfffffe000a05bab8` → `0xfffffe000a0ef5a8` (19 → 19 instrs)
```diff
  0xfffffe000a05bafc: ldp x20, x19, [sp], #0x20
- 0xfffffe000a05bb00: retabsppc 0xfffffe000a05babc
+ 0xfffffe000a0ef5f0: retabsppc 0xfffffe000a0ef5ac
```
##### `0xfffffe000a05bb8c` → `0xfffffe000a0ef67c` (19 → 19 instrs — refs: 'IODARTMapperNub')
```diff
  0xfffffe000a05bbd0: ldp x29, x30, [sp], #0x10
- 0xfffffe000a05bbd4: retabsppc 0xfffffe000a05bb90
+ 0xfffffe000a0ef6c4: retabsppc 0xfffffe000a0ef680
```
##### `0xfffffe000a05bbe0` → `0xfffffe000a0ef6d0` (14 → 14 instrs)
```diff
  0xfffffe000a05bc10: ldp x29, x30, [sp], #0x10
- 0xfffffe000a05bc14: retabsppc 0xfffffe000a05bbe4
+ 0xfffffe000a0ef704: retabsppc 0xfffffe000a0ef6d4
```
##### `0xfffffe000a05bc18` → `0xfffffe000a0ef708` (14 → 14 instrs)
```diff
  0xfffffe000a05bc48: ldp x29, x30, [sp], #0x10
- 0xfffffe000a05bc4c: retabsppc 0xfffffe000a05bc1c
+ 0xfffffe000a0ef73c: retabsppc 0xfffffe000a0ef70c
```
##### `0xfffffe000a05bc60` → `0xfffffe000a0ef750` (15 → 15 instrs)
```diff
  0xfffffe000a05bc90: ldp x20, x19, [sp], #0x20
- 0xfffffe000a05bc94: autibsppc 0xfffffe000a05bc64
+ 0xfffffe000a0ef784: autibsppc 0xfffffe000a0ef754
```
##### `0xfffffe000a05bcc4` → `0xfffffe000a0ef7b4` (19 → 19 instrs — refs: 'IODARTMapperNub')
```diff
  0xfffffe000a05bd08: ldp x29, x30, [sp], #0x10
- 0xfffffe000a05bd0c: retabsppc 0xfffffe000a05bcc8
+ 0xfffffe000a0ef7fc: retabsppc 0xfffffe000a0ef7b8
```
##### `0xfffffe000a05bd10` → `0xfffffe000a0ef800` (27 → 27 instrs)
```diff
  0xfffffe000a05bd74: ldp x20, x19, [sp], #0x20
- 0xfffffe000a05bd78: retabsppc 0xfffffe000a05bd14
+ 0xfffffe000a0ef868: retabsppc 0xfffffe000a0ef804
```
</details>
