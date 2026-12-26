# DART High-Level Diff: 27.2 (24B91020) → 27.3 beta (24C5037i)

## Kext Overview

| Kext | Status | Functions (Old → New) | Changed / Added / Removed | Strings (+/-) |
| :--- | :--- | :---: | :---: | :---: |
| `com.apple.driver.AudioSharedDARTMapperProxy` | `changed` | `158 → 158` | `59 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.IODARTFamily` | `changed` | `398 → 398` | `214 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.AppleGen3DART` | `added` | — | — | — |
| `com.apple.driver.AppleT8110DART` | `removed` | — | — | — |

## `com.apple.driver.AudioSharedDARTMapperProxy` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe0007da8440` → `0xfffffe0007de2a20`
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
| `0xfffffe000a99b1a0` | `0xfffffe000aac4e20` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a99b1f4` | `0xfffffe000aac4e74` | `15 → 15` | `1` | — |
| `0xfffffe000a99b230` | `0xfffffe000aac4eb0` | `15 → 15` | `1` | — |
| `0xfffffe000a99b26c` | `0xfffffe000aac4eec` | `38 → 38` | `1` | — |
| `0xfffffe000a99b304` | `0xfffffe000aac4f84` | `38 → 38` | `1` | — |
| `0xfffffe000a99b39c` | `0xfffffe000aac501c` | `15 → 15` | `1` | — |
| `0xfffffe000a99b400` | `0xfffffe000aac5080` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a99b44c` | `0xfffffe000aac50cc` | `28 → 28` | `1` | — |
| `0xfffffe000a99b4d0` | `0xfffffe000aac5150` | `24 → 24` | `1` | — |
| `0xfffffe000a99b530` | `0xfffffe000aac51b0` | `24 → 24` | `1` | — |
| `0xfffffe000a99b590` | `0xfffffe000aac5210` | `156 → 156` | `1` | — |
| `0xfffffe000a99b800` | `0xfffffe000aac5480` | `56 → 56` | `1` | — |
| `0xfffffe000a99b8e0` | `0xfffffe000aac5560` | `106 → 106` | `1` | — |
| `0xfffffe000a99ba88` | `0xfffffe000aac5708` | `21 → 21` | `1` | — |
| `0xfffffe000a99bb00` | `0xfffffe000aac5780` | `21 → 21` | `1` | — |
| `0xfffffe000a99bb54` | `0xfffffe000aac57d4` | `18 → 18` | `1` | — |
| `0xfffffe000a99bb9c` | `0xfffffe000aac581c` | `15 → 15` | `1` | — |
| `0xfffffe000a99bbe0` | `0xfffffe000aac5860` | `21 → 21` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a99bc44` | `0xfffffe000aac58c4` | `7 → 7` | `1` | `/Library/Caches/com.apple.xbs/86B9E49E-EFB2-46FD-94DF-72AE05725D…`, `/Library/Caches/com.apple.xbs/569F7C41-9BF4-4F05-9823-3362627985…` |
| `0xfffffe000a99bc90` | `0xfffffe000aac5910` | `51 → 51` | `1` | — |
| `0xfffffe000a99bd5c` | `0xfffffe000aac59dc` | `65 → 65` | `1` | — |
| `0xfffffe000a99c24c` | `0xfffffe000aac5ecc` | `230 → 230` | `1` | — |
| `0xfffffe000a99c958` | `0xfffffe000aac65d8` | `210 → 210` | `1` | — |
| `0xfffffe000a99cca0` | `0xfffffe000aac6920` | `210 → 210` | `1` | — |
| `0xfffffe000a99cfe8` | `0xfffffe000aac6c68` | `22 → 22` | `1` | — |
| `0xfffffe000a99d040` | `0xfffffe000aac6cc0` | `29 → 29` | `1` | — |
| `0xfffffe000a99d0d0` | `0xfffffe000aac6d50` | `11 → 11` | `1` | — |
| `0xfffffe000a99d0fc` | `0xfffffe000aac6d7c` | `47 → 47` | `1` | — |
| `0xfffffe000a99d1b8` | `0xfffffe000aac6e38` | `407 → 407` | `1` | — |
| `0xfffffe000a99d814` | `0xfffffe000aac7494` | `174 → 174` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a99dacc` | `0xfffffe000aac774c` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a99dd5c` | `0xfffffe000aac79dc` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a99dff8` | `0xfffffe000aac7c78` | `139 → 139` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a99e224` | `0xfffffe000aac7ea4` | `152 → 152` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a99e590` | `0xfffffe000aac8210` | `151 → 151` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a99e7ec` | `0xfffffe000aac846c` | `170 → 170` | `1` | — |
| `0xfffffe000a99eaa0` | `0xfffffe000aac8720` | `95 → 95` | `1` | — |
| `0xfffffe000a99ec1c` | `0xfffffe000aac889c` | `115 → 115` | `1` | — |
| `0xfffffe000a99edf4` | `0xfffffe000aac8a74` | `93 → 93` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a99ef68` | `0xfffffe000aac8be8` | `102 → 102` | `1` | — |
| `0xfffffe000a99f100` | `0xfffffe000aac8d80` | `57 → 57` | `1` | — |
| `0xfffffe000a99f1e4` | `0xfffffe000aac8e64` | `285 → 285` | `1` | — |
| `0xfffffe000a99f658` | `0xfffffe000aac92d8` | `145 → 145` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a99f89c` | `0xfffffe000aac951c` | `90 → 90` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a99fa10` | `0xfffffe000aac9690` | `142 → 142` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a99fc48` | `0xfffffe000aac98c8` | `89 → 89` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a99fdb8` | `0xfffffe000aac9a38` | `64 → 64` | `1` | — |
| `0xfffffe000a99feb8` | `0xfffffe000aac9b38` | `89 → 89` | `1` | — |
| `0xfffffe000a9a001c` | `0xfffffe000aac9c9c` | `102 → 102` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9a01b4` | `0xfffffe000aac9e34` | `101 → 101` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a9a0348` | `0xfffffe000aac9fc8` | `81 → 81` | `1` | — |
| `0xfffffe000a9a0578` | `0xfffffe000aaca1f8` | `26 → 26` | `1` | `started` |
| `0xfffffe000a9a05e0` | `0xfffffe000aaca260` | `24 → 24` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a9a0640` | `0xfffffe000aaca2c0` | `25 → 25` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a9a06a4` | `0xfffffe000aaca324` | `26 → 26` | `1` | `!((mExclaveCommsEndpoint) == nullptr)` |
| `0xfffffe000a9a070c` | `0xfffffe000aaca38c` | `26 → 26` | `1` | `!((mWorkLoop) == nullptr)` |
| `0xfffffe000a9a0774` | `0xfffffe000aaca3f4` | `26 → 26` | `1` | `!((provider) == nullptr)` |
| `0xfffffe000a9a07dc` | `0xfffffe000aaca45c` | `26 → 26` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a9a0844` | `0xfffffe000aaca4c4` | `26 → 26` | `1` | `ret = ret == 0 ` |

<details>
<summary><i>View normalized instruction diffs (top 40 of 59)</i></summary>

##### `0xfffffe000a99b1a0` → `0xfffffe000aac4e20` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a99b1e4: ldp x29, x30, [sp], #0x10
- 0xfffffe000a99b1e8: retabsppc 0xfffffe000a99b1a4
+ 0xfffffe000aac4e68: retabsppc 0xfffffe000aac4e24
```
##### `0xfffffe000a99b1f4` → `0xfffffe000aac4e74` (15 → 15 instrs)
```diff
  0xfffffe000a99b228: ldp x29, x30, [sp], #0x10
- 0xfffffe000a99b22c: retabsppc 0xfffffe000a99b1f8
+ 0xfffffe000aac4eac: retabsppc 0xfffffe000aac4e78
```
##### `0xfffffe000a99b230` → `0xfffffe000aac4eb0` (15 → 15 instrs)
```diff
  0xfffffe000a99b264: ldp x29, x30, [sp], #0x10
- 0xfffffe000a99b268: retabsppc 0xfffffe000a99b234
+ 0xfffffe000aac4ee8: retabsppc 0xfffffe000aac4eb4
```
##### `0xfffffe000a99b26c` → `0xfffffe000aac4eec` (38 → 38 instrs)
```diff
  0xfffffe000a99b2f8: ldp x20, x19, [sp], #0x20
- 0xfffffe000a99b2fc: autibsppc 0xfffffe000a99b270
+ 0xfffffe000aac4f7c: autibsppc 0xfffffe000aac4ef0
```
##### `0xfffffe000a99b304` → `0xfffffe000aac4f84` (38 → 38 instrs)
```diff
  0xfffffe000a99b390: ldp x20, x19, [sp], #0x20
- 0xfffffe000a99b394: autibsppc 0xfffffe000a99b308
+ 0xfffffe000aac5014: autibsppc 0xfffffe000aac4f88
```
##### `0xfffffe000a99b39c` → `0xfffffe000aac501c` (15 → 15 instrs)
```diff
  0xfffffe000a99b3cc: ldp x20, x19, [sp], #0x20
- 0xfffffe000a99b3d0: autibsppc 0xfffffe000a99b3a0
+ 0xfffffe000aac5050: autibsppc 0xfffffe000aac5020
```
##### `0xfffffe000a99b400` → `0xfffffe000aac5080` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a99b444: ldp x29, x30, [sp], #0x10
- 0xfffffe000a99b448: retabsppc 0xfffffe000a99b404
+ 0xfffffe000aac50c8: retabsppc 0xfffffe000aac5084
```
##### `0xfffffe000a99b44c` → `0xfffffe000aac50cc` (28 → 28 instrs)
```diff
  0xfffffe000a99b4b4: ldp x20, x19, [sp], #0x20
- 0xfffffe000a99b4b8: retabsppc 0xfffffe000a99b450
+ 0xfffffe000aac5138: retabsppc 0xfffffe000aac50d0
```
##### `0xfffffe000a99b4d0` → `0xfffffe000aac5150` (24 → 24 instrs)
```diff
  0xfffffe000a99b528: ldp x20, x19, [sp], #0x20
- 0xfffffe000a99b52c: retabsppc 0xfffffe000a99b4d4
+ 0xfffffe000aac51ac: retabsppc 0xfffffe000aac5154
```
##### `0xfffffe000a99b530` → `0xfffffe000aac51b0` (24 → 24 instrs)
```diff
  0xfffffe000a99b588: ldp x20, x19, [sp], #0x20
- 0xfffffe000a99b58c: retabsppc 0xfffffe000a99b534
+ 0xfffffe000aac520c: retabsppc 0xfffffe000aac51b4
```
##### `0xfffffe000a99b590` → `0xfffffe000aac5210` (156 → 156 instrs)
```diff
  0xfffffe000a99b7f8: add sp, sp, #0x40
- 0xfffffe000a99b7fc: retabsppc 0xfffffe000a99b594
+ 0xfffffe000aac547c: retabsppc 0xfffffe000aac5214
```
##### `0xfffffe000a99b800` → `0xfffffe000aac5480` (56 → 56 instrs)
```diff
  0xfffffe000a99b8d8: add sp, sp, #0xa0
- 0xfffffe000a99b8dc: retabsppc 0xfffffe000a99b804
+ 0xfffffe000aac555c: retabsppc 0xfffffe000aac5484
```
##### `0xfffffe000a99b8e0` → `0xfffffe000aac5560` (106 → 106 instrs)
```diff
  0xfffffe000a99ba58: add sp, sp, #0x70
- 0xfffffe000a99ba5c: retabsppc 0xfffffe000a99b8e4
+ 0xfffffe000aac56dc: retabsppc 0xfffffe000aac5564
```
##### `0xfffffe000a99ba88` → `0xfffffe000aac5708` (21 → 21 instrs)
```diff
  0xfffffe000a99bad4: add sp, sp, #0x30
- 0xfffffe000a99bad8: retabsppc 0xfffffe000a99ba8c
+ 0xfffffe000aac5758: retabsppc 0xfffffe000aac570c
```
##### `0xfffffe000a99bb00` → `0xfffffe000aac5780` (21 → 21 instrs)
```diff
  0xfffffe000a99bb4c: add sp, sp, #0x30
- 0xfffffe000a99bb50: retabsppc 0xfffffe000a99bb04
+ 0xfffffe000aac57d0: retabsppc 0xfffffe000aac5784
```
##### `0xfffffe000a99bb54` → `0xfffffe000aac57d4` (18 → 18 instrs)
```diff
  0xfffffe000a99bb90: ldp x20, x19, [sp], #0x20
- 0xfffffe000a99bb94: autibsppc 0xfffffe000a99bb58
+ 0xfffffe000aac5814: autibsppc 0xfffffe000aac57d8
```
##### `0xfffffe000a99bb9c` → `0xfffffe000aac581c` (15 → 15 instrs)
```diff
  0xfffffe000a99bbcc: ldp x20, x19, [sp], #0x20
- 0xfffffe000a99bbd0: autibsppc 0xfffffe000a99bba0
+ 0xfffffe000aac5850: autibsppc 0xfffffe000aac5820
```
##### `0xfffffe000a99bbe0` → `0xfffffe000aac5860` (21 → 21 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a99bc2c: ldp x29, x30, [sp], #0x10
- 0xfffffe000a99bc30: retabsppc 0xfffffe000a99bbe4
+ 0xfffffe000aac58b0: retabsppc 0xfffffe000aac5864
```
##### `0xfffffe000a99bc44` → `0xfffffe000aac58c4` (7 → 7 instrs — refs: '/Library/Caches/com.apple.xbs/86B9E49E-EFB2-46FD-94DF-72AE05', '/Library/Caches/com.apple.xbs/569F7C41-9BF4-4F05-9823-336262')
```diff
  0xfffffe000a99bc48: adrp x8, 0xfffffe0007da8000
- 0xfffffe000a99bc4c: add x8, x8, #0xb3a
+ 0xfffffe000aac58cc: add x8, x8, #0x11a
```
##### `0xfffffe000a99bc90` → `0xfffffe000aac5910` (51 → 51 instrs)
```diff
  0xfffffe000a99bd50: add sp, sp, #0xf0
- 0xfffffe000a99bd54: retabsppc 0xfffffe000a99bc94
+ 0xfffffe000aac59d4: retabsppc 0xfffffe000aac5914
```
##### `0xfffffe000a99bd5c` → `0xfffffe000aac59dc` (65 → 65 instrs)
```diff
  0xfffffe000a99be54: add sp, sp, #0x110
- 0xfffffe000a99be58: retabsppc 0xfffffe000a99bd60
+ 0xfffffe000aac5ad8: retabsppc 0xfffffe000aac59e0
```
##### `0xfffffe000a99c24c` → `0xfffffe000aac5ecc` (230 → 230 instrs)
```diff
  0xfffffe000a99c5d4: add sp, sp, #0x150
- 0xfffffe000a99c5d8: retabsppc 0xfffffe000a99c250
+ 0xfffffe000aac6258: retabsppc 0xfffffe000aac5ed0
```
##### `0xfffffe000a99c958` → `0xfffffe000aac65d8` (210 → 210 instrs)
```diff
  0xfffffe000a99cc90: add sp, sp, #0x130
- 0xfffffe000a99cc94: retabsppc 0xfffffe000a99c95c
+ 0xfffffe000aac6914: retabsppc 0xfffffe000aac65dc
```
##### `0xfffffe000a99cca0` → `0xfffffe000aac6920` (210 → 210 instrs)
```diff
  0xfffffe000a99cfd8: add sp, sp, #0x130
- 0xfffffe000a99cfdc: retabsppc 0xfffffe000a99cca4
+ 0xfffffe000aac6c5c: retabsppc 0xfffffe000aac6924
```
##### `0xfffffe000a99cfe8` → `0xfffffe000aac6c68` (22 → 22 instrs)
```diff
  0xfffffe000a99d038: ldp x20, x19, [sp], #0x20
- 0xfffffe000a99d03c: retabsppc 0xfffffe000a99cfec
+ 0xfffffe000aac6cbc: retabsppc 0xfffffe000aac6c6c
```
##### `0xfffffe000a99d040` → `0xfffffe000aac6cc0` (29 → 29 instrs)
```diff
  0xfffffe000a99d0ac: ldp x22, x21, [sp], #0x30
- 0xfffffe000a99d0b0: retabsppc 0xfffffe000a99d044
+ 0xfffffe000aac6d30: retabsppc 0xfffffe000aac6cc4
```
##### `0xfffffe000a99d0d0` → `0xfffffe000aac6d50` (11 → 11 instrs)
```diff
  0xfffffe000a99d0f4: add sp, sp, #0x20
- 0xfffffe000a99d0f8: retabsppc 0xfffffe000a99d0d4
+ 0xfffffe000aac6d78: retabsppc 0xfffffe000aac6d54
```
##### `0xfffffe000a99d0fc` → `0xfffffe000aac6d7c` (47 → 47 instrs)
```diff
  0xfffffe000a99d1b0: add sp, sp, #0x60
- 0xfffffe000a99d1b4: retabsppc 0xfffffe000a99d100
+ 0xfffffe000aac6e34: retabsppc 0xfffffe000aac6d80
```
##### `0xfffffe000a99d1b8` → `0xfffffe000aac6e38` (407 → 407 instrs)
```diff
  0xfffffe000a99d7e0: add sp, sp, #0xf0
- 0xfffffe000a99d7e4: retabsppc 0xfffffe000a99d1bc
+ 0xfffffe000aac7464: retabsppc 0xfffffe000aac6e3c
```
##### `0xfffffe000a99d814` → `0xfffffe000aac7494` (174 → 174 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a99daa0: add sp, sp, #0x60
- 0xfffffe000a99daa4: retabsppc 0xfffffe000a99d818
+ 0xfffffe000aac7724: retabsppc 0xfffffe000aac7498
```
##### `0xfffffe000a99dacc` → `0xfffffe000aac774c` (164 → 164 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a99dd30: add sp, sp, #0x60
- 0xfffffe000a99dd34: retabsppc 0xfffffe000a99dad0
+ 0xfffffe000aac79b4: retabsppc 0xfffffe000aac7750
```
##### `0xfffffe000a99dd5c` → `0xfffffe000aac79dc` (164 → 164 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a99dfc0: add sp, sp, #0x60
- 0xfffffe000a99dfc4: retabsppc 0xfffffe000a99dd60
+ 0xfffffe000aac7c44: retabsppc 0xfffffe000aac79e0
```
##### `0xfffffe000a99dff8` → `0xfffffe000aac7c78` (139 → 139 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a99e1b8: add sp, sp, #0x120
- 0xfffffe000a99e1bc: retabsppc 0xfffffe000a99dffc
+ 0xfffffe000aac7e3c: retabsppc 0xfffffe000aac7c7c
```
##### `0xfffffe000a99e224` → `0xfffffe000aac7ea4` (152 → 152 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffe000a99e440: add sp, sp, #0x130
- 0xfffffe000a99e444: retabsppc 0xfffffe000a99e228
+ 0xfffffe000aac80c4: retabsppc 0xfffffe000aac7ea8
```
##### `0xfffffe000a99e590` → `0xfffffe000aac8210` (151 → 151 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a99e7b0: add sp, sp, #0x120
- 0xfffffe000a99e7b4: retabsppc 0xfffffe000a99e594
+ 0xfffffe000aac8434: retabsppc 0xfffffe000aac8214
```
##### `0xfffffe000a99e7ec` → `0xfffffe000aac846c` (170 → 170 instrs)
```diff
  0xfffffe000a99ea70: add sp, sp, #0x140
- 0xfffffe000a99ea74: retabsppc 0xfffffe000a99e7f0
+ 0xfffffe000aac86f4: retabsppc 0xfffffe000aac8470
```
##### `0xfffffe000a99eaa0` → `0xfffffe000aac8720` (95 → 95 instrs)
```diff
  0xfffffe000a99ec08: add sp, sp, #0xf0
- 0xfffffe000a99ec0c: retabsppc 0xfffffe000a99eaa4
+ 0xfffffe000aac888c: retabsppc 0xfffffe000aac8724
```
##### `0xfffffe000a99ec1c` → `0xfffffe000aac889c` (115 → 115 instrs)
```diff
  0xfffffe000a99eddc: add sp, sp, #0x160
- 0xfffffe000a99ede0: retabsppc 0xfffffe000a99ec20
+ 0xfffffe000aac8a60: retabsppc 0xfffffe000aac88a0
```
##### `0xfffffe000a99edf4` → `0xfffffe000aac8a74` (93 → 93 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a99ef3c: add sp, sp, #0x120
- 0xfffffe000a99ef40: retabsppc 0xfffffe000a99edf8
+ 0xfffffe000aac8bc0: retabsppc 0xfffffe000aac8a78
```
##### `0xfffffe000a99ef68` → `0xfffffe000aac8be8` (102 → 102 instrs)
```diff
  0xfffffe000a99f0ec: add sp, sp, #0x110
- 0xfffffe000a99f0f0: retabsppc 0xfffffe000a99ef6c
+ 0xfffffe000aac8d70: retabsppc 0xfffffe000aac8bec
```
</details>

## `com.apple.driver.IODARTFamily` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe00079c8be0` → `0xfffffe00079ff0f0`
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
| `0xfffffe000a08d2f0` | `0xfffffe000a1b4440` | `280 → 280` | `7` | — |
| `0xfffffe000a098004` | `0xfffffe000a1bf154` | `375 → 375` | `4` | `callPlatformFunction`, `IODARTMapper`, `(%s) %s::%s: passed object %p is not IODARTVMAllocator\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a08e190` | `0xfffffe000a1b52e0` | `30 → 30` | `2` | — |
| `0xfffffe000a0931c0` | `0xfffffe000a1ba310` | `95 → 95` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a093774` | `0xfffffe000a1ba8c4` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0937f8` | `0xfffffe000a1ba948` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a093d04` | `0xfffffe000a1bae54` | `78 → 78` | `2` | `_iomdCacheReclaimStop`, `IODARTMapper`, `(%s) %s::%s: result=%d,_reclaimScheduled=%d\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a0962c0` | `0xfffffe000a1bd410` | `112 → 112` | `2` | `_iovmFree`, `IODARTMapper`, `(%s) %s::%s: free request at 0x%08x has different number of clie…`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a09c7e4` | `0xfffffe000a1c3934` | `388 → 388` | `2` | `retrieveVMLimits`, `externalMethod`, `IODARTMapperClient`, `(%s) %s::%s: GetAllocations: no structure or descriptor\n` |
| `0xfffffe000a08b170` | `0xfffffe000a1b22c0` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a08b1c4` | `0xfffffe000a1b2314` | `17 → 17` | `1` | `dead-mappings` |
| `0xfffffe000a08b220` | `0xfffffe000a1b2370` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a08b2a4` | `0xfffffe000a1b23f4` | `367 → 367` | `1` | `dart-options`, `smmu-options`, `manual-availability`, `relaxed-rw-protections`, +12 more |
| `0xfffffe000a08b860` | `0xfffffe000a1b29b0` | `31 → 31` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a08b8dc` | `0xfffffe000a1b2a2c` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a08ba40` | `0xfffffe000a1b2b90` | `45 → 45` | `1` | — |
| `0xfffffe000a08baf4` | `0xfffffe000a1b2c44` | `13 → 13` | `1` | — |
| `0xfffffe000a08bb44` | `0xfffffe000a1b2c94` | `39 → 39` | `1` | — |
| `0xfffffe000a08bbe0` | `0xfffffe000a1b2d30` | `60 → 60` | `1` | — |
| `0xfffffe000a08bcd0` | `0xfffffe000a1b2e20` | `39 → 39` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a08bd9c` | `0xfffffe000a1b2eec` | `209 → 209` | `1` | `pt-region-%d`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a08c0e0` | `0xfffffe000a1b3230` | `83 → 83` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a08c22c` | `0xfffffe000a1b337c` | `77 → 77` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a08c360` | `0xfffffe000a1b34b0` | `109 → 109` | `1` | `%s(%d): L%u(%d) page table @ %p:\n`, `  %016llx`, `%s L%u(%d): %04X:`, `%s\n` |
| `0xfffffe000a08c514` | `0xfffffe000a1b3664` | `50 → 50` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a08c5dc` | `0xfffffe000a1b372c` | `648 → 648` | `1` | `real-time`, `l%u-tt-%u`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, +3 more |
| `0xfffffe000a08d048` | `0xfffffe000a1b4198` | `57 → 57` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a08d178` | `0xfffffe000a1b42c8` | `43 → 43` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a08d248` | `0xfffffe000a1b4398` | `42 → 42` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a08d750` | `0xfffffe000a1b48a0` | `40 → 40` | `1` | — |
| `0xfffffe000a08d808` | `0xfffffe000a1b4958` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a08d96c` | `0xfffffe000a1b4abc` | `171 → 171` | `1` | `_errorHandlerUnregister`, `IODART`, `(%s) %s::%s: client_function=%p,%p clientObject=%p,%p clientOpti…`, `/IODART.cpp`, +1 more |
| `0xfffffe000a08dc54` | `0xfffffe000a1b4da4` | `13 → 13` | `1` | — |
| `0xfffffe000a08dc88` | `0xfffffe000a1b4dd8` | `19 → 19` | `1` | — |
| `0xfffffe000a08dd5c` | `0xfffffe000a1b4eac` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a08ddb0` | `0xfffffe000a1b4f00` | `14 → 14` | `1` | — |
| `0xfffffe000a08dde8` | `0xfffffe000a1b4f38` | `14 → 14` | `1` | — |
| `0xfffffe000a08de30` | `0xfffffe000a1b4f80` | `15 → 15` | `1` | — |
| `0xfffffe000a08de94` | `0xfffffe000a1b4fe4` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a08dee0` | `0xfffffe000a1b5030` | `27 → 27` | `1` | — |
| `0xfffffe000a08df60` | `0xfffffe000a1b50b0` | `23 → 23` | `1` | — |
| `0xfffffe000a08dfbc` | `0xfffffe000a1b510c` | `23 → 23` | `1` | — |
| `0xfffffe000a08e018` | `0xfffffe000a1b5168` | `27 → 27` | `1` | — |
| `0xfffffe000a08e084` | `0xfffffe000a1b51d4` | `45 → 45` | `1` | — |
| `0xfffffe000a08e138` | `0xfffffe000a1b5288` | `22 → 22` | `1` | — |
| `0xfffffe000a08e2d8` | `0xfffffe000a1b5428` | `38 → 38` | `1` | `IODART`, `IODARTMapperNub` |
| `0xfffffe000a08e370` | `0xfffffe000a1b54c0` | `12 → 12` | `1` | — |
| `0xfffffe000a08e3bc` | `0xfffffe000a1b550c` | `19 → 19` | `1` | `IODARTClient` |
| `0xfffffe000a08e410` | `0xfffffe000a1b5560` | `14 → 14` | `1` | — |
| `0xfffffe000a08e448` | `0xfffffe000a1b5598` | `14 → 14` | `1` | — |
| `0xfffffe000a08e490` | `0xfffffe000a1b55e0` | `15 → 15` | `1` | — |
| `0xfffffe000a08e4f4` | `0xfffffe000a1b5644` | `19 → 19` | `1` | `IODARTClient` |
| `0xfffffe000a08e540` | `0xfffffe000a1b5690` | `27 → 27` | `1` | — |
| `0xfffffe000a08e5c0` | `0xfffffe000a1b5710` | `23 → 23` | `1` | — |
| `0xfffffe000a08e61c` | `0xfffffe000a1b576c` | `23 → 23` | `1` | — |
| `0xfffffe000a08e680` | `0xfffffe000a1b57d0` | `33 → 33` | `1` | — |
| `0xfffffe000a08e704` | `0xfffffe000a1b5854` | `77 → 77` | `1` | `destroyMapper` |
| `0xfffffe000a08e838` | `0xfffffe000a1b5988` | `32 → 32` | `1` | — |
| `0xfffffe000a08e8b8` | `0xfffffe000a1b5a08` | `96 → 96` | `1` | `_mapClientBuffer`, `IODARTClient`, `(%s) %s::%s: descriptor map failed\n`, `/IODARTClient.cpp`, +1 more |
| `0xfffffe000a08ea38` | `0xfffffe000a1b5b88` | `62 → 62` | `1` | — |
| … | … | … | … | _154 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 214)</i></summary>

##### `0xfffffe000a08d2f0` → `0xfffffe000a1b4440` (280 → 280 instrs)
```diff
  0xfffffe000a08d39c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a08d3a0: autibsppc 0xfffffe000a08d2f4
+ 0xfffffe000a1b44f0: autibsppc 0xfffffe000a1b4444
  0xfffffe000a08d3e8: ldp x26, x25, [sp], #0x50
- 0xfffffe000a08d3ec: autibsppc 0xfffffe000a08d2f4
+ 0xfffffe000a1b453c: autibsppc 0xfffffe000a1b4444
  0xfffffe000a08d420: ldp x26, x25, [sp], #0x50
- 0xfffffe000a08d424: retabsppc 0xfffffe000a08d2f4
+ 0xfffffe000a1b4574: retabsppc 0xfffffe000a1b4444
  0xfffffe000a08d50c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a08d510: autibsppc 0xfffffe000a08d2f4
+ 0xfffffe000a1b4660: autibsppc 0xfffffe000a1b4444
  0xfffffe000a08d5e0: ldp x26, x25, [sp], #0x50
- 0xfffffe000a08d5e4: autibsppc 0xfffffe000a08d2f4
+ 0xfffffe000a1b4734: autibsppc 0xfffffe000a1b4444
  0xfffffe000a08d688: ldp x26, x25, [sp], #0x50
- 0xfffffe000a08d68c: autibsppc 0xfffffe000a08d2f4
+ 0xfffffe000a1b47dc: autibsppc 0xfffffe000a1b4444
  0xfffffe000a08d73c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a08d740: autibsppc 0xfffffe000a08d2f4
+ 0xfffffe000a1b4890: autibsppc 0xfffffe000a1b4444
```
##### `0xfffffe000a098004` → `0xfffffe000a1bf154` (375 → 375 instrs — refs: 'callPlatformFunction', 'IODARTMapper', '(%s) %s::%s: passed object %p is not IODARTVMAllocator\n')
```diff
  0xfffffe000a098268: add sp, sp, #0x90
- 0xfffffe000a09826c: autibsppc 0xfffffe000a098008
+ 0xfffffe000a1bf3bc: autibsppc 0xfffffe000a1bf158
  0xfffffe000a098300: add sp, sp, #0x90
- 0xfffffe000a098304: autibsppc 0xfffffe000a098008
+ 0xfffffe000a1bf454: autibsppc 0xfffffe000a1bf158
  0xfffffe000a09840c: add sp, sp, #0x90
- 0xfffffe000a098410: retabsppc 0xfffffe000a098008
+ 0xfffffe000a1bf560: retabsppc 0xfffffe000a1bf158
  0xfffffe000a098450: add sp, sp, #0x90
- 0xfffffe000a098454: autibsppc 0xfffffe000a098008
+ 0xfffffe000a1bf5a4: autibsppc 0xfffffe000a1bf158
```
##### `0xfffffe000a08e190` → `0xfffffe000a1b52e0` (30 → 30 instrs)
```diff
  0xfffffe000a08e1c8: ldp x22, x21, [sp], #0x30
- 0xfffffe000a08e1cc: retabsppc 0xfffffe000a08e194
+ 0xfffffe000a1b531c: retabsppc 0xfffffe000a1b52e4
  0xfffffe000a08e1f4: ldp x22, x21, [sp], #0x30
- 0xfffffe000a08e1f8: autibsppc 0xfffffe000a08e194
+ 0xfffffe000a1b5348: autibsppc 0xfffffe000a1b52e4
```
##### `0xfffffe000a0931c0` → `0xfffffe000a1ba310` (95 → 95 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a09320c: add sp, sp, #0x40
- 0xfffffe000a093210: retabsppc 0xfffffe000a0931c4
+ 0xfffffe000a1ba360: retabsppc 0xfffffe000a1ba314
  0xfffffe000a0932d8: add sp, sp, #0x40
- 0xfffffe000a0932dc: autibsppc 0xfffffe000a0931c4
+ 0xfffffe000a1ba42c: autibsppc 0xfffffe000a1ba314
```
##### `0xfffffe000a093774` → `0xfffffe000a1ba8c4` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0937b8: add sp, sp, #0x40
- 0xfffffe000a0937bc: autibsppc 0xfffffe000a093778
+ 0xfffffe000a1ba90c: autibsppc 0xfffffe000a1ba8c8
  0xfffffe000a0937cc: add sp, sp, #0x40
- 0xfffffe000a0937d0: retabsppc 0xfffffe000a093778
+ 0xfffffe000a1ba920: retabsppc 0xfffffe000a1ba8c8
```
##### `0xfffffe000a0937f8` → `0xfffffe000a1ba948` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a09383c: add sp, sp, #0x40
- 0xfffffe000a093840: autibsppc 0xfffffe000a0937fc
+ 0xfffffe000a1ba990: autibsppc 0xfffffe000a1ba94c
  0xfffffe000a093850: add sp, sp, #0x40
- 0xfffffe000a093854: retabsppc 0xfffffe000a0937fc
+ 0xfffffe000a1ba9a4: retabsppc 0xfffffe000a1ba94c
```
##### `0xfffffe000a093d04` → `0xfffffe000a1bae54` (78 → 78 instrs — refs: '_iomdCacheReclaimStop', 'IODARTMapper', '(%s) %s::%s: result=%d,_reclaimScheduled=%d\n')
```diff
  0xfffffe000a093dcc: add sp, sp, #0x50
- 0xfffffe000a093dd0: retabsppc 0xfffffe000a093d08
+ 0xfffffe000a1baf20: retabsppc 0xfffffe000a1bae58
  0xfffffe000a093e0c: add sp, sp, #0x50
- 0xfffffe000a093e10: autibsppc 0xfffffe000a093d08
+ 0xfffffe000a1baf60: autibsppc 0xfffffe000a1bae58
```
##### `0xfffffe000a0962c0` → `0xfffffe000a1bd410` (112 → 112 instrs — refs: '_iovmFree', 'IODARTMapper', '(%s) %s::%s: free request at 0x%08x has different number of ')
```diff
  0xfffffe000a096398: add sp, sp, #0xa0
- 0xfffffe000a09639c: autibsppc 0xfffffe000a0962c4
+ 0xfffffe000a1bd4ec: autibsppc 0xfffffe000a1bd414
  0xfffffe000a096454: add sp, sp, #0xa0
- 0xfffffe000a096458: retabsppc 0xfffffe000a0962c4
+ 0xfffffe000a1bd5a8: retabsppc 0xfffffe000a1bd414
```
##### `0xfffffe000a09c7e4` → `0xfffffe000a1c3934` (388 → 388 instrs — refs: 'retrieveVMLimits', 'externalMethod', 'IODARTMapperClient')
```diff
  0xfffffe000a09cc00: add sp, sp, #0xa0
- 0xfffffe000a09cc04: autibsppc 0xfffffe000a09c7e8
+ 0xfffffe000a1c3d54: autibsppc 0xfffffe000a1c3938
  0xfffffe000a09cc4c: add sp, sp, #0xa0
- 0xfffffe000a09cc50: retabsppc 0xfffffe000a09c7e8
+ 0xfffffe000a1c3da0: retabsppc 0xfffffe000a1c3938
```
##### `0xfffffe000a08b170` → `0xfffffe000a1b22c0` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a08b1b4: ldp x29, x30, [sp], #0x10
- 0xfffffe000a08b1b8: retabsppc 0xfffffe000a08b174
+ 0xfffffe000a1b2308: retabsppc 0xfffffe000a1b22c4
```
##### `0xfffffe000a08b1c4` → `0xfffffe000a1b2314` (17 → 17 instrs — refs: 'dead-mappings')
```diff
  0xfffffe000a08b200: ldp x29, x30, [sp], #0x10
- 0xfffffe000a08b204: retabsppc 0xfffffe000a08b1c8
+ 0xfffffe000a1b2354: retabsppc 0xfffffe000a1b2318
```
##### `0xfffffe000a08b220` → `0xfffffe000a1b2370` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a08b264: ldp x29, x30, [sp], #0x10
- 0xfffffe000a08b268: retabsppc 0xfffffe000a08b224
+ 0xfffffe000a1b23b8: retabsppc 0xfffffe000a1b2374
```
##### `0xfffffe000a08b2a4` → `0xfffffe000a1b23f4` (367 → 367 instrs — refs: 'dart-options', 'smmu-options', 'manual-availability')
```diff
  0xfffffe000a08b7b4: add sp, sp, #0x60
- 0xfffffe000a08b7b8: retabsppc 0xfffffe000a08b2a8
+ 0xfffffe000a1b2908: retabsppc 0xfffffe000a1b23f8
```
##### `0xfffffe000a08b860` → `0xfffffe000a1b29b0` (31 → 31 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a08b8a4: add sp, sp, #0x30
- 0xfffffe000a08b8a8: retabsppc 0xfffffe000a08b864
+ 0xfffffe000a1b29f8: retabsppc 0xfffffe000a1b29b4
```
##### `0xfffffe000a08b8dc` → `0xfffffe000a1b2a2c` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a08ba08: add sp, sp, #0x50
- 0xfffffe000a08ba0c: autibsppc 0xfffffe000a08b8e0
+ 0xfffffe000a1b2b5c: autibsppc 0xfffffe000a1b2a30
```
##### `0xfffffe000a08ba40` → `0xfffffe000a1b2b90` (45 → 45 instrs)
```diff
  0xfffffe000a08baec: ldp x22, x21, [sp], #0x30
- 0xfffffe000a08baf0: retabsppc 0xfffffe000a08ba44
+ 0xfffffe000a1b2c40: retabsppc 0xfffffe000a1b2b94
```
##### `0xfffffe000a08baf4` → `0xfffffe000a1b2c44` (13 → 13 instrs)
```diff
  0xfffffe000a08bb20: ldp x20, x19, [sp], #0x20
- 0xfffffe000a08bb24: retabsppc 0xfffffe000a08baf8
+ 0xfffffe000a1b2c74: retabsppc 0xfffffe000a1b2c48
```
##### `0xfffffe000a08bb44` → `0xfffffe000a1b2c94` (39 → 39 instrs)
```diff
  0xfffffe000a08bbd4: ldp x22, x21, [sp], #0x30
- 0xfffffe000a08bbd8: autibsppc 0xfffffe000a08bb44
+ 0xfffffe000a1b2d28: autibsppc 0xfffffe000a1b2c94
```
##### `0xfffffe000a08bbe0` → `0xfffffe000a1b2d30` (60 → 60 instrs)
```diff
  0xfffffe000a08bcc8: ldp x22, x21, [sp], #0x30
- 0xfffffe000a08bccc: retabsppc 0xfffffe000a08bbe4
+ 0xfffffe000a1b2e1c: retabsppc 0xfffffe000a1b2d34
```
##### `0xfffffe000a08bcd0` → `0xfffffe000a1b2e20` (39 → 39 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a08bd40: add sp, sp, #0x40
- 0xfffffe000a08bd44: retabsppc 0xfffffe000a08bcd4
+ 0xfffffe000a1b2e94: retabsppc 0xfffffe000a1b2e24
```
##### `0xfffffe000a08bd9c` → `0xfffffe000a1b2eec` (209 → 209 instrs — refs: 'pt-region-%d', '/IODART.cpp', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a08c044: add sp, sp, #0x110
- 0xfffffe000a08c048: retabsppc 0xfffffe000a08bda0
+ 0xfffffe000a1b3198: retabsppc 0xfffffe000a1b2ef0
```
##### `0xfffffe000a08c0e0` → `0xfffffe000a1b3230` (83 → 83 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a08c1f4: add sp, sp, #0x30
- 0xfffffe000a08c1f8: retabsppc 0xfffffe000a08c0e4
+ 0xfffffe000a1b3348: retabsppc 0xfffffe000a1b3234
```
##### `0xfffffe000a08c22c` → `0xfffffe000a1b337c` (77 → 77 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a08c304: add sp, sp, #0x70
- 0xfffffe000a08c308: retabsppc 0xfffffe000a08c230
+ 0xfffffe000a1b3458: retabsppc 0xfffffe000a1b3380
```
##### `0xfffffe000a08c360` → `0xfffffe000a1b34b0` (109 → 109 instrs — refs: '%s(%d): L%u(%d) page table @ %p:\n', '  %016llx', '%s L%u(%d): %04X:')
```diff
  0xfffffe000a08c428: add sp, sp, #0x1a0
- 0xfffffe000a08c42c: retabsppc 0xfffffe000a08c364
+ 0xfffffe000a1b357c: retabsppc 0xfffffe000a1b34b4
```
##### `0xfffffe000a08c514` → `0xfffffe000a1b3664` (50 → 50 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a08c58c: add sp, sp, #0x30
- 0xfffffe000a08c590: retabsppc 0xfffffe000a08c518
+ 0xfffffe000a1b36e0: retabsppc 0xfffffe000a1b3668
```
##### `0xfffffe000a08c5dc` → `0xfffffe000a1b372c` (648 → 648 instrs — refs: 'real-time', 'l%u-tt-%u', '/IODART.cpp')
```diff
  0xfffffe000a08cf30: add sp, sp, #0x130
- 0xfffffe000a08cf34: retabsppc 0xfffffe000a08c5e0
+ 0xfffffe000a1b4084: retabsppc 0xfffffe000a1b3730
```
##### `0xfffffe000a08d048` → `0xfffffe000a1b4198` (57 → 57 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a08d0dc: add sp, sp, #0x30
- 0xfffffe000a08d0e0: retabsppc 0xfffffe000a08d04c
+ 0xfffffe000a1b4230: retabsppc 0xfffffe000a1b419c
```
##### `0xfffffe000a08d178` → `0xfffffe000a1b42c8` (43 → 43 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a08d1f8: add sp, sp, #0x40
- 0xfffffe000a08d1fc: retabsppc 0xfffffe000a08d17c
+ 0xfffffe000a1b434c: retabsppc 0xfffffe000a1b42cc
```
##### `0xfffffe000a08d248` → `0xfffffe000a1b4398` (42 → 42 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a08d2b8: add sp, sp, #0x40
- 0xfffffe000a08d2bc: autibsppc 0xfffffe000a08d24c
+ 0xfffffe000a1b440c: autibsppc 0xfffffe000a1b439c
```
##### `0xfffffe000a08d750` → `0xfffffe000a1b48a0` (40 → 40 instrs)
```diff
  0xfffffe000a08d7e8: ldp x24, x23, [sp], #0x40
- 0xfffffe000a08d7ec: retabsppc 0xfffffe000a08d754
+ 0xfffffe000a1b493c: retabsppc 0xfffffe000a1b48a4
```
##### `0xfffffe000a08d808` → `0xfffffe000a1b4958` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a08d940: add sp, sp, #0x70
- 0xfffffe000a08d944: retabsppc 0xfffffe000a08d80c
+ 0xfffffe000a1b4a94: retabsppc 0xfffffe000a1b495c
```
##### `0xfffffe000a08d96c` → `0xfffffe000a1b4abc` (171 → 171 instrs — refs: '_errorHandlerUnregister', 'IODART', '(%s) %s::%s: client_function=%p,%p clientObject=%p,%p client')
```diff
  0xfffffe000a08dbdc: add sp, sp, #0xd0
- 0xfffffe000a08dbe0: retabsppc 0xfffffe000a08d970
+ 0xfffffe000a1b4d30: retabsppc 0xfffffe000a1b4ac0
```
##### `0xfffffe000a08dc54` → `0xfffffe000a1b4da4` (13 → 13 instrs)
```diff
  0xfffffe000a08dc80: add sp, sp, #0x20
- 0xfffffe000a08dc84: retabsppc 0xfffffe000a08dc58
+ 0xfffffe000a1b4dd4: retabsppc 0xfffffe000a1b4da8
```
##### `0xfffffe000a08dc88` → `0xfffffe000a1b4dd8` (19 → 19 instrs)
```diff
  0xfffffe000a08dccc: ldp x20, x19, [sp], #0x20
- 0xfffffe000a08dcd0: retabsppc 0xfffffe000a08dc8c
+ 0xfffffe000a1b4e20: retabsppc 0xfffffe000a1b4ddc
```
##### `0xfffffe000a08dd5c` → `0xfffffe000a1b4eac` (19 → 19 instrs — refs: 'IODARTMapperNub')
```diff
  0xfffffe000a08dda0: ldp x29, x30, [sp], #0x10
- 0xfffffe000a08dda4: retabsppc 0xfffffe000a08dd60
+ 0xfffffe000a1b4ef4: retabsppc 0xfffffe000a1b4eb0
```
##### `0xfffffe000a08ddb0` → `0xfffffe000a1b4f00` (14 → 14 instrs)
```diff
  0xfffffe000a08dde0: ldp x29, x30, [sp], #0x10
- 0xfffffe000a08dde4: retabsppc 0xfffffe000a08ddb4
+ 0xfffffe000a1b4f34: retabsppc 0xfffffe000a1b4f04
```
##### `0xfffffe000a08dde8` → `0xfffffe000a1b4f38` (14 → 14 instrs)
```diff
  0xfffffe000a08de18: ldp x29, x30, [sp], #0x10
- 0xfffffe000a08de1c: retabsppc 0xfffffe000a08ddec
+ 0xfffffe000a1b4f6c: retabsppc 0xfffffe000a1b4f3c
```
##### `0xfffffe000a08de30` → `0xfffffe000a1b4f80` (15 → 15 instrs)
```diff
  0xfffffe000a08de60: ldp x20, x19, [sp], #0x20
- 0xfffffe000a08de64: autibsppc 0xfffffe000a08de34
+ 0xfffffe000a1b4fb4: autibsppc 0xfffffe000a1b4f84
```
##### `0xfffffe000a08de94` → `0xfffffe000a1b4fe4` (19 → 19 instrs — refs: 'IODARTMapperNub')
```diff
  0xfffffe000a08ded8: ldp x29, x30, [sp], #0x10
- 0xfffffe000a08dedc: retabsppc 0xfffffe000a08de98
+ 0xfffffe000a1b502c: retabsppc 0xfffffe000a1b4fe8
```
##### `0xfffffe000a08dee0` → `0xfffffe000a1b5030` (27 → 27 instrs)
```diff
  0xfffffe000a08df44: ldp x20, x19, [sp], #0x20
- 0xfffffe000a08df48: retabsppc 0xfffffe000a08dee4
+ 0xfffffe000a1b5098: retabsppc 0xfffffe000a1b5034
```
</details>
