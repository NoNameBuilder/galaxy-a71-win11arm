# WEBPIT3-AUDIT — 512B vs 4096B PIT factor applicability for SM-A715F (report only)

Lane WEBPIT3. Report only: no device ops, no heimdall execution, no
flash, no builds, no emulation/QEMU. Method: `websearch` plus direct
`webfetch` of upstream sources, local reads of `WEBPIT1-AUDIT.md`
(exact SM-A715F PIT source, BOOT `16384` blocks) and
`WEBPIT2-AUDIT.md` (`FACTOR-CONFLICT` record), plus one scratch
reparse (stdlib `urllib`+`zipfile`+`struct`, scratch only
`tmp/phase-webpit3/`, cleaned) of the WEBPIT1 S1 PIT zip.

## Verdict in one line

`APPLICABLE-4096`: the 4096B rule's stated condition (PIT
Device Type `8`) is met by this exact BOOT entry and by the
SM-A715F's sourced UFS storage, while the 512B Samsung header's
condition for SM7150 is nowhere established (Exynos-derived tree,
see §2). BOOT = `16384 * 4096` = `67108864` B. Thresholds are GO
under both candidates regardless (min candidate 8388608 >
1564672); the flash gate still stays STOP pending an on-device
dump (§5).

## Evidence table

| Question | Source (fetched this lane) | Finding |
|---|---|---|
| 1. samloader-rs type 8 | https://raw.githubusercontent.com/topjohnwu/samloader-rs/master/pit/src/lib.rs | `8 => Self::UFS`; "Universal Flash Storage (sector size of 4096 bytes)"; `DeviceType::UFS => 4096` in `partition_size()` |
| 1. SM-A715F storage | https://gsmarena.com/samsung_galaxy_a71-9995.php | Internal `128GB ... UFS 2.1`; Models include `SM-A715F` |
| 1. This BOOT entry | WEBPIT1 S1 reparse (§3) | fields `(0, 8, 21, 5, 1, 103435, 16384, 0, 0)` — Device Type `8` |
| 2. S-LK 512B header | https://raw.githubusercontent.com/halal-beef/lk3rd/master/lib/gpt/include/pit_format.h | "PIT assumes that a unit size of block is 512 bytes." in an Exynos-derived tree (§2) |
| 3. WEBPIT1 source page | https://androiddatahost.com/fdt43 | Publishes no per-entry fields at all — only zip file info (§3) |
| 4. Heimdall binary parse | https://raw.githubusercontent.com/Benjamin-Dobell/Heimdall/master/libpit/source/libpit.cpp | Header/entry offsets unpacked; no bytes-per-block field (§4) |

## 1. samloader-rs DeviceType 8 = UFS, and SM-A715F is UFS

samloader-rs `pit/src/lib.rs` (raw HEAD this lane):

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
    pub fn partition_size(&self) -> Option<u64> {
        let block_size = match self.device_type {
            DeviceType::MMC => 512,
            DeviceType::UFS => 4096,
```

The same file's `Display` prints that identical field as
`Partition Block Count: {}` from `entry.block_count`, so the
4096B factor is stated for the printed unit itself, conditioned
on Device Type `8`.

SM-A715F storage (GSMArena specs page fetched this lane):
`Internal` = `128GB 6GB RAM, 128GB 8GB RAM` / `UFS 2.1`, with
`Models` listing `SM-A715F, SM-A715F/DS, SM-A715F/DSN,
SM-A715F/DSM, SM-A715W, SM-A715X`. And the WEBPIT1 S1 BOOT entry
fields `(0, 8, 21, 5, 1, 103435, 16384, 0, 0)` carry Device Type
`8` directly (this lane's scratch reparse §3: every one of the 74
entries has device type `8`). Condition met twice over: entry
field and device storage agree.

Corroboration (same rule, empirically checked): postmarketOS MR
!5365 (https://gitlab.com/postmarketOS/pmaports/-/merge_requests/5365/diffs),
author Henrik Grimler checking boot partition vs boot.img sizes
across Samsung devices: "The partition size is then equal to
`Partition Block Count*512` if `Device Type` is `2 (MMC)`, and
`Partition Block Count*4096` if `Device Type` is `8 (UFS)`."

## 2. S-LK pit_format.h 512B: Exynos context, not established for SM7150

The 512B source (Samsung-copyright header in the lk3rd tree),
https://raw.githubusercontent.com/halal-beef/lk3rd/master/lib/gpt/include/pit_format.h:

```c
#define PIT_LBA_ALIGMENT		8		/* 4KB */
#define PIT_SECTOR_SIZE			512
/*
 * PIT assumes that a unit size of block is 512 bytes.
 * Therefore a sort of translation is necessary when passing it to
 * block device drivers.
 */
```

The companion Samsung-original GPT code in the same tree
(`lib/gpt/part_gpt.c`) is UFS-aware and still translates:
`printf("The default size is 512Byte\n");`,
`/* gpt unit is 4096 */` with `gpt_h->start_lba =
gpt_if->gpt_start_lba / num_blk_size;`, `offset = start +
(pit->pte[i].blknum / num_blk_size);`, and `num_blk_size = 8` on
`BOOT_UFS` (else `1` on MMC); `part_gpt.h` defines
`#define UFS_BSIZE                       4096` and
`#define MMC_BSIZE                       512`.

Scope of that tree (its README, fetched this lane):
"# lk3rd - A (3rd stage?!) bootloader for Exynos 990 devices."
"We based lk3rd off of Linaro's source code for their Exynos 850
board, which contained code for Exynos 990 as well." No fetched
source shows this Exynos 850/990 S-LK tree governing the
Qualcomm SM7150 download-mode PIT reader, and the S1 PIT itself
names project `SM7150`. The 512B statement is also contradicted
inside the same repository: lk3rd's rewritten UFS PIT library
(`lib/gpt/pit.c`, "Currently un-implemented are UFS LUNs" header;
pit_init: "Only tested on UFS devices") defines in `pit.h`
`#define PIT_UFS_BLK_SIZE		4096`, returns
`return (u64)((u64)ptn->blknum) * PIT_UFS_BLK_SIZE;` from
`pit_get_length`, and shifts geometry `start = ptn->blkstart << 3;`
/ `num = ptn->blknum << 3;` for its 512B bio layer — i.e. reads
on-disk PIT counts as 4096B units on UFS.

So: the 512B claim is real in its Exynos S-LK GPT-translation
context, but its applicability condition for SM7150 is not
established by any fetched source, while the §1 condition for
4096B is established twice. That — not a generic sector-size
assumption — is the basis for the verdict. Residual risk is
carried by the flash STOP in §5, not by withholding the factor.

## 3. WEBPIT1 PIT source page: no per-entry fields published

Page fetched this lane: https://androiddatahost.com/fdt43
(title `SM-A715F_PIT.zip`). Its only size text:
"the file size is approximately **2.26 KB** only" (zip size). Its
File Information table lists only: `File Name` =
`SM-A715F_PIT.zip`, `Alternative Name` = `SM-A715F PIT`,
`File Size` = `2.26 KB`, `File Type` =
`application/x-zip-compressed`, `File Extension` = `zip`. No
partition name, device type, block size, or block count appears
on the page.

The `16384` token and Device Type `8` therefore come solely from
parsing the downloaded member locally (WEBPIT1 S1; confirmed
this lane in scratch): `SM-A715F_PIT/A71_EUR_OPEN.pit` (10308 B),
magic `0x12349876`, entry count `74`, gang `COM_TAR2`, project
`SM7150`, BOOT idx 20 `(0, 8, 21, 5, 1, 103435, 16384, 0, 0)`,
SUPER idx 24 count `1966080`, USERDATA idx 31 start `2475264`
count `0`. Corroboration only (not the factor source): at
4096B, BOOT = 67108864 B (64 MiB) and SUPER = 8053063680 B fit
the stock images (WEBPIT2: stock `boot.img.lz4` member alone is
17972985 B > 8388608 B); at 512B both allocations are below the
images they must contain.

## 4. Heimdall raw .pit parsing: no block-size field to print

Upstream has no `PitFile.cpp`; `libpit/source/` contains only
`libpit.cpp`/`libpit.h` (GitHub contents listing fetched).
`PitData::Unpack` in libpit.cpp unpacks exactly: header
`UnpackInteger(data, 0)` magic, `(data, 4)` entryCount,
`(data, 8)`/`(12)` unknown1/2, `UnpackShort` at 16/18/20/22/
24/26 unknown3–8; then per entry at `kHeaderDataSize` (28) +
`i * kDataSize` (132): offsets `+0` binaryType, `+4` deviceType,
`+8` identifier, `+12` attributes, `+16` updateAttributes,
`+20` blockSizeOrOffset, `+24` blockCount, `+28` fileOffset,
`+32` fileSize (+36/+68/+100 the three 32B names). No other
header or entry field exists in the parse, and no field is
labelled bytes-per-block.

Offset `+20` cannot supply the factor on this device: libpit.h
says of `GetBlockSizeOrOffset` "Different versions of Loke
(secondary bootloaders) on different devices intepret this
differently.", and Samsung Docs
(https://samsung-loki.github.io/samsung-docs/docs/PIT/) state
"PIT is V1 if the block sizes are equal, otherwise it’s start
block for V2." with table rows `Block Size (v1) or Start Block
(v2)` / `Block Count (v1) or Block Number (v2)`. The S1 BOOT
entry's offset-20 value `103435` varies per entry (it is the
Start Block; BOOT start `103435` + count `16384` = RECOVERY
start `119819`), so it is not a 512/4096 constant.

`Interface::PrintPit` prints only raw fields
(`Interface::Print("Partition Block Count: %d\n",
entry->GetBlockCount());`) with no multiplication, and its
Device Type switch has no `8` case (`kDeviceTypeOneNand/File/
MMC/All` only), printing `8` entries as `Unknown`. A print-pit
capture can therefore reveal the condition (Device Type `8`)
but never the factor itself; the factor must come from §1's
stated rule. (Heimdall issue #494's early "block size in the
header" guess was withdrawn by its author in that thread:
"I confused the offsets, the first pitentry starts at the end
of row two".)

## 5. BOOT bytes, thresholds, flash gate

```text
16384 * 4096 = 67108864 B   (2^14 * 2^12 = 2^26, 64 MiB)   <- verdict factor
16384 * 512  = 8388608 B    (2^14 * 2^9  = 2^23, 8 MiB)    <- rejected candidate
```

Size-only compare (`BOOT_bytes >= threshold` = GO on size
only): every listed threshold clears under **both** candidates
— min candidate 8388608 > max threshold 1564672 (margins:
1488896 → GO/GO, 1517568 → GO/GO, 1533952 → GO/GO,
1542144 → GO/GO, 1564672 → GO margin 6823936 at 512B /
65544192 at 4096B). Thresholds GO under both regardless of
this verdict; size-GO is not flash-GO.

Flash gate: still STOP. Even a resolved factor applied to a
web PIT (trust class: firmware meta, no Samsung provenance
hash; exact model by filename/trailer
`SM-A715F_EUR_XX_QKEY0`) is not a device dump. Per
`PITGATE1-AUDIT.md` §1.2 steps 5–8, flash needs one fresh
same-session capture on the SM-A715F, with the raw BOOT entry
verbatim (`Device Type:`, `Partition Block Size/Offset:`,
`Partition Block Count:`, `Partition Name: BOOT`),
`parsed_int` from pit-parse (rc 0; `BOOT-SIZE-NOT-FOUND`
exit 2 = STOP), and F stated next to `parsed_int`:

```text
heimdall print-pit > tmp/phase-flash-pit.txt
python3 scripts/pit-parse.py tmp/phase-flash-pit.txt
```

If any raw field differs from the web S1 entry, the §5
arithmetic is void and flash remains STOP. No heimdall was
executed in this lane.

## 6. Queries, harness, cleanup

Websearch queries attempted: `samloader-rs DeviceType UFS 8
partition_size 4096`; `Samsung Galaxy A71 SM-A715F UFS 2.1
storage specs`; `lk3rd pit_format.h PIT_SECTOR_SIZE 512 Samsung
S-LK UFS`; `Heimdall PitFile.cpp libpit blockSizeOrOffset
blockCount parsing`; `"PIT_UFS_BLK_SIZE" 4096 blknum Samsung
PIT`; `Snapdragon Samsung PIT file UFS block count 4096
partition size`; `"BOOT_UFS" "num_blk_size" pit blknum 512
Samsung S-LK`; `halal-beef lk3rd supported devices Exynos 990
boards pit`; `"pit_get_length" Samsung UFS 4096 OR 512
bootloader`; `Samsung S-LK Snapdragon PIT partition UFS block
size Odin`; `"Partition Block Count*4096" Samsung UFS PIT`;
`"Device Type: 8" UFS PIT "Block Count" Samsung heimdall`;
`Samsung PIT V2 start block 4096 UFS sector`. Direct fetches
are listed inline in §1–§4. Full record:
`logs/phase-webpit3-sources.log`.

- Harness: `scripts/test-webpit3.py` (stdlib only) asserts
  audit tokens — `16384`, verdict token `APPLICABLE-4096`,
  BOOT bytes `67108864` (and rejected `8388608`), thresholds
  incl. `1564672`, `SM-A715F`, `Partition Block Count`,
  verbatim quotes (`8 => Self::UFS`,
  `DeviceType::UFS => 4096`,
  `PIT assumes that a unit size of block is 512 bytes`),
  `UFS 2.1`, `103435`, `A71_EUR_OPEN.pit`, `parsed_int`,
  `BOOT-SIZE-NOT-FOUND`, and both §5 command literals.
  Scratch only `tmp/phase-webpit3/`, self-cleaned every exit.
- Seed `--seed`: copies this audit into `tmp/phase-webpit3/`,
  flips verdict token `APPLICABLE-4096` → `APPLICABLE-512`
  in the copy, asserts FAIL rc1 expected; production audit
  untouched.
- Logs: `logs/phase-webpit3-harness.log` (PASS rc0),
  `logs/phase-webpit3-seed.log` (FAIL rc1 expected),
  post-cleanup reruns (`logs/phase-webpit3-harness-postclean.log`,
  `logs/phase-webpit3-seed-postclean.log`), and
  `logs/phase-webpit3-cleanup.log` (scratch absent).

Deliverables only: this audit (`WEBPIT3-AUDIT.md`),
`scripts/test-webpit3.py`, `logs/phase-webpit3-*.log`.
