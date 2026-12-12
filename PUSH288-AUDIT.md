# PUSH288 — commit+push since PUSH287

## STEP0
- HEAD (expected, actual): `02b8b911b30f575552769d24127ce2cc0b00c618` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 11 files (11 absent vs HEAD):
  - `PUSH287-AUDIT.md` (4596 B, absent vs HEAD)
  - `scripts/test-push287.py` (10662 B, absent vs HEAD)
  - `STATUS190-AUDIT.md` (52859 B, absent vs HEAD)
  - `RELEASE188-AUDIT.md` (30592 B, absent vs HEAD)
  - `scripts/test-release188.py` (16031 B, absent vs HEAD)
  - `HEALTH214-AUDIT.md` (21114 B, absent vs HEAD)
  - `scripts/test-health214.py` (4476 B, absent vs HEAD)
  - `ASSETS201-AUDIT.md` (26163 B, absent vs HEAD)
  - `scripts/test-assets201.py` (10093 B, absent vs HEAD)
  - `TMPIMAGE189-AUDIT.md` (20744 B, absent vs HEAD)
  - `scripts/test-tmpimage189.py` (4615 B, absent vs HEAD)
- Candidates checked: 12 expected candidates, 11 derived (`scripts/test-status190.py` absent at STEP0 final, not included). Transient probe seen: `STATUS190-AUDIT.md` absent polls1-4, appeared poll5 (52859 B, stable freeze1-2), `scripts/test-status190.py` absent polls1-5+freeze1-2; `ASSETS244` appeared poll2, `acpi/HANGSYNTH176-AUDIT.md` poll3, `scripts/test-hangsynth176.py` poll4, `scripts/test-tmpimage255.py` poll2; other 10 candidates stable all polls; polled 5×12s + freeze1-2 stability checks; re-derived final list governs (`logs/phase-push288-poll.log`); stagecheck disk==staged==probe. Actual list governs; no ambiguity at freeze/stagecheck.
- Total committed blobs 201945 B < 1 MiB.

## Exclusions (STEP0 final actual)
- Present on disk at STEP0 final, not staged: `RELEASE217-AUDIT.md`, `scripts/test-release217.py`, `acpi/HANGSYNTH176-AUDIT.md`, `scripts/test-hangsynth176.py`, `ASSETS244-AUDIT.md`, `scripts/test-assets244.py`, `TMPIMAGE255-AUDIT.md`, `scripts/test-tmpimage255.py`, `DEVSESS45-AUDIT.md`, `scripts/test-devsess45.py` (10 lane files; 5 lanes present at STEP0 final; STATUS191 absent at STEP0 final, `scripts/test-status190.py` absent at STEP0 final). Present lane tokens tree-scoped (`RELEASE217`, `HANGSYNTH176`, `ASSETS244`, `TMPIMAGE255`, `DEVSESS45`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <11 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blob sizes == probe, disk==staged, no excluded, <1 MiB, 201945 B).
- Commit: `90108f5aabf8acbd276bb27956e3c9510a58f085`
  - Subject: `work: push287 record, status190, release188, health214, assets201, tmpimage189`
  - Parent: `02b8b911b30f575552769d24127ce2cc0b00c618`
  - Diff: exactly 11 files, 201945 B, 2132 insertions.
- Push: no-force, `02b8b91..90108f5 main -> main`. `git ls-remote origin HEAD` == `90108f5aabf8acbd276bb27956e3c9510a58f085` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push288.py` (stdlib only): whitelist in commit/HEAD tree 11/11, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 201945 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push288.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push288-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push288-harness.log`.
- Scratch `tmp/phase-push288/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push288-cleanup.log`, `logs/phase-push288-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH288-AUDIT.md` (this file)
- `scripts/test-push288.py`
- `logs/phase-push288-poll.log`, `logs/phase-push288-seed.log`, `logs/phase-push288-harness.log`, `logs/phase-push288-cleanup.log`, `logs/phase-push288-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
