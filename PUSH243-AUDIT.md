# PUSH243 — commit+push since PUSH242

## STEP0
- HEAD (expected, actual): `d7cae828732e1e0595b637fa171eeadd80a7375a` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at freeze):
  - `PUSH242-AUDIT.md` (4395 B, absent vs HEAD)
  - `scripts/test-push242.py` (10818 B, absent vs HEAD)
  - `STATUS149-AUDIT.md` (54419 B, absent vs HEAD)
  - `scripts/test-status149.py` (16509 B, absent vs HEAD)
  - `RELEASE143-AUDIT.md` (27063 B, absent vs HEAD)
  - `scripts/test-release143.py` (14847 B, absent vs HEAD)
  - `HEALTH169-AUDIT.md` (19763 B, absent vs HEAD)
  - `scripts/test-health169.py` (4372 B, absent vs HEAD)
  - `ASSETS156-AUDIT.md` (54349 B, absent vs HEAD)
  - `scripts/test-assets156.py` (43146 B, absent vs HEAD)
  - `TMPIMAGE144-AUDIT.md` (19815 B, absent vs HEAD)
  - `scripts/test-tmpimage144.py` (5092 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen (pre-poll initial probe `STATUS150-AUDIT.md` absent at checked root path, moments later present (53413 B); formal polls poll0–poll4 ×12s, ≤5 authorized, used all 5: candidates identical poll0–poll4, poll0 excluded 8 files with `scripts/test-status150.py`, `acpi/HANGSYNTH138-AUDIT.md`, `scripts/test-hangsynth138.py` and `ASSETS188-AUDIT.md` absent, poll1 +`scripts/test-status150.py`, poll2–poll3 +HANGSYNTH138 pair, poll4 +`ASSETS188-AUDIT.md` (11 excluded files, `scripts/test-assets188.py` still absent)), so freeze poll4 governs (all 12 candidate sizes/hashes identical poll0–poll4, 274588 B total). Actual list governs. No ambiguity.
- Total committed blobs 274588 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll4), not staged: `STATUS150-AUDIT.md`, `scripts/test-status150.py`, `RELEASE163-AUDIT.md`, `scripts/test-release163.py`, `acpi/HANGSYNTH138-AUDIT.md`, `scripts/test-hangsynth138.py`, `ASSETS188-AUDIT.md`, `TMPIMAGE194-AUDIT.md`, `scripts/test-tmpimage194.py`, `DEVSESS33-AUDIT.md`, `scripts/test-devsess33.py` (11 files). `scripts/test-assets188.py` absent at freeze poll4. Present lane tokens tree-scoped (`STATUS150`, `RELEASE163`, `HANGSYNTH138`, `ASSETS188`, `TMPIMAGE194`, `DEVSESS33`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, 274588 B).
- Commit: `43511cb63f493157bea60e95539d6c957073e8ad`
  - Subject: `work: push242 record, status149, release143, health169, assets156, tmpimage144`
  - Parent: `d7cae828732e1e0595b637fa171eeadd80a7375a`
  - Diff: exactly 12 files, 274588 B, 2913 insertions, 0 deletions.
- Push: no-force, `d7cae82..43511cb main`. `git ls-remote origin HEAD` == `43511cb63f493157bea60e95539d6c957073e8ad` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push243.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 274588 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push243.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push243-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push243-run1.log`.
- Scratch `tmp/phase-push243/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push243-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH243-AUDIT.md` (this file)
- `scripts/test-push243.py`
- `logs/phase-push243-probe.log`, `logs/phase-push243-seed.log`, `logs/phase-push243-run1.log`, `logs/phase-push243-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
