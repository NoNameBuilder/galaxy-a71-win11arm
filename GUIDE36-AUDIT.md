# GUIDE36 audit — GUIDE35 r09rev fold-in applied to living docs

Lane GUIDE36. **NO EMULATION/QEMU, NO builds.** Python harness only
(`nice -n 10`, ≤60 s each). Scratch only `tmp/phase-guide36/` (removed,
verified absent). Logs: `logs/phase-guide36-*.log`. Harness:
`scripts/test-guide36.py`.
Source spec: `GUIDE35-AUDIT.md` §2 (O1–O7 OUTCOME, B1 BISECT, T1 TEST-GUIDE,
P1 PHOTO current→replacement), §3 apply-order, §4 re-run list; post-fix
state `GUIDE34-AUDIT.md`; real tokens `R09FD4-AUDIT.md` (img 1564672 B
sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`,
FD 3145728 B sha256
`36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`,
desc 87).

Edited (only per GUIDE35 spec): `OUTCOME-AUDIT.md`, `BISECT-PROTOCOL.md`,
`TEST-GUIDE.md`, `PHOTO-INTAKE.md`. Not edited: `SPECX2-AUDIT.md`,
`README.md` (GUIDE35 NO-EDIT). Sequence `R08→R11→R09` preserved in every
replacement; pending-build wording removed only where the spec replaces it
(historical OUTCOME4 delta block stays as snapshot history per GUIDE35 §1).

## 1. Method — verbatim pre-check before any edit

`tmp/phase-guide36/precheck.py` (scratch, deleted at cleanup) parsed the
18 ```` ```text ```` blocks in `GUIDE35-AUDIT.md` and required each quoted
current string in its living doc before editing:
`logs/phase-guide36-precheck.log` — PASS O1-anchor, O2, O4, O5, O6, O7, B1,
T1, P1 (count=1 each), `RESULT fails=0`, rc0. O1 anchor checked as spec'd:
L30 `> no r09rev-absent claim).` then blank line then L32
`DECISION-ROWS: 26` (GUIDE35 block lists the two lines, not adjacency).
Post-edit `logs/phase-guide36-postcheck.log`: all 9 replacements present
count=1, all 8 replaced currents absent, rc0.
DRIFT-SKIP: none — every item matched verbatim, no improvisation.

Final line refs (O1 insert +10 lines shifts OUTCOME): O1 delta
`OUTCOME-AUDIT.md:32-40`, O2 `:58`, O4 R26 `:106`, O5 `:115`, O6 `:140`,
O7 `:179`; B1 `BISECT-PROTOCOL.md:25`; T1 `TEST-GUIDE.md:644`;
P1 `PHOTO-INTAKE.md:48`. Final counts: OUTCOME 187, BISECT 542,
TEST-GUIDE 651, PHOTO 48 lines.
Git (read-only): `git diff HEAD --stat -- <4 docs>` = 7 insertions /
7 deletions across the 4 files (O4, O5, O6, O7, B1, T1, P1 hunks); O1/O2
final text is byte-identical to HEAD `e071272` at post-edit check.
Other dirty files in `git status` at lane time are sibling-lane work,
not touched here.

## 2. Items applied / skipped

| Item | File | Result |
|---|---|---|
| O1 | OUTCOME-AUDIT.md | APPLIED — delta block inserted after L30, DECISION-ROWS stays 26 |
| O2 | OUTCOME-AUDIT.md | APPLIED — sibling row now `R09FD4-AUDIT.md` PRESENT PASS, 1564672 B / `10cd638f…99dd0d` full, FD / 3145728 B, 87/87 |
| O3 | OUTCOME-AUDIT.md:95 R25 | NO CHANGE per spec (GUIDE34-fastened; no r09rev pending token) — not a drift-skip |
| O4 | OUTCOME-AUDIT.md R26 | APPLIED — present 1564672 B `10cd638f…99dd0d`, ⚠ oversize vs 1533952 B, diagnostic-order label preserved verbatim |
| O5 | OUTCOME-AUDIT.md seq notes | APPLIED — tail `present 1564672 B ⚠ oversize … pit gate still required` |
| O6 | OUTCOME-AUDIT.md §2 row | APPLIED — `1564672` + full `10cd638f…99dd0d` sha, oversize-flag |
| O7 | OUTCOME-AUDIT.md §5 note | APPLIED — `r09rev present \`10cd638f…\` R26 (2026-12-12 GUIDE35 fold-in, R09FD4 PASS)` |
| B1 | BISECT-PROTOCOL.md:25 | APPLIED — 2-B1c row R09FD4 PASS, 1564672 B, full sha (`10cd638f` prefix token) |
| T1 | TEST-GUIDE.md:644 | APPLIED — `1564672 B ⚠ oversize`, full sha, embedded FD `36a8fc07…333fa`, 87 desc Heap 2/1 |
| P1 | PHOTO-INTAKE.md:48 | APPLIED — present 1564672 B sha256 `10cd638f…99dd0d`, sequence R08→R11→R09 |

O3 is the only no-change item and it is spec-mandated, not DRIFT-SKIP.
Skipped with reason: none. SPECX2-AUDIT.md / README.md — NO EDIT per
GUIDE35 §2 NO-EDIT (historical snapshot stays; superseded by GUIDE35/36).

## 3. GUIDE35 §4 re-run list (post-edit, rc verbatim)

Run post-edit with `timeout 60 nice -n 10 python3 scripts/<h>.py`;
full logs `logs/phase-guide36-rerun-<h>.log` (each ends `RC=<rc>`).
Pending-token flips are by design (GUIDE35 §4): those harnesses assert
the pre-fold-in pending-build state this lane intentionally replaced,
and lane caps forbade editing them — `test-guide36.py` supersedes them
for present tokens (see §4).

| Harness | rc | RESULT (verbatim tail) |
|---|---|---|
| test-guide35 | 1 | passes=32 fails=4 (4 live-pending checks flip by design) |
| test-outcome | 0 | RESULT PASS |
| test-outcome3 | 0 | RESULT PASS |
| test-outcome4 | 1 | RESULT FAIL: 7 checks failed (pending tokens) |
| test-guide34 | 1 | passes=19 fails=2 (2 pending-preserved checks flip) |
| test-guide22 | 1 | passes=17 fails=9 |
| test-guide23 | 1 | passes=21 fails=14 |
| test-guide33 | 1 | passes=29 fails=7 (census live 53 occ / 45 lines vs audit 50/43; digit guard superseded) |
| test-r09fd4 | 0 | RESULT PASS |
| test-photoform4 | 1 | RESULT FAIL: 2 checks failed (P1 pending tokens) |
| test-photoform | 0 | RESULT PASS |
| test-specx2 | 1 | passes=200 fails=15 |

guide22/guide23 actual (vs GUIDE34 rc1 single live-asset-absent):
the asset check still FAILs verbatim — `FAIL r09rev asset absent
pending-build (no img hash)` — because both harnesses assert the img
ABSENT plus pending/no-invented-size wording; the img exists and the
docs now carry present tokens, so they fail 9 / 14 checks instead of 1.
They do NOT pass on the asset check and were not edited (caps: only the
4 living docs; GUIDE35 §4's "update in same lane" is superseded by
`test-guide36.py`). test-specx2 rc1 actual likewise contradicts
GUIDE35 §4 "must stay rc0": SPECX2 file is untouched, but its harness
reads the living docs' pending lines / digit guards, which flipped.

## 4. New harness

`scripts/test-guide36.py` (stdlib only): token checks — 1564672 in
OUTCOME (O1/O2/O4/O5/O6 rows) and in TEST-GUIDE r09rev row; `10cd638f`
prefix + full img sha in TEST-GUIDE row; full FD sha embedded-only;
BISECT 2-B1c + PHOTO R09-split present rows; sequence R08→R11→R09;
audit tokens (1564672 / `10cd638f` / full shas / O1 O2 O4 O5 O6 O7 B1 T1 P1
/ DRIFT-SKIP). Seed `--seed`: flips 1564672 → 1564673 in tmp copies of
the 4 docs under `tmp/phase-guide36/` only, seeded verify must FAIL rc1,
production untouched, seed scratch self-cleans.
Results: normal PASS rc0, 28 pass / 0 fail (`logs/phase-guide36-harness.log`);
seed FAIL as required rc1, 18 pass / 10 fail,
`SEED-RESULT fails=10 scratch_absent=True`
(`logs/phase-guide36-seed.log`).

## 5. Cleanup

`tmp/phase-guide36/` (precheck/postcheck scripts, seed copies) removed;
absence verified in `logs/phase-guide36-cleanup.log`. Post-cleanup
harness re-runs logged (see §4 logs named `phase-guide36-harness*`).

Deliverables only: edited `OUTCOME-AUDIT.md`, `BISECT-PROTOCOL.md`,
`TEST-GUIDE.md`, `PHOTO-INTAKE.md`, this audit, `scripts/test-guide36.py`,
`logs/phase-guide36-*.log`.
