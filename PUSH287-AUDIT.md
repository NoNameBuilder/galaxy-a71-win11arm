# PUSH287 — commit+push since PUSH286

## STEP0
- HEAD (expected, actual): `168450908fcc009dd38e9354535186e448ae90c5` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD):
  - `PUSH286-AUDIT.md` (5091 B, absent vs HEAD)
  - `scripts/test-push286.py` (11321 B, absent vs HEAD)
  - `STATUS189-AUDIT.md` (53534 B, absent vs HEAD)
  - `scripts/test-status189.py` (16405 B, absent vs HEAD)
  - `RELEASE187-AUDIT.md` (30258 B, absent vs HEAD)
  - `scripts/test-release187.py` (15927 B, absent vs HEAD)
  - `HEALTH213-AUDIT.md` (22617 B, absent vs HEAD)
  - `scripts/test-health213.py` (4662 B, absent vs HEAD)
  - `ASSETS200-AUDIT.md` (25161 B, absent vs HEAD)
  - `scripts/test-assets200.py` (9455 B, absent vs HEAD)
  - `TMPIMAGE188-AUDIT.md` (20430 B, absent vs HEAD)
  - `scripts/test-tmpimage188.py` (4499 B, absent vs HEAD)
- Candidates checked: 12 expected candidates, 12 derived. Transient probe seen: `STATUS189-AUDIT.md` absent polls1-2, appeared poll3 (53412 B), `scripts/test-status189.py` absent polls1-3, appeared poll4 (16405 B; audit 53534 B, stable freeze1-2); `TMPIMAGE254` appeared poll3; `HANGSYNTH175` acpi audit appeared poll4, script absent through freeze2; `ASSETS243` appeared poll5; other 10 candidates stable all polls; polled 5×12s + freeze1-2 stability checks; re-derived final list governs (`logs/phase-push287-probe.log`); stagecheck disk==staged==probe. Actual list governs; no ambiguity at freeze/stagecheck.
- Total committed blobs 219360 B < 1 MiB.

## Exclusions (STEP0 final actual)
- Present on disk at STEP0 final, not staged: `RELEASE216-AUDIT.md`, `scripts/test-release216.py`, `acpi/HANGSYNTH175-AUDIT.md`, `ASSETS243-AUDIT.md`, `scripts/test-assets243.py`, `TMPIMAGE254-AUDIT.md`, `scripts/test-tmpimage254.py`, `STOCKSESS46-AUDIT.md`, `scripts/test-stocksess46.py` (9 lane files; 5 lanes present at STEP0 final; STATUS190 absent at STEP0 final, `scripts/test-hangsynth175.py` absent at STEP0 final). Present lane tokens tree-scoped (`RELEASE216`, `HANGSYNTH175`, `ASSETS243`, `TMPIMAGE254`, `STOCKSESS46`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blob sizes == probe, disk==staged, no excluded, <1 MiB, 219360 B — `logs/phase-push287-stagecheck.log`).
- Commit: `02b8b911b30f575552769d24127ce2cc0b00c618`
  - Subject: `work: push286 record, status189, release187, health213, assets200, tmpimage188`
  - Parent: `168450908fcc009dd38e9354535186e448ae90c5`
  - Diff: exactly 12 files, 219360 B, 2284 insertions.
- Push: no-force, `1684509..02b8b91 main -> main`. `git ls-remote origin HEAD` == `02b8b911b30f575552769d24127ce2cc0b00c618` == HEAD — `logs/phase-push287-push.log`.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push287.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 219360 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push287.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push287-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push287-run1.log`.
- Scratch `tmp/phase-push287/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push287-cleanup.log`, `logs/phase-push287-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH287-AUDIT.md` (this file)
- `scripts/test-push287.py`
- `logs/phase-push287-probe.log`, `logs/phase-push287-stagecheck.log`, `logs/phase-push287-commit.log`, `logs/phase-push287-push.log`, `logs/phase-push287-seed.log`, `logs/phase-push287-run1.log`, `logs/phase-push287-cleanup.log`, `logs/phase-push287-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
