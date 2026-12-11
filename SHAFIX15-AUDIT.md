# SHAFIX15 audit — test-push38.py + test-push39.py stale-token fixes (host-only)

Lane SHAFIX15 (J2-light). Host-only harness edits, ONLY the 2 chosen
`scripts/test-*.py` edited; no QEMU, no builds/compiles, no mutating git
ops (harness-internal read-only `git show/ls-tree/ls-remote` only).
Scratch only `tmp/phase-shafix15/`, deleted at end, verified absent
(`logs/phase-shafix15-cleanup.log`).

Selection: continue HARNSWEEP stale order after SHAFIX13
(`test-push34.py`/`test-push35.py` done, HEAD `cfeacfc8…`); sibling
SHAFIX14 snapshot-or-absent (at start: `tmp/phase-shafix14/` +
`logs/phase-shafix14-repro-test-push{36,37}.log`, no `SHAFIX14-AUDIT.md`
yet) — `test-push36.py`/`test-push37.py` excluded regardless; fixed set
through push35 untouched. Candidates checked: 8 (`test-push38.py`…
`test-push45.py`, all stale FAIL rc1 pre-fix, 2 fails each for 38–42,
1 fail — excluded-tree only — for 43–45; no PASS-now/env skips needed).
Next two in order = `test-push38.py`, `test-push39.py`.
HEAD start=end=`cfeacfc83f6a43bb1a49687581e8466df8a38c45`
(`logs/phase-shafix15-head-{start,end}.log`). Ground truth (HEAD blob
`7b45ef9c…`, same SHAFIX10 pattern): worktree + `git show
HEAD:scripts/stage-drivers.py` sha256
`7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`;
COMMIT blobs (push38 `9e3f7f92…`, push39 `91e00a73…`) stage-drivers
`db6c118e…5831` (unchanged, PASS pre-fix), check-acpi `1a70f677…7ad48`,
fd11 `f047066b…695e` (HEAD+COMMIT, PASS pre-fix)
(`logs/phase-shafix15-groundtruth.log`).

## Repro (pre-fix, verbatim, rc=1 both, 2 fails each)

`logs/phase-shafix15-repro-test-push38.log`:
```
FAIL stage-drivers-sha-git-show-HEAD 7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39
FAIL excluded-absent-tree bad=['HARNSWEEP-AUDIT.md', 'PRISTINEBUILD-AUDIT.md', 'acpi/EFIERR-AUDIT.md', 'acpi/PRTC2-AUDIT.md', 'acpi/SECASSERT-AUDIT.md', 'scripts/test-efierr.py', 'scripts/test-harnsweep.py', 'scripts/test-pilpgmrecover.py', 'scripts/test-pristinebuild.py', 'scripts/test-prtc2.py', 'scripts/test-secassert.py']
OVERALL FAIL (2 fail)
```

`logs/phase-shafix15-repro-test-push39.log`:
```
FAIL stage-drivers-sha-git-show-HEAD 7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39
FAIL excluded-absent-tree bad=['HARNSWEEP-AUDIT.md', 'PRISTINEBUILD-AUDIT.md', 'acpi/EFIERR-AUDIT.md', 'acpi/PMICRTC-AUDIT.md', 'acpi/SECASSERT-AUDIT.md', 'scripts/test-efierr.py', 'scripts/test-harnsweep.py', 'scripts/test-pilpgmrecover.py', 'scripts/test-pmicrtc.py', 'scripts/test-pristinebuild.py', 'scripts/test-secassert.py']
OVERALL FAIL (2 fail)
```

## Fixes (minimal, SHAFIX10 pattern, both files)

1. New `STAGE_DRIVERS_HEAD_SHA = 7b45ef9c…` (+supersession comment,
   docstring HEAD != COMMIT split) used only by
   `stage-drivers-sha-git-show-HEAD`; `STAGE_DRIVERS_SHA` (`db6c118e…`)
   retained for immutable COMMIT-blob check.
2. `excluded-absent-tree`: `tree = head_tree` → `tree = commit_tree`
   (+2-line comment): exclusions held at push time; HEAD tree
   legitimately carries later-pushed lane files. Seed still injects
   into checked tree.

Untouched: COMMIT/PARENT, check-acpi/fd11 HEAD+COMMIT sha checks,
whitelist/diff asserts, excluded sets, blob-size, remote==HEAD.

## Verification (nice -n 10, timeout 120s)

| Run | push38 | push39 | Logs |
|---|---|---|---|
| default post-fix | PASS rc0 | PASS rc0 | `logs/phase-shafix15-harness-push{38,39}.log` |
| seed (`--seed config/a71.env`) | FAIL rc1 expected | FAIL rc1 expected | `logs/phase-shafix15-seed-push{38,39}.log` |
| default post-cleanup | PASS rc0 | PASS rc0 | `…-harness-push{38,39}-postclean.log` |
| seed post-cleanup | FAIL rc1 expected | FAIL rc1 expected | `…-seed-push{38,39}-postclean.log` |

Seed detail both: `FAIL excluded-absent-tree bad=['config/a71.env']`.

## Cleanup / NO-QEMU

- `tmp/phase-shafix15/` deleted, verified absent; no
  `tmp/phase-push38|39/` created (`logs/phase-shafix15-cleanup.log`).
  Post-cleanup runs above after deletion.
- Harnesses invoke only read-only git; no QEMU/build invoked.
- Deliverables: edited `scripts/test-push38.py`, `scripts/test-push39.py`,
  this audit, `logs/phase-shafix15-*.log` (head-start/end, groundtruth,
  repro ×2, harness ×2, seed ×2, postclean harness/seed ×4, cleanup).
