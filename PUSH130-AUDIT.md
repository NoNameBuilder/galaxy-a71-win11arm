# PUSH130 — commit+push since PUSH129

## STEP0
- HEAD (expected, actual): `ff56483d7290681bc24d6e169fa31a1ce10124b4` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 13 files, 129036 B (10 absent vs HEAD, 3 modified):
  - `PUSH129-AUDIT.md` (3917 B, absent vs HEAD)
  - `scripts/test-push129.py` (10310 B, absent vs HEAD)
  - `GUIDE46-AUDIT.md` (4518 B, absent vs HEAD)
  - `scripts/test-guide46.py` (3702 B, absent vs HEAD)
  - `OUTCOME-AUDIT.md` (29778 B, modified vs HEAD)
  - `OUTCOME2-AUDIT.md` (13588 B, absent vs HEAD)
  - `scripts/test-outcome2.py` (4826 B, absent vs HEAD)
  - `OUTCOME3-AUDIT.md` (6277 B, modified vs HEAD)
  - `scripts/test-outcome3.py` (4910 B, modified vs HEAD)
  - `HEALTH62-AUDIT.md` (14546 B, absent vs HEAD)
  - `scripts/test-health62.py` (3428 B, absent vs HEAD)
  - `ASSETS42-AUDIT.md` (17018 B, absent vs HEAD)
  - `scripts/test-assets42.py` (12218 B, absent vs HEAD)
- Candidates checked: 13, all derived. No ambiguity in candidate derivation (hashes stable on recheck before staging).
- Total 129036 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0, not staged (14 lane files): `STATUS44-AUDIT.md`, `scripts/test-status44.py`, `RELEASE35-AUDIT.md`, `scripts/test-release35.py`, `acpi/HANGSYNTH39-AUDIT.md`, `scripts/test-hangsynth39.py`, `ASSETS43-AUDIT.md`, `scripts/test-assets43.py`, `ASSETS44-AUDIT.md`, `scripts/test-assets44.py`, `TMPIMAGE32-AUDIT.md`, `scripts/test-tmpimage32.py`, `TMPIMAGE33-AUDIT.md`, `scripts/test-tmpimage33.py`.
- STATUS45, TMPIMAGE34, PHOTOREC3: no audit/script lane files at STEP0 (logs only). Token-checked in tree/diff anyway.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), `scripts/test-assertscan.py`, HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked). Also `scripts/test-outcome.py` (present untracked, not a candidate, not staged).
- Also excluded: `config/a71.env` (present on disk, not in HEAD tree), `vendor/**`, `out/**`, `tmp/**`, `logs/**`.

## Commit + push
- Staged: `git add --sparse -- <13 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB).
- Commit: `db1a2cbdfe1d7bb3082b9ddee93f464afbf501fe`
  - Subject: `work: guide46 outcome fold, outcome3 current, push129 record, health62 clean, assets42`
  - Parent: `ff56483d7290681bc24d6e169fa31a1ce10124b4`
  - Diff: exactly 13 files, 129036 B, 1724 insertions, 135 deletions.
- Push: no-force, `ff56483..db1a2cb main -> main`. `git ls-remote origin HEAD` == `db1a2cbdfe1d7bb3082b9ddee93f464afbf501fe` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push130.py` (stdlib only): whitelist in commit/HEAD tree 13/13, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree+diff), blobs ≤1 MiB total 129036 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push130.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push130-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push130-harness.log`.
- Scratch `tmp/phase-push130/` removed, verified absent — `logs/phase-push130-cleanup.log`; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push130-postclean.log`.

## Deliverables (this lane, uncommitted)
- `PUSH130-AUDIT.md` (this file)
- `scripts/test-push130.py`
- `logs/phase-push130-harness.log`, `logs/phase-push130-seed.log`, `logs/phase-push130-postclean.log`, `logs/phase-push130-cleanup.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
