# iPhone17,5: 27.2 (24B119) → 27.3 beta (24C5037i)

## Inputs

- **From:** `iPhone17,5_27.2_24B119_Restore.ipsw` (`2026-10-26`)
- **To:** `iPhone17,5_27.3_24C5037i_Restore.ipsw` (`2026-11-03`)

## High-Level Summary

| Component | Status | Summary | Report |
| :--- | :--- | :--- | :--- |
| **SPTM** | `changed` | 134 fnΔ, +9/-2 str | [SPTM.md](SPTM.md) |
| **DART** | `changed` | 2 kextΔ, 2 fnΔ | [DART.md](DART.md) |

## Key Highlights

- **SPTM DART / IOMMU / UAT / SART removed (1):** `%s: dart %p (%s:%u): SID %u leaf page table flags present in level %hh`
- **SPTM `__text`:** 132 changed, 2 added, 0 removed functions.
- **DART `com.apple.driver.AppleT8110DART`:** 1 changed / +0 / -0 functions; +0 / -0 semantic strings.
- **DART `com.apple.driver.AudioSharedDARTMapperProxy`:** 1 changed / +0 / -0 functions; +0 / -0 semantic strings.

## Artifacts

- [SPTM High-Level Diff](SPTM.md)
- [DART High-Level Diff](DART.md)
- [Machine-Readable Summary](summary.json)
