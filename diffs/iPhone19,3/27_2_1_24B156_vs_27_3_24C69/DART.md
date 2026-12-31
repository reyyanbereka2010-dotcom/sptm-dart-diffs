# DART High-Level Diff: 27.2.1 (24B156) → 27.3 (24C69)

## Kext Overview

| Kext | Status | Functions (Old → New) | Changed / Added / Removed | Strings (+/-) |
| :--- | :--- | :---: | :---: | :---: |
| `com.apple.driver.AudioSharedDARTMapperProxy` | `changed` | `158 → 157` | `87 / +0 / -1` | `+0 / -0` |
| `com.apple.driver.IODARTFamily` | `changed` | `398 → 398` | `214 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.AppleGen3DART` | `added` | — | — | — |
| `com.apple.driver.AppleT8110DART` | `removed` | — | — | — |

## `com.apple.driver.AudioSharedDARTMapperProxy` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe0007da4c10` → `0xfffffe0007db33b0`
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
| `0xfffffe000a94b904` | `0xfffffe000a970f7c` | `285 → 279` | `107` | — |
| `0xfffffe000a948d04` | `0xfffffe000a96e3e4` | `208 → 202` | `106` | — |
| `0xfffffe000a94bfbc` | `0xfffffe000a9715f8` | `90 → 151` | `61` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a94c368` | `0xfffffe000a971a74` | `89 → 150` | `61` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a94bd78` | `0xfffffe000a9713d8` | `145 → 136` | `30` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a94c130` | `0xfffffe000a971860` | `142 → 133` | `30` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9498d8` | `0xfffffe000a96efa0` | `407 → 401` | `27` | — |
| `0xfffffe000a94acb0` | `0xfffffe000a970360` | `151 → 144` | `16` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a94af0c` | `0xfffffe000a9705a0` | `170 → 163` | `13` | — |
| `0xfffffe000a949708` | `0xfffffe000a96edd0` | `22 → 22` | `5` | — |
| `0xfffffe000a949760` | `0xfffffe000a96ee28` | `29 → 29` | `5` | — |
| `0xfffffe000a94981c` | `0xfffffe000a96eee4` | `47 → 47` | `5` | — |
| `0xfffffe000a94a718` | `0xfffffe000a96fdc8` | `139 → 139` | `5` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a94c73c` | `0xfffffe000a971f3c` | `102 → 102` | `5` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a94a944` | `0xfffffe000a96fff4` | `152 → 152` | `2` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a94b514` | `0xfffffe000a970b8c` | `93 → 93` | `2` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a94c8d4` | `0xfffffe000a9720d4` | `101 → 101` | `2` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a9478c0` | `0xfffffe000a96cfa0` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a947914` | `0xfffffe000a96cff4` | `15 → 15` | `1` | — |
| `0xfffffe000a947950` | `0xfffffe000a96d030` | `15 → 15` | `1` | — |
| `0xfffffe000a94798c` | `0xfffffe000a96d06c` | `38 → 38` | `1` | — |
| `0xfffffe000a947a24` | `0xfffffe000a96d104` | `38 → 38` | `1` | — |
| `0xfffffe000a947abc` | `0xfffffe000a96d19c` | `15 → 15` | `1` | — |
| `0xfffffe000a947b20` | `0xfffffe000a96d200` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a947b6c` | `0xfffffe000a96d24c` | `28 → 28` | `1` | — |
| `0xfffffe000a947bf0` | `0xfffffe000a96d2d0` | `24 → 24` | `1` | — |
| `0xfffffe000a947c50` | `0xfffffe000a96d330` | `24 → 24` | `1` | — |
| `0xfffffe000a947cb0` | `0xfffffe000a96d390` | `156 → 156` | `1` | — |
| `0xfffffe000a947f20` | `0xfffffe000a96d600` | `56 → 56` | `1` | — |
| `0xfffffe000a948000` | `0xfffffe000a96d6e0` | `106 → 106` | `1` | — |
| `0xfffffe000a9481a8` | `0xfffffe000a96d888` | `21 → 21` | `1` | — |
| `0xfffffe000a948220` | `0xfffffe000a96d900` | `21 → 21` | `1` | — |
| `0xfffffe000a948274` | `0xfffffe000a96d954` | `18 → 18` | `1` | — |
| `0xfffffe000a9482bc` | `0xfffffe000a96d99c` | `15 → 15` | `1` | — |
| `0xfffffe000a948300` | `0xfffffe000a96d9e0` | `21 → 21` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a948364` | `0xfffffe000a96da44` | `7 → 7` | `1` | `/Library/Caches/com.apple.xbs/FC30A6DA-7908-478A-BB11-968B807056…`, `/Library/Caches/com.apple.xbs/E09B40F7-0D75-4ECD-B640-2994ACE89F…` |
| `0xfffffe000a9483b0` | `0xfffffe000a96da90` | `51 → 51` | `1` | — |
| `0xfffffe000a94847c` | `0xfffffe000a96db5c` | `65 → 65` | `1` | — |
| `0xfffffe000a94896c` | `0xfffffe000a96e04c` | `230 → 230` | `1` | — |
| `0xfffffe000a949044` | `0xfffffe000a96e70c` | `13 → 13` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a949078` | `0xfffffe000a96e740` | `210 → 210` | `1` | — |
| `0xfffffe000a9493c0` | `0xfffffe000a96ea88` | `210 → 210` | `1` | — |
| `0xfffffe000a9497f0` | `0xfffffe000a96eeb8` | `11 → 11` | `1` | — |
| `0xfffffe000a949f34` | `0xfffffe000a96f5e4` | `174 → 174` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a94a1ec` | `0xfffffe000a96f89c` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a94a47c` | `0xfffffe000a96fb2c` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a94b1c0` | `0xfffffe000a970838` | `95 → 95` | `1` | — |
| `0xfffffe000a94b33c` | `0xfffffe000a9709b4` | `115 → 115` | `1` | — |
| `0xfffffe000a94b688` | `0xfffffe000a970d00` | `102 → 102` | `1` | — |
| `0xfffffe000a94b820` | `0xfffffe000a970e98` | `57 → 57` | `1` | — |
| `0xfffffe000a94c4d8` | `0xfffffe000a971cd8` | `64 → 64` | `1` | — |
| `0xfffffe000a94c5d8` | `0xfffffe000a971dd8` | `89 → 89` | `1` | — |
| `0xfffffe000a94cc98` | `0xfffffe000a972354` | `26 → 26` | `1` | `started` |
| `0xfffffe000a94cd00` | `0xfffffe000a9723bc` | `24 → 24` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a94cd60` | `0xfffffe000a97241c` | `25 → 25` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a94cdc4` | `0xfffffe000a972480` | `26 → 26` | `1` | `!((mExclaveCommsEndpoint) == nullptr)` |
| `0xfffffe000a94ce2c` | `0xfffffe000a9724e8` | `26 → 26` | `1` | `!((mWorkLoop) == nullptr)` |
| `0xfffffe000a94ce94` | `0xfffffe000a972550` | `26 → 26` | `1` | `!((provider) == nullptr)` |
| `0xfffffe000a94cefc` | `0xfffffe000a9725b8` | `26 → 26` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a94cf64` | `0xfffffe000a972620` | `26 → 26` | `1` | `ret = ret == 0 ` |
| … | … | … | … | _27 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 87)</i></summary>

##### `0xfffffe000a94b904` → `0xfffffe000a970f7c` (285 → 279 instrs)
```diff
  0xfffffe000a94b978: mov x20, x0
- 0xfffffe000a94b97c: cbnz w0, 0xfffffe000a94bd3c
+ 0xfffffe000a970ff4: cbnz w0, 0xfffffe000a97139c
  0xfffffe000a94b9b0: ldr w8, [sp]
- 0xfffffe000a94b9b4: mov w9, #0x7472
+ 0xfffffe000a97102c: mov w9, #0x6168
  0xfffffe000a94b9bc: cmp w8, w9
- 0xfffffe000a94b9c0: b.gt 0xfffffe000a94ba20
- 0xfffffe000a94b9c4: mov w9, #0x6b43
+ 0xfffffe000a971038: b.le 0xfffffe000a9710a0
+ 0xfffffe000a97103c: mov w9, #0x736f
+ 0xfffffe000a971040: movk w9, #0x7364, lsl #16
+ 0xfffffe000a971044: cmp w8, w9
+ 0xfffffe000a971048: b.le 0xfffffe000a97114c
+ 0xfffffe000a97104c: mov w9, #0x6460
+ 0xfffffe000a971050: movk w9, #0x736e, lsl #16
+ 0xfffffe000a971054: cmp w8, w9
+ 0xfffffe000a971058: b.le 0xfffffe000a97120c
+ 0xfffffe000a97105c: mov w9, #0x7663
+ 0xfffffe000a971060: movk w9, #0x7370, lsl #16
+ 0xfffffe000a971064: cmp w8, w9
+ 0xfffffe000a971068: b.gt 0xfffffe000a97132c
+ 0xfffffe000a97106c: mov w9, #0x94bc
+ 0xfffffe000a971070: movk w9, #0x8c8f, lsl #16
+ 0xfffffe000a971074: add w9, w8, w9
+ 0xfffffe000a971078: cmp w9, #0xe
+ 0xfffffe000a97107c: b.hi 0xfffffe000a971094
+ 0xfffffe000a971080: mov w10, #0x1
+ 0xfffffe000a971084: lsl w9, w10, w9
+ 0xfffffe000a971088: mov w10, #0x4801
+ 0xfffffe000a97108c: tst w9, w10
+ 0xfffffe000a971090: b.ne 0xfffffe000a97134c
+ 0xfffffe000a971094: mov w9, #0x6461
+ 0xfffffe000a971098: movk w9, #0x736e, lsl #16
+ 0xfffffe000a97109c: b 0xfffffe000a971344
+ 0xfffffe000a9710a0: mov w9, #0x636a
  0xfffffe000a94b9cc: cmp w8, w9
- 0xfffffe000a94b9d0: b.gt 0xfffffe000a94ba7c
+ 0xfffffe000a9710ac: b.gt 0xfffffe000a971104
  0xfffffe000a94b9dc: cmp w8, w9
- 0xfffffe000a94b9e0: b.le 0xfffffe000a94bb14
- 0xfffffe000a94b9e4: mov w9, #0x7467
- 0xfffffe000a94b9e8: movk w9, #0x6578, lsl #16
- 0xfffffe000a94b9ec: cmp w8, w9
- 0xfffffe000a94b9f0: b.gt 0xfffffe000a94bc00
- 0xfffffe000a94b9f4: mov w9, #0x7078
- 0xfffffe000a94b9f8: movk w9, #0x6164, lsl #16
- 0xfffffe000a94b9fc: cmp w8, w9
- 0xfffffe000a94ba00: b.eq 0xfffffe000a94bcec
- 0xfffffe000a94ba04: mov w9, #0x744f
- 0xfffffe000a94ba08: movk w9, #0x616c, lsl #16
- 0xfffffe000a94ba0c: cmp w8, w9
- 0xfffffe000a94ba10: b.eq 0xfffffe000a94bcec
- 0xfffffe000a94ba14: mov w9, #0x6820
- 0xfffffe000a94ba18: movk w9, #0x6170, lsl #16
- 0xfffffe000a94ba1c: b 0xfffffe000a94bce4
- 0xfffffe000a94ba20: mov w9, #0x7268
- 0xfffffe000a94ba24: movk w9, #0x7369, lsl #16
- 0xfffffe000a94ba28: cmp w8, w9
- 0xfffffe000a94ba2c: b.gt 0xfffffe000a94bac8
- 0xfffffe000a94ba30: mov w9, #0x7262
- 0xfffffe000a94ba34: movk w9, #0x7065, lsl #16
- 0xfffffe000a94ba38: cmp w8, w9
- 0xfffffe000a94ba3c: b.le 0xfffffe000a94bb58
- 0xfffffe000a94ba40: mov w9, #0x736f
- 0xfffffe000a94ba44: movk w9, #0x7364, lsl #16
- 0xfffffe000a94ba48: cmp w8, w9
- 0xfffffe000a94ba4c: b.gt 0xfffffe000a94bc2c
- 0xfffffe000a94ba50: mov w9, #0x7263
- 0xfffffe000a94ba54: movk w9, #0x7065, lsl #16
- 0xfffffe000a94ba58: cmp w8, w9
- 0xfffffe000a94ba5c: b.eq 0xfffffe000a94bcec
- 0xfffffe000a94ba60: mov w9, #0x6376
- 0xfffffe000a94ba64: movk w9, #0x7265, lsl #16
- 0xfffffe000a94ba68: cmp w8, w9
- 0xfffffe000a94ba6c: b.eq 0xfffffe000a94bcec
- 0xfffffe000a94ba70: mov w9, #0x6641
- 0xfffffe000a94ba74: movk w9, #0x7265, lsl #16
- 0xfffffe000a94ba78: b 0xfffffe000a94bce4
- 0xfffffe000a94ba7c: mov w9, #0x7472
- 0xfffffe000a94ba80: movk w9, #0x6870, lsl #16
- 0xfffffe000a94ba84: cmp w8, w9
- 0xfffffe000a94ba88: b.le 0xfffffe000a94bb94
- 0xfffffe000a94ba8c: mov w9, #0x6143
- 0xfffffe000a94ba90: movk w9, #0x6c70, lsl #16
- 0xfffffe000a94ba94: cmp w8, w9
- 0xfffffe000a94ba98: b.gt 0xfffffe000a94bc58
- 0xfffffe000a94ba9c: mov w9, #0x7473
- 0xfffffe000a94baa0: movk w9, #0x6870, lsl #16
- 0xfffffe000a94baa4: cmp w8, w9
- 0xfffffe000a94baa8: b.eq 0xfffffe000a94bcec
- 0xfffffe000a94baac: mov w9, #0x6920
- 0xfffffe000a94bab0: movk w9, #0x6c61, lsl #16
- 0xfffffe000a94bab4: cmp w8, w9
- 0xfffffe000a94bab8: b.eq 0xfffffe000a94bcec
- 0xfffffe000a94babc: mov w9, #0x6f70
- 0xfffffe000a94bac0: movk w9, #0x6c6f, lsl #16
- 0xfffffe000a94bac4: b 0xfffffe000a94bce4
- 0xfffffe000a94bac8: mov w9, #0x7663
- 0xfffffe000a94bacc: movk w9, #0x7370, lsl #16
- 0xfffffe000a94bad0: cmp w8, w9
- 0xfffffe000a94bad4: b.gt 0xfffffe000a94bbd0
- 0xfffffe000a94bad8: mov w9, #0x6b43
- 0xfffffe000a94badc: movk w9, #0x7370, lsl #16
- 0xfffffe000a94bae0: cmp w8, w9
- 0xfffffe000a94bae4: b.gt 0xfffffe000a94bc84
- 0xfffffe000a94bae8: mov w9, #0x7269
- 0xfffffe000a94baec: movk w9, #0x7369, lsl #16
- 0xfffffe000a94baf0: cmp w8, w9
- 0xfffffe000a94baf4: b.eq 0xfffffe000a94bcec
- 0xfffffe000a94baf8: mov w9, #0x6c62
- 0xfffffe000a94bafc: movk w9, #0x736c, lsl #16
- 0xfffffe000a94bb00: cmp w8, w9
- 0xfffffe000a94bb04: b.eq 0xfffffe000a94bcec
- 0xfffffe000a94bb08: mov w9, #0x6461
- 0xfffffe000a94bb0c: movk w9, #0x736e, lsl #16
- 0xfffffe000a94bb10: b 0xfffffe000a94bce4
+ 0xfffffe000a9710bc: b.gt 0xfffffe000a971198
  ... (107 changed ops total, truncated)
```
##### `0xfffffe000a948d04` → `0xfffffe000a96e3e4` (208 → 202 instrs)
```diff
  0xfffffe000a948d04: bti c
- 0xfffffe000a948d08: mov w8, #0x7472
+ 0xfffffe000a96e3e8: mov w8, #0x6168
  0xfffffe000a948d10: cmp w1, w8
- 0xfffffe000a948d14: b.gt 0xfffffe000a948d74
- 0xfffffe000a948d18: mov w8, #0x6b43
+ 0xfffffe000a96e3f4: b.le 0xfffffe000a96e45c
+ 0xfffffe000a96e3f8: mov w8, #0x736f
+ 0xfffffe000a96e3fc: movk w8, #0x7364, lsl #16
+ 0xfffffe000a96e400: cmp w1, w8
+ 0xfffffe000a96e404: b.le 0xfffffe000a96e508
+ 0xfffffe000a96e408: mov w8, #0x6460
+ 0xfffffe000a96e40c: movk w8, #0x736e, lsl #16
+ 0xfffffe000a96e410: cmp w1, w8
+ 0xfffffe000a96e414: b.le 0xfffffe000a96e5c8
+ 0xfffffe000a96e418: mov w8, #0x7663
+ 0xfffffe000a96e41c: movk w8, #0x7370, lsl #16
+ 0xfffffe000a96e420: cmp w1, w8
+ 0xfffffe000a96e424: b.gt 0xfffffe000a96e6e8
+ 0xfffffe000a96e428: mov w8, #0x94bc
+ 0xfffffe000a96e42c: movk w8, #0x8c8f, lsl #16
+ 0xfffffe000a96e430: add w8, w1, w8
+ 0xfffffe000a96e434: cmp w8, #0xe
+ 0xfffffe000a96e438: b.hi 0xfffffe000a96e450
+ 0xfffffe000a96e43c: mov w9, #0x1
+ 0xfffffe000a96e440: lsl w8, w9, w8
+ 0xfffffe000a96e444: mov w9, #0x4801
+ 0xfffffe000a96e448: tst w8, w9
+ 0xfffffe000a96e44c: b.ne 0xfffffe000a96e708
+ 0xfffffe000a96e450: mov w8, #0x6461
+ 0xfffffe000a96e454: movk w8, #0x736e, lsl #16
+ 0xfffffe000a96e458: b 0xfffffe000a96e700
+ 0xfffffe000a96e45c: mov w8, #0x636a
  0xfffffe000a948d20: cmp w1, w8
- 0xfffffe000a948d24: b.gt 0xfffffe000a948dd0
+ 0xfffffe000a96e468: b.gt 0xfffffe000a96e4c0
  0xfffffe000a948d30: cmp w1, w8
- 0xfffffe000a948d34: b.le 0xfffffe000a948e68
- 0xfffffe000a948d38: mov w8, #0x7467
- 0xfffffe000a948d3c: movk w8, #0x6578, lsl #16
- 0xfffffe000a948d40: cmp w1, w8
- 0xfffffe000a948d44: b.gt 0xfffffe000a948f54
- 0xfffffe000a948d48: mov w8, #0x7078
- 0xfffffe000a948d4c: movk w8, #0x6164, lsl #16
- 0xfffffe000a948d50: cmp w1, w8
- 0xfffffe000a948d54: b.eq 0xfffffe000a949040
- 0xfffffe000a948d58: mov w8, #0x744f
- 0xfffffe000a948d5c: movk w8, #0x616c, lsl #16
- 0xfffffe000a948d60: cmp w1, w8
- 0xfffffe000a948d64: b.eq 0xfffffe000a949040
- 0xfffffe000a948d68: mov w8, #0x6820
- 0xfffffe000a948d6c: movk w8, #0x6170, lsl #16
- 0xfffffe000a948d70: b 0xfffffe000a949038
- 0xfffffe000a948d74: mov w8, #0x7268
- 0xfffffe000a948d78: movk w8, #0x7369, lsl #16
- 0xfffffe000a948d7c: cmp w1, w8
- 0xfffffe000a948d80: b.gt 0xfffffe000a948e1c
- 0xfffffe000a948d84: mov w8, #0x7262
- 0xfffffe000a948d88: movk w8, #0x7065, lsl #16
- 0xfffffe000a948d8c: cmp w1, w8
- 0xfffffe000a948d90: b.le 0xfffffe000a948eac
- 0xfffffe000a948d94: mov w8, #0x736f
- 0xfffffe000a948d98: movk w8, #0x7364, lsl #16
- 0xfffffe000a948d9c: cmp w1, w8
- 0xfffffe000a948da0: b.gt 0xfffffe000a948f80
- 0xfffffe000a948da4: mov w8, #0x7263
- 0xfffffe000a948da8: movk w8, #0x7065, lsl #16
- 0xfffffe000a948dac: cmp w1, w8
- 0xfffffe000a948db0: b.eq 0xfffffe000a949040
- 0xfffffe000a948db4: mov w8, #0x6376
- 0xfffffe000a948db8: movk w8, #0x7265, lsl #16
- 0xfffffe000a948dbc: cmp w1, w8
- 0xfffffe000a948dc0: b.eq 0xfffffe000a949040
- 0xfffffe000a948dc4: mov w8, #0x6641
- 0xfffffe000a948dc8: movk w8, #0x7265, lsl #16
- 0xfffffe000a948dcc: b 0xfffffe000a949038
- 0xfffffe000a948dd0: mov w8, #0x7472
- 0xfffffe000a948dd4: movk w8, #0x6870, lsl #16
- 0xfffffe000a948dd8: cmp w1, w8
- 0xfffffe000a948ddc: b.le 0xfffffe000a948ee8
- 0xfffffe000a948de0: mov w8, #0x6143
- 0xfffffe000a948de4: movk w8, #0x6c70, lsl #16
- 0xfffffe000a948de8: cmp w1, w8
- 0xfffffe000a948dec: b.gt 0xfffffe000a948fac
- 0xfffffe000a948df0: mov w8, #0x7473
- 0xfffffe000a948df4: movk w8, #0x6870, lsl #16
- 0xfffffe000a948df8: cmp w1, w8
- 0xfffffe000a948dfc: b.eq 0xfffffe000a949040
- 0xfffffe000a948e00: mov w8, #0x6920
- 0xfffffe000a948e04: movk w8, #0x6c61, lsl #16
- 0xfffffe000a948e08: cmp w1, w8
- 0xfffffe000a948e0c: b.eq 0xfffffe000a949040
- 0xfffffe000a948e10: mov w8, #0x6f70
- 0xfffffe000a948e14: movk w8, #0x6c6f, lsl #16
- 0xfffffe000a948e18: b 0xfffffe000a949038
- 0xfffffe000a948e1c: mov w8, #0x7663
- 0xfffffe000a948e20: movk w8, #0x7370, lsl #16
- 0xfffffe000a948e24: cmp w1, w8
- 0xfffffe000a948e28: b.gt 0xfffffe000a948f24
- 0xfffffe000a948e2c: mov w8, #0x6b43
- 0xfffffe000a948e30: movk w8, #0x7370, lsl #16
- 0xfffffe000a948e34: cmp w1, w8
- 0xfffffe000a948e38: b.gt 0xfffffe000a948fd8
- 0xfffffe000a948e3c: mov w8, #0x7269
- 0xfffffe000a948e40: movk w8, #0x7369, lsl #16
- 0xfffffe000a948e44: cmp w1, w8
- 0xfffffe000a948e48: b.eq 0xfffffe000a949040
- 0xfffffe000a948e4c: mov w8, #0x6c62
- 0xfffffe000a948e50: movk w8, #0x736c, lsl #16
- 0xfffffe000a948e54: cmp w1, w8
- 0xfffffe000a948e58: b.eq 0xfffffe000a949040
- 0xfffffe000a948e5c: mov w8, #0x6461
- 0xfffffe000a948e60: movk w8, #0x736e, lsl #16
- 0xfffffe000a948e64: b 0xfffffe000a949038
+ 0xfffffe000a96e478: b.gt 0xfffffe000a96e554
  ... (106 changed ops total, truncated)
```
##### `0xfffffe000a94bfbc` → `0xfffffe000a9715f8` (90 → 151 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffe000a94c030: mov x20, x0
- 0xfffffe000a94c034: cbnz w0, 0xfffffe000a94c0d0
+ 0xfffffe000a971670: cbnz w0, 0xfffffe000a9717f8
  0xfffffe000a94c07c: bl 0xfffffe000a94d68c
+ 0xfffffe000a9716bc: str wzr, [sp, #0x20]
  0xfffffe000a94c080: add x0, sp, #0x60
- 0xfffffe000a94c084: add x1, x21, #0x14
+ 0xfffffe000a9716c4: add x1, sp, #0x20
  0xfffffe000a94c088: bl 0xfffffe000a94ca68
+ 0xfffffe000a9716cc: ldr w8, [sp, #0x20]
+ 0xfffffe000a9716d0: mov w9, #0x4c52
+ 0xfffffe000a9716d4: movk w9, #0x6164, lsl #16
+ 0xfffffe000a9716d8: cmp w8, w9
+ 0xfffffe000a9716dc: b.gt 0xfffffe000a971720
+ 0xfffffe000a9716e0: mov w9, #0x424d
+ 0xfffffe000a9716e4: movk w9, #0x6164, lsl #16
+ 0xfffffe000a9716e8: cmp w8, w9
+ 0xfffffe000a9716ec: b.gt 0xfffffe000a971764
+ 0xfffffe000a9716f0: mov w9, #0x9cac
+ 0xfffffe000a9716f4: movk w9, #0x9e9c, lsl #16
+ 0xfffffe000a9716f8: add w9, w8, w9
+ 0xfffffe000a9716fc: cmp w9, #0x2
+ 0xfffffe000a971700: b.lo 0xfffffe000a9717b0
+ 0xfffffe000a971704: mov w9, #0x8fac
+ 0xfffffe000a971708: movk w9, #0x9e9c, lsl #16
+ 0xfffffe000a97170c: add w9, w8, w9
+ 0xfffffe000a971710: cmp w9, #0x2
+ 0xfffffe000a971714: b.lo 0xfffffe000a9717b0
+ 0xfffffe000a971718: cbz w8, 0xfffffe000a9717b0
+ 0xfffffe000a97171c: b 0xfffffe000a97184c
+ 0xfffffe000a971720: mov w9, #0x7053
+ 0xfffffe000a971724: movk w9, #0x616f, lsl #16
+ 0xfffffe000a971728: cmp w8, w9
+ 0xfffffe000a97172c: b.le 0xfffffe000a97178c
+ 0xfffffe000a971730: mov w9, #0x8fac
+ 0xfffffe000a971734: movk w9, #0x9e90, lsl #16
+ 0xfffffe000a971738: add w9, w8, w9
+ 0xfffffe000a97173c: cmp w9, #0x2
+ 0xfffffe000a971740: b.lo 0xfffffe000a9717b0
+ 0xfffffe000a971744: mov w9, #0x8bac
+ 0xfffffe000a971748: movk w9, #0x96bd, lsl #16
+ 0xfffffe000a97174c: add w9, w8, w9
+ 0xfffffe000a971750: cmp w9, #0x2
+ 0xfffffe000a971754: b.lo 0xfffffe000a9717b0
+ 0xfffffe000a971758: mov w9, #0x5641
+ 0xfffffe000a97175c: movk w9, #0x6c63, lsl #16
+ 0xfffffe000a971760: b 0xfffffe000a9717a8
+ 0xfffffe000a971764: mov w9, #0x424e
+ 0xfffffe000a971768: movk w9, #0x6164, lsl #16
+ 0xfffffe000a97176c: cmp w8, w9
+ 0xfffffe000a971770: b.eq 0xfffffe000a9717b0
+ 0xfffffe000a971774: mov w9, #0x4253
+ 0xfffffe000a971778: movk w9, #0x6164, lsl #16
+ 0xfffffe000a97177c: cmp w8, w9
+ 0xfffffe000a971780: b.eq 0xfffffe000a9717b0
+ 0xfffffe000a971784: mov w9, #0x4c4e
+ 0xfffffe000a971788: b 0xfffffe000a9717a4
+ 0xfffffe000a97178c: mov w9, #0xcdac
+ 0xfffffe000a971790: movk w9, #0x9e90, lsl #16
+ 0xfffffe000a971794: add w9, w8, w9
+ 0xfffffe000a971798: cmp w9, #0x2
+ 0xfffffe000a97179c: b.lo 0xfffffe000a9717b0
+ 0xfffffe000a9717a0: mov w9, #0x4c53
+ 0xfffffe000a9717a4: movk w9, #0x6164, lsl #16
+ 0xfffffe000a9717a8: cmp w8, w9
+ 0xfffffe000a9717ac: b.ne 0xfffffe000a97184c
+ 0xfffffe000a9717b0: str w8, [sp, #0x54]
  ... (61 changed ops total, truncated)
```
##### `0xfffffe000a94c368` → `0xfffffe000a971a74` (89 → 150 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffe000a94c3dc: mov x20, x0
- 0xfffffe000a94c3e0: cbnz w0, 0xfffffe000a94c478
+ 0xfffffe000a971aec: cbnz w0, 0xfffffe000a971c70
  0xfffffe000a94c41c: bl 0xfffffe000a94d68c
+ 0xfffffe000a971b2c: str wzr, [sp, #0x20]
  0xfffffe000a94c420: add x0, sp, #0x50
- 0xfffffe000a94c424: add x1, x21, #0xc
+ 0xfffffe000a971b34: add x1, sp, #0x20
  0xfffffe000a94c428: bl 0xfffffe000a94ca68
+ 0xfffffe000a971b3c: ldr w8, [sp, #0x20]
+ 0xfffffe000a971b40: mov w9, #0x4c52
+ 0xfffffe000a971b44: movk w9, #0x6164, lsl #16
+ 0xfffffe000a971b48: cmp w8, w9
+ 0xfffffe000a971b4c: b.gt 0xfffffe000a971b90
+ 0xfffffe000a971b50: mov w9, #0x424d
+ 0xfffffe000a971b54: movk w9, #0x6164, lsl #16
+ 0xfffffe000a971b58: cmp w8, w9
+ 0xfffffe000a971b5c: b.gt 0xfffffe000a971bd4
+ 0xfffffe000a971b60: mov w9, #0x9cac
+ 0xfffffe000a971b64: movk w9, #0x9e9c, lsl #16
+ 0xfffffe000a971b68: add w9, w8, w9
+ 0xfffffe000a971b6c: cmp w9, #0x2
+ 0xfffffe000a971b70: b.lo 0xfffffe000a971c20
+ 0xfffffe000a971b74: mov w9, #0x8fac
+ 0xfffffe000a971b78: movk w9, #0x9e9c, lsl #16
+ 0xfffffe000a971b7c: add w9, w8, w9
+ 0xfffffe000a971b80: cmp w9, #0x2
+ 0xfffffe000a971b84: b.lo 0xfffffe000a971c20
+ 0xfffffe000a971b88: cbz w8, 0xfffffe000a971c20
+ 0xfffffe000a971b8c: b 0xfffffe000a971cc4
+ 0xfffffe000a971b90: mov w9, #0x7053
+ 0xfffffe000a971b94: movk w9, #0x616f, lsl #16
+ 0xfffffe000a971b98: cmp w8, w9
+ 0xfffffe000a971b9c: b.le 0xfffffe000a971bfc
+ 0xfffffe000a971ba0: mov w9, #0x8fac
+ 0xfffffe000a971ba4: movk w9, #0x9e90, lsl #16
+ 0xfffffe000a971ba8: add w9, w8, w9
+ 0xfffffe000a971bac: cmp w9, #0x2
+ 0xfffffe000a971bb0: b.lo 0xfffffe000a971c20
+ 0xfffffe000a971bb4: mov w9, #0x8bac
+ 0xfffffe000a971bb8: movk w9, #0x96bd, lsl #16
+ 0xfffffe000a971bbc: add w9, w8, w9
+ 0xfffffe000a971bc0: cmp w9, #0x2
+ 0xfffffe000a971bc4: b.lo 0xfffffe000a971c20
+ 0xfffffe000a971bc8: mov w9, #0x5641
+ 0xfffffe000a971bcc: movk w9, #0x6c63, lsl #16
+ 0xfffffe000a971bd0: b 0xfffffe000a971c18
+ 0xfffffe000a971bd4: mov w9, #0x424e
+ 0xfffffe000a971bd8: movk w9, #0x6164, lsl #16
+ 0xfffffe000a971bdc: cmp w8, w9
+ 0xfffffe000a971be0: b.eq 0xfffffe000a971c20
+ 0xfffffe000a971be4: mov w9, #0x4253
+ 0xfffffe000a971be8: movk w9, #0x6164, lsl #16
+ 0xfffffe000a971bec: cmp w8, w9
+ 0xfffffe000a971bf0: b.eq 0xfffffe000a971c20
+ 0xfffffe000a971bf4: mov w9, #0x4c4e
+ 0xfffffe000a971bf8: b 0xfffffe000a971c14
+ 0xfffffe000a971bfc: mov w9, #0xcdac
+ 0xfffffe000a971c00: movk w9, #0x9e90, lsl #16
+ 0xfffffe000a971c04: add w9, w8, w9
+ 0xfffffe000a971c08: cmp w9, #0x2
+ 0xfffffe000a971c0c: b.lo 0xfffffe000a971c20
+ 0xfffffe000a971c10: mov w9, #0x4c53
+ 0xfffffe000a971c14: movk w9, #0x6164, lsl #16
+ 0xfffffe000a971c18: cmp w8, w9
+ 0xfffffe000a971c1c: b.ne 0xfffffe000a971cc4
+ 0xfffffe000a971c20: str w8, [sp, #0x44]
  ... (61 changed ops total, truncated)
```
##### `0xfffffe000a94bd78` → `0xfffffe000a9713d8` (145 → 136 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a94bde4: mov x20, x0
- 0xfffffe000a94bde8: cbnz w0, 0xfffffe000a94bf48
+ 0xfffffe000a971448: cbnz w0, 0xfffffe000a971584
  0xfffffe000a94be28: cmp w1, w8
- 0xfffffe000a94be2c: b.gt 0xfffffe000a94be6c
- 0xfffffe000a94be30: mov w8, #0x7053
- 0xfffffe000a94be34: movk w8, #0x6163, lsl #16
- 0xfffffe000a94be38: cmp w1, w8
- 0xfffffe000a94be3c: b.le 0xfffffe000a94beb0
- 0xfffffe000a94be40: mov w8, #0x4252
+ 0xfffffe000a97148c: b.gt 0xfffffe000a9714d0
+ 0xfffffe000a971490: mov w8, #0x424d
  0xfffffe000a94be48: cmp w1, w8
- 0xfffffe000a94be4c: b.gt 0xfffffe000a94bf04
+ 0xfffffe000a97149c: b.gt 0xfffffe000a971514
+ 0xfffffe000a9714a0: mov w8, #0x9cac
+ 0xfffffe000a9714a4: movk w8, #0x9e9c, lsl #16
+ 0xfffffe000a9714a8: add w8, w1, w8
+ 0xfffffe000a9714ac: cmp w8, #0x2
+ 0xfffffe000a9714b0: b.lo 0xfffffe000a971560
  0xfffffe000a94be5c: cmp w8, #0x2
- 0xfffffe000a94be60: b.lo 0xfffffe000a94bf24
- 0xfffffe000a94be64: mov w8, #0x424e
- 0xfffffe000a94be68: b 0xfffffe000a94bf18
+ 0xfffffe000a9714c4: b.lo 0xfffffe000a971560
+ 0xfffffe000a9714c8: cbz w1, 0xfffffe000a971560
+ 0xfffffe000a9714cc: b 0xfffffe000a9715d8
  0xfffffe000a94be74: cmp w1, w8
- 0xfffffe000a94be78: b.le 0xfffffe000a94bed4
+ 0xfffffe000a9714dc: b.le 0xfffffe000a97153c
  0xfffffe000a94be88: cmp w8, #0x2
- 0xfffffe000a94be8c: b.lo 0xfffffe000a94bf24
+ 0xfffffe000a9714f0: b.lo 0xfffffe000a971560
  0xfffffe000a94be9c: cmp w8, #0x2
- 0xfffffe000a94bea0: b.lo 0xfffffe000a94bf24
+ 0xfffffe000a971504: b.lo 0xfffffe000a971560
  0xfffffe000a94bea8: movk w8, #0x6c63, lsl #16
- 0xfffffe000a94beac: b 0xfffffe000a94bf1c
- 0xfffffe000a94beb0: mov w8, #0x9cac
- 0xfffffe000a94beb4: movk w8, #0x9e9c, lsl #16
- 0xfffffe000a94beb8: add w8, w1, w8
- 0xfffffe000a94bebc: cmp w8, #0x2
- 0xfffffe000a94bec0: b.lo 0xfffffe000a94bf24
- 0xfffffe000a94bec4: cbz w1, 0xfffffe000a94bf24
- 0xfffffe000a94bec8: mov w8, #0x5565
- 0xfffffe000a94becc: movk w8, #0x6163, lsl #16
- 0xfffffe000a94bed0: b 0xfffffe000a94bf1c
+ 0xfffffe000a971510: b 0xfffffe000a971558
+ 0xfffffe000a971514: mov w8, #0x424e
+ 0xfffffe000a971518: movk w8, #0x6164, lsl #16
+ 0xfffffe000a97151c: cmp w1, w8
+ 0xfffffe000a971520: b.eq 0xfffffe000a971560
+ 0xfffffe000a971524: mov w8, #0x4253
+ 0xfffffe000a971528: movk w8, #0x6164, lsl #16
+ 0xfffffe000a97152c: cmp w1, w8
+ 0xfffffe000a971530: b.eq 0xfffffe000a971560
+ 0xfffffe000a971534: mov w8, #0x4c4e
+ 0xfffffe000a971538: b 0xfffffe000a971554
  ... (30 changed ops total, truncated)
```
##### `0xfffffe000a94c130` → `0xfffffe000a971860` (142 → 133 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a94c19c: mov x20, x0
- 0xfffffe000a94c1a0: cbnz w0, 0xfffffe000a94c2f4
+ 0xfffffe000a9718d0: cbnz w0, 0xfffffe000a971a00
  0xfffffe000a94c1d4: cmp w1, w8
- 0xfffffe000a94c1d8: b.gt 0xfffffe000a94c218
- 0xfffffe000a94c1dc: mov w8, #0x7053
- 0xfffffe000a94c1e0: movk w8, #0x6163, lsl #16
- 0xfffffe000a94c1e4: cmp w1, w8
- 0xfffffe000a94c1e8: b.le 0xfffffe000a94c25c
- 0xfffffe000a94c1ec: mov w8, #0x4252
+ 0xfffffe000a971908: b.gt 0xfffffe000a97194c
+ 0xfffffe000a97190c: mov w8, #0x424d
  0xfffffe000a94c1f4: cmp w1, w8
- 0xfffffe000a94c1f8: b.gt 0xfffffe000a94c2b0
+ 0xfffffe000a971918: b.gt 0xfffffe000a971990
+ 0xfffffe000a97191c: mov w8, #0x9cac
+ 0xfffffe000a971920: movk w8, #0x9e9c, lsl #16
+ 0xfffffe000a971924: add w8, w1, w8
+ 0xfffffe000a971928: cmp w8, #0x2
+ 0xfffffe000a97192c: b.lo 0xfffffe000a9719dc
  0xfffffe000a94c208: cmp w8, #0x2
- 0xfffffe000a94c20c: b.lo 0xfffffe000a94c2d0
- 0xfffffe000a94c210: mov w8, #0x424e
- 0xfffffe000a94c214: b 0xfffffe000a94c2c4
+ 0xfffffe000a971940: b.lo 0xfffffe000a9719dc
+ 0xfffffe000a971944: cbz w1, 0xfffffe000a9719dc
+ 0xfffffe000a971948: b 0xfffffe000a971a54
  0xfffffe000a94c220: cmp w1, w8
- 0xfffffe000a94c224: b.le 0xfffffe000a94c280
+ 0xfffffe000a971958: b.le 0xfffffe000a9719b8
  0xfffffe000a94c234: cmp w8, #0x2
- 0xfffffe000a94c238: b.lo 0xfffffe000a94c2d0
+ 0xfffffe000a97196c: b.lo 0xfffffe000a9719dc
  0xfffffe000a94c248: cmp w8, #0x2
- 0xfffffe000a94c24c: b.lo 0xfffffe000a94c2d0
+ 0xfffffe000a971980: b.lo 0xfffffe000a9719dc
  0xfffffe000a94c254: movk w8, #0x6c63, lsl #16
- 0xfffffe000a94c258: b 0xfffffe000a94c2c8
- 0xfffffe000a94c25c: mov w8, #0x9cac
- 0xfffffe000a94c260: movk w8, #0x9e9c, lsl #16
- 0xfffffe000a94c264: add w8, w1, w8
- 0xfffffe000a94c268: cmp w8, #0x2
- 0xfffffe000a94c26c: b.lo 0xfffffe000a94c2d0
- 0xfffffe000a94c270: cbz w1, 0xfffffe000a94c2d0
- 0xfffffe000a94c274: mov w8, #0x5565
- 0xfffffe000a94c278: movk w8, #0x6163, lsl #16
- 0xfffffe000a94c27c: b 0xfffffe000a94c2c8
+ 0xfffffe000a97198c: b 0xfffffe000a9719d4
+ 0xfffffe000a971990: mov w8, #0x424e
+ 0xfffffe000a971994: movk w8, #0x6164, lsl #16
+ 0xfffffe000a971998: cmp w1, w8
+ 0xfffffe000a97199c: b.eq 0xfffffe000a9719dc
+ 0xfffffe000a9719a0: mov w8, #0x4253
+ 0xfffffe000a9719a4: movk w8, #0x6164, lsl #16
+ 0xfffffe000a9719a8: cmp w1, w8
+ 0xfffffe000a9719ac: b.eq 0xfffffe000a9719dc
+ 0xfffffe000a9719b0: mov w8, #0x4c4e
+ 0xfffffe000a9719b4: b 0xfffffe000a9719d0
  ... (30 changed ops total, truncated)
```
##### `0xfffffe000a9498d8` → `0xfffffe000a96efa0` (407 → 401 instrs)
```diff
  0xfffffe000a949924: cmp x8, x9
- 0xfffffe000a949928: b.eq 0xfffffe000a949aac
+ 0xfffffe000a96eff0: b.eq 0xfffffe000a96f17c
  0xfffffe000a94993c: cmp x8, x9
- 0xfffffe000a949940: b.eq 0xfffffe000a9499f8
+ 0xfffffe000a96f008: b.eq 0xfffffe000a96f0c8
  0xfffffe000a949954: cmp x8, x9
- 0xfffffe000a949958: b.ne 0xfffffe000a949f08
+ 0xfffffe000a96f020: b.ne 0xfffffe000a96f5b8
  0xfffffe000a949988: ldur w21, [x29, #-0x60]
- 0xfffffe000a94998c: mov w8, #0x7472
+ 0xfffffe000a96f054: mov w8, #0x6168
  0xfffffe000a949994: cmp w21, w8
- 0xfffffe000a949998: b.gt 0xfffffe000a949b60
- 0xfffffe000a94999c: mov w8, #0x6b43
- 0xfffffe000a9499a0: movk w8, #0x666c, lsl #16
+ 0xfffffe000a96f060: b.le 0xfffffe000a96f230
+ 0xfffffe000a96f064: mov w8, #0x736f
+ 0xfffffe000a96f068: movk w8, #0x7364, lsl #16
  0xfffffe000a9499a4: cmp w21, w8
- 0xfffffe000a9499a8: b.gt 0xfffffe000a949bbc
- 0xfffffe000a9499ac: mov w8, #0x7077
- 0xfffffe000a9499b0: movk w8, #0x6164, lsl #16
+ 0xfffffe000a96f070: b.le 0xfffffe000a96f2dc
+ 0xfffffe000a96f074: mov w8, #0x6460
+ 0xfffffe000a96f078: movk w8, #0x736e, lsl #16
  0xfffffe000a9499b4: cmp w21, w8
- 0xfffffe000a9499b8: b.le 0xfffffe000a949c54
- 0xfffffe000a9499bc: mov w8, #0x7467
- 0xfffffe000a9499c0: movk w8, #0x6578, lsl #16
+ 0xfffffe000a96f080: b.le 0xfffffe000a96f39c
+ 0xfffffe000a96f084: mov w8, #0x7663
+ 0xfffffe000a96f088: movk w8, #0x7370, lsl #16
  0xfffffe000a9499c4: cmp w21, w8
- 0xfffffe000a9499c8: b.gt 0xfffffe000a949d40
- 0xfffffe000a9499cc: mov w8, #0x7078
- 0xfffffe000a9499d0: movk w8, #0x6164, lsl #16
- 0xfffffe000a9499d4: cmp w21, w8
- 0xfffffe000a9499d8: b.eq 0xfffffe000a949e2c
- 0xfffffe000a9499dc: mov w8, #0x744f
- 0xfffffe000a9499e0: movk w8, #0x616c, lsl #16
- 0xfffffe000a9499e4: cmp w21, w8
- 0xfffffe000a9499e8: b.eq 0xfffffe000a949e2c
- 0xfffffe000a9499ec: mov w8, #0x6820
- 0xfffffe000a9499f0: movk w8, #0x6170, lsl #16
- 0xfffffe000a9499f4: b 0xfffffe000a949e24
+ 0xfffffe000a96f090: b.gt 0xfffffe000a96f4bc
+ 0xfffffe000a96f094: mov w8, #0x94bc
+ 0xfffffe000a96f098: movk w8, #0x8c8f, lsl #16
+ 0xfffffe000a96f09c: add w8, w21, w8
+ 0xfffffe000a96f0a0: cmp w8, #0xe
+ 0xfffffe000a96f0a4: b.hi 0xfffffe000a96f0bc
+ 0xfffffe000a96f0a8: mov w9, #0x1
+ 0xfffffe000a96f0ac: lsl w8, w9, w8
+ 0xfffffe000a96f0b0: mov w9, #0x4801
+ 0xfffffe000a96f0b4: tst w8, w9
+ 0xfffffe000a96f0b8: b.ne 0xfffffe000a96f4dc
+ 0xfffffe000a96f0bc: mov w8, #0x6461
+ 0xfffffe000a96f0c0: movk w8, #0x736e, lsl #16
+ 0xfffffe000a96f0c4: b 0xfffffe000a96f4d4
  ... (27 changed ops total, truncated)
```
##### `0xfffffe000a94acb0` → `0xfffffe000a970360` (151 → 144 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a94ad1c: mov x20, x0
- 0xfffffe000a94ad20: cbnz w0, 0xfffffe000a94aea8
+ 0xfffffe000a9703d0: cbnz w0, 0xfffffe000a97053c
  0xfffffe000a94ad78: cmp w1, w8
- 0xfffffe000a94ad7c: b.ne 0xfffffe000a94aedc
+ 0xfffffe000a97042c: b.ne 0xfffffe000a970578
  0xfffffe000a94ae2c: cmp w1, w8
- 0xfffffe000a94ae30: b.ne 0xfffffe000a94aeec
+ 0xfffffe000a9704e0: b.ne 0xfffffe000a970580
  0xfffffe000a94ae3c: ldr w1, [x19, #0x8]
- 0xfffffe000a94ae40: mov w8, #0x5041
- 0xfffffe000a94ae44: movk w8, #0x6961, lsl #16
- 0xfffffe000a94ae48: cmp w1, w8
- 0xfffffe000a94ae4c: b.gt 0xfffffe000a94ae6c
  0xfffffe000a94ae58: cmp w1, w8
- 0xfffffe000a94ae5c: b.eq 0xfffffe000a94ae8c
- 0xfffffe000a94ae60: mov w8, #0x4d41
- 0xfffffe000a94ae64: movk w8, #0x6961, lsl #16
- 0xfffffe000a94ae68: b 0xfffffe000a94ae84
+ 0xfffffe000a9704fc: b.eq 0xfffffe000a970520
  0xfffffe000a94ae84: cmp w1, w8
- 0xfffffe000a94ae88: b.ne 0xfffffe000a94aee4
+ 0xfffffe000a97051c: b.ne 0xfffffe000a970570
  0xfffffe000a94aed0: add sp, sp, #0x120
- 0xfffffe000a94aed4: retabsppc 0xfffffe000a94acb4
+ 0xfffffe000a970568: retabsppc 0xfffffe000a970364
  0xfffffe000a94aed8: bl 0xfffffe000a94d4dc
- 0xfffffe000a94aedc: mov w8, #0xa87
+ 0xfffffe000a970570: mov w8, #0xb76
  0xfffffe000a94aee0: b 0xfffffe000a94aef0
- 0xfffffe000a94aee4: mov w8, #0xb9a
+ 0xfffffe000a970578: mov w8, #0xa66
  0xfffffe000a94aee8: b 0xfffffe000a94aef0
- 0xfffffe000a94aeec: mov w8, #0xb04
+ 0xfffffe000a970580: mov w8, #0xae3
```
##### `0xfffffe000a94af0c` → `0xfffffe000a9705a0` (170 → 163 instrs)
```diff
  0xfffffe000a94af80: mov x20, x0
- 0xfffffe000a94af84: cbnz w0, 0xfffffe000a94b168
+ 0xfffffe000a970618: cbnz w0, 0xfffffe000a9707e0
  0xfffffe000a94affc: cmp w8, w9
- 0xfffffe000a94b000: b.ne 0xfffffe000a94b19c
+ 0xfffffe000a970694: b.ne 0xfffffe000a97081c
  0xfffffe000a94b0bc: cmp w8, w9
- 0xfffffe000a94b0c0: b.ne 0xfffffe000a94b1ac
+ 0xfffffe000a970754: b.ne 0xfffffe000a970824
  0xfffffe000a94b0d8: ldr w8, [sp]
- 0xfffffe000a94b0dc: mov w9, #0x5041
- 0xfffffe000a94b0e0: movk w9, #0x6961, lsl #16
- 0xfffffe000a94b0e4: cmp w8, w9
- 0xfffffe000a94b0e8: b.gt 0xfffffe000a94b108
  0xfffffe000a94b0f4: cmp w8, w9
- 0xfffffe000a94b0f8: b.eq 0xfffffe000a94b128
- 0xfffffe000a94b0fc: mov w9, #0x4d41
- 0xfffffe000a94b100: movk w9, #0x6961, lsl #16
- 0xfffffe000a94b104: b 0xfffffe000a94b120
+ 0xfffffe000a97077c: b.eq 0xfffffe000a9707a0
  0xfffffe000a94b120: cmp w8, w9
- 0xfffffe000a94b124: b.ne 0xfffffe000a94b1a4
+ 0xfffffe000a97079c: b.ne 0xfffffe000a970814
  0xfffffe000a94b190: add sp, sp, #0x140
- 0xfffffe000a94b194: retabsppc 0xfffffe000a94af10
+ 0xfffffe000a97080c: retabsppc 0xfffffe000a9705a4
```
##### `0xfffffe000a949708` → `0xfffffe000a96edd0` (22 → 22 instrs)
```diff
  0xfffffe000a949720: mov x19, x0
- 0xfffffe000a949724: mov x1, #0xd12d
- 0xfffffe000a949728: movk x1, #0x5e1c, lsl #16
- 0xfffffe000a94972c: movk x1, #0x9c2b, lsl #32
- 0xfffffe000a949730: movk x1, #0xfcc, lsl #48
+ 0xfffffe000a96edec: mov x1, #0x20f2
+ 0xfffffe000a96edf0: movk x1, #0x352e, lsl #16
+ 0xfffffe000a96edf4: movk x1, #0x2a5e, lsl #32
+ 0xfffffe000a96edf8: movk x1, #0xad89, lsl #48
  0xfffffe000a949758: ldp x20, x19, [sp], #0x20
- 0xfffffe000a94975c: retabsppc 0xfffffe000a94970c
+ 0xfffffe000a96ee24: retabsppc 0xfffffe000a96edd4
```
##### `0xfffffe000a949760` → `0xfffffe000a96ee28` (29 → 29 instrs)
```diff
  0xfffffe000a949784: mov x20, x0
- 0xfffffe000a949788: mov x1, #0xd12d
- 0xfffffe000a94978c: movk x1, #0x5e1c, lsl #16
- 0xfffffe000a949790: movk x1, #0x9c2b, lsl #32
- 0xfffffe000a949794: movk x1, #0xfcc, lsl #48
+ 0xfffffe000a96ee50: mov x1, #0x20f2
+ 0xfffffe000a96ee54: movk x1, #0x352e, lsl #16
+ 0xfffffe000a96ee58: movk x1, #0x2a5e, lsl #32
+ 0xfffffe000a96ee5c: movk x1, #0xad89, lsl #48
  0xfffffe000a9497cc: ldp x22, x21, [sp], #0x30
- 0xfffffe000a9497d0: retabsppc 0xfffffe000a949764
+ 0xfffffe000a96ee98: retabsppc 0xfffffe000a96ee2c
```
##### `0xfffffe000a94981c` → `0xfffffe000a96eee4` (47 → 47 instrs)
```diff
  0xfffffe000a949840: mov x21, x0
- 0xfffffe000a949844: mov x1, #0xd12d
- 0xfffffe000a949848: movk x1, #0x5e1c, lsl #16
- 0xfffffe000a94984c: movk x1, #0x9c2b, lsl #32
- 0xfffffe000a949850: movk x1, #0xfcc, lsl #48
+ 0xfffffe000a96ef0c: mov x1, #0x20f2
+ 0xfffffe000a96ef10: movk x1, #0x352e, lsl #16
+ 0xfffffe000a96ef14: movk x1, #0x2a5e, lsl #32
+ 0xfffffe000a96ef18: movk x1, #0xad89, lsl #48
  0xfffffe000a9498d0: add sp, sp, #0x60
- 0xfffffe000a9498d4: retabsppc 0xfffffe000a949820
+ 0xfffffe000a96ef9c: retabsppc 0xfffffe000a96eee8
```
##### `0xfffffe000a94a718` → `0xfffffe000a96fdc8` (139 → 139 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a94a8d8: add sp, sp, #0x120
- 0xfffffe000a94a8dc: retabsppc 0xfffffe000a94a71c
+ 0xfffffe000a96ff8c: retabsppc 0xfffffe000a96fdcc
  0xfffffe000a94a8e0: bl 0xfffffe000a94d4dc
- 0xfffffe000a94a8e4: mov w9, #0x919
+ 0xfffffe000a96ff94: mov w9, #0x8f8
  0xfffffe000a94a8f8: b 0xfffffe000a94a938
- 0xfffffe000a94a8fc: mov w9, #0x961
+ 0xfffffe000a96ffac: mov w9, #0x940
  0xfffffe000a94a918: bl 0xfffffe000a94d51c
- 0xfffffe000a94a91c: mov w8, #0x8bc
+ 0xfffffe000a96ffcc: mov w8, #0x89b
  0xfffffe000a94a920: b 0xfffffe000a94a928
- 0xfffffe000a94a924: mov w8, #0x831
+ 0xfffffe000a96ffd4: mov w8, #0x810
```
##### `0xfffffe000a94c73c` → `0xfffffe000a971f3c` (102 → 102 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a94c868: add sp, sp, #0x50
- 0xfffffe000a94c86c: autibsppc 0xfffffe000a94c740
+ 0xfffffe000a97206c: autibsppc 0xfffffe000a971f40
  0xfffffe000a94c870: b 0xfffffe000a94d6fc
- 0xfffffe000a94c874: mov w9, #0x919
+ 0xfffffe000a972074: mov w9, #0x8f8
  0xfffffe000a94c888: b 0xfffffe000a94c8c8
- 0xfffffe000a94c88c: mov w9, #0x961
+ 0xfffffe000a97208c: mov w9, #0x940
  0xfffffe000a94c8a8: bl 0xfffffe000a94d51c
- 0xfffffe000a94c8ac: mov w8, #0x8bc
+ 0xfffffe000a9720ac: mov w8, #0x89b
  0xfffffe000a94c8b0: b 0xfffffe000a94c8b8
- 0xfffffe000a94c8b4: mov w8, #0x831
+ 0xfffffe000a9720b4: mov w8, #0x810
```
##### `0xfffffe000a94a944` → `0xfffffe000a96fff4` (152 → 152 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffe000a94ab60: add sp, sp, #0x130
- 0xfffffe000a94ab64: retabsppc 0xfffffe000a94a948
+ 0xfffffe000a970214: retabsppc 0xfffffe000a96fff8
  0xfffffe000a94ab70: bl 0xfffffe000a94d27c
- 0xfffffe000a94ab74: mov w9, #0x979
+ 0xfffffe000a970224: mov w9, #0x958
```
##### `0xfffffe000a94b514` → `0xfffffe000a970b8c` (93 → 93 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a94b65c: add sp, sp, #0x120
- 0xfffffe000a94b660: retabsppc 0xfffffe000a94b518
+ 0xfffffe000a970cd8: retabsppc 0xfffffe000a970b90
  0xfffffe000a94b664: bl 0xfffffe000a94d4dc
- 0xfffffe000a94b668: mov w8, #0xe53
+ 0xfffffe000a970ce0: mov w8, #0xe27
```
##### `0xfffffe000a94c8d4` → `0xfffffe000a9720d4` (101 → 101 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffe000a94ca28: add sp, sp, #0x60
- 0xfffffe000a94ca2c: retabsppc 0xfffffe000a94c8d8
+ 0xfffffe000a97222c: retabsppc 0xfffffe000a9720d8
  0xfffffe000a94ca34: bl 0xfffffe000a94d27c
- 0xfffffe000a94ca38: mov w9, #0x979
+ 0xfffffe000a972238: mov w9, #0x958
```
##### `0xfffffe000a9478c0` → `0xfffffe000a96cfa0` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a947904: ldp x29, x30, [sp], #0x10
- 0xfffffe000a947908: retabsppc 0xfffffe000a9478c4
+ 0xfffffe000a96cfe8: retabsppc 0xfffffe000a96cfa4
```
##### `0xfffffe000a947914` → `0xfffffe000a96cff4` (15 → 15 instrs)
```diff
  0xfffffe000a947948: ldp x29, x30, [sp], #0x10
- 0xfffffe000a94794c: retabsppc 0xfffffe000a947918
+ 0xfffffe000a96d02c: retabsppc 0xfffffe000a96cff8
```
##### `0xfffffe000a947950` → `0xfffffe000a96d030` (15 → 15 instrs)
```diff
  0xfffffe000a947984: ldp x29, x30, [sp], #0x10
- 0xfffffe000a947988: retabsppc 0xfffffe000a947954
+ 0xfffffe000a96d068: retabsppc 0xfffffe000a96d034
```
##### `0xfffffe000a94798c` → `0xfffffe000a96d06c` (38 → 38 instrs)
```diff
  0xfffffe000a947a18: ldp x20, x19, [sp], #0x20
- 0xfffffe000a947a1c: autibsppc 0xfffffe000a947990
+ 0xfffffe000a96d0fc: autibsppc 0xfffffe000a96d070
```
##### `0xfffffe000a947a24` → `0xfffffe000a96d104` (38 → 38 instrs)
```diff
  0xfffffe000a947ab0: ldp x20, x19, [sp], #0x20
- 0xfffffe000a947ab4: autibsppc 0xfffffe000a947a28
+ 0xfffffe000a96d194: autibsppc 0xfffffe000a96d108
```
##### `0xfffffe000a947abc` → `0xfffffe000a96d19c` (15 → 15 instrs)
```diff
  0xfffffe000a947aec: ldp x20, x19, [sp], #0x20
- 0xfffffe000a947af0: autibsppc 0xfffffe000a947ac0
+ 0xfffffe000a96d1d0: autibsppc 0xfffffe000a96d1a0
```
##### `0xfffffe000a947b20` → `0xfffffe000a96d200` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a947b64: ldp x29, x30, [sp], #0x10
- 0xfffffe000a947b68: retabsppc 0xfffffe000a947b24
+ 0xfffffe000a96d248: retabsppc 0xfffffe000a96d204
```
##### `0xfffffe000a947b6c` → `0xfffffe000a96d24c` (28 → 28 instrs)
```diff
  0xfffffe000a947bd4: ldp x20, x19, [sp], #0x20
- 0xfffffe000a947bd8: retabsppc 0xfffffe000a947b70
+ 0xfffffe000a96d2b8: retabsppc 0xfffffe000a96d250
```
##### `0xfffffe000a947bf0` → `0xfffffe000a96d2d0` (24 → 24 instrs)
```diff
  0xfffffe000a947c48: ldp x20, x19, [sp], #0x20
- 0xfffffe000a947c4c: retabsppc 0xfffffe000a947bf4
+ 0xfffffe000a96d32c: retabsppc 0xfffffe000a96d2d4
```
##### `0xfffffe000a947c50` → `0xfffffe000a96d330` (24 → 24 instrs)
```diff
  0xfffffe000a947ca8: ldp x20, x19, [sp], #0x20
- 0xfffffe000a947cac: retabsppc 0xfffffe000a947c54
+ 0xfffffe000a96d38c: retabsppc 0xfffffe000a96d334
```
##### `0xfffffe000a947cb0` → `0xfffffe000a96d390` (156 → 156 instrs)
```diff
  0xfffffe000a947f18: add sp, sp, #0x40
- 0xfffffe000a947f1c: retabsppc 0xfffffe000a947cb4
+ 0xfffffe000a96d5fc: retabsppc 0xfffffe000a96d394
```
##### `0xfffffe000a947f20` → `0xfffffe000a96d600` (56 → 56 instrs)
```diff
  0xfffffe000a947ff8: add sp, sp, #0xa0
- 0xfffffe000a947ffc: retabsppc 0xfffffe000a947f24
+ 0xfffffe000a96d6dc: retabsppc 0xfffffe000a96d604
```
##### `0xfffffe000a948000` → `0xfffffe000a96d6e0` (106 → 106 instrs)
```diff
  0xfffffe000a948178: add sp, sp, #0x70
- 0xfffffe000a94817c: retabsppc 0xfffffe000a948004
+ 0xfffffe000a96d85c: retabsppc 0xfffffe000a96d6e4
```
##### `0xfffffe000a9481a8` → `0xfffffe000a96d888` (21 → 21 instrs)
```diff
  0xfffffe000a9481f4: add sp, sp, #0x30
- 0xfffffe000a9481f8: retabsppc 0xfffffe000a9481ac
+ 0xfffffe000a96d8d8: retabsppc 0xfffffe000a96d88c
```
##### `0xfffffe000a948220` → `0xfffffe000a96d900` (21 → 21 instrs)
```diff
  0xfffffe000a94826c: add sp, sp, #0x30
- 0xfffffe000a948270: retabsppc 0xfffffe000a948224
+ 0xfffffe000a96d950: retabsppc 0xfffffe000a96d904
```
##### `0xfffffe000a948274` → `0xfffffe000a96d954` (18 → 18 instrs)
```diff
  0xfffffe000a9482b0: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9482b4: autibsppc 0xfffffe000a948278
+ 0xfffffe000a96d994: autibsppc 0xfffffe000a96d958
```
##### `0xfffffe000a9482bc` → `0xfffffe000a96d99c` (15 → 15 instrs)
```diff
  0xfffffe000a9482ec: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9482f0: autibsppc 0xfffffe000a9482c0
+ 0xfffffe000a96d9d0: autibsppc 0xfffffe000a96d9a0
```
##### `0xfffffe000a948300` → `0xfffffe000a96d9e0` (21 → 21 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a94834c: ldp x29, x30, [sp], #0x10
- 0xfffffe000a948350: retabsppc 0xfffffe000a948304
+ 0xfffffe000a96da30: retabsppc 0xfffffe000a96d9e4
```
##### `0xfffffe000a948364` → `0xfffffe000a96da44` (7 → 7 instrs — refs: '/Library/Caches/com.apple.xbs/FC30A6DA-7908-478A-BB11-968B80', '/Library/Caches/com.apple.xbs/E09B40F7-0D75-4ECD-B640-2994AC')
```diff
  0xfffffe000a948368: adrp x8, 0xfffffe0007da5000
- 0xfffffe000a94836c: add x8, x8, #0x30a
+ 0xfffffe000a96da4c: add x8, x8, #0xaaa
```
##### `0xfffffe000a9483b0` → `0xfffffe000a96da90` (51 → 51 instrs)
```diff
  0xfffffe000a948470: add sp, sp, #0xf0
- 0xfffffe000a948474: retabsppc 0xfffffe000a9483b4
+ 0xfffffe000a96db54: retabsppc 0xfffffe000a96da94
```
##### `0xfffffe000a94847c` → `0xfffffe000a96db5c` (65 → 65 instrs)
```diff
  0xfffffe000a948574: add sp, sp, #0x110
- 0xfffffe000a948578: retabsppc 0xfffffe000a948480
+ 0xfffffe000a96dc58: retabsppc 0xfffffe000a96db60
```
##### `0xfffffe000a94896c` → `0xfffffe000a96e04c` (230 → 230 instrs)
```diff
  0xfffffe000a948cf4: add sp, sp, #0x150
- 0xfffffe000a948cf8: retabsppc 0xfffffe000a948970
+ 0xfffffe000a96e3d8: retabsppc 0xfffffe000a96e050
```
##### `0xfffffe000a949044` → `0xfffffe000a96e70c` (13 → 13 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a949054: mov w8, w1
- 0xfffffe000a949058: mov w9, #0x33f
+ 0xfffffe000a96e720: mov w9, #0x336
```
</details>

#### Removed Functions (1)

| Old VA | Instrs | Referenced Strings |
| :--- | ---: | :--- |
| `0xfffffe000a94ca68` | `81` | — |

## `com.apple.driver.IODARTFamily` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe00079c53b0` → `0xfffffe00079cfaa0`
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
| `0xfffffe000a039a50` | `0xfffffe000a05b120` | `280 → 280` | `7` | — |
| `0xfffffe000a044764` | `0xfffffe000a065e34` | `375 → 375` | `4` | `callPlatformFunction`, `IODARTMapper`, `(%s) %s::%s: passed object %p is not IODARTVMAllocator\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a03a8f0` | `0xfffffe000a05bfc0` | `30 → 30` | `2` | — |
| `0xfffffe000a03f920` | `0xfffffe000a060ff0` | `95 → 95` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a03fed4` | `0xfffffe000a0615a4` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a03ff58` | `0xfffffe000a061628` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a040464` | `0xfffffe000a061b34` | `78 → 78` | `2` | `_iomdCacheReclaimStop`, `IODARTMapper`, `(%s) %s::%s: result=%d,_reclaimScheduled=%d\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a042a20` | `0xfffffe000a0640f0` | `112 → 112` | `2` | `_iovmFree`, `IODARTMapper`, `(%s) %s::%s: free request at 0x%08x has different number of clie…`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a048f44` | `0xfffffe000a06a614` | `388 → 388` | `2` | `retrieveVMLimits`, `externalMethod`, `IODARTMapperClient`, `(%s) %s::%s: GetAllocations: no structure or descriptor\n` |
| `0xfffffe000a0378d0` | `0xfffffe000a058fa0` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a037924` | `0xfffffe000a058ff4` | `17 → 17` | `1` | `dead-mappings` |
| `0xfffffe000a037980` | `0xfffffe000a059050` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a037a04` | `0xfffffe000a0590d4` | `367 → 367` | `1` | `dart-options`, `smmu-options`, `manual-availability`, `relaxed-rw-protections`, +12 more |
| `0xfffffe000a037fc0` | `0xfffffe000a059690` | `31 → 31` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a03803c` | `0xfffffe000a05970c` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0381a0` | `0xfffffe000a059870` | `45 → 45` | `1` | — |
| `0xfffffe000a038254` | `0xfffffe000a059924` | `13 → 13` | `1` | — |
| `0xfffffe000a0382a4` | `0xfffffe000a059974` | `39 → 39` | `1` | — |
| `0xfffffe000a038340` | `0xfffffe000a059a10` | `60 → 60` | `1` | — |
| `0xfffffe000a038430` | `0xfffffe000a059b00` | `39 → 39` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0384fc` | `0xfffffe000a059bcc` | `209 → 209` | `1` | `pt-region-%d`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a038840` | `0xfffffe000a059f10` | `83 → 83` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a03898c` | `0xfffffe000a05a05c` | `77 → 77` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a038ac0` | `0xfffffe000a05a190` | `109 → 109` | `1` | `%s(%d): L%u(%d) page table @ %p:\n`, `  %016llx`, `%s L%u(%d): %04X:`, `%s\n` |
| `0xfffffe000a038c74` | `0xfffffe000a05a344` | `50 → 50` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a038d3c` | `0xfffffe000a05a40c` | `648 → 648` | `1` | `real-time`, `l%u-tt-%u`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, +3 more |
| `0xfffffe000a0397a8` | `0xfffffe000a05ae78` | `57 → 57` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a0398d8` | `0xfffffe000a05afa8` | `43 → 43` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0399a8` | `0xfffffe000a05b078` | `42 → 42` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a039eb0` | `0xfffffe000a05b580` | `40 → 40` | `1` | — |
| `0xfffffe000a039f68` | `0xfffffe000a05b638` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a03a0cc` | `0xfffffe000a05b79c` | `171 → 171` | `1` | `_errorHandlerUnregister`, `IODART`, `(%s) %s::%s: client_function=%p,%p clientObject=%p,%p clientOpti…`, `/IODART.cpp`, +1 more |
| `0xfffffe000a03a3b4` | `0xfffffe000a05ba84` | `13 → 13` | `1` | — |
| `0xfffffe000a03a3e8` | `0xfffffe000a05bab8` | `19 → 19` | `1` | — |
| `0xfffffe000a03a4bc` | `0xfffffe000a05bb8c` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a03a510` | `0xfffffe000a05bbe0` | `14 → 14` | `1` | — |
| `0xfffffe000a03a548` | `0xfffffe000a05bc18` | `14 → 14` | `1` | — |
| `0xfffffe000a03a590` | `0xfffffe000a05bc60` | `15 → 15` | `1` | — |
| `0xfffffe000a03a5f4` | `0xfffffe000a05bcc4` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a03a640` | `0xfffffe000a05bd10` | `27 → 27` | `1` | — |
| `0xfffffe000a03a6c0` | `0xfffffe000a05bd90` | `23 → 23` | `1` | — |
| `0xfffffe000a03a71c` | `0xfffffe000a05bdec` | `23 → 23` | `1` | — |
| `0xfffffe000a03a778` | `0xfffffe000a05be48` | `27 → 27` | `1` | — |
| `0xfffffe000a03a7e4` | `0xfffffe000a05beb4` | `45 → 45` | `1` | — |
| `0xfffffe000a03a898` | `0xfffffe000a05bf68` | `22 → 22` | `1` | — |
| `0xfffffe000a03aa38` | `0xfffffe000a05c108` | `38 → 38` | `1` | `IODART`, `IODARTMapperNub` |
| `0xfffffe000a03aad0` | `0xfffffe000a05c1a0` | `12 → 12` | `1` | — |
| `0xfffffe000a03ab1c` | `0xfffffe000a05c1ec` | `19 → 19` | `1` | `IODARTClient` |
| `0xfffffe000a03ab70` | `0xfffffe000a05c240` | `14 → 14` | `1` | — |
| `0xfffffe000a03aba8` | `0xfffffe000a05c278` | `14 → 14` | `1` | — |
| `0xfffffe000a03abf0` | `0xfffffe000a05c2c0` | `15 → 15` | `1` | — |
| `0xfffffe000a03ac54` | `0xfffffe000a05c324` | `19 → 19` | `1` | `IODARTClient` |
| `0xfffffe000a03aca0` | `0xfffffe000a05c370` | `27 → 27` | `1` | — |
| `0xfffffe000a03ad20` | `0xfffffe000a05c3f0` | `23 → 23` | `1` | — |
| `0xfffffe000a03ad7c` | `0xfffffe000a05c44c` | `23 → 23` | `1` | — |
| `0xfffffe000a03ade0` | `0xfffffe000a05c4b0` | `33 → 33` | `1` | — |
| `0xfffffe000a03ae64` | `0xfffffe000a05c534` | `77 → 77` | `1` | `destroyMapper` |
| `0xfffffe000a03af98` | `0xfffffe000a05c668` | `32 → 32` | `1` | — |
| `0xfffffe000a03b018` | `0xfffffe000a05c6e8` | `96 → 96` | `1` | `_mapClientBuffer`, `IODARTClient`, `(%s) %s::%s: descriptor map failed\n`, `/IODARTClient.cpp`, +1 more |
| `0xfffffe000a03b198` | `0xfffffe000a05c868` | `62 → 62` | `1` | — |
| … | … | … | … | _154 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 214)</i></summary>

##### `0xfffffe000a039a50` → `0xfffffe000a05b120` (280 → 280 instrs)
```diff
  0xfffffe000a039afc: ldp x26, x25, [sp], #0x50
- 0xfffffe000a039b00: autibsppc 0xfffffe000a039a54
+ 0xfffffe000a05b1d0: autibsppc 0xfffffe000a05b124
  0xfffffe000a039b48: ldp x26, x25, [sp], #0x50
- 0xfffffe000a039b4c: autibsppc 0xfffffe000a039a54
+ 0xfffffe000a05b21c: autibsppc 0xfffffe000a05b124
  0xfffffe000a039b80: ldp x26, x25, [sp], #0x50
- 0xfffffe000a039b84: retabsppc 0xfffffe000a039a54
+ 0xfffffe000a05b254: retabsppc 0xfffffe000a05b124
  0xfffffe000a039c6c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a039c70: autibsppc 0xfffffe000a039a54
+ 0xfffffe000a05b340: autibsppc 0xfffffe000a05b124
  0xfffffe000a039d40: ldp x26, x25, [sp], #0x50
- 0xfffffe000a039d44: autibsppc 0xfffffe000a039a54
+ 0xfffffe000a05b414: autibsppc 0xfffffe000a05b124
  0xfffffe000a039de8: ldp x26, x25, [sp], #0x50
- 0xfffffe000a039dec: autibsppc 0xfffffe000a039a54
+ 0xfffffe000a05b4bc: autibsppc 0xfffffe000a05b124
  0xfffffe000a039e9c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a039ea0: autibsppc 0xfffffe000a039a54
+ 0xfffffe000a05b570: autibsppc 0xfffffe000a05b124
```
##### `0xfffffe000a044764` → `0xfffffe000a065e34` (375 → 375 instrs — refs: 'callPlatformFunction', 'IODARTMapper', '(%s) %s::%s: passed object %p is not IODARTVMAllocator\n')
```diff
  0xfffffe000a0449c8: add sp, sp, #0x90
- 0xfffffe000a0449cc: autibsppc 0xfffffe000a044768
+ 0xfffffe000a06609c: autibsppc 0xfffffe000a065e38
  0xfffffe000a044a60: add sp, sp, #0x90
- 0xfffffe000a044a64: autibsppc 0xfffffe000a044768
+ 0xfffffe000a066134: autibsppc 0xfffffe000a065e38
  0xfffffe000a044b6c: add sp, sp, #0x90
- 0xfffffe000a044b70: retabsppc 0xfffffe000a044768
+ 0xfffffe000a066240: retabsppc 0xfffffe000a065e38
  0xfffffe000a044bb0: add sp, sp, #0x90
- 0xfffffe000a044bb4: autibsppc 0xfffffe000a044768
+ 0xfffffe000a066284: autibsppc 0xfffffe000a065e38
```
##### `0xfffffe000a03a8f0` → `0xfffffe000a05bfc0` (30 → 30 instrs)
```diff
  0xfffffe000a03a928: ldp x22, x21, [sp], #0x30
- 0xfffffe000a03a92c: retabsppc 0xfffffe000a03a8f4
+ 0xfffffe000a05bffc: retabsppc 0xfffffe000a05bfc4
  0xfffffe000a03a954: ldp x22, x21, [sp], #0x30
- 0xfffffe000a03a958: autibsppc 0xfffffe000a03a8f4
+ 0xfffffe000a05c028: autibsppc 0xfffffe000a05bfc4
```
##### `0xfffffe000a03f920` → `0xfffffe000a060ff0` (95 → 95 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a03f96c: add sp, sp, #0x40
- 0xfffffe000a03f970: retabsppc 0xfffffe000a03f924
+ 0xfffffe000a061040: retabsppc 0xfffffe000a060ff4
  0xfffffe000a03fa38: add sp, sp, #0x40
- 0xfffffe000a03fa3c: autibsppc 0xfffffe000a03f924
+ 0xfffffe000a06110c: autibsppc 0xfffffe000a060ff4
```
##### `0xfffffe000a03fed4` → `0xfffffe000a0615a4` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a03ff18: add sp, sp, #0x40
- 0xfffffe000a03ff1c: autibsppc 0xfffffe000a03fed8
+ 0xfffffe000a0615ec: autibsppc 0xfffffe000a0615a8
  0xfffffe000a03ff2c: add sp, sp, #0x40
- 0xfffffe000a03ff30: retabsppc 0xfffffe000a03fed8
+ 0xfffffe000a061600: retabsppc 0xfffffe000a0615a8
```
##### `0xfffffe000a03ff58` → `0xfffffe000a061628` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a03ff9c: add sp, sp, #0x40
- 0xfffffe000a03ffa0: autibsppc 0xfffffe000a03ff5c
+ 0xfffffe000a061670: autibsppc 0xfffffe000a06162c
  0xfffffe000a03ffb0: add sp, sp, #0x40
- 0xfffffe000a03ffb4: retabsppc 0xfffffe000a03ff5c
+ 0xfffffe000a061684: retabsppc 0xfffffe000a06162c
```
##### `0xfffffe000a040464` → `0xfffffe000a061b34` (78 → 78 instrs — refs: '_iomdCacheReclaimStop', 'IODARTMapper', '(%s) %s::%s: result=%d,_reclaimScheduled=%d\n')
```diff
  0xfffffe000a04052c: add sp, sp, #0x50
- 0xfffffe000a040530: retabsppc 0xfffffe000a040468
+ 0xfffffe000a061c00: retabsppc 0xfffffe000a061b38
  0xfffffe000a04056c: add sp, sp, #0x50
- 0xfffffe000a040570: autibsppc 0xfffffe000a040468
+ 0xfffffe000a061c40: autibsppc 0xfffffe000a061b38
```
##### `0xfffffe000a042a20` → `0xfffffe000a0640f0` (112 → 112 instrs — refs: '_iovmFree', 'IODARTMapper', '(%s) %s::%s: free request at 0x%08x has different number of ')
```diff
  0xfffffe000a042af8: add sp, sp, #0xa0
- 0xfffffe000a042afc: autibsppc 0xfffffe000a042a24
+ 0xfffffe000a0641cc: autibsppc 0xfffffe000a0640f4
  0xfffffe000a042bb4: add sp, sp, #0xa0
- 0xfffffe000a042bb8: retabsppc 0xfffffe000a042a24
+ 0xfffffe000a064288: retabsppc 0xfffffe000a0640f4
```
##### `0xfffffe000a048f44` → `0xfffffe000a06a614` (388 → 388 instrs — refs: 'retrieveVMLimits', 'externalMethod', 'IODARTMapperClient')
```diff
  0xfffffe000a049360: add sp, sp, #0xa0
- 0xfffffe000a049364: autibsppc 0xfffffe000a048f48
+ 0xfffffe000a06aa34: autibsppc 0xfffffe000a06a618
  0xfffffe000a0493ac: add sp, sp, #0xa0
- 0xfffffe000a0493b0: retabsppc 0xfffffe000a048f48
+ 0xfffffe000a06aa80: retabsppc 0xfffffe000a06a618
```
##### `0xfffffe000a0378d0` → `0xfffffe000a058fa0` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a037914: ldp x29, x30, [sp], #0x10
- 0xfffffe000a037918: retabsppc 0xfffffe000a0378d4
+ 0xfffffe000a058fe8: retabsppc 0xfffffe000a058fa4
```
##### `0xfffffe000a037924` → `0xfffffe000a058ff4` (17 → 17 instrs — refs: 'dead-mappings')
```diff
  0xfffffe000a037960: ldp x29, x30, [sp], #0x10
- 0xfffffe000a037964: retabsppc 0xfffffe000a037928
+ 0xfffffe000a059034: retabsppc 0xfffffe000a058ff8
```
##### `0xfffffe000a037980` → `0xfffffe000a059050` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a0379c4: ldp x29, x30, [sp], #0x10
- 0xfffffe000a0379c8: retabsppc 0xfffffe000a037984
+ 0xfffffe000a059098: retabsppc 0xfffffe000a059054
```
##### `0xfffffe000a037a04` → `0xfffffe000a0590d4` (367 → 367 instrs — refs: 'dart-options', 'smmu-options', 'manual-availability')
```diff
  0xfffffe000a037f14: add sp, sp, #0x60
- 0xfffffe000a037f18: retabsppc 0xfffffe000a037a08
+ 0xfffffe000a0595e8: retabsppc 0xfffffe000a0590d8
```
##### `0xfffffe000a037fc0` → `0xfffffe000a059690` (31 → 31 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a038004: add sp, sp, #0x30
- 0xfffffe000a038008: retabsppc 0xfffffe000a037fc4
+ 0xfffffe000a0596d8: retabsppc 0xfffffe000a059694
```
##### `0xfffffe000a03803c` → `0xfffffe000a05970c` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a038168: add sp, sp, #0x50
- 0xfffffe000a03816c: autibsppc 0xfffffe000a038040
+ 0xfffffe000a05983c: autibsppc 0xfffffe000a059710
```
##### `0xfffffe000a0381a0` → `0xfffffe000a059870` (45 → 45 instrs)
```diff
  0xfffffe000a03824c: ldp x22, x21, [sp], #0x30
- 0xfffffe000a038250: retabsppc 0xfffffe000a0381a4
+ 0xfffffe000a059920: retabsppc 0xfffffe000a059874
```
##### `0xfffffe000a038254` → `0xfffffe000a059924` (13 → 13 instrs)
```diff
  0xfffffe000a038280: ldp x20, x19, [sp], #0x20
- 0xfffffe000a038284: retabsppc 0xfffffe000a038258
+ 0xfffffe000a059954: retabsppc 0xfffffe000a059928
```
##### `0xfffffe000a0382a4` → `0xfffffe000a059974` (39 → 39 instrs)
```diff
  0xfffffe000a038334: ldp x22, x21, [sp], #0x30
- 0xfffffe000a038338: autibsppc 0xfffffe000a0382a4
+ 0xfffffe000a059a08: autibsppc 0xfffffe000a059974
```
##### `0xfffffe000a038340` → `0xfffffe000a059a10` (60 → 60 instrs)
```diff
  0xfffffe000a038428: ldp x22, x21, [sp], #0x30
- 0xfffffe000a03842c: retabsppc 0xfffffe000a038344
+ 0xfffffe000a059afc: retabsppc 0xfffffe000a059a14
```
##### `0xfffffe000a038430` → `0xfffffe000a059b00` (39 → 39 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0384a0: add sp, sp, #0x40
- 0xfffffe000a0384a4: retabsppc 0xfffffe000a038434
+ 0xfffffe000a059b74: retabsppc 0xfffffe000a059b04
```
##### `0xfffffe000a0384fc` → `0xfffffe000a059bcc` (209 → 209 instrs — refs: 'pt-region-%d', '/IODART.cpp', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a0387a4: add sp, sp, #0x110
- 0xfffffe000a0387a8: retabsppc 0xfffffe000a038500
+ 0xfffffe000a059e78: retabsppc 0xfffffe000a059bd0
```
##### `0xfffffe000a038840` → `0xfffffe000a059f10` (83 → 83 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a038954: add sp, sp, #0x30
- 0xfffffe000a038958: retabsppc 0xfffffe000a038844
+ 0xfffffe000a05a028: retabsppc 0xfffffe000a059f14
```
##### `0xfffffe000a03898c` → `0xfffffe000a05a05c` (77 → 77 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a038a64: add sp, sp, #0x70
- 0xfffffe000a038a68: retabsppc 0xfffffe000a038990
+ 0xfffffe000a05a138: retabsppc 0xfffffe000a05a060
```
##### `0xfffffe000a038ac0` → `0xfffffe000a05a190` (109 → 109 instrs — refs: '%s(%d): L%u(%d) page table @ %p:\n', '  %016llx', '%s L%u(%d): %04X:')
```diff
  0xfffffe000a038b88: add sp, sp, #0x1a0
- 0xfffffe000a038b8c: retabsppc 0xfffffe000a038ac4
+ 0xfffffe000a05a25c: retabsppc 0xfffffe000a05a194
```
##### `0xfffffe000a038c74` → `0xfffffe000a05a344` (50 → 50 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a038cec: add sp, sp, #0x30
- 0xfffffe000a038cf0: retabsppc 0xfffffe000a038c78
+ 0xfffffe000a05a3c0: retabsppc 0xfffffe000a05a348
```
##### `0xfffffe000a038d3c` → `0xfffffe000a05a40c` (648 → 648 instrs — refs: 'real-time', 'l%u-tt-%u', '/IODART.cpp')
```diff
  0xfffffe000a039690: add sp, sp, #0x130
- 0xfffffe000a039694: retabsppc 0xfffffe000a038d40
+ 0xfffffe000a05ad64: retabsppc 0xfffffe000a05a410
```
##### `0xfffffe000a0397a8` → `0xfffffe000a05ae78` (57 → 57 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a03983c: add sp, sp, #0x30
- 0xfffffe000a039840: retabsppc 0xfffffe000a0397ac
+ 0xfffffe000a05af10: retabsppc 0xfffffe000a05ae7c
```
##### `0xfffffe000a0398d8` → `0xfffffe000a05afa8` (43 → 43 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a039958: add sp, sp, #0x40
- 0xfffffe000a03995c: retabsppc 0xfffffe000a0398dc
+ 0xfffffe000a05b02c: retabsppc 0xfffffe000a05afac
```
##### `0xfffffe000a0399a8` → `0xfffffe000a05b078` (42 → 42 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a039a18: add sp, sp, #0x40
- 0xfffffe000a039a1c: autibsppc 0xfffffe000a0399ac
+ 0xfffffe000a05b0ec: autibsppc 0xfffffe000a05b07c
```
##### `0xfffffe000a039eb0` → `0xfffffe000a05b580` (40 → 40 instrs)
```diff
  0xfffffe000a039f48: ldp x24, x23, [sp], #0x40
- 0xfffffe000a039f4c: retabsppc 0xfffffe000a039eb4
+ 0xfffffe000a05b61c: retabsppc 0xfffffe000a05b584
```
##### `0xfffffe000a039f68` → `0xfffffe000a05b638` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a03a0a0: add sp, sp, #0x70
- 0xfffffe000a03a0a4: retabsppc 0xfffffe000a039f6c
+ 0xfffffe000a05b774: retabsppc 0xfffffe000a05b63c
```
##### `0xfffffe000a03a0cc` → `0xfffffe000a05b79c` (171 → 171 instrs — refs: '_errorHandlerUnregister', 'IODART', '(%s) %s::%s: client_function=%p,%p clientObject=%p,%p client')
```diff
  0xfffffe000a03a33c: add sp, sp, #0xd0
- 0xfffffe000a03a340: retabsppc 0xfffffe000a03a0d0
+ 0xfffffe000a05ba10: retabsppc 0xfffffe000a05b7a0
```
##### `0xfffffe000a03a3b4` → `0xfffffe000a05ba84` (13 → 13 instrs)
```diff
  0xfffffe000a03a3e0: add sp, sp, #0x20
- 0xfffffe000a03a3e4: retabsppc 0xfffffe000a03a3b8
+ 0xfffffe000a05bab4: retabsppc 0xfffffe000a05ba88
```
##### `0xfffffe000a03a3e8` → `0xfffffe000a05bab8` (19 → 19 instrs)
```diff
  0xfffffe000a03a42c: ldp x20, x19, [sp], #0x20
- 0xfffffe000a03a430: retabsppc 0xfffffe000a03a3ec
+ 0xfffffe000a05bb00: retabsppc 0xfffffe000a05babc
```
##### `0xfffffe000a03a4bc` → `0xfffffe000a05bb8c` (19 → 19 instrs — refs: 'IODARTMapperNub')
```diff
  0xfffffe000a03a500: ldp x29, x30, [sp], #0x10
- 0xfffffe000a03a504: retabsppc 0xfffffe000a03a4c0
+ 0xfffffe000a05bbd4: retabsppc 0xfffffe000a05bb90
```
##### `0xfffffe000a03a510` → `0xfffffe000a05bbe0` (14 → 14 instrs)
```diff
  0xfffffe000a03a540: ldp x29, x30, [sp], #0x10
- 0xfffffe000a03a544: retabsppc 0xfffffe000a03a514
+ 0xfffffe000a05bc14: retabsppc 0xfffffe000a05bbe4
```
##### `0xfffffe000a03a548` → `0xfffffe000a05bc18` (14 → 14 instrs)
```diff
  0xfffffe000a03a578: ldp x29, x30, [sp], #0x10
- 0xfffffe000a03a57c: retabsppc 0xfffffe000a03a54c
+ 0xfffffe000a05bc4c: retabsppc 0xfffffe000a05bc1c
```
##### `0xfffffe000a03a590` → `0xfffffe000a05bc60` (15 → 15 instrs)
```diff
  0xfffffe000a03a5c0: ldp x20, x19, [sp], #0x20
- 0xfffffe000a03a5c4: autibsppc 0xfffffe000a03a594
+ 0xfffffe000a05bc94: autibsppc 0xfffffe000a05bc64
```
##### `0xfffffe000a03a5f4` → `0xfffffe000a05bcc4` (19 → 19 instrs — refs: 'IODARTMapperNub')
```diff
  0xfffffe000a03a638: ldp x29, x30, [sp], #0x10
- 0xfffffe000a03a63c: retabsppc 0xfffffe000a03a5f8
+ 0xfffffe000a05bd0c: retabsppc 0xfffffe000a05bcc8
```
##### `0xfffffe000a03a640` → `0xfffffe000a05bd10` (27 → 27 instrs)
```diff
  0xfffffe000a03a6a4: ldp x20, x19, [sp], #0x20
- 0xfffffe000a03a6a8: retabsppc 0xfffffe000a03a644
+ 0xfffffe000a05bd78: retabsppc 0xfffffe000a05bd14
```
</details>
