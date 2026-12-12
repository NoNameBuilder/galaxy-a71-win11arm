# PUSH338 — commit+push since PUSH336

## STEP0
- HEAD (expected, actual): `a6111b0fb07f061d2d81dec4e81dd174581eebd3` — match.
- Candidate universe: 37 lane-expected paths (PUSH336/PUSH337 records, FLASHKIT1, PITCAPTURE1, TRACEPATCH1, CNTFIX1, ACCFIX1, MERGED9 + `acpi/merged9/{.dsl,.aml}`, FUZZ4, FUZZFIX4 + 2 modified scripts, DEVSESS-LIVE, DRIVGAP1/RTCWIN1/MODELJOINT1). Derived whitelist = present-on-disk AND untracked-or-modified vs HEAD, minus HARD EXCLUDE: 26 files, 335228 B (< 1 MiB, max file 161533 B).
  - Untracked at STEP0, absent vs HEAD, included: `PUSH336-AUDIT.md` (4701 B), `scripts/test-push336.py` (10530 B), `FLASHKIT1-AUDIT.md` (7720 B), `scripts/test-flashkit1.py` (8070 B), `scripts/flash-a71-boot.sh` (5216 B), `PITCAPTURE1-AUDIT.md` (9324 B), `scripts/test-pitcapture1.py` (11644 B), `scripts/capture-pit.sh` (3528 B), `TRACEPATCH1-AUDIT.md` (8927 B), `scripts/test-tracepatch1.py` (5741 B), `patches/sec-dxe-trace.patch` (2226 B), `CNTFIX1-AUDIT.md` (3663 B), `scripts/test-cntfix1.py` (3421 B), `patches/el3-cnt-enable.patch` (809 B), `ACCFIX1-AUDIT.md` (9733 B), `scripts/test-accfix1.py` (4572 B), `patches/merged8-fixes.patch` (1062 B), `MERGED9-AUDIT.md` (9937 B), `scripts/test-merged9.py` (8768 B), `acpi/merged9/a71-merged9.dsl` (161533 B), `FUZZFIX4-AUDIT.md` (8375 B), `scripts/test-fuzzfix4.py` (10547 B), `DEVSESS-LIVE-AUDIT.md` (2345 B), `scripts/test-devsesslive.py` (5293 B).
  - Modified vs HEAD at STEP0, included: `scripts/make-winpe-image.py` (15342 B), `scripts/make-image-rehearsal.py` (12201 B).
- Per-file excluded at STEP0 (stable across full poll):
  - Absent on disk: `PUSH337-AUDIT.md`, `scripts/test-push337.py` (abandoned pre-commit record; not present, not staged).
  - Present, clean, already in HEAD (committed by PUSH336): `FUZZ4-AUDIT.md`, `scripts/test-fuzz4.py`, `DRIVGAP1-AUDIT.md`, `scripts/test-drivgap1.py`, `RTCWIN1-AUDIT.md`, `scripts/test-rtcwin1.py`, `MODELJOINT1-AUDIT.md`, `scripts/test-modeljoint1.py`.
  - Present but gitignored (`*.aml`, status `!!`, neither untracked nor modified; no force-add): `acpi/merged9/a71-merged9.aml` (16327 B, not staged).
  - HARD EXCLUDE, present/modified, not staged: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`; always excluded: `config/a71.env`, `out/**`, `tmp/**`, `logs/**` (logs diff only), `vendor/**`, Downloads.
  - In-flight/out-of-scope modified-or-deleted, not in PUSH338 shipped set, not staged (per file): `HEALTH87-AUDIT.md` (M), `scripts/test-health87.py` (M), `STATUS190-AUDIT.md` (M), `scripts/test-status190.py` (M), `STATUSRC1-AUDIT.md` (M), `scripts/test-statusrc1.py` (M), `STOCKREADY3-AUDIT.md` (M), `scripts/test-stockready3.py` (M), `STOCKREADY4-AUDIT.md` (M), `scripts/test-stockready4.py` (M), `EL3CNT1-AUDIT.md` (absent/deleted), `scripts/test-el3cnt1.py` (absent/deleted).
- Stability: polled 5×12 s (`logs/phase-push338-step0-poll.log`); all 5 snapshots identical (26 whitelist present with same sizes/hashes/mtimes, HEAD unchanged, exclusions above unchanged) before staging; staged blobs == disk at commit. No in-flight unstable files among the 26. Actual list governs.

## Commit + push
- Staged: `git add --sparse -- <26 derived whitelist>` only (never `-A`, never force). Staged set == STEP0 whitelist (verified before commit; no excluded, 335228 B; staged blobs == disk).
- Commit: `557b60032b5744a6ae76e494475619ac3242c8b1`
  - Subject: `work: push336 record, flashkit1, pitcapture1, tracepatch1, cntfix1, accfix1, merged9, fuzzfix4, devsess-live` (from actual list)
  - Parent: `a6111b0fb07f061d2d81dec4e81dd174581eebd3`
  - Diff: exactly 26 files, 335228 B, 6490 insertions, 47 deletions.
- Push: no-force, `a6111b0..557b600 HEAD -> main` (`logs/phase-push338-push.log`). `git ls-remote origin HEAD` == `557b60032b5744a6ae76e494475619ac3242c8b1` == HEAD.

## Pinned blobs (git show HEAD/COMMIT; LIVE at STEP0 matched all)
- `scripts/check-acpi.py`: `6d9324b99e205fc409ffd11a3069036d73afcfbfae326755e674e4143f57c057`
- `scripts/pack-bootimg.py`: `d57095fd35e75989a452451f036aea68aa5b577926cf1091f9fd08020533845a`
- `scripts/make-gpt.py`: `703006c05d3e121f4018a57ce48a404b1461d92832957f4a302c352a08bad6e0`
- `scripts/stage-drivers.py`: `9d873d38645b322852cace8ef5da89005771c56230ccffe4cb45bbe6493e7bc5`
- `scripts/extract-stock-drivers.py`: `c437d61a6c55d35d981f9087e33945dfe11641cb1eae6659f4673e691dc50916`
- `scripts/make-winpe-image.py`: `61d55170d74d03366d2fcc08368f1952949447a3196344a72c30e14660ae5b65`
- `scripts/make-image-rehearsal.py`: `f6546bf0a91e1023bf7c9b82b9030190f845bf6260971ff0405631caae735045`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e` (LIVE matched pin at STEP0; no mismatch)
- LIVE rule in harness: LIVE mismatch vs pin is NOTE only (actual governs); FAIL only if LIVE != HEAD blob (uncommitted change). At STEP0 and at harness runs all LIVE == pin == HEAD (winpe/rehearsal pins are their new committed blobs).

## Harness
- `scripts/test-push338.py` (stdlib only): whitelist in commit/HEAD tree 26/26, show/diff == whitelist, pinned sha256 (HEAD+COMMIT plus LIVE==HEAD), exclusions absent (tree + diff; logs diff only), merged9 `.aml` not in diff, blobs ≤1 MiB total 335228 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push338.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push338-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push338-pass.log`.
- Scratch `tmp/phase-push338/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push338-cleanup.log`, `logs/phase-push338-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH338-AUDIT.md` (this file)
- `scripts/test-push338.py`
- `logs/phase-push338-step0-poll.log`, `logs/phase-push338-push.log`, `logs/phase-push338-seed.log`, `logs/phase-push338-pass.log`, `logs/phase-push338-cleanup.log`, `logs/phase-push338-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
