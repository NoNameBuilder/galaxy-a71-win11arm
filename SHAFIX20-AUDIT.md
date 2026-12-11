# SHAFIX20 audit — test-push48.py + test-push49.py stale-token fixes (host-only)

Lane SHAFIX20 (light). Host-only harness edits, ONLY the 2 chosen
`scripts/test-*.py` edited; no QEMU, no builds/compiles, no mutating git
ops (harness-internal read-only `git show/ls-tree/ls-remote` only).
Scratch only `tmp/phase-shafix20/`, deleted at end, verified absent
(`logs/phase-shafix20-cleanup.log`).

Selection: continue HARNSWEEP stale order after SHAFIX17
(`test-push42.py`/`test-push43.py`), SHAFIX18 (`test-push44.py`/
`test-push45.py`), SHAFIX19 (`test-push46.py`/`test-push47.py` — fixed
set excluded regardless of snapshot state). Candidates checked: 5
(`test-push48.py`…`test-push52.py`; 48/49 stale FAIL rc1, 50 PASS rc0,
51 stale FAIL rc1, 52 PASS rc0 — `logs/phase-shafix20-candidates.log`).
Next two in order = `test-push48.py`, `test-push49.py`.
HEAD start=`4f6ddfae39710200061daa04dc6ef0f4a76c800b`,
end=`99327f32d3b22ee8fb933e1d7406d0814140bbd0` (concurrent sibling
pushes moved HEAD mid-lane; post-cleanup runs re-verified PASS at
end HEAD)
(`logs/phase-shafix20-head-{start,end}.log`). Ground truth (HEAD blob
`7b45ef9c…`, same SHAFIX10 pattern): worktree + `git show
HEAD:scripts/stage-drivers.py` sha256
`7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`;
COMMIT blobs (push48 `afeb3279…`, push49 `2cc24e62…`) stage-drivers
both `7b45ef9c…db39` (= HEAD, PASS pre-fix HEAD+COMMIT — SHAFIX17
push43 lesson, no HEAD/COMMIT split needed), check-acpi
`1a70f677…7ad48`, fd11 `f047066b…695e` (HEAD+COMMIT, PASS pre-fix)
(`logs/phase-shafix20-groundtruth.log`).

## Repro (pre-fix, verbatim, rc=1 both)

`logs/phase-shafix20-repro-test-push48.log`:
```
FAIL excluded-absent-tree bad=['README5-AUDIT.md', 'SHAFIX9-AUDIT.md', 'scripts/test-readme5.py', 'scripts/test-releasespec.py']
OVERALL FAIL (1 fail)
```

`logs/phase-shafix20-repro-test-push49.log`:
```
FAIL excluded-absent-tree bad=['PREFLIGHT-AUDIT.md', 'README5-AUDIT.md', 'SHAFIX10-AUDIT.md', 'acpi/BOOTMGR-AUDIT.md', 'scripts/test-bootmgr.py', 'scripts/test-preflight.py', 'scripts/test-readme5.py']
OVERALL FAIL (1 fail)
```

## Fixes (minimal, SHAFIX10 pattern)

Both: `excluded-absent-tree`: `tree = head_tree` → `tree = commit_tree`
(+2-line comment): exclusions held at push time; HEAD tree
legitimately carries later-pushed lane files. Seed still injects
into checked tree. Stage `STAGE_DRIVERS_SHA` (`7b45ef9c…`) already
correct for both HEAD and COMMIT blobs (see Ground truth), so no
HEAD-blob pin split needed.

Untouched: COMMIT/PARENT, stage/check-acpi/fd11 HEAD+COMMIT sha checks,
whitelist/diff asserts, excluded sets, blob-size, remote==HEAD.

## Verification (nice -n 10, timeout 120s)

| Run | push48 | push49 | Logs |
|---|---|---|---|
| default post-fix | PASS rc0 | PASS rc0 | `logs/phase-shafix20-harness-push{48,49}.log` |
| seed (`--seed config/a71.env`) | FAIL rc1 expected | FAIL rc1 expected | `logs/phase-shafix20-seed-push{48,49}.log` |
| default post-cleanup | PASS rc0 | PASS rc0 | `…-harness-push{48,49}-postclean.log` |
| seed post-cleanup | FAIL rc1 expected | FAIL rc1 expected | `…-seed-push{48,49}-postclean.log` |

Seed detail both: `FAIL excluded-absent-tree bad=['config/a71.env']`.

## Cleanup / NO-QEMU

- `tmp/phase-shafix20/` deleted, verified absent; no
  `tmp/phase-push48|49/` created (`logs/phase-shafix20-cleanup.log`).
  Post-cleanup runs above after deletion.
- Harnesses invoke only read-only git; no QEMU/build invoked.
- Deliverables: edited `scripts/test-push48.py`, `scripts/test-push49.py`,
  this audit, `logs/phase-shafix20-*.log` (head-start/end, groundtruth,
  repro ×5 candidates 48–52, harness ×2, seed ×2, postclean harness/seed ×4,
  cleanup).
