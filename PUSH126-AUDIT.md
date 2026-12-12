# PUSH126 — commit+push since PUSH125

## STEP0
- HEAD (expected, actual): `99f10af58291a209d548079b0be723a8c8e86e9a` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 13 files, 155015 B (13 absent vs HEAD, 0 modified):
  - `PUSH125-AUDIT.md` (3934 B)
  - `scripts/test-push125.py` (10439 B)
  - `SHAFIX53-AUDIT.md` (5732 B)
  - `STATUSRC1-AUDIT.md` (4800 B)
  - `scripts/test-statusrc1.py` (2310 B)
  - `HEALTH60-AUDIT.md` (15571 B)
  - `scripts/test-health60.py` (3261 B)
  - `ASSETS38-AUDIT.md` (18003 B)
  - `scripts/test-assets38.py` (13538 B)
  - `RELEASE32-AUDIT.md` (33390 B)
  - `scripts/test-release32.py` (22438 B)
  - `TMPIMAGE27-AUDIT.md` (17547 B)
  - `scripts/test-tmpimage27.py` (4052 B)
- Total 155015 B < 1 MiB. No ambiguity.

## Exclusions (STEP0 actual)
- Present on disk at STEP0, not staged (19 lane files): `STATUS42-AUDIT.md`, `scripts/test-status42.py`, `RELEASE33-AUDIT.md`, `scripts/test-release33.py`, `acpi/HANGSYNTH37-AUDIT.md`, `scripts/test-hangsynth37.py`, `ASSETS39-AUDIT.md`, `scripts/test-assets39.py`, `ASSETS40-AUDIT.md`, `scripts/test-assets40.py`, `TMPIMAGE28-AUDIT.md`, `scripts/test-tmpimage28.py`, `TMPIMAGE29-AUDIT.md`, `scripts/test-tmpimage29.py`, `TMPIMAGE30-AUDIT.md`, `scripts/test-tmpimage30.py`, `DEVSESS4-AUDIT.md`, `BISECT3-AUDIT.md`, `scripts/test-bisect3.py`.
- STATUS43, RELEASE34, HANGSYNTH38, ASSETS41: no audit/script lane files at STEP0. Token-checked in tree/diff anyway.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), `scripts/test-assertscan.py`, HOLDs `scripts/fd-build-windows9.sh` (modified), `scripts/test-winpe-image.py` (modified).
- Also excluded: `config/a71.env` (present on disk, not in HEAD tree), `vendor/**`, `out/**`, `tmp/**`, `logs/**`.

## Commit + push
- Staged: `git add --sparse -- <13 derived whitelist>` only. Staged list == STEP0 whitelist (verified before commit; no excluded, <1 MiB).
- Commit: `a74fa3aac9b4ef19c61e4896070187029e179c22`
  - Subject: `work: push125 record, shafix53 status41 race, statusrc1 current, health60 race-classed, assets38, release32`
  - Parent: `99f10af58291a209d548079b0be723a8c8e86e9a`
  - Diff: exactly 13 files, 155015 B, 2693 insertions.
- Push: no-force, `99f10af..a74fa3a main -> main`. `git ls-remote origin HEAD` == `a74fa3aac9b4ef19c61e4896070187029e179c22` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push126.py` (stdlib only): whitelist in commit/HEAD tree 13/13, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree+diff), blobs ≤1 MiB total 155015 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push126.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push126-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push126-harness.log`.
- Scratch `tmp/phase-push126/` removed, verified absent — `logs/phase-push126-cleanup.log`; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push126-postclean.log`.

## Deliverables (this lane, uncommitted)
- `PUSH126-AUDIT.md` (this file)
- `scripts/test-push126.py`
- `logs/phase-push126-harness.log`, `logs/phase-push126-seed.log`, `logs/phase-push126-postclean.log`, `logs/phase-push126-cleanup.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
