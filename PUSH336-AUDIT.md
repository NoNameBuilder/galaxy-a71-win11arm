# PUSH336 — commit+push since PUSH335

## STEP0
- HEAD (expected, actual): `317853676a03ac8ce21b8472a3edd9191a884d3b` — match.
- Derived whitelist (present on disk AND untracked-or-modified vs HEAD, stable): 13 files, 143707 B, all absent vs HEAD (untracked at STEP0):
  - `PUSH335-AUDIT.md` (4124 B, absent vs HEAD) — included
  - `scripts/test-push335.py` (9376 B, absent vs HEAD) — included
  - `MODELJOINT1-AUDIT.md` (16369 B, absent vs HEAD) — included
  - `scripts/test-modeljoint1.py` (9700 B, absent vs HEAD) — included
  - `EL3CNT1-AUDIT.md` (7484 B, absent vs HEAD) — included
  - `scripts/test-el3cnt1.py` (2893 B, absent vs HEAD) — included
  - `ACPIDEEP1-AUDIT.md` (27926 B, absent vs HEAD) — included (audit-only; test absent, see below)
  - `UNMODEL1-AUDIT.md` (13612 B, absent vs HEAD) — included
  - `scripts/test-unmodel1.py` (3789 B, absent vs HEAD) — included
  - `RTCWIN1-AUDIT.md` (14614 B, absent vs HEAD) — included
  - `scripts/test-rtcwin1.py` (4020 B, absent vs HEAD) — included
  - `FUZZ4-AUDIT.md` (25000 B, absent vs HEAD) — included
  - `scripts/test-fuzz4.py` (4800 B, absent vs HEAD) — included
- Per-file excluded (absent on disk, stable across full poll): `scripts/test-acpideep1.py`, `BISECTREADY1-AUDIT.md`, `scripts/test-bisectready1.py`, `FD13BUILD-AUDIT.md`, `scripts/test-fd13build.py`, `FUZZFIX4-AUDIT.md`, `scripts/test-fuzzfix4.py` (7 paths absent; ACPIDEEP1 test, BISECTREADY1, FD13BUILD, FUZZFIX4 not landed).
- Stability: polled 5×12 s (`logs/phase-push336-step0-poll.log`); all 5 snapshots identical (13 present with same sizes/hashes/mtimes, 7 absent, HEAD unchanged) before staging; staged blobs == disk at commit. No in-flight unstable files among the 13. Actual list governs.
- Total committed blobs 143707 B < 1 MiB.

## Exclusions (final STEP0 actual)
- Absent-lane files above (7 paths, not present, not staged).
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (present, not staged), `scripts/fd-build-windows9.sh` (present/modified, not staged), `scripts/test-winpe-image.py` (present/modified, not staged).
- Also excluded always: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <13 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, 143707 B; staged blobs == disk).
- Commit: `a6111b0fb07f061d2d81dec4e81dd174581eebd3`
  - Subject: `work: push335 record, modeljoint1, el3cnt1, acpideep1 audit-only, unmodel1, rtcwin1, fuzz4` (from actual list)
  - Parent: `317853676a03ac8ce21b8472a3edd9191a884d3b`
  - Diff: exactly 13 files, 143707 B, 1946 insertions.
- Push: no-force, `3178536..a6111b0 HEAD -> main`. `git ls-remote origin HEAD` == `a6111b0fb07f061d2d81dec4e81dd174581eebd3` == HEAD.

## Pinned blobs (git show HEAD/COMMIT; LIVE at STEP0 matched all)
- `scripts/check-acpi.py`: `6d9324b99e205fc409ffd11a3069036d73afcfbfae326755e674e4143f57c057`
- `scripts/pack-bootimg.py`: `d57095fd35e75989a452451f036aea68aa5b577926cf1091f9fd08020533845a`
- `scripts/make-gpt.py`: `703006c05d3e121f4018a57ce48a404b1461d92832957f4a302c352a08bad6e0`
- `scripts/stage-drivers.py`: `9d873d38645b322852cace8ef5da89005771c56230ccffe4cb45bbe6493e7bc5`
- `scripts/extract-stock-drivers.py`: `c437d61a6c55d35d981f9087e33945dfe11641cb1eae6659f4673e691dc50916`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`
- LIVE rule in harness: LIVE mismatch vs pin is NOTE only (actual governs); FAIL only if LIVE != HEAD blob (uncommitted change). At STEP0 and at harness runs all LIVE == pin == HEAD.

## Harness
- `scripts/test-push336.py` (stdlib only): whitelist in commit/HEAD tree 13/13, show/diff == whitelist, pinned sha256 (HEAD+COMMIT plus LIVE==HEAD), exclusions absent (tree + diff; logs diff only), blobs ≤1 MiB total 143707 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push336.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push336-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push336-pass.log`.
- Scratch `tmp/phase-push336/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push336-cleanup.log`, `logs/phase-push336-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH336-AUDIT.md` (this file)
- `scripts/test-push336.py`
- `logs/phase-push336-step0-poll.log`, `logs/phase-push336-seed.log`, `logs/phase-push336-pass.log`, `logs/phase-push336-cleanup.log`, `logs/phase-push336-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
