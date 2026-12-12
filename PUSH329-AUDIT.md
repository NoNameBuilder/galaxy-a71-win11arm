# PUSH329 — commit+push since PUSH328

## STEP0
- HEAD (expected, actual): `5f56509ad26b4b964b2c033275e7c6a5131a844e` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD):
  - `PUSH328-AUDIT.md` (3892 B, absent vs HEAD)
  - `scripts/test-push328.py` (10254 B, absent vs HEAD)
  - `STATUS228-AUDIT.md` (65312 B, absent vs HEAD)
  - `scripts/test-status228.py` (16970 B, absent vs HEAD)
  - `RELEASE229-AUDIT.md` (29352 B, absent vs HEAD)
  - `scripts/test-release229.py` (14395 B, absent vs HEAD)
  - `HEALTH255-AUDIT.md` (15427 B, absent vs HEAD)
  - `scripts/test-health255.py` (4706 B, absent vs HEAD)
  - `ASSETS242-AUDIT.md` (38183 B, absent vs HEAD)
  - `scripts/test-assets242.py` (26860 B, absent vs HEAD)
  - `TMPIMAGE230-AUDIT.md` (21670 B, absent vs HEAD)
  - `scripts/test-tmpimage230.py` (4143 B, absent vs HEAD)
- Candidates checked: 12 expected, 12 derived. Transient probe seen (excluded lanes materialising between first probes: `scripts/test-release286.py`, `scripts/test-fuzz2.py`, `ASSETS307-*`, `TMPIMAGE326-*` appeared, `FUZZ2-AUDIT.md` grew); polled ≤5×12s (poll0–poll5). Candidates stable on every poll; excluded lanes settled by poll2 and stable through poll5. Re-derived list above governs; no ambiguity after polling. Actual list governs.
- Total committed blobs 251164 B < 1 MiB.

## Exclusions (final STEP0 actual, after polling)
- Present on disk at final STEP0, not staged: `RELEASE286-AUDIT.md`, `scripts/test-release286.py`, `ASSETS307-AUDIT.md`, `scripts/test-assets307.py`, `TMPIMAGE326-AUDIT.md`, `scripts/test-tmpimage326.py`, `FUZZ2-AUDIT.md`, `scripts/test-fuzz2.py` (`acpi/HANGSYNTH216-AUDIT.md` and `scripts/test-hangsynth216.py` absent at final STEP0; no HANGSYNTH216 lane file outside logs/) (8 lane files; 4 lanes present at final STEP0). Present lane tokens tree-scoped (`RELEASE286`, `ASSETS307`, `TMPIMAGE326`, `FUZZ2`). Other hard lanes diff-scoped (`HANGSYNTH216`). `STATUS228` is a whitelist lane in this push (candidate + commit subject), so its token is diff-included by design and exempt from exclusion tokens; actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (set verified before commit; no excluded, <1 MiB, 251164 B).
- Commit: `b66290756450194eda76a20b304e438bd7e4caad`
  - Subject: `work: push328 record, status228, release229, health255, assets242, tmpimage230`
  - Parent: `5f56509ad26b4b964b2c033275e7c6a5131a844e`
  - Diff: exactly 12 files, 251164 B, 2333 insertions.
- Push: no-force, `5f56509..b662907 main -> main`. `git ls-remote origin HEAD` == `b66290756450194eda76a20b304e438bd7e4caad` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `6d9324b99e205fc409ffd11a3069036d73afcfbfae326755e674e4143f57c057`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push329.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, excluded lanes + ASSERTSCAN/HOLDs in diff; `STATUS228` whitelist-in-diff by design), blobs ≤1 MiB total 251164 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push329.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push329-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push329-pass.log`.
- Scratch `tmp/phase-push329/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push329-cleanup.log`, `logs/phase-push329-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH329-AUDIT.md` (this file)
- `scripts/test-push329.py`
- `logs/phase-push329-seed.log`, `logs/phase-push329-pass.log`, `logs/phase-push329-cleanup.log`, `logs/phase-push329-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
