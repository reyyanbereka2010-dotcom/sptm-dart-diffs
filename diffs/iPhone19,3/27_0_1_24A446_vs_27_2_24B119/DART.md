# DART High-Level Diff: 27.0.1 (24A446) → 27.2 (24B119)

## Kext Overview

| Kext | Status | Functions (Old → New) | Changed / Added / Removed | Strings (+/-) |
| :--- | :--- | :---: | :---: | :---: |
| `com.apple.driver.AppleT8110DART` | `changed` | `169 → 172` | `115 / +3 / -0` | `+1 / -1` |
| `com.apple.driver.AudioSharedDARTMapperProxy` | `changed` | `158 → 158` | `59 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.IODARTFamily` | `changed` | `398 → 398` | `222 / +1 / -1` | `+0 / -0` |

## `com.apple.driver.AppleT8110DART` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe000779a550` → `0xfffffe00077a44c0`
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
| `0xfffffe0009759108` | `0xfffffe00097a0ad4` | `166 → 166` | `25` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleT8110DART.cpp` |
| `0xfffffe0009755424` | `0xfffffe000979cdb0` | `125 → 141` | `24` | `/AppleT8110DART.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009756ff0` | `0xfffffe000979e9bc` | `498 → 498` | `23` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `unknown`, +1 more |
| `0xfffffe0009752a94` | `0xfffffe000979a3e0` | `255 → 271` | `20` | `_prepareForPowerDown`, `AppleT8110DART`, `(%s) %s::%s: TLIMITs clamped. Client reset required!\n`, `/AppleT8110DART.h`, +4 more |
| `0xfffffe000974e77c` | `0xfffffe0009795eec` | `638 → 640` | `14` | `start`, `AppleT8110DART`, `(%s) %s::%s: Full state capture log option ignored -- requires l…`, `dart-id`, +8 more |
| `0xfffffe000974f174` | `0xfffffe00097968ec` | `1034 → 1034` | `14` | `sids`, `bypass`, `bypass-address`, `pio-granularity`, +53 more |
| `0xfffffe000975019c` | `0xfffffe0009797914` | `1446 → 1446` | `14` | `protection-granularity`, `vm-size`, `vm-base`, `vm-alignment`, +23 more |
| `0xfffffe0009751c84` | `0xfffffe00097993fc` | `599 → 599` | `14` | `dual-vc-llt-workaround-%d`, `filter-data-instance-%d`, `dapf-instance-%d`, `allow-dram-apf-slices-%d`, +7 more |
| `0xfffffe000975648c` | `0xfffffe000979de58` | `416 → 416` | `14` | `SMMU`, `DART`, ` after shutdown`, `_fatalException`, +28 more |
| `0xfffffe000975be48` | `0xfffffe00097a3814` | `230 → 230` | `14` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleT8110DART.cpp` |
| `0xfffffe00097525e0` | `0xfffffe0009799d58` | `128 → 128` | `9` | `clock-protection-slice-index`, `dart-ungang-shared-ps`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009754508` | `0xfffffe000979be94` | `177 → 177` | `9` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0009757f3c` | `0xfffffe000979f908` | `339 → 339` | `9` | `AppleT8110DART.cpp`, `no `, `"%s (%p): Secondary exception DART instance %u %sSID %d" @%s:%d`, `_secondaryException`, +9 more |
| `0xfffffe0009753e48` | `0xfffffe000979b7d4` | `154 → 154` | `7` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097547cc` | `0xfffffe000979c158` | `189 → 189` | `7` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `(%s) %s:%u: VERIFY failed`, +2 more |
| `0xfffffe0009755618` | `0xfffffe000979cfe4` | `216 → 216` | `7` | `AppleT8110DART.cpp`, `"%s (%p): Segment table changed: md %p page %#x segmentRefs[%#ll…`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffe0009751b08` | `0xfffffe0009799280` | `95 → 95` | `6` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000975389c` | `0xfffffe000979b228` | `109 → 109` | `6` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `"%s: failed to create dynamic SID %u for mapper %p: 0x%x" @%s:%d` |
| `0xfffffe0009754264` | `0xfffffe000979bbf0` | `144 → 144` | `6` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0009758928` | `0xfffffe00097a02f4` | `47 → 47` | `6` | — |
| `0xfffffe00097593a0` | `0xfffffe00097a0d6c` | `2709 → 2709` | `6` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000975c7ec` | `0xfffffe00097a4230` | `140 → 140` | `6` | `still`, `not`, `_gapfAssertState`, `AppleT8110DART`, +5 more |
| `0xfffffe000975cf1c` | `0xfffffe00097a4960` | `110 → 110` | `6` | `AppleT8110DART.cpp`, `"%s (%p): Instance %d SID %d TTBR (0x%08x) is not valid" @%s:%d`, `"%s (%p): Instance %d SID %d TTBR (0x%08x) PA 0x%016llx != expec…`, `"%s (%p): Instance %d is not locked" @%s:%d`, +2 more |
| `0xfffffe00097527e0` | `0xfffffe0009799f58` | `72 → 72` | `5` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000975336c` | `0xfffffe000979acf8` | `74 → 74` | `5` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009753a50` | `0xfffffe000979b3dc` | `140 → 140` | `5` | `AppleT8110DART.cpp`, `"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffe0009754ac0` | `0xfffffe000979c44c` | `110 → 110` | `5` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0009755f4c` | `0xfffffe000979d918` | `336 → 336` | `5` | `write`, `read`, ` after shutdown`, ` when unavailable`, +15 more |
| `0xfffffe0009751834` | `0xfffffe0009798fac` | `152 → 152` | `4` | `dart-tunables-instance-%d`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009753494` | `0xfffffe000979ae20` | `168 → 168` | `4` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009755ac4` | `0xfffffe000979d490` | `290 → 290` | `4` | `SMMU`, `DART`, ` after shutdown`, `_fatalExceptionPreGen2_2`, +26 more |
| `0xfffffe0009758aa0` | `0xfffffe00097a046c` | `44 → 44` | `4` | — |
| `0xfffffe0009758f64` | `0xfffffe00097a0930` | `105 → 105` | `4` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleT8110DART.cpp` |
| `0xfffffe000975c1e0` | `0xfffffe00097a3bac` | `101 → 101` | `4` | `AppleT8110DART.cpp`, `"%s[%d]: full bypass mode not supported and bypass-%d property d…`, `"%s[%d]: page size is incorrectly configured: config %#x actual …`, `"%s[%d]: access region protection is incorrectly configured: EDT…` |
| `0xfffffe000975c374` | `0xfffffe00097a3d40` | `112 → 112` | `4` | `_dartInitializeStateCapture`, `AppleT8110DART`, `(%s) %s::%s: DART state capture %p\n`, `/AppleT8110DART.cpp`, +1 more |
| `0xfffffe000975c534` | `0xfffffe00097a3f00` | `124 → 124` | `4` | `_smmuInitializeStateCapture`, `AppleT8110DART`, `(%s) %s::%s: SMMU state capture %p\n`, `/AppleT8110DART.cpp`, +1 more |
| `0xfffffe0009752fd4` | `0xfffffe000979a960` | `85 → 85` | `3` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009753734` | `0xfffffe000979b0c0` | `90 → 90` | `3` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009753c80` | `0xfffffe000979b60c` | `43 → 43` | `3` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `"%s: Unsupported DART version %x" @%s:%d` |
| `0xfffffe0009754ec4` | `0xfffffe000979c850` | `261 → 261` | `3` | `_interruptAction`, `AppleT8110DART`, `(%s) %s::%s: DART interrupt while dirty shutdown is in progress\…`, `(%s) %s::%s: Spurious DART/SMMU interrupt: interrupt index %d\n`, +2 more |
| `0xfffffe0009756b0c` | `0xfffffe000979e4d8` | `250 → 250` | `3` | `read`, `write`, ` after shutdown`, ` when unavailable`, +11 more |
| `0xfffffe00097577e0` | `0xfffffe000979f1ac` | `139 → 139` | `3` | — |
| `0xfffffe0009757a0c` | `0xfffffe000979f3d8` | `224 → 224` | `3` | — |
| `0xfffffe0009757d8c` | `0xfffffe000979f758` | `54 → 54` | `3` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009757e64` | `0xfffffe000979f830` | `54 → 54` | `3` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009758ce8` | `0xfffffe00097a06b4` | `159 → 159` | `3` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000975d0d4` | `0xfffffe00097a4b18` | `67 → 67` | `3` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000974e4c0` | `0xfffffe0009795c30` | `19 → 19` | `2` | `AppleT8110DART` |
| `0xfffffe000974e594` | `0xfffffe0009795d04` | `15 → 15` | `2` | — |
| `0xfffffe000974e5f8` | `0xfffffe0009795d68` | `19 → 19` | `2` | `AppleT8110DART` |
| `0xfffffe000974e644` | `0xfffffe0009795db4` | `27 → 27` | `2` | — |
| `0xfffffe0009751a94` | `0xfffffe000979920c` | `16 → 16` | `2` | — |
| `0xfffffe0009752978` | `0xfffffe000979a2c4` | `71 → 71` | `2` | — |
| `0xfffffe0009752f00` | `0xfffffe000979a88c` | `53 → 53` | `2` | — |
| `0xfffffe0009753dcc` | `0xfffffe000979b758` | `31 → 31` | `2` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097540b0` | `0xfffffe000979ba3c` | `69 → 69` | `2` | — |
| `0xfffffe00097541c4` | `0xfffffe000979bb50` | `40 → 40` | `2` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009754d98` | `0xfffffe000979c724` | `75 → 75` | `2` | `%s-%d`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097552d8` | `0xfffffe000979cc64` | `19 → 19` | `2` | — |
| `0xfffffe0009755980` | `0xfffffe000979d34c` | `81 → 81` | `2` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| … | … | … | … | _55 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 115)</i></summary>

##### `0xfffffe0009759108` → `0xfffffe00097a0ad4` (166 → 166 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed', '/AppleT8110DART.cpp')
```diff
  0xfffffe0009759148: stp q0, q0, [sp, #0x20]
- 0xfffffe000975914c: ldr w8, [x0, #0x16a4]
+ 0xfffffe00097a0b18: ldr w8, [x0, #0x16b0]
  0xfffffe0009759154: mov x9, #0x0
- 0xfffffe0009759158: mov w10, #0x16a8
+ 0xfffffe00097a0b24: mov w10, #0x16b8
  0xfffffe0009759198: mov x20, #0x0
- 0xfffffe000975919c: mov w8, #0x16a8
+ 0xfffffe00097a0b68: mov w8, #0x16b8
  0xfffffe00097591c4: cbnz w0, 0xfffffe0009759388
- 0xfffffe00097591c8: ldr w8, [x19, #0x16a4]
+ 0xfffffe00097a0b94: ldr w8, [x19, #0x16b0]
  0xfffffe00097592e0: str x8, [x9, #0x8]
- 0xfffffe00097592e4: ldr w8, [x19, #0x16a4]
+ 0xfffffe00097a0cb0: ldr w8, [x19, #0x16b0]
  0xfffffe0009759338: add sp, sp, #0xb0
- 0xfffffe000975933c: retabsppc 0xfffffe000975910c
+ 0xfffffe00097a0d08: retabsppc 0xfffffe00097a0ad8
+ 0xfffffe00097a0d0c: ldr x8, [x19, #0xc30]
+ 0xfffffe00097a0d10: mov w9, #0x4bc
+ 0xfffffe00097a0d14: b 0xfffffe00097a0d38
+ 0xfffffe00097a0d18: ldr x8, [x19, #0xc30]
+ 0xfffffe00097a0d1c: mov w9, #0x4bb
+ 0xfffffe00097a0d20: b 0xfffffe00097a0d38
+ 0xfffffe00097a0d24: ldr x8, [x19, #0xc30]
+ 0xfffffe00097a0d28: mov w9, #0x4ba
+ 0xfffffe00097a0d2c: b 0xfffffe00097a0d38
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
+ 0xfffffe00097a0d58: mov w9, #0x14b3
  ... (25 changed ops total, truncated)
```
##### `0xfffffe0009755424` → `0xfffffe000979cdb0` (125 → 141 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: VERIFY failed', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009755448: ldrb w8, [x0, #0xc60]
- 0xfffffe000975544c: tbz w8, #0x0, 0xfffffe00097555d0
+ 0xfffffe000979cdd8: tbz w8, #0x0, 0xfffffe000979cf9c
  0xfffffe0009755454: bl 0xfffffe000975e218
- 0xfffffe0009755458: tbz w0, #0x0, 0xfffffe00097555dc
+ 0xfffffe000979cde4: tbz w0, #0x0, 0xfffffe000979cfa8
  0xfffffe000975545c: ldrb w8, [x19, #0xc66]
- 0xfffffe0009755460: tbz w8, #0x0, 0xfffffe00097555e8
+ 0xfffffe000979cdec: tbz w8, #0x0, 0xfffffe000979cfb4
  0xfffffe0009755470: ldrb w8, [x19, #0xc64]
- 0xfffffe0009755474: tbz w8, #0x0, 0xfffffe000975558c
+ 0xfffffe000979ce00: tbz w8, #0x0, 0xfffffe000979cf58
  0xfffffe0009755478: ldrb w8, [x19, #0xc6d]
- 0xfffffe000975547c: tbz w8, #0x0, 0xfffffe0009755490
+ 0xfffffe000979ce08: tbz w8, #0x0, 0xfffffe000979ce18
  0xfffffe0009755480: adrp x8, 0xfffffe000b905000
- 0xfffffe0009755484: ldr x0, [x8, #0x578]
+ 0xfffffe000979ce10: add x8, x8, #0xbf0
+ 0xfffffe000979ce14: b 0xfffffe000979ce30
+ 0xfffffe000979ce18: mov w8, #0x16a0
+ 0xfffffe000979ce1c: add x8, x19, x8
+ 0xfffffe000979ce20: ldrb w8, [x8]
+ 0xfffffe000979ce24: tbz w8, #0x0, 0xfffffe000979ce3c
+ 0xfffffe000979ce28: mov w8, #0x16a8
+ 0xfffffe000979ce2c: add x8, x19, x8
+ 0xfffffe000979ce30: ldr x0, [x8]
  0xfffffe00097554a4: bl 0xfffffe000975e318
- 0xfffffe00097554a8: cbnz w0, 0xfffffe00097555f4
+ 0xfffffe000979ce54: cbnz w0, 0xfffffe000979cfc0
  0xfffffe00097554b4: adrp x8, 0xfffffe000b905000
- 0xfffffe00097554b8: ldr x0, [x8, #0x578]
+ 0xfffffe000979ce64: add x8, x8, #0xbf0
+ 0xfffffe000979ce68: b 0xfffffe000979ce84
+ 0xfffffe000979ce6c: mov w8, #0x16a0
+ 0xfffffe000979ce70: add x8, x19, x8
+ 0xfffffe000979ce74: ldrb w8, [x8]
+ 0xfffffe000979ce78: tbz w8, #0x0, 0xfffffe000979ce8c
+ 0xfffffe000979ce7c: mov w8, #0x16a8
+ 0xfffffe000979ce80: add x8, x19, x8
+ 0xfffffe000979ce84: ldr x0, [x8]
  ... (24 changed ops total, truncated)
```
##### `0xfffffe0009756ff0` → `0xfffffe000979e9bc` (498 → 498 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffe000975707c: lsr x13, x9, #14
- 0xfffffe0009757080: add x10, x8, #0x8e8
+ 0xfffffe000979ea4c: add x10, x8, #0x8f8
  0xfffffe0009757088: stp x9, x10, [x29, #-0x90]
- 0xfffffe000975708c: add x9, x8, #0x8c8
- 0xfffffe0009757090: add x8, x8, #0x8d8
+ 0xfffffe000979ea58: add x9, x8, #0x8d8
+ 0xfffffe000979ea5c: add x8, x8, #0x8e8
  0xfffffe0009757094: stp x8, x9, [x29, #-0xa0]
- 0xfffffe0009757098: mov w8, #0x1908
+ 0xfffffe000979ea64: mov w8, #0x1918
  0xfffffe00097570a0: add x23, x21, #0x20
- 0xfffffe00097570a4: mov w8, #0x1928
+ 0xfffffe000979ea70: mov w8, #0x1938
  0xfffffe00097570ac: add x28, x21, #0x30
- 0xfffffe00097570b0: mov w8, #0x1890
+ 0xfffffe000979ea7c: mov w8, #0x18a0
  0xfffffe00097570b4: add x8, x19, x8
- 0xfffffe00097570b8: mov w9, #0x1848
+ 0xfffffe000979ea84: mov w9, #0x1858
  0xfffffe00097570cc: str w9, [sp, #0x94]
- 0xfffffe00097570d0: mov w9, #0x1850
+ 0xfffffe000979ea9c: mov w9, #0x1860
  0xfffffe00097570d8: str x9, [sp, #0x78]
- 0xfffffe00097570dc: mov w9, #0x1858
+ 0xfffffe000979eaa8: mov w9, #0x1868
  0xfffffe00097570e4: str x9, [sp, #0x80]
- 0xfffffe00097570e8: mov w9, #0x1810
+ 0xfffffe000979eab4: mov w9, #0x1820
  0xfffffe0009757114: tst w12, #0x8
- 0xfffffe0009757118: mov w9, #0x1830
+ 0xfffffe000979eae4: mov w9, #0x1840
+ 0xfffffe000979eae8: mov w10, #0x1838
+ 0xfffffe000979eaec: csel x9, x10, x9, eq
+ 0xfffffe000979eaf0: tst w12, #0xc
+ 0xfffffe000979eaf4: mov w10, #0x1830
+ 0xfffffe000979eaf8: csel x9, x10, x9, eq
+ 0xfffffe000979eafc: tst w12, #0xe
  0xfffffe0009757120: csel x9, x10, x9, eq
- 0xfffffe0009757124: tst w12, #0xc
- 0xfffffe0009757128: mov w10, #0x1820
- 0xfffffe000975712c: csel x9, x10, x9, eq
- 0xfffffe0009757130: tst w12, #0xe
- 0xfffffe0009757134: mov w10, #0x1818
- 0xfffffe0009757138: csel x9, x10, x9, eq
  ... (23 changed ops total, truncated)
```
##### `0xfffffe0009752a94` → `0xfffffe000979a3e0` (255 → 271 instrs — refs: '_prepareForPowerDown', 'AppleT8110DART', '(%s) %s::%s: TLIMITs clamped. Client reset required!\n')
```diff
  0xfffffe0009752acc: bl 0xfffffe000975e218
- 0xfffffe0009752ad0: tbz w0, #0x0, 0xfffffe0009752e1c
+ 0xfffffe000979a41c: tbz w0, #0x0, 0xfffffe000979a7a8
  0xfffffe0009752ad4: ldrb w8, [x19, #0xc60]
- 0xfffffe0009752ad8: tbz w8, #0x0, 0xfffffe0009752e28
+ 0xfffffe000979a424: tbz w8, #0x0, 0xfffffe000979a7b4
  0xfffffe0009752ae4: ldrb w8, [x19, #0xc67]
- 0xfffffe0009752ae8: tbnz w8, #0x0, 0xfffffe0009752e34
+ 0xfffffe000979a434: tbnz w8, #0x0, 0xfffffe000979a7c0
  0xfffffe0009752b10: bl 0xfffffe000975e318
- 0xfffffe0009752b14: cbnz w0, 0xfffffe0009752e7c
+ 0xfffffe000979a460: cbnz w0, 0xfffffe000979a808
  0xfffffe0009752bb4: cmp x24, #0x4
- 0xfffffe0009752bb8: b.hs 0xfffffe0009752dec
+ 0xfffffe000979a504: b.hs 0xfffffe000979a778
  0xfffffe0009752be0: cmp x24, #0x2
- 0xfffffe0009752be4: b.hs 0xfffffe0009752de0
+ 0xfffffe000979a530: b.hs 0xfffffe000979a76c
  0xfffffe0009752c1c: b 0xfffffe0009752c38
- 0xfffffe0009752c20: cbnz x24, 0xfffffe0009752df8
+ 0xfffffe000979a56c: cbnz x24, 0xfffffe000979a784
  0xfffffe0009752d00: ldr x8, [x19, #0xc30]
- 0xfffffe0009752d04: mov w9, #0xd35
- 0xfffffe0009752d08: b 0xfffffe0009752e84
+ 0xfffffe000979a650: mov w9, #0xd46
+ 0xfffffe000979a654: b 0xfffffe000979a810
  0xfffffe0009752d10: cmp w21, w8
- 0xfffffe0009752d14: b.hs 0xfffffe0009752e4c
+ 0xfffffe000979a660: b.hs 0xfffffe000979a7d8
  0xfffffe0009752d18: ldrb w8, [x19, #0xc69]
- 0xfffffe0009752d1c: tbnz w8, #0x0, 0xfffffe0009752dac
+ 0xfffffe000979a668: tbnz w8, #0x0, 0xfffffe000979a738
  0xfffffe0009752d28: adrp x8, 0xfffffe000b905000
- 0xfffffe0009752d2c: ldr x0, [x8, #0x578]
+ 0xfffffe000979a678: add x8, x8, #0xbf0
+ 0xfffffe000979a67c: b 0xfffffe000979a698
+ 0xfffffe000979a680: mov w8, #0x16a0
+ 0xfffffe000979a684: add x8, x19, x8
+ 0xfffffe000979a688: ldrb w8, [x8]
+ 0xfffffe000979a68c: tbz w8, #0x0, 0xfffffe000979a6a0
+ 0xfffffe000979a690: mov w8, #0x16a8
+ 0xfffffe000979a694: add x8, x19, x8
+ 0xfffffe000979a698: ldr x0, [x8]
  ... (20 changed ops total, truncated)
```
##### `0xfffffe000974e77c` → `0xfffffe0009795eec` (638 → 640 instrs — refs: 'start', 'AppleT8110DART', '(%s) %s::%s: Full state capture log option ignored -- requir')
```diff
  0xfffffe000974e814: blraa x8, x17
- 0xfffffe000974e818: tbz w0, #0x0, 0xfffffe000974f104
+ 0xfffffe0009795f88: tbz w0, #0x0, 0xfffffe000979687c
  0xfffffe000974e8a8: str x0, [x19, #0xc28]
- 0xfffffe000974e8ac: cbz x0, 0xfffffe000974f110
+ 0xfffffe000979601c: cbz x0, 0xfffffe0009796888
  0xfffffe000974e8f8: bl 0xfffffe000975e1c8
- 0xfffffe000974e8fc: cbz x0, 0xfffffe000974f11c
+ 0xfffffe000979606c: cbz x0, 0xfffffe0009796894
  0xfffffe000974e920: cmp w0, #0x4
- 0xfffffe000974e924: b.ne 0xfffffe000974f128
+ 0xfffffe0009796094: b.ne 0xfffffe00097968a0
  0xfffffe000974e984: bl 0xfffffe000975e1c8
- 0xfffffe000974e988: cbz x0, 0xfffffe000974f134
+ 0xfffffe00097960f8: cbz x0, 0xfffffe00097968ac
  0xfffffe000974e9b8: ccmp w9, #0x0, #0x0, ls
- 0xfffffe000974e9bc: b.ne 0xfffffe000974f140
+ 0xfffffe000979612c: b.ne 0xfffffe00097968b8
  0xfffffe000974ea54: cmp w16, w14
- 0xfffffe000974ea58: b.ne 0xfffffe000974f0c4
- 0xfffffe000974ea5c: ldr w16, [x19, #0x17b0]
+ 0xfffffe00097961c8: b.ne 0xfffffe000979683c
+ 0xfffffe00097961cc: ldr w16, [x19, #0x17c0]
  0xfffffe000974ea60: cmp w16, #0x2
- 0xfffffe000974ea64: b.hs 0xfffffe000974f0ac
+ 0xfffffe00097961d4: b.hs 0xfffffe0009796824
  0xfffffe000974ea68: add w3, w16, #0x1
- 0xfffffe000974ea6c: str w3, [x19, #0x17b0]
+ 0xfffffe00097961dc: str w3, [x19, #0x17c0]
  0xfffffe000974ea9c: cmp w16, w1
- 0xfffffe000974eaa0: b.ne 0xfffffe000974f0c4
- 0xfffffe000974eaa4: ldr w16, [x19, #0x16a4]
+ 0xfffffe0009796210: b.ne 0xfffffe000979683c
+ 0xfffffe0009796214: ldr w16, [x19, #0x16b0]
  0xfffffe000974eaa8: cmp w16, #0x4
- 0xfffffe000974eaac: b.hs 0xfffffe000974f094
+ 0xfffffe000979621c: b.hs 0xfffffe000979680c
  0xfffffe000974eab0: add w3, w16, #0x1
- 0xfffffe000974eab4: str w3, [x19, #0x16a4]
+ 0xfffffe0009796224: str w3, [x19, #0x16b0]
  ... (14 changed ops total, truncated)
```
##### `0xfffffe000974f174` → `0xfffffe00097968ec` (1034 → 1034 instrs — refs: 'sids', 'bypass', 'bypass-address')
```diff
  0xfffffe000974f83c: cbz x0, 0xfffffe000974f848
- 0xfffffe000974f840: ldr w8, [x19, #0x16a4]
+ 0xfffffe0009796fb8: ldr w8, [x19, #0x16b0]
  0xfffffe000974f910: ldr w8, [x19, #0x14d8]
- 0xfffffe000974f914: ldr w9, [x19, #0x16a4]
+ 0xfffffe000979708c: ldr w9, [x19, #0x16b0]
  0xfffffe000974f918: add w8, w9, w8
- 0xfffffe000974f91c: ldr w9, [x19, #0x1728]
- 0xfffffe000974f920: ldr w10, [x19, #0x17b0]
+ 0xfffffe0009797094: ldr w9, [x19, #0x1738]
+ 0xfffffe0009797098: ldr w10, [x19, #0x17c0]
  0xfffffe000974f928: add w8, w8, w9
- 0xfffffe000974f92c: ldr w9, [x19, #0x17b4]
- 0xfffffe000974f930: ldr w10, [x19, #0x17b8]
+ 0xfffffe00097970a4: ldr w9, [x19, #0x17c4]
+ 0xfffffe00097970a8: ldr w10, [x19, #0x17c8]
  0xfffffe000974fd44: bl 0xfffffe000975e278
- 0xfffffe000974fd48: str x0, [x19, #0x17f0]
+ 0xfffffe00097974c0: str x0, [x19, #0x1800]
  0xfffffe000974fd58: bl 0xfffffe000975e278
- 0xfffffe000974fd5c: str x0, [x19, #0x17f8]
+ 0xfffffe00097974d4: str x0, [x19, #0x1808]
  0xfffffe000974fd6c: bl 0xfffffe000975e278
- 0xfffffe000974fd70: str x0, [x19, #0x1800]
+ 0xfffffe00097974e8: str x0, [x19, #0x1810]
  0xfffffe000974fd80: bl 0xfffffe000975e278
- 0xfffffe000974fd84: str x0, [x19, #0x1808]
+ 0xfffffe00097974fc: str x0, [x19, #0x1818]
  0xfffffe000974fd94: bl 0xfffffe000975e278
- 0xfffffe000974fd98: str x0, [x19, #0x1810]
+ 0xfffffe0009797510: str x0, [x19, #0x1820]
  0xfffffe000974fda8: bl 0xfffffe000975e278
- 0xfffffe000974fdac: str x0, [x19, #0x1818]
+ 0xfffffe0009797524: str x0, [x19, #0x1828]
  0xfffffe000974fdbc: bl 0xfffffe000975e278
- 0xfffffe000974fdc0: str x0, [x19, #0x1820]
+ 0xfffffe0009797538: str x0, [x19, #0x1830]
  0xfffffe000974fdd0: bl 0xfffffe000975e278
- 0xfffffe000974fdd4: str x0, [x19, #0x1828]
+ 0xfffffe000979754c: str x0, [x19, #0x1838]
  ... (14 changed ops total, truncated)
```
##### `0xfffffe000975019c` → `0xfffffe0009797914` (1446 → 1446 instrs — refs: 'protection-granularity', 'vm-size', 'vm-base')
```diff
  0xfffffe00097504b4: ldr x8, [x19, #0xc30]
- 0xfffffe00097504b8: mov w9, #0xe3d
+ 0xfffffe0009797c30: mov w9, #0xe4a
  0xfffffe0009750838: ldr x8, [x19, #0xc30]
- 0xfffffe000975083c: mov w9, #0xeb8
+ 0xfffffe0009797fb4: mov w9, #0xec5
  0xfffffe0009750c14: ldr x8, [x19, #0xc30]
- 0xfffffe0009750c18: mov w9, #0xf1d
+ 0xfffffe0009798390: mov w9, #0xf2a
  0xfffffe0009750cc4: ldr x8, [x19, #0xc30]
- 0xfffffe0009750cc8: mov w9, #0xf26
+ 0xfffffe0009798440: mov w9, #0xf33
  0xfffffe0009750d70: ldr x8, [x19, #0xc30]
- 0xfffffe0009750d74: mov w9, #0xf2d
+ 0xfffffe00097984ec: mov w9, #0xf3a
  0xfffffe00097514ec: add sp, sp, #0x150
- 0xfffffe00097514f0: retabsppc 0xfffffe00097501a0
+ 0xfffffe0009798c68: retabsppc 0xfffffe0009797918
  0xfffffe00097514fc: ldp x13, x12, [x12]
- 0xfffffe0009751500: mov w14, #0x103e
+ 0xfffffe0009798c78: mov w14, #0x104b
  0xfffffe000975152c: ldr x8, [x19, #0xc30]
- 0xfffffe0009751530: mov w9, #0xfc2
+ 0xfffffe0009798ca8: mov w9, #0xfcf
  0xfffffe0009751540: ldr x8, [x19, #0xc30]
- 0xfffffe0009751544: mov w9, #0xfa3
+ 0xfffffe0009798cbc: mov w9, #0xfb0
  0xfffffe000975154c: ldr x8, [x19, #0xc30]
- 0xfffffe0009751550: mov w9, #0xf0a
+ 0xfffffe0009798cc8: mov w9, #0xf17
  0xfffffe0009751558: ldr x8, [x19, #0xc30]
- 0xfffffe000975155c: mov w9, #0xf3f
+ 0xfffffe0009798cd4: mov w9, #0xf4c
  0xfffffe0009751564: ldr x8, [x19, #0xc30]
- 0xfffffe0009751568: mov w9, #0xfe7
+ 0xfffffe0009798ce0: mov w9, #0xff4
  0xfffffe0009751570: ldr x8, [x19, #0xc30]
- 0xfffffe0009751574: mov w9, #0x102f
+ 0xfffffe0009798cec: mov w9, #0x103c
  0xfffffe000975157c: ldr x8, [x19, #0xc30]
- 0xfffffe0009751580: mov w9, #0xfde
+ 0xfffffe0009798cf8: mov w9, #0xfeb
  ... (14 changed ops total, truncated)
```
##### `0xfffffe0009751c84` → `0xfffffe00097993fc` (599 → 599 instrs — refs: 'dual-vc-llt-workaround-%d', 'filter-data-instance-%d', 'dapf-instance-%d')
```diff
  0xfffffe0009751cf8: mov x8, #0x0
- 0xfffffe0009751cfc: mov w9, #0x1730
+ 0xfffffe0009799474: mov w9, #0x1740
  0xfffffe0009751d80: mov x21, x0
- 0xfffffe0009751d84: ldr w8, [x19, #0x1728]
+ 0xfffffe00097994fc: ldr w8, [x19, #0x1738]
  0xfffffe0009751f7c: bl 0xfffffe000975e278
- 0xfffffe0009751f80: mov w8, #0x1730
+ 0xfffffe00097996f8: mov w8, #0x1740
  0xfffffe000975244c: ldp x28, x27, [sp], #0x60
- 0xfffffe0009752450: retabsppc 0xfffffe0009751c88
+ 0xfffffe0009799bc8: retabsppc 0xfffffe0009799400
  0xfffffe0009752454: ldr x8, [x19, #0xc30]
- 0xfffffe0009752458: mov w9, #0x12a7
+ 0xfffffe0009799bd0: mov w9, #0x12b4
  0xfffffe000975247c: ldp x10, x11, [x11]
- 0xfffffe0009752480: mov w12, #0x12d3
+ 0xfffffe0009799bf8: mov w12, #0x12e0
  0xfffffe00097524a8: ldp x11, x10, [x13, #0x8]
- 0xfffffe00097524ac: mov w12, #0x1358
+ 0xfffffe0009799c24: mov w12, #0x1365
  0xfffffe00097524d4: ldr x8, [x19, #0xc30]
- 0xfffffe00097524d8: mov w9, #0x1319
+ 0xfffffe0009799c50: mov w9, #0x1326
  0xfffffe00097524e0: ldr x8, [x19, #0xc30]
- 0xfffffe00097524e4: mov w9, #0x134c
+ 0xfffffe0009799c5c: mov w9, #0x1359
  0xfffffe00097524ec: ldr x8, [x19, #0xc30]
- 0xfffffe00097524f0: mov w9, #0x1348
+ 0xfffffe0009799c68: mov w9, #0x1355
  0xfffffe00097524f8: ldr x8, [x19, #0xc30]
- 0xfffffe00097524fc: mov w9, #0x1353
+ 0xfffffe0009799c74: mov w9, #0x1360
  0xfffffe000975251c: ldr x8, [x19, #0xc30]
- 0xfffffe0009752520: mov w9, #0x12a3
+ 0xfffffe0009799c98: mov w9, #0x12b0
  0xfffffe0009752528: ldr x8, [x19, #0xc30]
- 0xfffffe000975252c: mov w9, #0x12dc
+ 0xfffffe0009799ca4: mov w9, #0x12e9
  0xfffffe0009752554: ldr x8, [x19, #0xc30]
- 0xfffffe0009752558: mov w9, #0x12b0
+ 0xfffffe0009799cd0: mov w9, #0x12bd
  ... (14 changed ops total, truncated)
```
##### `0xfffffe000975648c` → `0xfffffe000979de58` (416 → 416 instrs — refs: 'SMMU', 'DART', ' after shutdown')
```diff
  0xfffffe0009756638: mov w9, #0x4000
- 0xfffffe000975663c: mov w10, #0x1890
+ 0xfffffe000979e008: mov w10, #0x18a0
  0xfffffe0009756670: mov w9, #0x1
- 0xfffffe0009756674: mov w10, #0x1818
+ 0xfffffe000979e040: mov w10, #0x1828
  0xfffffe0009756694: mov w9, #0x2
- 0xfffffe0009756698: mov w10, #0x1820
+ 0xfffffe000979e064: mov w10, #0x1830
  0xfffffe00097566b8: mov w9, #0x4
- 0xfffffe00097566bc: mov w10, #0x1828
+ 0xfffffe000979e088: mov w10, #0x1838
  0xfffffe00097566dc: mov w8, #0x1
- 0xfffffe00097566e0: mov w10, #0x1830
+ 0xfffffe000979e0ac: mov w10, #0x1840
  0xfffffe00097567ac: add sp, sp, #0xc0
- 0xfffffe00097567b0: retabsppc 0xfffffe0009756490
+ 0xfffffe000979e17c: retabsppc 0xfffffe000979de5c
  0xfffffe00097567c4: mov w8, #0x1
- 0xfffffe00097567c8: mov w10, #0x1838
+ 0xfffffe000979e194: mov w10, #0x1848
  0xfffffe00097567e4: ldrsw x16, [x17, x16, lsl #2]
- 0xfffffe00097567e8: adr x17, 0xfffffe00097567e8
+ 0xfffffe000979e1b4: adr x17, 0xfffffe000979e1b4
  0xfffffe00097567f8: mov w9, #0x20
- 0xfffffe00097567fc: mov w10, #0x1840
+ 0xfffffe000979e1c8: mov w10, #0x1850
  0xfffffe0009756810: mov w9, #0x2000
- 0xfffffe0009756814: mov w10, #0x1888
+ 0xfffffe000979e1e0: mov w10, #0x1898
  0xfffffe0009756828: mov w9, #0x800
- 0xfffffe000975682c: mov w10, #0x1878
+ 0xfffffe000979e1f8: mov w10, #0x1888
  0xfffffe0009756854: mov w9, #0x100000
- 0xfffffe0009756858: mov w10, #0x18a8
+ 0xfffffe000979e224: mov w10, #0x18b8
  0xfffffe000975686c: mov w9, #0x1000
- 0xfffffe0009756870: mov w10, #0x1880
+ 0xfffffe000979e23c: mov w10, #0x1890
  0xfffffe0009756888: mov w9, #0x400
- 0xfffffe000975688c: mov w10, #0x1870
+ 0xfffffe000979e258: mov w10, #0x1880
  ... (14 changed ops total, truncated)
```
##### `0xfffffe000975be48` → `0xfffffe00097a3814` (230 → 230 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed', '/AppleT8110DART.cpp')
```diff
  0xfffffe000975be58: add x29, sp, #0x20
- 0xfffffe000975be5c: mov w8, #0x1730
+ 0xfffffe00097a3828: mov w8, #0x1740
  0xfffffe000975bf04: mov w14, #0x70
- 0xfffffe000975bf08: ldr w16, [x0, #0x1728]
+ 0xfffffe00097a38d4: ldr w16, [x0, #0x1738]
  0xfffffe000975bf68: mov x3, x9
- 0xfffffe000975bf6c: ldr w16, [x0, #0x1728]
+ 0xfffffe00097a3938: ldr w16, [x0, #0x1738]
  0xfffffe000975bfc8: mov x3, x9
- 0xfffffe000975bfcc: ldr w16, [x0, #0x1728]
+ 0xfffffe00097a3998: ldr w16, [x0, #0x1738]
  0xfffffe000975c028: mov x3, x9
- 0xfffffe000975c02c: ldr w16, [x0, #0x1728]
+ 0xfffffe00097a39f8: ldr w16, [x0, #0x1738]
  0xfffffe000975c088: mov x3, x9
- 0xfffffe000975c08c: ldr w16, [x0, #0x1728]
+ 0xfffffe00097a3a58: ldr w16, [x0, #0x1738]
  0xfffffe000975c0f4: orr x4, x15, x14, lsl #4
- 0xfffffe000975c0f8: ldr w16, [x0, #0x1728]
+ 0xfffffe00097a3ac4: ldr w16, [x0, #0x1738]
  0xfffffe000975c158: add sp, sp, #0x30
- 0xfffffe000975c15c: retabsppc 0xfffffe000975be4c
+ 0xfffffe00097a3b28: retabsppc 0xfffffe00097a3818
  0xfffffe000975c160: ldr x8, [x0, #0xc30]
- 0xfffffe000975c164: mov w9, #0x4f0
+ 0xfffffe00097a3b30: mov w9, #0x4f3
  0xfffffe000975c184: ldr x8, [x0, #0xc30]
- 0xfffffe000975c188: mov w9, #0x4e9
+ 0xfffffe00097a3b54: mov w9, #0x4ec
  0xfffffe000975c190: ldr x8, [x0, #0xc30]
- 0xfffffe000975c194: mov w9, #0x4ea
+ 0xfffffe00097a3b60: mov w9, #0x4ed
  0xfffffe000975c19c: ldr x8, [x0, #0xc30]
- 0xfffffe000975c1a0: mov w9, #0x4eb
+ 0xfffffe00097a3b6c: mov w9, #0x4ee
  0xfffffe000975c1a8: ldr x8, [x0, #0xc30]
- 0xfffffe000975c1ac: mov w9, #0x4ec
+ 0xfffffe00097a3b78: mov w9, #0x4ef
  0xfffffe000975c1b4: ldr x8, [x0, #0xc30]
- 0xfffffe000975c1b8: mov w9, #0x4ed
+ 0xfffffe00097a3b84: mov w9, #0x4f0
  ... (14 changed ops total, truncated)
```
##### `0xfffffe00097525e0` → `0xfffffe0009799d58` (128 → 128 instrs — refs: 'clock-protection-slice-index', 'dart-ungang-shared-ps', '/AppleT8110DART.cpp')
```diff
  0xfffffe00097525fc: movi.2d v0, #0000000000000000
+ 0xfffffe0009799d78: str q0, [x0, #0x17f0]
  0xfffffe0009752604: str q0, [x0, #0x17d0]
- 0xfffffe0009752608: str q0, [x0, #0x17c0]
  0xfffffe0009752618: mov x19, x0
- 0xfffffe000975261c: ldr w8, [x0, #0x17b0]
+ 0xfffffe0009799d94: ldr w8, [x0, #0x17c0]
  0xfffffe0009752690: ldr w9, [x19, #0x14d8]
- 0xfffffe0009752694: ldr w10, [x19, #0x17b0]
+ 0xfffffe0009799e0c: ldr w10, [x19, #0x17c0]
  0xfffffe00097526c0: blraa x8, x16
- 0xfffffe00097526c4: ldr w14, [x19, #0x17b0]
+ 0xfffffe0009799e3c: ldr w14, [x19, #0x17c0]
  0xfffffe0009752730: b.ne 0xfffffe00097526fc
- 0xfffffe0009752734: ldr w14, [x19, #0x17b0]
+ 0xfffffe0009799eac: ldr w14, [x19, #0x17c0]
  0xfffffe00097527a0: add sp, sp, #0x50
- 0xfffffe00097527a4: retabsppc 0xfffffe00097525e4
+ 0xfffffe0009799f1c: retabsppc 0xfffffe0009799d5c
  0xfffffe00097527a8: ldr x8, [x19, #0xc30]
- 0xfffffe00097527ac: mov w9, #0x14e7
+ 0xfffffe0009799f24: mov w9, #0x14f4
  0xfffffe00097527d4: ldr x8, [x19, #0xc30]
- 0xfffffe00097527d8: mov w9, #0x14dd
+ 0xfffffe0009799f50: mov w9, #0x14ea
```
##### `0xfffffe0009754508` → `0xfffffe000979be94` (177 → 177 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0009754724: add sp, sp, #0xa0
- 0xfffffe0009754728: retabsppc 0xfffffe000975450c
+ 0xfffffe000979c0b4: retabsppc 0xfffffe000979be98
  0xfffffe000975472c: ldr x8, [x19, #0xc30]
- 0xfffffe0009754730: mov w9, #0x3d1
+ 0xfffffe000979c0bc: mov w9, #0x3e6
  0xfffffe0009754738: ldr x8, [x19, #0xc30]
- 0xfffffe000975473c: mov w9, #0x3cc
+ 0xfffffe000979c0c8: mov w9, #0x3e1
  0xfffffe0009754744: ldr x8, [x19, #0xc30]
- 0xfffffe0009754748: mov w9, #0x3d0
+ 0xfffffe000979c0d4: mov w9, #0x3e5
  0xfffffe0009754750: ldr x8, [x19, #0xc30]
- 0xfffffe0009754754: mov w9, #0x3d5
+ 0xfffffe000979c0e0: mov w9, #0x3ea
  0xfffffe000975476c: ldr x8, [x19, #0xc30]
- 0xfffffe0009754770: mov w9, #0x3fa
+ 0xfffffe000979c0fc: mov w9, #0x40f
  0xfffffe0009754790: ldr x8, [x19, #0xc30]
- 0xfffffe0009754794: mov w9, #0x3ff
+ 0xfffffe000979c120: mov w9, #0x414
  0xfffffe00097547b4: ldr x8, [x19, #0xc30]
- 0xfffffe00097547b8: mov w9, #0x3ef
+ 0xfffffe000979c144: mov w9, #0x404
  0xfffffe00097547c0: ldr x8, [x19, #0xc30]
- 0xfffffe00097547c4: mov w9, #0x3f3
+ 0xfffffe000979c150: mov w9, #0x408
```
##### `0xfffffe0009757f3c` → `0xfffffe000979f908` (339 → 339 instrs — refs: 'AppleT8110DART.cpp', 'no ', '"%s (%p): Secondary exception DART instance %u %sSID %d" @%s')
```diff
  0xfffffe0009758098: ldr x8, [x19, #0xc30]
- 0xfffffe000975809c: mov w9, #0xade
+ 0xfffffe000979fa68: mov w9, #0xaf3
  0xfffffe0009758378: add sp, sp, #0x150
- 0xfffffe000975837c: retabsppc 0xfffffe0009757f40
+ 0xfffffe000979fd48: retabsppc 0xfffffe000979f90c
  0xfffffe0009758380: ldr x8, [x19, #0xc30]
- 0xfffffe0009758384: mov w9, #0xabc
+ 0xfffffe000979fd50: mov w9, #0xad1
  0xfffffe000975838c: ldr x8, [x19, #0xc30]
- 0xfffffe0009758390: mov w9, #0xabd
+ 0xfffffe000979fd5c: mov w9, #0xad2
  0xfffffe0009758398: ldr x8, [x19, #0xc30]
- 0xfffffe000975839c: mov w9, #0xabe
+ 0xfffffe000979fd68: mov w9, #0xad3
  0xfffffe00097583a4: ldr x8, [x19, #0xc30]
- 0xfffffe00097583a8: mov w9, #0xabf
+ 0xfffffe000979fd74: mov w9, #0xad4
  0xfffffe00097583cc: ldr x8, [x19, #0xc30]
- 0xfffffe00097583d0: mov w9, #0xae1
+ 0xfffffe000979fd9c: mov w9, #0xaf6
  0xfffffe00097583f0: ldr x8, [x19, #0xc30]
- 0xfffffe00097583f4: mov w9, #0xb02
+ 0xfffffe000979fdc0: mov w9, #0xb17
  0xfffffe0009758448: ldr x8, [x28]
- 0xfffffe000975844c: mov w9, #0xb2c
+ 0xfffffe000979fe18: mov w9, #0xb41
```
##### `0xfffffe0009753e48` → `0xfffffe000979b7d4` (154 → 154 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009753f4c: b.lo 0xfffffe0009753f34
- 0xfffffe0009753f50: ldr w8, [x19, #0x16a4]
+ 0xfffffe000979b8dc: ldr w8, [x19, #0x16b0]
  0xfffffe0009753f68: add w20, w20, #0x1
- 0xfffffe0009753f6c: ldr w8, [x19, #0x16a4]
+ 0xfffffe000979b8f8: ldr w8, [x19, #0x16b0]
  0xfffffe0009753f74: b.lo 0xfffffe0009753f5c
- 0xfffffe0009753f78: ldr w8, [x19, #0x1728]
+ 0xfffffe000979b904: ldr w8, [x19, #0x1738]
  0xfffffe0009753f90: add w20, w20, #0x1
- 0xfffffe0009753f94: ldr w8, [x19, #0x1728]
+ 0xfffffe000979b920: ldr w8, [x19, #0x1738]
  0xfffffe0009754078: add sp, sp, #0x50
- 0xfffffe000975407c: retabsppc 0xfffffe0009753e4c
+ 0xfffffe000979ba08: retabsppc 0xfffffe000979b7d8
  0xfffffe0009754080: ldr x8, [x19, #0xc30]
- 0xfffffe0009754084: mov w9, #0xcaf
+ 0xfffffe000979ba10: mov w9, #0xcc4
  0xfffffe00097540a4: ldr x8, [x19, #0xc30]
- 0xfffffe00097540a8: mov w9, #0xc98
+ 0xfffffe000979ba34: mov w9, #0xcad
```
##### `0xfffffe00097547cc` → `0xfffffe000979c158` (189 → 189 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffe00097549c0: add sp, sp, #0xd0
- 0xfffffe00097549c4: retabsppc 0xfffffe00097547d0
+ 0xfffffe000979c350: retabsppc 0xfffffe000979c15c
  0xfffffe00097549c8: ldr x8, [x19, #0xc30]
- 0xfffffe00097549cc: mov w9, #0x40e
+ 0xfffffe000979c358: mov w9, #0x423
  0xfffffe00097549fc: ldr x8, [x19, #0xc30]
- 0xfffffe0009754a00: mov w9, #0x439
+ 0xfffffe000979c38c: mov w9, #0x44e
  0xfffffe0009754a24: ldr x8, [x19, #0xc30]
- 0xfffffe0009754a28: mov w9, #0x45d
+ 0xfffffe000979c3b4: mov w9, #0x472
  0xfffffe0009754a48: ldr x8, [x19, #0xc30]
- 0xfffffe0009754a4c: mov w9, #0x424
+ 0xfffffe000979c3d8: mov w9, #0x439
  0xfffffe0009754a7c: ldr x8, [x19, #0xc30]
- 0xfffffe0009754a80: mov w9, #0x434
+ 0xfffffe000979c40c: mov w9, #0x449
  0xfffffe0009754a90: add x9, x9, #0x91
- 0xfffffe0009754a94: mov w10, #0x445
+ 0xfffffe000979c420: mov w10, #0x45a
```
##### `0xfffffe0009755618` → `0xfffffe000979cfe4` (216 → 216 instrs — refs: 'AppleT8110DART.cpp', '"%s (%p): Segment table changed: md %p page %#x segmentRefs[', '/AppleT8110DART.cpp')
```diff
  0xfffffe0009755758: add sp, sp, #0xc0
- 0xfffffe000975575c: retabsppc 0xfffffe000975561c
+ 0xfffffe000979d128: retabsppc 0xfffffe000979cfe8
  0xfffffe00097558a4: ldr x8, [x19, #0xc30]
- 0xfffffe00097558a8: mov w9, #0x62d
+ 0xfffffe000979d274: mov w9, #0x642
  0xfffffe00097558b0: ldr x8, [x19, #0xc30]
- 0xfffffe00097558b4: mov w9, #0x667
+ 0xfffffe000979d280: mov w9, #0x67c
  0xfffffe00097558bc: ldr x8, [x19, #0xc30]
- 0xfffffe00097558c0: mov w9, #0x62f
+ 0xfffffe000979d28c: mov w9, #0x644
  0xfffffe00097558e4: ldr x9, [x12]
- 0xfffffe00097558e8: mov w11, #0x673
+ 0xfffffe000979d2b4: mov w11, #0x688
  0xfffffe0009755918: ldr x8, [x19, #0xc30]
- 0xfffffe000975591c: mov w9, #0x655
+ 0xfffffe000979d2e8: mov w9, #0x66a
  0xfffffe0009755948: ldr x10, [x11]
- 0xfffffe000975594c: mov w12, #0x65b
+ 0xfffffe000979d318: mov w12, #0x670
```
##### `0xfffffe0009751b08` → `0xfffffe0009799280` (95 → 95 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009751b48: mov x8, #0x0
- 0xfffffe0009751b4c: mov w9, #0x16a8
+ 0xfffffe00097992c4: mov w9, #0x16b8
  0xfffffe0009751b88: bl 0xfffffe000975e278
- 0xfffffe0009751b8c: mov w8, #0x16a8
+ 0xfffffe0009799304: mov w8, #0x16b8
  0xfffffe0009751c40: add sp, sp, #0x60
- 0xfffffe0009751c44: retabsppc 0xfffffe0009751b0c
+ 0xfffffe00097993bc: retabsppc 0xfffffe0009799284
  0xfffffe0009751c48: ldr x8, [x20, #0xc30]
- 0xfffffe0009751c4c: mov w9, #0x142e
+ 0xfffffe00097993c4: mov w9, #0x143b
  0xfffffe0009751c6c: ldr x8, [x20, #0xc30]
- 0xfffffe0009751c70: mov w9, #0x142a
+ 0xfffffe00097993e8: mov w9, #0x1437
  0xfffffe0009751c78: ldr x8, [x20, #0xc30]
- 0xfffffe0009751c7c: mov w9, #0x1435
+ 0xfffffe00097993f4: mov w9, #0x1442
```
##### `0xfffffe000975389c` → `0xfffffe000979b228` (109 → 109 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffe00097539d8: add sp, sp, #0x60
- 0xfffffe00097539dc: retabsppc 0xfffffe00097538a0
+ 0xfffffe000979b368: retabsppc 0xfffffe000979b22c
  0xfffffe00097539e0: ldr x8, [x19, #0xc30]
- 0xfffffe00097539e4: mov w9, #0x270
+ 0xfffffe000979b370: mov w9, #0x285
  0xfffffe00097539ec: ldr x8, [x19, #0xc30]
- 0xfffffe00097539f0: mov w9, #0x279
+ 0xfffffe000979b37c: mov w9, #0x28e
  0xfffffe00097539f8: ldr x8, [x19, #0xc30]
- 0xfffffe00097539fc: mov w9, #0x27a
+ 0xfffffe000979b388: mov w9, #0x28f
  0xfffffe0009753a04: ldr x8, [x19, #0xc30]
- 0xfffffe0009753a08: mov w9, #0x27b
+ 0xfffffe000979b394: mov w9, #0x290
  0xfffffe0009753a28: ldr x8, [x19, #0xc30]
- 0xfffffe0009753a2c: mov w9, #0x26c
+ 0xfffffe000979b3b8: mov w9, #0x281
```
##### `0xfffffe0009754264` → `0xfffffe000979bbf0` (144 → 144 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0009754420: add sp, sp, #0x90
- 0xfffffe0009754424: retabsppc 0xfffffe0009754268
+ 0xfffffe000979bdb0: retabsppc 0xfffffe000979bbf4
  0xfffffe0009754428: ldr x8, [x19, #0xc30]
- 0xfffffe000975442c: mov w9, #0x391
+ 0xfffffe000979bdb8: mov w9, #0x3a6
  0xfffffe0009754444: ldr x8, [x19, #0xc30]
- 0xfffffe0009754448: mov w9, #0x3b6
+ 0xfffffe000979bdd4: mov w9, #0x3cb
  0xfffffe0009754468: ldr x8, [x19, #0xc30]
- 0xfffffe000975446c: mov w9, #0x3bb
+ 0xfffffe000979bdf8: mov w9, #0x3d0
  0xfffffe000975448c: ldr x8, [x19, #0xc30]
- 0xfffffe0009754490: mov w9, #0x3ab
+ 0xfffffe000979be1c: mov w9, #0x3c0
  0xfffffe0009754498: ldr x8, [x19, #0xc30]
- 0xfffffe000975449c: mov w9, #0x3af
+ 0xfffffe000979be28: mov w9, #0x3c4
```
##### `0xfffffe0009758928` → `0xfffffe00097a02f4` (47 → 47 instrs)
```diff
  0xfffffe0009758964: b.lo 0xfffffe000975894c
- 0xfffffe0009758968: ldr w8, [x19, #0x16a4]
+ 0xfffffe00097a0334: ldr w8, [x19, #0x16b0]
  0xfffffe0009758970: mov x20, #0x0
- 0xfffffe0009758974: mov w9, #0x16a8
+ 0xfffffe00097a0340: mov w9, #0x16b8
  0xfffffe0009758994: str w0, [x22]
- 0xfffffe0009758998: ldr w8, [x19, #0x16a4]
+ 0xfffffe00097a0364: ldr w8, [x19, #0x16b0]
  0xfffffe00097589a4: b.lo 0xfffffe000975897c
- 0xfffffe00097589a8: ldr w8, [x19, #0x1728]
+ 0xfffffe00097a0374: ldr w8, [x19, #0x1738]
  0xfffffe00097589c0: add w20, w20, #0x1
- 0xfffffe00097589c4: ldr w8, [x19, #0x1728]
+ 0xfffffe00097a0390: ldr w8, [x19, #0x1738]
  0xfffffe00097589d8: ldp x22, x21, [sp], #0x30
- 0xfffffe00097589dc: autibsppc 0xfffffe0009758928
+ 0xfffffe00097a03a8: autibsppc 0xfffffe00097a02f4
```
##### `0xfffffe00097593a0` → `0xfffffe00097a0d6c` (2709 → 2709 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe00097593f8: ldr x23, [x10]
- 0xfffffe00097593fc: ldr w10, [x0, #0x16a4]
+ 0xfffffe00097a0dc8: ldr w10, [x0, #0x16b0]
  0xfffffe0009759404: mov x8, #0x0
- 0xfffffe0009759408: mov w9, #0x16a8
+ 0xfffffe00097a0dd4: mov w9, #0x16b8
  0xfffffe000975aed4: add sp, sp, #0x90
- 0xfffffe000975aed8: retabsppc 0xfffffe00097593a4
+ 0xfffffe00097a28a4: retabsppc 0xfffffe00097a0d70
  0xfffffe000975bdb8: ldr x8, [x19, #0xc30]
- 0xfffffe000975bdbc: mov w9, #0x390
+ 0xfffffe00097a3788: mov w9, #0x393
  0xfffffe000975bdc4: ldr x8, [x19, #0xc30]
- 0xfffffe000975bdc8: mov w9, #0x3a2
+ 0xfffffe00097a3794: mov w9, #0x3a5
  0xfffffe000975bdd0: ldr x8, [x19, #0xc30]
- 0xfffffe000975bdd4: mov w9, #0x39c
+ 0xfffffe00097a37a0: mov w9, #0x39f
```
##### `0xfffffe000975c7ec` → `0xfffffe00097a4230` (140 → 140 instrs — refs: 'still', 'not', '_gapfAssertState')
```diff
  0xfffffe000975c820: mov x19, x0
- 0xfffffe000975c824: ldr w8, [x0, #0x17b0]
+ 0xfffffe00097a4268: ldr w8, [x0, #0x17c0]
  0xfffffe000975c844: add x25, x19, x9
- 0xfffffe000975c848: mov w9, #0x17c0
+ 0xfffffe00097a428c: mov w9, #0x17d0
  0xfffffe000975c974: b.lo 0xfffffe000975c894
- 0xfffffe000975c978: ldr w8, [x19, #0x17b0]
+ 0xfffffe00097a43bc: ldr w8, [x19, #0x17c0]
  0xfffffe000975c9a0: add sp, sp, #0xc0
- 0xfffffe000975c9a4: retabsppc 0xfffffe000975c7f0
+ 0xfffffe00097a43e8: retabsppc 0xfffffe00097a4234
  0xfffffe000975c9a8: ldr x8, [x19, #0xc30]
- 0xfffffe000975c9ac: mov w9, #0x50d
+ 0xfffffe00097a43f0: mov w9, #0x514
  0xfffffe000975c9ec: blraa x8, x16
- 0xfffffe000975c9f0: mov w8, #0x153c
+ 0xfffffe00097a4434: mov w8, #0x1584
```
##### `0xfffffe000975cf1c` → `0xfffffe00097a4960` (110 → 110 instrs — refs: 'AppleT8110DART.cpp', '"%s (%p): Instance %d SID %d TTBR (0x%08x) is not valid" @%s', '"%s (%p): Instance %d SID %d TTBR (0x%08x) PA 0x%016llx != e')
```diff
  0xfffffe000975d010: add sp, sp, #0x90
- 0xfffffe000975d014: retabsppc 0xfffffe000975cf20
+ 0xfffffe00097a4a58: retabsppc 0xfffffe00097a4964
  0xfffffe000975d018: ldr x8, [x19, #0xc30]
- 0xfffffe000975d01c: mov w9, #0xdbe
+ 0xfffffe00097a4a60: mov w9, #0xdcb
  0xfffffe000975d04c: ldr x10, [x10, #0x18]
- 0xfffffe000975d050: mov w11, #0xdc5
+ 0xfffffe00097a4a94: mov w11, #0xdd2
  0xfffffe000975d07c: ldr x8, [x19, #0xc30]
- 0xfffffe000975d080: mov w9, #0xdb5
+ 0xfffffe00097a4ac4: mov w9, #0xdc2
  0xfffffe000975d0a4: ldr x8, [x19, #0xc30]
- 0xfffffe000975d0a8: mov w9, #0xda3
+ 0xfffffe00097a4aec: mov w9, #0xdb0
  0xfffffe000975d0b0: ldr x8, [x19, #0xc30]
- 0xfffffe000975d0b4: mov w9, #0xda4
+ 0xfffffe00097a4af8: mov w9, #0xdb1
```
##### `0xfffffe00097527e0` → `0xfffffe0009799f58` (72 → 72 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000975282c: bl 0xfffffe000975e278
- 0xfffffe0009752830: mov w8, #0x17c0
+ 0xfffffe0009799fa8: mov w8, #0x17d0
  0xfffffe00097528bc: add sp, sp, #0x50
- 0xfffffe00097528c0: retabsppc 0xfffffe00097527e4
+ 0xfffffe000979a038: retabsppc 0xfffffe0009799f5c
  0xfffffe00097528c4: ldr x8, [x19, #0xc30]
- 0xfffffe00097528c8: mov w9, #0x1501
+ 0xfffffe000979a040: mov w9, #0x1549
  0xfffffe00097528d0: ldr x8, [x19, #0xc30]
- 0xfffffe00097528d4: mov w9, #0x1506
+ 0xfffffe000979a04c: mov w9, #0x154e
  0xfffffe00097528dc: ldr x8, [x19, #0xc30]
- 0xfffffe00097528e0: mov w9, #0x150c
+ 0xfffffe000979a058: mov w9, #0x1554
```
##### `0xfffffe000975336c` → `0xfffffe000979acf8` (74 → 74 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009753444: add sp, sp, #0x60
- 0xfffffe0009753448: retabsppc 0xfffffe0009753370
+ 0xfffffe000979add4: retabsppc 0xfffffe000979acfc
  0xfffffe000975344c: ldr x8, [x19, #0xc30]
- 0xfffffe0009753450: mov w9, #0x23f
+ 0xfffffe000979addc: mov w9, #0x254
  0xfffffe0009753458: ldr x8, [x19, #0xc30]
- 0xfffffe000975345c: mov w9, #0x241
+ 0xfffffe000979ade8: mov w9, #0x256
  0xfffffe0009753464: ldr x8, [x19, #0xc30]
- 0xfffffe0009753468: mov w9, #0x240
+ 0xfffffe000979adf4: mov w9, #0x255
  0xfffffe0009753470: ldr x8, [x19, #0xc30]
- 0xfffffe0009753474: mov w9, #0x242
+ 0xfffffe000979ae00: mov w9, #0x257
```
##### `0xfffffe0009753a50` → `0xfffffe000979b3dc` (140 → 140 instrs — refs: 'AppleT8110DART.cpp', '"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d', '/AppleT8110DART.cpp')
```diff
  0xfffffe0009753b18: ldr x8, [x19, #0xc30]
- 0xfffffe0009753b1c: mov w9, #0x29b
+ 0xfffffe000979b4a8: mov w9, #0x2b0
  0xfffffe0009753c20: add sp, sp, #0x60
- 0xfffffe0009753c24: retabsppc 0xfffffe0009753a54
+ 0xfffffe000979b5b0: retabsppc 0xfffffe000979b3e0
  0xfffffe0009753c28: ldr x8, [x19, #0xc30]
- 0xfffffe0009753c2c: mov w9, #0x289
+ 0xfffffe000979b5b8: mov w9, #0x29e
  0xfffffe0009753c4c: ldr x8, [x19, #0xc30]
- 0xfffffe0009753c50: mov w9, #0x28f
+ 0xfffffe000979b5dc: mov w9, #0x2a4
  0xfffffe0009753c74: ldr x8, [x19, #0xc30]
- 0xfffffe0009753c78: mov w9, #0x2a8
+ 0xfffffe000979b604: mov w9, #0x2bd
```
##### `0xfffffe0009754ac0` → `0xfffffe000979c44c` (110 → 110 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0009754c00: add sp, sp, #0x60
- 0xfffffe0009754c04: retabsppc 0xfffffe0009754ac4
+ 0xfffffe000979c590: retabsppc 0xfffffe000979c450
  0xfffffe0009754c08: ldr x8, [x19, #0xc30]
- 0xfffffe0009754c0c: mov w9, #0x469
+ 0xfffffe000979c598: mov w9, #0x47e
  0xfffffe0009754c3c: ldr x8, [x19, #0xc30]
- 0xfffffe0009754c40: mov w9, #0x489
+ 0xfffffe000979c5cc: mov w9, #0x49e
  0xfffffe0009754c60: ldr x8, [x19, #0xc30]
- 0xfffffe0009754c64: mov w9, #0x47b
+ 0xfffffe000979c5f0: mov w9, #0x490
  0xfffffe0009754c6c: ldr x8, [x19, #0xc30]
- 0xfffffe0009754c70: mov w9, #0x47f
+ 0xfffffe000979c5fc: mov w9, #0x494
```
##### `0xfffffe0009755f4c` → `0xfffffe000979d918` (336 → 336 instrs — refs: 'write', 'read', ' after shutdown')
```diff
  0xfffffe00097562e4: ldp x28, x27, [sp], #0x60
- 0xfffffe00097562e8: retabsppc 0xfffffe0009755f50
+ 0xfffffe000979dcb4: retabsppc 0xfffffe000979d91c
  0xfffffe00097563e4: ldr x8, [x19, #0xc30]
- 0xfffffe00097563e8: mov w9, #0x860
+ 0xfffffe000979ddb4: mov w9, #0x875
  0xfffffe00097563f4: ldr x8, [x19, #0xc30]
- 0xfffffe00097563f8: mov w9, #0x8df
+ 0xfffffe000979ddc4: mov w9, #0x8f4
  0xfffffe0009756414: bl 0xfffffe000975e2f8
- 0xfffffe0009756418: mov w8, #0x8d9
+ 0xfffffe000979dde4: mov w8, #0x8ee
  0xfffffe000975644c: ldp w15, w16, [sp, #0xb8]
- 0xfffffe0009756450: mov w17, #0x8d4
+ 0xfffffe000979de1c: mov w17, #0x8e9
```
##### `0xfffffe0009751834` → `0xfffffe0009798fac` (152 → 152 instrs — refs: 'dart-tunables-instance-%d', '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009751a4c: add sp, sp, #0x90
- 0xfffffe0009751a50: retabsppc 0xfffffe0009751838
+ 0xfffffe00097991c8: retabsppc 0xfffffe0009798fb0
  0xfffffe0009751a54: ldr x8, [x19, #0xc30]
- 0xfffffe0009751a58: mov w9, #0x1055
+ 0xfffffe00097991d0: mov w9, #0x1062
  0xfffffe0009751a60: ldr x8, [x19, #0xc30]
- 0xfffffe0009751a64: mov w9, #0x105b
+ 0xfffffe00097991dc: mov w9, #0x1068
  0xfffffe0009751a70: ldr x8, [x19, #0xc30]
- 0xfffffe0009751a74: mov w9, #0x1069
+ 0xfffffe00097991ec: mov w9, #0x1076
```
##### `0xfffffe0009753494` → `0xfffffe000979ae20` (168 → 168 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe00097536f0: add sp, sp, #0x60
- 0xfffffe00097536f4: retabsppc 0xfffffe0009753498
+ 0xfffffe000979b080: retabsppc 0xfffffe000979ae24
  0xfffffe00097536f8: ldr x8, [x20, #0xc30]
- 0xfffffe00097536fc: mov w9, #0x2d0
+ 0xfffffe000979b088: mov w9, #0x2e5
  0xfffffe0009753704: ldr x8, [x20, #0xc30]
- 0xfffffe0009753708: mov w9, #0x2e6
+ 0xfffffe000979b094: mov w9, #0x2fb
  0xfffffe0009753710: ldr x8, [x20, #0xc30]
- 0xfffffe0009753714: mov w9, #0x2d7
+ 0xfffffe000979b0a0: mov w9, #0x2ec
```
##### `0xfffffe0009755ac4` → `0xfffffe000979d490` (290 → 290 instrs — refs: 'SMMU', 'DART', ' after shutdown')
```diff
  0xfffffe0009755cac: add sp, sp, #0xd0
- 0xfffffe0009755cb0: retabsppc 0xfffffe0009755ac8
+ 0xfffffe000979d67c: retabsppc 0xfffffe000979d494
  0xfffffe0009755e88: ldr w9, [x22, #0x10]
- 0xfffffe0009755e8c: mov w10, #0x6f6
+ 0xfffffe000979d858: mov w10, #0x70b
  0xfffffe0009755ec4: ldr x8, [x19, #0xc30]
- 0xfffffe0009755ec8: mov w9, #0x71e
+ 0xfffffe000979d894: mov w9, #0x733
  0xfffffe0009755f10: ldr w9, [x22, #0x10]
- 0xfffffe0009755f14: mov w10, #0x750
+ 0xfffffe000979d8e0: mov w10, #0x765
```
##### `0xfffffe0009758aa0` → `0xfffffe00097a046c` (44 → 44 instrs)
```diff
  0xfffffe0009758b04: b.ne 0xfffffe0009758b3c
- 0xfffffe0009758b08: ldr w8, [x19, #0x16a4]
+ 0xfffffe00097a04d4: ldr w8, [x19, #0x16b0]
  0xfffffe0009758b20: add w20, w20, #0x1
- 0xfffffe0009758b24: ldr w8, [x19, #0x16a4]
+ 0xfffffe00097a04f0: ldr w8, [x19, #0x16b0]
  0xfffffe0009758b34: ldp x20, x19, [sp], #0x20
- 0xfffffe0009758b38: retabsppc 0xfffffe0009758aa4
+ 0xfffffe00097a0504: retabsppc 0xfffffe00097a0470
  0xfffffe0009758b44: ldp x20, x19, [sp], #0x20
- 0xfffffe0009758b48: autibsppc 0xfffffe0009758aa4
+ 0xfffffe00097a0514: autibsppc 0xfffffe00097a0470
```
##### `0xfffffe0009758f64` → `0xfffffe00097a0930` (105 → 105 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed', '/AppleT8110DART.cpp')
```diff
  0xfffffe0009758f88: add x29, sp, #0x70
- 0xfffffe0009758f8c: mov w8, #0x16a8
+ 0xfffffe00097a0958: mov w8, #0x16b8
  0xfffffe00097590c8: add sp, sp, #0x80
- 0xfffffe00097590cc: retabsppc 0xfffffe0009758f68
+ 0xfffffe00097a0a98: retabsppc 0xfffffe00097a0934
  0xfffffe00097590d0: ldr x8, [x19, #0xc30]
- 0xfffffe00097590d4: mov w9, #0x4c8
+ 0xfffffe00097a0aa0: mov w9, #0x4cb
  0xfffffe00097590f4: ldr x8, [x19, #0xc30]
- 0xfffffe00097590f8: mov w9, #0x148c
+ 0xfffffe00097a0ac4: mov w9, #0x1499
```
##### `0xfffffe000975c1e0` → `0xfffffe00097a3bac` (101 → 101 instrs — refs: 'AppleT8110DART.cpp', '"%s[%d]: full bypass mode not supported and bypass-%d proper', '"%s[%d]: page size is incorrectly configured: config %#x act')
```diff
  0xfffffe000975c2e4: add sp, sp, #0x60
- 0xfffffe000975c2e8: retabsppc 0xfffffe000975c1e4
+ 0xfffffe00097a3cb4: retabsppc 0xfffffe00097a3bb0
  0xfffffe000975c2ec: ldr x8, [x20, #0xc30]
- 0xfffffe000975c2f0: mov w9, #0x1091
+ 0xfffffe00097a3cbc: mov w9, #0x109e
  0xfffffe000975c320: ldr w10, [x20, #0x9a4]
- 0xfffffe000975c324: mov w11, #0x107e
+ 0xfffffe00097a3cf0: mov w11, #0x108b
  0xfffffe000975c350: add x9, x9, #0x91
- 0xfffffe000975c354: mov w10, #0x1086
+ 0xfffffe00097a3d20: mov w10, #0x1093
```
##### `0xfffffe000975c374` → `0xfffffe00097a3d40` (112 → 112 instrs — refs: '_dartInitializeStateCapture', 'AppleT8110DART', '(%s) %s::%s: DART state capture %p\n')
```diff
  0xfffffe000975c4f0: add sp, sp, #0x50
- 0xfffffe000975c4f4: retabsppc 0xfffffe000975c378
+ 0xfffffe00097a3ec0: retabsppc 0xfffffe00097a3d44
  0xfffffe000975c4f8: ldr x8, [x19, #0xc30]
- 0xfffffe000975c4fc: mov w9, #0x119e
+ 0xfffffe00097a3ec8: mov w9, #0x11ab
  0xfffffe000975c504: ldr x8, [x19, #0xc30]
- 0xfffffe000975c508: mov w9, #0x11a6
+ 0xfffffe00097a3ed4: mov w9, #0x11b3
  0xfffffe000975c510: ldr x8, [x19, #0xc30]
- 0xfffffe000975c514: mov w9, #0x11ab
+ 0xfffffe00097a3ee0: mov w9, #0x11b8
```
##### `0xfffffe000975c534` → `0xfffffe00097a3f00` (124 → 124 instrs — refs: '_smmuInitializeStateCapture', 'AppleT8110DART', '(%s) %s::%s: SMMU state capture %p\n')
```diff
  0xfffffe000975c558: mov x19, x0
- 0xfffffe000975c55c: mov w8, #0x16a8
+ 0xfffffe00097a3f28: mov w8, #0x16b8
  0xfffffe000975c6d8: add sp, sp, #0x50
- 0xfffffe000975c6dc: retabsppc 0xfffffe000975c538
+ 0xfffffe00097a40a8: retabsppc 0xfffffe00097a3f04
  0xfffffe000975c6f4: ldr x8, [x19, #0xc30]
- 0xfffffe000975c6f8: mov w9, #0x1443
+ 0xfffffe00097a40c4: mov w9, #0x1450
  0xfffffe000975c700: ldr x8, [x19, #0xc30]
- 0xfffffe000975c704: mov w9, #0x1463
+ 0xfffffe00097a40d0: mov w9, #0x1470
```
##### `0xfffffe0009752fd4` → `0xfffffe000979a960` (85 → 85 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe00097530f0: add sp, sp, #0x50
- 0xfffffe00097530f4: retabsppc 0xfffffe0009752fd8
+ 0xfffffe000979aa80: retabsppc 0xfffffe000979a964
  0xfffffe00097530f8: ldr x8, [x21, #0xc30]
- 0xfffffe00097530fc: mov w9, #0x1d1
+ 0xfffffe000979aa88: mov w9, #0x1e6
  0xfffffe000975311c: ldr x8, [x21, #0xc30]
- 0xfffffe0009753120: mov w9, #0x1e4
+ 0xfffffe000979aaac: mov w9, #0x1f9
```
##### `0xfffffe0009753734` → `0xfffffe000979b0c0` (90 → 90 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009753864: add sp, sp, #0x50
- 0xfffffe0009753868: retabsppc 0xfffffe0009753738
+ 0xfffffe000979b1f4: retabsppc 0xfffffe000979b0c4
  0xfffffe000975386c: ldr x8, [x19, #0xc30]
- 0xfffffe0009753870: mov w9, #0x325
+ 0xfffffe000979b1fc: mov w9, #0x33a
  0xfffffe0009753878: ldr x8, [x19, #0xc30]
- 0xfffffe000975387c: mov w9, #0x359
+ 0xfffffe000979b208: mov w9, #0x36e
```
##### `0xfffffe0009753c80` → `0xfffffe000979b60c` (43 → 43 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffe0009753cdc: add sp, sp, #0x30
- 0xfffffe0009753ce0: retabsppc 0xfffffe0009753c84
+ 0xfffffe000979b66c: retabsppc 0xfffffe000979b610
  0xfffffe0009753ce4: ldr x8, [x0, #0xc30]
- 0xfffffe0009753ce8: mov w9, #0x10a8
+ 0xfffffe000979b674: mov w9, #0x10b5
  0xfffffe0009753d08: ldr x9, [x0, #0xc30]
- 0xfffffe0009753d0c: mov w10, #0x10c9
+ 0xfffffe000979b698: mov w10, #0x10d6
```
##### `0xfffffe0009754ec4` → `0xfffffe000979c850` (261 → 261 instrs — refs: '_interruptAction', 'AppleT8110DART', '(%s) %s::%s: DART interrupt while dirty shutdown is in progr')
```diff
  0xfffffe0009755294: add sp, sp, #0xa0
- 0xfffffe0009755298: retabsppc 0xfffffe0009754ec8
+ 0xfffffe000979cc24: retabsppc 0xfffffe000979c854
  0xfffffe000975529c: ldr x8, [x19, #0xc30]
- 0xfffffe00097552a0: mov w9, #0xc00
+ 0xfffffe000979cc2c: mov w9, #0xc15
  0xfffffe00097552cc: ldr x8, [x19, #0xc30]
- 0xfffffe00097552d0: mov w9, #0xc29
+ 0xfffffe000979cc5c: mov w9, #0xc3e
```
</details>

#### Added Functions (3)

| New VA | Instrs | Referenced Strings |
| :--- | ---: | :--- |
| `0xfffffe000979a078` | `117` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097a41b8` | `15` | — |
| `0xfffffe00097a41f4` | `15` | — |

## `com.apple.driver.AudioSharedDARTMapperProxy` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe0007d96840` → `0xfffffe0007da4c10`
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
| `0xfffffe000a8fc570` | `0xfffffe000a9478c0` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a8fc5c4` | `0xfffffe000a947914` | `15 → 15` | `1` | — |
| `0xfffffe000a8fc600` | `0xfffffe000a947950` | `15 → 15` | `1` | — |
| `0xfffffe000a8fc63c` | `0xfffffe000a94798c` | `38 → 38` | `1` | — |
| `0xfffffe000a8fc6d4` | `0xfffffe000a947a24` | `38 → 38` | `1` | — |
| `0xfffffe000a8fc76c` | `0xfffffe000a947abc` | `15 → 15` | `1` | — |
| `0xfffffe000a8fc7d0` | `0xfffffe000a947b20` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a8fc81c` | `0xfffffe000a947b6c` | `28 → 28` | `1` | — |
| `0xfffffe000a8fc8a0` | `0xfffffe000a947bf0` | `24 → 24` | `1` | — |
| `0xfffffe000a8fc900` | `0xfffffe000a947c50` | `24 → 24` | `1` | — |
| `0xfffffe000a8fc960` | `0xfffffe000a947cb0` | `156 → 156` | `1` | — |
| `0xfffffe000a8fcbd0` | `0xfffffe000a947f20` | `56 → 56` | `1` | — |
| `0xfffffe000a8fccb0` | `0xfffffe000a948000` | `106 → 106` | `1` | — |
| `0xfffffe000a8fce58` | `0xfffffe000a9481a8` | `21 → 21` | `1` | — |
| `0xfffffe000a8fced0` | `0xfffffe000a948220` | `21 → 21` | `1` | — |
| `0xfffffe000a8fcf24` | `0xfffffe000a948274` | `18 → 18` | `1` | — |
| `0xfffffe000a8fcf6c` | `0xfffffe000a9482bc` | `15 → 15` | `1` | — |
| `0xfffffe000a8fcfb0` | `0xfffffe000a948300` | `21 → 21` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a8fd014` | `0xfffffe000a948364` | `7 → 7` | `1` | `/Library/Caches/com.apple.xbs/E09B40F7-0D75-4ECD-B640-2994ACE89F…`, `/Library/Caches/com.apple.xbs/9B12FB0C-081A-4BF2-90B3-B59FCF7E10…` |
| `0xfffffe000a8fd060` | `0xfffffe000a9483b0` | `51 → 51` | `1` | — |
| `0xfffffe000a8fd12c` | `0xfffffe000a94847c` | `65 → 65` | `1` | — |
| `0xfffffe000a8fd61c` | `0xfffffe000a94896c` | `230 → 230` | `1` | — |
| `0xfffffe000a8fdd28` | `0xfffffe000a949078` | `210 → 210` | `1` | — |
| `0xfffffe000a8fe070` | `0xfffffe000a9493c0` | `210 → 210` | `1` | — |
| `0xfffffe000a8fe3b8` | `0xfffffe000a949708` | `22 → 22` | `1` | — |
| `0xfffffe000a8fe410` | `0xfffffe000a949760` | `29 → 29` | `1` | — |
| `0xfffffe000a8fe4a0` | `0xfffffe000a9497f0` | `11 → 11` | `1` | — |
| `0xfffffe000a8fe4cc` | `0xfffffe000a94981c` | `47 → 47` | `1` | — |
| `0xfffffe000a8fe588` | `0xfffffe000a9498d8` | `407 → 407` | `1` | — |
| `0xfffffe000a8febe4` | `0xfffffe000a949f34` | `174 → 174` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a8fee9c` | `0xfffffe000a94a1ec` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a8ff12c` | `0xfffffe000a94a47c` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a8ff3c8` | `0xfffffe000a94a718` | `139 → 139` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a8ff5f4` | `0xfffffe000a94a944` | `152 → 152` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a8ff960` | `0xfffffe000a94acb0` | `151 → 151` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a8ffbbc` | `0xfffffe000a94af0c` | `170 → 170` | `1` | — |
| `0xfffffe000a8ffe70` | `0xfffffe000a94b1c0` | `95 → 95` | `1` | — |
| `0xfffffe000a8fffec` | `0xfffffe000a94b33c` | `115 → 115` | `1` | — |
| `0xfffffe000a9001c4` | `0xfffffe000a94b514` | `93 → 93` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a900338` | `0xfffffe000a94b688` | `102 → 102` | `1` | — |
| `0xfffffe000a9004d0` | `0xfffffe000a94b820` | `57 → 57` | `1` | — |
| `0xfffffe000a9005b4` | `0xfffffe000a94b904` | `285 → 285` | `1` | — |
| `0xfffffe000a900a28` | `0xfffffe000a94bd78` | `145 → 145` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a900c6c` | `0xfffffe000a94bfbc` | `90 → 90` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a900de0` | `0xfffffe000a94c130` | `142 → 142` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a901018` | `0xfffffe000a94c368` | `89 → 89` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a901188` | `0xfffffe000a94c4d8` | `64 → 64` | `1` | — |
| `0xfffffe000a901288` | `0xfffffe000a94c5d8` | `89 → 89` | `1` | — |
| `0xfffffe000a9013ec` | `0xfffffe000a94c73c` | `102 → 102` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a901584` | `0xfffffe000a94c8d4` | `101 → 101` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a901718` | `0xfffffe000a94ca68` | `81 → 81` | `1` | — |
| `0xfffffe000a901948` | `0xfffffe000a94cc98` | `26 → 26` | `1` | `started` |
| `0xfffffe000a9019b0` | `0xfffffe000a94cd00` | `24 → 24` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a901a10` | `0xfffffe000a94cd60` | `25 → 25` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a901a74` | `0xfffffe000a94cdc4` | `26 → 26` | `1` | `!((mExclaveCommsEndpoint) == nullptr)` |
| `0xfffffe000a901adc` | `0xfffffe000a94ce2c` | `26 → 26` | `1` | `!((mWorkLoop) == nullptr)` |
| `0xfffffe000a901b44` | `0xfffffe000a94ce94` | `26 → 26` | `1` | `!((provider) == nullptr)` |
| `0xfffffe000a901bac` | `0xfffffe000a94cefc` | `26 → 26` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a901c14` | `0xfffffe000a94cf64` | `26 → 26` | `1` | `ret = ret == 0 ` |

<details>
<summary><i>View normalized instruction diffs (top 40 of 59)</i></summary>

##### `0xfffffe000a8fc570` → `0xfffffe000a9478c0` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a8fc5b4: ldp x29, x30, [sp], #0x10
- 0xfffffe000a8fc5b8: retabsppc 0xfffffe000a8fc574
+ 0xfffffe000a947908: retabsppc 0xfffffe000a9478c4
```
##### `0xfffffe000a8fc5c4` → `0xfffffe000a947914` (15 → 15 instrs)
```diff
  0xfffffe000a8fc5f8: ldp x29, x30, [sp], #0x10
- 0xfffffe000a8fc5fc: retabsppc 0xfffffe000a8fc5c8
+ 0xfffffe000a94794c: retabsppc 0xfffffe000a947918
```
##### `0xfffffe000a8fc600` → `0xfffffe000a947950` (15 → 15 instrs)
```diff
  0xfffffe000a8fc634: ldp x29, x30, [sp], #0x10
- 0xfffffe000a8fc638: retabsppc 0xfffffe000a8fc604
+ 0xfffffe000a947988: retabsppc 0xfffffe000a947954
```
##### `0xfffffe000a8fc63c` → `0xfffffe000a94798c` (38 → 38 instrs)
```diff
  0xfffffe000a8fc6c8: ldp x20, x19, [sp], #0x20
- 0xfffffe000a8fc6cc: autibsppc 0xfffffe000a8fc640
+ 0xfffffe000a947a1c: autibsppc 0xfffffe000a947990
```
##### `0xfffffe000a8fc6d4` → `0xfffffe000a947a24` (38 → 38 instrs)
```diff
  0xfffffe000a8fc760: ldp x20, x19, [sp], #0x20
- 0xfffffe000a8fc764: autibsppc 0xfffffe000a8fc6d8
+ 0xfffffe000a947ab4: autibsppc 0xfffffe000a947a28
```
##### `0xfffffe000a8fc76c` → `0xfffffe000a947abc` (15 → 15 instrs)
```diff
  0xfffffe000a8fc79c: ldp x20, x19, [sp], #0x20
- 0xfffffe000a8fc7a0: autibsppc 0xfffffe000a8fc770
+ 0xfffffe000a947af0: autibsppc 0xfffffe000a947ac0
```
##### `0xfffffe000a8fc7d0` → `0xfffffe000a947b20` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a8fc814: ldp x29, x30, [sp], #0x10
- 0xfffffe000a8fc818: retabsppc 0xfffffe000a8fc7d4
+ 0xfffffe000a947b68: retabsppc 0xfffffe000a947b24
```
##### `0xfffffe000a8fc81c` → `0xfffffe000a947b6c` (28 → 28 instrs)
```diff
  0xfffffe000a8fc884: ldp x20, x19, [sp], #0x20
- 0xfffffe000a8fc888: retabsppc 0xfffffe000a8fc820
+ 0xfffffe000a947bd8: retabsppc 0xfffffe000a947b70
```
##### `0xfffffe000a8fc8a0` → `0xfffffe000a947bf0` (24 → 24 instrs)
```diff
  0xfffffe000a8fc8f8: ldp x20, x19, [sp], #0x20
- 0xfffffe000a8fc8fc: retabsppc 0xfffffe000a8fc8a4
+ 0xfffffe000a947c4c: retabsppc 0xfffffe000a947bf4
```
##### `0xfffffe000a8fc900` → `0xfffffe000a947c50` (24 → 24 instrs)
```diff
  0xfffffe000a8fc958: ldp x20, x19, [sp], #0x20
- 0xfffffe000a8fc95c: retabsppc 0xfffffe000a8fc904
+ 0xfffffe000a947cac: retabsppc 0xfffffe000a947c54
```
##### `0xfffffe000a8fc960` → `0xfffffe000a947cb0` (156 → 156 instrs)
```diff
  0xfffffe000a8fcbc8: add sp, sp, #0x40
- 0xfffffe000a8fcbcc: retabsppc 0xfffffe000a8fc964
+ 0xfffffe000a947f1c: retabsppc 0xfffffe000a947cb4
```
##### `0xfffffe000a8fcbd0` → `0xfffffe000a947f20` (56 → 56 instrs)
```diff
  0xfffffe000a8fcca8: add sp, sp, #0xa0
- 0xfffffe000a8fccac: retabsppc 0xfffffe000a8fcbd4
+ 0xfffffe000a947ffc: retabsppc 0xfffffe000a947f24
```
##### `0xfffffe000a8fccb0` → `0xfffffe000a948000` (106 → 106 instrs)
```diff
  0xfffffe000a8fce28: add sp, sp, #0x70
- 0xfffffe000a8fce2c: retabsppc 0xfffffe000a8fccb4
+ 0xfffffe000a94817c: retabsppc 0xfffffe000a948004
```
##### `0xfffffe000a8fce58` → `0xfffffe000a9481a8` (21 → 21 instrs)
```diff
  0xfffffe000a8fcea4: add sp, sp, #0x30
- 0xfffffe000a8fcea8: retabsppc 0xfffffe000a8fce5c
+ 0xfffffe000a9481f8: retabsppc 0xfffffe000a9481ac
```
##### `0xfffffe000a8fced0` → `0xfffffe000a948220` (21 → 21 instrs)
```diff
  0xfffffe000a8fcf1c: add sp, sp, #0x30
- 0xfffffe000a8fcf20: retabsppc 0xfffffe000a8fced4
+ 0xfffffe000a948270: retabsppc 0xfffffe000a948224
```
##### `0xfffffe000a8fcf24` → `0xfffffe000a948274` (18 → 18 instrs)
```diff
  0xfffffe000a8fcf60: ldp x20, x19, [sp], #0x20
- 0xfffffe000a8fcf64: autibsppc 0xfffffe000a8fcf28
+ 0xfffffe000a9482b4: autibsppc 0xfffffe000a948278
```
##### `0xfffffe000a8fcf6c` → `0xfffffe000a9482bc` (15 → 15 instrs)
```diff
  0xfffffe000a8fcf9c: ldp x20, x19, [sp], #0x20
- 0xfffffe000a8fcfa0: autibsppc 0xfffffe000a8fcf70
+ 0xfffffe000a9482f0: autibsppc 0xfffffe000a9482c0
```
##### `0xfffffe000a8fcfb0` → `0xfffffe000a948300` (21 → 21 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a8fcffc: ldp x29, x30, [sp], #0x10
- 0xfffffe000a8fd000: retabsppc 0xfffffe000a8fcfb4
+ 0xfffffe000a948350: retabsppc 0xfffffe000a948304
```
##### `0xfffffe000a8fd014` → `0xfffffe000a948364` (7 → 7 instrs — refs: '/Library/Caches/com.apple.xbs/E09B40F7-0D75-4ECD-B640-2994AC', '/Library/Caches/com.apple.xbs/9B12FB0C-081A-4BF2-90B3-B59FCF')
```diff
  0xfffffe000a8fd018: adrp x8, 0xfffffe0007d96000
- 0xfffffe000a8fd01c: add x8, x8, #0xf3a
+ 0xfffffe000a94836c: add x8, x8, #0x30a
```
##### `0xfffffe000a8fd060` → `0xfffffe000a9483b0` (51 → 51 instrs)
```diff
  0xfffffe000a8fd120: add sp, sp, #0xf0
- 0xfffffe000a8fd124: retabsppc 0xfffffe000a8fd064
+ 0xfffffe000a948474: retabsppc 0xfffffe000a9483b4
```
##### `0xfffffe000a8fd12c` → `0xfffffe000a94847c` (65 → 65 instrs)
```diff
  0xfffffe000a8fd224: add sp, sp, #0x110
- 0xfffffe000a8fd228: retabsppc 0xfffffe000a8fd130
+ 0xfffffe000a948578: retabsppc 0xfffffe000a948480
```
##### `0xfffffe000a8fd61c` → `0xfffffe000a94896c` (230 → 230 instrs)
```diff
  0xfffffe000a8fd9a4: add sp, sp, #0x150
- 0xfffffe000a8fd9a8: retabsppc 0xfffffe000a8fd620
+ 0xfffffe000a948cf8: retabsppc 0xfffffe000a948970
```
##### `0xfffffe000a8fdd28` → `0xfffffe000a949078` (210 → 210 instrs)
```diff
  0xfffffe000a8fe060: add sp, sp, #0x130
- 0xfffffe000a8fe064: retabsppc 0xfffffe000a8fdd2c
+ 0xfffffe000a9493b4: retabsppc 0xfffffe000a94907c
```
##### `0xfffffe000a8fe070` → `0xfffffe000a9493c0` (210 → 210 instrs)
```diff
  0xfffffe000a8fe3a8: add sp, sp, #0x130
- 0xfffffe000a8fe3ac: retabsppc 0xfffffe000a8fe074
+ 0xfffffe000a9496fc: retabsppc 0xfffffe000a9493c4
```
##### `0xfffffe000a8fe3b8` → `0xfffffe000a949708` (22 → 22 instrs)
```diff
  0xfffffe000a8fe408: ldp x20, x19, [sp], #0x20
- 0xfffffe000a8fe40c: retabsppc 0xfffffe000a8fe3bc
+ 0xfffffe000a94975c: retabsppc 0xfffffe000a94970c
```
##### `0xfffffe000a8fe410` → `0xfffffe000a949760` (29 → 29 instrs)
```diff
  0xfffffe000a8fe47c: ldp x22, x21, [sp], #0x30
- 0xfffffe000a8fe480: retabsppc 0xfffffe000a8fe414
+ 0xfffffe000a9497d0: retabsppc 0xfffffe000a949764
```
##### `0xfffffe000a8fe4a0` → `0xfffffe000a9497f0` (11 → 11 instrs)
```diff
  0xfffffe000a8fe4c4: add sp, sp, #0x20
- 0xfffffe000a8fe4c8: retabsppc 0xfffffe000a8fe4a4
+ 0xfffffe000a949818: retabsppc 0xfffffe000a9497f4
```
##### `0xfffffe000a8fe4cc` → `0xfffffe000a94981c` (47 → 47 instrs)
```diff
  0xfffffe000a8fe580: add sp, sp, #0x60
- 0xfffffe000a8fe584: retabsppc 0xfffffe000a8fe4d0
+ 0xfffffe000a9498d4: retabsppc 0xfffffe000a949820
```
##### `0xfffffe000a8fe588` → `0xfffffe000a9498d8` (407 → 407 instrs)
```diff
  0xfffffe000a8febb0: add sp, sp, #0xf0
- 0xfffffe000a8febb4: retabsppc 0xfffffe000a8fe58c
+ 0xfffffe000a949f04: retabsppc 0xfffffe000a9498dc
```
##### `0xfffffe000a8febe4` → `0xfffffe000a949f34` (174 → 174 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a8fee70: add sp, sp, #0x60
- 0xfffffe000a8fee74: retabsppc 0xfffffe000a8febe8
+ 0xfffffe000a94a1c4: retabsppc 0xfffffe000a949f38
```
##### `0xfffffe000a8fee9c` → `0xfffffe000a94a1ec` (164 → 164 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a8ff100: add sp, sp, #0x60
- 0xfffffe000a8ff104: retabsppc 0xfffffe000a8feea0
+ 0xfffffe000a94a454: retabsppc 0xfffffe000a94a1f0
```
##### `0xfffffe000a8ff12c` → `0xfffffe000a94a47c` (164 → 164 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a8ff390: add sp, sp, #0x60
- 0xfffffe000a8ff394: retabsppc 0xfffffe000a8ff130
+ 0xfffffe000a94a6e4: retabsppc 0xfffffe000a94a480
```
##### `0xfffffe000a8ff3c8` → `0xfffffe000a94a718` (139 → 139 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a8ff588: add sp, sp, #0x120
- 0xfffffe000a8ff58c: retabsppc 0xfffffe000a8ff3cc
+ 0xfffffe000a94a8dc: retabsppc 0xfffffe000a94a71c
```
##### `0xfffffe000a8ff5f4` → `0xfffffe000a94a944` (152 → 152 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffe000a8ff810: add sp, sp, #0x130
- 0xfffffe000a8ff814: retabsppc 0xfffffe000a8ff5f8
+ 0xfffffe000a94ab64: retabsppc 0xfffffe000a94a948
```
##### `0xfffffe000a8ff960` → `0xfffffe000a94acb0` (151 → 151 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a8ffb80: add sp, sp, #0x120
- 0xfffffe000a8ffb84: retabsppc 0xfffffe000a8ff964
+ 0xfffffe000a94aed4: retabsppc 0xfffffe000a94acb4
```
##### `0xfffffe000a8ffbbc` → `0xfffffe000a94af0c` (170 → 170 instrs)
```diff
  0xfffffe000a8ffe40: add sp, sp, #0x140
- 0xfffffe000a8ffe44: retabsppc 0xfffffe000a8ffbc0
+ 0xfffffe000a94b194: retabsppc 0xfffffe000a94af10
```
##### `0xfffffe000a8ffe70` → `0xfffffe000a94b1c0` (95 → 95 instrs)
```diff
  0xfffffe000a8fffd8: add sp, sp, #0xf0
- 0xfffffe000a8fffdc: retabsppc 0xfffffe000a8ffe74
+ 0xfffffe000a94b32c: retabsppc 0xfffffe000a94b1c4
```
##### `0xfffffe000a8fffec` → `0xfffffe000a94b33c` (115 → 115 instrs)
```diff
  0xfffffe000a9001ac: add sp, sp, #0x160
- 0xfffffe000a9001b0: retabsppc 0xfffffe000a8ffff0
+ 0xfffffe000a94b500: retabsppc 0xfffffe000a94b340
```
##### `0xfffffe000a9001c4` → `0xfffffe000a94b514` (93 → 93 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a90030c: add sp, sp, #0x120
- 0xfffffe000a900310: retabsppc 0xfffffe000a9001c8
+ 0xfffffe000a94b660: retabsppc 0xfffffe000a94b518
```
##### `0xfffffe000a900338` → `0xfffffe000a94b688` (102 → 102 instrs)
```diff
  0xfffffe000a9004bc: add sp, sp, #0x110
- 0xfffffe000a9004c0: retabsppc 0xfffffe000a90033c
+ 0xfffffe000a94b810: retabsppc 0xfffffe000a94b68c
```
</details>

## `com.apple.driver.IODARTFamily` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe00079bab50` → `0xfffffe00079c53b0`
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
| `0xfffffe0009ff486c` | `0xfffffe000a03ffdc` | `116 → 119` | `15` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009fee2e0` | `0xfffffe000a039a50` | `280 → 280` | `7` | — |
| `0xfffffe0009ff541c` | `0xfffffe000a040b98` | `429 → 429` | `7` | `_iovmAllocDMACommand`, `IODARTMapper`, `(%s) %s::%s: Zero-length IODC %p at offset 0x%llx\n`, `(%s) %s::%s: VM Space not found for remap %#x\n`, +3 more |
| `0xfffffe0009ff66e4` | `0xfffffe000a041e60` | `189 → 189` | `7` | `_addBatchSegment`, `IODARTMapper`, `(%s) %s::%s: Failed to increase batch segment allocation, max se…`, `/IODARTMapper.cpp`, +2 more |
| `0xfffffe0009ff6fa8` | `0xfffffe000a042724` | `191 → 191` | `7` | `_iovmFreeDMACommand`, `IODARTMapper`, `(%s) %s::%s: _iomdCacheReclaimImmediate() failed!\n`, `/IODARTMapper.cpp`, +2 more |
| `0xfffffe0009ff7948` | `0xfffffe000a0430c4` | `237 → 237` | `7` | `iommu-parent`, `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed`, +2 more |
| `0xfffffe0009ff4398` | `0xfffffe000a03fb08` | `186 → 186` | `6` | `_iovmFree`, `IODARTMapper`, `(%s) %s::%s: mapper has no allocations\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe0009ff8fe8` | `0xfffffe000a044764` | `375 → 375` | `6` | `callPlatformFunction`, `IODARTMapper`, `(%s) %s::%s: passed object %p is not IODARTVMAllocator\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe0009ff4e38` | `0xfffffe000a0405b4` | `377 → 377` | `5` | `iovmMapMemory`, `IODARTMapper`, `(%s) %s::%s: Rejecting map request iodc=%p, iomd=%p, seglength=0…`, `(%s) %s::%s: Map request failed (0x%08x) iodc=%p, iomd=%p, lengt…`, +2 more |
| `0xfffffe0009ff1aa0` | `0xfffffe000a03d210` | `171 → 171` | `4` | `IODARTMapper.cpp`, `"%s: Mapper not registered: 0x%08x" @%s:%d`, `iommu-dart-translation`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe0009ff69d8` | `0xfffffe000a042154` | `141 → 141` | `4` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009ff6c74` | `0xfffffe000a0423f0` | `205 → 205` | `4` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0009ff4ce8` | `0xfffffe000a040464` | `78 → 78` | `3` | `_iomdCacheReclaimStop`, `IODARTMapper`, `(%s) %s::%s: result=%d,_reclaimScheduled=%d\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe0009ff5ad0` | `0xfffffe000a04124c` | `328 → 328` | `3` | `_iovmAlloc`, `IODARTMapper`, `(%s) %s::%s: allocation request for inactive DART: %d pages IODC…`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe0009ff6010` | `0xfffffe000a04178c` | `437 → 437` | `3` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0009ff72a4` | `0xfffffe000a042a20` | `112 → 112` | `3` | `_iovmFree`, `IODARTMapper`, `(%s) %s::%s: free request at 0x%08x has different number of clie…`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe0009ff74ec` | `0xfffffe000a042c68` | `72 → 72` | `3` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009ff88b8` | `0xfffffe000a044034` | `89 → 89` | `3` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009ff95c4` | `0xfffffe000a044d40` | `822 → 822` | `3` | `iommu-parent`, `NewIODARTMapper`, `IODARTMapper`, `(%s) %s::%s: %s: device %p already has an iommu-parent %p\n`, +19 more |
| `0xfffffe0009fef180` | `0xfffffe000a03a8f0` | `30 → 30` | `2` | — |
| `0xfffffe0009ff2690` | `0xfffffe000a03de00` | `123 → 123` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed`, `_findVMSpace`, `IODARTMapper`, +3 more |
| `0xfffffe0009ff41b0` | `0xfffffe000a03f920` | `95 → 95` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009ff4764` | `0xfffffe000a03fed4` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009ff47e8` | `0xfffffe000a03ff58` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009ff7f1c` | `0xfffffe000a043698` | `97 → 97` | `2` | `IODARTMapper.cpp`, `"%s: Request begin/end (0x%llx/0x%llx) not page aligned" @%s:%d` |
| `0xfffffe0009ff80a0` | `0xfffffe000a04381c` | `147 → 147` | `2` | `_iovmInsertBatch`, `IODARTMapper`, `(%s) %s::%s: VM insert does not fit in VM Space %p - vsPageCount…`, `(%s) %s::%s: No VMSpace found for startAddress(%p)\n`, +2 more |
| `0xfffffe0009ff82ec` | `0xfffffe000a043a68` | `140 → 140` | `2` | `_findVMSpaceReserved`, `IODARTMapper`, `(%s) %s::%s: Allocated %d pages from page 0x%x in reserved DVA r…`, `(%s) %s::%s: Failed to allocate %d pages from page 0x%x in reser…`, +2 more |
| `0xfffffe0009ff851c` | `0xfffffe000a043c98` | `90 → 90` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0009ff8bbc` | `0xfffffe000a044338` | `152 → 152` | `2` | `_setParameter`, `IODARTMapper`, `(%s) %s::%s: Logging options changed: 0x%08X\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe0009ffa418` | `0xfffffe000a045b94` | `32 → 32` | `2` | `IODARTMapper.cpp`, `"%s: dynamic mapper dictionary contains reserved '%s' property" …` |
| `0xfffffe0009ffd7c8` | `0xfffffe000a048f44` | `388 → 388` | `2` | `retrieveVMLimits`, `externalMethod`, `IODARTMapperClient`, `(%s) %s::%s: GetAllocations: no structure or descriptor\n` |
| `0xfffffe0009fff66c` | `0xfffffe000a04ade8` | `26 → 26` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009fec160` | `0xfffffe000a0378d0` | `19 → 19` | `1` | `IODART` |
| `0xfffffe0009fec1b4` | `0xfffffe000a037924` | `17 → 17` | `1` | `dead-mappings` |
| `0xfffffe0009fec210` | `0xfffffe000a037980` | `19 → 19` | `1` | `IODART` |
| `0xfffffe0009fec294` | `0xfffffe000a037a04` | `367 → 367` | `1` | `dart-options`, `smmu-options`, `manual-availability`, `relaxed-rw-protections`, +12 more |
| `0xfffffe0009fec850` | `0xfffffe000a037fc0` | `31 → 31` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009fec8cc` | `0xfffffe000a03803c` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009feca30` | `0xfffffe000a0381a0` | `45 → 45` | `1` | — |
| `0xfffffe0009fecae4` | `0xfffffe000a038254` | `13 → 13` | `1` | — |
| `0xfffffe0009fecb34` | `0xfffffe000a0382a4` | `39 → 39` | `1` | — |
| `0xfffffe0009fecbd0` | `0xfffffe000a038340` | `60 → 60` | `1` | — |
| `0xfffffe0009feccc0` | `0xfffffe000a038430` | `39 → 39` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009fecd8c` | `0xfffffe000a0384fc` | `209 → 209` | `1` | `pt-region-%d`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009fed0d0` | `0xfffffe000a038840` | `83 → 83` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009fed21c` | `0xfffffe000a03898c` | `77 → 77` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0009fed350` | `0xfffffe000a038ac0` | `109 → 109` | `1` | `%s(%d): L%u(%d) page table @ %p:\n`, `  %016llx`, `%s L%u(%d): %04X:`, `%s\n` |
| `0xfffffe0009fed504` | `0xfffffe000a038c74` | `50 → 50` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0009fed5cc` | `0xfffffe000a038d3c` | `648 → 648` | `1` | `real-time`, `l%u-tt-%u`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, +3 more |
| `0xfffffe0009fee038` | `0xfffffe000a0397a8` | `57 → 57` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0009fee168` | `0xfffffe000a0398d8` | `43 → 43` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009fee238` | `0xfffffe000a0399a8` | `42 → 42` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009fee740` | `0xfffffe000a039eb0` | `40 → 40` | `1` | — |
| `0xfffffe0009fee7f8` | `0xfffffe000a039f68` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009fee95c` | `0xfffffe000a03a0cc` | `171 → 171` | `1` | `_errorHandlerUnregister`, `IODART`, `(%s) %s::%s: client_function=%p,%p clientObject=%p,%p clientOpti…`, `/IODART.cpp`, +1 more |
| `0xfffffe0009feec44` | `0xfffffe000a03a3b4` | `13 → 13` | `1` | — |
| `0xfffffe0009feec78` | `0xfffffe000a03a3e8` | `19 → 19` | `1` | — |
| `0xfffffe0009feed4c` | `0xfffffe000a03a4bc` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe0009feeda0` | `0xfffffe000a03a510` | `14 → 14` | `1` | — |
| `0xfffffe0009feedd8` | `0xfffffe000a03a548` | `14 → 14` | `1` | — |
| … | … | … | … | _162 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 222)</i></summary>

##### `0xfffffe0009ff486c` → `0xfffffe000a03ffdc` (116 → 119 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009ff4898: casalb w8, w10, [x9]
- 0xfffffe0009ff489c: cbnz w8, 0xfffffe0009ff49f8
+ 0xfffffe000a04000c: cbnz w8, 0xfffffe000a040174
  0xfffffe0009ff4998: cmp w9, #0x1
- 0xfffffe0009ff499c: b.ne 0xfffffe0009ff4a0c
+ 0xfffffe000a04010c: b.ne 0xfffffe000a040188
  0xfffffe0009ff49b4: ldr w8, [x8, #0x8]
- 0xfffffe0009ff49b8: tbnz w8, #0x1f, 0xfffffe0009ff49f8
+ 0xfffffe000a040128: tbnz w8, #0x1f, 0xfffffe000a040174
  0xfffffe0009ff49cc: cmp w8, w9
- 0xfffffe0009ff49d0: b.ne 0xfffffe0009ff49f0
+ 0xfffffe000a040140: b.ne 0xfffffe000a04016c
+ 0xfffffe000a040144: mov x0, x19
+ 0xfffffe000a040148: bl 0xfffffe000a040214
+ 0xfffffe000a04014c: tbnz w0, #0x0, 0xfffffe000a04016c
  0xfffffe0009ff49e8: ldrb w8, [x19, #0x1e0]
- 0xfffffe0009ff49ec: tbnz w8, #0x0, 0xfffffe0009ff4a18
+ 0xfffffe000a040168: tbnz w8, #0x0, 0xfffffe000a0401ac
  0xfffffe0009ff4a04: add sp, sp, #0x50
- 0xfffffe0009ff4a08: retabsppc 0xfffffe0009ff4870
+ 0xfffffe000a040184: retabsppc 0xfffffe000a03ffe0
  0xfffffe0009ff4a10: mov w9, #0x8a3
- 0xfffffe0009ff4a14: b 0xfffffe0009ff4a20
- 0xfffffe0009ff4a18: ldr x8, [x19, #0xd8]
- 0xfffffe0009ff4a1c: mov w9, #0x8b4
  0xfffffe0009ff4a38: bl 0xfffffe0009fffd2c
+ 0xfffffe000a0401ac: ldr x8, [x19, #0xd8]
+ 0xfffffe000a0401b0: mov w9, #0x8b7
+ 0xfffffe000a0401b4: b 0xfffffe000a040190
```
##### `0xfffffe0009fee2e0` → `0xfffffe000a039a50` (280 → 280 instrs)
```diff
  0xfffffe0009fee38c: ldp x26, x25, [sp], #0x50
- 0xfffffe0009fee390: autibsppc 0xfffffe0009fee2e4
+ 0xfffffe000a039b00: autibsppc 0xfffffe000a039a54
  0xfffffe0009fee3d8: ldp x26, x25, [sp], #0x50
- 0xfffffe0009fee3dc: autibsppc 0xfffffe0009fee2e4
+ 0xfffffe000a039b4c: autibsppc 0xfffffe000a039a54
  0xfffffe0009fee410: ldp x26, x25, [sp], #0x50
- 0xfffffe0009fee414: retabsppc 0xfffffe0009fee2e4
+ 0xfffffe000a039b84: retabsppc 0xfffffe000a039a54
  0xfffffe0009fee4fc: ldp x26, x25, [sp], #0x50
- 0xfffffe0009fee500: autibsppc 0xfffffe0009fee2e4
+ 0xfffffe000a039c70: autibsppc 0xfffffe000a039a54
  0xfffffe0009fee5d0: ldp x26, x25, [sp], #0x50
- 0xfffffe0009fee5d4: autibsppc 0xfffffe0009fee2e4
+ 0xfffffe000a039d44: autibsppc 0xfffffe000a039a54
  0xfffffe0009fee678: ldp x26, x25, [sp], #0x50
- 0xfffffe0009fee67c: autibsppc 0xfffffe0009fee2e4
+ 0xfffffe000a039dec: autibsppc 0xfffffe000a039a54
  0xfffffe0009fee72c: ldp x26, x25, [sp], #0x50
- 0xfffffe0009fee730: autibsppc 0xfffffe0009fee2e4
+ 0xfffffe000a039ea0: autibsppc 0xfffffe000a039a54
```
##### `0xfffffe0009ff541c` → `0xfffffe000a040b98` (429 → 429 instrs — refs: '_iovmAllocDMACommand', 'IODARTMapper', '(%s) %s::%s: Zero-length IODC %p at offset 0x%llx\n')
```diff
  0xfffffe0009ff54a8: add sp, sp, #0xe0
- 0xfffffe0009ff54ac: retabsppc 0xfffffe0009ff5420
+ 0xfffffe000a040c28: retabsppc 0xfffffe000a040b9c
  0xfffffe0009ff5764: ldr x8, [x19, #0xd8]
- 0xfffffe0009ff5768: mov w9, #0xc04
+ 0xfffffe000a040ee4: mov w9, #0xc07
  0xfffffe0009ff5a64: ldr x8, [x19, #0xd8]
- 0xfffffe0009ff5a68: mov w9, #0xb9a
+ 0xfffffe000a0411e4: mov w9, #0xb9d
  0xfffffe0009ff5a88: ldr x8, [x19, #0xd8]
- 0xfffffe0009ff5a8c: mov w9, #0xb9c
+ 0xfffffe000a041208: mov w9, #0xb9f
  0xfffffe0009ff5a94: ldr x8, [x19, #0xd8]
- 0xfffffe0009ff5a98: mov w9, #0xba0
+ 0xfffffe000a041214: mov w9, #0xba3
  0xfffffe0009ff5ab8: ldr x8, [x19, #0xd8]
- 0xfffffe0009ff5abc: mov w9, #0xc02
+ 0xfffffe000a041238: mov w9, #0xc05
  0xfffffe0009ff5ac4: ldr x8, [x19, #0xd8]
- 0xfffffe0009ff5ac8: mov w9, #0xc23
+ 0xfffffe000a041244: mov w9, #0xc26
```
##### `0xfffffe0009ff66e4` → `0xfffffe000a041e60` (189 → 189 instrs — refs: '_addBatchSegment', 'IODARTMapper', '(%s) %s::%s: Failed to increase batch segment allocation, ma')
```diff
  0xfffffe0009ff6848: ldr x8, [x19, #0xd8]
- 0xfffffe0009ff684c: mov w9, #0xf74
+ 0xfffffe000a041fc8: mov w9, #0xf77
  0xfffffe0009ff6964: add sp, sp, #0x70
- 0xfffffe0009ff6968: retabsppc 0xfffffe0009ff66e8
+ 0xfffffe000a0420e4: retabsppc 0xfffffe000a041e64
  0xfffffe0009ff696c: ldr x8, [x19, #0xd8]
- 0xfffffe0009ff6970: mov w9, #0xf58
+ 0xfffffe000a0420ec: mov w9, #0xf5b
  0xfffffe0009ff6978: ldr x8, [x19, #0xd8]
- 0xfffffe0009ff697c: mov w9, #0xf59
+ 0xfffffe000a0420f8: mov w9, #0xf5c
  0xfffffe0009ff6984: ldr x8, [x19, #0xd8]
- 0xfffffe0009ff6988: mov w9, #0xf5a
+ 0xfffffe000a042104: mov w9, #0xf5d
  0xfffffe0009ff6990: ldr x8, [x19, #0xd8]
- 0xfffffe0009ff6994: mov w9, #0xf5b
+ 0xfffffe000a042110: mov w9, #0xf5e
  0xfffffe0009ff69b4: ldr x8, [x19, #0xd8]
- 0xfffffe0009ff69b8: mov w9, #0xf7b
+ 0xfffffe000a042134: mov w9, #0xf7e
```
##### `0xfffffe0009ff6fa8` → `0xfffffe000a042724` (191 → 191 instrs — refs: '_iovmFreeDMACommand', 'IODARTMapper', '(%s) %s::%s: _iomdCacheReclaimImmediate() failed!\n')
```diff
  0xfffffe0009ff6ff8: add sp, sp, #0x60
- 0xfffffe0009ff6ffc: retabsppc 0xfffffe0009ff6fac
+ 0xfffffe000a042778: retabsppc 0xfffffe000a042728
  0xfffffe0009ff7158: ldr x8, [x19, #0xd8]
- 0xfffffe0009ff715c: mov w9, #0xcd2
+ 0xfffffe000a0428d8: mov w9, #0xcd5
  0xfffffe0009ff7238: ldr x8, [x19, #0xd8]
- 0xfffffe0009ff723c: mov w9, #0xc89
+ 0xfffffe000a0429b8: mov w9, #0xc8c
  0xfffffe0009ff7244: ldr x8, [x19, #0xd8]
- 0xfffffe0009ff7248: mov w9, #0xc8d
+ 0xfffffe000a0429c4: mov w9, #0xc90
  0xfffffe0009ff7268: ldr x8, [x19, #0xd8]
- 0xfffffe0009ff726c: mov w9, #0xca9
+ 0xfffffe000a0429e8: mov w9, #0xcac
  0xfffffe0009ff7274: ldr x8, [x19, #0xd8]
- 0xfffffe0009ff7278: mov w9, #0xcaa
+ 0xfffffe000a0429f4: mov w9, #0xcad
  0xfffffe0009ff7280: ldr x8, [x19, #0xd8]
- 0xfffffe0009ff7284: mov w9, #0xcab
+ 0xfffffe000a042a00: mov w9, #0xcae
```
##### `0xfffffe0009ff7948` → `0xfffffe000a0430c4` (237 → 237 instrs — refs: 'iommu-parent', '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0009ff7c60: add sp, sp, #0x50
- 0xfffffe0009ff7c64: retabsppc 0xfffffe0009ff794c
+ 0xfffffe000a0433e0: retabsppc 0xfffffe000a0430c8
  0xfffffe0009ff7c68: ldr x8, [x19, #0xd8]
- 0xfffffe0009ff7c6c: mov w9, #0xd0e
+ 0xfffffe000a0433e8: mov w9, #0xd11
  0xfffffe0009ff7c8c: ldr x8, [x19, #0xd8]
- 0xfffffe0009ff7c90: mov w9, #0xd16
+ 0xfffffe000a04340c: mov w9, #0xd19
  0xfffffe0009ff7c98: ldr x8, [x19, #0xd8]
- 0xfffffe0009ff7c9c: mov w9, #0xd25
+ 0xfffffe000a043418: mov w9, #0xd28
  0xfffffe0009ff7ca4: ldr x8, [x19, #0xd8]
- 0xfffffe0009ff7ca8: mov w9, #0xd2f
+ 0xfffffe000a043424: mov w9, #0xd32
  0xfffffe0009ff7cb0: ldr x8, [x19, #0xd8]
- 0xfffffe0009ff7cb4: mov w9, #0xd32
+ 0xfffffe000a043430: mov w9, #0xd35
  0xfffffe0009ff7cd8: ldr w9, [x19, #0x110]
- 0xfffffe0009ff7cdc: mov w10, #0xcf6
+ 0xfffffe000a043458: mov w10, #0xcf9
```
##### `0xfffffe0009ff4398` → `0xfffffe000a03fb08` (186 → 186 instrs — refs: '_iovmFree', 'IODARTMapper', '(%s) %s::%s: mapper has no allocations\n')
```diff
  0xfffffe0009ff4490: add sp, sp, #0x80
- 0xfffffe0009ff4494: retabsppc 0xfffffe0009ff439c
+ 0xfffffe000a03fc04: retabsppc 0xfffffe000a03fb0c
  0xfffffe0009ff462c: ldr x8, [x19, #0xd8]
- 0xfffffe0009ff4630: mov w9, #0x100d
+ 0xfffffe000a03fda0: mov w9, #0x1010
  0xfffffe0009ff4638: ldr x8, [x19, #0xd8]
- 0xfffffe0009ff463c: mov w9, #0x100b
+ 0xfffffe000a03fdac: mov w9, #0x100e
  0xfffffe0009ff465c: ldr x8, [x19, #0xd8]
- 0xfffffe0009ff4660: mov w9, #0x1032
+ 0xfffffe000a03fdd0: mov w9, #0x1035
  0xfffffe0009ff4668: ldr x8, [x19, #0xd8]
- 0xfffffe0009ff466c: mov w9, #0x1051
+ 0xfffffe000a03fddc: mov w9, #0x1054
  0xfffffe0009ff4674: ldr x8, [x19, #0xd8]
- 0xfffffe0009ff4678: mov w9, #0x1057
+ 0xfffffe000a03fde8: mov w9, #0x105a
```
##### `0xfffffe0009ff8fe8` → `0xfffffe000a044764` (375 → 375 instrs — refs: 'callPlatformFunction', 'IODARTMapper', '(%s) %s::%s: passed object %p is not IODARTVMAllocator\n')
```diff
  0xfffffe0009ff924c: add sp, sp, #0x90
- 0xfffffe0009ff9250: autibsppc 0xfffffe0009ff8fec
+ 0xfffffe000a0449cc: autibsppc 0xfffffe000a044768
  0xfffffe0009ff92e4: add sp, sp, #0x90
- 0xfffffe0009ff92e8: autibsppc 0xfffffe0009ff8fec
+ 0xfffffe000a044a64: autibsppc 0xfffffe000a044768
  0xfffffe0009ff93f0: add sp, sp, #0x90
- 0xfffffe0009ff93f4: retabsppc 0xfffffe0009ff8fec
+ 0xfffffe000a044b70: retabsppc 0xfffffe000a044768
  0xfffffe0009ff9434: add sp, sp, #0x90
- 0xfffffe0009ff9438: autibsppc 0xfffffe0009ff8fec
+ 0xfffffe000a044bb4: autibsppc 0xfffffe000a044768
  0xfffffe0009ff9594: ldr x8, [x20, #0xd8]
- 0xfffffe0009ff9598: mov w9, #0x1320
+ 0xfffffe000a044d14: mov w9, #0x1323
  0xfffffe0009ff95a0: ldr x8, [x20, #0xd8]
- 0xfffffe0009ff95a4: mov w9, #0x13b4
+ 0xfffffe000a044d20: mov w9, #0x13b7
```
##### `0xfffffe0009ff4e38` → `0xfffffe000a0405b4` (377 → 377 instrs — refs: 'iovmMapMemory', 'IODARTMapper', '(%s) %s::%s: Rejecting map request iodc=%p, iomd=%p, segleng')
```diff
  0xfffffe0009ff53c0: add sp, sp, #0x130
- 0xfffffe0009ff53c4: retabsppc 0xfffffe0009ff4e3c
+ 0xfffffe000a040b40: retabsppc 0xfffffe000a0405b8
  0xfffffe0009ff53c8: ldr x8, [x19, #0xd8]
- 0xfffffe0009ff53cc: mov w9, #0x976
+ 0xfffffe000a040b48: mov w9, #0x979
  0xfffffe0009ff53ec: ldr x8, [x19, #0xd8]
- 0xfffffe0009ff53f0: mov w9, #0x9e2
+ 0xfffffe000a040b6c: mov w9, #0x9e5
  0xfffffe0009ff53f8: ldr x8, [x19, #0xd8]
- 0xfffffe0009ff53fc: mov w9, #0x9e3
+ 0xfffffe000a040b78: mov w9, #0x9e6
  0xfffffe0009ff5404: ldr x8, [x19, #0xd8]
- 0xfffffe0009ff5408: mov w9, #0x990
+ 0xfffffe000a040b84: mov w9, #0x993
```
##### `0xfffffe0009ff1aa0` → `0xfffffe000a03d210` (171 → 171 instrs — refs: 'IODARTMapper.cpp', '"%s: Mapper not registered: 0x%08x" @%s:%d', 'iommu-dart-translation')
```diff
  0xfffffe0009ff1bdc: ldr x8, [x19, #0xd8]
- 0xfffffe0009ff1be0: mov w9, #0x12b6
+ 0xfffffe000a03d350: mov w9, #0x12b9
  0xfffffe0009ff1d14: add sp, sp, #0x80
- 0xfffffe0009ff1d18: retabsppc 0xfffffe0009ff1aa4
+ 0xfffffe000a03d488: retabsppc 0xfffffe000a03d214
  0xfffffe0009ff1d1c: ldr x8, [x19, #0xd8]
- 0xfffffe0009ff1d20: mov w9, #0x127f
+ 0xfffffe000a03d490: mov w9, #0x1282
  0xfffffe0009ff1d40: ldr x8, [x19, #0xd8]
- 0xfffffe0009ff1d44: mov w9, #0x12aa
+ 0xfffffe000a03d4b4: mov w9, #0x12ad
```
##### `0xfffffe0009ff69d8` → `0xfffffe000a042154` (141 → 141 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009ff6b60: add sp, sp, #0x70
- 0xfffffe0009ff6b64: retabsppc 0xfffffe0009ff69dc
+ 0xfffffe000a0422e0: retabsppc 0xfffffe000a042158
  0xfffffe0009ff6b68: ldr x8, [x19, #0xd8]
- 0xfffffe0009ff6b6c: mov w9, #0xf97
+ 0xfffffe000a0422e8: mov w9, #0xf9a
  0xfffffe0009ff6b74: ldr x8, [x19, #0xd8]
- 0xfffffe0009ff6b78: mov w9, #0xf98
+ 0xfffffe000a0422f4: mov w9, #0xf9b
  0xfffffe0009ff6b80: ldr x8, [x19, #0xd8]
- 0xfffffe0009ff6b84: mov w9, #0xf99
+ 0xfffffe000a042300: mov w9, #0xf9c
```
##### `0xfffffe0009ff6c74` → `0xfffffe000a0423f0` (205 → 205 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0009ff6ee4: ldr x8, [x19, #0xd8]
- 0xfffffe0009ff6ee8: mov w9, #0xb37
+ 0xfffffe000a042664: mov w9, #0xb3a
  0xfffffe0009ff6f50: add sp, sp, #0x60
- 0xfffffe0009ff6f54: retabsppc 0xfffffe0009ff6c78
+ 0xfffffe000a0426d0: retabsppc 0xfffffe000a0423f4
  0xfffffe0009ff6f58: ldr x8, [x19, #0xd8]
- 0xfffffe0009ff6f5c: mov w9, #0xb2a
+ 0xfffffe000a0426d8: mov w9, #0xb2d
  0xfffffe0009ff6f7c: ldr x8, [x19, #0xd8]
- 0xfffffe0009ff6f80: mov w9, #0xb02
+ 0xfffffe000a0426fc: mov w9, #0xb05
```
##### `0xfffffe0009ff4ce8` → `0xfffffe000a040464` (78 → 78 instrs — refs: '_iomdCacheReclaimStop', 'IODARTMapper', '(%s) %s::%s: result=%d,_reclaimScheduled=%d\n')
```diff
  0xfffffe0009ff4db0: add sp, sp, #0x50
- 0xfffffe0009ff4db4: retabsppc 0xfffffe0009ff4cec
+ 0xfffffe000a040530: retabsppc 0xfffffe000a040468
  0xfffffe0009ff4df0: add sp, sp, #0x50
- 0xfffffe0009ff4df4: autibsppc 0xfffffe0009ff4cec
+ 0xfffffe000a040570: autibsppc 0xfffffe000a040468
  0xfffffe0009ff4dfc: ldr x8, [x19, #0xd8]
- 0xfffffe0009ff4e00: mov w9, #0x925
+ 0xfffffe000a04057c: mov w9, #0x928
```
##### `0xfffffe0009ff5ad0` → `0xfffffe000a04124c` (328 → 328 instrs — refs: '_iovmAlloc', 'IODARTMapper', '(%s) %s::%s: allocation request for inactive DART: %d pages ')
```diff
  0xfffffe0009ff5df8: add sp, sp, #0xa0
- 0xfffffe0009ff5dfc: retabsppc 0xfffffe0009ff5ad4
+ 0xfffffe000a041578: retabsppc 0xfffffe000a041250
  0xfffffe0009ff5fc0: ldr x8, [x19, #0xd8]
- 0xfffffe0009ff5fc4: mov w9, #0xe02
+ 0xfffffe000a041740: mov w9, #0xe05
  0xfffffe0009ff5fe4: ldr x8, [x19, #0xd8]
- 0xfffffe0009ff5fe8: mov w9, #0xdc3
+ 0xfffffe000a041764: mov w9, #0xdc6
```
##### `0xfffffe0009ff6010` → `0xfffffe000a04178c` (437 → 437 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0009ff6680: add sp, sp, #0x1a0
- 0xfffffe0009ff6684: retabsppc 0xfffffe0009ff6014
+ 0xfffffe000a041e00: retabsppc 0xfffffe000a041790
  0xfffffe0009ff6688: ldr x8, [x23, #0xd8]
- 0xfffffe0009ff668c: mov w9, #0xa3f
+ 0xfffffe000a041e08: mov w9, #0xa42
  0xfffffe0009ff66ac: ldr x8, [x23, #0xd8]
- 0xfffffe0009ff66b0: mov w9, #0xae1
+ 0xfffffe000a041e2c: mov w9, #0xae4
```
##### `0xfffffe0009ff72a4` → `0xfffffe000a042a20` (112 → 112 instrs — refs: '_iovmFree', 'IODARTMapper', '(%s) %s::%s: free request at 0x%08x has different number of ')
```diff
  0xfffffe0009ff737c: add sp, sp, #0xa0
- 0xfffffe0009ff7380: autibsppc 0xfffffe0009ff72a8
+ 0xfffffe000a042afc: autibsppc 0xfffffe000a042a24
  0xfffffe0009ff7438: add sp, sp, #0xa0
- 0xfffffe0009ff743c: retabsppc 0xfffffe0009ff72a8
+ 0xfffffe000a042bb8: retabsppc 0xfffffe000a042a24
  0xfffffe0009ff7440: ldr x8, [x20, #0xd8]
- 0xfffffe0009ff7444: mov w9, #0xfcb
+ 0xfffffe000a042bc0: mov w9, #0xfce
```
##### `0xfffffe0009ff74ec` → `0xfffffe000a042c68` (72 → 72 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009ff75d4: add sp, sp, #0x70
- 0xfffffe0009ff75d8: retabsppc 0xfffffe0009ff74f0
+ 0xfffffe000a042d54: retabsppc 0xfffffe000a042c6c
  0xfffffe0009ff75dc: ldr x8, [x19, #0xd8]
- 0xfffffe0009ff75e0: mov w9, #0xc4e
+ 0xfffffe000a042d5c: mov w9, #0xc51
  0xfffffe0009ff75e8: ldr x8, [x19, #0xd8]
- 0xfffffe0009ff75ec: mov w9, #0xc5d
+ 0xfffffe000a042d68: mov w9, #0xc60
```
##### `0xfffffe0009ff88b8` → `0xfffffe000a044034` (89 → 89 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009ff89e4: add sp, sp, #0x50
- 0xfffffe0009ff89e8: retabsppc 0xfffffe0009ff88bc
+ 0xfffffe000a044164: retabsppc 0xfffffe000a044038
  0xfffffe0009ff89ec: ldr x8, [x19, #0xd8]
- 0xfffffe0009ff89f0: mov w9, #0x1111
+ 0xfffffe000a04416c: mov w9, #0x1114
  0xfffffe0009ff89f8: ldr x8, [x19, #0xd8]
- 0xfffffe0009ff89fc: mov w9, #0x111a
+ 0xfffffe000a044178: mov w9, #0x111d
```
##### `0xfffffe0009ff95c4` → `0xfffffe000a044d40` (822 → 822 instrs — refs: 'iommu-parent', 'NewIODARTMapper', 'IODARTMapper')
```diff
  0xfffffe0009ff9c8c: add sp, sp, #0xb0
- 0xfffffe0009ff9c90: retabsppc 0xfffffe0009ff95c8
+ 0xfffffe000a04540c: retabsppc 0xfffffe000a044d44
  0xfffffe0009ffa248: ldr x8, [x26, #0xd8]
- 0xfffffe0009ffa24c: mov w9, #0x12ee
+ 0xfffffe000a0459c8: mov w9, #0x12f1
  0xfffffe0009ffa278: bl 0xfffffe0009fff784
- 0xfffffe0009ffa27c: mov w8, #0x14d8
+ 0xfffffe000a0459f8: mov w8, #0x14db
```
##### `0xfffffe0009fef180` → `0xfffffe000a03a8f0` (30 → 30 instrs)
```diff
  0xfffffe0009fef1b8: ldp x22, x21, [sp], #0x30
- 0xfffffe0009fef1bc: retabsppc 0xfffffe0009fef184
+ 0xfffffe000a03a92c: retabsppc 0xfffffe000a03a8f4
  0xfffffe0009fef1e4: ldp x22, x21, [sp], #0x30
- 0xfffffe0009fef1e8: autibsppc 0xfffffe0009fef184
+ 0xfffffe000a03a958: autibsppc 0xfffffe000a03a8f4
```
##### `0xfffffe0009ff2690` → `0xfffffe000a03de00` (123 → 123 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed', '_findVMSpace')
```diff
  0xfffffe0009ff26fc: ldr x8, [x21, #0xd8]
- 0xfffffe0009ff2700: mov w9, #0xd64
+ 0xfffffe000a03de70: mov w9, #0xd67
  0xfffffe0009ff2874: add sp, sp, #0x80
- 0xfffffe0009ff2878: retabsppc 0xfffffe0009ff2694
+ 0xfffffe000a03dfe8: retabsppc 0xfffffe000a03de04
```
##### `0xfffffe0009ff41b0` → `0xfffffe000a03f920` (95 → 95 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009ff41fc: add sp, sp, #0x40
- 0xfffffe0009ff4200: retabsppc 0xfffffe0009ff41b4
+ 0xfffffe000a03f970: retabsppc 0xfffffe000a03f924
  0xfffffe0009ff42c8: add sp, sp, #0x40
- 0xfffffe0009ff42cc: autibsppc 0xfffffe0009ff41b4
+ 0xfffffe000a03fa3c: autibsppc 0xfffffe000a03f924
```
##### `0xfffffe0009ff4764` → `0xfffffe000a03fed4` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009ff47a8: add sp, sp, #0x40
- 0xfffffe0009ff47ac: autibsppc 0xfffffe0009ff4768
+ 0xfffffe000a03ff1c: autibsppc 0xfffffe000a03fed8
  0xfffffe0009ff47bc: add sp, sp, #0x40
- 0xfffffe0009ff47c0: retabsppc 0xfffffe0009ff4768
+ 0xfffffe000a03ff30: retabsppc 0xfffffe000a03fed8
```
##### `0xfffffe0009ff47e8` → `0xfffffe000a03ff58` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009ff482c: add sp, sp, #0x40
- 0xfffffe0009ff4830: autibsppc 0xfffffe0009ff47ec
+ 0xfffffe000a03ffa0: autibsppc 0xfffffe000a03ff5c
  0xfffffe0009ff4840: add sp, sp, #0x40
- 0xfffffe0009ff4844: retabsppc 0xfffffe0009ff47ec
+ 0xfffffe000a03ffb4: retabsppc 0xfffffe000a03ff5c
```
##### `0xfffffe0009ff7f1c` → `0xfffffe000a043698` (97 → 97 instrs — refs: 'IODARTMapper.cpp', '"%s: Request begin/end (0x%llx/0x%llx) not page aligned" @%s')
```diff
  0xfffffe0009ff8070: add sp, sp, #0x90
- 0xfffffe0009ff8074: retabsppc 0xfffffe0009ff7f20
+ 0xfffffe000a0437f0: retabsppc 0xfffffe000a04369c
  0xfffffe0009ff8078: ldr x9, [x19, #0xd8]
- 0xfffffe0009ff807c: mov w10, #0xe90
+ 0xfffffe000a0437f8: mov w10, #0xe93
```
##### `0xfffffe0009ff80a0` → `0xfffffe000a04381c` (147 → 147 instrs — refs: '_iovmInsertBatch', 'IODARTMapper', '(%s) %s::%s: VM insert does not fit in VM Space %p - vsPageC')
```diff
  0xfffffe0009ff82c0: add sp, sp, #0x90
- 0xfffffe0009ff82c4: retabsppc 0xfffffe0009ff80a4
+ 0xfffffe000a043a40: retabsppc 0xfffffe000a043820
  0xfffffe0009ff82c8: ldr x8, [x19, #0xd8]
- 0xfffffe0009ff82cc: mov w9, #0xef0
+ 0xfffffe000a043a48: mov w9, #0xef3
```
##### `0xfffffe0009ff82ec` → `0xfffffe000a043a68` (140 → 140 instrs — refs: '_findVMSpaceReserved', 'IODARTMapper', '(%s) %s::%s: Allocated %d pages from page 0x%x in reserved D')
```diff
  0xfffffe0009ff83dc: add sp, sp, #0x80
- 0xfffffe0009ff83e0: retabsppc 0xfffffe0009ff82f0
+ 0xfffffe000a043b5c: retabsppc 0xfffffe000a043a6c
  0xfffffe0009ff84f8: ldr x8, [x21, #0xd8]
- 0xfffffe0009ff84fc: mov w9, #0xed1
+ 0xfffffe000a043c78: mov w9, #0xed4
```
##### `0xfffffe0009ff851c` → `0xfffffe000a043c98` (90 → 90 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0009ff8658: add sp, sp, #0x60
- 0xfffffe0009ff865c: retabsppc 0xfffffe0009ff8520
+ 0xfffffe000a043dd8: retabsppc 0xfffffe000a043c9c
  0xfffffe0009ff8660: ldr x8, [x19, #0xd8]
- 0xfffffe0009ff8664: mov w9, #0x1071
+ 0xfffffe000a043de0: mov w9, #0x1074
```
##### `0xfffffe0009ff8bbc` → `0xfffffe000a044338` (152 → 152 instrs — refs: '_setParameter', 'IODARTMapper', '(%s) %s::%s: Logging options changed: 0x%08X\n')
```diff
  0xfffffe0009ff8df0: add sp, sp, #0x60
- 0xfffffe0009ff8df4: retabsppc 0xfffffe0009ff8bc0
+ 0xfffffe000a044570: retabsppc 0xfffffe000a04433c
  0xfffffe0009ff8df8: ldr x8, [x19, #0xd8]
- 0xfffffe0009ff8dfc: mov w9, #0x11ed
+ 0xfffffe000a044578: mov w9, #0x11f0
```
##### `0xfffffe0009ffa418` → `0xfffffe000a045b94` (32 → 32 instrs — refs: 'IODARTMapper.cpp', '"%s: dynamic mapper dictionary contains reserved \'%s\' proper')
```diff
  0xfffffe0009ffa470: add sp, sp, #0x40
- 0xfffffe0009ffa474: retabsppc 0xfffffe0009ffa41c
- 0xfffffe0009ffa478: mov w8, #0x145f
+ 0xfffffe000a045bf0: retabsppc 0xfffffe000a045b98
+ 0xfffffe000a045bf4: mov w8, #0x1462
```
##### `0xfffffe0009ffd7c8` → `0xfffffe000a048f44` (388 → 388 instrs — refs: 'retrieveVMLimits', 'externalMethod', 'IODARTMapperClient')
```diff
  0xfffffe0009ffdbe4: add sp, sp, #0xa0
- 0xfffffe0009ffdbe8: autibsppc 0xfffffe0009ffd7cc
+ 0xfffffe000a049364: autibsppc 0xfffffe000a048f48
  0xfffffe0009ffdc30: add sp, sp, #0xa0
- 0xfffffe0009ffdc34: retabsppc 0xfffffe0009ffd7cc
+ 0xfffffe000a0493b0: retabsppc 0xfffffe000a048f48
```
##### `0xfffffe0009fff66c` → `0xfffffe000a04ade8` (26 → 26 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009fff6a8: add sp, sp, #0x40
- 0xfffffe0009fff6ac: retabsppc 0xfffffe0009fff670
+ 0xfffffe000a04ae28: retabsppc 0xfffffe000a04adec
  0xfffffe0009fff6b0: ldr x8, [x19, #0xd8]
- 0xfffffe0009fff6b4: mov w9, #0x1009
+ 0xfffffe000a04ae30: mov w9, #0x100c
```
##### `0xfffffe0009fec160` → `0xfffffe000a0378d0` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe0009fec1a4: ldp x29, x30, [sp], #0x10
- 0xfffffe0009fec1a8: retabsppc 0xfffffe0009fec164
+ 0xfffffe000a037918: retabsppc 0xfffffe000a0378d4
```
##### `0xfffffe0009fec1b4` → `0xfffffe000a037924` (17 → 17 instrs — refs: 'dead-mappings')
```diff
  0xfffffe0009fec1f0: ldp x29, x30, [sp], #0x10
- 0xfffffe0009fec1f4: retabsppc 0xfffffe0009fec1b8
+ 0xfffffe000a037964: retabsppc 0xfffffe000a037928
```
##### `0xfffffe0009fec210` → `0xfffffe000a037980` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe0009fec254: ldp x29, x30, [sp], #0x10
- 0xfffffe0009fec258: retabsppc 0xfffffe0009fec214
+ 0xfffffe000a0379c8: retabsppc 0xfffffe000a037984
```
##### `0xfffffe0009fec294` → `0xfffffe000a037a04` (367 → 367 instrs — refs: 'dart-options', 'smmu-options', 'manual-availability')
```diff
  0xfffffe0009fec7a4: add sp, sp, #0x60
- 0xfffffe0009fec7a8: retabsppc 0xfffffe0009fec298
+ 0xfffffe000a037f18: retabsppc 0xfffffe000a037a08
```
##### `0xfffffe0009fec850` → `0xfffffe000a037fc0` (31 → 31 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009fec894: add sp, sp, #0x30
- 0xfffffe0009fec898: retabsppc 0xfffffe0009fec854
+ 0xfffffe000a038008: retabsppc 0xfffffe000a037fc4
```
##### `0xfffffe0009fec8cc` → `0xfffffe000a03803c` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009fec9f8: add sp, sp, #0x50
- 0xfffffe0009fec9fc: autibsppc 0xfffffe0009fec8d0
+ 0xfffffe000a03816c: autibsppc 0xfffffe000a038040
```
##### `0xfffffe0009feca30` → `0xfffffe000a0381a0` (45 → 45 instrs)
```diff
  0xfffffe0009fecadc: ldp x22, x21, [sp], #0x30
- 0xfffffe0009fecae0: retabsppc 0xfffffe0009feca34
+ 0xfffffe000a038250: retabsppc 0xfffffe000a0381a4
```
##### `0xfffffe0009fecae4` → `0xfffffe000a038254` (13 → 13 instrs)
```diff
  0xfffffe0009fecb10: ldp x20, x19, [sp], #0x20
- 0xfffffe0009fecb14: retabsppc 0xfffffe0009fecae8
+ 0xfffffe000a038284: retabsppc 0xfffffe000a038258
```
</details>

#### Added Functions (1)

| New VA | Instrs | Referenced Strings |
| :--- | ---: | :--- |
| `0xfffffe000a040214` | `50` | `_iomdCacheReclaimIsRunning`, `IODARTMapper`, `(%s) %s::%s: result=%d,_reclaimScheduled=%d\n` |

#### Removed Functions (1)

| Old VA | Instrs | Referenced Strings |
| :--- | ---: | :--- |
| `0xfffffe0009ff4b44` | `50` | `_iomdCacheReclaimIsRunning`, `IODARTMapper`, `(%s) %s::%s: result=%d,_reclaimScheduled=%d\n` |
