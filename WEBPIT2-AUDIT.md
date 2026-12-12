# WEBPIT2-AUDIT — PIT blocks→bytes factor for SM-A715F BOOT 16384 blocks (report only)

Lane WEBPIT2. Report only: no device ops, no heimdall execution, no
flash, no builds, no emulation/QEMU. Method: `websearch` plus direct
`webfetch` of upstream source files, plus local reads, plus one
scratch reparse (stdlib `zipfile`+`struct`, scratch only
`tmp/phase-webpit2/`) of the WEBPIT1 S1 PIT zip; scratch cleaned.

Local context read: `WEBPIT1-AUDIT.md` (exact SM-A715F PIT file,
BOOT Block Count `16384`, verdict `NO-EVIDENCE` vs `1564672`, wrong-
device SM-A716 excluded), `scripts/pit-parse.py` (`parsed_int`
semantics, F/unit token contract), `PITGATE1-AUDIT.md`
(`BOOT_bytes = parsed_int × F`, F from raw unit only),
`PITPARSE5-AUDIT.md` (exit-2 `BOOT-SIZE-NOT-FOUND`, no invented
`parsed_int`), `STOCK-READY.md` (`boot.img.lz4` 17972985 bytes).

## Verdict in one line

`FACTOR-CONFLICT`: primary sources disagree on the bytes-per-block
unit of the printed `Partition Block Count` field (512 B vs 4096 B);
both candidates are presented below with no pick, and — size only —
both clear every listed threshold; the flash gate itself stays STOP
until a same-session on-device print-pit (§3).

## 1. Factor evidence — for the printed "Partition Block Count" unit

Heimdall's printed unit is the raw PIT field: `Interface::PrintPit`
prints `entry->GetBlockCount()`. A factor source counts here only if
it states bytes-per-block for that same field (offset 24 in the
132 B entry), not a generic flash/sector size.

### 1.1 Heimdall upstream: prints raw count, states no factor (negative)

Source: https://raw.githubusercontent.com/Benjamin-Dobell/Heimdall/master/heimdall/source/Interface.cpp
(`void Interface::PrintPit(const PitData *pitData)`):

```cpp
Interface::Print("Partition Block Size/Offset: %d\n", entry->GetBlockSizeOrOffset());
Interface::Print("Partition Block Count: %d\n", entry->GetBlockCount());
```

No multiplication anywhere in `PrintPit`. Source:
https://raw.githubusercontent.com/Benjamin-Dobell/Heimdall/master/libpit/source/libpit.h:

```cpp
// Different versions of Loke (secondary bootloaders) on different devices intepret this differently.
unsigned int GetBlockSizeOrOffset(void) const
```

```cpp
kPaddedSizeMultiplicand = 4096
```

with `GetPaddedSize()` rounding the PIT *file* size up to a multiple
of 4096 — file padding, not a partition conversion (same finding as
WEBPIT1 §Factor check). Heimdall's `kDeviceType` enum lists only
OneNand/File/MMC/All — no UFS value; a Device Type `8` entry prints
as Unknown there.

### 1.2 Samsung Docs (Thor authors): V1 block size / V2 start block, no bytes-per-block

Source: https://samsung-loki.github.io/samsung-docs/docs/PIT/

```text
PIT is V1 if the block sizes are equal, otherwise it’s start block for V2.
| 32-bit integer | Block Size (v1) or Start Block (v2) |
| 32-bit integer | Block Count (v1) or Block Number (v2) |
```

V2 Device Types listed go only to `NAND_X16 = 5` (no UFS `8`), and
no page text states a bytes-per-block value for either version. The
SM-A715F BOOT entry (field 6 = `103435`, varying per entry) is the
V2/start-block form, so the entry itself states no block size; per
`PITGATE1-AUDIT.md` §1.1, F therefore cannot come from the raw entry.

### 1.3 4096 B source — samloader-rs `partition_size()` (by DeviceType)

Source: https://raw.githubusercontent.com/topjohnwu/samloader-rs/master/pit/src/lib.rs

```rust
    /// MultiMediaCard / eMMC flash storage (sector size of 512 bytes).
    MMC,
    /// Universal Flash Storage (sector size of 4096 bytes).
    UFS,
```

```rust
            8 => Self::UFS,
```

```rust
    /// Calculates the size of the partition in bytes based on sector counts of MMC (512B) or UFS (4096B),
    /// or `None` for storage types without a fixed sector size.
    pub fn partition_size(&self) -> Option<u64> {
        let block_size = match self.device_type {
            DeviceType::MMC => 512,
            DeviceType::UFS => 4096,
            _ => return None,
        };
        Some(u64::from(self.block_count) * block_size)
    }
```

The same file's `Display` prints the printed unit from the identical
field: `writeln!(f, "Partition Block Count: {}", entry.block_count)?;`
So this source states: printed Block Count × 4096 B when
Device Type is `8` (UFS), × 512 B when Device Type is MMC (`2`).

### 1.4 512 B source — Samsung S-LK PIT header via lk3rd (PIT unit is 512 B)

Sources (Samsung-copyright headers in the lk3rd tree):
https://raw.githubusercontent.com/halal-beef/lk3rd/master/lib/gpt/include/pit_format.h

```c
#define PIT_SECTOR_SIZE			512
/*
 * PIT assumes that a unit size of block is 512 bytes.
 * Therefore a sort of translation is necessary when passing it to
 * block device drivers.
 */
	struct pit_entry {
		...
		u32 blkstart;	/* overrided, start lba */
		u32 blknum;	/* size as block */
```

(`blknum` sits at entry offset 24 — the Heimdall `blockCount` field.)
https://raw.githubusercontent.com/halal-beef/lk3rd/master/lib/gpt/part_gpt.c

```c
		printf("The default size is 512Byte\n");
		...
		offset = start + (pit->pte[i].blknum / num_blk_size);
```

with `num_blk_size = 8` on `BOOT_UFS` (else `1`) and GPT LBA unit
4096 (`/* gpt unit is 4096 */`); translation header:
https://raw.githubusercontent.com/halal-beef/lk3rd/master/lib/gpt/include/part_gpt.h
(`#define UFS_BSIZE 4096`, `#define MMC_BSIZE 512`). This source
states the PIT block unit is 512 B and UFS/GPT translation divides
PIT counts by 8 — i.e. printed Block Count × 512 B, device type
notwithstanding.

### 1.5 Split inside / around the sources (why no pick is made)

- lk3rd's rewritten `lib/gpt/pit.c` says the opposite of its own
  `part_gpt.c`: `pit_get_length` returns
  `(u64)((u64)ptn->blknum) * PIT_UFS_BLK_SIZE` with
  `#define PIT_UFS_BLK_SIZE 4096` (pit.h), and geometry shifts
  `ptn->blkstart << 3` / `ptn->blknum << 3` for the 512 B bio layer.
  Same repository, both readings present.
- Heimdall issue #494 (https://github.com/Benjamin-Dobell/Heimdall/issues/494),
  maintainer discussion: "The size of a block differs between
  devices, older have 512 and newer 4096. I hardcoded 512 for now,
  but we need to get this from the pit, or device, somehow instead."
  — community uncertainty, not a resolution.
- Thor `PitData.cs` (https://raw.githubusercontent.com/Samsung-Loki/Thor/main/TheAirBlow.Thor.Library/PIT/PitData.cs)
  reads `BlockSize`/`BlockCount` raw and sets `IsNewVersion` when
  BlockSize varies; like Heimdall it never multiplies.

Consistency note (not a factor source, not used to pick): this
lane's scratch reparse of the WEBPIT1 S1 file confirms BOOT entry
idx 20 `(0, 8, 21, 5, 1, 103435, 16384, 0, 0)` and SUPER idx 24
count `1966080`, USERDATA count `0` (remainder form, so whole-disk
sum discriminates nothing). At F=512, BOOT would be 8388608 B —
below the local stock `boot.img.lz4` member alone (17972985 B,
`STOCK-READY.md`) and SUPER would be 1006632960 B. That tension is
recorded for the device session; per the lane classes and
`PITGATE1-AUDIT.md` §1.1 it does not by itself state F for the
printed unit, so no factor is picked here.

## 2. Arithmetic — both candidate factors, threshold comparison

BOOT `parsed_int` (WEBPIT1 S1) = `16384` blocks. Stepwise:

```text
16384 * 512  = 16384 * (500 + 12)   = 8192000 + 196608    = 8388608 B   (2^14 * 2^9  = 2^23, 8 MiB)
16384 * 4096 = 16384 * (4000 + 96)  = 65536000 + 1572864  = 67108864 B  (2^14 * 2^12 = 2^26, 64 MiB)
```

Size-only compare (`BOOT_bytes >= threshold` = GO on size only;
verified in `logs/phase-webpit2-sources.log`):

| Threshold (img size) | F=512: 8388608 B | F=4096: 67108864 B |
|---:|---|---|
| 1488896 | GO (margin 6899712) | GO (margin 65619968) |
| 1517568 | GO (margin 6871040) | GO (margin 65591296) |
| 1533952 | GO (margin 6854656) | GO (margin 65574912) |
| 1542144 | GO (margin 6846464) | GO (margin 65566720) |
| 1564672 | GO (margin 6823936) | GO (margin 65544192) |

Every listed threshold clears under **both** candidate factors on
size alone — including the 1564672 B class that WEBPIT1 left
UNKNOWN. Size-GO here is not flash-GO (§3).

## 3. Verdict class + exact-device caveat

Classes: `FACTOR-PROVEN` (≥1 primary source quote stating the
factor for the printed unit) / `FACTOR-CONFLICT` (sources disagree
512 vs 4096 — present both, no pick) / `NO-EVIDENCE`.
Verdict: **`FACTOR-CONFLICT`** — §1.3 states 4096 B for Device
Type `8`, §1.4 states 512 B for the PIT unit (÷8 translation on
UFS), §1.1–1.2 state no factor at all, and no fetched Samsung/
Heimdall spec resolves which reading governs this V2 UFS printed
unit. No pick is made.

Exact-device caveat (WEBPIT1 trust class restated): the `16384`
token comes from S1 only — `SM-A715F_PIT.zip` /
`A71_EUR_OPEN.pit` (10308 B) via third-party host androiddatahost,
trust class *firmware meta (no Samsung provenance hash on page)*;
exact model by filename/trailer (`SM-A715F_EUR_XX_QKEY0`), BOOT idx
20 fields `(0, 8, 21, 5, 1, 103435, 16384, 0, 0)`. Wrong-device
sources (SM-A716S/SM-A716B print-pit pastes giving
`Partition Block Count: 10240`) stay excluded. Even a resolved
factor applied to this web PIT is not a device dump: per
`PITGATE1-AUDIT.md` §1.2 steps 5–8 the flash gate needs one fresh
same-session capture on the SM-A715F, because only the device's own
raw BOOT entry (with Device Type and Block Size/Offset verbatim)
can confirm the web PIT matches the unit in hand:

```text
heimdall print-pit > tmp/phase-flash-pit.txt
python3 scripts/pit-parse.py tmp/phase-flash-pit.txt
```

Still needed from that capture: the raw BOOT entry lines verbatim
(`Device Type:`, `Partition Block Size/Offset:`,
`Partition Block Count:`, `Partition Name: BOOT`), `parsed_int`
from pit-parse (rc 0; `BOOT-SIZE-NOT-FOUND` exit 2 = STOP), and the
chosen F stated next to `parsed_int` before any ≤ compare. If any
raw field differs from the web S1 entry, the §2 arithmetic is void
and the flash remains STOP. No heimdall was executed in this lane.

## 4. Queries, harness, cleanup

Websearch queries attempted: `heimdall source PitFile.cpp
BenjaminDobell block count 512`; `github Benjamin-Dobell Heimdall
PitFile.cpp Partition Block Count`; `Samsung PIT format block size
512 partition block count bytes`; `"num_blk_size" PIT 512 4096
lk3rd part_gpt.c`; `"partition_size" PIT UFS 4096 block_count
Samsung`; `"PIT assumes that a unit size of block is 512 bytes"
Samsung PIT`; `"sector size of 4096 bytes" UFS PIT DeviceType 8
"Block Count"`; `SM-A715F storage 128GB Galaxy A71 UFS`. Direct
raw fetches are listed inline in §1. Full record:
`logs/phase-webpit2-sources.log` (also carries the §2 arithmetic
verification and the scratch S1 reparse tokens).

- Harness: `scripts/test-webpit2.py` (stdlib only) asserts audit
  tokens — `16384`, verdict token `FACTOR-CONFLICT`, both products
  `8388608` / `67108864`, all five thresholds, `SM-A715F`,
  `Partition Block Count`, verbatim factor quotes
  (`DeviceType::UFS => 4096`,
  `PIT assumes that a unit size of block is 512 bytes`),
  `parsed_int`, `BOOT-SIZE-NOT-FOUND`, and both §3 command
  literals. Scratch only `tmp/phase-webpit2/`, self-cleaned every
  exit.
- Seed `--seed`: copies this audit into `tmp/phase-webpit2/`,
  flips verdict token `FACTOR-CONFLICT` → `FACTOR-PROVEN` in the
  copy, asserts FAIL rc1 expected; production audit untouched.
- Logs: `logs/phase-webpit2-harness.log` (PASS rc0),
  `logs/phase-webpit2-seed.log` (FAIL rc1 expected), post-cleanup
  reruns (`logs/phase-webpit2-harness-postclean.log`,
  `logs/phase-webpit2-seed-postclean.log`), and
  `logs/phase-webpit2-cleanup.log` (scratch absent).

Deliverables only: this audit (`WEBPIT2-AUDIT.md`),
`scripts/test-webpit2.py`, `logs/phase-webpit2-*.log`.
