# PUSH219 — commit+push since PUSH218

## STEP0
- HEAD (expected, actual): `debe2b90149ce9f3cb9ed2e55775b64c36700bc6` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at stable freeze):
  - `PUSH218-AUDIT.md` (4395 B, absent vs HEAD)
  - `scripts/test-push218.py` (10721 B, absent vs HEAD)
  - `STATUS125-AUDIT.md` (60089 B, absent vs HEAD)
  - `scripts/test-status125.py` (21133 B, absent vs HEAD)
  - `RELEASE119-AUDIT.md` (27975 B, absent vs HEAD)
  - `scripts/test-release119.py` (15558 B, absent vs HEAD)
  - `HEALTH145-AUDIT.md` (16955 B, absent vs HEAD)
  - `scripts/test-health145.py` (3558 B, absent vs HEAD)
  - `ASSETS132-AUDIT.md` (41093 B, absent vs HEAD)
  - `scripts/test-assets132.py` (27310 B, absent vs HEAD)
  - `TMPIMAGE120-AUDIT.md` (19143 B, absent vs HEAD)
  - `scripts/test-tmpimage120.py` (4745 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen in excluded lanes (poll0 2026-12-12T07:06:09+0200 5 excluded files present, `scripts/test-devsess27.py` absent, STATUS129 absent; poll1 2026-12-12T07:06:21+0200 `scripts/test-devsess27.py` appeared; poll2 2026-12-12T07:06:33+0200 same; poll3 2026-12-12T07:06:45+0200 same; poll4 2026-12-12T07:06:57+0200 `STATUS129-AUDIT.md` appeared), so stable freeze poll4 2026-12-12T07:06:57+0200 governs (all 12 candidate sizes/hashes unchanged across all polls, 252675 B total). Actual list governs. No ambiguity.
- Total committed blobs 252675 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll4 2026-12-12T07:06:57+0200), not staged: `STATUS129-AUDIT.md`, `RELEASE133-AUDIT.md` (27890 B), `TMPIMAGE160-AUDIT.md` (22848 B), `DEVSESS27-AUDIT.md` (18843 B), `scripts/test-release133.py` (15098 B), `scripts/test-tmpimage160.py` (6578 B), `scripts/test-devsess27.py` (6532 B) (7 files; `scripts/test-status129.py` absent at poll4; HANGSYNTH118/ASSETS155 absent at poll4). Present lane tokens tree-scoped (`STATUS129`, `RELEASE133`, `TMPIMAGE160`, `DEVSESS27`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, 252675 B).
- Commit: `2a64f82874cc876a5285328833c4f2f6d7e3f73a`
  - Subject: `work: push218 record, status125, release119, health145, assets132, tmpimage120`
  - Parent: `debe2b90149ce9f3cb9ed2e55775b64c36700bc6`
  - Diff: exactly 12 files, 252675 B, 2835 insertions, 0 deletions.
- Push: no-force, `debe2b9..2a64f82 main`. `git ls-remote origin HEAD` == `2a64f82874cc876a5285328833c4f2f6d7e3f73a` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push219.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 252675 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push219.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push219-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push219-run1.log`.
- Scratch `tmp/phase-push219/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push219-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH219-AUDIT.md` (this file)
- `scripts/test-push219.py`
- `logs/phase-push219-step0.log`, `logs/phase-push219-seed.log`, `logs/phase-push219-run1.log`, `logs/phase-push219-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
