# PUSH259 — commit+push since PUSH258

## STEP0
- HEAD (expected, actual): `15b63f7062dd51c688103bc94a31935d64574298` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at freeze):
  - `PUSH258-AUDIT.md` (4169 B, absent vs HEAD)
  - `scripts/test-push258.py` (10448 B, absent vs HEAD)
  - `STATUS165-AUDIT.md` (42070 B, absent vs HEAD)
  - `scripts/test-status165.py` (14709 B, absent vs HEAD)
  - `RELEASE159-AUDIT.md` (29285 B, absent vs HEAD)
  - `scripts/test-release159.py` (15545 B, absent vs HEAD)
  - `HEALTH185-AUDIT.md` (22495 B, absent vs HEAD)
  - `scripts/test-health185.py` (4889 B, absent vs HEAD)
  - `ASSETS172-AUDIT.md` (19331 B, absent vs HEAD)
  - `scripts/test-assets172.py` (5639 B, absent vs HEAD)
  - `TMPIMAGE160-AUDIT.md` (22848 B, absent vs HEAD)
  - `scripts/test-tmpimage160.py` (6578 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probes seen in excluded lanes (poll1 partial `ASSETS207`/`PHOTOREC35` audits + `RELEASE183`/`TMPIMAGE215` pairs, poll2 added their scripts, poll5 `STATUS166` audit); candidates count 12 and total 198006 B stable all polls — 5×12s polls in `logs/phase-push259-probe.log`. Actual list governs. No ambiguity.
- Total committed blobs 198006 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0 freeze, not staged: `STATUS166-AUDIT.md`, `RELEASE183-AUDIT.md`, `scripts/test-release183.py`, `ASSETS207-AUDIT.md`, `scripts/test-assets207.py`, `TMPIMAGE215-AUDIT.md`, `scripts/test-tmpimage215.py`, `PHOTOREC35-AUDIT.md`, `scripts/test-photorec35.py` (9 lane files; `STATUS166` script and both `HANGSYNTH151` files absent at freeze). Present lane tokens tree-scoped (`STATUS166`, `RELEASE183`, `ASSETS207`, `TMPIMAGE215`, `PHOTOREC35`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blob sizes == freeze; no excluded, <1 MiB, 198006 B).
- Commit: `45cb09838371c3630578f654411dc52fe5c5a62e`
  - Subject: `work: push258 record, status165, release159, health185, assets172, tmpimage160`
  - Parent: `15b63f7062dd51c688103bc94a31935d64574298`
  - Diff: exactly 12 files, 198006 B, 2437 insertions, 0 deletions.
- Push: no-force, `15b63f7..45cb098 main -> main`. `git ls-remote origin HEAD` == `45cb09838371c3630578f654411dc52fe5c5a62e` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push259.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 198006 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push259.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push259-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push259-run1.log`.
- Scratch `tmp/phase-push259/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push259-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH259-AUDIT.md` (this file)
- `scripts/test-push259.py`
- `logs/phase-push259-probe.log`, `logs/phase-push259-stagecheck.log`, `logs/phase-push259-seed.log`, `logs/phase-push259-run1.log`, `logs/phase-push259-cleanup.log`, `logs/phase-push259-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
