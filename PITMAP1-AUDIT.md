# PITMAP1-AUDIT — full 74-entry PIT partition map audit (lane PITMAP1)

Host-side census only. NO device ops, NO flash, NO builds, NO QEMU/network.
Python stdlib only (`nice -n 10`, ≤45 s/run). Scratch only
`tmp/phase-pitmap1/` (removed at end). Builds on `LOGFS3-AUDIT.md`
(PIT #59 LOGFS id52 off3817 cnt2048, 74 entries, group3 core ordinal16),
`SDDGPT1-AUDIT.md` (no sdd GPT blobs; 8 sda blobs; sda idx16=`dqmdbg`),
and `LOGFS4-AUDIT.md` (protocol size 8388608 B basis: 2048×4096).

## Machine tokens (harness asserts these actuals)

- `VERDICT=PITMAP-TABLE-NAMED`
- `PIT_SIZE=23324 PIT_SHA256=c6b94c4933ff8da78d04230f5f3bb0858aaf655eaac3c835d4d7ce770b1823c8 PIT_MATCH_LOGFS3=YES PIT_ENTRIES=74 PIT_DISTINCT_NAMES=72`
- `PIT_LOGFS_ENTRY=59 PIT_LOGFS_ID=52 PIT_LOGFS_OFFBLK=3817 PIT_LOGFS_CNTBLK=2048 PIT_LOGFS_BYTES=8388608 PIT_LOGFS_GRP=3 PIT_LOGFS_FLASH=logfs_ufs_8mb.bin PIT_LOGFS_CORE_ORDINAL=16`
- `PIT_BOOT_ENTRY=20 PIT_BOOT_ID=21 PIT_BOOT_OFFBLK=103435 PIT_BOOT_CNTBLK=16384 PIT_BOOT_BYTES=67108864 PIT_BOOT_GRP=0`
- `PIT_RECOVERY_ENTRY=21 PIT_RECOVERY_ID=22 PIT_RECOVERY_OFFBLK=119819 PIT_RECOVERY_CNTBLK=20197 PIT_RECOVERY_BYTES=82726912 PIT_RECOVERY_GRP=0 BOOT_RECOVERY_ROWS=2`
- `PIT_GROUPS=0:36,1:4,2:4,3:30 PIT_CORE_COUNTS=32,2,2,28`
- `PIT_SORTED_CORE=YES PIT_FILEORDER_DESCENTS=4 PIT_OVERLAPS_ALL=0 PIT_OVERLAPS_CORE=0 PIT_ZERO_CNT_ROWS=2`
- `GPT_SDA_BLOBS=8 GPT_PARSED_BLOBS=6 GPT_HEADERONLY_BLOBS=2 GPT_POP_EACH=32 GPT_IDX16_SDA=dqmdbg GPT_LOGFS_ROWS=0`
- `GPT_VS_PITG0_DISTINCT_MATCH=32 GPT_VS_PITG0_DISTINCT_MISMATCH=1 GPT_VS_PITG0_DISTINCT_MISMATCH_NAMES=DARWIN GPT_VS_PITG0_PERROW_MATCH=190 GPT_VS_PITG0_PERROW_MISMATCH=2 GPT_VS_PITG0_PERROW_TOTAL=192 GPT_CANONICAL_MATCH=32 GPT_CANONICAL_MISMATCH=0`
- `BOOTLOG_COUNTS=sda32,sdb2,sdc2,sdd28`

## 1. PIT dump verification + parse method (task 1)

Source (only PIT dump used by LOGFS3): 
`/home/signalss/galaxy-a71-win11arm/tmp/phase-flash-pit.txt`.
Live verify: size 23324 B, sha256
`c6b94c4933ff8da78d04230f5f3bb0858aaf655eaac3c835d4d7ce770b1823c8` —
both **MATCH** LOGFS3 tokens
(`PIT_SIZE=23324 PIT_SHA256=c6b94c…823c8`, `PIT_ENTRIES=74`); no mismatch
headline. Header lines live: `Entry Count: 74` (line 24),
`Logic unit count: 4` (line 27), `Protocol initialisation successful.`
(line 11), `PIT file download successful.` (line 21).

Parse method (stated): the on-disk dump is the Heimdall **text** dump,
not a binary PIT, so there is no binary PIT struct on disk to unpack.
Stdlib text parse: split on regex `--- Entry #(\d+) ---`, then fields
`Identifier:`, `File Offset (Obsolete):` (= group/LUN value),
`Partition Block Size/Offset:` (= offset blocks, despite field name),
`Partition Block Count:` (= length blocks), `Partition Name:`,
`Flash Filename:`. Bytes per entry = `cntblk × 4096`
(4096-B block basis per LOGFS4 `LOGFS_BLOCK=4096` and
8388608 = 2048×4096 protocol size). All 74 entries parsed; §4 is the
complete table. Distinct names = 72 (`XBL`, `XBL_CONFIG` appear once
each in LUN1 and LUN2).

GPT cross-check struct formats (quoted, §3; 4096-B sectors):
header `struct.unpack_from("<QQ", d, hdr+24)` (cur/bak LBA),
`struct.unpack_from("<QII", d, hdr+72)` (entry LBA/num/size);
entry `struct.unpack_from("<QQ", e, 32)` (first/last LBA),
name `e[56:128]` UTF-16LE.

## 2. Table audit (task 2)

### LOGFS row — re-verified exact

Entry #59 (lines 915–927): `Identifier: 52`,
`Partition Block Size/Offset: 3817`, `Partition Block Count: 2048`,
`File Offset (Obsolete): 3`, `Partition Name: LOGFS`,
`Flash Filename: logfs_ufs_8mb.bin` → bytes 2048×4096 = 8388608.
Matches LOGFS3 / LOGFS4 exactly. In LUN3 core order (see below) LOGFS
is core ordinal 16 → `/dev/block/sdd16` per LOGFS3 chain (unchanged).

### boot/recovery rows (name contains BOOT/RECOVERY, case-insens.)

Exactly 2 rows, both group 0:

| entry | id | name | grp | offblk | cntblk | bytes | flash |
|---|---|---|---|---|---|---|---|
| 20 | 21 | BOOT | 0 | 103435 | 16384 | 67108864 | boot.img (line 341) |
| 21 | 22 | RECOVERY | 0 | 119819 | 20197 | 82726912 | recovery.img (line 356) |

No other entry name contains `BOOT` or `RECOVERY` (e.g. no
`BOOTLOADER`/`RECOVERY_*` row exists in the 74).

### LUN/group distribution (`File Offset (Obsolete)` value)

| grp (=LUN) | total | core | meta rows (excluded from core) |
|---|---|---|---|
| 0 (sda) | 36 | 32 | PGPT0, PIT, MD5, SGPT0 (#32–35) |
| 1 (sdb) | 4 | 2 | PGPT1, SGPT1 (#38–39) |
| 2 (sdc) | 4 | 2 | PGPT2, SGPT2 (#42–43) |
| 3 (sdd) | 30 | 28 | PGPT3, SGPT3 (#72–73) |

Core = excl. `PGPT*`/`SGPT*`/`PIT`/`MD5` rows: counts `32,2,2,28`,
exactly the boot-log counts (`device-pull/last_kmsg.txt:7599` sda32,
`:7594` sdb2, `:7593` sdc2, `:7604` sdd28 — boot-log priority,
re-verified live). Group3 core ordinals: ABL #48 = ordinal 5,
LOGFS #59 = ordinal 16 (LOGFS3 claim re-verified).

### Sorted / overlap check (method stated)

Method: within each group, (a) file-order offset sequence checked for
descents; (b) overlaps = all unordered pairs in the group, half-open
intervals `[off, off+cnt)`, zero-count rows skipped
(`PIT_ZERO_CNT_ROWS=2`: USERDATA #31 grp0 off2475264 cnt0,
PAD #71 grp3 off8513 cnt0 — their table bytes are therefore 0).

- Core rows: offset **ascending in file order in every group** (`PIT_SORTED_CORE=YES`).
- All rows file order: **not** monotonic — exactly 1 descent per
  group, at the core→PGPT boundary where meta rows are appended:
  #31→32 (2475264→0), #37→38 (1030→0), #41→42 (1030→0),
  #71→72 (8513→0); `PIT_FILEORDER_DESCENTS=4`. Meta rows after the
  descent are themselves ascending (e.g. grp0 PGPT0 0, PIT 6, MD5 9,
  SGPT0 3838971).
- Overlaps: **0** pairs, all-rows and core-only, every group
  (`PIT_OVERLAPS_ALL=0 PIT_OVERLAPS_CORE=0`).

## 3. Cross-check vs sda GPT, 8 blobs (task 3, names only)

SDDGPT1's 8 sda blobs re-parsed live with the §1 struct formats
(4096-B sectors). 6 parse (36 entries, 32 populated each, idx16
=`dqmdbg`, no `logfs` row in any); 2 are 12288-B header-only slices
(entry array absent, 0 rows).

| blob | populated | names vs PIT grp0 (upper-folded) |
|---|---|---|
| `a71/artifacts/android/gpt-head.bin` (canonical) | 32 | match 32, mismatch 0 |
| `a71/tmp/work/device-pull/gpt-head.bin` | 32 | match 32, mismatch 0 |
| `a71/tmp/work/device-pull/gpt-sda-head-before-rename.bin` | 32 | match 32, mismatch 0 |
| `a71/tmp/work/device-pull/gpt-sda-tail-before-rename.bin` | 32 | match 32, mismatch 0 |
| `a71/tmp/work/device-pull/gpt-after-rename.bin` | 32 | match 31, mismatch 1 (`darwin` idx32) |
| `a71/tmp/harvest2/out/gpt-tail.bin` | 32 | match 31, mismatch 1 (`darwin` idx32) |
| `a71/artifacts/android/gpt-tail.bin` | 0 (header-only) | — |
| `a71/tmp/work/device-pull/gpt-tail.bin` | 0 (header-only) | — |

Counts (names only, upper-folded GPT vs upper PIT, grp0 = all-PIT
gives the same match set here):

- Canonical sda GPT (artifacts `gpt-head.bin`): **subset of PIT grp0
  names YES** — match 32, mismatch 0; PIT grp0 minus GPT =
  {PGPT0, PIT, MD5, SGPT0} (the 4 meta rows), i.e. GPT 32 = PIT grp0
  core 32 exactly.
- All 8 blobs, distinct GPT names: 33 distinct, match 32,
  mismatch 1 (`DARWIN`, the renamed idx32 in 2 copies).
- All 8 blobs, per-row over parsed rows: total 192 (6×32),
  match 190, mismatch 2 (both `darwin`).
- LOGFS in sda GPT: 0 rows (LOGFS is PIT grp3 only, as in SDDGPT1).

So sda names ⊆ PIT names for the canonical table; the only
exception anywhere is the post-rename `darwin` in 2 of 8 copies,
which is a GPT-side rename, not a PIT row.

## 4. Complete PIT table (74 entries, live parse)

Columns: entry idx | Identifier | grp (`File Offset (Obsolete)`) |
Partition Name | offset blocks (`Partition Block Size/Offset`) |
length blocks (`Partition Block Count`) | bytes (cnt×4096).

| idx | id | grp | name | offblk | cntblk | bytes |
|---|---|---|---|---|---|---|
| 0 | 1 | 0 | MODEMST1 | 264 | 512 | 2097152 |
| 1 | 2 | 0 | MODEMST2 | 776 | 512 | 2097152 |
| 2 | 3 | 0 | FSC | 1288 | 1 | 4096 |
| 3 | 4 | 0 | SSD | 1289 | 2 | 8192 |
| 4 | 5 | 0 | PERSIST | 1291 | 8192 | 33554432 |
| 5 | 6 | 0 | EFS | 9483 | 5120 | 20971520 |
| 6 | 7 | 0 | PARAM | 14603 | 3072 | 12582912 |
| 7 | 8 | 0 | DEBUG | 17675 | 2560 | 10485760 |
| 8 | 9 | 0 | SEC_EFS | 20235 | 5120 | 20971520 |
| 9 | 10 | 0 | MISC | 25355 | 256 | 1048576 |
| 10 | 11 | 0 | KEYSTORE | 25611 | 128 | 524288 |
| 11 | 12 | 0 | BOTA | 25739 | 10240 | 41943040 |
| 12 | 13 | 0 | FOTA | 35979 | 5376 | 22020096 |
| 13 | 14 | 0 | PERSISTENT | 41355 | 128 | 524288 |
| 14 | 15 | 0 | STEADY | 41483 | 1024 | 4194304 |
| 15 | 16 | 0 | DQMDBG | 42507 | 4096 | 16777216 |
| 16 | 17 | 0 | APNHLOS | 46603 | 24320 | 99614720 |
| 17 | 18 | 0 | MODEM | 70923 | 21760 | 89128960 |
| 18 | 19 | 0 | DSP | 92683 | 8192 | 33554432 |
| 19 | 20 | 0 | DTBO | 100875 | 2560 | 10485760 |
| 20 | 21 | 0 | BOOT | 103435 | 16384 | 67108864 |
| 21 | 22 | 0 | RECOVERY | 119819 | 20197 | 82726912 |
| 22 | 23 | 0 | VBMETA_SAMSUNG | 140016 | 16 | 65536 |
| 23 | 24 | 0 | METADATA | 140032 | 8192 | 33554432 |
| 24 | 25 | 0 | SUPER | 148224 | 1966080 | 8053063680 |
| 25 | 26 | 0 | PRISM | 2114304 | 179200 | 734003200 |
| 26 | 27 | 0 | OPTICS | 2293504 | 51200 | 209715200 |
| 27 | 28 | 0 | CACHE | 2344704 | 102400 | 419430400 |
| 28 | 29 | 0 | HIDDEN | 2447104 | 2560 | 10485760 |
| 29 | 30 | 0 | OMR | 2449664 | 12800 | 52428800 |
| 30 | 31 | 0 | SPU | 2462464 | 12800 | 52428800 |
| 31 | 32 | 0 | USERDATA | 2475264 | 0 | 0 |
| 32 | 70 | 0 | PGPT0 | 0 | 6 | 24576 |
| 33 | 71 | 0 | PIT | 6 | 3 | 12288 |
| 34 | 72 | 0 | MD5 | 9 | 255 | 1044480 |
| 35 | 73 | 0 | SGPT0 | 3838971 | 5 | 20480 |
| 36 | 33 | 1 | XBL | 6 | 1024 | 4194304 |
| 37 | 34 | 1 | XBL_CONFIG | 1030 | 64 | 262144 |
| 38 | 74 | 1 | PGPT1 | 0 | 6 | 24576 |
| 39 | 75 | 1 | SGPT1 | 2043 | 5 | 20480 |
| 40 | 35 | 2 | XBL | 6 | 1024 | 4194304 |
| 41 | 36 | 2 | XBL_CONFIG | 1030 | 64 | 262144 |
| 42 | 76 | 2 | PGPT2 | 0 | 6 | 24576 |
| 43 | 77 | 2 | SGPT2 | 2043 | 5 | 20480 |
| 44 | 37 | 3 | DDR | 6 | 256 | 1048576 |
| 45 | 38 | 3 | TZ | 262 | 1024 | 4194304 |
| 46 | 39 | 3 | FSG | 1286 | 512 | 2097152 |
| 47 | 40 | 3 | AOP | 1798 | 128 | 524288 |
| 48 | 41 | 3 | ABL | 1926 | 1024 | 4194304 |
| 49 | 42 | 3 | DEVINFO | 2950 | 1 | 4096 |
| 50 | 43 | 3 | BLUETOOTH | 2951 | 256 | 1048576 |
| 51 | 44 | 3 | BKSECAPP | 3207 | 96 | 393216 |
| 52 | 45 | 3 | KEYMASTER | 3303 | 128 | 524288 |
| 53 | 46 | 3 | CMNLIB | 3431 | 128 | 524288 |
| 54 | 47 | 3 | CMNLIB64 | 3559 | 128 | 524288 |
| 55 | 48 | 3 | APDP | 3687 | 64 | 262144 |
| 56 | 49 | 3 | MSADP | 3751 | 64 | 262144 |
| 57 | 50 | 3 | DPO | 3815 | 1 | 4096 |
| 58 | 51 | 3 | LIMITS | 3816 | 1 | 4096 |
| 59 | 52 | 3 | LOGFS | 3817 | 2048 | 8388608 |
| 60 | 53 | 3 | DEVCFG | 5865 | 32 | 131072 |
| 61 | 54 | 3 | STORSEC | 5897 | 128 | 524288 |
| 62 | 55 | 3 | VBMETA | 6025 | 16 | 65536 |
| 63 | 56 | 3 | QUPFW | 6041 | 32 | 131072 |
| 64 | 57 | 3 | SECDATA | 6073 | 8 | 32768 |
| 65 | 58 | 3 | VK | 6081 | 512 | 2097152 |
| 66 | 59 | 3 | BTD | 6593 | 512 | 2097152 |
| 67 | 60 | 3 | HYP | 7105 | 256 | 1048576 |
| 68 | 61 | 3 | PMIC | 7361 | 128 | 524288 |
| 69 | 62 | 3 | EM | 7489 | 512 | 2097152 |
| 70 | 63 | 3 | UEFISECAPP | 8001 | 512 | 2097152 |
| 71 | 64 | 3 | PAD | 8513 | 0 | 0 |
| 72 | 79 | 3 | PGPT3 | 0 | 6 | 24576 |
| 73 | 80 | 3 | SGPT3 | 14253 | 5 | 20480 |

## Verdict

`PITMAP-TABLE-NAMED` — PIT dump live-verified (size/sha MATCH
LOGFS3), all 74 entries parsed to the §4 table; LOGFS #59
(id52/off3817/cnt2048/8388608/grp3/core-ordinal16) re-verified
exact; BOOT #20 and RECOVERY #21 are the only boot/recovery-named
rows; groups 0:36,1:4,2:4,3:30 (core 32,2,2,28 = boot-log counts);
core offsets ascending per group, 0 overlaps (4 file-order descents,
one per group at the appended PGPT meta rows). Canonical sda GPT
names ⊆ PIT grp0 (32/32); across all 8 sda blobs the only
name mismatch is renamed idx32 `darwin` (distinct 32 match/1
mismatch; per-row 190/2). No parse gaps in the text dump; the only
limit is that no binary PIT struct exists on disk to cross-check
the text rendering against.

## Harness / seed / cleanup

- `scripts/test-pitmap1.py` (stdlib, `nice -n 10`, ≤45 s): audit-token
  asserts + live re-parse — PIT size/sha256, 74 entries, LOGFS row,
  BOOT/RECOVERY rows exact, groups/core/ordinals, sorted/descents/
  overlaps, zero-cnt rows, all 74 table lines present in audit,
  GPT parse of all 8 sda blobs (idx16 `dqmdbg`, per-blob and
  distinct/per-row name counts, canonical subset), boot-log
  sda32/sdb2/sdc2/sdd28 lines.
- `--seed`: flips `PIT_ENTRIES=74`→`PIT_ENTRIES=73` in a
  `tmp/phase-pitmap1/` copy → FAIL rc1, production audit untouched,
  seed copy self-removed.
- Logs: `logs/phase-pitmap1-census.log`,
  `logs/phase-pitmap1-harness.log`, `logs/phase-pitmap1-seed.log`,
  `logs/phase-pitmap1-postclean.log`, `logs/phase-pitmap1-cleanup.log`.
- Scratch `tmp/phase-pitmap1/` removed at lane end; post-cleanup
  harness re-run PASSes, scratch absent.
