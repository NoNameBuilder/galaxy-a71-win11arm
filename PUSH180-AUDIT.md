# PUSH180 — commit+push since PUSH179

## STEP0
- HEAD (expected, actual): `8f8701d67909d456afa73c868cc72b939420fab1` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at stable freeze):
  - `PUSH179-AUDIT.md` (3814 B, absent vs HEAD)
  - `scripts/test-push179.py` (9964 B, absent vs HEAD)
  - `STATUS86-AUDIT.md` (51082 B, absent vs HEAD)
  - `scripts/test-status86.py` (18376 B, absent vs HEAD)
  - `RELEASE80-AUDIT.md` (28846 B, absent vs HEAD)
  - `scripts/test-release80.py` (15472 B, absent vs HEAD)
  - `HEALTH106-AUDIT.md` (15455 B, absent vs HEAD)
  - `scripts/test-health106.py` (3098 B, absent vs HEAD)
  - `ASSETS93-AUDIT.md` (19038 B, absent vs HEAD)
  - `scripts/test-assets93.py` (12956 B, absent vs HEAD)
  - `TMPIMAGE81-AUDIT.md` (18887 B, absent vs HEAD)
  - `scripts/test-tmpimage81.py` (4541 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen: `RELEASE80-AUDIT.md` 28845->28846 B between first probe and re-derive (total 201528->201529 B); polled ≤5×12s, stable at poll1 (12s, sizes/hashes unchanged), so stable list governs. Actual list governs. No ambiguity.
- Total committed blobs 201529 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze, not staged: `PHOTOREC13-AUDIT.md`, `TMPIMAGE98-AUDIT.md`, `scripts/test-tmpimage98.py`, `acpi/HANGSYNTH77-AUDIT.md`, `scripts/test-hangsynth77.py`, `ASSERTSCANFIX-AUDIT.md`, `scripts/test-assertscan.py`. Absent at STEP0 probe: `STATUS87`, `RELEASE81`, `ASSETS99` lane files. All excluded lane tokens (`STATUS87`, `RELEASE81`, `HANGSYNTH77`, `ASSETS99`, `TMPIMAGE98`, `PHOTOREC13`) token-checked in tree/diff as scoped. Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, staged blobs == disk at freeze).
- Commit: `8f7c5182865b59b64c8642c014e6b6817e86bc23`
  - Subject: `work: push179 record, status86, release80, health106, assets93, tmpimage81`
  - Parent: `8f8701d67909d456afa73c868cc72b939420fab1`
  - Diff: exactly 12 files, 201529 B, 2638 insertions, 0 deletions.
- Push: no-force, `8f8701d..8f7c518 main -> main`. `git ls-remote origin HEAD` == `8f7c5182865b59b64c8642c014e6b6817e86bc23` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push180.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 201529 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push180.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push180-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push180.log`.
- Scratch `tmp/phase-push180/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push180-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH180-AUDIT.md` (this file)
- `scripts/test-push180.py`
- `logs/phase-push180-seed.log`, `logs/phase-push180.log`, `logs/phase-push180-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
