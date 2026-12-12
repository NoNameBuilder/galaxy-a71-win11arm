# PUSH342 — commit+push since PUSH340

## STEP0
- HEAD (expected, actual): `b3659f83b404a10d5e95f233d6d9a82e2ff3f22a` — match.
- Candidate universe: 47 lane-expected paths plus `scripts/flash-a71-boot.sh` (FD15BUILD deliverable, pin-required). Derived whitelist = present-on-disk AND untracked-or-modified vs HEAD, minus HARD EXCLUDE: 39 files, 461183 B (< 1 MiB, max file 61643 B `scripts/check-acpi.py`).
  - Untracked at STEP0-final, included (33): `PUSH340-AUDIT.md` (5388 B), `scripts/test-push340.py` (10546 B), `FD15BUILD-AUDIT.md` (17981 B), `scripts/test-fd15build.py` (18071 B), `FUZZFIX5-AUDIT.md` (7802 B), `scripts/test-fuzzfix5.py` (10552 B), `FUZZFIX6-AUDIT.md` (9875 B), `scripts/test-fuzzfix6.py` (10738 B), `FUZZ7-AUDIT.md` (4765 B), `scripts/test-fuzz7.py` (10665 B), `FUZZ8-AUDIT.md` (15550 B), `scripts/test-fuzz8.py` (7732 B), `FUZZFIX8-AUDIT.md` (11102 B), `scripts/test-fuzzfix8.py` (11862 B), `scripts/fetch-stock-cp-csc.py` (4924 B), `FUZZ9-AUDIT.md` (8572 B), `scripts/test-fuzz9.py` (8779 B), `FUZZFIX9-AUDIT.md` (3888 B), `FLASHREHEARSE1-AUDIT.md` (7442 B), `scripts/test-flashrehearse1.py` (6555 B), `scripts/rehearse-flash.py` (8099 B), `PRODREHEARSE2-AUDIT.md` (5800 B), `scripts/test-prod-rehearse2.py` (6753 B), `scripts/rehearse-production.py` (11308 B), `PRODPAYLOAD1-AUDIT.md` (6156 B), `scripts/test-prodimg-payload.py` (9676 B), `RUNNER1-AUDIT.md` (3817 B), `scripts/test-runner1.py` (9726 B), `scripts/run-host-tests.py` (7324 B), `WINPEREAL1-AUDIT.md` (9943 B), `scripts/test-winpe-real1.py` (14861 B), `GUIDECUR1-AUDIT.md` (8131 B), `scripts/test-guidecur1.py` (5103 B).
  - Modified vs HEAD at STEP0-final, included (6): `TEST-GUIDE.md` (50134 B; GUIDECUR1 landed stable), `scripts/build-fd14.sh` (18333 B; sha256 `9faf60badfa16e621366e678766df4533a01904ac2baa229b6e23e2eff5abe95`), `scripts/check-acpi.py` (61643 B; sha256 `84da746233aa66fc75d04f85edb9ff8c9c8b16ab21f37eb65079c9ded3de0a82`), `scripts/flash-a71-boot.sh` (5717 B; FD15BUILD table deliverable, pin-required, sha256 `12dcecb8f3e6b0d9deb1170167c913c7b658fa5cfc57a9668d0b3fbe565583a5`), `scripts/make-production-image.py` (15770 B; SEAMFIX1 stable new sha256 `5770ae88eff50208cab7171dad598be73d1c3cb9976319d11bb63e0c6994f391`, not expected `edd8c0ea…`), `scripts/rehearse-winpe-deploy.py` (10100 B).
- Per-file excluded at STEP0-final:
  - Absent on disk throughout polling (stable, not staged): `PUSH341-AUDIT.md`, `scripts/test-push341.py`.
  - Clean-tracked vs HEAD (already in HEAD, not staged): `FUZZ5-AUDIT.md`, `scripts/test-fuzz5.py`, `scripts/capture-pit.sh` (HEAD sha256 `549380df3cf77c5909463a4841ac230f739e6c3db5f7d40aba5730f4375d454b`), `FUZZ6-AUDIT.md`, `scripts/test-fuzz6.py`, `REHEARSE1-AUDIT.md`, `scripts/test-rehearse1.py`.
  - HARD EXCLUDE, present/modified, not staged: `acpi/ASSERTSCAN-AUDIT.md` (M), `scripts/fd-build-windows9.sh` (M), `scripts/test-winpe-image.py` (M); always excluded: `config/a71.env`, `out/**`, `tmp/**`, `logs/**` (logs diff only), `vendor/**`, Downloads, gitignored `acpi/*.aml` (no force-add).
  - In-flight/out-of-scope modified, not in PUSH342 shipped set, not staged (per file): `HEALTH87-AUDIT.md`, `scripts/test-health87.py`, `STATUS190-AUDIT.md`, `STATUSRC1-AUDIT.md`, `scripts/test-statusrc1.py`, `STOCKREADY3-AUDIT.md`, `scripts/test-stockready3.py`, `STOCKREADY4-AUDIT.md`, `scripts/test-stockready4.py`, `scripts/test-prodimg1.py`. Deleted on disk, excluded (not present candidates): `EL3CNT1-AUDIT.md`, `scripts/test-el3cnt1.py`.
  - Excluded-unstable (SEAMFIX1): none. The three SEAMFIX1 files — `scripts/make-production-image.py`, `scripts/test-prodimg-payload.py`, `scripts/test-prod-rehearse2.py` — were transient pre-poll (edited ~15:37–15:38, sizes/hashes settling), then stable across all 5 polls, included at stable hashes/sizes above.
- Stability (transient, then stable): poll ≤5×12 s — polls 1–5 (15:39:03–15:39:51) identical (39 files, 461183 B, same sizes/hashes, HEAD unchanged, PUSH341 pair still absent, clean-tracked 7 still clean). Final snapshot before staging identical vs poll5. Actual list governs over expected 47 (+flash pin file).
- Note on flash: at STEP0-final the `scripts/flash-a71-boot.sh` diff adds the boot13/boot14/boot15/boot16 known-sha table lines (actual). Its FD15BUILD audit/test are in this push; FD16BUILD audit/test themselves are not in the PUSH342 universe and are excluded (next push).

## Commit + push
- Staged: `git add --sparse -- <39 derived whitelist>` only (never `-A`, never force). Staged set == STEP0-final whitelist (verified before commit; no excluded, 461183 B; staged blob sha256 == disk for all 39).
- Commit: `549257cd85f3a34e683eae672bed2241692d6aca`
  - Subject: `work: push340, fd15build+flash, fuzzfix5-9, checker, seamfix prod, flashrehearse1, prodrehearse2, runner1, winpe-real1, guidecur1` (from actual list; PUSH341 absent, FUZZ5/FUZZ6/REHEARSE1/capture-pit already in HEAD, excluded)
  - Parent: `b3659f83b404a10d5e95f233d6d9a82e2ff3f22a`
  - Diff: exactly 39 files, 461183 B, 6123 insertions, 71 deletions.
- Push: no-force, `b3659f8..549257c main -> main` (`logs/phase-push342-push.log`). `git ls-remote origin HEAD` == `549257cd85f3a34e683eae672bed2241692d6aca` == HEAD.

## Pinned blobs (git show HEAD/COMMIT; LIVE at STEP0 matched all 6 pins == committed blob)
- `scripts/check-acpi.py`: `84da746233aa66fc75d04f85edb9ff8c9c8b16ab21f37eb65079c9ded3de0a82`
- `scripts/fetch-stock-cp-csc.py`: `244b13e1d5b9a560a652cc0cf64e58399351eff3a733881ba2842f394daadfcd`
- `scripts/capture-pit.sh`: `549380df3cf77c5909463a4841ac230f739e6c3db5f7d40aba5730f4375d454b`
- `scripts/build-fd14.sh`: `9faf60badfa16e621366e678766df4533a01904ac2baa229b6e23e2eff5abe95`
- `scripts/flash-a71-boot.sh`: `12dcecb8f3e6b0d9deb1170167c913c7b658fa5cfc57a9668d0b3fbe565583a5`
- `scripts/stage-drivers.py`: `9d873d38645b322852cace8ef5da89005771c56230ccffe4cb45bbe6493e7bc5`
- LIVE rule in harness: LIVE mismatch vs pin/HEAD is NOTE only (actual governs, stated per run); pins verified on HEAD+COMMIT blobs. At STEP0 and at pass/rerun all 6 LIVE == pin == HEAD (computed, not trusted; no NOTE lines).

## Harness
- `scripts/test-push342.py` (stdlib only): whitelist in commit/HEAD tree 39/39, show/diff == whitelist, 6 pinned sha256 (HEAD+COMMIT plus LIVE NOTE), exclusions absent (tree + diff; logs diff only), absent/clean-step0 paths not in diff, blobs ≤1 MiB total 461183 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push342.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push342-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push342-pass.log`.
- Scratch `tmp/phase-push342/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push342-cleanup.log`, `logs/phase-push342-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH342-AUDIT.md` (this file)
- `scripts/test-push342.py`
- `logs/phase-push342-step0-polls.log`, `logs/phase-push342-step0-final.log`, `logs/phase-push342-commit.log`, `logs/phase-push342-push.log`, `logs/phase-push342-seed.log`, `logs/phase-push342-pass.log`, `logs/phase-push342-cleanup.log`, `logs/phase-push342-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
