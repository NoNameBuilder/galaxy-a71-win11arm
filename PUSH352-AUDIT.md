# PUSH352 — commit+push since PUSH351

## STEP0
- HEAD (expected, actual): `50e74b810925ac78077b8e8ace22bffd33263281` — match.
- Candidate universe: 39 lane-expected paths (PUSH351 pair; FUZZ21 trio + make-gpt; FUZZ22 trio + pack-bootimg; FUZZ23 trio + extract-stock-drivers; FUZZ24 trio; FUZZ25 trio; FUZZ26 trio + build-fd14; FUZZ27 trio + check-acpi; FUZZ28 trio + make-production-image; FUZZ29 trio; SUITERUN3 pair; SUITETRIAGE2 pair). Derived whitelist = present-on-disk AND untracked-or-modified vs HEAD, minus HARD EXCLUDE, polls 0–4 (12 s): poll0 11 files/14 missing; poll1 12 files/13 missing (`SUITETRIAGE2-AUDIT.md` appeared, changed poll2); polls 2–4 + final recheck identical. Final whitelist: 12 files, 109263 B (<1 MiB).
  - Included stable (12): `PUSH351-AUDIT.md` (6675 B, `b6acc1c9de29aa147eca949872e695756e7f6f8531621149c65b5d68855587f5`, ??), `scripts/test-push351.py` (10037 B, `8d220e4ee6fb150d1673f84d51e20788552b35275df24e7a85c4c10c22648d9a`, ??), `FUZZ24-AUDIT.md` (5151 B, `fb57eeae2ea5fbb561db1bbc0d2369609b673c93cd17bfbb53b69da95466c841`, ??), `FUZZFIX24-AUDIT.md` (4929 B, `e4997fb333be6c3c36d0a427899678d875b92b1d71ada1bfcce11e71fbb514d5`, ??), `scripts/test-fuzzfix24.py` (8693 B, `ab9915dad41fdedb249cf551876e210e5ec7b67152166c77ede0b3fcd6aafe65`, ??; pre-poll probe 8871 B `9e15aaf5f2e619dab4c4eed01711aa0b03ba6a63dfcb4ce0098c889bb498abf8`, stale, stable polls onward), `scripts/test-fuzzfix25.py` (10859 B, `6f0ffb63e4432d459bea8e5a23dd4d67dc6607af0d4f051e4655b694c764d0d7`, ??), `FUZZ26-AUDIT.md` (7134 B, `0ee1f0743abca2374d207e2669a156e262641fed1376b705925b459d12660ca4`, ??), `FUZZFIX26-AUDIT.md` (4741 B, `e03023fbdb4f1bd399f3528dcec0867bb1a6b213b1cf81147abdcd28d0376f11`, ??), `scripts/test-fuzzfix26.py` (11741 B, `6fd4b269ec594e14cf48d0762f950a43ebc6346ecf4bd03f6dc85014a36dc7d7`, ??), `scripts/build-fd14.sh` (20186 B, `fbdc28e1b107e3cf23c458842d53acc97d3524b7a79b8de44afbabc805036316`, M — stable now, was unstable in PUSH351), `SUITETRIAGE2-AUDIT.md` (13243 B, `c8d033c861ee27e0ddf4b0fc4930967d9a3f47a178afae9e4ed038a5a7f56540`, ??, appeared poll1/changed poll2/stable after), `scripts/test-suitetriage2.py` (5874 B, `533d4cfbc854aaf14c56b5001627de93a0a095483d2153a3cb6a29e9114f3cc8`, ??).
- Per-file excluded at STEP0-final:
  - Clean-tracked vs HEAD (already committed, not staged, 14): `FUZZ21-AUDIT.md`, `FUZZFIX21-AUDIT.md`, `scripts/test-fuzzfix21.py`, `scripts/make-gpt.py` (3240 B, LIVE `8bd7f07505481ae7422f8a3ea341ba1c40a41e3055a0e971e1715229e12579ff`), `FUZZ22-AUDIT.md`, `FUZZFIX22-AUDIT.md`, `scripts/test-fuzzfix22.py`, `scripts/pack-bootimg.py` (13764 B, LIVE `a024c9fa1476e9c0047d72d6c3f6793104a37944252caa460a0733c5cdbabe91`), `FUZZ23-AUDIT.md`, `FUZZFIX23-AUDIT.md`, `scripts/test-fuzzfix23.py`, `scripts/extract-stock-drivers.py` (11073 B, LIVE `dc738dd0d50464b4e453e72ede936020e479701bc0176d3ca2464d952bd520a4`), `scripts/check-acpi.py` (63062 B, LIVE `c7033f547f950b272eccb1b36b7f212162e19aee07817ca74849b136bebd304f`, clean — FUZZFIX27 did not modify it), `scripts/make-production-image.py` (15874 B, LIVE `da27d31877dcfa6f8176043e6406a4232a326cea6f9ec12a3230f43dc551df49`, clean — FUZZFIX28 did not modify it).
  - Absent/not-on-disk at STEP0-final (13): `FUZZ25-AUDIT.md`, `FUZZFIX25-AUDIT.md`, `FUZZ27-AUDIT.md`, `FUZZFIX27-AUDIT.md`, `scripts/test-fuzzfix27.py`, `FUZZ28-AUDIT.md`, `FUZZFIX28-AUDIT.md`, `scripts/test-fuzzfix28.py`, `FUZZ29-AUDIT.md`, `FUZZFIX29-AUDIT.md`, `scripts/test-fuzzfix29.py`, `SUITERUN3-AUDIT.md`, `scripts/test-suiterun3.py`.
  - In-flight/unstable, per file, not staged (0 at final): none of the 12 changed polls 2–4 or final recheck. Earlier transients (now stable, staged): `SUITETRIAGE2-AUDIT.md` poll1→2, `scripts/test-fuzzfix24.py` pre-poll→poll0.
  - HARD EXCLUDE, present/modified, not staged: `config/a71.env` (ignored/not in tree), `acpi/ASSERTSCAN-AUDIT.md` (M), `scripts/fd-build-windows9.sh` (M), `scripts/test-winpe-image.py` (M); always excluded: `out/**`, `tmp/**` (incl runner reports), `logs/**` (logs diff only), `vendor/**`, Downloads, gitignored `acpi/*.aml` (no force-add).
- Stability: polls 0–4 (12 s, cap reached). Poll0 11 files, poll1 SUITETRIAGE2 appeared, poll2 it changed, polls 2–4 + post-poll recheck identical 12-file set, HEAD unchanged throughout; pre-add recheck == step0 hashes for all 12. `logs/phase-push352-poll.log`, `logs/phase-push352-step0.log`, `logs/phase-push352-recheck.log`. Actual list governs over expected 39.

## Commit + push
- Staged: `git add --sparse -- <whitelist>` only (never `-A`, never force). Final staged set == 12-file STEP0 whitelist, staged blobs == LIVE freeze bytes (`logs/phase-push352-add.log`, `logs/phase-push352-staged.log`).
- Commit: `1d90865f7c91468253dd47fd42f285aa7776bf6a`
  - Subject: `work: push351, fuzz24, fuzz25, fuzz26, suitetriage2, build-fd14` (from actual list)
  - Parent: `50e74b810925ac78077b8e8ace22bffd33263281`
  - Diff: exactly 12 files, 109263 B blobs, 1654 insertions, 13 deletions (`logs/phase-push352-commit.log`).
- Push: no-force, `50e74b8..1d90865 main -> main`; final `git ls-remote origin HEAD` == `1d90865f7c91468253dd47fd42f285aa7776bf6a` == HEAD (`logs/phase-push352-push.log`).

## Pinned blobs (git show HEAD/COMMIT; LIVE at STEP0 quoted all actual)
- `scripts/build-fd14.sh`: `fbdc28e1b107e3cf23c458842d53acc97d3524b7a79b8de44afbabc805036316` (== LIVE STEP0 == committed; expected pin match)
- `scripts/check-acpi.py`: `c7033f547f950b272eccb1b36b7f212162e19aee07817ca74849b136bebd304f` (== LIVE STEP0 == committed, clean-tracked unchanged; base pin match)
- `scripts/make-gpt.py`: `8bd7f07505481ae7422f8a3ea341ba1c40a41e3055a0e971e1715229e12579ff` (== LIVE STEP0 == committed, clean-tracked unchanged; expected pin match)
- `scripts/pack-bootimg.py`: `a024c9fa1476e9c0047d72d6c3f6793104a37944252caa460a0733c5cdbabe91` (== LIVE STEP0 == committed, clean-tracked unchanged; expected pin match)
- `scripts/extract-stock-drivers.py`: `dc738dd0d50464b4e453e72ede936020e479701bc0176d3ca2464d952bd520a4` (== LIVE STEP0 == committed, clean-tracked unchanged; expected pin match)
- `scripts/make-production-image.py`: `da27d31877dcfa6f8176043e6406a4232a326cea6f9ec12a3230f43dc551df49` (== LIVE STEP0 == committed, clean-tracked unchanged)
- LIVE rule in harness: committed pins verified on HEAD+COMMIT blobs for all 6; LIVE quoted at STEP0; LIVE mismatch (post-STEP0 edit by an in-flight lane) is NOTE only.

## Harness
- `scripts/test-push352.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, 6 pinned sha256 (HEAD+COMMIT plus LIVE NOTE), exclusions absent (tree + diff; logs diff only), clean/absent step0 paths not in diff, blobs ≤1 MiB total 109263 B, remote==HEAD (ls-remote retried ≤3), commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push352.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push352-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push352-pass.log`.
- Scratch `tmp/phase-push352/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push352-cleanup.log`.

## Deliverables (this lane, not in the PUSH352 commit)
- `PUSH352-AUDIT.md` (this file) and `scripts/test-push352.py` — untracked, for PUSH353; `logs/phase-push352-*.log` (poll, step0, recheck, add, staged, commit, push, seed, pass, cleanup).
