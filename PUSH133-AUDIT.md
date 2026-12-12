# PUSH133 — commit+push since PUSH132

## STEP0
- HEAD (expected, actual): `79b8ffe5996e591fda3bd304638d98c3d291a3cd` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 8 files, 75472 B (8 absent vs HEAD, 0 modified):
  - `PUSH132-AUDIT.md` (3724 B, absent vs HEAD)
  - `scripts/test-push132.py` (10103 B, absent vs HEAD)
  - `HEALTH64-AUDIT.md` (14797 B, absent vs HEAD)
  - `scripts/test-health64.py` (3540 B, absent vs HEAD)
  - `PHOTOREC3-AUDIT.md` (11387 B, absent vs HEAD)
  - `scripts/test-photorec3.py` (6080 B, absent vs HEAD)
  - `ASSETS45-AUDIT.md` (15492 B, absent vs HEAD)
  - `scripts/test-assets45.py` (10349 B, absent vs HEAD)
- Candidates checked: 12. Not derived (present, already in HEAD unchanged): `STATUS45-AUDIT.md`, `scripts/test-status45.py`, `RELEASE35-AUDIT.md`, `scripts/test-release35.py`. No ambiguity in candidate derivation.
- `SHAFIX54-AUDIT.md` present at STEP0, but `scripts/test-status45.py` not derived (in HEAD unchanged), so hard-excluded from this commit.
- Total 75472 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0, not staged (12 lane files): `RELEASE36-AUDIT.md`, `scripts/test-release36.py`, `acpi/HANGSYNTH40-AUDIT.md`, `scripts/test-hangsynth40.py`, `ASSETS46-AUDIT.md`, `scripts/test-assets46.py`, `TMPIMAGE36-AUDIT.md`, `scripts/test-tmpimage36.py`, `PHONEREADY4-AUDIT.md`, `scripts/test-phoneready4.py`, `STOCKREADY2-AUDIT.md` (modified tracked), `scripts/test-stockready2.py` (modified tracked).
- STATUS46, TMPIMAGE37: no audit/script lane files at STEP0. Token-checked in tree/diff anyway. STOCKREADY2/ASSERTSCAN already in HEAD tree, diff-scoped only in harness.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), `scripts/test-assertscan.py` (tracked), HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked). Also `scripts/test-outcome.py` (present untracked, not a candidate, not staged).
- Also excluded: `config/a71.env` (present on disk, not in HEAD tree), `vendor/**`, `out/**`, `tmp/**`, `logs/**`.

## Commit + push
- Staged: `git add --sparse -- <8 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB).
- Commit: `67ce7cfc66987afd50232f12793205ddcb69a432`
  - Subject: `work: push132 record, status45, release35, health64 status45fail noted, photorec3 current, assets45`
  - Parent: `79b8ffe5996e591fda3bd304638d98c3d291a3cd`
  - Diff: exactly 8 files, 75472 B, 1331 insertions.
- Push: no-force, `79b8ffe..67ce7cf main -> main`. `git ls-remote origin HEAD` == `67ce7cfc66987afd50232f12793205ddcb69a432` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push133.py` (stdlib only): whitelist in commit/HEAD tree 8/8, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes in diff), blobs ≤1 MiB total 75472 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push133.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push133-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push133-pass.log`.
- Scratch `tmp/phase-push133/` removed, verified absent — `logs/phase-push133-cleanup.log`; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push133-postclean.log`.

## Deliverables (this lane, uncommitted)
- `PUSH133-AUDIT.md` (this file)
- `scripts/test-push133.py`
- `logs/phase-push133-pass.log`, `logs/phase-push133-seed.log`, `logs/phase-push133-postclean.log`, `logs/phase-push133-cleanup.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
