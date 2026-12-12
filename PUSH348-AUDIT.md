# PUSH348 — commit+push since PUSH347

## STEP0
- HEAD (expected, actual): `057b8a7f855c25544038060bf991cb730a594ecd` — match.
- Candidate universe: 34 lane-expected paths (PUSH347 pair; FUZZ18/FUZZFIX18/test-fuzzfix18 + pit-parse; FUZZ19/FUZZFIX19/test-fuzzfix19 + capture-pit; FUZZ20/FUZZFIX20/test-fuzzfix20; FUZZ21/FUZZFIX21/test-fuzzfix21 + make-gpt; FUZZ22/FUZZFIX22/test-fuzzfix22 + pack-bootimg; FUZZ23/FUZZFIX23/test-fuzzfix23; FUZZ24/FUZZFIX24/test-fuzzfix24; FUZZ25/FUZZFIX25/test-fuzzfix25; FDSCRIPT1 pair; SUITERUN2 pair). Derived whitelist = present-on-disk AND untracked-or-modified vs HEAD, minus HARD EXCLUDE, stable across all 5 polls: 5 files, 40130 B (<1 MiB, max 10618 B).
  - Untracked at STEP0-final, included (5): `PUSH347-AUDIT.md` (6163 B, sha256 `f4e645c2875382604ee2d318c075e917dae2401602b3da48761c34ac021305f4`), `scripts/test-push347.py` (8600 B, sha256 `bd6213beaa3d87f3cfbca91c6f55b31d784daa0c78b8cd52517965bbb01070d2`), `FUZZ19-AUDIT.md` (8379 B, sha256 `2170c402f082b4d36d03174c00480c1d4822e67998d740acbe1e19e07ccec89f`), `FUZZFIX19-AUDIT.md` (6370 B, sha256 `a5f6c0f2a295876daf09692ee85193aecb033037f7c660296e086766c8a4cf8f`), `scripts/test-fuzzfix19.py` (10618 B, sha256 `7b71f6b16f3d7d782bf29deb0d7ad9c5b35765995f508dda2b632fe1adb3a320`).
- Per-file excluded at STEP0-final:
  - Clean-tracked vs HEAD (already in PUSH347 `057b8a7…`, not staged, 14): `FUZZ18-AUDIT.md`, `FUZZFIX18-AUDIT.md`, `scripts/test-fuzzfix18.py`, `scripts/pit-parse.py` (8038 B, LIVE `b09d0adbac8338c331a41252283bfa41dc00b10e8fb355cbe99ba7489183a930` — brief expected modified, actual clean with expected hash), `scripts/capture-pit.sh` (8088 B, LIVE `9a3c57d92fee12897b2ebc256ec9156daeaa15feac136cafae7f67f5eacae376` — actual clean, hash as expected), `FUZZ21-AUDIT.md`, `FUZZFIX21-AUDIT.md`, `scripts/test-fuzzfix21.py`, `scripts/make-gpt.py` (3240 B, LIVE `8bd7f07505481ae7422f8a3ea341ba1c40a41e3055a0e971e1715229e12579ff` — actual clean, hash as expected), `FUZZ22-AUDIT.md`, `FUZZFIX22-AUDIT.md`, `scripts/test-fuzzfix22.py`, `scripts/pack-bootimg.py` (13764 B, LIVE `a024c9fa1476e9c0047d72d6c3f6793104a37944252caa460a0733c5cdbabe91` — actual clean, hash as expected), `scripts/test-suiterun2.py` (clean).
  - Absent at STEP0-final (12): `FUZZ20-AUDIT.md`, `FUZZFIX20-AUDIT.md`, `scripts/test-fuzzfix20.py`, `FUZZ23-AUDIT.md`, `FUZZFIX23-AUDIT.md`, `scripts/test-fuzzfix23.py`, `FUZZ24-AUDIT.md`, `FUZZFIX24-AUDIT.md`, `scripts/test-fuzzfix24.py`, `FUZZ25-AUDIT.md`, `FUZZFIX25-AUDIT.md`, `scripts/test-fuzzfix25.py`.
  - In-flight/unstable, per file, not staged (3): `scripts/test-fdscript1.py` appeared poll 3 (4826 B, `59e5fd9802ae992af4ad36d969a3453e3ce1d7183282e4f6600149ae53cc5ef8`, identical polls 3–5) but changed after poll 5 before commit to 4809 B (`b8f8899254f16322d946caa0268e3238e3b3b4d57829df9bc1bd2eefc036f569`) — staged-blob mismatch detected, pair unstaged, not committed; `FDSCRIPT1-AUDIT.md` appeared poll 4 (13357 B, `ec4e4edd5cf380fdf37e09b6c82d33454ac7b090fa6b7bd1ad00531e89f7a274`, identical polls 4–5) — excluded with its pair as in-flight; `SUITERUN2-AUDIT.md` first seen poll 5 (9658 B) — no stability interval, excluded.
  - HARD EXCLUDE, present/modified, not staged: `config/a71.env` (present 202 B, ignored/not in tree), `acpi/ASSERTSCAN-AUDIT.md` (M, 18361 B), `scripts/fd-build-windows9.sh` (M, 13411 B), `scripts/test-winpe-image.py` (M, 13511 B); always excluded: `out/**`, `tmp/**` (incl runner reports), `logs/**` (logs diff only), `vendor/**`, Downloads, gitignored `acpi/*.aml` (no force-add).
- Stability: polls 1–5 (12 s, cap reached). Polls 1–2 identical 5-file set (40130 B); `scripts/test-fdscript1.py` appeared poll 3, `FDSCRIPT1-AUDIT.md` poll 4, `SUITERUN2-AUDIT.md` poll 5. Freeze set = 5 files identical (sizes + sha256) in all 5 polls, HEAD unchanged throughout. `logs/phase-push348-step0.log`. Actual list governs over expected 34.

## Commit + push
- Staged: `git add --sparse -- <whitelist>` only (never `-A`, never force). FDSCRIPT1 pair was staged first provisionally (7 files); staged `scripts/test-fdscript1.py` blob (4809 B) != LIVE freeze (4826 B) was detected, both FDSCRIPT1 files unstaged (`git restore --staged --`), final staged set == 5-file STEP0 whitelist as a set, staged blobs == LIVE freeze bytes (`logs/phase-push348-add.log`, `logs/phase-push348-staged.log`).
- Commit: `b1f256994c4e1958ab804ff083ebc0df3f71a582`
  - Subject: `work: push347` (from actual list)
  - Parent: `057b8a7f855c25544038060bf991cb730a594ecd`
  - Diff: exactly 5 files, 40130 B, 673 insertions / 0 deletions (`logs/phase-push348-commit.log`).
- Push: no-force, `057b8a7..b1f2569 main -> main` (`logs/phase-push348-push.log`). `git ls-remote origin HEAD` == `b1f256994c4e1958ab804ff083ebc0df3f71a582` == HEAD.

## Pinned blobs (git show HEAD/COMMIT; LIVE at STEP0 quoted all actual)
- `scripts/pit-parse.py`: `b09d0adbac8338c331a41252283bfa41dc00b10e8fb355cbe99ba7489183a930` (== LIVE STEP0 == committed, clean-tracked unchanged)
- `scripts/pack-bootimg.py`: `a024c9fa1476e9c0047d72d6c3f6793104a37944252caa460a0733c5cdbabe91` (== LIVE STEP0 == committed, clean-tracked unchanged)
- `scripts/make-gpt.py`: `8bd7f07505481ae7422f8a3ea341ba1c40a41e3055a0e971e1715229e12579ff` (== LIVE STEP0 == committed, clean-tracked unchanged)
- `scripts/capture-pit.sh`: `9a3c57d92fee12897b2ebc256ec9156daeaa15feac136cafae7f67f5eacae376` (== LIVE STEP0 == committed, clean-tracked unchanged)
- `scripts/check-acpi.py`: `24ef4fed86c242600e64e5226c660f0f04ecaac6ce16476a748fed03c2c87433` (== LIVE STEP0 == committed, clean-tracked unchanged)
- `scripts/run-host-tests.py`: `e40540853c0f08c428ae4c98618516b04281d79417373f0df68dd6710757a538` (== LIVE STEP0 == committed, clean-tracked unchanged)
- LIVE rule in harness: committed pins verified on HEAD+COMMIT blobs for all 6; LIVE quoted at STEP0; LIVE mismatch (post-STEP0 edit by an in-flight lane) is NOTE only.

## Harness
- `scripts/test-push348.py` (stdlib only): whitelist in commit/HEAD tree 5/5, show/diff == whitelist, 6 pinned sha256 (HEAD+COMMIT plus LIVE NOTE), exclusions absent (tree + diff; logs diff only), clean/absent/in-flight step0 paths not in diff, blobs ≤1 MiB total 40130 B, remote==HEAD (ls-remote retried ≤3), commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push348.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push348-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push348-pass.log`.
- Scratch `tmp/phase-push348/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push348-cleanup.log`.

## Deliverables (this lane, not in the PUSH348 commit)
- `PUSH348-AUDIT.md` (this file) and `scripts/test-push348.py` — untracked, for PUSH349; `logs/phase-push348-*.log` (step0, add, staged, commit, push, seed, pass, cleanup).
