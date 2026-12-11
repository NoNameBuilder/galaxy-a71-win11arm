# RUNBOOK-AUDIT — ABORTED-BY-USER wrap (partial)

State at stop: `PHONE-READY.md` created (48 lines), harness created
and run once PASS, scratch cleaned. Seed flip NOT run (stopped
before). No device ops, no git ops.

## Claim mapping (short)

| Runbook claim | Source verbatim |
|---|---|
| Volume Down + Power; ~10 s; VolDn+Power for 10 seconds | TEST-GUIDE.md; BISECT-PROTOCOL.md Stage 1 |
| blue Download Mode screen showing model SM-A715F | BISECT Stage 1 step 3 |
| Do not press Power, Volume, or any button (Stage 0) | BISECT Stage 0 step 1 |
| do not reflash boot10/boot11 just to recreate Stage 0 | TEST-GUIDE.md:433; GUIDE8 R1 |
| Stage 0 skipped — phone already off | TEST-GUIDE.md; BISECT Stage 0 |
| FD2 first | BISECT title; GUIDE8 R1 |
| heimdall detect / print-pit / pit-parse / flash --BOOT bisect | BISECT Stage 1 steps 4-5 |
| img size must be ≤ BOOT size else STOP | BISECT Stage 1 step 4 (GUIDE10) |
| BOOT upload successful stop rule | BISECT Safety/Stage 1 |
| whole screen, top to bottom photo | BISECT Photo rule; TEST-GUIDE §1 |
| AP filename; not present locally yet; may not boot Android after a `--BOOT` flash; CSC/OJM-only or BL-only cannot restore boot partition | STOCKAP-AUDIT.md; TEST-GUIDE.md §3 |

Unverified: seed flip not executed. "warning screen" = brief spec
word only; repo screen wording used is blue Download Mode screen.
Full per-line table truncated by user stop.

## Harness / cleanup

- `scripts/test-runbook.py`: PASS rc0, 42/42, `logs/phase-runbook-harness.log`.
- Seed: NOT RUN (ABORTED-BY-USER).
- Scratch `tmp/phase-runbook/` removed, verified absent in same run output.
- Deliverables present: `PHONE-READY.md`, `RUNBOOK-AUDIT.md` (this),
  `scripts/test-runbook.py`, `logs/phase-runbook-harness.log` (only log).
