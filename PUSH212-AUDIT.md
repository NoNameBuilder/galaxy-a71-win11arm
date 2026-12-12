# PUSH212 — commit+push since PUSH211

## STEP0
- HEAD (expected, actual): `9b82943028066302ccad63b343d586807c9932da` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at stable freeze):
  - `PUSH211-AUDIT.md` (4612 B, absent vs HEAD)
  - `scripts/test-push211.py` (10929 B, absent vs HEAD)
  - `STATUS118-AUDIT.md` (43891 B, absent vs HEAD)
  - `scripts/test-status118.py` (15955 B, absent vs HEAD)
  - `RELEASE112-AUDIT.md` (27741 B, absent vs HEAD)
  - `scripts/test-release112.py` (15671 B, absent vs HEAD)
  - `HEALTH138-AUDIT.md` (21948 B, absent vs HEAD)
  - `scripts/test-health138.py` (5248 B, absent vs HEAD)
  - `ASSETS125-AUDIT.md` (39710 B, absent vs HEAD)
  - `scripts/test-assets125.py` (18681 B, absent vs HEAD)
  - `TMPIMAGE113-AUDIT.md` (19977 B, absent vs HEAD)
  - `scripts/test-tmpimage113.py` (4898 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen in excluded lanes (`STATUS121-AUDIT.md` 48714 B poll0-poll1 then 50608 B poll2-poll4, `scripts/test-status121.py` absent poll0-poll3 then present poll4, `ASSETS144-AUDIT.md` / `scripts/test-assets144.py` absent poll0-poll1 then present poll2, `TMPIMAGE148-AUDIT.md` absent poll0-poll2 then present poll3), so polled: poll0 2026-12-12T06:46:38+0200, poll1 2026-12-12T06:46:50+0200, poll2 2026-12-12T06:47:02+0200, poll3 2026-12-12T06:47:14+0200, poll4 2026-12-12T06:47:26+0200 (all 12 candidate sizes/hashes unchanged on re-derive poll0-poll4, 229261 B total), so stable freeze poll4 governs. Actual list governs. No ambiguity.
- Total committed blobs 229261 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll4), not staged: `STATUS121-AUDIT.md` (50608 B), `scripts/test-status121.py` (18233 B), `RELEASE121-AUDIT.md` (28826 B), `scripts/test-release121.py` (15784 B), `ASSETS144-AUDIT.md` (37523 B), `scripts/test-assets144.py` (31598 B), `TMPIMAGE148-AUDIT.md` (21103 B), `STOCKREADY26-AUDIT.md` (8814 B), `scripts/test-stockready26.py` (9052 B). Tree-scoped tokens are only these present lanes (`STATUS121`, `RELEASE121`, `ASSETS144`, `TMPIMAGE148`, `STOCKREADY26`); `TMPIMAGE148` test absent at freeze poll4, audit present, so lane token tree-scoped. `HANGSYNTH111` pair absent at freeze poll4, so diff-scoped only. Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, 229261 B).
- Commit: `437b933caa2ab39f2e68739c390f9240540a5a6b`
  - Subject: `work: push211 record, status118, release112, health138, assets125, tmpimage113`
  - Parent: `9b82943028066302ccad63b343d586807c9932da`
  - Diff: exactly 12 files, 229261 B, 2945 insertions, 0 deletions.
- Push: no-force, `9b82943..437b933 main`. `git ls-remote origin HEAD` == `437b933caa2ab39f2e68739c390f9240540a5a6b` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push212.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes incl. `HANGSYNTH111` + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 229261 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push212.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push212-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push212-run1.log`.
- Scratch `tmp/phase-push212/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push212-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH212-AUDIT.md` (this file)
- `scripts/test-push212.py`
- `logs/phase-push212-step0-poll.log`, `logs/phase-push212-seed.log`, `logs/phase-push212-run1.log`, `logs/phase-push212-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
