# PUSH162 — commit+push since PUSH161

## STEP0
- HEAD (expected, actual): `d8f87e528cec20dd158bd5cbac672e2c0bd57567` — match at STEP0 and at staging freeze.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD):
  - `PUSH161-AUDIT.md` (3862 B, absent vs HEAD)
  - `scripts/test-push161.py` (10052 B, absent vs HEAD)
  - `STATUS69-AUDIT.md` (50576 B, absent vs HEAD)
  - `scripts/test-status69.py` (15359 B, absent vs HEAD)
  - `RELEASE61-AUDIT.md` (28887 B, absent vs HEAD)
  - `scripts/test-release61.py` (16071 B, absent vs HEAD)
  - `HEALTH89-AUDIT.md` (14809 B, absent vs HEAD)
  - `scripts/test-health89.py` (3381 B, absent vs HEAD)
  - `ASSETS75-AUDIT.md` (21649 B, absent vs HEAD)
  - `scripts/test-assets75.py` (13566 B, absent vs HEAD)
  - `TMPIMAGE63-AUDIT.md` (17974 B, absent vs HEAD)
  - `scripts/test-tmpimage63.py` (4343 B, absent vs HEAD)
- Candidates checked: 12 expected; all 12 present on disk at STEP0 freeze (hash-stable over 5 s), so derived whitelist = 12. No ambiguity at freeze.
- Total committed blobs 200529 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0 initial probe, not staged: `TMPIMAGE71-AUDIT.md`, `scripts/test-tmpimage71.py`, `acpi/HANGSYNTH60-AUDIT.md` (34573 B), `scripts/test-hangsynth60.py` (14981 B). STATUS70, RELEASE62, HANGSYNTH61, ASSETS77, STOCKREADY9 lane audit/script files absent at STEP0 initial probe (in-flight lanes created some during the window; never staged). All excluded lane tokens (`STATUS70`, `RELEASE62`, `HANGSYNTH61`, `ASSETS77`, `TMPIMAGE71`, `STOCKREADY9`, `HANGSYNTH60`) are token-checked in tree/diff as scoped.
- `SHAFIX58-AUDIT.md` absent at STEP0, so both hangsynth60 files HARD EXCLUDED per STEP0 rule. SHAFIX58 appeared later during the window; whitelist was already frozen/staged/committed, so hangsynth60 files were not added.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), `ASSERTSCANFIX-AUDIT.md` (tracked), `scripts/test-assertscan.py` (tracked), HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blobs == disk, no excluded, <1 MiB).
- Commit: `cc38b5bb577b829aeac3ee33512d49beff0aa393`
  - Subject: `work: push161 record, status69, release61, health89, assets75, tmpimage63`
  - Parent: `d8f87e528cec20dd158bd5cbac672e2c0bd57567`
  - Diff: exactly 12 files, 200529 B, 2872 insertions.
- Push: no-force, `d8f87e5..cc38b5b main -> main`. `git ls-remote origin HEAD` == `cc38b5bb577b829aeac3ee33512d49beff0aa393` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push162.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 200529 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push162.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push162-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push162-pass.log`.
- Scratch `tmp/phase-push162/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push162-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH162-AUDIT.md` (this file)
- `scripts/test-push162.py`
- `logs/phase-push162-seed.log`, `logs/phase-push162-pass.log`, `logs/phase-push162-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
