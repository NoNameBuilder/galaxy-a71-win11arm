# PUSH174 — commit+push since PUSH173

## STEP0
- HEAD (expected, actual): `43107844183c2db253e5dc80dbba13461bbedc7f` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at stable freeze):
  - `PUSH173-AUDIT.md` (3667 B, absent vs HEAD)
  - `scripts/test-push173.py` (9767 B, absent vs HEAD)
  - `STATUS80-AUDIT.md` (42870 B, absent vs HEAD)
  - `scripts/test-status80.py` (13789 B, absent vs HEAD)
  - `RELEASE73-AUDIT.md` (28962 B, absent vs HEAD)
  - `scripts/test-release73.py` (15907 B, absent vs HEAD)
  - `HEALTH100-AUDIT.md` (16532 B, absent vs HEAD)
  - `scripts/test-health100.py` (2900 B, absent vs HEAD)
  - `ASSETS87-AUDIT.md` (21319 B, absent vs HEAD)
  - `scripts/test-assets87.py` (13354 B, absent vs HEAD)
  - `TMPIMAGE75-AUDIT.md` (19291 B, absent vs HEAD)
  - `scripts/test-tmpimage75.py` (4929 B, absent vs HEAD)
- Candidates checked: 12 expected, all 12 present on disk at stable STEP0 freeze. Derived whitelist = 12. Actual list governs. First transient probe showed `scripts/test-status80.py` absent and RELEASE73 files mutating under concurrent lane delivery; stability poll 5×12s showed sizes/mtimes unchanged (total 193287 B) before staging, so re-derived stable list governs. No remaining ambiguity.
- Total committed blobs 193287 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0, not staged: `ASSETS90-AUDIT.md` (16980 B), `scripts/test-assets90.py` (11357 B), `PHOTOREC11-AUDIT.md` (12749 B), `scripts/test-photorec11.py` (7084 B). `STATUS81`, `RELEASE74`, `HANGSYNTH72`, `TMPIMAGE88` lane files absent on disk at STEP0 (checked audit/script patterns, case-insensitive). All excluded lane tokens (`STATUS81`, `RELEASE74`, `HANGSYNTH72`, `ASSETS90`, `TMPIMAGE88`, `PHOTOREC11`) token-checked in tree/diff as scoped.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, no unstaged whitelist changes).
- Commit: `32c1a8d8a76c0588da8f17704df887df88386cb4`
  - Subject: `work: push173 record, status80, release73, health100, assets87, tmpimage75`
  - Parent: `43107844183c2db253e5dc80dbba13461bbedc7f`
  - Diff: exactly 12 files, 193287 B, 2629 insertions, 0 deletions.
- Push: no-force, `4310784..32c1a8d main -> main`. `git ls-remote origin HEAD` == `32c1a8d8a76c0588da8f17704df887df88386cb4` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push174.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 193287 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push174.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push174-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push174.log`.
- Scratch `tmp/phase-push174/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push174-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH174-AUDIT.md` (this file)
- `scripts/test-push174.py`
- `logs/phase-push174-seed.log`, `logs/phase-push174.log`, `logs/phase-push174-rerun.log`, `logs/phase-push174-step0.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
