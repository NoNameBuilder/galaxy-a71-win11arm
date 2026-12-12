# PUSH176 — commit+push since PUSH175

## STEP0
- HEAD (expected, actual): `ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at stable freeze):
  - `PUSH175-AUDIT.md` (4243 B, absent vs HEAD)
  - `scripts/test-push175.py` (10203 B, absent vs HEAD)
  - `STATUS82-AUDIT.md` (43752 B, absent vs HEAD)
  - `scripts/test-status82.py` (14506 B, absent vs HEAD)
  - `RELEASE76-AUDIT.md` (28114 B, absent vs HEAD)
  - `scripts/test-release76.py` (15844 B, absent vs HEAD)
  - `HEALTH102-AUDIT.md` (16443 B, absent vs HEAD)
  - `scripts/test-health102.py` (2825 B, absent vs HEAD)
  - `ASSETS89-AUDIT.md` (22993 B, absent vs HEAD)
  - `scripts/test-assets89.py` (14307 B, absent vs HEAD)
  - `TMPIMAGE77-AUDIT.md` (20112 B, absent vs HEAD)
  - `scripts/test-tmpimage77.py` (5101 B, absent vs HEAD)
- Candidates checked: 12 expected. Initial probe 10 present (RELEASE76 audit+script absent); ≤5×12s poll showed transient concurrent delivery (RELEASE76 audit arriving, then script). Subsequent stability re-derive showed RELEASE76 still mid-write (sizes changed), then all 12 sizes/hashes unchanged (≥2×12s, total 198443 B) before staging, so re-derived stable list governs. Actual list governs. No remaining ambiguity.
- Total committed blobs 198443 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0, not staged: `acpi/HANGSYNTH74-AUDIT.md`, `scripts/test-hangsynth74.py`, `ASSETS93-AUDIT.md`, `scripts/test-assets93.py`, `TMPIMAGE91-AUDIT.md`, `scripts/test-tmpimage91.py`, `PITGATE12-AUDIT.md`, `scripts/test-pitgate12.py`. `STATUS83` and `RELEASE77` lane files absent on disk at STEP0 (checked audit/script patterns, case-insensitive). All excluded lane tokens (`STATUS83`, `RELEASE77`, `HANGSYNTH74`, `ASSETS93`, `TMPIMAGE91`, `PITGATE12`) token-checked in tree/diff as scoped.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, staged blobs == disk at freeze).
- Commit: `af53e403713e7e749e434890088656a83caba748`
  - Subject: `work: push175 record, status82, release76, health102, assets89, tmpimage77`
  - Parent: `ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a`
  - Diff: exactly 12 files, 198443 B, 2682 insertions, 0 deletions.
- Push: no-force, `ee07a9b..af53e40 main -> main`. `git ls-remote origin HEAD` == `af53e403713e7e749e434890088656a83caba748` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push176.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 198443 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push176.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push176-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push176.log`.
- Scratch `tmp/phase-push176/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push176-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH176-AUDIT.md` (this file)
- `scripts/test-push176.py`
- `logs/phase-push176-seed.log`, `logs/phase-push176.log`, `logs/phase-push176-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
