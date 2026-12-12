# SHAFIX12 audit — test-push32.py + test-push33.py stale-token fixes (host-only)

Lane SHAFIX12 (J2-light). Host-only harness edits, ONLY the 2 chosen
`scripts/test-*.py` edited; no QEMU, no builds/compiles, no mutating git
ops (harness-internal read-only `git show/ls-tree/ls-remote` only).
Scratch only `tmp/phase-shafix12/`, deleted at end, verified absent
(`logs/phase-shafix12-cleanup.log`).

Selection: continue HARNSWEEP stale order after SHAFIX11FINISH
(`test-push30.py`/`test-push31.py` done, HEAD `cfeacfc8…`); excluded
fixed set (`test-push18..31` etc.) untouched. Next two in order
(HARNSWEEP `logs/phase-harnsweep-rc.log` lines 126/127)
= `test-push32.py`, `test-push33.py`. Candidates checked: 2 (both stale
FAIL confirmed; no PASS-fixed / missing-fixture/env skips needed).
HEAD start=end=`cfeacfc83f6a43bb1a49687581e8466df8a38c45`
(`logs/phase-shafix12-head-{start,end}.log`). Ground truth (HEAD blob
`7b45ef9c…`, same SHAFIX10 pattern): worktree + `git show
HEAD:scripts/stage-drivers.py` sha256
`7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`;
COMMIT blobs (push32 `354b9fe…`, push33 `4a2e969…`) stage-drivers
`db6c118e…5831` (unchanged, PASS pre-fix), check-acpi `1a70f677…7ad48`,
fd11 `f047066b…695e` (HEAD+COMMIT, PASS pre-fix)
(`logs/phase-shafix12-groundtruth.log`).

## Repro (pre-fix, verbatim, rc=1 both, 2 fails each)

`logs/phase-shafix12-repro-test-push32.log`:
```
FAIL stage-drivers-sha-git-show-HEAD 7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39
FAIL excluded-absent-tree bad=['GUIDE5-AUDIT.md', 'README3-AUDIT.md', 'acpi/APCENSUS-AUDIT.md', 'acpi/DEVSWEEP-AUDIT.md', 'acpi/GPUWIN-AUDIT.md', 'acpi/HANGSYNTH-AUDIT.md', 'acpi/HANGSYNTH2-AUDIT.md', 'acpi/HANGSYNTH3-AUDIT.md', 'acpi/PAGEASSERT-AUDIT.md', 'scripts/test-apcensus.py', 'scripts/test-devsweep.py', 'scripts/test-gpuwin.py', 'scripts/test-guide5.py', 'scripts/test-hangsynth.py', 'scripts/test-hangsynth2.py', 'scripts/test-hangsynth3.py', 'scripts/test-pageassert.py', 'scripts/test-pilpgmrecover.py', 'scripts/test-readme3.py']
OVERALL FAIL (2 fail)
```

`logs/phase-shafix12-repro-test-push33.log`:
```
FAIL stage-drivers-sha-git-show-HEAD 7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39
FAIL excluded-absent-tree bad=['GUIDE5-AUDIT.md', 'acpi/APCENSUS-AUDIT.md', 'acpi/DEVSWEEP-AUDIT.md', 'acpi/HANGSYNTH-AUDIT.md', 'acpi/HANGSYNTH2-AUDIT.md', 'acpi/HANGSYNTH3-AUDIT.md', 'acpi/PAGEASSERT-AUDIT.md', 'scripts/test-apcensus.py', 'scripts/test-devsweep.py', 'scripts/test-guide5.py', 'scripts/test-hangsynth.py', 'scripts/test-hangsynth2.py', 'scripts/test-hangsynth3.py', 'scripts/test-pageassert.py', 'scripts/test-pilpgmrecover.py']
OVERALL FAIL (2 fail)
```

## Fixes (minimal, SHAFIX5/10 pattern, both files)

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

| Run | push32 | push33 | Logs |
|---|---|---|---|
| default post-fix | PASS rc0 | PASS rc0 | `logs/phase-shafix12-harness-push{32,33}.log` |
| seed (`--seed config/a71.env`) | FAIL rc1 expected | FAIL rc1 expected | `logs/phase-shafix12-seed-push{32,33}.log` |
| default post-cleanup | PASS rc0 | PASS rc0 | `…-harness-push{32,33}-postclean.log` |
| seed post-cleanup | FAIL rc1 expected | FAIL rc1 expected | `…-seed-push{32,33}-postclean.log` |

Seed detail both: `FAIL excluded-absent-tree bad=['config/a71.env']`.

## Cleanup / NO-QEMU

- `tmp/phase-shafix12/` deleted, verified absent; no
  `tmp/phase-push32|33/` created (`logs/phase-shafix12-cleanup.log`).
  Post-cleanup runs above after deletion.
- Harnesses invoke only read-only git; no QEMU/build invoked.
- Deliverables: edited `scripts/test-push32.py`, `scripts/test-push33.py`,
  this audit, `logs/phase-shafix12-*.log` (head-start/end, groundtruth,
  repro ×2, harness ×2, seed ×2, postclean harness/seed ×4, cleanup).
