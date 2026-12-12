# LOGFS2-AUDIT — close LOGFS1 evidence gaps M1–M6 host-side (lane LOGFS2)

Host-side census only. NO device ops, NO flash, NO builds, NO QEMU/network.
Python stdlib census/strings (+ `lz4 -l/-t` read-only on extracted AP member
copy), `nice -n 10`. Scratch only `tmp/phase-logfs2/` (cleaned at end).
Builds on `LOGFS1-AUDIT.md` M1–M6 (lines 152-157).

## Machine tokens (harness asserts these actuals)

- `VERDICT=LOGFS2-GAPS-NAMED`
- `DL_RECOVERY_IMG_SIZE=100663296 DL_RECOVERY_IMG_SHA256_1MIB=1838ec4f779a5b43ec3bb5aef0420b70959cd158f0411086d177a1c1dc71205c DL_RECOVERY_IMG_SHA256_FULL=f380c3f3e884403c6ec475274a149c9b885a01d8eb4e261ed818c1333c7ace6f DL_RECOVERY_IMG_VERDICT=NO-TOKENS`
- `DL_RECOVERY1_IMG_SIZE=67108864 DL_RECOVERY1_IMG_SHA256_1MIB=4f4927d12d04c32aeedd571beaf939faa147df08cfe812accb5e3e4a146c7bac DL_RECOVERY1_IMG_SHA256_FULL=7aa499d0e54c297f4c1ac1db91a0c86cadc428f2b6c8722ed55d15cb01c468a9 DL_RECOVERY1_IMG_VERDICT=EVIDENCED-A71`
- `DL_TWRP_GTA4L_SIZE=100669440 DL_TWRP_GTA4L_SHA256_1MIB=28f049b4480fe110baef25200ff67b59531b0e9ca62121016855778018703659 DL_TWRP_GTA4L_SHA256_FULL=32c464ad9ca3a7955591195eb2a25cbcede2adf10d26289adbc3f22e33dedb91 DL_TWRP_GTA4L_VERDICT=OTHER-DEVICE`
- `DL_STRINGS recovery.img total=92175 a71=1 a715=0 gta4l=0 qssi=0 board=72`
- `DL_STRINGS recovery(1).img total=48941 a71=41 a715=0 gta4l=0 qssi=0 board=26`
- `DL_STRINGS twrp-3.7.1_12-0-gta4l.img.tar total=92178 a71=1 a715=0 gta4l=0 qssi=0 board=72`
- `TWRP_TAR_INNER=recovery.img:100663296 sha256_full=f380c3f3e884403c6ec475274a149c9b885a01d8eb4e261ed818c1333c7ace6f`
- `AP_ZIP_PATH=/home/signalss/Downloads/AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip`
- `AP_ZIP_SIZE=5853721210 AP_TAR_MEMBER_SIZE=7367731322 AP_TAR_RECOVERY_ENTRY=recovery.img.lz4:31707720`
- `AP_RECOVERY_SHA256_1MIB=31af1ee3edc43b50d6738815c98987a9291a7b692cc2922392daf8423daf9cda AP_RECOVERY_SHA256_FULL=05b47e39ce4cb30fe8dda81e72a28870623f9af881abe05e00e2871976e7bae5`
- `AP_RECOVERY_DECOMPRESSED_LZ4T=82726912`
- `RECOVERY_PARTITION_SIZE=82726912 RECOVERY_VS_AP_DECOMPRESSED=EQUAL`
- `LOGFS_A71_HIT=A71-SPECIFIC LOGFS_A71_LOCATION=UNKNOWN-OTHER-LUN`
- `TREE3 hakios_all=1816 hakios_fstab_named=0 hakios_scope_files=171 hakios_logfs_lines=8 hakios_byname_lines=0`
- `TREE3 unixnu_all=14187 unixnu_fstab_named=0 unixnu_scope_files=1980 unixnu_logfs_lines=98 unixnu_byname_lines=6`
- `A71SUBTREE files=54 logfs_lines=20`
- `M_CLOSED=1 M_OPEN=5`

## 1. Downloads recovery candidates (LOGFS1 §2 files)

Method: Python stdlib, ASCII strings ≥8 (`[\x20-\x7e]{8,}`), substring
case-insens. token counts per file; sample hits kept. Logs:
`logs/phase-logfs2-census.log`, `logs/phase-logfs2-census2.log`.
Verdict rule: `EVIDENCED-A71` needs valid in-file a71/a715 strings;
filename-only codename ≠ a71/a715 → `OTHER-DEVICE`; no valid token
strings → `NO-TOKENS` (`board`/`qssi` are generic and never suffice).

| file (under `/home/signalss/Downloads/`) | size | magic | filename tokens | verdict basis |
|---|---|---|---|---|
| `recovery.img` | 100663296 | `ANDROID!` bootimg | none specific | `NO-TOKENS`: sole `a71` string is junk `=a714u<Jj`; `a715=0 gta4l=0 qssi=0`; `board=72` generic (`qcom,board-id`…). Also `twrp=0 lineage=0` strings. |
| `recovery(1).img` | 67108864 | `ANDROID!` bootimg | none specific | `EVIDENCED-A71`: 41 `a71` strings incl. `Samsung A71 PROJECT Rev0.0 (board-id,00)` … `Rev0.7 (board-id,07)`, `tsp_sec/y771_a71_1l.bin`, `abov/a96t356_a71.bin`, and fingerprint `samsung/lineage_a71/a71:16/BP4A.251205.006/eng.androi:eng/release-keys`. `twrp=0` strings → A71 recovery evidenced, TWRP **not** evidenced. |
| `twrp-3.7.1_12-0-gta4l.img.tar` | 100669440 | POSIX tar, 1 member `recovery.img` 100663296 | `twrp`, `gta4l` (≠ a71/a715) | `OTHER-DEVICE` (filename-only): in-file `gta4l=0`, `a715=0`, sole `a71` hit same junk `=a714u<Jj`; `twrp=0` strings inside. |

Tar inner member sha256_full = loose `recovery.img` sha256_full
(f380c3f3…, token above): the gta4l tar wraps byte-identical content to
the loose `recovery.img`. Neither is A71-evidenced.

## 2. AP recovery.img.lz4 + recovery partition size

Exact path (LOGFS1 token): `AP_ZIP_PATH` above, size 5853721210 B.
Zip member 1 (of 2): `AP_A715FXXSBDXB1_..._meta_OS13.tar.md5`
7367731322 B (`AP_TAR_MEMBER_SIZE`). Tar member 2: `recovery.img.lz4`
31707720 B compressed (`AP_TAR_RECOVERY_ENTRY`).
Extracted member copy (scratch only, since removed) sha256 tokens above.
`lz4` CLI present (`/usr/bin/lz4` v1.11.1): `lz4 -l` and `lz4 -t` both
rc=0, `decoded 82726912 bytes` → `AP_RECOVERY_DECOMPRESSED_LZ4T=82726912`.

Partition-size comparison, both numbers sourced:
- Project audits alone: `82726912` hits in root `*.md` = 0;
  `PIT-AUDIT.md:53` "| RECOVERY | — | — | UNKNOWN | absent |" (LOGFS1 M4).
- Scoped hakios A71 doc (task 3 tree): `.../a71/docs/hardware-baseline.md:266`
  "Measured from the device GPT pull (4096-byte LBAs)." and `:275`
  "| 22 | `recovery` | 119819..140015 | 82726912 B |".
→ `RECOVERY_PARTITION_SIZE=82726912`, `RECOVERY_VS_AP_DECOMPRESSED=EQUAL`
(stock AP recovery decompressed exactly fills the measured partition).

Size fit vs measured partition: gta4l-tar inner / loose `recovery.img`
100663296 exceeds it by 17583384 B (oversize — do not flash; LOGFS1 spec
already forbids flashing). `recovery(1).img` 67108864 fits, spare 15618048 B.

## 3. logfs A715F location (scoped hakios/UniXNU trees)

Scope (excl. `.git`): all files counted by name; content scope =
files ≤2 MiB with suffix {.md,.txt,.conf,.cfg,.rc,.toml,.ini,.sh,.te,.fstab}
or fstab-named. Logs §1. Tokens `TREE3` above.

- fstab-named files: 0 in both trees. logfs-named files: 0 in both.
  No fstab/recovery.fstab by-name entry exists in scope to quote.
- UniXNU scope 1980 files: `logfs` 98 lines, by-name 6 lines — **all**
  odin (`docs/devices/odin-3364789753.md:1` "# Xiaomi Mi MIX 4 (odin…)"),
  e.g. `:270` "mount -o ro /dev/block/by-name/logfs /dev/logfs_ro".
  Generic-to-A71: not transferable.
- hakios scope 171 files: `logfs` 8 lines, by-name 0.
- A71 device subtree (`hakios/arch/arm64/boot/dts/a71`, suffixes
  {.md,.py,.c,.h,.toml,.cfg,.txt,.sh} ≤2 MiB): 54 files, 20 logfs lines
  → `LOGFS_A71_HIT=A71-SPECIFIC`. Key quotes:
  - `hardware-baseline.md:116-120` "`SpecialLogPartition = \"LOGFS:\"`, is in
    the stock text… **Pending:** no `logfs` entry exists in the `sda` GPT
    (32 populated entries, idx 1–32…), so whether that name resolves on
    another LUN, or not at all on this phone, is unverified."
  - `hardware-baseline.md:285-287` "There is no physical `vendor`, `system`,
    `logfs`, `logdump`, or `abl` entry in this GPT… `abl` partition is on
    `sdd5`, a different LUN."
  - `hardware-baseline.md:122-125` `EnableLogFsSyncInRetail` stock `0`
    (port sets `1`) so bootloader log lands on logfs; "with no `logfs` in
    the `sda` GPT that destination is **pending** verification on another LUN".
  - `scripts/verify.py:1191-1196` "The loader must never write Samsung's
    logfs partition on the A71… (the A71 rule is logfs read-only, pulls via dd)."

→ `LOGFS_A71_LOCATION=UNKNOWN-OTHER-LUN`: evidenced NOT in sda GPT
idx 1–32; stock XBL names `LOGFS:`; other-LUN resolution unverified.

## 4. Gap table M1–M6

| gap | LOGFS2 status | exact missing item |
|---|---|---|
| M1 logfs location | OPEN (narrowed) | device node/LUN/by-name path on A715F where `LOGFS:` resolves (or proof it resolves nowhere), + size. Excluded: sda GPT idx 1–32. |
| M2 TWRP | OPEN (narrowed) | TWRP on phone, or A71-tied *TWRP* image. Now have A71-tied LineageOS recovery (`recovery(1).img`, `twrp=0` strings); gta4l tar = OTHER-DEVICE filename-only, inner == NO-TOKENS loose image. |
| M3 recovery keys | OPEN | `UNKNOWN-KEYS` unchanged; no new evidence this lane. |
| M4 recovery partition size | **CLOSED-EVIDENCED** | 82726912 B, measured GPT idx 22, == AP decompressed. |
| M5 FBE state | OPEN | `FBE_EVIDENCE=ABSENT` unchanged. |
| M6 logfs inventory/format | OPEN | A715F logfs file list/format; only generic cfg quote + "pulls via dd" rule. |

`M_CLOSED=1 M_OPEN=5`. Verdict `LOGFS2-GAPS-NAMED`.

## 5. Protocol deltas vs LOGFS1 §3 (only these)

1. Step 4 discovery: expect **no** logfs in sda GPT; record the full
   `/dev/block/by-name/` census (all LUNs) + `sd*` names, pull only a
   probed exact logfs name if present. (Commands otherwise unchanged.)
2. Read-only pull corroborated by hakios A71 rule "logfs read-only,
   pulls via dd" — LOGFS1 read-only `cat` pull stands; never write.
3. Do-not-flash reinforced with numbers: loose/gta4l-inner recovery
   oversize by 17583384 B vs measured partition; `recovery(1).img` is
   A71-evidenced but LineageOS-fingerprinted, still **not** flashed or
   promoted under this spec. No other protocol changes.

## Harness / seed / cleanup

- `scripts/test-logfs2.py` (stdlib, `nice -n 10`, ≤45 s): live re-hash
  (first-1MiB + full streamed) and strings≥8 token recount of the 3
  Downloads files, AP zip→tar member re-hash (streamed, no file kept),
  task-3 scope recounts (both trees + A71 subtree), quoted-line asserts
  (PIT/STOCKBOOT/baseline/verify.py/odin/LOGFS1 M-list).
- `--seed`: flips `AP_RECOVERY_DECOMPRESSED_LZ4T=82726912`→`…913` in a
  `tmp/phase-logfs2/` copy → FAIL rc1, production audit untouched,
  seed copy self-removed.
- Logs: `logs/phase-logfs2-census.log`, `logs/phase-logfs2-census2.log`,
  `logs/phase-logfs2-harness.log`, `logs/phase-logfs2-seed.log`,
  `logs/phase-logfs2-postclean.log`, `logs/phase-logfs2-cleanup.log`.
- Scratch `tmp/phase-logfs2/` (incl. extracted `recovery.img.lz4` copy)
  removed at lane end; post-cleanup harness re-run PASSes, scratch absent.
