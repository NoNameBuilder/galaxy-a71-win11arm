# PUSH157 — commit+push since PUSH156

## STEP0
- HEAD (expected, actual): `45e85b69841dcbdc028d101bf7cfe6bd4cc573d9` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 8 files (8 absent vs HEAD):
  - `PUSH156-AUDIT.md` (3799 B, absent vs HEAD)
  - `scripts/test-push156.py` (10368 B, absent vs HEAD)
  - `HEALTH84-AUDIT.md` (15854 B, absent vs HEAD)
  - `scripts/test-health84.py` (3474 B, absent vs HEAD)
  - `ASSETS70-AUDIT.md` (16966 B, absent vs HEAD)
  - `scripts/test-assets70.py` (11387 B, absent vs HEAD)
  - `TMPIMAGE58-AUDIT.md` (18601 B, absent vs HEAD)
  - `scripts/test-tmpimage58.py` (4451 B, absent vs HEAD)
- Candidates checked: 12 expected; `STATUS65-AUDIT.md`, `scripts/test-status65.py`, `RELEASE57-AUDIT.md`, `scripts/test-release57.py` absent on disk, so derived whitelist = 8. No ambiguity.
- Total committed blobs 84900 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0 freeze, not staged (2 audit/script lane files): `acpi/HANGSYNTH56-AUDIT.md`, `scripts/test-hangsynth56.py`. STATUS66, RELEASE58, ASSETS72, TMPIMAGE65, PHOTOREC7 lane audit/script files absent at STEP0 freeze. `STATUSRC1-AUDIT.md` and `scripts/test-statusrc1.py` present modified tracked in HEAD tree, diff-scoped only. All excluded lane tokens (`STATUS66`, `RELEASE58`, `HANGSYNTH56`, `ASSETS72`, `TMPIMAGE65`, `PHOTOREC7`, `STATUSRC1`) are token-checked in tree/diff as scoped.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), `ASSERTSCANFIX-AUDIT.md` (tracked), `scripts/test-assertscan.py` (tracked), HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**`.

## Commit + push
- Staged: `git add --sparse -- <8 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB).
- Commit: `ac4bf5bff93ac13dc7669b9856747d065c78863f`
  - Subject: `work: push156 record, status65, release57, health84, assets70, tmpimage58`
  - Parent: `45e85b69841dcbdc028d101bf7cfe6bd4cc573d9`
  - Diff: exactly 8 files, 84900 B, 1596 insertions.
- Push: no-force, `45e85b6..ac4bf5b main -> main`. `git ls-remote origin HEAD` == `ac4bf5bff93ac13dc7669b9856747d065c78863f` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push157.py` (stdlib only): whitelist in commit/HEAD tree 8/8, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes + ASSERTSCAN/HOLDs/STATUSRC1 in diff), blobs ≤1 MiB total 84900 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push157.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push157-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push157-pass.log`.
- Scratch `tmp/phase-push157/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push157-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH157-AUDIT.md` (this file)
- `scripts/test-push157.py`
- `logs/phase-push157-seed.log`, `logs/phase-push157-pass.log`, `logs/phase-push157-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
