# DART High-Level Diff: 27.2 (24B119) → 27.3 beta (24C5037i)

## Kext Overview

| Kext | Status | Functions (Old → New) | Changed / Added / Removed | Strings (+/-) |
| :--- | :--- | :---: | :---: | :---: |
| `com.apple.driver.AudioSharedDARTMapperProxy` | `changed` | `158 → 158` | `59 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.IODARTFamily` | `changed` | `398 → 398` | `214 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.AppleGen3DART` | `added` | — | — | — |
| `com.apple.driver.AppleT8110DART` | `removed` | — | — | — |

## `com.apple.driver.AudioSharedDARTMapperProxy` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe0007da4c10` → `0xfffffe0007dc82c0`
- **Semantic Strings**: `32` → `32` (+0 / -0)

### Section Deltas

| Section | Old Size | New Size | Delta |
| :--- | ---: | ---: | ---: |
| `__TEXT.__const` | `0x20` (32) | `0x20` (32) | `0` |
| `__TEXT.__cstring` | `0x8e9` (2281) | `0x8e9` (2281) | `0` |
| `__TEXT.__os_log` | `0xf8` (248) | `0xf8` (248) | `0` |
| `__TEXT_EXEC.__text` | `0x5afc` (23292) | `0x5afc` (23292) | `0` |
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

- **Functions**: `158` → `158` (`identical=99`, `changed=59`, `added=0`, `removed=0`)

#### Changed Functions

| Old VA | New VA | Instrs (Old → New) | Changed Ops | Referenced Strings |
| :--- | :--- | :---: | ---: | :--- |
| `0xfffffe000a9478c0` | `0xfffffe000a9f2d20` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a947914` | `0xfffffe000a9f2d74` | `15 → 15` | `1` | — |
| `0xfffffe000a947950` | `0xfffffe000a9f2db0` | `15 → 15` | `1` | — |
| `0xfffffe000a94798c` | `0xfffffe000a9f2dec` | `38 → 38` | `1` | — |
| `0xfffffe000a947a24` | `0xfffffe000a9f2e84` | `38 → 38` | `1` | — |
| `0xfffffe000a947abc` | `0xfffffe000a9f2f1c` | `15 → 15` | `1` | — |
| `0xfffffe000a947b20` | `0xfffffe000a9f2f80` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a947b6c` | `0xfffffe000a9f2fcc` | `28 → 28` | `1` | — |
| `0xfffffe000a947bf0` | `0xfffffe000a9f3050` | `24 → 24` | `1` | — |
| `0xfffffe000a947c50` | `0xfffffe000a9f30b0` | `24 → 24` | `1` | — |
| `0xfffffe000a947cb0` | `0xfffffe000a9f3110` | `156 → 156` | `1` | — |
| `0xfffffe000a947f20` | `0xfffffe000a9f3380` | `56 → 56` | `1` | — |
| `0xfffffe000a948000` | `0xfffffe000a9f3460` | `106 → 106` | `1` | — |
| `0xfffffe000a9481a8` | `0xfffffe000a9f3608` | `21 → 21` | `1` | — |
| `0xfffffe000a948220` | `0xfffffe000a9f3680` | `21 → 21` | `1` | — |
| `0xfffffe000a948274` | `0xfffffe000a9f36d4` | `18 → 18` | `1` | — |
| `0xfffffe000a9482bc` | `0xfffffe000a9f371c` | `15 → 15` | `1` | — |
| `0xfffffe000a948300` | `0xfffffe000a9f3760` | `21 → 21` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a948364` | `0xfffffe000a9f37c4` | `7 → 7` | `1` | `/Library/Caches/com.apple.xbs/86B9E49E-EFB2-46FD-94DF-72AE05725D…`, `/Library/Caches/com.apple.xbs/E09B40F7-0D75-4ECD-B640-2994ACE89F…` |
| `0xfffffe000a9483b0` | `0xfffffe000a9f3810` | `51 → 51` | `1` | — |
| `0xfffffe000a94847c` | `0xfffffe000a9f38dc` | `65 → 65` | `1` | — |
| `0xfffffe000a94896c` | `0xfffffe000a9f3dcc` | `230 → 230` | `1` | — |
| `0xfffffe000a949078` | `0xfffffe000a9f44d8` | `210 → 210` | `1` | — |
| `0xfffffe000a9493c0` | `0xfffffe000a9f4820` | `210 → 210` | `1` | — |
| `0xfffffe000a949708` | `0xfffffe000a9f4b68` | `22 → 22` | `1` | — |
| `0xfffffe000a949760` | `0xfffffe000a9f4bc0` | `29 → 29` | `1` | — |
| `0xfffffe000a9497f0` | `0xfffffe000a9f4c50` | `11 → 11` | `1` | — |
| `0xfffffe000a94981c` | `0xfffffe000a9f4c7c` | `47 → 47` | `1` | — |
| `0xfffffe000a9498d8` | `0xfffffe000a9f4d38` | `407 → 407` | `1` | — |
| `0xfffffe000a949f34` | `0xfffffe000a9f5394` | `174 → 174` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a94a1ec` | `0xfffffe000a9f564c` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a94a47c` | `0xfffffe000a9f58dc` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a94a718` | `0xfffffe000a9f5b78` | `139 → 139` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a94a944` | `0xfffffe000a9f5da4` | `152 → 152` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a94acb0` | `0xfffffe000a9f6110` | `151 → 151` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a94af0c` | `0xfffffe000a9f636c` | `170 → 170` | `1` | — |
| `0xfffffe000a94b1c0` | `0xfffffe000a9f6620` | `95 → 95` | `1` | — |
| `0xfffffe000a94b33c` | `0xfffffe000a9f679c` | `115 → 115` | `1` | — |
| `0xfffffe000a94b514` | `0xfffffe000a9f6974` | `93 → 93` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a94b688` | `0xfffffe000a9f6ae8` | `102 → 102` | `1` | — |
| `0xfffffe000a94b820` | `0xfffffe000a9f6c80` | `57 → 57` | `1` | — |
| `0xfffffe000a94b904` | `0xfffffe000a9f6d64` | `285 → 285` | `1` | — |
| `0xfffffe000a94bd78` | `0xfffffe000a9f71d8` | `145 → 145` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a94bfbc` | `0xfffffe000a9f741c` | `90 → 90` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a94c130` | `0xfffffe000a9f7590` | `142 → 142` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a94c368` | `0xfffffe000a9f77c8` | `89 → 89` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a94c4d8` | `0xfffffe000a9f7938` | `64 → 64` | `1` | — |
| `0xfffffe000a94c5d8` | `0xfffffe000a9f7a38` | `89 → 89` | `1` | — |
| `0xfffffe000a94c73c` | `0xfffffe000a9f7b9c` | `102 → 102` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a94c8d4` | `0xfffffe000a9f7d34` | `101 → 101` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a94ca68` | `0xfffffe000a9f7ec8` | `81 → 81` | `1` | — |
| `0xfffffe000a94cc98` | `0xfffffe000a9f80f8` | `26 → 26` | `1` | `started` |
| `0xfffffe000a94cd00` | `0xfffffe000a9f8160` | `24 → 24` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a94cd60` | `0xfffffe000a9f81c0` | `25 → 25` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a94cdc4` | `0xfffffe000a9f8224` | `26 → 26` | `1` | `!((mExclaveCommsEndpoint) == nullptr)` |
| `0xfffffe000a94ce2c` | `0xfffffe000a9f828c` | `26 → 26` | `1` | `!((mWorkLoop) == nullptr)` |
| `0xfffffe000a94ce94` | `0xfffffe000a9f82f4` | `26 → 26` | `1` | `!((provider) == nullptr)` |
| `0xfffffe000a94cefc` | `0xfffffe000a9f835c` | `26 → 26` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a94cf64` | `0xfffffe000a9f83c4` | `26 → 26` | `1` | `ret = ret == 0 ` |

<details>
<summary><i>View normalized instruction diffs (top 40 of 59)</i></summary>

##### `0xfffffe000a9478c0` → `0xfffffe000a9f2d20` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a947904: ldp x29, x30, [sp], #0x10
- 0xfffffe000a947908: retabsppc 0xfffffe000a9478c4
+ 0xfffffe000a9f2d68: retabsppc 0xfffffe000a9f2d24
```
##### `0xfffffe000a947914` → `0xfffffe000a9f2d74` (15 → 15 instrs)
```diff
  0xfffffe000a947948: ldp x29, x30, [sp], #0x10
- 0xfffffe000a94794c: retabsppc 0xfffffe000a947918
+ 0xfffffe000a9f2dac: retabsppc 0xfffffe000a9f2d78
```
##### `0xfffffe000a947950` → `0xfffffe000a9f2db0` (15 → 15 instrs)
```diff
  0xfffffe000a947984: ldp x29, x30, [sp], #0x10
- 0xfffffe000a947988: retabsppc 0xfffffe000a947954
+ 0xfffffe000a9f2de8: retabsppc 0xfffffe000a9f2db4
```
##### `0xfffffe000a94798c` → `0xfffffe000a9f2dec` (38 → 38 instrs)
```diff
  0xfffffe000a947a18: ldp x20, x19, [sp], #0x20
- 0xfffffe000a947a1c: autibsppc 0xfffffe000a947990
+ 0xfffffe000a9f2e7c: autibsppc 0xfffffe000a9f2df0
```
##### `0xfffffe000a947a24` → `0xfffffe000a9f2e84` (38 → 38 instrs)
```diff
  0xfffffe000a947ab0: ldp x20, x19, [sp], #0x20
- 0xfffffe000a947ab4: autibsppc 0xfffffe000a947a28
+ 0xfffffe000a9f2f14: autibsppc 0xfffffe000a9f2e88
```
##### `0xfffffe000a947abc` → `0xfffffe000a9f2f1c` (15 → 15 instrs)
```diff
  0xfffffe000a947aec: ldp x20, x19, [sp], #0x20
- 0xfffffe000a947af0: autibsppc 0xfffffe000a947ac0
+ 0xfffffe000a9f2f50: autibsppc 0xfffffe000a9f2f20
```
##### `0xfffffe000a947b20` → `0xfffffe000a9f2f80` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a947b64: ldp x29, x30, [sp], #0x10
- 0xfffffe000a947b68: retabsppc 0xfffffe000a947b24
+ 0xfffffe000a9f2fc8: retabsppc 0xfffffe000a9f2f84
```
##### `0xfffffe000a947b6c` → `0xfffffe000a9f2fcc` (28 → 28 instrs)
```diff
  0xfffffe000a947bd4: ldp x20, x19, [sp], #0x20
- 0xfffffe000a947bd8: retabsppc 0xfffffe000a947b70
+ 0xfffffe000a9f3038: retabsppc 0xfffffe000a9f2fd0
```
##### `0xfffffe000a947bf0` → `0xfffffe000a9f3050` (24 → 24 instrs)
```diff
  0xfffffe000a947c48: ldp x20, x19, [sp], #0x20
- 0xfffffe000a947c4c: retabsppc 0xfffffe000a947bf4
+ 0xfffffe000a9f30ac: retabsppc 0xfffffe000a9f3054
```
##### `0xfffffe000a947c50` → `0xfffffe000a9f30b0` (24 → 24 instrs)
```diff
  0xfffffe000a947ca8: ldp x20, x19, [sp], #0x20
- 0xfffffe000a947cac: retabsppc 0xfffffe000a947c54
+ 0xfffffe000a9f310c: retabsppc 0xfffffe000a9f30b4
```
##### `0xfffffe000a947cb0` → `0xfffffe000a9f3110` (156 → 156 instrs)
```diff
  0xfffffe000a947f18: add sp, sp, #0x40
- 0xfffffe000a947f1c: retabsppc 0xfffffe000a947cb4
+ 0xfffffe000a9f337c: retabsppc 0xfffffe000a9f3114
```
##### `0xfffffe000a947f20` → `0xfffffe000a9f3380` (56 → 56 instrs)
```diff
  0xfffffe000a947ff8: add sp, sp, #0xa0
- 0xfffffe000a947ffc: retabsppc 0xfffffe000a947f24
+ 0xfffffe000a9f345c: retabsppc 0xfffffe000a9f3384
```
##### `0xfffffe000a948000` → `0xfffffe000a9f3460` (106 → 106 instrs)
```diff
  0xfffffe000a948178: add sp, sp, #0x70
- 0xfffffe000a94817c: retabsppc 0xfffffe000a948004
+ 0xfffffe000a9f35dc: retabsppc 0xfffffe000a9f3464
```
##### `0xfffffe000a9481a8` → `0xfffffe000a9f3608` (21 → 21 instrs)
```diff
  0xfffffe000a9481f4: add sp, sp, #0x30
- 0xfffffe000a9481f8: retabsppc 0xfffffe000a9481ac
+ 0xfffffe000a9f3658: retabsppc 0xfffffe000a9f360c
```
##### `0xfffffe000a948220` → `0xfffffe000a9f3680` (21 → 21 instrs)
```diff
  0xfffffe000a94826c: add sp, sp, #0x30
- 0xfffffe000a948270: retabsppc 0xfffffe000a948224
+ 0xfffffe000a9f36d0: retabsppc 0xfffffe000a9f3684
```
##### `0xfffffe000a948274` → `0xfffffe000a9f36d4` (18 → 18 instrs)
```diff
  0xfffffe000a9482b0: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9482b4: autibsppc 0xfffffe000a948278
+ 0xfffffe000a9f3714: autibsppc 0xfffffe000a9f36d8
```
##### `0xfffffe000a9482bc` → `0xfffffe000a9f371c` (15 → 15 instrs)
```diff
  0xfffffe000a9482ec: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9482f0: autibsppc 0xfffffe000a9482c0
+ 0xfffffe000a9f3750: autibsppc 0xfffffe000a9f3720
```
##### `0xfffffe000a948300` → `0xfffffe000a9f3760` (21 → 21 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a94834c: ldp x29, x30, [sp], #0x10
- 0xfffffe000a948350: retabsppc 0xfffffe000a948304
+ 0xfffffe000a9f37b0: retabsppc 0xfffffe000a9f3764
```
##### `0xfffffe000a948364` → `0xfffffe000a9f37c4` (7 → 7 instrs — refs: '/Library/Caches/com.apple.xbs/86B9E49E-EFB2-46FD-94DF-72AE05', '/Library/Caches/com.apple.xbs/E09B40F7-0D75-4ECD-B640-2994AC')
```diff
  0xfffffe000a948368: adrp x8, 0xfffffe0007da5000
- 0xfffffe000a94836c: add x8, x8, #0x30a
+ 0xfffffe000a9f37cc: add x8, x8, #0x9ba
```
##### `0xfffffe000a9483b0` → `0xfffffe000a9f3810` (51 → 51 instrs)
```diff
  0xfffffe000a948470: add sp, sp, #0xf0
- 0xfffffe000a948474: retabsppc 0xfffffe000a9483b4
+ 0xfffffe000a9f38d4: retabsppc 0xfffffe000a9f3814
```
##### `0xfffffe000a94847c` → `0xfffffe000a9f38dc` (65 → 65 instrs)
```diff
  0xfffffe000a948574: add sp, sp, #0x110
- 0xfffffe000a948578: retabsppc 0xfffffe000a948480
+ 0xfffffe000a9f39d8: retabsppc 0xfffffe000a9f38e0
```
##### `0xfffffe000a94896c` → `0xfffffe000a9f3dcc` (230 → 230 instrs)
```diff
  0xfffffe000a948cf4: add sp, sp, #0x150
- 0xfffffe000a948cf8: retabsppc 0xfffffe000a948970
+ 0xfffffe000a9f4158: retabsppc 0xfffffe000a9f3dd0
```
##### `0xfffffe000a949078` → `0xfffffe000a9f44d8` (210 → 210 instrs)
```diff
  0xfffffe000a9493b0: add sp, sp, #0x130
- 0xfffffe000a9493b4: retabsppc 0xfffffe000a94907c
+ 0xfffffe000a9f4814: retabsppc 0xfffffe000a9f44dc
```
##### `0xfffffe000a9493c0` → `0xfffffe000a9f4820` (210 → 210 instrs)
```diff
  0xfffffe000a9496f8: add sp, sp, #0x130
- 0xfffffe000a9496fc: retabsppc 0xfffffe000a9493c4
+ 0xfffffe000a9f4b5c: retabsppc 0xfffffe000a9f4824
```
##### `0xfffffe000a949708` → `0xfffffe000a9f4b68` (22 → 22 instrs)
```diff
  0xfffffe000a949758: ldp x20, x19, [sp], #0x20
- 0xfffffe000a94975c: retabsppc 0xfffffe000a94970c
+ 0xfffffe000a9f4bbc: retabsppc 0xfffffe000a9f4b6c
```
##### `0xfffffe000a949760` → `0xfffffe000a9f4bc0` (29 → 29 instrs)
```diff
  0xfffffe000a9497cc: ldp x22, x21, [sp], #0x30
- 0xfffffe000a9497d0: retabsppc 0xfffffe000a949764
+ 0xfffffe000a9f4c30: retabsppc 0xfffffe000a9f4bc4
```
##### `0xfffffe000a9497f0` → `0xfffffe000a9f4c50` (11 → 11 instrs)
```diff
  0xfffffe000a949814: add sp, sp, #0x20
- 0xfffffe000a949818: retabsppc 0xfffffe000a9497f4
+ 0xfffffe000a9f4c78: retabsppc 0xfffffe000a9f4c54
```
##### `0xfffffe000a94981c` → `0xfffffe000a9f4c7c` (47 → 47 instrs)
```diff
  0xfffffe000a9498d0: add sp, sp, #0x60
- 0xfffffe000a9498d4: retabsppc 0xfffffe000a949820
+ 0xfffffe000a9f4d34: retabsppc 0xfffffe000a9f4c80
```
##### `0xfffffe000a9498d8` → `0xfffffe000a9f4d38` (407 → 407 instrs)
```diff
  0xfffffe000a949f00: add sp, sp, #0xf0
- 0xfffffe000a949f04: retabsppc 0xfffffe000a9498dc
+ 0xfffffe000a9f5364: retabsppc 0xfffffe000a9f4d3c
```
##### `0xfffffe000a949f34` → `0xfffffe000a9f5394` (174 → 174 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a94a1c0: add sp, sp, #0x60
- 0xfffffe000a94a1c4: retabsppc 0xfffffe000a949f38
+ 0xfffffe000a9f5624: retabsppc 0xfffffe000a9f5398
```
##### `0xfffffe000a94a1ec` → `0xfffffe000a9f564c` (164 → 164 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a94a450: add sp, sp, #0x60
- 0xfffffe000a94a454: retabsppc 0xfffffe000a94a1f0
+ 0xfffffe000a9f58b4: retabsppc 0xfffffe000a9f5650
```
##### `0xfffffe000a94a47c` → `0xfffffe000a9f58dc` (164 → 164 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a94a6e0: add sp, sp, #0x60
- 0xfffffe000a94a6e4: retabsppc 0xfffffe000a94a480
+ 0xfffffe000a9f5b44: retabsppc 0xfffffe000a9f58e0
```
##### `0xfffffe000a94a718` → `0xfffffe000a9f5b78` (139 → 139 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a94a8d8: add sp, sp, #0x120
- 0xfffffe000a94a8dc: retabsppc 0xfffffe000a94a71c
+ 0xfffffe000a9f5d3c: retabsppc 0xfffffe000a9f5b7c
```
##### `0xfffffe000a94a944` → `0xfffffe000a9f5da4` (152 → 152 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffe000a94ab60: add sp, sp, #0x130
- 0xfffffe000a94ab64: retabsppc 0xfffffe000a94a948
+ 0xfffffe000a9f5fc4: retabsppc 0xfffffe000a9f5da8
```
##### `0xfffffe000a94acb0` → `0xfffffe000a9f6110` (151 → 151 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a94aed0: add sp, sp, #0x120
- 0xfffffe000a94aed4: retabsppc 0xfffffe000a94acb4
+ 0xfffffe000a9f6334: retabsppc 0xfffffe000a9f6114
```
##### `0xfffffe000a94af0c` → `0xfffffe000a9f636c` (170 → 170 instrs)
```diff
  0xfffffe000a94b190: add sp, sp, #0x140
- 0xfffffe000a94b194: retabsppc 0xfffffe000a94af10
+ 0xfffffe000a9f65f4: retabsppc 0xfffffe000a9f6370
```
##### `0xfffffe000a94b1c0` → `0xfffffe000a9f6620` (95 → 95 instrs)
```diff
  0xfffffe000a94b328: add sp, sp, #0xf0
- 0xfffffe000a94b32c: retabsppc 0xfffffe000a94b1c4
+ 0xfffffe000a9f678c: retabsppc 0xfffffe000a9f6624
```
##### `0xfffffe000a94b33c` → `0xfffffe000a9f679c` (115 → 115 instrs)
```diff
  0xfffffe000a94b4fc: add sp, sp, #0x160
- 0xfffffe000a94b500: retabsppc 0xfffffe000a94b340
+ 0xfffffe000a9f6960: retabsppc 0xfffffe000a9f67a0
```
##### `0xfffffe000a94b514` → `0xfffffe000a9f6974` (93 → 93 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a94b65c: add sp, sp, #0x120
- 0xfffffe000a94b660: retabsppc 0xfffffe000a94b518
+ 0xfffffe000a9f6ac0: retabsppc 0xfffffe000a9f6978
```
##### `0xfffffe000a94b688` → `0xfffffe000a9f6ae8` (102 → 102 instrs)
```diff
  0xfffffe000a94b80c: add sp, sp, #0x110
- 0xfffffe000a94b810: retabsppc 0xfffffe000a94b68c
+ 0xfffffe000a9f6c70: retabsppc 0xfffffe000a9f6aec
```
</details>

## `com.apple.driver.IODARTFamily` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe00079c53b0` → `0xfffffe00079e4990`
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
| `0xfffffe000a039a50` | `0xfffffe000a0e2350` | `280 → 280` | `7` | — |
| `0xfffffe000a044764` | `0xfffffe000a0ed064` | `375 → 375` | `4` | `callPlatformFunction`, `IODARTMapper`, `(%s) %s::%s: passed object %p is not IODARTVMAllocator\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a03a8f0` | `0xfffffe000a0e31f0` | `30 → 30` | `2` | — |
| `0xfffffe000a03f920` | `0xfffffe000a0e8220` | `95 → 95` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a03fed4` | `0xfffffe000a0e87d4` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a03ff58` | `0xfffffe000a0e8858` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a040464` | `0xfffffe000a0e8d64` | `78 → 78` | `2` | `_iomdCacheReclaimStop`, `IODARTMapper`, `(%s) %s::%s: result=%d,_reclaimScheduled=%d\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a042a20` | `0xfffffe000a0eb320` | `112 → 112` | `2` | `_iovmFree`, `IODARTMapper`, `(%s) %s::%s: free request at 0x%08x has different number of clie…`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a048f44` | `0xfffffe000a0f1844` | `388 → 388` | `2` | `retrieveVMLimits`, `externalMethod`, `IODARTMapperClient`, `(%s) %s::%s: GetAllocations: no structure or descriptor\n` |
| `0xfffffe000a0378d0` | `0xfffffe000a0e01d0` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a037924` | `0xfffffe000a0e0224` | `17 → 17` | `1` | `dead-mappings` |
| `0xfffffe000a037980` | `0xfffffe000a0e0280` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a037a04` | `0xfffffe000a0e0304` | `367 → 367` | `1` | `dart-options`, `smmu-options`, `manual-availability`, `relaxed-rw-protections`, +12 more |
| `0xfffffe000a037fc0` | `0xfffffe000a0e08c0` | `31 → 31` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a03803c` | `0xfffffe000a0e093c` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0381a0` | `0xfffffe000a0e0aa0` | `45 → 45` | `1` | — |
| `0xfffffe000a038254` | `0xfffffe000a0e0b54` | `13 → 13` | `1` | — |
| `0xfffffe000a0382a4` | `0xfffffe000a0e0ba4` | `39 → 39` | `1` | — |
| `0xfffffe000a038340` | `0xfffffe000a0e0c40` | `60 → 60` | `1` | — |
| `0xfffffe000a038430` | `0xfffffe000a0e0d30` | `39 → 39` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0384fc` | `0xfffffe000a0e0dfc` | `209 → 209` | `1` | `pt-region-%d`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a038840` | `0xfffffe000a0e1140` | `83 → 83` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a03898c` | `0xfffffe000a0e128c` | `77 → 77` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a038ac0` | `0xfffffe000a0e13c0` | `109 → 109` | `1` | `%s(%d): L%u(%d) page table @ %p:\n`, `  %016llx`, `%s L%u(%d): %04X:`, `%s\n` |
| `0xfffffe000a038c74` | `0xfffffe000a0e1574` | `50 → 50` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a038d3c` | `0xfffffe000a0e163c` | `648 → 648` | `1` | `real-time`, `l%u-tt-%u`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, +3 more |
| `0xfffffe000a0397a8` | `0xfffffe000a0e20a8` | `57 → 57` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a0398d8` | `0xfffffe000a0e21d8` | `43 → 43` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0399a8` | `0xfffffe000a0e22a8` | `42 → 42` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a039eb0` | `0xfffffe000a0e27b0` | `40 → 40` | `1` | — |
| `0xfffffe000a039f68` | `0xfffffe000a0e2868` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a03a0cc` | `0xfffffe000a0e29cc` | `171 → 171` | `1` | `_errorHandlerUnregister`, `IODART`, `(%s) %s::%s: client_function=%p,%p clientObject=%p,%p clientOpti…`, `/IODART.cpp`, +1 more |
| `0xfffffe000a03a3b4` | `0xfffffe000a0e2cb4` | `13 → 13` | `1` | — |
| `0xfffffe000a03a3e8` | `0xfffffe000a0e2ce8` | `19 → 19` | `1` | — |
| `0xfffffe000a03a4bc` | `0xfffffe000a0e2dbc` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a03a510` | `0xfffffe000a0e2e10` | `14 → 14` | `1` | — |
| `0xfffffe000a03a548` | `0xfffffe000a0e2e48` | `14 → 14` | `1` | — |
| `0xfffffe000a03a590` | `0xfffffe000a0e2e90` | `15 → 15` | `1` | — |
| `0xfffffe000a03a5f4` | `0xfffffe000a0e2ef4` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a03a640` | `0xfffffe000a0e2f40` | `27 → 27` | `1` | — |
| `0xfffffe000a03a6c0` | `0xfffffe000a0e2fc0` | `23 → 23` | `1` | — |
| `0xfffffe000a03a71c` | `0xfffffe000a0e301c` | `23 → 23` | `1` | — |
| `0xfffffe000a03a778` | `0xfffffe000a0e3078` | `27 → 27` | `1` | — |
| `0xfffffe000a03a7e4` | `0xfffffe000a0e30e4` | `45 → 45` | `1` | — |
| `0xfffffe000a03a898` | `0xfffffe000a0e3198` | `22 → 22` | `1` | — |
| `0xfffffe000a03aa38` | `0xfffffe000a0e3338` | `38 → 38` | `1` | `IODART`, `IODARTMapperNub` |
| `0xfffffe000a03aad0` | `0xfffffe000a0e33d0` | `12 → 12` | `1` | — |
| `0xfffffe000a03ab1c` | `0xfffffe000a0e341c` | `19 → 19` | `1` | `IODARTClient` |
| `0xfffffe000a03ab70` | `0xfffffe000a0e3470` | `14 → 14` | `1` | — |
| `0xfffffe000a03aba8` | `0xfffffe000a0e34a8` | `14 → 14` | `1` | — |
| `0xfffffe000a03abf0` | `0xfffffe000a0e34f0` | `15 → 15` | `1` | — |
| `0xfffffe000a03ac54` | `0xfffffe000a0e3554` | `19 → 19` | `1` | `IODARTClient` |
| `0xfffffe000a03aca0` | `0xfffffe000a0e35a0` | `27 → 27` | `1` | — |
| `0xfffffe000a03ad20` | `0xfffffe000a0e3620` | `23 → 23` | `1` | — |
| `0xfffffe000a03ad7c` | `0xfffffe000a0e367c` | `23 → 23` | `1` | — |
| `0xfffffe000a03ade0` | `0xfffffe000a0e36e0` | `33 → 33` | `1` | — |
| `0xfffffe000a03ae64` | `0xfffffe000a0e3764` | `77 → 77` | `1` | `destroyMapper` |
| `0xfffffe000a03af98` | `0xfffffe000a0e3898` | `32 → 32` | `1` | — |
| `0xfffffe000a03b018` | `0xfffffe000a0e3918` | `96 → 96` | `1` | `_mapClientBuffer`, `IODARTClient`, `(%s) %s::%s: descriptor map failed\n`, `/IODARTClient.cpp`, +1 more |
| `0xfffffe000a03b198` | `0xfffffe000a0e3a98` | `62 → 62` | `1` | — |
| … | … | … | … | _154 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 214)</i></summary>

##### `0xfffffe000a039a50` → `0xfffffe000a0e2350` (280 → 280 instrs)
```diff
  0xfffffe000a039afc: ldp x26, x25, [sp], #0x50
- 0xfffffe000a039b00: autibsppc 0xfffffe000a039a54
+ 0xfffffe000a0e2400: autibsppc 0xfffffe000a0e2354
  0xfffffe000a039b48: ldp x26, x25, [sp], #0x50
- 0xfffffe000a039b4c: autibsppc 0xfffffe000a039a54
+ 0xfffffe000a0e244c: autibsppc 0xfffffe000a0e2354
  0xfffffe000a039b80: ldp x26, x25, [sp], #0x50
- 0xfffffe000a039b84: retabsppc 0xfffffe000a039a54
+ 0xfffffe000a0e2484: retabsppc 0xfffffe000a0e2354
  0xfffffe000a039c6c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a039c70: autibsppc 0xfffffe000a039a54
+ 0xfffffe000a0e2570: autibsppc 0xfffffe000a0e2354
  0xfffffe000a039d40: ldp x26, x25, [sp], #0x50
- 0xfffffe000a039d44: autibsppc 0xfffffe000a039a54
+ 0xfffffe000a0e2644: autibsppc 0xfffffe000a0e2354
  0xfffffe000a039de8: ldp x26, x25, [sp], #0x50
- 0xfffffe000a039dec: autibsppc 0xfffffe000a039a54
+ 0xfffffe000a0e26ec: autibsppc 0xfffffe000a0e2354
  0xfffffe000a039e9c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a039ea0: autibsppc 0xfffffe000a039a54
+ 0xfffffe000a0e27a0: autibsppc 0xfffffe000a0e2354
```
##### `0xfffffe000a044764` → `0xfffffe000a0ed064` (375 → 375 instrs — refs: 'callPlatformFunction', 'IODARTMapper', '(%s) %s::%s: passed object %p is not IODARTVMAllocator\n')
```diff
  0xfffffe000a0449c8: add sp, sp, #0x90
- 0xfffffe000a0449cc: autibsppc 0xfffffe000a044768
+ 0xfffffe000a0ed2cc: autibsppc 0xfffffe000a0ed068
  0xfffffe000a044a60: add sp, sp, #0x90
- 0xfffffe000a044a64: autibsppc 0xfffffe000a044768
+ 0xfffffe000a0ed364: autibsppc 0xfffffe000a0ed068
  0xfffffe000a044b6c: add sp, sp, #0x90
- 0xfffffe000a044b70: retabsppc 0xfffffe000a044768
+ 0xfffffe000a0ed470: retabsppc 0xfffffe000a0ed068
  0xfffffe000a044bb0: add sp, sp, #0x90
- 0xfffffe000a044bb4: autibsppc 0xfffffe000a044768
+ 0xfffffe000a0ed4b4: autibsppc 0xfffffe000a0ed068
```
##### `0xfffffe000a03a8f0` → `0xfffffe000a0e31f0` (30 → 30 instrs)
```diff
  0xfffffe000a03a928: ldp x22, x21, [sp], #0x30
- 0xfffffe000a03a92c: retabsppc 0xfffffe000a03a8f4
+ 0xfffffe000a0e322c: retabsppc 0xfffffe000a0e31f4
  0xfffffe000a03a954: ldp x22, x21, [sp], #0x30
- 0xfffffe000a03a958: autibsppc 0xfffffe000a03a8f4
+ 0xfffffe000a0e3258: autibsppc 0xfffffe000a0e31f4
```
##### `0xfffffe000a03f920` → `0xfffffe000a0e8220` (95 → 95 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a03f96c: add sp, sp, #0x40
- 0xfffffe000a03f970: retabsppc 0xfffffe000a03f924
+ 0xfffffe000a0e8270: retabsppc 0xfffffe000a0e8224
  0xfffffe000a03fa38: add sp, sp, #0x40
- 0xfffffe000a03fa3c: autibsppc 0xfffffe000a03f924
+ 0xfffffe000a0e833c: autibsppc 0xfffffe000a0e8224
```
##### `0xfffffe000a03fed4` → `0xfffffe000a0e87d4` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a03ff18: add sp, sp, #0x40
- 0xfffffe000a03ff1c: autibsppc 0xfffffe000a03fed8
+ 0xfffffe000a0e881c: autibsppc 0xfffffe000a0e87d8
  0xfffffe000a03ff2c: add sp, sp, #0x40
- 0xfffffe000a03ff30: retabsppc 0xfffffe000a03fed8
+ 0xfffffe000a0e8830: retabsppc 0xfffffe000a0e87d8
```
##### `0xfffffe000a03ff58` → `0xfffffe000a0e8858` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a03ff9c: add sp, sp, #0x40
- 0xfffffe000a03ffa0: autibsppc 0xfffffe000a03ff5c
+ 0xfffffe000a0e88a0: autibsppc 0xfffffe000a0e885c
  0xfffffe000a03ffb0: add sp, sp, #0x40
- 0xfffffe000a03ffb4: retabsppc 0xfffffe000a03ff5c
+ 0xfffffe000a0e88b4: retabsppc 0xfffffe000a0e885c
```
##### `0xfffffe000a040464` → `0xfffffe000a0e8d64` (78 → 78 instrs — refs: '_iomdCacheReclaimStop', 'IODARTMapper', '(%s) %s::%s: result=%d,_reclaimScheduled=%d\n')
```diff
  0xfffffe000a04052c: add sp, sp, #0x50
- 0xfffffe000a040530: retabsppc 0xfffffe000a040468
+ 0xfffffe000a0e8e30: retabsppc 0xfffffe000a0e8d68
  0xfffffe000a04056c: add sp, sp, #0x50
- 0xfffffe000a040570: autibsppc 0xfffffe000a040468
+ 0xfffffe000a0e8e70: autibsppc 0xfffffe000a0e8d68
```
##### `0xfffffe000a042a20` → `0xfffffe000a0eb320` (112 → 112 instrs — refs: '_iovmFree', 'IODARTMapper', '(%s) %s::%s: free request at 0x%08x has different number of ')
```diff
  0xfffffe000a042af8: add sp, sp, #0xa0
- 0xfffffe000a042afc: autibsppc 0xfffffe000a042a24
+ 0xfffffe000a0eb3fc: autibsppc 0xfffffe000a0eb324
  0xfffffe000a042bb4: add sp, sp, #0xa0
- 0xfffffe000a042bb8: retabsppc 0xfffffe000a042a24
+ 0xfffffe000a0eb4b8: retabsppc 0xfffffe000a0eb324
```
##### `0xfffffe000a048f44` → `0xfffffe000a0f1844` (388 → 388 instrs — refs: 'retrieveVMLimits', 'externalMethod', 'IODARTMapperClient')
```diff
  0xfffffe000a049360: add sp, sp, #0xa0
- 0xfffffe000a049364: autibsppc 0xfffffe000a048f48
+ 0xfffffe000a0f1c64: autibsppc 0xfffffe000a0f1848
  0xfffffe000a0493ac: add sp, sp, #0xa0
- 0xfffffe000a0493b0: retabsppc 0xfffffe000a048f48
+ 0xfffffe000a0f1cb0: retabsppc 0xfffffe000a0f1848
```
##### `0xfffffe000a0378d0` → `0xfffffe000a0e01d0` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a037914: ldp x29, x30, [sp], #0x10
- 0xfffffe000a037918: retabsppc 0xfffffe000a0378d4
+ 0xfffffe000a0e0218: retabsppc 0xfffffe000a0e01d4
```
##### `0xfffffe000a037924` → `0xfffffe000a0e0224` (17 → 17 instrs — refs: 'dead-mappings')
```diff
  0xfffffe000a037960: ldp x29, x30, [sp], #0x10
- 0xfffffe000a037964: retabsppc 0xfffffe000a037928
+ 0xfffffe000a0e0264: retabsppc 0xfffffe000a0e0228
```
##### `0xfffffe000a037980` → `0xfffffe000a0e0280` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a0379c4: ldp x29, x30, [sp], #0x10
- 0xfffffe000a0379c8: retabsppc 0xfffffe000a037984
+ 0xfffffe000a0e02c8: retabsppc 0xfffffe000a0e0284
```
##### `0xfffffe000a037a04` → `0xfffffe000a0e0304` (367 → 367 instrs — refs: 'dart-options', 'smmu-options', 'manual-availability')
```diff
  0xfffffe000a037f14: add sp, sp, #0x60
- 0xfffffe000a037f18: retabsppc 0xfffffe000a037a08
+ 0xfffffe000a0e0818: retabsppc 0xfffffe000a0e0308
```
##### `0xfffffe000a037fc0` → `0xfffffe000a0e08c0` (31 → 31 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a038004: add sp, sp, #0x30
- 0xfffffe000a038008: retabsppc 0xfffffe000a037fc4
+ 0xfffffe000a0e0908: retabsppc 0xfffffe000a0e08c4
```
##### `0xfffffe000a03803c` → `0xfffffe000a0e093c` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a038168: add sp, sp, #0x50
- 0xfffffe000a03816c: autibsppc 0xfffffe000a038040
+ 0xfffffe000a0e0a6c: autibsppc 0xfffffe000a0e0940
```
##### `0xfffffe000a0381a0` → `0xfffffe000a0e0aa0` (45 → 45 instrs)
```diff
  0xfffffe000a03824c: ldp x22, x21, [sp], #0x30
- 0xfffffe000a038250: retabsppc 0xfffffe000a0381a4
+ 0xfffffe000a0e0b50: retabsppc 0xfffffe000a0e0aa4
```
##### `0xfffffe000a038254` → `0xfffffe000a0e0b54` (13 → 13 instrs)
```diff
  0xfffffe000a038280: ldp x20, x19, [sp], #0x20
- 0xfffffe000a038284: retabsppc 0xfffffe000a038258
+ 0xfffffe000a0e0b84: retabsppc 0xfffffe000a0e0b58
```
##### `0xfffffe000a0382a4` → `0xfffffe000a0e0ba4` (39 → 39 instrs)
```diff
  0xfffffe000a038334: ldp x22, x21, [sp], #0x30
- 0xfffffe000a038338: autibsppc 0xfffffe000a0382a4
+ 0xfffffe000a0e0c38: autibsppc 0xfffffe000a0e0ba4
```
##### `0xfffffe000a038340` → `0xfffffe000a0e0c40` (60 → 60 instrs)
```diff
  0xfffffe000a038428: ldp x22, x21, [sp], #0x30
- 0xfffffe000a03842c: retabsppc 0xfffffe000a038344
+ 0xfffffe000a0e0d2c: retabsppc 0xfffffe000a0e0c44
```
##### `0xfffffe000a038430` → `0xfffffe000a0e0d30` (39 → 39 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0384a0: add sp, sp, #0x40
- 0xfffffe000a0384a4: retabsppc 0xfffffe000a038434
+ 0xfffffe000a0e0da4: retabsppc 0xfffffe000a0e0d34
```
##### `0xfffffe000a0384fc` → `0xfffffe000a0e0dfc` (209 → 209 instrs — refs: 'pt-region-%d', '/IODART.cpp', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a0387a4: add sp, sp, #0x110
- 0xfffffe000a0387a8: retabsppc 0xfffffe000a038500
+ 0xfffffe000a0e10a8: retabsppc 0xfffffe000a0e0e00
```
##### `0xfffffe000a038840` → `0xfffffe000a0e1140` (83 → 83 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a038954: add sp, sp, #0x30
- 0xfffffe000a038958: retabsppc 0xfffffe000a038844
+ 0xfffffe000a0e1258: retabsppc 0xfffffe000a0e1144
```
##### `0xfffffe000a03898c` → `0xfffffe000a0e128c` (77 → 77 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a038a64: add sp, sp, #0x70
- 0xfffffe000a038a68: retabsppc 0xfffffe000a038990
+ 0xfffffe000a0e1368: retabsppc 0xfffffe000a0e1290
```
##### `0xfffffe000a038ac0` → `0xfffffe000a0e13c0` (109 → 109 instrs — refs: '%s(%d): L%u(%d) page table @ %p:\n', '  %016llx', '%s L%u(%d): %04X:')
```diff
  0xfffffe000a038b88: add sp, sp, #0x1a0
- 0xfffffe000a038b8c: retabsppc 0xfffffe000a038ac4
+ 0xfffffe000a0e148c: retabsppc 0xfffffe000a0e13c4
```
##### `0xfffffe000a038c74` → `0xfffffe000a0e1574` (50 → 50 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a038cec: add sp, sp, #0x30
- 0xfffffe000a038cf0: retabsppc 0xfffffe000a038c78
+ 0xfffffe000a0e15f0: retabsppc 0xfffffe000a0e1578
```
##### `0xfffffe000a038d3c` → `0xfffffe000a0e163c` (648 → 648 instrs — refs: 'real-time', 'l%u-tt-%u', '/IODART.cpp')
```diff
  0xfffffe000a039690: add sp, sp, #0x130
- 0xfffffe000a039694: retabsppc 0xfffffe000a038d40
+ 0xfffffe000a0e1f94: retabsppc 0xfffffe000a0e1640
```
##### `0xfffffe000a0397a8` → `0xfffffe000a0e20a8` (57 → 57 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a03983c: add sp, sp, #0x30
- 0xfffffe000a039840: retabsppc 0xfffffe000a0397ac
+ 0xfffffe000a0e2140: retabsppc 0xfffffe000a0e20ac
```
##### `0xfffffe000a0398d8` → `0xfffffe000a0e21d8` (43 → 43 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a039958: add sp, sp, #0x40
- 0xfffffe000a03995c: retabsppc 0xfffffe000a0398dc
+ 0xfffffe000a0e225c: retabsppc 0xfffffe000a0e21dc
```
##### `0xfffffe000a0399a8` → `0xfffffe000a0e22a8` (42 → 42 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a039a18: add sp, sp, #0x40
- 0xfffffe000a039a1c: autibsppc 0xfffffe000a0399ac
+ 0xfffffe000a0e231c: autibsppc 0xfffffe000a0e22ac
```
##### `0xfffffe000a039eb0` → `0xfffffe000a0e27b0` (40 → 40 instrs)
```diff
  0xfffffe000a039f48: ldp x24, x23, [sp], #0x40
- 0xfffffe000a039f4c: retabsppc 0xfffffe000a039eb4
+ 0xfffffe000a0e284c: retabsppc 0xfffffe000a0e27b4
```
##### `0xfffffe000a039f68` → `0xfffffe000a0e2868` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a03a0a0: add sp, sp, #0x70
- 0xfffffe000a03a0a4: retabsppc 0xfffffe000a039f6c
+ 0xfffffe000a0e29a4: retabsppc 0xfffffe000a0e286c
```
##### `0xfffffe000a03a0cc` → `0xfffffe000a0e29cc` (171 → 171 instrs — refs: '_errorHandlerUnregister', 'IODART', '(%s) %s::%s: client_function=%p,%p clientObject=%p,%p client')
```diff
  0xfffffe000a03a33c: add sp, sp, #0xd0
- 0xfffffe000a03a340: retabsppc 0xfffffe000a03a0d0
+ 0xfffffe000a0e2c40: retabsppc 0xfffffe000a0e29d0
```
##### `0xfffffe000a03a3b4` → `0xfffffe000a0e2cb4` (13 → 13 instrs)
```diff
  0xfffffe000a03a3e0: add sp, sp, #0x20
- 0xfffffe000a03a3e4: retabsppc 0xfffffe000a03a3b8
+ 0xfffffe000a0e2ce4: retabsppc 0xfffffe000a0e2cb8
```
##### `0xfffffe000a03a3e8` → `0xfffffe000a0e2ce8` (19 → 19 instrs)
```diff
  0xfffffe000a03a42c: ldp x20, x19, [sp], #0x20
- 0xfffffe000a03a430: retabsppc 0xfffffe000a03a3ec
+ 0xfffffe000a0e2d30: retabsppc 0xfffffe000a0e2cec
```
##### `0xfffffe000a03a4bc` → `0xfffffe000a0e2dbc` (19 → 19 instrs — refs: 'IODARTMapperNub')
```diff
  0xfffffe000a03a500: ldp x29, x30, [sp], #0x10
- 0xfffffe000a03a504: retabsppc 0xfffffe000a03a4c0
+ 0xfffffe000a0e2e04: retabsppc 0xfffffe000a0e2dc0
```
##### `0xfffffe000a03a510` → `0xfffffe000a0e2e10` (14 → 14 instrs)
```diff
  0xfffffe000a03a540: ldp x29, x30, [sp], #0x10
- 0xfffffe000a03a544: retabsppc 0xfffffe000a03a514
+ 0xfffffe000a0e2e44: retabsppc 0xfffffe000a0e2e14
```
##### `0xfffffe000a03a548` → `0xfffffe000a0e2e48` (14 → 14 instrs)
```diff
  0xfffffe000a03a578: ldp x29, x30, [sp], #0x10
- 0xfffffe000a03a57c: retabsppc 0xfffffe000a03a54c
+ 0xfffffe000a0e2e7c: retabsppc 0xfffffe000a0e2e4c
```
##### `0xfffffe000a03a590` → `0xfffffe000a0e2e90` (15 → 15 instrs)
```diff
  0xfffffe000a03a5c0: ldp x20, x19, [sp], #0x20
- 0xfffffe000a03a5c4: autibsppc 0xfffffe000a03a594
+ 0xfffffe000a0e2ec4: autibsppc 0xfffffe000a0e2e94
```
##### `0xfffffe000a03a5f4` → `0xfffffe000a0e2ef4` (19 → 19 instrs — refs: 'IODARTMapperNub')
```diff
  0xfffffe000a03a638: ldp x29, x30, [sp], #0x10
- 0xfffffe000a03a63c: retabsppc 0xfffffe000a03a5f8
+ 0xfffffe000a0e2f3c: retabsppc 0xfffffe000a0e2ef8
```
##### `0xfffffe000a03a640` → `0xfffffe000a0e2f40` (27 → 27 instrs)
```diff
  0xfffffe000a03a6a4: ldp x20, x19, [sp], #0x20
- 0xfffffe000a03a6a8: retabsppc 0xfffffe000a03a644
+ 0xfffffe000a0e2fa8: retabsppc 0xfffffe000a0e2f44
```
</details>
