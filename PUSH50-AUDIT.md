# PUSH50-AUDIT — retroactive audit for cfeacfc8 (push50)

Retroactive: PUSH50 audit/harness were skipped at landing (user stop).
This file + `scripts/test-push50.py` were created after the fact by lane
PUSH51PREP2 (no commit/push in that lane; both files are uncommitted
deliverables for the next push batch). Nothing below claims a PUSH50-time
audit existed.

## Commit / remote proof (verified by PUSH51PREP2, read-only git)

- Parent (push49 commit): `2cc24e623188840e43e95844c2b0ea555608b04c`
- Commit: `cfeacfc83f6a43bb1a49687581e8466df8a38c45`
- Subject: `work: FD12 preflight PASS 7/7, README v5, push28/29 harness scoping, push49 record`
- Author/date (git show): NoNameBuilder, Fri Dec 11 23:59:02 2026 +0200
- Push at landing: `logs/phase-push50-push.log` (`2cc24e6..cfeacfc main -> main`, rc 0);
  pre/stage/commit/status evidence in `logs/phase-push50-{pre,stage,commit,status}.log`.
  No `logs/phase-push50-*-audit/harness` logs exist from landing — that is
  the skipped step this retroactive pair fills.
- Remote verify (PUSH51PREP2): `git ls-remote origin HEAD` =
  `cfeacfc83f6a43bb1a49687581e8466df8a38c45 HEAD` == `git rev-parse HEAD`
  == commit (`logs/phase-push51prep2-verify.log`).
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and cfeacfc8 equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py`: `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`
- Evidence: `logs/phase-push51prep2-{verify,inventory,push50-harness,push50-seed,prep2-harness,prep2-seed,harness-postcleanup,cleanup}.log`
  plus PUSH50-landing logs listed above.

## Committed files (10 — actual `git show`, no mismatch vs expected 10)

`git show --name-only cfeacfc8` and parent diff both list exactly these
10; sorted list sha256 `f8a33aec…c713`. Commit stat: 10 files,
897 insertions(+), 17 deletions(-); staged total at landing 86383 bytes,
none >1MiB (`logs/phase-push50-stage.log`).

| File | Change |
|---|---|
| PREFLIGHT-AUDIT.md | new |
| PUSH49-AUDIT.md | new |
| README.md | modified |
| README5-AUDIT.md | new |
| SHAFIX10-AUDIT.md | new |
| scripts/test-preflight.py | new |
| scripts/test-push28.py | modified |
| scripts/test-push29.py | modified |
| scripts/test-push49.py | new |
| scripts/test-readme5.py | new |

Mismatch vs expected 10: none. Expected-10 was taken from the actual
`git show` list (task instruction), not assumed.

## Exclusions held (at cfeacfc8)

- Not in cfeacfc8 diff/tree: `config/a71.env` (exact); `vendor/**`,
  `out/**`, `tmp/**` prefixes (absent from tree; `logs/**` diff-only —
  historical `logs/*.txt` are in tree); pending lane files that stayed
  unpushed after PUSH50, incl. SHAFIX11/SHAFIX11FINISH, GUIDE11,
  BOOTMGR pair, EXC2/SPLITSPEC/ASSETS, PHONE-READY/RUNBOOK, R08FD/R09FD/R11FD.
  Harness asserts these exact paths + prefixes against commit tree+diff.
- Sibling/other-lane worktree files were left untouched/uncommitted by
  the PUSH50 landing lane and by this retroactive lane (git read-only here).

## Retroactive harness

- `scripts/test-push50.py` (stdlib only, created by PUSH51PREP2):
  commit exists/parent `2cc24e62…`/ancestor-of-HEAD; checker sha256 via
  git show (HEAD+commit) == `1a70f677…`; stage-drivers HEAD blob ==
  `7b45ef9c…` (commit blob same pin); fd-build-windows11 == `f047066b…`;
  whitelist 10/10 in commit+HEAD tree; `git show --name-only` == diff
  (2cc24e62..cfeacfc8) == expected 10 exactly (actual list recorded,
  mismatch would FAIL); excluded absent from commit tree+diff; commit
  blobs ≤1MiB; remote == HEAD-or-descendant-of-COMMIT recorded via
  ls-remote → OVERALL PASS expected (`logs/phase-push51prep2-push50-harness.log`).
- Seed: `python3 scripts/test-push50.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree`, exit 1 (required;
  `logs/phase-push51prep2-push50-seed.log`).
- Re-run after cleanup in `logs/phase-push51prep2-harness-postcleanup.log`.

## Cleanup

- PUSH51PREP2 scratch `tmp/phase-push51prep2/` removed at lane end
  (verified in cleanup log). This audit + harness + PUSH51PREP2 pair +
  `logs/phase-push51prep2-*.log` are the only writes of that lane.
