# STOCKZIP1-AUDIT — stock BL/AP zip member census on disk (lane STOCKZIP1)

## Verdict

BL zip PRESENT, AP zip PRESENT, CP file ABSENT, CSC/HOME_CSC file
ABSENT on disk (exact-build `A715FXXSBDXB1` names, `~/Downloads/`
top-level). Slot file-present readiness: BL YES, AP YES, CP NO,
CSC NO. Slot-order map itself remains
`WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN` (WEBSTOCK1-AUDIT.md: BL→BL,
AP→AP, CP→CP, CSC/HOME_CSC→CSC slot) — proven map, missing CP/CSC
files. List-only lane: no extraction, no re-hash, no builds.

- `BL-PRESENT: YES`
- `AP-PRESENT: YES`
- `CP-PRESENT: NO`
- `CSC-PRESENT: NO`
- `HOME_CSC-PRESENT: NO`
- `SUPER-PRESENT: YES super.img.lz4 (AP tar entry 10)`
- `VBMETA-PRESENT: YES vbmeta.img.lz4 (AP tar entry 7, BL tar entry 21)`
- `BL_TAR_COUNT=21`
- `AP_TAR_LIVE_REACHED=10/12` (entries 11–12 recorded-census, see §3)
- `AP_TAR_RECORDED_COUNT=12`

## Method and caps

- Python stdlib only, `nice -n 10`, ≤60s per run. `zipfile`
  namelist (central directory metadata only) + `tarfile` member
  names/sizes only (`mode="r|"`, streaming; member data skipped
  in-stream, never extracted to disk, `.lz4` members never
  decompressed).
- No re-hash this lane. Recorded sha256 tokens quoted from
  `APVERIFY-AUDIT.md` (not recomputed): BL
  `a6d6fa4a569d4ee719e45ec40f76799390bc6a335e53f45a98abcd975ff3ee50`,
  AP `e965bdc606de7264cd3dde91b5f372d8e5274ff9cc818bf7a30adcd2cf837d00`
  (`AP_SHA256_AUDIT_ONLY`, APVERIFY §4 tradeoff carried: size/member
  match does not prove AP bytes unchanged).
- Scratch only `tmp/phase-stockzip1/` (probe scripts, removed at
  end, verified absent). Logs `logs/phase-stockzip1-*.log`.
- Sources read: `RELEASE22-AUDIT.md` (G7: WEBSTOCK1 slot-order landed,
  CP/CSC exact-build packages still not verified on disk, guides
  counts 0), `WEBSTOCK1-AUDIT.md` (slot map §2, Heimdall `.lz4`
  `NO-EVIDENCE` §3, CP/CSC file gap §4), `STOCK-READY.md` L40 slot
  map + L39 AP notables, `APVERIFY-AUDIT.md` (zip sizes/members,
  AP tar 12 entries, sha tokens), `APENTRIES-AUDIT.md` (AP tar
  12/12 census, 75.707s uncapped lane).

## 1. Zips on disk (stat sizes vs recorded)

| Zip | Path | Size bytes (live stat) | Recorded (APVERIFY §1) | Match |
|---|---|---:|---:|---|
| BL | `/home/signalss/Downloads/BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip` | 50958440 | 50958440 | YES |
| AP | `/home/signalss/Downloads/AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip` | 5853721210 | 5853721210 | YES |

Zip members (central directory, `zipfile` namelist + infolist
file_size/compress_size metadata; contents not read):

BL zip (2 members):

| Member | file_size | compress_size | Class |
|---|---:|---:|---|
| `BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5` | 64655472 | 50957702 | BL-prefix, `.tar.md5` |
| `_FirmwareInfo_Samfw.com.txt` | 719 | 276 | inner-entry |

AP zip (2 members):

| Member | file_size | compress_size | Class |
|---|---:|---:|---|
| `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5` | 7367731322 | 5853720324 | AP-prefix, `.tar.md5` |
| `_FirmwareInfo_Samfw.com.txt` | 719 | 276 | inner-entry |

Classification of zip members: BL zip inner member is the only
`BL_`-prefix name; AP zip inner member is the only `AP_`-prefix
name. No `CP_`-prefix, `CSC_`-prefix, or `HOME_CSC_`-prefix member
in either zip. No `*.pit` member in either zip.

`~/Downloads/` top-level listdir prefix scan (names only): hits
`BL_`/`AP_`/`CP_`/`CSC_`/`HOME_CSC_`/`COMBINATION_` = 5 — the BL and
AP zips above, `BL_S931BXXUCDZIF_S931BXXUCDZIF_MQB115062986_REV00_user_low_ship_MULTI_CERT.tar.md5.zip`
and `BL_J730FMXXU7CUE2_CL16526088_QB40169103_REV00_user_low_ship.tar.md5`
(other models, excluded for SM-A715F/DXB1 slot use), and
`COMBINATION_FAC_FAQ0_A715FXXU6AUH1_BITB_HYBRID_BL-BDXB1.tar.md5`
(different build `A715FXXU6AUH1`, COMBINATION prefix, not a DXB1
CP/CSC slot file). Count of top-level files named `CP_*`/`CSC_*`/
`HOME_CSC_*` containing `A715FXXSBDXB1`: 0.

- `DL_CP_CSC_DXB1_COUNT=0`

## 2. BL tar entries (live this lane, 21 entries, 0.96s)

Inner tar `BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`
streamed via `zipfile.open` -> `tarfile.open(mode="r|")`. All 21
entries classified `inner-entry`: no `BL_`/`AP_`/`CP_`/`CSC_`/
`HOME_CSC_` prefix, no `*.pit`, no `*.tar.md5` tar-entry name.

| # | Tar entry name | Size bytes |
|---:|---|---:|
| 1 | `abl.elf.lz4` | 1194380 |
| 2 | `xbl.elf.lz4` | 2752506 |
| 3 | `xbl_config.elf.lz4` | 23169 |
| 4 | `tz.mbn.lz4` | 829007 |
| 5 | `hyp.mbn.lz4` | 235374 |
| 6 | `devcfg.mbn.lz4` | 20979 |
| 7 | `aop.mbn.lz4` | 107425 |
| 8 | `bksecapp.mbn.lz4` | 52034 |
| 9 | `cmnlib.mbn.lz4` | 300079 |
| 10 | `cmnlib64.mbn.lz4` | 352759 |
| 11 | `keymaster64.mbn.lz4` | 143483 |
| 12 | `qupv3fw.elf.lz4` | 21261 |
| 13 | `sec.elf.lz4` | 3539 |
| 14 | `apdp.mbn.lz4` | 3262 |
| 15 | `msadp.mbn.lz4` | 3262 |
| 16 | `storsec.mbn.lz4` | 9518 |
| 17 | `vaultkeeper.mbn.lz4` | 875695 |
| 18 | `NON-HLOS.bin.lz4` | 41544433 |
| 19 | `dspso.bin.lz4` | 16088910 |
| 20 | `uefi_sec.mbn.lz4` | 71794 |
| 21 | `vbmeta.img.lz4` | 3339 |

Entry tokens (name:size): `abl.elf.lz4:1194380`, `xbl.elf.lz4:2752506`,
`xbl_config.elf.lz4:23169`, `tz.mbn.lz4:829007`, `hyp.mbn.lz4:235374`,
`devcfg.mbn.lz4:20979`, `aop.mbn.lz4:107425`, `bksecapp.mbn.lz4:52034`,
`cmnlib.mbn.lz4:300079`, `cmnlib64.mbn.lz4:352759`,
`keymaster64.mbn.lz4:143483`, `qupv3fw.elf.lz4:21261`,
`sec.elf.lz4:3539`, `apdp.mbn.lz4:3262`, `msadp.mbn.lz4:3262`,
`storsec.mbn.lz4:9518`, `vaultkeeper.mbn.lz4:875695`,
`NON-HLOS.bin.lz4:41544433`, `dspso.bin.lz4:16088910`,
`uefi_sec.mbn.lz4:71794`, `vbmeta.img.lz4:3339`.
Probe: `logs/phase-stockzip1-probe-bl.log` (`BL_TAR_COUNT=21`, rc0).
Note names-only: `NON-HLOS.bin.lz4`/`dspso.bin.lz4` are BL-tar inner
entries, not `CP_`-prefixed slot files; they do not satisfy the CP
slot file-present token below (exact-name rule).

## 3. AP tar entries (live 1–10 this lane; 11–12 recorded census)

Inner tar `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5`
streamed the same way. Live this lane: entries 1–10 headers reached,
entry 10 header at 16.13s, then rc124 at the 58s timeout while
skipping `super.img.lz4` member data in-stream (`logs/phase-stockzip1-probe-ap.log`,
`AP_TAR_LIVE_REACHED=10/12`) — full re-stream to entry 12 exceeds the
≤60s cap here (APENTRIES full pass took 75.707s uncapped). Entries
11–12 are carried recorded tokens from `APENTRIES-AUDIT.md`
(`ENTRIES_REACHED=12/12`, MATCH vs APVERIFY §3), not live re-streamed
this lane. All 12 classified `inner-entry`: no `BL_`/`AP_`/`CP_`/
`CSC_`/`HOME_CSC_` prefix, no `*.pit`, no `*.tar.md5` tar-entry name.
Plain `boot.img`: ABSENT (no exact name); `boot.img.lz4` entry 1.

| # | Tar entry name | Size bytes | Source |
|---:|---|---:|---|
| 1 | `boot.img.lz4` | 17972985 | live |
| 2 | `recovery.img.lz4` | 31707720 | live |
| 3 | `dtbo.img.lz4` | 870998 | live |
| 4 | `userdata.img.lz4` | 1568179110 | live |
| 5 | `persist.img.lz4` | 1651 | live |
| 6 | `misc.bin.lz4` | 2530 | live |
| 7 | `vbmeta.img.lz4` | 3339 | live |
| 8 | `vbmeta_samsung.img.lz4` | 2588 | live |
| 9 | `metadata.img.lz4` | 1287 | live |
| 10 | `super.img.lz4` | 4963065115 | live (header) |
| 11 | `meta-data` | 0 | recorded (APENTRIES) |
| 12 | `meta-data/fota.zip` | 785908564 | recorded (APENTRIES) |

Entry tokens (name:size): `boot.img.lz4:17972985`,
`recovery.img.lz4:31707720`, `dtbo.img.lz4:870998`,
`userdata.img.lz4:1568179110`, `persist.img.lz4:1651`,
`misc.bin.lz4:2530`, `vbmeta.img.lz4:3339`,
`vbmeta_samsung.img.lz4:2588`, `metadata.img.lz4:1287`,
`super.img.lz4:4963065115`, `meta-data:0`,
`meta-data/fota.zip:785908564`.

super/vbmeta tokens:

- `SUPER-PRESENT: YES` — `super.img.lz4:4963065115`, AP entry 10.
  No `super`-named entry in the BL tar (21 entries, §2).
- `VBMETA-PRESENT: YES` — `vbmeta.img.lz4:3339` AP entry 7 and BL
  entry 21; `vbmeta_samsung.img.lz4:2588` AP entry 8 only.

## 4. CP/CSC exact-name tokens and slot readiness

Exact names searched (top-level `~/Downloads/` listdir): `CP_*`,
`CSC_*`, `HOME_CSC_*` with `A715FXXSBDXB1` — count 0
(`DL_CP_CSC_DXB1_COUNT=0`). No `CP_`/`CSC_`/`HOME_CSC_` zip member
in BL/AP zips (§1) and no such tar-entry prefix inside either tar
(§2–§3). Tokens as found:

- `CP-PRESENT: NO` — no exact-build CP slot file on disk.
- `CSC-PRESENT: NO` — no exact-build CSC slot file on disk.
- `HOME_CSC-PRESENT: NO` — no exact-build HOME_CSC slot file on disk.

Slot-map readiness per slot (file-present only, map from WEBSTOCK1
`WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`: BL file→BL slot, AP
file→AP slot, CP file→CP slot, CSC/HOME_CSC file→CSC slot, CSC
erases / HOME_CSC keeps data):

| Slot | File present on disk? | Exact file |
|---|---|---|
| BL | YES | `BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip` (50958440 B) |
| AP | YES | `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip` (5853721210 B) |
| CP | NO | none found (`CP-PRESENT: NO`) |
| CSC | NO | none found (`CSC-PRESENT: NO`, `HOME_CSC-PRESENT: NO`) |

Verdict: 2 of 4 slots file-present (BL, AP). A 4-slot Odin load per
the SLOT-ORDER-PROVEN map still lacks CP and CSC/HOME_CSC files
from the same `A715FXXSBDXB1` firmware package — the file-inventory
gap already recorded in WEBSTOCK1 §4 and RELEASE22 G7, now verified
on disk by listdir/zip-namelist names, not docs alone.

## 5. Remaining gaps

- CP/CSC/HOME_CSC files: ABSENT on disk (§4). Needed from the same
  firmware package for a 4-slot load; slot order proven
  (`SLOT-ORDER-PROVEN`) ≠ files present ≠ flash GO.
- AP `.lz4` entries → Odin-only for full packaged restore: AP tar
  entries are `.lz4` (except `meta-data`); WEBSTOCK1 §3 records
  `NO-EVIDENCE` for Heimdall flashing the `.lz4` AP tar directly
  (Heimdall issue #502 maintainer: "You can't send the compressed file to the device").
  Heimdall route remains boot-only after
  external decompression (future lane, not claimed here); full AP
  restore consumes the packaged AP tar via Odin (Windows).
- AP tar entries 11–12 not live re-streamed this lane (≤60s cap,
  §3); a future uncapped lane or a ranged header probe would be
  needed to re-prove them live. Entries 1–10 live-reached here.
- No `*.pit` entry in BL or AP zip/tar (names only); PIT evidence
  form unchanged (device dump still required, RELEASE22 G3) — not
  claimed by this census.

## 6. Harness, seed, logs, cleanup

- `scripts/test-stockzip1.py` (stdlib only, `nice -n 10`, fast):
  asserts audit tokens (exact zip/inner names, sizes, every BL and
  AP entry name:size token, `BL_TAR_COUNT=21`, `AP_TAR_LIVE_REACHED=10/12`,
  `DL_CP_CSC_DXB1_COUNT=0`, `CP-PRESENT: NO`, `CSC-PRESENT: NO`,
  `SUPER-PRESENT: YES`, `VBMETA-PRESENT: YES`,
  `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`, recorded sha tokens) plus
  live checks: BL/AP zip stat sizes + `zipfile` namelist, BL tar
  names via `tarfile r|` streaming (~1s), `~/Downloads` CP/CSC scan.
  Tradeoff, explicit: harness asserts recorded AP census token for
  entries 11–12 and does not re-stream the AP tar on every run
  (>60s cap, §3); PASS proves audit tokens + live zip/BL/Downloads
  state intact, not live AP tar entries 11–12. Audit path override
  `STOCKZIP1_AUDIT=<path>` for seed test.
- Seed `--seed`: copies this audit to `tmp/phase-stockzip1/`, flips
  member token `super.img.lz4:4963065115` -> `super.img.lz4:4963065116`
  in the tmp copy, validates the copy → FAIL rc1 expected; scratch
  copy removed by harness. Production audit untouched.
- Logs: `logs/phase-stockzip1-probe-bl.log`,
  `logs/phase-stockzip1-probe-ap.log`,
  `logs/phase-stockzip1-harness.log`,
  `logs/phase-stockzip1-seed.log`,
  `logs/phase-stockzip1-postclean.log`.
- Scratch `tmp/phase-stockzip1/` removed at end, verified absent;
  harness re-run post-cleanup must PASS (postclean log).

Deliverables only: this audit (`STOCKZIP1-AUDIT.md`),
`scripts/test-stockzip1.py`, `logs/phase-stockzip1-*.log`.
