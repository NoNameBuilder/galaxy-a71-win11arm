# PUSH340 — commit+push since PUSH339

## STEP0
- HEAD (expected, actual): `d0d66e86cd9374293bf3539889df59f609e15b5b` — match.
- Candidate universe: 19 lane-expected paths (PUSH339 record, CHECKAML1 + `check-acpi.py`, FUZZFIX5, `capture-pit.sh`, FUZZ6, FUZZ7, FUZZ8, REHEARSE1 + `rehearse-winpe-deploy.py`, FD15BUILD). Derived whitelist = present-on-disk AND untracked-or-modified vs HEAD, minus HARD EXCLUDE: 11 files, 153637 B (< 1 MiB, max file 61216 B).
  - Untracked at STEP0-final, absent vs HEAD, included: `PUSH339-AUDIT.md` (6638 B), `scripts/test-push339.py` (11637 B), `CHECKAML1-AUDIT.md` (7776 B), `scripts/test-checkaml1.py` (8592 B), `FUZZ6-AUDIT.md` (22798 B), `scripts/test-fuzz6.py` (8664 B), `REHEARSE1-AUDIT.md` (6424 B), `scripts/test-rehearse1.py` (5654 B), `scripts/rehearse-winpe-deploy.py` (9838 B).
  - Modified vs HEAD at STEP0-final, included: `scripts/check-acpi.py` (61216 B; CHECKAML1 modified it mid-PUSH339, stable at STEP0, included per lane note; new sha256 `b66dba1d50bfdf9751d57c2bb1ba4b5c1b570757e61108947c1a28589796744f`), `scripts/capture-pit.sh` (4400 B; --out/--img same-file refuse guard).
- Per-file excluded at STEP0-final:
  - Absent on disk throughout polling (stable, not staged): `FUZZFIX5-AUDIT.md`, `scripts/test-fuzzfix5.py`, `FUZZ7-AUDIT.md`, `scripts/test-fuzz7.py`, `FUZZ8-AUDIT.md`, `scripts/test-fuzz8.py`, `FD15BUILD-AUDIT.md`, `scripts/test-fd15build.py`.
  - HARD EXCLUDE, present/modified, not staged: `acpi/ASSERTSCAN-AUDIT.md` (M), `scripts/fd-build-windows9.sh` (M), `scripts/test-winpe-image.py` (M); always excluded: `config/a71.env`, `out/**`, `tmp/**`, `logs/**` (logs diff only), `vendor/**`, Downloads, gitignored `acpi/*.aml` (no force-add).
  - In-flight/out-of-scope modified, not in PUSH340 shipped set, not staged (per file): `EL3CNT1-AUDIT.md`, `scripts/test-el3cnt1.py`, `HEALTH87-AUDIT.md`, `scripts/test-health87.py`, `STATUS190-AUDIT.md`, `STATUSRC1-AUDIT.md`, `scripts/test-statusrc1.py`, `STOCKREADY3-AUDIT.md`, `scripts/test-stockready3.py`, `STOCKREADY4-AUDIT.md`, `scripts/test-stockready4.py`.
- Stability (transient, then stable): poll ≤5×12 s — poll1 `scripts/test-checkaml1.py` arrived, poll2 `CHECKAML1-AUDIT.md` arrived, poll3 identical, poll4 `scripts/test-checkaml1.py` edited (3110d613…→47bf6a1a…), poll5 identical (11 files, same sizes/hashes, HEAD unchanged, FUZZFIX5/FUZZ7/FUZZ8/FD15BUILD pairs still absent). Final snapshot identical (`logs/phase-push340-step0-final.log`: 11/153637 B) before staging; staged blobs == disk for all 11 at commit. Actual list governs over expected 19.

## Commit + push
- Staged: `git add --sparse -- <11 derived whitelist>` only (never `-A`, never force). Staged set == STEP0-final whitelist (verified before commit; no excluded, 153637 B; staged blob sha256 == disk for all 11).
- Commit: `b3659f83b404a10d5e95f233d6d9a82e2ff3f22a`
  - Subject: `work: push339 record, checkaml1, checker-fix, capture-pit guard, fuzz6, rehearse1` (from actual list; FUZZFIX5/FUZZ7/FUZZ8/FD15BUILD absent at STEP0, excluded)
  - Parent: `d0d66e86cd9374293bf3539889df59f609e15b5b`
  - Diff: exactly 11 files, 153637 B, 1583 insertions, 4 deletions.
- Push: no-force, `d0d66e8..b3659f8 HEAD -> main` (`logs/phase-push340-push.log`). `git ls-remote origin HEAD` == `b3659f83b404a10d5e95f233d6d9a82e2ff3f22a` == HEAD.

## Pinned blobs (git show HEAD/COMMIT; LIVE at STEP0 matched all 6 pins == committed blob)
- `scripts/check-acpi.py`: `b66dba1d50bfdf9751d57c2bb1ba4b5c1b570757e61108947c1a28589796744f`
- `scripts/pack-bootimg.py`: `d57095fd35e75989a452451f036aea68aa5b577926cf1091f9fd08020533845a`
- `scripts/make-gpt.py`: `703006c05d3e121f4018a57ce48a404b1461d92832957f4a302c352a08bad6e0`
- `scripts/stage-drivers.py`: `9d873d38645b322852cace8ef5da89005771c56230ccffe4cb45bbe6493e7bc5`
- `scripts/extract-stock-drivers.py`: `c437d61a6c55d35d981f9087e33945dfe11641cb1eae6659f4673e691dc50916`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`
- LIVE rule in harness: LIVE mismatch vs pin/HEAD is NOTE only (actual governs, stated per run); pins verified on HEAD+COMMIT blobs. At STEP0 and at pass/rerun all 6 LIVE == pin == HEAD (computed, not trusted; no NOTE lines).

## Harness
- `scripts/test-push340.py` (stdlib only): whitelist in commit/HEAD tree 11/11, show/diff == whitelist, 6 pinned sha256 (HEAD+COMMIT plus LIVE NOTE), exclusions absent (tree + diff; logs diff only), absent-at-STEP0 pairs not in diff, blobs ≤1 MiB total 153637 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push340.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push340-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push340-pass.log`.
- Scratch `tmp/phase-push340/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push340-cleanup.log`, `logs/phase-push340-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH340-AUDIT.md` (this file)
- `scripts/test-push340.py`
- `logs/phase-push340-step0-final.log`, `logs/phase-push340-commit.log`, `logs/phase-push340-push.log`, `logs/phase-push340-seed.log`, `logs/phase-push340-pass.log`, `logs/phase-push340-cleanup.log`, `logs/phase-push340-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
