# PUSH235 — commit+push since PUSH234

## STEP0
- HEAD (expected, actual): `2e7d736edfa59509ec5025d7c664f8d6a2c4f77f` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at freeze):
  - `PUSH234-AUDIT.md` (4238 B, absent vs HEAD)
  - `scripts/test-push234.py` (10524 B, absent vs HEAD)
  - `STATUS141-AUDIT.md` (51140 B, absent vs HEAD)
  - `scripts/test-status141.py` (15848 B, absent vs HEAD)
  - `RELEASE135-AUDIT.md` (27015 B, absent vs HEAD)
  - `scripts/test-release135.py` (14849 B, absent vs HEAD)
  - `HEALTH161-AUDIT.md` (21778 B, absent vs HEAD)
  - `scripts/test-health161.py` (5514 B, absent vs HEAD)
  - `ASSETS148-AUDIT.md` (45513 B, absent vs HEAD)
  - `scripts/test-assets148.py` (35520 B, absent vs HEAD)
  - `TMPIMAGE136-AUDIT.md` (19988 B, absent vs HEAD)
  - `scripts/test-tmpimage136.py` (4971 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen in excluded lanes (poll0 2026-12-12T07:44:07+02:00 `ASSETS174`+`TMPIMAGE182` pairs + `STOCKSESS31-AUDIT.md` present (5 files), `STATUS142`/`RELEASE152`/`HANGSYNTH130` audits+scripts and `scripts/test-stocksess31.py` absent; poll1 2026-12-12T07:44:23+02:00 +`scripts/test-stocksess31.py` (6 files); poll2 2026-12-12T07:44:46+02:00 +`RELEASE152` audit+script (8 files); poll3 2026-12-12T07:45:02+02:00 `RELEASE152` sizes changed, +`acpi/HANGSYNTH130-AUDIT.md` (9 files); poll4 2026-12-12T07:45:17+02:00 +`STATUS142-AUDIT.md`, +`scripts/test-hangsynth130.py` (11 files); freeze poll5 2026-12-12T07:45:53+02:00 +`scripts/test-status142.py` (12 files)), so freeze poll5 2026-12-12T07:45:53+02:00 governs (5 polls ×12s; all 12 candidate sizes/hashes identical poll0-poll5, 256898 B total). Actual list governs. No ambiguity.
- Total committed blobs 256898 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll5 2026-12-12T07:45:53+02:00), not staged: `STATUS142-AUDIT.md`, `scripts/test-status142.py`, `RELEASE152-AUDIT.md`, `scripts/test-release152.py`, `acpi/HANGSYNTH130-AUDIT.md`, `scripts/test-hangsynth130.py`, `ASSETS174-AUDIT.md`, `scripts/test-assets174.py`, `TMPIMAGE182-AUDIT.md`, `scripts/test-tmpimage182.py`, `STOCKSESS31-AUDIT.md`, `scripts/test-stocksess31.py` (12 files). Present lane tokens tree-scoped (`STATUS142`, `RELEASE152`, `HANGSYNTH130`, `ASSETS174`, `TMPIMAGE182`, `STOCKSESS31`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, 256898 B).
- Commit: `106f87e2628c54c5cf884cc8444c5c431adb8d8d`
  - Subject: `work: push234 record, status141, release135, health161, assets148, tmpimage136`
  - Parent: `2e7d736edfa59509ec5025d7c664f8d6a2c4f77f`
  - Diff: exactly 12 files, 256898 B, 2813 insertions, 0 deletions.
- Push: no-force, `2e7d736..106f87e main`. `git ls-remote origin HEAD` == `106f87e2628c54c5cf884cc8444c5c431adb8d8d` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push235.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 256898 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push235.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push235-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push235-run1.log`.
- Scratch `tmp/phase-push235/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push235-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH235-AUDIT.md` (this file)
- `scripts/test-push235.py`
- `logs/phase-push235-seed.log`, `logs/phase-push235-run1.log`, `logs/phase-push235-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
