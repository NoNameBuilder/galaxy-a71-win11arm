# PUSH177 — commit+push since PUSH176

## STEP0
- HEAD (expected, actual): `af53e403713e7e749e434890088656a83caba748` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at stable freeze):
  - `PUSH176-AUDIT.md` (4086 B, absent vs HEAD)
  - `scripts/test-push176.py` (10203 B, absent vs HEAD)
  - `STATUS83-AUDIT.md` (45084 B, absent vs HEAD)
  - `scripts/test-status83.py` (15285 B, absent vs HEAD)
  - `RELEASE77-AUDIT.md` (29714 B, absent vs HEAD)
  - `scripts/test-release77.py` (15542 B, absent vs HEAD)
  - `HEALTH103-AUDIT.md` (15524 B, absent vs HEAD)
  - `scripts/test-health103.py` (2957 B, absent vs HEAD)
  - `ASSETS90-AUDIT.md` (16980 B, absent vs HEAD)
  - `scripts/test-assets90.py` (11357 B, absent vs HEAD)
  - `TMPIMAGE78-AUDIT.md` (17961 B, absent vs HEAD)
  - `scripts/test-tmpimage78.py` (4346 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen (STATUS83 audit 44946->45084 B; RELEASE77 audit/script changed during polls 29592->29675->29714 B / 15541->15542 B); ≤5×12s poll stability re-derive showed all 12 sizes/hashes unchanged (≥2×12s, total 189039 B) before staging, so re-derived stable list governs. Actual list governs. No remaining ambiguity.
- Total committed blobs 189039 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0, not staged: `acpi/HANGSYNTH75-AUDIT.md` (script absent at freeze), `ASSETS94-AUDIT.md`, `scripts/test-assets94.py`, `TMPIMAGE93-AUDIT.md`, `scripts/test-tmpimage93.py`, `PHOTOREC12-AUDIT.md`, `scripts/test-photorec12.py`. `STATUS84` and `RELEASE78` lane files absent on disk at STEP0 (checked audit/script patterns, case-insensitive). All excluded lane tokens (`STATUS84`, `RELEASE78`, `HANGSYNTH75`, `ASSETS94`, `TMPIMAGE93`, `PHOTOREC12`) token-checked in tree/diff as scoped.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, staged blobs == disk at freeze).
- Commit: `a98e535f2469e7af21b3d5e37414e3c68392b586`
  - Subject: `work: push176 record, status83, release77, health103, assets90, tmpimage78`
  - Parent: `af53e403713e7e749e434890088656a83caba748`
  - Diff: exactly 12 files, 189039 B, 2528 insertions, 0 deletions.
- Push: no-force, `af53e40..a98e535 main -> main`. `git ls-remote origin HEAD` == `a98e535f2469e7af21b3d5e37414e3c68392b586` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push177.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 189039 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push177.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push177-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push177.log`.
- Scratch `tmp/phase-push177/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push177-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH177-AUDIT.md` (this file)
- `scripts/test-push177.py`
- `logs/phase-push177-seed.log`, `logs/phase-push177.log`, `logs/phase-push177-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
