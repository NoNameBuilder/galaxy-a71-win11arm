# PUSH237 — commit+push since PUSH236

## STEP0
- HEAD (expected, actual): `9f6aa7f446d6d734eb48143b6feb99d0d99c5a52` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at freeze):
  - `PUSH236-AUDIT.md` (4372 B, absent vs HEAD)
  - `scripts/test-push236.py` (10790 B, absent vs HEAD)
  - `STATUS143-AUDIT.md` (51092 B, absent vs HEAD)
  - `scripts/test-status143.py` (16615 B, absent vs HEAD)
  - `RELEASE137-AUDIT.md` (27027 B, absent vs HEAD)
  - `scripts/test-release137.py` (14900 B, absent vs HEAD)
  - `HEALTH163-AUDIT.md` (21359 B, absent vs HEAD)
  - `scripts/test-health163.py` (5540 B, absent vs HEAD)
  - `ASSETS150-AUDIT.md` (48653 B, absent vs HEAD)
  - `scripts/test-assets150.py` (37723 B, absent vs HEAD)
  - `TMPIMAGE138-AUDIT.md` (19954 B, absent vs HEAD)
  - `scripts/test-tmpimage138.py` (5206 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen in excluded lanes (poll0 `HANGSYNTH131`/`TMPIMAGE185`/`PHOTOREC29` pairs present (6 files), `STATUS144`/`RELEASE155`/`ASSETS178` absent; poll1 +`ASSETS178-AUDIT.md`; poll2 +`RELEASE155-AUDIT.md`, +`scripts/test-assets178.py`; poll3 +`STATUS144` pair, +`scripts/test-release155.py`, `RELEASE155-AUDIT.md` 29002→29316 B; poll4 `RELEASE155` pair hashes changed (sizes same); polls ×12s, ≤5 authorized, exhausted), so freeze poll4 governs (all 12 candidate sizes/hashes identical poll0–poll4, 263231 B total). Actual list governs. No ambiguity.
- Total committed blobs 263231 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll4), not staged: `STATUS144-AUDIT.md`, `scripts/test-status144.py`, `RELEASE155-AUDIT.md`, `scripts/test-release155.py`, `acpi/HANGSYNTH131-AUDIT.md`, `scripts/test-hangsynth131.py`, `ASSETS178-AUDIT.md`, `scripts/test-assets178.py`, `TMPIMAGE185-AUDIT.md`, `scripts/test-tmpimage185.py`, `PHOTOREC29-AUDIT.md`, `scripts/test-photorec29.py` (12 files). Present lane tokens tree-scoped (`STATUS144`, `RELEASE155`, `HANGSYNTH131`, `ASSETS178`, `TMPIMAGE185`, `PHOTOREC29`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, 263231 B).
- Commit: `a3078cf82f89862211c657b8a780f5773d711774`
  - Subject: `work: push236 record, status143, release137, health163, assets150, tmpimage138`
  - Parent: `9f6aa7f446d6d734eb48143b6feb99d0d99c5a52`
  - Diff: exactly 12 files, 263231 B, 2863 insertions, 0 deletions.
- Push: no-force, `9f6aa7f..a3078cf main`. `git ls-remote origin HEAD` == `a3078cf82f89862211c657b8a780f5773d711774` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push237.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 263231 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push237.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push237-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push237-run1.log`.
- Scratch `tmp/phase-push237/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push237-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH237-AUDIT.md` (this file)
- `scripts/test-push237.py`
- `logs/phase-push237-seed.log`, `logs/phase-push237-run1.log`, `logs/phase-push237-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
