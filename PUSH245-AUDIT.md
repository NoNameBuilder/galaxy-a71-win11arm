# PUSH245 — commit+push since PUSH244

## STEP0
- HEAD (expected, actual): `49b2ba07352a89f295970abaac9808fe93c69c1d` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at freeze):
  - `PUSH244-AUDIT.md` (4336 B, absent vs HEAD)
  - `scripts/test-push244.py` (10737 B, absent vs HEAD)
  - `STATUS151-AUDIT.md` (56646 B, absent vs HEAD)
  - `scripts/test-status151.py` (17176 B, absent vs HEAD)
  - `RELEASE145-AUDIT.md` (26897 B, absent vs HEAD)
  - `scripts/test-release145.py` (14700 B, absent vs HEAD)
  - `HEALTH171-AUDIT.md` (18982 B, absent vs HEAD)
  - `scripts/test-health171.py` (4471 B, absent vs HEAD)
  - `ASSETS158-AUDIT.md` (53110 B, absent vs HEAD)
  - `scripts/test-assets158.py` (4606 B, absent vs HEAD)
  - `TMPIMAGE146-AUDIT.md` (20597 B, absent vs HEAD)
  - `scripts/test-tmpimage146.py` (5187 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen (formal polls poll0–poll4 ×12s, ≤5 authorized, used 5: candidates identical poll0–poll4, 237445 B total; excluded lanes grew — poll0: `ASSETS189-AUDIT.md` only, `TMPIMAGE196-AUDIT.md` only, `STOCKREADY36` pair, `STATUS152`/`RELEASE166`/`HANGSYNTH140` absent; poll1 +`STATUS152-AUDIT.md`, `RELEASE166-AUDIT.md`, `scripts/test-assets189.py`, `scripts/test-tmpimage196.py`; poll2 +`scripts/test-status152.py`; poll3 +`scripts/test-release166.py`; poll4 present-list unchanged from poll3, both `HANGSYNTH140` files absent all polls), so freeze poll4 (last authorized poll) governs. Actual list governs. No ambiguity.
- Total committed blobs 237445 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll4), not staged: `STATUS152-AUDIT.md`, `scripts/test-status152.py`, `RELEASE166-AUDIT.md`, `scripts/test-release166.py`, `ASSETS189-AUDIT.md`, `scripts/test-assets189.py`, `TMPIMAGE196-AUDIT.md`, `scripts/test-tmpimage196.py`, `STOCKREADY36-AUDIT.md`, `scripts/test-stockready36.py` (10 files). `acpi/HANGSYNTH140-AUDIT.md` and `scripts/test-hangsynth140.py` absent at freeze poll4 (absent all polls poll0–poll4). Present lane tokens tree-scoped (`STATUS152`, `RELEASE166`, `ASSETS189`, `TMPIMAGE196`, `STOCKREADY36`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blob sizes/sha256 == freeze poll4; no excluded, <1 MiB, 237445 B).
- Commit: `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4`
  - Subject: `work: push244 record, status151, release145, health171, assets158, tmpimage146`
  - Parent: `49b2ba07352a89f295970abaac9808fe93c69c1d`
  - Diff: exactly 12 files, 237445 B, 2917 insertions, 0 deletions.
- Push: no-force, `49b2ba0..ceb62d3 main`. `git ls-remote origin HEAD` == `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push245.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 237445 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push245.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push245-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push245-run1.log`.
- Scratch `tmp/phase-push245/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push245-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH245-AUDIT.md` (this file)
- `scripts/test-push245.py`
- `logs/phase-push245-probe.log`, `logs/phase-push245-stagecheck.log`, `logs/phase-push245-seed.log`, `logs/phase-push245-run1.log`, `logs/phase-push245-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
