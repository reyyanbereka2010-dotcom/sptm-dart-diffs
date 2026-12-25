# DART High-Level Diff: 27.0.1 (24A446) → 27.2 (24B119)

## Kext Overview

| Kext | Status | Functions (Old → New) | Changed / Added / Removed | Strings (+/-) |
| :--- | :--- | :---: | :---: | :---: |
| `com.apple.driver.AppleT8110DART` | `changed` | `169 → 172` | `96 / +3 / -0` | `+1 / -1` |
| `com.apple.driver.IODARTFamily` | `changed` | `398 → 398` | `35 / +1 / -1` | `+0 / -0` |

## `com.apple.driver.AppleT8110DART` — 🔄 CHANGED

- **Fileset VM**: `0xfffffff00773f050` → `0xfffffff007746de0`
- **Semantic Strings**: `235` → `235` (+1 / -1)

### Section Deltas

| Section | Old Size | New Size | Delta |
| :--- | ---: | ---: | ---: |
| `__TEXT.__const` | `0x60` (96) | `0x60` (96) | `0` |
| `__TEXT.__cstring` | `0x2961` (10593) | `0x2963` (10595) | `+2` |
| `__TEXT_EXEC.__text` | `0xffc0` (65472) | `0x102a0` (66208) | `+736` |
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

- **Functions**: `169` → `172` (`identical=73`, `changed=96`, `added=3`, `removed=0`)

#### Changed Functions

| Old VA | New VA | Instrs (Old → New) | Changed Ops | Referenced Strings |
| :--- | :--- | :---: | ---: | :--- |
| `0xfffffff0093944c4` | `0xfffffff0093ce4ac` | `125 → 141` | `24` | `/AppleT8110DART.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009396090` | `0xfffffff0093d00b8` | `498 → 498` | `23` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `unknown`, +1 more |
| `0xfffffff009391ab0` | `0xfffffff0093cba58` | `256 → 272` | `20` | `_prepareForPowerDown`, `AppleT8110DART`, `(%s) %s::%s: TLIMITs clamped. Client reset required!\n`, `/AppleT8110DART.h`, +4 more |
| `0xfffffff00938d528` | `0xfffffff0093c72e8` | `662 → 664` | `14` | `start`, `AppleT8110DART`, `(%s) %s::%s: Full state capture log option ignored -- requires l…`, `dart-id`, +8 more |
| `0xfffffff00938df80` | `0xfffffff0093c7d48` | `1094 → 1094` | `14` | `sids`, `bypass`, `bypass-address`, `pio-granularity`, +53 more |
| `0xfffffff00938f098` | `0xfffffff0093c8e60` | `1457 → 1457` | `14` | `protection-granularity`, `vm-size`, `vm-base`, `vm-alignment`, +23 more |
| `0xfffffff009390be8` | `0xfffffff0093ca9b0` | `633 → 633` | `14` | `dual-vc-llt-workaround-%d`, `filter-data-instance-%d`, `dapf-instance-%d`, `allow-dram-apf-slices-%d`, +7 more |
| `0xfffffff00939552c` | `0xfffffff0093cf554` | `416 → 416` | `14` | `SMMU`, `DART`, ` after shutdown`, `_fatalException`, +28 more |
| `0xfffffff00939af88` | `0xfffffff0093d4fb0` | `230 → 230` | `14` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleT8110DART.cpp` |
| `0xfffffff009398218` | `0xfffffff0093d2240` | `178 → 178` | `10` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleT8110DART.cpp` |
| `0xfffffff0093915cc` | `0xfffffff0093cb394` | `132 → 132` | `8` | `clock-protection-slice-index`, `dart-ungang-shared-ps`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff00939357c` | `0xfffffff0093cd564` | `177 → 177` | `8` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffff009396ffc` | `0xfffffff0093d1024` | `340 → 340` | `8` | `AppleT8110DART.cpp`, `no `, `"%s (%p): Secondary exception DART instance %u %sSID %d" @%s:%d`, `_secondaryException`, +9 more |
| `0xfffffff009392e7c` | `0xfffffff0093cce64` | `159 → 159` | `6` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009393840` | `0xfffffff0093cd828` | `189 → 189` | `6` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `(%s) %s:%u: VERIFY failed`, +2 more |
| `0xfffffff0093946b8` | `0xfffffff0093ce6e0` | `216 → 216` | `6` | `AppleT8110DART.cpp`, `"%s (%p): Segment table changed: md %p page %#x segmentRefs[%#ll…`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffff009390a58` | `0xfffffff0093ca820` | `100 → 100` | `5` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff0093928d0` | `0xfffffff0093cc8b8` | `109 → 109` | `5` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `"%s: failed to create dynamic SID %u for mapper %p: 0x%x" @%s:%d` |
| `0xfffffff0093932d8` | `0xfffffff0093cd2c0` | `144 → 144` | `5` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffff009397a0c` | `0xfffffff0093d1a34` | `51 → 51` | `5` | — |
| `0xfffffff0093984e0` | `0xfffffff0093d2508` | `2709 → 2709` | `5` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff00939b92c` | `0xfffffff0093d59cc` | `144 → 144` | `5` | `still`, `not`, `_gapfAssertState`, `AppleT8110DART`, +5 more |
| `0xfffffff00939c07c` | `0xfffffff0093d611c` | `110 → 110` | `5` | `AppleT8110DART.cpp`, `"%s (%p): Instance %d SID %d TTBR (0x%08x) is not valid" @%s:%d`, `"%s (%p): Instance %d SID %d TTBR (0x%08x) PA 0x%016llx != expec…`, `"%s (%p): Instance %d is not locked" @%s:%d`, +2 more |
| `0xfffffff0093917dc` | `0xfffffff0093cb5a4` | `77 → 77` | `4` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff0093923a0` | `0xfffffff0093cc388` | `74 → 74` | `4` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009392a84` | `0xfffffff0093cca6c` | `140 → 140` | `4` | `AppleT8110DART.cpp`, `"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffff009393b34` | `0xfffffff0093cdb1c` | `110 → 110` | `4` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffff009394fec` | `0xfffffff0093cf014` | `336 → 336` | `4` | `write`, `read`, ` after shutdown`, ` when unavailable`, +15 more |
| `0xfffffff00939075c` | `0xfffffff0093ca524` | `162 → 162` | `3` | `dart-tunables-instance-%d`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff0093924c8` | `0xfffffff0093cc4b0` | `168 → 168` | `3` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009394b64` | `0xfffffff0093ceb8c` | `290 → 290` | `3` | `SMMU`, `DART`, ` after shutdown`, `_fatalExceptionPreGen2_2`, +26 more |
| `0xfffffff009398074` | `0xfffffff0093d209c` | `105 → 105` | `3` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleT8110DART.cpp` |
| `0xfffffff00939b320` | `0xfffffff0093d5348` | `101 → 101` | `3` | `AppleT8110DART.cpp`, `"%s[%d]: full bypass mode not supported and bypass-%d property d…`, `"%s[%d]: page size is incorrectly configured: config %#x actual …`, `"%s[%d]: access region protection is incorrectly configured: EDT…` |
| `0xfffffff00939b4b4` | `0xfffffff0093d54dc` | `112 → 112` | `3` | `_dartInitializeStateCapture`, `AppleT8110DART`, `(%s) %s::%s: DART state capture %p\n`, `/AppleT8110DART.cpp`, +1 more |
| `0xfffffff00939b674` | `0xfffffff0093d569c` | `124 → 124` | `3` | `_smmuInitializeStateCapture`, `AppleT8110DART`, `(%s) %s::%s: SMMU state capture %p\n`, `/AppleT8110DART.cpp`, +1 more |
| `0xfffffff0093909e4` | `0xfffffff0093ca7ac` | `16 → 16` | `2` | — |
| `0xfffffff009391ff4` | `0xfffffff0093cbfdc` | `90 → 90` | `2` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009392768` | `0xfffffff0093cc750` | `90 → 90` | `2` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009392cb4` | `0xfffffff0093ccc9c` | `43 → 43` | `2` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `"%s: Unsupported DART version %x" @%s:%d` |
| `0xfffffff009393f4c` | `0xfffffff0093cdf34` | `261 → 261` | `2` | `_interruptAction`, `AppleT8110DART`, `(%s) %s::%s: DART interrupt while dirty shutdown is in progress\…`, `(%s) %s::%s: Spurious DART/SMMU interrupt: interrupt index %d\n`, +2 more |
| `0xfffffff009395bac` | `0xfffffff0093cfbd4` | `250 → 250` | `2` | `read`, `write`, ` after shutdown`, ` when unavailable`, +11 more |
| `0xfffffff009396880` | `0xfffffff0093d08a8` | `143 → 143` | `2` | — |
| `0xfffffff009396abc` | `0xfffffff0093d0ae4` | `228 → 228` | `2` | — |
| `0xfffffff009396e4c` | `0xfffffff0093d0e74` | `54 → 54` | `2` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009396f24` | `0xfffffff0093d0f4c` | `54 → 54` | `2` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009397b94` | `0xfffffff0093d1bbc` | `47 → 47` | `2` | — |
| `0xfffffff009397df8` | `0xfffffff0093d1e20` | `159 → 159` | `2` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff00939c234` | `0xfffffff0093d62d4` | `67 → 67` | `2` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff00939c690` | `0xfffffff0093d6730` | `19 → 19` | `2` | — |
| `0xfffffff00938d260` | `0xfffffff0093c7020` | `19 → 19` | `1` | `AppleT8110DART` |
| `0xfffffff00938d334` | `0xfffffff0093c70f4` | `18 → 18` | `1` | — |
| `0xfffffff00938d3a4` | `0xfffffff0093c7164` | `19 → 19` | `1` | `AppleT8110DART` |
| `0xfffffff00938d3f0` | `0xfffffff0093c71b0` | `27 → 27` | `1` | — |
| `0xfffffff009390a24` | `0xfffffff0093ca7ec` | `13 → 13` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009391f20` | `0xfffffff0093cbf08` | `53 → 53` | `1` | — |
| `0xfffffff009392e00` | `0xfffffff0093ccde8` | `31 → 31` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff00939322c` | `0xfffffff0093cd214` | `43 → 43` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009393e0c` | `0xfffffff0093cddf4` | `80 → 80` | `1` | `%s-%d`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009394a20` | `0xfffffff0093cea48` | `81 → 81` | `1` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009396018` | `0xfffffff0093d0040` | `13 → 13` | `1` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| … | … | … | … | _36 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 96)</i></summary>

##### `0xfffffff0093944c4` → `0xfffffff0093ce4ac` (125 → 141 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: VERIFY failed', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff0093944e8: ldrb w8, [x0, #0xc60]
- 0xfffffff0093944ec: tbz w8, #0x0, 0xfffffff009394670
+ 0xfffffff0093ce4d4: tbz w8, #0x0, 0xfffffff0093ce698
  0xfffffff0093944f4: bl 0xfffffff00939d3a0
- 0xfffffff0093944f8: tbz w0, #0x0, 0xfffffff00939467c
+ 0xfffffff0093ce4e0: tbz w0, #0x0, 0xfffffff0093ce6a4
  0xfffffff0093944fc: ldrb w8, [x19, #0xc66]
- 0xfffffff009394500: tbz w8, #0x0, 0xfffffff009394688
+ 0xfffffff0093ce4e8: tbz w8, #0x0, 0xfffffff0093ce6b0
  0xfffffff009394510: ldrb w8, [x19, #0xc64]
- 0xfffffff009394514: tbz w8, #0x0, 0xfffffff00939462c
+ 0xfffffff0093ce4fc: tbz w8, #0x0, 0xfffffff0093ce654
  0xfffffff009394518: ldrb w8, [x19, #0xc6d]
- 0xfffffff00939451c: tbz w8, #0x0, 0xfffffff009394530
+ 0xfffffff0093ce504: tbz w8, #0x0, 0xfffffff0093ce514
  0xfffffff009394520: adrp x8, 0xfffffff00af32000
- 0xfffffff009394524: ldr x0, [x8, #0xbf8]
+ 0xfffffff0093ce50c: add x8, x8, #0x778
+ 0xfffffff0093ce510: b 0xfffffff0093ce52c
+ 0xfffffff0093ce514: mov w8, #0x16a0
+ 0xfffffff0093ce518: add x8, x19, x8
+ 0xfffffff0093ce51c: ldrb w8, [x8]
+ 0xfffffff0093ce520: tbz w8, #0x0, 0xfffffff0093ce538
+ 0xfffffff0093ce524: mov w8, #0x16a8
+ 0xfffffff0093ce528: add x8, x19, x8
+ 0xfffffff0093ce52c: ldr x0, [x8]
  0xfffffff009394544: bl 0xfffffff00939d4a0
- 0xfffffff009394548: cbnz w0, 0xfffffff009394694
+ 0xfffffff0093ce550: cbnz w0, 0xfffffff0093ce6bc
  0xfffffff009394554: adrp x8, 0xfffffff00af32000
- 0xfffffff009394558: ldr x0, [x8, #0xbf8]
+ 0xfffffff0093ce560: add x8, x8, #0x778
+ 0xfffffff0093ce564: b 0xfffffff0093ce580
+ 0xfffffff0093ce568: mov w8, #0x16a0
+ 0xfffffff0093ce56c: add x8, x19, x8
+ 0xfffffff0093ce570: ldrb w8, [x8]
+ 0xfffffff0093ce574: tbz w8, #0x0, 0xfffffff0093ce588
+ 0xfffffff0093ce578: mov w8, #0x16a8
+ 0xfffffff0093ce57c: add x8, x19, x8
+ 0xfffffff0093ce580: ldr x0, [x8]
  ... (24 changed ops total, truncated)
```
##### `0xfffffff009396090` → `0xfffffff0093d00b8` (498 → 498 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffff00939611c: lsr x13, x9, #14
- 0xfffffff009396120: add x10, x8, #0x8e8
+ 0xfffffff0093d0148: add x10, x8, #0x8f8
  0xfffffff009396128: stp x9, x10, [x29, #-0x90]
- 0xfffffff00939612c: add x9, x8, #0x8c8
- 0xfffffff009396130: add x8, x8, #0x8d8
+ 0xfffffff0093d0154: add x9, x8, #0x8d8
+ 0xfffffff0093d0158: add x8, x8, #0x8e8
  0xfffffff009396134: stp x8, x9, [x29, #-0xa0]
- 0xfffffff009396138: mov w8, #0x1908
+ 0xfffffff0093d0160: mov w8, #0x1918
  0xfffffff009396140: add x23, x21, #0x20
- 0xfffffff009396144: mov w8, #0x1928
+ 0xfffffff0093d016c: mov w8, #0x1938
  0xfffffff00939614c: add x28, x21, #0x30
- 0xfffffff009396150: mov w8, #0x1890
+ 0xfffffff0093d0178: mov w8, #0x18a0
  0xfffffff009396154: add x8, x19, x8
- 0xfffffff009396158: mov w9, #0x1848
+ 0xfffffff0093d0180: mov w9, #0x1858
  0xfffffff00939616c: str w9, [sp, #0x94]
- 0xfffffff009396170: mov w9, #0x1850
+ 0xfffffff0093d0198: mov w9, #0x1860
  0xfffffff009396178: str x9, [sp, #0x78]
- 0xfffffff00939617c: mov w9, #0x1858
+ 0xfffffff0093d01a4: mov w9, #0x1868
  0xfffffff009396184: str x9, [sp, #0x80]
- 0xfffffff009396188: mov w9, #0x1810
+ 0xfffffff0093d01b0: mov w9, #0x1820
  0xfffffff0093961b4: tst w12, #0x8
- 0xfffffff0093961b8: mov w9, #0x1830
+ 0xfffffff0093d01e0: mov w9, #0x1840
+ 0xfffffff0093d01e4: mov w10, #0x1838
+ 0xfffffff0093d01e8: csel x9, x10, x9, eq
+ 0xfffffff0093d01ec: tst w12, #0xc
+ 0xfffffff0093d01f0: mov w10, #0x1830
+ 0xfffffff0093d01f4: csel x9, x10, x9, eq
+ 0xfffffff0093d01f8: tst w12, #0xe
  0xfffffff0093961c0: csel x9, x10, x9, eq
- 0xfffffff0093961c4: tst w12, #0xc
- 0xfffffff0093961c8: mov w10, #0x1820
- 0xfffffff0093961cc: csel x9, x10, x9, eq
- 0xfffffff0093961d0: tst w12, #0xe
- 0xfffffff0093961d4: mov w10, #0x1818
- 0xfffffff0093961d8: csel x9, x10, x9, eq
  ... (23 changed ops total, truncated)
```
##### `0xfffffff009391ab0` → `0xfffffff0093cba58` (256 → 272 instrs — refs: '_prepareForPowerDown', 'AppleT8110DART', '(%s) %s::%s: TLIMITs clamped. Client reset required!\n')
```diff
  0xfffffff009391ae8: bl 0xfffffff00939d3a0
- 0xfffffff009391aec: tbz w0, #0x0, 0xfffffff009391e3c
+ 0xfffffff0093cba94: tbz w0, #0x0, 0xfffffff0093cbe24
  0xfffffff009391af0: ldrb w8, [x19, #0xc60]
- 0xfffffff009391af4: tbz w8, #0x0, 0xfffffff009391e48
+ 0xfffffff0093cba9c: tbz w8, #0x0, 0xfffffff0093cbe30
  0xfffffff009391b00: ldrb w8, [x19, #0xc67]
- 0xfffffff009391b04: tbnz w8, #0x0, 0xfffffff009391e54
+ 0xfffffff0093cbaac: tbnz w8, #0x0, 0xfffffff0093cbe3c
  0xfffffff009391b2c: bl 0xfffffff00939d4a0
- 0xfffffff009391b30: cbnz w0, 0xfffffff009391e9c
+ 0xfffffff0093cbad8: cbnz w0, 0xfffffff0093cbe84
  0xfffffff009391bd4: cmp x24, #0x4
- 0xfffffff009391bd8: b.hs 0xfffffff009391e0c
+ 0xfffffff0093cbb80: b.hs 0xfffffff0093cbdf4
  0xfffffff009391c00: cmp x24, #0x2
- 0xfffffff009391c04: b.hs 0xfffffff009391e00
+ 0xfffffff0093cbbac: b.hs 0xfffffff0093cbde8
  0xfffffff009391c3c: b 0xfffffff009391c58
- 0xfffffff009391c40: cbnz x24, 0xfffffff009391e18
+ 0xfffffff0093cbbe8: cbnz x24, 0xfffffff0093cbe00
  0xfffffff009391d20: ldr x8, [x19, #0xc30]
- 0xfffffff009391d24: mov w9, #0xd35
- 0xfffffff009391d28: b 0xfffffff009391ea4
+ 0xfffffff0093cbccc: mov w9, #0xd46
+ 0xfffffff0093cbcd0: b 0xfffffff0093cbe8c
  0xfffffff009391d30: cmp w21, w8
- 0xfffffff009391d34: b.hs 0xfffffff009391e6c
+ 0xfffffff0093cbcdc: b.hs 0xfffffff0093cbe54
  0xfffffff009391d38: ldrb w8, [x19, #0xc69]
- 0xfffffff009391d3c: tbnz w8, #0x0, 0xfffffff009391dcc
+ 0xfffffff0093cbce4: tbnz w8, #0x0, 0xfffffff0093cbdb4
  0xfffffff009391d48: adrp x8, 0xfffffff00af32000
- 0xfffffff009391d4c: ldr x0, [x8, #0xbf8]
+ 0xfffffff0093cbcf4: add x8, x8, #0x778
+ 0xfffffff0093cbcf8: b 0xfffffff0093cbd14
+ 0xfffffff0093cbcfc: mov w8, #0x16a0
+ 0xfffffff0093cbd00: add x8, x19, x8
+ 0xfffffff0093cbd04: ldrb w8, [x8]
+ 0xfffffff0093cbd08: tbz w8, #0x0, 0xfffffff0093cbd1c
+ 0xfffffff0093cbd0c: mov w8, #0x16a8
+ 0xfffffff0093cbd10: add x8, x19, x8
+ 0xfffffff0093cbd14: ldr x0, [x8]
  ... (20 changed ops total, truncated)
```
##### `0xfffffff00938d528` → `0xfffffff0093c72e8` (662 → 664 instrs — refs: 'start', 'AppleT8110DART', '(%s) %s::%s: Full state capture log option ignored -- requir')
```diff
  0xfffffff00938d5c0: blraa x8, x17
- 0xfffffff00938d5c4: tbz w0, #0x0, 0xfffffff00938df10
+ 0xfffffff0093c7384: tbz w0, #0x0, 0xfffffff0093c7cd8
  0xfffffff00938d654: str x0, [x19, #0xc28]
- 0xfffffff00938d658: cbz x0, 0xfffffff00938df1c
+ 0xfffffff0093c7418: cbz x0, 0xfffffff0093c7ce4
  0xfffffff00938d6a4: bl 0xfffffff00939d350
- 0xfffffff00938d6a8: cbz x0, 0xfffffff00938df28
+ 0xfffffff0093c7468: cbz x0, 0xfffffff0093c7cf0
  0xfffffff00938d6cc: cmp w0, #0x4
- 0xfffffff00938d6d0: b.ne 0xfffffff00938df34
+ 0xfffffff0093c7490: b.ne 0xfffffff0093c7cfc
  0xfffffff00938d744: bl 0xfffffff00939d350
- 0xfffffff00938d748: cbz x0, 0xfffffff00938df40
+ 0xfffffff0093c7508: cbz x0, 0xfffffff0093c7d08
  0xfffffff00938d778: ccmp w9, #0x0, #0x0, ls
- 0xfffffff00938d77c: b.ne 0xfffffff00938df4c
+ 0xfffffff0093c753c: b.ne 0xfffffff0093c7d14
  0xfffffff00938d814: cmp w16, w14
- 0xfffffff00938d818: b.ne 0xfffffff00938ded0
- 0xfffffff00938d81c: ldr w16, [x19, #0x17b0]
+ 0xfffffff0093c75d8: b.ne 0xfffffff0093c7c98
+ 0xfffffff0093c75dc: ldr w16, [x19, #0x17c0]
  0xfffffff00938d820: cmp w16, #0x2
- 0xfffffff00938d824: b.hs 0xfffffff00938deb8
+ 0xfffffff0093c75e4: b.hs 0xfffffff0093c7c80
  0xfffffff00938d828: add w3, w16, #0x1
- 0xfffffff00938d82c: str w3, [x19, #0x17b0]
+ 0xfffffff0093c75ec: str w3, [x19, #0x17c0]
  0xfffffff00938d85c: cmp w16, w1
- 0xfffffff00938d860: b.ne 0xfffffff00938ded0
- 0xfffffff00938d864: ldr w16, [x19, #0x16a4]
+ 0xfffffff0093c7620: b.ne 0xfffffff0093c7c98
+ 0xfffffff0093c7624: ldr w16, [x19, #0x16b0]
  0xfffffff00938d868: cmp w16, #0x4
- 0xfffffff00938d86c: b.hs 0xfffffff00938dea0
+ 0xfffffff0093c762c: b.hs 0xfffffff0093c7c68
  0xfffffff00938d870: add w3, w16, #0x1
- 0xfffffff00938d874: str w3, [x19, #0x16a4]
+ 0xfffffff0093c7634: str w3, [x19, #0x16b0]
  ... (14 changed ops total, truncated)
```
##### `0xfffffff00938df80` → `0xfffffff0093c7d48` (1094 → 1094 instrs — refs: 'sids', 'bypass', 'bypass-address')
```diff
  0xfffffff00938e6e8: cbz x0, 0xfffffff00938e6f4
- 0xfffffff00938e6ec: ldr w8, [x19, #0x16a4]
+ 0xfffffff0093c84b4: ldr w8, [x19, #0x16b0]
  0xfffffff00938e7d0: ldr w8, [x19, #0x14d8]
- 0xfffffff00938e7d4: ldr w9, [x19, #0x16a4]
+ 0xfffffff0093c859c: ldr w9, [x19, #0x16b0]
  0xfffffff00938e7d8: add w8, w9, w8
- 0xfffffff00938e7dc: ldr w9, [x19, #0x1728]
- 0xfffffff00938e7e0: ldr w10, [x19, #0x17b0]
+ 0xfffffff0093c85a4: ldr w9, [x19, #0x1738]
+ 0xfffffff0093c85a8: ldr w10, [x19, #0x17c0]
  0xfffffff00938e7e8: add w8, w8, w9
- 0xfffffff00938e7ec: ldr w9, [x19, #0x17b4]
- 0xfffffff00938e7f0: ldr w10, [x19, #0x17b8]
+ 0xfffffff0093c85b4: ldr w9, [x19, #0x17c4]
+ 0xfffffff0093c85b8: ldr w10, [x19, #0x17c8]
  0xfffffff00938ec40: bl 0xfffffff00939d400
- 0xfffffff00938ec44: str x0, [x19, #0x17f0]
+ 0xfffffff0093c8a0c: str x0, [x19, #0x1800]
  0xfffffff00938ec54: bl 0xfffffff00939d400
- 0xfffffff00938ec58: str x0, [x19, #0x17f8]
+ 0xfffffff0093c8a20: str x0, [x19, #0x1808]
  0xfffffff00938ec68: bl 0xfffffff00939d400
- 0xfffffff00938ec6c: str x0, [x19, #0x1800]
+ 0xfffffff0093c8a34: str x0, [x19, #0x1810]
  0xfffffff00938ec7c: bl 0xfffffff00939d400
- 0xfffffff00938ec80: str x0, [x19, #0x1808]
+ 0xfffffff0093c8a48: str x0, [x19, #0x1818]
  0xfffffff00938ec90: bl 0xfffffff00939d400
- 0xfffffff00938ec94: str x0, [x19, #0x1810]
+ 0xfffffff0093c8a5c: str x0, [x19, #0x1820]
  0xfffffff00938eca4: bl 0xfffffff00939d400
- 0xfffffff00938eca8: str x0, [x19, #0x1818]
+ 0xfffffff0093c8a70: str x0, [x19, #0x1828]
  0xfffffff00938ecb8: bl 0xfffffff00939d400
- 0xfffffff00938ecbc: str x0, [x19, #0x1820]
+ 0xfffffff0093c8a84: str x0, [x19, #0x1830]
  0xfffffff00938eccc: bl 0xfffffff00939d400
- 0xfffffff00938ecd0: str x0, [x19, #0x1828]
+ 0xfffffff0093c8a98: str x0, [x19, #0x1838]
  ... (14 changed ops total, truncated)
```
##### `0xfffffff00938f098` → `0xfffffff0093c8e60` (1457 → 1457 instrs — refs: 'protection-granularity', 'vm-size', 'vm-base')
```diff
  0xfffffff00938f3b4: ldr x8, [x19, #0xc30]
- 0xfffffff00938f3b8: mov w9, #0xe3d
+ 0xfffffff0093c9180: mov w9, #0xe4a
  0xfffffff00938f738: ldr x8, [x19, #0xc30]
- 0xfffffff00938f73c: mov w9, #0xeb8
+ 0xfffffff0093c9504: mov w9, #0xec5
  0xfffffff00938fb3c: ldr x8, [x19, #0xc30]
- 0xfffffff00938fb40: mov w9, #0xf1d
+ 0xfffffff0093c9908: mov w9, #0xf2a
  0xfffffff00938fbec: ldr x8, [x19, #0xc30]
- 0xfffffff00938fbf0: mov w9, #0xf26
+ 0xfffffff0093c99b8: mov w9, #0xf33
  0xfffffff00938fc98: ldr x8, [x19, #0xc30]
- 0xfffffff00938fc9c: mov w9, #0xf2d
+ 0xfffffff0093c9a64: mov w9, #0xf3a
  0xfffffff009390424: ldp x13, x12, [x12]
- 0xfffffff009390428: mov w14, #0x103e
+ 0xfffffff0093ca1f0: mov w14, #0x104b
  0xfffffff009390454: ldr x8, [x19, #0xc30]
- 0xfffffff009390458: mov w9, #0xfc2
+ 0xfffffff0093ca220: mov w9, #0xfcf
  0xfffffff009390468: ldr x8, [x19, #0xc30]
- 0xfffffff00939046c: mov w9, #0xfa3
+ 0xfffffff0093ca234: mov w9, #0xfb0
  0xfffffff009390474: ldr x8, [x19, #0xc30]
- 0xfffffff009390478: mov w9, #0xf0a
+ 0xfffffff0093ca240: mov w9, #0xf17
  0xfffffff009390480: ldr x8, [x19, #0xc30]
- 0xfffffff009390484: mov w9, #0xf3f
+ 0xfffffff0093ca24c: mov w9, #0xf4c
  0xfffffff00939048c: ldr x8, [x19, #0xc30]
- 0xfffffff009390490: mov w9, #0xfe7
+ 0xfffffff0093ca258: mov w9, #0xff4
  0xfffffff009390498: ldr x8, [x19, #0xc30]
- 0xfffffff00939049c: mov w9, #0x102f
+ 0xfffffff0093ca264: mov w9, #0x103c
  0xfffffff0093904a4: ldr x8, [x19, #0xc30]
- 0xfffffff0093904a8: mov w9, #0xfde
+ 0xfffffff0093ca270: mov w9, #0xfeb
  0xfffffff0093904b8: cbnz w9, 0xfffffff00939052c
- 0xfffffff0093904bc: mov w9, #0xf47
+ 0xfffffff0093ca284: mov w9, #0xf54
  ... (14 changed ops total, truncated)
```
##### `0xfffffff009390be8` → `0xfffffff0093ca9b0` (633 → 633 instrs — refs: 'dual-vc-llt-workaround-%d', 'filter-data-instance-%d', 'dapf-instance-%d')
```diff
  0xfffffff009390c5c: mov x8, #0x0
- 0xfffffff009390c60: mov w9, #0x1730
+ 0xfffffff0093caa28: mov w9, #0x1740
  0xfffffff009390cf8: mov x21, x0
- 0xfffffff009390cfc: ldr w8, [x19, #0x1728]
+ 0xfffffff0093caac4: ldr w8, [x19, #0x1738]
  0xfffffff009390f2c: bl 0xfffffff00939d400
- 0xfffffff009390f30: mov w8, #0x1730
+ 0xfffffff0093cacf8: mov w8, #0x1740
  0xfffffff009391440: ldr x8, [x19, #0xc30]
- 0xfffffff009391444: mov w9, #0x12a7
+ 0xfffffff0093cb20c: mov w9, #0x12b4
  0xfffffff009391468: ldp x10, x11, [x11]
- 0xfffffff00939146c: mov w12, #0x12d3
+ 0xfffffff0093cb234: mov w12, #0x12e0
  0xfffffff009391494: ldp x11, x10, [x13, #0x8]
- 0xfffffff009391498: mov w12, #0x1358
+ 0xfffffff0093cb260: mov w12, #0x1365
  0xfffffff0093914c0: ldr x8, [x19, #0xc30]
- 0xfffffff0093914c4: mov w9, #0x1319
+ 0xfffffff0093cb28c: mov w9, #0x1326
  0xfffffff0093914cc: ldr x8, [x19, #0xc30]
- 0xfffffff0093914d0: mov w9, #0x134c
+ 0xfffffff0093cb298: mov w9, #0x1359
  0xfffffff0093914d8: ldr x8, [x19, #0xc30]
- 0xfffffff0093914dc: mov w9, #0x1348
+ 0xfffffff0093cb2a4: mov w9, #0x1355
  0xfffffff0093914e4: ldr x8, [x19, #0xc30]
- 0xfffffff0093914e8: mov w9, #0x1353
+ 0xfffffff0093cb2b0: mov w9, #0x1360
  0xfffffff009391508: ldr x8, [x19, #0xc30]
- 0xfffffff00939150c: mov w9, #0x12a3
+ 0xfffffff0093cb2d4: mov w9, #0x12b0
  0xfffffff009391514: ldr x8, [x19, #0xc30]
- 0xfffffff009391518: mov w9, #0x12dc
+ 0xfffffff0093cb2e0: mov w9, #0x12e9
  0xfffffff009391540: ldr x8, [x19, #0xc30]
- 0xfffffff009391544: mov w9, #0x12b0
+ 0xfffffff0093cb30c: mov w9, #0x12bd
  0xfffffff00939154c: ldr x8, [x19, #0xc30]
- 0xfffffff009391550: mov w9, #0x12ea
+ 0xfffffff0093cb318: mov w9, #0x12f7
  ... (14 changed ops total, truncated)
```
##### `0xfffffff00939552c` → `0xfffffff0093cf554` (416 → 416 instrs — refs: 'SMMU', 'DART', ' after shutdown')
```diff
  0xfffffff0093956d8: mov w9, #0x4000
- 0xfffffff0093956dc: mov w10, #0x1890
+ 0xfffffff0093cf704: mov w10, #0x18a0
  0xfffffff009395710: mov w9, #0x1
- 0xfffffff009395714: mov w10, #0x1818
+ 0xfffffff0093cf73c: mov w10, #0x1828
  0xfffffff009395734: mov w9, #0x2
- 0xfffffff009395738: mov w10, #0x1820
+ 0xfffffff0093cf760: mov w10, #0x1830
  0xfffffff009395758: mov w9, #0x4
- 0xfffffff00939575c: mov w10, #0x1828
+ 0xfffffff0093cf784: mov w10, #0x1838
  0xfffffff00939577c: mov w8, #0x1
- 0xfffffff009395780: mov w10, #0x1830
+ 0xfffffff0093cf7a8: mov w10, #0x1840
  0xfffffff009395864: mov w8, #0x1
- 0xfffffff009395868: mov w10, #0x1838
+ 0xfffffff0093cf890: mov w10, #0x1848
  0xfffffff009395884: ldrsw x16, [x17, x16, lsl #2]
- 0xfffffff009395888: adr x17, 0xfffffff009395888
+ 0xfffffff0093cf8b0: adr x17, 0xfffffff0093cf8b0
  0xfffffff009395898: mov w9, #0x20
- 0xfffffff00939589c: mov w10, #0x1840
+ 0xfffffff0093cf8c4: mov w10, #0x1850
  0xfffffff0093958b0: mov w9, #0x2000
- 0xfffffff0093958b4: mov w10, #0x1888
+ 0xfffffff0093cf8dc: mov w10, #0x1898
  0xfffffff0093958c8: mov w9, #0x800
- 0xfffffff0093958cc: mov w10, #0x1878
+ 0xfffffff0093cf8f4: mov w10, #0x1888
  0xfffffff0093958f4: mov w9, #0x100000
- 0xfffffff0093958f8: mov w10, #0x18a8
+ 0xfffffff0093cf920: mov w10, #0x18b8
  0xfffffff00939590c: mov w9, #0x1000
- 0xfffffff009395910: mov w10, #0x1880
+ 0xfffffff0093cf938: mov w10, #0x1890
  0xfffffff009395928: mov w9, #0x400
- 0xfffffff00939592c: mov w10, #0x1870
+ 0xfffffff0093cf954: mov w10, #0x1880
  0xfffffff009395944: mov w9, #0x80
- 0xfffffff009395948: mov w10, #0x1858
+ 0xfffffff0093cf970: mov w10, #0x1868
  ... (14 changed ops total, truncated)
```
##### `0xfffffff00939af88` → `0xfffffff0093d4fb0` (230 → 230 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed', '/AppleT8110DART.cpp')
```diff
  0xfffffff00939af98: add x29, sp, #0x20
- 0xfffffff00939af9c: mov w8, #0x1730
+ 0xfffffff0093d4fc4: mov w8, #0x1740
  0xfffffff00939b044: mov w14, #0x70
- 0xfffffff00939b048: ldr w16, [x0, #0x1728]
+ 0xfffffff0093d5070: ldr w16, [x0, #0x1738]
  0xfffffff00939b0a8: mov x3, x9
- 0xfffffff00939b0ac: ldr w16, [x0, #0x1728]
+ 0xfffffff0093d50d4: ldr w16, [x0, #0x1738]
  0xfffffff00939b108: mov x3, x9
- 0xfffffff00939b10c: ldr w16, [x0, #0x1728]
+ 0xfffffff0093d5134: ldr w16, [x0, #0x1738]
  0xfffffff00939b168: mov x3, x9
- 0xfffffff00939b16c: ldr w16, [x0, #0x1728]
+ 0xfffffff0093d5194: ldr w16, [x0, #0x1738]
  0xfffffff00939b1c8: mov x3, x9
- 0xfffffff00939b1cc: ldr w16, [x0, #0x1728]
+ 0xfffffff0093d51f4: ldr w16, [x0, #0x1738]
  0xfffffff00939b234: orr x4, x15, x14, lsl #4
- 0xfffffff00939b238: ldr w16, [x0, #0x1728]
+ 0xfffffff0093d5260: ldr w16, [x0, #0x1738]
  0xfffffff00939b2a0: ldr x8, [x0, #0xc30]
- 0xfffffff00939b2a4: mov w9, #0x4f0
+ 0xfffffff0093d52cc: mov w9, #0x4f3
  0xfffffff00939b2c4: ldr x8, [x0, #0xc30]
- 0xfffffff00939b2c8: mov w9, #0x4e9
+ 0xfffffff0093d52f0: mov w9, #0x4ec
  0xfffffff00939b2d0: ldr x8, [x0, #0xc30]
- 0xfffffff00939b2d4: mov w9, #0x4ea
+ 0xfffffff0093d52fc: mov w9, #0x4ed
  0xfffffff00939b2dc: ldr x8, [x0, #0xc30]
- 0xfffffff00939b2e0: mov w9, #0x4eb
+ 0xfffffff0093d5308: mov w9, #0x4ee
  0xfffffff00939b2e8: ldr x8, [x0, #0xc30]
- 0xfffffff00939b2ec: mov w9, #0x4ec
+ 0xfffffff0093d5314: mov w9, #0x4ef
  0xfffffff00939b2f4: ldr x8, [x0, #0xc30]
- 0xfffffff00939b2f8: mov w9, #0x4ed
+ 0xfffffff0093d5320: mov w9, #0x4f0
  0xfffffff00939b300: ldr x8, [x0, #0xc30]
- 0xfffffff00939b304: mov w9, #0x13f2
+ 0xfffffff0093d532c: mov w9, #0x13ff
  ... (14 changed ops total, truncated)
```
##### `0xfffffff009398218` → `0xfffffff0093d2240` (178 → 178 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed', '/AppleT8110DART.cpp')
```diff
  0xfffffff009398258: stp q0, q0, [sp, #0x20]
- 0xfffffff00939825c: ldr w8, [x0, #0x16a4]
+ 0xfffffff0093d2284: ldr w8, [x0, #0x16b0]
  0xfffffff009398264: mov x9, #0x0
- 0xfffffff009398268: mov w10, #0x16a8
+ 0xfffffff0093d2290: mov w10, #0x16b8
  0xfffffff0093982b8: mov x20, #0x0
- 0xfffffff0093982bc: mov w8, #0x16a8
+ 0xfffffff0093d22e4: mov w8, #0x16b8
  0xfffffff0093982e4: cbnz w0, 0xfffffff0093984c8
- 0xfffffff0093982e8: ldr w8, [x19, #0x16a4]
+ 0xfffffff0093d2310: ldr w8, [x19, #0x16b0]
  0xfffffff009398420: str x8, [x9, #0x8]
- 0xfffffff009398424: ldr w8, [x19, #0x16a4]
+ 0xfffffff0093d244c: ldr w8, [x19, #0x16b0]
  0xfffffff009398480: ldr x8, [x19, #0xc30]
- 0xfffffff009398484: mov w9, #0x4b9
+ 0xfffffff0093d24ac: mov w9, #0x4bc
  0xfffffff00939848c: ldr x8, [x19, #0xc30]
- 0xfffffff009398490: mov w9, #0x4b8
+ 0xfffffff0093d24b8: mov w9, #0x4bb
  0xfffffff009398498: ldr x8, [x19, #0xc30]
- 0xfffffff00939849c: mov w9, #0x4b7
+ 0xfffffff0093d24c4: mov w9, #0x4ba
  0xfffffff0093984a4: ldr x8, [x19, #0xc30]
- 0xfffffff0093984a8: mov w9, #0x4b6
+ 0xfffffff0093d24d0: mov w9, #0x4b9
  0xfffffff0093984c8: ldr x8, [x19, #0xc30]
- 0xfffffff0093984cc: mov w9, #0x14a6
+ 0xfffffff0093d24f4: mov w9, #0x14b3
```
##### `0xfffffff0093915cc` → `0xfffffff0093cb394` (132 → 132 instrs — refs: 'clock-protection-slice-index', 'dart-ungang-shared-ps', '/AppleT8110DART.cpp')
```diff
  0xfffffff0093915e8: movi.2d v0, #0000000000000000
+ 0xfffffff0093cb3b4: str q0, [x0, #0x17f0]
  0xfffffff0093915f0: str q0, [x0, #0x17d0]
- 0xfffffff0093915f4: str q0, [x0, #0x17c0]
  0xfffffff009391604: mov x19, x0
- 0xfffffff009391608: ldr w8, [x0, #0x17b0]
+ 0xfffffff0093cb3d0: ldr w8, [x0, #0x17c0]
  0xfffffff00939167c: ldr w9, [x19, #0x14d8]
- 0xfffffff009391680: ldr w10, [x19, #0x17b0]
+ 0xfffffff0093cb448: ldr w10, [x19, #0x17c0]
  0xfffffff0093916ac: blraa x8, x16
- 0xfffffff0093916b0: ldr w14, [x19, #0x17b0]
+ 0xfffffff0093cb478: ldr w14, [x19, #0x17c0]
  0xfffffff00939172c: b.ne 0xfffffff0093916f8
- 0xfffffff009391730: ldr w14, [x19, #0x17b0]
+ 0xfffffff0093cb4f8: ldr w14, [x19, #0x17c0]
  0xfffffff0093917a4: ldr x8, [x19, #0xc30]
- 0xfffffff0093917a8: mov w9, #0x14e7
+ 0xfffffff0093cb570: mov w9, #0x14f4
  0xfffffff0093917d0: ldr x8, [x19, #0xc30]
- 0xfffffff0093917d4: mov w9, #0x14dd
+ 0xfffffff0093cb59c: mov w9, #0x14ea
```
##### `0xfffffff00939357c` → `0xfffffff0093cd564` (177 → 177 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffff0093937a0: ldr x8, [x19, #0xc30]
- 0xfffffff0093937a4: mov w9, #0x3d1
+ 0xfffffff0093cd78c: mov w9, #0x3e6
  0xfffffff0093937ac: ldr x8, [x19, #0xc30]
- 0xfffffff0093937b0: mov w9, #0x3cc
+ 0xfffffff0093cd798: mov w9, #0x3e1
  0xfffffff0093937b8: ldr x8, [x19, #0xc30]
- 0xfffffff0093937bc: mov w9, #0x3d0
+ 0xfffffff0093cd7a4: mov w9, #0x3e5
  0xfffffff0093937c4: ldr x8, [x19, #0xc30]
- 0xfffffff0093937c8: mov w9, #0x3d5
+ 0xfffffff0093cd7b0: mov w9, #0x3ea
  0xfffffff0093937e0: ldr x8, [x19, #0xc30]
- 0xfffffff0093937e4: mov w9, #0x3fa
+ 0xfffffff0093cd7cc: mov w9, #0x40f
  0xfffffff009393804: ldr x8, [x19, #0xc30]
- 0xfffffff009393808: mov w9, #0x3ff
+ 0xfffffff0093cd7f0: mov w9, #0x414
  0xfffffff009393828: ldr x8, [x19, #0xc30]
- 0xfffffff00939382c: mov w9, #0x3ef
+ 0xfffffff0093cd814: mov w9, #0x404
  0xfffffff009393834: ldr x8, [x19, #0xc30]
- 0xfffffff009393838: mov w9, #0x3f3
+ 0xfffffff0093cd820: mov w9, #0x408
```
##### `0xfffffff009396ffc` → `0xfffffff0093d1024` (340 → 340 instrs — refs: 'AppleT8110DART.cpp', 'no ', '"%s (%p): Secondary exception DART instance %u %sSID %d" @%s')
```diff
  0xfffffff009397158: ldr x8, [x19, #0xc30]
- 0xfffffff00939715c: mov w9, #0xade
+ 0xfffffff0093d1184: mov w9, #0xaf3
  0xfffffff009397444: ldr x8, [x19, #0xc30]
- 0xfffffff009397448: mov w9, #0xabc
+ 0xfffffff0093d1470: mov w9, #0xad1
  0xfffffff009397450: ldr x8, [x19, #0xc30]
- 0xfffffff009397454: mov w9, #0xabd
+ 0xfffffff0093d147c: mov w9, #0xad2
  0xfffffff00939745c: ldr x8, [x19, #0xc30]
- 0xfffffff009397460: mov w9, #0xabe
+ 0xfffffff0093d1488: mov w9, #0xad3
  0xfffffff009397468: ldr x8, [x19, #0xc30]
- 0xfffffff00939746c: mov w9, #0xabf
+ 0xfffffff0093d1494: mov w9, #0xad4
  0xfffffff009397490: ldr x8, [x19, #0xc30]
- 0xfffffff009397494: mov w9, #0xae1
+ 0xfffffff0093d14bc: mov w9, #0xaf6
  0xfffffff0093974b4: ldr x8, [x19, #0xc30]
- 0xfffffff0093974b8: mov w9, #0xb02
+ 0xfffffff0093d14e0: mov w9, #0xb17
  0xfffffff00939750c: ldr x8, [x28]
- 0xfffffff009397510: mov w9, #0xb2c
+ 0xfffffff0093d1538: mov w9, #0xb41
```
##### `0xfffffff009392e7c` → `0xfffffff0093cce64` (159 → 159 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff009392f94: b.lo 0xfffffff009392f7c
- 0xfffffff009392f98: ldr w8, [x19, #0x16a4]
+ 0xfffffff0093ccf80: ldr w8, [x19, #0x16b0]
  0xfffffff009392fb0: add w20, w20, #0x1
- 0xfffffff009392fb4: ldr w8, [x19, #0x16a4]
+ 0xfffffff0093ccf9c: ldr w8, [x19, #0x16b0]
  0xfffffff009392fbc: b.lo 0xfffffff009392fa4
- 0xfffffff009392fc0: ldr w8, [x19, #0x1728]
+ 0xfffffff0093ccfa8: ldr w8, [x19, #0x1738]
  0xfffffff009392fd8: add w20, w20, #0x1
- 0xfffffff009392fdc: ldr w8, [x19, #0x1728]
+ 0xfffffff0093ccfc4: ldr w8, [x19, #0x1738]
  0xfffffff0093930c8: ldr x8, [x19, #0xc30]
- 0xfffffff0093930cc: mov w9, #0xcaf
+ 0xfffffff0093cd0b4: mov w9, #0xcc4
  0xfffffff0093930ec: ldr x8, [x19, #0xc30]
- 0xfffffff0093930f0: mov w9, #0xc98
+ 0xfffffff0093cd0d8: mov w9, #0xcad
```
##### `0xfffffff009393840` → `0xfffffff0093cd828` (189 → 189 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffff009393a3c: ldr x8, [x19, #0xc30]
- 0xfffffff009393a40: mov w9, #0x40e
+ 0xfffffff0093cda28: mov w9, #0x423
  0xfffffff009393a70: ldr x8, [x19, #0xc30]
- 0xfffffff009393a74: mov w9, #0x439
+ 0xfffffff0093cda5c: mov w9, #0x44e
  0xfffffff009393a98: ldr x8, [x19, #0xc30]
- 0xfffffff009393a9c: mov w9, #0x45d
+ 0xfffffff0093cda84: mov w9, #0x472
  0xfffffff009393abc: ldr x8, [x19, #0xc30]
- 0xfffffff009393ac0: mov w9, #0x424
+ 0xfffffff0093cdaa8: mov w9, #0x439
  0xfffffff009393af0: ldr x8, [x19, #0xc30]
- 0xfffffff009393af4: mov w9, #0x434
+ 0xfffffff0093cdadc: mov w9, #0x449
  0xfffffff009393b04: add x9, x9, #0xb91
- 0xfffffff009393b08: mov w10, #0x445
+ 0xfffffff0093cdaf0: mov w10, #0x45a
```
##### `0xfffffff0093946b8` → `0xfffffff0093ce6e0` (216 → 216 instrs — refs: 'AppleT8110DART.cpp', '"%s (%p): Segment table changed: md %p page %#x segmentRefs[', '/AppleT8110DART.cpp')
```diff
  0xfffffff009394944: ldr x8, [x19, #0xc30]
- 0xfffffff009394948: mov w9, #0x62d
+ 0xfffffff0093ce970: mov w9, #0x642
  0xfffffff009394950: ldr x8, [x19, #0xc30]
- 0xfffffff009394954: mov w9, #0x667
+ 0xfffffff0093ce97c: mov w9, #0x67c
  0xfffffff00939495c: ldr x8, [x19, #0xc30]
- 0xfffffff009394960: mov w9, #0x62f
+ 0xfffffff0093ce988: mov w9, #0x644
  0xfffffff009394984: ldr x9, [x12]
- 0xfffffff009394988: mov w11, #0x673
+ 0xfffffff0093ce9b0: mov w11, #0x688
  0xfffffff0093949b8: ldr x8, [x19, #0xc30]
- 0xfffffff0093949bc: mov w9, #0x655
+ 0xfffffff0093ce9e4: mov w9, #0x66a
  0xfffffff0093949e8: ldr x10, [x11]
- 0xfffffff0093949ec: mov w12, #0x65b
+ 0xfffffff0093cea14: mov w12, #0x670
```
##### `0xfffffff009390a58` → `0xfffffff0093ca820` (100 → 100 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff009390a98: mov x8, #0x0
- 0xfffffff009390a9c: mov w9, #0x16a8
+ 0xfffffff0093ca864: mov w9, #0x16b8
  0xfffffff009390ad8: bl 0xfffffff00939d400
- 0xfffffff009390adc: mov w8, #0x16a8
+ 0xfffffff0093ca8a4: mov w8, #0x16b8
  0xfffffff009390bac: ldr x8, [x20, #0xc30]
- 0xfffffff009390bb0: mov w9, #0x142e
+ 0xfffffff0093ca978: mov w9, #0x143b
  0xfffffff009390bd0: ldr x8, [x20, #0xc30]
- 0xfffffff009390bd4: mov w9, #0x142a
+ 0xfffffff0093ca99c: mov w9, #0x1437
  0xfffffff009390bdc: ldr x8, [x20, #0xc30]
- 0xfffffff009390be0: mov w9, #0x1435
+ 0xfffffff0093ca9a8: mov w9, #0x1442
```
##### `0xfffffff0093928d0` → `0xfffffff0093cc8b8` (109 → 109 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffff009392a14: ldr x8, [x19, #0xc30]
- 0xfffffff009392a18: mov w9, #0x270
+ 0xfffffff0093cca00: mov w9, #0x285
  0xfffffff009392a20: ldr x8, [x19, #0xc30]
- 0xfffffff009392a24: mov w9, #0x279
+ 0xfffffff0093cca0c: mov w9, #0x28e
  0xfffffff009392a2c: ldr x8, [x19, #0xc30]
- 0xfffffff009392a30: mov w9, #0x27a
+ 0xfffffff0093cca18: mov w9, #0x28f
  0xfffffff009392a38: ldr x8, [x19, #0xc30]
- 0xfffffff009392a3c: mov w9, #0x27b
+ 0xfffffff0093cca24: mov w9, #0x290
  0xfffffff009392a5c: ldr x8, [x19, #0xc30]
- 0xfffffff009392a60: mov w9, #0x26c
+ 0xfffffff0093cca48: mov w9, #0x281
```
##### `0xfffffff0093932d8` → `0xfffffff0093cd2c0` (144 → 144 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffff00939349c: ldr x8, [x19, #0xc30]
- 0xfffffff0093934a0: mov w9, #0x391
+ 0xfffffff0093cd488: mov w9, #0x3a6
  0xfffffff0093934b8: ldr x8, [x19, #0xc30]
- 0xfffffff0093934bc: mov w9, #0x3b6
+ 0xfffffff0093cd4a4: mov w9, #0x3cb
  0xfffffff0093934dc: ldr x8, [x19, #0xc30]
- 0xfffffff0093934e0: mov w9, #0x3bb
+ 0xfffffff0093cd4c8: mov w9, #0x3d0
  0xfffffff009393500: ldr x8, [x19, #0xc30]
- 0xfffffff009393504: mov w9, #0x3ab
+ 0xfffffff0093cd4ec: mov w9, #0x3c0
  0xfffffff00939350c: ldr x8, [x19, #0xc30]
- 0xfffffff009393510: mov w9, #0x3af
+ 0xfffffff0093cd4f8: mov w9, #0x3c4
```
##### `0xfffffff009397a0c` → `0xfffffff0093d1a34` (51 → 51 instrs)
```diff
  0xfffffff009397a48: b.lo 0xfffffff009397a30
- 0xfffffff009397a4c: ldr w8, [x19, #0x16a4]
+ 0xfffffff0093d1a74: ldr w8, [x19, #0x16b0]
  0xfffffff009397a54: mov x20, #0x0
- 0xfffffff009397a58: mov w9, #0x16a8
+ 0xfffffff0093d1a80: mov w9, #0x16b8
  0xfffffff009397a88: str w0, [x22]
- 0xfffffff009397a8c: ldr w8, [x19, #0x16a4]
+ 0xfffffff0093d1ab4: ldr w8, [x19, #0x16b0]
  0xfffffff009397a98: b.lo 0xfffffff009397a60
- 0xfffffff009397a9c: ldr w8, [x19, #0x1728]
+ 0xfffffff0093d1ac4: ldr w8, [x19, #0x1738]
  0xfffffff009397ab4: add w20, w20, #0x1
- 0xfffffff009397ab8: ldr w8, [x19, #0x1728]
+ 0xfffffff0093d1ae0: ldr w8, [x19, #0x1738]
```
##### `0xfffffff0093984e0` → `0xfffffff0093d2508` (2709 → 2709 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff009398538: ldr x23, [x10]
- 0xfffffff00939853c: ldr w10, [x0, #0x16a4]
+ 0xfffffff0093d2564: ldr w10, [x0, #0x16b0]
  0xfffffff009398544: mov x8, #0x0
- 0xfffffff009398548: mov w9, #0x16a8
+ 0xfffffff0093d2570: mov w9, #0x16b8
  0xfffffff00939aef8: ldr x8, [x19, #0xc30]
- 0xfffffff00939aefc: mov w9, #0x390
+ 0xfffffff0093d4f24: mov w9, #0x393
  0xfffffff00939af04: ldr x8, [x19, #0xc30]
- 0xfffffff00939af08: mov w9, #0x3a2
+ 0xfffffff0093d4f30: mov w9, #0x3a5
  0xfffffff00939af10: ldr x8, [x19, #0xc30]
- 0xfffffff00939af14: mov w9, #0x39c
+ 0xfffffff0093d4f3c: mov w9, #0x39f
```
##### `0xfffffff00939b92c` → `0xfffffff0093d59cc` (144 → 144 instrs — refs: 'still', 'not', '_gapfAssertState')
```diff
  0xfffffff00939b960: mov x19, x0
- 0xfffffff00939b964: ldr w8, [x0, #0x17b0]
+ 0xfffffff0093d5a04: ldr w8, [x0, #0x17c0]
  0xfffffff00939b984: add x25, x19, x9
- 0xfffffff00939b988: mov w9, #0x17c0
+ 0xfffffff0093d5a28: mov w9, #0x17d0
  0xfffffff00939bac4: b.lo 0xfffffff00939b9d4
- 0xfffffff00939bac8: ldr w8, [x19, #0x17b0]
+ 0xfffffff0093d5b68: ldr w8, [x19, #0x17c0]
  0xfffffff00939baf8: ldr x8, [x19, #0xc30]
- 0xfffffff00939bafc: mov w9, #0x50d
+ 0xfffffff0093d5b9c: mov w9, #0x514
  0xfffffff00939bb3c: blraa x8, x16
- 0xfffffff00939bb40: mov w8, #0x153c
+ 0xfffffff0093d5be0: mov w8, #0x1584
```
##### `0xfffffff00939c07c` → `0xfffffff0093d611c` (110 → 110 instrs — refs: 'AppleT8110DART.cpp', '"%s (%p): Instance %d SID %d TTBR (0x%08x) is not valid" @%s', '"%s (%p): Instance %d SID %d TTBR (0x%08x) PA 0x%016llx != e')
```diff
  0xfffffff00939c178: ldr x8, [x19, #0xc30]
- 0xfffffff00939c17c: mov w9, #0xdbe
+ 0xfffffff0093d621c: mov w9, #0xdcb
  0xfffffff00939c1ac: ldr x10, [x10, #0x18]
- 0xfffffff00939c1b0: mov w11, #0xdc5
+ 0xfffffff0093d6250: mov w11, #0xdd2
  0xfffffff00939c1dc: ldr x8, [x19, #0xc30]
- 0xfffffff00939c1e0: mov w9, #0xdb5
+ 0xfffffff0093d6280: mov w9, #0xdc2
  0xfffffff00939c204: ldr x8, [x19, #0xc30]
- 0xfffffff00939c208: mov w9, #0xda3
+ 0xfffffff0093d62a8: mov w9, #0xdb0
  0xfffffff00939c210: ldr x8, [x19, #0xc30]
- 0xfffffff00939c214: mov w9, #0xda4
+ 0xfffffff0093d62b4: mov w9, #0xdb1
```
##### `0xfffffff0093917dc` → `0xfffffff0093cb5a4` (77 → 77 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff009391828: bl 0xfffffff00939d400
- 0xfffffff00939182c: mov w8, #0x17c0
+ 0xfffffff0093cb5f4: mov w8, #0x17d0
  0xfffffff0093918d4: ldr x8, [x19, #0xc30]
- 0xfffffff0093918d8: mov w9, #0x1501
+ 0xfffffff0093cb6a0: mov w9, #0x1549
  0xfffffff0093918e0: ldr x8, [x19, #0xc30]
- 0xfffffff0093918e4: mov w9, #0x1506
+ 0xfffffff0093cb6ac: mov w9, #0x154e
  0xfffffff0093918ec: ldr x8, [x19, #0xc30]
- 0xfffffff0093918f0: mov w9, #0x150c
+ 0xfffffff0093cb6b8: mov w9, #0x1554
```
##### `0xfffffff0093923a0` → `0xfffffff0093cc388` (74 → 74 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff009392480: ldr x8, [x19, #0xc30]
- 0xfffffff009392484: mov w9, #0x23f
+ 0xfffffff0093cc46c: mov w9, #0x254
  0xfffffff00939248c: ldr x8, [x19, #0xc30]
- 0xfffffff009392490: mov w9, #0x241
+ 0xfffffff0093cc478: mov w9, #0x256
  0xfffffff009392498: ldr x8, [x19, #0xc30]
- 0xfffffff00939249c: mov w9, #0x240
+ 0xfffffff0093cc484: mov w9, #0x255
  0xfffffff0093924a4: ldr x8, [x19, #0xc30]
- 0xfffffff0093924a8: mov w9, #0x242
+ 0xfffffff0093cc490: mov w9, #0x257
```
##### `0xfffffff009392a84` → `0xfffffff0093cca6c` (140 → 140 instrs — refs: 'AppleT8110DART.cpp', '"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d', '/AppleT8110DART.cpp')
```diff
  0xfffffff009392b4c: ldr x8, [x19, #0xc30]
- 0xfffffff009392b50: mov w9, #0x29b
+ 0xfffffff0093ccb38: mov w9, #0x2b0
  0xfffffff009392c5c: ldr x8, [x19, #0xc30]
- 0xfffffff009392c60: mov w9, #0x289
+ 0xfffffff0093ccc48: mov w9, #0x29e
  0xfffffff009392c80: ldr x8, [x19, #0xc30]
- 0xfffffff009392c84: mov w9, #0x28f
+ 0xfffffff0093ccc6c: mov w9, #0x2a4
  0xfffffff009392ca8: ldr x8, [x19, #0xc30]
- 0xfffffff009392cac: mov w9, #0x2a8
+ 0xfffffff0093ccc94: mov w9, #0x2bd
```
##### `0xfffffff009393b34` → `0xfffffff0093cdb1c` (110 → 110 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffff009393c7c: ldr x8, [x19, #0xc30]
- 0xfffffff009393c80: mov w9, #0x469
+ 0xfffffff0093cdc68: mov w9, #0x47e
  0xfffffff009393cb0: ldr x8, [x19, #0xc30]
- 0xfffffff009393cb4: mov w9, #0x489
+ 0xfffffff0093cdc9c: mov w9, #0x49e
  0xfffffff009393cd4: ldr x8, [x19, #0xc30]
- 0xfffffff009393cd8: mov w9, #0x47b
+ 0xfffffff0093cdcc0: mov w9, #0x490
  0xfffffff009393ce0: ldr x8, [x19, #0xc30]
- 0xfffffff009393ce4: mov w9, #0x47f
+ 0xfffffff0093cdccc: mov w9, #0x494
```
##### `0xfffffff009394fec` → `0xfffffff0093cf014` (336 → 336 instrs — refs: 'write', 'read', ' after shutdown')
```diff
  0xfffffff009395484: ldr x8, [x19, #0xc30]
- 0xfffffff009395488: mov w9, #0x860
+ 0xfffffff0093cf4b0: mov w9, #0x875
  0xfffffff009395494: ldr x8, [x19, #0xc30]
- 0xfffffff009395498: mov w9, #0x8df
+ 0xfffffff0093cf4c0: mov w9, #0x8f4
  0xfffffff0093954b4: bl 0xfffffff00939d480
- 0xfffffff0093954b8: mov w8, #0x8d9
+ 0xfffffff0093cf4e0: mov w8, #0x8ee
  0xfffffff0093954ec: ldp w15, w16, [sp, #0xb8]
- 0xfffffff0093954f0: mov w17, #0x8d4
+ 0xfffffff0093cf518: mov w17, #0x8e9
```
##### `0xfffffff00939075c` → `0xfffffff0093ca524` (162 → 162 instrs — refs: 'dart-tunables-instance-%d', '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff0093909a4: ldr x8, [x19, #0xc30]
- 0xfffffff0093909a8: mov w9, #0x1055
+ 0xfffffff0093ca770: mov w9, #0x1062
  0xfffffff0093909b0: ldr x8, [x19, #0xc30]
- 0xfffffff0093909b4: mov w9, #0x105b
+ 0xfffffff0093ca77c: mov w9, #0x1068
  0xfffffff0093909c0: ldr x8, [x19, #0xc30]
- 0xfffffff0093909c4: mov w9, #0x1069
+ 0xfffffff0093ca78c: mov w9, #0x1076
```
##### `0xfffffff0093924c8` → `0xfffffff0093cc4b0` (168 → 168 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff00939272c: ldr x8, [x20, #0xc30]
- 0xfffffff009392730: mov w9, #0x2d0
+ 0xfffffff0093cc718: mov w9, #0x2e5
  0xfffffff009392738: ldr x8, [x20, #0xc30]
- 0xfffffff00939273c: mov w9, #0x2e6
+ 0xfffffff0093cc724: mov w9, #0x2fb
  0xfffffff009392744: ldr x8, [x20, #0xc30]
- 0xfffffff009392748: mov w9, #0x2d7
+ 0xfffffff0093cc730: mov w9, #0x2ec
```
##### `0xfffffff009394b64` → `0xfffffff0093ceb8c` (290 → 290 instrs — refs: 'SMMU', 'DART', ' after shutdown')
```diff
  0xfffffff009394f28: ldr w9, [x22, #0x10]
- 0xfffffff009394f2c: mov w10, #0x6f6
+ 0xfffffff0093cef54: mov w10, #0x70b
  0xfffffff009394f64: ldr x8, [x19, #0xc30]
- 0xfffffff009394f68: mov w9, #0x71e
+ 0xfffffff0093cef90: mov w9, #0x733
  0xfffffff009394fb0: ldr w9, [x22, #0x10]
- 0xfffffff009394fb4: mov w10, #0x750
+ 0xfffffff0093cefdc: mov w10, #0x765
```
##### `0xfffffff009398074` → `0xfffffff0093d209c` (105 → 105 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed', '/AppleT8110DART.cpp')
```diff
  0xfffffff009398098: add x29, sp, #0x70
- 0xfffffff00939809c: mov w8, #0x16a8
+ 0xfffffff0093d20c4: mov w8, #0x16b8
  0xfffffff0093981e0: ldr x8, [x19, #0xc30]
- 0xfffffff0093981e4: mov w9, #0x4c8
+ 0xfffffff0093d220c: mov w9, #0x4cb
  0xfffffff009398204: ldr x8, [x19, #0xc30]
- 0xfffffff009398208: mov w9, #0x148c
+ 0xfffffff0093d2230: mov w9, #0x1499
```
##### `0xfffffff00939b320` → `0xfffffff0093d5348` (101 → 101 instrs — refs: 'AppleT8110DART.cpp', '"%s[%d]: full bypass mode not supported and bypass-%d proper', '"%s[%d]: page size is incorrectly configured: config %#x act')
```diff
  0xfffffff00939b42c: ldr x8, [x20, #0xc30]
- 0xfffffff00939b430: mov w9, #0x1091
+ 0xfffffff0093d5458: mov w9, #0x109e
  0xfffffff00939b460: ldr w10, [x20, #0x9a4]
- 0xfffffff00939b464: mov w11, #0x107e
+ 0xfffffff0093d548c: mov w11, #0x108b
  0xfffffff00939b490: add x9, x9, #0xb91
- 0xfffffff00939b494: mov w10, #0x1086
+ 0xfffffff0093d54bc: mov w10, #0x1093
```
##### `0xfffffff00939b4b4` → `0xfffffff0093d54dc` (112 → 112 instrs — refs: '_dartInitializeStateCapture', 'AppleT8110DART', '(%s) %s::%s: DART state capture %p\n')
```diff
  0xfffffff00939b638: ldr x8, [x19, #0xc30]
- 0xfffffff00939b63c: mov w9, #0x119e
+ 0xfffffff0093d5664: mov w9, #0x11ab
  0xfffffff00939b644: ldr x8, [x19, #0xc30]
- 0xfffffff00939b648: mov w9, #0x11a6
+ 0xfffffff0093d5670: mov w9, #0x11b3
  0xfffffff00939b650: ldr x8, [x19, #0xc30]
- 0xfffffff00939b654: mov w9, #0x11ab
+ 0xfffffff0093d567c: mov w9, #0x11b8
```
##### `0xfffffff00939b674` → `0xfffffff0093d569c` (124 → 124 instrs — refs: '_smmuInitializeStateCapture', 'AppleT8110DART', '(%s) %s::%s: SMMU state capture %p\n')
```diff
  0xfffffff00939b698: mov x19, x0
- 0xfffffff00939b69c: mov w8, #0x16a8
+ 0xfffffff0093d56c4: mov w8, #0x16b8
  0xfffffff00939b834: ldr x8, [x19, #0xc30]
- 0xfffffff00939b838: mov w9, #0x1443
+ 0xfffffff0093d5860: mov w9, #0x1450
  0xfffffff00939b840: ldr x8, [x19, #0xc30]
- 0xfffffff00939b844: mov w9, #0x1463
+ 0xfffffff0093d586c: mov w9, #0x1470
```
##### `0xfffffff0093909e4` → `0xfffffff0093ca7ac` (16 → 16 instrs)
```diff
  0xfffffff0093909e4: bti c
- 0xfffffff0093909e8: mov w8, #0x16a8
+ 0xfffffff0093ca7b0: mov w8, #0x16b8
  0xfffffff009390a00: stp q0, q0, [x8]
- 0xfffffff009390a04: ldr w8, [x0, #0x16a4]
+ 0xfffffff0093ca7cc: ldr w8, [x0, #0x16b0]
```
##### `0xfffffff009391ff4` → `0xfffffff0093cbfdc` (90 → 90 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff00939212c: ldr x8, [x21, #0xc30]
- 0xfffffff009392130: mov w9, #0x1d1
+ 0xfffffff0093cc118: mov w9, #0x1e6
  0xfffffff009392150: ldr x8, [x21, #0xc30]
- 0xfffffff009392154: mov w9, #0x1e4
+ 0xfffffff0093cc13c: mov w9, #0x1f9
```
##### `0xfffffff009392768` → `0xfffffff0093cc750` (90 → 90 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff0093928a0: ldr x8, [x19, #0xc30]
- 0xfffffff0093928a4: mov w9, #0x325
+ 0xfffffff0093cc88c: mov w9, #0x33a
  0xfffffff0093928ac: ldr x8, [x19, #0xc30]
- 0xfffffff0093928b0: mov w9, #0x359
+ 0xfffffff0093cc898: mov w9, #0x36e
```
##### `0xfffffff009392cb4` → `0xfffffff0093ccc9c` (43 → 43 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffff009392d18: ldr x8, [x0, #0xc30]
- 0xfffffff009392d1c: mov w9, #0x10a8
+ 0xfffffff0093ccd04: mov w9, #0x10b5
  0xfffffff009392d3c: ldr x9, [x0, #0xc30]
- 0xfffffff009392d40: mov w10, #0x10c9
+ 0xfffffff0093ccd28: mov w10, #0x10d6
```
##### `0xfffffff009393f4c` → `0xfffffff0093cdf34` (261 → 261 instrs — refs: '_interruptAction', 'AppleT8110DART', '(%s) %s::%s: DART interrupt while dirty shutdown is in progr')
```diff
  0xfffffff009394324: ldr x8, [x19, #0xc30]
- 0xfffffff009394328: mov w9, #0xc00
+ 0xfffffff0093ce310: mov w9, #0xc15
  0xfffffff009394354: ldr x8, [x19, #0xc30]
- 0xfffffff009394358: mov w9, #0xc29
+ 0xfffffff0093ce340: mov w9, #0xc3e
```
</details>

#### Added Functions (3)

| New VA | Instrs | Referenced Strings |
| :--- | ---: | :--- |
| `0xfffffff0093cb6d8` | `120` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff0093d5954` | `15` | — |
| `0xfffffff0093d5990` | `15` | — |

## `com.apple.driver.IODARTFamily` — 🔄 CHANGED

- **Fileset VM**: `0xfffffff00781c2b0` → `0xfffffff0078242e0`
- **Semantic Strings**: `227` → `227` (+0 / -0)

### Section Deltas

| Section | Old Size | New Size | Delta |
| :--- | ---: | ---: | ---: |
| `__TEXT.__cstring` | `0x1efb` (7931) | `0x1efb` (7931) | `0` |
| `__TEXT.__const` | `0x20` (32) | `0x20` (32) | `0` |
| `__TEXT_EXEC.__text` | `0x13fa8` (81832) | `0x13fb4` (81844) | `+12` |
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

- **Functions**: `398` → `398` (`identical=362`, `changed=35`, `added=1`, `removed=1`)

#### Changed Functions

| Old VA | New VA | Instrs (Old → New) | Changed Ops | Referenced Strings |
| :--- | :--- | :---: | ---: | :--- |
| `0xfffffff0098fdb3c` | `0xfffffff00993a4bc` | `117 → 120` | `14` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff0098fe70c` | `0xfffffff00993b098` | `430 → 430` | `6` | `_iovmAllocDMACommand`, `IODARTMapper`, `(%s) %s::%s: Zero-length IODC %p at offset 0x%llx\n`, `(%s) %s::%s: VM Space not found for remap %#x\n`, +3 more |
| `0xfffffff0098ff9ec` | `0xfffffff00993c378` | `190 → 190` | `6` | `_addBatchSegment`, `IODARTMapper`, `(%s) %s::%s: Failed to increase batch segment allocation, max se…`, `/IODARTMapper.cpp`, +2 more |
| `0xfffffff0099002cc` | `0xfffffff00993cc58` | `191 → 191` | `6` | `_iovmFreeDMACommand`, `IODARTMapper`, `(%s) %s::%s: _iomdCacheReclaimImmediate() failed!\n`, `/IODARTMapper.cpp`, +2 more |
| `0xfffffff009900c90` | `0xfffffff00993d61c` | `247 → 247` | `6` | `iommu-parent`, `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed`, +2 more |
| `0xfffffff0098fd64c` | `0xfffffff009939fcc` | `187 → 187` | `5` | `_iovmFree`, `IODARTMapper`, `(%s) %s::%s: mapper has no allocations\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffff0098fe124` | `0xfffffff00993aab0` | `378 → 378` | `4` | `iovmMapMemory`, `IODARTMapper`, `(%s) %s::%s: Rejecting map request iodc=%p, iomd=%p, seglength=0…`, `(%s) %s::%s: Map request failed (0x%08x) iodc=%p, iomd=%p, lengt…`, +2 more |
| `0xfffffff0098facdc` | `0xfffffff00993765c` | `171 → 171` | `3` | `IODARTMapper.cpp`, `"%s: Mapper not registered: 0x%08x" @%s:%d`, `iommu-dart-translation`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffff0098ffce4` | `0xfffffff00993c670` | `147 → 147` | `3` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff0098fff98` | `0xfffffff00993c924` | `205 → 205` | `3` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffff0098fedc4` | `0xfffffff00993b750` | `330 → 330` | `2` | `_iovmAlloc`, `IODARTMapper`, `(%s) %s::%s: allocation request for inactive DART: %d pages IODC…`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffff0098ff30c` | `0xfffffff00993bc98` | `440 → 440` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffff00990082c` | `0xfffffff00993d1b8` | `72 → 72` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009901c3c` | `0xfffffff00993e5c8` | `94 → 94` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff0099023a0` | `0xfffffff00993ed2c` | `384 → 384` | `2` | `callPlatformFunction`, `IODARTMapper`, `(%s) %s::%s: passed object %p is not IODARTVMAllocator\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffff0099029a0` | `0xfffffff00993f32c` | `887 → 887` | `2` | `iommu-parent`, `NewIODARTMapper`, `IODARTMapper`, `(%s) %s::%s: %s: device %p already has an iommu-parent %p\n`, +19 more |
| `0xfffffff0098fb8e8` | `0xfffffff009938268` | `128 → 128` | `1` | `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed`, `_findVMSpace`, `IODARTMapper`, +3 more |
| `0xfffffff0098fdfc8` | `0xfffffff00993a954` | `81 → 81` | `1` | `_iomdCacheReclaimStop`, `IODARTMapper`, `(%s) %s::%s: result=%d,_reclaimScheduled=%d\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffff0099005c8` | `0xfffffff00993cf54` | `115 → 115` | `1` | `_iovmFree`, `IODARTMapper`, `(%s) %s::%s: free request at 0x%08x has different number of clie…`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffff0099010a4` | `0xfffffff00993da30` | `13 → 13` | `1` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff00990128c` | `0xfffffff00993dc18` | `97 → 97` | `1` | `IODARTMapper.cpp`, `"%s: Request begin/end (0x%llx/0x%llx) not page aligned" @%s:%d` |
| `0xfffffff009901410` | `0xfffffff00993dd9c` | `147 → 147` | `1` | `_iovmInsertBatch`, `IODARTMapper`, `(%s) %s::%s: VM insert does not fit in VM Space %p - vsPageCount…`, `(%s) %s::%s: No VMSpace found for startAddress(%p)\n`, +2 more |
| `0xfffffff00990165c` | `0xfffffff00993dfe8` | `140 → 140` | `1` | `_findVMSpaceReserved`, `IODARTMapper`, `(%s) %s::%s: Allocated %d pages from page 0x%x in reserved DVA r…`, `(%s) %s::%s: Failed to allocate %d pages from page 0x%x in reser…`, +2 more |
| `0xfffffff00990188c` | `0xfffffff00993e218` | `90 → 90` | `1` | `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffff009901f3c` | `0xfffffff00993e8c8` | `13 → 13` | `1` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009901f70` | `0xfffffff00993e8fc` | `152 → 152` | `1` | `_setParameter`, `IODARTMapper`, `(%s) %s::%s: Logging options changed: 0x%08X\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffff00990236c` | `0xfffffff00993ecf8` | `13 → 13` | `1` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff0099038f8` | `0xfffffff009940284` | `32 → 32` | `1` | `IODARTMapper.cpp`, `"%s: dynamic mapper dictionary contains reserved '%s' property" …` |
| `0xfffffff009908d48` | `0xfffffff0099456d4` | `26 → 26` | `1` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009908db0` | `0xfffffff00994573c` | `8 → 8` | `1` | — |
| `0xfffffff009908dd0` | `0xfffffff00994575c` | `14 → 14` | `1` | `IODARTMapper.cpp`, `"%s: VM space declined translation" @%s:%d` |
| `0xfffffff009908e08` | `0xfffffff009945794` | `14 → 14` | `1` | `IODARTMapper.cpp`, `"%s: VM space declined remap translation" @%s:%d` |
| `0xfffffff009908e40` | `0xfffffff0099457cc` | `8 → 8` | `1` | — |
| `0xfffffff009908e60` | `0xfffffff0099457ec` | `21 → 21` | `1` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009908eb4` | `0xfffffff009945840` | `22 → 22` | `1` | `IODARTMapper.cpp`, `"%s: dynamic mapper dictionary contains reserved '%s' property" …` |

<details>
<summary><i>View normalized instruction diffs (top 35 of 35)</i></summary>

##### `0xfffffff0098fdb3c` → `0xfffffff00993a4bc` (117 → 120 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff0098fdb68: casalb w8, w10, [x9]
- 0xfffffff0098fdb6c: cbnz w8, 0xfffffff0098fdccc
+ 0xfffffff00993a4ec: cbnz w8, 0xfffffff00993a658
  0xfffffff0098fdc6c: cmp w9, #0x1
- 0xfffffff0098fdc70: b.ne 0xfffffff0098fdce0
+ 0xfffffff00993a5f0: b.ne 0xfffffff00993a66c
  0xfffffff0098fdc88: ldr w8, [x8, #0x8]
- 0xfffffff0098fdc8c: tbnz w8, #0x1f, 0xfffffff0098fdccc
+ 0xfffffff00993a60c: tbnz w8, #0x1f, 0xfffffff00993a658
  0xfffffff0098fdca0: cmp w8, w9
- 0xfffffff0098fdca4: b.ne 0xfffffff0098fdcc4
+ 0xfffffff00993a624: b.ne 0xfffffff00993a650
+ 0xfffffff00993a628: mov x0, x19
+ 0xfffffff00993a62c: bl 0xfffffff00993a6f8
+ 0xfffffff00993a630: tbnz w0, #0x0, 0xfffffff00993a650
  0xfffffff0098fdcbc: ldrb w8, [x19, #0x1e0]
- 0xfffffff0098fdcc0: tbnz w8, #0x0, 0xfffffff0098fdcec
+ 0xfffffff00993a64c: tbnz w8, #0x0, 0xfffffff00993a690
  0xfffffff0098fdce4: mov w9, #0x8a3
- 0xfffffff0098fdce8: b 0xfffffff0098fdcf4
- 0xfffffff0098fdcec: ldr x8, [x19, #0xd8]
- 0xfffffff0098fdcf0: mov w9, #0x8b4
  0xfffffff0098fdd0c: bl 0xfffffff009909408
+ 0xfffffff00993a690: ldr x8, [x19, #0xd8]
+ 0xfffffff00993a694: mov w9, #0x8b7
+ 0xfffffff00993a698: b 0xfffffff00993a674
```
##### `0xfffffff0098fe70c` → `0xfffffff00993b098` (430 → 430 instrs — refs: '_iovmAllocDMACommand', 'IODARTMapper', '(%s) %s::%s: Zero-length IODC %p at offset 0x%llx\n')
```diff
  0xfffffff0098fea54: ldr x8, [x19, #0xd8]
- 0xfffffff0098fea58: mov w9, #0xc04
+ 0xfffffff00993b3e4: mov w9, #0xc07
  0xfffffff0098fed58: ldr x8, [x19, #0xd8]
- 0xfffffff0098fed5c: mov w9, #0xb9a
+ 0xfffffff00993b6e8: mov w9, #0xb9d
  0xfffffff0098fed7c: ldr x8, [x19, #0xd8]
- 0xfffffff0098fed80: mov w9, #0xb9c
+ 0xfffffff00993b70c: mov w9, #0xb9f
  0xfffffff0098fed88: ldr x8, [x19, #0xd8]
- 0xfffffff0098fed8c: mov w9, #0xba0
+ 0xfffffff00993b718: mov w9, #0xba3
  0xfffffff0098fedac: ldr x8, [x19, #0xd8]
- 0xfffffff0098fedb0: mov w9, #0xc02
+ 0xfffffff00993b73c: mov w9, #0xc05
  0xfffffff0098fedb8: ldr x8, [x19, #0xd8]
- 0xfffffff0098fedbc: mov w9, #0xc23
+ 0xfffffff00993b748: mov w9, #0xc26
```
##### `0xfffffff0098ff9ec` → `0xfffffff00993c378` (190 → 190 instrs — refs: '_addBatchSegment', 'IODARTMapper', '(%s) %s::%s: Failed to increase batch segment allocation, ma')
```diff
  0xfffffff0098ffb54: ldr x8, [x19, #0xd8]
- 0xfffffff0098ffb58: mov w9, #0xf74
+ 0xfffffff00993c4e4: mov w9, #0xf77
  0xfffffff0098ffc78: ldr x8, [x19, #0xd8]
- 0xfffffff0098ffc7c: mov w9, #0xf58
+ 0xfffffff00993c608: mov w9, #0xf5b
  0xfffffff0098ffc84: ldr x8, [x19, #0xd8]
- 0xfffffff0098ffc88: mov w9, #0xf59
+ 0xfffffff00993c614: mov w9, #0xf5c
  0xfffffff0098ffc90: ldr x8, [x19, #0xd8]
- 0xfffffff0098ffc94: mov w9, #0xf5a
+ 0xfffffff00993c620: mov w9, #0xf5d
  0xfffffff0098ffc9c: ldr x8, [x19, #0xd8]
- 0xfffffff0098ffca0: mov w9, #0xf5b
+ 0xfffffff00993c62c: mov w9, #0xf5e
  0xfffffff0098ffcc0: ldr x8, [x19, #0xd8]
- 0xfffffff0098ffcc4: mov w9, #0xf7b
+ 0xfffffff00993c650: mov w9, #0xf7e
```
##### `0xfffffff0099002cc` → `0xfffffff00993cc58` (191 → 191 instrs — refs: '_iovmFreeDMACommand', 'IODARTMapper', '(%s) %s::%s: _iomdCacheReclaimImmediate() failed!\n')
```diff
  0xfffffff00990047c: ldr x8, [x19, #0xd8]
- 0xfffffff009900480: mov w9, #0xcd2
+ 0xfffffff00993ce0c: mov w9, #0xcd5
  0xfffffff00990055c: ldr x8, [x19, #0xd8]
- 0xfffffff009900560: mov w9, #0xc89
+ 0xfffffff00993ceec: mov w9, #0xc8c
  0xfffffff009900568: ldr x8, [x19, #0xd8]
- 0xfffffff00990056c: mov w9, #0xc8d
+ 0xfffffff00993cef8: mov w9, #0xc90
  0xfffffff00990058c: ldr x8, [x19, #0xd8]
- 0xfffffff009900590: mov w9, #0xca9
+ 0xfffffff00993cf1c: mov w9, #0xcac
  0xfffffff009900598: ldr x8, [x19, #0xd8]
- 0xfffffff00990059c: mov w9, #0xcaa
+ 0xfffffff00993cf28: mov w9, #0xcad
  0xfffffff0099005a4: ldr x8, [x19, #0xd8]
- 0xfffffff0099005a8: mov w9, #0xcab
+ 0xfffffff00993cf34: mov w9, #0xcae
```
##### `0xfffffff009900c90` → `0xfffffff00993d61c` (247 → 247 instrs — refs: 'iommu-parent', '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffff009900fd8: ldr x8, [x19, #0xd8]
- 0xfffffff009900fdc: mov w9, #0xd0e
+ 0xfffffff00993d968: mov w9, #0xd11
  0xfffffff009900ffc: ldr x8, [x19, #0xd8]
- 0xfffffff009901000: mov w9, #0xd16
+ 0xfffffff00993d98c: mov w9, #0xd19
  0xfffffff009901008: ldr x8, [x19, #0xd8]
- 0xfffffff00990100c: mov w9, #0xd25
+ 0xfffffff00993d998: mov w9, #0xd28
  0xfffffff009901014: ldr x8, [x19, #0xd8]
- 0xfffffff009901018: mov w9, #0xd2f
+ 0xfffffff00993d9a4: mov w9, #0xd32
  0xfffffff009901020: ldr x8, [x19, #0xd8]
- 0xfffffff009901024: mov w9, #0xd32
+ 0xfffffff00993d9b0: mov w9, #0xd35
  0xfffffff009901048: ldr w9, [x19, #0x110]
- 0xfffffff00990104c: mov w10, #0xcf6
+ 0xfffffff00993d9d8: mov w10, #0xcf9
```
##### `0xfffffff0098fd64c` → `0xfffffff009939fcc` (187 → 187 instrs — refs: '_iovmFree', 'IODARTMapper', '(%s) %s::%s: mapper has no allocations\n')
```diff
  0xfffffff0098fd8e4: ldr x8, [x19, #0xd8]
- 0xfffffff0098fd8e8: mov w9, #0x100d
+ 0xfffffff00993a268: mov w9, #0x1010
  0xfffffff0098fd8f0: ldr x8, [x19, #0xd8]
- 0xfffffff0098fd8f4: mov w9, #0x100b
+ 0xfffffff00993a274: mov w9, #0x100e
  0xfffffff0098fd914: ldr x8, [x19, #0xd8]
- 0xfffffff0098fd918: mov w9, #0x1032
+ 0xfffffff00993a298: mov w9, #0x1035
  0xfffffff0098fd920: ldr x8, [x19, #0xd8]
- 0xfffffff0098fd924: mov w9, #0x1051
+ 0xfffffff00993a2a4: mov w9, #0x1054
  0xfffffff0098fd92c: ldr x8, [x19, #0xd8]
- 0xfffffff0098fd930: mov w9, #0x1057
+ 0xfffffff00993a2b0: mov w9, #0x105a
```
##### `0xfffffff0098fe124` → `0xfffffff00993aab0` (378 → 378 instrs — refs: 'iovmMapMemory', 'IODARTMapper', '(%s) %s::%s: Rejecting map request iodc=%p, iomd=%p, segleng')
```diff
  0xfffffff0098fe6b8: ldr x8, [x19, #0xd8]
- 0xfffffff0098fe6bc: mov w9, #0x976
+ 0xfffffff00993b048: mov w9, #0x979
  0xfffffff0098fe6dc: ldr x8, [x19, #0xd8]
- 0xfffffff0098fe6e0: mov w9, #0x9e2
+ 0xfffffff00993b06c: mov w9, #0x9e5
  0xfffffff0098fe6e8: ldr x8, [x19, #0xd8]
- 0xfffffff0098fe6ec: mov w9, #0x9e3
+ 0xfffffff00993b078: mov w9, #0x9e6
  0xfffffff0098fe6f4: ldr x8, [x19, #0xd8]
- 0xfffffff0098fe6f8: mov w9, #0x990
+ 0xfffffff00993b084: mov w9, #0x993
```
##### `0xfffffff0098facdc` → `0xfffffff00993765c` (171 → 171 instrs — refs: 'IODARTMapper.cpp', '"%s: Mapper not registered: 0x%08x" @%s:%d', 'iommu-dart-translation')
```diff
  0xfffffff0098fae18: ldr x8, [x19, #0xd8]
- 0xfffffff0098fae1c: mov w9, #0x12b6
+ 0xfffffff00993779c: mov w9, #0x12b9
  0xfffffff0098faf58: ldr x8, [x19, #0xd8]
- 0xfffffff0098faf5c: mov w9, #0x127f
+ 0xfffffff0099378dc: mov w9, #0x1282
  0xfffffff0098faf7c: ldr x8, [x19, #0xd8]
- 0xfffffff0098faf80: mov w9, #0x12aa
+ 0xfffffff009937900: mov w9, #0x12ad
```
##### `0xfffffff0098ffce4` → `0xfffffff00993c670` (147 → 147 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff0098ffe7c: ldr x8, [x19, #0xd8]
- 0xfffffff0098ffe80: mov w9, #0xf97
+ 0xfffffff00993c80c: mov w9, #0xf9a
  0xfffffff0098ffe88: ldr x8, [x19, #0xd8]
- 0xfffffff0098ffe8c: mov w9, #0xf98
+ 0xfffffff00993c818: mov w9, #0xf9b
  0xfffffff0098ffe94: ldr x8, [x19, #0xd8]
- 0xfffffff0098ffe98: mov w9, #0xf99
+ 0xfffffff00993c824: mov w9, #0xf9c
```
##### `0xfffffff0098fff98` → `0xfffffff00993c924` (205 → 205 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffff009900208: ldr x8, [x19, #0xd8]
- 0xfffffff00990020c: mov w9, #0xb37
+ 0xfffffff00993cb98: mov w9, #0xb3a
  0xfffffff00990027c: ldr x8, [x19, #0xd8]
- 0xfffffff009900280: mov w9, #0xb2a
+ 0xfffffff00993cc0c: mov w9, #0xb2d
  0xfffffff0099002a0: ldr x8, [x19, #0xd8]
- 0xfffffff0099002a4: mov w9, #0xb02
+ 0xfffffff00993cc30: mov w9, #0xb05
```
##### `0xfffffff0098fedc4` → `0xfffffff00993b750` (330 → 330 instrs — refs: '_iovmAlloc', 'IODARTMapper', '(%s) %s::%s: allocation request for inactive DART: %d pages ')
```diff
  0xfffffff0098ff2bc: ldr x8, [x19, #0xd8]
- 0xfffffff0098ff2c0: mov w9, #0xe02
+ 0xfffffff00993bc4c: mov w9, #0xe05
  0xfffffff0098ff2e0: ldr x8, [x19, #0xd8]
- 0xfffffff0098ff2e4: mov w9, #0xdc3
+ 0xfffffff00993bc70: mov w9, #0xdc6
```
##### `0xfffffff0098ff30c` → `0xfffffff00993bc98` (440 → 440 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffff0098ff990: ldr x8, [x23, #0xd8]
- 0xfffffff0098ff994: mov w9, #0xa3f
+ 0xfffffff00993c320: mov w9, #0xa42
  0xfffffff0098ff9b4: ldr x8, [x23, #0xd8]
- 0xfffffff0098ff9b8: mov w9, #0xae1
+ 0xfffffff00993c344: mov w9, #0xae4
```
##### `0xfffffff00990082c` → `0xfffffff00993d1b8` (72 → 72 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff00990091c: ldr x8, [x19, #0xd8]
- 0xfffffff009900920: mov w9, #0xc4e
+ 0xfffffff00993d2ac: mov w9, #0xc51
  0xfffffff009900928: ldr x8, [x19, #0xd8]
- 0xfffffff00990092c: mov w9, #0xc5d
+ 0xfffffff00993d2b8: mov w9, #0xc60
```
##### `0xfffffff009901c3c` → `0xfffffff00993e5c8` (94 → 94 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff009901d84: ldr x8, [x19, #0xd8]
- 0xfffffff009901d88: mov w9, #0x1111
+ 0xfffffff00993e714: mov w9, #0x1114
  0xfffffff009901d90: ldr x8, [x19, #0xd8]
- 0xfffffff009901d94: mov w9, #0x111a
+ 0xfffffff00993e720: mov w9, #0x111d
```
##### `0xfffffff0099023a0` → `0xfffffff00993ed2c` (384 → 384 instrs — refs: 'callPlatformFunction', 'IODARTMapper', '(%s) %s::%s: passed object %p is not IODARTVMAllocator\n')
```diff
  0xfffffff009902970: ldr x8, [x20, #0xd8]
- 0xfffffff009902974: mov w9, #0x1320
+ 0xfffffff00993f300: mov w9, #0x1323
  0xfffffff00990297c: ldr x8, [x20, #0xd8]
- 0xfffffff009902980: mov w9, #0x13b4
+ 0xfffffff00993f30c: mov w9, #0x13b7
```
##### `0xfffffff0099029a0` → `0xfffffff00993f32c` (887 → 887 instrs — refs: 'iommu-parent', 'NewIODARTMapper', 'IODARTMapper')
```diff
  0xfffffff009903728: ldr x8, [x26, #0xd8]
- 0xfffffff00990372c: mov w9, #0x12ee
+ 0xfffffff0099400b8: mov w9, #0x12f1
  0xfffffff009903758: bl 0xfffffff009908e60
- 0xfffffff00990375c: mov w8, #0x14d8
+ 0xfffffff0099400e8: mov w8, #0x14db
```
##### `0xfffffff0098fb8e8` → `0xfffffff009938268` (128 → 128 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed', '_findVMSpace')
```diff
  0xfffffff0098fb968: ldr x8, [x21, #0xd8]
- 0xfffffff0098fb96c: mov w9, #0xd64
+ 0xfffffff0099382ec: mov w9, #0xd67
```
##### `0xfffffff0098fdfc8` → `0xfffffff00993a954` (81 → 81 instrs — refs: '_iomdCacheReclaimStop', 'IODARTMapper', '(%s) %s::%s: result=%d,_reclaimScheduled=%d\n')
```diff
  0xfffffff0098fe0e8: ldr x8, [x19, #0xd8]
- 0xfffffff0098fe0ec: mov w9, #0x925
+ 0xfffffff00993aa78: mov w9, #0x928
```
##### `0xfffffff0099005c8` → `0xfffffff00993cf54` (115 → 115 instrs — refs: '_iovmFree', 'IODARTMapper', '(%s) %s::%s: free request at 0x%08x has different number of ')
```diff
  0xfffffff009900770: ldr x8, [x20, #0xd8]
- 0xfffffff009900774: mov w9, #0xfcb
+ 0xfffffff00993d100: mov w9, #0xfce
```
##### `0xfffffff0099010a4` → `0xfffffff00993da30` (13 → 13 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff0099010b4: ldr x8, [x8, #0xd8]
- 0xfffffff0099010b8: mov w9, #0xd84
+ 0xfffffff00993da44: mov w9, #0xd87
```
##### `0xfffffff00990128c` → `0xfffffff00993dc18` (97 → 97 instrs — refs: 'IODARTMapper.cpp', '"%s: Request begin/end (0x%llx/0x%llx) not page aligned" @%s')
```diff
  0xfffffff0099013e8: ldr x9, [x19, #0xd8]
- 0xfffffff0099013ec: mov w10, #0xe90
+ 0xfffffff00993dd78: mov w10, #0xe93
```
##### `0xfffffff009901410` → `0xfffffff00993dd9c` (147 → 147 instrs — refs: '_iovmInsertBatch', 'IODARTMapper', '(%s) %s::%s: VM insert does not fit in VM Space %p - vsPageC')
```diff
  0xfffffff009901638: ldr x8, [x19, #0xd8]
- 0xfffffff00990163c: mov w9, #0xef0
+ 0xfffffff00993dfc8: mov w9, #0xef3
```
##### `0xfffffff00990165c` → `0xfffffff00993dfe8` (140 → 140 instrs — refs: '_findVMSpaceReserved', 'IODARTMapper', '(%s) %s::%s: Allocated %d pages from page 0x%x in reserved D')
```diff
  0xfffffff009901868: ldr x8, [x21, #0xd8]
- 0xfffffff00990186c: mov w9, #0xed1
+ 0xfffffff00993e1f8: mov w9, #0xed4
```
##### `0xfffffff00990188c` → `0xfffffff00993e218` (90 → 90 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffff0099019d0: ldr x8, [x19, #0xd8]
- 0xfffffff0099019d4: mov w9, #0x1071
+ 0xfffffff00993e360: mov w9, #0x1074
```
##### `0xfffffff009901f3c` → `0xfffffff00993e8c8` (13 → 13 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff009901f4c: ldr x8, [x8, #0xd8]
- 0xfffffff009901f50: mov w9, #0x1182
+ 0xfffffff00993e8dc: mov w9, #0x1185
```
##### `0xfffffff009901f70` → `0xfffffff00993e8fc` (152 → 152 instrs — refs: '_setParameter', 'IODARTMapper', '(%s) %s::%s: Logging options changed: 0x%08X\n')
```diff
  0xfffffff0099021ac: ldr x8, [x19, #0xd8]
- 0xfffffff0099021b0: mov w9, #0x11ed
+ 0xfffffff00993eb3c: mov w9, #0x11f0
```
##### `0xfffffff00990236c` → `0xfffffff00993ecf8` (13 → 13 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff00990237c: ldr x8, [x0, #0xd8]
- 0xfffffff009902380: mov w9, #0x12ee
+ 0xfffffff00993ed0c: mov w9, #0x12f1
```
##### `0xfffffff0099038f8` → `0xfffffff009940284` (32 → 32 instrs — refs: 'IODARTMapper.cpp', '"%s: dynamic mapper dictionary contains reserved \'%s\' proper')
```diff
  0xfffffff009903954: retab
- 0xfffffff009903958: mov w8, #0x145f
+ 0xfffffff0099402e4: mov w8, #0x1462
```
##### `0xfffffff009908d48` → `0xfffffff0099456d4` (26 → 26 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff009908d8c: ldr x8, [x19, #0xd8]
- 0xfffffff009908d90: mov w9, #0x1009
+ 0xfffffff00994571c: mov w9, #0x100c
```
##### `0xfffffff009908db0` → `0xfffffff00994573c` (8 → 8 instrs)
```diff
  0xfffffff009908dc4: ldr x8, [x0, #0xd8]
- 0xfffffff009908dc8: mov w9, #0x987
+ 0xfffffff009945754: mov w9, #0x98a
```
##### `0xfffffff009908dd0` → `0xfffffff00994575c` (14 → 14 instrs — refs: 'IODARTMapper.cpp', '"%s: VM space declined translation" @%s:%d')
```diff
  0xfffffff009908de4: ldr x8, [x0, #0xd8]
- 0xfffffff009908de8: mov w9, #0xabf
+ 0xfffffff009945774: mov w9, #0xac2
```
##### `0xfffffff009908e08` → `0xfffffff009945794` (14 → 14 instrs — refs: 'IODARTMapper.cpp', '"%s: VM space declined remap translation" @%s:%d')
```diff
  0xfffffff009908e1c: ldr x8, [x0, #0xd8]
- 0xfffffff009908e20: mov w9, #0xad9
+ 0xfffffff0099457ac: mov w9, #0xadc
```
##### `0xfffffff009908e40` → `0xfffffff0099457cc` (8 → 8 instrs)
```diff
  0xfffffff009908e54: ldr x8, [x0, #0xd8]
- 0xfffffff009908e58: mov w9, #0xb0b
+ 0xfffffff0099457e4: mov w9, #0xb0e
```
##### `0xfffffff009908e60` → `0xfffffff0099457ec` (21 → 21 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff009908e90: blraa x8, x16
- 0xfffffff009908e94: mov w8, #0x14e2
+ 0xfffffff009945820: mov w8, #0x14e5
```
##### `0xfffffff009908eb4` → `0xfffffff009945840` (22 → 22 instrs — refs: 'IODARTMapper.cpp', '"%s: dynamic mapper dictionary contains reserved \'%s\' proper')
```diff
  0xfffffff009908ee8: blraa x8, x16
- 0xfffffff009908eec: mov w8, #0x1458
+ 0xfffffff009945878: mov w8, #0x145b
```
</details>

#### Added Functions (1)

| New VA | Instrs | Referenced Strings |
| :--- | ---: | :--- |
| `0xfffffff00993a6f8` | `50` | `_iomdCacheReclaimIsRunning`, `IODARTMapper`, `(%s) %s::%s: result=%d,_reclaimScheduled=%d\n` |

#### Removed Functions (1)

| Old VA | Instrs | Referenced Strings |
| :--- | ---: | :--- |
| `0xfffffff0098fde18` | `50` | `_iomdCacheReclaimIsRunning`, `IODARTMapper`, `(%s) %s::%s: result=%d,_reclaimScheduled=%d\n` |
