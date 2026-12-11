# WEBPIT1-AUDIT — published SM-A715F / Galaxy A71 PIT BOOT size (web search only)

Lane WEBPIT1. Report only: no device ops, no heimdall execution, no
flash, no builds, no emulation/QEMU. Method: `websearch` queries plus
`webfetch` of promising pages, plus one published PIT file parsed
locally in scratch with stdlib python (no execution of the artifact).

Local context read (short): `PITGATE1-AUDIT.md` (§1.2 step 8 table,
§2 decision table), `PITPARSE5-AUDIT.md` (exit-2
`BOOT-SIZE-NOT-FOUND`, no invented `parsed_int`),
`STOCK-READY.md` (AP tar has `boot.img.lz4` 17972985 bytes, plain
`boot.img` absent; gate: decompressed stock boot must be ≤ BOOT size).

## Verdict in one line

`NO-EVIDENCE` vs the `1564672` B threshold: one exact-device
(`SM-A715F`) published PIT file gives a BOOT block-count token
(`16384` blocks), but no fetched page states a blocks→bytes factor
for this PIT version, so no byte comparison against `1564672` is
provable without invented arithmetic. Size-GO for the 1564672 B
class stays UNKNOWN per `PITGATE1-AUDIT.md`; boot10 1533952 B
flashed rc0 ×2 proven-fit is unchanged.

## 1. Candidate sources

Trust classes per lane spec: device print-pit paste > firmware meta
> forum claim. "MISMATCH" = not SM-A715F; such sources never count
toward the verdict.

| # | Source (URL) | Date / device exactness | BOOT size token (unit verbatim) | Trust class |
|---|---|---|---|---|
| S1 | https://androiddatahost.com/fdt43 (file `SM-A715F_PIT.zip`, direct CDN link on page: https://cdn.androiddatahost.com/wp-content/uploads/SM-A715F_PIT.zip) | Page: "Uploaded on Thursday, 15 February 2024", Spain, CC0. Exact model by name (`SM-A715F_PIT.zip`); downloaded member `SM-A715F_PIT/A71_EUR_OPEN.pit` (10308 B) whose trailer strings read `A71NAXX_TEST`, `20230605162948`, `SM-A715F_EUR_XX_QKEY0`, `SRPSF18B010` | Page itself publishes NO partition size — its only size token is the zip size "approximately 2.26 KB" (file size, not BOOT). Parsed locally (scratch, stdlib struct): entry idx 20, fields `(0, 8, 21, 5, 1, 103435, 16384, 0, 0)`, names `BOOT` / `boot.img` — i.e. Block Count `16384` (blocks), BlockSizeOrOffset/Start Block `103435`, Device Type `8` | firmware meta (third-party file host; no Samsung provenance hash on page) |
| S2 | https://fatsquirrel.org/oldfartsalmanac/notes-on-rooting-samsung-galaxy-a-quantum-on-a-mac-with-heimdall/ | March 2, 2024 (2024-03-02). MISMATCH: Galaxy A Quantum = A71 5G Korea; page example firmware `AP_A716SKSU6FWH2_QB69542795_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar` → SM-A716S class, not SM-A715F | Device `heimdall print-pit --no-reboot` paste verbatim: `Partition Block Size/Offset: 14336`, `Partition Block Count: 10240`, `Partition Name: BOOT`, `Flash Filename: boot.img` | device print-pit paste (highest class) — excluded: wrong device |
| S3 | https://omarali.me/posts/galaxy-a71-linux-resurrection/ | 13 August 2026. MISMATCH: `Model: SM-A716B`, `Firmware: A716BXXS9FXA1`, CSC XSG (Galaxy A71 5G) | No BOOT numbers published. Page states Thor `printPit`/`dumpPit` worked on the device and the tar→PIT mapping `boot.img -> BOOT`; no block count or size token for BOOT anywhere in the article | device print-pit (narrated, no paste) — excluded: wrong device, no token |
| S4 | https://gsm-flash.com/samsung-galaxy-a71-pit-file-download-a715-a716/ | January 6, 2021. MISMATCH (lumped): models listed `A715F / A715W / A716B / A7160 / A716S / A716U / A716U1 / A716V` sharing one MediaFire rar | No BOOT size/count token on page; only generic prose that PIT files contain "Partition Name, Block Size, Block Count" | forum/file-host claim (mediafire aggregate) — excluded |
| S5 | https://www.givemerom.com/file/35513/samsung-sm-a715f-pit-file-www-givemerom-com-rar | Search snippet: "Added 05 Apr 2024", exact-model filename only. Page fetch returned HTTP 403 in this lane, so content unverified beyond snippet | No BOOT token verifiable; snippet size token is the rar container ("File size 1 MB"), not a partition size | file-host claim, unverified fetch — excluded |
| S6 | https://community.e.foundation/t/howto-install-magisk-with-heimdall/48048 | Published 2023-03-13; device for the quoted entry unspecified (generic example; a later commenter reports Galaxy S8). Page fetch returned empty in this lane; numbers taken from search snippet only | Snippet quotes the same generic entry: `Partition Block Size/Offset: 14336`, `Partition Block Count: 10240`, `Partition Name: BOOT` | forum claim, device unknown — excluded |

Search-only notes (no fetchable BOOT token): gsmhosting forum log
for SM-A715F ends `Set PIT file... Error` with no sizes; generic PIT
guides (technastic, droidviews) state the CSC tar contains the PIT
but publish no A715F numbers.

### S1 parse basis (why `16384` is a real token, not a guess)

- Format sourced in fetched pages this lane: Heimdall upstream
  `libpit/source/libpit.h` (https://raw.githubusercontent.com/Benjamin-Dobell/Heimdall/master/libpit/source/libpit.h)
  defines `kDataSize = 132`, `kHeaderDataSize = 28`,
  `kFileIdentifier = 0x12349876`, entry fields `binaryType,
  deviceType, identifier, attributes, updateAttributes,
  blockSizeOrOffset, blockCount, fileOffset, fileSize` + 3×32 B
  names, and comments `GetBlockSizeOrOffset`: "Different versions
  of Loke (secondary bootloaders) on different devices intepret
  this differently."
- Thor upstream `PitData.cs` (https://raw.githubusercontent.com/Samsung-Loki/Thor/main/TheAirBlow.Thor.Library/PIT/PitData.cs)
  reads the identical layout (magic, entry count, 8 B unknown,
  8 B project, reserved, then the same 9 int32 + 3×32 B fields);
  its `FieldMapper.cs` labels the 6th field "Start Block" for the
  new-version PIT (`IsNewVersion` when that field varies per
  entry) and "Block Count" for the 7th.
- S1 file checks against both: header magic bytes `76 98 34 12`
  (= 0x12349876 LE), entry count `74`, unknown `COM_TAR2`,
  project `SM7150`; 74 entries × 132 B from offset 28 parse
  cleanly, and offsets are monotonic-consistent (DTBO start
  `100875` + count `2560` = BOOT start `103435`; BOOT start
  `103435` + count `16384` = RECOVERY start `119819`).

### Factor check (the load-bearing negative)

No fetched page states a bytes-per-block factor for this PIT
version: Heimdall libpit prints/stores raw fields only (its
`kPaddedSizeMultiplicand = 4096` pads the PIT *file*, not
partitions — explicitly not a conversion factor); Thor
`PrintPIT.cs`/`FlashTar.cs`/`Odin.cs` likewise never multiply
Block Count by a block size. Per `PITGATE1-AUDIT.md` §1.1 the
parser performs no multiplication and `F = 1` only for byte-unit
entries, `F = <stated block size>` only when the entry itself
states it; here the entry states a Start Block (offset), so `F`
is unknown. `STOCK-READY.md`'s `boot.img.lz4` 17972985 bytes is a
compressed member size, not a partition size, and derives
nothing here.

## 2. Verdict vs 1564672 B threshold

- Exact-device (`SM-A715F`) sources with a BOOT token: S1 only —
  `16384` blocks (unit verbatim from the parsed PIT field label
  `Block Count` / Heimdall `Partition Block Count`). No exact-device
  source states BOOT size in bytes.
- `≥1564672` / `<1564672`: **not provable** — blocks→bytes factor
  unstated in every fetched page; converting with an assumed
  factor (512, 4096, or the PIT-file padding multiplicand) would
  be invented arithmetic, barred by the lane spec and by
  `PITPARSE5-AUDIT.md`'s no-invented-size contract
  (`BOOT-SIZE-NOT-FOUND`, exit 2, no `parsed_int`).
- Verdict token: `NO-EVIDENCE`. This does not contradict
  `PITGATE1-AUDIT.md`: the 1564672 B class remains oversize-class
  UNKNOWN until a stated-factor comparison exists; boot10
  1533952 B proven-fit (rc0 ×2) is unaffected.

## 3. Remaining device action (exact token)

One fresh same-session device capture on the SM-A715F in Download
mode, per `PITGATE1-AUDIT.md` §1.2 steps 5–8:

```text
heimdall print-pit > tmp/phase-flash-pit.txt
python3 scripts/pit-parse.py tmp/phase-flash-pit.txt
```

Record the raw BOOT entry with its unit verbatim and state `F`
next to `parsed_int` before any ≤ compare; if the raw entry
states no byte-unit or block-size factor, `F` stays unknown and
the flash remains STOP (`PIT-BOOT-OVERSIZE` for the 1564672 B
class). No heimdall was executed in this lane.

## 4. Queries, harness, cleanup

Websearch queries attempted: `SM-A715F PIT partition table BOOT
size`; `Galaxy A71 heimdall print-pit BOOT`; `A715F partition
layout blocks`; `site:xda-developers.com SM-A715F PIT partition`;
`site:github.com A715F PIT heimdall partition`; `site:samfw.com
A715F firmware PIT BOOT` (first three returned hits above; later
queries and all retries this lane hit tool HTTP 429, supplementary
`webfetch` used for GitHub raw/API source pages and the S1 CDN
file). Full query/fetch record:
`logs/phase-webpit1-sources.log`.

- Harness: `scripts/test-webpit1.py` (stdlib only) asserts audit
  tokens — `1564672`, `1533952`, verdict token `NO-EVIDENCE`,
  exact-device count token `16384`, verbatim S2 tokens
  `Partition Block Count: 10240` / `Partition Block Size/Offset: 14336`,
  mismatch tokens `SM-A716S` / `SM-A716B`, `BOOT-SIZE-NOT-FOUND`,
  and both §3 command literals. Scratch only
  `tmp/phase-webpit1/`, self-cleaned every exit.
- Seed `--seed`: copies this audit into `tmp/phase-webpit1/`,
  flips verdict token `NO-EVIDENCE` → `EVIDENCE-FOUND` in the
  copy, asserts FAIL rc1 expected; production audit untouched.
- Logs: `logs/phase-webpit1-harness.log` (PASS rc0),
  `logs/phase-webpit1-seed.log` (FAIL rc1 expected), post-cleanup
  reruns (`logs/phase-webpit1-harness-postclean.log`,
  `logs/phase-webpit1-seed-postclean.log`), and
  `logs/phase-webpit1-cleanup.log` (scratch absent).

Deliverables only: this audit (`WEBPIT1-AUDIT.md`),
`scripts/test-webpit1.py`, `logs/phase-webpit1-*.log`.
