# SHAFIX14 audit — test-push36.py + test-push37.py stale-token fixes (host-only)

Lane SHAFIX14 (J2-light). Host-only harness edits, ONLY the 2 chosen
`scripts/test-*.py` edited; no QEMU, no builds/compiles, no mutating git
ops (harness-internal read-only `git show/ls-tree/ls-remote` only).
Scratch only `tmp/phase-shafix14/`, deleted at end, verified absent
(`logs/phase-shafix14-cleanup.log`).

Selection: continue HARNSWEEP stale order after SHAFIX13
(`test-push34.py`/`test-push35.py` done, HEAD `cfeacfc8…`); excluded
fixed set (`test-push18..35` etc.) and `test-prodreh`/build-sim/
clone-live untouched. Next two in order
= `test-push36.py`, `test-push37.py`. Candidates checked: 2 (both stale
FAIL confirmed; no PASS-fixed / missing-fixture/env skips needed).
HEAD start=`cfeacfc83f6a43bb1a49687581e8466df8a38c45`, end=`132016bfa5b0817cb228c2609276178027286b3a`
(`logs/phase-shafix14-head-{start,end}.log`); HEAD moved after
post-cleanup (other lane land) to `132016bf…`, both harnesses
re-verified PASS rc0 there (`…-postmove.log` ×2, stage blob still
`7b45ef9c…`). Ground truth (HEAD blob `7b45ef9c…`, same SHAFIX10 pattern):
worktree + `git show HEAD:scripts/stage-drivers.py` sha256
`7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`;
COMMIT blobs (push36 `fed0966…`, push37 `6ae2fbb…`) stage-drivers
`db6c118e…5831` (unchanged, PASS pre-fix), check-acpi `1a70f677…7ad48`,
fd11 `f047066b…695e` (HEAD+COMMIT, PASS pre-fix); excluded-tree
COMMIT bad=0 both, HEAD bad=9 (push36) / 7 (push37)
(`logs/phase-shafix14-groundtruth.log`).

## Repro (pre-fix, verbatim, rc=1 both, 2 fails each)

`logs/phase-shafix14-repro-test-push36.log`:
```
FAIL stage-drivers-sha-git-show-HEAD 7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39
FAIL excluded-absent-tree bad=['ASSERTSCANFIX-AUDIT.md', 'GUIDE3FIX-AUDIT.md', 'acpi/CAP128-AUDIT.md', 'acpi/GCD2357-AUDIT.md', 'acpi/PEPWIN-AUDIT.md', 'scripts/test-cap128.py', 'scripts/test-gcd2357.py', 'scripts/test-pepwin.py', 'scripts/test-pilpgmrecover.py']
OVERALL FAIL (2 fail)
```

`logs/phase-shafix14-repro-test-push37.log`:
```
FAIL stage-drivers-sha-git-show-HEAD 7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39
FAIL excluded-absent-tree bad=['acpi/CAP128-AUDIT.md', 'acpi/GCD2357-AUDIT.md', 'acpi/PEPWIN-AUDIT.md', 'scripts/test-cap128.py', 'scripts/test-gcd2357.py', 'scripts/test-pepwin.py', 'scripts/test-pilpgmrecover.py']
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
whitelist/diff asserts, excluded sets, blob-size, remote==HEAD,
bisectproto (push36) / assertscan (push37) HEAD-eq-worktree + subprocess
sub-checks (both PASS pre- and post-fix).

## Verification (nice -n 10, timeout 120s)

| Run | push36 | push37 | Logs |
|---|---|---|---|
| default post-fix | PASS rc0 | PASS rc0 | `logs/phase-shafix14-harness-push{36,37}.log` |
| seed (`--seed config/a71.env`) | FAIL rc1 expected | FAIL rc1 expected | `logs/phase-shafix14-seed-push{36,37}.log` |
| default post-cleanup | PASS rc0 | PASS rc0 | `…-harness-push{36,37}-postclean.log` |
| seed post-cleanup | FAIL rc1 expected | FAIL rc1 expected | `…-seed-push{36,37}-postclean.log` |
| default postmove (HEAD 132016bf…) | PASS rc0 | PASS rc0 | `…-harness-push{36,37}-postmove.log` |

Seed detail both: `FAIL excluded-absent-tree bad=['config/a71.env']`.

## Cleanup / NO-QEMU

- `tmp/phase-shafix14/` deleted, verified absent; no
  `tmp/phase-push36|37/` created (`logs/phase-shafix14-cleanup.log`).
  Post-cleanup runs above after deletion.
- Harnesses invoke only read-only git; no QEMU/build invoked.
- Deliverables: edited `scripts/test-push36.py`, `scripts/test-push37.py`,
  this audit, `logs/phase-shafix14-*.log` (head-start/end, groundtruth,
  repro ×2, harness ×2, seed ×2, postclean harness/seed ×4,
  postmove ×2, cleanup).
