# SHAFIX17 audit — test-push42.py + test-push43.py stale-token fixes (host-only)

Lane SHAFIX17 (J2-light). Host-only harness edits, ONLY the 2 chosen
`scripts/test-*.py` edited; no QEMU, no builds/compiles, no mutating git
ops (harness-internal read-only `git show/ls-tree/ls-remote` only).
Scratch only `tmp/phase-shafix17/`, deleted at end, verified absent
(`logs/phase-shafix17-cleanup.log`).

Selection: continue HARNSWEEP stale order after SHAFIX14/15
(`test-push36.py`/`test-push37.py`, `test-push38.py`/`test-push39.py`
done); sibling SHAFIX16 snapshot-or-absent (at start:
`tmp/phase-shafix16/` + `logs/phase-shafix16-{candidates,groundtruth,head-start,repro-test-push40,repro-test-push41}.log`,
no `SHAFIX16-AUDIT.md` yet) — `test-push40.py`/`test-push41.py` reserved
for SHAFIX16, excluded regardless and untouched; fixed set through
push39 untouched. Candidates checked: 8 (`test-push42.py`…
`test-push49.py`, all stale FAIL rc1 pre-fix, 2 fails for 42, 1 fail —
excluded-tree only — for 43–49; no PASS-now/env skips needed).
Next two in order = `test-push42.py`, `test-push43.py`.
HEAD start=end=`132016bfa5b0817cb228c2609276178027286b3a`
(`logs/phase-shafix17-head-{start,end}.log`). Ground truth (HEAD blob
`7b45ef9c…`, same SHAFIX10 pattern): worktree + `git show
HEAD:scripts/stage-drivers.py` sha256
`7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`;
COMMIT blobs (push42 `6488defa…`, push43 `c82cfe4d…`) stage-drivers
push42 `db6c118e…5831` (unchanged, PASS pre-fix) / push43
`7b45ef9c…db39` (push43 itself landed the DSDTFIX stage change,
PASS pre-fix HEAD+COMMIT), check-acpi `1a70f677…7ad48`,
fd11 `f047066b…695e` (HEAD+COMMIT, PASS pre-fix)
(`logs/phase-shafix17-groundtruth.log`).

## Repro (pre-fix, verbatim, rc=1 both)

`logs/phase-shafix17-repro-test-push42.log`:
```
FAIL stage-drivers-sha-git-show-HEAD 7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39
FAIL excluded-absent-tree bad=['DSDTFIX-AUDIT.md', 'SHAFIX1-AUDIT.md', 'SHAFIX10-AUDIT.md', 'SHAFIX2-AUDIT.md', 'SHAFIX4-AUDIT.md', 'SHAFIX6-AUDIT.md', 'SHAFIX8-AUDIT.md', 'SHAFIX9-AUDIT.md', 'acpi/HANDLEDB-AUDIT.md', 'acpi/HANGSYNTH2-AUDIT.md', 'acpi/SECASSERT-AUDIT.md', 'acpi/SURYACLONE-AUDIT.md', 'scripts/test-dsdtfix.py', 'scripts/test-handledb.py', 'scripts/test-hangsynth2.py', 'scripts/test-pilpgmrecover.py', 'scripts/test-secassert.py', 'scripts/test-suryaclone.py']
OVERALL FAIL (2 fail)
```

`logs/phase-shafix17-repro-test-push43.log`:
```
FAIL excluded-absent-tree bad=['FLASHREADY2-AUDIT.md', 'PUSH43PREP-AUDIT.md', 'SHAFIX4-AUDIT.md', 'acpi/HANDLEDB-AUDIT.md', 'acpi/RTCUEFI-AUDIT.md', 'acpi/SECASSERT-AUDIT.md', 'scripts/test-flashready2.py', 'scripts/test-handledb.py', 'scripts/test-pilpgmrecover.py', 'scripts/test-push43prep.py', 'scripts/test-rtc513uefi.py', 'scripts/test-secassert.py']
OVERALL FAIL (1 fail)
```

## Fixes (minimal, SHAFIX10 pattern)

push42:
1. New `STAGE_DRIVERS_HEAD_SHA = 7b45ef9c…` (+supersession comment,
   docstring HEAD != COMMIT split) used only by
   `stage-drivers-sha-git-show-HEAD`; `STAGE_DRIVERS_SHA` (`db6c118e…`)
   retained for immutable COMMIT-blob check.
2. `excluded-absent-tree`: `tree = head_tree` → `tree = commit_tree`
   (+2-line comment): exclusions held at push time; HEAD tree
   legitimately carries later-pushed lane files. Seed still injects
   into checked tree.

push43: fix 2 only — stage `STAGE_DRIVERS_SHA` (`7b45ef9c…`) already
correct for both HEAD and COMMIT blobs (see Ground truth), so no
HEAD/COMMIT stage split needed.

Untouched: COMMIT/PARENT, check-acpi/fd11 HEAD+COMMIT sha checks,
whitelist/diff asserts, excluded sets, blob-size, remote==HEAD.

## Verification (nice -n 10, timeout 120s)

| Run | push42 | push43 | Logs |
|---|---|---|---|
| default post-fix | PASS rc0 | PASS rc0 | `logs/phase-shafix17-harness-push{42,43}.log` |
| seed (`--seed config/a71.env`) | FAIL rc1 expected | FAIL rc1 expected | `logs/phase-shafix17-seed-push{42,43}.log` |
| default post-cleanup | PASS rc0 | PASS rc0 | `…-harness-push{42,43}-postclean.log` |
| seed post-cleanup | FAIL rc1 expected | FAIL rc1 expected | `…-seed-push{42,43}-postclean.log` |

Seed detail both: `FAIL excluded-absent-tree bad=['config/a71.env']`.

## Cleanup / NO-QEMU

- `tmp/phase-shafix17/` deleted, verified absent; no
  `tmp/phase-push42|43/` created (`logs/phase-shafix17-cleanup.log`).
  Post-cleanup runs above after deletion.
- Harnesses invoke only read-only git; no QEMU/build invoked.
- Deliverables: edited `scripts/test-push42.py`, `scripts/test-push43.py`,
  this audit, `logs/phase-shafix17-*.log` (head-start/end, groundtruth,
  repro ×8 candidates 42–49, harness ×2, seed ×2, postclean harness/seed ×4,
  cleanup).
