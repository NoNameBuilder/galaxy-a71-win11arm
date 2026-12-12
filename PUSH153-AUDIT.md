# PUSH153 — commit+push since PUSH152

## STEP0
- HEAD (expected, actual): `e03038d972bb46fe2891ed22a5241445754d254d` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD):
  - `PUSH152-AUDIT.md` (3639 B, absent vs HEAD)
  - `scripts/test-push152.py` (9824 B, absent vs HEAD)
  - `STATUS62-AUDIT.md` (39520 B, absent vs HEAD)
  - `scripts/test-status62.py` (13522 B, absent vs HEAD)
  - `RELEASE53-AUDIT.md` (31592 B, absent vs HEAD)
  - `scripts/test-release53.py` (19803 B, absent vs HEAD)
  - `HEALTH81-AUDIT.md` (16700 B, absent vs HEAD)
  - `scripts/test-health81.py` (3661 B, absent vs HEAD)
  - `ASSETS66-AUDIT.md` (14548 B, absent vs HEAD)
  - `scripts/test-assets66.py` (9451 B, absent vs HEAD)
  - `TMPIMAGE54-AUDIT.md` (17747 B, absent vs HEAD)
  - `scripts/test-tmpimage54.py` (4210 B, absent vs HEAD)
- Candidates checked: 12, all present on disk and absent vs HEAD, so derived whitelist = 12. No ambiguity.
- Total committed blobs 184217 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0 freeze, not staged (4 audit/script lane files): `acpi/HANGSYNTH52-AUDIT.md`, `scripts/test-hangsynth52.py`, `PHONEREADY8-AUDIT.md`, `scripts/test-phoneready8.py`. STATUS63, RELEASE54, ASSETS67 and TMPIMAGE60 lane audit/script files absent at STEP0 freeze. All excluded lane tokens (`STATUS63`, `RELEASE54`, `HANGSYNTH52`, `ASSETS67`, `TMPIMAGE60`, `PHONEREADY8`) are token-checked in tree/diff regardless.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), `scripts/test-assertscan.py` (tracked), HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**`.

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB).
- Commit: `c0e2c639188cbcc371b5e4228f37469c50739356`
  - Subject: `work: push152 record, status62, release53, health81, assets66, tmpimage54`
  - Parent: `e03038d972bb46fe2891ed22a5241445754d254d`
  - Diff: exactly 12 files, 184217 B, 2658 insertions.
- Push: no-force, `e03038d..c0e2c63 main -> main`. `git ls-remote origin HEAD` == `c0e2c639188cbcc371b5e4228f37469c50739356` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push153.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes in diff), blobs ≤1 MiB total 184217 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push153.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push153-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push153-pass.log`.
- Scratch `tmp/phase-push153/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push153-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH153-AUDIT.md` (this file)
- `scripts/test-push153.py`
- `logs/phase-push153-seed.log`, `logs/phase-push153-pass.log`, `logs/phase-push153-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
