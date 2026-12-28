# DART High-Level Diff: 27.2 (24B119) → 27.3 beta (24C5037i)

## Kext Overview

| Kext | Status | Functions (Old → New) | Changed / Added / Removed | Strings (+/-) |
| :--- | :--- | :---: | :---: | :---: |
| `com.apple.driver.AudioSharedDARTMapperProxy` | `changed` | `158 → 158` | `59 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.IODARTFamily` | `changed` | `398 → 398` | `214 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.AppleGen3DART` | `added` | — | — | — |
| `com.apple.driver.AppleT8110DART` | `removed` | — | — | — |

## `com.apple.driver.AudioSharedDARTMapperProxy` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe0007db2b10` → `0xfffffe0007deda80`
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
| `0xfffffe000aa125c0` | `0xfffffe000ab336e0` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000aa12614` | `0xfffffe000ab33734` | `15 → 15` | `1` | — |
| `0xfffffe000aa12650` | `0xfffffe000ab33770` | `15 → 15` | `1` | — |
| `0xfffffe000aa1268c` | `0xfffffe000ab337ac` | `38 → 38` | `1` | — |
| `0xfffffe000aa12724` | `0xfffffe000ab33844` | `38 → 38` | `1` | — |
| `0xfffffe000aa127bc` | `0xfffffe000ab338dc` | `15 → 15` | `1` | — |
| `0xfffffe000aa12820` | `0xfffffe000ab33940` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000aa1286c` | `0xfffffe000ab3398c` | `28 → 28` | `1` | — |
| `0xfffffe000aa128f0` | `0xfffffe000ab33a10` | `24 → 24` | `1` | — |
| `0xfffffe000aa12950` | `0xfffffe000ab33a70` | `24 → 24` | `1` | — |
| `0xfffffe000aa129b0` | `0xfffffe000ab33ad0` | `156 → 156` | `1` | — |
| `0xfffffe000aa12c20` | `0xfffffe000ab33d40` | `56 → 56` | `1` | — |
| `0xfffffe000aa12d00` | `0xfffffe000ab33e20` | `106 → 106` | `1` | — |
| `0xfffffe000aa12ea8` | `0xfffffe000ab33fc8` | `21 → 21` | `1` | — |
| `0xfffffe000aa12f20` | `0xfffffe000ab34040` | `21 → 21` | `1` | — |
| `0xfffffe000aa12f74` | `0xfffffe000ab34094` | `18 → 18` | `1` | — |
| `0xfffffe000aa12fbc` | `0xfffffe000ab340dc` | `15 → 15` | `1` | — |
| `0xfffffe000aa13000` | `0xfffffe000ab34120` | `21 → 21` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000aa13064` | `0xfffffe000ab34184` | `7 → 7` | `1` | `/Library/Caches/com.apple.xbs/86B9E49E-EFB2-46FD-94DF-72AE05725D…`, `/Library/Caches/com.apple.xbs/E09B40F7-0D75-4ECD-B640-2994ACE89F…` |
| `0xfffffe000aa130b0` | `0xfffffe000ab341d0` | `51 → 51` | `1` | — |
| `0xfffffe000aa1317c` | `0xfffffe000ab3429c` | `65 → 65` | `1` | — |
| `0xfffffe000aa1366c` | `0xfffffe000ab3478c` | `230 → 230` | `1` | — |
| `0xfffffe000aa13d78` | `0xfffffe000ab34e98` | `210 → 210` | `1` | — |
| `0xfffffe000aa140c0` | `0xfffffe000ab351e0` | `210 → 210` | `1` | — |
| `0xfffffe000aa14408` | `0xfffffe000ab35528` | `22 → 22` | `1` | — |
| `0xfffffe000aa14460` | `0xfffffe000ab35580` | `29 → 29` | `1` | — |
| `0xfffffe000aa144f0` | `0xfffffe000ab35610` | `11 → 11` | `1` | — |
| `0xfffffe000aa1451c` | `0xfffffe000ab3563c` | `47 → 47` | `1` | — |
| `0xfffffe000aa145d8` | `0xfffffe000ab356f8` | `407 → 407` | `1` | — |
| `0xfffffe000aa14c34` | `0xfffffe000ab35d54` | `174 → 174` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa14eec` | `0xfffffe000ab3600c` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa1517c` | `0xfffffe000ab3629c` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa15418` | `0xfffffe000ab36538` | `139 → 139` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa15644` | `0xfffffe000ab36764` | `152 → 152` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000aa159b0` | `0xfffffe000ab36ad0` | `151 → 151` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa15c0c` | `0xfffffe000ab36d2c` | `170 → 170` | `1` | — |
| `0xfffffe000aa15ec0` | `0xfffffe000ab36fe0` | `95 → 95` | `1` | — |
| `0xfffffe000aa1603c` | `0xfffffe000ab3715c` | `115 → 115` | `1` | — |
| `0xfffffe000aa16214` | `0xfffffe000ab37334` | `93 → 93` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa16388` | `0xfffffe000ab374a8` | `102 → 102` | `1` | — |
| `0xfffffe000aa16520` | `0xfffffe000ab37640` | `57 → 57` | `1` | — |
| `0xfffffe000aa16604` | `0xfffffe000ab37724` | `285 → 285` | `1` | — |
| `0xfffffe000aa16a78` | `0xfffffe000ab37b98` | `145 → 145` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa16cbc` | `0xfffffe000ab37ddc` | `90 → 90` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000aa16e30` | `0xfffffe000ab37f50` | `142 → 142` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa17068` | `0xfffffe000ab38188` | `89 → 89` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000aa171d8` | `0xfffffe000ab382f8` | `64 → 64` | `1` | — |
| `0xfffffe000aa172d8` | `0xfffffe000ab383f8` | `89 → 89` | `1` | — |
| `0xfffffe000aa1743c` | `0xfffffe000ab3855c` | `102 → 102` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa175d4` | `0xfffffe000ab386f4` | `101 → 101` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000aa17768` | `0xfffffe000ab38888` | `81 → 81` | `1` | — |
| `0xfffffe000aa17998` | `0xfffffe000ab38ab8` | `26 → 26` | `1` | `started` |
| `0xfffffe000aa17a00` | `0xfffffe000ab38b20` | `24 → 24` | `1` | `ret = ret == 0 ` |
| `0xfffffe000aa17a60` | `0xfffffe000ab38b80` | `25 → 25` | `1` | `ret = ret == 0 ` |
| `0xfffffe000aa17ac4` | `0xfffffe000ab38be4` | `26 → 26` | `1` | `!((mExclaveCommsEndpoint) == nullptr)` |
| `0xfffffe000aa17b2c` | `0xfffffe000ab38c4c` | `26 → 26` | `1` | `!((mWorkLoop) == nullptr)` |
| `0xfffffe000aa17b94` | `0xfffffe000ab38cb4` | `26 → 26` | `1` | `!((provider) == nullptr)` |
| `0xfffffe000aa17bfc` | `0xfffffe000ab38d1c` | `26 → 26` | `1` | `ret = ret == 0 ` |
| `0xfffffe000aa17c64` | `0xfffffe000ab38d84` | `26 → 26` | `1` | `ret = ret == 0 ` |

<details>
<summary><i>View normalized instruction diffs (top 40 of 59)</i></summary>

##### `0xfffffe000aa125c0` → `0xfffffe000ab336e0` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000aa12604: ldp x29, x30, [sp], #0x10
- 0xfffffe000aa12608: retabsppc 0xfffffe000aa125c4
+ 0xfffffe000ab33728: retabsppc 0xfffffe000ab336e4
```
##### `0xfffffe000aa12614` → `0xfffffe000ab33734` (15 → 15 instrs)
```diff
  0xfffffe000aa12648: ldp x29, x30, [sp], #0x10
- 0xfffffe000aa1264c: retabsppc 0xfffffe000aa12618
+ 0xfffffe000ab3376c: retabsppc 0xfffffe000ab33738
```
##### `0xfffffe000aa12650` → `0xfffffe000ab33770` (15 → 15 instrs)
```diff
  0xfffffe000aa12684: ldp x29, x30, [sp], #0x10
- 0xfffffe000aa12688: retabsppc 0xfffffe000aa12654
+ 0xfffffe000ab337a8: retabsppc 0xfffffe000ab33774
```
##### `0xfffffe000aa1268c` → `0xfffffe000ab337ac` (38 → 38 instrs)
```diff
  0xfffffe000aa12718: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa1271c: autibsppc 0xfffffe000aa12690
+ 0xfffffe000ab3383c: autibsppc 0xfffffe000ab337b0
```
##### `0xfffffe000aa12724` → `0xfffffe000ab33844` (38 → 38 instrs)
```diff
  0xfffffe000aa127b0: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa127b4: autibsppc 0xfffffe000aa12728
+ 0xfffffe000ab338d4: autibsppc 0xfffffe000ab33848
```
##### `0xfffffe000aa127bc` → `0xfffffe000ab338dc` (15 → 15 instrs)
```diff
  0xfffffe000aa127ec: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa127f0: autibsppc 0xfffffe000aa127c0
+ 0xfffffe000ab33910: autibsppc 0xfffffe000ab338e0
```
##### `0xfffffe000aa12820` → `0xfffffe000ab33940` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000aa12864: ldp x29, x30, [sp], #0x10
- 0xfffffe000aa12868: retabsppc 0xfffffe000aa12824
+ 0xfffffe000ab33988: retabsppc 0xfffffe000ab33944
```
##### `0xfffffe000aa1286c` → `0xfffffe000ab3398c` (28 → 28 instrs)
```diff
  0xfffffe000aa128d4: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa128d8: retabsppc 0xfffffe000aa12870
+ 0xfffffe000ab339f8: retabsppc 0xfffffe000ab33990
```
##### `0xfffffe000aa128f0` → `0xfffffe000ab33a10` (24 → 24 instrs)
```diff
  0xfffffe000aa12948: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa1294c: retabsppc 0xfffffe000aa128f4
+ 0xfffffe000ab33a6c: retabsppc 0xfffffe000ab33a14
```
##### `0xfffffe000aa12950` → `0xfffffe000ab33a70` (24 → 24 instrs)
```diff
  0xfffffe000aa129a8: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa129ac: retabsppc 0xfffffe000aa12954
+ 0xfffffe000ab33acc: retabsppc 0xfffffe000ab33a74
```
##### `0xfffffe000aa129b0` → `0xfffffe000ab33ad0` (156 → 156 instrs)
```diff
  0xfffffe000aa12c18: add sp, sp, #0x40
- 0xfffffe000aa12c1c: retabsppc 0xfffffe000aa129b4
+ 0xfffffe000ab33d3c: retabsppc 0xfffffe000ab33ad4
```
##### `0xfffffe000aa12c20` → `0xfffffe000ab33d40` (56 → 56 instrs)
```diff
  0xfffffe000aa12cf8: add sp, sp, #0xa0
- 0xfffffe000aa12cfc: retabsppc 0xfffffe000aa12c24
+ 0xfffffe000ab33e1c: retabsppc 0xfffffe000ab33d44
```
##### `0xfffffe000aa12d00` → `0xfffffe000ab33e20` (106 → 106 instrs)
```diff
  0xfffffe000aa12e78: add sp, sp, #0x70
- 0xfffffe000aa12e7c: retabsppc 0xfffffe000aa12d04
+ 0xfffffe000ab33f9c: retabsppc 0xfffffe000ab33e24
```
##### `0xfffffe000aa12ea8` → `0xfffffe000ab33fc8` (21 → 21 instrs)
```diff
  0xfffffe000aa12ef4: add sp, sp, #0x30
- 0xfffffe000aa12ef8: retabsppc 0xfffffe000aa12eac
+ 0xfffffe000ab34018: retabsppc 0xfffffe000ab33fcc
```
##### `0xfffffe000aa12f20` → `0xfffffe000ab34040` (21 → 21 instrs)
```diff
  0xfffffe000aa12f6c: add sp, sp, #0x30
- 0xfffffe000aa12f70: retabsppc 0xfffffe000aa12f24
+ 0xfffffe000ab34090: retabsppc 0xfffffe000ab34044
```
##### `0xfffffe000aa12f74` → `0xfffffe000ab34094` (18 → 18 instrs)
```diff
  0xfffffe000aa12fb0: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa12fb4: autibsppc 0xfffffe000aa12f78
+ 0xfffffe000ab340d4: autibsppc 0xfffffe000ab34098
```
##### `0xfffffe000aa12fbc` → `0xfffffe000ab340dc` (15 → 15 instrs)
```diff
  0xfffffe000aa12fec: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa12ff0: autibsppc 0xfffffe000aa12fc0
+ 0xfffffe000ab34110: autibsppc 0xfffffe000ab340e0
```
##### `0xfffffe000aa13000` → `0xfffffe000ab34120` (21 → 21 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000aa1304c: ldp x29, x30, [sp], #0x10
- 0xfffffe000aa13050: retabsppc 0xfffffe000aa13004
+ 0xfffffe000ab34170: retabsppc 0xfffffe000ab34124
```
##### `0xfffffe000aa13064` → `0xfffffe000ab34184` (7 → 7 instrs — refs: '/Library/Caches/com.apple.xbs/86B9E49E-EFB2-46FD-94DF-72AE05', '/Library/Caches/com.apple.xbs/E09B40F7-0D75-4ECD-B640-2994AC')
```diff
  0xfffffe000aa13068: adrp x8, 0xfffffe0007db3000
- 0xfffffe000aa1306c: add x8, x8, #0x20a
+ 0xfffffe000ab3418c: add x8, x8, #0x17a
```
##### `0xfffffe000aa130b0` → `0xfffffe000ab341d0` (51 → 51 instrs)
```diff
  0xfffffe000aa13170: add sp, sp, #0xf0
- 0xfffffe000aa13174: retabsppc 0xfffffe000aa130b4
+ 0xfffffe000ab34294: retabsppc 0xfffffe000ab341d4
```
##### `0xfffffe000aa1317c` → `0xfffffe000ab3429c` (65 → 65 instrs)
```diff
  0xfffffe000aa13274: add sp, sp, #0x110
- 0xfffffe000aa13278: retabsppc 0xfffffe000aa13180
+ 0xfffffe000ab34398: retabsppc 0xfffffe000ab342a0
```
##### `0xfffffe000aa1366c` → `0xfffffe000ab3478c` (230 → 230 instrs)
```diff
  0xfffffe000aa139f4: add sp, sp, #0x150
- 0xfffffe000aa139f8: retabsppc 0xfffffe000aa13670
+ 0xfffffe000ab34b18: retabsppc 0xfffffe000ab34790
```
##### `0xfffffe000aa13d78` → `0xfffffe000ab34e98` (210 → 210 instrs)
```diff
  0xfffffe000aa140b0: add sp, sp, #0x130
- 0xfffffe000aa140b4: retabsppc 0xfffffe000aa13d7c
+ 0xfffffe000ab351d4: retabsppc 0xfffffe000ab34e9c
```
##### `0xfffffe000aa140c0` → `0xfffffe000ab351e0` (210 → 210 instrs)
```diff
  0xfffffe000aa143f8: add sp, sp, #0x130
- 0xfffffe000aa143fc: retabsppc 0xfffffe000aa140c4
+ 0xfffffe000ab3551c: retabsppc 0xfffffe000ab351e4
```
##### `0xfffffe000aa14408` → `0xfffffe000ab35528` (22 → 22 instrs)
```diff
  0xfffffe000aa14458: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa1445c: retabsppc 0xfffffe000aa1440c
+ 0xfffffe000ab3557c: retabsppc 0xfffffe000ab3552c
```
##### `0xfffffe000aa14460` → `0xfffffe000ab35580` (29 → 29 instrs)
```diff
  0xfffffe000aa144cc: ldp x22, x21, [sp], #0x30
- 0xfffffe000aa144d0: retabsppc 0xfffffe000aa14464
+ 0xfffffe000ab355f0: retabsppc 0xfffffe000ab35584
```
##### `0xfffffe000aa144f0` → `0xfffffe000ab35610` (11 → 11 instrs)
```diff
  0xfffffe000aa14514: add sp, sp, #0x20
- 0xfffffe000aa14518: retabsppc 0xfffffe000aa144f4
+ 0xfffffe000ab35638: retabsppc 0xfffffe000ab35614
```
##### `0xfffffe000aa1451c` → `0xfffffe000ab3563c` (47 → 47 instrs)
```diff
  0xfffffe000aa145d0: add sp, sp, #0x60
- 0xfffffe000aa145d4: retabsppc 0xfffffe000aa14520
+ 0xfffffe000ab356f4: retabsppc 0xfffffe000ab35640
```
##### `0xfffffe000aa145d8` → `0xfffffe000ab356f8` (407 → 407 instrs)
```diff
  0xfffffe000aa14c00: add sp, sp, #0xf0
- 0xfffffe000aa14c04: retabsppc 0xfffffe000aa145dc
+ 0xfffffe000ab35d24: retabsppc 0xfffffe000ab356fc
```
##### `0xfffffe000aa14c34` → `0xfffffe000ab35d54` (174 → 174 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aa14ec0: add sp, sp, #0x60
- 0xfffffe000aa14ec4: retabsppc 0xfffffe000aa14c38
+ 0xfffffe000ab35fe4: retabsppc 0xfffffe000ab35d58
```
##### `0xfffffe000aa14eec` → `0xfffffe000ab3600c` (164 → 164 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aa15150: add sp, sp, #0x60
- 0xfffffe000aa15154: retabsppc 0xfffffe000aa14ef0
+ 0xfffffe000ab36274: retabsppc 0xfffffe000ab36010
```
##### `0xfffffe000aa1517c` → `0xfffffe000ab3629c` (164 → 164 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aa153e0: add sp, sp, #0x60
- 0xfffffe000aa153e4: retabsppc 0xfffffe000aa15180
+ 0xfffffe000ab36504: retabsppc 0xfffffe000ab362a0
```
##### `0xfffffe000aa15418` → `0xfffffe000ab36538` (139 → 139 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aa155d8: add sp, sp, #0x120
- 0xfffffe000aa155dc: retabsppc 0xfffffe000aa1541c
+ 0xfffffe000ab366fc: retabsppc 0xfffffe000ab3653c
```
##### `0xfffffe000aa15644` → `0xfffffe000ab36764` (152 → 152 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffe000aa15860: add sp, sp, #0x130
- 0xfffffe000aa15864: retabsppc 0xfffffe000aa15648
+ 0xfffffe000ab36984: retabsppc 0xfffffe000ab36768
```
##### `0xfffffe000aa159b0` → `0xfffffe000ab36ad0` (151 → 151 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aa15bd0: add sp, sp, #0x120
- 0xfffffe000aa15bd4: retabsppc 0xfffffe000aa159b4
+ 0xfffffe000ab36cf4: retabsppc 0xfffffe000ab36ad4
```
##### `0xfffffe000aa15c0c` → `0xfffffe000ab36d2c` (170 → 170 instrs)
```diff
  0xfffffe000aa15e90: add sp, sp, #0x140
- 0xfffffe000aa15e94: retabsppc 0xfffffe000aa15c10
+ 0xfffffe000ab36fb4: retabsppc 0xfffffe000ab36d30
```
##### `0xfffffe000aa15ec0` → `0xfffffe000ab36fe0` (95 → 95 instrs)
```diff
  0xfffffe000aa16028: add sp, sp, #0xf0
- 0xfffffe000aa1602c: retabsppc 0xfffffe000aa15ec4
+ 0xfffffe000ab3714c: retabsppc 0xfffffe000ab36fe4
```
##### `0xfffffe000aa1603c` → `0xfffffe000ab3715c` (115 → 115 instrs)
```diff
  0xfffffe000aa161fc: add sp, sp, #0x160
- 0xfffffe000aa16200: retabsppc 0xfffffe000aa16040
+ 0xfffffe000ab37320: retabsppc 0xfffffe000ab37160
```
##### `0xfffffe000aa16214` → `0xfffffe000ab37334` (93 → 93 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aa1635c: add sp, sp, #0x120
- 0xfffffe000aa16360: retabsppc 0xfffffe000aa16218
+ 0xfffffe000ab37480: retabsppc 0xfffffe000ab37338
```
##### `0xfffffe000aa16388` → `0xfffffe000ab374a8` (102 → 102 instrs)
```diff
  0xfffffe000aa1650c: add sp, sp, #0x110
- 0xfffffe000aa16510: retabsppc 0xfffffe000aa1638c
+ 0xfffffe000ab37630: retabsppc 0xfffffe000ab374ac
```
</details>

## `com.apple.driver.IODARTFamily` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe00079d32b0` → `0xfffffe0007a0a150`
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
| `0xfffffe000a104770` | `0xfffffe000a222d00` | `280 → 280` | `7` | — |
| `0xfffffe000a10f484` | `0xfffffe000a22da14` | `375 → 375` | `4` | `callPlatformFunction`, `IODARTMapper`, `(%s) %s::%s: passed object %p is not IODARTVMAllocator\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a105610` | `0xfffffe000a223ba0` | `30 → 30` | `2` | — |
| `0xfffffe000a10a640` | `0xfffffe000a228bd0` | `95 → 95` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a10abf4` | `0xfffffe000a229184` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a10ac78` | `0xfffffe000a229208` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a10b184` | `0xfffffe000a229714` | `78 → 78` | `2` | `_iomdCacheReclaimStop`, `IODARTMapper`, `(%s) %s::%s: result=%d,_reclaimScheduled=%d\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a10d740` | `0xfffffe000a22bcd0` | `112 → 112` | `2` | `_iovmFree`, `IODARTMapper`, `(%s) %s::%s: free request at 0x%08x has different number of clie…`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a113c64` | `0xfffffe000a2321f4` | `388 → 388` | `2` | `retrieveVMLimits`, `externalMethod`, `IODARTMapperClient`, `(%s) %s::%s: GetAllocations: no structure or descriptor\n` |
| `0xfffffe000a1025f0` | `0xfffffe000a220b80` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a102644` | `0xfffffe000a220bd4` | `17 → 17` | `1` | `dead-mappings` |
| `0xfffffe000a1026a0` | `0xfffffe000a220c30` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a102724` | `0xfffffe000a220cb4` | `367 → 367` | `1` | `dart-options`, `smmu-options`, `manual-availability`, `relaxed-rw-protections`, +12 more |
| `0xfffffe000a102ce0` | `0xfffffe000a221270` | `31 → 31` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a102d5c` | `0xfffffe000a2212ec` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a102ec0` | `0xfffffe000a221450` | `45 → 45` | `1` | — |
| `0xfffffe000a102f74` | `0xfffffe000a221504` | `13 → 13` | `1` | — |
| `0xfffffe000a102fc4` | `0xfffffe000a221554` | `39 → 39` | `1` | — |
| `0xfffffe000a103060` | `0xfffffe000a2215f0` | `60 → 60` | `1` | — |
| `0xfffffe000a103150` | `0xfffffe000a2216e0` | `39 → 39` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a10321c` | `0xfffffe000a2217ac` | `209 → 209` | `1` | `pt-region-%d`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a103560` | `0xfffffe000a221af0` | `83 → 83` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a1036ac` | `0xfffffe000a221c3c` | `77 → 77` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a1037e0` | `0xfffffe000a221d70` | `109 → 109` | `1` | `%s(%d): L%u(%d) page table @ %p:\n`, `  %016llx`, `%s L%u(%d): %04X:`, `%s\n` |
| `0xfffffe000a103994` | `0xfffffe000a221f24` | `50 → 50` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a103a5c` | `0xfffffe000a221fec` | `648 → 648` | `1` | `real-time`, `l%u-tt-%u`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, +3 more |
| `0xfffffe000a1044c8` | `0xfffffe000a222a58` | `57 → 57` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a1045f8` | `0xfffffe000a222b88` | `43 → 43` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a1046c8` | `0xfffffe000a222c58` | `42 → 42` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a104bd0` | `0xfffffe000a223160` | `40 → 40` | `1` | — |
| `0xfffffe000a104c88` | `0xfffffe000a223218` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a104dec` | `0xfffffe000a22337c` | `171 → 171` | `1` | `_errorHandlerUnregister`, `IODART`, `(%s) %s::%s: client_function=%p,%p clientObject=%p,%p clientOpti…`, `/IODART.cpp`, +1 more |
| `0xfffffe000a1050d4` | `0xfffffe000a223664` | `13 → 13` | `1` | — |
| `0xfffffe000a105108` | `0xfffffe000a223698` | `19 → 19` | `1` | — |
| `0xfffffe000a1051dc` | `0xfffffe000a22376c` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a105230` | `0xfffffe000a2237c0` | `14 → 14` | `1` | — |
| `0xfffffe000a105268` | `0xfffffe000a2237f8` | `14 → 14` | `1` | — |
| `0xfffffe000a1052b0` | `0xfffffe000a223840` | `15 → 15` | `1` | — |
| `0xfffffe000a105314` | `0xfffffe000a2238a4` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a105360` | `0xfffffe000a2238f0` | `27 → 27` | `1` | — |
| `0xfffffe000a1053e0` | `0xfffffe000a223970` | `23 → 23` | `1` | — |
| `0xfffffe000a10543c` | `0xfffffe000a2239cc` | `23 → 23` | `1` | — |
| `0xfffffe000a105498` | `0xfffffe000a223a28` | `27 → 27` | `1` | — |
| `0xfffffe000a105504` | `0xfffffe000a223a94` | `45 → 45` | `1` | — |
| `0xfffffe000a1055b8` | `0xfffffe000a223b48` | `22 → 22` | `1` | — |
| `0xfffffe000a105758` | `0xfffffe000a223ce8` | `38 → 38` | `1` | `IODART`, `IODARTMapperNub` |
| `0xfffffe000a1057f0` | `0xfffffe000a223d80` | `12 → 12` | `1` | — |
| `0xfffffe000a10583c` | `0xfffffe000a223dcc` | `19 → 19` | `1` | `IODARTClient` |
| `0xfffffe000a105890` | `0xfffffe000a223e20` | `14 → 14` | `1` | — |
| `0xfffffe000a1058c8` | `0xfffffe000a223e58` | `14 → 14` | `1` | — |
| `0xfffffe000a105910` | `0xfffffe000a223ea0` | `15 → 15` | `1` | — |
| `0xfffffe000a105974` | `0xfffffe000a223f04` | `19 → 19` | `1` | `IODARTClient` |
| `0xfffffe000a1059c0` | `0xfffffe000a223f50` | `27 → 27` | `1` | — |
| `0xfffffe000a105a40` | `0xfffffe000a223fd0` | `23 → 23` | `1` | — |
| `0xfffffe000a105a9c` | `0xfffffe000a22402c` | `23 → 23` | `1` | — |
| `0xfffffe000a105b00` | `0xfffffe000a224090` | `33 → 33` | `1` | — |
| `0xfffffe000a105b84` | `0xfffffe000a224114` | `77 → 77` | `1` | `destroyMapper` |
| `0xfffffe000a105cb8` | `0xfffffe000a224248` | `32 → 32` | `1` | — |
| `0xfffffe000a105d38` | `0xfffffe000a2242c8` | `96 → 96` | `1` | `_mapClientBuffer`, `IODARTClient`, `(%s) %s::%s: descriptor map failed\n`, `/IODARTClient.cpp`, +1 more |
| `0xfffffe000a105eb8` | `0xfffffe000a224448` | `62 → 62` | `1` | — |
| … | … | … | … | _154 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 214)</i></summary>

##### `0xfffffe000a104770` → `0xfffffe000a222d00` (280 → 280 instrs)
```diff
  0xfffffe000a10481c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a104820: autibsppc 0xfffffe000a104774
+ 0xfffffe000a222db0: autibsppc 0xfffffe000a222d04
  0xfffffe000a104868: ldp x26, x25, [sp], #0x50
- 0xfffffe000a10486c: autibsppc 0xfffffe000a104774
+ 0xfffffe000a222dfc: autibsppc 0xfffffe000a222d04
  0xfffffe000a1048a0: ldp x26, x25, [sp], #0x50
- 0xfffffe000a1048a4: retabsppc 0xfffffe000a104774
+ 0xfffffe000a222e34: retabsppc 0xfffffe000a222d04
  0xfffffe000a10498c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a104990: autibsppc 0xfffffe000a104774
+ 0xfffffe000a222f20: autibsppc 0xfffffe000a222d04
  0xfffffe000a104a60: ldp x26, x25, [sp], #0x50
- 0xfffffe000a104a64: autibsppc 0xfffffe000a104774
+ 0xfffffe000a222ff4: autibsppc 0xfffffe000a222d04
  0xfffffe000a104b08: ldp x26, x25, [sp], #0x50
- 0xfffffe000a104b0c: autibsppc 0xfffffe000a104774
+ 0xfffffe000a22309c: autibsppc 0xfffffe000a222d04
  0xfffffe000a104bbc: ldp x26, x25, [sp], #0x50
- 0xfffffe000a104bc0: autibsppc 0xfffffe000a104774
+ 0xfffffe000a223150: autibsppc 0xfffffe000a222d04
```
##### `0xfffffe000a10f484` → `0xfffffe000a22da14` (375 → 375 instrs — refs: 'callPlatformFunction', 'IODARTMapper', '(%s) %s::%s: passed object %p is not IODARTVMAllocator\n')
```diff
  0xfffffe000a10f6e8: add sp, sp, #0x90
- 0xfffffe000a10f6ec: autibsppc 0xfffffe000a10f488
+ 0xfffffe000a22dc7c: autibsppc 0xfffffe000a22da18
  0xfffffe000a10f780: add sp, sp, #0x90
- 0xfffffe000a10f784: autibsppc 0xfffffe000a10f488
+ 0xfffffe000a22dd14: autibsppc 0xfffffe000a22da18
  0xfffffe000a10f88c: add sp, sp, #0x90
- 0xfffffe000a10f890: retabsppc 0xfffffe000a10f488
+ 0xfffffe000a22de20: retabsppc 0xfffffe000a22da18
  0xfffffe000a10f8d0: add sp, sp, #0x90
- 0xfffffe000a10f8d4: autibsppc 0xfffffe000a10f488
+ 0xfffffe000a22de64: autibsppc 0xfffffe000a22da18
```
##### `0xfffffe000a105610` → `0xfffffe000a223ba0` (30 → 30 instrs)
```diff
  0xfffffe000a105648: ldp x22, x21, [sp], #0x30
- 0xfffffe000a10564c: retabsppc 0xfffffe000a105614
+ 0xfffffe000a223bdc: retabsppc 0xfffffe000a223ba4
  0xfffffe000a105674: ldp x22, x21, [sp], #0x30
- 0xfffffe000a105678: autibsppc 0xfffffe000a105614
+ 0xfffffe000a223c08: autibsppc 0xfffffe000a223ba4
```
##### `0xfffffe000a10a640` → `0xfffffe000a228bd0` (95 → 95 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a10a68c: add sp, sp, #0x40
- 0xfffffe000a10a690: retabsppc 0xfffffe000a10a644
+ 0xfffffe000a228c20: retabsppc 0xfffffe000a228bd4
  0xfffffe000a10a758: add sp, sp, #0x40
- 0xfffffe000a10a75c: autibsppc 0xfffffe000a10a644
+ 0xfffffe000a228cec: autibsppc 0xfffffe000a228bd4
```
##### `0xfffffe000a10abf4` → `0xfffffe000a229184` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a10ac38: add sp, sp, #0x40
- 0xfffffe000a10ac3c: autibsppc 0xfffffe000a10abf8
+ 0xfffffe000a2291cc: autibsppc 0xfffffe000a229188
  0xfffffe000a10ac4c: add sp, sp, #0x40
- 0xfffffe000a10ac50: retabsppc 0xfffffe000a10abf8
+ 0xfffffe000a2291e0: retabsppc 0xfffffe000a229188
```
##### `0xfffffe000a10ac78` → `0xfffffe000a229208` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a10acbc: add sp, sp, #0x40
- 0xfffffe000a10acc0: autibsppc 0xfffffe000a10ac7c
+ 0xfffffe000a229250: autibsppc 0xfffffe000a22920c
  0xfffffe000a10acd0: add sp, sp, #0x40
- 0xfffffe000a10acd4: retabsppc 0xfffffe000a10ac7c
+ 0xfffffe000a229264: retabsppc 0xfffffe000a22920c
```
##### `0xfffffe000a10b184` → `0xfffffe000a229714` (78 → 78 instrs — refs: '_iomdCacheReclaimStop', 'IODARTMapper', '(%s) %s::%s: result=%d,_reclaimScheduled=%d\n')
```diff
  0xfffffe000a10b24c: add sp, sp, #0x50
- 0xfffffe000a10b250: retabsppc 0xfffffe000a10b188
+ 0xfffffe000a2297e0: retabsppc 0xfffffe000a229718
  0xfffffe000a10b28c: add sp, sp, #0x50
- 0xfffffe000a10b290: autibsppc 0xfffffe000a10b188
+ 0xfffffe000a229820: autibsppc 0xfffffe000a229718
```
##### `0xfffffe000a10d740` → `0xfffffe000a22bcd0` (112 → 112 instrs — refs: '_iovmFree', 'IODARTMapper', '(%s) %s::%s: free request at 0x%08x has different number of ')
```diff
  0xfffffe000a10d818: add sp, sp, #0xa0
- 0xfffffe000a10d81c: autibsppc 0xfffffe000a10d744
+ 0xfffffe000a22bdac: autibsppc 0xfffffe000a22bcd4
  0xfffffe000a10d8d4: add sp, sp, #0xa0
- 0xfffffe000a10d8d8: retabsppc 0xfffffe000a10d744
+ 0xfffffe000a22be68: retabsppc 0xfffffe000a22bcd4
```
##### `0xfffffe000a113c64` → `0xfffffe000a2321f4` (388 → 388 instrs — refs: 'retrieveVMLimits', 'externalMethod', 'IODARTMapperClient')
```diff
  0xfffffe000a114080: add sp, sp, #0xa0
- 0xfffffe000a114084: autibsppc 0xfffffe000a113c68
+ 0xfffffe000a232614: autibsppc 0xfffffe000a2321f8
  0xfffffe000a1140cc: add sp, sp, #0xa0
- 0xfffffe000a1140d0: retabsppc 0xfffffe000a113c68
+ 0xfffffe000a232660: retabsppc 0xfffffe000a2321f8
```
##### `0xfffffe000a1025f0` → `0xfffffe000a220b80` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a102634: ldp x29, x30, [sp], #0x10
- 0xfffffe000a102638: retabsppc 0xfffffe000a1025f4
+ 0xfffffe000a220bc8: retabsppc 0xfffffe000a220b84
```
##### `0xfffffe000a102644` → `0xfffffe000a220bd4` (17 → 17 instrs — refs: 'dead-mappings')
```diff
  0xfffffe000a102680: ldp x29, x30, [sp], #0x10
- 0xfffffe000a102684: retabsppc 0xfffffe000a102648
+ 0xfffffe000a220c14: retabsppc 0xfffffe000a220bd8
```
##### `0xfffffe000a1026a0` → `0xfffffe000a220c30` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a1026e4: ldp x29, x30, [sp], #0x10
- 0xfffffe000a1026e8: retabsppc 0xfffffe000a1026a4
+ 0xfffffe000a220c78: retabsppc 0xfffffe000a220c34
```
##### `0xfffffe000a102724` → `0xfffffe000a220cb4` (367 → 367 instrs — refs: 'dart-options', 'smmu-options', 'manual-availability')
```diff
  0xfffffe000a102c34: add sp, sp, #0x60
- 0xfffffe000a102c38: retabsppc 0xfffffe000a102728
+ 0xfffffe000a2211c8: retabsppc 0xfffffe000a220cb8
```
##### `0xfffffe000a102ce0` → `0xfffffe000a221270` (31 → 31 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a102d24: add sp, sp, #0x30
- 0xfffffe000a102d28: retabsppc 0xfffffe000a102ce4
+ 0xfffffe000a2212b8: retabsppc 0xfffffe000a221274
```
##### `0xfffffe000a102d5c` → `0xfffffe000a2212ec` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a102e88: add sp, sp, #0x50
- 0xfffffe000a102e8c: autibsppc 0xfffffe000a102d60
+ 0xfffffe000a22141c: autibsppc 0xfffffe000a2212f0
```
##### `0xfffffe000a102ec0` → `0xfffffe000a221450` (45 → 45 instrs)
```diff
  0xfffffe000a102f6c: ldp x22, x21, [sp], #0x30
- 0xfffffe000a102f70: retabsppc 0xfffffe000a102ec4
+ 0xfffffe000a221500: retabsppc 0xfffffe000a221454
```
##### `0xfffffe000a102f74` → `0xfffffe000a221504` (13 → 13 instrs)
```diff
  0xfffffe000a102fa0: ldp x20, x19, [sp], #0x20
- 0xfffffe000a102fa4: retabsppc 0xfffffe000a102f78
+ 0xfffffe000a221534: retabsppc 0xfffffe000a221508
```
##### `0xfffffe000a102fc4` → `0xfffffe000a221554` (39 → 39 instrs)
```diff
  0xfffffe000a103054: ldp x22, x21, [sp], #0x30
- 0xfffffe000a103058: autibsppc 0xfffffe000a102fc4
+ 0xfffffe000a2215e8: autibsppc 0xfffffe000a221554
```
##### `0xfffffe000a103060` → `0xfffffe000a2215f0` (60 → 60 instrs)
```diff
  0xfffffe000a103148: ldp x22, x21, [sp], #0x30
- 0xfffffe000a10314c: retabsppc 0xfffffe000a103064
+ 0xfffffe000a2216dc: retabsppc 0xfffffe000a2215f4
```
##### `0xfffffe000a103150` → `0xfffffe000a2216e0` (39 → 39 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a1031c0: add sp, sp, #0x40
- 0xfffffe000a1031c4: retabsppc 0xfffffe000a103154
+ 0xfffffe000a221754: retabsppc 0xfffffe000a2216e4
```
##### `0xfffffe000a10321c` → `0xfffffe000a2217ac` (209 → 209 instrs — refs: 'pt-region-%d', '/IODART.cpp', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a1034c4: add sp, sp, #0x110
- 0xfffffe000a1034c8: retabsppc 0xfffffe000a103220
+ 0xfffffe000a221a58: retabsppc 0xfffffe000a2217b0
```
##### `0xfffffe000a103560` → `0xfffffe000a221af0` (83 → 83 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a103674: add sp, sp, #0x30
- 0xfffffe000a103678: retabsppc 0xfffffe000a103564
+ 0xfffffe000a221c08: retabsppc 0xfffffe000a221af4
```
##### `0xfffffe000a1036ac` → `0xfffffe000a221c3c` (77 → 77 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a103784: add sp, sp, #0x70
- 0xfffffe000a103788: retabsppc 0xfffffe000a1036b0
+ 0xfffffe000a221d18: retabsppc 0xfffffe000a221c40
```
##### `0xfffffe000a1037e0` → `0xfffffe000a221d70` (109 → 109 instrs — refs: '%s(%d): L%u(%d) page table @ %p:\n', '  %016llx', '%s L%u(%d): %04X:')
```diff
  0xfffffe000a1038a8: add sp, sp, #0x1a0
- 0xfffffe000a1038ac: retabsppc 0xfffffe000a1037e4
+ 0xfffffe000a221e3c: retabsppc 0xfffffe000a221d74
```
##### `0xfffffe000a103994` → `0xfffffe000a221f24` (50 → 50 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a103a0c: add sp, sp, #0x30
- 0xfffffe000a103a10: retabsppc 0xfffffe000a103998
+ 0xfffffe000a221fa0: retabsppc 0xfffffe000a221f28
```
##### `0xfffffe000a103a5c` → `0xfffffe000a221fec` (648 → 648 instrs — refs: 'real-time', 'l%u-tt-%u', '/IODART.cpp')
```diff
  0xfffffe000a1043b0: add sp, sp, #0x130
- 0xfffffe000a1043b4: retabsppc 0xfffffe000a103a60
+ 0xfffffe000a222944: retabsppc 0xfffffe000a221ff0
```
##### `0xfffffe000a1044c8` → `0xfffffe000a222a58` (57 → 57 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a10455c: add sp, sp, #0x30
- 0xfffffe000a104560: retabsppc 0xfffffe000a1044cc
+ 0xfffffe000a222af0: retabsppc 0xfffffe000a222a5c
```
##### `0xfffffe000a1045f8` → `0xfffffe000a222b88` (43 → 43 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a104678: add sp, sp, #0x40
- 0xfffffe000a10467c: retabsppc 0xfffffe000a1045fc
+ 0xfffffe000a222c0c: retabsppc 0xfffffe000a222b8c
```
##### `0xfffffe000a1046c8` → `0xfffffe000a222c58` (42 → 42 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a104738: add sp, sp, #0x40
- 0xfffffe000a10473c: autibsppc 0xfffffe000a1046cc
+ 0xfffffe000a222ccc: autibsppc 0xfffffe000a222c5c
```
##### `0xfffffe000a104bd0` → `0xfffffe000a223160` (40 → 40 instrs)
```diff
  0xfffffe000a104c68: ldp x24, x23, [sp], #0x40
- 0xfffffe000a104c6c: retabsppc 0xfffffe000a104bd4
+ 0xfffffe000a2231fc: retabsppc 0xfffffe000a223164
```
##### `0xfffffe000a104c88` → `0xfffffe000a223218` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a104dc0: add sp, sp, #0x70
- 0xfffffe000a104dc4: retabsppc 0xfffffe000a104c8c
+ 0xfffffe000a223354: retabsppc 0xfffffe000a22321c
```
##### `0xfffffe000a104dec` → `0xfffffe000a22337c` (171 → 171 instrs — refs: '_errorHandlerUnregister', 'IODART', '(%s) %s::%s: client_function=%p,%p clientObject=%p,%p client')
```diff
  0xfffffe000a10505c: add sp, sp, #0xd0
- 0xfffffe000a105060: retabsppc 0xfffffe000a104df0
+ 0xfffffe000a2235f0: retabsppc 0xfffffe000a223380
```
##### `0xfffffe000a1050d4` → `0xfffffe000a223664` (13 → 13 instrs)
```diff
  0xfffffe000a105100: add sp, sp, #0x20
- 0xfffffe000a105104: retabsppc 0xfffffe000a1050d8
+ 0xfffffe000a223694: retabsppc 0xfffffe000a223668
```
##### `0xfffffe000a105108` → `0xfffffe000a223698` (19 → 19 instrs)
```diff
  0xfffffe000a10514c: ldp x20, x19, [sp], #0x20
- 0xfffffe000a105150: retabsppc 0xfffffe000a10510c
+ 0xfffffe000a2236e0: retabsppc 0xfffffe000a22369c
```
##### `0xfffffe000a1051dc` → `0xfffffe000a22376c` (19 → 19 instrs — refs: 'IODARTMapperNub')
```diff
  0xfffffe000a105220: ldp x29, x30, [sp], #0x10
- 0xfffffe000a105224: retabsppc 0xfffffe000a1051e0
+ 0xfffffe000a2237b4: retabsppc 0xfffffe000a223770
```
##### `0xfffffe000a105230` → `0xfffffe000a2237c0` (14 → 14 instrs)
```diff
  0xfffffe000a105260: ldp x29, x30, [sp], #0x10
- 0xfffffe000a105264: retabsppc 0xfffffe000a105234
+ 0xfffffe000a2237f4: retabsppc 0xfffffe000a2237c4
```
##### `0xfffffe000a105268` → `0xfffffe000a2237f8` (14 → 14 instrs)
```diff
  0xfffffe000a105298: ldp x29, x30, [sp], #0x10
- 0xfffffe000a10529c: retabsppc 0xfffffe000a10526c
+ 0xfffffe000a22382c: retabsppc 0xfffffe000a2237fc
```
##### `0xfffffe000a1052b0` → `0xfffffe000a223840` (15 → 15 instrs)
```diff
  0xfffffe000a1052e0: ldp x20, x19, [sp], #0x20
- 0xfffffe000a1052e4: autibsppc 0xfffffe000a1052b4
+ 0xfffffe000a223874: autibsppc 0xfffffe000a223844
```
##### `0xfffffe000a105314` → `0xfffffe000a2238a4` (19 → 19 instrs — refs: 'IODARTMapperNub')
```diff
  0xfffffe000a105358: ldp x29, x30, [sp], #0x10
- 0xfffffe000a10535c: retabsppc 0xfffffe000a105318
+ 0xfffffe000a2238ec: retabsppc 0xfffffe000a2238a8
```
##### `0xfffffe000a105360` → `0xfffffe000a2238f0` (27 → 27 instrs)
```diff
  0xfffffe000a1053c4: ldp x20, x19, [sp], #0x20
- 0xfffffe000a1053c8: retabsppc 0xfffffe000a105364
+ 0xfffffe000a223958: retabsppc 0xfffffe000a2238f4
```
</details>
