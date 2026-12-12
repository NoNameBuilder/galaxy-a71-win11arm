# PUSH349 — commit+push since PUSH348

## STEP0
- HEAD (expected, actual): `b1f256994c4e1958ab804ff083ebc0df3f71a582` — match.
- Candidate universe: 35 lane-expected paths (PUSH348 pair; FDSCRIPT1 pair; FDFIX1 pair + fd-build-windows11; FUZZ20 trio + check-acpi; FUZZ21 trio + make-gpt; FUZZ22 trio + pack-bootimg; FUZZ23 trio + extract-stock-drivers; FUZZ24 trio; FUZZ25 trio; SUITERUN2 pair; SUITERUN3 pair; SUITETRIAGE2 pair). Derived whitelist = present-on-disk AND untracked-or-modified vs HEAD, minus HARD EXCLUDE, stable across all 5 polls: 12 files, 171711 B (<1 MiB, max 63062 B).
  - Included stable (12): `PUSH348-AUDIT.md` (6885 B, `49d259bb425b09e007795929623d29a8a0b13c095bb495527c37acef72b55123`, ??), `scripts/test-push348.py` (9333 B, `0f856816d9e42ff9e6857cabf952251b465a78a1b55b12445ebce1777365ce07`, ??), `FDSCRIPT1-AUDIT.md` (13357 B, `ec4e4edd5cf380fdf37e09b6c82d33454ac7b090fa6b7bd1ad00531e89f7a274`, ?? — current stable, supersedes PUSH348 post-freeze change), `scripts/test-fdscript1.py` (4809 B, `b8f8899254f16322d946caa0268e3238e3b3b4d57829df9bc1bd2eefc036f569`, ??), `scripts/fd-build-windows11.sh` (23504 B, `ecb0eca0fb01dff766ec30494d3d30b3d902245025b3ceff953085daff1ea8f8`, M — actual supersedes expected `f047066b…`), `scripts/check-acpi.py` (63062 B, `c7033f547f950b272eccb1b36b7f212162e19aee07817ca74849b136bebd304f`, M), `FUZZ23-AUDIT.md` (9772 B, `ee9dbed2178764929224e28b14e610be95eb82ed0d563b90c8c84deda0ffa4a4`, ??), `FUZZFIX23-AUDIT.md` (5039 B, `023f80c52d2a432e39a25aac1aa0fd042aa1c8a79d315c23018f2acb770d926d`, ??), `scripts/test-fuzzfix23.py` (9979 B, `ef84f254be54703f1b603c3b22895e0ef4745024c07b1416219bf736a68a8041`, ??), `scripts/extract-stock-drivers.py` (11073 B, `dc738dd0d50464b4e453e72ede936020e479701bc0176d3ca2464d952bd520a4`, M), `SUITERUN2-AUDIT.md` (9658 B, `56ff9222fd4ee33dadb00f7e529967aff7cb02eca57f4b102813c2513313b6d0`, ??), `scripts/test-suiterun2.py` (5240 B, `326168ede02ef9a03205859d76e1ce8a0c5a4c48a6547d3d362e49f76b99c72f`, M).
- Per-file excluded at STEP0-final:
  - Clean-tracked vs HEAD (already committed, not staged, 8): `FUZZ21-AUDIT.md`, `FUZZFIX21-AUDIT.md`, `scripts/test-fuzzfix21.py`, `scripts/make-gpt.py` (3240 B, LIVE `8bd7f07505481ae7422f8a3ea341ba1c40a41e3055a0e971e1715229e12579ff` — actual clean, hash as expected), `FUZZ22-AUDIT.md`, `FUZZFIX22-AUDIT.md`, `scripts/test-fuzzfix22.py`, `scripts/pack-bootimg.py` (13764 B, LIVE `a024c9fa1476e9c0047d72d6c3f6793104a37944252caa460a0733c5cdbabe91` — actual clean, hash as expected).
  - Absent at STEP0-final (14): `FDFIX1-AUDIT.md`, `FUZZ20-AUDIT.md`, `FUZZFIX20-AUDIT.md`, `scripts/test-fuzzfix20.py`, `FUZZ24-AUDIT.md`, `FUZZFIX24-AUDIT.md`, `scripts/test-fuzzfix24.py`, `FUZZ25-AUDIT.md`, `FUZZFIX25-AUDIT.md`, `scripts/test-fuzzfix25.py`, `SUITERUN3-AUDIT.md`, `scripts/test-suiterun3.py`, `SUITETRIAGE2-AUDIT.md`, `scripts/test-suitetriage2.py`.
  - In-flight/unstable, per file, not staged (1): `scripts/test-fdfix1.py` appeared poll 3 (9561 B, `1c13c95e89c49da19b24dc82c409dd2ae77403caff9cd32265daee426efea8b4`, identical polls 3–5) — not stable across all 5 polls and companion `FDFIX1-AUDIT.md` absent throughout (lane incomplete at cap), excluded for next push.
  - HARD EXCLUDE, present/modified, not staged: `config/a71.env` (202 B, ignored/not in tree), `acpi/ASSERTSCAN-AUDIT.md` (M, 18361 B), `scripts/fd-build-windows9.sh` (M, 13411 B), `scripts/test-winpe-image.py` (M, 13511 B); always excluded: `out/**`, `tmp/**` (incl runner reports), `logs/**` (logs diff only), `vendor/**`, Downloads, gitignored `acpi/*.aml` (no force-add).
- Stability: polls 1–5 (12 s, cap reached). Polls 1–2 identical 12-file set (171711 B); `scripts/test-fdfix1.py` appeared poll 3 making polls 3–5 13 files (181272 B). Freeze set = 12 files identical (sizes + sha256) in all 5 polls, HEAD unchanged throughout; post-poll recheck of all 12 identical before staging. `logs/phase-push349-step0.log`. Actual list governs over expected 35.

## Commit + push
- Staged: `git add --sparse -- <whitelist>` only (never `-A`, never force). Final staged set == 12-file STEP0 whitelist as a set, staged blobs == LIVE freeze bytes (`logs/phase-push349-add.log`, `logs/phase-push349-staged.log`).
- Commit: `b6a00157a9720a323ca964eb41cf1b3e84b12ef3`
  - Subject: `work: push348, fdscript1, fd11, check-acpi, fuzz23, suiterun2` (from actual list)
  - Parent: `b1f256994c4e1958ab804ff083ebc0df3f71a582`
  - Diff: exactly 12 files, 171711 B, 1227 insertions / 49 deletions (`logs/phase-push349-commit.log`).
- Push: no-force, `b1f2569..b6a0015 main -> main` (first attempt tool-timed-out during post-push ls-remote check; retry reported up-to-date; final `git ls-remote origin HEAD` == `b6a00157a9720a323ca964eb41cf1b3e84b12ef3` == HEAD, `logs/phase-push349-push.log`).

## Pinned blobs (git show HEAD/COMMIT; LIVE at STEP0 quoted all actual)
- `scripts/pack-bootimg.py`: `a024c9fa1476e9c0047d72d6c3f6793104a37944252caa460a0733c5cdbabe91` (== LIVE STEP0 == committed, clean-tracked unchanged)
- `scripts/make-gpt.py`: `8bd7f07505481ae7422f8a3ea341ba1c40a41e3055a0e971e1715229e12579ff` (== LIVE STEP0 == committed, clean-tracked unchanged)
- `scripts/fd-build-windows11.sh`: `ecb0eca0fb01dff766ec30494d3d30b3d902245025b3ceff953085daff1ea8f8` (== LIVE STEP0 == committed, modified in whitelist)
- `scripts/check-acpi.py`: `c7033f547f950b272eccb1b36b7f212162e19aee07817ca74849b136bebd304f` (== LIVE STEP0 == committed, modified in whitelist)
- `scripts/run-host-tests.py`: `e40540853c0f08c428ae4c98618516b04281d79417373f0df68dd6710757a538` (== LIVE STEP0 == committed, clean-tracked unchanged)
- `scripts/suite-report.py`: `81ce0b56f7a5e208cb8ab44902b9c2f820d0c25a2d0bd140a678cef40a79b24f` (== LIVE STEP0 == committed, clean-tracked unchanged)
- LIVE rule in harness: committed pins verified on HEAD+COMMIT blobs for all 6; LIVE quoted at STEP0; LIVE mismatch (post-STEP0 edit by an in-flight lane) is NOTE only.

## Harness
- `scripts/test-push349.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, 6 pinned sha256 (HEAD+COMMIT plus LIVE NOTE), exclusions absent (tree + diff; logs diff only), clean/absent/in-flight step0 paths not in diff, blobs ≤1 MiB total 171711 B, remote==HEAD (ls-remote retried ≤3), commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push349.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push349-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push349-pass.log`.
- Scratch `tmp/phase-push349/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push349-cleanup.log`.

## Deliverables (this lane, not in the PUSH349 commit)
- `PUSH349-AUDIT.md` (this file) and `scripts/test-push349.py` — untracked, for PUSH350; `logs/phase-push349-*.log` (step0, add, staged, commit, push, seed, pass, cleanup).
