# PUSH351 — commit+push since PUSH350

## STEP0
- HEAD (expected, actual): `58280d7db0a364b74524e20fd2b4c24d13d3e057` — match.
- Candidate universe: 35 lane-expected paths (PUSH350 pair; FUZZ21 trio + make-gpt; FUZZ22 trio + pack-bootimg; FUZZ23 trio + extract-stock-drivers; FUZZ24 trio; FUZZ25 trio; FUZZ26 trio + build-fd14; FUZZ27 trio; FUZZ28 trio + make-production-image; SUITERUN3 pair; SUITETRIAGE2 pair). Derived whitelist = present-on-disk AND untracked-or-modified vs HEAD, minus HARD EXCLUDE, polls 1–5 (12 s): polls 1–4 = 3 files, 34276 B; poll5 `scripts/build-fd14.sh` changed → unstable-excluded. Final whitelist: 2 files, 15732 B (<1 MiB, max 9361 B).
  - Included stable (2): `PUSH350-AUDIT.md` (6371 B, `1fb1f4439de3d02599edcfd4712d6bda63e3f9c6b37c4250341a95a31d40c744`, ??), `scripts/test-push350.py` (9361 B, `1013860e62772fccd4242ef11446c68f47a77f996f2b4973e4dcc6c43297c3d7`, ??).
- Per-file excluded at STEP0-final:
  - Clean-tracked vs HEAD (already committed, not staged, 13): `FUZZ21-AUDIT.md`, `FUZZFIX21-AUDIT.md`, `scripts/test-fuzzfix21.py`, `scripts/make-gpt.py` (3240 B, LIVE `8bd7f07505481ae7422f8a3ea341ba1c40a41e3055a0e971e1715229e12579ff`), `FUZZ22-AUDIT.md`, `FUZZFIX22-AUDIT.md`, `scripts/test-fuzzfix22.py`, `scripts/pack-bootimg.py` (13764 B, LIVE `a024c9fa1476e9c0047d72d6c3f6793104a37944252caa460a0733c5cdbabe91`), `FUZZ23-AUDIT.md`, `FUZZFIX23-AUDIT.md`, `scripts/test-fuzzfix23.py`, `scripts/extract-stock-drivers.py` (11073 B, LIVE `dc738dd0d50464b4e453e72ede936020e479701bc0176d3ca2464d952bd520a4`), `scripts/make-production-image.py` (15874 B, LIVE `da27d31877dcfa6f8176043e6406a4232a326cea6f9ec12a3230f43dc551df49`, clean — FUZZFIX28 did not modify it during polls).
  - Absent at STEP0-final (19): `FUZZ24-AUDIT.md`, `FUZZFIX24-AUDIT.md`, `scripts/test-fuzzfix24.py`, `FUZZ25-AUDIT.md`, `FUZZFIX25-AUDIT.md`, `scripts/test-fuzzfix25.py`, `FUZZ26-AUDIT.md`, `FUZZFIX26-AUDIT.md`, `scripts/test-fuzzfix26.py`, `FUZZ27-AUDIT.md`, `FUZZFIX27-AUDIT.md`, `scripts/test-fuzzfix27.py`, `FUZZ28-AUDIT.md`, `FUZZFIX28-AUDIT.md`, `scripts/test-fuzzfix28.py`, `SUITERUN3-AUDIT.md`, `scripts/test-suiterun3.py`, `SUITETRIAGE2-AUDIT.md`, `scripts/test-suitetriage2.py`.
  - In-flight/unstable, per file, not staged (1): `scripts/build-fd14.sh` — polls 1–4 18544 B `80df8ee2ae5b1a0c66612b344545af0cee45bee8b385f571469d6d524b0e55fa`, poll5 19095 B `6bc090edf3225e8f28d8d838f2614ba05336c7f9fa45839cb6d6b2333ff5b260`, post-poll recheck 20186 B `fbdc28e1b107e3cf23c458842d53acc97d3524b7a79b8de44afbabc805036316` — still changing, excluded. Stable-clean watch, excluded as clean not unstable: `scripts/check-acpi.py` (63062 B, `c7033f547f950b272eccb1b36b7f212162e19aee07817ca74849b136bebd304f` all polls, FUZZFIX27 lane did not supersede), `scripts/fd-build-windows11.sh` (23504 B, `ecb0eca0fb01dff766ec30494d3d30b3d902245025b3ceff953085daff1ea8f8` all polls, FUZZFIX26 lane did not supersede).
  - HARD EXCLUDE, present/modified, not staged: `config/a71.env` (202 B, ignored/not in tree), `acpi/ASSERTSCAN-AUDIT.md` (M, 18361 B), `scripts/fd-build-windows9.sh` (M, 13411 B), `scripts/test-winpe-image.py` (M, 13511 B); always excluded: `out/**`, `tmp/**` (incl runner reports), `logs/**` (logs diff only), `vendor/**`, Downloads, gitignored `acpi/*.aml` (no force-add).
- Stability: polls 1–5 (12 s, cap reached). Polls 1–4 identical 3-file set; poll5 build-fd14 changed → excluded unstable, remaining 2 identical in all polls, HEAD unchanged throughout; post-poll recheck of both identical before staging. `logs/phase-push351-step0.log`. Actual list governs over expected 35.

## Commit + push
- Staged: `git add --sparse -- <whitelist>` only (never `-A`, never force). Final staged set == 2-file STEP0 whitelist as a set, staged blobs == LIVE freeze bytes (`logs/phase-push351-add.log`, `logs/phase-push351-staged.log`).
- Commit: `50e74b810925ac78077b8e8ace22bffd33263281`
  - Subject: `work: push350` (from actual list)
  - Parent: `58280d7db0a364b74524e20fd2b4c24d13d3e057`
  - Diff: exactly 2 files, 15732 B, 169 insertions (`logs/phase-push351-commit.log`).
- Push: no-force, `58280d7..50e74b8 main -> main`; final `git ls-remote origin HEAD` == `50e74b810925ac78077b8e8ace22bffd33263281` == HEAD (`logs/phase-push351-push.log`).

## Pinned blobs (git show HEAD/COMMIT; LIVE at STEP0 quoted all actual)
- `scripts/make-gpt.py`: `8bd7f07505481ae7422f8a3ea341ba1c40a41e3055a0e971e1715229e12579ff` (== LIVE STEP0 == committed, clean-tracked unchanged)
- `scripts/pack-bootimg.py`: `a024c9fa1476e9c0047d72d6c3f6793104a37944252caa460a0733c5cdbabe91` (== LIVE STEP0 == committed, clean-tracked unchanged)
- `scripts/extract-stock-drivers.py`: `dc738dd0d50464b4e453e72ede936020e479701bc0176d3ca2464d952bd520a4` (== LIVE STEP0 == committed, clean-tracked unchanged)
- `scripts/build-fd14.sh`: `9faf60badfa16e621366e678766df4533a01904ac2baa229b6e23e2eff5abe95` (== HEAD/COMMIT blob; LIVE unstable-excluded, see STEP0 — polls1-4 `80df8ee2ae5b1a0c66612b344545af0cee45bee8b385f571469d6d524b0e55fa`, poll5 `6bc090edf3225e8f28d8d838f2614ba05336c7f9fa45839cb6d6b2333ff5b260`, post-poll `fbdc28e1b107e3cf23c458842d53acc97d3524b7a79b8de44afbabc805036316`)
- `scripts/check-acpi.py`: `c7033f547f950b272eccb1b36b7f212162e19aee07817ca74849b136bebd304f` (== LIVE STEP0 == committed, clean-tracked unchanged all polls)
- `scripts/run-host-tests.py`: `e40540853c0f08c428ae4c98618516b04281d79417373f0df68dd6710757a538` (== LIVE STEP0 == committed, clean at STEP0; post-STEP0 LIVE edits by in-flight lane NOTE only)
- LIVE rule in harness: committed pins verified on HEAD+COMMIT blobs for all 6; LIVE quoted at STEP0; LIVE mismatch (post-STEP0 edit by an in-flight lane) is NOTE only.

## Harness
- `scripts/test-push351.py` (stdlib only): whitelist in commit/HEAD tree 2/2, show/diff == whitelist, 6 pinned sha256 (HEAD+COMMIT plus LIVE NOTE), exclusions absent (tree + diff; logs diff only), clean/absent/inflight step0 paths not in diff, blobs ≤1 MiB total 15732 B, remote==HEAD (ls-remote retried ≤3), commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push351.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push351-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push351-pass.log`.
- Scratch `tmp/phase-push351/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push351-cleanup.log`.

## Deliverables (this lane, not in the PUSH351 commit)
- `PUSH351-AUDIT.md` (this file) and `scripts/test-push351.py` — untracked, for PUSH352; `logs/phase-push351-*.log` (step0, add, staged, commit, push, seed, pass, cleanup).
