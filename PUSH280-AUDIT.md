# PUSH280 — commit+push since PUSH279

## STEP0
- HEAD (expected, actual): `b8c0526d6b57ea861315a1d973c8a16d2bd278f4` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD):
  - `PUSH279-AUDIT.md` (4345 B, absent vs HEAD)
  - `scripts/test-push279.py` (10500 B, absent vs HEAD)
  - `STATUS182-AUDIT.md` (60001 B, absent vs HEAD)
  - `scripts/test-status182.py` (18542 B, absent vs HEAD)
  - `RELEASE180-AUDIT.md` (29818 B, absent vs HEAD)
  - `scripts/test-release180.py` (15556 B, absent vs HEAD)
  - `HEALTH206-AUDIT.md` (20285 B, absent vs HEAD)
  - `scripts/test-health206.py` (4181 B, absent vs HEAD)
  - `ASSETS193-AUDIT.md` (23221 B, absent vs HEAD)
  - `scripts/test-assets193.py` (8088 B, absent vs HEAD)
  - `TMPIMAGE181-AUDIT.md` (20932 B, absent vs HEAD)
  - `scripts/test-tmpimage181.py` (4415 B, absent vs HEAD)
- Candidates checked: 12 expected candidates, 12 derived. Transient probe seen in excluded lanes: polled 5×12s, candidates stable all polls, excluded lanes changed during polls (RELEASE207 audit appeared poll2, TMPIMAGE243 audit poll3, RELEASE207+TMPIMAGE243 scripts poll4, RELEASE207 script changed poll5); re-derived final list governs (`logs/phase-push280-probe.log`). Actual list governs; no ambiguity at freeze/stagecheck.
- Total committed blobs 219884 B < 1 MiB.

## Exclusions (STEP0 final actual)
- Present on disk at STEP0 final, not staged: `RELEASE207-AUDIT.md`, `scripts/test-release207.py`, `acpi/HANGSYNTH167-AUDIT.md`, `scripts/test-hangsynth167.py`, `ASSETS233-AUDIT.md`, `scripts/test-assets233.py`, `TMPIMAGE243-AUDIT.md`, `scripts/test-tmpimage243.py`, `STOCKREADY45-AUDIT.md`, `scripts/test-stockready45.py` (10 lane files; 5 lanes present at STEP0 final; STATUS183 absent at STEP0 final). Present lane tokens tree-scoped (`RELEASE207`, `HANGSYNTH167`, `ASSETS233`, `TMPIMAGE243`, `STOCKREADY45`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blob sizes == probe, disk==staged, no excluded, <1 MiB, 219884 B — `logs/phase-push280-stagecheck.log`).
- Commit: `48c0dff12bbf47398384741b8a6b48fd0dbf271b`
  - Subject: `work: push279 record, status182, release180, health206, assets193, tmpimage181`
  - Parent: `b8c0526d6b57ea861315a1d973c8a16d2bd278f4`
  - Diff: exactly 12 files, 219884 B, 2287 insertions.
- Push: no-force, `b8c0526..48c0dff main -> main`. `git ls-remote origin HEAD` == `48c0dff12bbf47398384741b8a6b48fd0dbf271b` == HEAD — `logs/phase-push280-push.log`.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push280.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 219884 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push280.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push280-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push280-run1.log`.
- Scratch `tmp/phase-push280/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push280-cleanup.log`, `logs/phase-push280-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH280-AUDIT.md` (this file)
- `scripts/test-push280.py`
- `logs/phase-push280-probe.log`, `logs/phase-push280-stagecheck.log`, `logs/phase-push280-commit.log`, `logs/phase-push280-push.log`, `logs/phase-push280-seed.log`, `logs/phase-push280-run1.log`, `logs/phase-push280-cleanup.log`, `logs/phase-push280-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
