# PUSH321 — commit+push since PUSH320

## STEP0
- HEAD (expected, actual): `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD):
  - `PUSH320-AUDIT.md` (4569 B, absent vs HEAD)
  - `scripts/test-push320.py` (10589 B, absent vs HEAD)
  - `STATUS220-AUDIT.md` (62847 B, absent vs HEAD)
  - `scripts/test-status220.py` (19236 B, absent vs HEAD)
  - `RELEASE221-AUDIT.md` (29653 B, absent vs HEAD)
  - `scripts/test-release221.py` (14613 B, absent vs HEAD)
  - `HEALTH247-AUDIT.md` (15673 B, absent vs HEAD)
  - `scripts/test-health247.py` (4670 B, absent vs HEAD)
  - `ASSETS234-AUDIT.md` (37470 B, absent vs HEAD)
  - `scripts/test-assets234.py` (20228 B, absent vs HEAD)
  - `TMPIMAGE222-AUDIT.md` (20450 B, absent vs HEAD)
  - `scripts/test-tmpimage222.py` (4098 B, absent vs HEAD)
- Candidates checked: 12 expected, 12 derived. Transient probe seen: `STATUS220-AUDIT.md` absent probe0, present 62537 B later probe, then 62847 B; `scripts/test-status220.py` missing probe0, present 19236 B probe1; polled 5×12s stability (`logs/phase-push321-transient-poll.log`, probe0..probe5), candidates stable probes 2-5, re-derived 12/12 (disk==staged sha256 all 12 at freeze; `logs/phase-push321-stagecheck.log`). Actual list governs; no ambiguity at freeze/stagecheck.
- Total committed blobs 244096 B < 1 MiB.

## Exclusions (re-derived STEP0 actual)
- Present on disk at re-derived STEP0, not staged: `RELEASE274-AUDIT.md`, `scripts/test-release274.py`, `acpi/HANGSYNTH208-AUDIT.md`, `scripts/test-hangsynth208.py`, `ASSETS295-AUDIT.md`, `scripts/test-assets295.py`, `TMPIMAGE312-AUDIT.md`, `scripts/test-tmpimage312.py`, `STOCKSESS58-AUDIT.md`, `scripts/test-stocksess58.py` (10 lane files; 5 lanes present at re-derived STEP0). Present lane tokens tree-scoped (`RELEASE274`, `HANGSYNTH208`, `ASSETS295`, `TMPIMAGE312`, `STOCKSESS58`). `STATUS220` is a derived whitelist candidate (absent pair vs parent HEAD), so not tree/diff-excluded. Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (set verified before commit; staged blob sizes+sha256 == disk, no excluded, <1 MiB, 244096 B; `logs/phase-push321-stagecheck.log`).
- Commit: `2093a462536e7c0b38b2ed21b71738c9fe4962f7`
  - Subject: `work: push320 record, status220, release221, health247, assets234, tmpimage222`
  - Parent: `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096`
  - Diff: exactly 12 files, 244096 B, 2306 insertions, 0 deletions.
- Push: no-force, `f48f69e..2093a46 main -> main`. `git ls-remote origin HEAD` == `2093a462536e7c0b38b2ed21b71738c9fe4962f7` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push321.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 244096 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push321.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push321-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push321-harness.log`.
- Scratch `tmp/phase-push321/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push321-cleanup.log`, `logs/phase-push321-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH321-AUDIT.md` (this file)
- `scripts/test-push321.py`
- `logs/phase-push321-transient-poll.log`, `logs/phase-push321-stagecheck.log`, `logs/phase-push321-commit.log`, `logs/phase-push321-push.log`, `logs/phase-push321-seed.log`, `logs/phase-push321-harness.log`, `logs/phase-push321-cleanup.log`, `logs/phase-push321-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
