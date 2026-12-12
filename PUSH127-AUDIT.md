# PUSH127 — commit+push since PUSH126

## STEP0
- HEAD (expected, actual): `a74fa3aac9b4ef19c61e4896070187029e179c22` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 10 files, 248983 B (10 absent vs HEAD, 0 modified):
  - `PUSH126-AUDIT.md` (3686 B)
  - `scripts/test-push126.py` (10243 B)
  - `STATUS42-AUDIT.md` (58610 B)
  - `scripts/test-status42.py` (20274 B)
  - `RELEASE33-AUDIT.md` (33061 B)
  - `scripts/test-release33.py` (24409 B)
  - `acpi/HANGSYNTH37-AUDIT.md` (44858 B)
  - `scripts/test-hangsynth37.py` (21005 B)
  - `ASSETS39-AUDIT.md` (18853 B)
  - `scripts/test-assets39.py` (13984 B)
- Candidates checked: 12. `STATUS41-AUDIT.md` + `scripts/test-status41.py` present on disk but already in HEAD and unmodified, hence not derived.
- Total 248983 B < 1 MiB. No ambiguity.

## Exclusions (STEP0 actual)
- Present on disk at STEP0, not staged (16 lane files): `RELEASE34-AUDIT.md`, `scripts/test-release34.py`, `acpi/HANGSYNTH38-AUDIT.md`, `scripts/test-hangsynth38.py`, `ASSETS40-AUDIT.md`, `scripts/test-assets40.py`, `ASSETS41-AUDIT.md`, `scripts/test-assets41.py`, `TMPIMAGE30-AUDIT.md`, `scripts/test-tmpimage30.py`, `DEVSESS4-AUDIT.md`, `scripts/test-devsess4.py`, `OUTCOME2-AUDIT.md`, `scripts/test-outcome.py`, `BISECT3-AUDIT.md`, `scripts/test-bisect3.py`.
- STATUS43, TMPIMAGE31: no audit/script lane files at STEP0. Token-checked in tree/diff anyway.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), `scripts/test-assertscan.py`, HOLDs `scripts/fd-build-windows9.sh` (modified), `scripts/test-winpe-image.py` (modified).
- Also excluded: `config/a71.env` (present on disk, not in HEAD tree), `vendor/**`, `out/**`, `tmp/**`, `logs/**`.

## Commit + push
- Staged: `git add --sparse -- <10 derived whitelist>` only. Staged list == STEP0 whitelist (verified before commit; no excluded, <1 MiB).
- Commit: `66d94f14dcb3d9d8533bd7d8d1f95c1981aa91fd`
  - Subject: `work: push126 record, status41/42, release33, hangsynth37, assets39`
  - Parent: `a74fa3aac9b4ef19c61e4896070187029e179c22`
  - Diff: exactly 10 files, 248983 B, 3802 insertions.
- Push: no-force, `a74fa3a..66d94f1 main -> main`. `git ls-remote origin HEAD` == `66d94f14dcb3d9d8533bd7d8d1f95c1981aa91fd` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push127.py` (stdlib only): whitelist in commit/HEAD tree 10/10, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree+diff), blobs ≤1 MiB total 248983 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push127.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push127-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push127-harness.log`.
- Scratch `tmp/phase-push127/` removed, verified absent — `logs/phase-push127-cleanup.log`; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push127-postclean.log`.

## Deliverables (this lane, uncommitted)
- `PUSH127-AUDIT.md` (this file)
- `scripts/test-push127.py`
- `logs/phase-push127-harness.log`, `logs/phase-push127-seed.log`, `logs/phase-push127-postclean.log`, `logs/phase-push127-cleanup.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
