# iPhone14,6: 27.2 (24B119) → 27.3 beta (24C5037i)

## Inputs

- **From:** `iPhone14,6_27.2_24B119_Restore.ipsw` (`2026-10-26`)
- **To:** `iPhone14,6_27.3_24C5037i_Restore.ipsw` (`2026-11-03`)

## High-Level Summary

| Component | Status | Summary | Report |
| :--- | :--- | :--- | :--- |
| **SPTM** | `changed` | 119 fnΔ, +9/-2 str | [SPTM.md](SPTM.md) |
| **DART** | `changed` | 1 kextΔ, 1 fnΔ | [DART.md](DART.md) |

## Key Highlights

- **SPTM DART / IOMMU / UAT / SART removed (1):** `%s: dart %p (%s:%u): SID %u leaf page table flags present in level %hh`
- **SPTM `__text`:** 117 changed, 2 added, 0 removed functions.
- **DART `com.apple.driver.AppleT8110DART`:** 1 changed / +0 / -0 functions; +0 / -0 semantic strings.

## Artifacts

- [SPTM High-Level Diff](SPTM.md)
- [DART High-Level Diff](DART.md)
- [Machine-Readable Summary](summary.json)
