# PUSH283 — commit+push since PUSH282

## STEP0
- HEAD (expected, actual): `5052183091236757247c70d546acdd4816f83e7a` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD):
  - `PUSH282-AUDIT.md` (4374 B, absent vs HEAD)
  - `scripts/test-push282.py` (10345 B, absent vs HEAD)
  - `STATUS185-AUDIT.md` (64058 B, absent vs HEAD)
  - `scripts/test-status185.py` (19705 B, absent vs HEAD)
  - `RELEASE183-AUDIT.md` (30738 B, absent vs HEAD)
  - `scripts/test-release183.py` (16306 B, absent vs HEAD)
  - `HEALTH209-AUDIT.md` (23457 B, absent vs HEAD)
  - `scripts/test-health209.py` (5557 B, absent vs HEAD)
  - `ASSETS196-AUDIT.md` (21916 B, absent vs HEAD)
  - `scripts/test-assets196.py` (7782 B, absent vs HEAD)
  - `TMPIMAGE184-AUDIT.md` (20364 B, absent vs HEAD)
  - `scripts/test-tmpimage184.py` (4404 B, absent vs HEAD)
- Candidates checked: 12 expected candidates, 12 derived. Transient probe seen: candidate `scripts/test-status185.py` changed pre-probe (19804 B initial manual → 19705 B final), `PHONEREADY43-AUDIT.md` absent→present and `scripts/test-tmpimage247.py` 4177→4151 B pre-probe; polled 5×12s, candidates stable all polls, excluded lanes changed during polls (HANGSYNTH170 audit appeared poll1, its script appeared poll2, RELEASE210 audit appeared poll3 + HANGSYNTH170 audit 49839→50260 B, RELEASE210 script appeared poll4); re-derived final list governs (`logs/phase-push283-probe.log`). Actual list governs; no ambiguity at freeze/stagecheck.
- Total committed blobs 229006 B < 1 MiB.

## Exclusions (STEP0 final actual)
- Present on disk at STEP0 final, not staged: `PHONEREADY43-AUDIT.md`, `scripts/test-phoneready43.py`, `RELEASE210-AUDIT.md`, `scripts/test-release210.py`, `TMPIMAGE247-AUDIT.md`, `scripts/test-tmpimage247.py`, `acpi/HANGSYNTH170-AUDIT.md`, `scripts/test-hangsynth170.py` (8 lane files; 4 lanes present at STEP0 final; STATUS186 and ASSETS238 absent at STEP0 final). Present lane tokens tree-scoped (`RELEASE210`, `HANGSYNTH170`, `TMPIMAGE247`, `PHONEREADY43`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blob sizes == probe, disk==staged, no excluded, <1 MiB, 229006 B — `logs/phase-push283-stagecheck.log`).
- Commit: `e49d1e39c00f724de7ab3d487144a3ec11a6e409`
  - Subject: `work: push282 record, status185, release183, health209, assets196, tmpimage184`
  - Parent: `5052183091236757247c70d546acdd4816f83e7a`
  - Diff: exactly 12 files, 229006 B, 2330 insertions.
- Push: no-force, `5052183..e49d1e3 main -> main`. `git ls-remote origin HEAD` == `e49d1e39c00f724de7ab3d487144a3ec11a6e409` == HEAD — `logs/phase-push283-push.log`.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push283.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 229006 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push283.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push283-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push283-run1.log`.
- Scratch `tmp/phase-push283/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push283-cleanup.log`, `logs/phase-push283-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH283-AUDIT.md` (this file)
- `scripts/test-push283.py`
- `logs/phase-push283-probe.log`, `logs/phase-push283-stagecheck.log`, `logs/phase-push283-commit.log`, `logs/phase-push283-push.log`, `logs/phase-push283-seed.log`, `logs/phase-push283-run1.log`, `logs/phase-push283-cleanup.log`, `logs/phase-push283-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
