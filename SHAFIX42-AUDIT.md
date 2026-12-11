# SHAFIX42-AUDIT — test-outcome3 stale 26-token fixed to live 27

Lane SHAFIX42. NO EMULATION/QEMU, NO builds/compiles. Python harness only
(`timeout 60 nice -n 10`, ≤60s each). Scratch only `tmp/phase-shafix42/`
for this lane, removed and verified absent; harness-internal seed dir
`tmp/phase-outcome3/` also removed and verified absent (cleanup log).
Git read-only. ONLY edited: `scripts/test-outcome3.py`.
`scripts/test-guide36.py` NOT touched (concurrent TRIAGE2 lane).
Evidence: `logs/phase-shafix42-*.log`.

## 1. Authority + live measurement (GUIDE37 supersedes old 26 pin)

`GUIDE37-AUDIT.md:65` — old post-edit re-run: `test-outcome3 | 1 |
RESULT FAIL: 2 checks failed (DECISION-ROWS: 26 token + ==26 count —
by design, superseded by R27 / DECISION-ROWS 27; test-guide37.py owns
the 27 token)`. `GUIDE37-AUDIT.md:43,51` — `OUTCOME-AUDIT.md:107`
R27 row, `:42` token 26→27.

Live `OUTCOME-AUDIT.md` measured (`logs/phase-shafix42-measure.log`, rc0):

```
line42: DECISION-ROWS: 27
line107: | R27 | `out/Mu-a71-boot12-fd12.img` — present, 1564672 B, sha256 `5b82dc20…ae5db15` (only as Stage 3 late flash candidate, device-gated; not immediate next flash) | ...
DECISION token: DECISION-ROWS: 27
Rrow count: 27
R27 rows: 1
```

Class (b): stale count token in harness, live doc is 27 — update harness
token to measured-live 27. No doc edited, no token guessed.

## 2. Repro (pre-edit, verbatim)

`timeout 60 nice -n 10 python3 scripts/test-outcome3.py` rc1
(`logs/phase-shafix42-repro.log`):

```
FAIL  audit: token 'DECISION-ROWS: 26' present
FAIL  audit: DECISION-ROWS 26 == R-row count
RESULT FAIL: 2 checks failed
RC=1
```

All other 18 checks ok. Decoder note: matches GUIDE37 §3 by-design
superseded record exactly (2× 26-token).

## 3. Edit (only `scripts/test-outcome3.py`, all other asserts preserved)

- Docstring: `DECISION-ROWS 26 count` → `DECISION-ROWS 27 count`;
  seed line updated (below).
- `TOKENS`: `"DECISION-ROWS: 26"` → `"DECISION-ROWS: 27"`.
- Count assert: `== int(m.group(1)) == 26` → `== 27`, label
  `DECISION-ROWS 27 == R-row count`.
- Seed: now also flips `DECISION-ROWS: 27` → `26` in tmp copy
  (in addition to existing `cacbb7ad`→`0acbb7ad` flip), so seed
  exercises the updated 27-token/count asserts.

Full diff in `logs/phase-shafix42-cleanup.log` (9 insertions, 7 deletions,
1 file). R25 row, sha, oversize-gate, ABSENT-claim, img-size asserts
unchanged.

## 4. Results

| Run | Result | Log |
|---|---|---|
| pre-edit repro | FAIL rc1, 2 checks (26-token + 26-count) | `logs/phase-shafix42-repro.log` |
| live measure | `DECISION-ROWS: 27`, R-rows 27, R27 rows 1, rc0 | `logs/phase-shafix42-measure.log` |
| post-edit harness | PASS rc0, `RESULT PASS` (20 ok) | `logs/phase-shafix42-harness.log` |
| `--seed` (flips `cacbb7ad` + `DECISION-ROWS: 27->26`) | FAIL rc1 expected, 6 checks failed incl. `FAIL seed: token 'DECISION-ROWS: 27' present` + `FAIL seed: DECISION-ROWS 27 == R-row count`, `RESULT FAIL (seed expected)` | `logs/phase-shafix42-seed.log` |
| post-cleanup harness | PASS rc0, `RESULT PASS` | `logs/phase-shafix42-harness-postcleanup.log` |

## 5. Cleanup

`tmp/phase-shafix42/` and harness seed dir `tmp/phase-outcome3/` removed;
absence verified (`SCRATCH_ABSENT_OK`, `ls: cannot access` for both) in
`logs/phase-shafix42-cleanup.log`. Post-cleanup harness re-run PASS rc0
after cleanup, no scratch recreated (normal mode).

Deliverables only: `scripts/test-outcome3.py` (edited), this audit,
`logs/phase-shafix42-*.log` (repro, measure, harness, seed,
harness-postcleanup, cleanup).
