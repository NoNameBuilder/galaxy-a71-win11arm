# PUSH121 — commit+push since PUSH120

## STEP0
- HEAD (expected, actual): `d588535fab70649c2aecb8de506a7b6cf8a80d44` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files, 241394 B (all 12 absent vs HEAD):
  - `PUSH120-AUDIT.md` (3808 B)
  - `scripts/test-push120.py` (9859 B)
  - `STATUS38-AUDIT.md` (44125 B)
  - `scripts/test-status38.py` (16053 B)
  - `STATUS39-AUDIT.md` (46260 B)
  - `scripts/test-status39.py` (16592 B)
  - `RELEASE30-AUDIT.md` (31567 B)
  - `scripts/test-release30.py` (21418 B)
  - `HEALTH55-AUDIT.md` (14382 B)
  - `scripts/test-health55.py` (2814 B)
  - `ASSETS34-AUDIT.md` (20302 B)
  - `scripts/test-assets34.py` (14214 B)
- Total 241394 B < 1 MiB. No ambiguity; no missing candidate.

## Exclusions (STEP0 actual)
- Present on disk at STEP0, not staged: `acpi/HANGSYNTH34-AUDIT.md`+`scripts/test-hangsynth34.py`, `acpi/HANGSYNTH35-AUDIT.md`+`scripts/test-hangsynth35.py`, ASSETS35 pair, `ASSETS36-AUDIT.md` (no script), HEALTH56 pair, HEALTH57 pair, TMPIMAGE24 pair, PHONEREADY3 pair.
- Absent at STEP0 (diff token only): STATUS40 pair, RELEASE31 pair, HEALTH58 pair, TMPIMAGE25 pair, DEVSESS3 pair.
- Tracked modified, excluded from commit (blob unchanged parent..commit): `acpi/ASSERTSCAN-AUDIT.md` (+`scripts/test-assertscan.py` on disk), HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**`.

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged list == STEP0 whitelist (verified before commit; no excluded, <1 MiB).
- Commit: `7e0be3d9ba2eb95cd1dd5998d82441c3dded0982`
  - Subject: `work: push120 record, status38/39, release30 pitgate2, health55 clean, assets34`
  - Parent: `d588535fab70649c2aecb8de506a7b6cf8a80d44`
  - Diff: exactly 12 files, 241394 B, 3940 insertions.
- Push: no-force, `d588535..7e0be3d HEAD -> main`. `git ls-remote origin HEAD` == `7e0be3d9ba2eb95cd1dd5998d82441c3dded0982` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push121.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree+diff), blobs ≤1 MiB total 241394 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push121.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push121-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push121-pass.log`.
- Scratch `tmp/phase-push121/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push121-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH121-AUDIT.md` (this file)
- `scripts/test-push121.py`
- `logs/phase-push121-seed.log`, `logs/phase-push121-pass.log`, `logs/phase-push121-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
