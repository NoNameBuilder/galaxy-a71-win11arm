# SHAFIX26-AUDIT — test-readme6 stale `2 per batch` fix; push57/58 classification

Lane SHAFIX26 (report/fix only, no QEMU/emulation, no builds/compiles;
Python harness runs only, `nice -n 10 timeout 60`; scratch only
`tmp/phase-shafix26/`, removed at end; git read-only). ONLY edited
existing file: `scripts/test-readme6.py`. Evidence:
`logs/phase-shafix26-*.log`, never staged by this lane.

## HEAD start/end (mid-lane landing)

- HEAD start: `b7b7a7c9de06c6c2cf493e86ade265c43cdbcb89`
  (`logs/phase-shafix26-head-start.log`)
- HEAD end: `6125c0fc69cb499560e1166a4f24194dea12dea8`
  (`6125c0f work: heimdall lz4 unsupported verdict, pit-parse upstream
  format fix, stock-ready delta, push60 record`, 2026-12-12 00:48:09
  +0200; `logs/phase-shafix26-head-readme-count.log`). HEAD moved
  mid-lane via a PUSH60 landing, i.e. the anticipated blob-pin case:
  the readme6 harness reads the worktree `README.md`, whose count line
  is identical in HEAD `6125c0fc…` (same line 125 verified via
  `git show HEAD:README.md`), so the post-cleanup PASS is unaffected.
  Push57/58 classification below was taken at HEAD `b7b7a7c9…`
  (recorded in `logs/phase-shafix26-push57-58-landing.log`); both
  harnesses' own COMMITs are ancestors of both HEADs.

## 1. Repro (pre-edit)

`nice -n 10 timeout 60 python3 scripts/test-readme6.py` → rc1, sole
fail assert verbatim (`logs/phase-shafix26-repro.log`):

```
[FAIL] README contains 2 per batch '2 per batch' -- missing '2 per batch'
RESULT FAIL
rc=1
```

All other 33 checks PASS, including `SHAFIX3-13 fixed 22 harnesses`
(retained in README as the README6-era historical clause). Matches
HEALTH2-AUDIT.md's FAIL-STATE row for readme6.

## 2. Ground truth — README.md current count line (exact quote, line 125)

```
  harness health (snapshot): 117/187 pass (`HARNSWEEP-AUDIT.md`, drift noted); SHAFIX3-22 fixed 39 harnesses since (36+1+2=39: SHAFIX21 +1, SHAFIX22 +2; README7-era SHAFIX3-20 fixed 36 harnesses, README6-era SHAFIX3-13 fixed 22 harnesses, README5-era SHAFIX3-8 fixed 12 harnesses), not re-swept — no new pass count claimed,
```

(`logs/phase-shafix26-readme-count.log`; wording per README8-AUDIT.md
recount: 36+1+2=39 through SHAFIX22.)

## 3. Edit (minimal, failing token only)

One token tuple replaced by the two present-truth tokens actually
written in README; no logic changes (`logs/phase-shafix26-cleanup.log`
carries the `git diff`):

```diff
-    ("2 per batch", "2 per batch"),
+    ("SHAFIX3-22 fixed 39 harnesses", "SHAFIX3-22 fixed 39 harnesses"),
+    ("39-count arithmetic", "36+1+2=39"),
```

`NEW_COUNT` (`SHAFIX3-13 fixed 22 harnesses`) left untouched: it is
not a failing assert (README keeps it as the README6-era clause) and
the built-in seed still strips it.

## 4. Harness results

| Run | Result | Log |
|---|---|---|
| pre-edit repro | FAIL rc1 (sole `2 per batch` assert) | `logs/phase-shafix26-repro.log` |
| post-edit | PASS rc0, `RESULT PASS` | `logs/phase-shafix26-harness.log` |
| `--seed` (built-in seed mode present, used: strips `NEW_COUNT` in tmp copy, self-cleans; lane removed the leftover empty `tmp/phase-readme6/` parent, verified absent) | FAIL rc1 expected, sole fail `[FAIL] README contains new fixed count 'SHAFIX3-13 fixed 22 harnesses' -- missing 'SHAFIX3-13 fixed 22 harnesses'`, `RESULT FAIL (seed, expected)` | `logs/phase-shafix26-seed.log` |
| post-cleanup | PASS rc0, `RESULT PASS` | `logs/phase-shafix26-harness-postcleanup.log` |

## 5. push57/push58 classification (report-only, no edits to them)

Both rerun this lane, rc1 each, sole fail `excluded-absent-tree`;
every other check PASS including `remote-eq-HEAD-or-descendant`
(`remote==HEAD`, eq-HEAD mode) in `logs/phase-shafix26-push57.log` /
`logs/phase-shafix26-push58.log`. Verbatim fails:

```
FAIL excluded-absent-tree bad=['FD12SPEC-AUDIT.md', 'HEALTH-AUDIT.md', 'OUTCOME-AUDIT.md', 'OUTCOME3-AUDIT.md', 'PHOTO-INTAKE.md', 'scripts/test-fd12spec.py', 'scripts/test-health.py', 'scripts/test-outcome3.py']   (push57)
FAIL excluded-absent-tree bad=['APENTRIES-AUDIT.md', 'PHOTOFORM3-AUDIT.md', 'scripts/test-apentries.py', 'scripts/test-photoform3.py']   (push58; APENTRIES pair added since HEALTH2, landed in b7b7a7c9)
```

### push57 — verdict: OBSOLETE-BY-DESIGN

Snapshot-scoped exclusion: `scripts/test-push57.py` COMMIT
`cfb1c885…` lists these paths in `EXCLUDED_TREE_EXACT` (never-tracked
at that snapshot) and checks them against the HEAD tree. All 8 are
absent from its own COMMIT tree (`git ls-tree -r cfb1c885… -- <path>`
→ 0 lines each) and were deliberately landed by the very next commit
`fa0bdd5` (PUSH58's whitelist is exactly this set). All 8 now present
in HEAD (`git ls-tree -r HEAD -- <path>`; landing =
`git log --diff-filter=A --format='%h %s' -1 -- <path>`; full output
in `logs/phase-shafix26-push57-58-landing.log`):

| Path | HEAD blob | Landing commit |
|---|---|---|
| FD12SPEC-AUDIT.md | d0f946c | fa0bdd5 work: health sweep 13/13, FD12 spec, OUTCOME R25 r11rev row, photo intake sub-branches, push57 record |
| HEALTH-AUDIT.md | 2c5c4ef | fa0bdd5 (same) |
| OUTCOME-AUDIT.md | 5c05101 | fa0bdd5 (same) |
| OUTCOME3-AUDIT.md | 5cff4f0 | fa0bdd5 (same) |
| PHOTO-INTAKE.md | ce17429 | fa0bdd5 (same) |
| scripts/test-fd12spec.py | 2ec0521 | fa0bdd5 (same) |
| scripts/test-health.py | f11fb9a | fa0bdd5 (same) |
| scripts/test-outcome3.py | 1af9a27 | fa0bdd5 (same) |

### push58 — verdict: OBSOLETE-BY-DESIGN

Same pattern: COMMIT `fa0bdd5e…` lists these in
`EXCLUDED_TREE_EXACT` and checks the HEAD tree. All 4 absent from its
own COMMIT tree (0 lines each) and deliberately landed later:

| Path | HEAD blob | Landing commit |
|---|---|---|
| APENTRIES-AUDIT.md | 03dff16 | b7b7a7c work: protocol r08/r11/boot12 rows, README v8, AP tar entry census, push59 record |
| PHOTOFORM3-AUDIT.md | 5d87155 | cdf131e work: runbook intake pointer, TEST-GUIDE intake pointer, push58 record |
| scripts/test-apentries.py | 2531e81 | b7b7a7c (same as APENTRIES-AUDIT.md) |
| scripts/test-photoform3.py | 512aab1 | cdf131e (same as PHOTOFORM3-AUDIT.md) |

Neither harness is FIXABLE-STALE within its snapshot intent: both
exclusion checks are point-in-time gates against HEAD at their own
landing, and rerunning after the deliberate descendant landings above
necessarily fails `excluded-absent-tree`. Report-only; no edits made
to `test-push57.py` / `test-push58.py`.

## Cleanup

- `tmp/phase-shafix26/` removed, verified absent
  (`SCRATCH_ABSENT_OK`, `logs/phase-shafix26-cleanup.log`); the
  built-in seed's `tmp/phase-readme6/` parent also removed/verified
  absent (`PHASE_README6_ABSENT_OK`).
- Deliverables only: `scripts/test-readme6.py` (edited),
  `SHAFIX26-AUDIT.md`, `logs/phase-shafix26-*.log`
  (head-start, readme-count, repro, push57, push58,
  push57-58-landing, harness, seed, cleanup,
  harness-postcleanup, head-readme-count).
