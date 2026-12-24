# DART High-Level Diff: 27.3 beta 3 (24C5058a) → 27.3 RC (24C65)

## Kext Overview

| Kext | Status | Functions (Old → New) | Changed / Added / Removed | Strings (+/-) |
| :--- | :--- | :---: | :---: | :---: |
| `com.apple.driver.AppleT8110DART` | `changed` | `172 → 172` | `1 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.AudioSharedDARTMapperProxy` | `changed` | `157 → 157` | `1 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.IODARTFamily` | `unchanged` | `398 → 398` | `0 / +0 / -0` | `+0 / -0` |

## `com.apple.driver.AppleT8110DART` — 🔄 CHANGED

- **Fileset VM**: `0xfffffff0077b14e0` → `0xfffffff0077acfc0`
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
| `0xfffffff009802e94` | `0xfffffff0097fd3b4` | `416 → 416` | `1` | `SMMU`, `DART`, ` after shutdown`, `_fatalException`, +28 more |

<details>
<summary><i>View normalized instruction diffs (top 1 of 1)</i></summary>

##### `0xfffffff009802e94` → `0xfffffff0097fd3b4` (416 → 416 instrs — refs: 'SMMU', 'DART', ' after shutdown')
```diff
  0xfffffff0098031ec: ldrsw x16, [x17, x16, lsl #2]
- 0xfffffff0098031f0: adr x17, 0xfffffff0098031f0
+ 0xfffffff0097fd710: adr x17, 0xfffffff0097fd710
```
</details>

## `com.apple.driver.AudioSharedDARTMapperProxy` — 🔄 CHANGED

- **Fileset VM**: `0xfffffff007d70d40` → `0xfffffff007d6b860`
- **Semantic Strings**: `32` → `32` (+0 / -0)

### Section Deltas

| Section | Old Size | New Size | Delta |
| :--- | ---: | ---: | ---: |
| `__TEXT.__const` | `0x20` (32) | `0x20` (32) | `0` |
| `__TEXT.__cstring` | `0x8e9` (2281) | `0x8e9` (2281) | `0` |
| `__TEXT.__os_log` | `0xf8` (248) | `0xf8` (248) | `0` |
| `__TEXT_EXEC.__text` | `0x5b98` (23448) | `0x5b98` (23448) | `0` |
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

- **Functions**: `157` → `157` (`identical=156`, `changed=1`, `added=0`, `removed=0`)

#### Changed Functions

| Old VA | New VA | Instrs (Old → New) | Changed Ops | Referenced Strings |
| :--- | :--- | :---: | ---: | :--- |
| `0xfffffff00a9b7c2c` | `0xfffffff00a9b212c` | `7 → 7` | `1` | `/Library/Caches/com.apple.xbs/FC30A6DA-7908-478A-BB11-968B807056…`, `/Library/Caches/com.apple.xbs/2EA5A346-17C9-47F9-B75D-F9CBAF3409…` |

<details>
<summary><i>View normalized instruction diffs (top 1 of 1)</i></summary>

##### `0xfffffff00a9b7c2c` → `0xfffffff00a9b212c` (7 → 7 instrs — refs: '/Library/Caches/com.apple.xbs/FC30A6DA-7908-478A-BB11-968B80', '/Library/Caches/com.apple.xbs/2EA5A346-17C9-47F9-B75D-F9CBAF')
```diff
  0xfffffff00a9b7c30: adrp x8, 0xfffffff007d71000
- 0xfffffff00a9b7c34: add x8, x8, #0x43a
+ 0xfffffff00a9b2134: add x8, x8, #0xf5a
```
</details>

## `com.apple.driver.IODARTFamily` — ✅ UNCHANGED

- **Fileset VM**: `0xfffffff00798f200` → `0xfffffff00798ace0`
- **Semantic Strings**: `227` → `227` (+0 / -0)

_Identical across strings, sections, and slide-normalized functions._
