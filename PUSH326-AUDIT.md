# PUSH326 — commit+push since PUSH325

## STEP0
- HEAD (expected, actual): `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD):
  - `PUSH325-AUDIT.md` (5492 B, absent vs HEAD)
  - `scripts/test-push325.py` (11047 B, absent vs HEAD)
  - `STATUS225-AUDIT.md` (60678 B, absent vs HEAD)
  - `scripts/test-status225.py` (16857 B, absent vs HEAD)
  - `RELEASE226-AUDIT.md` (29679 B, absent vs HEAD)
  - `scripts/test-release226.py` (14420 B, absent vs HEAD)
  - `HEALTH252-AUDIT.md` (15665 B, absent vs HEAD)
  - `scripts/test-health252.py` (4628 B, absent vs HEAD)
  - `ASSETS239-AUDIT.md` (36993 B, absent vs HEAD)
  - `scripts/test-assets239.py` (25244 B, absent vs HEAD)
  - `TMPIMAGE227-AUDIT.md` (20699 B, absent vs HEAD)
  - `scripts/test-tmpimage227.py` (4039 B, absent vs HEAD)
- Candidates checked: 12 expected, 12 derived. Transient probe seen: `RELEASE283-AUDIT.md` changed 31855 B -> 31837 B between early probes, `scripts/test-release283.py` absent -> 15165 B and `TMPIMAGE323-AUDIT.md` absent -> 12195 B appeared during polling; polled ≤5×12 s (candidate hashes/sizes identical across POLL1-POLL2, HEAD unchanged; stable at POLL2), then re-derived (`logs/phase-push326-step0.log`, `logs/phase-push326-poll.log`). Candidates stable after poll; disk==staged sha256 all 12 at freeze (`logs/phase-push326-stagecheck.log`). Actual list governs; no ambiguity.
- Total committed blobs 245441 B < 1 MiB.

## Exclusions (re-derived STEP0 actual)
- Present on disk at re-derived STEP0, not staged: `STATUS226-AUDIT.md`, `scripts/test-status226.py`, `RELEASE283-AUDIT.md`, `scripts/test-release283.py`, `acpi/HANGSYNTH214-AUDIT.md`, `scripts/test-hangsynth214.py`, `ASSETS304-AUDIT.md`, `scripts/test-assets304.py`, `TMPIMAGE323-AUDIT.md` (`scripts/test-tmpimage323.py` absent at STEP0; `FUZZ2-AUDIT.md` and `scripts/test-fuzz2.py` absent at STEP0) (9 lane files; 5 lanes present at re-derived STEP0). Present lane tokens tree-scoped (`STATUS226`, `RELEASE283`, `HANGSYNTH214`, `ASSETS304`, `TMPIMAGE323`). All 6 hard lanes diff-scoped (incl. `FUZZ2`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (set verified before commit; staged blob sizes+sha256 == disk, no excluded, <1 MiB, 245441 B; `logs/phase-push326-stagecheck.log`).
- Commit: `9edaaec91712d04cab09b27cff78703a10d0553f`
  - Subject: `work: push325 record, status225, release226, health252, assets239, tmpimage227`
  - Parent: `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2`
  - Diff: exactly 12 files, 245441 B, 2295 insertions.
- Push: no-force, `a0f01ec..9edaaec main -> main`. `git ls-remote origin HEAD` == `9edaaec91712d04cab09b27cff78703a10d0553f` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `6d9324b99e205fc409ffd11a3069036d73afcfbfae326755e674e4143f57c057` (FUZZFIX1 pin, committed at PUSH325; live STEP0 HEAD sha matched)
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push326.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 245441 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push326.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push326-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push326-harness.log`.
- Scratch `tmp/phase-push326/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push326-cleanup.log`, `logs/phase-push326-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH326-AUDIT.md` (this file)
- `scripts/test-push326.py`
- `logs/phase-push326-step0.log`, `logs/phase-push326-poll.log`, `logs/phase-push326-stagecheck.log`, `logs/phase-push326-commit.log`, `logs/phase-push326-push.log`, `logs/phase-push326-seed.log`, `logs/phase-push326-harness.log`, `logs/phase-push326-cleanup.log`, `logs/phase-push326-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
