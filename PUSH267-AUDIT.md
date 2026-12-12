# PUSH267 — commit+push since PUSH266

## STEP0
- HEAD (expected, actual): `8aa079a3f3e44afeeba4351f2322b1c39e68e6ea` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 10 files (10 absent vs HEAD, 0 modified tracked at freeze):
  - `PUSH266-AUDIT.md` (4045 B, absent vs HEAD)
  - `scripts/test-push266.py` (10367 B, absent vs HEAD)
  - `RELEASE167-AUDIT.md` (30526 B, absent vs HEAD)
  - `scripts/test-release167.py` (15962 B, absent vs HEAD)
  - `HEALTH193-AUDIT.md` (26195 B, absent vs HEAD)
  - `scripts/test-health193.py` (6092 B, absent vs HEAD)
  - `ASSETS180-AUDIT.md` (19325 B, absent vs HEAD)
  - `scripts/test-assets180.py` (6037 B, absent vs HEAD)
  - `TMPIMAGE168-AUDIT.md` (21168 B, absent vs HEAD)
  - `scripts/test-tmpimage168.py` (5086 B, absent vs HEAD)
- Candidates checked: 12 expected. `STATUS173-AUDIT.md` / `scripts/test-status173.py` absent on disk at STEP0, therefore not derived. Transient probe seen during 5×12s polls (`PHOTOREC37` script appeared poll2 in excluded lanes); candidates count 10 and total 144803 B stable all polls — 5×12s polls in `logs/phase-push267-probe.log`. Actual list governs. No ambiguity.
- Total committed blobs 144803 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0 freeze (poll5), not staged: `RELEASE193-AUDIT.md`, `scripts/test-release193.py`, `TMPIMAGE226-AUDIT.md`, `scripts/test-tmpimage226.py`, `PHOTOREC37-AUDIT.md`, `scripts/test-photorec37.py` (6 lane files; 3 lanes present at freeze; `STATUS174`, `HANGSYNTH157`, `ASSETS216` absent poll5). Present lane tokens tree-scoped (`RELEASE193`, `TMPIMAGE226`, `PHOTOREC37`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <10 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blob sizes == freeze; no excluded, <1 MiB, 144803 B — `logs/phase-push267-stagecheck.log`).
- Commit: `5f90a4accbfacb0f80ce26c36d89a0763f912228`
  - Subject: `work: push266 record, status173, release167, health193, assets180, tmpimage168`
  - Parent: `8aa079a3f3e44afeeba4351f2322b1c39e68e6ea`
  - Diff: exactly 10 files, 144803 B, 1822 insertions, 0 deletions.
- Push: no-force, `8aa079a..5f90a4a main -> main`. `git ls-remote origin HEAD` == `5f90a4accbfacb0f80ce26c36d89a0763f912228` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push267.py` (stdlib only): whitelist in commit/HEAD tree 10/10, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 144803 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push267.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push267-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push267-run1.log`.
- Scratch `tmp/phase-push267/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push267-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH267-AUDIT.md` (this file)
- `scripts/test-push267.py`
- `logs/phase-push267-probe.log`, `logs/phase-push267-stagecheck.log`, `logs/phase-push267-seed.log`, `logs/phase-push267-run1.log`, `logs/phase-push267-cleanup.log`, `logs/phase-push267-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
