# STOCKSESS1-AUDIT — stock-restore session sequence spec (static only)

Lane STOCKSESS1. Static consolidation only: NO Odin execution, NO
heimdall execution, NO device execution, NO downloads, NO builds, NO
EMULATION/QEMU. This is a numbered spec for a later USER+MAIN session;
nothing here flashes, clicks, or boots anything. Scratch only
`tmp/phase-stocksess1/` (seed copy, removed at end, verified absent).
Logs `logs/phase-stocksess1-*.log`. Harness `scripts/test-stocksess1.py`.

Sources read: `WEBSTOCK1-AUDIT.md` (`WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`
slot map §2, Heimdall `.lz4` `NO-EVIDENCE` §3, CP/CSC file gap §4),
`STOCKZIP1-AUDIT.md` (BL 50958440 B YES, AP 5853721210 B YES,
`CP-PRESENT: NO`, `CSC-PRESENT: NO`, 2/4, super/vbmeta tokens),
`STOCK-READY.md` (GUIDE42 L40 current, 42 lines, ≤BOOT gates at
L10/L37 preserved verbatim — those gates govern heimdall `--BOOT`
flashes, they are not Odin steps in this spec), sibling
`RELEASE24-AUDIT.md` PRESENT at read (G7 `STILL-BLOCKED`, STOCKZIP1
CP/CSC census counted once in RELEASE23 under G7, not re-counted) and
sibling `RELEASE25-AUDIT.md` PRESENT at read (G7 `STILL-BLOCKED`
carried, no new G7 census), `acpi/HANGSYNTH28-AUDIT.md` rollback words
(`CP/CSC user-supply-needed`, BL/AP file-present, CP/CSC
map-proven-but-files-ABSENT).

Current stop state, before any later session starts: readiness 2/4 —
BL/AP files here, CP/CSC files missing. Do not start a restore until
§0 is satisfied.

## Numbered sequence (0–5, for USER+MAIN later)

### 0. Preconditions — exact identity, files on disk, missing CP/CSC

- Model: `SM-A715F` only (`STOCK-READY.md` L4; L42 STOP wrong variant,
  `SM-A716*` must not be used).
- Exact package identity token: `A715FXXSBDXB1 / A715FXXSBDXB1`
  (PDA token repeated in the on-disk BL/AP filenames below).
- `BL-PRESENT: YES` — `BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip`, 50958440 B, in `~/Downloads/`.
- `AP-PRESENT: YES` — `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip`, 5853721210 B, in `~/Downloads/`.
- `CP-PRESENT: NO` and `CSC-PRESENT: NO` (`HOME_CSC-PRESENT: NO`,
  `DL_CP_CSC_DXB1_COUNT=0`): CP/CSC MISSING user-supply token —
  `CP/CSC user-supply-needed`. Same-package CP+CSC files needed
  (exact `A715FXXSBDXB1` build/region); token `need same-package CP+CSC files for 4-slot load` (`STOCK-READY.md` L40). STOP until supplied.

### 1. Slot map (verbatim per WEBSTOCK1, assignment only)

`WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN` — assignment map, not temporal
order: `No temporal slot order asserted.`

| File | Odin slot | Consequence token |
|---|---|---|
| BL file | BL→BL | — |
| AP file | AP→AP | — |
| CP file | CP→CP | — |
| CSC file | CSC/HOME_CSC→CSC | `CSC erases the phone, HOME_CSC keeps your data` (CSC wipes) |
| HOME_CSC file | CSC/HOME_CSC→CSC (same slot, alternative) | keeps data |

Verbatim S1 wording carried from WEBSTOCK1: "Load each file into its
slot" / "BL, AP and CP go into the slots with the same names. For the
CSC slot, pick one: CSC erases the phone, HOME_CSC keeps your data."
CSC-or-HOME_CSC choice is a user decision with wipe/keep consequence;
undecided → STOP (see §4).

### 2. File readiness table (per STOCKZIP1)

| Slot | Present? | Token / file |
|---|---|---|
| BL | YES | `BL-PRESENT: YES`, 50958440 B |
| AP | YES | `AP-PRESENT: YES`, 5853721210 B |
| CP | NO | `CP-PRESENT: NO` |
| CSC | NO | `CSC-PRESENT: NO`, `HOME_CSC-PRESENT: NO` |

`slot readiness 2/4` — 2 of 4 slots file-present (BL, AP).
Inner-entry notes (AP tar entries, not slot files):
`SUPER-PRESENT: YES` (`super.img.lz4:4963065115`, AP entry 10);
`VBMETA-PRESENT: YES` (`vbmeta.img.lz4:3339`, AP entry 7 and BL
entry 21).

### 3. Execution route — Odin on Windows only, no heimdall AP step

- Route token: Odin on Windows only (`Odin fact (Windows only …` in
  `STOCK-READY.md` L40; "full stock AP restore via Odin on Windows
  consuming the AP tar as packaged", L38).
- Heimdall `.lz4` unsupported: issue
  https://github.com/Benjamin-Dobell/Heimdall/issues/502 (#502),
  maintainer: "You can't send the compressed file to the device".
  `NO-EVIDENCE` for any heimdall route flashing the packaged `.lz4`
  AP tar; heimdall has no `--AP` token / AP slot.
- NO heimdall AP flash step in this stock session. (The heimdall
  boot-only pattern after external decompression is a different
  pattern, not a step of this Odin full-restore spec.)
- NO-EVIDENCE gaps, not invented here: no temporal Odin
  loading/click order in any source read (assignment map only); Odin
  internal `.lz4` mechanics UNKNOWN per `STOCK-READY.md` L38; no
  Samsung-official Odin slot guide found (WEBSTOCK1 §4). No Odin
  click-steps beyond the sources above are specified in this lane.

### 4. Abort branches

- CP/CSC absent → STOP — no partial flash. If `CP-PRESENT: NO` or
  `CSC-PRESENT: NO` still holds at session start, STOP; do not load
  a partial 2-slot restore.
- Version mismatch → STOP. Any file whose build/region/revision
  token differs from `A715FXXSBDXB1 / A715FXXSBDXB1`, or wrong model
  (`SM-A716*`, other variant), or BL-only/CSC-only substitute → STOP
  (`STOCK-READY.md` L42 wrong-variant STOP).
- CSC vs HOME_CSC undecided → STOP until the user picks one file for
  the CSC slot (§1 wipe/keep consequence).

### 5. Post-restore — stock boot check words only

Words only, for the later session: after a separately authorized
restore, observe and record whether stock boots, report the outcome
to MAIN, and stop. Rule: no Windows boot attempt in this stock session; any Windows
attempt belongs to a later, separate session. Detailed
post-restore check steps beyond this: `NO-EVIDENCE` in the sources
read — none invented here.

## 6. Harness, seed, logs, cleanup

- `scripts/test-stocksess1.py` (stdlib only, `nice -n 10`, fast):
  asserts audit tokens (`SLOT-ORDER-PROVEN` in
  `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN` form, `CP-PRESENT: NO` form
  as found in STOCKZIP1/STOCK-READY, full BL/AP zip names + sizes
  50958440/5853721210, slot-map and wipe/keep tokens, super/vbmeta
  tokens, Odin-on-Windows + #502 tokens, `CP/CSC user-supply-needed`,
  STOP branches) plus live checks: BL/AP zip stat sizes in
  `~/Downloads/`, Downloads CP/CSC DXB1 scan count 0, `STOCK-READY.md`
  42 lines with L40 CP/CSC + `slot readiness 2/4` tokens and L10/L37
  `≤ BOOT` gates, WEBSTOCK1 verdict token. Audit path override
  `STOCKSESS1_AUDIT=<path>` for the seed test.
- Seed `--seed`: copies this audit to `tmp/phase-stocksess1/`, flips
  token `CP-PRESENT: NO` → `CP-PRESENT: YES` (all occurrences) in the
  tmp copy, validates the copy → FAIL rc1 expected; scratch copy
  removed by the harness. Production audit untouched.
- Logs: `logs/phase-stocksess1-harness.log`,
  `logs/phase-stocksess1-seed.log`,
  `logs/phase-stocksess1-postclean.log`.
- Scratch `tmp/phase-stocksess1/` removed at end, verified absent;
  harness re-run post-cleanup must PASS (postclean log).

Deliverables only: this audit (`STOCKSESS1-AUDIT.md`),
`scripts/test-stocksess1.py`, `logs/phase-stocksess1-*.log`.
Execute NOTHING in this lane: no Odin, no heimdall, no device ops.
