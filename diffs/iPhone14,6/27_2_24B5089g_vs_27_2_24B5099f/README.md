# iPhone14,6: 27.2 beta 2 (24B5089g) → 27.2 beta 3 (24B5099f)

## Inputs

- **From:** `iPhone14,6_27.2_24B5089g_Restore.ipsw` (`2026-09-21`)
- **To:** `iPhone14,6_27.2_24B5099f_Restore.ipsw` (`2026-10-05`)

## High-Level Summary

| Component | Status | Summary | Report |
| :--- | :--- | :--- | :--- |
| **SPTM** | `changed` | 95 fnΔ, +16/-3 str | [SPTM.md](SPTM.md) |
| **DART** | `changed` | 1 kextΔ, 1 fnΔ | [DART.md](DART.md) |

## Key Highlights

- **SPTM DART / IOMMU / UAT / SART added (13):** `%s: Failed to verify TLBI`, `%s: The GMMU TLBI verification register should be 8B-aligned`, `%s: UAT Dekker gate acquisition timed out after %llu ns (spun for %llu`, `%s: UAT Dekker lock acquisition timed out after %llu ns (spun for %llu`, `%s: dart %p (%s:%u): relaxed_rw_protections and allow_pte_remap are no`
- **SPTM `__text`:** 93 changed, 2 added, 0 removed functions.
- **DART `com.apple.driver.AppleT8110DART`:** 1 changed / +0 / -0 functions; +0 / -0 semantic strings.

## Artifacts

- [SPTM High-Level Diff](SPTM.md)
- [DART High-Level Diff](DART.md)
- [Machine-Readable Summary](summary.json)
