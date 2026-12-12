# PUSH224 — commit+push since PUSH223

## STEP0
- HEAD (expected, actual): `b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at stable freeze):
  - `PUSH223-AUDIT.md` (4713 B, absent vs HEAD)
  - `scripts/test-push223.py` (11019 B, absent vs HEAD)
  - `STATUS130-AUDIT.md` (47962 B, absent vs HEAD)
  - `scripts/test-status130.py` (15988 B, absent vs HEAD)
  - `RELEASE124-AUDIT.md` (28617 B, absent vs HEAD)
  - `scripts/test-release124.py` (15983 B, absent vs HEAD)
  - `HEALTH150-AUDIT.md` (17659 B, absent vs HEAD)
  - `scripts/test-health150.py` (4036 B, absent vs HEAD)
  - `ASSETS137-AUDIT.md` (45194 B, absent vs HEAD)
  - `scripts/test-assets137.py` (31316 B, absent vs HEAD)
  - `TMPIMAGE125-AUDIT.md` (20455 B, absent vs HEAD)
  - `scripts/test-tmpimage125.py` (5341 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen in excluded lanes (poll0 2026-12-12T07:19:51+02:00 `RELEASE140` script, `acpi/HANGSYNTH122-AUDIT.md`+script, `ASSETS161` script, `TMPIMAGE168` audit+script absent, `STATUS133`/`PHONEREADY28` both present; poll1 2026-12-12T07:20:03+02:00 `RELEASE140` script, `acpi/HANGSYNTH122-AUDIT.md`, `ASSETS161` script, `TMPIMAGE168` both appeared, `HANGSYNTH122` script absent; poll2 2026-12-12T07:20:15+02:00 `scripts/test-hangsynth122.py` appeared; poll3 2026-12-12T07:20:33+02:00 identical to poll2), so stable freeze poll3 2026-12-12T07:20:33+02:00 governs (all 12 candidate sizes/hashes unchanged across all polls, 248283 B total). Actual list governs. No ambiguity.
- Total committed blobs 248283 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll3 2026-12-12T07:20:33+02:00), not staged: `STATUS133-AUDIT.md` (45714 B), `scripts/test-status133.py` (17791 B), `RELEASE140-AUDIT.md` (27139 B), `scripts/test-release140.py` (14881 B), `acpi/HANGSYNTH122-AUDIT.md` (91442 B), `scripts/test-hangsynth122.py` (16962 B), `ASSETS161-AUDIT.md` (43624 B), `scripts/test-assets161.py` (5543 B), `TMPIMAGE168-AUDIT.md` (21168 B), `scripts/test-tmpimage168.py` (5086 B), `PHONEREADY28-AUDIT.md` (10186 B), `scripts/test-phoneready28.py` (9386 B) (12 files). Present lane tokens tree-scoped (`STATUS133`, `RELEASE140`, `HANGSYNTH122`, `ASSETS161`, `TMPIMAGE168`, `PHONEREADY28`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, 248283 B).
- Commit: `ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8`
  - Subject: `work: push223 record, status130, release124, health150, assets137, tmpimage125`
  - Parent: `b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f`
  - Diff: exactly 12 files, 248283 B, 2801 insertions, 0 deletions.
- Push: no-force, `b0ba53a..ec580bf main`. `git ls-remote origin HEAD` == `ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push224.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 248283 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push224.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push224-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push224-run1.log`.
- Scratch `tmp/phase-push224/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push224-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH224-AUDIT.md` (this file)
- `scripts/test-push224.py`
- `logs/phase-push224-step0.log`, `logs/phase-push224-seed.log`, `logs/phase-push224-run1.log`, `logs/phase-push224-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
