# SHAFIX36-AUDIT — test-feedrestore7/test-release6/test-push78 stale FAIL fix

Lane SHAFIX36 (report/fix only, no QEMU/emulation, no builds/compiles;
Python harness runs only, `nice -n 10 timeout 60`, <=60s each; scratch
only `tmp/phase-shafix36/`, removed at end; git read-only). ONLY edited:
`scripts/test-feedrestore7.py`, `scripts/test-release6.py`,
`scripts/test-push78.py`. Sibling in-flight files untouched:
`scripts/test-push76.py`, `scripts/test-genfw2.py`,
`scripts/test-feedrestore6.py`. Evidence: `logs/phase-shafix36-*.log`,
never staged by this lane.

## HEAD start/end

- HEAD start: `b968953cc8d13b14f8e41f26eef5221f55cf2819`
  (`logs/phase-shafix36-head-start.log`).
- HEAD end: `d3881cfd61eace21e6a2bb939c3215f6222a7639`
  (`logs/phase-shafix36-cleanup.log`). A sibling landing moved HEAD
  mid-lane (observed between the push78 post-fix run at `b968953...`
  and its seed run at `d3881cf...`); `remote-eq-HEAD` PASSed at both
  HEADs and in every push78 run this lane, so no rerun was triggered.

## 1. Repro (pre-edit, verbatim fails, at `b968953...`)

`nice -n 10 timeout 60 python3 scripts/test-feedrestore7.py` -> rc1
(`logs/phase-shafix36-repro-feedrestore7.log`):

```
FAIL GenFw bin via expected ABSENT
FAIL GenFw bin dir via expected ABSENT
RESULT FAIL rc1 (2 failures)
rc=1
```

`nice -n 10 timeout 60 python3 scripts/test-release6.py` -> rc1, sole
live fail (`logs/phase-shafix36-repro-release6.log`; all other checks PASS):

```
FAIL  live L2 GenFw bin ABSENT via expected
RESULT FAIL: 1 checks failed
rc=1
```

`nice -n 10 timeout 60 python3 scripts/test-push78.py` -> rc1, sole fail
(`logs/phase-shafix36-repro-push78.log`; `remote-eq-HEAD` PASS at
`b968953...`):

```
FAIL excluded-absent-tree bad=['DISKGUARD2-AUDIT.md', 'FEEDRESTORE7-AUDIT.md', 'RELEASE6-AUDIT.md', 'SHAFIX34-AUDIT.md', 'SHAFIX35-AUDIT.md', 'STATUS5-AUDIT.md', 'scripts/test-diskguard2.py', 'scripts/test-feedrestore7.py', 'scripts/test-release6.py', 'scripts/test-status5.py']
OVERALL FAIL (1 fail)
rc=1
```

Matches HEALTH13-AUDIT.md FAIL-STATE rows verbatim for feedrestore7
(2 fails) and release6 (1 fail). push78 same sole-fail shape, now
10 bad vs HEALTH13's 6: the DISKGUARD2 and RELEASE6 pairs landed
since, in `b968953`.

## 2. Classification + measurements

### push78 — class (a): excluded-absent-tree / HEAD-tree drift

Method per SHAFIX33-AUDIT.md/SHAFIX35-AUDIT.md (`logs/phase-shafix36-tree-check.log`:
`git ls-tree -r --name-only <rev>` filtered by the harness's own
`EXCLUDED_TREE_EXACT`/`EXCLUDED_TREE_TOKENS`/`EXCLUDED_TREE_PREFIXES`;
landing via `git log --diff-filter=A --format='%h %s' -1 -- <path>`).

- push78 (COMMIT `c8772353...`, PARENT `165af4d2...`): HEAD
  bad_count=10 (list in §1); COMMIT bad_count=0; PARENT bad_count=0.
  Per-token HEAD counts: SHAFIX34=1, SHAFIX35=1, FEEDRESTORE7=2,
  DISKGUARD2=2, RELEASE6=2, STATUS5=2, HEALTH12=0; COMMIT=0 and
  PARENT=0 for every token. `config/a71.env` absent at HEAD and COMMIT.
- Landed later (descendants of COMMIT): `4d90315` (FEEDRESTORE7 pair,
  SHAFIX34-AUDIT.md, SHAFIX35-AUDIT.md, STATUS5 pair — 6 paths, the
  HEALTH13 set) and `b968953` (DISKGUARD2/RELEASE6 pairs — 4 paths).
- The harness has the HEAD-tree exclusion assert (`tree = head_tree`,
  docstring "absent from HEAD tree"), so the SHAFIX33 snapshot-scope
  pattern applies: at landing HEAD == COMMIT, so COMMIT-tree scope
  restores exact landing-time semantics. Updating the exclusion lists
  would empty every token tuple except HEALTH12/config — the check
  would assert (almost) nothing.

### feedrestore7 + release6 — class (b): other stale token (file landed)

Both fail only on the live GenFw-bin ABSENT expectation. GENFW3
deliberately produced that binary after both audits' snapshots:

> GENFW3-AUDIT.md: "Target `.../mu_basecore-89034cbb/BaseTools/Source/C/bin/GenFw`:
> exists=True, size `335784` B (GENFW_SIZE=335784), exec=True
> (mode `0o100755`)"; "Via expected symlink path
> `.../mu_basecore-8f10084c/BaseTools/Source/C/bin/GenFw`: identical —
> exists=True, size 335784, exec=True".

Measured live this lane (`logs/phase-shafix36-tree-check.log`):
via expected path `exists=True lexists=True is_file=True size=335784
exec_usr=True mode=0o100755`, bin dir present (13 names incl. GenFw),
magic `7f454c46`. Successor precedent: `scripts/test-release7.py:177-178`
already asserts `live L2 GenFw bin PRESENT 335784B via expected`.
GENFW2-AUDIT.md §5 note: "after a §3 build lane produces `bin/GenFw`,
the §0/§6 bin-absent expectations must be updated in the same change."
Minimal token update to the measured-live value applies. Historical
audit-content ABSENT tokens in release6 (CHAIN-L2 etc.) are untouched:
they assert the RELEASE6-AUDIT.md text, which still reads ABSENT.

## 3. Edits (minimal, failing tokens only; full diff in cleanup log)

feedrestore7 live GenFw checks:

```diff
-    # GenFw via expected (absent per GENFW2)
-    chk(not (EXPECTED / 'BaseTools/Source/C/bin/GenFw').exists(), 'GenFw bin via expected ABSENT')
-    chk(not (EXPECTED / 'BaseTools/Source/C/bin').exists(), 'GenFw bin dir via expected ABSENT')
+    # GenFw via expected (present per GENFW3: compiled size 335784)
+    chk((EXPECTED / 'BaseTools/Source/C/bin/GenFw').exists() and (EXPECTED / 'BaseTools/Source/C/bin/GenFw').stat().st_size == 335784, 'GenFw bin via expected PRESENT 335784B')
+    chk((EXPECTED / 'BaseTools/Source/C/bin').is_dir(), 'GenFw bin dir via expected PRESENT')
```

release6 live L2 check (same token form as test-release7.py):

```diff
-    chk(not os.path.lexists(gf), "live L2 GenFw bin ABSENT via expected")
+    chk(os.path.lexists(gf) and gf.exists() and gf.stat().st_size == 335784,
+        "live L2 GenFw bin PRESENT 335784B via expected")
```

push78 snapshot-scope (SHAFIX33 pattern verbatim; no whitelist,
diff, blob-pin, or remote assert touched):

```diff
-    tree = head_tree
+    tree = commit_tree  # snapshot-scoped: absent at COMMIT (SHAFIX26 precedent)
```

push78 docstring: `in-flight exclusions absent from HEAD tree` ->
`in-flight exclusions absent from COMMIT tree (snapshot-scoped;
HEAD-tree landed later in descendants)`. Check name
`excluded-absent-tree` and seed injection unchanged (seed path is
unioned into the checked tree, so `--seed` still FAILs).

## 4. Harness results

| Run | Result | Log |
|---|---|---|
| pre-edit repro feedrestore7 | FAIL rc1, 2 fails (§1) | `logs/phase-shafix36-repro-feedrestore7.log` |
| pre-edit repro release6 | FAIL rc1, sole live L2 fail (§1) | `logs/phase-shafix36-repro-release6.log` |
| pre-edit repro push78 | FAIL rc1, sole `excluded-absent-tree` (10 bad) | `logs/phase-shafix36-repro-push78.log` |
| post-edit feedrestore7 | PASS rc0, `RESULT PASS` | `logs/phase-shafix36-harness-feedrestore7.log` |
| post-edit release6 | PASS rc0, `RESULT PASS` | `logs/phase-shafix36-harness-release6.log` |
| post-edit push78 | PASS rc0, `OVERALL PASS (0 fail)` | `logs/phase-shafix36-harness-push78.log` |
| `--seed` feedrestore7 (built-in seed present, used: flips audit target token) | FAIL rc1 expected, `SEED RESULT FAIL rc1 expected (1 failures)` | `logs/phase-shafix36-seed-feedrestore7.log` |
| `--seed` release6 (built-in seed present, used: flips CHAIN token) | FAIL rc1 expected, `RESULT FAIL (seed expected): 2 checks failed` | `logs/phase-shafix36-seed-release6.log` |
| `--seed config` push78 (built-in seed present, used: injects `config/a71.env`) | FAIL rc1 expected, sole fail `FAIL excluded-absent-tree bad=['config/a71.env']`, `OVERALL FAIL (1 fail)` | `logs/phase-shafix36-seed-push78.log` |
| post-cleanup feedrestore7 | PASS rc0, `RESULT PASS` | `logs/phase-shafix36-harness-postcleanup-feedrestore7.log` |
| post-cleanup release6 | PASS rc0, `RESULT PASS` | `logs/phase-shafix36-harness-postcleanup-release6.log` |
| post-cleanup push78 | PASS rc0, `OVERALL PASS (0 fail)` | `logs/phase-shafix36-harness-postcleanup-push78.log` |

## Cleanup

- `tmp/phase-shafix36/` removed, verified absent (`SCRATCH_ABSENT_OK`,
  `logs/phase-shafix36-cleanup.log`, which also carries the full
  `git diff` of the three edited files and HEAD-end). The feedrestore7
  harness's own empty seed scratch dir `tmp/phase-feedrestore7/`
  (created by its built-in `--seed`, seed file removed by the harness)
  was also removed; release6's seed scratch self-removed.
- Deliverables only: `scripts/test-feedrestore7.py`,
  `scripts/test-release6.py`, `scripts/test-push78.py` (all edited),
  `SHAFIX36-AUDIT.md`, `logs/phase-shafix36-*.log` (head-start,
  repro-feedrestore7, repro-release6, repro-push78, tree-check,
  harness-feedrestore7, harness-release6, harness-push78,
  seed-feedrestore7, seed-release6, seed-push78, cleanup,
  harness-postcleanup-feedrestore7, harness-postcleanup-release6,
  harness-postcleanup-push78).
