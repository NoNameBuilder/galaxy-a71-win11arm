# PUSH332 — commit+push since PUSH331

## STEP0
- HEAD (expected, actual): `026ef168f671ea580af0f823b48f5d2f673b2926` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified vs HEAD):
  - `PUSH331-AUDIT.md` (4568 B, absent vs HEAD)
  - `scripts/test-push331.py` (11189 B, absent vs HEAD)
  - `STATUS231-AUDIT.md` (52919 B, absent vs HEAD)
  - `scripts/test-status231.py` (16541 B, absent vs HEAD)
  - `RELEASE232-AUDIT.md` (29422 B, absent vs HEAD)
  - `scripts/test-release232.py` (14441 B, absent vs HEAD)
  - `HEALTH258-AUDIT.md` (16333 B, absent vs HEAD)
  - `scripts/test-health258.py` (5122 B, absent vs HEAD)
  - `ASSETS245-AUDIT.md` (39765 B, absent vs HEAD)
  - `scripts/test-assets245.py` (28895 B, absent vs HEAD)
  - `TMPIMAGE233-AUDIT.md` (21385 B, absent vs HEAD)
  - `scripts/test-tmpimage233.py` (4067 B, absent vs HEAD)
- Candidates checked: 12 expected, 12 derived at final STEP0. Transient probes seen: excluded lanes appeared during polling (`scripts/test-tmpimage331.py`, then `SHAFIX109`, `acpi/HANGSYNTH218-AUDIT.md`, `RELEASE291-AUDIT.md`); polled 5×12 s and re-derived. `STATUS231` pair still grew after that poll (50610→52919 B audit), so a further 5×12 s stability poll showed all 12 candidates identical (sizes/mtimes) before restage; staged blobs == disk at commit. Final sizes above govern; no ambiguity. `scripts/pack-bootimg.py`/`scripts/make-gpt.py` present but live==HEAD at STEP0 (unmodified), so not derived. Actual list governs.
- Total committed blobs 244647 B < 1 MiB.

## Exclusions (final STEP0 actual)
- Present on disk at final STEP0, not staged: `RELEASE291-AUDIT.md`, `scripts/test-release291.py`, `acpi/HANGSYNTH218-AUDIT.md`, `scripts/test-hangsynth218.py`, `ASSETS311-AUDIT.md`, `scripts/test-assets311.py`, `TMPIMAGE331-AUDIT.md`, `scripts/test-tmpimage331.py`, `SHAFIX109-AUDIT.md`, `scripts/test-shafix109.py` (`FUZZ3-AUDIT.md` and `scripts/test-fuzz3.py` absent at final STEP0) (10 lane files; 5 lanes present at final STEP0). Present lane tokens tree-scoped (`RELEASE291`, `HANGSYNTH218`, `ASSETS311`, `TMPIMAGE331`, `SHAFIX109`). Other hard lane diff-scoped (`FUZZ3`). `STATUS231` is a whitelist lane in this push (candidate present at final STEP0 + commit subject), so its token is diff-included by design and exempt from exclusion tokens; actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (set verified before commit; no excluded, <1 MiB, 244647 B).
- Commit: `5cde681d6c1c01f8625ed87e625ce0d644ead12a`
  - Subject: `work: push331 record, status231, release232, health258, assets245, tmpimage233`
  - Parent: `026ef168f671ea580af0f823b48f5d2f673b2926`
  - Diff: exactly 12 files, 244647 B, 2316 insertions.
- Push: no-force, `026ef16..5cde681 main -> main`. `git ls-remote origin HEAD` == `5cde681d6c1c01f8625ed87e625ce0d644ead12a` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `6d9324b99e205fc409ffd11a3069036d73afcfbfae326755e674e4143f57c057`
- `scripts/pack-bootimg.py`: `d57095fd35e75989a452451f036aea68aa5b577926cf1091f9fd08020533845a` (STEP0 LIVE, unchanged)
- `scripts/make-gpt.py`: `703006c05d3e121f4018a57ce48a404b1461d92832957f4a302c352a08bad6e0` (STEP0 LIVE, unchanged)
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push332.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, excluded lanes + ASSERTSCAN/HOLDs in diff; `STATUS231` whitelist-in-diff by design), blobs ≤1 MiB total 244647 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push332.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push332-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push332-pass.log`.
- Scratch `tmp/phase-push332/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push332-cleanup.log`, `logs/phase-push332-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH332-AUDIT.md` (this file)
- `scripts/test-push332.py`
- `logs/phase-push332-seed.log`, `logs/phase-push332-pass.log`, `logs/phase-push332-cleanup.log`, `logs/phase-push332-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
