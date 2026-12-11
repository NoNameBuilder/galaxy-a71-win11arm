# SHAFIX35-AUDIT — test-push74/test-push75b stale `excluded-absent-tree` fix

Lane SHAFIX35 (report/fix only, no QEMU/emulation, no builds/compiles;
Python harness runs only, `nice -n 10 timeout 60`, <=60s each; scratch
only `tmp/phase-shafix35/`, removed at end; git read-only). ONLY edited:
`scripts/test-push74.py`, `scripts/test-push75b.py`. Evidence:
`logs/phase-shafix35-*.log`, never staged by this lane.

## HEAD start/end

- HEAD start/end (no mid-lane landing):
  `165af4d2f5e7ce8d83e8c421bbfc36322a5f2aec`
  (`165af4d work: push72/73 snapshot-scope harness fixes, release5 chain
  states, assets5 disk snapshot, push76 record`;
  `logs/phase-shafix35-head-start.log` start,
  `logs/phase-shafix35-cleanup.log` end).
- `git ls-remote origin HEAD` == HEAD at start, at repro, post-fix, and
  post-cleanup: `remote-eq-HEAD` PASS in every run this lane.

## 1. Repro (pre-edit, verbatim sole fails)

`nice -n 10 timeout 60 python3 scripts/test-push74.py` -> rc1, sole fail
(`logs/phase-shafix35-repro-push74.log`):

```
FAIL excluded-absent-tree bad=['FEEDDECIDE-AUDIT.md', 'FEEDRESTORE5-AUDIT.md', 'GUIDE32-AUDIT.md', 'HEALTH8-AUDIT.md', 'HEALTH9-AUDIT.md', 'RELEASE4-AUDIT.md', 'SHAFIX32-AUDIT.md', 'acpi/HANGSYNTH8-AUDIT.md', 'scripts/test-feeddecide.py', 'scripts/test-feedrestore5.py', 'scripts/test-guide32.py', 'scripts/test-hangsynth8.py', 'scripts/test-health8.py', 'scripts/test-health9.py', 'scripts/test-release4.py']
OVERALL FAIL (1 fail)
rc=1
```

`nice -n 10 timeout 60 python3 scripts/test-push75b.py` -> rc1, sole fail
(`logs/phase-shafix35-repro-push75b.log`):

```
FAIL excluded-absent-tree bad=['ASSETS5-AUDIT.md', 'FEEDRESTORE5-AUDIT.md', 'GUIDE32-AUDIT.md', 'HEALTH9-AUDIT.md', 'RELEASE5-AUDIT.md', 'STATUS3-AUDIT.md', 'scripts/test-assets5.py', 'scripts/test-feedrestore5.py', 'scripts/test-guide32.py', 'scripts/test-health9.py', 'scripts/test-release5.py', 'scripts/test-status3.py']
OVERALL FAIL (1 fail)
rc=1
```

Matches HEALTH11-AUDIT.md FAIL-STATE rows: push74 verbatim (15 bad,
sole fail, `remote-eq-HEAD` PASS at `d5e45c14...` then, HEAD now
`165af4d...`). push75b same sole-fail shape, now 12 bad vs HEALTH11's 8:
ASSETS5/RELEASE5 pairs landed since in `165af4d` (current HEAD).

## 2. Precedent verdict method (SHAFIX33-AUDIT.md, push72/73)

> Updating the exclusion lists to the measured-absent set (option 2)
> would empty every token tuple — the check would assert nothing — so
> option 1 applies: snapshot-scope to the push's own commit tree. At
> landing HEAD == COMMIT, so COMMIT-tree scope restores the exact
> landing-time semantics; PARENT tree also measures 0 bad for both
> harnesses. The `tree = commit_tree` form is the existing pattern in
> older push harnesses (e.g. `scripts/test-push19.py`,
> `scripts/test-push47.py`).

Same pattern, same measurement here (`logs/phase-shafix35-tree-check.log`:
`git ls-tree -r --name-only <rev>` filtered by each harness's own
`EXCLUDED_TREE_EXACT`/`EXCLUDED_TREE_TOKENS`/`EXCLUDED_TREE_PREFIXES`;
landing via `git log --diff-filter=A --format='%h %s' -1 -- <path>`).

### push74 (COMMIT `75489cfd...`, PARENT `2e0f16ea...`)

- HEAD bad_count=15 (list in §1); COMMIT bad_count=0; PARENT
  bad_count=0. Per-token HEAD counts: SHAFIX32=1, GUIDE32=2, HEALTH8=2,
  HEALTH9=2, RELEASE4=2, FEEDDECIDE=2, HANGSYNTH8=2, FEEDRESTORE5=2;
  COMMIT=0 and PARENT=0 for every token.
- Landed later (descendants of COMMIT): `6042023` (FEEDDECIDE pair,
  HEALTH8 pair, RELEASE4 pair, SHAFIX32-AUDIT.md,
  acpi/HANGSYNTH8-AUDIT.md, scripts/test-hangsynth8.py — 9 paths) and
  `d5e45c1` (FEEDRESTORE5/GUIDE32/HEALTH9 pairs — 6 paths).

### push75b (COMMIT `60420237...`, PARENT `75489cfd...`)

- HEAD bad_count=12 (list in §1); COMMIT bad_count=0; PARENT
  bad_count=0. Per-token HEAD counts: GUIDE32=2, FEEDRESTORE5=2,
  GENFW2=0, STATUS3=2, RELEASE5=2, HEALTH9=2, ASSETS5=2; COMMIT=0 and
  PARENT=0 for every token (GENFW2 still absent from HEAD tree).
- Landed later: `d5e45c1` (FEEDRESTORE5/GUIDE32/HEALTH9/STATUS3 pairs —
  8 paths, the HEALTH11 set) and `165af4d` HEAD (ASSETS5/RELEASE5
  pairs — 4 paths).

Option 1 applies as in SHAFIX33: snapshot-scope to the push's own
commit tree restores exact landing-time semantics.

## 3. Edit (minimal, failing token only; full diff in cleanup log)

One code token per file, plus the matching docstring token. No
whitelist, diff, blob-pin, or remote assert touched. SHAFIX33 diff
pattern quoted verbatim:

```diff
-    tree = head_tree
+    tree = commit_tree  # snapshot-scoped: absent at COMMIT (SHAFIX26 precedent)
```

push74 docstring: `in-flight exclusions absent from HEAD tree` ->
`in-flight exclusions absent from COMMIT tree
(snapshot-scoped; HEAD-tree landed later in descendants)`.
push75b docstring: same token change.
Check name `excluded-absent-tree` and seed injection unchanged (seed
path is unioned into the checked tree, so `--seed` still FAILs).

## 4. Harness results

| Run | Result | Log |
|---|---|---|
| pre-edit repro push74 | FAIL rc1, sole `excluded-absent-tree` (15 bad) | `logs/phase-shafix35-repro-push74.log` |
| pre-edit repro push75b | FAIL rc1, sole `excluded-absent-tree` (12 bad) | `logs/phase-shafix35-repro-push75b.log` |
| post-edit push74 | PASS rc0, `OVERALL PASS (0 fail)` | `logs/phase-shafix35-harness-push74.log` |
| post-edit push75b | PASS rc0, `OVERALL PASS (0 fail)` | `logs/phase-shafix35-harness-push75b.log` |
| `--seed config` push74 (built-in seed present, used: injects `config/a71.env`) | FAIL rc1 expected, sole fail `FAIL excluded-absent-tree bad=['config/a71.env']`, `OVERALL FAIL (1 fail)` | `logs/phase-shafix35-seed-push74.log` |
| `--seed config` push75b (built-in seed present, used) | FAIL rc1 expected, sole fail `FAIL excluded-absent-tree bad=['config/a71.env']`, `OVERALL FAIL (1 fail)` | `logs/phase-shafix35-seed-push75b.log` |
| post-cleanup push74 | PASS rc0, `OVERALL PASS (0 fail)` | `logs/phase-shafix35-harness-postcleanup-push74.log` |
| post-cleanup push75b | PASS rc0, `OVERALL PASS (0 fail)` | `logs/phase-shafix35-harness-postcleanup-push75b.log` |

## Cleanup

- `tmp/phase-shafix35/` removed, verified absent
  (`SCRATCH_ABSENT_OK`, `logs/phase-shafix35-cleanup.log`, which also
  carries the full `git diff` of the two edited files and HEAD-end).
- Deliverables only: `scripts/test-push74.py`, `scripts/test-push75b.py`
  (edited), `SHAFIX35-AUDIT.md`, `logs/phase-shafix35-*.log`
  (head-start, repro-push74, repro-push75b, tree-check, harness-push74,
  harness-push75b, seed-push74, seed-push75b, cleanup,
  harness-postcleanup-push74, harness-postcleanup-push75b).
