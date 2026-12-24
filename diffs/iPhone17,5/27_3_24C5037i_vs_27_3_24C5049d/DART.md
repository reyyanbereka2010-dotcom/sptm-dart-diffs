# DART High-Level Diff: 27.3 beta (24C5037i) → 27.3 beta 2 (24C5049d)

## Kext Overview

| Kext | Status | Functions (Old → New) | Changed / Added / Removed | Strings (+/-) |
| :--- | :--- | :---: | :---: | :---: |
| `com.apple.driver.AppleT8110DART` | `changed` | `172 → 172` | `1 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.AudioSharedDARTMapperProxy` | `changed` | `158 → 157` | `46 / +0 / -1` | `+0 / -0` |
| `com.apple.driver.IODARTFamily` | `unchanged` | `398 → 398` | `0 / +0 / -0` | `+0 / -0` |

## `com.apple.driver.AppleT8110DART` — 🔄 CHANGED

- **Fileset VM**: `0xfffffff0077be150` → `0xfffffff0077b14e0`
- **Semantic Strings**: `235` → `235` (+0 / -0)

### Section Deltas

| Section | Old Size | New Size | Delta |
| :--- | ---: | ---: | ---: |
| `__TEXT.__const` | `0x60` (96) | `0x60` (96) | `0` |
| `__TEXT.__cstring` | `0x2963` (10595) | `0x2963` (10595) | `0` |
| `__TEXT_EXEC.__text` | `0x102a0` (66208) | `0x102a0` (66208) | `0` |
| `__TEXT_EXEC.__auth_stubs` | `0x350` (848) | `0x350` (848) | `0` |
| `__DATA.__data` | `0xc8` (200) | `0xc8` (200) | `0` |
| `__DATA.__common` | `0x38` (56) | `0x38` (56) | `0` |
| `__DATA.__bss` | `0x48` (72) | `0x48` (72) | `0` |
| `__DATA_CONST.__mod_init_func` | `0x8` (8) | `0x8` (8) | `0` |
| `__DATA_CONST.__mod_term_func` | `0x8` (8) | `0x8` (8) | `0` |
| `__DATA_CONST.__const` | `0x790` (1936) | `0x790` (1936) | `0` |
| `__DATA_CONST.__kalloc_type` | `0x2c0` (704) | `0x2c0` (704) | `0` |
| `__DATA_CONST.__kalloc_var` | `0x410` (1040) | `0x410` (1040) | `0` |
| `__DATA_CONST.__auth_got` | `0x1a8` (424) | `0x1a8` (424) | `0` |
| `__DATA_CONST.__got` | `0x40` (64) | `0x40` (64) | `0` |

### String Deltas

_No semantic string changes._
### Function Diff

- **Functions**: `172` → `172` (`identical=171`, `changed=1`, `added=0`, `removed=0`)

#### Changed Functions

| Old VA | New VA | Instrs (Old → New) | Changed Ops | Referenced Strings |
| :--- | :--- | :---: | ---: | :--- |
| `0xfffffff009894714` | `0xfffffff009802e34` | `416 → 416` | `1` | `SMMU`, `DART`, ` after shutdown`, `_fatalException`, +28 more |

<details>
<summary><i>View normalized instruction diffs (top 1 of 1)</i></summary>

##### `0xfffffff009894714` → `0xfffffff009802e34` (416 → 416 instrs — refs: 'SMMU', 'DART', ' after shutdown')
```diff
  0xfffffff009894a6c: ldrsw x16, [x17, x16, lsl #2]
- 0xfffffff009894a70: adr x17, 0xfffffff009894a70
+ 0xfffffff009803190: adr x17, 0xfffffff009803190
```
</details>

## `com.apple.driver.AudioSharedDARTMapperProxy` — 🔄 CHANGED

- **Fileset VM**: `0xfffffff007d978b0` → `0xfffffff007d70c50`
- **Semantic Strings**: `32` → `32` (+0 / -0)

### Section Deltas

| Section | Old Size | New Size | Delta |
| :--- | ---: | ---: | ---: |
| `__TEXT.__const` | `0x20` (32) | `0x20` (32) | `0` |
| `__TEXT.__cstring` | `0x8e9` (2281) | `0x8e9` (2281) | `0` |
| `__TEXT.__os_log` | `0xf8` (248) | `0xf8` (248) | `0` |
| `__TEXT_EXEC.__text` | `0x5bbc` (23484) | `0x5b98` (23448) | `-36` |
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

- **Functions**: `158` → `157` (`identical=111`, `changed=46`, `added=0`, `removed=1`)

#### Changed Functions

| Old VA | New VA | Instrs (Old → New) | Changed Ops | Referenced Strings |
| :--- | :--- | :---: | ---: | :--- |
| `0xfffffff00aab6858` | `0xfffffff00a9baeb0` | `285 → 279` | `107` | — |
| `0xfffffff00aab3c4c` | `0xfffffff00a9b830c` | `211 → 205` | `106` | — |
| `0xfffffff00aab6f10` | `0xfffffff00a9bb52c` | `90 → 151` | `61` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffff00aab72bc` | `0xfffffff00a9bb9a8` | `89 → 150` | `61` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffff00aab6ccc` | `0xfffffff00a9bb30c` | `145 → 136` | `30` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffff00aab7084` | `0xfffffff00a9bb794` | `142 → 133` | `30` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffff00aab482c` | `0xfffffff00a9b8ed4` | `407 → 401` | `27` | — |
| `0xfffffff00aab5c04` | `0xfffffff00a9ba294` | `151 → 144` | `15` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffff00aab5e60` | `0xfffffff00a9ba4d4` | `170 → 163` | `12` | — |
| `0xfffffff00aab465c` | `0xfffffff00a9b8d04` | `22 → 22` | `4` | — |
| `0xfffffff00aab46b4` | `0xfffffff00a9b8d5c` | `29 → 29` | `4` | — |
| `0xfffffff00aab4770` | `0xfffffff00a9b8e18` | `47 → 47` | `4` | — |
| `0xfffffff00aab566c` | `0xfffffff00a9b9cfc` | `139 → 139` | `4` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffff00aab7690` | `0xfffffff00a9bbe70` | `105 → 105` | `4` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffff00aab32ac` | `0xfffffff00a9b796c` | `7 → 7` | `1` | `/Library/Caches/com.apple.xbs/3C673598-3FEA-4BC4-8B07-1A4970AAF8…`, `/Library/Caches/com.apple.xbs/86B9E49E-EFB2-46FD-94DF-72AE05725D…` |
| `0xfffffff00aab3f98` | `0xfffffff00a9b8640` | `13 → 13` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffff00aab5898` | `0xfffffff00a9b9f28` | `152 → 152` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffff00aab6468` | `0xfffffff00a9baac0` | `93 → 93` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffff00aab7834` | `0xfffffff00a9bc014` | `101 → 101` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffff00aab7f5c` | `0xfffffff00a9bc5f8` | `12 → 12` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid result returned from setupUseCase" @%s:%d` |
| `0xfffffff00aab7f8c` | `0xfffffff00a9bc628` | `12 → 12` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid result returned from suspend" @%s:%d` |
| `0xfffffff00aab7fbc` | `0xfffffff00a9bc658` | `12 → 12` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid result returned from resume" @%s:%d` |
| `0xfffffff00aab7fec` | `0xfffffff00a9bc688` | `7 → 7` | `1` | — |
| `0xfffffff00aab8008` | `0xfffffff00a9bc6a4` | `7 → 7` | `1` | — |
| `0xfffffff00aab8024` | `0xfffffff00a9bc6c0` | `13 → 13` | `1` | `SharedDARTMapperService_C.c`, `"TB_ASSERT: " "(server->resume != ((void*)0)) && \"implementatio…` |
| `0xfffffff00aab8058` | `0xfffffff00a9bc6f4` | `7 → 7` | `1` | — |
| `0xfffffff00aab8074` | `0xfffffff00a9bc710` | `7 → 7` | `1` | — |
| `0xfffffff00aab8090` | `0xfffffff00a9bc72c` | `13 → 13` | `1` | `SharedDARTMapperService_C.c`, `"TB_ASSERT: " "(server->suspend != ((void*)0)) && \"implementati…` |
| `0xfffffff00aab80c4` | `0xfffffff00a9bc760` | `7 → 7` | `1` | — |
| `0xfffffff00aab80e0` | `0xfffffff00a9bc77c` | `7 → 7` | `1` | — |
| `0xfffffff00aab80fc` | `0xfffffff00a9bc798` | `13 → 13` | `1` | `SharedDARTMapperService_C.c`, `"TB_ASSERT: " "(server->setupusecase != ((void*)0)) && \"impleme…` |
| `0xfffffff00aab8130` | `0xfffffff00a9bc7cc` | `8 → 8` | `1` | — |
| `0xfffffff00aab8150` | `0xfffffff00a9bc7ec` | `14 → 14` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "unrecognized selector: %llu" @%s:%d` |
| `0xfffffff00aab8188` | `0xfffffff00a9bc824` | `11 → 11` | `1` | `SharedDARTMapperService_C.c`, `setupUseCase` |
| `0xfffffff00aab81b4` | `0xfffffff00a9bc850` | `11 → 11` | `1` | `SharedDARTMapperService_C.c`, `suspend` |
| `0xfffffff00aab81e0` | `0xfffffff00a9bc87c` | `11 → 11` | `1` | `SharedDARTMapperService_C.c`, `resume` |
| `0xfffffff00aab820c` | `0xfffffff00a9bc8a8` | `8 → 8` | `1` | — |
| `0xfffffff00aab822c` | `0xfffffff00a9bc8c8` | `8 → 8` | `1` | — |
| `0xfffffff00aab824c` | `0xfffffff00a9bc8e8` | `8 → 8` | `1` | — |
| `0xfffffff00aab826c` | `0xfffffff00a9bc908` | `8 → 8` | `1` | — |
| `0xfffffff00aab828c` | `0xfffffff00a9bc928` | `8 → 8` | `1` | — |
| `0xfffffff00aab82ac` | `0xfffffff00a9bc948` | `8 → 8` | `1` | — |
| `0xfffffff00aab82cc` | `0xfffffff00a9bc968` | `8 → 8` | `1` | — |
| `0xfffffff00aab82ec` | `0xfffffff00a9bc988` | `8 → 8` | `1` | — |
| `0xfffffff00aab830c` | `0xfffffff00a9bc9a8` | `8 → 8` | `1` | — |
| `0xfffffff00aab832c` | `0xfffffff00a9bc9c8` | `8 → 8` | `1` | — |

<details>
<summary><i>View normalized instruction diffs (top 40 of 46)</i></summary>

##### `0xfffffff00aab6858` → `0xfffffff00a9baeb0` (285 → 279 instrs)
```diff
  0xfffffff00aab68cc: mov x20, x0
- 0xfffffff00aab68d0: cbnz w0, 0xfffffff00aab6c90
+ 0xfffffff00a9baf28: cbnz w0, 0xfffffff00a9bb2d0
  0xfffffff00aab6904: ldr w8, [sp]
- 0xfffffff00aab6908: mov w9, #0x7472
+ 0xfffffff00a9baf60: mov w9, #0x6168
  0xfffffff00aab6910: cmp w8, w9
- 0xfffffff00aab6914: b.gt 0xfffffff00aab6974
- 0xfffffff00aab6918: mov w9, #0x6b43
+ 0xfffffff00a9baf6c: b.le 0xfffffff00a9bafd4
+ 0xfffffff00a9baf70: mov w9, #0x736f
+ 0xfffffff00a9baf74: movk w9, #0x7364, lsl #16
+ 0xfffffff00a9baf78: cmp w8, w9
+ 0xfffffff00a9baf7c: b.le 0xfffffff00a9bb080
+ 0xfffffff00a9baf80: mov w9, #0x6460
+ 0xfffffff00a9baf84: movk w9, #0x736e, lsl #16
+ 0xfffffff00a9baf88: cmp w8, w9
+ 0xfffffff00a9baf8c: b.le 0xfffffff00a9bb140
+ 0xfffffff00a9baf90: mov w9, #0x7663
+ 0xfffffff00a9baf94: movk w9, #0x7370, lsl #16
+ 0xfffffff00a9baf98: cmp w8, w9
+ 0xfffffff00a9baf9c: b.gt 0xfffffff00a9bb260
+ 0xfffffff00a9bafa0: mov w9, #0x94bc
+ 0xfffffff00a9bafa4: movk w9, #0x8c8f, lsl #16
+ 0xfffffff00a9bafa8: add w9, w8, w9
+ 0xfffffff00a9bafac: cmp w9, #0xe
+ 0xfffffff00a9bafb0: b.hi 0xfffffff00a9bafc8
+ 0xfffffff00a9bafb4: mov w10, #0x1
+ 0xfffffff00a9bafb8: lsl w9, w10, w9
+ 0xfffffff00a9bafbc: mov w10, #0x4801
+ 0xfffffff00a9bafc0: tst w9, w10
+ 0xfffffff00a9bafc4: b.ne 0xfffffff00a9bb280
+ 0xfffffff00a9bafc8: mov w9, #0x6461
+ 0xfffffff00a9bafcc: movk w9, #0x736e, lsl #16
+ 0xfffffff00a9bafd0: b 0xfffffff00a9bb278
+ 0xfffffff00a9bafd4: mov w9, #0x636a
  0xfffffff00aab6920: cmp w8, w9
- 0xfffffff00aab6924: b.gt 0xfffffff00aab69d0
+ 0xfffffff00a9bafe0: b.gt 0xfffffff00a9bb038
  0xfffffff00aab6930: cmp w8, w9
- 0xfffffff00aab6934: b.le 0xfffffff00aab6a68
- 0xfffffff00aab6938: mov w9, #0x7467
- 0xfffffff00aab693c: movk w9, #0x6578, lsl #16
- 0xfffffff00aab6940: cmp w8, w9
- 0xfffffff00aab6944: b.gt 0xfffffff00aab6b54
- 0xfffffff00aab6948: mov w9, #0x7078
- 0xfffffff00aab694c: movk w9, #0x6164, lsl #16
- 0xfffffff00aab6950: cmp w8, w9
- 0xfffffff00aab6954: b.eq 0xfffffff00aab6c40
- 0xfffffff00aab6958: mov w9, #0x744f
- 0xfffffff00aab695c: movk w9, #0x616c, lsl #16
- 0xfffffff00aab6960: cmp w8, w9
- 0xfffffff00aab6964: b.eq 0xfffffff00aab6c40
- 0xfffffff00aab6968: mov w9, #0x6820
- 0xfffffff00aab696c: movk w9, #0x6170, lsl #16
- 0xfffffff00aab6970: b 0xfffffff00aab6c38
- 0xfffffff00aab6974: mov w9, #0x7268
- 0xfffffff00aab6978: movk w9, #0x7369, lsl #16
- 0xfffffff00aab697c: cmp w8, w9
- 0xfffffff00aab6980: b.gt 0xfffffff00aab6a1c
- 0xfffffff00aab6984: mov w9, #0x7262
- 0xfffffff00aab6988: movk w9, #0x7065, lsl #16
- 0xfffffff00aab698c: cmp w8, w9
- 0xfffffff00aab6990: b.le 0xfffffff00aab6aac
- 0xfffffff00aab6994: mov w9, #0x736f
- 0xfffffff00aab6998: movk w9, #0x7364, lsl #16
- 0xfffffff00aab699c: cmp w8, w9
- 0xfffffff00aab69a0: b.gt 0xfffffff00aab6b80
- 0xfffffff00aab69a4: mov w9, #0x7263
- 0xfffffff00aab69a8: movk w9, #0x7065, lsl #16
- 0xfffffff00aab69ac: cmp w8, w9
- 0xfffffff00aab69b0: b.eq 0xfffffff00aab6c40
- 0xfffffff00aab69b4: mov w9, #0x6376
- 0xfffffff00aab69b8: movk w9, #0x7265, lsl #16
- 0xfffffff00aab69bc: cmp w8, w9
- 0xfffffff00aab69c0: b.eq 0xfffffff00aab6c40
- 0xfffffff00aab69c4: mov w9, #0x6641
- 0xfffffff00aab69c8: movk w9, #0x7265, lsl #16
- 0xfffffff00aab69cc: b 0xfffffff00aab6c38
- 0xfffffff00aab69d0: mov w9, #0x7472
- 0xfffffff00aab69d4: movk w9, #0x6870, lsl #16
- 0xfffffff00aab69d8: cmp w8, w9
- 0xfffffff00aab69dc: b.le 0xfffffff00aab6ae8
- 0xfffffff00aab69e0: mov w9, #0x6143
- 0xfffffff00aab69e4: movk w9, #0x6c70, lsl #16
- 0xfffffff00aab69e8: cmp w8, w9
- 0xfffffff00aab69ec: b.gt 0xfffffff00aab6bac
- 0xfffffff00aab69f0: mov w9, #0x7473
- 0xfffffff00aab69f4: movk w9, #0x6870, lsl #16
- 0xfffffff00aab69f8: cmp w8, w9
- 0xfffffff00aab69fc: b.eq 0xfffffff00aab6c40
- 0xfffffff00aab6a00: mov w9, #0x6920
- 0xfffffff00aab6a04: movk w9, #0x6c61, lsl #16
- 0xfffffff00aab6a08: cmp w8, w9
- 0xfffffff00aab6a0c: b.eq 0xfffffff00aab6c40
- 0xfffffff00aab6a10: mov w9, #0x6f70
- 0xfffffff00aab6a14: movk w9, #0x6c6f, lsl #16
- 0xfffffff00aab6a18: b 0xfffffff00aab6c38
- 0xfffffff00aab6a1c: mov w9, #0x7663
- 0xfffffff00aab6a20: movk w9, #0x7370, lsl #16
- 0xfffffff00aab6a24: cmp w8, w9
- 0xfffffff00aab6a28: b.gt 0xfffffff00aab6b24
- 0xfffffff00aab6a2c: mov w9, #0x6b43
- 0xfffffff00aab6a30: movk w9, #0x7370, lsl #16
- 0xfffffff00aab6a34: cmp w8, w9
- 0xfffffff00aab6a38: b.gt 0xfffffff00aab6bd8
- 0xfffffff00aab6a3c: mov w9, #0x7269
- 0xfffffff00aab6a40: movk w9, #0x7369, lsl #16
- 0xfffffff00aab6a44: cmp w8, w9
- 0xfffffff00aab6a48: b.eq 0xfffffff00aab6c40
- 0xfffffff00aab6a4c: mov w9, #0x6c62
- 0xfffffff00aab6a50: movk w9, #0x736c, lsl #16
- 0xfffffff00aab6a54: cmp w8, w9
- 0xfffffff00aab6a58: b.eq 0xfffffff00aab6c40
- 0xfffffff00aab6a5c: mov w9, #0x6461
- 0xfffffff00aab6a60: movk w9, #0x736e, lsl #16
- 0xfffffff00aab6a64: b 0xfffffff00aab6c38
+ 0xfffffff00a9baff0: b.gt 0xfffffff00a9bb0cc
  ... (107 changed ops total, truncated)
```
##### `0xfffffff00aab3c4c` → `0xfffffff00a9b830c` (211 → 205 instrs)
```diff
  0xfffffff00aab3c4c: bti c
- 0xfffffff00aab3c50: mov w8, #0x7472
+ 0xfffffff00a9b8310: mov w8, #0x6168
  0xfffffff00aab3c58: cmp w1, w8
- 0xfffffff00aab3c5c: b.gt 0xfffffff00aab3cbc
- 0xfffffff00aab3c60: mov w8, #0x6b43
+ 0xfffffff00a9b831c: b.le 0xfffffff00a9b8384
+ 0xfffffff00a9b8320: mov w8, #0x736f
+ 0xfffffff00a9b8324: movk w8, #0x7364, lsl #16
+ 0xfffffff00a9b8328: cmp w1, w8
+ 0xfffffff00a9b832c: b.le 0xfffffff00a9b8430
+ 0xfffffff00a9b8330: mov w8, #0x6460
+ 0xfffffff00a9b8334: movk w8, #0x736e, lsl #16
+ 0xfffffff00a9b8338: cmp w1, w8
+ 0xfffffff00a9b833c: b.le 0xfffffff00a9b84f0
+ 0xfffffff00a9b8340: mov w8, #0x7663
+ 0xfffffff00a9b8344: movk w8, #0x7370, lsl #16
+ 0xfffffff00a9b8348: cmp w1, w8
+ 0xfffffff00a9b834c: b.gt 0xfffffff00a9b8610
+ 0xfffffff00a9b8350: mov w8, #0x94bc
+ 0xfffffff00a9b8354: movk w8, #0x8c8f, lsl #16
+ 0xfffffff00a9b8358: add w8, w1, w8
+ 0xfffffff00a9b835c: cmp w8, #0xe
+ 0xfffffff00a9b8360: b.hi 0xfffffff00a9b8378
+ 0xfffffff00a9b8364: mov w9, #0x1
+ 0xfffffff00a9b8368: lsl w8, w9, w8
+ 0xfffffff00a9b836c: mov w9, #0x4801
+ 0xfffffff00a9b8370: tst w8, w9
+ 0xfffffff00a9b8374: b.ne 0xfffffff00a9b8630
+ 0xfffffff00a9b8378: mov w8, #0x6461
+ 0xfffffff00a9b837c: movk w8, #0x736e, lsl #16
+ 0xfffffff00a9b8380: b 0xfffffff00a9b8628
+ 0xfffffff00a9b8384: mov w8, #0x636a
  0xfffffff00aab3c68: cmp w1, w8
- 0xfffffff00aab3c6c: b.gt 0xfffffff00aab3d18
+ 0xfffffff00a9b8390: b.gt 0xfffffff00a9b83e8
  0xfffffff00aab3c78: cmp w1, w8
- 0xfffffff00aab3c7c: b.le 0xfffffff00aab3db0
- 0xfffffff00aab3c80: mov w8, #0x7467
- 0xfffffff00aab3c84: movk w8, #0x6578, lsl #16
- 0xfffffff00aab3c88: cmp w1, w8
- 0xfffffff00aab3c8c: b.gt 0xfffffff00aab3e9c
- 0xfffffff00aab3c90: mov w8, #0x7078
- 0xfffffff00aab3c94: movk w8, #0x6164, lsl #16
- 0xfffffff00aab3c98: cmp w1, w8
- 0xfffffff00aab3c9c: b.eq 0xfffffff00aab3f88
- 0xfffffff00aab3ca0: mov w8, #0x744f
- 0xfffffff00aab3ca4: movk w8, #0x616c, lsl #16
- 0xfffffff00aab3ca8: cmp w1, w8
- 0xfffffff00aab3cac: b.eq 0xfffffff00aab3f88
- 0xfffffff00aab3cb0: mov w8, #0x6820
- 0xfffffff00aab3cb4: movk w8, #0x6170, lsl #16
- 0xfffffff00aab3cb8: b 0xfffffff00aab3f80
- 0xfffffff00aab3cbc: mov w8, #0x7268
- 0xfffffff00aab3cc0: movk w8, #0x7369, lsl #16
- 0xfffffff00aab3cc4: cmp w1, w8
- 0xfffffff00aab3cc8: b.gt 0xfffffff00aab3d64
- 0xfffffff00aab3ccc: mov w8, #0x7262
- 0xfffffff00aab3cd0: movk w8, #0x7065, lsl #16
- 0xfffffff00aab3cd4: cmp w1, w8
- 0xfffffff00aab3cd8: b.le 0xfffffff00aab3df4
- 0xfffffff00aab3cdc: mov w8, #0x736f
- 0xfffffff00aab3ce0: movk w8, #0x7364, lsl #16
- 0xfffffff00aab3ce4: cmp w1, w8
- 0xfffffff00aab3ce8: b.gt 0xfffffff00aab3ec8
- 0xfffffff00aab3cec: mov w8, #0x7263
- 0xfffffff00aab3cf0: movk w8, #0x7065, lsl #16
- 0xfffffff00aab3cf4: cmp w1, w8
- 0xfffffff00aab3cf8: b.eq 0xfffffff00aab3f88
- 0xfffffff00aab3cfc: mov w8, #0x6376
- 0xfffffff00aab3d00: movk w8, #0x7265, lsl #16
- 0xfffffff00aab3d04: cmp w1, w8
- 0xfffffff00aab3d08: b.eq 0xfffffff00aab3f88
- 0xfffffff00aab3d0c: mov w8, #0x6641
- 0xfffffff00aab3d10: movk w8, #0x7265, lsl #16
- 0xfffffff00aab3d14: b 0xfffffff00aab3f80
- 0xfffffff00aab3d18: mov w8, #0x7472
- 0xfffffff00aab3d1c: movk w8, #0x6870, lsl #16
- 0xfffffff00aab3d20: cmp w1, w8
- 0xfffffff00aab3d24: b.le 0xfffffff00aab3e30
- 0xfffffff00aab3d28: mov w8, #0x6143
- 0xfffffff00aab3d2c: movk w8, #0x6c70, lsl #16
- 0xfffffff00aab3d30: cmp w1, w8
- 0xfffffff00aab3d34: b.gt 0xfffffff00aab3ef4
- 0xfffffff00aab3d38: mov w8, #0x7473
- 0xfffffff00aab3d3c: movk w8, #0x6870, lsl #16
- 0xfffffff00aab3d40: cmp w1, w8
- 0xfffffff00aab3d44: b.eq 0xfffffff00aab3f88
- 0xfffffff00aab3d48: mov w8, #0x6920
- 0xfffffff00aab3d4c: movk w8, #0x6c61, lsl #16
- 0xfffffff00aab3d50: cmp w1, w8
- 0xfffffff00aab3d54: b.eq 0xfffffff00aab3f88
- 0xfffffff00aab3d58: mov w8, #0x6f70
- 0xfffffff00aab3d5c: movk w8, #0x6c6f, lsl #16
- 0xfffffff00aab3d60: b 0xfffffff00aab3f80
- 0xfffffff00aab3d64: mov w8, #0x7663
- 0xfffffff00aab3d68: movk w8, #0x7370, lsl #16
- 0xfffffff00aab3d6c: cmp w1, w8
- 0xfffffff00aab3d70: b.gt 0xfffffff00aab3e6c
- 0xfffffff00aab3d74: mov w8, #0x6b43
- 0xfffffff00aab3d78: movk w8, #0x7370, lsl #16
- 0xfffffff00aab3d7c: cmp w1, w8
- 0xfffffff00aab3d80: b.gt 0xfffffff00aab3f20
- 0xfffffff00aab3d84: mov w8, #0x7269
- 0xfffffff00aab3d88: movk w8, #0x7369, lsl #16
- 0xfffffff00aab3d8c: cmp w1, w8
- 0xfffffff00aab3d90: b.eq 0xfffffff00aab3f88
- 0xfffffff00aab3d94: mov w8, #0x6c62
- 0xfffffff00aab3d98: movk w8, #0x736c, lsl #16
- 0xfffffff00aab3d9c: cmp w1, w8
- 0xfffffff00aab3da0: b.eq 0xfffffff00aab3f88
- 0xfffffff00aab3da4: mov w8, #0x6461
- 0xfffffff00aab3da8: movk w8, #0x736e, lsl #16
- 0xfffffff00aab3dac: b 0xfffffff00aab3f80
+ 0xfffffff00a9b83a0: b.gt 0xfffffff00a9b847c
  ... (106 changed ops total, truncated)
```
##### `0xfffffff00aab6f10` → `0xfffffff00a9bb52c` (90 → 151 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffff00aab6f84: mov x20, x0
- 0xfffffff00aab6f88: cbnz w0, 0xfffffff00aab7024
+ 0xfffffff00a9bb5a4: cbnz w0, 0xfffffff00a9bb72c
  0xfffffff00aab6fd0: bl 0xfffffff00aab861c
+ 0xfffffff00a9bb5f0: str wzr, [sp, #0x20]
  0xfffffff00aab6fd4: add x0, sp, #0x60
- 0xfffffff00aab6fd8: add x1, x21, #0x14
+ 0xfffffff00a9bb5f8: add x1, sp, #0x20
  0xfffffff00aab6fdc: bl 0xfffffff00aab79c8
+ 0xfffffff00a9bb600: ldr w8, [sp, #0x20]
+ 0xfffffff00a9bb604: mov w9, #0x4c52
+ 0xfffffff00a9bb608: movk w9, #0x6164, lsl #16
+ 0xfffffff00a9bb60c: cmp w8, w9
+ 0xfffffff00a9bb610: b.gt 0xfffffff00a9bb654
+ 0xfffffff00a9bb614: mov w9, #0x424d
+ 0xfffffff00a9bb618: movk w9, #0x6164, lsl #16
+ 0xfffffff00a9bb61c: cmp w8, w9
+ 0xfffffff00a9bb620: b.gt 0xfffffff00a9bb698
+ 0xfffffff00a9bb624: mov w9, #0x9cac
+ 0xfffffff00a9bb628: movk w9, #0x9e9c, lsl #16
+ 0xfffffff00a9bb62c: add w9, w8, w9
+ 0xfffffff00a9bb630: cmp w9, #0x2
+ 0xfffffff00a9bb634: b.lo 0xfffffff00a9bb6e4
+ 0xfffffff00a9bb638: mov w9, #0x8fac
+ 0xfffffff00a9bb63c: movk w9, #0x9e9c, lsl #16
+ 0xfffffff00a9bb640: add w9, w8, w9
+ 0xfffffff00a9bb644: cmp w9, #0x2
+ 0xfffffff00a9bb648: b.lo 0xfffffff00a9bb6e4
+ 0xfffffff00a9bb64c: cbz w8, 0xfffffff00a9bb6e4
+ 0xfffffff00a9bb650: b 0xfffffff00a9bb780
+ 0xfffffff00a9bb654: mov w9, #0x7053
+ 0xfffffff00a9bb658: movk w9, #0x616f, lsl #16
+ 0xfffffff00a9bb65c: cmp w8, w9
+ 0xfffffff00a9bb660: b.le 0xfffffff00a9bb6c0
+ 0xfffffff00a9bb664: mov w9, #0x8fac
+ 0xfffffff00a9bb668: movk w9, #0x9e90, lsl #16
+ 0xfffffff00a9bb66c: add w9, w8, w9
+ 0xfffffff00a9bb670: cmp w9, #0x2
+ 0xfffffff00a9bb674: b.lo 0xfffffff00a9bb6e4
+ 0xfffffff00a9bb678: mov w9, #0x8bac
+ 0xfffffff00a9bb67c: movk w9, #0x96bd, lsl #16
+ 0xfffffff00a9bb680: add w9, w8, w9
+ 0xfffffff00a9bb684: cmp w9, #0x2
+ 0xfffffff00a9bb688: b.lo 0xfffffff00a9bb6e4
+ 0xfffffff00a9bb68c: mov w9, #0x5641
+ 0xfffffff00a9bb690: movk w9, #0x6c63, lsl #16
+ 0xfffffff00a9bb694: b 0xfffffff00a9bb6dc
+ 0xfffffff00a9bb698: mov w9, #0x424e
+ 0xfffffff00a9bb69c: movk w9, #0x6164, lsl #16
+ 0xfffffff00a9bb6a0: cmp w8, w9
+ 0xfffffff00a9bb6a4: b.eq 0xfffffff00a9bb6e4
+ 0xfffffff00a9bb6a8: mov w9, #0x4253
+ 0xfffffff00a9bb6ac: movk w9, #0x6164, lsl #16
+ 0xfffffff00a9bb6b0: cmp w8, w9
+ 0xfffffff00a9bb6b4: b.eq 0xfffffff00a9bb6e4
+ 0xfffffff00a9bb6b8: mov w9, #0x4c4e
+ 0xfffffff00a9bb6bc: b 0xfffffff00a9bb6d8
+ 0xfffffff00a9bb6c0: mov w9, #0xcdac
+ 0xfffffff00a9bb6c4: movk w9, #0x9e90, lsl #16
+ 0xfffffff00a9bb6c8: add w9, w8, w9
+ 0xfffffff00a9bb6cc: cmp w9, #0x2
+ 0xfffffff00a9bb6d0: b.lo 0xfffffff00a9bb6e4
+ 0xfffffff00a9bb6d4: mov w9, #0x4c53
+ 0xfffffff00a9bb6d8: movk w9, #0x6164, lsl #16
+ 0xfffffff00a9bb6dc: cmp w8, w9
+ 0xfffffff00a9bb6e0: b.ne 0xfffffff00a9bb780
+ 0xfffffff00a9bb6e4: str w8, [sp, #0x54]
  ... (61 changed ops total, truncated)
```
##### `0xfffffff00aab72bc` → `0xfffffff00a9bb9a8` (89 → 150 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffff00aab7330: mov x20, x0
- 0xfffffff00aab7334: cbnz w0, 0xfffffff00aab73cc
+ 0xfffffff00a9bba20: cbnz w0, 0xfffffff00a9bbba4
  0xfffffff00aab7370: bl 0xfffffff00aab861c
+ 0xfffffff00a9bba60: str wzr, [sp, #0x20]
  0xfffffff00aab7374: add x0, sp, #0x50
- 0xfffffff00aab7378: add x1, x21, #0xc
+ 0xfffffff00a9bba68: add x1, sp, #0x20
  0xfffffff00aab737c: bl 0xfffffff00aab79c8
+ 0xfffffff00a9bba70: ldr w8, [sp, #0x20]
+ 0xfffffff00a9bba74: mov w9, #0x4c52
+ 0xfffffff00a9bba78: movk w9, #0x6164, lsl #16
+ 0xfffffff00a9bba7c: cmp w8, w9
+ 0xfffffff00a9bba80: b.gt 0xfffffff00a9bbac4
+ 0xfffffff00a9bba84: mov w9, #0x424d
+ 0xfffffff00a9bba88: movk w9, #0x6164, lsl #16
+ 0xfffffff00a9bba8c: cmp w8, w9
+ 0xfffffff00a9bba90: b.gt 0xfffffff00a9bbb08
+ 0xfffffff00a9bba94: mov w9, #0x9cac
+ 0xfffffff00a9bba98: movk w9, #0x9e9c, lsl #16
+ 0xfffffff00a9bba9c: add w9, w8, w9
+ 0xfffffff00a9bbaa0: cmp w9, #0x2
+ 0xfffffff00a9bbaa4: b.lo 0xfffffff00a9bbb54
+ 0xfffffff00a9bbaa8: mov w9, #0x8fac
+ 0xfffffff00a9bbaac: movk w9, #0x9e9c, lsl #16
+ 0xfffffff00a9bbab0: add w9, w8, w9
+ 0xfffffff00a9bbab4: cmp w9, #0x2
+ 0xfffffff00a9bbab8: b.lo 0xfffffff00a9bbb54
+ 0xfffffff00a9bbabc: cbz w8, 0xfffffff00a9bbb54
+ 0xfffffff00a9bbac0: b 0xfffffff00a9bbbf8
+ 0xfffffff00a9bbac4: mov w9, #0x7053
+ 0xfffffff00a9bbac8: movk w9, #0x616f, lsl #16
+ 0xfffffff00a9bbacc: cmp w8, w9
+ 0xfffffff00a9bbad0: b.le 0xfffffff00a9bbb30
+ 0xfffffff00a9bbad4: mov w9, #0x8fac
+ 0xfffffff00a9bbad8: movk w9, #0x9e90, lsl #16
+ 0xfffffff00a9bbadc: add w9, w8, w9
+ 0xfffffff00a9bbae0: cmp w9, #0x2
+ 0xfffffff00a9bbae4: b.lo 0xfffffff00a9bbb54
+ 0xfffffff00a9bbae8: mov w9, #0x8bac
+ 0xfffffff00a9bbaec: movk w9, #0x96bd, lsl #16
+ 0xfffffff00a9bbaf0: add w9, w8, w9
+ 0xfffffff00a9bbaf4: cmp w9, #0x2
+ 0xfffffff00a9bbaf8: b.lo 0xfffffff00a9bbb54
+ 0xfffffff00a9bbafc: mov w9, #0x5641
+ 0xfffffff00a9bbb00: movk w9, #0x6c63, lsl #16
+ 0xfffffff00a9bbb04: b 0xfffffff00a9bbb4c
+ 0xfffffff00a9bbb08: mov w9, #0x424e
+ 0xfffffff00a9bbb0c: movk w9, #0x6164, lsl #16
+ 0xfffffff00a9bbb10: cmp w8, w9
+ 0xfffffff00a9bbb14: b.eq 0xfffffff00a9bbb54
+ 0xfffffff00a9bbb18: mov w9, #0x4253
+ 0xfffffff00a9bbb1c: movk w9, #0x6164, lsl #16
+ 0xfffffff00a9bbb20: cmp w8, w9
+ 0xfffffff00a9bbb24: b.eq 0xfffffff00a9bbb54
+ 0xfffffff00a9bbb28: mov w9, #0x4c4e
+ 0xfffffff00a9bbb2c: b 0xfffffff00a9bbb48
+ 0xfffffff00a9bbb30: mov w9, #0xcdac
+ 0xfffffff00a9bbb34: movk w9, #0x9e90, lsl #16
+ 0xfffffff00a9bbb38: add w9, w8, w9
+ 0xfffffff00a9bbb3c: cmp w9, #0x2
+ 0xfffffff00a9bbb40: b.lo 0xfffffff00a9bbb54
+ 0xfffffff00a9bbb44: mov w9, #0x4c53
+ 0xfffffff00a9bbb48: movk w9, #0x6164, lsl #16
+ 0xfffffff00a9bbb4c: cmp w8, w9
+ 0xfffffff00a9bbb50: b.ne 0xfffffff00a9bbbf8
+ 0xfffffff00a9bbb54: str w8, [sp, #0x44]
  ... (61 changed ops total, truncated)
```
##### `0xfffffff00aab6ccc` → `0xfffffff00a9bb30c` (145 → 136 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffff00aab6d38: mov x20, x0
- 0xfffffff00aab6d3c: cbnz w0, 0xfffffff00aab6e9c
+ 0xfffffff00a9bb37c: cbnz w0, 0xfffffff00a9bb4b8
  0xfffffff00aab6d7c: cmp w1, w8
- 0xfffffff00aab6d80: b.gt 0xfffffff00aab6dc0
- 0xfffffff00aab6d84: mov w8, #0x7053
- 0xfffffff00aab6d88: movk w8, #0x6163, lsl #16
- 0xfffffff00aab6d8c: cmp w1, w8
- 0xfffffff00aab6d90: b.le 0xfffffff00aab6e04
- 0xfffffff00aab6d94: mov w8, #0x4252
+ 0xfffffff00a9bb3c0: b.gt 0xfffffff00a9bb404
+ 0xfffffff00a9bb3c4: mov w8, #0x424d
  0xfffffff00aab6d9c: cmp w1, w8
- 0xfffffff00aab6da0: b.gt 0xfffffff00aab6e58
+ 0xfffffff00a9bb3d0: b.gt 0xfffffff00a9bb448
+ 0xfffffff00a9bb3d4: mov w8, #0x9cac
+ 0xfffffff00a9bb3d8: movk w8, #0x9e9c, lsl #16
+ 0xfffffff00a9bb3dc: add w8, w1, w8
+ 0xfffffff00a9bb3e0: cmp w8, #0x2
+ 0xfffffff00a9bb3e4: b.lo 0xfffffff00a9bb494
  0xfffffff00aab6db0: cmp w8, #0x2
- 0xfffffff00aab6db4: b.lo 0xfffffff00aab6e78
- 0xfffffff00aab6db8: mov w8, #0x424e
- 0xfffffff00aab6dbc: b 0xfffffff00aab6e6c
+ 0xfffffff00a9bb3f8: b.lo 0xfffffff00a9bb494
+ 0xfffffff00a9bb3fc: cbz w1, 0xfffffff00a9bb494
+ 0xfffffff00a9bb400: b 0xfffffff00a9bb50c
  0xfffffff00aab6dc8: cmp w1, w8
- 0xfffffff00aab6dcc: b.le 0xfffffff00aab6e28
+ 0xfffffff00a9bb410: b.le 0xfffffff00a9bb470
  0xfffffff00aab6ddc: cmp w8, #0x2
- 0xfffffff00aab6de0: b.lo 0xfffffff00aab6e78
+ 0xfffffff00a9bb424: b.lo 0xfffffff00a9bb494
  0xfffffff00aab6df0: cmp w8, #0x2
- 0xfffffff00aab6df4: b.lo 0xfffffff00aab6e78
+ 0xfffffff00a9bb438: b.lo 0xfffffff00a9bb494
  0xfffffff00aab6dfc: movk w8, #0x6c63, lsl #16
- 0xfffffff00aab6e00: b 0xfffffff00aab6e70
- 0xfffffff00aab6e04: mov w8, #0x9cac
- 0xfffffff00aab6e08: movk w8, #0x9e9c, lsl #16
- 0xfffffff00aab6e0c: add w8, w1, w8
- 0xfffffff00aab6e10: cmp w8, #0x2
- 0xfffffff00aab6e14: b.lo 0xfffffff00aab6e78
- 0xfffffff00aab6e18: cbz w1, 0xfffffff00aab6e78
- 0xfffffff00aab6e1c: mov w8, #0x5565
- 0xfffffff00aab6e20: movk w8, #0x6163, lsl #16
- 0xfffffff00aab6e24: b 0xfffffff00aab6e70
+ 0xfffffff00a9bb444: b 0xfffffff00a9bb48c
+ 0xfffffff00a9bb448: mov w8, #0x424e
+ 0xfffffff00a9bb44c: movk w8, #0x6164, lsl #16
+ 0xfffffff00a9bb450: cmp w1, w8
+ 0xfffffff00a9bb454: b.eq 0xfffffff00a9bb494
+ 0xfffffff00a9bb458: mov w8, #0x4253
+ 0xfffffff00a9bb45c: movk w8, #0x6164, lsl #16
+ 0xfffffff00a9bb460: cmp w1, w8
+ 0xfffffff00a9bb464: b.eq 0xfffffff00a9bb494
+ 0xfffffff00a9bb468: mov w8, #0x4c4e
+ 0xfffffff00a9bb46c: b 0xfffffff00a9bb488
  ... (30 changed ops total, truncated)
```
##### `0xfffffff00aab7084` → `0xfffffff00a9bb794` (142 → 133 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffff00aab70f0: mov x20, x0
- 0xfffffff00aab70f4: cbnz w0, 0xfffffff00aab7248
+ 0xfffffff00a9bb804: cbnz w0, 0xfffffff00a9bb934
  0xfffffff00aab7128: cmp w1, w8
- 0xfffffff00aab712c: b.gt 0xfffffff00aab716c
- 0xfffffff00aab7130: mov w8, #0x7053
- 0xfffffff00aab7134: movk w8, #0x6163, lsl #16
- 0xfffffff00aab7138: cmp w1, w8
- 0xfffffff00aab713c: b.le 0xfffffff00aab71b0
- 0xfffffff00aab7140: mov w8, #0x4252
+ 0xfffffff00a9bb83c: b.gt 0xfffffff00a9bb880
+ 0xfffffff00a9bb840: mov w8, #0x424d
  0xfffffff00aab7148: cmp w1, w8
- 0xfffffff00aab714c: b.gt 0xfffffff00aab7204
+ 0xfffffff00a9bb84c: b.gt 0xfffffff00a9bb8c4
+ 0xfffffff00a9bb850: mov w8, #0x9cac
+ 0xfffffff00a9bb854: movk w8, #0x9e9c, lsl #16
+ 0xfffffff00a9bb858: add w8, w1, w8
+ 0xfffffff00a9bb85c: cmp w8, #0x2
+ 0xfffffff00a9bb860: b.lo 0xfffffff00a9bb910
  0xfffffff00aab715c: cmp w8, #0x2
- 0xfffffff00aab7160: b.lo 0xfffffff00aab7224
- 0xfffffff00aab7164: mov w8, #0x424e
- 0xfffffff00aab7168: b 0xfffffff00aab7218
+ 0xfffffff00a9bb874: b.lo 0xfffffff00a9bb910
+ 0xfffffff00a9bb878: cbz w1, 0xfffffff00a9bb910
+ 0xfffffff00a9bb87c: b 0xfffffff00a9bb988
  0xfffffff00aab7174: cmp w1, w8
- 0xfffffff00aab7178: b.le 0xfffffff00aab71d4
+ 0xfffffff00a9bb88c: b.le 0xfffffff00a9bb8ec
  0xfffffff00aab7188: cmp w8, #0x2
- 0xfffffff00aab718c: b.lo 0xfffffff00aab7224
+ 0xfffffff00a9bb8a0: b.lo 0xfffffff00a9bb910
  0xfffffff00aab719c: cmp w8, #0x2
- 0xfffffff00aab71a0: b.lo 0xfffffff00aab7224
+ 0xfffffff00a9bb8b4: b.lo 0xfffffff00a9bb910
  0xfffffff00aab71a8: movk w8, #0x6c63, lsl #16
- 0xfffffff00aab71ac: b 0xfffffff00aab721c
- 0xfffffff00aab71b0: mov w8, #0x9cac
- 0xfffffff00aab71b4: movk w8, #0x9e9c, lsl #16
- 0xfffffff00aab71b8: add w8, w1, w8
- 0xfffffff00aab71bc: cmp w8, #0x2
- 0xfffffff00aab71c0: b.lo 0xfffffff00aab7224
- 0xfffffff00aab71c4: cbz w1, 0xfffffff00aab7224
- 0xfffffff00aab71c8: mov w8, #0x5565
- 0xfffffff00aab71cc: movk w8, #0x6163, lsl #16
- 0xfffffff00aab71d0: b 0xfffffff00aab721c
+ 0xfffffff00a9bb8c0: b 0xfffffff00a9bb908
+ 0xfffffff00a9bb8c4: mov w8, #0x424e
+ 0xfffffff00a9bb8c8: movk w8, #0x6164, lsl #16
+ 0xfffffff00a9bb8cc: cmp w1, w8
+ 0xfffffff00a9bb8d0: b.eq 0xfffffff00a9bb910
+ 0xfffffff00a9bb8d4: mov w8, #0x4253
+ 0xfffffff00a9bb8d8: movk w8, #0x6164, lsl #16
+ 0xfffffff00a9bb8dc: cmp w1, w8
+ 0xfffffff00a9bb8e0: b.eq 0xfffffff00a9bb910
+ 0xfffffff00a9bb8e4: mov w8, #0x4c4e
+ 0xfffffff00a9bb8e8: b 0xfffffff00a9bb904
  ... (30 changed ops total, truncated)
```
##### `0xfffffff00aab482c` → `0xfffffff00a9b8ed4` (407 → 401 instrs)
```diff
  0xfffffff00aab4878: cmp x8, x9
- 0xfffffff00aab487c: b.eq 0xfffffff00aab4a00
+ 0xfffffff00a9b8f24: b.eq 0xfffffff00a9b90b0
  0xfffffff00aab4890: cmp x8, x9
- 0xfffffff00aab4894: b.eq 0xfffffff00aab494c
+ 0xfffffff00a9b8f3c: b.eq 0xfffffff00a9b8ffc
  0xfffffff00aab48a8: cmp x8, x9
- 0xfffffff00aab48ac: b.ne 0xfffffff00aab4e5c
+ 0xfffffff00a9b8f54: b.ne 0xfffffff00a9b94ec
  0xfffffff00aab48dc: ldur w21, [x29, #-0x60]
- 0xfffffff00aab48e0: mov w8, #0x7472
+ 0xfffffff00a9b8f88: mov w8, #0x6168
  0xfffffff00aab48e8: cmp w21, w8
- 0xfffffff00aab48ec: b.gt 0xfffffff00aab4ab4
- 0xfffffff00aab48f0: mov w8, #0x6b43
- 0xfffffff00aab48f4: movk w8, #0x666c, lsl #16
+ 0xfffffff00a9b8f94: b.le 0xfffffff00a9b9164
+ 0xfffffff00a9b8f98: mov w8, #0x736f
+ 0xfffffff00a9b8f9c: movk w8, #0x7364, lsl #16
  0xfffffff00aab48f8: cmp w21, w8
- 0xfffffff00aab48fc: b.gt 0xfffffff00aab4b10
- 0xfffffff00aab4900: mov w8, #0x7077
- 0xfffffff00aab4904: movk w8, #0x6164, lsl #16
+ 0xfffffff00a9b8fa4: b.le 0xfffffff00a9b9210
+ 0xfffffff00a9b8fa8: mov w8, #0x6460
+ 0xfffffff00a9b8fac: movk w8, #0x736e, lsl #16
  0xfffffff00aab4908: cmp w21, w8
- 0xfffffff00aab490c: b.le 0xfffffff00aab4ba8
- 0xfffffff00aab4910: mov w8, #0x7467
- 0xfffffff00aab4914: movk w8, #0x6578, lsl #16
+ 0xfffffff00a9b8fb4: b.le 0xfffffff00a9b92d0
+ 0xfffffff00a9b8fb8: mov w8, #0x7663
+ 0xfffffff00a9b8fbc: movk w8, #0x7370, lsl #16
  0xfffffff00aab4918: cmp w21, w8
- 0xfffffff00aab491c: b.gt 0xfffffff00aab4c94
- 0xfffffff00aab4920: mov w8, #0x7078
- 0xfffffff00aab4924: movk w8, #0x6164, lsl #16
- 0xfffffff00aab4928: cmp w21, w8
- 0xfffffff00aab492c: b.eq 0xfffffff00aab4d80
- 0xfffffff00aab4930: mov w8, #0x744f
- 0xfffffff00aab4934: movk w8, #0x616c, lsl #16
- 0xfffffff00aab4938: cmp w21, w8
- 0xfffffff00aab493c: b.eq 0xfffffff00aab4d80
- 0xfffffff00aab4940: mov w8, #0x6820
- 0xfffffff00aab4944: movk w8, #0x6170, lsl #16
- 0xfffffff00aab4948: b 0xfffffff00aab4d78
+ 0xfffffff00a9b8fc4: b.gt 0xfffffff00a9b93f0
+ 0xfffffff00a9b8fc8: mov w8, #0x94bc
+ 0xfffffff00a9b8fcc: movk w8, #0x8c8f, lsl #16
+ 0xfffffff00a9b8fd0: add w8, w21, w8
+ 0xfffffff00a9b8fd4: cmp w8, #0xe
+ 0xfffffff00a9b8fd8: b.hi 0xfffffff00a9b8ff0
+ 0xfffffff00a9b8fdc: mov w9, #0x1
+ 0xfffffff00a9b8fe0: lsl w8, w9, w8
+ 0xfffffff00a9b8fe4: mov w9, #0x4801
+ 0xfffffff00a9b8fe8: tst w8, w9
+ 0xfffffff00a9b8fec: b.ne 0xfffffff00a9b9410
+ 0xfffffff00a9b8ff0: mov w8, #0x6461
+ 0xfffffff00a9b8ff4: movk w8, #0x736e, lsl #16
+ 0xfffffff00a9b8ff8: b 0xfffffff00a9b9408
  ... (27 changed ops total, truncated)
```
##### `0xfffffff00aab5c04` → `0xfffffff00a9ba294` (151 → 144 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffff00aab5c70: mov x20, x0
- 0xfffffff00aab5c74: cbnz w0, 0xfffffff00aab5dfc
+ 0xfffffff00a9ba304: cbnz w0, 0xfffffff00a9ba470
  0xfffffff00aab5ccc: cmp w1, w8
- 0xfffffff00aab5cd0: b.ne 0xfffffff00aab5e30
+ 0xfffffff00a9ba360: b.ne 0xfffffff00a9ba4ac
  0xfffffff00aab5d80: cmp w1, w8
- 0xfffffff00aab5d84: b.ne 0xfffffff00aab5e40
+ 0xfffffff00a9ba414: b.ne 0xfffffff00a9ba4b4
  0xfffffff00aab5d90: ldr w1, [x19, #0x8]
- 0xfffffff00aab5d94: mov w8, #0x5041
- 0xfffffff00aab5d98: movk w8, #0x6961, lsl #16
- 0xfffffff00aab5d9c: cmp w1, w8
- 0xfffffff00aab5da0: b.gt 0xfffffff00aab5dc0
  0xfffffff00aab5dac: cmp w1, w8
- 0xfffffff00aab5db0: b.eq 0xfffffff00aab5de0
- 0xfffffff00aab5db4: mov w8, #0x4d41
- 0xfffffff00aab5db8: movk w8, #0x6961, lsl #16
- 0xfffffff00aab5dbc: b 0xfffffff00aab5dd8
+ 0xfffffff00a9ba430: b.eq 0xfffffff00a9ba454
  0xfffffff00aab5dd8: cmp w1, w8
- 0xfffffff00aab5ddc: b.ne 0xfffffff00aab5e38
+ 0xfffffff00a9ba450: b.ne 0xfffffff00a9ba4a4
  0xfffffff00aab5e2c: bl 0xfffffff00aab846c
- 0xfffffff00aab5e30: mov w8, #0xa87
+ 0xfffffff00a9ba4a4: mov w8, #0xb76
  0xfffffff00aab5e34: b 0xfffffff00aab5e44
- 0xfffffff00aab5e38: mov w8, #0xb9a
+ 0xfffffff00a9ba4ac: mov w8, #0xa66
  0xfffffff00aab5e3c: b 0xfffffff00aab5e44
- 0xfffffff00aab5e40: mov w8, #0xb04
+ 0xfffffff00a9ba4b4: mov w8, #0xae3
```
##### `0xfffffff00aab5e60` → `0xfffffff00a9ba4d4` (170 → 163 instrs)
```diff
  0xfffffff00aab5ed4: mov x20, x0
- 0xfffffff00aab5ed8: cbnz w0, 0xfffffff00aab60bc
+ 0xfffffff00a9ba54c: cbnz w0, 0xfffffff00a9ba714
  0xfffffff00aab5f50: cmp w8, w9
- 0xfffffff00aab5f54: b.ne 0xfffffff00aab60f0
+ 0xfffffff00a9ba5c8: b.ne 0xfffffff00a9ba750
  0xfffffff00aab6010: cmp w8, w9
- 0xfffffff00aab6014: b.ne 0xfffffff00aab6100
+ 0xfffffff00a9ba688: b.ne 0xfffffff00a9ba758
  0xfffffff00aab602c: ldr w8, [sp]
- 0xfffffff00aab6030: mov w9, #0x5041
- 0xfffffff00aab6034: movk w9, #0x6961, lsl #16
- 0xfffffff00aab6038: cmp w8, w9
- 0xfffffff00aab603c: b.gt 0xfffffff00aab605c
  0xfffffff00aab6048: cmp w8, w9
- 0xfffffff00aab604c: b.eq 0xfffffff00aab607c
- 0xfffffff00aab6050: mov w9, #0x4d41
- 0xfffffff00aab6054: movk w9, #0x6961, lsl #16
- 0xfffffff00aab6058: b 0xfffffff00aab6074
+ 0xfffffff00a9ba6b0: b.eq 0xfffffff00a9ba6d4
  0xfffffff00aab6074: cmp w8, w9
- 0xfffffff00aab6078: b.ne 0xfffffff00aab60f8
+ 0xfffffff00a9ba6d0: b.ne 0xfffffff00a9ba748
```
##### `0xfffffff00aab465c` → `0xfffffff00a9b8d04` (22 → 22 instrs)
```diff
  0xfffffff00aab4674: mov x19, x0
- 0xfffffff00aab4678: mov x1, #0xd12d
- 0xfffffff00aab467c: movk x1, #0x5e1c, lsl #16
- 0xfffffff00aab4680: movk x1, #0x9c2b, lsl #32
- 0xfffffff00aab4684: movk x1, #0xfcc, lsl #48
+ 0xfffffff00a9b8d20: mov x1, #0x20f2
+ 0xfffffff00a9b8d24: movk x1, #0x352e, lsl #16
+ 0xfffffff00a9b8d28: movk x1, #0x2a5e, lsl #32
+ 0xfffffff00a9b8d2c: movk x1, #0xad89, lsl #48
```
##### `0xfffffff00aab46b4` → `0xfffffff00a9b8d5c` (29 → 29 instrs)
```diff
  0xfffffff00aab46d8: mov x20, x0
- 0xfffffff00aab46dc: mov x1, #0xd12d
- 0xfffffff00aab46e0: movk x1, #0x5e1c, lsl #16
- 0xfffffff00aab46e4: movk x1, #0x9c2b, lsl #32
- 0xfffffff00aab46e8: movk x1, #0xfcc, lsl #48
+ 0xfffffff00a9b8d84: mov x1, #0x20f2
+ 0xfffffff00a9b8d88: movk x1, #0x352e, lsl #16
+ 0xfffffff00a9b8d8c: movk x1, #0x2a5e, lsl #32
+ 0xfffffff00a9b8d90: movk x1, #0xad89, lsl #48
```
##### `0xfffffff00aab4770` → `0xfffffff00a9b8e18` (47 → 47 instrs)
```diff
  0xfffffff00aab4794: mov x21, x0
- 0xfffffff00aab4798: mov x1, #0xd12d
- 0xfffffff00aab479c: movk x1, #0x5e1c, lsl #16
- 0xfffffff00aab47a0: movk x1, #0x9c2b, lsl #32
- 0xfffffff00aab47a4: movk x1, #0xfcc, lsl #48
+ 0xfffffff00a9b8e40: mov x1, #0x20f2
+ 0xfffffff00a9b8e44: movk x1, #0x352e, lsl #16
+ 0xfffffff00a9b8e48: movk x1, #0x2a5e, lsl #32
+ 0xfffffff00a9b8e4c: movk x1, #0xad89, lsl #48
```
##### `0xfffffff00aab566c` → `0xfffffff00a9b9cfc` (139 → 139 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffff00aab5834: bl 0xfffffff00aab846c
- 0xfffffff00aab5838: mov w9, #0x919
+ 0xfffffff00a9b9ec8: mov w9, #0x8f8
  0xfffffff00aab584c: b 0xfffffff00aab588c
- 0xfffffff00aab5850: mov w9, #0x961
+ 0xfffffff00a9b9ee0: mov w9, #0x940
  0xfffffff00aab586c: bl 0xfffffff00aab84ac
- 0xfffffff00aab5870: mov w8, #0x8bc
+ 0xfffffff00a9b9f00: mov w8, #0x89b
  0xfffffff00aab5874: b 0xfffffff00aab587c
- 0xfffffff00aab5878: mov w8, #0x831
+ 0xfffffff00a9b9f08: mov w8, #0x810
```
##### `0xfffffff00aab7690` → `0xfffffff00a9bbe70` (105 → 105 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffff00aab77d0: b 0xfffffff00aab868c
- 0xfffffff00aab77d4: mov w9, #0x919
+ 0xfffffff00a9bbfb4: mov w9, #0x8f8
  0xfffffff00aab77e8: b 0xfffffff00aab7828
- 0xfffffff00aab77ec: mov w9, #0x961
+ 0xfffffff00a9bbfcc: mov w9, #0x940
  0xfffffff00aab7808: bl 0xfffffff00aab84ac
- 0xfffffff00aab780c: mov w8, #0x8bc
+ 0xfffffff00a9bbfec: mov w8, #0x89b
  0xfffffff00aab7810: b 0xfffffff00aab7818
- 0xfffffff00aab7814: mov w8, #0x831
+ 0xfffffff00a9bbff4: mov w8, #0x810
```
##### `0xfffffff00aab32ac` → `0xfffffff00a9b796c` (7 → 7 instrs — refs: '/Library/Caches/com.apple.xbs/3C673598-3FEA-4BC4-8B07-1A4970', '/Library/Caches/com.apple.xbs/86B9E49E-EFB2-46FD-94DF-72AE05')
```diff
  0xfffffff00aab32b0: adrp x8, 0xfffffff007d97000
- 0xfffffff00aab32b4: add x8, x8, #0xfaa
+ 0xfffffff00a9b7974: add x8, x8, #0x34a
```
##### `0xfffffff00aab3f98` → `0xfffffff00a9b8640` (13 → 13 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffff00aab3fa8: mov w8, w1
- 0xfffffff00aab3fac: mov w9, #0x33f
+ 0xfffffff00a9b8654: mov w9, #0x336
```
##### `0xfffffff00aab5898` → `0xfffffff00a9b9f28` (152 → 152 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffff00aab5ac4: bl 0xfffffff00aab820c
- 0xfffffff00aab5ac8: mov w9, #0x979
+ 0xfffffff00a9ba158: mov w9, #0x958
```
##### `0xfffffff00aab6468` → `0xfffffff00a9baac0` (93 → 93 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffff00aab65b8: bl 0xfffffff00aab846c
- 0xfffffff00aab65bc: mov w8, #0xe53
+ 0xfffffff00a9bac14: mov w8, #0xe27
```
##### `0xfffffff00aab7834` → `0xfffffff00a9bc014` (101 → 101 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffff00aab7994: bl 0xfffffff00aab820c
- 0xfffffff00aab7998: mov w9, #0x979
+ 0xfffffff00a9bc178: mov w9, #0x958
```
##### `0xfffffff00aab7f5c` → `0xfffffff00a9bc5f8` (12 → 12 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid result returned from setupUseCase" @%s')
```diff
  0xfffffff00aab7f74: add x8, x8, #0x1a5
- 0xfffffff00aab7f78: mov w9, #0x6b6
+ 0xfffffff00a9bc614: mov w9, #0x695
```
##### `0xfffffff00aab7f8c` → `0xfffffff00a9bc628` (12 → 12 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid result returned from suspend" @%s:%d')
```diff
  0xfffffff00aab7fa4: add x8, x8, #0x1a5
- 0xfffffff00aab7fa8: mov w9, #0x5e8
+ 0xfffffff00a9bc644: mov w9, #0x5c7
```
##### `0xfffffff00aab7fbc` → `0xfffffff00a9bc658` (12 → 12 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid result returned from resume" @%s:%d')
```diff
  0xfffffff00aab7fd4: add x8, x8, #0x1a5
- 0xfffffff00aab7fd8: mov w9, #0x52e
+ 0xfffffff00a9bc674: mov w9, #0x50d
```
##### `0xfffffff00aab7fec` → `0xfffffff00a9bc688` (7 → 7 instrs)
```diff
  0xfffffff00aab7ffc: add x29, sp, #0x20
- 0xfffffff00aab8000: mov w8, #0x7e9
+ 0xfffffff00a9bc69c: mov w8, #0x7c8
```
##### `0xfffffff00aab8008` → `0xfffffff00a9bc6a4` (7 → 7 instrs)
```diff
  0xfffffff00aab8018: add x29, sp, #0x20
- 0xfffffff00aab801c: mov w8, #0x7e8
+ 0xfffffff00a9bc6b8: mov w8, #0x7c7
```
##### `0xfffffff00aab8024` → `0xfffffff00a9bc6c0` (13 → 13 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_ASSERT: " "(server->resume != ((void*)0)) && \\"implement')
```diff
  0xfffffff00aab8034: add x29, sp, #0x20
- 0xfffffff00aab8038: mov w8, #0x7e4
+ 0xfffffff00a9bc6d4: mov w8, #0x7c3
```
##### `0xfffffff00aab8058` → `0xfffffff00a9bc6f4` (7 → 7 instrs)
```diff
  0xfffffff00aab8068: add x29, sp, #0x20
- 0xfffffff00aab806c: mov w8, #0x7da
+ 0xfffffff00a9bc708: mov w8, #0x7b9
```
##### `0xfffffff00aab8074` → `0xfffffff00a9bc710` (7 → 7 instrs)
```diff
  0xfffffff00aab8084: add x29, sp, #0x20
- 0xfffffff00aab8088: mov w8, #0x7d9
+ 0xfffffff00a9bc724: mov w8, #0x7b8
```
##### `0xfffffff00aab8090` → `0xfffffff00a9bc72c` (13 → 13 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_ASSERT: " "(server->suspend != ((void*)0)) && \\"implemen')
```diff
  0xfffffff00aab80a0: add x29, sp, #0x20
- 0xfffffff00aab80a4: mov w8, #0x7d5
+ 0xfffffff00a9bc740: mov w8, #0x7b4
```
##### `0xfffffff00aab80c4` → `0xfffffff00a9bc760` (7 → 7 instrs)
```diff
  0xfffffff00aab80d4: add x29, sp, #0x20
- 0xfffffff00aab80d8: mov w8, #0x7cb
+ 0xfffffff00a9bc774: mov w8, #0x7aa
```
##### `0xfffffff00aab80e0` → `0xfffffff00a9bc77c` (7 → 7 instrs)
```diff
  0xfffffff00aab80f0: add x29, sp, #0x20
- 0xfffffff00aab80f4: mov w8, #0x7ca
+ 0xfffffff00a9bc790: mov w8, #0x7a9
```
##### `0xfffffff00aab80fc` → `0xfffffff00a9bc798` (13 → 13 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_ASSERT: " "(server->setupusecase != ((void*)0)) && \\"imp')
```diff
  0xfffffff00aab810c: add x29, sp, #0x20
- 0xfffffff00aab8110: mov w8, #0x7c6
+ 0xfffffff00a9bc7ac: mov w8, #0x7a5
```
##### `0xfffffff00aab8130` → `0xfffffff00a9bc7cc` (8 → 8 instrs)
```diff
  0xfffffff00aab8144: ldr w8, [x0]
- 0xfffffff00aab8148: mov w9, #0x3fc
+ 0xfffffff00a9bc7e4: mov w9, #0x3e7
```
##### `0xfffffff00aab8150` → `0xfffffff00a9bc7ec` (14 → 14 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "unrecognized selector: %llu" @%s:%d')
```diff
  0xfffffff00aab8164: ldr x8, [x0]
- 0xfffffff00aab8168: mov w9, #0x7ed
+ 0xfffffff00a9bc804: mov w9, #0x7cc
```
##### `0xfffffff00aab8188` → `0xfffffff00a9bc824` (11 → 11 instrs — refs: 'SharedDARTMapperService_C.c', 'setupUseCase')
```diff
  0xfffffff00aab8198: add x29, sp, #0x20
- 0xfffffff00aab819c: mov w8, #0x683
+ 0xfffffff00a9bc838: mov w8, #0x662
```
##### `0xfffffff00aab81b4` → `0xfffffff00a9bc850` (11 → 11 instrs — refs: 'SharedDARTMapperService_C.c', 'suspend')
```diff
  0xfffffff00aab81c4: add x29, sp, #0x20
- 0xfffffff00aab81c8: mov w8, #0x5bd
+ 0xfffffff00a9bc864: mov w8, #0x59c
```
##### `0xfffffff00aab81e0` → `0xfffffff00a9bc87c` (11 → 11 instrs — refs: 'SharedDARTMapperService_C.c', 'resume')
```diff
  0xfffffff00aab81f0: add x29, sp, #0x20
- 0xfffffff00aab81f4: mov w8, #0x503
+ 0xfffffff00a9bc890: mov w8, #0x4e2
```
##### `0xfffffff00aab820c` → `0xfffffff00a9bc8a8` (8 → 8 instrs)
```diff
  0xfffffff00aab8220: ldr w8, [x0]
- 0xfffffff00aab8224: mov w9, #0x93a
+ 0xfffffff00a9bc8c0: mov w9, #0x919
```
##### `0xfffffff00aab822c` → `0xfffffff00a9bc8c8` (8 → 8 instrs)
```diff
  0xfffffff00aab8240: ldrb w8, [x0]
- 0xfffffff00aab8244: mov w9, #0x8ed
+ 0xfffffff00a9bc8e0: mov w9, #0x8cc
```
##### `0xfffffff00aab824c` → `0xfffffff00a9bc8e8` (8 → 8 instrs)
```diff
  0xfffffff00aab8260: ldr w8, [x0]
- 0xfffffff00aab8264: mov w9, #0x88a
+ 0xfffffff00a9bc900: mov w9, #0x869
```
##### `0xfffffff00aab826c` → `0xfffffff00a9bc908` (8 → 8 instrs)
```diff
  0xfffffff00aab8280: ldr w8, [x0]
- 0xfffffff00aab8284: mov w9, #0xbd3
+ 0xfffffff00a9bc920: mov w9, #0xba7
```
</details>

#### Removed Functions (1)

| Old VA | Instrs | Referenced Strings |
| :--- | ---: | :--- |
| `0xfffffff00aab79c8` | `81` | — |

## `com.apple.driver.IODARTFamily` — ✅ UNCHANGED

- **Fileset VM**: `0xfffffff0079b6d10` → `0xfffffff00798f200`
- **Semantic Strings**: `227` → `227` (+0 / -0)

_Identical across strings, sections, and slide-normalized functions._
