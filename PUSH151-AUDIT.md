# PUSH151 — commit+push since PUSH150

## STEP0
- HEAD (expected, actual): `3188f0d043262e27b0ffe9d49d43cc076e34fbf2` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 8 files, 82309 B (8 absent vs HEAD):
  - `PUSH150-AUDIT.md` (4005 B, absent vs HEAD)
  - `scripts/test-push150.py` (10092 B, absent vs HEAD)
  - `HEALTH79-AUDIT.md` (15739 B, absent vs HEAD)
  - `scripts/test-health79.py` (3818 B, absent vs HEAD)
  - `ASSETS64-AUDIT.md` (15761 B, absent vs HEAD)
  - `scripts/test-assets64.py` (10348 B, absent vs HEAD)
  - `TMPIMAGE52-AUDIT.md` (18255 B, absent vs HEAD)
  - `scripts/test-tmpimage52.py` (4291 B, absent vs HEAD)
- Candidates checked: 12, all present on disk. `STATUS60-AUDIT.md`/`scripts/test-status60.py` and `RELEASE51-AUDIT.md`/`scripts/test-release51.py` already in HEAD and unchanged vs HEAD, so excluded from derived whitelist (8, not 12). No ambiguity.
- Total 82309 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0 freeze, not staged (6 audit/script lane files): `RELEASE52-AUDIT.md`, `scripts/test-release52.py`, `acpi/HANGSYNTH52-AUDIT.md`, `scripts/test-hangsynth52.py`, `ASSETS66-AUDIT.md`, `scripts/test-assets66.py`. STATUS61, TMPIMAGE59 and PHOTOREC6 lane files absent at STEP0 freeze. All excluded lane tokens (`STATUS61`, `RELEASE52`, `HANGSYNTH52`, `ASSETS66`, `TMPIMAGE59`, `PHOTOREC6`) are token-checked in tree/diff regardless.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), `scripts/test-assertscan.py` (tracked), HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**`.

## Commit + push
- Staged: `git add --sparse -- <8 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB).
- Commit: `ccc4109dce5d96328411ab428ec9b1c6d59e8169`
  - Subject: `work: push150 record, status60, release51, health79, assets64, tmpimage52`
  - Parent: `3188f0d043262e27b0ffe9d49d43cc076e34fbf2`
  - Diff: exactly 8 files, 82309 B, 1567 insertions.
- Push: no-force, `3188f0d..ccc4109 main -> main`. `git ls-remote origin HEAD` == `ccc4109dce5d96328411ab428ec9b1c6d59e8169` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push151.py` (stdlib only): whitelist in commit/HEAD tree 8/8, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes in diff), blobs ≤1 MiB total 82309 B, remote==HEAD, commit parent/subject/ancestor, STATUS60/RELEASE51 in HEAD tree not in diff.
- Seed: `python3 scripts/test-push151.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push151-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push151-pass.log`.
- Scratch `tmp/phase-push151/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push151-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH151-AUDIT.md` (this file)
- `scripts/test-push151.py`
- `logs/phase-push151-seed.log`, `logs/phase-push151-pass.log`, `logs/phase-push151-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
