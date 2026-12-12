# PUSH307 — commit+push since PUSH306

## STEP0
- HEAD (expected, actual): `084b8602c93b7afb3c05d294901737e15c15b150` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD):
  - `PUSH306-AUDIT.md` (4533 B, absent vs HEAD)
  - `scripts/test-push306.py` (10592 B, absent vs HEAD)
  - `STATUS208-AUDIT.md` (59010 B, absent vs HEAD)
  - `scripts/test-status208.py` (19552 B, absent vs HEAD)
  - `RELEASE207-AUDIT.md` (31183 B, absent vs HEAD)
  - `scripts/test-release207.py` (15546 B, absent vs HEAD)
  - `HEALTH233-AUDIT.md` (15394 B, absent vs HEAD)
  - `scripts/test-health233.py` (4499 B, absent vs HEAD)
  - `ASSETS220-AUDIT.md` (29987 B, absent vs HEAD)
  - `scripts/test-assets220.py` (15273 B, absent vs HEAD)
  - `TMPIMAGE208-AUDIT.md` (20858 B, absent vs HEAD)
  - `scripts/test-tmpimage208.py` (4240 B, absent vs HEAD)
- Candidates checked: 12 expected candidates, 12 derived. Transient probe seen: initial derive `scripts/test-status208.py` 19243 B, then 19173 B; polls0-5 (5x12s) `STATUS208-AUDIT.md` grew 56509->58452 B (test-status208.py 19581 B), total 228195->230138 B; freeze0-2 `STATUS208-AUDIT.md` 58704/58944/59010 B; freeze3 test-status208.py 19581->19552 B; freeze3-4 12s apart stable, all 12 size+sha256 unchanged at final 59010/19552 B, total 230667 B (`logs/phase-push307-probe-poll.log`). Polled 5x12s stability re-derive plus freeze recheck; re-derived total governs. Actual list governs; no ambiguity at freeze/stagecheck.
- Total committed blobs 230667 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at final STEP0 freeze re-derive, not staged: `RELEASE250-AUDIT.md`, `scripts/test-release250.py`, `acpi/HANGSYNTH195-AUDIT.md`, `scripts/test-hangsynth195.py`, `ASSETS275-AUDIT.md`, `scripts/test-assets275.py`, `TMPIMAGE287-AUDIT.md`, `scripts/test-tmpimage287.py`, `PHOTOREC50-AUDIT.md`, `scripts/test-photorec50.py` (10 lane files; 5 lanes present at freeze re-derive). Present lane tokens tree-scoped (`RELEASE250`, `HANGSYNTH195`, `ASSETS275`, `TMPIMAGE287`, `PHOTOREC50`). `STATUS208` is a whitelist candidate in PUSH307, not an excluded lane. Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (set verified before commit; staged blob sizes == probe, disk==staged, no excluded, <1 MiB, 230667 B; `logs/phase-push307-stagecheck.log`).
- Commit: `675777aca4a5e95bbbb20a860ea43317ce3c2fcd`
  - Subject: `work: push306 record, status208, release207, health233, assets220, tmpimage208`
  - Parent: `084b8602c93b7afb3c05d294901737e15c15b150`
  - Diff: exactly 12 files, 230667 B, 2262 insertions.
- Push: no-force, `084b860..675777a main -> main`. `git ls-remote origin HEAD` == `675777aca4a5e95bbbb20a860ea43317ce3c2fcd` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push307.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 230667 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push307.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push307-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push307-harness.log`.
- Scratch `tmp/phase-push307/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push307-cleanup.log`, `logs/phase-push307-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH307-AUDIT.md` (this file)
- `scripts/test-push307.py`
- `logs/phase-push307-probe-poll.log`, `logs/phase-push307-stagecheck.log`, `logs/phase-push307-commit.log`, `logs/phase-push307-push.log`, `logs/phase-push307-seed.log`, `logs/phase-push307-harness.log`, `logs/phase-push307-cleanup.log`, `logs/phase-push307-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
