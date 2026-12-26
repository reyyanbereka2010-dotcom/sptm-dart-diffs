# DART High-Level Diff: 27.1 (24A94425) → 27.2 (24B91020)

## Kext Overview

| Kext | Status | Functions (Old → New) | Changed / Added / Removed | Strings (+/-) |
| :--- | :--- | :---: | :---: | :---: |
| `com.apple.driver.AppleT8110DART` | `changed` | `169 → 172` | `115 / +3 / -0` | `+1 / -1` |
| `com.apple.driver.AudioSharedDARTMapperProxy` | `changed` | `158 → 158` | `59 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.IODARTFamily` | `changed` | `398 → 398` | `222 / +1 / -1` | `+0 / -0` |

## `com.apple.driver.AppleT8110DART` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe0007799ea0` → `0xfffffe00077a3fb0`
- **Semantic Strings**: `235` → `235` (+1 / -1)

### Section Deltas

| Section | Old Size | New Size | Delta |
| :--- | ---: | ---: | ---: |
| `__TEXT.__const` | `0x60` (96) | `0x60` (96) | `0` |
| `__TEXT.__cstring` | `0x2961` (10593) | `0x2963` (10595) | `+2` |
| `__TEXT_EXEC.__text` | `0xfbd8` (64472) | `0xfeac` (65196) | `+724` |
| `__TEXT_EXEC.__auth_stubs` | `0x320` (800) | `0x350` (848) | `+48` |
| `__DATA.__data` | `0xc8` (200) | `0xc8` (200) | `0` |
| `__DATA.__common` | `0x38` (56) | `0x38` (56) | `0` |
| `__DATA.__bss` | `0x8` (8) | `0x48` (72) | `+64` |
| `__DATA_CONST.__mod_init_func` | `0x8` (8) | `0x8` (8) | `0` |
| `__DATA_CONST.__mod_term_func` | `0x8` (8) | `0x8` (8) | `0` |
| `__DATA_CONST.__const` | `0x790` (1936) | `0x790` (1936) | `0` |
| `__DATA_CONST.__kalloc_type` | `0x2c0` (704) | `0x2c0` (704) | `0` |
| `__DATA_CONST.__kalloc_var` | `0x410` (1040) | `0x410` (1040) | `0` |
| `__DATA_CONST.__auth_got` | `0x190` (400) | `0x1a8` (424) | `+24` |
| `__DATA_CONST.__got` | `0x40` (64) | `0x40` (64) | `0` |

### String Deltas

#### Other (+1 / -1)

```diff
+ 12111112122212121112211211111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111112222222222222222222222221212223312111111111111111111111111111111111111111111111111111111111111111112112112112111121222212232121221211111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111112111222222222221112222222222211122222222222111222222222222121112111211121112211121112111211122211111111111111111111111111111111111111111111111111111
- 121111121222121211122112111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111122222222222222222222222212122233121111111111111111111111111111111111111111111111111111111111111111121121121121111212222122321212212111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111121112222222222211122222222222111222222222221112222222222221112111211121112211121112111211122211111111111111111111111111111111111111111111111111111
```

### Function Diff

- **Functions**: `169` → `172` (`identical=54`, `changed=115`, `added=3`, `removed=0`)

#### Changed Functions

| Old VA | New VA | Instrs (Old → New) | Changed Ops | Referenced Strings |
| :--- | :--- | :---: | ---: | :--- |
| `0xfffffe0009758688` | `0xfffffe00097a0194` | `166 → 166` | `25` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleT8110DART.cpp` |
| `0xfffffe00097549a4` | `0xfffffe000979c470` | `125 → 141` | `24` | `/AppleT8110DART.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009756570` | `0xfffffe000979e07c` | `498 → 498` | `23` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `unknown`, +1 more |
| `0xfffffe0009752014` | `0xfffffe0009799aa0` | `255 → 271` | `20` | `_prepareForPowerDown`, `AppleT8110DART`, `(%s) %s::%s: TLIMITs clamped. Client reset required!\n`, `/AppleT8110DART.h`, +4 more |
| `0xfffffe000974dcfc` | `0xfffffe00097955ac` | `638 → 640` | `14` | `start`, `AppleT8110DART`, `(%s) %s::%s: Full state capture log option ignored -- requires l…`, `dart-id`, +8 more |
| `0xfffffe000974e6f4` | `0xfffffe0009795fac` | `1034 → 1034` | `14` | `sids`, `bypass`, `bypass-address`, `pio-granularity`, +53 more |
| `0xfffffe000974f71c` | `0xfffffe0009796fd4` | `1446 → 1446` | `14` | `protection-granularity`, `vm-size`, `vm-base`, `vm-alignment`, +23 more |
| `0xfffffe0009751204` | `0xfffffe0009798abc` | `599 → 599` | `14` | `dual-vc-llt-workaround-%d`, `filter-data-instance-%d`, `dapf-instance-%d`, `allow-dram-apf-slices-%d`, +7 more |
| `0xfffffe0009755a0c` | `0xfffffe000979d518` | `416 → 416` | `14` | `SMMU`, `DART`, ` after shutdown`, `_fatalException`, +28 more |
| `0xfffffe000975b3c8` | `0xfffffe00097a2ed4` | `230 → 230` | `14` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleT8110DART.cpp` |
| `0xfffffe0009751b60` | `0xfffffe0009799418` | `128 → 128` | `9` | `clock-protection-slice-index`, `dart-ungang-shared-ps`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009753a88` | `0xfffffe000979b554` | `177 → 177` | `9` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe00097574bc` | `0xfffffe000979efc8` | `339 → 339` | `9` | `AppleT8110DART.cpp`, `no `, `"%s (%p): Secondary exception DART instance %u %sSID %d" @%s:%d`, `_secondaryException`, +9 more |
| `0xfffffe00097533c8` | `0xfffffe000979ae94` | `154 → 154` | `7` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009753d4c` | `0xfffffe000979b818` | `189 → 189` | `7` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `(%s) %s:%u: VERIFY failed`, +2 more |
| `0xfffffe0009754b98` | `0xfffffe000979c6a4` | `216 → 216` | `7` | `AppleT8110DART.cpp`, `"%s (%p): Segment table changed: md %p page %#x segmentRefs[%#ll…`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffe0009751088` | `0xfffffe0009798940` | `95 → 95` | `6` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009752e1c` | `0xfffffe000979a8e8` | `109 → 109` | `6` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `"%s: failed to create dynamic SID %u for mapper %p: 0x%x" @%s:%d` |
| `0xfffffe00097537e4` | `0xfffffe000979b2b0` | `144 → 144` | `6` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0009757ea8` | `0xfffffe000979f9b4` | `47 → 47` | `6` | — |
| `0xfffffe0009758920` | `0xfffffe00097a042c` | `2709 → 2709` | `6` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000975bd6c` | `0xfffffe00097a38f0` | `140 → 140` | `6` | `still`, `not`, `_gapfAssertState`, `AppleT8110DART`, +5 more |
| `0xfffffe000975c49c` | `0xfffffe00097a4020` | `110 → 110` | `6` | `AppleT8110DART.cpp`, `"%s (%p): Instance %d SID %d TTBR (0x%08x) is not valid" @%s:%d`, `"%s (%p): Instance %d SID %d TTBR (0x%08x) PA 0x%016llx != expec…`, `"%s (%p): Instance %d is not locked" @%s:%d`, +2 more |
| `0xfffffe0009751d60` | `0xfffffe0009799618` | `72 → 72` | `5` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097528ec` | `0xfffffe000979a3b8` | `74 → 74` | `5` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009752fd0` | `0xfffffe000979aa9c` | `140 → 140` | `5` | `AppleT8110DART.cpp`, `"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffe0009754040` | `0xfffffe000979bb0c` | `110 → 110` | `5` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe00097554cc` | `0xfffffe000979cfd8` | `336 → 336` | `5` | `write`, `read`, ` after shutdown`, ` when unavailable`, +15 more |
| `0xfffffe0009750db4` | `0xfffffe000979866c` | `152 → 152` | `4` | `dart-tunables-instance-%d`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009752a14` | `0xfffffe000979a4e0` | `168 → 168` | `4` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009755044` | `0xfffffe000979cb50` | `290 → 290` | `4` | `SMMU`, `DART`, ` after shutdown`, `_fatalExceptionPreGen2_2`, +26 more |
| `0xfffffe0009758020` | `0xfffffe000979fb2c` | `44 → 44` | `4` | — |
| `0xfffffe00097584e4` | `0xfffffe000979fff0` | `105 → 105` | `4` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleT8110DART.cpp` |
| `0xfffffe000975b760` | `0xfffffe00097a326c` | `101 → 101` | `4` | `AppleT8110DART.cpp`, `"%s[%d]: full bypass mode not supported and bypass-%d property d…`, `"%s[%d]: page size is incorrectly configured: config %#x actual …`, `"%s[%d]: access region protection is incorrectly configured: EDT…` |
| `0xfffffe000975b8f4` | `0xfffffe00097a3400` | `112 → 112` | `4` | `_dartInitializeStateCapture`, `AppleT8110DART`, `(%s) %s::%s: DART state capture %p\n`, `/AppleT8110DART.cpp`, +1 more |
| `0xfffffe000975bab4` | `0xfffffe00097a35c0` | `124 → 124` | `4` | `_smmuInitializeStateCapture`, `AppleT8110DART`, `(%s) %s::%s: SMMU state capture %p\n`, `/AppleT8110DART.cpp`, +1 more |
| `0xfffffe0009752554` | `0xfffffe000979a020` | `85 → 85` | `3` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009752cb4` | `0xfffffe000979a780` | `90 → 90` | `3` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009753200` | `0xfffffe000979accc` | `43 → 43` | `3` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `"%s: Unsupported DART version %x" @%s:%d` |
| `0xfffffe0009754444` | `0xfffffe000979bf10` | `261 → 261` | `3` | `_interruptAction`, `AppleT8110DART`, `(%s) %s::%s: DART interrupt while dirty shutdown is in progress\…`, `(%s) %s::%s: Spurious DART/SMMU interrupt: interrupt index %d\n`, +2 more |
| `0xfffffe000975608c` | `0xfffffe000979db98` | `250 → 250` | `3` | `read`, `write`, ` after shutdown`, ` when unavailable`, +11 more |
| `0xfffffe0009756d60` | `0xfffffe000979e86c` | `139 → 139` | `3` | — |
| `0xfffffe0009756f8c` | `0xfffffe000979ea98` | `224 → 224` | `3` | — |
| `0xfffffe000975730c` | `0xfffffe000979ee18` | `54 → 54` | `3` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097573e4` | `0xfffffe000979eef0` | `54 → 54` | `3` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009758268` | `0xfffffe000979fd74` | `159 → 159` | `3` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000975c654` | `0xfffffe00097a41d8` | `67 → 67` | `3` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000974da40` | `0xfffffe00097952f0` | `19 → 19` | `2` | `AppleT8110DART` |
| `0xfffffe000974db14` | `0xfffffe00097953c4` | `15 → 15` | `2` | — |
| `0xfffffe000974db78` | `0xfffffe0009795428` | `19 → 19` | `2` | `AppleT8110DART` |
| `0xfffffe000974dbc4` | `0xfffffe0009795474` | `27 → 27` | `2` | — |
| `0xfffffe0009751014` | `0xfffffe00097988cc` | `16 → 16` | `2` | — |
| `0xfffffe0009751ef8` | `0xfffffe0009799984` | `71 → 71` | `2` | — |
| `0xfffffe0009752480` | `0xfffffe0009799f4c` | `53 → 53` | `2` | — |
| `0xfffffe000975334c` | `0xfffffe000979ae18` | `31 → 31` | `2` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009753630` | `0xfffffe000979b0fc` | `69 → 69` | `2` | — |
| `0xfffffe0009753744` | `0xfffffe000979b210` | `40 → 40` | `2` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009754318` | `0xfffffe000979bde4` | `75 → 75` | `2` | `%s-%d`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009754858` | `0xfffffe000979c324` | `19 → 19` | `2` | — |
| `0xfffffe0009754f00` | `0xfffffe000979ca0c` | `81 → 81` | `2` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| … | … | … | … | _55 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 115)</i></summary>

##### `0xfffffe0009758688` → `0xfffffe00097a0194` (166 → 166 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed', '/AppleT8110DART.cpp')
```diff
  0xfffffe00097586c8: stp q0, q0, [sp, #0x20]
- 0xfffffe00097586cc: ldr w8, [x0, #0x16a4]
+ 0xfffffe00097a01d8: ldr w8, [x0, #0x16b0]
  0xfffffe00097586d4: mov x9, #0x0
- 0xfffffe00097586d8: mov w10, #0x16a8
+ 0xfffffe00097a01e4: mov w10, #0x16b8
  0xfffffe0009758718: mov x20, #0x0
- 0xfffffe000975871c: mov w8, #0x16a8
+ 0xfffffe00097a0228: mov w8, #0x16b8
  0xfffffe0009758744: cbnz w0, 0xfffffe0009758908
- 0xfffffe0009758748: ldr w8, [x19, #0x16a4]
+ 0xfffffe00097a0254: ldr w8, [x19, #0x16b0]
  0xfffffe0009758860: str x8, [x9, #0x8]
- 0xfffffe0009758864: ldr w8, [x19, #0x16a4]
+ 0xfffffe00097a0370: ldr w8, [x19, #0x16b0]
  0xfffffe00097588b8: add sp, sp, #0xb0
- 0xfffffe00097588bc: retabsppc 0xfffffe000975868c
+ 0xfffffe00097a03c8: retabsppc 0xfffffe00097a0198
+ 0xfffffe00097a03cc: ldr x8, [x19, #0xc30]
+ 0xfffffe00097a03d0: mov w9, #0x4bc
+ 0xfffffe00097a03d4: b 0xfffffe00097a03f8
+ 0xfffffe00097a03d8: ldr x8, [x19, #0xc30]
+ 0xfffffe00097a03dc: mov w9, #0x4bb
+ 0xfffffe00097a03e0: b 0xfffffe00097a03f8
+ 0xfffffe00097a03e4: ldr x8, [x19, #0xc30]
+ 0xfffffe00097a03e8: mov w9, #0x4ba
+ 0xfffffe00097a03ec: b 0xfffffe00097a03f8
  0xfffffe00097588c4: mov w9, #0x4b9
- 0xfffffe00097588c8: b 0xfffffe00097588ec
- 0xfffffe00097588cc: ldr x8, [x19, #0xc30]
- 0xfffffe00097588d0: mov w9, #0x4b8
- 0xfffffe00097588d4: b 0xfffffe00097588ec
- 0xfffffe00097588d8: ldr x8, [x19, #0xc30]
- 0xfffffe00097588dc: mov w9, #0x4b7
- 0xfffffe00097588e0: b 0xfffffe00097588ec
- 0xfffffe00097588e4: ldr x8, [x19, #0xc30]
- 0xfffffe00097588e8: mov w9, #0x4b6
  0xfffffe0009758908: ldr x8, [x19, #0xc30]
- 0xfffffe000975890c: mov w9, #0x14a6
+ 0xfffffe00097a0418: mov w9, #0x14b3
  ... (25 changed ops total, truncated)
```
##### `0xfffffe00097549a4` → `0xfffffe000979c470` (125 → 141 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: VERIFY failed', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe00097549c8: ldrb w8, [x0, #0xc60]
- 0xfffffe00097549cc: tbz w8, #0x0, 0xfffffe0009754b50
+ 0xfffffe000979c498: tbz w8, #0x0, 0xfffffe000979c65c
  0xfffffe00097549d4: bl 0xfffffe000975d798
- 0xfffffe00097549d8: tbz w0, #0x0, 0xfffffe0009754b5c
+ 0xfffffe000979c4a4: tbz w0, #0x0, 0xfffffe000979c668
  0xfffffe00097549dc: ldrb w8, [x19, #0xc66]
- 0xfffffe00097549e0: tbz w8, #0x0, 0xfffffe0009754b68
+ 0xfffffe000979c4ac: tbz w8, #0x0, 0xfffffe000979c674
  0xfffffe00097549f0: ldrb w8, [x19, #0xc64]
- 0xfffffe00097549f4: tbz w8, #0x0, 0xfffffe0009754b0c
+ 0xfffffe000979c4c0: tbz w8, #0x0, 0xfffffe000979c618
  0xfffffe00097549f8: ldrb w8, [x19, #0xc6d]
- 0xfffffe00097549fc: tbz w8, #0x0, 0xfffffe0009754a10
+ 0xfffffe000979c4c8: tbz w8, #0x0, 0xfffffe000979c4d8
  0xfffffe0009754a00: adrp x8, 0xfffffe000b951000
- 0xfffffe0009754a04: ldr x0, [x8, #0x528]
+ 0xfffffe000979c4d0: add x8, x8, #0xba0
+ 0xfffffe000979c4d4: b 0xfffffe000979c4f0
+ 0xfffffe000979c4d8: mov w8, #0x16a0
+ 0xfffffe000979c4dc: add x8, x19, x8
+ 0xfffffe000979c4e0: ldrb w8, [x8]
+ 0xfffffe000979c4e4: tbz w8, #0x0, 0xfffffe000979c4fc
+ 0xfffffe000979c4e8: mov w8, #0x16a8
+ 0xfffffe000979c4ec: add x8, x19, x8
+ 0xfffffe000979c4f0: ldr x0, [x8]
  0xfffffe0009754a24: bl 0xfffffe000975d898
- 0xfffffe0009754a28: cbnz w0, 0xfffffe0009754b74
+ 0xfffffe000979c514: cbnz w0, 0xfffffe000979c680
  0xfffffe0009754a34: adrp x8, 0xfffffe000b951000
- 0xfffffe0009754a38: ldr x0, [x8, #0x528]
+ 0xfffffe000979c524: add x8, x8, #0xba0
+ 0xfffffe000979c528: b 0xfffffe000979c544
+ 0xfffffe000979c52c: mov w8, #0x16a0
+ 0xfffffe000979c530: add x8, x19, x8
+ 0xfffffe000979c534: ldrb w8, [x8]
+ 0xfffffe000979c538: tbz w8, #0x0, 0xfffffe000979c54c
+ 0xfffffe000979c53c: mov w8, #0x16a8
+ 0xfffffe000979c540: add x8, x19, x8
+ 0xfffffe000979c544: ldr x0, [x8]
  ... (24 changed ops total, truncated)
```
##### `0xfffffe0009756570` → `0xfffffe000979e07c` (498 → 498 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffe00097565fc: lsr x13, x9, #14
- 0xfffffe0009756600: add x10, x8, #0x8e8
+ 0xfffffe000979e10c: add x10, x8, #0x8f8
  0xfffffe0009756608: stp x9, x10, [x29, #-0x90]
- 0xfffffe000975660c: add x9, x8, #0x8c8
- 0xfffffe0009756610: add x8, x8, #0x8d8
+ 0xfffffe000979e118: add x9, x8, #0x8d8
+ 0xfffffe000979e11c: add x8, x8, #0x8e8
  0xfffffe0009756614: stp x8, x9, [x29, #-0xa0]
- 0xfffffe0009756618: mov w8, #0x1908
+ 0xfffffe000979e124: mov w8, #0x1918
  0xfffffe0009756620: add x23, x21, #0x20
- 0xfffffe0009756624: mov w8, #0x1928
+ 0xfffffe000979e130: mov w8, #0x1938
  0xfffffe000975662c: add x28, x21, #0x30
- 0xfffffe0009756630: mov w8, #0x1890
+ 0xfffffe000979e13c: mov w8, #0x18a0
  0xfffffe0009756634: add x8, x19, x8
- 0xfffffe0009756638: mov w9, #0x1848
+ 0xfffffe000979e144: mov w9, #0x1858
  0xfffffe000975664c: str w9, [sp, #0x94]
- 0xfffffe0009756650: mov w9, #0x1850
+ 0xfffffe000979e15c: mov w9, #0x1860
  0xfffffe0009756658: str x9, [sp, #0x78]
- 0xfffffe000975665c: mov w9, #0x1858
+ 0xfffffe000979e168: mov w9, #0x1868
  0xfffffe0009756664: str x9, [sp, #0x80]
- 0xfffffe0009756668: mov w9, #0x1810
+ 0xfffffe000979e174: mov w9, #0x1820
  0xfffffe0009756694: tst w12, #0x8
- 0xfffffe0009756698: mov w9, #0x1830
+ 0xfffffe000979e1a4: mov w9, #0x1840
+ 0xfffffe000979e1a8: mov w10, #0x1838
+ 0xfffffe000979e1ac: csel x9, x10, x9, eq
+ 0xfffffe000979e1b0: tst w12, #0xc
+ 0xfffffe000979e1b4: mov w10, #0x1830
+ 0xfffffe000979e1b8: csel x9, x10, x9, eq
+ 0xfffffe000979e1bc: tst w12, #0xe
  0xfffffe00097566a0: csel x9, x10, x9, eq
- 0xfffffe00097566a4: tst w12, #0xc
- 0xfffffe00097566a8: mov w10, #0x1820
- 0xfffffe00097566ac: csel x9, x10, x9, eq
- 0xfffffe00097566b0: tst w12, #0xe
- 0xfffffe00097566b4: mov w10, #0x1818
- 0xfffffe00097566b8: csel x9, x10, x9, eq
  ... (23 changed ops total, truncated)
```
##### `0xfffffe0009752014` → `0xfffffe0009799aa0` (255 → 271 instrs — refs: '_prepareForPowerDown', 'AppleT8110DART', '(%s) %s::%s: TLIMITs clamped. Client reset required!\n')
```diff
  0xfffffe000975204c: bl 0xfffffe000975d798
- 0xfffffe0009752050: tbz w0, #0x0, 0xfffffe000975239c
+ 0xfffffe0009799adc: tbz w0, #0x0, 0xfffffe0009799e68
  0xfffffe0009752054: ldrb w8, [x19, #0xc60]
- 0xfffffe0009752058: tbz w8, #0x0, 0xfffffe00097523a8
+ 0xfffffe0009799ae4: tbz w8, #0x0, 0xfffffe0009799e74
  0xfffffe0009752064: ldrb w8, [x19, #0xc67]
- 0xfffffe0009752068: tbnz w8, #0x0, 0xfffffe00097523b4
+ 0xfffffe0009799af4: tbnz w8, #0x0, 0xfffffe0009799e80
  0xfffffe0009752090: bl 0xfffffe000975d898
- 0xfffffe0009752094: cbnz w0, 0xfffffe00097523fc
+ 0xfffffe0009799b20: cbnz w0, 0xfffffe0009799ec8
  0xfffffe0009752134: cmp x24, #0x4
- 0xfffffe0009752138: b.hs 0xfffffe000975236c
+ 0xfffffe0009799bc4: b.hs 0xfffffe0009799e38
  0xfffffe0009752160: cmp x24, #0x2
- 0xfffffe0009752164: b.hs 0xfffffe0009752360
+ 0xfffffe0009799bf0: b.hs 0xfffffe0009799e2c
  0xfffffe000975219c: b 0xfffffe00097521b8
- 0xfffffe00097521a0: cbnz x24, 0xfffffe0009752378
+ 0xfffffe0009799c2c: cbnz x24, 0xfffffe0009799e44
  0xfffffe0009752280: ldr x8, [x19, #0xc30]
- 0xfffffe0009752284: mov w9, #0xd35
- 0xfffffe0009752288: b 0xfffffe0009752404
+ 0xfffffe0009799d10: mov w9, #0xd46
+ 0xfffffe0009799d14: b 0xfffffe0009799ed0
  0xfffffe0009752290: cmp w21, w8
- 0xfffffe0009752294: b.hs 0xfffffe00097523cc
+ 0xfffffe0009799d20: b.hs 0xfffffe0009799e98
  0xfffffe0009752298: ldrb w8, [x19, #0xc69]
- 0xfffffe000975229c: tbnz w8, #0x0, 0xfffffe000975232c
+ 0xfffffe0009799d28: tbnz w8, #0x0, 0xfffffe0009799df8
  0xfffffe00097522a8: adrp x8, 0xfffffe000b951000
- 0xfffffe00097522ac: ldr x0, [x8, #0x528]
+ 0xfffffe0009799d38: add x8, x8, #0xba0
+ 0xfffffe0009799d3c: b 0xfffffe0009799d58
+ 0xfffffe0009799d40: mov w8, #0x16a0
+ 0xfffffe0009799d44: add x8, x19, x8
+ 0xfffffe0009799d48: ldrb w8, [x8]
+ 0xfffffe0009799d4c: tbz w8, #0x0, 0xfffffe0009799d60
+ 0xfffffe0009799d50: mov w8, #0x16a8
+ 0xfffffe0009799d54: add x8, x19, x8
+ 0xfffffe0009799d58: ldr x0, [x8]
  ... (20 changed ops total, truncated)
```
##### `0xfffffe000974dcfc` → `0xfffffe00097955ac` (638 → 640 instrs — refs: 'start', 'AppleT8110DART', '(%s) %s::%s: Full state capture log option ignored -- requir')
```diff
  0xfffffe000974dd94: blraa x8, x17
- 0xfffffe000974dd98: tbz w0, #0x0, 0xfffffe000974e684
+ 0xfffffe0009795648: tbz w0, #0x0, 0xfffffe0009795f3c
  0xfffffe000974de28: str x0, [x19, #0xc28]
- 0xfffffe000974de2c: cbz x0, 0xfffffe000974e690
+ 0xfffffe00097956dc: cbz x0, 0xfffffe0009795f48
  0xfffffe000974de78: bl 0xfffffe000975d748
- 0xfffffe000974de7c: cbz x0, 0xfffffe000974e69c
+ 0xfffffe000979572c: cbz x0, 0xfffffe0009795f54
  0xfffffe000974dea0: cmp w0, #0x4
- 0xfffffe000974dea4: b.ne 0xfffffe000974e6a8
+ 0xfffffe0009795754: b.ne 0xfffffe0009795f60
  0xfffffe000974df04: bl 0xfffffe000975d748
- 0xfffffe000974df08: cbz x0, 0xfffffe000974e6b4
+ 0xfffffe00097957b8: cbz x0, 0xfffffe0009795f6c
  0xfffffe000974df38: ccmp w9, #0x0, #0x0, ls
- 0xfffffe000974df3c: b.ne 0xfffffe000974e6c0
+ 0xfffffe00097957ec: b.ne 0xfffffe0009795f78
  0xfffffe000974dfd4: cmp w16, w14
- 0xfffffe000974dfd8: b.ne 0xfffffe000974e644
- 0xfffffe000974dfdc: ldr w16, [x19, #0x17b0]
+ 0xfffffe0009795888: b.ne 0xfffffe0009795efc
+ 0xfffffe000979588c: ldr w16, [x19, #0x17c0]
  0xfffffe000974dfe0: cmp w16, #0x2
- 0xfffffe000974dfe4: b.hs 0xfffffe000974e62c
+ 0xfffffe0009795894: b.hs 0xfffffe0009795ee4
  0xfffffe000974dfe8: add w3, w16, #0x1
- 0xfffffe000974dfec: str w3, [x19, #0x17b0]
+ 0xfffffe000979589c: str w3, [x19, #0x17c0]
  0xfffffe000974e01c: cmp w16, w1
- 0xfffffe000974e020: b.ne 0xfffffe000974e644
- 0xfffffe000974e024: ldr w16, [x19, #0x16a4]
+ 0xfffffe00097958d0: b.ne 0xfffffe0009795efc
+ 0xfffffe00097958d4: ldr w16, [x19, #0x16b0]
  0xfffffe000974e028: cmp w16, #0x4
- 0xfffffe000974e02c: b.hs 0xfffffe000974e614
+ 0xfffffe00097958dc: b.hs 0xfffffe0009795ecc
  0xfffffe000974e030: add w3, w16, #0x1
- 0xfffffe000974e034: str w3, [x19, #0x16a4]
+ 0xfffffe00097958e4: str w3, [x19, #0x16b0]
  ... (14 changed ops total, truncated)
```
##### `0xfffffe000974e6f4` → `0xfffffe0009795fac` (1034 → 1034 instrs — refs: 'sids', 'bypass', 'bypass-address')
```diff
  0xfffffe000974edbc: cbz x0, 0xfffffe000974edc8
- 0xfffffe000974edc0: ldr w8, [x19, #0x16a4]
+ 0xfffffe0009796678: ldr w8, [x19, #0x16b0]
  0xfffffe000974ee90: ldr w8, [x19, #0x14d8]
- 0xfffffe000974ee94: ldr w9, [x19, #0x16a4]
+ 0xfffffe000979674c: ldr w9, [x19, #0x16b0]
  0xfffffe000974ee98: add w8, w9, w8
- 0xfffffe000974ee9c: ldr w9, [x19, #0x1728]
- 0xfffffe000974eea0: ldr w10, [x19, #0x17b0]
+ 0xfffffe0009796754: ldr w9, [x19, #0x1738]
+ 0xfffffe0009796758: ldr w10, [x19, #0x17c0]
  0xfffffe000974eea8: add w8, w8, w9
- 0xfffffe000974eeac: ldr w9, [x19, #0x17b4]
- 0xfffffe000974eeb0: ldr w10, [x19, #0x17b8]
+ 0xfffffe0009796764: ldr w9, [x19, #0x17c4]
+ 0xfffffe0009796768: ldr w10, [x19, #0x17c8]
  0xfffffe000974f2c4: bl 0xfffffe000975d7f8
- 0xfffffe000974f2c8: str x0, [x19, #0x17f0]
+ 0xfffffe0009796b80: str x0, [x19, #0x1800]
  0xfffffe000974f2d8: bl 0xfffffe000975d7f8
- 0xfffffe000974f2dc: str x0, [x19, #0x17f8]
+ 0xfffffe0009796b94: str x0, [x19, #0x1808]
  0xfffffe000974f2ec: bl 0xfffffe000975d7f8
- 0xfffffe000974f2f0: str x0, [x19, #0x1800]
+ 0xfffffe0009796ba8: str x0, [x19, #0x1810]
  0xfffffe000974f300: bl 0xfffffe000975d7f8
- 0xfffffe000974f304: str x0, [x19, #0x1808]
+ 0xfffffe0009796bbc: str x0, [x19, #0x1818]
  0xfffffe000974f314: bl 0xfffffe000975d7f8
- 0xfffffe000974f318: str x0, [x19, #0x1810]
+ 0xfffffe0009796bd0: str x0, [x19, #0x1820]
  0xfffffe000974f328: bl 0xfffffe000975d7f8
- 0xfffffe000974f32c: str x0, [x19, #0x1818]
+ 0xfffffe0009796be4: str x0, [x19, #0x1828]
  0xfffffe000974f33c: bl 0xfffffe000975d7f8
- 0xfffffe000974f340: str x0, [x19, #0x1820]
+ 0xfffffe0009796bf8: str x0, [x19, #0x1830]
  0xfffffe000974f350: bl 0xfffffe000975d7f8
- 0xfffffe000974f354: str x0, [x19, #0x1828]
+ 0xfffffe0009796c0c: str x0, [x19, #0x1838]
  ... (14 changed ops total, truncated)
```
##### `0xfffffe000974f71c` → `0xfffffe0009796fd4` (1446 → 1446 instrs — refs: 'protection-granularity', 'vm-size', 'vm-base')
```diff
  0xfffffe000974fa34: ldr x8, [x19, #0xc30]
- 0xfffffe000974fa38: mov w9, #0xe3d
+ 0xfffffe00097972f0: mov w9, #0xe4a
  0xfffffe000974fdb8: ldr x8, [x19, #0xc30]
- 0xfffffe000974fdbc: mov w9, #0xeb8
+ 0xfffffe0009797674: mov w9, #0xec5
  0xfffffe0009750194: ldr x8, [x19, #0xc30]
- 0xfffffe0009750198: mov w9, #0xf1d
+ 0xfffffe0009797a50: mov w9, #0xf2a
  0xfffffe0009750244: ldr x8, [x19, #0xc30]
- 0xfffffe0009750248: mov w9, #0xf26
+ 0xfffffe0009797b00: mov w9, #0xf33
  0xfffffe00097502f0: ldr x8, [x19, #0xc30]
- 0xfffffe00097502f4: mov w9, #0xf2d
+ 0xfffffe0009797bac: mov w9, #0xf3a
  0xfffffe0009750a6c: add sp, sp, #0x150
- 0xfffffe0009750a70: retabsppc 0xfffffe000974f720
+ 0xfffffe0009798328: retabsppc 0xfffffe0009796fd8
  0xfffffe0009750a7c: ldp x13, x12, [x12]
- 0xfffffe0009750a80: mov w14, #0x103e
+ 0xfffffe0009798338: mov w14, #0x104b
  0xfffffe0009750aac: ldr x8, [x19, #0xc30]
- 0xfffffe0009750ab0: mov w9, #0xfc2
+ 0xfffffe0009798368: mov w9, #0xfcf
  0xfffffe0009750ac0: ldr x8, [x19, #0xc30]
- 0xfffffe0009750ac4: mov w9, #0xfa3
+ 0xfffffe000979837c: mov w9, #0xfb0
  0xfffffe0009750acc: ldr x8, [x19, #0xc30]
- 0xfffffe0009750ad0: mov w9, #0xf0a
+ 0xfffffe0009798388: mov w9, #0xf17
  0xfffffe0009750ad8: ldr x8, [x19, #0xc30]
- 0xfffffe0009750adc: mov w9, #0xf3f
+ 0xfffffe0009798394: mov w9, #0xf4c
  0xfffffe0009750ae4: ldr x8, [x19, #0xc30]
- 0xfffffe0009750ae8: mov w9, #0xfe7
+ 0xfffffe00097983a0: mov w9, #0xff4
  0xfffffe0009750af0: ldr x8, [x19, #0xc30]
- 0xfffffe0009750af4: mov w9, #0x102f
+ 0xfffffe00097983ac: mov w9, #0x103c
  0xfffffe0009750afc: ldr x8, [x19, #0xc30]
- 0xfffffe0009750b00: mov w9, #0xfde
+ 0xfffffe00097983b8: mov w9, #0xfeb
  ... (14 changed ops total, truncated)
```
##### `0xfffffe0009751204` → `0xfffffe0009798abc` (599 → 599 instrs — refs: 'dual-vc-llt-workaround-%d', 'filter-data-instance-%d', 'dapf-instance-%d')
```diff
  0xfffffe0009751278: mov x8, #0x0
- 0xfffffe000975127c: mov w9, #0x1730
+ 0xfffffe0009798b34: mov w9, #0x1740
  0xfffffe0009751300: mov x21, x0
- 0xfffffe0009751304: ldr w8, [x19, #0x1728]
+ 0xfffffe0009798bbc: ldr w8, [x19, #0x1738]
  0xfffffe00097514fc: bl 0xfffffe000975d7f8
- 0xfffffe0009751500: mov w8, #0x1730
+ 0xfffffe0009798db8: mov w8, #0x1740
  0xfffffe00097519cc: ldp x28, x27, [sp], #0x60
- 0xfffffe00097519d0: retabsppc 0xfffffe0009751208
+ 0xfffffe0009799288: retabsppc 0xfffffe0009798ac0
  0xfffffe00097519d4: ldr x8, [x19, #0xc30]
- 0xfffffe00097519d8: mov w9, #0x12a7
+ 0xfffffe0009799290: mov w9, #0x12b4
  0xfffffe00097519fc: ldp x10, x11, [x11]
- 0xfffffe0009751a00: mov w12, #0x12d3
+ 0xfffffe00097992b8: mov w12, #0x12e0
  0xfffffe0009751a28: ldp x11, x10, [x13, #0x8]
- 0xfffffe0009751a2c: mov w12, #0x1358
+ 0xfffffe00097992e4: mov w12, #0x1365
  0xfffffe0009751a54: ldr x8, [x19, #0xc30]
- 0xfffffe0009751a58: mov w9, #0x1319
+ 0xfffffe0009799310: mov w9, #0x1326
  0xfffffe0009751a60: ldr x8, [x19, #0xc30]
- 0xfffffe0009751a64: mov w9, #0x134c
+ 0xfffffe000979931c: mov w9, #0x1359
  0xfffffe0009751a6c: ldr x8, [x19, #0xc30]
- 0xfffffe0009751a70: mov w9, #0x1348
+ 0xfffffe0009799328: mov w9, #0x1355
  0xfffffe0009751a78: ldr x8, [x19, #0xc30]
- 0xfffffe0009751a7c: mov w9, #0x1353
+ 0xfffffe0009799334: mov w9, #0x1360
  0xfffffe0009751a9c: ldr x8, [x19, #0xc30]
- 0xfffffe0009751aa0: mov w9, #0x12a3
+ 0xfffffe0009799358: mov w9, #0x12b0
  0xfffffe0009751aa8: ldr x8, [x19, #0xc30]
- 0xfffffe0009751aac: mov w9, #0x12dc
+ 0xfffffe0009799364: mov w9, #0x12e9
  0xfffffe0009751ad4: ldr x8, [x19, #0xc30]
- 0xfffffe0009751ad8: mov w9, #0x12b0
+ 0xfffffe0009799390: mov w9, #0x12bd
  ... (14 changed ops total, truncated)
```
##### `0xfffffe0009755a0c` → `0xfffffe000979d518` (416 → 416 instrs — refs: 'SMMU', 'DART', ' after shutdown')
```diff
  0xfffffe0009755bb8: mov w9, #0x4000
- 0xfffffe0009755bbc: mov w10, #0x1890
+ 0xfffffe000979d6c8: mov w10, #0x18a0
  0xfffffe0009755bf0: mov w9, #0x1
- 0xfffffe0009755bf4: mov w10, #0x1818
+ 0xfffffe000979d700: mov w10, #0x1828
  0xfffffe0009755c14: mov w9, #0x2
- 0xfffffe0009755c18: mov w10, #0x1820
+ 0xfffffe000979d724: mov w10, #0x1830
  0xfffffe0009755c38: mov w9, #0x4
- 0xfffffe0009755c3c: mov w10, #0x1828
+ 0xfffffe000979d748: mov w10, #0x1838
  0xfffffe0009755c5c: mov w8, #0x1
- 0xfffffe0009755c60: mov w10, #0x1830
+ 0xfffffe000979d76c: mov w10, #0x1840
  0xfffffe0009755d2c: add sp, sp, #0xc0
- 0xfffffe0009755d30: retabsppc 0xfffffe0009755a10
+ 0xfffffe000979d83c: retabsppc 0xfffffe000979d51c
  0xfffffe0009755d44: mov w8, #0x1
- 0xfffffe0009755d48: mov w10, #0x1838
+ 0xfffffe000979d854: mov w10, #0x1848
  0xfffffe0009755d64: ldrsw x16, [x17, x16, lsl #2]
- 0xfffffe0009755d68: adr x17, 0xfffffe0009755d68
+ 0xfffffe000979d874: adr x17, 0xfffffe000979d874
  0xfffffe0009755d78: mov w9, #0x20
- 0xfffffe0009755d7c: mov w10, #0x1840
+ 0xfffffe000979d888: mov w10, #0x1850
  0xfffffe0009755d90: mov w9, #0x2000
- 0xfffffe0009755d94: mov w10, #0x1888
+ 0xfffffe000979d8a0: mov w10, #0x1898
  0xfffffe0009755da8: mov w9, #0x800
- 0xfffffe0009755dac: mov w10, #0x1878
+ 0xfffffe000979d8b8: mov w10, #0x1888
  0xfffffe0009755dd4: mov w9, #0x100000
- 0xfffffe0009755dd8: mov w10, #0x18a8
+ 0xfffffe000979d8e4: mov w10, #0x18b8
  0xfffffe0009755dec: mov w9, #0x1000
- 0xfffffe0009755df0: mov w10, #0x1880
+ 0xfffffe000979d8fc: mov w10, #0x1890
  0xfffffe0009755e08: mov w9, #0x400
- 0xfffffe0009755e0c: mov w10, #0x1870
+ 0xfffffe000979d918: mov w10, #0x1880
  ... (14 changed ops total, truncated)
```
##### `0xfffffe000975b3c8` → `0xfffffe00097a2ed4` (230 → 230 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed', '/AppleT8110DART.cpp')
```diff
  0xfffffe000975b3d8: add x29, sp, #0x20
- 0xfffffe000975b3dc: mov w8, #0x1730
+ 0xfffffe00097a2ee8: mov w8, #0x1740
  0xfffffe000975b484: mov w14, #0x70
- 0xfffffe000975b488: ldr w16, [x0, #0x1728]
+ 0xfffffe00097a2f94: ldr w16, [x0, #0x1738]
  0xfffffe000975b4e8: mov x3, x9
- 0xfffffe000975b4ec: ldr w16, [x0, #0x1728]
+ 0xfffffe00097a2ff8: ldr w16, [x0, #0x1738]
  0xfffffe000975b548: mov x3, x9
- 0xfffffe000975b54c: ldr w16, [x0, #0x1728]
+ 0xfffffe00097a3058: ldr w16, [x0, #0x1738]
  0xfffffe000975b5a8: mov x3, x9
- 0xfffffe000975b5ac: ldr w16, [x0, #0x1728]
+ 0xfffffe00097a30b8: ldr w16, [x0, #0x1738]
  0xfffffe000975b608: mov x3, x9
- 0xfffffe000975b60c: ldr w16, [x0, #0x1728]
+ 0xfffffe00097a3118: ldr w16, [x0, #0x1738]
  0xfffffe000975b674: orr x4, x15, x14, lsl #4
- 0xfffffe000975b678: ldr w16, [x0, #0x1728]
+ 0xfffffe00097a3184: ldr w16, [x0, #0x1738]
  0xfffffe000975b6d8: add sp, sp, #0x30
- 0xfffffe000975b6dc: retabsppc 0xfffffe000975b3cc
+ 0xfffffe00097a31e8: retabsppc 0xfffffe00097a2ed8
  0xfffffe000975b6e0: ldr x8, [x0, #0xc30]
- 0xfffffe000975b6e4: mov w9, #0x4f0
+ 0xfffffe00097a31f0: mov w9, #0x4f3
  0xfffffe000975b704: ldr x8, [x0, #0xc30]
- 0xfffffe000975b708: mov w9, #0x4e9
+ 0xfffffe00097a3214: mov w9, #0x4ec
  0xfffffe000975b710: ldr x8, [x0, #0xc30]
- 0xfffffe000975b714: mov w9, #0x4ea
+ 0xfffffe00097a3220: mov w9, #0x4ed
  0xfffffe000975b71c: ldr x8, [x0, #0xc30]
- 0xfffffe000975b720: mov w9, #0x4eb
+ 0xfffffe00097a322c: mov w9, #0x4ee
  0xfffffe000975b728: ldr x8, [x0, #0xc30]
- 0xfffffe000975b72c: mov w9, #0x4ec
+ 0xfffffe00097a3238: mov w9, #0x4ef
  0xfffffe000975b734: ldr x8, [x0, #0xc30]
- 0xfffffe000975b738: mov w9, #0x4ed
+ 0xfffffe00097a3244: mov w9, #0x4f0
  ... (14 changed ops total, truncated)
```
##### `0xfffffe0009751b60` → `0xfffffe0009799418` (128 → 128 instrs — refs: 'clock-protection-slice-index', 'dart-ungang-shared-ps', '/AppleT8110DART.cpp')
```diff
  0xfffffe0009751b7c: movi.2d v0, #0000000000000000
+ 0xfffffe0009799438: str q0, [x0, #0x17f0]
  0xfffffe0009751b84: str q0, [x0, #0x17d0]
- 0xfffffe0009751b88: str q0, [x0, #0x17c0]
  0xfffffe0009751b98: mov x19, x0
- 0xfffffe0009751b9c: ldr w8, [x0, #0x17b0]
+ 0xfffffe0009799454: ldr w8, [x0, #0x17c0]
  0xfffffe0009751c10: ldr w9, [x19, #0x14d8]
- 0xfffffe0009751c14: ldr w10, [x19, #0x17b0]
+ 0xfffffe00097994cc: ldr w10, [x19, #0x17c0]
  0xfffffe0009751c40: blraa x8, x16
- 0xfffffe0009751c44: ldr w14, [x19, #0x17b0]
+ 0xfffffe00097994fc: ldr w14, [x19, #0x17c0]
  0xfffffe0009751cb0: b.ne 0xfffffe0009751c7c
- 0xfffffe0009751cb4: ldr w14, [x19, #0x17b0]
+ 0xfffffe000979956c: ldr w14, [x19, #0x17c0]
  0xfffffe0009751d20: add sp, sp, #0x50
- 0xfffffe0009751d24: retabsppc 0xfffffe0009751b64
+ 0xfffffe00097995dc: retabsppc 0xfffffe000979941c
  0xfffffe0009751d28: ldr x8, [x19, #0xc30]
- 0xfffffe0009751d2c: mov w9, #0x14e7
+ 0xfffffe00097995e4: mov w9, #0x14f4
  0xfffffe0009751d54: ldr x8, [x19, #0xc30]
- 0xfffffe0009751d58: mov w9, #0x14dd
+ 0xfffffe0009799610: mov w9, #0x14ea
```
##### `0xfffffe0009753a88` → `0xfffffe000979b554` (177 → 177 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0009753ca4: add sp, sp, #0xa0
- 0xfffffe0009753ca8: retabsppc 0xfffffe0009753a8c
+ 0xfffffe000979b774: retabsppc 0xfffffe000979b558
  0xfffffe0009753cac: ldr x8, [x19, #0xc30]
- 0xfffffe0009753cb0: mov w9, #0x3d1
+ 0xfffffe000979b77c: mov w9, #0x3e6
  0xfffffe0009753cb8: ldr x8, [x19, #0xc30]
- 0xfffffe0009753cbc: mov w9, #0x3cc
+ 0xfffffe000979b788: mov w9, #0x3e1
  0xfffffe0009753cc4: ldr x8, [x19, #0xc30]
- 0xfffffe0009753cc8: mov w9, #0x3d0
+ 0xfffffe000979b794: mov w9, #0x3e5
  0xfffffe0009753cd0: ldr x8, [x19, #0xc30]
- 0xfffffe0009753cd4: mov w9, #0x3d5
+ 0xfffffe000979b7a0: mov w9, #0x3ea
  0xfffffe0009753cec: ldr x8, [x19, #0xc30]
- 0xfffffe0009753cf0: mov w9, #0x3fa
+ 0xfffffe000979b7bc: mov w9, #0x40f
  0xfffffe0009753d10: ldr x8, [x19, #0xc30]
- 0xfffffe0009753d14: mov w9, #0x3ff
+ 0xfffffe000979b7e0: mov w9, #0x414
  0xfffffe0009753d34: ldr x8, [x19, #0xc30]
- 0xfffffe0009753d38: mov w9, #0x3ef
+ 0xfffffe000979b804: mov w9, #0x404
  0xfffffe0009753d40: ldr x8, [x19, #0xc30]
- 0xfffffe0009753d44: mov w9, #0x3f3
+ 0xfffffe000979b810: mov w9, #0x408
```
##### `0xfffffe00097574bc` → `0xfffffe000979efc8` (339 → 339 instrs — refs: 'AppleT8110DART.cpp', 'no ', '"%s (%p): Secondary exception DART instance %u %sSID %d" @%s')
```diff
  0xfffffe0009757618: ldr x8, [x19, #0xc30]
- 0xfffffe000975761c: mov w9, #0xade
+ 0xfffffe000979f128: mov w9, #0xaf3
  0xfffffe00097578f8: add sp, sp, #0x150
- 0xfffffe00097578fc: retabsppc 0xfffffe00097574c0
+ 0xfffffe000979f408: retabsppc 0xfffffe000979efcc
  0xfffffe0009757900: ldr x8, [x19, #0xc30]
- 0xfffffe0009757904: mov w9, #0xabc
+ 0xfffffe000979f410: mov w9, #0xad1
  0xfffffe000975790c: ldr x8, [x19, #0xc30]
- 0xfffffe0009757910: mov w9, #0xabd
+ 0xfffffe000979f41c: mov w9, #0xad2
  0xfffffe0009757918: ldr x8, [x19, #0xc30]
- 0xfffffe000975791c: mov w9, #0xabe
+ 0xfffffe000979f428: mov w9, #0xad3
  0xfffffe0009757924: ldr x8, [x19, #0xc30]
- 0xfffffe0009757928: mov w9, #0xabf
+ 0xfffffe000979f434: mov w9, #0xad4
  0xfffffe000975794c: ldr x8, [x19, #0xc30]
- 0xfffffe0009757950: mov w9, #0xae1
+ 0xfffffe000979f45c: mov w9, #0xaf6
  0xfffffe0009757970: ldr x8, [x19, #0xc30]
- 0xfffffe0009757974: mov w9, #0xb02
+ 0xfffffe000979f480: mov w9, #0xb17
  0xfffffe00097579c8: ldr x8, [x28]
- 0xfffffe00097579cc: mov w9, #0xb2c
+ 0xfffffe000979f4d8: mov w9, #0xb41
```
##### `0xfffffe00097533c8` → `0xfffffe000979ae94` (154 → 154 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe00097534cc: b.lo 0xfffffe00097534b4
- 0xfffffe00097534d0: ldr w8, [x19, #0x16a4]
+ 0xfffffe000979af9c: ldr w8, [x19, #0x16b0]
  0xfffffe00097534e8: add w20, w20, #0x1
- 0xfffffe00097534ec: ldr w8, [x19, #0x16a4]
+ 0xfffffe000979afb8: ldr w8, [x19, #0x16b0]
  0xfffffe00097534f4: b.lo 0xfffffe00097534dc
- 0xfffffe00097534f8: ldr w8, [x19, #0x1728]
+ 0xfffffe000979afc4: ldr w8, [x19, #0x1738]
  0xfffffe0009753510: add w20, w20, #0x1
- 0xfffffe0009753514: ldr w8, [x19, #0x1728]
+ 0xfffffe000979afe0: ldr w8, [x19, #0x1738]
  0xfffffe00097535f8: add sp, sp, #0x50
- 0xfffffe00097535fc: retabsppc 0xfffffe00097533cc
+ 0xfffffe000979b0c8: retabsppc 0xfffffe000979ae98
  0xfffffe0009753600: ldr x8, [x19, #0xc30]
- 0xfffffe0009753604: mov w9, #0xcaf
+ 0xfffffe000979b0d0: mov w9, #0xcc4
  0xfffffe0009753624: ldr x8, [x19, #0xc30]
- 0xfffffe0009753628: mov w9, #0xc98
+ 0xfffffe000979b0f4: mov w9, #0xcad
```
##### `0xfffffe0009753d4c` → `0xfffffe000979b818` (189 → 189 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffe0009753f40: add sp, sp, #0xd0
- 0xfffffe0009753f44: retabsppc 0xfffffe0009753d50
+ 0xfffffe000979ba10: retabsppc 0xfffffe000979b81c
  0xfffffe0009753f48: ldr x8, [x19, #0xc30]
- 0xfffffe0009753f4c: mov w9, #0x40e
+ 0xfffffe000979ba18: mov w9, #0x423
  0xfffffe0009753f7c: ldr x8, [x19, #0xc30]
- 0xfffffe0009753f80: mov w9, #0x439
+ 0xfffffe000979ba4c: mov w9, #0x44e
  0xfffffe0009753fa4: ldr x8, [x19, #0xc30]
- 0xfffffe0009753fa8: mov w9, #0x45d
+ 0xfffffe000979ba74: mov w9, #0x472
  0xfffffe0009753fc8: ldr x8, [x19, #0xc30]
- 0xfffffe0009753fcc: mov w9, #0x424
+ 0xfffffe000979ba98: mov w9, #0x439
  0xfffffe0009753ffc: ldr x8, [x19, #0xc30]
- 0xfffffe0009754000: mov w9, #0x434
+ 0xfffffe000979bacc: mov w9, #0x449
  0xfffffe0009754010: add x9, x9, #0x9e1
- 0xfffffe0009754014: mov w10, #0x445
+ 0xfffffe000979bae0: mov w10, #0x45a
```
##### `0xfffffe0009754b98` → `0xfffffe000979c6a4` (216 → 216 instrs — refs: 'AppleT8110DART.cpp', '"%s (%p): Segment table changed: md %p page %#x segmentRefs[', '/AppleT8110DART.cpp')
```diff
  0xfffffe0009754cd8: add sp, sp, #0xc0
- 0xfffffe0009754cdc: retabsppc 0xfffffe0009754b9c
+ 0xfffffe000979c7e8: retabsppc 0xfffffe000979c6a8
  0xfffffe0009754e24: ldr x8, [x19, #0xc30]
- 0xfffffe0009754e28: mov w9, #0x62d
+ 0xfffffe000979c934: mov w9, #0x642
  0xfffffe0009754e30: ldr x8, [x19, #0xc30]
- 0xfffffe0009754e34: mov w9, #0x667
+ 0xfffffe000979c940: mov w9, #0x67c
  0xfffffe0009754e3c: ldr x8, [x19, #0xc30]
- 0xfffffe0009754e40: mov w9, #0x62f
+ 0xfffffe000979c94c: mov w9, #0x644
  0xfffffe0009754e64: ldr x9, [x12]
- 0xfffffe0009754e68: mov w11, #0x673
+ 0xfffffe000979c974: mov w11, #0x688
  0xfffffe0009754e98: ldr x8, [x19, #0xc30]
- 0xfffffe0009754e9c: mov w9, #0x655
+ 0xfffffe000979c9a8: mov w9, #0x66a
  0xfffffe0009754ec8: ldr x10, [x11]
- 0xfffffe0009754ecc: mov w12, #0x65b
+ 0xfffffe000979c9d8: mov w12, #0x670
```
##### `0xfffffe0009751088` → `0xfffffe0009798940` (95 → 95 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe00097510c8: mov x8, #0x0
- 0xfffffe00097510cc: mov w9, #0x16a8
+ 0xfffffe0009798984: mov w9, #0x16b8
  0xfffffe0009751108: bl 0xfffffe000975d7f8
- 0xfffffe000975110c: mov w8, #0x16a8
+ 0xfffffe00097989c4: mov w8, #0x16b8
  0xfffffe00097511c0: add sp, sp, #0x60
- 0xfffffe00097511c4: retabsppc 0xfffffe000975108c
+ 0xfffffe0009798a7c: retabsppc 0xfffffe0009798944
  0xfffffe00097511c8: ldr x8, [x20, #0xc30]
- 0xfffffe00097511cc: mov w9, #0x142e
+ 0xfffffe0009798a84: mov w9, #0x143b
  0xfffffe00097511ec: ldr x8, [x20, #0xc30]
- 0xfffffe00097511f0: mov w9, #0x142a
+ 0xfffffe0009798aa8: mov w9, #0x1437
  0xfffffe00097511f8: ldr x8, [x20, #0xc30]
- 0xfffffe00097511fc: mov w9, #0x1435
+ 0xfffffe0009798ab4: mov w9, #0x1442
```
##### `0xfffffe0009752e1c` → `0xfffffe000979a8e8` (109 → 109 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffe0009752f58: add sp, sp, #0x60
- 0xfffffe0009752f5c: retabsppc 0xfffffe0009752e20
+ 0xfffffe000979aa28: retabsppc 0xfffffe000979a8ec
  0xfffffe0009752f60: ldr x8, [x19, #0xc30]
- 0xfffffe0009752f64: mov w9, #0x270
+ 0xfffffe000979aa30: mov w9, #0x285
  0xfffffe0009752f6c: ldr x8, [x19, #0xc30]
- 0xfffffe0009752f70: mov w9, #0x279
+ 0xfffffe000979aa3c: mov w9, #0x28e
  0xfffffe0009752f78: ldr x8, [x19, #0xc30]
- 0xfffffe0009752f7c: mov w9, #0x27a
+ 0xfffffe000979aa48: mov w9, #0x28f
  0xfffffe0009752f84: ldr x8, [x19, #0xc30]
- 0xfffffe0009752f88: mov w9, #0x27b
+ 0xfffffe000979aa54: mov w9, #0x290
  0xfffffe0009752fa8: ldr x8, [x19, #0xc30]
- 0xfffffe0009752fac: mov w9, #0x26c
+ 0xfffffe000979aa78: mov w9, #0x281
```
##### `0xfffffe00097537e4` → `0xfffffe000979b2b0` (144 → 144 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe00097539a0: add sp, sp, #0x90
- 0xfffffe00097539a4: retabsppc 0xfffffe00097537e8
+ 0xfffffe000979b470: retabsppc 0xfffffe000979b2b4
  0xfffffe00097539a8: ldr x8, [x19, #0xc30]
- 0xfffffe00097539ac: mov w9, #0x391
+ 0xfffffe000979b478: mov w9, #0x3a6
  0xfffffe00097539c4: ldr x8, [x19, #0xc30]
- 0xfffffe00097539c8: mov w9, #0x3b6
+ 0xfffffe000979b494: mov w9, #0x3cb
  0xfffffe00097539e8: ldr x8, [x19, #0xc30]
- 0xfffffe00097539ec: mov w9, #0x3bb
+ 0xfffffe000979b4b8: mov w9, #0x3d0
  0xfffffe0009753a0c: ldr x8, [x19, #0xc30]
- 0xfffffe0009753a10: mov w9, #0x3ab
+ 0xfffffe000979b4dc: mov w9, #0x3c0
  0xfffffe0009753a18: ldr x8, [x19, #0xc30]
- 0xfffffe0009753a1c: mov w9, #0x3af
+ 0xfffffe000979b4e8: mov w9, #0x3c4
```
##### `0xfffffe0009757ea8` → `0xfffffe000979f9b4` (47 → 47 instrs)
```diff
  0xfffffe0009757ee4: b.lo 0xfffffe0009757ecc
- 0xfffffe0009757ee8: ldr w8, [x19, #0x16a4]
+ 0xfffffe000979f9f4: ldr w8, [x19, #0x16b0]
  0xfffffe0009757ef0: mov x20, #0x0
- 0xfffffe0009757ef4: mov w9, #0x16a8
+ 0xfffffe000979fa00: mov w9, #0x16b8
  0xfffffe0009757f14: str w0, [x22]
- 0xfffffe0009757f18: ldr w8, [x19, #0x16a4]
+ 0xfffffe000979fa24: ldr w8, [x19, #0x16b0]
  0xfffffe0009757f24: b.lo 0xfffffe0009757efc
- 0xfffffe0009757f28: ldr w8, [x19, #0x1728]
+ 0xfffffe000979fa34: ldr w8, [x19, #0x1738]
  0xfffffe0009757f40: add w20, w20, #0x1
- 0xfffffe0009757f44: ldr w8, [x19, #0x1728]
+ 0xfffffe000979fa50: ldr w8, [x19, #0x1738]
  0xfffffe0009757f58: ldp x22, x21, [sp], #0x30
- 0xfffffe0009757f5c: autibsppc 0xfffffe0009757ea8
+ 0xfffffe000979fa68: autibsppc 0xfffffe000979f9b4
```
##### `0xfffffe0009758920` → `0xfffffe00097a042c` (2709 → 2709 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009758978: ldr x23, [x10]
- 0xfffffe000975897c: ldr w10, [x0, #0x16a4]
+ 0xfffffe00097a0488: ldr w10, [x0, #0x16b0]
  0xfffffe0009758984: mov x8, #0x0
- 0xfffffe0009758988: mov w9, #0x16a8
+ 0xfffffe00097a0494: mov w9, #0x16b8
  0xfffffe000975a454: add sp, sp, #0x90
- 0xfffffe000975a458: retabsppc 0xfffffe0009758924
+ 0xfffffe00097a1f64: retabsppc 0xfffffe00097a0430
  0xfffffe000975b338: ldr x8, [x19, #0xc30]
- 0xfffffe000975b33c: mov w9, #0x390
+ 0xfffffe00097a2e48: mov w9, #0x393
  0xfffffe000975b344: ldr x8, [x19, #0xc30]
- 0xfffffe000975b348: mov w9, #0x3a2
+ 0xfffffe00097a2e54: mov w9, #0x3a5
  0xfffffe000975b350: ldr x8, [x19, #0xc30]
- 0xfffffe000975b354: mov w9, #0x39c
+ 0xfffffe00097a2e60: mov w9, #0x39f
```
##### `0xfffffe000975bd6c` → `0xfffffe00097a38f0` (140 → 140 instrs — refs: 'still', 'not', '_gapfAssertState')
```diff
  0xfffffe000975bda0: mov x19, x0
- 0xfffffe000975bda4: ldr w8, [x0, #0x17b0]
+ 0xfffffe00097a3928: ldr w8, [x0, #0x17c0]
  0xfffffe000975bdc4: add x25, x19, x9
- 0xfffffe000975bdc8: mov w9, #0x17c0
+ 0xfffffe00097a394c: mov w9, #0x17d0
  0xfffffe000975bef4: b.lo 0xfffffe000975be14
- 0xfffffe000975bef8: ldr w8, [x19, #0x17b0]
+ 0xfffffe00097a3a7c: ldr w8, [x19, #0x17c0]
  0xfffffe000975bf20: add sp, sp, #0xc0
- 0xfffffe000975bf24: retabsppc 0xfffffe000975bd70
+ 0xfffffe00097a3aa8: retabsppc 0xfffffe00097a38f4
  0xfffffe000975bf28: ldr x8, [x19, #0xc30]
- 0xfffffe000975bf2c: mov w9, #0x50d
+ 0xfffffe00097a3ab0: mov w9, #0x514
  0xfffffe000975bf6c: blraa x8, x16
- 0xfffffe000975bf70: mov w8, #0x153c
+ 0xfffffe00097a3af4: mov w8, #0x1584
```
##### `0xfffffe000975c49c` → `0xfffffe00097a4020` (110 → 110 instrs — refs: 'AppleT8110DART.cpp', '"%s (%p): Instance %d SID %d TTBR (0x%08x) is not valid" @%s', '"%s (%p): Instance %d SID %d TTBR (0x%08x) PA 0x%016llx != e')
```diff
  0xfffffe000975c590: add sp, sp, #0x90
- 0xfffffe000975c594: retabsppc 0xfffffe000975c4a0
+ 0xfffffe00097a4118: retabsppc 0xfffffe00097a4024
  0xfffffe000975c598: ldr x8, [x19, #0xc30]
- 0xfffffe000975c59c: mov w9, #0xdbe
+ 0xfffffe00097a4120: mov w9, #0xdcb
  0xfffffe000975c5cc: ldr x10, [x10, #0x18]
- 0xfffffe000975c5d0: mov w11, #0xdc5
+ 0xfffffe00097a4154: mov w11, #0xdd2
  0xfffffe000975c5fc: ldr x8, [x19, #0xc30]
- 0xfffffe000975c600: mov w9, #0xdb5
+ 0xfffffe00097a4184: mov w9, #0xdc2
  0xfffffe000975c624: ldr x8, [x19, #0xc30]
- 0xfffffe000975c628: mov w9, #0xda3
+ 0xfffffe00097a41ac: mov w9, #0xdb0
  0xfffffe000975c630: ldr x8, [x19, #0xc30]
- 0xfffffe000975c634: mov w9, #0xda4
+ 0xfffffe00097a41b8: mov w9, #0xdb1
```
##### `0xfffffe0009751d60` → `0xfffffe0009799618` (72 → 72 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009751dac: bl 0xfffffe000975d7f8
- 0xfffffe0009751db0: mov w8, #0x17c0
+ 0xfffffe0009799668: mov w8, #0x17d0
  0xfffffe0009751e3c: add sp, sp, #0x50
- 0xfffffe0009751e40: retabsppc 0xfffffe0009751d64
+ 0xfffffe00097996f8: retabsppc 0xfffffe000979961c
  0xfffffe0009751e44: ldr x8, [x19, #0xc30]
- 0xfffffe0009751e48: mov w9, #0x1501
+ 0xfffffe0009799700: mov w9, #0x1549
  0xfffffe0009751e50: ldr x8, [x19, #0xc30]
- 0xfffffe0009751e54: mov w9, #0x1506
+ 0xfffffe000979970c: mov w9, #0x154e
  0xfffffe0009751e5c: ldr x8, [x19, #0xc30]
- 0xfffffe0009751e60: mov w9, #0x150c
+ 0xfffffe0009799718: mov w9, #0x1554
```
##### `0xfffffe00097528ec` → `0xfffffe000979a3b8` (74 → 74 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe00097529c4: add sp, sp, #0x60
- 0xfffffe00097529c8: retabsppc 0xfffffe00097528f0
+ 0xfffffe000979a494: retabsppc 0xfffffe000979a3bc
  0xfffffe00097529cc: ldr x8, [x19, #0xc30]
- 0xfffffe00097529d0: mov w9, #0x23f
+ 0xfffffe000979a49c: mov w9, #0x254
  0xfffffe00097529d8: ldr x8, [x19, #0xc30]
- 0xfffffe00097529dc: mov w9, #0x241
+ 0xfffffe000979a4a8: mov w9, #0x256
  0xfffffe00097529e4: ldr x8, [x19, #0xc30]
- 0xfffffe00097529e8: mov w9, #0x240
+ 0xfffffe000979a4b4: mov w9, #0x255
  0xfffffe00097529f0: ldr x8, [x19, #0xc30]
- 0xfffffe00097529f4: mov w9, #0x242
+ 0xfffffe000979a4c0: mov w9, #0x257
```
##### `0xfffffe0009752fd0` → `0xfffffe000979aa9c` (140 → 140 instrs — refs: 'AppleT8110DART.cpp', '"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d', '/AppleT8110DART.cpp')
```diff
  0xfffffe0009753098: ldr x8, [x19, #0xc30]
- 0xfffffe000975309c: mov w9, #0x29b
+ 0xfffffe000979ab68: mov w9, #0x2b0
  0xfffffe00097531a0: add sp, sp, #0x60
- 0xfffffe00097531a4: retabsppc 0xfffffe0009752fd4
+ 0xfffffe000979ac70: retabsppc 0xfffffe000979aaa0
  0xfffffe00097531a8: ldr x8, [x19, #0xc30]
- 0xfffffe00097531ac: mov w9, #0x289
+ 0xfffffe000979ac78: mov w9, #0x29e
  0xfffffe00097531cc: ldr x8, [x19, #0xc30]
- 0xfffffe00097531d0: mov w9, #0x28f
+ 0xfffffe000979ac9c: mov w9, #0x2a4
  0xfffffe00097531f4: ldr x8, [x19, #0xc30]
- 0xfffffe00097531f8: mov w9, #0x2a8
+ 0xfffffe000979acc4: mov w9, #0x2bd
```
##### `0xfffffe0009754040` → `0xfffffe000979bb0c` (110 → 110 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0009754180: add sp, sp, #0x60
- 0xfffffe0009754184: retabsppc 0xfffffe0009754044
+ 0xfffffe000979bc50: retabsppc 0xfffffe000979bb10
  0xfffffe0009754188: ldr x8, [x19, #0xc30]
- 0xfffffe000975418c: mov w9, #0x469
+ 0xfffffe000979bc58: mov w9, #0x47e
  0xfffffe00097541bc: ldr x8, [x19, #0xc30]
- 0xfffffe00097541c0: mov w9, #0x489
+ 0xfffffe000979bc8c: mov w9, #0x49e
  0xfffffe00097541e0: ldr x8, [x19, #0xc30]
- 0xfffffe00097541e4: mov w9, #0x47b
+ 0xfffffe000979bcb0: mov w9, #0x490
  0xfffffe00097541ec: ldr x8, [x19, #0xc30]
- 0xfffffe00097541f0: mov w9, #0x47f
+ 0xfffffe000979bcbc: mov w9, #0x494
```
##### `0xfffffe00097554cc` → `0xfffffe000979cfd8` (336 → 336 instrs — refs: 'write', 'read', ' after shutdown')
```diff
  0xfffffe0009755864: ldp x28, x27, [sp], #0x60
- 0xfffffe0009755868: retabsppc 0xfffffe00097554d0
+ 0xfffffe000979d374: retabsppc 0xfffffe000979cfdc
  0xfffffe0009755964: ldr x8, [x19, #0xc30]
- 0xfffffe0009755968: mov w9, #0x860
+ 0xfffffe000979d474: mov w9, #0x875
  0xfffffe0009755974: ldr x8, [x19, #0xc30]
- 0xfffffe0009755978: mov w9, #0x8df
+ 0xfffffe000979d484: mov w9, #0x8f4
  0xfffffe0009755994: bl 0xfffffe000975d878
- 0xfffffe0009755998: mov w8, #0x8d9
+ 0xfffffe000979d4a4: mov w8, #0x8ee
  0xfffffe00097559cc: ldp w15, w16, [sp, #0xb8]
- 0xfffffe00097559d0: mov w17, #0x8d4
+ 0xfffffe000979d4dc: mov w17, #0x8e9
```
##### `0xfffffe0009750db4` → `0xfffffe000979866c` (152 → 152 instrs — refs: 'dart-tunables-instance-%d', '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009750fcc: add sp, sp, #0x90
- 0xfffffe0009750fd0: retabsppc 0xfffffe0009750db8
+ 0xfffffe0009798888: retabsppc 0xfffffe0009798670
  0xfffffe0009750fd4: ldr x8, [x19, #0xc30]
- 0xfffffe0009750fd8: mov w9, #0x1055
+ 0xfffffe0009798890: mov w9, #0x1062
  0xfffffe0009750fe0: ldr x8, [x19, #0xc30]
- 0xfffffe0009750fe4: mov w9, #0x105b
+ 0xfffffe000979889c: mov w9, #0x1068
  0xfffffe0009750ff0: ldr x8, [x19, #0xc30]
- 0xfffffe0009750ff4: mov w9, #0x1069
+ 0xfffffe00097988ac: mov w9, #0x1076
```
##### `0xfffffe0009752a14` → `0xfffffe000979a4e0` (168 → 168 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009752c70: add sp, sp, #0x60
- 0xfffffe0009752c74: retabsppc 0xfffffe0009752a18
+ 0xfffffe000979a740: retabsppc 0xfffffe000979a4e4
  0xfffffe0009752c78: ldr x8, [x20, #0xc30]
- 0xfffffe0009752c7c: mov w9, #0x2d0
+ 0xfffffe000979a748: mov w9, #0x2e5
  0xfffffe0009752c84: ldr x8, [x20, #0xc30]
- 0xfffffe0009752c88: mov w9, #0x2e6
+ 0xfffffe000979a754: mov w9, #0x2fb
  0xfffffe0009752c90: ldr x8, [x20, #0xc30]
- 0xfffffe0009752c94: mov w9, #0x2d7
+ 0xfffffe000979a760: mov w9, #0x2ec
```
##### `0xfffffe0009755044` → `0xfffffe000979cb50` (290 → 290 instrs — refs: 'SMMU', 'DART', ' after shutdown')
```diff
  0xfffffe000975522c: add sp, sp, #0xd0
- 0xfffffe0009755230: retabsppc 0xfffffe0009755048
+ 0xfffffe000979cd3c: retabsppc 0xfffffe000979cb54
  0xfffffe0009755408: ldr w9, [x22, #0x10]
- 0xfffffe000975540c: mov w10, #0x6f6
+ 0xfffffe000979cf18: mov w10, #0x70b
  0xfffffe0009755444: ldr x8, [x19, #0xc30]
- 0xfffffe0009755448: mov w9, #0x71e
+ 0xfffffe000979cf54: mov w9, #0x733
  0xfffffe0009755490: ldr w9, [x22, #0x10]
- 0xfffffe0009755494: mov w10, #0x750
+ 0xfffffe000979cfa0: mov w10, #0x765
```
##### `0xfffffe0009758020` → `0xfffffe000979fb2c` (44 → 44 instrs)
```diff
  0xfffffe0009758084: b.ne 0xfffffe00097580bc
- 0xfffffe0009758088: ldr w8, [x19, #0x16a4]
+ 0xfffffe000979fb94: ldr w8, [x19, #0x16b0]
  0xfffffe00097580a0: add w20, w20, #0x1
- 0xfffffe00097580a4: ldr w8, [x19, #0x16a4]
+ 0xfffffe000979fbb0: ldr w8, [x19, #0x16b0]
  0xfffffe00097580b4: ldp x20, x19, [sp], #0x20
- 0xfffffe00097580b8: retabsppc 0xfffffe0009758024
+ 0xfffffe000979fbc4: retabsppc 0xfffffe000979fb30
  0xfffffe00097580c4: ldp x20, x19, [sp], #0x20
- 0xfffffe00097580c8: autibsppc 0xfffffe0009758024
+ 0xfffffe000979fbd4: autibsppc 0xfffffe000979fb30
```
##### `0xfffffe00097584e4` → `0xfffffe000979fff0` (105 → 105 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed', '/AppleT8110DART.cpp')
```diff
  0xfffffe0009758508: add x29, sp, #0x70
- 0xfffffe000975850c: mov w8, #0x16a8
+ 0xfffffe00097a0018: mov w8, #0x16b8
  0xfffffe0009758648: add sp, sp, #0x80
- 0xfffffe000975864c: retabsppc 0xfffffe00097584e8
+ 0xfffffe00097a0158: retabsppc 0xfffffe000979fff4
  0xfffffe0009758650: ldr x8, [x19, #0xc30]
- 0xfffffe0009758654: mov w9, #0x4c8
+ 0xfffffe00097a0160: mov w9, #0x4cb
  0xfffffe0009758674: ldr x8, [x19, #0xc30]
- 0xfffffe0009758678: mov w9, #0x148c
+ 0xfffffe00097a0184: mov w9, #0x1499
```
##### `0xfffffe000975b760` → `0xfffffe00097a326c` (101 → 101 instrs — refs: 'AppleT8110DART.cpp', '"%s[%d]: full bypass mode not supported and bypass-%d proper', '"%s[%d]: page size is incorrectly configured: config %#x act')
```diff
  0xfffffe000975b864: add sp, sp, #0x60
- 0xfffffe000975b868: retabsppc 0xfffffe000975b764
+ 0xfffffe00097a3374: retabsppc 0xfffffe00097a3270
  0xfffffe000975b86c: ldr x8, [x20, #0xc30]
- 0xfffffe000975b870: mov w9, #0x1091
+ 0xfffffe00097a337c: mov w9, #0x109e
  0xfffffe000975b8a0: ldr w10, [x20, #0x9a4]
- 0xfffffe000975b8a4: mov w11, #0x107e
+ 0xfffffe00097a33b0: mov w11, #0x108b
  0xfffffe000975b8d0: add x9, x9, #0x9e1
- 0xfffffe000975b8d4: mov w10, #0x1086
+ 0xfffffe00097a33e0: mov w10, #0x1093
```
##### `0xfffffe000975b8f4` → `0xfffffe00097a3400` (112 → 112 instrs — refs: '_dartInitializeStateCapture', 'AppleT8110DART', '(%s) %s::%s: DART state capture %p\n')
```diff
  0xfffffe000975ba70: add sp, sp, #0x50
- 0xfffffe000975ba74: retabsppc 0xfffffe000975b8f8
+ 0xfffffe00097a3580: retabsppc 0xfffffe00097a3404
  0xfffffe000975ba78: ldr x8, [x19, #0xc30]
- 0xfffffe000975ba7c: mov w9, #0x119e
+ 0xfffffe00097a3588: mov w9, #0x11ab
  0xfffffe000975ba84: ldr x8, [x19, #0xc30]
- 0xfffffe000975ba88: mov w9, #0x11a6
+ 0xfffffe00097a3594: mov w9, #0x11b3
  0xfffffe000975ba90: ldr x8, [x19, #0xc30]
- 0xfffffe000975ba94: mov w9, #0x11ab
+ 0xfffffe00097a35a0: mov w9, #0x11b8
```
##### `0xfffffe000975bab4` → `0xfffffe00097a35c0` (124 → 124 instrs — refs: '_smmuInitializeStateCapture', 'AppleT8110DART', '(%s) %s::%s: SMMU state capture %p\n')
```diff
  0xfffffe000975bad8: mov x19, x0
- 0xfffffe000975badc: mov w8, #0x16a8
+ 0xfffffe00097a35e8: mov w8, #0x16b8
  0xfffffe000975bc58: add sp, sp, #0x50
- 0xfffffe000975bc5c: retabsppc 0xfffffe000975bab8
+ 0xfffffe00097a3768: retabsppc 0xfffffe00097a35c4
  0xfffffe000975bc74: ldr x8, [x19, #0xc30]
- 0xfffffe000975bc78: mov w9, #0x1443
+ 0xfffffe00097a3784: mov w9, #0x1450
  0xfffffe000975bc80: ldr x8, [x19, #0xc30]
- 0xfffffe000975bc84: mov w9, #0x1463
+ 0xfffffe00097a3790: mov w9, #0x1470
```
##### `0xfffffe0009752554` → `0xfffffe000979a020` (85 → 85 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009752670: add sp, sp, #0x50
- 0xfffffe0009752674: retabsppc 0xfffffe0009752558
+ 0xfffffe000979a140: retabsppc 0xfffffe000979a024
  0xfffffe0009752678: ldr x8, [x21, #0xc30]
- 0xfffffe000975267c: mov w9, #0x1d1
+ 0xfffffe000979a148: mov w9, #0x1e6
  0xfffffe000975269c: ldr x8, [x21, #0xc30]
- 0xfffffe00097526a0: mov w9, #0x1e4
+ 0xfffffe000979a16c: mov w9, #0x1f9
```
##### `0xfffffe0009752cb4` → `0xfffffe000979a780` (90 → 90 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009752de4: add sp, sp, #0x50
- 0xfffffe0009752de8: retabsppc 0xfffffe0009752cb8
+ 0xfffffe000979a8b4: retabsppc 0xfffffe000979a784
  0xfffffe0009752dec: ldr x8, [x19, #0xc30]
- 0xfffffe0009752df0: mov w9, #0x325
+ 0xfffffe000979a8bc: mov w9, #0x33a
  0xfffffe0009752df8: ldr x8, [x19, #0xc30]
- 0xfffffe0009752dfc: mov w9, #0x359
+ 0xfffffe000979a8c8: mov w9, #0x36e
```
##### `0xfffffe0009753200` → `0xfffffe000979accc` (43 → 43 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffe000975325c: add sp, sp, #0x30
- 0xfffffe0009753260: retabsppc 0xfffffe0009753204
+ 0xfffffe000979ad2c: retabsppc 0xfffffe000979acd0
  0xfffffe0009753264: ldr x8, [x0, #0xc30]
- 0xfffffe0009753268: mov w9, #0x10a8
+ 0xfffffe000979ad34: mov w9, #0x10b5
  0xfffffe0009753288: ldr x9, [x0, #0xc30]
- 0xfffffe000975328c: mov w10, #0x10c9
+ 0xfffffe000979ad58: mov w10, #0x10d6
```
##### `0xfffffe0009754444` → `0xfffffe000979bf10` (261 → 261 instrs — refs: '_interruptAction', 'AppleT8110DART', '(%s) %s::%s: DART interrupt while dirty shutdown is in progr')
```diff
  0xfffffe0009754814: add sp, sp, #0xa0
- 0xfffffe0009754818: retabsppc 0xfffffe0009754448
+ 0xfffffe000979c2e4: retabsppc 0xfffffe000979bf14
  0xfffffe000975481c: ldr x8, [x19, #0xc30]
- 0xfffffe0009754820: mov w9, #0xc00
+ 0xfffffe000979c2ec: mov w9, #0xc15
  0xfffffe000975484c: ldr x8, [x19, #0xc30]
- 0xfffffe0009754850: mov w9, #0xc29
+ 0xfffffe000979c31c: mov w9, #0xc3e
```
</details>

#### Added Functions (3)

| New VA | Instrs | Referenced Strings |
| :--- | ---: | :--- |
| `0xfffffe0009799738` | `117` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097a3878` | `15` | — |
| `0xfffffe00097a38b4` | `15` | — |

## `com.apple.driver.AudioSharedDARTMapperProxy` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe0007d9a050` → `0xfffffe0007da8440`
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
| `0xfffffe000a950a30` | `0xfffffe000a99b1a0` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a950a84` | `0xfffffe000a99b1f4` | `15 → 15` | `1` | — |
| `0xfffffe000a950ac0` | `0xfffffe000a99b230` | `15 → 15` | `1` | — |
| `0xfffffe000a950afc` | `0xfffffe000a99b26c` | `38 → 38` | `1` | — |
| `0xfffffe000a950b94` | `0xfffffe000a99b304` | `38 → 38` | `1` | — |
| `0xfffffe000a950c2c` | `0xfffffe000a99b39c` | `15 → 15` | `1` | — |
| `0xfffffe000a950c90` | `0xfffffe000a99b400` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a950cdc` | `0xfffffe000a99b44c` | `28 → 28` | `1` | — |
| `0xfffffe000a950d60` | `0xfffffe000a99b4d0` | `24 → 24` | `1` | — |
| `0xfffffe000a950dc0` | `0xfffffe000a99b530` | `24 → 24` | `1` | — |
| `0xfffffe000a950e20` | `0xfffffe000a99b590` | `156 → 156` | `1` | — |
| `0xfffffe000a951090` | `0xfffffe000a99b800` | `56 → 56` | `1` | — |
| `0xfffffe000a951170` | `0xfffffe000a99b8e0` | `106 → 106` | `1` | — |
| `0xfffffe000a951318` | `0xfffffe000a99ba88` | `21 → 21` | `1` | — |
| `0xfffffe000a951390` | `0xfffffe000a99bb00` | `21 → 21` | `1` | — |
| `0xfffffe000a9513e4` | `0xfffffe000a99bb54` | `18 → 18` | `1` | — |
| `0xfffffe000a95142c` | `0xfffffe000a99bb9c` | `15 → 15` | `1` | — |
| `0xfffffe000a951470` | `0xfffffe000a99bbe0` | `21 → 21` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a9514d4` | `0xfffffe000a99bc44` | `7 → 7` | `1` | `/Library/Caches/com.apple.xbs/569F7C41-9BF4-4F05-9823-3362627985…`, `/Library/Caches/com.apple.xbs/8C37E7D7-6EB8-4568-9206-649C9E633C…` |
| `0xfffffe000a951520` | `0xfffffe000a99bc90` | `51 → 51` | `1` | — |
| `0xfffffe000a9515ec` | `0xfffffe000a99bd5c` | `65 → 65` | `1` | — |
| `0xfffffe000a951adc` | `0xfffffe000a99c24c` | `230 → 230` | `1` | — |
| `0xfffffe000a9521e8` | `0xfffffe000a99c958` | `210 → 210` | `1` | — |
| `0xfffffe000a952530` | `0xfffffe000a99cca0` | `210 → 210` | `1` | — |
| `0xfffffe000a952878` | `0xfffffe000a99cfe8` | `22 → 22` | `1` | — |
| `0xfffffe000a9528d0` | `0xfffffe000a99d040` | `29 → 29` | `1` | — |
| `0xfffffe000a952960` | `0xfffffe000a99d0d0` | `11 → 11` | `1` | — |
| `0xfffffe000a95298c` | `0xfffffe000a99d0fc` | `47 → 47` | `1` | — |
| `0xfffffe000a952a48` | `0xfffffe000a99d1b8` | `407 → 407` | `1` | — |
| `0xfffffe000a9530a4` | `0xfffffe000a99d814` | `174 → 174` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a95335c` | `0xfffffe000a99dacc` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9535ec` | `0xfffffe000a99dd5c` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a953888` | `0xfffffe000a99dff8` | `139 → 139` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a953ab4` | `0xfffffe000a99e224` | `152 → 152` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a953e20` | `0xfffffe000a99e590` | `151 → 151` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a95407c` | `0xfffffe000a99e7ec` | `170 → 170` | `1` | — |
| `0xfffffe000a954330` | `0xfffffe000a99eaa0` | `95 → 95` | `1` | — |
| `0xfffffe000a9544ac` | `0xfffffe000a99ec1c` | `115 → 115` | `1` | — |
| `0xfffffe000a954684` | `0xfffffe000a99edf4` | `93 → 93` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9547f8` | `0xfffffe000a99ef68` | `102 → 102` | `1` | — |
| `0xfffffe000a954990` | `0xfffffe000a99f100` | `57 → 57` | `1` | — |
| `0xfffffe000a954a74` | `0xfffffe000a99f1e4` | `285 → 285` | `1` | — |
| `0xfffffe000a954ee8` | `0xfffffe000a99f658` | `145 → 145` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a95512c` | `0xfffffe000a99f89c` | `90 → 90` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a9552a0` | `0xfffffe000a99fa10` | `142 → 142` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9554d8` | `0xfffffe000a99fc48` | `89 → 89` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a955648` | `0xfffffe000a99fdb8` | `64 → 64` | `1` | — |
| `0xfffffe000a955748` | `0xfffffe000a99feb8` | `89 → 89` | `1` | — |
| `0xfffffe000a9558ac` | `0xfffffe000a9a001c` | `102 → 102` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a955a44` | `0xfffffe000a9a01b4` | `101 → 101` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a955bd8` | `0xfffffe000a9a0348` | `81 → 81` | `1` | — |
| `0xfffffe000a955e08` | `0xfffffe000a9a0578` | `26 → 26` | `1` | `started` |
| `0xfffffe000a955e70` | `0xfffffe000a9a05e0` | `24 → 24` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a955ed0` | `0xfffffe000a9a0640` | `25 → 25` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a955f34` | `0xfffffe000a9a06a4` | `26 → 26` | `1` | `!((mExclaveCommsEndpoint) == nullptr)` |
| `0xfffffe000a955f9c` | `0xfffffe000a9a070c` | `26 → 26` | `1` | `!((mWorkLoop) == nullptr)` |
| `0xfffffe000a956004` | `0xfffffe000a9a0774` | `26 → 26` | `1` | `!((provider) == nullptr)` |
| `0xfffffe000a95606c` | `0xfffffe000a9a07dc` | `26 → 26` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a9560d4` | `0xfffffe000a9a0844` | `26 → 26` | `1` | `ret = ret == 0 ` |

<details>
<summary><i>View normalized instruction diffs (top 40 of 59)</i></summary>

##### `0xfffffe000a950a30` → `0xfffffe000a99b1a0` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a950a74: ldp x29, x30, [sp], #0x10
- 0xfffffe000a950a78: retabsppc 0xfffffe000a950a34
+ 0xfffffe000a99b1e8: retabsppc 0xfffffe000a99b1a4
```
##### `0xfffffe000a950a84` → `0xfffffe000a99b1f4` (15 → 15 instrs)
```diff
  0xfffffe000a950ab8: ldp x29, x30, [sp], #0x10
- 0xfffffe000a950abc: retabsppc 0xfffffe000a950a88
+ 0xfffffe000a99b22c: retabsppc 0xfffffe000a99b1f8
```
##### `0xfffffe000a950ac0` → `0xfffffe000a99b230` (15 → 15 instrs)
```diff
  0xfffffe000a950af4: ldp x29, x30, [sp], #0x10
- 0xfffffe000a950af8: retabsppc 0xfffffe000a950ac4
+ 0xfffffe000a99b268: retabsppc 0xfffffe000a99b234
```
##### `0xfffffe000a950afc` → `0xfffffe000a99b26c` (38 → 38 instrs)
```diff
  0xfffffe000a950b88: ldp x20, x19, [sp], #0x20
- 0xfffffe000a950b8c: autibsppc 0xfffffe000a950b00
+ 0xfffffe000a99b2fc: autibsppc 0xfffffe000a99b270
```
##### `0xfffffe000a950b94` → `0xfffffe000a99b304` (38 → 38 instrs)
```diff
  0xfffffe000a950c20: ldp x20, x19, [sp], #0x20
- 0xfffffe000a950c24: autibsppc 0xfffffe000a950b98
+ 0xfffffe000a99b394: autibsppc 0xfffffe000a99b308
```
##### `0xfffffe000a950c2c` → `0xfffffe000a99b39c` (15 → 15 instrs)
```diff
  0xfffffe000a950c5c: ldp x20, x19, [sp], #0x20
- 0xfffffe000a950c60: autibsppc 0xfffffe000a950c30
+ 0xfffffe000a99b3d0: autibsppc 0xfffffe000a99b3a0
```
##### `0xfffffe000a950c90` → `0xfffffe000a99b400` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a950cd4: ldp x29, x30, [sp], #0x10
- 0xfffffe000a950cd8: retabsppc 0xfffffe000a950c94
+ 0xfffffe000a99b448: retabsppc 0xfffffe000a99b404
```
##### `0xfffffe000a950cdc` → `0xfffffe000a99b44c` (28 → 28 instrs)
```diff
  0xfffffe000a950d44: ldp x20, x19, [sp], #0x20
- 0xfffffe000a950d48: retabsppc 0xfffffe000a950ce0
+ 0xfffffe000a99b4b8: retabsppc 0xfffffe000a99b450
```
##### `0xfffffe000a950d60` → `0xfffffe000a99b4d0` (24 → 24 instrs)
```diff
  0xfffffe000a950db8: ldp x20, x19, [sp], #0x20
- 0xfffffe000a950dbc: retabsppc 0xfffffe000a950d64
+ 0xfffffe000a99b52c: retabsppc 0xfffffe000a99b4d4
```
##### `0xfffffe000a950dc0` → `0xfffffe000a99b530` (24 → 24 instrs)
```diff
  0xfffffe000a950e18: ldp x20, x19, [sp], #0x20
- 0xfffffe000a950e1c: retabsppc 0xfffffe000a950dc4
+ 0xfffffe000a99b58c: retabsppc 0xfffffe000a99b534
```
##### `0xfffffe000a950e20` → `0xfffffe000a99b590` (156 → 156 instrs)
```diff
  0xfffffe000a951088: add sp, sp, #0x40
- 0xfffffe000a95108c: retabsppc 0xfffffe000a950e24
+ 0xfffffe000a99b7fc: retabsppc 0xfffffe000a99b594
```
##### `0xfffffe000a951090` → `0xfffffe000a99b800` (56 → 56 instrs)
```diff
  0xfffffe000a951168: add sp, sp, #0xa0
- 0xfffffe000a95116c: retabsppc 0xfffffe000a951094
+ 0xfffffe000a99b8dc: retabsppc 0xfffffe000a99b804
```
##### `0xfffffe000a951170` → `0xfffffe000a99b8e0` (106 → 106 instrs)
```diff
  0xfffffe000a9512e8: add sp, sp, #0x70
- 0xfffffe000a9512ec: retabsppc 0xfffffe000a951174
+ 0xfffffe000a99ba5c: retabsppc 0xfffffe000a99b8e4
```
##### `0xfffffe000a951318` → `0xfffffe000a99ba88` (21 → 21 instrs)
```diff
  0xfffffe000a951364: add sp, sp, #0x30
- 0xfffffe000a951368: retabsppc 0xfffffe000a95131c
+ 0xfffffe000a99bad8: retabsppc 0xfffffe000a99ba8c
```
##### `0xfffffe000a951390` → `0xfffffe000a99bb00` (21 → 21 instrs)
```diff
  0xfffffe000a9513dc: add sp, sp, #0x30
- 0xfffffe000a9513e0: retabsppc 0xfffffe000a951394
+ 0xfffffe000a99bb50: retabsppc 0xfffffe000a99bb04
```
##### `0xfffffe000a9513e4` → `0xfffffe000a99bb54` (18 → 18 instrs)
```diff
  0xfffffe000a951420: ldp x20, x19, [sp], #0x20
- 0xfffffe000a951424: autibsppc 0xfffffe000a9513e8
+ 0xfffffe000a99bb94: autibsppc 0xfffffe000a99bb58
```
##### `0xfffffe000a95142c` → `0xfffffe000a99bb9c` (15 → 15 instrs)
```diff
  0xfffffe000a95145c: ldp x20, x19, [sp], #0x20
- 0xfffffe000a951460: autibsppc 0xfffffe000a951430
+ 0xfffffe000a99bbd0: autibsppc 0xfffffe000a99bba0
```
##### `0xfffffe000a951470` → `0xfffffe000a99bbe0` (21 → 21 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a9514bc: ldp x29, x30, [sp], #0x10
- 0xfffffe000a9514c0: retabsppc 0xfffffe000a951474
+ 0xfffffe000a99bc30: retabsppc 0xfffffe000a99bbe4
```
##### `0xfffffe000a9514d4` → `0xfffffe000a99bc44` (7 → 7 instrs — refs: '/Library/Caches/com.apple.xbs/569F7C41-9BF4-4F05-9823-336262', '/Library/Caches/com.apple.xbs/8C37E7D7-6EB8-4568-9206-649C9E')
```diff
  0xfffffe000a9514d8: adrp x8, 0xfffffe0007d9a000
- 0xfffffe000a9514dc: add x8, x8, #0x74a
+ 0xfffffe000a99bc4c: add x8, x8, #0xb3a
```
##### `0xfffffe000a951520` → `0xfffffe000a99bc90` (51 → 51 instrs)
```diff
  0xfffffe000a9515e0: add sp, sp, #0xf0
- 0xfffffe000a9515e4: retabsppc 0xfffffe000a951524
+ 0xfffffe000a99bd54: retabsppc 0xfffffe000a99bc94
```
##### `0xfffffe000a9515ec` → `0xfffffe000a99bd5c` (65 → 65 instrs)
```diff
  0xfffffe000a9516e4: add sp, sp, #0x110
- 0xfffffe000a9516e8: retabsppc 0xfffffe000a9515f0
+ 0xfffffe000a99be58: retabsppc 0xfffffe000a99bd60
```
##### `0xfffffe000a951adc` → `0xfffffe000a99c24c` (230 → 230 instrs)
```diff
  0xfffffe000a951e64: add sp, sp, #0x150
- 0xfffffe000a951e68: retabsppc 0xfffffe000a951ae0
+ 0xfffffe000a99c5d8: retabsppc 0xfffffe000a99c250
```
##### `0xfffffe000a9521e8` → `0xfffffe000a99c958` (210 → 210 instrs)
```diff
  0xfffffe000a952520: add sp, sp, #0x130
- 0xfffffe000a952524: retabsppc 0xfffffe000a9521ec
+ 0xfffffe000a99cc94: retabsppc 0xfffffe000a99c95c
```
##### `0xfffffe000a952530` → `0xfffffe000a99cca0` (210 → 210 instrs)
```diff
  0xfffffe000a952868: add sp, sp, #0x130
- 0xfffffe000a95286c: retabsppc 0xfffffe000a952534
+ 0xfffffe000a99cfdc: retabsppc 0xfffffe000a99cca4
```
##### `0xfffffe000a952878` → `0xfffffe000a99cfe8` (22 → 22 instrs)
```diff
  0xfffffe000a9528c8: ldp x20, x19, [sp], #0x20
- 0xfffffe000a9528cc: retabsppc 0xfffffe000a95287c
+ 0xfffffe000a99d03c: retabsppc 0xfffffe000a99cfec
```
##### `0xfffffe000a9528d0` → `0xfffffe000a99d040` (29 → 29 instrs)
```diff
  0xfffffe000a95293c: ldp x22, x21, [sp], #0x30
- 0xfffffe000a952940: retabsppc 0xfffffe000a9528d4
+ 0xfffffe000a99d0b0: retabsppc 0xfffffe000a99d044
```
##### `0xfffffe000a952960` → `0xfffffe000a99d0d0` (11 → 11 instrs)
```diff
  0xfffffe000a952984: add sp, sp, #0x20
- 0xfffffe000a952988: retabsppc 0xfffffe000a952964
+ 0xfffffe000a99d0f8: retabsppc 0xfffffe000a99d0d4
```
##### `0xfffffe000a95298c` → `0xfffffe000a99d0fc` (47 → 47 instrs)
```diff
  0xfffffe000a952a40: add sp, sp, #0x60
- 0xfffffe000a952a44: retabsppc 0xfffffe000a952990
+ 0xfffffe000a99d1b4: retabsppc 0xfffffe000a99d100
```
##### `0xfffffe000a952a48` → `0xfffffe000a99d1b8` (407 → 407 instrs)
```diff
  0xfffffe000a953070: add sp, sp, #0xf0
- 0xfffffe000a953074: retabsppc 0xfffffe000a952a4c
+ 0xfffffe000a99d7e4: retabsppc 0xfffffe000a99d1bc
```
##### `0xfffffe000a9530a4` → `0xfffffe000a99d814` (174 → 174 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a953330: add sp, sp, #0x60
- 0xfffffe000a953334: retabsppc 0xfffffe000a9530a8
+ 0xfffffe000a99daa4: retabsppc 0xfffffe000a99d818
```
##### `0xfffffe000a95335c` → `0xfffffe000a99dacc` (164 → 164 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a9535c0: add sp, sp, #0x60
- 0xfffffe000a9535c4: retabsppc 0xfffffe000a953360
+ 0xfffffe000a99dd34: retabsppc 0xfffffe000a99dad0
```
##### `0xfffffe000a9535ec` → `0xfffffe000a99dd5c` (164 → 164 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a953850: add sp, sp, #0x60
- 0xfffffe000a953854: retabsppc 0xfffffe000a9535f0
+ 0xfffffe000a99dfc4: retabsppc 0xfffffe000a99dd60
```
##### `0xfffffe000a953888` → `0xfffffe000a99dff8` (139 → 139 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a953a48: add sp, sp, #0x120
- 0xfffffe000a953a4c: retabsppc 0xfffffe000a95388c
+ 0xfffffe000a99e1bc: retabsppc 0xfffffe000a99dffc
```
##### `0xfffffe000a953ab4` → `0xfffffe000a99e224` (152 → 152 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffe000a953cd0: add sp, sp, #0x130
- 0xfffffe000a953cd4: retabsppc 0xfffffe000a953ab8
+ 0xfffffe000a99e444: retabsppc 0xfffffe000a99e228
```
##### `0xfffffe000a953e20` → `0xfffffe000a99e590` (151 → 151 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a954040: add sp, sp, #0x120
- 0xfffffe000a954044: retabsppc 0xfffffe000a953e24
+ 0xfffffe000a99e7b4: retabsppc 0xfffffe000a99e594
```
##### `0xfffffe000a95407c` → `0xfffffe000a99e7ec` (170 → 170 instrs)
```diff
  0xfffffe000a954300: add sp, sp, #0x140
- 0xfffffe000a954304: retabsppc 0xfffffe000a954080
+ 0xfffffe000a99ea74: retabsppc 0xfffffe000a99e7f0
```
##### `0xfffffe000a954330` → `0xfffffe000a99eaa0` (95 → 95 instrs)
```diff
  0xfffffe000a954498: add sp, sp, #0xf0
- 0xfffffe000a95449c: retabsppc 0xfffffe000a954334
+ 0xfffffe000a99ec0c: retabsppc 0xfffffe000a99eaa4
```
##### `0xfffffe000a9544ac` → `0xfffffe000a99ec1c` (115 → 115 instrs)
```diff
  0xfffffe000a95466c: add sp, sp, #0x160
- 0xfffffe000a954670: retabsppc 0xfffffe000a9544b0
+ 0xfffffe000a99ede0: retabsppc 0xfffffe000a99ec20
```
##### `0xfffffe000a954684` → `0xfffffe000a99edf4` (93 → 93 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a9547cc: add sp, sp, #0x120
- 0xfffffe000a9547d0: retabsppc 0xfffffe000a954688
+ 0xfffffe000a99ef40: retabsppc 0xfffffe000a99edf8
```
##### `0xfffffe000a9547f8` → `0xfffffe000a99ef68` (102 → 102 instrs)
```diff
  0xfffffe000a95497c: add sp, sp, #0x110
- 0xfffffe000a954980: retabsppc 0xfffffe000a9547fc
+ 0xfffffe000a99f0f0: retabsppc 0xfffffe000a99ef6c
```
</details>

## `com.apple.driver.IODARTFamily` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe00079be360` → `0xfffffe00079c8be0`
- **Semantic Strings**: `227` → `227` (+0 / -0)

### Section Deltas

| Section | Old Size | New Size | Delta |
| :--- | ---: | ---: | ---: |
| `__TEXT.__cstring` | `0x1efb` (7931) | `0x1efb` (7931) | `0` |
| `__TEXT.__const` | `0x20` (32) | `0x20` (32) | `0` |
| `__TEXT_EXEC.__text` | `0x1380c` (79884) | `0x13818` (79896) | `+12` |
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

- **Functions**: `398` → `398` (`identical=175`, `changed=222`, `added=1`, `removed=1`)

#### Changed Functions

| Old VA | New VA | Instrs (Old → New) | Changed Ops | Referenced Strings |
| :--- | :--- | :---: | ---: | :--- |
| `0xfffffe000a048d0c` | `0xfffffe000a09387c` | `116 → 119` | `15` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a042780` | `0xfffffe000a08d2f0` | `280 → 280` | `7` | — |
| `0xfffffe000a0498bc` | `0xfffffe000a094438` | `429 → 429` | `7` | `_iovmAllocDMACommand`, `IODARTMapper`, `(%s) %s::%s: Zero-length IODC %p at offset 0x%llx\n`, `(%s) %s::%s: VM Space not found for remap %#x\n`, +3 more |
| `0xfffffe000a04ab84` | `0xfffffe000a095700` | `189 → 189` | `7` | `_addBatchSegment`, `IODARTMapper`, `(%s) %s::%s: Failed to increase batch segment allocation, max se…`, `/IODARTMapper.cpp`, +2 more |
| `0xfffffe000a04b448` | `0xfffffe000a095fc4` | `191 → 191` | `7` | `_iovmFreeDMACommand`, `IODARTMapper`, `(%s) %s::%s: _iomdCacheReclaimImmediate() failed!\n`, `/IODARTMapper.cpp`, +2 more |
| `0xfffffe000a04bde8` | `0xfffffe000a096964` | `237 → 237` | `7` | `iommu-parent`, `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed`, +2 more |
| `0xfffffe000a048838` | `0xfffffe000a0933a8` | `186 → 186` | `6` | `_iovmFree`, `IODARTMapper`, `(%s) %s::%s: mapper has no allocations\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a04d488` | `0xfffffe000a098004` | `375 → 375` | `6` | `callPlatformFunction`, `IODARTMapper`, `(%s) %s::%s: passed object %p is not IODARTVMAllocator\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a0492d8` | `0xfffffe000a093e54` | `377 → 377` | `5` | `iovmMapMemory`, `IODARTMapper`, `(%s) %s::%s: Rejecting map request iodc=%p, iomd=%p, seglength=0…`, `(%s) %s::%s: Map request failed (0x%08x) iodc=%p, iomd=%p, lengt…`, +2 more |
| `0xfffffe000a045f40` | `0xfffffe000a090ab0` | `171 → 171` | `4` | `IODARTMapper.cpp`, `"%s: Mapper not registered: 0x%08x" @%s:%d`, `iommu-dart-translation`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a04ae78` | `0xfffffe000a0959f4` | `141 → 141` | `4` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a04b114` | `0xfffffe000a095c90` | `205 → 205` | `4` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a049188` | `0xfffffe000a093d04` | `78 → 78` | `3` | `_iomdCacheReclaimStop`, `IODARTMapper`, `(%s) %s::%s: result=%d,_reclaimScheduled=%d\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a049f70` | `0xfffffe000a094aec` | `328 → 328` | `3` | `_iovmAlloc`, `IODARTMapper`, `(%s) %s::%s: allocation request for inactive DART: %d pages IODC…`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a04a4b0` | `0xfffffe000a09502c` | `437 → 437` | `3` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a04b744` | `0xfffffe000a0962c0` | `112 → 112` | `3` | `_iovmFree`, `IODARTMapper`, `(%s) %s::%s: free request at 0x%08x has different number of clie…`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a04b98c` | `0xfffffe000a096508` | `72 → 72` | `3` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a04cd58` | `0xfffffe000a0978d4` | `89 → 89` | `3` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a04da64` | `0xfffffe000a0985e0` | `822 → 822` | `3` | `iommu-parent`, `NewIODARTMapper`, `IODARTMapper`, `(%s) %s::%s: %s: device %p already has an iommu-parent %p\n`, +19 more |
| `0xfffffe000a043620` | `0xfffffe000a08e190` | `30 → 30` | `2` | — |
| `0xfffffe000a046b30` | `0xfffffe000a0916a0` | `123 → 123` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed`, `_findVMSpace`, `IODARTMapper`, +3 more |
| `0xfffffe000a048650` | `0xfffffe000a0931c0` | `95 → 95` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a048c04` | `0xfffffe000a093774` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a048c88` | `0xfffffe000a0937f8` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a04c3bc` | `0xfffffe000a096f38` | `97 → 97` | `2` | `IODARTMapper.cpp`, `"%s: Request begin/end (0x%llx/0x%llx) not page aligned" @%s:%d` |
| `0xfffffe000a04c540` | `0xfffffe000a0970bc` | `147 → 147` | `2` | `_iovmInsertBatch`, `IODARTMapper`, `(%s) %s::%s: VM insert does not fit in VM Space %p - vsPageCount…`, `(%s) %s::%s: No VMSpace found for startAddress(%p)\n`, +2 more |
| `0xfffffe000a04c78c` | `0xfffffe000a097308` | `140 → 140` | `2` | `_findVMSpaceReserved`, `IODARTMapper`, `(%s) %s::%s: Allocated %d pages from page 0x%x in reserved DVA r…`, `(%s) %s::%s: Failed to allocate %d pages from page 0x%x in reser…`, +2 more |
| `0xfffffe000a04c9bc` | `0xfffffe000a097538` | `90 → 90` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a04d05c` | `0xfffffe000a097bd8` | `152 → 152` | `2` | `_setParameter`, `IODARTMapper`, `(%s) %s::%s: Logging options changed: 0x%08X\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a04e8b8` | `0xfffffe000a099434` | `32 → 32` | `2` | `IODARTMapper.cpp`, `"%s: dynamic mapper dictionary contains reserved '%s' property" …` |
| `0xfffffe000a051c68` | `0xfffffe000a09c7e4` | `388 → 388` | `2` | `retrieveVMLimits`, `externalMethod`, `IODARTMapperClient`, `(%s) %s::%s: GetAllocations: no structure or descriptor\n` |
| `0xfffffe000a053b0c` | `0xfffffe000a09e688` | `26 → 26` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a040600` | `0xfffffe000a08b170` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a040654` | `0xfffffe000a08b1c4` | `17 → 17` | `1` | `dead-mappings` |
| `0xfffffe000a0406b0` | `0xfffffe000a08b220` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a040734` | `0xfffffe000a08b2a4` | `367 → 367` | `1` | `dart-options`, `smmu-options`, `manual-availability`, `relaxed-rw-protections`, +12 more |
| `0xfffffe000a040cf0` | `0xfffffe000a08b860` | `31 → 31` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a040d6c` | `0xfffffe000a08b8dc` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a040ed0` | `0xfffffe000a08ba40` | `45 → 45` | `1` | — |
| `0xfffffe000a040f84` | `0xfffffe000a08baf4` | `13 → 13` | `1` | — |
| `0xfffffe000a040fd4` | `0xfffffe000a08bb44` | `39 → 39` | `1` | — |
| `0xfffffe000a041070` | `0xfffffe000a08bbe0` | `60 → 60` | `1` | — |
| `0xfffffe000a041160` | `0xfffffe000a08bcd0` | `39 → 39` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a04122c` | `0xfffffe000a08bd9c` | `209 → 209` | `1` | `pt-region-%d`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a041570` | `0xfffffe000a08c0e0` | `83 → 83` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0416bc` | `0xfffffe000a08c22c` | `77 → 77` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a0417f0` | `0xfffffe000a08c360` | `109 → 109` | `1` | `%s(%d): L%u(%d) page table @ %p:\n`, `  %016llx`, `%s L%u(%d): %04X:`, `%s\n` |
| `0xfffffe000a0419a4` | `0xfffffe000a08c514` | `50 → 50` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a041a6c` | `0xfffffe000a08c5dc` | `648 → 648` | `1` | `real-time`, `l%u-tt-%u`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, +3 more |
| `0xfffffe000a0424d8` | `0xfffffe000a08d048` | `57 → 57` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a042608` | `0xfffffe000a08d178` | `43 → 43` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0426d8` | `0xfffffe000a08d248` | `42 → 42` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a042be0` | `0xfffffe000a08d750` | `40 → 40` | `1` | — |
| `0xfffffe000a042c98` | `0xfffffe000a08d808` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a042dfc` | `0xfffffe000a08d96c` | `171 → 171` | `1` | `_errorHandlerUnregister`, `IODART`, `(%s) %s::%s: client_function=%p,%p clientObject=%p,%p clientOpti…`, `/IODART.cpp`, +1 more |
| `0xfffffe000a0430e4` | `0xfffffe000a08dc54` | `13 → 13` | `1` | — |
| `0xfffffe000a043118` | `0xfffffe000a08dc88` | `19 → 19` | `1` | — |
| `0xfffffe000a0431ec` | `0xfffffe000a08dd5c` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a043240` | `0xfffffe000a08ddb0` | `14 → 14` | `1` | — |
| `0xfffffe000a043278` | `0xfffffe000a08dde8` | `14 → 14` | `1` | — |
| … | … | … | … | _162 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 222)</i></summary>

##### `0xfffffe000a048d0c` → `0xfffffe000a09387c` (116 → 119 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a048d38: casalb w8, w10, [x9]
- 0xfffffe000a048d3c: cbnz w8, 0xfffffe000a048e98
+ 0xfffffe000a0938ac: cbnz w8, 0xfffffe000a093a14
  0xfffffe000a048e38: cmp w9, #0x1
- 0xfffffe000a048e3c: b.ne 0xfffffe000a048eac
+ 0xfffffe000a0939ac: b.ne 0xfffffe000a093a28
  0xfffffe000a048e54: ldr w8, [x8, #0x8]
- 0xfffffe000a048e58: tbnz w8, #0x1f, 0xfffffe000a048e98
+ 0xfffffe000a0939c8: tbnz w8, #0x1f, 0xfffffe000a093a14
  0xfffffe000a048e6c: cmp w8, w9
- 0xfffffe000a048e70: b.ne 0xfffffe000a048e90
+ 0xfffffe000a0939e0: b.ne 0xfffffe000a093a0c
+ 0xfffffe000a0939e4: mov x0, x19
+ 0xfffffe000a0939e8: bl 0xfffffe000a093ab4
+ 0xfffffe000a0939ec: tbnz w0, #0x0, 0xfffffe000a093a0c
  0xfffffe000a048e88: ldrb w8, [x19, #0x1e0]
- 0xfffffe000a048e8c: tbnz w8, #0x0, 0xfffffe000a048eb8
+ 0xfffffe000a093a08: tbnz w8, #0x0, 0xfffffe000a093a4c
  0xfffffe000a048ea4: add sp, sp, #0x50
- 0xfffffe000a048ea8: retabsppc 0xfffffe000a048d10
+ 0xfffffe000a093a24: retabsppc 0xfffffe000a093880
  0xfffffe000a048eb0: mov w9, #0x8a3
- 0xfffffe000a048eb4: b 0xfffffe000a048ec0
- 0xfffffe000a048eb8: ldr x8, [x19, #0xd8]
- 0xfffffe000a048ebc: mov w9, #0x8b4
  0xfffffe000a048ed8: bl 0xfffffe000a0541cc
+ 0xfffffe000a093a4c: ldr x8, [x19, #0xd8]
+ 0xfffffe000a093a50: mov w9, #0x8b7
+ 0xfffffe000a093a54: b 0xfffffe000a093a30
```
##### `0xfffffe000a042780` → `0xfffffe000a08d2f0` (280 → 280 instrs)
```diff
  0xfffffe000a04282c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a042830: autibsppc 0xfffffe000a042784
+ 0xfffffe000a08d3a0: autibsppc 0xfffffe000a08d2f4
  0xfffffe000a042878: ldp x26, x25, [sp], #0x50
- 0xfffffe000a04287c: autibsppc 0xfffffe000a042784
+ 0xfffffe000a08d3ec: autibsppc 0xfffffe000a08d2f4
  0xfffffe000a0428b0: ldp x26, x25, [sp], #0x50
- 0xfffffe000a0428b4: retabsppc 0xfffffe000a042784
+ 0xfffffe000a08d424: retabsppc 0xfffffe000a08d2f4
  0xfffffe000a04299c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a0429a0: autibsppc 0xfffffe000a042784
+ 0xfffffe000a08d510: autibsppc 0xfffffe000a08d2f4
  0xfffffe000a042a70: ldp x26, x25, [sp], #0x50
- 0xfffffe000a042a74: autibsppc 0xfffffe000a042784
+ 0xfffffe000a08d5e4: autibsppc 0xfffffe000a08d2f4
  0xfffffe000a042b18: ldp x26, x25, [sp], #0x50
- 0xfffffe000a042b1c: autibsppc 0xfffffe000a042784
+ 0xfffffe000a08d68c: autibsppc 0xfffffe000a08d2f4
  0xfffffe000a042bcc: ldp x26, x25, [sp], #0x50
- 0xfffffe000a042bd0: autibsppc 0xfffffe000a042784
+ 0xfffffe000a08d740: autibsppc 0xfffffe000a08d2f4
```
##### `0xfffffe000a0498bc` → `0xfffffe000a094438` (429 → 429 instrs — refs: '_iovmAllocDMACommand', 'IODARTMapper', '(%s) %s::%s: Zero-length IODC %p at offset 0x%llx\n')
```diff
  0xfffffe000a049948: add sp, sp, #0xe0
- 0xfffffe000a04994c: retabsppc 0xfffffe000a0498c0
+ 0xfffffe000a0944c8: retabsppc 0xfffffe000a09443c
  0xfffffe000a049c04: ldr x8, [x19, #0xd8]
- 0xfffffe000a049c08: mov w9, #0xc04
+ 0xfffffe000a094784: mov w9, #0xc07
  0xfffffe000a049f04: ldr x8, [x19, #0xd8]
- 0xfffffe000a049f08: mov w9, #0xb9a
+ 0xfffffe000a094a84: mov w9, #0xb9d
  0xfffffe000a049f28: ldr x8, [x19, #0xd8]
- 0xfffffe000a049f2c: mov w9, #0xb9c
+ 0xfffffe000a094aa8: mov w9, #0xb9f
  0xfffffe000a049f34: ldr x8, [x19, #0xd8]
- 0xfffffe000a049f38: mov w9, #0xba0
+ 0xfffffe000a094ab4: mov w9, #0xba3
  0xfffffe000a049f58: ldr x8, [x19, #0xd8]
- 0xfffffe000a049f5c: mov w9, #0xc02
+ 0xfffffe000a094ad8: mov w9, #0xc05
  0xfffffe000a049f64: ldr x8, [x19, #0xd8]
- 0xfffffe000a049f68: mov w9, #0xc23
+ 0xfffffe000a094ae4: mov w9, #0xc26
```
##### `0xfffffe000a04ab84` → `0xfffffe000a095700` (189 → 189 instrs — refs: '_addBatchSegment', 'IODARTMapper', '(%s) %s::%s: Failed to increase batch segment allocation, ma')
```diff
  0xfffffe000a04ace8: ldr x8, [x19, #0xd8]
- 0xfffffe000a04acec: mov w9, #0xf74
+ 0xfffffe000a095868: mov w9, #0xf77
  0xfffffe000a04ae04: add sp, sp, #0x70
- 0xfffffe000a04ae08: retabsppc 0xfffffe000a04ab88
+ 0xfffffe000a095984: retabsppc 0xfffffe000a095704
  0xfffffe000a04ae0c: ldr x8, [x19, #0xd8]
- 0xfffffe000a04ae10: mov w9, #0xf58
+ 0xfffffe000a09598c: mov w9, #0xf5b
  0xfffffe000a04ae18: ldr x8, [x19, #0xd8]
- 0xfffffe000a04ae1c: mov w9, #0xf59
+ 0xfffffe000a095998: mov w9, #0xf5c
  0xfffffe000a04ae24: ldr x8, [x19, #0xd8]
- 0xfffffe000a04ae28: mov w9, #0xf5a
+ 0xfffffe000a0959a4: mov w9, #0xf5d
  0xfffffe000a04ae30: ldr x8, [x19, #0xd8]
- 0xfffffe000a04ae34: mov w9, #0xf5b
+ 0xfffffe000a0959b0: mov w9, #0xf5e
  0xfffffe000a04ae54: ldr x8, [x19, #0xd8]
- 0xfffffe000a04ae58: mov w9, #0xf7b
+ 0xfffffe000a0959d4: mov w9, #0xf7e
```
##### `0xfffffe000a04b448` → `0xfffffe000a095fc4` (191 → 191 instrs — refs: '_iovmFreeDMACommand', 'IODARTMapper', '(%s) %s::%s: _iomdCacheReclaimImmediate() failed!\n')
```diff
  0xfffffe000a04b498: add sp, sp, #0x60
- 0xfffffe000a04b49c: retabsppc 0xfffffe000a04b44c
+ 0xfffffe000a096018: retabsppc 0xfffffe000a095fc8
  0xfffffe000a04b5f8: ldr x8, [x19, #0xd8]
- 0xfffffe000a04b5fc: mov w9, #0xcd2
+ 0xfffffe000a096178: mov w9, #0xcd5
  0xfffffe000a04b6d8: ldr x8, [x19, #0xd8]
- 0xfffffe000a04b6dc: mov w9, #0xc89
+ 0xfffffe000a096258: mov w9, #0xc8c
  0xfffffe000a04b6e4: ldr x8, [x19, #0xd8]
- 0xfffffe000a04b6e8: mov w9, #0xc8d
+ 0xfffffe000a096264: mov w9, #0xc90
  0xfffffe000a04b708: ldr x8, [x19, #0xd8]
- 0xfffffe000a04b70c: mov w9, #0xca9
+ 0xfffffe000a096288: mov w9, #0xcac
  0xfffffe000a04b714: ldr x8, [x19, #0xd8]
- 0xfffffe000a04b718: mov w9, #0xcaa
+ 0xfffffe000a096294: mov w9, #0xcad
  0xfffffe000a04b720: ldr x8, [x19, #0xd8]
- 0xfffffe000a04b724: mov w9, #0xcab
+ 0xfffffe000a0962a0: mov w9, #0xcae
```
##### `0xfffffe000a04bde8` → `0xfffffe000a096964` (237 → 237 instrs — refs: 'iommu-parent', '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a04c100: add sp, sp, #0x50
- 0xfffffe000a04c104: retabsppc 0xfffffe000a04bdec
+ 0xfffffe000a096c80: retabsppc 0xfffffe000a096968
  0xfffffe000a04c108: ldr x8, [x19, #0xd8]
- 0xfffffe000a04c10c: mov w9, #0xd0e
+ 0xfffffe000a096c88: mov w9, #0xd11
  0xfffffe000a04c12c: ldr x8, [x19, #0xd8]
- 0xfffffe000a04c130: mov w9, #0xd16
+ 0xfffffe000a096cac: mov w9, #0xd19
  0xfffffe000a04c138: ldr x8, [x19, #0xd8]
- 0xfffffe000a04c13c: mov w9, #0xd25
+ 0xfffffe000a096cb8: mov w9, #0xd28
  0xfffffe000a04c144: ldr x8, [x19, #0xd8]
- 0xfffffe000a04c148: mov w9, #0xd2f
+ 0xfffffe000a096cc4: mov w9, #0xd32
  0xfffffe000a04c150: ldr x8, [x19, #0xd8]
- 0xfffffe000a04c154: mov w9, #0xd32
+ 0xfffffe000a096cd0: mov w9, #0xd35
  0xfffffe000a04c178: ldr w9, [x19, #0x110]
- 0xfffffe000a04c17c: mov w10, #0xcf6
+ 0xfffffe000a096cf8: mov w10, #0xcf9
```
##### `0xfffffe000a048838` → `0xfffffe000a0933a8` (186 → 186 instrs — refs: '_iovmFree', 'IODARTMapper', '(%s) %s::%s: mapper has no allocations\n')
```diff
  0xfffffe000a048930: add sp, sp, #0x80
- 0xfffffe000a048934: retabsppc 0xfffffe000a04883c
+ 0xfffffe000a0934a4: retabsppc 0xfffffe000a0933ac
  0xfffffe000a048acc: ldr x8, [x19, #0xd8]
- 0xfffffe000a048ad0: mov w9, #0x100d
+ 0xfffffe000a093640: mov w9, #0x1010
  0xfffffe000a048ad8: ldr x8, [x19, #0xd8]
- 0xfffffe000a048adc: mov w9, #0x100b
+ 0xfffffe000a09364c: mov w9, #0x100e
  0xfffffe000a048afc: ldr x8, [x19, #0xd8]
- 0xfffffe000a048b00: mov w9, #0x1032
+ 0xfffffe000a093670: mov w9, #0x1035
  0xfffffe000a048b08: ldr x8, [x19, #0xd8]
- 0xfffffe000a048b0c: mov w9, #0x1051
+ 0xfffffe000a09367c: mov w9, #0x1054
  0xfffffe000a048b14: ldr x8, [x19, #0xd8]
- 0xfffffe000a048b18: mov w9, #0x1057
+ 0xfffffe000a093688: mov w9, #0x105a
```
##### `0xfffffe000a04d488` → `0xfffffe000a098004` (375 → 375 instrs — refs: 'callPlatformFunction', 'IODARTMapper', '(%s) %s::%s: passed object %p is not IODARTVMAllocator\n')
```diff
  0xfffffe000a04d6ec: add sp, sp, #0x90
- 0xfffffe000a04d6f0: autibsppc 0xfffffe000a04d48c
+ 0xfffffe000a09826c: autibsppc 0xfffffe000a098008
  0xfffffe000a04d784: add sp, sp, #0x90
- 0xfffffe000a04d788: autibsppc 0xfffffe000a04d48c
+ 0xfffffe000a098304: autibsppc 0xfffffe000a098008
  0xfffffe000a04d890: add sp, sp, #0x90
- 0xfffffe000a04d894: retabsppc 0xfffffe000a04d48c
+ 0xfffffe000a098410: retabsppc 0xfffffe000a098008
  0xfffffe000a04d8d4: add sp, sp, #0x90
- 0xfffffe000a04d8d8: autibsppc 0xfffffe000a04d48c
+ 0xfffffe000a098454: autibsppc 0xfffffe000a098008
  0xfffffe000a04da34: ldr x8, [x20, #0xd8]
- 0xfffffe000a04da38: mov w9, #0x1320
+ 0xfffffe000a0985b4: mov w9, #0x1323
  0xfffffe000a04da40: ldr x8, [x20, #0xd8]
- 0xfffffe000a04da44: mov w9, #0x13b4
+ 0xfffffe000a0985c0: mov w9, #0x13b7
```
##### `0xfffffe000a0492d8` → `0xfffffe000a093e54` (377 → 377 instrs — refs: 'iovmMapMemory', 'IODARTMapper', '(%s) %s::%s: Rejecting map request iodc=%p, iomd=%p, segleng')
```diff
  0xfffffe000a049860: add sp, sp, #0x130
- 0xfffffe000a049864: retabsppc 0xfffffe000a0492dc
+ 0xfffffe000a0943e0: retabsppc 0xfffffe000a093e58
  0xfffffe000a049868: ldr x8, [x19, #0xd8]
- 0xfffffe000a04986c: mov w9, #0x976
+ 0xfffffe000a0943e8: mov w9, #0x979
  0xfffffe000a04988c: ldr x8, [x19, #0xd8]
- 0xfffffe000a049890: mov w9, #0x9e2
+ 0xfffffe000a09440c: mov w9, #0x9e5
  0xfffffe000a049898: ldr x8, [x19, #0xd8]
- 0xfffffe000a04989c: mov w9, #0x9e3
+ 0xfffffe000a094418: mov w9, #0x9e6
  0xfffffe000a0498a4: ldr x8, [x19, #0xd8]
- 0xfffffe000a0498a8: mov w9, #0x990
+ 0xfffffe000a094424: mov w9, #0x993
```
##### `0xfffffe000a045f40` → `0xfffffe000a090ab0` (171 → 171 instrs — refs: 'IODARTMapper.cpp', '"%s: Mapper not registered: 0x%08x" @%s:%d', 'iommu-dart-translation')
```diff
  0xfffffe000a04607c: ldr x8, [x19, #0xd8]
- 0xfffffe000a046080: mov w9, #0x12b6
+ 0xfffffe000a090bf0: mov w9, #0x12b9
  0xfffffe000a0461b4: add sp, sp, #0x80
- 0xfffffe000a0461b8: retabsppc 0xfffffe000a045f44
+ 0xfffffe000a090d28: retabsppc 0xfffffe000a090ab4
  0xfffffe000a0461bc: ldr x8, [x19, #0xd8]
- 0xfffffe000a0461c0: mov w9, #0x127f
+ 0xfffffe000a090d30: mov w9, #0x1282
  0xfffffe000a0461e0: ldr x8, [x19, #0xd8]
- 0xfffffe000a0461e4: mov w9, #0x12aa
+ 0xfffffe000a090d54: mov w9, #0x12ad
```
##### `0xfffffe000a04ae78` → `0xfffffe000a0959f4` (141 → 141 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a04b000: add sp, sp, #0x70
- 0xfffffe000a04b004: retabsppc 0xfffffe000a04ae7c
+ 0xfffffe000a095b80: retabsppc 0xfffffe000a0959f8
  0xfffffe000a04b008: ldr x8, [x19, #0xd8]
- 0xfffffe000a04b00c: mov w9, #0xf97
+ 0xfffffe000a095b88: mov w9, #0xf9a
  0xfffffe000a04b014: ldr x8, [x19, #0xd8]
- 0xfffffe000a04b018: mov w9, #0xf98
+ 0xfffffe000a095b94: mov w9, #0xf9b
  0xfffffe000a04b020: ldr x8, [x19, #0xd8]
- 0xfffffe000a04b024: mov w9, #0xf99
+ 0xfffffe000a095ba0: mov w9, #0xf9c
```
##### `0xfffffe000a04b114` → `0xfffffe000a095c90` (205 → 205 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a04b384: ldr x8, [x19, #0xd8]
- 0xfffffe000a04b388: mov w9, #0xb37
+ 0xfffffe000a095f04: mov w9, #0xb3a
  0xfffffe000a04b3f0: add sp, sp, #0x60
- 0xfffffe000a04b3f4: retabsppc 0xfffffe000a04b118
+ 0xfffffe000a095f70: retabsppc 0xfffffe000a095c94
  0xfffffe000a04b3f8: ldr x8, [x19, #0xd8]
- 0xfffffe000a04b3fc: mov w9, #0xb2a
+ 0xfffffe000a095f78: mov w9, #0xb2d
  0xfffffe000a04b41c: ldr x8, [x19, #0xd8]
- 0xfffffe000a04b420: mov w9, #0xb02
+ 0xfffffe000a095f9c: mov w9, #0xb05
```
##### `0xfffffe000a049188` → `0xfffffe000a093d04` (78 → 78 instrs — refs: '_iomdCacheReclaimStop', 'IODARTMapper', '(%s) %s::%s: result=%d,_reclaimScheduled=%d\n')
```diff
  0xfffffe000a049250: add sp, sp, #0x50
- 0xfffffe000a049254: retabsppc 0xfffffe000a04918c
+ 0xfffffe000a093dd0: retabsppc 0xfffffe000a093d08
  0xfffffe000a049290: add sp, sp, #0x50
- 0xfffffe000a049294: autibsppc 0xfffffe000a04918c
+ 0xfffffe000a093e10: autibsppc 0xfffffe000a093d08
  0xfffffe000a04929c: ldr x8, [x19, #0xd8]
- 0xfffffe000a0492a0: mov w9, #0x925
+ 0xfffffe000a093e1c: mov w9, #0x928
```
##### `0xfffffe000a049f70` → `0xfffffe000a094aec` (328 → 328 instrs — refs: '_iovmAlloc', 'IODARTMapper', '(%s) %s::%s: allocation request for inactive DART: %d pages ')
```diff
  0xfffffe000a04a298: add sp, sp, #0xa0
- 0xfffffe000a04a29c: retabsppc 0xfffffe000a049f74
+ 0xfffffe000a094e18: retabsppc 0xfffffe000a094af0
  0xfffffe000a04a460: ldr x8, [x19, #0xd8]
- 0xfffffe000a04a464: mov w9, #0xe02
+ 0xfffffe000a094fe0: mov w9, #0xe05
  0xfffffe000a04a484: ldr x8, [x19, #0xd8]
- 0xfffffe000a04a488: mov w9, #0xdc3
+ 0xfffffe000a095004: mov w9, #0xdc6
```
##### `0xfffffe000a04a4b0` → `0xfffffe000a09502c` (437 → 437 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a04ab20: add sp, sp, #0x1a0
- 0xfffffe000a04ab24: retabsppc 0xfffffe000a04a4b4
+ 0xfffffe000a0956a0: retabsppc 0xfffffe000a095030
  0xfffffe000a04ab28: ldr x8, [x23, #0xd8]
- 0xfffffe000a04ab2c: mov w9, #0xa3f
+ 0xfffffe000a0956a8: mov w9, #0xa42
  0xfffffe000a04ab4c: ldr x8, [x23, #0xd8]
- 0xfffffe000a04ab50: mov w9, #0xae1
+ 0xfffffe000a0956cc: mov w9, #0xae4
```
##### `0xfffffe000a04b744` → `0xfffffe000a0962c0` (112 → 112 instrs — refs: '_iovmFree', 'IODARTMapper', '(%s) %s::%s: free request at 0x%08x has different number of ')
```diff
  0xfffffe000a04b81c: add sp, sp, #0xa0
- 0xfffffe000a04b820: autibsppc 0xfffffe000a04b748
+ 0xfffffe000a09639c: autibsppc 0xfffffe000a0962c4
  0xfffffe000a04b8d8: add sp, sp, #0xa0
- 0xfffffe000a04b8dc: retabsppc 0xfffffe000a04b748
+ 0xfffffe000a096458: retabsppc 0xfffffe000a0962c4
  0xfffffe000a04b8e0: ldr x8, [x20, #0xd8]
- 0xfffffe000a04b8e4: mov w9, #0xfcb
+ 0xfffffe000a096460: mov w9, #0xfce
```
##### `0xfffffe000a04b98c` → `0xfffffe000a096508` (72 → 72 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a04ba74: add sp, sp, #0x70
- 0xfffffe000a04ba78: retabsppc 0xfffffe000a04b990
+ 0xfffffe000a0965f4: retabsppc 0xfffffe000a09650c
  0xfffffe000a04ba7c: ldr x8, [x19, #0xd8]
- 0xfffffe000a04ba80: mov w9, #0xc4e
+ 0xfffffe000a0965fc: mov w9, #0xc51
  0xfffffe000a04ba88: ldr x8, [x19, #0xd8]
- 0xfffffe000a04ba8c: mov w9, #0xc5d
+ 0xfffffe000a096608: mov w9, #0xc60
```
##### `0xfffffe000a04cd58` → `0xfffffe000a0978d4` (89 → 89 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a04ce84: add sp, sp, #0x50
- 0xfffffe000a04ce88: retabsppc 0xfffffe000a04cd5c
+ 0xfffffe000a097a04: retabsppc 0xfffffe000a0978d8
  0xfffffe000a04ce8c: ldr x8, [x19, #0xd8]
- 0xfffffe000a04ce90: mov w9, #0x1111
+ 0xfffffe000a097a0c: mov w9, #0x1114
  0xfffffe000a04ce98: ldr x8, [x19, #0xd8]
- 0xfffffe000a04ce9c: mov w9, #0x111a
+ 0xfffffe000a097a18: mov w9, #0x111d
```
##### `0xfffffe000a04da64` → `0xfffffe000a0985e0` (822 → 822 instrs — refs: 'iommu-parent', 'NewIODARTMapper', 'IODARTMapper')
```diff
  0xfffffe000a04e12c: add sp, sp, #0xb0
- 0xfffffe000a04e130: retabsppc 0xfffffe000a04da68
+ 0xfffffe000a098cac: retabsppc 0xfffffe000a0985e4
  0xfffffe000a04e6e8: ldr x8, [x26, #0xd8]
- 0xfffffe000a04e6ec: mov w9, #0x12ee
+ 0xfffffe000a099268: mov w9, #0x12f1
  0xfffffe000a04e718: bl 0xfffffe000a053c24
- 0xfffffe000a04e71c: mov w8, #0x14d8
+ 0xfffffe000a099298: mov w8, #0x14db
```
##### `0xfffffe000a043620` → `0xfffffe000a08e190` (30 → 30 instrs)
```diff
  0xfffffe000a043658: ldp x22, x21, [sp], #0x30
- 0xfffffe000a04365c: retabsppc 0xfffffe000a043624
+ 0xfffffe000a08e1cc: retabsppc 0xfffffe000a08e194
  0xfffffe000a043684: ldp x22, x21, [sp], #0x30
- 0xfffffe000a043688: autibsppc 0xfffffe000a043624
+ 0xfffffe000a08e1f8: autibsppc 0xfffffe000a08e194
```
##### `0xfffffe000a046b30` → `0xfffffe000a0916a0` (123 → 123 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed', '_findVMSpace')
```diff
  0xfffffe000a046b9c: ldr x8, [x21, #0xd8]
- 0xfffffe000a046ba0: mov w9, #0xd64
+ 0xfffffe000a091710: mov w9, #0xd67
  0xfffffe000a046d14: add sp, sp, #0x80
- 0xfffffe000a046d18: retabsppc 0xfffffe000a046b34
+ 0xfffffe000a091888: retabsppc 0xfffffe000a0916a4
```
##### `0xfffffe000a048650` → `0xfffffe000a0931c0` (95 → 95 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a04869c: add sp, sp, #0x40
- 0xfffffe000a0486a0: retabsppc 0xfffffe000a048654
+ 0xfffffe000a093210: retabsppc 0xfffffe000a0931c4
  0xfffffe000a048768: add sp, sp, #0x40
- 0xfffffe000a04876c: autibsppc 0xfffffe000a048654
+ 0xfffffe000a0932dc: autibsppc 0xfffffe000a0931c4
```
##### `0xfffffe000a048c04` → `0xfffffe000a093774` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a048c48: add sp, sp, #0x40
- 0xfffffe000a048c4c: autibsppc 0xfffffe000a048c08
+ 0xfffffe000a0937bc: autibsppc 0xfffffe000a093778
  0xfffffe000a048c5c: add sp, sp, #0x40
- 0xfffffe000a048c60: retabsppc 0xfffffe000a048c08
+ 0xfffffe000a0937d0: retabsppc 0xfffffe000a093778
```
##### `0xfffffe000a048c88` → `0xfffffe000a0937f8` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a048ccc: add sp, sp, #0x40
- 0xfffffe000a048cd0: autibsppc 0xfffffe000a048c8c
+ 0xfffffe000a093840: autibsppc 0xfffffe000a0937fc
  0xfffffe000a048ce0: add sp, sp, #0x40
- 0xfffffe000a048ce4: retabsppc 0xfffffe000a048c8c
+ 0xfffffe000a093854: retabsppc 0xfffffe000a0937fc
```
##### `0xfffffe000a04c3bc` → `0xfffffe000a096f38` (97 → 97 instrs — refs: 'IODARTMapper.cpp', '"%s: Request begin/end (0x%llx/0x%llx) not page aligned" @%s')
```diff
  0xfffffe000a04c510: add sp, sp, #0x90
- 0xfffffe000a04c514: retabsppc 0xfffffe000a04c3c0
+ 0xfffffe000a097090: retabsppc 0xfffffe000a096f3c
  0xfffffe000a04c518: ldr x9, [x19, #0xd8]
- 0xfffffe000a04c51c: mov w10, #0xe90
+ 0xfffffe000a097098: mov w10, #0xe93
```
##### `0xfffffe000a04c540` → `0xfffffe000a0970bc` (147 → 147 instrs — refs: '_iovmInsertBatch', 'IODARTMapper', '(%s) %s::%s: VM insert does not fit in VM Space %p - vsPageC')
```diff
  0xfffffe000a04c760: add sp, sp, #0x90
- 0xfffffe000a04c764: retabsppc 0xfffffe000a04c544
+ 0xfffffe000a0972e0: retabsppc 0xfffffe000a0970c0
  0xfffffe000a04c768: ldr x8, [x19, #0xd8]
- 0xfffffe000a04c76c: mov w9, #0xef0
+ 0xfffffe000a0972e8: mov w9, #0xef3
```
##### `0xfffffe000a04c78c` → `0xfffffe000a097308` (140 → 140 instrs — refs: '_findVMSpaceReserved', 'IODARTMapper', '(%s) %s::%s: Allocated %d pages from page 0x%x in reserved D')
```diff
  0xfffffe000a04c87c: add sp, sp, #0x80
- 0xfffffe000a04c880: retabsppc 0xfffffe000a04c790
+ 0xfffffe000a0973fc: retabsppc 0xfffffe000a09730c
  0xfffffe000a04c998: ldr x8, [x21, #0xd8]
- 0xfffffe000a04c99c: mov w9, #0xed1
+ 0xfffffe000a097518: mov w9, #0xed4
```
##### `0xfffffe000a04c9bc` → `0xfffffe000a097538` (90 → 90 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a04caf8: add sp, sp, #0x60
- 0xfffffe000a04cafc: retabsppc 0xfffffe000a04c9c0
+ 0xfffffe000a097678: retabsppc 0xfffffe000a09753c
  0xfffffe000a04cb00: ldr x8, [x19, #0xd8]
- 0xfffffe000a04cb04: mov w9, #0x1071
+ 0xfffffe000a097680: mov w9, #0x1074
```
##### `0xfffffe000a04d05c` → `0xfffffe000a097bd8` (152 → 152 instrs — refs: '_setParameter', 'IODARTMapper', '(%s) %s::%s: Logging options changed: 0x%08X\n')
```diff
  0xfffffe000a04d290: add sp, sp, #0x60
- 0xfffffe000a04d294: retabsppc 0xfffffe000a04d060
+ 0xfffffe000a097e10: retabsppc 0xfffffe000a097bdc
  0xfffffe000a04d298: ldr x8, [x19, #0xd8]
- 0xfffffe000a04d29c: mov w9, #0x11ed
+ 0xfffffe000a097e18: mov w9, #0x11f0
```
##### `0xfffffe000a04e8b8` → `0xfffffe000a099434` (32 → 32 instrs — refs: 'IODARTMapper.cpp', '"%s: dynamic mapper dictionary contains reserved \'%s\' proper')
```diff
  0xfffffe000a04e910: add sp, sp, #0x40
- 0xfffffe000a04e914: retabsppc 0xfffffe000a04e8bc
- 0xfffffe000a04e918: mov w8, #0x145f
+ 0xfffffe000a099490: retabsppc 0xfffffe000a099438
+ 0xfffffe000a099494: mov w8, #0x1462
```
##### `0xfffffe000a051c68` → `0xfffffe000a09c7e4` (388 → 388 instrs — refs: 'retrieveVMLimits', 'externalMethod', 'IODARTMapperClient')
```diff
  0xfffffe000a052084: add sp, sp, #0xa0
- 0xfffffe000a052088: autibsppc 0xfffffe000a051c6c
+ 0xfffffe000a09cc04: autibsppc 0xfffffe000a09c7e8
  0xfffffe000a0520d0: add sp, sp, #0xa0
- 0xfffffe000a0520d4: retabsppc 0xfffffe000a051c6c
+ 0xfffffe000a09cc50: retabsppc 0xfffffe000a09c7e8
```
##### `0xfffffe000a053b0c` → `0xfffffe000a09e688` (26 → 26 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a053b48: add sp, sp, #0x40
- 0xfffffe000a053b4c: retabsppc 0xfffffe000a053b10
+ 0xfffffe000a09e6c8: retabsppc 0xfffffe000a09e68c
  0xfffffe000a053b50: ldr x8, [x19, #0xd8]
- 0xfffffe000a053b54: mov w9, #0x1009
+ 0xfffffe000a09e6d0: mov w9, #0x100c
```
##### `0xfffffe000a040600` → `0xfffffe000a08b170` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a040644: ldp x29, x30, [sp], #0x10
- 0xfffffe000a040648: retabsppc 0xfffffe000a040604
+ 0xfffffe000a08b1b8: retabsppc 0xfffffe000a08b174
```
##### `0xfffffe000a040654` → `0xfffffe000a08b1c4` (17 → 17 instrs — refs: 'dead-mappings')
```diff
  0xfffffe000a040690: ldp x29, x30, [sp], #0x10
- 0xfffffe000a040694: retabsppc 0xfffffe000a040658
+ 0xfffffe000a08b204: retabsppc 0xfffffe000a08b1c8
```
##### `0xfffffe000a0406b0` → `0xfffffe000a08b220` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a0406f4: ldp x29, x30, [sp], #0x10
- 0xfffffe000a0406f8: retabsppc 0xfffffe000a0406b4
+ 0xfffffe000a08b268: retabsppc 0xfffffe000a08b224
```
##### `0xfffffe000a040734` → `0xfffffe000a08b2a4` (367 → 367 instrs — refs: 'dart-options', 'smmu-options', 'manual-availability')
```diff
  0xfffffe000a040c44: add sp, sp, #0x60
- 0xfffffe000a040c48: retabsppc 0xfffffe000a040738
+ 0xfffffe000a08b7b8: retabsppc 0xfffffe000a08b2a8
```
##### `0xfffffe000a040cf0` → `0xfffffe000a08b860` (31 → 31 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a040d34: add sp, sp, #0x30
- 0xfffffe000a040d38: retabsppc 0xfffffe000a040cf4
+ 0xfffffe000a08b8a8: retabsppc 0xfffffe000a08b864
```
##### `0xfffffe000a040d6c` → `0xfffffe000a08b8dc` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a040e98: add sp, sp, #0x50
- 0xfffffe000a040e9c: autibsppc 0xfffffe000a040d70
+ 0xfffffe000a08ba0c: autibsppc 0xfffffe000a08b8e0
```
##### `0xfffffe000a040ed0` → `0xfffffe000a08ba40` (45 → 45 instrs)
```diff
  0xfffffe000a040f7c: ldp x22, x21, [sp], #0x30
- 0xfffffe000a040f80: retabsppc 0xfffffe000a040ed4
+ 0xfffffe000a08baf0: retabsppc 0xfffffe000a08ba44
```
##### `0xfffffe000a040f84` → `0xfffffe000a08baf4` (13 → 13 instrs)
```diff
  0xfffffe000a040fb0: ldp x20, x19, [sp], #0x20
- 0xfffffe000a040fb4: retabsppc 0xfffffe000a040f88
+ 0xfffffe000a08bb24: retabsppc 0xfffffe000a08baf8
```
</details>

#### Added Functions (1)

| New VA | Instrs | Referenced Strings |
| :--- | ---: | :--- |
| `0xfffffe000a093ab4` | `50` | `_iomdCacheReclaimIsRunning`, `IODARTMapper`, `(%s) %s::%s: result=%d,_reclaimScheduled=%d\n` |

#### Removed Functions (1)

| Old VA | Instrs | Referenced Strings |
| :--- | ---: | :--- |
| `0xfffffe000a048fe4` | `50` | `_iomdCacheReclaimIsRunning`, `IODARTMapper`, `(%s) %s::%s: result=%d,_reclaimScheduled=%d\n` |
