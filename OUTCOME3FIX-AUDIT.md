# OUTCOME3FIX audit — test-outcome3 DECISION-ROWS 25→26 after OUTCOME4 R26

Lane OUTCOME3FIX. Python harness only (`nice -n 10`, ≤60s). NO
EMULATION/QEMU, NO builds. Scratch only `tmp/phase-outcome3fix/`
(deleted at end, verified absent). Git read-only. Only edited file:
`scripts/test-outcome3.py`. Logs: `logs/phase-outcome3fix-*.log`.

## Ground truth — OUTCOME-AUDIT.md current

- Line 32: `DECISION-ROWS: 26`
- Lines 25-30 delta: `DECISION-ROWS 25→26` (OUTCOME4, R26 added)
- Line 96: `| R26 |` row present (`out/Mu-a71-boot-r11rev.img` →
  `out/Mu-a71-boot-r09rev.img` pending-build, `(B1-split R09-only)`)

OUTCOME4-AUDIT.md recorded: `test-outcome3.py` rc1 solely its
hardcoded `DECISION-ROWS: 25` token + `count == 25` checks (2 fails).

## Repro — pre-edit rc1 (`logs/phase-outcome3fix-repro.log`)

Failing assert lines verbatim:

```
FAIL  audit: token 'DECISION-ROWS: 25' present
FAIL  audit: DECISION-ROWS 25 == R-row count
RESULT FAIL: 2 checks failed
rc=1
```

No extra fails. All r11rev/R25 asserts passed pre-edit.

## Edit — `scripts/test-outcome3.py` ONLY, count-token 25→26

| Location | Was | Now |
|---|---|---|
| docstring count mention | `DECISION-ROWS 25 count` | `DECISION-ROWS 26 count` |
| TOKENS list | `"DECISION-ROWS: 25"` | `"DECISION-ROWS: 26"` |
| count assert | `== int(m.group(1)) == 25` | `== int(m.group(1)) == 26` |
| count assert label | `DECISION-ROWS 25 == R-row count` | `DECISION-ROWS 26 == R-row count` |

No logic changes. r11rev/R25 asserts untouched (they passed pre-edit;
recorded above, no extra repro fails to fix).

## Harness / seed / logs

- `scripts/test-outcome3.py` post-fix: **PASS rc0**
  (`logs/phase-outcome3fix-pass.log`).
- `scripts/test-outcome4.py` (run read-only, NOT edited): **PASS rc0**
  (`logs/phase-outcome3fix-test-outcome4.log`) — `DECISION-ROWS: 26`
  consistent.
- Seed: `--seed` mode present in `test-outcome3.py` (flips
  `cacbb7ad`→`0acbb7ad`), but its hardcoded TMP is
  `tmp/phase-outcome3`, outside this lane's scratch cap
  `tmp/phase-outcome3fix/`. Seed therefore run as tmp-copy flip inside
  allowed scratch: copy of edited harness in
  `tmp/phase-outcome3fix/` with ROOT/TMP relocated only in the copy,
  executed `--seed` → **FAIL rc1, 4 checks failed**
  (`logs/phase-outcome3fix-seed.log`); production audit untouched;
  `tmp/phase-outcome3` never created (verified absent in cleanup log).
- Post-cleanup rerun: **PASS rc0**
  (`logs/phase-outcome3fix-postclean.log`).

## Cleanup

Scratch `tmp/phase-outcome3fix/` removed, verified absent
(`logs/phase-outcome3fix-cleanup.log`: `SCRATCH_ABSENT_OK`), still
absent after post-cleanup rerun. No other paths written besides
`scripts/test-outcome3.py` (edited), this audit, and
`logs/phase-outcome3fix-*.log`.

Deliverables only: `scripts/test-outcome3.py` (edited),
`OUTCOME3FIX-AUDIT.md`, `logs/phase-outcome3fix-*.log`.
