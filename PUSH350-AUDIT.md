# PUSH350 — commit+push since PUSH349

## STEP0
- HEAD (expected, actual): `b6a00157a9720a323ca964eb41cf1b3e84b12ef3` — match.
- Candidate universe: 39 lane-expected paths (PUSH349 pair; FDFIX1 pair + fd-build-windows11 pin; FUZZ20 trio + check-acpi; FUZZ21 trio + make-gpt; FUZZ22 trio + pack-bootimg; FUZZ23 trio + extract-stock-drivers; FUZZ24 trio; FUZZ25 trio; FUZZ26 trio; FUZZ27 trio; FUZZ28 trio; SUITERUN3 pair; SUITETRIAGE2 pair). Derived whitelist = present-on-disk AND untracked-or-modified vs HEAD, minus HARD EXCLUDE, stable across all 5 polls: 7 files, 58398 B (<1 MiB, max 12145 B).
  - Included stable (7): `PUSH349-AUDIT.md` (6904 B, `829aac78d63d9fecd6e88d789adbca7d7c2cddf15634f0e65cc3bad085c6df9d`, ??), `scripts/test-push349.py` (9236 B, `65300eb21c606db8e765919cb9128e8385ca2070b956b8af340503dc76307d79`, ??), `FDFIX1-AUDIT.md` (12145 B, `f1c34bde157e8ab4e6d4e5fd49462bc559648cb1879f091fa0e5d0a364d5a820`, ??), `scripts/test-fdfix1.py` (9561 B, `1c13c95e89c49da19b24dc82c409dd2ae77403caff9cd32265daee426efea8b4`, ?? — unstable-excluded in PUSH349, now stable with companion), `FUZZ20-AUDIT.md` (6859 B, `7f5c322daa65447cd0559a4955deb3ab6319924eb31c825d2c86ede79f957b55`, ??), `FUZZFIX20-AUDIT.md` (4836 B, `9e0f0e89c7ae9925749f5aa918448f948851c11c332947606df12a2bece2abab`, ??), `scripts/test-fuzzfix20.py` (8857 B, `f018110db7c7b4f85402f20e1a14751b2eeae27afc175e5bcf750621db7f46a6`, ??).
- Per-file excluded at STEP0-final:
  - Clean-tracked vs HEAD (already committed, not staged, 13): `scripts/check-acpi.py` (63062 B, LIVE `c7033f547f950b272eccb1b36b7f212162e19aee07817ca74849b136bebd304f` — actual clean, FUZZFIX20 pin unchanged; FUZZFIX27 AML lane did not supersede during polls, excluded only as clean not unstable), `FUZZ21-AUDIT.md`, `FUZZFIX21-AUDIT.md`, `scripts/test-fuzzfix21.py`, `scripts/make-gpt.py` (3240 B, LIVE `8bd7f07505481ae7422f8a3ea341ba1c40a41e3055a0e971e1715229e12579ff`), `FUZZ22-AUDIT.md`, `FUZZFIX22-AUDIT.md`, `scripts/test-fuzzfix22.py`, `scripts/pack-bootimg.py` (13764 B, LIVE `a024c9fa1476e9c0047d72d6c3f6793104a37944252caa460a0733c5cdbabe91`), `FUZZ23-AUDIT.md`, `FUZZFIX23-AUDIT.md`, `scripts/test-fuzzfix23.py`, `scripts/extract-stock-drivers.py` (11073 B, LIVE `dc738dd0d50464b4e453e72ede936020e479701bc0176d3ca2464d952bd520a4`).
  - Absent at STEP0-final (19): `FUZZ24-AUDIT.md`, `FUZZFIX24-AUDIT.md`, `scripts/test-fuzzfix24.py`, `FUZZ25-AUDIT.md`, `FUZZFIX25-AUDIT.md`, `scripts/test-fuzzfix25.py`, `FUZZ26-AUDIT.md`, `FUZZFIX26-AUDIT.md`, `scripts/test-fuzzfix26.py`, `FUZZ27-AUDIT.md`, `FUZZFIX27-AUDIT.md`, `scripts/test-fuzzfix27.py`, `FUZZ28-AUDIT.md`, `FUZZFIX28-AUDIT.md`, `scripts/test-fuzzfix28.py`, `SUITERUN3-AUDIT.md`, `scripts/test-suiterun3.py`, `SUITETRIAGE2-AUDIT.md`, `scripts/test-suitetriage2.py`.
  - In-flight/unstable, per file, not staged (0): none — all 7 candidates identical in all 5 polls, no expected path appeared, vanished, or changed sha256/size during polling.
  - HARD EXCLUDE, present/modified, not staged: `config/a71.env` (202 B, ignored/not in tree), `acpi/ASSERTSCAN-AUDIT.md` (M, 18361 B), `scripts/fd-build-windows9.sh` (M, 13411 B), `scripts/test-winpe-image.py` (M, 13511 B); always excluded: `out/**`, `tmp/**` (incl runner reports), `logs/**` (logs diff only), `vendor/**`, Downloads, gitignored `acpi/*.aml` (no force-add).
- Stability: polls 1–5 (12 s, cap reached). All polls identical 7-file set, 58398 B, HEAD unchanged throughout; post-poll recheck of all 7 identical before staging. `logs/phase-push350-step0.log`. Actual list governs over expected 39.

## Commit + push
- Staged: `git add --sparse -- <whitelist>` only (never `-A`, never force). Final staged set == 7-file STEP0 whitelist as a set, staged blobs == LIVE freeze bytes (`logs/phase-push350-add.log`, `logs/phase-push350-staged.log`).
- Commit: `58280d7db0a364b74524e20fd2b4c24d13d3e057`
  - Subject: `work: push349, fdfix1, fuzz20` (from actual list)
  - Parent: `b6a00157a9720a323ca964eb41cf1b3e84b12ef3`
  - Diff: exactly 7 files, 58398 B, 867 insertions (`logs/phase-push350-commit.log`).
- Push: no-force, `b6a0015..58280d7 main -> main`; final `git ls-remote origin HEAD` == `58280d7db0a364b74524e20fd2b4c24d13d3e057` == HEAD (`logs/phase-push350-push.log`).

## Pinned blobs (git show HEAD/COMMIT; LIVE at STEP0 quoted all actual)
- `scripts/fd-build-windows11.sh`: `ecb0eca0fb01dff766ec30494d3d30b3d902245025b3ceff953085daff1ea8f8` (== LIVE STEP0 == committed, clean-tracked since PUSH349, hash as expected)
- `scripts/check-acpi.py`: `c7033f547f950b272eccb1b36b7f212162e19aee07817ca74849b136bebd304f` (== LIVE STEP0 == committed, clean-tracked unchanged)
- `scripts/extract-stock-drivers.py`: `dc738dd0d50464b4e453e72ede936020e479701bc0176d3ca2464d952bd520a4` (== LIVE STEP0 == committed, clean-tracked unchanged)
- `scripts/pack-bootimg.py`: `a024c9fa1476e9c0047d72d6c3f6793104a37944252caa460a0733c5cdbabe91` (== LIVE STEP0 == committed, clean-tracked unchanged)
- `scripts/make-gpt.py`: `8bd7f07505481ae7422f8a3ea341ba1c40a41e3055a0e971e1715229e12579ff` (== LIVE STEP0 == committed, clean-tracked unchanged)
- `scripts/build-fd14.sh`: `9faf60badfa16e621366e678766df4533a01904ac2baa229b6e23e2eff5abe95` (== LIVE STEP0 == committed, clean-tracked unchanged)
- LIVE rule in harness: committed pins verified on HEAD+COMMIT blobs for all 6; LIVE quoted at STEP0; LIVE mismatch (post-STEP0 edit by an in-flight lane) is NOTE only.

## Harness
- `scripts/test-push350.py` (stdlib only): whitelist in commit/HEAD tree 7/7, show/diff == whitelist, 6 pinned sha256 (HEAD+COMMIT plus LIVE NOTE), exclusions absent (tree + diff; logs diff only), clean/absent step0 paths not in diff, blobs ≤1 MiB total 58398 B, remote==HEAD (ls-remote retried ≤3), commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push350.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push350-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push350-pass.log`.
- Scratch `tmp/phase-push350/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push350-cleanup.log`.

## Deliverables (this lane, not in the PUSH350 commit)
- `PUSH350-AUDIT.md` (this file) and `scripts/test-push350.py` — untracked, for PUSH351; `logs/phase-push350-*.log` (step0, add, staged, commit, push, seed, pass, cleanup).
