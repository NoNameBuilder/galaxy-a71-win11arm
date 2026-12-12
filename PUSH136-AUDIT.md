# PUSH136 — commit+push since PUSH135

## STEP0
- HEAD (expected, actual): `21f52228c47fe68576884334584304d372cc4968` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 10 files, 140096 B (10 absent vs HEAD):
  - `PUSH135-AUDIT.md` (3890 B, absent vs HEAD)
  - `scripts/test-push135.py` (9742 B, absent vs HEAD)
  - `RELEASE37-AUDIT.md` (36183 B, absent vs HEAD)
  - `scripts/test-release37.py` (26687 B, absent vs HEAD)
  - `HEALTH65-AUDIT.md` (15046 B, absent vs HEAD)
  - `scripts/test-health65.py` (3453 B, absent vs HEAD)
  - `TMPIMAGE35-AUDIT.md` (18013 B, absent vs HEAD)
  - `scripts/test-tmpimage35.py` (4527 B, absent vs HEAD)
  - `TMPIMAGE37-AUDIT.md` (18083 B, absent vs HEAD)
  - `scripts/test-tmpimage37.py` (4472 B, absent vs HEAD)
- Candidates checked: 12. `ASSETS45-AUDIT.md` + `scripts/test-assets45.py` present on disk but tracked unmodified vs HEAD (`git status` clean), so not absent-or-modified and not derived. All other 10 candidates derived. No ambiguity in candidate derivation.
- Total 140096 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0, not staged (12 lane files): `STATUS47-AUDIT.md`, `scripts/test-status47.py`, `acpi/HANGSYNTH41-AUDIT.md`, `scripts/test-hangsynth41.py`, `ASSETS48-AUDIT.md`, `scripts/test-assets48.py`, `TMPIMAGE39-AUDIT.md`, `scripts/test-tmpimage39.py`, `PITGATE3-AUDIT.md`, `scripts/test-pitgate3.py`, `DEVSESS5-AUDIT.md`, `scripts/test-devsess5.py`.
- RELEASE38, HANGSYNTH42, ASSETS49, TMPIMAGE40: no root lane files at STEP0 (RELEASE38/ASSETS49 logs only if any, HANGSYNTH42/TMPIMAGE40 none found). Token-checked in tree/diff anyway.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), `scripts/test-assertscan.py` (tracked), `ASSERTSCANFIX-AUDIT.md` (tracked, ASSERTSCAN-token-covered), HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `ASSETS45-AUDIT.md`, `scripts/test-assets45.py` (tracked unmodified, already in HEAD tree), `config/a71.env` (present on disk, not in HEAD tree), `vendor/**`, `out/**`, `tmp/**`, `logs/**`.

## Commit + push
- Staged: `git add --sparse -- <10 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB).
- Commit: `c7a74b7612ad88c2dc9dca0f94d50ef3b5e1a77d`
  - Subject: `work: push135 record, release37, health65 clean, assets45, tmpimage35/37`
  - Parent: `21f52228c47fe68576884334584304d372cc4968`
  - Diff: exactly 10 files, 140096 B, 2443 insertions.
- Push: no-force, `21f5222..c7a74b7 main -> main`. `git ls-remote origin HEAD` == `c7a74b7612ad88c2dc9dca0f94d50ef3b5e1a77d` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push136.py` (stdlib only): whitelist in commit/HEAD tree 10/10, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes in diff), blobs ≤1 MiB total 140096 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push136.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push136-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push136-pass.log`.
- Scratch `tmp/phase-push136/` removed, verified absent — `logs/phase-push136-cleanup.log`; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push136-postclean.log`.

## Deliverables (this lane, uncommitted)
- `PUSH136-AUDIT.md` (this file)
- `scripts/test-push136.py`
- `logs/phase-push136-pass.log`, `logs/phase-push136-seed.log`, `logs/phase-push136-postclean.log`, `logs/phase-push136-cleanup.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
