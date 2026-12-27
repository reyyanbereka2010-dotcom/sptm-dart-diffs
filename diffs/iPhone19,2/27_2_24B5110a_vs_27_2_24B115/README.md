# iPhone19,2: 27.2 beta 4 (24B5110a) → 27.2 RC (24B115)

## Inputs

- **From:** `iPhone19,2,iPhone19,3,iPhone19,7_27.2_24B5110a_Restore.ipsw` (`2026-10-13`)
- **To:** `iPhone19,2,iPhone19,3,iPhone19,7_27.2_24B115_Restore.ipsw` (`2026-10-19`)

## High-Level Summary

| Component | Status | Summary | Report |
| :--- | :--- | :--- | :--- |
| **SPTM** | `changed` | 52 fnΔ, +4/-1 str | [SPTM.md](SPTM.md) |
| **DART** | `changed` | 3 kextΔ, 359 fnΔ | [DART.md](DART.md) |

## Key Highlights

- **SPTM DART / IOMMU / UAT / SART added (3):** `%s: dart %p (%s:%u): Inconsistent unganged clock protection configurat`, `(&dart_gapf_ungang_map[state->gapf_ungang_map_index].lock)`, `sptm_t8110dart_skip_disable_clock_protection_write`
- **SPTM `__text`:** 52 changed, 0 added, 0 removed functions.
- **DART `com.apple.driver.AppleT8110DART`:** 85 changed / +1 / -0 functions; +1 / -1 semantic strings.
- **DART `com.apple.driver.AudioSharedDARTMapperProxy`:** 59 changed / +0 / -0 functions; +0 / -0 semantic strings.
- **DART `com.apple.driver.IODARTFamily`:** 214 changed / +0 / -0 functions; +0 / -0 semantic strings.

## Artifacts

- [SPTM High-Level Diff](SPTM.md)
- [DART High-Level Diff](DART.md)
- [Machine-Readable Summary](summary.json)
