# SHAFIX33-AUDIT — test-push72/test-push73 stale `excluded-absent-tree` fix

Lane SHAFIX33 (report/fix only, no QEMU/emulation, no builds/compiles;
Python harness runs only, `nice -n 10 timeout 60`, <=60s each; scratch
only `tmp/phase-shafix33/`, removed at end; git read-only). ONLY edited:
`scripts/test-push72.py`, `scripts/test-push73.py`. Evidence:
`logs/phase-shafix33-*.log`, never staged by this lane.

## HEAD start/end

- HEAD start/end (no mid-lane landing):
  `60420237502ef9c4d2612994a6a9f87a0f6368fd`
  (`6042023 work: feeddecide, hangsynth8, release4, safety1/stockready
  fixes, health8, push74 record`; `logs/phase-shafix33-head-start.log`
  start, `logs/phase-shafix33-cleanup.log` end).
- `git ls-remote origin HEAD` == HEAD at start, at repro, post-fix, and
  post-cleanup: `remote-eq-HEAD` PASS in every run this lane (the
  HEALTH9 landing-race sub-assert for push73 did not recur).

## 1. Repro (pre-edit, verbatim sole fails)

`nice -n 10 timeout 60 python3 scripts/test-push72.py` -> rc1, sole fail
(`logs/phase-shafix33-repro-push72.log`):

```
FAIL excluded-absent-tree bad=['FEEDRESTORE4-AUDIT.md', 'GUIDE27-AUDIT.md', 'GUIDE30-AUDIT.md', 'RELEASE3-AUDIT.md', 'SHAFIX30-AUDIT.md', 'STATUS2-AUDIT.md', 'TMPIMAGE3-AUDIT.md', 'TMPRM2-AUDIT.md', 'TRIAGE1-AUDIT.md', 'scripts/test-feedrestore4.py', 'scripts/test-guide27.py', 'scripts/test-guide30.py', 'scripts/test-release3.py', 'scripts/test-status2.py', 'scripts/test-tmpimage3.py', 'scripts/test-tmprm2.py', 'scripts/test-triage1.py']
OVERALL FAIL (1 fail)
rc=1
```

`nice -n 10 timeout 60 python3 scripts/test-push73.py` -> rc1, sole fail
(`logs/phase-shafix33-repro-push73.log`; note: `remote-eq-HEAD` PASSes
here, unlike in HEALTH9):

```
FAIL excluded-absent-tree bad=['FEEDHASH-AUDIT.md', 'FEEDRESTORE4-AUDIT.md', 'GUIDE27-AUDIT.md', 'GUIDE30-AUDIT.md', 'GUIDE31-AUDIT.md', 'RELEASE4-AUDIT.md', 'TMPIMAGE3-AUDIT.md', 'TMPRM2-AUDIT.md', 'TMPRM3-AUDIT.md', 'TRIAGE1-AUDIT.md', 'acpi/HANGSYNTH8-AUDIT.md', 'scripts/test-feedhash.py', 'scripts/test-feedrestore4.py', 'scripts/test-guide27.py', 'scripts/test-guide30.py', 'scripts/test-guide31.py', 'scripts/test-hangsynth8.py', 'scripts/test-release4.py', 'scripts/test-tmpimage3.py', 'scripts/test-tmprm2.py', 'scripts/test-tmprm3.py', 'scripts/test-triage1.py']
OVERALL FAIL (1 fail)
rc=1
```

Matches HEALTH9-AUDIT.md FAIL-STATE rows verbatim (push72 bad list then
5 paths at HEAD `2e0f16ea...`/`75489cf...`, push73 bad list then 18
paths + `FAIL remote-eq-HEAD remote=2e0f16eafe1389e96840382ed7554c31eccbd681 HEAD=75489cfd59bcef1c8ba4b6279cdfa7fda0392e7c`).

## 2. Precedent verdict method (SHAFIX26-AUDIT.md, push57/58)

> Snapshot-scoped exclusion: `scripts/test-push57.py` COMMIT
> `cfb1c885...` lists these paths in `EXCLUDED_TREE_EXACT` (never-tracked
> at that snapshot) and checks them against the HEAD tree. All 8 are
> absent from its own COMMIT tree (`git ls-tree -r cfb1c885... -- <path>`
> -> 0 lines each) and were deliberately landed by the very next commit
> `fa0bdd5`... All 8 now present in HEAD...
>
> Neither harness is FIXABLE-STALE within its snapshot intent: both
> exclusion checks are point-in-time gates against HEAD at their own
> landing, and rerunning after the deliberate descendant landings above
> necessarily fails `excluded-absent-tree`.

Same pattern, same measurement here (`logs/phase-shafix33-tree-check.log`:
`git ls-tree -r --name-only <rev>` filtered by each harness's own
`EXCLUDED_TREE_EXACT`/`EXCLUDED_TREE_TOKENS`/`EXCLUDED_TREE_PREFIXES`;
landing via `git log --diff-filter=A --format='%h %s' -1 -- <path>`).

### push72 (COMMIT `6e7197f...`, PARENT `d2aefdd9...`)

- HEAD bad_count=17 (list in §1); COMMIT bad_count=0; PARENT
  bad_count=0. Per-token HEAD counts: GUIDE27=2, GUIDE30=2, SHAFIX30=1,
  STATUS2=2, RELEASE3=2, FEEDRESTORE4=2, TMPRM2=2, TMPIMAGE3=2,
  TRIAGE1=2; COMMIT=0 and PARENT=0 for every token.
- Landed later (descendants of COMMIT): `2e0f16e` (push73's own commit:
  RELEASE3-AUDIT.md, SHAFIX30-AUDIT.md, STATUS2-AUDIT.md,
  scripts/test-release3.py, scripts/test-status2.py — 5 paths) and
  `75489cf` (FEEDRESTORE4/GUIDE27/GUIDE30/TMPIMAGE3/TMPRM2/TRIAGE1
  pairs — 12 paths).
- Still absent from HEAD tree: only `config/a71.env` (0 lines at HEAD
  and COMMIT) and `vendor/`/`out/`/`tmp/` prefixes. Every token path
  has landed.

### push73 (COMMIT `2e0f16e...`, PARENT `6e7197f...`)

- HEAD bad_count=22 (list in §1); COMMIT bad_count=0; PARENT
  bad_count=0. Per-token HEAD counts: GUIDE27=2, GUIDE30=2, GUIDE31=2,
  FEEDRESTORE4=2, FEEDHASH=2, HANGSYNTH8=2, TMPRM2=2, TMPRM3=2,
  TMPIMAGE3=2, TRIAGE1=2, RELEASE4=2; COMMIT=0 and PARENT=0 for every
  token.
- Landed later: `75489cf` (FEEDHASH/FEEDRESTORE4/GUIDE27/GUIDE30/
  GUIDE31/TMPIMAGE3/TMPRM2/TMPRM3/TRIAGE1 pairs — 18 paths) and
  `6042023` HEAD (RELEASE4 pair + acpi/HANGSYNTH8-AUDIT.md +
  scripts/test-hangsynth8.py — 4 paths).
- Still absent from HEAD tree: only `config/a71.env` and prefixes (as
  above). Every token path has landed.

Updating the exclusion lists to the measured-absent set (option 2)
would empty every token tuple — the check would assert nothing — so
option 1 applies: snapshot-scope to the push's own commit tree. At
landing HEAD == COMMIT, so COMMIT-tree scope restores the exact
landing-time semantics; PARENT tree also measures 0 bad for both
harnesses. The `tree = commit_tree` form is the existing pattern in
older push harnesses (e.g. `scripts/test-push19.py`,
`scripts/test-push47.py`).

## 3. Edit (minimal, failing token only; full diff in cleanup log)

One code token per file, plus the matching docstring token. No
whitelist, diff, blob-pin, or remote assert touched:

```diff
-    tree = head_tree
+    tree = commit_tree  # snapshot-scoped: absent at COMMIT (SHAFIX26 precedent)
```

push72 docstring: `exclusions absent from HEAD tree` ->
`exclusions absent from COMMIT tree (snapshot-scoped; HEAD-tree landed
later in descendants)`. push73 docstring: same token change.
Check name `excluded-absent-tree` and seed injection unchanged (seed
path is unioned into the checked tree, so `--seed` still FAILs).

## 4. Harness results

| Run | Result | Log |
|---|---|---|
| pre-edit repro push72 | FAIL rc1, sole `excluded-absent-tree` (17 bad) | `logs/phase-shafix33-repro-push72.log` |
| pre-edit repro push73 | FAIL rc1, sole `excluded-absent-tree` (22 bad) | `logs/phase-shafix33-repro-push73.log` |
| post-edit push72 | PASS rc0, `OVERALL PASS (0 fail)` | `logs/phase-shafix33-harness-push72.log` |
| post-edit push73 | PASS rc0, `OVERALL PASS (0 fail)` | `logs/phase-shafix33-harness-push73.log` |
| `--seed config` push72 (built-in seed present, used: injects `config/a71.env`) | FAIL rc1 expected, sole fail `FAIL excluded-absent-tree bad=['config/a71.env']`, `OVERALL FAIL (1 fail)` | `logs/phase-shafix33-seed-push72.log` |
| `--seed config` push73 (built-in seed present, used) | FAIL rc1 expected, sole fail `FAIL excluded-absent-tree bad=['config/a71.env']`, `OVERALL FAIL (1 fail)` | `logs/phase-shafix33-seed-push73.log` |
| post-cleanup push72 | PASS rc0, `OVERALL PASS (0 fail)` | `logs/phase-shafix33-harness-postcleanup-push72.log` |
| post-cleanup push73 | PASS rc0, `OVERALL PASS (0 fail)` | `logs/phase-shafix33-harness-postcleanup-push73.log` |

## Cleanup

- `tmp/phase-shafix33/` removed, verified absent
  (`SCRATCH_ABSENT_OK`, `logs/phase-shafix33-cleanup.log`, which also
  carries the full `git diff` of the two edited files and HEAD-end).
- Deliverables only: `scripts/test-push72.py`, `scripts/test-push73.py`
  (edited), `SHAFIX33-AUDIT.md`, `logs/phase-shafix33-*.log`
  (head-start, repro-push72, repro-push73, tree-check, harness-push72,
  harness-push73, seed-push72, seed-push73, cleanup,
  harness-postcleanup-push72, harness-postcleanup-push73).
