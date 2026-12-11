# SHAFIX16 audit — test-push40.py + test-push41.py stale-token fixes (host-only)

Lane SHAFIX16 (light). Host-only harness edits, ONLY the 2 chosen
`scripts/test-*.py` edited; no QEMU, no builds/compiles, no mutating git
ops (harness-internal read-only `git show/ls-tree/ls-remote` only).
Scratch only `tmp/phase-shafix16/`, deleted at end, verified absent
(`logs/phase-shafix16-cleanup.log`).

Selection: continue HARNSWEEP stale order after SHAFIX15
(`test-push38.py`/`test-push39.py` done, HEAD `cfeacfc8…` then); sibling
SHAFIX14 snapshot-or-absent (at start: no `SHAFIX14-AUDIT.md`, no
`tmp/phase-shafix14/`) — `test-push36.py`/`test-push37.py` excluded
regardless; fixed set through push39 untouched. Candidates checked: 8
(`test-push40.py`…`test-push47.py`, all stale FAIL rc1 pre-fix, 2 fails
each for 40–42, 1 fail — excluded-tree only — for 43–47; no PASS-now/env
skips needed; `logs/phase-shafix16-candidates.log`).
Next two in order = `test-push40.py`, `test-push41.py`.
HEAD start=end=`132016bfa5b0817cb228c2609276178027286b3a`
(`logs/phase-shafix16-head-{start,end}.log`; no PUSH51 move mid-lane).
Ground truth (HEAD blob `7b45ef9c…`, same SHAFIX10 pattern): worktree +
`git show HEAD:scripts/stage-drivers.py` sha256
`7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`;
COMMIT blobs (push40 `087b5333…`, push41 `ca593b01…`) stage-drivers
`db6c118e…5831` (unchanged, PASS pre-fix), check-acpi `1a70f677…7ad48`,
fd11 `f047066b…695e` (HEAD+COMMIT, PASS pre-fix)
(`logs/phase-shafix16-groundtruth.log`).

## Repro (pre-fix, verbatim, rc=1 both, 2 fails each)

`logs/phase-shafix16-repro-test-push40.log`:
```
FAIL stage-drivers-sha-git-show-HEAD 7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39
FAIL excluded-absent-tree bad=['DSDTFIX-AUDIT.md', 'GUIDE6-AUDIT.md', 'HARNSWEEP-AUDIT.md', 'SHAFIX1-AUDIT.md', 'SHAFIX10-AUDIT.md', 'SHAFIX2-AUDIT.md', 'SHAFIX4-AUDIT.md', 'SHAFIX6-AUDIT.md', 'SHAFIX8-AUDIT.md', 'SHAFIX9-AUDIT.md', 'acpi/EFIERR-AUDIT.md', 'acpi/IMGATTR-AUDIT.md', 'acpi/RTCSURYA-AUDIT.md', 'acpi/SECASSERT-AUDIT.md', 'scripts/test-dsdtfix.py', 'scripts/test-efierr.py', 'scripts/test-guide6.py', 'scripts/test-harnsweep.py', 'scripts/test-imgattr.py', 'scripts/test-pilpgmrecover.py', 'scripts/test-rtcsurya.py', 'scripts/test-secassert.py']
OVERALL FAIL (2 fail)
```

`logs/phase-shafix16-repro-test-push41.log`:
```
FAIL stage-drivers-sha-git-show-HEAD 7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39
FAIL excluded-absent-tree bad=['DSDTFIX-AUDIT.md', 'SHAFIX1-AUDIT.md', 'SHAFIX10-AUDIT.md', 'SHAFIX2-AUDIT.md', 'SHAFIX4-AUDIT.md', 'SHAFIX6-AUDIT.md', 'SHAFIX8-AUDIT.md', 'SHAFIX9-AUDIT.md', 'acpi/HANDLEDB-AUDIT.md', 'acpi/IMGATTR-AUDIT.md', 'acpi/RTCSURYA-AUDIT.md', 'acpi/SECASSERT-AUDIT.md', 'acpi/SURYACLONE-AUDIT.md', 'scripts/test-dsdtfix.py', 'scripts/test-handledb.py', 'scripts/test-imgattr.py', 'scripts/test-pilpgmrecover.py', 'scripts/test-rtcsurya.py', 'scripts/test-secassert.py', 'scripts/test-suryaclone.py']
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

| Run | push40 | push41 | Logs |
|---|---|---|---|
| default post-fix | PASS rc0 | PASS rc0 | `logs/phase-shafix16-harness-push{40,41}.log` |
| seed (`--seed config/a71.env`) | FAIL rc1 expected | FAIL rc1 expected | `logs/phase-shafix16-seed-push{40,41}.log` |
| default post-cleanup | PASS rc0 | PASS rc0 | `…-harness-push{40,41}-postclean.log` |
| seed post-cleanup | FAIL rc1 expected | FAIL rc1 expected | `…-seed-push{40,41}-postclean.log` |

Seed detail both: `FAIL excluded-absent-tree bad=['config/a71.env']`.

## Cleanup / NO-QEMU

- `tmp/phase-shafix16/` deleted, verified absent; no
  `tmp/phase-push40|41/` created (`logs/phase-shafix16-cleanup.log`).
  Post-cleanup runs above after deletion.
- Harnesses invoke only read-only git; no QEMU/build invoked.
- Deliverables: edited `scripts/test-push40.py`, `scripts/test-push41.py`,
  this audit, `logs/phase-shafix16-*.log` (head-start/end, groundtruth,
  candidates, repro ×2, harness ×2, seed ×2, postclean harness/seed ×4,
  cleanup).
