# PUSH247 — commit+push since PUSH246

## STEP0
- HEAD (expected, actual): `80fde4b4462bc844b062c417a60634980ff70c55` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at freeze):
  - `PUSH246-AUDIT.md` (4323 B, absent vs HEAD)
  - `scripts/test-push246.py` (10557 B, absent vs HEAD)
  - `STATUS153-AUDIT.md` (51324 B, absent vs HEAD)
  - `scripts/test-status153.py` (15630 B, absent vs HEAD)
  - `RELEASE147-AUDIT.md` (27835 B, absent vs HEAD)
  - `scripts/test-release147.py` (14974 B, absent vs HEAD)
  - `HEALTH173-AUDIT.md` (21511 B, absent vs HEAD)
  - `scripts/test-health173.py` (4904 B, absent vs HEAD)
  - `ASSETS160-AUDIT.md` (42732 B, absent vs HEAD)
  - `scripts/test-assets160.py` (5277 B, absent vs HEAD)
  - `TMPIMAGE148-AUDIT.md` (21103 B, absent vs HEAD)
  - `scripts/test-tmpimage148.py` (5260 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen (formal polls poll0–poll4 ×12s, ≤5 authorized, used 5: candidates identical poll0–poll4, 225430 B total; excluded lanes grew — poll0: 11 files (`STATUS154-AUDIT.md` only of its pair, `RELEASE169-AUDIT.md` only, `HANGSYNTH141` pair, `ASSETS192` pair, `TMPIMAGE199-AUDIT.md` only, `PHOTOREC32` pair, `PITGATE31` pair probed extra); poll1 +`scripts/test-status154.py`, `scripts/test-release169.py`, `scripts/test-tmpimage199.py` (14 files incl. extra probe pair); poll2 `STATUS154-AUDIT.md` grew 54063→54695 B; poll3 unchanged; poll4 unchanged (14 files incl. extra)), so freeze poll4 (last authorized poll) governs. Actual list governs. No ambiguity.
- Total committed blobs 225430 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll4), not staged: `STATUS154-AUDIT.md`, `scripts/test-status154.py`, `RELEASE169-AUDIT.md`, `scripts/test-release169.py`, `acpi/HANGSYNTH141-AUDIT.md`, `scripts/test-hangsynth141.py`, `ASSETS192-AUDIT.md`, `scripts/test-assets192.py`, `TMPIMAGE199-AUDIT.md`, `scripts/test-tmpimage199.py`, `PHOTOREC32-AUDIT.md`, `scripts/test-photorec32.py` (12 files). Present lane tokens tree-scoped (`STATUS154`, `RELEASE169`, `HANGSYNTH141`, `ASSETS192`, `TMPIMAGE199`, `PHOTOREC32`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blob sizes/sha256 == freeze poll4; no excluded, <1 MiB, 225430 B).
- Commit: `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef`
  - Subject: `work: push246 record, status153, release147, health173, assets160, tmpimage148`
  - Parent: `80fde4b4462bc844b062c417a60634980ff70c55`
  - Diff: exactly 12 files, 225430 B, 2746 insertions, 0 deletions.
- Push: no-force, `80fde4b..eb4e9d3 main`. `git ls-remote origin HEAD` == `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push247.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 225430 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push247.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push247-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push247-run1.log`.
- Scratch `tmp/phase-push247/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push247-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH247-AUDIT.md` (this file)
- `scripts/test-push247.py`
- `logs/phase-push247-probe.log`, `logs/phase-push247-stagecheck.log`, `logs/phase-push247-seed.log`, `logs/phase-push247-run1.log`, `logs/phase-push247-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
