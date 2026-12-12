# RECFS1-AUDIT — recovery(1).img ramdisk census (lane RECFS1)

Host-side census only. NO builds, NO device/flash, NO network, NO QEMU.
Python stdlib only: `struct` Android boot header parse, `zlib` (gzip,
wbits=31) on the ramdisk segment only, manual newc=`070701` cpio parse.
`nice -n 10`, ≤45 s. Scratch only `tmp/phase-recfs1/` (removed at end).
Boot-log priority carried, unchanged. Builds on `LOGFS2-AUDIT.md`
(recovery(1).img A71-evidenced), `LOGFS3-AUDIT.md` (recovery.fstab
no-logfs claim, its source `system/etc/recovery.fstab` in this ramdisk),
`LOGFS4-AUDIT.md` unknowns (below).

## Machine tokens (harness asserts these actuals)

- `VERDICT=RECFS-RAMDISK-NAMED`
- `RECFS_IMG=/home/signalss/Downloads/recovery(1).img RECFS_IMG_SIZE=67108864 RECFS_IMG_SHA256_FULL=7aa499d0e54c297f4c1ac1db91a0c86cadc428f2b6c8722ed55d15cb01c468a9 RECFS_IMG_SHA256_1MIB=4f4927d12d04c32aeedd571beaf939faa147df08cfe812accb5e3e4a146c7bac RECFS_SHA_VS_LOGFS2=MATCH`
- `RECFS_HDR_MAGIC=ANDROID! RECFS_HDR_VERSION=2 RECFS_HDR_SIZE=1660 RECFS_PAGE_SIZE=4096`
- `RECFS_KERNEL_SIZE=15187860 RECFS_RAMDISK_SIZE=15535626 RECFS_SECOND_SIZE=0`
- `RECFS_KERNEL_OFF=4096 RECFS_RAMDISK_OFF=15192064 RECFS_RAMDISK_END_EXCL=30727690 RECFS_RAMDISK_MAGIC_HEX16=1f8b0800000000000003c4bd7b97ddb6 RECFS_RAMDISK_FORMAT=GZIP`
- `RECFS_DTBO_SIZE=2347008 RECFS_DTBO_OFF=30728192 RECFS_DTB_SIZE=336278 RECFS_AP_RECOVERY_IMG_LZ4_COMPRESSED=31707720 RECFS_AP_DECOMPRESSED_AND_PARTITION=82726912`
- `RECFS_RAMDISK_DECOMPRESSED=35787264 RECFS_CPIO_ENTRIES_INCL_TRAILER=650 RECFS_CPIO_FILES=649 RECFS_CPIO_MAGIC=070701`
- `RECFS_TOP_COUNTS=(root)=53,linkerconfig=1,odm=10,odm_dlkm=1,res=109,system=474,vendor_dlkm=1`
- `RECFS_FIRST300_LISTED=300 RECFS_FIRST300_TOP=(root)=42,linkerconfig=1,odm=10,odm_dlkm=1,res=109,system=137`
- `RECFS_MARK_TWRP=N RECFS_MARK_FSTAB_STAR=N RECFS_MARK_FSTAB_ANY=Y RECFS_MARK_INIT_RC=Y RECFS_MARK_UEVENTD=Y RECFS_MARK_SBIN_ADBD=N RECFS_ADBD_ANY=Y`
- `RECFS_FSTAB=system/etc/recovery.fstab RECFS_FSTAB_LINES=38 RECFS_FSTAB_LOGFS=NO-LOGFS-LINE`
- `RECFS_STRINGS8_WHOLEIMG_TOTAL=48941 RECFS_STRINGS8_TWRP=0 RECFS_STRINGS8_A71=41`
- `RECFS_TWRP_NAMES=0 RECFS_TWRP_LITERAL4_RAMDISK=2 RECFS_TWRP_STRINGS8_RAMDISK=0`
- `TWRP_INSTALLED=UNKNOWN RECOVERY_KEYS=UNKNOWN-KEYS FBE_EVIDENCE=ABSENT`

## 1. Identity + boot header + ramdisk segment

Live size/sha256 (full + first-1MiB, streamed hashlib) **MATCH** LOGFS2
tokens exactly (above; mismatch would headline — none). Clarification of
the brief's `82726912B`: that is the AP `recovery.img.lz4` decompressed
size == measured recovery partition size (LOGFS2), **not** this img.
Relations, all sourced: AP tar member `recovery.img.lz4` = 31707720 B
compressed (LOGFS2 `AP_TAR_RECOVERY_ENTRY`) → `lz4 -t` decompressed =
82726912 B = partition. This img is 67108864 B, fits that partition with
15618048 B spare (LOGFS2). Path: `RECFS_IMG` above.

Boot header (`struct <IIIIIIIIII` @8 + v1/v2 tail @1632/@1648):
magic `ANDROID!`, version **2**, header_size=1660 (padded 4096),
page=4096, kernel_size=15187860 @4096, ramdisk_size=15535626,
second_size=0 (no second segment), kernel_addr=0x8000,
ramdisk_addr=0x1000000, tags=0x100. Ramdisk offset = 4096 +
page-align(kernel) = **15192064**, end-exclusive 30727690; then
recovery_dtbo 2347008 B @30728192, dtb 336278 B (v2 fields @1644+).
Ramdisk first bytes hex16 = token above: `1f 8b 08` = gzip/DEFLATE.
Kernel also starts `1f8b0800…` (kernel gzip, not parsed — ramdisk scope).

## 2. Ramdisk file list + markers

Method: `zlib.decompressobj(31)` on the ramdisk segment only →
35787264 B, `eof=True`, unused=0 → newc cpio (`070701`) walk (110 B
header, namesize@94, filesize@54, 4-byte alignment), TRAILER!!! excluded
from file count. Listing cap honored: first 300 filenames printed in
`logs/phase-recfs1-census.log`; counts/markers are over the full cheap
in-memory walk (649 files), and first-300 top-counts are given too
(tokens above), so either scope reading is checkable. Prior lanes'
"650 files" (LOGFS3/LOGFS4) counted the TRAILER entry: 650 incl
trailer = 649 real files here.

Top-dir counts (excl. trailer, sum 649) = `RECFS_TOP_COUNTS` token.
First-300-only top counts = `RECFS_FIRST300_TOP` token (sum 300;
no vendor_dlkm in first 300).

Markers (basename, case-insens.; cpio order index in brackets):

| marker token | Y/N | exact entries |
|---|---|---|
| `twrp*` | **N** (0 names) | none; `RECFS_TWRP_NAMES=0` |
| `fstab*` (basename starts `fstab`) | **N** (0) | none matches the glob |
| `*fstab*` (for completeness) | **Y** (1) | `system/etc/recovery.fstab` [456], 3745 B |
| `init*.rc` | **Y** (2) | `init.recovery.qcom.rc` [16] 3319 B; `system/etc/init/hw/init.rc` [403] 7316 B |
| `ueventd*` | **Y** (2) | `system/bin/ueventd` [370]; `system/etc/ueventd.rc` [562] 3557 B |
| `sbin/adbd` (exact path) | **N** | no `sbin` entry at all; adbd is `system/bin/adbd` [166] (`RECFS_ADBD_ANY=Y`) |

Within the first-300 listing alone: init*.rc=Y (`init.recovery.qcom.rc`
only), ueventd*=N, fstab-any=N, twrp*=N, sbin/adbd=N — full-walk values
in the table are the census verdict; indices show which sit past 300.

## 3. fstab logfs line + TWRP strings census

`system/etc/recovery.fstab` (3745 B, 38 lines; header line 2
`# Copyright (C) 2024 The LineageOS Project`): **no logfs line** —
`RECFS_FSTAB_LOGFS=NO-LOGFS-LINE`, logfs lines=0,
`/dev/block/by-name/logfs` lines=0, by-name lines=13 (11×
`/dev/block/bootdevice/by-name/`: boot, recovery, userdata, persist,
misc, cache, apnhlos, modem, efs, sec_efs, dsp; 2×
`/dev/block/platform/soc/1d84000.ufshc/by-name/`: vbmeta, metadata).
This confirms LOGFS3's no-logfs claim at its source file. Token `logfs`
in any of the 649 ramdisk file contents: 0 files.

TWRP strings, methods stated (mismatch would headline — none):
(a) whole-img, LOGFS2 method — ASCII strings ≥8 (`[\x20-\x7e]{8,}`),
case-insens. substring counts over the compressed img: total=48941,
`twrp=0`, `a71=41` (tokens above, MATCH LOGFS2); raw compressed bytes,
lower-cased `twrp` count also 0.
(b) ramdisk file **list** only: twrp names=0 (above).
(c) decompressed ramdisk, for completeness: strings≥8 `twrp=0`, but raw
substring literals `TWRP\0` = 2, in `system/bin/linker64` (context
`stack_mte_ring:main\0TWRP\0crdroid\0/debug_ramdisk`) and
`system/lib64/libc.so` (context `SIGTSTP\0TWRP\0EOPNOTSUPP`). These are
4-char strings below the ≥8 method threshold, inside binary rodata —
not a `twrp*` file/recovery. They do not make (a) false.

Carried unknowns unchanged (this census names the ramdisk, it does not
prove a phone state): `TWRP_INSTALLED=UNKNOWN RECOVERY_KEYS=UNKNOWN-KEYS
FBE_EVIDENCE=ABSENT` (LOGFS4 tokens).

## Verdict

`RECFS-RAMDISK-NAMED` — header v2, gzip ramdisk @15192064 (15535626 B →
35787264 B), 649 cpio files (650 incl. trailer), top-dir counts +
markers above, `system/etc/recovery.fstab` has NO-LOGFS-LINE.

## Harness / seed / cleanup

- `scripts/test-recfs1.py` (stdlib, `nice -n 10`, ≤45 s): live size/sha
  (full+1MiB) vs LOGFS2, header fields/offsets/magic, whole-img
  strings≥8 recount, gzip+cpio re-walk (incl/excl counts, top counts,
  first-300 top counts, marker lists+indices, fstab lines/logfs=0,
  TWRP literal census), audit-token asserts.
- `--seed`: flips `RECFS_IMG_SIZE=67108864`→`…865` in a
  `tmp/phase-recfs1/` copy → FAIL rc1, production audit untouched,
  seed copy self-removed.
- Logs: `logs/phase-recfs1-census.log`, `logs/phase-recfs1-census2.log`,
  `logs/phase-recfs1-harness.log`, `logs/phase-recfs1-seed.log`,
  `logs/phase-recfs1-postclean.log`, `logs/phase-recfs1-cleanup.log`.
- Scratch `tmp/phase-recfs1/` removed at lane end; post-cleanup harness
  re-run PASSes, scratch absent (verified in cleanup log).
