# LOGFS4-AUDIT — finalize TWRP logfs pull protocol (lane LOGFS4)

Spec only. NO device ops, NO flash, NO builds, NO QEMU/network this lane.
Host-side stdlib census only (`nice -n 10`, ≤45 s). Boot-log priority.
Scratch only `tmp/phase-logfs4/` (removed at end). Builds on
`LOGFS3-AUDIT.md` (`/dev/block/sdd16`, LUN3 idx16, 8 MiB, PIT #59 cnt 2048),
`LOGFS2-AUDIT.md` (`recovery(1).img` A71-evidenced, 82726912 B partition-size
proof), `LOGFS1-AUDIT.md` §3 protocol draft + M1–M6.

## Machine tokens (harness asserts these actuals)

- `VERDICT=LOGFS4-PROTOCOL-READY`
- `LOGFS_DEVICE=/dev/block/sdd16 LOGFS_LUN=3 LOGFS_INDEX=16 LOGFS_SIZE=8388608 LOGFS_PIT_ENTRY=59 LOGFS_PIT_CNTBLK=2048 LOGFS_BLOCK=4096 RECOVERY_PARTITION_SIZE=82726912`
- `LOGFS_FSTYPE=UNKNOWN-FSTYPE PROTOCOL_STEPS=9`
- `HAKIOS files=1816 scope=171 logfs_lines=8 sdd16_lines=0 logfs_fstype_lines=0 mkfs_lines=0`
- `UNIXNU files=14187 scope=1980 logfs_lines=98 sdd16_lines=0 logfs_fstype_lines=24 mkfs_lines=6 mkfs_logfs_lines=3 a71_fstype_lines=0`
- `A71SUB scope=54 logfs_lines=20 sdd16_lines=0 logfs_fstype_lines=0 mkfs_lines=0`
- `RECOVERY1_CPIO_FILES=650 RECOVERY1_FSTAB_LINES=38 RECOVERY1_FSTAB_LOGFS_LINES=0 RECOVERY1_FSTAB_SDD16_LINES=0`
- `PIT_LOGFS_LINES=2 PIT_FSTYPE_FIELD=ABSENT`
- `HOUJI_FAT12_LINES=9 HOUJI_FSTYPE_TRANSFERABLE=NO`
- `BIN48_SIZE=8388608 BIN48_SHA256=7c2e20aa4de588376570e7edcffa5412aedd707f2d0460b0919bbd216749477b BIN48_FAT_STRINGS=0 BIN48_EXT_MAGIC_COUNT=0 BIN48_SIG510=3136 BIN48_NONZERO4K=63 BIN48_STRINGS8=3878 BIN48_CLASS=RAW-LOG-TEXT-CURRENT-CONTENT`
- `DD_IF=/dev/block/sdd16 DD_OF=/sdcard/logfs-sdd16.bin DD_BS=4096 DD_COUNT=2048`
- `TWRP_INSTALLED=UNKNOWN RECOVERY_KEYS=UNKNOWN-KEYS FBE_EVIDENCE=ABSENT BYNAME_SDD_GPT=UNVERIFIED`

## 1. Filesystem-type evidence — `UNKNOWN-FSTYPE` (stock)

Method: scoped grep (Python stdlib, case-insens. line counts). fstype regex
`(vfat|fat12|fat16|fat32|ext4|ext2|f2fs|mkfs)` on the same line as `logfs`;
bare `fat` substring excluded (matches `FATAL`/`fatal`).
Scopes = LOGFS2/LOGFS3 scopes: ≤2 MiB files, exts
{.md,.txt,.conf,.cfg,.rc,.toml,.ini,.sh,.te,.fstab} or fstab-named (A71SUB:
{.md,.py,.c,.h,.toml,.cfg,.txt,.sh}). Logs: `logs/phase-logfs4-census.log`,
`logs/phase-logfs4-census3.log`.

| scope | files/scope | logfs lines | sdd16 lines | logfs+fstype lines | mkfs lines |
|---|---|---|---|---|---|
| hakios | 1816/171 | 8 | 0 | **0** | 0 |
| UniXNU | 14187/1980 | 98 | 0 | 24 (houji/odin only, below) | 6 (3 with logfs) |
| A71 subtree (`hakios/arch/arm64/boot/dts/a71`) | 215/54 | 20 | 0 | **0** | 0 |

- Tree/stock configs: fstab-named files = 0 in hakios + UniXNU (LOGFS3);
  no fstab token names logfs, sdd16, or any fstype for them. mkfs configs:
  `mkfs`+logfs same-line = 0 in hakios/A71SUB (UniXNU 3, all houji files).
- ABL/partition docs (LOGFS3-cited `hardware-baseline.md`): `:116`
  "`SpecialLogPartition = \"LOGFS:\"`"; `:122-125` `EnableLogFsSyncInRetail`
  stock `0` (port `1`) so bootloader log lands on logfs, destination
  "pending verification on another LUN"; `:302` abl on `/dev/block/sdd5`.
  vfat/ext4/mkfs/sdd16 lines there = 0/0/0/0 (the 5 bare-`fat` hits are
  `FATAL`/`fatal`, e.g. `:184`). No fstype attached to LOGFS:/ABL text.
- PIT (`tmp/phase-flash-pit.txt`, LOGFS3): exactly 2 logfs lines — `:925`
  `Partition Name: LOGFS`, `:926` `Flash Filename: logfs_ufs_8mb.bin`.
  PIT rows carry no fstype field (`PIT_FSTYPE_FIELD=ABSENT`); the file's
  only ext4-token line is the unrelated `dqmdbg.img.ext4` row (`:266`).
- Stock recovery ramdisk (`recovery(1).img`, LOGFS2/LOGFS3 provenance):
  650 cpio files; `system/etc/recovery.fstab` 38 lines, logfs=0, sdd16=0
  (its vfat/ext4/f2fs lines are apnhlos/modem/userdata/cache/etc., never
  logfs). So the A71 recovery fstab gives no fstype for logfs either.

UniXNU's 24 logfs+fstype lines live only in houji/odin files
(houji-hannana-26.md/.toml + zh mirror = 20, odin = 3, enuma.toml = 1;
census3 log); lines naming an A71 device with a fstype = **0**
(`a71_fstype_lines=0`).

**Houji FAT12 explicitly NOT transferable.** `houji-hannana-26.md:571`
"houji factory logfs = FAT12 … original sda13/8MiB vfat" (9 `fat12` lines
in that file; `:589` same), and odin `sda13` vfat (`odin-3364789753.md:211-212`).
Xiaomi houji/odin, sda13 — different device, LUN and partition from A71
sdd16; LOGFS1 `:46-53` and LOGFS2 §3 already barred the transfer. No A71
FAT12/vfat/ext4/f2fs/raw evidence exists in any scope above.

Corroboration, not stock proof — existing pulls `logfs48.bin`/`logfs50.bin`
(device-pull, 8388608 B, equal sha256 `7c2e20aa…477b`): first bytes are
ASCII text (`+---------------`, HakiOS banner, `platform a71`),
`FAT12/FAT16/FAT32` strings = 0, ext magic `\x53\xef` count = 0, boot-sector
sig510 = `3136` (not `55aa`), 63 nonzero 4 KiB blocks. That classifies
*those pulls' current content* as raw log text (§3 sniff), but the banner
shows a custom HakiOS loader wrote it — it does not prove the stock/factory
fstype. Stock verdict stays `LOGFS_FSTYPE=UNKNOWN-FSTYPE`; first pull (§2)
resolves it by sniff (§3), and the raw dd pull needs no fstype knowledge.

## 2. Pull protocol (ordered spec, 9 steps) — NOT executed

Assumptions flagged, carried from LOGFS1/LOGFS2 (do not paper over):
`TWRP_INSTALLED=UNKNOWN` (M2: A71-evidenced `recovery(1).img` is LineageOS,
`twrp=0` strings; no TWRP-on-phone evidence), `RECOVERY_KEYS=UNKNOWN-KEYS`
(M3: no SM-A715F recovery combo in project evidence — user supplies it
manually from device documentation; agent never guesses keys),
`FBE_EVIDENCE=ABSENT` (M5: /data//sdcard decrypt state unproven),
`BYNAME_SDD_GPT=UNVERIFIED` (LOGFS3: sdd GPT name case inferred, no sdd
GPT dump on disk). Preconditions: `adb --version` answers on host, battery
≥50% (`PHONE-READY.md:5`), USB **data** cable (`PHONE-READY.md:24-25`).
Never flash any recovery/TWRP image under this spec; never write the
partition. dd below is **READ-ONLY w.r.t. the partition**: `if=` =
partition, `of=` = regular file on /sdcard — reverse order is forbidden.

1. Power phone fully off (VolDn+Power, `PHONE-READY.md:17-19`).
   STOP if it will not power off / loops.
2. Enter recovery/TWRP manually with the user-supplied combo
   (`UNKNOWN-KEYS`, `TWRP_INSTALLED=UNKNOWN` assumptions above).
   STOP if blue Download-mode screen appears (wrong mode, no adb pull),
   if stock recovery without adb/root shell appears, or if asked to
   guess keys / flash anything.
3. USB connect → `adb devices`: expect exactly one device, state
   `recovery`. STOP on empty/`unauthorized`/`offline`/multiple.
   If a PIN prompt appears, user enters own PIN on phone only; agent
   never enters/bypasses it. STOP if /sdcard stays inaccessible after
   that (possible FBE, unproven) — report, no bypass instructions.
4. By-name symlink check (read-only census, boot-log priority):
   `adb shell ls -l /dev/block/by-name/logfs` and
   `adb shell readlink -f /dev/block/by-name/logfs` (expect
   `/dev/block/sdd16`); record `adb shell ls -l /dev/block/by-name/`
   `*log*` census verbatim. Also confirm `/dev/block/sdd16` exists
   (`ls -l`). STOP if symlink missing or resolves to anything other
   than `/dev/block/sdd16` — guess/pull no other partition.
5. Pull image to /sdcard (READ-ONLY dd):
   `adb shell dd if=/dev/block/sdd16 of=/sdcard/logfs-sdd16.bin bs=4096 count=2048`
   (2048×4096 = 8388608 = PIT cntblk, LOGFS3). STOP on any dd error or
   short count; do not retry with different bs/count or partition.
6. On-device verify: `adb shell sha256sum /sdcard/logfs-sdd16.bin`
   (record full hex verbatim) and `adb shell wc -c /sdcard/logfs-sdd16.bin`
   (expect `8388608`). STOP if size ≠ 8388608 or sha256sum unavailable/
   fails — report exact output, treat pull as failed.
7. `adb pull /sdcard/logfs-sdd16.bin <host-pull-dir>/logfs-sdd16.bin`.
   STOP on adb error / rc≠0.
8. Host verify: size == 8388608 **and** host sha256 == step-6 on-device
   sha256. STOP on mismatch (report both hashes; a mismatched file may
   be sniffed per §3 only labelled UNVERIFIED, never trusted as a pull).
9. Handoff to §3 host parse. Delete `/sdcard/logfs-sdd16.bin` on device
   (`adb shell rm`) and reboot only on explicit user instruction; the
   partition itself is never written/mounted rw at any step.

## 3. Host parse plan (first pull, stdlib only spec)

1. Record: file size (expect 8388608), full sha256 (hashlib, streamed),
   equality vs step-6/8 hashes.
2. Type sniff at stated offsets (require field agreement, never one
   string alone): FAT — jump opcode @0 (`EB xx 90`/`E9`), bytes/sector
   LE u16 @11 ∈ {512,1024,2048,4096}, sec/clus @13 power of two,
   reserved @14 ≥1, nfats @16 ∈ {1,2}, media @21 sane, sig `55aa`
   @510–511, type string @54 (FAT12/16) or @82 (FAT32) ∈ {FAT12,FAT16,
   FAT32}; ext2/3/4 — magic `53 ef` @1080 (superblock @1024 + 56);
   f2fs — magic LE `f2f52010` @1024; else RAW branch. Report each
   probed offset/value + branch taken (`FAT*`/`EXT*`/`F2FS`/`RAW-*`).
   Worked check on existing pulls: sig510=`3136`, FAT strings 0, ext
   magic count 0, first16 ASCII → RAW (see §1 caveat).
3. Strings census (ASCII `[\x20-\x7e]{6,}`, case-insens. substring
   counts, boot-log priority order): (a) boot/uefi/abl/xbl/logfs/ufs/
   panic/dmesg/kmsg/watchdog, (b) filenames UefiLog*/XNULOG/simpleinit/
   HJXNU, (c) fstype tokens vfat/fat12/ext4/f2fs/mkfs, (d) error/fatal/
   panic. Record count + ≤3 sample lines per group (240 ch/line).
4. Branch follow-up (names/counts only, no rw mount): FAT → stdlib
   struct-parse root-dir entries (name/size/first-cluster); ext → report
   superblock fields only; RAW → nonzero-4KiB-block map + first/last
   text lines of group-(a) strings. Miss ≠ fail for any filename token.

## Verdict

`LOGFS4-PROTOCOL-READY` — spec complete (§2, 9 steps, each with STOP +
read-only dd), fstype honestly `UNKNOWN-FSTYPE` (no A71 config/stack
evidence; houji FAT12 not transferable) and resolvable on first pull by
§3 sniff without blocking the raw pull. Unknowns carried, flagged not
assumed away: `TWRP_INSTALLED=UNKNOWN`, `RECOVERY_KEYS=UNKNOWN-KEYS`,
`FBE_EVIDENCE=ABSENT`, `BYNAME_SDD_GPT=UNVERIFIED`. M1 closed to
`/dev/block/sdd16` (LOGFS3); M6 narrowed to first-pull sniff.

## Harness / seed / cleanup

- `scripts/test-logfs4.py` (stdlib, `nice -n 10`, ≤30 s): audit-token
  asserts (LOGFS3 actuals: sdd16/LUN3/idx16/8388608/PIT59/cnt2048/
  recovery 82726912) + live recounts — hakios/UniXNU/A71SUB scope
  logfs/sdd16/logfs+fstype/mkfs counts, UniXNU houji/odin file
  attribution (a71 lines=0), houji `fat12` lines, PIT logfs lines,
  baseline quoted lines, `recovery(1).img` ramdisk+cpio+fstab recount,
  logfs48 sniff (size/sha/FAT/ext/sig510/nonzero4k/strings≥8).
- `--seed`: flips `LOGFS_DEVICE=/dev/block/sdd16`→`sdd17` in a
  `tmp/phase-logfs4/` copy → FAIL rc1, production audit untouched,
  seed copy self-removed.
- Logs: `logs/phase-logfs4-census.log`, `logs/phase-logfs4-census3.log`,
  `logs/phase-logfs4-harness.log`, `logs/phase-logfs4-seed.log`,
  `logs/phase-logfs4-postclean.log`, `logs/phase-logfs4-cleanup.log`.
- Scratch `tmp/phase-logfs4/` removed at lane end; post-cleanup harness
  re-run PASSes, scratch absent (verified in cleanup log).
