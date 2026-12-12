# PUSH216 — commit+push since PUSH215

## STEP0
- HEAD (expected, actual): `21075aadaf61351bb5a35ae4a086986483411e1b` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at stable freeze):
  - `PUSH215-AUDIT.md` (4768 B, absent vs HEAD)
  - `scripts/test-push215.py` (10939 B, absent vs HEAD)
  - `STATUS122-AUDIT.md` (50790 B, absent vs HEAD)
  - `scripts/test-status122.py` (17447 B, absent vs HEAD)
  - `RELEASE116-AUDIT.md` (28417 B, absent vs HEAD)
  - `scripts/test-release116.py` (15118 B, absent vs HEAD)
  - `HEALTH142-AUDIT.md` (16881 B, absent vs HEAD)
  - `scripts/test-health142.py` (3954 B, absent vs HEAD)
  - `ASSETS129-AUDIT.md` (38396 B, absent vs HEAD)
  - `scripts/test-assets129.py` (21046 B, absent vs HEAD)
  - `TMPIMAGE117-AUDIT.md` (19446 B, absent vs HEAD)
  - `scripts/test-tmpimage117.py` (4815 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen in excluded lanes (initial probe `STATUS125-AUDIT.md` 59395 B, `acpi/HANGSYNTH114-AUDIT.md` 54861 B, RELEASE128/ASSETS149 absent; poll0 2026-12-12T06:57:14+0200 / poll1 2026-12-12T06:57:27+0200 `STATUS125-AUDIT.md` 60089 B, `RELEASE128-AUDIT.md` 29160 B, `acpi/HANGSYNTH114-AUDIT.md` 56335 B, ASSETS149 absent; freeze-poll0 2026-12-12T06:57:33+0200 `scripts/test-status125.py` 21133 B, `scripts/test-release128.py` 16300 B, `scripts/test-hangsynth114.py` 10852 B present, ASSETS149 absent; freeze-poll1 2026-12-12T06:58:01+0200 `ASSETS149-AUDIT.md` 47640 B, `scripts/test-assets149.py` 36893 B appeared; freeze-poll2 2026-12-12T06:58:31+0200 same; fast freeze poll0 2026-12-12T06:59:43+0200 / poll1 2026-12-12T06:59:55+0200 identical candidates+excluded), so stable freeze poll1 2026-12-12T06:59:55+0200 governs (all 12 candidate sizes/hashes unchanged on re-derive across all polls, 232017 B total). Actual list governs. No ambiguity.
- Total committed blobs 232017 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll1 2026-12-12T06:59:55+0200), not staged: `ASSETS149-AUDIT.md` (47640 B), `RELEASE128-AUDIT.md` (29160 B), `STATUS125-AUDIT.md` (60089 B), `TMPIMAGE154-AUDIT.md` (22399 B), `acpi/HANGSYNTH114-AUDIT.md` (56335 B), `PITGATE23-AUDIT.md` (8625 B), `scripts/test-assets149.py` (36893 B), `scripts/test-hangsynth114.py` (10852 B), `scripts/test-pitgate23.py` (7574 B), `scripts/test-release128.py` (16300 B), `scripts/test-status125.py` (21133 B), `scripts/test-tmpimage154.py` (5854 B). Tree-scoped tokens are only these present lanes (`STATUS125`, `RELEASE128`, `HANGSYNTH114`, `ASSETS149`, `TMPIMAGE154`, `PITGATE23`); root `HANGSYNTH114-AUDIT.md` absent at freeze, `acpi/HANGSYNTH114-AUDIT.md` present, so lane token tree-scoped. Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, 232017 B).
- Commit: `15978e1ad645d28ea456b66d77dfd1746214739e`
  - Subject: `work: push215 record, status122, release116, health142, assets129, tmpimage117`
  - Parent: `21075aadaf61351bb5a35ae4a086986483411e1b`
  - Diff: exactly 12 files, 232017 B, 2884 insertions, 0 deletions.
- Push: no-force, `21075aa..15978e1 main`. `git ls-remote origin HEAD` == `15978e1ad645d28ea456b66d77dfd1746214739e` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push216.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes incl. `HANGSYNTH114` + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 232017 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push216.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push216-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push216-run1.log`.
- Scratch `tmp/phase-push216/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push216-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH216-AUDIT.md` (this file)
- `scripts/test-push216.py`
- `logs/phase-push216-step0.log`, `logs/phase-push216-seed.log`, `logs/phase-push216-run1.log`, `logs/phase-push216-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
