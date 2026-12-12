# PUSH230 — commit+push since PUSH229

## STEP0
- HEAD (expected, actual): `40d57714f1b59f7132a9eba0db8d054095780421` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at freeze):
  - `PUSH229-AUDIT.md` (4354 B, absent vs HEAD)
  - `scripts/test-push229.py` (10563 B, absent vs HEAD)
  - `STATUS136-AUDIT.md` (48360 B, absent vs HEAD)
  - `scripts/test-status136.py` (15973 B, absent vs HEAD)
  - `RELEASE130-AUDIT.md` (30623 B, absent vs HEAD)
  - `scripts/test-release130.py` (18583 B, absent vs HEAD)
  - `HEALTH156-AUDIT.md` (17764 B, absent vs HEAD)
  - `scripts/test-health156.py` (4072 B, absent vs HEAD)
  - `ASSETS143-AUDIT.md` (35970 B, absent vs HEAD)
  - `scripts/test-assets143.py` (30462 B, absent vs HEAD)
  - `TMPIMAGE131-AUDIT.md` (21927 B, absent vs HEAD)
  - `scripts/test-tmpimage131.py` (6194 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen in excluded lanes (initial probe `ASSETS169` audit+script absent, `RELEASE147` script absent, `TMPIMAGE176` script absent; poll0 2026-12-12T07:33:13+02:00 `ASSETS169` 21478+7283 B, `RELEASE147` script 14794 B, `TMPIMAGE176` script 5679 B appeared; poll1 2026-12-12T07:33:25+02:00 identical to poll0; poll2 2026-12-12T07:33:37+02:00 identical to poll1), so freeze poll2 2026-12-12T07:33:37+02:00 governs (all 12 candidate sizes/hashes unchanged across initial probe + all polls poll0-poll2, 244845 B total). Actual list governs. No ambiguity.
- Total committed blobs 244845 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll2 2026-12-12T07:33:37+02:00), not staged: `STATUS138-AUDIT.md` (44682 B), `scripts/test-status138.py` (14884 B), `RELEASE147-AUDIT.md` (27843 B), `scripts/test-release147.py` (14794 B), `ASSETS169-AUDIT.md` (21478 B), `scripts/test-assets169.py` (7283 B), `TMPIMAGE176-AUDIT.md` (22439 B), `scripts/test-tmpimage176.py` (5679 B), `STOCKSESS30-AUDIT.md` (14635 B), `scripts/test-stocksess30.py` (11269 B) (10 files). Present lane tokens tree-scoped (`STATUS138`, `RELEASE147`, `ASSETS169`, `TMPIMAGE176`, `STOCKSESS30`). `HANGSYNTH127` lane absent at freeze (diff-scoped only). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, 244845 B).
- Commit: `fb043f043a1b461c2142c02deaaffe4ab57be320`
  - Subject: `work: push229 record, status136, release130, health156, assets143, tmpimage131`
  - Parent: `40d57714f1b59f7132a9eba0db8d054095780421`
  - Diff: exactly 12 files, 244845 B, 2741 insertions, 0 deletions.
- Push: no-force, `40d5771..fb043f0 main`. `git ls-remote origin HEAD` == `fb043f043a1b461c2142c02deaaffe4ab57be320` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push230.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 244845 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push230.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push230-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push230-run1.log`.
- Scratch `tmp/phase-push230/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push230-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH230-AUDIT.md` (this file)
- `scripts/test-push230.py`
- `logs/phase-push230-step0.log`, `logs/phase-push230-seed.log`, `logs/phase-push230-run1.log`, `logs/phase-push230-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
