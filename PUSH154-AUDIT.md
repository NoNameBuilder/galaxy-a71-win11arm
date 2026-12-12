# PUSH154 — commit+push since PUSH153

## STEP0
- HEAD (expected, actual): `c0e2c639188cbcc371b5e4228f37469c50739356` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD):
  - `PUSH153-AUDIT.md` (3618 B, absent vs HEAD)
  - `scripts/test-push153.py` (9819 B, absent vs HEAD)
  - `STATUS63-AUDIT.md` (40662 B, absent vs HEAD)
  - `scripts/test-status63.py` (14153 B, absent vs HEAD)
  - `RELEASE54-AUDIT.md` (32795 B, absent vs HEAD)
  - `scripts/test-release54.py` (20599 B, absent vs HEAD)
  - `HEALTH82-AUDIT.md` (15953 B, absent vs HEAD)
  - `scripts/test-health82.py` (3367 B, absent vs HEAD)
  - `ASSETS67-AUDIT.md` (14211 B, absent vs HEAD)
  - `scripts/test-assets67.py` (9099 B, absent vs HEAD)
  - `TMPIMAGE55-AUDIT.md` (18706 B, absent vs HEAD)
  - `scripts/test-tmpimage55.py` (4298 B, absent vs HEAD)
- Candidates checked: 12, all present on disk and absent vs HEAD, so derived whitelist = 12. No ambiguity.
- Total committed blobs 187280 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0 freeze, not staged (8 audit/script lane files): `acpi/HANGSYNTH53-AUDIT.md`, `scripts/test-hangsynth53.py`, `ASSETS68-AUDIT.md`, `scripts/test-assets68.py`, `TMPIMAGE61-AUDIT.md`, `scripts/test-tmpimage61.py`, `STOCKREADY7-AUDIT.md`, `scripts/test-stockready7.py`. STATUS64 and RELEASE55 lane audit/script files absent at STEP0 freeze. All excluded lane tokens (`STATUS64`, `RELEASE55`, `HANGSYNTH53`, `ASSETS68`, `TMPIMAGE61`, `STOCKREADY7`) are token-checked in tree/diff regardless.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), `ASSERTSCANFIX-AUDIT.md` (tracked), `scripts/test-assertscan.py` (tracked), HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**`.

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB).
- Commit: `5efe6ea39e8687e0f57edc74187e46877770c1e6`
  - Subject: `work: push153 record, status63, release54, health82, assets67, tmpimage55`
  - Parent: `c0e2c639188cbcc371b5e4228f37469c50739356`
  - Diff: exactly 12 files, 187280 B, 2698 insertions.
- Push: no-force, `c0e2c63..5efe6ea main -> main`. `git ls-remote origin HEAD` == `5efe6ea39e8687e0f57edc74187e46877770c1e6` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push154.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes in diff), blobs ≤1 MiB total 187280 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push154.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push154-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push154-pass.log`.
- Scratch `tmp/phase-push154/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push154-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH154-AUDIT.md` (this file)
- `scripts/test-push154.py`
- `logs/phase-push154-seed.log`, `logs/phase-push154-pass.log`, `logs/phase-push154-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
