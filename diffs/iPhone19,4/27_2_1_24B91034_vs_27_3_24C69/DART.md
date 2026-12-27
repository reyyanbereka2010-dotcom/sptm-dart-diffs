# DART High-Level Diff: 27.2.1 (24B91034) → 27.3 (24C69)

## Kext Overview

| Kext | Status | Functions (Old → New) | Changed / Added / Removed | Strings (+/-) |
| :--- | :--- | :---: | :---: | :---: |
| `com.apple.driver.AudioSharedDARTMapperProxy` | `changed` | `158 → 157` | `87 / +0 / -1` | `+0 / -0` |
| `com.apple.driver.IODARTFamily` | `changed` | `398 → 398` | `214 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.AppleGen3DART` | `added` | — | — | — |
| `com.apple.driver.AppleT8110DART` | `removed` | — | — | — |

## `com.apple.driver.AudioSharedDARTMapperProxy` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe0007da8440` → `0xfffffe0007db6ab0`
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
| `0xfffffe000a99f1e4` | `0xfffffe000a9c84bc` | `285 → 279` | `107` | — |
| `0xfffffe000a99c5e4` | `0xfffffe000a9c5924` | `208 → 202` | `106` | — |
| `0xfffffe000a99f89c` | `0xfffffe000a9c8b38` | `90 → 151` | `61` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a99fc48` | `0xfffffe000a9c8fb4` | `89 → 150` | `61` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a99f658` | `0xfffffe000a9c8918` | `145 → 136` | `30` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a99fa10` | `0xfffffe000a9c8da0` | `142 → 133` | `30` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a99d1b8` | `0xfffffe000a9c64e0` | `407 → 401` | `27` | — |
| `0xfffffe000a99e590` | `0xfffffe000a9c78a0` | `151 → 144` | `16` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a99e7ec` | `0xfffffe000a9c7ae0` | `170 → 163` | `13` | — |
| `0xfffffe000a99cfe8` | `0xfffffe000a9c6310` | `22 → 22` | `5` | — |
| `0xfffffe000a99d040` | `0xfffffe000a9c6368` | `29 → 29` | `5` | — |
| `0xfffffe000a99d0fc` | `0xfffffe000a9c6424` | `47 → 47` | `5` | — |
| `0xfffffe000a99dff8` | `0xfffffe000a9c7308` | `139 → 139` | `5` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9a001c` | `0xfffffe000a9c947c` | `102 → 102` | `5` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a99e224` | `0xfffffe000a9c7534` | `152 → 152` | `2` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a99edf4` | `0xfffffe000a9c80cc` | `93 → 93` | `2` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9a01b4` | `0xfffffe000a9c9614` | `101 → 101` | `2` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a99b1a0` | `0xfffffe000a9c44e0` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a99b1f4` | `0xfffffe000a9c4534` | `15 → 15` | `1` | — |
| `0xfffffe000a99b230` | `0xfffffe000a9c4570` | `15 → 15` | `1` | — |
| `0xfffffe000a99b26c` | `0xfffffe000a9c45ac` | `38 → 38` | `1` | — |
| `0xfffffe000a99b304` | `0xfffffe000a9c4644` | `38 → 38` | `1` | — |
| `0xfffffe000a99b39c` | `0xfffffe000a9c46dc` | `15 → 15` | `1` | — |
| `0xfffffe000a99b400` | `0xfffffe000a9c4740` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a99b44c` | `0xfffffe000a9c478c` | `28 → 28` | `1` | — |
| `0xfffffe000a99b4d0` | `0xfffffe000a9c4810` | `24 → 24` | `1` | — |
| `0xfffffe000a99b530` | `0xfffffe000a9c4870` | `24 → 24` | `1` | — |
| `0xfffffe000a99b590` | `0xfffffe000a9c48d0` | `156 → 156` | `1` | — |
| `0xfffffe000a99b800` | `0xfffffe000a9c4b40` | `56 → 56` | `1` | — |
| `0xfffffe000a99b8e0` | `0xfffffe000a9c4c20` | `106 → 106` | `1` | — |
| `0xfffffe000a99ba88` | `0xfffffe000a9c4dc8` | `21 → 21` | `1` | — |
| `0xfffffe000a99bb00` | `0xfffffe000a9c4e40` | `21 → 21` | `1` | — |
| `0xfffffe000a99bb54` | `0xfffffe000a9c4e94` | `18 → 18` | `1` | — |
| `0xfffffe000a99bb9c` | `0xfffffe000a9c4edc` | `15 → 15` | `1` | — |
| `0xfffffe000a99bbe0` | `0xfffffe000a9c4f20` | `21 → 21` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a99bc44` | `0xfffffe000a9c4f84` | `7 → 7` | `1` | `/Library/Caches/com.apple.xbs/FC30A6DA-7908-478A-BB11-968B807056…`, `/Library/Caches/com.apple.xbs/569F7C41-9BF4-4F05-9823-3362627985…` |
| `0xfffffe000a99bc90` | `0xfffffe000a9c4fd0` | `51 → 51` | `1` | — |
| `0xfffffe000a99bd5c` | `0xfffffe000a9c509c` | `65 → 65` | `1` | — |
| `0xfffffe000a99c24c` | `0xfffffe000a9c558c` | `230 → 230` | `1` | — |
| `0xfffffe000a99c924` | `0xfffffe000a9c5c4c` | `13 → 13` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a99c958` | `0xfffffe000a9c5c80` | `210 → 210` | `1` | — |
| `0xfffffe000a99cca0` | `0xfffffe000a9c5fc8` | `210 → 210` | `1` | — |
| `0xfffffe000a99d0d0` | `0xfffffe000a9c63f8` | `11 → 11` | `1` | — |
| `0xfffffe000a99d814` | `0xfffffe000a9c6b24` | `174 → 174` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a99dacc` | `0xfffffe000a9c6ddc` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a99dd5c` | `0xfffffe000a9c706c` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a99eaa0` | `0xfffffe000a9c7d78` | `95 → 95` | `1` | — |
| `0xfffffe000a99ec1c` | `0xfffffe000a9c7ef4` | `115 → 115` | `1` | — |
| `0xfffffe000a99ef68` | `0xfffffe000a9c8240` | `102 → 102` | `1` | — |
| `0xfffffe000a99f100` | `0xfffffe000a9c83d8` | `57 → 57` | `1` | — |
| `0xfffffe000a99fdb8` | `0xfffffe000a9c9218` | `64 → 64` | `1` | — |
| `0xfffffe000a99feb8` | `0xfffffe000a9c9318` | `89 → 89` | `1` | — |
| `0xfffffe000a9a0578` | `0xfffffe000a9c9894` | `26 → 26` | `1` | `started` |
| `0xfffffe000a9a05e0` | `0xfffffe000a9c98fc` | `24 → 24` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a9a0640` | `0xfffffe000a9c995c` | `25 → 25` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a9a06a4` | `0xfffffe000a9c99c0` | `26 → 26` | `1` | `!((mExclaveCommsEndpoint) == nullptr)` |
| `0xfffffe000a9a070c` | `0xfffffe000a9c9a28` | `26 → 26` | `1` | `!((mWorkLoop) == nullptr)` |
| `0xfffffe000a9a0774` | `0xfffffe000a9c9a90` | `26 → 26` | `1` | `!((provider) == nullptr)` |
| `0xfffffe000a9a07dc` | `0xfffffe000a9c9af8` | `26 → 26` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a9a0844` | `0xfffffe000a9c9b60` | `26 → 26` | `1` | `ret = ret == 0 ` |
| … | … | … | … | _27 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 87)</i></summary>

##### `0xfffffe000a99f1e4` → `0xfffffe000a9c84bc` (285 → 279 instrs)
```diff
  0xfffffe000a99f258: mov x20, x0
- 0xfffffe000a99f25c: cbnz w0, 0xfffffe000a99f61c
+ 0xfffffe000a9c8534: cbnz w0, 0xfffffe000a9c88dc
  0xfffffe000a99f290: ldr w8, [sp]
- 0xfffffe000a99f294: mov w9, #0x7472
+ 0xfffffe000a9c856c: mov w9, #0x6168
  0xfffffe000a99f29c: cmp w8, w9
- 0xfffffe000a99f2a0: b.gt 0xfffffe000a99f300
- 0xfffffe000a99f2a4: mov w9, #0x6b43
+ 0xfffffe000a9c8578: b.le 0xfffffe000a9c85e0
+ 0xfffffe000a9c857c: mov w9, #0x736f
+ 0xfffffe000a9c8580: movk w9, #0x7364, lsl #16
+ 0xfffffe000a9c8584: cmp w8, w9
+ 0xfffffe000a9c8588: b.le 0xfffffe000a9c868c
+ 0xfffffe000a9c858c: mov w9, #0x6460
+ 0xfffffe000a9c8590: movk w9, #0x736e, lsl #16
+ 0xfffffe000a9c8594: cmp w8, w9
+ 0xfffffe000a9c8598: b.le 0xfffffe000a9c874c
+ 0xfffffe000a9c859c: mov w9, #0x7663
+ 0xfffffe000a9c85a0: movk w9, #0x7370, lsl #16
+ 0xfffffe000a9c85a4: cmp w8, w9
+ 0xfffffe000a9c85a8: b.gt 0xfffffe000a9c886c
+ 0xfffffe000a9c85ac: mov w9, #0x94bc
+ 0xfffffe000a9c85b0: movk w9, #0x8c8f, lsl #16
+ 0xfffffe000a9c85b4: add w9, w8, w9
+ 0xfffffe000a9c85b8: cmp w9, #0xe
+ 0xfffffe000a9c85bc: b.hi 0xfffffe000a9c85d4
+ 0xfffffe000a9c85c0: mov w10, #0x1
+ 0xfffffe000a9c85c4: lsl w9, w10, w9
+ 0xfffffe000a9c85c8: mov w10, #0x4801
+ 0xfffffe000a9c85cc: tst w9, w10
+ 0xfffffe000a9c85d0: b.ne 0xfffffe000a9c888c
+ 0xfffffe000a9c85d4: mov w9, #0x6461
+ 0xfffffe000a9c85d8: movk w9, #0x736e, lsl #16
+ 0xfffffe000a9c85dc: b 0xfffffe000a9c8884
+ 0xfffffe000a9c85e0: mov w9, #0x636a
  0xfffffe000a99f2ac: cmp w8, w9
- 0xfffffe000a99f2b0: b.gt 0xfffffe000a99f35c
+ 0xfffffe000a9c85ec: b.gt 0xfffffe000a9c8644
  0xfffffe000a99f2bc: cmp w8, w9
- 0xfffffe000a99f2c0: b.le 0xfffffe000a99f3f4
- 0xfffffe000a99f2c4: mov w9, #0x7467
- 0xfffffe000a99f2c8: movk w9, #0x6578, lsl #16
- 0xfffffe000a99f2cc: cmp w8, w9
- 0xfffffe000a99f2d0: b.gt 0xfffffe000a99f4e0
- 0xfffffe000a99f2d4: mov w9, #0x7078
- 0xfffffe000a99f2d8: movk w9, #0x6164, lsl #16
- 0xfffffe000a99f2dc: cmp w8, w9
- 0xfffffe000a99f2e0: b.eq 0xfffffe000a99f5cc
- 0xfffffe000a99f2e4: mov w9, #0x744f
- 0xfffffe000a99f2e8: movk w9, #0x616c, lsl #16
- 0xfffffe000a99f2ec: cmp w8, w9
- 0xfffffe000a99f2f0: b.eq 0xfffffe000a99f5cc
- 0xfffffe000a99f2f4: mov w9, #0x6820
- 0xfffffe000a99f2f8: movk w9, #0x6170, lsl #16
- 0xfffffe000a99f2fc: b 0xfffffe000a99f5c4
- 0xfffffe000a99f300: mov w9, #0x7268
- 0xfffffe000a99f304: movk w9, #0x7369, lsl #16
- 0xfffffe000a99f308: cmp w8, w9
- 0xfffffe000a99f30c: b.gt 0xfffffe000a99f3a8
- 0xfffffe000a99f310: mov w9, #0x7262
- 0xfffffe000a99f314: movk w9, #0x7065, lsl #16
- 0xfffffe000a99f318: cmp w8, w9
- 0xfffffe000a99f31c: b.le 0xfffffe000a99f438
- 0xfffffe000a99f320: mov w9, #0x736f
- 0xfffffe000a99f324: movk w9, #0x7364, lsl #16
- 0xfffffe000a99f328: cmp w8, w9
- 0xfffffe000a99f32c: b.gt 0xfffffe000a99f50c
- 0xfffffe000a99f330: mov w9, #0x7263
- 0xfffffe000a99f334: movk w9, #0x7065, lsl #16
- 0xfffffe000a99f338: cmp w8, w9
- 0xfffffe000a99f33c: b.eq 0xfffffe000a99f5cc
- 0xfffffe000a99f340: mov w9, #0x6376
- 0xfffffe000a99f344: movk w9, #0x7265, lsl #16
- 0xfffffe000a99f348: cmp w8, w9
- 0xfffffe000a99f34c: b.eq 0xfffffe000a99f5cc
- 0xfffffe000a99f350: mov w9, #0x6641
- 0xfffffe000a99f354: movk w9, #0x7265, lsl #16
- 0xfffffe000a99f358: b 0xfffffe000a99f5c4
- 0xfffffe000a99f35c: mov w9, #0x7472
- 0xfffffe000a99f360: movk w9, #0x6870, lsl #16
- 0xfffffe000a99f364: cmp w8, w9
- 0xfffffe000a99f368: b.le 0xfffffe000a99f474
- 0xfffffe000a99f36c: mov w9, #0x6143
- 0xfffffe000a99f370: movk w9, #0x6c70, lsl #16
- 0xfffffe000a99f374: cmp w8, w9
- 0xfffffe000a99f378: b.gt 0xfffffe000a99f538
- 0xfffffe000a99f37c: mov w9, #0x7473
- 0xfffffe000a99f380: movk w9, #0x6870, lsl #16
- 0xfffffe000a99f384: cmp w8, w9
- 0xfffffe000a99f388: b.eq 0xfffffe000a99f5cc
- 0xfffffe000a99f38c: mov w9, #0x6920
- 0xfffffe000a99f390: movk w9, #0x6c61, lsl #16
- 0xfffffe000a99f394: cmp w8, w9
- 0xfffffe000a99f398: b.eq 0xfffffe000a99f5cc
- 0xfffffe000a99f39c: mov w9, #0x6f70
- 0xfffffe000a99f3a0: movk w9, #0x6c6f, lsl #16
- 0xfffffe000a99f3a4: b 0xfffffe000a99f5c4
- 0xfffffe000a99f3a8: mov w9, #0x7663
- 0xfffffe000a99f3ac: movk w9, #0x7370, lsl #16
- 0xfffffe000a99f3b0: cmp w8, w9
- 0xfffffe000a99f3b4: b.gt 0xfffffe000a99f4b0
- 0xfffffe000a99f3b8: mov w9, #0x6b43
- 0xfffffe000a99f3bc: movk w9, #0x7370, lsl #16
- 0xfffffe000a99f3c0: cmp w8, w9
- 0xfffffe000a99f3c4: b.gt 0xfffffe000a99f564
- 0xfffffe000a99f3c8: mov w9, #0x7269
- 0xfffffe000a99f3cc: movk w9, #0x7369, lsl #16
- 0xfffffe000a99f3d0: cmp w8, w9
- 0xfffffe000a99f3d4: b.eq 0xfffffe000a99f5cc
- 0xfffffe000a99f3d8: mov w9, #0x6c62
- 0xfffffe000a99f3dc: movk w9, #0x736c, lsl #16
- 0xfffffe000a99f3e0: cmp w8, w9
- 0xfffffe000a99f3e4: b.eq 0xfffffe000a99f5cc
- 0xfffffe000a99f3e8: mov w9, #0x6461
- 0xfffffe000a99f3ec: movk w9, #0x736e, lsl #16
- 0xfffffe000a99f3f0: b 0xfffffe000a99f5c4
+ 0xfffffe000a9c85fc: b.gt 0xfffffe000a9c86d8
  ... (107 changed ops total, truncated)
```
##### `0xfffffe000a99c5e4` → `0xfffffe000a9c5924` (208 → 202 instrs)
```diff
  0xfffffe000a99c5e4: bti c
- 0xfffffe000a99c5e8: mov w8, #0x7472
+ 0xfffffe000a9c5928: mov w8, #0x6168
  0xfffffe000a99c5f0: cmp w1, w8
- 0xfffffe000a99c5f4: b.gt 0xfffffe000a99c654
- 0xfffffe000a99c5f8: mov w8, #0x6b43
+ 0xfffffe000a9c5934: b.le 0xfffffe000a9c599c
+ 0xfffffe000a9c5938: mov w8, #0x736f
+ 0xfffffe000a9c593c: movk w8, #0x7364, lsl #16
+ 0xfffffe000a9c5940: cmp w1, w8
+ 0xfffffe000a9c5944: b.le 0xfffffe000a9c5a48
+ 0xfffffe000a9c5948: mov w8, #0x6460
+ 0xfffffe000a9c594c: movk w8, #0x736e, lsl #16
+ 0xfffffe000a9c5950: cmp w1, w8
+ 0xfffffe000a9c5954: b.le 0xfffffe000a9c5b08
+ 0xfffffe000a9c5958: mov w8, #0x7663
+ 0xfffffe000a9c595c: movk w8, #0x7370, lsl #16
+ 0xfffffe000a9c5960: cmp w1, w8
+ 0xfffffe000a9c5964: b.gt 0xfffffe000a9c5c28
+ 0xfffffe000a9c5968: mov w8, #0x94bc
+ 0xfffffe000a9c596c: movk w8, #0x8c8f, lsl #16
+ 0xfffffe000a9c5970: add w8, w1, w8
+ 0xfffffe000a9c5974: cmp w8, #0xe
+ 0xfffffe000a9c5978: b.hi 0xfffffe000a9c5990
+ 0xfffffe000a9c597c: mov w9, #0x1
+ 0xfffffe000a9c5980: lsl w8, w9, w8
+ 0xfffffe000a9c5984: mov w9, #0x4801
+ 0xfffffe000a9c5988: tst w8, w9
+ 0xfffffe000a9c598c: b.ne 0xfffffe000a9c5c48
+ 0xfffffe000a9c5990: mov w8, #0x6461
+ 0xfffffe000a9c5994: movk w8, #0x736e, lsl #16
+ 0xfffffe000a9c5998: b 0xfffffe000a9c5c40
+ 0xfffffe000a9c599c: mov w8, #0x636a
  0xfffffe000a99c600: cmp w1, w8
- 0xfffffe000a99c604: b.gt 0xfffffe000a99c6b0
+ 0xfffffe000a9c59a8: b.gt 0xfffffe000a9c5a00
  0xfffffe000a99c610: cmp w1, w8
- 0xfffffe000a99c614: b.le 0xfffffe000a99c748
- 0xfffffe000a99c618: mov w8, #0x7467
- 0xfffffe000a99c61c: movk w8, #0x6578, lsl #16
- 0xfffffe000a99c620: cmp w1, w8
- 0xfffffe000a99c624: b.gt 0xfffffe000a99c834
- 0xfffffe000a99c628: mov w8, #0x7078
- 0xfffffe000a99c62c: movk w8, #0x6164, lsl #16
- 0xfffffe000a99c630: cmp w1, w8
- 0xfffffe000a99c634: b.eq 0xfffffe000a99c920
- 0xfffffe000a99c638: mov w8, #0x744f
- 0xfffffe000a99c63c: movk w8, #0x616c, lsl #16
- 0xfffffe000a99c640: cmp w1, w8
- 0xfffffe000a99c644: b.eq 0xfffffe000a99c920
- 0xfffffe000a99c648: mov w8, #0x6820
- 0xfffffe000a99c64c: movk w8, #0x6170, lsl #16
- 0xfffffe000a99c650: b 0xfffffe000a99c918
- 0xfffffe000a99c654: mov w8, #0x7268
- 0xfffffe000a99c658: movk w8, #0x7369, lsl #16
- 0xfffffe000a99c65c: cmp w1, w8
- 0xfffffe000a99c660: b.gt 0xfffffe000a99c6fc
- 0xfffffe000a99c664: mov w8, #0x7262
- 0xfffffe000a99c668: movk w8, #0x7065, lsl #16
- 0xfffffe000a99c66c: cmp w1, w8
- 0xfffffe000a99c670: b.le 0xfffffe000a99c78c
- 0xfffffe000a99c674: mov w8, #0x736f
- 0xfffffe000a99c678: movk w8, #0x7364, lsl #16
- 0xfffffe000a99c67c: cmp w1, w8
- 0xfffffe000a99c680: b.gt 0xfffffe000a99c860
- 0xfffffe000a99c684: mov w8, #0x7263
- 0xfffffe000a99c688: movk w8, #0x7065, lsl #16
- 0xfffffe000a99c68c: cmp w1, w8
- 0xfffffe000a99c690: b.eq 0xfffffe000a99c920
- 0xfffffe000a99c694: mov w8, #0x6376
- 0xfffffe000a99c698: movk w8, #0x7265, lsl #16
- 0xfffffe000a99c69c: cmp w1, w8
- 0xfffffe000a99c6a0: b.eq 0xfffffe000a99c920
- 0xfffffe000a99c6a4: mov w8, #0x6641
- 0xfffffe000a99c6a8: movk w8, #0x7265, lsl #16
- 0xfffffe000a99c6ac: b 0xfffffe000a99c918
- 0xfffffe000a99c6b0: mov w8, #0x7472
- 0xfffffe000a99c6b4: movk w8, #0x6870, lsl #16
- 0xfffffe000a99c6b8: cmp w1, w8
- 0xfffffe000a99c6bc: b.le 0xfffffe000a99c7c8
- 0xfffffe000a99c6c0: mov w8, #0x6143
- 0xfffffe000a99c6c4: movk w8, #0x6c70, lsl #16
- 0xfffffe000a99c6c8: cmp w1, w8
- 0xfffffe000a99c6cc: b.gt 0xfffffe000a99c88c
- 0xfffffe000a99c6d0: mov w8, #0x7473
- 0xfffffe000a99c6d4: movk w8, #0x6870, lsl #16
- 0xfffffe000a99c6d8: cmp w1, w8
- 0xfffffe000a99c6dc: b.eq 0xfffffe000a99c920
- 0xfffffe000a99c6e0: mov w8, #0x6920
- 0xfffffe000a99c6e4: movk w8, #0x6c61, lsl #16
- 0xfffffe000a99c6e8: cmp w1, w8
- 0xfffffe000a99c6ec: b.eq 0xfffffe000a99c920
- 0xfffffe000a99c6f0: mov w8, #0x6f70
- 0xfffffe000a99c6f4: movk w8, #0x6c6f, lsl #16
- 0xfffffe000a99c6f8: b 0xfffffe000a99c918
- 0xfffffe000a99c6fc: mov w8, #0x7663
- 0xfffffe000a99c700: movk w8, #0x7370, lsl #16
- 0xfffffe000a99c704: cmp w1, w8
- 0xfffffe000a99c708: b.gt 0xfffffe000a99c804
- 0xfffffe000a99c70c: mov w8, #0x6b43
- 0xfffffe000a99c710: movk w8, #0x7370, lsl #16
- 0xfffffe000a99c714: cmp w1, w8
- 0xfffffe000a99c718: b.gt 0xfffffe000a99c8b8
- 0xfffffe000a99c71c: mov w8, #0x7269
- 0xfffffe000a99c720: movk w8, #0x7369, lsl #16
- 0xfffffe000a99c724: cmp w1, w8
- 0xfffffe000a99c728: b.eq 0xfffffe000a99c920
- 0xfffffe000a99c72c: mov w8, #0x6c62
- 0xfffffe000a99c730: movk w8, #0x736c, lsl #16
- 0xfffffe000a99c734: cmp w1, w8
- 0xfffffe000a99c738: b.eq 0xfffffe000a99c920
- 0xfffffe000a99c73c: mov w8, #0x6461
- 0xfffffe000a99c740: movk w8, #0x736e, lsl #16
- 0xfffffe000a99c744: b 0xfffffe000a99c918
+ 0xfffffe000a9c59b8: b.gt 0xfffffe000a9c5a94
  ... (106 changed ops total, truncated)
```
##### `0xfffffe000a99f89c` → `0xfffffe000a9c8b38` (90 → 151 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffe000a99f910: mov x20, x0
- 0xfffffe000a99f914: cbnz w0, 0xfffffe000a99f9b0
+ 0xfffffe000a9c8bb0: cbnz w0, 0xfffffe000a9c8d38
  0xfffffe000a99f95c: bl 0xfffffe000a9a0f6c
+ 0xfffffe000a9c8bfc: str wzr, [sp, #0x20]
  0xfffffe000a99f960: add x0, sp, #0x60
- 0xfffffe000a99f964: add x1, x21, #0x14
+ 0xfffffe000a9c8c04: add x1, sp, #0x20
  0xfffffe000a99f968: bl 0xfffffe000a9a0348
+ 0xfffffe000a9c8c0c: ldr w8, [sp, #0x20]
+ 0xfffffe000a9c8c10: mov w9, #0x4c52
+ 0xfffffe000a9c8c14: movk w9, #0x6164, lsl #16
+ 0xfffffe000a9c8c18: cmp w8, w9
+ 0xfffffe000a9c8c1c: b.gt 0xfffffe000a9c8c60
+ 0xfffffe000a9c8c20: mov w9, #0x424d
+ 0xfffffe000a9c8c24: movk w9, #0x6164, lsl #16
+ 0xfffffe000a9c8c28: cmp w8, w9
+ 0xfffffe000a9c8c2c: b.gt 0xfffffe000a9c8ca4
+ 0xfffffe000a9c8c30: mov w9, #0x9cac
+ 0xfffffe000a9c8c34: movk w9, #0x9e9c, lsl #16
+ 0xfffffe000a9c8c38: add w9, w8, w9
+ 0xfffffe000a9c8c3c: cmp w9, #0x2
+ 0xfffffe000a9c8c40: b.lo 0xfffffe000a9c8cf0
+ 0xfffffe000a9c8c44: mov w9, #0x8fac
+ 0xfffffe000a9c8c48: movk w9, #0x9e9c, lsl #16
+ 0xfffffe000a9c8c4c: add w9, w8, w9
+ 0xfffffe000a9c8c50: cmp w9, #0x2
+ 0xfffffe000a9c8c54: b.lo 0xfffffe000a9c8cf0
+ 0xfffffe000a9c8c58: cbz w8, 0xfffffe000a9c8cf0
+ 0xfffffe000a9c8c5c: b 0xfffffe000a9c8d8c
+ 0xfffffe000a9c8c60: mov w9, #0x7053
+ 0xfffffe000a9c8c64: movk w9, #0x616f, lsl #16
+ 0xfffffe000a9c8c68: cmp w8, w9
+ 0xfffffe000a9c8c6c: b.le 0xfffffe000a9c8ccc
+ 0xfffffe000a9c8c70: mov w9, #0x8fac
+ 0xfffffe000a9c8c74: movk w9, #0x9e90, lsl #16
+ 0xfffffe000a9c8c78: add w9, w8, w9
+ 0xfffffe000a9c8c7c: cmp w9, #0x2
+ 0xfffffe000a9c8c80: b.lo 0xfffffe000a9c8cf0
+ 0xfffffe000a9c8c84: mov w9, #0x8bac
+ 0xfffffe000a9c8c88: movk w9, #0x96bd, lsl #16
+ 0xfffffe000a9c8c8c: add w9, w8, w9
+ 0xfffffe000a9c8c90: cmp w9, #0x2
+ 0xfffffe000a9c8c94: b.lo 0xfffffe000a9c8cf0
+ 0xfffffe000a9c8c98: mov w9, #0x5641
+ 0xfffffe000a9c8c9c: movk w9, #0x6c63, lsl #16
+ 0xfffffe000a9c8ca0: b 0xfffffe000a9c8ce8
+ 0xfffffe000a9c8ca4: mov w9, #0x424e
+ 0xfffffe000a9c8ca8: movk w9, #0x6164, lsl #16
+ 0xfffffe000a9c8cac: cmp w8, w9
+ 0xfffffe000a9c8cb0: b.eq 0xfffffe000a9c8cf0
+ 0xfffffe000a9c8cb4: mov w9, #0x4253
+ 0xfffffe000a9c8cb8: movk w9, #0x6164, lsl #16
+ 0xfffffe000a9c8cbc: cmp w8, w9
+ 0xfffffe000a9c8cc0: b.eq 0xfffffe000a9c8cf0
+ 0xfffffe000a9c8cc4: mov w9, #0x4c4e
+ 0xfffffe000a9c8cc8: b 0xfffffe000a9c8ce4
+ 0xfffffe000a9c8ccc: mov w9, #0xcdac
+ 0xfffffe000a9c8cd0: movk w9, #0x9e90, lsl #16
+ 0xfffffe000a9c8cd4: add w9, w8, w9
+ 0xfffffe000a9c8cd8: cmp w9, #0x2
+ 0xfffffe000a9c8cdc: b.lo 0xfffffe000a9c8cf0
+ 0xfffffe000a9c8ce0: mov w9, #0x4c53
+ 0xfffffe000a9c8ce4: movk w9, #0x6164, lsl #16
+ 0xfffffe000a9c8ce8: cmp w8, w9
+ 0xfffffe000a9c8cec: b.ne 0xfffffe000a9c8d8c
+ 0xfffffe000a9c8cf0: str w8, [sp, #0x54]
  ... (61 changed ops total, truncated)
```
##### `0xfffffe000a99fc48` → `0xfffffe000a9c8fb4` (89 → 150 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffe000a99fcbc: mov x20, x0
- 0xfffffe000a99fcc0: cbnz w0, 0xfffffe000a99fd58
+ 0xfffffe000a9c902c: cbnz w0, 0xfffffe000a9c91b0
  0xfffffe000a99fcfc: bl 0xfffffe000a9a0f6c
+ 0xfffffe000a9c906c: str wzr, [sp, #0x20]
  0xfffffe000a99fd00: add x0, sp, #0x50
- 0xfffffe000a99fd04: add x1, x21, #0xc
+ 0xfffffe000a9c9074: add x1, sp, #0x20
  0xfffffe000a99fd08: bl 0xfffffe000a9a0348
+ 0xfffffe000a9c907c: ldr w8, [sp, #0x20]
+ 0xfffffe000a9c9080: mov w9, #0x4c52
+ 0xfffffe000a9c9084: movk w9, #0x6164, lsl #16
+ 0xfffffe000a9c9088: cmp w8, w9
+ 0xfffffe000a9c908c: b.gt 0xfffffe000a9c90d0
+ 0xfffffe000a9c9090: mov w9, #0x424d
+ 0xfffffe000a9c9094: movk w9, #0x6164, lsl #16
+ 0xfffffe000a9c9098: cmp w8, w9
+ 0xfffffe000a9c909c: b.gt 0xfffffe000a9c9114
+ 0xfffffe000a9c90a0: mov w9, #0x9cac
+ 0xfffffe000a9c90a4: movk w9, #0x9e9c, lsl #16
+ 0xfffffe000a9c90a8: add w9, w8, w9
+ 0xfffffe000a9c90ac: cmp w9, #0x2
+ 0xfffffe000a9c90b0: b.lo 0xfffffe000a9c9160
+ 0xfffffe000a9c90b4: mov w9, #0x8fac
+ 0xfffffe000a9c90b8: movk w9, #0x9e9c, lsl #16
+ 0xfffffe000a9c90bc: add w9, w8, w9
+ 0xfffffe000a9c90c0: cmp w9, #0x2
+ 0xfffffe000a9c90c4: b.lo 0xfffffe000a9c9160
+ 0xfffffe000a9c90c8: cbz w8, 0xfffffe000a9c9160
+ 0xfffffe000a9c90cc: b 0xfffffe000a9c9204
+ 0xfffffe000a9c90d0: mov w9, #0x7053
+ 0xfffffe000a9c90d4: movk w9, #0x616f, lsl #16
+ 0xfffffe000a9c90d8: cmp w8, w9
+ 0xfffffe000a9c90dc: b.le 0xfffffe000a9c913c
+ 0xfffffe000a9c90e0: mov w9, #0x8fac
+ 0xfffffe000a9c90e4: movk w9, #0x9e90, lsl #16
+ 0xfffffe000a9c90e8: add w9, w8, w9
+ 0xfffffe000a9c90ec: cmp w9, #0x2
+ 0xfffffe000a9c90f0: b.lo 0xfffffe000a9c9160
+ 0xfffffe000a9c90f4: mov w9, #0x8bac
+ 0xfffffe000a9c90f8: movk w9, #0x96bd, lsl #16
+ 0xfffffe000a9c90fc: add w9, w8, w9
+ 0xfffffe000a9c9100: cmp w9, #0x2
+ 0xfffffe000a9c9104: b.lo 0xfffffe000a9c9160
+ 0xfffffe000a9c9108: mov w9, #0x5641
+ 0xfffffe000a9c910c: movk w9, #0x6c63, lsl #16
+ 0xfffffe000a9c9110: b 0xfffffe000a9c9158
+ 0xfffffe000a9c9114: mov w9, #0x424e
+ 0xfffffe000a9c9118: movk w9, #0x6164, lsl #16
+ 0xfffffe000a9c911c: cmp w8, w9
+ 0xfffffe000a9c9120: b.eq 0xfffffe000a9c9160
+ 0xfffffe000a9c9124: mov w9, #0x4253
+ 0xfffffe000a9c9128: movk w9, #0x6164, lsl #16
+ 0xfffffe000a9c912c: cmp w8, w9
+ 0xfffffe000a9c9130: b.eq 0xfffffe000a9c9160
+ 0xfffffe000a9c9134: mov w9, #0x4c4e
+ 0xfffffe000a9c9138: b 0xfffffe000a9c9154
+ 0xfffffe000a9c913c: mov w9, #0xcdac
+ 0xfffffe000a9c9140: movk w9, #0x9e90, lsl #16
+ 0xfffffe000a9c9144: add w9, w8, w9
+ 0xfffffe000a9c9148: cmp w9, #0x2
+ 0xfffffe000a9c914c: b.lo 0xfffffe000a9c9160
+ 0xfffffe000a9c9150: mov w9, #0x4c53
+ 0xfffffe000a9c9154: movk w9, #0x6164, lsl #16
+ 0xfffffe000a9c9158: cmp w8, w9
+ 0xfffffe000a9c915c: b.ne 0xfffffe000a9c9204
+ 0xfffffe000a9c9160: str w8, [sp, #0x44]
  ... (61 changed ops total, truncated)
```
##### `0xfffffe000a99f658` → `0xfffffe000a9c8918` (145 → 136 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a99f6c4: mov x20, x0
- 0xfffffe000a99f6c8: cbnz w0, 0xfffffe000a99f828
+ 0xfffffe000a9c8988: cbnz w0, 0xfffffe000a9c8ac4
  0xfffffe000a99f708: cmp w1, w8
- 0xfffffe000a99f70c: b.gt 0xfffffe000a99f74c
- 0xfffffe000a99f710: mov w8, #0x7053
- 0xfffffe000a99f714: movk w8, #0x6163, lsl #16
- 0xfffffe000a99f718: cmp w1, w8
- 0xfffffe000a99f71c: b.le 0xfffffe000a99f790
- 0xfffffe000a99f720: mov w8, #0x4252
+ 0xfffffe000a9c89cc: b.gt 0xfffffe000a9c8a10
+ 0xfffffe000a9c89d0: mov w8, #0x424d
  0xfffffe000a99f728: cmp w1, w8
- 0xfffffe000a99f72c: b.gt 0xfffffe000a99f7e4
+ 0xfffffe000a9c89dc: b.gt 0xfffffe000a9c8a54
+ 0xfffffe000a9c89e0: mov w8, #0x9cac
+ 0xfffffe000a9c89e4: movk w8, #0x9e9c, lsl #16
+ 0xfffffe000a9c89e8: add w8, w1, w8
+ 0xfffffe000a9c89ec: cmp w8, #0x2
+ 0xfffffe000a9c89f0: b.lo 0xfffffe000a9c8aa0
  0xfffffe000a99f73c: cmp w8, #0x2
- 0xfffffe000a99f740: b.lo 0xfffffe000a99f804
- 0xfffffe000a99f744: mov w8, #0x424e
- 0xfffffe000a99f748: b 0xfffffe000a99f7f8
+ 0xfffffe000a9c8a04: b.lo 0xfffffe000a9c8aa0
+ 0xfffffe000a9c8a08: cbz w1, 0xfffffe000a9c8aa0
+ 0xfffffe000a9c8a0c: b 0xfffffe000a9c8b18
  0xfffffe000a99f754: cmp w1, w8
- 0xfffffe000a99f758: b.le 0xfffffe000a99f7b4
+ 0xfffffe000a9c8a1c: b.le 0xfffffe000a9c8a7c
  0xfffffe000a99f768: cmp w8, #0x2
- 0xfffffe000a99f76c: b.lo 0xfffffe000a99f804
+ 0xfffffe000a9c8a30: b.lo 0xfffffe000a9c8aa0
  0xfffffe000a99f77c: cmp w8, #0x2
- 0xfffffe000a99f780: b.lo 0xfffffe000a99f804
+ 0xfffffe000a9c8a44: b.lo 0xfffffe000a9c8aa0
  0xfffffe000a99f788: movk w8, #0x6c63, lsl #16
- 0xfffffe000a99f78c: b 0xfffffe000a99f7fc
- 0xfffffe000a99f790: mov w8, #0x9cac
- 0xfffffe000a99f794: movk w8, #0x9e9c, lsl #16
- 0xfffffe000a99f798: add w8, w1, w8
- 0xfffffe000a99f79c: cmp w8, #0x2
- 0xfffffe000a99f7a0: b.lo 0xfffffe000a99f804
- 0xfffffe000a99f7a4: cbz w1, 0xfffffe000a99f804
- 0xfffffe000a99f7a8: mov w8, #0x5565
- 0xfffffe000a99f7ac: movk w8, #0x6163, lsl #16
- 0xfffffe000a99f7b0: b 0xfffffe000a99f7fc
+ 0xfffffe000a9c8a50: b 0xfffffe000a9c8a98
+ 0xfffffe000a9c8a54: mov w8, #0x424e
+ 0xfffffe000a9c8a58: movk w8, #0x6164, lsl #16
+ 0xfffffe000a9c8a5c: cmp w1, w8
+ 0xfffffe000a9c8a60: b.eq 0xfffffe000a9c8aa0
+ 0xfffffe000a9c8a64: mov w8, #0x4253
+ 0xfffffe000a9c8a68: movk w8, #0x6164, lsl #16
+ 0xfffffe000a9c8a6c: cmp w1, w8
+ 0xfffffe000a9c8a70: b.eq 0xfffffe000a9c8aa0
+ 0xfffffe000a9c8a74: mov w8, #0x4c4e
+ 0xfffffe000a9c8a78: b 0xfffffe000a9c8a94
  ... (30 changed ops total, truncated)
```
##### `0xfffffe000a99fa10` → `0xfffffe000a9c8da0` (142 → 133 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a99fa7c: mov x20, x0
- 0xfffffe000a99fa80: cbnz w0, 0xfffffe000a99fbd4
+ 0xfffffe000a9c8e10: cbnz w0, 0xfffffe000a9c8f40
  0xfffffe000a99fab4: cmp w1, w8
- 0xfffffe000a99fab8: b.gt 0xfffffe000a99faf8
- 0xfffffe000a99fabc: mov w8, #0x7053
- 0xfffffe000a99fac0: movk w8, #0x6163, lsl #16
- 0xfffffe000a99fac4: cmp w1, w8
- 0xfffffe000a99fac8: b.le 0xfffffe000a99fb3c
- 0xfffffe000a99facc: mov w8, #0x4252
+ 0xfffffe000a9c8e48: b.gt 0xfffffe000a9c8e8c
+ 0xfffffe000a9c8e4c: mov w8, #0x424d
  0xfffffe000a99fad4: cmp w1, w8
- 0xfffffe000a99fad8: b.gt 0xfffffe000a99fb90
+ 0xfffffe000a9c8e58: b.gt 0xfffffe000a9c8ed0
+ 0xfffffe000a9c8e5c: mov w8, #0x9cac
+ 0xfffffe000a9c8e60: movk w8, #0x9e9c, lsl #16
+ 0xfffffe000a9c8e64: add w8, w1, w8
+ 0xfffffe000a9c8e68: cmp w8, #0x2
+ 0xfffffe000a9c8e6c: b.lo 0xfffffe000a9c8f1c
  0xfffffe000a99fae8: cmp w8, #0x2
- 0xfffffe000a99faec: b.lo 0xfffffe000a99fbb0
- 0xfffffe000a99faf0: mov w8, #0x424e
- 0xfffffe000a99faf4: b 0xfffffe000a99fba4
+ 0xfffffe000a9c8e80: b.lo 0xfffffe000a9c8f1c
+ 0xfffffe000a9c8e84: cbz w1, 0xfffffe000a9c8f1c
+ 0xfffffe000a9c8e88: b 0xfffffe000a9c8f94
  0xfffffe000a99fb00: cmp w1, w8
- 0xfffffe000a99fb04: b.le 0xfffffe000a99fb60
+ 0xfffffe000a9c8e98: b.le 0xfffffe000a9c8ef8
  0xfffffe000a99fb14: cmp w8, #0x2
- 0xfffffe000a99fb18: b.lo 0xfffffe000a99fbb0
+ 0xfffffe000a9c8eac: b.lo 0xfffffe000a9c8f1c
  0xfffffe000a99fb28: cmp w8, #0x2
- 0xfffffe000a99fb2c: b.lo 0xfffffe000a99fbb0
+ 0xfffffe000a9c8ec0: b.lo 0xfffffe000a9c8f1c
  0xfffffe000a99fb34: movk w8, #0x6c63, lsl #16
- 0xfffffe000a99fb38: b 0xfffffe000a99fba8
- 0xfffffe000a99fb3c: mov w8, #0x9cac
- 0xfffffe000a99fb40: movk w8, #0x9e9c, lsl #16
- 0xfffffe000a99fb44: add w8, w1, w8
- 0xfffffe000a99fb48: cmp w8, #0x2
- 0xfffffe000a99fb4c: b.lo 0xfffffe000a99fbb0
- 0xfffffe000a99fb50: cbz w1, 0xfffffe000a99fbb0
- 0xfffffe000a99fb54: mov w8, #0x5565
- 0xfffffe000a99fb58: movk w8, #0x6163, lsl #16
- 0xfffffe000a99fb5c: b 0xfffffe000a99fba8
+ 0xfffffe000a9c8ecc: b 0xfffffe000a9c8f14
+ 0xfffffe000a9c8ed0: mov w8, #0x424e
+ 0xfffffe000a9c8ed4: movk w8, #0x6164, lsl #16
+ 0xfffffe000a9c8ed8: cmp w1, w8
+ 0xfffffe000a9c8edc: b.eq 0xfffffe000a9c8f1c
+ 0xfffffe000a9c8ee0: mov w8, #0x4253
+ 0xfffffe000a9c8ee4: movk w8, #0x6164, lsl #16
+ 0xfffffe000a9c8ee8: cmp w1, w8
+ 0xfffffe000a9c8eec: b.eq 0xfffffe000a9c8f1c
+ 0xfffffe000a9c8ef0: mov w8, #0x4c4e
+ 0xfffffe000a9c8ef4: b 0xfffffe000a9c8f10
  ... (30 changed ops total, truncated)
```
##### `0xfffffe000a99d1b8` → `0xfffffe000a9c64e0` (407 → 401 instrs)
```diff
  0xfffffe000a99d204: cmp x8, x9
- 0xfffffe000a99d208: b.eq 0xfffffe000a99d38c
+ 0xfffffe000a9c6530: b.eq 0xfffffe000a9c66bc
  0xfffffe000a99d21c: cmp x8, x9
- 0xfffffe000a99d220: b.eq 0xfffffe000a99d2d8
+ 0xfffffe000a9c6548: b.eq 0xfffffe000a9c6608
  0xfffffe000a99d234: cmp x8, x9
- 0xfffffe000a99d238: b.ne 0xfffffe000a99d7e8
+ 0xfffffe000a9c6560: b.ne 0xfffffe000a9c6af8
  0xfffffe000a99d268: ldur w21, [x29, #-0x60]
- 0xfffffe000a99d26c: mov w8, #0x7472
+ 0xfffffe000a9c6594: mov w8, #0x6168
  0xfffffe000a99d274: cmp w21, w8
- 0xfffffe000a99d278: b.gt 0xfffffe000a99d440
- 0xfffffe000a99d27c: mov w8, #0x6b43
- 0xfffffe000a99d280: movk w8, #0x666c, lsl #16
+ 0xfffffe000a9c65a0: b.le 0xfffffe000a9c6770
+ 0xfffffe000a9c65a4: mov w8, #0x736f
+ 0xfffffe000a9c65a8: movk w8, #0x7364, lsl #16
  0xfffffe000a99d284: cmp w21, w8
- 0xfffffe000a99d288: b.gt 0xfffffe000a99d49c
- 0xfffffe000a99d28c: mov w8, #0x7077
- 0xfffffe000a99d290: movk w8, #0x6164, lsl #16
+ 0xfffffe000a9c65b0: b.le 0xfffffe000a9c681c
+ 0xfffffe000a9c65b4: mov w8, #0x6460
+ 0xfffffe000a9c65b8: movk w8, #0x736e, lsl #16
  0xfffffe000a99d294: cmp w21, w8
- 0xfffffe000a99d298: b.le 0xfffffe000a99d534
- 0xfffffe000a99d29c: mov w8, #0x7467
- 0xfffffe000a99d2a0: movk w8, #0x6578, lsl #16
+ 0xfffffe000a9c65c0: b.le 0xfffffe000a9c68dc
+ 0xfffffe000a9c65c4: mov w8, #0x7663
+ 0xfffffe000a9c65c8: movk w8, #0x7370, lsl #16
  0xfffffe000a99d2a4: cmp w21, w8
- 0xfffffe000a99d2a8: b.gt 0xfffffe000a99d620
- 0xfffffe000a99d2ac: mov w8, #0x7078
- 0xfffffe000a99d2b0: movk w8, #0x6164, lsl #16
- 0xfffffe000a99d2b4: cmp w21, w8
- 0xfffffe000a99d2b8: b.eq 0xfffffe000a99d70c
- 0xfffffe000a99d2bc: mov w8, #0x744f
- 0xfffffe000a99d2c0: movk w8, #0x616c, lsl #16
- 0xfffffe000a99d2c4: cmp w21, w8
- 0xfffffe000a99d2c8: b.eq 0xfffffe000a99d70c
- 0xfffffe000a99d2cc: mov w8, #0x6820
- 0xfffffe000a99d2d0: movk w8, #0x6170, lsl #16
- 0xfffffe000a99d2d4: b 0xfffffe000a99d704
+ 0xfffffe000a9c65d0: b.gt 0xfffffe000a9c69fc
+ 0xfffffe000a9c65d4: mov w8, #0x94bc
+ 0xfffffe000a9c65d8: movk w8, #0x8c8f, lsl #16
+ 0xfffffe000a9c65dc: add w8, w21, w8
+ 0xfffffe000a9c65e0: cmp w8, #0xe
+ 0xfffffe000a9c65e4: b.hi 0xfffffe000a9c65fc
+ 0xfffffe000a9c65e8: mov w9, #0x1
+ 0xfffffe000a9c65ec: lsl w8, w9, w8
+ 0xfffffe000a9c65f0: mov w9, #0x4801
+ 0xfffffe000a9c65f4: tst w8, w9
+ 0xfffffe000a9c65f8: b.ne 0xfffffe000a9c6a1c
+ 0xfffffe000a9c65fc: mov w8, #0x6461
+ 0xfffffe000a9c6600: movk w8, #0x736e, lsl #16
+ 0xfffffe000a9c6604: b 0xfffffe000a9c6a14
  ... (27 changed ops total, truncated)
```
##### `0xfffffe000a99e590` → `0xfffffe000a9c78a0` (151 → 144 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a99e5fc: mov x20, x0
- 0xfffffe000a99e600: cbnz w0, 0xfffffe000a99e788
+ 0xfffffe000a9c7910: cbnz w0, 0xfffffe000a9c7a7c
  0xfffffe000a99e658: cmp w1, w8
- 0xfffffe000a99e65c: b.ne 0xfffffe000a99e7bc
+ 0xfffffe000a9c796c: b.ne 0xfffffe000a9c7ab8
  0xfffffe000a99e70c: cmp w1, w8
- 0xfffffe000a99e710: b.ne 0xfffffe000a99e7cc
+ 0xfffffe000a9c7a20: b.ne 0xfffffe000a9c7ac0
  0xfffffe000a99e71c: ldr w1, [x19, #0x8]
- 0xfffffe000a99e720: mov w8, #0x5041
- 0xfffffe000a99e724: movk w8, #0x6961, lsl #16
- 0xfffffe000a99e728: cmp w1, w8
- 0xfffffe000a99e72c: b.gt 0xfffffe000a99e74c
  0xfffffe000a99e738: cmp w1, w8
- 0xfffffe000a99e73c: b.eq 0xfffffe000a99e76c
- 0xfffffe000a99e740: mov w8, #0x4d41
- 0xfffffe000a99e744: movk w8, #0x6961, lsl #16
- 0xfffffe000a99e748: b 0xfffffe000a99e764
+ 0xfffffe000a9c7a3c: b.eq 0xfffffe000a9c7a60
  0xfffffe000a99e764: cmp w1, w8
- 0xfffffe000a99e768: b.ne 0xfffffe000a99e7c4
+ 0xfffffe000a9c7a5c: b.ne 0xfffffe000a9c7ab0
  0xfffffe000a99e7b0: add sp, sp, #0x120
- 0xfffffe000a99e7b4: retabsppc 0xfffffe000a99e594
+ 0xfffffe000a9c7aa8: retabsppc 0xfffffe000a9c78a4
  0xfffffe000a99e7b8: bl 0xfffffe000a9a0dbc
- 0xfffffe000a99e7bc: mov w8, #0xa87
+ 0xfffffe000a9c7ab0: mov w8, #0xb76
  0xfffffe000a99e7c0: b 0xfffffe000a99e7d0
- 0xfffffe000a99e7c4: mov w8, #0xb9a
+ 0xfffffe000a9c7ab8: mov w8, #0xa66
  0xfffffe000a99e7c8: b 0xfffffe000a99e7d0
- 0xfffffe000a99e7cc: mov w8, #0xb04
+ 0xfffffe000a9c7ac0: mov w8, #0xae3
```
##### `0xfffffe000a99e7ec` → `0xfffffe000a9c7ae0` (170 → 163 instrs)
```diff
  0xfffffe000a99e860: mov x20, x0
- 0xfffffe000a99e864: cbnz w0, 0xfffffe000a99ea48
+ 0xfffffe000a9c7b58: cbnz w0, 0xfffffe000a9c7d20
  0xfffffe000a99e8dc: cmp w8, w9
- 0xfffffe000a99e8e0: b.ne 0xfffffe000a99ea7c
+ 0xfffffe000a9c7bd4: b.ne 0xfffffe000a9c7d5c
  0xfffffe000a99e99c: cmp w8, w9
- 0xfffffe000a99e9a0: b.ne 0xfffffe000a99ea8c
+ 0xfffffe000a9c7c94: b.ne 0xfffffe000a9c7d64
  0xfffffe000a99e9b8: ldr w8, [sp]
- 0xfffffe000a99e9bc: mov w9, #0x5041
- 0xfffffe000a99e9c0: movk w9, #0x6961, lsl #16
- 0xfffffe000a99e9c4: cmp w8, w9
- 0xfffffe000a99e9c8: b.gt 0xfffffe000a99e9e8
  0xfffffe000a99e9d4: cmp w8, w9
- 0xfffffe000a99e9d8: b.eq 0xfffffe000a99ea08
- 0xfffffe000a99e9dc: mov w9, #0x4d41
- 0xfffffe000a99e9e0: movk w9, #0x6961, lsl #16
- 0xfffffe000a99e9e4: b 0xfffffe000a99ea00
+ 0xfffffe000a9c7cbc: b.eq 0xfffffe000a9c7ce0
  0xfffffe000a99ea00: cmp w8, w9
- 0xfffffe000a99ea04: b.ne 0xfffffe000a99ea84
+ 0xfffffe000a9c7cdc: b.ne 0xfffffe000a9c7d54
  0xfffffe000a99ea70: add sp, sp, #0x140
- 0xfffffe000a99ea74: retabsppc 0xfffffe000a99e7f0
+ 0xfffffe000a9c7d4c: retabsppc 0xfffffe000a9c7ae4
```
##### `0xfffffe000a99cfe8` → `0xfffffe000a9c6310` (22 → 22 instrs)
```diff
  0xfffffe000a99d000: mov x19, x0
- 0xfffffe000a99d004: mov x1, #0xd12d
- 0xfffffe000a99d008: movk x1, #0x5e1c, lsl #16
- 0xfffffe000a99d00c: movk x1, #0x9c2b, lsl #32
- 0xfffffe000a99d010: movk x1, #0xfcc, lsl #48
+ 0xfffffe000a9c632c: mov x1, #0x20f2
+ 0xfffffe000a9c6330: movk x1, #0x352e, lsl #16
+ 0xfffffe000a9c6334: movk x1, #0x2a5e, lsl #32
+ 0xfffffe000a9c6338: movk x1, #0xad89, lsl #48
  0xfffffe000a99d038: ldp x20, x19, [sp], #0x20
- 0xfffffe000a99d03c: retabsppc 0xfffffe000a99cfec
+ 0xfffffe000a9c6364: retabsppc 0xfffffe000a9c6314
```
##### `0xfffffe000a99d040` → `0xfffffe000a9c6368` (29 → 29 instrs)
```diff
  0xfffffe000a99d064: mov x20, x0
- 0xfffffe000a99d068: mov x1, #0xd12d
- 0xfffffe000a99d06c: movk x1, #0x5e1c, lsl #16
- 0xfffffe000a99d070: movk x1, #0x9c2b, lsl #32
- 0xfffffe000a99d074: movk x1, #0xfcc, lsl #48
+ 0xfffffe000a9c6390: mov x1, #0x20f2
+ 0xfffffe000a9c6394: movk x1, #0x352e, lsl #16
+ 0xfffffe000a9c6398: movk x1, #0x2a5e, lsl #32
+ 0xfffffe000a9c639c: movk x1, #0xad89, lsl #48
  0xfffffe000a99d0ac: ldp x22, x21, [sp], #0x30
- 0xfffffe000a99d0b0: retabsppc 0xfffffe000a99d044
+ 0xfffffe000a9c63d8: retabsppc 0xfffffe000a9c636c
```
##### `0xfffffe000a99d0fc` → `0xfffffe000a9c6424` (47 → 47 instrs)
```diff
  0xfffffe000a99d120: mov x21, x0
- 0xfffffe000a99d124: mov x1, #0xd12d
- 0xfffffe000a99d128: movk x1, #0x5e1c, lsl #16
- 0xfffffe000a99d12c: movk x1, #0x9c2b, lsl #32
- 0xfffffe000a99d130: movk x1, #0xfcc, lsl #48
+ 0xfffffe000a9c644c: mov x1, #0x20f2
+ 0xfffffe000a9c6450: movk x1, #0x352e, lsl #16
+ 0xfffffe000a9c6454: movk x1, #0x2a5e, lsl #32
+ 0xfffffe000a9c6458: movk x1, #0xad89, lsl #48
  0xfffffe000a99d1b0: add sp, sp, #0x60
- 0xfffffe000a99d1b4: retabsppc 0xfffffe000a99d100
+ 0xfffffe000a9c64dc: retabsppc 0xfffffe000a9c6428
```
##### `0xfffffe000a99dff8` → `0xfffffe000a9c7308` (139 → 139 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a99e1b8: add sp, sp, #0x120
- 0xfffffe000a99e1bc: retabsppc 0xfffffe000a99dffc
+ 0xfffffe000a9c74cc: retabsppc 0xfffffe000a9c730c
  0xfffffe000a99e1c0: bl 0xfffffe000a9a0dbc
- 0xfffffe000a99e1c4: mov w9, #0x919
+ 0xfffffe000a9c74d4: mov w9, #0x8f8
  0xfffffe000a99e1d8: b 0xfffffe000a99e218
- 0xfffffe000a99e1dc: mov w9, #0x961
+ 0xfffffe000a9c74ec: mov w9, #0x940
  0xfffffe000a99e1f8: bl 0xfffffe000a9a0dfc
- 0xfffffe000a99e1fc: mov w8, #0x8bc
+ 0xfffffe000a9c750c: mov w8, #0x89b
  0xfffffe000a99e200: b 0xfffffe000a99e208
- 0xfffffe000a99e204: mov w8, #0x831
+ 0xfffffe000a9c7514: mov w8, #0x810
```
##### `0xfffffe000a9a001c` → `0xfffffe000a9c947c` (102 → 102 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a9a0148: add sp, sp, #0x50
- 0xfffffe000a9a014c: autibsppc 0xfffffe000a9a0020
+ 0xfffffe000a9c95ac: autibsppc 0xfffffe000a9c9480
  0xfffffe000a9a0150: b 0xfffffe000a9a0fdc
- 0xfffffe000a9a0154: mov w9, #0x919
+ 0xfffffe000a9c95b4: mov w9, #0x8f8
  0xfffffe000a9a0168: b 0xfffffe000a9a01a8
- 0xfffffe000a9a016c: mov w9, #0x961
+ 0xfffffe000a9c95cc: mov w9, #0x940
  0xfffffe000a9a0188: bl 0xfffffe000a9a0dfc
- 0xfffffe000a9a018c: mov w8, #0x8bc
+ 0xfffffe000a9c95ec: mov w8, #0x89b
  0xfffffe000a9a0190: b 0xfffffe000a9a0198
- 0xfffffe000a9a0194: mov w8, #0x831
+ 0xfffffe000a9c95f4: mov w8, #0x810
```
##### `0xfffffe000a99e224` → `0xfffffe000a9c7534` (152 → 152 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffe000a99e440: add sp, sp, #0x130
- 0xfffffe000a99e444: retabsppc 0xfffffe000a99e228
+ 0xfffffe000a9c7754: retabsppc 0xfffffe000a9c7538
  0xfffffe000a99e450: bl 0xfffffe000a9a0b5c
- 0xfffffe000a99e454: mov w9, #0x979
+ 0xfffffe000a9c7764: mov w9, #0x958
```
##### `0xfffffe000a99edf4` → `0xfffffe000a9c80cc` (93 → 93 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a99ef3c: add sp, sp, #0x120
- 0xfffffe000a99ef40: retabsppc 0xfffffe000a99edf8
+ 0xfffffe000a9c8218: retabsppc 0xfffffe000a9c80d0
  0xfffffe000a99ef44: bl 0xfffffe000a9a0dbc
- 0xfffffe000a99ef48: mov w8, #0xe53
+ 0xfffffe000a9c8220: mov w8, #0xe27
```
##### `0xfffffe000a9a01b4` → `0xfffffe000a9c9614` (101 → 101 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffe000a9a0308: add sp, sp, #0x60
- 0xfffffe000a9a030c: retabsppc 0xfffffe000a9a01b8
+ 0xfffffe000a9c976c: retabsppc 0xfffffe000a9c9618
  0xfffffe000a9a0314: bl 0xfffffe000a9a0b5c
- 0xfffffe000a9a0318: mov w9, #0x979
+ 0xfffffe000a9c9778: mov w9, #0x958
```
##### `0xfffffe000a99b1a0` → `0xfffffe000a9c44e0` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a99b1e4: ldp x29, x30, [sp], #0x10
- 0xfffffe000a99b1e8: retabsppc 0xfffffe000a99b1a4
+ 0xfffffe000a9c4528: retabsppc 0xfffffe000a9c44e4
```
##### `0xfffffe000a99b1f4` → `0xfffffe000a9c4534` (15 → 15 instrs)
```diff
  0xfffffe000a99b228: ldp x29, x30, [sp], #0x10
- 0xfffffe000a99b22c: retabsppc 0xfffffe000a99b1f8
+ 0xfffffe000a9c456c: retabsppc 0xfffffe000a9c4538
```
##### `0xfffffe000a99b230` → `0xfffffe000a9c4570` (15 → 15 instrs)
```diff
  0xfffffe000a99b264: ldp x29, x30, [sp], #0x10
- 0xfffffe000a99b268: retabsppc 0xfffffe000a99b234
+ 0xfffffe000a9c45a8: retabsppc 0xfffffe000a9c4574
```
##### `0xfffffe000a99b26c` → `0xfffffe000a9c45ac` (38 → 38 instrs)
```diff
  0xfffffe000a99b2f8: ldp x20, x19, [sp], #0x20
- 0xfffffe000a99b2fc: autibsppc 0xfffffe000a99b270
+ 0xfffffe000a9c463c: autibsppc 0xfffffe000a9c45b0
```
##### `0xfffffe000a99b304` → `0xfffffe000a9c4644` (38 → 38 instrs)
```diff
  0xfffffe000a99b390: ldp x20, x19, [sp], #0x20
- 0xfffffe000a99b394: autibsppc 0xfffffe000a99b308
+ 0xfffffe000a9c46d4: autibsppc 0xfffffe000a9c4648
```
##### `0xfffffe000a99b39c` → `0xfffffe000a9c46dc` (15 → 15 instrs)
```diff
  0xfffffe000a99b3cc: ldp x20, x19, [sp], #0x20
- 0xfffffe000a99b3d0: autibsppc 0xfffffe000a99b3a0
+ 0xfffffe000a9c4710: autibsppc 0xfffffe000a9c46e0
```
##### `0xfffffe000a99b400` → `0xfffffe000a9c4740` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a99b444: ldp x29, x30, [sp], #0x10
- 0xfffffe000a99b448: retabsppc 0xfffffe000a99b404
+ 0xfffffe000a9c4788: retabsppc 0xfffffe000a9c4744
```
##### `0xfffffe000a99b44c` → `0xfffffe000a9c478c` (28 → 28 instrs)
```diff
  0xfffffe000a99b4b4: ldp x20, x19, [sp], #0x20
- 0xfffffe000a99b4b8: retabsppc 0xfffffe000a99b450
+ 0xfffffe000a9c47f8: retabsppc 0xfffffe000a9c4790
```
##### `0xfffffe000a99b4d0` → `0xfffffe000a9c4810` (24 → 24 instrs)
```diff
  0xfffffe000a99b528: ldp x20, x19, [sp], #0x20
- 0xfffffe000a99b52c: retabsppc 0xfffffe000a99b4d4
+ 0xfffffe000a9c486c: retabsppc 0xfffffe000a9c4814
```
##### `0xfffffe000a99b530` → `0xfffffe000a9c4870` (24 → 24 instrs)
```diff
  0xfffffe000a99b588: ldp x20, x19, [sp], #0x20
- 0xfffffe000a99b58c: retabsppc 0xfffffe000a99b534
+ 0xfffffe000a9c48cc: retabsppc 0xfffffe000a9c4874
```
##### `0xfffffe000a99b590` → `0xfffffe000a9c48d0` (156 → 156 instrs)
```diff
  0xfffffe000a99b7f8: add sp, sp, #0x40
- 0xfffffe000a99b7fc: retabsppc 0xfffffe000a99b594
+ 0xfffffe000a9c4b3c: retabsppc 0xfffffe000a9c48d4
```
##### `0xfffffe000a99b800` → `0xfffffe000a9c4b40` (56 → 56 instrs)
```diff
  0xfffffe000a99b8d8: add sp, sp, #0xa0
- 0xfffffe000a99b8dc: retabsppc 0xfffffe000a99b804
+ 0xfffffe000a9c4c1c: retabsppc 0xfffffe000a9c4b44
```
##### `0xfffffe000a99b8e0` → `0xfffffe000a9c4c20` (106 → 106 instrs)
```diff
  0xfffffe000a99ba58: add sp, sp, #0x70
- 0xfffffe000a99ba5c: retabsppc 0xfffffe000a99b8e4
+ 0xfffffe000a9c4d9c: retabsppc 0xfffffe000a9c4c24
```
##### `0xfffffe000a99ba88` → `0xfffffe000a9c4dc8` (21 → 21 instrs)
```diff
  0xfffffe000a99bad4: add sp, sp, #0x30
- 0xfffffe000a99bad8: retabsppc 0xfffffe000a99ba8c
+ 0xfffffe000a9c4e18: retabsppc 0xfffffe000a9c4dcc
```
##### `0xfffffe000a99bb00` → `0xfffffe000a9c4e40` (21 → 21 instrs)
```diff
  0xfffffe000a99bb4c: add sp, sp, #0x30
- 0xfffffe000a99bb50: retabsppc 0xfffffe000a99bb04
+ 0xfffffe000a9c4e90: retabsppc 0xfffffe000a9c4e44
```
##### `0xfffffe000a99bb54` → `0xfffffe000a9c4e94` (18 → 18 instrs)
```diff
  0xfffffe000a99bb90: ldp x20, x19, [sp], #0x20
- 0xfffffe000a99bb94: autibsppc 0xfffffe000a99bb58
+ 0xfffffe000a9c4ed4: autibsppc 0xfffffe000a9c4e98
```
##### `0xfffffe000a99bb9c` → `0xfffffe000a9c4edc` (15 → 15 instrs)
```diff
  0xfffffe000a99bbcc: ldp x20, x19, [sp], #0x20
- 0xfffffe000a99bbd0: autibsppc 0xfffffe000a99bba0
+ 0xfffffe000a9c4f10: autibsppc 0xfffffe000a9c4ee0
```
##### `0xfffffe000a99bbe0` → `0xfffffe000a9c4f20` (21 → 21 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a99bc2c: ldp x29, x30, [sp], #0x10
- 0xfffffe000a99bc30: retabsppc 0xfffffe000a99bbe4
+ 0xfffffe000a9c4f70: retabsppc 0xfffffe000a9c4f24
```
##### `0xfffffe000a99bc44` → `0xfffffe000a9c4f84` (7 → 7 instrs — refs: '/Library/Caches/com.apple.xbs/FC30A6DA-7908-478A-BB11-968B80', '/Library/Caches/com.apple.xbs/569F7C41-9BF4-4F05-9823-336262')
```diff
  0xfffffe000a99bc48: adrp x8, 0xfffffe0007da8000
- 0xfffffe000a99bc4c: add x8, x8, #0xb3a
+ 0xfffffe000a9c4f8c: add x8, x8, #0x1aa
```
##### `0xfffffe000a99bc90` → `0xfffffe000a9c4fd0` (51 → 51 instrs)
```diff
  0xfffffe000a99bd50: add sp, sp, #0xf0
- 0xfffffe000a99bd54: retabsppc 0xfffffe000a99bc94
+ 0xfffffe000a9c5094: retabsppc 0xfffffe000a9c4fd4
```
##### `0xfffffe000a99bd5c` → `0xfffffe000a9c509c` (65 → 65 instrs)
```diff
  0xfffffe000a99be54: add sp, sp, #0x110
- 0xfffffe000a99be58: retabsppc 0xfffffe000a99bd60
+ 0xfffffe000a9c5198: retabsppc 0xfffffe000a9c50a0
```
##### `0xfffffe000a99c24c` → `0xfffffe000a9c558c` (230 → 230 instrs)
```diff
  0xfffffe000a99c5d4: add sp, sp, #0x150
- 0xfffffe000a99c5d8: retabsppc 0xfffffe000a99c250
+ 0xfffffe000a9c5918: retabsppc 0xfffffe000a9c5590
```
##### `0xfffffe000a99c924` → `0xfffffe000a9c5c4c` (13 → 13 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a99c934: mov w8, w1
- 0xfffffe000a99c938: mov w9, #0x33f
+ 0xfffffe000a9c5c60: mov w9, #0x336
```
</details>

#### Removed Functions (1)

| Old VA | Instrs | Referenced Strings |
| :--- | ---: | :--- |
| `0xfffffe000a9a0348` | `81` | — |

## `com.apple.driver.IODARTFamily` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe00079c8be0` → `0xfffffe00079d31a0`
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
| `0xfffffe000a08d2f0` | `0xfffffe000a0b2640` | `280 → 280` | `7` | — |
| `0xfffffe000a098004` | `0xfffffe000a0bd354` | `375 → 375` | `4` | `callPlatformFunction`, `IODARTMapper`, `(%s) %s::%s: passed object %p is not IODARTVMAllocator\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a08e190` | `0xfffffe000a0b34e0` | `30 → 30` | `2` | — |
| `0xfffffe000a0931c0` | `0xfffffe000a0b8510` | `95 → 95` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a093774` | `0xfffffe000a0b8ac4` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0937f8` | `0xfffffe000a0b8b48` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a093d04` | `0xfffffe000a0b9054` | `78 → 78` | `2` | `_iomdCacheReclaimStop`, `IODARTMapper`, `(%s) %s::%s: result=%d,_reclaimScheduled=%d\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a0962c0` | `0xfffffe000a0bb610` | `112 → 112` | `2` | `_iovmFree`, `IODARTMapper`, `(%s) %s::%s: free request at 0x%08x has different number of clie…`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a09c7e4` | `0xfffffe000a0c1b34` | `388 → 388` | `2` | `retrieveVMLimits`, `externalMethod`, `IODARTMapperClient`, `(%s) %s::%s: GetAllocations: no structure or descriptor\n` |
| `0xfffffe000a08b170` | `0xfffffe000a0b04c0` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a08b1c4` | `0xfffffe000a0b0514` | `17 → 17` | `1` | `dead-mappings` |
| `0xfffffe000a08b220` | `0xfffffe000a0b0570` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a08b2a4` | `0xfffffe000a0b05f4` | `367 → 367` | `1` | `dart-options`, `smmu-options`, `manual-availability`, `relaxed-rw-protections`, +12 more |
| `0xfffffe000a08b860` | `0xfffffe000a0b0bb0` | `31 → 31` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a08b8dc` | `0xfffffe000a0b0c2c` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a08ba40` | `0xfffffe000a0b0d90` | `45 → 45` | `1` | — |
| `0xfffffe000a08baf4` | `0xfffffe000a0b0e44` | `13 → 13` | `1` | — |
| `0xfffffe000a08bb44` | `0xfffffe000a0b0e94` | `39 → 39` | `1` | — |
| `0xfffffe000a08bbe0` | `0xfffffe000a0b0f30` | `60 → 60` | `1` | — |
| `0xfffffe000a08bcd0` | `0xfffffe000a0b1020` | `39 → 39` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a08bd9c` | `0xfffffe000a0b10ec` | `209 → 209` | `1` | `pt-region-%d`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a08c0e0` | `0xfffffe000a0b1430` | `83 → 83` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a08c22c` | `0xfffffe000a0b157c` | `77 → 77` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a08c360` | `0xfffffe000a0b16b0` | `109 → 109` | `1` | `%s(%d): L%u(%d) page table @ %p:\n`, `  %016llx`, `%s L%u(%d): %04X:`, `%s\n` |
| `0xfffffe000a08c514` | `0xfffffe000a0b1864` | `50 → 50` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a08c5dc` | `0xfffffe000a0b192c` | `648 → 648` | `1` | `real-time`, `l%u-tt-%u`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, +3 more |
| `0xfffffe000a08d048` | `0xfffffe000a0b2398` | `57 → 57` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a08d178` | `0xfffffe000a0b24c8` | `43 → 43` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a08d248` | `0xfffffe000a0b2598` | `42 → 42` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a08d750` | `0xfffffe000a0b2aa0` | `40 → 40` | `1` | — |
| `0xfffffe000a08d808` | `0xfffffe000a0b2b58` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a08d96c` | `0xfffffe000a0b2cbc` | `171 → 171` | `1` | `_errorHandlerUnregister`, `IODART`, `(%s) %s::%s: client_function=%p,%p clientObject=%p,%p clientOpti…`, `/IODART.cpp`, +1 more |
| `0xfffffe000a08dc54` | `0xfffffe000a0b2fa4` | `13 → 13` | `1` | — |
| `0xfffffe000a08dc88` | `0xfffffe000a0b2fd8` | `19 → 19` | `1` | — |
| `0xfffffe000a08dd5c` | `0xfffffe000a0b30ac` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a08ddb0` | `0xfffffe000a0b3100` | `14 → 14` | `1` | — |
| `0xfffffe000a08dde8` | `0xfffffe000a0b3138` | `14 → 14` | `1` | — |
| `0xfffffe000a08de30` | `0xfffffe000a0b3180` | `15 → 15` | `1` | — |
| `0xfffffe000a08de94` | `0xfffffe000a0b31e4` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a08dee0` | `0xfffffe000a0b3230` | `27 → 27` | `1` | — |
| `0xfffffe000a08df60` | `0xfffffe000a0b32b0` | `23 → 23` | `1` | — |
| `0xfffffe000a08dfbc` | `0xfffffe000a0b330c` | `23 → 23` | `1` | — |
| `0xfffffe000a08e018` | `0xfffffe000a0b3368` | `27 → 27` | `1` | — |
| `0xfffffe000a08e084` | `0xfffffe000a0b33d4` | `45 → 45` | `1` | — |
| `0xfffffe000a08e138` | `0xfffffe000a0b3488` | `22 → 22` | `1` | — |
| `0xfffffe000a08e2d8` | `0xfffffe000a0b3628` | `38 → 38` | `1` | `IODART`, `IODARTMapperNub` |
| `0xfffffe000a08e370` | `0xfffffe000a0b36c0` | `12 → 12` | `1` | — |
| `0xfffffe000a08e3bc` | `0xfffffe000a0b370c` | `19 → 19` | `1` | `IODARTClient` |
| `0xfffffe000a08e410` | `0xfffffe000a0b3760` | `14 → 14` | `1` | — |
| `0xfffffe000a08e448` | `0xfffffe000a0b3798` | `14 → 14` | `1` | — |
| `0xfffffe000a08e490` | `0xfffffe000a0b37e0` | `15 → 15` | `1` | — |
| `0xfffffe000a08e4f4` | `0xfffffe000a0b3844` | `19 → 19` | `1` | `IODARTClient` |
| `0xfffffe000a08e540` | `0xfffffe000a0b3890` | `27 → 27` | `1` | — |
| `0xfffffe000a08e5c0` | `0xfffffe000a0b3910` | `23 → 23` | `1` | — |
| `0xfffffe000a08e61c` | `0xfffffe000a0b396c` | `23 → 23` | `1` | — |
| `0xfffffe000a08e680` | `0xfffffe000a0b39d0` | `33 → 33` | `1` | — |
| `0xfffffe000a08e704` | `0xfffffe000a0b3a54` | `77 → 77` | `1` | `destroyMapper` |
| `0xfffffe000a08e838` | `0xfffffe000a0b3b88` | `32 → 32` | `1` | — |
| `0xfffffe000a08e8b8` | `0xfffffe000a0b3c08` | `96 → 96` | `1` | `_mapClientBuffer`, `IODARTClient`, `(%s) %s::%s: descriptor map failed\n`, `/IODARTClient.cpp`, +1 more |
| `0xfffffe000a08ea38` | `0xfffffe000a0b3d88` | `62 → 62` | `1` | — |
| … | … | … | … | _154 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 214)</i></summary>

##### `0xfffffe000a08d2f0` → `0xfffffe000a0b2640` (280 → 280 instrs)
```diff
  0xfffffe000a08d39c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a08d3a0: autibsppc 0xfffffe000a08d2f4
+ 0xfffffe000a0b26f0: autibsppc 0xfffffe000a0b2644
  0xfffffe000a08d3e8: ldp x26, x25, [sp], #0x50
- 0xfffffe000a08d3ec: autibsppc 0xfffffe000a08d2f4
+ 0xfffffe000a0b273c: autibsppc 0xfffffe000a0b2644
  0xfffffe000a08d420: ldp x26, x25, [sp], #0x50
- 0xfffffe000a08d424: retabsppc 0xfffffe000a08d2f4
+ 0xfffffe000a0b2774: retabsppc 0xfffffe000a0b2644
  0xfffffe000a08d50c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a08d510: autibsppc 0xfffffe000a08d2f4
+ 0xfffffe000a0b2860: autibsppc 0xfffffe000a0b2644
  0xfffffe000a08d5e0: ldp x26, x25, [sp], #0x50
- 0xfffffe000a08d5e4: autibsppc 0xfffffe000a08d2f4
+ 0xfffffe000a0b2934: autibsppc 0xfffffe000a0b2644
  0xfffffe000a08d688: ldp x26, x25, [sp], #0x50
- 0xfffffe000a08d68c: autibsppc 0xfffffe000a08d2f4
+ 0xfffffe000a0b29dc: autibsppc 0xfffffe000a0b2644
  0xfffffe000a08d73c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a08d740: autibsppc 0xfffffe000a08d2f4
+ 0xfffffe000a0b2a90: autibsppc 0xfffffe000a0b2644
```
##### `0xfffffe000a098004` → `0xfffffe000a0bd354` (375 → 375 instrs — refs: 'callPlatformFunction', 'IODARTMapper', '(%s) %s::%s: passed object %p is not IODARTVMAllocator\n')
```diff
  0xfffffe000a098268: add sp, sp, #0x90
- 0xfffffe000a09826c: autibsppc 0xfffffe000a098008
+ 0xfffffe000a0bd5bc: autibsppc 0xfffffe000a0bd358
  0xfffffe000a098300: add sp, sp, #0x90
- 0xfffffe000a098304: autibsppc 0xfffffe000a098008
+ 0xfffffe000a0bd654: autibsppc 0xfffffe000a0bd358
  0xfffffe000a09840c: add sp, sp, #0x90
- 0xfffffe000a098410: retabsppc 0xfffffe000a098008
+ 0xfffffe000a0bd760: retabsppc 0xfffffe000a0bd358
  0xfffffe000a098450: add sp, sp, #0x90
- 0xfffffe000a098454: autibsppc 0xfffffe000a098008
+ 0xfffffe000a0bd7a4: autibsppc 0xfffffe000a0bd358
```
##### `0xfffffe000a08e190` → `0xfffffe000a0b34e0` (30 → 30 instrs)
```diff
  0xfffffe000a08e1c8: ldp x22, x21, [sp], #0x30
- 0xfffffe000a08e1cc: retabsppc 0xfffffe000a08e194
+ 0xfffffe000a0b351c: retabsppc 0xfffffe000a0b34e4
  0xfffffe000a08e1f4: ldp x22, x21, [sp], #0x30
- 0xfffffe000a08e1f8: autibsppc 0xfffffe000a08e194
+ 0xfffffe000a0b3548: autibsppc 0xfffffe000a0b34e4
```
##### `0xfffffe000a0931c0` → `0xfffffe000a0b8510` (95 → 95 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a09320c: add sp, sp, #0x40
- 0xfffffe000a093210: retabsppc 0xfffffe000a0931c4
+ 0xfffffe000a0b8560: retabsppc 0xfffffe000a0b8514
  0xfffffe000a0932d8: add sp, sp, #0x40
- 0xfffffe000a0932dc: autibsppc 0xfffffe000a0931c4
+ 0xfffffe000a0b862c: autibsppc 0xfffffe000a0b8514
```
##### `0xfffffe000a093774` → `0xfffffe000a0b8ac4` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0937b8: add sp, sp, #0x40
- 0xfffffe000a0937bc: autibsppc 0xfffffe000a093778
+ 0xfffffe000a0b8b0c: autibsppc 0xfffffe000a0b8ac8
  0xfffffe000a0937cc: add sp, sp, #0x40
- 0xfffffe000a0937d0: retabsppc 0xfffffe000a093778
+ 0xfffffe000a0b8b20: retabsppc 0xfffffe000a0b8ac8
```
##### `0xfffffe000a0937f8` → `0xfffffe000a0b8b48` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a09383c: add sp, sp, #0x40
- 0xfffffe000a093840: autibsppc 0xfffffe000a0937fc
+ 0xfffffe000a0b8b90: autibsppc 0xfffffe000a0b8b4c
  0xfffffe000a093850: add sp, sp, #0x40
- 0xfffffe000a093854: retabsppc 0xfffffe000a0937fc
+ 0xfffffe000a0b8ba4: retabsppc 0xfffffe000a0b8b4c
```
##### `0xfffffe000a093d04` → `0xfffffe000a0b9054` (78 → 78 instrs — refs: '_iomdCacheReclaimStop', 'IODARTMapper', '(%s) %s::%s: result=%d,_reclaimScheduled=%d\n')
```diff
  0xfffffe000a093dcc: add sp, sp, #0x50
- 0xfffffe000a093dd0: retabsppc 0xfffffe000a093d08
+ 0xfffffe000a0b9120: retabsppc 0xfffffe000a0b9058
  0xfffffe000a093e0c: add sp, sp, #0x50
- 0xfffffe000a093e10: autibsppc 0xfffffe000a093d08
+ 0xfffffe000a0b9160: autibsppc 0xfffffe000a0b9058
```
##### `0xfffffe000a0962c0` → `0xfffffe000a0bb610` (112 → 112 instrs — refs: '_iovmFree', 'IODARTMapper', '(%s) %s::%s: free request at 0x%08x has different number of ')
```diff
  0xfffffe000a096398: add sp, sp, #0xa0
- 0xfffffe000a09639c: autibsppc 0xfffffe000a0962c4
+ 0xfffffe000a0bb6ec: autibsppc 0xfffffe000a0bb614
  0xfffffe000a096454: add sp, sp, #0xa0
- 0xfffffe000a096458: retabsppc 0xfffffe000a0962c4
+ 0xfffffe000a0bb7a8: retabsppc 0xfffffe000a0bb614
```
##### `0xfffffe000a09c7e4` → `0xfffffe000a0c1b34` (388 → 388 instrs — refs: 'retrieveVMLimits', 'externalMethod', 'IODARTMapperClient')
```diff
  0xfffffe000a09cc00: add sp, sp, #0xa0
- 0xfffffe000a09cc04: autibsppc 0xfffffe000a09c7e8
+ 0xfffffe000a0c1f54: autibsppc 0xfffffe000a0c1b38
  0xfffffe000a09cc4c: add sp, sp, #0xa0
- 0xfffffe000a09cc50: retabsppc 0xfffffe000a09c7e8
+ 0xfffffe000a0c1fa0: retabsppc 0xfffffe000a0c1b38
```
##### `0xfffffe000a08b170` → `0xfffffe000a0b04c0` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a08b1b4: ldp x29, x30, [sp], #0x10
- 0xfffffe000a08b1b8: retabsppc 0xfffffe000a08b174
+ 0xfffffe000a0b0508: retabsppc 0xfffffe000a0b04c4
```
##### `0xfffffe000a08b1c4` → `0xfffffe000a0b0514` (17 → 17 instrs — refs: 'dead-mappings')
```diff
  0xfffffe000a08b200: ldp x29, x30, [sp], #0x10
- 0xfffffe000a08b204: retabsppc 0xfffffe000a08b1c8
+ 0xfffffe000a0b0554: retabsppc 0xfffffe000a0b0518
```
##### `0xfffffe000a08b220` → `0xfffffe000a0b0570` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a08b264: ldp x29, x30, [sp], #0x10
- 0xfffffe000a08b268: retabsppc 0xfffffe000a08b224
+ 0xfffffe000a0b05b8: retabsppc 0xfffffe000a0b0574
```
##### `0xfffffe000a08b2a4` → `0xfffffe000a0b05f4` (367 → 367 instrs — refs: 'dart-options', 'smmu-options', 'manual-availability')
```diff
  0xfffffe000a08b7b4: add sp, sp, #0x60
- 0xfffffe000a08b7b8: retabsppc 0xfffffe000a08b2a8
+ 0xfffffe000a0b0b08: retabsppc 0xfffffe000a0b05f8
```
##### `0xfffffe000a08b860` → `0xfffffe000a0b0bb0` (31 → 31 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a08b8a4: add sp, sp, #0x30
- 0xfffffe000a08b8a8: retabsppc 0xfffffe000a08b864
+ 0xfffffe000a0b0bf8: retabsppc 0xfffffe000a0b0bb4
```
##### `0xfffffe000a08b8dc` → `0xfffffe000a0b0c2c` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a08ba08: add sp, sp, #0x50
- 0xfffffe000a08ba0c: autibsppc 0xfffffe000a08b8e0
+ 0xfffffe000a0b0d5c: autibsppc 0xfffffe000a0b0c30
```
##### `0xfffffe000a08ba40` → `0xfffffe000a0b0d90` (45 → 45 instrs)
```diff
  0xfffffe000a08baec: ldp x22, x21, [sp], #0x30
- 0xfffffe000a08baf0: retabsppc 0xfffffe000a08ba44
+ 0xfffffe000a0b0e40: retabsppc 0xfffffe000a0b0d94
```
##### `0xfffffe000a08baf4` → `0xfffffe000a0b0e44` (13 → 13 instrs)
```diff
  0xfffffe000a08bb20: ldp x20, x19, [sp], #0x20
- 0xfffffe000a08bb24: retabsppc 0xfffffe000a08baf8
+ 0xfffffe000a0b0e74: retabsppc 0xfffffe000a0b0e48
```
##### `0xfffffe000a08bb44` → `0xfffffe000a0b0e94` (39 → 39 instrs)
```diff
  0xfffffe000a08bbd4: ldp x22, x21, [sp], #0x30
- 0xfffffe000a08bbd8: autibsppc 0xfffffe000a08bb44
+ 0xfffffe000a0b0f28: autibsppc 0xfffffe000a0b0e94
```
##### `0xfffffe000a08bbe0` → `0xfffffe000a0b0f30` (60 → 60 instrs)
```diff
  0xfffffe000a08bcc8: ldp x22, x21, [sp], #0x30
- 0xfffffe000a08bccc: retabsppc 0xfffffe000a08bbe4
+ 0xfffffe000a0b101c: retabsppc 0xfffffe000a0b0f34
```
##### `0xfffffe000a08bcd0` → `0xfffffe000a0b1020` (39 → 39 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a08bd40: add sp, sp, #0x40
- 0xfffffe000a08bd44: retabsppc 0xfffffe000a08bcd4
+ 0xfffffe000a0b1094: retabsppc 0xfffffe000a0b1024
```
##### `0xfffffe000a08bd9c` → `0xfffffe000a0b10ec` (209 → 209 instrs — refs: 'pt-region-%d', '/IODART.cpp', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a08c044: add sp, sp, #0x110
- 0xfffffe000a08c048: retabsppc 0xfffffe000a08bda0
+ 0xfffffe000a0b1398: retabsppc 0xfffffe000a0b10f0
```
##### `0xfffffe000a08c0e0` → `0xfffffe000a0b1430` (83 → 83 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a08c1f4: add sp, sp, #0x30
- 0xfffffe000a08c1f8: retabsppc 0xfffffe000a08c0e4
+ 0xfffffe000a0b1548: retabsppc 0xfffffe000a0b1434
```
##### `0xfffffe000a08c22c` → `0xfffffe000a0b157c` (77 → 77 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a08c304: add sp, sp, #0x70
- 0xfffffe000a08c308: retabsppc 0xfffffe000a08c230
+ 0xfffffe000a0b1658: retabsppc 0xfffffe000a0b1580
```
##### `0xfffffe000a08c360` → `0xfffffe000a0b16b0` (109 → 109 instrs — refs: '%s(%d): L%u(%d) page table @ %p:\n', '  %016llx', '%s L%u(%d): %04X:')
```diff
  0xfffffe000a08c428: add sp, sp, #0x1a0
- 0xfffffe000a08c42c: retabsppc 0xfffffe000a08c364
+ 0xfffffe000a0b177c: retabsppc 0xfffffe000a0b16b4
```
##### `0xfffffe000a08c514` → `0xfffffe000a0b1864` (50 → 50 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a08c58c: add sp, sp, #0x30
- 0xfffffe000a08c590: retabsppc 0xfffffe000a08c518
+ 0xfffffe000a0b18e0: retabsppc 0xfffffe000a0b1868
```
##### `0xfffffe000a08c5dc` → `0xfffffe000a0b192c` (648 → 648 instrs — refs: 'real-time', 'l%u-tt-%u', '/IODART.cpp')
```diff
  0xfffffe000a08cf30: add sp, sp, #0x130
- 0xfffffe000a08cf34: retabsppc 0xfffffe000a08c5e0
+ 0xfffffe000a0b2284: retabsppc 0xfffffe000a0b1930
```
##### `0xfffffe000a08d048` → `0xfffffe000a0b2398` (57 → 57 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a08d0dc: add sp, sp, #0x30
- 0xfffffe000a08d0e0: retabsppc 0xfffffe000a08d04c
+ 0xfffffe000a0b2430: retabsppc 0xfffffe000a0b239c
```
##### `0xfffffe000a08d178` → `0xfffffe000a0b24c8` (43 → 43 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a08d1f8: add sp, sp, #0x40
- 0xfffffe000a08d1fc: retabsppc 0xfffffe000a08d17c
+ 0xfffffe000a0b254c: retabsppc 0xfffffe000a0b24cc
```
##### `0xfffffe000a08d248` → `0xfffffe000a0b2598` (42 → 42 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a08d2b8: add sp, sp, #0x40
- 0xfffffe000a08d2bc: autibsppc 0xfffffe000a08d24c
+ 0xfffffe000a0b260c: autibsppc 0xfffffe000a0b259c
```
##### `0xfffffe000a08d750` → `0xfffffe000a0b2aa0` (40 → 40 instrs)
```diff
  0xfffffe000a08d7e8: ldp x24, x23, [sp], #0x40
- 0xfffffe000a08d7ec: retabsppc 0xfffffe000a08d754
+ 0xfffffe000a0b2b3c: retabsppc 0xfffffe000a0b2aa4
```
##### `0xfffffe000a08d808` → `0xfffffe000a0b2b58` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a08d940: add sp, sp, #0x70
- 0xfffffe000a08d944: retabsppc 0xfffffe000a08d80c
+ 0xfffffe000a0b2c94: retabsppc 0xfffffe000a0b2b5c
```
##### `0xfffffe000a08d96c` → `0xfffffe000a0b2cbc` (171 → 171 instrs — refs: '_errorHandlerUnregister', 'IODART', '(%s) %s::%s: client_function=%p,%p clientObject=%p,%p client')
```diff
  0xfffffe000a08dbdc: add sp, sp, #0xd0
- 0xfffffe000a08dbe0: retabsppc 0xfffffe000a08d970
+ 0xfffffe000a0b2f30: retabsppc 0xfffffe000a0b2cc0
```
##### `0xfffffe000a08dc54` → `0xfffffe000a0b2fa4` (13 → 13 instrs)
```diff
  0xfffffe000a08dc80: add sp, sp, #0x20
- 0xfffffe000a08dc84: retabsppc 0xfffffe000a08dc58
+ 0xfffffe000a0b2fd4: retabsppc 0xfffffe000a0b2fa8
```
##### `0xfffffe000a08dc88` → `0xfffffe000a0b2fd8` (19 → 19 instrs)
```diff
  0xfffffe000a08dccc: ldp x20, x19, [sp], #0x20
- 0xfffffe000a08dcd0: retabsppc 0xfffffe000a08dc8c
+ 0xfffffe000a0b3020: retabsppc 0xfffffe000a0b2fdc
```
##### `0xfffffe000a08dd5c` → `0xfffffe000a0b30ac` (19 → 19 instrs — refs: 'IODARTMapperNub')
```diff
  0xfffffe000a08dda0: ldp x29, x30, [sp], #0x10
- 0xfffffe000a08dda4: retabsppc 0xfffffe000a08dd60
+ 0xfffffe000a0b30f4: retabsppc 0xfffffe000a0b30b0
```
##### `0xfffffe000a08ddb0` → `0xfffffe000a0b3100` (14 → 14 instrs)
```diff
  0xfffffe000a08dde0: ldp x29, x30, [sp], #0x10
- 0xfffffe000a08dde4: retabsppc 0xfffffe000a08ddb4
+ 0xfffffe000a0b3134: retabsppc 0xfffffe000a0b3104
```
##### `0xfffffe000a08dde8` → `0xfffffe000a0b3138` (14 → 14 instrs)
```diff
  0xfffffe000a08de18: ldp x29, x30, [sp], #0x10
- 0xfffffe000a08de1c: retabsppc 0xfffffe000a08ddec
+ 0xfffffe000a0b316c: retabsppc 0xfffffe000a0b313c
```
##### `0xfffffe000a08de30` → `0xfffffe000a0b3180` (15 → 15 instrs)
```diff
  0xfffffe000a08de60: ldp x20, x19, [sp], #0x20
- 0xfffffe000a08de64: autibsppc 0xfffffe000a08de34
+ 0xfffffe000a0b31b4: autibsppc 0xfffffe000a0b3184
```
##### `0xfffffe000a08de94` → `0xfffffe000a0b31e4` (19 → 19 instrs — refs: 'IODARTMapperNub')
```diff
  0xfffffe000a08ded8: ldp x29, x30, [sp], #0x10
- 0xfffffe000a08dedc: retabsppc 0xfffffe000a08de98
+ 0xfffffe000a0b322c: retabsppc 0xfffffe000a0b31e8
```
##### `0xfffffe000a08dee0` → `0xfffffe000a0b3230` (27 → 27 instrs)
```diff
  0xfffffe000a08df44: ldp x20, x19, [sp], #0x20
- 0xfffffe000a08df48: retabsppc 0xfffffe000a08dee4
+ 0xfffffe000a0b3298: retabsppc 0xfffffe000a0b3234
```
</details>
