# PUSH343 — commit+push since PUSH342

## STEP0
- HEAD (expected, actual): `549257cd85f3a34e683eae672bed2241692d6aca` — match.
- Candidate universe: 31 lane-expected paths. Derived whitelist = present-on-disk AND untracked-or-modified vs HEAD, minus HARD EXCLUDE: 21 files, 300843 B (< 1 MiB, max file 111694 B `RUNNER1-AUDIT.md`).
  - Untracked at STEP0-final, included (17): `PUSH342-AUDIT.md` (7311 B), `scripts/test-push342.py` (12583 B), `FUZZFIX10-AUDIT.md` (6442 B), `FUZZ10-AUDIT.md` (9295 B), `scripts/test-fuzzfix10.py` (9120 B), `FD16BUILD-AUDIT.md` (14445 B), `scripts/test-fd16build.py` (13684 B), `FLASHPLAN1-AUDIT.md` (9757 B), `scripts/test-flashplan1.py` (7530 B), `scripts/flash-plan.py` (8029 B), `PHOTOVAL1-AUDIT.md` (8464 B), `scripts/test-photoval1.py` (4850 B), `scripts/validate-photo-intake.py` (7881 B), `CHECKREG1-AUDIT.md` (6921 B), `scripts/test-checkreg1.py` (7811 B), `SEAMFIX1-AUDIT.md` (9439 B), `scripts/test-seamfix1.py` (10600 B).
  - Modified vs HEAD at STEP0-final, included (4): `scripts/make-production-image.py` (15874 B; sha256 `da27d31877dcfa6f8176043e6406a4232a326cea6f9ec12a3230f43dc551df49`, round2 actual, not prompt-expected `5770ae88…`), `RUNNER1-AUDIT.md` (111694 B; full-report appendix), `scripts/test-runner1.py` (10291 B), `scripts/run-host-tests.py` (8822 B; sha256 `b8556b5a083e5a5f6ef79c1da23cec83037f1e56d11ab008702f4cbd747e45bb`).
- Per-file excluded at STEP0-final:
  - Clean-tracked vs HEAD (already in PUSH342, not staged): `scripts/rehearse-flash.py` (8099 B, sha256 `52a994d9343713030477e2a221f1fcaa620c4e7ec549419df392f3bef0d48e3d` — prompt-expected hash actual, clean), `scripts/rehearse-winpe-deploy.py` (10100 B, sha256 `32f918bee2ecbd1b348bcda61a674ae1a59a2acaed305f400dca62e1c9e89d3a` — prompt-expected hash actual, clean), `scripts/flash-a71-boot.sh` (5717 B, sha256 `12dcecb8f3e6b0d9deb1170167c913c7b658fa5cfc57a9668d0b3fbe565583a5` — boot13–16 table already in PUSH342, clean; FD16BUILD audit/test included), `scripts/test-prodimg-payload.py`, `scripts/test-prod-rehearse2.py`, `GUIDECUR1-AUDIT.md`, `scripts/test-guidecur1.py`, `TEST-GUIDE.md`, `WINPEREAL1-AUDIT.md`, `scripts/test-winpe-real1.py`.
  - HARD EXCLUDE, present/modified, not staged: `config/a71.env`, `acpi/ASSERTSCAN-AUDIT.md` (M), `scripts/fd-build-windows9.sh` (M), `scripts/test-winpe-image.py` (M), `tmp/phase-runner1/full-report.json` (present, 453991 B, tmp/** — local only, report stays); always excluded: `out/**`, `tmp/**`, `logs/**` (logs diff only), `vendor/**`, Downloads, gitignored `acpi/*.aml` (no force-add).
  - In-flight/out-of-scope, not staged (per file): CHECKFIX1 triad `scripts/check-acpi.py` (M, LIVE sha256 `24ef4fed86c242600e64e5226c660f0f04ecaac6ce16476a748fed03c2c87433`), `CHECKFIX1-AUDIT.md` (untracked), `scripts/test-checkfix1.py` (untracked); tracked-modified `EL3CNT1-AUDIT.md` (D), `scripts/test-el3cnt1.py` (D), `HEALTH87-AUDIT.md`, `scripts/test-health87.py`, `STATUS190-AUDIT.md`, `STATUSRC1-AUDIT.md`, `scripts/test-statusrc1.py`, `STOCKREADY3-AUDIT.md`, `scripts/test-stockready3.py`, `STOCKREADY4-AUDIT.md`, `scripts/test-stockready4.py`, `scripts/test-prodimg1.py`.
  - Excluded-unstable at STEP0-final: none in whitelist. Transient before round2 (below): `scripts/flash-plan.py`, `scripts/validate-photo-intake.py`, `scripts/make-production-image.py`, `scripts/run-host-tests.py` edited ~15:48, then stable, included at round2 hashes/sizes.
- Stability (transient, then stable): round1 polls 1–5 (≤5×12 s) identical whitelist/detail/pins (19 files, 273411 B); final-check drift detected (flash-plan/validate hashes changed). Round2 polls 1–5 identical (21 files, 300843 B, same sizes/hashes, HEAD unchanged; `scripts/make-production-image.py` and `scripts/run-host-tests.py` now modified, flash-plan 8029 B `0009fe0f…`, validate-photo-intake 7881 B `32baaef4…`). Pre-staging snapshot identical vs round2 poll5; staged blob sha256 == disk for all 21. Actual list governs over expected 31.
- Note on flash: at STEP0-final `scripts/flash-a71-boot.sh` is clean vs HEAD (PUSH342 already carried the boot16 table at `12dcecb8…`); FD16BUILD audit/test are in this push.

## Commit + push
- Staged: `git add --sparse -- <21 derived whitelist>` only (never `-A`, never force). Staged set == STEP0-final whitelist (verified before commit; no excluded, 300843 B).
- Commit: `7f0f6e36840aed66dc61946932e8c4d5e7989f15`
  - Subject: `work: push342, fuzz10+fix10, fd16build, flashplan1, photoval1, checkreg1, seamfix1, runner1-full` (from actual list; clean-tracked 10 already in HEAD, excluded)
  - Parent: `549257cd85f3a34e683eae672bed2241692d6aca`
  - Diff: exactly 21 files, 300843 B, 4038 insertions, 32 deletions.
- Push: no-force, `549257c..7f0f6e3 main -> main` after 2 transient TLS failures (`logs/phase-push343-push.log`). `git ls-remote origin HEAD` == `7f0f6e36840aed66dc61946932e8c4d5e7989f15` == HEAD.

## Pinned blobs (git show HEAD/COMMIT; LIVE at STEP0-final quoted all actual)
- `scripts/check-acpi.py`: committed `84da746233aa66fc75d04f85edb9ff8c9c8b16ab21f37eb65079c9ded3de0a82`; LIVE STEP0-final `24ef4fed86c242600e64e5226c660f0f04ecaac6ce16476a748fed03c2c87433` (excluded CHECKFIX1 in-flight, NOTE only)
- `scripts/make-production-image.py`: `da27d31877dcfa6f8176043e6406a4232a326cea6f9ec12a3230f43dc551df49` (== LIVE STEP0-final == committed; prompt-expected `5770ae88eff50208cab7171dad598be73d1c3cb9976319d11bb63e0c6994f391` was round1 clean value)
- `scripts/rehearse-flash.py`: `52a994d9343713030477e2a221f1fcaa620c4e7ec549419df392f3bef0d48e3d`
- `scripts/rehearse-winpe-deploy.py`: `32f918bee2ecbd1b348bcda61a674ae1a59a2acaed305f400dca62e1c9e89d3a`
- `scripts/flash-a71-boot.sh`: `12dcecb8f3e6b0d9deb1170167c913c7b658fa5cfc57a9668d0b3fbe565583a5`
- `scripts/run-host-tests.py`: `b8556b5a083e5a5f6ef79c1da23cec83037f1e56d11ab008702f4cbd747e45bb`
- LIVE rule in harness: committed pins verified on HEAD+COMMIT blobs for all 6; LIVE quoted at STEP0-final (5 == pin == committed); check-acpi LIVE mismatch vs committed pin is NOTE only (actual governs, CHECKFIX1 excluded). At pass/rerun only check-acpi NOTE lines printed.

## Harness
- `scripts/test-push343.py` (stdlib only): whitelist in commit/HEAD tree 21/21, show/diff == whitelist, 6 pinned sha256 (HEAD+COMMIT plus LIVE NOTE), exclusions absent (tree + diff; logs diff only), clean/in-flight step0 paths not in diff, runner full-report not in diff, blobs ≤1 MiB total 300843 B, remote==HEAD (ls-remote retried ≤3 on TLS flake), commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push343.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push343-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push343-pass.log`.
- Scratch `tmp/phase-push343/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push343-cleanup.log`, `logs/phase-push343-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH343-AUDIT.md` (this file)
- `scripts/test-push343.py`
- `logs/phase-push343-head.log`, `logs/phase-push343-step0-polls.log`, `logs/phase-push343-step0-polls2.log`, `logs/phase-push343-step0-compare.log`, `logs/phase-push343-step0-compare2.log`, `logs/phase-push343-step0-final.log`, `logs/phase-push343-add.log`, `logs/phase-push343-staged.log`, `logs/phase-push343-staged-verify.log`, `logs/phase-push343-commit.log`, `logs/phase-push343-push.log`, `logs/phase-push343-seed.log`, `logs/phase-push343-pass.log`, `logs/phase-push343-cleanup.log`, `logs/phase-push343-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
