# PUSH304 — commit+push since PUSH303

## STEP0
- HEAD (expected, actual): `c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD):
  - `PUSH303-AUDIT.md` (4711 B, absent vs HEAD)
  - `scripts/test-push303.py` (10710 B, absent vs HEAD)
  - `STATUS205-AUDIT.md` (58186 B, absent vs HEAD)
  - `scripts/test-status205.py` (18369 B, absent vs HEAD)
  - `RELEASE204-AUDIT.md` (30692 B, absent vs HEAD)
  - `scripts/test-release204.py` (15078 B, absent vs HEAD)
  - `HEALTH230-AUDIT.md` (14827 B, absent vs HEAD)
  - `scripts/test-health230.py` (3991 B, absent vs HEAD)
  - `ASSETS217-AUDIT.md` (30325 B, absent vs HEAD)
  - `scripts/test-assets217.py` (14648 B, absent vs HEAD)
  - `TMPIMAGE205-AUDIT.md` (23130 B, absent vs HEAD)
  - `scripts/test-tmpimage205.py` (5426 B, absent vs HEAD)
- Candidates checked: 12 expected candidates, 12 derived. Transient probe seen: `STATUS205-AUDIT.md` + `scripts/test-status205.py` both missing at polls 0-2 (whitelist 10); poll 3 audit appeared 57826 B, test missing; poll 4 audit present, test missing; re-derive both present 57889/18369 B (12); audit then 58186 B sha `2d2351a03f7e` and extended stability 2x12s unchanged (mtime+sha+size) (12, 230093 B) and stagecheck (disk==staged==probe; `logs/phase-push304-stagecheck.log`). Polled 5x12s stability re-derive plus extended stability; re-derived total governs. Actual list governs; no ambiguity at freeze/stagecheck.
- Total committed blobs 230093 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0, not staged: `RELEASE244-AUDIT.md`, `scripts/test-release244.py`, `acpi/HANGSYNTH192-AUDIT.md` (`scripts/test-hangsynth192.py` absent), `ASSETS269-AUDIT.md`, `scripts/test-assets269.py`, `TMPIMAGE282-AUDIT.md`, `scripts/test-tmpimage282.py`, `DEVSESS51-AUDIT.md`, `scripts/test-devsess51.py` (9 lane files; 5 lanes present at STEP0). Present lane tokens tree-scoped (`RELEASE244`, `HANGSYNTH192`, `ASSETS269`, `TMPIMAGE282`, `DEVSESS51`). `STATUS205` absent at STEP0 polls 0-2 and a whitelist candidate after re-derive in PUSH304, not an excluded lane. Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (set verified before commit; staged blob sizes == probe, disk==staged, no excluded, <1 MiB, 230093 B; `logs/phase-push304-stagecheck.log`).
- Commit: `23b1aab30056216d645b9d2b0308b74334e4c622`
  - Subject: `work: push303 record, status205, release204, health230, assets217, tmpimage205`
  - Parent: `c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea`
  - Diff: exactly 12 files, 230093 B, 2280 insertions.
- Push: no-force, `c9a00b1..23b1aab main -> main`. `git ls-remote origin HEAD` == `23b1aab30056216d645b9d2b0308b74334e4c622` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push304.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 230093 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push304.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push304-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push304-harness.log`.
- Scratch `tmp/phase-push304/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push304-cleanup.log`, `logs/phase-push304-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH304-AUDIT.md` (this file)
- `scripts/test-push304.py`
- `logs/phase-push304-probe-poll.log`, `logs/phase-push304-stagecheck.log`, `logs/phase-push304-commit.log`, `logs/phase-push304-push.log`, `logs/phase-push304-seed.log`, `logs/phase-push304-harness.log`, `logs/phase-push304-cleanup.log`, `logs/phase-push304-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
