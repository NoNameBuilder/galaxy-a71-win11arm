# RECOVERYALT-AUDIT — Android-restore alternatives audit (lane RECOVERYALT)

## Verdict

No AP tarball local. Restore spec ready, needs user-downloaded AP zip.
Alternatives (a)–(d) all ruled out below. Host-only file parsing.
No device ops. No firmware downloads. No git ops.
Scratch only `tmp/phase-recoveryalt/` (cleaned at end).
Cross-refs: `STOCKHUNT-AUDIT.md` (868180 files searched, AP absent,
loose img disqualified), `STOCKBOOT-AUDIT.md` (restore spec).

AP filename needed (exact):

```
AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip
```

Local negative re-check (this lane, `logs/phase-recoveryalt-local.log`):
`AP_A715FXXSBDXB1*` in Downloads = 0. `*A715F*` / `*DXB1*` = 1 hit only,
the BL zip below. `out/stock-boot-DXB1.img` absent.

## 1. `_FirmwareInfo_Samfw.com.txt` verbatim (719B)

From BL zip `/home/signalss/Downloads/BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip`
(size 50958440, sha256 `a6d6fa4a569d4ee719e45ec40f76799390bc6a335e53f45a98abcd975ff3ee50`).
Zip members: inner `BL_...tar.md5` (64655472 B) + this txt (719 B,
sha256 `80daa81f48e8928827f804a34156f9d7cf2df2d7dc6160748d3b4296c674146f`).

Verbatim contents:

```
=================================================
=================================================

https://samfw.com ~~ Samsung Firmware Download
https://mifirm.net ~~ Xiaomi Firmware Download

=================================================
=================================================

This firmware is official from Samsung Cloud Server.
Uploaded and sharing in Samfw.com.
Of course, we recommend you are using official Samsung tool like Samsung Smart Switch or Samsung Kies.
Samfw.com will not responsible for any damage caused by using the files on this website

USE AT YOUR OWN RISK

=================================================
=================================================
```

Field analysis (plain):

- Model field: NONE. No model string in txt. No `A715F` in txt.
- Firmware-id fields: NONE. No PDA/build string in txt. No `DXB1` in txt.
  No CSC, modem, build number, or `MQB77793475` in txt.
- URLs present: only the two generic lines quoted above
  (`https://samfw.com ~~ Samsung Firmware Download`,
  `https://mifirm.net ~~ Xiaomi Firmware Download`).
  No firmware-specific URL, no download link for this build.
- md5 info: NONE in txt.
- Size info: NONE in txt. (719 B is the local zip-member size, derived here.)
- Identity of this BL zip comes from its filename / inner member name
  (`A715F` + `DXB1` there), never from this txt. Do not cite txt as
  model/firmware evidence.

BL tar members (context only, 21, all `.lz4`; full sizes in
`logs/phase-recoveryalt-inventory.log`):
`abl.elf.lz4`, `xbl.elf.lz4`, `xbl_config.elf.lz4`, `tz.mbn.lz4`,
`hyp.mbn.lz4`, `devcfg.mbn.lz4`, `aop.mbn.lz4`, `bksecapp.mbn.lz4`,
`cmnlib.mbn.lz4`, `cmnlib64.mbn.lz4`, `keymaster64.mbn.lz4`,
`qupv3fw.elf.lz4`, `sec.elf.lz4`, `apdp.mbn.lz4`, `msadp.mbn.lz4`,
`storsec.mbn.lz4`, `vaultkeeper.mbn.lz4`, `NON-HLOS.bin.lz4`,
`dspso.bin.lz4`, `uefi_sec.mbn.lz4`, `vbmeta.img.lz4`.
Relevant versions/context: `abl.elf.lz4` 1194380 B, `xbl.elf.lz4` 2752506 B,
`xbl_config.elf.lz4` 23169 B. No version strings are in member names.
No `boot.img`, no `recovery.img` in BL tar (re-verified by harness).

## 2. Restore spec (exact, plain — NOT executed)

Needed file, placed at:
`/home/signalss/Downloads/AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip`

Expected contents (local evidence vs general knowledge marked):

- Locally proven needed: inside zip, inner `AP_...tar.md5` tar;
  inside tar, `boot.img` (commonly stored `boot.img.lz4` — decompress
  before hashing/flashing) and `recovery.img` (record sha256 too).
  Source: STOCKBOOT-AUDIT.md + STOCKHUNT-AUDIT.md.
- `vbmeta.img.lz4` in AP: general Samsung packaging knowledge only,
  NOT locally proven for this AP. Not needed for `--BOOT` flash below.
  Do not flash vbmeta under this spec. (BL tar `vbmeta.img.lz4`, 3339 B,
  is a different file in the BL tar.)
- Other AP partitions: not needed for boot restore. Do not flash them
  under this spec.

Post-download steps:

1. Verify filename exactly matches the AP filename above. Wrong
   region/build AP = stop. (Search strings in §4.)
2. Unzip AP zip → inner `.tar.md5`. Extract tar → `boot.img.lz4`
   (or `boot.img` if stored plain). Lz4-decompress to
   `out/stock-boot-DXB1.img`. Also extract `recovery.img`, record sha256.
3. Verify header before any flash: parse Android boot header
   (`ANDROID!` magic, page_size, header_version, kernel/ramdisk sizes,
   os_version decode = Android version + security patch yyyy-mm).
   Record sha256 of decompressed `boot.img`.
   DXB1 patch-level check: exact expected patch level is UNKNOWN
   locally (FirmwareInfo txt gives none; BL filenames give none) — do
   not invent a value. Reject if decode is Android16 / 2026-11, or if
   kernel string shows Nov 18 02:42:02 UTC 2026 / clang version 21, or
   ramdisk shows Magisk — those are the loose-img disqualifiers in §3(a).
   A genuine Samsung DXB1 ship boot must not carry those tokens.
4. Expected `boot.img` size range: UNKNOWN locally. Not derivable from
   BL zip, FirmwareInfo txt, or PIT records (STOCKBOOT-AUDIT: PIT file
   has no BOOT entry). Do not invent a range. Record actual size at
   extraction; sanity-check only that header sections fit inside file.
5. Disk space needed: exact AP size UNKNOWN locally (txt has no size).
   Host must hold zip + inner tar + `boot.img.lz4` + decompressed
   `boot.img` at once during extraction. Plan free space ≥ 3× the AP
   zip size plus slack; check with `df` before extracting. This is a
   planning rule, not a claimed AP size.
6. Phone in Download mode, USB connected. From project root
   `/home/signalss/galaxy-a71-win11arm` (cross-ref STOCKBOOT-AUDIT.md):

```
heimdall flash --BOOT out/stock-boot-DXB1.img
```

7. Reboot normally. This restores BOOT partition only. It does not by
   itself restore RECOVERY, DTBO, or vbmeta if those were changed
   separately (STOCKBOOT-AUDIT caveat).

## 3. Alternatives ruled in/out, with evidence

### (a) loose boot-stock-a715f.img — RULED OUT as DXB1 restore

- Path `/home/signalss/a71-work/boot-stock-a715f.img`, size 67108864,
  sha256 `85ffbaad37307ac86c52ac80402525a58f103d77bad501b4534e6d27ee2e40e7`
  (re-verified live by harness this lane).
- Disqualifiers (STOCKHUNT-AUDIT, re-checked): header decode Android 16,
  patch 2026-11; kernel `Linux version 4.14.336+ (root@e27101928a35)
  (Android … clang version 21.0.0 …) #1 SMP PREEMPT Wed Nov 18 02:42:02 UTC 2026`;
  ramdisk contains Magisk strings. DXB1 is a Samsung ship build;
  Android16 / Nov 2026 / clang 21 / Magisk cannot be it. It matches a
  stock LineageOS boot backup (same DTB as boot-lineage-os.img), per STOCKHUNT.
- Emergency-boot value: unproven/speculative only. It is a Lineage-class
  boot image with Magisk ramdisk, not Samsung DXB1 stock. No local test
  shows it boots this phone to Android usefully under current state.
- Risk: flashing it as “stock restore” gives a wrong-kernel/wrong-patch/
  Magisk image, may fail vbmeta/boot checks or boot the wrong system,
  and destroys the clean DXB1-restore evidence trail. Not promoted.
  Verdict: do not flash as restore. Keep only as labelled non-stock spare.

### (b) stock recovery sideload OTA — RULED OUT (needs OTA zip, absent)

- Needs a signed OTA/update zip. Local check this lane
  (`logs/phase-recoveryalt-local.log`): Downloads `*OTA*.zip` = 0,
  `*update*.zip` = 0. No OTA zip on host. STOCKHUNT searched 868180
  files and found no A715F AP/DXB1 container either.
- Even with an OTA zip: stock recovery sideload / Apply-update accepts
  a signed OTA package for system/vendor slots; it does not write a raw
  `boot.img` to the BOOT partition (STOCKHUNT plain statement).
  Sideload cannot restore boot under this need.

### (c) current recovery adb pull of boot partition NOW — RULED OUT / pointless

- Device is currently FD10 in BOOT (Windows/Mu boot run from BOOT
  partition), not in Android stock recovery. There is no Android
  recovery `adb` session to pull from right now. No device op attempted
  in this host-only lane.
- Even if recovery were reached: a pull NOW would read whatever is in
  the BOOT partition now (current non-stock boot), not stock DXB1.
  Pulling it proves nothing about DXB1 and restores nothing.
- Stock recovery shell is also restricted/unrooted; usable by-name
  block-device boot pull needs rooted custom recovery or Download-mode
  Heimdall (STOCKHUNT). Neither is available as a stock-restore path here.

### (d) CSC/OJM-only tarballs — RULED OUT

- Pattern: Samsung CSC/OJM (HOME_CSC/CSC) tarballs carry region/carrier
  system data; they never carry `boot.img`. Marked as general Samsung
  packaging knowledge, NOT local evidence.
- Local support (absence only): this lane Downloads check found
  `CSC*A715F*` = 0, `*OJM*` = 0, `*CSC*` named files = 0.
  No CSC/OJM A715F tarball exists locally to inspect anyway.
- Verdict: downloading a CSC/OJM-only tarball cannot supply boot.img.
  Only the AP tarball in §2/§4 can.

## 4. User action list (plain, numbered)

1. On samfw.com, search model `A715F` + PDA `A715FXXSBDXB1`
   (exact strings: `A715F` and `A715FXXSBDXB1`).
2. Download the AP file exactly named
   `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip`.
   Do not substitute a different build/region, and do not download
   CSC/OJM-only or BL-only files for this restore.
3. Place it at `/home/signalss/Downloads/AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip`.
4. Tell agent "AP here". Then agent runs §2: unzip → tar extract
   `boot.img.lz4` → decompress → header/sha verify → Heimdall `--BOOT` flash spec ready.

## Deliverables and cleanup

- `RECOVERYALT-AUDIT.md` — this file.
- `scripts/test-recoveryalt.py` — stdlib harness: Parses FirmwareInfo
  txt from BL zip with zipfile, asserts txt tokens/sha/len and that txt
  contains no A715F/DXB1/model id; asserts A715F/DXB1 in BL/AP filenames
  and exact AP filename constant; re-checks loose-img disqualifier tokens
  live. `<txtfile>` mode validates one txt copy. Seed: tampered txt copy
  in `tmp/phase-recoveryalt/` must FAIL token assert (see seed log).
- `logs/phase-recoveryalt-inventory.log`,
  `logs/phase-recoveryalt-local.log`,
  `logs/phase-recoveryalt-seed.log`,
  `logs/phase-recoveryalt-harness.log`,
  `logs/phase-recoveryalt-postclean.log`.
- Scratch `tmp/phase-recoveryalt/` cleaned at end; harness re-run
  post-cleanup must PASS (see postclean log).
