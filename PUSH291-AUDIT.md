# PUSH291 — commit+push since PUSH290

## STEP0
- HEAD (expected, actual): `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD):
  - `PUSH290-AUDIT.md` (4365 B, absent vs HEAD)
  - `scripts/test-push290.py` (10553 B, absent vs HEAD)
  - `STATUS192-AUDIT.md` (58058 B, absent vs HEAD)
  - `scripts/test-status192.py` (17479 B, absent vs HEAD)
  - `RELEASE191-AUDIT.md` (30079 B, absent vs HEAD)
  - `scripts/test-release191.py` (15818 B, absent vs HEAD)
  - `HEALTH217-AUDIT.md` (21193 B, absent vs HEAD)
  - `scripts/test-health217.py` (4357 B, absent vs HEAD)
  - `ASSETS204-AUDIT.md` (26848 B, absent vs HEAD)
  - `scripts/test-assets204.py` (10327 B, absent vs HEAD)
  - `TMPIMAGE192-AUDIT.md` (21565 B, absent vs HEAD)
  - `scripts/test-tmpimage192.py` (4962 B, absent vs HEAD)
- Candidates checked: 12 expected candidates, 12 derived. Transient probe seen: `ASSETS250-AUDIT.md` and `scripts/test-assets250.py` absent at poll0, present poll1 onward (`scripts/test-assets250.py` size changed poll4); `STATUS193-AUDIT.md` absent polls0-3, present poll4, `scripts/test-status193.py` absent polls0-4/freeze; 12 candidates stable size+sha all polls0-4; polled 5×12s stability; re-derived final list governs (`logs/phase-push291-poll.log`); stagecheck disk==staged==probe. Actual list governs; no ambiguity at freeze/stagecheck.
- Total committed blobs 225604 B < 1 MiB.

## Exclusions (STEP0 final actual)
- Present on disk at STEP0 final, not staged: `STATUS193-AUDIT.md`, `RELEASE222-AUDIT.md`, `scripts/test-release222.py`, `acpi/HANGSYNTH178-AUDIT.md`, `scripts/test-hangsynth178.py`, `ASSETS250-AUDIT.md`, `scripts/test-assets250.py`, `TMPIMAGE260-AUDIT.md`, `scripts/test-tmpimage260.py`, `PHOTOREC44-AUDIT.md`, `scripts/test-photorec44.py` (11 lane files; 6 lanes present at STEP0 final; `scripts/test-status193.py` absent at STEP0 final). Present lane tokens tree-scoped (`STATUS193`, `RELEASE222`, `HANGSYNTH178`, `ASSETS250`, `TMPIMAGE260`, `PHOTOREC44`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blob sizes == probe, disk==staged, no excluded, <1 MiB, 225604 B).
- Commit: `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5`
  - Subject: `work: push290 record, status192, release191, health217, assets204, tmpimage192`
  - Parent: `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c`
  - Diff: exactly 12 files, 225604 B, 2337 insertions.
- Push: no-force, `c4c2eed..1e2bc1a main -> main`. `git ls-remote origin HEAD` == `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push291.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 225604 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push291.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push291-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push291-harness.log`.
- Scratch `tmp/phase-push291/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push291-cleanup.log`, `logs/phase-push291-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH291-AUDIT.md` (this file)
- `scripts/test-push291.py`
- `logs/phase-push291-poll.log`, `logs/phase-push291-seed.log`, `logs/phase-push291-harness.log`, `logs/phase-push291-cleanup.log`, `logs/phase-push291-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
