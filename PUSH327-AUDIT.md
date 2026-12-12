# PUSH327 — commit+push since PUSH326

## STEP0
- HEAD (expected, actual): `9edaaec91712d04cab09b27cff78703a10d0553f` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD):
  - `PUSH326-AUDIT.md` (4706 B, absent vs HEAD)
  - `scripts/test-push326.py` (10626 B, absent vs HEAD)
  - `STATUS226-AUDIT.md` (61186 B, absent vs HEAD)
  - `scripts/test-status226.py` (16654 B, absent vs HEAD)
  - `RELEASE227-AUDIT.md` (29531 B, absent vs HEAD)
  - `scripts/test-release227.py` (14404 B, absent vs HEAD)
  - `HEALTH253-AUDIT.md` (15329 B, absent vs HEAD)
  - `scripts/test-health253.py` (4522 B, absent vs HEAD)
  - `ASSETS240-AUDIT.md` (37850 B, absent vs HEAD)
  - `scripts/test-assets240.py` (25790 B, absent vs HEAD)
  - `TMPIMAGE228-AUDIT.md` (20570 B, absent vs HEAD)
  - `scripts/test-tmpimage228.py` (3973 B, absent vs HEAD)
- Candidates checked: 12 expected, 12 derived. Transient probe seen: `scripts/test-status227.py` present while `STATUS227-AUDIT.md` absent at first probe; `STATUS227-AUDIT.md`, `RELEASE284` both files and `ASSETS305` both files appeared after first probe; `acpi/HANGSYNTH215-AUDIT.md` changed 79175 B -> 78958 B, `TMPIMAGE324` both files and `scripts/test-hangsynth215.py` appeared during polling; polled 5×12 s (candidate sizes/hashes identical across all polls, HEAD unchanged), then re-derived (`logs/phase-push327-step0.log`, `logs/phase-push327-poll.log`). Candidates stable after poll; disk==staged sha256 all 12 at freeze (`logs/phase-push327-stagecheck.log`). Actual list governs; no ambiguity.
- Total committed blobs 245141 B < 1 MiB.

## Exclusions (re-derived STEP0 actual)
- Present on disk at re-derived STEP0, not staged: `STATUS227-AUDIT.md`, `scripts/test-status227.py`, `RELEASE284-AUDIT.md`, `scripts/test-release284.py`, `acpi/HANGSYNTH215-AUDIT.md`, `scripts/test-hangsynth215.py`, `ASSETS305-AUDIT.md`, `scripts/test-assets305.py`, `TMPIMAGE324-AUDIT.md`, `scripts/test-tmpimage324.py` (`FUZZ2-AUDIT.md` and `scripts/test-fuzz2.py` absent at STEP0) (10 lane files; 5 lanes present at re-derived STEP0). Present lane tokens tree-scoped (`STATUS227`, `RELEASE284`, `HANGSYNTH215`, `ASSETS305`, `TMPIMAGE324`). All 6 hard lanes diff-scoped (incl. `FUZZ2`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (set verified before commit; staged blob sizes+sha256 == disk, no excluded, <1 MiB, 245141 B; `logs/phase-push327-stagecheck.log`).
- Commit: `ad03f8f35512296ef8025c33f94076ca59ab743a`
  - Subject: `work: push326 record, status226, release227, health253, assets240, tmpimage228`
  - Parent: `9edaaec91712d04cab09b27cff78703a10d0553f`
  - Diff: exactly 12 files, 245141 B, 2287 insertions.
- Push: no-force, `9edaaec..ad03f8f main -> main`. `git ls-remote origin HEAD` == `ad03f8f35512296ef8025c33f94076ca59ab743a` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `6d9324b99e205fc409ffd11a3069036d73afcfbfae326755e674e4143f57c057` (FUZZFIX1 pin, committed at PUSH325; live STEP0 HEAD sha matched)
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push327.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 245141 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push327.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push327-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push327-harness.log`.
- Scratch `tmp/phase-push327/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push327-cleanup.log`, `logs/phase-push327-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH327-AUDIT.md` (this file)
- `scripts/test-push327.py`
- `logs/phase-push327-step0.log`, `logs/phase-push327-poll.log`, `logs/phase-push327-stagecheck.log`, `logs/phase-push327-commit.log`, `logs/phase-push327-push.log`, `logs/phase-push327-seed.log`, `logs/phase-push327-harness.log`, `logs/phase-push327-cleanup.log`, `logs/phase-push327-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
