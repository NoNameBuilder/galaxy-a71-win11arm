# SHAFIX18 audit — test-push44.py + test-push45.py stale-token fixes (host-only)

Lane SHAFIX18 (light). Host-only harness edits, ONLY the 2 chosen
`scripts/test-*.py` edited; no QEMU, no builds/compiles, no mutating git
ops (harness-internal read-only `git show/ls-tree/ls-remote` only).
Scratch only `tmp/phase-shafix18/`, deleted at end, verified absent
(`logs/phase-shafix18-cleanup.log`).

Selection: continue HARNSWEEP stale order after SHAFIX15
(`test-push38.py`/`test-push39.py`) + SHAFIX16 (`test-push40.py`/
`test-push41.py`); sibling SHAFIX17 snapshot-or-absent (at start:
`tmp/phase-shafix17/` + `logs/phase-shafix17-repro-test-push{42..49}.log`,
no `SHAFIX17-AUDIT.md` yet; landed mid-lane) — `test-push42.py`/
`test-push43.py` excluded regardless; fixed set through push43 untouched.
Candidates checked: 8 (`test-push44.py`…`test-push51.py`:
44–49 stale FAIL rc1 pre-fix, 1 fail each — excluded-tree only;
50–51 PASS rc0 now, skipped+noted; no env/fixture skips;
`logs/phase-shafix18-candidates.log`).
Next two in order = `test-push44.py`, `test-push45.py`.
HEAD start=`132016bfa5b0817cb228c2609276178027286b3a`,
end=`4f6ddfae39710200061daa04dc6ef0f4a76c800b` (PUSH52 sibling landed
mid-lane; post-cleanup PASS at new HEAD)
(`logs/phase-shafix18-head-{start,end}.log`).
Ground truth (HEAD blob `7b45ef9c…`, same SHAFIX10 pattern): worktree +
`git show HEAD:scripts/stage-drivers.py` sha256
`7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`;
COMMIT blobs (push44 `6c8a13f5…`, push45 `448868de…`) stage-drivers
`7b45ef9c…db39` at both HEAD+COMMIT (push43 itself landed the DSDTFIX
stage change, see SHAFIX17; no `db6c118e…` split needed here, PASS
pre-fix), check-acpi `1a70f677…7ad48`, fd11 `f047066b…695e`
(HEAD+COMMIT, PASS pre-fix)
(`logs/phase-shafix18-groundtruth.log`).

## Repro (pre-fix, verbatim, rc=1 both, 1 fail each)

`logs/phase-shafix18-repro-test-push44.log`:
```
FAIL excluded-absent-tree bad=['GUIDE8-AUDIT.md', 'PUSH43PREP-AUDIT.md', 'SECLOGFD-AUDIT.md', 'acpi/HANDLEDB-AUDIT.md', 'acpi/PMICTIME-AUDIT.md', 'acpi/SECASSERT-AUDIT.md', 'scripts/test-guide8.py', 'scripts/test-handledb.py', 'scripts/test-pmictime.py', 'scripts/test-push43prep.py', 'scripts/test-secassert.py', 'scripts/test-seclogfd.py']
OVERALL FAIL (1 fail)
```

`logs/phase-shafix18-repro-test-push45.log`:
```
FAIL excluded-absent-tree bad=['HOSTGUIDE-AUDIT.md', 'HOSTGUIDE2-AUDIT.md', 'MEMMAPFD-AUDIT.md', 'SECLOGFD-AUDIT.md', 'SHAFIX6-AUDIT.md', 'VERIFY4-AUDIT.md', 'acpi/HOBLINE-AUDIT.md', 'acpi/PMICTIME-AUDIT.md', 'scripts/test-hobline.py', 'scripts/test-hostguide.py', 'scripts/test-hostguide2.py', 'scripts/test-memmapfd.py', 'scripts/test-pmictime.py', 'scripts/test-seclogfd.py', 'scripts/test-verify4.py']
OVERALL FAIL (1 fail)
```

## Fixes (minimal, SHAFIX10 pattern, both files)

1. `excluded-absent-tree`: `tree = head_tree` → `tree = commit_tree`
   (+2-line comment): exclusions held at push time; HEAD tree
   legitimately carries later-pushed lane files. Seed still injects
   into checked tree. Stage sha untouched (already `7b45ef9c…` for
   HEAD+COMMIT, verified above).

Untouched: COMMIT/PARENT, stage/check-acpi/fd11 HEAD+COMMIT sha checks,
whitelist/diff asserts, excluded sets, blob-size, remote==HEAD.

## Verification (nice -n 10, timeout 120s)

| Run | push44 | push45 | Logs |
|---|---|---|---|
| default post-fix | PASS rc0 | PASS rc0 | `logs/phase-shafix18-harness-push{44,45}.log` |
| seed (`--seed config/a71.env`) | FAIL rc1 expected | FAIL rc1 expected | `logs/phase-shafix18-seed-push{44,45}.log` |
| default post-cleanup | PASS rc0 | PASS rc0 | `…-harness-push{44,45}-postclean.log` |
| seed post-cleanup | FAIL rc1 expected | FAIL rc1 expected | `…-seed-push{44,45}-postclean.log` |

Seed detail both: `FAIL excluded-absent-tree bad=['config/a71.env']`.

## Cleanup / NO-QEMU

- `tmp/phase-shafix18/` deleted, verified absent; no
  `tmp/phase-push44|45/` created (`logs/phase-shafix18-cleanup.log`).
  Post-cleanup runs above after deletion.
- Harnesses invoke only read-only git; no QEMU/build invoked.
- Deliverables: edited `scripts/test-push44.py`, `scripts/test-push45.py`,
  this audit, `logs/phase-shafix18-*.log` (head-start/end, groundtruth,
  candidates, repro ×2, harness ×2, seed ×2, postclean harness/seed ×4,
  cleanup).
