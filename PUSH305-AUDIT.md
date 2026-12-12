# PUSH305 — commit+push since PUSH304

## STEP0
- HEAD (expected, actual): `23b1aab30056216d645b9d2b0308b74334e4c622` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD):
  - `PUSH304-AUDIT.md` (4626 B, absent vs HEAD)
  - `scripts/test-push304.py` (10628 B, absent vs HEAD)
  - `STATUS206-AUDIT.md` (55204 B, absent vs HEAD)
  - `scripts/test-status206.py` (18456 B, absent vs HEAD)
  - `RELEASE205-AUDIT.md` (30578 B, absent vs HEAD)
  - `scripts/test-release205.py` (14760 B, absent vs HEAD)
  - `HEALTH231-AUDIT.md` (16701 B, absent vs HEAD)
  - `scripts/test-health231.py` (4959 B, absent vs HEAD)
  - `ASSETS218-AUDIT.md` (29706 B, absent vs HEAD)
  - `scripts/test-assets218.py` (14574 B, absent vs HEAD)
  - `TMPIMAGE206-AUDIT.md` (22931 B, absent vs HEAD)
  - `scripts/test-tmpimage206.py` (5469 B, absent vs HEAD)
- Candidates checked: 12 expected candidates, 12 derived. Transient probe seen: initial derive `scripts/test-status206.py` missing, `STATUS206-AUDIT.md` 54783 B; test then appeared; 5x12s polls 0-4 whitelist 12/12 stable (size+sha+mtime unchanged) at final 55204/18456 B (`logs/phase-push305-probe-poll.log`). Polled 5x12s stability re-derive; re-derived total governs. Actual list governs; no ambiguity at freeze/stagecheck.
- Total committed blobs 228592 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at final STEP0 re-derive, not staged: `RELEASE246-AUDIT.md`, `scripts/test-release246.py`, `ASSETS271-AUDIT.md` (`scripts/test-assets271.py` missing), `PHONEREADY51-AUDIT.md`, `scripts/test-phoneready51.py` (5 lane files; 3 lanes present at re-derive). Present lane tokens tree-scoped (`RELEASE246`, `ASSETS271`, `PHONEREADY51`). `HANGSYNTH193`/`TMPIMAGE284` absent all polls, diff-scoped only. `STATUS206` is a whitelist candidate in PUSH305, not an excluded lane. Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (set verified before commit; staged blob sizes == probe, disk==staged, no excluded, <1 MiB, 228592 B; `logs/phase-push305-stagecheck.log`).
- Commit: `b05a20147283bc93b26ea093abdf3135f4655439`
  - Subject: `work: push304 record, status206, release205, health231, assets218, tmpimage206`
  - Parent: `23b1aab30056216d645b9d2b0308b74334e4c622`
  - Diff: exactly 12 files, 228592 B, 2268 insertions.
- Push: no-force, `23b1aab..b05a201 main -> main`. `git ls-remote origin HEAD` == `b05a20147283bc93b26ea093abdf3135f4655439` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push305.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 228592 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push305.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push305-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push305-harness.log`.
- Scratch `tmp/phase-push305/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push305-cleanup.log`, `logs/phase-push305-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH305-AUDIT.md` (this file)
- `scripts/test-push305.py`
- `logs/phase-push305-probe-poll.log`, `logs/phase-push305-stagecheck.log`, `logs/phase-push305-commit.log`, `logs/phase-push305-push.log`, `logs/phase-push305-seed.log`, `logs/phase-push305-harness.log`, `logs/phase-push305-cleanup.log`, `logs/phase-push305-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
