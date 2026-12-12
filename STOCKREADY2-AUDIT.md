# STOCKREADY2-AUDIT — re-validation of STOCK-READY.md (static only)

Lane STOCKREADY2. Static re-validation only: NO doc edits to
`STOCK-READY.md`, NO device/download ops, NO Odin/heimdall execution,
NO builds, NO EMULATION/QEMU. Python reads only (`nice -n 10`, ≤60s):
text reads, `stat`, listdir names only (no hashing/reading big zips).
Scratch only `tmp/phase-stockready2/` (seed copy, removed, verified
absent). Logs `logs/phase-stockready2-*.log`. Harness
`scripts/test-stockready2.py`. Git read-only only.

## Verdict

RUNBOOK-CURRENT

STALE: 0

Live `STOCK-READY.md` is 42 lines (`42 lines`), GUIDE43 L40 supply
fold intact. L40 supply tokens, slot map, `≤ BOOT` gates, and
CP/CSC-absent/2-of-4 claims all match live sources and live
`~/Downloads/` stat/listdir this lane. No STALE token found — nothing
to quote verbatim as stale. Cross-checks: `STOCKSESS3-AUDIT.md`
verdict `SPEC-CURRENT` (also `STALE: 0` there), `WEBSTOCK2-AUDIT.md`
`WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND`, `STOCKZIP1-AUDIT.md` 2/4
with `CP-PRESENT: NO`, `WEBSTOCK1-AUDIT.md`
`WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`.

## Re-validation table

| # | Check | Live quote / evidence (verbatim) | Status |
|---|---|---|---|
| R1 | L40 supply tokens live? | `STOCK-READY.md:40` `Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates):` + `CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`, `CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`, `HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5` `named at source — user download same-package needed`; `WEBSTOCK2-AUDIT.md` `WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND` | CURRENT |
| R2 | Slot map BL/AP/CP/CSC live? | `STOCK-READY.md:40` `SLOT-ORDER-PROVEN assignment map, WEBSTOCK1` (L40 form as found); `WEBSTOCK1-AUDIT.md` `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`; map `BL file to BL slot, AP file to AP slot, CP file to CP slot, CSC/HOME_CSC file to CSC slot`; `CSC erases the phone, HOME_CSC keeps your data`; `No temporal slot order asserted`; head `Odin fact (Windows only` | CURRENT |
| R3 | `≤ BOOT` gates intact? | `STOCK-READY.md:10` `Gate: bisect img 1517568 B must be ≤ BOOT size else STOP — do not flash (same-session print-pit/pit-parse).` above `heimdall flash --BOOT out/Mu-a71-boot-bisect.img` (L11); `STOCK-READY.md:37` `Gate: decompressed stock boot.img size must be ≤ BOOT size else STOP — do not flash (after external decompression; same-session print-pit/pit-parse).` above `heimdall flash --BOOT out/stock-boot-DXB1.img` (L38) | CURRENT |
| R4 | CP/CSC still absent vs live Downloads? | `STOCK-READY.md:40` `CP-PRESENT: NO, CSC-PRESENT: NO, HOME_CSC-PRESENT: NO`; live `~/Downloads/` listdir this lane: `DL_CP_CSC_DXB1_COUNT=0` hits for `CP_*`/`CSC_*`/`HOME_CSC_*` containing `A715FXXSBDXB1`; matches `STOCKZIP1-AUDIT.md` `DL_CP_CSC_DXB1_COUNT=0` | CURRENT |
| R5 | BL/AP present claim vs live stat? | `STOCK-READY.md:40` `BL-PRESENT: YES, AP-PRESENT: YES`; live stat this lane: `BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip` 50958440 B, `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip` 5853721210 B (filenames+stat only, no zip reads) | CURRENT |
| R6 | Readiness + supply need retained? | `STOCK-READY.md:40` `slot readiness 2/4 — need same-package CP+CSC files for 4-slot load` + `user download same-package needed`; source-found ≠ files-on-disk, consistent with `STOCKSESS3-AUDIT.md` `SPEC-CURRENT` | CURRENT |
| R7 | Line cap / GUIDE43 fold shape? | Live 42 lines ≤42 (`42 lines`); L40 is in-place GUIDE43 fold (supply clause appended, retained tokens verbatim), no extra lines | CURRENT |

STALE list: none. `STALE: 0` — every checked token above is live
verbatim or by live stat/listdir; no contradictory live token found
in `STOCK-READY.md`, `STOCKSESS3-AUDIT.md`, `WEBSTOCK2-AUDIT.md`,
`STOCKZIP1-AUDIT.md`, or `WEBSTOCK1-AUDIT.md`. SLOT-ORDER-PROVEN token
form as found is recorded in R2 in both forms: L40
`SLOT-ORDER-PROVEN assignment map, WEBSTOCK1` and WEBSTOCK1 verdict
`WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`.

## Harness, seed, logs, cleanup

- `scripts/test-stockready2.py` (stdlib only, `nice -n 10`, fast):
  asserts audit tokens (`RUNBOOK-CURRENT` / `STALE: 0`,
  `SUPPLY-SOURCE-FOUND` form + `WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND`,
  exact CP/CSC/HOME_CSC `.tar.md5` tokens, SLOT-ORDER-PROVEN forms
  above, slot-map + wipe/keep + `No temporal slot order asserted`,
  `BL-PRESENT: YES` / `AP-PRESENT: YES` / `CP-PRESENT: NO` /
  `CSC-PRESENT: NO` / `HOME_CSC-PRESENT: NO` /
  `DL_CP_CSC_DXB1_COUNT=0` / `slot readiness 2/4`, both `≤ BOOT`
  gates + heimdall `--BOOT` lines, `SPEC-CURRENT`, `42 lines`,
  BL/AP zip names + sizes 50958440 / 5853721210) plus live checks:
  `STOCK-READY.md` 42 lines with L40 supply/slot/2-of-4 tokens and
  L10/L37 `≤ BOOT` gates, WEBSTOCK1/WEBSTOCK2/STOCKZIP1/STOCKSESS3
  live tokens, `~/Downloads/` BL/AP stat sizes + CP/CSC DXB1
  filename scan count 0. Audit path override
  `STOCKREADY2_AUDIT=<path>` for the seed test.
- Seed `--seed`: copies this audit to `tmp/phase-stockready2/`, flips
  token `SUPPLY-SOURCE-FOUND` → `SUPPLY-SOURCE-NOT-FOUND` (all
  occurrences) in the tmp copy, validates the copy → FAIL rc1
  expected; scratch copy removed by the harness. Production audit
  untouched.
- Logs: `logs/phase-stockready2-harness.log`,
  `logs/phase-stockready2-seed.log`,
  `logs/phase-stockready2-postclean.log`,
  `logs/phase-stockready2-cleanup.log`.
- Scratch `tmp/phase-stockready2/` removed at end, verified absent;
  harness re-run post-cleanup must PASS (postclean log).

Deliverables only: this audit (`STOCKREADY2-AUDIT.md`),
`scripts/test-stockready2.py`, `logs/phase-stockready2-*.log`.
No edits to `STOCK-READY.md` in this lane.
