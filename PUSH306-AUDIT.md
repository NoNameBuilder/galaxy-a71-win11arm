# PUSH306 — commit+push since PUSH305

## STEP0
- HEAD (expected, actual): `b05a20147283bc93b26ea093abdf3135f4655439` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD):
  - `PUSH305-AUDIT.md` (4335 B, absent vs HEAD)
  - `scripts/test-push305.py` (10362 B, absent vs HEAD)
  - `STATUS207-AUDIT.md` (57594 B, absent vs HEAD)
  - `scripts/test-status207.py` (19077 B, absent vs HEAD)
  - `RELEASE206-AUDIT.md` (30745 B, absent vs HEAD)
  - `scripts/test-release206.py` (15158 B, absent vs HEAD)
  - `HEALTH232-AUDIT.md` (18098 B, absent vs HEAD)
  - `scripts/test-health232.py` (6098 B, absent vs HEAD)
  - `ASSETS219-AUDIT.md` (30564 B, absent vs HEAD)
  - `scripts/test-assets219.py` (15018 B, absent vs HEAD)
  - `TMPIMAGE207-AUDIT.md` (20724 B, absent vs HEAD)
  - `scripts/test-tmpimage207.py` (4226 B, absent vs HEAD)
- Candidates checked: 12 expected candidates, 12 derived. Transient probe seen: initial derive `scripts/test-status207.py` missing, `STATUS207-AUDIT.md` 57596 B; poll1 `STATUS207-AUDIT.md` 57594 B; polls 2-4 stable 11/12; poll5 test appeared 19335 B; freeze recheck 12s apart test 19077 B, all 12 stable (size+sha256 unchanged) at final 57594/19077 B (`logs/phase-push306-probe-poll.log`). Polled 5x12s stability re-derive plus freeze recheck; re-derived total governs. Actual list governs; no ambiguity at freeze/stagecheck.
- Total committed blobs 231999 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at final STEP0 freeze re-derive, not staged: `RELEASE248-AUDIT.md`, `scripts/test-release248.py`, `scripts/test-hangsynth194.py` (`HANGSYNTH194-AUDIT.md` absent at freeze), `ASSETS272-AUDIT.md`, `scripts/test-assets272.py`, `TMPIMAGE285-AUDIT.md`, `scripts/test-tmpimage285.py`, `STOCKSESS53-AUDIT.md`, `scripts/test-stocksess53.py` (9 lane files; 5 lanes present at freeze re-derive). Present lane tokens tree-scoped (`RELEASE248`, `HANGSYNTH194`, `ASSETS272`, `TMPIMAGE285`, `STOCKSESS53`). `STATUS207` is a whitelist candidate in PUSH306, not an excluded lane. Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (set verified before commit; staged blob sizes == probe, disk==staged, no excluded, <1 MiB, 231999 B; `logs/phase-push306-stagecheck.log`).
- Commit: `084b8602c93b7afb3c05d294901737e15c15b150`
  - Subject: `work: push305 record, status207, release206, health232, assets219, tmpimage207`
  - Parent: `b05a20147283bc93b26ea093abdf3135f4655439`
  - Diff: exactly 12 files, 231999 B, 2273 insertions.
- Push: no-force, `b05a201..084b860 main -> main`. `git ls-remote origin HEAD` == `084b8602c93b7afb3c05d294901737e15c15b150` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push306.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 231999 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push306.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push306-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push306-harness.log`.
- Scratch `tmp/phase-push306/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push306-cleanup.log`, `logs/phase-push306-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH306-AUDIT.md` (this file)
- `scripts/test-push306.py`
- `logs/phase-push306-probe-poll.log`, `logs/phase-push306-stagecheck.log`, `logs/phase-push306-commit.log`, `logs/phase-push306-push.log`, `logs/phase-push306-seed.log`, `logs/phase-push306-harness.log`, `logs/phase-push306-cleanup.log`, `logs/phase-push306-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
