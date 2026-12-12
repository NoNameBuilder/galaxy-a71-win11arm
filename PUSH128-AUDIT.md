# PUSH128 — commit+push since PUSH127

## STEP0
- HEAD (expected, actual): `66d94f14dcb3d9d8533bd7d8d1f95c1981aa91fd` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 10 files, 93340 B (10 absent vs HEAD, 0 modified):
  - `PUSH127-AUDIT.md` (3592 B)
  - `scripts/test-push127.py` (9983 B)
  - `BISECT3-AUDIT.md` (8116 B)
  - `scripts/test-bisect3.py` (4290 B)
  - `DEVSESS4-AUDIT.md` (18891 B)
  - `scripts/test-devsess4.py` (4326 B)
  - `TMPIMAGE28-AUDIT.md` (17807 B)
  - `scripts/test-tmpimage28.py` (4273 B)
  - `TMPIMAGE29-AUDIT.md` (17885 B)
  - `scripts/test-tmpimage29.py` (4177 B)
- Candidates checked: 12. `STATUS42-AUDIT.md` + `scripts/test-status42.py` present on disk but already in HEAD and unmodified, hence not derived.
- Total 93340 B < 1 MiB. No ambiguity.

## Exclusions (STEP0 actual)
- Present on disk at STEP0, not staged (16 lane files): `STATUS43-AUDIT.md`, `scripts/test-status43.py`, `RELEASE34-AUDIT.md`, `scripts/test-release34.py`, `acpi/HANGSYNTH38-AUDIT.md`, `scripts/test-hangsynth38.py`, `ASSETS40-AUDIT.md`, `scripts/test-assets40.py`, `ASSETS41-AUDIT.md`, `scripts/test-assets41.py`, `ASSETS42-AUDIT.md`, `scripts/test-assets42.py`, `TMPIMAGE31-AUDIT.md`, `scripts/test-tmpimage31.py`, `OUTCOME2-AUDIT.md`, `scripts/test-outcome.py`.
- STATUS44, TMPIMAGE32: no audit/script lane files at STEP0. Token-checked in tree/diff anyway.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), `scripts/test-assertscan.py`, HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env` (present on disk, not in HEAD tree), `vendor/**`, `out/**`, `tmp/**`, `logs/**`.

## Commit + push
- Staged: `git add --sparse -- <10 derived whitelist>` only. Staged list == STEP0 whitelist (verified before commit; no excluded, <1 MiB).
- Commit: `18c2c157e88fc3a32bead2d06fbc8dc8801627df`
  - Subject: `work: push127 record, status42 bisect@HEAD, bisect3 spec-current, devsess4 spec-current, tmpimage28/29`
  - Parent: `66d94f14dcb3d9d8533bd7d8d1f95c1981aa91fd`
  - Diff: exactly 10 files, 93340 B, 1695 insertions.
- Push: no-force, `66d94f1..18c2c15 main -> main`. `git ls-remote origin HEAD` == `18c2c157e88fc3a32bead2d06fbc8dc8801627df` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push128.py` (stdlib only): whitelist in commit/HEAD tree 10/10, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree+diff), blobs ≤1 MiB total 93340 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push128.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push128-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push128-harness.log`.
- Scratch `tmp/phase-push128/` removed, verified absent — `logs/phase-push128-cleanup.log`; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push128-postclean.log`.

## Deliverables (this lane, uncommitted)
- `PUSH128-AUDIT.md` (this file)
- `scripts/test-push128.py`
- `logs/phase-push128-harness.log`, `logs/phase-push128-seed.log`, `logs/phase-push128-postclean.log`, `logs/phase-push128-cleanup.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
