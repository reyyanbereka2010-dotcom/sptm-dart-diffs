# DART High-Level Diff: 27.0 (24A437) → 27.2 beta (24B5084k)

## Kext Overview

| Kext | Status | Functions (Old → New) | Changed / Added / Removed | Strings (+/-) |
| :--- | :--- | :---: | :---: | :---: |
| `com.apple.driver.AppleT8110DART` | `changed` | `169 → 171` | `113 / +2 / -0` | `+0 / -0` |
| `com.apple.driver.AudioSharedDARTMapperProxy` | `changed` | `158 → 158` | `59 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.IODARTFamily` | `changed` | `398 → 398` | `214 / +0 / -0` | `+0 / -0` |

## `com.apple.driver.AppleT8110DART` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe0007799e70` → `0xfffffe00077b2130`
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
| `0xfffffe0009758508` | `0xfffffe000981bd78` | `166 → 166` | `20` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleT8110DART.cpp` |
| `0xfffffe000974e574` | `0xfffffe0009811de4` | `1034 → 1034` | `14` | `sids`, `bypass`, `bypass-address`, `pio-granularity`, +53 more |
| `0xfffffe000974f59c` | `0xfffffe0009812e0c` | `1446 → 1446` | `14` | `protection-granularity`, `vm-size`, `vm-base`, `vm-alignment`, +23 more |
| `0xfffffe0009751084` | `0xfffffe00098148f4` | `599 → 599` | `14` | `dual-vc-llt-workaround-%d`, `filter-data-instance-%d`, `dapf-instance-%d`, `allow-dram-apf-slices-%d`, +7 more |
| `0xfffffe000974db7c` | `0xfffffe00098113ec` | `638 → 638` | `11` | `start`, `AppleT8110DART`, `(%s) %s::%s: Full state capture log option ignored -- requires l…`, `dart-id`, +8 more |
| `0xfffffe0009751e94` | `0xfffffe0009815704` | `255 → 255` | `11` | `_prepareForPowerDown`, `AppleT8110DART`, `(%s) %s::%s: TLIMITs clamped. Client reset required!\n`, `/AppleT8110DART.h`, +4 more |
| `0xfffffe0009753908` | `0xfffffe0009817178` | `177 → 177` | `9` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000975733c` | `0xfffffe000981abac` | `339 → 339` | `9` | `AppleT8110DART.cpp`, `no `, `"%s (%p): Secondary exception DART instance %u %sSID %d" @%s:%d`, `_secondaryException`, +9 more |
| `0xfffffe000975b248` | `0xfffffe000981eab8` | `230 → 230` | `9` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleT8110DART.cpp` |
| `0xfffffe0009753bcc` | `0xfffffe000981743c` | `189 → 189` | `7` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `(%s) %s:%u: VERIFY failed`, +2 more |
| `0xfffffe0009754a18` | `0xfffffe0009818288` | `216 → 216` | `7` | `AppleT8110DART.cpp`, `"%s (%p): Segment table changed: md %p page %#x segmentRefs[%#ll…`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffe0009752c9c` | `0xfffffe000981650c` | `109 → 109` | `6` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `"%s: failed to create dynamic SID %u for mapper %p: 0x%x" @%s:%d` |
| `0xfffffe0009753664` | `0xfffffe0009816ed4` | `144 → 144` | `6` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0009754824` | `0xfffffe0009818094` | `125 → 125` | `6` | `/AppleT8110DART.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000975588c` | `0xfffffe00098190fc` | `416 → 416` | `6` | `SMMU`, `DART`, ` after shutdown`, `_fatalException`, +28 more |
| `0xfffffe000975c31c` | `0xfffffe000981fbc4` | `110 → 110` | `6` | `AppleT8110DART.cpp`, `"%s (%p): Instance %d SID %d TTBR (0x%08x) is not valid" @%s:%d`, `"%s (%p): Instance %d SID %d TTBR (0x%08x) PA 0x%016llx != expec…`, `"%s (%p): Instance %d is not locked" @%s:%d`, +2 more |
| `0xfffffe000975276c` | `0xfffffe0009815fdc` | `74 → 74` | `5` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009752e50` | `0xfffffe00098166c0` | `140 → 140` | `5` | `AppleT8110DART.cpp`, `"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffe0009753ec0` | `0xfffffe0009817730` | `110 → 110` | `5` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000975534c` | `0xfffffe0009818bbc` | `336 → 336` | `5` | `write`, `read`, ` after shutdown`, ` when unavailable`, +15 more |
| `0xfffffe00097563f0` | `0xfffffe0009819c60` | `498 → 498` | `5` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `unknown`, +1 more |
| `0xfffffe0009750c34` | `0xfffffe00098144a4` | `152 → 152` | `4` | `dart-tunables-instance-%d`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009750f08` | `0xfffffe0009814778` | `95 → 95` | `4` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009751be0` | `0xfffffe0009815450` | `72 → 72` | `4` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009752894` | `0xfffffe0009816104` | `168 → 168` | `4` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009754ec4` | `0xfffffe0009818734` | `290 → 290` | `4` | `SMMU`, `DART`, ` after shutdown`, `_fatalExceptionPreGen2_2`, +26 more |
| `0xfffffe00097587a0` | `0xfffffe000981c010` | `2709 → 2709` | `4` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000975b5e0` | `0xfffffe000981ee50` | `101 → 101` | `4` | `AppleT8110DART.cpp`, `"%s[%d]: full bypass mode not supported and bypass-%d property d…`, `"%s[%d]: page size is incorrectly configured: config %#x actual …`, `"%s[%d]: access region protection is incorrectly configured: EDT…` |
| `0xfffffe000975b774` | `0xfffffe000981efe4` | `112 → 112` | `4` | `_dartInitializeStateCapture`, `AppleT8110DART`, `(%s) %s::%s: DART state capture %p\n`, `/AppleT8110DART.cpp`, +1 more |
| `0xfffffe00097519e0` | `0xfffffe0009815250` | `128 → 128` | `3` | `clock-protection-slice-index`, `dart-ungang-shared-ps`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097523d4` | `0xfffffe0009815c44` | `85 → 85` | `3` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009752b34` | `0xfffffe00098163a4` | `90 → 90` | `3` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009753080` | `0xfffffe00098168f0` | `43 → 43` | `3` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `"%s: Unsupported DART version %x" @%s:%d` |
| `0xfffffe0009753248` | `0xfffffe0009816ab8` | `154 → 154` | `3` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097542c4` | `0xfffffe0009817b34` | `261 → 261` | `3` | `_interruptAction`, `AppleT8110DART`, `(%s) %s::%s: DART interrupt while dirty shutdown is in progress\…`, `(%s) %s::%s: Spurious DART/SMMU interrupt: interrupt index %d\n`, +2 more |
| `0xfffffe0009755f0c` | `0xfffffe000981977c` | `250 → 250` | `3` | `read`, `write`, ` after shutdown`, ` when unavailable`, +11 more |
| `0xfffffe000975718c` | `0xfffffe000981a9fc` | `54 → 54` | `3` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009757264` | `0xfffffe000981aad4` | `54 → 54` | `3` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097580e8` | `0xfffffe000981b958` | `159 → 159` | `3` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009758364` | `0xfffffe000981bbd4` | `105 → 105` | `3` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleT8110DART.cpp` |
| `0xfffffe000975b934` | `0xfffffe000981f1a4` | `124 → 124` | `3` | `_smmuInitializeStateCapture`, `AppleT8110DART`, `(%s) %s::%s: SMMU state capture %p\n`, `/AppleT8110DART.cpp`, +1 more |
| `0xfffffe000975bbec` | `0xfffffe000981f494` | `140 → 140` | `3` | `still`, `not`, `_gapfAssertState`, `AppleT8110DART`, +5 more |
| `0xfffffe000975c4d4` | `0xfffffe000981fd7c` | `67 → 67` | `3` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009751d78` | `0xfffffe00098155e8` | `71 → 71` | `2` | — |
| `0xfffffe00097531cc` | `0xfffffe0009816a3c` | `31 → 31` | `2` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097534b0` | `0xfffffe0009816d20` | `69 → 69` | `2` | — |
| `0xfffffe00097535c4` | `0xfffffe0009816e34` | `40 → 40` | `2` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009754198` | `0xfffffe0009817a08` | `75 → 75` | `2` | `%s-%d`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097546d8` | `0xfffffe0009817f48` | `19 → 19` | `2` | — |
| `0xfffffe0009754d80` | `0xfffffe00098185f0` | `81 → 81` | `2` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009757de4` | `0xfffffe000981b654` | `47 → 47` | `2` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009757ea0` | `0xfffffe000981b710` | `44 → 44` | `2` | — |
| `0xfffffe0009757f50` | `0xfffffe000981b7c0` | `98 → 98` | `2` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000975c618` | `0xfffffe000981fec0` | `121 → 121` | `2` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000974d8c0` | `0xfffffe0009811130` | `19 → 19` | `1` | `AppleT8110DART` |
| `0xfffffe000974d914` | `0xfffffe0009811184` | `14 → 14` | `1` | — |
| `0xfffffe000974d94c` | `0xfffffe00098111bc` | `14 → 14` | `1` | — |
| `0xfffffe000974d994` | `0xfffffe0009811204` | `15 → 15` | `1` | — |
| `0xfffffe000974d9f8` | `0xfffffe0009811268` | `19 → 19` | `1` | `AppleT8110DART` |
| `0xfffffe000974da44` | `0xfffffe00098112b4` | `27 → 27` | `1` | — |
| … | … | … | … | _53 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 113)</i></summary>

##### `0xfffffe0009758508` → `0xfffffe000981bd78` (166 → 166 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed', '/AppleT8110DART.cpp')
```diff
  0xfffffe0009758738: add sp, sp, #0xb0
- 0xfffffe000975873c: retabsppc 0xfffffe000975850c
+ 0xfffffe000981bfac: retabsppc 0xfffffe000981bd7c
+ 0xfffffe000981bfb0: ldr x8, [x19, #0xc30]
+ 0xfffffe000981bfb4: mov w9, #0x4bc
+ 0xfffffe000981bfb8: b 0xfffffe000981bfdc
+ 0xfffffe000981bfbc: ldr x8, [x19, #0xc30]
+ 0xfffffe000981bfc0: mov w9, #0x4bb
+ 0xfffffe000981bfc4: b 0xfffffe000981bfdc
+ 0xfffffe000981bfc8: ldr x8, [x19, #0xc30]
+ 0xfffffe000981bfcc: mov w9, #0x4ba
+ 0xfffffe000981bfd0: b 0xfffffe000981bfdc
  0xfffffe0009758744: mov w9, #0x4b9
- 0xfffffe0009758748: b 0xfffffe000975876c
- 0xfffffe000975874c: ldr x8, [x19, #0xc30]
- 0xfffffe0009758750: mov w9, #0x4b8
- 0xfffffe0009758754: b 0xfffffe000975876c
- 0xfffffe0009758758: ldr x8, [x19, #0xc30]
- 0xfffffe000975875c: mov w9, #0x4b7
- 0xfffffe0009758760: b 0xfffffe000975876c
- 0xfffffe0009758764: ldr x8, [x19, #0xc30]
- 0xfffffe0009758768: mov w9, #0x4b6
  0xfffffe0009758788: ldr x8, [x19, #0xc30]
- 0xfffffe000975878c: mov w9, #0x14a6
+ 0xfffffe000981bffc: mov w9, #0x14b3
```
##### `0xfffffe000974e574` → `0xfffffe0009811de4` (1034 → 1034 instrs — refs: 'sids', 'bypass', 'bypass-address')
```diff
  0xfffffe000974f474: add sp, sp, #0x60
- 0xfffffe000974f478: retabsppc 0xfffffe000974e578
+ 0xfffffe0009812ce8: retabsppc 0xfffffe0009811de8
  0xfffffe000974f47c: ldr x8, [x19, #0xc30]
- 0xfffffe000974f480: mov w9, #0x5df
+ 0xfffffe0009812cf0: mov w9, #0x5f4
  0xfffffe000974f488: ldr x8, [x19, #0xc30]
- 0xfffffe000974f48c: mov w9, #0x582
+ 0xfffffe0009812cfc: mov w9, #0x597
  0xfffffe000974f494: ldr x8, [x19, #0xc30]
- 0xfffffe000974f498: mov w9, #0x5c9
+ 0xfffffe0009812d08: mov w9, #0x5de
  0xfffffe000974f4a0: ldr x8, [x19, #0xc30]
- 0xfffffe000974f4a4: mov w9, #0x5d3
+ 0xfffffe0009812d14: mov w9, #0x5e8
  0xfffffe000974f4bc: ldr x8, [x19, #0xc30]
- 0xfffffe000974f4c0: mov w9, #0x4f9
+ 0xfffffe0009812d30: mov w9, #0x50e
  0xfffffe000974f4c8: ldr x8, [x19, #0xc30]
- 0xfffffe000974f4cc: mov w9, #0x569
+ 0xfffffe0009812d3c: mov w9, #0x57e
  0xfffffe000974f4d4: ldr x8, [x19, #0xc30]
- 0xfffffe000974f4d8: mov w9, #0x570
+ 0xfffffe0009812d48: mov w9, #0x585
  0xfffffe000974f4e0: ldr x8, [x19, #0xc30]
- 0xfffffe000974f4e4: mov w9, #0x587
+ 0xfffffe0009812d54: mov w9, #0x59c
  0xfffffe000974f4ec: ldr x8, [x19, #0xc30]
- 0xfffffe000974f4f0: mov w9, #0x4f5
+ 0xfffffe0009812d60: mov w9, #0x50a
  0xfffffe000974f4f8: ldr x8, [x19, #0xc30]
- 0xfffffe000974f4fc: mov w9, #0x566
+ 0xfffffe0009812d6c: mov w9, #0x57b
  0xfffffe000974f504: ldr x8, [x19, #0xc30]
- 0xfffffe000974f508: mov w9, #0x56c
+ 0xfffffe0009812d78: mov w9, #0x581
  0xfffffe000974f510: ldr x8, [x19, #0xc30]
- 0xfffffe000974f514: mov w9, #0x5e4
+ 0xfffffe0009812d84: mov w9, #0x5f9
  0xfffffe000974f51c: ldr x8, [x19, #0xc30]
- 0xfffffe000974f520: mov w9, #0x548
+ 0xfffffe0009812d90: mov w9, #0x55d
  ... (14 changed ops total, truncated)
```
##### `0xfffffe000974f59c` → `0xfffffe0009812e0c` (1446 → 1446 instrs — refs: 'protection-granularity', 'vm-size', 'vm-base')
```diff
  0xfffffe000974f8b4: ldr x8, [x19, #0xc30]
- 0xfffffe000974f8b8: mov w9, #0xe3d
+ 0xfffffe0009813128: mov w9, #0xe4a
  0xfffffe000974fc38: ldr x8, [x19, #0xc30]
- 0xfffffe000974fc3c: mov w9, #0xeb8
+ 0xfffffe00098134ac: mov w9, #0xec5
  0xfffffe0009750014: ldr x8, [x19, #0xc30]
- 0xfffffe0009750018: mov w9, #0xf1d
+ 0xfffffe0009813888: mov w9, #0xf2a
  0xfffffe00097500c4: ldr x8, [x19, #0xc30]
- 0xfffffe00097500c8: mov w9, #0xf26
+ 0xfffffe0009813938: mov w9, #0xf33
  0xfffffe0009750170: ldr x8, [x19, #0xc30]
- 0xfffffe0009750174: mov w9, #0xf2d
+ 0xfffffe00098139e4: mov w9, #0xf3a
  0xfffffe00097508ec: add sp, sp, #0x150
- 0xfffffe00097508f0: retabsppc 0xfffffe000974f5a0
+ 0xfffffe0009814160: retabsppc 0xfffffe0009812e10
  0xfffffe00097508fc: ldp x13, x12, [x12]
- 0xfffffe0009750900: mov w14, #0x103e
+ 0xfffffe0009814170: mov w14, #0x104b
  0xfffffe000975092c: ldr x8, [x19, #0xc30]
- 0xfffffe0009750930: mov w9, #0xfc2
+ 0xfffffe00098141a0: mov w9, #0xfcf
  0xfffffe0009750940: ldr x8, [x19, #0xc30]
- 0xfffffe0009750944: mov w9, #0xfa3
+ 0xfffffe00098141b4: mov w9, #0xfb0
  0xfffffe000975094c: ldr x8, [x19, #0xc30]
- 0xfffffe0009750950: mov w9, #0xf0a
+ 0xfffffe00098141c0: mov w9, #0xf17
  0xfffffe0009750958: ldr x8, [x19, #0xc30]
- 0xfffffe000975095c: mov w9, #0xf3f
+ 0xfffffe00098141cc: mov w9, #0xf4c
  0xfffffe0009750964: ldr x8, [x19, #0xc30]
- 0xfffffe0009750968: mov w9, #0xfe7
+ 0xfffffe00098141d8: mov w9, #0xff4
  0xfffffe0009750970: ldr x8, [x19, #0xc30]
- 0xfffffe0009750974: mov w9, #0x102f
+ 0xfffffe00098141e4: mov w9, #0x103c
  0xfffffe000975097c: ldr x8, [x19, #0xc30]
- 0xfffffe0009750980: mov w9, #0xfde
+ 0xfffffe00098141f0: mov w9, #0xfeb
  ... (14 changed ops total, truncated)
```
##### `0xfffffe0009751084` → `0xfffffe00098148f4` (599 → 599 instrs — refs: 'dual-vc-llt-workaround-%d', 'filter-data-instance-%d', 'dapf-instance-%d')
```diff
  0xfffffe000975184c: ldp x28, x27, [sp], #0x60
- 0xfffffe0009751850: retabsppc 0xfffffe0009751088
+ 0xfffffe00098150c0: retabsppc 0xfffffe00098148f8
  0xfffffe0009751854: ldr x8, [x19, #0xc30]
- 0xfffffe0009751858: mov w9, #0x12a7
+ 0xfffffe00098150c8: mov w9, #0x12b4
  0xfffffe000975187c: ldp x10, x11, [x11]
- 0xfffffe0009751880: mov w12, #0x12d3
+ 0xfffffe00098150f0: mov w12, #0x12e0
  0xfffffe00097518a8: ldp x11, x10, [x13, #0x8]
- 0xfffffe00097518ac: mov w12, #0x1358
+ 0xfffffe000981511c: mov w12, #0x1365
  0xfffffe00097518d4: ldr x8, [x19, #0xc30]
- 0xfffffe00097518d8: mov w9, #0x1319
+ 0xfffffe0009815148: mov w9, #0x1326
  0xfffffe00097518e0: ldr x8, [x19, #0xc30]
- 0xfffffe00097518e4: mov w9, #0x134c
+ 0xfffffe0009815154: mov w9, #0x1359
  0xfffffe00097518ec: ldr x8, [x19, #0xc30]
- 0xfffffe00097518f0: mov w9, #0x1348
+ 0xfffffe0009815160: mov w9, #0x1355
  0xfffffe00097518f8: ldr x8, [x19, #0xc30]
- 0xfffffe00097518fc: mov w9, #0x1353
+ 0xfffffe000981516c: mov w9, #0x1360
  0xfffffe000975191c: ldr x8, [x19, #0xc30]
- 0xfffffe0009751920: mov w9, #0x12a3
+ 0xfffffe0009815190: mov w9, #0x12b0
  0xfffffe0009751928: ldr x8, [x19, #0xc30]
- 0xfffffe000975192c: mov w9, #0x12dc
+ 0xfffffe000981519c: mov w9, #0x12e9
  0xfffffe0009751954: ldr x8, [x19, #0xc30]
- 0xfffffe0009751958: mov w9, #0x12b0
+ 0xfffffe00098151c8: mov w9, #0x12bd
  0xfffffe0009751960: ldr x8, [x19, #0xc30]
- 0xfffffe0009751964: mov w9, #0x12ea
+ 0xfffffe00098151d4: mov w9, #0x12f7
  0xfffffe000975196c: ldr x8, [x19, #0xc30]
- 0xfffffe0009751970: mov w9, #0x12b7
+ 0xfffffe00098151e0: mov w9, #0x12c4
  0xfffffe0009751978: ldr x8, [x19, #0xc30]
- 0xfffffe000975197c: mov w9, #0x12bb
+ 0xfffffe00098151ec: mov w9, #0x12c8
  ... (14 changed ops total, truncated)
```
##### `0xfffffe000974db7c` → `0xfffffe00098113ec` (638 → 638 instrs — refs: 'start', 'AppleT8110DART', '(%s) %s::%s: Full state capture log option ignored -- requir')
```diff
  0xfffffe000974e48c: ldp x28, x27, [sp], #0x60
- 0xfffffe000974e490: retabsppc 0xfffffe000974db80
+ 0xfffffe0009811d00: retabsppc 0xfffffe00098113f0
  0xfffffe000974e4c8: ldr w9, [x21]
- 0xfffffe000974e4cc: mov w10, #0xb5
+ 0xfffffe0009811d3c: mov w10, #0xc7
  0xfffffe000974e4ec: ldr x8, [x19, #0xc30]
- 0xfffffe000974e4f0: mov w9, #0xc2
+ 0xfffffe0009811d60: mov w9, #0xd4
  0xfffffe000974e4f8: ldr x8, [x19, #0xc30]
- 0xfffffe000974e4fc: mov w9, #0x110
+ 0xfffffe0009811d6c: mov w9, #0x125
  0xfffffe000974e504: ldr x8, [x19, #0xc30]
- 0xfffffe000974e508: mov w9, #0x6d
+ 0xfffffe0009811d78: mov w9, #0x7f
  0xfffffe000974e510: ldr x8, [x19, #0xc30]
- 0xfffffe000974e514: mov w9, #0x7d
+ 0xfffffe0009811d84: mov w9, #0x8f
  0xfffffe000974e51c: ldr x8, [x19, #0xc30]
- 0xfffffe000974e520: mov w9, #0x81
+ 0xfffffe0009811d90: mov w9, #0x93
  0xfffffe000974e528: ldr x8, [x19, #0xc30]
- 0xfffffe000974e52c: mov w9, #0x82
+ 0xfffffe0009811d9c: mov w9, #0x94
  0xfffffe000974e534: ldr x8, [x19, #0xc30]
- 0xfffffe000974e538: mov w9, #0x87
+ 0xfffffe0009811da8: mov w9, #0x99
  0xfffffe000974e540: ldr x8, [x19, #0xc30]
- 0xfffffe000974e544: mov w9, #0x8c
+ 0xfffffe0009811db4: mov w9, #0x9e
  0xfffffe000974e550: ldr x8, [x19, #0xc30]
- 0xfffffe000974e554: mov w9, #0xc6
+ 0xfffffe0009811dc4: mov w9, #0xd8
```
##### `0xfffffe0009751e94` → `0xfffffe0009815704` (255 → 255 instrs — refs: '_prepareForPowerDown', 'AppleT8110DART', '(%s) %s::%s: TLIMITs clamped. Client reset required!\n')
```diff
  0xfffffe0009752100: ldr x8, [x19, #0xc30]
- 0xfffffe0009752104: mov w9, #0xd35
+ 0xfffffe0009815974: mov w9, #0xd46
  0xfffffe00097521d8: add sp, sp, #0xb0
- 0xfffffe00097521dc: retabsppc 0xfffffe0009751e98
+ 0xfffffe0009815a4c: retabsppc 0xfffffe0009815708
  0xfffffe00097521e0: ldr x8, [x19, #0xc30]
- 0xfffffe00097521e4: mov w9, #0x375
+ 0xfffffe0009815a54: mov w9, #0x378
  0xfffffe00097521ec: ldr x8, [x19, #0xc30]
- 0xfffffe00097521f0: mov w9, #0x36f
+ 0xfffffe0009815a60: mov w9, #0x372
  0xfffffe00097521f8: ldr x8, [x19, #0xc30]
- 0xfffffe00097521fc: mov w9, #0x37f
+ 0xfffffe0009815a6c: mov w9, #0x382
  0xfffffe000975221c: ldr x8, [x19, #0xc30]
- 0xfffffe0009752220: mov w9, #0xd21
+ 0xfffffe0009815a90: mov w9, #0xd32
  0xfffffe0009752228: ldr x8, [x19, #0xc30]
- 0xfffffe000975222c: mov w9, #0xd22
+ 0xfffffe0009815a9c: mov w9, #0xd33
  0xfffffe0009752234: ldr x8, [x19, #0xc30]
- 0xfffffe0009752238: mov w9, #0xd23
+ 0xfffffe0009815aa8: mov w9, #0xd34
  0xfffffe0009752240: ldr x8, [x19, #0xc30]
- 0xfffffe0009752244: mov w9, #0xd84
+ 0xfffffe0009815ab4: mov w9, #0xd93
  0xfffffe0009752250: ldr w9, [x19, #0x14d8]
- 0xfffffe0009752254: mov w10, #0xd79
+ 0xfffffe0009815ac4: mov w10, #0xd8a
  0xfffffe000975227c: ldr x8, [x19, #0xc30]
- 0xfffffe0009752280: mov w9, #0xd2b
+ 0xfffffe0009815af0: mov w9, #0xd3c
```
##### `0xfffffe0009753908` → `0xfffffe0009817178` (177 → 177 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0009753b24: add sp, sp, #0xa0
- 0xfffffe0009753b28: retabsppc 0xfffffe000975390c
+ 0xfffffe0009817398: retabsppc 0xfffffe000981717c
  0xfffffe0009753b2c: ldr x8, [x19, #0xc30]
- 0xfffffe0009753b30: mov w9, #0x3d1
+ 0xfffffe00098173a0: mov w9, #0x3e6
  0xfffffe0009753b38: ldr x8, [x19, #0xc30]
- 0xfffffe0009753b3c: mov w9, #0x3cc
+ 0xfffffe00098173ac: mov w9, #0x3e1
  0xfffffe0009753b44: ldr x8, [x19, #0xc30]
- 0xfffffe0009753b48: mov w9, #0x3d0
+ 0xfffffe00098173b8: mov w9, #0x3e5
  0xfffffe0009753b50: ldr x8, [x19, #0xc30]
- 0xfffffe0009753b54: mov w9, #0x3d5
+ 0xfffffe00098173c4: mov w9, #0x3ea
  0xfffffe0009753b6c: ldr x8, [x19, #0xc30]
- 0xfffffe0009753b70: mov w9, #0x3fa
+ 0xfffffe00098173e0: mov w9, #0x40f
  0xfffffe0009753b90: ldr x8, [x19, #0xc30]
- 0xfffffe0009753b94: mov w9, #0x3ff
+ 0xfffffe0009817404: mov w9, #0x414
  0xfffffe0009753bb4: ldr x8, [x19, #0xc30]
- 0xfffffe0009753bb8: mov w9, #0x3ef
+ 0xfffffe0009817428: mov w9, #0x404
  0xfffffe0009753bc0: ldr x8, [x19, #0xc30]
- 0xfffffe0009753bc4: mov w9, #0x3f3
+ 0xfffffe0009817434: mov w9, #0x408
```
##### `0xfffffe000975733c` → `0xfffffe000981abac` (339 → 339 instrs — refs: 'AppleT8110DART.cpp', 'no ', '"%s (%p): Secondary exception DART instance %u %sSID %d" @%s')
```diff
  0xfffffe0009757498: ldr x8, [x19, #0xc30]
- 0xfffffe000975749c: mov w9, #0xade
+ 0xfffffe000981ad0c: mov w9, #0xaf3
  0xfffffe0009757778: add sp, sp, #0x150
- 0xfffffe000975777c: retabsppc 0xfffffe0009757340
+ 0xfffffe000981afec: retabsppc 0xfffffe000981abb0
  0xfffffe0009757780: ldr x8, [x19, #0xc30]
- 0xfffffe0009757784: mov w9, #0xabc
+ 0xfffffe000981aff4: mov w9, #0xad1
  0xfffffe000975778c: ldr x8, [x19, #0xc30]
- 0xfffffe0009757790: mov w9, #0xabd
+ 0xfffffe000981b000: mov w9, #0xad2
  0xfffffe0009757798: ldr x8, [x19, #0xc30]
- 0xfffffe000975779c: mov w9, #0xabe
+ 0xfffffe000981b00c: mov w9, #0xad3
  0xfffffe00097577a4: ldr x8, [x19, #0xc30]
- 0xfffffe00097577a8: mov w9, #0xabf
+ 0xfffffe000981b018: mov w9, #0xad4
  0xfffffe00097577cc: ldr x8, [x19, #0xc30]
- 0xfffffe00097577d0: mov w9, #0xae1
+ 0xfffffe000981b040: mov w9, #0xaf6
  0xfffffe00097577f0: ldr x8, [x19, #0xc30]
- 0xfffffe00097577f4: mov w9, #0xb02
+ 0xfffffe000981b064: mov w9, #0xb17
  0xfffffe0009757848: ldr x8, [x28]
- 0xfffffe000975784c: mov w9, #0xb2c
+ 0xfffffe000981b0bc: mov w9, #0xb41
```
##### `0xfffffe000975b248` → `0xfffffe000981eab8` (230 → 230 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed', '/AppleT8110DART.cpp')
```diff
  0xfffffe000975b558: add sp, sp, #0x30
- 0xfffffe000975b55c: retabsppc 0xfffffe000975b24c
+ 0xfffffe000981edcc: retabsppc 0xfffffe000981eabc
  0xfffffe000975b560: ldr x8, [x0, #0xc30]
- 0xfffffe000975b564: mov w9, #0x4f0
+ 0xfffffe000981edd4: mov w9, #0x4f3
  0xfffffe000975b584: ldr x8, [x0, #0xc30]
- 0xfffffe000975b588: mov w9, #0x4e9
+ 0xfffffe000981edf8: mov w9, #0x4ec
  0xfffffe000975b590: ldr x8, [x0, #0xc30]
- 0xfffffe000975b594: mov w9, #0x4ea
+ 0xfffffe000981ee04: mov w9, #0x4ed
  0xfffffe000975b59c: ldr x8, [x0, #0xc30]
- 0xfffffe000975b5a0: mov w9, #0x4eb
+ 0xfffffe000981ee10: mov w9, #0x4ee
  0xfffffe000975b5a8: ldr x8, [x0, #0xc30]
- 0xfffffe000975b5ac: mov w9, #0x4ec
+ 0xfffffe000981ee1c: mov w9, #0x4ef
  0xfffffe000975b5b4: ldr x8, [x0, #0xc30]
- 0xfffffe000975b5b8: mov w9, #0x4ed
+ 0xfffffe000981ee28: mov w9, #0x4f0
  0xfffffe000975b5c0: ldr x8, [x0, #0xc30]
- 0xfffffe000975b5c4: mov w9, #0x13f2
+ 0xfffffe000981ee34: mov w9, #0x13ff
  0xfffffe000975b5cc: ldr x8, [x0, #0xc30]
- 0xfffffe000975b5d0: mov w9, #0x13f5
+ 0xfffffe000981ee40: mov w9, #0x1402
```
##### `0xfffffe0009753bcc` → `0xfffffe000981743c` (189 → 189 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffe0009753dc0: add sp, sp, #0xd0
- 0xfffffe0009753dc4: retabsppc 0xfffffe0009753bd0
+ 0xfffffe0009817634: retabsppc 0xfffffe0009817440
  0xfffffe0009753dc8: ldr x8, [x19, #0xc30]
- 0xfffffe0009753dcc: mov w9, #0x40e
+ 0xfffffe000981763c: mov w9, #0x423
  0xfffffe0009753dfc: ldr x8, [x19, #0xc30]
- 0xfffffe0009753e00: mov w9, #0x439
+ 0xfffffe0009817670: mov w9, #0x44e
  0xfffffe0009753e24: ldr x8, [x19, #0xc30]
- 0xfffffe0009753e28: mov w9, #0x45d
+ 0xfffffe0009817698: mov w9, #0x472
  0xfffffe0009753e48: ldr x8, [x19, #0xc30]
- 0xfffffe0009753e4c: mov w9, #0x424
+ 0xfffffe00098176bc: mov w9, #0x439
  0xfffffe0009753e7c: ldr x8, [x19, #0xc30]
- 0xfffffe0009753e80: mov w9, #0x434
+ 0xfffffe00098176f0: mov w9, #0x449
  0xfffffe0009753e90: add x9, x9, #0x9b1
- 0xfffffe0009753e94: mov w10, #0x445
+ 0xfffffe0009817704: mov w10, #0x45a
```
##### `0xfffffe0009754a18` → `0xfffffe0009818288` (216 → 216 instrs — refs: 'AppleT8110DART.cpp', '"%s (%p): Segment table changed: md %p page %#x segmentRefs[', '/AppleT8110DART.cpp')
```diff
  0xfffffe0009754b58: add sp, sp, #0xc0
- 0xfffffe0009754b5c: retabsppc 0xfffffe0009754a1c
+ 0xfffffe00098183cc: retabsppc 0xfffffe000981828c
  0xfffffe0009754ca4: ldr x8, [x19, #0xc30]
- 0xfffffe0009754ca8: mov w9, #0x62d
+ 0xfffffe0009818518: mov w9, #0x642
  0xfffffe0009754cb0: ldr x8, [x19, #0xc30]
- 0xfffffe0009754cb4: mov w9, #0x667
+ 0xfffffe0009818524: mov w9, #0x67c
  0xfffffe0009754cbc: ldr x8, [x19, #0xc30]
- 0xfffffe0009754cc0: mov w9, #0x62f
+ 0xfffffe0009818530: mov w9, #0x644
  0xfffffe0009754ce4: ldr x9, [x12]
- 0xfffffe0009754ce8: mov w11, #0x673
+ 0xfffffe0009818558: mov w11, #0x688
  0xfffffe0009754d18: ldr x8, [x19, #0xc30]
- 0xfffffe0009754d1c: mov w9, #0x655
+ 0xfffffe000981858c: mov w9, #0x66a
  0xfffffe0009754d48: ldr x10, [x11]
- 0xfffffe0009754d4c: mov w12, #0x65b
+ 0xfffffe00098185bc: mov w12, #0x670
```
##### `0xfffffe0009752c9c` → `0xfffffe000981650c` (109 → 109 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffe0009752dd8: add sp, sp, #0x60
- 0xfffffe0009752ddc: retabsppc 0xfffffe0009752ca0
+ 0xfffffe000981664c: retabsppc 0xfffffe0009816510
  0xfffffe0009752de0: ldr x8, [x19, #0xc30]
- 0xfffffe0009752de4: mov w9, #0x270
+ 0xfffffe0009816654: mov w9, #0x285
  0xfffffe0009752dec: ldr x8, [x19, #0xc30]
- 0xfffffe0009752df0: mov w9, #0x279
+ 0xfffffe0009816660: mov w9, #0x28e
  0xfffffe0009752df8: ldr x8, [x19, #0xc30]
- 0xfffffe0009752dfc: mov w9, #0x27a
+ 0xfffffe000981666c: mov w9, #0x28f
  0xfffffe0009752e04: ldr x8, [x19, #0xc30]
- 0xfffffe0009752e08: mov w9, #0x27b
+ 0xfffffe0009816678: mov w9, #0x290
  0xfffffe0009752e28: ldr x8, [x19, #0xc30]
- 0xfffffe0009752e2c: mov w9, #0x26c
+ 0xfffffe000981669c: mov w9, #0x281
```
##### `0xfffffe0009753664` → `0xfffffe0009816ed4` (144 → 144 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0009753820: add sp, sp, #0x90
- 0xfffffe0009753824: retabsppc 0xfffffe0009753668
+ 0xfffffe0009817094: retabsppc 0xfffffe0009816ed8
  0xfffffe0009753828: ldr x8, [x19, #0xc30]
- 0xfffffe000975382c: mov w9, #0x391
+ 0xfffffe000981709c: mov w9, #0x3a6
  0xfffffe0009753844: ldr x8, [x19, #0xc30]
- 0xfffffe0009753848: mov w9, #0x3b6
+ 0xfffffe00098170b8: mov w9, #0x3cb
  0xfffffe0009753868: ldr x8, [x19, #0xc30]
- 0xfffffe000975386c: mov w9, #0x3bb
+ 0xfffffe00098170dc: mov w9, #0x3d0
  0xfffffe000975388c: ldr x8, [x19, #0xc30]
- 0xfffffe0009753890: mov w9, #0x3ab
+ 0xfffffe0009817100: mov w9, #0x3c0
  0xfffffe0009753898: ldr x8, [x19, #0xc30]
- 0xfffffe000975389c: mov w9, #0x3af
+ 0xfffffe000981710c: mov w9, #0x3c4
```
##### `0xfffffe0009754824` → `0xfffffe0009818094` (125 → 125 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: VERIFY failed', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe00097549a4: add sp, sp, #0x60
- 0xfffffe00097549a8: retabsppc 0xfffffe0009754828
+ 0xfffffe0009818218: retabsppc 0xfffffe0009818098
  0xfffffe00097549ac: ldr x8, [x19, #0xc30]
- 0xfffffe00097549b0: mov w9, #0xce6
+ 0xfffffe0009818220: mov w9, #0xcf7
  0xfffffe00097549d0: ldr x8, [x19, #0xc30]
- 0xfffffe00097549d4: mov w9, #0xcc7
+ 0xfffffe0009818244: mov w9, #0xcdc
  0xfffffe00097549dc: ldr x8, [x19, #0xc30]
- 0xfffffe00097549e0: mov w9, #0xcc8
+ 0xfffffe0009818250: mov w9, #0xcdd
  0xfffffe00097549e8: ldr x8, [x19, #0xc30]
- 0xfffffe00097549ec: mov w9, #0xcc9
+ 0xfffffe000981825c: mov w9, #0xcde
  0xfffffe00097549f4: ldr x8, [x19, #0xc30]
- 0xfffffe00097549f8: mov w9, #0xcd6
+ 0xfffffe0009818268: mov w9, #0xce9
```
##### `0xfffffe000975588c` → `0xfffffe00098190fc` (416 → 416 instrs — refs: 'SMMU', 'DART', ' after shutdown')
```diff
  0xfffffe0009755bac: add sp, sp, #0xc0
- 0xfffffe0009755bb0: retabsppc 0xfffffe0009755890
+ 0xfffffe0009819420: retabsppc 0xfffffe0009819100
  0xfffffe0009755be4: ldrsw x16, [x17, x16, lsl #2]
- 0xfffffe0009755be8: adr x17, 0xfffffe0009755be8
+ 0xfffffe0009819458: adr x17, 0xfffffe0009819458
  0xfffffe0009755d84: ldr w9, [x21, #0x10]
- 0xfffffe0009755d88: mov w10, #0x7b0
+ 0xfffffe00098195f8: mov w10, #0x7c5
  0xfffffe0009755dfc: ldr w9, [x21, #0x10]
- 0xfffffe0009755e00: mov w10, #0x7c1
+ 0xfffffe0009819670: mov w10, #0x7d6
  0xfffffe0009755e3c: ldr x8, [x19, #0xc30]
- 0xfffffe0009755e40: mov w9, #0x7f5
+ 0xfffffe00098196b0: mov w9, #0x80a
  0xfffffe0009755e8c: ldr w9, [x21, #0x10]
- 0xfffffe0009755e90: mov w10, #0x831
+ 0xfffffe0009819700: mov w10, #0x846
```
##### `0xfffffe000975c31c` → `0xfffffe000981fbc4` (110 → 110 instrs — refs: 'AppleT8110DART.cpp', '"%s (%p): Instance %d SID %d TTBR (0x%08x) is not valid" @%s', '"%s (%p): Instance %d SID %d TTBR (0x%08x) PA 0x%016llx != e')
```diff
  0xfffffe000975c410: add sp, sp, #0x90
- 0xfffffe000975c414: retabsppc 0xfffffe000975c320
+ 0xfffffe000981fcbc: retabsppc 0xfffffe000981fbc8
  0xfffffe000975c418: ldr x8, [x19, #0xc30]
- 0xfffffe000975c41c: mov w9, #0xdbe
+ 0xfffffe000981fcc4: mov w9, #0xdcb
  0xfffffe000975c44c: ldr x10, [x10, #0x18]
- 0xfffffe000975c450: mov w11, #0xdc5
+ 0xfffffe000981fcf8: mov w11, #0xdd2
  0xfffffe000975c47c: ldr x8, [x19, #0xc30]
- 0xfffffe000975c480: mov w9, #0xdb5
+ 0xfffffe000981fd28: mov w9, #0xdc2
  0xfffffe000975c4a4: ldr x8, [x19, #0xc30]
- 0xfffffe000975c4a8: mov w9, #0xda3
+ 0xfffffe000981fd50: mov w9, #0xdb0
  0xfffffe000975c4b0: ldr x8, [x19, #0xc30]
- 0xfffffe000975c4b4: mov w9, #0xda4
+ 0xfffffe000981fd5c: mov w9, #0xdb1
```
##### `0xfffffe000975276c` → `0xfffffe0009815fdc` (74 → 74 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009752844: add sp, sp, #0x60
- 0xfffffe0009752848: retabsppc 0xfffffe0009752770
+ 0xfffffe00098160b8: retabsppc 0xfffffe0009815fe0
  0xfffffe000975284c: ldr x8, [x19, #0xc30]
- 0xfffffe0009752850: mov w9, #0x23f
+ 0xfffffe00098160c0: mov w9, #0x254
  0xfffffe0009752858: ldr x8, [x19, #0xc30]
- 0xfffffe000975285c: mov w9, #0x241
+ 0xfffffe00098160cc: mov w9, #0x256
  0xfffffe0009752864: ldr x8, [x19, #0xc30]
- 0xfffffe0009752868: mov w9, #0x240
+ 0xfffffe00098160d8: mov w9, #0x255
  0xfffffe0009752870: ldr x8, [x19, #0xc30]
- 0xfffffe0009752874: mov w9, #0x242
+ 0xfffffe00098160e4: mov w9, #0x257
```
##### `0xfffffe0009752e50` → `0xfffffe00098166c0` (140 → 140 instrs — refs: 'AppleT8110DART.cpp', '"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d', '/AppleT8110DART.cpp')
```diff
  0xfffffe0009752f18: ldr x8, [x19, #0xc30]
- 0xfffffe0009752f1c: mov w9, #0x29b
+ 0xfffffe000981678c: mov w9, #0x2b0
  0xfffffe0009753020: add sp, sp, #0x60
- 0xfffffe0009753024: retabsppc 0xfffffe0009752e54
+ 0xfffffe0009816894: retabsppc 0xfffffe00098166c4
  0xfffffe0009753028: ldr x8, [x19, #0xc30]
- 0xfffffe000975302c: mov w9, #0x289
+ 0xfffffe000981689c: mov w9, #0x29e
  0xfffffe000975304c: ldr x8, [x19, #0xc30]
- 0xfffffe0009753050: mov w9, #0x28f
+ 0xfffffe00098168c0: mov w9, #0x2a4
  0xfffffe0009753074: ldr x8, [x19, #0xc30]
- 0xfffffe0009753078: mov w9, #0x2a8
+ 0xfffffe00098168e8: mov w9, #0x2bd
```
##### `0xfffffe0009753ec0` → `0xfffffe0009817730` (110 → 110 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0009754000: add sp, sp, #0x60
- 0xfffffe0009754004: retabsppc 0xfffffe0009753ec4
+ 0xfffffe0009817874: retabsppc 0xfffffe0009817734
  0xfffffe0009754008: ldr x8, [x19, #0xc30]
- 0xfffffe000975400c: mov w9, #0x469
+ 0xfffffe000981787c: mov w9, #0x47e
  0xfffffe000975403c: ldr x8, [x19, #0xc30]
- 0xfffffe0009754040: mov w9, #0x489
+ 0xfffffe00098178b0: mov w9, #0x49e
  0xfffffe0009754060: ldr x8, [x19, #0xc30]
- 0xfffffe0009754064: mov w9, #0x47b
+ 0xfffffe00098178d4: mov w9, #0x490
  0xfffffe000975406c: ldr x8, [x19, #0xc30]
- 0xfffffe0009754070: mov w9, #0x47f
+ 0xfffffe00098178e0: mov w9, #0x494
```
##### `0xfffffe000975534c` → `0xfffffe0009818bbc` (336 → 336 instrs — refs: 'write', 'read', ' after shutdown')
```diff
  0xfffffe00097556e4: ldp x28, x27, [sp], #0x60
- 0xfffffe00097556e8: retabsppc 0xfffffe0009755350
+ 0xfffffe0009818f58: retabsppc 0xfffffe0009818bc0
  0xfffffe00097557e4: ldr x8, [x19, #0xc30]
- 0xfffffe00097557e8: mov w9, #0x860
+ 0xfffffe0009819058: mov w9, #0x875
  0xfffffe00097557f4: ldr x8, [x19, #0xc30]
- 0xfffffe00097557f8: mov w9, #0x8df
+ 0xfffffe0009819068: mov w9, #0x8f4
  0xfffffe0009755814: bl 0xfffffe000975d6f8
- 0xfffffe0009755818: mov w8, #0x8d9
+ 0xfffffe0009819088: mov w8, #0x8ee
  0xfffffe000975584c: ldp w15, w16, [sp, #0xb8]
- 0xfffffe0009755850: mov w17, #0x8d4
+ 0xfffffe00098190c0: mov w17, #0x8e9
```
##### `0xfffffe00097563f0` → `0xfffffe0009819c60` (498 → 498 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffe0009756b04: add sp, sp, #0x160
- 0xfffffe0009756b08: retabsppc 0xfffffe00097563f4
+ 0xfffffe000981a378: retabsppc 0xfffffe0009819c64
  0xfffffe0009756b0c: ldr x8, [x19, #0xc30]
- 0xfffffe0009756b10: mov w9, #0x97b
+ 0xfffffe000981a380: mov w9, #0x990
  0xfffffe0009756b18: ldr x8, [x19, #0xc30]
- 0xfffffe0009756b1c: mov w9, #0xa25
+ 0xfffffe000981a38c: mov w9, #0xa3a
  0xfffffe0009756b24: ldr x8, [x19, #0xc30]
- 0xfffffe0009756b28: mov w9, #0x9d8
+ 0xfffffe000981a398: mov w9, #0x9ed
  0xfffffe0009756b74: ldr w9, [x21, #0x10]
- 0xfffffe0009756b78: mov w10, #0x9fa
+ 0xfffffe000981a3e8: mov w10, #0xa0f
```
##### `0xfffffe0009750c34` → `0xfffffe00098144a4` (152 → 152 instrs — refs: 'dart-tunables-instance-%d', '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009750e4c: add sp, sp, #0x90
- 0xfffffe0009750e50: retabsppc 0xfffffe0009750c38
+ 0xfffffe00098146c0: retabsppc 0xfffffe00098144a8
  0xfffffe0009750e54: ldr x8, [x19, #0xc30]
- 0xfffffe0009750e58: mov w9, #0x1055
+ 0xfffffe00098146c8: mov w9, #0x1062
  0xfffffe0009750e60: ldr x8, [x19, #0xc30]
- 0xfffffe0009750e64: mov w9, #0x105b
+ 0xfffffe00098146d4: mov w9, #0x1068
  0xfffffe0009750e70: ldr x8, [x19, #0xc30]
- 0xfffffe0009750e74: mov w9, #0x1069
+ 0xfffffe00098146e4: mov w9, #0x1076
```
##### `0xfffffe0009750f08` → `0xfffffe0009814778` (95 → 95 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009751040: add sp, sp, #0x60
- 0xfffffe0009751044: retabsppc 0xfffffe0009750f0c
+ 0xfffffe00098148b4: retabsppc 0xfffffe000981477c
  0xfffffe0009751048: ldr x8, [x20, #0xc30]
- 0xfffffe000975104c: mov w9, #0x142e
+ 0xfffffe00098148bc: mov w9, #0x143b
  0xfffffe000975106c: ldr x8, [x20, #0xc30]
- 0xfffffe0009751070: mov w9, #0x142a
+ 0xfffffe00098148e0: mov w9, #0x1437
  0xfffffe0009751078: ldr x8, [x20, #0xc30]
- 0xfffffe000975107c: mov w9, #0x1435
+ 0xfffffe00098148ec: mov w9, #0x1442
```
##### `0xfffffe0009751be0` → `0xfffffe0009815450` (72 → 72 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009751cbc: add sp, sp, #0x50
- 0xfffffe0009751cc0: retabsppc 0xfffffe0009751be4
+ 0xfffffe0009815530: retabsppc 0xfffffe0009815454
  0xfffffe0009751cc4: ldr x8, [x19, #0xc30]
- 0xfffffe0009751cc8: mov w9, #0x1501
+ 0xfffffe0009815538: mov w9, #0x1549
  0xfffffe0009751cd0: ldr x8, [x19, #0xc30]
- 0xfffffe0009751cd4: mov w9, #0x1506
+ 0xfffffe0009815544: mov w9, #0x154e
  0xfffffe0009751cdc: ldr x8, [x19, #0xc30]
- 0xfffffe0009751ce0: mov w9, #0x150c
+ 0xfffffe0009815550: mov w9, #0x1554
```
##### `0xfffffe0009752894` → `0xfffffe0009816104` (168 → 168 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009752af0: add sp, sp, #0x60
- 0xfffffe0009752af4: retabsppc 0xfffffe0009752898
+ 0xfffffe0009816364: retabsppc 0xfffffe0009816108
  0xfffffe0009752af8: ldr x8, [x20, #0xc30]
- 0xfffffe0009752afc: mov w9, #0x2d0
+ 0xfffffe000981636c: mov w9, #0x2e5
  0xfffffe0009752b04: ldr x8, [x20, #0xc30]
- 0xfffffe0009752b08: mov w9, #0x2e6
+ 0xfffffe0009816378: mov w9, #0x2fb
  0xfffffe0009752b10: ldr x8, [x20, #0xc30]
- 0xfffffe0009752b14: mov w9, #0x2d7
+ 0xfffffe0009816384: mov w9, #0x2ec
```
##### `0xfffffe0009754ec4` → `0xfffffe0009818734` (290 → 290 instrs — refs: 'SMMU', 'DART', ' after shutdown')
```diff
  0xfffffe00097550ac: add sp, sp, #0xd0
- 0xfffffe00097550b0: retabsppc 0xfffffe0009754ec8
+ 0xfffffe0009818920: retabsppc 0xfffffe0009818738
  0xfffffe0009755288: ldr w9, [x22, #0x10]
- 0xfffffe000975528c: mov w10, #0x6f6
+ 0xfffffe0009818afc: mov w10, #0x70b
  0xfffffe00097552c4: ldr x8, [x19, #0xc30]
- 0xfffffe00097552c8: mov w9, #0x71e
+ 0xfffffe0009818b38: mov w9, #0x733
  0xfffffe0009755310: ldr w9, [x22, #0x10]
- 0xfffffe0009755314: mov w10, #0x750
+ 0xfffffe0009818b84: mov w10, #0x765
```
##### `0xfffffe00097587a0` → `0xfffffe000981c010` (2709 → 2709 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000975a2d4: add sp, sp, #0x90
- 0xfffffe000975a2d8: retabsppc 0xfffffe00097587a4
+ 0xfffffe000981db48: retabsppc 0xfffffe000981c014
  0xfffffe000975b1b8: ldr x8, [x19, #0xc30]
- 0xfffffe000975b1bc: mov w9, #0x390
+ 0xfffffe000981ea2c: mov w9, #0x393
  0xfffffe000975b1c4: ldr x8, [x19, #0xc30]
- 0xfffffe000975b1c8: mov w9, #0x3a2
+ 0xfffffe000981ea38: mov w9, #0x3a5
  0xfffffe000975b1d0: ldr x8, [x19, #0xc30]
- 0xfffffe000975b1d4: mov w9, #0x39c
+ 0xfffffe000981ea44: mov w9, #0x39f
```
##### `0xfffffe000975b5e0` → `0xfffffe000981ee50` (101 → 101 instrs — refs: 'AppleT8110DART.cpp', '"%s[%d]: full bypass mode not supported and bypass-%d proper', '"%s[%d]: page size is incorrectly configured: config %#x act')
```diff
  0xfffffe000975b6e4: add sp, sp, #0x60
- 0xfffffe000975b6e8: retabsppc 0xfffffe000975b5e4
+ 0xfffffe000981ef58: retabsppc 0xfffffe000981ee54
  0xfffffe000975b6ec: ldr x8, [x20, #0xc30]
- 0xfffffe000975b6f0: mov w9, #0x1091
+ 0xfffffe000981ef60: mov w9, #0x109e
  0xfffffe000975b720: ldr w10, [x20, #0x9a4]
- 0xfffffe000975b724: mov w11, #0x107e
+ 0xfffffe000981ef94: mov w11, #0x108b
  0xfffffe000975b750: add x9, x9, #0x9b1
- 0xfffffe000975b754: mov w10, #0x1086
+ 0xfffffe000981efc4: mov w10, #0x1093
```
##### `0xfffffe000975b774` → `0xfffffe000981efe4` (112 → 112 instrs — refs: '_dartInitializeStateCapture', 'AppleT8110DART', '(%s) %s::%s: DART state capture %p\n')
```diff
  0xfffffe000975b8f0: add sp, sp, #0x50
- 0xfffffe000975b8f4: retabsppc 0xfffffe000975b778
+ 0xfffffe000981f164: retabsppc 0xfffffe000981efe8
  0xfffffe000975b8f8: ldr x8, [x19, #0xc30]
- 0xfffffe000975b8fc: mov w9, #0x119e
+ 0xfffffe000981f16c: mov w9, #0x11ab
  0xfffffe000975b904: ldr x8, [x19, #0xc30]
- 0xfffffe000975b908: mov w9, #0x11a6
+ 0xfffffe000981f178: mov w9, #0x11b3
  0xfffffe000975b910: ldr x8, [x19, #0xc30]
- 0xfffffe000975b914: mov w9, #0x11ab
+ 0xfffffe000981f184: mov w9, #0x11b8
```
##### `0xfffffe00097519e0` → `0xfffffe0009815250` (128 → 128 instrs — refs: 'clock-protection-slice-index', 'dart-ungang-shared-ps', '/AppleT8110DART.cpp')
```diff
  0xfffffe0009751ba0: add sp, sp, #0x50
- 0xfffffe0009751ba4: retabsppc 0xfffffe00097519e4
+ 0xfffffe0009815414: retabsppc 0xfffffe0009815254
  0xfffffe0009751ba8: ldr x8, [x19, #0xc30]
- 0xfffffe0009751bac: mov w9, #0x14e7
+ 0xfffffe000981541c: mov w9, #0x14f4
  0xfffffe0009751bd4: ldr x8, [x19, #0xc30]
- 0xfffffe0009751bd8: mov w9, #0x14dd
+ 0xfffffe0009815448: mov w9, #0x14ea
```
##### `0xfffffe00097523d4` → `0xfffffe0009815c44` (85 → 85 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe00097524f0: add sp, sp, #0x50
- 0xfffffe00097524f4: retabsppc 0xfffffe00097523d8
+ 0xfffffe0009815d64: retabsppc 0xfffffe0009815c48
  0xfffffe00097524f8: ldr x8, [x21, #0xc30]
- 0xfffffe00097524fc: mov w9, #0x1d1
+ 0xfffffe0009815d6c: mov w9, #0x1e6
  0xfffffe000975251c: ldr x8, [x21, #0xc30]
- 0xfffffe0009752520: mov w9, #0x1e4
+ 0xfffffe0009815d90: mov w9, #0x1f9
```
##### `0xfffffe0009752b34` → `0xfffffe00098163a4` (90 → 90 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009752c64: add sp, sp, #0x50
- 0xfffffe0009752c68: retabsppc 0xfffffe0009752b38
+ 0xfffffe00098164d8: retabsppc 0xfffffe00098163a8
  0xfffffe0009752c6c: ldr x8, [x19, #0xc30]
- 0xfffffe0009752c70: mov w9, #0x325
+ 0xfffffe00098164e0: mov w9, #0x33a
  0xfffffe0009752c78: ldr x8, [x19, #0xc30]
- 0xfffffe0009752c7c: mov w9, #0x359
+ 0xfffffe00098164ec: mov w9, #0x36e
```
##### `0xfffffe0009753080` → `0xfffffe00098168f0` (43 → 43 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffe00097530dc: add sp, sp, #0x30
- 0xfffffe00097530e0: retabsppc 0xfffffe0009753084
+ 0xfffffe0009816950: retabsppc 0xfffffe00098168f4
  0xfffffe00097530e4: ldr x8, [x0, #0xc30]
- 0xfffffe00097530e8: mov w9, #0x10a8
+ 0xfffffe0009816958: mov w9, #0x10b5
  0xfffffe0009753108: ldr x9, [x0, #0xc30]
- 0xfffffe000975310c: mov w10, #0x10c9
+ 0xfffffe000981697c: mov w10, #0x10d6
```
##### `0xfffffe0009753248` → `0xfffffe0009816ab8` (154 → 154 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009753478: add sp, sp, #0x50
- 0xfffffe000975347c: retabsppc 0xfffffe000975324c
+ 0xfffffe0009816cec: retabsppc 0xfffffe0009816abc
  0xfffffe0009753480: ldr x8, [x19, #0xc30]
- 0xfffffe0009753484: mov w9, #0xcaf
+ 0xfffffe0009816cf4: mov w9, #0xcc4
  0xfffffe00097534a4: ldr x8, [x19, #0xc30]
- 0xfffffe00097534a8: mov w9, #0xc98
+ 0xfffffe0009816d18: mov w9, #0xcad
```
##### `0xfffffe00097542c4` → `0xfffffe0009817b34` (261 → 261 instrs — refs: '_interruptAction', 'AppleT8110DART', '(%s) %s::%s: DART interrupt while dirty shutdown is in progr')
```diff
  0xfffffe0009754694: add sp, sp, #0xa0
- 0xfffffe0009754698: retabsppc 0xfffffe00097542c8
+ 0xfffffe0009817f08: retabsppc 0xfffffe0009817b38
  0xfffffe000975469c: ldr x8, [x19, #0xc30]
- 0xfffffe00097546a0: mov w9, #0xc00
+ 0xfffffe0009817f10: mov w9, #0xc15
  0xfffffe00097546cc: ldr x8, [x19, #0xc30]
- 0xfffffe00097546d0: mov w9, #0xc29
+ 0xfffffe0009817f40: mov w9, #0xc3e
```
##### `0xfffffe0009755f0c` → `0xfffffe000981977c` (250 → 250 instrs — refs: 'read', 'write', ' after shutdown')
```diff
  0xfffffe00097562a0: ldp x28, x27, [sp], #0x60
- 0xfffffe00097562a4: retabsppc 0xfffffe0009755f10
+ 0xfffffe0009819b14: retabsppc 0xfffffe0009819780
  0xfffffe00097562a8: ldr x8, [x19, #0xc30]
- 0xfffffe00097562ac: mov w9, #0x8f8
+ 0xfffffe0009819b1c: mov w9, #0x90d
  0xfffffe00097562cc: bl 0xfffffe000975d6a8
- 0xfffffe00097562d0: mov w8, #0x952
+ 0xfffffe0009819b40: mov w8, #0x967
```
##### `0xfffffe000975718c` → `0xfffffe000981a9fc` (54 → 54 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000975722c: add sp, sp, #0x50
- 0xfffffe0009757230: retabsppc 0xfffffe0009757190
+ 0xfffffe000981aaa0: retabsppc 0xfffffe000981aa00
  0xfffffe0009757234: ldr x8, [x22, #0xc30]
- 0xfffffe0009757238: mov w9, #0x359
+ 0xfffffe000981aaa8: mov w9, #0x35c
  0xfffffe0009757240: ldr x8, [x22, #0xc30]
- 0xfffffe0009757244: mov w9, #0x35a
+ 0xfffffe000981aab4: mov w9, #0x35d
```
##### `0xfffffe0009757264` → `0xfffffe000981aad4` (54 → 54 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009757304: add sp, sp, #0x50
- 0xfffffe0009757308: retabsppc 0xfffffe0009757268
+ 0xfffffe000981ab78: retabsppc 0xfffffe000981aad8
  0xfffffe000975730c: ldr x8, [x22, #0xc30]
- 0xfffffe0009757310: mov w9, #0x360
+ 0xfffffe000981ab80: mov w9, #0x363
  0xfffffe0009757318: ldr x8, [x22, #0xc30]
- 0xfffffe000975731c: mov w9, #0x361
+ 0xfffffe000981ab8c: mov w9, #0x364
```
##### `0xfffffe00097580e8` → `0xfffffe000981b958` (159 → 159 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000975832c: add sp, sp, #0x90
- 0xfffffe0009758330: retabsppc 0xfffffe00097580ec
+ 0xfffffe000981bba0: retabsppc 0xfffffe000981b95c
  0xfffffe0009758334: ldr x8, [x19, #0xc30]
- 0xfffffe0009758338: mov w9, #0x123e
+ 0xfffffe000981bba8: mov w9, #0x124b
  0xfffffe0009758340: ldr x8, [x19, #0xc30]
- 0xfffffe0009758344: mov w9, #0x125b
+ 0xfffffe000981bbb4: mov w9, #0x1268
```
##### `0xfffffe0009758364` → `0xfffffe000981bbd4` (105 → 105 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed', '/AppleT8110DART.cpp')
```diff
  0xfffffe00097584c8: add sp, sp, #0x80
- 0xfffffe00097584cc: retabsppc 0xfffffe0009758368
+ 0xfffffe000981bd3c: retabsppc 0xfffffe000981bbd8
  0xfffffe00097584d0: ldr x8, [x19, #0xc30]
- 0xfffffe00097584d4: mov w9, #0x4c8
+ 0xfffffe000981bd44: mov w9, #0x4cb
  0xfffffe00097584f4: ldr x8, [x19, #0xc30]
- 0xfffffe00097584f8: mov w9, #0x148c
+ 0xfffffe000981bd68: mov w9, #0x1499
```
</details>

#### Added Functions (2)

| New VA | Instrs | Referenced Strings |
| :--- | ---: | :--- |
| `0xfffffe000981f45c` | `7` | — |
| `0xfffffe000981f478` | `7` | — |

## `com.apple.driver.AudioSharedDARTMapperProxy` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe0007d99ea0` → `0xfffffe0007dd0c00`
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
| `0xfffffe000a94f5f0` | `0xfffffe000aa7efb0` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a94f644` | `0xfffffe000aa7f004` | `15 → 15` | `1` | — |
| `0xfffffe000a94f680` | `0xfffffe000aa7f040` | `15 → 15` | `1` | — |
| `0xfffffe000a94f6bc` | `0xfffffe000aa7f07c` | `38 → 38` | `1` | — |
| `0xfffffe000a94f754` | `0xfffffe000aa7f114` | `38 → 38` | `1` | — |
| `0xfffffe000a94f7ec` | `0xfffffe000aa7f1ac` | `15 → 15` | `1` | — |
| `0xfffffe000a94f850` | `0xfffffe000aa7f210` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a94f89c` | `0xfffffe000aa7f25c` | `28 → 28` | `1` | — |
| `0xfffffe000a94f920` | `0xfffffe000aa7f2e0` | `24 → 24` | `1` | — |
| `0xfffffe000a94f980` | `0xfffffe000aa7f340` | `24 → 24` | `1` | — |
| `0xfffffe000a94f9e0` | `0xfffffe000aa7f3a0` | `156 → 156` | `1` | — |
| `0xfffffe000a94fc50` | `0xfffffe000aa7f610` | `56 → 56` | `1` | — |
| `0xfffffe000a94fd30` | `0xfffffe000aa7f6f0` | `106 → 106` | `1` | — |
| `0xfffffe000a94fed8` | `0xfffffe000aa7f898` | `21 → 21` | `1` | — |
| `0xfffffe000a94ff50` | `0xfffffe000aa7f910` | `21 → 21` | `1` | — |
| `0xfffffe000a94ffa4` | `0xfffffe000aa7f964` | `18 → 18` | `1` | — |
| `0xfffffe000a94ffec` | `0xfffffe000aa7f9ac` | `15 → 15` | `1` | — |
| `0xfffffe000a950030` | `0xfffffe000aa7f9f0` | `21 → 21` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a950094` | `0xfffffe000aa7fa54` | `7 → 7` | `1` | `/Library/Caches/com.apple.xbs/3EC75FF0-2A04-4C80-98B5-2476C83B4F…`, `/Library/Caches/com.apple.xbs/9B12FB0C-081A-4BF2-90B3-B59FCF7E10…` |
| `0xfffffe000a9500e0` | `0xfffffe000aa7faa0` | `51 → 51` | `1` | — |
| `0xfffffe000a9501ac` | `0xfffffe000aa7fb6c` | `65 → 65` | `1` | — |
| `0xfffffe000a95069c` | `0xfffffe000aa8005c` | `230 → 230` | `1` | — |
| `0xfffffe000a950da8` | `0xfffffe000aa80768` | `210 → 210` | `1` | — |
| `0xfffffe000a9510f0` | `0xfffffe000aa80ab0` | `210 → 210` | `1` | — |
| `0xfffffe000a951438` | `0xfffffe000aa80df8` | `22 → 22` | `1` | — |
| `0xfffffe000a951490` | `0xfffffe000aa80e50` | `29 → 29` | `1` | — |
| `0xfffffe000a951520` | `0xfffffe000aa80ee0` | `11 → 11` | `1` | — |
| `0xfffffe000a95154c` | `0xfffffe000aa80f0c` | `47 → 47` | `1` | — |
| `0xfffffe000a951608` | `0xfffffe000aa80fc8` | `407 → 407` | `1` | — |
| `0xfffffe000a951c64` | `0xfffffe000aa81624` | `174 → 174` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a951f1c` | `0xfffffe000aa818dc` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9521ac` | `0xfffffe000aa81b6c` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a952448` | `0xfffffe000aa81e08` | `139 → 139` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a952674` | `0xfffffe000aa82034` | `152 → 152` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a9529e0` | `0xfffffe000aa823a0` | `151 → 151` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a952c3c` | `0xfffffe000aa825fc` | `170 → 170` | `1` | — |
| `0xfffffe000a952ef0` | `0xfffffe000aa828b0` | `95 → 95` | `1` | — |
| `0xfffffe000a95306c` | `0xfffffe000aa82a2c` | `115 → 115` | `1` | — |
| `0xfffffe000a953244` | `0xfffffe000aa82c04` | `93 → 93` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9533b8` | `0xfffffe000aa82d78` | `102 → 102` | `1` | — |
| `0xfffffe000a953550` | `0xfffffe000aa82f10` | `57 → 57` | `1` | — |
| `0xfffffe000a953634` | `0xfffffe000aa82ff4` | `285 → 285` | `1` | — |
| `0xfffffe000a953aa8` | `0xfffffe000aa83468` | `145 → 145` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a953cec` | `0xfffffe000aa836ac` | `90 → 90` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a953e60` | `0xfffffe000aa83820` | `142 → 142` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a954098` | `0xfffffe000aa83a58` | `89 → 89` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a954208` | `0xfffffe000aa83bc8` | `64 → 64` | `1` | — |
| `0xfffffe000a954308` | `0xfffffe000aa83cc8` | `89 → 89` | `1` | — |
| `0xfffffe000a95446c` | `0xfffffe000aa83e2c` | `102 → 102` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a954604` | `0xfffffe000aa83fc4` | `101 → 101` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a954798` | `0xfffffe000aa84158` | `81 → 81` | `1` | — |
| `0xfffffe000a9549c8` | `0xfffffe000aa84388` | `26 → 26` | `1` | `started` |
| `0xfffffe000a954a30` | `0xfffffe000aa843f0` | `24 → 24` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a954a90` | `0xfffffe000aa84450` | `25 → 25` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a954af4` | `0xfffffe000aa844b4` | `26 → 26` | `1` | `!((mExclaveCommsEndpoint) == nullptr)` |
| `0xfffffe000a954b5c` | `0xfffffe000aa8451c` | `26 → 26` | `1` | `!((mWorkLoop) == nullptr)` |
| `0xfffffe000a954bc4` | `0xfffffe000aa84584` | `26 → 26` | `1` | `!((provider) == nullptr)` |
| `0xfffffe000a954c2c` | `0xfffffe000aa845ec` | `26 → 26` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a954c94` | `0xfffffe000aa84654` | `26 → 26` | `1` | `ret = ret == 0 ` |

<details>
<summary><i>View normalized instruction diffs (top 40 of 59)</i></summary>

##### `0xfffffe000a94f5f0` → `0xfffffe000aa7efb0` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a94f634: ldp x29, x30, [sp], #0x10
- 0xfffffe000a94f638: retabsppc 0xfffffe000a94f5f4
+ 0xfffffe000aa7eff8: retabsppc 0xfffffe000aa7efb4
```
##### `0xfffffe000a94f644` → `0xfffffe000aa7f004` (15 → 15 instrs)
```diff
  0xfffffe000a94f678: ldp x29, x30, [sp], #0x10
- 0xfffffe000a94f67c: retabsppc 0xfffffe000a94f648
+ 0xfffffe000aa7f03c: retabsppc 0xfffffe000aa7f008
```
##### `0xfffffe000a94f680` → `0xfffffe000aa7f040` (15 → 15 instrs)
```diff
  0xfffffe000a94f6b4: ldp x29, x30, [sp], #0x10
- 0xfffffe000a94f6b8: retabsppc 0xfffffe000a94f684
+ 0xfffffe000aa7f078: retabsppc 0xfffffe000aa7f044
```
##### `0xfffffe000a94f6bc` → `0xfffffe000aa7f07c` (38 → 38 instrs)
```diff
  0xfffffe000a94f748: ldp x20, x19, [sp], #0x20
- 0xfffffe000a94f74c: autibsppc 0xfffffe000a94f6c0
+ 0xfffffe000aa7f10c: autibsppc 0xfffffe000aa7f080
```
##### `0xfffffe000a94f754` → `0xfffffe000aa7f114` (38 → 38 instrs)
```diff
  0xfffffe000a94f7e0: ldp x20, x19, [sp], #0x20
- 0xfffffe000a94f7e4: autibsppc 0xfffffe000a94f758
+ 0xfffffe000aa7f1a4: autibsppc 0xfffffe000aa7f118
```
##### `0xfffffe000a94f7ec` → `0xfffffe000aa7f1ac` (15 → 15 instrs)
```diff
  0xfffffe000a94f81c: ldp x20, x19, [sp], #0x20
- 0xfffffe000a94f820: autibsppc 0xfffffe000a94f7f0
+ 0xfffffe000aa7f1e0: autibsppc 0xfffffe000aa7f1b0
```
##### `0xfffffe000a94f850` → `0xfffffe000aa7f210` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a94f894: ldp x29, x30, [sp], #0x10
- 0xfffffe000a94f898: retabsppc 0xfffffe000a94f854
+ 0xfffffe000aa7f258: retabsppc 0xfffffe000aa7f214
```
##### `0xfffffe000a94f89c` → `0xfffffe000aa7f25c` (28 → 28 instrs)
```diff
  0xfffffe000a94f904: ldp x20, x19, [sp], #0x20
- 0xfffffe000a94f908: retabsppc 0xfffffe000a94f8a0
+ 0xfffffe000aa7f2c8: retabsppc 0xfffffe000aa7f260
```
##### `0xfffffe000a94f920` → `0xfffffe000aa7f2e0` (24 → 24 instrs)
```diff
  0xfffffe000a94f978: ldp x20, x19, [sp], #0x20
- 0xfffffe000a94f97c: retabsppc 0xfffffe000a94f924
+ 0xfffffe000aa7f33c: retabsppc 0xfffffe000aa7f2e4
```
##### `0xfffffe000a94f980` → `0xfffffe000aa7f340` (24 → 24 instrs)
```diff
  0xfffffe000a94f9d8: ldp x20, x19, [sp], #0x20
- 0xfffffe000a94f9dc: retabsppc 0xfffffe000a94f984
+ 0xfffffe000aa7f39c: retabsppc 0xfffffe000aa7f344
```
##### `0xfffffe000a94f9e0` → `0xfffffe000aa7f3a0` (156 → 156 instrs)
```diff
  0xfffffe000a94fc48: add sp, sp, #0x40
- 0xfffffe000a94fc4c: retabsppc 0xfffffe000a94f9e4
+ 0xfffffe000aa7f60c: retabsppc 0xfffffe000aa7f3a4
```
##### `0xfffffe000a94fc50` → `0xfffffe000aa7f610` (56 → 56 instrs)
```diff
  0xfffffe000a94fd28: add sp, sp, #0xa0
- 0xfffffe000a94fd2c: retabsppc 0xfffffe000a94fc54
+ 0xfffffe000aa7f6ec: retabsppc 0xfffffe000aa7f614
```
##### `0xfffffe000a94fd30` → `0xfffffe000aa7f6f0` (106 → 106 instrs)
```diff
  0xfffffe000a94fea8: add sp, sp, #0x70
- 0xfffffe000a94feac: retabsppc 0xfffffe000a94fd34
+ 0xfffffe000aa7f86c: retabsppc 0xfffffe000aa7f6f4
```
##### `0xfffffe000a94fed8` → `0xfffffe000aa7f898` (21 → 21 instrs)
```diff
  0xfffffe000a94ff24: add sp, sp, #0x30
- 0xfffffe000a94ff28: retabsppc 0xfffffe000a94fedc
+ 0xfffffe000aa7f8e8: retabsppc 0xfffffe000aa7f89c
```
##### `0xfffffe000a94ff50` → `0xfffffe000aa7f910` (21 → 21 instrs)
```diff
  0xfffffe000a94ff9c: add sp, sp, #0x30
- 0xfffffe000a94ffa0: retabsppc 0xfffffe000a94ff54
+ 0xfffffe000aa7f960: retabsppc 0xfffffe000aa7f914
```
##### `0xfffffe000a94ffa4` → `0xfffffe000aa7f964` (18 → 18 instrs)
```diff
  0xfffffe000a94ffe0: ldp x20, x19, [sp], #0x20
- 0xfffffe000a94ffe4: autibsppc 0xfffffe000a94ffa8
+ 0xfffffe000aa7f9a4: autibsppc 0xfffffe000aa7f968
```
##### `0xfffffe000a94ffec` → `0xfffffe000aa7f9ac` (15 → 15 instrs)
```diff
  0xfffffe000a95001c: ldp x20, x19, [sp], #0x20
- 0xfffffe000a950020: autibsppc 0xfffffe000a94fff0
+ 0xfffffe000aa7f9e0: autibsppc 0xfffffe000aa7f9b0
```
##### `0xfffffe000a950030` → `0xfffffe000aa7f9f0` (21 → 21 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a95007c: ldp x29, x30, [sp], #0x10
- 0xfffffe000a950080: retabsppc 0xfffffe000a950034
+ 0xfffffe000aa7fa40: retabsppc 0xfffffe000aa7f9f4
```
##### `0xfffffe000a950094` → `0xfffffe000aa7fa54` (7 → 7 instrs — refs: '/Library/Caches/com.apple.xbs/3EC75FF0-2A04-4C80-98B5-2476C8', '/Library/Caches/com.apple.xbs/9B12FB0C-081A-4BF2-90B3-B59FCF')
```diff
  0xfffffe000a950098: adrp x8, 0xfffffe0007d9a000
- 0xfffffe000a95009c: add x8, x8, #0x59a
+ 0xfffffe000aa7fa5c: add x8, x8, #0x2fa
```
##### `0xfffffe000a9500e0` → `0xfffffe000aa7faa0` (51 → 51 instrs)
```diff
  0xfffffe000a9501a0: add sp, sp, #0xf0
- 0xfffffe000a9501a4: retabsppc 0xfffffe000a9500e4
+ 0xfffffe000aa7fb64: retabsppc 0xfffffe000aa7faa4
```
##### `0xfffffe000a9501ac` → `0xfffffe000aa7fb6c` (65 → 65 instrs)
```diff
  0xfffffe000a9502a4: add sp, sp, #0x110
- 0xfffffe000a9502a8: retabsppc 0xfffffe000a9501b0
+ 0xfffffe000aa7fc68: retabsppc 0xfffffe000aa7fb70
```
##### `0xfffffe000a95069c` → `0xfffffe000aa8005c` (230 → 230 instrs)
```diff
  0xfffffe000a950a24: add sp, sp, #0x150
- 0xfffffe000a950a28: retabsppc 0xfffffe000a9506a0
+ 0xfffffe000aa803e8: retabsppc 0xfffffe000aa80060
```
##### `0xfffffe000a950da8` → `0xfffffe000aa80768` (210 → 210 instrs)
```diff
  0xfffffe000a9510e0: add sp, sp, #0x130
- 0xfffffe000a9510e4: retabsppc 0xfffffe000a950dac
+ 0xfffffe000aa80aa4: retabsppc 0xfffffe000aa8076c
```
##### `0xfffffe000a9510f0` → `0xfffffe000aa80ab0` (210 → 210 instrs)
```diff
  0xfffffe000a951428: add sp, sp, #0x130
- 0xfffffe000a95142c: retabsppc 0xfffffe000a9510f4
+ 0xfffffe000aa80dec: retabsppc 0xfffffe000aa80ab4
```
##### `0xfffffe000a951438` → `0xfffffe000aa80df8` (22 → 22 instrs)
```diff
  0xfffffe000a951488: ldp x20, x19, [sp], #0x20
- 0xfffffe000a95148c: retabsppc 0xfffffe000a95143c
+ 0xfffffe000aa80e4c: retabsppc 0xfffffe000aa80dfc
```
##### `0xfffffe000a951490` → `0xfffffe000aa80e50` (29 → 29 instrs)
```diff
  0xfffffe000a9514fc: ldp x22, x21, [sp], #0x30
- 0xfffffe000a951500: retabsppc 0xfffffe000a951494
+ 0xfffffe000aa80ec0: retabsppc 0xfffffe000aa80e54
```
##### `0xfffffe000a951520` → `0xfffffe000aa80ee0` (11 → 11 instrs)
```diff
  0xfffffe000a951544: add sp, sp, #0x20
- 0xfffffe000a951548: retabsppc 0xfffffe000a951524
+ 0xfffffe000aa80f08: retabsppc 0xfffffe000aa80ee4
```
##### `0xfffffe000a95154c` → `0xfffffe000aa80f0c` (47 → 47 instrs)
```diff
  0xfffffe000a951600: add sp, sp, #0x60
- 0xfffffe000a951604: retabsppc 0xfffffe000a951550
+ 0xfffffe000aa80fc4: retabsppc 0xfffffe000aa80f10
```
##### `0xfffffe000a951608` → `0xfffffe000aa80fc8` (407 → 407 instrs)
```diff
  0xfffffe000a951c30: add sp, sp, #0xf0
- 0xfffffe000a951c34: retabsppc 0xfffffe000a95160c
+ 0xfffffe000aa815f4: retabsppc 0xfffffe000aa80fcc
```
##### `0xfffffe000a951c64` → `0xfffffe000aa81624` (174 → 174 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a951ef0: add sp, sp, #0x60
- 0xfffffe000a951ef4: retabsppc 0xfffffe000a951c68
+ 0xfffffe000aa818b4: retabsppc 0xfffffe000aa81628
```
##### `0xfffffe000a951f1c` → `0xfffffe000aa818dc` (164 → 164 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a952180: add sp, sp, #0x60
- 0xfffffe000a952184: retabsppc 0xfffffe000a951f20
+ 0xfffffe000aa81b44: retabsppc 0xfffffe000aa818e0
```
##### `0xfffffe000a9521ac` → `0xfffffe000aa81b6c` (164 → 164 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a952410: add sp, sp, #0x60
- 0xfffffe000a952414: retabsppc 0xfffffe000a9521b0
+ 0xfffffe000aa81dd4: retabsppc 0xfffffe000aa81b70
```
##### `0xfffffe000a952448` → `0xfffffe000aa81e08` (139 → 139 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a952608: add sp, sp, #0x120
- 0xfffffe000a95260c: retabsppc 0xfffffe000a95244c
+ 0xfffffe000aa81fcc: retabsppc 0xfffffe000aa81e0c
```
##### `0xfffffe000a952674` → `0xfffffe000aa82034` (152 → 152 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffe000a952890: add sp, sp, #0x130
- 0xfffffe000a952894: retabsppc 0xfffffe000a952678
+ 0xfffffe000aa82254: retabsppc 0xfffffe000aa82038
```
##### `0xfffffe000a9529e0` → `0xfffffe000aa823a0` (151 → 151 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a952c00: add sp, sp, #0x120
- 0xfffffe000a952c04: retabsppc 0xfffffe000a9529e4
+ 0xfffffe000aa825c4: retabsppc 0xfffffe000aa823a4
```
##### `0xfffffe000a952c3c` → `0xfffffe000aa825fc` (170 → 170 instrs)
```diff
  0xfffffe000a952ec0: add sp, sp, #0x140
- 0xfffffe000a952ec4: retabsppc 0xfffffe000a952c40
+ 0xfffffe000aa82884: retabsppc 0xfffffe000aa82600
```
##### `0xfffffe000a952ef0` → `0xfffffe000aa828b0` (95 → 95 instrs)
```diff
  0xfffffe000a953058: add sp, sp, #0xf0
- 0xfffffe000a95305c: retabsppc 0xfffffe000a952ef4
+ 0xfffffe000aa82a1c: retabsppc 0xfffffe000aa828b4
```
##### `0xfffffe000a95306c` → `0xfffffe000aa82a2c` (115 → 115 instrs)
```diff
  0xfffffe000a95322c: add sp, sp, #0x160
- 0xfffffe000a953230: retabsppc 0xfffffe000a953070
+ 0xfffffe000aa82bf0: retabsppc 0xfffffe000aa82a30
```
##### `0xfffffe000a953244` → `0xfffffe000aa82c04` (93 → 93 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a95338c: add sp, sp, #0x120
- 0xfffffe000a953390: retabsppc 0xfffffe000a953248
+ 0xfffffe000aa82d50: retabsppc 0xfffffe000aa82c08
```
##### `0xfffffe000a9533b8` → `0xfffffe000aa82d78` (102 → 102 instrs)
```diff
  0xfffffe000a95353c: add sp, sp, #0x110
- 0xfffffe000a953540: retabsppc 0xfffffe000a9533bc
+ 0xfffffe000aa82f00: retabsppc 0xfffffe000aa82d7c
```
</details>

## `com.apple.driver.IODARTFamily` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe00079be1b0` → `0xfffffe00079f15f0`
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
| `0xfffffe000a041340` | `0xfffffe000a170950` | `280 → 280` | `7` | — |
| `0xfffffe000a04c048` | `0xfffffe000a17b658` | `375 → 375` | `4` | `callPlatformFunction`, `IODARTMapper`, `(%s) %s::%s: passed object %p is not IODARTVMAllocator\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a0421e0` | `0xfffffe000a1717f0` | `30 → 30` | `2` | — |
| `0xfffffe000a047210` | `0xfffffe000a176820` | `95 → 95` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0477c4` | `0xfffffe000a176dd4` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a047848` | `0xfffffe000a176e58` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a047d48` | `0xfffffe000a177358` | `78 → 78` | `2` | `_iomdCacheReclaimStop`, `IODARTMapper`, `(%s) %s::%s: result=%d,_reclaimScheduled=%d\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a04a304` | `0xfffffe000a179914` | `112 → 112` | `2` | `_iovmFree`, `IODARTMapper`, `(%s) %s::%s: free request at 0x%08x has different number of clie…`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a050828` | `0xfffffe000a17fe38` | `388 → 388` | `2` | `retrieveVMLimits`, `externalMethod`, `IODARTMapperClient`, `(%s) %s::%s: GetAllocations: no structure or descriptor\n` |
| `0xfffffe000a03f1c0` | `0xfffffe000a16e7d0` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a03f214` | `0xfffffe000a16e824` | `17 → 17` | `1` | `dead-mappings` |
| `0xfffffe000a03f270` | `0xfffffe000a16e880` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a03f2f4` | `0xfffffe000a16e904` | `367 → 367` | `1` | `dart-options`, `smmu-options`, `manual-availability`, `relaxed-rw-protections`, +12 more |
| `0xfffffe000a03f8b0` | `0xfffffe000a16eec0` | `31 → 31` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a03f92c` | `0xfffffe000a16ef3c` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a03fa90` | `0xfffffe000a16f0a0` | `45 → 45` | `1` | — |
| `0xfffffe000a03fb44` | `0xfffffe000a16f154` | `13 → 13` | `1` | — |
| `0xfffffe000a03fb94` | `0xfffffe000a16f1a4` | `39 → 39` | `1` | — |
| `0xfffffe000a03fc30` | `0xfffffe000a16f240` | `60 → 60` | `1` | — |
| `0xfffffe000a03fd20` | `0xfffffe000a16f330` | `39 → 39` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a03fdec` | `0xfffffe000a16f3fc` | `209 → 209` | `1` | `pt-region-%d`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a040130` | `0xfffffe000a16f740` | `83 → 83` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a04027c` | `0xfffffe000a16f88c` | `77 → 77` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a0403b0` | `0xfffffe000a16f9c0` | `109 → 109` | `1` | `%s(%d): L%u(%d) page table @ %p:\n`, `  %016llx`, `%s L%u(%d): %04X:`, `%s\n` |
| `0xfffffe000a040564` | `0xfffffe000a16fb74` | `50 → 50` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a04062c` | `0xfffffe000a16fc3c` | `648 → 648` | `1` | `real-time`, `l%u-tt-%u`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, +3 more |
| `0xfffffe000a041098` | `0xfffffe000a1706a8` | `57 → 57` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a0411c8` | `0xfffffe000a1707d8` | `43 → 43` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a041298` | `0xfffffe000a1708a8` | `42 → 42` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0417a0` | `0xfffffe000a170db0` | `40 → 40` | `1` | — |
| `0xfffffe000a041858` | `0xfffffe000a170e68` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0419bc` | `0xfffffe000a170fcc` | `171 → 171` | `1` | `_errorHandlerUnregister`, `IODART`, `(%s) %s::%s: client_function=%p,%p clientObject=%p,%p clientOpti…`, `/IODART.cpp`, +1 more |
| `0xfffffe000a041ca4` | `0xfffffe000a1712b4` | `13 → 13` | `1` | — |
| `0xfffffe000a041cd8` | `0xfffffe000a1712e8` | `19 → 19` | `1` | — |
| `0xfffffe000a041dac` | `0xfffffe000a1713bc` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a041e00` | `0xfffffe000a171410` | `14 → 14` | `1` | — |
| `0xfffffe000a041e38` | `0xfffffe000a171448` | `14 → 14` | `1` | — |
| `0xfffffe000a041e80` | `0xfffffe000a171490` | `15 → 15` | `1` | — |
| `0xfffffe000a041ee4` | `0xfffffe000a1714f4` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a041f30` | `0xfffffe000a171540` | `27 → 27` | `1` | — |
| `0xfffffe000a041fb0` | `0xfffffe000a1715c0` | `23 → 23` | `1` | — |
| `0xfffffe000a04200c` | `0xfffffe000a17161c` | `23 → 23` | `1` | — |
| `0xfffffe000a042068` | `0xfffffe000a171678` | `27 → 27` | `1` | — |
| `0xfffffe000a0420d4` | `0xfffffe000a1716e4` | `45 → 45` | `1` | — |
| `0xfffffe000a042188` | `0xfffffe000a171798` | `22 → 22` | `1` | — |
| `0xfffffe000a042328` | `0xfffffe000a171938` | `38 → 38` | `1` | `IODART`, `IODARTMapperNub` |
| `0xfffffe000a0423c0` | `0xfffffe000a1719d0` | `12 → 12` | `1` | — |
| `0xfffffe000a04240c` | `0xfffffe000a171a1c` | `19 → 19` | `1` | `IODARTClient` |
| `0xfffffe000a042460` | `0xfffffe000a171a70` | `14 → 14` | `1` | — |
| `0xfffffe000a042498` | `0xfffffe000a171aa8` | `14 → 14` | `1` | — |
| `0xfffffe000a0424e0` | `0xfffffe000a171af0` | `15 → 15` | `1` | — |
| `0xfffffe000a042544` | `0xfffffe000a171b54` | `19 → 19` | `1` | `IODARTClient` |
| `0xfffffe000a042590` | `0xfffffe000a171ba0` | `27 → 27` | `1` | — |
| `0xfffffe000a042610` | `0xfffffe000a171c20` | `23 → 23` | `1` | — |
| `0xfffffe000a04266c` | `0xfffffe000a171c7c` | `23 → 23` | `1` | — |
| `0xfffffe000a0426d0` | `0xfffffe000a171ce0` | `33 → 33` | `1` | — |
| `0xfffffe000a042754` | `0xfffffe000a171d64` | `77 → 77` | `1` | `destroyMapper` |
| `0xfffffe000a042888` | `0xfffffe000a171e98` | `32 → 32` | `1` | — |
| `0xfffffe000a042908` | `0xfffffe000a171f18` | `96 → 96` | `1` | `_mapClientBuffer`, `IODARTClient`, `(%s) %s::%s: descriptor map failed\n`, `/IODARTClient.cpp`, +1 more |
| `0xfffffe000a042a88` | `0xfffffe000a172098` | `62 → 62` | `1` | — |
| … | … | … | … | _154 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 214)</i></summary>

##### `0xfffffe000a041340` → `0xfffffe000a170950` (280 → 280 instrs)
```diff
  0xfffffe000a0413ec: ldp x26, x25, [sp], #0x50
- 0xfffffe000a0413f0: autibsppc 0xfffffe000a041344
+ 0xfffffe000a170a00: autibsppc 0xfffffe000a170954
  0xfffffe000a041438: ldp x26, x25, [sp], #0x50
- 0xfffffe000a04143c: autibsppc 0xfffffe000a041344
+ 0xfffffe000a170a4c: autibsppc 0xfffffe000a170954
  0xfffffe000a041470: ldp x26, x25, [sp], #0x50
- 0xfffffe000a041474: retabsppc 0xfffffe000a041344
+ 0xfffffe000a170a84: retabsppc 0xfffffe000a170954
  0xfffffe000a04155c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a041560: autibsppc 0xfffffe000a041344
+ 0xfffffe000a170b70: autibsppc 0xfffffe000a170954
  0xfffffe000a041630: ldp x26, x25, [sp], #0x50
- 0xfffffe000a041634: autibsppc 0xfffffe000a041344
+ 0xfffffe000a170c44: autibsppc 0xfffffe000a170954
  0xfffffe000a0416d8: ldp x26, x25, [sp], #0x50
- 0xfffffe000a0416dc: autibsppc 0xfffffe000a041344
+ 0xfffffe000a170cec: autibsppc 0xfffffe000a170954
  0xfffffe000a04178c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a041790: autibsppc 0xfffffe000a041344
+ 0xfffffe000a170da0: autibsppc 0xfffffe000a170954
```
##### `0xfffffe000a04c048` → `0xfffffe000a17b658` (375 → 375 instrs — refs: 'callPlatformFunction', 'IODARTMapper', '(%s) %s::%s: passed object %p is not IODARTVMAllocator\n')
```diff
  0xfffffe000a04c2ac: add sp, sp, #0x90
- 0xfffffe000a04c2b0: autibsppc 0xfffffe000a04c04c
+ 0xfffffe000a17b8c0: autibsppc 0xfffffe000a17b65c
  0xfffffe000a04c344: add sp, sp, #0x90
- 0xfffffe000a04c348: autibsppc 0xfffffe000a04c04c
+ 0xfffffe000a17b958: autibsppc 0xfffffe000a17b65c
  0xfffffe000a04c450: add sp, sp, #0x90
- 0xfffffe000a04c454: retabsppc 0xfffffe000a04c04c
+ 0xfffffe000a17ba64: retabsppc 0xfffffe000a17b65c
  0xfffffe000a04c494: add sp, sp, #0x90
- 0xfffffe000a04c498: autibsppc 0xfffffe000a04c04c
+ 0xfffffe000a17baa8: autibsppc 0xfffffe000a17b65c
```
##### `0xfffffe000a0421e0` → `0xfffffe000a1717f0` (30 → 30 instrs)
```diff
  0xfffffe000a042218: ldp x22, x21, [sp], #0x30
- 0xfffffe000a04221c: retabsppc 0xfffffe000a0421e4
+ 0xfffffe000a17182c: retabsppc 0xfffffe000a1717f4
  0xfffffe000a042244: ldp x22, x21, [sp], #0x30
- 0xfffffe000a042248: autibsppc 0xfffffe000a0421e4
+ 0xfffffe000a171858: autibsppc 0xfffffe000a1717f4
```
##### `0xfffffe000a047210` → `0xfffffe000a176820` (95 → 95 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a04725c: add sp, sp, #0x40
- 0xfffffe000a047260: retabsppc 0xfffffe000a047214
+ 0xfffffe000a176870: retabsppc 0xfffffe000a176824
  0xfffffe000a047328: add sp, sp, #0x40
- 0xfffffe000a04732c: autibsppc 0xfffffe000a047214
+ 0xfffffe000a17693c: autibsppc 0xfffffe000a176824
```
##### `0xfffffe000a0477c4` → `0xfffffe000a176dd4` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a047808: add sp, sp, #0x40
- 0xfffffe000a04780c: autibsppc 0xfffffe000a0477c8
+ 0xfffffe000a176e1c: autibsppc 0xfffffe000a176dd8
  0xfffffe000a04781c: add sp, sp, #0x40
- 0xfffffe000a047820: retabsppc 0xfffffe000a0477c8
+ 0xfffffe000a176e30: retabsppc 0xfffffe000a176dd8
```
##### `0xfffffe000a047848` → `0xfffffe000a176e58` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a04788c: add sp, sp, #0x40
- 0xfffffe000a047890: autibsppc 0xfffffe000a04784c
+ 0xfffffe000a176ea0: autibsppc 0xfffffe000a176e5c
  0xfffffe000a0478a0: add sp, sp, #0x40
- 0xfffffe000a0478a4: retabsppc 0xfffffe000a04784c
+ 0xfffffe000a176eb4: retabsppc 0xfffffe000a176e5c
```
##### `0xfffffe000a047d48` → `0xfffffe000a177358` (78 → 78 instrs — refs: '_iomdCacheReclaimStop', 'IODARTMapper', '(%s) %s::%s: result=%d,_reclaimScheduled=%d\n')
```diff
  0xfffffe000a047e10: add sp, sp, #0x50
- 0xfffffe000a047e14: retabsppc 0xfffffe000a047d4c
+ 0xfffffe000a177424: retabsppc 0xfffffe000a17735c
  0xfffffe000a047e50: add sp, sp, #0x50
- 0xfffffe000a047e54: autibsppc 0xfffffe000a047d4c
+ 0xfffffe000a177464: autibsppc 0xfffffe000a17735c
```
##### `0xfffffe000a04a304` → `0xfffffe000a179914` (112 → 112 instrs — refs: '_iovmFree', 'IODARTMapper', '(%s) %s::%s: free request at 0x%08x has different number of ')
```diff
  0xfffffe000a04a3dc: add sp, sp, #0xa0
- 0xfffffe000a04a3e0: autibsppc 0xfffffe000a04a308
+ 0xfffffe000a1799f0: autibsppc 0xfffffe000a179918
  0xfffffe000a04a498: add sp, sp, #0xa0
- 0xfffffe000a04a49c: retabsppc 0xfffffe000a04a308
+ 0xfffffe000a179aac: retabsppc 0xfffffe000a179918
```
##### `0xfffffe000a050828` → `0xfffffe000a17fe38` (388 → 388 instrs — refs: 'retrieveVMLimits', 'externalMethod', 'IODARTMapperClient')
```diff
  0xfffffe000a050c44: add sp, sp, #0xa0
- 0xfffffe000a050c48: autibsppc 0xfffffe000a05082c
+ 0xfffffe000a180258: autibsppc 0xfffffe000a17fe3c
  0xfffffe000a050c90: add sp, sp, #0xa0
- 0xfffffe000a050c94: retabsppc 0xfffffe000a05082c
+ 0xfffffe000a1802a4: retabsppc 0xfffffe000a17fe3c
```
##### `0xfffffe000a03f1c0` → `0xfffffe000a16e7d0` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a03f204: ldp x29, x30, [sp], #0x10
- 0xfffffe000a03f208: retabsppc 0xfffffe000a03f1c4
+ 0xfffffe000a16e818: retabsppc 0xfffffe000a16e7d4
```
##### `0xfffffe000a03f214` → `0xfffffe000a16e824` (17 → 17 instrs — refs: 'dead-mappings')
```diff
  0xfffffe000a03f250: ldp x29, x30, [sp], #0x10
- 0xfffffe000a03f254: retabsppc 0xfffffe000a03f218
+ 0xfffffe000a16e864: retabsppc 0xfffffe000a16e828
```
##### `0xfffffe000a03f270` → `0xfffffe000a16e880` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a03f2b4: ldp x29, x30, [sp], #0x10
- 0xfffffe000a03f2b8: retabsppc 0xfffffe000a03f274
+ 0xfffffe000a16e8c8: retabsppc 0xfffffe000a16e884
```
##### `0xfffffe000a03f2f4` → `0xfffffe000a16e904` (367 → 367 instrs — refs: 'dart-options', 'smmu-options', 'manual-availability')
```diff
  0xfffffe000a03f804: add sp, sp, #0x60
- 0xfffffe000a03f808: retabsppc 0xfffffe000a03f2f8
+ 0xfffffe000a16ee18: retabsppc 0xfffffe000a16e908
```
##### `0xfffffe000a03f8b0` → `0xfffffe000a16eec0` (31 → 31 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a03f8f4: add sp, sp, #0x30
- 0xfffffe000a03f8f8: retabsppc 0xfffffe000a03f8b4
+ 0xfffffe000a16ef08: retabsppc 0xfffffe000a16eec4
```
##### `0xfffffe000a03f92c` → `0xfffffe000a16ef3c` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a03fa58: add sp, sp, #0x50
- 0xfffffe000a03fa5c: autibsppc 0xfffffe000a03f930
+ 0xfffffe000a16f06c: autibsppc 0xfffffe000a16ef40
```
##### `0xfffffe000a03fa90` → `0xfffffe000a16f0a0` (45 → 45 instrs)
```diff
  0xfffffe000a03fb3c: ldp x22, x21, [sp], #0x30
- 0xfffffe000a03fb40: retabsppc 0xfffffe000a03fa94
+ 0xfffffe000a16f150: retabsppc 0xfffffe000a16f0a4
```
##### `0xfffffe000a03fb44` → `0xfffffe000a16f154` (13 → 13 instrs)
```diff
  0xfffffe000a03fb70: ldp x20, x19, [sp], #0x20
- 0xfffffe000a03fb74: retabsppc 0xfffffe000a03fb48
+ 0xfffffe000a16f184: retabsppc 0xfffffe000a16f158
```
##### `0xfffffe000a03fb94` → `0xfffffe000a16f1a4` (39 → 39 instrs)
```diff
  0xfffffe000a03fc24: ldp x22, x21, [sp], #0x30
- 0xfffffe000a03fc28: autibsppc 0xfffffe000a03fb94
+ 0xfffffe000a16f238: autibsppc 0xfffffe000a16f1a4
```
##### `0xfffffe000a03fc30` → `0xfffffe000a16f240` (60 → 60 instrs)
```diff
  0xfffffe000a03fd18: ldp x22, x21, [sp], #0x30
- 0xfffffe000a03fd1c: retabsppc 0xfffffe000a03fc34
+ 0xfffffe000a16f32c: retabsppc 0xfffffe000a16f244
```
##### `0xfffffe000a03fd20` → `0xfffffe000a16f330` (39 → 39 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a03fd90: add sp, sp, #0x40
- 0xfffffe000a03fd94: retabsppc 0xfffffe000a03fd24
+ 0xfffffe000a16f3a4: retabsppc 0xfffffe000a16f334
```
##### `0xfffffe000a03fdec` → `0xfffffe000a16f3fc` (209 → 209 instrs — refs: 'pt-region-%d', '/IODART.cpp', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a040094: add sp, sp, #0x110
- 0xfffffe000a040098: retabsppc 0xfffffe000a03fdf0
+ 0xfffffe000a16f6a8: retabsppc 0xfffffe000a16f400
```
##### `0xfffffe000a040130` → `0xfffffe000a16f740` (83 → 83 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a040244: add sp, sp, #0x30
- 0xfffffe000a040248: retabsppc 0xfffffe000a040134
+ 0xfffffe000a16f858: retabsppc 0xfffffe000a16f744
```
##### `0xfffffe000a04027c` → `0xfffffe000a16f88c` (77 → 77 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a040354: add sp, sp, #0x70
- 0xfffffe000a040358: retabsppc 0xfffffe000a040280
+ 0xfffffe000a16f968: retabsppc 0xfffffe000a16f890
```
##### `0xfffffe000a0403b0` → `0xfffffe000a16f9c0` (109 → 109 instrs — refs: '%s(%d): L%u(%d) page table @ %p:\n', '  %016llx', '%s L%u(%d): %04X:')
```diff
  0xfffffe000a040478: add sp, sp, #0x1a0
- 0xfffffe000a04047c: retabsppc 0xfffffe000a0403b4
+ 0xfffffe000a16fa8c: retabsppc 0xfffffe000a16f9c4
```
##### `0xfffffe000a040564` → `0xfffffe000a16fb74` (50 → 50 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a0405dc: add sp, sp, #0x30
- 0xfffffe000a0405e0: retabsppc 0xfffffe000a040568
+ 0xfffffe000a16fbf0: retabsppc 0xfffffe000a16fb78
```
##### `0xfffffe000a04062c` → `0xfffffe000a16fc3c` (648 → 648 instrs — refs: 'real-time', 'l%u-tt-%u', '/IODART.cpp')
```diff
  0xfffffe000a040f80: add sp, sp, #0x130
- 0xfffffe000a040f84: retabsppc 0xfffffe000a040630
+ 0xfffffe000a170594: retabsppc 0xfffffe000a16fc40
```
##### `0xfffffe000a041098` → `0xfffffe000a1706a8` (57 → 57 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a04112c: add sp, sp, #0x30
- 0xfffffe000a041130: retabsppc 0xfffffe000a04109c
+ 0xfffffe000a170740: retabsppc 0xfffffe000a1706ac
```
##### `0xfffffe000a0411c8` → `0xfffffe000a1707d8` (43 → 43 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a041248: add sp, sp, #0x40
- 0xfffffe000a04124c: retabsppc 0xfffffe000a0411cc
+ 0xfffffe000a17085c: retabsppc 0xfffffe000a1707dc
```
##### `0xfffffe000a041298` → `0xfffffe000a1708a8` (42 → 42 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a041308: add sp, sp, #0x40
- 0xfffffe000a04130c: autibsppc 0xfffffe000a04129c
+ 0xfffffe000a17091c: autibsppc 0xfffffe000a1708ac
```
##### `0xfffffe000a0417a0` → `0xfffffe000a170db0` (40 → 40 instrs)
```diff
  0xfffffe000a041838: ldp x24, x23, [sp], #0x40
- 0xfffffe000a04183c: retabsppc 0xfffffe000a0417a4
+ 0xfffffe000a170e4c: retabsppc 0xfffffe000a170db4
```
##### `0xfffffe000a041858` → `0xfffffe000a170e68` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a041990: add sp, sp, #0x70
- 0xfffffe000a041994: retabsppc 0xfffffe000a04185c
+ 0xfffffe000a170fa4: retabsppc 0xfffffe000a170e6c
```
##### `0xfffffe000a0419bc` → `0xfffffe000a170fcc` (171 → 171 instrs — refs: '_errorHandlerUnregister', 'IODART', '(%s) %s::%s: client_function=%p,%p clientObject=%p,%p client')
```diff
  0xfffffe000a041c2c: add sp, sp, #0xd0
- 0xfffffe000a041c30: retabsppc 0xfffffe000a0419c0
+ 0xfffffe000a171240: retabsppc 0xfffffe000a170fd0
```
##### `0xfffffe000a041ca4` → `0xfffffe000a1712b4` (13 → 13 instrs)
```diff
  0xfffffe000a041cd0: add sp, sp, #0x20
- 0xfffffe000a041cd4: retabsppc 0xfffffe000a041ca8
+ 0xfffffe000a1712e4: retabsppc 0xfffffe000a1712b8
```
##### `0xfffffe000a041cd8` → `0xfffffe000a1712e8` (19 → 19 instrs)
```diff
  0xfffffe000a041d1c: ldp x20, x19, [sp], #0x20
- 0xfffffe000a041d20: retabsppc 0xfffffe000a041cdc
+ 0xfffffe000a171330: retabsppc 0xfffffe000a1712ec
```
##### `0xfffffe000a041dac` → `0xfffffe000a1713bc` (19 → 19 instrs — refs: 'IODARTMapperNub')
```diff
  0xfffffe000a041df0: ldp x29, x30, [sp], #0x10
- 0xfffffe000a041df4: retabsppc 0xfffffe000a041db0
+ 0xfffffe000a171404: retabsppc 0xfffffe000a1713c0
```
##### `0xfffffe000a041e00` → `0xfffffe000a171410` (14 → 14 instrs)
```diff
  0xfffffe000a041e30: ldp x29, x30, [sp], #0x10
- 0xfffffe000a041e34: retabsppc 0xfffffe000a041e04
+ 0xfffffe000a171444: retabsppc 0xfffffe000a171414
```
##### `0xfffffe000a041e38` → `0xfffffe000a171448` (14 → 14 instrs)
```diff
  0xfffffe000a041e68: ldp x29, x30, [sp], #0x10
- 0xfffffe000a041e6c: retabsppc 0xfffffe000a041e3c
+ 0xfffffe000a17147c: retabsppc 0xfffffe000a17144c
```
##### `0xfffffe000a041e80` → `0xfffffe000a171490` (15 → 15 instrs)
```diff
  0xfffffe000a041eb0: ldp x20, x19, [sp], #0x20
- 0xfffffe000a041eb4: autibsppc 0xfffffe000a041e84
+ 0xfffffe000a1714c4: autibsppc 0xfffffe000a171494
```
##### `0xfffffe000a041ee4` → `0xfffffe000a1714f4` (19 → 19 instrs — refs: 'IODARTMapperNub')
```diff
  0xfffffe000a041f28: ldp x29, x30, [sp], #0x10
- 0xfffffe000a041f2c: retabsppc 0xfffffe000a041ee8
+ 0xfffffe000a17153c: retabsppc 0xfffffe000a1714f8
```
##### `0xfffffe000a041f30` → `0xfffffe000a171540` (27 → 27 instrs)
```diff
  0xfffffe000a041f94: ldp x20, x19, [sp], #0x20
- 0xfffffe000a041f98: retabsppc 0xfffffe000a041f34
+ 0xfffffe000a1715a8: retabsppc 0xfffffe000a171544
```
</details>
