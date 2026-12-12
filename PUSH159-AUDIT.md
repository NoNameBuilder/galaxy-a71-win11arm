# PUSH159 — commit+push since PUSH158

## STEP0
- HEAD (expected, actual): `8c766bfb89689084da9d1e55b34c3a530088ac76` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD):
  - `PUSH158-AUDIT.md` (3832 B, absent vs HEAD)
  - `scripts/test-push158.py` (10182 B, absent vs HEAD)
  - `STATUS66-AUDIT.md` (42679 B, absent vs HEAD)
  - `scripts/test-status66.py` (13599 B, absent vs HEAD)
  - `RELEASE58-AUDIT.md` (32989 B, absent vs HEAD)
  - `scripts/test-release58.py` (22667 B, absent vs HEAD)
  - `HEALTH86-AUDIT.md` (15977 B, absent vs HEAD)
  - `scripts/test-health86.py` (3445 B, absent vs HEAD)
  - `ASSETS72-AUDIT.md` (18874 B, absent vs HEAD)
  - `scripts/test-assets72.py` (12754 B, absent vs HEAD)
  - `TMPIMAGE60-AUDIT.md` (19293 B, absent vs HEAD)
  - `scripts/test-tmpimage60.py` (4633 B, absent vs HEAD)
- Candidates checked: 12 expected; all 12 present on disk, so derived whitelist = 12. No ambiguity.
- Total committed blobs 200924 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0 freeze, not staged (6 audit/script lane files): `STOCKREADY8-AUDIT.md`, `scripts/test-stockready8.py`, `TMPIMAGE67-AUDIT.md`, `scripts/test-tmpimage67.py`, `acpi/HANGSYNTH58-AUDIT.md`, `scripts/test-hangsynth58.py`. STATUS67, RELEASE59, ASSETS74 lane audit/script files absent at STEP0 freeze. All excluded lane tokens (`STATUS67`, `RELEASE59`, `HANGSYNTH58`, `ASSETS74`, `TMPIMAGE67`, `STOCKREADY8`) are token-checked in tree/diff as scoped. `STATUSRC1-AUDIT.md` and `scripts/test-statusrc1.py` present modified tracked in HEAD tree, diff-scoped only.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), `ASSERTSCANFIX-AUDIT.md` (tracked), `scripts/test-assertscan.py` (tracked), HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB).
- Commit: `88539c51d96bc075d0d8d3593b4fab2a32d5b63c`
  - Subject: `work: push158 record, status66, release58, health86, assets72, tmpimage60`
  - Parent: `8c766bfb89689084da9d1e55b34c3a530088ac76`
  - Diff: exactly 12 files, 200924 B, 2859 insertions.
- Push: no-force, `8c766bf..88539c5 main -> main`. `git ls-remote origin HEAD` == `88539c51d96bc075d0d8d3593b4fab2a32d5b63c` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push159.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes + ASSERTSCAN/HOLDs/STATUSRC1 in diff), blobs ≤1 MiB total 200924 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push159.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push159-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push159-pass.log`.
- Scratch `tmp/phase-push159/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push159-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH159-AUDIT.md` (this file)
- `scripts/test-push159.py`
- `logs/phase-push159-seed.log`, `logs/phase-push159-pass.log`, `logs/phase-push159-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
