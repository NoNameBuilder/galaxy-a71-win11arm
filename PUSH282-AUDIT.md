# PUSH282 — commit+push since PUSH281

## STEP0
- HEAD (expected, actual): `b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD):
  - `PUSH281-AUDIT.md` (4361 B, absent vs HEAD)
  - `scripts/test-push281.py` (10437 B, absent vs HEAD)
  - `STATUS184-AUDIT.md` (63064 B, absent vs HEAD)
  - `scripts/test-status184.py` (19674 B, absent vs HEAD)
  - `RELEASE182-AUDIT.md` (30652 B, absent vs HEAD)
  - `scripts/test-release182.py` (15936 B, absent vs HEAD)
  - `HEALTH208-AUDIT.md` (21447 B, absent vs HEAD)
  - `scripts/test-health208.py` (4401 B, absent vs HEAD)
  - `ASSETS195-AUDIT.md` (22370 B, absent vs HEAD)
  - `scripts/test-assets195.py` (7545 B, absent vs HEAD)
  - `TMPIMAGE183-AUDIT.md` (20825 B, absent vs HEAD)
  - `scripts/test-tmpimage183.py` (4591 B, absent vs HEAD)
- Candidates checked: 12 expected candidates, 12 derived. Transient probe seen: candidate `scripts/test-status184.py` changed pre-probe (19391 B initial → 19674 B final); polled 5×12s, candidates stable all polls, excluded lanes changed during polls (TMPIMAGE246 audit+script appeared poll3, HANGSYNTH169 audit appeared poll4); re-derived final list governs (`logs/phase-push282-probe.log`). Actual list governs; no ambiguity at freeze/stagecheck.
- Total committed blobs 225303 B < 1 MiB.

## Exclusions (STEP0 final actual)
- Present on disk at STEP0 final, not staged: `RELEASE208-AUDIT.md`, `scripts/test-release208.py`, `ASSETS236-AUDIT.md`, `scripts/test-assets236.py`, `TMPIMAGE246-AUDIT.md`, `scripts/test-tmpimage246.py`, `DEVSESS43-AUDIT.md`, `scripts/test-devsess43.py`, `acpi/HANGSYNTH169-AUDIT.md` (9 lane files; 5 lanes present at STEP0 final; STATUS185 absent at STEP0 final). Present lane tokens tree-scoped (`RELEASE208`, `HANGSYNTH169`, `ASSETS236`, `TMPIMAGE246`, `DEVSESS43`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blob sizes == probe, disk==staged, no excluded, <1 MiB, 225303 B — `logs/phase-push282-stagecheck.log`).
- Commit: `5052183091236757247c70d546acdd4816f83e7a`
  - Subject: `work: push281 record, status184, release182, health208, assets195, tmpimage183`
  - Parent: `b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a`
  - Diff: exactly 12 files, 225303 B, 2293 insertions.
- Push: no-force, `b8ef0e6..5052183 main -> main`. `git ls-remote origin HEAD` == `5052183091236757247c70d546acdd4816f83e7a` == HEAD — `logs/phase-push282-push.log`.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push282.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 225303 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push282.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push282-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push282-run1.log`.
- Scratch `tmp/phase-push282/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push282-cleanup.log`, `logs/phase-push282-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH282-AUDIT.md` (this file)
- `scripts/test-push282.py`
- `logs/phase-push282-probe.log`, `logs/phase-push282-stagecheck.log`, `logs/phase-push282-commit.log`, `logs/phase-push282-push.log`, `logs/phase-push282-seed.log`, `logs/phase-push282-run1.log`, `logs/phase-push282-cleanup.log`, `logs/phase-push282-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
