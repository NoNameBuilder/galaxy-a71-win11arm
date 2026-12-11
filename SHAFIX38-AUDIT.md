# SHAFIX38-AUDIT — test-push79/test-push80 snapshot-scope fix

Lane SHAFIX38 (report/fix only, no QEMU/emulation, no builds/compiles;
Python harness runs only, `nice -n 10 timeout 60`, <=60s each; scratch
only `tmp/phase-shafix38/`, removed at end; git read-only except edits).
ONLY edited: `scripts/test-push79.py`, `scripts/test-push80.py`.
Evidence: `logs/phase-shafix38-*.log`, never staged by this lane.

## HEAD start/end

- HEAD start: `8cd976b6dcdb02047c42cb3d1fbf5422646d4262`
  (`logs/phase-shafix38-head-start.log`).
- HEAD end: `8cd976b6dcdb02047c42cb3d1fbf5422646d4262`
  (`logs/phase-shafix38-cleanup.log`). No landing mid-lane;
  `remote-eq-HEAD` PASSed at `8cd976b...` in every run.

## 1. Repro (pre-edit, verbatim fails, at `8cd976b...`)

`nice -n 10 timeout 60 python3 scripts/test-push79.py` -> rc1
(`logs/phase-shafix38-repro-push79.log`):

```
FAIL excluded-absent-tree bad=['DISKGUARD2-AUDIT.md', 'GENFW3-AUDIT.md', 'RELEASE7-AUDIT.md', 'TMPRM4-AUDIT.md', 'acpi/HANGSYNTH10-AUDIT.md', 'scripts/test-diskguard2.py', 'scripts/test-genfw3.py', 'scripts/test-hangsynth10.py', 'scripts/test-release7.py', 'scripts/test-tmprm4.py']
OVERALL FAIL (1 fail)
rc=1
```

`nice -n 10 timeout 60 python3 scripts/test-push80.py` -> rc1
(`logs/phase-shafix38-repro-push80.log`):

```
FAIL excluded-absent-tree bad=['ASSETS6-AUDIT.md', 'HEALTH13-AUDIT.md', 'HEALTH14-AUDIT.md', 'RELEASE8-AUDIT.md', 'STATUS6-AUDIT.md', 'acpi/HANGSYNTH10-AUDIT.md', 'scripts/test-assets6.py', 'scripts/test-hangsynth10.py', 'scripts/test-health13.py', 'scripts/test-health14.py', 'scripts/test-release8.py', 'scripts/test-status6.py']
OVERALL FAIL (1 fail)
rc=1
```

Matches HEALTH15-AUDIT.md FAIL-STATE rows (push79 verbatim, 10 bad;
push80 same class, 6 bad there vs 12 here — ASSETS6/HEALTH14/RELEASE8
pairs landed in `8cd976b...` after HEALTH15 runs at `d3881cf...`).
Sole fail each; `remote-eq-HEAD` PASSed in both repros.

## 2. Classification + measurements

Method per SHAFIX33-AUDIT.md/SHAFIX35-AUDIT.md, SHAFIX36-AUDIT.md and
SHAFIX37-AUDIT.md (`logs/phase-shafix38-tree-check.log`:
`git ls-tree -r --name-only <rev>` filtered by each harness's own
`EXCLUDED_TREE_EXACT`/`EXCLUDED_TREE_TOKENS`/`EXCLUDED_TREE_PREFIXES`;
landing via `git log --diff-filter=A --format='%h %s' -1 -- <path>`).

### push79 — class (a): excluded-absent-tree / HEAD-tree drift

- push79 (COMMIT `4d903151c80664a52c03a27ea4cd289f67d14fad`, PARENT
  `c8772353a42a45680e0e2192825bd9189b33508e`): HEAD bad_count=10 (§1);
  COMMIT bad_count=0; PARENT bad_count=0. Per-token HEAD counts:
  GENFW3=2, TMPRM4=2, DISKGUARD2=2, RELEASE7=2, HANGSYNTH10=2,
  HEALTH12=0; COMMIT=0 and PARENT=0 for every token.
  `config/a71.env` absent at HEAD, COMMIT and PARENT.
- Landed later (descendants of COMMIT): `b968953` (GENFW3/TMPRM4/
  DISKGUARD2/RELEASE7 pairs — 8 paths, i.e. push80's own COMMIT),
  `d3881cf` (HANGSYNTH10 pair — 2 paths).
- The harness has the HEAD-tree exclusion assert (`tree = head_tree`,
  docstring "absent from HEAD tree"), so the SHAFIX33 snapshot-scope
  pattern applies: at landing HEAD == COMMIT, so COMMIT-tree scope
  restores exact landing-time semantics. Updating the exclusion lists
  would empty every token tuple except HEALTH12/config — the check
  would assert (almost) nothing (SHAFIX33 option-1 verdict).

### push80 — class (a): excluded-absent-tree / HEAD-tree drift

- push80 (COMMIT `b968953cc8d13b14f8e41f26eef5221f55cf2819`, PARENT
  `4d903151c80664a52c03a27ea4cd289f67d14fad`): HEAD bad_count=12 (§1);
  COMMIT bad_count=0; PARENT bad_count=0. Per-token HEAD counts:
  HEALTH13=2, HEALTH14=2, STATUS6=2, HANGSYNTH10=2, RELEASE8=2,
  ASSETS6=2, R09FD4=0; COMMIT=0 and PARENT=0 for every token.
  `config/a71.env` absent at HEAD, COMMIT and PARENT.
- Landed later (descendants of COMMIT): `d3881cf` (HEALTH13/
  STATUS6/HANGSYNTH10 pairs — 6 paths), `8cd976b` (ASSETS6/
  HEALTH14/RELEASE8 pairs — 6 paths).
- Same HEAD-tree assert (`tree = head_tree`), same SHAFIX33
  snapshot-scope pattern; updating exclusion lists would empty every
  token tuple except R09FD4/config.

## 3. Edits (minimal, snapshot-scope only; full diff in cleanup log)

Both harnesses (SHAFIX37 push76 pattern verbatim; no whitelist, diff,
blob-pin, or remote assert touched):

```diff
-    tree = head_tree
+    tree = commit_tree  # snapshot-scoped: absent at COMMIT (SHAFIX26 precedent)
```

Both docstrings: `absent from HEAD tree` -> `absent from COMMIT tree
(snapshot-scoped; HEAD-tree landed later in descendants)`. Check name
`excluded-absent-tree` and seed injection unchanged (seed path is
unioned into the checked tree, so `--seed` still FAILs).

## 4. Harness results

| Run | Result | Log |
|---|---|---|
| pre-edit repro push79 | FAIL rc1, sole `excluded-absent-tree` (10 bad) | `logs/phase-shafix38-repro-push79.log` |
| pre-edit repro push80 | FAIL rc1, sole `excluded-absent-tree` (12 bad) | `logs/phase-shafix38-repro-push80.log` |
| post-edit push79 | PASS rc0, `OVERALL PASS (0 fail)` | `logs/phase-shafix38-harness-push79.log` |
| post-edit push80 | PASS rc0, `OVERALL PASS (0 fail)` | `logs/phase-shafix38-harness-push80.log` |
| `--seed config` push79 (built-in seed, injects `config/a71.env`) | FAIL rc1 expected, `FAIL excluded-absent-tree bad=['config/a71.env']` | `logs/phase-shafix38-seed-push79.log` |
| `--seed config` push80 (built-in seed, injects `config/a71.env`) | FAIL rc1 expected, `FAIL excluded-absent-tree bad=['config/a71.env']` | `logs/phase-shafix38-seed-push80.log` |
| post-cleanup push79 | PASS rc0, `OVERALL PASS (0 fail)` at `8cd976b...` | `logs/phase-shafix38-harness-postcleanup-push79.log` |
| post-cleanup push80 | PASS rc0, `OVERALL PASS (0 fail)` at `8cd976b...` | `logs/phase-shafix38-harness-postcleanup-push80.log` |

## Cleanup

- `tmp/phase-shafix38/` removed, verified absent (`SCRATCH_ABSENT_OK`,
  `logs/phase-shafix38-cleanup.log`, which also carries the full
  `git diff` of the two edited files and HEAD-end).
- Deliverables only: `scripts/test-push79.py`, `scripts/test-push80.py`
  (both edited), `SHAFIX38-AUDIT.md`, `logs/phase-shafix38-*.log`
  (head-start, repro-push79, repro-push80, tree-check, harness-push79,
  harness-push80, seed-push79, seed-push80,
  harness-postcleanup-push79, harness-postcleanup-push80, cleanup).
