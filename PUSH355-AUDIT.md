# PUSH355 — commit+push since PUSH354

## STEP0
- HEAD (expected, actual): `700baa6722586e3374a7fa8e36e44802c37a5183` — match.
- Candidate universe: 25 lane-expected paths (PUSH354 pair; FUZZ31 trio; FUZZ32 trio + `scripts/suite-report.py`/`scripts/run-host-tests.py` (FUZZFIX32 fixed, modified); FUZZ33 trio; FUZZ34 trio; FUZZ35 trio; SUITERUN4 pair; SUITEFIX2 pair; HAKIOSORIG1 pair). Derived whitelist = present-on-disk AND untracked-or-modified vs HEAD, minus HARD EXCLUDE, polls 0–4 (12 s): every poll identical 11 files / 101265 B, HEAD unchanged throughout (`logs/phase-push355-step0.log`). No transient, no unstable/inflight file at STEP0. Final whitelist: 11 files, 101265 B (<1 MiB).
  - Included stable (11): `PUSH354-AUDIT.md` (7842 B, `27948f505e6d9dc488a8daef5bd29f8bf8719b979d3fff7c74f1795ffc7d8bf4`, ??), `scripts/test-push354.py` (10355 B, `2e57f23dcbbfb8435462b75d913c3e967a00b8556e1f2c1cea5d6a586bcef9bc`, ??), `FUZZ31-AUDIT.md` (8466 B, `bf7301e3d594fb1ef32a592873e38adeeae5e3b88dd65381ea8ac1e3d07715a3`, ??), `FUZZFIX31-AUDIT.md` (6042 B, `790eb3dbdeec1d05fe1808b2691b9107efdf2e6ba413d4fc7ce584682e2c8944`, ??), `scripts/test-fuzzfix31.py` (9017 B, `4e25a3e32402f6e223c8df1a9545322a8d5c33ed48b3a0f2bab2e1abb76a87fe`, ??), `FUZZ32-AUDIT.md` (10719 B, `007620bc664d5bd5b633b22fe78ebdc769748673b5de41d75f38583510cb7d37`, ??), `FUZZFIX32-AUDIT.md` (6486 B, `65750b14bf6a452314126baf0a16caf33b72c947ade412b4423e5ed6dd3db5a6`, ??), `scripts/test-fuzzfix32.py` (8202 B, `1e13053560c34028959ad0b04f90cd9bae1c2261c906afc011fe31bd97b41033`, ??), `scripts/suite-report.py` (18068 B, `1d287e8f424d104c52f4c328996a9ab7edebea7f1f82bd73e9ddccb42cf3a05c`, M), `scripts/run-host-tests.py` (10404 B, `728632f5f595130f0f744645d5c2c383e8cc1e9161e5e2ba655bbbd09b31809e`, M), `scripts/test-suiterun4.py` (5664 B, `71c2d86a60feab7cff8f7a41be43ad631d3e4045ca2ece3a20eb1bd3267108f2`, ??).
- Per-file excluded at STEP0-final:
  - Clean-tracked vs HEAD (already committed, not staged, 2): `SUITEFIX2-AUDIT.md` (10533 B, LIVE `b7dcb6b346d48fb3a8d4a39d9120e99e2244da8876ddd16f5daeff8b34e30f57`, committed in PUSH354), `scripts/test-suitefix2.py` (3907 B, LIVE `56608672920e061cf3af527c7246701f58d1c62c468c264337dae95efc50bd1e`, committed in PUSH353). Actual governs: SUITEFIX2 pair already pushed, nothing to stage.
  - Absent/not-on-disk at STEP0-final (12): `FUZZ33-AUDIT.md`, `FUZZFIX33-AUDIT.md`, `scripts/test-fuzzfix33.py`, `FUZZ34-AUDIT.md`, `FUZZFIX34-AUDIT.md`, `scripts/test-fuzzfix34.py`, `FUZZ35-AUDIT.md`, `FUZZFIX35-AUDIT.md`, `scripts/test-fuzzfix35.py`, `SUITERUN4-AUDIT.md`, `HAKIOSORIG1-AUDIT.md`, `scripts/test-hakiosorig1.py` (FUZZ33 lane still running concurrently at STEP0 — not disturbed; HAKIOSORIG1 build lane still running concurrently — not disturbed, its clone scratch `tmp/phase-hakiosorig1/` state-excluded, no git ops on it; no hakios clone dirs in repo tree).
  - In-flight/unstable at STEP0-final: none in universe (0). All 11 present files identical (size+sha256) across polls 0–4.
  - Modified/untracked-not-staged outside universe (2, pin files only): `scripts/fetch-stock-cp-csc.py` (M), `scripts/deploy-winpe-pe.py` (??, no committed blob at parent; see Pinned blobs).
  - HARD EXCLUDE, present/modified, not staged: `config/a71.env` (present, ignored/not tracked), `acpi/ASSERTSCAN-AUDIT.md` (M), `scripts/test-winpe-image.py` (M), `scripts/fd-build-windows9.sh` (M); always excluded: `out/**`, `tmp/**` (incl runner reports + `tmp/phase-hakiosorig1/` clone scratch), `logs/**`, `vendor/**`, Downloads, gitignored `acpi/*.aml`.
- Stability: polls 0–4 (12 s) all identical 11 files/101265 B, HEAD unchanged; pre-commit staged-blob recheck == LIVE freeze bytes for all 11 (`logs/phase-push355-staged.log`). `logs/phase-push355-step0.log`. Actual list governs over expected 25.

## Commit + push
- Staged: `git add --sparse -- <whitelist>` only (never `-A`, never force); final staged set == 11-file STEP0 whitelist, staged blobs == LIVE freeze bytes (`logs/phase-push355-staged.log`).
- Commit: `df543c45699e7e767194e38b5fe1055ab36a38ca`
  - Subject: `work: push354, fuzz31, fuzz32, suiterun4-test` (from actual list; suite-report/run-host-tests modifications are FUZZFIX32's edits, SUITERUN4 audit absent so test-only named)
  - Parent: `700baa6722586e3374a7fa8e36e44802c37a5183`
  - Diff: exactly 11 files, 101265 B blobs, 1368 insertions, 20 deletions (`logs/phase-push355-commit.log`).
- Push: no-force, `700baa6..df543c4 main -> main`; final `git ls-remote origin HEAD` == `df543c45699e7e767194e38b5fe1055ab36a38ca` == HEAD (`logs/phase-push355-push.log`).

## Pinned blobs (git show HEAD/COMMIT; LIVE at STEP0 quoted all actual)
- `scripts/check-acpi.py`: `0212bd017288f29bfb947fe08f47247b1e9f41cb57bbf655d0668dbc05060000` (== LIVE STEP0 == committed, clean-tracked unchanged)
- `scripts/make-production-image.py`: `24ad2d4334c9c62850addd8477e066d7db62b2aa0c3c913211a6b1219690abb7` (== LIVE STEP0 == committed, clean-tracked unchanged)
- `scripts/fetch-stock-cp-csc.py`: pin/committed `244b13e1d5b9a560a652cc0cf64e58399351eff3a733881ba2842f394daadfcd`; LIVE STEP0 `e68a5e8739e930a399276d93a2f1e835952416b9a8a773cba7fd01cd60ebf828` (8339 B, polls 0–4 stable) — pre-existing modified vs HEAD at STEP0, outside universe, not staged. NOTE only.
- `scripts/deploy-winpe-pe.py`: no committed blob at parent (untracked, `git show HEAD:` empty); LIVE STEP0 `b7f676dfbbcf8ed57da80f22c042e042a381b60f3b72e3236049f59c0363be7b` (16860 B, polls 0–4 stable) — outside universe, not staged. Actual governs over prompt pin expectation: no committed blob exists to assert equality against; harness asserts absence from HEAD/COMMIT tree + diff and quotes LIVE. NOTE only.
- `scripts/suite-report.py`: pin/committed (this commit) `1d287e8f424d104c52f4c328996a9ab7edebea7f1f82bd73e9ddccb42cf3a05c` (== LIVE STEP0, in whitelist); parent blob `81ce0b56f7a5e208cb8ab44902b9c2f820d0c25a2d0bd140a678cef40a79b24f`. FUZZFIX32 edit; SUITERUN4 runner (loaded pre-edit process) is that lane's, not disturbed.
- `scripts/run-host-tests.py`: pin/committed (this commit) `728632f5f595130f0f744645d5c2c383e8cc1e9161e5e2ba655bbbd09b31809e` (== LIVE STEP0, in whitelist); parent blob `e40540853c0f08c428ae4c98618516b04281d79417373f0df68dd6710757a538`. FUZZFIX32 edit.
- LIVE rule in harness: committed pins verified on HEAD+COMMIT blobs for the 5 tracked pins; deploy-winpe-pe absence verified (no parent blob); LIVE quoted at STEP0 for all 6 (poll0==poll4). LIVE mismatch for fetch-stock (pre-existing STEP0 modification) is NOTE only.

## Harness
- `scripts/test-push355.py` (stdlib only): whitelist in commit/HEAD tree 11/11, show/diff == whitelist, 5 pinned sha256 (HEAD+COMMIT plus LIVE/LIVE_STEP0 NOTE) + deploy absence/LIVE NOTE, exclusions absent (tree + diff; logs diff only), clean/absent/modified-not-staged step0 paths not in diff, blobs ≤1 MiB total 101265 B, remote==HEAD (ls-remote retried ≤3), commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push355.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push355-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push355-pass.log`.
- Scratch `tmp/phase-push355/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push355-cleanup.log`.

## Deliverables (this lane, not in the PUSH355 commit)
- `PUSH355-AUDIT.md` (this file) and `scripts/test-push355.py` — untracked, for PUSH356; `logs/phase-push355-*.log` (step0, staged, commit, push, seed, pass, cleanup).
