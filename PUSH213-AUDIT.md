# PUSH213 — commit+push since PUSH212

## STEP0
- HEAD (expected, actual): `437b933caa2ab39f2e68739c390f9240540a5a6b` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at stable freeze):
  - `PUSH212-AUDIT.md` (4557 B, absent vs HEAD)
  - `scripts/test-push212.py` (10883 B, absent vs HEAD)
  - `STATUS119-AUDIT.md` (46004 B, absent vs HEAD)
  - `scripts/test-status119.py` (16947 B, absent vs HEAD)
  - `RELEASE113-AUDIT.md` (28009 B, absent vs HEAD)
  - `scripts/test-release113.py` (15645 B, absent vs HEAD)
  - `HEALTH139-AUDIT.md` (23660 B, absent vs HEAD)
  - `scripts/test-health139.py` (5862 B, absent vs HEAD)
  - `ASSETS126-AUDIT.md` (36114 B, absent vs HEAD)
  - `scripts/test-assets126.py` (18954 B, absent vs HEAD)
  - `TMPIMAGE114-AUDIT.md` (19865 B, absent vs HEAD)
  - `scripts/test-tmpimage114.py` (5010 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen in excluded lanes (`RELEASE123-AUDIT.md` 28618 B poll0 then 28629 B poll1-poll4, `scripts/test-release123.py` absent poll0 then present poll1 15995 B, `STATUS122-AUDIT.md` 50729 B poll0 then 50790 B poll1-poll4, `scripts/test-status122.py` 17488 B poll0 then 17447 B poll1-poll4, `TMPIMAGE149-AUDIT.md` / `scripts/test-tmpimage149.py` absent poll0 then present poll1 21044 B / 5265 B, `acpi/HANGSYNTH111-AUDIT.md` 58877 B poll0-poll3 then 62400 B poll4, `scripts/test-hangsynth111.py` 11289 B poll0-poll3 then 11564 B poll4), so polled: poll0 2026-12-12T06:48:52+0200, poll1 2026-12-12T06:49:10+0200, poll2 2026-12-12T06:49:26+0200, poll3 2026-12-12T06:49:40+0200, poll4 2026-12-12T06:49:53+0200 (all 12 candidate sizes/hashes unchanged on re-derive poll0-poll4, 231510 B total), so stable freeze poll4 governs. Actual list governs. No ambiguity.
- Total committed blobs 231510 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll4), not staged: `STATUS122-AUDIT.md` (50790 B), `scripts/test-status122.py` (17447 B), `RELEASE123-AUDIT.md` (28629 B), `scripts/test-release123.py` (15995 B), `acpi/HANGSYNTH111-AUDIT.md` (62400 B), `scripts/test-hangsynth111.py` (11564 B), `ASSETS145-AUDIT.md` (40496 B), `scripts/test-assets145.py` (32418 B), `TMPIMAGE149-AUDIT.md` (21044 B), `scripts/test-tmpimage149.py` (5265 B), `STOCKREADY27-AUDIT.md` (9020 B), `scripts/test-stockready27.py` (9111 B). Tree-scoped tokens are only these present lanes (`STATUS122`, `RELEASE123`, `HANGSYNTH111`, `ASSETS145`, `TMPIMAGE149`, `STOCKREADY27`); root `HANGSYNTH111-AUDIT.md` absent at freeze poll4, `acpi/HANGSYNTH111-AUDIT.md` present, so lane token tree-scoped. Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, 231510 B).
- Commit: `009c477a449a1fbaadc9e71482cc885f16ab98ff`
  - Subject: `work: push212 record, status119, release113, health139, assets126, tmpimage114`
  - Parent: `437b933caa2ab39f2e68739c390f9240540a5a6b`
  - Diff: exactly 12 files, 231510 B, 2923 insertions, 0 deletions.
- Push: no-force, `437b933..009c477 main`. `git ls-remote origin HEAD` == `009c477a449a1fbaadc9e71482cc885f16ab98ff` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push213.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes incl. `HANGSYNTH111` + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 231510 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push213.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push213-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push213-run1.log`.
- Scratch `tmp/phase-push213/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push213-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH213-AUDIT.md` (this file)
- `scripts/test-push213.py`
- `logs/phase-push213-step0.log`, `logs/phase-push213-seed.log`, `logs/phase-push213-run1.log`, `logs/phase-push213-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
