# PUSH166 — commit+push since PUSH165

## STEP0
- HEAD (expected, actual): `091054c9523f6d7ae5a0162f50cc8c838f351d98` — match at STEP0 and at staging freeze.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked):
  - `PUSH165-AUDIT.md` (3886 B, absent vs HEAD)
  - `scripts/test-push165.py` (10077 B, absent vs HEAD)
  - `STATUS72-AUDIT.md` (44959 B, absent vs HEAD)
  - `scripts/test-status72.py` (14688 B, absent vs HEAD)
  - `HEALTH91-AUDIT.md` (16255 B, absent vs HEAD)
  - `scripts/test-health91.py` (4012 B, absent vs HEAD)
  - `ASSETS79-AUDIT.md` (19838 B, absent vs HEAD)
  - `scripts/test-assets79.py` (13718 B, absent vs HEAD)
  - `TMPIMAGE67-AUDIT.md` (18248 B, absent vs HEAD)
  - `scripts/test-tmpimage67.py` (4440 B, absent vs HEAD)
  - `SHAFIX59-AUDIT.md` (6236 B, absent vs HEAD)
  - `SHAFIX60-AUDIT.md` (6673 B, absent vs HEAD)
- Candidates checked: 12 core expected; 10 present on disk at STEP0 freeze, `RELEASE64-AUDIT.md` + `scripts/test-release64.py` ABSENT on disk at STEP0 (and anywhere outside `tmp/`/`.git`), hence excluded from whitelist. Derived whitelist = 12 after SHAFIX rule below. No ambiguity at freeze (all derived candidates hash-stable over 5 s; HEAD unchanged).
- SHAFIX59/SHAFIX60 actual: both audits state Edited: NOTHING. `SHAFIX59-AUDIT.md` + `SHAFIX60-AUDIT.md` present + untracked at STEP0 → included. `scripts/test-release63.py` + `RELEASE63-AUDIT.md` tracked-unmodified vs HEAD at STEP0 → not STEP0-derived, excluded (pre-existing in tree, not in diff). `scripts/test-assets79.py` + `ASSETS79-AUDIT.md` already core candidates → included once.
- Total committed blobs 163030 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0, not staged: `acpi/HANGSYNTH64-AUDIT.md`, `scripts/test-hangsynth64.py`, `ASSETS80-AUDIT.md`, `scripts/test-assets80.py`, `PHOTOREC9-AUDIT.md`, `scripts/test-photorec9.py`. `STATUS73`, `RELEASE65` and `TMPIMAGE76` lane audit/script files absent at STEP0. All excluded lane tokens (`STATUS73`, `RELEASE65`, `HANGSYNTH64`, `ASSETS80`, `TMPIMAGE76`, `PHOTOREC9`) plus absent `RELEASE64` are token-checked in tree/diff as scoped.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), `ASSERTSCANFIX-AUDIT.md` (tracked), `scripts/test-assertscan.py` (tracked), HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blobs == disk, no excluded, <1 MiB).
- Commit: `e2f0f378e48cb02227fdeff5a667e41b9a825358`
  - Subject: `work: push165 record, status72, release64, health91, assets79, tmpimage67`
  - Parent: `091054c9523f6d7ae5a0162f50cc8c838f351d98`
  - Diff: exactly 12 files, 163030 B, 2557 insertions, 0 deletions.
- Push: no-force, `091054c..e2f0f37 main -> main`. `git ls-remote origin HEAD` == `e2f0f378e48cb02227fdeff5a667e41b9a825358` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push166.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), RELEASE63 pre-existing not in diff, RELEASE64 absent tree/diff, blobs ≤1 MiB total 163030 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push166.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push166-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push166-pass.log`.
- Scratch `tmp/phase-push166/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push166-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH166-AUDIT.md` (this file)
- `scripts/test-push166.py`
- `logs/phase-push166-seed.log`, `logs/phase-push166-pass.log`, `logs/phase-push166-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
