# iPhone19,7: 27.2 (24B119) → 27.3 beta (24C5037i)

## Inputs

- **From:** `iPhone19,2,iPhone19,3,iPhone19,7_27.2_24B119_Restore.ipsw` (`2026-10-26`)
- **To:** `iPhone19,2,iPhone19,3,iPhone19,7_27.3_24C5037i_Restore.ipsw` (`2026-11-03`)

## High-Level Summary

| Component | Status | Summary | Report |
| :--- | :--- | :--- | :--- |
| **SPTM** | `changed` | 186 fnΔ, +162/-264 str | [SPTM.md](SPTM.md) |
| **DART** | `changed` | 2 kextΔ, 273 fnΔ | [DART.md](DART.md) |

## Key Highlights

- **SPTM Violations added (40):** `VIOLATION_GEN3_DART_FREE_TABLE_IN_USE`, `VIOLATION_GEN3_DART_INVALID_ADDRESS`, `VIOLATION_GEN3_DART_INVALID_DART_ID`, `VIOLATION_GEN3_DART_INVALID_DART_INSTANCE`, `VIOLATION_GEN3_DART_INVALID_DVA`
- **SPTM Violations removed (41):** `VIOLATION_T8110_DART_FREE_TABLE_IN_USE`, `VIOLATION_T8110_DART_INVALID_ADDRESS`, `VIOLATION_T8110_DART_INVALID_DART_ID`, `VIOLATION_T8110_DART_INVALID_DART_INSTANCE`, `VIOLATION_T8110_DART_INVALID_DVA`
- **SPTM DART / IOMMU / UAT / SART added (113):** `%s: dart %p (%s:%u): Cannot put SID %d in bypass because this DART has`, `%s: dart %p (%s:%u): DART instance %u: Attempt to modify APF locked re`, `%s: dart %p (%s:%u): DART instance %u: Attempt to modify locked reg at`, `%s: dart %p (%s:%u): DART instance %u: HW reported num_sids %u exceeds`, `%s: dart %p (%s:%u): DART instance %u: Inconsistent hardware definitio`
- **SPTM DART / IOMMU / UAT / SART removed (195):** `%s: dart %p (%s:%u): %hu: Per-SID vm-base/vm-size override not support`, `%s: dart %p (%s:%u): %s and %s are mutually exclusive`, `%s: dart %p (%s:%u): %s clock protection configuration`, `%s: dart %p (%s:%u): '%s' property not permitted`, `%s: dart %p (%s:%u): APF bypass and Dynamic SIDs are mutually exclusiv`
- **SPTM `__text`:** 86 changed, 45 added, 55 removed functions.
- **DART `com.apple.driver.AudioSharedDARTMapperProxy`:** 59 changed / +0 / -0 functions; +0 / -0 semantic strings.
- **DART `com.apple.driver.IODARTFamily`:** 214 changed / +0 / -0 functions; +0 / -0 semantic strings.

## Artifacts

- [SPTM High-Level Diff](SPTM.md)
- [DART High-Level Diff](DART.md)
- [Machine-Readable Summary](summary.json)
