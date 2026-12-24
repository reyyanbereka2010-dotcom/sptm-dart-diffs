# DART High-Level Diff: 27.0 (24A437) → 27.2 beta (24B5084k)

## Kext Overview

| Kext | Status | Functions (Old → New) | Changed / Added / Removed | Strings (+/-) |
| :--- | :--- | :---: | :---: | :---: |
| `com.apple.driver.AppleT8110DART` | `changed` | `169 → 171` | `82 / +2 / -0` | `+0 / -0` |
| `com.apple.driver.IODARTFamily` | `unchanged` | `398 → 398` | `0 / +0 / -0` | `+0 / -0` |

## `com.apple.driver.AppleT8110DART` — 🔄 CHANGED

- **Fileset VM**: `0xfffffff00773f050` → `0xfffffff007758f40`
- **Semantic Strings**: `235` → `235` (+0 / -0)

### Section Deltas

| Section | Old Size | New Size | Delta |
| :--- | ---: | ---: | ---: |
| `__TEXT.__const` | `0x60` (96) | `0x60` (96) | `0` |
| `__TEXT.__cstring` | `0x2961` (10593) | `0x2961` (10593) | `0` |
| `__TEXT_EXEC.__text` | `0xffc0` (65472) | `0xfff8` (65528) | `+56` |
| `__TEXT_EXEC.__auth_stubs` | `0x320` (800) | `0x320` (800) | `0` |
| `__DATA.__data` | `0xc8` (200) | `0xc8` (200) | `0` |
| `__DATA.__common` | `0x38` (56) | `0x38` (56) | `0` |
| `__DATA.__bss` | `0x8` (8) | `0x8` (8) | `0` |
| `__DATA_CONST.__mod_init_func` | `0x8` (8) | `0x8` (8) | `0` |
| `__DATA_CONST.__mod_term_func` | `0x8` (8) | `0x8` (8) | `0` |
| `__DATA_CONST.__const` | `0x790` (1936) | `0x790` (1936) | `0` |
| `__DATA_CONST.__kalloc_type` | `0x2c0` (704) | `0x2c0` (704) | `0` |
| `__DATA_CONST.__kalloc_var` | `0x410` (1040) | `0x410` (1040) | `0` |
| `__DATA_CONST.__auth_got` | `0x190` (400) | `0x190` (400) | `0` |
| `__DATA_CONST.__got` | `0x40` (64) | `0x40` (64) | `0` |

### String Deltas

_No semantic string changes._
### Function Diff

- **Functions**: `169` → `171` (`identical=87`, `changed=82`, `added=2`, `removed=0`)

#### Changed Functions

| Old VA | New VA | Instrs (Old → New) | Changed Ops | Referenced Strings |
| :--- | :--- | :---: | ---: | :--- |
| `0xfffffff00938df80` | `0xfffffff009445900` | `1094 → 1094` | `14` | `sids`, `bypass`, `bypass-address`, `pio-granularity`, +53 more |
| `0xfffffff00938f098` | `0xfffffff009446a18` | `1457 → 1457` | `14` | `protection-granularity`, `vm-size`, `vm-base`, `vm-alignment`, +23 more |
| `0xfffffff009390be8` | `0xfffffff009448568` | `633 → 633` | `14` | `dual-vc-llt-workaround-%d`, `filter-data-instance-%d`, `dapf-instance-%d`, `allow-dram-apf-slices-%d`, +7 more |
| `0xfffffff00938d528` | `0xfffffff009444ea8` | `662 → 662` | `10` | `start`, `AppleT8110DART`, `(%s) %s::%s: Full state capture log option ignored -- requires l…`, `dart-id`, +8 more |
| `0xfffffff009391ab0` | `0xfffffff009449430` | `256 → 256` | `10` | `_prepareForPowerDown`, `AppleT8110DART`, `(%s) %s::%s: TLIMITs clamped. Client reset required!\n`, `/AppleT8110DART.h`, +4 more |
| `0xfffffff00939357c` | `0xfffffff00944aefc` | `177 → 177` | `8` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffff009396ffc` | `0xfffffff00944e97c` | `340 → 340` | `8` | `AppleT8110DART.cpp`, `no `, `"%s (%p): Secondary exception DART instance %u %sSID %d" @%s:%d`, `_secondaryException`, +9 more |
| `0xfffffff00939af88` | `0xfffffff009452908` | `230 → 230` | `8` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleT8110DART.cpp` |
| `0xfffffff009393840` | `0xfffffff00944b1c0` | `189 → 189` | `6` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `(%s) %s:%u: VERIFY failed`, +2 more |
| `0xfffffff0093946b8` | `0xfffffff00944c038` | `216 → 216` | `6` | `AppleT8110DART.cpp`, `"%s (%p): Segment table changed: md %p page %#x segmentRefs[%#ll…`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffff0093928d0` | `0xfffffff00944a250` | `109 → 109` | `5` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `"%s: failed to create dynamic SID %u for mapper %p: 0x%x" @%s:%d` |
| `0xfffffff0093932d8` | `0xfffffff00944ac58` | `144 → 144` | `5` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffff0093944c4` | `0xfffffff00944be44` | `125 → 125` | `5` | `/AppleT8110DART.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff00939552c` | `0xfffffff00944ceac` | `416 → 416` | `5` | `SMMU`, `DART`, ` after shutdown`, `_fatalException`, +28 more |
| `0xfffffff009398218` | `0xfffffff00944fb98` | `178 → 178` | `5` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleT8110DART.cpp` |
| `0xfffffff00939c07c` | `0xfffffff009453a34` | `110 → 110` | `5` | `AppleT8110DART.cpp`, `"%s (%p): Instance %d SID %d TTBR (0x%08x) is not valid" @%s:%d`, `"%s (%p): Instance %d SID %d TTBR (0x%08x) PA 0x%016llx != expec…`, `"%s (%p): Instance %d is not locked" @%s:%d`, +2 more |
| `0xfffffff0093923a0` | `0xfffffff009449d20` | `74 → 74` | `4` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009392a84` | `0xfffffff00944a404` | `140 → 140` | `4` | `AppleT8110DART.cpp`, `"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffff009393b34` | `0xfffffff00944b4b4` | `110 → 110` | `4` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffff009394fec` | `0xfffffff00944c96c` | `336 → 336` | `4` | `write`, `read`, ` after shutdown`, ` when unavailable`, +15 more |
| `0xfffffff009396090` | `0xfffffff00944da10` | `498 → 498` | `4` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `unknown`, +1 more |
| `0xfffffff00939075c` | `0xfffffff0094480dc` | `162 → 162` | `3` | `dart-tunables-instance-%d`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009390a58` | `0xfffffff0094483d8` | `100 → 100` | `3` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff0093917dc` | `0xfffffff00944915c` | `77 → 77` | `3` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff0093924c8` | `0xfffffff009449e48` | `168 → 168` | `3` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009394b64` | `0xfffffff00944c4e4` | `290 → 290` | `3` | `SMMU`, `DART`, ` after shutdown`, `_fatalExceptionPreGen2_2`, +26 more |
| `0xfffffff0093984e0` | `0xfffffff00944fe60` | `2709 → 2709` | `3` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff00939b320` | `0xfffffff009452ca0` | `101 → 101` | `3` | `AppleT8110DART.cpp`, `"%s[%d]: full bypass mode not supported and bypass-%d property d…`, `"%s[%d]: page size is incorrectly configured: config %#x actual …`, `"%s[%d]: access region protection is incorrectly configured: EDT…` |
| `0xfffffff00939b4b4` | `0xfffffff009452e34` | `112 → 112` | `3` | `_dartInitializeStateCapture`, `AppleT8110DART`, `(%s) %s::%s: DART state capture %p\n`, `/AppleT8110DART.cpp`, +1 more |
| `0xfffffff0093915cc` | `0xfffffff009448f4c` | `132 → 132` | `2` | `clock-protection-slice-index`, `dart-ungang-shared-ps`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009391ff4` | `0xfffffff009449974` | `90 → 90` | `2` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009392768` | `0xfffffff00944a0e8` | `90 → 90` | `2` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009392cb4` | `0xfffffff00944a634` | `43 → 43` | `2` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `"%s: Unsupported DART version %x" @%s:%d` |
| `0xfffffff009392e7c` | `0xfffffff00944a7fc` | `159 → 159` | `2` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009393f4c` | `0xfffffff00944b8cc` | `261 → 261` | `2` | `_interruptAction`, `AppleT8110DART`, `(%s) %s::%s: DART interrupt while dirty shutdown is in progress\…`, `(%s) %s::%s: Spurious DART/SMMU interrupt: interrupt index %d\n`, +2 more |
| `0xfffffff009395bac` | `0xfffffff00944d52c` | `250 → 250` | `2` | `read`, `write`, ` after shutdown`, ` when unavailable`, +11 more |
| `0xfffffff009396e4c` | `0xfffffff00944e7cc` | `54 → 54` | `2` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009396f24` | `0xfffffff00944e8a4` | `54 → 54` | `2` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009397df8` | `0xfffffff00944f778` | `159 → 159` | `2` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009398074` | `0xfffffff00944f9f4` | `105 → 105` | `2` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleT8110DART.cpp` |
| `0xfffffff00939b674` | `0xfffffff009452ff4` | `124 → 124` | `2` | `_smmuInitializeStateCapture`, `AppleT8110DART`, `(%s) %s::%s: SMMU state capture %p\n`, `/AppleT8110DART.cpp`, +1 more |
| `0xfffffff00939b92c` | `0xfffffff0094532e4` | `144 → 144` | `2` | `still`, `not`, `_gapfAssertState`, `AppleT8110DART`, +5 more |
| `0xfffffff00939c234` | `0xfffffff009453bec` | `67 → 67` | `2` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009390a24` | `0xfffffff0094483a4` | `13 → 13` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009392e00` | `0xfffffff00944a780` | `31 → 31` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff00939322c` | `0xfffffff00944abac` | `43 → 43` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009393e0c` | `0xfffffff00944b78c` | `80 → 80` | `1` | `%s-%d`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009394a20` | `0xfffffff00944c3a0` | `81 → 81` | `1` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009396018` | `0xfffffff00944d998` | `13 → 13` | `1` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009397ad8` | `0xfffffff00944f458` | `47 → 47` | `1` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009397c50` | `0xfffffff00944f5d0` | `102 → 102` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff00939bbb4` | `0xfffffff00945356c` | `13 → 13` | `1` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff00939c378` | `0xfffffff009453d30` | `122 → 122` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff00939c724` | `0xfffffff0094540dc` | `13 → 13` | `1` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff00939c7a0` | `0xfffffff009454158` | `13 → 13` | `1` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff00939c81c` | `0xfffffff0094541d4` | `13 → 13` | `1` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff00939cbe0` | `0xfffffff009454598` | `12 → 12` | `1` | `AppleT8110DART.cpp`, `PSWRDIS` |
| `0xfffffff00939cc10` | `0xfffffff0094545c8` | `12 → 12` | `1` | `AppleT8110DART.cpp`, `PIOGW` |
| `0xfffffff00939cc40` | `0xfffffff0094545f8` | `12 → 12` | `1` | `AppleT8110DART.cpp`, `GAPF` |
| `0xfffffff00939cc70` | `0xfffffff009454628` | `12 → 12` | `1` | `AppleT8110DART.cpp`, `DAPF` |
| … | … | … | … | _22 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 82)</i></summary>

##### `0xfffffff00938df80` → `0xfffffff009445900` (1094 → 1094 instrs — refs: 'sids', 'bypass', 'bypass-address')
```diff
  0xfffffff00938ef78: ldr x8, [x19, #0xc30]
- 0xfffffff00938ef7c: mov w9, #0x5df
+ 0xfffffff0094468fc: mov w9, #0x5f4
  0xfffffff00938ef84: ldr x8, [x19, #0xc30]
- 0xfffffff00938ef88: mov w9, #0x582
+ 0xfffffff009446908: mov w9, #0x597
  0xfffffff00938ef90: ldr x8, [x19, #0xc30]
- 0xfffffff00938ef94: mov w9, #0x5c9
+ 0xfffffff009446914: mov w9, #0x5de
  0xfffffff00938ef9c: ldr x8, [x19, #0xc30]
- 0xfffffff00938efa0: mov w9, #0x5d3
+ 0xfffffff009446920: mov w9, #0x5e8
  0xfffffff00938efb8: ldr x8, [x19, #0xc30]
- 0xfffffff00938efbc: mov w9, #0x4f9
+ 0xfffffff00944693c: mov w9, #0x50e
  0xfffffff00938efc4: ldr x8, [x19, #0xc30]
- 0xfffffff00938efc8: mov w9, #0x569
+ 0xfffffff009446948: mov w9, #0x57e
  0xfffffff00938efd0: ldr x8, [x19, #0xc30]
- 0xfffffff00938efd4: mov w9, #0x570
+ 0xfffffff009446954: mov w9, #0x585
  0xfffffff00938efdc: ldr x8, [x19, #0xc30]
- 0xfffffff00938efe0: mov w9, #0x587
+ 0xfffffff009446960: mov w9, #0x59c
  0xfffffff00938efe8: ldr x8, [x19, #0xc30]
- 0xfffffff00938efec: mov w9, #0x4f5
+ 0xfffffff00944696c: mov w9, #0x50a
  0xfffffff00938eff4: ldr x8, [x19, #0xc30]
- 0xfffffff00938eff8: mov w9, #0x566
+ 0xfffffff009446978: mov w9, #0x57b
  0xfffffff00938f000: ldr x8, [x19, #0xc30]
- 0xfffffff00938f004: mov w9, #0x56c
+ 0xfffffff009446984: mov w9, #0x581
  0xfffffff00938f00c: ldr x8, [x19, #0xc30]
- 0xfffffff00938f010: mov w9, #0x5e4
+ 0xfffffff009446990: mov w9, #0x5f9
  0xfffffff00938f018: ldr x8, [x19, #0xc30]
- 0xfffffff00938f01c: mov w9, #0x548
+ 0xfffffff00944699c: mov w9, #0x55d
  0xfffffff00938f024: ldr x8, [x19, #0xc30]
- 0xfffffff00938f028: mov w9, #0x551
+ 0xfffffff0094469a8: mov w9, #0x566
  ... (14 changed ops total, truncated)
```
##### `0xfffffff00938f098` → `0xfffffff009446a18` (1457 → 1457 instrs — refs: 'protection-granularity', 'vm-size', 'vm-base')
```diff
  0xfffffff00938f3b4: ldr x8, [x19, #0xc30]
- 0xfffffff00938f3b8: mov w9, #0xe3d
+ 0xfffffff009446d38: mov w9, #0xe4a
  0xfffffff00938f738: ldr x8, [x19, #0xc30]
- 0xfffffff00938f73c: mov w9, #0xeb8
+ 0xfffffff0094470bc: mov w9, #0xec5
  0xfffffff00938fb3c: ldr x8, [x19, #0xc30]
- 0xfffffff00938fb40: mov w9, #0xf1d
+ 0xfffffff0094474c0: mov w9, #0xf2a
  0xfffffff00938fbec: ldr x8, [x19, #0xc30]
- 0xfffffff00938fbf0: mov w9, #0xf26
+ 0xfffffff009447570: mov w9, #0xf33
  0xfffffff00938fc98: ldr x8, [x19, #0xc30]
- 0xfffffff00938fc9c: mov w9, #0xf2d
+ 0xfffffff00944761c: mov w9, #0xf3a
  0xfffffff009390424: ldp x13, x12, [x12]
- 0xfffffff009390428: mov w14, #0x103e
+ 0xfffffff009447da8: mov w14, #0x104b
  0xfffffff009390454: ldr x8, [x19, #0xc30]
- 0xfffffff009390458: mov w9, #0xfc2
+ 0xfffffff009447dd8: mov w9, #0xfcf
  0xfffffff009390468: ldr x8, [x19, #0xc30]
- 0xfffffff00939046c: mov w9, #0xfa3
+ 0xfffffff009447dec: mov w9, #0xfb0
  0xfffffff009390474: ldr x8, [x19, #0xc30]
- 0xfffffff009390478: mov w9, #0xf0a
+ 0xfffffff009447df8: mov w9, #0xf17
  0xfffffff009390480: ldr x8, [x19, #0xc30]
- 0xfffffff009390484: mov w9, #0xf3f
+ 0xfffffff009447e04: mov w9, #0xf4c
  0xfffffff00939048c: ldr x8, [x19, #0xc30]
- 0xfffffff009390490: mov w9, #0xfe7
+ 0xfffffff009447e10: mov w9, #0xff4
  0xfffffff009390498: ldr x8, [x19, #0xc30]
- 0xfffffff00939049c: mov w9, #0x102f
+ 0xfffffff009447e1c: mov w9, #0x103c
  0xfffffff0093904a4: ldr x8, [x19, #0xc30]
- 0xfffffff0093904a8: mov w9, #0xfde
+ 0xfffffff009447e28: mov w9, #0xfeb
  0xfffffff0093904b8: cbnz w9, 0xfffffff00939052c
- 0xfffffff0093904bc: mov w9, #0xf47
+ 0xfffffff009447e3c: mov w9, #0xf54
  ... (14 changed ops total, truncated)
```
##### `0xfffffff009390be8` → `0xfffffff009448568` (633 → 633 instrs — refs: 'dual-vc-llt-workaround-%d', 'filter-data-instance-%d', 'dapf-instance-%d')
```diff
  0xfffffff009391440: ldr x8, [x19, #0xc30]
- 0xfffffff009391444: mov w9, #0x12a7
+ 0xfffffff009448dc4: mov w9, #0x12b4
  0xfffffff009391468: ldp x10, x11, [x11]
- 0xfffffff00939146c: mov w12, #0x12d3
+ 0xfffffff009448dec: mov w12, #0x12e0
  0xfffffff009391494: ldp x11, x10, [x13, #0x8]
- 0xfffffff009391498: mov w12, #0x1358
+ 0xfffffff009448e18: mov w12, #0x1365
  0xfffffff0093914c0: ldr x8, [x19, #0xc30]
- 0xfffffff0093914c4: mov w9, #0x1319
+ 0xfffffff009448e44: mov w9, #0x1326
  0xfffffff0093914cc: ldr x8, [x19, #0xc30]
- 0xfffffff0093914d0: mov w9, #0x134c
+ 0xfffffff009448e50: mov w9, #0x1359
  0xfffffff0093914d8: ldr x8, [x19, #0xc30]
- 0xfffffff0093914dc: mov w9, #0x1348
+ 0xfffffff009448e5c: mov w9, #0x1355
  0xfffffff0093914e4: ldr x8, [x19, #0xc30]
- 0xfffffff0093914e8: mov w9, #0x1353
+ 0xfffffff009448e68: mov w9, #0x1360
  0xfffffff009391508: ldr x8, [x19, #0xc30]
- 0xfffffff00939150c: mov w9, #0x12a3
+ 0xfffffff009448e8c: mov w9, #0x12b0
  0xfffffff009391514: ldr x8, [x19, #0xc30]
- 0xfffffff009391518: mov w9, #0x12dc
+ 0xfffffff009448e98: mov w9, #0x12e9
  0xfffffff009391540: ldr x8, [x19, #0xc30]
- 0xfffffff009391544: mov w9, #0x12b0
+ 0xfffffff009448ec4: mov w9, #0x12bd
  0xfffffff00939154c: ldr x8, [x19, #0xc30]
- 0xfffffff009391550: mov w9, #0x12ea
+ 0xfffffff009448ed0: mov w9, #0x12f7
  0xfffffff009391558: ldr x8, [x19, #0xc30]
- 0xfffffff00939155c: mov w9, #0x12b7
+ 0xfffffff009448edc: mov w9, #0x12c4
  0xfffffff009391564: ldr x8, [x19, #0xc30]
- 0xfffffff009391568: mov w9, #0x12bb
+ 0xfffffff009448ee8: mov w9, #0x12c8
  0xfffffff009391570: ldr x8, [x19, #0xc30]
- 0xfffffff009391574: mov w9, #0x12bd
+ 0xfffffff009448ef4: mov w9, #0x12ca
  ... (14 changed ops total, truncated)
```
##### `0xfffffff00938d528` → `0xfffffff009444ea8` (662 → 662 instrs — refs: 'start', 'AppleT8110DART', '(%s) %s::%s: Full state capture log option ignored -- requir')
```diff
  0xfffffff00938ded4: ldr w9, [x21]
- 0xfffffff00938ded8: mov w10, #0xb5
+ 0xfffffff009445858: mov w10, #0xc7
  0xfffffff00938def8: ldr x8, [x19, #0xc30]
- 0xfffffff00938defc: mov w9, #0xc2
+ 0xfffffff00944587c: mov w9, #0xd4
  0xfffffff00938df04: ldr x8, [x19, #0xc30]
- 0xfffffff00938df08: mov w9, #0x110
+ 0xfffffff009445888: mov w9, #0x125
  0xfffffff00938df10: ldr x8, [x19, #0xc30]
- 0xfffffff00938df14: mov w9, #0x6d
+ 0xfffffff009445894: mov w9, #0x7f
  0xfffffff00938df1c: ldr x8, [x19, #0xc30]
- 0xfffffff00938df20: mov w9, #0x7d
+ 0xfffffff0094458a0: mov w9, #0x8f
  0xfffffff00938df28: ldr x8, [x19, #0xc30]
- 0xfffffff00938df2c: mov w9, #0x81
+ 0xfffffff0094458ac: mov w9, #0x93
  0xfffffff00938df34: ldr x8, [x19, #0xc30]
- 0xfffffff00938df38: mov w9, #0x82
+ 0xfffffff0094458b8: mov w9, #0x94
  0xfffffff00938df40: ldr x8, [x19, #0xc30]
- 0xfffffff00938df44: mov w9, #0x87
+ 0xfffffff0094458c4: mov w9, #0x99
  0xfffffff00938df4c: ldr x8, [x19, #0xc30]
- 0xfffffff00938df50: mov w9, #0x8c
+ 0xfffffff0094458d0: mov w9, #0x9e
  0xfffffff00938df5c: ldr x8, [x19, #0xc30]
- 0xfffffff00938df60: mov w9, #0xc6
+ 0xfffffff0094458e0: mov w9, #0xd8
```
##### `0xfffffff009391ab0` → `0xfffffff009449430` (256 → 256 instrs — refs: '_prepareForPowerDown', 'AppleT8110DART', '(%s) %s::%s: TLIMITs clamped. Client reset required!\n')
```diff
  0xfffffff009391d20: ldr x8, [x19, #0xc30]
- 0xfffffff009391d24: mov w9, #0xd35
+ 0xfffffff0094496a4: mov w9, #0xd46
  0xfffffff009391e00: ldr x8, [x19, #0xc30]
- 0xfffffff009391e04: mov w9, #0x375
+ 0xfffffff009449784: mov w9, #0x378
  0xfffffff009391e0c: ldr x8, [x19, #0xc30]
- 0xfffffff009391e10: mov w9, #0x36f
+ 0xfffffff009449790: mov w9, #0x372
  0xfffffff009391e18: ldr x8, [x19, #0xc30]
- 0xfffffff009391e1c: mov w9, #0x37f
+ 0xfffffff00944979c: mov w9, #0x382
  0xfffffff009391e3c: ldr x8, [x19, #0xc30]
- 0xfffffff009391e40: mov w9, #0xd21
+ 0xfffffff0094497c0: mov w9, #0xd32
  0xfffffff009391e48: ldr x8, [x19, #0xc30]
- 0xfffffff009391e4c: mov w9, #0xd22
+ 0xfffffff0094497cc: mov w9, #0xd33
  0xfffffff009391e54: ldr x8, [x19, #0xc30]
- 0xfffffff009391e58: mov w9, #0xd23
+ 0xfffffff0094497d8: mov w9, #0xd34
  0xfffffff009391e60: ldr x8, [x19, #0xc30]
- 0xfffffff009391e64: mov w9, #0xd84
+ 0xfffffff0094497e4: mov w9, #0xd93
  0xfffffff009391e70: ldr w9, [x19, #0x14d8]
- 0xfffffff009391e74: mov w10, #0xd79
+ 0xfffffff0094497f4: mov w10, #0xd8a
  0xfffffff009391e9c: ldr x8, [x19, #0xc30]
- 0xfffffff009391ea0: mov w9, #0xd2b
+ 0xfffffff009449820: mov w9, #0xd3c
```
##### `0xfffffff00939357c` → `0xfffffff00944aefc` (177 → 177 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffff0093937a0: ldr x8, [x19, #0xc30]
- 0xfffffff0093937a4: mov w9, #0x3d1
+ 0xfffffff00944b124: mov w9, #0x3e6
  0xfffffff0093937ac: ldr x8, [x19, #0xc30]
- 0xfffffff0093937b0: mov w9, #0x3cc
+ 0xfffffff00944b130: mov w9, #0x3e1
  0xfffffff0093937b8: ldr x8, [x19, #0xc30]
- 0xfffffff0093937bc: mov w9, #0x3d0
+ 0xfffffff00944b13c: mov w9, #0x3e5
  0xfffffff0093937c4: ldr x8, [x19, #0xc30]
- 0xfffffff0093937c8: mov w9, #0x3d5
+ 0xfffffff00944b148: mov w9, #0x3ea
  0xfffffff0093937e0: ldr x8, [x19, #0xc30]
- 0xfffffff0093937e4: mov w9, #0x3fa
+ 0xfffffff00944b164: mov w9, #0x40f
  0xfffffff009393804: ldr x8, [x19, #0xc30]
- 0xfffffff009393808: mov w9, #0x3ff
+ 0xfffffff00944b188: mov w9, #0x414
  0xfffffff009393828: ldr x8, [x19, #0xc30]
- 0xfffffff00939382c: mov w9, #0x3ef
+ 0xfffffff00944b1ac: mov w9, #0x404
  0xfffffff009393834: ldr x8, [x19, #0xc30]
- 0xfffffff009393838: mov w9, #0x3f3
+ 0xfffffff00944b1b8: mov w9, #0x408
```
##### `0xfffffff009396ffc` → `0xfffffff00944e97c` (340 → 340 instrs — refs: 'AppleT8110DART.cpp', 'no ', '"%s (%p): Secondary exception DART instance %u %sSID %d" @%s')
```diff
  0xfffffff009397158: ldr x8, [x19, #0xc30]
- 0xfffffff00939715c: mov w9, #0xade
+ 0xfffffff00944eadc: mov w9, #0xaf3
  0xfffffff009397444: ldr x8, [x19, #0xc30]
- 0xfffffff009397448: mov w9, #0xabc
+ 0xfffffff00944edc8: mov w9, #0xad1
  0xfffffff009397450: ldr x8, [x19, #0xc30]
- 0xfffffff009397454: mov w9, #0xabd
+ 0xfffffff00944edd4: mov w9, #0xad2
  0xfffffff00939745c: ldr x8, [x19, #0xc30]
- 0xfffffff009397460: mov w9, #0xabe
+ 0xfffffff00944ede0: mov w9, #0xad3
  0xfffffff009397468: ldr x8, [x19, #0xc30]
- 0xfffffff00939746c: mov w9, #0xabf
+ 0xfffffff00944edec: mov w9, #0xad4
  0xfffffff009397490: ldr x8, [x19, #0xc30]
- 0xfffffff009397494: mov w9, #0xae1
+ 0xfffffff00944ee14: mov w9, #0xaf6
  0xfffffff0093974b4: ldr x8, [x19, #0xc30]
- 0xfffffff0093974b8: mov w9, #0xb02
+ 0xfffffff00944ee38: mov w9, #0xb17
  0xfffffff00939750c: ldr x8, [x28]
- 0xfffffff009397510: mov w9, #0xb2c
+ 0xfffffff00944ee90: mov w9, #0xb41
```
##### `0xfffffff00939af88` → `0xfffffff009452908` (230 → 230 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed', '/AppleT8110DART.cpp')
```diff
  0xfffffff00939b2a0: ldr x8, [x0, #0xc30]
- 0xfffffff00939b2a4: mov w9, #0x4f0
+ 0xfffffff009452c24: mov w9, #0x4f3
  0xfffffff00939b2c4: ldr x8, [x0, #0xc30]
- 0xfffffff00939b2c8: mov w9, #0x4e9
+ 0xfffffff009452c48: mov w9, #0x4ec
  0xfffffff00939b2d0: ldr x8, [x0, #0xc30]
- 0xfffffff00939b2d4: mov w9, #0x4ea
+ 0xfffffff009452c54: mov w9, #0x4ed
  0xfffffff00939b2dc: ldr x8, [x0, #0xc30]
- 0xfffffff00939b2e0: mov w9, #0x4eb
+ 0xfffffff009452c60: mov w9, #0x4ee
  0xfffffff00939b2e8: ldr x8, [x0, #0xc30]
- 0xfffffff00939b2ec: mov w9, #0x4ec
+ 0xfffffff009452c6c: mov w9, #0x4ef
  0xfffffff00939b2f4: ldr x8, [x0, #0xc30]
- 0xfffffff00939b2f8: mov w9, #0x4ed
+ 0xfffffff009452c78: mov w9, #0x4f0
  0xfffffff00939b300: ldr x8, [x0, #0xc30]
- 0xfffffff00939b304: mov w9, #0x13f2
+ 0xfffffff009452c84: mov w9, #0x13ff
  0xfffffff00939b30c: ldr x8, [x0, #0xc30]
- 0xfffffff00939b310: mov w9, #0x13f5
+ 0xfffffff009452c90: mov w9, #0x1402
```
##### `0xfffffff009393840` → `0xfffffff00944b1c0` (189 → 189 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffff009393a3c: ldr x8, [x19, #0xc30]
- 0xfffffff009393a40: mov w9, #0x40e
+ 0xfffffff00944b3c0: mov w9, #0x423
  0xfffffff009393a70: ldr x8, [x19, #0xc30]
- 0xfffffff009393a74: mov w9, #0x439
+ 0xfffffff00944b3f4: mov w9, #0x44e
  0xfffffff009393a98: ldr x8, [x19, #0xc30]
- 0xfffffff009393a9c: mov w9, #0x45d
+ 0xfffffff00944b41c: mov w9, #0x472
  0xfffffff009393abc: ldr x8, [x19, #0xc30]
- 0xfffffff009393ac0: mov w9, #0x424
+ 0xfffffff00944b440: mov w9, #0x439
  0xfffffff009393af0: ldr x8, [x19, #0xc30]
- 0xfffffff009393af4: mov w9, #0x434
+ 0xfffffff00944b474: mov w9, #0x449
  0xfffffff009393b04: add x9, x9, #0xb91
- 0xfffffff009393b08: mov w10, #0x445
+ 0xfffffff00944b488: mov w10, #0x45a
```
##### `0xfffffff0093946b8` → `0xfffffff00944c038` (216 → 216 instrs — refs: 'AppleT8110DART.cpp', '"%s (%p): Segment table changed: md %p page %#x segmentRefs[', '/AppleT8110DART.cpp')
```diff
  0xfffffff009394944: ldr x8, [x19, #0xc30]
- 0xfffffff009394948: mov w9, #0x62d
+ 0xfffffff00944c2c8: mov w9, #0x642
  0xfffffff009394950: ldr x8, [x19, #0xc30]
- 0xfffffff009394954: mov w9, #0x667
+ 0xfffffff00944c2d4: mov w9, #0x67c
  0xfffffff00939495c: ldr x8, [x19, #0xc30]
- 0xfffffff009394960: mov w9, #0x62f
+ 0xfffffff00944c2e0: mov w9, #0x644
  0xfffffff009394984: ldr x9, [x12]
- 0xfffffff009394988: mov w11, #0x673
+ 0xfffffff00944c308: mov w11, #0x688
  0xfffffff0093949b8: ldr x8, [x19, #0xc30]
- 0xfffffff0093949bc: mov w9, #0x655
+ 0xfffffff00944c33c: mov w9, #0x66a
  0xfffffff0093949e8: ldr x10, [x11]
- 0xfffffff0093949ec: mov w12, #0x65b
+ 0xfffffff00944c36c: mov w12, #0x670
```
##### `0xfffffff0093928d0` → `0xfffffff00944a250` (109 → 109 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffff009392a14: ldr x8, [x19, #0xc30]
- 0xfffffff009392a18: mov w9, #0x270
+ 0xfffffff00944a398: mov w9, #0x285
  0xfffffff009392a20: ldr x8, [x19, #0xc30]
- 0xfffffff009392a24: mov w9, #0x279
+ 0xfffffff00944a3a4: mov w9, #0x28e
  0xfffffff009392a2c: ldr x8, [x19, #0xc30]
- 0xfffffff009392a30: mov w9, #0x27a
+ 0xfffffff00944a3b0: mov w9, #0x28f
  0xfffffff009392a38: ldr x8, [x19, #0xc30]
- 0xfffffff009392a3c: mov w9, #0x27b
+ 0xfffffff00944a3bc: mov w9, #0x290
  0xfffffff009392a5c: ldr x8, [x19, #0xc30]
- 0xfffffff009392a60: mov w9, #0x26c
+ 0xfffffff00944a3e0: mov w9, #0x281
```
##### `0xfffffff0093932d8` → `0xfffffff00944ac58` (144 → 144 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffff00939349c: ldr x8, [x19, #0xc30]
- 0xfffffff0093934a0: mov w9, #0x391
+ 0xfffffff00944ae20: mov w9, #0x3a6
  0xfffffff0093934b8: ldr x8, [x19, #0xc30]
- 0xfffffff0093934bc: mov w9, #0x3b6
+ 0xfffffff00944ae3c: mov w9, #0x3cb
  0xfffffff0093934dc: ldr x8, [x19, #0xc30]
- 0xfffffff0093934e0: mov w9, #0x3bb
+ 0xfffffff00944ae60: mov w9, #0x3d0
  0xfffffff009393500: ldr x8, [x19, #0xc30]
- 0xfffffff009393504: mov w9, #0x3ab
+ 0xfffffff00944ae84: mov w9, #0x3c0
  0xfffffff00939350c: ldr x8, [x19, #0xc30]
- 0xfffffff009393510: mov w9, #0x3af
+ 0xfffffff00944ae90: mov w9, #0x3c4
```
##### `0xfffffff0093944c4` → `0xfffffff00944be44` (125 → 125 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: VERIFY failed', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff00939464c: ldr x8, [x19, #0xc30]
- 0xfffffff009394650: mov w9, #0xce6
+ 0xfffffff00944bfd0: mov w9, #0xcf7
  0xfffffff009394670: ldr x8, [x19, #0xc30]
- 0xfffffff009394674: mov w9, #0xcc7
+ 0xfffffff00944bff4: mov w9, #0xcdc
  0xfffffff00939467c: ldr x8, [x19, #0xc30]
- 0xfffffff009394680: mov w9, #0xcc8
+ 0xfffffff00944c000: mov w9, #0xcdd
  0xfffffff009394688: ldr x8, [x19, #0xc30]
- 0xfffffff00939468c: mov w9, #0xcc9
+ 0xfffffff00944c00c: mov w9, #0xcde
  0xfffffff009394694: ldr x8, [x19, #0xc30]
- 0xfffffff009394698: mov w9, #0xcd6
+ 0xfffffff00944c018: mov w9, #0xce9
```
##### `0xfffffff00939552c` → `0xfffffff00944ceac` (416 → 416 instrs — refs: 'SMMU', 'DART', ' after shutdown')
```diff
  0xfffffff009395884: ldrsw x16, [x17, x16, lsl #2]
- 0xfffffff009395888: adr x17, 0xfffffff009395888
+ 0xfffffff00944d208: adr x17, 0xfffffff00944d208
  0xfffffff009395a24: ldr w9, [x21, #0x10]
- 0xfffffff009395a28: mov w10, #0x7b0
+ 0xfffffff00944d3a8: mov w10, #0x7c5
  0xfffffff009395a9c: ldr w9, [x21, #0x10]
- 0xfffffff009395aa0: mov w10, #0x7c1
+ 0xfffffff00944d420: mov w10, #0x7d6
  0xfffffff009395adc: ldr x8, [x19, #0xc30]
- 0xfffffff009395ae0: mov w9, #0x7f5
+ 0xfffffff00944d460: mov w9, #0x80a
  0xfffffff009395b2c: ldr w9, [x21, #0x10]
- 0xfffffff009395b30: mov w10, #0x831
+ 0xfffffff00944d4b0: mov w10, #0x846
```
##### `0xfffffff009398218` → `0xfffffff00944fb98` (178 → 178 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed', '/AppleT8110DART.cpp')
```diff
  0xfffffff009398480: ldr x8, [x19, #0xc30]
- 0xfffffff009398484: mov w9, #0x4b9
+ 0xfffffff00944fe04: mov w9, #0x4bc
  0xfffffff00939848c: ldr x8, [x19, #0xc30]
- 0xfffffff009398490: mov w9, #0x4b8
+ 0xfffffff00944fe10: mov w9, #0x4bb
  0xfffffff009398498: ldr x8, [x19, #0xc30]
- 0xfffffff00939849c: mov w9, #0x4b7
+ 0xfffffff00944fe1c: mov w9, #0x4ba
  0xfffffff0093984a4: ldr x8, [x19, #0xc30]
- 0xfffffff0093984a8: mov w9, #0x4b6
+ 0xfffffff00944fe28: mov w9, #0x4b9
  0xfffffff0093984c8: ldr x8, [x19, #0xc30]
- 0xfffffff0093984cc: mov w9, #0x14a6
+ 0xfffffff00944fe4c: mov w9, #0x14b3
```
##### `0xfffffff00939c07c` → `0xfffffff009453a34` (110 → 110 instrs — refs: 'AppleT8110DART.cpp', '"%s (%p): Instance %d SID %d TTBR (0x%08x) is not valid" @%s', '"%s (%p): Instance %d SID %d TTBR (0x%08x) PA 0x%016llx != e')
```diff
  0xfffffff00939c178: ldr x8, [x19, #0xc30]
- 0xfffffff00939c17c: mov w9, #0xdbe
+ 0xfffffff009453b34: mov w9, #0xdcb
  0xfffffff00939c1ac: ldr x10, [x10, #0x18]
- 0xfffffff00939c1b0: mov w11, #0xdc5
+ 0xfffffff009453b68: mov w11, #0xdd2
  0xfffffff00939c1dc: ldr x8, [x19, #0xc30]
- 0xfffffff00939c1e0: mov w9, #0xdb5
+ 0xfffffff009453b98: mov w9, #0xdc2
  0xfffffff00939c204: ldr x8, [x19, #0xc30]
- 0xfffffff00939c208: mov w9, #0xda3
+ 0xfffffff009453bc0: mov w9, #0xdb0
  0xfffffff00939c210: ldr x8, [x19, #0xc30]
- 0xfffffff00939c214: mov w9, #0xda4
+ 0xfffffff009453bcc: mov w9, #0xdb1
```
##### `0xfffffff0093923a0` → `0xfffffff009449d20` (74 → 74 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff009392480: ldr x8, [x19, #0xc30]
- 0xfffffff009392484: mov w9, #0x23f
+ 0xfffffff009449e04: mov w9, #0x254
  0xfffffff00939248c: ldr x8, [x19, #0xc30]
- 0xfffffff009392490: mov w9, #0x241
+ 0xfffffff009449e10: mov w9, #0x256
  0xfffffff009392498: ldr x8, [x19, #0xc30]
- 0xfffffff00939249c: mov w9, #0x240
+ 0xfffffff009449e1c: mov w9, #0x255
  0xfffffff0093924a4: ldr x8, [x19, #0xc30]
- 0xfffffff0093924a8: mov w9, #0x242
+ 0xfffffff009449e28: mov w9, #0x257
```
##### `0xfffffff009392a84` → `0xfffffff00944a404` (140 → 140 instrs — refs: 'AppleT8110DART.cpp', '"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d', '/AppleT8110DART.cpp')
```diff
  0xfffffff009392b4c: ldr x8, [x19, #0xc30]
- 0xfffffff009392b50: mov w9, #0x29b
+ 0xfffffff00944a4d0: mov w9, #0x2b0
  0xfffffff009392c5c: ldr x8, [x19, #0xc30]
- 0xfffffff009392c60: mov w9, #0x289
+ 0xfffffff00944a5e0: mov w9, #0x29e
  0xfffffff009392c80: ldr x8, [x19, #0xc30]
- 0xfffffff009392c84: mov w9, #0x28f
+ 0xfffffff00944a604: mov w9, #0x2a4
  0xfffffff009392ca8: ldr x8, [x19, #0xc30]
- 0xfffffff009392cac: mov w9, #0x2a8
+ 0xfffffff00944a62c: mov w9, #0x2bd
```
##### `0xfffffff009393b34` → `0xfffffff00944b4b4` (110 → 110 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffff009393c7c: ldr x8, [x19, #0xc30]
- 0xfffffff009393c80: mov w9, #0x469
+ 0xfffffff00944b600: mov w9, #0x47e
  0xfffffff009393cb0: ldr x8, [x19, #0xc30]
- 0xfffffff009393cb4: mov w9, #0x489
+ 0xfffffff00944b634: mov w9, #0x49e
  0xfffffff009393cd4: ldr x8, [x19, #0xc30]
- 0xfffffff009393cd8: mov w9, #0x47b
+ 0xfffffff00944b658: mov w9, #0x490
  0xfffffff009393ce0: ldr x8, [x19, #0xc30]
- 0xfffffff009393ce4: mov w9, #0x47f
+ 0xfffffff00944b664: mov w9, #0x494
```
##### `0xfffffff009394fec` → `0xfffffff00944c96c` (336 → 336 instrs — refs: 'write', 'read', ' after shutdown')
```diff
  0xfffffff009395484: ldr x8, [x19, #0xc30]
- 0xfffffff009395488: mov w9, #0x860
+ 0xfffffff00944ce08: mov w9, #0x875
  0xfffffff009395494: ldr x8, [x19, #0xc30]
- 0xfffffff009395498: mov w9, #0x8df
+ 0xfffffff00944ce18: mov w9, #0x8f4
  0xfffffff0093954b4: bl 0xfffffff00939d480
- 0xfffffff0093954b8: mov w8, #0x8d9
+ 0xfffffff00944ce38: mov w8, #0x8ee
  0xfffffff0093954ec: ldp w15, w16, [sp, #0xb8]
- 0xfffffff0093954f0: mov w17, #0x8d4
+ 0xfffffff00944ce70: mov w17, #0x8e9
```
##### `0xfffffff009396090` → `0xfffffff00944da10` (498 → 498 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffff0093967ac: ldr x8, [x19, #0xc30]
- 0xfffffff0093967b0: mov w9, #0x97b
+ 0xfffffff00944e130: mov w9, #0x990
  0xfffffff0093967b8: ldr x8, [x19, #0xc30]
- 0xfffffff0093967bc: mov w9, #0xa25
+ 0xfffffff00944e13c: mov w9, #0xa3a
  0xfffffff0093967c4: ldr x8, [x19, #0xc30]
- 0xfffffff0093967c8: mov w9, #0x9d8
+ 0xfffffff00944e148: mov w9, #0x9ed
  0xfffffff009396814: ldr w9, [x21, #0x10]
- 0xfffffff009396818: mov w10, #0x9fa
+ 0xfffffff00944e198: mov w10, #0xa0f
```
##### `0xfffffff00939075c` → `0xfffffff0094480dc` (162 → 162 instrs — refs: 'dart-tunables-instance-%d', '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff0093909a4: ldr x8, [x19, #0xc30]
- 0xfffffff0093909a8: mov w9, #0x1055
+ 0xfffffff009448328: mov w9, #0x1062
  0xfffffff0093909b0: ldr x8, [x19, #0xc30]
- 0xfffffff0093909b4: mov w9, #0x105b
+ 0xfffffff009448334: mov w9, #0x1068
  0xfffffff0093909c0: ldr x8, [x19, #0xc30]
- 0xfffffff0093909c4: mov w9, #0x1069
+ 0xfffffff009448344: mov w9, #0x1076
```
##### `0xfffffff009390a58` → `0xfffffff0094483d8` (100 → 100 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff009390bac: ldr x8, [x20, #0xc30]
- 0xfffffff009390bb0: mov w9, #0x142e
+ 0xfffffff009448530: mov w9, #0x143b
  0xfffffff009390bd0: ldr x8, [x20, #0xc30]
- 0xfffffff009390bd4: mov w9, #0x142a
+ 0xfffffff009448554: mov w9, #0x1437
  0xfffffff009390bdc: ldr x8, [x20, #0xc30]
- 0xfffffff009390be0: mov w9, #0x1435
+ 0xfffffff009448560: mov w9, #0x1442
```
##### `0xfffffff0093917dc` → `0xfffffff00944915c` (77 → 77 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff0093918d4: ldr x8, [x19, #0xc30]
- 0xfffffff0093918d8: mov w9, #0x1501
+ 0xfffffff009449258: mov w9, #0x1549
  0xfffffff0093918e0: ldr x8, [x19, #0xc30]
- 0xfffffff0093918e4: mov w9, #0x1506
+ 0xfffffff009449264: mov w9, #0x154e
  0xfffffff0093918ec: ldr x8, [x19, #0xc30]
- 0xfffffff0093918f0: mov w9, #0x150c
+ 0xfffffff009449270: mov w9, #0x1554
```
##### `0xfffffff0093924c8` → `0xfffffff009449e48` (168 → 168 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff00939272c: ldr x8, [x20, #0xc30]
- 0xfffffff009392730: mov w9, #0x2d0
+ 0xfffffff00944a0b0: mov w9, #0x2e5
  0xfffffff009392738: ldr x8, [x20, #0xc30]
- 0xfffffff00939273c: mov w9, #0x2e6
+ 0xfffffff00944a0bc: mov w9, #0x2fb
  0xfffffff009392744: ldr x8, [x20, #0xc30]
- 0xfffffff009392748: mov w9, #0x2d7
+ 0xfffffff00944a0c8: mov w9, #0x2ec
```
##### `0xfffffff009394b64` → `0xfffffff00944c4e4` (290 → 290 instrs — refs: 'SMMU', 'DART', ' after shutdown')
```diff
  0xfffffff009394f28: ldr w9, [x22, #0x10]
- 0xfffffff009394f2c: mov w10, #0x6f6
+ 0xfffffff00944c8ac: mov w10, #0x70b
  0xfffffff009394f64: ldr x8, [x19, #0xc30]
- 0xfffffff009394f68: mov w9, #0x71e
+ 0xfffffff00944c8e8: mov w9, #0x733
  0xfffffff009394fb0: ldr w9, [x22, #0x10]
- 0xfffffff009394fb4: mov w10, #0x750
+ 0xfffffff00944c934: mov w10, #0x765
```
##### `0xfffffff0093984e0` → `0xfffffff00944fe60` (2709 → 2709 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff00939aef8: ldr x8, [x19, #0xc30]
- 0xfffffff00939aefc: mov w9, #0x390
+ 0xfffffff00945287c: mov w9, #0x393
  0xfffffff00939af04: ldr x8, [x19, #0xc30]
- 0xfffffff00939af08: mov w9, #0x3a2
+ 0xfffffff009452888: mov w9, #0x3a5
  0xfffffff00939af10: ldr x8, [x19, #0xc30]
- 0xfffffff00939af14: mov w9, #0x39c
+ 0xfffffff009452894: mov w9, #0x39f
```
##### `0xfffffff00939b320` → `0xfffffff009452ca0` (101 → 101 instrs — refs: 'AppleT8110DART.cpp', '"%s[%d]: full bypass mode not supported and bypass-%d proper', '"%s[%d]: page size is incorrectly configured: config %#x act')
```diff
  0xfffffff00939b42c: ldr x8, [x20, #0xc30]
- 0xfffffff00939b430: mov w9, #0x1091
+ 0xfffffff009452db0: mov w9, #0x109e
  0xfffffff00939b460: ldr w10, [x20, #0x9a4]
- 0xfffffff00939b464: mov w11, #0x107e
+ 0xfffffff009452de4: mov w11, #0x108b
  0xfffffff00939b490: add x9, x9, #0xb91
- 0xfffffff00939b494: mov w10, #0x1086
+ 0xfffffff009452e14: mov w10, #0x1093
```
##### `0xfffffff00939b4b4` → `0xfffffff009452e34` (112 → 112 instrs — refs: '_dartInitializeStateCapture', 'AppleT8110DART', '(%s) %s::%s: DART state capture %p\n')
```diff
  0xfffffff00939b638: ldr x8, [x19, #0xc30]
- 0xfffffff00939b63c: mov w9, #0x119e
+ 0xfffffff009452fbc: mov w9, #0x11ab
  0xfffffff00939b644: ldr x8, [x19, #0xc30]
- 0xfffffff00939b648: mov w9, #0x11a6
+ 0xfffffff009452fc8: mov w9, #0x11b3
  0xfffffff00939b650: ldr x8, [x19, #0xc30]
- 0xfffffff00939b654: mov w9, #0x11ab
+ 0xfffffff009452fd4: mov w9, #0x11b8
```
##### `0xfffffff0093915cc` → `0xfffffff009448f4c` (132 → 132 instrs — refs: 'clock-protection-slice-index', 'dart-ungang-shared-ps', '/AppleT8110DART.cpp')
```diff
  0xfffffff0093917a4: ldr x8, [x19, #0xc30]
- 0xfffffff0093917a8: mov w9, #0x14e7
+ 0xfffffff009449128: mov w9, #0x14f4
  0xfffffff0093917d0: ldr x8, [x19, #0xc30]
- 0xfffffff0093917d4: mov w9, #0x14dd
+ 0xfffffff009449154: mov w9, #0x14ea
```
##### `0xfffffff009391ff4` → `0xfffffff009449974` (90 → 90 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff00939212c: ldr x8, [x21, #0xc30]
- 0xfffffff009392130: mov w9, #0x1d1
+ 0xfffffff009449ab0: mov w9, #0x1e6
  0xfffffff009392150: ldr x8, [x21, #0xc30]
- 0xfffffff009392154: mov w9, #0x1e4
+ 0xfffffff009449ad4: mov w9, #0x1f9
```
##### `0xfffffff009392768` → `0xfffffff00944a0e8` (90 → 90 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff0093928a0: ldr x8, [x19, #0xc30]
- 0xfffffff0093928a4: mov w9, #0x325
+ 0xfffffff00944a224: mov w9, #0x33a
  0xfffffff0093928ac: ldr x8, [x19, #0xc30]
- 0xfffffff0093928b0: mov w9, #0x359
+ 0xfffffff00944a230: mov w9, #0x36e
```
##### `0xfffffff009392cb4` → `0xfffffff00944a634` (43 → 43 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffff009392d18: ldr x8, [x0, #0xc30]
- 0xfffffff009392d1c: mov w9, #0x10a8
+ 0xfffffff00944a69c: mov w9, #0x10b5
  0xfffffff009392d3c: ldr x9, [x0, #0xc30]
- 0xfffffff009392d40: mov w10, #0x10c9
+ 0xfffffff00944a6c0: mov w10, #0x10d6
```
##### `0xfffffff009392e7c` → `0xfffffff00944a7fc` (159 → 159 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff0093930c8: ldr x8, [x19, #0xc30]
- 0xfffffff0093930cc: mov w9, #0xcaf
+ 0xfffffff00944aa4c: mov w9, #0xcc4
  0xfffffff0093930ec: ldr x8, [x19, #0xc30]
- 0xfffffff0093930f0: mov w9, #0xc98
+ 0xfffffff00944aa70: mov w9, #0xcad
```
##### `0xfffffff009393f4c` → `0xfffffff00944b8cc` (261 → 261 instrs — refs: '_interruptAction', 'AppleT8110DART', '(%s) %s::%s: DART interrupt while dirty shutdown is in progr')
```diff
  0xfffffff009394324: ldr x8, [x19, #0xc30]
- 0xfffffff009394328: mov w9, #0xc00
+ 0xfffffff00944bca8: mov w9, #0xc15
  0xfffffff009394354: ldr x8, [x19, #0xc30]
- 0xfffffff009394358: mov w9, #0xc29
+ 0xfffffff00944bcd8: mov w9, #0xc3e
```
##### `0xfffffff009395bac` → `0xfffffff00944d52c` (250 → 250 instrs — refs: 'read', 'write', ' after shutdown')
```diff
  0xfffffff009395f48: ldr x8, [x19, #0xc30]
- 0xfffffff009395f4c: mov w9, #0x8f8
+ 0xfffffff00944d8cc: mov w9, #0x90d
  0xfffffff009395f6c: bl 0xfffffff00939d430
- 0xfffffff009395f70: mov w8, #0x952
+ 0xfffffff00944d8f0: mov w8, #0x967
```
##### `0xfffffff009396e4c` → `0xfffffff00944e7cc` (54 → 54 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff009396ef4: ldr x8, [x22, #0xc30]
- 0xfffffff009396ef8: mov w9, #0x359
+ 0xfffffff00944e878: mov w9, #0x35c
  0xfffffff009396f00: ldr x8, [x22, #0xc30]
- 0xfffffff009396f04: mov w9, #0x35a
+ 0xfffffff00944e884: mov w9, #0x35d
```
##### `0xfffffff009396f24` → `0xfffffff00944e8a4` (54 → 54 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff009396fcc: ldr x8, [x22, #0xc30]
- 0xfffffff009396fd0: mov w9, #0x360
+ 0xfffffff00944e950: mov w9, #0x363
  0xfffffff009396fd8: ldr x8, [x22, #0xc30]
- 0xfffffff009396fdc: mov w9, #0x361
+ 0xfffffff00944e95c: mov w9, #0x364
```
##### `0xfffffff009397df8` → `0xfffffff00944f778` (159 → 159 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff009398044: ldr x8, [x19, #0xc30]
- 0xfffffff009398048: mov w9, #0x123e
+ 0xfffffff00944f9c8: mov w9, #0x124b
  0xfffffff009398050: ldr x8, [x19, #0xc30]
- 0xfffffff009398054: mov w9, #0x125b
+ 0xfffffff00944f9d4: mov w9, #0x1268
```
##### `0xfffffff009398074` → `0xfffffff00944f9f4` (105 → 105 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed', '/AppleT8110DART.cpp')
```diff
  0xfffffff0093981e0: ldr x8, [x19, #0xc30]
- 0xfffffff0093981e4: mov w9, #0x4c8
+ 0xfffffff00944fb64: mov w9, #0x4cb
  0xfffffff009398204: ldr x8, [x19, #0xc30]
- 0xfffffff009398208: mov w9, #0x148c
+ 0xfffffff00944fb88: mov w9, #0x1499
```
</details>

#### Added Functions (2)

| New VA | Instrs | Referenced Strings |
| :--- | ---: | :--- |
| `0xfffffff0094532ac` | `7` | — |
| `0xfffffff0094532c8` | `7` | — |

## `com.apple.driver.IODARTFamily` — ✅ UNCHANGED

- **Fileset VM**: `0xfffffff00781c2b0` → `0xfffffff0078362f0`
- **Semantic Strings**: `227` → `227` (+0 / -0)

_Identical across strings, sections, and slide-normalized functions._
