# LOGFS1-AUDIT — on-device log pull path via TWRP recovery + adb (lane LOGFS1)

Host-side evidence + protocol spec only. NO device ops, NO flash, NO builds,
NO QEMU/network this lane. NOT Download mode. NOT screen photos.
Boot-log priority. Scratch only `tmp/phase-logfs1/` (cleaned at end).

## Machine tokens (harness asserts these actuals)

- `VERDICT=LOGFS-EVIDENCE-GAP`
- `LOGFS_A71_LOCATION=UNKNOWN`
- `RECOVERY_PARTITION_SIZE=UNKNOWN`
- `RECOVERY_KEYS=UNKNOWN-KEYS`
- `FBE_EVIDENCE=ABSENT`
- `PROJ_MD_TOKEN_LINES logfs=1 twrp=2 recovery=573 userdata=211` (root `*.md`, excl. this file)
- `PROJ_MD_FILES_WITH logfs=1 twrp=2 recovery=223 userdata=51`
- `UNIXNU_SCOPED_FILES=1386 UNIXNU_LINES logfs=76 twrp=364 recovery=3255 userdata=2527`
- `HAKIOS_SCOPED_FILES=33 HAKIOS_LINES logfs=0 twrp=0 recovery=5 userdata=2`
- `AP_ZIP_PATH=/home/signalss/Downloads/AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip`
- `AP_ZIP_SIZE=5853721210 AP_TAR_MEMBER_SIZE=7367731322`
- `AP_TAR_RECOVERY_ENTRY=recovery.img.lz4:31707720`
- `OUT_TWRP_RECOVERY_COUNT=0`
- `DL_RECOVERY_IMG_SIZE=100663296 DL_RECOVERY1_IMG_SIZE=67108864 DL_TWRP_GTA4L_SIZE=100669440`

## 1. logfs evidence

Census method: Python stdlib, `nice -n 10`, substring (case-insens.) line
counts. Project = root `*.md` (excl. this audit in token counts; total
root-md file count grows as other lanes deliver, token lines asserted).
UniXNU scoped = `/home/signalss/a71/UniXNU` top-level + `docs/` `*.md`
(1386 files). hakios scoped = `/home/signalss/a71/hakios` top-level +
`Documentation/` `*.md` (33 files). Logs: `logs/phase-logfs1-census.log`.

Counts as tokens above. Project quoted lines (all logfs/twrp hits, ≤15):

1. `WINPE-AUDIT.md:57-58` "edk2-msm uses SimpleInit as boot manager. You can configure / it by modifying simpleinit.static.uefi.cfg in logfs partition"
2. `WEBHAKIOS-AUDIT.md:110` "`For building TWRP for Samsung Galaxy A71 (Snapdragon) only`" (device-tree repo table row; no image, no install evidence)
3. `WEBHAKIOS3-AUDIT.md:49` second `twrp`-substring hit is a long commit-title row (token count only; not quoted as TWRP evidence)

UniXNU quoted lines show a LOGFS *partition* — on houji (Xiaomi), NOT A71:

4. `/home/signalss/a71/UniXNU/docs/devices/houji-hannana-26.md:571` "logfs 出厂即 FAT12...原厂 sda13/8MiB vfat...SpecialLogPartition=LOGFS" (houji factory logfs = sda13, 8 MiB FAT12)
5. `houji-hannana-26.md:588` "本机 recovery=原厂 Xiaomi HyperOS Recovery(非 OrangeFox),logfs 读回端(OrangeFox root adb)前提不成立" (houji recovery ≠ TWRP)
6. `houji-hannana-26.md:589` "logfs 出厂即 FAT12→准备=既有 FAT 内预分配 XNULOG.BIN" (houji prepare path)
7. `houji-hannana-26.md:551` "写窗口仅 logfs/misc 两个整分区" (houji write window = whole logfs/misc partitions)

A71 co-occurrence check: UniXNU scoped lines containing both `logfs` and
(`a71`|`a715`|`samsung`) = 0. hakios scoped: `logfs`=0, `twrp`=0 lines.

**Where logfs lives for SM-A715F: UNKNOWN.** Project evidence has exactly
one `logfs` line (quote 1), a generic Renegade/edk2-msm quote naming a
"logfs partition" — no A715F partition name, `/data/logfs` path, sda
number, or size. No evidence supports `/data/logfs` folder. No A715F
LOGFS partition row exists host-side. Do not transfer houji sda13/8 MiB.

Recovery/userdata project context (≤15, abridged):

- `APENTRIES-AUDIT.md:28` "2 `recovery.img.lz4` 31707720" ; `:94` lists it among AP census names.
- `PIT-AUDIT.md:53` "| RECOVERY | — | — | UNKNOWN | absent |" (no PIT dump; sizes UNKNOWN, L17-18)
- `PIT-AUDIT.md:135` fixture RECOVERY 32768 blocks is invented fixture, L128-130/L139 — NOT device data, excluded.
- `TEST-GUIDE.md:190-192` "In a custom recovery with `adb` ... the stock recovery cannot do this" (custom-recovery adb assumed there; not proof installed)
- `RECOVERYALT-AUDIT.md:175-177` stock recovery restricted/unrooted; usable by-name pull "needs rooted custom recovery"
- `PHONE-READY.md:23` "from recovery `adb reboot download`" (recovery assumed reachable; entry keys not stated)
- `userdata` hits are mostly `userdata.img.lz4` AP member + WinPE `pe`-partition shrink plan; no `/data/logfs` path anywhere (`/data/` hits in root md: 1, `STOCKHUNT-AUDIT.md:90` magisk path only).

FBE/encryption: boundary-word hits for encrypt/FBE/file-based in root md =
5 lines, all enc. `fac.zip`/zip-flag (`FOTAAPI1-AUDIT.md:69,177`,
`STOCKDL1-AUDIT.md:84`, `FUZZ23-AUDIT.md:55,78`). None mention userdata
FBE. Token: `FBE_EVIDENCE=ABSENT` (risk unproven either way, §3 step 3).

## 2. TWRP presence

Disk census (`fd --no-ignore`, stdlib stat; logs `logs/phase-logfs1-census.log`):

- `out/` twrp|recovery files: **0** (`OUT_TWRP_RECOVERY_COUNT=0`; `out/` holds Mu boot/ESP images only).
- `/home/signalss/Downloads` (stock dir named in audits): `recovery.img` 100663296 B, `recovery(1).img` 67108864 B, `twrp-3.7.1_12-0-gta4l.img.tar` 100669440 B. Loose `recovery.img`: `STOCKBOOT-AUDIT.md:63-66` "nothing ties them to the DXB1 stock firmware tarball, so they were deliberately not used". GTA4L codename ≠ A71/A715F tie in any audit. Neither promoted as A715F TWRP.
- Phone-side TWRP installed: **no evidence** (project `twrp` word hits = quote 2 only, a build-repo description).

Stock AP tar member scan (names only, `tarfile` stream via zipfile;
`logs/phase-logfs1-apscan.log`): AP located at token path above
(size 5853721210; zip has 2 members, tar member 7367731322 B).
Live stream reached entries 1–10 in 8.2 s, incl. entry 2
`recovery.img.lz4` 31707720 — **AP_TAR_RECOVERY_ENTRY present, no
`twrp`-named entry in 1–10**. Stream stopped at `super.img.lz4` header;
entries 11–12 per full prior census `APENTRIES-AUDIT.md:50-51,66-67`
(`meta-data`, `meta-data/fota.zip`) — no twrp/recovery there either.
`STOCK-AP-NOT-LOCATED` does NOT apply (AP found). Recovery entry is
stock Samsung recovery, not TWRP.

Recovery partition size: **UNKNOWN** (`PIT-AUDIT.md:53` quote above;
`partition-size:recovery|logfs` hits in root md = 0). AP member size
31707720 is the compressed `.lz4` member, not partition size.

## 3. Access protocol spec (ordered, stop conditions) — NOT executed

Preconditions (host): `adb` on host (observed census: `/usr/bin/adb`,
`adb --version` 37.0.0p1 — host binary only, no device contacted).
Battery ≥50% (`PHONE-READY.md:5`), USB data cable (`PHONE-READY.md:24-25`).

1. User powers phone fully off: VolDn+Power (`PHONE-READY.md:17-19`).
   STOP if device will not power off / loops.
2. Enter recovery/TWRP: **UNKNOWN-KEYS** — no SM-A715F recovery button
   combo exists in project evidence (only Download VolDn+Power,
   `PHONE-READY.md:20-22`, and hang-force VolDn+Power). Combo must be
   confirmed by user from device documentation before any attempt;
   do not guess it here. STOP if Download-mode blue screen appears
   (wrong mode for adb pull; NOT Download path), or stock recovery
   without adb/root shell appears (`TEST-GUIDE.md:190-192`).
   STOP if recovery shown is not custom/TWRP with adb. Do NOT flash
   any recovery/TWRP image under this spec.
3. USB connect → host: `adb devices`
   (expect one device in `recovery` state). STOP on empty/`unauthorized`/
   `offline`/multiple devices. ASSUMPTION FLAG ONLY: if TWRP prompts
   for device PIN/decrypt, user enters own PIN on phone; agent never
   enters or bypasses it. If `/data` stays inaccessible after user's
   own entry, STOP (possible FBE — unproven, §1) and report; no
   decrypt-bypass instructions.
4. Read-only discovery (first pull = census, boot-log priority):
   `adb shell ls -l /dev/block/by-name/` — record exact entries
   matching `*log*` case-insens.; then `adb shell ls -ld /data/logfs`
   (existence probe only) and, if `/data` mounted, `adb shell ls /data`.
   STOP if no logfs-named by-name entry AND no `/data/logfs`: report
   census verbatim, pull nothing else, guess no other partition.
5. Pull read-only, by probed name only:
   by-name: `adb exec-out cat /dev/block/by-name/<exact-name> > <hostfile>`
   (stream, no write to device); folder: `adb pull /data/logfs <hostdir>`.
   Never mount rw, never `dd` to a partition, never flash.
   STOP on permission errors — report exact adb output.
6. Host parse (stdlib): §4. Reboot phone only on user instruction.

## 4. Parse plan

Per-evidence expected A715F logfs files: only `simpleinit.static.uefi.cfg`
named, and only in the generic quote (§1.1) — presence on A715F unproven.
Houji files (`XNULOG.BIN`, `UefiLog*`, `HJXNU001` records) are houji-only
(§1.4-1.7) — do NOT expect/require them on A715F.

First-pull generic census (stdlib, boot-log priority order):

1. Every pulled file: relative name, size bytes, sha256.
2. Partition image (if by-name pulled): size, sha256, first-512B magic/
   printable tokens, FAT/dir-entry names if a FAT filesystem is detected
   by magic (names only from directory entries via stdlib struct parse).
3. Text-like files: first 5 lines + last 20 lines verbatim (truncated
   240 ch/line), sorted first by name containing `log|boot|uefi|dmesg|panic`.
4. Report tokens: `files=N`, per-file `name:size:sha256[:12]`, any
   `simpleinit`/`XNULOG`/`UefiLog` name hits (hit = report, miss ≠ fail).

## Verdict

`LOGFS-EVIDENCE-GAP` — missing evidence, exactly:

- M1 A715F logfs location: partition name/path/size (no PIT row, no by-name listing, cf. `PIT-AUDIT.md:53` pattern for RECOVERY).
- M2 TWRP on phone, or A715F-tied TWRP image (hosts: gta4l ≠ A71 tie; loose recovery unlabelled, `STOCKBOOT-AUDIT.md:63-66`).
- M3 `UNKNOWN-KEYS`: SM-A715F recovery-entry combo absent from evidence.
- M4 Recovery partition size UNKNOWN (`RECOVERY_PARTITION_SIZE=UNKNOWN`).
- M5 TWRP `/data` decrypt/FBE state unknown (`FBE_EVIDENCE=ABSENT`).
- M6 A715F logfs file inventory/format (only generic cfg quote, §1.1).

Protocol readiness: spec §3 ready to execute *once M1–M3 are supplied by
user/phone census*; step 4 discovery is designed to close M1 on first pull.

## Harness / seed / cleanup

- `scripts/test-logfs1.py` (stdlib, `nice -n 10`, ≤30 s): live re-census
  of root-md token lines + UniXNU/hakios scoped counts vs tokens above,
  quoted-line asserts in source audits, `out/` fd-equivalent count (0),
  Downloads loose-image sizes (stat only), AP zip central-directory +
  size asserts (no tar re-stream in harness; tar scan log is §2 evidence).
- `--seed`: flips `recovery.img.lz4:31707720`→`...721` in
  `tmp/phase-logfs1/seed-LOGFS1-AUDIT.md`, checks copy → FAIL rc1,
  production audit untouched, seed copy self-removed.
- Logs: `logs/phase-logfs1-census.log`, `logs/phase-logfs1-apscan.log`,
  `logs/phase-logfs1-harness.log`, `logs/phase-logfs1-seed.log`,
  `logs/phase-logfs1-postclean.log`, `logs/phase-logfs1-cleanup.log`.
- Scratch `tmp/phase-logfs1/` removed at lane end; post-cleanup harness
  re-run must PASS with scratch absent (verified in cleanup log).
