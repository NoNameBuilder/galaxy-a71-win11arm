# PUSH266 — commit+push since PUSH265

## STEP0
- HEAD (expected, actual): `feb60d108e2e7c20cf703b6fd4b6ed97dd92158b` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at freeze):
  - `PUSH265-AUDIT.md` (4258 B, absent vs HEAD)
  - `scripts/test-push265.py` (10617 B, absent vs HEAD)
  - `STATUS172-AUDIT.md` (48164 B, absent vs HEAD)
  - `scripts/test-status172.py` (17425 B, absent vs HEAD)
  - `RELEASE166-AUDIT.md` (30572 B, absent vs HEAD)
  - `scripts/test-release166.py` (15977 B, absent vs HEAD)
  - `HEALTH192-AUDIT.md` (24728 B, absent vs HEAD)
  - `scripts/test-health192.py` (5546 B, absent vs HEAD)
  - `ASSETS179-AUDIT.md` (19017 B, absent vs HEAD)
  - `scripts/test-assets179.py` (6022 B, absent vs HEAD)
  - `TMPIMAGE167-AUDIT.md` (20777 B, absent vs HEAD)
  - `scripts/test-tmpimage167.py` (5094 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen in excluded lanes during probe (`HANGSYNTH156` script age 3s pre-probe, `DEVSESS39-AUDIT.md` appeared poll2); candidates count 12 and total 208197 B stable all polls — 5×12s polls in `logs/phase-push266-probe.log`. Actual list governs. No ambiguity.
- Total committed blobs 208197 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0 freeze (poll5), not staged: `RELEASE192-AUDIT.md`, `scripts/test-release192.py`, `acpi/HANGSYNTH156-AUDIT.md`, `scripts/test-hangsynth156.py`, `DEVSESS39-AUDIT.md` (5 lane files; 3 lanes present at freeze; `STATUS173`, `ASSETS216`, `TMPIMAGE226` absent, `DEVSESS39` script absent poll5). Present lane tokens tree-scoped (`RELEASE192`, `HANGSYNTH156`, `DEVSESS39`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blob sizes == freeze; no excluded, <1 MiB, 208197 B — `logs/phase-push266-stagecheck.log`).
- Commit: `8aa079a3f3e44afeeba4351f2322b1c39e68e6ea`
  - Subject: `work: push265 record, status172, release166, health192, assets179, tmpimage167`
  - Parent: `feb60d108e2e7c20cf703b6fd4b6ed97dd92158b`
  - Diff: exactly 12 files, 208197 B, 2401 insertions, 0 deletions.
- Push: no-force, `feb60d1..8aa079a main -> main`. `git ls-remote origin HEAD` == `8aa079a3f3e44afeeba4351f2322b1c39e68e6ea` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push266.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 208197 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push266.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push266-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push266-run1.log`.
- Scratch `tmp/phase-push266/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push266-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH266-AUDIT.md` (this file)
- `scripts/test-push266.py`
- `logs/phase-push266-probe.log`, `logs/phase-push266-stagecheck.log`, `logs/phase-push266-seed.log`, `logs/phase-push266-run1.log`, `logs/phase-push266-cleanup.log`, `logs/phase-push266-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
