# PUSH138 — commit+push since PUSH137

## STEP0
- HEAD (expected, actual): `d49afff77607e5071d812178de04157ae1e52f20` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files, 170401 B (12 absent vs HEAD):
  - `PUSH137-AUDIT.md` (3762 B, absent vs HEAD)
  - `scripts/test-push137.py` (9715 B, absent vs HEAD)
  - `STATUS48-AUDIT.md` (42987 B, absent vs HEAD)
  - `scripts/test-status48.py` (17299 B, absent vs HEAD)
  - `HEALTH67-AUDIT.md` (14212 B, absent vs HEAD)
  - `scripts/test-health67.py` (3600 B, absent vs HEAD)
  - `ASSETS48-AUDIT.md` (16291 B, absent vs HEAD)
  - `scripts/test-assets48.py` (10708 B, absent vs HEAD)
  - `ASSETS49-AUDIT.md` (17697 B, absent vs HEAD)
  - `scripts/test-assets49.py` (11639 B, absent vs HEAD)
  - `TMPIMAGE38-AUDIT.md` (18103 B, absent vs HEAD)
  - `scripts/test-tmpimage38.py` (4388 B, absent vs HEAD)
- Candidates checked: 12, all present on disk and absent vs HEAD, so all 12 derived. No ambiguity.
- Total 170401 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0 initial census, not staged (9 lane files): `STATUS49-AUDIT.md`, `RELEASE39-AUDIT.md`, `scripts/test-release39.py`, `acpi/HANGSYNTH43-AUDIT.md`, `scripts/test-hangsynth43.py`, `ASSETS50-AUDIT.md`, `scripts/test-assets50.py`, `OUTCOMERC1-AUDIT.md`, `scripts/test-outcomerc1.py`.
- TMPIMAGE42: no lane files at STEP0 initial census. Token-checked in tree/diff anyway; concurrent lanes adding excluded files after STEP0 were likewise not staged and are absent from the commit (harness token checks).
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), `scripts/test-assertscan.py` (tracked), `ASSERTSCANFIX-AUDIT.md` (tracked, ASSERTSCAN-token-covered), HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env` (present on disk, not in HEAD tree), `vendor/**`, `out/**`, `tmp/**`, `logs/**`.

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB).
- Commit: `64d04a4d8df5554e151c28472936edb837608dfd`
  - Subject: `work: push137 record, status48, health67 clean, assets48/49, tmpimage38`
  - Parent: `d49afff77607e5071d812178de04157ae1e52f20`
  - Diff: exactly 12 files, 170401 B, 3054 insertions.
- Push: no-force, `d49afff..64d04a4 main -> main`. `git ls-remote origin HEAD` == `64d04a4d8df5554e151c28472936edb837608dfd` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push138.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes in diff), blobs ≤1 MiB total 170401 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push138.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push138-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push138-pass.log`.
- Scratch `tmp/phase-push138/` removed, verified absent — `logs/phase-push138-cleanup.log`; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push138-postclean.log`.

## Deliverables (this lane, uncommitted)
- `PUSH138-AUDIT.md` (this file)
- `scripts/test-push138.py`
- `logs/phase-push138-pass.log`, `logs/phase-push138-seed.log`, `logs/phase-push138-postclean.log`, `logs/phase-push138-cleanup.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
