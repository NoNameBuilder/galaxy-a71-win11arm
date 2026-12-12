# PUSH279 — commit+push since PUSH278

## STEP0
- HEAD (expected, actual): `8b5323cad066a27b19a7bdfde76b8de566e48cd6` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD):
  - `PUSH278-AUDIT.md` (4223 B, absent vs HEAD)
  - `scripts/test-push278.py` (10394 B, absent vs HEAD)
  - `STATUS181-AUDIT.md` (61197 B, absent vs HEAD)
  - `scripts/test-status181.py` (19625 B, absent vs HEAD)
  - `RELEASE179-AUDIT.md` (30125 B, absent vs HEAD)
  - `scripts/test-release179.py` (15526 B, absent vs HEAD)
  - `HEALTH205-AUDIT.md` (20108 B, absent vs HEAD)
  - `scripts/test-health205.py` (4206 B, absent vs HEAD)
  - `ASSETS192-AUDIT.md` (21850 B, absent vs HEAD)
  - `scripts/test-assets192.py` (7632 B, absent vs HEAD)
  - `TMPIMAGE180-AUDIT.md` (20684 B, absent vs HEAD)
  - `scripts/test-tmpimage180.py` (4501 B, absent vs HEAD)
- Candidates checked: 12 expected candidates, 12 derived. Transient probe seen in excluded lanes: polled 5×12s, candidates stable all polls, excluded lanes changed during polls (HANGSYNTH166 script, ASSETS232 script, TMPIMAGE242 audit appeared by poll4); re-derived final list governs (`logs/phase-push279-probe.log`). Actual list governs; no ambiguity at freeze/stagecheck.
- Total committed blobs 220071 B < 1 MiB.

## Exclusions (STEP0 final actual)
- Present on disk at STEP0 final, not staged: `RELEASE205-AUDIT.md`, `scripts/test-release205.py`, `acpi/HANGSYNTH166-AUDIT.md`, `scripts/test-hangsynth166.py`, `ASSETS232-AUDIT.md`, `scripts/test-assets232.py`, `TMPIMAGE242-AUDIT.md`, `PHOTOREC40-AUDIT.md`, `scripts/test-photorec40.py` (9 lane files; 5 lanes present at STEP0 final; TMPIMAGE242 script absent at STEP0 final; STATUS182 absent at STEP0 final). Present lane tokens tree-scoped (`RELEASE205`, `HANGSYNTH166`, `ASSETS232`, `TMPIMAGE242`, `PHOTOREC40`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blob sizes == probe, disk==staged, no excluded, <1 MiB, 220071 B — `logs/phase-push279-stagecheck.log`).
- Commit: `b8c0526d6b57ea861315a1d973c8a16d2bd278f4`
  - Subject: `work: push278 record, status181, release179, health205, assets192, tmpimage180`
  - Parent: `8b5323cad066a27b19a7bdfde76b8de566e48cd6`
  - Diff: exactly 12 files, 220071 B, 2295 insertions.
- Push: no-force, `8b5323c..b8c0526 main -> main`. `git ls-remote origin HEAD` == `b8c0526d6b57ea861315a1d973c8a16d2bd278f4` == HEAD — `logs/phase-push279-push.log`.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push279.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 220071 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push279.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push279-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push279-run1.log`.
- Scratch `tmp/phase-push279/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push279-cleanup.log`, `logs/phase-push279-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH279-AUDIT.md` (this file)
- `scripts/test-push279.py`
- `logs/phase-push279-probe.log`, `logs/phase-push279-stagecheck.log`, `logs/phase-push279-commit.log`, `logs/phase-push279-push.log`, `logs/phase-push279-seed.log`, `logs/phase-push279-run1.log`, `logs/phase-push279-cleanup.log`, `logs/phase-push279-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
