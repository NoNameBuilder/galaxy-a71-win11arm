# PUSH331 — commit+push since PUSH330

## STEP0
- HEAD (expected, actual): `44ab9709d1d72e7c549d85a1fddbdb107a457a10` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified vs HEAD):
  - `PUSH330-AUDIT.md` (5085 B, absent vs HEAD)
  - `scripts/test-push330.py` (11260 B, absent vs HEAD)
  - `STATUS230-AUDIT.md` (58405 B, absent vs HEAD)
  - `scripts/test-status230.py` (17208 B, absent vs HEAD)
  - `RELEASE231-AUDIT.md` (29629 B, absent vs HEAD)
  - `scripts/test-release231.py` (14448 B, absent vs HEAD)
  - `HEALTH257-AUDIT.md` (16094 B, absent vs HEAD)
  - `scripts/test-health257.py` (4981 B, absent vs HEAD)
  - `ASSETS244-AUDIT.md` (39689 B, absent vs HEAD)
  - `scripts/test-assets244.py` (28062 B, absent vs HEAD)
  - `TMPIMAGE232-AUDIT.md` (20639 B, absent vs HEAD)
  - `scripts/test-tmpimage232.py` (3931 B, absent vs HEAD)
- Candidates checked: 12 expected, 12 derived at final STEP0. No transient probe seen: all 12 present on first probe; re-derived identical (HEAD, count, sizes, sha prefixes) after 3 s; no polling needed. `scripts/pack-bootimg.py`/`scripts/make-gpt.py` present but live==HEAD at STEP0 (unmodified), so not derived. Re-derived list above governs; no ambiguity. Actual list governs.
- Total committed blobs 249431 B < 1 MiB.

## Exclusions (final STEP0 actual)
- Present on disk at final STEP0, not staged: `RELEASE289-AUDIT.md`, `scripts/test-release289.py`, `ASSETS310-AUDIT.md`, `scripts/test-assets310.py`, `TMPIMAGE330-AUDIT.md`, `scripts/test-tmpimage330.py`, `acpi/HANGSYNTH217-AUDIT.md`, `scripts/test-hangsynth217.py` (`FUZZ3-AUDIT.md` and `scripts/test-fuzz3.py` absent at final STEP0) (8 lane files; 4 lanes present at final STEP0). Present lane tokens tree-scoped (`RELEASE289`, `ASSETS310`, `TMPIMAGE330`, `HANGSYNTH217`). Other hard lanes diff-scoped (`FUZZ3`). `STATUS230` is a whitelist lane in this push (candidate present at final STEP0 + commit subject), so its token is diff-included by design and exempt from exclusion tokens; actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (set verified before commit; no excluded, <1 MiB, 249431 B).
- Commit: `026ef168f671ea580af0f823b48f5d2f673b2926`
  - Subject: `work: push330 record, status230, release231, health257, assets244, tmpimage232`
  - Parent: `44ab9709d1d72e7c549d85a1fddbdb107a457a10`
  - Diff: exactly 12 files, 249431 B, 2332 insertions.
- Push: no-force, `44ab970..026ef16 main -> main`. `git ls-remote origin HEAD` == `026ef168f671ea580af0f823b48f5d2f673b2926` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `6d9324b99e205fc409ffd11a3069036d73afcfbfae326755e674e4143f57c057`
- `scripts/pack-bootimg.py`: `d57095fd35e75989a452451f036aea68aa5b577926cf1091f9fd08020533845a` (STEP0 LIVE, unchanged)
- `scripts/make-gpt.py`: `703006c05d3e121f4018a57ce48a404b1461d92832957f4a302c352a08bad6e0` (STEP0 LIVE, unchanged)
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push331.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, excluded lanes + ASSERTSCAN/HOLDs in diff; `STATUS230` whitelist-in-diff by design), blobs ≤1 MiB total 249431 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push331.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push331-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push331-pass.log`.
- Scratch `tmp/phase-push331/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push331-cleanup.log`, `logs/phase-push331-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH331-AUDIT.md` (this file)
- `scripts/test-push331.py`
- `logs/phase-push331-seed.log`, `logs/phase-push331-pass.log`, `logs/phase-push331-cleanup.log`, `logs/phase-push331-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
