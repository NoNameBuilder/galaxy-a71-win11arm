# RECFSFSTAB1-AUDIT — recovery.fstab full parse (lane RECFSFSTAB1)

Host-side, READ-ONLY img hash spot-check. NO builds, NO device/flash, NO
network, NO QEMU. Python stdlib only, `nice -n 10`, ≤45 s. Scratch only
`tmp/phase-recfsfstab1/` (removed at end, verified absent).
Builds on `RECFS1-AUDIT.md` (same img/header/gzip/cpio method, offsets and
sha quoted below), `LOGFS3-AUDIT.md` §3 (same source file
`system/etc/recovery.fstab`, no-logfs claim — confirmed here in full), and
`LOGFS4-AUDIT.md` unknowns (carried unchanged: fstab names no logfs mount).

## Machine tokens (harness asserts these actuals)

- `VERDICT=RECFSFSTAB-LINES-NAMED`
- `RECFSFSTAB_IMG=/home/signalss/Downloads/recovery(1).img RECFSFSTAB_IMG_SIZE=67108864 RECFSFSTAB_IMG_SHA256=7aa499d0e54c297f4c1ac1db91a0c86cadc428f2b6c8722ed55d15cb01c468a9 RECFSFSTAB_IMG_SHA_VS_RECFS1=MATCH`
- `RECFSFSTAB_HDR_MAGIC=ANDROID! RECFSFSTAB_HDR_VERSION=2 RECFSFSTAB_PAGE=4096 RECFSFSTAB_RAMDISK_OFF=15192064 RECFSFSTAB_RAMDISK_SIZE=15535626 RECFSFSTAB_RAMDISK_DECOMPRESSED=35787264 RECFSFSTAB_CPIO_FILES=649 RECFSFSTAB_CPIO_MAGIC=070701`
- `RECFSFSTAB_PATH=system/etc/recovery.fstab RECFSFSTAB_INDEX=456 RECFSFSTAB_SIZE=3745`
- `RECFSFSTAB_LINES_TOTAL=38 RECFSFSTAB_LINES_ACTIVE=22 RECFSFSTAB_LINES_COMMENT=12 RECFSFSTAB_LINES_BLANK=4`
- `RECFSFSTAB_SIBLINGS_ANY_FSTAB=1 RECFSFSTAB_SIBLINGS_TWRP_FSTAB=0 RECFSFSTAB_SIBLINGS_FSTAB_STAR=0`
- `RECFSFSTAB_TOKENS_LOGFS_OCC=0 RECFSFSTAB_TOKENS_LOGFS_LINES=0 RECFSFSTAB_TOKENS_SDD_OCC=0 RECFSFSTAB_TOKENS_SDD_LINES=0 RECFSFSTAB_TOKENS_SDD16_OCC=0 RECFSFSTAB_TOKENS_BYNAME_OCC=13 RECFSFSTAB_TOKENS_BYNAME_LINES=13`
- `RECFSFSTAB_TOKENS_BOOTDEVICE_BYNAME=11 RECFSFSTAB_TOKENS_UFSHC_BYNAME=2 RECFSFSTAB_TOKENS_PLAIN_BYNAME=0 RECFSFSTAB_TOKENS_MMCBLK_OCC=0 RECFSFSTAB_TOKENS_SDA_OCC=0`
- `RECFSFSTAB_CLASSES_BYNAME=13 RECFSFSTAB_CLASSES_LOGICAL=6 RECFSFSTAB_CLASSES_DEVICES=2 RECFSFSTAB_CLASSES_ZRAM=1 RECFSFSTAB_CLASSES_OTHER=0`

## 1. Identity + extraction (only `recovery.fstab` extracted)

Live img size/sha256 (streamed hashlib) **MATCH** RECFS1 exactly:
`67108864` B, sha256 in tokens (no mismatch headline). RECFS1 method
reused: boot header v2 page 4096 (`struct <IIIIIIIIII` @8), ramdisk
`15535626` B @ `15192064` (= 4096 + page-align(kernel 15187860)), gzip
`zlib.decompressobj(31)` → `35787264` B eof, newc `070701` cpio walk
(110 B header, namesize@94, filesize@54, 4 B alignment, TRAILER excluded)
→ 649 files. Ramdisk gzip magic `1f8b0800000000000003…`.

Only entry extracted: `system/etc/recovery.fstab`, cpio index 456,
3745 B (RECFS1 §2/§3, LOGFS3 §3 — same copy, no different source).
Siblings over all 649 names: `*fstab*` = 1 (this file only);
`twrp.fstab` = 0; basename `fstab.*` = 0. No other fstab copy exists.

## 2. Full fstab parse — every non-comment line (verbatim)

38 lines total = 22 active + 12 comment (lines 1–5, 7–9, 11, 32, 33, 37;
line 33 is a commented vold line, excluded here) + 4 blank (6, 10, 31, 36).
Android fstab column order (line 11 header): `<src> <mnt_point> <type>
<mnt_flags> <fs_mgr_flags>` — table columns are device(src), mountpoint,
fstype; last column is the line verbatim.

| line | device (src) | mountpoint | fstype | verbatim line |
|---|---|---|---|---|
| 12 | `/dev/block/bootdevice/by-name/boot` | `/boot` | `emmc` | `/dev/block/bootdevice/by-name/boot                      /boot                  emmc    defaults                                             recoveryonly` |
| 13 | `/dev/block/bootdevice/by-name/recovery` | `/recovery` | `emmc` | `/dev/block/bootdevice/by-name/recovery                  /recovery              emmc    defaults                                             recoveryonly` |
| 14 | `system` | `/system` | `ext4` | `system	/system	ext4	ro	wait,avb=vbmeta,logical,first_stage_mount,avb_keys=/avb/q-gsi.avbpubkey:/avb/r-gsi.avbpubkey:/avb/s-gsi.avbpubkey,formattable` |
| 15 | `system` | `/system` | `f2fs` | `system	/system	f2fs	ro	wait,avb=vbmeta,logical,first_stage_mount,avb_keys=/avb/q-gsi.avbpubkey:/avb/r-gsi.avbpubkey:/avb/s-gsi.avbpubkey,formattable` |
| 16 | `system_ext` | `/system_ext` | `ext4` | `system_ext						/system_ext		ext4	ro,barrier=1		wait,logical,first_stage_mount` |
| 17 | `product` | `/product` | `ext4` | `product	/product	ext4	ro	wait,logical,first_stage_mount` |
| 18 | `vendor` | `/vendor` | `ext4` | `vendor	/vendor	ext4	ro	wait,logical,first_stage_mount` |
| 19 | `odm` | `/odm` | `ext4` | `odm	/odm	ext4	ro	wait,logical,first_stage_mount` |
| 20 | `/dev/block/platform/soc/1d84000.ufshc/by-name/vbmeta` | `/vbmeta` | `emmc` | `/dev/block/platform/soc/1d84000.ufshc/by-name/vbmeta    /vbmeta                emmc    defaults                                             first_stage_mount` |
| 21 | `/dev/block/platform/soc/1d84000.ufshc/by-name/metadata` | `/metadata` | `ext4` | `/dev/block/platform/soc/1d84000.ufshc/by-name/metadata	/metadata	ext4	noatime,nosuid,nodev,noauto_da_alloc,discard,journal_checksum,data=ordered,errors=panic,sync	wait,first_stage_mount,formattable,check` |
| 22 | `/dev/block/bootdevice/by-name/userdata` | `/data` | `f2fs` | `/dev/block/bootdevice/by-name/userdata	/data	f2fs	noatime,nosuid,nodev,discard,usrquota,grpquota,fsync_mode=nobarrier,reserve_root=32768,resgid=5678,inlinecrypt	latemount,wait,check,formattable,fileencryption=aes-256-xts:aes-256-cts:v2+inlinecrypt_optimized,quota,reservedsize=128M,checkpoint=fs,fsverity` |
| 23 | `/dev/block/bootdevice/by-name/persist` | `/mnt/vendor/persist` | `ext4` | `/dev/block/bootdevice/by-name/persist	/mnt/vendor/persist	ext4	noatime,nosuid,nodev,noauto_da_alloc,discard,journal_checksum,data=ordered,errors=panic	wait,check` |
| 24 | `/dev/block/bootdevice/by-name/misc` | `/misc` | `emmc` | `/dev/block/bootdevice/by-name/misc	/misc	emmc	defaults	defaults,first_stage_mount` |
| 25 | `/dev/block/bootdevice/by-name/cache` | `/cache` | `ext4` | `/dev/block/bootdevice/by-name/cache	/cache	ext4	noatime,nosuid,nodev,noauto_da_alloc,discard,journal_checksum,data=ordered,errors=panic	wait,check` |
| 26 | `/dev/block/bootdevice/by-name/apnhlos` | `/vendor/firmware_mnt` | `vfat` | `/dev/block/bootdevice/by-name/apnhlos                   /vendor/firmware_mnt   vfat    ro,context=u:object_r:firmware_file:s0,shortname=lower,uid=0,gid=1000,dmask=227,fmask=337 wait` |
| 27 | `/dev/block/bootdevice/by-name/modem` | `/vendor/firmware-modem` | `vfat` | `/dev/block/bootdevice/by-name/modem                     /vendor/firmware-modem vfat    ro,context=u:object_r:firmware_file:s0,shortname=lower,uid=0,gid=1000,dmask=227,fmask=337 wait` |
| 28 | `/dev/block/bootdevice/by-name/efs` | `/mnt/vendor/efs` | `ext4` | `/dev/block/bootdevice/by-name/efs	/mnt/vendor/efs	ext4	noatime,nosuid,nodev,noauto_da_alloc,discard,journal_checksum,data=ordered,errors=panic	wait,check` |
| 29 | `/dev/block/bootdevice/by-name/sec_efs` | `/efs` | `ext4` | `/dev/block/bootdevice/by-name/sec_efs	/efs	ext4	noatime,nosuid,nodev,noauto_da_alloc,discard,journal_checksum,data=ordered,errors=panic	wait,check` |
| 30 | `/dev/block/bootdevice/by-name/dsp` | `/vendor/dsp` | `ext4` | `/dev/block/bootdevice/by-name/dsp                       /vendor/dsp            ext4    ro,nosuid,nodev,barrier=1                            wait` |
| 34 | `/devices/platform/soc/8804000.sdhci/mmc_host*` | `auto` | `vfat` | `/devices/platform/soc/8804000.sdhci/mmc_host*                           auto                vfat    defaults        wait,voldmanaged=sdcard:auto,encryptable=userdata` |
| 35 | `/devices/platform/soc/a600000.ssusb/a600000.dwc3/xhci-hcd.0.auto*` | `auto` | `auto` | `/devices/platform/soc/a600000.ssusb/a600000.dwc3/xhci-hcd.0.auto*       auto                auto    defaults        voldmanaged=usb:auto` |
| 38 | `/dev/block/zram0` | `none` | `swap` | `/dev/block/zram0                                        none                    swap    defaults        zramsize=50%` |

## 3. Token census (fstab bytes, case-insens.)

| token | occurrences | lines | note |
|---|---|---|---|
| `logfs` | **0** | **0** | no logfs mount/line anywhere (comments incl.) |
| `sdd` / `sdd16` | **0 / 0** | **0 / 0** | no sdd node; LOGFS sdd16 mount absent |
| `by-name` | 13 | 13 | all 13 on active lines |
| `/dev/block/bootdevice/by-name/` | 11 | 11 | boot, recovery, userdata, persist, misc, cache, apnhlos, modem, efs, sec_efs, dsp |
| `/dev/block/platform/soc/1d84000.ufshc/by-name/` | 2 | 2 | vbmeta, metadata |
| `/dev/block/by-name/` (plain) | 0 | 0 | — |
| `mmcblk` | 0 | 0 | no mmcblk device (line 34 `mmc_host` ≠ `mmcblk`) |
| `sda` | 0 | 0 | no sda device token |

Device-path style per active-line class (22 = 13+6+2+1):

| class (col1 src) | lines | lines |
|---|---|---|
| by-name (bootdevice 11 + ufshc 2) | 13 | 12, 13, 20–30 |
| logical names (`system`×2, `system_ext`, `product`, `vendor`, `odm`) | 6 | 14–19 |
| `/devices/platform/soc/…` voldmanaged | 2 | 34, 35 |
| `/dev/block/zram0` | 1 | 38 |
| other `/dev/…`, `mmcblk`, `sda` | 0 | — |

## Verdict

`RECFSFSTAB-LINES-NAMED` — full table §2 (22 active lines named);
`system/etc/recovery.fstab` has **no logfs line, no sdd/sdd16 token**
(0/0), 13 by-name lines (11 bootdevice + 2 ufshc), 0 mmcblk/sda tokens.
LOGFS3/LOGFS4 no-logfs claim confirmed at source, now line-by-line.
Carried unknowns unchanged (LOGFS4): `TWRP_INSTALLED=UNKNOWN
RECOVERY_KEYS=UNKNOWN-KEYS FBE_EVIDENCE=ABSENT`.

## Harness / seed / cleanup

- `scripts/test-recfsfstab1.py` (stdlib, `nice -n 10`, ≤45 s): live
  size/sha vs RECFS1, header fields/offsets, gzip+cpio re-walk (649,
  fstab idx456/3745 B, siblings=1/twrp.fstab=0/fstab.*=0), 38-line
  split (22/12/4), token census + class counts above, audit-token and
  verbatim-line asserts.
- `--seed`: flips `RECFSFSTAB_LINES_ACTIVE=22`→`23` in a
  `tmp/phase-recfsfstab1/` copy → FAIL rc1, production audit untouched,
  seed copy self-removed.
- Logs: `logs/phase-recfsfstab1-census.log`,
  `logs/phase-recfsfstab1-harness.log`,
  `logs/phase-recfsfstab1-seed.log`,
  `logs/phase-recfsfstab1-postclean.log`,
  `logs/phase-recfsfstab1-cleanup.log`.
- Scratch `tmp/phase-recfsfstab1/` removed at lane end; post-cleanup
  harness re-run PASSes, scratch absent (verified in cleanup log).
