# DART High-Level Diff: 27.2 beta 3 (24B5099f) → 27.2 beta 4 (24B5110a)

## Kext Overview

| Kext | Status | Functions (Old → New) | Changed / Added / Removed | Strings (+/-) |
| :--- | :--- | :---: | :---: | :---: |
| `com.apple.driver.AppleT8110DART` | `changed` | `171 → 171` | `1 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.AudioSharedDARTMapperProxy` | `changed` | `158 → 158` | `1 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.IODARTFamily` | `unchanged` | `398 → 398` | `0 / +0 / -0` | `+0 / -0` |

## `com.apple.driver.AppleT8110DART` — 🔄 CHANGED

- **Fileset VM**: `0xfffffff0077a3800` → `0xfffffff0077a3cc0`
- **Semantic Strings**: `235` → `235` (+0 / -0)

### Section Deltas

| Section | Old Size | New Size | Delta |
| :--- | ---: | ---: | ---: |
| `__TEXT.__const` | `0x60` (96) | `0x60` (96) | `0` |
| `__TEXT.__cstring` | `0x2961` (10593) | `0x2961` (10593) | `0` |
| `__TEXT_EXEC.__text` | `0xfff8` (65528) | `0xfff8` (65528) | `0` |
| `__TEXT_EXEC.__auth_stubs` | `0x320` (800) | `0x320` (800) | `0` |
| `__DATA.__data` | `0xc8` (200) | `0xc8` (200) | `0` |
| `__DATA.__common` | `0x38` (56) | `0x38` (56) | `0` |
| `__DATA.__bss` | `0x8` (8) | `0x8` (8) | `0` |
| `__DATA_CONST.__mod_init_func` | `0x8` (8) | `0x8` (8) | `0` |
| `__DATA_CONST.__mod_term_func` | `0x8` (8) | `0x8` (8) | `0` |
| `__DATA_CONST.__const` | `0x790` (1936) | `0x790` (1936) | `0` |
| `__DATA_CONST.__kalloc_type` | `0x2c0` (704) | `0x2c0` (704) | `0` |
| `__DATA_CONST.__kalloc_var` | `0x410` (1040) | `0x410` (1040) | `0` |
| `__DATA_CONST.__auth_got` | `0x190` (400) | `0x190` (400) | `0` |
| `__DATA_CONST.__got` | `0x40` (64) | `0x40` (64) | `0` |

### String Deltas

_No semantic string changes._
### Function Diff

- **Functions**: `171` → `171` (`identical=170`, `changed=1`, `added=0`, `removed=0`)

#### Changed Functions

| Old VA | New VA | Instrs (Old → New) | Changed Ops | Referenced Strings |
| :--- | :--- | :---: | ---: | :--- |
| `0xfffffff0097ca03c` | `0xfffffff0097cc25c` | `416 → 416` | `1` | `SMMU`, `DART`, ` after shutdown`, `_fatalException`, +28 more |

<details>
<summary><i>View normalized instruction diffs (top 1 of 1)</i></summary>

##### `0xfffffff0097ca03c` → `0xfffffff0097cc25c` (416 → 416 instrs — refs: 'SMMU', 'DART', ' after shutdown')
```diff
  0xfffffff0097ca394: ldrsw x16, [x17, x16, lsl #2]
- 0xfffffff0097ca398: adr x17, 0xfffffff0097ca398
+ 0xfffffff0097cc5b8: adr x17, 0xfffffff0097cc5b8
```
</details>

## `com.apple.driver.AudioSharedDARTMapperProxy` — 🔄 CHANGED

- **Fileset VM**: `0xfffffff007d5e7b0` → `0xfffffff007d5ed90`
- **Semantic Strings**: `32` → `32` (+0 / -0)

### Section Deltas

| Section | Old Size | New Size | Delta |
| :--- | ---: | ---: | ---: |
| `__TEXT.__const` | `0x20` (32) | `0x20` (32) | `0` |
| `__TEXT.__cstring` | `0x8e9` (2281) | `0x8e9` (2281) | `0` |
| `__TEXT.__os_log` | `0xf8` (248) | `0xf8` (248) | `0` |
| `__TEXT_EXEC.__text` | `0x5bbc` (23484) | `0x5bbc` (23484) | `0` |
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

- **Functions**: `158` → `158` (`identical=157`, `changed=1`, `added=0`, `removed=0`)

#### Changed Functions

| Old VA | New VA | Instrs (Old → New) | Changed Ops | Referenced Strings |
| :--- | :--- | :---: | ---: | :--- |
| `0xfffffff00a97856c` | `0xfffffff00a97aa0c` | `7 → 7` | `1` | `/Library/Caches/com.apple.xbs/9DD2EDF3-46B9-4C98-9D11-A0FF7DA020…`, `/Library/Caches/com.apple.xbs/58AF0CA6-0167-4385-9E06-3D71E2FB31…` |

<details>
<summary><i>View normalized instruction diffs (top 1 of 1)</i></summary>

##### `0xfffffff00a97856c` → `0xfffffff00a97aa0c` (7 → 7 instrs — refs: '/Library/Caches/com.apple.xbs/9DD2EDF3-46B9-4C98-9D11-A0FF7D', '/Library/Caches/com.apple.xbs/58AF0CA6-0167-4385-9E06-3D71E2')
```diff
  0xfffffff00a978570: adrp x8, 0xfffffff007d5e000
- 0xfffffff00a978574: add x8, x8, #0xeaa
+ 0xfffffff00a97aa14: add x8, x8, #0x48a
```
</details>

## `com.apple.driver.IODARTFamily` — ✅ UNCHANGED

- **Fileset VM**: `0xfffffff007980e60` → `0xfffffff007981320`
- **Semantic Strings**: `227` → `227` (+0 / -0)

_Identical across strings, sections, and slide-normalized functions._
