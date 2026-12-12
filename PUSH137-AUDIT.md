# PUSH137 — commit+push since PUSH136

## STEP0
- HEAD (expected, actual): `c7a74b7612ad88c2dc9dca0f94d50ef3b5e1a77d` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files, 217636 B (12 absent vs HEAD):
  - `PUSH136-AUDIT.md` (4045 B, absent vs HEAD)
  - `scripts/test-push136.py` (9739 B, absent vs HEAD)
  - `STATUS47-AUDIT.md` (44673 B, absent vs HEAD)
  - `scripts/test-status47.py` (18843 B, absent vs HEAD)
  - `HEALTH66-AUDIT.md` (14460 B, absent vs HEAD)
  - `scripts/test-health66.py` (3572 B, absent vs HEAD)
  - `DEVSESS5-AUDIT.md` (19707 B, absent vs HEAD)
  - `scripts/test-devsess5.py` (4458 B, absent vs HEAD)
  - `PITGATE3-AUDIT.md` (8155 B, absent vs HEAD)
  - `scripts/test-pitgate3.py` (7527 B, absent vs HEAD)
  - `acpi/HANGSYNTH41-AUDIT.md` (62572 B, absent vs HEAD)
  - `scripts/test-hangsynth41.py` (19885 B, absent vs HEAD)
- Candidates checked: 12, all present on disk and absent vs HEAD, so all 12 derived. No ambiguity.
- Total 217636 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0, not staged (8 lane files): `RELEASE38-AUDIT.md`, `scripts/test-release38.py`, `acpi/HANGSYNTH42-AUDIT.md`, `scripts/test-hangsynth42.py`, `ASSETS49-AUDIT.md`, `scripts/test-assets49.py`, `TMPIMAGE40-AUDIT.md`, `scripts/test-tmpimage40.py`.
- STATUS48, HANGSYNTH43, ASSETS50, TMPIMAGE41, OUTCOMERC1: no lane files at STEP0. Token-checked in tree/diff anyway.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), `scripts/test-assertscan.py` (tracked), `ASSERTSCANFIX-AUDIT.md` (tracked, ASSERTSCAN-token-covered), HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env` (present on disk, not in HEAD tree), `vendor/**`, `out/**`, `tmp/**`, `logs/**`.

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB).
- Commit: `d49afff77607e5071d812178de04157ae1e52f20`
  - Subject: `work: push136 record, status47, health66 clean, devsess5 spec-current, pitgate3 stop, hangsynth41`
  - Parent: `c7a74b7612ad88c2dc9dca0f94d50ef3b5e1a77d`
  - Diff: exactly 12 files, 217636 B, 3218 insertions.
- Push: no-force, `c7a74b7..d49afff main -> main`. `git ls-remote origin HEAD` == `d49afff77607e5071d812178de04157ae1e52f20` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push137.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes in diff), blobs ≤1 MiB total 217636 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push137.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push137-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push137-pass.log`.
- Scratch `tmp/phase-push137/` removed, verified absent — `logs/phase-push137-cleanup.log`; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push137-postclean.log`.

## Deliverables (this lane, uncommitted)
- `PUSH137-AUDIT.md` (this file)
- `scripts/test-push137.py`
- `logs/phase-push137-pass.log`, `logs/phase-push137-seed.log`, `logs/phase-push137-postclean.log`, `logs/phase-push137-cleanup.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
