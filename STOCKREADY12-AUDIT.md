# STOCKREADY12-AUDIT — re-validation of STOCK-READY.md (static only)

Lane STOCKREADY12. Static re-validation only: NO doc edits to
`STOCK-READY.md`, NO device/download ops, NO builds, NO
EMULATION/QEMU ever. Python reads only (`nice -n 10`, ≤60s): text
reads, `stat`, listdir filenames only (no zip/tar reads, no hashing
of Downloads files).
Scratch only `tmp/phase-stockready12/` (seed copy, removed, verified
absent). Logs `logs/phase-stockready12-*.log`. Harness
`scripts/test-stockready12.py`. Git read-only only.

## Verdict

RUNBOOK-CURRENT

STALE: 0

Live `STOCK-READY.md` is 42 lines (`42 lines`), GUIDE43 L40 supply
fold intact. L40 supply tokens, slot map, `≤ BOOT` gates, and
CP/CSC-absent/2-of-4 claims all match live sources and live
`~/Downloads/` stat/listdir filenames only this lane. No STALE token
found — nothing to quote verbatim as stale. Cross-checks:
`STOCKREADY11-AUDIT.md` verdict `RUNBOOK-CURRENT` @`d608253`
(full `d6082534691f6b80a3ef6f6f07087d28ff6b56cb`, also `STALE: 0`
there),
`STOCKSESS12-AUDIT.md` verdict `SPEC-CURRENT` @`d608253`
(full `d6082534691f6b80a3ef6f6f07087d28ff6b56cb`, also `STALE: 0`
there),
`PHONEREADY13-AUDIT.md` verdict `RUNBOOK-CURRENT`
(HEAD cited there `43107844183c2db253e5dc80dbba13461bbedc7f`,
short `4310784`),
`WEBSTOCK2-AUDIT.md` `WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND`,
`STOCKZIP1-AUDIT.md` 2/4 with `CP-PRESENT: NO`,
`WEBSTOCK1-AUDIT.md` `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`.
Current HEAD `43107844183c2db253e5dc80dbba13461bbedc7f`
(short `4310784`); `git diff d608253 HEAD`,
`git diff 833de04 HEAD`, `git diff e2f0f37 HEAD` on
`STOCK-READY.md` are empty (live log). Prior heads retained:
`43107844183c2db253e5dc80dbba13461bbedc7f` / `4310784`,
`d6082534691f6b80a3ef6f6f07087d28ff6b56cb` / `d608253`,
`833de04f4028ba68b1c5e0a9177dd7489f63cb5b` / `833de04`,
`e2f0f378e48cb02227fdeff5a667e41b9a825358` / `e2f0f37`.

## Re-validation table

| # | Check | Live quote / evidence (verbatim) | Status |
|---|---|---|---|
| R1 | L40 supply tokens live? | `STOCK-READY.md:40` `Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates):` + `CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`, `CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`, `HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5` `named at source — user download same-package needed`; `WEBSTOCK2-AUDIT.md` `WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND` | CURRENT |
| R2 | Slot map BL/AP/CP/CSC live? | `STOCK-READY.md:40` `SLOT-ORDER-PROVEN assignment map, WEBSTOCK1` (SLOT-ORDER-PROVEN token form as found); `WEBSTOCK1-AUDIT.md` `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`; map `BL file to BL slot, AP file to AP slot, CP file to CP slot, CSC/HOME_CSC file to CSC slot`; `CSC erases the phone, HOME_CSC keeps your data`; `No temporal slot order asserted`; head `Odin fact (Windows only` | CURRENT |
| R3 | `≤ BOOT` gates intact? | `STOCK-READY.md:10` `Gate: bisect img 1517568 B must be ≤ BOOT size else STOP — do not flash (same-session print-pit/pit-parse).` above `heimdall flash --BOOT out/Mu-a71-boot-bisect.img` (L11); `STOCK-READY.md:37` `Gate: decompressed stock boot.img size must be ≤ BOOT size else STOP — do not flash (after external decompression; same-session print-pit/pit-parse).` above `heimdall flash --BOOT out/stock-boot-DXB1.img` (L38) | CURRENT |
| R4 | CP/CSC still absent vs live Downloads? | `STOCK-READY.md:40` `CP-PRESENT: NO, CSC-PRESENT: NO, HOME_CSC-PRESENT: NO`; live `~/Downloads/` listdir filenames only this lane: `DL_CP_CSC_DXB1_COUNT=0` hits for `CP_*`/`CSC_*`/`HOME_CSC_*` containing `A715FXXSBDXB1`, and broader `DL_CP_CSC_ANY_COUNT=0`; matches `STOCKZIP1-AUDIT.md` `DL_CP_CSC_DXB1_COUNT=0` | CURRENT |
| R5 | BL/AP present claim vs live stat? | `STOCK-READY.md:40` `BL-PRESENT: YES, AP-PRESENT: YES`; live stat this lane: `BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip` 50958440 B, `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip` 5853721210 B (filenames+stat only, no zip reads) | CURRENT |
| R6 | Readiness + supply need retained? | `STOCK-READY.md:40` `slot readiness 2/4 — need same-package CP+CSC files for 4-slot load` + `user download same-package needed`; source-found ≠ files-on-disk, consistent with `STOCKSESS12-AUDIT.md` `SPEC-CURRENT` @`d608253` | CURRENT |
| R7 | Line cap / GUIDE43 fold shape? | Live 42 lines ≤42 (`42 lines`); L40 is in-place GUIDE43 fold (supply clause appended, retained tokens verbatim), no extra lines; sha256 live recorded in log only | CURRENT |
| R8 | Cross-checks live? | `STOCKREADY11-AUDIT.md` `RUNBOOK-CURRENT` + `STALE: 0` + `d6082534691f6b80a3ef6f6f07087d28ff6b56cb` + `d608253`; `STOCKSESS12-AUDIT.md` `SPEC-CURRENT` + `STALE: 0` + `d6082534691f6b80a3ef6f6f07087d28ff6b56cb` + `d608253`; `PHONEREADY13-AUDIT.md` `RUNBOOK-CURRENT` + `SUPPLY-SOURCE-FOUND` + `43107844183c2db253e5dc80dbba13461bbedc7f` + `4310784` (PHONE-READY supply tokens live there, not a STOCK-READY claim); `STOCKZIP1-AUDIT.md` `CP-PRESENT: NO` + `DL_CP_CSC_DXB1_COUNT=0` + `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`; current HEAD `43107844183c2db253e5dc80dbba13461bbedc7f` short `4310784` (prior `d608253`, `833de04`, `e2f0f37` diffs on `STOCK-READY.md` empty) | CURRENT |

STALE list: none. `STALE: 0` — every checked token above is live
verbatim or by live stat/listdir; no contradictory live token found
in `STOCK-READY.md`, `STOCKREADY11-AUDIT.md`, `STOCKSESS12-AUDIT.md`,
`PHONEREADY13-AUDIT.md`, `WEBSTOCK2-AUDIT.md`, `STOCKZIP1-AUDIT.md`,
or `WEBSTOCK1-AUDIT.md`.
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

- `scripts/test-stockready12.py` (stdlib only, `nice -n 10`, fast):
  asserts audit tokens (`RUNBOOK-CURRENT` / `STALE: 0`,
  `SUPPLY-SOURCE-FOUND` form + `WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND`,
  exact CP/CSC/HOME_CSC `.tar.md5` tokens, SLOT-ORDER-PROVEN forms
  above, slot-map + wipe/keep + `No temporal slot order asserted`,
  `BL-PRESENT: YES` / `AP-PRESENT: YES` / `CP-PRESENT: NO` /
  `CSC-PRESENT: NO` / `HOME_CSC-PRESENT: NO` /
  `DL_CP_CSC_DXB1_COUNT=0` / `DL_CP_CSC_ANY_COUNT=0` /
  `slot readiness 2/4`, both `≤ BOOT` gates + heimdall `--BOOT`
  lines, `SPEC-CURRENT`,
  `d6082534691f6b80a3ef6f6f07087d28ff6b56cb` / `d608253`,
  `833de04f4028ba68b1c5e0a9177dd7489f63cb5b` / `833de04`,
  `e2f0f378e48cb02227fdeff5a667e41b9a825358` / `e2f0f37`,
  `43107844183c2db253e5dc80dbba13461bbedc7f` / `4310784`,
  `42 lines`, BL/AP zip names + sizes 50958440 / 5853721210) plus
  live checks: `STOCK-READY.md` 42 lines with L40 supply/slot/2-of-4
  tokens and L10/L37 `≤ BOOT` gates,
  WEBSTOCK1/WEBSTOCK2/STOCKZIP1/STOCKSESS12/STOCKREADY11/PHONEREADY13
  live tokens, `~/Downloads/` BL/AP stat sizes + CP/CSC filename
  scans count 0 (DXB1 and any-prefix). Audit path override
  `STOCKREADY12_AUDIT=<path>` for the seed test.
- Seed `--seed`: copies this audit to `tmp/phase-stockready12/`, flips
  token `SUPPLY-SOURCE-FOUND` → `SUPPLY-SOURCE-NOT-FOUND` (all
  occurrences) in the tmp copy, validates the copy → FAIL rc1
  expected; scratch copy removed by the harness. Production audit
  untouched.
- Logs: `logs/phase-stockready12-live.log`,
  `logs/phase-stockready12-harness.log`,
  `logs/phase-stockready12-seed.log`,
  `logs/phase-stockready12-postclean.log`,
  `logs/phase-stockready12-cleanup.log`.
- Scratch `tmp/phase-stockready12/` removed at end, verified absent;
  harness re-run post-cleanup must PASS (postclean log).

Deliverables only: this audit (`STOCKREADY12-AUDIT.md`),
`scripts/test-stockready12.py`, `logs/phase-stockready12-*.log`.
No edits to `STOCK-READY.md` in this lane.
