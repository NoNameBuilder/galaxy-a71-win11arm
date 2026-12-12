# PUSH227 — commit+push since PUSH226

## STEP0
- HEAD (expected, actual): `178e77456dd6293acb52d7cb56d6aca2bd24464a` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at freeze):
  - `PUSH226-AUDIT.md` (4420 B, absent vs HEAD)
  - `scripts/test-push226.py` (10538 B, absent vs HEAD)
  - `STATUS133-AUDIT.md` (45714 B, absent vs HEAD)
  - `scripts/test-status133.py` (17791 B, absent vs HEAD)
  - `RELEASE127-AUDIT.md` (29125 B, absent vs HEAD)
  - `scripts/test-release127.py` (16161 B, absent vs HEAD)
  - `HEALTH153-AUDIT.md` (18056 B, absent vs HEAD)
  - `scripts/test-health153.py` (3957 B, absent vs HEAD)
  - `ASSETS140-AUDIT.md` (48248 B, absent vs HEAD)
  - `scripts/test-assets140.py` (33099 B, absent vs HEAD)
  - `TMPIMAGE128-AUDIT.md` (20853 B, absent vs HEAD)
  - `scripts/test-tmpimage128.py` (5757 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen in excluded lanes (poll0 2026-12-12T07:26:31+02:00 `STATUS136`/`RELEASE144`/`ASSETS165`/`PHOTOREC27` absent, `TMPIMAGE172` present 21644+5022 B; poll2 2026-12-12T07:26:55+02:00 `STATUS136` audit appeared 51082 B, `ASSETS165` audit appeared 17989 B; poll3 2026-12-12T07:27:07+02:00 `STATUS136` 48360+15382 B, `RELEASE144` 27063+14847 B, `PHOTOREC27` audit 12762 B; poll4 2026-12-12T07:27:19+02:00 `STATUS136` script 15422 B, `PHOTOREC27` script appeared), so freeze poll4 2026-12-12T07:27:19+02:00 governs (all 12 candidate sizes/hashes unchanged across all polls poll0-poll4, 253719 B total). Actual list governs. No ambiguity.
- Total committed blobs 253719 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll4 2026-12-12T07:27:19+02:00), not staged: `STATUS136-AUDIT.md` (48360 B), `scripts/test-status136.py` (15422 B), `RELEASE144-AUDIT.md` (27063 B), `scripts/test-release144.py` (14847 B), `ASSETS165-AUDIT.md` (17989 B), `scripts/test-assets165.py` (5962 B), `TMPIMAGE172-AUDIT.md` (21644 B), `scripts/test-tmpimage172.py` (5022 B), `PHOTOREC27-AUDIT.md` (12762 B), `scripts/test-photorec27.py` (7424 B) (10 files). Present lane tokens tree-scoped (`STATUS136`, `RELEASE144`, `ASSETS165`, `TMPIMAGE172`, `PHOTOREC27`). `HANGSYNTH125` lane absent at freeze (diff-scoped only). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, 253719 B).
- Commit: `9a483dfe1cec786fc26dc355e25907ff7e03d99b`
  - Subject: `work: push226 record, status133, release127, health153, assets140, tmpimage128`
  - Parent: `178e77456dd6293acb52d7cb56d6aca2bd24464a`
  - Diff: exactly 12 files, 253719 B, 2828 insertions, 0 deletions.
- Push: no-force, `178e774..9a483df main`. `git ls-remote origin HEAD` == `9a483dfe1cec786fc26dc355e25907ff7e03d99b` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push227.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 253719 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push227.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push227-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push227-run1.log`.
- Scratch `tmp/phase-push227/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push227-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH227-AUDIT.md` (this file)
- `scripts/test-push227.py`
- `logs/phase-push227-step0.log`, `logs/phase-push227-seed.log`, `logs/phase-push227-run1.log`, `logs/phase-push227-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
