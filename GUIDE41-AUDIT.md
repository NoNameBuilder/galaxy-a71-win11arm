# GUIDE41-AUDIT — WEBSTOCK1 slot-order map folded into STOCK-READY.md

Lane GUIDE41. Minimal apply only: NO emulation/QEMU, NO builds, NO
Odin/heimdall execution, NO downloads. Python harness only
(`nice -n 10`, ≤60 s). Only edited doc: `STOCK-READY.md`.
Logs: `logs/phase-guide41-*.log`. Harness: `scripts/test-guide41.py`.
Scratch only `tmp/phase-guide41/` (seed copy, self-cleaned).

## Anchor / cap check

`scripts/test-stockready.py` asserts `<=42` lines. Pre-edit file was
42 lines, so no pure addition: L40 replaced in place (1 line → 1 line,
42 lines post-edit, cap OK).

GUIDE31 ≤BOOT gates preserved verbatim (anchor quote):
- L10: `Gate: bisect img 1517568 B must be ≤ BOOT size else STOP — do not flash (same-session print-pit/pit-parse).` (flash L11)
- L37: `Gate: decompressed stock boot.img size must be ≤ BOOT size else STOP — do not flash (after external decompression; same-session print-pit/pit-parse).` (flash L38)

No gate loosening: all flash actions remain ≤BOOT-gated wording.

## Before / after (L40 only, `git diff --stat`: 1 insertion / 1 deletion)

Before:
```text
Odin fact (Windows): load each file to slot matching its filename prefix — BL file to BL slot, AP file to AP slot, CP file to CP slot, CSC/HOME_CSC file to CSC slot — exact-variant files only, then use Odin's flash control. No temporal slot order asserted.
```

After:
```text
Odin fact (Windows only, SLOT-ORDER-PROVEN assignment map, WEBSTOCK1): load each file to slot matching its filename prefix — BL file to BL slot, AP file to AP slot, CP file to CP slot, CSC/HOME_CSC file to CSC slot — exact-variant files only, then use Odin's flash control. CSC erases the phone, HOME_CSC keeps your data. No temporal slot order asserted.
```

Source: `WEBSTOCK1-AUDIT.md` `SLOT-ORDER-PROVEN` — BL→BL, AP→AP,
CP→CP, CSC/HOME_CSC→CSC slot; CSC erases/wipes, HOME_CSC keeps data
(S1 Samfrew exact SM-A715F/A715FXXSBDXB1; S2/S3 corroborate).
Heimdall `.lz4` unsupported token already present L38, preserved
verbatim (`Heimdall cannot send \`.lz4\` files directly — UNSUPPORTED
direct`; #502 maintainer quote `You can't send the compressed file
to the device`).

## Harness results (verbatim rc)

Old (post-edit; pre-edit baselines also rc0 in `*-pre-*.log`):
- `scripts/test-stockready.py` → rc0 PASS, 42 lines ≤42
  (`logs/phase-guide41-stockready.log`).
- `scripts/test-safety1.py` → rc0 PASS, 0 failures / 43 checks
  (`logs/phase-guide41-safety1.log`). Not stale here: in-place
  replace kept STOCK token-line count and census total unchanged.
  NOT edited.
- `scripts/test-webstock1.py` → rc0 PASS
  (`logs/phase-guide41-webstock1.log`).

New:
- `scripts/test-guide41.py` → rc0 PASS, 19 checks
  (`logs/phase-guide41-guide41.log`): `SLOT-ORDER-PROVEN`, `HOME_CSC`,
  full slot map, wipe/keep token, Odin Windows-only, heimdall
  lz4/`#502`, both ≤BOOT gates above flash lines, lines ≤42.
- `scripts/test-guide41.py --seed` → rc1 FAIL expected
  (`logs/phase-guide41-seed.log`): tmp copy flips
  `SLOT-ORDER-PROVEN`→`SLOT-ORDER-UNKNOWN`, 1 failure / 20 checks,
  production doc untouched.
- Post-cleanup reruns: `logs/phase-guide41-harness-postclean.log`
  (rc0), `logs/phase-guide41-seed-postclean.log` (rc1 expected).

## Cleanup

Scratch `tmp/phase-guide41/` self-cleaned by harness every exit;
verified absent (`logs/phase-guide41-cleanup.log`, `SCRATCH_ABSENT_OK`).
Deliverables only: edited `STOCK-READY.md`, this audit,
`scripts/test-guide41.py`, `logs/phase-guide41-*.log`.
