# DART High-Level Diff: 27.2.1 (24B156) → 27.3 (24C69)

## Kext Overview

| Kext | Status | Functions (Old → New) | Changed / Added / Removed | Strings (+/-) |
| :--- | :--- | :---: | :---: | :---: |
| `com.apple.driver.AudioSharedDARTMapperProxy` | `changed` | `158 → 157` | `87 / +0 / -1` | `+0 / -0` |
| `com.apple.driver.IODARTFamily` | `changed` | `398 → 398` | `214 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.AppleGen3DART` | `added` | — | — | — |
| `com.apple.driver.AppleT8110DART` | `removed` | — | — | — |

## `com.apple.driver.AudioSharedDARTMapperProxy` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe0007da8270` → `0xfffffe0007db6ab0`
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
| `0xfffffe000a99eec4` | `0xfffffe000a9c84bc` | `285 → 279` | `107` | — |
| `0xfffffe000a99c2c4` | `0xfffffe000a9c5924` | `208 → 202` | `106` | — |
| `0xfffffe000a99f57c` | `0xfffffe000a9c8b38` | `90 → 151` | `61` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a99f928` | `0xfffffe000a9c8fb4` | `89 → 150` | `61` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a99f338` | `0xfffffe000a9c8918` | `145 → 136` | `30` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a99f6f0` | `0xfffffe000a9c8da0` | `142 → 133` | `30` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a99ce98` | `0xfffffe000a9c64e0` | `407 → 401` | `27` | — |
| `0xfffffe000a99e270` | `0xfffffe000a9c78a0` | `151 → 144` | `16` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a99e4cc` | `0xfffffe000a9c7ae0` | `170 → 163` | `13` | — |
| `0xfffffe000a99ccc8` | `0xfffffe000a9c6310` | `22 → 22` | `5` | — |
| `0xfffffe000a99cd20` | `0xfffffe000a9c6368` | `29 → 29` | `5` | — |
| `0xfffffe000a99cddc` | `0xfffffe000a9c6424` | `47 → 47` | `5` | — |
| `0xfffffe000a99dcd8` | `0xfffffe000a9c7308` | `139 → 139` | `5` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a99fcfc` | `0xfffffe000a9c947c` | `102 → 102` | `5` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a99df04` | `0xfffffe000a9c7534` | `152 → 152` | `2` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a99ead4` | `0xfffffe000a9c80cc` | `93 → 93` | `2` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a99fe94` | `0xfffffe000a9c9614` | `101 → 101` | `2` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a99ae80` | `0xfffffe000a9c44e0` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a99aed4` | `0xfffffe000a9c4534` | `15 → 15` | `1` | — |
| `0xfffffe000a99af10` | `0xfffffe000a9c4570` | `15 → 15` | `1` | — |
| `0xfffffe000a99af4c` | `0xfffffe000a9c45ac` | `38 → 38` | `1` | — |
| `0xfffffe000a99afe4` | `0xfffffe000a9c4644` | `38 → 38` | `1` | — |
| `0xfffffe000a99b07c` | `0xfffffe000a9c46dc` | `15 → 15` | `1` | — |
| `0xfffffe000a99b0e0` | `0xfffffe000a9c4740` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a99b12c` | `0xfffffe000a9c478c` | `28 → 28` | `1` | — |
| `0xfffffe000a99b1b0` | `0xfffffe000a9c4810` | `24 → 24` | `1` | — |
| `0xfffffe000a99b210` | `0xfffffe000a9c4870` | `24 → 24` | `1` | — |
| `0xfffffe000a99b270` | `0xfffffe000a9c48d0` | `156 → 156` | `1` | — |
| `0xfffffe000a99b4e0` | `0xfffffe000a9c4b40` | `56 → 56` | `1` | — |
| `0xfffffe000a99b5c0` | `0xfffffe000a9c4c20` | `106 → 106` | `1` | — |
| `0xfffffe000a99b768` | `0xfffffe000a9c4dc8` | `21 → 21` | `1` | — |
| `0xfffffe000a99b7e0` | `0xfffffe000a9c4e40` | `21 → 21` | `1` | — |
| `0xfffffe000a99b834` | `0xfffffe000a9c4e94` | `18 → 18` | `1` | — |
| `0xfffffe000a99b87c` | `0xfffffe000a9c4edc` | `15 → 15` | `1` | — |
| `0xfffffe000a99b8c0` | `0xfffffe000a9c4f20` | `21 → 21` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a99b924` | `0xfffffe000a9c4f84` | `7 → 7` | `1` | `/Library/Caches/com.apple.xbs/FC30A6DA-7908-478A-BB11-968B807056…`, `/Library/Caches/com.apple.xbs/E09B40F7-0D75-4ECD-B640-2994ACE89F…` |
| `0xfffffe000a99b970` | `0xfffffe000a9c4fd0` | `51 → 51` | `1` | — |
| `0xfffffe000a99ba3c` | `0xfffffe000a9c509c` | `65 → 65` | `1` | — |
| `0xfffffe000a99bf2c` | `0xfffffe000a9c558c` | `230 → 230` | `1` | — |
| `0xfffffe000a99c604` | `0xfffffe000a9c5c4c` | `13 → 13` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a99c638` | `0xfffffe000a9c5c80` | `210 → 210` | `1` | — |
| `0xfffffe000a99c980` | `0xfffffe000a9c5fc8` | `210 → 210` | `1` | — |
| `0xfffffe000a99cdb0` | `0xfffffe000a9c63f8` | `11 → 11` | `1` | — |
| `0xfffffe000a99d4f4` | `0xfffffe000a9c6b24` | `174 → 174` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a99d7ac` | `0xfffffe000a9c6ddc` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a99da3c` | `0xfffffe000a9c706c` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a99e780` | `0xfffffe000a9c7d78` | `95 → 95` | `1` | — |
| `0xfffffe000a99e8fc` | `0xfffffe000a9c7ef4` | `115 → 115` | `1` | — |
| `0xfffffe000a99ec48` | `0xfffffe000a9c8240` | `102 → 102` | `1` | — |
| `0xfffffe000a99ede0` | `0xfffffe000a9c83d8` | `57 → 57` | `1` | — |
| `0xfffffe000a99fa98` | `0xfffffe000a9c9218` | `64 → 64` | `1` | — |
| `0xfffffe000a99fb98` | `0xfffffe000a9c9318` | `89 → 89` | `1` | — |
| `0xfffffe000a9a0258` | `0xfffffe000a9c9894` | `26 → 26` | `1` | `started` |
| `0xfffffe000a9a02c0` | `0xfffffe000a9c98fc` | `24 → 24` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a9a0320` | `0xfffffe000a9c995c` | `25 → 25` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a9a0384` | `0xfffffe000a9c99c0` | `26 → 26` | `1` | `!((mExclaveCommsEndpoint) == nullptr)` |
| `0xfffffe000a9a03ec` | `0xfffffe000a9c9a28` | `26 → 26` | `1` | `!((mWorkLoop) == nullptr)` |
| `0xfffffe000a9a0454` | `0xfffffe000a9c9a90` | `26 → 26` | `1` | `!((provider) == nullptr)` |
| `0xfffffe000a9a04bc` | `0xfffffe000a9c9af8` | `26 → 26` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a9a0524` | `0xfffffe000a9c9b60` | `26 → 26` | `1` | `ret = ret == 0 ` |
| … | … | … | … | _27 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 87)</i></summary>

##### `0xfffffe000a99eec4` → `0xfffffe000a9c84bc` (285 → 279 instrs)
```diff
  0xfffffe000a99ef38: mov x20, x0
- 0xfffffe000a99ef3c: cbnz w0, 0xfffffe000a99f2fc
+ 0xfffffe000a9c8534: cbnz w0, 0xfffffe000a9c88dc
  0xfffffe000a99ef70: ldr w8, [sp]
- 0xfffffe000a99ef74: mov w9, #0x7472
+ 0xfffffe000a9c856c: mov w9, #0x6168
  0xfffffe000a99ef7c: cmp w8, w9
- 0xfffffe000a99ef80: b.gt 0xfffffe000a99efe0
- 0xfffffe000a99ef84: mov w9, #0x6b43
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
  0xfffffe000a99ef8c: cmp w8, w9
- 0xfffffe000a99ef90: b.gt 0xfffffe000a99f03c
+ 0xfffffe000a9c85ec: b.gt 0xfffffe000a9c8644
  0xfffffe000a99ef9c: cmp w8, w9
- 0xfffffe000a99efa0: b.le 0xfffffe000a99f0d4
- 0xfffffe000a99efa4: mov w9, #0x7467
- 0xfffffe000a99efa8: movk w9, #0x6578, lsl #16
- 0xfffffe000a99efac: cmp w8, w9
- 0xfffffe000a99efb0: b.gt 0xfffffe000a99f1c0
- 0xfffffe000a99efb4: mov w9, #0x7078
- 0xfffffe000a99efb8: movk w9, #0x6164, lsl #16
- 0xfffffe000a99efbc: cmp w8, w9
- 0xfffffe000a99efc0: b.eq 0xfffffe000a99f2ac
- 0xfffffe000a99efc4: mov w9, #0x744f
- 0xfffffe000a99efc8: movk w9, #0x616c, lsl #16
- 0xfffffe000a99efcc: cmp w8, w9
- 0xfffffe000a99efd0: b.eq 0xfffffe000a99f2ac
- 0xfffffe000a99efd4: mov w9, #0x6820
- 0xfffffe000a99efd8: movk w9, #0x6170, lsl #16
- 0xfffffe000a99efdc: b 0xfffffe000a99f2a4
- 0xfffffe000a99efe0: mov w9, #0x7268
- 0xfffffe000a99efe4: movk w9, #0x7369, lsl #16
- 0xfffffe000a99efe8: cmp w8, w9
- 0xfffffe000a99efec: b.gt 0xfffffe000a99f088
- 0xfffffe000a99eff0: mov w9, #0x7262
- 0xfffffe000a99eff4: movk w9, #0x7065, lsl #16
- 0xfffffe000a99eff8: cmp w8, w9
- 0xfffffe000a99effc: b.le 0xfffffe000a99f118
- 0xfffffe000a99f000: mov w9, #0x736f
- 0xfffffe000a99f004: movk w9, #0x7364, lsl #16
- 0xfffffe000a99f008: cmp w8, w9
- 0xfffffe000a99f00c: b.gt 0xfffffe000a99f1ec
- 0xfffffe000a99f010: mov w9, #0x7263
- 0xfffffe000a99f014: movk w9, #0x7065, lsl #16
- 0xfffffe000a99f018: cmp w8, w9
- 0xfffffe000a99f01c: b.eq 0xfffffe000a99f2ac
- 0xfffffe000a99f020: mov w9, #0x6376
- 0xfffffe000a99f024: movk w9, #0x7265, lsl #16
- 0xfffffe000a99f028: cmp w8, w9
- 0xfffffe000a99f02c: b.eq 0xfffffe000a99f2ac
- 0xfffffe000a99f030: mov w9, #0x6641
- 0xfffffe000a99f034: movk w9, #0x7265, lsl #16
- 0xfffffe000a99f038: b 0xfffffe000a99f2a4
- 0xfffffe000a99f03c: mov w9, #0x7472
- 0xfffffe000a99f040: movk w9, #0x6870, lsl #16
- 0xfffffe000a99f044: cmp w8, w9
- 0xfffffe000a99f048: b.le 0xfffffe000a99f154
- 0xfffffe000a99f04c: mov w9, #0x6143
- 0xfffffe000a99f050: movk w9, #0x6c70, lsl #16
- 0xfffffe000a99f054: cmp w8, w9
- 0xfffffe000a99f058: b.gt 0xfffffe000a99f218
- 0xfffffe000a99f05c: mov w9, #0x7473
- 0xfffffe000a99f060: movk w9, #0x6870, lsl #16
- 0xfffffe000a99f064: cmp w8, w9
- 0xfffffe000a99f068: b.eq 0xfffffe000a99f2ac
- 0xfffffe000a99f06c: mov w9, #0x6920
- 0xfffffe000a99f070: movk w9, #0x6c61, lsl #16
- 0xfffffe000a99f074: cmp w8, w9
- 0xfffffe000a99f078: b.eq 0xfffffe000a99f2ac
- 0xfffffe000a99f07c: mov w9, #0x6f70
- 0xfffffe000a99f080: movk w9, #0x6c6f, lsl #16
- 0xfffffe000a99f084: b 0xfffffe000a99f2a4
- 0xfffffe000a99f088: mov w9, #0x7663
- 0xfffffe000a99f08c: movk w9, #0x7370, lsl #16
- 0xfffffe000a99f090: cmp w8, w9
- 0xfffffe000a99f094: b.gt 0xfffffe000a99f190
- 0xfffffe000a99f098: mov w9, #0x6b43
- 0xfffffe000a99f09c: movk w9, #0x7370, lsl #16
- 0xfffffe000a99f0a0: cmp w8, w9
- 0xfffffe000a99f0a4: b.gt 0xfffffe000a99f244
- 0xfffffe000a99f0a8: mov w9, #0x7269
- 0xfffffe000a99f0ac: movk w9, #0x7369, lsl #16
- 0xfffffe000a99f0b0: cmp w8, w9
- 0xfffffe000a99f0b4: b.eq 0xfffffe000a99f2ac
- 0xfffffe000a99f0b8: mov w9, #0x6c62
- 0xfffffe000a99f0bc: movk w9, #0x736c, lsl #16
- 0xfffffe000a99f0c0: cmp w8, w9
- 0xfffffe000a99f0c4: b.eq 0xfffffe000a99f2ac
- 0xfffffe000a99f0c8: mov w9, #0x6461
- 0xfffffe000a99f0cc: movk w9, #0x736e, lsl #16
- 0xfffffe000a99f0d0: b 0xfffffe000a99f2a4
+ 0xfffffe000a9c85fc: b.gt 0xfffffe000a9c86d8
  ... (107 changed ops total, truncated)
```
##### `0xfffffe000a99c2c4` → `0xfffffe000a9c5924` (208 → 202 instrs)
```diff
  0xfffffe000a99c2c4: bti c
- 0xfffffe000a99c2c8: mov w8, #0x7472
+ 0xfffffe000a9c5928: mov w8, #0x6168
  0xfffffe000a99c2d0: cmp w1, w8
- 0xfffffe000a99c2d4: b.gt 0xfffffe000a99c334
- 0xfffffe000a99c2d8: mov w8, #0x6b43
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
  0xfffffe000a99c2e0: cmp w1, w8
- 0xfffffe000a99c2e4: b.gt 0xfffffe000a99c390
+ 0xfffffe000a9c59a8: b.gt 0xfffffe000a9c5a00
  0xfffffe000a99c2f0: cmp w1, w8
- 0xfffffe000a99c2f4: b.le 0xfffffe000a99c428
- 0xfffffe000a99c2f8: mov w8, #0x7467
- 0xfffffe000a99c2fc: movk w8, #0x6578, lsl #16
- 0xfffffe000a99c300: cmp w1, w8
- 0xfffffe000a99c304: b.gt 0xfffffe000a99c514
- 0xfffffe000a99c308: mov w8, #0x7078
- 0xfffffe000a99c30c: movk w8, #0x6164, lsl #16
- 0xfffffe000a99c310: cmp w1, w8
- 0xfffffe000a99c314: b.eq 0xfffffe000a99c600
- 0xfffffe000a99c318: mov w8, #0x744f
- 0xfffffe000a99c31c: movk w8, #0x616c, lsl #16
- 0xfffffe000a99c320: cmp w1, w8
- 0xfffffe000a99c324: b.eq 0xfffffe000a99c600
- 0xfffffe000a99c328: mov w8, #0x6820
- 0xfffffe000a99c32c: movk w8, #0x6170, lsl #16
- 0xfffffe000a99c330: b 0xfffffe000a99c5f8
- 0xfffffe000a99c334: mov w8, #0x7268
- 0xfffffe000a99c338: movk w8, #0x7369, lsl #16
- 0xfffffe000a99c33c: cmp w1, w8
- 0xfffffe000a99c340: b.gt 0xfffffe000a99c3dc
- 0xfffffe000a99c344: mov w8, #0x7262
- 0xfffffe000a99c348: movk w8, #0x7065, lsl #16
- 0xfffffe000a99c34c: cmp w1, w8
- 0xfffffe000a99c350: b.le 0xfffffe000a99c46c
- 0xfffffe000a99c354: mov w8, #0x736f
- 0xfffffe000a99c358: movk w8, #0x7364, lsl #16
- 0xfffffe000a99c35c: cmp w1, w8
- 0xfffffe000a99c360: b.gt 0xfffffe000a99c540
- 0xfffffe000a99c364: mov w8, #0x7263
- 0xfffffe000a99c368: movk w8, #0x7065, lsl #16
- 0xfffffe000a99c36c: cmp w1, w8
- 0xfffffe000a99c370: b.eq 0xfffffe000a99c600
- 0xfffffe000a99c374: mov w8, #0x6376
- 0xfffffe000a99c378: movk w8, #0x7265, lsl #16
- 0xfffffe000a99c37c: cmp w1, w8
- 0xfffffe000a99c380: b.eq 0xfffffe000a99c600
- 0xfffffe000a99c384: mov w8, #0x6641
- 0xfffffe000a99c388: movk w8, #0x7265, lsl #16
- 0xfffffe000a99c38c: b 0xfffffe000a99c5f8
- 0xfffffe000a99c390: mov w8, #0x7472
- 0xfffffe000a99c394: movk w8, #0x6870, lsl #16
- 0xfffffe000a99c398: cmp w1, w8
- 0xfffffe000a99c39c: b.le 0xfffffe000a99c4a8
- 0xfffffe000a99c3a0: mov w8, #0x6143
- 0xfffffe000a99c3a4: movk w8, #0x6c70, lsl #16
- 0xfffffe000a99c3a8: cmp w1, w8
- 0xfffffe000a99c3ac: b.gt 0xfffffe000a99c56c
- 0xfffffe000a99c3b0: mov w8, #0x7473
- 0xfffffe000a99c3b4: movk w8, #0x6870, lsl #16
- 0xfffffe000a99c3b8: cmp w1, w8
- 0xfffffe000a99c3bc: b.eq 0xfffffe000a99c600
- 0xfffffe000a99c3c0: mov w8, #0x6920
- 0xfffffe000a99c3c4: movk w8, #0x6c61, lsl #16
- 0xfffffe000a99c3c8: cmp w1, w8
- 0xfffffe000a99c3cc: b.eq 0xfffffe000a99c600
- 0xfffffe000a99c3d0: mov w8, #0x6f70
- 0xfffffe000a99c3d4: movk w8, #0x6c6f, lsl #16
- 0xfffffe000a99c3d8: b 0xfffffe000a99c5f8
- 0xfffffe000a99c3dc: mov w8, #0x7663
- 0xfffffe000a99c3e0: movk w8, #0x7370, lsl #16
- 0xfffffe000a99c3e4: cmp w1, w8
- 0xfffffe000a99c3e8: b.gt 0xfffffe000a99c4e4
- 0xfffffe000a99c3ec: mov w8, #0x6b43
- 0xfffffe000a99c3f0: movk w8, #0x7370, lsl #16
- 0xfffffe000a99c3f4: cmp w1, w8
- 0xfffffe000a99c3f8: b.gt 0xfffffe000a99c598
- 0xfffffe000a99c3fc: mov w8, #0x7269
- 0xfffffe000a99c400: movk w8, #0x7369, lsl #16
- 0xfffffe000a99c404: cmp w1, w8
- 0xfffffe000a99c408: b.eq 0xfffffe000a99c600
- 0xfffffe000a99c40c: mov w8, #0x6c62
- 0xfffffe000a99c410: movk w8, #0x736c, lsl #16
- 0xfffffe000a99c414: cmp w1, w8
- 0xfffffe000a99c418: b.eq 0xfffffe000a99c600
- 0xfffffe000a99c41c: mov w8, #0x6461
- 0xfffffe000a99c420: movk w8, #0x736e, lsl #16
- 0xfffffe000a99c424: b 0xfffffe000a99c5f8
+ 0xfffffe000a9c59b8: b.gt 0xfffffe000a9c5a94
  ... (106 changed ops total, truncated)
```
##### `0xfffffe000a99f57c` → `0xfffffe000a9c8b38` (90 → 151 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffe000a99f5f0: mov x20, x0
- 0xfffffe000a99f5f4: cbnz w0, 0xfffffe000a99f690
+ 0xfffffe000a9c8bb0: cbnz w0, 0xfffffe000a9c8d38
  0xfffffe000a99f63c: bl 0xfffffe000a9a0c4c
+ 0xfffffe000a9c8bfc: str wzr, [sp, #0x20]
  0xfffffe000a99f640: add x0, sp, #0x60
- 0xfffffe000a99f644: add x1, x21, #0x14
+ 0xfffffe000a9c8c04: add x1, sp, #0x20
  0xfffffe000a99f648: bl 0xfffffe000a9a0028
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
##### `0xfffffe000a99f928` → `0xfffffe000a9c8fb4` (89 → 150 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffe000a99f99c: mov x20, x0
- 0xfffffe000a99f9a0: cbnz w0, 0xfffffe000a99fa38
+ 0xfffffe000a9c902c: cbnz w0, 0xfffffe000a9c91b0
  0xfffffe000a99f9dc: bl 0xfffffe000a9a0c4c
+ 0xfffffe000a9c906c: str wzr, [sp, #0x20]
  0xfffffe000a99f9e0: add x0, sp, #0x50
- 0xfffffe000a99f9e4: add x1, x21, #0xc
+ 0xfffffe000a9c9074: add x1, sp, #0x20
  0xfffffe000a99f9e8: bl 0xfffffe000a9a0028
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
##### `0xfffffe000a99f338` → `0xfffffe000a9c8918` (145 → 136 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a99f3a4: mov x20, x0
- 0xfffffe000a99f3a8: cbnz w0, 0xfffffe000a99f508
+ 0xfffffe000a9c8988: cbnz w0, 0xfffffe000a9c8ac4
  0xfffffe000a99f3e8: cmp w1, w8
- 0xfffffe000a99f3ec: b.gt 0xfffffe000a99f42c
- 0xfffffe000a99f3f0: mov w8, #0x7053
- 0xfffffe000a99f3f4: movk w8, #0x6163, lsl #16
- 0xfffffe000a99f3f8: cmp w1, w8
- 0xfffffe000a99f3fc: b.le 0xfffffe000a99f470
- 0xfffffe000a99f400: mov w8, #0x4252
+ 0xfffffe000a9c89cc: b.gt 0xfffffe000a9c8a10
+ 0xfffffe000a9c89d0: mov w8, #0x424d
  0xfffffe000a99f408: cmp w1, w8
- 0xfffffe000a99f40c: b.gt 0xfffffe000a99f4c4
+ 0xfffffe000a9c89dc: b.gt 0xfffffe000a9c8a54
+ 0xfffffe000a9c89e0: mov w8, #0x9cac
+ 0xfffffe000a9c89e4: movk w8, #0x9e9c, lsl #16
+ 0xfffffe000a9c89e8: add w8, w1, w8
+ 0xfffffe000a9c89ec: cmp w8, #0x2
+ 0xfffffe000a9c89f0: b.lo 0xfffffe000a9c8aa0
  0xfffffe000a99f41c: cmp w8, #0x2
- 0xfffffe000a99f420: b.lo 0xfffffe000a99f4e4
- 0xfffffe000a99f424: mov w8, #0x424e
- 0xfffffe000a99f428: b 0xfffffe000a99f4d8
+ 0xfffffe000a9c8a04: b.lo 0xfffffe000a9c8aa0
+ 0xfffffe000a9c8a08: cbz w1, 0xfffffe000a9c8aa0
+ 0xfffffe000a9c8a0c: b 0xfffffe000a9c8b18
  0xfffffe000a99f434: cmp w1, w8
- 0xfffffe000a99f438: b.le 0xfffffe000a99f494
+ 0xfffffe000a9c8a1c: b.le 0xfffffe000a9c8a7c
  0xfffffe000a99f448: cmp w8, #0x2
- 0xfffffe000a99f44c: b.lo 0xfffffe000a99f4e4
+ 0xfffffe000a9c8a30: b.lo 0xfffffe000a9c8aa0
  0xfffffe000a99f45c: cmp w8, #0x2
- 0xfffffe000a99f460: b.lo 0xfffffe000a99f4e4
+ 0xfffffe000a9c8a44: b.lo 0xfffffe000a9c8aa0
  0xfffffe000a99f468: movk w8, #0x6c63, lsl #16
- 0xfffffe000a99f46c: b 0xfffffe000a99f4dc
- 0xfffffe000a99f470: mov w8, #0x9cac
- 0xfffffe000a99f474: movk w8, #0x9e9c, lsl #16
- 0xfffffe000a99f478: add w8, w1, w8
- 0xfffffe000a99f47c: cmp w8, #0x2
- 0xfffffe000a99f480: b.lo 0xfffffe000a99f4e4
- 0xfffffe000a99f484: cbz w1, 0xfffffe000a99f4e4
- 0xfffffe000a99f488: mov w8, #0x5565
- 0xfffffe000a99f48c: movk w8, #0x6163, lsl #16
- 0xfffffe000a99f490: b 0xfffffe000a99f4dc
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
##### `0xfffffe000a99f6f0` → `0xfffffe000a9c8da0` (142 → 133 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a99f75c: mov x20, x0
- 0xfffffe000a99f760: cbnz w0, 0xfffffe000a99f8b4
+ 0xfffffe000a9c8e10: cbnz w0, 0xfffffe000a9c8f40
  0xfffffe000a99f794: cmp w1, w8
- 0xfffffe000a99f798: b.gt 0xfffffe000a99f7d8
- 0xfffffe000a99f79c: mov w8, #0x7053
- 0xfffffe000a99f7a0: movk w8, #0x6163, lsl #16
- 0xfffffe000a99f7a4: cmp w1, w8
- 0xfffffe000a99f7a8: b.le 0xfffffe000a99f81c
- 0xfffffe000a99f7ac: mov w8, #0x4252
+ 0xfffffe000a9c8e48: b.gt 0xfffffe000a9c8e8c
+ 0xfffffe000a9c8e4c: mov w8, #0x424d
  0xfffffe000a99f7b4: cmp w1, w8
- 0xfffffe000a99f7b8: b.gt 0xfffffe000a99f870
+ 0xfffffe000a9c8e58: b.gt 0xfffffe000a9c8ed0
+ 0xfffffe000a9c8e5c: mov w8, #0x9cac
+ 0xfffffe000a9c8e60: movk w8, #0x9e9c, lsl #16
+ 0xfffffe000a9c8e64: add w8, w1, w8
+ 0xfffffe000a9c8e68: cmp w8, #0x2
+ 0xfffffe000a9c8e6c: b.lo 0xfffffe000a9c8f1c
  0xfffffe000a99f7c8: cmp w8, #0x2
- 0xfffffe000a99f7cc: b.lo 0xfffffe000a99f890
- 0xfffffe000a99f7d0: mov w8, #0x424e
- 0xfffffe000a99f7d4: b 0xfffffe000a99f884
+ 0xfffffe000a9c8e80: b.lo 0xfffffe000a9c8f1c
+ 0xfffffe000a9c8e84: cbz w1, 0xfffffe000a9c8f1c
+ 0xfffffe000a9c8e88: b 0xfffffe000a9c8f94
  0xfffffe000a99f7e0: cmp w1, w8
- 0xfffffe000a99f7e4: b.le 0xfffffe000a99f840
+ 0xfffffe000a9c8e98: b.le 0xfffffe000a9c8ef8
  0xfffffe000a99f7f4: cmp w8, #0x2
- 0xfffffe000a99f7f8: b.lo 0xfffffe000a99f890
+ 0xfffffe000a9c8eac: b.lo 0xfffffe000a9c8f1c
  0xfffffe000a99f808: cmp w8, #0x2
- 0xfffffe000a99f80c: b.lo 0xfffffe000a99f890
+ 0xfffffe000a9c8ec0: b.lo 0xfffffe000a9c8f1c
  0xfffffe000a99f814: movk w8, #0x6c63, lsl #16
- 0xfffffe000a99f818: b 0xfffffe000a99f888
- 0xfffffe000a99f81c: mov w8, #0x9cac
- 0xfffffe000a99f820: movk w8, #0x9e9c, lsl #16
- 0xfffffe000a99f824: add w8, w1, w8
- 0xfffffe000a99f828: cmp w8, #0x2
- 0xfffffe000a99f82c: b.lo 0xfffffe000a99f890
- 0xfffffe000a99f830: cbz w1, 0xfffffe000a99f890
- 0xfffffe000a99f834: mov w8, #0x5565
- 0xfffffe000a99f838: movk w8, #0x6163, lsl #16
- 0xfffffe000a99f83c: b 0xfffffe000a99f888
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
##### `0xfffffe000a99ce98` → `0xfffffe000a9c64e0` (407 → 401 instrs)
```diff
  0xfffffe000a99cee4: cmp x8, x9
- 0xfffffe000a99cee8: b.eq 0xfffffe000a99d06c
+ 0xfffffe000a9c6530: b.eq 0xfffffe000a9c66bc
  0xfffffe000a99cefc: cmp x8, x9
- 0xfffffe000a99cf00: b.eq 0xfffffe000a99cfb8
+ 0xfffffe000a9c6548: b.eq 0xfffffe000a9c6608
  0xfffffe000a99cf14: cmp x8, x9
- 0xfffffe000a99cf18: b.ne 0xfffffe000a99d4c8
+ 0xfffffe000a9c6560: b.ne 0xfffffe000a9c6af8
  0xfffffe000a99cf48: ldur w21, [x29, #-0x60]
- 0xfffffe000a99cf4c: mov w8, #0x7472
+ 0xfffffe000a9c6594: mov w8, #0x6168
  0xfffffe000a99cf54: cmp w21, w8
- 0xfffffe000a99cf58: b.gt 0xfffffe000a99d120
- 0xfffffe000a99cf5c: mov w8, #0x6b43
- 0xfffffe000a99cf60: movk w8, #0x666c, lsl #16
+ 0xfffffe000a9c65a0: b.le 0xfffffe000a9c6770
+ 0xfffffe000a9c65a4: mov w8, #0x736f
+ 0xfffffe000a9c65a8: movk w8, #0x7364, lsl #16
  0xfffffe000a99cf64: cmp w21, w8
- 0xfffffe000a99cf68: b.gt 0xfffffe000a99d17c
- 0xfffffe000a99cf6c: mov w8, #0x7077
- 0xfffffe000a99cf70: movk w8, #0x6164, lsl #16
+ 0xfffffe000a9c65b0: b.le 0xfffffe000a9c681c
+ 0xfffffe000a9c65b4: mov w8, #0x6460
+ 0xfffffe000a9c65b8: movk w8, #0x736e, lsl #16
  0xfffffe000a99cf74: cmp w21, w8
- 0xfffffe000a99cf78: b.le 0xfffffe000a99d214
- 0xfffffe000a99cf7c: mov w8, #0x7467
- 0xfffffe000a99cf80: movk w8, #0x6578, lsl #16
+ 0xfffffe000a9c65c0: b.le 0xfffffe000a9c68dc
+ 0xfffffe000a9c65c4: mov w8, #0x7663
+ 0xfffffe000a9c65c8: movk w8, #0x7370, lsl #16
  0xfffffe000a99cf84: cmp w21, w8
- 0xfffffe000a99cf88: b.gt 0xfffffe000a99d300
- 0xfffffe000a99cf8c: mov w8, #0x7078
- 0xfffffe000a99cf90: movk w8, #0x6164, lsl #16
- 0xfffffe000a99cf94: cmp w21, w8
- 0xfffffe000a99cf98: b.eq 0xfffffe000a99d3ec
- 0xfffffe000a99cf9c: mov w8, #0x744f
- 0xfffffe000a99cfa0: movk w8, #0x616c, lsl #16
- 0xfffffe000a99cfa4: cmp w21, w8
- 0xfffffe000a99cfa8: b.eq 0xfffffe000a99d3ec
- 0xfffffe000a99cfac: mov w8, #0x6820
- 0xfffffe000a99cfb0: movk w8, #0x6170, lsl #16
- 0xfffffe000a99cfb4: b 0xfffffe000a99d3e4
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
##### `0xfffffe000a99e270` → `0xfffffe000a9c78a0` (151 → 144 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a99e2dc: mov x20, x0
- 0xfffffe000a99e2e0: cbnz w0, 0xfffffe000a99e468
+ 0xfffffe000a9c7910: cbnz w0, 0xfffffe000a9c7a7c
  0xfffffe000a99e338: cmp w1, w8
- 0xfffffe000a99e33c: b.ne 0xfffffe000a99e49c
+ 0xfffffe000a9c796c: b.ne 0xfffffe000a9c7ab8
  0xfffffe000a99e3ec: cmp w1, w8
- 0xfffffe000a99e3f0: b.ne 0xfffffe000a99e4ac
+ 0xfffffe000a9c7a20: b.ne 0xfffffe000a9c7ac0
  0xfffffe000a99e3fc: ldr w1, [x19, #0x8]
- 0xfffffe000a99e400: mov w8, #0x5041
- 0xfffffe000a99e404: movk w8, #0x6961, lsl #16
- 0xfffffe000a99e408: cmp w1, w8
- 0xfffffe000a99e40c: b.gt 0xfffffe000a99e42c
  0xfffffe000a99e418: cmp w1, w8
- 0xfffffe000a99e41c: b.eq 0xfffffe000a99e44c
- 0xfffffe000a99e420: mov w8, #0x4d41
- 0xfffffe000a99e424: movk w8, #0x6961, lsl #16
- 0xfffffe000a99e428: b 0xfffffe000a99e444
+ 0xfffffe000a9c7a3c: b.eq 0xfffffe000a9c7a60
  0xfffffe000a99e444: cmp w1, w8
- 0xfffffe000a99e448: b.ne 0xfffffe000a99e4a4
+ 0xfffffe000a9c7a5c: b.ne 0xfffffe000a9c7ab0
  0xfffffe000a99e490: add sp, sp, #0x120
- 0xfffffe000a99e494: retabsppc 0xfffffe000a99e274
+ 0xfffffe000a9c7aa8: retabsppc 0xfffffe000a9c78a4
  0xfffffe000a99e498: bl 0xfffffe000a9a0a9c
- 0xfffffe000a99e49c: mov w8, #0xa87
+ 0xfffffe000a9c7ab0: mov w8, #0xb76
  0xfffffe000a99e4a0: b 0xfffffe000a99e4b0
- 0xfffffe000a99e4a4: mov w8, #0xb9a
+ 0xfffffe000a9c7ab8: mov w8, #0xa66
  0xfffffe000a99e4a8: b 0xfffffe000a99e4b0
- 0xfffffe000a99e4ac: mov w8, #0xb04
+ 0xfffffe000a9c7ac0: mov w8, #0xae3
```
##### `0xfffffe000a99e4cc` → `0xfffffe000a9c7ae0` (170 → 163 instrs)
```diff
  0xfffffe000a99e540: mov x20, x0
- 0xfffffe000a99e544: cbnz w0, 0xfffffe000a99e728
+ 0xfffffe000a9c7b58: cbnz w0, 0xfffffe000a9c7d20
  0xfffffe000a99e5bc: cmp w8, w9
- 0xfffffe000a99e5c0: b.ne 0xfffffe000a99e75c
+ 0xfffffe000a9c7bd4: b.ne 0xfffffe000a9c7d5c
  0xfffffe000a99e67c: cmp w8, w9
- 0xfffffe000a99e680: b.ne 0xfffffe000a99e76c
+ 0xfffffe000a9c7c94: b.ne 0xfffffe000a9c7d64
  0xfffffe000a99e698: ldr w8, [sp]
- 0xfffffe000a99e69c: mov w9, #0x5041
- 0xfffffe000a99e6a0: movk w9, #0x6961, lsl #16
- 0xfffffe000a99e6a4: cmp w8, w9
- 0xfffffe000a99e6a8: b.gt 0xfffffe000a99e6c8
  0xfffffe000a99e6b4: cmp w8, w9
- 0xfffffe000a99e6b8: b.eq 0xfffffe000a99e6e8
- 0xfffffe000a99e6bc: mov w9, #0x4d41
- 0xfffffe000a99e6c0: movk w9, #0x6961, lsl #16
- 0xfffffe000a99e6c4: b 0xfffffe000a99e6e0
+ 0xfffffe000a9c7cbc: b.eq 0xfffffe000a9c7ce0
  0xfffffe000a99e6e0: cmp w8, w9
- 0xfffffe000a99e6e4: b.ne 0xfffffe000a99e764
+ 0xfffffe000a9c7cdc: b.ne 0xfffffe000a9c7d54
  0xfffffe000a99e750: add sp, sp, #0x140
- 0xfffffe000a99e754: retabsppc 0xfffffe000a99e4d0
+ 0xfffffe000a9c7d4c: retabsppc 0xfffffe000a9c7ae4
```
##### `0xfffffe000a99ccc8` → `0xfffffe000a9c6310` (22 → 22 instrs)
```diff
  0xfffffe000a99cce0: mov x19, x0
- 0xfffffe000a99cce4: mov x1, #0xd12d
- 0xfffffe000a99cce8: movk x1, #0x5e1c, lsl #16
- 0xfffffe000a99ccec: movk x1, #0x9c2b, lsl #32
- 0xfffffe000a99ccf0: movk x1, #0xfcc, lsl #48
+ 0xfffffe000a9c632c: mov x1, #0x20f2
+ 0xfffffe000a9c6330: movk x1, #0x352e, lsl #16
+ 0xfffffe000a9c6334: movk x1, #0x2a5e, lsl #32
+ 0xfffffe000a9c6338: movk x1, #0xad89, lsl #48
  0xfffffe000a99cd18: ldp x20, x19, [sp], #0x20
- 0xfffffe000a99cd1c: retabsppc 0xfffffe000a99cccc
+ 0xfffffe000a9c6364: retabsppc 0xfffffe000a9c6314
```
##### `0xfffffe000a99cd20` → `0xfffffe000a9c6368` (29 → 29 instrs)
```diff
  0xfffffe000a99cd44: mov x20, x0
- 0xfffffe000a99cd48: mov x1, #0xd12d
- 0xfffffe000a99cd4c: movk x1, #0x5e1c, lsl #16
- 0xfffffe000a99cd50: movk x1, #0x9c2b, lsl #32
- 0xfffffe000a99cd54: movk x1, #0xfcc, lsl #48
+ 0xfffffe000a9c6390: mov x1, #0x20f2
+ 0xfffffe000a9c6394: movk x1, #0x352e, lsl #16
+ 0xfffffe000a9c6398: movk x1, #0x2a5e, lsl #32
+ 0xfffffe000a9c639c: movk x1, #0xad89, lsl #48
  0xfffffe000a99cd8c: ldp x22, x21, [sp], #0x30
- 0xfffffe000a99cd90: retabsppc 0xfffffe000a99cd24
+ 0xfffffe000a9c63d8: retabsppc 0xfffffe000a9c636c
```
##### `0xfffffe000a99cddc` → `0xfffffe000a9c6424` (47 → 47 instrs)
```diff
  0xfffffe000a99ce00: mov x21, x0
- 0xfffffe000a99ce04: mov x1, #0xd12d
- 0xfffffe000a99ce08: movk x1, #0x5e1c, lsl #16
- 0xfffffe000a99ce0c: movk x1, #0x9c2b, lsl #32
- 0xfffffe000a99ce10: movk x1, #0xfcc, lsl #48
+ 0xfffffe000a9c644c: mov x1, #0x20f2
+ 0xfffffe000a9c6450: movk x1, #0x352e, lsl #16
+ 0xfffffe000a9c6454: movk x1, #0x2a5e, lsl #32
+ 0xfffffe000a9c6458: movk x1, #0xad89, lsl #48
  0xfffffe000a99ce90: add sp, sp, #0x60
- 0xfffffe000a99ce94: retabsppc 0xfffffe000a99cde0
+ 0xfffffe000a9c64dc: retabsppc 0xfffffe000a9c6428
```
##### `0xfffffe000a99dcd8` → `0xfffffe000a9c7308` (139 → 139 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a99de98: add sp, sp, #0x120
- 0xfffffe000a99de9c: retabsppc 0xfffffe000a99dcdc
+ 0xfffffe000a9c74cc: retabsppc 0xfffffe000a9c730c
  0xfffffe000a99dea0: bl 0xfffffe000a9a0a9c
- 0xfffffe000a99dea4: mov w9, #0x919
+ 0xfffffe000a9c74d4: mov w9, #0x8f8
  0xfffffe000a99deb8: b 0xfffffe000a99def8
- 0xfffffe000a99debc: mov w9, #0x961
+ 0xfffffe000a9c74ec: mov w9, #0x940
  0xfffffe000a99ded8: bl 0xfffffe000a9a0adc
- 0xfffffe000a99dedc: mov w8, #0x8bc
+ 0xfffffe000a9c750c: mov w8, #0x89b
  0xfffffe000a99dee0: b 0xfffffe000a99dee8
- 0xfffffe000a99dee4: mov w8, #0x831
+ 0xfffffe000a9c7514: mov w8, #0x810
```
##### `0xfffffe000a99fcfc` → `0xfffffe000a9c947c` (102 → 102 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a99fe28: add sp, sp, #0x50
- 0xfffffe000a99fe2c: autibsppc 0xfffffe000a99fd00
+ 0xfffffe000a9c95ac: autibsppc 0xfffffe000a9c9480
  0xfffffe000a99fe30: b 0xfffffe000a9a0cbc
- 0xfffffe000a99fe34: mov w9, #0x919
+ 0xfffffe000a9c95b4: mov w9, #0x8f8
  0xfffffe000a99fe48: b 0xfffffe000a99fe88
- 0xfffffe000a99fe4c: mov w9, #0x961
+ 0xfffffe000a9c95cc: mov w9, #0x940
  0xfffffe000a99fe68: bl 0xfffffe000a9a0adc
- 0xfffffe000a99fe6c: mov w8, #0x8bc
+ 0xfffffe000a9c95ec: mov w8, #0x89b
  0xfffffe000a99fe70: b 0xfffffe000a99fe78
- 0xfffffe000a99fe74: mov w8, #0x831
+ 0xfffffe000a9c95f4: mov w8, #0x810
```
##### `0xfffffe000a99df04` → `0xfffffe000a9c7534` (152 → 152 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffe000a99e120: add sp, sp, #0x130
- 0xfffffe000a99e124: retabsppc 0xfffffe000a99df08
+ 0xfffffe000a9c7754: retabsppc 0xfffffe000a9c7538
  0xfffffe000a99e130: bl 0xfffffe000a9a083c
- 0xfffffe000a99e134: mov w9, #0x979
+ 0xfffffe000a9c7764: mov w9, #0x958
```
##### `0xfffffe000a99ead4` → `0xfffffe000a9c80cc` (93 → 93 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a99ec1c: add sp, sp, #0x120
- 0xfffffe000a99ec20: retabsppc 0xfffffe000a99ead8
+ 0xfffffe000a9c8218: retabsppc 0xfffffe000a9c80d0
  0xfffffe000a99ec24: bl 0xfffffe000a9a0a9c
- 0xfffffe000a99ec28: mov w8, #0xe53
+ 0xfffffe000a9c8220: mov w8, #0xe27
```
##### `0xfffffe000a99fe94` → `0xfffffe000a9c9614` (101 → 101 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffe000a99ffe8: add sp, sp, #0x60
- 0xfffffe000a99ffec: retabsppc 0xfffffe000a99fe98
+ 0xfffffe000a9c976c: retabsppc 0xfffffe000a9c9618
  0xfffffe000a99fff4: bl 0xfffffe000a9a083c
- 0xfffffe000a99fff8: mov w9, #0x979
+ 0xfffffe000a9c9778: mov w9, #0x958
```
##### `0xfffffe000a99ae80` → `0xfffffe000a9c44e0` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a99aec4: ldp x29, x30, [sp], #0x10
- 0xfffffe000a99aec8: retabsppc 0xfffffe000a99ae84
+ 0xfffffe000a9c4528: retabsppc 0xfffffe000a9c44e4
```
##### `0xfffffe000a99aed4` → `0xfffffe000a9c4534` (15 → 15 instrs)
```diff
  0xfffffe000a99af08: ldp x29, x30, [sp], #0x10
- 0xfffffe000a99af0c: retabsppc 0xfffffe000a99aed8
+ 0xfffffe000a9c456c: retabsppc 0xfffffe000a9c4538
```
##### `0xfffffe000a99af10` → `0xfffffe000a9c4570` (15 → 15 instrs)
```diff
  0xfffffe000a99af44: ldp x29, x30, [sp], #0x10
- 0xfffffe000a99af48: retabsppc 0xfffffe000a99af14
+ 0xfffffe000a9c45a8: retabsppc 0xfffffe000a9c4574
```
##### `0xfffffe000a99af4c` → `0xfffffe000a9c45ac` (38 → 38 instrs)
```diff
  0xfffffe000a99afd8: ldp x20, x19, [sp], #0x20
- 0xfffffe000a99afdc: autibsppc 0xfffffe000a99af50
+ 0xfffffe000a9c463c: autibsppc 0xfffffe000a9c45b0
```
##### `0xfffffe000a99afe4` → `0xfffffe000a9c4644` (38 → 38 instrs)
```diff
  0xfffffe000a99b070: ldp x20, x19, [sp], #0x20
- 0xfffffe000a99b074: autibsppc 0xfffffe000a99afe8
+ 0xfffffe000a9c46d4: autibsppc 0xfffffe000a9c4648
```
##### `0xfffffe000a99b07c` → `0xfffffe000a9c46dc` (15 → 15 instrs)
```diff
  0xfffffe000a99b0ac: ldp x20, x19, [sp], #0x20
- 0xfffffe000a99b0b0: autibsppc 0xfffffe000a99b080
+ 0xfffffe000a9c4710: autibsppc 0xfffffe000a9c46e0
```
##### `0xfffffe000a99b0e0` → `0xfffffe000a9c4740` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a99b124: ldp x29, x30, [sp], #0x10
- 0xfffffe000a99b128: retabsppc 0xfffffe000a99b0e4
+ 0xfffffe000a9c4788: retabsppc 0xfffffe000a9c4744
```
##### `0xfffffe000a99b12c` → `0xfffffe000a9c478c` (28 → 28 instrs)
```diff
  0xfffffe000a99b194: ldp x20, x19, [sp], #0x20
- 0xfffffe000a99b198: retabsppc 0xfffffe000a99b130
+ 0xfffffe000a9c47f8: retabsppc 0xfffffe000a9c4790
```
##### `0xfffffe000a99b1b0` → `0xfffffe000a9c4810` (24 → 24 instrs)
```diff
  0xfffffe000a99b208: ldp x20, x19, [sp], #0x20
- 0xfffffe000a99b20c: retabsppc 0xfffffe000a99b1b4
+ 0xfffffe000a9c486c: retabsppc 0xfffffe000a9c4814
```
##### `0xfffffe000a99b210` → `0xfffffe000a9c4870` (24 → 24 instrs)
```diff
  0xfffffe000a99b268: ldp x20, x19, [sp], #0x20
- 0xfffffe000a99b26c: retabsppc 0xfffffe000a99b214
+ 0xfffffe000a9c48cc: retabsppc 0xfffffe000a9c4874
```
##### `0xfffffe000a99b270` → `0xfffffe000a9c48d0` (156 → 156 instrs)
```diff
  0xfffffe000a99b4d8: add sp, sp, #0x40
- 0xfffffe000a99b4dc: retabsppc 0xfffffe000a99b274
+ 0xfffffe000a9c4b3c: retabsppc 0xfffffe000a9c48d4
```
##### `0xfffffe000a99b4e0` → `0xfffffe000a9c4b40` (56 → 56 instrs)
```diff
  0xfffffe000a99b5b8: add sp, sp, #0xa0
- 0xfffffe000a99b5bc: retabsppc 0xfffffe000a99b4e4
+ 0xfffffe000a9c4c1c: retabsppc 0xfffffe000a9c4b44
```
##### `0xfffffe000a99b5c0` → `0xfffffe000a9c4c20` (106 → 106 instrs)
```diff
  0xfffffe000a99b738: add sp, sp, #0x70
- 0xfffffe000a99b73c: retabsppc 0xfffffe000a99b5c4
+ 0xfffffe000a9c4d9c: retabsppc 0xfffffe000a9c4c24
```
##### `0xfffffe000a99b768` → `0xfffffe000a9c4dc8` (21 → 21 instrs)
```diff
  0xfffffe000a99b7b4: add sp, sp, #0x30
- 0xfffffe000a99b7b8: retabsppc 0xfffffe000a99b76c
+ 0xfffffe000a9c4e18: retabsppc 0xfffffe000a9c4dcc
```
##### `0xfffffe000a99b7e0` → `0xfffffe000a9c4e40` (21 → 21 instrs)
```diff
  0xfffffe000a99b82c: add sp, sp, #0x30
- 0xfffffe000a99b830: retabsppc 0xfffffe000a99b7e4
+ 0xfffffe000a9c4e90: retabsppc 0xfffffe000a9c4e44
```
##### `0xfffffe000a99b834` → `0xfffffe000a9c4e94` (18 → 18 instrs)
```diff
  0xfffffe000a99b870: ldp x20, x19, [sp], #0x20
- 0xfffffe000a99b874: autibsppc 0xfffffe000a99b838
+ 0xfffffe000a9c4ed4: autibsppc 0xfffffe000a9c4e98
```
##### `0xfffffe000a99b87c` → `0xfffffe000a9c4edc` (15 → 15 instrs)
```diff
  0xfffffe000a99b8ac: ldp x20, x19, [sp], #0x20
- 0xfffffe000a99b8b0: autibsppc 0xfffffe000a99b880
+ 0xfffffe000a9c4f10: autibsppc 0xfffffe000a9c4ee0
```
##### `0xfffffe000a99b8c0` → `0xfffffe000a9c4f20` (21 → 21 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a99b90c: ldp x29, x30, [sp], #0x10
- 0xfffffe000a99b910: retabsppc 0xfffffe000a99b8c4
+ 0xfffffe000a9c4f70: retabsppc 0xfffffe000a9c4f24
```
##### `0xfffffe000a99b924` → `0xfffffe000a9c4f84` (7 → 7 instrs — refs: '/Library/Caches/com.apple.xbs/FC30A6DA-7908-478A-BB11-968B80', '/Library/Caches/com.apple.xbs/E09B40F7-0D75-4ECD-B640-2994AC')
```diff
  0xfffffe000a99b928: adrp x8, 0xfffffe0007da8000
- 0xfffffe000a99b92c: add x8, x8, #0x96a
+ 0xfffffe000a9c4f8c: add x8, x8, #0x1aa
```
##### `0xfffffe000a99b970` → `0xfffffe000a9c4fd0` (51 → 51 instrs)
```diff
  0xfffffe000a99ba30: add sp, sp, #0xf0
- 0xfffffe000a99ba34: retabsppc 0xfffffe000a99b974
+ 0xfffffe000a9c5094: retabsppc 0xfffffe000a9c4fd4
```
##### `0xfffffe000a99ba3c` → `0xfffffe000a9c509c` (65 → 65 instrs)
```diff
  0xfffffe000a99bb34: add sp, sp, #0x110
- 0xfffffe000a99bb38: retabsppc 0xfffffe000a99ba40
+ 0xfffffe000a9c5198: retabsppc 0xfffffe000a9c50a0
```
##### `0xfffffe000a99bf2c` → `0xfffffe000a9c558c` (230 → 230 instrs)
```diff
  0xfffffe000a99c2b4: add sp, sp, #0x150
- 0xfffffe000a99c2b8: retabsppc 0xfffffe000a99bf30
+ 0xfffffe000a9c5918: retabsppc 0xfffffe000a9c5590
```
##### `0xfffffe000a99c604` → `0xfffffe000a9c5c4c` (13 → 13 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a99c614: mov w8, w1
- 0xfffffe000a99c618: mov w9, #0x33f
+ 0xfffffe000a9c5c60: mov w9, #0x336
```
</details>

#### Removed Functions (1)

| Old VA | Instrs | Referenced Strings |
| :--- | ---: | :--- |
| `0xfffffe000a9a0028` | `81` | — |

## `com.apple.driver.IODARTFamily` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe00079c8a10` → `0xfffffe00079d31a0`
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
| `0xfffffe000a08d030` | `0xfffffe000a0b2640` | `280 → 280` | `7` | — |
| `0xfffffe000a097d44` | `0xfffffe000a0bd354` | `375 → 375` | `4` | `callPlatformFunction`, `IODARTMapper`, `(%s) %s::%s: passed object %p is not IODARTVMAllocator\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a08ded0` | `0xfffffe000a0b34e0` | `30 → 30` | `2` | — |
| `0xfffffe000a092f00` | `0xfffffe000a0b8510` | `95 → 95` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0934b4` | `0xfffffe000a0b8ac4` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a093538` | `0xfffffe000a0b8b48` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a093a44` | `0xfffffe000a0b9054` | `78 → 78` | `2` | `_iomdCacheReclaimStop`, `IODARTMapper`, `(%s) %s::%s: result=%d,_reclaimScheduled=%d\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a096000` | `0xfffffe000a0bb610` | `112 → 112` | `2` | `_iovmFree`, `IODARTMapper`, `(%s) %s::%s: free request at 0x%08x has different number of clie…`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a09c524` | `0xfffffe000a0c1b34` | `388 → 388` | `2` | `retrieveVMLimits`, `externalMethod`, `IODARTMapperClient`, `(%s) %s::%s: GetAllocations: no structure or descriptor\n` |
| `0xfffffe000a08aeb0` | `0xfffffe000a0b04c0` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a08af04` | `0xfffffe000a0b0514` | `17 → 17` | `1` | `dead-mappings` |
| `0xfffffe000a08af60` | `0xfffffe000a0b0570` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a08afe4` | `0xfffffe000a0b05f4` | `367 → 367` | `1` | `dart-options`, `smmu-options`, `manual-availability`, `relaxed-rw-protections`, +12 more |
| `0xfffffe000a08b5a0` | `0xfffffe000a0b0bb0` | `31 → 31` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a08b61c` | `0xfffffe000a0b0c2c` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a08b780` | `0xfffffe000a0b0d90` | `45 → 45` | `1` | — |
| `0xfffffe000a08b834` | `0xfffffe000a0b0e44` | `13 → 13` | `1` | — |
| `0xfffffe000a08b884` | `0xfffffe000a0b0e94` | `39 → 39` | `1` | — |
| `0xfffffe000a08b920` | `0xfffffe000a0b0f30` | `60 → 60` | `1` | — |
| `0xfffffe000a08ba10` | `0xfffffe000a0b1020` | `39 → 39` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a08badc` | `0xfffffe000a0b10ec` | `209 → 209` | `1` | `pt-region-%d`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a08be20` | `0xfffffe000a0b1430` | `83 → 83` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a08bf6c` | `0xfffffe000a0b157c` | `77 → 77` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a08c0a0` | `0xfffffe000a0b16b0` | `109 → 109` | `1` | `%s(%d): L%u(%d) page table @ %p:\n`, `  %016llx`, `%s L%u(%d): %04X:`, `%s\n` |
| `0xfffffe000a08c254` | `0xfffffe000a0b1864` | `50 → 50` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a08c31c` | `0xfffffe000a0b192c` | `648 → 648` | `1` | `real-time`, `l%u-tt-%u`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, +3 more |
| `0xfffffe000a08cd88` | `0xfffffe000a0b2398` | `57 → 57` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a08ceb8` | `0xfffffe000a0b24c8` | `43 → 43` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a08cf88` | `0xfffffe000a0b2598` | `42 → 42` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a08d490` | `0xfffffe000a0b2aa0` | `40 → 40` | `1` | — |
| `0xfffffe000a08d548` | `0xfffffe000a0b2b58` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a08d6ac` | `0xfffffe000a0b2cbc` | `171 → 171` | `1` | `_errorHandlerUnregister`, `IODART`, `(%s) %s::%s: client_function=%p,%p clientObject=%p,%p clientOpti…`, `/IODART.cpp`, +1 more |
| `0xfffffe000a08d994` | `0xfffffe000a0b2fa4` | `13 → 13` | `1` | — |
| `0xfffffe000a08d9c8` | `0xfffffe000a0b2fd8` | `19 → 19` | `1` | — |
| `0xfffffe000a08da9c` | `0xfffffe000a0b30ac` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a08daf0` | `0xfffffe000a0b3100` | `14 → 14` | `1` | — |
| `0xfffffe000a08db28` | `0xfffffe000a0b3138` | `14 → 14` | `1` | — |
| `0xfffffe000a08db70` | `0xfffffe000a0b3180` | `15 → 15` | `1` | — |
| `0xfffffe000a08dbd4` | `0xfffffe000a0b31e4` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a08dc20` | `0xfffffe000a0b3230` | `27 → 27` | `1` | — |
| `0xfffffe000a08dca0` | `0xfffffe000a0b32b0` | `23 → 23` | `1` | — |
| `0xfffffe000a08dcfc` | `0xfffffe000a0b330c` | `23 → 23` | `1` | — |
| `0xfffffe000a08dd58` | `0xfffffe000a0b3368` | `27 → 27` | `1` | — |
| `0xfffffe000a08ddc4` | `0xfffffe000a0b33d4` | `45 → 45` | `1` | — |
| `0xfffffe000a08de78` | `0xfffffe000a0b3488` | `22 → 22` | `1` | — |
| `0xfffffe000a08e018` | `0xfffffe000a0b3628` | `38 → 38` | `1` | `IODART`, `IODARTMapperNub` |
| `0xfffffe000a08e0b0` | `0xfffffe000a0b36c0` | `12 → 12` | `1` | — |
| `0xfffffe000a08e0fc` | `0xfffffe000a0b370c` | `19 → 19` | `1` | `IODARTClient` |
| `0xfffffe000a08e150` | `0xfffffe000a0b3760` | `14 → 14` | `1` | — |
| `0xfffffe000a08e188` | `0xfffffe000a0b3798` | `14 → 14` | `1` | — |
| `0xfffffe000a08e1d0` | `0xfffffe000a0b37e0` | `15 → 15` | `1` | — |
| `0xfffffe000a08e234` | `0xfffffe000a0b3844` | `19 → 19` | `1` | `IODARTClient` |
| `0xfffffe000a08e280` | `0xfffffe000a0b3890` | `27 → 27` | `1` | — |
| `0xfffffe000a08e300` | `0xfffffe000a0b3910` | `23 → 23` | `1` | — |
| `0xfffffe000a08e35c` | `0xfffffe000a0b396c` | `23 → 23` | `1` | — |
| `0xfffffe000a08e3c0` | `0xfffffe000a0b39d0` | `33 → 33` | `1` | — |
| `0xfffffe000a08e444` | `0xfffffe000a0b3a54` | `77 → 77` | `1` | `destroyMapper` |
| `0xfffffe000a08e578` | `0xfffffe000a0b3b88` | `32 → 32` | `1` | — |
| `0xfffffe000a08e5f8` | `0xfffffe000a0b3c08` | `96 → 96` | `1` | `_mapClientBuffer`, `IODARTClient`, `(%s) %s::%s: descriptor map failed\n`, `/IODARTClient.cpp`, +1 more |
| `0xfffffe000a08e778` | `0xfffffe000a0b3d88` | `62 → 62` | `1` | — |
| … | … | … | … | _154 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 214)</i></summary>

##### `0xfffffe000a08d030` → `0xfffffe000a0b2640` (280 → 280 instrs)
```diff
  0xfffffe000a08d0dc: ldp x26, x25, [sp], #0x50
- 0xfffffe000a08d0e0: autibsppc 0xfffffe000a08d034
+ 0xfffffe000a0b26f0: autibsppc 0xfffffe000a0b2644
  0xfffffe000a08d128: ldp x26, x25, [sp], #0x50
- 0xfffffe000a08d12c: autibsppc 0xfffffe000a08d034
+ 0xfffffe000a0b273c: autibsppc 0xfffffe000a0b2644
  0xfffffe000a08d160: ldp x26, x25, [sp], #0x50
- 0xfffffe000a08d164: retabsppc 0xfffffe000a08d034
+ 0xfffffe000a0b2774: retabsppc 0xfffffe000a0b2644
  0xfffffe000a08d24c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a08d250: autibsppc 0xfffffe000a08d034
+ 0xfffffe000a0b2860: autibsppc 0xfffffe000a0b2644
  0xfffffe000a08d320: ldp x26, x25, [sp], #0x50
- 0xfffffe000a08d324: autibsppc 0xfffffe000a08d034
+ 0xfffffe000a0b2934: autibsppc 0xfffffe000a0b2644
  0xfffffe000a08d3c8: ldp x26, x25, [sp], #0x50
- 0xfffffe000a08d3cc: autibsppc 0xfffffe000a08d034
+ 0xfffffe000a0b29dc: autibsppc 0xfffffe000a0b2644
  0xfffffe000a08d47c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a08d480: autibsppc 0xfffffe000a08d034
+ 0xfffffe000a0b2a90: autibsppc 0xfffffe000a0b2644
```
##### `0xfffffe000a097d44` → `0xfffffe000a0bd354` (375 → 375 instrs — refs: 'callPlatformFunction', 'IODARTMapper', '(%s) %s::%s: passed object %p is not IODARTVMAllocator\n')
```diff
  0xfffffe000a097fa8: add sp, sp, #0x90
- 0xfffffe000a097fac: autibsppc 0xfffffe000a097d48
+ 0xfffffe000a0bd5bc: autibsppc 0xfffffe000a0bd358
  0xfffffe000a098040: add sp, sp, #0x90
- 0xfffffe000a098044: autibsppc 0xfffffe000a097d48
+ 0xfffffe000a0bd654: autibsppc 0xfffffe000a0bd358
  0xfffffe000a09814c: add sp, sp, #0x90
- 0xfffffe000a098150: retabsppc 0xfffffe000a097d48
+ 0xfffffe000a0bd760: retabsppc 0xfffffe000a0bd358
  0xfffffe000a098190: add sp, sp, #0x90
- 0xfffffe000a098194: autibsppc 0xfffffe000a097d48
+ 0xfffffe000a0bd7a4: autibsppc 0xfffffe000a0bd358
```
##### `0xfffffe000a08ded0` → `0xfffffe000a0b34e0` (30 → 30 instrs)
```diff
  0xfffffe000a08df08: ldp x22, x21, [sp], #0x30
- 0xfffffe000a08df0c: retabsppc 0xfffffe000a08ded4
+ 0xfffffe000a0b351c: retabsppc 0xfffffe000a0b34e4
  0xfffffe000a08df34: ldp x22, x21, [sp], #0x30
- 0xfffffe000a08df38: autibsppc 0xfffffe000a08ded4
+ 0xfffffe000a0b3548: autibsppc 0xfffffe000a0b34e4
```
##### `0xfffffe000a092f00` → `0xfffffe000a0b8510` (95 → 95 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a092f4c: add sp, sp, #0x40
- 0xfffffe000a092f50: retabsppc 0xfffffe000a092f04
+ 0xfffffe000a0b8560: retabsppc 0xfffffe000a0b8514
  0xfffffe000a093018: add sp, sp, #0x40
- 0xfffffe000a09301c: autibsppc 0xfffffe000a092f04
+ 0xfffffe000a0b862c: autibsppc 0xfffffe000a0b8514
```
##### `0xfffffe000a0934b4` → `0xfffffe000a0b8ac4` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0934f8: add sp, sp, #0x40
- 0xfffffe000a0934fc: autibsppc 0xfffffe000a0934b8
+ 0xfffffe000a0b8b0c: autibsppc 0xfffffe000a0b8ac8
  0xfffffe000a09350c: add sp, sp, #0x40
- 0xfffffe000a093510: retabsppc 0xfffffe000a0934b8
+ 0xfffffe000a0b8b20: retabsppc 0xfffffe000a0b8ac8
```
##### `0xfffffe000a093538` → `0xfffffe000a0b8b48` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a09357c: add sp, sp, #0x40
- 0xfffffe000a093580: autibsppc 0xfffffe000a09353c
+ 0xfffffe000a0b8b90: autibsppc 0xfffffe000a0b8b4c
  0xfffffe000a093590: add sp, sp, #0x40
- 0xfffffe000a093594: retabsppc 0xfffffe000a09353c
+ 0xfffffe000a0b8ba4: retabsppc 0xfffffe000a0b8b4c
```
##### `0xfffffe000a093a44` → `0xfffffe000a0b9054` (78 → 78 instrs — refs: '_iomdCacheReclaimStop', 'IODARTMapper', '(%s) %s::%s: result=%d,_reclaimScheduled=%d\n')
```diff
  0xfffffe000a093b0c: add sp, sp, #0x50
- 0xfffffe000a093b10: retabsppc 0xfffffe000a093a48
+ 0xfffffe000a0b9120: retabsppc 0xfffffe000a0b9058
  0xfffffe000a093b4c: add sp, sp, #0x50
- 0xfffffe000a093b50: autibsppc 0xfffffe000a093a48
+ 0xfffffe000a0b9160: autibsppc 0xfffffe000a0b9058
```
##### `0xfffffe000a096000` → `0xfffffe000a0bb610` (112 → 112 instrs — refs: '_iovmFree', 'IODARTMapper', '(%s) %s::%s: free request at 0x%08x has different number of ')
```diff
  0xfffffe000a0960d8: add sp, sp, #0xa0
- 0xfffffe000a0960dc: autibsppc 0xfffffe000a096004
+ 0xfffffe000a0bb6ec: autibsppc 0xfffffe000a0bb614
  0xfffffe000a096194: add sp, sp, #0xa0
- 0xfffffe000a096198: retabsppc 0xfffffe000a096004
+ 0xfffffe000a0bb7a8: retabsppc 0xfffffe000a0bb614
```
##### `0xfffffe000a09c524` → `0xfffffe000a0c1b34` (388 → 388 instrs — refs: 'retrieveVMLimits', 'externalMethod', 'IODARTMapperClient')
```diff
  0xfffffe000a09c940: add sp, sp, #0xa0
- 0xfffffe000a09c944: autibsppc 0xfffffe000a09c528
+ 0xfffffe000a0c1f54: autibsppc 0xfffffe000a0c1b38
  0xfffffe000a09c98c: add sp, sp, #0xa0
- 0xfffffe000a09c990: retabsppc 0xfffffe000a09c528
+ 0xfffffe000a0c1fa0: retabsppc 0xfffffe000a0c1b38
```
##### `0xfffffe000a08aeb0` → `0xfffffe000a0b04c0` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a08aef4: ldp x29, x30, [sp], #0x10
- 0xfffffe000a08aef8: retabsppc 0xfffffe000a08aeb4
+ 0xfffffe000a0b0508: retabsppc 0xfffffe000a0b04c4
```
##### `0xfffffe000a08af04` → `0xfffffe000a0b0514` (17 → 17 instrs — refs: 'dead-mappings')
```diff
  0xfffffe000a08af40: ldp x29, x30, [sp], #0x10
- 0xfffffe000a08af44: retabsppc 0xfffffe000a08af08
+ 0xfffffe000a0b0554: retabsppc 0xfffffe000a0b0518
```
##### `0xfffffe000a08af60` → `0xfffffe000a0b0570` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a08afa4: ldp x29, x30, [sp], #0x10
- 0xfffffe000a08afa8: retabsppc 0xfffffe000a08af64
+ 0xfffffe000a0b05b8: retabsppc 0xfffffe000a0b0574
```
##### `0xfffffe000a08afe4` → `0xfffffe000a0b05f4` (367 → 367 instrs — refs: 'dart-options', 'smmu-options', 'manual-availability')
```diff
  0xfffffe000a08b4f4: add sp, sp, #0x60
- 0xfffffe000a08b4f8: retabsppc 0xfffffe000a08afe8
+ 0xfffffe000a0b0b08: retabsppc 0xfffffe000a0b05f8
```
##### `0xfffffe000a08b5a0` → `0xfffffe000a0b0bb0` (31 → 31 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a08b5e4: add sp, sp, #0x30
- 0xfffffe000a08b5e8: retabsppc 0xfffffe000a08b5a4
+ 0xfffffe000a0b0bf8: retabsppc 0xfffffe000a0b0bb4
```
##### `0xfffffe000a08b61c` → `0xfffffe000a0b0c2c` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a08b748: add sp, sp, #0x50
- 0xfffffe000a08b74c: autibsppc 0xfffffe000a08b620
+ 0xfffffe000a0b0d5c: autibsppc 0xfffffe000a0b0c30
```
##### `0xfffffe000a08b780` → `0xfffffe000a0b0d90` (45 → 45 instrs)
```diff
  0xfffffe000a08b82c: ldp x22, x21, [sp], #0x30
- 0xfffffe000a08b830: retabsppc 0xfffffe000a08b784
+ 0xfffffe000a0b0e40: retabsppc 0xfffffe000a0b0d94
```
##### `0xfffffe000a08b834` → `0xfffffe000a0b0e44` (13 → 13 instrs)
```diff
  0xfffffe000a08b860: ldp x20, x19, [sp], #0x20
- 0xfffffe000a08b864: retabsppc 0xfffffe000a08b838
+ 0xfffffe000a0b0e74: retabsppc 0xfffffe000a0b0e48
```
##### `0xfffffe000a08b884` → `0xfffffe000a0b0e94` (39 → 39 instrs)
```diff
  0xfffffe000a08b914: ldp x22, x21, [sp], #0x30
- 0xfffffe000a08b918: autibsppc 0xfffffe000a08b884
+ 0xfffffe000a0b0f28: autibsppc 0xfffffe000a0b0e94
```
##### `0xfffffe000a08b920` → `0xfffffe000a0b0f30` (60 → 60 instrs)
```diff
  0xfffffe000a08ba08: ldp x22, x21, [sp], #0x30
- 0xfffffe000a08ba0c: retabsppc 0xfffffe000a08b924
+ 0xfffffe000a0b101c: retabsppc 0xfffffe000a0b0f34
```
##### `0xfffffe000a08ba10` → `0xfffffe000a0b1020` (39 → 39 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a08ba80: add sp, sp, #0x40
- 0xfffffe000a08ba84: retabsppc 0xfffffe000a08ba14
+ 0xfffffe000a0b1094: retabsppc 0xfffffe000a0b1024
```
##### `0xfffffe000a08badc` → `0xfffffe000a0b10ec` (209 → 209 instrs — refs: 'pt-region-%d', '/IODART.cpp', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a08bd84: add sp, sp, #0x110
- 0xfffffe000a08bd88: retabsppc 0xfffffe000a08bae0
+ 0xfffffe000a0b1398: retabsppc 0xfffffe000a0b10f0
```
##### `0xfffffe000a08be20` → `0xfffffe000a0b1430` (83 → 83 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a08bf34: add sp, sp, #0x30
- 0xfffffe000a08bf38: retabsppc 0xfffffe000a08be24
+ 0xfffffe000a0b1548: retabsppc 0xfffffe000a0b1434
```
##### `0xfffffe000a08bf6c` → `0xfffffe000a0b157c` (77 → 77 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a08c044: add sp, sp, #0x70
- 0xfffffe000a08c048: retabsppc 0xfffffe000a08bf70
+ 0xfffffe000a0b1658: retabsppc 0xfffffe000a0b1580
```
##### `0xfffffe000a08c0a0` → `0xfffffe000a0b16b0` (109 → 109 instrs — refs: '%s(%d): L%u(%d) page table @ %p:\n', '  %016llx', '%s L%u(%d): %04X:')
```diff
  0xfffffe000a08c168: add sp, sp, #0x1a0
- 0xfffffe000a08c16c: retabsppc 0xfffffe000a08c0a4
+ 0xfffffe000a0b177c: retabsppc 0xfffffe000a0b16b4
```
##### `0xfffffe000a08c254` → `0xfffffe000a0b1864` (50 → 50 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a08c2cc: add sp, sp, #0x30
- 0xfffffe000a08c2d0: retabsppc 0xfffffe000a08c258
+ 0xfffffe000a0b18e0: retabsppc 0xfffffe000a0b1868
```
##### `0xfffffe000a08c31c` → `0xfffffe000a0b192c` (648 → 648 instrs — refs: 'real-time', 'l%u-tt-%u', '/IODART.cpp')
```diff
  0xfffffe000a08cc70: add sp, sp, #0x130
- 0xfffffe000a08cc74: retabsppc 0xfffffe000a08c320
+ 0xfffffe000a0b2284: retabsppc 0xfffffe000a0b1930
```
##### `0xfffffe000a08cd88` → `0xfffffe000a0b2398` (57 → 57 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a08ce1c: add sp, sp, #0x30
- 0xfffffe000a08ce20: retabsppc 0xfffffe000a08cd8c
+ 0xfffffe000a0b2430: retabsppc 0xfffffe000a0b239c
```
##### `0xfffffe000a08ceb8` → `0xfffffe000a0b24c8` (43 → 43 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a08cf38: add sp, sp, #0x40
- 0xfffffe000a08cf3c: retabsppc 0xfffffe000a08cebc
+ 0xfffffe000a0b254c: retabsppc 0xfffffe000a0b24cc
```
##### `0xfffffe000a08cf88` → `0xfffffe000a0b2598` (42 → 42 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a08cff8: add sp, sp, #0x40
- 0xfffffe000a08cffc: autibsppc 0xfffffe000a08cf8c
+ 0xfffffe000a0b260c: autibsppc 0xfffffe000a0b259c
```
##### `0xfffffe000a08d490` → `0xfffffe000a0b2aa0` (40 → 40 instrs)
```diff
  0xfffffe000a08d528: ldp x24, x23, [sp], #0x40
- 0xfffffe000a08d52c: retabsppc 0xfffffe000a08d494
+ 0xfffffe000a0b2b3c: retabsppc 0xfffffe000a0b2aa4
```
##### `0xfffffe000a08d548` → `0xfffffe000a0b2b58` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a08d680: add sp, sp, #0x70
- 0xfffffe000a08d684: retabsppc 0xfffffe000a08d54c
+ 0xfffffe000a0b2c94: retabsppc 0xfffffe000a0b2b5c
```
##### `0xfffffe000a08d6ac` → `0xfffffe000a0b2cbc` (171 → 171 instrs — refs: '_errorHandlerUnregister', 'IODART', '(%s) %s::%s: client_function=%p,%p clientObject=%p,%p client')
```diff
  0xfffffe000a08d91c: add sp, sp, #0xd0
- 0xfffffe000a08d920: retabsppc 0xfffffe000a08d6b0
+ 0xfffffe000a0b2f30: retabsppc 0xfffffe000a0b2cc0
```
##### `0xfffffe000a08d994` → `0xfffffe000a0b2fa4` (13 → 13 instrs)
```diff
  0xfffffe000a08d9c0: add sp, sp, #0x20
- 0xfffffe000a08d9c4: retabsppc 0xfffffe000a08d998
+ 0xfffffe000a0b2fd4: retabsppc 0xfffffe000a0b2fa8
```
##### `0xfffffe000a08d9c8` → `0xfffffe000a0b2fd8` (19 → 19 instrs)
```diff
  0xfffffe000a08da0c: ldp x20, x19, [sp], #0x20
- 0xfffffe000a08da10: retabsppc 0xfffffe000a08d9cc
+ 0xfffffe000a0b3020: retabsppc 0xfffffe000a0b2fdc
```
##### `0xfffffe000a08da9c` → `0xfffffe000a0b30ac` (19 → 19 instrs — refs: 'IODARTMapperNub')
```diff
  0xfffffe000a08dae0: ldp x29, x30, [sp], #0x10
- 0xfffffe000a08dae4: retabsppc 0xfffffe000a08daa0
+ 0xfffffe000a0b30f4: retabsppc 0xfffffe000a0b30b0
```
##### `0xfffffe000a08daf0` → `0xfffffe000a0b3100` (14 → 14 instrs)
```diff
  0xfffffe000a08db20: ldp x29, x30, [sp], #0x10
- 0xfffffe000a08db24: retabsppc 0xfffffe000a08daf4
+ 0xfffffe000a0b3134: retabsppc 0xfffffe000a0b3104
```
##### `0xfffffe000a08db28` → `0xfffffe000a0b3138` (14 → 14 instrs)
```diff
  0xfffffe000a08db58: ldp x29, x30, [sp], #0x10
- 0xfffffe000a08db5c: retabsppc 0xfffffe000a08db2c
+ 0xfffffe000a0b316c: retabsppc 0xfffffe000a0b313c
```
##### `0xfffffe000a08db70` → `0xfffffe000a0b3180` (15 → 15 instrs)
```diff
  0xfffffe000a08dba0: ldp x20, x19, [sp], #0x20
- 0xfffffe000a08dba4: autibsppc 0xfffffe000a08db74
+ 0xfffffe000a0b31b4: autibsppc 0xfffffe000a0b3184
```
##### `0xfffffe000a08dbd4` → `0xfffffe000a0b31e4` (19 → 19 instrs — refs: 'IODARTMapperNub')
```diff
  0xfffffe000a08dc18: ldp x29, x30, [sp], #0x10
- 0xfffffe000a08dc1c: retabsppc 0xfffffe000a08dbd8
+ 0xfffffe000a0b322c: retabsppc 0xfffffe000a0b31e8
```
##### `0xfffffe000a08dc20` → `0xfffffe000a0b3230` (27 → 27 instrs)
```diff
  0xfffffe000a08dc84: ldp x20, x19, [sp], #0x20
- 0xfffffe000a08dc88: retabsppc 0xfffffe000a08dc24
+ 0xfffffe000a0b3298: retabsppc 0xfffffe000a0b3234
```
</details>
