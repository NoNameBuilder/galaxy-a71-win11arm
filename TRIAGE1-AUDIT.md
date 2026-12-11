# TRIAGE1-AUDIT — provenance triage of 13 pre-existing modified tracked files

Lane TRIAGE1 (REPORT ONLY: no edits/commits/staging to the 13 files,
no emulation/QEMU, no builds). Method: python-captured `git diff`
(subprocess text, first 40 lines per file, `logs/phase-triage1-diff.log`),
HEAD-blob vs worktree sizes, root `*.md` provenance grep, and
`nice -n 10` harness runs (≤60s each) recorded in
`logs/phase-triage1-runs.log`. Scratch only `tmp/phase-triage1/`,
removed at end (see Cleanup).

- SNAPSHOT: 2026-12-12T01:15:48.441745+02:00 (`git status --porcelain`
  live re-census, `logs/phase-triage1-status.log`)
- HEAD at snapshot: `d2aefdd9ccdcb85524cfb731084e32aa1ff74e0f`
  (PUSH70 pushed `3d7d7c902f9992bbad4cda6745ff3f12d6797857`; HEAD has
  since advanced one commit, `d2aefdd`).

Counts: PUSHABLE-CANDIDATE=11 HOLD=2 REVERT-SPEC=0 total=13

## Census: baseline 13 vs lane-new

PUSH70-AUDIT.md:37-45 verbatim (13 unexpected-modified, mtimes
2026-12-11 21:51 to 2026-12-12 01:06): `acpi/ASSERTSCAN-AUDIT.md`,
`scripts/test-amssrecover.py`, `scripts/test-push18.py`,
`scripts/test-push19.py`, `scripts/test-push22.py`,
`scripts/test-push23.py`, `scripts/test-push30.py`,
`scripts/test-push31.py`, `scripts/test-push32.py`,
`scripts/test-push33.py`, `scripts/test-push34.py`,
`scripts/test-push35.py`, `scripts/test-winpeploy.py`.

Live at snapshot: 18 modified tracked + 95 untracked. Separation:

- Baseline 13 still modified: 12/13 (all except
  `scripts/test-winpeploy.py`, now clean — see table).
- Named known 2 (PUSH70-AUDIT.md:35-37): both still modified —
  `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`
  (separate section below; not in the 13, not PUSH72 candidates).
- Lane-new modified (in-flight, excluded from this triage):
  `BISECT-PROTOCOL.md` (mtime 2026-12-12T01:13:24+02:00),
  `PHONE-READY.md` (01:14:05), `TEST-GUIDE.md` (01:15:49, still
  moving at census), `scripts/test-tmpimage.py` (01:15:29).
  Baseline mtimes are all ≤2026-12-12T01:06, so the split is clean.

HEAD-blob cross-check at snapshot (`git show HEAD:<path>` sha256):
`scripts/stage-drivers.py` = `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
(matches the pin added by every push-test diff below);
`scripts/check-acpi.py` = `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`.

HEAD-blob vs worktree classification: STALE-PIN-FIX ×11
(10 push tests: stage-drivers HEAD pin → 7b45ef9c…, COMMIT blob
retained, exclusion tree HEAD→COMMIT; test-amssrecover: manifest
counts 10/17→13/20), CONTENT-EDIT ×1 (`acpi/ASSERTSCAN-AUDIT.md`),
clean/already-in-HEAD ×1 (`scripts/test-winpeploy.py`), UNKNOWN ×0.

## Per-file triage (13 baseline)

| path | Δstat (+/- lines, size Δ, subject tokens) | provenance quote | harness rc | verdict |
|---|---|---|---|---|
| acpi/ASSERTSCAN-AUDIT.md | 234+/113- Δ+7075B (11286→18361B, 206→327 lines); subject: re-ranked verdict, Gcd.c:2791→2518 tokens, census counts changed | `ASSERTSCANFIX-AUDIT.md:39` "`acpi/ASSERTSCAN-AUDIT.md` sha mentions: **no FD11 sha text at all**"; diff: "Verdict (revised after MEMPROT sibling proof)" — `acpi/MEMPROT-AUDIT.md` is in HEAD | n/a (md, not in harness-run set) | HOLD |
| scripts/test-amssrecover.py | 7+/4- Δ+236B (9595→9831B); counts 10/17→13/20 (patched_inf_count/sec07150_subsys_lines) | `HARNSWEEP-AUDIT.md:54` "historical manifest 10 patched/17 SEC != live 13/20" | rc0 PASS | PUSHABLE-CANDIDATE |
| scripts/test-push18.py | 9+/4- Δ+352B (7205→7557B); stage-drivers HEAD pin 01e368c6…→7b45ef9c… | `HARNSWEEP-AUDIT.md:91` "test-push18.py stale-token FAIL stage-drivers-sha-git-show-HEAD db6c118e…" | rc0 PASS | PUSHABLE-CANDIDATE |
| scripts/test-push19.py | 9+/5- Δ+272B (7355→7627B); stage-drivers HEAD pin 01e368c6…→7b45ef9c… | `HARNSWEEP-AUDIT.md:92` "test-push19.py stale-token FAIL stage-drivers-sha-git-show-HEAD db6c118e…" | rc0 PASS | PUSHABLE-CANDIDATE |
| scripts/test-push22.py | 9+/4- Δ+368B (7582→7950B); stage-drivers HEAD pin 070ccd46…→7b45ef9c… | `HARNSWEEP-AUDIT.md:96` "test-push22.py stale-token FAIL stage-drivers-sha-git-show-HEAD db6c118e…" | rc0 PASS | PUSHABLE-CANDIDATE |
| scripts/test-push23.py | 9+/4- Δ+368B (7514→7882B); stage-drivers HEAD pin 070ccd46…→7b45ef9c… | `HARNSWEEP-AUDIT.md:97` "test-push23.py stale-token FAIL stage-drivers-sha-git-show-HEAD db6c118e…" | rc0 PASS | PUSHABLE-CANDIDATE |
| scripts/test-push30.py | 9+/4- Δ+388B (8146→8534B); stage-drivers HEAD pin db6c118e…→7b45ef9c… | `HARNSWEEP-AUDIT.md:104` "test-push30.py stale-token FAIL excluded-absent-tree bad=['MANIFEST-AUDIT.md'…" | rc0 PASS | PUSHABLE-CANDIDATE |
| scripts/test-push31.py | 9+/4- Δ+388B (8245→8633B); stage-drivers HEAD pin db6c118e…→7b45ef9c… | `HARNSWEEP-AUDIT.md:105` "test-push31.py stale-token FAIL excluded-absent-tree bad=['GUIDE5-AUDIT.md'…" | rc0 PASS | PUSHABLE-CANDIDATE |
| scripts/test-push32.py | 10+/4- Δ+464B (8008→8472B); stage-drivers HEAD pin db6c118e…→7b45ef9c… | `HARNSWEEP-AUDIT.md:106` "test-push32.py stale-token FAIL excluded-absent-tree bad=['GUIDE5-AUDIT.md'…" | rc0 PASS | PUSHABLE-CANDIDATE |
| scripts/test-push33.py | 10+/4- Δ+464B (7948→8412B); stage-drivers HEAD pin db6c118e…→7b45ef9c… | `HARNSWEEP-AUDIT.md:107` "test-push33.py stale-token FAIL excluded-absent-tree bad=['GUIDE5-AUDIT.md'…" | rc0 PASS | PUSHABLE-CANDIDATE |
| scripts/test-push34.py | 10+/4- Δ+464B (8009→8473B); stage-drivers HEAD pin db6c118e…→7b45ef9c… | `HARNSWEEP-AUDIT.md:108` "test-push34.py stale-token FAIL excluded-absent-tree bad=['GUIDE5-AUDIT.md'…" | rc0 PASS | PUSHABLE-CANDIDATE |
| scripts/test-push35.py | 10+/4- Δ+464B (8386→8850B); stage-drivers HEAD pin db6c118e…→7b45ef9c… | `HARNSWEEP-AUDIT.md:109` "test-push35.py stale-token FAIL excluded-absent-tree bad=['BISECTFIX-AUDIT.md'…" | rc0 PASS | PUSHABLE-CANDIDATE |
| scripts/test-winpeploy.py | 0+/0- Δ0B (9051→9051B, clean at snapshot); no tokens changed | `HEALTH6-AUDIT.md:34` "scripts/test-winpeploy.py 0 (none)"; `git log -- scripts/test-winpeploy.py` newest touch = `d2aefdd` (current HEAD) | n/a (clean; not run) | HOLD |

HOLD reasons: `acpi/ASSERTSCAN-AUDIT.md` = CONTENT-EDIT with strong
cross-reference (`acpi/MEMPROT-AUDIT.md` in HEAD; in-HEAD
`ASSERTSCANFIX-AUDIT.md:44` "Audit not edited in this lane" treats
the re-ranked text as ground truth) but no harness PASS in the
TRIAGE1 run set — push lane should re-run `scripts/test-assertscan.py`
against the worktree md before pushing. `scripts/test-winpeploy.py`
= already in HEAD (`d2aefdd`), nothing to push.

Harness runs: 11/11 PASS rc0 (each ≤1s, `nice -n 10`, worktree
versions; `logs/phase-triage1-runs.log`). No timeouts.
`scripts/test-amssrecover.py` manifest branch is live
(`out/driver-manifest.json` present) and passes at 13/20.

## REVERT-SPEC

None. REVERT-SPEC=0. No diff clearly regresses vs its HEAD blob:
every push test retains its COMMIT-blob pin check
(`stage-drivers-sha-git-show` unchanged) and seed poison
(`tree = tree | {seed}` retained after `tree = commit_tree`);
the only relaxed check is HEAD-tree exclusions → COMMIT-tree
exclusions ("Exclusions held at push time", SHAFIX5+ pattern),
which is the documented intent, not a regression. No revert
performed (report-only lane).

## Named known 2 (not baseline, not candidates)

- `scripts/fd-build-windows9.sh`: 0+/0- Δ0B, mode-only
  100755→100644. PUSH70-AUDIT.md:36 "`scripts/fd-build-windows9.sh`
  mode-only". HOLD (mode-only, out of scope).
- `scripts/test-winpe-image.py`: 9+/3- Δ+459B (13052→13511B),
  mode 100644→100755 plus mdir listing 30→80 lines and
  alphanumeric-squash needle alternatives. Not run:
  `HARNSWEEP-AUDIT.md:148` "default runs scripts/make-winpe-image.py
  builder on fixture tree" (build-sim; no-builds cap). HOLD.

## PUSH72 spec

- scripts/test-amssrecover.py
- scripts/test-push18.py
- scripts/test-push19.py
- scripts/test-push22.py
- scripts/test-push23.py
- scripts/test-push30.py
- scripts/test-push31.py
- scripts/test-push32.py
- scripts/test-push33.py
- scripts/test-push34.py
- scripts/test-push35.py

## Harness

- `scripts/test-triage1.py` (stdlib; `nice -n 10 python3
  scripts/test-triage1.py`): snapshot timestamp present; "13"
  token present; each of the 13 baseline paths present in this
  audit; stated Counts line matches actual per-row verdict counts
  (PUSHABLE-CANDIDATE/HOLD/REVERT-SPEC); PUSH72 section lists
  exactly the 11 PUSHABLE-CANDIDATE paths, in table order;
  11/11 harness-PASS statement present → OVERALL PASS rc0
  (`logs/phase-triage1-harness.log`).
- Seed: `python3 scripts/test-triage1.py --seed flip-count`
  writes a flipped-count copy of this audit to
  `tmp/phase-triage1/seed-audit.md` (PUSHABLE-CANDIDATE=11→12)
  and checks that copy → FAIL rc1 (`logs/phase-triage1-seed.log`).
- Post-cleanup rerun: `logs/phase-triage1-harness-postcleanup.log`
  PASS rc0.

## Cleanup

Scratch `tmp/phase-triage1/` removed at lane end, verified absent
before final rerun (`logs/phase-triage1-cleanup.log`).
Deliverables only: `TRIAGE1-AUDIT.md`, `scripts/test-triage1.py`,
`logs/phase-triage1-*.log`.
