# GUIDE43-AUDIT — WEBSTOCK2 supply verdict folded into STOCK-READY.md

Lane GUIDE43. Minimal apply only: NO emulation/QEMU, NO builds, NO
Odin/heimdall execution, NO downloads. Python harness only
(`nice -n 10`, ≤60 s). Only edited doc: `STOCK-READY.md`.
Logs: `logs/phase-guide43-*.log`. Harness: `scripts/test-guide43.py`.
Scratch only `tmp/phase-guide43/` (seed copy, self-cleaned).

## Anchor / cap check

`scripts/test-stockready.py` asserts `<=42` lines. Pre-edit file was
42 lines, so no pure addition: L40 replaced in place (1 line → 1 line,
42 lines post-edit, cap OK; scoped `git diff --stat -- STOCK-READY.md`:
1 insertion / 1 deletion).

GUIDE31 ≤BOOT gates preserved verbatim (anchor quote, untouched):
- L10: `Gate: bisect img 1517568 B must be ≤ BOOT size else STOP — do not flash (same-session print-pit/pit-parse).` (flash L11)
- L37: `Gate: decompressed stock boot.img size must be ≤ BOOT size else STOP — do not flash (after external decompression; same-session print-pit/pit-parse).` (flash L38)

No gate changes, no line-count change.

Source: `WEBSTOCK2-AUDIT.md` — `WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND`
(exactly once, at top). S1+S2 Samfrew fetched in full
(`strong-exact-secondary`) name same-version (`A715FXXSBDXB1`) CP, CSC
and HOME_CSC files for `SM-A715F`, BL/AP byte-matching the on-disk
STOCKZIP1 package; S3 Samfw snippet-only (fetch 403) corroborates the
`.zip` forms/sizes. Exact full filenames quoted in L40 are the S2
`.tar.md5` forms verbatim (WEBSTOCK2 §1): `CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`,
`CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`,
`HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`.
No file was downloaded in WEBSTOCK2 or this lane.

## Before / after (L40 only)

Before:
```text
Odin fact (Windows only, SLOT-ORDER-PROVEN assignment map, WEBSTOCK1): load each file to slot matching its filename prefix — BL file to BL slot, AP file to AP slot, CP file to CP slot, CSC/HOME_CSC file to CSC slot — exact-variant files only, then use Odin's flash control. CSC erases the phone, HOME_CSC keeps your data. On disk now: BL-PRESENT: YES, AP-PRESENT: YES, CP-PRESENT: NO, CSC-PRESENT: NO, HOME_CSC-PRESENT: NO, slot readiness 2/4 — need same-package CP+CSC files for 4-slot load. No temporal slot order asserted.
```

After:
```text
Odin fact (Windows only, SLOT-ORDER-PROVEN assignment map, WEBSTOCK1): load each file to slot matching its filename prefix — BL file to BL slot, AP file to AP slot, CP file to CP slot, CSC/HOME_CSC file to CSC slot — exact-variant files only, then use Odin's flash control. CSC erases the phone, HOME_CSC keeps your data. On disk now: BL-PRESENT: YES, AP-PRESENT: YES, CP-PRESENT: NO, CSC-PRESENT: NO, HOME_CSC-PRESENT: NO, slot readiness 2/4 — need same-package CP+CSC files for 4-slot load. Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates): same-package `CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`, `CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`, `HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5` named at source — user download same-package needed. No temporal slot order asserted.
```

Retained verbatim: `SLOT-ORDER-PROVEN` assignment map, all four
slot tokens, `CSC erases the phone, HOME_CSC keeps your data`,
`Odin fact (Windows only`, `BL-PRESENT: YES` / `AP-PRESENT: YES`,
`CP-PRESENT: NO` / `CSC-PRESENT: NO` / `HOME_CSC-PRESENT: NO`
(files still NOT on disk), `slot readiness 2/4`,
`need same-package CP+CSC files for 4-slot load`,
`No temporal slot order asserted`.
Added: supply-source token as written — `SUPPLY-SOURCE-FOUND`
(WEBSTOCK2, Samfrew fetched + Samfw corroborates), the three exact
S2 `.tar.md5` CP/CSC/HOME_CSC filenames above named at source, and
`user download same-package needed`.

## Harness results (verbatim rc)

Old (post-edit):
- `scripts/test-stockready.py` → rc0 PASS, 42 lines ≤42
  (`logs/phase-guide43-stockready.log`).
- `scripts/test-safety1.py` → rc0 PASS, 0 failures / 43 checks
  (`logs/phase-guide43-safety1.log`). In-place L40 replace kept
  STOCK-READY token-line census (7) unchanged. NOT edited.
- `scripts/test-webstock2.py` → rc0 PASS
  (`logs/phase-guide43-webstock2.log`).
- `scripts/test-guide42.py` → rc0 PASS, 0 failures / 26 checks
  (`logs/phase-guide43-guide42.log`). The GUIDE42 L40 verbatim token
  `need same-package CP+CSC files for 4-slot load` was retained, so
  its token did not stale; guide42 harness NOT edited.

New:
- `scripts/test-guide43.py` → rc0 PASS, 32 checks
  (`logs/phase-guide43-guide43.log`): `SUPPLY-SOURCE-FOUND` + exact
  CP token as written (all three S2 filenames), Samfrew/Samfw token,
  retained slot map, `slot readiness 2/4`, `CP-PRESENT: NO` /
  `CSC-PRESENT: NO` / `HOME_CSC-PRESENT: NO` as written, both ≤BOOT
  gates above flash lines, lines ≤42.
- `scripts/test-guide43.py --seed` → rc1 FAIL expected
  (`logs/phase-guide43-seed.log`): tmp copy flips
  `SUPPLY-SOURCE-FOUND`→`SUPPLY-SOURCE-NOT-FOUND`, 1 failure / 33 checks,
  production doc untouched.
- Post-cleanup reruns: `logs/phase-guide43-harness-postclean.log`
  (rc0, 32 checks), `logs/phase-guide43-seed-postclean.log`
  (rc1 expected, 33 checks).

## Cleanup

Scratch `tmp/phase-guide43/` self-cleaned by harness every exit;
verified absent (`logs/phase-guide43-cleanup.log`, `SCRATCH_ABSENT_OK`).
Deliverables only: edited `STOCK-READY.md`, this audit,
`scripts/test-guide43.py`, `logs/phase-guide43-*.log`.
