# PUSH333 — commit+push since PUSH332

## STEP0
- HEAD (expected, actual): `5cde681d6c1c01f8625ed87e625ce0d644ead12a` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified vs HEAD):
  - `PUSH332-AUDIT.md` (4885 B, absent vs HEAD)
  - `scripts/test-push332.py` (11423 B, absent vs HEAD)
  - `STATUS232-AUDIT.md` (53336 B, absent vs HEAD)
  - `scripts/test-status232.py` (16831 B, absent vs HEAD)
  - `RELEASE233-AUDIT.md` (29549 B, absent vs HEAD)
  - `scripts/test-release233.py` (14467 B, absent vs HEAD)
  - `HEALTH259-AUDIT.md` (18171 B, absent vs HEAD)
  - `scripts/test-health259.py` (5545 B, absent vs HEAD)
  - `ASSETS246-AUDIT.md` (39777 B, absent vs HEAD)
  - `scripts/test-assets246.py` (28602 B, absent vs HEAD)
  - `TMPIMAGE234-AUDIT.md` (22178 B, absent vs HEAD)
  - `scripts/test-tmpimage234.py` (4226 B, absent vs HEAD)
- Candidates checked: 12 expected, 12 derived at final STEP0. Transient probes seen: excluded lanes appeared/grew during polling (`acpi/HANGSYNTH219-AUDIT.md`, `scripts/test-hangsynth219.py`, `ASSETS314-AUDIT.md`, `scripts/test-assets314.py`); polled 5×12 s and re-derived. `STATUS232` pair was absent at first polls, `STATUS232-AUDIT.md` appeared (53388 B) in a second 5×12 s poll while `scripts/test-status232.py` was still absent, then the pair settled (53336/16831 B), so a further 5×12 s stability poll showed all 12 candidates identical before restage; staged blobs == disk at commit. Final sizes above govern; no ambiguity. `scripts/pack-bootimg.py`/`scripts/make-gpt.py` present but live==HEAD at STEP0 (unmodified), so not derived. Actual list governs.
- Total committed blobs 248990 B < 1 MiB.

## Exclusions (final STEP0 actual)
- Present on disk at final STEP0, not staged: `RELEASE292-AUDIT.md`, `scripts/test-release292.py`, `acpi/HANGSYNTH219-AUDIT.md`, `scripts/test-hangsynth219.py`, `ASSETS314-AUDIT.md`, `scripts/test-assets314.py`, `TMPIMAGE334-AUDIT.md`, `scripts/test-tmpimage334.py`, `FUZZ3-AUDIT.md`, `scripts/test-fuzz3.py`, `SHAFIX110-AUDIT.md`, `scripts/test-shafix110.py` (12 lane files; 6 lanes present at final STEP0). Present lane tokens tree-scoped (`RELEASE292`, `HANGSYNTH219`, `ASSETS314`, `TMPIMAGE334`, `FUZZ3`, `SHAFIX110`). `STATUS232` is a whitelist lane in this push (candidate present at final STEP0 + commit subject), so its token is diff-included by design and exempt from exclusion tokens; actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (set verified before commit; no excluded, <1 MiB, 248990 B).
- Commit: `45f930a234a6776dfc14f185b738e604ccb5483a`
  - Subject: `work: push332 record, status232, release233, health259, assets246, tmpimage234`
  - Parent: `5cde681d6c1c01f8625ed87e625ce0d644ead12a`
  - Diff: exactly 12 files, 248990 B, 2347 insertions.
- Push: no-force, `5cde681..45f930a main -> main`. `git ls-remote origin HEAD` == `45f930a234a6776dfc14f185b738e604ccb5483a` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `6d9324b99e205fc409ffd11a3069036d73afcfbfae326755e674e4143f57c057`
- `scripts/pack-bootimg.py`: `d57095fd35e75989a452451f036aea68aa5b577926cf1091f9fd08020533845a` (STEP0 LIVE, unchanged)
- `scripts/make-gpt.py`: `703006c05d3e121f4018a57ce48a404b1461d92832957f4a302c352a08bad6e0` (STEP0 LIVE, unchanged)
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push333.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, excluded lanes + ASSERTSCAN/HOLDs in diff; `STATUS232` whitelist-in-diff by design), blobs ≤1 MiB total 248990 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push333.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push333-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push333-pass.log`.
- Scratch `tmp/phase-push333/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push333-cleanup.log`, `logs/phase-push333-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH333-AUDIT.md` (this file)
- `scripts/test-push333.py`
- `logs/phase-push333-seed.log`, `logs/phase-push333-pass.log`, `logs/phase-push333-cleanup.log`, `logs/phase-push333-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
