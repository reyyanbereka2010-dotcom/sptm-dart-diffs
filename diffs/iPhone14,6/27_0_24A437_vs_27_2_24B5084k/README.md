# iPhone14,6: 27.0 (24A437) → 27.2 beta (24B5084k)

## Inputs

- **From:** `iPhone14,6_27.0_24A437_Restore.ipsw` (`2026-09-14`)
- **To:** `iPhone14,6_27.2_24B5084k_Restore.ipsw` (`2026-09-16`)

## High-Level Summary

| Component | Status | Summary | Report |
| :--- | :--- | :--- | :--- |
| **SPTM** | `changed` | 105 fnΔ, +11/-2 str | [SPTM.md](SPTM.md) |
| **DART** | `changed` | 1 kextΔ, 84 fnΔ | [DART.md](DART.md) |

## Key Highlights

- **SPTM Violations added (1):** `VIOLATION_NVME_ILLEGAL_HIBERNATION_QUEUE_LATCH`
- **SPTM DART / IOMMU / UAT / SART added (2):** `%s(%s:%d) - fte(%p), new_type(%s), page_flags(%u), read_refcnt(%d) iom`, `%s: %s: iommu_read_refcnt (0x%hhx) > read_refcnt(0x%x) for FTE %p`
- **SPTM `__text`:** 104 changed, 1 added, 0 removed functions.
- **DART `com.apple.driver.AppleT8110DART`:** 82 changed / +2 / -0 functions; +0 / -0 semantic strings.

## Artifacts

- [SPTM High-Level Diff](SPTM.md)
- [DART High-Level Diff](DART.md)
- [Machine-Readable Summary](summary.json)
