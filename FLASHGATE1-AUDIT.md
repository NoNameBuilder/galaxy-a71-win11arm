# FLASHGATE1-AUDIT — flash-script pit dependency audit (dry-run only)

Verdict: **FLASHGATE-DRYRUN-READY**

Caps honored: dry-run only, no `--execute`, no `PITGO`, no device/flash/
download-mode ops, no build, no QEMU/network. PIT content never read,
printed, or copied in this lane (existence/stat only; parser-output lines
and pit-derived gate operands filtered from audit and logs). Scratch only
`tmp/phase-flashgate1/` (removed, verified absent). Evidence:
`logs/phase-flashgate1-*.log`.

## Script mechanics (`scripts/flash-a71-boot.sh`, line numbers only)

| Lines | Mechanic |
|---|---|
| 19 | Default pit path variable: `PIT_FILE="$ROOT/tmp/phase-flash-pit.txt"` (`ROOT` at line 18) |
| 30 | `--pit FILE` overrides `PIT_FILE` |
| 49-52 | Gate 2: parser invoked on `"$PIT_FILE"`; parser output printed (line 52) |
| 53-57 | Parser rc != 0 -> `REFUSE rc2` + STOP, exit 2 |
| 58-62 | parsed value extracted/validated, multiplied by 4096 (values not quoted here) |
| 64-69 | Gate 3: image-size vs parsed-size refuse (rc1) |
| 71-96 | Gate 4: known-sha table; entry 17 at line 95 (`Mu-hakios-fd17.img`) |
| 97-109 | Sha gate: KNOWN MATCH (line 102) or refuse rc1; unknown requires `--allow-unknown-sha` |
| 111-121 | All gates passed: gate values + exact heimdall command printed |
| 122-129 | Execute branch only: requires `--execute` (line 31) and `PITGO=1` (lines 123-125), then exec heimdall (line 128) |
| 130-131 | Dry-run default: prints nothing-executed notice, exit 0 |

No direct `[ -f "$PIT_FILE" ]` existence test exists in the script.
Absence/invalidity surfaces only via parser failure at lines 50-57
(header contract lines 7-15: parser rc2 on absent/unreadable).

### Recapture-needed per branch (from script lines)

- Pit absent or parser-invalid: **Y, both branches.** Gate 2
  (lines 50-57) precedes Gate 4 and the execute branch (line 122), so
  dry-run and `--execute` alike refuse rc2 before any flash decision.
- Pit present and parser-valid (live state below): **N, script-enforced.**
  No freshness, age, or content check beyond parser rc at lines 53-57.
  BOOTSEQ1-AUDIT.md per-step sequence still describes a fresh
  `capture-pit.sh` run immediately before each real flash step (and
  FD17PREP1-AUDIT.md closing note requires same-session capture + user
  GO at flash time); that protocol step is cited here, not enforced by
  the script and not performed in this lane. Dry-ready is not flash GO.

## Live state (`logs/phase-flashgate1-verify.log`, stat only)

| Item | Actual |
|---|---|
| Script sha256 | `f94d20ee2c32472d3728c81a8bff916562c42c96bf29914bf8eecb3166ef4b3d` — MATCH FD17PREP1-AUDIT.md token `f94d20ee…` |
| Pit file at line-19 path | exists=Y, size=23324 B, mtime=2026-12-12 17:38:59 +0200 (stat only; content not read/parsed/printed by this lane) |
| FD17 image | `out/Mu-hakios-fd17.img` size=1564672 B, sha256 `f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56` (matches line-95 entry) |

Note: pit was reported missing at last check (lane brief); live it now
exists (recaptured outside this lane). No capture performed here.

## Dry-run (task 3, `logs/phase-flashgate1-dryrun.log`, filtered)

Command: `bash scripts/flash-a71-boot.sh out/Mu-hakios-fd17.img`
(no `--execute`, `PITGO` unset). Result: **rc=0**.

Filtered-log class counts: KNOWN=1, PASS=1, FAIL=0, ERROR=0, REFUSE=0,
dry-run notice=1. Entry-17 sha gate KNOWN, size gate PASS, heimdall
command printed, nothing executed. Parser-output lines and pit-derived
gate operands are filtered from the log (8 lines retained); no pit
lines appear in this audit.

## Harness

`scripts/test-flashgate1.py` (stdlib, `nice -n 10`, ≤30s): asserts live
script sha256 == `f94d20ee2c32472d3728c81a8bff916562c42c96bf29914bf8eecb3166ef4b3d`,
line-number mechanics (lines 19/30/50/53-57/95/123/130), FD17 img
sha/size, pit existence+size (stat only, never reads pit content),
audit verdict token; re-runs the dry-run itself under a stub heimdall
(no `--execute`) asserting rc0 + KNOWN + stub flash calls=0; self-cleans
`tmp/phase-flashgate1/`. `--seed`: scratch copy of the flash script
(pit-parse symlinked, real pit passed via `--pit`) with the line-95
entry-sha first digit flipped -> dry-run rc1 `sha mismatch`, harness
exits 1 by design, scratch removed. Post-cleanup normal run PASS rc0
required. Logs: `logs/phase-flashgate1-harness.log`,
`logs/phase-flashgate1-seed.log`,
`logs/phase-flashgate1-harness-postcleanup.log`,
`logs/phase-flashgate1-cleanup.log`.

## Files delivered

- `FLASHGATE1-AUDIT.md` — this file.
- `scripts/test-flashgate1.py` — harness.
- `logs/phase-flashgate1-*.log` — verify + dry-run + harness + seed + cleanup logs.

No other files changed. No flash executed.
