# PUSH223 — commit+push since PUSH222

## STEP0
- HEAD (expected, actual): `48d610439d81755b8c3f5e5fc09e04e59b72aecb` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at stable freeze):
  - `PUSH222-AUDIT.md` (4669 B, absent vs HEAD)
  - `scripts/test-push222.py` (10974 B, absent vs HEAD)
  - `STATUS129-AUDIT.md` (53630 B, absent vs HEAD)
  - `scripts/test-status129.py` (17761 B, absent vs HEAD)
  - `RELEASE123-AUDIT.md` (28629 B, absent vs HEAD)
  - `scripts/test-release123.py` (15995 B, absent vs HEAD)
  - `HEALTH149-AUDIT.md` (18539 B, absent vs HEAD)
  - `scripts/test-health149.py` (4780 B, absent vs HEAD)
  - `ASSETS136-AUDIT.md` (44415 B, absent vs HEAD)
  - `scripts/test-assets136.py` (30535 B, absent vs HEAD)
  - `TMPIMAGE124-AUDIT.md` (19844 B, absent vs HEAD)
  - `scripts/test-tmpimage124.py` (5112 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen in excluded lanes (poll0 2026-12-12T07:17:25+0200 `STATUS133`/`TMPIMAGE167` absent, `RELEASE139`/`ASSETS160` both present, `acpi/HANGSYNTH121-AUDIT.md`+script present, `PHOTOREC26-AUDIT.md` present script absent; poll1 2026-12-12T07:17:37+0200 same except `scripts/test-hangsynth121.py` 15151->16318 B; poll2 2026-12-12T07:17:49+0200 `acpi/HANGSYNTH121-AUDIT.md` 83220->83571 B, script 16383 B, `PHOTOREC26` script appeared; poll3 2026-12-12T07:18:05+0200 `TMPIMAGE167-AUDIT.md` appeared, script absent; poll4 2026-12-12T07:18:17+0200 `scripts/test-tmpimage167.py` appeared; poll5 2026-12-12T07:18:29+0200 identical to poll4), so stable freeze poll5 2026-12-12T07:18:29+0200 governs (all 12 candidate sizes/hashes unchanged across all polls, 254883 B total). Actual list governs. No ambiguity.
- Total committed blobs 254883 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll5 2026-12-12T07:18:29+0200), not staged: `RELEASE139-AUDIT.md` (27097 B), `scripts/test-release139.py` (14888 B), `acpi/HANGSYNTH121-AUDIT.md` (83571 B), `scripts/test-hangsynth121.py` (16383 B), `ASSETS160-AUDIT.md` (42732 B), `scripts/test-assets160.py` (5277 B), `TMPIMAGE167-AUDIT.md` (20777 B), `scripts/test-tmpimage167.py` (5094 B), `PHOTOREC26-AUDIT.md` (12268 B), `scripts/test-photorec26.py` (7281 B) (10 files; `STATUS133-AUDIT.md`, `scripts/test-status133.py`, root `HANGSYNTH121-AUDIT.md` absent at poll5). Present lane tokens tree-scoped (`RELEASE139`, `HANGSYNTH121`, `ASSETS160`, `TMPIMAGE167`, `PHOTOREC26`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, 254883 B).
- Commit: `b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f`
  - Subject: `work: push222 record, status129, release123, health149, assets136, tmpimage124`
  - Parent: `48d610439d81755b8c3f5e5fc09e04e59b72aecb`
  - Diff: exactly 12 files, 254883 B, 2881 insertions, 0 deletions.
- Push: no-force, `48d6104..b0ba53a main`. `git ls-remote origin HEAD` == `b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push223.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 254883 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push223.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push223-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push223-run1.log`.
- Scratch `tmp/phase-push223/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push223-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH223-AUDIT.md` (this file)
- `scripts/test-push223.py`
- `logs/phase-push223-step0.log`, `logs/phase-push223-seed.log`, `logs/phase-push223-run1.log`, `logs/phase-push223-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
