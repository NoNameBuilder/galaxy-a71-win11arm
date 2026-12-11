# SHAFIX19 audit — test-push46.py + test-push47.py stale-token fixes (host-only)

Lane SHAFIX19 (light). Host-only harness edits, ONLY the 2 chosen
`scripts/test-*.py` edited; no QEMU, no builds/compiles, no mutating git
ops (harness-internal read-only `git show/ls-tree/ls-remote` only).
Scratch only `tmp/phase-shafix19/`, deleted at end, verified absent
(`logs/phase-shafix19-cleanup.log`).

Selection: continue HARNSWEEP stale order after SHAFIX16
(`test-push40.py`/`test-push41.py` done; push40–47 checked all stale FAIL
there); sibling SHAFIX17/18 snapshot-or-absent (at start: no
`SHAFIX17-AUDIT.md`/`SHAFIX18-AUDIT.md` in first glob, `tmp/phase-shafix18/`
present; both audits landed mid-lane, SHAFIX18 confirms push44/45 picks) —
`test-push42.py`/`test-push43.py` (SHAFIX17) and
`test-push44.py`/`test-push45.py` (SHAFIX18) excluded regardless; fixed set
through push45 untouched. Candidates checked: 7 (`test-push46.py`…
`test-push52.py`, the max-8 window — only 46–52 exist: 46–49 + 51 stale
FAIL rc1 pre-fix, 1 fail each, excluded-tree only; 50 + 52 PASS rc0 now,
skipped+noted; no env/fixture skips needed;
`logs/phase-shafix19-candidates.log`).
Next two in order = `test-push46.py`, `test-push47.py`.
HEAD start=`4f6ddfae39710200061daa04dc6ef0f4a76c800b` (post-cleanup PASS
there); HEAD end final=`99327f32d3b22ee8fb933e1d7406d0814140bbd0`
(sibling landings moved HEAD after post-cleanup; post-move runs pass all
but the untouched remote==HEAD assert, transiently FAIL while those local
commits are unpushed — known SHAFIX10 residual race, remote still
`4f6ddfae…`) (`logs/phase-shafix19-head-{start,end}.log`,
`…-harness-push{46,47}-postmove.log`).
Ground truth (HEAD blob `7b45ef9c…`, same SHAFIX10 pattern): worktree +
`git show HEAD:scripts/stage-drivers.py` sha256
`7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`;
COMMIT blobs (push46 `08268619…`, push47 `797086d3…`) stage-drivers
`7b45ef9c…db39` at both HEAD+COMMIT (push43 itself landed the DSDTFIX
stage change, see SHAFIX17/18; the older `db6c118e…` COMMIT blob is the
pre-push43 historical value retained in earlier harnesses — no split
needed here, stage PASS pre-fix), check-acpi `1a70f677…7ad48`,
fd11 `f047066b…695e` (HEAD+COMMIT, PASS pre-fix)
(`logs/phase-shafix19-groundtruth.log`).

## Repro (pre-fix, verbatim, rc=1 both, 1 fail each)

`logs/phase-shafix19-repro-test-push46.log`:
```
FAIL excluded-absent-tree bad=['HOSTGUIDE-AUDIT.md', 'HOSTGUIDE2-AUDIT.md', 'MEMMAPFD-AUDIT.md', 'SECLOGFD-AUDIT.md', 'acpi/HOBLINE-AUDIT.md', 'scripts/test-hobline.py', 'scripts/test-hostguide.py', 'scripts/test-hostguide2.py', 'scripts/test-memmapfd.py', 'scripts/test-seclogfd.py']
OVERALL FAIL (1 fail)
```

`logs/phase-shafix19-repro-test-push47.log`:
```
FAIL excluded-absent-tree bad=['HOSTGUIDE2-AUDIT.md', 'SECLOGFD-AUDIT.md', 'SHAFIX8-AUDIT.md', 'scripts/test-hostguide2.py', 'scripts/test-seclogfd.py']
OVERALL FAIL (1 fail)
```

## Fixes (minimal, SHAFIX10 pattern, both files)

1. `excluded-absent-tree`: `tree = head_tree` → `tree = commit_tree`
   (+2-line comment): exclusions held at push time; HEAD tree
   legitimately carries later-pushed lane files. Seed still injects
   into checked tree. Stage sha untouched (already `7b45ef9c…` for
   HEAD+COMMIT, verified above; no HEAD/COMMIT split needed).

Untouched: COMMIT/PARENT, stage/check-acpi/fd11 HEAD+COMMIT sha checks,
whitelist/diff asserts, excluded sets, blob-size, remote==HEAD.

## Verification (nice -n 10, timeout 120s)

| Run | push46 | push47 | Logs |
|---|---|---|---|
| default post-fix | PASS rc0 | PASS rc0 | `logs/phase-shafix19-harness-push{46,47}.log` |
| seed (`--seed config/a71.env`) | FAIL rc1 expected | FAIL rc1 expected | `logs/phase-shafix19-seed-push{46,47}.log` |
| default post-cleanup | PASS rc0 | PASS rc0 | `…-harness-push{46,47}-postclean.log` |
| seed post-cleanup | FAIL rc1 expected | FAIL rc1 expected | `…-seed-push{46,47}-postclean.log` |
| default post-move (HEAD `99327f32…`) | FAIL rc1 remote==HEAD only | FAIL rc1 remote==HEAD only | `…-harness-push{46,47}-postmove.log` |
| seed post-move | FAIL rc1 expected | FAIL rc1 expected | `…-seed-push{46,47}-postmove.log` |

Seed detail all runs: `FAIL excluded-absent-tree bad=['config/a71.env']`.
Post-move default detail both: `FAIL remote==HEAD remote=4f6ddfae3971
HEAD=99327f32d3b2` (sibling commits landed locally, not yet pushed; all
other checks incl. stage/excluded PASS at new HEAD).

## Cleanup / NO-QEMU

- `tmp/phase-shafix19/` deleted, verified absent; no
  `tmp/phase-push46|47/` created (`logs/phase-shafix19-cleanup.log`).
  Post-cleanup runs above after deletion.
- Harnesses invoke only read-only git; no QEMU/build invoked.
- Deliverables: edited `scripts/test-push46.py`, `scripts/test-push47.py`,
  this audit, `logs/phase-shafix19-*.log` (head-start/end, groundtruth,
  candidates, repro ×2, harness ×2, seed ×2, postclean harness/seed ×4,
  postmove harness/seed ×4, cleanup).
