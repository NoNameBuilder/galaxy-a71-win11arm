# PUSH335 — commit+push since PUSH334

## STEP0
- HEAD (expected, actual): `388d1dd8b4407f13e76aae492765a3e042a04d4f` — match.
- Derived whitelist (present on disk AND untracked-or-modified vs HEAD, stable): 4 files, 32149 B, all absent vs HEAD (untracked at STEP0):
  - `PUSH334-AUDIT.md` (5796 B, absent vs HEAD) — included
  - `scripts/test-push334.py` (12298 B, absent vs HEAD) — included
  - `DRIVGAP1-AUDIT.md` (9806 B, absent vs HEAD) — included
  - `scripts/test-drivgap1.py` (4249 B, absent vs HEAD) — included
- Per-file excluded (absent on disk, stable across full poll): `MODELJOINT1-AUDIT.md`, `scripts/test-modeljoint1.py`, `EL3CNT1-AUDIT.md`, `scripts/test-el3cnt1.py`, `ACPIDEEP1-AUDIT.md`, `scripts/test-acpideep1.py`, `UNMODEL1-AUDIT.md`, `scripts/test-unmodel1.py`, `RTCWIN1-AUDIT.md`, `scripts/test-rtcwin1.py`, `FD13BUILD-AUDIT.md`, `scripts/test-fd13build.py`, `FUZZ4-AUDIT.md`, `scripts/test-fuzz4.py`, `FUZZFIX4-AUDIT.md`, `scripts/test-fuzzfix4.py` (16 paths absent; FUZZFIX4 not landed).
- Stability: polled 5×12 s (`logs/phase-push335-step0-poll.log`); all 5 snapshots identical (4 present with same sizes/hashes, 16 absent, HEAD unchanged) before staging; staged blobs == disk at commit. Actual list governs.
- Total committed blobs 32149 B < 1 MiB.

## Exclusions (final STEP0 actual)
- Absent-lane files above (16 paths, not present, not staged).
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (present, not staged), `scripts/fd-build-windows9.sh` (present/modified, not staged), `scripts/test-winpe-image.py` (present/modified, not staged).
- Also excluded always: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <4 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, 32149 B; staged blobs == disk).
- Commit: `317853676a03ac8ce21b8472a3edd9191a884d3b`
  - Subject: `work: push334 record, drivgap1` (from actual list)
  - Parent: `388d1dd8b4407f13e76aae492765a3e042a04d4f`
  - Diff: exactly 4 files, 32149 B, 571 insertions.
- Push: no-force, `388d1dd..3178536 HEAD -> main`. `git ls-remote origin HEAD` == `317853676a03ac8ce21b8472a3edd9191a884d3b` == HEAD.

## Pinned blobs (git show HEAD/COMMIT; LIVE at STEP0 matched all)
- `scripts/check-acpi.py`: `6d9324b99e205fc409ffd11a3069036d73afcfbfae326755e674e4143f57c057`
- `scripts/pack-bootimg.py`: `d57095fd35e75989a452451f036aea68aa5b577926cf1091f9fd08020533845a`
- `scripts/make-gpt.py`: `703006c05d3e121f4018a57ce48a404b1461d92832957f4a302c352a08bad6e0`
- `scripts/stage-drivers.py`: `9d873d38645b322852cace8ef5da89005771c56230ccffe4cb45bbe6493e7bc5`
- `scripts/extract-stock-drivers.py`: `c437d61a6c55d35d981f9087e33945dfe11641cb1eae6659f4673e691dc50916`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`
- LIVE rule in harness: LIVE mismatch vs pin is NOTE only (actual governs); FAIL only if LIVE != HEAD blob (uncommitted change). At STEP0 and at harness runs all LIVE == pin == HEAD.

## Harness
- `scripts/test-push335.py` (stdlib only): whitelist in commit/HEAD tree 4/4, show/diff == whitelist, pinned sha256 (HEAD+COMMIT plus LIVE==HEAD), exclusions absent (tree + diff; logs diff only), blobs ≤1 MiB total 32149 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push335.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push335-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push335-pass.log`.
- Scratch `tmp/phase-push335/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push335-cleanup.log`, `logs/phase-push335-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH335-AUDIT.md` (this file)
- `scripts/test-push335.py`
- `logs/phase-push335-step0-poll.log`, `logs/phase-push335-seed.log`, `logs/phase-push335-pass.log`, `logs/phase-push335-cleanup.log`, `logs/phase-push335-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
