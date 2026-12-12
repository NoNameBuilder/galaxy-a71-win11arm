# PUSH129 — commit+push since PUSH128

## STEP0
- HEAD (expected, actual): `18c2c157e88fc3a32bead2d06fbc8dc8801627df` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files, 201165 B (12 absent vs HEAD, 0 modified):
  - `PUSH128-AUDIT.md` (3628 B)
  - `scripts/test-push128.py` (10043 B)
  - `STATUS43-AUDIT.md` (40773 B)
  - `scripts/test-status43.py` (15736 B)
  - `RELEASE34-AUDIT.md` (32838 B)
  - `scripts/test-release34.py` (24745 B)
  - `HEALTH61-AUDIT.md` (15023 B)
  - `scripts/test-health61.py` (3413 B)
  - `ASSETS40-AUDIT.md` (15518 B)
  - `scripts/test-assets40.py` (11247 B)
  - `ASSETS41-AUDIT.md` (16331 B)
  - `scripts/test-assets41.py` (11870 B)
- Candidates checked: 12, all derived. No ambiguity in candidate derivation (hashes stable on recheck).
- Total 201165 B < 1 MiB.

## Exclusions (STEP0 actual)
- GUIDE46 + OUTCOME (PUSH130): `GUIDE46-AUDIT.md` absent at initial STEP0 snapshot (`scripts/test-guide46.py` present); it appeared stable (4518 B) later during verification. Excluded either way per hard-exclude/PUSH130 — condition "present at STEP0" was false at initial snapshot. `OUTCOME-AUDIT.md` modified tracked, not staged; `scripts/test-outcome.py` present untracked, not staged.
- Present on disk at STEP0, not staged (12 lane files): `STATUS44-AUDIT.md`, `scripts/test-status44.py`, `acpi/HANGSYNTH38-AUDIT.md`, `scripts/test-hangsynth38.py`, `ASSETS43-AUDIT.md`, `scripts/test-assets43.py`, `TMPIMAGE31-AUDIT.md`, `scripts/test-tmpimage31.py`, `TMPIMAGE32-AUDIT.md`, `scripts/test-tmpimage32.py`, `OUTCOME2-AUDIT.md`, `scripts/test-outcome2.py`.
- RELEASE35, HANGSYNTH39: no audit/script lane files at STEP0. Token-checked in tree/diff anyway.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), `scripts/test-assertscan.py`, HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env` (present on disk, not in HEAD tree), `vendor/**`, `out/**`, `tmp/**`, `logs/**`.

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged list == STEP0 whitelist (verified before commit; no excluded, <1 MiB).
- Commit: `ff56483d7290681bc24d6e169fa31a1ce10124b4`
  - Subject: `work: push128 record, status43, release34, health61 clean, assets40/41`
  - Parent: `18c2c157e88fc3a32bead2d06fbc8dc8801627df`
  - Diff: exactly 12 files, 201165 B, 3273 insertions.
- Push: no-force, `18c2c15..ff56483 main -> main`. `git ls-remote origin HEAD` == `ff56483d7290681bc24d6e169fa31a1ce10124b4` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push129.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree+diff), blobs ≤1 MiB total 201165 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push129.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push129-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push129-harness.log`.
- Scratch `tmp/phase-push129/` removed, verified absent — `logs/phase-push129-cleanup.log`; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push129-postclean.log`.

## Deliverables (this lane, uncommitted)
- `PUSH129-AUDIT.md` (this file)
- `scripts/test-push129.py`
- `logs/phase-push129-harness.log`, `logs/phase-push129-seed.log`, `logs/phase-push129-postclean.log`, `logs/phase-push129-cleanup.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
