# DART High-Level Diff: 27.2 (24B119) → 27.3 beta (24C5037i)

## Kext Overview

| Kext | Status | Functions (Old → New) | Changed / Added / Removed | Strings (+/-) |
| :--- | :--- | :---: | :---: | :---: |
| `com.apple.driver.AudioSharedDARTMapperProxy` | `changed` | `158 → 158` | `59 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.IODARTFamily` | `changed` | `398 → 398` | `214 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.AppleGen3DART` | `added` | — | — | — |
| `com.apple.driver.AppleT8110DART` | `removed` | — | — | — |

## `com.apple.driver.AudioSharedDARTMapperProxy` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe0007da8270` → `0xfffffe0007de2a20`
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
| `0xfffffe000a99ae80` | `0xfffffe000aac4e20` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a99aed4` | `0xfffffe000aac4e74` | `15 → 15` | `1` | — |
| `0xfffffe000a99af10` | `0xfffffe000aac4eb0` | `15 → 15` | `1` | — |
| `0xfffffe000a99af4c` | `0xfffffe000aac4eec` | `38 → 38` | `1` | — |
| `0xfffffe000a99afe4` | `0xfffffe000aac4f84` | `38 → 38` | `1` | — |
| `0xfffffe000a99b07c` | `0xfffffe000aac501c` | `15 → 15` | `1` | — |
| `0xfffffe000a99b0e0` | `0xfffffe000aac5080` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a99b12c` | `0xfffffe000aac50cc` | `28 → 28` | `1` | — |
| `0xfffffe000a99b1b0` | `0xfffffe000aac5150` | `24 → 24` | `1` | — |
| `0xfffffe000a99b210` | `0xfffffe000aac51b0` | `24 → 24` | `1` | — |
| `0xfffffe000a99b270` | `0xfffffe000aac5210` | `156 → 156` | `1` | — |
| `0xfffffe000a99b4e0` | `0xfffffe000aac5480` | `56 → 56` | `1` | — |
| `0xfffffe000a99b5c0` | `0xfffffe000aac5560` | `106 → 106` | `1` | — |
| `0xfffffe000a99b768` | `0xfffffe000aac5708` | `21 → 21` | `1` | — |
| `0xfffffe000a99b7e0` | `0xfffffe000aac5780` | `21 → 21` | `1` | — |
| `0xfffffe000a99b834` | `0xfffffe000aac57d4` | `18 → 18` | `1` | — |
| `0xfffffe000a99b87c` | `0xfffffe000aac581c` | `15 → 15` | `1` | — |
| `0xfffffe000a99b8c0` | `0xfffffe000aac5860` | `21 → 21` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a99b924` | `0xfffffe000aac58c4` | `7 → 7` | `1` | `/Library/Caches/com.apple.xbs/86B9E49E-EFB2-46FD-94DF-72AE05725D…`, `/Library/Caches/com.apple.xbs/E09B40F7-0D75-4ECD-B640-2994ACE89F…` |
| `0xfffffe000a99b970` | `0xfffffe000aac5910` | `51 → 51` | `1` | — |
| `0xfffffe000a99ba3c` | `0xfffffe000aac59dc` | `65 → 65` | `1` | — |
| `0xfffffe000a99bf2c` | `0xfffffe000aac5ecc` | `230 → 230` | `1` | — |
| `0xfffffe000a99c638` | `0xfffffe000aac65d8` | `210 → 210` | `1` | — |
| `0xfffffe000a99c980` | `0xfffffe000aac6920` | `210 → 210` | `1` | — |
| `0xfffffe000a99ccc8` | `0xfffffe000aac6c68` | `22 → 22` | `1` | — |
| `0xfffffe000a99cd20` | `0xfffffe000aac6cc0` | `29 → 29` | `1` | — |
| `0xfffffe000a99cdb0` | `0xfffffe000aac6d50` | `11 → 11` | `1` | — |
| `0xfffffe000a99cddc` | `0xfffffe000aac6d7c` | `47 → 47` | `1` | — |
| `0xfffffe000a99ce98` | `0xfffffe000aac6e38` | `407 → 407` | `1` | — |
| `0xfffffe000a99d4f4` | `0xfffffe000aac7494` | `174 → 174` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a99d7ac` | `0xfffffe000aac774c` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a99da3c` | `0xfffffe000aac79dc` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a99dcd8` | `0xfffffe000aac7c78` | `139 → 139` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a99df04` | `0xfffffe000aac7ea4` | `152 → 152` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a99e270` | `0xfffffe000aac8210` | `151 → 151` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a99e4cc` | `0xfffffe000aac846c` | `170 → 170` | `1` | — |
| `0xfffffe000a99e780` | `0xfffffe000aac8720` | `95 → 95` | `1` | — |
| `0xfffffe000a99e8fc` | `0xfffffe000aac889c` | `115 → 115` | `1` | — |
| `0xfffffe000a99ead4` | `0xfffffe000aac8a74` | `93 → 93` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a99ec48` | `0xfffffe000aac8be8` | `102 → 102` | `1` | — |
| `0xfffffe000a99ede0` | `0xfffffe000aac8d80` | `57 → 57` | `1` | — |
| `0xfffffe000a99eec4` | `0xfffffe000aac8e64` | `285 → 285` | `1` | — |
| `0xfffffe000a99f338` | `0xfffffe000aac92d8` | `145 → 145` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a99f57c` | `0xfffffe000aac951c` | `90 → 90` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a99f6f0` | `0xfffffe000aac9690` | `142 → 142` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a99f928` | `0xfffffe000aac98c8` | `89 → 89` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a99fa98` | `0xfffffe000aac9a38` | `64 → 64` | `1` | — |
| `0xfffffe000a99fb98` | `0xfffffe000aac9b38` | `89 → 89` | `1` | — |
| `0xfffffe000a99fcfc` | `0xfffffe000aac9c9c` | `102 → 102` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a99fe94` | `0xfffffe000aac9e34` | `101 → 101` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a9a0028` | `0xfffffe000aac9fc8` | `81 → 81` | `1` | — |
| `0xfffffe000a9a0258` | `0xfffffe000aaca1f8` | `26 → 26` | `1` | `started` |
| `0xfffffe000a9a02c0` | `0xfffffe000aaca260` | `24 → 24` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a9a0320` | `0xfffffe000aaca2c0` | `25 → 25` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a9a0384` | `0xfffffe000aaca324` | `26 → 26` | `1` | `!((mExclaveCommsEndpoint) == nullptr)` |
| `0xfffffe000a9a03ec` | `0xfffffe000aaca38c` | `26 → 26` | `1` | `!((mWorkLoop) == nullptr)` |
| `0xfffffe000a9a0454` | `0xfffffe000aaca3f4` | `26 → 26` | `1` | `!((provider) == nullptr)` |
| `0xfffffe000a9a04bc` | `0xfffffe000aaca45c` | `26 → 26` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a9a0524` | `0xfffffe000aaca4c4` | `26 → 26` | `1` | `ret = ret == 0 ` |

<details>
<summary><i>View normalized instruction diffs (top 40 of 59)</i></summary>

##### `0xfffffe000a99ae80` → `0xfffffe000aac4e20` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a99aec4: ldp x29, x30, [sp], #0x10
- 0xfffffe000a99aec8: retabsppc 0xfffffe000a99ae84
+ 0xfffffe000aac4e68: retabsppc 0xfffffe000aac4e24
```
##### `0xfffffe000a99aed4` → `0xfffffe000aac4e74` (15 → 15 instrs)
```diff
  0xfffffe000a99af08: ldp x29, x30, [sp], #0x10
- 0xfffffe000a99af0c: retabsppc 0xfffffe000a99aed8
+ 0xfffffe000aac4eac: retabsppc 0xfffffe000aac4e78
```
##### `0xfffffe000a99af10` → `0xfffffe000aac4eb0` (15 → 15 instrs)
```diff
  0xfffffe000a99af44: ldp x29, x30, [sp], #0x10
- 0xfffffe000a99af48: retabsppc 0xfffffe000a99af14
+ 0xfffffe000aac4ee8: retabsppc 0xfffffe000aac4eb4
```
##### `0xfffffe000a99af4c` → `0xfffffe000aac4eec` (38 → 38 instrs)
```diff
  0xfffffe000a99afd8: ldp x20, x19, [sp], #0x20
- 0xfffffe000a99afdc: autibsppc 0xfffffe000a99af50
+ 0xfffffe000aac4f7c: autibsppc 0xfffffe000aac4ef0
```
##### `0xfffffe000a99afe4` → `0xfffffe000aac4f84` (38 → 38 instrs)
```diff
  0xfffffe000a99b070: ldp x20, x19, [sp], #0x20
- 0xfffffe000a99b074: autibsppc 0xfffffe000a99afe8
+ 0xfffffe000aac5014: autibsppc 0xfffffe000aac4f88
```
##### `0xfffffe000a99b07c` → `0xfffffe000aac501c` (15 → 15 instrs)
```diff
  0xfffffe000a99b0ac: ldp x20, x19, [sp], #0x20
- 0xfffffe000a99b0b0: autibsppc 0xfffffe000a99b080
+ 0xfffffe000aac5050: autibsppc 0xfffffe000aac5020
```
##### `0xfffffe000a99b0e0` → `0xfffffe000aac5080` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a99b124: ldp x29, x30, [sp], #0x10
- 0xfffffe000a99b128: retabsppc 0xfffffe000a99b0e4
+ 0xfffffe000aac50c8: retabsppc 0xfffffe000aac5084
```
##### `0xfffffe000a99b12c` → `0xfffffe000aac50cc` (28 → 28 instrs)
```diff
  0xfffffe000a99b194: ldp x20, x19, [sp], #0x20
- 0xfffffe000a99b198: retabsppc 0xfffffe000a99b130
+ 0xfffffe000aac5138: retabsppc 0xfffffe000aac50d0
```
##### `0xfffffe000a99b1b0` → `0xfffffe000aac5150` (24 → 24 instrs)
```diff
  0xfffffe000a99b208: ldp x20, x19, [sp], #0x20
- 0xfffffe000a99b20c: retabsppc 0xfffffe000a99b1b4
+ 0xfffffe000aac51ac: retabsppc 0xfffffe000aac5154
```
##### `0xfffffe000a99b210` → `0xfffffe000aac51b0` (24 → 24 instrs)
```diff
  0xfffffe000a99b268: ldp x20, x19, [sp], #0x20
- 0xfffffe000a99b26c: retabsppc 0xfffffe000a99b214
+ 0xfffffe000aac520c: retabsppc 0xfffffe000aac51b4
```
##### `0xfffffe000a99b270` → `0xfffffe000aac5210` (156 → 156 instrs)
```diff
  0xfffffe000a99b4d8: add sp, sp, #0x40
- 0xfffffe000a99b4dc: retabsppc 0xfffffe000a99b274
+ 0xfffffe000aac547c: retabsppc 0xfffffe000aac5214
```
##### `0xfffffe000a99b4e0` → `0xfffffe000aac5480` (56 → 56 instrs)
```diff
  0xfffffe000a99b5b8: add sp, sp, #0xa0
- 0xfffffe000a99b5bc: retabsppc 0xfffffe000a99b4e4
+ 0xfffffe000aac555c: retabsppc 0xfffffe000aac5484
```
##### `0xfffffe000a99b5c0` → `0xfffffe000aac5560` (106 → 106 instrs)
```diff
  0xfffffe000a99b738: add sp, sp, #0x70
- 0xfffffe000a99b73c: retabsppc 0xfffffe000a99b5c4
+ 0xfffffe000aac56dc: retabsppc 0xfffffe000aac5564
```
##### `0xfffffe000a99b768` → `0xfffffe000aac5708` (21 → 21 instrs)
```diff
  0xfffffe000a99b7b4: add sp, sp, #0x30
- 0xfffffe000a99b7b8: retabsppc 0xfffffe000a99b76c
+ 0xfffffe000aac5758: retabsppc 0xfffffe000aac570c
```
##### `0xfffffe000a99b7e0` → `0xfffffe000aac5780` (21 → 21 instrs)
```diff
  0xfffffe000a99b82c: add sp, sp, #0x30
- 0xfffffe000a99b830: retabsppc 0xfffffe000a99b7e4
+ 0xfffffe000aac57d0: retabsppc 0xfffffe000aac5784
```
##### `0xfffffe000a99b834` → `0xfffffe000aac57d4` (18 → 18 instrs)
```diff
  0xfffffe000a99b870: ldp x20, x19, [sp], #0x20
- 0xfffffe000a99b874: autibsppc 0xfffffe000a99b838
+ 0xfffffe000aac5814: autibsppc 0xfffffe000aac57d8
```
##### `0xfffffe000a99b87c` → `0xfffffe000aac581c` (15 → 15 instrs)
```diff
  0xfffffe000a99b8ac: ldp x20, x19, [sp], #0x20
- 0xfffffe000a99b8b0: autibsppc 0xfffffe000a99b880
+ 0xfffffe000aac5850: autibsppc 0xfffffe000aac5820
```
##### `0xfffffe000a99b8c0` → `0xfffffe000aac5860` (21 → 21 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a99b90c: ldp x29, x30, [sp], #0x10
- 0xfffffe000a99b910: retabsppc 0xfffffe000a99b8c4
+ 0xfffffe000aac58b0: retabsppc 0xfffffe000aac5864
```
##### `0xfffffe000a99b924` → `0xfffffe000aac58c4` (7 → 7 instrs — refs: '/Library/Caches/com.apple.xbs/86B9E49E-EFB2-46FD-94DF-72AE05', '/Library/Caches/com.apple.xbs/E09B40F7-0D75-4ECD-B640-2994AC')
```diff
  0xfffffe000a99b928: adrp x8, 0xfffffe0007da8000
- 0xfffffe000a99b92c: add x8, x8, #0x96a
+ 0xfffffe000aac58cc: add x8, x8, #0x11a
```
##### `0xfffffe000a99b970` → `0xfffffe000aac5910` (51 → 51 instrs)
```diff
  0xfffffe000a99ba30: add sp, sp, #0xf0
- 0xfffffe000a99ba34: retabsppc 0xfffffe000a99b974
+ 0xfffffe000aac59d4: retabsppc 0xfffffe000aac5914
```
##### `0xfffffe000a99ba3c` → `0xfffffe000aac59dc` (65 → 65 instrs)
```diff
  0xfffffe000a99bb34: add sp, sp, #0x110
- 0xfffffe000a99bb38: retabsppc 0xfffffe000a99ba40
+ 0xfffffe000aac5ad8: retabsppc 0xfffffe000aac59e0
```
##### `0xfffffe000a99bf2c` → `0xfffffe000aac5ecc` (230 → 230 instrs)
```diff
  0xfffffe000a99c2b4: add sp, sp, #0x150
- 0xfffffe000a99c2b8: retabsppc 0xfffffe000a99bf30
+ 0xfffffe000aac6258: retabsppc 0xfffffe000aac5ed0
```
##### `0xfffffe000a99c638` → `0xfffffe000aac65d8` (210 → 210 instrs)
```diff
  0xfffffe000a99c970: add sp, sp, #0x130
- 0xfffffe000a99c974: retabsppc 0xfffffe000a99c63c
+ 0xfffffe000aac6914: retabsppc 0xfffffe000aac65dc
```
##### `0xfffffe000a99c980` → `0xfffffe000aac6920` (210 → 210 instrs)
```diff
  0xfffffe000a99ccb8: add sp, sp, #0x130
- 0xfffffe000a99ccbc: retabsppc 0xfffffe000a99c984
+ 0xfffffe000aac6c5c: retabsppc 0xfffffe000aac6924
```
##### `0xfffffe000a99ccc8` → `0xfffffe000aac6c68` (22 → 22 instrs)
```diff
  0xfffffe000a99cd18: ldp x20, x19, [sp], #0x20
- 0xfffffe000a99cd1c: retabsppc 0xfffffe000a99cccc
+ 0xfffffe000aac6cbc: retabsppc 0xfffffe000aac6c6c
```
##### `0xfffffe000a99cd20` → `0xfffffe000aac6cc0` (29 → 29 instrs)
```diff
  0xfffffe000a99cd8c: ldp x22, x21, [sp], #0x30
- 0xfffffe000a99cd90: retabsppc 0xfffffe000a99cd24
+ 0xfffffe000aac6d30: retabsppc 0xfffffe000aac6cc4
```
##### `0xfffffe000a99cdb0` → `0xfffffe000aac6d50` (11 → 11 instrs)
```diff
  0xfffffe000a99cdd4: add sp, sp, #0x20
- 0xfffffe000a99cdd8: retabsppc 0xfffffe000a99cdb4
+ 0xfffffe000aac6d78: retabsppc 0xfffffe000aac6d54
```
##### `0xfffffe000a99cddc` → `0xfffffe000aac6d7c` (47 → 47 instrs)
```diff
  0xfffffe000a99ce90: add sp, sp, #0x60
- 0xfffffe000a99ce94: retabsppc 0xfffffe000a99cde0
+ 0xfffffe000aac6e34: retabsppc 0xfffffe000aac6d80
```
##### `0xfffffe000a99ce98` → `0xfffffe000aac6e38` (407 → 407 instrs)
```diff
  0xfffffe000a99d4c0: add sp, sp, #0xf0
- 0xfffffe000a99d4c4: retabsppc 0xfffffe000a99ce9c
+ 0xfffffe000aac7464: retabsppc 0xfffffe000aac6e3c
```
##### `0xfffffe000a99d4f4` → `0xfffffe000aac7494` (174 → 174 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a99d780: add sp, sp, #0x60
- 0xfffffe000a99d784: retabsppc 0xfffffe000a99d4f8
+ 0xfffffe000aac7724: retabsppc 0xfffffe000aac7498
```
##### `0xfffffe000a99d7ac` → `0xfffffe000aac774c` (164 → 164 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a99da10: add sp, sp, #0x60
- 0xfffffe000a99da14: retabsppc 0xfffffe000a99d7b0
+ 0xfffffe000aac79b4: retabsppc 0xfffffe000aac7750
```
##### `0xfffffe000a99da3c` → `0xfffffe000aac79dc` (164 → 164 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a99dca0: add sp, sp, #0x60
- 0xfffffe000a99dca4: retabsppc 0xfffffe000a99da40
+ 0xfffffe000aac7c44: retabsppc 0xfffffe000aac79e0
```
##### `0xfffffe000a99dcd8` → `0xfffffe000aac7c78` (139 → 139 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a99de98: add sp, sp, #0x120
- 0xfffffe000a99de9c: retabsppc 0xfffffe000a99dcdc
+ 0xfffffe000aac7e3c: retabsppc 0xfffffe000aac7c7c
```
##### `0xfffffe000a99df04` → `0xfffffe000aac7ea4` (152 → 152 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffe000a99e120: add sp, sp, #0x130
- 0xfffffe000a99e124: retabsppc 0xfffffe000a99df08
+ 0xfffffe000aac80c4: retabsppc 0xfffffe000aac7ea8
```
##### `0xfffffe000a99e270` → `0xfffffe000aac8210` (151 → 151 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a99e490: add sp, sp, #0x120
- 0xfffffe000a99e494: retabsppc 0xfffffe000a99e274
+ 0xfffffe000aac8434: retabsppc 0xfffffe000aac8214
```
##### `0xfffffe000a99e4cc` → `0xfffffe000aac846c` (170 → 170 instrs)
```diff
  0xfffffe000a99e750: add sp, sp, #0x140
- 0xfffffe000a99e754: retabsppc 0xfffffe000a99e4d0
+ 0xfffffe000aac86f4: retabsppc 0xfffffe000aac8470
```
##### `0xfffffe000a99e780` → `0xfffffe000aac8720` (95 → 95 instrs)
```diff
  0xfffffe000a99e8e8: add sp, sp, #0xf0
- 0xfffffe000a99e8ec: retabsppc 0xfffffe000a99e784
+ 0xfffffe000aac888c: retabsppc 0xfffffe000aac8724
```
##### `0xfffffe000a99e8fc` → `0xfffffe000aac889c` (115 → 115 instrs)
```diff
  0xfffffe000a99eabc: add sp, sp, #0x160
- 0xfffffe000a99eac0: retabsppc 0xfffffe000a99e900
+ 0xfffffe000aac8a60: retabsppc 0xfffffe000aac88a0
```
##### `0xfffffe000a99ead4` → `0xfffffe000aac8a74` (93 → 93 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a99ec1c: add sp, sp, #0x120
- 0xfffffe000a99ec20: retabsppc 0xfffffe000a99ead8
+ 0xfffffe000aac8bc0: retabsppc 0xfffffe000aac8a78
```
##### `0xfffffe000a99ec48` → `0xfffffe000aac8be8` (102 → 102 instrs)
```diff
  0xfffffe000a99edcc: add sp, sp, #0x110
- 0xfffffe000a99edd0: retabsppc 0xfffffe000a99ec4c
+ 0xfffffe000aac8d70: retabsppc 0xfffffe000aac8bec
```
</details>

## `com.apple.driver.IODARTFamily` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe00079c8a10` → `0xfffffe00079ff0f0`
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
| `0xfffffe000a08d030` | `0xfffffe000a1b4440` | `280 → 280` | `7` | — |
| `0xfffffe000a097d44` | `0xfffffe000a1bf154` | `375 → 375` | `4` | `callPlatformFunction`, `IODARTMapper`, `(%s) %s::%s: passed object %p is not IODARTVMAllocator\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a08ded0` | `0xfffffe000a1b52e0` | `30 → 30` | `2` | — |
| `0xfffffe000a092f00` | `0xfffffe000a1ba310` | `95 → 95` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0934b4` | `0xfffffe000a1ba8c4` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a093538` | `0xfffffe000a1ba948` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a093a44` | `0xfffffe000a1bae54` | `78 → 78` | `2` | `_iomdCacheReclaimStop`, `IODARTMapper`, `(%s) %s::%s: result=%d,_reclaimScheduled=%d\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a096000` | `0xfffffe000a1bd410` | `112 → 112` | `2` | `_iovmFree`, `IODARTMapper`, `(%s) %s::%s: free request at 0x%08x has different number of clie…`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a09c524` | `0xfffffe000a1c3934` | `388 → 388` | `2` | `retrieveVMLimits`, `externalMethod`, `IODARTMapperClient`, `(%s) %s::%s: GetAllocations: no structure or descriptor\n` |
| `0xfffffe000a08aeb0` | `0xfffffe000a1b22c0` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a08af04` | `0xfffffe000a1b2314` | `17 → 17` | `1` | `dead-mappings` |
| `0xfffffe000a08af60` | `0xfffffe000a1b2370` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a08afe4` | `0xfffffe000a1b23f4` | `367 → 367` | `1` | `dart-options`, `smmu-options`, `manual-availability`, `relaxed-rw-protections`, +12 more |
| `0xfffffe000a08b5a0` | `0xfffffe000a1b29b0` | `31 → 31` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a08b61c` | `0xfffffe000a1b2a2c` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a08b780` | `0xfffffe000a1b2b90` | `45 → 45` | `1` | — |
| `0xfffffe000a08b834` | `0xfffffe000a1b2c44` | `13 → 13` | `1` | — |
| `0xfffffe000a08b884` | `0xfffffe000a1b2c94` | `39 → 39` | `1` | — |
| `0xfffffe000a08b920` | `0xfffffe000a1b2d30` | `60 → 60` | `1` | — |
| `0xfffffe000a08ba10` | `0xfffffe000a1b2e20` | `39 → 39` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a08badc` | `0xfffffe000a1b2eec` | `209 → 209` | `1` | `pt-region-%d`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a08be20` | `0xfffffe000a1b3230` | `83 → 83` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a08bf6c` | `0xfffffe000a1b337c` | `77 → 77` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a08c0a0` | `0xfffffe000a1b34b0` | `109 → 109` | `1` | `%s(%d): L%u(%d) page table @ %p:\n`, `  %016llx`, `%s L%u(%d): %04X:`, `%s\n` |
| `0xfffffe000a08c254` | `0xfffffe000a1b3664` | `50 → 50` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a08c31c` | `0xfffffe000a1b372c` | `648 → 648` | `1` | `real-time`, `l%u-tt-%u`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, +3 more |
| `0xfffffe000a08cd88` | `0xfffffe000a1b4198` | `57 → 57` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a08ceb8` | `0xfffffe000a1b42c8` | `43 → 43` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a08cf88` | `0xfffffe000a1b4398` | `42 → 42` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a08d490` | `0xfffffe000a1b48a0` | `40 → 40` | `1` | — |
| `0xfffffe000a08d548` | `0xfffffe000a1b4958` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a08d6ac` | `0xfffffe000a1b4abc` | `171 → 171` | `1` | `_errorHandlerUnregister`, `IODART`, `(%s) %s::%s: client_function=%p,%p clientObject=%p,%p clientOpti…`, `/IODART.cpp`, +1 more |
| `0xfffffe000a08d994` | `0xfffffe000a1b4da4` | `13 → 13` | `1` | — |
| `0xfffffe000a08d9c8` | `0xfffffe000a1b4dd8` | `19 → 19` | `1` | — |
| `0xfffffe000a08da9c` | `0xfffffe000a1b4eac` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a08daf0` | `0xfffffe000a1b4f00` | `14 → 14` | `1` | — |
| `0xfffffe000a08db28` | `0xfffffe000a1b4f38` | `14 → 14` | `1` | — |
| `0xfffffe000a08db70` | `0xfffffe000a1b4f80` | `15 → 15` | `1` | — |
| `0xfffffe000a08dbd4` | `0xfffffe000a1b4fe4` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a08dc20` | `0xfffffe000a1b5030` | `27 → 27` | `1` | — |
| `0xfffffe000a08dca0` | `0xfffffe000a1b50b0` | `23 → 23` | `1` | — |
| `0xfffffe000a08dcfc` | `0xfffffe000a1b510c` | `23 → 23` | `1` | — |
| `0xfffffe000a08dd58` | `0xfffffe000a1b5168` | `27 → 27` | `1` | — |
| `0xfffffe000a08ddc4` | `0xfffffe000a1b51d4` | `45 → 45` | `1` | — |
| `0xfffffe000a08de78` | `0xfffffe000a1b5288` | `22 → 22` | `1` | — |
| `0xfffffe000a08e018` | `0xfffffe000a1b5428` | `38 → 38` | `1` | `IODART`, `IODARTMapperNub` |
| `0xfffffe000a08e0b0` | `0xfffffe000a1b54c0` | `12 → 12` | `1` | — |
| `0xfffffe000a08e0fc` | `0xfffffe000a1b550c` | `19 → 19` | `1` | `IODARTClient` |
| `0xfffffe000a08e150` | `0xfffffe000a1b5560` | `14 → 14` | `1` | — |
| `0xfffffe000a08e188` | `0xfffffe000a1b5598` | `14 → 14` | `1` | — |
| `0xfffffe000a08e1d0` | `0xfffffe000a1b55e0` | `15 → 15` | `1` | — |
| `0xfffffe000a08e234` | `0xfffffe000a1b5644` | `19 → 19` | `1` | `IODARTClient` |
| `0xfffffe000a08e280` | `0xfffffe000a1b5690` | `27 → 27` | `1` | — |
| `0xfffffe000a08e300` | `0xfffffe000a1b5710` | `23 → 23` | `1` | — |
| `0xfffffe000a08e35c` | `0xfffffe000a1b576c` | `23 → 23` | `1` | — |
| `0xfffffe000a08e3c0` | `0xfffffe000a1b57d0` | `33 → 33` | `1` | — |
| `0xfffffe000a08e444` | `0xfffffe000a1b5854` | `77 → 77` | `1` | `destroyMapper` |
| `0xfffffe000a08e578` | `0xfffffe000a1b5988` | `32 → 32` | `1` | — |
| `0xfffffe000a08e5f8` | `0xfffffe000a1b5a08` | `96 → 96` | `1` | `_mapClientBuffer`, `IODARTClient`, `(%s) %s::%s: descriptor map failed\n`, `/IODARTClient.cpp`, +1 more |
| `0xfffffe000a08e778` | `0xfffffe000a1b5b88` | `62 → 62` | `1` | — |
| … | … | … | … | _154 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 214)</i></summary>

##### `0xfffffe000a08d030` → `0xfffffe000a1b4440` (280 → 280 instrs)
```diff
  0xfffffe000a08d0dc: ldp x26, x25, [sp], #0x50
- 0xfffffe000a08d0e0: autibsppc 0xfffffe000a08d034
+ 0xfffffe000a1b44f0: autibsppc 0xfffffe000a1b4444
  0xfffffe000a08d128: ldp x26, x25, [sp], #0x50
- 0xfffffe000a08d12c: autibsppc 0xfffffe000a08d034
+ 0xfffffe000a1b453c: autibsppc 0xfffffe000a1b4444
  0xfffffe000a08d160: ldp x26, x25, [sp], #0x50
- 0xfffffe000a08d164: retabsppc 0xfffffe000a08d034
+ 0xfffffe000a1b4574: retabsppc 0xfffffe000a1b4444
  0xfffffe000a08d24c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a08d250: autibsppc 0xfffffe000a08d034
+ 0xfffffe000a1b4660: autibsppc 0xfffffe000a1b4444
  0xfffffe000a08d320: ldp x26, x25, [sp], #0x50
- 0xfffffe000a08d324: autibsppc 0xfffffe000a08d034
+ 0xfffffe000a1b4734: autibsppc 0xfffffe000a1b4444
  0xfffffe000a08d3c8: ldp x26, x25, [sp], #0x50
- 0xfffffe000a08d3cc: autibsppc 0xfffffe000a08d034
+ 0xfffffe000a1b47dc: autibsppc 0xfffffe000a1b4444
  0xfffffe000a08d47c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a08d480: autibsppc 0xfffffe000a08d034
+ 0xfffffe000a1b4890: autibsppc 0xfffffe000a1b4444
```
##### `0xfffffe000a097d44` → `0xfffffe000a1bf154` (375 → 375 instrs — refs: 'callPlatformFunction', 'IODARTMapper', '(%s) %s::%s: passed object %p is not IODARTVMAllocator\n')
```diff
  0xfffffe000a097fa8: add sp, sp, #0x90
- 0xfffffe000a097fac: autibsppc 0xfffffe000a097d48
+ 0xfffffe000a1bf3bc: autibsppc 0xfffffe000a1bf158
  0xfffffe000a098040: add sp, sp, #0x90
- 0xfffffe000a098044: autibsppc 0xfffffe000a097d48
+ 0xfffffe000a1bf454: autibsppc 0xfffffe000a1bf158
  0xfffffe000a09814c: add sp, sp, #0x90
- 0xfffffe000a098150: retabsppc 0xfffffe000a097d48
+ 0xfffffe000a1bf560: retabsppc 0xfffffe000a1bf158
  0xfffffe000a098190: add sp, sp, #0x90
- 0xfffffe000a098194: autibsppc 0xfffffe000a097d48
+ 0xfffffe000a1bf5a4: autibsppc 0xfffffe000a1bf158
```
##### `0xfffffe000a08ded0` → `0xfffffe000a1b52e0` (30 → 30 instrs)
```diff
  0xfffffe000a08df08: ldp x22, x21, [sp], #0x30
- 0xfffffe000a08df0c: retabsppc 0xfffffe000a08ded4
+ 0xfffffe000a1b531c: retabsppc 0xfffffe000a1b52e4
  0xfffffe000a08df34: ldp x22, x21, [sp], #0x30
- 0xfffffe000a08df38: autibsppc 0xfffffe000a08ded4
+ 0xfffffe000a1b5348: autibsppc 0xfffffe000a1b52e4
```
##### `0xfffffe000a092f00` → `0xfffffe000a1ba310` (95 → 95 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a092f4c: add sp, sp, #0x40
- 0xfffffe000a092f50: retabsppc 0xfffffe000a092f04
+ 0xfffffe000a1ba360: retabsppc 0xfffffe000a1ba314
  0xfffffe000a093018: add sp, sp, #0x40
- 0xfffffe000a09301c: autibsppc 0xfffffe000a092f04
+ 0xfffffe000a1ba42c: autibsppc 0xfffffe000a1ba314
```
##### `0xfffffe000a0934b4` → `0xfffffe000a1ba8c4` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0934f8: add sp, sp, #0x40
- 0xfffffe000a0934fc: autibsppc 0xfffffe000a0934b8
+ 0xfffffe000a1ba90c: autibsppc 0xfffffe000a1ba8c8
  0xfffffe000a09350c: add sp, sp, #0x40
- 0xfffffe000a093510: retabsppc 0xfffffe000a0934b8
+ 0xfffffe000a1ba920: retabsppc 0xfffffe000a1ba8c8
```
##### `0xfffffe000a093538` → `0xfffffe000a1ba948` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a09357c: add sp, sp, #0x40
- 0xfffffe000a093580: autibsppc 0xfffffe000a09353c
+ 0xfffffe000a1ba990: autibsppc 0xfffffe000a1ba94c
  0xfffffe000a093590: add sp, sp, #0x40
- 0xfffffe000a093594: retabsppc 0xfffffe000a09353c
+ 0xfffffe000a1ba9a4: retabsppc 0xfffffe000a1ba94c
```
##### `0xfffffe000a093a44` → `0xfffffe000a1bae54` (78 → 78 instrs — refs: '_iomdCacheReclaimStop', 'IODARTMapper', '(%s) %s::%s: result=%d,_reclaimScheduled=%d\n')
```diff
  0xfffffe000a093b0c: add sp, sp, #0x50
- 0xfffffe000a093b10: retabsppc 0xfffffe000a093a48
+ 0xfffffe000a1baf20: retabsppc 0xfffffe000a1bae58
  0xfffffe000a093b4c: add sp, sp, #0x50
- 0xfffffe000a093b50: autibsppc 0xfffffe000a093a48
+ 0xfffffe000a1baf60: autibsppc 0xfffffe000a1bae58
```
##### `0xfffffe000a096000` → `0xfffffe000a1bd410` (112 → 112 instrs — refs: '_iovmFree', 'IODARTMapper', '(%s) %s::%s: free request at 0x%08x has different number of ')
```diff
  0xfffffe000a0960d8: add sp, sp, #0xa0
- 0xfffffe000a0960dc: autibsppc 0xfffffe000a096004
+ 0xfffffe000a1bd4ec: autibsppc 0xfffffe000a1bd414
  0xfffffe000a096194: add sp, sp, #0xa0
- 0xfffffe000a096198: retabsppc 0xfffffe000a096004
+ 0xfffffe000a1bd5a8: retabsppc 0xfffffe000a1bd414
```
##### `0xfffffe000a09c524` → `0xfffffe000a1c3934` (388 → 388 instrs — refs: 'retrieveVMLimits', 'externalMethod', 'IODARTMapperClient')
```diff
  0xfffffe000a09c940: add sp, sp, #0xa0
- 0xfffffe000a09c944: autibsppc 0xfffffe000a09c528
+ 0xfffffe000a1c3d54: autibsppc 0xfffffe000a1c3938
  0xfffffe000a09c98c: add sp, sp, #0xa0
- 0xfffffe000a09c990: retabsppc 0xfffffe000a09c528
+ 0xfffffe000a1c3da0: retabsppc 0xfffffe000a1c3938
```
##### `0xfffffe000a08aeb0` → `0xfffffe000a1b22c0` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a08aef4: ldp x29, x30, [sp], #0x10
- 0xfffffe000a08aef8: retabsppc 0xfffffe000a08aeb4
+ 0xfffffe000a1b2308: retabsppc 0xfffffe000a1b22c4
```
##### `0xfffffe000a08af04` → `0xfffffe000a1b2314` (17 → 17 instrs — refs: 'dead-mappings')
```diff
  0xfffffe000a08af40: ldp x29, x30, [sp], #0x10
- 0xfffffe000a08af44: retabsppc 0xfffffe000a08af08
+ 0xfffffe000a1b2354: retabsppc 0xfffffe000a1b2318
```
##### `0xfffffe000a08af60` → `0xfffffe000a1b2370` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a08afa4: ldp x29, x30, [sp], #0x10
- 0xfffffe000a08afa8: retabsppc 0xfffffe000a08af64
+ 0xfffffe000a1b23b8: retabsppc 0xfffffe000a1b2374
```
##### `0xfffffe000a08afe4` → `0xfffffe000a1b23f4` (367 → 367 instrs — refs: 'dart-options', 'smmu-options', 'manual-availability')
```diff
  0xfffffe000a08b4f4: add sp, sp, #0x60
- 0xfffffe000a08b4f8: retabsppc 0xfffffe000a08afe8
+ 0xfffffe000a1b2908: retabsppc 0xfffffe000a1b23f8
```
##### `0xfffffe000a08b5a0` → `0xfffffe000a1b29b0` (31 → 31 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a08b5e4: add sp, sp, #0x30
- 0xfffffe000a08b5e8: retabsppc 0xfffffe000a08b5a4
+ 0xfffffe000a1b29f8: retabsppc 0xfffffe000a1b29b4
```
##### `0xfffffe000a08b61c` → `0xfffffe000a1b2a2c` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a08b748: add sp, sp, #0x50
- 0xfffffe000a08b74c: autibsppc 0xfffffe000a08b620
+ 0xfffffe000a1b2b5c: autibsppc 0xfffffe000a1b2a30
```
##### `0xfffffe000a08b780` → `0xfffffe000a1b2b90` (45 → 45 instrs)
```diff
  0xfffffe000a08b82c: ldp x22, x21, [sp], #0x30
- 0xfffffe000a08b830: retabsppc 0xfffffe000a08b784
+ 0xfffffe000a1b2c40: retabsppc 0xfffffe000a1b2b94
```
##### `0xfffffe000a08b834` → `0xfffffe000a1b2c44` (13 → 13 instrs)
```diff
  0xfffffe000a08b860: ldp x20, x19, [sp], #0x20
- 0xfffffe000a08b864: retabsppc 0xfffffe000a08b838
+ 0xfffffe000a1b2c74: retabsppc 0xfffffe000a1b2c48
```
##### `0xfffffe000a08b884` → `0xfffffe000a1b2c94` (39 → 39 instrs)
```diff
  0xfffffe000a08b914: ldp x22, x21, [sp], #0x30
- 0xfffffe000a08b918: autibsppc 0xfffffe000a08b884
+ 0xfffffe000a1b2d28: autibsppc 0xfffffe000a1b2c94
```
##### `0xfffffe000a08b920` → `0xfffffe000a1b2d30` (60 → 60 instrs)
```diff
  0xfffffe000a08ba08: ldp x22, x21, [sp], #0x30
- 0xfffffe000a08ba0c: retabsppc 0xfffffe000a08b924
+ 0xfffffe000a1b2e1c: retabsppc 0xfffffe000a1b2d34
```
##### `0xfffffe000a08ba10` → `0xfffffe000a1b2e20` (39 → 39 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a08ba80: add sp, sp, #0x40
- 0xfffffe000a08ba84: retabsppc 0xfffffe000a08ba14
+ 0xfffffe000a1b2e94: retabsppc 0xfffffe000a1b2e24
```
##### `0xfffffe000a08badc` → `0xfffffe000a1b2eec` (209 → 209 instrs — refs: 'pt-region-%d', '/IODART.cpp', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a08bd84: add sp, sp, #0x110
- 0xfffffe000a08bd88: retabsppc 0xfffffe000a08bae0
+ 0xfffffe000a1b3198: retabsppc 0xfffffe000a1b2ef0
```
##### `0xfffffe000a08be20` → `0xfffffe000a1b3230` (83 → 83 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a08bf34: add sp, sp, #0x30
- 0xfffffe000a08bf38: retabsppc 0xfffffe000a08be24
+ 0xfffffe000a1b3348: retabsppc 0xfffffe000a1b3234
```
##### `0xfffffe000a08bf6c` → `0xfffffe000a1b337c` (77 → 77 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a08c044: add sp, sp, #0x70
- 0xfffffe000a08c048: retabsppc 0xfffffe000a08bf70
+ 0xfffffe000a1b3458: retabsppc 0xfffffe000a1b3380
```
##### `0xfffffe000a08c0a0` → `0xfffffe000a1b34b0` (109 → 109 instrs — refs: '%s(%d): L%u(%d) page table @ %p:\n', '  %016llx', '%s L%u(%d): %04X:')
```diff
  0xfffffe000a08c168: add sp, sp, #0x1a0
- 0xfffffe000a08c16c: retabsppc 0xfffffe000a08c0a4
+ 0xfffffe000a1b357c: retabsppc 0xfffffe000a1b34b4
```
##### `0xfffffe000a08c254` → `0xfffffe000a1b3664` (50 → 50 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a08c2cc: add sp, sp, #0x30
- 0xfffffe000a08c2d0: retabsppc 0xfffffe000a08c258
+ 0xfffffe000a1b36e0: retabsppc 0xfffffe000a1b3668
```
##### `0xfffffe000a08c31c` → `0xfffffe000a1b372c` (648 → 648 instrs — refs: 'real-time', 'l%u-tt-%u', '/IODART.cpp')
```diff
  0xfffffe000a08cc70: add sp, sp, #0x130
- 0xfffffe000a08cc74: retabsppc 0xfffffe000a08c320
+ 0xfffffe000a1b4084: retabsppc 0xfffffe000a1b3730
```
##### `0xfffffe000a08cd88` → `0xfffffe000a1b4198` (57 → 57 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a08ce1c: add sp, sp, #0x30
- 0xfffffe000a08ce20: retabsppc 0xfffffe000a08cd8c
+ 0xfffffe000a1b4230: retabsppc 0xfffffe000a1b419c
```
##### `0xfffffe000a08ceb8` → `0xfffffe000a1b42c8` (43 → 43 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a08cf38: add sp, sp, #0x40
- 0xfffffe000a08cf3c: retabsppc 0xfffffe000a08cebc
+ 0xfffffe000a1b434c: retabsppc 0xfffffe000a1b42cc
```
##### `0xfffffe000a08cf88` → `0xfffffe000a1b4398` (42 → 42 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a08cff8: add sp, sp, #0x40
- 0xfffffe000a08cffc: autibsppc 0xfffffe000a08cf8c
+ 0xfffffe000a1b440c: autibsppc 0xfffffe000a1b439c
```
##### `0xfffffe000a08d490` → `0xfffffe000a1b48a0` (40 → 40 instrs)
```diff
  0xfffffe000a08d528: ldp x24, x23, [sp], #0x40
- 0xfffffe000a08d52c: retabsppc 0xfffffe000a08d494
+ 0xfffffe000a1b493c: retabsppc 0xfffffe000a1b48a4
```
##### `0xfffffe000a08d548` → `0xfffffe000a1b4958` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a08d680: add sp, sp, #0x70
- 0xfffffe000a08d684: retabsppc 0xfffffe000a08d54c
+ 0xfffffe000a1b4a94: retabsppc 0xfffffe000a1b495c
```
##### `0xfffffe000a08d6ac` → `0xfffffe000a1b4abc` (171 → 171 instrs — refs: '_errorHandlerUnregister', 'IODART', '(%s) %s::%s: client_function=%p,%p clientObject=%p,%p client')
```diff
  0xfffffe000a08d91c: add sp, sp, #0xd0
- 0xfffffe000a08d920: retabsppc 0xfffffe000a08d6b0
+ 0xfffffe000a1b4d30: retabsppc 0xfffffe000a1b4ac0
```
##### `0xfffffe000a08d994` → `0xfffffe000a1b4da4` (13 → 13 instrs)
```diff
  0xfffffe000a08d9c0: add sp, sp, #0x20
- 0xfffffe000a08d9c4: retabsppc 0xfffffe000a08d998
+ 0xfffffe000a1b4dd4: retabsppc 0xfffffe000a1b4da8
```
##### `0xfffffe000a08d9c8` → `0xfffffe000a1b4dd8` (19 → 19 instrs)
```diff
  0xfffffe000a08da0c: ldp x20, x19, [sp], #0x20
- 0xfffffe000a08da10: retabsppc 0xfffffe000a08d9cc
+ 0xfffffe000a1b4e20: retabsppc 0xfffffe000a1b4ddc
```
##### `0xfffffe000a08da9c` → `0xfffffe000a1b4eac` (19 → 19 instrs — refs: 'IODARTMapperNub')
```diff
  0xfffffe000a08dae0: ldp x29, x30, [sp], #0x10
- 0xfffffe000a08dae4: retabsppc 0xfffffe000a08daa0
+ 0xfffffe000a1b4ef4: retabsppc 0xfffffe000a1b4eb0
```
##### `0xfffffe000a08daf0` → `0xfffffe000a1b4f00` (14 → 14 instrs)
```diff
  0xfffffe000a08db20: ldp x29, x30, [sp], #0x10
- 0xfffffe000a08db24: retabsppc 0xfffffe000a08daf4
+ 0xfffffe000a1b4f34: retabsppc 0xfffffe000a1b4f04
```
##### `0xfffffe000a08db28` → `0xfffffe000a1b4f38` (14 → 14 instrs)
```diff
  0xfffffe000a08db58: ldp x29, x30, [sp], #0x10
- 0xfffffe000a08db5c: retabsppc 0xfffffe000a08db2c
+ 0xfffffe000a1b4f6c: retabsppc 0xfffffe000a1b4f3c
```
##### `0xfffffe000a08db70` → `0xfffffe000a1b4f80` (15 → 15 instrs)
```diff
  0xfffffe000a08dba0: ldp x20, x19, [sp], #0x20
- 0xfffffe000a08dba4: autibsppc 0xfffffe000a08db74
+ 0xfffffe000a1b4fb4: autibsppc 0xfffffe000a1b4f84
```
##### `0xfffffe000a08dbd4` → `0xfffffe000a1b4fe4` (19 → 19 instrs — refs: 'IODARTMapperNub')
```diff
  0xfffffe000a08dc18: ldp x29, x30, [sp], #0x10
- 0xfffffe000a08dc1c: retabsppc 0xfffffe000a08dbd8
+ 0xfffffe000a1b502c: retabsppc 0xfffffe000a1b4fe8
```
##### `0xfffffe000a08dc20` → `0xfffffe000a1b5030` (27 → 27 instrs)
```diff
  0xfffffe000a08dc84: ldp x20, x19, [sp], #0x20
- 0xfffffe000a08dc88: retabsppc 0xfffffe000a08dc24
+ 0xfffffe000a1b5098: retabsppc 0xfffffe000a1b5034
```
</details>
