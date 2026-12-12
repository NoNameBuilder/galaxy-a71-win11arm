# PUSH146 — commit+push since PUSH145

## STEP0
- HEAD (expected, actual): `1012d9218b5cd65384d8b5bf00e735eff4133cba` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files, 212532 B (12 absent vs HEAD):
  - `PUSH145-AUDIT.md` (3941 B, absent vs HEAD)
  - `scripts/test-push145.py` (9828 B, absent vs HEAD)
  - `STATUS56-AUDIT.md` (48536 B, absent vs HEAD)
  - `scripts/test-status56.py` (13619 B, absent vs HEAD)
  - `RELEASE47-AUDIT.md` (36490 B, absent vs HEAD)
  - `scripts/test-release47.py` (19717 B, absent vs HEAD)
  - `ASSETS58-AUDIT.md` (19315 B, absent vs HEAD)
  - `scripts/test-assets58.py` (12317 B, absent vs HEAD)
  - `ASSETS59-AUDIT.md` (15864 B, absent vs HEAD)
  - `scripts/test-assets59.py` (10556 B, absent vs HEAD)
  - `TMPIMAGE47-AUDIT.md` (17966 B, absent vs HEAD)
  - `scripts/test-tmpimage47.py` (4383 B, absent vs HEAD)
- Candidates checked: 12, all present on disk and absent vs HEAD, so all 12 derived. No ambiguity.
- Total 212532 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0 freeze, not staged (2 audit/script lane files): `STATUS57-AUDIT.md`, `scripts/test-status57.py`. STATUS58, RELEASE49, HANGSYNTH50, ASSETS62, TMPIMAGE55, STOCKREADY6 lane files absent at STEP0. All excluded lane tokens (`STATUS57`, `STATUS58`, `RELEASE49`, `HANGSYNTH50`, `ASSETS62`, `TMPIMAGE55`, `STOCKREADY6`) are also token-checked in tree/diff regardless of post-freeze disk appearances by parallel lanes.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), `scripts/test-assertscan.py` (tracked), HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env` (present on disk, not in HEAD tree), `vendor/**`, `out/**`, `tmp/**`, `logs/**`.

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB).
- Commit: `8ae011a4b8514125334b00d241b5fa0be702be27`
  - Subject: `work: push145 record, status56, release47, assets58/59, tmpimage47`
  - Parent: `1012d9218b5cd65384d8b5bf00e735eff4133cba`
  - Diff: exactly 12 files, 212532 B, 3063 insertions.
- Push: no-force, `1012d92..8ae011a main -> main`. `git ls-remote origin HEAD` == `8ae011a4b8514125334b00d241b5fa0be702be27` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push146.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes in diff), blobs ≤1 MiB total 212532 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push146.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push146-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push146-pass.log`.
- Scratch `tmp/phase-push146/` removed, verified absent — `logs/phase-push146-cleanup.log`; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push146-postclean.log`.

## Deliverables (this lane, uncommitted)
- `PUSH146-AUDIT.md` (this file)
- `scripts/test-push146.py`
- `logs/phase-push146-pass.log`, `logs/phase-push146-seed.log`, `logs/phase-push146-postclean.log`, `logs/phase-push146-cleanup.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
