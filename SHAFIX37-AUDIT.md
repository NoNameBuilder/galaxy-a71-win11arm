# SHAFIX37-AUDIT — test-push76/test-genfw2/test-feedrestore6 stale FAIL fix

Lane SHAFIX37 (report/fix only, no QEMU/emulation, no builds/compiles;
Python harness runs only, `nice -n 10 timeout 60`, <=60s each; scratch
only `tmp/phase-shafix37/`, removed at end; git read-only). ONLY edited:
`scripts/test-push76.py`, `scripts/test-genfw2.py`,
`scripts/test-feedrestore6.py`. Sibling SHAFIX36 files untouched:
`scripts/test-feedrestore7.py`, `scripts/test-release6.py`,
`scripts/test-push78.py`. Evidence: `logs/phase-shafix37-*.log`,
never staged by this lane.

## HEAD start/end

- HEAD start: `d3881cfd61eace21e6a2bb939c3215f6222a7639`
  (`logs/phase-shafix37-head-start.log`).
- HEAD end: `8cd976b6dcdb02047c42cb3d1fbf5422646d4262`
  (`logs/phase-shafix37-cleanup.log`). A sibling landing moved HEAD
  mid-lane (observed between the push76 seed run and post-cleanup);
  `remote-eq-HEAD` PASSed at `d3881cf...` in repro/post-fix/post-cleanup
  push76 runs and at `8cd976b...` post-cleanup. The push76 seed run
  straddled the landing and also failed `remote-eq-HEAD` (see §4).

## 1. Repro (pre-edit, verbatim fails, at `d3881cf...`)

`nice -n 10 timeout 60 python3 scripts/test-push76.py` -> rc1
(`logs/phase-shafix37-repro-push76.log`; `remote-eq-HEAD` PASS here,
unlike the mid-landing second fail in HEALTH14):

```
FAIL excluded-absent-tree bad=['ASSETS5-AUDIT.md', 'DISKGUARD2-AUDIT.md', 'FEEDRESTORE6-AUDIT.md', 'GENFW2-AUDIT.md', 'HEALTH10-AUDIT.md', 'RELEASE5-AUDIT.md', 'scripts/test-assets5.py', 'scripts/test-diskguard2.py', 'scripts/test-feedrestore6.py', 'scripts/test-genfw2.py', 'scripts/test-health10.py', 'scripts/test-release5.py']
OVERALL FAIL (1 fail)
rc=1
```

`nice -n 10 timeout 60 python3 scripts/test-genfw2.py` -> rc1
(`logs/phase-shafix37-repro-genfw2.log`):

```
FAIL feed Source/C/bin ABSENT
FAIL feed bin/GenFw ABSENT
FAIL expected 8f dir ABSENT
RESULT FAIL fails=3
rc=1
```

`nice -n 10 timeout 60 python3 scripts/test-feedrestore6.py` -> rc1
(`logs/phase-shafix37-repro-feedrestore6.log`):

```
FAIL board sha256 == c9b5e82d (got e2485a67, size 972)
FAIL board size 991
FAIL board schema_version=2 count 1
FAIL mu_basecore-8f10084c ABSENT
FAIL found GenFw bin ABSENT
RESULT FAIL rc1 (5 failures)
rc=1
```

Matches HEALTH14-AUDIT.md FAIL-STATE rows verbatim for all three
(push76 12 bad + deterministic; genfw2 3 fails; feedrestore6 5 fails).

## 2. Classification + measurements

Method per SHAFIX33-AUDIT.md/SHAFIX35-AUDIT.md and sibling
SHAFIX36-AUDIT.md (`logs/phase-shafix37-tree-check.log`:
`git ls-tree -r --name-only <rev>` filtered by push76's own
`EXCLUDED_TREE_EXACT`/`EXCLUDED_TREE_TOKENS`/`EXCLUDED_TREE_PREFIXES`;
landing via `git log --diff-filter=A --format='%h %s' -1 -- <path>`;
live feed measured by listdir/stat only).

### push76 — class (a): excluded-absent-tree / HEAD-tree drift

- push76 (COMMIT `d5e45c14...`, PARENT `60420237...`): HEAD
  bad_count=12 (list in §1); COMMIT bad_count=0; PARENT bad_count=0.
  Per-token HEAD counts: FEEDRESTORE6=2, GENFW2=2, RELEASE5=2,
  ASSETS5=2, DISKGUARD2=2, HEALTH10=2, HANGSYNTH9=0; COMMIT=0 and
  PARENT=0 for every token. `config/a71.env` absent at HEAD and COMMIT.
- Landed later (descendants of COMMIT): `c877235` (FEEDRESTORE6/
  GENFW2/HEALTH10 pairs — 6 paths), `165af4d` (ASSETS5/RELEASE5
  pairs — 4 paths), `b968953` (DISKGUARD2 pair — 2 paths).
- The harness has the HEAD-tree exclusion assert (`tree = head_tree`,
  docstring "absent from HEAD tree"), so the SHAFIX33 snapshot-scope
  pattern applies: at landing HEAD == COMMIT, so COMMIT-tree scope
  restores exact landing-time semantics. Updating the exclusion lists
  would empty every token tuple except HANGSYNTH9/config — the check
  would assert (almost) nothing (SHAFIX33 option-1 verdict).

### genfw2 — class (b): stale live feed-state tokens (GENFW3 built)

Live measure (`logs/phase-shafix37-tree-check.log`): feeds listdir
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` only (TMPRM4-AUDIT.md:
"Feeds after: `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` only");
`Source/C/bin` is a dir (13 names incl. GenFw); `bin/GenFw` present,
size 335784; `mu_basecore-8f10084c` lexists, is a symlink to
`mu_basecore-89034cbb`, exists.

> GENFW3-AUDIT.md: "Target `.../mu_basecore-89034cbb/BaseTools/Source/C/bin/GenFw`:
> exists=True, size `335784` B (GENFW_SIZE=335784), exec=True
> (mode `0o100755`)"; "Via expected symlink path
> `.../mu_basecore-8f10084c/BaseTools/Source/C/bin/GenFw`: identical —
> exists=True, size 335784, exec=True". GENFW3-AUDIT.md:20: "sibling
> snapshot: symlink `8f10084c`→`89034cbb` + board revert".

GENFW2-AUDIT.md §5 note (via SHAFIX36): "after a §3 build lane produces
`bin/GenFw`, the §0/§6 bin-absent expectations must be updated in the
same change." Minimal token update to the measured-live value applies.
Sibling precedent: SHAFIX36 flipped the same ABSENT checks in
feedrestore7/release6 to PRESENT 335784B.

### feedrestore6 — class (b): stale live board + feed-state tokens

Live measure: board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191`
(= harness's own REVERT_SHA), size 972, `schema_version = 2` count 0;
8f symlink present as above; found GenFw bin present size 335784.

> GENFW3-AUDIT.md:37-39: "Board live (sibling revert re-verify):
> `/home/signalss/a71/UniXNU-sweet/board.toml` size 972, sha256
> `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191`,
> prefix `e2485a67`, `schema_version` count 0."
> FEEDRESTORE6-AUDIT.md:124: "Revert board to format 1 (remove
> `schema_version = 2` line) ... restores sha `e2485a67…`".

The harness's revert-reconstruction check already PASSes on exactly
e2485a67/972. Minimal live-token update to REVERT_SHA/972/count 0 +
8f PRESENT + GenFw PRESENT 335784B applies. Audit-content tokens
(incl. old BOARD_SHA `c9b5e82d...` in TOKENS, asserting
FEEDRESTORE6-AUDIT.md text) untouched and still PASS.

## 3. Edits (minimal, failing tokens only; full diff in cleanup log)

push76 snapshot-scope (SHAFIX33 pattern verbatim; no whitelist, diff,
blob-pin, or remote assert touched):

```diff
-    tree = head_tree
+    tree = commit_tree  # snapshot-scoped: absent at COMMIT (SHAFIX26 precedent)
```

push76 docstring: `absent from HEAD tree` -> `absent from COMMIT tree
(snapshot-scoped; HEAD-tree landed later in descendants)`. Check name
`excluded-absent-tree` and seed injection unchanged (seed path is
unioned into the checked tree, so `--seed` still FAILs).

genfw2 live feed checks:

```diff
-    chk(not os.path.exists(BASE+"/Source/C/bin"), "feed Source/C/bin ABSENT")
-    chk(not os.path.exists(BASE+"/Source/C/bin/GenFw"), "feed bin/GenFw ABSENT")
-    chk(not os.path.exists(EXP), "expected 8f dir ABSENT")
+    chk(os.path.isdir(BASE+"/Source/C/bin"), "feed Source/C/bin PRESENT")
+    chk(os.path.isfile(BASE+"/Source/C/bin/GenFw") and os.path.getsize(BASE+"/Source/C/bin/GenFw")==335784, "feed bin/GenFw PRESENT 335784B")
+    chk(os.path.lexists(EXP) and os.path.exists(EXP), "expected 8f dir PRESENT")
```

feedrestore6 live board/feed checks:

```diff
-    chk(sha == BOARD_SHA, f'board sha256 == {BOARD_SHA[:8]} (got {sha[:8]}, size {len(data)})')
-    chk(len(data) == 991, 'board size 991')
+    chk(sha == REVERT_SHA, f'board sha256 == {REVERT_SHA[:8]} (got {sha[:8]}, size {len(data)})')
+    chk(len(data) == 972, 'board size 972')
-    chk(sum(1 for l in lines if l.strip() == 'schema_version = 2') == 1, 'board schema_version=2 count 1')
+    chk(sum(1 for l in lines if l.strip() == 'schema_version = 2') == 0, 'board schema_version=2 count 0')
-    chk(not (FEEDS / 'mu_basecore-8f10084c').exists(), 'mu_basecore-8f10084c ABSENT')
+    chk((FEEDS / 'mu_basecore-8f10084c').exists(), 'mu_basecore-8f10084c PRESENT')
-    chk(not (found / 'BaseTools/Source/C/bin/GenFw').exists(), 'found GenFw bin ABSENT')
+    chk((found / 'BaseTools/Source/C/bin/GenFw').exists() and (found / 'BaseTools/Source/C/bin/GenFw').stat().st_size == 335784, 'found GenFw bin PRESENT 335784B')
```

## 4. Harness results

| Run | Result | Log |
|---|---|---|
| pre-edit repro push76 | FAIL rc1, sole `excluded-absent-tree` (12 bad) | `logs/phase-shafix37-repro-push76.log` |
| pre-edit repro genfw2 | FAIL rc1, 3 fails (§1) | `logs/phase-shafix37-repro-genfw2.log` |
| pre-edit repro feedrestore6 | FAIL rc1, 5 fails (§1) | `logs/phase-shafix37-repro-feedrestore6.log` |
| post-edit push76 | PASS rc0, `OVERALL PASS (0 fail)` | `logs/phase-shafix37-harness-push76.log` |
| post-edit genfw2 | PASS rc0, `RESULT PASS fails=0` | `logs/phase-shafix37-harness-genfw2.log` |
| post-edit feedrestore6 | PASS rc0, `RESULT PASS` | `logs/phase-shafix37-harness-feedrestore6.log` |
| `--seed config` push76 (built-in seed present, used: injects `config/a71.env`) | FAIL rc1 expected, `FAIL excluded-absent-tree bad=['config/a71.env']` plus `FAIL remote-eq-HEAD` from the mid-lane HEAD move `d3881cf...`->`8cd976b...` during this run (remote==HEAD PASSed pre/post) | `logs/phase-shafix37-seed-push76.log` |
| `--seed` genfw2 (built-in seed present, used: flips audit token) | FAIL rc1 expected, `SEED_RESULT rc=1 expected=1`, production untouched | `logs/phase-shafix37-seed-genfw2.log` |
| `--seed` feedrestore6 (built-in seed present, used: flips verdict token) | FAIL rc1 expected, `SEED RESULT FAIL rc1 expected (1 failures)`, production unchanged | `logs/phase-shafix37-seed-feedrestore6.log` |
| post-cleanup push76 | PASS rc0, `OVERALL PASS (0 fail)` at `8cd976b...` | `logs/phase-shafix37-harness-postcleanup-push76.log` |
| post-cleanup genfw2 | PASS rc0, `RESULT PASS fails=0` | `logs/phase-shafix37-harness-postcleanup-genfw2.log` |
| post-cleanup feedrestore6 | PASS rc0, `RESULT PASS` | `logs/phase-shafix37-harness-postcleanup-feedrestore6.log` |

## Cleanup

- `tmp/phase-shafix37/` removed, verified absent (`SCRATCH_ABSENT_OK`,
  `logs/phase-shafix37-cleanup.log`, which also carries the full
  `git diff` of the three edited files and HEAD-end). The genfw2/
  feedrestore6 harnesses' own empty seed scratch dirs
  `tmp/phase-genfw2/`, `tmp/phase-feedrestore6/` (created by their
  built-in `--seed`, seed files removed by the harnesses) were also
  removed.
- Deliverables only: `scripts/test-push76.py`, `scripts/test-genfw2.py`,
  `scripts/test-feedrestore6.py` (all edited), `SHAFIX37-AUDIT.md`,
  `logs/phase-shafix37-*.log` (head-start, repro-push76, repro-genfw2,
  repro-feedrestore6, tree-check, harness-push76, harness-genfw2,
  harness-feedrestore6, seed-push76, seed-genfw2, seed-feedrestore6,
  harness-postcleanup-push76, harness-postcleanup-genfw2,
  harness-postcleanup-feedrestore6, cleanup).
