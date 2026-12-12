# PUSH330 — commit+push since PUSH329

## STEP0
- HEAD (expected, actual): `b66290756450194eda76a20b304e438bd7e4caad` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 14 files (12 absent vs HEAD, 2 modified vs HEAD):
  - `PUSH329-AUDIT.md` (4410 B, absent vs HEAD)
  - `scripts/test-push329.py` (10582 B, absent vs HEAD)
  - `STATUS229-AUDIT.md` (69293 B, absent vs HEAD)
  - `scripts/test-status229.py` (17072 B, absent vs HEAD)
  - `RELEASE230-AUDIT.md` (29305 B, absent vs HEAD)
  - `scripts/test-release230.py` (14416 B, absent vs HEAD)
  - `HEALTH256-AUDIT.md` (16616 B, absent vs HEAD)
  - `scripts/test-health256.py` (4965 B, absent vs HEAD)
  - `ASSETS243-AUDIT.md` (38974 B, absent vs HEAD)
  - `scripts/test-assets243.py` (27535 B, absent vs HEAD)
  - `TMPIMAGE231-AUDIT.md` (21016 B, absent vs HEAD)
  - `scripts/test-tmpimage231.py` (4019 B, absent vs HEAD)
  - `scripts/pack-bootimg.py` (12113 B, modified vs HEAD — FUZZFIX2 code file, includable per STEP0 actual list)
  - `scripts/make-gpt.py` (3090 B, modified vs HEAD — FUZZFIX2 code file, includable per STEP0 actual list)
- Candidates checked: 12 expected, 12 derived (all present at final STEP0), plus 2 modified FUZZFIX2 code files derived = 14. Transient probe seen (excluded lane `RELEASE288-AUDIT.md` materialising pre-poll, `scripts/test-release288.py` by poll0; `STATUS229-AUDIT.md` appeared poll0→poll1, `scripts/test-status229.py` by poll3); polled ≤5×12s (poll0–poll5). Candidates settled by poll3 and stable through poll5; excluded lanes present and stable from poll0; `scripts/pack-bootimg.py`/`scripts/make-gpt.py` modified-stable on every poll. Re-derived list above governs; no ambiguity after polling. Actual list governs.
- Total committed blobs 273406 B < 1 MiB.

## Exclusions (final STEP0 actual, after polling)
- Present on disk at final STEP0, not staged: `RELEASE288-AUDIT.md`, `scripts/test-release288.py`, `ASSETS308-AUDIT.md`, `scripts/test-assets308.py`, `TMPIMAGE327-AUDIT.md`, `scripts/test-tmpimage327.py`, `acpi/HANGSYNTH216-AUDIT.md`, `scripts/test-hangsynth216.py` (`FUZZFIX2-AUDIT.md` and `scripts/test-fuzzfix2.py` absent at final STEP0) (8 lane files; 4 lanes present at final STEP0). Present lane tokens tree-scoped (`RELEASE288`, `ASSETS308`, `TMPIMAGE327`, `HANGSYNTH216`). Other hard lanes diff-scoped (`FUZZFIX2`). `STATUS229` is a whitelist lane in this push (candidate present at final STEP0 + commit subject), so its token is diff-included by design and exempt from exclusion tokens; `FUZZFIX2` `scripts/pack-bootimg.py`/`scripts/make-gpt.py` code files are whitelist by STEP0 actual (modified vs HEAD) while the `FUZZFIX2` lane token remains diff-excluded (no FUZZFIX2-named path in diff); actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <14 derived whitelist>` only. Staged set == STEP0 whitelist (set verified before commit; no excluded, <1 MiB, 273406 B).
- Commit: `44ab9709d1d72e7c549d85a1fddbdb107a457a10`
  - Subject: `work: push329 record, status229, release230, health256, assets243, tmpimage231`
  - Parent: `b66290756450194eda76a20b304e438bd7e4caad`
  - Diff: exactly 14 files, 273406 B, 2451 insertions, 29 deletions.
- Push: no-force, `b662907..44ab970 main -> main`. `git ls-remote origin HEAD` == `44ab9709d1d72e7c549d85a1fddbdb107a457a10` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `6d9324b99e205fc409ffd11a3069036d73afcfbfae326755e674e4143f57c057`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push330.py` (stdlib only): whitelist in commit/HEAD tree 14/14, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, excluded lanes + ASSERTSCAN/HOLDs in diff; `STATUS229` whitelist-in-diff by design, FUZZFIX2 code files whitelist-in-diff), blobs ≤1 MiB total 273406 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push330.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push330-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push330-pass.log`.
- Scratch `tmp/phase-push330/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push330-cleanup.log`, `logs/phase-push330-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH330-AUDIT.md` (this file)
- `scripts/test-push330.py`
- `logs/phase-push330-seed.log`, `logs/phase-push330-pass.log`, `logs/phase-push330-cleanup.log`, `logs/phase-push330-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
