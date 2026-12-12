# PUSH346 — commit+push since PUSH345

## STEP0
- HEAD (expected, actual): `42a1be348dd918aa4baf187feebc2277855f3bc9` — match.
- Candidate universe: 25 lane-expected paths (PUSH345 pair; FUZZFIX14/FUZZ14/test-fuzzfix14; rehearse-production modified expect `6d7a5be69734a5ed4b1f5193f8aa25651ca9c93644797239c21d666a1bc63f6f`; FUZZFIX16/FUZZ16/test-fuzzfix16; suite-report modified expect `81ce0b56…a79b24f`; RUNNERSKIP1 pair; run-host-tests expect `e40540853c0f08c428ae4c98618516b04281d79417373f0df68dd6710757a538`; WEBHAKIOS7 pair; SUITEFIX1 pair + fixed harnesses from SUITEFIX1-AUDIT §9/PUSH345: test-muperfect, test-chksum2, test-dwc3-hunt, test-hostguide, test-uke-port2, test-guide12; SUITERUN2 pair). Derived whitelist = present-on-disk AND untracked-or-modified vs HEAD, minus HARD EXCLUDE: 2 files, 17748 B (<1 MiB, max 11467 B).
  - Untracked at STEP0-final, included (2): `PUSH345-AUDIT.md` (6281 B, sha256 `1a97f77bdf5ab426d0388393c4dc09775965a240b8186ea2a4a0b6f697a54ab2`), `scripts/test-push345.py` (11467 B, sha256 `d62b822354a55ae6e9d209f15f8254c76f25a3f52faa7234f165a2bdeef474b7`).
  - Modified vs HEAD at STEP0-final, included (0): none — all other present expected files clean-tracked vs HEAD (see below).
- Per-file excluded at STEP0-final:
  - Clean-tracked vs HEAD (already in PUSH345 `42a1be3…`, not staged, 22): `FUZZFIX14-AUDIT.md`, `FUZZ14-AUDIT.md`, `scripts/test-fuzzfix14.py`, `scripts/rehearse-production.py` (11584 B, LIVE `6d7a5be69734a5ed4b1f5193f8aa25651ca9c93644797239c21d666a1bc63f6f` — prompt-expected full actual, clean not modified), `FUZZFIX16-AUDIT.md`, `FUZZ16-AUDIT.md`, `scripts/test-fuzzfix16.py`, `scripts/suite-report.py` (14693 B, LIVE `81ce0b56f7a5e208cb8ab44902b9c2f820d0c25a2d0bd140a678cef40a79b24f` — prompt-expected prefix actual full, clean not modified), `RUNNERSKIP1-AUDIT.md`, `scripts/test-runnerskip1.py`, `scripts/run-host-tests.py` (10381 B, LIVE `e40540853c0f08c428ae4c98618516b04281d79417373f0df68dd6710757a538` — prompt-expected full actual, clean not modified), `WEBHAKIOS7-AUDIT.md`, `scripts/test-webhakios7.py`, `SUITEFIX1-AUDIT.md`, `scripts/test-suitefix1.py`, `scripts/test-muperfect.py`, `scripts/test-chksum2.py`, `scripts/test-dwc3-hunt.py`, `scripts/test-hostguide.py`, `scripts/test-uke-port2.py`, `scripts/test-guide12.py`, `scripts/test-suiterun2.py` (5227 B, clean).
  - Absent expected (not staged): `SUITERUN2-AUDIT.md` absent.
  - HARD EXCLUDE, present/modified, not staged: `config/a71.env` (present 202 B, ignored/not in tree), `acpi/ASSERTSCAN-AUDIT.md` (M), `scripts/fd-build-windows9.sh` (M), `scripts/test-winpe-image.py` (M); always excluded: `out/**`, `tmp/**` (incl runner `full-report.json` ×2), `logs/**` (logs diff only), `vendor/**`, Downloads, gitignored `acpi/*.aml` (no force-add).
  - In-flight/unstable, per file, not staged (all absent at STEP0-final, rechecked pre-add): `FUZZFIX17-AUDIT.md` absent, `scripts/test-fuzzfix17.py` absent, `FUZZ17-AUDIT.md` absent, `FUZZFIX18-AUDIT.md` absent, `scripts/test-fuzzfix18.py` absent, `FUZZ18-AUDIT.md` absent, `FUZZFIX19-AUDIT.md` absent, `scripts/test-fuzzfix19.py` absent, `FUZZ19-AUDIT.md` absent, `FUZZFIX20-AUDIT.md` absent, `scripts/test-fuzzfix20.py` absent, `FUZZ20-AUDIT.md` absent, `FUZZFIX21-AUDIT.md` absent, `scripts/test-fuzzfix21.py` absent, `FUZZ21-AUDIT.md` absent, `FUZZFIX22-AUDIT.md` absent, `scripts/test-fuzzfix22.py` absent, `FUZZ22-AUDIT.md` absent.
- Stability: polls 1–5 (≤5×12 s) identical (2 files, 17748 B, same sizes/hashes, HEAD unchanged) — `logs/phase-push346-step0-polls.log`. Actual list governs over expected 25.

## Commit + push
- Staged: `git add --sparse -- <2 derived whitelist>` only (never `-A`, never force). Staged set == STEP0-final whitelist (verified; `logs/phase-push346-add.log`, `logs/phase-push346-staged.log`).
- Commit: `589ed45890aa36628f86e57cc0f198e3d877bd37`
  - Subject: `work: push345` (from actual list)
  - Parent: `42a1be348dd918aa4baf187feebc2277855f3bc9`
  - Diff: exactly 2 files, 17748 B, 273 insertions (`logs/phase-push346-commit.log`).
- Push: no-force, `42a1be3..589ed45 main -> main` (`logs/phase-push346-push.log`). `git ls-remote origin HEAD` == `589ed45890aa36628f86e57cc0f198e3d877bd37` == HEAD.

## Pinned blobs (git show HEAD/COMMIT; LIVE at STEP0 polls quoted all actual)
- `scripts/run-host-tests.py`: `e40540853c0f08c428ae4c98618516b04281d79417373f0df68dd6710757a538` (== LIVE STEP0 == committed, clean-tracked)
- `scripts/suite-report.py`: `81ce0b56f7a5e208cb8ab44902b9c2f820d0c25a2d0bd140a678cef40a79b24f` (== LIVE STEP0 == committed, clean-tracked)
- `scripts/rehearse-production.py`: `6d7a5be69734a5ed4b1f5193f8aa25651ca9c93644797239c21d666a1bc63f6f` (== LIVE STEP0 == committed, clean-tracked)
- `scripts/check-acpi.py`: `24ef4fed86c242600e64e5226c660f0f04ecaac6ce16476a748fed03c2c87433` (== LIVE STEP0 == committed, clean-tracked)
- `scripts/make-production-image.py`: `da27d31877dcfa6f8176043e6406a4232a326cea6f9ec12a3230f43dc551df49` (== LIVE == committed, clean)
- `scripts/flash-a71-boot.sh`: `12dcecb8f3e6b0d9deb1170167c913c7b658fa5cfc57a9668d0b3fbe565583a5` (== LIVE == committed, clean)
- LIVE rule in harness: committed pins verified on HEAD+COMMIT blobs for all 6; LIVE quoted at STEP0; LIVE mismatch (post-STEP0 edit) is NOTE only.

## Harness
- `scripts/test-push346.py` (stdlib only): whitelist in commit/HEAD tree 2/2, show/diff == whitelist, 6 pinned sha256 (HEAD+COMMIT plus LIVE NOTE), exclusions absent (tree + diff; logs diff only), clean/absent/in-flight step0 paths not in diff, blobs ≤1 MiB total 17748 B, remote==HEAD (ls-remote retried ≤3), commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push346.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push346-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push346-pass.log`.
- Scratch `tmp/phase-push346/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push346-cleanup.log`, `logs/phase-push346-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH346-AUDIT.md` (this file)
- `scripts/test-push346.py`
- `logs/phase-push346-step0-polls.log`, `logs/phase-push346-add.log`, `logs/phase-push346-staged.log`, `logs/phase-push346-commit.log`, `logs/phase-push346-push.log`, `logs/phase-push346-seed.log`, `logs/phase-push346-pass.log`, `logs/phase-push346-cleanup.log`, `logs/phase-push346-rerun.log`
