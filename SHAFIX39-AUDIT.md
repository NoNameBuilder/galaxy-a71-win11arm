# SHAFIX39-AUDIT — test-push81/test-release8 stale FAIL fixes (HEALTH17)

Lane SHAFIX39 (report/fix only, no QEMU/emulation, no builds/compiles;
Python harness runs only, `nice -n 10 timeout 60`, <=60s each; scratch
only `tmp/phase-shafix39/`, removed at end; git read-only except edits).
ONLY edited: `scripts/test-push81.py`, `scripts/test-release8.py`.
Evidence: `logs/phase-shafix39-*.log`, never staged by this lane.

## HEAD start/end

- HEAD start: `61f97bdb203a8fbcf61cbb2268f463f811d12f4b`
  (`logs/phase-shafix39-head-start.log`).
- HEAD end: `61f97bdb203a8fbcf61cbb2268f463f811d12f4b`
  (`logs/phase-shafix39-cleanup.log`). No landing mid-lane;
  `remote-eq-HEAD` PASSed at `61f97b...` in every push81 run.

## 1. Repro (pre-edit, verbatim fails, at `61f97b2...`)

`nice -n 10 timeout 60 python3 scripts/test-push81.py` -> rc1
(`logs/phase-shafix39-repro-push81.log`):

```
FAIL excluded-absent-tree bad=['ASSETS6-AUDIT.md', 'HEALTH14-AUDIT.md', 'RELEASE8-AUDIT.md', 'SHAFIX36-AUDIT.md', 'scripts/test-assets6.py', 'scripts/test-health14.py', 'scripts/test-release8.py']
OVERALL FAIL (1 fail)
rc=1
```

`nice -n 10 timeout 60 python3 scripts/test-release8.py` -> rc1
(`logs/phase-shafix39-repro-release8.log`):

```
FAIL  live L4 r09rev ABSENT-BUILD (token as found)
FAIL  live L4 no r09-named out file in listdir
RESULT FAIL: 2 checks failed
rc=1
```

Matches HEALTH17-AUDIT.md FAIL-STATE rows verbatim, except push81 now
7 bad vs 6 there: `SHAFIX36-AUDIT.md` landed in descendant `61f97bd`
after HEALTH17 runs at `8cd976b...` (see §2). Sole fail push81;
sole 2 fails release8. `remote-eq-HEAD` PASSed in push81 repro.

## 2. Classification + measurements

Method per SHAFIX38-AUDIT.md (`logs/phase-shafix39-tree-check.log`:
`git ls-tree -r --name-only <rev>` filtered by push81's own
`EXCLUDED_TREE_EXACT`/`EXCLUDED_TREE_TOKENS`/`EXCLUDED_TREE_PREFIXES`;
landing via `git log --diff-filter=A --format='%h %s' -- <path>`;
live `out/` size+sha256 measured directly).

### push81 — class (a): excluded-absent-tree / HEAD-tree drift

- push81 (COMMIT `d3881cfd61eace21e6a2bb939c3215f6222a7639`, PARENT
  `b968953cc8d13b14f8e41f26eef5221f55cf2819`): HEAD bad_count=7 (§1);
  COMMIT bad_count=0; PARENT bad_count=0. Per-token HEAD counts:
  HEALTH14=2, RELEASE8=2, ASSETS6=2, SHAFIX36=1, R09FD4=0, GUIDE33=0,
  STATUS7=0; COMMIT=0 for every token. `config/a71.env` absent at
  HEAD, COMMIT and PARENT.
- Landed later (descendants of COMMIT): `8cd976b` (ASSETS6/HEALTH14/
  RELEASE8 pairs — 6 paths), `61f97bd` (SHAFIX36-AUDIT.md — 1 path).
- The harness has the HEAD-tree exclusion assert (`tree = head_tree`,
  docstring "absent from HEAD tree"), so the SHAFIX33/SHAFIX38
  snapshot-scope pattern applies: at landing HEAD == COMMIT, so
  COMMIT-tree scope restores exact landing-time semantics. Updating
  the exclusion lists would empty every token tuple except
  R09FD4/GUIDE33/STATUS7/config — the check would assert almost
  nothing (SHAFIX33 option-1 verdict, via SHAFIX38).

### release8 — class (b): L4 live-token drift (snapshot tokens unchanged)

- Sole fails are the live L4 pair (§1). Snapshot tokens in
  `RELEASE8-AUDIT.md` itself still PASS untouched, incl.
  `CHAIN-L4-R09-RETRY=ABSENT-BUILD`, `R09FD4-AUDIT.md` sibling
  `ABSENT at inventory snapshot`, `lexists=False` (full token sweep
  `ok` in repro log) — those describe the RELEASE8 snapshot and are
  not edited (editing them would require editing the audit, out of
  scope, and would break `TOKENS` presence).
- Live measured (`logs/phase-shafix39-tree-check.log` +
  `logs/phase-shafix39-head-start.log`):
  `out/Mu-a71-boot-r09rev.img` exists, size `1564672`, sha256
  `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`;
  out r09-named `['Mu-a71-boot-r09rev.img']`; out fd12-named `[]`
  (L5 still absent, live L5 check PASS untouched).
- Audit quote (R09FD4-AUDIT.md, Pack table):
  ``out/Mu-a71-boot-r09rev.img` | **1564672 B** |
  **`10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`**``
  — measured-live identical. Hence class (b): update live token to
  measured-live, not class (a) tree-drift (no git-tree assert fails
  in release8; whitelist/remote asserts untouched — release8 has a
  live `git tag -l` check only, PASS, untouched).

## 3. Edits (minimal; full diff in cleanup log)

push81 (SHAFIX38 push79/push80 pattern verbatim; no whitelist, diff,
blob-pin, or remote assert touched):

```diff
-    tree = head_tree
+    tree = commit_tree  # snapshot-scoped: absent at COMMIT (SHAFIX26 precedent)
```

Docstring: `absent from HEAD tree` -> `absent from COMMIT tree
(snapshot-scoped; HEAD-tree landed later in descendants)`. Check name
`excluded-absent-tree` and seed injection unchanged (seed path is
unioned into the checked tree, so `--seed config` still FAILs).

release8 (live L4 only; `TOKENS` snapshot list, seed flip, L5 and all
other live checks untouched):

```diff
-    chk(not os.path.lexists(ROOT / "out" / "Mu-a71-boot-r09rev.img"),
-        "live L4 r09rev ABSENT-BUILD (token as found)")
-    chk(not any("r09" in n.lower() for n in out_names),
-        "live L4 no r09-named out file in listdir")
+    r09 = ROOT / "out" / "Mu-a71-boot-r09rev.img"
+    chk(r09.exists() and r09.stat().st_size == 1564672
+        and hashlib.sha256(r09.read_bytes()).hexdigest()
+        == "10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d",
+        "live L4 r09rev PRESENT 1564672B sha 10cd638f (R09FD4-AUDIT.md live token)")
+    chk(any("r09" in n.lower() for n in out_names),
+        "live L4 r09-named out file in listdir")
```

Docstring: `L4 r09rev absent in out/ listdir` -> `L4 r09rev present in
out/ listdir (live 1564672B sha 10cd638f per R09FD4-AUDIT.md; audit
snapshot ABSENT-BUILD token unchanged)`. Seed still flips the audit
snapshot token `CHAIN-L4-R09-RETRY=ABSENT-BUILD` ->
`=PRESENT-BUILD` in a tmp copy, so `TOKENS` presence FAILs as required.

## 4. Harness results

| Run | Result | Log |
|---|---|---|
| pre-edit repro push81 | FAIL rc1, sole `excluded-absent-tree` (7 bad) | `logs/phase-shafix39-repro-push81.log` |
| pre-edit repro release8 | FAIL rc1, sole live L4 pair (2 checks) | `logs/phase-shafix39-repro-release8.log` |
| post-edit push81 | PASS rc0, `OVERALL PASS (0 fail)` | `logs/phase-shafix39-harness-push81.log` |
| post-edit release8 | PASS rc0, `RESULT PASS` | `logs/phase-shafix39-harness-release8.log` |
| `--seed config` push81 (built-in seed, injects `config/a71.env`) | FAIL rc1 expected, `FAIL excluded-absent-tree bad=['config/a71.env']` | `logs/phase-shafix39-seed-push81.log` |
| `--seed` release8 (built-in seed, flips snapshot L4 token in tmp copy) | FAIL rc1 expected, `FAIL token 'CHAIN-L4-R09-RETRY=ABSENT-BUILD' present` | `logs/phase-shafix39-seed-release8.log` |
| post-cleanup push81 | PASS rc0, `OVERALL PASS (0 fail)` at `61f97b...` | `logs/phase-shafix39-harness-postcleanup-push81.log` |
| post-cleanup release8 | PASS rc0, `RESULT PASS` | `logs/phase-shafix39-harness-postcleanup-release8.log` |

## Cleanup

- `tmp/phase-shafix39/` removed, verified absent (`SCRATCH_ABSENT_OK`,
  `logs/phase-shafix39-cleanup.log`, which also carries the full
  `git diff` of the two edited files and HEAD-end). Harness-internal
  seed dir `tmp/phase-release8/` likewise absent after seed (checked
  in cleanup log; harness removes its seed copy itself).
- Deliverables only: `scripts/test-push81.py`, `scripts/test-release8.py`
  (both edited), `SHAFIX39-AUDIT.md`, `logs/phase-shafix39-*.log`
  (head-start, repro-push81, repro-release8, tree-check, harness-push81,
  harness-release8, seed-push81, seed-release8,
  harness-postcleanup-push81, harness-postcleanup-release8, cleanup).
