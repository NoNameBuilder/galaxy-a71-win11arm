# STOCKREADY4-AUDIT — re-validation of STOCK-READY.md (static only)

Lane STOCKREADY4. Static re-validation only: NO doc edits to
`STOCK-READY.md`, NO device/download ops, NO builds, NO
EMULATION/QEMU ever. Python reads only (`nice -n 10`, ≤60s): text
reads, `stat`, listdir filenames only (no zip/tar reads, no hashing).
Scratch only `tmp/phase-stockready4/` (seed copy, removed, verified
absent). Logs `logs/phase-stockready4-*.log`. Harness
`scripts/test-stockready4.py`. Git read-only only. This file
supersedes a prior same-name STOCKREADY4 audit at this path
(LZ4WEB-applied to `STOCK-READY.md` L38; that wording remains live
in L38 and is not re-litigated here).

## Verdict

RUNBOOK-CURRENT

STALE: 0

Live `STOCK-READY.md` is 42 lines (`42 lines`), GUIDE43 L40 supply
fold intact. L40 supply tokens, slot map, `≤ BOOT` gates, and
CP/CSC-absent/2-of-4 claims all match live sources and live
`~/Downloads/` stat/listdir this lane. No STALE token found — nothing
to quote verbatim as stale. Cross-checks: `STOCKREADY3-AUDIT.md`
verdict `RUNBOOK-CURRENT` (also `STALE: 0` there),
`STOCKSESS4-AUDIT.md` verdict `SPEC-CURRENT` at HEAD `79b8ffe`
(also `STALE: 0` there; current HEAD `81c8971`, and
`git diff 79b8ffe HEAD` on `STOCK-READY.md` / `WEBSTOCK1-AUDIT.md` /
`WEBSTOCK2-AUDIT.md` / `STOCKZIP1-AUDIT.md` is empty),
`WEBSTOCK2-AUDIT.md` `WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND`,
`STOCKZIP1-AUDIT.md` 2/4 with `CP-PRESENT: NO`,
`WEBSTOCK1-AUDIT.md` `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`.

## Re-validation table

| # | Check | Live quote / evidence (verbatim) | Status |
|---|---|---|---|
| R1 | L40 supply tokens live? | `STOCK-READY.md:40` `Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates):` + `CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`, `CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`, `HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5` `named at source — user download same-package needed`; `WEBSTOCK2-AUDIT.md:19` `WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND` | CURRENT |
| R2 | Slot map BL/AP/CP/CSC live? | `STOCK-READY.md:40` `SLOT-ORDER-PROVEN assignment map, WEBSTOCK1` (SLOT-ORDER-PROVEN token form as found); `WEBSTOCK1-AUDIT.md:10` `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`; map `BL file to BL slot, AP file to AP slot, CP file to CP slot, CSC/HOME_CSC file to CSC slot`; `CSC erases the phone, HOME_CSC keeps your data`; `No temporal slot order asserted`; head `Odin fact (Windows only` | CURRENT |
| R3 | `≤ BOOT` gates intact? | `STOCK-READY.md:10` `Gate: bisect img 1517568 B must be ≤ BOOT size else STOP — do not flash (same-session print-pit/pit-parse).` above `heimdall flash --BOOT out/Mu-a71-boot-bisect.img` (L11); `STOCK-READY.md:37` `Gate: decompressed stock boot.img size must be ≤ BOOT size else STOP — do not flash (after external decompression; same-session print-pit/pit-parse).` above `heimdall flash --BOOT out/stock-boot-DXB1.img` (L38) | CURRENT |
| R4 | CP/CSC still absent vs live Downloads? | `STOCK-READY.md:40` `CP-PRESENT: NO, CSC-PRESENT: NO, HOME_CSC-PRESENT: NO`; live `~/Downloads/` listdir filenames only this lane: `DL_CP_CSC_DXB1_COUNT=0` hits for `CP_*`/`CSC_*`/`HOME_CSC_*` containing `A715FXXSBDXB1`; matches `STOCKZIP1-AUDIT.md` `DL_CP_CSC_DXB1_COUNT=0` | CURRENT |
| R5 | BL/AP present claim vs live stat? | `STOCK-READY.md:40` `BL-PRESENT: YES, AP-PRESENT: YES`; live stat this lane: `BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip` 50958440 B, `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip` 5853721210 B (filenames+stat only, no zip reads) | CURRENT |
| R6 | Readiness + supply need retained? | `STOCK-READY.md:40` `slot readiness 2/4 — need same-package CP+CSC files for 4-slot load` + `user download same-package needed`; source-found ≠ files-on-disk, consistent with `STOCKSESS4-AUDIT.md` `SPEC-CURRENT` at `79b8ffe` | CURRENT |
| R7 | Line cap / GUIDE43 fold shape? | Live 42 lines ≤42 (`42 lines`); L40 is in-place GUIDE43 fold (supply clause appended, retained tokens verbatim), no extra lines | CURRENT |
| R8 | Cross-checks live? | `STOCKREADY3-AUDIT.md` `RUNBOOK-CURRENT` + `STALE: 0`; `STOCKSESS4-AUDIT.md` `SPEC-CURRENT` + `STALE: 0` + `79b8ffe`; `STOCKZIP1-AUDIT.md` `CP-PRESENT: NO` + `DL_CP_CSC_DXB1_COUNT=0` + `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`; current HEAD `81c8971` | CURRENT |

STALE list: none. `STALE: 0` — every checked token above is live
verbatim or by live stat/listdir; no contradictory live token found
in `STOCK-READY.md`, `STOCKREADY3-AUDIT.md`, `STOCKSESS4-AUDIT.md`,
`WEBSTOCK2-AUDIT.md`, `STOCKZIP1-AUDIT.md`, or `WEBSTOCK1-AUDIT.md`.
SUPPLY-SOURCE-FOUND token form as found is the L40 form
`Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates)`.
SLOT-ORDER-PROVEN token forms as found are recorded in R2 in both
forms: L40 `SLOT-ORDER-PROVEN assignment map, WEBSTOCK1` and
WEBSTOCK1 verdict `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`.

Scope note: inner zip-member sizes and AP-tar census tokens in
`STOCK-READY.md` (L19, L39) were not re-read this lane (filenames/stat
only per caps); they are carried via `STOCKZIP1-AUDIT.md` tokens in
R4/R8, not live-proven here.

## Harness, seed, logs, cleanup

- `scripts/test-stockready4.py` (stdlib only, `nice -n 10`, fast):
  asserts audit tokens (`RUNBOOK-CURRENT` / `STALE: 0`,
  `SUPPLY-SOURCE-FOUND` form + `WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND`,
  exact CP/CSC/HOME_CSC `.tar.md5` tokens, SLOT-ORDER-PROVEN forms
  above, slot-map + wipe/keep + `No temporal slot order asserted`,
  `BL-PRESENT: YES` / `AP-PRESENT: YES` / `CP-PRESENT: NO` /
  `CSC-PRESENT: NO` / `HOME_CSC-PRESENT: NO` /
  `DL_CP_CSC_DXB1_COUNT=0` / `slot readiness 2/4`, both `≤ BOOT`
  gates + heimdall `--BOOT` lines, `SPEC-CURRENT`, `79b8ffe`,
  `81c8971`, `42 lines`, BL/AP zip names + sizes 50958440 /
  5853721210) plus live checks: `STOCK-READY.md` 42 lines with L40
  supply/slot/2-of-4 tokens and L10/L37 `≤ BOOT` gates,
  WEBSTOCK1/WEBSTOCK2/STOCKZIP1/STOCKSESS4/STOCKREADY3 live tokens,
  `~/Downloads/` BL/AP stat sizes + CP/CSC DXB1 filename scan
  count 0. Audit path override `STOCKREADY4_AUDIT=<path>` for the
  seed test.
- Seed `--seed`: copies this audit to `tmp/phase-stockready4/`, flips
  token `SUPPLY-SOURCE-FOUND` → `SUPPLY-SOURCE-NOT-FOUND` (all
  occurrences) in the tmp copy, validates the copy → FAIL rc1
  expected; scratch copy removed by the harness. Production audit
  untouched.
- Logs: `logs/phase-stockready4-harness.log`,
  `logs/phase-stockready4-seed.log`,
  `logs/phase-stockready4-postclean.log`,
  `logs/phase-stockready4-cleanup.log`.
- Scratch `tmp/phase-stockready4/` removed at end, verified absent;
  harness re-run post-cleanup must PASS (postclean log).

Deliverables only: this audit (`STOCKREADY4-AUDIT.md`),
`scripts/test-stockready4.py`, `logs/phase-stockready4-*.log`.
No edits to `STOCK-READY.md` in this lane.
