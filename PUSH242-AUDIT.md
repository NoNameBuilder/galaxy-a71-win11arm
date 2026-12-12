# PUSH242 — commit+push since PUSH241

## STEP0
- HEAD (expected, actual): `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at freeze):
  - `PUSH241-AUDIT.md` (4493 B, absent vs HEAD)
  - `scripts/test-push241.py` (10860 B, absent vs HEAD)
  - `STATUS148-AUDIT.md` (53665 B, absent vs HEAD)
  - `scripts/test-status148.py` (16366 B, absent vs HEAD)
  - `RELEASE142-AUDIT.md` (27078 B, absent vs HEAD)
  - `scripts/test-release142.py` (14876 B, absent vs HEAD)
  - `HEALTH168-AUDIT.md` (21057 B, absent vs HEAD)
  - `scripts/test-health168.py` (4234 B, absent vs HEAD)
  - `ASSETS155-AUDIT.md` (52665 B, absent vs HEAD)
  - `scripts/test-assets155.py` (41965 B, absent vs HEAD)
  - `TMPIMAGE143-AUDIT.md` (19692 B, absent vs HEAD)
  - `scripts/test-tmpimage143.py` (5142 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen (pre-poll initial probe `STATUS149-AUDIT.md`+`scripts/test-status149.py`, `acpi/HANGSYNTH137-AUDIT.md`+`scripts/test-hangsynth137.py`, `ASSETS186-AUDIT.md`+`scripts/test-assets186.py` absent at checked paths, moments later present; formal polls poll0–poll4 ×12s, ≤5 authorized, used all 5: candidates identical poll0–poll4, poll0/poll1 excluded 9 files with `scripts/test-status149.py` absent and `TMPIMAGE193` pair absent, poll2–poll4 +`scripts/test-status149.py` (10 excluded files)), so freeze poll4 governs (all 12 candidate sizes/hashes identical poll0–poll4, 272093 B total). Actual list governs. No ambiguity.
- Total committed blobs 272093 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll4), not staged: `STATUS149-AUDIT.md`, `scripts/test-status149.py`, `RELEASE161-AUDIT.md`, `scripts/test-release161.py`, `acpi/HANGSYNTH137-AUDIT.md`, `scripts/test-hangsynth137.py`, `ASSETS186-AUDIT.md`, `scripts/test-assets186.py`, `STOCKSESS33-AUDIT.md`, `scripts/test-stocksess33.py` (10 files). `TMPIMAGE193-AUDIT.md`+`scripts/test-tmpimage193.py` absent at freeze poll4. Present lane tokens tree-scoped (`STATUS149`, `RELEASE161`, `HANGSYNTH137`, `ASSETS186`, `STOCKSESS33`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, 272093 B).
- Commit: `d7cae828732e1e0595b637fa171eeadd80a7375a`
  - Subject: `work: push241 record, status148, release142, health168, assets155, tmpimage143`
  - Parent: `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1`
  - Diff: exactly 12 files, 272093 B, 2868 insertions, 0 deletions.
- Push: no-force, `1697f04..d7cae82 main`. `git ls-remote origin HEAD` == `d7cae828732e1e0595b637fa171eeadd80a7375a` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push242.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 272093 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push242.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push242-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push242-run1.log`.
- Scratch `tmp/phase-push242/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push242-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH242-AUDIT.md` (this file)
- `scripts/test-push242.py`
- `logs/phase-push242-probe.log`, `logs/phase-push242-seed.log`, `logs/phase-push242-run1.log`, `logs/phase-push242-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
