# PUSH347 — commit+push since PUSH346

## STEP0
- HEAD (expected, actual): `589ed45890aa36628f86e57cc0f198e3d877bd37` — match.
- Candidate universe: 27 lane-expected paths (PUSH346 pair; FUZZ17/FUZZFIX17/test-fuzzfix17; FUZZ18/FUZZFIX18/test-fuzzfix18 + pit-parse modified-if-fixed; FUZZ19/FUZZFIX19/test-fuzzfix19 + capture-pit modified-if-fixed; FUZZ20/FUZZFIX20/test-fuzzfix20 + check-acpi modified-if-fixed; FUZZ21/FUZZFIX21/test-fuzzfix21 + make-gpt modified-if-fixed; FUZZ22/FUZZFIX22/test-fuzzfix22 + pack-bootimg modified-if-fixed; SUITERUN2 pair). Derived whitelist = present-on-disk AND untracked-or-modified vs HEAD, minus HARD EXCLUDE: 17 files, 137641 B (<1 MiB, max 13764 B).
  - Untracked at STEP0-final, included (13): `PUSH346-AUDIT.md` (6449 B), `scripts/test-push346.py` (9103 B), `FUZZ17-AUDIT.md` (9469 B), `scripts/test-fuzzfix17.py` (6484 B), `FUZZ18-AUDIT.md` (11804 B), `FUZZFIX18-AUDIT.md` (6130 B), `scripts/test-fuzzfix18.py` (5441 B), `FUZZ21-AUDIT.md` (8233 B), `FUZZFIX21-AUDIT.md` (4119 B), `scripts/test-fuzzfix21.py` (13276 B), `FUZZ22-AUDIT.md` (12356 B), `FUZZFIX22-AUDIT.md` (5122 B), `scripts/test-fuzzfix22.py` (6525 B).
  - Modified vs HEAD at STEP0-final, included (4): `scripts/pit-parse.py` (8038 B, sha256 `b09d0adbac8338c331a41252283bfa41dc00b10e8fb355cbe99ba7489183a930`), `scripts/capture-pit.sh` (8088 B, sha256 `9a3c57d92fee12897b2ebc256ec9156daeaa15feac136cafae7f67f5eacae376` — FUZZ19 fix, its fix-audit/test in-flight, see below), `scripts/make-gpt.py` (3240 B, sha256 `8bd7f07505481ae7422f8a3ea341ba1c40a41e3055a0e971e1715229e12579ff`), `scripts/pack-bootimg.py` (13764 B, sha256 `a024c9fa1476e9c0047d72d6c3f6793104a37944252caa460a0733c5cdbabe91`).
- Per-file excluded at STEP0-final:
  - Clean-tracked vs HEAD (already in PUSH346 `589ed45…`, not staged, 2): `scripts/check-acpi.py` (61810 B, LIVE `24ef4fed86c242600e64e5226c660f0f04ecaac6ce16476a748fed03c2c87433` — clean, not modified at STEP0-final), `scripts/test-suiterun2.py` (5227 B, clean).
  - In-flight/unstable, per file, not staged: `FUZZFIX17-AUDIT.md` absent at STEP0-final (FUZZ17-AUDIT: NONE-FOUND, no fix file), `FUZZ19-AUDIT.md` appeared at poll 25 after the stable freeze (in-flight; excluded), `FUZZFIX19-AUDIT.md` absent, `scripts/test-fuzzfix19.py` absent, `FUZZ20-AUDIT.md` absent, `FUZZFIX20-AUDIT.md` absent, `scripts/test-fuzzfix20.py` absent, `SUITERUN2-AUDIT.md` absent.
  - HARD EXCLUDE, present/modified, not staged: `config/a71.env` (present 202 B, ignored/not in tree), `acpi/ASSERTSCAN-AUDIT.md` (M), `scripts/fd-build-windows9.sh` (M), `scripts/test-winpe-image.py` (M); always excluded: `out/**`, `tmp/**` (incl runner reports), `logs/**` (logs diff only), `vendor/**`, Downloads, gitignored `acpi/*.aml` (no force-add).
- Stability: polls 1–5 (12 s) transient — `FUZZ17-AUDIT.md` appeared poll 2, `FUZZ18-AUDIT.md` poll 4, `FUZZFIX18-AUDIT.md` poll 5. Continued polling to poll 25: `test-fuzzfix18.py` poll 6; `make-gpt.py` M + `FUZZ22-AUDIT.md` poll 7; `FUZZFIX22-AUDIT.md` poll 9; `capture-pit.sh` M + `test-fuzzfix22.py` poll 10; `FUZZ21-AUDIT.md` poll 15; `FUZZFIX21-AUDIT.md` poll 16; `test-fuzzfix21.py` poll 18. The 17-file freeze set was identical (sizes + sha256) polls 18–24 (137641 B, HEAD unchanged); `FUZZ19-AUDIT.md` appeared poll 25, after freeze — excluded as in-flight above. `logs/phase-push347-step0.log`. Actual list governs over expected 27.

## Commit + push
- Staged: `git add --sparse -- <17 derived whitelist>` only (never `-A`, never force). Staged set == STEP0-final whitelist as a set, staged blobs == LIVE freeze bytes (`logs/phase-push347-add.log`, `logs/phase-push347-staged.log`).
- Commit: `057b8a7f855c25544038060bf991cb730a594ecd`
  - Subject: `work: push346` (from actual list)
  - Parent: `589ed45890aa36628f86e57cc0f198e3d877bd37`
  - Diff: exactly 17 files, 137641 B, 2110 insertions / 45 deletions (`logs/phase-push347-commit.log`).
- Push: no-force, `589ed45..057b8a7 main -> main` (`logs/phase-push347-push.log`). `git ls-remote origin HEAD` == `057b8a7f855c25544038060bf991cb730a594ecd` == HEAD.

## Pinned blobs (git show HEAD/COMMIT; LIVE at STEP0 quoted all actual)
- `scripts/pit-parse.py`: `b09d0adbac8338c331a41252283bfa41dc00b10e8fb355cbe99ba7489183a930` (== LIVE STEP0 == committed, modified-included)
- `scripts/check-acpi.py`: `24ef4fed86c242600e64e5226c660f0f04ecaac6ce16476a748fed03c2c87433` (== LIVE STEP0 == committed, clean-tracked unchanged)
- `scripts/make-gpt.py`: `8bd7f07505481ae7422f8a3ea341ba1c40a41e3055a0e971e1715229e12579ff` (== LIVE STEP0 == committed, modified-included)
- `scripts/pack-bootimg.py`: `a024c9fa1476e9c0047d72d6c3f6793104a37944252caa460a0733c5cdbabe91` (== LIVE STEP0 == committed, modified-included)
- `scripts/capture-pit.sh`: `9a3c57d92fee12897b2ebc256ec9156daeaa15feac136cafae7f67f5eacae376` (== LIVE STEP0 == committed, modified-included)
- `scripts/run-host-tests.py`: `e40540853c0f08c428ae4c98618516b04281d79417373f0df68dd6710757a538` (== LIVE STEP0 == committed, clean-tracked unchanged)
- LIVE rule in harness: committed pins verified on HEAD+COMMIT blobs for all 6; LIVE quoted at STEP0; LIVE mismatch (post-STEP0 edit by an in-flight lane) is NOTE only.

## Harness
- `scripts/test-push347.py` (stdlib only): whitelist in commit/HEAD tree 17/17, show/diff == whitelist, 6 pinned sha256 (HEAD+COMMIT plus LIVE NOTE), exclusions absent (tree + diff; logs diff only), clean/absent/in-flight step0 paths not in diff, blobs ≤1 MiB total 137641 B, remote==HEAD (ls-remote retried ≤3), commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push347.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push347-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push347-pass.log`.
- Scratch `tmp/phase-push347/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push347-cleanup.log`.

## Deliverables (this lane, not in the PUSH347 commit)
- `PUSH347-AUDIT.md` (this file) and `scripts/test-push347.py` — untracked, for PUSH348; `logs/phase-push347-*.log` (step0, add, staged, commit, push, seed, pass, cleanup).
