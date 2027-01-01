# iPhone19,7: 27.0.1 (24A446) → 27.2 (24B119)

## Inputs

- **From:** `iPhone19,7_27.0.1_24A446_Restore.ipsw` (`2026-09-28`)
- **To:** `iPhone19,2,iPhone19,3,iPhone19,7_27.2_24B119_Restore.ipsw` (`2026-10-26`)

## High-Level Summary

| Component | Status | Summary | Report |
| :--- | :--- | :--- | :--- |
| **SPTM** | `changed` | 203 fnΔ, +30/-4 str | [SPTM.md](SPTM.md) |
| **DART** | `changed` | 3 kextΔ, 401 fnΔ | [DART.md](DART.md) |

## Key Highlights

- **SPTM Violations added (2):** `VIOLATION_NVME_ILLEGAL_HIBERNATION_QUEUE_LATCH`, `VIOLATION_T8110_DART_UNGANG_GAPF_RACE`
- **SPTM DART / IOMMU / UAT / SART added (18):** `%s(%s:%d) - fte(%p), new_type(%s), page_flags(%u), read_refcnt(%d) iom`, `%s: %s: iommu_read_refcnt (0x%hhx) > read_refcnt(0x%x) for FTE %p`, `%s: Failed to verify TLBI`, `%s: The GMMU TLBI verification register should be 8B-aligned`, `%s: UAT Dekker gate acquisition timed out after %llu ns (spun for %llu`
- **SPTM `__text`:** 200 changed, 3 added, 0 removed functions.
- **DART `com.apple.driver.AppleT8110DART`:** 115 changed / +3 / -0 functions; +1 / -1 semantic strings.
- **DART `com.apple.driver.AudioSharedDARTMapperProxy`:** 59 changed / +0 / -0 functions; +0 / -0 semantic strings.
- **DART `com.apple.driver.IODARTFamily`:** 222 changed / +1 / -1 functions; +0 / -0 semantic strings.

## Artifacts

- [SPTM High-Level Diff](SPTM.md)
- [DART High-Level Diff](DART.md)
- [Machine-Readable Summary](summary.json)
