# SHAFIX11FINISH audit — test-push30.py + test-push31.py (host-only)

Lane SHAFIX11FINISH. Completes partial SHAFIX11 edits (docstring +
`STAGE_DRIVERS_HEAD_SHA` constant already present). ONLY
`scripts/test-push30.py`, `scripts/test-push31.py` edited by this lane.
No QEMU, no builds.

HEAD start=end=`cfeacfc83f6a43bb1a49687581e8466df8a38c45`
(`logs/phase-shafix11f-head-start.log`, `…-head-end.log`). Ground truth
blob-pin unchanged: HEAD `stage-drivers.py` `7b45ef9c…`, COMMIT blobs
`db6c118e…` (per SHAFIX11-AUDIT).

## Remaining edits completed (per file, SHAFIX10 pattern)

1. HEAD check split: `stage-drivers-sha-git-show-HEAD` now compares
   `STAGE_DRIVERS_HEAD_SHA` (`7b45ef9c…`); `STAGE_DRIVERS_SHA`
   (`db6c118e…`) retained only for immutable COMMIT-blob check.
2. Excluded scope: `tree = head_tree` → `tree = commit_tree` (+2-line
   comment): exclusions held at push time; HEAD tree legitimately
   carries later-pushed lane files. Seed still injects into checked
   tree.

Untouched: COMMIT/PARENT, check-acpi/fd11 sha checks, whitelist/diff,
excluded sets, blob-size, remote==HEAD.

## Verification (nice -n 10, timeout 120)

| Run | push30 | push31 | Logs |
|---|---|---|---|
| default post-fix | PASS rc0 | PASS rc0 | `logs/phase-shafix11f-harness-push{30,31}.log` |
| seed (`--seed config/a71.env`) | FAIL rc1 expected | FAIL rc1 expected | `logs/phase-shafix11f-seed-push{30,31}.log` |
| default post-cleanup | PASS rc0 | PASS rc0 | `…-harness-push{30,31}-postclean.log` |
| seed post-cleanup | FAIL rc1 expected | FAIL rc1 expected | `…-seed-push{30,31}-postclean.log` |

Seed detail both: `FAIL excluded-absent-tree bad=['config/a71.env']`.

## Cleanup / NO-QEMU

- `tmp/phase-shafix11f/` deleted, verified absent
  (`logs/phase-shafix11f-cleanup.log`); no `tmp/phase-push30|31/`
  created. Post-cleanup harnesses PASS rc0 after deletion.
- Harnesses only invoke read-only git (`show/ls-tree/diff/cat-file/
  ls-remote/rev-parse/merge-base`); `fd-build-windows11.sh` mentions
  are blob-sha checks only. No QEMU/build invoked.
- Deliverables: 2 edited harnesses, this audit,
  `logs/phase-shafix11f-*.log`.
