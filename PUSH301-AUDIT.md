# PUSH301 — commit+push since PUSH300

## STEP0
- HEAD (expected, actual): `22f5a8287764be60913a0e1199ef5286bfdf9cb9` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD):
  - `PUSH300-AUDIT.md` (4710 B, absent vs HEAD)
  - `scripts/test-push300.py` (10538 B, absent vs HEAD)
  - `STATUS202-AUDIT.md` (61162 B, absent vs HEAD)
  - `scripts/test-status202.py` (17336 B, absent vs HEAD)
  - `RELEASE201-AUDIT.md` (30041 B, absent vs HEAD)
  - `scripts/test-release201.py` (15240 B, absent vs HEAD)
  - `HEALTH227-AUDIT.md` (20402 B, absent vs HEAD)
  - `scripts/test-health227.py` (4104 B, absent vs HEAD)
  - `ASSETS214-AUDIT.md` (30142 B, absent vs HEAD)
  - `scripts/test-assets214.py` (14058 B, absent vs HEAD)
  - `TMPIMAGE202-AUDIT.md` (23147 B, absent vs HEAD)
  - `scripts/test-tmpimage202.py` (5620 B, absent vs HEAD)
- Candidates checked: 12 expected candidates, 12 derived. Transient probe seen: `scripts/test-status202.py` missing at poll 1 (`STATUS202-AUDIT.md` 61133 B then), 17347 B at poll 2; poll 3 `STATUS202-AUDIT.md` 61162 B, `scripts/test-status202.py` 17336 B; polls 3–5 stable size+sha all 12 (total 236500 B; `logs/phase-push301-probe-poll.log`) and stagecheck (disk==staged==probe; `logs/phase-push301-stagecheck.log`). Polled 5x12s stability re-derive; re-derived total governs. Actual list governs; no ambiguity at freeze/stagecheck. Post-STEP0 transient in excluded lanes only: `ASSETS265-AUDIT.md`, `scripts/test-assets265.py` absent polls 1–2, appeared poll 3 after STEP0; STEP0 actual governs tree scoping.
- Total committed blobs 236500 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0, not staged: `RELEASE240-AUDIT.md`, `scripts/test-release240.py`, `acpi/HANGSYNTH188-AUDIT.md`, `scripts/test-hangsynth188.py`, `TMPIMAGE278-AUDIT.md`, `scripts/test-tmpimage278.py`, `PITGATE47-AUDIT.md`, `scripts/test-pitgate47.py` (8 lane files; 4 lanes present at STEP0). Present lane tokens tree-scoped (`RELEASE240`, `HANGSYNTH188`, `TMPIMAGE278`, `PITGATE47`). `ASSETS265-AUDIT.md`, `scripts/test-assets265.py` absent at STEP0, diff-scoped only (`ASSETS265` in all hard lanes). `STATUS202` is a whitelist candidate in PUSH301, not an excluded lane. Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blob sizes == probe, disk==staged, no excluded, <1 MiB, 236500 B; `logs/phase-push301-stagecheck.log`).
- Commit: `31625b10a5c3c1c4945df1c90d28f764ba30c9ce`
  - Subject: `work: push300 record, status202, release201, health227, assets214, tmpimage202`
  - Parent: `22f5a8287764be60913a0e1199ef5286bfdf9cb9`
  - Diff: exactly 12 files, 236500 B, 2385 insertions.
- Push: no-force, `22f5a82..31625b1 main -> main`. `git ls-remote origin HEAD` == `31625b10a5c3c1c4945df1c90d28f764ba30c9ce` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push301.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 236500 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push301.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push301-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push301-harness.log`.
- Scratch `tmp/phase-push301/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push301-cleanup.log`, `logs/phase-push301-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH301-AUDIT.md` (this file)
- `scripts/test-push301.py`
- `logs/phase-push301-probe-poll.log`, `logs/phase-push301-stagecheck.log`, `logs/phase-push301-commit.log`, `logs/phase-push301-push.log`, `logs/phase-push301-seed.log`, `logs/phase-push301-harness.log`, `logs/phase-push301-cleanup.log`, `logs/phase-push301-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
