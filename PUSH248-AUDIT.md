# PUSH248 — commit+push since PUSH247

## STEP0
- HEAD (expected, actual): `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at freeze):
  - `PUSH247-AUDIT.md` (4495 B, absent vs HEAD)
  - `scripts/test-push247.py` (10563 B, absent vs HEAD)
  - `STATUS154-AUDIT.md` (54695 B, absent vs HEAD)
  - `scripts/test-status154.py` (16463 B, absent vs HEAD)
  - `RELEASE148-AUDIT.md` (28521 B, absent vs HEAD)
  - `scripts/test-release148.py` (15088 B, absent vs HEAD)
  - `HEALTH174-AUDIT.md` (21398 B, absent vs HEAD)
  - `scripts/test-health174.py` (4748 B, absent vs HEAD)
  - `ASSETS161-AUDIT.md` (43624 B, absent vs HEAD)
  - `scripts/test-assets161.py` (5543 B, absent vs HEAD)
  - `TMPIMAGE149-AUDIT.md` (21044 B, absent vs HEAD)
  - `scripts/test-tmpimage149.py` (5265 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen (formal polls poll0–poll4 ×12s, ≤5 authorized, used 5: candidates identical poll0–poll4, 231447 B total; excluded lanes grew — poll0: 10 files (`STATUS155` pair 53818/16224 B, `RELEASE170` pair, `HANGSYNTH142` pair 48844/12555 B, `TMPIMAGE200` pair, `PHONEREADY34` pair, `ASSETS194` pair absent); poll1 `STATUS155-AUDIT.md` 53818→53863 B, `scripts/test-status155.py` 16224→16232 B, `acpi/HANGSYNTH142-AUDIT.md` 48844→50647 B (10 files); poll2 +`ASSETS194-AUDIT.md` 21055 B (11 files); poll3 +`scripts/test-assets194.py` 6936 B (12 files); poll4 unchanged (12 files)), so freeze poll4 (last authorized poll) governs. Actual list governs. No ambiguity.
- Total committed blobs 231447 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll4), not staged: `STATUS155-AUDIT.md`, `scripts/test-status155.py`, `RELEASE170-AUDIT.md`, `scripts/test-release170.py`, `acpi/HANGSYNTH142-AUDIT.md`, `scripts/test-hangsynth142.py`, `ASSETS194-AUDIT.md`, `scripts/test-assets194.py`, `TMPIMAGE200-AUDIT.md`, `scripts/test-tmpimage200.py`, `PHONEREADY34-AUDIT.md`, `scripts/test-phoneready34.py` (12 files). Present lane tokens tree-scoped (`STATUS155`, `RELEASE170`, `HANGSYNTH142`, `ASSETS194`, `TMPIMAGE200`, `PHONEREADY34`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blob sizes/sha256 == freeze poll4; no excluded, <1 MiB, 231447 B).
- Commit: `36925baae5644921d928475fb7de253ab37776fd`
  - Subject: `work: push247 record, status154, release148, health174, assets161, tmpimage149`
  - Parent: `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef`
  - Diff: exactly 12 files, 231447 B, 2790 insertions, 0 deletions.
- Push: no-force, `eb4e9d3..36925ba main`. `git ls-remote origin HEAD` == `36925baae5644921d928475fb7de253ab37776fd` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push248.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 231447 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push248.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push248-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push248-run1.log`.
- Scratch `tmp/phase-push248/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push248-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH248-AUDIT.md` (this file)
- `scripts/test-push248.py`
- `logs/phase-push248-probe.log`, `logs/phase-push248-stagecheck.log`, `logs/phase-push248-seed.log`, `logs/phase-push248-run1.log`, `logs/phase-push248-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
