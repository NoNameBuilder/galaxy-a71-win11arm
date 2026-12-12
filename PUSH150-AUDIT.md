# PUSH150 — commit+push since PUSH149

## STEP0
- HEAD (expected, actual): `5697ab052c771dddb8291590d781476292344283` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 10 files, 166267 B (10 absent vs HEAD):
  - `PUSH149-AUDIT.md` (4012 B, absent vs HEAD)
  - `scripts/test-push149.py` (10037 B, absent vs HEAD)
  - `STATUS60-AUDIT.md` (41550 B, absent vs HEAD)
  - `scripts/test-status60.py` (13314 B, absent vs HEAD)
  - `RELEASE51-AUDIT.md` (31141 B, absent vs HEAD)
  - `scripts/test-release51.py` (18926 B, absent vs HEAD)
  - `ASSETS63-AUDIT.md` (14855 B, absent vs HEAD)
  - `scripts/test-assets63.py` (9899 B, absent vs HEAD)
  - `TMPIMAGE51-AUDIT.md` (18291 B, absent vs HEAD)
  - `scripts/test-tmpimage51.py` (4242 B, absent vs HEAD)
- Candidates checked: 12, all present on disk. `HEALTH78-AUDIT.md` (16137 B) and `scripts/test-health78.py` (3642 B) already in HEAD and unchanged vs HEAD, so excluded from derived whitelist (10, not 12). No ambiguity.
- Total 166267 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0 freeze, not staged (7 audit/script lane files): `acpi/HANGSYNTH52-AUDIT.md`, `scripts/test-hangsynth52.py`, `ASSETS65-AUDIT.md`, `scripts/test-assets65.py`, `TMPIMAGE58-AUDIT.md`, `DEVSESS8-AUDIT.md`, `scripts/test-devsess8.py`. STATUS61 lane files and `scripts/test-tmpimage58.py` absent at STEP0 freeze; `RELEASE52-AUDIT.md`/`scripts/test-release52.py` absent at STEP0 freeze (appeared post-freeze). All excluded lane tokens (`STATUS61`, `RELEASE52`, `HANGSYNTH52`, `ASSETS65`, `TMPIMAGE58`, `DEVSESS8`) are token-checked in tree/diff regardless of post-freeze disk appearances by parallel lanes.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), `scripts/test-assertscan.py` (tracked), HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env` (present on disk, not in HEAD tree), `vendor/**`, `out/**`, `tmp/**`, `logs/**`.

## Commit + push
- Staged: `git add --sparse -- <10 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, candidate hashes stable vs STEP0 snapshot).
- Commit: `3188f0d043262e27b0ffe9d49d43cc076e34fbf2`
  - Subject: `work: push149 record, status60, release51, health78, assets63, tmpimage51`
  - Parent: `5697ab052c771dddb8291590d781476292344283`
  - Diff: exactly 10 files, 166267 B, 2314 insertions.
- Push: no-force, `5697ab0..3188f0d main -> main`. `git ls-remote origin HEAD` == `3188f0d043262e27b0ffe9d49d43cc076e34fbf2` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push150.py` (stdlib only): whitelist in commit/HEAD tree 10/10, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes in diff), blobs ≤1 MiB total 166267 B, remote==HEAD, commit parent/subject/ancestor, HEALTH78 in HEAD tree not in diff.
- Seed: `python3 scripts/test-push150.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push150-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push150-pass.log`.
- Scratch `tmp/phase-push150/` removed, verified absent — `logs/phase-push150-cleanup.log`; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push150-postclean.log`.

## Deliverables (this lane, uncommitted)
- `PUSH150-AUDIT.md` (this file)
- `scripts/test-push150.py`
- `logs/phase-push150-pass.log`, `logs/phase-push150-seed.log`, `logs/phase-push150-postclean.log`, `logs/phase-push150-cleanup.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
