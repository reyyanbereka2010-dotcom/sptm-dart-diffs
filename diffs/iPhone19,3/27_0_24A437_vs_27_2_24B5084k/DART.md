# DART High-Level Diff: 27.0 (24A437) → 27.2 beta (24B5084k)

## Kext Overview

| Kext | Status | Functions (Old → New) | Changed / Added / Removed | Strings (+/-) |
| :--- | :--- | :---: | :---: | :---: |
| `com.apple.driver.AppleT8110DART` | `changed` | `169 → 171` | `113 / +2 / -0` | `+0 / -0` |
| `com.apple.driver.AudioSharedDARTMapperProxy` | `changed` | `158 → 158` | `59 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.IODARTFamily` | `changed` | `398 → 398` | `214 / +0 / -0` | `+0 / -0` |

## `com.apple.driver.AppleT8110DART` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe000779a550` → `0xfffffe00077b6580`
- **Semantic Strings**: `235` → `235` (+0 / -0)

### Section Deltas

| Section | Old Size | New Size | Delta |
| :--- | ---: | ---: | ---: |
| `__TEXT.__const` | `0x60` (96) | `0x60` (96) | `0` |
| `__TEXT.__cstring` | `0x2961` (10593) | `0x2961` (10593) | `0` |
| `__TEXT_EXEC.__text` | `0xfbd8` (64472) | `0xfc10` (64528) | `+56` |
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

- **Functions**: `169` → `171` (`identical=56`, `changed=113`, `added=2`, `removed=0`)

#### Changed Functions

| Old VA | New VA | Instrs (Old → New) | Changed Ops | Referenced Strings |
| :--- | :--- | :---: | ---: | :--- |
| `0xfffffe0009759108` | `0xfffffe0009810938` | `166 → 166` | `20` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleT8110DART.cpp` |
| `0xfffffe000974f174` | `0xfffffe00098069a4` | `1034 → 1034` | `14` | `sids`, `bypass`, `bypass-address`, `pio-granularity`, +53 more |
| `0xfffffe000975019c` | `0xfffffe00098079cc` | `1446 → 1446` | `14` | `protection-granularity`, `vm-size`, `vm-base`, `vm-alignment`, +23 more |
| `0xfffffe0009751c84` | `0xfffffe00098094b4` | `599 → 599` | `14` | `dual-vc-llt-workaround-%d`, `filter-data-instance-%d`, `dapf-instance-%d`, `allow-dram-apf-slices-%d`, +7 more |
| `0xfffffe000974e77c` | `0xfffffe0009805fac` | `638 → 638` | `11` | `start`, `AppleT8110DART`, `(%s) %s::%s: Full state capture log option ignored -- requires l…`, `dart-id`, +8 more |
| `0xfffffe0009752a94` | `0xfffffe000980a2c4` | `255 → 255` | `11` | `_prepareForPowerDown`, `AppleT8110DART`, `(%s) %s::%s: TLIMITs clamped. Client reset required!\n`, `/AppleT8110DART.h`, +4 more |
| `0xfffffe0009754508` | `0xfffffe000980bd38` | `177 → 177` | `9` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0009757f3c` | `0xfffffe000980f76c` | `339 → 339` | `9` | `AppleT8110DART.cpp`, `no `, `"%s (%p): Secondary exception DART instance %u %sSID %d" @%s:%d`, `_secondaryException`, +9 more |
| `0xfffffe000975be48` | `0xfffffe0009813678` | `230 → 230` | `9` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleT8110DART.cpp` |
| `0xfffffe00097547cc` | `0xfffffe000980bffc` | `189 → 189` | `7` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `(%s) %s:%u: VERIFY failed`, +2 more |
| `0xfffffe0009755618` | `0xfffffe000980ce48` | `216 → 216` | `7` | `AppleT8110DART.cpp`, `"%s (%p): Segment table changed: md %p page %#x segmentRefs[%#ll…`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffe000975389c` | `0xfffffe000980b0cc` | `109 → 109` | `6` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `"%s: failed to create dynamic SID %u for mapper %p: 0x%x" @%s:%d` |
| `0xfffffe0009754264` | `0xfffffe000980ba94` | `144 → 144` | `6` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0009755424` | `0xfffffe000980cc54` | `125 → 125` | `6` | `/AppleT8110DART.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000975648c` | `0xfffffe000980dcbc` | `416 → 416` | `6` | `SMMU`, `DART`, ` after shutdown`, `_fatalException`, +28 more |
| `0xfffffe000975cf1c` | `0xfffffe0009814784` | `110 → 110` | `6` | `AppleT8110DART.cpp`, `"%s (%p): Instance %d SID %d TTBR (0x%08x) is not valid" @%s:%d`, `"%s (%p): Instance %d SID %d TTBR (0x%08x) PA 0x%016llx != expec…`, `"%s (%p): Instance %d is not locked" @%s:%d`, +2 more |
| `0xfffffe000975336c` | `0xfffffe000980ab9c` | `74 → 74` | `5` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009753a50` | `0xfffffe000980b280` | `140 → 140` | `5` | `AppleT8110DART.cpp`, `"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffe0009754ac0` | `0xfffffe000980c2f0` | `110 → 110` | `5` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0009755f4c` | `0xfffffe000980d77c` | `336 → 336` | `5` | `write`, `read`, ` after shutdown`, ` when unavailable`, +15 more |
| `0xfffffe0009756ff0` | `0xfffffe000980e820` | `498 → 498` | `5` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `unknown`, +1 more |
| `0xfffffe0009751834` | `0xfffffe0009809064` | `152 → 152` | `4` | `dart-tunables-instance-%d`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009751b08` | `0xfffffe0009809338` | `95 → 95` | `4` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097527e0` | `0xfffffe000980a010` | `72 → 72` | `4` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009753494` | `0xfffffe000980acc4` | `168 → 168` | `4` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009755ac4` | `0xfffffe000980d2f4` | `290 → 290` | `4` | `SMMU`, `DART`, ` after shutdown`, `_fatalExceptionPreGen2_2`, +26 more |
| `0xfffffe00097593a0` | `0xfffffe0009810bd0` | `2709 → 2709` | `4` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000975c1e0` | `0xfffffe0009813a10` | `101 → 101` | `4` | `AppleT8110DART.cpp`, `"%s[%d]: full bypass mode not supported and bypass-%d property d…`, `"%s[%d]: page size is incorrectly configured: config %#x actual …`, `"%s[%d]: access region protection is incorrectly configured: EDT…` |
| `0xfffffe000975c374` | `0xfffffe0009813ba4` | `112 → 112` | `4` | `_dartInitializeStateCapture`, `AppleT8110DART`, `(%s) %s::%s: DART state capture %p\n`, `/AppleT8110DART.cpp`, +1 more |
| `0xfffffe00097525e0` | `0xfffffe0009809e10` | `128 → 128` | `3` | `clock-protection-slice-index`, `dart-ungang-shared-ps`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009752fd4` | `0xfffffe000980a804` | `85 → 85` | `3` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009753734` | `0xfffffe000980af64` | `90 → 90` | `3` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009753c80` | `0xfffffe000980b4b0` | `43 → 43` | `3` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `"%s: Unsupported DART version %x" @%s:%d` |
| `0xfffffe0009753e48` | `0xfffffe000980b678` | `154 → 154` | `3` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009754ec4` | `0xfffffe000980c6f4` | `261 → 261` | `3` | `_interruptAction`, `AppleT8110DART`, `(%s) %s::%s: DART interrupt while dirty shutdown is in progress\…`, `(%s) %s::%s: Spurious DART/SMMU interrupt: interrupt index %d\n`, +2 more |
| `0xfffffe0009756b0c` | `0xfffffe000980e33c` | `250 → 250` | `3` | `read`, `write`, ` after shutdown`, ` when unavailable`, +11 more |
| `0xfffffe0009757d8c` | `0xfffffe000980f5bc` | `54 → 54` | `3` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009757e64` | `0xfffffe000980f694` | `54 → 54` | `3` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009758ce8` | `0xfffffe0009810518` | `159 → 159` | `3` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009758f64` | `0xfffffe0009810794` | `105 → 105` | `3` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleT8110DART.cpp` |
| `0xfffffe000975c534` | `0xfffffe0009813d64` | `124 → 124` | `3` | `_smmuInitializeStateCapture`, `AppleT8110DART`, `(%s) %s::%s: SMMU state capture %p\n`, `/AppleT8110DART.cpp`, +1 more |
| `0xfffffe000975c7ec` | `0xfffffe0009814054` | `140 → 140` | `3` | `still`, `not`, `_gapfAssertState`, `AppleT8110DART`, +5 more |
| `0xfffffe000975d0d4` | `0xfffffe000981493c` | `67 → 67` | `3` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009752978` | `0xfffffe000980a1a8` | `71 → 71` | `2` | — |
| `0xfffffe0009753dcc` | `0xfffffe000980b5fc` | `31 → 31` | `2` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097540b0` | `0xfffffe000980b8e0` | `69 → 69` | `2` | — |
| `0xfffffe00097541c4` | `0xfffffe000980b9f4` | `40 → 40` | `2` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009754d98` | `0xfffffe000980c5c8` | `75 → 75` | `2` | `%s-%d`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097552d8` | `0xfffffe000980cb08` | `19 → 19` | `2` | — |
| `0xfffffe0009755980` | `0xfffffe000980d1b0` | `81 → 81` | `2` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097589e4` | `0xfffffe0009810214` | `47 → 47` | `2` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009758aa0` | `0xfffffe00098102d0` | `44 → 44` | `2` | — |
| `0xfffffe0009758b50` | `0xfffffe0009810380` | `98 → 98` | `2` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000975d218` | `0xfffffe0009814a80` | `121 → 121` | `2` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000974e4c0` | `0xfffffe0009805cf0` | `19 → 19` | `1` | `AppleT8110DART` |
| `0xfffffe000974e514` | `0xfffffe0009805d44` | `14 → 14` | `1` | — |
| `0xfffffe000974e54c` | `0xfffffe0009805d7c` | `14 → 14` | `1` | — |
| `0xfffffe000974e594` | `0xfffffe0009805dc4` | `15 → 15` | `1` | — |
| `0xfffffe000974e5f8` | `0xfffffe0009805e28` | `19 → 19` | `1` | `AppleT8110DART` |
| `0xfffffe000974e644` | `0xfffffe0009805e74` | `27 → 27` | `1` | — |
| … | … | … | … | _53 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 113)</i></summary>

##### `0xfffffe0009759108` → `0xfffffe0009810938` (166 → 166 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed', '/AppleT8110DART.cpp')
```diff
  0xfffffe0009759338: add sp, sp, #0xb0
- 0xfffffe000975933c: retabsppc 0xfffffe000975910c
+ 0xfffffe0009810b6c: retabsppc 0xfffffe000981093c
+ 0xfffffe0009810b70: ldr x8, [x19, #0xc30]
+ 0xfffffe0009810b74: mov w9, #0x4bc
+ 0xfffffe0009810b78: b 0xfffffe0009810b9c
+ 0xfffffe0009810b7c: ldr x8, [x19, #0xc30]
+ 0xfffffe0009810b80: mov w9, #0x4bb
+ 0xfffffe0009810b84: b 0xfffffe0009810b9c
+ 0xfffffe0009810b88: ldr x8, [x19, #0xc30]
+ 0xfffffe0009810b8c: mov w9, #0x4ba
+ 0xfffffe0009810b90: b 0xfffffe0009810b9c
  0xfffffe0009759344: mov w9, #0x4b9
- 0xfffffe0009759348: b 0xfffffe000975936c
- 0xfffffe000975934c: ldr x8, [x19, #0xc30]
- 0xfffffe0009759350: mov w9, #0x4b8
- 0xfffffe0009759354: b 0xfffffe000975936c
- 0xfffffe0009759358: ldr x8, [x19, #0xc30]
- 0xfffffe000975935c: mov w9, #0x4b7
- 0xfffffe0009759360: b 0xfffffe000975936c
- 0xfffffe0009759364: ldr x8, [x19, #0xc30]
- 0xfffffe0009759368: mov w9, #0x4b6
  0xfffffe0009759388: ldr x8, [x19, #0xc30]
- 0xfffffe000975938c: mov w9, #0x14a6
+ 0xfffffe0009810bbc: mov w9, #0x14b3
```
##### `0xfffffe000974f174` → `0xfffffe00098069a4` (1034 → 1034 instrs — refs: 'sids', 'bypass', 'bypass-address')
```diff
  0xfffffe0009750074: add sp, sp, #0x60
- 0xfffffe0009750078: retabsppc 0xfffffe000974f178
+ 0xfffffe00098078a8: retabsppc 0xfffffe00098069a8
  0xfffffe000975007c: ldr x8, [x19, #0xc30]
- 0xfffffe0009750080: mov w9, #0x5df
+ 0xfffffe00098078b0: mov w9, #0x5f4
  0xfffffe0009750088: ldr x8, [x19, #0xc30]
- 0xfffffe000975008c: mov w9, #0x582
+ 0xfffffe00098078bc: mov w9, #0x597
  0xfffffe0009750094: ldr x8, [x19, #0xc30]
- 0xfffffe0009750098: mov w9, #0x5c9
+ 0xfffffe00098078c8: mov w9, #0x5de
  0xfffffe00097500a0: ldr x8, [x19, #0xc30]
- 0xfffffe00097500a4: mov w9, #0x5d3
+ 0xfffffe00098078d4: mov w9, #0x5e8
  0xfffffe00097500bc: ldr x8, [x19, #0xc30]
- 0xfffffe00097500c0: mov w9, #0x4f9
+ 0xfffffe00098078f0: mov w9, #0x50e
  0xfffffe00097500c8: ldr x8, [x19, #0xc30]
- 0xfffffe00097500cc: mov w9, #0x569
+ 0xfffffe00098078fc: mov w9, #0x57e
  0xfffffe00097500d4: ldr x8, [x19, #0xc30]
- 0xfffffe00097500d8: mov w9, #0x570
+ 0xfffffe0009807908: mov w9, #0x585
  0xfffffe00097500e0: ldr x8, [x19, #0xc30]
- 0xfffffe00097500e4: mov w9, #0x587
+ 0xfffffe0009807914: mov w9, #0x59c
  0xfffffe00097500ec: ldr x8, [x19, #0xc30]
- 0xfffffe00097500f0: mov w9, #0x4f5
+ 0xfffffe0009807920: mov w9, #0x50a
  0xfffffe00097500f8: ldr x8, [x19, #0xc30]
- 0xfffffe00097500fc: mov w9, #0x566
+ 0xfffffe000980792c: mov w9, #0x57b
  0xfffffe0009750104: ldr x8, [x19, #0xc30]
- 0xfffffe0009750108: mov w9, #0x56c
+ 0xfffffe0009807938: mov w9, #0x581
  0xfffffe0009750110: ldr x8, [x19, #0xc30]
- 0xfffffe0009750114: mov w9, #0x5e4
+ 0xfffffe0009807944: mov w9, #0x5f9
  0xfffffe000975011c: ldr x8, [x19, #0xc30]
- 0xfffffe0009750120: mov w9, #0x548
+ 0xfffffe0009807950: mov w9, #0x55d
  ... (14 changed ops total, truncated)
```
##### `0xfffffe000975019c` → `0xfffffe00098079cc` (1446 → 1446 instrs — refs: 'protection-granularity', 'vm-size', 'vm-base')
```diff
  0xfffffe00097504b4: ldr x8, [x19, #0xc30]
- 0xfffffe00097504b8: mov w9, #0xe3d
+ 0xfffffe0009807ce8: mov w9, #0xe4a
  0xfffffe0009750838: ldr x8, [x19, #0xc30]
- 0xfffffe000975083c: mov w9, #0xeb8
+ 0xfffffe000980806c: mov w9, #0xec5
  0xfffffe0009750c14: ldr x8, [x19, #0xc30]
- 0xfffffe0009750c18: mov w9, #0xf1d
+ 0xfffffe0009808448: mov w9, #0xf2a
  0xfffffe0009750cc4: ldr x8, [x19, #0xc30]
- 0xfffffe0009750cc8: mov w9, #0xf26
+ 0xfffffe00098084f8: mov w9, #0xf33
  0xfffffe0009750d70: ldr x8, [x19, #0xc30]
- 0xfffffe0009750d74: mov w9, #0xf2d
+ 0xfffffe00098085a4: mov w9, #0xf3a
  0xfffffe00097514ec: add sp, sp, #0x150
- 0xfffffe00097514f0: retabsppc 0xfffffe00097501a0
+ 0xfffffe0009808d20: retabsppc 0xfffffe00098079d0
  0xfffffe00097514fc: ldp x13, x12, [x12]
- 0xfffffe0009751500: mov w14, #0x103e
+ 0xfffffe0009808d30: mov w14, #0x104b
  0xfffffe000975152c: ldr x8, [x19, #0xc30]
- 0xfffffe0009751530: mov w9, #0xfc2
+ 0xfffffe0009808d60: mov w9, #0xfcf
  0xfffffe0009751540: ldr x8, [x19, #0xc30]
- 0xfffffe0009751544: mov w9, #0xfa3
+ 0xfffffe0009808d74: mov w9, #0xfb0
  0xfffffe000975154c: ldr x8, [x19, #0xc30]
- 0xfffffe0009751550: mov w9, #0xf0a
+ 0xfffffe0009808d80: mov w9, #0xf17
  0xfffffe0009751558: ldr x8, [x19, #0xc30]
- 0xfffffe000975155c: mov w9, #0xf3f
+ 0xfffffe0009808d8c: mov w9, #0xf4c
  0xfffffe0009751564: ldr x8, [x19, #0xc30]
- 0xfffffe0009751568: mov w9, #0xfe7
+ 0xfffffe0009808d98: mov w9, #0xff4
  0xfffffe0009751570: ldr x8, [x19, #0xc30]
- 0xfffffe0009751574: mov w9, #0x102f
+ 0xfffffe0009808da4: mov w9, #0x103c
  0xfffffe000975157c: ldr x8, [x19, #0xc30]
- 0xfffffe0009751580: mov w9, #0xfde
+ 0xfffffe0009808db0: mov w9, #0xfeb
  ... (14 changed ops total, truncated)
```
##### `0xfffffe0009751c84` → `0xfffffe00098094b4` (599 → 599 instrs — refs: 'dual-vc-llt-workaround-%d', 'filter-data-instance-%d', 'dapf-instance-%d')
```diff
  0xfffffe000975244c: ldp x28, x27, [sp], #0x60
- 0xfffffe0009752450: retabsppc 0xfffffe0009751c88
+ 0xfffffe0009809c80: retabsppc 0xfffffe00098094b8
  0xfffffe0009752454: ldr x8, [x19, #0xc30]
- 0xfffffe0009752458: mov w9, #0x12a7
+ 0xfffffe0009809c88: mov w9, #0x12b4
  0xfffffe000975247c: ldp x10, x11, [x11]
- 0xfffffe0009752480: mov w12, #0x12d3
+ 0xfffffe0009809cb0: mov w12, #0x12e0
  0xfffffe00097524a8: ldp x11, x10, [x13, #0x8]
- 0xfffffe00097524ac: mov w12, #0x1358
+ 0xfffffe0009809cdc: mov w12, #0x1365
  0xfffffe00097524d4: ldr x8, [x19, #0xc30]
- 0xfffffe00097524d8: mov w9, #0x1319
+ 0xfffffe0009809d08: mov w9, #0x1326
  0xfffffe00097524e0: ldr x8, [x19, #0xc30]
- 0xfffffe00097524e4: mov w9, #0x134c
+ 0xfffffe0009809d14: mov w9, #0x1359
  0xfffffe00097524ec: ldr x8, [x19, #0xc30]
- 0xfffffe00097524f0: mov w9, #0x1348
+ 0xfffffe0009809d20: mov w9, #0x1355
  0xfffffe00097524f8: ldr x8, [x19, #0xc30]
- 0xfffffe00097524fc: mov w9, #0x1353
+ 0xfffffe0009809d2c: mov w9, #0x1360
  0xfffffe000975251c: ldr x8, [x19, #0xc30]
- 0xfffffe0009752520: mov w9, #0x12a3
+ 0xfffffe0009809d50: mov w9, #0x12b0
  0xfffffe0009752528: ldr x8, [x19, #0xc30]
- 0xfffffe000975252c: mov w9, #0x12dc
+ 0xfffffe0009809d5c: mov w9, #0x12e9
  0xfffffe0009752554: ldr x8, [x19, #0xc30]
- 0xfffffe0009752558: mov w9, #0x12b0
+ 0xfffffe0009809d88: mov w9, #0x12bd
  0xfffffe0009752560: ldr x8, [x19, #0xc30]
- 0xfffffe0009752564: mov w9, #0x12ea
+ 0xfffffe0009809d94: mov w9, #0x12f7
  0xfffffe000975256c: ldr x8, [x19, #0xc30]
- 0xfffffe0009752570: mov w9, #0x12b7
+ 0xfffffe0009809da0: mov w9, #0x12c4
  0xfffffe0009752578: ldr x8, [x19, #0xc30]
- 0xfffffe000975257c: mov w9, #0x12bb
+ 0xfffffe0009809dac: mov w9, #0x12c8
  ... (14 changed ops total, truncated)
```
##### `0xfffffe000974e77c` → `0xfffffe0009805fac` (638 → 638 instrs — refs: 'start', 'AppleT8110DART', '(%s) %s::%s: Full state capture log option ignored -- requir')
```diff
  0xfffffe000974f08c: ldp x28, x27, [sp], #0x60
- 0xfffffe000974f090: retabsppc 0xfffffe000974e780
+ 0xfffffe00098068c0: retabsppc 0xfffffe0009805fb0
  0xfffffe000974f0c8: ldr w9, [x21]
- 0xfffffe000974f0cc: mov w10, #0xb5
+ 0xfffffe00098068fc: mov w10, #0xc7
  0xfffffe000974f0ec: ldr x8, [x19, #0xc30]
- 0xfffffe000974f0f0: mov w9, #0xc2
+ 0xfffffe0009806920: mov w9, #0xd4
  0xfffffe000974f0f8: ldr x8, [x19, #0xc30]
- 0xfffffe000974f0fc: mov w9, #0x110
+ 0xfffffe000980692c: mov w9, #0x125
  0xfffffe000974f104: ldr x8, [x19, #0xc30]
- 0xfffffe000974f108: mov w9, #0x6d
+ 0xfffffe0009806938: mov w9, #0x7f
  0xfffffe000974f110: ldr x8, [x19, #0xc30]
- 0xfffffe000974f114: mov w9, #0x7d
+ 0xfffffe0009806944: mov w9, #0x8f
  0xfffffe000974f11c: ldr x8, [x19, #0xc30]
- 0xfffffe000974f120: mov w9, #0x81
+ 0xfffffe0009806950: mov w9, #0x93
  0xfffffe000974f128: ldr x8, [x19, #0xc30]
- 0xfffffe000974f12c: mov w9, #0x82
+ 0xfffffe000980695c: mov w9, #0x94
  0xfffffe000974f134: ldr x8, [x19, #0xc30]
- 0xfffffe000974f138: mov w9, #0x87
+ 0xfffffe0009806968: mov w9, #0x99
  0xfffffe000974f140: ldr x8, [x19, #0xc30]
- 0xfffffe000974f144: mov w9, #0x8c
+ 0xfffffe0009806974: mov w9, #0x9e
  0xfffffe000974f150: ldr x8, [x19, #0xc30]
- 0xfffffe000974f154: mov w9, #0xc6
+ 0xfffffe0009806984: mov w9, #0xd8
```
##### `0xfffffe0009752a94` → `0xfffffe000980a2c4` (255 → 255 instrs — refs: '_prepareForPowerDown', 'AppleT8110DART', '(%s) %s::%s: TLIMITs clamped. Client reset required!\n')
```diff
  0xfffffe0009752d00: ldr x8, [x19, #0xc30]
- 0xfffffe0009752d04: mov w9, #0xd35
+ 0xfffffe000980a534: mov w9, #0xd46
  0xfffffe0009752dd8: add sp, sp, #0xb0
- 0xfffffe0009752ddc: retabsppc 0xfffffe0009752a98
+ 0xfffffe000980a60c: retabsppc 0xfffffe000980a2c8
  0xfffffe0009752de0: ldr x8, [x19, #0xc30]
- 0xfffffe0009752de4: mov w9, #0x375
+ 0xfffffe000980a614: mov w9, #0x378
  0xfffffe0009752dec: ldr x8, [x19, #0xc30]
- 0xfffffe0009752df0: mov w9, #0x36f
+ 0xfffffe000980a620: mov w9, #0x372
  0xfffffe0009752df8: ldr x8, [x19, #0xc30]
- 0xfffffe0009752dfc: mov w9, #0x37f
+ 0xfffffe000980a62c: mov w9, #0x382
  0xfffffe0009752e1c: ldr x8, [x19, #0xc30]
- 0xfffffe0009752e20: mov w9, #0xd21
+ 0xfffffe000980a650: mov w9, #0xd32
  0xfffffe0009752e28: ldr x8, [x19, #0xc30]
- 0xfffffe0009752e2c: mov w9, #0xd22
+ 0xfffffe000980a65c: mov w9, #0xd33
  0xfffffe0009752e34: ldr x8, [x19, #0xc30]
- 0xfffffe0009752e38: mov w9, #0xd23
+ 0xfffffe000980a668: mov w9, #0xd34
  0xfffffe0009752e40: ldr x8, [x19, #0xc30]
- 0xfffffe0009752e44: mov w9, #0xd84
+ 0xfffffe000980a674: mov w9, #0xd93
  0xfffffe0009752e50: ldr w9, [x19, #0x14d8]
- 0xfffffe0009752e54: mov w10, #0xd79
+ 0xfffffe000980a684: mov w10, #0xd8a
  0xfffffe0009752e7c: ldr x8, [x19, #0xc30]
- 0xfffffe0009752e80: mov w9, #0xd2b
+ 0xfffffe000980a6b0: mov w9, #0xd3c
```
##### `0xfffffe0009754508` → `0xfffffe000980bd38` (177 → 177 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0009754724: add sp, sp, #0xa0
- 0xfffffe0009754728: retabsppc 0xfffffe000975450c
+ 0xfffffe000980bf58: retabsppc 0xfffffe000980bd3c
  0xfffffe000975472c: ldr x8, [x19, #0xc30]
- 0xfffffe0009754730: mov w9, #0x3d1
+ 0xfffffe000980bf60: mov w9, #0x3e6
  0xfffffe0009754738: ldr x8, [x19, #0xc30]
- 0xfffffe000975473c: mov w9, #0x3cc
+ 0xfffffe000980bf6c: mov w9, #0x3e1
  0xfffffe0009754744: ldr x8, [x19, #0xc30]
- 0xfffffe0009754748: mov w9, #0x3d0
+ 0xfffffe000980bf78: mov w9, #0x3e5
  0xfffffe0009754750: ldr x8, [x19, #0xc30]
- 0xfffffe0009754754: mov w9, #0x3d5
+ 0xfffffe000980bf84: mov w9, #0x3ea
  0xfffffe000975476c: ldr x8, [x19, #0xc30]
- 0xfffffe0009754770: mov w9, #0x3fa
+ 0xfffffe000980bfa0: mov w9, #0x40f
  0xfffffe0009754790: ldr x8, [x19, #0xc30]
- 0xfffffe0009754794: mov w9, #0x3ff
+ 0xfffffe000980bfc4: mov w9, #0x414
  0xfffffe00097547b4: ldr x8, [x19, #0xc30]
- 0xfffffe00097547b8: mov w9, #0x3ef
+ 0xfffffe000980bfe8: mov w9, #0x404
  0xfffffe00097547c0: ldr x8, [x19, #0xc30]
- 0xfffffe00097547c4: mov w9, #0x3f3
+ 0xfffffe000980bff4: mov w9, #0x408
```
##### `0xfffffe0009757f3c` → `0xfffffe000980f76c` (339 → 339 instrs — refs: 'AppleT8110DART.cpp', 'no ', '"%s (%p): Secondary exception DART instance %u %sSID %d" @%s')
```diff
  0xfffffe0009758098: ldr x8, [x19, #0xc30]
- 0xfffffe000975809c: mov w9, #0xade
+ 0xfffffe000980f8cc: mov w9, #0xaf3
  0xfffffe0009758378: add sp, sp, #0x150
- 0xfffffe000975837c: retabsppc 0xfffffe0009757f40
+ 0xfffffe000980fbac: retabsppc 0xfffffe000980f770
  0xfffffe0009758380: ldr x8, [x19, #0xc30]
- 0xfffffe0009758384: mov w9, #0xabc
+ 0xfffffe000980fbb4: mov w9, #0xad1
  0xfffffe000975838c: ldr x8, [x19, #0xc30]
- 0xfffffe0009758390: mov w9, #0xabd
+ 0xfffffe000980fbc0: mov w9, #0xad2
  0xfffffe0009758398: ldr x8, [x19, #0xc30]
- 0xfffffe000975839c: mov w9, #0xabe
+ 0xfffffe000980fbcc: mov w9, #0xad3
  0xfffffe00097583a4: ldr x8, [x19, #0xc30]
- 0xfffffe00097583a8: mov w9, #0xabf
+ 0xfffffe000980fbd8: mov w9, #0xad4
  0xfffffe00097583cc: ldr x8, [x19, #0xc30]
- 0xfffffe00097583d0: mov w9, #0xae1
+ 0xfffffe000980fc00: mov w9, #0xaf6
  0xfffffe00097583f0: ldr x8, [x19, #0xc30]
- 0xfffffe00097583f4: mov w9, #0xb02
+ 0xfffffe000980fc24: mov w9, #0xb17
  0xfffffe0009758448: ldr x8, [x28]
- 0xfffffe000975844c: mov w9, #0xb2c
+ 0xfffffe000980fc7c: mov w9, #0xb41
```
##### `0xfffffe000975be48` → `0xfffffe0009813678` (230 → 230 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed', '/AppleT8110DART.cpp')
```diff
  0xfffffe000975c158: add sp, sp, #0x30
- 0xfffffe000975c15c: retabsppc 0xfffffe000975be4c
+ 0xfffffe000981398c: retabsppc 0xfffffe000981367c
  0xfffffe000975c160: ldr x8, [x0, #0xc30]
- 0xfffffe000975c164: mov w9, #0x4f0
+ 0xfffffe0009813994: mov w9, #0x4f3
  0xfffffe000975c184: ldr x8, [x0, #0xc30]
- 0xfffffe000975c188: mov w9, #0x4e9
+ 0xfffffe00098139b8: mov w9, #0x4ec
  0xfffffe000975c190: ldr x8, [x0, #0xc30]
- 0xfffffe000975c194: mov w9, #0x4ea
+ 0xfffffe00098139c4: mov w9, #0x4ed
  0xfffffe000975c19c: ldr x8, [x0, #0xc30]
- 0xfffffe000975c1a0: mov w9, #0x4eb
+ 0xfffffe00098139d0: mov w9, #0x4ee
  0xfffffe000975c1a8: ldr x8, [x0, #0xc30]
- 0xfffffe000975c1ac: mov w9, #0x4ec
+ 0xfffffe00098139dc: mov w9, #0x4ef
  0xfffffe000975c1b4: ldr x8, [x0, #0xc30]
- 0xfffffe000975c1b8: mov w9, #0x4ed
+ 0xfffffe00098139e8: mov w9, #0x4f0
  0xfffffe000975c1c0: ldr x8, [x0, #0xc30]
- 0xfffffe000975c1c4: mov w9, #0x13f2
+ 0xfffffe00098139f4: mov w9, #0x13ff
  0xfffffe000975c1cc: ldr x8, [x0, #0xc30]
- 0xfffffe000975c1d0: mov w9, #0x13f5
+ 0xfffffe0009813a00: mov w9, #0x1402
```
##### `0xfffffe00097547cc` → `0xfffffe000980bffc` (189 → 189 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffe00097549c0: add sp, sp, #0xd0
- 0xfffffe00097549c4: retabsppc 0xfffffe00097547d0
+ 0xfffffe000980c1f4: retabsppc 0xfffffe000980c000
  0xfffffe00097549c8: ldr x8, [x19, #0xc30]
- 0xfffffe00097549cc: mov w9, #0x40e
+ 0xfffffe000980c1fc: mov w9, #0x423
  0xfffffe00097549fc: ldr x8, [x19, #0xc30]
- 0xfffffe0009754a00: mov w9, #0x439
+ 0xfffffe000980c230: mov w9, #0x44e
  0xfffffe0009754a24: ldr x8, [x19, #0xc30]
- 0xfffffe0009754a28: mov w9, #0x45d
+ 0xfffffe000980c258: mov w9, #0x472
  0xfffffe0009754a48: ldr x8, [x19, #0xc30]
- 0xfffffe0009754a4c: mov w9, #0x424
+ 0xfffffe000980c27c: mov w9, #0x439
  0xfffffe0009754a7c: ldr x8, [x19, #0xc30]
- 0xfffffe0009754a80: mov w9, #0x434
+ 0xfffffe000980c2b0: mov w9, #0x449
  0xfffffe0009754a90: add x9, x9, #0x91
- 0xfffffe0009754a94: mov w10, #0x445
+ 0xfffffe000980c2c4: mov w10, #0x45a
```
##### `0xfffffe0009755618` → `0xfffffe000980ce48` (216 → 216 instrs — refs: 'AppleT8110DART.cpp', '"%s (%p): Segment table changed: md %p page %#x segmentRefs[', '/AppleT8110DART.cpp')
```diff
  0xfffffe0009755758: add sp, sp, #0xc0
- 0xfffffe000975575c: retabsppc 0xfffffe000975561c
+ 0xfffffe000980cf8c: retabsppc 0xfffffe000980ce4c
  0xfffffe00097558a4: ldr x8, [x19, #0xc30]
- 0xfffffe00097558a8: mov w9, #0x62d
+ 0xfffffe000980d0d8: mov w9, #0x642
  0xfffffe00097558b0: ldr x8, [x19, #0xc30]
- 0xfffffe00097558b4: mov w9, #0x667
+ 0xfffffe000980d0e4: mov w9, #0x67c
  0xfffffe00097558bc: ldr x8, [x19, #0xc30]
- 0xfffffe00097558c0: mov w9, #0x62f
+ 0xfffffe000980d0f0: mov w9, #0x644
  0xfffffe00097558e4: ldr x9, [x12]
- 0xfffffe00097558e8: mov w11, #0x673
+ 0xfffffe000980d118: mov w11, #0x688
  0xfffffe0009755918: ldr x8, [x19, #0xc30]
- 0xfffffe000975591c: mov w9, #0x655
+ 0xfffffe000980d14c: mov w9, #0x66a
  0xfffffe0009755948: ldr x10, [x11]
- 0xfffffe000975594c: mov w12, #0x65b
+ 0xfffffe000980d17c: mov w12, #0x670
```
##### `0xfffffe000975389c` → `0xfffffe000980b0cc` (109 → 109 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffe00097539d8: add sp, sp, #0x60
- 0xfffffe00097539dc: retabsppc 0xfffffe00097538a0
+ 0xfffffe000980b20c: retabsppc 0xfffffe000980b0d0
  0xfffffe00097539e0: ldr x8, [x19, #0xc30]
- 0xfffffe00097539e4: mov w9, #0x270
+ 0xfffffe000980b214: mov w9, #0x285
  0xfffffe00097539ec: ldr x8, [x19, #0xc30]
- 0xfffffe00097539f0: mov w9, #0x279
+ 0xfffffe000980b220: mov w9, #0x28e
  0xfffffe00097539f8: ldr x8, [x19, #0xc30]
- 0xfffffe00097539fc: mov w9, #0x27a
+ 0xfffffe000980b22c: mov w9, #0x28f
  0xfffffe0009753a04: ldr x8, [x19, #0xc30]
- 0xfffffe0009753a08: mov w9, #0x27b
+ 0xfffffe000980b238: mov w9, #0x290
  0xfffffe0009753a28: ldr x8, [x19, #0xc30]
- 0xfffffe0009753a2c: mov w9, #0x26c
+ 0xfffffe000980b25c: mov w9, #0x281
```
##### `0xfffffe0009754264` → `0xfffffe000980ba94` (144 → 144 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0009754420: add sp, sp, #0x90
- 0xfffffe0009754424: retabsppc 0xfffffe0009754268
+ 0xfffffe000980bc54: retabsppc 0xfffffe000980ba98
  0xfffffe0009754428: ldr x8, [x19, #0xc30]
- 0xfffffe000975442c: mov w9, #0x391
+ 0xfffffe000980bc5c: mov w9, #0x3a6
  0xfffffe0009754444: ldr x8, [x19, #0xc30]
- 0xfffffe0009754448: mov w9, #0x3b6
+ 0xfffffe000980bc78: mov w9, #0x3cb
  0xfffffe0009754468: ldr x8, [x19, #0xc30]
- 0xfffffe000975446c: mov w9, #0x3bb
+ 0xfffffe000980bc9c: mov w9, #0x3d0
  0xfffffe000975448c: ldr x8, [x19, #0xc30]
- 0xfffffe0009754490: mov w9, #0x3ab
+ 0xfffffe000980bcc0: mov w9, #0x3c0
  0xfffffe0009754498: ldr x8, [x19, #0xc30]
- 0xfffffe000975449c: mov w9, #0x3af
+ 0xfffffe000980bccc: mov w9, #0x3c4
```
##### `0xfffffe0009755424` → `0xfffffe000980cc54` (125 → 125 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: VERIFY failed', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe00097555a4: add sp, sp, #0x60
- 0xfffffe00097555a8: retabsppc 0xfffffe0009755428
+ 0xfffffe000980cdd8: retabsppc 0xfffffe000980cc58
  0xfffffe00097555ac: ldr x8, [x19, #0xc30]
- 0xfffffe00097555b0: mov w9, #0xce6
+ 0xfffffe000980cde0: mov w9, #0xcf7
  0xfffffe00097555d0: ldr x8, [x19, #0xc30]
- 0xfffffe00097555d4: mov w9, #0xcc7
+ 0xfffffe000980ce04: mov w9, #0xcdc
  0xfffffe00097555dc: ldr x8, [x19, #0xc30]
- 0xfffffe00097555e0: mov w9, #0xcc8
+ 0xfffffe000980ce10: mov w9, #0xcdd
  0xfffffe00097555e8: ldr x8, [x19, #0xc30]
- 0xfffffe00097555ec: mov w9, #0xcc9
+ 0xfffffe000980ce1c: mov w9, #0xcde
  0xfffffe00097555f4: ldr x8, [x19, #0xc30]
- 0xfffffe00097555f8: mov w9, #0xcd6
+ 0xfffffe000980ce28: mov w9, #0xce9
```
##### `0xfffffe000975648c` → `0xfffffe000980dcbc` (416 → 416 instrs — refs: 'SMMU', 'DART', ' after shutdown')
```diff
  0xfffffe00097567ac: add sp, sp, #0xc0
- 0xfffffe00097567b0: retabsppc 0xfffffe0009756490
+ 0xfffffe000980dfe0: retabsppc 0xfffffe000980dcc0
  0xfffffe00097567e4: ldrsw x16, [x17, x16, lsl #2]
- 0xfffffe00097567e8: adr x17, 0xfffffe00097567e8
+ 0xfffffe000980e018: adr x17, 0xfffffe000980e018
  0xfffffe0009756984: ldr w9, [x21, #0x10]
- 0xfffffe0009756988: mov w10, #0x7b0
+ 0xfffffe000980e1b8: mov w10, #0x7c5
  0xfffffe00097569fc: ldr w9, [x21, #0x10]
- 0xfffffe0009756a00: mov w10, #0x7c1
+ 0xfffffe000980e230: mov w10, #0x7d6
  0xfffffe0009756a3c: ldr x8, [x19, #0xc30]
- 0xfffffe0009756a40: mov w9, #0x7f5
+ 0xfffffe000980e270: mov w9, #0x80a
  0xfffffe0009756a8c: ldr w9, [x21, #0x10]
- 0xfffffe0009756a90: mov w10, #0x831
+ 0xfffffe000980e2c0: mov w10, #0x846
```
##### `0xfffffe000975cf1c` → `0xfffffe0009814784` (110 → 110 instrs — refs: 'AppleT8110DART.cpp', '"%s (%p): Instance %d SID %d TTBR (0x%08x) is not valid" @%s', '"%s (%p): Instance %d SID %d TTBR (0x%08x) PA 0x%016llx != e')
```diff
  0xfffffe000975d010: add sp, sp, #0x90
- 0xfffffe000975d014: retabsppc 0xfffffe000975cf20
+ 0xfffffe000981487c: retabsppc 0xfffffe0009814788
  0xfffffe000975d018: ldr x8, [x19, #0xc30]
- 0xfffffe000975d01c: mov w9, #0xdbe
+ 0xfffffe0009814884: mov w9, #0xdcb
  0xfffffe000975d04c: ldr x10, [x10, #0x18]
- 0xfffffe000975d050: mov w11, #0xdc5
+ 0xfffffe00098148b8: mov w11, #0xdd2
  0xfffffe000975d07c: ldr x8, [x19, #0xc30]
- 0xfffffe000975d080: mov w9, #0xdb5
+ 0xfffffe00098148e8: mov w9, #0xdc2
  0xfffffe000975d0a4: ldr x8, [x19, #0xc30]
- 0xfffffe000975d0a8: mov w9, #0xda3
+ 0xfffffe0009814910: mov w9, #0xdb0
  0xfffffe000975d0b0: ldr x8, [x19, #0xc30]
- 0xfffffe000975d0b4: mov w9, #0xda4
+ 0xfffffe000981491c: mov w9, #0xdb1
```
##### `0xfffffe000975336c` → `0xfffffe000980ab9c` (74 → 74 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009753444: add sp, sp, #0x60
- 0xfffffe0009753448: retabsppc 0xfffffe0009753370
+ 0xfffffe000980ac78: retabsppc 0xfffffe000980aba0
  0xfffffe000975344c: ldr x8, [x19, #0xc30]
- 0xfffffe0009753450: mov w9, #0x23f
+ 0xfffffe000980ac80: mov w9, #0x254
  0xfffffe0009753458: ldr x8, [x19, #0xc30]
- 0xfffffe000975345c: mov w9, #0x241
+ 0xfffffe000980ac8c: mov w9, #0x256
  0xfffffe0009753464: ldr x8, [x19, #0xc30]
- 0xfffffe0009753468: mov w9, #0x240
+ 0xfffffe000980ac98: mov w9, #0x255
  0xfffffe0009753470: ldr x8, [x19, #0xc30]
- 0xfffffe0009753474: mov w9, #0x242
+ 0xfffffe000980aca4: mov w9, #0x257
```
##### `0xfffffe0009753a50` → `0xfffffe000980b280` (140 → 140 instrs — refs: 'AppleT8110DART.cpp', '"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d', '/AppleT8110DART.cpp')
```diff
  0xfffffe0009753b18: ldr x8, [x19, #0xc30]
- 0xfffffe0009753b1c: mov w9, #0x29b
+ 0xfffffe000980b34c: mov w9, #0x2b0
  0xfffffe0009753c20: add sp, sp, #0x60
- 0xfffffe0009753c24: retabsppc 0xfffffe0009753a54
+ 0xfffffe000980b454: retabsppc 0xfffffe000980b284
  0xfffffe0009753c28: ldr x8, [x19, #0xc30]
- 0xfffffe0009753c2c: mov w9, #0x289
+ 0xfffffe000980b45c: mov w9, #0x29e
  0xfffffe0009753c4c: ldr x8, [x19, #0xc30]
- 0xfffffe0009753c50: mov w9, #0x28f
+ 0xfffffe000980b480: mov w9, #0x2a4
  0xfffffe0009753c74: ldr x8, [x19, #0xc30]
- 0xfffffe0009753c78: mov w9, #0x2a8
+ 0xfffffe000980b4a8: mov w9, #0x2bd
```
##### `0xfffffe0009754ac0` → `0xfffffe000980c2f0` (110 → 110 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0009754c00: add sp, sp, #0x60
- 0xfffffe0009754c04: retabsppc 0xfffffe0009754ac4
+ 0xfffffe000980c434: retabsppc 0xfffffe000980c2f4
  0xfffffe0009754c08: ldr x8, [x19, #0xc30]
- 0xfffffe0009754c0c: mov w9, #0x469
+ 0xfffffe000980c43c: mov w9, #0x47e
  0xfffffe0009754c3c: ldr x8, [x19, #0xc30]
- 0xfffffe0009754c40: mov w9, #0x489
+ 0xfffffe000980c470: mov w9, #0x49e
  0xfffffe0009754c60: ldr x8, [x19, #0xc30]
- 0xfffffe0009754c64: mov w9, #0x47b
+ 0xfffffe000980c494: mov w9, #0x490
  0xfffffe0009754c6c: ldr x8, [x19, #0xc30]
- 0xfffffe0009754c70: mov w9, #0x47f
+ 0xfffffe000980c4a0: mov w9, #0x494
```
##### `0xfffffe0009755f4c` → `0xfffffe000980d77c` (336 → 336 instrs — refs: 'write', 'read', ' after shutdown')
```diff
  0xfffffe00097562e4: ldp x28, x27, [sp], #0x60
- 0xfffffe00097562e8: retabsppc 0xfffffe0009755f50
+ 0xfffffe000980db18: retabsppc 0xfffffe000980d780
  0xfffffe00097563e4: ldr x8, [x19, #0xc30]
- 0xfffffe00097563e8: mov w9, #0x860
+ 0xfffffe000980dc18: mov w9, #0x875
  0xfffffe00097563f4: ldr x8, [x19, #0xc30]
- 0xfffffe00097563f8: mov w9, #0x8df
+ 0xfffffe000980dc28: mov w9, #0x8f4
  0xfffffe0009756414: bl 0xfffffe000975e2f8
- 0xfffffe0009756418: mov w8, #0x8d9
+ 0xfffffe000980dc48: mov w8, #0x8ee
  0xfffffe000975644c: ldp w15, w16, [sp, #0xb8]
- 0xfffffe0009756450: mov w17, #0x8d4
+ 0xfffffe000980dc80: mov w17, #0x8e9
```
##### `0xfffffe0009756ff0` → `0xfffffe000980e820` (498 → 498 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffe0009757704: add sp, sp, #0x160
- 0xfffffe0009757708: retabsppc 0xfffffe0009756ff4
+ 0xfffffe000980ef38: retabsppc 0xfffffe000980e824
  0xfffffe000975770c: ldr x8, [x19, #0xc30]
- 0xfffffe0009757710: mov w9, #0x97b
+ 0xfffffe000980ef40: mov w9, #0x990
  0xfffffe0009757718: ldr x8, [x19, #0xc30]
- 0xfffffe000975771c: mov w9, #0xa25
+ 0xfffffe000980ef4c: mov w9, #0xa3a
  0xfffffe0009757724: ldr x8, [x19, #0xc30]
- 0xfffffe0009757728: mov w9, #0x9d8
+ 0xfffffe000980ef58: mov w9, #0x9ed
  0xfffffe0009757774: ldr w9, [x21, #0x10]
- 0xfffffe0009757778: mov w10, #0x9fa
+ 0xfffffe000980efa8: mov w10, #0xa0f
```
##### `0xfffffe0009751834` → `0xfffffe0009809064` (152 → 152 instrs — refs: 'dart-tunables-instance-%d', '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009751a4c: add sp, sp, #0x90
- 0xfffffe0009751a50: retabsppc 0xfffffe0009751838
+ 0xfffffe0009809280: retabsppc 0xfffffe0009809068
  0xfffffe0009751a54: ldr x8, [x19, #0xc30]
- 0xfffffe0009751a58: mov w9, #0x1055
+ 0xfffffe0009809288: mov w9, #0x1062
  0xfffffe0009751a60: ldr x8, [x19, #0xc30]
- 0xfffffe0009751a64: mov w9, #0x105b
+ 0xfffffe0009809294: mov w9, #0x1068
  0xfffffe0009751a70: ldr x8, [x19, #0xc30]
- 0xfffffe0009751a74: mov w9, #0x1069
+ 0xfffffe00098092a4: mov w9, #0x1076
```
##### `0xfffffe0009751b08` → `0xfffffe0009809338` (95 → 95 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009751c40: add sp, sp, #0x60
- 0xfffffe0009751c44: retabsppc 0xfffffe0009751b0c
+ 0xfffffe0009809474: retabsppc 0xfffffe000980933c
  0xfffffe0009751c48: ldr x8, [x20, #0xc30]
- 0xfffffe0009751c4c: mov w9, #0x142e
+ 0xfffffe000980947c: mov w9, #0x143b
  0xfffffe0009751c6c: ldr x8, [x20, #0xc30]
- 0xfffffe0009751c70: mov w9, #0x142a
+ 0xfffffe00098094a0: mov w9, #0x1437
  0xfffffe0009751c78: ldr x8, [x20, #0xc30]
- 0xfffffe0009751c7c: mov w9, #0x1435
+ 0xfffffe00098094ac: mov w9, #0x1442
```
##### `0xfffffe00097527e0` → `0xfffffe000980a010` (72 → 72 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe00097528bc: add sp, sp, #0x50
- 0xfffffe00097528c0: retabsppc 0xfffffe00097527e4
+ 0xfffffe000980a0f0: retabsppc 0xfffffe000980a014
  0xfffffe00097528c4: ldr x8, [x19, #0xc30]
- 0xfffffe00097528c8: mov w9, #0x1501
+ 0xfffffe000980a0f8: mov w9, #0x1549
  0xfffffe00097528d0: ldr x8, [x19, #0xc30]
- 0xfffffe00097528d4: mov w9, #0x1506
+ 0xfffffe000980a104: mov w9, #0x154e
  0xfffffe00097528dc: ldr x8, [x19, #0xc30]
- 0xfffffe00097528e0: mov w9, #0x150c
+ 0xfffffe000980a110: mov w9, #0x1554
```
##### `0xfffffe0009753494` → `0xfffffe000980acc4` (168 → 168 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe00097536f0: add sp, sp, #0x60
- 0xfffffe00097536f4: retabsppc 0xfffffe0009753498
+ 0xfffffe000980af24: retabsppc 0xfffffe000980acc8
  0xfffffe00097536f8: ldr x8, [x20, #0xc30]
- 0xfffffe00097536fc: mov w9, #0x2d0
+ 0xfffffe000980af2c: mov w9, #0x2e5
  0xfffffe0009753704: ldr x8, [x20, #0xc30]
- 0xfffffe0009753708: mov w9, #0x2e6
+ 0xfffffe000980af38: mov w9, #0x2fb
  0xfffffe0009753710: ldr x8, [x20, #0xc30]
- 0xfffffe0009753714: mov w9, #0x2d7
+ 0xfffffe000980af44: mov w9, #0x2ec
```
##### `0xfffffe0009755ac4` → `0xfffffe000980d2f4` (290 → 290 instrs — refs: 'SMMU', 'DART', ' after shutdown')
```diff
  0xfffffe0009755cac: add sp, sp, #0xd0
- 0xfffffe0009755cb0: retabsppc 0xfffffe0009755ac8
+ 0xfffffe000980d4e0: retabsppc 0xfffffe000980d2f8
  0xfffffe0009755e88: ldr w9, [x22, #0x10]
- 0xfffffe0009755e8c: mov w10, #0x6f6
+ 0xfffffe000980d6bc: mov w10, #0x70b
  0xfffffe0009755ec4: ldr x8, [x19, #0xc30]
- 0xfffffe0009755ec8: mov w9, #0x71e
+ 0xfffffe000980d6f8: mov w9, #0x733
  0xfffffe0009755f10: ldr w9, [x22, #0x10]
- 0xfffffe0009755f14: mov w10, #0x750
+ 0xfffffe000980d744: mov w10, #0x765
```
##### `0xfffffe00097593a0` → `0xfffffe0009810bd0` (2709 → 2709 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000975aed4: add sp, sp, #0x90
- 0xfffffe000975aed8: retabsppc 0xfffffe00097593a4
+ 0xfffffe0009812708: retabsppc 0xfffffe0009810bd4
  0xfffffe000975bdb8: ldr x8, [x19, #0xc30]
- 0xfffffe000975bdbc: mov w9, #0x390
+ 0xfffffe00098135ec: mov w9, #0x393
  0xfffffe000975bdc4: ldr x8, [x19, #0xc30]
- 0xfffffe000975bdc8: mov w9, #0x3a2
+ 0xfffffe00098135f8: mov w9, #0x3a5
  0xfffffe000975bdd0: ldr x8, [x19, #0xc30]
- 0xfffffe000975bdd4: mov w9, #0x39c
+ 0xfffffe0009813604: mov w9, #0x39f
```
##### `0xfffffe000975c1e0` → `0xfffffe0009813a10` (101 → 101 instrs — refs: 'AppleT8110DART.cpp', '"%s[%d]: full bypass mode not supported and bypass-%d proper', '"%s[%d]: page size is incorrectly configured: config %#x act')
```diff
  0xfffffe000975c2e4: add sp, sp, #0x60
- 0xfffffe000975c2e8: retabsppc 0xfffffe000975c1e4
+ 0xfffffe0009813b18: retabsppc 0xfffffe0009813a14
  0xfffffe000975c2ec: ldr x8, [x20, #0xc30]
- 0xfffffe000975c2f0: mov w9, #0x1091
+ 0xfffffe0009813b20: mov w9, #0x109e
  0xfffffe000975c320: ldr w10, [x20, #0x9a4]
- 0xfffffe000975c324: mov w11, #0x107e
+ 0xfffffe0009813b54: mov w11, #0x108b
  0xfffffe000975c350: add x9, x9, #0x91
- 0xfffffe000975c354: mov w10, #0x1086
+ 0xfffffe0009813b84: mov w10, #0x1093
```
##### `0xfffffe000975c374` → `0xfffffe0009813ba4` (112 → 112 instrs — refs: '_dartInitializeStateCapture', 'AppleT8110DART', '(%s) %s::%s: DART state capture %p\n')
```diff
  0xfffffe000975c4f0: add sp, sp, #0x50
- 0xfffffe000975c4f4: retabsppc 0xfffffe000975c378
+ 0xfffffe0009813d24: retabsppc 0xfffffe0009813ba8
  0xfffffe000975c4f8: ldr x8, [x19, #0xc30]
- 0xfffffe000975c4fc: mov w9, #0x119e
+ 0xfffffe0009813d2c: mov w9, #0x11ab
  0xfffffe000975c504: ldr x8, [x19, #0xc30]
- 0xfffffe000975c508: mov w9, #0x11a6
+ 0xfffffe0009813d38: mov w9, #0x11b3
  0xfffffe000975c510: ldr x8, [x19, #0xc30]
- 0xfffffe000975c514: mov w9, #0x11ab
+ 0xfffffe0009813d44: mov w9, #0x11b8
```
##### `0xfffffe00097525e0` → `0xfffffe0009809e10` (128 → 128 instrs — refs: 'clock-protection-slice-index', 'dart-ungang-shared-ps', '/AppleT8110DART.cpp')
```diff
  0xfffffe00097527a0: add sp, sp, #0x50
- 0xfffffe00097527a4: retabsppc 0xfffffe00097525e4
+ 0xfffffe0009809fd4: retabsppc 0xfffffe0009809e14
  0xfffffe00097527a8: ldr x8, [x19, #0xc30]
- 0xfffffe00097527ac: mov w9, #0x14e7
+ 0xfffffe0009809fdc: mov w9, #0x14f4
  0xfffffe00097527d4: ldr x8, [x19, #0xc30]
- 0xfffffe00097527d8: mov w9, #0x14dd
+ 0xfffffe000980a008: mov w9, #0x14ea
```
##### `0xfffffe0009752fd4` → `0xfffffe000980a804` (85 → 85 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe00097530f0: add sp, sp, #0x50
- 0xfffffe00097530f4: retabsppc 0xfffffe0009752fd8
+ 0xfffffe000980a924: retabsppc 0xfffffe000980a808
  0xfffffe00097530f8: ldr x8, [x21, #0xc30]
- 0xfffffe00097530fc: mov w9, #0x1d1
+ 0xfffffe000980a92c: mov w9, #0x1e6
  0xfffffe000975311c: ldr x8, [x21, #0xc30]
- 0xfffffe0009753120: mov w9, #0x1e4
+ 0xfffffe000980a950: mov w9, #0x1f9
```
##### `0xfffffe0009753734` → `0xfffffe000980af64` (90 → 90 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009753864: add sp, sp, #0x50
- 0xfffffe0009753868: retabsppc 0xfffffe0009753738
+ 0xfffffe000980b098: retabsppc 0xfffffe000980af68
  0xfffffe000975386c: ldr x8, [x19, #0xc30]
- 0xfffffe0009753870: mov w9, #0x325
+ 0xfffffe000980b0a0: mov w9, #0x33a
  0xfffffe0009753878: ldr x8, [x19, #0xc30]
- 0xfffffe000975387c: mov w9, #0x359
+ 0xfffffe000980b0ac: mov w9, #0x36e
```
##### `0xfffffe0009753c80` → `0xfffffe000980b4b0` (43 → 43 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffe0009753cdc: add sp, sp, #0x30
- 0xfffffe0009753ce0: retabsppc 0xfffffe0009753c84
+ 0xfffffe000980b510: retabsppc 0xfffffe000980b4b4
  0xfffffe0009753ce4: ldr x8, [x0, #0xc30]
- 0xfffffe0009753ce8: mov w9, #0x10a8
+ 0xfffffe000980b518: mov w9, #0x10b5
  0xfffffe0009753d08: ldr x9, [x0, #0xc30]
- 0xfffffe0009753d0c: mov w10, #0x10c9
+ 0xfffffe000980b53c: mov w10, #0x10d6
```
##### `0xfffffe0009753e48` → `0xfffffe000980b678` (154 → 154 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009754078: add sp, sp, #0x50
- 0xfffffe000975407c: retabsppc 0xfffffe0009753e4c
+ 0xfffffe000980b8ac: retabsppc 0xfffffe000980b67c
  0xfffffe0009754080: ldr x8, [x19, #0xc30]
- 0xfffffe0009754084: mov w9, #0xcaf
+ 0xfffffe000980b8b4: mov w9, #0xcc4
  0xfffffe00097540a4: ldr x8, [x19, #0xc30]
- 0xfffffe00097540a8: mov w9, #0xc98
+ 0xfffffe000980b8d8: mov w9, #0xcad
```
##### `0xfffffe0009754ec4` → `0xfffffe000980c6f4` (261 → 261 instrs — refs: '_interruptAction', 'AppleT8110DART', '(%s) %s::%s: DART interrupt while dirty shutdown is in progr')
```diff
  0xfffffe0009755294: add sp, sp, #0xa0
- 0xfffffe0009755298: retabsppc 0xfffffe0009754ec8
+ 0xfffffe000980cac8: retabsppc 0xfffffe000980c6f8
  0xfffffe000975529c: ldr x8, [x19, #0xc30]
- 0xfffffe00097552a0: mov w9, #0xc00
+ 0xfffffe000980cad0: mov w9, #0xc15
  0xfffffe00097552cc: ldr x8, [x19, #0xc30]
- 0xfffffe00097552d0: mov w9, #0xc29
+ 0xfffffe000980cb00: mov w9, #0xc3e
```
##### `0xfffffe0009756b0c` → `0xfffffe000980e33c` (250 → 250 instrs — refs: 'read', 'write', ' after shutdown')
```diff
  0xfffffe0009756ea0: ldp x28, x27, [sp], #0x60
- 0xfffffe0009756ea4: retabsppc 0xfffffe0009756b10
+ 0xfffffe000980e6d4: retabsppc 0xfffffe000980e340
  0xfffffe0009756ea8: ldr x8, [x19, #0xc30]
- 0xfffffe0009756eac: mov w9, #0x8f8
+ 0xfffffe000980e6dc: mov w9, #0x90d
  0xfffffe0009756ecc: bl 0xfffffe000975e2a8
- 0xfffffe0009756ed0: mov w8, #0x952
+ 0xfffffe000980e700: mov w8, #0x967
```
##### `0xfffffe0009757d8c` → `0xfffffe000980f5bc` (54 → 54 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009757e2c: add sp, sp, #0x50
- 0xfffffe0009757e30: retabsppc 0xfffffe0009757d90
+ 0xfffffe000980f660: retabsppc 0xfffffe000980f5c0
  0xfffffe0009757e34: ldr x8, [x22, #0xc30]
- 0xfffffe0009757e38: mov w9, #0x359
+ 0xfffffe000980f668: mov w9, #0x35c
  0xfffffe0009757e40: ldr x8, [x22, #0xc30]
- 0xfffffe0009757e44: mov w9, #0x35a
+ 0xfffffe000980f674: mov w9, #0x35d
```
##### `0xfffffe0009757e64` → `0xfffffe000980f694` (54 → 54 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009757f04: add sp, sp, #0x50
- 0xfffffe0009757f08: retabsppc 0xfffffe0009757e68
+ 0xfffffe000980f738: retabsppc 0xfffffe000980f698
  0xfffffe0009757f0c: ldr x8, [x22, #0xc30]
- 0xfffffe0009757f10: mov w9, #0x360
+ 0xfffffe000980f740: mov w9, #0x363
  0xfffffe0009757f18: ldr x8, [x22, #0xc30]
- 0xfffffe0009757f1c: mov w9, #0x361
+ 0xfffffe000980f74c: mov w9, #0x364
```
##### `0xfffffe0009758ce8` → `0xfffffe0009810518` (159 → 159 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009758f2c: add sp, sp, #0x90
- 0xfffffe0009758f30: retabsppc 0xfffffe0009758cec
+ 0xfffffe0009810760: retabsppc 0xfffffe000981051c
  0xfffffe0009758f34: ldr x8, [x19, #0xc30]
- 0xfffffe0009758f38: mov w9, #0x123e
+ 0xfffffe0009810768: mov w9, #0x124b
  0xfffffe0009758f40: ldr x8, [x19, #0xc30]
- 0xfffffe0009758f44: mov w9, #0x125b
+ 0xfffffe0009810774: mov w9, #0x1268
```
##### `0xfffffe0009758f64` → `0xfffffe0009810794` (105 → 105 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed', '/AppleT8110DART.cpp')
```diff
  0xfffffe00097590c8: add sp, sp, #0x80
- 0xfffffe00097590cc: retabsppc 0xfffffe0009758f68
+ 0xfffffe00098108fc: retabsppc 0xfffffe0009810798
  0xfffffe00097590d0: ldr x8, [x19, #0xc30]
- 0xfffffe00097590d4: mov w9, #0x4c8
+ 0xfffffe0009810904: mov w9, #0x4cb
  0xfffffe00097590f4: ldr x8, [x19, #0xc30]
- 0xfffffe00097590f8: mov w9, #0x148c
+ 0xfffffe0009810928: mov w9, #0x1499
```
</details>

#### Added Functions (2)

| New VA | Instrs | Referenced Strings |
| :--- | ---: | :--- |
| `0xfffffe000981401c` | `7` | — |
| `0xfffffe0009814038` | `7` | — |

## `com.apple.driver.AudioSharedDARTMapperProxy` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe0007d96840` → `0xfffffe0007db6440`
- **Semantic Strings**: `32` → `32` (+0 / -0)

### Section Deltas

| Section | Old Size | New Size | Delta |
| :--- | ---: | ---: | ---: |
| `__TEXT.__const` | `0x20` (32) | `0x20` (32) | `0` |
| `__TEXT.__cstring` | `0x8e9` (2281) | `0x8e9` (2281) | `0` |
| `__TEXT.__os_log` | `0xf8` (248) | `0xf8` (248) | `0` |
| `__TEXT_EXEC.__text` | `0x5afc` (23292) | `0x5afc` (23292) | `0` |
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

- **Functions**: `158` → `158` (`identical=99`, `changed=59`, `added=0`, `removed=0`)

#### Changed Functions

| Old VA | New VA | Instrs (Old → New) | Changed Ops | Referenced Strings |
| :--- | :--- | :---: | ---: | :--- |
| `0xfffffe000a8fc570` | `0xfffffe000a9b4970` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a8fc5c4` | `0xfffffe000a9b49c4` | `15 → 15` | `1` | — |
| `0xfffffe000a8fc600` | `0xfffffe000a9b4a00` | `15 → 15` | `1` | — |
| `0xfffffe000a8fc63c` | `0xfffffe000a9b4a3c` | `38 → 38` | `1` | — |
| `0xfffffe000a8fc6d4` | `0xfffffe000a9b4ad4` | `38 → 38` | `1` | — |
| `0xfffffe000a8fc76c` | `0xfffffe000a9b4b6c` | `15 → 15` | `1` | — |
| `0xfffffe000a8fc7d0` | `0xfffffe000a9b4bd0` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a8fc81c` | `0xfffffe000a9b4c1c` | `28 → 28` | `1` | — |
| `0xfffffe000a8fc8a0` | `0xfffffe000a9b4ca0` | `24 → 24` | `1` | — |
| `0xfffffe000a8fc900` | `0xfffffe000a9b4d00` | `24 → 24` | `1` | — |
| `0xfffffe000a8fc960` | `0xfffffe000a9b4d60` | `156 → 156` | `1` | — |
| `0xfffffe000a8fcbd0` | `0xfffffe000a9b4fd0` | `56 → 56` | `1` | — |
| `0xfffffe000a8fccb0` | `0xfffffe000a9b50b0` | `106 → 106` | `1` | — |
| `0xfffffe000a8fce58` | `0xfffffe000a9b5258` | `21 → 21` | `1` | — |
| `0xfffffe000a8fced0` | `0xfffffe000a9b52d0` | `21 → 21` | `1` | — |
| `0xfffffe000a8fcf24` | `0xfffffe000a9b5324` | `18 → 18` | `1` | — |
| `0xfffffe000a8fcf6c` | `0xfffffe000a9b536c` | `15 → 15` | `1` | — |
| `0xfffffe000a8fcfb0` | `0xfffffe000a9b53b0` | `21 → 21` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a8fd014` | `0xfffffe000a9b5414` | `7 → 7` | `1` | `/Library/Caches/com.apple.xbs/3EC75FF0-2A04-4C80-98B5-2476C83B4F…`, `/Library/Caches/com.apple.xbs/9B12FB0C-081A-4BF2-90B3-B59FCF7E10…` |
| `0xfffffe000a8fd060` | `0xfffffe000a9b5460` | `51 → 51` | `1` | — |
| `0xfffffe000a8fd12c` | `0xfffffe000a9b552c` | `65 → 65` | `1` | — |
| `0xfffffe000a8fd61c` | `0xfffffe000a9b5a1c` | `230 → 230` | `1` | — |
| `0xfffffe000a8fdd28` | `0xfffffe000a9b6128` | `210 → 210` | `1` | — |
| `0xfffffe000a8fe070` | `0xfffffe000a9b6470` | `210 → 210` | `1` | — |
| `0xfffffe000a8fe3b8` | `0xfffffe000a9b67b8` | `22 → 22` | `1` | — |
| `0xfffffe000a8fe410` | `0xfffffe000a9b6810` | `29 → 29` | `1` | — |
| `0xfffffe000a8fe4a0` | `0xfffffe000a9b68a0` | `11 → 11` | `1` | — |
| `0xfffffe000a8fe4cc` | `0xfffffe000a9b68cc` | `47 → 47` | `1` | — |
| `0xfffffe000a8fe588` | `0xfffffe000a9b6988` | `407 → 407` | `1` | — |
| `0xfffffe000a8febe4` | `0xfffffe000a9b6fe4` | `174 → 174` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a8fee9c` | `0xfffffe000a9b729c` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a8ff12c` | `0xfffffe000a9b752c` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a8ff3c8` | `0xfffffe000a9b77c8` | `139 → 139` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a8ff5f4` | `0xfffffe000a9b79f4` | `152 → 152` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a8ff960` | `0xfffffe000a9b7d60` | `151 → 151` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a8ffbbc` | `0xfffffe000a9b7fbc` | `170 → 170` | `1` | — |
| `0xfffffe000a8ffe70` | `0xfffffe000a9b8270` | `95 → 95` | `1` | — |
| `0xfffffe000a8fffec` | `0xfffffe000a9b83ec` | `115 → 115` | `1` | — |
| `0xfffffe000a9001c4` | `0xfffffe000a9b85c4` | `93 → 93` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a900338` | `0xfffffe000a9b8738` | `102 → 102` | `1` | — |
| `0xfffffe000a9004d0` | `0xfffffe000a9b88d0` | `57 → 57` | `1` | — |
| `0xfffffe000a9005b4` | `0xfffffe000a9b89b4` | `285 → 285` | `1` | — |
| `0xfffffe000a900a28` | `0xfffffe000a9b8e28` | `145 → 145` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a900c6c` | `0xfffffe000a9b906c` | `90 → 90` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a900de0` | `0xfffffe000a9b91e0` | `142 → 142` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a901018` | `0xfffffe000a9b9418` | `89 → 89` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a901188` | `0xfffffe000a9b9588` | `64 → 64` | `1` | — |
| `0xfffffe000a901288` | `0xfffffe000a9b9688` | `89 → 89` | `1` | — |
| `0xfffffe000a9013ec` | `0xfffffe000a9b97ec` | `102 → 102` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a901584` | `0xfffffe000a9b9984` | `101 → 101` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a901718` | `0xfffffe000a9b9b18` | `81 → 81` | `1` | — |
| `0xfffffe000a901948` | `0xfffffe000a9b9d48` | `26 → 26` | `1` | `started` |
| `0xfffffe000a9019b0` | `0xfffffe000a9b9db0` | `24 → 24` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a901a10` | `0xfffffe000a9b9e10` | `25 → 25` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a901a74` | `0xfffffe000a9b9e74` | `26 → 26` | `1` | `!((mExclaveCommsEndpoint) == nullptr)` |
| `0xfffffe000a901adc` | `0xfffffe000a9b9edc` | `26 → 26` | `1` | `!((mWorkLoop) == nullptr)` |
| `0xfffffe000a901b44` | `0xfffffe000a9b9f44` | `26 → 26` | `1` | `!((provider) == nullptr)` |
| `0xfffffe000a901bac` | `0xfffffe000a9b9fac` | `26 → 26` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a901c14` | `0xfffffe000a9ba014` | `26 → 26` | `1` | `ret = ret == 0 ` |

<details>
<summary><i>View normalized instruction diffs (top 40 of 59)</i></summary>

##### `0xfffffe000a8fc570` → `0xfffffe000a9b4970` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a8fc5b4: ldp x29, x30, [sp], #0x10
- 0xfffffe000a8fc5b8: retabsppc 0xfffffe000a8fc574
+ 0xfffffe000a9b49b8: retabsppc 0xfffffe000a9b4974
```
##### `0xfffffe000a8fc5c4` → `0xfffffe000a9b49c4` (15 → 15 instrs)
```diff
  0xfffffe000a8fc5f8: ldp x29, x30, [sp], #0x10
- 0xfffffe000a8fc5fc: retabsppc 0xfffffe000a8fc5c8
+ 0xfffffe000a9b49fc: retabsppc 0xfffffe000a9b49c8
```
##### `0xfffffe000a8fc600` → `0xfffffe000a9b4a00` (15 → 15 instrs)
```diff
  0xfffffe000a8fc634: ldp x29, x30, [sp], #0x10
- 0xfffffe000a8fc638: retabsppc 0xfffffe000a8fc604
+ 0xfffffe000a9b4a38: retabsppc 0xfffffe000a9b4a04
```
##### `0xfffffe000a8fc63c` → `0xfffffe000a9b4a3c` (38 → 38 instrs)
```diff
  0xfffffe000a8fc6c8: ldp x20, x19, [sp], #0x20
- 0xfffffe000a8fc6cc: autibsppc 0xfffffe000a8fc640
+ 0xfffffe000a9b4acc: autibsppc 0xfffffe000a9b4a40
```
##### `0xfffffe000a8fc6d4` → `0xfffffe000a9b4ad4` (38 → 38 instrs)
```diff
  0xfffffe000a8fc760: ldp x20, x19, [sp], #0x20
- 0xfffffe000a8fc764: autibsppc 0xfffffe000a8fc6d8
+ 0xfffffe000a9b4b64: autibsppc 0xfffffe000a9b4ad8
```
##### `0xfffffe000a8fc76c` → `0xfffffe000a9b4b6c` (15 → 15 instrs)
```diff
  0xfffffe000a8fc79c: ldp x20, x19, [sp], #0x20
- 0xfffffe000a8fc7a0: autibsppc 0xfffffe000a8fc770
+ 0xfffffe000a9b4ba0: autibsppc 0xfffffe000a9b4b70
```
##### `0xfffffe000a8fc7d0` → `0xfffffe000a9b4bd0` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a8fc814: ldp x29, x30, [sp], #0x10
- 0xfffffe000a8fc818: retabsppc 0xfffffe000a8fc7d4
+ 0xfffffe000a9b4c18: retabsppc 0xfffffe000a9b4bd4
```
##### `0xfffffe000a8fc81c` → `0xfffffe000a9b4c1c` (28 → 28 instrs)
```diff
  0xfffffe000a8fc884: ldp x20, x19, [sp], #0x20
- 0xfffffe000a8fc888: retabsppc 0xfffffe000a8fc820
+ 0xfffffe000a9b4c88: retabsppc 0xfffffe000a9b4c20
```
##### `0xfffffe000a8fc8a0` → `0xfffffe000a9b4ca0` (24 → 24 instrs)
```diff
  0xfffffe000a8fc8f8: ldp x20, x19, [sp], #0x20
- 0xfffffe000a8fc8fc: retabsppc 0xfffffe000a8fc8a4
+ 0xfffffe000a9b4cfc: retabsppc 0xfffffe000a9b4ca4
```
##### `0xfffffe000a8fc900` → `0xfffffe000a9b4d00` (24 → 24 instrs)
```diff
  0xfffffe000a8fc958: ldp x20, x19, [sp], #0x20
- 0xfffffe000a8fc95c: retabsppc 0xfffffe000a8fc904
+ 0xfffffe000a9b4d5c: retabsppc 0xfffffe000a9b4d04
```
##### `0xfffffe000a8fc960` → `0xfffffe000a9b4d60` (156 → 156 instrs)
```diff
  0xfffffe000a8fcbc8: add sp, sp, #0x40
- 0xfffffe000a8fcbcc: retabsppc 0xfffffe000a8fc964
+ 0xfffffe000a9b4fcc: retabsppc 0xfffffe000a9b4d64
```
##### `0xfffffe000a8fcbd0` → `0xfffffe000a9b4fd0` (56 → 56 instrs)
```diff
  0xfffffe000a8fcca8: add sp, sp, #0xa0
- 0xfffffe000a8fccac: retabsppc 0xfffffe000a8fcbd4
+ 0xfffffe000a9b50ac: retabsppc 0xfffffe000a9b4fd4
```
##### `0xfffffe000a8fccb0` → `0xfffffe000a9b50b0` (106 → 106 instrs)
```diff
  0xfffffe000a8fce28: add sp, sp, #0x70
- 0xfffffe000a8fce2c: retabsppc 0xfffffe000a8fccb4
+ 0xfffffe000a9b522c: retabsppc 0xfffffe000a9b50b4
```
##### `0xfffffe000a8fce58` → `0xfffffe000a9b5258` (21 → 21 instrs)
```diff
  0xfffffe000a8fcea4: add sp, sp, #0x30
- 0xfffffe000a8fcea8: retabsppc 0xfffffe000a8fce5c
+ 0xfffffe000a9b52a8: retabsppc 0xfffffe000a9b525c
```
##### `0xfffffe000a8fced0` → `0xfffffe000a9b52d0` (21 → 21 instrs)
```diff
  0xfffffe000a8fcf1c: add sp, sp, #0x30
- 0xfffffe000a8fcf20: retabsppc 0xfffffe000a8fced4
+ 0xfffffe000a9b5320: retabsppc 0xfffffe000a9b52d4
```
##### `0xfffffe000a8fcf24` → `0xfffffe000a9b5324` (18 → 18 instrs)
```diff
  0xfffffe000a8fcf60: ldp x20, x19, [sp], #0x20
- 0xfffffe000a8fcf64: autibsppc 0xfffffe000a8fcf28
+ 0xfffffe000a9b5364: autibsppc 0xfffffe000a9b5328
```
##### `0xfffffe000a8fcf6c` → `0xfffffe000a9b536c` (15 → 15 instrs)
```diff
  0xfffffe000a8fcf9c: ldp x20, x19, [sp], #0x20
- 0xfffffe000a8fcfa0: autibsppc 0xfffffe000a8fcf70
+ 0xfffffe000a9b53a0: autibsppc 0xfffffe000a9b5370
```
##### `0xfffffe000a8fcfb0` → `0xfffffe000a9b53b0` (21 → 21 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a8fcffc: ldp x29, x30, [sp], #0x10
- 0xfffffe000a8fd000: retabsppc 0xfffffe000a8fcfb4
+ 0xfffffe000a9b5400: retabsppc 0xfffffe000a9b53b4
```
##### `0xfffffe000a8fd014` → `0xfffffe000a9b5414` (7 → 7 instrs — refs: '/Library/Caches/com.apple.xbs/3EC75FF0-2A04-4C80-98B5-2476C8', '/Library/Caches/com.apple.xbs/9B12FB0C-081A-4BF2-90B3-B59FCF')
```diff
  0xfffffe000a8fd018: adrp x8, 0xfffffe0007d96000
- 0xfffffe000a8fd01c: add x8, x8, #0xf3a
+ 0xfffffe000a9b541c: add x8, x8, #0xb3a
```
##### `0xfffffe000a8fd060` → `0xfffffe000a9b5460` (51 → 51 instrs)
```diff
  0xfffffe000a8fd120: add sp, sp, #0xf0
- 0xfffffe000a8fd124: retabsppc 0xfffffe000a8fd064
+ 0xfffffe000a9b5524: retabsppc 0xfffffe000a9b5464
```
##### `0xfffffe000a8fd12c` → `0xfffffe000a9b552c` (65 → 65 instrs)
```diff
  0xfffffe000a8fd224: add sp, sp, #0x110
- 0xfffffe000a8fd228: retabsppc 0xfffffe000a8fd130
+ 0xfffffe000a9b5628: retabsppc 0xfffffe000a9b5530
```
##### `0xfffffe000a8fd61c` → `0xfffffe000a9b5a1c` (230 → 230 instrs)
```diff
  0xfffffe000a8fd9a4: add sp, sp, #0x150
- 0xfffffe000a8fd9a8: retabsppc 0xfffffe000a8fd620
+ 0xfffffe000a9b5da8: retabsppc 0xfffffe000a9b5a20
```
##### `0xfffffe000a8fdd28` → `0xfffffe000a9b6128` (210 → 210 instrs)
```diff
  0xfffffe000a8fe060: add sp, sp, #0x130
- 0xfffffe000a8fe064: retabsppc 0xfffffe000a8fdd2c
+ 0xfffffe000a9b6464: retabsppc 0xfffffe000a9b612c
```
##### `0xfffffe000a8fe070` → `0xfffffe000a9b6470` (210 → 210 instrs)
```diff
  0xfffffe000a8fe3a8: add sp, sp, #0x130
- 0xfffffe000a8fe3ac: retabsppc 0xfffffe000a8fe074
+ 0xfffffe000a9b67ac: retabsppc 0xfffffe000a9b6474
```
##### `0xfffffe000a8fe3b8` → `0xfffffe000a9b67b8` (22 → 22 instrs)
```diff
  0xfffffe000a8fe408: ldp x20, x19, [sp], #0x20
- 0xfffffe000a8fe40c: retabsppc 0xfffffe000a8fe3bc
+ 0xfffffe000a9b680c: retabsppc 0xfffffe000a9b67bc
```
##### `0xfffffe000a8fe410` → `0xfffffe000a9b6810` (29 → 29 instrs)
```diff
  0xfffffe000a8fe47c: ldp x22, x21, [sp], #0x30
- 0xfffffe000a8fe480: retabsppc 0xfffffe000a8fe414
+ 0xfffffe000a9b6880: retabsppc 0xfffffe000a9b6814
```
##### `0xfffffe000a8fe4a0` → `0xfffffe000a9b68a0` (11 → 11 instrs)
```diff
  0xfffffe000a8fe4c4: add sp, sp, #0x20
- 0xfffffe000a8fe4c8: retabsppc 0xfffffe000a8fe4a4
+ 0xfffffe000a9b68c8: retabsppc 0xfffffe000a9b68a4
```
##### `0xfffffe000a8fe4cc` → `0xfffffe000a9b68cc` (47 → 47 instrs)
```diff
  0xfffffe000a8fe580: add sp, sp, #0x60
- 0xfffffe000a8fe584: retabsppc 0xfffffe000a8fe4d0
+ 0xfffffe000a9b6984: retabsppc 0xfffffe000a9b68d0
```
##### `0xfffffe000a8fe588` → `0xfffffe000a9b6988` (407 → 407 instrs)
```diff
  0xfffffe000a8febb0: add sp, sp, #0xf0
- 0xfffffe000a8febb4: retabsppc 0xfffffe000a8fe58c
+ 0xfffffe000a9b6fb4: retabsppc 0xfffffe000a9b698c
```
##### `0xfffffe000a8febe4` → `0xfffffe000a9b6fe4` (174 → 174 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a8fee70: add sp, sp, #0x60
- 0xfffffe000a8fee74: retabsppc 0xfffffe000a8febe8
+ 0xfffffe000a9b7274: retabsppc 0xfffffe000a9b6fe8
```
##### `0xfffffe000a8fee9c` → `0xfffffe000a9b729c` (164 → 164 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a8ff100: add sp, sp, #0x60
- 0xfffffe000a8ff104: retabsppc 0xfffffe000a8feea0
+ 0xfffffe000a9b7504: retabsppc 0xfffffe000a9b72a0
```
##### `0xfffffe000a8ff12c` → `0xfffffe000a9b752c` (164 → 164 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a8ff390: add sp, sp, #0x60
- 0xfffffe000a8ff394: retabsppc 0xfffffe000a8ff130
+ 0xfffffe000a9b7794: retabsppc 0xfffffe000a9b7530
```
##### `0xfffffe000a8ff3c8` → `0xfffffe000a9b77c8` (139 → 139 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a8ff588: add sp, sp, #0x120
- 0xfffffe000a8ff58c: retabsppc 0xfffffe000a8ff3cc
+ 0xfffffe000a9b798c: retabsppc 0xfffffe000a9b77cc
```
##### `0xfffffe000a8ff5f4` → `0xfffffe000a9b79f4` (152 → 152 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffe000a8ff810: add sp, sp, #0x130
- 0xfffffe000a8ff814: retabsppc 0xfffffe000a8ff5f8
+ 0xfffffe000a9b7c14: retabsppc 0xfffffe000a9b79f8
```
##### `0xfffffe000a8ff960` → `0xfffffe000a9b7d60` (151 → 151 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a8ffb80: add sp, sp, #0x120
- 0xfffffe000a8ffb84: retabsppc 0xfffffe000a8ff964
+ 0xfffffe000a9b7f84: retabsppc 0xfffffe000a9b7d64
```
##### `0xfffffe000a8ffbbc` → `0xfffffe000a9b7fbc` (170 → 170 instrs)
```diff
  0xfffffe000a8ffe40: add sp, sp, #0x140
- 0xfffffe000a8ffe44: retabsppc 0xfffffe000a8ffbc0
+ 0xfffffe000a9b8244: retabsppc 0xfffffe000a9b7fc0
```
##### `0xfffffe000a8ffe70` → `0xfffffe000a9b8270` (95 → 95 instrs)
```diff
  0xfffffe000a8fffd8: add sp, sp, #0xf0
- 0xfffffe000a8fffdc: retabsppc 0xfffffe000a8ffe74
+ 0xfffffe000a9b83dc: retabsppc 0xfffffe000a9b8274
```
##### `0xfffffe000a8fffec` → `0xfffffe000a9b83ec` (115 → 115 instrs)
```diff
  0xfffffe000a9001ac: add sp, sp, #0x160
- 0xfffffe000a9001b0: retabsppc 0xfffffe000a8ffff0
+ 0xfffffe000a9b85b0: retabsppc 0xfffffe000a9b83f0
```
##### `0xfffffe000a9001c4` → `0xfffffe000a9b85c4` (93 → 93 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a90030c: add sp, sp, #0x120
- 0xfffffe000a900310: retabsppc 0xfffffe000a9001c8
+ 0xfffffe000a9b8710: retabsppc 0xfffffe000a9b85c8
```
##### `0xfffffe000a900338` → `0xfffffe000a9b8738` (102 → 102 instrs)
```diff
  0xfffffe000a9004bc: add sp, sp, #0x110
- 0xfffffe000a9004c0: retabsppc 0xfffffe000a90033c
+ 0xfffffe000a9b88c0: retabsppc 0xfffffe000a9b873c
```
</details>

## `com.apple.driver.IODARTFamily` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe00079bab50` → `0xfffffe00079d6e30`
- **Semantic Strings**: `227` → `227` (+0 / -0)

### Section Deltas

| Section | Old Size | New Size | Delta |
| :--- | ---: | ---: | ---: |
| `__TEXT.__cstring` | `0x1efb` (7931) | `0x1efb` (7931) | `0` |
| `__TEXT.__const` | `0x20` (32) | `0x20` (32) | `0` |
| `__TEXT_EXEC.__text` | `0x1380c` (79884) | `0x1380c` (79884) | `0` |
| `__TEXT_EXEC.__auth_stubs` | `0x470` (1136) | `0x470` (1136) | `0` |
| `__DATA.__data` | `0xc8` (200) | `0xc8` (200) | `0` |
| `__DATA.__common` | `0x178` (376) | `0x178` (376) | `0` |
| `__DATA_CONST.__mod_init_func` | `0x38` (56) | `0x38` (56) | `0` |
| `__DATA_CONST.__mod_term_func` | `0x38` (56) | `0x38` (56) | `0` |
| `__DATA_CONST.__const` | `0x26d8` (9944) | `0x26d8` (9944) | `0` |
| `__DATA_CONST.__kalloc_type` | `0x400` (1024) | `0x400` (1024) | `0` |
| `__DATA_CONST.__kalloc_var` | `0x410` (1040) | `0x410` (1040) | `0` |
| `__DATA_CONST.__auth_got` | `0x238` (568) | `0x238` (568) | `0` |
| `__DATA_CONST.__got` | `0xb8` (184) | `0xb8` (184) | `0` |

### String Deltas

_No semantic string changes._
### Function Diff

- **Functions**: `398` → `398` (`identical=184`, `changed=214`, `added=0`, `removed=0`)

#### Changed Functions

| Old VA | New VA | Instrs (Old → New) | Changed Ops | Referenced Strings |
| :--- | :--- | :---: | ---: | :--- |
| `0xfffffe0009fee2e0` | `0xfffffe000a0a62e0` | `280 → 280` | `7` | — |
| `0xfffffe0009ff8fe8` | `0xfffffe000a0b0fe8` | `375 → 375` | `4` | `callPlatformFunction`, `IODARTMapper`, `(%s) %s::%s: passed object %p is not IODARTVMAllocator\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe0009fef180` | `0xfffffe000a0a7180` | `30 → 30` | `2` | — |
| `0xfffffe0009ff41b0` | `0xfffffe000a0ac1b0` | `95 → 95` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009ff4764` | `0xfffffe000a0ac764` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009ff47e8` | `0xfffffe000a0ac7e8` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009ff4ce8` | `0xfffffe000a0acce8` | `78 → 78` | `2` | `_iomdCacheReclaimStop`, `IODARTMapper`, `(%s) %s::%s: result=%d,_reclaimScheduled=%d\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe0009ff72a4` | `0xfffffe000a0af2a4` | `112 → 112` | `2` | `_iovmFree`, `IODARTMapper`, `(%s) %s::%s: free request at 0x%08x has different number of clie…`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe0009ffd7c8` | `0xfffffe000a0b57c8` | `388 → 388` | `2` | `retrieveVMLimits`, `externalMethod`, `IODARTMapperClient`, `(%s) %s::%s: GetAllocations: no structure or descriptor\n` |
| `0xfffffe0009fec160` | `0xfffffe000a0a4160` | `19 → 19` | `1` | `IODART` |
| `0xfffffe0009fec1b4` | `0xfffffe000a0a41b4` | `17 → 17` | `1` | `dead-mappings` |
| `0xfffffe0009fec210` | `0xfffffe000a0a4210` | `19 → 19` | `1` | `IODART` |
| `0xfffffe0009fec294` | `0xfffffe000a0a4294` | `367 → 367` | `1` | `dart-options`, `smmu-options`, `manual-availability`, `relaxed-rw-protections`, +12 more |
| `0xfffffe0009fec850` | `0xfffffe000a0a4850` | `31 → 31` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009fec8cc` | `0xfffffe000a0a48cc` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009feca30` | `0xfffffe000a0a4a30` | `45 → 45` | `1` | — |
| `0xfffffe0009fecae4` | `0xfffffe000a0a4ae4` | `13 → 13` | `1` | — |
| `0xfffffe0009fecb34` | `0xfffffe000a0a4b34` | `39 → 39` | `1` | — |
| `0xfffffe0009fecbd0` | `0xfffffe000a0a4bd0` | `60 → 60` | `1` | — |
| `0xfffffe0009feccc0` | `0xfffffe000a0a4cc0` | `39 → 39` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009fecd8c` | `0xfffffe000a0a4d8c` | `209 → 209` | `1` | `pt-region-%d`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009fed0d0` | `0xfffffe000a0a50d0` | `83 → 83` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009fed21c` | `0xfffffe000a0a521c` | `77 → 77` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0009fed350` | `0xfffffe000a0a5350` | `109 → 109` | `1` | `%s(%d): L%u(%d) page table @ %p:\n`, `  %016llx`, `%s L%u(%d): %04X:`, `%s\n` |
| `0xfffffe0009fed504` | `0xfffffe000a0a5504` | `50 → 50` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0009fed5cc` | `0xfffffe000a0a55cc` | `648 → 648` | `1` | `real-time`, `l%u-tt-%u`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, +3 more |
| `0xfffffe0009fee038` | `0xfffffe000a0a6038` | `57 → 57` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0009fee168` | `0xfffffe000a0a6168` | `43 → 43` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009fee238` | `0xfffffe000a0a6238` | `42 → 42` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009fee740` | `0xfffffe000a0a6740` | `40 → 40` | `1` | — |
| `0xfffffe0009fee7f8` | `0xfffffe000a0a67f8` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009fee95c` | `0xfffffe000a0a695c` | `171 → 171` | `1` | `_errorHandlerUnregister`, `IODART`, `(%s) %s::%s: client_function=%p,%p clientObject=%p,%p clientOpti…`, `/IODART.cpp`, +1 more |
| `0xfffffe0009feec44` | `0xfffffe000a0a6c44` | `13 → 13` | `1` | — |
| `0xfffffe0009feec78` | `0xfffffe000a0a6c78` | `19 → 19` | `1` | — |
| `0xfffffe0009feed4c` | `0xfffffe000a0a6d4c` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe0009feeda0` | `0xfffffe000a0a6da0` | `14 → 14` | `1` | — |
| `0xfffffe0009feedd8` | `0xfffffe000a0a6dd8` | `14 → 14` | `1` | — |
| `0xfffffe0009feee20` | `0xfffffe000a0a6e20` | `15 → 15` | `1` | — |
| `0xfffffe0009feee84` | `0xfffffe000a0a6e84` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe0009feeed0` | `0xfffffe000a0a6ed0` | `27 → 27` | `1` | — |
| `0xfffffe0009feef50` | `0xfffffe000a0a6f50` | `23 → 23` | `1` | — |
| `0xfffffe0009feefac` | `0xfffffe000a0a6fac` | `23 → 23` | `1` | — |
| `0xfffffe0009fef008` | `0xfffffe000a0a7008` | `27 → 27` | `1` | — |
| `0xfffffe0009fef074` | `0xfffffe000a0a7074` | `45 → 45` | `1` | — |
| `0xfffffe0009fef128` | `0xfffffe000a0a7128` | `22 → 22` | `1` | — |
| `0xfffffe0009fef2c8` | `0xfffffe000a0a72c8` | `38 → 38` | `1` | `IODART`, `IODARTMapperNub` |
| `0xfffffe0009fef360` | `0xfffffe000a0a7360` | `12 → 12` | `1` | — |
| `0xfffffe0009fef3ac` | `0xfffffe000a0a73ac` | `19 → 19` | `1` | `IODARTClient` |
| `0xfffffe0009fef400` | `0xfffffe000a0a7400` | `14 → 14` | `1` | — |
| `0xfffffe0009fef438` | `0xfffffe000a0a7438` | `14 → 14` | `1` | — |
| `0xfffffe0009fef480` | `0xfffffe000a0a7480` | `15 → 15` | `1` | — |
| `0xfffffe0009fef4e4` | `0xfffffe000a0a74e4` | `19 → 19` | `1` | `IODARTClient` |
| `0xfffffe0009fef530` | `0xfffffe000a0a7530` | `27 → 27` | `1` | — |
| `0xfffffe0009fef5b0` | `0xfffffe000a0a75b0` | `23 → 23` | `1` | — |
| `0xfffffe0009fef60c` | `0xfffffe000a0a760c` | `23 → 23` | `1` | — |
| `0xfffffe0009fef670` | `0xfffffe000a0a7670` | `33 → 33` | `1` | — |
| `0xfffffe0009fef6f4` | `0xfffffe000a0a76f4` | `77 → 77` | `1` | `destroyMapper` |
| `0xfffffe0009fef828` | `0xfffffe000a0a7828` | `32 → 32` | `1` | — |
| `0xfffffe0009fef8a8` | `0xfffffe000a0a78a8` | `96 → 96` | `1` | `_mapClientBuffer`, `IODARTClient`, `(%s) %s::%s: descriptor map failed\n`, `/IODARTClient.cpp`, +1 more |
| `0xfffffe0009fefa28` | `0xfffffe000a0a7a28` | `62 → 62` | `1` | — |
| … | … | … | … | _154 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 214)</i></summary>

##### `0xfffffe0009fee2e0` → `0xfffffe000a0a62e0` (280 → 280 instrs)
```diff
  0xfffffe0009fee38c: ldp x26, x25, [sp], #0x50
- 0xfffffe0009fee390: autibsppc 0xfffffe0009fee2e4
+ 0xfffffe000a0a6390: autibsppc 0xfffffe000a0a62e4
  0xfffffe0009fee3d8: ldp x26, x25, [sp], #0x50
- 0xfffffe0009fee3dc: autibsppc 0xfffffe0009fee2e4
+ 0xfffffe000a0a63dc: autibsppc 0xfffffe000a0a62e4
  0xfffffe0009fee410: ldp x26, x25, [sp], #0x50
- 0xfffffe0009fee414: retabsppc 0xfffffe0009fee2e4
+ 0xfffffe000a0a6414: retabsppc 0xfffffe000a0a62e4
  0xfffffe0009fee4fc: ldp x26, x25, [sp], #0x50
- 0xfffffe0009fee500: autibsppc 0xfffffe0009fee2e4
+ 0xfffffe000a0a6500: autibsppc 0xfffffe000a0a62e4
  0xfffffe0009fee5d0: ldp x26, x25, [sp], #0x50
- 0xfffffe0009fee5d4: autibsppc 0xfffffe0009fee2e4
+ 0xfffffe000a0a65d4: autibsppc 0xfffffe000a0a62e4
  0xfffffe0009fee678: ldp x26, x25, [sp], #0x50
- 0xfffffe0009fee67c: autibsppc 0xfffffe0009fee2e4
+ 0xfffffe000a0a667c: autibsppc 0xfffffe000a0a62e4
  0xfffffe0009fee72c: ldp x26, x25, [sp], #0x50
- 0xfffffe0009fee730: autibsppc 0xfffffe0009fee2e4
+ 0xfffffe000a0a6730: autibsppc 0xfffffe000a0a62e4
```
##### `0xfffffe0009ff8fe8` → `0xfffffe000a0b0fe8` (375 → 375 instrs — refs: 'callPlatformFunction', 'IODARTMapper', '(%s) %s::%s: passed object %p is not IODARTVMAllocator\n')
```diff
  0xfffffe0009ff924c: add sp, sp, #0x90
- 0xfffffe0009ff9250: autibsppc 0xfffffe0009ff8fec
+ 0xfffffe000a0b1250: autibsppc 0xfffffe000a0b0fec
  0xfffffe0009ff92e4: add sp, sp, #0x90
- 0xfffffe0009ff92e8: autibsppc 0xfffffe0009ff8fec
+ 0xfffffe000a0b12e8: autibsppc 0xfffffe000a0b0fec
  0xfffffe0009ff93f0: add sp, sp, #0x90
- 0xfffffe0009ff93f4: retabsppc 0xfffffe0009ff8fec
+ 0xfffffe000a0b13f4: retabsppc 0xfffffe000a0b0fec
  0xfffffe0009ff9434: add sp, sp, #0x90
- 0xfffffe0009ff9438: autibsppc 0xfffffe0009ff8fec
+ 0xfffffe000a0b1438: autibsppc 0xfffffe000a0b0fec
```
##### `0xfffffe0009fef180` → `0xfffffe000a0a7180` (30 → 30 instrs)
```diff
  0xfffffe0009fef1b8: ldp x22, x21, [sp], #0x30
- 0xfffffe0009fef1bc: retabsppc 0xfffffe0009fef184
+ 0xfffffe000a0a71bc: retabsppc 0xfffffe000a0a7184
  0xfffffe0009fef1e4: ldp x22, x21, [sp], #0x30
- 0xfffffe0009fef1e8: autibsppc 0xfffffe0009fef184
+ 0xfffffe000a0a71e8: autibsppc 0xfffffe000a0a7184
```
##### `0xfffffe0009ff41b0` → `0xfffffe000a0ac1b0` (95 → 95 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009ff41fc: add sp, sp, #0x40
- 0xfffffe0009ff4200: retabsppc 0xfffffe0009ff41b4
+ 0xfffffe000a0ac200: retabsppc 0xfffffe000a0ac1b4
  0xfffffe0009ff42c8: add sp, sp, #0x40
- 0xfffffe0009ff42cc: autibsppc 0xfffffe0009ff41b4
+ 0xfffffe000a0ac2cc: autibsppc 0xfffffe000a0ac1b4
```
##### `0xfffffe0009ff4764` → `0xfffffe000a0ac764` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009ff47a8: add sp, sp, #0x40
- 0xfffffe0009ff47ac: autibsppc 0xfffffe0009ff4768
+ 0xfffffe000a0ac7ac: autibsppc 0xfffffe000a0ac768
  0xfffffe0009ff47bc: add sp, sp, #0x40
- 0xfffffe0009ff47c0: retabsppc 0xfffffe0009ff4768
+ 0xfffffe000a0ac7c0: retabsppc 0xfffffe000a0ac768
```
##### `0xfffffe0009ff47e8` → `0xfffffe000a0ac7e8` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009ff482c: add sp, sp, #0x40
- 0xfffffe0009ff4830: autibsppc 0xfffffe0009ff47ec
+ 0xfffffe000a0ac830: autibsppc 0xfffffe000a0ac7ec
  0xfffffe0009ff4840: add sp, sp, #0x40
- 0xfffffe0009ff4844: retabsppc 0xfffffe0009ff47ec
+ 0xfffffe000a0ac844: retabsppc 0xfffffe000a0ac7ec
```
##### `0xfffffe0009ff4ce8` → `0xfffffe000a0acce8` (78 → 78 instrs — refs: '_iomdCacheReclaimStop', 'IODARTMapper', '(%s) %s::%s: result=%d,_reclaimScheduled=%d\n')
```diff
  0xfffffe0009ff4db0: add sp, sp, #0x50
- 0xfffffe0009ff4db4: retabsppc 0xfffffe0009ff4cec
+ 0xfffffe000a0acdb4: retabsppc 0xfffffe000a0accec
  0xfffffe0009ff4df0: add sp, sp, #0x50
- 0xfffffe0009ff4df4: autibsppc 0xfffffe0009ff4cec
+ 0xfffffe000a0acdf4: autibsppc 0xfffffe000a0accec
```
##### `0xfffffe0009ff72a4` → `0xfffffe000a0af2a4` (112 → 112 instrs — refs: '_iovmFree', 'IODARTMapper', '(%s) %s::%s: free request at 0x%08x has different number of ')
```diff
  0xfffffe0009ff737c: add sp, sp, #0xa0
- 0xfffffe0009ff7380: autibsppc 0xfffffe0009ff72a8
+ 0xfffffe000a0af380: autibsppc 0xfffffe000a0af2a8
  0xfffffe0009ff7438: add sp, sp, #0xa0
- 0xfffffe0009ff743c: retabsppc 0xfffffe0009ff72a8
+ 0xfffffe000a0af43c: retabsppc 0xfffffe000a0af2a8
```
##### `0xfffffe0009ffd7c8` → `0xfffffe000a0b57c8` (388 → 388 instrs — refs: 'retrieveVMLimits', 'externalMethod', 'IODARTMapperClient')
```diff
  0xfffffe0009ffdbe4: add sp, sp, #0xa0
- 0xfffffe0009ffdbe8: autibsppc 0xfffffe0009ffd7cc
+ 0xfffffe000a0b5be8: autibsppc 0xfffffe000a0b57cc
  0xfffffe0009ffdc30: add sp, sp, #0xa0
- 0xfffffe0009ffdc34: retabsppc 0xfffffe0009ffd7cc
+ 0xfffffe000a0b5c34: retabsppc 0xfffffe000a0b57cc
```
##### `0xfffffe0009fec160` → `0xfffffe000a0a4160` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe0009fec1a4: ldp x29, x30, [sp], #0x10
- 0xfffffe0009fec1a8: retabsppc 0xfffffe0009fec164
+ 0xfffffe000a0a41a8: retabsppc 0xfffffe000a0a4164
```
##### `0xfffffe0009fec1b4` → `0xfffffe000a0a41b4` (17 → 17 instrs — refs: 'dead-mappings')
```diff
  0xfffffe0009fec1f0: ldp x29, x30, [sp], #0x10
- 0xfffffe0009fec1f4: retabsppc 0xfffffe0009fec1b8
+ 0xfffffe000a0a41f4: retabsppc 0xfffffe000a0a41b8
```
##### `0xfffffe0009fec210` → `0xfffffe000a0a4210` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe0009fec254: ldp x29, x30, [sp], #0x10
- 0xfffffe0009fec258: retabsppc 0xfffffe0009fec214
+ 0xfffffe000a0a4258: retabsppc 0xfffffe000a0a4214
```
##### `0xfffffe0009fec294` → `0xfffffe000a0a4294` (367 → 367 instrs — refs: 'dart-options', 'smmu-options', 'manual-availability')
```diff
  0xfffffe0009fec7a4: add sp, sp, #0x60
- 0xfffffe0009fec7a8: retabsppc 0xfffffe0009fec298
+ 0xfffffe000a0a47a8: retabsppc 0xfffffe000a0a4298
```
##### `0xfffffe0009fec850` → `0xfffffe000a0a4850` (31 → 31 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009fec894: add sp, sp, #0x30
- 0xfffffe0009fec898: retabsppc 0xfffffe0009fec854
+ 0xfffffe000a0a4898: retabsppc 0xfffffe000a0a4854
```
##### `0xfffffe0009fec8cc` → `0xfffffe000a0a48cc` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009fec9f8: add sp, sp, #0x50
- 0xfffffe0009fec9fc: autibsppc 0xfffffe0009fec8d0
+ 0xfffffe000a0a49fc: autibsppc 0xfffffe000a0a48d0
```
##### `0xfffffe0009feca30` → `0xfffffe000a0a4a30` (45 → 45 instrs)
```diff
  0xfffffe0009fecadc: ldp x22, x21, [sp], #0x30
- 0xfffffe0009fecae0: retabsppc 0xfffffe0009feca34
+ 0xfffffe000a0a4ae0: retabsppc 0xfffffe000a0a4a34
```
##### `0xfffffe0009fecae4` → `0xfffffe000a0a4ae4` (13 → 13 instrs)
```diff
  0xfffffe0009fecb10: ldp x20, x19, [sp], #0x20
- 0xfffffe0009fecb14: retabsppc 0xfffffe0009fecae8
+ 0xfffffe000a0a4b14: retabsppc 0xfffffe000a0a4ae8
```
##### `0xfffffe0009fecb34` → `0xfffffe000a0a4b34` (39 → 39 instrs)
```diff
  0xfffffe0009fecbc4: ldp x22, x21, [sp], #0x30
- 0xfffffe0009fecbc8: autibsppc 0xfffffe0009fecb34
+ 0xfffffe000a0a4bc8: autibsppc 0xfffffe000a0a4b34
```
##### `0xfffffe0009fecbd0` → `0xfffffe000a0a4bd0` (60 → 60 instrs)
```diff
  0xfffffe0009feccb8: ldp x22, x21, [sp], #0x30
- 0xfffffe0009feccbc: retabsppc 0xfffffe0009fecbd4
+ 0xfffffe000a0a4cbc: retabsppc 0xfffffe000a0a4bd4
```
##### `0xfffffe0009feccc0` → `0xfffffe000a0a4cc0` (39 → 39 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009fecd30: add sp, sp, #0x40
- 0xfffffe0009fecd34: retabsppc 0xfffffe0009feccc4
+ 0xfffffe000a0a4d34: retabsppc 0xfffffe000a0a4cc4
```
##### `0xfffffe0009fecd8c` → `0xfffffe000a0a4d8c` (209 → 209 instrs — refs: 'pt-region-%d', '/IODART.cpp', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0009fed034: add sp, sp, #0x110
- 0xfffffe0009fed038: retabsppc 0xfffffe0009fecd90
+ 0xfffffe000a0a5038: retabsppc 0xfffffe000a0a4d90
```
##### `0xfffffe0009fed0d0` → `0xfffffe000a0a50d0` (83 → 83 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009fed1e4: add sp, sp, #0x30
- 0xfffffe0009fed1e8: retabsppc 0xfffffe0009fed0d4
+ 0xfffffe000a0a51e8: retabsppc 0xfffffe000a0a50d4
```
##### `0xfffffe0009fed21c` → `0xfffffe000a0a521c` (77 → 77 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0009fed2f4: add sp, sp, #0x70
- 0xfffffe0009fed2f8: retabsppc 0xfffffe0009fed220
+ 0xfffffe000a0a52f8: retabsppc 0xfffffe000a0a5220
```
##### `0xfffffe0009fed350` → `0xfffffe000a0a5350` (109 → 109 instrs — refs: '%s(%d): L%u(%d) page table @ %p:\n', '  %016llx', '%s L%u(%d): %04X:')
```diff
  0xfffffe0009fed418: add sp, sp, #0x1a0
- 0xfffffe0009fed41c: retabsppc 0xfffffe0009fed354
+ 0xfffffe000a0a541c: retabsppc 0xfffffe000a0a5354
```
##### `0xfffffe0009fed504` → `0xfffffe000a0a5504` (50 → 50 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0009fed57c: add sp, sp, #0x30
- 0xfffffe0009fed580: retabsppc 0xfffffe0009fed508
+ 0xfffffe000a0a5580: retabsppc 0xfffffe000a0a5508
```
##### `0xfffffe0009fed5cc` → `0xfffffe000a0a55cc` (648 → 648 instrs — refs: 'real-time', 'l%u-tt-%u', '/IODART.cpp')
```diff
  0xfffffe0009fedf20: add sp, sp, #0x130
- 0xfffffe0009fedf24: retabsppc 0xfffffe0009fed5d0
+ 0xfffffe000a0a5f24: retabsppc 0xfffffe000a0a55d0
```
##### `0xfffffe0009fee038` → `0xfffffe000a0a6038` (57 → 57 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0009fee0cc: add sp, sp, #0x30
- 0xfffffe0009fee0d0: retabsppc 0xfffffe0009fee03c
+ 0xfffffe000a0a60d0: retabsppc 0xfffffe000a0a603c
```
##### `0xfffffe0009fee168` → `0xfffffe000a0a6168` (43 → 43 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009fee1e8: add sp, sp, #0x40
- 0xfffffe0009fee1ec: retabsppc 0xfffffe0009fee16c
+ 0xfffffe000a0a61ec: retabsppc 0xfffffe000a0a616c
```
##### `0xfffffe0009fee238` → `0xfffffe000a0a6238` (42 → 42 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009fee2a8: add sp, sp, #0x40
- 0xfffffe0009fee2ac: autibsppc 0xfffffe0009fee23c
+ 0xfffffe000a0a62ac: autibsppc 0xfffffe000a0a623c
```
##### `0xfffffe0009fee740` → `0xfffffe000a0a6740` (40 → 40 instrs)
```diff
  0xfffffe0009fee7d8: ldp x24, x23, [sp], #0x40
- 0xfffffe0009fee7dc: retabsppc 0xfffffe0009fee744
+ 0xfffffe000a0a67dc: retabsppc 0xfffffe000a0a6744
```
##### `0xfffffe0009fee7f8` → `0xfffffe000a0a67f8` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009fee930: add sp, sp, #0x70
- 0xfffffe0009fee934: retabsppc 0xfffffe0009fee7fc
+ 0xfffffe000a0a6934: retabsppc 0xfffffe000a0a67fc
```
##### `0xfffffe0009fee95c` → `0xfffffe000a0a695c` (171 → 171 instrs — refs: '_errorHandlerUnregister', 'IODART', '(%s) %s::%s: client_function=%p,%p clientObject=%p,%p client')
```diff
  0xfffffe0009feebcc: add sp, sp, #0xd0
- 0xfffffe0009feebd0: retabsppc 0xfffffe0009fee960
+ 0xfffffe000a0a6bd0: retabsppc 0xfffffe000a0a6960
```
##### `0xfffffe0009feec44` → `0xfffffe000a0a6c44` (13 → 13 instrs)
```diff
  0xfffffe0009feec70: add sp, sp, #0x20
- 0xfffffe0009feec74: retabsppc 0xfffffe0009feec48
+ 0xfffffe000a0a6c74: retabsppc 0xfffffe000a0a6c48
```
##### `0xfffffe0009feec78` → `0xfffffe000a0a6c78` (19 → 19 instrs)
```diff
  0xfffffe0009feecbc: ldp x20, x19, [sp], #0x20
- 0xfffffe0009feecc0: retabsppc 0xfffffe0009feec7c
+ 0xfffffe000a0a6cc0: retabsppc 0xfffffe000a0a6c7c
```
##### `0xfffffe0009feed4c` → `0xfffffe000a0a6d4c` (19 → 19 instrs — refs: 'IODARTMapperNub')
```diff
  0xfffffe0009feed90: ldp x29, x30, [sp], #0x10
- 0xfffffe0009feed94: retabsppc 0xfffffe0009feed50
+ 0xfffffe000a0a6d94: retabsppc 0xfffffe000a0a6d50
```
##### `0xfffffe0009feeda0` → `0xfffffe000a0a6da0` (14 → 14 instrs)
```diff
  0xfffffe0009feedd0: ldp x29, x30, [sp], #0x10
- 0xfffffe0009feedd4: retabsppc 0xfffffe0009feeda4
+ 0xfffffe000a0a6dd4: retabsppc 0xfffffe000a0a6da4
```
##### `0xfffffe0009feedd8` → `0xfffffe000a0a6dd8` (14 → 14 instrs)
```diff
  0xfffffe0009feee08: ldp x29, x30, [sp], #0x10
- 0xfffffe0009feee0c: retabsppc 0xfffffe0009feeddc
+ 0xfffffe000a0a6e0c: retabsppc 0xfffffe000a0a6ddc
```
##### `0xfffffe0009feee20` → `0xfffffe000a0a6e20` (15 → 15 instrs)
```diff
  0xfffffe0009feee50: ldp x20, x19, [sp], #0x20
- 0xfffffe0009feee54: autibsppc 0xfffffe0009feee24
+ 0xfffffe000a0a6e54: autibsppc 0xfffffe000a0a6e24
```
##### `0xfffffe0009feee84` → `0xfffffe000a0a6e84` (19 → 19 instrs — refs: 'IODARTMapperNub')
```diff
  0xfffffe0009feeec8: ldp x29, x30, [sp], #0x10
- 0xfffffe0009feeecc: retabsppc 0xfffffe0009feee88
+ 0xfffffe000a0a6ecc: retabsppc 0xfffffe000a0a6e88
```
##### `0xfffffe0009feeed0` → `0xfffffe000a0a6ed0` (27 → 27 instrs)
```diff
  0xfffffe0009feef34: ldp x20, x19, [sp], #0x20
- 0xfffffe0009feef38: retabsppc 0xfffffe0009feeed4
+ 0xfffffe000a0a6f38: retabsppc 0xfffffe000a0a6ed4
```
</details>
