# SHAFIX66-AUDIT — scripts/test-hangsynth75.py HEALTH107 7-fail already resolved, no edit

Lane SHAFIX66. Python harness only (`nice -n 10 timeout 60`, ≤60s each).
No emulation/QEMU, no builds/compiles, git read-only. Scratch only
`tmp/phase-shafix66/` (removed, verified absent below).
Edited: NOTHING (`scripts/test-hangsynth75.py` untouched — STOP-as-fix,
race proven below).
Logs: `logs/phase-shafix66-*.log`.

HEAD: `a98e535f2469e7af21b3d5e37414e3c68392b586` now
(`logs/phase-shafix66-repro.log`/`-diag.log`/`-postcleanup.log`; same
HEALTH107 prerun/turn/end HEAD, `HEALTH107-AUDIT.md:31-37`). HEAD
printed-only, never asserted.

## HEALTH107 repro claim (verbatim)

HEALTH107-AUDIT.md Results + FAIL asserts (`logs/phase-health107-test-hangsynth75.log`):

```text
| scripts/test-hangsynth75.py | 1 | FAIL  audit: token 'logs/phase-pitgate11-*'; FAIL  audit: token 'tmp/phase-pitgate11'; FAIL  audit: token 'PITGATE11-folded-v74 (D74-01)'; FAIL  audit: token 'PITGATE10-AUDIT.md` agrees'; FAIL  audit: token '15983 B'; FAIL  audit: token 'logs/phase-release74-*'; FAIL  live: HANGSYNTH74 base PASS-L5 live; RESULT FAIL: 7 | logs/phase-health107-test-hangsynth75.log |
FAIL  audit: token 'logs/phase-pitgate11-*'
FAIL  audit: token 'tmp/phase-pitgate11'
FAIL  audit: token 'PITGATE11-folded-v74 (D74-01)'
FAIL  audit: token 'PITGATE10-AUDIT.md` agrees'
FAIL  audit: token '15983 B'
FAIL  audit: token 'logs/phase-release74-*'
FAIL  live: HANGSYNTH74 base PASS-L5 live
RESULT FAIL: 7
```

7 FAIL asserts, rc1, one run no retry. HEALTH107 recorded script
`19832 B` at prerun/turn/end, `acpi/HANGSYNTH75-AUDIT.md` `56920 B` at
prerun/end (`HEALTH107-AUDIT.md:45-48,108,141-143`), then post-turn
churn at final check: script `19832 B`→`19827 B`, audit
`56920 B`→`57174 B` (`HEALTH107-AUDIT.md:49-61`).

## Repro now (verbatim; `logs/phase-shafix66-repro.log`)

| harness | rc | result |
|---|---|---|
| `scripts/test-hangsynth75.py` | 0 | `RESULT PASS` |

Discrepancy is timing, not a live mismatch — see Diagnosis.

## Diagnosis: audit/harness-tail race, both sides quoted

- Audit side (live `57174 B`, `logs/phase-shafix66-diag.log`): all 6
  failed audit tokens count 1 —
  `logs/phase-pitgate11-*` byte 38740 line 292;
  `tmp/phase-pitgate11` byte 38780 line 292;
  `PITGATE11-folded-v74 (D74-01)` byte 28662 line 199;
  `PITGATE10-AUDIT.md\` agrees` byte 39005 line 294;
  `15983 B` byte 40632 line 315;
  `logs/phase-release74-*` byte 40655 line 315.
- Harness side (live `19827 B`): same 6 tokens present —
  `logs/phase-pitgate11-*`/byte 1859 line 23,
  `tmp/phase-pitgate11`/byte 1884 line 23,
  `PITGATE11-folded-v74 (D74-01)`/byte 2075 line 23,
  `PITGATE10-AUDIT.md\` agrees`/byte 2704 line 23,
  `15983 B`/byte 3767 line 28,
  `logs/phase-release74-*`/byte 3777 line 28.
- Live side (`7th FAIL`): V74 components all present in
  `acpi/HANGSYNTH74-AUDIT.md` (`53636 B`): `READINESS-CHAIN: PASS-L5`
  byte 650 line 11 count 8; `67108864` byte 958 line 14 count 18;
  `LIVE-RESIDUALS-V74: 4` byte 5888 line 69 count 2;
  `DELTA-ROWS: 1` byte 5874 line 68; `D74-01` byte 1694 line 25
  count 39; `PITGATE12-AUDIT.md` byte 7086 line 84 count 5;
  `SPEC-CURRENT` byte 709 line 12 count 21.

Timing (`logs/phase-shafix66-diag.log`, `HEALTH107-AUDIT.md:49-61`):

- HEALTH107 turn log `logs/phase-health107-test-hangsynth75.log` mtime
  `2026-12-12T05:11:12+0200`, `RESULT FAIL: 7`, rc1; script at turn
  `19832 B`, audit at prerun/end `56920 B`.
- `acpi/HANGSYNTH75-AUDIT.md` final mtime `05:11:31` (~19s after turn),
  size `57174 B` (+254 B) — the 6 audit tokens (bytes 28662–40655)
  landed/completed after the turn.
- `scripts/test-hangsynth75.py` final mtime `05:11:37` (~25s after
  turn), size `19827 B` (−5 B vs turn).
- HANGSYNTH75 own logs then PASS: `logs/phase-hangsynth75-harness.log`
  (mtime `05:11:40`) `RESULT PASS` incl. `live: HANGSYNTH74 base
  PASS-L5 live`;
  `logs/phase-hangsynth75-seed.log` (mtime `05:11:42`)
  `RESULT FAIL (seed expected): 6`;
  `logs/phase-hangsynth75-harness-postclean.log` (mtime `05:11:45`)
  `RESULT PASS`;
  `logs/phase-hangsynth75-cleanup.log` (mtime `05:11:47`)
  `tmp/phase-hangsynth75 absent= True`.

So at HEALTH107's turn the audit/harness pair was still in-flight and
the asserts correctly failed against then-live files; the
HANGSYNTH75 lane completed both seconds later. Audit tokens now
present (above), harness tokens not stale.

## Classification: ALREADY-RESOLVED (audit/harness-tail TRANSIENT-RACE at HEALTH107 turn) → STOP, NO EDIT

Per SHAFIX54/55/56/57/58/59/60/61/62/63/64/65 precedent (audit/harness
completed after health turn, harness correct rc0, STOP no-edit):
audit-token + live asserts are the live contract and they PASS
unchanged; hence no live-guard fix. Neither OBSOLETE/snapshot-frozen
applies — docstring (`scripts/test-hangsynth75.py:2-4`) is
`"""test-hangsynth75.py — stdlib harness for acpi/HANGSYNTH75-AUDIT.md. Usage: nice -n 10 python3 scripts/test-hangsynth75.py [--seed] --seed flips PASS-L5 -> PASS-L9 in tmp copy (must FAIL rc1)."""`,
with no snapshot-frozen statement, and the live audit satisfies it.

Preserved unchanged: all of `scripts/test-hangsynth75.py` (sha256
`35f9d9dff21c4e405d99a0201608e4614fce431152b1ec1ddb13ff7684653f96`
pre- and post-lane, incl. gate asserts, seed path, live checks)
and `acpi/HANGSYNTH75-AUDIT.md` (sha256
`160b3f0261706e63cb9def00b4f8c04a13bc3168f1a6611751ae1e3d59b67778`
pre- and post-lane).

## Verification

| run | result | log |
|---|---|---|
| hangsynth75 repro (unchanged harness, live audit) | `RESULT PASS`, rc0 | `logs/phase-shafix66-repro.log` |
| PASS-L5 seed (tmp copy in `tmp/phase-shafix66/seed-HANGSYNTH75-AUDIT.md`, `PASS-L5`→`PASS-L9`, harness `check()` on copy) | 6 FAIL, `RESULT FAIL (seed expected): 6`, rc1, production sha unchanged=True | `logs/phase-shafix66-seed.log` |
| hangsynth75 post-fix (unchanged) | `RESULT PASS`, rc0 | `logs/phase-shafix66-postfix.log` |
| post-cleanup hangsynth75 | `RESULT PASS`, rc0 | `logs/phase-shafix66-postcleanup.log` |

## Cleanup

Scratch `tmp/phase-shafix66/` removed, verified absent
(`logs/phase-shafix66-cleanup.log` `SCRATCH_ABSENT_OK`;
`logs/phase-shafix66-postcleanup.log` `SCRATCH_ABSENT_OK`);
`tmp/phase-hangsynth75/` absent (manual seed stayed in lane scratch;
harness `--seed` path not invoked).
Deliverables only: untouched `scripts/test-hangsynth75.py`,
`SHAFIX66-AUDIT.md`, `logs/phase-shafix66-*.log`.
