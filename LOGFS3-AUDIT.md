# LOGFS3-AUDIT — resolve LOGFS2 UNKNOWN-OTHER-LUN (lane LOGFS3)

Host-side census only. NO device ops, NO flash, NO builds, NO QEMU/network.
Python stdlib only, `nice -n 10`, ≤45 s per run. Scratch only
`tmp/phase-logfs3/` (cleaned at end). Builds on `LOGFS2-AUDIT.md`
(`LOGFS_A71_LOCATION=UNKNOWN-OTHER-LUN`, lines 23/100-101) and
`LOGFS1-AUDIT.md` M1–M6.

## Machine tokens (harness asserts these actuals)

- `VERDICT=LOGFS3-LUN-NAMED`
- `LOGFS_DEVICE=/dev/block/sdd16 LOGFS_LUN=3 LOGFS_INDEX=16 LOGFS_SIZE=8388608`
- `LOGFS_PIT_ENTRY=59 LOGFS_PIT_ID=52 LOGFS_PIT_OFFBLK=3817 LOGFS_PIT_CNTBLK=2048 LOGFS_FLASH=logfs_ufs_8mb.bin`
- `PIT_FILE=/home/signalss/galaxy-a71-win11arm/tmp/phase-flash-pit.txt PIT_SIZE=23324 PIT_SHA256=c6b94c4933ff8da78d04230f5f3bb0858aaf655eaac3c835d4d7ce770b1823c8 PIT_ENTRIES=74 PIT_LUN_GROUPS=0:36,1:4,2:4,3:30 PIT_CORE_COUNTS=32,2,2,28`
- `GPT_SDA_ENTRIES=36 GPT_SDA_POPULATED=32 GPT_SDA_LOGFS=NOT-IN-TABLE`
- `TABLES_SEARCHED=9 GPT_BIN_FILES=8 PIT_FILES=1`
- `RECOVERY_PARTITION_SIZE=82726912 RECOVERY_GPT_IDX=22`
- `HAKIOS files=1816 fstab_named=0 ueventd_named=0 rc_named=0 scope=171 logfs_lines=8 byname_logfs_lines=0`
- `UNIXNU files=14187 fstab_named=0 ueventd_named=0 rc_named=0 scope=1980 logfs_lines=98 byname_logfs_lines=6`
- `A71SUBTREE scope_files=54 logfs_lines=20`
- `RECOVERY1_RAMDISK_DECOMPRESSED=35787264 RECOVERY1_CPIO_FILES=650 RECOVERY1_FSTAB=system/etc/recovery.fstab:3745 RECOVERY1_FSTAB_BYNAME_LINES=13 RECOVERY1_FSTAB_BOOTDEVICE_LINES=11 RECOVERY1_FSTAB_LOGFS_LINES=0 RECOVERY1_LOGFS_FILES=0`
- `BOOTLOG_COUNTS=sda32,sdb2,sdc2,sdd28`
- `LOGFS_PULL_BIN_SIZE=8388608 LOGFS_PULL_SHA256_16=7c2e20aa4de58837 LOGFS48_EQ_LOGFS50=YES`

## 1. GPT/PIT evidence sweep (task 1)

Searched, per file (LOGFS row exact or NOT-IN-TABLE):

| # | table file | entries parsed | LOGFS |
|---|---|---|---|
| 1 | `tmp/phase-flash-pit.txt` (project PIT dump, see provenance below) | 74 (`PIT_ENTRIES=74`, `Logic unit count: 4` line 27) | **Entry #59, lines 915-927: `Partition Name: LOGFS`, `Identifier: 52`, `Partition Block Size/Offset: 3817`, `Partition Block Count: 2048`, `Flash Filename: logfs_ufs_8mb.bin`, `File Offset (Obsolete): 3`** |
| 2 | `/home/signalss/a71/artifacts/android/gpt-head.bin` (163840 B) | GPT header num=36, 32 populated idx1–32, idx33–36 empty | NOT-IN-TABLE |
| 3 | `/home/signalss/a71/artifacts/android/gpt-tail.bin` (12288 B) | header-only slice: `EFI PART` at 8192, cur=31218687 backup=1 num=36; entry array ABSENT from slice (`modemst1` UTF-16 not found) | NOT-PARSED-HEADER-ONLY (no entries in slice) |
| 4 | `/home/signalss/a71/tmp/work/device-pull/gpt-head.bin` | byte-identical to #2 (same sha256 `5baa27ff…5571b`) | NOT-IN-TABLE |
| 5 | `/home/signalss/a71/tmp/work/device-pull/gpt-sda-head-before-rename.bin` (163922 B) | 36 entries, 32 populated (`userdata` idx32) | NOT-IN-TABLE |
| 6 | `/home/signalss/a71/tmp/work/device-pull/gpt-sda-tail-before-rename.bin` | backup entries at offset 28672, 32 populated idx1–32 | NOT-IN-TABLE |
| 7 | `/home/signalss/a71/tmp/work/device-pull/gpt-after-rename.bin` (41039 B, header at 0) | 36 entries, 32 populated, idx32=`darwin` | NOT-IN-TABLE |
| 8 | `/home/signalss/a71/tmp/work/device-pull/gpt-tail.bin` (12288 B) | byte-identical to #3 (sha256 `5d354c9d…fc0599`) | NOT-PARSED-HEADER-ONLY |
| 9 | `/home/signalss/a71/tmp/harvest2/out/gpt-tail.bin` (163840 B) | backup entries at offset 28672, 32 populated, idx32=`darwin` | NOT-IN-TABLE |

Excluded, not A71 device tables: project `tmp/phase-winpe-real1/disk.img.bak-gpt`
(host-built WinPE image, 512-B GPT `ESP`+`userdata` only) and the invented
fixture table in `PIT-AUDIT.md` lines 132-137. Filename sweep for
`sdd|lun|pgpt` over `/home/signalss/a71` + project (excl `.git`, `Build`) =
79 hits, all false positives (`UsbMsdDxe`/`SdDxe` sources); **no on-disk GPT
dump for any non-sda LUN exists in searched trees**. Tables beyond idx32 were
included: sda GPT header num=36 confirms idx33–36 empty in every sda copy.

PIT cross-checks (same file): group `fileoff=0` entries 0–31 ids 1–32 match
sda GPT idx1–32 names/sizes exactly (e.g. RECOVERY id22, 20197 blocks ×4096
= 82726912 B, lines 345-357); groups 1/2/3 carry `PGPT1`/`PGPT2`/`PGPT3` +
`SGPT1`/`SGPT2`/`SGPT3` rows marking LUN1/LUN2/LUN3 GPTs. LOGFS bytes =
2048 × 4096 = 8388608 B, matching `logfs_ufs_8mb.bin` and the pulled
partition images in `device-pull/` (`logfs48.bin`/`logfs50.bin`, both
8388608 B, identical sha256 prefix `7c2e20aa4de58837`).

Provenance note: `PIT-AUDIT.md` lines 5-9 describe an earlier 389 B failed
Heimdall log at this same path. The current file (23324 B) is a later
successful capture: `Protocol initialisation successful.` (line 11),
`PIT file download successful.` (line 21), `Entry Count: 74` (line 24).

### LUN/index inference chain (why sdd16, not just "other LUN")

1. PIT groups by `File Offset (Obsolete)` = 0/1/2/3 with PGPT0..3 present in
   groups 0..3 → LUN 0..3.
2. Core counts (excl. PGPT*/SGPT*/PIT/MD5 rows): `32,2,2,28` — exactly the
   kernel boot-log partition counts (`BOOTLOG_COUNTS`): device-pull
   `last_kmsg.txt:7593` "sdc: sdc1 sdc2", `:7594` "sdb: sdb1 sdb2",
   `:7599` "sda: sda1 … sda32", `:7604` "sdd: sdd1 … sdd28" (same lines in
   `last_kmsg-boot4.txt:10651-10653,10661`). Only LUN3 has 28 → group3 = sdd.
3. Ordinal spot-check: ABL is core ordinal 5 in group3 (PIT entry #48), and
   baseline `hardware-baseline.md:302` states "`abl` partition
   (`/dev/block/sdd5`…)" — matches. PIT order = GPT order per LUN (proven
   on LUN0/sda vs GPT dumps above).
4. LOGFS is core ordinal 16 in group3 → `/dev/block/sdd16`, LUN3, 8 MiB.

Limit: no direct sdd GPT binary on disk (sweep above), so GPT name case for
sdd16 is inferred from LUN0 convention (PIT `MODEMST1` vs GPT `modemst1`):
by-name path expected `/dev/block/by-name/logfs`. Boot-log priority node
also observed: `device-pull/slack51.txt:305` "`brw-r----- 1 0 /dev/ufs_logfs`",
`:306` "`crw-r----- 1 0 /dev/rufs_logfs`".

## 2. by-name/fstab census (task 2)

Tree configs (LOGFS2 ext scope ≤2 MiB): hakios + UniXNU have **zero**
fstab-named, ueventd-named, and `.rc` files (tokens `HAKIOS`/`UNIXNU`
above); hakios scope `logfs` lines=8, by-name+logfs=0; UniXNU by-name+logfs
lines=6 all odin (Xiaomi, not A71; e.g. `odin-3364789753.md:270`
"/dev/block/by-name/logfs"), not transferable. A71 subtree
(`hakios/arch/arm64/boot/dts/a71`, LOGFS2 exts): 54 scope files, 20 logfs
lines; key quotes unchanged from LOGFS2 — `hardware-baseline.md:116`
"`SpecialLogPartition = \"LOGFS:\"`", `:280` "Partition 32
(`/dev/block/sda32`)", `:302` abl on `/dev/block/sdd5`; `verify.py:1196`
"(the A71 rule is logfs read-only, pulls via dd)". No fstab/by-name logfs
mount line exists in hakios A71 configs; no LUN prefix token
(`bootdevice`/`blockdevice`) accompanies any A71 logfs mention there.

## 3. recovery(1).img ramdisk cross-check (task 3)

Method: raw strings ≥6 on the 67108864 B image give `logfs=0 by-name=0
fstab=0 /dev/block=0` (all tokens inside compressed payloads — method limit
of raw strings alone). Stdlib escalation used: boot-image header
(kernel_size=15187860, ramdisk_size=15535626, page=4096) → ramdisk gzip at
offset 15192064 (page-aligned after kernel) → `zlib` (wbits=31) full
decompress: 35787264 B, eof=True, unused=4096 (page padding) → newc cpio
(`070701`) parse: 650 files. Findings:

- `system/etc/recovery.fstab` (3745 B) present; 13 by-name lines, 11 with
  `/dev/block/bootdevice/by-name/` prefix, 2 with
  `/dev/block/platform/soc/1d84000.ufshc/by-name/` (`vbmeta`, `metadata`):
  boot, recovery, vbmeta, metadata, userdata, persist, misc, cache,
  apnhlos, modem, efs, sec_efs, dsp. **No logfs line** (`RECOVERY1_FSTAB_LOGFS_LINES=0`).
- `system/etc/ueventd.rc` (3557 B) present, no logfs token.
- Token `logfs` across **all** 650 cpio file contents: 0 files
  (`RECOVERY1_LOGFS_FILES=0`). Kernel gzip stream at 4096 was not parsed
  for tokens (ramdisk-only scope, stated limit).

So the A71 LineageOS recovery fstab does not mount logfs (UEFI-only log
partition, consistent with §1–2); it neither confirms nor contradicts
sdd16. PIT + boot log + ABL/sdd5 chain is the naming evidence.

## Verdict

`LOGFS3-LUN-NAMED` — LOGFS = PIT entry #59, LUN3 core ordinal 16 =
`/dev/block/sdd16`, 8388608 B at block offset 3817; expected by-name
`/dev/block/by-name/logfs` (sdd GPT name case unverified, no sdd GPT dump
on disk). M1 (LOGFS2) closed to device node; M6 narrowed (pulled 8 MiB
images exist in device-pull, identical hashes; format unparsed this lane).

## Harness / seed / cleanup

- `scripts/test-logfs3.py` (stdlib, `nice -n 10`, ≤45 s): live PIT parse
  (74 entries, groups, LOGFS row, ABL ordinal5/LOGFS ordinal16), sda GPT
  head + after-rename + backup-tail parses (36/32, no logfs, idx22
  recovery size), boot-log sda/sdb/sdc/sdd count lines, hakios/UniXNU
  scope recounts, recovery(1).img ramdisk gzip+cpio recount (fstab lines,
  logfs=0), logfs48/50 bin size+hash equality, baseline quoted-line asserts.
- `--seed`: flips `LOGFS_DEVICE=/dev/block/sdd16`→`sdd17` in a
  `tmp/phase-logfs3/` copy → FAIL rc1, production audit untouched, seed
  copy self-removed.
- Logs: `logs/phase-logfs3-census.log`, `logs/phase-logfs3-census2.log`,
  `logs/phase-logfs3-census3.log`, `logs/phase-logfs3-harness.log`,
  `logs/phase-logfs3-seed.log`, `logs/phase-logfs3-postclean.log`,
  `logs/phase-logfs3-cleanup.log`.
- Scratch `tmp/phase-logfs3/` removed at lane end; post-cleanup harness
  re-run PASSes, scratch absent.
