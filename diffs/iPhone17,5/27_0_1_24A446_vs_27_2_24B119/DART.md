# DART High-Level Diff: 27.0.1 (24A446) → 27.2 (24B119)

## Kext Overview

| Kext | Status | Functions (Old → New) | Changed / Added / Removed | Strings (+/-) |
| :--- | :--- | :---: | :---: | :---: |
| `com.apple.driver.AppleT8110DART` | `changed` | `169 → 172` | `96 / +3 / -0` | `+1 / -1` |
| `com.apple.driver.AudioSharedDARTMapperProxy` | `changed` | `158 → 158` | `1 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.IODARTFamily` | `changed` | `398 → 398` | `35 / +1 / -1` | `+0 / -0` |

## `com.apple.driver.AppleT8110DART` — 🔄 CHANGED

- **Fileset VM**: `0xfffffff007796cb0` → `0xfffffff00779f7a0`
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
| `0xfffffff009781f94` | `0xfffffff0097c18cc` | `125 → 141` | `24` | `/AppleT8110DART.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009783b60` | `0xfffffff0097c34d8` | `498 → 498` | `23` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `unknown`, +1 more |
| `0xfffffff00977f580` | `0xfffffff0097bee78` | `256 → 272` | `20` | `_prepareForPowerDown`, `AppleT8110DART`, `(%s) %s::%s: TLIMITs clamped. Client reset required!\n`, `/AppleT8110DART.h`, +4 more |
| `0xfffffff00977aff8` | `0xfffffff0097ba708` | `662 → 664` | `14` | `start`, `AppleT8110DART`, `(%s) %s::%s: Full state capture log option ignored -- requires l…`, `dart-id`, +8 more |
| `0xfffffff00977ba50` | `0xfffffff0097bb168` | `1094 → 1094` | `14` | `sids`, `bypass`, `bypass-address`, `pio-granularity`, +53 more |
| `0xfffffff00977cb68` | `0xfffffff0097bc280` | `1457 → 1457` | `14` | `protection-granularity`, `vm-size`, `vm-base`, `vm-alignment`, +23 more |
| `0xfffffff00977e6b8` | `0xfffffff0097bddd0` | `633 → 633` | `14` | `dual-vc-llt-workaround-%d`, `filter-data-instance-%d`, `dapf-instance-%d`, `allow-dram-apf-slices-%d`, +7 more |
| `0xfffffff009782ffc` | `0xfffffff0097c2974` | `416 → 416` | `14` | `SMMU`, `DART`, ` after shutdown`, `_fatalException`, +28 more |
| `0xfffffff009788a58` | `0xfffffff0097c83d0` | `230 → 230` | `14` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleT8110DART.cpp` |
| `0xfffffff009785ce8` | `0xfffffff0097c5660` | `178 → 178` | `10` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleT8110DART.cpp` |
| `0xfffffff00977f09c` | `0xfffffff0097be7b4` | `132 → 132` | `8` | `clock-protection-slice-index`, `dart-ungang-shared-ps`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff00978104c` | `0xfffffff0097c0984` | `177 → 177` | `8` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffff009784acc` | `0xfffffff0097c4444` | `340 → 340` | `8` | `AppleT8110DART.cpp`, `no `, `"%s (%p): Secondary exception DART instance %u %sSID %d" @%s:%d`, `_secondaryException`, +9 more |
| `0xfffffff00978094c` | `0xfffffff0097c0284` | `159 → 159` | `6` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009781310` | `0xfffffff0097c0c48` | `189 → 189` | `6` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `(%s) %s:%u: VERIFY failed`, +2 more |
| `0xfffffff009782188` | `0xfffffff0097c1b00` | `216 → 216` | `6` | `AppleT8110DART.cpp`, `"%s (%p): Segment table changed: md %p page %#x segmentRefs[%#ll…`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffff00977e528` | `0xfffffff0097bdc40` | `100 → 100` | `5` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff0097803a0` | `0xfffffff0097bfcd8` | `109 → 109` | `5` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `"%s: failed to create dynamic SID %u for mapper %p: 0x%x" @%s:%d` |
| `0xfffffff009780da8` | `0xfffffff0097c06e0` | `144 → 144` | `5` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffff0097854dc` | `0xfffffff0097c4e54` | `51 → 51` | `5` | — |
| `0xfffffff009785fb0` | `0xfffffff0097c5928` | `2709 → 2709` | `5` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff0097893fc` | `0xfffffff0097c8dec` | `144 → 144` | `5` | `still`, `not`, `_gapfAssertState`, `AppleT8110DART`, +5 more |
| `0xfffffff009789b4c` | `0xfffffff0097c953c` | `110 → 110` | `5` | `AppleT8110DART.cpp`, `"%s (%p): Instance %d SID %d TTBR (0x%08x) is not valid" @%s:%d`, `"%s (%p): Instance %d SID %d TTBR (0x%08x) PA 0x%016llx != expec…`, `"%s (%p): Instance %d is not locked" @%s:%d`, +2 more |
| `0xfffffff00977f2ac` | `0xfffffff0097be9c4` | `77 → 77` | `4` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff00977fe70` | `0xfffffff0097bf7a8` | `74 → 74` | `4` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009780554` | `0xfffffff0097bfe8c` | `140 → 140` | `4` | `AppleT8110DART.cpp`, `"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, +1 more |
| `0xfffffff009781604` | `0xfffffff0097c0f3c` | `110 → 110` | `4` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffff009782abc` | `0xfffffff0097c2434` | `336 → 336` | `4` | `write`, `read`, ` after shutdown`, ` when unavailable`, +15 more |
| `0xfffffff00977e22c` | `0xfffffff0097bd944` | `162 → 162` | `3` | `dart-tunables-instance-%d`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff00977ff98` | `0xfffffff0097bf8d0` | `168 → 168` | `3` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009782634` | `0xfffffff0097c1fac` | `290 → 290` | `3` | `SMMU`, `DART`, ` after shutdown`, `_fatalExceptionPreGen2_2`, +26 more |
| `0xfffffff009785b44` | `0xfffffff0097c54bc` | `105 → 105` | `3` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed`, `/AppleT8110DART.cpp` |
| `0xfffffff009788df0` | `0xfffffff0097c8768` | `101 → 101` | `3` | `AppleT8110DART.cpp`, `"%s[%d]: full bypass mode not supported and bypass-%d property d…`, `"%s[%d]: page size is incorrectly configured: config %#x actual …`, `"%s[%d]: access region protection is incorrectly configured: EDT…` |
| `0xfffffff009788f84` | `0xfffffff0097c88fc` | `112 → 112` | `3` | `_dartInitializeStateCapture`, `AppleT8110DART`, `(%s) %s::%s: DART state capture %p\n`, `/AppleT8110DART.cpp`, +1 more |
| `0xfffffff009789144` | `0xfffffff0097c8abc` | `124 → 124` | `3` | `_smmuInitializeStateCapture`, `AppleT8110DART`, `(%s) %s::%s: SMMU state capture %p\n`, `/AppleT8110DART.cpp`, +1 more |
| `0xfffffff00977e4b4` | `0xfffffff0097bdbcc` | `16 → 16` | `2` | — |
| `0xfffffff00977fac4` | `0xfffffff0097bf3fc` | `90 → 90` | `2` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009780238` | `0xfffffff0097bfb70` | `90 → 90` | `2` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009780784` | `0xfffffff0097c00bc` | `43 → 43` | `2` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed`, `AppleT8110DART.cpp`, `"%s: Unsupported DART version %x" @%s:%d` |
| `0xfffffff009781a1c` | `0xfffffff0097c1354` | `261 → 261` | `2` | `_interruptAction`, `AppleT8110DART`, `(%s) %s::%s: DART interrupt while dirty shutdown is in progress\…`, `(%s) %s::%s: Spurious DART/SMMU interrupt: interrupt index %d\n`, +2 more |
| `0xfffffff00978367c` | `0xfffffff0097c2ff4` | `250 → 250` | `2` | `read`, `write`, ` after shutdown`, ` when unavailable`, +11 more |
| `0xfffffff009784350` | `0xfffffff0097c3cc8` | `143 → 143` | `2` | — |
| `0xfffffff00978458c` | `0xfffffff0097c3f04` | `228 → 228` | `2` | — |
| `0xfffffff00978491c` | `0xfffffff0097c4294` | `54 → 54` | `2` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff0097849f4` | `0xfffffff0097c436c` | `54 → 54` | `2` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009785664` | `0xfffffff0097c4fdc` | `47 → 47` | `2` | — |
| `0xfffffff0097858c8` | `0xfffffff0097c5240` | `159 → 159` | `2` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009789d04` | `0xfffffff0097c96f4` | `67 → 67` | `2` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff00978a160` | `0xfffffff0097c9b50` | `19 → 19` | `2` | — |
| `0xfffffff00977ad30` | `0xfffffff0097ba440` | `19 → 19` | `1` | `AppleT8110DART` |
| `0xfffffff00977ae04` | `0xfffffff0097ba514` | `18 → 18` | `1` | — |
| `0xfffffff00977ae74` | `0xfffffff0097ba584` | `19 → 19` | `1` | `AppleT8110DART` |
| `0xfffffff00977aec0` | `0xfffffff0097ba5d0` | `27 → 27` | `1` | — |
| `0xfffffff00977e4f4` | `0xfffffff0097bdc0c` | `13 → 13` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff00977f9f0` | `0xfffffff0097bf328` | `53 → 53` | `1` | — |
| `0xfffffff0097808d0` | `0xfffffff0097c0208` | `31 → 31` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009780cfc` | `0xfffffff0097c0634` | `43 → 43` | `1` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff0097818dc` | `0xfffffff0097c1214` | `80 → 80` | `1` | `%s-%d`, `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff0097824f0` | `0xfffffff0097c1e68` | `81 → 81` | `1` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009783ae8` | `0xfffffff0097c3460` | `13 → 13` | `1` | `/AppleT8110DART.h`, `(%s) %s:%u: REQUIRE failed` |
| … | … | … | … | _36 additional changed functions omitted_ |

<details>
<summary><i>View normalized instruction diffs (top 40 of 96)</i></summary>

##### `0xfffffff009781f94` → `0xfffffff0097c18cc` (125 → 141 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: VERIFY failed', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff009781fb8: ldrb w8, [x0, #0xc60]
- 0xfffffff009781fbc: tbz w8, #0x0, 0xfffffff009782140
+ 0xfffffff0097c18f4: tbz w8, #0x0, 0xfffffff0097c1ab8
  0xfffffff009781fc4: bl 0xfffffff00978ae70
- 0xfffffff009781fc8: tbz w0, #0x0, 0xfffffff00978214c
+ 0xfffffff0097c1900: tbz w0, #0x0, 0xfffffff0097c1ac4
  0xfffffff009781fcc: ldrb w8, [x19, #0xc66]
- 0xfffffff009781fd0: tbz w8, #0x0, 0xfffffff009782158
+ 0xfffffff0097c1908: tbz w8, #0x0, 0xfffffff0097c1ad0
  0xfffffff009781fe0: ldrb w8, [x19, #0xc64]
- 0xfffffff009781fe4: tbz w8, #0x0, 0xfffffff0097820fc
+ 0xfffffff0097c191c: tbz w8, #0x0, 0xfffffff0097c1a74
  0xfffffff009781fe8: ldrb w8, [x19, #0xc6d]
- 0xfffffff009781fec: tbz w8, #0x0, 0xfffffff009782000
+ 0xfffffff0097c1924: tbz w8, #0x0, 0xfffffff0097c1934
  0xfffffff009781ff0: adrp x8, 0xfffffff00b90e000
- 0xfffffff009781ff4: ldr x0, [x8, #0x448]
+ 0xfffffff0097c192c: add x8, x8, #0x960
+ 0xfffffff0097c1930: b 0xfffffff0097c194c
+ 0xfffffff0097c1934: mov w8, #0x16a0
+ 0xfffffff0097c1938: add x8, x19, x8
+ 0xfffffff0097c193c: ldrb w8, [x8]
+ 0xfffffff0097c1940: tbz w8, #0x0, 0xfffffff0097c1958
+ 0xfffffff0097c1944: mov w8, #0x16a8
+ 0xfffffff0097c1948: add x8, x19, x8
+ 0xfffffff0097c194c: ldr x0, [x8]
  0xfffffff009782014: bl 0xfffffff00978af70
- 0xfffffff009782018: cbnz w0, 0xfffffff009782164
+ 0xfffffff0097c1970: cbnz w0, 0xfffffff0097c1adc
  0xfffffff009782024: adrp x8, 0xfffffff00b90e000
- 0xfffffff009782028: ldr x0, [x8, #0x448]
+ 0xfffffff0097c1980: add x8, x8, #0x960
+ 0xfffffff0097c1984: b 0xfffffff0097c19a0
+ 0xfffffff0097c1988: mov w8, #0x16a0
+ 0xfffffff0097c198c: add x8, x19, x8
+ 0xfffffff0097c1990: ldrb w8, [x8]
+ 0xfffffff0097c1994: tbz w8, #0x0, 0xfffffff0097c19a8
+ 0xfffffff0097c1998: mov w8, #0x16a8
+ 0xfffffff0097c199c: add x8, x19, x8
+ 0xfffffff0097c19a0: ldr x0, [x8]
  ... (24 changed ops total, truncated)
```
##### `0xfffffff009783b60` → `0xfffffff0097c34d8` (498 → 498 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffff009783bec: lsr x13, x9, #14
- 0xfffffff009783bf0: add x10, x8, #0x8e8
+ 0xfffffff0097c3568: add x10, x8, #0x8f8
  0xfffffff009783bf8: stp x9, x10, [x29, #-0x90]
- 0xfffffff009783bfc: add x9, x8, #0x8c8
- 0xfffffff009783c00: add x8, x8, #0x8d8
+ 0xfffffff0097c3574: add x9, x8, #0x8d8
+ 0xfffffff0097c3578: add x8, x8, #0x8e8
  0xfffffff009783c04: stp x8, x9, [x29, #-0xa0]
- 0xfffffff009783c08: mov w8, #0x1908
+ 0xfffffff0097c3580: mov w8, #0x1918
  0xfffffff009783c10: add x23, x21, #0x20
- 0xfffffff009783c14: mov w8, #0x1928
+ 0xfffffff0097c358c: mov w8, #0x1938
  0xfffffff009783c1c: add x28, x21, #0x30
- 0xfffffff009783c20: mov w8, #0x1890
+ 0xfffffff0097c3598: mov w8, #0x18a0
  0xfffffff009783c24: add x8, x19, x8
- 0xfffffff009783c28: mov w9, #0x1848
+ 0xfffffff0097c35a0: mov w9, #0x1858
  0xfffffff009783c3c: str w9, [sp, #0x94]
- 0xfffffff009783c40: mov w9, #0x1850
+ 0xfffffff0097c35b8: mov w9, #0x1860
  0xfffffff009783c48: str x9, [sp, #0x78]
- 0xfffffff009783c4c: mov w9, #0x1858
+ 0xfffffff0097c35c4: mov w9, #0x1868
  0xfffffff009783c54: str x9, [sp, #0x80]
- 0xfffffff009783c58: mov w9, #0x1810
+ 0xfffffff0097c35d0: mov w9, #0x1820
  0xfffffff009783c84: tst w12, #0x8
- 0xfffffff009783c88: mov w9, #0x1830
+ 0xfffffff0097c3600: mov w9, #0x1840
+ 0xfffffff0097c3604: mov w10, #0x1838
+ 0xfffffff0097c3608: csel x9, x10, x9, eq
+ 0xfffffff0097c360c: tst w12, #0xc
+ 0xfffffff0097c3610: mov w10, #0x1830
+ 0xfffffff0097c3614: csel x9, x10, x9, eq
+ 0xfffffff0097c3618: tst w12, #0xe
  0xfffffff009783c90: csel x9, x10, x9, eq
- 0xfffffff009783c94: tst w12, #0xc
- 0xfffffff009783c98: mov w10, #0x1820
- 0xfffffff009783c9c: csel x9, x10, x9, eq
- 0xfffffff009783ca0: tst w12, #0xe
- 0xfffffff009783ca4: mov w10, #0x1818
- 0xfffffff009783ca8: csel x9, x10, x9, eq
  ... (23 changed ops total, truncated)
```
##### `0xfffffff00977f580` → `0xfffffff0097bee78` (256 → 272 instrs — refs: '_prepareForPowerDown', 'AppleT8110DART', '(%s) %s::%s: TLIMITs clamped. Client reset required!\n')
```diff
  0xfffffff00977f5b8: bl 0xfffffff00978ae70
- 0xfffffff00977f5bc: tbz w0, #0x0, 0xfffffff00977f90c
+ 0xfffffff0097beeb4: tbz w0, #0x0, 0xfffffff0097bf244
  0xfffffff00977f5c0: ldrb w8, [x19, #0xc60]
- 0xfffffff00977f5c4: tbz w8, #0x0, 0xfffffff00977f918
+ 0xfffffff0097beebc: tbz w8, #0x0, 0xfffffff0097bf250
  0xfffffff00977f5d0: ldrb w8, [x19, #0xc67]
- 0xfffffff00977f5d4: tbnz w8, #0x0, 0xfffffff00977f924
+ 0xfffffff0097beecc: tbnz w8, #0x0, 0xfffffff0097bf25c
  0xfffffff00977f5fc: bl 0xfffffff00978af70
- 0xfffffff00977f600: cbnz w0, 0xfffffff00977f96c
+ 0xfffffff0097beef8: cbnz w0, 0xfffffff0097bf2a4
  0xfffffff00977f6a4: cmp x24, #0x4
- 0xfffffff00977f6a8: b.hs 0xfffffff00977f8dc
+ 0xfffffff0097befa0: b.hs 0xfffffff0097bf214
  0xfffffff00977f6d0: cmp x24, #0x2
- 0xfffffff00977f6d4: b.hs 0xfffffff00977f8d0
+ 0xfffffff0097befcc: b.hs 0xfffffff0097bf208
  0xfffffff00977f70c: b 0xfffffff00977f728
- 0xfffffff00977f710: cbnz x24, 0xfffffff00977f8e8
+ 0xfffffff0097bf008: cbnz x24, 0xfffffff0097bf220
  0xfffffff00977f7f0: ldr x8, [x19, #0xc30]
- 0xfffffff00977f7f4: mov w9, #0xd35
- 0xfffffff00977f7f8: b 0xfffffff00977f974
+ 0xfffffff0097bf0ec: mov w9, #0xd46
+ 0xfffffff0097bf0f0: b 0xfffffff0097bf2ac
  0xfffffff00977f800: cmp w21, w8
- 0xfffffff00977f804: b.hs 0xfffffff00977f93c
+ 0xfffffff0097bf0fc: b.hs 0xfffffff0097bf274
  0xfffffff00977f808: ldrb w8, [x19, #0xc69]
- 0xfffffff00977f80c: tbnz w8, #0x0, 0xfffffff00977f89c
+ 0xfffffff0097bf104: tbnz w8, #0x0, 0xfffffff0097bf1d4
  0xfffffff00977f818: adrp x8, 0xfffffff00b90e000
- 0xfffffff00977f81c: ldr x0, [x8, #0x448]
+ 0xfffffff0097bf114: add x8, x8, #0x960
+ 0xfffffff0097bf118: b 0xfffffff0097bf134
+ 0xfffffff0097bf11c: mov w8, #0x16a0
+ 0xfffffff0097bf120: add x8, x19, x8
+ 0xfffffff0097bf124: ldrb w8, [x8]
+ 0xfffffff0097bf128: tbz w8, #0x0, 0xfffffff0097bf13c
+ 0xfffffff0097bf12c: mov w8, #0x16a8
+ 0xfffffff0097bf130: add x8, x19, x8
+ 0xfffffff0097bf134: ldr x0, [x8]
  ... (20 changed ops total, truncated)
```
##### `0xfffffff00977aff8` → `0xfffffff0097ba708` (662 → 664 instrs — refs: 'start', 'AppleT8110DART', '(%s) %s::%s: Full state capture log option ignored -- requir')
```diff
  0xfffffff00977b090: blraa x8, x17
- 0xfffffff00977b094: tbz w0, #0x0, 0xfffffff00977b9e0
+ 0xfffffff0097ba7a4: tbz w0, #0x0, 0xfffffff0097bb0f8
  0xfffffff00977b124: str x0, [x19, #0xc28]
- 0xfffffff00977b128: cbz x0, 0xfffffff00977b9ec
+ 0xfffffff0097ba838: cbz x0, 0xfffffff0097bb104
  0xfffffff00977b174: bl 0xfffffff00978ae20
- 0xfffffff00977b178: cbz x0, 0xfffffff00977b9f8
+ 0xfffffff0097ba888: cbz x0, 0xfffffff0097bb110
  0xfffffff00977b19c: cmp w0, #0x4
- 0xfffffff00977b1a0: b.ne 0xfffffff00977ba04
+ 0xfffffff0097ba8b0: b.ne 0xfffffff0097bb11c
  0xfffffff00977b214: bl 0xfffffff00978ae20
- 0xfffffff00977b218: cbz x0, 0xfffffff00977ba10
+ 0xfffffff0097ba928: cbz x0, 0xfffffff0097bb128
  0xfffffff00977b248: ccmp w9, #0x0, #0x0, ls
- 0xfffffff00977b24c: b.ne 0xfffffff00977ba1c
+ 0xfffffff0097ba95c: b.ne 0xfffffff0097bb134
  0xfffffff00977b2e4: cmp w16, w14
- 0xfffffff00977b2e8: b.ne 0xfffffff00977b9a0
- 0xfffffff00977b2ec: ldr w16, [x19, #0x17b0]
+ 0xfffffff0097ba9f8: b.ne 0xfffffff0097bb0b8
+ 0xfffffff0097ba9fc: ldr w16, [x19, #0x17c0]
  0xfffffff00977b2f0: cmp w16, #0x2
- 0xfffffff00977b2f4: b.hs 0xfffffff00977b988
+ 0xfffffff0097baa04: b.hs 0xfffffff0097bb0a0
  0xfffffff00977b2f8: add w3, w16, #0x1
- 0xfffffff00977b2fc: str w3, [x19, #0x17b0]
+ 0xfffffff0097baa0c: str w3, [x19, #0x17c0]
  0xfffffff00977b32c: cmp w16, w1
- 0xfffffff00977b330: b.ne 0xfffffff00977b9a0
- 0xfffffff00977b334: ldr w16, [x19, #0x16a4]
+ 0xfffffff0097baa40: b.ne 0xfffffff0097bb0b8
+ 0xfffffff0097baa44: ldr w16, [x19, #0x16b0]
  0xfffffff00977b338: cmp w16, #0x4
- 0xfffffff00977b33c: b.hs 0xfffffff00977b970
+ 0xfffffff0097baa4c: b.hs 0xfffffff0097bb088
  0xfffffff00977b340: add w3, w16, #0x1
- 0xfffffff00977b344: str w3, [x19, #0x16a4]
+ 0xfffffff0097baa54: str w3, [x19, #0x16b0]
  ... (14 changed ops total, truncated)
```
##### `0xfffffff00977ba50` → `0xfffffff0097bb168` (1094 → 1094 instrs — refs: 'sids', 'bypass', 'bypass-address')
```diff
  0xfffffff00977c1b8: cbz x0, 0xfffffff00977c1c4
- 0xfffffff00977c1bc: ldr w8, [x19, #0x16a4]
+ 0xfffffff0097bb8d4: ldr w8, [x19, #0x16b0]
  0xfffffff00977c2a0: ldr w8, [x19, #0x14d8]
- 0xfffffff00977c2a4: ldr w9, [x19, #0x16a4]
+ 0xfffffff0097bb9bc: ldr w9, [x19, #0x16b0]
  0xfffffff00977c2a8: add w8, w9, w8
- 0xfffffff00977c2ac: ldr w9, [x19, #0x1728]
- 0xfffffff00977c2b0: ldr w10, [x19, #0x17b0]
+ 0xfffffff0097bb9c4: ldr w9, [x19, #0x1738]
+ 0xfffffff0097bb9c8: ldr w10, [x19, #0x17c0]
  0xfffffff00977c2b8: add w8, w8, w9
- 0xfffffff00977c2bc: ldr w9, [x19, #0x17b4]
- 0xfffffff00977c2c0: ldr w10, [x19, #0x17b8]
+ 0xfffffff0097bb9d4: ldr w9, [x19, #0x17c4]
+ 0xfffffff0097bb9d8: ldr w10, [x19, #0x17c8]
  0xfffffff00977c710: bl 0xfffffff00978aed0
- 0xfffffff00977c714: str x0, [x19, #0x17f0]
+ 0xfffffff0097bbe2c: str x0, [x19, #0x1800]
  0xfffffff00977c724: bl 0xfffffff00978aed0
- 0xfffffff00977c728: str x0, [x19, #0x17f8]
+ 0xfffffff0097bbe40: str x0, [x19, #0x1808]
  0xfffffff00977c738: bl 0xfffffff00978aed0
- 0xfffffff00977c73c: str x0, [x19, #0x1800]
+ 0xfffffff0097bbe54: str x0, [x19, #0x1810]
  0xfffffff00977c74c: bl 0xfffffff00978aed0
- 0xfffffff00977c750: str x0, [x19, #0x1808]
+ 0xfffffff0097bbe68: str x0, [x19, #0x1818]
  0xfffffff00977c760: bl 0xfffffff00978aed0
- 0xfffffff00977c764: str x0, [x19, #0x1810]
+ 0xfffffff0097bbe7c: str x0, [x19, #0x1820]
  0xfffffff00977c774: bl 0xfffffff00978aed0
- 0xfffffff00977c778: str x0, [x19, #0x1818]
+ 0xfffffff0097bbe90: str x0, [x19, #0x1828]
  0xfffffff00977c788: bl 0xfffffff00978aed0
- 0xfffffff00977c78c: str x0, [x19, #0x1820]
+ 0xfffffff0097bbea4: str x0, [x19, #0x1830]
  0xfffffff00977c79c: bl 0xfffffff00978aed0
- 0xfffffff00977c7a0: str x0, [x19, #0x1828]
+ 0xfffffff0097bbeb8: str x0, [x19, #0x1838]
  ... (14 changed ops total, truncated)
```
##### `0xfffffff00977cb68` → `0xfffffff0097bc280` (1457 → 1457 instrs — refs: 'protection-granularity', 'vm-size', 'vm-base')
```diff
  0xfffffff00977ce84: ldr x8, [x19, #0xc30]
- 0xfffffff00977ce88: mov w9, #0xe3d
+ 0xfffffff0097bc5a0: mov w9, #0xe4a
  0xfffffff00977d208: ldr x8, [x19, #0xc30]
- 0xfffffff00977d20c: mov w9, #0xeb8
+ 0xfffffff0097bc924: mov w9, #0xec5
  0xfffffff00977d60c: ldr x8, [x19, #0xc30]
- 0xfffffff00977d610: mov w9, #0xf1d
+ 0xfffffff0097bcd28: mov w9, #0xf2a
  0xfffffff00977d6bc: ldr x8, [x19, #0xc30]
- 0xfffffff00977d6c0: mov w9, #0xf26
+ 0xfffffff0097bcdd8: mov w9, #0xf33
  0xfffffff00977d768: ldr x8, [x19, #0xc30]
- 0xfffffff00977d76c: mov w9, #0xf2d
+ 0xfffffff0097bce84: mov w9, #0xf3a
  0xfffffff00977def4: ldp x13, x12, [x12]
- 0xfffffff00977def8: mov w14, #0x103e
+ 0xfffffff0097bd610: mov w14, #0x104b
  0xfffffff00977df24: ldr x8, [x19, #0xc30]
- 0xfffffff00977df28: mov w9, #0xfc2
+ 0xfffffff0097bd640: mov w9, #0xfcf
  0xfffffff00977df38: ldr x8, [x19, #0xc30]
- 0xfffffff00977df3c: mov w9, #0xfa3
+ 0xfffffff0097bd654: mov w9, #0xfb0
  0xfffffff00977df44: ldr x8, [x19, #0xc30]
- 0xfffffff00977df48: mov w9, #0xf0a
+ 0xfffffff0097bd660: mov w9, #0xf17
  0xfffffff00977df50: ldr x8, [x19, #0xc30]
- 0xfffffff00977df54: mov w9, #0xf3f
+ 0xfffffff0097bd66c: mov w9, #0xf4c
  0xfffffff00977df5c: ldr x8, [x19, #0xc30]
- 0xfffffff00977df60: mov w9, #0xfe7
+ 0xfffffff0097bd678: mov w9, #0xff4
  0xfffffff00977df68: ldr x8, [x19, #0xc30]
- 0xfffffff00977df6c: mov w9, #0x102f
+ 0xfffffff0097bd684: mov w9, #0x103c
  0xfffffff00977df74: ldr x8, [x19, #0xc30]
- 0xfffffff00977df78: mov w9, #0xfde
+ 0xfffffff0097bd690: mov w9, #0xfeb
  0xfffffff00977df88: cbnz w9, 0xfffffff00977dffc
- 0xfffffff00977df8c: mov w9, #0xf47
+ 0xfffffff0097bd6a4: mov w9, #0xf54
  ... (14 changed ops total, truncated)
```
##### `0xfffffff00977e6b8` → `0xfffffff0097bddd0` (633 → 633 instrs — refs: 'dual-vc-llt-workaround-%d', 'filter-data-instance-%d', 'dapf-instance-%d')
```diff
  0xfffffff00977e72c: mov x8, #0x0
- 0xfffffff00977e730: mov w9, #0x1730
+ 0xfffffff0097bde48: mov w9, #0x1740
  0xfffffff00977e7c8: mov x21, x0
- 0xfffffff00977e7cc: ldr w8, [x19, #0x1728]
+ 0xfffffff0097bdee4: ldr w8, [x19, #0x1738]
  0xfffffff00977e9fc: bl 0xfffffff00978aed0
- 0xfffffff00977ea00: mov w8, #0x1730
+ 0xfffffff0097be118: mov w8, #0x1740
  0xfffffff00977ef10: ldr x8, [x19, #0xc30]
- 0xfffffff00977ef14: mov w9, #0x12a7
+ 0xfffffff0097be62c: mov w9, #0x12b4
  0xfffffff00977ef38: ldp x10, x11, [x11]
- 0xfffffff00977ef3c: mov w12, #0x12d3
+ 0xfffffff0097be654: mov w12, #0x12e0
  0xfffffff00977ef64: ldp x11, x10, [x13, #0x8]
- 0xfffffff00977ef68: mov w12, #0x1358
+ 0xfffffff0097be680: mov w12, #0x1365
  0xfffffff00977ef90: ldr x8, [x19, #0xc30]
- 0xfffffff00977ef94: mov w9, #0x1319
+ 0xfffffff0097be6ac: mov w9, #0x1326
  0xfffffff00977ef9c: ldr x8, [x19, #0xc30]
- 0xfffffff00977efa0: mov w9, #0x134c
+ 0xfffffff0097be6b8: mov w9, #0x1359
  0xfffffff00977efa8: ldr x8, [x19, #0xc30]
- 0xfffffff00977efac: mov w9, #0x1348
+ 0xfffffff0097be6c4: mov w9, #0x1355
  0xfffffff00977efb4: ldr x8, [x19, #0xc30]
- 0xfffffff00977efb8: mov w9, #0x1353
+ 0xfffffff0097be6d0: mov w9, #0x1360
  0xfffffff00977efd8: ldr x8, [x19, #0xc30]
- 0xfffffff00977efdc: mov w9, #0x12a3
+ 0xfffffff0097be6f4: mov w9, #0x12b0
  0xfffffff00977efe4: ldr x8, [x19, #0xc30]
- 0xfffffff00977efe8: mov w9, #0x12dc
+ 0xfffffff0097be700: mov w9, #0x12e9
  0xfffffff00977f010: ldr x8, [x19, #0xc30]
- 0xfffffff00977f014: mov w9, #0x12b0
+ 0xfffffff0097be72c: mov w9, #0x12bd
  0xfffffff00977f01c: ldr x8, [x19, #0xc30]
- 0xfffffff00977f020: mov w9, #0x12ea
+ 0xfffffff0097be738: mov w9, #0x12f7
  ... (14 changed ops total, truncated)
```
##### `0xfffffff009782ffc` → `0xfffffff0097c2974` (416 → 416 instrs — refs: 'SMMU', 'DART', ' after shutdown')
```diff
  0xfffffff0097831a8: mov w9, #0x4000
- 0xfffffff0097831ac: mov w10, #0x1890
+ 0xfffffff0097c2b24: mov w10, #0x18a0
  0xfffffff0097831e0: mov w9, #0x1
- 0xfffffff0097831e4: mov w10, #0x1818
+ 0xfffffff0097c2b5c: mov w10, #0x1828
  0xfffffff009783204: mov w9, #0x2
- 0xfffffff009783208: mov w10, #0x1820
+ 0xfffffff0097c2b80: mov w10, #0x1830
  0xfffffff009783228: mov w9, #0x4
- 0xfffffff00978322c: mov w10, #0x1828
+ 0xfffffff0097c2ba4: mov w10, #0x1838
  0xfffffff00978324c: mov w8, #0x1
- 0xfffffff009783250: mov w10, #0x1830
+ 0xfffffff0097c2bc8: mov w10, #0x1840
  0xfffffff009783334: mov w8, #0x1
- 0xfffffff009783338: mov w10, #0x1838
+ 0xfffffff0097c2cb0: mov w10, #0x1848
  0xfffffff009783354: ldrsw x16, [x17, x16, lsl #2]
- 0xfffffff009783358: adr x17, 0xfffffff009783358
+ 0xfffffff0097c2cd0: adr x17, 0xfffffff0097c2cd0
  0xfffffff009783368: mov w9, #0x20
- 0xfffffff00978336c: mov w10, #0x1840
+ 0xfffffff0097c2ce4: mov w10, #0x1850
  0xfffffff009783380: mov w9, #0x2000
- 0xfffffff009783384: mov w10, #0x1888
+ 0xfffffff0097c2cfc: mov w10, #0x1898
  0xfffffff009783398: mov w9, #0x800
- 0xfffffff00978339c: mov w10, #0x1878
+ 0xfffffff0097c2d14: mov w10, #0x1888
  0xfffffff0097833c4: mov w9, #0x100000
- 0xfffffff0097833c8: mov w10, #0x18a8
+ 0xfffffff0097c2d40: mov w10, #0x18b8
  0xfffffff0097833dc: mov w9, #0x1000
- 0xfffffff0097833e0: mov w10, #0x1880
+ 0xfffffff0097c2d58: mov w10, #0x1890
  0xfffffff0097833f8: mov w9, #0x400
- 0xfffffff0097833fc: mov w10, #0x1870
+ 0xfffffff0097c2d74: mov w10, #0x1880
  0xfffffff009783414: mov w9, #0x80
- 0xfffffff009783418: mov w10, #0x1858
+ 0xfffffff0097c2d90: mov w10, #0x1868
  ... (14 changed ops total, truncated)
```
##### `0xfffffff009788a58` → `0xfffffff0097c83d0` (230 → 230 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed', '/AppleT8110DART.cpp')
```diff
  0xfffffff009788a68: add x29, sp, #0x20
- 0xfffffff009788a6c: mov w8, #0x1730
+ 0xfffffff0097c83e4: mov w8, #0x1740
  0xfffffff009788b14: mov w14, #0x70
- 0xfffffff009788b18: ldr w16, [x0, #0x1728]
+ 0xfffffff0097c8490: ldr w16, [x0, #0x1738]
  0xfffffff009788b78: mov x3, x9
- 0xfffffff009788b7c: ldr w16, [x0, #0x1728]
+ 0xfffffff0097c84f4: ldr w16, [x0, #0x1738]
  0xfffffff009788bd8: mov x3, x9
- 0xfffffff009788bdc: ldr w16, [x0, #0x1728]
+ 0xfffffff0097c8554: ldr w16, [x0, #0x1738]
  0xfffffff009788c38: mov x3, x9
- 0xfffffff009788c3c: ldr w16, [x0, #0x1728]
+ 0xfffffff0097c85b4: ldr w16, [x0, #0x1738]
  0xfffffff009788c98: mov x3, x9
- 0xfffffff009788c9c: ldr w16, [x0, #0x1728]
+ 0xfffffff0097c8614: ldr w16, [x0, #0x1738]
  0xfffffff009788d04: orr x4, x15, x14, lsl #4
- 0xfffffff009788d08: ldr w16, [x0, #0x1728]
+ 0xfffffff0097c8680: ldr w16, [x0, #0x1738]
  0xfffffff009788d70: ldr x8, [x0, #0xc30]
- 0xfffffff009788d74: mov w9, #0x4f0
+ 0xfffffff0097c86ec: mov w9, #0x4f3
  0xfffffff009788d94: ldr x8, [x0, #0xc30]
- 0xfffffff009788d98: mov w9, #0x4e9
+ 0xfffffff0097c8710: mov w9, #0x4ec
  0xfffffff009788da0: ldr x8, [x0, #0xc30]
- 0xfffffff009788da4: mov w9, #0x4ea
+ 0xfffffff0097c871c: mov w9, #0x4ed
  0xfffffff009788dac: ldr x8, [x0, #0xc30]
- 0xfffffff009788db0: mov w9, #0x4eb
+ 0xfffffff0097c8728: mov w9, #0x4ee
  0xfffffff009788db8: ldr x8, [x0, #0xc30]
- 0xfffffff009788dbc: mov w9, #0x4ec
+ 0xfffffff0097c8734: mov w9, #0x4ef
  0xfffffff009788dc4: ldr x8, [x0, #0xc30]
- 0xfffffff009788dc8: mov w9, #0x4ed
+ 0xfffffff0097c8740: mov w9, #0x4f0
  0xfffffff009788dd0: ldr x8, [x0, #0xc30]
- 0xfffffff009788dd4: mov w9, #0x13f2
+ 0xfffffff0097c874c: mov w9, #0x13ff
  ... (14 changed ops total, truncated)
```
##### `0xfffffff009785ce8` → `0xfffffff0097c5660` (178 → 178 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed', '/AppleT8110DART.cpp')
```diff
  0xfffffff009785d28: stp q0, q0, [sp, #0x20]
- 0xfffffff009785d2c: ldr w8, [x0, #0x16a4]
+ 0xfffffff0097c56a4: ldr w8, [x0, #0x16b0]
  0xfffffff009785d34: mov x9, #0x0
- 0xfffffff009785d38: mov w10, #0x16a8
+ 0xfffffff0097c56b0: mov w10, #0x16b8
  0xfffffff009785d88: mov x20, #0x0
- 0xfffffff009785d8c: mov w8, #0x16a8
+ 0xfffffff0097c5704: mov w8, #0x16b8
  0xfffffff009785db4: cbnz w0, 0xfffffff009785f98
- 0xfffffff009785db8: ldr w8, [x19, #0x16a4]
+ 0xfffffff0097c5730: ldr w8, [x19, #0x16b0]
  0xfffffff009785ef0: str x8, [x9, #0x8]
- 0xfffffff009785ef4: ldr w8, [x19, #0x16a4]
+ 0xfffffff0097c586c: ldr w8, [x19, #0x16b0]
  0xfffffff009785f50: ldr x8, [x19, #0xc30]
- 0xfffffff009785f54: mov w9, #0x4b9
+ 0xfffffff0097c58cc: mov w9, #0x4bc
  0xfffffff009785f5c: ldr x8, [x19, #0xc30]
- 0xfffffff009785f60: mov w9, #0x4b8
+ 0xfffffff0097c58d8: mov w9, #0x4bb
  0xfffffff009785f68: ldr x8, [x19, #0xc30]
- 0xfffffff009785f6c: mov w9, #0x4b7
+ 0xfffffff0097c58e4: mov w9, #0x4ba
  0xfffffff009785f74: ldr x8, [x19, #0xc30]
- 0xfffffff009785f78: mov w9, #0x4b6
+ 0xfffffff0097c58f0: mov w9, #0x4b9
  0xfffffff009785f98: ldr x8, [x19, #0xc30]
- 0xfffffff009785f9c: mov w9, #0x14a6
+ 0xfffffff0097c5914: mov w9, #0x14b3
```
##### `0xfffffff00977f09c` → `0xfffffff0097be7b4` (132 → 132 instrs — refs: 'clock-protection-slice-index', 'dart-ungang-shared-ps', '/AppleT8110DART.cpp')
```diff
  0xfffffff00977f0b8: movi.2d v0, #0000000000000000
+ 0xfffffff0097be7d4: str q0, [x0, #0x17f0]
  0xfffffff00977f0c0: str q0, [x0, #0x17d0]
- 0xfffffff00977f0c4: str q0, [x0, #0x17c0]
  0xfffffff00977f0d4: mov x19, x0
- 0xfffffff00977f0d8: ldr w8, [x0, #0x17b0]
+ 0xfffffff0097be7f0: ldr w8, [x0, #0x17c0]
  0xfffffff00977f14c: ldr w9, [x19, #0x14d8]
- 0xfffffff00977f150: ldr w10, [x19, #0x17b0]
+ 0xfffffff0097be868: ldr w10, [x19, #0x17c0]
  0xfffffff00977f17c: blraa x8, x16
- 0xfffffff00977f180: ldr w14, [x19, #0x17b0]
+ 0xfffffff0097be898: ldr w14, [x19, #0x17c0]
  0xfffffff00977f1fc: b.ne 0xfffffff00977f1c8
- 0xfffffff00977f200: ldr w14, [x19, #0x17b0]
+ 0xfffffff0097be918: ldr w14, [x19, #0x17c0]
  0xfffffff00977f274: ldr x8, [x19, #0xc30]
- 0xfffffff00977f278: mov w9, #0x14e7
+ 0xfffffff0097be990: mov w9, #0x14f4
  0xfffffff00977f2a0: ldr x8, [x19, #0xc30]
- 0xfffffff00977f2a4: mov w9, #0x14dd
+ 0xfffffff0097be9bc: mov w9, #0x14ea
```
##### `0xfffffff00978104c` → `0xfffffff0097c0984` (177 → 177 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffff009781270: ldr x8, [x19, #0xc30]
- 0xfffffff009781274: mov w9, #0x3d1
+ 0xfffffff0097c0bac: mov w9, #0x3e6
  0xfffffff00978127c: ldr x8, [x19, #0xc30]
- 0xfffffff009781280: mov w9, #0x3cc
+ 0xfffffff0097c0bb8: mov w9, #0x3e1
  0xfffffff009781288: ldr x8, [x19, #0xc30]
- 0xfffffff00978128c: mov w9, #0x3d0
+ 0xfffffff0097c0bc4: mov w9, #0x3e5
  0xfffffff009781294: ldr x8, [x19, #0xc30]
- 0xfffffff009781298: mov w9, #0x3d5
+ 0xfffffff0097c0bd0: mov w9, #0x3ea
  0xfffffff0097812b0: ldr x8, [x19, #0xc30]
- 0xfffffff0097812b4: mov w9, #0x3fa
+ 0xfffffff0097c0bec: mov w9, #0x40f
  0xfffffff0097812d4: ldr x8, [x19, #0xc30]
- 0xfffffff0097812d8: mov w9, #0x3ff
+ 0xfffffff0097c0c10: mov w9, #0x414
  0xfffffff0097812f8: ldr x8, [x19, #0xc30]
- 0xfffffff0097812fc: mov w9, #0x3ef
+ 0xfffffff0097c0c34: mov w9, #0x404
  0xfffffff009781304: ldr x8, [x19, #0xc30]
- 0xfffffff009781308: mov w9, #0x3f3
+ 0xfffffff0097c0c40: mov w9, #0x408
```
##### `0xfffffff009784acc` → `0xfffffff0097c4444` (340 → 340 instrs — refs: 'AppleT8110DART.cpp', 'no ', '"%s (%p): Secondary exception DART instance %u %sSID %d" @%s')
```diff
  0xfffffff009784c28: ldr x8, [x19, #0xc30]
- 0xfffffff009784c2c: mov w9, #0xade
+ 0xfffffff0097c45a4: mov w9, #0xaf3
  0xfffffff009784f14: ldr x8, [x19, #0xc30]
- 0xfffffff009784f18: mov w9, #0xabc
+ 0xfffffff0097c4890: mov w9, #0xad1
  0xfffffff009784f20: ldr x8, [x19, #0xc30]
- 0xfffffff009784f24: mov w9, #0xabd
+ 0xfffffff0097c489c: mov w9, #0xad2
  0xfffffff009784f2c: ldr x8, [x19, #0xc30]
- 0xfffffff009784f30: mov w9, #0xabe
+ 0xfffffff0097c48a8: mov w9, #0xad3
  0xfffffff009784f38: ldr x8, [x19, #0xc30]
- 0xfffffff009784f3c: mov w9, #0xabf
+ 0xfffffff0097c48b4: mov w9, #0xad4
  0xfffffff009784f60: ldr x8, [x19, #0xc30]
- 0xfffffff009784f64: mov w9, #0xae1
+ 0xfffffff0097c48dc: mov w9, #0xaf6
  0xfffffff009784f84: ldr x8, [x19, #0xc30]
- 0xfffffff009784f88: mov w9, #0xb02
+ 0xfffffff0097c4900: mov w9, #0xb17
  0xfffffff009784fdc: ldr x8, [x28]
- 0xfffffff009784fe0: mov w9, #0xb2c
+ 0xfffffff0097c4958: mov w9, #0xb41
```
##### `0xfffffff00978094c` → `0xfffffff0097c0284` (159 → 159 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff009780a64: b.lo 0xfffffff009780a4c
- 0xfffffff009780a68: ldr w8, [x19, #0x16a4]
+ 0xfffffff0097c03a0: ldr w8, [x19, #0x16b0]
  0xfffffff009780a80: add w20, w20, #0x1
- 0xfffffff009780a84: ldr w8, [x19, #0x16a4]
+ 0xfffffff0097c03bc: ldr w8, [x19, #0x16b0]
  0xfffffff009780a8c: b.lo 0xfffffff009780a74
- 0xfffffff009780a90: ldr w8, [x19, #0x1728]
+ 0xfffffff0097c03c8: ldr w8, [x19, #0x1738]
  0xfffffff009780aa8: add w20, w20, #0x1
- 0xfffffff009780aac: ldr w8, [x19, #0x1728]
+ 0xfffffff0097c03e4: ldr w8, [x19, #0x1738]
  0xfffffff009780b98: ldr x8, [x19, #0xc30]
- 0xfffffff009780b9c: mov w9, #0xcaf
+ 0xfffffff0097c04d4: mov w9, #0xcc4
  0xfffffff009780bbc: ldr x8, [x19, #0xc30]
- 0xfffffff009780bc0: mov w9, #0xc98
+ 0xfffffff0097c04f8: mov w9, #0xcad
```
##### `0xfffffff009781310` → `0xfffffff0097c0c48` (189 → 189 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffff00978150c: ldr x8, [x19, #0xc30]
- 0xfffffff009781510: mov w9, #0x40e
+ 0xfffffff0097c0e48: mov w9, #0x423
  0xfffffff009781540: ldr x8, [x19, #0xc30]
- 0xfffffff009781544: mov w9, #0x439
+ 0xfffffff0097c0e7c: mov w9, #0x44e
  0xfffffff009781568: ldr x8, [x19, #0xc30]
- 0xfffffff00978156c: mov w9, #0x45d
+ 0xfffffff0097c0ea4: mov w9, #0x472
  0xfffffff00978158c: ldr x8, [x19, #0xc30]
- 0xfffffff009781590: mov w9, #0x424
+ 0xfffffff0097c0ec8: mov w9, #0x439
  0xfffffff0097815c0: ldr x8, [x19, #0xc30]
- 0xfffffff0097815c4: mov w9, #0x434
+ 0xfffffff0097c0efc: mov w9, #0x449
  0xfffffff0097815d4: add x9, x9, #0x7f1
- 0xfffffff0097815d8: mov w10, #0x445
+ 0xfffffff0097c0f10: mov w10, #0x45a
```
##### `0xfffffff009782188` → `0xfffffff0097c1b00` (216 → 216 instrs — refs: 'AppleT8110DART.cpp', '"%s (%p): Segment table changed: md %p page %#x segmentRefs[', '/AppleT8110DART.cpp')
```diff
  0xfffffff009782414: ldr x8, [x19, #0xc30]
- 0xfffffff009782418: mov w9, #0x62d
+ 0xfffffff0097c1d90: mov w9, #0x642
  0xfffffff009782420: ldr x8, [x19, #0xc30]
- 0xfffffff009782424: mov w9, #0x667
+ 0xfffffff0097c1d9c: mov w9, #0x67c
  0xfffffff00978242c: ldr x8, [x19, #0xc30]
- 0xfffffff009782430: mov w9, #0x62f
+ 0xfffffff0097c1da8: mov w9, #0x644
  0xfffffff009782454: ldr x9, [x12]
- 0xfffffff009782458: mov w11, #0x673
+ 0xfffffff0097c1dd0: mov w11, #0x688
  0xfffffff009782488: ldr x8, [x19, #0xc30]
- 0xfffffff00978248c: mov w9, #0x655
+ 0xfffffff0097c1e04: mov w9, #0x66a
  0xfffffff0097824b8: ldr x10, [x11]
- 0xfffffff0097824bc: mov w12, #0x65b
+ 0xfffffff0097c1e34: mov w12, #0x670
```
##### `0xfffffff00977e528` → `0xfffffff0097bdc40` (100 → 100 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff00977e568: mov x8, #0x0
- 0xfffffff00977e56c: mov w9, #0x16a8
+ 0xfffffff0097bdc84: mov w9, #0x16b8
  0xfffffff00977e5a8: bl 0xfffffff00978aed0
- 0xfffffff00977e5ac: mov w8, #0x16a8
+ 0xfffffff0097bdcc4: mov w8, #0x16b8
  0xfffffff00977e67c: ldr x8, [x20, #0xc30]
- 0xfffffff00977e680: mov w9, #0x142e
+ 0xfffffff0097bdd98: mov w9, #0x143b
  0xfffffff00977e6a0: ldr x8, [x20, #0xc30]
- 0xfffffff00977e6a4: mov w9, #0x142a
+ 0xfffffff0097bddbc: mov w9, #0x1437
  0xfffffff00977e6ac: ldr x8, [x20, #0xc30]
- 0xfffffff00977e6b0: mov w9, #0x1435
+ 0xfffffff0097bddc8: mov w9, #0x1442
```
##### `0xfffffff0097803a0` → `0xfffffff0097bfcd8` (109 → 109 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffff0097804e4: ldr x8, [x19, #0xc30]
- 0xfffffff0097804e8: mov w9, #0x270
+ 0xfffffff0097bfe20: mov w9, #0x285
  0xfffffff0097804f0: ldr x8, [x19, #0xc30]
- 0xfffffff0097804f4: mov w9, #0x279
+ 0xfffffff0097bfe2c: mov w9, #0x28e
  0xfffffff0097804fc: ldr x8, [x19, #0xc30]
- 0xfffffff009780500: mov w9, #0x27a
+ 0xfffffff0097bfe38: mov w9, #0x28f
  0xfffffff009780508: ldr x8, [x19, #0xc30]
- 0xfffffff00978050c: mov w9, #0x27b
+ 0xfffffff0097bfe44: mov w9, #0x290
  0xfffffff00978052c: ldr x8, [x19, #0xc30]
- 0xfffffff009780530: mov w9, #0x26c
+ 0xfffffff0097bfe68: mov w9, #0x281
```
##### `0xfffffff009780da8` → `0xfffffff0097c06e0` (144 → 144 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffff009780f6c: ldr x8, [x19, #0xc30]
- 0xfffffff009780f70: mov w9, #0x391
+ 0xfffffff0097c08a8: mov w9, #0x3a6
  0xfffffff009780f88: ldr x8, [x19, #0xc30]
- 0xfffffff009780f8c: mov w9, #0x3b6
+ 0xfffffff0097c08c4: mov w9, #0x3cb
  0xfffffff009780fac: ldr x8, [x19, #0xc30]
- 0xfffffff009780fb0: mov w9, #0x3bb
+ 0xfffffff0097c08e8: mov w9, #0x3d0
  0xfffffff009780fd0: ldr x8, [x19, #0xc30]
- 0xfffffff009780fd4: mov w9, #0x3ab
+ 0xfffffff0097c090c: mov w9, #0x3c0
  0xfffffff009780fdc: ldr x8, [x19, #0xc30]
- 0xfffffff009780fe0: mov w9, #0x3af
+ 0xfffffff0097c0918: mov w9, #0x3c4
```
##### `0xfffffff0097854dc` → `0xfffffff0097c4e54` (51 → 51 instrs)
```diff
  0xfffffff009785518: b.lo 0xfffffff009785500
- 0xfffffff00978551c: ldr w8, [x19, #0x16a4]
+ 0xfffffff0097c4e94: ldr w8, [x19, #0x16b0]
  0xfffffff009785524: mov x20, #0x0
- 0xfffffff009785528: mov w9, #0x16a8
+ 0xfffffff0097c4ea0: mov w9, #0x16b8
  0xfffffff009785558: str w0, [x22]
- 0xfffffff00978555c: ldr w8, [x19, #0x16a4]
+ 0xfffffff0097c4ed4: ldr w8, [x19, #0x16b0]
  0xfffffff009785568: b.lo 0xfffffff009785530
- 0xfffffff00978556c: ldr w8, [x19, #0x1728]
+ 0xfffffff0097c4ee4: ldr w8, [x19, #0x1738]
  0xfffffff009785584: add w20, w20, #0x1
- 0xfffffff009785588: ldr w8, [x19, #0x1728]
+ 0xfffffff0097c4f00: ldr w8, [x19, #0x1738]
```
##### `0xfffffff009785fb0` → `0xfffffff0097c5928` (2709 → 2709 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff009786008: ldr x23, [x10]
- 0xfffffff00978600c: ldr w10, [x0, #0x16a4]
+ 0xfffffff0097c5984: ldr w10, [x0, #0x16b0]
  0xfffffff009786014: mov x8, #0x0
- 0xfffffff009786018: mov w9, #0x16a8
+ 0xfffffff0097c5990: mov w9, #0x16b8
  0xfffffff0097889c8: ldr x8, [x19, #0xc30]
- 0xfffffff0097889cc: mov w9, #0x390
+ 0xfffffff0097c8344: mov w9, #0x393
  0xfffffff0097889d4: ldr x8, [x19, #0xc30]
- 0xfffffff0097889d8: mov w9, #0x3a2
+ 0xfffffff0097c8350: mov w9, #0x3a5
  0xfffffff0097889e0: ldr x8, [x19, #0xc30]
- 0xfffffff0097889e4: mov w9, #0x39c
+ 0xfffffff0097c835c: mov w9, #0x39f
```
##### `0xfffffff0097893fc` → `0xfffffff0097c8dec` (144 → 144 instrs — refs: 'still', 'not', '_gapfAssertState')
```diff
  0xfffffff009789430: mov x19, x0
- 0xfffffff009789434: ldr w8, [x0, #0x17b0]
+ 0xfffffff0097c8e24: ldr w8, [x0, #0x17c0]
  0xfffffff009789454: add x25, x19, x9
- 0xfffffff009789458: mov w9, #0x17c0
+ 0xfffffff0097c8e48: mov w9, #0x17d0
  0xfffffff009789594: b.lo 0xfffffff0097894a4
- 0xfffffff009789598: ldr w8, [x19, #0x17b0]
+ 0xfffffff0097c8f88: ldr w8, [x19, #0x17c0]
  0xfffffff0097895c8: ldr x8, [x19, #0xc30]
- 0xfffffff0097895cc: mov w9, #0x50d
+ 0xfffffff0097c8fbc: mov w9, #0x514
  0xfffffff00978960c: blraa x8, x16
- 0xfffffff009789610: mov w8, #0x153c
+ 0xfffffff0097c9000: mov w8, #0x1584
```
##### `0xfffffff009789b4c` → `0xfffffff0097c953c` (110 → 110 instrs — refs: 'AppleT8110DART.cpp', '"%s (%p): Instance %d SID %d TTBR (0x%08x) is not valid" @%s', '"%s (%p): Instance %d SID %d TTBR (0x%08x) PA 0x%016llx != e')
```diff
  0xfffffff009789c48: ldr x8, [x19, #0xc30]
- 0xfffffff009789c4c: mov w9, #0xdbe
+ 0xfffffff0097c963c: mov w9, #0xdcb
  0xfffffff009789c7c: ldr x10, [x10, #0x18]
- 0xfffffff009789c80: mov w11, #0xdc5
+ 0xfffffff0097c9670: mov w11, #0xdd2
  0xfffffff009789cac: ldr x8, [x19, #0xc30]
- 0xfffffff009789cb0: mov w9, #0xdb5
+ 0xfffffff0097c96a0: mov w9, #0xdc2
  0xfffffff009789cd4: ldr x8, [x19, #0xc30]
- 0xfffffff009789cd8: mov w9, #0xda3
+ 0xfffffff0097c96c8: mov w9, #0xdb0
  0xfffffff009789ce0: ldr x8, [x19, #0xc30]
- 0xfffffff009789ce4: mov w9, #0xda4
+ 0xfffffff0097c96d4: mov w9, #0xdb1
```
##### `0xfffffff00977f2ac` → `0xfffffff0097be9c4` (77 → 77 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff00977f2f8: bl 0xfffffff00978aed0
- 0xfffffff00977f2fc: mov w8, #0x17c0
+ 0xfffffff0097bea14: mov w8, #0x17d0
  0xfffffff00977f3a4: ldr x8, [x19, #0xc30]
- 0xfffffff00977f3a8: mov w9, #0x1501
+ 0xfffffff0097beac0: mov w9, #0x1549
  0xfffffff00977f3b0: ldr x8, [x19, #0xc30]
- 0xfffffff00977f3b4: mov w9, #0x1506
+ 0xfffffff0097beacc: mov w9, #0x154e
  0xfffffff00977f3bc: ldr x8, [x19, #0xc30]
- 0xfffffff00977f3c0: mov w9, #0x150c
+ 0xfffffff0097bead8: mov w9, #0x1554
```
##### `0xfffffff00977fe70` → `0xfffffff0097bf7a8` (74 → 74 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff00977ff50: ldr x8, [x19, #0xc30]
- 0xfffffff00977ff54: mov w9, #0x23f
+ 0xfffffff0097bf88c: mov w9, #0x254
  0xfffffff00977ff5c: ldr x8, [x19, #0xc30]
- 0xfffffff00977ff60: mov w9, #0x241
+ 0xfffffff0097bf898: mov w9, #0x256
  0xfffffff00977ff68: ldr x8, [x19, #0xc30]
- 0xfffffff00977ff6c: mov w9, #0x240
+ 0xfffffff0097bf8a4: mov w9, #0x255
  0xfffffff00977ff74: ldr x8, [x19, #0xc30]
- 0xfffffff00977ff78: mov w9, #0x242
+ 0xfffffff0097bf8b0: mov w9, #0x257
```
##### `0xfffffff009780554` → `0xfffffff0097bfe8c` (140 → 140 instrs — refs: 'AppleT8110DART.cpp', '"%s: failed to unregister mapper %p SID 0x%x: 0x%08x" @%s:%d', '/AppleT8110DART.cpp')
```diff
  0xfffffff00978061c: ldr x8, [x19, #0xc30]
- 0xfffffff009780620: mov w9, #0x29b
+ 0xfffffff0097bff58: mov w9, #0x2b0
  0xfffffff00978072c: ldr x8, [x19, #0xc30]
- 0xfffffff009780730: mov w9, #0x289
+ 0xfffffff0097c0068: mov w9, #0x29e
  0xfffffff009780750: ldr x8, [x19, #0xc30]
- 0xfffffff009780754: mov w9, #0x28f
+ 0xfffffff0097c008c: mov w9, #0x2a4
  0xfffffff009780778: ldr x8, [x19, #0xc30]
- 0xfffffff00978077c: mov w9, #0x2a8
+ 0xfffffff0097c00b4: mov w9, #0x2bd
```
##### `0xfffffff009781604` → `0xfffffff0097c0f3c` (110 → 110 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffff00978174c: ldr x8, [x19, #0xc30]
- 0xfffffff009781750: mov w9, #0x469
+ 0xfffffff0097c1088: mov w9, #0x47e
  0xfffffff009781780: ldr x8, [x19, #0xc30]
- 0xfffffff009781784: mov w9, #0x489
+ 0xfffffff0097c10bc: mov w9, #0x49e
  0xfffffff0097817a4: ldr x8, [x19, #0xc30]
- 0xfffffff0097817a8: mov w9, #0x47b
+ 0xfffffff0097c10e0: mov w9, #0x490
  0xfffffff0097817b0: ldr x8, [x19, #0xc30]
- 0xfffffff0097817b4: mov w9, #0x47f
+ 0xfffffff0097c10ec: mov w9, #0x494
```
##### `0xfffffff009782abc` → `0xfffffff0097c2434` (336 → 336 instrs — refs: 'write', 'read', ' after shutdown')
```diff
  0xfffffff009782f54: ldr x8, [x19, #0xc30]
- 0xfffffff009782f58: mov w9, #0x860
+ 0xfffffff0097c28d0: mov w9, #0x875
  0xfffffff009782f64: ldr x8, [x19, #0xc30]
- 0xfffffff009782f68: mov w9, #0x8df
+ 0xfffffff0097c28e0: mov w9, #0x8f4
  0xfffffff009782f84: bl 0xfffffff00978af50
- 0xfffffff009782f88: mov w8, #0x8d9
+ 0xfffffff0097c2900: mov w8, #0x8ee
  0xfffffff009782fbc: ldp w15, w16, [sp, #0xb8]
- 0xfffffff009782fc0: mov w17, #0x8d4
+ 0xfffffff0097c2938: mov w17, #0x8e9
```
##### `0xfffffff00977e22c` → `0xfffffff0097bd944` (162 → 162 instrs — refs: 'dart-tunables-instance-%d', '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff00977e474: ldr x8, [x19, #0xc30]
- 0xfffffff00977e478: mov w9, #0x1055
+ 0xfffffff0097bdb90: mov w9, #0x1062
  0xfffffff00977e480: ldr x8, [x19, #0xc30]
- 0xfffffff00977e484: mov w9, #0x105b
+ 0xfffffff0097bdb9c: mov w9, #0x1068
  0xfffffff00977e490: ldr x8, [x19, #0xc30]
- 0xfffffff00977e494: mov w9, #0x1069
+ 0xfffffff0097bdbac: mov w9, #0x1076
```
##### `0xfffffff00977ff98` → `0xfffffff0097bf8d0` (168 → 168 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff0097801fc: ldr x8, [x20, #0xc30]
- 0xfffffff009780200: mov w9, #0x2d0
+ 0xfffffff0097bfb38: mov w9, #0x2e5
  0xfffffff009780208: ldr x8, [x20, #0xc30]
- 0xfffffff00978020c: mov w9, #0x2e6
+ 0xfffffff0097bfb44: mov w9, #0x2fb
  0xfffffff009780214: ldr x8, [x20, #0xc30]
- 0xfffffff009780218: mov w9, #0x2d7
+ 0xfffffff0097bfb50: mov w9, #0x2ec
```
##### `0xfffffff009782634` → `0xfffffff0097c1fac` (290 → 290 instrs — refs: 'SMMU', 'DART', ' after shutdown')
```diff
  0xfffffff0097829f8: ldr w9, [x22, #0x10]
- 0xfffffff0097829fc: mov w10, #0x6f6
+ 0xfffffff0097c2374: mov w10, #0x70b
  0xfffffff009782a34: ldr x8, [x19, #0xc30]
- 0xfffffff009782a38: mov w9, #0x71e
+ 0xfffffff0097c23b0: mov w9, #0x733
  0xfffffff009782a80: ldr w9, [x22, #0x10]
- 0xfffffff009782a84: mov w10, #0x750
+ 0xfffffff0097c23fc: mov w10, #0x765
```
##### `0xfffffff009785b44` → `0xfffffff0097c54bc` (105 → 105 instrs — refs: '/AppleT8110DART.h', '(%s) %s:%u: REQUIRE failed', '/AppleT8110DART.cpp')
```diff
  0xfffffff009785b68: add x29, sp, #0x70
- 0xfffffff009785b6c: mov w8, #0x16a8
+ 0xfffffff0097c54e4: mov w8, #0x16b8
  0xfffffff009785cb0: ldr x8, [x19, #0xc30]
- 0xfffffff009785cb4: mov w9, #0x4c8
+ 0xfffffff0097c562c: mov w9, #0x4cb
  0xfffffff009785cd4: ldr x8, [x19, #0xc30]
- 0xfffffff009785cd8: mov w9, #0x148c
+ 0xfffffff0097c5650: mov w9, #0x1499
```
##### `0xfffffff009788df0` → `0xfffffff0097c8768` (101 → 101 instrs — refs: 'AppleT8110DART.cpp', '"%s[%d]: full bypass mode not supported and bypass-%d proper', '"%s[%d]: page size is incorrectly configured: config %#x act')
```diff
  0xfffffff009788efc: ldr x8, [x20, #0xc30]
- 0xfffffff009788f00: mov w9, #0x1091
+ 0xfffffff0097c8878: mov w9, #0x109e
  0xfffffff009788f30: ldr w10, [x20, #0x9a4]
- 0xfffffff009788f34: mov w11, #0x107e
+ 0xfffffff0097c88ac: mov w11, #0x108b
  0xfffffff009788f60: add x9, x9, #0x7f1
- 0xfffffff009788f64: mov w10, #0x1086
+ 0xfffffff0097c88dc: mov w10, #0x1093
```
##### `0xfffffff009788f84` → `0xfffffff0097c88fc` (112 → 112 instrs — refs: '_dartInitializeStateCapture', 'AppleT8110DART', '(%s) %s::%s: DART state capture %p\n')
```diff
  0xfffffff009789108: ldr x8, [x19, #0xc30]
- 0xfffffff00978910c: mov w9, #0x119e
+ 0xfffffff0097c8a84: mov w9, #0x11ab
  0xfffffff009789114: ldr x8, [x19, #0xc30]
- 0xfffffff009789118: mov w9, #0x11a6
+ 0xfffffff0097c8a90: mov w9, #0x11b3
  0xfffffff009789120: ldr x8, [x19, #0xc30]
- 0xfffffff009789124: mov w9, #0x11ab
+ 0xfffffff0097c8a9c: mov w9, #0x11b8
```
##### `0xfffffff009789144` → `0xfffffff0097c8abc` (124 → 124 instrs — refs: '_smmuInitializeStateCapture', 'AppleT8110DART', '(%s) %s::%s: SMMU state capture %p\n')
```diff
  0xfffffff009789168: mov x19, x0
- 0xfffffff00978916c: mov w8, #0x16a8
+ 0xfffffff0097c8ae4: mov w8, #0x16b8
  0xfffffff009789304: ldr x8, [x19, #0xc30]
- 0xfffffff009789308: mov w9, #0x1443
+ 0xfffffff0097c8c80: mov w9, #0x1450
  0xfffffff009789310: ldr x8, [x19, #0xc30]
- 0xfffffff009789314: mov w9, #0x1463
+ 0xfffffff0097c8c8c: mov w9, #0x1470
```
##### `0xfffffff00977e4b4` → `0xfffffff0097bdbcc` (16 → 16 instrs)
```diff
  0xfffffff00977e4b4: bti c
- 0xfffffff00977e4b8: mov w8, #0x16a8
+ 0xfffffff0097bdbd0: mov w8, #0x16b8
  0xfffffff00977e4d0: stp q0, q0, [x8]
- 0xfffffff00977e4d4: ldr w8, [x0, #0x16a4]
+ 0xfffffff0097bdbec: ldr w8, [x0, #0x16b0]
```
##### `0xfffffff00977fac4` → `0xfffffff0097bf3fc` (90 → 90 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff00977fbfc: ldr x8, [x21, #0xc30]
- 0xfffffff00977fc00: mov w9, #0x1d1
+ 0xfffffff0097bf538: mov w9, #0x1e6
  0xfffffff00977fc20: ldr x8, [x21, #0xc30]
- 0xfffffff00977fc24: mov w9, #0x1e4
+ 0xfffffff0097bf55c: mov w9, #0x1f9
```
##### `0xfffffff009780238` → `0xfffffff0097bfb70` (90 → 90 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff009780370: ldr x8, [x19, #0xc30]
- 0xfffffff009780374: mov w9, #0x325
+ 0xfffffff0097bfcac: mov w9, #0x33a
  0xfffffff00978037c: ldr x8, [x19, #0xc30]
- 0xfffffff009780380: mov w9, #0x359
+ 0xfffffff0097bfcb8: mov w9, #0x36e
```
##### `0xfffffff009780784` → `0xfffffff0097c00bc` (43 → 43 instrs — refs: '/AppleT8110DART.cpp', '(%s) %s:%u: REQUIRE failed', 'AppleT8110DART.cpp')
```diff
  0xfffffff0097807e8: ldr x8, [x0, #0xc30]
- 0xfffffff0097807ec: mov w9, #0x10a8
+ 0xfffffff0097c0124: mov w9, #0x10b5
  0xfffffff00978080c: ldr x9, [x0, #0xc30]
- 0xfffffff009780810: mov w10, #0x10c9
+ 0xfffffff0097c0148: mov w10, #0x10d6
```
##### `0xfffffff009781a1c` → `0xfffffff0097c1354` (261 → 261 instrs — refs: '_interruptAction', 'AppleT8110DART', '(%s) %s::%s: DART interrupt while dirty shutdown is in progr')
```diff
  0xfffffff009781df4: ldr x8, [x19, #0xc30]
- 0xfffffff009781df8: mov w9, #0xc00
+ 0xfffffff0097c1730: mov w9, #0xc15
  0xfffffff009781e24: ldr x8, [x19, #0xc30]
- 0xfffffff009781e28: mov w9, #0xc29
+ 0xfffffff0097c1760: mov w9, #0xc3e
```
</details>

#### Added Functions (3)

| New VA | Instrs | Referenced Strings |
| :--- | ---: | :--- |
| `0xfffffff0097beaf8` | `120` | `/AppleT8110DART.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff0097c8d74` | `15` | — |
| `0xfffffff0097c8db0` | `15` | — |

## `com.apple.driver.AudioSharedDARTMapperProxy` — 🔄 CHANGED

- **Fileset VM**: `0xfffffff007d4d120` → `0xfffffff007d59940`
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
| `0xfffffff00a92f52c` | `0xfffffff00a97146c` | `7 → 7` | `1` | `/Library/Caches/com.apple.xbs/E09B40F7-0D75-4ECD-B640-2994ACE89F…`, `/Library/Caches/com.apple.xbs/9B12FB0C-081A-4BF2-90B3-B59FCF7E10…` |

<details>
<summary><i>View normalized instruction diffs (top 1 of 1)</i></summary>

##### `0xfffffff00a92f52c` → `0xfffffff00a97146c` (7 → 7 instrs — refs: '/Library/Caches/com.apple.xbs/E09B40F7-0D75-4ECD-B640-2994AC', '/Library/Caches/com.apple.xbs/9B12FB0C-081A-4BF2-90B3-B59FCF')
```diff
  0xfffffff00a92f530: adrp x8, 0xfffffff007d4d000
- 0xfffffff00a92f534: add x8, x8, #0x81a
+ 0xfffffff00a971474: add x8, x8, #0x3a
```
</details>

## `com.apple.driver.IODARTFamily` — 🔄 CHANGED

- **Fileset VM**: `0xfffffff0079740b0` → `0xfffffff00797ce70`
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
| `0xfffffff009fdb14c` | `0xfffffff00a01d7bc` | `117 → 120` | `14` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009fdbd1c` | `0xfffffff00a01e398` | `430 → 430` | `6` | `_iovmAllocDMACommand`, `IODARTMapper`, `(%s) %s::%s: Zero-length IODC %p at offset 0x%llx\n`, `(%s) %s::%s: VM Space not found for remap %#x\n`, +3 more |
| `0xfffffff009fdcffc` | `0xfffffff00a01f678` | `190 → 190` | `6` | `_addBatchSegment`, `IODARTMapper`, `(%s) %s::%s: Failed to increase batch segment allocation, max se…`, `/IODARTMapper.cpp`, +2 more |
| `0xfffffff009fdd8dc` | `0xfffffff00a01ff58` | `191 → 191` | `6` | `_iovmFreeDMACommand`, `IODARTMapper`, `(%s) %s::%s: _iomdCacheReclaimImmediate() failed!\n`, `/IODARTMapper.cpp`, +2 more |
| `0xfffffff009fde2a0` | `0xfffffff00a02091c` | `247 → 247` | `6` | `iommu-parent`, `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed`, +2 more |
| `0xfffffff009fdac5c` | `0xfffffff00a01d2cc` | `187 → 187` | `5` | `_iovmFree`, `IODARTMapper`, `(%s) %s::%s: mapper has no allocations\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffff009fdb734` | `0xfffffff00a01ddb0` | `378 → 378` | `4` | `iovmMapMemory`, `IODARTMapper`, `(%s) %s::%s: Rejecting map request iodc=%p, iomd=%p, seglength=0…`, `(%s) %s::%s: Map request failed (0x%08x) iodc=%p, iomd=%p, lengt…`, +2 more |
| `0xfffffff009fd82ec` | `0xfffffff00a01a95c` | `171 → 171` | `3` | `IODARTMapper.cpp`, `"%s: Mapper not registered: 0x%08x" @%s:%d`, `iommu-dart-translation`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffff009fdd2f4` | `0xfffffff00a01f970` | `147 → 147` | `3` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009fdd5a8` | `0xfffffff00a01fc24` | `205 → 205` | `3` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffff009fdc3d4` | `0xfffffff00a01ea50` | `330 → 330` | `2` | `_iovmAlloc`, `IODARTMapper`, `(%s) %s::%s: allocation request for inactive DART: %d pages IODC…`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffff009fdc91c` | `0xfffffff00a01ef98` | `440 → 440` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffff009fdde3c` | `0xfffffff00a0204b8` | `72 → 72` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009fdf24c` | `0xfffffff00a0218c8` | `94 → 94` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009fdf9b0` | `0xfffffff00a02202c` | `384 → 384` | `2` | `callPlatformFunction`, `IODARTMapper`, `(%s) %s::%s: passed object %p is not IODARTVMAllocator\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffff009fdffb0` | `0xfffffff00a02262c` | `887 → 887` | `2` | `iommu-parent`, `NewIODARTMapper`, `IODARTMapper`, `(%s) %s::%s: %s: device %p already has an iommu-parent %p\n`, +19 more |
| `0xfffffff009fd8ef8` | `0xfffffff00a01b568` | `128 → 128` | `1` | `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed`, `_findVMSpace`, `IODARTMapper`, +3 more |
| `0xfffffff009fdb5d8` | `0xfffffff00a01dc54` | `81 → 81` | `1` | `_iomdCacheReclaimStop`, `IODARTMapper`, `(%s) %s::%s: result=%d,_reclaimScheduled=%d\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffff009fddbd8` | `0xfffffff00a020254` | `115 → 115` | `1` | `_iovmFree`, `IODARTMapper`, `(%s) %s::%s: free request at 0x%08x has different number of clie…`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffff009fde6b4` | `0xfffffff00a020d30` | `13 → 13` | `1` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009fde89c` | `0xfffffff00a020f18` | `97 → 97` | `1` | `IODARTMapper.cpp`, `"%s: Request begin/end (0x%llx/0x%llx) not page aligned" @%s:%d` |
| `0xfffffff009fdea20` | `0xfffffff00a02109c` | `147 → 147` | `1` | `_iovmInsertBatch`, `IODARTMapper`, `(%s) %s::%s: VM insert does not fit in VM Space %p - vsPageCount…`, `(%s) %s::%s: No VMSpace found for startAddress(%p)\n`, +2 more |
| `0xfffffff009fdec6c` | `0xfffffff00a0212e8` | `140 → 140` | `1` | `_findVMSpaceReserved`, `IODARTMapper`, `(%s) %s::%s: Allocated %d pages from page 0x%x in reserved DVA r…`, `(%s) %s::%s: Failed to allocate %d pages from page 0x%x in reser…`, +2 more |
| `0xfffffff009fdee9c` | `0xfffffff00a021518` | `90 → 90` | `1` | `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffff009fdf54c` | `0xfffffff00a021bc8` | `13 → 13` | `1` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009fdf580` | `0xfffffff00a021bfc` | `152 → 152` | `1` | `_setParameter`, `IODARTMapper`, `(%s) %s::%s: Logging options changed: 0x%08X\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffff009fdf97c` | `0xfffffff00a021ff8` | `13 → 13` | `1` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009fe0f08` | `0xfffffff00a023584` | `32 → 32` | `1` | `IODARTMapper.cpp`, `"%s: dynamic mapper dictionary contains reserved '%s' property" …` |
| `0xfffffff009fe6358` | `0xfffffff00a0289d4` | `26 → 26` | `1` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009fe63c0` | `0xfffffff00a028a3c` | `8 → 8` | `1` | — |
| `0xfffffff009fe63e0` | `0xfffffff00a028a5c` | `14 → 14` | `1` | `IODARTMapper.cpp`, `"%s: VM space declined translation" @%s:%d` |
| `0xfffffff009fe6418` | `0xfffffff00a028a94` | `14 → 14` | `1` | `IODARTMapper.cpp`, `"%s: VM space declined remap translation" @%s:%d` |
| `0xfffffff009fe6450` | `0xfffffff00a028acc` | `8 → 8` | `1` | — |
| `0xfffffff009fe6470` | `0xfffffff00a028aec` | `21 → 21` | `1` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff009fe64c4` | `0xfffffff00a028b40` | `22 → 22` | `1` | `IODARTMapper.cpp`, `"%s: dynamic mapper dictionary contains reserved '%s' property" …` |

<details>
<summary><i>View normalized instruction diffs (top 35 of 35)</i></summary>

##### `0xfffffff009fdb14c` → `0xfffffff00a01d7bc` (117 → 120 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff009fdb178: casalb w8, w10, [x9]
- 0xfffffff009fdb17c: cbnz w8, 0xfffffff009fdb2dc
+ 0xfffffff00a01d7ec: cbnz w8, 0xfffffff00a01d958
  0xfffffff009fdb27c: cmp w9, #0x1
- 0xfffffff009fdb280: b.ne 0xfffffff009fdb2f0
+ 0xfffffff00a01d8f0: b.ne 0xfffffff00a01d96c
  0xfffffff009fdb298: ldr w8, [x8, #0x8]
- 0xfffffff009fdb29c: tbnz w8, #0x1f, 0xfffffff009fdb2dc
+ 0xfffffff00a01d90c: tbnz w8, #0x1f, 0xfffffff00a01d958
  0xfffffff009fdb2b0: cmp w8, w9
- 0xfffffff009fdb2b4: b.ne 0xfffffff009fdb2d4
+ 0xfffffff00a01d924: b.ne 0xfffffff00a01d950
+ 0xfffffff00a01d928: mov x0, x19
+ 0xfffffff00a01d92c: bl 0xfffffff00a01d9f8
+ 0xfffffff00a01d930: tbnz w0, #0x0, 0xfffffff00a01d950
  0xfffffff009fdb2cc: ldrb w8, [x19, #0x1e0]
- 0xfffffff009fdb2d0: tbnz w8, #0x0, 0xfffffff009fdb2fc
+ 0xfffffff00a01d94c: tbnz w8, #0x0, 0xfffffff00a01d990
  0xfffffff009fdb2f4: mov w9, #0x8a3
- 0xfffffff009fdb2f8: b 0xfffffff009fdb304
- 0xfffffff009fdb2fc: ldr x8, [x19, #0xd8]
- 0xfffffff009fdb300: mov w9, #0x8b4
  0xfffffff009fdb31c: bl 0xfffffff009fe6a18
+ 0xfffffff00a01d990: ldr x8, [x19, #0xd8]
+ 0xfffffff00a01d994: mov w9, #0x8b7
+ 0xfffffff00a01d998: b 0xfffffff00a01d974
```
##### `0xfffffff009fdbd1c` → `0xfffffff00a01e398` (430 → 430 instrs — refs: '_iovmAllocDMACommand', 'IODARTMapper', '(%s) %s::%s: Zero-length IODC %p at offset 0x%llx\n')
```diff
  0xfffffff009fdc064: ldr x8, [x19, #0xd8]
- 0xfffffff009fdc068: mov w9, #0xc04
+ 0xfffffff00a01e6e4: mov w9, #0xc07
  0xfffffff009fdc368: ldr x8, [x19, #0xd8]
- 0xfffffff009fdc36c: mov w9, #0xb9a
+ 0xfffffff00a01e9e8: mov w9, #0xb9d
  0xfffffff009fdc38c: ldr x8, [x19, #0xd8]
- 0xfffffff009fdc390: mov w9, #0xb9c
+ 0xfffffff00a01ea0c: mov w9, #0xb9f
  0xfffffff009fdc398: ldr x8, [x19, #0xd8]
- 0xfffffff009fdc39c: mov w9, #0xba0
+ 0xfffffff00a01ea18: mov w9, #0xba3
  0xfffffff009fdc3bc: ldr x8, [x19, #0xd8]
- 0xfffffff009fdc3c0: mov w9, #0xc02
+ 0xfffffff00a01ea3c: mov w9, #0xc05
  0xfffffff009fdc3c8: ldr x8, [x19, #0xd8]
- 0xfffffff009fdc3cc: mov w9, #0xc23
+ 0xfffffff00a01ea48: mov w9, #0xc26
```
##### `0xfffffff009fdcffc` → `0xfffffff00a01f678` (190 → 190 instrs — refs: '_addBatchSegment', 'IODARTMapper', '(%s) %s::%s: Failed to increase batch segment allocation, ma')
```diff
  0xfffffff009fdd164: ldr x8, [x19, #0xd8]
- 0xfffffff009fdd168: mov w9, #0xf74
+ 0xfffffff00a01f7e4: mov w9, #0xf77
  0xfffffff009fdd288: ldr x8, [x19, #0xd8]
- 0xfffffff009fdd28c: mov w9, #0xf58
+ 0xfffffff00a01f908: mov w9, #0xf5b
  0xfffffff009fdd294: ldr x8, [x19, #0xd8]
- 0xfffffff009fdd298: mov w9, #0xf59
+ 0xfffffff00a01f914: mov w9, #0xf5c
  0xfffffff009fdd2a0: ldr x8, [x19, #0xd8]
- 0xfffffff009fdd2a4: mov w9, #0xf5a
+ 0xfffffff00a01f920: mov w9, #0xf5d
  0xfffffff009fdd2ac: ldr x8, [x19, #0xd8]
- 0xfffffff009fdd2b0: mov w9, #0xf5b
+ 0xfffffff00a01f92c: mov w9, #0xf5e
  0xfffffff009fdd2d0: ldr x8, [x19, #0xd8]
- 0xfffffff009fdd2d4: mov w9, #0xf7b
+ 0xfffffff00a01f950: mov w9, #0xf7e
```
##### `0xfffffff009fdd8dc` → `0xfffffff00a01ff58` (191 → 191 instrs — refs: '_iovmFreeDMACommand', 'IODARTMapper', '(%s) %s::%s: _iomdCacheReclaimImmediate() failed!\n')
```diff
  0xfffffff009fdda8c: ldr x8, [x19, #0xd8]
- 0xfffffff009fdda90: mov w9, #0xcd2
+ 0xfffffff00a02010c: mov w9, #0xcd5
  0xfffffff009fddb6c: ldr x8, [x19, #0xd8]
- 0xfffffff009fddb70: mov w9, #0xc89
+ 0xfffffff00a0201ec: mov w9, #0xc8c
  0xfffffff009fddb78: ldr x8, [x19, #0xd8]
- 0xfffffff009fddb7c: mov w9, #0xc8d
+ 0xfffffff00a0201f8: mov w9, #0xc90
  0xfffffff009fddb9c: ldr x8, [x19, #0xd8]
- 0xfffffff009fddba0: mov w9, #0xca9
+ 0xfffffff00a02021c: mov w9, #0xcac
  0xfffffff009fddba8: ldr x8, [x19, #0xd8]
- 0xfffffff009fddbac: mov w9, #0xcaa
+ 0xfffffff00a020228: mov w9, #0xcad
  0xfffffff009fddbb4: ldr x8, [x19, #0xd8]
- 0xfffffff009fddbb8: mov w9, #0xcab
+ 0xfffffff00a020234: mov w9, #0xcae
```
##### `0xfffffff009fde2a0` → `0xfffffff00a02091c` (247 → 247 instrs — refs: 'iommu-parent', '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffff009fde5e8: ldr x8, [x19, #0xd8]
- 0xfffffff009fde5ec: mov w9, #0xd0e
+ 0xfffffff00a020c68: mov w9, #0xd11
  0xfffffff009fde60c: ldr x8, [x19, #0xd8]
- 0xfffffff009fde610: mov w9, #0xd16
+ 0xfffffff00a020c8c: mov w9, #0xd19
  0xfffffff009fde618: ldr x8, [x19, #0xd8]
- 0xfffffff009fde61c: mov w9, #0xd25
+ 0xfffffff00a020c98: mov w9, #0xd28
  0xfffffff009fde624: ldr x8, [x19, #0xd8]
- 0xfffffff009fde628: mov w9, #0xd2f
+ 0xfffffff00a020ca4: mov w9, #0xd32
  0xfffffff009fde630: ldr x8, [x19, #0xd8]
- 0xfffffff009fde634: mov w9, #0xd32
+ 0xfffffff00a020cb0: mov w9, #0xd35
  0xfffffff009fde658: ldr w9, [x19, #0x110]
- 0xfffffff009fde65c: mov w10, #0xcf6
+ 0xfffffff00a020cd8: mov w10, #0xcf9
```
##### `0xfffffff009fdac5c` → `0xfffffff00a01d2cc` (187 → 187 instrs — refs: '_iovmFree', 'IODARTMapper', '(%s) %s::%s: mapper has no allocations\n')
```diff
  0xfffffff009fdaef4: ldr x8, [x19, #0xd8]
- 0xfffffff009fdaef8: mov w9, #0x100d
+ 0xfffffff00a01d568: mov w9, #0x1010
  0xfffffff009fdaf00: ldr x8, [x19, #0xd8]
- 0xfffffff009fdaf04: mov w9, #0x100b
+ 0xfffffff00a01d574: mov w9, #0x100e
  0xfffffff009fdaf24: ldr x8, [x19, #0xd8]
- 0xfffffff009fdaf28: mov w9, #0x1032
+ 0xfffffff00a01d598: mov w9, #0x1035
  0xfffffff009fdaf30: ldr x8, [x19, #0xd8]
- 0xfffffff009fdaf34: mov w9, #0x1051
+ 0xfffffff00a01d5a4: mov w9, #0x1054
  0xfffffff009fdaf3c: ldr x8, [x19, #0xd8]
- 0xfffffff009fdaf40: mov w9, #0x1057
+ 0xfffffff00a01d5b0: mov w9, #0x105a
```
##### `0xfffffff009fdb734` → `0xfffffff00a01ddb0` (378 → 378 instrs — refs: 'iovmMapMemory', 'IODARTMapper', '(%s) %s::%s: Rejecting map request iodc=%p, iomd=%p, segleng')
```diff
  0xfffffff009fdbcc8: ldr x8, [x19, #0xd8]
- 0xfffffff009fdbccc: mov w9, #0x976
+ 0xfffffff00a01e348: mov w9, #0x979
  0xfffffff009fdbcec: ldr x8, [x19, #0xd8]
- 0xfffffff009fdbcf0: mov w9, #0x9e2
+ 0xfffffff00a01e36c: mov w9, #0x9e5
  0xfffffff009fdbcf8: ldr x8, [x19, #0xd8]
- 0xfffffff009fdbcfc: mov w9, #0x9e3
+ 0xfffffff00a01e378: mov w9, #0x9e6
  0xfffffff009fdbd04: ldr x8, [x19, #0xd8]
- 0xfffffff009fdbd08: mov w9, #0x990
+ 0xfffffff00a01e384: mov w9, #0x993
```
##### `0xfffffff009fd82ec` → `0xfffffff00a01a95c` (171 → 171 instrs — refs: 'IODARTMapper.cpp', '"%s: Mapper not registered: 0x%08x" @%s:%d', 'iommu-dart-translation')
```diff
  0xfffffff009fd8428: ldr x8, [x19, #0xd8]
- 0xfffffff009fd842c: mov w9, #0x12b6
+ 0xfffffff00a01aa9c: mov w9, #0x12b9
  0xfffffff009fd8568: ldr x8, [x19, #0xd8]
- 0xfffffff009fd856c: mov w9, #0x127f
+ 0xfffffff00a01abdc: mov w9, #0x1282
  0xfffffff009fd858c: ldr x8, [x19, #0xd8]
- 0xfffffff009fd8590: mov w9, #0x12aa
+ 0xfffffff00a01ac00: mov w9, #0x12ad
```
##### `0xfffffff009fdd2f4` → `0xfffffff00a01f970` (147 → 147 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff009fdd48c: ldr x8, [x19, #0xd8]
- 0xfffffff009fdd490: mov w9, #0xf97
+ 0xfffffff00a01fb0c: mov w9, #0xf9a
  0xfffffff009fdd498: ldr x8, [x19, #0xd8]
- 0xfffffff009fdd49c: mov w9, #0xf98
+ 0xfffffff00a01fb18: mov w9, #0xf9b
  0xfffffff009fdd4a4: ldr x8, [x19, #0xd8]
- 0xfffffff009fdd4a8: mov w9, #0xf99
+ 0xfffffff00a01fb24: mov w9, #0xf9c
```
##### `0xfffffff009fdd5a8` → `0xfffffff00a01fc24` (205 → 205 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffff009fdd818: ldr x8, [x19, #0xd8]
- 0xfffffff009fdd81c: mov w9, #0xb37
+ 0xfffffff00a01fe98: mov w9, #0xb3a
  0xfffffff009fdd88c: ldr x8, [x19, #0xd8]
- 0xfffffff009fdd890: mov w9, #0xb2a
+ 0xfffffff00a01ff0c: mov w9, #0xb2d
  0xfffffff009fdd8b0: ldr x8, [x19, #0xd8]
- 0xfffffff009fdd8b4: mov w9, #0xb02
+ 0xfffffff00a01ff30: mov w9, #0xb05
```
##### `0xfffffff009fdc3d4` → `0xfffffff00a01ea50` (330 → 330 instrs — refs: '_iovmAlloc', 'IODARTMapper', '(%s) %s::%s: allocation request for inactive DART: %d pages ')
```diff
  0xfffffff009fdc8cc: ldr x8, [x19, #0xd8]
- 0xfffffff009fdc8d0: mov w9, #0xe02
+ 0xfffffff00a01ef4c: mov w9, #0xe05
  0xfffffff009fdc8f0: ldr x8, [x19, #0xd8]
- 0xfffffff009fdc8f4: mov w9, #0xdc3
+ 0xfffffff00a01ef70: mov w9, #0xdc6
```
##### `0xfffffff009fdc91c` → `0xfffffff00a01ef98` (440 → 440 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffff009fdcfa0: ldr x8, [x23, #0xd8]
- 0xfffffff009fdcfa4: mov w9, #0xa3f
+ 0xfffffff00a01f620: mov w9, #0xa42
  0xfffffff009fdcfc4: ldr x8, [x23, #0xd8]
- 0xfffffff009fdcfc8: mov w9, #0xae1
+ 0xfffffff00a01f644: mov w9, #0xae4
```
##### `0xfffffff009fdde3c` → `0xfffffff00a0204b8` (72 → 72 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff009fddf2c: ldr x8, [x19, #0xd8]
- 0xfffffff009fddf30: mov w9, #0xc4e
+ 0xfffffff00a0205ac: mov w9, #0xc51
  0xfffffff009fddf38: ldr x8, [x19, #0xd8]
- 0xfffffff009fddf3c: mov w9, #0xc5d
+ 0xfffffff00a0205b8: mov w9, #0xc60
```
##### `0xfffffff009fdf24c` → `0xfffffff00a0218c8` (94 → 94 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff009fdf394: ldr x8, [x19, #0xd8]
- 0xfffffff009fdf398: mov w9, #0x1111
+ 0xfffffff00a021a14: mov w9, #0x1114
  0xfffffff009fdf3a0: ldr x8, [x19, #0xd8]
- 0xfffffff009fdf3a4: mov w9, #0x111a
+ 0xfffffff00a021a20: mov w9, #0x111d
```
##### `0xfffffff009fdf9b0` → `0xfffffff00a02202c` (384 → 384 instrs — refs: 'callPlatformFunction', 'IODARTMapper', '(%s) %s::%s: passed object %p is not IODARTVMAllocator\n')
```diff
  0xfffffff009fdff80: ldr x8, [x20, #0xd8]
- 0xfffffff009fdff84: mov w9, #0x1320
+ 0xfffffff00a022600: mov w9, #0x1323
  0xfffffff009fdff8c: ldr x8, [x20, #0xd8]
- 0xfffffff009fdff90: mov w9, #0x13b4
+ 0xfffffff00a02260c: mov w9, #0x13b7
```
##### `0xfffffff009fdffb0` → `0xfffffff00a02262c` (887 → 887 instrs — refs: 'iommu-parent', 'NewIODARTMapper', 'IODARTMapper')
```diff
  0xfffffff009fe0d38: ldr x8, [x26, #0xd8]
- 0xfffffff009fe0d3c: mov w9, #0x12ee
+ 0xfffffff00a0233b8: mov w9, #0x12f1
  0xfffffff009fe0d68: bl 0xfffffff009fe6470
- 0xfffffff009fe0d6c: mov w8, #0x14d8
+ 0xfffffff00a0233e8: mov w8, #0x14db
```
##### `0xfffffff009fd8ef8` → `0xfffffff00a01b568` (128 → 128 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed', '_findVMSpace')
```diff
  0xfffffff009fd8f78: ldr x8, [x21, #0xd8]
- 0xfffffff009fd8f7c: mov w9, #0xd64
+ 0xfffffff00a01b5ec: mov w9, #0xd67
```
##### `0xfffffff009fdb5d8` → `0xfffffff00a01dc54` (81 → 81 instrs — refs: '_iomdCacheReclaimStop', 'IODARTMapper', '(%s) %s::%s: result=%d,_reclaimScheduled=%d\n')
```diff
  0xfffffff009fdb6f8: ldr x8, [x19, #0xd8]
- 0xfffffff009fdb6fc: mov w9, #0x925
+ 0xfffffff00a01dd78: mov w9, #0x928
```
##### `0xfffffff009fddbd8` → `0xfffffff00a020254` (115 → 115 instrs — refs: '_iovmFree', 'IODARTMapper', '(%s) %s::%s: free request at 0x%08x has different number of ')
```diff
  0xfffffff009fddd80: ldr x8, [x20, #0xd8]
- 0xfffffff009fddd84: mov w9, #0xfcb
+ 0xfffffff00a020400: mov w9, #0xfce
```
##### `0xfffffff009fde6b4` → `0xfffffff00a020d30` (13 → 13 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff009fde6c4: ldr x8, [x8, #0xd8]
- 0xfffffff009fde6c8: mov w9, #0xd84
+ 0xfffffff00a020d44: mov w9, #0xd87
```
##### `0xfffffff009fde89c` → `0xfffffff00a020f18` (97 → 97 instrs — refs: 'IODARTMapper.cpp', '"%s: Request begin/end (0x%llx/0x%llx) not page aligned" @%s')
```diff
  0xfffffff009fde9f8: ldr x9, [x19, #0xd8]
- 0xfffffff009fde9fc: mov w10, #0xe90
+ 0xfffffff00a021078: mov w10, #0xe93
```
##### `0xfffffff009fdea20` → `0xfffffff00a02109c` (147 → 147 instrs — refs: '_iovmInsertBatch', 'IODARTMapper', '(%s) %s::%s: VM insert does not fit in VM Space %p - vsPageC')
```diff
  0xfffffff009fdec48: ldr x8, [x19, #0xd8]
- 0xfffffff009fdec4c: mov w9, #0xef0
+ 0xfffffff00a0212c8: mov w9, #0xef3
```
##### `0xfffffff009fdec6c` → `0xfffffff00a0212e8` (140 → 140 instrs — refs: '_findVMSpaceReserved', 'IODARTMapper', '(%s) %s::%s: Allocated %d pages from page 0x%x in reserved D')
```diff
  0xfffffff009fdee78: ldr x8, [x21, #0xd8]
- 0xfffffff009fdee7c: mov w9, #0xed1
+ 0xfffffff00a0214f8: mov w9, #0xed4
```
##### `0xfffffff009fdee9c` → `0xfffffff00a021518` (90 → 90 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffff009fdefe0: ldr x8, [x19, #0xd8]
- 0xfffffff009fdefe4: mov w9, #0x1071
+ 0xfffffff00a021660: mov w9, #0x1074
```
##### `0xfffffff009fdf54c` → `0xfffffff00a021bc8` (13 → 13 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff009fdf55c: ldr x8, [x8, #0xd8]
- 0xfffffff009fdf560: mov w9, #0x1182
+ 0xfffffff00a021bdc: mov w9, #0x1185
```
##### `0xfffffff009fdf580` → `0xfffffff00a021bfc` (152 → 152 instrs — refs: '_setParameter', 'IODARTMapper', '(%s) %s::%s: Logging options changed: 0x%08X\n')
```diff
  0xfffffff009fdf7bc: ldr x8, [x19, #0xd8]
- 0xfffffff009fdf7c0: mov w9, #0x11ed
+ 0xfffffff00a021e3c: mov w9, #0x11f0
```
##### `0xfffffff009fdf97c` → `0xfffffff00a021ff8` (13 → 13 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff009fdf98c: ldr x8, [x0, #0xd8]
- 0xfffffff009fdf990: mov w9, #0x12ee
+ 0xfffffff00a02200c: mov w9, #0x12f1
```
##### `0xfffffff009fe0f08` → `0xfffffff00a023584` (32 → 32 instrs — refs: 'IODARTMapper.cpp', '"%s: dynamic mapper dictionary contains reserved \'%s\' proper')
```diff
  0xfffffff009fe0f64: retab
- 0xfffffff009fe0f68: mov w8, #0x145f
+ 0xfffffff00a0235e4: mov w8, #0x1462
```
##### `0xfffffff009fe6358` → `0xfffffff00a0289d4` (26 → 26 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff009fe639c: ldr x8, [x19, #0xd8]
- 0xfffffff009fe63a0: mov w9, #0x1009
+ 0xfffffff00a028a1c: mov w9, #0x100c
```
##### `0xfffffff009fe63c0` → `0xfffffff00a028a3c` (8 → 8 instrs)
```diff
  0xfffffff009fe63d4: ldr x8, [x0, #0xd8]
- 0xfffffff009fe63d8: mov w9, #0x987
+ 0xfffffff00a028a54: mov w9, #0x98a
```
##### `0xfffffff009fe63e0` → `0xfffffff00a028a5c` (14 → 14 instrs — refs: 'IODARTMapper.cpp', '"%s: VM space declined translation" @%s:%d')
```diff
  0xfffffff009fe63f4: ldr x8, [x0, #0xd8]
- 0xfffffff009fe63f8: mov w9, #0xabf
+ 0xfffffff00a028a74: mov w9, #0xac2
```
##### `0xfffffff009fe6418` → `0xfffffff00a028a94` (14 → 14 instrs — refs: 'IODARTMapper.cpp', '"%s: VM space declined remap translation" @%s:%d')
```diff
  0xfffffff009fe642c: ldr x8, [x0, #0xd8]
- 0xfffffff009fe6430: mov w9, #0xad9
+ 0xfffffff00a028aac: mov w9, #0xadc
```
##### `0xfffffff009fe6450` → `0xfffffff00a028acc` (8 → 8 instrs)
```diff
  0xfffffff009fe6464: ldr x8, [x0, #0xd8]
- 0xfffffff009fe6468: mov w9, #0xb0b
+ 0xfffffff00a028ae4: mov w9, #0xb0e
```
##### `0xfffffff009fe6470` → `0xfffffff00a028aec` (21 → 21 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff009fe64a0: blraa x8, x16
- 0xfffffff009fe64a4: mov w8, #0x14e2
+ 0xfffffff00a028b20: mov w8, #0x14e5
```
##### `0xfffffff009fe64c4` → `0xfffffff00a028b40` (22 → 22 instrs — refs: 'IODARTMapper.cpp', '"%s: dynamic mapper dictionary contains reserved \'%s\' proper')
```diff
  0xfffffff009fe64f8: blraa x8, x16
- 0xfffffff009fe64fc: mov w8, #0x1458
+ 0xfffffff00a028b78: mov w8, #0x145b
```
</details>

#### Added Functions (1)

| New VA | Instrs | Referenced Strings |
| :--- | ---: | :--- |
| `0xfffffff00a01d9f8` | `50` | `_iomdCacheReclaimIsRunning`, `IODARTMapper`, `(%s) %s::%s: result=%d,_reclaimScheduled=%d\n` |

#### Removed Functions (1)

| Old VA | Instrs | Referenced Strings |
| :--- | ---: | :--- |
| `0xfffffff009fdb428` | `50` | `_iomdCacheReclaimIsRunning`, `IODARTMapper`, `(%s) %s::%s: result=%d,_reclaimScheduled=%d\n` |
