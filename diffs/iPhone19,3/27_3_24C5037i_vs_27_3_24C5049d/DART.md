# DART High-Level Diff: 27.3 beta (24C5037i) → 27.3 beta 2 (24C5049d)

## Kext Overview

| Kext | Status | Functions (Old → New) | Changed / Added / Removed | Strings (+/-) |
| :--- | :--- | :---: | :---: | :---: |
| `com.apple.driver.AppleGen3DART` | `changed` | `187 → 187` | `93 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.AudioSharedDARTMapperProxy` | `changed` | `158 → 157` | `87 / +0 / -1` | `+0 / -0` |
| `com.apple.driver.IODARTFamily` | `changed` | `398 → 398` | `214 / +0 / -0` | `+0 / -0` |

## `com.apple.driver.AppleGen3DART` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe0007490a20` → `0xfffffe000747ea10`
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
| `0xfffffe0008d9fc70` | `0xfffffe0008d18ec0` | `69 → 69` | `2` | — |
| `0xfffffe0008da1de4` | `0xfffffe0008d1b034` | `99 → 99` | `2` | `_interruptAction`, `AppleGen3DART`, `(%s) %s::%s: DART interrupt while dirty shutdown is in progress\…`, `(%s) %s::%s: Spurious DART/SMMU interrupt: interrupt index %d\n` |
| `0xfffffe0008da2688` | `0xfffffe0008d1b8d8` | `415 → 415` | `2` | `SMMU`, `DART`, ` after shutdown`, `_fatalException`, +28 more |
| `0xfffffe0008da3f4c` | `0xfffffe0008d1d19c` | `28 → 28` | `2` | — |
| `0xfffffe0008da76fc` | `0xfffffe0008d2094c` | `698 → 698` | `2` | `AppleHxDARTSPTM.cpp`, `"dart (%s): remapping allowed only for read-only mapping, iova %…`, `"dart (%s): map_idx oob %zu" @%s:%d`, `"dart (%s): pa %#llx len %#lx wraps around" @%s:%d`, +8 more |
| `0xfffffe0008d9c580` | `0xfffffe0008d157d0` | `19 → 19` | `1` | `AppleGen3DART` |
| `0xfffffe0008d9c5d4` | `0xfffffe0008d15824` | `14 → 14` | `1` | — |
| `0xfffffe0008d9c60c` | `0xfffffe0008d1585c` | `14 → 14` | `1` | — |
| `0xfffffe0008d9c654` | `0xfffffe0008d158a4` | `15 → 15` | `1` | — |
| `0xfffffe0008d9c6b8` | `0xfffffe0008d15908` | `19 → 19` | `1` | `AppleGen3DART` |
| `0xfffffe0008d9c704` | `0xfffffe0008d15954` | `27 → 27` | `1` | — |
| `0xfffffe0008d9c784` | `0xfffffe0008d159d4` | `23 → 23` | `1` | — |
| `0xfffffe0008d9c7e0` | `0xfffffe0008d15a30` | `23 → 23` | `1` | — |
| `0xfffffe0008d9c83c` | `0xfffffe0008d15a8c` | `539 → 539` | `1` | `start`, `AppleGen3DART`, `(%s) %s::%s: Full state capture log option ignored -- requires l…`, `dart-id`, +10 more |
| `0xfffffe0008d9d0a8` | `0xfffffe0008d162f8` | `763 → 763` | `1` | `sids`, `bypass`, `bypass-address`, `pio-granularity`, +46 more |
| `0xfffffe0008d9dc94` | `0xfffffe0008d16ee4` | `1295 → 1295` | `1` | `protection-granularity`, `vm-size`, `vm-base`, `vm-alignment`, +20 more |
| `0xfffffe0008d9f0d0` | `0xfffffe0008d18320` | `74 → 74` | `1` | `_dartSetupInstance`, ` %s completed for %s instance %d`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d9f1f8` | `0xfffffe0008d18448` | `42 → 42` | `1` | `_smmuSetup`, ` %s completed for %s`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d9f2a0` | `0xfffffe0008d184f0` | `96 → 96` | `1` | `_smmuSetupInstance`, ` %s completed for %s instance %d`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d9f420` | `0xfffffe0008d18670` | `501 → 501` | `1` | `dual-vc-llt-workaround-%d`, `filter-data-instance-%d`, `dapf-instance-%d`, `allow-dram-apf-slices-%d`, +8 more |
| `0xfffffe0008d9fc08` | `0xfffffe0008d18e58` | `26 → 26` | `1` | — |
| `0xfffffe0008d9fd84` | `0xfffffe0008d18fd4` | `65 → 65` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008d9fe88` | `0xfffffe0008d190d8` | `29 → 29` | `1` | — |
| `0xfffffe0008d9fefc` | `0xfffffe0008d1914c` | `50 → 50` | `1` | — |
| `0xfffffe0008d9ffc4` | `0xfffffe0008d19214` | `80 → 80` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008da0404` | `0xfffffe0008d19654` | `64 → 64` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008da0504` | `0xfffffe0008d19754` | `140 → 140` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008da0734` | `0xfffffe0008d19984` | `85 → 85` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008da0888` | `0xfffffe0008d19ad8` | `65 → 65` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0008da098c` | `0xfffffe0008d19bdc` | `113 → 113` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleGen3DART.cpp`, `"%s: failed to create dynamic SID %u for mapper %p: 0x%x" @%s:%d` |
| `0xfffffe0008da0b50` | `0xfffffe0008d19da0` | `142 → 142` | `1` | `AppleGen3DART.cpp`, `"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffe0008da0da4` | `0xfffffe0008d19ff4` | `35 → 35` | `1` | — |
| `0xfffffe0008da0e30` | `0xfffffe0008d1a080` | `23 → 23` | `1` | — |
| `0xfffffe0008da0e8c` | `0xfffffe0008d1a0dc` | `123 → 123` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008da1078` | `0xfffffe0008d1a2c8` | `43 → 43` | `1` | — |
| `0xfffffe0008da1124` | `0xfffffe0008d1a374` | `26 → 26` | `1` | — |
| `0xfffffe0008da118c` | `0xfffffe0008d1a3dc` | `143 → 143` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0008da1428` | `0xfffffe0008d1a678` | `176 → 176` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0008da16e8` | `0xfffffe0008d1a938` | `190 → 190` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleGen3DART.cpp`, `(%s) %s:%u: VERIFY failed`, +2 more |
| `0xfffffe0008da19e0` | `0xfffffe0008d1ac30` | `109 → 109` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0008da1b94` | `0xfffffe0008d1ade4` | `65 → 65` | `1` | — |
| `0xfffffe0008da1cb8` | `0xfffffe0008d1af08` | `75 → 75` | `1` | `%s-%d`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008da1f78` | `0xfffffe0008d1b1c8` | `62 → 62` | `1` | — |
| `0xfffffe0008da2070` | `0xfffffe0008d1b2c0` | `114 → 114` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleGen3DART.cpp`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0008da2238` | `0xfffffe0008d1b488` | `215 → 215` | `1` | `AppleGen3DART.cpp`, `"%s (%p): Segment table changed: md %p page %#x segmentRefs[%#ll…`, `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffe0008da259c` | `0xfffffe0008d1b7ec` | `59 → 59` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008da2d04` | `0xfffffe0008d1bf54` | `255 → 255` | `1` | `read`, `write`, ` after shutdown`, ` when unavailable`, +11 more |
| `0xfffffe0008da3140` | `0xfffffe0008d1c390` | `304 → 304` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008da3600` | `0xfffffe0008d1c850` | `231 → 231` | `1` | — |
| `0xfffffe0008da399c` | `0xfffffe0008d1cbec` | `55 → 55` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008da3a78` | `0xfffffe0008d1ccc8` | `55 → 55` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008da3b54` | `0xfffffe0008d1cda4` | `175 → 175` | `1` | `_handleInterrupt`, `AppleGen3DART`, `(%s) %s::%s: DART interrupt while disabled by the client\n` |
| `0xfffffe0008da3e1c` | `0xfffffe0008d1d06c` | `29 → 29` | `1` | — |
| `0xfffffe0008da3e90` | `0xfffffe0008d1d0e0` | `47 → 47` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008da3fbc` | `0xfffffe0008d1d20c` | `97 → 97` | `1` | — |
| `0xfffffe0008da4150` | `0xfffffe0008d1d3a0` | `123 → 123` | `1` | — |
| `0xfffffe0008da433c` | `0xfffffe0008d1d58c` | `86 → 86` | `1` | — |
| `0xfffffe0008da4494` | `0xfffffe0008d1d6e4` | `644 → 644` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0008da4eac` | `0xfffffe0008d1e0fc` | `170 → 170` | `1` | `/AppleGen3DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleGen3DART.cpp` |
| `0xfffffe0008da5154` | `0xfffffe0008d1e3a4` | `44 → 44` | `1` | `/AppleGen3DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| … | … | … | … | _33 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 93)</i></summary>

##### `0xfffffe0008d9fc70` → `0xfffffe0008d18ec0` (69 → 69 instrs)
```diff
  0xfffffe0008d9fcbc: ldp x22, x21, [sp], #0x30
- 0xfffffe0008d9fcc0: autibsppc 0xfffffe0008d9fc74
+ 0xfffffe0008d18f10: autibsppc 0xfffffe0008d18ec4
  0xfffffe0008d9fd74: ldp x22, x21, [sp], #0x30
- 0xfffffe0008d9fd78: retabsppc 0xfffffe0008d9fc74
+ 0xfffffe0008d18fc8: retabsppc 0xfffffe0008d18ec4
```
##### `0xfffffe0008da1de4` → `0xfffffe0008d1b034` (99 → 99 instrs — refs: '_interruptAction', 'AppleGen3DART', '(%s) %s::%s: DART interrupt while dirty shutdown is in progr')
```diff
  0xfffffe0008da1f0c: add sp, sp, #0x50
- 0xfffffe0008da1f10: retabsppc 0xfffffe0008da1de8
+ 0xfffffe0008d1b160: retabsppc 0xfffffe0008d1b038
  0xfffffe0008da1f58: add sp, sp, #0x50
- 0xfffffe0008da1f5c: autibsppc 0xfffffe0008da1de8
+ 0xfffffe0008d1b1ac: autibsppc 0xfffffe0008d1b038
```
##### `0xfffffe0008da2688` → `0xfffffe0008d1b8d8` (415 → 415 instrs — refs: 'SMMU', 'DART', ' after shutdown')
```diff
  0xfffffe0008da29b4: add sp, sp, #0xc0
- 0xfffffe0008da29b8: retabsppc 0xfffffe0008da268c
+ 0xfffffe0008d1bc08: retabsppc 0xfffffe0008d1b8dc
  0xfffffe0008da29ec: ldrsw x16, [x17, x16, lsl #2]
- 0xfffffe0008da29f0: adr x17, 0xfffffe0008da29f0
+ 0xfffffe0008d1bc40: adr x17, 0xfffffe0008d1bc40
```
##### `0xfffffe0008da3f4c` → `0xfffffe0008d1d19c` (28 → 28 instrs)
```diff
  0xfffffe0008da3fa4: ldp x20, x19, [sp], #0x20
- 0xfffffe0008da3fa8: autibsppc 0xfffffe0008da3f50
+ 0xfffffe0008d1d1f8: autibsppc 0xfffffe0008d1d1a0
  0xfffffe0008da3fb4: ldp x20, x19, [sp], #0x20
- 0xfffffe0008da3fb8: retabsppc 0xfffffe0008da3f50
+ 0xfffffe0008d1d208: retabsppc 0xfffffe0008d1d1a0
```
##### `0xfffffe0008da76fc` → `0xfffffe0008d2094c` (698 → 698 instrs — refs: 'AppleHxDARTSPTM.cpp', '"dart (%s): remapping allowed only for read-only mapping, io', '"dart (%s): map_idx oob %zu" @%s:%d')
```diff
  0xfffffe0008da7758: add sp, sp, #0x140
- 0xfffffe0008da775c: autibsppc 0xfffffe0008da7700
+ 0xfffffe0008d209ac: autibsppc 0xfffffe0008d20950
  0xfffffe0008da7828: add sp, sp, #0x140
- 0xfffffe0008da782c: retabsppc 0xfffffe0008da7700
+ 0xfffffe0008d20a7c: retabsppc 0xfffffe0008d20950
```
##### `0xfffffe0008d9c580` → `0xfffffe0008d157d0` (19 → 19 instrs — refs: 'AppleGen3DART')
```diff
  0xfffffe0008d9c5c4: ldp x29, x30, [sp], #0x10
- 0xfffffe0008d9c5c8: retabsppc 0xfffffe0008d9c584
+ 0xfffffe0008d15818: retabsppc 0xfffffe0008d157d4
```
##### `0xfffffe0008d9c5d4` → `0xfffffe0008d15824` (14 → 14 instrs)
```diff
  0xfffffe0008d9c604: ldp x29, x30, [sp], #0x10
- 0xfffffe0008d9c608: retabsppc 0xfffffe0008d9c5d8
+ 0xfffffe0008d15858: retabsppc 0xfffffe0008d15828
```
##### `0xfffffe0008d9c60c` → `0xfffffe0008d1585c` (14 → 14 instrs)
```diff
  0xfffffe0008d9c63c: ldp x29, x30, [sp], #0x10
- 0xfffffe0008d9c640: retabsppc 0xfffffe0008d9c610
+ 0xfffffe0008d15890: retabsppc 0xfffffe0008d15860
```
##### `0xfffffe0008d9c654` → `0xfffffe0008d158a4` (15 → 15 instrs)
```diff
  0xfffffe0008d9c684: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d9c688: autibsppc 0xfffffe0008d9c658
+ 0xfffffe0008d158d8: autibsppc 0xfffffe0008d158a8
```
##### `0xfffffe0008d9c6b8` → `0xfffffe0008d15908` (19 → 19 instrs — refs: 'AppleGen3DART')
```diff
  0xfffffe0008d9c6fc: ldp x29, x30, [sp], #0x10
- 0xfffffe0008d9c700: retabsppc 0xfffffe0008d9c6bc
+ 0xfffffe0008d15950: retabsppc 0xfffffe0008d1590c
```
##### `0xfffffe0008d9c704` → `0xfffffe0008d15954` (27 → 27 instrs)
```diff
  0xfffffe0008d9c768: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d9c76c: retabsppc 0xfffffe0008d9c708
+ 0xfffffe0008d159bc: retabsppc 0xfffffe0008d15958
```
##### `0xfffffe0008d9c784` → `0xfffffe0008d159d4` (23 → 23 instrs)
```diff
  0xfffffe0008d9c7d8: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d9c7dc: retabsppc 0xfffffe0008d9c788
+ 0xfffffe0008d15a2c: retabsppc 0xfffffe0008d159d8
```
##### `0xfffffe0008d9c7e0` → `0xfffffe0008d15a30` (23 → 23 instrs)
```diff
  0xfffffe0008d9c834: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d9c838: retabsppc 0xfffffe0008d9c7e4
+ 0xfffffe0008d15a88: retabsppc 0xfffffe0008d15a34
```
##### `0xfffffe0008d9c83c` → `0xfffffe0008d15a8c` (539 → 539 instrs — refs: 'start', 'AppleGen3DART', '(%s) %s::%s: Full state capture log option ignored -- requir')
```diff
  0xfffffe0008d9cfdc: ldp x28, x27, [sp], #0x60
- 0xfffffe0008d9cfe0: retabsppc 0xfffffe0008d9c840
+ 0xfffffe0008d16230: retabsppc 0xfffffe0008d15a90
```
##### `0xfffffe0008d9d0a8` → `0xfffffe0008d162f8` (763 → 763 instrs — refs: 'sids', 'bypass', 'bypass-address')
```diff
  0xfffffe0008d9dbbc: add sp, sp, #0x70
- 0xfffffe0008d9dbc0: retabsppc 0xfffffe0008d9d0ac
+ 0xfffffe0008d16e10: retabsppc 0xfffffe0008d162fc
```
##### `0xfffffe0008d9dc94` → `0xfffffe0008d16ee4` (1295 → 1295 instrs — refs: 'protection-granularity', 'vm-size', 'vm-base')
```diff
  0xfffffe0008d9ed98: add sp, sp, #0x190
- 0xfffffe0008d9ed9c: retabsppc 0xfffffe0008d9dc98
+ 0xfffffe0008d17fec: retabsppc 0xfffffe0008d16ee8
```
##### `0xfffffe0008d9f0d0` → `0xfffffe0008d18320` (74 → 74 instrs — refs: '_dartSetupInstance', ' %s completed for %s instance %d', '/AppleGen3DART.cpp')
```diff
  0xfffffe0008d9f1c0: add sp, sp, #0x50
- 0xfffffe0008d9f1c4: retabsppc 0xfffffe0008d9f0d4
+ 0xfffffe0008d18414: retabsppc 0xfffffe0008d18324
```
##### `0xfffffe0008d9f1f8` → `0xfffffe0008d18448` (42 → 42 instrs — refs: '_smmuSetup', ' %s completed for %s', '/AppleGen3DART.cpp')
```diff
  0xfffffe0008d9f274: add sp, sp, #0x30
- 0xfffffe0008d9f278: retabsppc 0xfffffe0008d9f1fc
+ 0xfffffe0008d184c8: retabsppc 0xfffffe0008d1844c
```
##### `0xfffffe0008d9f2a0` → `0xfffffe0008d184f0` (96 → 96 instrs — refs: '_smmuSetupInstance', ' %s completed for %s instance %d', '/AppleGen3DART.cpp')
```diff
  0xfffffe0008d9f3dc: add sp, sp, #0x60
- 0xfffffe0008d9f3e0: retabsppc 0xfffffe0008d9f2a4
+ 0xfffffe0008d18630: retabsppc 0xfffffe0008d184f4
```
##### `0xfffffe0008d9f420` → `0xfffffe0008d18670` (501 → 501 instrs — refs: 'dual-vc-llt-workaround-%d', 'filter-data-instance-%d', 'dapf-instance-%d')
```diff
  0xfffffe0008d9fabc: ldp x28, x27, [sp], #0x60
- 0xfffffe0008d9fac0: retabsppc 0xfffffe0008d9f424
+ 0xfffffe0008d18d10: retabsppc 0xfffffe0008d18674
```
##### `0xfffffe0008d9fc08` → `0xfffffe0008d18e58` (26 → 26 instrs)
```diff
  0xfffffe0008d9fc64: ldp x22, x21, [sp], #0x30
- 0xfffffe0008d9fc68: autibsppc 0xfffffe0008d9fc08
+ 0xfffffe0008d18eb8: autibsppc 0xfffffe0008d18e58
```
##### `0xfffffe0008d9fd84` → `0xfffffe0008d18fd4` (65 → 65 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008d9fe50: add sp, sp, #0x50
- 0xfffffe0008d9fe54: retabsppc 0xfffffe0008d9fd88
+ 0xfffffe0008d190a4: retabsppc 0xfffffe0008d18fd8
```
##### `0xfffffe0008d9fe88` → `0xfffffe0008d190d8` (29 → 29 instrs)
```diff
  0xfffffe0008d9fef4: ldp x22, x21, [sp], #0x30
- 0xfffffe0008d9fef8: retabsppc 0xfffffe0008d9fe8c
+ 0xfffffe0008d19148: retabsppc 0xfffffe0008d190dc
```
##### `0xfffffe0008d9fefc` → `0xfffffe0008d1914c` (50 → 50 instrs)
```diff
  0xfffffe0008d9ffbc: ldp x20, x19, [sp], #0x20
- 0xfffffe0008d9ffc0: retabsppc 0xfffffe0008d9ff00
+ 0xfffffe0008d19210: retabsppc 0xfffffe0008d19150
```
##### `0xfffffe0008d9ffc4` → `0xfffffe0008d19214` (80 → 80 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008da00d8: add sp, sp, #0x50
- 0xfffffe0008da00dc: retabsppc 0xfffffe0008d9ffc8
+ 0xfffffe0008d1932c: retabsppc 0xfffffe0008d19218
```
##### `0xfffffe0008da0404` → `0xfffffe0008d19654` (64 → 64 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008da04c0: add sp, sp, #0x60
- 0xfffffe0008da04c4: retabsppc 0xfffffe0008da0408
+ 0xfffffe0008d19714: retabsppc 0xfffffe0008d19658
```
##### `0xfffffe0008da0504` → `0xfffffe0008d19754` (140 → 140 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008da06fc: add sp, sp, #0x60
- 0xfffffe0008da0700: retabsppc 0xfffffe0008da0508
+ 0xfffffe0008d19950: retabsppc 0xfffffe0008d19758
```
##### `0xfffffe0008da0734` → `0xfffffe0008d19984` (85 → 85 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008da085c: add sp, sp, #0x60
- 0xfffffe0008da0860: retabsppc 0xfffffe0008da0738
+ 0xfffffe0008d19ab0: retabsppc 0xfffffe0008d19988
```
##### `0xfffffe0008da0888` → `0xfffffe0008d19ad8` (65 → 65 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0008da0930: add sp, sp, #0x50
- 0xfffffe0008da0934: retabsppc 0xfffffe0008da088c
+ 0xfffffe0008d19b84: retabsppc 0xfffffe0008d19adc
```
##### `0xfffffe0008da098c` → `0xfffffe0008d19bdc` (113 → 113 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleGen3DART.cpp')
```diff
  0xfffffe0008da0ad8: add sp, sp, #0x60
- 0xfffffe0008da0adc: retabsppc 0xfffffe0008da0990
+ 0xfffffe0008d19d2c: retabsppc 0xfffffe0008d19be0
```
##### `0xfffffe0008da0b50` → `0xfffffe0008d19da0` (142 → 142 instrs — refs: 'AppleGen3DART.cpp', '"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d', '/AppleGen3DART.cpp')
```diff
  0xfffffe0008da0d34: add sp, sp, #0x70
- 0xfffffe0008da0d38: retabsppc 0xfffffe0008da0b54
+ 0xfffffe0008d19f88: retabsppc 0xfffffe0008d19da4
```
##### `0xfffffe0008da0da4` → `0xfffffe0008d19ff4` (35 → 35 instrs)
```diff
  0xfffffe0008da0e28: ldp x20, x19, [sp], #0x20
- 0xfffffe0008da0e2c: retabsppc 0xfffffe0008da0da8
+ 0xfffffe0008d1a07c: retabsppc 0xfffffe0008d19ff8
```
##### `0xfffffe0008da0e30` → `0xfffffe0008d1a080` (23 → 23 instrs)
```diff
  0xfffffe0008da0e80: ldp x22, x21, [sp], #0x30
- 0xfffffe0008da0e84: autibsppc 0xfffffe0008da0e34
+ 0xfffffe0008d1a0d4: autibsppc 0xfffffe0008d1a084
```
##### `0xfffffe0008da0e8c` → `0xfffffe0008d1a0dc` (123 → 123 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0008da104c: add sp, sp, #0x50
- 0xfffffe0008da1050: retabsppc 0xfffffe0008da0e90
+ 0xfffffe0008d1a2a0: retabsppc 0xfffffe0008d1a0e0
```
##### `0xfffffe0008da1078` → `0xfffffe0008d1a2c8` (43 → 43 instrs)
```diff
  0xfffffe0008da111c: ldp x24, x23, [sp], #0x40
- 0xfffffe0008da1120: retabsppc 0xfffffe0008da107c
+ 0xfffffe0008d1a370: retabsppc 0xfffffe0008d1a2cc
```
##### `0xfffffe0008da1124` → `0xfffffe0008d1a374` (26 → 26 instrs)
```diff
  0xfffffe0008da1178: ldp x20, x19, [sp], #0x20
- 0xfffffe0008da117c: autibsppc 0xfffffe0008da1128
+ 0xfffffe0008d1a3cc: autibsppc 0xfffffe0008d1a378
```
##### `0xfffffe0008da118c` → `0xfffffe0008d1a3dc` (143 → 143 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0008da1344: add sp, sp, #0x90
- 0xfffffe0008da1348: retabsppc 0xfffffe0008da1190
+ 0xfffffe0008d1a598: retabsppc 0xfffffe0008d1a3e0
```
##### `0xfffffe0008da1428` → `0xfffffe0008d1a678` (176 → 176 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0008da1640: add sp, sp, #0xa0
- 0xfffffe0008da1644: retabsppc 0xfffffe0008da142c
+ 0xfffffe0008d1a894: retabsppc 0xfffffe0008d1a67c
```
##### `0xfffffe0008da16e8` → `0xfffffe0008d1a938` (190 → 190 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleGen3DART.cpp')
```diff
  0xfffffe0008da18e0: add sp, sp, #0xd0
- 0xfffffe0008da18e4: retabsppc 0xfffffe0008da16ec
+ 0xfffffe0008d1ab34: retabsppc 0xfffffe0008d1a93c
```
##### `0xfffffe0008da19e0` → `0xfffffe0008d1ac30` (109 → 109 instrs — refs: '/AppleGen3DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0008da1b1c: add sp, sp, #0x60
- 0xfffffe0008da1b20: retabsppc 0xfffffe0008da19e4
+ 0xfffffe0008d1ad70: retabsppc 0xfffffe0008d1ac34
```
</details>

## `com.apple.driver.AudioSharedDARTMapperProxy` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe0007dc82c0` → `0xfffffe0007db87a0`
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
| `0xfffffe000a9f6d64` | `0xfffffe000a97658c` | `285 → 279` | `107` | — |
| `0xfffffe000a9f4164` | `0xfffffe000a9739f4` | `208 → 202` | `106` | — |
| `0xfffffe000a9f741c` | `0xfffffe000a976c08` | `90 → 151` | `61` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a9f77c8` | `0xfffffe000a977084` | `89 → 150` | `61` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a9f71d8` | `0xfffffe000a9769e8` | `145 → 136` | `30` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9f7590` | `0xfffffe000a976e70` | `142 → 133` | `30` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9f4d38` | `0xfffffe000a9745b0` | `407 → 401` | `27` | — |
| `0xfffffe000a9f6110` | `0xfffffe000a975970` | `151 → 144` | `16` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9f636c` | `0xfffffe000a975bb0` | `170 → 163` | `13` | — |
| `0xfffffe000a9f4b68` | `0xfffffe000a9743e0` | `22 → 22` | `5` | — |
| `0xfffffe000a9f4bc0` | `0xfffffe000a974438` | `29 → 29` | `5` | — |
| `0xfffffe000a9f4c7c` | `0xfffffe000a9744f4` | `47 → 47` | `5` | — |
| `0xfffffe000a9f5b78` | `0xfffffe000a9753d8` | `139 → 139` | `5` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9f7b9c` | `0xfffffe000a97754c` | `102 → 102` | `5` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9f5da4` | `0xfffffe000a975604` | `152 → 152` | `2` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a9f6974` | `0xfffffe000a97619c` | `93 → 93` | `2` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9f7d34` | `0xfffffe000a9776e4` | `101 → 101` | `2` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a9f2d20` | `0xfffffe000a9725b0` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a9f2d74` | `0xfffffe000a972604` | `15 → 15` | `1` | — |
| `0xfffffe000a9f2db0` | `0xfffffe000a972640` | `15 → 15` | `1` | — |
| `0xfffffe000a9f2dec` | `0xfffffe000a97267c` | `38 → 38` | `1` | — |
| `0xfffffe000a9f2e84` | `0xfffffe000a972714` | `38 → 38` | `1` | — |
| `0xfffffe000a9f2f1c` | `0xfffffe000a9727ac` | `15 → 15` | `1` | — |
| `0xfffffe000a9f2f80` | `0xfffffe000a972810` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a9f2fcc` | `0xfffffe000a97285c` | `28 → 28` | `1` | — |
| `0xfffffe000a9f3050` | `0xfffffe000a9728e0` | `24 → 24` | `1` | — |
| `0xfffffe000a9f30b0` | `0xfffffe000a972940` | `24 → 24` | `1` | — |
| `0xfffffe000a9f3110` | `0xfffffe000a9729a0` | `156 → 156` | `1` | — |
| `0xfffffe000a9f3380` | `0xfffffe000a972c10` | `56 → 56` | `1` | — |
| `0xfffffe000a9f3460` | `0xfffffe000a972cf0` | `106 → 106` | `1` | — |
| `0xfffffe000a9f3608` | `0xfffffe000a972e98` | `21 → 21` | `1` | — |
| `0xfffffe000a9f3680` | `0xfffffe000a972f10` | `21 → 21` | `1` | — |
| `0xfffffe000a9f36d4` | `0xfffffe000a972f64` | `18 → 18` | `1` | — |
| `0xfffffe000a9f371c` | `0xfffffe000a972fac` | `15 → 15` | `1` | — |
| `0xfffffe000a9f3760` | `0xfffffe000a972ff0` | `21 → 21` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a9f37c4` | `0xfffffe000a973054` | `7 → 7` | `1` | `/Library/Caches/com.apple.xbs/3C673598-3FEA-4BC4-8B07-1A4970AAF8…`, `/Library/Caches/com.apple.xbs/86B9E49E-EFB2-46FD-94DF-72AE05725D…` |
| `0xfffffe000a9f3810` | `0xfffffe000a9730a0` | `51 → 51` | `1` | — |
| `0xfffffe000a9f38dc` | `0xfffffe000a97316c` | `65 → 65` | `1` | — |
| `0xfffffe000a9f3dcc` | `0xfffffe000a97365c` | `230 → 230` | `1` | — |
| `0xfffffe000a9f44a4` | `0xfffffe000a973d1c` | `13 → 13` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9f44d8` | `0xfffffe000a973d50` | `210 → 210` | `1` | — |
| `0xfffffe000a9f4820` | `0xfffffe000a974098` | `210 → 210` | `1` | — |
| `0xfffffe000a9f4c50` | `0xfffffe000a9744c8` | `11 → 11` | `1` | — |
| `0xfffffe000a9f5394` | `0xfffffe000a974bf4` | `174 → 174` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9f564c` | `0xfffffe000a974eac` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9f58dc` | `0xfffffe000a97513c` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9f6620` | `0xfffffe000a975e48` | `95 → 95` | `1` | — |
| `0xfffffe000a9f679c` | `0xfffffe000a975fc4` | `115 → 115` | `1` | — |
| `0xfffffe000a9f6ae8` | `0xfffffe000a976310` | `102 → 102` | `1` | — |
| `0xfffffe000a9f6c80` | `0xfffffe000a9764a8` | `57 → 57` | `1` | — |
| `0xfffffe000a9f7938` | `0xfffffe000a9772e8` | `64 → 64` | `1` | — |
| `0xfffffe000a9f7a38` | `0xfffffe000a9773e8` | `89 → 89` | `1` | — |
| `0xfffffe000a9f80f8` | `0xfffffe000a977964` | `26 → 26` | `1` | `started` |
| `0xfffffe000a9f8160` | `0xfffffe000a9779cc` | `24 → 24` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a9f81c0` | `0xfffffe000a977a2c` | `25 → 25` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a9f8224` | `0xfffffe000a977a90` | `26 → 26` | `1` | `!((mExclaveCommsEndpoint) == nullptr)` |
| `0xfffffe000a9f828c` | `0xfffffe000a977af8` | `26 → 26` | `1` | `!((mWorkLoop) == nullptr)` |
| `0xfffffe000a9f82f4` | `0xfffffe000a977b60` | `26 → 26` | `1` | `!((provider) == nullptr)` |
| `0xfffffe000a9f835c` | `0xfffffe000a977bc8` | `26 → 26` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a9f83c4` | `0xfffffe000a977c30` | `26 → 26` | `1` | `ret = ret == 0 ` |
| … | … | … | … | _27 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 87)</i></summary>

##### `0xfffffe000a9f6d64` → `0xfffffe000a97658c` (285 → 279 instrs)
```diff
  0xfffffe000a9f6dd8: mov x20, x0
- 0xfffffe000a9f6ddc: cbnz w0, 0xfffffe000a9f719c
+ 0xfffffe000a976604: cbnz w0, 0xfffffe000a9769ac
  0xfffffe000a9f6e10: ldr w8, [sp]
- 0xfffffe000a9f6e14: mov w9, #0x7472
+ 0xfffffe000a97663c: mov w9, #0x6168
  0xfffffe000a9f6e1c: cmp w8, w9
- 0xfffffe000a9f6e20: b.gt 0xfffffe000a9f6e80
- 0xfffffe000a9f6e24: mov w9, #0x6b43
+ 0xfffffe000a976648: b.le 0xfffffe000a9766b0
+ 0xfffffe000a97664c: mov w9, #0x736f
+ 0xfffffe000a976650: movk w9, #0x7364, lsl #16
+ 0xfffffe000a976654: cmp w8, w9
+ 0xfffffe000a976658: b.le 0xfffffe000a97675c
+ 0xfffffe000a97665c: mov w9, #0x6460
+ 0xfffffe000a976660: movk w9, #0x736e, lsl #16
+ 0xfffffe000a976664: cmp w8, w9
+ 0xfffffe000a976668: b.le 0xfffffe000a97681c
+ 0xfffffe000a97666c: mov w9, #0x7663
+ 0xfffffe000a976670: movk w9, #0x7370, lsl #16
+ 0xfffffe000a976674: cmp w8, w9
+ 0xfffffe000a976678: b.gt 0xfffffe000a97693c
+ 0xfffffe000a97667c: mov w9, #0x94bc
+ 0xfffffe000a976680: movk w9, #0x8c8f, lsl #16
+ 0xfffffe000a976684: add w9, w8, w9
+ 0xfffffe000a976688: cmp w9, #0xe
+ 0xfffffe000a97668c: b.hi 0xfffffe000a9766a4
+ 0xfffffe000a976690: mov w10, #0x1
+ 0xfffffe000a976694: lsl w9, w10, w9
+ 0xfffffe000a976698: mov w10, #0x4801
+ 0xfffffe000a97669c: tst w9, w10
+ 0xfffffe000a9766a0: b.ne 0xfffffe000a97695c
+ 0xfffffe000a9766a4: mov w9, #0x6461
+ 0xfffffe000a9766a8: movk w9, #0x736e, lsl #16
+ 0xfffffe000a9766ac: b 0xfffffe000a976954
+ 0xfffffe000a9766b0: mov w9, #0x636a
  0xfffffe000a9f6e2c: cmp w8, w9
- 0xfffffe000a9f6e30: b.gt 0xfffffe000a9f6edc
+ 0xfffffe000a9766bc: b.gt 0xfffffe000a976714
  0xfffffe000a9f6e3c: cmp w8, w9
- 0xfffffe000a9f6e40: b.le 0xfffffe000a9f6f74
- 0xfffffe000a9f6e44: mov w9, #0x7467
- 0xfffffe000a9f6e48: movk w9, #0x6578, lsl #16
- 0xfffffe000a9f6e4c: cmp w8, w9
- 0xfffffe000a9f6e50: b.gt 0xfffffe000a9f7060
- 0xfffffe000a9f6e54: mov w9, #0x7078
- 0xfffffe000a9f6e58: movk w9, #0x6164, lsl #16
- 0xfffffe000a9f6e5c: cmp w8, w9
- 0xfffffe000a9f6e60: b.eq 0xfffffe000a9f714c
- 0xfffffe000a9f6e64: mov w9, #0x744f
- 0xfffffe000a9f6e68: movk w9, #0x616c, lsl #16
- 0xfffffe000a9f6e6c: cmp w8, w9
- 0xfffffe000a9f6e70: b.eq 0xfffffe000a9f714c
- 0xfffffe000a9f6e74: mov w9, #0x6820
- 0xfffffe000a9f6e78: movk w9, #0x6170, lsl #16
- 0xfffffe000a9f6e7c: b 0xfffffe000a9f7144
- 0xfffffe000a9f6e80: mov w9, #0x7268
- 0xfffffe000a9f6e84: movk w9, #0x7369, lsl #16
- 0xfffffe000a9f6e88: cmp w8, w9
- 0xfffffe000a9f6e8c: b.gt 0xfffffe000a9f6f28
- 0xfffffe000a9f6e90: mov w9, #0x7262
- 0xfffffe000a9f6e94: movk w9, #0x7065, lsl #16
- 0xfffffe000a9f6e98: cmp w8, w9
- 0xfffffe000a9f6e9c: b.le 0xfffffe000a9f6fb8
- 0xfffffe000a9f6ea0: mov w9, #0x736f
- 0xfffffe000a9f6ea4: movk w9, #0x7364, lsl #16
- 0xfffffe000a9f6ea8: cmp w8, w9
- 0xfffffe000a9f6eac: b.gt 0xfffffe000a9f708c
- 0xfffffe000a9f6eb0: mov w9, #0x7263
- 0xfffffe000a9f6eb4: movk w9, #0x7065, lsl #16
- 0xfffffe000a9f6eb8: cmp w8, w9
- 0xfffffe000a9f6ebc: b.eq 0xfffffe000a9f714c
- 0xfffffe000a9f6ec0: mov w9, #0x6376
- 0xfffffe000a9f6ec4: movk w9, #0x7265, lsl #16
- 0xfffffe000a9f6ec8: cmp w8, w9
- 0xfffffe000a9f6ecc: b.eq 0xfffffe000a9f714c
- 0xfffffe000a9f6ed0: mov w9, #0x6641
- 0xfffffe000a9f6ed4: movk w9, #0x7265, lsl #16
- 0xfffffe000a9f6ed8: b 0xfffffe000a9f7144
- 0xfffffe000a9f6edc: mov w9, #0x7472
- 0xfffffe000a9f6ee0: movk w9, #0x6870, lsl #16
- 0xfffffe000a9f6ee4: cmp w8, w9
- 0xfffffe000a9f6ee8: b.le 0xfffffe000a9f6ff4
- 0xfffffe000a9f6eec: mov w9, #0x6143
- 0xfffffe000a9f6ef0: movk w9, #0x6c70, lsl #16
- 0xfffffe000a9f6ef4: cmp w8, w9
- 0xfffffe000a9f6ef8: b.gt 0xfffffe000a9f70b8
- 0xfffffe000a9f6efc: mov w9, #0x7473
- 0xfffffe000a9f6f00: movk w9, #0x6870, lsl #16
- 0xfffffe000a9f6f04: cmp w8, w9
- 0xfffffe000a9f6f08: b.eq 0xfffffe000a9f714c
- 0xfffffe000a9f6f0c: mov w9, #0x6920
- 0xfffffe000a9f6f10: movk w9, #0x6c61, lsl #16
- 0xfffffe000a9f6f14: cmp w8, w9
- 0xfffffe000a9f6f18: b.eq 0xfffffe000a9f714c
- 0xfffffe000a9f6f1c: mov w9, #0x6f70
- 0xfffffe000a9f6f20: movk w9, #0x6c6f, lsl #16
- 0xfffffe000a9f6f24: b 0xfffffe000a9f7144
- 0xfffffe000a9f6f28: mov w9, #0x7663
- 0xfffffe000a9f6f2c: movk w9, #0x7370, lsl #16
- 0xfffffe000a9f6f30: cmp w8, w9
- 0xfffffe000a9f6f34: b.gt 0xfffffe000a9f7030
- 0xfffffe000a9f6f38: mov w9, #0x6b43
- 0xfffffe000a9f6f3c: movk w9, #0x7370, lsl #16
- 0xfffffe000a9f6f40: cmp w8, w9
- 0xfffffe000a9f6f44: b.gt 0xfffffe000a9f70e4
- 0xfffffe000a9f6f48: mov w9, #0x7269
- 0xfffffe000a9f6f4c: movk w9, #0x7369, lsl #16
- 0xfffffe000a9f6f50: cmp w8, w9
- 0xfffffe000a9f6f54: b.eq 0xfffffe000a9f714c
- 0xfffffe000a9f6f58: mov w9, #0x6c62
- 0xfffffe000a9f6f5c: movk w9, #0x736c, lsl #16
- 0xfffffe000a9f6f60: cmp w8, w9
- 0xfffffe000a9f6f64: b.eq 0xfffffe000a9f714c
- 0xfffffe000a9f6f68: mov w9, #0x6461
- 0xfffffe000a9f6f6c: movk w9, #0x736e, lsl #16
- 0xfffffe000a9f6f70: b 0xfffffe000a9f7144
+ 0xfffffe000a9766cc: b.gt 0xfffffe000a9767a8
  ... (107 changed ops total, truncated)
```
##### `0xfffffe000a9f4164` → `0xfffffe000a9739f4` (208 → 202 instrs)
```diff
  0xfffffe000a9f4164: bti c
- 0xfffffe000a9f4168: mov w8, #0x7472
+ 0xfffffe000a9739f8: mov w8, #0x6168
  0xfffffe000a9f4170: cmp w1, w8
- 0xfffffe000a9f4174: b.gt 0xfffffe000a9f41d4
- 0xfffffe000a9f4178: mov w8, #0x6b43
+ 0xfffffe000a973a04: b.le 0xfffffe000a973a6c
+ 0xfffffe000a973a08: mov w8, #0x736f
+ 0xfffffe000a973a0c: movk w8, #0x7364, lsl #16
+ 0xfffffe000a973a10: cmp w1, w8
+ 0xfffffe000a973a14: b.le 0xfffffe000a973b18
+ 0xfffffe000a973a18: mov w8, #0x6460
+ 0xfffffe000a973a1c: movk w8, #0x736e, lsl #16
+ 0xfffffe000a973a20: cmp w1, w8
+ 0xfffffe000a973a24: b.le 0xfffffe000a973bd8
+ 0xfffffe000a973a28: mov w8, #0x7663
+ 0xfffffe000a973a2c: movk w8, #0x7370, lsl #16
+ 0xfffffe000a973a30: cmp w1, w8
+ 0xfffffe000a973a34: b.gt 0xfffffe000a973cf8
+ 0xfffffe000a973a38: mov w8, #0x94bc
+ 0xfffffe000a973a3c: movk w8, #0x8c8f, lsl #16
+ 0xfffffe000a973a40: add w8, w1, w8
+ 0xfffffe000a973a44: cmp w8, #0xe
+ 0xfffffe000a973a48: b.hi 0xfffffe000a973a60
+ 0xfffffe000a973a4c: mov w9, #0x1
+ 0xfffffe000a973a50: lsl w8, w9, w8
+ 0xfffffe000a973a54: mov w9, #0x4801
+ 0xfffffe000a973a58: tst w8, w9
+ 0xfffffe000a973a5c: b.ne 0xfffffe000a973d18
+ 0xfffffe000a973a60: mov w8, #0x6461
+ 0xfffffe000a973a64: movk w8, #0x736e, lsl #16
+ 0xfffffe000a973a68: b 0xfffffe000a973d10
+ 0xfffffe000a973a6c: mov w8, #0x636a
  0xfffffe000a9f4180: cmp w1, w8
- 0xfffffe000a9f4184: b.gt 0xfffffe000a9f4230
+ 0xfffffe000a973a78: b.gt 0xfffffe000a973ad0
  0xfffffe000a9f4190: cmp w1, w8
- 0xfffffe000a9f4194: b.le 0xfffffe000a9f42c8
- 0xfffffe000a9f4198: mov w8, #0x7467
- 0xfffffe000a9f419c: movk w8, #0x6578, lsl #16
- 0xfffffe000a9f41a0: cmp w1, w8
- 0xfffffe000a9f41a4: b.gt 0xfffffe000a9f43b4
- 0xfffffe000a9f41a8: mov w8, #0x7078
- 0xfffffe000a9f41ac: movk w8, #0x6164, lsl #16
- 0xfffffe000a9f41b0: cmp w1, w8
- 0xfffffe000a9f41b4: b.eq 0xfffffe000a9f44a0
- 0xfffffe000a9f41b8: mov w8, #0x744f
- 0xfffffe000a9f41bc: movk w8, #0x616c, lsl #16
- 0xfffffe000a9f41c0: cmp w1, w8
- 0xfffffe000a9f41c4: b.eq 0xfffffe000a9f44a0
- 0xfffffe000a9f41c8: mov w8, #0x6820
- 0xfffffe000a9f41cc: movk w8, #0x6170, lsl #16
- 0xfffffe000a9f41d0: b 0xfffffe000a9f4498
- 0xfffffe000a9f41d4: mov w8, #0x7268
- 0xfffffe000a9f41d8: movk w8, #0x7369, lsl #16
- 0xfffffe000a9f41dc: cmp w1, w8
- 0xfffffe000a9f41e0: b.gt 0xfffffe000a9f427c
- 0xfffffe000a9f41e4: mov w8, #0x7262
- 0xfffffe000a9f41e8: movk w8, #0x7065, lsl #16
- 0xfffffe000a9f41ec: cmp w1, w8
- 0xfffffe000a9f41f0: b.le 0xfffffe000a9f430c
- 0xfffffe000a9f41f4: mov w8, #0x736f
- 0xfffffe000a9f41f8: movk w8, #0x7364, lsl #16
- 0xfffffe000a9f41fc: cmp w1, w8
- 0xfffffe000a9f4200: b.gt 0xfffffe000a9f43e0
- 0xfffffe000a9f4204: mov w8, #0x7263
- 0xfffffe000a9f4208: movk w8, #0x7065, lsl #16
- 0xfffffe000a9f420c: cmp w1, w8
- 0xfffffe000a9f4210: b.eq 0xfffffe000a9f44a0
- 0xfffffe000a9f4214: mov w8, #0x6376
- 0xfffffe000a9f4218: movk w8, #0x7265, lsl #16
- 0xfffffe000a9f421c: cmp w1, w8
- 0xfffffe000a9f4220: b.eq 0xfffffe000a9f44a0
- 0xfffffe000a9f4224: mov w8, #0x6641
- 0xfffffe000a9f4228: movk w8, #0x7265, lsl #16
- 0xfffffe000a9f422c: b 0xfffffe000a9f4498
- 0xfffffe000a9f4230: mov w8, #0x7472
- 0xfffffe000a9f4234: movk w8, #0x6870, lsl #16
- 0xfffffe000a9f4238: cmp w1, w8
- 0xfffffe000a9f423c: b.le 0xfffffe000a9f4348
- 0xfffffe000a9f4240: mov w8, #0x6143
- 0xfffffe000a9f4244: movk w8, #0x6c70, lsl #16
- 0xfffffe000a9f4248: cmp w1, w8
- 0xfffffe000a9f424c: b.gt 0xfffffe000a9f440c
- 0xfffffe000a9f4250: mov w8, #0x7473
- 0xfffffe000a9f4254: movk w8, #0x6870, lsl #16
- 0xfffffe000a9f4258: cmp w1, w8
- 0xfffffe000a9f425c: b.eq 0xfffffe000a9f44a0
- 0xfffffe000a9f4260: mov w8, #0x6920
- 0xfffffe000a9f4264: movk w8, #0x6c61, lsl #16
- 0xfffffe000a9f4268: cmp w1, w8
- 0xfffffe000a9f426c: b.eq 0xfffffe000a9f44a0
- 0xfffffe000a9f4270: mov w8, #0x6f70
- 0xfffffe000a9f4274: movk w8, #0x6c6f, lsl #16
- 0xfffffe000a9f4278: b 0xfffffe000a9f4498
- 0xfffffe000a9f427c: mov w8, #0x7663
- 0xfffffe000a9f4280: movk w8, #0x7370, lsl #16
- 0xfffffe000a9f4284: cmp w1, w8
- 0xfffffe000a9f4288: b.gt 0xfffffe000a9f4384
- 0xfffffe000a9f428c: mov w8, #0x6b43
- 0xfffffe000a9f4290: movk w8, #0x7370, lsl #16
- 0xfffffe000a9f4294: cmp w1, w8
- 0xfffffe000a9f4298: b.gt 0xfffffe000a9f4438
- 0xfffffe000a9f429c: mov w8, #0x7269
- 0xfffffe000a9f42a0: movk w8, #0x7369, lsl #16
- 0xfffffe000a9f42a4: cmp w1, w8
- 0xfffffe000a9f42a8: b.eq 0xfffffe000a9f44a0
- 0xfffffe000a9f42ac: mov w8, #0x6c62
- 0xfffffe000a9f42b0: movk w8, #0x736c, lsl #16
- 0xfffffe000a9f42b4: cmp w1, w8
- 0xfffffe000a9f42b8: b.eq 0xfffffe000a9f44a0
- 0xfffffe000a9f42bc: mov w8, #0x6461
- 0xfffffe000a9f42c0: movk w8, #0x736e, lsl #16
- 0xfffffe000a9f42c4: b 0xfffffe000a9f4498
+ 0xfffffe000a973a88: b.gt 0xfffffe000a973b64
  ... (106 changed ops total, truncated)
```
##### `0xfffffe000a9f741c` → `0xfffffe000a976c08` (90 → 151 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffe000a9f7490: mov x20, x0
- 0xfffffe000a9f7494: cbnz w0, 0xfffffe000a9f7530
+ 0xfffffe000a976c80: cbnz w0, 0xfffffe000a976e08
  0xfffffe000a9f74dc: bl 0xfffffe000a9f8aec
+ 0xfffffe000a976ccc: str wzr, [sp, #0x20]
  0xfffffe000a9f74e0: add x0, sp, #0x60
- 0xfffffe000a9f74e4: add x1, x21, #0x14
+ 0xfffffe000a976cd4: add x1, sp, #0x20
  0xfffffe000a9f74e8: bl 0xfffffe000a9f7ec8
+ 0xfffffe000a976cdc: ldr w8, [sp, #0x20]
+ 0xfffffe000a976ce0: mov w9, #0x4c52
+ 0xfffffe000a976ce4: movk w9, #0x6164, lsl #16
+ 0xfffffe000a976ce8: cmp w8, w9
+ 0xfffffe000a976cec: b.gt 0xfffffe000a976d30
+ 0xfffffe000a976cf0: mov w9, #0x424d
+ 0xfffffe000a976cf4: movk w9, #0x6164, lsl #16
+ 0xfffffe000a976cf8: cmp w8, w9
+ 0xfffffe000a976cfc: b.gt 0xfffffe000a976d74
+ 0xfffffe000a976d00: mov w9, #0x9cac
+ 0xfffffe000a976d04: movk w9, #0x9e9c, lsl #16
+ 0xfffffe000a976d08: add w9, w8, w9
+ 0xfffffe000a976d0c: cmp w9, #0x2
+ 0xfffffe000a976d10: b.lo 0xfffffe000a976dc0
+ 0xfffffe000a976d14: mov w9, #0x8fac
+ 0xfffffe000a976d18: movk w9, #0x9e9c, lsl #16
+ 0xfffffe000a976d1c: add w9, w8, w9
+ 0xfffffe000a976d20: cmp w9, #0x2
+ 0xfffffe000a976d24: b.lo 0xfffffe000a976dc0
+ 0xfffffe000a976d28: cbz w8, 0xfffffe000a976dc0
+ 0xfffffe000a976d2c: b 0xfffffe000a976e5c
+ 0xfffffe000a976d30: mov w9, #0x7053
+ 0xfffffe000a976d34: movk w9, #0x616f, lsl #16
+ 0xfffffe000a976d38: cmp w8, w9
+ 0xfffffe000a976d3c: b.le 0xfffffe000a976d9c
+ 0xfffffe000a976d40: mov w9, #0x8fac
+ 0xfffffe000a976d44: movk w9, #0x9e90, lsl #16
+ 0xfffffe000a976d48: add w9, w8, w9
+ 0xfffffe000a976d4c: cmp w9, #0x2
+ 0xfffffe000a976d50: b.lo 0xfffffe000a976dc0
+ 0xfffffe000a976d54: mov w9, #0x8bac
+ 0xfffffe000a976d58: movk w9, #0x96bd, lsl #16
+ 0xfffffe000a976d5c: add w9, w8, w9
+ 0xfffffe000a976d60: cmp w9, #0x2
+ 0xfffffe000a976d64: b.lo 0xfffffe000a976dc0
+ 0xfffffe000a976d68: mov w9, #0x5641
+ 0xfffffe000a976d6c: movk w9, #0x6c63, lsl #16
+ 0xfffffe000a976d70: b 0xfffffe000a976db8
+ 0xfffffe000a976d74: mov w9, #0x424e
+ 0xfffffe000a976d78: movk w9, #0x6164, lsl #16
+ 0xfffffe000a976d7c: cmp w8, w9
+ 0xfffffe000a976d80: b.eq 0xfffffe000a976dc0
+ 0xfffffe000a976d84: mov w9, #0x4253
+ 0xfffffe000a976d88: movk w9, #0x6164, lsl #16
+ 0xfffffe000a976d8c: cmp w8, w9
+ 0xfffffe000a976d90: b.eq 0xfffffe000a976dc0
+ 0xfffffe000a976d94: mov w9, #0x4c4e
+ 0xfffffe000a976d98: b 0xfffffe000a976db4
+ 0xfffffe000a976d9c: mov w9, #0xcdac
+ 0xfffffe000a976da0: movk w9, #0x9e90, lsl #16
+ 0xfffffe000a976da4: add w9, w8, w9
+ 0xfffffe000a976da8: cmp w9, #0x2
+ 0xfffffe000a976dac: b.lo 0xfffffe000a976dc0
+ 0xfffffe000a976db0: mov w9, #0x4c53
+ 0xfffffe000a976db4: movk w9, #0x6164, lsl #16
+ 0xfffffe000a976db8: cmp w8, w9
+ 0xfffffe000a976dbc: b.ne 0xfffffe000a976e5c
+ 0xfffffe000a976dc0: str w8, [sp, #0x54]
  ... (61 changed ops total, truncated)
```
##### `0xfffffe000a9f77c8` → `0xfffffe000a977084` (89 → 150 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffe000a9f783c: mov x20, x0
- 0xfffffe000a9f7840: cbnz w0, 0xfffffe000a9f78d8
+ 0xfffffe000a9770fc: cbnz w0, 0xfffffe000a977280
  0xfffffe000a9f787c: bl 0xfffffe000a9f8aec
+ 0xfffffe000a97713c: str wzr, [sp, #0x20]
  0xfffffe000a9f7880: add x0, sp, #0x50
- 0xfffffe000a9f7884: add x1, x21, #0xc
+ 0xfffffe000a977144: add x1, sp, #0x20
  0xfffffe000a9f7888: bl 0xfffffe000a9f7ec8
+ 0xfffffe000a97714c: ldr w8, [sp, #0x20]
+ 0xfffffe000a977150: mov w9, #0x4c52
+ 0xfffffe000a977154: movk w9, #0x6164, lsl #16
+ 0xfffffe000a977158: cmp w8, w9
+ 0xfffffe000a97715c: b.gt 0xfffffe000a9771a0
+ 0xfffffe000a977160: mov w9, #0x424d
+ 0xfffffe000a977164: movk w9, #0x6164, lsl #16
+ 0xfffffe000a977168: cmp w8, w9
+ 0xfffffe000a97716c: b.gt 0xfffffe000a9771e4
+ 0xfffffe000a977170: mov w9, #0x9cac
+ 0xfffffe000a977174: movk w9, #0x9e9c, lsl #16
+ 0xfffffe000a977178: add w9, w8, w9
+ 0xfffffe000a97717c: cmp w9, #0x2
+ 0xfffffe000a977180: b.lo 0xfffffe000a977230
+ 0xfffffe000a977184: mov w9, #0x8fac
+ 0xfffffe000a977188: movk w9, #0x9e9c, lsl #16
+ 0xfffffe000a97718c: add w9, w8, w9
+ 0xfffffe000a977190: cmp w9, #0x2
+ 0xfffffe000a977194: b.lo 0xfffffe000a977230
+ 0xfffffe000a977198: cbz w8, 0xfffffe000a977230
+ 0xfffffe000a97719c: b 0xfffffe000a9772d4
+ 0xfffffe000a9771a0: mov w9, #0x7053
+ 0xfffffe000a9771a4: movk w9, #0x616f, lsl #16
+ 0xfffffe000a9771a8: cmp w8, w9
+ 0xfffffe000a9771ac: b.le 0xfffffe000a97720c
+ 0xfffffe000a9771b0: mov w9, #0x8fac
+ 0xfffffe000a9771b4: movk w9, #0x9e90, lsl #16
+ 0xfffffe000a9771b8: add w9, w8, w9
+ 0xfffffe000a9771bc: cmp w9, #0x2
+ 0xfffffe000a9771c0: b.lo 0xfffffe000a977230
+ 0xfffffe000a9771c4: mov w9, #0x8bac
+ 0xfffffe000a9771c8: movk w9, #0x96bd, lsl #16
+ 0xfffffe000a9771cc: add w9, w8, w9
+ 0xfffffe000a9771d0: cmp w9, #0x2
+ 0xfffffe000a9771d4: b.lo 0xfffffe000a977230
+ 0xfffffe000a9771d8: mov w9, #0x5641
+ 0xfffffe000a9771dc: movk w9, #0x6c63, lsl #16
+ 0xfffffe000a9771e0: b 0xfffffe000a977228
+ 0xfffffe000a9771e4: mov w9, #0x424e
+ 0xfffffe000a9771e8: movk w9, #0x6164, lsl #16
+ 0xfffffe000a9771ec: cmp w8, w9
+ 0xfffffe000a9771f0: b.eq 0xfffffe000a977230
+ 0xfffffe000a9771f4: mov w9, #0x4253
+ 0xfffffe000a9771f8: movk w9, #0x6164, lsl #16
+ 0xfffffe000a9771fc: cmp w8, w9
+ 0xfffffe000a977200: b.eq 0xfffffe000a977230
+ 0xfffffe000a977204: mov w9, #0x4c4e
+ 0xfffffe000a977208: b 0xfffffe000a977224
+ 0xfffffe000a97720c: mov w9, #0xcdac
+ 0xfffffe000a977210: movk w9, #0x9e90, lsl #16
+ 0xfffffe000a977214: add w9, w8, w9
+ 0xfffffe000a977218: cmp w9, #0x2
+ 0xfffffe000a97721c: b.lo 0xfffffe000a977230
+ 0xfffffe000a977220: mov w9, #0x4c53
+ 0xfffffe000a977224: movk w9, #0x6164, lsl #16
+ 0xfffffe000a977228: cmp w8, w9
+ 0xfffffe000a97722c: b.ne 0xfffffe000a9772d4
+ 0xfffffe000a977230: str w8, [sp, #0x44]
  ... (61 changed ops total, truncated)
```
##### `0xfffffe000a9f71d8` → `0xfffffe000a9769e8` (145 → 136 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a9f7244: mov x20, x0
- 0xfffffe000a9f7248: cbnz w0, 0xfffffe000a9f73a8
+ 0xfffffe000a976a58: cbnz w0, 0xfffffe000a976b94
  0xfffffe000a9f7288: cmp w1, w8
- 0xfffffe000a9f728c: b.gt 0xfffffe000a9f72cc
- 0xfffffe000a9f7290: mov w8, #0x7053
- 0xfffffe000a9f7294: movk w8, #0x6163, lsl #16
- 0xfffffe000a9f7298: cmp w1, w8
- 0xfffffe000a9f729c: b.le 0xfffffe000a9f7310
- 0xfffffe000a9f72a0: mov w8, #0x4252
+ 0xfffffe000a976a9c: b.gt 0xfffffe000a976ae0
+ 0xfffffe000a976aa0: mov w8, #0x424d
  0xfffffe000a9f72a8: cmp w1, w8
- 0xfffffe000a9f72ac: b.gt 0xfffffe000a9f7364
+ 0xfffffe000a976aac: b.gt 0xfffffe000a976b24
+ 0xfffffe000a976ab0: mov w8, #0x9cac
+ 0xfffffe000a976ab4: movk w8, #0x9e9c, lsl #16
+ 0xfffffe000a976ab8: add w8, w1, w8
+ 0xfffffe000a976abc: cmp w8, #0x2
+ 0xfffffe000a976ac0: b.lo 0xfffffe000a976b70
  0xfffffe000a9f72bc: cmp w8, #0x2
- 0xfffffe000a9f72c0: b.lo 0xfffffe000a9f7384
- 0xfffffe000a9f72c4: mov w8, #0x424e
- 0xfffffe000a9f72c8: b 0xfffffe000a9f7378
+ 0xfffffe000a976ad4: b.lo 0xfffffe000a976b70
+ 0xfffffe000a976ad8: cbz w1, 0xfffffe000a976b70
+ 0xfffffe000a976adc: b 0xfffffe000a976be8
  0xfffffe000a9f72d4: cmp w1, w8
- 0xfffffe000a9f72d8: b.le 0xfffffe000a9f7334
+ 0xfffffe000a976aec: b.le 0xfffffe000a976b4c
  0xfffffe000a9f72e8: cmp w8, #0x2
- 0xfffffe000a9f72ec: b.lo 0xfffffe000a9f7384
+ 0xfffffe000a976b00: b.lo 0xfffffe000a976b70
  0xfffffe000a9f72fc: cmp w8, #0x2
- 0xfffffe000a9f7300: b.lo 0xfffffe000a9f7384
+ 0xfffffe000a976b14: b.lo 0xfffffe000a976b70
  0xfffffe000a9f7308: movk w8, #0x6c63, lsl #16
- 0xfffffe000a9f730c: b 0xfffffe000a9f737c
- 0xfffffe000a9f7310: mov w8, #0x9cac
- 0xfffffe000a9f7314: movk w8, #0x9e9c, lsl #16
- 0xfffffe000a9f7318: add w8, w1, w8
- 0xfffffe000a9f731c: cmp w8, #0x2
- 0xfffffe000a9f7320: b.lo 0xfffffe000a9f7384
- 0xfffffe000a9f7324: cbz w1, 0xfffffe000a9f7384
- 0xfffffe000a9f7328: mov w8, #0x5565
- 0xfffffe000a9f732c: movk w8, #0x6163, lsl #16
- 0xfffffe000a9f7330: b 0xfffffe000a9f737c
+ 0xfffffe000a976b20: b 0xfffffe000a976b68
+ 0xfffffe000a976b24: mov w8, #0x424e
+ 0xfffffe000a976b28: movk w8, #0x6164, lsl #16
+ 0xfffffe000a976b2c: cmp w1, w8
+ 0xfffffe000a976b30: b.eq 0xfffffe000a976b70
+ 0xfffffe000a976b34: mov w8, #0x4253
+ 0xfffffe000a976b38: movk w8, #0x6164, lsl #16
+ 0xfffffe000a976b3c: cmp w1, w8
+ 0xfffffe000a976b40: b.eq 0xfffffe000a976b70
+ 0xfffffe000a976b44: mov w8, #0x4c4e
+ 0xfffffe000a976b48: b 0xfffffe000a976b64
  ... (30 changed ops total, truncated)
```
##### `0xfffffe000a9f7590` → `0xfffffe000a976e70` (142 → 133 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a9f75fc: mov x20, x0
- 0xfffffe000a9f7600: cbnz w0, 0xfffffe000a9f7754
+ 0xfffffe000a976ee0: cbnz w0, 0xfffffe000a977010
  0xfffffe000a9f7634: cmp w1, w8
- 0xfffffe000a9f7638: b.gt 0xfffffe000a9f7678
- 0xfffffe000a9f763c: mov w8, #0x7053
- 0xfffffe000a9f7640: movk w8, #0x6163, lsl #16
- 0xfffffe000a9f7644: cmp w1, w8
- 0xfffffe000a9f7648: b.le 0xfffffe000a9f76bc
- 0xfffffe000a9f764c: mov w8, #0x4252
+ 0xfffffe000a976f18: b.gt 0xfffffe000a976f5c
+ 0xfffffe000a976f1c: mov w8, #0x424d
  0xfffffe000a9f7654: cmp w1, w8
- 0xfffffe000a9f7658: b.gt 0xfffffe000a9f7710
+ 0xfffffe000a976f28: b.gt 0xfffffe000a976fa0
+ 0xfffffe000a976f2c: mov w8, #0x9cac
+ 0xfffffe000a976f30: movk w8, #0x9e9c, lsl #16
+ 0xfffffe000a976f34: add w8, w1, w8
+ 0xfffffe000a976f38: cmp w8, #0x2
+ 0xfffffe000a976f3c: b.lo 0xfffffe000a976fec
  0xfffffe000a9f7668: cmp w8, #0x2
- 0xfffffe000a9f766c: b.lo 0xfffffe000a9f7730
- 0xfffffe000a9f7670: mov w8, #0x424e
- 0xfffffe000a9f7674: b 0xfffffe000a9f7724
+ 0xfffffe000a976f50: b.lo 0xfffffe000a976fec
+ 0xfffffe000a976f54: cbz w1, 0xfffffe000a976fec
+ 0xfffffe000a976f58: b 0xfffffe000a977064
  0xfffffe000a9f7680: cmp w1, w8
- 0xfffffe000a9f7684: b.le 0xfffffe000a9f76e0
+ 0xfffffe000a976f68: b.le 0xfffffe000a976fc8
  0xfffffe000a9f7694: cmp w8, #0x2
- 0xfffffe000a9f7698: b.lo 0xfffffe000a9f7730
+ 0xfffffe000a976f7c: b.lo 0xfffffe000a976fec
  0xfffffe000a9f76a8: cmp w8, #0x2
- 0xfffffe000a9f76ac: b.lo 0xfffffe000a9f7730
+ 0xfffffe000a976f90: b.lo 0xfffffe000a976fec
  0xfffffe000a9f76b4: movk w8, #0x6c63, lsl #16
- 0xfffffe000a9f76b8: b 0xfffffe000a9f7728
- 0xfffffe000a9f76bc: mov w8, #0x9cac
- 0xfffffe000a9f76c0: movk w8, #0x9e9c, lsl #16
- 0xfffffe000a9f76c4: add w8, w1, w8
- 0xfffffe000a9f76c8: cmp w8, #0x2
- 0xfffffe000a9f76cc: b.lo 0xfffffe000a9f7730
- 0xfffffe000a9f76d0: cbz w1, 0xfffffe000a9f7730
- 0xfffffe000a9f76d4: mov w8, #0x5565
- 0xfffffe000a9f76d8: movk w8, #0x6163, lsl #16
- 0xfffffe000a9f76dc: b 0xfffffe000a9f7728
+ 0xfffffe000a976f9c: b 0xfffffe000a976fe4
+ 0xfffffe000a976fa0: mov w8, #0x424e
+ 0xfffffe000a976fa4: movk w8, #0x6164, lsl #16
+ 0xfffffe000a976fa8: cmp w1, w8
+ 0xfffffe000a976fac: b.eq 0xfffffe000a976fec
+ 0xfffffe000a976fb0: mov w8, #0x4253
+ 0xfffffe000a976fb4: movk w8, #0x6164, lsl #16
+ 0xfffffe000a976fb8: cmp w1, w8
+ 0xfffffe000a976fbc: b.eq 0xfffffe000a976fec
+ 0xfffffe000a976fc0: mov w8, #0x4c4e
+ 0xfffffe000a976fc4: b 0xfffffe000a976fe0
  ... (30 changed ops total, truncated)
```
##### `0xfffffe000a9f4d38` → `0xfffffe000a9745b0` (407 → 401 instrs)
```diff
  0xfffffe000a9f4d84: cmp x8, x9
- 0xfffffe000a9f4d88: b.eq 0xfffffe000a9f4f0c
+ 0xfffffe000a974600: b.eq 0xfffffe000a97478c
  0xfffffe000a9f4d9c: cmp x8, x9
- 0xfffffe000a9f4da0: b.eq 0xfffffe000a9f4e58
+ 0xfffffe000a974618: b.eq 0xfffffe000a9746d8
  0xfffffe000a9f4db4: cmp x8, x9
- 0xfffffe000a9f4db8: b.ne 0xfffffe000a9f5368
+ 0xfffffe000a974630: b.ne 0xfffffe000a974bc8
  0xfffffe000a9f4de8: ldur w21, [x29, #-0x60]
- 0xfffffe000a9f4dec: mov w8, #0x7472
+ 0xfffffe000a974664: mov w8, #0x6168
  0xfffffe000a9f4df4: cmp w21, w8
- 0xfffffe000a9f4df8: b.gt 0xfffffe000a9f4fc0
- 0xfffffe000a9f4dfc: mov w8, #0x6b43
- 0xfffffe000a9f4e00: movk w8, #0x666c, lsl #16
+ 0xfffffe000a974670: b.le 0xfffffe000a974840
+ 0xfffffe000a974674: mov w8, #0x736f
+ 0xfffffe000a974678: movk w8, #0x7364, lsl #16
  0xfffffe000a9f4e04: cmp w21, w8
- 0xfffffe000a9f4e08: b.gt 0xfffffe000a9f501c
- 0xfffffe000a9f4e0c: mov w8, #0x7077
- 0xfffffe000a9f4e10: movk w8, #0x6164, lsl #16
+ 0xfffffe000a974680: b.le 0xfffffe000a9748ec
+ 0xfffffe000a974684: mov w8, #0x6460
+ 0xfffffe000a974688: movk w8, #0x736e, lsl #16
  0xfffffe000a9f4e14: cmp w21, w8
- 0xfffffe000a9f4e18: b.le 0xfffffe000a9f50b4
- 0xfffffe000a9f4e1c: mov w8, #0x7467
- 0xfffffe000a9f4e20: movk w8, #0x6578, lsl #16
+ 0xfffffe000a974690: b.le 0xfffffe000a9749ac
+ 0xfffffe000a974694: mov w8, #0x7663
+ 0xfffffe000a974698: movk w8, #0x7370, lsl #16
  0xfffffe000a9f4e24: cmp w21, w8
- 0xfffffe000a9f4e28: b.gt 0xfffffe000a9f51a0
- 0xfffffe000a9f4e2c: mov w8, #0x7078
- 0xfffffe000a9f4e30: movk w8, #0x6164, lsl #16
- 0xfffffe000a9f4e34: cmp w21, w8
- 0xfffffe000a9f4e38: b.eq 0xfffffe000a9f528c
- 0xfffffe000a9f4e3c: mov w8, #0x744f
- 0xfffffe000a9f4e40: movk w8, #0x616c, lsl #16
- 0xfffffe000a9f4e44: cmp w21, w8
- 0xfffffe000a9f4e48: b.eq 0xfffffe000a9f528c
- 0xfffffe000a9f4e4c: mov w8, #0x6820
- 0xfffffe000a9f4e50: movk w8, #0x6170, lsl #16
- 0xfffffe000a9f4e54: b 0xfffffe000a9f5284
+ 0xfffffe000a9746a0: b.gt 0xfffffe000a974acc
+ 0xfffffe000a9746a4: mov w8, #0x94bc
+ 0xfffffe000a9746a8: movk w8, #0x8c8f, lsl #16
+ 0xfffffe000a9746ac: add w8, w21, w8
+ 0xfffffe000a9746b0: cmp w8, #0xe
+ 0xfffffe000a9746b4: b.hi 0xfffffe000a9746cc
+ 0xfffffe000a9746b8: mov w9, #0x1
+ 0xfffffe000a9746bc: lsl w8, w9, w8
+ 0xfffffe000a9746c0: mov w9, #0x4801
+ 0xfffffe000a9746c4: tst w8, w9
+ 0xfffffe000a9746c8: b.ne 0xfffffe000a974aec
+ 0xfffffe000a9746cc: mov w8, #0x6461
+ 0xfffffe000a9746d0: movk w8, #0x736e, lsl #16
+ 0xfffffe000a9746d4: b 0xfffffe000a974ae4
  ... (27 changed ops total, truncated)
```
##### `0xfffffe000a9f6110` → `0xfffffe000a975970` (151 → 144 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a9f617c: mov x20, x0
- 0xfffffe000a9f6180: cbnz w0, 0xfffffe000a9f6308
+ 0xfffffe000a9759e0: cbnz w0, 0xfffffe000a975b4c
  0xfffffe000a9f61d8: cmp w1, w8
- 0xfffffe000a9f61dc: b.ne 0xfffffe000a9f633c
+ 0xfffffe000a975a3c: b.ne 0xfffffe000a975b88
  0xfffffe000a9f628c: cmp w1, w8
- 0xfffffe000a9f6290: b.ne 0xfffffe000a9f634c
+ 0xfffffe000a975af0: b.ne 0xfffffe000a975b90
  0xfffffe000a9f629c: ldr w1, [x19, #0x8]
- 0xfffffe000a9f62a0: mov w8, #0x5041
- 0xfffffe000a9f62a4: movk w8, #0x6961, lsl #16
- 0xfffffe000a9f62a8: cmp w1, w8
- 0xfffffe000a9f62ac: b.gt 0xfffffe000a9f62cc
  0xfffffe000a9f62b8: cmp w1, w8
- 0xfffffe000a9f62bc: b.eq 0xfffffe000a9f62ec
- 0xfffffe000a9f62c0: mov w8, #0x4d41
- 0xfffffe000a9f62c4: movk w8, #0x6961, lsl #16
- 0xfffffe000a9f62c8: b 0xfffffe000a9f62e4
+ 0xfffffe000a975b0c: b.eq 0xfffffe000a975b30
  0xfffffe000a9f62e4: cmp w1, w8
- 0xfffffe000a9f62e8: b.ne 0xfffffe000a9f6344
+ 0xfffffe000a975b2c: b.ne 0xfffffe000a975b80
  0xfffffe000a9f6330: add sp, sp, #0x120
- 0xfffffe000a9f6334: retabsppc 0xfffffe000a9f6114
+ 0xfffffe000a975b78: retabsppc 0xfffffe000a975974
  0xfffffe000a9f6338: bl 0xfffffe000a9f893c
- 0xfffffe000a9f633c: mov w8, #0xa87
+ 0xfffffe000a975b80: mov w8, #0xb76
  0xfffffe000a9f6340: b 0xfffffe000a9f6350
- 0xfffffe000a9f6344: mov w8, #0xb9a
+ 0xfffffe000a975b88: mov w8, #0xa66
  0xfffffe000a9f6348: b 0xfffffe000a9f6350
- 0xfffffe000a9f634c: mov w8, #0xb04
+ 0xfffffe000a975b90: mov w8, #0xae3
```
##### `0xfffffe000a9f636c` → `0xfffffe000a975bb0` (170 → 163 instrs)
```diff
  0xfffffe000a9f63e0: mov x20, x0
- 0xfffffe000a9f63e4: cbnz w0, 0xfffffe000a9f65c8
+ 0xfffffe000a975c28: cbnz w0, 0xfffffe000a975df0
  0xfffffe000a9f645c: cmp w8, w9
- 0xfffffe000a9f6460: b.ne 0xfffffe000a9f65fc
+ 0xfffffe000a975ca4: b.ne 0xfffffe000a975e2c
  0xfffffe000a9f651c: cmp w8, w9
- 0xfffffe000a9f6520: b.ne 0xfffffe000a9f660c
+ 0xfffffe000a975d64: b.ne 0xfffffe000a975e34
  0xfffffe000a9f6538: ldr w8, [sp]
- 0xfffffe000a9f653c: mov w9, #0x5041
- 0xfffffe000a9f6540: movk w9, #0x6961, lsl #16
- 0xfffffe000a9f6544: cmp w8, w9
- 0xfffffe000a9f6548: b.gt 0xfffffe000a9f6568
  0xfffffe000a9f6554: cmp w8, w9
- 0xfffffe000a9f6558: b.eq 0xfffffe000a9f6588
- 0xfffffe000a9f655c: mov w9, #0x4d41
- 0xfffffe000a9f6560: movk w9, #0x6961, lsl #16
- 0xfffffe000a9f6564: b 0xfffffe000a9f6580
+ 0xfffffe000a975d8c: b.eq 0xfffffe000a975db0
  0xfffffe000a9f6580: cmp w8, w9
- 0xfffffe000a9f6584: b.ne 0xfffffe000a9f6604
+ 0xfffffe000a975dac: b.ne 0xfffffe000a975e24
  0xfffffe000a9f65f0: add sp, sp, #0x140
- 0xfffffe000a9f65f4: retabsppc 0xfffffe000a9f6370
+ 0xfffffe000a975e1c: retabsppc 0xfffffe000a975bb4
```
##### `0xfffffe000a9f4b68` → `0xfffffe000a9743e0` (22 → 22 instrs)
```diff
  0xfffffe000a9f4b80: mov x19, x0
- 0xfffffe000a9f4b84: mov x1, #0xd12d
- 0xfffffe000a9f4b88: movk x1, #0x5e1c, lsl #16
- 0xfffffe000a9f4b8c: movk x1, #0x9c2b, lsl #32
- 0xfffffe000a9f4b90: movk x1, #0xfcc, lsl #48
+ 0xfffffe000a9743fc: mov x1, #0x20f2
+ 0xfffffe000a974400: movk x1, #0x352e, lsl #16
+ 0xfffffe000a974404: movk x1, #0x2a5e, lsl #32
+ 0xfffffe000a974408: movk x1, #0xad89, lsl #48
  0xfffffe000a9f4bb8: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9f4bbc: retabsppc 0xfffffe000a9f4b6c
+ 0xfffffe000a974434: retabsppc 0xfffffe000a9743e4
```
##### `0xfffffe000a9f4bc0` → `0xfffffe000a974438` (29 → 29 instrs)
```diff
  0xfffffe000a9f4be4: mov x20, x0
- 0xfffffe000a9f4be8: mov x1, #0xd12d
- 0xfffffe000a9f4bec: movk x1, #0x5e1c, lsl #16
- 0xfffffe000a9f4bf0: movk x1, #0x9c2b, lsl #32
- 0xfffffe000a9f4bf4: movk x1, #0xfcc, lsl #48
+ 0xfffffe000a974460: mov x1, #0x20f2
+ 0xfffffe000a974464: movk x1, #0x352e, lsl #16
+ 0xfffffe000a974468: movk x1, #0x2a5e, lsl #32
+ 0xfffffe000a97446c: movk x1, #0xad89, lsl #48
  0xfffffe000a9f4c2c: ldp x22, x21, [sp], #0x30
- 0xfffffe000a9f4c30: retabsppc 0xfffffe000a9f4bc4
+ 0xfffffe000a9744a8: retabsppc 0xfffffe000a97443c
```
##### `0xfffffe000a9f4c7c` → `0xfffffe000a9744f4` (47 → 47 instrs)
```diff
  0xfffffe000a9f4ca0: mov x21, x0
- 0xfffffe000a9f4ca4: mov x1, #0xd12d
- 0xfffffe000a9f4ca8: movk x1, #0x5e1c, lsl #16
- 0xfffffe000a9f4cac: movk x1, #0x9c2b, lsl #32
- 0xfffffe000a9f4cb0: movk x1, #0xfcc, lsl #48
+ 0xfffffe000a97451c: mov x1, #0x20f2
+ 0xfffffe000a974520: movk x1, #0x352e, lsl #16
+ 0xfffffe000a974524: movk x1, #0x2a5e, lsl #32
+ 0xfffffe000a974528: movk x1, #0xad89, lsl #48
  0xfffffe000a9f4d30: add sp, sp, #0x60
- 0xfffffe000a9f4d34: retabsppc 0xfffffe000a9f4c80
+ 0xfffffe000a9745ac: retabsppc 0xfffffe000a9744f8
```
##### `0xfffffe000a9f5b78` → `0xfffffe000a9753d8` (139 → 139 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a9f5d38: add sp, sp, #0x120
- 0xfffffe000a9f5d3c: retabsppc 0xfffffe000a9f5b7c
+ 0xfffffe000a97559c: retabsppc 0xfffffe000a9753dc
  0xfffffe000a9f5d40: bl 0xfffffe000a9f893c
- 0xfffffe000a9f5d44: mov w9, #0x919
+ 0xfffffe000a9755a4: mov w9, #0x8f8
  0xfffffe000a9f5d58: b 0xfffffe000a9f5d98
- 0xfffffe000a9f5d5c: mov w9, #0x961
+ 0xfffffe000a9755bc: mov w9, #0x940
  0xfffffe000a9f5d78: bl 0xfffffe000a9f897c
- 0xfffffe000a9f5d7c: mov w8, #0x8bc
+ 0xfffffe000a9755dc: mov w8, #0x89b
  0xfffffe000a9f5d80: b 0xfffffe000a9f5d88
- 0xfffffe000a9f5d84: mov w8, #0x831
+ 0xfffffe000a9755e4: mov w8, #0x810
```
##### `0xfffffe000a9f7b9c` → `0xfffffe000a97754c` (102 → 102 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a9f7cc8: add sp, sp, #0x50
- 0xfffffe000a9f7ccc: autibsppc 0xfffffe000a9f7ba0
+ 0xfffffe000a97767c: autibsppc 0xfffffe000a977550
  0xfffffe000a9f7cd0: b 0xfffffe000a9f8b5c
- 0xfffffe000a9f7cd4: mov w9, #0x919
+ 0xfffffe000a977684: mov w9, #0x8f8
  0xfffffe000a9f7ce8: b 0xfffffe000a9f7d28
- 0xfffffe000a9f7cec: mov w9, #0x961
+ 0xfffffe000a97769c: mov w9, #0x940
  0xfffffe000a9f7d08: bl 0xfffffe000a9f897c
- 0xfffffe000a9f7d0c: mov w8, #0x8bc
+ 0xfffffe000a9776bc: mov w8, #0x89b
  0xfffffe000a9f7d10: b 0xfffffe000a9f7d18
- 0xfffffe000a9f7d14: mov w8, #0x831
+ 0xfffffe000a9776c4: mov w8, #0x810
```
##### `0xfffffe000a9f5da4` → `0xfffffe000a975604` (152 → 152 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffe000a9f5fc0: add sp, sp, #0x130
- 0xfffffe000a9f5fc4: retabsppc 0xfffffe000a9f5da8
+ 0xfffffe000a975824: retabsppc 0xfffffe000a975608
  0xfffffe000a9f5fd0: bl 0xfffffe000a9f86dc
- 0xfffffe000a9f5fd4: mov w9, #0x979
+ 0xfffffe000a975834: mov w9, #0x958
```
##### `0xfffffe000a9f6974` → `0xfffffe000a97619c` (93 → 93 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a9f6abc: add sp, sp, #0x120
- 0xfffffe000a9f6ac0: retabsppc 0xfffffe000a9f6978
+ 0xfffffe000a9762e8: retabsppc 0xfffffe000a9761a0
  0xfffffe000a9f6ac4: bl 0xfffffe000a9f893c
- 0xfffffe000a9f6ac8: mov w8, #0xe53
+ 0xfffffe000a9762f0: mov w8, #0xe27
```
##### `0xfffffe000a9f7d34` → `0xfffffe000a9776e4` (101 → 101 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffe000a9f7e88: add sp, sp, #0x60
- 0xfffffe000a9f7e8c: retabsppc 0xfffffe000a9f7d38
+ 0xfffffe000a97783c: retabsppc 0xfffffe000a9776e8
  0xfffffe000a9f7e94: bl 0xfffffe000a9f86dc
- 0xfffffe000a9f7e98: mov w9, #0x979
+ 0xfffffe000a977848: mov w9, #0x958
```
##### `0xfffffe000a9f2d20` → `0xfffffe000a9725b0` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a9f2d64: ldp x29, x30, [sp], #0x10
- 0xfffffe000a9f2d68: retabsppc 0xfffffe000a9f2d24
+ 0xfffffe000a9725f8: retabsppc 0xfffffe000a9725b4
```
##### `0xfffffe000a9f2d74` → `0xfffffe000a972604` (15 → 15 instrs)
```diff
  0xfffffe000a9f2da8: ldp x29, x30, [sp], #0x10
- 0xfffffe000a9f2dac: retabsppc 0xfffffe000a9f2d78
+ 0xfffffe000a97263c: retabsppc 0xfffffe000a972608
```
##### `0xfffffe000a9f2db0` → `0xfffffe000a972640` (15 → 15 instrs)
```diff
  0xfffffe000a9f2de4: ldp x29, x30, [sp], #0x10
- 0xfffffe000a9f2de8: retabsppc 0xfffffe000a9f2db4
+ 0xfffffe000a972678: retabsppc 0xfffffe000a972644
```
##### `0xfffffe000a9f2dec` → `0xfffffe000a97267c` (38 → 38 instrs)
```diff
  0xfffffe000a9f2e78: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9f2e7c: autibsppc 0xfffffe000a9f2df0
+ 0xfffffe000a97270c: autibsppc 0xfffffe000a972680
```
##### `0xfffffe000a9f2e84` → `0xfffffe000a972714` (38 → 38 instrs)
```diff
  0xfffffe000a9f2f10: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9f2f14: autibsppc 0xfffffe000a9f2e88
+ 0xfffffe000a9727a4: autibsppc 0xfffffe000a972718
```
##### `0xfffffe000a9f2f1c` → `0xfffffe000a9727ac` (15 → 15 instrs)
```diff
  0xfffffe000a9f2f4c: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9f2f50: autibsppc 0xfffffe000a9f2f20
+ 0xfffffe000a9727e0: autibsppc 0xfffffe000a9727b0
```
##### `0xfffffe000a9f2f80` → `0xfffffe000a972810` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a9f2fc4: ldp x29, x30, [sp], #0x10
- 0xfffffe000a9f2fc8: retabsppc 0xfffffe000a9f2f84
+ 0xfffffe000a972858: retabsppc 0xfffffe000a972814
```
##### `0xfffffe000a9f2fcc` → `0xfffffe000a97285c` (28 → 28 instrs)
```diff
  0xfffffe000a9f3034: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9f3038: retabsppc 0xfffffe000a9f2fd0
+ 0xfffffe000a9728c8: retabsppc 0xfffffe000a972860
```
##### `0xfffffe000a9f3050` → `0xfffffe000a9728e0` (24 → 24 instrs)
```diff
  0xfffffe000a9f30a8: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9f30ac: retabsppc 0xfffffe000a9f3054
+ 0xfffffe000a97293c: retabsppc 0xfffffe000a9728e4
```
##### `0xfffffe000a9f30b0` → `0xfffffe000a972940` (24 → 24 instrs)
```diff
  0xfffffe000a9f3108: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9f310c: retabsppc 0xfffffe000a9f30b4
+ 0xfffffe000a97299c: retabsppc 0xfffffe000a972944
```
##### `0xfffffe000a9f3110` → `0xfffffe000a9729a0` (156 → 156 instrs)
```diff
  0xfffffe000a9f3378: add sp, sp, #0x40
- 0xfffffe000a9f337c: retabsppc 0xfffffe000a9f3114
+ 0xfffffe000a972c0c: retabsppc 0xfffffe000a9729a4
```
##### `0xfffffe000a9f3380` → `0xfffffe000a972c10` (56 → 56 instrs)
```diff
  0xfffffe000a9f3458: add sp, sp, #0xa0
- 0xfffffe000a9f345c: retabsppc 0xfffffe000a9f3384
+ 0xfffffe000a972cec: retabsppc 0xfffffe000a972c14
```
##### `0xfffffe000a9f3460` → `0xfffffe000a972cf0` (106 → 106 instrs)
```diff
  0xfffffe000a9f35d8: add sp, sp, #0x70
- 0xfffffe000a9f35dc: retabsppc 0xfffffe000a9f3464
+ 0xfffffe000a972e6c: retabsppc 0xfffffe000a972cf4
```
##### `0xfffffe000a9f3608` → `0xfffffe000a972e98` (21 → 21 instrs)
```diff
  0xfffffe000a9f3654: add sp, sp, #0x30
- 0xfffffe000a9f3658: retabsppc 0xfffffe000a9f360c
+ 0xfffffe000a972ee8: retabsppc 0xfffffe000a972e9c
```
##### `0xfffffe000a9f3680` → `0xfffffe000a972f10` (21 → 21 instrs)
```diff
  0xfffffe000a9f36cc: add sp, sp, #0x30
- 0xfffffe000a9f36d0: retabsppc 0xfffffe000a9f3684
+ 0xfffffe000a972f60: retabsppc 0xfffffe000a972f14
```
##### `0xfffffe000a9f36d4` → `0xfffffe000a972f64` (18 → 18 instrs)
```diff
  0xfffffe000a9f3710: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9f3714: autibsppc 0xfffffe000a9f36d8
+ 0xfffffe000a972fa4: autibsppc 0xfffffe000a972f68
```
##### `0xfffffe000a9f371c` → `0xfffffe000a972fac` (15 → 15 instrs)
```diff
  0xfffffe000a9f374c: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9f3750: autibsppc 0xfffffe000a9f3720
+ 0xfffffe000a972fe0: autibsppc 0xfffffe000a972fb0
```
##### `0xfffffe000a9f3760` → `0xfffffe000a972ff0` (21 → 21 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a9f37ac: ldp x29, x30, [sp], #0x10
- 0xfffffe000a9f37b0: retabsppc 0xfffffe000a9f3764
+ 0xfffffe000a973040: retabsppc 0xfffffe000a972ff4
```
##### `0xfffffe000a9f37c4` → `0xfffffe000a973054` (7 → 7 instrs — refs: '/Library/Caches/com.apple.xbs/3C673598-3FEA-4BC4-8B07-1A4970', '/Library/Caches/com.apple.xbs/86B9E49E-EFB2-46FD-94DF-72AE05')
```diff
  0xfffffe000a9f37c8: adrp x8, 0xfffffe0007dc8000
- 0xfffffe000a9f37cc: add x8, x8, #0x9ba
+ 0xfffffe000a97305c: add x8, x8, #0xe9a
```
##### `0xfffffe000a9f3810` → `0xfffffe000a9730a0` (51 → 51 instrs)
```diff
  0xfffffe000a9f38d0: add sp, sp, #0xf0
- 0xfffffe000a9f38d4: retabsppc 0xfffffe000a9f3814
+ 0xfffffe000a973164: retabsppc 0xfffffe000a9730a4
```
##### `0xfffffe000a9f38dc` → `0xfffffe000a97316c` (65 → 65 instrs)
```diff
  0xfffffe000a9f39d4: add sp, sp, #0x110
- 0xfffffe000a9f39d8: retabsppc 0xfffffe000a9f38e0
+ 0xfffffe000a973268: retabsppc 0xfffffe000a973170
```
##### `0xfffffe000a9f3dcc` → `0xfffffe000a97365c` (230 → 230 instrs)
```diff
  0xfffffe000a9f4154: add sp, sp, #0x150
- 0xfffffe000a9f4158: retabsppc 0xfffffe000a9f3dd0
+ 0xfffffe000a9739e8: retabsppc 0xfffffe000a973660
```
##### `0xfffffe000a9f44a4` → `0xfffffe000a973d1c` (13 → 13 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a9f44b4: mov w8, w1
- 0xfffffe000a9f44b8: mov w9, #0x33f
+ 0xfffffe000a973d30: mov w9, #0x336
```
</details>

#### Removed Functions (1)

| Old VA | Instrs | Referenced Strings |
| :--- | ---: | :--- |
| `0xfffffe000a9f7ec8` | `81` | — |

## `com.apple.driver.IODARTFamily` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe00079e4990` → `0xfffffe00079d3fc0`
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
| `0xfffffe000a0e2350` | `0xfffffe000a060950` | `280 → 280` | `7` | — |
| `0xfffffe000a0ed064` | `0xfffffe000a06b664` | `375 → 375` | `4` | `callPlatformFunction`, `IODARTMapper`, `(%s) %s::%s: passed object %p is not IODARTVMAllocator\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a0e31f0` | `0xfffffe000a0617f0` | `30 → 30` | `2` | — |
| `0xfffffe000a0e8220` | `0xfffffe000a066820` | `95 → 95` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0e87d4` | `0xfffffe000a066dd4` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0e8858` | `0xfffffe000a066e58` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0e8d64` | `0xfffffe000a067364` | `78 → 78` | `2` | `_iomdCacheReclaimStop`, `IODARTMapper`, `(%s) %s::%s: result=%d,_reclaimScheduled=%d\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a0eb320` | `0xfffffe000a069920` | `112 → 112` | `2` | `_iovmFree`, `IODARTMapper`, `(%s) %s::%s: free request at 0x%08x has different number of clie…`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a0f1844` | `0xfffffe000a06fe44` | `388 → 388` | `2` | `retrieveVMLimits`, `externalMethod`, `IODARTMapperClient`, `(%s) %s::%s: GetAllocations: no structure or descriptor\n` |
| `0xfffffe000a0e01d0` | `0xfffffe000a05e7d0` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a0e0224` | `0xfffffe000a05e824` | `17 → 17` | `1` | `dead-mappings` |
| `0xfffffe000a0e0280` | `0xfffffe000a05e880` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a0e0304` | `0xfffffe000a05e904` | `367 → 367` | `1` | `dart-options`, `smmu-options`, `manual-availability`, `relaxed-rw-protections`, +12 more |
| `0xfffffe000a0e08c0` | `0xfffffe000a05eec0` | `31 → 31` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0e093c` | `0xfffffe000a05ef3c` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0e0aa0` | `0xfffffe000a05f0a0` | `45 → 45` | `1` | — |
| `0xfffffe000a0e0b54` | `0xfffffe000a05f154` | `13 → 13` | `1` | — |
| `0xfffffe000a0e0ba4` | `0xfffffe000a05f1a4` | `39 → 39` | `1` | — |
| `0xfffffe000a0e0c40` | `0xfffffe000a05f240` | `60 → 60` | `1` | — |
| `0xfffffe000a0e0d30` | `0xfffffe000a05f330` | `39 → 39` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0e0dfc` | `0xfffffe000a05f3fc` | `209 → 209` | `1` | `pt-region-%d`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0e1140` | `0xfffffe000a05f740` | `83 → 83` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0e128c` | `0xfffffe000a05f88c` | `77 → 77` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a0e13c0` | `0xfffffe000a05f9c0` | `109 → 109` | `1` | `%s(%d): L%u(%d) page table @ %p:\n`, `  %016llx`, `%s L%u(%d): %04X:`, `%s\n` |
| `0xfffffe000a0e1574` | `0xfffffe000a05fb74` | `50 → 50` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a0e163c` | `0xfffffe000a05fc3c` | `648 → 648` | `1` | `real-time`, `l%u-tt-%u`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, +3 more |
| `0xfffffe000a0e20a8` | `0xfffffe000a0606a8` | `57 → 57` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a0e21d8` | `0xfffffe000a0607d8` | `43 → 43` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0e22a8` | `0xfffffe000a0608a8` | `42 → 42` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0e27b0` | `0xfffffe000a060db0` | `40 → 40` | `1` | — |
| `0xfffffe000a0e2868` | `0xfffffe000a060e68` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0e29cc` | `0xfffffe000a060fcc` | `171 → 171` | `1` | `_errorHandlerUnregister`, `IODART`, `(%s) %s::%s: client_function=%p,%p clientObject=%p,%p clientOpti…`, `/IODART.cpp`, +1 more |
| `0xfffffe000a0e2cb4` | `0xfffffe000a0612b4` | `13 → 13` | `1` | — |
| `0xfffffe000a0e2ce8` | `0xfffffe000a0612e8` | `19 → 19` | `1` | — |
| `0xfffffe000a0e2dbc` | `0xfffffe000a0613bc` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a0e2e10` | `0xfffffe000a061410` | `14 → 14` | `1` | — |
| `0xfffffe000a0e2e48` | `0xfffffe000a061448` | `14 → 14` | `1` | — |
| `0xfffffe000a0e2e90` | `0xfffffe000a061490` | `15 → 15` | `1` | — |
| `0xfffffe000a0e2ef4` | `0xfffffe000a0614f4` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a0e2f40` | `0xfffffe000a061540` | `27 → 27` | `1` | — |
| `0xfffffe000a0e2fc0` | `0xfffffe000a0615c0` | `23 → 23` | `1` | — |
| `0xfffffe000a0e301c` | `0xfffffe000a06161c` | `23 → 23` | `1` | — |
| `0xfffffe000a0e3078` | `0xfffffe000a061678` | `27 → 27` | `1` | — |
| `0xfffffe000a0e30e4` | `0xfffffe000a0616e4` | `45 → 45` | `1` | — |
| `0xfffffe000a0e3198` | `0xfffffe000a061798` | `22 → 22` | `1` | — |
| `0xfffffe000a0e3338` | `0xfffffe000a061938` | `38 → 38` | `1` | `IODART`, `IODARTMapperNub` |
| `0xfffffe000a0e33d0` | `0xfffffe000a0619d0` | `12 → 12` | `1` | — |
| `0xfffffe000a0e341c` | `0xfffffe000a061a1c` | `19 → 19` | `1` | `IODARTClient` |
| `0xfffffe000a0e3470` | `0xfffffe000a061a70` | `14 → 14` | `1` | — |
| `0xfffffe000a0e34a8` | `0xfffffe000a061aa8` | `14 → 14` | `1` | — |
| `0xfffffe000a0e34f0` | `0xfffffe000a061af0` | `15 → 15` | `1` | — |
| `0xfffffe000a0e3554` | `0xfffffe000a061b54` | `19 → 19` | `1` | `IODARTClient` |
| `0xfffffe000a0e35a0` | `0xfffffe000a061ba0` | `27 → 27` | `1` | — |
| `0xfffffe000a0e3620` | `0xfffffe000a061c20` | `23 → 23` | `1` | — |
| `0xfffffe000a0e367c` | `0xfffffe000a061c7c` | `23 → 23` | `1` | — |
| `0xfffffe000a0e36e0` | `0xfffffe000a061ce0` | `33 → 33` | `1` | — |
| `0xfffffe000a0e3764` | `0xfffffe000a061d64` | `77 → 77` | `1` | `destroyMapper` |
| `0xfffffe000a0e3898` | `0xfffffe000a061e98` | `32 → 32` | `1` | — |
| `0xfffffe000a0e3918` | `0xfffffe000a061f18` | `96 → 96` | `1` | `_mapClientBuffer`, `IODARTClient`, `(%s) %s::%s: descriptor map failed\n`, `/IODARTClient.cpp`, +1 more |
| `0xfffffe000a0e3a98` | `0xfffffe000a062098` | `62 → 62` | `1` | — |
| … | … | … | … | _154 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 214)</i></summary>

##### `0xfffffe000a0e2350` → `0xfffffe000a060950` (280 → 280 instrs)
```diff
  0xfffffe000a0e23fc: ldp x26, x25, [sp], #0x50
- 0xfffffe000a0e2400: autibsppc 0xfffffe000a0e2354
+ 0xfffffe000a060a00: autibsppc 0xfffffe000a060954
  0xfffffe000a0e2448: ldp x26, x25, [sp], #0x50
- 0xfffffe000a0e244c: autibsppc 0xfffffe000a0e2354
+ 0xfffffe000a060a4c: autibsppc 0xfffffe000a060954
  0xfffffe000a0e2480: ldp x26, x25, [sp], #0x50
- 0xfffffe000a0e2484: retabsppc 0xfffffe000a0e2354
+ 0xfffffe000a060a84: retabsppc 0xfffffe000a060954
  0xfffffe000a0e256c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a0e2570: autibsppc 0xfffffe000a0e2354
+ 0xfffffe000a060b70: autibsppc 0xfffffe000a060954
  0xfffffe000a0e2640: ldp x26, x25, [sp], #0x50
- 0xfffffe000a0e2644: autibsppc 0xfffffe000a0e2354
+ 0xfffffe000a060c44: autibsppc 0xfffffe000a060954
  0xfffffe000a0e26e8: ldp x26, x25, [sp], #0x50
- 0xfffffe000a0e26ec: autibsppc 0xfffffe000a0e2354
+ 0xfffffe000a060cec: autibsppc 0xfffffe000a060954
  0xfffffe000a0e279c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a0e27a0: autibsppc 0xfffffe000a0e2354
+ 0xfffffe000a060da0: autibsppc 0xfffffe000a060954
```
##### `0xfffffe000a0ed064` → `0xfffffe000a06b664` (375 → 375 instrs — refs: 'callPlatformFunction', 'IODARTMapper', '(%s) %s::%s: passed object %p is not IODARTVMAllocator\n')
```diff
  0xfffffe000a0ed2c8: add sp, sp, #0x90
- 0xfffffe000a0ed2cc: autibsppc 0xfffffe000a0ed068
+ 0xfffffe000a06b8cc: autibsppc 0xfffffe000a06b668
  0xfffffe000a0ed360: add sp, sp, #0x90
- 0xfffffe000a0ed364: autibsppc 0xfffffe000a0ed068
+ 0xfffffe000a06b964: autibsppc 0xfffffe000a06b668
  0xfffffe000a0ed46c: add sp, sp, #0x90
- 0xfffffe000a0ed470: retabsppc 0xfffffe000a0ed068
+ 0xfffffe000a06ba70: retabsppc 0xfffffe000a06b668
  0xfffffe000a0ed4b0: add sp, sp, #0x90
- 0xfffffe000a0ed4b4: autibsppc 0xfffffe000a0ed068
+ 0xfffffe000a06bab4: autibsppc 0xfffffe000a06b668
```
##### `0xfffffe000a0e31f0` → `0xfffffe000a0617f0` (30 → 30 instrs)
```diff
  0xfffffe000a0e3228: ldp x22, x21, [sp], #0x30
- 0xfffffe000a0e322c: retabsppc 0xfffffe000a0e31f4
+ 0xfffffe000a06182c: retabsppc 0xfffffe000a0617f4
  0xfffffe000a0e3254: ldp x22, x21, [sp], #0x30
- 0xfffffe000a0e3258: autibsppc 0xfffffe000a0e31f4
+ 0xfffffe000a061858: autibsppc 0xfffffe000a0617f4
```
##### `0xfffffe000a0e8220` → `0xfffffe000a066820` (95 → 95 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0e826c: add sp, sp, #0x40
- 0xfffffe000a0e8270: retabsppc 0xfffffe000a0e8224
+ 0xfffffe000a066870: retabsppc 0xfffffe000a066824
  0xfffffe000a0e8338: add sp, sp, #0x40
- 0xfffffe000a0e833c: autibsppc 0xfffffe000a0e8224
+ 0xfffffe000a06693c: autibsppc 0xfffffe000a066824
```
##### `0xfffffe000a0e87d4` → `0xfffffe000a066dd4` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0e8818: add sp, sp, #0x40
- 0xfffffe000a0e881c: autibsppc 0xfffffe000a0e87d8
+ 0xfffffe000a066e1c: autibsppc 0xfffffe000a066dd8
  0xfffffe000a0e882c: add sp, sp, #0x40
- 0xfffffe000a0e8830: retabsppc 0xfffffe000a0e87d8
+ 0xfffffe000a066e30: retabsppc 0xfffffe000a066dd8
```
##### `0xfffffe000a0e8858` → `0xfffffe000a066e58` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0e889c: add sp, sp, #0x40
- 0xfffffe000a0e88a0: autibsppc 0xfffffe000a0e885c
+ 0xfffffe000a066ea0: autibsppc 0xfffffe000a066e5c
  0xfffffe000a0e88b0: add sp, sp, #0x40
- 0xfffffe000a0e88b4: retabsppc 0xfffffe000a0e885c
+ 0xfffffe000a066eb4: retabsppc 0xfffffe000a066e5c
```
##### `0xfffffe000a0e8d64` → `0xfffffe000a067364` (78 → 78 instrs — refs: '_iomdCacheReclaimStop', 'IODARTMapper', '(%s) %s::%s: result=%d,_reclaimScheduled=%d\n')
```diff
  0xfffffe000a0e8e2c: add sp, sp, #0x50
- 0xfffffe000a0e8e30: retabsppc 0xfffffe000a0e8d68
+ 0xfffffe000a067430: retabsppc 0xfffffe000a067368
  0xfffffe000a0e8e6c: add sp, sp, #0x50
- 0xfffffe000a0e8e70: autibsppc 0xfffffe000a0e8d68
+ 0xfffffe000a067470: autibsppc 0xfffffe000a067368
```
##### `0xfffffe000a0eb320` → `0xfffffe000a069920` (112 → 112 instrs — refs: '_iovmFree', 'IODARTMapper', '(%s) %s::%s: free request at 0x%08x has different number of ')
```diff
  0xfffffe000a0eb3f8: add sp, sp, #0xa0
- 0xfffffe000a0eb3fc: autibsppc 0xfffffe000a0eb324
+ 0xfffffe000a0699fc: autibsppc 0xfffffe000a069924
  0xfffffe000a0eb4b4: add sp, sp, #0xa0
- 0xfffffe000a0eb4b8: retabsppc 0xfffffe000a0eb324
+ 0xfffffe000a069ab8: retabsppc 0xfffffe000a069924
```
##### `0xfffffe000a0f1844` → `0xfffffe000a06fe44` (388 → 388 instrs — refs: 'retrieveVMLimits', 'externalMethod', 'IODARTMapperClient')
```diff
  0xfffffe000a0f1c60: add sp, sp, #0xa0
- 0xfffffe000a0f1c64: autibsppc 0xfffffe000a0f1848
+ 0xfffffe000a070264: autibsppc 0xfffffe000a06fe48
  0xfffffe000a0f1cac: add sp, sp, #0xa0
- 0xfffffe000a0f1cb0: retabsppc 0xfffffe000a0f1848
+ 0xfffffe000a0702b0: retabsppc 0xfffffe000a06fe48
```
##### `0xfffffe000a0e01d0` → `0xfffffe000a05e7d0` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a0e0214: ldp x29, x30, [sp], #0x10
- 0xfffffe000a0e0218: retabsppc 0xfffffe000a0e01d4
+ 0xfffffe000a05e818: retabsppc 0xfffffe000a05e7d4
```
##### `0xfffffe000a0e0224` → `0xfffffe000a05e824` (17 → 17 instrs — refs: 'dead-mappings')
```diff
  0xfffffe000a0e0260: ldp x29, x30, [sp], #0x10
- 0xfffffe000a0e0264: retabsppc 0xfffffe000a0e0228
+ 0xfffffe000a05e864: retabsppc 0xfffffe000a05e828
```
##### `0xfffffe000a0e0280` → `0xfffffe000a05e880` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a0e02c4: ldp x29, x30, [sp], #0x10
- 0xfffffe000a0e02c8: retabsppc 0xfffffe000a0e0284
+ 0xfffffe000a05e8c8: retabsppc 0xfffffe000a05e884
```
##### `0xfffffe000a0e0304` → `0xfffffe000a05e904` (367 → 367 instrs — refs: 'dart-options', 'smmu-options', 'manual-availability')
```diff
  0xfffffe000a0e0814: add sp, sp, #0x60
- 0xfffffe000a0e0818: retabsppc 0xfffffe000a0e0308
+ 0xfffffe000a05ee18: retabsppc 0xfffffe000a05e908
```
##### `0xfffffe000a0e08c0` → `0xfffffe000a05eec0` (31 → 31 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0e0904: add sp, sp, #0x30
- 0xfffffe000a0e0908: retabsppc 0xfffffe000a0e08c4
+ 0xfffffe000a05ef08: retabsppc 0xfffffe000a05eec4
```
##### `0xfffffe000a0e093c` → `0xfffffe000a05ef3c` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0e0a68: add sp, sp, #0x50
- 0xfffffe000a0e0a6c: autibsppc 0xfffffe000a0e0940
+ 0xfffffe000a05f06c: autibsppc 0xfffffe000a05ef40
```
##### `0xfffffe000a0e0aa0` → `0xfffffe000a05f0a0` (45 → 45 instrs)
```diff
  0xfffffe000a0e0b4c: ldp x22, x21, [sp], #0x30
- 0xfffffe000a0e0b50: retabsppc 0xfffffe000a0e0aa4
+ 0xfffffe000a05f150: retabsppc 0xfffffe000a05f0a4
```
##### `0xfffffe000a0e0b54` → `0xfffffe000a05f154` (13 → 13 instrs)
```diff
  0xfffffe000a0e0b80: ldp x20, x19, [sp], #0x20
- 0xfffffe000a0e0b84: retabsppc 0xfffffe000a0e0b58
+ 0xfffffe000a05f184: retabsppc 0xfffffe000a05f158
```
##### `0xfffffe000a0e0ba4` → `0xfffffe000a05f1a4` (39 → 39 instrs)
```diff
  0xfffffe000a0e0c34: ldp x22, x21, [sp], #0x30
- 0xfffffe000a0e0c38: autibsppc 0xfffffe000a0e0ba4
+ 0xfffffe000a05f238: autibsppc 0xfffffe000a05f1a4
```
##### `0xfffffe000a0e0c40` → `0xfffffe000a05f240` (60 → 60 instrs)
```diff
  0xfffffe000a0e0d28: ldp x22, x21, [sp], #0x30
- 0xfffffe000a0e0d2c: retabsppc 0xfffffe000a0e0c44
+ 0xfffffe000a05f32c: retabsppc 0xfffffe000a05f244
```
##### `0xfffffe000a0e0d30` → `0xfffffe000a05f330` (39 → 39 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0e0da0: add sp, sp, #0x40
- 0xfffffe000a0e0da4: retabsppc 0xfffffe000a0e0d34
+ 0xfffffe000a05f3a4: retabsppc 0xfffffe000a05f334
```
##### `0xfffffe000a0e0dfc` → `0xfffffe000a05f3fc` (209 → 209 instrs — refs: 'pt-region-%d', '/IODART.cpp', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a0e10a4: add sp, sp, #0x110
- 0xfffffe000a0e10a8: retabsppc 0xfffffe000a0e0e00
+ 0xfffffe000a05f6a8: retabsppc 0xfffffe000a05f400
```
##### `0xfffffe000a0e1140` → `0xfffffe000a05f740` (83 → 83 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0e1254: add sp, sp, #0x30
- 0xfffffe000a0e1258: retabsppc 0xfffffe000a0e1144
+ 0xfffffe000a05f858: retabsppc 0xfffffe000a05f744
```
##### `0xfffffe000a0e128c` → `0xfffffe000a05f88c` (77 → 77 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a0e1364: add sp, sp, #0x70
- 0xfffffe000a0e1368: retabsppc 0xfffffe000a0e1290
+ 0xfffffe000a05f968: retabsppc 0xfffffe000a05f890
```
##### `0xfffffe000a0e13c0` → `0xfffffe000a05f9c0` (109 → 109 instrs — refs: '%s(%d): L%u(%d) page table @ %p:\n', '  %016llx', '%s L%u(%d): %04X:')
```diff
  0xfffffe000a0e1488: add sp, sp, #0x1a0
- 0xfffffe000a0e148c: retabsppc 0xfffffe000a0e13c4
+ 0xfffffe000a05fa8c: retabsppc 0xfffffe000a05f9c4
```
##### `0xfffffe000a0e1574` → `0xfffffe000a05fb74` (50 → 50 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a0e15ec: add sp, sp, #0x30
- 0xfffffe000a0e15f0: retabsppc 0xfffffe000a0e1578
+ 0xfffffe000a05fbf0: retabsppc 0xfffffe000a05fb78
```
##### `0xfffffe000a0e163c` → `0xfffffe000a05fc3c` (648 → 648 instrs — refs: 'real-time', 'l%u-tt-%u', '/IODART.cpp')
```diff
  0xfffffe000a0e1f90: add sp, sp, #0x130
- 0xfffffe000a0e1f94: retabsppc 0xfffffe000a0e1640
+ 0xfffffe000a060594: retabsppc 0xfffffe000a05fc40
```
##### `0xfffffe000a0e20a8` → `0xfffffe000a0606a8` (57 → 57 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a0e213c: add sp, sp, #0x30
- 0xfffffe000a0e2140: retabsppc 0xfffffe000a0e20ac
+ 0xfffffe000a060740: retabsppc 0xfffffe000a0606ac
```
##### `0xfffffe000a0e21d8` → `0xfffffe000a0607d8` (43 → 43 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0e2258: add sp, sp, #0x40
- 0xfffffe000a0e225c: retabsppc 0xfffffe000a0e21dc
+ 0xfffffe000a06085c: retabsppc 0xfffffe000a0607dc
```
##### `0xfffffe000a0e22a8` → `0xfffffe000a0608a8` (42 → 42 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0e2318: add sp, sp, #0x40
- 0xfffffe000a0e231c: autibsppc 0xfffffe000a0e22ac
+ 0xfffffe000a06091c: autibsppc 0xfffffe000a0608ac
```
##### `0xfffffe000a0e27b0` → `0xfffffe000a060db0` (40 → 40 instrs)
```diff
  0xfffffe000a0e2848: ldp x24, x23, [sp], #0x40
- 0xfffffe000a0e284c: retabsppc 0xfffffe000a0e27b4
+ 0xfffffe000a060e4c: retabsppc 0xfffffe000a060db4
```
##### `0xfffffe000a0e2868` → `0xfffffe000a060e68` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0e29a0: add sp, sp, #0x70
- 0xfffffe000a0e29a4: retabsppc 0xfffffe000a0e286c
+ 0xfffffe000a060fa4: retabsppc 0xfffffe000a060e6c
```
##### `0xfffffe000a0e29cc` → `0xfffffe000a060fcc` (171 → 171 instrs — refs: '_errorHandlerUnregister', 'IODART', '(%s) %s::%s: client_function=%p,%p clientObject=%p,%p client')
```diff
  0xfffffe000a0e2c3c: add sp, sp, #0xd0
- 0xfffffe000a0e2c40: retabsppc 0xfffffe000a0e29d0
+ 0xfffffe000a061240: retabsppc 0xfffffe000a060fd0
```
##### `0xfffffe000a0e2cb4` → `0xfffffe000a0612b4` (13 → 13 instrs)
```diff
  0xfffffe000a0e2ce0: add sp, sp, #0x20
- 0xfffffe000a0e2ce4: retabsppc 0xfffffe000a0e2cb8
+ 0xfffffe000a0612e4: retabsppc 0xfffffe000a0612b8
```
##### `0xfffffe000a0e2ce8` → `0xfffffe000a0612e8` (19 → 19 instrs)
```diff
  0xfffffe000a0e2d2c: ldp x20, x19, [sp], #0x20
- 0xfffffe000a0e2d30: retabsppc 0xfffffe000a0e2cec
+ 0xfffffe000a061330: retabsppc 0xfffffe000a0612ec
```
##### `0xfffffe000a0e2dbc` → `0xfffffe000a0613bc` (19 → 19 instrs — refs: 'IODARTMapperNub')
```diff
  0xfffffe000a0e2e00: ldp x29, x30, [sp], #0x10
- 0xfffffe000a0e2e04: retabsppc 0xfffffe000a0e2dc0
+ 0xfffffe000a061404: retabsppc 0xfffffe000a0613c0
```
##### `0xfffffe000a0e2e10` → `0xfffffe000a061410` (14 → 14 instrs)
```diff
  0xfffffe000a0e2e40: ldp x29, x30, [sp], #0x10
- 0xfffffe000a0e2e44: retabsppc 0xfffffe000a0e2e14
+ 0xfffffe000a061444: retabsppc 0xfffffe000a061414
```
##### `0xfffffe000a0e2e48` → `0xfffffe000a061448` (14 → 14 instrs)
```diff
  0xfffffe000a0e2e78: ldp x29, x30, [sp], #0x10
- 0xfffffe000a0e2e7c: retabsppc 0xfffffe000a0e2e4c
+ 0xfffffe000a06147c: retabsppc 0xfffffe000a06144c
```
##### `0xfffffe000a0e2e90` → `0xfffffe000a061490` (15 → 15 instrs)
```diff
  0xfffffe000a0e2ec0: ldp x20, x19, [sp], #0x20
- 0xfffffe000a0e2ec4: autibsppc 0xfffffe000a0e2e94
+ 0xfffffe000a0614c4: autibsppc 0xfffffe000a061494
```
##### `0xfffffe000a0e2ef4` → `0xfffffe000a0614f4` (19 → 19 instrs — refs: 'IODARTMapperNub')
```diff
  0xfffffe000a0e2f38: ldp x29, x30, [sp], #0x10
- 0xfffffe000a0e2f3c: retabsppc 0xfffffe000a0e2ef8
+ 0xfffffe000a06153c: retabsppc 0xfffffe000a0614f8
```
##### `0xfffffe000a0e2f40` → `0xfffffe000a061540` (27 → 27 instrs)
```diff
  0xfffffe000a0e2fa4: ldp x20, x19, [sp], #0x20
- 0xfffffe000a0e2fa8: retabsppc 0xfffffe000a0e2f44
+ 0xfffffe000a0615a8: retabsppc 0xfffffe000a061544
```
</details>
