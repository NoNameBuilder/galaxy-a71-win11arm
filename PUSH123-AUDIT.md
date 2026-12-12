# PUSH123 — commit+push since PUSH122

## STEP0
- HEAD (expected, actual): `57fc992a9e0eb7e0fd4a42033f3d180cce5ca3e9` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files, 130733 B (all 12 absent vs HEAD):
  - `PUSH122-AUDIT.md` (3504 B)
  - `scripts/test-push122.py` (9828 B)
  - `PHONEREADY3-AUDIT.md` (6491 B)
  - `scripts/test-phoneready3.py` (8608 B)
  - `DEVSESS3-AUDIT.md` (17802 B)
  - `scripts/test-devsess3.py` (4196 B)
  - `TMPIMAGE24-AUDIT.md` (16089 B)
  - `scripts/test-tmpimage24.py` (3671 B)
  - `TMPIMAGE25-AUDIT.md` (17146 B)
  - `scripts/test-tmpimage25.py` (3741 B)
  - `ASSETS36-AUDIT.md` (23819 B)
  - `scripts/test-assets36.py` (15838 B)
- Total 130733 B < 1 MiB. No ambiguity; no missing candidate.

## Exclusions (STEP0 actual)
- Present on disk at STEP0, not staged: `STATUS41-AUDIT.md` (no script on disk), `acpi/HANGSYNTH36-AUDIT.md`+`scripts/test-hangsynth36.py`, ASSETS37 pair, HEALTH59 pair, `TMPIMAGE27-AUDIT.md` (no script on disk).
- Absent at STEP0 (diff token only): GUIDE45 pair, RELEASE32 pair, ASSETS38 pair.
- `BISECT-PROTOCOL.md` present at STEP0, tracked and modified vs HEAD (in-flight editing, PUSH124); `GUIDE45-AUDIT.md` absent at STEP0, so excluded per conditional rule; pre-existing in HEAD tree (harness diff token only, tree token not applied).
- Tracked modified, excluded from commit (blob unchanged parent..commit): `acpi/ASSERTSCAN-AUDIT.md` (+`scripts/test-assertscan.py` tracked clean on disk), HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env` (present on disk, not in tree), `vendor/**`, `out/**`, `tmp/**`, `logs/**`.

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged list == STEP0 whitelist (verified before commit; no excluded, <1 MiB).
- Commit: `b8e4ece84c0993c56f4427569741788a10cbe5e0`
  - Subject: `work: push122 record, phoneready3 runbook-current, devsess3 spec-current, tmpimage24/25, assets36`
  - Parent: `57fc992a9e0eb7e0fd4a42033f3d180cce5ca3e9`
  - Diff: exactly 12 files, 130733 B, 2293 insertions.
- Push: no-force, `57fc992..b8e4ece HEAD -> main`. `git ls-remote origin HEAD` == `b8e4ece84c0993c56f4427569741788a10cbe5e0` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push123.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree+diff; BISECT/GUIDE45 diff-only), blobs ≤1 MiB total 130733 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push123.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push123-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push123-pass.log`.
- Scratch `tmp/phase-push123/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push123-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH123-AUDIT.md` (this file)
- `scripts/test-push123.py`
- `logs/phase-push123-seed.log`, `logs/phase-push123-pass.log`, `logs/phase-push123-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
