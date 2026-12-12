# PUSH345 — commit+push since PUSH344

## STEP0
- HEAD (expected, actual): `d23b0e3a0e3bab3a1c70d941d0471c9f02acc0e7` — match.
- Candidate universe: 33 lane-expected paths (SUITEFIX1 fixed harnesses exact from `SUITEFIX1-AUDIT.md` §9: `scripts/test-muperfect.py`, `scripts/test-chksum2.py`, `scripts/test-dwc3-hunt.py`, `scripts/test-hostguide.py`, `scripts/test-uke-port2.py`, `scripts/test-guide12.py`). Derived whitelist = present-on-disk AND untracked-or-modified vs HEAD, minus HARD EXCLUDE: 25 files, 310349 B (< 1 MiB, max file 61810 B `scripts/check-acpi.py`).
  - Untracked at STEP0-final, included (16): `PUSH344-AUDIT.md` (7725 B), `scripts/test-push344.py` (13187 B), `RUNNERSKIP1-AUDIT.md` (7172 B), `scripts/test-runnerskip1.py` (9495 B), `SUITEFIX1-AUDIT.md` (10592 B), `scripts/test-suitefix1.py` (4902 B), `FUZZ14-AUDIT.md` (6875 B), `FUZZFIX14-AUDIT.md` (6011 B), `scripts/test-fuzzfix14.py` (9531 B), `FUZZ15-AUDIT.md` (16080 B), `scripts/test-fuzzfix15.py` (10875 B), `FUZZ16-AUDIT.md` (6968 B), `FUZZFIX16-AUDIT.md` (5011 B), `scripts/test-fuzzfix16.py` (8027 B), `WEBHAKIOS7-AUDIT.md` (12096 B), `scripts/test-webhakios7.py` (4593 B).
  - Modified vs HEAD at STEP0-final, included (9): `scripts/check-acpi.py` (61810 B; sha256 `24ef4fed86c242600e64e5226c660f0f04ecaac6ce16476a748fed03c2c87433` — prompt-expected full actual, CHECKFIX1), `scripts/test-muperfect.py` (24699 B), `scripts/test-chksum2.py` (11866 B), `scripts/test-dwc3-hunt.py` (16146 B), `scripts/test-hostguide.py` (6869 B), `scripts/test-uke-port2.py` (18225 B), `scripts/test-guide12.py` (5317 B), `scripts/rehearse-production.py` (11584 B), `scripts/suite-report.py` (14693 B).
- Per-file excluded at STEP0-final:
  - Clean-tracked vs HEAD (already in PUSH344, not staged): `scripts/run-host-tests.py` (10381 B, sha256 `e40540853c0f08c428ae4c98618516b04281d79417373f0df68dd6710757a538` — RUNNERSKIP1 prefix actual full, clean not modified), `TEST-GUIDE.md` (50134 B, SUITEFIX1 sweep made no edits), `scripts/flash-a71-boot.sh` (5717 B, sha256 `12dcecb8f3e6b0d9deb1170167c913c7b658fa5cfc57a9668d0b3fbe565583a5` — FUZZFIX15 did not modify it), `scripts/test-suiterun2.py` (5227 B), `WEBHAKIOS6-AUDIT.md` (8188 B), `scripts/test-webhakios6.py` (3147 B).
  - Absent expected (not staged): `FUZZFIX15-AUDIT.md` absent (`scripts/test-fuzzfix15.py` present, included), `SUITERUN2-AUDIT.md` absent.
  - HARD EXCLUDE, present/modified, not staged: `config/a71.env` (present, ignored/not in tree), `acpi/ASSERTSCAN-AUDIT.md` (M), `scripts/fd-build-windows9.sh` (M), `scripts/test-winpe-image.py` (M); always excluded: `out/**`, `tmp/**`, `logs/**` (logs diff only), `vendor/**`, Downloads, gitignored `acpi/*.aml` (no force-add).
  - In-flight/unstable exclude-list, per file, not staged: none — all 25 derived files stable polls 1–5.
- Stability: polls 1–5 (≤5×12 s) identical (25 files, 310349 B, same sizes/hashes, HEAD unchanged). Staged blob sha256 == disk for pinned files (check-acpi/suite-report modified; others HEAD==disk). Actual list governs over expected 33.

## Commit + push
- Staged: `git add --sparse -- <25 derived whitelist>` only (never `-A`, never force). Staged set == STEP0-final whitelist (verified before commit; no excluded, 310349 B).
- Commit: `42a1be348dd918aa4baf187feebc2277855f3bc9`
  - Subject: `work: push344, runnerskip1, checkfix1, suitefix1, fuzz14, fuzz15-test, fuzz16, webhakios7` (from actual list; clean-tracked already in HEAD, FUZZFIX15 audit absent/flash clean, excluded)
  - Parent: `d23b0e3a0e3bab3a1c70d941d0471c9f02acc0e7`
  - Diff: exactly 25 files, 310349 B, 2673 insertions, 26 deletions.
- Push: no-force, `d23b0e3..42a1be3 main -> main` (`logs/phase-push345-push.log`). `git ls-remote origin HEAD` == `42a1be348dd918aa4baf187feebc2277855f3bc9` == HEAD.

## Pinned blobs (git show HEAD/COMMIT; LIVE at STEP0 polls 1–5 quoted all actual)
- `scripts/run-host-tests.py`: `e40540853c0f08c428ae4c98618516b04281d79417373f0df68dd6710757a538` (== LIVE STEP0 == committed, clean-tracked)
- `scripts/check-acpi.py`: `24ef4fed86c242600e64e5226c660f0f04ecaac6ce16476a748fed03c2c87433` (== LIVE STEP0 == committed, modified CHECKFIX1; HEAD pre-commit was `84da746233aa66fc75d04f85edb9ff8c9c8b16ab21f37eb65079c9ded3de0a82`)
- `scripts/make-production-image.py`: `da27d31877dcfa6f8176043e6406a4232a326cea6f9ec12a3230f43dc551df49` (== LIVE == committed, clean)
- `scripts/flash-a71-boot.sh`: `12dcecb8f3e6b0d9deb1170167c913c7b658fa5cfc57a9668d0b3fbe565583a5` (== LIVE == committed, clean-tracked)
- `scripts/suite-report.py`: `81ce0b56f7a5e208cb8ab44902b9c2f820d0c25a2d0bd140a678cef40a79b24f` (== LIVE STEP0 == committed, modified FUZZFIX16)
- `scripts/validate-photo-intake.py`: `32baaef4d5d02cbb5aadf65780f9d51f404b6241d9ca471456f506c9f150fe0f` (== LIVE == committed, clean)
- LIVE rule in harness: committed pins verified on HEAD+COMMIT blobs for all 6; LIVE quoted at STEP0; LIVE mismatch (post-STEP0 edit) is NOTE only.

## Harness
- `scripts/test-push345.py` (stdlib only): whitelist in commit/HEAD tree 25/25, show/diff == whitelist, 6 pinned sha256 (HEAD+COMMIT plus LIVE NOTE), exclusions absent (tree + diff; logs diff only), clean/absent step0 paths not in diff, blobs ≤1 MiB total 310349 B, remote==HEAD (ls-remote retried ≤3 on TLS flake), commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push345.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push345-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push345-pass.log`.
- Scratch `tmp/phase-push345/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push345-cleanup.log`, `logs/phase-push345-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH345-AUDIT.md` (this file)
- `scripts/test-push345.py`
- `logs/phase-push345-head.log`, `logs/phase-push345-step0-polls.log`, `logs/phase-push345-add.log`, `logs/phase-push345-staged.log`, `logs/phase-push345-staged-verify.log`, `logs/phase-push345-commit.log`, `logs/phase-push345-push.log`, `logs/phase-push345-seed.log`, `logs/phase-push345-pass.log`, `logs/phase-push345-cleanup.log`, `logs/phase-push345-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
