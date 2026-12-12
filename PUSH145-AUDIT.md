# PUSH145 — commit+push since PUSH144

## STEP0
- HEAD (expected, actual): `7d50c6777875c35514fdb660418dac860ac672c1` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files, 207156 B (12 absent vs HEAD):
  - `PUSH144-AUDIT.md` (3899 B, absent vs HEAD)
  - `scripts/test-push144.py` (9932 B, absent vs HEAD)
  - `STATUS55-AUDIT.md` (46622 B, absent vs HEAD)
  - `scripts/test-status55.py` (12993 B, absent vs HEAD)
  - `RELEASE46-AUDIT.md` (36815 B, absent vs HEAD)
  - `scripts/test-release46.py` (19667 B, absent vs HEAD)
  - `HEALTH76-AUDIT.md` (15578 B, absent vs HEAD)
  - `scripts/test-health76.py` (3788 B, absent vs HEAD)
  - `ASSETS56-AUDIT.md` (16926 B, absent vs HEAD)
  - `scripts/test-assets56.py` (11019 B, absent vs HEAD)
  - `ASSETS57-AUDIT.md` (18164 B, absent vs HEAD)
  - `scripts/test-assets57.py` (11753 B, absent vs HEAD)
- Candidates checked: 12, all present on disk and absent vs HEAD, so all 12 derived. No ambiguity.
- Total 207156 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0 freeze, not staged (10 audit/script lane files): `PHOTOREC5-AUDIT.md`, `RELEASE48-AUDIT.md`, `STATUS57-AUDIT.md`, `TMPIMAGE53-AUDIT.md`, `acpi/HANGSYNTH49-AUDIT.md`, `scripts/test-hangsynth49.py`, `scripts/test-photorec5.py`, `scripts/test-release48.py`, `scripts/test-status57.py`, `scripts/test-tmpimage53.py`. ASSETS61 audit/script absent at STEP0 (only `logs/phase-assets61-*.log` + `tmp/phase-assets61/` lane files present). All excluded lane tokens (`STATUS57`, `RELEASE48`, `HANGSYNTH49`, `ASSETS61`, `TMPIMAGE53`, `PHOTOREC5`) are also token-checked in tree/diff regardless of post-freeze disk appearances by parallel lanes.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), `scripts/test-assertscan.py` (tracked), HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env` (present on disk, not in HEAD tree), `vendor/**`, `out/**`, `tmp/**`, `logs/**`.

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB).
- Commit: `1012d9218b5cd65384d8b5bf00e735eff4133cba`
  - Subject: `work: push144 record, status55, release46, health76 clean, assets56/57`
  - Parent: `7d50c6777875c35514fdb660418dac860ac672c1`
  - Diff: exactly 12 files, 207156 B, 2923 insertions.
- Push: no-force, `7d50c67..1012d92 main -> main`. `git ls-remote origin HEAD` == `1012d9218b5cd65384d8b5bf00e735eff4133cba` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push145.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes in diff), blobs ≤1 MiB total 207156 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push145.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push145-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push145-pass.log`.
- Scratch `tmp/phase-push145/` removed, verified absent — `logs/phase-push145-cleanup.log`; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push145-postclean.log`.

## Deliverables (this lane, uncommitted)
- `PUSH145-AUDIT.md` (this file)
- `scripts/test-push145.py`
- `logs/phase-push145-pass.log`, `logs/phase-push145-seed.log`, `logs/phase-push145-postclean.log`, `logs/phase-push145-cleanup.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
