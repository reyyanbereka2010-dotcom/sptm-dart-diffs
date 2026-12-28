# DART High-Level Diff: 27.0.1 (24A446) → 27.2 (24B119)

## Kext Overview

| Kext | Status | Functions (Old → New) | Changed / Added / Removed | Strings (+/-) |
| :--- | :--- | :---: | :---: | :---: |
| `com.apple.driver.AppleT8110DART` | `changed` | `169 → 172` | `115 / +3 / -0` | `+1 / -1` |
| `com.apple.driver.AudioSharedDARTMapperProxy` | `changed` | `158 → 158` | `59 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.IODARTFamily` | `changed` | `398 → 398` | `222 / +1 / -1` | `+0 / -0` |

## `com.apple.driver.AppleT8110DART` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe0007799e70` → `0xfffffe00077ae680`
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
| `0xfffffe0009758508` | `0xfffffe00098175f4` | `166 → 166` | `25` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleT8110DART.cpp` |
| `0xfffffe0009754824` | `0xfffffe00098138d0` | `125 → 141` | `24` | `/AppleT8110DART.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097563f0` | `0xfffffe00098154dc` | `498 → 498` | `23` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `unknown`, +1 more |
| `0xfffffe0009751e94` | `0xfffffe0009810f00` | `255 → 271` | `20` | `_prepareForPowerDown`, `AppleT8110DART`, `(%s) %s::%s: TLIMITs clamped. Client reset required!\n`, `/AppleT8110DART.h`, +4 more |
| `0xfffffe000974db7c` | `0xfffffe000980ca0c` | `638 → 640` | `14` | `start`, `AppleT8110DART`, `(%s) %s::%s: Full state capture log option ignored -- requires l…`, `dart-id`, +8 more |
| `0xfffffe000974e574` | `0xfffffe000980d40c` | `1034 → 1034` | `14` | `sids`, `bypass`, `bypass-address`, `pio-granularity`, +53 more |
| `0xfffffe000974f59c` | `0xfffffe000980e434` | `1446 → 1446` | `14` | `protection-granularity`, `vm-size`, `vm-base`, `vm-alignment`, +23 more |
| `0xfffffe0009751084` | `0xfffffe000980ff1c` | `599 → 599` | `14` | `dual-vc-llt-workaround-%d`, `filter-data-instance-%d`, `dapf-instance-%d`, `allow-dram-apf-slices-%d`, +7 more |
| `0xfffffe000975588c` | `0xfffffe0009814978` | `416 → 416` | `14` | `SMMU`, `DART`, ` after shutdown`, `_fatalException`, +28 more |
| `0xfffffe000975b248` | `0xfffffe000981a334` | `230 → 230` | `14` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleT8110DART.cpp` |
| `0xfffffe00097519e0` | `0xfffffe0009810878` | `128 → 128` | `9` | `clock-protection-slice-index`, `dart-ungang-shared-ps`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009753908` | `0xfffffe00098129b4` | `177 → 177` | `9` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000975733c` | `0xfffffe0009816428` | `339 → 339` | `9` | `AppleT8110DART.cpp`, `no `, `"%s (%p): Secondary exception DART instance %u %sSID %d" @%s:%d`, `_secondaryException`, +9 more |
| `0xfffffe0009753248` | `0xfffffe00098122f4` | `154 → 154` | `7` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009753bcc` | `0xfffffe0009812c78` | `189 → 189` | `7` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `(%s) %s:%u: VERIFY failed`, +2 more |
| `0xfffffe0009754a18` | `0xfffffe0009813b04` | `216 → 216` | `7` | `AppleT8110DART.cpp`, `"%s (%p): Segment table changed: md %p page %#x segmentRefs[%#ll…`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffe0009750f08` | `0xfffffe000980fda0` | `95 → 95` | `6` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009752c9c` | `0xfffffe0009811d48` | `109 → 109` | `6` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `"%s: failed to create dynamic SID %u for mapper %p: 0x%x" @%s:%d` |
| `0xfffffe0009753664` | `0xfffffe0009812710` | `144 → 144` | `6` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe0009757d28` | `0xfffffe0009816e14` | `47 → 47` | `6` | — |
| `0xfffffe00097587a0` | `0xfffffe000981788c` | `2709 → 2709` | `6` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000975bbec` | `0xfffffe000981ad50` | `140 → 140` | `6` | `still`, `not`, `_gapfAssertState`, `AppleT8110DART`, +5 more |
| `0xfffffe000975c31c` | `0xfffffe000981b480` | `110 → 110` | `6` | `AppleT8110DART.cpp`, `"%s (%p): Instance %d SID %d TTBR (0x%08x) is not valid" @%s:%d`, `"%s (%p): Instance %d SID %d TTBR (0x%08x) PA 0x%016llx != expec…`, `"%s (%p): Instance %d is not locked" @%s:%d`, +2 more |
| `0xfffffe0009751be0` | `0xfffffe0009810a78` | `72 → 72` | `5` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000975276c` | `0xfffffe0009811818` | `74 → 74` | `5` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009752e50` | `0xfffffe0009811efc` | `140 → 140` | `5` | `AppleT8110DART.cpp`, `"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffe0009753ec0` | `0xfffffe0009812f6c` | `110 → 110` | `5` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000975534c` | `0xfffffe0009814438` | `336 → 336` | `5` | `write`, `read`, ` after shutdown`, ` when unavailable`, +15 more |
| `0xfffffe0009750c34` | `0xfffffe000980facc` | `152 → 152` | `4` | `dart-tunables-instance-%d`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009752894` | `0xfffffe0009811940` | `168 → 168` | `4` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009754ec4` | `0xfffffe0009813fb0` | `290 → 290` | `4` | `SMMU`, `DART`, ` after shutdown`, `_fatalExceptionPreGen2_2`, +26 more |
| `0xfffffe0009757ea0` | `0xfffffe0009816f8c` | `44 → 44` | `4` | — |
| `0xfffffe0009758364` | `0xfffffe0009817450` | `105 → 105` | `4` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleT8110DART.cpp` |
| `0xfffffe000975b5e0` | `0xfffffe000981a6cc` | `101 → 101` | `4` | `AppleT8110DART.cpp`, `"%s[%d]: full bypass mode not supported and bypass-%d property d…`, `"%s[%d]: page size is incorrectly configured: config %#x actual …`, `"%s[%d]: access region protection is incorrectly configured: EDT…` |
| `0xfffffe000975b774` | `0xfffffe000981a860` | `112 → 112` | `4` | `_dartInitializeStateCapture`, `AppleT8110DART`, `(%s) %s::%s: DART state capture %p\n`, `/AppleT8110DART.cpp`, +1 more |
| `0xfffffe000975b934` | `0xfffffe000981aa20` | `124 → 124` | `4` | `_smmuInitializeStateCapture`, `AppleT8110DART`, `(%s) %s::%s: SMMU state capture %p\n`, `/AppleT8110DART.cpp`, +1 more |
| `0xfffffe00097523d4` | `0xfffffe0009811480` | `85 → 85` | `3` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009752b34` | `0xfffffe0009811be0` | `90 → 90` | `3` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009753080` | `0xfffffe000981212c` | `43 → 43` | `3` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `"%s: Unsupported DART version %x" @%s:%d` |
| `0xfffffe00097542c4` | `0xfffffe0009813370` | `261 → 261` | `3` | `_interruptAction`, `AppleT8110DART`, `(%s) %s::%s: DART interrupt while dirty shutdown is in progress\…`, `(%s) %s::%s: Spurious DART/SMMU interrupt: interrupt index %d\n`, +2 more |
| `0xfffffe0009755f0c` | `0xfffffe0009814ff8` | `250 → 250` | `3` | `read`, `write`, ` after shutdown`, ` when unavailable`, +11 more |
| `0xfffffe0009756be0` | `0xfffffe0009815ccc` | `139 → 139` | `3` | — |
| `0xfffffe0009756e0c` | `0xfffffe0009815ef8` | `224 → 224` | `3` | — |
| `0xfffffe000975718c` | `0xfffffe0009816278` | `54 → 54` | `3` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009757264` | `0xfffffe0009816350` | `54 → 54` | `3` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097580e8` | `0xfffffe00098171d4` | `159 → 159` | `3` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000975c4d4` | `0xfffffe000981b638` | `67 → 67` | `3` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000974d8c0` | `0xfffffe000980c750` | `19 → 19` | `2` | `AppleT8110DART` |
| `0xfffffe000974d994` | `0xfffffe000980c824` | `15 → 15` | `2` | — |
| `0xfffffe000974d9f8` | `0xfffffe000980c888` | `19 → 19` | `2` | `AppleT8110DART` |
| `0xfffffe000974da44` | `0xfffffe000980c8d4` | `27 → 27` | `2` | — |
| `0xfffffe0009750e94` | `0xfffffe000980fd2c` | `16 → 16` | `2` | — |
| `0xfffffe0009751d78` | `0xfffffe0009810de4` | `71 → 71` | `2` | — |
| `0xfffffe0009752300` | `0xfffffe00098113ac` | `53 → 53` | `2` | — |
| `0xfffffe00097531cc` | `0xfffffe0009812278` | `31 → 31` | `2` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097534b0` | `0xfffffe000981255c` | `69 → 69` | `2` | — |
| `0xfffffe00097535c4` | `0xfffffe0009812670` | `40 → 40` | `2` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe0009754198` | `0xfffffe0009813244` | `75 → 75` | `2` | `%s-%d`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe00097546d8` | `0xfffffe0009813784` | `19 → 19` | `2` | — |
| `0xfffffe0009754d80` | `0xfffffe0009813e6c` | `81 → 81` | `2` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| … | … | … | … | _55 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 115)</i></summary>

##### `0xfffffe0009758508` → `0xfffffe00098175f4` (166 → 166 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed', '/AppleT8110DART.cpp')
```diff
  0xfffffe0009758548: stp q0, q0, [sp, #0x20]
- 0xfffffe000975854c: ldr w8, [x0, #0x16a4]
+ 0xfffffe0009817638: ldr w8, [x0, #0x16b0]
  0xfffffe0009758554: mov x9, #0x0
- 0xfffffe0009758558: mov w10, #0x16a8
+ 0xfffffe0009817644: mov w10, #0x16b8
  0xfffffe0009758598: mov x20, #0x0
- 0xfffffe000975859c: mov w8, #0x16a8
+ 0xfffffe0009817688: mov w8, #0x16b8
  0xfffffe00097585c4: cbnz w0, 0xfffffe0009758788
- 0xfffffe00097585c8: ldr w8, [x19, #0x16a4]
+ 0xfffffe00098176b4: ldr w8, [x19, #0x16b0]
  0xfffffe00097586e0: str x8, [x9, #0x8]
- 0xfffffe00097586e4: ldr w8, [x19, #0x16a4]
+ 0xfffffe00098177d0: ldr w8, [x19, #0x16b0]
  0xfffffe0009758738: add sp, sp, #0xb0
- 0xfffffe000975873c: retabsppc 0xfffffe000975850c
+ 0xfffffe0009817828: retabsppc 0xfffffe00098175f8
+ 0xfffffe000981782c: ldr x8, [x19, #0xc30]
+ 0xfffffe0009817830: mov w9, #0x4bc
+ 0xfffffe0009817834: b 0xfffffe0009817858
+ 0xfffffe0009817838: ldr x8, [x19, #0xc30]
+ 0xfffffe000981783c: mov w9, #0x4bb
+ 0xfffffe0009817840: b 0xfffffe0009817858
+ 0xfffffe0009817844: ldr x8, [x19, #0xc30]
+ 0xfffffe0009817848: mov w9, #0x4ba
+ 0xfffffe000981784c: b 0xfffffe0009817858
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
+ 0xfffffe0009817878: mov w9, #0x14b3
  ... (25 changed ops total, truncated)
```
##### `0xfffffe0009754824` → `0xfffffe00098138d0` (125 → 141 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: VERIFY failed', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009754848: ldrb w8, [x0, #0xc60]
- 0xfffffe000975484c: tbz w8, #0x0, 0xfffffe00097549d0
+ 0xfffffe00098138f8: tbz w8, #0x0, 0xfffffe0009813abc
  0xfffffe0009754854: bl 0xfffffe000975d618
- 0xfffffe0009754858: tbz w0, #0x0, 0xfffffe00097549dc
+ 0xfffffe0009813904: tbz w0, #0x0, 0xfffffe0009813ac8
  0xfffffe000975485c: ldrb w8, [x19, #0xc66]
- 0xfffffe0009754860: tbz w8, #0x0, 0xfffffe00097549e8
+ 0xfffffe000981390c: tbz w8, #0x0, 0xfffffe0009813ad4
  0xfffffe0009754870: ldrb w8, [x19, #0xc64]
- 0xfffffe0009754874: tbz w8, #0x0, 0xfffffe000975498c
+ 0xfffffe0009813920: tbz w8, #0x0, 0xfffffe0009813a78
  0xfffffe0009754878: ldrb w8, [x19, #0xc6d]
- 0xfffffe000975487c: tbz w8, #0x0, 0xfffffe0009754890
+ 0xfffffe0009813928: tbz w8, #0x0, 0xfffffe0009813938
  0xfffffe0009754880: adrp x8, 0xfffffe000b94d000
- 0xfffffe0009754884: ldr x0, [x8, #0x528]
+ 0xfffffe0009813930: add x8, x8, #0xec0
+ 0xfffffe0009813934: b 0xfffffe0009813950
+ 0xfffffe0009813938: mov w8, #0x16a0
+ 0xfffffe000981393c: add x8, x19, x8
+ 0xfffffe0009813940: ldrb w8, [x8]
+ 0xfffffe0009813944: tbz w8, #0x0, 0xfffffe000981395c
+ 0xfffffe0009813948: mov w8, #0x16a8
+ 0xfffffe000981394c: add x8, x19, x8
+ 0xfffffe0009813950: ldr x0, [x8]
  0xfffffe00097548a4: bl 0xfffffe000975d718
- 0xfffffe00097548a8: cbnz w0, 0xfffffe00097549f4
+ 0xfffffe0009813974: cbnz w0, 0xfffffe0009813ae0
  0xfffffe00097548b4: adrp x8, 0xfffffe000b94d000
- 0xfffffe00097548b8: ldr x0, [x8, #0x528]
+ 0xfffffe0009813984: add x8, x8, #0xec0
+ 0xfffffe0009813988: b 0xfffffe00098139a4
+ 0xfffffe000981398c: mov w8, #0x16a0
+ 0xfffffe0009813990: add x8, x19, x8
+ 0xfffffe0009813994: ldrb w8, [x8]
+ 0xfffffe0009813998: tbz w8, #0x0, 0xfffffe00098139ac
+ 0xfffffe000981399c: mov w8, #0x16a8
+ 0xfffffe00098139a0: add x8, x19, x8
+ 0xfffffe00098139a4: ldr x0, [x8]
  ... (24 changed ops total, truncated)
```
##### `0xfffffe00097563f0` → `0xfffffe00098154dc` (498 → 498 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffe000975647c: lsr x13, x9, #14
- 0xfffffe0009756480: add x10, x8, #0x8e8
+ 0xfffffe000981556c: add x10, x8, #0x8f8
  0xfffffe0009756488: stp x9, x10, [x29, #-0x90]
- 0xfffffe000975648c: add x9, x8, #0x8c8
- 0xfffffe0009756490: add x8, x8, #0x8d8
+ 0xfffffe0009815578: add x9, x8, #0x8d8
+ 0xfffffe000981557c: add x8, x8, #0x8e8
  0xfffffe0009756494: stp x8, x9, [x29, #-0xa0]
- 0xfffffe0009756498: mov w8, #0x1908
+ 0xfffffe0009815584: mov w8, #0x1918
  0xfffffe00097564a0: add x23, x21, #0x20
- 0xfffffe00097564a4: mov w8, #0x1928
+ 0xfffffe0009815590: mov w8, #0x1938
  0xfffffe00097564ac: add x28, x21, #0x30
- 0xfffffe00097564b0: mov w8, #0x1890
+ 0xfffffe000981559c: mov w8, #0x18a0
  0xfffffe00097564b4: add x8, x19, x8
- 0xfffffe00097564b8: mov w9, #0x1848
+ 0xfffffe00098155a4: mov w9, #0x1858
  0xfffffe00097564cc: str w9, [sp, #0x94]
- 0xfffffe00097564d0: mov w9, #0x1850
+ 0xfffffe00098155bc: mov w9, #0x1860
  0xfffffe00097564d8: str x9, [sp, #0x78]
- 0xfffffe00097564dc: mov w9, #0x1858
+ 0xfffffe00098155c8: mov w9, #0x1868
  0xfffffe00097564e4: str x9, [sp, #0x80]
- 0xfffffe00097564e8: mov w9, #0x1810
+ 0xfffffe00098155d4: mov w9, #0x1820
  0xfffffe0009756514: tst w12, #0x8
- 0xfffffe0009756518: mov w9, #0x1830
+ 0xfffffe0009815604: mov w9, #0x1840
+ 0xfffffe0009815608: mov w10, #0x1838
+ 0xfffffe000981560c: csel x9, x10, x9, eq
+ 0xfffffe0009815610: tst w12, #0xc
+ 0xfffffe0009815614: mov w10, #0x1830
+ 0xfffffe0009815618: csel x9, x10, x9, eq
+ 0xfffffe000981561c: tst w12, #0xe
  0xfffffe0009756520: csel x9, x10, x9, eq
- 0xfffffe0009756524: tst w12, #0xc
- 0xfffffe0009756528: mov w10, #0x1820
- 0xfffffe000975652c: csel x9, x10, x9, eq
- 0xfffffe0009756530: tst w12, #0xe
- 0xfffffe0009756534: mov w10, #0x1818
- 0xfffffe0009756538: csel x9, x10, x9, eq
  ... (23 changed ops total, truncated)
```
##### `0xfffffe0009751e94` → `0xfffffe0009810f00` (255 → 271 instrs — refs: '_prepareForPowerDown', 'AppleT8110DART', '(%s) %s::%s: TLIMITs clamped. Client reset required!\n')
```diff
  0xfffffe0009751ecc: bl 0xfffffe000975d618
- 0xfffffe0009751ed0: tbz w0, #0x0, 0xfffffe000975221c
+ 0xfffffe0009810f3c: tbz w0, #0x0, 0xfffffe00098112c8
  0xfffffe0009751ed4: ldrb w8, [x19, #0xc60]
- 0xfffffe0009751ed8: tbz w8, #0x0, 0xfffffe0009752228
+ 0xfffffe0009810f44: tbz w8, #0x0, 0xfffffe00098112d4
  0xfffffe0009751ee4: ldrb w8, [x19, #0xc67]
- 0xfffffe0009751ee8: tbnz w8, #0x0, 0xfffffe0009752234
+ 0xfffffe0009810f54: tbnz w8, #0x0, 0xfffffe00098112e0
  0xfffffe0009751f10: bl 0xfffffe000975d718
- 0xfffffe0009751f14: cbnz w0, 0xfffffe000975227c
+ 0xfffffe0009810f80: cbnz w0, 0xfffffe0009811328
  0xfffffe0009751fb4: cmp x24, #0x4
- 0xfffffe0009751fb8: b.hs 0xfffffe00097521ec
+ 0xfffffe0009811024: b.hs 0xfffffe0009811298
  0xfffffe0009751fe0: cmp x24, #0x2
- 0xfffffe0009751fe4: b.hs 0xfffffe00097521e0
+ 0xfffffe0009811050: b.hs 0xfffffe000981128c
  0xfffffe000975201c: b 0xfffffe0009752038
- 0xfffffe0009752020: cbnz x24, 0xfffffe00097521f8
+ 0xfffffe000981108c: cbnz x24, 0xfffffe00098112a4
  0xfffffe0009752100: ldr x8, [x19, #0xc30]
- 0xfffffe0009752104: mov w9, #0xd35
- 0xfffffe0009752108: b 0xfffffe0009752284
+ 0xfffffe0009811170: mov w9, #0xd46
+ 0xfffffe0009811174: b 0xfffffe0009811330
  0xfffffe0009752110: cmp w21, w8
- 0xfffffe0009752114: b.hs 0xfffffe000975224c
+ 0xfffffe0009811180: b.hs 0xfffffe00098112f8
  0xfffffe0009752118: ldrb w8, [x19, #0xc69]
- 0xfffffe000975211c: tbnz w8, #0x0, 0xfffffe00097521ac
+ 0xfffffe0009811188: tbnz w8, #0x0, 0xfffffe0009811258
  0xfffffe0009752128: adrp x8, 0xfffffe000b94d000
- 0xfffffe000975212c: ldr x0, [x8, #0x528]
+ 0xfffffe0009811198: add x8, x8, #0xec0
+ 0xfffffe000981119c: b 0xfffffe00098111b8
+ 0xfffffe00098111a0: mov w8, #0x16a0
+ 0xfffffe00098111a4: add x8, x19, x8
+ 0xfffffe00098111a8: ldrb w8, [x8]
+ 0xfffffe00098111ac: tbz w8, #0x0, 0xfffffe00098111c0
+ 0xfffffe00098111b0: mov w8, #0x16a8
+ 0xfffffe00098111b4: add x8, x19, x8
+ 0xfffffe00098111b8: ldr x0, [x8]
  ... (20 changed ops total, truncated)
```
##### `0xfffffe000974db7c` → `0xfffffe000980ca0c` (638 → 640 instrs — refs: 'start', 'AppleT8110DART', '(%s) %s::%s: Full state capture log option ignored -- requir')
```diff
  0xfffffe000974dc14: blraa x8, x17
- 0xfffffe000974dc18: tbz w0, #0x0, 0xfffffe000974e504
+ 0xfffffe000980caa8: tbz w0, #0x0, 0xfffffe000980d39c
  0xfffffe000974dca8: str x0, [x19, #0xc28]
- 0xfffffe000974dcac: cbz x0, 0xfffffe000974e510
+ 0xfffffe000980cb3c: cbz x0, 0xfffffe000980d3a8
  0xfffffe000974dcf8: bl 0xfffffe000975d5c8
- 0xfffffe000974dcfc: cbz x0, 0xfffffe000974e51c
+ 0xfffffe000980cb8c: cbz x0, 0xfffffe000980d3b4
  0xfffffe000974dd20: cmp w0, #0x4
- 0xfffffe000974dd24: b.ne 0xfffffe000974e528
+ 0xfffffe000980cbb4: b.ne 0xfffffe000980d3c0
  0xfffffe000974dd84: bl 0xfffffe000975d5c8
- 0xfffffe000974dd88: cbz x0, 0xfffffe000974e534
+ 0xfffffe000980cc18: cbz x0, 0xfffffe000980d3cc
  0xfffffe000974ddb8: ccmp w9, #0x0, #0x0, ls
- 0xfffffe000974ddbc: b.ne 0xfffffe000974e540
+ 0xfffffe000980cc4c: b.ne 0xfffffe000980d3d8
  0xfffffe000974de54: cmp w16, w14
- 0xfffffe000974de58: b.ne 0xfffffe000974e4c4
- 0xfffffe000974de5c: ldr w16, [x19, #0x17b0]
+ 0xfffffe000980cce8: b.ne 0xfffffe000980d35c
+ 0xfffffe000980ccec: ldr w16, [x19, #0x17c0]
  0xfffffe000974de60: cmp w16, #0x2
- 0xfffffe000974de64: b.hs 0xfffffe000974e4ac
+ 0xfffffe000980ccf4: b.hs 0xfffffe000980d344
  0xfffffe000974de68: add w3, w16, #0x1
- 0xfffffe000974de6c: str w3, [x19, #0x17b0]
+ 0xfffffe000980ccfc: str w3, [x19, #0x17c0]
  0xfffffe000974de9c: cmp w16, w1
- 0xfffffe000974dea0: b.ne 0xfffffe000974e4c4
- 0xfffffe000974dea4: ldr w16, [x19, #0x16a4]
+ 0xfffffe000980cd30: b.ne 0xfffffe000980d35c
+ 0xfffffe000980cd34: ldr w16, [x19, #0x16b0]
  0xfffffe000974dea8: cmp w16, #0x4
- 0xfffffe000974deac: b.hs 0xfffffe000974e494
+ 0xfffffe000980cd3c: b.hs 0xfffffe000980d32c
  0xfffffe000974deb0: add w3, w16, #0x1
- 0xfffffe000974deb4: str w3, [x19, #0x16a4]
+ 0xfffffe000980cd44: str w3, [x19, #0x16b0]
  ... (14 changed ops total, truncated)
```
##### `0xfffffe000974e574` → `0xfffffe000980d40c` (1034 → 1034 instrs — refs: 'sids', 'bypass', 'bypass-address')
```diff
  0xfffffe000974ec3c: cbz x0, 0xfffffe000974ec48
- 0xfffffe000974ec40: ldr w8, [x19, #0x16a4]
+ 0xfffffe000980dad8: ldr w8, [x19, #0x16b0]
  0xfffffe000974ed10: ldr w8, [x19, #0x14d8]
- 0xfffffe000974ed14: ldr w9, [x19, #0x16a4]
+ 0xfffffe000980dbac: ldr w9, [x19, #0x16b0]
  0xfffffe000974ed18: add w8, w9, w8
- 0xfffffe000974ed1c: ldr w9, [x19, #0x1728]
- 0xfffffe000974ed20: ldr w10, [x19, #0x17b0]
+ 0xfffffe000980dbb4: ldr w9, [x19, #0x1738]
+ 0xfffffe000980dbb8: ldr w10, [x19, #0x17c0]
  0xfffffe000974ed28: add w8, w8, w9
- 0xfffffe000974ed2c: ldr w9, [x19, #0x17b4]
- 0xfffffe000974ed30: ldr w10, [x19, #0x17b8]
+ 0xfffffe000980dbc4: ldr w9, [x19, #0x17c4]
+ 0xfffffe000980dbc8: ldr w10, [x19, #0x17c8]
  0xfffffe000974f144: bl 0xfffffe000975d678
- 0xfffffe000974f148: str x0, [x19, #0x17f0]
+ 0xfffffe000980dfe0: str x0, [x19, #0x1800]
  0xfffffe000974f158: bl 0xfffffe000975d678
- 0xfffffe000974f15c: str x0, [x19, #0x17f8]
+ 0xfffffe000980dff4: str x0, [x19, #0x1808]
  0xfffffe000974f16c: bl 0xfffffe000975d678
- 0xfffffe000974f170: str x0, [x19, #0x1800]
+ 0xfffffe000980e008: str x0, [x19, #0x1810]
  0xfffffe000974f180: bl 0xfffffe000975d678
- 0xfffffe000974f184: str x0, [x19, #0x1808]
+ 0xfffffe000980e01c: str x0, [x19, #0x1818]
  0xfffffe000974f194: bl 0xfffffe000975d678
- 0xfffffe000974f198: str x0, [x19, #0x1810]
+ 0xfffffe000980e030: str x0, [x19, #0x1820]
  0xfffffe000974f1a8: bl 0xfffffe000975d678
- 0xfffffe000974f1ac: str x0, [x19, #0x1818]
+ 0xfffffe000980e044: str x0, [x19, #0x1828]
  0xfffffe000974f1bc: bl 0xfffffe000975d678
- 0xfffffe000974f1c0: str x0, [x19, #0x1820]
+ 0xfffffe000980e058: str x0, [x19, #0x1830]
  0xfffffe000974f1d0: bl 0xfffffe000975d678
- 0xfffffe000974f1d4: str x0, [x19, #0x1828]
+ 0xfffffe000980e06c: str x0, [x19, #0x1838]
  ... (14 changed ops total, truncated)
```
##### `0xfffffe000974f59c` → `0xfffffe000980e434` (1446 → 1446 instrs — refs: 'protection-granularity', 'vm-size', 'vm-base')
```diff
  0xfffffe000974f8b4: ldr x8, [x19, #0xc30]
- 0xfffffe000974f8b8: mov w9, #0xe3d
+ 0xfffffe000980e750: mov w9, #0xe4a
  0xfffffe000974fc38: ldr x8, [x19, #0xc30]
- 0xfffffe000974fc3c: mov w9, #0xeb8
+ 0xfffffe000980ead4: mov w9, #0xec5
  0xfffffe0009750014: ldr x8, [x19, #0xc30]
- 0xfffffe0009750018: mov w9, #0xf1d
+ 0xfffffe000980eeb0: mov w9, #0xf2a
  0xfffffe00097500c4: ldr x8, [x19, #0xc30]
- 0xfffffe00097500c8: mov w9, #0xf26
+ 0xfffffe000980ef60: mov w9, #0xf33
  0xfffffe0009750170: ldr x8, [x19, #0xc30]
- 0xfffffe0009750174: mov w9, #0xf2d
+ 0xfffffe000980f00c: mov w9, #0xf3a
  0xfffffe00097508ec: add sp, sp, #0x150
- 0xfffffe00097508f0: retabsppc 0xfffffe000974f5a0
+ 0xfffffe000980f788: retabsppc 0xfffffe000980e438
  0xfffffe00097508fc: ldp x13, x12, [x12]
- 0xfffffe0009750900: mov w14, #0x103e
+ 0xfffffe000980f798: mov w14, #0x104b
  0xfffffe000975092c: ldr x8, [x19, #0xc30]
- 0xfffffe0009750930: mov w9, #0xfc2
+ 0xfffffe000980f7c8: mov w9, #0xfcf
  0xfffffe0009750940: ldr x8, [x19, #0xc30]
- 0xfffffe0009750944: mov w9, #0xfa3
+ 0xfffffe000980f7dc: mov w9, #0xfb0
  0xfffffe000975094c: ldr x8, [x19, #0xc30]
- 0xfffffe0009750950: mov w9, #0xf0a
+ 0xfffffe000980f7e8: mov w9, #0xf17
  0xfffffe0009750958: ldr x8, [x19, #0xc30]
- 0xfffffe000975095c: mov w9, #0xf3f
+ 0xfffffe000980f7f4: mov w9, #0xf4c
  0xfffffe0009750964: ldr x8, [x19, #0xc30]
- 0xfffffe0009750968: mov w9, #0xfe7
+ 0xfffffe000980f800: mov w9, #0xff4
  0xfffffe0009750970: ldr x8, [x19, #0xc30]
- 0xfffffe0009750974: mov w9, #0x102f
+ 0xfffffe000980f80c: mov w9, #0x103c
  0xfffffe000975097c: ldr x8, [x19, #0xc30]
- 0xfffffe0009750980: mov w9, #0xfde
+ 0xfffffe000980f818: mov w9, #0xfeb
  ... (14 changed ops total, truncated)
```
##### `0xfffffe0009751084` → `0xfffffe000980ff1c` (599 → 599 instrs — refs: 'dual-vc-llt-workaround-%d', 'filter-data-instance-%d', 'dapf-instance-%d')
```diff
  0xfffffe00097510f8: mov x8, #0x0
- 0xfffffe00097510fc: mov w9, #0x1730
+ 0xfffffe000980ff94: mov w9, #0x1740
  0xfffffe0009751180: mov x21, x0
- 0xfffffe0009751184: ldr w8, [x19, #0x1728]
+ 0xfffffe000981001c: ldr w8, [x19, #0x1738]
  0xfffffe000975137c: bl 0xfffffe000975d678
- 0xfffffe0009751380: mov w8, #0x1730
+ 0xfffffe0009810218: mov w8, #0x1740
  0xfffffe000975184c: ldp x28, x27, [sp], #0x60
- 0xfffffe0009751850: retabsppc 0xfffffe0009751088
+ 0xfffffe00098106e8: retabsppc 0xfffffe000980ff20
  0xfffffe0009751854: ldr x8, [x19, #0xc30]
- 0xfffffe0009751858: mov w9, #0x12a7
+ 0xfffffe00098106f0: mov w9, #0x12b4
  0xfffffe000975187c: ldp x10, x11, [x11]
- 0xfffffe0009751880: mov w12, #0x12d3
+ 0xfffffe0009810718: mov w12, #0x12e0
  0xfffffe00097518a8: ldp x11, x10, [x13, #0x8]
- 0xfffffe00097518ac: mov w12, #0x1358
+ 0xfffffe0009810744: mov w12, #0x1365
  0xfffffe00097518d4: ldr x8, [x19, #0xc30]
- 0xfffffe00097518d8: mov w9, #0x1319
+ 0xfffffe0009810770: mov w9, #0x1326
  0xfffffe00097518e0: ldr x8, [x19, #0xc30]
- 0xfffffe00097518e4: mov w9, #0x134c
+ 0xfffffe000981077c: mov w9, #0x1359
  0xfffffe00097518ec: ldr x8, [x19, #0xc30]
- 0xfffffe00097518f0: mov w9, #0x1348
+ 0xfffffe0009810788: mov w9, #0x1355
  0xfffffe00097518f8: ldr x8, [x19, #0xc30]
- 0xfffffe00097518fc: mov w9, #0x1353
+ 0xfffffe0009810794: mov w9, #0x1360
  0xfffffe000975191c: ldr x8, [x19, #0xc30]
- 0xfffffe0009751920: mov w9, #0x12a3
+ 0xfffffe00098107b8: mov w9, #0x12b0
  0xfffffe0009751928: ldr x8, [x19, #0xc30]
- 0xfffffe000975192c: mov w9, #0x12dc
+ 0xfffffe00098107c4: mov w9, #0x12e9
  0xfffffe0009751954: ldr x8, [x19, #0xc30]
- 0xfffffe0009751958: mov w9, #0x12b0
+ 0xfffffe00098107f0: mov w9, #0x12bd
  ... (14 changed ops total, truncated)
```
##### `0xfffffe000975588c` → `0xfffffe0009814978` (416 → 416 instrs — refs: 'SMMU', 'DART', ' after shutdown')
```diff
  0xfffffe0009755a38: mov w9, #0x4000
- 0xfffffe0009755a3c: mov w10, #0x1890
+ 0xfffffe0009814b28: mov w10, #0x18a0
  0xfffffe0009755a70: mov w9, #0x1
- 0xfffffe0009755a74: mov w10, #0x1818
+ 0xfffffe0009814b60: mov w10, #0x1828
  0xfffffe0009755a94: mov w9, #0x2
- 0xfffffe0009755a98: mov w10, #0x1820
+ 0xfffffe0009814b84: mov w10, #0x1830
  0xfffffe0009755ab8: mov w9, #0x4
- 0xfffffe0009755abc: mov w10, #0x1828
+ 0xfffffe0009814ba8: mov w10, #0x1838
  0xfffffe0009755adc: mov w8, #0x1
- 0xfffffe0009755ae0: mov w10, #0x1830
+ 0xfffffe0009814bcc: mov w10, #0x1840
  0xfffffe0009755bac: add sp, sp, #0xc0
- 0xfffffe0009755bb0: retabsppc 0xfffffe0009755890
+ 0xfffffe0009814c9c: retabsppc 0xfffffe000981497c
  0xfffffe0009755bc4: mov w8, #0x1
- 0xfffffe0009755bc8: mov w10, #0x1838
+ 0xfffffe0009814cb4: mov w10, #0x1848
  0xfffffe0009755be4: ldrsw x16, [x17, x16, lsl #2]
- 0xfffffe0009755be8: adr x17, 0xfffffe0009755be8
+ 0xfffffe0009814cd4: adr x17, 0xfffffe0009814cd4
  0xfffffe0009755bf8: mov w9, #0x20
- 0xfffffe0009755bfc: mov w10, #0x1840
+ 0xfffffe0009814ce8: mov w10, #0x1850
  0xfffffe0009755c10: mov w9, #0x2000
- 0xfffffe0009755c14: mov w10, #0x1888
+ 0xfffffe0009814d00: mov w10, #0x1898
  0xfffffe0009755c28: mov w9, #0x800
- 0xfffffe0009755c2c: mov w10, #0x1878
+ 0xfffffe0009814d18: mov w10, #0x1888
  0xfffffe0009755c54: mov w9, #0x100000
- 0xfffffe0009755c58: mov w10, #0x18a8
+ 0xfffffe0009814d44: mov w10, #0x18b8
  0xfffffe0009755c6c: mov w9, #0x1000
- 0xfffffe0009755c70: mov w10, #0x1880
+ 0xfffffe0009814d5c: mov w10, #0x1890
  0xfffffe0009755c88: mov w9, #0x400
- 0xfffffe0009755c8c: mov w10, #0x1870
+ 0xfffffe0009814d78: mov w10, #0x1880
  ... (14 changed ops total, truncated)
```
##### `0xfffffe000975b248` → `0xfffffe000981a334` (230 → 230 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed', '/AppleT8110DART.cpp')
```diff
  0xfffffe000975b258: add x29, sp, #0x20
- 0xfffffe000975b25c: mov w8, #0x1730
+ 0xfffffe000981a348: mov w8, #0x1740
  0xfffffe000975b304: mov w14, #0x70
- 0xfffffe000975b308: ldr w16, [x0, #0x1728]
+ 0xfffffe000981a3f4: ldr w16, [x0, #0x1738]
  0xfffffe000975b368: mov x3, x9
- 0xfffffe000975b36c: ldr w16, [x0, #0x1728]
+ 0xfffffe000981a458: ldr w16, [x0, #0x1738]
  0xfffffe000975b3c8: mov x3, x9
- 0xfffffe000975b3cc: ldr w16, [x0, #0x1728]
+ 0xfffffe000981a4b8: ldr w16, [x0, #0x1738]
  0xfffffe000975b428: mov x3, x9
- 0xfffffe000975b42c: ldr w16, [x0, #0x1728]
+ 0xfffffe000981a518: ldr w16, [x0, #0x1738]
  0xfffffe000975b488: mov x3, x9
- 0xfffffe000975b48c: ldr w16, [x0, #0x1728]
+ 0xfffffe000981a578: ldr w16, [x0, #0x1738]
  0xfffffe000975b4f4: orr x4, x15, x14, lsl #4
- 0xfffffe000975b4f8: ldr w16, [x0, #0x1728]
+ 0xfffffe000981a5e4: ldr w16, [x0, #0x1738]
  0xfffffe000975b558: add sp, sp, #0x30
- 0xfffffe000975b55c: retabsppc 0xfffffe000975b24c
+ 0xfffffe000981a648: retabsppc 0xfffffe000981a338
  0xfffffe000975b560: ldr x8, [x0, #0xc30]
- 0xfffffe000975b564: mov w9, #0x4f0
+ 0xfffffe000981a650: mov w9, #0x4f3
  0xfffffe000975b584: ldr x8, [x0, #0xc30]
- 0xfffffe000975b588: mov w9, #0x4e9
+ 0xfffffe000981a674: mov w9, #0x4ec
  0xfffffe000975b590: ldr x8, [x0, #0xc30]
- 0xfffffe000975b594: mov w9, #0x4ea
+ 0xfffffe000981a680: mov w9, #0x4ed
  0xfffffe000975b59c: ldr x8, [x0, #0xc30]
- 0xfffffe000975b5a0: mov w9, #0x4eb
+ 0xfffffe000981a68c: mov w9, #0x4ee
  0xfffffe000975b5a8: ldr x8, [x0, #0xc30]
- 0xfffffe000975b5ac: mov w9, #0x4ec
+ 0xfffffe000981a698: mov w9, #0x4ef
  0xfffffe000975b5b4: ldr x8, [x0, #0xc30]
- 0xfffffe000975b5b8: mov w9, #0x4ed
+ 0xfffffe000981a6a4: mov w9, #0x4f0
  ... (14 changed ops total, truncated)
```
##### `0xfffffe00097519e0` → `0xfffffe0009810878` (128 → 128 instrs — refs: 'clock-protection-slice-index', 'dart-ungang-shared-ps', '/AppleT8110DART.cpp')
```diff
  0xfffffe00097519fc: movi.2d v0, #0000000000000000
+ 0xfffffe0009810898: str q0, [x0, #0x17f0]
  0xfffffe0009751a04: str q0, [x0, #0x17d0]
- 0xfffffe0009751a08: str q0, [x0, #0x17c0]
  0xfffffe0009751a18: mov x19, x0
- 0xfffffe0009751a1c: ldr w8, [x0, #0x17b0]
+ 0xfffffe00098108b4: ldr w8, [x0, #0x17c0]
  0xfffffe0009751a90: ldr w9, [x19, #0x14d8]
- 0xfffffe0009751a94: ldr w10, [x19, #0x17b0]
+ 0xfffffe000981092c: ldr w10, [x19, #0x17c0]
  0xfffffe0009751ac0: blraa x8, x16
- 0xfffffe0009751ac4: ldr w14, [x19, #0x17b0]
+ 0xfffffe000981095c: ldr w14, [x19, #0x17c0]
  0xfffffe0009751b30: b.ne 0xfffffe0009751afc
- 0xfffffe0009751b34: ldr w14, [x19, #0x17b0]
+ 0xfffffe00098109cc: ldr w14, [x19, #0x17c0]
  0xfffffe0009751ba0: add sp, sp, #0x50
- 0xfffffe0009751ba4: retabsppc 0xfffffe00097519e4
+ 0xfffffe0009810a3c: retabsppc 0xfffffe000981087c
  0xfffffe0009751ba8: ldr x8, [x19, #0xc30]
- 0xfffffe0009751bac: mov w9, #0x14e7
+ 0xfffffe0009810a44: mov w9, #0x14f4
  0xfffffe0009751bd4: ldr x8, [x19, #0xc30]
- 0xfffffe0009751bd8: mov w9, #0x14dd
+ 0xfffffe0009810a70: mov w9, #0x14ea
```
##### `0xfffffe0009753908` → `0xfffffe00098129b4` (177 → 177 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0009753b24: add sp, sp, #0xa0
- 0xfffffe0009753b28: retabsppc 0xfffffe000975390c
+ 0xfffffe0009812bd4: retabsppc 0xfffffe00098129b8
  0xfffffe0009753b2c: ldr x8, [x19, #0xc30]
- 0xfffffe0009753b30: mov w9, #0x3d1
+ 0xfffffe0009812bdc: mov w9, #0x3e6
  0xfffffe0009753b38: ldr x8, [x19, #0xc30]
- 0xfffffe0009753b3c: mov w9, #0x3cc
+ 0xfffffe0009812be8: mov w9, #0x3e1
  0xfffffe0009753b44: ldr x8, [x19, #0xc30]
- 0xfffffe0009753b48: mov w9, #0x3d0
+ 0xfffffe0009812bf4: mov w9, #0x3e5
  0xfffffe0009753b50: ldr x8, [x19, #0xc30]
- 0xfffffe0009753b54: mov w9, #0x3d5
+ 0xfffffe0009812c00: mov w9, #0x3ea
  0xfffffe0009753b6c: ldr x8, [x19, #0xc30]
- 0xfffffe0009753b70: mov w9, #0x3fa
+ 0xfffffe0009812c1c: mov w9, #0x40f
  0xfffffe0009753b90: ldr x8, [x19, #0xc30]
- 0xfffffe0009753b94: mov w9, #0x3ff
+ 0xfffffe0009812c40: mov w9, #0x414
  0xfffffe0009753bb4: ldr x8, [x19, #0xc30]
- 0xfffffe0009753bb8: mov w9, #0x3ef
+ 0xfffffe0009812c64: mov w9, #0x404
  0xfffffe0009753bc0: ldr x8, [x19, #0xc30]
- 0xfffffe0009753bc4: mov w9, #0x3f3
+ 0xfffffe0009812c70: mov w9, #0x408
```
##### `0xfffffe000975733c` → `0xfffffe0009816428` (339 → 339 instrs — refs: 'AppleT8110DART.cpp', 'no ', '"%s (%p): Secondary exception DART instance %u %sSID %d" @%s')
```diff
  0xfffffe0009757498: ldr x8, [x19, #0xc30]
- 0xfffffe000975749c: mov w9, #0xade
+ 0xfffffe0009816588: mov w9, #0xaf3
  0xfffffe0009757778: add sp, sp, #0x150
- 0xfffffe000975777c: retabsppc 0xfffffe0009757340
+ 0xfffffe0009816868: retabsppc 0xfffffe000981642c
  0xfffffe0009757780: ldr x8, [x19, #0xc30]
- 0xfffffe0009757784: mov w9, #0xabc
+ 0xfffffe0009816870: mov w9, #0xad1
  0xfffffe000975778c: ldr x8, [x19, #0xc30]
- 0xfffffe0009757790: mov w9, #0xabd
+ 0xfffffe000981687c: mov w9, #0xad2
  0xfffffe0009757798: ldr x8, [x19, #0xc30]
- 0xfffffe000975779c: mov w9, #0xabe
+ 0xfffffe0009816888: mov w9, #0xad3
  0xfffffe00097577a4: ldr x8, [x19, #0xc30]
- 0xfffffe00097577a8: mov w9, #0xabf
+ 0xfffffe0009816894: mov w9, #0xad4
  0xfffffe00097577cc: ldr x8, [x19, #0xc30]
- 0xfffffe00097577d0: mov w9, #0xae1
+ 0xfffffe00098168bc: mov w9, #0xaf6
  0xfffffe00097577f0: ldr x8, [x19, #0xc30]
- 0xfffffe00097577f4: mov w9, #0xb02
+ 0xfffffe00098168e0: mov w9, #0xb17
  0xfffffe0009757848: ldr x8, [x28]
- 0xfffffe000975784c: mov w9, #0xb2c
+ 0xfffffe0009816938: mov w9, #0xb41
```
##### `0xfffffe0009753248` → `0xfffffe00098122f4` (154 → 154 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000975334c: b.lo 0xfffffe0009753334
- 0xfffffe0009753350: ldr w8, [x19, #0x16a4]
+ 0xfffffe00098123fc: ldr w8, [x19, #0x16b0]
  0xfffffe0009753368: add w20, w20, #0x1
- 0xfffffe000975336c: ldr w8, [x19, #0x16a4]
+ 0xfffffe0009812418: ldr w8, [x19, #0x16b0]
  0xfffffe0009753374: b.lo 0xfffffe000975335c
- 0xfffffe0009753378: ldr w8, [x19, #0x1728]
+ 0xfffffe0009812424: ldr w8, [x19, #0x1738]
  0xfffffe0009753390: add w20, w20, #0x1
- 0xfffffe0009753394: ldr w8, [x19, #0x1728]
+ 0xfffffe0009812440: ldr w8, [x19, #0x1738]
  0xfffffe0009753478: add sp, sp, #0x50
- 0xfffffe000975347c: retabsppc 0xfffffe000975324c
+ 0xfffffe0009812528: retabsppc 0xfffffe00098122f8
  0xfffffe0009753480: ldr x8, [x19, #0xc30]
- 0xfffffe0009753484: mov w9, #0xcaf
+ 0xfffffe0009812530: mov w9, #0xcc4
  0xfffffe00097534a4: ldr x8, [x19, #0xc30]
- 0xfffffe00097534a8: mov w9, #0xc98
+ 0xfffffe0009812554: mov w9, #0xcad
```
##### `0xfffffe0009753bcc` → `0xfffffe0009812c78` (189 → 189 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffe0009753dc0: add sp, sp, #0xd0
- 0xfffffe0009753dc4: retabsppc 0xfffffe0009753bd0
+ 0xfffffe0009812e70: retabsppc 0xfffffe0009812c7c
  0xfffffe0009753dc8: ldr x8, [x19, #0xc30]
- 0xfffffe0009753dcc: mov w9, #0x40e
+ 0xfffffe0009812e78: mov w9, #0x423
  0xfffffe0009753dfc: ldr x8, [x19, #0xc30]
- 0xfffffe0009753e00: mov w9, #0x439
+ 0xfffffe0009812eac: mov w9, #0x44e
  0xfffffe0009753e24: ldr x8, [x19, #0xc30]
- 0xfffffe0009753e28: mov w9, #0x45d
+ 0xfffffe0009812ed4: mov w9, #0x472
  0xfffffe0009753e48: ldr x8, [x19, #0xc30]
- 0xfffffe0009753e4c: mov w9, #0x424
+ 0xfffffe0009812ef8: mov w9, #0x439
  0xfffffe0009753e7c: ldr x8, [x19, #0xc30]
- 0xfffffe0009753e80: mov w9, #0x434
+ 0xfffffe0009812f2c: mov w9, #0x449
  0xfffffe0009753e90: add x9, x9, #0x9b1
- 0xfffffe0009753e94: mov w10, #0x445
+ 0xfffffe0009812f40: mov w10, #0x45a
```
##### `0xfffffe0009754a18` → `0xfffffe0009813b04` (216 → 216 instrs — refs: 'AppleT8110DART.cpp', '"%s (%p): Segment table changed: md %p page %#x segmentRefs[', '/AppleT8110DART.cpp')
```diff
  0xfffffe0009754b58: add sp, sp, #0xc0
- 0xfffffe0009754b5c: retabsppc 0xfffffe0009754a1c
+ 0xfffffe0009813c48: retabsppc 0xfffffe0009813b08
  0xfffffe0009754ca4: ldr x8, [x19, #0xc30]
- 0xfffffe0009754ca8: mov w9, #0x62d
+ 0xfffffe0009813d94: mov w9, #0x642
  0xfffffe0009754cb0: ldr x8, [x19, #0xc30]
- 0xfffffe0009754cb4: mov w9, #0x667
+ 0xfffffe0009813da0: mov w9, #0x67c
  0xfffffe0009754cbc: ldr x8, [x19, #0xc30]
- 0xfffffe0009754cc0: mov w9, #0x62f
+ 0xfffffe0009813dac: mov w9, #0x644
  0xfffffe0009754ce4: ldr x9, [x12]
- 0xfffffe0009754ce8: mov w11, #0x673
+ 0xfffffe0009813dd4: mov w11, #0x688
  0xfffffe0009754d18: ldr x8, [x19, #0xc30]
- 0xfffffe0009754d1c: mov w9, #0x655
+ 0xfffffe0009813e08: mov w9, #0x66a
  0xfffffe0009754d48: ldr x10, [x11]
- 0xfffffe0009754d4c: mov w12, #0x65b
+ 0xfffffe0009813e38: mov w12, #0x670
```
##### `0xfffffe0009750f08` → `0xfffffe000980fda0` (95 → 95 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009750f48: mov x8, #0x0
- 0xfffffe0009750f4c: mov w9, #0x16a8
+ 0xfffffe000980fde4: mov w9, #0x16b8
  0xfffffe0009750f88: bl 0xfffffe000975d678
- 0xfffffe0009750f8c: mov w8, #0x16a8
+ 0xfffffe000980fe24: mov w8, #0x16b8
  0xfffffe0009751040: add sp, sp, #0x60
- 0xfffffe0009751044: retabsppc 0xfffffe0009750f0c
+ 0xfffffe000980fedc: retabsppc 0xfffffe000980fda4
  0xfffffe0009751048: ldr x8, [x20, #0xc30]
- 0xfffffe000975104c: mov w9, #0x142e
+ 0xfffffe000980fee4: mov w9, #0x143b
  0xfffffe000975106c: ldr x8, [x20, #0xc30]
- 0xfffffe0009751070: mov w9, #0x142a
+ 0xfffffe000980ff08: mov w9, #0x1437
  0xfffffe0009751078: ldr x8, [x20, #0xc30]
- 0xfffffe000975107c: mov w9, #0x1435
+ 0xfffffe000980ff14: mov w9, #0x1442
```
##### `0xfffffe0009752c9c` → `0xfffffe0009811d48` (109 → 109 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffe0009752dd8: add sp, sp, #0x60
- 0xfffffe0009752ddc: retabsppc 0xfffffe0009752ca0
+ 0xfffffe0009811e88: retabsppc 0xfffffe0009811d4c
  0xfffffe0009752de0: ldr x8, [x19, #0xc30]
- 0xfffffe0009752de4: mov w9, #0x270
+ 0xfffffe0009811e90: mov w9, #0x285
  0xfffffe0009752dec: ldr x8, [x19, #0xc30]
- 0xfffffe0009752df0: mov w9, #0x279
+ 0xfffffe0009811e9c: mov w9, #0x28e
  0xfffffe0009752df8: ldr x8, [x19, #0xc30]
- 0xfffffe0009752dfc: mov w9, #0x27a
+ 0xfffffe0009811ea8: mov w9, #0x28f
  0xfffffe0009752e04: ldr x8, [x19, #0xc30]
- 0xfffffe0009752e08: mov w9, #0x27b
+ 0xfffffe0009811eb4: mov w9, #0x290
  0xfffffe0009752e28: ldr x8, [x19, #0xc30]
- 0xfffffe0009752e2c: mov w9, #0x26c
+ 0xfffffe0009811ed8: mov w9, #0x281
```
##### `0xfffffe0009753664` → `0xfffffe0009812710` (144 → 144 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0009753820: add sp, sp, #0x90
- 0xfffffe0009753824: retabsppc 0xfffffe0009753668
+ 0xfffffe00098128d0: retabsppc 0xfffffe0009812714
  0xfffffe0009753828: ldr x8, [x19, #0xc30]
- 0xfffffe000975382c: mov w9, #0x391
+ 0xfffffe00098128d8: mov w9, #0x3a6
  0xfffffe0009753844: ldr x8, [x19, #0xc30]
- 0xfffffe0009753848: mov w9, #0x3b6
+ 0xfffffe00098128f4: mov w9, #0x3cb
  0xfffffe0009753868: ldr x8, [x19, #0xc30]
- 0xfffffe000975386c: mov w9, #0x3bb
+ 0xfffffe0009812918: mov w9, #0x3d0
  0xfffffe000975388c: ldr x8, [x19, #0xc30]
- 0xfffffe0009753890: mov w9, #0x3ab
+ 0xfffffe000981293c: mov w9, #0x3c0
  0xfffffe0009753898: ldr x8, [x19, #0xc30]
- 0xfffffe000975389c: mov w9, #0x3af
+ 0xfffffe0009812948: mov w9, #0x3c4
```
##### `0xfffffe0009757d28` → `0xfffffe0009816e14` (47 → 47 instrs)
```diff
  0xfffffe0009757d64: b.lo 0xfffffe0009757d4c
- 0xfffffe0009757d68: ldr w8, [x19, #0x16a4]
+ 0xfffffe0009816e54: ldr w8, [x19, #0x16b0]
  0xfffffe0009757d70: mov x20, #0x0
- 0xfffffe0009757d74: mov w9, #0x16a8
+ 0xfffffe0009816e60: mov w9, #0x16b8
  0xfffffe0009757d94: str w0, [x22]
- 0xfffffe0009757d98: ldr w8, [x19, #0x16a4]
+ 0xfffffe0009816e84: ldr w8, [x19, #0x16b0]
  0xfffffe0009757da4: b.lo 0xfffffe0009757d7c
- 0xfffffe0009757da8: ldr w8, [x19, #0x1728]
+ 0xfffffe0009816e94: ldr w8, [x19, #0x1738]
  0xfffffe0009757dc0: add w20, w20, #0x1
- 0xfffffe0009757dc4: ldr w8, [x19, #0x1728]
+ 0xfffffe0009816eb0: ldr w8, [x19, #0x1738]
  0xfffffe0009757dd8: ldp x22, x21, [sp], #0x30
- 0xfffffe0009757ddc: autibsppc 0xfffffe0009757d28
+ 0xfffffe0009816ec8: autibsppc 0xfffffe0009816e14
```
##### `0xfffffe00097587a0` → `0xfffffe000981788c` (2709 → 2709 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe00097587f8: ldr x23, [x10]
- 0xfffffe00097587fc: ldr w10, [x0, #0x16a4]
+ 0xfffffe00098178e8: ldr w10, [x0, #0x16b0]
  0xfffffe0009758804: mov x8, #0x0
- 0xfffffe0009758808: mov w9, #0x16a8
+ 0xfffffe00098178f4: mov w9, #0x16b8
  0xfffffe000975a2d4: add sp, sp, #0x90
- 0xfffffe000975a2d8: retabsppc 0xfffffe00097587a4
+ 0xfffffe00098193c4: retabsppc 0xfffffe0009817890
  0xfffffe000975b1b8: ldr x8, [x19, #0xc30]
- 0xfffffe000975b1bc: mov w9, #0x390
+ 0xfffffe000981a2a8: mov w9, #0x393
  0xfffffe000975b1c4: ldr x8, [x19, #0xc30]
- 0xfffffe000975b1c8: mov w9, #0x3a2
+ 0xfffffe000981a2b4: mov w9, #0x3a5
  0xfffffe000975b1d0: ldr x8, [x19, #0xc30]
- 0xfffffe000975b1d4: mov w9, #0x39c
+ 0xfffffe000981a2c0: mov w9, #0x39f
```
##### `0xfffffe000975bbec` → `0xfffffe000981ad50` (140 → 140 instrs — refs: 'still', 'not', '_gapfAssertState')
```diff
  0xfffffe000975bc20: mov x19, x0
- 0xfffffe000975bc24: ldr w8, [x0, #0x17b0]
+ 0xfffffe000981ad88: ldr w8, [x0, #0x17c0]
  0xfffffe000975bc44: add x25, x19, x9
- 0xfffffe000975bc48: mov w9, #0x17c0
+ 0xfffffe000981adac: mov w9, #0x17d0
  0xfffffe000975bd74: b.lo 0xfffffe000975bc94
- 0xfffffe000975bd78: ldr w8, [x19, #0x17b0]
+ 0xfffffe000981aedc: ldr w8, [x19, #0x17c0]
  0xfffffe000975bda0: add sp, sp, #0xc0
- 0xfffffe000975bda4: retabsppc 0xfffffe000975bbf0
+ 0xfffffe000981af08: retabsppc 0xfffffe000981ad54
  0xfffffe000975bda8: ldr x8, [x19, #0xc30]
- 0xfffffe000975bdac: mov w9, #0x50d
+ 0xfffffe000981af10: mov w9, #0x514
  0xfffffe000975bdec: blraa x8, x16
- 0xfffffe000975bdf0: mov w8, #0x153c
+ 0xfffffe000981af54: mov w8, #0x1584
```
##### `0xfffffe000975c31c` → `0xfffffe000981b480` (110 → 110 instrs — refs: 'AppleT8110DART.cpp', '"%s (%p): Instance %d SID %d TTBR (0x%08x) is not valid" @%s', '"%s (%p): Instance %d SID %d TTBR (0x%08x) PA 0x%016llx != e')
```diff
  0xfffffe000975c410: add sp, sp, #0x90
- 0xfffffe000975c414: retabsppc 0xfffffe000975c320
+ 0xfffffe000981b578: retabsppc 0xfffffe000981b484
  0xfffffe000975c418: ldr x8, [x19, #0xc30]
- 0xfffffe000975c41c: mov w9, #0xdbe
+ 0xfffffe000981b580: mov w9, #0xdcb
  0xfffffe000975c44c: ldr x10, [x10, #0x18]
- 0xfffffe000975c450: mov w11, #0xdc5
+ 0xfffffe000981b5b4: mov w11, #0xdd2
  0xfffffe000975c47c: ldr x8, [x19, #0xc30]
- 0xfffffe000975c480: mov w9, #0xdb5
+ 0xfffffe000981b5e4: mov w9, #0xdc2
  0xfffffe000975c4a4: ldr x8, [x19, #0xc30]
- 0xfffffe000975c4a8: mov w9, #0xda3
+ 0xfffffe000981b60c: mov w9, #0xdb0
  0xfffffe000975c4b0: ldr x8, [x19, #0xc30]
- 0xfffffe000975c4b4: mov w9, #0xda4
+ 0xfffffe000981b618: mov w9, #0xdb1
```
##### `0xfffffe0009751be0` → `0xfffffe0009810a78` (72 → 72 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009751c2c: bl 0xfffffe000975d678
- 0xfffffe0009751c30: mov w8, #0x17c0
+ 0xfffffe0009810ac8: mov w8, #0x17d0
  0xfffffe0009751cbc: add sp, sp, #0x50
- 0xfffffe0009751cc0: retabsppc 0xfffffe0009751be4
+ 0xfffffe0009810b58: retabsppc 0xfffffe0009810a7c
  0xfffffe0009751cc4: ldr x8, [x19, #0xc30]
- 0xfffffe0009751cc8: mov w9, #0x1501
+ 0xfffffe0009810b60: mov w9, #0x1549
  0xfffffe0009751cd0: ldr x8, [x19, #0xc30]
- 0xfffffe0009751cd4: mov w9, #0x1506
+ 0xfffffe0009810b6c: mov w9, #0x154e
  0xfffffe0009751cdc: ldr x8, [x19, #0xc30]
- 0xfffffe0009751ce0: mov w9, #0x150c
+ 0xfffffe0009810b78: mov w9, #0x1554
```
##### `0xfffffe000975276c` → `0xfffffe0009811818` (74 → 74 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009752844: add sp, sp, #0x60
- 0xfffffe0009752848: retabsppc 0xfffffe0009752770
+ 0xfffffe00098118f4: retabsppc 0xfffffe000981181c
  0xfffffe000975284c: ldr x8, [x19, #0xc30]
- 0xfffffe0009752850: mov w9, #0x23f
+ 0xfffffe00098118fc: mov w9, #0x254
  0xfffffe0009752858: ldr x8, [x19, #0xc30]
- 0xfffffe000975285c: mov w9, #0x241
+ 0xfffffe0009811908: mov w9, #0x256
  0xfffffe0009752864: ldr x8, [x19, #0xc30]
- 0xfffffe0009752868: mov w9, #0x240
+ 0xfffffe0009811914: mov w9, #0x255
  0xfffffe0009752870: ldr x8, [x19, #0xc30]
- 0xfffffe0009752874: mov w9, #0x242
+ 0xfffffe0009811920: mov w9, #0x257
```
##### `0xfffffe0009752e50` → `0xfffffe0009811efc` (140 → 140 instrs — refs: 'AppleT8110DART.cpp', '"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d', '/AppleT8110DART.cpp')
```diff
  0xfffffe0009752f18: ldr x8, [x19, #0xc30]
- 0xfffffe0009752f1c: mov w9, #0x29b
+ 0xfffffe0009811fc8: mov w9, #0x2b0
  0xfffffe0009753020: add sp, sp, #0x60
- 0xfffffe0009753024: retabsppc 0xfffffe0009752e54
+ 0xfffffe00098120d0: retabsppc 0xfffffe0009811f00
  0xfffffe0009753028: ldr x8, [x19, #0xc30]
- 0xfffffe000975302c: mov w9, #0x289
+ 0xfffffe00098120d8: mov w9, #0x29e
  0xfffffe000975304c: ldr x8, [x19, #0xc30]
- 0xfffffe0009753050: mov w9, #0x28f
+ 0xfffffe00098120fc: mov w9, #0x2a4
  0xfffffe0009753074: ldr x8, [x19, #0xc30]
- 0xfffffe0009753078: mov w9, #0x2a8
+ 0xfffffe0009812124: mov w9, #0x2bd
```
##### `0xfffffe0009753ec0` → `0xfffffe0009812f6c` (110 → 110 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe0009754000: add sp, sp, #0x60
- 0xfffffe0009754004: retabsppc 0xfffffe0009753ec4
+ 0xfffffe00098130b0: retabsppc 0xfffffe0009812f70
  0xfffffe0009754008: ldr x8, [x19, #0xc30]
- 0xfffffe000975400c: mov w9, #0x469
+ 0xfffffe00098130b8: mov w9, #0x47e
  0xfffffe000975403c: ldr x8, [x19, #0xc30]
- 0xfffffe0009754040: mov w9, #0x489
+ 0xfffffe00098130ec: mov w9, #0x49e
  0xfffffe0009754060: ldr x8, [x19, #0xc30]
- 0xfffffe0009754064: mov w9, #0x47b
+ 0xfffffe0009813110: mov w9, #0x490
  0xfffffe000975406c: ldr x8, [x19, #0xc30]
- 0xfffffe0009754070: mov w9, #0x47f
+ 0xfffffe000981311c: mov w9, #0x494
```
##### `0xfffffe000975534c` → `0xfffffe0009814438` (336 → 336 instrs — refs: 'write', 'read', ' after shutdown')
```diff
  0xfffffe00097556e4: ldp x28, x27, [sp], #0x60
- 0xfffffe00097556e8: retabsppc 0xfffffe0009755350
+ 0xfffffe00098147d4: retabsppc 0xfffffe000981443c
  0xfffffe00097557e4: ldr x8, [x19, #0xc30]
- 0xfffffe00097557e8: mov w9, #0x860
+ 0xfffffe00098148d4: mov w9, #0x875
  0xfffffe00097557f4: ldr x8, [x19, #0xc30]
- 0xfffffe00097557f8: mov w9, #0x8df
+ 0xfffffe00098148e4: mov w9, #0x8f4
  0xfffffe0009755814: bl 0xfffffe000975d6f8
- 0xfffffe0009755818: mov w8, #0x8d9
+ 0xfffffe0009814904: mov w8, #0x8ee
  0xfffffe000975584c: ldp w15, w16, [sp, #0xb8]
- 0xfffffe0009755850: mov w17, #0x8d4
+ 0xfffffe000981493c: mov w17, #0x8e9
```
##### `0xfffffe0009750c34` → `0xfffffe000980facc` (152 → 152 instrs — refs: 'dart-tunables-instance-%d', '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009750e4c: add sp, sp, #0x90
- 0xfffffe0009750e50: retabsppc 0xfffffe0009750c38
+ 0xfffffe000980fce8: retabsppc 0xfffffe000980fad0
  0xfffffe0009750e54: ldr x8, [x19, #0xc30]
- 0xfffffe0009750e58: mov w9, #0x1055
+ 0xfffffe000980fcf0: mov w9, #0x1062
  0xfffffe0009750e60: ldr x8, [x19, #0xc30]
- 0xfffffe0009750e64: mov w9, #0x105b
+ 0xfffffe000980fcfc: mov w9, #0x1068
  0xfffffe0009750e70: ldr x8, [x19, #0xc30]
- 0xfffffe0009750e74: mov w9, #0x1069
+ 0xfffffe000980fd0c: mov w9, #0x1076
```
##### `0xfffffe0009752894` → `0xfffffe0009811940` (168 → 168 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009752af0: add sp, sp, #0x60
- 0xfffffe0009752af4: retabsppc 0xfffffe0009752898
+ 0xfffffe0009811ba0: retabsppc 0xfffffe0009811944
  0xfffffe0009752af8: ldr x8, [x20, #0xc30]
- 0xfffffe0009752afc: mov w9, #0x2d0
+ 0xfffffe0009811ba8: mov w9, #0x2e5
  0xfffffe0009752b04: ldr x8, [x20, #0xc30]
- 0xfffffe0009752b08: mov w9, #0x2e6
+ 0xfffffe0009811bb4: mov w9, #0x2fb
  0xfffffe0009752b10: ldr x8, [x20, #0xc30]
- 0xfffffe0009752b14: mov w9, #0x2d7
+ 0xfffffe0009811bc0: mov w9, #0x2ec
```
##### `0xfffffe0009754ec4` → `0xfffffe0009813fb0` (290 → 290 instrs — refs: 'SMMU', 'DART', ' after shutdown')
```diff
  0xfffffe00097550ac: add sp, sp, #0xd0
- 0xfffffe00097550b0: retabsppc 0xfffffe0009754ec8
+ 0xfffffe000981419c: retabsppc 0xfffffe0009813fb4
  0xfffffe0009755288: ldr w9, [x22, #0x10]
- 0xfffffe000975528c: mov w10, #0x6f6
+ 0xfffffe0009814378: mov w10, #0x70b
  0xfffffe00097552c4: ldr x8, [x19, #0xc30]
- 0xfffffe00097552c8: mov w9, #0x71e
+ 0xfffffe00098143b4: mov w9, #0x733
  0xfffffe0009755310: ldr w9, [x22, #0x10]
- 0xfffffe0009755314: mov w10, #0x750
+ 0xfffffe0009814400: mov w10, #0x765
```
##### `0xfffffe0009757ea0` → `0xfffffe0009816f8c` (44 → 44 instrs)
```diff
  0xfffffe0009757f04: b.ne 0xfffffe0009757f3c
- 0xfffffe0009757f08: ldr w8, [x19, #0x16a4]
+ 0xfffffe0009816ff4: ldr w8, [x19, #0x16b0]
  0xfffffe0009757f20: add w20, w20, #0x1
- 0xfffffe0009757f24: ldr w8, [x19, #0x16a4]
+ 0xfffffe0009817010: ldr w8, [x19, #0x16b0]
  0xfffffe0009757f34: ldp x20, x19, [sp], #0x20
- 0xfffffe0009757f38: retabsppc 0xfffffe0009757ea4
+ 0xfffffe0009817024: retabsppc 0xfffffe0009816f90
  0xfffffe0009757f44: ldp x20, x19, [sp], #0x20
- 0xfffffe0009757f48: autibsppc 0xfffffe0009757ea4
+ 0xfffffe0009817034: autibsppc 0xfffffe0009816f90
```
##### `0xfffffe0009758364` → `0xfffffe0009817450` (105 → 105 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed', '/AppleT8110DART.cpp')
```diff
  0xfffffe0009758388: add x29, sp, #0x70
- 0xfffffe000975838c: mov w8, #0x16a8
+ 0xfffffe0009817478: mov w8, #0x16b8
  0xfffffe00097584c8: add sp, sp, #0x80
- 0xfffffe00097584cc: retabsppc 0xfffffe0009758368
+ 0xfffffe00098175b8: retabsppc 0xfffffe0009817454
  0xfffffe00097584d0: ldr x8, [x19, #0xc30]
- 0xfffffe00097584d4: mov w9, #0x4c8
+ 0xfffffe00098175c0: mov w9, #0x4cb
  0xfffffe00097584f4: ldr x8, [x19, #0xc30]
- 0xfffffe00097584f8: mov w9, #0x148c
+ 0xfffffe00098175e4: mov w9, #0x1499
```
##### `0xfffffe000975b5e0` → `0xfffffe000981a6cc` (101 → 101 instrs — refs: 'AppleT8110DART.cpp', '"%s[%d]: full bypass mode not supported and bypass-%d proper', '"%s[%d]: page size is incorrectly configured: config %#x act')
```diff
  0xfffffe000975b6e4: add sp, sp, #0x60
- 0xfffffe000975b6e8: retabsppc 0xfffffe000975b5e4
+ 0xfffffe000981a7d4: retabsppc 0xfffffe000981a6d0
  0xfffffe000975b6ec: ldr x8, [x20, #0xc30]
- 0xfffffe000975b6f0: mov w9, #0x1091
+ 0xfffffe000981a7dc: mov w9, #0x109e
  0xfffffe000975b720: ldr w10, [x20, #0x9a4]
- 0xfffffe000975b724: mov w11, #0x107e
+ 0xfffffe000981a810: mov w11, #0x108b
  0xfffffe000975b750: add x9, x9, #0x9b1
- 0xfffffe000975b754: mov w10, #0x1086
+ 0xfffffe000981a840: mov w10, #0x1093
```
##### `0xfffffe000975b774` → `0xfffffe000981a860` (112 → 112 instrs — refs: '_dartInitializeStateCapture', 'AppleT8110DART', '(%s) %s::%s: DART state capture %p\n')
```diff
  0xfffffe000975b8f0: add sp, sp, #0x50
- 0xfffffe000975b8f4: retabsppc 0xfffffe000975b778
+ 0xfffffe000981a9e0: retabsppc 0xfffffe000981a864
  0xfffffe000975b8f8: ldr x8, [x19, #0xc30]
- 0xfffffe000975b8fc: mov w9, #0x119e
+ 0xfffffe000981a9e8: mov w9, #0x11ab
  0xfffffe000975b904: ldr x8, [x19, #0xc30]
- 0xfffffe000975b908: mov w9, #0x11a6
+ 0xfffffe000981a9f4: mov w9, #0x11b3
  0xfffffe000975b910: ldr x8, [x19, #0xc30]
- 0xfffffe000975b914: mov w9, #0x11ab
+ 0xfffffe000981aa00: mov w9, #0x11b8
```
##### `0xfffffe000975b934` → `0xfffffe000981aa20` (124 → 124 instrs — refs: '_smmuInitializeStateCapture', 'AppleT8110DART', '(%s) %s::%s: SMMU state capture %p\n')
```diff
  0xfffffe000975b958: mov x19, x0
- 0xfffffe000975b95c: mov w8, #0x16a8
+ 0xfffffe000981aa48: mov w8, #0x16b8
  0xfffffe000975bad8: add sp, sp, #0x50
- 0xfffffe000975badc: retabsppc 0xfffffe000975b938
+ 0xfffffe000981abc8: retabsppc 0xfffffe000981aa24
  0xfffffe000975baf4: ldr x8, [x19, #0xc30]
- 0xfffffe000975baf8: mov w9, #0x1443
+ 0xfffffe000981abe4: mov w9, #0x1450
  0xfffffe000975bb00: ldr x8, [x19, #0xc30]
- 0xfffffe000975bb04: mov w9, #0x1463
+ 0xfffffe000981abf0: mov w9, #0x1470
```
##### `0xfffffe00097523d4` → `0xfffffe0009811480` (85 → 85 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe00097524f0: add sp, sp, #0x50
- 0xfffffe00097524f4: retabsppc 0xfffffe00097523d8
+ 0xfffffe00098115a0: retabsppc 0xfffffe0009811484
  0xfffffe00097524f8: ldr x8, [x21, #0xc30]
- 0xfffffe00097524fc: mov w9, #0x1d1
+ 0xfffffe00098115a8: mov w9, #0x1e6
  0xfffffe000975251c: ldr x8, [x21, #0xc30]
- 0xfffffe0009752520: mov w9, #0x1e4
+ 0xfffffe00098115cc: mov w9, #0x1f9
```
##### `0xfffffe0009752b34` → `0xfffffe0009811be0` (90 → 90 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe0009752c64: add sp, sp, #0x50
- 0xfffffe0009752c68: retabsppc 0xfffffe0009752b38
+ 0xfffffe0009811d14: retabsppc 0xfffffe0009811be4
  0xfffffe0009752c6c: ldr x8, [x19, #0xc30]
- 0xfffffe0009752c70: mov w9, #0x325
+ 0xfffffe0009811d1c: mov w9, #0x33a
  0xfffffe0009752c78: ldr x8, [x19, #0xc30]
- 0xfffffe0009752c7c: mov w9, #0x359
+ 0xfffffe0009811d28: mov w9, #0x36e
```
##### `0xfffffe0009753080` → `0xfffffe000981212c` (43 → 43 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffe00097530dc: add sp, sp, #0x30
- 0xfffffe00097530e0: retabsppc 0xfffffe0009753084
+ 0xfffffe000981218c: retabsppc 0xfffffe0009812130
  0xfffffe00097530e4: ldr x8, [x0, #0xc30]
- 0xfffffe00097530e8: mov w9, #0x10a8
+ 0xfffffe0009812194: mov w9, #0x10b5
  0xfffffe0009753108: ldr x9, [x0, #0xc30]
- 0xfffffe000975310c: mov w10, #0x10c9
+ 0xfffffe00098121b8: mov w10, #0x10d6
```
##### `0xfffffe00097542c4` → `0xfffffe0009813370` (261 → 261 instrs — refs: '_interruptAction', 'AppleT8110DART', '(%s) %s::%s: DART interrupt while dirty shutdown is in progr')
```diff
  0xfffffe0009754694: add sp, sp, #0xa0
- 0xfffffe0009754698: retabsppc 0xfffffe00097542c8
+ 0xfffffe0009813744: retabsppc 0xfffffe0009813374
  0xfffffe000975469c: ldr x8, [x19, #0xc30]
- 0xfffffe00097546a0: mov w9, #0xc00
+ 0xfffffe000981374c: mov w9, #0xc15
  0xfffffe00097546cc: ldr x8, [x19, #0xc30]
- 0xfffffe00097546d0: mov w9, #0xc29
+ 0xfffffe000981377c: mov w9, #0xc3e
```
</details>

#### Added Functions (3)

| New VA | Instrs | Referenced Strings |
| :--- | ---: | :--- |
| `0xfffffe0009810b98` | `117` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000981acd8` | `15` | — |
| `0xfffffe000981ad14` | `15` | — |

## `com.apple.driver.AudioSharedDARTMapperProxy` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe0007d99ea0` → `0xfffffe0007db2b10`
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
| `0xfffffe000a94f5f0` | `0xfffffe000aa125c0` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a94f644` | `0xfffffe000aa12614` | `15 → 15` | `1` | — |
| `0xfffffe000a94f680` | `0xfffffe000aa12650` | `15 → 15` | `1` | — |
| `0xfffffe000a94f6bc` | `0xfffffe000aa1268c` | `38 → 38` | `1` | — |
| `0xfffffe000a94f754` | `0xfffffe000aa12724` | `38 → 38` | `1` | — |
| `0xfffffe000a94f7ec` | `0xfffffe000aa127bc` | `15 → 15` | `1` | — |
| `0xfffffe000a94f850` | `0xfffffe000aa12820` | `19 → 19` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a94f89c` | `0xfffffe000aa1286c` | `28 → 28` | `1` | — |
| `0xfffffe000a94f920` | `0xfffffe000aa128f0` | `24 → 24` | `1` | — |
| `0xfffffe000a94f980` | `0xfffffe000aa12950` | `24 → 24` | `1` | — |
| `0xfffffe000a94f9e0` | `0xfffffe000aa129b0` | `156 → 156` | `1` | — |
| `0xfffffe000a94fc50` | `0xfffffe000aa12c20` | `56 → 56` | `1` | — |
| `0xfffffe000a94fd30` | `0xfffffe000aa12d00` | `106 → 106` | `1` | — |
| `0xfffffe000a94fed8` | `0xfffffe000aa12ea8` | `21 → 21` | `1` | — |
| `0xfffffe000a94ff50` | `0xfffffe000aa12f20` | `21 → 21` | `1` | — |
| `0xfffffe000a94ffa4` | `0xfffffe000aa12f74` | `18 → 18` | `1` | — |
| `0xfffffe000a94ffec` | `0xfffffe000aa12fbc` | `15 → 15` | `1` | — |
| `0xfffffe000a950030` | `0xfffffe000aa13000` | `21 → 21` | `1` | `SharedDARTMapperProxy` |
| `0xfffffe000a950094` | `0xfffffe000aa13064` | `7 → 7` | `1` | `/Library/Caches/com.apple.xbs/E09B40F7-0D75-4ECD-B640-2994ACE89F…`, `/Library/Caches/com.apple.xbs/9B12FB0C-081A-4BF2-90B3-B59FCF7E10…` |
| `0xfffffe000a9500e0` | `0xfffffe000aa130b0` | `51 → 51` | `1` | — |
| `0xfffffe000a9501ac` | `0xfffffe000aa1317c` | `65 → 65` | `1` | — |
| `0xfffffe000a95069c` | `0xfffffe000aa1366c` | `230 → 230` | `1` | — |
| `0xfffffe000a950da8` | `0xfffffe000aa13d78` | `210 → 210` | `1` | — |
| `0xfffffe000a9510f0` | `0xfffffe000aa140c0` | `210 → 210` | `1` | — |
| `0xfffffe000a951438` | `0xfffffe000aa14408` | `22 → 22` | `1` | — |
| `0xfffffe000a951490` | `0xfffffe000aa14460` | `29 → 29` | `1` | — |
| `0xfffffe000a951520` | `0xfffffe000aa144f0` | `11 → 11` | `1` | — |
| `0xfffffe000a95154c` | `0xfffffe000aa1451c` | `47 → 47` | `1` | — |
| `0xfffffe000a951608` | `0xfffffe000aa145d8` | `407 → 407` | `1` | — |
| `0xfffffe000a951c64` | `0xfffffe000aa14c34` | `174 → 174` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a951f1c` | `0xfffffe000aa14eec` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9521ac` | `0xfffffe000aa1517c` | `164 → 164` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a952448` | `0xfffffe000aa15418` | `139 → 139` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a952674` | `0xfffffe000aa15644` | `152 → 152` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a9529e0` | `0xfffffe000aa159b0` | `151 → 151` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a952c3c` | `0xfffffe000aa15c0c` | `170 → 170` | `1` | — |
| `0xfffffe000a952ef0` | `0xfffffe000aa15ec0` | `95 → 95` | `1` | — |
| `0xfffffe000a95306c` | `0xfffffe000aa1603c` | `115 → 115` | `1` | — |
| `0xfffffe000a953244` | `0xfffffe000aa16214` | `93 → 93` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a9533b8` | `0xfffffe000aa16388` | `102 → 102` | `1` | — |
| `0xfffffe000a953550` | `0xfffffe000aa16520` | `57 → 57` | `1` | — |
| `0xfffffe000a953634` | `0xfffffe000aa16604` | `285 → 285` | `1` | — |
| `0xfffffe000a953aa8` | `0xfffffe000aa16a78` | `145 → 145` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a953cec` | `0xfffffe000aa16cbc` | `90 → 90` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a953e60` | `0xfffffe000aa16e30` | `142 → 142` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a954098` | `0xfffffe000aa17068` | `89 → 89` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a954208` | `0xfffffe000aa171d8` | `64 → 64` | `1` | — |
| `0xfffffe000a954308` | `0xfffffe000aa172d8` | `89 → 89` | `1` | — |
| `0xfffffe000a95446c` | `0xfffffe000aa1743c` | `102 → 102` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d`, `"TB_FATAL: " "invalid value: unexpected case value, %llx" @%s:%d` |
| `0xfffffe000a954604` | `0xfffffe000aa175d4` | `101 → 101` | `1` | `SharedDARTMapperService_C.c`, `"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d` |
| `0xfffffe000a954798` | `0xfffffe000aa17768` | `81 → 81` | `1` | — |
| `0xfffffe000a9549c8` | `0xfffffe000aa17998` | `26 → 26` | `1` | `started` |
| `0xfffffe000a954a30` | `0xfffffe000aa17a00` | `24 → 24` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a954a90` | `0xfffffe000aa17a60` | `25 → 25` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a954af4` | `0xfffffe000aa17ac4` | `26 → 26` | `1` | `!((mExclaveCommsEndpoint) == nullptr)` |
| `0xfffffe000a954b5c` | `0xfffffe000aa17b2c` | `26 → 26` | `1` | `!((mWorkLoop) == nullptr)` |
| `0xfffffe000a954bc4` | `0xfffffe000aa17b94` | `26 → 26` | `1` | `!((provider) == nullptr)` |
| `0xfffffe000a954c2c` | `0xfffffe000aa17bfc` | `26 → 26` | `1` | `ret = ret == 0 ` |
| `0xfffffe000a954c94` | `0xfffffe000aa17c64` | `26 → 26` | `1` | `ret = ret == 0 ` |

<details>
<summary><i>View normalized instruction diffs (top 40 of 59)</i></summary>

##### `0xfffffe000a94f5f0` → `0xfffffe000aa125c0` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a94f634: ldp x29, x30, [sp], #0x10
- 0xfffffe000a94f638: retabsppc 0xfffffe000a94f5f4
+ 0xfffffe000aa12608: retabsppc 0xfffffe000aa125c4
```
##### `0xfffffe000a94f644` → `0xfffffe000aa12614` (15 → 15 instrs)
```diff
  0xfffffe000a94f678: ldp x29, x30, [sp], #0x10
- 0xfffffe000a94f67c: retabsppc 0xfffffe000a94f648
+ 0xfffffe000aa1264c: retabsppc 0xfffffe000aa12618
```
##### `0xfffffe000a94f680` → `0xfffffe000aa12650` (15 → 15 instrs)
```diff
  0xfffffe000a94f6b4: ldp x29, x30, [sp], #0x10
- 0xfffffe000a94f6b8: retabsppc 0xfffffe000a94f684
+ 0xfffffe000aa12688: retabsppc 0xfffffe000aa12654
```
##### `0xfffffe000a94f6bc` → `0xfffffe000aa1268c` (38 → 38 instrs)
```diff
  0xfffffe000a94f748: ldp x20, x19, [sp], #0x20
- 0xfffffe000a94f74c: autibsppc 0xfffffe000a94f6c0
+ 0xfffffe000aa1271c: autibsppc 0xfffffe000aa12690
```
##### `0xfffffe000a94f754` → `0xfffffe000aa12724` (38 → 38 instrs)
```diff
  0xfffffe000a94f7e0: ldp x20, x19, [sp], #0x20
- 0xfffffe000a94f7e4: autibsppc 0xfffffe000a94f758
+ 0xfffffe000aa127b4: autibsppc 0xfffffe000aa12728
```
##### `0xfffffe000a94f7ec` → `0xfffffe000aa127bc` (15 → 15 instrs)
```diff
  0xfffffe000a94f81c: ldp x20, x19, [sp], #0x20
- 0xfffffe000a94f820: autibsppc 0xfffffe000a94f7f0
+ 0xfffffe000aa127f0: autibsppc 0xfffffe000aa127c0
```
##### `0xfffffe000a94f850` → `0xfffffe000aa12820` (19 → 19 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a94f894: ldp x29, x30, [sp], #0x10
- 0xfffffe000a94f898: retabsppc 0xfffffe000a94f854
+ 0xfffffe000aa12868: retabsppc 0xfffffe000aa12824
```
##### `0xfffffe000a94f89c` → `0xfffffe000aa1286c` (28 → 28 instrs)
```diff
  0xfffffe000a94f904: ldp x20, x19, [sp], #0x20
- 0xfffffe000a94f908: retabsppc 0xfffffe000a94f8a0
+ 0xfffffe000aa128d8: retabsppc 0xfffffe000aa12870
```
##### `0xfffffe000a94f920` → `0xfffffe000aa128f0` (24 → 24 instrs)
```diff
  0xfffffe000a94f978: ldp x20, x19, [sp], #0x20
- 0xfffffe000a94f97c: retabsppc 0xfffffe000a94f924
+ 0xfffffe000aa1294c: retabsppc 0xfffffe000aa128f4
```
##### `0xfffffe000a94f980` → `0xfffffe000aa12950` (24 → 24 instrs)
```diff
  0xfffffe000a94f9d8: ldp x20, x19, [sp], #0x20
- 0xfffffe000a94f9dc: retabsppc 0xfffffe000a94f984
+ 0xfffffe000aa129ac: retabsppc 0xfffffe000aa12954
```
##### `0xfffffe000a94f9e0` → `0xfffffe000aa129b0` (156 → 156 instrs)
```diff
  0xfffffe000a94fc48: add sp, sp, #0x40
- 0xfffffe000a94fc4c: retabsppc 0xfffffe000a94f9e4
+ 0xfffffe000aa12c1c: retabsppc 0xfffffe000aa129b4
```
##### `0xfffffe000a94fc50` → `0xfffffe000aa12c20` (56 → 56 instrs)
```diff
  0xfffffe000a94fd28: add sp, sp, #0xa0
- 0xfffffe000a94fd2c: retabsppc 0xfffffe000a94fc54
+ 0xfffffe000aa12cfc: retabsppc 0xfffffe000aa12c24
```
##### `0xfffffe000a94fd30` → `0xfffffe000aa12d00` (106 → 106 instrs)
```diff
  0xfffffe000a94fea8: add sp, sp, #0x70
- 0xfffffe000a94feac: retabsppc 0xfffffe000a94fd34
+ 0xfffffe000aa12e7c: retabsppc 0xfffffe000aa12d04
```
##### `0xfffffe000a94fed8` → `0xfffffe000aa12ea8` (21 → 21 instrs)
```diff
  0xfffffe000a94ff24: add sp, sp, #0x30
- 0xfffffe000a94ff28: retabsppc 0xfffffe000a94fedc
+ 0xfffffe000aa12ef8: retabsppc 0xfffffe000aa12eac
```
##### `0xfffffe000a94ff50` → `0xfffffe000aa12f20` (21 → 21 instrs)
```diff
  0xfffffe000a94ff9c: add sp, sp, #0x30
- 0xfffffe000a94ffa0: retabsppc 0xfffffe000a94ff54
+ 0xfffffe000aa12f70: retabsppc 0xfffffe000aa12f24
```
##### `0xfffffe000a94ffa4` → `0xfffffe000aa12f74` (18 → 18 instrs)
```diff
  0xfffffe000a94ffe0: ldp x20, x19, [sp], #0x20
- 0xfffffe000a94ffe4: autibsppc 0xfffffe000a94ffa8
+ 0xfffffe000aa12fb4: autibsppc 0xfffffe000aa12f78
```
##### `0xfffffe000a94ffec` → `0xfffffe000aa12fbc` (15 → 15 instrs)
```diff
  0xfffffe000a95001c: ldp x20, x19, [sp], #0x20
- 0xfffffe000a950020: autibsppc 0xfffffe000a94fff0
+ 0xfffffe000aa12ff0: autibsppc 0xfffffe000aa12fc0
```
##### `0xfffffe000a950030` → `0xfffffe000aa13000` (21 → 21 instrs — refs: 'SharedDARTMapperProxy')
```diff
  0xfffffe000a95007c: ldp x29, x30, [sp], #0x10
- 0xfffffe000a950080: retabsppc 0xfffffe000a950034
+ 0xfffffe000aa13050: retabsppc 0xfffffe000aa13004
```
##### `0xfffffe000a950094` → `0xfffffe000aa13064` (7 → 7 instrs — refs: '/Library/Caches/com.apple.xbs/E09B40F7-0D75-4ECD-B640-2994AC', '/Library/Caches/com.apple.xbs/9B12FB0C-081A-4BF2-90B3-B59FCF')
```diff
  0xfffffe000a950098: adrp x8, 0xfffffe0007d9a000
- 0xfffffe000a95009c: add x8, x8, #0x59a
+ 0xfffffe000aa1306c: add x8, x8, #0x20a
```
##### `0xfffffe000a9500e0` → `0xfffffe000aa130b0` (51 → 51 instrs)
```diff
  0xfffffe000a9501a0: add sp, sp, #0xf0
- 0xfffffe000a9501a4: retabsppc 0xfffffe000a9500e4
+ 0xfffffe000aa13174: retabsppc 0xfffffe000aa130b4
```
##### `0xfffffe000a9501ac` → `0xfffffe000aa1317c` (65 → 65 instrs)
```diff
  0xfffffe000a9502a4: add sp, sp, #0x110
- 0xfffffe000a9502a8: retabsppc 0xfffffe000a9501b0
+ 0xfffffe000aa13278: retabsppc 0xfffffe000aa13180
```
##### `0xfffffe000a95069c` → `0xfffffe000aa1366c` (230 → 230 instrs)
```diff
  0xfffffe000a950a24: add sp, sp, #0x150
- 0xfffffe000a950a28: retabsppc 0xfffffe000a9506a0
+ 0xfffffe000aa139f8: retabsppc 0xfffffe000aa13670
```
##### `0xfffffe000a950da8` → `0xfffffe000aa13d78` (210 → 210 instrs)
```diff
  0xfffffe000a9510e0: add sp, sp, #0x130
- 0xfffffe000a9510e4: retabsppc 0xfffffe000a950dac
+ 0xfffffe000aa140b4: retabsppc 0xfffffe000aa13d7c
```
##### `0xfffffe000a9510f0` → `0xfffffe000aa140c0` (210 → 210 instrs)
```diff
  0xfffffe000a951428: add sp, sp, #0x130
- 0xfffffe000a95142c: retabsppc 0xfffffe000a9510f4
+ 0xfffffe000aa143fc: retabsppc 0xfffffe000aa140c4
```
##### `0xfffffe000a951438` → `0xfffffe000aa14408` (22 → 22 instrs)
```diff
  0xfffffe000a951488: ldp x20, x19, [sp], #0x20
- 0xfffffe000a95148c: retabsppc 0xfffffe000a95143c
+ 0xfffffe000aa1445c: retabsppc 0xfffffe000aa1440c
```
##### `0xfffffe000a951490` → `0xfffffe000aa14460` (29 → 29 instrs)
```diff
  0xfffffe000a9514fc: ldp x22, x21, [sp], #0x30
- 0xfffffe000a951500: retabsppc 0xfffffe000a951494
+ 0xfffffe000aa144d0: retabsppc 0xfffffe000aa14464
```
##### `0xfffffe000a951520` → `0xfffffe000aa144f0` (11 → 11 instrs)
```diff
  0xfffffe000a951544: add sp, sp, #0x20
- 0xfffffe000a951548: retabsppc 0xfffffe000a951524
+ 0xfffffe000aa14518: retabsppc 0xfffffe000aa144f4
```
##### `0xfffffe000a95154c` → `0xfffffe000aa1451c` (47 → 47 instrs)
```diff
  0xfffffe000a951600: add sp, sp, #0x60
- 0xfffffe000a951604: retabsppc 0xfffffe000a951550
+ 0xfffffe000aa145d4: retabsppc 0xfffffe000aa14520
```
##### `0xfffffe000a951608` → `0xfffffe000aa145d8` (407 → 407 instrs)
```diff
  0xfffffe000a951c30: add sp, sp, #0xf0
- 0xfffffe000a951c34: retabsppc 0xfffffe000a95160c
+ 0xfffffe000aa14c04: retabsppc 0xfffffe000aa145dc
```
##### `0xfffffe000a951c64` → `0xfffffe000aa14c34` (174 → 174 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a951ef0: add sp, sp, #0x60
- 0xfffffe000a951ef4: retabsppc 0xfffffe000a951c68
+ 0xfffffe000aa14ec4: retabsppc 0xfffffe000aa14c38
```
##### `0xfffffe000a951f1c` → `0xfffffe000aa14eec` (164 → 164 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a952180: add sp, sp, #0x60
- 0xfffffe000a952184: retabsppc 0xfffffe000a951f20
+ 0xfffffe000aa15154: retabsppc 0xfffffe000aa14ef0
```
##### `0xfffffe000a9521ac` → `0xfffffe000aa1517c` (164 → 164 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a952410: add sp, sp, #0x60
- 0xfffffe000a952414: retabsppc 0xfffffe000a9521b0
+ 0xfffffe000aa153e4: retabsppc 0xfffffe000aa15180
```
##### `0xfffffe000a952448` → `0xfffffe000aa15418` (139 → 139 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a952608: add sp, sp, #0x120
- 0xfffffe000a95260c: retabsppc 0xfffffe000a95244c
+ 0xfffffe000aa155dc: retabsppc 0xfffffe000aa1541c
```
##### `0xfffffe000a952674` → `0xfffffe000aa15644` (152 → 152 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected bits, 0x%llx" @%s:%d')
```diff
  0xfffffe000a952890: add sp, sp, #0x130
- 0xfffffe000a952894: retabsppc 0xfffffe000a952678
+ 0xfffffe000aa15864: retabsppc 0xfffffe000aa15648
```
##### `0xfffffe000a9529e0` → `0xfffffe000aa159b0` (151 → 151 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a952c00: add sp, sp, #0x120
- 0xfffffe000a952c04: retabsppc 0xfffffe000a9529e4
+ 0xfffffe000aa15bd4: retabsppc 0xfffffe000aa159b4
```
##### `0xfffffe000a952c3c` → `0xfffffe000aa15c0c` (170 → 170 instrs)
```diff
  0xfffffe000a952ec0: add sp, sp, #0x140
- 0xfffffe000a952ec4: retabsppc 0xfffffe000a952c40
+ 0xfffffe000aa15e94: retabsppc 0xfffffe000aa15c10
```
##### `0xfffffe000a952ef0` → `0xfffffe000aa15ec0` (95 → 95 instrs)
```diff
  0xfffffe000a953058: add sp, sp, #0xf0
- 0xfffffe000a95305c: retabsppc 0xfffffe000a952ef4
+ 0xfffffe000aa1602c: retabsppc 0xfffffe000aa15ec4
```
##### `0xfffffe000a95306c` → `0xfffffe000aa1603c` (115 → 115 instrs)
```diff
  0xfffffe000a95322c: add sp, sp, #0x160
- 0xfffffe000a953230: retabsppc 0xfffffe000a953070
+ 0xfffffe000aa16200: retabsppc 0xfffffe000aa16040
```
##### `0xfffffe000a953244` → `0xfffffe000aa16214` (93 → 93 instrs — refs: 'SharedDARTMapperService_C.c', '"TB_FATAL: " "invalid value: unexpected case value, %llx" @%')
```diff
  0xfffffe000a95338c: add sp, sp, #0x120
- 0xfffffe000a953390: retabsppc 0xfffffe000a953248
+ 0xfffffe000aa16360: retabsppc 0xfffffe000aa16218
```
##### `0xfffffe000a9533b8` → `0xfffffe000aa16388` (102 → 102 instrs)
```diff
  0xfffffe000a95353c: add sp, sp, #0x110
- 0xfffffe000a953540: retabsppc 0xfffffe000a9533bc
+ 0xfffffe000aa16510: retabsppc 0xfffffe000aa1638c
```
</details>

## `com.apple.driver.IODARTFamily` — 🔄 CHANGED

- **Fileset VM**: `0xfffffe00079be1b0` → `0xfffffe00079d32b0`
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
| `0xfffffe000a0478cc` | `0xfffffe000a10acfc` | `116 → 119` | `15` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a041340` | `0xfffffe000a104770` | `280 → 280` | `7` | — |
| `0xfffffe000a04847c` | `0xfffffe000a10b8b8` | `429 → 429` | `7` | `_iovmAllocDMACommand`, `IODARTMapper`, `(%s) %s::%s: Zero-length IODC %p at offset 0x%llx\n`, `(%s) %s::%s: VM Space not found for remap %#x\n`, +3 more |
| `0xfffffe000a049744` | `0xfffffe000a10cb80` | `189 → 189` | `7` | `_addBatchSegment`, `IODARTMapper`, `(%s) %s::%s: Failed to increase batch segment allocation, max se…`, `/IODARTMapper.cpp`, +2 more |
| `0xfffffe000a04a008` | `0xfffffe000a10d444` | `191 → 191` | `7` | `_iovmFreeDMACommand`, `IODARTMapper`, `(%s) %s::%s: _iomdCacheReclaimImmediate() failed!\n`, `/IODARTMapper.cpp`, +2 more |
| `0xfffffe000a04a9a8` | `0xfffffe000a10dde4` | `237 → 237` | `7` | `iommu-parent`, `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed`, +2 more |
| `0xfffffe000a0473f8` | `0xfffffe000a10a828` | `186 → 186` | `6` | `_iovmFree`, `IODARTMapper`, `(%s) %s::%s: mapper has no allocations\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a04c048` | `0xfffffe000a10f484` | `375 → 375` | `6` | `callPlatformFunction`, `IODARTMapper`, `(%s) %s::%s: passed object %p is not IODARTVMAllocator\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a047e98` | `0xfffffe000a10b2d4` | `377 → 377` | `5` | `iovmMapMemory`, `IODARTMapper`, `(%s) %s::%s: Rejecting map request iodc=%p, iomd=%p, seglength=0…`, `(%s) %s::%s: Map request failed (0x%08x) iodc=%p, iomd=%p, lengt…`, +2 more |
| `0xfffffe000a044b00` | `0xfffffe000a107f30` | `171 → 171` | `4` | `IODARTMapper.cpp`, `"%s: Mapper not registered: 0x%08x" @%s:%d`, `iommu-dart-translation`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a049a38` | `0xfffffe000a10ce74` | `141 → 141` | `4` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a049cd4` | `0xfffffe000a10d110` | `205 → 205` | `4` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a047d48` | `0xfffffe000a10b184` | `78 → 78` | `3` | `_iomdCacheReclaimStop`, `IODARTMapper`, `(%s) %s::%s: result=%d,_reclaimScheduled=%d\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a048b30` | `0xfffffe000a10bf6c` | `328 → 328` | `3` | `_iovmAlloc`, `IODARTMapper`, `(%s) %s::%s: allocation request for inactive DART: %d pages IODC…`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a049070` | `0xfffffe000a10c4ac` | `437 → 437` | `3` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a04a304` | `0xfffffe000a10d740` | `112 → 112` | `3` | `_iovmFree`, `IODARTMapper`, `(%s) %s::%s: free request at 0x%08x has different number of clie…`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a04a54c` | `0xfffffe000a10d988` | `72 → 72` | `3` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a04b918` | `0xfffffe000a10ed54` | `89 → 89` | `3` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a04c624` | `0xfffffe000a10fa60` | `822 → 822` | `3` | `iommu-parent`, `NewIODARTMapper`, `IODARTMapper`, `(%s) %s::%s: %s: device %p already has an iommu-parent %p\n`, +19 more |
| `0xfffffe000a0421e0` | `0xfffffe000a105610` | `30 → 30` | `2` | — |
| `0xfffffe000a0456f0` | `0xfffffe000a108b20` | `123 → 123` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed`, `_findVMSpace`, `IODARTMapper`, +3 more |
| `0xfffffe000a047210` | `0xfffffe000a10a640` | `95 → 95` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0477c4` | `0xfffffe000a10abf4` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a047848` | `0xfffffe000a10ac78` | `33 → 33` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a04af7c` | `0xfffffe000a10e3b8` | `97 → 97` | `2` | `IODARTMapper.cpp`, `"%s: Request begin/end (0x%llx/0x%llx) not page aligned" @%s:%d` |
| `0xfffffe000a04b100` | `0xfffffe000a10e53c` | `147 → 147` | `2` | `_iovmInsertBatch`, `IODARTMapper`, `(%s) %s::%s: VM insert does not fit in VM Space %p - vsPageCount…`, `(%s) %s::%s: No VMSpace found for startAddress(%p)\n`, +2 more |
| `0xfffffe000a04b34c` | `0xfffffe000a10e788` | `140 → 140` | `2` | `_findVMSpaceReserved`, `IODARTMapper`, `(%s) %s::%s: Allocated %d pages from page 0x%x in reserved DVA r…`, `(%s) %s::%s: Failed to allocate %d pages from page 0x%x in reser…`, +2 more |
| `0xfffffe000a04b57c` | `0xfffffe000a10e9b8` | `90 → 90` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a04bc1c` | `0xfffffe000a10f058` | `152 → 152` | `2` | `_setParameter`, `IODARTMapper`, `(%s) %s::%s: Logging options changed: 0x%08X\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffe000a04d478` | `0xfffffe000a1108b4` | `32 → 32` | `2` | `IODARTMapper.cpp`, `"%s: dynamic mapper dictionary contains reserved '%s' property" …` |
| `0xfffffe000a050828` | `0xfffffe000a113c64` | `388 → 388` | `2` | `retrieveVMLimits`, `externalMethod`, `IODARTMapperClient`, `(%s) %s::%s: GetAllocations: no structure or descriptor\n` |
| `0xfffffe000a0526cc` | `0xfffffe000a115b08` | `26 → 26` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a03f1c0` | `0xfffffe000a1025f0` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a03f214` | `0xfffffe000a102644` | `17 → 17` | `1` | `dead-mappings` |
| `0xfffffe000a03f270` | `0xfffffe000a1026a0` | `19 → 19` | `1` | `IODART` |
| `0xfffffe000a03f2f4` | `0xfffffe000a102724` | `367 → 367` | `1` | `dart-options`, `smmu-options`, `manual-availability`, `relaxed-rw-protections`, +12 more |
| `0xfffffe000a03f8b0` | `0xfffffe000a102ce0` | `31 → 31` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a03f92c` | `0xfffffe000a102d5c` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a03fa90` | `0xfffffe000a102ec0` | `45 → 45` | `1` | — |
| `0xfffffe000a03fb44` | `0xfffffe000a102f74` | `13 → 13` | `1` | — |
| `0xfffffe000a03fb94` | `0xfffffe000a102fc4` | `39 → 39` | `1` | — |
| `0xfffffe000a03fc30` | `0xfffffe000a103060` | `60 → 60` | `1` | — |
| `0xfffffe000a03fd20` | `0xfffffe000a103150` | `39 → 39` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a03fdec` | `0xfffffe000a10321c` | `209 → 209` | `1` | `pt-region-%d`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a040130` | `0xfffffe000a103560` | `83 → 83` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a04027c` | `0xfffffe000a1036ac` | `77 → 77` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a0403b0` | `0xfffffe000a1037e0` | `109 → 109` | `1` | `%s(%d): L%u(%d) page table @ %p:\n`, `  %016llx`, `%s L%u(%d): %04X:`, `%s\n` |
| `0xfffffe000a040564` | `0xfffffe000a103994` | `50 → 50` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a04062c` | `0xfffffe000a103a5c` | `648 → 648` | `1` | `real-time`, `l%u-tt-%u`, `/IODART.cpp`, `(%s) %s:%u: VERIFY failed`, +3 more |
| `0xfffffe000a041098` | `0xfffffe000a1044c8` | `57 → 57` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffe000a0411c8` | `0xfffffe000a1045f8` | `43 → 43` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a041298` | `0xfffffe000a1046c8` | `42 → 42` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0417a0` | `0xfffffe000a104bd0` | `40 → 40` | `1` | — |
| `0xfffffe000a041858` | `0xfffffe000a104c88` | `89 → 89` | `1` | `/IODART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffe000a0419bc` | `0xfffffe000a104dec` | `171 → 171` | `1` | `_errorHandlerUnregister`, `IODART`, `(%s) %s::%s: client_function=%p,%p clientObject=%p,%p clientOpti…`, `/IODART.cpp`, +1 more |
| `0xfffffe000a041ca4` | `0xfffffe000a1050d4` | `13 → 13` | `1` | — |
| `0xfffffe000a041cd8` | `0xfffffe000a105108` | `19 → 19` | `1` | — |
| `0xfffffe000a041dac` | `0xfffffe000a1051dc` | `19 → 19` | `1` | `IODARTMapperNub` |
| `0xfffffe000a041e00` | `0xfffffe000a105230` | `14 → 14` | `1` | — |
| `0xfffffe000a041e38` | `0xfffffe000a105268` | `14 → 14` | `1` | — |
| … | … | … | … | _162 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 222)</i></summary>

##### `0xfffffe000a0478cc` → `0xfffffe000a10acfc` (116 → 119 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a0478f8: casalb w8, w10, [x9]
- 0xfffffe000a0478fc: cbnz w8, 0xfffffe000a047a58
+ 0xfffffe000a10ad2c: cbnz w8, 0xfffffe000a10ae94
  0xfffffe000a0479f8: cmp w9, #0x1
- 0xfffffe000a0479fc: b.ne 0xfffffe000a047a6c
+ 0xfffffe000a10ae2c: b.ne 0xfffffe000a10aea8
  0xfffffe000a047a14: ldr w8, [x8, #0x8]
- 0xfffffe000a047a18: tbnz w8, #0x1f, 0xfffffe000a047a58
+ 0xfffffe000a10ae48: tbnz w8, #0x1f, 0xfffffe000a10ae94
  0xfffffe000a047a2c: cmp w8, w9
- 0xfffffe000a047a30: b.ne 0xfffffe000a047a50
+ 0xfffffe000a10ae60: b.ne 0xfffffe000a10ae8c
+ 0xfffffe000a10ae64: mov x0, x19
+ 0xfffffe000a10ae68: bl 0xfffffe000a10af34
+ 0xfffffe000a10ae6c: tbnz w0, #0x0, 0xfffffe000a10ae8c
  0xfffffe000a047a48: ldrb w8, [x19, #0x1e0]
- 0xfffffe000a047a4c: tbnz w8, #0x0, 0xfffffe000a047a78
+ 0xfffffe000a10ae88: tbnz w8, #0x0, 0xfffffe000a10aecc
  0xfffffe000a047a64: add sp, sp, #0x50
- 0xfffffe000a047a68: retabsppc 0xfffffe000a0478d0
+ 0xfffffe000a10aea4: retabsppc 0xfffffe000a10ad00
  0xfffffe000a047a70: mov w9, #0x8a3
- 0xfffffe000a047a74: b 0xfffffe000a047a80
- 0xfffffe000a047a78: ldr x8, [x19, #0xd8]
- 0xfffffe000a047a7c: mov w9, #0x8b4
  0xfffffe000a047a98: bl 0xfffffe000a052d8c
+ 0xfffffe000a10aecc: ldr x8, [x19, #0xd8]
+ 0xfffffe000a10aed0: mov w9, #0x8b7
+ 0xfffffe000a10aed4: b 0xfffffe000a10aeb0
```
##### `0xfffffe000a041340` → `0xfffffe000a104770` (280 → 280 instrs)
```diff
  0xfffffe000a0413ec: ldp x26, x25, [sp], #0x50
- 0xfffffe000a0413f0: autibsppc 0xfffffe000a041344
+ 0xfffffe000a104820: autibsppc 0xfffffe000a104774
  0xfffffe000a041438: ldp x26, x25, [sp], #0x50
- 0xfffffe000a04143c: autibsppc 0xfffffe000a041344
+ 0xfffffe000a10486c: autibsppc 0xfffffe000a104774
  0xfffffe000a041470: ldp x26, x25, [sp], #0x50
- 0xfffffe000a041474: retabsppc 0xfffffe000a041344
+ 0xfffffe000a1048a4: retabsppc 0xfffffe000a104774
  0xfffffe000a04155c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a041560: autibsppc 0xfffffe000a041344
+ 0xfffffe000a104990: autibsppc 0xfffffe000a104774
  0xfffffe000a041630: ldp x26, x25, [sp], #0x50
- 0xfffffe000a041634: autibsppc 0xfffffe000a041344
+ 0xfffffe000a104a64: autibsppc 0xfffffe000a104774
  0xfffffe000a0416d8: ldp x26, x25, [sp], #0x50
- 0xfffffe000a0416dc: autibsppc 0xfffffe000a041344
+ 0xfffffe000a104b0c: autibsppc 0xfffffe000a104774
  0xfffffe000a04178c: ldp x26, x25, [sp], #0x50
- 0xfffffe000a041790: autibsppc 0xfffffe000a041344
+ 0xfffffe000a104bc0: autibsppc 0xfffffe000a104774
```
##### `0xfffffe000a04847c` → `0xfffffe000a10b8b8` (429 → 429 instrs — refs: '_iovmAllocDMACommand', 'IODARTMapper', '(%s) %s::%s: Zero-length IODC %p at offset 0x%llx\n')
```diff
  0xfffffe000a048508: add sp, sp, #0xe0
- 0xfffffe000a04850c: retabsppc 0xfffffe000a048480
+ 0xfffffe000a10b948: retabsppc 0xfffffe000a10b8bc
  0xfffffe000a0487c4: ldr x8, [x19, #0xd8]
- 0xfffffe000a0487c8: mov w9, #0xc04
+ 0xfffffe000a10bc04: mov w9, #0xc07
  0xfffffe000a048ac4: ldr x8, [x19, #0xd8]
- 0xfffffe000a048ac8: mov w9, #0xb9a
+ 0xfffffe000a10bf04: mov w9, #0xb9d
  0xfffffe000a048ae8: ldr x8, [x19, #0xd8]
- 0xfffffe000a048aec: mov w9, #0xb9c
+ 0xfffffe000a10bf28: mov w9, #0xb9f
  0xfffffe000a048af4: ldr x8, [x19, #0xd8]
- 0xfffffe000a048af8: mov w9, #0xba0
+ 0xfffffe000a10bf34: mov w9, #0xba3
  0xfffffe000a048b18: ldr x8, [x19, #0xd8]
- 0xfffffe000a048b1c: mov w9, #0xc02
+ 0xfffffe000a10bf58: mov w9, #0xc05
  0xfffffe000a048b24: ldr x8, [x19, #0xd8]
- 0xfffffe000a048b28: mov w9, #0xc23
+ 0xfffffe000a10bf64: mov w9, #0xc26
```
##### `0xfffffe000a049744` → `0xfffffe000a10cb80` (189 → 189 instrs — refs: '_addBatchSegment', 'IODARTMapper', '(%s) %s::%s: Failed to increase batch segment allocation, ma')
```diff
  0xfffffe000a0498a8: ldr x8, [x19, #0xd8]
- 0xfffffe000a0498ac: mov w9, #0xf74
+ 0xfffffe000a10cce8: mov w9, #0xf77
  0xfffffe000a0499c4: add sp, sp, #0x70
- 0xfffffe000a0499c8: retabsppc 0xfffffe000a049748
+ 0xfffffe000a10ce04: retabsppc 0xfffffe000a10cb84
  0xfffffe000a0499cc: ldr x8, [x19, #0xd8]
- 0xfffffe000a0499d0: mov w9, #0xf58
+ 0xfffffe000a10ce0c: mov w9, #0xf5b
  0xfffffe000a0499d8: ldr x8, [x19, #0xd8]
- 0xfffffe000a0499dc: mov w9, #0xf59
+ 0xfffffe000a10ce18: mov w9, #0xf5c
  0xfffffe000a0499e4: ldr x8, [x19, #0xd8]
- 0xfffffe000a0499e8: mov w9, #0xf5a
+ 0xfffffe000a10ce24: mov w9, #0xf5d
  0xfffffe000a0499f0: ldr x8, [x19, #0xd8]
- 0xfffffe000a0499f4: mov w9, #0xf5b
+ 0xfffffe000a10ce30: mov w9, #0xf5e
  0xfffffe000a049a14: ldr x8, [x19, #0xd8]
- 0xfffffe000a049a18: mov w9, #0xf7b
+ 0xfffffe000a10ce54: mov w9, #0xf7e
```
##### `0xfffffe000a04a008` → `0xfffffe000a10d444` (191 → 191 instrs — refs: '_iovmFreeDMACommand', 'IODARTMapper', '(%s) %s::%s: _iomdCacheReclaimImmediate() failed!\n')
```diff
  0xfffffe000a04a058: add sp, sp, #0x60
- 0xfffffe000a04a05c: retabsppc 0xfffffe000a04a00c
+ 0xfffffe000a10d498: retabsppc 0xfffffe000a10d448
  0xfffffe000a04a1b8: ldr x8, [x19, #0xd8]
- 0xfffffe000a04a1bc: mov w9, #0xcd2
+ 0xfffffe000a10d5f8: mov w9, #0xcd5
  0xfffffe000a04a298: ldr x8, [x19, #0xd8]
- 0xfffffe000a04a29c: mov w9, #0xc89
+ 0xfffffe000a10d6d8: mov w9, #0xc8c
  0xfffffe000a04a2a4: ldr x8, [x19, #0xd8]
- 0xfffffe000a04a2a8: mov w9, #0xc8d
+ 0xfffffe000a10d6e4: mov w9, #0xc90
  0xfffffe000a04a2c8: ldr x8, [x19, #0xd8]
- 0xfffffe000a04a2cc: mov w9, #0xca9
+ 0xfffffe000a10d708: mov w9, #0xcac
  0xfffffe000a04a2d4: ldr x8, [x19, #0xd8]
- 0xfffffe000a04a2d8: mov w9, #0xcaa
+ 0xfffffe000a10d714: mov w9, #0xcad
  0xfffffe000a04a2e0: ldr x8, [x19, #0xd8]
- 0xfffffe000a04a2e4: mov w9, #0xcab
+ 0xfffffe000a10d720: mov w9, #0xcae
```
##### `0xfffffe000a04a9a8` → `0xfffffe000a10dde4` (237 → 237 instrs — refs: 'iommu-parent', '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a04acc0: add sp, sp, #0x50
- 0xfffffe000a04acc4: retabsppc 0xfffffe000a04a9ac
+ 0xfffffe000a10e100: retabsppc 0xfffffe000a10dde8
  0xfffffe000a04acc8: ldr x8, [x19, #0xd8]
- 0xfffffe000a04accc: mov w9, #0xd0e
+ 0xfffffe000a10e108: mov w9, #0xd11
  0xfffffe000a04acec: ldr x8, [x19, #0xd8]
- 0xfffffe000a04acf0: mov w9, #0xd16
+ 0xfffffe000a10e12c: mov w9, #0xd19
  0xfffffe000a04acf8: ldr x8, [x19, #0xd8]
- 0xfffffe000a04acfc: mov w9, #0xd25
+ 0xfffffe000a10e138: mov w9, #0xd28
  0xfffffe000a04ad04: ldr x8, [x19, #0xd8]
- 0xfffffe000a04ad08: mov w9, #0xd2f
+ 0xfffffe000a10e144: mov w9, #0xd32
  0xfffffe000a04ad10: ldr x8, [x19, #0xd8]
- 0xfffffe000a04ad14: mov w9, #0xd32
+ 0xfffffe000a10e150: mov w9, #0xd35
  0xfffffe000a04ad38: ldr w9, [x19, #0x110]
- 0xfffffe000a04ad3c: mov w10, #0xcf6
+ 0xfffffe000a10e178: mov w10, #0xcf9
```
##### `0xfffffe000a0473f8` → `0xfffffe000a10a828` (186 → 186 instrs — refs: '_iovmFree', 'IODARTMapper', '(%s) %s::%s: mapper has no allocations\n')
```diff
  0xfffffe000a0474f0: add sp, sp, #0x80
- 0xfffffe000a0474f4: retabsppc 0xfffffe000a0473fc
+ 0xfffffe000a10a924: retabsppc 0xfffffe000a10a82c
  0xfffffe000a04768c: ldr x8, [x19, #0xd8]
- 0xfffffe000a047690: mov w9, #0x100d
+ 0xfffffe000a10aac0: mov w9, #0x1010
  0xfffffe000a047698: ldr x8, [x19, #0xd8]
- 0xfffffe000a04769c: mov w9, #0x100b
+ 0xfffffe000a10aacc: mov w9, #0x100e
  0xfffffe000a0476bc: ldr x8, [x19, #0xd8]
- 0xfffffe000a0476c0: mov w9, #0x1032
+ 0xfffffe000a10aaf0: mov w9, #0x1035
  0xfffffe000a0476c8: ldr x8, [x19, #0xd8]
- 0xfffffe000a0476cc: mov w9, #0x1051
+ 0xfffffe000a10aafc: mov w9, #0x1054
  0xfffffe000a0476d4: ldr x8, [x19, #0xd8]
- 0xfffffe000a0476d8: mov w9, #0x1057
+ 0xfffffe000a10ab08: mov w9, #0x105a
```
##### `0xfffffe000a04c048` → `0xfffffe000a10f484` (375 → 375 instrs — refs: 'callPlatformFunction', 'IODARTMapper', '(%s) %s::%s: passed object %p is not IODARTVMAllocator\n')
```diff
  0xfffffe000a04c2ac: add sp, sp, #0x90
- 0xfffffe000a04c2b0: autibsppc 0xfffffe000a04c04c
+ 0xfffffe000a10f6ec: autibsppc 0xfffffe000a10f488
  0xfffffe000a04c344: add sp, sp, #0x90
- 0xfffffe000a04c348: autibsppc 0xfffffe000a04c04c
+ 0xfffffe000a10f784: autibsppc 0xfffffe000a10f488
  0xfffffe000a04c450: add sp, sp, #0x90
- 0xfffffe000a04c454: retabsppc 0xfffffe000a04c04c
+ 0xfffffe000a10f890: retabsppc 0xfffffe000a10f488
  0xfffffe000a04c494: add sp, sp, #0x90
- 0xfffffe000a04c498: autibsppc 0xfffffe000a04c04c
+ 0xfffffe000a10f8d4: autibsppc 0xfffffe000a10f488
  0xfffffe000a04c5f4: ldr x8, [x20, #0xd8]
- 0xfffffe000a04c5f8: mov w9, #0x1320
+ 0xfffffe000a10fa34: mov w9, #0x1323
  0xfffffe000a04c600: ldr x8, [x20, #0xd8]
- 0xfffffe000a04c604: mov w9, #0x13b4
+ 0xfffffe000a10fa40: mov w9, #0x13b7
```
##### `0xfffffe000a047e98` → `0xfffffe000a10b2d4` (377 → 377 instrs — refs: 'iovmMapMemory', 'IODARTMapper', '(%s) %s::%s: Rejecting map request iodc=%p, iomd=%p, segleng')
```diff
  0xfffffe000a048420: add sp, sp, #0x130
- 0xfffffe000a048424: retabsppc 0xfffffe000a047e9c
+ 0xfffffe000a10b860: retabsppc 0xfffffe000a10b2d8
  0xfffffe000a048428: ldr x8, [x19, #0xd8]
- 0xfffffe000a04842c: mov w9, #0x976
+ 0xfffffe000a10b868: mov w9, #0x979
  0xfffffe000a04844c: ldr x8, [x19, #0xd8]
- 0xfffffe000a048450: mov w9, #0x9e2
+ 0xfffffe000a10b88c: mov w9, #0x9e5
  0xfffffe000a048458: ldr x8, [x19, #0xd8]
- 0xfffffe000a04845c: mov w9, #0x9e3
+ 0xfffffe000a10b898: mov w9, #0x9e6
  0xfffffe000a048464: ldr x8, [x19, #0xd8]
- 0xfffffe000a048468: mov w9, #0x990
+ 0xfffffe000a10b8a4: mov w9, #0x993
```
##### `0xfffffe000a044b00` → `0xfffffe000a107f30` (171 → 171 instrs — refs: 'IODARTMapper.cpp', '"%s: Mapper not registered: 0x%08x" @%s:%d', 'iommu-dart-translation')
```diff
  0xfffffe000a044c3c: ldr x8, [x19, #0xd8]
- 0xfffffe000a044c40: mov w9, #0x12b6
+ 0xfffffe000a108070: mov w9, #0x12b9
  0xfffffe000a044d74: add sp, sp, #0x80
- 0xfffffe000a044d78: retabsppc 0xfffffe000a044b04
+ 0xfffffe000a1081a8: retabsppc 0xfffffe000a107f34
  0xfffffe000a044d7c: ldr x8, [x19, #0xd8]
- 0xfffffe000a044d80: mov w9, #0x127f
+ 0xfffffe000a1081b0: mov w9, #0x1282
  0xfffffe000a044da0: ldr x8, [x19, #0xd8]
- 0xfffffe000a044da4: mov w9, #0x12aa
+ 0xfffffe000a1081d4: mov w9, #0x12ad
```
##### `0xfffffe000a049a38` → `0xfffffe000a10ce74` (141 → 141 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a049bc0: add sp, sp, #0x70
- 0xfffffe000a049bc4: retabsppc 0xfffffe000a049a3c
+ 0xfffffe000a10d000: retabsppc 0xfffffe000a10ce78
  0xfffffe000a049bc8: ldr x8, [x19, #0xd8]
- 0xfffffe000a049bcc: mov w9, #0xf97
+ 0xfffffe000a10d008: mov w9, #0xf9a
  0xfffffe000a049bd4: ldr x8, [x19, #0xd8]
- 0xfffffe000a049bd8: mov w9, #0xf98
+ 0xfffffe000a10d014: mov w9, #0xf9b
  0xfffffe000a049be0: ldr x8, [x19, #0xd8]
- 0xfffffe000a049be4: mov w9, #0xf99
+ 0xfffffe000a10d020: mov w9, #0xf9c
```
##### `0xfffffe000a049cd4` → `0xfffffe000a10d110` (205 → 205 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a049f44: ldr x8, [x19, #0xd8]
- 0xfffffe000a049f48: mov w9, #0xb37
+ 0xfffffe000a10d384: mov w9, #0xb3a
  0xfffffe000a049fb0: add sp, sp, #0x60
- 0xfffffe000a049fb4: retabsppc 0xfffffe000a049cd8
+ 0xfffffe000a10d3f0: retabsppc 0xfffffe000a10d114
  0xfffffe000a049fb8: ldr x8, [x19, #0xd8]
- 0xfffffe000a049fbc: mov w9, #0xb2a
+ 0xfffffe000a10d3f8: mov w9, #0xb2d
  0xfffffe000a049fdc: ldr x8, [x19, #0xd8]
- 0xfffffe000a049fe0: mov w9, #0xb02
+ 0xfffffe000a10d41c: mov w9, #0xb05
```
##### `0xfffffe000a047d48` → `0xfffffe000a10b184` (78 → 78 instrs — refs: '_iomdCacheReclaimStop', 'IODARTMapper', '(%s) %s::%s: result=%d,_reclaimScheduled=%d\n')
```diff
  0xfffffe000a047e10: add sp, sp, #0x50
- 0xfffffe000a047e14: retabsppc 0xfffffe000a047d4c
+ 0xfffffe000a10b250: retabsppc 0xfffffe000a10b188
  0xfffffe000a047e50: add sp, sp, #0x50
- 0xfffffe000a047e54: autibsppc 0xfffffe000a047d4c
+ 0xfffffe000a10b290: autibsppc 0xfffffe000a10b188
  0xfffffe000a047e5c: ldr x8, [x19, #0xd8]
- 0xfffffe000a047e60: mov w9, #0x925
+ 0xfffffe000a10b29c: mov w9, #0x928
```
##### `0xfffffe000a048b30` → `0xfffffe000a10bf6c` (328 → 328 instrs — refs: '_iovmAlloc', 'IODARTMapper', '(%s) %s::%s: allocation request for inactive DART: %d pages ')
```diff
  0xfffffe000a048e58: add sp, sp, #0xa0
- 0xfffffe000a048e5c: retabsppc 0xfffffe000a048b34
+ 0xfffffe000a10c298: retabsppc 0xfffffe000a10bf70
  0xfffffe000a049020: ldr x8, [x19, #0xd8]
- 0xfffffe000a049024: mov w9, #0xe02
+ 0xfffffe000a10c460: mov w9, #0xe05
  0xfffffe000a049044: ldr x8, [x19, #0xd8]
- 0xfffffe000a049048: mov w9, #0xdc3
+ 0xfffffe000a10c484: mov w9, #0xdc6
```
##### `0xfffffe000a049070` → `0xfffffe000a10c4ac` (437 → 437 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a0496e0: add sp, sp, #0x1a0
- 0xfffffe000a0496e4: retabsppc 0xfffffe000a049074
+ 0xfffffe000a10cb20: retabsppc 0xfffffe000a10c4b0
  0xfffffe000a0496e8: ldr x8, [x23, #0xd8]
- 0xfffffe000a0496ec: mov w9, #0xa3f
+ 0xfffffe000a10cb28: mov w9, #0xa42
  0xfffffe000a04970c: ldr x8, [x23, #0xd8]
- 0xfffffe000a049710: mov w9, #0xae1
+ 0xfffffe000a10cb4c: mov w9, #0xae4
```
##### `0xfffffe000a04a304` → `0xfffffe000a10d740` (112 → 112 instrs — refs: '_iovmFree', 'IODARTMapper', '(%s) %s::%s: free request at 0x%08x has different number of ')
```diff
  0xfffffe000a04a3dc: add sp, sp, #0xa0
- 0xfffffe000a04a3e0: autibsppc 0xfffffe000a04a308
+ 0xfffffe000a10d81c: autibsppc 0xfffffe000a10d744
  0xfffffe000a04a498: add sp, sp, #0xa0
- 0xfffffe000a04a49c: retabsppc 0xfffffe000a04a308
+ 0xfffffe000a10d8d8: retabsppc 0xfffffe000a10d744
  0xfffffe000a04a4a0: ldr x8, [x20, #0xd8]
- 0xfffffe000a04a4a4: mov w9, #0xfcb
+ 0xfffffe000a10d8e0: mov w9, #0xfce
```
##### `0xfffffe000a04a54c` → `0xfffffe000a10d988` (72 → 72 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a04a634: add sp, sp, #0x70
- 0xfffffe000a04a638: retabsppc 0xfffffe000a04a550
+ 0xfffffe000a10da74: retabsppc 0xfffffe000a10d98c
  0xfffffe000a04a63c: ldr x8, [x19, #0xd8]
- 0xfffffe000a04a640: mov w9, #0xc4e
+ 0xfffffe000a10da7c: mov w9, #0xc51
  0xfffffe000a04a648: ldr x8, [x19, #0xd8]
- 0xfffffe000a04a64c: mov w9, #0xc5d
+ 0xfffffe000a10da88: mov w9, #0xc60
```
##### `0xfffffe000a04b918` → `0xfffffe000a10ed54` (89 → 89 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a04ba44: add sp, sp, #0x50
- 0xfffffe000a04ba48: retabsppc 0xfffffe000a04b91c
+ 0xfffffe000a10ee84: retabsppc 0xfffffe000a10ed58
  0xfffffe000a04ba4c: ldr x8, [x19, #0xd8]
- 0xfffffe000a04ba50: mov w9, #0x1111
+ 0xfffffe000a10ee8c: mov w9, #0x1114
  0xfffffe000a04ba58: ldr x8, [x19, #0xd8]
- 0xfffffe000a04ba5c: mov w9, #0x111a
+ 0xfffffe000a10ee98: mov w9, #0x111d
```
##### `0xfffffe000a04c624` → `0xfffffe000a10fa60` (822 → 822 instrs — refs: 'iommu-parent', 'NewIODARTMapper', 'IODARTMapper')
```diff
  0xfffffe000a04ccec: add sp, sp, #0xb0
- 0xfffffe000a04ccf0: retabsppc 0xfffffe000a04c628
+ 0xfffffe000a11012c: retabsppc 0xfffffe000a10fa64
  0xfffffe000a04d2a8: ldr x8, [x26, #0xd8]
- 0xfffffe000a04d2ac: mov w9, #0x12ee
+ 0xfffffe000a1106e8: mov w9, #0x12f1
  0xfffffe000a04d2d8: bl 0xfffffe000a0527e4
- 0xfffffe000a04d2dc: mov w8, #0x14d8
+ 0xfffffe000a110718: mov w8, #0x14db
```
##### `0xfffffe000a0421e0` → `0xfffffe000a105610` (30 → 30 instrs)
```diff
  0xfffffe000a042218: ldp x22, x21, [sp], #0x30
- 0xfffffe000a04221c: retabsppc 0xfffffe000a0421e4
+ 0xfffffe000a10564c: retabsppc 0xfffffe000a105614
  0xfffffe000a042244: ldp x22, x21, [sp], #0x30
- 0xfffffe000a042248: autibsppc 0xfffffe000a0421e4
+ 0xfffffe000a105678: autibsppc 0xfffffe000a105614
```
##### `0xfffffe000a0456f0` → `0xfffffe000a108b20` (123 → 123 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed', '_findVMSpace')
```diff
  0xfffffe000a04575c: ldr x8, [x21, #0xd8]
- 0xfffffe000a045760: mov w9, #0xd64
+ 0xfffffe000a108b90: mov w9, #0xd67
  0xfffffe000a0458d4: add sp, sp, #0x80
- 0xfffffe000a0458d8: retabsppc 0xfffffe000a0456f4
+ 0xfffffe000a108d08: retabsppc 0xfffffe000a108b24
```
##### `0xfffffe000a047210` → `0xfffffe000a10a640` (95 → 95 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a04725c: add sp, sp, #0x40
- 0xfffffe000a047260: retabsppc 0xfffffe000a047214
+ 0xfffffe000a10a690: retabsppc 0xfffffe000a10a644
  0xfffffe000a047328: add sp, sp, #0x40
- 0xfffffe000a04732c: autibsppc 0xfffffe000a047214
+ 0xfffffe000a10a75c: autibsppc 0xfffffe000a10a644
```
##### `0xfffffe000a0477c4` → `0xfffffe000a10abf4` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a047808: add sp, sp, #0x40
- 0xfffffe000a04780c: autibsppc 0xfffffe000a0477c8
+ 0xfffffe000a10ac3c: autibsppc 0xfffffe000a10abf8
  0xfffffe000a04781c: add sp, sp, #0x40
- 0xfffffe000a047820: retabsppc 0xfffffe000a0477c8
+ 0xfffffe000a10ac50: retabsppc 0xfffffe000a10abf8
```
##### `0xfffffe000a047848` → `0xfffffe000a10ac78` (33 → 33 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a04788c: add sp, sp, #0x40
- 0xfffffe000a047890: autibsppc 0xfffffe000a04784c
+ 0xfffffe000a10acc0: autibsppc 0xfffffe000a10ac7c
  0xfffffe000a0478a0: add sp, sp, #0x40
- 0xfffffe000a0478a4: retabsppc 0xfffffe000a04784c
+ 0xfffffe000a10acd4: retabsppc 0xfffffe000a10ac7c
```
##### `0xfffffe000a04af7c` → `0xfffffe000a10e3b8` (97 → 97 instrs — refs: 'IODARTMapper.cpp', '"%s: Request begin/end (0x%llx/0x%llx) not page aligned" @%s')
```diff
  0xfffffe000a04b0d0: add sp, sp, #0x90
- 0xfffffe000a04b0d4: retabsppc 0xfffffe000a04af80
+ 0xfffffe000a10e510: retabsppc 0xfffffe000a10e3bc
  0xfffffe000a04b0d8: ldr x9, [x19, #0xd8]
- 0xfffffe000a04b0dc: mov w10, #0xe90
+ 0xfffffe000a10e518: mov w10, #0xe93
```
##### `0xfffffe000a04b100` → `0xfffffe000a10e53c` (147 → 147 instrs — refs: '_iovmInsertBatch', 'IODARTMapper', '(%s) %s::%s: VM insert does not fit in VM Space %p - vsPageC')
```diff
  0xfffffe000a04b320: add sp, sp, #0x90
- 0xfffffe000a04b324: retabsppc 0xfffffe000a04b104
+ 0xfffffe000a10e760: retabsppc 0xfffffe000a10e540
  0xfffffe000a04b328: ldr x8, [x19, #0xd8]
- 0xfffffe000a04b32c: mov w9, #0xef0
+ 0xfffffe000a10e768: mov w9, #0xef3
```
##### `0xfffffe000a04b34c` → `0xfffffe000a10e788` (140 → 140 instrs — refs: '_findVMSpaceReserved', 'IODARTMapper', '(%s) %s::%s: Allocated %d pages from page 0x%x in reserved D')
```diff
  0xfffffe000a04b43c: add sp, sp, #0x80
- 0xfffffe000a04b440: retabsppc 0xfffffe000a04b350
+ 0xfffffe000a10e87c: retabsppc 0xfffffe000a10e78c
  0xfffffe000a04b558: ldr x8, [x21, #0xd8]
- 0xfffffe000a04b55c: mov w9, #0xed1
+ 0xfffffe000a10e998: mov w9, #0xed4
```
##### `0xfffffe000a04b57c` → `0xfffffe000a10e9b8` (90 → 90 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffe000a04b6b8: add sp, sp, #0x60
- 0xfffffe000a04b6bc: retabsppc 0xfffffe000a04b580
+ 0xfffffe000a10eaf8: retabsppc 0xfffffe000a10e9bc
  0xfffffe000a04b6c0: ldr x8, [x19, #0xd8]
- 0xfffffe000a04b6c4: mov w9, #0x1071
+ 0xfffffe000a10eb00: mov w9, #0x1074
```
##### `0xfffffe000a04bc1c` → `0xfffffe000a10f058` (152 → 152 instrs — refs: '_setParameter', 'IODARTMapper', '(%s) %s::%s: Logging options changed: 0x%08X\n')
```diff
  0xfffffe000a04be50: add sp, sp, #0x60
- 0xfffffe000a04be54: retabsppc 0xfffffe000a04bc20
+ 0xfffffe000a10f290: retabsppc 0xfffffe000a10f05c
  0xfffffe000a04be58: ldr x8, [x19, #0xd8]
- 0xfffffe000a04be5c: mov w9, #0x11ed
+ 0xfffffe000a10f298: mov w9, #0x11f0
```
##### `0xfffffe000a04d478` → `0xfffffe000a1108b4` (32 → 32 instrs — refs: 'IODARTMapper.cpp', '"%s: dynamic mapper dictionary contains reserved \'%s\' proper')
```diff
  0xfffffe000a04d4d0: add sp, sp, #0x40
- 0xfffffe000a04d4d4: retabsppc 0xfffffe000a04d47c
- 0xfffffe000a04d4d8: mov w8, #0x145f
+ 0xfffffe000a110910: retabsppc 0xfffffe000a1108b8
+ 0xfffffe000a110914: mov w8, #0x1462
```
##### `0xfffffe000a050828` → `0xfffffe000a113c64` (388 → 388 instrs — refs: 'retrieveVMLimits', 'externalMethod', 'IODARTMapperClient')
```diff
  0xfffffe000a050c44: add sp, sp, #0xa0
- 0xfffffe000a050c48: autibsppc 0xfffffe000a05082c
+ 0xfffffe000a114084: autibsppc 0xfffffe000a113c68
  0xfffffe000a050c90: add sp, sp, #0xa0
- 0xfffffe000a050c94: retabsppc 0xfffffe000a05082c
+ 0xfffffe000a1140d0: retabsppc 0xfffffe000a113c68
```
##### `0xfffffe000a0526cc` → `0xfffffe000a115b08` (26 → 26 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a052708: add sp, sp, #0x40
- 0xfffffe000a05270c: retabsppc 0xfffffe000a0526d0
+ 0xfffffe000a115b48: retabsppc 0xfffffe000a115b0c
  0xfffffe000a052710: ldr x8, [x19, #0xd8]
- 0xfffffe000a052714: mov w9, #0x1009
+ 0xfffffe000a115b50: mov w9, #0x100c
```
##### `0xfffffe000a03f1c0` → `0xfffffe000a1025f0` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a03f204: ldp x29, x30, [sp], #0x10
- 0xfffffe000a03f208: retabsppc 0xfffffe000a03f1c4
+ 0xfffffe000a102638: retabsppc 0xfffffe000a1025f4
```
##### `0xfffffe000a03f214` → `0xfffffe000a102644` (17 → 17 instrs — refs: 'dead-mappings')
```diff
  0xfffffe000a03f250: ldp x29, x30, [sp], #0x10
- 0xfffffe000a03f254: retabsppc 0xfffffe000a03f218
+ 0xfffffe000a102684: retabsppc 0xfffffe000a102648
```
##### `0xfffffe000a03f270` → `0xfffffe000a1026a0` (19 → 19 instrs — refs: 'IODART')
```diff
  0xfffffe000a03f2b4: ldp x29, x30, [sp], #0x10
- 0xfffffe000a03f2b8: retabsppc 0xfffffe000a03f274
+ 0xfffffe000a1026e8: retabsppc 0xfffffe000a1026a4
```
##### `0xfffffe000a03f2f4` → `0xfffffe000a102724` (367 → 367 instrs — refs: 'dart-options', 'smmu-options', 'manual-availability')
```diff
  0xfffffe000a03f804: add sp, sp, #0x60
- 0xfffffe000a03f808: retabsppc 0xfffffe000a03f2f8
+ 0xfffffe000a102c38: retabsppc 0xfffffe000a102728
```
##### `0xfffffe000a03f8b0` → `0xfffffe000a102ce0` (31 → 31 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a03f8f4: add sp, sp, #0x30
- 0xfffffe000a03f8f8: retabsppc 0xfffffe000a03f8b4
+ 0xfffffe000a102d28: retabsppc 0xfffffe000a102ce4
```
##### `0xfffffe000a03f92c` → `0xfffffe000a102d5c` (89 → 89 instrs — refs: '/IODART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffe000a03fa58: add sp, sp, #0x50
- 0xfffffe000a03fa5c: autibsppc 0xfffffe000a03f930
+ 0xfffffe000a102e8c: autibsppc 0xfffffe000a102d60
```
##### `0xfffffe000a03fa90` → `0xfffffe000a102ec0` (45 → 45 instrs)
```diff
  0xfffffe000a03fb3c: ldp x22, x21, [sp], #0x30
- 0xfffffe000a03fb40: retabsppc 0xfffffe000a03fa94
+ 0xfffffe000a102f70: retabsppc 0xfffffe000a102ec4
```
##### `0xfffffe000a03fb44` → `0xfffffe000a102f74` (13 → 13 instrs)
```diff
  0xfffffe000a03fb70: ldp x20, x19, [sp], #0x20
- 0xfffffe000a03fb74: retabsppc 0xfffffe000a03fb48
+ 0xfffffe000a102fa4: retabsppc 0xfffffe000a102f78
```
</details>

#### Added Functions (1)

| New VA | Instrs | Referenced Strings |
| :--- | ---: | :--- |
| `0xfffffe000a10af34` | `50` | `_iomdCacheReclaimIsRunning`, `IODARTMapper`, `(%s) %s::%s: result=%d,_reclaimScheduled=%d\n` |

#### Removed Functions (1)

| Old VA | Instrs | Referenced Strings |
| :--- | ---: | :--- |
| `0xfffffe000a047ba4` | `50` | `_iomdCacheReclaimIsRunning`, `IODARTMapper`, `(%s) %s::%s: result=%d,_reclaimScheduled=%d\n` |
