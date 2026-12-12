# PUSH294 — commit+push since PUSH293

## STEP0
- HEAD (expected, actual): `052739acc5e0033be362b0cd9f55ceedf240a307` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD):
  - `PUSH293-AUDIT.md` (4786 B, absent vs HEAD)
  - `scripts/test-push293.py` (10866 B, absent vs HEAD)
  - `STATUS195-AUDIT.md` (60133 B, absent vs HEAD)
  - `scripts/test-status195.py` (17174 B, absent vs HEAD)
  - `RELEASE194-AUDIT.md` (30265 B, absent vs HEAD)
  - `scripts/test-release194.py` (15843 B, absent vs HEAD)
  - `HEALTH220-AUDIT.md` (21810 B, absent vs HEAD)
  - `scripts/test-health220.py` (4275 B, absent vs HEAD)
  - `ASSETS207-AUDIT.md` (30336 B, absent vs HEAD)
  - `scripts/test-assets207.py` (11905 B, absent vs HEAD)
  - `TMPIMAGE195-AUDIT.md` (21608 B, absent vs HEAD)
  - `scripts/test-tmpimage195.py` (5096 B, absent vs HEAD)
- Candidates checked: 12 expected candidates, 12 derived. Transient probe seen: first probe `TMPIMAGE266-AUDIT.md` absent in info check, present in subsequent glob same run (`scripts/test-tmpimage266.py`, `STATUS196-*`, `HANGSYNTH181-*`, `STOCKREADY50-*` absent then); poll0 `scripts/test-tmpimage266.py` appeared (4024 B), `STOCKREADY50-AUDIT.md` appeared (10859 B); poll1 `STATUS196-AUDIT.md` appeared (61145 B); poll2 `acpi/HANGSYNTH181-AUDIT.md` appeared (48970 B); poll3 `scripts/test-status196.py` appeared (18151 B), `scripts/test-hangsynth181.py` appeared (12818 B); poll4 `STATUS196-AUDIT.md` changed 61145→61286; 12 candidates stable size+sha probe0+polls0-4+final; polled 5 polls 12s apart (≤5×12s stability); re-derived final list governs (`logs/phase-push294-probe.log`); stagecheck disk==staged==probe. Actual list governs; no ambiguity at freeze/stagecheck.
- Total committed blobs 234097 B < 1 MiB.

## Exclusions (STEP0 final actual)
- Present on disk at STEP0 final, not staged: `STATUS196-AUDIT.md`, `scripts/test-status196.py`, `RELEASE228-AUDIT.md`, `scripts/test-release228.py`, `acpi/HANGSYNTH181-AUDIT.md`, `scripts/test-hangsynth181.py`, `ASSETS254-AUDIT.md`, `scripts/test-assets254.py`, `TMPIMAGE266-AUDIT.md`, `scripts/test-tmpimage266.py`, `STOCKREADY50-AUDIT.md`, `scripts/test-stockready50.py` (12 lane files; 6 lanes present at STEP0 final). Present lane tokens tree-scoped (`STATUS196`, `RELEASE228`, `HANGSYNTH181`, `ASSETS254`, `TMPIMAGE266`, `STOCKREADY50`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blob sizes == probe, disk==staged, no excluded, <1 MiB, 234097 B; `logs/phase-push294-stagecheck.log`).
- Commit: `83b26d76eb5294a1666d985582b7bcd3c1f9f8b2`
  - Subject: `work: push293 record, status195, release194, health220, assets207, tmpimage195`
  - Parent: `052739acc5e0033be362b0cd9f55ceedf240a307`
  - Diff: exactly 12 files, 234097 B, 2380 insertions.
- Push: no-force, `052739a..83b26d7 main -> main`. `git ls-remote origin HEAD` == `83b26d76eb5294a1666d985582b7bcd3c1f9f8b2` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push294.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 234097 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push294.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push294-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push294-harness.log`.
- Scratch `tmp/phase-push294/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push294-cleanup.log`, `logs/phase-push294-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH294-AUDIT.md` (this file)
- `scripts/test-push294.py`
- `logs/phase-push294-probe.log`, `logs/phase-push294-stagecheck.log`, `logs/phase-push294-seed.log`, `logs/phase-push294-harness.log`, `logs/phase-push294-cleanup.log`, `logs/phase-push294-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
