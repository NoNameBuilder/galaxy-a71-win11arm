# PUSH163 — commit+push since PUSH162

## STEP0
- HEAD (expected, actual): `cc38b5bb577b829aeac3ee33512d49beff0aa393` — match at STEP0 and at staging freeze.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 13 files (13 absent vs HEAD):
  - `PUSH162-AUDIT.md` (4101 B, absent vs HEAD)
  - `scripts/test-push162.py` (10260 B, absent vs HEAD)
  - `STATUS70-AUDIT.md` (51587 B, absent vs HEAD)
  - `scripts/test-status70.py` (17077 B, absent vs HEAD)
  - `RELEASE62-AUDIT.md` (29037 B, absent vs HEAD)
  - `scripts/test-release62.py` (16077 B, absent vs HEAD)
  - `ASSETS76-AUDIT.md` (19434 B, absent vs HEAD)
  - `scripts/test-assets76.py` (14451 B, absent vs HEAD)
  - `TMPIMAGE64-AUDIT.md` (18275 B, absent vs HEAD)
  - `scripts/test-tmpimage64.py` (4357 B, absent vs HEAD)
  - `acpi/HANGSYNTH60-AUDIT.md` (34573 B, absent vs HEAD)
  - `scripts/test-hangsynth60.py` (14981 B, absent vs HEAD)
  - `SHAFIX58-AUDIT.md` (6148 B, absent vs HEAD)
- Candidates checked: 12 core expected; `HEALTH90-AUDIT.md` + `scripts/test-health90.py` absent on disk at STEP0 (health lane paused), so 10 core derived. `SHAFIX58-AUDIT.md` present at STEP0, so the `acpi/HANGSYNTH60-AUDIT.md` + `scripts/test-hangsynth60.py` + `SHAFIX58-AUDIT.md` trio is included per STEP0 rule. Derived whitelist = 13. No ambiguity at freeze (all 13 hash-stable over 5 s after one transient `scripts/test-release62.py` edit during the initial probe; HEAD unchanged).
- Total committed blobs 240358 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0, not staged: `ASSETS78-AUDIT.md`, `scripts/test-assets78.py`, `acpi/HANGSYNTH62-AUDIT.md`. STATUS71, RELEASE63, TMPIMAGE73, PITGATE9 lane audit/script files absent at STEP0. All excluded lane tokens (`STATUS71`, `RELEASE63`, `HANGSYNTH62`, `ASSETS78`, `TMPIMAGE73`, `PITGATE9`) are token-checked in tree/diff as scoped.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), `ASSERTSCANFIX-AUDIT.md` (tracked), `scripts/test-assertscan.py` (tracked), HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <13 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blobs == disk, no excluded, <1 MiB).
- Commit: `9c3d5ffa410b84f2a90885fe2502bff4c666758b`
  - Subject: `work: push162 record, status70, release62, assets76, tmpimage64`
  - Parent: `cc38b5bb577b829aeac3ee33512d49beff0aa393`
  - Diff: exactly 13 files, 240358 B, 3243 insertions.
- Push: no-force, `cc38b5b..9c3d5ff main -> main`. `git ls-remote origin HEAD` == `9c3d5ffa410b84f2a90885fe2502bff4c666758b` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push163.py` (stdlib only): whitelist in commit/HEAD tree 13/13, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 240358 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push163.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push163-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push163-pass.log`.
- Scratch `tmp/phase-push163/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push163-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH163-AUDIT.md` (this file)
- `scripts/test-push163.py`
- `logs/phase-push163-seed.log`, `logs/phase-push163-pass.log`, `logs/phase-push163-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
