# DART High-Level Diff: 27.2.1 (24B156) → 27.3 (24C69)

## Kext Overview

| Kext | Status | Functions (Old → New) | Changed / Added / Removed | Strings (+/-) |
| :--- | :--- | :---: | :---: | :---: |
| `com.apple.driver.AudioSharedDARTMapperProxy` | `changed` | `158 → 157` | `87 / +0 / -1` | `+0 / -0` |
| `com.apple.driver.IODARTFamily` | `changed` | `398 → 398` | `214 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.AppleGen3DART` | `added` | — | — | — |
| `com.apple.driver.AppleT8110DART` | `removed` | — | — | — |

## `com.apple.driver.AudioSharedDARTMapperProxy` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe0007db2b10` → `0xfffffe0007dc1b10`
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
| `0xfffffe000aa16604` | `0xfffffe000aa36d3c` | `285 → 279` | `107` | — |
| `0xfffffe000aa13a04` | `0xfffffe000aa341a4` | `208 → 202` | `106` | — |
| `0xfffffe000aa16cbc` | `0xfffffe000aa373b8` | `90 → 151` | `61` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000aa17068` | `0xfffffe000aa37834` | `89 → 150` | `61` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000aa16a78` | `0xfffffe000aa37198` | `145 → 136` | `30` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa16e30` | `0xfffffe000aa37620` | `142 → 133` | `30` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa145d8` | `0xfffffe000aa34d60` | `407 → 401` | `27` | — |
| `0xfffffe000aa159b0` | `0xfffffe000aa36120` | `151 → 144` | `16` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa15c0c` | `0xfffffe000aa36360` | `170 → 163` | `13` | — |
| `0xfffffe000aa14408` | `0xfffffe000aa34b90` | `22 → 22` | `5` | — |
| `0xfffffe000aa14460` | `0xfffffe000aa34be8` | `29 → 29` | `5` | — |
| `0xfffffe000aa1451c` | `0xfffffe000aa34ca4` | `47 → 47` | `5` | — |
| `0xfffffe000aa15418` | `0xfffffe000aa35b88` | `139 → 139` | `5` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa1743c` | `0xfffffe000aa37cfc` | `102 → 102` | `5` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa15644` | `0xfffffe000aa35db4` | `152 → 152` | `2` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000aa16214` | `0xfffffe000aa3694c` | `93 → 93` | `2` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa175d4` | `0xfffffe000aa37e94` | `101 → 101` | `2` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000aa125c0` | `0xfffffe000aa32d60` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000aa12614` | `0xfffffe000aa32db4` | `15 → 15` | `1` | — |
| `0xfffffe000aa12650` | `0xfffffe000aa32df0` | `15 → 15` | `1` | — |
| `0xfffffe000aa1268c` | `0xfffffe000aa32e2c` | `38 → 38` | `1` | — |
| `0xfffffe000aa12724` | `0xfffffe000aa32ec4` | `38 → 38` | `1` | — |
| `0xfffffe000aa127bc` | `0xfffffe000aa32f5c` | `15 → 15` | `1` | — |
| `0xfffffe000aa12820` | `0xfffffe000aa32fc0` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000aa1286c` | `0xfffffe000aa3300c` | `28 → 28` | `1` | — |
| `0xfffffe000aa128f0` | `0xfffffe000aa33090` | `24 → 24` | `1` | — |
| `0xfffffe000aa12950` | `0xfffffe000aa330f0` | `24 → 24` | `1` | — |
| `0xfffffe000aa129b0` | `0xfffffe000aa33150` | `156 → 156` | `1` | — |
| `0xfffffe000aa12c20` | `0xfffffe000aa333c0` | `56 → 56` | `1` | — |
| `0xfffffe000aa12d00` | `0xfffffe000aa334a0` | `106 → 106` | `1` | — |
| `0xfffffe000aa12ea8` | `0xfffffe000aa33648` | `21 → 21` | `1` | — |
| `0xfffffe000aa12f20` | `0xfffffe000aa336c0` | `21 → 21` | `1` | — |
| `0xfffffe000aa12f74` | `0xfffffe000aa33714` | `18 → 18` | `1` | — |
| `0xfffffe000aa12fbc` | `0xfffffe000aa3375c` | `15 → 15` | `1` | — |
| `0xfffffe000aa13000` | `0xfffffe000aa337a0` | `21 → 21` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000aa13064` | `0xfffffe000aa33804` | `7 → 7` | `1` | `/Library/Caches/com.apple.xbs/FC30A6DA-7908-478A-BB11-968B807056…`, `/Library/Caches/com.apple.xbs/E09B40F7-0D75-4ECD-B640-2994ACE89F…` |
| `0xfffffe000aa130b0` | `0xfffffe000aa33850` | `51 → 51` | `1` | — |
| `0xfffffe000aa1317c` | `0xfffffe000aa3391c` | `65 → 65` | `1` | — |
| `0xfffffe000aa1366c` | `0xfffffe000aa33e0c` | `230 → 230` | `1` | — |
| `0xfffffe000aa13d44` | `0xfffffe000aa344cc` | `13 → 13` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa13d78` | `0xfffffe000aa34500` | `210 → 210` | `1` | — |
| `0xfffffe000aa140c0` | `0xfffffe000aa34848` | `210 → 210` | `1` | — |
| `0xfffffe000aa144f0` | `0xfffffe000aa34c78` | `11 → 11` | `1` | — |
| `0xfffffe000aa14c34` | `0xfffffe000aa353a4` | `174 → 174` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa14eec` | `0xfffffe000aa3565c` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa1517c` | `0xfffffe000aa358ec` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000aa15ec0` | `0xfffffe000aa365f8` | `95 → 95` | `1` | — |
| `0xfffffe000aa1603c` | `0xfffffe000aa36774` | `115 → 115` | `1` | — |
| `0xfffffe000aa16388` | `0xfffffe000aa36ac0` | `102 → 102` | `1` | — |
| `0xfffffe000aa16520` | `0xfffffe000aa36c58` | `57 → 57` | `1` | — |
| `0xfffffe000aa171d8` | `0xfffffe000aa37a98` | `64 → 64` | `1` | — |
| `0xfffffe000aa172d8` | `0xfffffe000aa37b98` | `89 → 89` | `1` | — |
| `0xfffffe000aa17998` | `0xfffffe000aa38114` | `26 → 26` | `1` | `started` |
| `0xfffffe000aa17a00` | `0xfffffe000aa3817c` | `24 → 24` | `1` | `ret = ret == 0 ` |
| `0xfffffe000aa17a60` | `0xfffffe000aa381dc` | `25 → 25` | `1` | `ret = ret == 0 ` |
| `0xfffffe000aa17ac4` | `0xfffffe000aa38240` | `26 → 26` | `1` | `!((mExclaveCommsEndpoint) == nullptr)` |
| `0xfffffe000aa17b2c` | `0xfffffe000aa382a8` | `26 → 26` | `1` | `!((mWorkLoop) == nullptr)` |
| `0xfffffe000aa17b94` | `0xfffffe000aa38310` | `26 → 26` | `1` | `!((provider) == nullptr)` |
| `0xfffffe000aa17bfc` | `0xfffffe000aa38378` | `26 → 26` | `1` | `ret = ret == 0 ` |
| `0xfffffe000aa17c64` | `0xfffffe000aa383e0` | `26 → 26` | `1` | `ret = ret == 0 ` |
| … | … | … | … | _27 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 87)</i></summary>

##### `0xfffffe000aa16604` → `0xfffffe000aa36d3c` (285 → 279 instrs)
```diff
  0xfffffe000aa16678: mov x20, x0
- 0xfffffe000aa1667c: cbnz w0, 0xfffffe000aa16a3c
+ 0xfffffe000aa36db4: cbnz w0, 0xfffffe000aa3715c
  0xfffffe000aa166b0: ldr w8, [sp]
- 0xfffffe000aa166b4: mov w9, #0x7472
+ 0xfffffe000aa36dec: mov w9, #0x6168
  0xfffffe000aa166bc: cmp w8, w9
- 0xfffffe000aa166c0: b.gt 0xfffffe000aa16720
- 0xfffffe000aa166c4: mov w9, #0x6b43
+ 0xfffffe000aa36df8: b.le 0xfffffe000aa36e60
+ 0xfffffe000aa36dfc: mov w9, #0x736f
+ 0xfffffe000aa36e00: movk w9, #0x7364, lsl #16
+ 0xfffffe000aa36e04: cmp w8, w9
+ 0xfffffe000aa36e08: b.le 0xfffffe000aa36f0c
+ 0xfffffe000aa36e0c: mov w9, #0x6460
+ 0xfffffe000aa36e10: movk w9, #0x736e, lsl #16
+ 0xfffffe000aa36e14: cmp w8, w9
+ 0xfffffe000aa36e18: b.le 0xfffffe000aa36fcc
+ 0xfffffe000aa36e1c: mov w9, #0x7663
+ 0xfffffe000aa36e20: movk w9, #0x7370, lsl #16
+ 0xfffffe000aa36e24: cmp w8, w9
+ 0xfffffe000aa36e28: b.gt 0xfffffe000aa370ec
+ 0xfffffe000aa36e2c: mov w9, #0x94bc
+ 0xfffffe000aa36e30: movk w9, #0x8c8f, lsl #16
+ 0xfffffe000aa36e34: add w9, w8, w9
+ 0xfffffe000aa36e38: cmp w9, #0xe
+ 0xfffffe000aa36e3c: b.hi 0xfffffe000aa36e54
+ 0xfffffe000aa36e40: mov w10, #0x1
+ 0xfffffe000aa36e44: lsl w9, w10, w9
+ 0xfffffe000aa36e48: mov w10, #0x4801
+ 0xfffffe000aa36e4c: tst w9, w10
+ 0xfffffe000aa36e50: b.ne 0xfffffe000aa3710c
+ 0xfffffe000aa36e54: mov w9, #0x6461
+ 0xfffffe000aa36e58: movk w9, #0x736e, lsl #16
+ 0xfffffe000aa36e5c: b 0xfffffe000aa37104
+ 0xfffffe000aa36e60: mov w9, #0x636a
  0xfffffe000aa166cc: cmp w8, w9
- 0xfffffe000aa166d0: b.gt 0xfffffe000aa1677c
+ 0xfffffe000aa36e6c: b.gt 0xfffffe000aa36ec4
  0xfffffe000aa166dc: cmp w8, w9
- 0xfffffe000aa166e0: b.le 0xfffffe000aa16814
- 0xfffffe000aa166e4: mov w9, #0x7467
- 0xfffffe000aa166e8: movk w9, #0x6578, lsl #16
- 0xfffffe000aa166ec: cmp w8, w9
- 0xfffffe000aa166f0: b.gt 0xfffffe000aa16900
- 0xfffffe000aa166f4: mov w9, #0x7078
- 0xfffffe000aa166f8: movk w9, #0x6164, lsl #16
- 0xfffffe000aa166fc: cmp w8, w9
- 0xfffffe000aa16700: b.eq 0xfffffe000aa169ec
- 0xfffffe000aa16704: mov w9, #0x744f
- 0xfffffe000aa16708: movk w9, #0x616c, lsl #16
- 0xfffffe000aa1670c: cmp w8, w9
- 0xfffffe000aa16710: b.eq 0xfffffe000aa169ec
- 0xfffffe000aa16714: mov w9, #0x6820
- 0xfffffe000aa16718: movk w9, #0x6170, lsl #16
- 0xfffffe000aa1671c: b 0xfffffe000aa169e4
- 0xfffffe000aa16720: mov w9, #0x7268
- 0xfffffe000aa16724: movk w9, #0x7369, lsl #16
- 0xfffffe000aa16728: cmp w8, w9
- 0xfffffe000aa1672c: b.gt 0xfffffe000aa167c8
- 0xfffffe000aa16730: mov w9, #0x7262
- 0xfffffe000aa16734: movk w9, #0x7065, lsl #16
- 0xfffffe000aa16738: cmp w8, w9
- 0xfffffe000aa1673c: b.le 0xfffffe000aa16858
- 0xfffffe000aa16740: mov w9, #0x736f
- 0xfffffe000aa16744: movk w9, #0x7364, lsl #16
- 0xfffffe000aa16748: cmp w8, w9
- 0xfffffe000aa1674c: b.gt 0xfffffe000aa1692c
- 0xfffffe000aa16750: mov w9, #0x7263
- 0xfffffe000aa16754: movk w9, #0x7065, lsl #16
- 0xfffffe000aa16758: cmp w8, w9
- 0xfffffe000aa1675c: b.eq 0xfffffe000aa169ec
- 0xfffffe000aa16760: mov w9, #0x6376
- 0xfffffe000aa16764: movk w9, #0x7265, lsl #16
- 0xfffffe000aa16768: cmp w8, w9
- 0xfffffe000aa1676c: b.eq 0xfffffe000aa169ec
- 0xfffffe000aa16770: mov w9, #0x6641
- 0xfffffe000aa16774: movk w9, #0x7265, lsl #16
- 0xfffffe000aa16778: b 0xfffffe000aa169e4
- 0xfffffe000aa1677c: mov w9, #0x7472
- 0xfffffe000aa16780: movk w9, #0x6870, lsl #16
- 0xfffffe000aa16784: cmp w8, w9
- 0xfffffe000aa16788: b.le 0xfffffe000aa16894
- 0xfffffe000aa1678c: mov w9, #0x6143
- 0xfffffe000aa16790: movk w9, #0x6c70, lsl #16
- 0xfffffe000aa16794: cmp w8, w9
- 0xfffffe000aa16798: b.gt 0xfffffe000aa16958
- 0xfffffe000aa1679c: mov w9, #0x7473
- 0xfffffe000aa167a0: movk w9, #0x6870, lsl #16
- 0xfffffe000aa167a4: cmp w8, w9
- 0xfffffe000aa167a8: b.eq 0xfffffe000aa169ec
- 0xfffffe000aa167ac: mov w9, #0x6920
- 0xfffffe000aa167b0: movk w9, #0x6c61, lsl #16
- 0xfffffe000aa167b4: cmp w8, w9
- 0xfffffe000aa167b8: b.eq 0xfffffe000aa169ec
- 0xfffffe000aa167bc: mov w9, #0x6f70
- 0xfffffe000aa167c0: movk w9, #0x6c6f, lsl #16
- 0xfffffe000aa167c4: b 0xfffffe000aa169e4
- 0xfffffe000aa167c8: mov w9, #0x7663
- 0xfffffe000aa167cc: movk w9, #0x7370, lsl #16
- 0xfffffe000aa167d0: cmp w8, w9
- 0xfffffe000aa167d4: b.gt 0xfffffe000aa168d0
- 0xfffffe000aa167d8: mov w9, #0x6b43
- 0xfffffe000aa167dc: movk w9, #0x7370, lsl #16
- 0xfffffe000aa167e0: cmp w8, w9
- 0xfffffe000aa167e4: b.gt 0xfffffe000aa16984
- 0xfffffe000aa167e8: mov w9, #0x7269
- 0xfffffe000aa167ec: movk w9, #0x7369, lsl #16
- 0xfffffe000aa167f0: cmp w8, w9
- 0xfffffe000aa167f4: b.eq 0xfffffe000aa169ec
- 0xfffffe000aa167f8: mov w9, #0x6c62
- 0xfffffe000aa167fc: movk w9, #0x736c, lsl #16
- 0xfffffe000aa16800: cmp w8, w9
- 0xfffffe000aa16804: b.eq 0xfffffe000aa169ec
- 0xfffffe000aa16808: mov w9, #0x6461
- 0xfffffe000aa1680c: movk w9, #0x736e, lsl #16
- 0xfffffe000aa16810: b 0xfffffe000aa169e4
+ 0xfffffe000aa36e7c: b.gt 0xfffffe000aa36f58
  ... (107 changed ops total, truncated)
```
##### `0xfffffe000aa13a04` → `0xfffffe000aa341a4` (208 → 202 instrs)
```diff
  0xfffffe000aa13a04: bti c
- 0xfffffe000aa13a08: mov w8, #0x7472
+ 0xfffffe000aa341a8: mov w8, #0x6168
  0xfffffe000aa13a10: cmp w1, w8
- 0xfffffe000aa13a14: b.gt 0xfffffe000aa13a74
- 0xfffffe000aa13a18: mov w8, #0x6b43
+ 0xfffffe000aa341b4: b.le 0xfffffe000aa3421c
+ 0xfffffe000aa341b8: mov w8, #0x736f
+ 0xfffffe000aa341bc: movk w8, #0x7364, lsl #16
+ 0xfffffe000aa341c0: cmp w1, w8
+ 0xfffffe000aa341c4: b.le 0xfffffe000aa342c8
+ 0xfffffe000aa341c8: mov w8, #0x6460
+ 0xfffffe000aa341cc: movk w8, #0x736e, lsl #16
+ 0xfffffe000aa341d0: cmp w1, w8
+ 0xfffffe000aa341d4: b.le 0xfffffe000aa34388
+ 0xfffffe000aa341d8: mov w8, #0x7663
+ 0xfffffe000aa341dc: movk w8, #0x7370, lsl #16
+ 0xfffffe000aa341e0: cmp w1, w8
+ 0xfffffe000aa341e4: b.gt 0xfffffe000aa344a8
+ 0xfffffe000aa341e8: mov w8, #0x94bc
+ 0xfffffe000aa341ec: movk w8, #0x8c8f, lsl #16
+ 0xfffffe000aa341f0: add w8, w1, w8
+ 0xfffffe000aa341f4: cmp w8, #0xe
+ 0xfffffe000aa341f8: b.hi 0xfffffe000aa34210
+ 0xfffffe000aa341fc: mov w9, #0x1
+ 0xfffffe000aa34200: lsl w8, w9, w8
+ 0xfffffe000aa34204: mov w9, #0x4801
+ 0xfffffe000aa34208: tst w8, w9
+ 0xfffffe000aa3420c: b.ne 0xfffffe000aa344c8
+ 0xfffffe000aa34210: mov w8, #0x6461
+ 0xfffffe000aa34214: movk w8, #0x736e, lsl #16
+ 0xfffffe000aa34218: b 0xfffffe000aa344c0
+ 0xfffffe000aa3421c: mov w8, #0x636a
  0xfffffe000aa13a20: cmp w1, w8
- 0xfffffe000aa13a24: b.gt 0xfffffe000aa13ad0
+ 0xfffffe000aa34228: b.gt 0xfffffe000aa34280
  0xfffffe000aa13a30: cmp w1, w8
- 0xfffffe000aa13a34: b.le 0xfffffe000aa13b68
- 0xfffffe000aa13a38: mov w8, #0x7467
- 0xfffffe000aa13a3c: movk w8, #0x6578, lsl #16
- 0xfffffe000aa13a40: cmp w1, w8
- 0xfffffe000aa13a44: b.gt 0xfffffe000aa13c54
- 0xfffffe000aa13a48: mov w8, #0x7078
- 0xfffffe000aa13a4c: movk w8, #0x6164, lsl #16
- 0xfffffe000aa13a50: cmp w1, w8
- 0xfffffe000aa13a54: b.eq 0xfffffe000aa13d40
- 0xfffffe000aa13a58: mov w8, #0x744f
- 0xfffffe000aa13a5c: movk w8, #0x616c, lsl #16
- 0xfffffe000aa13a60: cmp w1, w8
- 0xfffffe000aa13a64: b.eq 0xfffffe000aa13d40
- 0xfffffe000aa13a68: mov w8, #0x6820
- 0xfffffe000aa13a6c: movk w8, #0x6170, lsl #16
- 0xfffffe000aa13a70: b 0xfffffe000aa13d38
- 0xfffffe000aa13a74: mov w8, #0x7268
- 0xfffffe000aa13a78: movk w8, #0x7369, lsl #16
- 0xfffffe000aa13a7c: cmp w1, w8
- 0xfffffe000aa13a80: b.gt 0xfffffe000aa13b1c
- 0xfffffe000aa13a84: mov w8, #0x7262
- 0xfffffe000aa13a88: movk w8, #0x7065, lsl #16
- 0xfffffe000aa13a8c: cmp w1, w8
- 0xfffffe000aa13a90: b.le 0xfffffe000aa13bac
- 0xfffffe000aa13a94: mov w8, #0x736f
- 0xfffffe000aa13a98: movk w8, #0x7364, lsl #16
- 0xfffffe000aa13a9c: cmp w1, w8
- 0xfffffe000aa13aa0: b.gt 0xfffffe000aa13c80
- 0xfffffe000aa13aa4: mov w8, #0x7263
- 0xfffffe000aa13aa8: movk w8, #0x7065, lsl #16
- 0xfffffe000aa13aac: cmp w1, w8
- 0xfffffe000aa13ab0: b.eq 0xfffffe000aa13d40
- 0xfffffe000aa13ab4: mov w8, #0x6376
- 0xfffffe000aa13ab8: movk w8, #0x7265, lsl #16
- 0xfffffe000aa13abc: cmp w1, w8
- 0xfffffe000aa13ac0: b.eq 0xfffffe000aa13d40
- 0xfffffe000aa13ac4: mov w8, #0x6641
- 0xfffffe000aa13ac8: movk w8, #0x7265, lsl #16
- 0xfffffe000aa13acc: b 0xfffffe000aa13d38
- 0xfffffe000aa13ad0: mov w8, #0x7472
- 0xfffffe000aa13ad4: movk w8, #0x6870, lsl #16
- 0xfffffe000aa13ad8: cmp w1, w8
- 0xfffffe000aa13adc: b.le 0xfffffe000aa13be8
- 0xfffffe000aa13ae0: mov w8, #0x6143
- 0xfffffe000aa13ae4: movk w8, #0x6c70, lsl #16
- 0xfffffe000aa13ae8: cmp w1, w8
- 0xfffffe000aa13aec: b.gt 0xfffffe000aa13cac
- 0xfffffe000aa13af0: mov w8, #0x7473
- 0xfffffe000aa13af4: movk w8, #0x6870, lsl #16
- 0xfffffe000aa13af8: cmp w1, w8
- 0xfffffe000aa13afc: b.eq 0xfffffe000aa13d40
- 0xfffffe000aa13b00: mov w8, #0x6920
- 0xfffffe000aa13b04: movk w8, #0x6c61, lsl #16
- 0xfffffe000aa13b08: cmp w1, w8
- 0xfffffe000aa13b0c: b.eq 0xfffffe000aa13d40
- 0xfffffe000aa13b10: mov w8, #0x6f70
- 0xfffffe000aa13b14: movk w8, #0x6c6f, lsl #16
- 0xfffffe000aa13b18: b 0xfffffe000aa13d38
- 0xfffffe000aa13b1c: mov w8, #0x7663
- 0xfffffe000aa13b20: movk w8, #0x7370, lsl #16
- 0xfffffe000aa13b24: cmp w1, w8
- 0xfffffe000aa13b28: b.gt 0xfffffe000aa13c24
- 0xfffffe000aa13b2c: mov w8, #0x6b43
- 0xfffffe000aa13b30: movk w8, #0x7370, lsl #16
- 0xfffffe000aa13b34: cmp w1, w8
- 0xfffffe000aa13b38: b.gt 0xfffffe000aa13cd8
- 0xfffffe000aa13b3c: mov w8, #0x7269
- 0xfffffe000aa13b40: movk w8, #0x7369, lsl #16
- 0xfffffe000aa13b44: cmp w1, w8
- 0xfffffe000aa13b48: b.eq 0xfffffe000aa13d40
- 0xfffffe000aa13b4c: mov w8, #0x6c62
- 0xfffffe000aa13b50: movk w8, #0x736c, lsl #16
- 0xfffffe000aa13b54: cmp w1, w8
- 0xfffffe000aa13b58: b.eq 0xfffffe000aa13d40
- 0xfffffe000aa13b5c: mov w8, #0x6461
- 0xfffffe000aa13b60: movk w8, #0x736e, lsl #16
- 0xfffffe000aa13b64: b 0xfffffe000aa13d38
+ 0xfffffe000aa34238: b.gt 0xfffffe000aa34314
  ... (106 changed ops total, truncated)
```
##### `0xfffffe000aa16cbc` → `0xfffffe000aa373b8` (90 → 151 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffe000aa16d30: mov x20, x0
- 0xfffffe000aa16d34: cbnz w0, 0xfffffe000aa16dd0
+ 0xfffffe000aa37430: cbnz w0, 0xfffffe000aa375b8
  0xfffffe000aa16d7c: bl 0xfffffe000aa1838c
+ 0xfffffe000aa3747c: str wzr, [sp, #0x20]
  0xfffffe000aa16d80: add x0, sp, #0x60
- 0xfffffe000aa16d84: add x1, x21, #0x14
+ 0xfffffe000aa37484: add x1, sp, #0x20
  0xfffffe000aa16d88: bl 0xfffffe000aa17768
+ 0xfffffe000aa3748c: ldr w8, [sp, #0x20]
+ 0xfffffe000aa37490: mov w9, #0x4c52
+ 0xfffffe000aa37494: movk w9, #0x6164, lsl #16
+ 0xfffffe000aa37498: cmp w8, w9
+ 0xfffffe000aa3749c: b.gt 0xfffffe000aa374e0
+ 0xfffffe000aa374a0: mov w9, #0x424d
+ 0xfffffe000aa374a4: movk w9, #0x6164, lsl #16
+ 0xfffffe000aa374a8: cmp w8, w9
+ 0xfffffe000aa374ac: b.gt 0xfffffe000aa37524
+ 0xfffffe000aa374b0: mov w9, #0x9cac
+ 0xfffffe000aa374b4: movk w9, #0x9e9c, lsl #16
+ 0xfffffe000aa374b8: add w9, w8, w9
+ 0xfffffe000aa374bc: cmp w9, #0x2
+ 0xfffffe000aa374c0: b.lo 0xfffffe000aa37570
+ 0xfffffe000aa374c4: mov w9, #0x8fac
+ 0xfffffe000aa374c8: movk w9, #0x9e9c, lsl #16
+ 0xfffffe000aa374cc: add w9, w8, w9
+ 0xfffffe000aa374d0: cmp w9, #0x2
+ 0xfffffe000aa374d4: b.lo 0xfffffe000aa37570
+ 0xfffffe000aa374d8: cbz w8, 0xfffffe000aa37570
+ 0xfffffe000aa374dc: b 0xfffffe000aa3760c
+ 0xfffffe000aa374e0: mov w9, #0x7053
+ 0xfffffe000aa374e4: movk w9, #0x616f, lsl #16
+ 0xfffffe000aa374e8: cmp w8, w9
+ 0xfffffe000aa374ec: b.le 0xfffffe000aa3754c
+ 0xfffffe000aa374f0: mov w9, #0x8fac
+ 0xfffffe000aa374f4: movk w9, #0x9e90, lsl #16
+ 0xfffffe000aa374f8: add w9, w8, w9
+ 0xfffffe000aa374fc: cmp w9, #0x2
+ 0xfffffe000aa37500: b.lo 0xfffffe000aa37570
+ 0xfffffe000aa37504: mov w9, #0x8bac
+ 0xfffffe000aa37508: movk w9, #0x96bd, lsl #16
+ 0xfffffe000aa3750c: add w9, w8, w9
+ 0xfffffe000aa37510: cmp w9, #0x2
+ 0xfffffe000aa37514: b.lo 0xfffffe000aa37570
+ 0xfffffe000aa37518: mov w9, #0x5641
+ 0xfffffe000aa3751c: movk w9, #0x6c63, lsl #16
+ 0xfffffe000aa37520: b 0xfffffe000aa37568
+ 0xfffffe000aa37524: mov w9, #0x424e
+ 0xfffffe000aa37528: movk w9, #0x6164, lsl #16
+ 0xfffffe000aa3752c: cmp w8, w9
+ 0xfffffe000aa37530: b.eq 0xfffffe000aa37570
+ 0xfffffe000aa37534: mov w9, #0x4253
+ 0xfffffe000aa37538: movk w9, #0x6164, lsl #16
+ 0xfffffe000aa3753c: cmp w8, w9
+ 0xfffffe000aa37540: b.eq 0xfffffe000aa37570
+ 0xfffffe000aa37544: mov w9, #0x4c4e
+ 0xfffffe000aa37548: b 0xfffffe000aa37564
+ 0xfffffe000aa3754c: mov w9, #0xcdac
+ 0xfffffe000aa37550: movk w9, #0x9e90, lsl #16
+ 0xfffffe000aa37554: add w9, w8, w9
+ 0xfffffe000aa37558: cmp w9, #0x2
+ 0xfffffe000aa3755c: b.lo 0xfffffe000aa37570
+ 0xfffffe000aa37560: mov w9, #0x4c53
+ 0xfffffe000aa37564: movk w9, #0x6164, lsl #16
+ 0xfffffe000aa37568: cmp w8, w9
+ 0xfffffe000aa3756c: b.ne 0xfffffe000aa3760c
+ 0xfffffe000aa37570: str w8, [sp, #0x54]
  ... (61 changed ops total, truncated)
```
##### `0xfffffe000aa17068` → `0xfffffe000aa37834` (89 → 150 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffe000aa170dc: mov x20, x0
- 0xfffffe000aa170e0: cbnz w0, 0xfffffe000aa17178
+ 0xfffffe000aa378ac: cbnz w0, 0xfffffe000aa37a30
  0xfffffe000aa1711c: bl 0xfffffe000aa1838c
+ 0xfffffe000aa378ec: str wzr, [sp, #0x20]
  0xfffffe000aa17120: add x0, sp, #0x50
- 0xfffffe000aa17124: add x1, x21, #0xc
+ 0xfffffe000aa378f4: add x1, sp, #0x20
  0xfffffe000aa17128: bl 0xfffffe000aa17768
+ 0xfffffe000aa378fc: ldr w8, [sp, #0x20]
+ 0xfffffe000aa37900: mov w9, #0x4c52
+ 0xfffffe000aa37904: movk w9, #0x6164, lsl #16
+ 0xfffffe000aa37908: cmp w8, w9
+ 0xfffffe000aa3790c: b.gt 0xfffffe000aa37950
+ 0xfffffe000aa37910: mov w9, #0x424d
+ 0xfffffe000aa37914: movk w9, #0x6164, lsl #16
+ 0xfffffe000aa37918: cmp w8, w9
+ 0xfffffe000aa3791c: b.gt 0xfffffe000aa37994
+ 0xfffffe000aa37920: mov w9, #0x9cac
+ 0xfffffe000aa37924: movk w9, #0x9e9c, lsl #16
+ 0xfffffe000aa37928: add w9, w8, w9
+ 0xfffffe000aa3792c: cmp w9, #0x2
+ 0xfffffe000aa37930: b.lo 0xfffffe000aa379e0
+ 0xfffffe000aa37934: mov w9, #0x8fac
+ 0xfffffe000aa37938: movk w9, #0x9e9c, lsl #16
+ 0xfffffe000aa3793c: add w9, w8, w9
+ 0xfffffe000aa37940: cmp w9, #0x2
+ 0xfffffe000aa37944: b.lo 0xfffffe000aa379e0
+ 0xfffffe000aa37948: cbz w8, 0xfffffe000aa379e0
+ 0xfffffe000aa3794c: b 0xfffffe000aa37a84
+ 0xfffffe000aa37950: mov w9, #0x7053
+ 0xfffffe000aa37954: movk w9, #0x616f, lsl #16
+ 0xfffffe000aa37958: cmp w8, w9
+ 0xfffffe000aa3795c: b.le 0xfffffe000aa379bc
+ 0xfffffe000aa37960: mov w9, #0x8fac
+ 0xfffffe000aa37964: movk w9, #0x9e90, lsl #16
+ 0xfffffe000aa37968: add w9, w8, w9
+ 0xfffffe000aa3796c: cmp w9, #0x2
+ 0xfffffe000aa37970: b.lo 0xfffffe000aa379e0
+ 0xfffffe000aa37974: mov w9, #0x8bac
+ 0xfffffe000aa37978: movk w9, #0x96bd, lsl #16
+ 0xfffffe000aa3797c: add w9, w8, w9
+ 0xfffffe000aa37980: cmp w9, #0x2
+ 0xfffffe000aa37984: b.lo 0xfffffe000aa379e0
+ 0xfffffe000aa37988: mov w9, #0x5641
+ 0xfffffe000aa3798c: movk w9, #0x6c63, lsl #16
+ 0xfffffe000aa37990: b 0xfffffe000aa379d8
+ 0xfffffe000aa37994: mov w9, #0x424e
+ 0xfffffe000aa37998: movk w9, #0x6164, lsl #16
+ 0xfffffe000aa3799c: cmp w8, w9
+ 0xfffffe000aa379a0: b.eq 0xfffffe000aa379e0
+ 0xfffffe000aa379a4: mov w9, #0x4253
+ 0xfffffe000aa379a8: movk w9, #0x6164, lsl #16
+ 0xfffffe000aa379ac: cmp w8, w9
+ 0xfffffe000aa379b0: b.eq 0xfffffe000aa379e0
+ 0xfffffe000aa379b4: mov w9, #0x4c4e
+ 0xfffffe000aa379b8: b 0xfffffe000aa379d4
+ 0xfffffe000aa379bc: mov w9, #0xcdac
+ 0xfffffe000aa379c0: movk w9, #0x9e90, lsl #16
+ 0xfffffe000aa379c4: add w9, w8, w9
+ 0xfffffe000aa379c8: cmp w9, #0x2
+ 0xfffffe000aa379cc: b.lo 0xfffffe000aa379e0
+ 0xfffffe000aa379d0: mov w9, #0x4c53
+ 0xfffffe000aa379d4: movk w9, #0x6164, lsl #16
+ 0xfffffe000aa379d8: cmp w8, w9
+ 0xfffffe000aa379dc: b.ne 0xfffffe000aa37a84
+ 0xfffffe000aa379e0: str w8, [sp, #0x44]
  ... (61 changed ops total, truncated)
```
##### `0xfffffe000aa16a78` → `0xfffffe000aa37198` (145 → 136 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aa16ae4: mov x20, x0
- 0xfffffe000aa16ae8: cbnz w0, 0xfffffe000aa16c48
+ 0xfffffe000aa37208: cbnz w0, 0xfffffe000aa37344
  0xfffffe000aa16b28: cmp w1, w8
- 0xfffffe000aa16b2c: b.gt 0xfffffe000aa16b6c
- 0xfffffe000aa16b30: mov w8, #0x7053
- 0xfffffe000aa16b34: movk w8, #0x6163, lsl #16
- 0xfffffe000aa16b38: cmp w1, w8
- 0xfffffe000aa16b3c: b.le 0xfffffe000aa16bb0
- 0xfffffe000aa16b40: mov w8, #0x4252
+ 0xfffffe000aa3724c: b.gt 0xfffffe000aa37290
+ 0xfffffe000aa37250: mov w8, #0x424d
  0xfffffe000aa16b48: cmp w1, w8
- 0xfffffe000aa16b4c: b.gt 0xfffffe000aa16c04
+ 0xfffffe000aa3725c: b.gt 0xfffffe000aa372d4
+ 0xfffffe000aa37260: mov w8, #0x9cac
+ 0xfffffe000aa37264: movk w8, #0x9e9c, lsl #16
+ 0xfffffe000aa37268: add w8, w1, w8
+ 0xfffffe000aa3726c: cmp w8, #0x2
+ 0xfffffe000aa37270: b.lo 0xfffffe000aa37320
  0xfffffe000aa16b5c: cmp w8, #0x2
- 0xfffffe000aa16b60: b.lo 0xfffffe000aa16c24
- 0xfffffe000aa16b64: mov w8, #0x424e
- 0xfffffe000aa16b68: b 0xfffffe000aa16c18
+ 0xfffffe000aa37284: b.lo 0xfffffe000aa37320
+ 0xfffffe000aa37288: cbz w1, 0xfffffe000aa37320
+ 0xfffffe000aa3728c: b 0xfffffe000aa37398
  0xfffffe000aa16b74: cmp w1, w8
- 0xfffffe000aa16b78: b.le 0xfffffe000aa16bd4
+ 0xfffffe000aa3729c: b.le 0xfffffe000aa372fc
  0xfffffe000aa16b88: cmp w8, #0x2
- 0xfffffe000aa16b8c: b.lo 0xfffffe000aa16c24
+ 0xfffffe000aa372b0: b.lo 0xfffffe000aa37320
  0xfffffe000aa16b9c: cmp w8, #0x2
- 0xfffffe000aa16ba0: b.lo 0xfffffe000aa16c24
+ 0xfffffe000aa372c4: b.lo 0xfffffe000aa37320
  0xfffffe000aa16ba8: movk w8, #0x6c63, lsl #16
- 0xfffffe000aa16bac: b 0xfffffe000aa16c1c
- 0xfffffe000aa16bb0: mov w8, #0x9cac
- 0xfffffe000aa16bb4: movk w8, #0x9e9c, lsl #16
- 0xfffffe000aa16bb8: add w8, w1, w8
- 0xfffffe000aa16bbc: cmp w8, #0x2
- 0xfffffe000aa16bc0: b.lo 0xfffffe000aa16c24
- 0xfffffe000aa16bc4: cbz w1, 0xfffffe000aa16c24
- 0xfffffe000aa16bc8: mov w8, #0x5565
- 0xfffffe000aa16bcc: movk w8, #0x6163, lsl #16
- 0xfffffe000aa16bd0: b 0xfffffe000aa16c1c
+ 0xfffffe000aa372d0: b 0xfffffe000aa37318
+ 0xfffffe000aa372d4: mov w8, #0x424e
+ 0xfffffe000aa372d8: movk w8, #0x6164, lsl #16
+ 0xfffffe000aa372dc: cmp w1, w8
+ 0xfffffe000aa372e0: b.eq 0xfffffe000aa37320
+ 0xfffffe000aa372e4: mov w8, #0x4253
+ 0xfffffe000aa372e8: movk w8, #0x6164, lsl #16
+ 0xfffffe000aa372ec: cmp w1, w8
+ 0xfffffe000aa372f0: b.eq 0xfffffe000aa37320
+ 0xfffffe000aa372f4: mov w8, #0x4c4e
+ 0xfffffe000aa372f8: b 0xfffffe000aa37314
  ... (30 changed ops total, truncated)
```
##### `0xfffffe000aa16e30` → `0xfffffe000aa37620` (142 → 133 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aa16e9c: mov x20, x0
- 0xfffffe000aa16ea0: cbnz w0, 0xfffffe000aa16ff4
+ 0xfffffe000aa37690: cbnz w0, 0xfffffe000aa377c0
  0xfffffe000aa16ed4: cmp w1, w8
- 0xfffffe000aa16ed8: b.gt 0xfffffe000aa16f18
- 0xfffffe000aa16edc: mov w8, #0x7053
- 0xfffffe000aa16ee0: movk w8, #0x6163, lsl #16
- 0xfffffe000aa16ee4: cmp w1, w8
- 0xfffffe000aa16ee8: b.le 0xfffffe000aa16f5c
- 0xfffffe000aa16eec: mov w8, #0x4252
+ 0xfffffe000aa376c8: b.gt 0xfffffe000aa3770c
+ 0xfffffe000aa376cc: mov w8, #0x424d
  0xfffffe000aa16ef4: cmp w1, w8
- 0xfffffe000aa16ef8: b.gt 0xfffffe000aa16fb0
+ 0xfffffe000aa376d8: b.gt 0xfffffe000aa37750
+ 0xfffffe000aa376dc: mov w8, #0x9cac
+ 0xfffffe000aa376e0: movk w8, #0x9e9c, lsl #16
+ 0xfffffe000aa376e4: add w8, w1, w8
+ 0xfffffe000aa376e8: cmp w8, #0x2
+ 0xfffffe000aa376ec: b.lo 0xfffffe000aa3779c
  0xfffffe000aa16f08: cmp w8, #0x2
- 0xfffffe000aa16f0c: b.lo 0xfffffe000aa16fd0
- 0xfffffe000aa16f10: mov w8, #0x424e
- 0xfffffe000aa16f14: b 0xfffffe000aa16fc4
+ 0xfffffe000aa37700: b.lo 0xfffffe000aa3779c
+ 0xfffffe000aa37704: cbz w1, 0xfffffe000aa3779c
+ 0xfffffe000aa37708: b 0xfffffe000aa37814
  0xfffffe000aa16f20: cmp w1, w8
- 0xfffffe000aa16f24: b.le 0xfffffe000aa16f80
+ 0xfffffe000aa37718: b.le 0xfffffe000aa37778
  0xfffffe000aa16f34: cmp w8, #0x2
- 0xfffffe000aa16f38: b.lo 0xfffffe000aa16fd0
+ 0xfffffe000aa3772c: b.lo 0xfffffe000aa3779c
  0xfffffe000aa16f48: cmp w8, #0x2
- 0xfffffe000aa16f4c: b.lo 0xfffffe000aa16fd0
+ 0xfffffe000aa37740: b.lo 0xfffffe000aa3779c
  0xfffffe000aa16f54: movk w8, #0x6c63, lsl #16
- 0xfffffe000aa16f58: b 0xfffffe000aa16fc8
- 0xfffffe000aa16f5c: mov w8, #0x9cac
- 0xfffffe000aa16f60: movk w8, #0x9e9c, lsl #16
- 0xfffffe000aa16f64: add w8, w1, w8
- 0xfffffe000aa16f68: cmp w8, #0x2
- 0xfffffe000aa16f6c: b.lo 0xfffffe000aa16fd0
- 0xfffffe000aa16f70: cbz w1, 0xfffffe000aa16fd0
- 0xfffffe000aa16f74: mov w8, #0x5565
- 0xfffffe000aa16f78: movk w8, #0x6163, lsl #16
- 0xfffffe000aa16f7c: b 0xfffffe000aa16fc8
+ 0xfffffe000aa3774c: b 0xfffffe000aa37794
+ 0xfffffe000aa37750: mov w8, #0x424e
+ 0xfffffe000aa37754: movk w8, #0x6164, lsl #16
+ 0xfffffe000aa37758: cmp w1, w8
+ 0xfffffe000aa3775c: b.eq 0xfffffe000aa3779c
+ 0xfffffe000aa37760: mov w8, #0x4253
+ 0xfffffe000aa37764: movk w8, #0x6164, lsl #16
+ 0xfffffe000aa37768: cmp w1, w8
+ 0xfffffe000aa3776c: b.eq 0xfffffe000aa3779c
+ 0xfffffe000aa37770: mov w8, #0x4c4e
+ 0xfffffe000aa37774: b 0xfffffe000aa37790
  ... (30 changed ops total, truncated)
```
##### `0xfffffe000aa145d8` → `0xfffffe000aa34d60` (407 → 401 instrs)
```diff
  0xfffffe000aa14624: cmp x8, x9
- 0xfffffe000aa14628: b.eq 0xfffffe000aa147ac
+ 0xfffffe000aa34db0: b.eq 0xfffffe000aa34f3c
  0xfffffe000aa1463c: cmp x8, x9
- 0xfffffe000aa14640: b.eq 0xfffffe000aa146f8
+ 0xfffffe000aa34dc8: b.eq 0xfffffe000aa34e88
  0xfffffe000aa14654: cmp x8, x9
- 0xfffffe000aa14658: b.ne 0xfffffe000aa14c08
+ 0xfffffe000aa34de0: b.ne 0xfffffe000aa35378
  0xfffffe000aa14688: ldur w21, [x29, #-0x60]
- 0xfffffe000aa1468c: mov w8, #0x7472
+ 0xfffffe000aa34e14: mov w8, #0x6168
  0xfffffe000aa14694: cmp w21, w8
- 0xfffffe000aa14698: b.gt 0xfffffe000aa14860
- 0xfffffe000aa1469c: mov w8, #0x6b43
- 0xfffffe000aa146a0: movk w8, #0x666c, lsl #16
+ 0xfffffe000aa34e20: b.le 0xfffffe000aa34ff0
+ 0xfffffe000aa34e24: mov w8, #0x736f
+ 0xfffffe000aa34e28: movk w8, #0x7364, lsl #16
  0xfffffe000aa146a4: cmp w21, w8
- 0xfffffe000aa146a8: b.gt 0xfffffe000aa148bc
- 0xfffffe000aa146ac: mov w8, #0x7077
- 0xfffffe000aa146b0: movk w8, #0x6164, lsl #16
+ 0xfffffe000aa34e30: b.le 0xfffffe000aa3509c
+ 0xfffffe000aa34e34: mov w8, #0x6460
+ 0xfffffe000aa34e38: movk w8, #0x736e, lsl #16
  0xfffffe000aa146b4: cmp w21, w8
- 0xfffffe000aa146b8: b.le 0xfffffe000aa14954
- 0xfffffe000aa146bc: mov w8, #0x7467
- 0xfffffe000aa146c0: movk w8, #0x6578, lsl #16
+ 0xfffffe000aa34e40: b.le 0xfffffe000aa3515c
+ 0xfffffe000aa34e44: mov w8, #0x7663
+ 0xfffffe000aa34e48: movk w8, #0x7370, lsl #16
  0xfffffe000aa146c4: cmp w21, w8
- 0xfffffe000aa146c8: b.gt 0xfffffe000aa14a40
- 0xfffffe000aa146cc: mov w8, #0x7078
- 0xfffffe000aa146d0: movk w8, #0x6164, lsl #16
- 0xfffffe000aa146d4: cmp w21, w8
- 0xfffffe000aa146d8: b.eq 0xfffffe000aa14b2c
- 0xfffffe000aa146dc: mov w8, #0x744f
- 0xfffffe000aa146e0: movk w8, #0x616c, lsl #16
- 0xfffffe000aa146e4: cmp w21, w8
- 0xfffffe000aa146e8: b.eq 0xfffffe000aa14b2c
- 0xfffffe000aa146ec: mov w8, #0x6820
- 0xfffffe000aa146f0: movk w8, #0x6170, lsl #16
- 0xfffffe000aa146f4: b 0xfffffe000aa14b24
+ 0xfffffe000aa34e50: b.gt 0xfffffe000aa3527c
+ 0xfffffe000aa34e54: mov w8, #0x94bc
+ 0xfffffe000aa34e58: movk w8, #0x8c8f, lsl #16
+ 0xfffffe000aa34e5c: add w8, w21, w8
+ 0xfffffe000aa34e60: cmp w8, #0xe
+ 0xfffffe000aa34e64: b.hi 0xfffffe000aa34e7c
+ 0xfffffe000aa34e68: mov w9, #0x1
+ 0xfffffe000aa34e6c: lsl w8, w9, w8
+ 0xfffffe000aa34e70: mov w9, #0x4801
+ 0xfffffe000aa34e74: tst w8, w9
+ 0xfffffe000aa34e78: b.ne 0xfffffe000aa3529c
+ 0xfffffe000aa34e7c: mov w8, #0x6461
+ 0xfffffe000aa34e80: movk w8, #0x736e, lsl #16
+ 0xfffffe000aa34e84: b 0xfffffe000aa35294
  ... (27 changed ops total, truncated)
```
##### `0xfffffe000aa159b0` → `0xfffffe000aa36120` (151 → 144 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aa15a1c: mov x20, x0
- 0xfffffe000aa15a20: cbnz w0, 0xfffffe000aa15ba8
+ 0xfffffe000aa36190: cbnz w0, 0xfffffe000aa362fc
  0xfffffe000aa15a78: cmp w1, w8
- 0xfffffe000aa15a7c: b.ne 0xfffffe000aa15bdc
+ 0xfffffe000aa361ec: b.ne 0xfffffe000aa36338
  0xfffffe000aa15b2c: cmp w1, w8
- 0xfffffe000aa15b30: b.ne 0xfffffe000aa15bec
+ 0xfffffe000aa362a0: b.ne 0xfffffe000aa36340
  0xfffffe000aa15b3c: ldr w1, [x19, #0x8]
- 0xfffffe000aa15b40: mov w8, #0x5041
- 0xfffffe000aa15b44: movk w8, #0x6961, lsl #16
- 0xfffffe000aa15b48: cmp w1, w8
- 0xfffffe000aa15b4c: b.gt 0xfffffe000aa15b6c
  0xfffffe000aa15b58: cmp w1, w8
- 0xfffffe000aa15b5c: b.eq 0xfffffe000aa15b8c
- 0xfffffe000aa15b60: mov w8, #0x4d41
- 0xfffffe000aa15b64: movk w8, #0x6961, lsl #16
- 0xfffffe000aa15b68: b 0xfffffe000aa15b84
+ 0xfffffe000aa362bc: b.eq 0xfffffe000aa362e0
  0xfffffe000aa15b84: cmp w1, w8
- 0xfffffe000aa15b88: b.ne 0xfffffe000aa15be4
+ 0xfffffe000aa362dc: b.ne 0xfffffe000aa36330
  0xfffffe000aa15bd0: add sp, sp, #0x120
- 0xfffffe000aa15bd4: retabsppc 0xfffffe000aa159b4
+ 0xfffffe000aa36328: retabsppc 0xfffffe000aa36124
  0xfffffe000aa15bd8: bl 0xfffffe000aa181dc
- 0xfffffe000aa15bdc: mov w8, #0xa87
+ 0xfffffe000aa36330: mov w8, #0xb76
  0xfffffe000aa15be0: b 0xfffffe000aa15bf0
- 0xfffffe000aa15be4: mov w8, #0xb9a
+ 0xfffffe000aa36338: mov w8, #0xa66
  0xfffffe000aa15be8: b 0xfffffe000aa15bf0
- 0xfffffe000aa15bec: mov w8, #0xb04
+ 0xfffffe000aa36340: mov w8, #0xae3
```
##### `0xfffffe000aa15c0c` → `0xfffffe000aa36360` (170 → 163 instrs)
```diff
  0xfffffe000aa15c80: mov x20, x0
- 0xfffffe000aa15c84: cbnz w0, 0xfffffe000aa15e68
+ 0xfffffe000aa363d8: cbnz w0, 0xfffffe000aa365a0
  0xfffffe000aa15cfc: cmp w8, w9
- 0xfffffe000aa15d00: b.ne 0xfffffe000aa15e9c
+ 0xfffffe000aa36454: b.ne 0xfffffe000aa365dc
  0xfffffe000aa15dbc: cmp w8, w9
- 0xfffffe000aa15dc0: b.ne 0xfffffe000aa15eac
+ 0xfffffe000aa36514: b.ne 0xfffffe000aa365e4
  0xfffffe000aa15dd8: ldr w8, [sp]
- 0xfffffe000aa15ddc: mov w9, #0x5041
- 0xfffffe000aa15de0: movk w9, #0x6961, lsl #16
- 0xfffffe000aa15de4: cmp w8, w9
- 0xfffffe000aa15de8: b.gt 0xfffffe000aa15e08
  0xfffffe000aa15df4: cmp w8, w9
- 0xfffffe000aa15df8: b.eq 0xfffffe000aa15e28
- 0xfffffe000aa15dfc: mov w9, #0x4d41
- 0xfffffe000aa15e00: movk w9, #0x6961, lsl #16
- 0xfffffe000aa15e04: b 0xfffffe000aa15e20
+ 0xfffffe000aa3653c: b.eq 0xfffffe000aa36560
  0xfffffe000aa15e20: cmp w8, w9
- 0xfffffe000aa15e24: b.ne 0xfffffe000aa15ea4
+ 0xfffffe000aa3655c: b.ne 0xfffffe000aa365d4
  0xfffffe000aa15e90: add sp, sp, #0x140
- 0xfffffe000aa15e94: retabsppc 0xfffffe000aa15c10
+ 0xfffffe000aa365cc: retabsppc 0xfffffe000aa36364
```
##### `0xfffffe000aa14408` → `0xfffffe000aa34b90` (22 → 22 instrs)
```diff
  0xfffffe000aa14420: mov x19, x0
- 0xfffffe000aa14424: mov x1, #0xd12d
- 0xfffffe000aa14428: movk x1, #0x5e1c, lsl #16
- 0xfffffe000aa1442c: movk x1, #0x9c2b, lsl #32
- 0xfffffe000aa14430: movk x1, #0xfcc, lsl #48
+ 0xfffffe000aa34bac: mov x1, #0x20f2
+ 0xfffffe000aa34bb0: movk x1, #0x352e, lsl #16
+ 0xfffffe000aa34bb4: movk x1, #0x2a5e, lsl #32
+ 0xfffffe000aa34bb8: movk x1, #0xad89, lsl #48
  0xfffffe000aa14458: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa1445c: retabsppc 0xfffffe000aa1440c
+ 0xfffffe000aa34be4: retabsppc 0xfffffe000aa34b94
```
##### `0xfffffe000aa14460` → `0xfffffe000aa34be8` (29 → 29 instrs)
```diff
  0xfffffe000aa14484: mov x20, x0
- 0xfffffe000aa14488: mov x1, #0xd12d
- 0xfffffe000aa1448c: movk x1, #0x5e1c, lsl #16
- 0xfffffe000aa14490: movk x1, #0x9c2b, lsl #32
- 0xfffffe000aa14494: movk x1, #0xfcc, lsl #48
+ 0xfffffe000aa34c10: mov x1, #0x20f2
+ 0xfffffe000aa34c14: movk x1, #0x352e, lsl #16
+ 0xfffffe000aa34c18: movk x1, #0x2a5e, lsl #32
+ 0xfffffe000aa34c1c: movk x1, #0xad89, lsl #48
  0xfffffe000aa144cc: ldp x22, x21, [sp], #0x30
- 0xfffffe000aa144d0: retabsppc 0xfffffe000aa14464
+ 0xfffffe000aa34c58: retabsppc 0xfffffe000aa34bec
```
##### `0xfffffe000aa1451c` → `0xfffffe000aa34ca4` (47 → 47 instrs)
```diff
  0xfffffe000aa14540: mov x21, x0
- 0xfffffe000aa14544: mov x1, #0xd12d
- 0xfffffe000aa14548: movk x1, #0x5e1c, lsl #16
- 0xfffffe000aa1454c: movk x1, #0x9c2b, lsl #32
- 0xfffffe000aa14550: movk x1, #0xfcc, lsl #48
+ 0xfffffe000aa34ccc: mov x1, #0x20f2
+ 0xfffffe000aa34cd0: movk x1, #0x352e, lsl #16
+ 0xfffffe000aa34cd4: movk x1, #0x2a5e, lsl #32
+ 0xfffffe000aa34cd8: movk x1, #0xad89, lsl #48
  0xfffffe000aa145d0: add sp, sp, #0x60
- 0xfffffe000aa145d4: retabsppc 0xfffffe000aa14520
+ 0xfffffe000aa34d5c: retabsppc 0xfffffe000aa34ca8
```
##### `0xfffffe000aa15418` → `0xfffffe000aa35b88` (139 → 139 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aa155d8: add sp, sp, #0x120
- 0xfffffe000aa155dc: retabsppc 0xfffffe000aa1541c
+ 0xfffffe000aa35d4c: retabsppc 0xfffffe000aa35b8c
  0xfffffe000aa155e0: bl 0xfffffe000aa181dc
- 0xfffffe000aa155e4: mov w9, #0x919
+ 0xfffffe000aa35d54: mov w9, #0x8f8
  0xfffffe000aa155f8: b 0xfffffe000aa15638
- 0xfffffe000aa155fc: mov w9, #0x961
+ 0xfffffe000aa35d6c: mov w9, #0x940
  0xfffffe000aa15618: bl 0xfffffe000aa1821c
- 0xfffffe000aa1561c: mov w8, #0x8bc
+ 0xfffffe000aa35d8c: mov w8, #0x89b
  0xfffffe000aa15620: b 0xfffffe000aa15628
- 0xfffffe000aa15624: mov w8, #0x831
+ 0xfffffe000aa35d94: mov w8, #0x810
```
##### `0xfffffe000aa1743c` → `0xfffffe000aa37cfc` (102 → 102 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aa17568: add sp, sp, #0x50
- 0xfffffe000aa1756c: autibsppc 0xfffffe000aa17440
+ 0xfffffe000aa37e2c: autibsppc 0xfffffe000aa37d00
  0xfffffe000aa17570: b 0xfffffe000aa183fc
- 0xfffffe000aa17574: mov w9, #0x919
+ 0xfffffe000aa37e34: mov w9, #0x8f8
  0xfffffe000aa17588: b 0xfffffe000aa175c8
- 0xfffffe000aa1758c: mov w9, #0x961
+ 0xfffffe000aa37e4c: mov w9, #0x940
  0xfffffe000aa175a8: bl 0xfffffe000aa1821c
- 0xfffffe000aa175ac: mov w8, #0x8bc
+ 0xfffffe000aa37e6c: mov w8, #0x89b
  0xfffffe000aa175b0: b 0xfffffe000aa175b8
- 0xfffffe000aa175b4: mov w8, #0x831
+ 0xfffffe000aa37e74: mov w8, #0x810
```
##### `0xfffffe000aa15644` → `0xfffffe000aa35db4` (152 → 152 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffe000aa15860: add sp, sp, #0x130
- 0xfffffe000aa15864: retabsppc 0xfffffe000aa15648
+ 0xfffffe000aa35fd4: retabsppc 0xfffffe000aa35db8
  0xfffffe000aa15870: bl 0xfffffe000aa17f7c
- 0xfffffe000aa15874: mov w9, #0x979
+ 0xfffffe000aa35fe4: mov w9, #0x958
```
##### `0xfffffe000aa16214` → `0xfffffe000aa3694c` (93 → 93 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aa1635c: add sp, sp, #0x120
- 0xfffffe000aa16360: retabsppc 0xfffffe000aa16218
+ 0xfffffe000aa36a98: retabsppc 0xfffffe000aa36950
  0xfffffe000aa16364: bl 0xfffffe000aa181dc
- 0xfffffe000aa16368: mov w8, #0xe53
+ 0xfffffe000aa36aa0: mov w8, #0xe27
```
##### `0xfffffe000aa175d4` → `0xfffffe000aa37e94` (101 → 101 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffe000aa17728: add sp, sp, #0x60
- 0xfffffe000aa1772c: retabsppc 0xfffffe000aa175d8
+ 0xfffffe000aa37fec: retabsppc 0xfffffe000aa37e98
  0xfffffe000aa17734: bl 0xfffffe000aa17f7c
- 0xfffffe000aa17738: mov w9, #0x979
+ 0xfffffe000aa37ff8: mov w9, #0x958
```
##### `0xfffffe000aa125c0` → `0xfffffe000aa32d60` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000aa12604: ldp x29, x30, [sp], #0x10
- 0xfffffe000aa12608: retabsppc 0xfffffe000aa125c4
+ 0xfffffe000aa32da8: retabsppc 0xfffffe000aa32d64
```
##### `0xfffffe000aa12614` → `0xfffffe000aa32db4` (15 → 15 instrs)
```diff
  0xfffffe000aa12648: ldp x29, x30, [sp], #0x10
- 0xfffffe000aa1264c: retabsppc 0xfffffe000aa12618
+ 0xfffffe000aa32dec: retabsppc 0xfffffe000aa32db8
```
##### `0xfffffe000aa12650` → `0xfffffe000aa32df0` (15 → 15 instrs)
```diff
  0xfffffe000aa12684: ldp x29, x30, [sp], #0x10
- 0xfffffe000aa12688: retabsppc 0xfffffe000aa12654
+ 0xfffffe000aa32e28: retabsppc 0xfffffe000aa32df4
```
##### `0xfffffe000aa1268c` → `0xfffffe000aa32e2c` (38 → 38 instrs)
```diff
  0xfffffe000aa12718: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa1271c: autibsppc 0xfffffe000aa12690
+ 0xfffffe000aa32ebc: autibsppc 0xfffffe000aa32e30
```
##### `0xfffffe000aa12724` → `0xfffffe000aa32ec4` (38 → 38 instrs)
```diff
  0xfffffe000aa127b0: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa127b4: autibsppc 0xfffffe000aa12728
+ 0xfffffe000aa32f54: autibsppc 0xfffffe000aa32ec8
```
##### `0xfffffe000aa127bc` → `0xfffffe000aa32f5c` (15 → 15 instrs)
```diff
  0xfffffe000aa127ec: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa127f0: autibsppc 0xfffffe000aa127c0
+ 0xfffffe000aa32f90: autibsppc 0xfffffe000aa32f60
```
##### `0xfffffe000aa12820` → `0xfffffe000aa32fc0` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000aa12864: ldp x29, x30, [sp], #0x10
- 0xfffffe000aa12868: retabsppc 0xfffffe000aa12824
+ 0xfffffe000aa33008: retabsppc 0xfffffe000aa32fc4
```
##### `0xfffffe000aa1286c` → `0xfffffe000aa3300c` (28 → 28 instrs)
```diff
  0xfffffe000aa128d4: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa128d8: retabsppc 0xfffffe000aa12870
+ 0xfffffe000aa33078: retabsppc 0xfffffe000aa33010
```
##### `0xfffffe000aa128f0` → `0xfffffe000aa33090` (24 → 24 instrs)
```diff
  0xfffffe000aa12948: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa1294c: retabsppc 0xfffffe000aa128f4
+ 0xfffffe000aa330ec: retabsppc 0xfffffe000aa33094
```
##### `0xfffffe000aa12950` → `0xfffffe000aa330f0` (24 → 24 instrs)
```diff
  0xfffffe000aa129a8: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa129ac: retabsppc 0xfffffe000aa12954
+ 0xfffffe000aa3314c: retabsppc 0xfffffe000aa330f4
```
##### `0xfffffe000aa129b0` → `0xfffffe000aa33150` (156 → 156 instrs)
```diff
  0xfffffe000aa12c18: add sp, sp, #0x40
- 0xfffffe000aa12c1c: retabsppc 0xfffffe000aa129b4
+ 0xfffffe000aa333bc: retabsppc 0xfffffe000aa33154
```
##### `0xfffffe000aa12c20` → `0xfffffe000aa333c0` (56 → 56 instrs)
```diff
  0xfffffe000aa12cf8: add sp, sp, #0xa0
- 0xfffffe000aa12cfc: retabsppc 0xfffffe000aa12c24
+ 0xfffffe000aa3349c: retabsppc 0xfffffe000aa333c4
```
##### `0xfffffe000aa12d00` → `0xfffffe000aa334a0` (106 → 106 instrs)
```diff
  0xfffffe000aa12e78: add sp, sp, #0x70
- 0xfffffe000aa12e7c: retabsppc 0xfffffe000aa12d04
+ 0xfffffe000aa3361c: retabsppc 0xfffffe000aa334a4
```
##### `0xfffffe000aa12ea8` → `0xfffffe000aa33648` (21 → 21 instrs)
```diff
  0xfffffe000aa12ef4: add sp, sp, #0x30
- 0xfffffe000aa12ef8: retabsppc 0xfffffe000aa12eac
+ 0xfffffe000aa33698: retabsppc 0xfffffe000aa3364c
```
##### `0xfffffe000aa12f20` → `0xfffffe000aa336c0` (21 → 21 instrs)
```diff
  0xfffffe000aa12f6c: add sp, sp, #0x30
- 0xfffffe000aa12f70: retabsppc 0xfffffe000aa12f24
+ 0xfffffe000aa33710: retabsppc 0xfffffe000aa336c4
```
##### `0xfffffe000aa12f74` → `0xfffffe000aa33714` (18 → 18 instrs)
```diff
  0xfffffe000aa12fb0: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa12fb4: autibsppc 0xfffffe000aa12f78
+ 0xfffffe000aa33754: autibsppc 0xfffffe000aa33718
```
##### `0xfffffe000aa12fbc` → `0xfffffe000aa3375c` (15 → 15 instrs)
```diff
  0xfffffe000aa12fec: ldp x20, x19, [sp], #0x20
- 0xfffffe000aa12ff0: autibsppc 0xfffffe000aa12fc0
+ 0xfffffe000aa33790: autibsppc 0xfffffe000aa33760
```
##### `0xfffffe000aa13000` → `0xfffffe000aa337a0` (21 → 21 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000aa1304c: ldp x29, x30, [sp], #0x10
- 0xfffffe000aa13050: retabsppc 0xfffffe000aa13004
+ 0xfffffe000aa337f0: retabsppc 0xfffffe000aa337a4
```
##### `0xfffffe000aa13064` → `0xfffffe000aa33804` (7 → 7 instrs — refs: '/Library/Caches/com.apple.xbs/FC30A6DA-7908-478A-BB11-968B80', '/Library/Caches/com.apple.xbs/E09B40F7-0D75-4ECD-B640-2994AC')
```diff
  0xfffffe000aa13068: adrp x8, 0xfffffe0007db3000
- 0xfffffe000aa1306c: add x8, x8, #0x20a
+ 0xfffffe000aa3380c: add x8, x8, #0x20a
```
##### `0xfffffe000aa130b0` → `0xfffffe000aa33850` (51 → 51 instrs)
```diff
  0xfffffe000aa13170: add sp, sp, #0xf0
- 0xfffffe000aa13174: retabsppc 0xfffffe000aa130b4
+ 0xfffffe000aa33914: retabsppc 0xfffffe000aa33854
```
##### `0xfffffe000aa1317c` → `0xfffffe000aa3391c` (65 → 65 instrs)
```diff
  0xfffffe000aa13274: add sp, sp, #0x110
- 0xfffffe000aa13278: retabsppc 0xfffffe000aa13180
+ 0xfffffe000aa33a18: retabsppc 0xfffffe000aa33920
```
##### `0xfffffe000aa1366c` → `0xfffffe000aa33e0c` (230 → 230 instrs)
```diff
  0xfffffe000aa139f4: add sp, sp, #0x150
- 0xfffffe000aa139f8: retabsppc 0xfffffe000aa13670
+ 0xfffffe000aa34198: retabsppc 0xfffffe000aa33e10
```
##### `0xfffffe000aa13d44` → `0xfffffe000aa344cc` (13 → 13 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000aa13d54: mov w8, w1
- 0xfffffe000aa13d58: mov w9, #0x33f
+ 0xfffffe000aa344e0: mov w9, #0x336
```
</details>

#### Removed Functions (1)

| Old VA | Instrs | Referenced Strings |
| :--- | ---: | :--- |
| `0xfffffe000aa17768` | `81` | — |

## `com.apple.driver.IODARTFamily` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe00079d32b0` → `0xfffffe00079de200`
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
| `0xfffffe000a104770` | `0xfffffe000a120ec0` | `280 → 280` | `7` | — |
| `0xfffffe000a10f484` | `0xfffffe000a12bbd4` | `375 → 375` | `4` | `callPlatformFunction`, `IODARTMapper`, `(%s) %s::%s: passed object %p is not IODARTVMAllocator\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a105610` | `0xfffffe000a121d60` | `30 → 30` | `2` | — |
| `0xfffffe000a10a640` | `0xfffffe000a126d90` | `95 → 95` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a10abf4` | `0xfffffe000a127344` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a10ac78` | `0xfffffe000a1273c8` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a10b184` | `0xfffffe000a1278d4` | `78 → 78` | `2` | `_iomdCacheReclaimStop`, `IODARTMapper`, `(%s) %s::%s: result=%d,_reclaimScheduled=%d\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a10d740` | `0xfffffe000a129e90` | `112 → 112` | `2` | `_iovmFree`, `IODARTMapper`, `(%s) %s::%s: free request at 0x%08x has different number of clie…`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a113c64` | `0xfffffe000a1303b4` | `388 → 388` | `2` | `retrieveVMLimits`, `externalMethod`, `IODARTMapperClient`, `(%s) %s::%s: GetAllocations: no structure or descriptor\n` |
| `0xfffffe000a1025f0` | `0xfffffe000a11ed40` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a102644` | `0xfffffe000a11ed94` | `17 → 17` | `1` | `dead-mappings` |
| `0xfffffe000a1026a0` | `0xfffffe000a11edf0` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a102724` | `0xfffffe000a11ee74` | `367 → 367` | `1` | `dart-options`, `smmu-options`, `manual-availability`, `relaxed-rw-protections`, +12 more |
| `0xfffffe000a102ce0` | `0xfffffe000a11f430` | `31 → 31` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a102d5c` | `0xfffffe000a11f4ac` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a102ec0` | `0xfffffe000a11f610` | `45 → 45` | `1` | — |
| `0xfffffe000a102f74` | `0xfffffe000a11f6c4` | `13 → 13` | `1` | — |
| `0xfffffe000a102fc4` | `0xfffffe000a11f714` | `39 → 39` | `1` | — |
| `0xfffffe000a103060` | `0xfffffe000a11f7b0` | `60 → 60` | `1` | — |
| `0xfffffe000a103150` | `0xfffffe000a11f8a0` | `39 → 39` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a10321c` | `0xfffffe000a11f96c` | `209 → 209` | `1` | `pt-region-%d`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a103560` | `0xfffffe000a11fcb0` | `83 → 83` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a1036ac` | `0xfffffe000a11fdfc` | `77 → 77` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a1037e0` | `0xfffffe000a11ff30` | `109 → 109` | `1` | `%s(%d): L%u(%d) page table @ %p:\n`, `  %016llx`, `%s L%u(%d): %04X:`, `%s\n` |
| `0xfffffe000a103994` | `0xfffffe000a1200e4` | `50 → 50` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a103a5c` | `0xfffffe000a1201ac` | `648 → 648` | `1` | `real-time`, `l%u-tt-%u`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, +3 more |
| `0xfffffe000a1044c8` | `0xfffffe000a120c18` | `57 → 57` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a1045f8` | `0xfffffe000a120d48` | `43 → 43` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a1046c8` | `0xfffffe000a120e18` | `42 → 42` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a104bd0` | `0xfffffe000a121320` | `40 → 40` | `1` | — |
| `0xfffffe000a104c88` | `0xfffffe000a1213d8` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a104dec` | `0xfffffe000a12153c` | `171 → 171` | `1` | `_errorHandlerUnregister`, `IODART`, `(%s) %s::%s: client_function=%p,%p clientObject=%p,%p clientOpti…`, `/IODART.cpp`, +1 more |
| `0xfffffe000a1050d4` | `0xfffffe000a121824` | `13 → 13` | `1` | — |
| `0xfffffe000a105108` | `0xfffffe000a121858` | `19 → 19` | `1` | — |
| `0xfffffe000a1051dc` | `0xfffffe000a12192c` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a105230` | `0xfffffe000a121980` | `14 → 14` | `1` | — |
| `0xfffffe000a105268` | `0xfffffe000a1219b8` | `14 → 14` | `1` | — |
| `0xfffffe000a1052b0` | `0xfffffe000a121a00` | `15 → 15` | `1` | — |
| `0xfffffe000a105314` | `0xfffffe000a121a64` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a105360` | `0xfffffe000a121ab0` | `27 → 27` | `1` | — |
| `0xfffffe000a1053e0` | `0xfffffe000a121b30` | `23 → 23` | `1` | — |
| `0xfffffe000a10543c` | `0xfffffe000a121b8c` | `23 → 23` | `1` | — |
| `0xfffffe000a105498` | `0xfffffe000a121be8` | `27 → 27` | `1` | — |
| `0xfffffe000a105504` | `0xfffffe000a121c54` | `45 → 45` | `1` | — |
| `0xfffffe000a1055b8` | `0xfffffe000a121d08` | `22 → 22` | `1` | — |
| `0xfffffe000a105758` | `0xfffffe000a121ea8` | `38 → 38` | `1` | `IODART`, `IODARTMapperNub` |
| `0xfffffe000a1057f0` | `0xfffffe000a121f40` | `12 → 12` | `1` | — |
| `0xfffffe000a10583c` | `0xfffffe000a121f8c` | `19 → 19` | `1` | `IODARTClient` |
| `0xfffffe000a105890` | `0xfffffe000a121fe0` | `14 → 14` | `1` | — |
| `0xfffffe000a1058c8` | `0xfffffe000a122018` | `14 → 14` | `1` | — |
| `0xfffffe000a105910` | `0xfffffe000a122060` | `15 → 15` | `1` | — |
| `0xfffffe000a105974` | `0xfffffe000a1220c4` | `19 → 19` | `1` | `IODARTClient` |
| `0xfffffe000a1059c0` | `0xfffffe000a122110` | `27 → 27` | `1` | — |
| `0xfffffe000a105a40` | `0xfffffe000a122190` | `23 → 23` | `1` | — |
| `0xfffffe000a105a9c` | `0xfffffe000a1221ec` | `23 → 23` | `1` | — |
| `0xfffffe000a105b00` | `0xfffffe000a122250` | `33 → 33` | `1` | — |
| `0xfffffe000a105b84` | `0xfffffe000a1222d4` | `77 → 77` | `1` | `destroyMapper` |
| `0xfffffe000a105cb8` | `0xfffffe000a122408` | `32 → 32` | `1` | — |
| `0xfffffe000a105d38` | `0xfffffe000a122488` | `96 → 96` | `1` | `_mapClientBuffer`, `IODARTClient`, `(%s) %s::%s: descriptor map failed\n`, `/IODARTClient.cpp`, +1 more |
| `0xfffffe000a105eb8` | `0xfffffe000a122608` | `62 → 62` | `1` | — |
| … | … | … | … | _154 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 214)</i></summary>

##### `0xfffffe000a104770` → `0xfffffe000a120ec0` (280 → 280 instrs)
```diff
  0xfffffe000a10481c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a104820: autibsppc 0xfffffe000a104774
+ 0xfffffe000a120f70: autibsppc 0xfffffe000a120ec4
  0xfffffe000a104868: ldp x26, x25, [sp], #0x50
- 0xfffffe000a10486c: autibsppc 0xfffffe000a104774
+ 0xfffffe000a120fbc: autibsppc 0xfffffe000a120ec4
  0xfffffe000a1048a0: ldp x26, x25, [sp], #0x50
- 0xfffffe000a1048a4: retabsppc 0xfffffe000a104774
+ 0xfffffe000a120ff4: retabsppc 0xfffffe000a120ec4
  0xfffffe000a10498c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a104990: autibsppc 0xfffffe000a104774
+ 0xfffffe000a1210e0: autibsppc 0xfffffe000a120ec4
  0xfffffe000a104a60: ldp x26, x25, [sp], #0x50
- 0xfffffe000a104a64: autibsppc 0xfffffe000a104774
+ 0xfffffe000a1211b4: autibsppc 0xfffffe000a120ec4
  0xfffffe000a104b08: ldp x26, x25, [sp], #0x50
- 0xfffffe000a104b0c: autibsppc 0xfffffe000a104774
+ 0xfffffe000a12125c: autibsppc 0xfffffe000a120ec4
  0xfffffe000a104bbc: ldp x26, x25, [sp], #0x50
- 0xfffffe000a104bc0: autibsppc 0xfffffe000a104774
+ 0xfffffe000a121310: autibsppc 0xfffffe000a120ec4
```
##### `0xfffffe000a10f484` → `0xfffffe000a12bbd4` (375 → 375 instrs — refs: 'callPlatformFunction', 'IODARTMapper', '(%s) %s::%s: passed object %p is not IODARTVMAllocator\n')
```diff
  0xfffffe000a10f6e8: add sp, sp, #0x90
- 0xfffffe000a10f6ec: autibsppc 0xfffffe000a10f488
+ 0xfffffe000a12be3c: autibsppc 0xfffffe000a12bbd8
  0xfffffe000a10f780: add sp, sp, #0x90
- 0xfffffe000a10f784: autibsppc 0xfffffe000a10f488
+ 0xfffffe000a12bed4: autibsppc 0xfffffe000a12bbd8
  0xfffffe000a10f88c: add sp, sp, #0x90
- 0xfffffe000a10f890: retabsppc 0xfffffe000a10f488
+ 0xfffffe000a12bfe0: retabsppc 0xfffffe000a12bbd8
  0xfffffe000a10f8d0: add sp, sp, #0x90
- 0xfffffe000a10f8d4: autibsppc 0xfffffe000a10f488
+ 0xfffffe000a12c024: autibsppc 0xfffffe000a12bbd8
```
##### `0xfffffe000a105610` → `0xfffffe000a121d60` (30 → 30 instrs)
```diff
  0xfffffe000a105648: ldp x22, x21, [sp], #0x30
- 0xfffffe000a10564c: retabsppc 0xfffffe000a105614
+ 0xfffffe000a121d9c: retabsppc 0xfffffe000a121d64
  0xfffffe000a105674: ldp x22, x21, [sp], #0x30
- 0xfffffe000a105678: autibsppc 0xfffffe000a105614
+ 0xfffffe000a121dc8: autibsppc 0xfffffe000a121d64
```
##### `0xfffffe000a10a640` → `0xfffffe000a126d90` (95 → 95 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a10a68c: add sp, sp, #0x40
- 0xfffffe000a10a690: retabsppc 0xfffffe000a10a644
+ 0xfffffe000a126de0: retabsppc 0xfffffe000a126d94
  0xfffffe000a10a758: add sp, sp, #0x40
- 0xfffffe000a10a75c: autibsppc 0xfffffe000a10a644
+ 0xfffffe000a126eac: autibsppc 0xfffffe000a126d94
```
##### `0xfffffe000a10abf4` → `0xfffffe000a127344` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a10ac38: add sp, sp, #0x40
- 0xfffffe000a10ac3c: autibsppc 0xfffffe000a10abf8
+ 0xfffffe000a12738c: autibsppc 0xfffffe000a127348
  0xfffffe000a10ac4c: add sp, sp, #0x40
- 0xfffffe000a10ac50: retabsppc 0xfffffe000a10abf8
+ 0xfffffe000a1273a0: retabsppc 0xfffffe000a127348
```
##### `0xfffffe000a10ac78` → `0xfffffe000a1273c8` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a10acbc: add sp, sp, #0x40
- 0xfffffe000a10acc0: autibsppc 0xfffffe000a10ac7c
+ 0xfffffe000a127410: autibsppc 0xfffffe000a1273cc
  0xfffffe000a10acd0: add sp, sp, #0x40
- 0xfffffe000a10acd4: retabsppc 0xfffffe000a10ac7c
+ 0xfffffe000a127424: retabsppc 0xfffffe000a1273cc
```
##### `0xfffffe000a10b184` → `0xfffffe000a1278d4` (78 → 78 instrs — refs: '_iomdCacheReclaimStop', 'IODARTMapper', '(%s) %s::%s: result=%d,_reclaimScheduled=%d\n')
```diff
  0xfffffe000a10b24c: add sp, sp, #0x50
- 0xfffffe000a10b250: retabsppc 0xfffffe000a10b188
+ 0xfffffe000a1279a0: retabsppc 0xfffffe000a1278d8
  0xfffffe000a10b28c: add sp, sp, #0x50
- 0xfffffe000a10b290: autibsppc 0xfffffe000a10b188
+ 0xfffffe000a1279e0: autibsppc 0xfffffe000a1278d8
```
##### `0xfffffe000a10d740` → `0xfffffe000a129e90` (112 → 112 instrs — refs: '_iovmFree', 'IODARTMapper', '(%s) %s::%s: free request at 0x%08x has different number of ')
```diff
  0xfffffe000a10d818: add sp, sp, #0xa0
- 0xfffffe000a10d81c: autibsppc 0xfffffe000a10d744
+ 0xfffffe000a129f6c: autibsppc 0xfffffe000a129e94
  0xfffffe000a10d8d4: add sp, sp, #0xa0
- 0xfffffe000a10d8d8: retabsppc 0xfffffe000a10d744
+ 0xfffffe000a12a028: retabsppc 0xfffffe000a129e94
```
##### `0xfffffe000a113c64` → `0xfffffe000a1303b4` (388 → 388 instrs — refs: 'retrieveVMLimits', 'externalMethod', 'IODARTMapperClient')
```diff
  0xfffffe000a114080: add sp, sp, #0xa0
- 0xfffffe000a114084: autibsppc 0xfffffe000a113c68
+ 0xfffffe000a1307d4: autibsppc 0xfffffe000a1303b8
  0xfffffe000a1140cc: add sp, sp, #0xa0
- 0xfffffe000a1140d0: retabsppc 0xfffffe000a113c68
+ 0xfffffe000a130820: retabsppc 0xfffffe000a1303b8
```
##### `0xfffffe000a1025f0` → `0xfffffe000a11ed40` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a102634: ldp x29, x30, [sp], #0x10
- 0xfffffe000a102638: retabsppc 0xfffffe000a1025f4
+ 0xfffffe000a11ed88: retabsppc 0xfffffe000a11ed44
```
##### `0xfffffe000a102644` → `0xfffffe000a11ed94` (17 → 17 instrs — refs: 'dead-mappings')
```diff
  0xfffffe000a102680: ldp x29, x30, [sp], #0x10
- 0xfffffe000a102684: retabsppc 0xfffffe000a102648
+ 0xfffffe000a11edd4: retabsppc 0xfffffe000a11ed98
```
##### `0xfffffe000a1026a0` → `0xfffffe000a11edf0` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a1026e4: ldp x29, x30, [sp], #0x10
- 0xfffffe000a1026e8: retabsppc 0xfffffe000a1026a4
+ 0xfffffe000a11ee38: retabsppc 0xfffffe000a11edf4
```
##### `0xfffffe000a102724` → `0xfffffe000a11ee74` (367 → 367 instrs — refs: 'dart-options', 'smmu-options', 'manual-availability')
```diff
  0xfffffe000a102c34: add sp, sp, #0x60
- 0xfffffe000a102c38: retabsppc 0xfffffe000a102728
+ 0xfffffe000a11f388: retabsppc 0xfffffe000a11ee78
```
##### `0xfffffe000a102ce0` → `0xfffffe000a11f430` (31 → 31 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a102d24: add sp, sp, #0x30
- 0xfffffe000a102d28: retabsppc 0xfffffe000a102ce4
+ 0xfffffe000a11f478: retabsppc 0xfffffe000a11f434
```
##### `0xfffffe000a102d5c` → `0xfffffe000a11f4ac` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a102e88: add sp, sp, #0x50
- 0xfffffe000a102e8c: autibsppc 0xfffffe000a102d60
+ 0xfffffe000a11f5dc: autibsppc 0xfffffe000a11f4b0
```
##### `0xfffffe000a102ec0` → `0xfffffe000a11f610` (45 → 45 instrs)
```diff
  0xfffffe000a102f6c: ldp x22, x21, [sp], #0x30
- 0xfffffe000a102f70: retabsppc 0xfffffe000a102ec4
+ 0xfffffe000a11f6c0: retabsppc 0xfffffe000a11f614
```
##### `0xfffffe000a102f74` → `0xfffffe000a11f6c4` (13 → 13 instrs)
```diff
  0xfffffe000a102fa0: ldp x20, x19, [sp], #0x20
- 0xfffffe000a102fa4: retabsppc 0xfffffe000a102f78
+ 0xfffffe000a11f6f4: retabsppc 0xfffffe000a11f6c8
```
##### `0xfffffe000a102fc4` → `0xfffffe000a11f714` (39 → 39 instrs)
```diff
  0xfffffe000a103054: ldp x22, x21, [sp], #0x30
- 0xfffffe000a103058: autibsppc 0xfffffe000a102fc4
+ 0xfffffe000a11f7a8: autibsppc 0xfffffe000a11f714
```
##### `0xfffffe000a103060` → `0xfffffe000a11f7b0` (60 → 60 instrs)
```diff
  0xfffffe000a103148: ldp x22, x21, [sp], #0x30
- 0xfffffe000a10314c: retabsppc 0xfffffe000a103064
+ 0xfffffe000a11f89c: retabsppc 0xfffffe000a11f7b4
```
##### `0xfffffe000a103150` → `0xfffffe000a11f8a0` (39 → 39 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a1031c0: add sp, sp, #0x40
- 0xfffffe000a1031c4: retabsppc 0xfffffe000a103154
+ 0xfffffe000a11f914: retabsppc 0xfffffe000a11f8a4
```
##### `0xfffffe000a10321c` → `0xfffffe000a11f96c` (209 → 209 instrs — refs: 'pt-region-%d', '/IODART.cpp', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a1034c4: add sp, sp, #0x110
- 0xfffffe000a1034c8: retabsppc 0xfffffe000a103220
+ 0xfffffe000a11fc18: retabsppc 0xfffffe000a11f970
```
##### `0xfffffe000a103560` → `0xfffffe000a11fcb0` (83 → 83 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a103674: add sp, sp, #0x30
- 0xfffffe000a103678: retabsppc 0xfffffe000a103564
+ 0xfffffe000a11fdc8: retabsppc 0xfffffe000a11fcb4
```
##### `0xfffffe000a1036ac` → `0xfffffe000a11fdfc` (77 → 77 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a103784: add sp, sp, #0x70
- 0xfffffe000a103788: retabsppc 0xfffffe000a1036b0
+ 0xfffffe000a11fed8: retabsppc 0xfffffe000a11fe00
```
##### `0xfffffe000a1037e0` → `0xfffffe000a11ff30` (109 → 109 instrs — refs: '%s(%d): L%u(%d) page table @ %p:\n', '  %016llx', '%s L%u(%d): %04X:')
```diff
  0xfffffe000a1038a8: add sp, sp, #0x1a0
- 0xfffffe000a1038ac: retabsppc 0xfffffe000a1037e4
+ 0xfffffe000a11fffc: retabsppc 0xfffffe000a11ff34
```
##### `0xfffffe000a103994` → `0xfffffe000a1200e4` (50 → 50 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a103a0c: add sp, sp, #0x30
- 0xfffffe000a103a10: retabsppc 0xfffffe000a103998
+ 0xfffffe000a120160: retabsppc 0xfffffe000a1200e8
```
##### `0xfffffe000a103a5c` → `0xfffffe000a1201ac` (648 → 648 instrs — refs: 'real-time', 'l%u-tt-%u', '/IODART.cpp')
```diff
  0xfffffe000a1043b0: add sp, sp, #0x130
- 0xfffffe000a1043b4: retabsppc 0xfffffe000a103a60
+ 0xfffffe000a120b04: retabsppc 0xfffffe000a1201b0
```
##### `0xfffffe000a1044c8` → `0xfffffe000a120c18` (57 → 57 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a10455c: add sp, sp, #0x30
- 0xfffffe000a104560: retabsppc 0xfffffe000a1044cc
+ 0xfffffe000a120cb0: retabsppc 0xfffffe000a120c1c
```
##### `0xfffffe000a1045f8` → `0xfffffe000a120d48` (43 → 43 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a104678: add sp, sp, #0x40
- 0xfffffe000a10467c: retabsppc 0xfffffe000a1045fc
+ 0xfffffe000a120dcc: retabsppc 0xfffffe000a120d4c
```
##### `0xfffffe000a1046c8` → `0xfffffe000a120e18` (42 → 42 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a104738: add sp, sp, #0x40
- 0xfffffe000a10473c: autibsppc 0xfffffe000a1046cc
+ 0xfffffe000a120e8c: autibsppc 0xfffffe000a120e1c
```
##### `0xfffffe000a104bd0` → `0xfffffe000a121320` (40 → 40 instrs)
```diff
  0xfffffe000a104c68: ldp x24, x23, [sp], #0x40
- 0xfffffe000a104c6c: retabsppc 0xfffffe000a104bd4
+ 0xfffffe000a1213bc: retabsppc 0xfffffe000a121324
```
##### `0xfffffe000a104c88` → `0xfffffe000a1213d8` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a104dc0: add sp, sp, #0x70
- 0xfffffe000a104dc4: retabsppc 0xfffffe000a104c8c
+ 0xfffffe000a121514: retabsppc 0xfffffe000a1213dc
```
##### `0xfffffe000a104dec` → `0xfffffe000a12153c` (171 → 171 instrs — refs: '_errorHandlerUnregister', 'IODART', '(%s) %s::%s: client_function=%p,%p clientObject=%p,%p client')
```diff
  0xfffffe000a10505c: add sp, sp, #0xd0
- 0xfffffe000a105060: retabsppc 0xfffffe000a104df0
+ 0xfffffe000a1217b0: retabsppc 0xfffffe000a121540
```
##### `0xfffffe000a1050d4` → `0xfffffe000a121824` (13 → 13 instrs)
```diff
  0xfffffe000a105100: add sp, sp, #0x20
- 0xfffffe000a105104: retabsppc 0xfffffe000a1050d8
+ 0xfffffe000a121854: retabsppc 0xfffffe000a121828
```
##### `0xfffffe000a105108` → `0xfffffe000a121858` (19 → 19 instrs)
```diff
  0xfffffe000a10514c: ldp x20, x19, [sp], #0x20
- 0xfffffe000a105150: retabsppc 0xfffffe000a10510c
+ 0xfffffe000a1218a0: retabsppc 0xfffffe000a12185c
```
##### `0xfffffe000a1051dc` → `0xfffffe000a12192c` (19 → 19 instrs — refs: 'IODARTMapperNub')
```diff
  0xfffffe000a105220: ldp x29, x30, [sp], #0x10
- 0xfffffe000a105224: retabsppc 0xfffffe000a1051e0
+ 0xfffffe000a121974: retabsppc 0xfffffe000a121930
```
##### `0xfffffe000a105230` → `0xfffffe000a121980` (14 → 14 instrs)
```diff
  0xfffffe000a105260: ldp x29, x30, [sp], #0x10
- 0xfffffe000a105264: retabsppc 0xfffffe000a105234
+ 0xfffffe000a1219b4: retabsppc 0xfffffe000a121984
```
##### `0xfffffe000a105268` → `0xfffffe000a1219b8` (14 → 14 instrs)
```diff
  0xfffffe000a105298: ldp x29, x30, [sp], #0x10
- 0xfffffe000a10529c: retabsppc 0xfffffe000a10526c
+ 0xfffffe000a1219ec: retabsppc 0xfffffe000a1219bc
```
##### `0xfffffe000a1052b0` → `0xfffffe000a121a00` (15 → 15 instrs)
```diff
  0xfffffe000a1052e0: ldp x20, x19, [sp], #0x20
- 0xfffffe000a1052e4: autibsppc 0xfffffe000a1052b4
+ 0xfffffe000a121a34: autibsppc 0xfffffe000a121a04
```
##### `0xfffffe000a105314` → `0xfffffe000a121a64` (19 → 19 instrs — refs: 'IODARTMapperNub')
```diff
  0xfffffe000a105358: ldp x29, x30, [sp], #0x10
- 0xfffffe000a10535c: retabsppc 0xfffffe000a105318
+ 0xfffffe000a121aac: retabsppc 0xfffffe000a121a68
```
##### `0xfffffe000a105360` → `0xfffffe000a121ab0` (27 → 27 instrs)
```diff
  0xfffffe000a1053c4: ldp x20, x19, [sp], #0x20
- 0xfffffe000a1053c8: retabsppc 0xfffffe000a105364
+ 0xfffffe000a121b18: retabsppc 0xfffffe000a121ab4
```
</details>
