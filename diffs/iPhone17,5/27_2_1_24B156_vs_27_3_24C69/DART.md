# DART High-Level Diff: 27.2.1 (24B156) → 27.3 (24C69)

## Kext Overview

| Kext | Status | Functions (Old → New) | Changed / Added / Removed | Strings (+/-) |
| :--- | :--- | :---: | :---: | :---: |
| `com.apple.driver.AppleT8110DART` | `changed` | `172 → 172` | `1 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.AudioSharedDARTMapperProxy` | `changed` | `158 → 157` | `46 / +0 / -1` | `+0 / -0` |
| `com.apple.driver.IODARTFamily` | `unchanged` | `398 → 398` | `0 / +0 / -0` | `+0 / -0` |

## `com.apple.driver.AppleT8110DART` — 🔄 CHANGED

- **Fileset VM**: `0xfffffff00779f7a0` → `0xfffffff0077acfc0`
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
| `0xfffffff0097c2974` | `0xfffffff0097fd3b4` | `416 → 416` | `1` | `SMMU`, `DART`, ` after shutdown`, `_fatalException`, +28 more |

<details>
<summary><i>View normalized instruction diffs (top 1 of 1)</i></summary>

##### `0xfffffff0097c2974` → `0xfffffff0097fd3b4` (416 → 416 instrs — refs: 'SMMU', 'DART', ' after shutdown')
```diff
  0xfffffff0097c2ccc: ldrsw x16, [x17, x16, lsl #2]
- 0xfffffff0097c2cd0: adr x17, 0xfffffff0097c2cd0
+ 0xfffffff0097fd710: adr x17, 0xfffffff0097fd710
```
</details>

## `com.apple.driver.AudioSharedDARTMapperProxy` — 🔄 CHANGED

- **Fileset VM**: `0xfffffff007d59940` → `0xfffffff007d6b860`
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
| `0xfffffff00a974a18` | `0xfffffff00a9b5670` | `285 → 279` | `107` | — |
| `0xfffffff00a971e0c` | `0xfffffff00a9b2acc` | `211 → 205` | `106` | — |
| `0xfffffff00a9750d0` | `0xfffffff00a9b5cec` | `90 → 151` | `61` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffff00a97547c` | `0xfffffff00a9b6168` | `89 → 150` | `61` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffff00a974e8c` | `0xfffffff00a9b5acc` | `145 → 136` | `30` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffff00a975244` | `0xfffffff00a9b5f54` | `142 → 133` | `30` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffff00a9729ec` | `0xfffffff00a9b3694` | `407 → 401` | `27` | — |
| `0xfffffff00a973dc4` | `0xfffffff00a9b4a54` | `151 → 144` | `15` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffff00a974020` | `0xfffffff00a9b4c94` | `170 → 163` | `12` | — |
| `0xfffffff00a97281c` | `0xfffffff00a9b34c4` | `22 → 22` | `4` | — |
| `0xfffffff00a972874` | `0xfffffff00a9b351c` | `29 → 29` | `4` | — |
| `0xfffffff00a972930` | `0xfffffff00a9b35d8` | `47 → 47` | `4` | — |
| `0xfffffff00a97382c` | `0xfffffff00a9b44bc` | `139 → 139` | `4` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffff00a975850` | `0xfffffff00a9b6630` | `105 → 105` | `4` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffff00a97146c` | `0xfffffff00a9b212c` | `7 → 7` | `1` | `/Library/Caches/com.apple.xbs/FC30A6DA-7908-478A-BB11-968B807056…`, `/Library/Caches/com.apple.xbs/E09B40F7-0D75-4ECD-B640-2994ACE89F…` |
| `0xfffffff00a972158` | `0xfffffff00a9b2e00` | `13 → 13` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffff00a973a58` | `0xfffffff00a9b46e8` | `152 → 152` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffff00a974628` | `0xfffffff00a9b5280` | `93 → 93` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffff00a9759f4` | `0xfffffff00a9b67d4` | `101 → 101` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffff00a97611c` | `0xfffffff00a9b6db8` | `12 → 12` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid result returned from setupUseCase" @%s:%d` |
| `0xfffffff00a97614c` | `0xfffffff00a9b6de8` | `12 → 12` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid result returned from suspend" @%s:%d` |
| `0xfffffff00a97617c` | `0xfffffff00a9b6e18` | `12 → 12` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid result returned from resume" @%s:%d` |
| `0xfffffff00a9761ac` | `0xfffffff00a9b6e48` | `7 → 7` | `1` | — |
| `0xfffffff00a9761c8` | `0xfffffff00a9b6e64` | `7 → 7` | `1` | — |
| `0xfffffff00a9761e4` | `0xfffffff00a9b6e80` | `13 → 13` | `1` | `SharedDARTMapperService_C.c`, `"TB_ASSERT: " "(server->resume != ((void*)0)) && \"implementatio…` |
| `0xfffffff00a976218` | `0xfffffff00a9b6eb4` | `7 → 7` | `1` | — |
| `0xfffffff00a976234` | `0xfffffff00a9b6ed0` | `7 → 7` | `1` | — |
| `0xfffffff00a976250` | `0xfffffff00a9b6eec` | `13 → 13` | `1` | `SharedDARTMapperService_C.c`, `"TB_ASSERT: " "(server->suspend != ((void*)0)) && \"implementati…` |
| `0xfffffff00a976284` | `0xfffffff00a9b6f20` | `7 → 7` | `1` | — |
| `0xfffffff00a9762a0` | `0xfffffff00a9b6f3c` | `7 → 7` | `1` | — |
| `0xfffffff00a9762bc` | `0xfffffff00a9b6f58` | `13 → 13` | `1` | `SharedDARTMapperService_C.c`, `"TB_ASSERT: " "(server->setupusecase != ((void*)0)) && \"impleme…` |
| `0xfffffff00a9762f0` | `0xfffffff00a9b6f8c` | `8 → 8` | `1` | — |
| `0xfffffff00a976310` | `0xfffffff00a9b6fac` | `14 → 14` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "unrecognized selector: %llu" @%s:%d` |
| `0xfffffff00a976348` | `0xfffffff00a9b6fe4` | `11 → 11` | `1` | `SharedDARTMapperService_C.c`, `setupUseCase` |
| `0xfffffff00a976374` | `0xfffffff00a9b7010` | `11 → 11` | `1` | `SharedDARTMapperService_C.c`, `suspend` |
| `0xfffffff00a9763a0` | `0xfffffff00a9b703c` | `11 → 11` | `1` | `SharedDARTMapperService_C.c`, `resume` |
| `0xfffffff00a9763cc` | `0xfffffff00a9b7068` | `8 → 8` | `1` | — |
| `0xfffffff00a9763ec` | `0xfffffff00a9b7088` | `8 → 8` | `1` | — |
| `0xfffffff00a97640c` | `0xfffffff00a9b70a8` | `8 → 8` | `1` | — |
| `0xfffffff00a97642c` | `0xfffffff00a9b70c8` | `8 → 8` | `1` | — |
| `0xfffffff00a97644c` | `0xfffffff00a9b70e8` | `8 → 8` | `1` | — |
| `0xfffffff00a97646c` | `0xfffffff00a9b7108` | `8 → 8` | `1` | — |
| `0xfffffff00a97648c` | `0xfffffff00a9b7128` | `8 → 8` | `1` | — |
| `0xfffffff00a9764ac` | `0xfffffff00a9b7148` | `8 → 8` | `1` | — |
| `0xfffffff00a9764cc` | `0xfffffff00a9b7168` | `8 → 8` | `1` | — |
| `0xfffffff00a9764ec` | `0xfffffff00a9b7188` | `8 → 8` | `1` | — |

<details>
<summary><i>View normalized instruction diffs (top 40 of 46)</i></summary>

##### `0xfffffff00a974a18` → `0xfffffff00a9b5670` (285 → 279 instrs)
```diff
  0xfffffff00a974a8c: mov x20, x0
- 0xfffffff00a974a90: cbnz w0, 0xfffffff00a974e50
+ 0xfffffff00a9b56e8: cbnz w0, 0xfffffff00a9b5a90
  0xfffffff00a974ac4: ldr w8, [sp]
- 0xfffffff00a974ac8: mov w9, #0x7472
+ 0xfffffff00a9b5720: mov w9, #0x6168
  0xfffffff00a974ad0: cmp w8, w9
- 0xfffffff00a974ad4: b.gt 0xfffffff00a974b34
- 0xfffffff00a974ad8: mov w9, #0x6b43
+ 0xfffffff00a9b572c: b.le 0xfffffff00a9b5794
+ 0xfffffff00a9b5730: mov w9, #0x736f
+ 0xfffffff00a9b5734: movk w9, #0x7364, lsl #16
+ 0xfffffff00a9b5738: cmp w8, w9
+ 0xfffffff00a9b573c: b.le 0xfffffff00a9b5840
+ 0xfffffff00a9b5740: mov w9, #0x6460
+ 0xfffffff00a9b5744: movk w9, #0x736e, lsl #16
+ 0xfffffff00a9b5748: cmp w8, w9
+ 0xfffffff00a9b574c: b.le 0xfffffff00a9b5900
+ 0xfffffff00a9b5750: mov w9, #0x7663
+ 0xfffffff00a9b5754: movk w9, #0x7370, lsl #16
+ 0xfffffff00a9b5758: cmp w8, w9
+ 0xfffffff00a9b575c: b.gt 0xfffffff00a9b5a20
+ 0xfffffff00a9b5760: mov w9, #0x94bc
+ 0xfffffff00a9b5764: movk w9, #0x8c8f, lsl #16
+ 0xfffffff00a9b5768: add w9, w8, w9
+ 0xfffffff00a9b576c: cmp w9, #0xe
+ 0xfffffff00a9b5770: b.hi 0xfffffff00a9b5788
+ 0xfffffff00a9b5774: mov w10, #0x1
+ 0xfffffff00a9b5778: lsl w9, w10, w9
+ 0xfffffff00a9b577c: mov w10, #0x4801
+ 0xfffffff00a9b5780: tst w9, w10
+ 0xfffffff00a9b5784: b.ne 0xfffffff00a9b5a40
+ 0xfffffff00a9b5788: mov w9, #0x6461
+ 0xfffffff00a9b578c: movk w9, #0x736e, lsl #16
+ 0xfffffff00a9b5790: b 0xfffffff00a9b5a38
+ 0xfffffff00a9b5794: mov w9, #0x636a
  0xfffffff00a974ae0: cmp w8, w9
- 0xfffffff00a974ae4: b.gt 0xfffffff00a974b90
+ 0xfffffff00a9b57a0: b.gt 0xfffffff00a9b57f8
  0xfffffff00a974af0: cmp w8, w9
- 0xfffffff00a974af4: b.le 0xfffffff00a974c28
- 0xfffffff00a974af8: mov w9, #0x7467
- 0xfffffff00a974afc: movk w9, #0x6578, lsl #16
- 0xfffffff00a974b00: cmp w8, w9
- 0xfffffff00a974b04: b.gt 0xfffffff00a974d14
- 0xfffffff00a974b08: mov w9, #0x7078
- 0xfffffff00a974b0c: movk w9, #0x6164, lsl #16
- 0xfffffff00a974b10: cmp w8, w9
- 0xfffffff00a974b14: b.eq 0xfffffff00a974e00
- 0xfffffff00a974b18: mov w9, #0x744f
- 0xfffffff00a974b1c: movk w9, #0x616c, lsl #16
- 0xfffffff00a974b20: cmp w8, w9
- 0xfffffff00a974b24: b.eq 0xfffffff00a974e00
- 0xfffffff00a974b28: mov w9, #0x6820
- 0xfffffff00a974b2c: movk w9, #0x6170, lsl #16
- 0xfffffff00a974b30: b 0xfffffff00a974df8
- 0xfffffff00a974b34: mov w9, #0x7268
- 0xfffffff00a974b38: movk w9, #0x7369, lsl #16
- 0xfffffff00a974b3c: cmp w8, w9
- 0xfffffff00a974b40: b.gt 0xfffffff00a974bdc
- 0xfffffff00a974b44: mov w9, #0x7262
- 0xfffffff00a974b48: movk w9, #0x7065, lsl #16
- 0xfffffff00a974b4c: cmp w8, w9
- 0xfffffff00a974b50: b.le 0xfffffff00a974c6c
- 0xfffffff00a974b54: mov w9, #0x736f
- 0xfffffff00a974b58: movk w9, #0x7364, lsl #16
- 0xfffffff00a974b5c: cmp w8, w9
- 0xfffffff00a974b60: b.gt 0xfffffff00a974d40
- 0xfffffff00a974b64: mov w9, #0x7263
- 0xfffffff00a974b68: movk w9, #0x7065, lsl #16
- 0xfffffff00a974b6c: cmp w8, w9
- 0xfffffff00a974b70: b.eq 0xfffffff00a974e00
- 0xfffffff00a974b74: mov w9, #0x6376
- 0xfffffff00a974b78: movk w9, #0x7265, lsl #16
- 0xfffffff00a974b7c: cmp w8, w9
- 0xfffffff00a974b80: b.eq 0xfffffff00a974e00
- 0xfffffff00a974b84: mov w9, #0x6641
- 0xfffffff00a974b88: movk w9, #0x7265, lsl #16
- 0xfffffff00a974b8c: b 0xfffffff00a974df8
- 0xfffffff00a974b90: mov w9, #0x7472
- 0xfffffff00a974b94: movk w9, #0x6870, lsl #16
- 0xfffffff00a974b98: cmp w8, w9
- 0xfffffff00a974b9c: b.le 0xfffffff00a974ca8
- 0xfffffff00a974ba0: mov w9, #0x6143
- 0xfffffff00a974ba4: movk w9, #0x6c70, lsl #16
- 0xfffffff00a974ba8: cmp w8, w9
- 0xfffffff00a974bac: b.gt 0xfffffff00a974d6c
- 0xfffffff00a974bb0: mov w9, #0x7473
- 0xfffffff00a974bb4: movk w9, #0x6870, lsl #16
- 0xfffffff00a974bb8: cmp w8, w9
- 0xfffffff00a974bbc: b.eq 0xfffffff00a974e00
- 0xfffffff00a974bc0: mov w9, #0x6920
- 0xfffffff00a974bc4: movk w9, #0x6c61, lsl #16
- 0xfffffff00a974bc8: cmp w8, w9
- 0xfffffff00a974bcc: b.eq 0xfffffff00a974e00
- 0xfffffff00a974bd0: mov w9, #0x6f70
- 0xfffffff00a974bd4: movk w9, #0x6c6f, lsl #16
- 0xfffffff00a974bd8: b 0xfffffff00a974df8
- 0xfffffff00a974bdc: mov w9, #0x7663
- 0xfffffff00a974be0: movk w9, #0x7370, lsl #16
- 0xfffffff00a974be4: cmp w8, w9
- 0xfffffff00a974be8: b.gt 0xfffffff00a974ce4
- 0xfffffff00a974bec: mov w9, #0x6b43
- 0xfffffff00a974bf0: movk w9, #0x7370, lsl #16
- 0xfffffff00a974bf4: cmp w8, w9
- 0xfffffff00a974bf8: b.gt 0xfffffff00a974d98
- 0xfffffff00a974bfc: mov w9, #0x7269
- 0xfffffff00a974c00: movk w9, #0x7369, lsl #16
- 0xfffffff00a974c04: cmp w8, w9
- 0xfffffff00a974c08: b.eq 0xfffffff00a974e00
- 0xfffffff00a974c0c: mov w9, #0x6c62
- 0xfffffff00a974c10: movk w9, #0x736c, lsl #16
- 0xfffffff00a974c14: cmp w8, w9
- 0xfffffff00a974c18: b.eq 0xfffffff00a974e00
- 0xfffffff00a974c1c: mov w9, #0x6461
- 0xfffffff00a974c20: movk w9, #0x736e, lsl #16
- 0xfffffff00a974c24: b 0xfffffff00a974df8
+ 0xfffffff00a9b57b0: b.gt 0xfffffff00a9b588c
  ... (107 changed ops total, truncated)
```
##### `0xfffffff00a971e0c` → `0xfffffff00a9b2acc` (211 → 205 instrs)
```diff
  0xfffffff00a971e0c: bti c
- 0xfffffff00a971e10: mov w8, #0x7472
+ 0xfffffff00a9b2ad0: mov w8, #0x6168
  0xfffffff00a971e18: cmp w1, w8
- 0xfffffff00a971e1c: b.gt 0xfffffff00a971e7c
- 0xfffffff00a971e20: mov w8, #0x6b43
+ 0xfffffff00a9b2adc: b.le 0xfffffff00a9b2b44
+ 0xfffffff00a9b2ae0: mov w8, #0x736f
+ 0xfffffff00a9b2ae4: movk w8, #0x7364, lsl #16
+ 0xfffffff00a9b2ae8: cmp w1, w8
+ 0xfffffff00a9b2aec: b.le 0xfffffff00a9b2bf0
+ 0xfffffff00a9b2af0: mov w8, #0x6460
+ 0xfffffff00a9b2af4: movk w8, #0x736e, lsl #16
+ 0xfffffff00a9b2af8: cmp w1, w8
+ 0xfffffff00a9b2afc: b.le 0xfffffff00a9b2cb0
+ 0xfffffff00a9b2b00: mov w8, #0x7663
+ 0xfffffff00a9b2b04: movk w8, #0x7370, lsl #16
+ 0xfffffff00a9b2b08: cmp w1, w8
+ 0xfffffff00a9b2b0c: b.gt 0xfffffff00a9b2dd0
+ 0xfffffff00a9b2b10: mov w8, #0x94bc
+ 0xfffffff00a9b2b14: movk w8, #0x8c8f, lsl #16
+ 0xfffffff00a9b2b18: add w8, w1, w8
+ 0xfffffff00a9b2b1c: cmp w8, #0xe
+ 0xfffffff00a9b2b20: b.hi 0xfffffff00a9b2b38
+ 0xfffffff00a9b2b24: mov w9, #0x1
+ 0xfffffff00a9b2b28: lsl w8, w9, w8
+ 0xfffffff00a9b2b2c: mov w9, #0x4801
+ 0xfffffff00a9b2b30: tst w8, w9
+ 0xfffffff00a9b2b34: b.ne 0xfffffff00a9b2df0
+ 0xfffffff00a9b2b38: mov w8, #0x6461
+ 0xfffffff00a9b2b3c: movk w8, #0x736e, lsl #16
+ 0xfffffff00a9b2b40: b 0xfffffff00a9b2de8
+ 0xfffffff00a9b2b44: mov w8, #0x636a
  0xfffffff00a971e28: cmp w1, w8
- 0xfffffff00a971e2c: b.gt 0xfffffff00a971ed8
+ 0xfffffff00a9b2b50: b.gt 0xfffffff00a9b2ba8
  0xfffffff00a971e38: cmp w1, w8
- 0xfffffff00a971e3c: b.le 0xfffffff00a971f70
- 0xfffffff00a971e40: mov w8, #0x7467
- 0xfffffff00a971e44: movk w8, #0x6578, lsl #16
- 0xfffffff00a971e48: cmp w1, w8
- 0xfffffff00a971e4c: b.gt 0xfffffff00a97205c
- 0xfffffff00a971e50: mov w8, #0x7078
- 0xfffffff00a971e54: movk w8, #0x6164, lsl #16
- 0xfffffff00a971e58: cmp w1, w8
- 0xfffffff00a971e5c: b.eq 0xfffffff00a972148
- 0xfffffff00a971e60: mov w8, #0x744f
- 0xfffffff00a971e64: movk w8, #0x616c, lsl #16
- 0xfffffff00a971e68: cmp w1, w8
- 0xfffffff00a971e6c: b.eq 0xfffffff00a972148
- 0xfffffff00a971e70: mov w8, #0x6820
- 0xfffffff00a971e74: movk w8, #0x6170, lsl #16
- 0xfffffff00a971e78: b 0xfffffff00a972140
- 0xfffffff00a971e7c: mov w8, #0x7268
- 0xfffffff00a971e80: movk w8, #0x7369, lsl #16
- 0xfffffff00a971e84: cmp w1, w8
- 0xfffffff00a971e88: b.gt 0xfffffff00a971f24
- 0xfffffff00a971e8c: mov w8, #0x7262
- 0xfffffff00a971e90: movk w8, #0x7065, lsl #16
- 0xfffffff00a971e94: cmp w1, w8
- 0xfffffff00a971e98: b.le 0xfffffff00a971fb4
- 0xfffffff00a971e9c: mov w8, #0x736f
- 0xfffffff00a971ea0: movk w8, #0x7364, lsl #16
- 0xfffffff00a971ea4: cmp w1, w8
- 0xfffffff00a971ea8: b.gt 0xfffffff00a972088
- 0xfffffff00a971eac: mov w8, #0x7263
- 0xfffffff00a971eb0: movk w8, #0x7065, lsl #16
- 0xfffffff00a971eb4: cmp w1, w8
- 0xfffffff00a971eb8: b.eq 0xfffffff00a972148
- 0xfffffff00a971ebc: mov w8, #0x6376
- 0xfffffff00a971ec0: movk w8, #0x7265, lsl #16
- 0xfffffff00a971ec4: cmp w1, w8
- 0xfffffff00a971ec8: b.eq 0xfffffff00a972148
- 0xfffffff00a971ecc: mov w8, #0x6641
- 0xfffffff00a971ed0: movk w8, #0x7265, lsl #16
- 0xfffffff00a971ed4: b 0xfffffff00a972140
- 0xfffffff00a971ed8: mov w8, #0x7472
- 0xfffffff00a971edc: movk w8, #0x6870, lsl #16
- 0xfffffff00a971ee0: cmp w1, w8
- 0xfffffff00a971ee4: b.le 0xfffffff00a971ff0
- 0xfffffff00a971ee8: mov w8, #0x6143
- 0xfffffff00a971eec: movk w8, #0x6c70, lsl #16
- 0xfffffff00a971ef0: cmp w1, w8
- 0xfffffff00a971ef4: b.gt 0xfffffff00a9720b4
- 0xfffffff00a971ef8: mov w8, #0x7473
- 0xfffffff00a971efc: movk w8, #0x6870, lsl #16
- 0xfffffff00a971f00: cmp w1, w8
- 0xfffffff00a971f04: b.eq 0xfffffff00a972148
- 0xfffffff00a971f08: mov w8, #0x6920
- 0xfffffff00a971f0c: movk w8, #0x6c61, lsl #16
- 0xfffffff00a971f10: cmp w1, w8
- 0xfffffff00a971f14: b.eq 0xfffffff00a972148
- 0xfffffff00a971f18: mov w8, #0x6f70
- 0xfffffff00a971f1c: movk w8, #0x6c6f, lsl #16
- 0xfffffff00a971f20: b 0xfffffff00a972140
- 0xfffffff00a971f24: mov w8, #0x7663
- 0xfffffff00a971f28: movk w8, #0x7370, lsl #16
- 0xfffffff00a971f2c: cmp w1, w8
- 0xfffffff00a971f30: b.gt 0xfffffff00a97202c
- 0xfffffff00a971f34: mov w8, #0x6b43
- 0xfffffff00a971f38: movk w8, #0x7370, lsl #16
- 0xfffffff00a971f3c: cmp w1, w8
- 0xfffffff00a971f40: b.gt 0xfffffff00a9720e0
- 0xfffffff00a971f44: mov w8, #0x7269
- 0xfffffff00a971f48: movk w8, #0x7369, lsl #16
- 0xfffffff00a971f4c: cmp w1, w8
- 0xfffffff00a971f50: b.eq 0xfffffff00a972148
- 0xfffffff00a971f54: mov w8, #0x6c62
- 0xfffffff00a971f58: movk w8, #0x736c, lsl #16
- 0xfffffff00a971f5c: cmp w1, w8
- 0xfffffff00a971f60: b.eq 0xfffffff00a972148
- 0xfffffff00a971f64: mov w8, #0x6461
- 0xfffffff00a971f68: movk w8, #0x736e, lsl #16
- 0xfffffff00a971f6c: b 0xfffffff00a972140
+ 0xfffffff00a9b2b60: b.gt 0xfffffff00a9b2c3c
  ... (106 changed ops total, truncated)
```
##### `0xfffffff00a9750d0` → `0xfffffff00a9b5cec` (90 → 151 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffff00a975144: mov x20, x0
- 0xfffffff00a975148: cbnz w0, 0xfffffff00a9751e4
+ 0xfffffff00a9b5d64: cbnz w0, 0xfffffff00a9b5eec
  0xfffffff00a975190: bl 0xfffffff00a9767dc
+ 0xfffffff00a9b5db0: str wzr, [sp, #0x20]
  0xfffffff00a975194: add x0, sp, #0x60
- 0xfffffff00a975198: add x1, x21, #0x14
+ 0xfffffff00a9b5db8: add x1, sp, #0x20
  0xfffffff00a97519c: bl 0xfffffff00a975b88
+ 0xfffffff00a9b5dc0: ldr w8, [sp, #0x20]
+ 0xfffffff00a9b5dc4: mov w9, #0x4c52
+ 0xfffffff00a9b5dc8: movk w9, #0x6164, lsl #16
+ 0xfffffff00a9b5dcc: cmp w8, w9
+ 0xfffffff00a9b5dd0: b.gt 0xfffffff00a9b5e14
+ 0xfffffff00a9b5dd4: mov w9, #0x424d
+ 0xfffffff00a9b5dd8: movk w9, #0x6164, lsl #16
+ 0xfffffff00a9b5ddc: cmp w8, w9
+ 0xfffffff00a9b5de0: b.gt 0xfffffff00a9b5e58
+ 0xfffffff00a9b5de4: mov w9, #0x9cac
+ 0xfffffff00a9b5de8: movk w9, #0x9e9c, lsl #16
+ 0xfffffff00a9b5dec: add w9, w8, w9
+ 0xfffffff00a9b5df0: cmp w9, #0x2
+ 0xfffffff00a9b5df4: b.lo 0xfffffff00a9b5ea4
+ 0xfffffff00a9b5df8: mov w9, #0x8fac
+ 0xfffffff00a9b5dfc: movk w9, #0x9e9c, lsl #16
+ 0xfffffff00a9b5e00: add w9, w8, w9
+ 0xfffffff00a9b5e04: cmp w9, #0x2
+ 0xfffffff00a9b5e08: b.lo 0xfffffff00a9b5ea4
+ 0xfffffff00a9b5e0c: cbz w8, 0xfffffff00a9b5ea4
+ 0xfffffff00a9b5e10: b 0xfffffff00a9b5f40
+ 0xfffffff00a9b5e14: mov w9, #0x7053
+ 0xfffffff00a9b5e18: movk w9, #0x616f, lsl #16
+ 0xfffffff00a9b5e1c: cmp w8, w9
+ 0xfffffff00a9b5e20: b.le 0xfffffff00a9b5e80
+ 0xfffffff00a9b5e24: mov w9, #0x8fac
+ 0xfffffff00a9b5e28: movk w9, #0x9e90, lsl #16
+ 0xfffffff00a9b5e2c: add w9, w8, w9
+ 0xfffffff00a9b5e30: cmp w9, #0x2
+ 0xfffffff00a9b5e34: b.lo 0xfffffff00a9b5ea4
+ 0xfffffff00a9b5e38: mov w9, #0x8bac
+ 0xfffffff00a9b5e3c: movk w9, #0x96bd, lsl #16
+ 0xfffffff00a9b5e40: add w9, w8, w9
+ 0xfffffff00a9b5e44: cmp w9, #0x2
+ 0xfffffff00a9b5e48: b.lo 0xfffffff00a9b5ea4
+ 0xfffffff00a9b5e4c: mov w9, #0x5641
+ 0xfffffff00a9b5e50: movk w9, #0x6c63, lsl #16
+ 0xfffffff00a9b5e54: b 0xfffffff00a9b5e9c
+ 0xfffffff00a9b5e58: mov w9, #0x424e
+ 0xfffffff00a9b5e5c: movk w9, #0x6164, lsl #16
+ 0xfffffff00a9b5e60: cmp w8, w9
+ 0xfffffff00a9b5e64: b.eq 0xfffffff00a9b5ea4
+ 0xfffffff00a9b5e68: mov w9, #0x4253
+ 0xfffffff00a9b5e6c: movk w9, #0x6164, lsl #16
+ 0xfffffff00a9b5e70: cmp w8, w9
+ 0xfffffff00a9b5e74: b.eq 0xfffffff00a9b5ea4
+ 0xfffffff00a9b5e78: mov w9, #0x4c4e
+ 0xfffffff00a9b5e7c: b 0xfffffff00a9b5e98
+ 0xfffffff00a9b5e80: mov w9, #0xcdac
+ 0xfffffff00a9b5e84: movk w9, #0x9e90, lsl #16
+ 0xfffffff00a9b5e88: add w9, w8, w9
+ 0xfffffff00a9b5e8c: cmp w9, #0x2
+ 0xfffffff00a9b5e90: b.lo 0xfffffff00a9b5ea4
+ 0xfffffff00a9b5e94: mov w9, #0x4c53
+ 0xfffffff00a9b5e98: movk w9, #0x6164, lsl #16
+ 0xfffffff00a9b5e9c: cmp w8, w9
+ 0xfffffff00a9b5ea0: b.ne 0xfffffff00a9b5f40
+ 0xfffffff00a9b5ea4: str w8, [sp, #0x54]
  ... (61 changed ops total, truncated)
```
##### `0xfffffff00a97547c` → `0xfffffff00a9b6168` (89 → 150 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffff00a9754f0: mov x20, x0
- 0xfffffff00a9754f4: cbnz w0, 0xfffffff00a97558c
+ 0xfffffff00a9b61e0: cbnz w0, 0xfffffff00a9b6364
  0xfffffff00a975530: bl 0xfffffff00a9767dc
+ 0xfffffff00a9b6220: str wzr, [sp, #0x20]
  0xfffffff00a975534: add x0, sp, #0x50
- 0xfffffff00a975538: add x1, x21, #0xc
+ 0xfffffff00a9b6228: add x1, sp, #0x20
  0xfffffff00a97553c: bl 0xfffffff00a975b88
+ 0xfffffff00a9b6230: ldr w8, [sp, #0x20]
+ 0xfffffff00a9b6234: mov w9, #0x4c52
+ 0xfffffff00a9b6238: movk w9, #0x6164, lsl #16
+ 0xfffffff00a9b623c: cmp w8, w9
+ 0xfffffff00a9b6240: b.gt 0xfffffff00a9b6284
+ 0xfffffff00a9b6244: mov w9, #0x424d
+ 0xfffffff00a9b6248: movk w9, #0x6164, lsl #16
+ 0xfffffff00a9b624c: cmp w8, w9
+ 0xfffffff00a9b6250: b.gt 0xfffffff00a9b62c8
+ 0xfffffff00a9b6254: mov w9, #0x9cac
+ 0xfffffff00a9b6258: movk w9, #0x9e9c, lsl #16
+ 0xfffffff00a9b625c: add w9, w8, w9
+ 0xfffffff00a9b6260: cmp w9, #0x2
+ 0xfffffff00a9b6264: b.lo 0xfffffff00a9b6314
+ 0xfffffff00a9b6268: mov w9, #0x8fac
+ 0xfffffff00a9b626c: movk w9, #0x9e9c, lsl #16
+ 0xfffffff00a9b6270: add w9, w8, w9
+ 0xfffffff00a9b6274: cmp w9, #0x2
+ 0xfffffff00a9b6278: b.lo 0xfffffff00a9b6314
+ 0xfffffff00a9b627c: cbz w8, 0xfffffff00a9b6314
+ 0xfffffff00a9b6280: b 0xfffffff00a9b63b8
+ 0xfffffff00a9b6284: mov w9, #0x7053
+ 0xfffffff00a9b6288: movk w9, #0x616f, lsl #16
+ 0xfffffff00a9b628c: cmp w8, w9
+ 0xfffffff00a9b6290: b.le 0xfffffff00a9b62f0
+ 0xfffffff00a9b6294: mov w9, #0x8fac
+ 0xfffffff00a9b6298: movk w9, #0x9e90, lsl #16
+ 0xfffffff00a9b629c: add w9, w8, w9
+ 0xfffffff00a9b62a0: cmp w9, #0x2
+ 0xfffffff00a9b62a4: b.lo 0xfffffff00a9b6314
+ 0xfffffff00a9b62a8: mov w9, #0x8bac
+ 0xfffffff00a9b62ac: movk w9, #0x96bd, lsl #16
+ 0xfffffff00a9b62b0: add w9, w8, w9
+ 0xfffffff00a9b62b4: cmp w9, #0x2
+ 0xfffffff00a9b62b8: b.lo 0xfffffff00a9b6314
+ 0xfffffff00a9b62bc: mov w9, #0x5641
+ 0xfffffff00a9b62c0: movk w9, #0x6c63, lsl #16
+ 0xfffffff00a9b62c4: b 0xfffffff00a9b630c
+ 0xfffffff00a9b62c8: mov w9, #0x424e
+ 0xfffffff00a9b62cc: movk w9, #0x6164, lsl #16
+ 0xfffffff00a9b62d0: cmp w8, w9
+ 0xfffffff00a9b62d4: b.eq 0xfffffff00a9b6314
+ 0xfffffff00a9b62d8: mov w9, #0x4253
+ 0xfffffff00a9b62dc: movk w9, #0x6164, lsl #16
+ 0xfffffff00a9b62e0: cmp w8, w9
+ 0xfffffff00a9b62e4: b.eq 0xfffffff00a9b6314
+ 0xfffffff00a9b62e8: mov w9, #0x4c4e
+ 0xfffffff00a9b62ec: b 0xfffffff00a9b6308
+ 0xfffffff00a9b62f0: mov w9, #0xcdac
+ 0xfffffff00a9b62f4: movk w9, #0x9e90, lsl #16
+ 0xfffffff00a9b62f8: add w9, w8, w9
+ 0xfffffff00a9b62fc: cmp w9, #0x2
+ 0xfffffff00a9b6300: b.lo 0xfffffff00a9b6314
+ 0xfffffff00a9b6304: mov w9, #0x4c53
+ 0xfffffff00a9b6308: movk w9, #0x6164, lsl #16
+ 0xfffffff00a9b630c: cmp w8, w9
+ 0xfffffff00a9b6310: b.ne 0xfffffff00a9b63b8
+ 0xfffffff00a9b6314: str w8, [sp, #0x44]
  ... (61 changed ops total, truncated)
```
##### `0xfffffff00a974e8c` → `0xfffffff00a9b5acc` (145 → 136 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffff00a974ef8: mov x20, x0
- 0xfffffff00a974efc: cbnz w0, 0xfffffff00a97505c
+ 0xfffffff00a9b5b3c: cbnz w0, 0xfffffff00a9b5c78
  0xfffffff00a974f3c: cmp w1, w8
- 0xfffffff00a974f40: b.gt 0xfffffff00a974f80
- 0xfffffff00a974f44: mov w8, #0x7053
- 0xfffffff00a974f48: movk w8, #0x6163, lsl #16
- 0xfffffff00a974f4c: cmp w1, w8
- 0xfffffff00a974f50: b.le 0xfffffff00a974fc4
- 0xfffffff00a974f54: mov w8, #0x4252
+ 0xfffffff00a9b5b80: b.gt 0xfffffff00a9b5bc4
+ 0xfffffff00a9b5b84: mov w8, #0x424d
  0xfffffff00a974f5c: cmp w1, w8
- 0xfffffff00a974f60: b.gt 0xfffffff00a975018
+ 0xfffffff00a9b5b90: b.gt 0xfffffff00a9b5c08
+ 0xfffffff00a9b5b94: mov w8, #0x9cac
+ 0xfffffff00a9b5b98: movk w8, #0x9e9c, lsl #16
+ 0xfffffff00a9b5b9c: add w8, w1, w8
+ 0xfffffff00a9b5ba0: cmp w8, #0x2
+ 0xfffffff00a9b5ba4: b.lo 0xfffffff00a9b5c54
  0xfffffff00a974f70: cmp w8, #0x2
- 0xfffffff00a974f74: b.lo 0xfffffff00a975038
- 0xfffffff00a974f78: mov w8, #0x424e
- 0xfffffff00a974f7c: b 0xfffffff00a97502c
+ 0xfffffff00a9b5bb8: b.lo 0xfffffff00a9b5c54
+ 0xfffffff00a9b5bbc: cbz w1, 0xfffffff00a9b5c54
+ 0xfffffff00a9b5bc0: b 0xfffffff00a9b5ccc
  0xfffffff00a974f88: cmp w1, w8
- 0xfffffff00a974f8c: b.le 0xfffffff00a974fe8
+ 0xfffffff00a9b5bd0: b.le 0xfffffff00a9b5c30
  0xfffffff00a974f9c: cmp w8, #0x2
- 0xfffffff00a974fa0: b.lo 0xfffffff00a975038
+ 0xfffffff00a9b5be4: b.lo 0xfffffff00a9b5c54
  0xfffffff00a974fb0: cmp w8, #0x2
- 0xfffffff00a974fb4: b.lo 0xfffffff00a975038
+ 0xfffffff00a9b5bf8: b.lo 0xfffffff00a9b5c54
  0xfffffff00a974fbc: movk w8, #0x6c63, lsl #16
- 0xfffffff00a974fc0: b 0xfffffff00a975030
- 0xfffffff00a974fc4: mov w8, #0x9cac
- 0xfffffff00a974fc8: movk w8, #0x9e9c, lsl #16
- 0xfffffff00a974fcc: add w8, w1, w8
- 0xfffffff00a974fd0: cmp w8, #0x2
- 0xfffffff00a974fd4: b.lo 0xfffffff00a975038
- 0xfffffff00a974fd8: cbz w1, 0xfffffff00a975038
- 0xfffffff00a974fdc: mov w8, #0x5565
- 0xfffffff00a974fe0: movk w8, #0x6163, lsl #16
- 0xfffffff00a974fe4: b 0xfffffff00a975030
+ 0xfffffff00a9b5c04: b 0xfffffff00a9b5c4c
+ 0xfffffff00a9b5c08: mov w8, #0x424e
+ 0xfffffff00a9b5c0c: movk w8, #0x6164, lsl #16
+ 0xfffffff00a9b5c10: cmp w1, w8
+ 0xfffffff00a9b5c14: b.eq 0xfffffff00a9b5c54
+ 0xfffffff00a9b5c18: mov w8, #0x4253
+ 0xfffffff00a9b5c1c: movk w8, #0x6164, lsl #16
+ 0xfffffff00a9b5c20: cmp w1, w8
+ 0xfffffff00a9b5c24: b.eq 0xfffffff00a9b5c54
+ 0xfffffff00a9b5c28: mov w8, #0x4c4e
+ 0xfffffff00a9b5c2c: b 0xfffffff00a9b5c48
  ... (30 changed ops total, truncated)
```
##### `0xfffffff00a975244` → `0xfffffff00a9b5f54` (142 → 133 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffff00a9752b0: mov x20, x0
- 0xfffffff00a9752b4: cbnz w0, 0xfffffff00a975408
+ 0xfffffff00a9b5fc4: cbnz w0, 0xfffffff00a9b60f4
  0xfffffff00a9752e8: cmp w1, w8
- 0xfffffff00a9752ec: b.gt 0xfffffff00a97532c
- 0xfffffff00a9752f0: mov w8, #0x7053
- 0xfffffff00a9752f4: movk w8, #0x6163, lsl #16
- 0xfffffff00a9752f8: cmp w1, w8
- 0xfffffff00a9752fc: b.le 0xfffffff00a975370
- 0xfffffff00a975300: mov w8, #0x4252
+ 0xfffffff00a9b5ffc: b.gt 0xfffffff00a9b6040
+ 0xfffffff00a9b6000: mov w8, #0x424d
  0xfffffff00a975308: cmp w1, w8
- 0xfffffff00a97530c: b.gt 0xfffffff00a9753c4
+ 0xfffffff00a9b600c: b.gt 0xfffffff00a9b6084
+ 0xfffffff00a9b6010: mov w8, #0x9cac
+ 0xfffffff00a9b6014: movk w8, #0x9e9c, lsl #16
+ 0xfffffff00a9b6018: add w8, w1, w8
+ 0xfffffff00a9b601c: cmp w8, #0x2
+ 0xfffffff00a9b6020: b.lo 0xfffffff00a9b60d0
  0xfffffff00a97531c: cmp w8, #0x2
- 0xfffffff00a975320: b.lo 0xfffffff00a9753e4
- 0xfffffff00a975324: mov w8, #0x424e
- 0xfffffff00a975328: b 0xfffffff00a9753d8
+ 0xfffffff00a9b6034: b.lo 0xfffffff00a9b60d0
+ 0xfffffff00a9b6038: cbz w1, 0xfffffff00a9b60d0
+ 0xfffffff00a9b603c: b 0xfffffff00a9b6148
  0xfffffff00a975334: cmp w1, w8
- 0xfffffff00a975338: b.le 0xfffffff00a975394
+ 0xfffffff00a9b604c: b.le 0xfffffff00a9b60ac
  0xfffffff00a975348: cmp w8, #0x2
- 0xfffffff00a97534c: b.lo 0xfffffff00a9753e4
+ 0xfffffff00a9b6060: b.lo 0xfffffff00a9b60d0
  0xfffffff00a97535c: cmp w8, #0x2
- 0xfffffff00a975360: b.lo 0xfffffff00a9753e4
+ 0xfffffff00a9b6074: b.lo 0xfffffff00a9b60d0
  0xfffffff00a975368: movk w8, #0x6c63, lsl #16
- 0xfffffff00a97536c: b 0xfffffff00a9753dc
- 0xfffffff00a975370: mov w8, #0x9cac
- 0xfffffff00a975374: movk w8, #0x9e9c, lsl #16
- 0xfffffff00a975378: add w8, w1, w8
- 0xfffffff00a97537c: cmp w8, #0x2
- 0xfffffff00a975380: b.lo 0xfffffff00a9753e4
- 0xfffffff00a975384: cbz w1, 0xfffffff00a9753e4
- 0xfffffff00a975388: mov w8, #0x5565
- 0xfffffff00a97538c: movk w8, #0x6163, lsl #16
- 0xfffffff00a975390: b 0xfffffff00a9753dc
+ 0xfffffff00a9b6080: b 0xfffffff00a9b60c8
+ 0xfffffff00a9b6084: mov w8, #0x424e
+ 0xfffffff00a9b6088: movk w8, #0x6164, lsl #16
+ 0xfffffff00a9b608c: cmp w1, w8
+ 0xfffffff00a9b6090: b.eq 0xfffffff00a9b60d0
+ 0xfffffff00a9b6094: mov w8, #0x4253
+ 0xfffffff00a9b6098: movk w8, #0x6164, lsl #16
+ 0xfffffff00a9b609c: cmp w1, w8
+ 0xfffffff00a9b60a0: b.eq 0xfffffff00a9b60d0
+ 0xfffffff00a9b60a4: mov w8, #0x4c4e
+ 0xfffffff00a9b60a8: b 0xfffffff00a9b60c4
  ... (30 changed ops total, truncated)
```
##### `0xfffffff00a9729ec` → `0xfffffff00a9b3694` (407 → 401 instrs)
```diff
  0xfffffff00a972a38: cmp x8, x9
- 0xfffffff00a972a3c: b.eq 0xfffffff00a972bc0
+ 0xfffffff00a9b36e4: b.eq 0xfffffff00a9b3870
  0xfffffff00a972a50: cmp x8, x9
- 0xfffffff00a972a54: b.eq 0xfffffff00a972b0c
+ 0xfffffff00a9b36fc: b.eq 0xfffffff00a9b37bc
  0xfffffff00a972a68: cmp x8, x9
- 0xfffffff00a972a6c: b.ne 0xfffffff00a97301c
+ 0xfffffff00a9b3714: b.ne 0xfffffff00a9b3cac
  0xfffffff00a972a9c: ldur w21, [x29, #-0x60]
- 0xfffffff00a972aa0: mov w8, #0x7472
+ 0xfffffff00a9b3748: mov w8, #0x6168
  0xfffffff00a972aa8: cmp w21, w8
- 0xfffffff00a972aac: b.gt 0xfffffff00a972c74
- 0xfffffff00a972ab0: mov w8, #0x6b43
- 0xfffffff00a972ab4: movk w8, #0x666c, lsl #16
+ 0xfffffff00a9b3754: b.le 0xfffffff00a9b3924
+ 0xfffffff00a9b3758: mov w8, #0x736f
+ 0xfffffff00a9b375c: movk w8, #0x7364, lsl #16
  0xfffffff00a972ab8: cmp w21, w8
- 0xfffffff00a972abc: b.gt 0xfffffff00a972cd0
- 0xfffffff00a972ac0: mov w8, #0x7077
- 0xfffffff00a972ac4: movk w8, #0x6164, lsl #16
+ 0xfffffff00a9b3764: b.le 0xfffffff00a9b39d0
+ 0xfffffff00a9b3768: mov w8, #0x6460
+ 0xfffffff00a9b376c: movk w8, #0x736e, lsl #16
  0xfffffff00a972ac8: cmp w21, w8
- 0xfffffff00a972acc: b.le 0xfffffff00a972d68
- 0xfffffff00a972ad0: mov w8, #0x7467
- 0xfffffff00a972ad4: movk w8, #0x6578, lsl #16
+ 0xfffffff00a9b3774: b.le 0xfffffff00a9b3a90
+ 0xfffffff00a9b3778: mov w8, #0x7663
+ 0xfffffff00a9b377c: movk w8, #0x7370, lsl #16
  0xfffffff00a972ad8: cmp w21, w8
- 0xfffffff00a972adc: b.gt 0xfffffff00a972e54
- 0xfffffff00a972ae0: mov w8, #0x7078
- 0xfffffff00a972ae4: movk w8, #0x6164, lsl #16
- 0xfffffff00a972ae8: cmp w21, w8
- 0xfffffff00a972aec: b.eq 0xfffffff00a972f40
- 0xfffffff00a972af0: mov w8, #0x744f
- 0xfffffff00a972af4: movk w8, #0x616c, lsl #16
- 0xfffffff00a972af8: cmp w21, w8
- 0xfffffff00a972afc: b.eq 0xfffffff00a972f40
- 0xfffffff00a972b00: mov w8, #0x6820
- 0xfffffff00a972b04: movk w8, #0x6170, lsl #16
- 0xfffffff00a972b08: b 0xfffffff00a972f38
+ 0xfffffff00a9b3784: b.gt 0xfffffff00a9b3bb0
+ 0xfffffff00a9b3788: mov w8, #0x94bc
+ 0xfffffff00a9b378c: movk w8, #0x8c8f, lsl #16
+ 0xfffffff00a9b3790: add w8, w21, w8
+ 0xfffffff00a9b3794: cmp w8, #0xe
+ 0xfffffff00a9b3798: b.hi 0xfffffff00a9b37b0
+ 0xfffffff00a9b379c: mov w9, #0x1
+ 0xfffffff00a9b37a0: lsl w8, w9, w8
+ 0xfffffff00a9b37a4: mov w9, #0x4801
+ 0xfffffff00a9b37a8: tst w8, w9
+ 0xfffffff00a9b37ac: b.ne 0xfffffff00a9b3bd0
+ 0xfffffff00a9b37b0: mov w8, #0x6461
+ 0xfffffff00a9b37b4: movk w8, #0x736e, lsl #16
+ 0xfffffff00a9b37b8: b 0xfffffff00a9b3bc8
  ... (27 changed ops total, truncated)
```
##### `0xfffffff00a973dc4` → `0xfffffff00a9b4a54` (151 → 144 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffff00a973e30: mov x20, x0
- 0xfffffff00a973e34: cbnz w0, 0xfffffff00a973fbc
+ 0xfffffff00a9b4ac4: cbnz w0, 0xfffffff00a9b4c30
  0xfffffff00a973e8c: cmp w1, w8
- 0xfffffff00a973e90: b.ne 0xfffffff00a973ff0
+ 0xfffffff00a9b4b20: b.ne 0xfffffff00a9b4c6c
  0xfffffff00a973f40: cmp w1, w8
- 0xfffffff00a973f44: b.ne 0xfffffff00a974000
+ 0xfffffff00a9b4bd4: b.ne 0xfffffff00a9b4c74
  0xfffffff00a973f50: ldr w1, [x19, #0x8]
- 0xfffffff00a973f54: mov w8, #0x5041
- 0xfffffff00a973f58: movk w8, #0x6961, lsl #16
- 0xfffffff00a973f5c: cmp w1, w8
- 0xfffffff00a973f60: b.gt 0xfffffff00a973f80
  0xfffffff00a973f6c: cmp w1, w8
- 0xfffffff00a973f70: b.eq 0xfffffff00a973fa0
- 0xfffffff00a973f74: mov w8, #0x4d41
- 0xfffffff00a973f78: movk w8, #0x6961, lsl #16
- 0xfffffff00a973f7c: b 0xfffffff00a973f98
+ 0xfffffff00a9b4bf0: b.eq 0xfffffff00a9b4c14
  0xfffffff00a973f98: cmp w1, w8
- 0xfffffff00a973f9c: b.ne 0xfffffff00a973ff8
+ 0xfffffff00a9b4c10: b.ne 0xfffffff00a9b4c64
  0xfffffff00a973fec: bl 0xfffffff00a97662c
- 0xfffffff00a973ff0: mov w8, #0xa87
+ 0xfffffff00a9b4c64: mov w8, #0xb76
  0xfffffff00a973ff4: b 0xfffffff00a974004
- 0xfffffff00a973ff8: mov w8, #0xb9a
+ 0xfffffff00a9b4c6c: mov w8, #0xa66
  0xfffffff00a973ffc: b 0xfffffff00a974004
- 0xfffffff00a974000: mov w8, #0xb04
+ 0xfffffff00a9b4c74: mov w8, #0xae3
```
##### `0xfffffff00a974020` → `0xfffffff00a9b4c94` (170 → 163 instrs)
```diff
  0xfffffff00a974094: mov x20, x0
- 0xfffffff00a974098: cbnz w0, 0xfffffff00a97427c
+ 0xfffffff00a9b4d0c: cbnz w0, 0xfffffff00a9b4ed4
  0xfffffff00a974110: cmp w8, w9
- 0xfffffff00a974114: b.ne 0xfffffff00a9742b0
+ 0xfffffff00a9b4d88: b.ne 0xfffffff00a9b4f10
  0xfffffff00a9741d0: cmp w8, w9
- 0xfffffff00a9741d4: b.ne 0xfffffff00a9742c0
+ 0xfffffff00a9b4e48: b.ne 0xfffffff00a9b4f18
  0xfffffff00a9741ec: ldr w8, [sp]
- 0xfffffff00a9741f0: mov w9, #0x5041
- 0xfffffff00a9741f4: movk w9, #0x6961, lsl #16
- 0xfffffff00a9741f8: cmp w8, w9
- 0xfffffff00a9741fc: b.gt 0xfffffff00a97421c
  0xfffffff00a974208: cmp w8, w9
- 0xfffffff00a97420c: b.eq 0xfffffff00a97423c
- 0xfffffff00a974210: mov w9, #0x4d41
- 0xfffffff00a974214: movk w9, #0x6961, lsl #16
- 0xfffffff00a974218: b 0xfffffff00a974234
+ 0xfffffff00a9b4e70: b.eq 0xfffffff00a9b4e94
  0xfffffff00a974234: cmp w8, w9
- 0xfffffff00a974238: b.ne 0xfffffff00a9742b8
+ 0xfffffff00a9b4e90: b.ne 0xfffffff00a9b4f08
```
##### `0xfffffff00a97281c` → `0xfffffff00a9b34c4` (22 → 22 instrs)
```diff
  0xfffffff00a972834: mov x19, x0
- 0xfffffff00a972838: mov x1, #0xd12d
- 0xfffffff00a97283c: movk x1, #0x5e1c, lsl #16
- 0xfffffff00a972840: movk x1, #0x9c2b, lsl #32
- 0xfffffff00a972844: movk x1, #0xfcc, lsl #48
+ 0xfffffff00a9b34e0: mov x1, #0x20f2
+ 0xfffffff00a9b34e4: movk x1, #0x352e, lsl #16
+ 0xfffffff00a9b34e8: movk x1, #0x2a5e, lsl #32
+ 0xfffffff00a9b34ec: movk x1, #0xad89, lsl #48
```
##### `0xfffffff00a972874` → `0xfffffff00a9b351c` (29 → 29 instrs)
```diff
  0xfffffff00a972898: mov x20, x0
- 0xfffffff00a97289c: mov x1, #0xd12d
- 0xfffffff00a9728a0: movk x1, #0x5e1c, lsl #16
- 0xfffffff00a9728a4: movk x1, #0x9c2b, lsl #32
- 0xfffffff00a9728a8: movk x1, #0xfcc, lsl #48
+ 0xfffffff00a9b3544: mov x1, #0x20f2
+ 0xfffffff00a9b3548: movk x1, #0x352e, lsl #16
+ 0xfffffff00a9b354c: movk x1, #0x2a5e, lsl #32
+ 0xfffffff00a9b3550: movk x1, #0xad89, lsl #48
```
##### `0xfffffff00a972930` → `0xfffffff00a9b35d8` (47 → 47 instrs)
```diff
  0xfffffff00a972954: mov x21, x0
- 0xfffffff00a972958: mov x1, #0xd12d
- 0xfffffff00a97295c: movk x1, #0x5e1c, lsl #16
- 0xfffffff00a972960: movk x1, #0x9c2b, lsl #32
- 0xfffffff00a972964: movk x1, #0xfcc, lsl #48
+ 0xfffffff00a9b3600: mov x1, #0x20f2
+ 0xfffffff00a9b3604: movk x1, #0x352e, lsl #16
+ 0xfffffff00a9b3608: movk x1, #0x2a5e, lsl #32
+ 0xfffffff00a9b360c: movk x1, #0xad89, lsl #48
```
##### `0xfffffff00a97382c` → `0xfffffff00a9b44bc` (139 → 139 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffff00a9739f4: bl 0xfffffff00a97662c
- 0xfffffff00a9739f8: mov w9, #0x919
+ 0xfffffff00a9b4688: mov w9, #0x8f8
  0xfffffff00a973a0c: b 0xfffffff00a973a4c
- 0xfffffff00a973a10: mov w9, #0x961
+ 0xfffffff00a9b46a0: mov w9, #0x940
  0xfffffff00a973a2c: bl 0xfffffff00a97666c
- 0xfffffff00a973a30: mov w8, #0x8bc
+ 0xfffffff00a9b46c0: mov w8, #0x89b
  0xfffffff00a973a34: b 0xfffffff00a973a3c
- 0xfffffff00a973a38: mov w8, #0x831
+ 0xfffffff00a9b46c8: mov w8, #0x810
```
##### `0xfffffff00a975850` → `0xfffffff00a9b6630` (105 → 105 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffff00a975990: b 0xfffffff00a97684c
- 0xfffffff00a975994: mov w9, #0x919
+ 0xfffffff00a9b6774: mov w9, #0x8f8
  0xfffffff00a9759a8: b 0xfffffff00a9759e8
- 0xfffffff00a9759ac: mov w9, #0x961
+ 0xfffffff00a9b678c: mov w9, #0x940
  0xfffffff00a9759c8: bl 0xfffffff00a97666c
- 0xfffffff00a9759cc: mov w8, #0x8bc
+ 0xfffffff00a9b67ac: mov w8, #0x89b
  0xfffffff00a9759d0: b 0xfffffff00a9759d8
- 0xfffffff00a9759d4: mov w8, #0x831
+ 0xfffffff00a9b67b4: mov w8, #0x810
```
##### `0xfffffff00a97146c` → `0xfffffff00a9b212c` (7 → 7 instrs — refs: '/Library/Caches/com.apple.xbs/FC30A6DA-7908-478A-BB11-968B80', '/Library/Caches/com.apple.xbs/E09B40F7-0D75-4ECD-B640-2994AC')
```diff
  0xfffffff00a971470: adrp x8, 0xfffffff007d5a000
- 0xfffffff00a971474: add x8, x8, #0x3a
+ 0xfffffff00a9b2134: add x8, x8, #0xf5a
```
##### `0xfffffff00a972158` → `0xfffffff00a9b2e00` (13 → 13 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffff00a972168: mov w8, w1
- 0xfffffff00a97216c: mov w9, #0x33f
+ 0xfffffff00a9b2e14: mov w9, #0x336
```
##### `0xfffffff00a973a58` → `0xfffffff00a9b46e8` (152 → 152 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffff00a973c84: bl 0xfffffff00a9763cc
- 0xfffffff00a973c88: mov w9, #0x979
+ 0xfffffff00a9b4918: mov w9, #0x958
```
##### `0xfffffff00a974628` → `0xfffffff00a9b5280` (93 → 93 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffff00a974778: bl 0xfffffff00a97662c
- 0xfffffff00a97477c: mov w8, #0xe53
+ 0xfffffff00a9b53d4: mov w8, #0xe27
```
##### `0xfffffff00a9759f4` → `0xfffffff00a9b67d4` (101 → 101 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffff00a975b54: bl 0xfffffff00a9763cc
- 0xfffffff00a975b58: mov w9, #0x979
+ 0xfffffff00a9b6938: mov w9, #0x958
```
##### `0xfffffff00a97611c` → `0xfffffff00a9b6db8` (12 → 12 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid result returned from setupUseCase" @%s')
```diff
  0xfffffff00a976134: add x8, x8, #0x235
- 0xfffffff00a976138: mov w9, #0x6b6
+ 0xfffffff00a9b6dd4: mov w9, #0x695
```
##### `0xfffffff00a97614c` → `0xfffffff00a9b6de8` (12 → 12 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid result returned from suspend" @%s:%d')
```diff
  0xfffffff00a976164: add x8, x8, #0x235
- 0xfffffff00a976168: mov w9, #0x5e8
+ 0xfffffff00a9b6e04: mov w9, #0x5c7
```
##### `0xfffffff00a97617c` → `0xfffffff00a9b6e18` (12 → 12 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid result returned from resume" @%s:%d')
```diff
  0xfffffff00a976194: add x8, x8, #0x235
- 0xfffffff00a976198: mov w9, #0x52e
+ 0xfffffff00a9b6e34: mov w9, #0x50d
```
##### `0xfffffff00a9761ac` → `0xfffffff00a9b6e48` (7 → 7 instrs)
```diff
  0xfffffff00a9761bc: add x29, sp, #0x20
- 0xfffffff00a9761c0: mov w8, #0x7e9
+ 0xfffffff00a9b6e5c: mov w8, #0x7c8
```
##### `0xfffffff00a9761c8` → `0xfffffff00a9b6e64` (7 → 7 instrs)
```diff
  0xfffffff00a9761d8: add x29, sp, #0x20
- 0xfffffff00a9761dc: mov w8, #0x7e8
+ 0xfffffff00a9b6e78: mov w8, #0x7c7
```
##### `0xfffffff00a9761e4` → `0xfffffff00a9b6e80` (13 → 13 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_ASSERT: " "(server->resume != ((void*)0)) && \\"implement')
```diff
  0xfffffff00a9761f4: add x29, sp, #0x20
- 0xfffffff00a9761f8: mov w8, #0x7e4
+ 0xfffffff00a9b6e94: mov w8, #0x7c3
```
##### `0xfffffff00a976218` → `0xfffffff00a9b6eb4` (7 → 7 instrs)
```diff
  0xfffffff00a976228: add x29, sp, #0x20
- 0xfffffff00a97622c: mov w8, #0x7da
+ 0xfffffff00a9b6ec8: mov w8, #0x7b9
```
##### `0xfffffff00a976234` → `0xfffffff00a9b6ed0` (7 → 7 instrs)
```diff
  0xfffffff00a976244: add x29, sp, #0x20
- 0xfffffff00a976248: mov w8, #0x7d9
+ 0xfffffff00a9b6ee4: mov w8, #0x7b8
```
##### `0xfffffff00a976250` → `0xfffffff00a9b6eec` (13 → 13 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_ASSERT: " "(server->suspend != ((void*)0)) && \\"implemen')
```diff
  0xfffffff00a976260: add x29, sp, #0x20
- 0xfffffff00a976264: mov w8, #0x7d5
+ 0xfffffff00a9b6f00: mov w8, #0x7b4
```
##### `0xfffffff00a976284` → `0xfffffff00a9b6f20` (7 → 7 instrs)
```diff
  0xfffffff00a976294: add x29, sp, #0x20
- 0xfffffff00a976298: mov w8, #0x7cb
+ 0xfffffff00a9b6f34: mov w8, #0x7aa
```
##### `0xfffffff00a9762a0` → `0xfffffff00a9b6f3c` (7 → 7 instrs)
```diff
  0xfffffff00a9762b0: add x29, sp, #0x20
- 0xfffffff00a9762b4: mov w8, #0x7ca
+ 0xfffffff00a9b6f50: mov w8, #0x7a9
```
##### `0xfffffff00a9762bc` → `0xfffffff00a9b6f58` (13 → 13 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_ASSERT: " "(server->setupusecase != ((void*)0)) && \\"imp')
```diff
  0xfffffff00a9762cc: add x29, sp, #0x20
- 0xfffffff00a9762d0: mov w8, #0x7c6
+ 0xfffffff00a9b6f6c: mov w8, #0x7a5
```
##### `0xfffffff00a9762f0` → `0xfffffff00a9b6f8c` (8 → 8 instrs)
```diff
  0xfffffff00a976304: ldr w8, [x0]
- 0xfffffff00a976308: mov w9, #0x3fc
+ 0xfffffff00a9b6fa4: mov w9, #0x3e7
```
##### `0xfffffff00a976310` → `0xfffffff00a9b6fac` (14 → 14 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "unrecognized selector: %llu" @%s:%d')
```diff
  0xfffffff00a976324: ldr x8, [x0]
- 0xfffffff00a976328: mov w9, #0x7ed
+ 0xfffffff00a9b6fc4: mov w9, #0x7cc
```
##### `0xfffffff00a976348` → `0xfffffff00a9b6fe4` (11 → 11 instrs — refs: 'SharedDARTMapperService_C.c', 'setupUseCase')
```diff
  0xfffffff00a976358: add x29, sp, #0x20
- 0xfffffff00a97635c: mov w8, #0x683
+ 0xfffffff00a9b6ff8: mov w8, #0x662
```
##### `0xfffffff00a976374` → `0xfffffff00a9b7010` (11 → 11 instrs — refs: 'SharedDARTMapperService_C.c', 'suspend')
```diff
  0xfffffff00a976384: add x29, sp, #0x20
- 0xfffffff00a976388: mov w8, #0x5bd
+ 0xfffffff00a9b7024: mov w8, #0x59c
```
##### `0xfffffff00a9763a0` → `0xfffffff00a9b703c` (11 → 11 instrs — refs: 'SharedDARTMapperService_C.c', 'resume')
```diff
  0xfffffff00a9763b0: add x29, sp, #0x20
- 0xfffffff00a9763b4: mov w8, #0x503
+ 0xfffffff00a9b7050: mov w8, #0x4e2
```
##### `0xfffffff00a9763cc` → `0xfffffff00a9b7068` (8 → 8 instrs)
```diff
  0xfffffff00a9763e0: ldr w8, [x0]
- 0xfffffff00a9763e4: mov w9, #0x93a
+ 0xfffffff00a9b7080: mov w9, #0x919
```
##### `0xfffffff00a9763ec` → `0xfffffff00a9b7088` (8 → 8 instrs)
```diff
  0xfffffff00a976400: ldrb w8, [x0]
- 0xfffffff00a976404: mov w9, #0x8ed
+ 0xfffffff00a9b70a0: mov w9, #0x8cc
```
##### `0xfffffff00a97640c` → `0xfffffff00a9b70a8` (8 → 8 instrs)
```diff
  0xfffffff00a976420: ldr w8, [x0]
- 0xfffffff00a976424: mov w9, #0x88a
+ 0xfffffff00a9b70c0: mov w9, #0x869
```
##### `0xfffffff00a97642c` → `0xfffffff00a9b70c8` (8 → 8 instrs)
```diff
  0xfffffff00a976440: ldr w8, [x0]
- 0xfffffff00a976444: mov w9, #0xbd3
+ 0xfffffff00a9b70e0: mov w9, #0xba7
```
</details>

#### Removed Functions (1)

| Old VA | Instrs | Referenced Strings |
| :--- | ---: | :--- |
| `0xfffffff00a975b88` | `81` | — |

## `com.apple.driver.IODARTFamily` — ✅ UNCHANGED

- **Fileset VM**: `0xfffffff00797ce70` → `0xfffffff00798ace0`
- **Semantic Strings**: `227` → `227` (+0 / -0)

_Identical across strings, sections, and slide-normalized functions._
