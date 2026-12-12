# PUSH152 — commit+push since PUSH151

## STEP0
- HEAD (expected, actual): `ccc4109dce5d96328411ab428ec9b1c6d59e8169` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files, 188149 B (12 absent vs HEAD):
  - `PUSH151-AUDIT.md` (3594 B, absent vs HEAD)
  - `scripts/test-push151.py` (10161 B, absent vs HEAD)
  - `STATUS61-AUDIT.md` (40966 B, absent vs HEAD)
  - `scripts/test-status61.py` (13239 B, absent vs HEAD)
  - `RELEASE52-AUDIT.md` (30840 B, absent vs HEAD)
  - `scripts/test-release52.py` (19042 B, absent vs HEAD)
  - `HEALTH80-AUDIT.md` (16944 B, absent vs HEAD)
  - `scripts/test-health80.py` (3570 B, absent vs HEAD)
  - `ASSETS65-AUDIT.md` (16397 B, absent vs HEAD)
  - `scripts/test-assets65.py` (10816 B, absent vs HEAD)
  - `TMPIMAGE53-AUDIT.md` (18335 B, absent vs HEAD)
  - `scripts/test-tmpimage53.py` (4245 B, absent vs HEAD)
- Candidates checked: 12, all present on disk and absent vs HEAD, so derived whitelist = 12. No ambiguity.
- Total 188149 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0 freeze, not staged (6 audit/script lane files): `acpi/HANGSYNTH52-AUDIT.md`, `scripts/test-hangsynth52.py`, `ASSETS66-AUDIT.md`, `scripts/test-assets66.py`, `TMPIMAGE59-AUDIT.md`, `scripts/test-tmpimage59.py`. STATUS62, RELEASE53 and PHONEREADY8 lane files absent at STEP0 freeze. All excluded lane tokens (`STATUS62`, `RELEASE53`, `HANGSYNTH52`, `ASSETS66`, `TMPIMAGE59`, `PHONEREADY8`) are token-checked in tree/diff regardless.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), `scripts/test-assertscan.py` (tracked), HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**`.

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB).
- Commit: `e03038d972bb46fe2891ed22a5241445754d254d`
  - Subject: `work: push151 record, status61, release52, health80, assets65, tmpimage53`
  - Parent: `ccc4109dce5d96328411ab428ec9b1c6d59e8169`
  - Diff: exactly 12 files, 188149 B, 2737 insertions.
- Push: no-force, `ccc4109..e03038d main -> main`. `git ls-remote origin HEAD` == `e03038d972bb46fe2891ed22a5241445754d254d` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push152.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes in diff), blobs ≤1 MiB total 188149 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push152.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push152-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push152-pass.log`.
- Scratch `tmp/phase-push152/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push152-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH152-AUDIT.md` (this file)
- `scripts/test-push152.py`
- `logs/phase-push152-seed.log`, `logs/phase-push152-pass.log`, `logs/phase-push152-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
