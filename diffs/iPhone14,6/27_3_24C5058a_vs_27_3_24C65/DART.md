# DART High-Level Diff: 27.3 beta 3 (24C5058a) → 27.3 RC (24C65)

## Kext Overview

| Kext | Status | Functions (Old → New) | Changed / Added / Removed | Strings (+/-) |
| :--- | :--- | :---: | :---: | :---: |
| `com.apple.driver.AppleT8110DART` | `changed` | `172 → 172` | `1 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.IODARTFamily` | `unchanged` | `398 → 398` | `0 / +0 / -0` | `+0 / -0` |

## `com.apple.driver.AppleT8110DART` — 🔄 CHANGED

- **Fileset VM**: `0xfffffff007756c70` → `0xfffffff007752750`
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
| `0xfffffff009406264` | `0xfffffff009400784` | `416 → 416` | `1` | `SMMU`, `DART`, ` after shutdown`, `_fatalException`, +28 more |

<details>
<summary><i>View normalized instruction diffs (top 1 of 1)</i></summary>

##### `0xfffffff009406264` → `0xfffffff009400784` (416 → 416 instrs — refs: 'SMMU', 'DART', ' after shutdown')
```diff
  0xfffffff0094065bc: ldrsw x16, [x17, x16, lsl #2]
- 0xfffffff0094065c0: adr x17, 0xfffffff0094065c0
+ 0xfffffff009400ae0: adr x17, 0xfffffff009400ae0
```
</details>

## `com.apple.driver.IODARTFamily` — ✅ UNCHANGED

- **Fileset VM**: `0xfffffff0078344f0` → `0xfffffff00782ffd0`
- **Semantic Strings**: `227` → `227` (+0 / -0)

_Identical across strings, sections, and slide-normalized functions._
