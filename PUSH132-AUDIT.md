# PUSH132 — commit+push since PUSH131

## STEP0
- HEAD (expected, actual): `6fddf1ff67c655cfd2b5851734c6d0db7f347e01` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 8 files, 221367 B (8 absent vs HEAD, 0 modified):
  - `PUSH131-AUDIT.md` (3711 B, absent vs HEAD)
  - `scripts/test-push131.py` (9998 B, absent vs HEAD)
  - `STATUS45-AUDIT.md` (39727 B, absent vs HEAD)
  - `scripts/test-status45.py` (16823 B, absent vs HEAD)
  - `acpi/HANGSYNTH38-AUDIT.md` (55271 B, absent vs HEAD)
  - `scripts/test-hangsynth38.py` (25841 B, absent vs HEAD)
  - `acpi/HANGSYNTH39-AUDIT.md` (54427 B, absent vs HEAD)
  - `scripts/test-hangsynth39.py` (15569 B, absent vs HEAD)
- Candidates checked: 12. Not derived (present, already in HEAD unchanged): `HEALTH63-AUDIT.md`, `scripts/test-health63.py`, `ASSETS44-AUDIT.md`, `scripts/test-assets44.py`. No ambiguity in candidate derivation.
- Total 221367 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0, not staged (11 lane files): `RELEASE36-AUDIT.md`, `scripts/test-release36.py`, `acpi/HANGSYNTH40-AUDIT.md` (no `scripts/test-hangsynth40.py` at STEP0), `ASSETS45-AUDIT.md`, `scripts/test-assets45.py`, `TMPIMAGE35-AUDIT.md`, `scripts/test-tmpimage35.py`, `PHOTOREC3-AUDIT.md`, `scripts/test-photorec3.py`, `PHONEREADY4-AUDIT.md`, `scripts/test-phoneready4.py`.
- ASSETS46, TMPIMAGE36: no audit/script lane files at STEP0. Token-checked in tree/diff anyway.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), `scripts/test-assertscan.py` (tracked), HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked). Also `scripts/test-outcome.py` (present untracked, not a candidate, not staged).
- Also excluded: `config/a71.env` (present on disk, not in HEAD tree), `vendor/**`, `out/**`, `tmp/**`, `logs/**`.

## Commit + push
- Staged: `git add --sparse -- <8 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB).
- Commit: `79b8ffe5996e591fda3bd304638d98c3d291a3cd`
  - Subject: `work: push131 record, status45, health63, assets44, hangsynth38/39`
  - Parent: `6fddf1ff67c655cfd2b5851734c6d0db7f347e01`
  - Diff: exactly 8 files, 221367 B, 3059 insertions.
- Push: no-force, `6fddf1f..79b8ffe main -> main`. `git ls-remote origin HEAD` == `79b8ffe5996e591fda3bd304638d98c3d291a3cd` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push132.py` (stdlib only): whitelist in commit/HEAD tree 8/8, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree+diff), blobs ≤1 MiB total 221367 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push132.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push132-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push132-pass.log`.
- Scratch `tmp/phase-push132/` removed, verified absent — `logs/phase-push132-cleanup.log`; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push132-postclean.log`.

## Deliverables (this lane, uncommitted)
- `PUSH132-AUDIT.md` (this file)
- `scripts/test-push132.py`
- `logs/phase-push132-pass.log`, `logs/phase-push132-seed.log`, `logs/phase-push132-postclean.log`, `logs/phase-push132-cleanup.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
