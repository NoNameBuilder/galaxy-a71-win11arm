# PUSH175 — commit+push since PUSH174

## STEP0
- HEAD (expected, actual): `32c1a8d8a76c0588da8f17704df887df88386cb4` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at stable freeze):
  - `PUSH174-AUDIT.md` (4040 B, absent vs HEAD)
  - `scripts/test-push174.py` (9894 B, absent vs HEAD)
  - `STATUS81-AUDIT.md` (43854 B, absent vs HEAD)
  - `scripts/test-status81.py` (14020 B, absent vs HEAD)
  - `RELEASE74-AUDIT.md` (28087 B, absent vs HEAD)
  - `scripts/test-release74.py` (15983 B, absent vs HEAD)
  - `HEALTH101-AUDIT.md` (15722 B, absent vs HEAD)
  - `scripts/test-health101.py` (2841 B, absent vs HEAD)
  - `ASSETS88-AUDIT.md` (21616 B, absent vs HEAD)
  - `scripts/test-assets88.py` (13098 B, absent vs HEAD)
  - `TMPIMAGE76-AUDIT.md` (19839 B, absent vs HEAD)
  - `scripts/test-tmpimage76.py` (5044 B, absent vs HEAD)
- Candidates checked: 12 expected. Initial probe 8 present (STATUS81/RELEASE74 absent); 5×12s poll showed transient concurrent delivery (RELEASE74/STATUS81 arriving, STATUS81 mid-write, test-status81.py arriving last). Subsequent stability re-derive showed all 12 sizes/mtimes unchanged (≥4×12s, total 194038 B) before staging, so re-derived stable list governs. Actual list governs. No remaining ambiguity.
- Total committed blobs 194038 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0, not staged: `RELEASE75-AUDIT.md` (28144 B), `scripts/test-release75.py` (15948 B), `acpi/HANGSYNTH73-AUDIT.md` (48800 B), `scripts/test-hangsynth73.py` (16701 B), `ASSETS92-AUDIT.md` (17905 B), `scripts/test-assets92.py` (12259 B), `TMPIMAGE89-AUDIT.md` (18923 B), `scripts/test-tmpimage89.py` (4718 B), `STOCKREADY12-AUDIT.md` (8274 B), `scripts/test-stockready12.py` (8734 B). `STATUS82` lane files absent on disk at STEP0 (checked audit/script patterns, case-insensitive). All excluded lane tokens (`STATUS82`, `RELEASE75`, `HANGSYNTH73`, `ASSETS92`, `TMPIMAGE89`, `STOCKREADY12`) token-checked in tree/diff as scoped.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, no unstaged whitelist changes).
- Commit: `ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a`
  - Subject: `work: push174 record, status81, release74, health101, assets88, tmpimage76`
  - Parent: `32c1a8d8a76c0588da8f17704df887df88386cb4`
  - Diff: exactly 12 files, 194038 B, 2630 insertions, 0 deletions.
- Push: no-force, `32c1a8d..ee07a9b main -> main`. `git ls-remote origin HEAD` == `ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push175.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 194038 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push175.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push175-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push175.log`.
- Scratch `tmp/phase-push175/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push175-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH175-AUDIT.md` (this file)
- `scripts/test-push175.py`
- `logs/phase-push175-seed.log`, `logs/phase-push175.log`, `logs/phase-push175-rerun.log`, `logs/phase-push175-step0.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
