# PUSH339 — commit+push since PUSH338

## STEP0
- HEAD (expected, actual): `557b60032b5744a6ae76e494475619ac3242c8b1` — match.
- Candidate universe: 25 lane-expected paths (PUSH338 record, FD14SCRIPT + `build-fd14.sh`, FD14SPEC + `fd14-stack.patch`, FUZZ5, FUZZ6, WINPEPUSH1 + `push-winpe-contents.py`, PRODIMG1 + `make-production-image.py`, STAGE9, FOTAAPI1, FD13BUILD, FD14BUILD). Derived whitelist = present-on-disk AND untracked-or-modified vs HEAD, minus HARD EXCLUDE: 23 files, 231692 B (< 1 MiB, max file 18698 B).
  - Untracked at STEP0-final, absent vs HEAD, included: `PUSH338-AUDIT.md` (6088 B), `scripts/test-push338.py` (12167 B), `FD14SCRIPT-AUDIT.md` (9085 B), `scripts/test-fd14script.py` (6333 B), `scripts/build-fd14.sh` (15932 B), `FD14SPEC-AUDIT.md` (8923 B), `patches/fd14-stack.patch` (3473 B), `FUZZ5-AUDIT.md` (11300 B), `scripts/test-fuzz5.py` (7975 B), `WINPEPUSH1-AUDIT.md` (6312 B), `scripts/test-winpepush1.py` (14162 B), `scripts/push-winpe-contents.py` (8640 B), `PRODIMG1-AUDIT.md` (8955 B), `scripts/test-prodimg1.py` (9709 B), `STAGE9-AUDIT.md` (10984 B), `scripts/test-stage9.py` (9766 B), `FOTAAPI1-AUDIT.md` (9504 B), `scripts/test-fotaapi1.py` (4545 B), `FD13BUILD-AUDIT.md` (18698 B), `scripts/test-fd13build.py` (13550 B), `FD14BUILD-AUDIT.md` (10932 B), `scripts/test-fd14build.py` (13568 B).
  - Modified vs HEAD at STEP0-final, included: `scripts/make-production-image.py` (11091 B).
- Per-file excluded at STEP0-final:
  - Absent on disk (stable across all polling, not staged): `FUZZ6-AUDIT.md`, `scripts/test-fuzz6.py`.
  - Present but gitignored (`*.aml`, status `!!`, neither untracked nor modified; no force-add): `acpi/merged9/a71-merged9.aml` (16327 B, ignored, not staged). Other `acpi/**/*.aml` on disk are tracked/clean vs HEAD, not candidates.
  - HARD EXCLUDE, present/modified, not staged: `acpi/ASSERTSCAN-AUDIT.md` (18361 B, M), `scripts/fd-build-windows9.sh` (13411 B, M), `scripts/test-winpe-image.py` (13511 B, M); always excluded: `config/a71.env` (202 B, `!!` ignored), `out/**`, `tmp/**`, `logs/**` (logs diff only), `vendor/**`, Downloads.
  - In-flight/out-of-scope modified, not in PUSH339 shipped set, not staged (per file): `EL3CNT1-AUDIT.md` (M), `scripts/test-el3cnt1.py` (M), `HEALTH87-AUDIT.md` (M), `scripts/test-health87.py` (M), `STATUS190-AUDIT.md` (M), `scripts/test-status190.py` (M), `STATUSRC1-AUDIT.md` (M), `scripts/test-statusrc1.py` (M), `STOCKREADY3-AUDIT.md` (M), `scripts/test-stockready3.py` (M), `STOCKREADY4-AUDIT.md` (M), `scripts/test-stockready4.py` (M).
- Stability (transient, then stable): initial snapshot 14 files/143951 B (`logs/phase-push339-step0-once.log`). Poll cycle 1, 5×12 s (`logs/phase-push339-step0-poll.log`): derived grew 15→17→20→20→21 (FUZZ5/PRODIMG1/STAGE9/FD14BUILD arrivals, `scripts/test-prodimg1.py` edits). Poll cycle 2, 5×12 s (`logs/phase-push339-step0-poll2.log`): 21→23 (FOTAAPI1 arrival at poll2), 231695→231692 B, polls 3–5 identical (23 files, same sizes/hashes/mtimes, HEAD unchanged, FUZZ6 pair still absent). Final snapshot identical (`logs/phase-push339-step0-final.log`: 23/231692 B) before staging; staged blobs == disk at commit. Actual list governs.

## Commit + push
- Staged: `git add --sparse -- <23 derived whitelist>` only (never `-A`, never force). Staged set == STEP0-final whitelist (verified before commit; no excluded, 231692 B; staged blob sha256 == disk for all 23).
- Commit: `d0d66e86cd9374293bf3539889df59f609e15b5b`
  - Subject: `work: push338 record, fd14script, fd14spec, fuzz5, winpepush1, prodimg1, stage9, fotaapi1, fd13build, fd14build` (from actual list; FUZZ6 absent at STEP0, excluded)
  - Parent: `557b60032b5744a6ae76e494475619ac3242c8b1`
  - Diff: exactly 23 files, 231692 B, 4291 insertions, 507 deletions.
- Push: no-force, `557b600..d0d66e8 HEAD -> main` (`logs/phase-push339-push.log`). `git ls-remote origin HEAD` == `d0d66e86cd9374293bf3539889df59f609e15b5b` == HEAD.

## Pinned blobs (git show HEAD/COMMIT; LIVE at STEP0 matched all)
- `scripts/check-acpi.py`: `6d9324b99e205fc409ffd11a3069036d73afcfbfae326755e674e4143f57c057`
- `scripts/pack-bootimg.py`: `d57095fd35e75989a452451f036aea68aa5b577926cf1091f9fd08020533845a`
- `scripts/make-gpt.py`: `703006c05d3e121f4018a57ce48a404b1461d92832957f4a302c352a08bad6e0`
- `scripts/stage-drivers.py`: `9d873d38645b322852cace8ef5da89005771c56230ccffe4cb45bbe6493e7bc5`
- `scripts/extract-stock-drivers.py`: `c437d61a6c55d35d981f9087e33945dfe11641cb1eae6659f4673e691dc50916`
- `scripts/make-winpe-image.py`: `61d55170d74d03366d2fcc08368f1952949447a3196344a72c30e14660ae5b65`
- `scripts/make-image-rehearsal.py`: `f6546bf0a91e1023bf7c9b82b9030190f845bf6260971ff0405631caae735045`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e` (LIVE matched pin at STEP0; no mismatch at STEP0)
- LIVE rule in harness: LIVE mismatch vs pin/HEAD is NOTE only (actual governs, stated per run); pins are verified on HEAD+COMMIT blobs. At STEP0 all 8 LIVE == pin == HEAD (computed, not trusted). Post-STEP0, another lane edited `scripts/check-acpi.py`: LIVE differed during harness runs (seen `83ca2c13…`, then `b66dba1d50bfdf9751d57c2bb1ba4b5c1b570757e61108947c1a28589796744f` at pass/rerun) — NOTE only, actual governed; HEAD/COMMIT blob remains the pin above. Other 7 LIVE matched pin==HEAD at pass/rerun.

## Harness
- `scripts/test-push339.py` (stdlib only): whitelist in commit/HEAD tree 23/23, show/diff == whitelist, pinned sha256 (HEAD+COMMIT plus LIVE NOTE), exclusions absent (tree + diff; logs diff only), merged9 `.aml` + FUZZ6 pair not in diff, blobs ≤1 MiB total 231692 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push339.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push339-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push339-pass.log`.
- Scratch `tmp/phase-push339/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push339-cleanup.log`, `logs/phase-push339-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH339-AUDIT.md` (this file)
- `scripts/test-push339.py`
- `logs/phase-push339-step0-once.log`, `logs/phase-push339-step0-poll.log`, `logs/phase-push339-step0-poll2.log`, `logs/phase-push339-step0-final.log`, `logs/phase-push339-commit.log`, `logs/phase-push339-push.log`, `logs/phase-push339-seed.log`, `logs/phase-push339-pass.log`, `logs/phase-push339-cleanup.log`, `logs/phase-push339-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
