# DART High-Level Diff: 27.0 (24A437) → 27.2 beta (24B5084k)

## Kext Overview

| Kext | Status | Functions (Old → New) | Changed / Added / Removed | Strings (+/-) |
| :--- | :--- | :---: | :---: | :---: |
| `com.apple.driver.AppleT8110DART` | `changed` | `169 → 171` | `82 / +2 / -0` | `+0 / -0` |
| `com.apple.driver.AudioSharedDARTMapperProxy` | `changed` | `158 → 158` | `1 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.IODARTFamily` | `unchanged` | `398 → 398` | `0 / +0 / -0` | `+0 / -0` |

## `com.apple.driver.AppleT8110DART` — 🔄 CHANGED

- **Fileset VM**: `0xfffffff007796cb0` → `0xfffffff0077ada20`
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
| `0xfffffff00977ba50` | `0xfffffff00983b680` | `1094 → 1094` | `14` | `sids`, `bypass`, `bypass-address`, `pio-granularity`, +53 more |
| `0xfffffff00977cb68` | `0xfffffff00983c798` | `1457 → 1457` | `14` | `protection-granularity`, `vm-size`, `vm-base`, `vm-alignment`, +23 more |
| `0xfffffff00977e6b8` | `0xfffffff00983e2e8` | `633 → 633` | `14` | `dual-vc-llt-workaround-%d`, `filter-data-instance-%d`, `dapf-instance-%d`, `allow-dram-apf-slices-%d`, +7 more |
| `0xfffffff00977aff8` | `0xfffffff00983ac28` | `662 → 662` | `10` | `start`, `AppleT8110DART`, `(%s) %s::%s: Full state capture log option ignored -- requires l…`, `dart-id`, +8 more |
| `0xfffffff00977f580` | `0xfffffff00983f1b0` | `256 → 256` | `10` | `_prepareForPowerDown`, `AppleT8110DART`, `(%s) %s::%s: TLIMITs clamped. Client reset required!\n`, `/AppleT8110DART.h`, +4 more |
| `0xfffffff00978104c` | `0xfffffff009840c7c` | `177 → 177` | `8` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffff009784acc` | `0xfffffff0098446fc` | `340 → 340` | `8` | `AppleT8110DART.cpp`, `no `, `"%s (%p): Secondary exception DART instance %u %sSID %d" @%s:%d`, `_secondaryException`, +9 more |
| `0xfffffff009788a58` | `0xfffffff009848688` | `230 → 230` | `8` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleT8110DART.cpp` |
| `0xfffffff009781310` | `0xfffffff009840f40` | `189 → 189` | `6` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `(%s) %s:%u: VERIFY failed`, +2 more |
| `0xfffffff009782188` | `0xfffffff009841db8` | `216 → 216` | `6` | `AppleT8110DART.cpp`, `"%s (%p): Segment table changed: md %p page %#x segmentRefs[%#ll…`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffff0097803a0` | `0xfffffff00983ffd0` | `109 → 109` | `5` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `"%s: failed to create dynamic SID %u for mapper %p: 0x%x" @%s:%d` |
| `0xfffffff009780da8` | `0xfffffff0098409d8` | `144 → 144` | `5` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffff009781f94` | `0xfffffff009841bc4` | `125 → 125` | `5` | `/AppleT8110DART.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009782ffc` | `0xfffffff009842c2c` | `416 → 416` | `5` | `SMMU`, `DART`, ` after shutdown`, `_fatalException`, +28 more |
| `0xfffffff009785ce8` | `0xfffffff009845918` | `178 → 178` | `5` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleT8110DART.cpp` |
| `0xfffffff009789b4c` | `0xfffffff0098497b4` | `110 → 110` | `5` | `AppleT8110DART.cpp`, `"%s (%p): Instance %d SID %d TTBR (0x%08x) is not valid" @%s:%d`, `"%s (%p): Instance %d SID %d TTBR (0x%08x) PA 0x%016llx != expec…`, `"%s (%p): Instance %d is not locked" @%s:%d`, +2 more |
| `0xfffffff00977fe70` | `0xfffffff00983faa0` | `74 → 74` | `4` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009780554` | `0xfffffff009840184` | `140 → 140` | `4` | `AppleT8110DART.cpp`, `"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffff009781604` | `0xfffffff009841234` | `110 → 110` | `4` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffff009782abc` | `0xfffffff0098426ec` | `336 → 336` | `4` | `write`, `read`, ` after shutdown`, ` when unavailable`, +15 more |
| `0xfffffff009783b60` | `0xfffffff009843790` | `498 → 498` | `4` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `unknown`, +1 more |
| `0xfffffff00977e22c` | `0xfffffff00983de5c` | `162 → 162` | `3` | `dart-tunables-instance-%d`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff00977e528` | `0xfffffff00983e158` | `100 → 100` | `3` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff00977f2ac` | `0xfffffff00983eedc` | `77 → 77` | `3` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff00977ff98` | `0xfffffff00983fbc8` | `168 → 168` | `3` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009782634` | `0xfffffff009842264` | `290 → 290` | `3` | `SMMU`, `DART`, ` after shutdown`, `_fatalExceptionPreGen2_2`, +26 more |
| `0xfffffff009785fb0` | `0xfffffff009845be0` | `2709 → 2709` | `3` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009788df0` | `0xfffffff009848a20` | `101 → 101` | `3` | `AppleT8110DART.cpp`, `"%s[%d]: full bypass mode not supported and bypass-%d property d…`, `"%s[%d]: page size is incorrectly configured: config %#x actual …`, `"%s[%d]: access region protection is incorrectly configured: EDT…` |
| `0xfffffff009788f84` | `0xfffffff009848bb4` | `112 → 112` | `3` | `_dartInitializeStateCapture`, `AppleT8110DART`, `(%s) %s::%s: DART state capture %p\n`, `/AppleT8110DART.cpp`, +1 more |
| `0xfffffff00977f09c` | `0xfffffff00983eccc` | `132 → 132` | `2` | `clock-protection-slice-index`, `dart-ungang-shared-ps`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff00977fac4` | `0xfffffff00983f6f4` | `90 → 90` | `2` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009780238` | `0xfffffff00983fe68` | `90 → 90` | `2` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009780784` | `0xfffffff0098403b4` | `43 → 43` | `2` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `"%s: Unsupported DART version %x" @%s:%d` |
| `0xfffffff00978094c` | `0xfffffff00984057c` | `159 → 159` | `2` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009781a1c` | `0xfffffff00984164c` | `261 → 261` | `2` | `_interruptAction`, `AppleT8110DART`, `(%s) %s::%s: DART interrupt while dirty shutdown is in progress\…`, `(%s) %s::%s: Spurious DART/SMMU interrupt: interrupt index %d\n`, +2 more |
| `0xfffffff00978367c` | `0xfffffff0098432ac` | `250 → 250` | `2` | `read`, `write`, ` after shutdown`, ` when unavailable`, +11 more |
| `0xfffffff00978491c` | `0xfffffff00984454c` | `54 → 54` | `2` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff0097849f4` | `0xfffffff009844624` | `54 → 54` | `2` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff0097858c8` | `0xfffffff0098454f8` | `159 → 159` | `2` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009785b44` | `0xfffffff009845774` | `105 → 105` | `2` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleT8110DART.cpp` |
| `0xfffffff009789144` | `0xfffffff009848d74` | `124 → 124` | `2` | `_smmuInitializeStateCapture`, `AppleT8110DART`, `(%s) %s::%s: SMMU state capture %p\n`, `/AppleT8110DART.cpp`, +1 more |
| `0xfffffff0097893fc` | `0xfffffff009849064` | `144 → 144` | `2` | `still`, `not`, `_gapfAssertState`, `AppleT8110DART`, +5 more |
| `0xfffffff009789d04` | `0xfffffff00984996c` | `67 → 67` | `2` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff00977e4f4` | `0xfffffff00983e124` | `13 → 13` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff0097808d0` | `0xfffffff009840500` | `31 → 31` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009780cfc` | `0xfffffff00984092c` | `43 → 43` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff0097818dc` | `0xfffffff00984150c` | `80 → 80` | `1` | `%s-%d`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff0097824f0` | `0xfffffff009842120` | `81 → 81` | `1` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009783ae8` | `0xfffffff009843718` | `13 → 13` | `1` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff0097855a8` | `0xfffffff0098451d8` | `47 → 47` | `1` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009785720` | `0xfffffff009845350` | `102 → 102` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009789684` | `0xfffffff0098492ec` | `13 → 13` | `1` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009789e48` | `0xfffffff009849ab0` | `122 → 122` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff00978a1f4` | `0xfffffff009849e5c` | `13 → 13` | `1` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff00978a270` | `0xfffffff009849ed8` | `13 → 13` | `1` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff00978a2ec` | `0xfffffff009849f54` | `13 → 13` | `1` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff00978a6b0` | `0xfffffff00984a318` | `12 → 12` | `1` | `AppleT8110DART.cpp`, `PSWRDIS` |
| `0xfffffff00978a6e0` | `0xfffffff00984a348` | `12 → 12` | `1` | `AppleT8110DART.cpp`, `PIOGW` |
| `0xfffffff00978a710` | `0xfffffff00984a378` | `12 → 12` | `1` | `AppleT8110DART.cpp`, `GAPF` |
| `0xfffffff00978a740` | `0xfffffff00984a3a8` | `12 → 12` | `1` | `AppleT8110DART.cpp`, `DAPF` |
| … | … | … | … | _22 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 82)</i></summary>

##### `0xfffffff00977ba50` → `0xfffffff00983b680` (1094 → 1094 instrs — refs: 'sids', 'bypass', 'bypass-address')
```diff
  0xfffffff00977ca48: ldr x8, [x19, #0xc30]
- 0xfffffff00977ca4c: mov w9, #0x5df
+ 0xfffffff00983c67c: mov w9, #0x5f4
  0xfffffff00977ca54: ldr x8, [x19, #0xc30]
- 0xfffffff00977ca58: mov w9, #0x582
+ 0xfffffff00983c688: mov w9, #0x597
  0xfffffff00977ca60: ldr x8, [x19, #0xc30]
- 0xfffffff00977ca64: mov w9, #0x5c9
+ 0xfffffff00983c694: mov w9, #0x5de
  0xfffffff00977ca6c: ldr x8, [x19, #0xc30]
- 0xfffffff00977ca70: mov w9, #0x5d3
+ 0xfffffff00983c6a0: mov w9, #0x5e8
  0xfffffff00977ca88: ldr x8, [x19, #0xc30]
- 0xfffffff00977ca8c: mov w9, #0x4f9
+ 0xfffffff00983c6bc: mov w9, #0x50e
  0xfffffff00977ca94: ldr x8, [x19, #0xc30]
- 0xfffffff00977ca98: mov w9, #0x569
+ 0xfffffff00983c6c8: mov w9, #0x57e
  0xfffffff00977caa0: ldr x8, [x19, #0xc30]
- 0xfffffff00977caa4: mov w9, #0x570
+ 0xfffffff00983c6d4: mov w9, #0x585
  0xfffffff00977caac: ldr x8, [x19, #0xc30]
- 0xfffffff00977cab0: mov w9, #0x587
+ 0xfffffff00983c6e0: mov w9, #0x59c
  0xfffffff00977cab8: ldr x8, [x19, #0xc30]
- 0xfffffff00977cabc: mov w9, #0x4f5
+ 0xfffffff00983c6ec: mov w9, #0x50a
  0xfffffff00977cac4: ldr x8, [x19, #0xc30]
- 0xfffffff00977cac8: mov w9, #0x566
+ 0xfffffff00983c6f8: mov w9, #0x57b
  0xfffffff00977cad0: ldr x8, [x19, #0xc30]
- 0xfffffff00977cad4: mov w9, #0x56c
+ 0xfffffff00983c704: mov w9, #0x581
  0xfffffff00977cadc: ldr x8, [x19, #0xc30]
- 0xfffffff00977cae0: mov w9, #0x5e4
+ 0xfffffff00983c710: mov w9, #0x5f9
  0xfffffff00977cae8: ldr x8, [x19, #0xc30]
- 0xfffffff00977caec: mov w9, #0x548
+ 0xfffffff00983c71c: mov w9, #0x55d
  0xfffffff00977caf4: ldr x8, [x19, #0xc30]
- 0xfffffff00977caf8: mov w9, #0x551
+ 0xfffffff00983c728: mov w9, #0x566
  ... (14 changed ops total, truncated)
```
##### `0xfffffff00977cb68` → `0xfffffff00983c798` (1457 → 1457 instrs — refs: 'protection-granularity', 'vm-size', 'vm-base')
```diff
  0xfffffff00977ce84: ldr x8, [x19, #0xc30]
- 0xfffffff00977ce88: mov w9, #0xe3d
+ 0xfffffff00983cab8: mov w9, #0xe4a
  0xfffffff00977d208: ldr x8, [x19, #0xc30]
- 0xfffffff00977d20c: mov w9, #0xeb8
+ 0xfffffff00983ce3c: mov w9, #0xec5
  0xfffffff00977d60c: ldr x8, [x19, #0xc30]
- 0xfffffff00977d610: mov w9, #0xf1d
+ 0xfffffff00983d240: mov w9, #0xf2a
  0xfffffff00977d6bc: ldr x8, [x19, #0xc30]
- 0xfffffff00977d6c0: mov w9, #0xf26
+ 0xfffffff00983d2f0: mov w9, #0xf33
  0xfffffff00977d768: ldr x8, [x19, #0xc30]
- 0xfffffff00977d76c: mov w9, #0xf2d
+ 0xfffffff00983d39c: mov w9, #0xf3a
  0xfffffff00977def4: ldp x13, x12, [x12]
- 0xfffffff00977def8: mov w14, #0x103e
+ 0xfffffff00983db28: mov w14, #0x104b
  0xfffffff00977df24: ldr x8, [x19, #0xc30]
- 0xfffffff00977df28: mov w9, #0xfc2
+ 0xfffffff00983db58: mov w9, #0xfcf
  0xfffffff00977df38: ldr x8, [x19, #0xc30]
- 0xfffffff00977df3c: mov w9, #0xfa3
+ 0xfffffff00983db6c: mov w9, #0xfb0
  0xfffffff00977df44: ldr x8, [x19, #0xc30]
- 0xfffffff00977df48: mov w9, #0xf0a
+ 0xfffffff00983db78: mov w9, #0xf17
  0xfffffff00977df50: ldr x8, [x19, #0xc30]
- 0xfffffff00977df54: mov w9, #0xf3f
+ 0xfffffff00983db84: mov w9, #0xf4c
  0xfffffff00977df5c: ldr x8, [x19, #0xc30]
- 0xfffffff00977df60: mov w9, #0xfe7
+ 0xfffffff00983db90: mov w9, #0xff4
  0xfffffff00977df68: ldr x8, [x19, #0xc30]
- 0xfffffff00977df6c: mov w9, #0x102f
+ 0xfffffff00983db9c: mov w9, #0x103c
  0xfffffff00977df74: ldr x8, [x19, #0xc30]
- 0xfffffff00977df78: mov w9, #0xfde
+ 0xfffffff00983dba8: mov w9, #0xfeb
  0xfffffff00977df88: cbnz w9, 0xfffffff00977dffc
- 0xfffffff00977df8c: mov w9, #0xf47
+ 0xfffffff00983dbbc: mov w9, #0xf54
  ... (14 changed ops total, truncated)
```
##### `0xfffffff00977e6b8` → `0xfffffff00983e2e8` (633 → 633 instrs — refs: 'dual-vc-llt-workaround-%d', 'filter-data-instance-%d', 'dapf-instance-%d')
```diff
  0xfffffff00977ef10: ldr x8, [x19, #0xc30]
- 0xfffffff00977ef14: mov w9, #0x12a7
+ 0xfffffff00983eb44: mov w9, #0x12b4
  0xfffffff00977ef38: ldp x10, x11, [x11]
- 0xfffffff00977ef3c: mov w12, #0x12d3
+ 0xfffffff00983eb6c: mov w12, #0x12e0
  0xfffffff00977ef64: ldp x11, x10, [x13, #0x8]
- 0xfffffff00977ef68: mov w12, #0x1358
+ 0xfffffff00983eb98: mov w12, #0x1365
  0xfffffff00977ef90: ldr x8, [x19, #0xc30]
- 0xfffffff00977ef94: mov w9, #0x1319
+ 0xfffffff00983ebc4: mov w9, #0x1326
  0xfffffff00977ef9c: ldr x8, [x19, #0xc30]
- 0xfffffff00977efa0: mov w9, #0x134c
+ 0xfffffff00983ebd0: mov w9, #0x1359
  0xfffffff00977efa8: ldr x8, [x19, #0xc30]
- 0xfffffff00977efac: mov w9, #0x1348
+ 0xfffffff00983ebdc: mov w9, #0x1355
  0xfffffff00977efb4: ldr x8, [x19, #0xc30]
- 0xfffffff00977efb8: mov w9, #0x1353
+ 0xfffffff00983ebe8: mov w9, #0x1360
  0xfffffff00977efd8: ldr x8, [x19, #0xc30]
- 0xfffffff00977efdc: mov w9, #0x12a3
+ 0xfffffff00983ec0c: mov w9, #0x12b0
  0xfffffff00977efe4: ldr x8, [x19, #0xc30]
- 0xfffffff00977efe8: mov w9, #0x12dc
+ 0xfffffff00983ec18: mov w9, #0x12e9
  0xfffffff00977f010: ldr x8, [x19, #0xc30]
- 0xfffffff00977f014: mov w9, #0x12b0
+ 0xfffffff00983ec44: mov w9, #0x12bd
  0xfffffff00977f01c: ldr x8, [x19, #0xc30]
- 0xfffffff00977f020: mov w9, #0x12ea
+ 0xfffffff00983ec50: mov w9, #0x12f7
  0xfffffff00977f028: ldr x8, [x19, #0xc30]
- 0xfffffff00977f02c: mov w9, #0x12b7
+ 0xfffffff00983ec5c: mov w9, #0x12c4
  0xfffffff00977f034: ldr x8, [x19, #0xc30]
- 0xfffffff00977f038: mov w9, #0x12bb
+ 0xfffffff00983ec68: mov w9, #0x12c8
  0xfffffff00977f040: ldr x8, [x19, #0xc30]
- 0xfffffff00977f044: mov w9, #0x12bd
+ 0xfffffff00983ec74: mov w9, #0x12ca
  ... (14 changed ops total, truncated)
```
##### `0xfffffff00977aff8` → `0xfffffff00983ac28` (662 → 662 instrs — refs: 'start', 'AppleT8110DART', '(%s) %s::%s: Full state capture log option ignored -- requir')
```diff
  0xfffffff00977b9a4: ldr w9, [x21]
- 0xfffffff00977b9a8: mov w10, #0xb5
+ 0xfffffff00983b5d8: mov w10, #0xc7
  0xfffffff00977b9c8: ldr x8, [x19, #0xc30]
- 0xfffffff00977b9cc: mov w9, #0xc2
+ 0xfffffff00983b5fc: mov w9, #0xd4
  0xfffffff00977b9d4: ldr x8, [x19, #0xc30]
- 0xfffffff00977b9d8: mov w9, #0x110
+ 0xfffffff00983b608: mov w9, #0x125
  0xfffffff00977b9e0: ldr x8, [x19, #0xc30]
- 0xfffffff00977b9e4: mov w9, #0x6d
+ 0xfffffff00983b614: mov w9, #0x7f
  0xfffffff00977b9ec: ldr x8, [x19, #0xc30]
- 0xfffffff00977b9f0: mov w9, #0x7d
+ 0xfffffff00983b620: mov w9, #0x8f
  0xfffffff00977b9f8: ldr x8, [x19, #0xc30]
- 0xfffffff00977b9fc: mov w9, #0x81
+ 0xfffffff00983b62c: mov w9, #0x93
  0xfffffff00977ba04: ldr x8, [x19, #0xc30]
- 0xfffffff00977ba08: mov w9, #0x82
+ 0xfffffff00983b638: mov w9, #0x94
  0xfffffff00977ba10: ldr x8, [x19, #0xc30]
- 0xfffffff00977ba14: mov w9, #0x87
+ 0xfffffff00983b644: mov w9, #0x99
  0xfffffff00977ba1c: ldr x8, [x19, #0xc30]
- 0xfffffff00977ba20: mov w9, #0x8c
+ 0xfffffff00983b650: mov w9, #0x9e
  0xfffffff00977ba2c: ldr x8, [x19, #0xc30]
- 0xfffffff00977ba30: mov w9, #0xc6
+ 0xfffffff00983b660: mov w9, #0xd8
```
##### `0xfffffff00977f580` → `0xfffffff00983f1b0` (256 → 256 instrs — refs: '_prepareForPowerDown', 'AppleT8110DART', '(%s) %s::%s: TLIMITs clamped. Client reset required!\n')
```diff
  0xfffffff00977f7f0: ldr x8, [x19, #0xc30]
- 0xfffffff00977f7f4: mov w9, #0xd35
+ 0xfffffff00983f424: mov w9, #0xd46
  0xfffffff00977f8d0: ldr x8, [x19, #0xc30]
- 0xfffffff00977f8d4: mov w9, #0x375
+ 0xfffffff00983f504: mov w9, #0x378
  0xfffffff00977f8dc: ldr x8, [x19, #0xc30]
- 0xfffffff00977f8e0: mov w9, #0x36f
+ 0xfffffff00983f510: mov w9, #0x372
  0xfffffff00977f8e8: ldr x8, [x19, #0xc30]
- 0xfffffff00977f8ec: mov w9, #0x37f
+ 0xfffffff00983f51c: mov w9, #0x382
  0xfffffff00977f90c: ldr x8, [x19, #0xc30]
- 0xfffffff00977f910: mov w9, #0xd21
+ 0xfffffff00983f540: mov w9, #0xd32
  0xfffffff00977f918: ldr x8, [x19, #0xc30]
- 0xfffffff00977f91c: mov w9, #0xd22
+ 0xfffffff00983f54c: mov w9, #0xd33
  0xfffffff00977f924: ldr x8, [x19, #0xc30]
- 0xfffffff00977f928: mov w9, #0xd23
+ 0xfffffff00983f558: mov w9, #0xd34
  0xfffffff00977f930: ldr x8, [x19, #0xc30]
- 0xfffffff00977f934: mov w9, #0xd84
+ 0xfffffff00983f564: mov w9, #0xd93
  0xfffffff00977f940: ldr w9, [x19, #0x14d8]
- 0xfffffff00977f944: mov w10, #0xd79
+ 0xfffffff00983f574: mov w10, #0xd8a
  0xfffffff00977f96c: ldr x8, [x19, #0xc30]
- 0xfffffff00977f970: mov w9, #0xd2b
+ 0xfffffff00983f5a0: mov w9, #0xd3c
```
##### `0xfffffff00978104c` → `0xfffffff009840c7c` (177 → 177 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffff009781270: ldr x8, [x19, #0xc30]
- 0xfffffff009781274: mov w9, #0x3d1
+ 0xfffffff009840ea4: mov w9, #0x3e6
  0xfffffff00978127c: ldr x8, [x19, #0xc30]
- 0xfffffff009781280: mov w9, #0x3cc
+ 0xfffffff009840eb0: mov w9, #0x3e1
  0xfffffff009781288: ldr x8, [x19, #0xc30]
- 0xfffffff00978128c: mov w9, #0x3d0
+ 0xfffffff009840ebc: mov w9, #0x3e5
  0xfffffff009781294: ldr x8, [x19, #0xc30]
- 0xfffffff009781298: mov w9, #0x3d5
+ 0xfffffff009840ec8: mov w9, #0x3ea
  0xfffffff0097812b0: ldr x8, [x19, #0xc30]
- 0xfffffff0097812b4: mov w9, #0x3fa
+ 0xfffffff009840ee4: mov w9, #0x40f
  0xfffffff0097812d4: ldr x8, [x19, #0xc30]
- 0xfffffff0097812d8: mov w9, #0x3ff
+ 0xfffffff009840f08: mov w9, #0x414
  0xfffffff0097812f8: ldr x8, [x19, #0xc30]
- 0xfffffff0097812fc: mov w9, #0x3ef
+ 0xfffffff009840f2c: mov w9, #0x404
  0xfffffff009781304: ldr x8, [x19, #0xc30]
- 0xfffffff009781308: mov w9, #0x3f3
+ 0xfffffff009840f38: mov w9, #0x408
```
##### `0xfffffff009784acc` → `0xfffffff0098446fc` (340 → 340 instrs — refs: 'AppleT8110DART.cpp', 'no ', '"%s (%p): Secondary exception DART instance %u %sSID %d" @%s')
```diff
  0xfffffff009784c28: ldr x8, [x19, #0xc30]
- 0xfffffff009784c2c: mov w9, #0xade
+ 0xfffffff00984485c: mov w9, #0xaf3
  0xfffffff009784f14: ldr x8, [x19, #0xc30]
- 0xfffffff009784f18: mov w9, #0xabc
+ 0xfffffff009844b48: mov w9, #0xad1
  0xfffffff009784f20: ldr x8, [x19, #0xc30]
- 0xfffffff009784f24: mov w9, #0xabd
+ 0xfffffff009844b54: mov w9, #0xad2
  0xfffffff009784f2c: ldr x8, [x19, #0xc30]
- 0xfffffff009784f30: mov w9, #0xabe
+ 0xfffffff009844b60: mov w9, #0xad3
  0xfffffff009784f38: ldr x8, [x19, #0xc30]
- 0xfffffff009784f3c: mov w9, #0xabf
+ 0xfffffff009844b6c: mov w9, #0xad4
  0xfffffff009784f60: ldr x8, [x19, #0xc30]
- 0xfffffff009784f64: mov w9, #0xae1
+ 0xfffffff009844b94: mov w9, #0xaf6
  0xfffffff009784f84: ldr x8, [x19, #0xc30]
- 0xfffffff009784f88: mov w9, #0xb02
+ 0xfffffff009844bb8: mov w9, #0xb17
  0xfffffff009784fdc: ldr x8, [x28]
- 0xfffffff009784fe0: mov w9, #0xb2c
+ 0xfffffff009844c10: mov w9, #0xb41
```
##### `0xfffffff009788a58` → `0xfffffff009848688` (230 → 230 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed', '/AppleT8110DART.cpp')
```diff
  0xfffffff009788d70: ldr x8, [x0, #0xc30]
- 0xfffffff009788d74: mov w9, #0x4f0
+ 0xfffffff0098489a4: mov w9, #0x4f3
  0xfffffff009788d94: ldr x8, [x0, #0xc30]
- 0xfffffff009788d98: mov w9, #0x4e9
+ 0xfffffff0098489c8: mov w9, #0x4ec
  0xfffffff009788da0: ldr x8, [x0, #0xc30]
- 0xfffffff009788da4: mov w9, #0x4ea
+ 0xfffffff0098489d4: mov w9, #0x4ed
  0xfffffff009788dac: ldr x8, [x0, #0xc30]
- 0xfffffff009788db0: mov w9, #0x4eb
+ 0xfffffff0098489e0: mov w9, #0x4ee
  0xfffffff009788db8: ldr x8, [x0, #0xc30]
- 0xfffffff009788dbc: mov w9, #0x4ec
+ 0xfffffff0098489ec: mov w9, #0x4ef
  0xfffffff009788dc4: ldr x8, [x0, #0xc30]
- 0xfffffff009788dc8: mov w9, #0x4ed
+ 0xfffffff0098489f8: mov w9, #0x4f0
  0xfffffff009788dd0: ldr x8, [x0, #0xc30]
- 0xfffffff009788dd4: mov w9, #0x13f2
+ 0xfffffff009848a04: mov w9, #0x13ff
  0xfffffff009788ddc: ldr x8, [x0, #0xc30]
- 0xfffffff009788de0: mov w9, #0x13f5
+ 0xfffffff009848a10: mov w9, #0x1402
```
##### `0xfffffff009781310` → `0xfffffff009840f40` (189 → 189 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffff00978150c: ldr x8, [x19, #0xc30]
- 0xfffffff009781510: mov w9, #0x40e
+ 0xfffffff009841140: mov w9, #0x423
  0xfffffff009781540: ldr x8, [x19, #0xc30]
- 0xfffffff009781544: mov w9, #0x439
+ 0xfffffff009841174: mov w9, #0x44e
  0xfffffff009781568: ldr x8, [x19, #0xc30]
- 0xfffffff00978156c: mov w9, #0x45d
+ 0xfffffff00984119c: mov w9, #0x472
  0xfffffff00978158c: ldr x8, [x19, #0xc30]
- 0xfffffff009781590: mov w9, #0x424
+ 0xfffffff0098411c0: mov w9, #0x439
  0xfffffff0097815c0: ldr x8, [x19, #0xc30]
- 0xfffffff0097815c4: mov w9, #0x434
+ 0xfffffff0098411f4: mov w9, #0x449
  0xfffffff0097815d4: add x9, x9, #0x7f1
- 0xfffffff0097815d8: mov w10, #0x445
+ 0xfffffff009841208: mov w10, #0x45a
```
##### `0xfffffff009782188` → `0xfffffff009841db8` (216 → 216 instrs — refs: 'AppleT8110DART.cpp', '"%s (%p): Segment table changed: md %p page %#x segmentRefs[', '/AppleT8110DART.cpp')
```diff
  0xfffffff009782414: ldr x8, [x19, #0xc30]
- 0xfffffff009782418: mov w9, #0x62d
+ 0xfffffff009842048: mov w9, #0x642
  0xfffffff009782420: ldr x8, [x19, #0xc30]
- 0xfffffff009782424: mov w9, #0x667
+ 0xfffffff009842054: mov w9, #0x67c
  0xfffffff00978242c: ldr x8, [x19, #0xc30]
- 0xfffffff009782430: mov w9, #0x62f
+ 0xfffffff009842060: mov w9, #0x644
  0xfffffff009782454: ldr x9, [x12]
- 0xfffffff009782458: mov w11, #0x673
+ 0xfffffff009842088: mov w11, #0x688
  0xfffffff009782488: ldr x8, [x19, #0xc30]
- 0xfffffff00978248c: mov w9, #0x655
+ 0xfffffff0098420bc: mov w9, #0x66a
  0xfffffff0097824b8: ldr x10, [x11]
- 0xfffffff0097824bc: mov w12, #0x65b
+ 0xfffffff0098420ec: mov w12, #0x670
```
##### `0xfffffff0097803a0` → `0xfffffff00983ffd0` (109 → 109 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffff0097804e4: ldr x8, [x19, #0xc30]
- 0xfffffff0097804e8: mov w9, #0x270
+ 0xfffffff009840118: mov w9, #0x285
  0xfffffff0097804f0: ldr x8, [x19, #0xc30]
- 0xfffffff0097804f4: mov w9, #0x279
+ 0xfffffff009840124: mov w9, #0x28e
  0xfffffff0097804fc: ldr x8, [x19, #0xc30]
- 0xfffffff009780500: mov w9, #0x27a
+ 0xfffffff009840130: mov w9, #0x28f
  0xfffffff009780508: ldr x8, [x19, #0xc30]
- 0xfffffff00978050c: mov w9, #0x27b
+ 0xfffffff00984013c: mov w9, #0x290
  0xfffffff00978052c: ldr x8, [x19, #0xc30]
- 0xfffffff009780530: mov w9, #0x26c
+ 0xfffffff009840160: mov w9, #0x281
```
##### `0xfffffff009780da8` → `0xfffffff0098409d8` (144 → 144 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffff009780f6c: ldr x8, [x19, #0xc30]
- 0xfffffff009780f70: mov w9, #0x391
+ 0xfffffff009840ba0: mov w9, #0x3a6
  0xfffffff009780f88: ldr x8, [x19, #0xc30]
- 0xfffffff009780f8c: mov w9, #0x3b6
+ 0xfffffff009840bbc: mov w9, #0x3cb
  0xfffffff009780fac: ldr x8, [x19, #0xc30]
- 0xfffffff009780fb0: mov w9, #0x3bb
+ 0xfffffff009840be0: mov w9, #0x3d0
  0xfffffff009780fd0: ldr x8, [x19, #0xc30]
- 0xfffffff009780fd4: mov w9, #0x3ab
+ 0xfffffff009840c04: mov w9, #0x3c0
  0xfffffff009780fdc: ldr x8, [x19, #0xc30]
- 0xfffffff009780fe0: mov w9, #0x3af
+ 0xfffffff009840c10: mov w9, #0x3c4
```
##### `0xfffffff009781f94` → `0xfffffff009841bc4` (125 → 125 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: VERIFY failed', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff00978211c: ldr x8, [x19, #0xc30]
- 0xfffffff009782120: mov w9, #0xce6
+ 0xfffffff009841d50: mov w9, #0xcf7
  0xfffffff009782140: ldr x8, [x19, #0xc30]
- 0xfffffff009782144: mov w9, #0xcc7
+ 0xfffffff009841d74: mov w9, #0xcdc
  0xfffffff00978214c: ldr x8, [x19, #0xc30]
- 0xfffffff009782150: mov w9, #0xcc8
+ 0xfffffff009841d80: mov w9, #0xcdd
  0xfffffff009782158: ldr x8, [x19, #0xc30]
- 0xfffffff00978215c: mov w9, #0xcc9
+ 0xfffffff009841d8c: mov w9, #0xcde
  0xfffffff009782164: ldr x8, [x19, #0xc30]
- 0xfffffff009782168: mov w9, #0xcd6
+ 0xfffffff009841d98: mov w9, #0xce9
```
##### `0xfffffff009782ffc` → `0xfffffff009842c2c` (416 → 416 instrs — refs: 'SMMU', 'DART', ' after shutdown')
```diff
  0xfffffff009783354: ldrsw x16, [x17, x16, lsl #2]
- 0xfffffff009783358: adr x17, 0xfffffff009783358
+ 0xfffffff009842f88: adr x17, 0xfffffff009842f88
  0xfffffff0097834f4: ldr w9, [x21, #0x10]
- 0xfffffff0097834f8: mov w10, #0x7b0
+ 0xfffffff009843128: mov w10, #0x7c5
  0xfffffff00978356c: ldr w9, [x21, #0x10]
- 0xfffffff009783570: mov w10, #0x7c1
+ 0xfffffff0098431a0: mov w10, #0x7d6
  0xfffffff0097835ac: ldr x8, [x19, #0xc30]
- 0xfffffff0097835b0: mov w9, #0x7f5
+ 0xfffffff0098431e0: mov w9, #0x80a
  0xfffffff0097835fc: ldr w9, [x21, #0x10]
- 0xfffffff009783600: mov w10, #0x831
+ 0xfffffff009843230: mov w10, #0x846
```
##### `0xfffffff009785ce8` → `0xfffffff009845918` (178 → 178 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed', '/AppleT8110DART.cpp')
```diff
  0xfffffff009785f50: ldr x8, [x19, #0xc30]
- 0xfffffff009785f54: mov w9, #0x4b9
+ 0xfffffff009845b84: mov w9, #0x4bc
  0xfffffff009785f5c: ldr x8, [x19, #0xc30]
- 0xfffffff009785f60: mov w9, #0x4b8
+ 0xfffffff009845b90: mov w9, #0x4bb
  0xfffffff009785f68: ldr x8, [x19, #0xc30]
- 0xfffffff009785f6c: mov w9, #0x4b7
+ 0xfffffff009845b9c: mov w9, #0x4ba
  0xfffffff009785f74: ldr x8, [x19, #0xc30]
- 0xfffffff009785f78: mov w9, #0x4b6
+ 0xfffffff009845ba8: mov w9, #0x4b9
  0xfffffff009785f98: ldr x8, [x19, #0xc30]
- 0xfffffff009785f9c: mov w9, #0x14a6
+ 0xfffffff009845bcc: mov w9, #0x14b3
```
##### `0xfffffff009789b4c` → `0xfffffff0098497b4` (110 → 110 instrs — refs: 'AppleT8110DART.cpp', '"%s (%p): Instance %d SID %d TTBR (0x%08x) is not valid" @%s', '"%s (%p): Instance %d SID %d TTBR (0x%08x) PA 0x%016llx != e')
```diff
  0xfffffff009789c48: ldr x8, [x19, #0xc30]
- 0xfffffff009789c4c: mov w9, #0xdbe
+ 0xfffffff0098498b4: mov w9, #0xdcb
  0xfffffff009789c7c: ldr x10, [x10, #0x18]
- 0xfffffff009789c80: mov w11, #0xdc5
+ 0xfffffff0098498e8: mov w11, #0xdd2
  0xfffffff009789cac: ldr x8, [x19, #0xc30]
- 0xfffffff009789cb0: mov w9, #0xdb5
+ 0xfffffff009849918: mov w9, #0xdc2
  0xfffffff009789cd4: ldr x8, [x19, #0xc30]
- 0xfffffff009789cd8: mov w9, #0xda3
+ 0xfffffff009849940: mov w9, #0xdb0
  0xfffffff009789ce0: ldr x8, [x19, #0xc30]
- 0xfffffff009789ce4: mov w9, #0xda4
+ 0xfffffff00984994c: mov w9, #0xdb1
```
##### `0xfffffff00977fe70` → `0xfffffff00983faa0` (74 → 74 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff00977ff50: ldr x8, [x19, #0xc30]
- 0xfffffff00977ff54: mov w9, #0x23f
+ 0xfffffff00983fb84: mov w9, #0x254
  0xfffffff00977ff5c: ldr x8, [x19, #0xc30]
- 0xfffffff00977ff60: mov w9, #0x241
+ 0xfffffff00983fb90: mov w9, #0x256
  0xfffffff00977ff68: ldr x8, [x19, #0xc30]
- 0xfffffff00977ff6c: mov w9, #0x240
+ 0xfffffff00983fb9c: mov w9, #0x255
  0xfffffff00977ff74: ldr x8, [x19, #0xc30]
- 0xfffffff00977ff78: mov w9, #0x242
+ 0xfffffff00983fba8: mov w9, #0x257
```
##### `0xfffffff009780554` → `0xfffffff009840184` (140 → 140 instrs — refs: 'AppleT8110DART.cpp', '"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d', '/AppleT8110DART.cpp')
```diff
  0xfffffff00978061c: ldr x8, [x19, #0xc30]
- 0xfffffff009780620: mov w9, #0x29b
+ 0xfffffff009840250: mov w9, #0x2b0
  0xfffffff00978072c: ldr x8, [x19, #0xc30]
- 0xfffffff009780730: mov w9, #0x289
+ 0xfffffff009840360: mov w9, #0x29e
  0xfffffff009780750: ldr x8, [x19, #0xc30]
- 0xfffffff009780754: mov w9, #0x28f
+ 0xfffffff009840384: mov w9, #0x2a4
  0xfffffff009780778: ldr x8, [x19, #0xc30]
- 0xfffffff00978077c: mov w9, #0x2a8
+ 0xfffffff0098403ac: mov w9, #0x2bd
```
##### `0xfffffff009781604` → `0xfffffff009841234` (110 → 110 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffff00978174c: ldr x8, [x19, #0xc30]
- 0xfffffff009781750: mov w9, #0x469
+ 0xfffffff009841380: mov w9, #0x47e
  0xfffffff009781780: ldr x8, [x19, #0xc30]
- 0xfffffff009781784: mov w9, #0x489
+ 0xfffffff0098413b4: mov w9, #0x49e
  0xfffffff0097817a4: ldr x8, [x19, #0xc30]
- 0xfffffff0097817a8: mov w9, #0x47b
+ 0xfffffff0098413d8: mov w9, #0x490
  0xfffffff0097817b0: ldr x8, [x19, #0xc30]
- 0xfffffff0097817b4: mov w9, #0x47f
+ 0xfffffff0098413e4: mov w9, #0x494
```
##### `0xfffffff009782abc` → `0xfffffff0098426ec` (336 → 336 instrs — refs: 'write', 'read', ' after shutdown')
```diff
  0xfffffff009782f54: ldr x8, [x19, #0xc30]
- 0xfffffff009782f58: mov w9, #0x860
+ 0xfffffff009842b88: mov w9, #0x875
  0xfffffff009782f64: ldr x8, [x19, #0xc30]
- 0xfffffff009782f68: mov w9, #0x8df
+ 0xfffffff009842b98: mov w9, #0x8f4
  0xfffffff009782f84: bl 0xfffffff00978af50
- 0xfffffff009782f88: mov w8, #0x8d9
+ 0xfffffff009842bb8: mov w8, #0x8ee
  0xfffffff009782fbc: ldp w15, w16, [sp, #0xb8]
- 0xfffffff009782fc0: mov w17, #0x8d4
+ 0xfffffff009842bf0: mov w17, #0x8e9
```
##### `0xfffffff009783b60` → `0xfffffff009843790` (498 → 498 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffff00978427c: ldr x8, [x19, #0xc30]
- 0xfffffff009784280: mov w9, #0x97b
+ 0xfffffff009843eb0: mov w9, #0x990
  0xfffffff009784288: ldr x8, [x19, #0xc30]
- 0xfffffff00978428c: mov w9, #0xa25
+ 0xfffffff009843ebc: mov w9, #0xa3a
  0xfffffff009784294: ldr x8, [x19, #0xc30]
- 0xfffffff009784298: mov w9, #0x9d8
+ 0xfffffff009843ec8: mov w9, #0x9ed
  0xfffffff0097842e4: ldr w9, [x21, #0x10]
- 0xfffffff0097842e8: mov w10, #0x9fa
+ 0xfffffff009843f18: mov w10, #0xa0f
```
##### `0xfffffff00977e22c` → `0xfffffff00983de5c` (162 → 162 instrs — refs: 'dart-tunables-instance-%d', '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff00977e474: ldr x8, [x19, #0xc30]
- 0xfffffff00977e478: mov w9, #0x1055
+ 0xfffffff00983e0a8: mov w9, #0x1062
  0xfffffff00977e480: ldr x8, [x19, #0xc30]
- 0xfffffff00977e484: mov w9, #0x105b
+ 0xfffffff00983e0b4: mov w9, #0x1068
  0xfffffff00977e490: ldr x8, [x19, #0xc30]
- 0xfffffff00977e494: mov w9, #0x1069
+ 0xfffffff00983e0c4: mov w9, #0x1076
```
##### `0xfffffff00977e528` → `0xfffffff00983e158` (100 → 100 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff00977e67c: ldr x8, [x20, #0xc30]
- 0xfffffff00977e680: mov w9, #0x142e
+ 0xfffffff00983e2b0: mov w9, #0x143b
  0xfffffff00977e6a0: ldr x8, [x20, #0xc30]
- 0xfffffff00977e6a4: mov w9, #0x142a
+ 0xfffffff00983e2d4: mov w9, #0x1437
  0xfffffff00977e6ac: ldr x8, [x20, #0xc30]
- 0xfffffff00977e6b0: mov w9, #0x1435
+ 0xfffffff00983e2e0: mov w9, #0x1442
```
##### `0xfffffff00977f2ac` → `0xfffffff00983eedc` (77 → 77 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff00977f3a4: ldr x8, [x19, #0xc30]
- 0xfffffff00977f3a8: mov w9, #0x1501
+ 0xfffffff00983efd8: mov w9, #0x1549
  0xfffffff00977f3b0: ldr x8, [x19, #0xc30]
- 0xfffffff00977f3b4: mov w9, #0x1506
+ 0xfffffff00983efe4: mov w9, #0x154e
  0xfffffff00977f3bc: ldr x8, [x19, #0xc30]
- 0xfffffff00977f3c0: mov w9, #0x150c
+ 0xfffffff00983eff0: mov w9, #0x1554
```
##### `0xfffffff00977ff98` → `0xfffffff00983fbc8` (168 → 168 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff0097801fc: ldr x8, [x20, #0xc30]
- 0xfffffff009780200: mov w9, #0x2d0
+ 0xfffffff00983fe30: mov w9, #0x2e5
  0xfffffff009780208: ldr x8, [x20, #0xc30]
- 0xfffffff00978020c: mov w9, #0x2e6
+ 0xfffffff00983fe3c: mov w9, #0x2fb
  0xfffffff009780214: ldr x8, [x20, #0xc30]
- 0xfffffff009780218: mov w9, #0x2d7
+ 0xfffffff00983fe48: mov w9, #0x2ec
```
##### `0xfffffff009782634` → `0xfffffff009842264` (290 → 290 instrs — refs: 'SMMU', 'DART', ' after shutdown')
```diff
  0xfffffff0097829f8: ldr w9, [x22, #0x10]
- 0xfffffff0097829fc: mov w10, #0x6f6
+ 0xfffffff00984262c: mov w10, #0x70b
  0xfffffff009782a34: ldr x8, [x19, #0xc30]
- 0xfffffff009782a38: mov w9, #0x71e
+ 0xfffffff009842668: mov w9, #0x733
  0xfffffff009782a80: ldr w9, [x22, #0x10]
- 0xfffffff009782a84: mov w10, #0x750
+ 0xfffffff0098426b4: mov w10, #0x765
```
##### `0xfffffff009785fb0` → `0xfffffff009845be0` (2709 → 2709 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff0097889c8: ldr x8, [x19, #0xc30]
- 0xfffffff0097889cc: mov w9, #0x390
+ 0xfffffff0098485fc: mov w9, #0x393
  0xfffffff0097889d4: ldr x8, [x19, #0xc30]
- 0xfffffff0097889d8: mov w9, #0x3a2
+ 0xfffffff009848608: mov w9, #0x3a5
  0xfffffff0097889e0: ldr x8, [x19, #0xc30]
- 0xfffffff0097889e4: mov w9, #0x39c
+ 0xfffffff009848614: mov w9, #0x39f
```
##### `0xfffffff009788df0` → `0xfffffff009848a20` (101 → 101 instrs — refs: 'AppleT8110DART.cpp', '"%s[%d]: full bypass mode not supported and bypass-%d proper', '"%s[%d]: page size is incorrectly configured: config %#x act')
```diff
  0xfffffff009788efc: ldr x8, [x20, #0xc30]
- 0xfffffff009788f00: mov w9, #0x1091
+ 0xfffffff009848b30: mov w9, #0x109e
  0xfffffff009788f30: ldr w10, [x20, #0x9a4]
- 0xfffffff009788f34: mov w11, #0x107e
+ 0xfffffff009848b64: mov w11, #0x108b
  0xfffffff009788f60: add x9, x9, #0x7f1
- 0xfffffff009788f64: mov w10, #0x1086
+ 0xfffffff009848b94: mov w10, #0x1093
```
##### `0xfffffff009788f84` → `0xfffffff009848bb4` (112 → 112 instrs — refs: '_dartInitializeStateCapture', 'AppleT8110DART', '(%s) %s::%s: DART state capture %p\n')
```diff
  0xfffffff009789108: ldr x8, [x19, #0xc30]
- 0xfffffff00978910c: mov w9, #0x119e
+ 0xfffffff009848d3c: mov w9, #0x11ab
  0xfffffff009789114: ldr x8, [x19, #0xc30]
- 0xfffffff009789118: mov w9, #0x11a6
+ 0xfffffff009848d48: mov w9, #0x11b3
  0xfffffff009789120: ldr x8, [x19, #0xc30]
- 0xfffffff009789124: mov w9, #0x11ab
+ 0xfffffff009848d54: mov w9, #0x11b8
```
##### `0xfffffff00977f09c` → `0xfffffff00983eccc` (132 → 132 instrs — refs: 'clock-protection-slice-index', 'dart-ungang-shared-ps', '/AppleT8110DART.cpp')
```diff
  0xfffffff00977f274: ldr x8, [x19, #0xc30]
- 0xfffffff00977f278: mov w9, #0x14e7
+ 0xfffffff00983eea8: mov w9, #0x14f4
  0xfffffff00977f2a0: ldr x8, [x19, #0xc30]
- 0xfffffff00977f2a4: mov w9, #0x14dd
+ 0xfffffff00983eed4: mov w9, #0x14ea
```
##### `0xfffffff00977fac4` → `0xfffffff00983f6f4` (90 → 90 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff00977fbfc: ldr x8, [x21, #0xc30]
- 0xfffffff00977fc00: mov w9, #0x1d1
+ 0xfffffff00983f830: mov w9, #0x1e6
  0xfffffff00977fc20: ldr x8, [x21, #0xc30]
- 0xfffffff00977fc24: mov w9, #0x1e4
+ 0xfffffff00983f854: mov w9, #0x1f9
```
##### `0xfffffff009780238` → `0xfffffff00983fe68` (90 → 90 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff009780370: ldr x8, [x19, #0xc30]
- 0xfffffff009780374: mov w9, #0x325
+ 0xfffffff00983ffa4: mov w9, #0x33a
  0xfffffff00978037c: ldr x8, [x19, #0xc30]
- 0xfffffff009780380: mov w9, #0x359
+ 0xfffffff00983ffb0: mov w9, #0x36e
```
##### `0xfffffff009780784` → `0xfffffff0098403b4` (43 → 43 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffff0097807e8: ldr x8, [x0, #0xc30]
- 0xfffffff0097807ec: mov w9, #0x10a8
+ 0xfffffff00984041c: mov w9, #0x10b5
  0xfffffff00978080c: ldr x9, [x0, #0xc30]
- 0xfffffff009780810: mov w10, #0x10c9
+ 0xfffffff009840440: mov w10, #0x10d6
```
##### `0xfffffff00978094c` → `0xfffffff00984057c` (159 → 159 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff009780b98: ldr x8, [x19, #0xc30]
- 0xfffffff009780b9c: mov w9, #0xcaf
+ 0xfffffff0098407cc: mov w9, #0xcc4
  0xfffffff009780bbc: ldr x8, [x19, #0xc30]
- 0xfffffff009780bc0: mov w9, #0xc98
+ 0xfffffff0098407f0: mov w9, #0xcad
```
##### `0xfffffff009781a1c` → `0xfffffff00984164c` (261 → 261 instrs — refs: '_interruptAction', 'AppleT8110DART', '(%s) %s::%s: DART interrupt while dirty shutdown is in progr')
```diff
  0xfffffff009781df4: ldr x8, [x19, #0xc30]
- 0xfffffff009781df8: mov w9, #0xc00
+ 0xfffffff009841a28: mov w9, #0xc15
  0xfffffff009781e24: ldr x8, [x19, #0xc30]
- 0xfffffff009781e28: mov w9, #0xc29
+ 0xfffffff009841a58: mov w9, #0xc3e
```
##### `0xfffffff00978367c` → `0xfffffff0098432ac` (250 → 250 instrs — refs: 'read', 'write', ' after shutdown')
```diff
  0xfffffff009783a18: ldr x8, [x19, #0xc30]
- 0xfffffff009783a1c: mov w9, #0x8f8
+ 0xfffffff00984364c: mov w9, #0x90d
  0xfffffff009783a3c: bl 0xfffffff00978af00
- 0xfffffff009783a40: mov w8, #0x952
+ 0xfffffff009843670: mov w8, #0x967
```
##### `0xfffffff00978491c` → `0xfffffff00984454c` (54 → 54 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff0097849c4: ldr x8, [x22, #0xc30]
- 0xfffffff0097849c8: mov w9, #0x359
+ 0xfffffff0098445f8: mov w9, #0x35c
  0xfffffff0097849d0: ldr x8, [x22, #0xc30]
- 0xfffffff0097849d4: mov w9, #0x35a
+ 0xfffffff009844604: mov w9, #0x35d
```
##### `0xfffffff0097849f4` → `0xfffffff009844624` (54 → 54 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff009784a9c: ldr x8, [x22, #0xc30]
- 0xfffffff009784aa0: mov w9, #0x360
+ 0xfffffff0098446d0: mov w9, #0x363
  0xfffffff009784aa8: ldr x8, [x22, #0xc30]
- 0xfffffff009784aac: mov w9, #0x361
+ 0xfffffff0098446dc: mov w9, #0x364
```
##### `0xfffffff0097858c8` → `0xfffffff0098454f8` (159 → 159 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff009785b14: ldr x8, [x19, #0xc30]
- 0xfffffff009785b18: mov w9, #0x123e
+ 0xfffffff009845748: mov w9, #0x124b
  0xfffffff009785b20: ldr x8, [x19, #0xc30]
- 0xfffffff009785b24: mov w9, #0x125b
+ 0xfffffff009845754: mov w9, #0x1268
```
##### `0xfffffff009785b44` → `0xfffffff009845774` (105 → 105 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed', '/AppleT8110DART.cpp')
```diff
  0xfffffff009785cb0: ldr x8, [x19, #0xc30]
- 0xfffffff009785cb4: mov w9, #0x4c8
+ 0xfffffff0098458e4: mov w9, #0x4cb
  0xfffffff009785cd4: ldr x8, [x19, #0xc30]
- 0xfffffff009785cd8: mov w9, #0x148c
+ 0xfffffff009845908: mov w9, #0x1499
```
</details>

#### Added Functions (2)

| New VA | Instrs | Referenced Strings |
| :--- | ---: | :--- |
| `0xfffffff00984902c` | `7` | — |
| `0xfffffff009849048` | `7` | — |

## `com.apple.driver.AudioSharedDARTMapperProxy` — 🔄 CHANGED

- **Fileset VM**: `0xfffffff007d4d120` → `0xfffffff007d82740`
- **Semantic Strings**: `32` → `32` (+0 / -0)

### Section Deltas

| Section | Old Size | New Size | Delta |
| :--- | ---: | ---: | ---: |
| `__TEXT.__const` | `0x20` (32) | `0x20` (32) | `0` |
| `__TEXT.__cstring` | `0x8e9` (2281) | `0x8e9` (2281) | `0` |
| `__TEXT.__os_log` | `0xf8` (248) | `0xf8` (248) | `0` |
| `__TEXT_EXEC.__text` | `0x5bbc` (23484) | `0x5bbc` (23484) | `0` |
| `__TEXT_EXEC.__auth_stubs` | `0x3a0` (928) | `0x3a0` (928) | `0` |
| `__DATA.__data` | `0x188` (392) | `0x188` (392) | `0` |
| `__DATA.__common` | `0x38` (56) | `0x38` (56) | `0` |
| `__DATA_CONST.__mod_init_func` | `0x8` (8) | `0x8` (8) | `0` |
| `__DATA_CONST.__mod_term_func` | `0x8` (8) | `0x8` (8) | `0` |
| `__DATA_CONST.__const` | `0x730` (1840) | `0x730` (1840) | `0` |
| `__DATA_CONST.__kalloc_type` | `0x40` (64) | `0x40` (64) | `0` |
| `__DATA_CONST.__auth_got` | `0x1d0` (464) | `0x1d0` (464) | `0` |
| `__DATA_CONST.__got` | `0x28` (40) | `0x28` (40) | `0` |

### String Deltas

_No semantic string changes._
### Function Diff

- **Functions**: `158` → `158` (`identical=157`, `changed=1`, `added=0`, `removed=0`)

#### Changed Functions

| Old VA | New VA | Instrs (Old → New) | Changed Ops | Referenced Strings |
| :--- | :--- | :---: | ---: | :--- |
| `0xfffffff00a92f52c` | `0xfffffff00aa5ab2c` | `7 → 7` | `1` | `/Library/Caches/com.apple.xbs/3EC75FF0-2A04-4C80-98B5-2476C83B4F…`, `/Library/Caches/com.apple.xbs/9B12FB0C-081A-4BF2-90B3-B59FCF7E10…` |

<details>
<summary><i>View normalized instruction diffs (top 1 of 1)</i></summary>

##### `0xfffffff00a92f52c` → `0xfffffff00aa5ab2c` (7 → 7 instrs — refs: '/Library/Caches/com.apple.xbs/3EC75FF0-2A04-4C80-98B5-2476C8', '/Library/Caches/com.apple.xbs/9B12FB0C-081A-4BF2-90B3-B59FCF')
```diff
  0xfffffff00a92f530: adrp x8, 0xfffffff007d4d000
- 0xfffffff00a92f534: add x8, x8, #0x81a
+ 0xfffffff00aa5ab34: add x8, x8, #0xe3a
```
</details>

## `com.apple.driver.IODARTFamily` — ✅ UNCHANGED

- **Fileset VM**: `0xfffffff0079740b0` → `0xfffffff0079a5db0`
- **Semantic Strings**: `227` → `227` (+0 / -0)

_Identical across strings, sections, and slide-normalized functions._
