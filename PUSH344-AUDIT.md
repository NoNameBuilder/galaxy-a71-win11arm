# PUSH344 — commit+push since PUSH343

## STEP0
- HEAD (expected, actual): `7f0f6e36840aed66dc61946932e8c4d5e7989f15` — match.
- Candidate universe: 31 lane-expected paths. Derived whitelist = present-on-disk AND untracked-or-modified vs HEAD, minus HARD EXCLUDE: 27 files, 211024 B (< 1 MiB, max file 14019 B `scripts/suite-report.py`).
  - Untracked at STEP0-final, included (26): `PUSH343-AUDIT.md` (7655 B), `scripts/test-push343.py` (12660 B), `RUNNERFUZZ1-AUDIT.md` (7475 B), `RUNNERFIX1-AUDIT.md` (3235 B), `scripts/test-runnerfuzz1.py` (5945 B), `FUZZFIX11-AUDIT.md` (4142 B), `FUZZ11-AUDIT.md` (7754 B), `scripts/test-fuzzfix11.py` (6264 B), `FUZZFIX12-AUDIT.md` (4792 B), `FUZZ12-AUDIT.md` (7482 B), `scripts/test-fuzzfix12.py` (4225 B), `FD16DELTA1-AUDIT.md` (8046 B), `scripts/test-fd16delta1.py` (11408 B), `CHECKMOOREA1-AUDIT.md` (7679 B), `scripts/test-checkmoorea1.py` (8451 B), `SUITEREPORT1-AUDIT.md` (11825 B), `scripts/test-suitereport1.py` (9710 B), `scripts/suite-report.py` (14019 B), `SUITETRIAGE1-AUDIT.md` (13274 B), `scripts/test-suitetriage1.py` (3892 B), `FUZZFIX13-AUDIT.md` (6387 B), `FUZZ13-AUDIT.md` (8370 B), `scripts/test-fuzzfix13.py` (9391 B), `scripts/test-suiterun2.py` (5227 B), `WEBHAKIOS6-AUDIT.md` (8188 B), `scripts/test-webhakios6.py` (3147 B).
  - Modified vs HEAD at STEP0-final, included (1): `scripts/run-host-tests.py` (10381 B; sha256 `e40540853c0f08c428ae4c98618516b04281d79417373f0df68dd6710757a538` — RUNNERSKIP1 `--skip-snapshot` landed newer actual, not prompt-expected HEAD `b8556b5a083e5a5f6ef79c1da23cec83037f1e56d11ab008702f4cbd747e45bb`).
- Per-file excluded at STEP0-final:
  - Clean-tracked vs HEAD (already in PUSH343, not staged): `scripts/make-production-image.py` (15874 B, sha256 `da27d31877dcfa6f8176043e6406a4232a326cea6f9ec12a3230f43dc551df49` — prompt-expected hash actual, clean), `scripts/validate-photo-intake.py` (7881 B, sha256 `32baaef4d5d02cbb5aadf65780f9d51f404b6241d9ca471456f506c9f150fe0f` — prompt prefix actual full), `scripts/flash-plan.py` (8029 B, sha256 `0009fe0fd5af7351ead7ff1e3615581c4628a96b1ca0defc4234d7aa0bd4a034` — prompt prefix actual full).
  - Absent expected (not staged): `SUITERUN2-AUDIT.md` absent (`scripts/test-suiterun2.py` present, included).
  - HARD EXCLUDE, present/modified, not staged: `config/a71.env` (present 202 B, ignored/not in tree), `acpi/ASSERTSCAN-AUDIT.md` (M, 18361 B), `scripts/fd-build-windows9.sh` (M, 13411 B), `scripts/test-winpe-image.py` (M, 13511 B), `tmp/phase-runner1/full-report.json` (present, 453991 B, tmp/** — local only, report stays); absent `tmp/phase-suiterun2/full-report.json`, `tmp/phase-suiterun2/report.json`; always excluded: `out/**`, `tmp/**`, `logs/**` (logs diff only), `vendor/**`, Downloads, gitignored `acpi/*.aml` (no force-add).
  - In-flight/unstable exclude-list, per file, not staged: `SUITEFIX1-AUDIT.md` (untracked, 11625 B, sha256 `f5f911e4e18b9f00a5652b3d3cd72f75d1c7112beb0a3377eb6e2e34992c49ca`), `scripts/test-suitefix1.py` (untracked, 4276 B, sha256 `fd2341ae78f3003a59f61920105898b2b7643b92a9c7c69c0adb641813df324d`), `FUZZ15-AUDIT.md` (untracked, 16080 B, sha256 `f4bbe9bb8d70a27db074381bd6f31edaccaf91a622710b4f609ca6b2cbf1ff3a`), `FUZZFIX15-AUDIT.md` absent, `scripts/test-fuzzfix15.py` absent, `FUZZFIX14-AUDIT.md` absent, `FUZZ14-AUDIT.md` absent, `scripts/test-fuzzfix14.py` absent, `FUZZFIX16-AUDIT.md` absent, `FUZZ16-AUDIT.md` absent, `scripts/test-fuzzfix16.py` absent, `RUNNERSKIP1-AUDIT.md` absent, `scripts/test-runnerskip1.py` absent (RUNNERSKIP1 code landed in `scripts/run-host-tests.py`, stable polls 2–5, included at actual hash), `scripts/check-acpi.py` (M, 61810 B, LIVE sha256 `24ef4fed86c242600e64e5226c660f0f04ecaac6ce16476a748fed03c2c87433`, excluded in-flight carryover).
- Stability (transient, then stable): poll1 (26 files, 205315 B; `scripts/run-host-tests.py` 9899 B `4124c227…`, no `test-suiterun2.py`); drift by poll2 (`run-host-tests.py` 10381 B `e4054085…`, `scripts/test-suiterun2.py` appeared 5227 B). Polls 2–5 (≤5×12 s) identical (27 files, 211024 B, same sizes/hashes, HEAD unchanged). Pre-staging snapshot identical vs poll5; staged blob sha256 == disk for all 27. Actual list governs over expected 31.

## Commit + push
- Staged: `git add --sparse -- <27 derived whitelist>` only (never `-A`, never force). Staged set == STEP0-final whitelist (verified before commit; no excluded, 211024 B).
- Commit: `d23b0e3a0e3bab3a1c70d941d0471c9f02acc0e7`
  - Subject: `work: push343, runnerfuzz1+fix1+runnerskip1, fuzz11+12+13, fd16delta1, checkmoorea1, suitereport1+suitetriage1, webhakios6, suiterun2-test` (from actual list; clean-tracked 3 already in HEAD, excluded)
  - Parent: `7f0f6e36840aed66dc61946932e8c4d5e7989f15`
  - Diff: exactly 27 files, 211024 B, 3975 insertions, 3 deletions.
- Push: no-force, `7f0f6e3..d23b0e3 main -> main` (`logs/phase-push344-push.log`). `git ls-remote origin HEAD` == `d23b0e3a0e3bab3a1c70d941d0471c9f02acc0e7` == HEAD.

## Pinned blobs (git show HEAD/COMMIT; LIVE at STEP0-final polls 2–5 quoted all actual)
- `scripts/run-host-tests.py`: `e40540853c0f08c428ae4c98618516b04281d79417373f0df68dd6710757a538` (== LIVE STEP0-final == committed; HEAD pre-commit was `b8556b5a083e5a5f6ef79c1da23cec83037f1e56d11ab008702f4cbd747e45bb`)
- `scripts/check-acpi.py`: committed `84da746233aa66fc75d04f85edb9ff8c9c8b16ab21f37eb65079c9ded3de0a82`; LIVE STEP0-final `24ef4fed86c242600e64e5226c660f0f04ecaac6ce16476a748fed03c2c87433` (excluded in-flight, NOTE only)
- `scripts/make-production-image.py`: `da27d31877dcfa6f8176043e6406a4232a326cea6f9ec12a3230f43dc551df49` (== LIVE == committed, clean)
- `scripts/validate-photo-intake.py`: `32baaef4d5d02cbb5aadf65780f9d51f404b6241d9ca471456f506c9f150fe0f` (== LIVE == committed, clean)
- `scripts/suite-report.py`: `fed2a3cad5b00c5fc61c5761420b0a01adc5914420fe73bda8e3f0f1273cab74` (== LIVE STEP0-final == committed, new)
- `scripts/stage-drivers.py`: `9d873d38645b322852cace8ef5da89005771c56230ccffe4cb45bbe6493e7bc5` (== LIVE == committed, clean)
- LIVE rule in harness: committed pins verified on HEAD+COMMIT blobs for all 6; LIVE quoted at STEP0-final (5 == pin == committed); check-acpi LIVE mismatch vs committed pin is NOTE only (actual governs, excluded in-flight). At pass/rerun only check-acpi NOTE lines printed.

## Harness
- `scripts/test-push344.py` (stdlib only): whitelist in commit/HEAD tree 27/27, show/diff == whitelist, 6 pinned sha256 (HEAD+COMMIT plus LIVE NOTE), exclusions absent (tree + diff; logs diff only), clean/in-flight/absent step0 paths not in diff, runner full-report not in diff, blobs ≤1 MiB total 211024 B, remote==HEAD (ls-remote retried ≤3 on TLS flake), commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push344.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push344-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push344-pass.log`.
- Scratch `tmp/phase-push344/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push344-cleanup.log`, `logs/phase-push344-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH344-AUDIT.md` (this file)
- `scripts/test-push344.py`
- `logs/phase-push344-head.log`, `logs/phase-push344-step0-polls.log`, `logs/phase-push344-step0-final.log`, `logs/phase-push344-add.log`, `logs/phase-push344-staged.log`, `logs/phase-push344-staged-verify.log`, `logs/phase-push344-commit.log`, `logs/phase-push344-push.log`, `logs/phase-push344-seed.log`, `logs/phase-push344-pass.log`, `logs/phase-push344-cleanup.log`, `logs/phase-push344-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
