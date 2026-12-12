# PUSH244 — commit+push since PUSH243

## STEP0
- HEAD (expected, actual): `43511cb63f493157bea60e95539d6c957073e8ad` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at freeze):
  - `PUSH243-AUDIT.md` (4428 B, absent vs HEAD)
  - `scripts/test-push243.py` (10750 B, absent vs HEAD)
  - `STATUS150-AUDIT.md` (53495 B, absent vs HEAD)
  - `scripts/test-status150.py` (16568 B, absent vs HEAD)
  - `RELEASE144-AUDIT.md` (27063 B, absent vs HEAD)
  - `scripts/test-release144.py` (14847 B, absent vs HEAD)
  - `HEALTH170-AUDIT.md` (20473 B, absent vs HEAD)
  - `scripts/test-health170.py` (4704 B, absent vs HEAD)
  - `ASSETS157-AUDIT.md` (55169 B, absent vs HEAD)
  - `scripts/test-assets157.py` (43899 B, absent vs HEAD)
  - `TMPIMAGE145-AUDIT.md` (20240 B, absent vs HEAD)
  - `scripts/test-tmpimage145.py` (5128 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen (pre-poll initial probes had `scripts/test-status151.py`, `scripts/test-release165.py` and the `PHONEREADY33` pair absent, moments later present; formal polls poll0–poll2 ×12s, ≤5 authorized, used 3: candidates identical poll0–poll2, poll0 excluded 10 files with `acpi/HANGSYNTH139-AUDIT.md` absent, poll1–poll2 +`acpi/HANGSYNTH139-AUDIT.md` (11 excluded files, `scripts/test-hangsynth139.py` still absent)), so freeze poll2 governs (all 12 candidate sizes/hashes identical poll0–poll2, 276764 B total). Actual list governs. No ambiguity.
- Total committed blobs 276764 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll2), not staged: `STATUS151-AUDIT.md`, `scripts/test-status151.py`, `RELEASE165-AUDIT.md`, `scripts/test-release165.py`, `acpi/HANGSYNTH139-AUDIT.md`, `ASSETS188-AUDIT.md`, `scripts/test-assets188.py`, `TMPIMAGE195-AUDIT.md`, `scripts/test-tmpimage195.py`, `PHONEREADY33-AUDIT.md`, `scripts/test-phoneready33.py` (11 files). `scripts/test-hangsynth139.py` absent at freeze poll2. Present lane tokens tree-scoped (`STATUS151`, `RELEASE165`, `HANGSYNTH139`, `ASSETS188`, `TMPIMAGE195`, `PHONEREADY33`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, 276764 B).
- Commit: `49b2ba07352a89f295970abaac9808fe93c69c1d`
  - Subject: `work: push243 record, status150, release144, health170, assets157, tmpimage145`
  - Parent: `43511cb63f493157bea60e95539d6c957073e8ad`
  - Diff: exactly 12 files, 276764 B, 2940 insertions, 0 deletions.
- Push: no-force, `43511cb..49b2ba0 main`. `git ls-remote origin HEAD` == `49b2ba07352a89f295970abaac9808fe93c69c1d` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push244.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 276764 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push244.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push244-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push244-run1.log`.
- Scratch `tmp/phase-push244/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push244-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH244-AUDIT.md` (this file)
- `scripts/test-push244.py`
- `logs/phase-push244-probe.log`, `logs/phase-push244-seed.log`, `logs/phase-push244-run1.log`, `logs/phase-push244-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
