# PUSH125 — commit+push since PUSH124

## STEP0
- HEAD (expected, actual): `3e1bd6fa3311565dfdea996cb86f5771c17e11ce` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files, 304362 B (11 absent vs HEAD + 1 modified):
  - `PUSH124-AUDIT.md` (3641 B)
  - `scripts/test-push124.py` (10283 B)
  - `SHAFIX52-AUDIT.md` (5937 B)
  - `scripts/test-bisectproto.py` (7697 B, modified vs HEAD)
  - `STATUS41-AUDIT.md` (52561 B)
  - `scripts/test-status41.py` (18573 B)
  - `acpi/HANGSYNTH35-AUDIT.md` (46142 B)
  - `scripts/test-hangsynth35.py` (25535 B)
  - `acpi/HANGSYNTH36-AUDIT.md` (50734 B)
  - `scripts/test-hangsynth36.py` (29073 B)
  - `RELEASE31-AUDIT.md` (31873 B)
  - `scripts/test-release31.py` (22313 B)
- Total 304362 B < 1 MiB. No ambiguity.
- `scripts/test-status41.py`: derived AND `SHAFIX53-AUDIT.md` present at STEP0 → included per instruction. Actual: included. `SHAFIX53-AUDIT.md` itself is not a candidate → not in whitelist, not staged.

## Exclusions (STEP0 actual)
- Present on disk at STEP0, not staged (18 lane files): `STATUS42-AUDIT.md`, `scripts/test-status42.py`, `RELEASE32-AUDIT.md`, `scripts/test-release32.py`, `RELEASE33-AUDIT.md`, `scripts/test-release33.py`, `acpi/HANGSYNTH37-AUDIT.md`, `scripts/test-hangsynth37.py`, `ASSETS38-AUDIT.md`, `scripts/test-assets38.py`, `ASSETS39-AUDIT.md`, `scripts/test-assets39.py`, `HEALTH60-AUDIT.md`, `scripts/test-health60.py`, `TMPIMAGE28-AUDIT.md`, `scripts/test-tmpimage28.py`, `TMPIMAGE29-AUDIT.md`, `scripts/test-tmpimage29.py`.
- ASSETS40, BISECT3: no audit/script lane files at STEP0 (logs only; ASSETS40 also `tmp/phase-assets40/snapshot.py`). Token-checked in tree/diff anyway.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), `scripts/test-assertscan.py`, HOLDs `scripts/fd-build-windows9.sh` (modified), `scripts/test-winpe-image.py` (modified).
- Also excluded: `SHAFIX53-AUDIT.md` (above), `config/a71.env` (present on disk, not in HEAD tree), `vendor/**`, `out/**`, `tmp/**`, `logs/**`.

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged list == STEP0 whitelist (verified before commit; no excluded, <1 MiB).
- Commit: `99f10af58291a209d548079b0be723a8c8e86e9a`
  - Subject: `work: push124 record, shafix52 bisectproto guard, status41, hangsynth35/36, release31`
  - Parent: `3e1bd6fa3311565dfdea996cb86f5771c17e11ce`
  - Diff: exactly 12 files, 304362 B, 4314 insertions, 2 deletions.
- Push: no-force, `3e1bd6f..99f10af main -> main`. `git ls-remote origin HEAD` == `99f10af58291a209d548079b0be723a8c8e86e9a` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push125.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree+diff), blobs ≤1 MiB total 304362 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push125.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push125-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push125-harness.log`.
- Scratch `tmp/phase-push125/` removed, verified absent — `logs/phase-push125-cleanup.log`; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push125-postclean.log`.

## Deliverables (this lane, uncommitted)
- `PUSH125-AUDIT.md` (this file)
- `scripts/test-push125.py`
- `logs/phase-push125-harness.log`, `logs/phase-push125-seed.log`, `logs/phase-push125-postclean.log`, `logs/phase-push125-cleanup.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
