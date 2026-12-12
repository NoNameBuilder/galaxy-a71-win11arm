# PUSH124 — commit+push since PUSH123

## STEP0
- HEAD (expected, actual): `b8e4ece84c0993c56f4427569741788a10cbe5e0` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 11 files, 130717 B (10 absent vs HEAD + 1 modified):
  - `PUSH123-AUDIT.md` (3493 B)
  - `scripts/test-push123.py` (9766 B)
  - `GUIDE45-AUDIT.md` (8622 B)
  - `scripts/test-guide45.py` (4180 B)
  - `BISECT-PROTOCOL.md` (37320 B, modified vs HEAD)
  - `HEALTH59-AUDIT.md` (14974 B)
  - `scripts/test-health59.py` (3024 B)
  - `ASSETS37-AUDIT.md` (16495 B)
  - `scripts/test-assets37.py` (12268 B)
  - `TMPIMAGE26-AUDIT.md` (16813 B)
  - `scripts/test-tmpimage26.py` (3762 B)
- Total 130717 B < 1 MiB. No ambiguity.
- Candidates present but NOT derived: `STATUS40-AUDIT.md` + `scripts/test-status40.py` tracked clean vs STEP0 HEAD (already in HEAD tree).
- `scripts/test-bisectproto.py`: tracked clean at first STEP0 check, later modified in-flight (SHAFIX52); `SHAFIX52-AUDIT.md` absent at STEP0 → HARD EXCLUDE per instruction, not staged. Actual: excluded.

## Exclusions (STEP0 actual)
- Present on disk at STEP0, not staged (12 files): `STATUS41-AUDIT.md`, `scripts/test-status41.py`, `RELEASE32-AUDIT.md`, `scripts/test-release32.py`, `ASSETS38-AUDIT.md`, `scripts/test-assets38.py`, `HEALTH60-AUDIT.md`, `scripts/test-health60.py`, `TMPIMAGE27-AUDIT.md`, `scripts/test-tmpimage27.py`, `acpi/HANGSYNTH36-AUDIT.md`, `scripts/test-hangsynth36.py`.
- Absent at STEP0: STATUS42 pair, HANGSYNTH37 pair, TMPIMAGE28 pair.
- Tracked modified, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`, plus `scripts/test-bisectproto.py` above.
- Also excluded: `config/a71.env` (present on disk, not in tree), `vendor/**`, `out/**`, `tmp/**`, `logs/**`.

## Commit + push
- Staged: `git add --sparse -- <11 derived whitelist>` only. Staged list == STEP0 whitelist (verified before commit; no excluded, <1 MiB).
- Commit: `3e1bd6fa3311565dfdea996cb86f5771c17e11ce`
  - Subject: `work: guide45 BISECT AP fold, push123 record, health59 clean, assets37, status40`
  - Parent: `b8e4ece84c0993c56f4427569741788a10cbe5e0`
  - Diff: exactly 11 files, 130717 B, 1816 insertions, 6 deletions.
- Push: no-force, `b8e4ece..3e1bd6f HEAD -> main`. `git ls-remote origin HEAD` == `3e1bd6fa3311565dfdea996cb86f5771c17e11ce` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push124.py` (stdlib only): whitelist in commit/HEAD tree 11/11, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree+diff), blobs ≤1 MiB total 130717 B, remote==HEAD, commit parent/subject/ancestor, bisectproto/status40 not in diff.
- Seed: `python3 scripts/test-push124.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push124-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push124-pass.log`.
- Scratch `tmp/phase-push124/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push124-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH124-AUDIT.md` (this file)
- `scripts/test-push124.py`
- `logs/phase-push124-seed.log`, `logs/phase-push124-pass.log`, `logs/phase-push124-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
