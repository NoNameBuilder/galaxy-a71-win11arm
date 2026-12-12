# SHAFIX13 audit — test-push34.py + test-push35.py stale-token fixes (host-only)

Lane SHAFIX13 (J2-light). Host-only harness edits, ONLY the 2 chosen
`scripts/test-*.py` edited; no QEMU, no builds/compiles, no mutating git
ops (harness-internal read-only `git show/ls-tree/ls-remote` only).
Scratch only `tmp/phase-shafix13/`, deleted at end, verified absent
(`logs/phase-shafix13-cleanup.log`).

Selection: continue HARNSWEEP stale order after SHAFIX12
(`test-push32.py`/`test-push33.py` done, HEAD `cfeacfc8…`); excluded
fixed set (`test-push18..33` etc.) untouched. Next two in order
= `test-push34.py`, `test-push35.py`. Candidates checked: 2 (both stale
FAIL confirmed; no PASS-fixed / missing-fixture/env skips needed).
HEAD start=end=`cfeacfc83f6a43bb1a49687581e8466df8a38c45`
(`logs/phase-shafix13-head-{start,end}.log`). Ground truth (HEAD blob
`7b45ef9c…`, same SHAFIX10 pattern): worktree + `git show
HEAD:scripts/stage-drivers.py` sha256
`7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`;
COMMIT blobs (push34 `ddbdd13…`, push35 `41e8b03…`) stage-drivers
`db6c118e…5831` (unchanged, PASS pre-fix), check-acpi `1a70f677…7ad48`,
fd11 `f047066b…695e` (HEAD+COMMIT, PASS pre-fix)
(`logs/phase-shafix13-groundtruth.log`).

## Repro (pre-fix, verbatim, rc=1 both, 2 fails each)

`logs/phase-shafix13-repro-test-push34.log`:
```
FAIL stage-drivers-sha-git-show-HEAD 7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39
FAIL excluded-absent-tree bad=['GUIDE5-AUDIT.md', 'acpi/DEVSWEEP-AUDIT.md', 'acpi/FALSEASSERT-AUDIT.md', 'acpi/FBSERIAL-AUDIT.md', 'acpi/HOBPOOL-AUDIT.md', 'acpi/PAGEASSERT-AUDIT.md', 'acpi/WLANWIN-AUDIT.md', 'scripts/test-devsweep.py', 'scripts/test-falseassert.py', 'scripts/test-fbserial.py', 'scripts/test-guide5.py', 'scripts/test-hobpool.py', 'scripts/test-pageassert.py', 'scripts/test-pilpgmrecover.py', 'scripts/test-wlanwin.py']
OVERALL FAIL (2 fail)
```

`logs/phase-shafix13-repro-test-push35.log`:
```
FAIL stage-drivers-sha-git-show-HEAD 7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39
FAIL excluded-absent-tree bad=['BISECTFIX-AUDIT.md', 'acpi/CNTVCT-AUDIT.md', 'acpi/DEVSWEEP-AUDIT.md', 'acpi/FALSEASSERT-AUDIT.md', 'acpi/HOBPOOL-AUDIT.md', 'acpi/WLANWIN-AUDIT.md', 'scripts/test-cntvct.py', 'scripts/test-devsweep.py', 'scripts/test-falseassert.py', 'scripts/test-hobpool.py', 'scripts/test-pilpgmrecover.py', 'scripts/test-wlanwin.py']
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

| Run | push34 | push35 | Logs |
|---|---|---|---|
| default post-fix | PASS rc0 | PASS rc0 | `logs/phase-shafix13-harness-push{34,35}.log` |
| seed (`--seed config/a71.env`) | FAIL rc1 expected | FAIL rc1 expected | `logs/phase-shafix13-seed-push{34,35}.log` |
| default post-cleanup | PASS rc0 | PASS rc0 | `…-harness-push{34,35}-postclean.log` |
| seed post-cleanup | FAIL rc1 expected | FAIL rc1 expected | `…-seed-push{34,35}-postclean.log` |

Seed detail both: `FAIL excluded-absent-tree bad=['config/a71.env']`.

## Cleanup / NO-QEMU

- `tmp/phase-shafix13/` deleted, verified absent; no
  `tmp/phase-push34|35/` created (`logs/phase-shafix13-cleanup.log`).
  Post-cleanup runs above after deletion.
- Harnesses invoke only read-only git; no QEMU/build invoked.
- Deliverables: edited `scripts/test-push34.py`, `scripts/test-push35.py`,
  this audit, `logs/phase-shafix13-*.log` (head-start/end, groundtruth,
  repro ×2, harness ×2, seed ×2, postclean harness/seed ×4, cleanup).
