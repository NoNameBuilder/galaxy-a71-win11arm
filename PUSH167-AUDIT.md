# PUSH167 — commit+push since PUSH166

## STEP0
- HEAD (expected, actual): `e2f0f378e48cb02227fdeff5a667e41b9a825358` — match at STEP0 and at staging freeze.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked):
  - `PUSH166-AUDIT.md` (4494 B, absent vs HEAD)
  - `scripts/test-push166.py` (11123 B, absent vs HEAD)
  - `STATUS73-AUDIT.md` (49606 B, absent vs HEAD)
  - `scripts/test-status73.py` (15527 B, absent vs HEAD)
  - `RELEASE64-AUDIT.md` (30019 B, absent vs HEAD)
  - `scripts/test-release64.py` (16515 B, absent vs HEAD)
  - `HEALTH92-AUDIT.md` (16901 B, absent vs HEAD)
  - `scripts/test-health92.py` (2959 B, absent vs HEAD)
  - `ASSETS80-AUDIT.md` (18169 B, absent vs HEAD)
  - `scripts/test-assets80.py` (11517 B, absent vs HEAD)
  - `TMPIMAGE68-AUDIT.md` (18576 B, absent vs HEAD)
  - `scripts/test-tmpimage68.py` (4551 B, absent vs HEAD)
- Candidates checked: 12 core expected, all 12 present on disk at STEP0 freeze. Derived whitelist = 12. No ambiguity at freeze (all derived candidates hash-stable over 5 s, verified twice; HEAD unchanged; staged blobs == STEP0 disk blobs).
- Total committed blobs 199957 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0, not staged: `TMPIMAGE76-AUDIT.md`, `scripts/test-tmpimage76.py`, `PHONEREADY11-AUDIT.md`, `scripts/test-phoneready11.py`. `STATUS74`, `RELEASE65`, `HANGSYNTH65` and `ASSETS81` lane audit/script files absent on disk at STEP0. All excluded lane tokens (`STATUS74`, `RELEASE65`, `HANGSYNTH65`, `ASSETS81`, `TMPIMAGE76`, `PHONEREADY11`) token-checked in tree/diff as scoped.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), `ASSERTSCANFIX-AUDIT.md` (tracked), `scripts/test-assertscan.py` (tracked), HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blobs == disk, no excluded, <1 MiB).
- Commit: `833de04f4028ba68b1c5e0a9177dd7489f63cb5b`
  - Subject: `work: push166 record, status73, release64, health92, assets80, tmpimage68`
  - Parent: `e2f0f378e48cb02227fdeff5a667e41b9a825358`
  - Diff: exactly 12 files, 199957 B, 2824 insertions, 0 deletions.
- Push: no-force, `e2f0f37..833de04 main -> main`. `git ls-remote origin HEAD` == `833de04f4028ba68b1c5e0a9177dd7489f63cb5b` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push167.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 199957 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push167.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push167-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push167-pass.log`.
- Scratch `tmp/phase-push167/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push167-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH167-AUDIT.md` (this file)
- `scripts/test-push167.py`
- `logs/phase-push167-seed.log`, `logs/phase-push167-pass.log`, `logs/phase-push167-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
