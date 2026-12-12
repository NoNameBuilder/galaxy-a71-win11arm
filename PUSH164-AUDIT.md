# PUSH164 — commit+push since PUSH163

## STEP0
- HEAD (expected, actual): `9c3d5ffa410b84f2a90885fe2502bff4c666758b` — match at STEP0 and at staging freeze.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 8 files (8 absent vs HEAD):
  - `PUSH163-AUDIT.md` (4090 B, absent vs HEAD)
  - `scripts/test-push163.py` (10294 B, absent vs HEAD)
  - `scripts/test-release63.py` (16077 B, absent vs HEAD)
  - `HEALTH90-AUDIT.md` (15929 B, absent vs HEAD)
  - `ASSETS77-AUDIT.md` (19913 B, absent vs HEAD)
  - `scripts/test-assets77.py` (13804 B, absent vs HEAD)
  - `TMPIMAGE65-AUDIT.md` (19112 B, absent vs HEAD)
  - `scripts/test-tmpimage65.py` (4472 B, absent vs HEAD)
- Candidates checked: 12 core expected; `STATUS71-AUDIT.md` + `scripts/test-status71.py` absent on disk at STEP0 (both), `RELEASE63-AUDIT.md` absent on disk at STEP0, `scripts/test-health90.py` absent on disk at STEP0, so 8 core derived (only RELEASE63 script and HEALTH90 audit of those lanes present). Derived whitelist = 8. No ambiguity at freeze (all 8 hash-stable over 5 s; HEAD unchanged).
- Total committed blobs 103691 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0, not staged: none of the hard-excluded lane audit/script files. STATUS72, RELEASE64, HANGSYNTH63, ASSETS79, TMPIMAGE74, DEVSESS11 lane audit/script files absent at STEP0 (DEVSESS11 token only in `logs/phase-devsess11-live.log`). All excluded lane tokens (`STATUS72`, `RELEASE64`, `HANGSYNTH63`, `ASSETS79`, `TMPIMAGE74`, `DEVSESS11`) are token-checked in tree/diff as scoped.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), `ASSERTSCANFIX-AUDIT.md` (tracked), `scripts/test-assertscan.py` (tracked), HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <8 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blobs == disk, no excluded, <1 MiB).
- Commit: `36cbb9636f2256aaafe85f37249f2a323549e95e`
  - Subject: `work: push163 record, status71, release63, health90, assets77, tmpimage65`
  - Parent: `9c3d5ffa410b84f2a90885fe2502bff4c666758b`
  - Diff: exactly 8 files, 103691 B, 1728 insertions.
- Push: no-force, `9c3d5ff..36cbb96 main -> main`. `git ls-remote origin HEAD` == `36cbb9636f2256aaafe85f37249f2a323549e95e` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push164.py` (stdlib only): whitelist in commit/HEAD tree 8/8, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 103691 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push164.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push164-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push164-pass.log`.
- Scratch `tmp/phase-push164/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push164-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH164-AUDIT.md` (this file)
- `scripts/test-push164.py`
- `logs/phase-push164-seed.log`, `logs/phase-push164-pass.log`, `logs/phase-push164-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
