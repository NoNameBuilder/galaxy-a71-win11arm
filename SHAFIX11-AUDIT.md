# SHAFIX11 audit — ABORTED-BY-USER wrap (partial, not PASS)

Lane SHAFIX11, host-only. ABORTED-BY-USER before completion; no post-fix runs done.

## Picks / repro (confirmed pre-fix FAIL rc1, 2 fails each)
- `test-push30.py` — HARNSWEEP rc.log line 124 (sweep124), `logs/phase-shafix11-repro-test-push30.log`:
  `FAIL stage-drivers-sha-git-show-HEAD 7b45ef9c…` + `FAIL excluded-absent-tree bad=[15 paths…]` OVERALL FAIL (2 fail)
- `test-push31.py` — line 125 (sweep125), `logs/phase-shafix11-repro-test-push31.log`:
  `FAIL stage-drivers-sha-git-show-HEAD 7b45ef9c…` + `FAIL excluded-absent-tree bad=[15 paths…]` OVERALL FAIL (2 fail)

Next-8 pool check: lines 124-131 = push30..push36 (7 stale) + push3 PASS at 123; lines 132+ push4.. stale — pool not exhausted, ≥2 stale existed.

## Ground truth (`logs/phase-shafix11-groundtruth.log`)
- HEAD start `2cc24e623188840e43e95844c2b0ea555608b04c` (`logs/phase-shafix11-head-start.log`); HEAD at abort `cfeacfc83f6a43bb1a49687581e8466df8a38c45`
- `scripts/stage-drivers.py` HEAD blob = worktree `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- COMMIT blobs push30 (88c91d7) / push31 (20a78e9): stage `db6c118e…5831`, check-acpi `1a70f677…7ad48`, fd11 `f047066b…695e` — all PASS pre-fix

## Edits made (PARTIAL, incomplete — do not ship as-is)
Both `scripts/test-push30.py`, `scripts/test-push31.py`: docstring HEAD sha updated + new `STAGE_DRIVERS_HEAD_SHA = 7b45ef9c…` constant added.
NOT done: HEAD check still compares `STAGE_DRIVERS_SHA`; `tree = head_tree` unchanged (needs `commit_tree` per SHAFIX5-10 pattern). Scripts expected still FAIL rc1.

## Verification
None post-fix (aborted). Flip expected: post-fix default rc0, `--seed` rc1 — NOT verified.

## Cleanup / deliverables
- Scratch `tmp/phase-shafix11/` deleted, verified absent (shell `ls` → No such file). No cleanup log file (aborted before).
- Present: partial edits above, this audit, `logs/phase-shafix11-{head-start,groundtruth,repro-test-push30,repro-test-push31}.log`
- Missing: harness/seed/postclean/cleanup logs. Verdict: PARTIAL/ABORTED, resume = finish 2 remaining edits per file + PASS/seed/post-cleanup runs.
