# DART High-Level Diff: 27.2 beta (24B5084k) → 27.2 beta 2 (24B5089g)

## Kext Overview

| Kext | Status | Functions (Old → New) | Changed / Added / Removed | Strings (+/-) |
| :--- | :--- | :---: | :---: | :---: |
| `com.apple.driver.AppleT8110DART` | `changed` | `171 → 171` | `1 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.AudioSharedDARTMapperProxy` | `changed` | `158 → 158` | `1 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.IODARTFamily` | `changed` | `398 → 398` | `35 / +1 / -1` | `+0 / -0` |

## `com.apple.driver.AppleT8110DART` — 🔄 CHANGED

- **Fileset VM**: `0xfffffff0077ada20` → `0xfffffff0077ae720`
- **Semantic Strings**: `235` → `235` (+0 / -0)

### Section Deltas

| Section | Old Size | New Size | Delta |
| :--- | ---: | ---: | ---: |
| `__TEXT.__const` | `0x60` (96) | `0x60` (96) | `0` |
| `__TEXT.__cstring` | `0x2961` (10593) | `0x2961` (10593) | `0` |
| `__TEXT_EXEC.__text` | `0xfff8` (65528) | `0xfff8` (65528) | `0` |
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

- **Functions**: `171` → `171` (`identical=170`, `changed=1`, `added=0`, `removed=0`)

#### Changed Functions

| Old VA | New VA | Instrs (Old → New) | Changed Ops | Referenced Strings |
| :--- | :--- | :---: | ---: | :--- |
| `0xfffffff009842c2c` | `0xfffffff00984469c` | `416 → 416` | `1` | `SMMU`, `DART`, ` after shutdown`, `_fatalException`, +28 more |

<details>
<summary><i>View normalized instruction diffs (top 1 of 1)</i></summary>

##### `0xfffffff009842c2c` → `0xfffffff00984469c` (416 → 416 instrs — refs: 'SMMU', 'DART', ' after shutdown')
```diff
  0xfffffff009842f84: ldrsw x16, [x17, x16, lsl #2]
- 0xfffffff009842f88: adr x17, 0xfffffff009842f88
+ 0xfffffff0098449f8: adr x17, 0xfffffff0098449f8
```
</details>

## `com.apple.driver.AudioSharedDARTMapperProxy` — 🔄 CHANGED

- **Fileset VM**: `0xfffffff007d82740` → `0xfffffff007d830f0`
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
| `0xfffffff00aa5ab2c` | `0xfffffff00aa5d9dc` | `7 → 7` | `1` | `/Library/Caches/com.apple.xbs/C80A3354-E76F-4683-ACEB-2870843A3E…`, `/Library/Caches/com.apple.xbs/3EC75FF0-2A04-4C80-98B5-2476C83B4F…` |

<details>
<summary><i>View normalized instruction diffs (top 1 of 1)</i></summary>

##### `0xfffffff00aa5ab2c` → `0xfffffff00aa5d9dc` (7 → 7 instrs — refs: '/Library/Caches/com.apple.xbs/C80A3354-E76F-4683-ACEB-287084', '/Library/Caches/com.apple.xbs/3EC75FF0-2A04-4C80-98B5-2476C8')
```diff
  0xfffffff00aa5ab30: adrp x8, 0xfffffff007d82000
- 0xfffffff00aa5ab34: add x8, x8, #0xe3a
+ 0xfffffff00aa5d9e4: add x8, x8, #0x7ea
```
</details>

## `com.apple.driver.IODARTFamily` — 🔄 CHANGED

- **Fileset VM**: `0xfffffff0079a5db0` → `0xfffffff0079a6c50`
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
| `0xfffffff00a10638c` | `0xfffffff00a10a50c` | `117 → 120` | `14` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff00a106f5c` | `0xfffffff00a10b0e8` | `430 → 430` | `6` | `_iovmAllocDMACommand`, `IODARTMapper`, `(%s) %s::%s: Zero-length IODC %p at offset 0x%llx\n`, `(%s) %s::%s: VM Space not found for remap %#x\n`, +3 more |
| `0xfffffff00a10823c` | `0xfffffff00a10c3c8` | `190 → 190` | `6` | `_addBatchSegment`, `IODARTMapper`, `(%s) %s::%s: Failed to increase batch segment allocation, max se…`, `/IODARTMapper.cpp`, +2 more |
| `0xfffffff00a108b1c` | `0xfffffff00a10cca8` | `191 → 191` | `6` | `_iovmFreeDMACommand`, `IODARTMapper`, `(%s) %s::%s: _iomdCacheReclaimImmediate() failed!\n`, `/IODARTMapper.cpp`, +2 more |
| `0xfffffff00a1094e0` | `0xfffffff00a10d66c` | `247 → 247` | `6` | `iommu-parent`, `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed`, +2 more |
| `0xfffffff00a105e9c` | `0xfffffff00a10a01c` | `187 → 187` | `5` | `_iovmFree`, `IODARTMapper`, `(%s) %s::%s: mapper has no allocations\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffff00a106974` | `0xfffffff00a10ab00` | `378 → 378` | `4` | `iovmMapMemory`, `IODARTMapper`, `(%s) %s::%s: Rejecting map request iodc=%p, iomd=%p, seglength=0…`, `(%s) %s::%s: Map request failed (0x%08x) iodc=%p, iomd=%p, lengt…`, +2 more |
| `0xfffffff00a10352c` | `0xfffffff00a1076ac` | `171 → 171` | `3` | `IODARTMapper.cpp`, `"%s: Mapper not registered: 0x%08x" @%s:%d`, `iommu-dart-translation`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffff00a108534` | `0xfffffff00a10c6c0` | `147 → 147` | `3` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff00a1087e8` | `0xfffffff00a10c974` | `205 → 205` | `3` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffff00a107614` | `0xfffffff00a10b7a0` | `330 → 330` | `2` | `_iovmAlloc`, `IODARTMapper`, `(%s) %s::%s: allocation request for inactive DART: %d pages IODC…`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffff00a107b5c` | `0xfffffff00a10bce8` | `440 → 440` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffff00a10907c` | `0xfffffff00a10d208` | `72 → 72` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff00a10a48c` | `0xfffffff00a10e618` | `94 → 94` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff00a10abf0` | `0xfffffff00a10ed7c` | `384 → 384` | `2` | `callPlatformFunction`, `IODARTMapper`, `(%s) %s::%s: passed object %p is not IODARTVMAllocator\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffff00a10b1f0` | `0xfffffff00a10f37c` | `887 → 887` | `2` | `iommu-parent`, `NewIODARTMapper`, `IODARTMapper`, `(%s) %s::%s: %s: device %p already has an iommu-parent %p\n`, +19 more |
| `0xfffffff00a104138` | `0xfffffff00a1082b8` | `128 → 128` | `1` | `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed`, `_findVMSpace`, `IODARTMapper`, +3 more |
| `0xfffffff00a106818` | `0xfffffff00a10a9a4` | `81 → 81` | `1` | `_iomdCacheReclaimStop`, `IODARTMapper`, `(%s) %s::%s: result=%d,_reclaimScheduled=%d\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffff00a108e18` | `0xfffffff00a10cfa4` | `115 → 115` | `1` | `_iovmFree`, `IODARTMapper`, `(%s) %s::%s: free request at 0x%08x has different number of clie…`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffff00a1098f4` | `0xfffffff00a10da80` | `13 → 13` | `1` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff00a109adc` | `0xfffffff00a10dc68` | `97 → 97` | `1` | `IODARTMapper.cpp`, `"%s: Request begin/end (0x%llx/0x%llx) not page aligned" @%s:%d` |
| `0xfffffff00a109c60` | `0xfffffff00a10ddec` | `147 → 147` | `1` | `_iovmInsertBatch`, `IODARTMapper`, `(%s) %s::%s: VM insert does not fit in VM Space %p - vsPageCount…`, `(%s) %s::%s: No VMSpace found for startAddress(%p)\n`, +2 more |
| `0xfffffff00a109eac` | `0xfffffff00a10e038` | `140 → 140` | `1` | `_findVMSpaceReserved`, `IODARTMapper`, `(%s) %s::%s: Allocated %d pages from page 0x%x in reserved DVA r…`, `(%s) %s::%s: Failed to allocate %d pages from page 0x%x in reser…`, +2 more |
| `0xfffffff00a10a0dc` | `0xfffffff00a10e268` | `90 → 90` | `1` | `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffff00a10a78c` | `0xfffffff00a10e918` | `13 → 13` | `1` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff00a10a7c0` | `0xfffffff00a10e94c` | `152 → 152` | `1` | `_setParameter`, `IODARTMapper`, `(%s) %s::%s: Logging options changed: 0x%08X\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffff00a10abbc` | `0xfffffff00a10ed48` | `13 → 13` | `1` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff00a10c148` | `0xfffffff00a1102d4` | `32 → 32` | `1` | `IODARTMapper.cpp`, `"%s: dynamic mapper dictionary contains reserved '%s' property" …` |
| `0xfffffff00a111598` | `0xfffffff00a115724` | `26 → 26` | `1` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff00a111600` | `0xfffffff00a11578c` | `8 → 8` | `1` | — |
| `0xfffffff00a111620` | `0xfffffff00a1157ac` | `14 → 14` | `1` | `IODARTMapper.cpp`, `"%s: VM space declined translation" @%s:%d` |
| `0xfffffff00a111658` | `0xfffffff00a1157e4` | `14 → 14` | `1` | `IODARTMapper.cpp`, `"%s: VM space declined remap translation" @%s:%d` |
| `0xfffffff00a111690` | `0xfffffff00a11581c` | `8 → 8` | `1` | — |
| `0xfffffff00a1116b0` | `0xfffffff00a11583c` | `21 → 21` | `1` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff00a111704` | `0xfffffff00a115890` | `22 → 22` | `1` | `IODARTMapper.cpp`, `"%s: dynamic mapper dictionary contains reserved '%s' property" …` |

<details>
<summary><i>View normalized instruction diffs (top 35 of 35)</i></summary>

##### `0xfffffff00a10638c` → `0xfffffff00a10a50c` (117 → 120 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff00a1063b8: casalb w8, w10, [x9]
- 0xfffffff00a1063bc: cbnz w8, 0xfffffff00a10651c
+ 0xfffffff00a10a53c: cbnz w8, 0xfffffff00a10a6a8
  0xfffffff00a1064bc: cmp w9, #0x1
- 0xfffffff00a1064c0: b.ne 0xfffffff00a106530
+ 0xfffffff00a10a640: b.ne 0xfffffff00a10a6bc
  0xfffffff00a1064d8: ldr w8, [x8, #0x8]
- 0xfffffff00a1064dc: tbnz w8, #0x1f, 0xfffffff00a10651c
+ 0xfffffff00a10a65c: tbnz w8, #0x1f, 0xfffffff00a10a6a8
  0xfffffff00a1064f0: cmp w8, w9
- 0xfffffff00a1064f4: b.ne 0xfffffff00a106514
+ 0xfffffff00a10a674: b.ne 0xfffffff00a10a6a0
+ 0xfffffff00a10a678: mov x0, x19
+ 0xfffffff00a10a67c: bl 0xfffffff00a10a748
+ 0xfffffff00a10a680: tbnz w0, #0x0, 0xfffffff00a10a6a0
  0xfffffff00a10650c: ldrb w8, [x19, #0x1e0]
- 0xfffffff00a106510: tbnz w8, #0x0, 0xfffffff00a10653c
+ 0xfffffff00a10a69c: tbnz w8, #0x0, 0xfffffff00a10a6e0
  0xfffffff00a106534: mov w9, #0x8a3
- 0xfffffff00a106538: b 0xfffffff00a106544
- 0xfffffff00a10653c: ldr x8, [x19, #0xd8]
- 0xfffffff00a106540: mov w9, #0x8b4
  0xfffffff00a10655c: bl 0xfffffff00a111c58
+ 0xfffffff00a10a6e0: ldr x8, [x19, #0xd8]
+ 0xfffffff00a10a6e4: mov w9, #0x8b7
+ 0xfffffff00a10a6e8: b 0xfffffff00a10a6c4
```
##### `0xfffffff00a106f5c` → `0xfffffff00a10b0e8` (430 → 430 instrs — refs: '_iovmAllocDMACommand', 'IODARTMapper', '(%s) %s::%s: Zero-length IODC %p at offset 0x%llx\n')
```diff
  0xfffffff00a1072a4: ldr x8, [x19, #0xd8]
- 0xfffffff00a1072a8: mov w9, #0xc04
+ 0xfffffff00a10b434: mov w9, #0xc07
  0xfffffff00a1075a8: ldr x8, [x19, #0xd8]
- 0xfffffff00a1075ac: mov w9, #0xb9a
+ 0xfffffff00a10b738: mov w9, #0xb9d
  0xfffffff00a1075cc: ldr x8, [x19, #0xd8]
- 0xfffffff00a1075d0: mov w9, #0xb9c
+ 0xfffffff00a10b75c: mov w9, #0xb9f
  0xfffffff00a1075d8: ldr x8, [x19, #0xd8]
- 0xfffffff00a1075dc: mov w9, #0xba0
+ 0xfffffff00a10b768: mov w9, #0xba3
  0xfffffff00a1075fc: ldr x8, [x19, #0xd8]
- 0xfffffff00a107600: mov w9, #0xc02
+ 0xfffffff00a10b78c: mov w9, #0xc05
  0xfffffff00a107608: ldr x8, [x19, #0xd8]
- 0xfffffff00a10760c: mov w9, #0xc23
+ 0xfffffff00a10b798: mov w9, #0xc26
```
##### `0xfffffff00a10823c` → `0xfffffff00a10c3c8` (190 → 190 instrs — refs: '_addBatchSegment', 'IODARTMapper', '(%s) %s::%s: Failed to increase batch segment allocation, ma')
```diff
  0xfffffff00a1083a4: ldr x8, [x19, #0xd8]
- 0xfffffff00a1083a8: mov w9, #0xf74
+ 0xfffffff00a10c534: mov w9, #0xf77
  0xfffffff00a1084c8: ldr x8, [x19, #0xd8]
- 0xfffffff00a1084cc: mov w9, #0xf58
+ 0xfffffff00a10c658: mov w9, #0xf5b
  0xfffffff00a1084d4: ldr x8, [x19, #0xd8]
- 0xfffffff00a1084d8: mov w9, #0xf59
+ 0xfffffff00a10c664: mov w9, #0xf5c
  0xfffffff00a1084e0: ldr x8, [x19, #0xd8]
- 0xfffffff00a1084e4: mov w9, #0xf5a
+ 0xfffffff00a10c670: mov w9, #0xf5d
  0xfffffff00a1084ec: ldr x8, [x19, #0xd8]
- 0xfffffff00a1084f0: mov w9, #0xf5b
+ 0xfffffff00a10c67c: mov w9, #0xf5e
  0xfffffff00a108510: ldr x8, [x19, #0xd8]
- 0xfffffff00a108514: mov w9, #0xf7b
+ 0xfffffff00a10c6a0: mov w9, #0xf7e
```
##### `0xfffffff00a108b1c` → `0xfffffff00a10cca8` (191 → 191 instrs — refs: '_iovmFreeDMACommand', 'IODARTMapper', '(%s) %s::%s: _iomdCacheReclaimImmediate() failed!\n')
```diff
  0xfffffff00a108ccc: ldr x8, [x19, #0xd8]
- 0xfffffff00a108cd0: mov w9, #0xcd2
+ 0xfffffff00a10ce5c: mov w9, #0xcd5
  0xfffffff00a108dac: ldr x8, [x19, #0xd8]
- 0xfffffff00a108db0: mov w9, #0xc89
+ 0xfffffff00a10cf3c: mov w9, #0xc8c
  0xfffffff00a108db8: ldr x8, [x19, #0xd8]
- 0xfffffff00a108dbc: mov w9, #0xc8d
+ 0xfffffff00a10cf48: mov w9, #0xc90
  0xfffffff00a108ddc: ldr x8, [x19, #0xd8]
- 0xfffffff00a108de0: mov w9, #0xca9
+ 0xfffffff00a10cf6c: mov w9, #0xcac
  0xfffffff00a108de8: ldr x8, [x19, #0xd8]
- 0xfffffff00a108dec: mov w9, #0xcaa
+ 0xfffffff00a10cf78: mov w9, #0xcad
  0xfffffff00a108df4: ldr x8, [x19, #0xd8]
- 0xfffffff00a108df8: mov w9, #0xcab
+ 0xfffffff00a10cf84: mov w9, #0xcae
```
##### `0xfffffff00a1094e0` → `0xfffffff00a10d66c` (247 → 247 instrs — refs: 'iommu-parent', '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffff00a109828: ldr x8, [x19, #0xd8]
- 0xfffffff00a10982c: mov w9, #0xd0e
+ 0xfffffff00a10d9b8: mov w9, #0xd11
  0xfffffff00a10984c: ldr x8, [x19, #0xd8]
- 0xfffffff00a109850: mov w9, #0xd16
+ 0xfffffff00a10d9dc: mov w9, #0xd19
  0xfffffff00a109858: ldr x8, [x19, #0xd8]
- 0xfffffff00a10985c: mov w9, #0xd25
+ 0xfffffff00a10d9e8: mov w9, #0xd28
  0xfffffff00a109864: ldr x8, [x19, #0xd8]
- 0xfffffff00a109868: mov w9, #0xd2f
+ 0xfffffff00a10d9f4: mov w9, #0xd32
  0xfffffff00a109870: ldr x8, [x19, #0xd8]
- 0xfffffff00a109874: mov w9, #0xd32
+ 0xfffffff00a10da00: mov w9, #0xd35
  0xfffffff00a109898: ldr w9, [x19, #0x110]
- 0xfffffff00a10989c: mov w10, #0xcf6
+ 0xfffffff00a10da28: mov w10, #0xcf9
```
##### `0xfffffff00a105e9c` → `0xfffffff00a10a01c` (187 → 187 instrs — refs: '_iovmFree', 'IODARTMapper', '(%s) %s::%s: mapper has no allocations\n')
```diff
  0xfffffff00a106134: ldr x8, [x19, #0xd8]
- 0xfffffff00a106138: mov w9, #0x100d
+ 0xfffffff00a10a2b8: mov w9, #0x1010
  0xfffffff00a106140: ldr x8, [x19, #0xd8]
- 0xfffffff00a106144: mov w9, #0x100b
+ 0xfffffff00a10a2c4: mov w9, #0x100e
  0xfffffff00a106164: ldr x8, [x19, #0xd8]
- 0xfffffff00a106168: mov w9, #0x1032
+ 0xfffffff00a10a2e8: mov w9, #0x1035
  0xfffffff00a106170: ldr x8, [x19, #0xd8]
- 0xfffffff00a106174: mov w9, #0x1051
+ 0xfffffff00a10a2f4: mov w9, #0x1054
  0xfffffff00a10617c: ldr x8, [x19, #0xd8]
- 0xfffffff00a106180: mov w9, #0x1057
+ 0xfffffff00a10a300: mov w9, #0x105a
```
##### `0xfffffff00a106974` → `0xfffffff00a10ab00` (378 → 378 instrs — refs: 'iovmMapMemory', 'IODARTMapper', '(%s) %s::%s: Rejecting map request iodc=%p, iomd=%p, segleng')
```diff
  0xfffffff00a106f08: ldr x8, [x19, #0xd8]
- 0xfffffff00a106f0c: mov w9, #0x976
+ 0xfffffff00a10b098: mov w9, #0x979
  0xfffffff00a106f2c: ldr x8, [x19, #0xd8]
- 0xfffffff00a106f30: mov w9, #0x9e2
+ 0xfffffff00a10b0bc: mov w9, #0x9e5
  0xfffffff00a106f38: ldr x8, [x19, #0xd8]
- 0xfffffff00a106f3c: mov w9, #0x9e3
+ 0xfffffff00a10b0c8: mov w9, #0x9e6
  0xfffffff00a106f44: ldr x8, [x19, #0xd8]
- 0xfffffff00a106f48: mov w9, #0x990
+ 0xfffffff00a10b0d4: mov w9, #0x993
```
##### `0xfffffff00a10352c` → `0xfffffff00a1076ac` (171 → 171 instrs — refs: 'IODARTMapper.cpp', '"%s: Mapper not registered: 0x%08x" @%s:%d', 'iommu-dart-translation')
```diff
  0xfffffff00a103668: ldr x8, [x19, #0xd8]
- 0xfffffff00a10366c: mov w9, #0x12b6
+ 0xfffffff00a1077ec: mov w9, #0x12b9
  0xfffffff00a1037a8: ldr x8, [x19, #0xd8]
- 0xfffffff00a1037ac: mov w9, #0x127f
+ 0xfffffff00a10792c: mov w9, #0x1282
  0xfffffff00a1037cc: ldr x8, [x19, #0xd8]
- 0xfffffff00a1037d0: mov w9, #0x12aa
+ 0xfffffff00a107950: mov w9, #0x12ad
```
##### `0xfffffff00a108534` → `0xfffffff00a10c6c0` (147 → 147 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff00a1086cc: ldr x8, [x19, #0xd8]
- 0xfffffff00a1086d0: mov w9, #0xf97
+ 0xfffffff00a10c85c: mov w9, #0xf9a
  0xfffffff00a1086d8: ldr x8, [x19, #0xd8]
- 0xfffffff00a1086dc: mov w9, #0xf98
+ 0xfffffff00a10c868: mov w9, #0xf9b
  0xfffffff00a1086e4: ldr x8, [x19, #0xd8]
- 0xfffffff00a1086e8: mov w9, #0xf99
+ 0xfffffff00a10c874: mov w9, #0xf9c
```
##### `0xfffffff00a1087e8` → `0xfffffff00a10c974` (205 → 205 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffff00a108a58: ldr x8, [x19, #0xd8]
- 0xfffffff00a108a5c: mov w9, #0xb37
+ 0xfffffff00a10cbe8: mov w9, #0xb3a
  0xfffffff00a108acc: ldr x8, [x19, #0xd8]
- 0xfffffff00a108ad0: mov w9, #0xb2a
+ 0xfffffff00a10cc5c: mov w9, #0xb2d
  0xfffffff00a108af0: ldr x8, [x19, #0xd8]
- 0xfffffff00a108af4: mov w9, #0xb02
+ 0xfffffff00a10cc80: mov w9, #0xb05
```
##### `0xfffffff00a107614` → `0xfffffff00a10b7a0` (330 → 330 instrs — refs: '_iovmAlloc', 'IODARTMapper', '(%s) %s::%s: allocation request for inactive DART: %d pages ')
```diff
  0xfffffff00a107b0c: ldr x8, [x19, #0xd8]
- 0xfffffff00a107b10: mov w9, #0xe02
+ 0xfffffff00a10bc9c: mov w9, #0xe05
  0xfffffff00a107b30: ldr x8, [x19, #0xd8]
- 0xfffffff00a107b34: mov w9, #0xdc3
+ 0xfffffff00a10bcc0: mov w9, #0xdc6
```
##### `0xfffffff00a107b5c` → `0xfffffff00a10bce8` (440 → 440 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffff00a1081e0: ldr x8, [x23, #0xd8]
- 0xfffffff00a1081e4: mov w9, #0xa3f
+ 0xfffffff00a10c370: mov w9, #0xa42
  0xfffffff00a108204: ldr x8, [x23, #0xd8]
- 0xfffffff00a108208: mov w9, #0xae1
+ 0xfffffff00a10c394: mov w9, #0xae4
```
##### `0xfffffff00a10907c` → `0xfffffff00a10d208` (72 → 72 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff00a10916c: ldr x8, [x19, #0xd8]
- 0xfffffff00a109170: mov w9, #0xc4e
+ 0xfffffff00a10d2fc: mov w9, #0xc51
  0xfffffff00a109178: ldr x8, [x19, #0xd8]
- 0xfffffff00a10917c: mov w9, #0xc5d
+ 0xfffffff00a10d308: mov w9, #0xc60
```
##### `0xfffffff00a10a48c` → `0xfffffff00a10e618` (94 → 94 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff00a10a5d4: ldr x8, [x19, #0xd8]
- 0xfffffff00a10a5d8: mov w9, #0x1111
+ 0xfffffff00a10e764: mov w9, #0x1114
  0xfffffff00a10a5e0: ldr x8, [x19, #0xd8]
- 0xfffffff00a10a5e4: mov w9, #0x111a
+ 0xfffffff00a10e770: mov w9, #0x111d
```
##### `0xfffffff00a10abf0` → `0xfffffff00a10ed7c` (384 → 384 instrs — refs: 'callPlatformFunction', 'IODARTMapper', '(%s) %s::%s: passed object %p is not IODARTVMAllocator\n')
```diff
  0xfffffff00a10b1c0: ldr x8, [x20, #0xd8]
- 0xfffffff00a10b1c4: mov w9, #0x1320
+ 0xfffffff00a10f350: mov w9, #0x1323
  0xfffffff00a10b1cc: ldr x8, [x20, #0xd8]
- 0xfffffff00a10b1d0: mov w9, #0x13b4
+ 0xfffffff00a10f35c: mov w9, #0x13b7
```
##### `0xfffffff00a10b1f0` → `0xfffffff00a10f37c` (887 → 887 instrs — refs: 'iommu-parent', 'NewIODARTMapper', 'IODARTMapper')
```diff
  0xfffffff00a10bf78: ldr x8, [x26, #0xd8]
- 0xfffffff00a10bf7c: mov w9, #0x12ee
+ 0xfffffff00a110108: mov w9, #0x12f1
  0xfffffff00a10bfa8: bl 0xfffffff00a1116b0
- 0xfffffff00a10bfac: mov w8, #0x14d8
+ 0xfffffff00a110138: mov w8, #0x14db
```
##### `0xfffffff00a104138` → `0xfffffff00a1082b8` (128 → 128 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed', '_findVMSpace')
```diff
  0xfffffff00a1041b8: ldr x8, [x21, #0xd8]
- 0xfffffff00a1041bc: mov w9, #0xd64
+ 0xfffffff00a10833c: mov w9, #0xd67
```
##### `0xfffffff00a106818` → `0xfffffff00a10a9a4` (81 → 81 instrs — refs: '_iomdCacheReclaimStop', 'IODARTMapper', '(%s) %s::%s: result=%d,_reclaimScheduled=%d\n')
```diff
  0xfffffff00a106938: ldr x8, [x19, #0xd8]
- 0xfffffff00a10693c: mov w9, #0x925
+ 0xfffffff00a10aac8: mov w9, #0x928
```
##### `0xfffffff00a108e18` → `0xfffffff00a10cfa4` (115 → 115 instrs — refs: '_iovmFree', 'IODARTMapper', '(%s) %s::%s: free request at 0x%08x has different number of ')
```diff
  0xfffffff00a108fc0: ldr x8, [x20, #0xd8]
- 0xfffffff00a108fc4: mov w9, #0xfcb
+ 0xfffffff00a10d150: mov w9, #0xfce
```
##### `0xfffffff00a1098f4` → `0xfffffff00a10da80` (13 → 13 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff00a109904: ldr x8, [x8, #0xd8]
- 0xfffffff00a109908: mov w9, #0xd84
+ 0xfffffff00a10da94: mov w9, #0xd87
```
##### `0xfffffff00a109adc` → `0xfffffff00a10dc68` (97 → 97 instrs — refs: 'IODARTMapper.cpp', '"%s: Request begin/end (0x%llx/0x%llx) not page aligned" @%s')
```diff
  0xfffffff00a109c38: ldr x9, [x19, #0xd8]
- 0xfffffff00a109c3c: mov w10, #0xe90
+ 0xfffffff00a10ddc8: mov w10, #0xe93
```
##### `0xfffffff00a109c60` → `0xfffffff00a10ddec` (147 → 147 instrs — refs: '_iovmInsertBatch', 'IODARTMapper', '(%s) %s::%s: VM insert does not fit in VM Space %p - vsPageC')
```diff
  0xfffffff00a109e88: ldr x8, [x19, #0xd8]
- 0xfffffff00a109e8c: mov w9, #0xef0
+ 0xfffffff00a10e018: mov w9, #0xef3
```
##### `0xfffffff00a109eac` → `0xfffffff00a10e038` (140 → 140 instrs — refs: '_findVMSpaceReserved', 'IODARTMapper', '(%s) %s::%s: Allocated %d pages from page 0x%x in reserved D')
```diff
  0xfffffff00a10a0b8: ldr x8, [x21, #0xd8]
- 0xfffffff00a10a0bc: mov w9, #0xed1
+ 0xfffffff00a10e248: mov w9, #0xed4
```
##### `0xfffffff00a10a0dc` → `0xfffffff00a10e268` (90 → 90 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffff00a10a220: ldr x8, [x19, #0xd8]
- 0xfffffff00a10a224: mov w9, #0x1071
+ 0xfffffff00a10e3b0: mov w9, #0x1074
```
##### `0xfffffff00a10a78c` → `0xfffffff00a10e918` (13 → 13 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff00a10a79c: ldr x8, [x8, #0xd8]
- 0xfffffff00a10a7a0: mov w9, #0x1182
+ 0xfffffff00a10e92c: mov w9, #0x1185
```
##### `0xfffffff00a10a7c0` → `0xfffffff00a10e94c` (152 → 152 instrs — refs: '_setParameter', 'IODARTMapper', '(%s) %s::%s: Logging options changed: 0x%08X\n')
```diff
  0xfffffff00a10a9fc: ldr x8, [x19, #0xd8]
- 0xfffffff00a10aa00: mov w9, #0x11ed
+ 0xfffffff00a10eb8c: mov w9, #0x11f0
```
##### `0xfffffff00a10abbc` → `0xfffffff00a10ed48` (13 → 13 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff00a10abcc: ldr x8, [x0, #0xd8]
- 0xfffffff00a10abd0: mov w9, #0x12ee
+ 0xfffffff00a10ed5c: mov w9, #0x12f1
```
##### `0xfffffff00a10c148` → `0xfffffff00a1102d4` (32 → 32 instrs — refs: 'IODARTMapper.cpp', '"%s: dynamic mapper dictionary contains reserved \'%s\' proper')
```diff
  0xfffffff00a10c1a4: retab
- 0xfffffff00a10c1a8: mov w8, #0x145f
+ 0xfffffff00a110334: mov w8, #0x1462
```
##### `0xfffffff00a111598` → `0xfffffff00a115724` (26 → 26 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff00a1115dc: ldr x8, [x19, #0xd8]
- 0xfffffff00a1115e0: mov w9, #0x1009
+ 0xfffffff00a11576c: mov w9, #0x100c
```
##### `0xfffffff00a111600` → `0xfffffff00a11578c` (8 → 8 instrs)
```diff
  0xfffffff00a111614: ldr x8, [x0, #0xd8]
- 0xfffffff00a111618: mov w9, #0x987
+ 0xfffffff00a1157a4: mov w9, #0x98a
```
##### `0xfffffff00a111620` → `0xfffffff00a1157ac` (14 → 14 instrs — refs: 'IODARTMapper.cpp', '"%s: VM space declined translation" @%s:%d')
```diff
  0xfffffff00a111634: ldr x8, [x0, #0xd8]
- 0xfffffff00a111638: mov w9, #0xabf
+ 0xfffffff00a1157c4: mov w9, #0xac2
```
##### `0xfffffff00a111658` → `0xfffffff00a1157e4` (14 → 14 instrs — refs: 'IODARTMapper.cpp', '"%s: VM space declined remap translation" @%s:%d')
```diff
  0xfffffff00a11166c: ldr x8, [x0, #0xd8]
- 0xfffffff00a111670: mov w9, #0xad9
+ 0xfffffff00a1157fc: mov w9, #0xadc
```
##### `0xfffffff00a111690` → `0xfffffff00a11581c` (8 → 8 instrs)
```diff
  0xfffffff00a1116a4: ldr x8, [x0, #0xd8]
- 0xfffffff00a1116a8: mov w9, #0xb0b
+ 0xfffffff00a115834: mov w9, #0xb0e
```
##### `0xfffffff00a1116b0` → `0xfffffff00a11583c` (21 → 21 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff00a1116e0: blraa x8, x16
- 0xfffffff00a1116e4: mov w8, #0x14e2
+ 0xfffffff00a115870: mov w8, #0x14e5
```
##### `0xfffffff00a111704` → `0xfffffff00a115890` (22 → 22 instrs — refs: 'IODARTMapper.cpp', '"%s: dynamic mapper dictionary contains reserved \'%s\' proper')
```diff
  0xfffffff00a111738: blraa x8, x16
- 0xfffffff00a11173c: mov w8, #0x1458
+ 0xfffffff00a1158c8: mov w8, #0x145b
```
</details>

#### Added Functions (1)

| New VA | Instrs | Referenced Strings |
| :--- | ---: | :--- |
| `0xfffffff00a10a748` | `50` | `_iomdCacheReclaimIsRunning`, `IODARTMapper`, `(%s) %s::%s: result=%d,_reclaimScheduled=%d\n` |

#### Removed Functions (1)

| Old VA | Instrs | Referenced Strings |
| :--- | ---: | :--- |
| `0xfffffff00a106668` | `50` | `_iomdCacheReclaimIsRunning`, `IODARTMapper`, `(%s) %s::%s: result=%d,_reclaimScheduled=%d\n` |
