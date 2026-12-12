# PUSH225 — commit+push since PUSH224

## STEP0
- HEAD (expected, actual): `ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at stable freeze):
  - `PUSH224-AUDIT.md` (4574 B, absent vs HEAD)
  - `scripts/test-push224.py` (10658 B, absent vs HEAD)
  - `STATUS131-AUDIT.md` (48587 B, absent vs HEAD)
  - `scripts/test-status131.py` (16610 B, absent vs HEAD)
  - `RELEASE125-AUDIT.md` (28731 B, absent vs HEAD)
  - `scripts/test-release125.py` (14730 B, absent vs HEAD)
  - `HEALTH151-AUDIT.md` (18143 B, absent vs HEAD)
  - `scripts/test-health151.py` (4323 B, absent vs HEAD)
  - `ASSETS138-AUDIT.md` (46511 B, absent vs HEAD)
  - `scripts/test-assets138.py` (32098 B, absent vs HEAD)
  - `TMPIMAGE126-AUDIT.md` (20616 B, absent vs HEAD)
  - `scripts/test-tmpimage126.py` (5772 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen in excluded lanes (poll0 2026-12-12T07:22:07+02:00 `STATUS134` both present, `STOCKSESS29` script absent, `HANGSYNTH123` both absent; poll1 2026-12-12T07:22:19+02:00 `STATUS134` audit grew to 47933 B, `STOCKSESS29` script appeared; poll2 2026-12-12T07:22:31+02:00 identical to poll1), so stable freeze poll2 2026-12-12T07:22:31+02:00 governs (all 12 candidate sizes/hashes unchanged across all polls, 251353 B total). Actual list governs. No ambiguity.
- Total committed blobs 251353 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll2 2026-12-12T07:22:31+02:00), not staged: `STATUS134-AUDIT.md` (47933 B), `scripts/test-status134.py` (17810 B), `RELEASE141-AUDIT.md` (27254 B), `scripts/test-release141.py` (14973 B), `ASSETS162-AUDIT.md` (44835 B), `scripts/test-assets162.py` (6120 B), `TMPIMAGE169-AUDIT.md` (21408 B), `scripts/test-tmpimage169.py` (5136 B), `STOCKSESS29-AUDIT.md` (14054 B), `scripts/test-stocksess29.py` (10198 B) (10 files). Present lane tokens tree-scoped (`STATUS134`, `RELEASE141`, `ASSETS162`, `TMPIMAGE169`, `STOCKSESS29`). `HANGSYNTH123` both absent at freeze, diff-scoped only. Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, 251353 B).
- Commit: `74dc6b17baab25dfb168ef098eaaa00c2b8c5807`
  - Subject: `work: push224 record, status131, release125, health151, assets138, tmpimage126`
  - Parent: `ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8`
  - Diff: exactly 12 files, 251353 B, 2828 insertions, 0 deletions.
- Push: no-force, `ec580bf..74dc6b1 main`. `git ls-remote origin HEAD` == `74dc6b17baab25dfb168ef098eaaa00c2b8c5807` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push225.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 251353 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push225.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push225-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push225-run1.log`.
- Scratch `tmp/phase-push225/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push225-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH225-AUDIT.md` (this file)
- `scripts/test-push225.py`
- `logs/phase-push225-step0.log`, `logs/phase-push225-seed.log`, `logs/phase-push225-run1.log`, `logs/phase-push225-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
