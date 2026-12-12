# GUIDE42-AUDIT — STOCKZIP1 verdict folded into STOCK-READY.md

Lane GUIDE42. Minimal apply only: NO emulation/QEMU, NO builds, NO
Odin/heimdall execution, NO downloads. Python harness only
(`nice -n 10`, ≤60 s). Only edited doc: `STOCK-READY.md`.
Logs: `logs/phase-guide42-*.log`. Harness: `scripts/test-guide42.py`.
Scratch only `tmp/phase-guide42/` (seed copy, self-cleaned).

## Anchor / cap check

`scripts/test-stockready.py` asserts `<=42` lines. Pre-edit file was
42 lines, so no pure addition: L40 replaced in place (1 line → 1 line,
42 lines post-edit, cap OK; scoped `git diff --stat -- STOCK-READY.md`:
1 insertion / 1 deletion).

GUIDE31 ≤BOOT gates preserved verbatim (anchor quote, untouched):
- L10: `Gate: bisect img 1517568 B must be ≤ BOOT size else STOP — do not flash (same-session print-pit/pit-parse).` (flash L11)
- L37: `Gate: decompressed stock boot.img size must be ≤ BOOT size else STOP — do not flash (after external decompression; same-session print-pit/pit-parse).` (flash L38)

No gate changes, no line-count change.

Source: `STOCKZIP1-AUDIT.md` — BL zip 50958440 B, 21 tar entries,
`BL-PRESENT: YES`; AP zip 5853721210 B (`AP-PRESENT: YES`, tar entries
1–10 live, 11–12 recorded census); `CP-PRESENT: NO`,
`CSC-PRESENT: NO`, `HOME_CSC-PRESENT: NO` (no same-package exact-build
files on disk, slot readiness 2/4); `SUPER-PRESENT: YES`
(`super.img.lz4`, AP entry 10) and `VBMETA-PRESENT: YES`
(`vbmeta.img.lz4`, AP 7 / BL 21) — super/vbmeta already cited at
L39, L40 fold covers CP/CSC absence + 2/4 only.

## Before / after (L40 only)

Before:
```text
Odin fact (Windows only, SLOT-ORDER-PROVEN assignment map, WEBSTOCK1): load each file to slot matching its filename prefix — BL file to BL slot, AP file to AP slot, CP file to CP slot, CSC/HOME_CSC file to CSC slot — exact-variant files only, then use Odin's flash control. CSC erases the phone, HOME_CSC keeps your data. No temporal slot order asserted.
```

After:
```text
Odin fact (Windows only, SLOT-ORDER-PROVEN assignment map, WEBSTOCK1): load each file to slot matching its filename prefix — BL file to BL slot, AP file to AP slot, CP file to CP slot, CSC/HOME_CSC file to CSC slot — exact-variant files only, then use Odin's flash control. CSC erases the phone, HOME_CSC keeps your data. On disk now: BL-PRESENT: YES, AP-PRESENT: YES, CP-PRESENT: NO, CSC-PRESENT: NO, HOME_CSC-PRESENT: NO, slot readiness 2/4 — need same-package CP+CSC files for 4-slot load. No temporal slot order asserted.
```

Retained verbatim: `SLOT-ORDER-PROVEN` assignment map, all four
slot tokens, `CSC erases the phone, HOME_CSC keeps your data`,
`Odin fact (Windows only`, `No temporal slot order asserted`.
Added: CP/CSC absent-on-disk tokens in STOCKZIP1 form
(`CP-PRESENT: NO` etc. as written), `slot readiness 2/4`,
`need same-package CP+CSC files for 4-slot load`.

## Harness results (verbatim rc)

Old (post-edit):
- `scripts/test-stockready.py` → rc0 PASS, 42 lines ≤42
  (`logs/phase-guide42-stockready.log`).
- `scripts/test-safety1.py` → rc0 PASS, 0 failures / 43 checks
  (`logs/phase-guide42-safety1.log`). In-place L40 replace kept
  STOCK-READY token-line census (7) unchanged. NOT edited.
- `scripts/test-stockzip1.py` → rc0 PASS
  (`logs/phase-guide42-stockzip1.log`).
- `scripts/test-guide41.py` → rc0 PASS, 19 checks
  (`logs/phase-guide42-guide41.log`).

New:
- `scripts/test-guide42.py` → rc0 PASS, 26 checks
  (`logs/phase-guide42-guide42.log`): retained slot map,
  `CP-PRESENT: NO` / `CSC-PRESENT: NO` / `HOME_CSC-PRESENT: NO`
  as written, `slot readiness 2/4`, same-package need, heimdall
  lz4/`#502`, both ≤BOOT gates above flash lines, lines ≤42.
- `scripts/test-guide42.py --seed` → rc1 FAIL expected
  (`logs/phase-guide42-seed.log`): tmp copy flips
  `CP-PRESENT: NO`→`CP-PRESENT: YES`, 1 failure / 27 checks,
  production doc untouched.
- Post-cleanup reruns: `logs/phase-guide42-harness-postclean.log`
  (rc0, 26 checks), `logs/phase-guide42-seed-postclean.log`
  (rc1 expected, 27 checks).

## Cleanup

Scratch `tmp/phase-guide42/` self-cleaned by harness every exit;
verified absent (`logs/phase-guide42-cleanup.log`, `SCRATCH_ABSENT_OK`).
Deliverables only: edited `STOCK-READY.md`, this audit,
`scripts/test-guide42.py`, `logs/phase-guide42-*.log`.
