# PUSH246 — commit+push since PUSH245

## STEP0
- HEAD (expected, actual): `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at freeze):
  - `PUSH245-AUDIT.md` (4506 B, absent vs HEAD)
  - `scripts/test-push245.py` (10628 B, absent vs HEAD)
  - `STATUS152-AUDIT.md` (55664 B, absent vs HEAD)
  - `scripts/test-status152.py` (16599 B, absent vs HEAD)
  - `RELEASE146-AUDIT.md` (26897 B, absent vs HEAD)
  - `scripts/test-release146.py` (14700 B, absent vs HEAD)
  - `HEALTH172-AUDIT.md` (20418 B, absent vs HEAD)
  - `scripts/test-health172.py` (4740 B, absent vs HEAD)
  - `ASSETS159-AUDIT.md` (41303 B, absent vs HEAD)
  - `scripts/test-assets159.py` (4898 B, absent vs HEAD)
  - `TMPIMAGE147-AUDIT.md` (20792 B, absent vs HEAD)
  - `scripts/test-tmpimage147.py` (5124 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen (formal polls poll0–poll4 ×12s, ≤5 authorized, used 5: candidates identical poll0–poll4, 226269 B total; excluded lanes grew — poll0: 10 files (`RELEASE167` pair, `HANGSYNTH140` pair, `ASSETS190` pair, `TMPIMAGE197` pair, `PITGATE31` pair; `STATUS153` pair absent); poll1 +`STATUS153-AUDIT.md` (11 files); poll2 unchanged; poll3 +`scripts/test-status153.py` (12 files); poll4 unchanged (12 files)), so freeze poll4 (last authorized poll) governs. Actual list governs. No ambiguity.
- Total committed blobs 226269 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll4), not staged: `STATUS153-AUDIT.md`, `scripts/test-status153.py`, `RELEASE167-AUDIT.md`, `scripts/test-release167.py`, `acpi/HANGSYNTH140-AUDIT.md`, `scripts/test-hangsynth140.py`, `ASSETS190-AUDIT.md`, `scripts/test-assets190.py`, `TMPIMAGE197-AUDIT.md`, `scripts/test-tmpimage197.py`, `PITGATE31-AUDIT.md`, `scripts/test-pitgate31.py` (12 files). Present lane tokens tree-scoped (`STATUS153`, `RELEASE167`, `HANGSYNTH140`, `ASSETS190`, `TMPIMAGE197`, `PITGATE31`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blob sizes/sha256 == freeze poll4; no excluded, <1 MiB, 226269 B).
- Commit: `80fde4b4462bc844b062c417a60634980ff70c55`
  - Subject: `work: push245 record, status152, release146, health172, assets159, tmpimage147`
  - Parent: `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4`
  - Diff: exactly 12 files, 226269 B, 2761 insertions, 0 deletions.
- Push: no-force, `ceb62d3..80fde4b main`. `git ls-remote origin HEAD` == `80fde4b4462bc844b062c417a60634980ff70c55` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push246.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 226269 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push246.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push246-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push246-run1.log`.
- Scratch `tmp/phase-push246/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push246-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH246-AUDIT.md` (this file)
- `scripts/test-push246.py`
- `logs/phase-push246-probe.log`, `logs/phase-push246-stagecheck.log`, `logs/phase-push246-seed.log`, `logs/phase-push246-run1.log`, `logs/phase-push246-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
