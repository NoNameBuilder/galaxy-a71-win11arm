# PUSH122 — commit+push since PUSH121

## STEP0
- HEAD (expected, actual): `7e0be3d9ba2eb95cd1dd5998d82441c3dded0982` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files, 218067 B (all 12 absent vs HEAD):
  - `PUSH121-AUDIT.md` (3240 B)
  - `scripts/test-push121.py` (9534 B)
  - `STATUS40-AUDIT.md` (49598 B)
  - `scripts/test-status40.py` (17398 B)
  - `HEALTH57-AUDIT.md` (15637 B)
  - `scripts/test-health57.py` (2855 B)
  - `HEALTH58-AUDIT.md` (14762 B)
  - `scripts/test-health58.py` (2747 B)
  - `ASSETS35-AUDIT.md` (21832 B)
  - `scripts/test-assets35.py` (15232 B)
  - `acpi/HANGSYNTH34-AUDIT.md` (42597 B)
  - `scripts/test-hangsynth34.py` (22635 B)
- Total 218067 B < 1 MiB. No ambiguity; no missing candidate.

## Exclusions (STEP0 actual)
- Present on disk at STEP0, not staged: RELEASE31 pair, `acpi/HANGSYNTH35-AUDIT.md`+`scripts/test-hangsynth35.py`, ASSETS36 pair, `ASSETS37-AUDIT.md` (no script on disk), TMPIMAGE25 pair, TMPIMAGE26 pair, DEVSESS3 pair, PHONEREADY3 pair.
- Absent at STEP0 (diff token only): GUIDE45 pair, STATUS41 pair, RELEASE32 pair, `acpi/HANGSYNTH36-AUDIT.md`+`scripts/test-hangsynth36.py`, HEALTH59 pair.
- `BISECT-PROTOCOL.md` present at STEP0, tracked clean vs HEAD (in-flight editing, PUSH123); excluded from commit diff (harness diff token only; pre-existing in HEAD tree).
- Tracked modified, excluded from commit (blob unchanged parent..commit): `acpi/ASSERTSCAN-AUDIT.md` (+`scripts/test-assertscan.py` tracked clean on disk), HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env` (present on disk, not in tree), `vendor/**`, `out/**`, `tmp/**`, `logs/**`.

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged list == STEP0 whitelist (verified before commit; no excluded, <1 MiB).
- Commit: `57fc992a9e0eb7e0fd4a42033f3d180cce5ca3e9`
  - Subject: `work: push121 record, status40 phone-ready@HEAD, health57/58, assets35, hangsynth34`
  - Parent: `7e0be3d9ba2eb95cd1dd5998d82441c3dded0982`
  - Diff: exactly 12 files, 218067 B, 3545 insertions.
- Push: no-force, `7e0be3d..57fc992 HEAD -> main`. `git ls-remote origin HEAD` == `57fc992a9e0eb7e0fd4a42033f3d180cce5ca3e9` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push122.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree+diff; BISECT/GUIDE45 diff-only), blobs ≤1 MiB total 218067 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push122.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push122-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push122-pass.log`.
- Scratch `tmp/phase-push122/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push122-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH122-AUDIT.md` (this file)
- `scripts/test-push122.py`
- `logs/phase-push122-seed.log`, `logs/phase-push122-pass.log`, `logs/phase-push122-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
