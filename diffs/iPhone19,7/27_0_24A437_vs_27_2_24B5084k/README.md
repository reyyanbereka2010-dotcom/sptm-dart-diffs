# iPhone19,7: 27.0 (24A437) → 27.2 beta (24B5084k)

## Inputs

- **From:** `iPhone19,7_27.0_24A437_Restore.ipsw` (`2026-09-14`)
- **To:** `iPhone19,2,iPhone19,3,iPhone19,7_27.2_24B5084k_Restore.ipsw` (`2026-09-16`)

## High-Level Summary

| Component | Status | Summary | Report |
| :--- | :--- | :--- | :--- |
| **SPTM** | `changed` | 112 fnΔ, +11/-2 str | [SPTM.md](SPTM.md) |
| **DART** | `changed` | 3 kextΔ, 388 fnΔ | [DART.md](DART.md) |

## Key Highlights

- **SPTM Violations added (1):** `VIOLATION_NVME_ILLEGAL_HIBERNATION_QUEUE_LATCH`
- **SPTM DART / IOMMU / UAT / SART added (2):** `%s(%s:%d) - fte(%p), new_type(%s), page_flags(%u), read_refcnt(%d) iom`, `%s: %s: iommu_read_refcnt (0x%hhx) > read_refcnt(0x%x) for FTE %p`
- **SPTM `__text`:** 111 changed, 1 added, 0 removed functions.
- **DART `com.apple.driver.AppleT8110DART`:** 113 changed / +2 / -0 functions; +0 / -0 semantic strings.
- **DART `com.apple.driver.AudioSharedDARTMapperProxy`:** 59 changed / +0 / -0 functions; +0 / -0 semantic strings.
- **DART `com.apple.driver.IODARTFamily`:** 214 changed / +0 / -0 functions; +0 / -0 semantic strings.

## Artifacts

- [SPTM High-Level Diff](SPTM.md)
- [DART High-Level Diff](DART.md)
- [Machine-Readable Summary](summary.json)
