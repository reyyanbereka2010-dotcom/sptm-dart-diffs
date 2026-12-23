# iPhone17,5: 27.2 beta (24B5084k) → 27.2 beta 2 (24B5089g)

## Inputs

- **From:** `iPhone17,5_27.2_24B5084k_Restore.ipsw` (`2026-09-16`)
- **To:** `iPhone17,5_27.2_24B5089g_Restore.ipsw` (`2026-09-21`)

## High-Level Summary

| Component | Status | Summary | Report |
| :--- | :--- | :--- | :--- |
| **SPTM** | `changed` | 102 fnΔ, +2/-1 str | [SPTM.md](SPTM.md) |
| **DART** | `changed` | 3 kextΔ, 39 fnΔ | [DART.md](DART.md) |

## Key Highlights

- **SPTM Violations added (1):** `VIOLATION_T8110_DART_UNGANG_GAPF_RACE`
- **SPTM `__text`:** 102 changed, 0 added, 0 removed functions.
- **DART `com.apple.driver.AppleT8110DART`:** 1 changed / +0 / -0 functions; +0 / -0 semantic strings.
- **DART `com.apple.driver.AudioSharedDARTMapperProxy`:** 1 changed / +0 / -0 functions; +0 / -0 semantic strings.
- **DART `com.apple.driver.IODARTFamily`:** 35 changed / +1 / -1 functions; +0 / -0 semantic strings.

## Artifacts

- [SPTM High-Level Diff](SPTM.md)
- [DART High-Level Diff](DART.md)
- [Machine-Readable Summary](summary.json)
