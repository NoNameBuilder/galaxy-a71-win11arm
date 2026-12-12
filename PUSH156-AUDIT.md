# PUSH156 — commit+push since PUSH155

## STEP0
- HEAD (expected, actual): `9c16c7472f13bdea40eab67cb9bec95db2085b72` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 11 files (11 absent vs HEAD):
  - `PUSH155-AUDIT.md` (4029 B, absent vs HEAD)
  - `scripts/test-push155.py` (10139 B, absent vs HEAD)
  - `STATUS64-AUDIT.md` (42022 B, absent vs HEAD)
  - `scripts/test-status64.py` (14655 B, absent vs HEAD)
  - `RELEASE56-AUDIT.md` (32393 B, absent vs HEAD)
  - `scripts/test-release56.py` (21571 B, absent vs HEAD)
  - `SHAFIX57-AUDIT.md` (5101 B, absent vs HEAD)
  - `ASSETS69-AUDIT.md` (15505 B, absent vs HEAD)
  - `scripts/test-assets69.py` (10511 B, absent vs HEAD)
  - `TMPIMAGE57-AUDIT.md` (18646 B, absent vs HEAD)
  - `scripts/test-tmpimage57.py` (4444 B, absent vs HEAD)
- Candidates checked: 12 expected; `scripts/test-shafix57.py` absent on disk, so derived whitelist = 11. No ambiguity.
- Total committed blobs 179016 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0 freeze, not staged (5 audit/script lane files): `acpi/HANGSYNTH55-AUDIT.md`, `scripts/test-hangsynth55.py`, `TMPIMAGE64-AUDIT.md`, `DEVSESS9-AUDIT.md`, `scripts/test-devsess9.py`. STATUS65, RELEASE57, ASSETS71 lane audit/script files and `scripts/test-tmpimage64.py` absent at STEP0 freeze. `STATUSRC1-AUDIT.md` and `scripts/test-statusrc1.py` present modified tracked in HEAD tree, diff-scoped only. All excluded lane tokens (`STATUS65`, `RELEASE57`, `HANGSYNTH55`, `ASSETS71`, `TMPIMAGE64`, `DEVSESS9`, `STATUSRC1`) are token-checked in tree/diff as scoped.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), `ASSERTSCANFIX-AUDIT.md` (tracked), `scripts/test-assertscan.py` (tracked), HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**`.

## Commit + push
- Staged: `git add --sparse -- <11 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB).
- Commit: `45e85b69841dcbdc028d101bf7cfe6bd4cc573d9`
  - Subject: `work: push155 record, status64, release56, shafix57 race, assets69, tmpimage57`
  - Parent: `9c16c7472f13bdea40eab67cb9bec95db2085b72`
  - Diff: exactly 11 files, 179016 B, 2506 insertions.
- Push: no-force, `9c16c74..45e85b6 main -> main`. `git ls-remote origin HEAD` == `45e85b69841dcbdc028d101bf7cfe6bd4cc573d9` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push156.py` (stdlib only): whitelist in commit/HEAD tree 11/11, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes + ASSERTSCAN/HOLDs/STATUSRC1 in diff), blobs ≤1 MiB total 179016 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push156.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push156-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push156-pass.log`.
- Scratch `tmp/phase-push156/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push156-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH156-AUDIT.md` (this file)
- `scripts/test-push156.py`
- `logs/phase-push156-seed.log`, `logs/phase-push156-pass.log`, `logs/phase-push156-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
