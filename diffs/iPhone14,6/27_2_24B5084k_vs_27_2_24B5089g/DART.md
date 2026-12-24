# DART High-Level Diff: 27.2 beta (24B5084k) → 27.2 beta 2 (24B5089g)

## Kext Overview

| Kext | Status | Functions (Old → New) | Changed / Added / Removed | Strings (+/-) |
| :--- | :--- | :---: | :---: | :---: |
| `com.apple.driver.AppleT8110DART` | `changed` | `171 → 171` | `1 / +0 / -0` | `+0 / -0` |
| `com.apple.driver.IODARTFamily` | `changed` | `398 → 398` | `35 / +1 / -1` | `+0 / -0` |

## `com.apple.driver.AppleT8110DART` — 🔄 CHANGED

- **Fileset VM**: `0xfffffff007758f40` → `0xfffffff007759cb0`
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
| `0xfffffff00944ceac` | `0xfffffff00945292c` | `416 → 416` | `1` | `SMMU`, `DART`, ` after shutdown`, `_fatalException`, +28 more |

<details>
<summary><i>View normalized instruction diffs (top 1 of 1)</i></summary>

##### `0xfffffff00944ceac` → `0xfffffff00945292c` (416 → 416 instrs — refs: 'SMMU', 'DART', ' after shutdown')
```diff
  0xfffffff00944d204: ldrsw x16, [x17, x16, lsl #2]
- 0xfffffff00944d208: adr x17, 0xfffffff00944d208
+ 0xfffffff009452c88: adr x17, 0xfffffff009452c88
```
</details>

## `com.apple.driver.IODARTFamily` — 🔄 CHANGED

- **Fileset VM**: `0xfffffff0078362f0` → `0xfffffff007837140`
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
| `0xfffffff0099b552c` | `0xfffffff0099bd5ac` | `117 → 120` | `14` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff0099b60fc` | `0xfffffff0099be188` | `430 → 430` | `6` | `_iovmAllocDMACommand`, `IODARTMapper`, `(%s) %s::%s: Zero-length IODC %p at offset 0x%llx\n`, `(%s) %s::%s: VM Space not found for remap %#x\n`, +3 more |
| `0xfffffff0099b73dc` | `0xfffffff0099bf468` | `190 → 190` | `6` | `_addBatchSegment`, `IODARTMapper`, `(%s) %s::%s: Failed to increase batch segment allocation, max se…`, `/IODARTMapper.cpp`, +2 more |
| `0xfffffff0099b7cbc` | `0xfffffff0099bfd48` | `191 → 191` | `6` | `_iovmFreeDMACommand`, `IODARTMapper`, `(%s) %s::%s: _iomdCacheReclaimImmediate() failed!\n`, `/IODARTMapper.cpp`, +2 more |
| `0xfffffff0099b8680` | `0xfffffff0099c070c` | `247 → 247` | `6` | `iommu-parent`, `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed`, `(%s) %s:%u: REQUIRE failed`, +2 more |
| `0xfffffff0099b503c` | `0xfffffff0099bd0bc` | `187 → 187` | `5` | `_iovmFree`, `IODARTMapper`, `(%s) %s::%s: mapper has no allocations\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffff0099b5b14` | `0xfffffff0099bdba0` | `378 → 378` | `4` | `iovmMapMemory`, `IODARTMapper`, `(%s) %s::%s: Rejecting map request iodc=%p, iomd=%p, seglength=0…`, `(%s) %s::%s: Map request failed (0x%08x) iodc=%p, iomd=%p, lengt…`, +2 more |
| `0xfffffff0099b26cc` | `0xfffffff0099ba74c` | `171 → 171` | `3` | `IODARTMapper.cpp`, `"%s: Mapper not registered: 0x%08x" @%s:%d`, `iommu-dart-translation`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffff0099b76d4` | `0xfffffff0099bf760` | `147 → 147` | `3` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff0099b7988` | `0xfffffff0099bfa14` | `205 → 205` | `3` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffff0099b67b4` | `0xfffffff0099be840` | `330 → 330` | `2` | `_iovmAlloc`, `IODARTMapper`, `(%s) %s::%s: allocation request for inactive DART: %d pages IODC…`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffff0099b6cfc` | `0xfffffff0099bed88` | `440 → 440` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffff0099b821c` | `0xfffffff0099c02a8` | `72 → 72` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff0099b962c` | `0xfffffff0099c16b8` | `94 → 94` | `2` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff0099b9d90` | `0xfffffff0099c1e1c` | `384 → 384` | `2` | `callPlatformFunction`, `IODARTMapper`, `(%s) %s::%s: passed object %p is not IODARTVMAllocator\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffff0099ba390` | `0xfffffff0099c241c` | `887 → 887` | `2` | `iommu-parent`, `NewIODARTMapper`, `IODARTMapper`, `(%s) %s::%s: %s: device %p already has an iommu-parent %p\n`, +19 more |
| `0xfffffff0099b32d8` | `0xfffffff0099bb358` | `128 → 128` | `1` | `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed`, `_findVMSpace`, `IODARTMapper`, +3 more |
| `0xfffffff0099b59b8` | `0xfffffff0099bda44` | `81 → 81` | `1` | `_iomdCacheReclaimStop`, `IODARTMapper`, `(%s) %s::%s: result=%d,_reclaimScheduled=%d\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffff0099b7fb8` | `0xfffffff0099c0044` | `115 → 115` | `1` | `_iovmFree`, `IODARTMapper`, `(%s) %s::%s: free request at 0x%08x has different number of clie…`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffff0099b8a94` | `0xfffffff0099c0b20` | `13 → 13` | `1` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff0099b8c7c` | `0xfffffff0099c0d08` | `97 → 97` | `1` | `IODARTMapper.cpp`, `"%s: Request begin/end (0x%llx/0x%llx) not page aligned" @%s:%d` |
| `0xfffffff0099b8e00` | `0xfffffff0099c0e8c` | `147 → 147` | `1` | `_iovmInsertBatch`, `IODARTMapper`, `(%s) %s::%s: VM insert does not fit in VM Space %p - vsPageCount…`, `(%s) %s::%s: No VMSpace found for startAddress(%p)\n`, +2 more |
| `0xfffffff0099b904c` | `0xfffffff0099c10d8` | `140 → 140` | `1` | `_findVMSpaceReserved`, `IODARTMapper`, `(%s) %s::%s: Allocated %d pages from page 0x%x in reserved DVA r…`, `(%s) %s::%s: Failed to allocate %d pages from page 0x%x in reser…`, +2 more |
| `0xfffffff0099b927c` | `0xfffffff0099c1308` | `90 → 90` | `1` | `/IODARTMapper.cpp`, `(%s) %s:%u: VERIFY failed` |
| `0xfffffff0099b992c` | `0xfffffff0099c19b8` | `13 → 13` | `1` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff0099b9960` | `0xfffffff0099c19ec` | `152 → 152` | `1` | `_setParameter`, `IODARTMapper`, `(%s) %s::%s: Logging options changed: 0x%08X\n`, `/IODARTMapper.cpp`, +1 more |
| `0xfffffff0099b9d5c` | `0xfffffff0099c1de8` | `13 → 13` | `1` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff0099bb2e8` | `0xfffffff0099c3374` | `32 → 32` | `1` | `IODARTMapper.cpp`, `"%s: dynamic mapper dictionary contains reserved '%s' property" …` |
| `0xfffffff0099c0738` | `0xfffffff0099c87c4` | `26 → 26` | `1` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff0099c07a0` | `0xfffffff0099c882c` | `8 → 8` | `1` | — |
| `0xfffffff0099c07c0` | `0xfffffff0099c884c` | `14 → 14` | `1` | `IODARTMapper.cpp`, `"%s: VM space declined translation" @%s:%d` |
| `0xfffffff0099c07f8` | `0xfffffff0099c8884` | `14 → 14` | `1` | `IODARTMapper.cpp`, `"%s: VM space declined remap translation" @%s:%d` |
| `0xfffffff0099c0830` | `0xfffffff0099c88bc` | `8 → 8` | `1` | — |
| `0xfffffff0099c0850` | `0xfffffff0099c88dc` | `21 → 21` | `1` | `/IODARTMapper.cpp`, `(%s) %s:%u: REQUIRE failed` |
| `0xfffffff0099c08a4` | `0xfffffff0099c8930` | `22 → 22` | `1` | `IODARTMapper.cpp`, `"%s: dynamic mapper dictionary contains reserved '%s' property" …` |

<details>
<summary><i>View normalized instruction diffs (top 35 of 35)</i></summary>

##### `0xfffffff0099b552c` → `0xfffffff0099bd5ac` (117 → 120 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff0099b5558: casalb w8, w10, [x9]
- 0xfffffff0099b555c: cbnz w8, 0xfffffff0099b56bc
+ 0xfffffff0099bd5dc: cbnz w8, 0xfffffff0099bd748
  0xfffffff0099b565c: cmp w9, #0x1
- 0xfffffff0099b5660: b.ne 0xfffffff0099b56d0
+ 0xfffffff0099bd6e0: b.ne 0xfffffff0099bd75c
  0xfffffff0099b5678: ldr w8, [x8, #0x8]
- 0xfffffff0099b567c: tbnz w8, #0x1f, 0xfffffff0099b56bc
+ 0xfffffff0099bd6fc: tbnz w8, #0x1f, 0xfffffff0099bd748
  0xfffffff0099b5690: cmp w8, w9
- 0xfffffff0099b5694: b.ne 0xfffffff0099b56b4
+ 0xfffffff0099bd714: b.ne 0xfffffff0099bd740
+ 0xfffffff0099bd718: mov x0, x19
+ 0xfffffff0099bd71c: bl 0xfffffff0099bd7e8
+ 0xfffffff0099bd720: tbnz w0, #0x0, 0xfffffff0099bd740
  0xfffffff0099b56ac: ldrb w8, [x19, #0x1e0]
- 0xfffffff0099b56b0: tbnz w8, #0x0, 0xfffffff0099b56dc
+ 0xfffffff0099bd73c: tbnz w8, #0x0, 0xfffffff0099bd780
  0xfffffff0099b56d4: mov w9, #0x8a3
- 0xfffffff0099b56d8: b 0xfffffff0099b56e4
- 0xfffffff0099b56dc: ldr x8, [x19, #0xd8]
- 0xfffffff0099b56e0: mov w9, #0x8b4
  0xfffffff0099b56fc: bl 0xfffffff0099c0df8
+ 0xfffffff0099bd780: ldr x8, [x19, #0xd8]
+ 0xfffffff0099bd784: mov w9, #0x8b7
+ 0xfffffff0099bd788: b 0xfffffff0099bd764
```
##### `0xfffffff0099b60fc` → `0xfffffff0099be188` (430 → 430 instrs — refs: '_iovmAllocDMACommand', 'IODARTMapper', '(%s) %s::%s: Zero-length IODC %p at offset 0x%llx\n')
```diff
  0xfffffff0099b6444: ldr x8, [x19, #0xd8]
- 0xfffffff0099b6448: mov w9, #0xc04
+ 0xfffffff0099be4d4: mov w9, #0xc07
  0xfffffff0099b6748: ldr x8, [x19, #0xd8]
- 0xfffffff0099b674c: mov w9, #0xb9a
+ 0xfffffff0099be7d8: mov w9, #0xb9d
  0xfffffff0099b676c: ldr x8, [x19, #0xd8]
- 0xfffffff0099b6770: mov w9, #0xb9c
+ 0xfffffff0099be7fc: mov w9, #0xb9f
  0xfffffff0099b6778: ldr x8, [x19, #0xd8]
- 0xfffffff0099b677c: mov w9, #0xba0
+ 0xfffffff0099be808: mov w9, #0xba3
  0xfffffff0099b679c: ldr x8, [x19, #0xd8]
- 0xfffffff0099b67a0: mov w9, #0xc02
+ 0xfffffff0099be82c: mov w9, #0xc05
  0xfffffff0099b67a8: ldr x8, [x19, #0xd8]
- 0xfffffff0099b67ac: mov w9, #0xc23
+ 0xfffffff0099be838: mov w9, #0xc26
```
##### `0xfffffff0099b73dc` → `0xfffffff0099bf468` (190 → 190 instrs — refs: '_addBatchSegment', 'IODARTMapper', '(%s) %s::%s: Failed to increase batch segment allocation, ma')
```diff
  0xfffffff0099b7544: ldr x8, [x19, #0xd8]
- 0xfffffff0099b7548: mov w9, #0xf74
+ 0xfffffff0099bf5d4: mov w9, #0xf77
  0xfffffff0099b7668: ldr x8, [x19, #0xd8]
- 0xfffffff0099b766c: mov w9, #0xf58
+ 0xfffffff0099bf6f8: mov w9, #0xf5b
  0xfffffff0099b7674: ldr x8, [x19, #0xd8]
- 0xfffffff0099b7678: mov w9, #0xf59
+ 0xfffffff0099bf704: mov w9, #0xf5c
  0xfffffff0099b7680: ldr x8, [x19, #0xd8]
- 0xfffffff0099b7684: mov w9, #0xf5a
+ 0xfffffff0099bf710: mov w9, #0xf5d
  0xfffffff0099b768c: ldr x8, [x19, #0xd8]
- 0xfffffff0099b7690: mov w9, #0xf5b
+ 0xfffffff0099bf71c: mov w9, #0xf5e
  0xfffffff0099b76b0: ldr x8, [x19, #0xd8]
- 0xfffffff0099b76b4: mov w9, #0xf7b
+ 0xfffffff0099bf740: mov w9, #0xf7e
```
##### `0xfffffff0099b7cbc` → `0xfffffff0099bfd48` (191 → 191 instrs — refs: '_iovmFreeDMACommand', 'IODARTMapper', '(%s) %s::%s: _iomdCacheReclaimImmediate() failed!\n')
```diff
  0xfffffff0099b7e6c: ldr x8, [x19, #0xd8]
- 0xfffffff0099b7e70: mov w9, #0xcd2
+ 0xfffffff0099bfefc: mov w9, #0xcd5
  0xfffffff0099b7f4c: ldr x8, [x19, #0xd8]
- 0xfffffff0099b7f50: mov w9, #0xc89
+ 0xfffffff0099bffdc: mov w9, #0xc8c
  0xfffffff0099b7f58: ldr x8, [x19, #0xd8]
- 0xfffffff0099b7f5c: mov w9, #0xc8d
+ 0xfffffff0099bffe8: mov w9, #0xc90
  0xfffffff0099b7f7c: ldr x8, [x19, #0xd8]
- 0xfffffff0099b7f80: mov w9, #0xca9
+ 0xfffffff0099c000c: mov w9, #0xcac
  0xfffffff0099b7f88: ldr x8, [x19, #0xd8]
- 0xfffffff0099b7f8c: mov w9, #0xcaa
+ 0xfffffff0099c0018: mov w9, #0xcad
  0xfffffff0099b7f94: ldr x8, [x19, #0xd8]
- 0xfffffff0099b7f98: mov w9, #0xcab
+ 0xfffffff0099c0024: mov w9, #0xcae
```
##### `0xfffffff0099b8680` → `0xfffffff0099c070c` (247 → 247 instrs — refs: 'iommu-parent', '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffff0099b89c8: ldr x8, [x19, #0xd8]
- 0xfffffff0099b89cc: mov w9, #0xd0e
+ 0xfffffff0099c0a58: mov w9, #0xd11
  0xfffffff0099b89ec: ldr x8, [x19, #0xd8]
- 0xfffffff0099b89f0: mov w9, #0xd16
+ 0xfffffff0099c0a7c: mov w9, #0xd19
  0xfffffff0099b89f8: ldr x8, [x19, #0xd8]
- 0xfffffff0099b89fc: mov w9, #0xd25
+ 0xfffffff0099c0a88: mov w9, #0xd28
  0xfffffff0099b8a04: ldr x8, [x19, #0xd8]
- 0xfffffff0099b8a08: mov w9, #0xd2f
+ 0xfffffff0099c0a94: mov w9, #0xd32
  0xfffffff0099b8a10: ldr x8, [x19, #0xd8]
- 0xfffffff0099b8a14: mov w9, #0xd32
+ 0xfffffff0099c0aa0: mov w9, #0xd35
  0xfffffff0099b8a38: ldr w9, [x19, #0x110]
- 0xfffffff0099b8a3c: mov w10, #0xcf6
+ 0xfffffff0099c0ac8: mov w10, #0xcf9
```
##### `0xfffffff0099b503c` → `0xfffffff0099bd0bc` (187 → 187 instrs — refs: '_iovmFree', 'IODARTMapper', '(%s) %s::%s: mapper has no allocations\n')
```diff
  0xfffffff0099b52d4: ldr x8, [x19, #0xd8]
- 0xfffffff0099b52d8: mov w9, #0x100d
+ 0xfffffff0099bd358: mov w9, #0x1010
  0xfffffff0099b52e0: ldr x8, [x19, #0xd8]
- 0xfffffff0099b52e4: mov w9, #0x100b
+ 0xfffffff0099bd364: mov w9, #0x100e
  0xfffffff0099b5304: ldr x8, [x19, #0xd8]
- 0xfffffff0099b5308: mov w9, #0x1032
+ 0xfffffff0099bd388: mov w9, #0x1035
  0xfffffff0099b5310: ldr x8, [x19, #0xd8]
- 0xfffffff0099b5314: mov w9, #0x1051
+ 0xfffffff0099bd394: mov w9, #0x1054
  0xfffffff0099b531c: ldr x8, [x19, #0xd8]
- 0xfffffff0099b5320: mov w9, #0x1057
+ 0xfffffff0099bd3a0: mov w9, #0x105a
```
##### `0xfffffff0099b5b14` → `0xfffffff0099bdba0` (378 → 378 instrs — refs: 'iovmMapMemory', 'IODARTMapper', '(%s) %s::%s: Rejecting map request iodc=%p, iomd=%p, segleng')
```diff
  0xfffffff0099b60a8: ldr x8, [x19, #0xd8]
- 0xfffffff0099b60ac: mov w9, #0x976
+ 0xfffffff0099be138: mov w9, #0x979
  0xfffffff0099b60cc: ldr x8, [x19, #0xd8]
- 0xfffffff0099b60d0: mov w9, #0x9e2
+ 0xfffffff0099be15c: mov w9, #0x9e5
  0xfffffff0099b60d8: ldr x8, [x19, #0xd8]
- 0xfffffff0099b60dc: mov w9, #0x9e3
+ 0xfffffff0099be168: mov w9, #0x9e6
  0xfffffff0099b60e4: ldr x8, [x19, #0xd8]
- 0xfffffff0099b60e8: mov w9, #0x990
+ 0xfffffff0099be174: mov w9, #0x993
```
##### `0xfffffff0099b26cc` → `0xfffffff0099ba74c` (171 → 171 instrs — refs: 'IODARTMapper.cpp', '"%s: Mapper not registered: 0x%08x" @%s:%d', 'iommu-dart-translation')
```diff
  0xfffffff0099b2808: ldr x8, [x19, #0xd8]
- 0xfffffff0099b280c: mov w9, #0x12b6
+ 0xfffffff0099ba88c: mov w9, #0x12b9
  0xfffffff0099b2948: ldr x8, [x19, #0xd8]
- 0xfffffff0099b294c: mov w9, #0x127f
+ 0xfffffff0099ba9cc: mov w9, #0x1282
  0xfffffff0099b296c: ldr x8, [x19, #0xd8]
- 0xfffffff0099b2970: mov w9, #0x12aa
+ 0xfffffff0099ba9f0: mov w9, #0x12ad
```
##### `0xfffffff0099b76d4` → `0xfffffff0099bf760` (147 → 147 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff0099b786c: ldr x8, [x19, #0xd8]
- 0xfffffff0099b7870: mov w9, #0xf97
+ 0xfffffff0099bf8fc: mov w9, #0xf9a
  0xfffffff0099b7878: ldr x8, [x19, #0xd8]
- 0xfffffff0099b787c: mov w9, #0xf98
+ 0xfffffff0099bf908: mov w9, #0xf9b
  0xfffffff0099b7884: ldr x8, [x19, #0xd8]
- 0xfffffff0099b7888: mov w9, #0xf99
+ 0xfffffff0099bf914: mov w9, #0xf9c
```
##### `0xfffffff0099b7988` → `0xfffffff0099bfa14` (205 → 205 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffff0099b7bf8: ldr x8, [x19, #0xd8]
- 0xfffffff0099b7bfc: mov w9, #0xb37
+ 0xfffffff0099bfc88: mov w9, #0xb3a
  0xfffffff0099b7c6c: ldr x8, [x19, #0xd8]
- 0xfffffff0099b7c70: mov w9, #0xb2a
+ 0xfffffff0099bfcfc: mov w9, #0xb2d
  0xfffffff0099b7c90: ldr x8, [x19, #0xd8]
- 0xfffffff0099b7c94: mov w9, #0xb02
+ 0xfffffff0099bfd20: mov w9, #0xb05
```
##### `0xfffffff0099b67b4` → `0xfffffff0099be840` (330 → 330 instrs — refs: '_iovmAlloc', 'IODARTMapper', '(%s) %s::%s: allocation request for inactive DART: %d pages ')
```diff
  0xfffffff0099b6cac: ldr x8, [x19, #0xd8]
- 0xfffffff0099b6cb0: mov w9, #0xe02
+ 0xfffffff0099bed3c: mov w9, #0xe05
  0xfffffff0099b6cd0: ldr x8, [x19, #0xd8]
- 0xfffffff0099b6cd4: mov w9, #0xdc3
+ 0xfffffff0099bed60: mov w9, #0xdc6
```
##### `0xfffffff0099b6cfc` → `0xfffffff0099bed88` (440 → 440 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffff0099b7380: ldr x8, [x23, #0xd8]
- 0xfffffff0099b7384: mov w9, #0xa3f
+ 0xfffffff0099bf410: mov w9, #0xa42
  0xfffffff0099b73a4: ldr x8, [x23, #0xd8]
- 0xfffffff0099b73a8: mov w9, #0xae1
+ 0xfffffff0099bf434: mov w9, #0xae4
```
##### `0xfffffff0099b821c` → `0xfffffff0099c02a8` (72 → 72 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff0099b830c: ldr x8, [x19, #0xd8]
- 0xfffffff0099b8310: mov w9, #0xc4e
+ 0xfffffff0099c039c: mov w9, #0xc51
  0xfffffff0099b8318: ldr x8, [x19, #0xd8]
- 0xfffffff0099b831c: mov w9, #0xc5d
+ 0xfffffff0099c03a8: mov w9, #0xc60
```
##### `0xfffffff0099b962c` → `0xfffffff0099c16b8` (94 → 94 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff0099b9774: ldr x8, [x19, #0xd8]
- 0xfffffff0099b9778: mov w9, #0x1111
+ 0xfffffff0099c1804: mov w9, #0x1114
  0xfffffff0099b9780: ldr x8, [x19, #0xd8]
- 0xfffffff0099b9784: mov w9, #0x111a
+ 0xfffffff0099c1810: mov w9, #0x111d
```
##### `0xfffffff0099b9d90` → `0xfffffff0099c1e1c` (384 → 384 instrs — refs: 'callPlatformFunction', 'IODARTMapper', '(%s) %s::%s: passed object %p is not IODARTVMAllocator\n')
```diff
  0xfffffff0099ba360: ldr x8, [x20, #0xd8]
- 0xfffffff0099ba364: mov w9, #0x1320
+ 0xfffffff0099c23f0: mov w9, #0x1323
  0xfffffff0099ba36c: ldr x8, [x20, #0xd8]
- 0xfffffff0099ba370: mov w9, #0x13b4
+ 0xfffffff0099c23fc: mov w9, #0x13b7
```
##### `0xfffffff0099ba390` → `0xfffffff0099c241c` (887 → 887 instrs — refs: 'iommu-parent', 'NewIODARTMapper', 'IODARTMapper')
```diff
  0xfffffff0099bb118: ldr x8, [x26, #0xd8]
- 0xfffffff0099bb11c: mov w9, #0x12ee
+ 0xfffffff0099c31a8: mov w9, #0x12f1
  0xfffffff0099bb148: bl 0xfffffff0099c0850
- 0xfffffff0099bb14c: mov w8, #0x14d8
+ 0xfffffff0099c31d8: mov w8, #0x14db
```
##### `0xfffffff0099b32d8` → `0xfffffff0099bb358` (128 → 128 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed', '_findVMSpace')
```diff
  0xfffffff0099b3358: ldr x8, [x21, #0xd8]
- 0xfffffff0099b335c: mov w9, #0xd64
+ 0xfffffff0099bb3dc: mov w9, #0xd67
```
##### `0xfffffff0099b59b8` → `0xfffffff0099bda44` (81 → 81 instrs — refs: '_iomdCacheReclaimStop', 'IODARTMapper', '(%s) %s::%s: result=%d,_reclaimScheduled=%d\n')
```diff
  0xfffffff0099b5ad8: ldr x8, [x19, #0xd8]
- 0xfffffff0099b5adc: mov w9, #0x925
+ 0xfffffff0099bdb68: mov w9, #0x928
```
##### `0xfffffff0099b7fb8` → `0xfffffff0099c0044` (115 → 115 instrs — refs: '_iovmFree', 'IODARTMapper', '(%s) %s::%s: free request at 0x%08x has different number of ')
```diff
  0xfffffff0099b8160: ldr x8, [x20, #0xd8]
- 0xfffffff0099b8164: mov w9, #0xfcb
+ 0xfffffff0099c01f0: mov w9, #0xfce
```
##### `0xfffffff0099b8a94` → `0xfffffff0099c0b20` (13 → 13 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff0099b8aa4: ldr x8, [x8, #0xd8]
- 0xfffffff0099b8aa8: mov w9, #0xd84
+ 0xfffffff0099c0b34: mov w9, #0xd87
```
##### `0xfffffff0099b8c7c` → `0xfffffff0099c0d08` (97 → 97 instrs — refs: 'IODARTMapper.cpp', '"%s: Request begin/end (0x%llx/0x%llx) not page aligned" @%s')
```diff
  0xfffffff0099b8dd8: ldr x9, [x19, #0xd8]
- 0xfffffff0099b8ddc: mov w10, #0xe90
+ 0xfffffff0099c0e68: mov w10, #0xe93
```
##### `0xfffffff0099b8e00` → `0xfffffff0099c0e8c` (147 → 147 instrs — refs: '_iovmInsertBatch', 'IODARTMapper', '(%s) %s::%s: VM insert does not fit in VM Space %p - vsPageC')
```diff
  0xfffffff0099b9028: ldr x8, [x19, #0xd8]
- 0xfffffff0099b902c: mov w9, #0xef0
+ 0xfffffff0099c10b8: mov w9, #0xef3
```
##### `0xfffffff0099b904c` → `0xfffffff0099c10d8` (140 → 140 instrs — refs: '_findVMSpaceReserved', 'IODARTMapper', '(%s) %s::%s: Allocated %d pages from page 0x%x in reserved D')
```diff
  0xfffffff0099b9258: ldr x8, [x21, #0xd8]
- 0xfffffff0099b925c: mov w9, #0xed1
+ 0xfffffff0099c12e8: mov w9, #0xed4
```
##### `0xfffffff0099b927c` → `0xfffffff0099c1308` (90 → 90 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: VERIFY failed')
```diff
  0xfffffff0099b93c0: ldr x8, [x19, #0xd8]
- 0xfffffff0099b93c4: mov w9, #0x1071
+ 0xfffffff0099c1450: mov w9, #0x1074
```
##### `0xfffffff0099b992c` → `0xfffffff0099c19b8` (13 → 13 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff0099b993c: ldr x8, [x8, #0xd8]
- 0xfffffff0099b9940: mov w9, #0x1182
+ 0xfffffff0099c19cc: mov w9, #0x1185
```
##### `0xfffffff0099b9960` → `0xfffffff0099c19ec` (152 → 152 instrs — refs: '_setParameter', 'IODARTMapper', '(%s) %s::%s: Logging options changed: 0x%08X\n')
```diff
  0xfffffff0099b9b9c: ldr x8, [x19, #0xd8]
- 0xfffffff0099b9ba0: mov w9, #0x11ed
+ 0xfffffff0099c1c2c: mov w9, #0x11f0
```
##### `0xfffffff0099b9d5c` → `0xfffffff0099c1de8` (13 → 13 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff0099b9d6c: ldr x8, [x0, #0xd8]
- 0xfffffff0099b9d70: mov w9, #0x12ee
+ 0xfffffff0099c1dfc: mov w9, #0x12f1
```
##### `0xfffffff0099bb2e8` → `0xfffffff0099c3374` (32 → 32 instrs — refs: 'IODARTMapper.cpp', '"%s: dynamic mapper dictionary contains reserved \'%s\' proper')
```diff
  0xfffffff0099bb344: retab
- 0xfffffff0099bb348: mov w8, #0x145f
+ 0xfffffff0099c33d4: mov w8, #0x1462
```
##### `0xfffffff0099c0738` → `0xfffffff0099c87c4` (26 → 26 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff0099c077c: ldr x8, [x19, #0xd8]
- 0xfffffff0099c0780: mov w9, #0x1009
+ 0xfffffff0099c880c: mov w9, #0x100c
```
##### `0xfffffff0099c07a0` → `0xfffffff0099c882c` (8 → 8 instrs)
```diff
  0xfffffff0099c07b4: ldr x8, [x0, #0xd8]
- 0xfffffff0099c07b8: mov w9, #0x987
+ 0xfffffff0099c8844: mov w9, #0x98a
```
##### `0xfffffff0099c07c0` → `0xfffffff0099c884c` (14 → 14 instrs — refs: 'IODARTMapper.cpp', '"%s: VM space declined translation" @%s:%d')
```diff
  0xfffffff0099c07d4: ldr x8, [x0, #0xd8]
- 0xfffffff0099c07d8: mov w9, #0xabf
+ 0xfffffff0099c8864: mov w9, #0xac2
```
##### `0xfffffff0099c07f8` → `0xfffffff0099c8884` (14 → 14 instrs — refs: 'IODARTMapper.cpp', '"%s: VM space declined remap translation" @%s:%d')
```diff
  0xfffffff0099c080c: ldr x8, [x0, #0xd8]
- 0xfffffff0099c0810: mov w9, #0xad9
+ 0xfffffff0099c889c: mov w9, #0xadc
```
##### `0xfffffff0099c0830` → `0xfffffff0099c88bc` (8 → 8 instrs)
```diff
  0xfffffff0099c0844: ldr x8, [x0, #0xd8]
- 0xfffffff0099c0848: mov w9, #0xb0b
+ 0xfffffff0099c88d4: mov w9, #0xb0e
```
##### `0xfffffff0099c0850` → `0xfffffff0099c88dc` (21 → 21 instrs — refs: '/IODARTMapper.cpp', '(%s) %s:%u: REQUIRE failed')
```diff
  0xfffffff0099c0880: blraa x8, x16
- 0xfffffff0099c0884: mov w8, #0x14e2
+ 0xfffffff0099c8910: mov w8, #0x14e5
```
##### `0xfffffff0099c08a4` → `0xfffffff0099c8930` (22 → 22 instrs — refs: 'IODARTMapper.cpp', '"%s: dynamic mapper dictionary contains reserved \'%s\' proper')
```diff
  0xfffffff0099c08d8: blraa x8, x16
- 0xfffffff0099c08dc: mov w8, #0x1458
+ 0xfffffff0099c8968: mov w8, #0x145b
```
</details>

#### Added Functions (1)

| New VA | Instrs | Referenced Strings |
| :--- | ---: | :--- |
| `0xfffffff0099bd7e8` | `50` | `_iomdCacheReclaimIsRunning`, `IODARTMapper`, `(%s) %s::%s: result=%d,_reclaimScheduled=%d\n` |

#### Removed Functions (1)

| Old VA | Instrs | Referenced Strings |
| :--- | ---: | :--- |
| `0xfffffff0099b5808` | `50` | `_iomdCacheReclaimIsRunning`, `IODARTMapper`, `(%s) %s::%s: result=%d,_reclaimScheduled=%d\n` |
